"""TEST ONLY synthetic source and academic review fixtures."""
import json, hashlib, copy, shutil
from pathlib import Path
ROOT=Path(__file__).resolve().parents[4]
POLICY='.agents/skills/bio-review-pack/references/'
def dump(p,x):
 p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(x,ensure_ascii=False,indent=2),encoding='utf-8')
def make_repo(root):
 from exam_build import web_assets
 root.mkdir(parents=True, exist_ok=True)
 shared = root / web_assets.SHARED_DIR
 if not shared.exists():
  shutil.copytree(ROOT / web_assets.SHARED_DIR, shared)
 import base64
 (root/'pixel.png').write_bytes(base64.b64decode('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+jJ1sAAAAASUVORK5CYII='))
 for name in ['webquiz-style.md','note-feedback.md','webquiz-observations.md']:
  p=root/POLICY/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_text('# TEST ONLY\n새 유형과 판단 기준')
 (root/POLICY/'webquiz-observations.md').write_text(''.join(f'### {ch}장 원본 관찰\n' for ch in range(4,7)))
 # Keep later chapters available before prepare snapshots the synthetic sources.
 (root/'STT').mkdir(exist_ok=True)
 for ch in range(7,19):
  (root/f'STT/{ch}장.md').write_text(f'TEST ONLY {ch}장 강의')
 topics=[]
 for ch in range(1,7):
  p=root/f'강의노트/{ch}장.md';p.parent.mkdir(exist_ok=True);p.write_text(f'TEST ONLY {ch}장 학습 근거')
  topics.append(dict(id=f't{ch}',chapter=ch,title=f'주제{ch}',scope_status='included',reason='TEST ONLY',evidence=[dict(path=p.relative_to(root).as_posix(),sha256=hashlib.sha256(p.read_bytes()).hexdigest(),locator='1',role='teaching')]))
 dump(root/'scope.json',dict(chapters=list(range(1,7)),topics=topics))
 return root

def make_candidates(repo,chapters=(1,2,3,4,5,6), *, per_format=20):
 ref=dict(path=POLICY+'webquiz-style.md',sha256=hashlib.sha256((repo/POLICY/'webquiz-style.md').read_bytes()).hexdigest(),locator='TEST ONLY',role='policy',criterion='대상 구별',application='보기 대상 구별')
 out=[]
 for ch in chapters:
  for fmt in ['mcq','short']:
   for i in range(per_format):
    id_=f'c{ch}-{fmt}-{i}'
    options=[dict(id=x,text=f'{id_} 보기 {x}') for x in 'ABCD'] if fmt=='mcq' else []
    markup=f'<p>{id_}: $1+1$ 조건을 판단해요?</p>'
    if i==0 and fmt=='mcq':markup+='<svg viewBox="0 0 100 30" role="img" aria-label="합성 그림"><defs><clipPath id="clip"><rect width="100" height="30"/></clipPath></defs><path d="M1 1L99 29" stroke="currentColor" clip-path="url(#clip)"/></svg><table><tr><th>조건</th></tr><tr><td>합성 조건</td></tr></table><img src="pixel.png" alt="합성 픽셀">'
    if options: markup+='<ul class="choices">'+''.join(f'<li>{o["text"]}</li>' for o in options)+'</ul>'
    answer=dict(kind='choice',option_id='B') if fmt=='mcq' else dict(kind='short',canonical='Aa',accepted=['Aa','합성 답'],case_sensitive=True)
    origin=['web','past','new'][i%3] if ch<6 else ['past','new'][i%2]
    out.append(dict(id=id_,family_id=id_,format=fmt,origin=origin,mode='generated' if origin=='new' else 'variant',primary_chapter=ch,required_chapters=[ch],topic_ids=[f't{ch}'],level=1,priority=[False]*5,types=['새로운 유형'],selection_reason='TEST ONLY 적용',problem_html=markup,options=options,answer=answer,rejected_answers=[dict(text='aa',reason='대소문자 차이')],solution_steps=['조건을 확인해요.','대상을 구별해요.'],source_refs=[copy.deepcopy(ref)],style_basis=[copy.deepcopy(ref)],transformation='합성 변형',minimum_steps=2,original_payload_sha256=None,review={x:dict(status='pass',evidence='TEST ONLY') for x in ['scope','key','source','style','family']}))
    basis=out[-1]['style_basis'][0]
    basis.update(criterion_id=f'r{ch}',locator='1~3장 공통 집계 §1·2' if ch<=3 else f'{ch}장 원본 관찰')
    if ch>3:
     path=POLICY+'webquiz-observations.md'
     basis.update(path=path,sha256=hashlib.sha256((repo/path).read_bytes()).hexdigest())
    if fmt=='mcq': out[-1]['option_explanations']={o['id']:f'합성 보기 {o["id"]}의 판별 근거: '+('조건과 일치한다.' if o['id']=='B' else '조건과 일치하지 않는다.') for o in options}
 return out

