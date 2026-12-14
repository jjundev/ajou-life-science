"""Bind author-reviewed observations to criteria, then count the final selection."""
import re
import unicodedata
from collections import Counter, defaultdict

from datetime import date
from itertools import combinations
from pathlib import Path

from exam_contract import ExamConfig, ExamError, Scope
from exam_sources import POLICY, assessment_refs, local, sha

OBS = POLICY + 'webquiz-observations.md'
STYLE = POLICY + 'webquiz-style.md'


def policy_template(repo, scope, manifest, *, version: int = 2) -> dict:
    if type(version) is not int or version not in (2, 3):
        raise ExamError('policy-summary version 2 또는 3 필요')
    sources = {s['path']: s for s in manifest['sources']}
    text = local(repo, OBS).read_text(encoding='utf-8')
    sections = set(map(int, re.findall(r'^###\s+(\d+)장 원본 관찰[ \t]*$', text, re.M)))
    observations = []
    for ch in scope.chapters:
        path = STYLE if ch <= 3 else OBS
        observations.append(dict(
            id=f'web-{ch}', chapter=ch, kind='web', path=path,
            sha256=sources[path]['sha256'],
            locator='1~3장 공통 집계 §1·2' if ch <= 3 else f'{ch}장 원본 관찰',
            status='present' if ch <= 3 or ch in sections else 'missing',
            finding=''))
    policy = dict(version=version, observations=observations, criteria=[], type_targets=[],
                  difficulty_targets=[], reason='')
    if version == 3:
        policy.update(evidence=[], patterns=[], conflicts=[], plan=[])
    return policy


def filled(row, *fields):
    return all(isinstance(row.get(k), str) and row[k].strip() for k in fields)


def validate_policy(repo, scope, manifest, policy, total=ExamConfig().total):
    version = policy.get('version')
    if type(version) is not int or version not in (2, 3) or not filled(policy, 'reason'):
        raise ExamError('policy-summary version 2 또는 3 및 목표 설정 이유 필요')
    sources = {s['path']: s for s in manifest['sources']}
    observations = {}
    for o in policy['observations']:
        if (not filled(o, 'id', 'locator', 'finding', 'path', 'sha256')
                or o['id'] in observations or o['chapter'] not in scope.chapters
                or o['kind'] not in ('web', 'past', 'teaching')
                or o['status'] not in ('present', 'missing')):
            raise ExamError('관찰 ID·장·출처·판독 결과 확인 필요')
        row = sources.get(o['path'])
        if not row or row['status'] != 'present' or row['sha256'] != o['sha256']:
            raise ExamError('관찰 근거 manifest 불일치: ' + o['id'])
        path = unicodedata.normalize('NFC', row['path'])
        ch = o['chapter']
        if o['kind'] == 'past':
            if row['role'] != 'past_pdf' or not path.startswith(f'23, 24 소스/{ch}강'):
                raise ExamError('기출 관찰은 해당 장 원본 PDF 필요: ' + o['id'])
        elif o['kind'] == 'web':
            if not (path.startswith(POLICY) or path.startswith(f'웹과제/{ch}장/')):
                raise ExamError('웹과제 관찰 출처 불일치: ' + o['id'])
        elif row['role'] not in ('teaching', 'bank_evidence'):
            raise ExamError('강의 관찰 출처 불일치: ' + o['id'])
        observations[o['id']] = o
    for base in policy_template(repo, scope, manifest, version=version)['observations']:
        actual = observations.get(base['id'], {})
        if any(actual.get(k) != v for k, v in base.items() if k != 'finding'):
            raise ExamError('장별 관찰 누락 또는 불일치: ' + base['id'])

    rules = {}
    for r in policy['criteria']:
        if not filled(r, 'id', 'criterion', 'reason') or r['id'] in rules:
            raise ExamError('기준 ID·판별 기준·이유 확인 필요')
        o = observations.get(r['observation_id'])
        if (not o or o['chapter'] != r['chapter'] or o['status'] != 'present'
                or r['format'] not in ('mcq', 'short', 'any') or type(r['apply']) is not bool):
            raise ExamError('기준의 관찰·장·형식·적용 여부 오류: ' + r['id'])
        target = r['target']
        if target is not None and not (isinstance(target, list) and len(target) == 2
                and all(type(n) is int for n in target) and 0 <= target[0] <= target[1] <= total):
            raise ExamError('목표는 null 또는 [최소, 최대]: ' + r['id'])
        rules[r['id']] = (r, o)
    used = {r['observation_id'] for r, o in rules.values()}
    for o in observations.values():
        if o['status'] == 'present' and o['id'] not in used:
            raise ExamError('관찰별 적용 또는 비적용 기준 필요: ' + o['id'])
    if {r['chapter'] for r, o in rules.values() if r['apply']} != set(scope.chapters):
        raise ExamError('모든 장에 적용 기준 필요. 관찰 절 누락 시 대체 근거 등록')
    return rules


