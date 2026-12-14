"""Synthetic pipeline/UI acceptance. Never approves real questions or explanations."""
from collections import Counter
from contextlib import redirect_stdout
from io import StringIO
import json
from pathlib import Path
import re

import pytest
from playwright.sync_api import expect, sync_playwright

from exam_build import dump, load
from exam_check import check_set, completion_status
from exam_cli import main
from exam_contract import ExamConfig, parse_scope
from exam_dom import parse, inner
from exam_fixtures import ROOT, acceptance_sources, approve_questions, author_acceptance
from exam_presentations import explanation_name, names
from test_blind import assert_blind


def publish_explanation(repo, exam, run):
    """Use the sibling skill's test fragments only in the temporary repository."""
    with pytest.MonkeyPatch.context() as patch:
        root = ROOT / '.agents/skills/bio-problem-explain'
        patch.syspath_prepend(str(root / 'tests'))
        patch.syspath_prepend(str(root / 'scripts'))
        from mpe_cli import main as explain, load_artifacts, load_fragments, load_run
        from helpers import approved, fragment

        args = ['--run', str(run)]
        assert explain(['extract', '--repo', str(repo), '--target', str(exam), *args]) == 0
        item, = load_run(run)
        folder = item['folder']
        for p in item['pack'].problems:
            (folder / 'explanations' / f'{p.id}.html').write_text(fragment(p))
        for command in ('build', 'check'):
            assert explain([command, *args]) == 0
        dump(folder / 'review.json', approved(item['pack'], load_fragments(item), load_artifacts(item)))
        assert explain(['publish', *args]) == 0


def accept_case(repo: Path, tmp_path: Path, scope: str, config: ExamConfig) -> dict:
    banks = acceptance_sources(repo, parse_scope(scope).chapters, config)
    run = tmp_path / 'run'
    args = ['--run', str(run)]
    flags = [] if config == ExamConfig() else ['--mcq', str(config.mcq), '--short', str(config.short)]
    if config.past_only:
        flags.append('--past-only')
    assert main(['prepare', '--repo', str(repo), '--scope', scope, *flags, *args]) == 0
    author_acceptance(repo, run, banks)
    for command in ('select', 'build', 'check'):
        assert main([command, *args]) == 0
    workflow = load(run / 'run.json')
    pack = load(Path(workflow['src']) / 'pack.json')
    exam = Path(workflow['question_html'])
    practice = exam.parent / names(pack)['practice']
    blind = tmp_path / 'blind/index.html'
    assert main(['blind', *args, '--out', str(blind)]) == 0
    approve_questions(exam)
    assert main(['check', *args, '--final']) == 0
    publish_explanation(repo, exam, tmp_path / 'explain')
    explanation = exam.parent / explanation_name(pack)
    with redirect_stdout(StringIO()) as output:
        assert main(['status', *args, '--explanation', str(explanation)]) == 0
    return dict(pack=pack, practice=practice, exam=exam, blind=blind, explanation=explanation,
                status=json.loads(output.getvalue()), run=run)


def cards(path):
    for article in parse(path.read_text()).find_all(lambda n: n.tag == 'article'):
        body = next(article.find_all(lambda n: 'problem' in n.classes))
        yield article.attrs['id'], re.sub(r' data-choice="[A-Z]"', '', inner(body))


def assert_handoff(repo, out, expected):
    with pytest.MonkeyPatch.context() as patch:
        patch.syspath_prepend(str(ROOT / '.agents/skills/bio-problem-explain/scripts'))
        from mpe_exam import load_exam_source

    source = load_exam_source(out['exam'], repo)
    assert len(source.problems) == sum(expected)
    problems = out['pack']['problems']
    assert [p.id for p in source.problems] == [p['id'] for p in problems]
    exam_cards = list(cards(out['exam']))
    assert [key for key, _ in exam_cards] == [p.id for p in source.problems]
    assert exam_cards == list(cards(out['practice']))
    originals = {c['id']: c for c in load(out['run'] / 'candidates.json')}
    for p, actual in zip(problems, source.problems, strict=True):
        original = originals[p['candidate_id']]
        assert p['answer'] == original['answer'] and p['options'] == original['options']
        answer = original['answer']
        if original['format'] == 'mcq':
            assert actual.choice.answer == answer['option_id']
            assert actual.choice.option_ids == tuple(o['id'] for o in original['options'])
            choices = next(parse(actual.conditions_html).find_all(lambda n: 'choices' in n.classes))
            assert [li.text() for li in choices.find_all(lambda n: n.tag == 'li')] == [
                o['text'] for o in original['options']]
        else:
            assert actual.short_answer.canonical == answer['canonical']
            assert actual.short_answer.accepted == tuple(answer['accepted'])
            assert actual.short_answer.case_sensitive == answer['case_sensitive']


