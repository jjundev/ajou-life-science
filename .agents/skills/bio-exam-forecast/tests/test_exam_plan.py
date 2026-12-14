import pytest

from exam_contract import ExamConfig, ExamError, parse_scope
from exam_fixtures import make_v3_case
from exam_plan import audit_plan, candidate_facts, plan_rows, validate_plan
from exam_selection import allocate_quotas
from exam_sources import inventory
from exam_trends import policy_template, validate_policy


@pytest.mark.parametrize('m,s', [(55,20), (30,0), (0,10)])
def test_requested_plan_rows(m, s):
    rows = plan_rows(allocate_quotas(parse_scope("1~6"), ExamConfig(m, s)))
    assert len({r["id"] for r in rows}) == m+s
    assert [r["format"] for r in rows] == ["mcq"]*m + ["short"]*s
    assert rows[0]['id'] == ('C1-mcq-01' if m else 'C1-short-01')


@pytest.fixture
def case(repo):
    return make_v3_case(repo, parse_scope('17~18'), ExamConfig(2, 0))


def validate(case):
    return validate_plan(*(case[k] for k in ('policy','quotas','topics','rules','profile')))


def audit(case, problems, config=ExamConfig(2, 0)):
    return audit_plan(problems, case['plans'], case['rules'], case['profile'], config)


@pytest.mark.parametrize('field,value', [
    ('chapter', 19), ('format','short'), ('id','C18-mcq-01'), ('topic_id','t18'),
    ('criterion_ids',[]), ('criterion_ids',['r18']), ('target_level',True), ('reasoning',' '),
    ('priority_tier','S'), ('evidence_ids',['e18']), ('distractor_patterns',['none:distractor']),
])
def test_plan_scope(case, field, value):
    case['policy']['plan'][0][field] = value
    with pytest.raises(ExamError):
        validate(case)


def test_template_versions(repo):
    scope = parse_scope('1')
    manifest = inventory(repo, scope)
    policy = policy_template(repo, scope, manifest, version=3)
    assert all(policy[k] == [] for k in ('plan','patterns','evidence','conflicts'))
    assert policy_template(repo, scope, manifest)['version'] == 2
    with pytest.raises(ExamError):
        validate_policy(repo, scope, manifest, dict(policy, version=4, reason='TEST ONLY'))


@pytest.mark.parametrize('plan_id', [None, 'C18-mcq-01', 'C19-mcq-01'])
def test_one_to_one(case, plan_id):
    first, second = case['problems']
    if plan_id:
        first['plan_id'] = plan_id
    else:
        del first['plan_id']
    assert audit(case, (first, second))[1]


def test_level_deviation(case):
    first, second = case['problems']
    changed = (dict(first, level=3), second)
    report, errors = audit(case, changed)
    assert errors and report["rows"][0]["differences"] == ["level"]
    case['plans'][changed[0]["plan_id"]]["deviation_reason"] = "TEST ONLY 추론 단계 추가"
    assert not audit(case, changed)[1]


@pytest.mark.parametrize('field,value', [
    ('primary_topic_id','t18'), ('evidence_ids',['e18']), ('pattern_ids',['none:distractor']),
    ('required_chapters',[17,19]), ('level',True), ('format','short'), ('distractors',{}),
])
def test_unwaivable(case, field, value):
    first, second = case['problems']
    case['plans'][first['plan_id']]['deviation_reason'] = 'TEST ONLY'
    assert audit(case, (dict(first, **{field:value}), second))[1]


def test_pattern_bindings(case):
    profile = case['profile']
    pattern = dict(axis='distractor', status='single', evidence_ids=['e18'])
    profile['patterns']['swap'] = pattern
    plan = case['policy']['plan'][0]
    plan['distractor_patterns'] = ['swap']
    first = case['problems'][0]
    first['pattern_ids'] = ['swap']
    first['distractors']['A'].update(origin='observed', pattern_id='swap')
    with pytest.raises(ExamError):
        validate(case)
    with pytest.raises(ExamError):
        candidate_facts(first, case['rules'], profile)
    pattern['evidence_ids'] = ['e17']
    profile['recent'] = ['e17']
    case['plans'] = validate(case)
    report, errors = audit(case, case['problems'])
    assert not errors
    assert report['recent']['target'] == report['recent']['actual'] == ['swap']
    assert report['recent']['evidence'] == {'swap':['e17']}