def make_pack(repo):
 from exam_contract import parse_scope
 from exam_sources import inventory
 from exam_selection import select_candidates
 from exam_build import init_version,write_pack,build_exam
 scope=parse_scope('1~6');src=init_version(repo,scope)
 sel=select_candidates(make_candidates(repo),scope,{t['id']:t for t in json.loads((repo/'scope.json').read_text())['topics']})
 write_pack(src,sel,json.loads((repo/'scope.json').read_text()),inventory(repo,scope),'TEST ONLY sections and application',dict(type_targets=[],difficulty_targets=[],reason='TEST ONLY no target'))
 return build_exam(repo,src)

def approve_questions(html):
 from exam_check import initial_question_review
 src=html.parent/'.pack'/('v'+html.stem.rsplit('_v',1)[1])
 rev=initial_question_review(src,html)
 problems=json.loads((src/'pack.json').read_text())['problems']
 for value in rev['reviews'].values():
  value.update(status='pass',reviewer='TEST ONLY',evidence='TEST ONLY synthetic review',items={p['id']:'TEST ONLY' for p in problems})
 for value in rev['reviews']['browser'].get('presentations',{}).values():
  value.update(status='pass',reviewer='TEST ONLY',evidence='TEST ONLY synthetic browser review')
 dump(src/'question-review.json',rev)


def ev(id: str, kind: str, **fields) -> dict:
    assessed = kind in ('web', 'past')
    row = dict(id=id, observation_id='o-' + id, topic_id='t1', kind=kind, chapter=1,
               assessment_id='a-' + id if assessed else None,
               series={'web': 'web', 'past': 'final'}.get(kind),
               family_id='f-' + id if assessed else None,
               date=None, date_kind='unknown' if assessed else None,
               emphasis=None, locator=id)
    return {**row, **fields}


def evidence_case(repo):
    from exam_contract import parse_scope
    from exam_sources import inventory
    pdf = repo / '23, 24 소스/1강.pdf'
    pdf.parent.mkdir(exist_ok=True)
    pdf.write_text('TEST ONLY')
    scope = parse_scope('1')
    manifest = inventory(repo, scope)
    sources = {s['path']: s for s in manifest['sources']}
    rows = [ev('a', 'past', date='2023', date_kind='assessment', locator='p1:q1'),
            ev('b', 'past', date='2024', date_kind='assessment', locator='p2:q1')]
    observations = [dict(sources['23, 24 소스/1강.pdf'], id=r['observation_id'],
                         chapter=1, kind='past', finding='검토한 원문',
                         **{k:r[k] for k in ('locator','assessment_id','series','date','date_kind')})
                    for r in rows]
    policy = dict(version=3, observations=observations, evidence=rows, conflicts=[],
                  patterns=[dict(id='pat', axis='stem', label='비교', evidence_ids=['a','b'])])
    return scope, manifest, policy


def design_case(repo, fmt: str) -> tuple[dict, dict]:
    candidate = copy.deepcopy(next(c for c in make_candidates(repo, (1,)) if c['format'] == fmt))
    candidate.update(evidence_ids=['a'], pattern_ids=['observed-pattern'])
    profile = {'patterns': {'observed-pattern': dict(axis='distractor', status='single', evidence_ids=['a'])}}
    if fmt == 'mcq':
        analysis = dict(confusion='합성 역할 혼동', plausible_reason='각 역할이 비슷하다',
                        rejection_reason='발문의 조건과 일치하지 않는다', ambiguity_check='조건을 확인했다')
        candidate['distractors'] = {
            'A': dict(analysis, origin='observed', pattern_id='observed-pattern'),
            'C': dict(analysis, origin='authored', pattern_id=None),
            'D': dict(analysis, origin='authored', pattern_id=None),
        }
    return candidate, profile