def links(problem, rules):
    ids = set()
    for ref in problem['style_basis']:
        key = ref.get('criterion_id')
        if key not in rules:
            raise ExamError(problem['id'] + ': 알 수 없는 criterion_id ' + str(key))
        r, o = rules[key]
        if (not r['apply'] or problem['primary_chapter'] != r['chapter']
                or r['format'] not in ('any', problem['format'])
                or ref['criterion'] != r['criterion']
                or any(ref[k] != o[k] for k in ('path', 'sha256', 'locator'))):
            raise ExamError(problem['id'] + ': 기준·출처·장·형식 불일치 ' + key)
        ids.add(key)
    return ids


def coverage(problems, rules, policy):
    hits = defaultdict(list)
    levels = Counter()
    for i, p in enumerate(problems, 1):
        for key in links(p, rules):
            hits[key].append(f'p{i}')
        levels[p['primary_chapter'], p['level']] += 1
    lines = ['', '## 장별 출제 경향 반영', '한 문항은 서로 다른 기준에 중복 집계할 수 있습니다.', '']
    for o in policy['observations']:
        if o['status'] == 'missing':
            lines.append(f"- {o['chapter']}장 관찰 절 누락 · {o['finding']}")
    errors = []
    chapters = set()
    for key, (r, o) in rules.items():
        ch = r['chapter']
        chapters.add(ch)
        n, target = len(hits[key]), r['target']
        gap = r['apply'] and (not n or (target is not None and not target[0] <= n <= target[1]))
        reason = r.get('deviation_reason', '') if gap else ''
        if gap and not filled(r, 'deviation_reason'):
            errors.append(key + ': 미반영 또는 목표 차이 사유 필요')
            reason = '사유 필요'
        goal = '비적용' if not r['apply'] else ('정성' if target is None else f'{target[0]}~{target[1]}')
        lines.extend([f"- {ch}장 {o['kind']} · {o['path']} ({o['locator']}) · {o['finding']}",
                      f"  - {key} {r['criterion']} ({r['format']}) · {r['reason']}",
                      f"  - 목표 {goal} / 실제 {n}문항 {' '.join(hits[key])} {reason}".rstrip()])
    for ch in sorted(chapters):
        lines.append(f"- {ch}장 난이도 " + ' / '.join(f"level {i} {levels[ch,i]}문항" for i in (1,2,3)))
    return '\n'.join(lines) + '\n', errors


AXES = ('stem', 'concept', 'reasoning', 'distractor', 'material', 'reuse')


def _independent(rows):
    known = [r for r in rows if r['kind'] in ('web', 'past')
             and r.get('assessment_id') and r.get('family_id')]
    return any(a['assessment_id'] != b['assessment_id'] and a['family_id'] != b['family_id']
               and (not a.get('path') or (a['path'], a['locator']) != (b.get('path'), b['locator']))
               for a, b in combinations(known, 2))


def evidence_tier(rows: list[dict]) -> str:
    emphasis = {r['emphasis'] for r in rows if r['kind'] == 'teaching'}
    if 'exam' in emphasis:
        return 'S'
    if _independent(rows):
        return 'A'
    if any(r['kind'] in ('web', 'past') for r in rows):
        return 'B' if 'lecture' in emphasis else 'C'
    if emphasis & {'lecture', 'core'}:
        return 'D'
    raise ExamError('등급 근거 없음: ' + ', '.join(r['id'] for r in rows))


