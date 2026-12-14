"""Validated boundaries for mixed-format, strictly scoped exam packs."""
from dataclasses import dataclass
from html.parser import HTMLParser
import hashlib
import html
import json
import re
import unicodedata

class ExamError(ValueError):
    pass

@dataclass(frozen=True)
class ExamConfig:
    mcq: int = 55
    short: int = 20
    past_only: bool = False

    def __post_init__(self):
        if any(type(n) is not int or n < 0 for n in (self.mcq, self.short)) or not self.total:
            raise ExamError('각 문항 수는 0 이상 정수, 합계는 1 이상이어야 합니다')
        if type(self.past_only) is not bool:
            raise ExamError('past_only는 boolean이어야 합니다')

    @property
    def total(self):
        return self.mcq + self.short

    def allows(self, c):
        if not self.past_only:
            return True
        if c.get('mode') != 'original' or c.get('transformation') or c.get('hold_reason'):
            return False
        refs = c['source_refs']
        if c['origin'] == 'web':
            return any(r['role'] == 'bank' and r['path'].endswith('/questions.json')
                       and r['locator'] == c.get('candidate_id', c['id']) for r in refs)
        if c['origin'] == 'past':
            return any(r['role'] == 'past_pdf' and re.fullmatch(
                rf"23, 24 소스/{c['primary_chapter']}강[^/]*[.](?i:pdf)",
                unicodedata.normalize('NFC', r['path'])) for r in refs)
        return False


def actual_counts(problems):
    return {fmt: sum(p['format'] == fmt for p in problems) for fmt in ('mcq', 'short')}


@dataclass(frozen=True)
class Scope:
    chapters: tuple[int, ...]
    @property
    def label(self):
        return f'{self.chapters[0]}장' if len(self.chapters)==1 else f'{self.chapters[0]}장-{self.chapters[-1]}장'

@dataclass(frozen=True)
class Selection:
    problems: tuple[dict, ...]
    quotas: dict[int, dict[str, int]]
    shortages: tuple[dict, ...]
    deviations: tuple[dict, ...]
    config: ExamConfig = ExamConfig()

def parse_scope(text, *, exclude=()):
    text=unicodedata.normalize('NFC',text)
    m=re.fullmatch(r'\s*([1-9]\d*)\s*장?\s*(?:[~～-]\s*([1-9]\d*)\s*장?\s*)?',text)
    if not m: raise ExamError('단일 장 또는 연속 범위를 입력하세요: 1장~6장')
    a,b=int(m[1]),int(m[2] or m[1])
    if b<a: raise ExamError('역순 범위')
    if (not isinstance(exclude, (list, tuple))
            or any(type(ch) is not int or not a < ch < b for ch in exclude)
            or len(set(exclude)) != len(exclude)):
        raise ExamError('제외할 장은 범위 양 끝 사이의 장 번호로 한 번씩 지정하세요')
    return Scope(tuple(ch for ch in range(a,b+1) if ch not in exclude))

def normalize_short(value, *, case_sensitive=True):
    value=unicodedata.normalize('NFC',value).strip()
    return value if case_sensitive else value.casefold()

