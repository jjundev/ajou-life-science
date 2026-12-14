import json
from pathlib import Path

from exam_cli import main
from exam_build import load
from exam_contract import ExamConfig, parse_scope, validate_pack
from exam_fixtures import make_v3_case,approve_questions,dump
from exam_plan import plan_rows
from exam_selection import allocate_quotas

def prepared(repo,tmp_path):
 run=tmp_path/'run'
 assert main(['prepare','--repo',str(repo),'--scope','1~6','--run',str(run)])==0
 return run

def authored(repo,run):
 workflow=load(run/'run.json')
 scope=parse_scope(workflow['scope'])
 case=make_v3_case(repo,scope,ExamConfig(**workflow['config']))
 dump(run/'scope.json',dict(chapters=list(scope.chapters),topics=list(case['topics'].values())))
 dump(run/'candidates.json',case['candidates'])
 (run/'policy-notes.md').write_text('TEST ONLY actual sections and applications')
 dump(run/'policy-summary.json',case['policy'])
 return case

def test_prepare_select_build_check_roundtrip(repo,tmp_path):
 run=prepared(repo,tmp_path)
 assert main(['select','--run',str(run)])==1
 authored(repo,run)
 assert main(['select','--run',str(run)])==0
 assert main(['build','--run',str(run)])==0
 assert main(['check','--run',str(run)])==0
 assert main(['check','--run',str(run),'--final'])==1
 path=json.loads((run/'run.json').read_text())['question_html'];approve_questions(Path(path))
 assert main(['check','--run',str(run),'--final'])==0
 assert main(['status','--run',str(run)])==0
 assert main(['prepare','--repo',str(repo),'--scope','1~6','--run',str(run)])==1

def test_shortage_stops_before_build(repo,tmp_path):
 run=prepared(repo,tmp_path);authored(repo,run);dump(run/'candidates.json',load(run/'candidates.json')[:8])
 assert main(['select','--run',str(run)])==1
 assert main(['build','--run',str(run)])==1
 assert load(run/'run.json')['state']=='shortage'
 assert not list(repo.glob('시험예상/**/*.html'))

def test_source_change_blocks_commands(repo,tmp_path):
 run=prepared(repo,tmp_path);authored(repo,run)
 (repo/'.agents/skills/bio-review-pack/references/note-feedback.md').write_text('changed')
 assert main(['select','--run',str(run)])==1

def test_build_rejects_stale_selection(repo,tmp_path):
 run=prepared(repo,tmp_path);authored(repo,run)
 assert main(['select','--run',str(run)])==0
 cs=json.loads((run/'candidates.json').read_text());cs[0]['problem_html']+='<p>새 조건</p>';dump(run/'candidates.json',cs)
 assert main(['build','--run',str(run)])==1

def test_reselect_rebuild_uses_corrected_authoring(repo,tmp_path):
 from exam_cli import record_repair
 run=prepared(repo,tmp_path);authored(repo,run)
 assert main(['select','--run',str(run)])==0
 assert main(['build','--run',str(run)])==0
 old=json.loads((run/'run.json').read_text());oldpath=Path(old['question_html']);oldbytes=oldpath.read_bytes()
 record_repair(run,'TEST ONLY 풀이 수정')
 cs=json.loads((run/'candidates.json').read_text())
 for c in cs:c['solution_steps']=['CORRECTED SOLUTION']
 dump(run/'candidates.json',cs)
 assert main(['select','--run',str(run)])==0
 assert main(['build','--run',str(run)])==0
 current=json.loads((run/'run.json').read_text());p=Path(current['question_html'])
 assert 'CORRECTED SOLUTION' in p.read_text()
 assert p==oldpath and p.read_bytes()!=oldbytes
 assert current['repairs_used']==1

def test_current_run_versions_do_not_make_false_shortages(repo,tmp_path):
 run=prepared(repo,tmp_path)
 case=authored(repo,run)
 ids={p['id'] for p in case['problems']}
 dump(run/'candidates.json',[c for c in case['candidates'] if c['id'] in ids])
 for i in range(3):
  assert main(['select','--run',str(run)])==0
  assert main(['build','--run',str(run)])==0
 assert json.loads((run/'run.json').read_text())['question_html'].endswith('_v1.html')
 assert not list(repo.glob('시험예상/**/*.html'))