def _interval(row):
    value = row['date']
    try:
        if isinstance(value, str) and re.fullmatch('[0-9]{4}', value):
            return date(int(value), 1, 1), date(int(value), 12, 31)
        if isinstance(value, str) and re.fullmatch('[0-9]{4}-[0-9]{2}-[0-9]{2}', value):
            day = date.fromisoformat(value)
            return day, day
    except ValueError:
        pass
    raise ExamError('날짜 오류: ' + row['id'])


def recent_ids(rows: list[dict]) -> set[str]:
    groups = defaultdict(dict)
    for r in rows:
        if (r['kind'] not in ('web', 'past') or not r['assessment_id'] or not r['date']
                or r['series'] == 'unknown' or r['date_kind'] == 'unknown'):
            continue
        group = groups[r['chapter'], r['series'], r['date_kind']]
        span = _interval(r)
        previous, ids = group.setdefault(r['assessment_id'], (span, set()))
        if previous != span:
            raise ExamError('회차 날짜 불일치: ' + r['id'])
        ids.add(r['id'])
    recent = set()
    for group in groups.values():
        if len(group) >= 2:
            ordered = sorted(group.values(), key=lambda pair: pair[0][1])
            (start, _), ids = ordered[-1]
            if start > ordered[-2][0][1]:
                recent.update(ids)
    return recent


def _bind(row, obs, source, refs):
    key = row['id']
    ch = row['chapter']
    path = unicodedata.normalize('NFC', source['path'])
    if (obs.get('status') != 'present' or not filled(obs, 'finding')
            or any(obs.get(k) != row[k] for k in ('chapter', 'kind', 'locator'))
            or any(k in row and row[k] != source[k] for k in ('path', 'sha256'))):
        raise ExamError('원문 관찰 불일치: ' + key)
    bound = dict(row, path=source['path'], sha256=source['sha256'])
    fields = ('assessment_id', 'series', 'date', 'date_kind')
    if row['kind'] == 'teaching':
        if (source['role'] not in ('teaching', 'bank_evidence') or path.startswith('복습노트/')
                or row['emphasis'] not in ('exam', 'lecture', 'core', None)
                or any(row[k] is not None for k in (*fields, 'family_id'))):
            raise ExamError('강의 근거 오류: ' + key)
        return bound

    if (row['emphasis'] is not None or not filled(row, 'family_id')
            or row['date_kind'] not in ('assessment', 'capture', 'unknown')
            or (row['date'] is None and row['date_kind'] != 'unknown')):
        raise ExamError('평가 근거 오류: ' + key)
    if row['date'] is not None:
        _interval(row)
    if row['kind'] == 'web':
        ref = refs.get(row['locator'])
        if (not ref or row['series'] != 'web'
                or any(ref[k] != bound[k] for k in ('chapter','path','sha256','assessment_id','date'))
                or ('date_kind' in obs and obs['date_kind'] != row['date_kind'])):
            raise ExamError('웹과제 문항 불일치: ' + key)
        return {**bound, **ref}

    if (row['kind'] != 'past' or source['role'] != 'past_pdf'
            or not path.startswith(f'23, 24 소스/{ch}강')
            or not re.fullmatch(r'p[1-9][0-9]*:q[1-9][0-9]*', row['locator'])
            or row['series'] not in ('midterm', 'final', 'unknown')
            or row['date_kind'] == 'capture'
            or (row['assessment_id'] is not None and not filled(row, 'assessment_id'))
            or any(obs.get(k) != row[k] for k in fields)):
        raise ExamError('기출 PDF 위치·회차 불일치: ' + key)
    return bound


def _linked(item, by_id, key):
    ids = item.get('evidence_ids')
    if (not isinstance(ids, list) or not ids
            or any(not isinstance(i, str) or i not in by_id for i in ids)
            or len(set(ids)) != len(ids)):
        raise ExamError(f'{key} 근거 ID 오류: {ids}')
    return [by_id[i] for i in ids]


