"""Deterministic family matching; source mix is an auditable soft target."""
from collections import Counter,defaultdict
from exam_plan import TIERS, candidate_facts, family_identities, plan_differences, plan_rows
from exam_trends import links
from exam_contract import (ExamConfig, ExamError, Selection, actual_counts, fingerprint,
                           stem_fingerprint, validate_candidate)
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

def _families(valid, profile=None):
 # Union semantic family and exact duplicate identities, including cross-origin copies.
 parent={c['family_id']:c['family_id'] for c in valid}
 def find(x):
  while parent[x]!=x:parent[x]=parent[parent[x]];x=parent[x]
  return x
 if profile is not None:
  for c, identities in family_identities(valid, profile):
   for alias in identities:
    parent.setdefault(alias, alias)
    parent[find(alias)] = find(c['family_id'])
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
 return {key:find(key) for key in parent}, seen


def _reused_families(previous, families, by_fingerprint):
    reused = set()
    for p in previous:
        if p['family_id'] in families:
            reused.add(families[p['family_id']])
        # Older history may carry family metadata without a complete payload.
        options = p.get('options')
        if (isinstance(p.get('problem_html'), str) and isinstance(options, list)
                and all(isinstance(o, dict) and isinstance(o.get('text'), str) for o in options)):
            match = by_fingerprint.get(fingerprint(p))
            if match is not None:
                reused.add(families[match])
    return {key for key, group in families.items() if group in reused}


def _v3_pool(candidates, scope, topics, config, previous_generated, rules, profile):
    seen, valid, facts = set(), [], {}
    for c in candidates:
        key = c.get('id')
        if not isinstance(key, str) or not key.strip():
            continue
        if key in seen:
            raise ExamError(f'{key}: 후보 ID 중복')
        seen.add(key)
        if c.get('hold_reason') or c.get('answer_status') == 'unresolved':
            continue
        errors = validate_candidate(c, scope, topics)
        # Drafts may omit their bindings. Fully reviewed rows must explain them.
        if errors:
            reviewed = not any(e.startswith(f'{key}: unreviewed ') for e in errors)
            binding_error = any(e.startswith((f'{key}: style_basis', f'{key}: source_refs')) for e in errors)
            if reviewed and binding_error:
                raise ExamError(' / '.join(errors))
            # Missing authoring metadata cannot mask independent evidence or design errors.
            metadata = ('selection_reason required', 'family_id required', 'priority', 'types',
                        'solution steps', 'minimum_steps', 'transformation')
            if reviewed and all(e.removeprefix(f'{key}: ') in metadata for e in errors):
                candidate_facts(c, rules, profile)
            continue
        if not config.allows(c):
            continue
        if c['mode'] == 'generated' and stem_fingerprint(c) in previous_generated:
            continue
        facts[key] = candidate_facts(c, rules, profile)
        valid.append(c)
    return valid, facts


