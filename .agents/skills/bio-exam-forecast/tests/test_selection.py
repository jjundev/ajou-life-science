import copy
from collections import Counter
import pytest
from exam_contract import ExamConfig, ExamError, Scope, Selection, parse_scope, payload
from exam_fixtures import make_v3_case
from exam_selection import *
def test_six_chapter_quotas():
 q=allocate_quotas(parse_scope('1~6'))
 assert [q[n]['total'] for n in range(1,7)]==[13,13,13,12,12,12]
 assert [q[n]['mcq'] for n in range(1,7)]==[10,9,9,9,9,9]
 assert [q[n]['short'] for n in range(1,7)]==[3,4,4,3,3,3]
def test_missing_web_bank_does_not_erase_chapter(six_chapter_candidates,topics):
 r=select_candidates(six_chapter_candidates,parse_scope('1~6'),topics)
 assert len(r.problems)==75 and not r.shortages
 assert sum(p['primary_chapter']==6 for p in r.problems)==12
 assert len({p['family_id'] for p in r.problems})==75
 assert r==select_candidates(list(reversed(six_chapter_candidates)),parse_scope('1~6'),topics)
def test_narrow_scope_reports_shortage(six_chapter_candidates,topics):
 r=select_candidates(six_chapter_candidates[:8],parse_scope('1'),topics)
 assert len(r.problems)==8 and sum(s['missing'] for s in r.shortages)==67
def test_reassigns_family_for_scarce_short_slot(six_chapter_candidates,topics):
 rows=copy.deepcopy(six_chapter_candidates)
 # All short choices in chapter 1 must consume families initially preferred for MCQ.
 mcq=[c for c in rows if c['primary_chapter']==1 and c['format']=='mcq']
 shorts=[c for c in rows if c['primary_chapter']==1 and c['format']=='short']
 for a,b in zip(mcq,shorts):b['family_id']=a['family_id']
 r=select_candidates(rows,parse_scope('1~6'),topics)
 assert len(r.problems)==75 and len({p['family_id'] for p in r.problems})==75
def test_cross_source_duplicate_and_previous(six_chapter_candidates,topics):
 rows=copy.deepcopy(six_chapter_candidates);dup=copy.deepcopy(rows[0]);dup.update(id='duplicate',family_id='different',origin='past');rows.append(dup)
 prev=copy.deepcopy(rows[2]);prev['mode']='generated'
 r=select_candidates(rows,parse_scope('1~6'),topics,previous=(prev,))
 assert len(r.problems)==75
 assert sum(p['problem_html']==rows[0]['problem_html'] for p in r.problems)<=1
 assert not any(p['problem_html']==prev['problem_html'] and p['mode']=='generated' for p in r.problems)
def test_rich_pool_meets_source_targets(six_chapter_candidates,topics):
 rows=copy.deepcopy(six_chapter_candidates)
 for c in rows:
  i=int(c['id'].rsplit('-',1)[1]);c['origin']=['web','web','past','new'][i%4];c['mode']='original' if i%4 in (0,2) else ('generated' if i%4==3 else 'variant')
  if c['format']=='short' and c['origin']=='web':c['mode']='variant'
  from exam_contract import payload
  c['original_payload_sha256']=payload(c)
 r=select_candidates(rows,parse_scope('1~6'),topics)
 assert len(r.problems)==75
 counts=Counter((p['format'],p['origin'],p['mode']) for p in r.problems)
 assert counts['mcq','web','original']==20
 assert counts['mcq','web','variant']==10
 assert counts['mcq','past','original']==10
 assert counts['mcq','new','generated']==15
 assert not r.deviations