def make_v3_case(repo, scope, config):
    from exam_plan import plan_rows, validate_plan
    from exam_selection import allocate_quotas
    from exam_sources import inventory, snapshot
    from exam_trends import compile_profile, policy_template, validate_policy

    quotas = allocate_quotas(scope, config)
    paths = {}
    for ch in scope.chapters:
        path = repo / f'강의노트/{ch}장.md'
        if not path.exists():
            path = repo / f'STT/{ch}장.md'
            path.parent.mkdir(exist_ok=True)
            if not path.exists():
                path.write_text(f'TEST ONLY {ch}장 강의')
        paths[ch] = snapshot(repo, path.relative_to(repo).as_posix(), 'teaching')
    manifest = inventory(repo, scope)
    policy = policy_template(repo, scope, manifest, version=3)
    policy.update(reason='TEST ONLY 정성 목표', plan=plan_rows(quotas))
    topics = {}
    extra = []
    for obs in list(policy['observations']):
        ch = obs['chapter']
        obs['finding'] = 'TEST ONLY 강의 대조'
        ref = dict(paths[ch], locator='1')
        topic = f't{ch}'
        topics[topic] = dict(id=topic, chapter=ch, title=f'주제{ch}', scope_status='included',
                             reason='TEST ONLY', evidence=[ref])
        evidence = ev(f'e{ch}', 'teaching', chapter=ch, topic_id=topic, locator='1', emphasis='core')
        policy['evidence'].append(evidence)
        note = dict(ref, id=evidence['observation_id'], kind='teaching', chapter=ch, finding='TEST ONLY')
        policy['observations'].append(note)
        source = obs if obs['status'] == 'present' else note
        rule = dict(id=f'r{ch}', chapter=ch, observation_id=source['id'], criterion='대상 구별',
                    format='any', apply=True, target=None, reason='TEST ONLY')
        if quotas[ch]['total'] == 0:
            rule['deviation_reason'] = 'TEST ONLY 배정 없음'
        policy['criteria'].append(rule)
        if source is obs:
            extra.append(dict(rule, id=f'note{ch}', observation_id=note['id'], apply=False))
    policy['criteria'].extend(extra)
    rules = validate_policy(repo, scope, manifest, policy, config.total)
    profile = compile_profile(repo, scope, manifest, policy, topics)
    for row in policy['plan']:
        ch = row['chapter']
        row.update(topic_id=f't{ch}', priority_tier='D', criterion_ids=[f'r{ch}'],
                   evidence_ids=[f'e{ch}'], target_level=2, reasoning='TEST ONLY 대상 구별')
    plans = validate_plan(policy, quotas, topics, rules, profile)
    size = max(max(q['mcq'], q['short']) for q in quotas.values())
    candidates = make_candidates(repo, scope.chapters, per_format=max(size, 20))
    pools = {}
    for c in candidates:
        ch = c['primary_chapter']
        c.update(primary_topic_id=f't{ch}', level=2, evidence_ids=[f'e{ch}'], pattern_ids=[])
        obs = rules[f'r{ch}'][1]
        c['style_basis'][0].update({k:obs[k] for k in ('path','sha256','locator')})
        if c['format'] == 'mcq':
            c['distractors'] = {
                k:dict(origin='authored', pattern_id=None, confusion='역할 혼동',
                       plausible_reason='역할 유사', rejection_reason='대상 다름', ambiguity_check='대상 확인')
                for k in 'ACD'}
        pools.setdefault((ch, c['format']), []).append(c)
    problems = tuple(dict(copy.deepcopy(pools[r['chapter'],r['format']].pop(0)), plan_id=r['id'])
                     for r in plans.values())
    return dict(policy=policy, quotas=quotas, topics=topics, rules=rules, profile=profile,
                plans=plans, candidates=candidates, problems=problems)


def make_v2_run(repo, run):
    """Build a previous-generation run with its own manifest and policy."""
    from exam_contract import parse_scope
    from exam_sources import inventory
    from exam_trends import policy_template
    scope = parse_scope('1~6')
    manifest = inventory(repo, scope)
    for key in ('past_pdf_paths', 'past_pdf_chapters'):
        manifest.pop(key, None)
    policy = policy_template(repo, scope, manifest, version=2)
    policy['reason'] = 'TEST ONLY no targets'
    for o in policy['observations']:
        ch = o['chapter']
        o['finding'] = 'TEST ONLY'
        policy['criteria'].append(dict(id=f'r{ch}', chapter=ch, observation_id=o['id'],
                                       criterion='대상 구별', format='any', apply=True,
                                       target=None, reason='TEST ONLY'))
    dump(run/'run.json', dict(repo=str(repo),scope=scope.label,repairs_used=0,state='prepared'))
    dump(run/'source-manifest.json', manifest)
    dump(run/'policy-summary.json', policy)
    dump(run/'candidates.json', make_candidates(repo))
    shutil.copyfile(repo/'scope.json', run/'scope.json')
    (run/'policy-notes.md').write_text('TEST ONLY v2')