def _patterns(items, by_id):
    patterns = {}
    for item in items:
        key = item.get('id')
        if (not filled(item, 'id', 'label') or key in patterns or key.startswith('none:')
                or item.get('axis') not in AXES):
            raise ExamError(f'경향 ID·영역 오류: {key}')
        rows = _linked(item, by_id, key)
        sources = {(r['path'], r['locator']): {k:r[k] for k in ('kind','path','sha256','locator')}
                   for r in rows}
        patterns[key] = dict(item, status='repeated' if _independent(rows) else 'single',
                             sources=list(sources.values()))
    for axis in AXES:
        if not any(p['axis'] == axis for p in patterns.values()):
            key = 'none:' + axis
            patterns[key] = dict(id=key, axis=axis, label='표본 없음', status='none',
                                 sources=[], evidence_ids=[])
    return patterns


def _check_conflicts(items, by_id, observations):
    resolved = set()
    for item in items:
        rows = _linked(item, by_id, '상충')
        ids = {r['observation_id'] for r in rows}
        if len(ids) < 2 or not filled(item, 'reason'):
            raise ExamError(f"상충 관찰 양쪽 근거와 채택 이유 필요: {item['evidence_ids']}")
        resolved.update(frozenset(pair) for pair in combinations(ids, 2))
    for obs in observations.values():
        others = obs.get('conflicts_with', [])
        if not isinstance(others, list) or not all(isinstance(o, str) for o in others):
            raise ExamError('상충 관찰 목록 오류: ' + obs['id'])
        for other in others:
            if frozenset((obs['id'], other)) not in resolved:
                raise ExamError(f"상충 관찰 누락: {obs['id']} / {other}")


def compile_profile(repo: Path, scope: Scope, manifest: dict, policy: dict, topics: dict) -> dict:
    for field in ('observations', 'evidence', 'patterns', 'conflicts'):
        records = policy.get(field)
        if not isinstance(records, list) or not all(isinstance(r, dict) for r in records):
            raise ExamError('근거 자료 목록 필요: ' + field)
    included = {k:t for k,t in topics.items()
                if t['scope_status'] == 'included' and t['chapter'] in scope.chapters}
    observations = {o['id']:o for o in policy['observations']}
    sources = {s['path']:s for s in manifest['sources'] if s['status'] == 'present'}
    refs = assessment_refs(repo, scope)
    by_id, locations, sessions = {}, {}, {}
    by_topic = defaultdict(list)
    checked = set()
    for r in policy['evidence']:
        key = r.get('id')
        if (not filled(r, 'id', 'topic_id', 'observation_id', 'locator') or key in by_id
                or not {'chapter','kind','assessment_id','series','date','date_kind','family_id','emphasis'} <= r.keys()
                or r['topic_id'] not in included or included[r['topic_id']]['chapter'] != r['chapter']):
            raise ExamError(f'근거 ID·토픽·필드 오류: {key}')
        obs = observations.get(r['observation_id'], {})
        source = sources.get(obs.get('path'))
        if not source or source['sha256'] != obs.get('sha256'):
            raise ExamError('근거 manifest 불일치: ' + key)
        if source['path'] not in checked:
            path = local(repo, source['path'])
            if not path.is_file() or sha(path) != source['sha256']:
                raise ExamError('근거 변경: ' + key)
            checked.add(source['path'])
        row = _bind(r, obs, source, refs)
        position = (row['path'], row['locator'])
        metadata = tuple(row[k] for k in ('kind', 'series', 'date', 'date_kind'))
        identity = (*metadata, row['assessment_id'], row['family_id'])
        if locations.setdefault(position, identity) != identity:
            raise ExamError('동일 위치의 회차·가족 불일치: ' + key)
        if row['assessment_id'] and sessions.setdefault(row['assessment_id'], metadata) != metadata:
            raise ExamError('동일 회차 정보 불일치: ' + key)
        by_id[key] = row
        by_topic[row['topic_id']].append(row)

    tiers = {}
    for topic in included:
        if not by_topic[topic]:
            raise ExamError('토픽 근거 누락: ' + topic)
        tiers[topic] = evidence_tier(by_topic[topic])
    _check_conflicts(policy['conflicts'], by_id, observations)
    return dict(by_id=by_id, tiers=tiers, recent=sorted(recent_ids(list(by_id.values()))),
                patterns=_patterns(policy['patterns'], by_id), conflicts=policy['conflicts'])
