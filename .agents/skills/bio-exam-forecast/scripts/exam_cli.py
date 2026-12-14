"""Agent-directed authoring workflow; never fabricates semantic approvals."""
import argparse
import json
import sys
import uuid
from pathlib import Path
from exam_contract import ExamConfig,ExamError,parse_scope,Selection,digest
from exam_sources import verified_originals,inventory,assert_fresh,web_candidates,past_candidates,local
from exam_selection import allocate_quotas,select_candidates,selection_report
from exam_build import dump,load,init_version,write_pack,build_exam
from exam_check import check_set,completion_status
from exam_trends import policy_template
from exam_plan import plan_rows,policy_inputs,policy_report
from exam_blind import write_blind
from exam_publish import draft_root, start_revision, publish

def _budget(run,workflow):
    path=Path(run)/'repair-history.json';history=load(path) if path.exists() else []
    if type(workflow.get('repairs_used')) is not int or workflow['repairs_used']!=len(history) or not 0<=len(history)<=2:raise ExamError('수정 횟수 초기화/예산 불일치')
    return history

def record_repair(run,reason):
    run=Path(run);w=load(run/'run.json');history=_budget(run,w)
    if len(history)>=2 or not reason.strip():raise ExamError('최대 2회 수정 예산 소진/사유 필요')
    history.append(dict(number=len(history)+1,reason=reason));dump(run/'repair-history.json',history)
    w['repairs_used']=len(history);dump(run/'run.json',w)
    return w

def _author_hash(run):
    config=ExamConfig(**load(run/'run.json').get('config',{}))
    return digest([vars(config)]+[(name,(run/name).read_text(encoding='utf-8')) for name in ('selection.json','candidates.json','scope.json','policy-notes.md','policy-summary.json','source-manifest.json')])

def _read(run, *, reselect=False):
    run=Path(run).resolve();w=load(run/'run.json')
    if w.get('state')=='published' and reselect:raise ExamError('발행 완료. 새 세트는 prepare부터 시작하세요')
    if reselect:
        # Invalidate before any fallible read, including freshness checks. Restoring
        # the old bytes after a failure must not resurrect a prior selection.
        w.update(state='prepared',question_html=None,needs_new_version=True)
        w.pop('selection_input_hash',None)
        dump(run/'run.json',w)
    _budget(run,w)
    repo=Path(w['repo'])
    if not repo.is_absolute() or not repo.is_dir():raise ExamError('repo 절대 경로 필요')
    manifest=load(run/'source-manifest.json')
    version=w.get('policy_version',2)
    if (type(version) is not int or version not in (2,3)
            or (version!=3 and 'past_pdf_chapters' in manifest)):
        raise ExamError('실행 정책 버전 누락 또는 불일치')
    scope=parse_scope(w['scope'],exclude=w.get('excluded_chapters',[]))
    assert_fresh(repo,manifest,scope=scope if version==3 else None)
    if w.get('src'):
        src=Path(w['src']);root=local(repo,'시험예상/'+scope.label)/'.pack'
        if w.get('draft_id') and w['state']!='published':
            root=draft_root(repo,w)/scope.label/'.pack'
            if type(w['edition']) is not int or w['edition']<1:raise ExamError('초안 버전 오류')
            if src.name!=f"v{w['edition']}" or root.resolve()!=root:raise ExamError('초안 경로 불일치')
        if src.resolve().parent!=root.resolve():raise ExamError('src 경로 불일치')
    return run,w,repo