def test_generated_stem_reuse_with_new_options_rejected(six_chapter_candidates,topics):
 rows=copy.deepcopy(six_chapter_candidates);prev=copy.deepcopy(rows[2]);prev['mode']='generated'
 rows[2]['priority'][0]=True
 rows[2]['options'][0]['text']='수정한 보기';rows[2]['problem_html']=rows[2]['problem_html'].replace('보기 A','수정한 보기')
 r=select_candidates(rows,parse_scope('1~6'),topics,previous=(prev,))
 assert rows[2]['id'] not in {c['id'] for c in r.problems}

def test_exam_emphasis_beats_source_balance(six_chapter_candidates,topics):
 rows=copy.deepcopy(six_chapter_candidates)
 # High-emphasis candidates are all web; enough alternatives still fill every slot.
 for c in rows:
  if c['primary_chapter']==1 and c['format']=='mcq' and int(c['id'].rsplit('-',1)[1])<10:
   c['priority'][0]=True;c['origin']='web';c['mode']='variant'
 r=select_candidates(rows,parse_scope('1~6'),topics)
 assert sum(c['priority'][0] for c in r.problems)==10

def test_same_generated_stem_cannot_fill_two_slots(six_chapter_candidates,topics):
 rows=copy.deepcopy(list(select_candidates(six_chapter_candidates,parse_scope('1~6'),topics).problems))
 for c in rows[:2]:
  choices=c['problem_html'][c['problem_html'].index('<ul class="choices">'):]
  c.update(origin='new',mode='generated',problem_html='<p>Shared generated stem?</p>'+choices)
 r=select_candidates(rows,parse_scope('1~6'),topics)
 assert len(r.problems)==74 and sum(x['missing'] for x in r.shortages)==1


def choose(case: dict, config: ExamConfig) -> Selection:
    return select_candidates(case['candidates'], Scope(tuple(case['quotas'])), case['topics'],
                             previous=case.get('previous', ()), config=config, rules=case['rules'],
                             plans=case['plans'], profile=case['profile'])


def original(c, key, origin='past'):
    c.update(id=key, origin=origin, mode='original', transformation='', original_payload_sha256=payload(c))
    return c


def test_priority_over_mix(repo):
    emphasis = make_v3_case(repo, parse_scope('1'), ExamConfig(1,0))
    past, web = emphasis['candidates'][:2]
    emphasis.update(candidates=[original(past, 'past-S'), original(web, 'web-C', 'web')], previous=[past])
    emphasis['topics']['extra'] = dict(emphasis['topics']['t1'], id='extra')
    emphasis['profile']['tiers'].update(t1='C', extra='S')
    emphasis['profile']['by_id']['strong'] = dict(emphasis['profile']['by_id']['e1'], topic_id='extra')
    emphasis['plans']['C1-mcq-01']['priority_tier'] = 'C'
    past.update(primary_topic_id='extra', topic_ids=['extra'], evidence_ids=['strong'])
    web['priority'] = [True]*5
    assert choose(emphasis, ExamConfig(1,0)).problems[0]["id"] == "past-S"
    assert any(d.get('candidate_id') == 'past-S' for d in choose(emphasis, ExamConfig(1,0)).deviations)


def test_recent_over_unused(repo):
    recency = make_v3_case(repo, parse_scope('1'), ExamConfig(1,0))
    recent, older = recency['candidates'][:2]
    recency.update(candidates=[original(recent, 'recent-used'), original(older, 'old')], previous=[recent])
    profile = recency['profile']
    profile['by_id']['earlier'] = dict(profile['by_id']['e1'], id='earlier')
    profile['recent'] = ['e1']
    profile['patterns']['pattern'] = dict(axis='stem', status='single', evidence_ids=['e1'])
    older['evidence_ids'] = ['earlier']
    recent['pattern_ids'] = ['pattern']
    assert choose(recency, ExamConfig(1,0)).problems[0]["id"] == "recent-used"