@pytest.mark.parametrize('m,s', [(10,5), (0,10), (30,0), (1,0)])
def test_final_numbers(repo, m, s):
    config = ExamConfig(m,s)
    case = make_v3_case(repo, parse_scope('17~18'), config)
    report, errors = audit(case, case['problems'], config)
    assert not errors and report['matched'] == m+s
    assert report['by_chapter']['17'] == report['by_criterion']['r17']
    assert report['tiers']['D'] == min(m+s, 2)
    assert report['recent']['ratio'] is None
    assert not any(r['role']=='past_pdf' for r in inventory(repo,parse_scope('17~18'))['sources'])


def test_shortage(case):
    report, errors = audit(case, case['problems'][:1])
    assert errors and report['missing'] == 1 and report['shortages'] == dict(mcq=1, short=0)
    assert report['by_criterion']['r18'] == []
    assert audit(case, (), ExamConfig(2,0,True))[1]


def test_past_moved_and_missing(repo):
    from exam_contract import payload
    from exam_sources import sha

    config = ExamConfig(2, 1, True)
    case = make_v3_case(repo, parse_scope('17~18'), config)
    pdf = repo / '23, 24 소스/18강.pdf'
    pdf.parent.mkdir()
    pdf.write_text('TEST ONLY')
    ref = dict(role='past_pdf', path=pdf.relative_to(repo).as_posix(), sha256=sha(pdf), locator='p1')
    originals = [p for p in case['candidates'] if p['primary_chapter']==18 and p['format']=='mcq']
    for p, key in zip(originals, ('C18-mcq-01', 'C17-mcq-01')):
        p.update(plan_id=key, mode='original', origin='past', transformation='',
                 source_refs=[ref], original_payload_sha256=payload(p))
    report, errors = audit(case, tuple(originals[:2]), config)
    assert not errors
    assert report['matched'] == report['substituted'] == report['missing'] == 1
    assert report['shortages'] == dict(mcq=0,short=1)
    assert report['rows'][0]['problem_id'] == 'p2'
    assert report['rows'][0]['differences'] == ['chapter','topic','criteria']
    assert report['rows'][0]['reason'] and report['rows'][2]['reason']
    assert report['by_chapter'] == {'17':[], '18':['p1','p2']}
    assert report['by_criterion'] == {'r17':[], 'r18':['p1','p2']}
    assert report['levels']['18']['2'] == 2
    assert report['tiers']['D'] == 1
    assert audit(case, case['problems'], config)[1]


def test_past_plan_reallocation(repo):
    from exam_contract import payload
    from exam_sources import sha, verified_originals
    from test_selection import choose

    scope, config = parse_scope('17~18'), ExamConfig(2,0,True)
    pdf = repo / '23, 24 소스/18강.pdf'
    pdf.parent.mkdir()
    pdf.write_text('TEST ONLY')
    case = make_v3_case(repo, scope, config)
    rows = [c for c in case['candidates'] if c['primary_chapter'] == 18 and c['format'] == 'mcq'][:2]
    for i, c in enumerate(rows):
        ref = dict(role='past_pdf', path=pdf.relative_to(repo).as_posix(), sha256=sha(pdf), locator=f'p{i+1}')
        c.update(origin='past', mode='original', transformation='', source_refs=[ref],
                 original_payload_sha256=payload(c))
    case['candidates'] = list(verified_originals(repo, scope, inventory(repo, scope), rows))
    result = choose(case, config)
    assert {p["plan_id"] for p in result.problems} == {"C17-mcq-01","C18-mcq-01"}
    report, errors = audit(case, result.problems, config)
    assert not errors and not result.shortages
    assert report["substituted"] == 1
    assert report["matched"] == 1
    assert report["by_criterion"]["r17"] == []
    assert report["by_criterion"]["r18"] == ['p1','p2']
    result = choose(dict(case, candidates=[]), config)
    assert not result.problems
    assert result.shortages[0]['missing'] == 2
