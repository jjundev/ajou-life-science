"""Validate v3 authoring slots and audit the final publication order."""
from collections import Counter

from exam_contract import ExamConfig, ExamError, actual_counts, design_errors
from exam_trends import compile_profile, coverage, filled, links, validate_policy

FORMATS = ('mcq', 'short')
TIERS = 'SABCD'


def plan_rows(quotas: dict) -> list[dict]:
    return [
        dict(id=f'C{ch}-{fmt}-{n:02d}', chapter=ch, format=fmt, topic_id='',
             priority_tier='', evidence_ids=[], criterion_ids=[], target_level=None,
             reasoning='', distractor_patterns=[], deviation_reason='')
        for fmt in FORMATS for ch in sorted(quotas)
        for n in range(1, quotas[ch][fmt] + 1)
    ]


def _ids(row, field, allowed, *, optional=False):
    values = row.get(field)
    if (not isinstance(values, list) or (not optional and not values)
            or any(not isinstance(v, str) or v not in allowed for v in values)
            or len(set(values)) != len(values)):
        raise ExamError(f"{row.get('id')}: {field} ID 오류 {values}")
    return set(values)


def _bindings(row, topic, chapter, profile, *, planning):
    evidence = _ids(row, 'evidence_ids', profile['by_id'])
    if any(profile['by_id'][i]['topic_id'] != topic or profile['by_id'][i]['chapter'] != chapter
           for i in evidence):
        raise ExamError(f"{row['id']}: 주 토픽·장과 근거 불일치")
    field = 'distractor_patterns' if planning else 'pattern_ids'
    patterns = _ids(row, field, profile['patterns'], optional=True)
    for key in sorted(patterns):
        pattern = profile['patterns'][key]
        distractor = pattern['axis'] == 'distractor'
        if (pattern['status'] not in ('single', 'repeated')
                or not evidence.intersection(pattern['evidence_ids'])
                or (planning and not distractor) or (distractor and row['format'] != 'mcq')):
            raise ExamError(f"{row['id']}: {field} 영역·근거 불일치 {key}")
    return evidence, patterns


def validate_plan(policy: dict, quotas: dict, topics: dict, rules: dict, profile: dict) -> dict[str,dict]:
    expected = {r['id']:r for r in plan_rows(quotas)}
    rows = policy.get('plan')
    if not isinstance(rows, list) or len(rows) != len(expected):
        raise ExamError('최초 배정과 계획 수 불일치')
    plans = {}
    for row in rows:
        if not isinstance(row, dict) or not filled(row, 'id', 'topic_id', 'reasoning'):
            raise ExamError('계획 ID·토픽·판단 방식 필요')
        key, ch, fmt = row['id'], row.get('chapter'), row.get('format')
        if (key in plans or key not in expected or type(ch) is not int
                or ch != expected[key]['chapter'] or fmt != expected[key]['format']):
            raise ExamError(f'{key}: 최초 배정과 계획 ID·장·형식 불일치')
        topic = row['topic_id']
        if (topic not in profile['tiers'] or topics.get(topic, {}).get('chapter') != ch
                or topics[topic]['scope_status'] != 'included'
                or row.get('priority_tier') != profile['tiers'][topic]):
            raise ExamError(f'{key}: 계획 토픽·등급 불일치')
        if (type(row.get('target_level')) is not int or row['target_level'] not in (1, 2, 3)
                or not isinstance(row.get('deviation_reason'), str)):
            raise ExamError(f'{key}: 목표 수준·이탈 사유 형식 오류')
        _bindings(row, topic, ch, profile, planning=True)
        for criterion in _ids(row, 'criterion_ids', rules):
            rule, _ = rules[criterion]
            if not rule['apply'] or rule['chapter'] != ch or rule['format'] not in ('any', fmt):
                raise ExamError(f'{key}: 적용 불가능한 기준 {criterion}')
        plans[key] = row
    return {key: plans[key] for key in expected}


def candidate_facts(problem: dict, rules: dict, profile: dict) -> dict:
    """After validate_candidate, bind v3 evidence once for matching and audit."""
    key = problem['id']
    ch = problem.get('primary_chapter')
    topic = problem.get('primary_topic_id')
    required = problem.get('required_chapters')
    chapters = {r['chapter'] for r, _ in rules.values()}
    if (type(ch) is not int or not isinstance(required, list) or ch not in required
            or any(type(n) is not int or n not in chapters for n in required)
            or type(problem.get('level')) is not int or problem['level'] not in (1, 2, 3)
            or problem.get('format') not in FORMATS):
        raise ExamError(f'{key}: 범위·수준·형식 오류')
    topics = _ids(problem, 'topic_ids', profile['tiers'])
    if not isinstance(topic, str) or topic not in topics:
        raise ExamError(f'{key}: primary_topic_id 오류')
    evidence, patterns = _bindings(problem, topic, ch, profile, planning=False)
    criteria = links(problem, rules)
    if not criteria:
        raise ExamError(f'{key}: 적용 기준 누락')
    errors = design_errors(problem, profile)
    if errors:
        raise ExamError(' / '.join(errors))
    distractors = {i for i in patterns if profile['patterns'][i]['axis'] == 'distractor'}
    if problem['mode'] != 'original' and problem['format'] == 'mcq':
        observed = {d['pattern_id'] for d in problem['distractors'].values() if d['origin'] == 'observed'}
        if observed != distractors:
            raise ExamError(f'{key}: 실제 오답과 pattern_ids 불일치')
    recent = evidence.intersection(profile['recent'])
    return dict(tier=profile['tiers'][topic], criteria=criteria, recent=recent,
                recent_patterns={i for i in patterns if recent.intersection(profile['patterns'][i]['evidence_ids'])},
                distractor_patterns=distractors,
                repeated={i for i in distractors if profile['patterns'][i]['status'] == 'repeated'})