def test_v3_default_and_legacy(repo,tmp_path):
    from exam_check import check_set
    from exam_fixtures import make_pack, make_v2_run
    run = tmp_path/'small'
    assert main(['prepare','--repo',str(repo),'--scope','7~9','--mcq','3','--short','1','--run',str(run)])==0
    assert load(run/'run.json')['policy_version'] == load(run/'policy-summary.json')['version'] == 3
    assert load(run/'policy-summary.json')['plan'] == plan_rows(allocate_quotas(parse_scope('7~9'), ExamConfig(3,1)))
    authored(repo,run)
    for command in ('select','build','check'):
        assert main([command,'--run',str(run)])==0
    pack = load(Path(load(run/'run.json')['src'])/'pack.json')
    assert pack['trend_version']==3 and pack['plan_audit']['matched']==4
    assert validate_pack(dict(pack,trend_version=2))
    assert validate_pack(dict(pack,policy_summary=dict(pack['policy_summary'],version=2)))
    for field in ('trend_version','plan_audit','policy_summary'):
        assert validate_pack({k:v for k,v in pack.items() if k!=field})
    assert validate_pack(dict(pack,policy_summary={k:v for k,v in pack['policy_summary'].items() if k!='version'}))
    assert validate_pack(dict(pack,trend_version=2,policy_summary=dict(pack['policy_summary'],version=2)))
    stripped={k:v for k,v in pack.items() if k not in ('trend_version','plan_audit','policy_summary')}
    stripped['problems']=[{k:v for k,v in row.items() if k!='plan_id'} for row in pack['problems']]
    assert validate_pack(stripped)
    pack['problems'][0].pop('plan_id')
    assert validate_pack(pack)

    legacy=tmp_path/'v2'
    make_v2_run(repo,legacy)
    for command in ('select','build','check'):
        assert main([command,'--run',str(legacy)])==0
    w=load(legacy/'run.json')
    old_pack=load(Path(w['src'])/'pack.json')
    assert old_pack['trend_version']==2 and 'plan_audit' not in old_pack
    assert validate_pack(dict(old_pack,plan_audit={}))
    assert check_set(Path(w['question_html'])) == check_set(make_pack(repo)) == []


def test_stale_plan_and_failed_reselection(repo,tmp_path):
    run=prepared(repo,tmp_path)
    case=authored(repo,run)
    assert main(['select','--run',str(run)])==0
    policy=case['policy']
    path=run/'policy-summary.json'
    original=path.read_bytes()
    policy['plan'][0]['reasoning']='TEST ONLY 판단 변경'
    dump(path,policy)
    assert main(['build','--run',str(run)])==1
    policy['plan'][0]['reasoning']=''
    dump(path,policy)
    assert main(['select','--run',str(run)])==1
    path.write_bytes(original)
    assert main(['build','--run',str(run)])==1
    assert main(['select','--run',str(run)])==0
    src=repo/'.agents/skills/bio-review-pack/references/note-feedback.md'
    content=src.read_bytes()
    src.write_text('changed')
    assert main(['select','--run',str(run)])==1
    src.write_bytes(content)
    assert main(['build','--run',str(run)])==1


def test_run_downgrade(repo,tmp_path):
    run=prepared(repo,tmp_path)
    case=authored(repo,run)
    workflow=load(run/'run.json')
    for version in (None,2,4):
        changed=dict(workflow,policy_version=version)
        if version is None:
            del changed['policy_version']
        dump(run/'run.json',changed)
        assert main(['select','--run',str(run)])==1
    dump(run/'run.json',workflow)
    dump(run/'policy-summary.json',dict(case['policy'],version=2))
    assert main(['select','--run',str(run)])==1
    dump(run/'policy-summary.json',case['policy'])
    assert main(['select','--run',str(run)])==0
    changed=load(run/'run.json')
    changed.pop('policy_version')
    dump(run/'run.json',changed)
    assert main(['build','--run',str(run)])==1


