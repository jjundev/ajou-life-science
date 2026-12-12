"""Deterministic family matching; source mix is an auditable soft target."""
from collections import Counter,defaultdict
from exam_trends import links
from exam_contract import ExamConfig,actual_counts,Selection,validate_candidate,fingerprint,stem_fingerprint
TARGETS={('mcq','web','original'):20,('mcq','web','variant'):10,('mcq','past','original'):10,('mcq','new','generated'):15,('short','web','variant'):8,('short','past','any'):4,('short','new','generated'):8}

def bucket(c):return (c['format'],c['origin'],'any' if c['format']=='short' and c['origin']=='past' else c['mode'])

def source_targets(config):
 if config.past_only:
  return {}
 targets={}
 for fmt, size in [('mcq',config.mcq),('short',config.short)]:
  weights={k:v for k,v in TARGETS.items() if k[0]==fmt}
  total=sum(weights.values())
  base={k:v*size//total for k,v in weights.items()}
  order=sorted(weights,key=lambda k:-(weights[k]*size%total))
  for k in order[:size-sum(base.values())]:base[k]+=1
  targets.update(base)
 return targets

def allocate_quotas(scope,config=ExamConfig()):
 n=len(scope.chapters);base,rem=divmod(config.total,n)
 totals={ch:base+(i<rem) for i,ch in enumerate(scope.chapters)}
 mcq={ch:config.mcq*t//config.total for ch,t in totals.items()}
 order=sorted(totals,key=lambda ch:(-(config.mcq*totals[ch]%config.total),ch))
 for ch in order[:config.mcq-sum(mcq.values())]:mcq[ch]+=1
 return {ch:dict(total=totals[ch],mcq=mcq[ch],short=totals[ch]-mcq[ch]) for ch in scope.chapters}

def select_candidates(candidates,scope,topics,*,previous=(),rules=None,config=ExamConfig()):
 quotas=allocate_quotas(scope,config)
 targets=source_targets(config)
 previous_families={p['family_id'] for p in previous}
 previous_generated={stem_fingerprint(p) for p in previous if p['mode']=='generated'}
 valid=[c for c in candidates if not validate_candidate(c,scope,topics) and config.allows(c) and not (c['mode']=='generated' and stem_fingerprint(c) in previous_generated)]
 criteria={c['id']:links(c,rules) for c in valid} if rules else {}
 def uncovered(c,covered):
  return -len(criteria[c['id']]-covered) if rules else 0
 # Union semantic family and exact duplicate identities, including cross-origin copies.
 parent={c['family_id']:c['family_id'] for c in valid}
 def find(x):
  while parent[x]!=x:parent[x]=parent[parent[x]];x=parent[x]
  return x
 seen={}
 for c in sorted(valid,key=lambda c:c['id']):
  fp=fingerprint(c);f=find(c['family_id'])
  if fp in seen:parent[f]=find(seen[fp])
  else:seen[fp]=f
 generated_stems={}
 for c in sorted(valid,key=lambda c:c['id']):
  if c['mode']!='generated':continue
  stem=stem_fingerprint(c);family=find(c['family_id'])
  if stem in generated_stems:parent[family]=find(generated_stems[stem])
  else:generated_stems[stem]=family
 def rank(c):return tuple(-int(x) for x in c['priority'])+(c['family_id'] in previous_families,c['id'])
 pools=defaultdict(list)
 for c in sorted(valid,key=rank):pools[c['primary_chapter'],c['format']].append(c)
 slots=[(ch,fmt,i) for ch in scope.chapters for fmt in ('mcq','short') for i in range(quotas[ch][fmt])]
 assignment={};owners={};counts=Counter()
 def assign(slot,visited,flexible=False):
  pool=pools[slot[:2]]
  if flexible:
   # Prefer available families and distribute overflow across underfilled chapters.
   pool=[c for c in valid if c['format']==slot[1]]
   used=Counter(c['primary_chapter'] for c in assignment.values())
  covered=set()
  if rules:
   for other,p in assignment.items():
    if other!=slot:covered.update(criteria[p['id']])
  pool=sorted(pool,key=lambda c:(tuple(-int(x) for x in c['priority']),counts[bucket(c)]>=targets.get(bucket(c),0),c['family_id'] in previous_families,uncovered(c,covered),c['id']))
  if flexible:
   pool.sort(key=lambda c:(find(c['family_id']) in owners, c['primary_chapter']!=slot[0],
                           used[c['primary_chapter']]-quotas[c['primary_chapter']]['total']))
  for c in pool:
   family=find(c['family_id'])
   if family in visited:continue
   visited.add(family);old=owners.get(family)
   if old is None or assign(old,visited,flexible):
    if slot in assignment:
     prev=assignment[slot];counts[bucket(prev)]-=1
     pf=find(prev['family_id'])
     if owners.get(pf)==slot:owners.pop(pf)
    assignment[slot]=c;owners[family]=slot;counts[bucket(c)]+=1;return True
  return False
 # Scarce pools first; augmenting paths free flexible families when required.
 for slot in sorted(slots,key=lambda s:(len({find(c['family_id']) for c in pools[s[:2]]})-quotas[s[0]][s[1]],s)):
  assign(slot,set())
 if config.past_only:
  for slot in slots:
   if slot not in assignment:assign(slot,set(),True)
 def score(counter):return sum(abs(counter[k]-v) for k,v in targets.items())+sum(v for k,v in counter.items() if k not in targets)
 # Improve source targets only when hard constraints remain satisfied.
 changed=bool(targets)
 while changed:
  changed=False
  for slot,current in sorted(assignment.items()):
   for c in pools[slot[:2]]:
    family=find(c['family_id'])
    if family in owners and owners[family]!=slot:continue
    test=counts.copy();test[bucket(current)]-=1;test[bucket(c)]+=1
    if score(test)<score(counts):
     owners.pop(find(current['family_id']),None);owners[family]=slot;assignment[slot]=c;counts=test;changed=True;break
   if changed:break
 selected=tuple(assignment[s] for s in sorted(assignment,key=lambda s:(s[1]!='mcq',assignment[s]['primary_chapter'],s)))
 shortages=[]
 for ch in scope.chapters:
  for fmt in ('mcq','short'):
   actual=sum(c['primary_chapter']==ch and c['format']==fmt for c in selected)
   if actual<quotas[ch][fmt]:shortages.append(dict(chapter=ch,format=fmt,missing=quotas[ch][fmt]-actual,reason='범위·검토·중복 제약을 통과한 독립 가족 부족'))
 deviations=[dict(format=k[0],origin=k[1],mode=k[2],target=v,actual=counts[k],reason='장/형식/가족 제약 우선, 적격 출처로 보완') for k,v in targets.items() if counts[k]!=v]
 if config.past_only:
  for row in shortages:
   deviations.append(dict(row,reason='장별 목표 미달, 범위 내 같은 형식으로 재배정 시도'))
  shortages=[]
  for fmt,n in actual_counts(selected).items():
   if n<getattr(config,fmt):
    shortages.append(dict(format=fmt,missing=getattr(config,fmt)-n,reason='범위 내 검증된 독립 원문 부족'))
 for c in selected:
  if c['family_id'] in previous_families:deviations.append(dict(candidate_id=c['id'],reason='이전 버전 가족 재사용'))
 return Selection(selected,quotas,tuple(shortages),tuple(deviations),config)

def selection_report(selection):
 import json
 return '# 선정 보고\n\n기본 배합은 생성 정책이며 실제 출제 확률이 아니다.\n\n'+json.dumps(dict(requested=vars(selection.config),actual=actual_counts(selection.problems),
  sources={origin:sum(p['origin']==origin for p in selection.problems) for origin in ('past','web','new')},
  chapters={str(ch):actual_counts([p for p in selection.problems if p['primary_chapter']==int(ch)]) for ch in selection.quotas},
  quotas=selection.quotas,shortages=selection.shortages,deviations=selection.deviations),ensure_ascii=False,indent=2)+'\n'
