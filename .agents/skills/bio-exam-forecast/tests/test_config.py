from pathlib import Path
import pytest
from exam_build import dump, load
from exam_cli import main
from exam_contract import ExamConfig, ExamError, parse_scope, payload, validate_pack
from exam_fixtures import approve_questions, ROOT
from exam_selection import allocate_quotas, select_candidates, source_targets, TARGETS
from exam_sources import past_short_draft, sha
from test_cli import authored


@pytest.mark.parametrize('args', [(0,0), (-1,1), (1,1.5), (True,2), (1,0,'false')])
def test_invalid_config(args):
    with pytest.raises(ExamError):
        ExamConfig(*args)


def test_proportional_targets():
    assert source_targets(ExamConfig()) == TARGETS
    assert list(source_targets(ExamConfig(22,10)).values()) == [8,4,4,6,4,2,4]
    assert source_targets(ExamConfig(past_only=True)) == {}
    for config in [ExamConfig(1,0), ExamConfig(0,4), ExamConfig(80,30)]:
        q = allocate_quotas(parse_scope('1~6'), config)
        for fmt in ('mcq','short'):
            assert sum(row[fmt] for row in q.values()) == getattr(config,fmt)


def prepare(repo, tmp_path, m, s, *flags):
    run = tmp_path/'run'
    assert main(['prepare','--repo',str(repo),'--scope','1~6','--run',str(run),
                 '--mcq',str(m),'--short',str(s),*flags]) == 0
    authored(repo,run)
    policy = load(run/'policy-summary.json')
    for c in policy['criteria']:
        c['deviation_reason'] = 'TEST ONLY 제한된 문항 수'
    dump(run/'policy-summary.json',policy)
    return run


def build(run):
    for command in ('select','build','check'):
        assert main([command,'--run',str(run)]) == 0
    w = load(run/'run.json')
    path = Path(w['question_html'])
    approve_questions(path)
    assert main(['check','--run',str(run),'--final']) == 0
    return path, load(Path(w['src'])/'pack.json')


@pytest.mark.parametrize('m,s', [(1,0),(0,1),(20,5),(80,30)])
def test_dynamic_exam(repo,tmp_path,m,s,monkeypatch):
    run = prepare(repo,tmp_path,m,s)
    path, pack = build(run)
    assert pack['counts'] == dict(mcq=m,short=s)
    assert len(pack['problems']) == m+s
    for file in path.parent.glob('*.html'):
        text = file.read_text()
        assert ('id="exam-short"' in text) == bool(s)
        assert ('id="exam-mcq"' in text) == bool(m)
    monkeypatch.syspath_prepend(str(ROOT/'.agents/skills/bio-problem-explain/scripts'))
    from mpe_exam import load_exam_source
    explained = load_exam_source(path,repo)
    assert len(explained.problems) == m+s
    assert sum(p.short_answer is not None for p in explained.problems) == s
    if m+s == 1:
        from playwright.sync_api import sync_playwright
        with sync_playwright() as pw:
            browser = pw.chromium.launch(headless=True)
            page = browser.new_page()
            page.set_default_timeout(3000)
            page.goto(path.as_uri())
            page.locator('#pager-next').click()
            if m:
                page.locator('#p1 input[value="B"]').check()
            else:
                page.locator('#p1 input').fill('Aa')
            page.locator('#submit-exam').click()
            summary = page.locator('#results-summary').inner_text()
            assert ('객관식' in summary) == bool(m)
            assert ('단답형' in summary) == bool(s)
            page.goto(path.with_name(path.name.replace('_v','_연습형_v')).as_uri())
            page.locator('#pager-next').click()
            page.locator('#p1').wait_for(state='visible')
            if s:
                page.locator('#p1 input').fill('Aa')
                page.locator('#p1 .check-answer').click()
                assert page.locator('#p1 input').is_disabled()
            browser.close()
    state = load(run/'run.json')
    state['config']['mcq'] += 1
    dump(run/'run.json',state)
    for command in ('check','build','status'):
        assert main([command,'--run',str(run)]) == 1