def test_protect_final_coverage(repo):
    two = ExamConfig(2,0)
    swap = make_v3_case(repo, parse_scope('1'), two)
    rare, web, generated = swap['candidates'][:3]
    swap.update(candidates=[original(rare, 'rare'), original(web, 'web', 'web'), generated])
    rule, obs = swap['rules']['r1']
    swap['rules']['required'] = (dict(rule, id='required', criterion='경계'), obs)
    rare['style_basis'].append(dict(rare['style_basis'][0], criterion_id='required', criterion='경계'))
    assert "rare" in {p["id"] for p in choose(swap, two).problems}


def test_stable_families(repo):
    two = ExamConfig(1,1)
    case = make_v3_case(repo, parse_scope('1'), two)
    first, variant, alternate = case['candidates'][:3]
    short = next(c for c in case['candidates'] if c['format'] == 'short')
    variant['family_id'] = short['family_id'] = first['family_id']
    case.update(candidates=[original(first, 'original', 'web'), variant, short, alternate])
    result = choose(case, two)
    assert len({p["family_id"] for p in result.problems}) == 2
    assert result == choose(dict(case,candidates=list(reversed(case["candidates"]))), two)
    assert all('plan_id' not in c for c in case['candidates'])


def test_plan_matches_are_not_displaced(repo):
    config = ExamConfig(2,0)
    case = make_v3_case(repo, parse_scope('1'), config)
    case['candidates'] = case['candidates'][:2]
    case['candidates'][1]['level'] = case['plans']['C1-mcq-02']['target_level'] = 3
    assert [p['level'] for p in choose(case, config).problems] == [2,3]


def test_v3_rejects_partial_inputs_and_duplicate_ids(repo):
    scope, config = parse_scope('1'), ExamConfig(1,0)
    case = make_v3_case(repo, scope, config)
    for field in ('profile','plans'):
        with pytest.raises(ExamError):
            select_candidates([], scope, case['topics'], config=config, **{field: case[field]})
    case['candidates'] *= 2
    with pytest.raises(ExamError, match='c1-mcq-0'):
        choose(case, config)


@pytest.mark.parametrize('change', [dict(evidence_ids=['missing']), dict(distractors={}),
                                    dict(style_basis=[]), dict(source_refs=[])])
def test_v3_reviewed_errors_and_ineligible_drafts(repo, change):
    config = ExamConfig(1,0)
    case = make_v3_case(repo, parse_scope('1'), config)
    bad = dict(case['candidates'][0], **change)
    case['candidates'] = [bad]
    with pytest.raises(ExamError, match=bad['id']):
        choose(case, config)
    case['candidates'] = [dict(bad, hold_reason='재확인'), dict(bad, id='draft', review={})]
    assert not choose(case, config).problems


def test_v3_duplicate_payload_and_generated_stem(repo):
    config = ExamConfig(3,0)
    case = make_v3_case(repo, parse_scope('1'), config)
    first, second, third = case['candidates'][2:5]
    second.update(origin='new', mode='generated',
                  problem_html=first['problem_html'].split('<ul')[0] + '<ul' + second['problem_html'].split('<ul')[1])
    case['candidates'] = [first, second, third, dict(third, family_id='copy', id='copy')]
    assert len(choose(case, config).problems) == 2
    case['previous'] = [first]
    assert len(choose(case, config).problems) == 1


def test_coverage_guard_does_not_block_required_reassignment(repo):
    # A and C suffice for chapters 2 and 3 only if chapter 1 can give up family A.
    config = ExamConfig(3,0)
    case = make_v3_case(repo, parse_scope('1~3'), config)
    rows = []
    for chapter, groups in enumerate(('AB', 'AC', 'AC'), 1):
        candidates = [c for c in case['candidates'] if c['primary_chapter'] == chapter]
        for c, group in zip(candidates, groups):
            c.update(family_id=group, origin='web', mode='variant')
            if chapter == 1:
                rule, obs = case['rules']['r1']
                case['rules'][group] = (dict(rule, id=group), obs)
                c['style_basis'].append(dict(c['style_basis'][0], criterion_id=group))
            rows.append(c)
    result = choose(dict(case, candidates=rows), config)
    assert not result.shortages
    assert {c['family_id'] for c in result.problems} == set('ABC')


