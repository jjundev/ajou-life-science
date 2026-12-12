"""Bind author-reviewed observations to criteria, then count the final selection."""
import re
import unicodedata
from collections import Counter, defaultdict

from exam_contract import ExamConfig, ExamError
from exam_sources import POLICY, local

OBS = POLICY + 'webquiz-observations.md'
STYLE = POLICY + 'webquiz-style.md'


def policy_template(repo, scope, manifest):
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
    return dict(version=2, observations=observations, criteria=[], type_targets=[],
                difficulty_targets=[], reason='')


def filled(row, *fields):
    return all(isinstance(row.get(k), str) and row[k].strip() for k in fields)


def validate_policy(repo, scope, manifest, policy, total=ExamConfig().total):
    if policy.get('version') != 2 or not filled(policy, 'reason'):
        raise ExamError('새 실행은 policy-summary version 2 및 목표 설정 이유 필요')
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
    for base in policy_template(repo, scope, manifest)['observations']:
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
