import os

import pytest

from exam_contract import ExamError
from exam_fixtures import ev, evidence_case
from exam_trends import compile_profile, recent_ids


def test_recency_by_series():
    old = ev('old', 'web', date='2023-10-01', date_kind='capture')
    new = ev('new', 'web', date='2024-10-01', date_kind='capture')
    past = ev('past', 'past', date='2023', date_kind='assessment')
    year = ev('year', 'past', date='2024', date_kind='assessment')
    day = ev('day', 'past', date='2024-01-02', date_kind='assessment')
    assert recent_ids([old, new]) == {'new'}
    assert recent_ids([past, year]) == {'year'}
    assert recent_ids([year, day, ev('unknown', 'past')]) == set()
    assert recent_ids([old, year]) == set()
    assert recent_ids([past, day, dict(day, id='also')]) == {'day', 'also'}
    for other in [dict(day, series='midterm'), dict(day, assessment_id=None),
                  dict(day, date='2023'), dict(day, date_kind='capture')]:
        assert recent_ids([past, other]) == set()
    assert recent_ids([dict(old, chapter=7), dict(new, chapter=18)]) == set()


def test_clock_and_conflict(repo, topics):
    scope, manifest, policy = evidence_case(repo)
    def compile():
        return compile_profile(repo, scope, manifest, policy, {'t1':topics['t1']})
    before = compile()
    os.utime(repo / '23, 24 소스/1강.pdf', (100, 100))
    assert before == compile()
    assert before['recent'] == ['b']
    policy['observations'][0]['conflicts_with'] = ['o-b']
    for conflicts in [[], [dict(evidence_ids=['a'], reason='채택')],
                      [dict(evidence_ids=['a','b'], reason=' ')]]:
        policy['conflicts'] = conflicts
        with pytest.raises(ExamError):
            compile()
    policy['conflicts'] = [dict(evidence_ids=['a','b'], reason='새 회차 우선')]
    assert compile()['conflicts'] == policy['conflicts']