def plan_differences(plan: dict, problem: dict, facts: dict) -> list[str]:
    """A required criterion or pattern cannot be replaced by an unrelated extra."""
    checks = (
        ('chapter', plan['chapter'] != problem['primary_chapter']),
        ('topic', plan['topic_id'] != problem['primary_topic_id']),
        ('criteria', not facts['criteria'].issuperset(plan['criterion_ids'])),
        ('level', plan['target_level'] != problem['level']),
        ('distractor_patterns', not facts['distractor_patterns'].issuperset(plan['distractor_patterns'])),
    )
    return [name for name, different in checks if different]


def _recent_report(plans, profile, actual):
    recent = set(profile['recent'])
    evidence = {k:sorted(recent.intersection(p['evidence_ids']))
                for k,p in sorted(profile['patterns'].items()) if recent.intersection(p['evidence_ids'])}
    target = {k for k,ids in evidence.items() for row in plans.values()
              if set(ids).intersection(row['evidence_ids'])
              and (profile['patterns'][k]['axis'] != 'distractor' or k in row['distractor_patterns'])}
    return dict(target=sorted(target), actual=sorted(actual), evidence=evidence,
                ratio=len(target & actual) / len(target) if target else None)


def family_identities(problems, profile):
    """Only an original's own source location supplies a second family name."""
    def location(row):
        return row['path'], row['sha256'], row['locator']

    sources = {(e['kind'], location(e)): e['family_id'] for e in profile['by_id'].values()
               if e.get('kind') in ('web', 'past') and e.get('family_id')}
    for p in problems:
        ids = {p['family_id']}
        if p.get('mode') == 'original':
            origin = p.get('origin')
            for ref in p.get('source_refs', []):
                if origin == 'web':
                    if ref['role'] != 'bank' or ref['locator'] != p.get('candidate_id', p.get('id')):
                        continue
                elif origin != 'past' or ref['role'] != 'past_pdf':
                    continue
                family = sources.get((origin, location(ref)))
                if family:
                    ids.add(family)
        yield p, ids


def audit_plan(problems: tuple[dict,...], plans: dict, rules: dict, profile: dict,
               config: ExamConfig) -> tuple[dict,list[str]]:
    errors, rows = [], []
    chapters = sorted({r['chapter'] for r, _ in rules.values()})
    by_chapter = {str(ch):[] for ch in chapters}
    by_criterion = {key:[] for key,(r, _) in rules.items() if r['apply']}
    levels = {str(ch):{'1':0, '2':0, '3':0} for ch in chapters}
    topics = {tier:set() for tier in TIERS}
    recent = set()
    assigned = {}
    seen = set()
    if actual_counts(plans.values()) != {fmt:getattr(config, fmt) for fmt in FORMATS}:
        errors.append('요청과 계획 형식별 수 불일치')
    families = set()
    for n, (p, identities) in enumerate(family_identities(problems, profile), 1):
        if families.intersection(identities):
            errors.append(f'p{n}: 원문 또는 후보 가족 중복')
        families.update(identities)
        key = p.get('plan_id')
        pid = f'p{n}'
        cid = p.get('candidate_id', p.get('id'))
        if (not isinstance(key, str) or key not in plans or key in assigned
                or not isinstance(cid, str) or cid in seen):
            errors.append(f'{pid}: plan_id 또는 문항 ID 누락·중복·불일치')
            continue
        seen.add(cid)
        plan = plans[key]
        if p.get('format') != plan['format']:
            errors.append(f'{pid}: 계획 형식 불일치')
            continue
        if not config.allows(p):
            errors.append(f'{pid}: 기출 전용 원문·근거 오류')
            continue
        try:
            facts = candidate_facts(p, rules, profile)
        except ExamError as exc:
            errors.append(str(exc))
            continue
        ch = p['primary_chapter']
        changes = plan_differences(plan, p, facts)
        reason = plan['deviation_reason'].strip() if changes else ''
        if 'chapter' in changes:
            if config.past_only:
                reason = '해당 장의 검증된 독립 원문 부족으로 범위 내 같은 형식 재배정'
            else:
                errors.append(f'{key}: 일반 모드 장 이동 불가')
        if changes and not reason:
            errors.append(f'{key}: 대체 사유 필요')
        assigned[key] = dict(problem_id=pid, actual_chapter=ch, differences=changes, reason=reason,
                             status='substituted' if changes else 'matched')
        by_chapter[str(ch)].append(pid)
        for criterion in facts['criteria']:
            by_criterion[criterion].append(pid)
        levels[str(ch)][str(p['level'])] += 1
        topics[facts['tier']].add(p['primary_topic_id'])
        recent.update(facts['recent_patterns'])

    shortages = dict(mcq=0, short=0)
    for key, plan in plans.items():
        if key not in assigned:
            shortages[plan['format']] += 1
            reason = '범위 내 검증된 독립 원문 부족' if config.past_only else '적격 문항 부족'
            assigned[key] = dict(problem_id=None, actual_chapter=None, differences=[],
                                 reason=reason, status='missing')
        rows.append(dict(plan_id=key, expected_chapter=plan['chapter'], **assigned[key]))
    counts = Counter(r['status'] for r in rows)
    if not problems or (counts['missing'] and not config.past_only):
        errors.append('무문항 또는 일반 모드 부족')
    if counts['matched'] + counts['substituted'] != len(problems):
        errors.append('계획과 실제 문항 일대일 대응 실패')
    return dict(rows=rows, matched=counts['matched'], substituted=counts['substituted'],
                missing=counts['missing'], shortages=shortages, by_chapter=by_chapter,
                by_criterion=by_criterion, tiers={k:len(v) for k,v in topics.items()},
                recent=_recent_report(plans, profile, recent), levels=levels), errors