def digest(value):
    return hashlib.sha256(json.dumps(value,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()).hexdigest()

def payload(c):
    return digest({k:c.get(k) for k in ('problem_html','options','answer')})

class _Options(HTMLParser):
    def __init__(self,markup):
        super().__init__(); self.count=0;self.level=0;self.stack=[];self.items=[];self.in_item=False;self.active=False;self.feed(markup)
    def handle_starttag(self,tag,attrs):
        attrs=dict(attrs)
        if tag in ('script','iframe','object','embed','style','input','form','details') or any(k.startswith('on') or k in ('hidden','data-correct') for k in attrs):self.active=True
        if any(re.match(r'\s*(?:[a-z]+:|//)',v,re.I) for k,v in attrs.items() if k in ('href','src','xlink:href') and not v.startswith('#')):self.active=True
        if tag in ('ul','ol'):
            self.stack.append(self.level)
            if 'choices' in attrs.get('class','').split(): self.level+=1
        if tag=='li' and self.level:
            self.count+=1;self.items.append('');self.in_item=True
    def handle_data(self,value):
        if self.in_item:self.items[-1]+=value
    def handle_endtag(self,tag):
        if tag=='li':self.in_item=False
        if tag in ('ul','ol') and self.stack: self.level=self.stack.pop()

def validate_candidate(c, scope, topics):
    errors=[]
    def need(ok,msg):
        if not ok: errors.append(f'{c.get("id","?")}: {msg}')
    for key in ('id','family_id','selection_reason','problem_html'):
        need(isinstance(c.get(key),str) and bool(c[key].strip()),key+' required')
    fmt=c.get('format'); need(fmt in ('mcq','short'),'format')
    need(c.get('origin') in ('web','past','new'),'origin')
    need(c.get('mode') in ('original','variant','generated'),'mode')
    need(c.get('primary_chapter') in scope.chapters,'primary chapter outside scope')
    required=c.get('required_chapters',[])
    need(isinstance(required,list) and bool(required) and all(type(x) is int and x in scope.chapters for x in required),'required chapters outside scope')
    need(c.get('primary_chapter') in required,'primary chapter not required')
    tids=c.get('topic_ids',[])
    need(bool(tids) and all(t in topics and topics[t].get('scope_status')=='included' and topics[t].get('chapter') in required for t in tids),'topic outside included scope')
    need(type(c.get('level')) is int and c['level'] in (1,2,3),'level')
    need(isinstance(c.get('priority'),list) and len(c['priority'])==5 and all(type(v) is bool for v in c['priority']),'priority')
    need(isinstance(c.get('types'),list) and bool(c['types']) and all(isinstance(t,str) and t.strip() for t in c['types']),'types')
    options=c.get('options',[]); answer=c.get('answer',{})
    parsed=_Options(c.get('problem_html',''))
    need(not parsed.active,'active or answer markup in question')
    if fmt=='mcq':
        ids=[o.get('id') for o in options if isinstance(o,dict)]
        need(len(options) in (4,5) and len(ids)==len(options) and all(isinstance(x,str) and x for x in ids) and len(set(ids))==len(ids),'options')
        need(all(isinstance(o.get('text'),str) and o['text'].strip() for o in options),'empty option')
        need(parsed.count==len(options),'problem option/model count')
        def option_text(value):
            value=re.sub(r'<[^>]+>','',value)
            value=re.sub(r'^\s*(?:[A-E][.)]|\([1-5]\))\s*','',html.unescape(value))
            return re.sub(r'\s+',' ',value).strip()
        need([option_text(x) for x in parsed.items]==[option_text(o.get('text','')) for o in options],'problem option/model text')
        need(answer.get('kind')=='choice' and answer.get('option_id') in ids,'choice answer')
    elif fmt=='short':
        need(options==[] and _Options(c.get('problem_html','')).count==0,'short options')
        need(answer.get('kind')=='short' and isinstance(answer.get('canonical'),str) and answer['canonical'].strip(),'short canonical')
        accepted=answer.get('accepted')
        need(isinstance(accepted,list) and bool(accepted) and all(isinstance(x,str) and x.strip() for x in accepted),'short accepted')
        need(type(answer.get('case_sensitive')) is bool,'case_sensitive')
    steps=c.get('solution_steps',[])
    need(isinstance(steps,list) and bool(steps) and all(isinstance(x,str) and x.strip() for x in steps),'solution steps')
    need(type(c.get('minimum_steps')) is int and c['minimum_steps']>0,'minimum_steps')
    for field in ('source_refs','style_basis'):
        refs=c.get(field,[])
        need(isinstance(refs,list) and bool(refs),field)
        for ref in refs:
            keys=('path','sha256','locator')+ (('criterion','application') if field=='style_basis' else ('role',))
            need(isinstance(ref,dict) and all(isinstance(ref.get(k),str) and ref[k].strip() for k in keys),field+' evidence')
    for field in ('scope','key','source','style','family'):
        r=c.get('review',{}).get(field,{})
        need(r.get('status')=='pass' and bool(r.get('evidence','').strip()),'unreviewed '+field)
    if c.get('mode')=='original': need(c.get('original_payload_sha256')==payload(c),'original payload mismatch')
    else: need(bool(c.get('transformation','').strip()),'transformation')
    return errors


def _design_text(value):
    return isinstance(value, str) and bool(value.strip())


def _distractor_errors(c, profile, original):
    errors = []
    distractors = c.get('distractors', {})
    option_ids = {option['id'] for option in c['options']}
    # A distractor is an option the question does not ask the reader to select.
    expected_ids = option_ids - {c['answer']['option_id']}
    if not isinstance(distractors, dict):
        return ['distractors must be an object']
    if distractors.keys() - expected_ids:
        errors.append('distractors must refer to options other than the answer key')
    if not original and expected_ids - distractors.keys():
        errors.append('distractors must cover every option other than the answer key')

    patterns = profile.get('patterns', {})
    pattern_ids = c.get('pattern_ids', [])
    evidence_ids = c.get('evidence_ids', [])
    rationale_fields = ('confusion', 'plausible_reason', 'rejection_reason', 'ambiguity_check')
    for option_id, entry in distractors.items():
        if not isinstance(entry, dict):
            errors.append(f'distractor {option_id} must be an object')
            continue
        for field in rationale_fields:
            if not _design_text(entry.get(field)):
                errors.append(f'distractor {option_id} {field} required')

        origin = entry.get('origin')
        pattern_id = entry.get('pattern_id')
        if origin == 'authored':
            if 'pattern_id' not in entry or pattern_id is not None:
                errors.append(f'authored distractor {option_id} requires null pattern_id')
        elif origin == 'observed':
            pattern = patterns.get(pattern_id, {}) if _design_text(pattern_id) else {}
            if (pattern.get('axis') != 'distractor' or pattern.get('status') not in ('single', 'repeated')
                    or not isinstance(pattern_ids, list) or pattern_id not in pattern_ids
                    or not isinstance(evidence_ids, list)
                    or not any(evidence_id in evidence_ids for evidence_id in pattern['evidence_ids'])):
                errors.append(f'observed distractor {option_id} requires a candidate-linked distractor pattern')
        else:
            errors.append(f'distractor {option_id} origin must be observed or authored')
    return errors


def _rejected_answer_errors(c, original):
    rejected = c.get('rejected_answers', [])
    if not isinstance(rejected, list):
        return ['rejected_answers must be a list']
    if not rejected:
        return [] if original else ['rejected_answers must include a representative wrong answer and reason']

    answer = c['answer']
    case_sensitive = answer.get('case_sensitive', True)
    accepted = {normalize_short(text, case_sensitive=case_sensitive)
                for text in [answer['canonical'], *answer.get('accepted', [])]}
    errors = []
    for wrong in rejected:
        if not isinstance(wrong, dict) or not all(_design_text(wrong.get(key)) for key in ('text', 'reason')):
            errors.append('rejected_answers require nonempty text and reason')
        elif normalize_short(wrong['text'], case_sensitive=case_sensitive) in accepted:
            errors.append('rejected answer conflicts with a canonical or accepted answer')
    return errors


def design_errors(c: dict, profile: dict) -> list[str]:
    """Check v3 answer design after the base candidate contract is validated."""
    original = c['mode'] == 'original'
    errors = []
    if original and c.get('original_payload_sha256') != payload(c):
        errors.append('original payload mismatch')
    if c['format'] == 'mcq':
        errors.extend(_distractor_errors(c, profile, original))
    elif c['format'] == 'short':
        errors.extend(_rejected_answer_errors(c, original))
    return [f'{c.get("id", "?")}: {error}' for error in errors]


def fingerprint(c):
    # Order-insensitive choices detect copied questions even when options are shuffled.
    value=unicodedata.normalize('NFC',re.sub(r'\s+',' ',re.sub(r'<ul class="choices">.*?</ul>','',c['problem_html'],flags=re.S))).strip()
    return digest([value,sorted(o['text'].strip() for o in c['options'])])

def _policy_errors(pack, problems):
    policy = pack.get('policy_summary', {})
    if not isinstance(policy, dict):
        return ['정책 형식 오류']
    version = policy.get('version')
    if 'version' in policy or 'trend_version' in pack:
        if (type(version) is not int or version not in (2, 3)
                or type(pack.get('trend_version')) is not int or pack['trend_version'] != version):
            return ['정책·경향 버전 불일치']
    fields = {'plan', 'evidence', 'patterns', 'conflicts'}
    if version != 3:
        bindings = {'primary_topic_id', 'evidence_ids', 'pattern_ids'}
        if ('plan_audit' in pack or fields.intersection(policy)
                or any('plan_id' in p or bindings.issubset(p) for p in problems)):
            return ['이전 정책에 v3 계획 혼재']
        return []
    if (not all(isinstance(policy.get(k), list) for k in fields)
            or not isinstance(pack.get('plan_audit'), dict) or not pack['plan_audit']):
        return ['v3 계획·감사 누락']
    ids = [row['id'] for row in policy['plan']]
    linked = [p.get('plan_id') for p in problems]
    if (not all(_design_text(key) for key in ids + linked) or len(set(ids)) != len(ids)
            or len(set(linked)) != len(linked) or not set(linked).issubset(ids)):
        return ['v3 plan_id 누락·중복·불일치']
    if any(p.get('hold_reason') or p.get('answer_status') == 'unresolved' for p in problems):
        return ['보류 또는 미확인 정답']
    return []


def validate_pack(pack):
    errors=[]
    try:
        scope=Scope(tuple(pack['scope']));problems=pack['problems']
        errors.extend(_policy_errors(pack, problems))
        if pack.get('schema_version')!=1 or pack.get('profile')!='exam' or pack.get('range')!=scope.label: errors.append('pack identity')
        data=pack['scope_data']
        expected=parse_scope(pack['range'], exclude=data.get('excluded_chapters', []))
        if (scope != expected or any(type(ch) is not int for ch in scope.chapters)
                or data.get('chapters') != pack['scope']):
            errors.append('pack scope')
        if type(pack.get('version')) is not int or pack['version']<1: errors.append('version')
        config = ExamConfig(**pack.get('config', {}))
        counts = actual_counts(problems)
        if not problems or pack.get('counts') != counts:
            errors.append('actual counts mismatch')
        for fmt, n in counts.items():
            if n > getattr(config, fmt) or (not config.past_only and n != getattr(config, fmt)):
                errors.append('requested counts mismatch')
        if config.past_only:
            missing = {fmt: getattr(config, fmt)-n for fmt, n in counts.items() if n < getattr(config, fmt)}
            reported = {row['format']: row['missing'] for row in pack['shortages']}
            if reported != missing or len(pack['shortages']) != len(missing):
                errors.append('기출 부족량 불일치')
        if [p['id'] for p in problems] != [f'p{i}' for i in range(1,len(problems)+1)]:
            errors.append('ordered unique ids required')
        if [p['format'] for p in problems] != ['mcq']*counts['mcq']+['short']*counts['short']:
            errors.append('format order mismatch')
        if any(not config.allows(p) for p in problems):
            errors.append('기출 전용 원문/근거 불일치')
        if len({p['family_id'] for p in problems})!=len(problems): errors.append('duplicate family')
        if len({fingerprint(p) for p in problems})!=len(problems): errors.append('duplicate payload')
        generated=[stem_fingerprint(p) for p in problems if p['mode']=='generated']
        if len(generated)!=len(set(generated)):errors.append('duplicate generated stem')
        topics={t['id']:t for t in pack['scope_data']['topics']}
        for p in problems: errors.extend(validate_candidate(p,scope,topics))
    except (KeyError,TypeError,IndexError,ValueError) as exc: errors.append('invalid pack: '+str(exc))
    return errors

def stem_fingerprint(c):
    return digest(unicodedata.normalize('NFC',re.sub(r'\s+',' ',re.sub(r'<(?:ul|ol) class="choices">.*?</(?:ul|ol)>','',c['problem_html'],flags=re.S))).strip())