@pytest.mark.parametrize('scope,config,expected', [
    ('1~6', ExamConfig(), (55, 20)),
    ('12~15', ExamConfig(30, 10), (30, 10)),
    ('17~18', ExamConfig(10, 5), (10, 5)),
    ('17~18', ExamConfig(30, 0, True), (18, 0)),
    ('17', ExamConfig(1, 0), (1, 0)),
    ('18', ExamConfig(0, 1), (0, 1)),
], ids=list('ABCDEF'))
def test_v3_acceptance(repo, tmp_path, scope, config, expected):
    out = accept_case(repo, tmp_path, scope, config)
    pack = out['pack']
    assert pack['counts'] == dict(zip(('mcq', 'short'), expected))
    assert pack['config'] == vars(config) and pack['range'] == parse_scope(scope).label
    assert pack['trend_version'] == 3
    assert out['status']['status'] == 'complete', out['status']
    assert not check_set(out['exam'], require_reviews=True)
    assert 'TEST_ONLY_PLAN_SECRET' in pack['policy_summary']['plan'][0]['reasoning']
    for path in (out['exam'], out['practice']):
        text = path.read_text()
        assert 'TEST_ONLY_PLAN_SECRET' not in text
        for fmt, count in zip(('mcq', 'short'), expected):
            assert (f'id="exam-{fmt}"' in text) == bool(count)
    assert_blind(out['blind'], *expected)
    assert_handoff(repo, out, expected)
    if scope == '1~6':
        assert all(tag in out['blind'].read_text() for tag in ('<svg', '<table', '<img'))
    if scope == '12~15':
        evidence = {e['id']: e['kind'] for e in pack['policy_summary']['evidence']}
        for p in pack['problems']:
            assert {evidence[i] for i in p['evidence_ids']} == {'past', 'web', 'teaching'}
    if scope == '17~18':
        assert not load(out['run'] / 'source-manifest.json')['past_pdf_paths']
        assert all(p['origin'] != 'past' for p in pack['problems'])
    if config.past_only:
        assert pack['shortages'][0]['missing'] == 12
        assert all(p['mode'] == 'original' for p in pack['problems'])
        assert Counter(p['primary_chapter'] for p in pack['problems']) == {17: 10, 18: 8}

    assert_browser(out)
    # A newly added source invalidates an otherwise complete delivery.
    feedback = repo / f"웹과제/{pack['scope'][-1]}장/note-feedback.md"
    feedback.parent.mkdir(parents=True, exist_ok=True)
    feedback.write_text('new')
    assert completion_status(out['exam'], out['explanation'], load(out['run'] / 'run.json'))['status'] != 'complete'


def assert_browser(out):
    problems = out['pack']['problems']
    with sync_playwright() as pw:
        browser = pw.chromium.launch(headless=True)
        for width, height in [(1280, 900), (375, 812)]:
            for scheme in ('light', 'dark'):
                page = browser.new_page(viewport=dict(width=width, height=height), color_scheme=scheme)
                page.set_default_timeout(4000)
                errors = []
                page.on('pageerror', lambda e: errors.append(str(e)))
                page.on('console', lambda msg: errors.append(msg.text) if msg.type == 'error' else None)
                for mode in ('practice', 'exam'):
                    page.goto(out[mode].as_uri() + '#p1')
                    assert_layout(page, len(problems), math='$' in problems[0]['problem_html'])
                    check_attempt(page, mode, problems)
                page.close()
                assert not errors, (width, height, scheme, errors)
        browser.close()


def assert_layout(page, count, *, math):
    assert page.locator('article').count() == count
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    if math:
        assert page.locator('.katex').count() > 0


def check_attempt(page, mode, problems):
    practice = mode == 'practice'
    first = problems[0]
    answer = first['answer']
    card = page.locator('#p1')
    if practice:
        assert card.locator('.review-status').inner_text() == ''
    else:
        expect(page.locator('#open-explanation')).to_be_hidden()
        assert page.locator('.solution:not([hidden]), .provenance:not([hidden])').count() == 0
    if first['format'] == 'mcq':
        key = answer['option_id']
        if practice:
            index = [o['id'] for o in first['options']].index(key)
            card.locator('.review-choice').nth(index).click()
        else:
            card.locator(f'input[value="{key}"]').check()
        result = '정답이에요.' if practice else '정답'
    else:
        card.locator('input').fill(answer['accepted'][-1])
        if practice:
            card.locator('.check-answer').click()
        result = '자동 일치'
    if not practice:
        page.evaluate('(id) => {location.hash = id}', problems[-1]['id'])
        expect(page.locator('#submit-exam')).to_be_visible()
        assert page.locator('.solution:not([hidden]), .provenance:not([hidden])').count() == 0
        page.locator('#submit-exam').click()
        expect(page.locator('#exam-results')).to_be_visible()
        assert page.locator('.exam-result-row').count() == len(problems)
    status = card.locator('.review-status' if practice else '.result')
    assert status.inner_text() == result

    page.locator('#open-explanation').click()
    page.locator('#pager-next').click()
    assert_layout(page, len(problems), math=True)
    link = '연습형 문제 보기' if practice else '시험형 문제 보기'
    card.get_by_role('link', name=link).click()
    expect(status).to_have_text(result)
    if first['format'] == 'mcq':
        if practice:
            expect(card.locator('.review-choice').nth(index)).to_have_attribute('data-selected', 'true')
        else:
            assert card.locator(f'input[value="{key}"]').is_checked()
    else:
        assert card.locator('input').input_value() == answer['accepted'][-1]
    if practice:
        card.locator('.review-reset').click()
        assert card.locator('.review-choice[data-selected="true"]').count() == 0
    else:
        assert card.locator('input').first.is_disabled()
        page.once('dialog', lambda dialog: dialog.accept())
        page.locator('#reset-exam').click()
        assert page.locator('input:checked, .exam-input input:disabled').count() == 0
    expect(status).to_have_text('')
    if first['format'] == 'short':
        assert card.locator('input').input_value() == ''