def render_audit(report: dict) -> str:
    """Stable publication order for both the run and the versioned report."""
    def names(values):
        return ', '.join(values) or '없음'

    status = dict(matched='일치', substituted='대체', missing='미배정')
    labels = dict(chapter='장', topic='주 토픽', criteria='기준', level='수준',
                  distractor_patterns='오답 패턴')
    shortages = report['shortages']
    lines = ['', '## 사전 출제계획 대조', '',
             f"일치 {report['matched']}문항 · 대체 {report['substituted']}문항 · 미배정 {report['missing']}문항",
             f"부족 객관식 {shortages['mcq']}문항 · 단답형 {shortages['short']}문항", '']
    for row in report['rows']:
        target = f"{row['plan_id']} ({row['expected_chapter']}장)"
        actual = f"{row['problem_id']} ({row['actual_chapter']}장)" if row['problem_id'] else '없음'
        line = f"- {target} → {actual} · {status[row['status']]}"
        if row['differences']:
            line += ' · 차이 ' + names(labels[k] for k in row['differences'])
        if row['status'] != 'matched':
            line += ' · ' + (row['reason'] or '사유 필요')
        lines.append(line)
    lines.extend(['', '### 실제 배정과 근거', ''])
    for ch in sorted(report['by_chapter'], key=int):
        levels = report['levels'][ch]
        distribution = ' / '.join(f"{k}단계 {levels[k]}문항" for k in ('1','2','3'))
        lines.append(f"- {ch}장 · {names(report['by_chapter'][ch])} · {distribution}")
    for key in sorted(report['by_criterion']):
        lines.append(f"- 기준 {key} · {names(report['by_criterion'][key])}")
    lines.append('- 고유 주 토픽 · ' + ' / '.join(f"{k} {report['tiers'][k]}개" for k in TIERS))
    recent = report['recent']
    rate = '해당 없음' if recent['ratio'] is None else f"{recent['ratio']:.1%}"
    lines.append(f"- 최신 패턴 · 목표 {names(recent['target'])} · 실제 {names(recent['actual'])} · 달성률 {rate}")
    for key in sorted(recent['evidence']):
        lines.append(f"  - {key} · 근거 {names(recent['evidence'][key])}")
    return '\n'.join(lines) + '\n'


def policy_inputs(repo, scope, manifest, policy, topics, config, quotas):
    """The selector and the two publication checks consume the same validated inputs."""
    rules = validate_policy(repo, scope, manifest, policy, config.total)
    if policy['version'] == 2:
        return dict(rules=rules)
    profile = compile_profile(repo, scope, manifest, policy, topics)
    plans = validate_plan(policy, quotas, topics, rules, profile)
    return dict(rules=rules, profile=profile, plans=plans)


def policy_report(problems, policy, config, *, rules, plans=None, profile=None):
    trends, gaps = coverage(problems, rules, policy)
    if policy['version'] == 2:
        return None, trends, gaps
    audit, errors = audit_plan(problems, plans, rules, profile, config)
    return audit, render_audit(audit) + trends, gaps + errors
