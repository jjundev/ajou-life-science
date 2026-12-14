import json
from pathlib import Path

import pytest

from exam_cli import main
from exam_contract import ExamError, parse_scope
from exam_fixtures import dump, make_candidates
from exam_selection import select_candidates
from exam_sources import assert_fresh, inventory
from exam_trends import OBS, coverage, links, policy_template, validate_policy
from test_cli import prepared, authored


def read(path):
    return json.loads(path.read_text())


def test_missing_section_fallback_and_stale_observations(repo):
    scope = parse_scope('4')
    (repo / OBS).write_text('### 14장 원본 관찰\n')
    manifest = inventory(repo, scope)
    policy = policy_template(repo, scope, manifest)
    o = policy['observations'][0]
    assert o['status'] == 'missing'
    o['finding'] = '해당 절 누락, 강의로 대체'
    policy['reason'] = '정성 목표'
    with pytest.raises(ExamError, match='대체 근거'):
        validate_policy(repo, scope, manifest, policy)
    source = next(s for s in manifest['sources'] if s['path'].endswith('4장.md'))
    policy['observations'].append(dict(source, id='note', kind='teaching', chapter=4,
                                       locator='1', finding='강의 관찰'))
    policy['criteria'].append(dict(id='r', chapter=4, observation_id='note', format='any',
                                   apply=True, reason='강의', target=None, criterion='비교'))
    validate_policy(repo, scope, manifest, policy)
    (repo / OBS).unlink()
    with pytest.raises(ExamError):
        assert_fresh(repo, manifest)
    with pytest.raises(ExamError):
        inventory(repo, scope)


def test_tie_and_distinct_coverage(repo, tmp_path, topics):
    run = prepared(repo, tmp_path)
    authored(repo, run)
    scope = parse_scope('1~6')
    policy = read(run / 'policy-summary.json')
    policy['criteria'].append(dict(policy['criteria'][0], id='rare', format='mcq', criterion='경계'))
    rules = validate_policy(repo, scope, read(run / 'source-manifest.json'), policy)
    # Exercise the legacy tie-breaker independently of v3 plan matching.
    rows = make_candidates(repo)
    base = select_candidates(rows, scope, topics)
    ids = {p['id'] for p in base.problems}
    rare = next(p for p in rows if p['id'] not in ids and p['primary_chapter']==1
                and p['format']=='mcq' and p['origin']=='new')
    ref = dict(rare['style_basis'][0], criterion_id='rare', criterion='경계')
    rare['style_basis'].extend([ref, ref.copy()])
    chosen = select_candidates(rows, scope, topics, rules=rules)
    assert rare in chosen.problems
    assert chosen.quotas == base.quotas
    report, gaps = coverage(chosen.problems, rules, policy)
    assert not gaps and '실제 1문항 p' in report
    for field, value in [('primary_chapter', 2), ('format', 'short')]:
        with pytest.raises(ExamError):
            links(dict(rare, **{field:value}), rules)
    ref['criterion_id'] = 'fake'
    with pytest.raises(ExamError):
        links(rare, rules)


def test_gap_and_report_integrity(repo, tmp_path):
    run = prepared(repo, tmp_path)
    authored(repo, run)
    path = run / 'policy-summary.json'
    policy = read(path)
    policy['criteria'].append(dict(policy['criteria'][0], id='unused', criterion='미반영'))
    policy['criteria'][0]['target'] = [1, 2]
    dump(path, policy)
    assert main(['select','--run',str(run)]) == 1
    assert read(run / 'run.json')['state'] == 'policy_gap'
    assert (run / 'selection-report.md').read_text().count('사유 필요') == 2
    assert main(['build','--run',str(run)]) == 1
    for r in policy['criteria']:
        r['deviation_reason'] = 'TEST ONLY'
    dump(path, policy)
    for command in ['select','build','check']:
        assert main([command,'--run',str(run)]) == 0
    src = Path(read(run / 'run.json')['src'])
    report = src / 'selection-report.md'
    assert report.read_bytes() == (run / 'selection-report.md').read_bytes()
    report.write_text(report.read_text().replace('실제 13문항', '실제 2문항'))
    assert main(['check','--run',str(run)]) == 1


def test_past_evidence_requires_same_chapter_pdf(repo, tmp_path):
    folder = repo / '23, 24 소스'
    folder.mkdir()
    for ch in (4, 5, 14):
        (folder / f'{ch}강+합본.pdf').write_bytes(b'TEST ONLY')
    run = prepared(repo, tmp_path)
    authored(repo, run)
    manifest = read(run / 'source-manifest.json')
    pdfs = [s for s in manifest['sources'] if s['role'] == 'past_pdf']
    assert len(pdfs) == 2
    policy = read(run / 'policy-summary.json')
    pdf = next(s for s in pdfs if '/4강' in s['path'])
    past = dict(pdf, id='past4', chapter=4, kind='past', locator='p2', finding='시험 구분 미상')
    policy['observations'].append(past)
    rule = dict(policy['criteria'][3], id='prior', observation_id='past4', apply=False)
    policy['criteria'].append(rule)
    validate_policy(repo, parse_scope('1~6'), manifest, policy)
    past['chapter'] = rule['chapter'] = 5
    with pytest.raises(ExamError, match='해당 장'):
        validate_policy(repo, parse_scope('1~6'), manifest, policy)
