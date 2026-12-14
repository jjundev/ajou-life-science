from copy import deepcopy

import pytest

from exam_contract import design_errors, payload
from exam_fixtures import design_case


def test_option_set_and_origin(repo):
    mcq, profile = design_case(repo, 'mcq')
    assert not design_errors(mcq, profile)

    entry = mcq['distractors']['A']
    for ids in ({'A', 'C'}, {'A', 'C', 'D', 'X'}, {'A', 'B', 'C', 'D'}):
        assert design_errors(dict(mcq, distractors={k: entry for k in ids}), profile)
    for bad in (dict(entry, pattern_id=None), dict(entry, pattern_id='invented'),
                dict(entry, origin='authored'), dict(entry, origin='invented'),
                {k: v for k, v in entry.items() if k != 'pattern_id'} | {'origin': 'authored'}):
        assert design_errors(dict(mcq, distractors={**mcq['distractors'], 'A': bad}), profile)


def test_generated_mcq_can_use_only_authored_distractors(repo):
    mcq, _ = design_case(repo, 'mcq')
    mcq.update(mode='generated', pattern_ids=[], evidence_ids=[])
    mcq['distractors']['A'].update(origin='authored', pattern_id=None)
    assert not design_errors(mcq, {'patterns': {}})
    mcq.pop('distractors')
    assert design_errors(mcq, {'patterns': {}})


@pytest.mark.parametrize('field', ['confusion', 'plausible_reason', 'rejection_reason', 'ambiguity_check'])
def test_distractor_rationale_fields(repo, field):
    mcq, profile = design_case(repo, 'mcq')
    for value in ('  ', None):
        bad = deepcopy(mcq)
        bad['distractors']['A'][field] = value
        assert design_errors(bad, profile)


def test_observed_requires_candidate_evidence_and_distractor_pattern(repo):
    mcq, profile = design_case(repo, 'mcq')
    assert design_errors(dict(mcq, evidence_ids=['other']), profile)
    assert design_errors(dict(mcq, pattern_ids=[]), profile)
    for changes in ({'axis': 'stem'}, {'status': 'none'}, {'evidence_ids': ['other']}):
        bad = deepcopy(profile)
        bad['patterns']['observed-pattern'].update(changes)
        assert design_errors(mcq, bad)


def test_negative_stem(repo):
    mcq, profile = design_case(repo, 'mcq')
    mcq['options'][0]['text'] = '1 + 1 = 2.'
    mcq['options'][1]['text'] = '1 + 1 = 3.'
    mcq['options'][2]['text'] = '2 + 2 = 4.'
    mcq['options'][3]['text'] = '3 + 3 = 6.'
    choices = ''.join(f'<li>{option["text"]}</li>' for option in mcq['options'])
    mcq['problem_html'] = f'<p>옳지 않은 것을 고르세요.</p><ul class="choices">{choices}</ul>'
    for option_id in ('A', 'C', 'D'):
        mcq['distractors'][option_id]['rejection_reason'] = '사실인 진술이라 발문의 선택 조건을 충족하지 않는다.'
        mcq['option_explanations'][option_id] = '옳은 진술이다.'
    mcq['option_explanations']['B'] = '틀린 진술이므로 선택한다.'
    assert not design_errors(mcq, profile)


def test_original_mcq_design_optional_and_payload_preserved(repo):
    mcq, profile = design_case(repo, 'mcq')
    mcq['mode'] = 'original'
    entry = mcq.pop('distractors')['A']
    mcq['original_payload_sha256'] = payload(mcq)
    before = deepcopy(mcq)
    assert not design_errors(mcq, profile)
    assert mcq == before
    assert not design_errors(dict(mcq, distractors={'A': entry}), profile)
    assert design_errors(dict(mcq, distractors={'B': entry}), profile)
    assert design_errors(dict(mcq, options=list(reversed(mcq['options']))), profile)


def test_short_case(repo):
    short, profile = design_case(repo, 'short')
    assert not design_errors(short, profile)
    short['answer']['case_sensitive'] = False
    assert design_errors(short, profile)


def test_short_rejected_answers_overlap_either_canonical_or_accepted(repo):
    short, profile = design_case(repo, 'short')
    short['answer']['accepted'] = ['가']
    for text in (' Aa ', ' 가 '):
        bad = dict(short, rejected_answers=[dict(text=text, reason='합성 오답')])
        assert design_errors(bad, profile)


@pytest.mark.parametrize('rejected', [[], [{}], [{'text': 'xa', 'reason': '  '}], [{'text': 6, 'reason': '합성 오답'}]])
def test_generated_and_variant_short_need_rejected_example(repo, rejected):
    short, profile = design_case(repo, 'short')
    for mode in ('generated', 'variant'):
        assert design_errors(dict(short, mode=mode, rejected_answers=rejected), profile)


def test_original_short_does_not_need_new_analysis(repo):
    short, profile = design_case(repo, 'short')
    short['mode'] = 'original'
    short.pop('rejected_answers')
    short['answer'].pop('accepted')
    short['original_payload_sha256'] = payload(short)
    before = deepcopy(short)
    assert not design_errors(short, profile)
    assert short == before
    assert design_errors(dict(short, rejected_answers=[dict(text='Aa', reason='합성 오답')]), profile)