def acceptance_bank(repo, chapter, count):
    """One synthetic assessment per chapter. Sign only after fixing all source bytes."""
    from exam_sources import bank_model, sha
    from test_sources import four_options

    path, bank = four_options(repo, chapter)
    assessment = f'web-test-ch{chapter:02d}'
    bank['assessment'].update(id=assessment, expected_question_count=count, max_points=count)
    template = bank['questions'].pop()
    for number in range(1, count + 1):
        q = copy.deepcopy(template)
        q.update(id=f'{assessment}:q{number:02d}', number=number)
        q['original']['content'][0]['text'] = f'{chapter}장 표본 {number}의 유전 정보 저장 물질은?'
        bank['questions'].append(q)
    raw = path.parent / bank['sources'][0]['path']
    dump(raw, [q['original'] for q in bank['questions']])
    bank['sources'][0]['sha256'] = sha(raw)
    model = bank_model()
    for q in bank['questions']:
        payload = model.question_payload(bank, q, path.parent, repo_root=repo)
        q['review'] = dict(status='verified', payload_sha256=model.canonical_digest(payload),
                           notes='TEST ONLY synthetic bank')
    dump(path, bank)
    return model.load_bank(path, complete=True, repo_root=repo)


def acceptance_sources(repo, chapters, config):
    banks = {}
    for ch in chapters:
        if 12 <= ch <= 15:
            # Only the path, page locator and content hash are consumed by the selector.
            pdf = repo / f'23, 24 소스/{ch}강.pdf'
            pdf.parent.mkdir(exist_ok=True)
            pdf.write_bytes(f'TEST ONLY chapter {ch} p1:q1'.encode())
        if ch >= 12:
            count = {17: 10, 18: 8}[ch] if config.past_only else 1
            banks[ch] = acceptance_bank(repo, ch, count)
    return banks


def author_acceptance(repo, run, banks):
    from exam_build import load
    from exam_sources import snapshot
    from test_cli import authored

    drafts = load(run / 'candidates.json')
    case = authored(repo, run)
    policy, candidates = case['policy'], case['candidates']
    policy['plan'][0]['reasoning'] = 'TEST_ONLY_PLAN_SECRET'
    for ch, bank in banks.items():
        topic = f't{ch}'
        references = []
        for q in bank['questions']:
            row = ev(q['id'], 'web', chapter=ch, topic_id=topic, locator=q['id'],
                     assessment_id=bank['assessment']['id'], date=bank['assessment']['date'],
                     date_kind='capture')
            references.append((row, snapshot(repo, f'웹과제/{ch}장/questions.json', 'bank')))
        pdf = snapshot(repo, f'23, 24 소스/{ch}강.pdf', 'past_pdf')
        has_pdf = pdf['status'] == 'present'
        if has_pdf:
            references.append((ev(f'past{ch}', 'past', chapter=ch, topic_id=topic, locator='p1:q1'), pdf))
        for row, source in references:
            policy['evidence'].append(row)
            obs = {k: row[k] for k in ('chapter', 'kind', 'locator', 'assessment_id', 'series', 'date', 'date_kind')}
            policy['observations'].append(dict(source, **obs, id=row['observation_id'], finding='TEST ONLY'))
            policy['criteria'].append(dict(case['rules'][f'r{ch}'][0], id='ref-' + row['id'],
                                           observation_id=row['observation_id'], apply=False))
        evidence = [f'e{ch}', bank['questions'][0]['id']]
        if has_pdf:
            evidence.append(f'past{ch}')
        for plan in policy['plan']:
            if plan['chapter'] == ch:
                plan.update(priority_tier='A' if has_pdf else 'C', evidence_ids=evidence)
        for c in candidates:
            if c['primary_chapter'] == ch:
                c['evidence_ids'] = evidence
                if not has_pdf and c['origin'] == 'past':
                    c['origin'] = 'web'

    if load(run / 'run.json')['config']['past_only']:
        # Keep the CLI's verified original text, options, key, references and payload.
        examples = {c['primary_chapter']: c for c in candidates if c['format'] == 'mcq'}
        diagnostics = {q['id']: q['analysis']['option_diagnostics']
                       for bank in banks.values() for q in bank['questions']}
        for draft in drafts:
            ch = draft['primary_chapter']
            for field in ('topic_ids', 'primary_topic_id', 'required_chapters', 'review', 'level',
                          'types', 'selection_reason', 'style_basis', 'pattern_ids'):
                draft[field] = examples[ch][field]
            draft['evidence_ids'] = [f'e{ch}', draft['id']]
            draft['option_explanations'] = {k: v['explanation'] for k, v in diagnostics[draft['id']].items()}
        candidates = drafts
    dump(run / 'candidates.json', candidates)
    dump(run / 'policy-summary.json', policy)