def test_source_swap_must_preserve_criterion_identity(repo):
    config = ExamConfig(2,0)
    case = make_v3_case(repo, parse_scope('1'), config)
    first, second, generated, alternate = case['candidates'][:4]
    case['plans']['C1-mcq-02']['target_level'] = second['level'] = alternate['level'] = 3
    case['candidates'] = [original(first, 'a', 'web'), original(second, 'b', 'web'), generated,
                          original(alternate, 'd', 'web')]
    rule, obs = case['rules']['r1']
    case['plans']['C1-mcq-02']['criterion_ids'].append('required')
    for c, key in [(first, 'rare'), (generated, 'other'), (second, 'required'), (alternate, 'required')]:
        case['rules'][key] = (dict(rule, id=key), obs)
        c['style_basis'].append(dict(c['style_basis'][0], criterion_id=key))
    assert [c['id'] for c in choose(case, config).problems] == ['a', 'b']


def test_plan_order_survives_scarcity_sort(repo):
    config = ExamConfig(2,0)
    case = make_v3_case(repo, parse_scope('1'), config)
    case['candidates'] = case['candidates'][:3]
    case['plans']['C1-mcq-02']['target_level'] = case['candidates'][0]['level'] = 3
    assert [c['plan_id'] for c in choose(case, config).problems] == list(case['plans'])


def test_higher_tier_matches_its_own_slot(repo):
    config = ExamConfig(2,0)
    case = make_v3_case(repo, parse_scope('1'), config)
    case['candidates'] = case['candidates'][:2]
    case['topics']['extra'] = dict(case['topics']['t1'], id='extra')
    case['profile']['tiers']['extra'] = 'S'
    case['profile']['by_id']['strong'] = dict(case['profile']['by_id']['e1'], topic_id='extra')
    case['plans']['C1-mcq-02'].update(topic_id='extra', evidence_ids=['strong'], priority_tier='S')
    case['candidates'][0].update(primary_topic_id='extra', topic_ids=['extra'], evidence_ids=['strong'])
    assert [c['primary_topic_id'] for c in choose(case, config).problems] == ['t1','extra']


def test_repeated_distractor_over_unused(repo):
    config = ExamConfig(1,0)
    case = make_v3_case(repo, parse_scope('1'), config)
    older, repeated = case['candidates'][:2]
    case.update(candidates=[older, repeated], previous=[repeated])
    case['profile']['patterns']['swap'] = dict(axis='distractor', status='repeated', evidence_ids=['e1'])
    repeated['pattern_ids'] = ['swap']
    repeated['distractors']['A'].update(origin='observed', pattern_id='swap')
    assert choose(case, config).problems[0]['id'] == repeated['id']


def test_duplicate_alias_cannot_hide_previous_family(repo):
    config = ExamConfig(1,0)
    case = make_v3_case(repo, parse_scope('1'), config)
    first = case['candidates'][0]
    case.update(previous=[first], candidates=[first, dict(first, id='alias', family_id='alias')])
    result = choose(case, config)
    assert result.problems[0]['id'] == 'alias'
    assert any(d.get('candidate_id') == 'alias' for d in result.deviations)


@pytest.mark.parametrize('second_mcq, moved', [('HI', {'C3-mcq-01'}),
                                              ('H', {'C3-mcq-01', 'C1-short-01'})])