def _match_plans(valid, facts, plans, family, previous_families, quotas, targets, past_only):
    """Match scarce slots first, then improve one slot at a time in plan order."""
    pools, by_format = defaultdict(list), defaultdict(list)
    planned = {p['topic_id'] for p in plans.values()}
    coverage, protected = {}, {}
    for c in valid:
        key = c['id']
        pools[c['primary_chapter'], c['format']].append(c)
        by_format[c['format']].append(c)
        f = facts[key]
        topic = ('topic', c['primary_topic_id'])
        coverage[key] = {('criterion', rule) for rule in f['criteria']}
        if c['primary_topic_id'] in planned:
            coverage[key].add(topic)
        protected[key] = coverage[key] | {('recent', p) for p in f['recent_patterns']}
        if f['tier'] in ('S', 'A'):
            protected[key].add(topic)

    assigned, owners = {}, {}

    def pool(slot, flexible):
        plan = plans[slot]
        fmt = plan['format']
        return by_format[fmt] if flexible else pools[plan['chapter'], fmt]

    def ranked(slot, flexible, *, replacing=False):
        # For a single replacement all other tier and mismatch counts cancel.
        # Adding to a below-target bucket reduces L1 by one, any other adds one.
        covered, counts = set(), Counter()
        for other, p in assigned.items():
            if other != slot:
                covered.update(protected[p['id']])
                counts[bucket(p)] += 1

        def rank(c):
            key = c['id']
            f = facts[key]
            delta = plan_differences(plans[slot], c, f)
            source = bucket(c)
            return (
                'chapter' in delta, TIERS.index(f['tier']),
                ('topic' in delta) + ('criteria' in delta), -len(coverage[key] - covered),
                ('level' in delta) + ('distractor_patterns' in delta),
                not f['recent'], not f['repeated'], c['family_id'] in previous_families,
                counts[source] >= targets.get(source, 0), key,
            )

        current = assigned[slot] if replacing else None
        if current:
            old_rank = rank(current)
            preserve = protected[current['id']] - covered
        for c in pool(slot, flexible):
            score = rank(c)
            if current and score[:-2] == old_rank[:-2] and not preserve <= protected[c['id']]:
                continue
            yield score, c

    def put(slot, c):
        if slot in assigned:
            del owners[family[assigned[slot]['family_id']]]
        assigned[slot] = c
        owners[family[c['family_id']]] = slot

    def assign(slot, visited, flexible=False, *, preserve_chapters=False):
        # A previously matched chapter stays fixed on the first overflow search.
        matched = slot in assigned and assigned[slot]['primary_chapter'] == plans[slot]['chapter']
        can_move = flexible and not (preserve_chapters and matched)
        # Avoid disturbing an earlier match when an independent family is available.
        occupied = []
        for _, c in sorted(ranked(slot, can_move)):
            group = family[c['family_id']]
            if group in visited:
                continue
            if group not in owners:
                put(slot, c)
                return True
            occupied.append((group, c))
        for group, c in occupied:
            if group in visited:
                continue
            visited.add(group)
            if assign(owners[group], visited, flexible, preserve_chapters=preserve_chapters):
                put(slot, c)
                return True
        return False

    def scarcity(slot):
        plan = plans[slot]
        candidates = pool(slot, False)
        available = {family[c['family_id']] for c in candidates}
        exact = {family[c['family_id']] for c in candidates
                 if not plan_differences(plan, c, facts[c['id']])}
        surplus = len(available) - quotas[plan['chapter']][plan['format']]
        # A lower-tier plan would otherwise take a stronger slot's only match.
        return surplus, TIERS.index(plan['priority_tier']), not exact, len(exact), slot

    for slot in sorted(plans, key=scarcity):
        assign(slot, set())
    if past_only:
        for preserve in (True, False):
            for slot in plans:
                if slot not in assigned:
                    assign(slot, set(), flexible=True, preserve_chapters=preserve)

    changed = True
    while changed:
        changed = False
        for slot in plans:
            if slot not in assigned:
                continue
            best = min((score, c) for score, c in ranked(slot, past_only, replacing=True)
                       if owners.get(family[c['family_id']], slot) == slot)[1]
            if best is not assigned[slot]:
                put(slot, best)
                changed = True

    order = sorted((s for s in plans if s in assigned),
                   key=lambda s: (plans[s]['format'] != 'mcq', assigned[s]['primary_chapter']))
    return tuple(dict(assigned[s], plan_id=s) for s in order)


