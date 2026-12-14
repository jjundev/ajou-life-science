import pytest

from exam_contract import ExamError
from exam_fixtures import ev, evidence_case
from exam_trends import compile_profile, evidence_tier


def test_tiers():
    web, past = ev('w','web'), ev('p','past')
    assert [evidence_tier(rows) for rows in (
        [ev('s','teaching',emphasis='exam')], [web,past],
        [web,ev('b','teaching',emphasis='lecture')], [web],
        [ev('d','teaching',emphasis='core')])] == list('SABCD')
    with pytest.raises(ExamError):
        evidence_tier([ev('copy','card')])


def test_independence():
    web = ev('w','web')
    assert evidence_tier([web,ev('p','past',family_id='f-w')]) == 'C'
    assert evidence_tier([web,dict(web,id='w2',family_id='other')]) == 'C'
    assert evidence_tier([web,ev('copy','card')]) == 'C'
    assert evidence_tier([web,ev('p','past',assessment_id=None)]) == 'C'


def test_profile(repo, topics):
    scope, manifest, policy = evidence_case(repo)
    def compile():
        return compile_profile(repo, scope, manifest, policy, {'t1':topics['t1']})
    result = compile()
    assert result['tiers'] == {'t1':'A'}
    assert result['patterns']['pat']['status'] == 'repeated'
    assert len(result['patterns']['pat']['sources']) == 2
    assert result['patterns']['none:reasoning']['status'] == 'none'
    a, b = policy['evidence']
    for change in [dict(locator='p1'), dict(date='2025'), dict(series='midterm'),
                   dict(assessment_id='invented'), dict(topic_id='missing')]:
        policy['evidence'][1] = dict(b, **change)
        with pytest.raises(ExamError, match='b'):
            compile()
    policy['evidence'][1] = dict(a, id='b')
    assert compile()['tiers'] == {'t1':'C'}
    assert compile()['patterns']['pat']['status'] == 'single'
    policy['evidence'] = []
    policy['patterns'] = []
    with pytest.raises(ExamError, match='t1'):
        compile()


def test_teaching(repo, topics):
    scope, manifest, policy = evidence_case(repo)
    note = next(r for r in manifest['sources'] if r['path']=='강의노트/1장.md')
    policy.update(observations=[dict(note, id='o-s', chapter=1, kind='teaching',
                                    locator='1', finding='시험 강조')],
                  evidence=[ev('s','teaching',locator='1',emphasis='exam')], patterns=[])
    assert compile_profile(repo,scope,manifest,policy,topics)['tiers'] == {'t1':'S'}
    policy['evidence'][0]['assessment_id'] = 'invented'
    with pytest.raises(ExamError, match='s'):
        compile_profile(repo,scope,manifest,policy,topics)


@pytest.mark.parametrize('field', ['evidence', 'patterns', 'conflicts'])
def test_missing_profile_lists(repo, topics, field):
    scope, manifest, policy = evidence_case(repo)
    del policy[field]
    with pytest.raises(ExamError, match=field):
        compile_profile(repo, scope, manifest, policy, topics)


def test_conflicting_duplicate_location(repo, topics):
    scope, manifest, policy = evidence_case(repo)
    policy['observations'][1]['locator'] = policy['evidence'][1]['locator'] = 'p1:q1'
    with pytest.raises(ExamError, match='b'):
        compile_profile(repo, scope, manifest, policy, topics)