def main(argv=None):
    parser=argparse.ArgumentParser(description=__doc__);sub=parser.add_subparsers(dest='command',required=True)
    p=sub.add_parser('prepare');p.add_argument('--repo',required=True);p.add_argument('--scope',required=True);p.add_argument('--run',required=True)
    p.add_argument('--exclude',type=int,nargs='+',default=[],help='범위 안에서 제외할 장 번호')
    p.add_argument('--mcq',type=int,default=ExamConfig.mcq)
    p.add_argument('--short',type=int,default=ExamConfig.short)
    p.add_argument('--past-only',action='store_true',help='시험 기출·웹과제 원문만 사용')
    for name in ('select','build','check','blind','status','publish','repair'):
        p=sub.add_parser(name);p.add_argument('--run',required=True)
        if name=='check':p.add_argument('--final',action='store_true')
        if name=='blind':p.add_argument('--out',required=True)
        if name in ('status','publish'):p.add_argument('--explanation',required=name=='publish')
        if name=='repair':p.add_argument('--reason',required=True)
    args=parser.parse_args(argv)
    try:
        if args.command=='prepare':
            config=ExamConfig(args.mcq,args.short,args.past_only)
            repo=Path(args.repo).resolve();scope=parse_scope(args.scope,exclude=args.exclude);run=Path(args.run).absolute()
            if run.is_symlink() or (run.exists() and (not run.is_dir() or any(run.iterdir()))):raise ExamError('RUN은 새 빈 폴더여야 합니다')
            manifest=inventory(repo,scope);web,excluded=web_candidates(repo,scope)
            run.mkdir(parents=True,exist_ok=True);dump(run/'source-manifest.json',manifest);dump(run/'candidates.json',web+past_candidates(repo,scope));dump(run/'exclusions.json',excluded)
            policy=policy_template(repo,scope,manifest,version=3)
            policy['plan']=plan_rows(allocate_quotas(scope,config))
            exclusions=dict(excluded_chapters=sorted(args.exclude)) if args.exclude else {}
            dump(run/'scope.json',dict(chapters=list(scope.chapters),topics=[],**exclusions));dump(run/'policy-summary.json',policy)
            (run/'policy-notes.md').write_text('',encoding='utf-8')
            dump(run/'repair-history.json',[]);dump(run/'run.json',dict(draft_id=uuid.uuid4().hex,policy_version=3,config=vars(config),repo=str(repo),scope=scope.label,repairs_used=0,src=None,question_html=None,state='prepared',**exclusions))
            print(run);return 0
        run,w,repo=_read(args.run,reselect=args.command=='select')
        if w['state']=='published' and args.command in ('repair','publish','build'):raise ExamError('이미 발행된 세트')
        if args.command=='repair':record_repair(run,args.reason);return 0
        scope=parse_scope(w['scope'],exclude=w.get('excluded_chapters',[]))
        config=ExamConfig(**w.get('config',{}))
        if args.command in ('check','blind','status','publish') and w.get('question_html'):
            if w.get('policy_version')==3 and w.get('selection_input_hash')!=_author_hash(run):
                raise ExamError('저작 입력 변경: select부터 다시 실행하세요')
            pack=load(Path(w['src'])/'pack.json')
            if w.get('policy_version',2)!=pack.get('trend_version',2):
                raise ExamError('실행·발행 정책 버전 불일치')
            if config!=ExamConfig(**pack.get('config',{})):
                raise ExamError('설정 변경: select부터 다시 실행하세요')
        if args.command=='select':
            scope_data=load(run/'scope.json');policy=load(run/'policy-summary.json')
            if (not isinstance(policy,dict) or policy.get('version')!=w.get('policy_version',2)
                    or (policy.get('version')==2 and 'plan' in policy)):
                raise ExamError('실행·저작 정책 버전 불일치')
            if scope_data.get('excluded_chapters',[]) != w.get('excluded_chapters',[]):
                raise ExamError('제외 장 변경: prepare부터 다시 실행하세요')
            if scope_data['chapters']!=list(scope.chapters) or not scope_data['topics'] or not (run/'policy-notes.md').read_text(encoding='utf-8').strip() or not policy.get('reason'):raise ExamError('scope/정책 읽기·적용 저작 필요')
            previous=[];folder=local(repo,'시험예상/'+scope.label)/'.pack'
            if folder.exists():
                owned={Path(p).resolve() for p in w.get('owned_versions',[])}
                if w.get('src'):owned.add(Path(w['src']).resolve())
                for f in sorted(folder.glob('v*/pack.json')):
                    if f.parent.resolve() not in owned:previous.extend(load(f)['problems'])
            manifest=load(run/'source-manifest.json')
            topics={t['id']:t for t in scope_data['topics']}
            inputs=policy_inputs(repo,scope,manifest,policy,topics,config,allocate_quotas(scope,config))
            candidates=load(run/'candidates.json')
            if config.past_only:
                candidates=verified_originals(repo,scope,manifest,candidates)
            result=select_candidates(candidates,scope,topics,previous=tuple(previous),config=config,**inputs)
            audit,report,gaps=policy_report(result.problems,policy,config,**inputs)
            (run/'selection-report.md').write_text(selection_report(result)+report,encoding='utf-8')
            selected=dict(problems=result.problems,quotas=result.quotas,shortages=result.shortages,deviations=result.deviations)
            if audit is not None:selected['plan_audit']=audit
            dump(run/'selection.json',selected)
            if result.shortages and config.past_only:
                print('검증된 원문 부족:',result.shortages,file=sys.stderr)
            if not result.problems or (result.shortages and not config.past_only):w['state']='shortage';dump(run/'run.json',w);raise ExamError(str(result.shortages))
            if gaps:w['state']='policy_gap';dump(run/'run.json',w);raise ExamError('\n'.join(gaps))
            w['state']='selected';w['selection_input_hash']=_author_hash(run);dump(run/'run.json',w);return 0
        if args.command=='build':
            if w['state'] not in ('selected','built'):raise ExamError('먼저 적격 후보를 select 하세요')
            if w.get('selection_input_hash')!=_author_hash(run):raise ExamError('저작 입력 변경: select부터 다시 실행하세요')
            data=load(run/'selection.json');selection=Selection(tuple(data['problems']),data['quotas'],tuple(data['shortages']),tuple(data['deviations']),config)
            # Re-selection is required after any authoring input changes.
            if not w.get('src') or w.get('needs_new_version'):
                src=start_revision(repo,scope,w,run) if w.get('draft_id') else init_version(repo,scope);w['src']=str(src)
                w.setdefault('owned_versions',[]).append(str(src));dump(run/'run.json',w)
                write_pack(src,selection,load(run/'scope.json'),load(run/'source-manifest.json'),(run/'policy-notes.md').read_text(encoding='utf-8'),load(run/'policy-summary.json'))
            p=build_exam(repo,Path(w['src']));w.update(question_html=str(p),state='built',needs_new_version=False);dump(run/'run.json',w);print(p);return 0
        if not w.get('question_html'):raise ExamError('아직 build된 문제 없음')
        question=Path(w['question_html'])
        if args.command=='check':
            errors=check_set(question,require_reviews=args.final)
            if errors:raise ExamError('\n'.join(errors))
        elif args.command=='publish':
            if not w.get('draft_id'):raise ExamError('이전 RUN은 기존 발행 절차를 사용하세요')
            print(publish(run,w,repo,scope,Path(args.explanation).resolve()))
        elif args.command=='blind':print(write_blind(question,args.out))
        elif args.command=='status':
            explanation=args.explanation or w.get('explanation_html')
            report=completion_status(question,Path(explanation) if explanation else None,w)
            if w.get('draft_id') and w['state']!='published' and report['status']=='complete':
                report['status']='ready_to_publish'
            print(json.dumps(report,ensure_ascii=False,indent=2))
        return 0
    except (OSError,ValueError,KeyError,TypeError,AttributeError,IndexError) as exc:
        print(str(exc),file=sys.stderr);return 1

if __name__=='__main__':raise SystemExit(main())