def test_past_reallocation_preserves_existing_chapters(repo, second_mcq, moved):
    config = ExamConfig(3,3,True)
    case = make_v3_case(repo, parse_scope('1~3'), config)
    rows = []
    # G ranks first for chapter 3, but releasing it would also move chapter 1's short.
    for ch, groups in enumerate([('GF', 'G'), (second_mcq, 'IK'), ('', 'J')], 1):
        for fmt, families in zip(('mcq', 'short'), groups):
            candidates = [c for c in case['candidates'] if c['primary_chapter'] == ch and c['format'] == fmt]
            for c, family in zip(candidates, families):
                ref = dict(path=f'23, 24 소스/{ch}강.pdf', role='past_pdf', locator=c['id'], sha256='test')
                c.update(family_id=family, source_refs=[ref])
                rows.append(original(c, c['id']))
    result = choose(dict(case, candidates=rows), config)
    assert len(result.problems) == 6 and not result.shortages
    assert {p['plan_id'] for p in result.problems
            if p['primary_chapter'] != case['plans'][p['plan_id']]['chapter']} == moved
    assert result == choose(dict(case, candidates=list(reversed(rows))), config)


@pytest.mark.parametrize('field', ['source_refs', 'style_basis'])
def test_reviewed_mixed_evidence_errors(repo, field):
    config = ExamConfig(1,0)
    case = make_v3_case(repo, parse_scope('1'), config)
    bad = dict(case['candidates'][0], selection_reason='', **{field: []})
    case['candidates'] = [bad]
    with pytest.raises(ExamError, match=f"{bad['id']}: {field}"):
        choose(case, config)
    bad['review']['source']['status'] = 'not_run'
    assert not choose(case, config).problems


def test_previous_fingerprint_without_current_original(repo):
    config = ExamConfig(1,0)
    case = make_v3_case(repo, parse_scope('1'), config)
    prev = case['candidates'][0]
    alias = dict(prev, id='a', family_id='alias')
    case.update(previous=(prev,), candidates=[alias, dict(case['candidates'][3], id='z')])
    assert choose(case, config).problems[0]['id'] == 'z'
    case['candidates'] = [alias]
    assert any(d.get('candidate_id') == 'a' for d in choose(case, config).deviations)
    for history in (dict(family_id='alias'), dict(family_id='alias', mode='generated'),
                    dict(prev, family_id='alias', options=[dict(id='A')])):
        case['previous'] = [history]
        assert any(d.get('candidate_id') == 'a' for d in choose(case, config).deviations)


@pytest.mark.parametrize('field', ['evidence_ids', 'distractors', 'criterion_id'])
def test_reviewed_binding_errors_with_missing_reason(repo, field):
    config = ExamConfig(1,0)
    case = make_v3_case(repo, parse_scope('1'), config)
    bad = dict(case['candidates'][0], selection_reason='')
    case['candidates'] = [bad]
    if field == 'criterion_id':
        bad['style_basis'][0]['criterion_id'] = 'bad'
    else:
        bad[field] = {} if field == 'distractors' else ['bad']
    with pytest.raises(ExamError, match=f"{bad['id']}: .*{field}"):
        choose(case, config)
    bad['review'] = {}
    assert not choose(case, config).problems


def test_past_family_binds_only_matching_original_refs(repo):
    config = ExamConfig(2,0)
    case = make_v3_case(repo, parse_scope('1'), config)
    first, second = case['candidates'][:2]
    case['candidates'] = [first, second]
    for n, c in enumerate(case['candidates'], 1):
        original(c, c['id'])
        ref = dict(path='23, 24 소스/1강.pdf', sha256='test', locator=f'p1:q{n}', role='past_pdf')
        c['source_refs'] = [ref]
        case['profile']['by_id'][c['id']] = dict(ref, topic_id='t1', chapter=1, kind='past', family_id='shared')
        c['evidence_ids'] = [first['id']]
    assert len(choose(case, config).problems) == 1
    ref = second['source_refs'][0]
    for field in ('path', 'sha256', 'locator'):
        second['source_refs'] = [dict(ref, **{field: 'other'})]
        assert len(choose(case, config).problems) == 2
    second.update(mode='variant', transformation='TEST ONLY', source_refs=[ref])
    assert len(choose(case, config).problems) == 2