@pytest.mark.parametrize('suffix', ['pdf', 'PDF'])
def test_originals_reallocate_and_report(repo,tmp_path,suffix):
    pdf = repo/f'23, 24 소스/1강 합본.{suffix}'
    pdf.parent.mkdir()
    pdf.write_bytes(b'TEST ONLY')
    run = prepare(repo,tmp_path,3,2,'--past-only')
    rows = [c for c in load(run/'candidates.json') if c['primary_chapter']==1]
    ref = dict(path=pdf.relative_to(repo).as_posix(),role='past_pdf',sha256=sha(pdf),locator='p1')
    for c in rows[1:4]:
        c.update(mode='original',origin='past',transformation='',source_refs=[ref],
                 original_payload_sha256=payload(c))
    short = rows[20]
    draft = past_short_draft(repo,1,ref['path'],'p2',short['id'],short['problem_html'],short['answer'])
    short.update({k:draft[k] for k in ('origin','mode','transformation','source_refs','original_payload_sha256')})
    dump(run/'candidates.json',rows)
    path, pack = build(run)
    assert pack['counts'] == dict(mcq=3,short=1)
    assert pack['shortages'][0]['missing'] == 1
    assert all(p['origin']=='past' and p['mode']=='original' for p in pack['problems'])
    assert '"past": 4' in (path.parent/'.pack/v1/selection-report.md').read_text()
    audit = pack['plan_audit']
    assert audit['shortages'] == dict(mcq=0,short=1)
    assert audit['by_chapter']['1'] == ['p1','p2','p3','p4']
    assert audit['substituted'] and audit['missing']==1
    assert audit == load(run/'selection.json')['plan_audit']
    pack['problems'][0]['origin']='new'
    assert validate_pack(pack)
    dump(run/'candidates.json',rows[4:20])
    assert main(['select','--run',str(run)]) == 1
    assert load(run/'run.json')['state'] == 'shortage'
    assert main(['build','--run',str(run)]) == 1
    dump(run/'candidates.json',rows)
    assert main(['select','--run',str(run)]) == 0
    assert main(['build','--run',str(run)]) == 0


def test_both_originals_and_duplicate_filter(six_chapter_candidates,topics):
    rows = six_chapter_candidates
    for c in rows[:2]:
        role, path = ('bank','웹과제/1장/questions.json') if c['origin']=='web' else ('past_pdf','23, 24 소스/1강.pdf')
        c.update(mode='original',transformation='',original_payload_sha256=payload(c),
                 source_refs=[dict(role=role,path=path,locator=c['id'],sha256='test')])
    dup = dict(rows[0],id='dup',family_id='other',origin='past',source_refs=rows[1]['source_refs'])
    result = select_candidates(rows+[dup],parse_scope('1~6'),topics,config=ExamConfig(8,0,True))
    assert sorted(p['origin'] for p in result.problems) == ['past','web']
    assert result.shortages[0]['missing'] == 6


def test_original_mutation(repo):
    from exam_sources import inventory, verified_originals, web_candidates
    from test_sources import four_options, save_bank

    save_bank(repo, *four_options(repo))
    scope = parse_scope('1')
    manifest = inventory(repo, scope)
    rows, _ = web_candidates(repo, scope)
    assert list(verified_originals(repo,scope,manifest,rows)) == rows
    mutated = rows[0]
    mutated['options'].reverse()
    mutated['problem_html'] = (mutated['problem_html'].split('<ul class="choices">')[0]
                               + '<ul class="choices">'
                               + ''.join(f'<li>{o["text"]}</li>' for o in mutated['options']) + '</ul>')
    mutated['original_payload_sha256'] = payload(mutated)
    assert not list(verified_originals(repo,scope,manifest,[mutated]))


def test_no_pdf_quota(repo):
    from exam_fixtures import make_v3_case
    from exam_sources import inventory
    from test_selection import choose
    from test_sources import four_options, save_bank

    save_bank(repo, *four_options(repo, 18))
    scope, config = parse_scope('17~18'), ExamConfig(10,5)
    assert not any(s['role'] == 'past_pdf' for s in inventory(repo,scope)['sources'])
    case = make_v3_case(repo, scope, config)
    case['candidates'] = [c for c in case['candidates'] if c['origin'] != 'past']
    result = choose(case, config)
    assert [r["total"] for r in result.quotas.values()] == [8,7]
    assert not result.shortages
