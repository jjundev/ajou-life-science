import pytest
from exam_fixtures import make_pack,approve_questions
from exam_check import completion_status
from exam_cli import record_repair
from exam_contract import ExamError

def test_explanation_failure_is_partial(repo):
 p=make_pack(repo);assert completion_status(p,None,dict(repairs_used=0))['status']=='unverified'
 approve_questions(p);assert completion_status(p,None,dict(repairs_used=0))['status']=='partial'
 fake=p.parent/'fake.html';fake.write_text('exists')
 assert completion_status(p,fake,dict(repairs_used=0))['status']=='partial'
def test_one_repair_budget_across_handoff(tmp_path):
 from exam_build import dump,load
 run=tmp_path/'run';run.mkdir();dump(run/'run.json',dict(repairs_used=0))
 record_repair(run,'question correction');assert load(run/'run.json')['repairs_used']==1
 record_repair(run,'explanation correction');assert load(run/'run.json')['repairs_used']==2
 with pytest.raises(ExamError):record_repair(run,'third correction')
 value=load(run/'run.json');value['repairs_used']=0;dump(run/'run.json',value)
 with pytest.raises(ExamError):record_repair(run,'reset attempt')


def test_isolated_plan_loader():
    import subprocess
    import sys
    from exam_fixtures import ROOT
    explain_scripts = ROOT / '.agents/skills/bio-problem-explain/scripts'
    probe = "import sys; sys.path.insert(0,sys.argv[1]); import mpe_exam; mpe_exam.exam_api(); assert 'exam_plan' in sys.modules"
    proc = subprocess.run([sys.executable,"-I","-c",probe,str(explain_scripts)],capture_output=True,text=True)
    assert proc.returncode == 0, proc.stderr


@pytest.mark.parametrize('answer,grade', [('합성 답', '자동 일치'), ('aa', '자기채점 대기')])
def test_practice_short_return_reset_and_reload(repo, tmp_path, answer, grade):
    from pathlib import Path
    from playwright.sync_api import sync_playwright
    from exam_build import load
    from exam_cli import main
    from test_cli import authored

    run = tmp_path / 'run'
    args = ['--run', str(run)]
    assert main(['prepare', '--repo', str(repo), '--scope', '18', '--mcq', '0', '--short', '1', *args]) == 0
    authored(repo, run)
    for command in ('select', 'build'):
        assert main([command, *args]) == 0
    exam = Path(load(run / 'run.json')['question_html'])
    practice = exam.with_name(exam.name.replace('_v', '_연습형_v'))
    other = exam.parent / '문제해설_18장_시험예상_v1.html'
    other.write_text(f'<meta charset="utf-8"><a href="{practice.name}#p1">돌아가기</a>')

    with sync_playwright() as pw:
        browser = pw.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto(practice.as_uri() + '#p1')
        field = page.locator('#p1 input')
        status = page.locator('#p1 .review-status')

        def round_trip():
            page.locator('#open-explanation').click()
            page.get_by_text('돌아가기').click()
            page.locator('#p1.review-ready').wait_for()

        field.fill(answer)
        round_trip()
        assert field.input_value() == answer and field.is_enabled()
        assert status.inner_text() == ''
        page.locator('#p1 .check-answer').click()
        assert page.locator('#progress-n').text_content() == '1'
        page.locator('#solved-btn').click()
        round_trip()
        assert page.locator('#progress-n').text_content() == '0'
        assert field.input_value() == answer and field.is_disabled()
        assert status.inner_text() == grade
        page.locator('#p1 .review-reset').click()
        round_trip()
        assert field.input_value() == '' and field.is_enabled()
        assert status.inner_text() == ''
        field.fill(answer)
        field.press('Enter')
        assert status.inner_text() == grade
        page.reload()
        assert field.input_value() == '' and field.is_enabled()
        assert status.inner_text() == ''
        browser.close()


def test_shared_repair_budget(repo, tmp_path, monkeypatch):
    from exam_fixtures import ROOT
    from exam_build import load
    from exam_cli import main
    from exam_contract import ExamConfig
    from test_acceptance import accept_case

    out = accept_case(repo, tmp_path, "17", ExamConfig(1, 0), finalize=False)
    assert out["status"]["status"] == "ready_to_publish"
    run = out["run"]
    for reason in ("question", "explanation"):
        assert main(["repair", "--run", str(run), "--reason", reason]) == 0
    monkeypatch.syspath_prepend(str(ROOT / ".agents/skills/bio-problem-explain/scripts"))
    from mpe_cli import main as explain
    assert explain(["extract", "--repo", str(repo), "--target", str(out["exam"]),
                    "--run", str(tmp_path/"retry")]) == 0
    assert main(["repair", "--run", str(run), "--reason", "third"]) == 1
    assert load(run/"run.json")["repairs_used"] == 2