def select_candidates(candidates,scope,topics,*,previous=(),rules=None,config=ExamConfig(),
                      plans: dict | None=None, profile: dict | None=None) -> Selection:
 if (plans is None) != (profile is None):
  raise ExamError("plans와 profile은 함께 제공해야 합니다")
 quotas=allocate_quotas(scope,config)
 targets=source_targets(config)
 previous=tuple(previous)
 previous_generated={stem_fingerprint(p) for p in previous
                     if p.get('mode')=='generated' and isinstance(p.get('problem_html'), str)}
 if plans is not None:
  if rules is None or set(plans) != {row['id'] for row in plan_rows(quotas)}:
   raise ExamError('v3 적용 기준과 최초 배정의 계획 ID 필요')
  valid,facts=_v3_pool(candidates,scope,topics,config,previous_generated,rules,profile)
  families,by_fingerprint=_families(valid,profile)
  previous_families=_reused_families(previous,families,by_fingerprint)
  selected=_match_plans(valid,facts,plans,families,previous_families,quotas,targets,config.past_only)
  return _result(selected,scope,quotas,targets,previous_families,config,v3=True)
 valid=[c for c in candidates if not validate_candidate(c,scope,topics) and config.allows(c) and not (c['mode']=='generated' and stem_fingerprint(c) in previous_generated)]
 criteria={c['id']:links(c,rules) for c in valid} if rules else {}
 def uncovered(c,covered):
  return -len(criteria[c['id']]-covered) if rules else 0
 families,_=_families(valid)
 previous_families={p['family_id'] for p in previous}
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
   pool.sort(key=lambda c:(families[c['family_id']] in owners, c['primary_chapter']!=slot[0],
                           used[c['primary_chapter']]-quotas[c['primary_chapter']]['total']))
  for c in pool:
   family=families[c['family_id']]
   if family in visited:continue
   visited.add(family);old=owners.get(family)
   if old is None or assign(old,visited,flexible):
    if slot in assignment:
     prev=assignment[slot];counts[bucket(prev)]-=1
     pf=families[prev['family_id']]
     if owners.get(pf)==slot:owners.pop(pf)
    assignment[slot]=c;owners[family]=slot;counts[bucket(c)]+=1;return True
  return False
 # Scarce pools first; augmenting paths free flexible families when required.
 for slot in sorted(slots,key=lambda s:(len({families[c['family_id']] for c in pools[s[:2]]})-quotas[s[0]][s[1]],s)):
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
    family=families[c['family_id']]
    if family in owners and owners[family]!=slot:continue
    test=counts.copy();test[bucket(current)]-=1;test[bucket(c)]+=1
    if score(test)<score(counts):
     owners.pop(families[current['family_id']],None);owners[family]=slot;assignment[slot]=c;counts=test;changed=True;break
   if changed:break
 selected=tuple(assignment[s] for s in sorted(assignment,key=lambda s:(s[1]!='mcq',assignment[s]['primary_chapter'],s)))
 return _result(selected,scope,quotas,targets,previous_families,config)


def _result(selected,scope,quotas,targets,previous_families,config,*,v3=False):
 counts=Counter(bucket(c) for c in selected)
 source_reason=('장·형식·독립 가족과 등급·계획·경향·이전 사용 우선, 적격 출처로 보완'
                if v3 else '장/형식/가족 제약 우선, 적격 출처로 보완')
 shortages=[]
 for ch in scope.chapters:
  for fmt in ('mcq','short'):
   actual=sum(c['primary_chapter']==ch and c['format']==fmt for c in selected)
   if actual<quotas[ch][fmt]:shortages.append(dict(chapter=ch,format=fmt,missing=quotas[ch][fmt]-actual,reason='범위·검토·중복 제약을 통과한 독립 가족 부족'))
 deviations=[dict(format=k[0],origin=k[1],mode=k[2],target=v,actual=counts[k],reason=source_reason) for k,v in targets.items() if counts[k]!=v]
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

REPORT_PREFIX = '# 선정 보고\n\n기본 배합은 생성 정책이며 실제 출제 확률이 아니다.\n\n'


def selection_report(selection):
 import json
 return REPORT_PREFIX+json.dumps(dict(requested=vars(selection.config),actual=actual_counts(selection.problems),
  sources={origin:sum(p['origin']==origin for p in selection.problems) for origin in ('past','web','new')},
  chapters={str(ch):actual_counts([p for p in selection.problems if p['primary_chapter']==int(ch)]) for ch in selection.quotas},
  quotas=selection.quotas,shortages=selection.shortages,deviations=selection.deviations),ensure_ascii=False,indent=2)+'\n'