def test_policy_gap(repo,tmp_path):
    run=prepared(repo,tmp_path)
    policy=authored(repo,run)['policy']
    policy['criteria'].append(dict(policy['criteria'][0],id='unused'))
    policy['plan'][0]['target_level']=3
    dump(run/'policy-summary.json',policy)
    assert main(['select','--run',str(run)])==1
    assert load(run/'run.json')['state']=='policy_gap'
    assert main(['build','--run',str(run)])==1
    policy['criteria'][-1]['deviation_reason']='TEST ONLY 기준 미반영'
    dump(run/'policy-summary.json',policy)
    assert main(['select','--run',str(run)])==1
    assert load(run/'selection.json')['plan_audit']['rows'][0]['differences']==['level']
    policy['plan'][0]['deviation_reason']='TEST ONLY 수준 대체'
    dump(run/'policy-summary.json',policy)
    assert main(['select','--run',str(run)])==0


def test_built_run_rejects_changed_policy(repo,tmp_path):
    run=tmp_path/'run'
    assert main(['prepare','--repo',str(repo),'--scope','1','--mcq','1','--short','0','--run',str(run)])==0
    policy=authored(repo,run)['policy']
    for command in ('select','build','check'):
        assert main([command,'--run',str(run)])==0
    policy.pop('version')
    dump(run/'policy-summary.json',policy)
    for command in ('check','status','build'):
        assert main([command,'--run',str(run)])==1


def test_original_bank_family_selection_and_reaudit(repo, tmp_path):
    from exam_check import check_set
    from exam_fixtures import acceptance_sources, author_acceptance

    run = tmp_path / 'run'
    args = ['--run', str(run)]
    banks = acceptance_sources(repo, (17,), ExamConfig(2,0,True))
    assert main(['prepare', '--repo', str(repo), '--scope', '17', '--mcq', '2',
                 '--short', '0', '--past-only', *args]) == 0
    author_acceptance(repo, run, banks)

    def merge(policy):
        q1, q2 = [e for e in policy['evidence'] if e['kind'] == 'web'][:2]
        q2['family_id'] = q1['family_id']

    for command in ('select', 'build', 'check'):
        assert main([command, *args]) == 0
    workflow = load(run / 'run.json')
    path = Path(workflow['src']) / 'pack.json'
    pack = load(path)
    assert [p['candidate_id'].split(':')[-1] for p in pack['problems']] == ['q01','q02']
    merge(pack['policy_summary'])
    dump(path, pack)
    errors = check_set(Path(workflow['question_html']))

    policy = load(run / 'policy-summary.json')
    merge(policy)
    dump(run / 'policy-summary.json', policy)
    for command in ('select', 'build', 'check'):
        assert main([command, *args]) == 0
    selected = load(run / 'selection.json')['problems']
    assert [p['id'].split(':')[-1] for p in selected] == ['q01','q03']
    assert any('가족' in e for e in errors)

def test_excluded_chapters_roundtrip(repo,tmp_path):
 run=tmp_path/'run'
 assert main(['prepare','--repo',str(repo),'--scope','1~6','--exclude','2','4','--run',str(run)])==0
 scope=parse_scope('1~6',exclude=[2,4])
 assert scope.chapters==(1,3,5,6)
 data=load(run/'scope.json')
 assert data['excluded_chapters']==[2,4]
 case=make_v3_case(repo,scope,ExamConfig())
 dump(run/'scope.json',dict(data,topics=list(case['topics'].values())))
 dump(run/'candidates.json',case['candidates'])
 (run/'policy-notes.md').write_text('TEST ONLY exclusions')
 dump(run/'policy-summary.json',case['policy'])
 for command in ('select','build','check'):
  assert main([command,'--run',str(run)])==0
 pack=load(Path(load(run/'run.json')['src'])/'pack.json')
 assert {p['primary_chapter'] for p in pack['problems']}==set(scope.chapters)
 assert len(pack['problems'])==75
 question=Path(load(run/'run.json')['question_html'])
 for page in question.parent.glob('시험예상문제*.html'):
  assert '2·4장 제외' in page.read_text()
 del pack['scope_data']['excluded_chapters']
 assert 'pack scope' in validate_pack(pack)
