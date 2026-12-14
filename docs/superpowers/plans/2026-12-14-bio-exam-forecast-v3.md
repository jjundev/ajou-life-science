# 생명과학 시험 예상문제의 근거 기반 선정과 출제계획 검증 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 최신 웹과제·시험 기출·강의 근거를 종합해 문항을 선정하고, 사전 계획에서 최종 문항과 오답 보기까지 근거가 유지되는지 검증한다.

**Architecture:** 기존 `prepare → select → build → check` 흐름에 정책 v3를 연결한다. 저작자가 원자료를 읽고 관찰·계획·후보를 작성하면 Python이 근거의 독립성, 배정 제약, 계획과 결과의 차이를 계산한다. 이전 발행본의 검사 경로와 두 문제판·해설의 렌더링 계약은 유지한다.

**Tech Stack:** Python 3.10+, 표준 라이브러리, 기존 jsonschema, pytest, Playwright Chromium.

**Spec:** [2026-12-14 grill-yourself 확정 설계 요약](#v3-spec) · [기존 기본 설계](../specs/2026-10-15-bio-exam-forecast-design.md) · [현행 출제 계약](../../../.agents/skills/bio-exam-forecast/references/pack-contract.md). 충돌 시 아래 v3 결정과 현행 가변 문항 수·두 문제판 계약을 적용한다.

## Global Constraints

- Python 3.10 이상. 새 패키지, 외부 API, DB, 스케줄러를 추가하지 않는다.
- 기존 CLI 및 `--mcq 55 --short 20` 기본값을 유지한다. 각각 0 이상 정수이며 합계는 1 이상이다.
- 범위는 단일 장 또는 연속 범위다. 모든 보기·그림까지 범위 내 지식으로 풀 수 있어야 한다.
- 장별 균등 배정과 형식별 최대 나머지 배정을 유지한다. 출처 목표는 일반 모드의 보조 기준이다.
- `--past-only`는 검증된 시험 기출·웹과제 원문만 허용한다. 발문·수치·조건·보기 순서·그림·정답을 보존한다. 같은 형식으로 범위 내 재배정 후 부족량을 공개한다. 합계 0이면 중단한다.
- 신청 수를 채우지 못한 일반 모드는 빌드를 막는다. 가족 중복, 이전 생성 발문 재사용, 미검토·정답 불명·보류 후보는 허용하지 않는다.
- `pack.schema_version=1` 유지. 신규 실행에 `policy_summary.version=3`, `trend_version=3` 적용. 무버전·v2 발행본 및 기존 실행은 원래 규칙으로 읽는다.
- 기존 연습형·시험형·상세 해설, 네 검토, 두 화면 크기와 두 테마, 문제·해설 합계 수정 최대 2회를 보존한다.
- 자동 테스트는 임시 합성 저장소만 쓴다. 실제 원자료·과거 발행본·사용자 작업은 읽기 전용이다. 정식 시험 생성·발행·푸시는 범위 밖이다.
- 아래 커밋은 구현 단계의 작업 경계다. 커밋 권한이 있을 때만 해당 경로의 변경을 분리해 커밋한다.

## Review Focus

1. **F1** 같은 평가의 다른 두 문제와 서로 다른 평가에 복제된 한 문제를 모두 독립 재등장으로 오인하지 않는다. Task 1.
2. **F2** 같은 연도만 아는 기출과 일자까지 아는 기출의 순서를 임의로 정하지 않는다. Task 1.
3. **F3** 부정형에서 사실인 진술도 정답이 아닌 보기일 수 있다. 오답 판정은 발문의 요구와 선택 키를 따른다. Task 2.
4. **F4** 기출 전용 재배정에서 실제 장이 바뀌어도 최초 계획 ID와 최종 번호가 연결되고 원래 장의 경향 달성으로 집계되지 않는다. Task 4.
5. **F5** 선정 후 새 원본 PDF가 처음 등장하면 이전 manifest에 경로가 없어도 재준비를 요구한다. 범위 밖 추가는 무시한다. Task 5.

---

<a id="v3-spec"></a>
## v3 설계와 범위

2026-12-14 대화의 결정 #1~10을 적용한다. #11과 #12는 기본안으로 확정했다. 실전 대비를 우선하고, 높은 근거 등급의 기출은 과거 세트에 사용됐어도 다시 선정할 수 있다. 같은 세트에서 한 가족은 한 번만 사용한다. 적중률 향상은 이 작업의 검증 결과로 주장하지 않는다.

| 결정 | 구현 결과 | 확인 위치 |
|---|---|---|
| 장별 관찰을 범위 전체에서 종합 | 발문·개념·추론·오답·자료·재출제별 단일 관찰, 반복 경향, 출처 구분 | Task 1, 3 |
| 근거 통합과 최신성 | S→A→B→C→D, 비교 가능한 평가 회차에만 최신성 우대 | Task 1, 4 |
| 오답 설계 | 실제 관찰과 새 설계를 구분하고 단답 허용답 충돌 확인 | Task 2 |
| 사전 계획 | 저작 전에 요청 수만큼 계획을 세워 최종 문항과 일대일 대응 | Task 3, 4 |
| 선정·사후 검사 | 후보 재배정과 출처 조정 후 계획 일치·대체·부족, 근거 및 미반영 이유 재계산 | Task 4, 5 |
| 기존 동작 보존 | 같은 UI와 해설 인계, 독립 풀이 자료의 비노출, 수정 횟수 및 입력 무효화 | Task 5, 6 |

임의 100점 배점, 장별 차등, 전략 옵션, 개인 약점, 공부 우선순위 보고서는 제외한다. 연도·회차 분리와 미래 자료 누출 방지가 필요한 백테스트는 별도 설계로 남긴다.

## 파일 지도와 실행 준비

아래 파일 경로는 모두 저장소 루트의 `.agents/skills/bio-exam-forecast/` 기준이다. 테스트 코드 블록은 명시된 합성 입력을 준비한 후 검사할 핵심 단언이다. 줄 번호는 계획 작성 시점 `20d0b6e1`의 탐색 기준이다. `.claude/skills/bio-exam-forecast`는 같은 폴더를 가리킨다.

| 파일 | 책임 |
|---|---|
| `scripts/exam_sources.py` | 원자료 식별, 평가 회차·날짜 근거, 새 PDF 감지 |
| `scripts/exam_trends.py` | 관찰 검증, 독립성·등급·최신성 판정, 범위 종합 |
| `scripts/exam_contract.py` | 보기·단답 계약과 pack 버전 일관성 |
| `scripts/exam_plan.py` 신규 | 계획 검증, 최종 문항과 대조, 결과 집계 |
| `scripts/exam_selection.py` | 기존 가족 매칭 재사용, v3 순위와 교체 제한 |
| `scripts/exam_cli.py`, `scripts/exam_build.py`, `scripts/exam_check.py` | 신규 실행 전환, 저장, 재검산, 무효화 |
| `../bio-problem-explain/scripts/mpe_exam.py` | 별도 프로세스의 명시적 모듈 목록에 exam_plan 등록. 해설 기능은 그대로 유지 |
| `SKILL.md`, `references/{authoring,selection,pack-contract,verification}.md` | 저작자 판단, 선정 규칙, 데이터 계약, 검토 절차 |
| `tests/exam_fixtures.py`, `tests/test_*.py` | 합성 원자료와 단계별 회귀 검증. 신규 테스트 파일은 각 Task에 명시 |

저장소 루트의 같은 셸에서 실행한다. 새 셸에서는 아래 변수를 다시 설정하고 최초 기준선 로그 경로를 유지한다.

```bash
S=.agents/skills/bio-exam-forecast
P="$PWD/.venv-question-bank/bin/python"
LOG=$(mktemp -d)
"$P" -c 'import pytest, jsonschema, playwright.sync_api'
git status --short
```

### Task 1: 독립 근거와 최신성 판정

**Files:**
- Modify: `scripts/exam_sources.py:50-83,89-117`, `scripts/exam_trends.py:13-83`, `references/authoring.md:19-23`
- Test: 신규 `tests/test_evidence.py`, 신규 `tests/test_recency.py`, `tests/test_sources.py`, `tests/exam_fixtures.py`

**Interfaces:**
- Consumes: `inventory(repo, scope) -> dict`, `web_candidates(repo, scope) -> tuple[list, list]`, `validate_policy(repo, scope, manifest, policy, total=75) -> dict`의 기존 근거 검증.
- Produces: `exam_sources.assessment_refs(repo: Path, scope: Scope) -> dict[str, dict]` (웹 원문 ID별 자료), `exam_trends.evidence_tier(rows: list[dict]) -> str`, `recent_ids(rows: list[dict]) -> set[str]`, `compile_profile(repo: Path, scope: Scope, manifest: dict, policy: dict, topics: dict) -> dict`. 오류는 식별자를 포함한 `ExamError`.

- [ ] **Step 1: 수정 전 기준선을 남긴다.** 아래 두 명령의 종료 코드, 실패 node ID와 원인을 각각 기록한다. 수집 실패는 환경부터 복구한다. 저장소 전체 탐색은 숨김 폴더의 스킬 테스트를 빠뜨릴 수 있다.

```bash
"$P" -m pytest -q "$S/tests" --tb=short > "$LOG/skill.before" 2>&1
"$P" -m pytest -q --tb=short > "$LOG/repo.before" 2>&1
```

- [ ] **Step 2: 근거와 날짜의 실패 테스트를 작성한다.** `tests/exam_fixtures.py`에 `ev(id: str, kind: str, **fields) -> dict`를 만든다. 기본값은 1장 t1, 같은 평가 종류, 서로 다른 회차·원문 가족, 날짜 미상이다. 평가 자료 쌍은 같은 장·개념으로 고정한다. 아래는 테스트별 핵심 단언이다.

```python
# test_tiers (E01~05), test_independence (E06~07, F1)
w, p = ev("w","web"), ev("p","past")
assert [evidence_tier(x) for x in (
    [ev("s","teaching",emphasis="exam")], [w,p],
    [w,ev("b","teaching",emphasis="lecture")], [w],
    [ev("d","teaching",emphasis="core")])] == list("SABCD")
assert evidence_tier([w,dict(p,family_id=w["family_id"])]) == "C"
assert evidence_tier([w,dict(w,id="w2",family_id="other")]) == "C"
assert evidence_tier([w,ev("copy","card")]) == "C"
# test_recency_by_series (R01~03, F2), 각 쌍은 서로 다른 회차
assert recent_ids([old_web, new_web]) == {new_web["id"]}
assert recent_ids([past_2023, past_2024]) == {past_2024["id"]}
assert recent_ids([past_2024, past_2024_day, undated]) == set()
assert recent_ids([old_web, past_2024]) == set()
```

- [ ] **Step 3: 실제 검증 경계를 합성 자료로 고정한다.** `test_sources.py::test_selected_is_not_answer_and_bank_assets`의 4보기 은행을 재사용한다. `test_evidence_binding`에서 E09는 경로·SHA·다른 장·없는 문항을 각각 `pytest.raises(ExamError)`로, E10은 답 미확정·충돌 후보에 `assert id_ not in refs`로 검사한다. 검토된 `reasoned`는 공식 답 미확인 상태로 유지한다. `test_clock_and_conflict`에서 R04는 `os.utime` 전후 `assert before == after`, R05는 상충 관찰의 양쪽 ID·채택 이유 누락 시 예외, R06은 `assert recent_ids([ch7, ch18]) == set()`을 검사한다.
- [ ] **Step 4: 실패 확인.** `"$P" -m pytest -q "$S/tests"/test_{evidence,recency,sources}.py`에서 새 API 누락 또는 해당 단언 실패를 확인한다.
- [ ] **Step 5: 출처를 연결한다.** `exam_sources.py`의 기존 complete 검사와 보류 필터를 공유한다. `answer_status=unresolved` 또는 `analysis.issues`가 있는 문항은 참조와 원문 후보에서 모두 제외한다. 웹은 `assessment.id/date`, 문항 ID, `analysis.option_diagnostics`와 답 상태를 불러온다. 캡처일이면 `date_kind=capture`로 기록한다. 기출은 해당 장 원본 PDF 쪽·문항과 검토자가 확인한 회차만 사용한다. 복습 카드와 공통 MD는 발견·설명용이다. 기존 수집기는 여전히 미검토 초안을 반환한다.
- [ ] **Step 6: 관찰과 근거를 분리한다.** v2 `observations/criteria`는 유지한다. v3 `evidence[]`는 `id, observation_id, topic_id, kind, chapter, assessment_id, series, family_id, date, date_kind, emphasis, locator`를 갖는다. 관찰에서 경로·SHA를 얻고 원문 위치와 대조한다. `series`는 web/midterm/final/unknown, `date_kind`는 assessment/capture/unknown, `date`는 YYYY-MM-DD·YYYY·null이다. 강의의 평가 필드는 null이다. PDF 내 연도·회차를 분리할 수 없으면 assessment_id=null로 두고 독립 회차 수와 최신성에서 뺀다. 같은 자료의 같은 위치를 여러 ID로 등록해도 독립 표본으로 세지 않는다. `emphasis`는 exam/lecture/core/null로 두고 명시 발언의 근거를 검토한다. 저작자가 판단한 공통 원문 가족은 출처가 달라도 같은 ID로 묶는다.
- [ ] **Step 7: 등급과 출제 성향을 계산한다.** 복습 카드만으로 등급을 올릴 수 없다. S는 명시적 시험·중요 강조, A는 회차와 가족이 **둘 다 다른** 평가 쌍, B는 평가와 강의 강조, C는 평가, D는 강의 핵심만 있는 경우다. 근거 없는 토픽은 거부한다. 같은 장·평가 종류·날짜 종류에서 순서가 확실한 회차끼리만 최신 ID를 준다. 날짜 정밀도가 다르면 기간으로 비교한다. 미상·동률·단일 회차는 가점이 없다. 유일한 최신 회차가 확정되면 그 회차의 모든 근거 ID를 반환한다.
- [ ] **Step 8: 종합 결과를 고정한다.** `compile_profile`은 `by_id, tiers, recent, patterns, conflicts`를 반환한다. tiers는 토픽별 등급, recent는 정렬된 ID 목록이다. 저작한 `patterns[{id,axis,label,evidence_ids}]`에 여섯 영역별 단일·반복과 출처 목록을 계산한다. 확인하지 못한 영역은 표본 없음으로 표시한다. `conflicts[{evidence_ids,reason}]`에는 상충한 관찰의 근거를 모두 연결한다. 한 장당 현재 문제은행 하나만 있는 경우 이전 회차를 추정하지 않는다. 서로 다른 웹 회차 비교는 검증된 두 행을 주입한 단위 테스트로 고정한다. 코드의 구조 검사와 저작자의 의미 검토 범위를 `authoring.md`에 구분한다.
- [ ] **Step 9: 통과 확인.** Step 4 명령에서 모두 PASS, 기존 `test_trends.py`도 PASS.
- [ ] **Step 10: 커밋 경계.** `git add "$S"/{scripts/exam_{sources,trends}.py,references/authoring.md,tests/{exam_fixtures,test_evidence,test_recency,test_sources}.py}` 후 `git commit -m "feat: classify exam evidence and comparable assessment dates"`.

### Task 2: 객관식 오답과 단답형 허용답 검증

**Files:**
- Modify: `scripts/exam_contract.py:72-80,100-152`, `references/authoring.md:11-17`
- Test: 신규 `tests/test_distractors.py`, `tests/exam_fixtures.py`

**Interfaces:**
- Consumes: `normalize_short(value, *, case_sensitive=True) -> str`, `payload(c) -> str`, Task 1의 `profile["patterns"]`.
- Produces: `exam_contract.design_errors(c: dict, profile: dict) -> list[str]`. 빈 목록은 구조 검사 통과다. v3 전용으로 호출하며 기존 `validate_candidate`의 호출 계약을 유지한다.

- [ ] **Step 1: 실패 테스트 작성.** `make_candidates(repo,(1,))`의 정답 B인 객관식과 단답 Aa를 복사한다. `design_case(repo, fmt: str) -> tuple[dict,dict]`로 유효한 후보·프로필을 제공한다. 각 변조는 새 복사본에서 시작한다.

```python
# test_option_set_and_origin (D01~05)
assert not design_errors(mcq, profile)
for ids in ({"A","C"}, {"A","C","D","X"}, {"A","B","C","D"}):
    assert design_errors(dict(mcq,distractors={k:entry for k in ids}), profile)
for bad in (dict(entry,pattern_id=None), dict(entry,pattern_id="invented")):
    assert design_errors(dict(mcq,distractors={**mcq["distractors"],"A":bad}), profile)
# test_negative_stem (F3), 발문은 '옳지 않은 것', 사실인 보기 A는 정답이 아님
assert not design_errors(negative_mcq, profile)
# test_short_case (D07), rejected_answers에 aa가 포함됨
assert not design_errors(short, profile)
short["answer"]["case_sensitive"] = False
assert design_errors(short, profile)
```

- [ ] **Step 2: 실패 확인.** `"$P" -m pytest -q "$S/tests/test_distractors.py"`에서 `design_errors` 부재를 확인한다.
- [ ] **Step 3: 객관식 검증 구현.** 신규·변형은 `distractors` 키가 모든 보기 ID에서 `answer.option_id`를 뺀 집합과 같아야 한다. 각 값은 `origin=observed|authored, pattern_id, confusion, plausible_reason, rejection_reason, ambiguity_check`다. 마지막 네 문자열은 필수다. observed는 오답 영역의 실제 패턴과 해당 후보의 근거를 연결한다. authored는 pattern_id=null이다. 원문은 분석을 선택 사항으로 두고 원문 payload와 `option_explanations`를 보존한다. 부정형은 진술의 참·거짓과 선택 키를 구별한다.
- [ ] **Step 4: 단답 검증 구현.** `accepted`와 canonical을 같은 규칙으로 정규화해 `rejected_answers[].text`와 교집합이 있으면 거부한다. 새 단답·변형에는 대표 오답과 이유를 한 쌍 이상 요구한다. 원문에 새 허용답이나 오답을 강제하지 않는다. 단위·표기·허용 범위와 유일 정답의 의미 검토를 저작 지침에 적는다.
- [ ] **Step 5: 통과 확인.** `"$P" -m pytest -q "$S/tests"/test_{distractors,contract,sources}.py` 전부 PASS. D06의 기출 전용 실제 선정 거부는 Task 4에서 검증한다.
- [ ] **Step 6: 커밋 경계.** `git add "$S"/{scripts/exam_contract.py,references/authoring.md,tests/{exam_fixtures,test_distractors}.py}` 후 `git commit -m "feat: validate distractor sources and short answer conflicts"`.

### Task 3: 사전 출제계획과 실제 문항의 일대일 대응

**Files:**
- Create: `scripts/exam_plan.py`
- Modify: `scripts/exam_trends.py:13-36,102-130`, `references/pack-contract.md:22-46`, `../bio-problem-explain/scripts/mpe_exam.py:23-30`
- Test: 신규 `tests/test_exam_plan.py`, `tests/test_handoff.py`, `tests/exam_fixtures.py`

**Interfaces:**
- Consumes: Task 1의 `compile_profile`, Task 2의 `design_errors`, `allocate_quotas(scope, config) -> dict[int,dict]`, `links(problem,rules) -> set[str]`.
- Produces: `exam_trends.policy_template(repo, scope, manifest, *, version: int = 2) -> dict`, `exam_plan.plan_rows(quotas: dict) -> list[dict]`, `validate_plan(policy: dict, quotas: dict, topics: dict, rules: dict, profile: dict) -> dict[str,dict]`, `audit_plan(problems: tuple[dict,...], plans: dict, rules: dict, profile: dict, config: ExamConfig) -> tuple[dict,list[str]]`. 두 번째 반환값은 빌드를 막을 사유다. `exam_plan`은 selection을 import하지 않는다.

- [ ] **Step 1: 계획 수·연결·이탈 실패 테스트 작성.** `make_v3_case(repo, scope, config) -> dict`로 기존 합성 자료를 범위에 맞춰 확장한다. 반환 키는 `policy, quotas, topics, rules, profile, plans, candidates, problems`다. 실제 임시 파일의 해시를 사용한다. 기존 무버전 `make_pack`을 유지한다.

```python
# test_isolated_plan_loader (test_handoff.py), explain_scripts는 해설 scripts 절대 경로
probe = "import sys; sys.path.insert(0,sys.argv[1]); import mpe_exam; mpe_exam.exam_api(); assert 'exam_plan' in sys.modules"
proc = subprocess.run([sys.executable,"-I","-c",probe,str(explain_scripts)],capture_output=True,text=True)
assert proc.returncode == 0, proc.stderr
# test_requested_plan_rows (P01~03)
for m,s in [(55,20),(30,0),(0,10)]:
    rows = plan_rows(allocate_quotas(parse_scope("1~6"),ExamConfig(m,s)))
    assert len({r["id"] for r in rows}) == m+s
    assert [r["format"] for r in rows] == ["mcq"]*m + ["short"]*s
# test_plan_scope (P04)
with pytest.raises(ExamError):
    validate_plan(outside, quotas, topics, rules, profile)
# test_one_to_one (P05~06), problems는 중복 plan_id 또는 plan_id 누락
assert audit_plan(problems, plans, rules, profile, config)[1]
# test_level_deviation (P15), 계획 2, 실제 3
report, errors = audit_plan(changed, plans, rules, profile, config)
assert errors and report["rows"][0]["differences"] == ["level"]
plans[changed[0]["plan_id"]]["deviation_reason"] = "TEST ONLY 추론 단계 추가"
assert not audit_plan(changed, plans, rules, profile, config)[1]
```

- [ ] **Step 2: 실패 확인.** `"$P" -m pytest -q "$S/tests"/test_{exam_plan,handoff}.py`에서 새 모듈 누락을 확인한다.
- [ ] **Step 3: v3 양식을 구현한다.** `mpe_exam.py::exam_api`는 모듈을 직접 로드한다. `exam_trends` 다음에 `exam_plan`을 등록해 `exam_selection`을 불러오기 전 별도 프로세스의 import를 보장한다. v2 관찰·기준·목표를 유지하고 `evidence, patterns, conflicts, plan` 목록을 추가한다. `validate_policy`에서 2·3만 수용하고 관찰 원본 비교는 같은 버전으로 한다. plan_rows는 장·형식별 할당 수만큼 빈 행을 객관식 우선, 장·순번 오름차순으로 생성한다. ID 형식은 `C17-mcq-01`이다. 후보 원문 검토와 신규 저작 전에 저작자가 다음 필드를 채운다.

| 계획 필드 | 검사 |
|---|---|
| `id, chapter, format` | 최초 배정과 동일한 고유 슬롯. 할당 0인 장은 슬롯이 없다. |
| `topic_id, priority_tier, evidence_ids` | 해당 장의 included 토픽. 근거는 그 토픽에 연결하며 등급은 전체 근거로 재계산한다. |
| `criterion_ids, target_level, reasoning` | 같은 장의 적용 가능한 기준 1개 이상, 정수 1~3, 비어 있지 않은 판단 방식 |
| `distractor_patterns, deviation_reason` | 관찰된 오답 패턴 ID 목록. 미관찰·단답은 빈 목록 허용. 차이가 있으면 구체적 사유 필요. |

- [ ] **Step 4: 결과 대조 구현.** 후보는 `primary_topic_id`(topic_ids 중 주 장 소속), `evidence_ids, pattern_ids`를 갖는다. 선정기가 결과 복사본에 `plan_id`를 붙인다. 등급·최신성은 실제 주 토픽과 후보의 검증된 근거로 산출한다. 발행 순서로 `p1..pN`을 부여하고 계획별로 `plan_id, problem_id, expected_chapter, actual_chapter, status, differences, reason`을 반환한다. 주 장·토픽·필수 기준·수준·오답 패턴을 비교하여 차이를 고정 순서로 표시한다. 형식 오류·중복·미연결·범위 위반은 사유로 통과시킬 수 없다.
- [ ] **Step 5: 대체와 부족을 분리한다.** `matched + substituted + missing == len(plans)`, `matched + substituted == len(problems)`를 보장한다. 대체는 계획의 사유가 필요하며 기출 전용의 장 이동·실제 부족에는 선정기가 정해진 재배정·부족 사유를 제공한다. 부족은 형식별로 집계한다. 일반 모드 부족 또는 무문항은 실패다. 보고서에 실제 장·적용 기준별 번호, 등급별 고유 개념 수, 최신 패턴의 목표·실제와 근거, 난이도 분포를 넣는다. 분모 0은 해당 없음이다. v2 `coverage`의 미반영 사유 검사도 유지한다.
- [ ] **Step 6: 통과 확인.** `"$P" -m pytest -q "$S/tests"/test_{exam_plan,trends,config,handoff}.py` 전부 PASS. `pack-contract.md`에 위 계약과 예시 한 건을 적는다.
- [ ] **Step 7: 커밋 경계.** `git add "$S"/{scripts/exam_{plan,trends}.py,references/pack-contract.md,tests/{exam_fixtures,test_exam_plan,test_handoff}.py} .agents/skills/bio-problem-explain/scripts/mpe_exam.py` 후 `git commit -m "feat: validate exam plans and audit final question assignments"`.

### Task 4: 근거 우선 선정과 출처 교체 보호

**Files:**
- Modify: `scripts/exam_selection.py:30-127`, `references/selection.md:3-15`
- Test: `tests/test_selection.py`, `tests/test_exam_plan.py`, `tests/test_config.py`

**Interfaces:**
- Consumes: Task 1~3의 `profile, plans, design_errors, links`, 기존 `verified_originals(repo, scope, manifest, candidates)`, `Selection`.
- Produces: `select_candidates(candidates, scope, topics, *, previous=(), rules=None, config=ExamConfig(), plans: dict | None=None, profile: dict | None=None) -> Selection`. 두 신규 인자가 모두 생략되면 기존 경로다. 하나만 있으면 오류다. v3는 결과의 `problems`에 plan_id를 보존한다.

- [ ] **Step 1: 충돌하는 후보를 가진 테스트 작성.** `test_selection.py`에 `choose(case: dict, config: ExamConfig) -> Selection`을 추가한다. Task 3의 자료와 `case.get("previous", ())`로 새 인자를 전달한다. 같은 장·형식에서 두 후보가 시험할 조건 외에는 같도록 한다.

```python
# test_priority_over_mix (P07), 유일한 한 자리에 과거 사용한 S 기출과 미사용 C 웹 원문
assert choose(emphasis, ExamConfig(1,0)).problems[0]["id"] == "past-S"
# test_recent_over_unused (P08), 동일 등급·계획, 최신 패턴 원문만 이전 사용
assert choose(recency, ExamConfig(1,0)).problems[0]["id"] == "recent-used"
# test_protect_final_coverage (P09), 출처 목표를 개선하지만 유일한 필수 기준을 잃는 교체
assert "rare" in {p["id"] for p in choose(swap, two).problems}
# test_stable_families (P10~11), 원문·변형·단답 전환과 대체 가능 가족
result = choose(case, two)
assert len({p["family_id"] for p in result.problems}) == 2
assert result == choose(dict(case,candidates=list(reversed(case["candidates"]))), two)
```

- [ ] **Step 2: 부족과 원문 회귀 작성.** `test_past_plan_reallocation`(P13~14, F4)은 17~18장 2+0에서 18장 원문 두 개만 제공한다. `assert {p["plan_id"] for p in result.problems} == {"C17-mcq-01","C18-mcq-01"}`, `assert report["substituted"] == 1`, `assert report["matched"] == 1`, 17장 실제 기준 적중 0을 검사한다. 같은 조건의 원문 0개는 `assert not result.problems`로 검사한다. `test_original_mutation`(D06)은 웹 원문 보기 순서를 바꿔 자체 해시를 갱신해도 `assert not list(verified_originals(repo,scope,manifest,[mutated]))`다. `test_no_pdf_quota`(E08/R06)는 강의·웹만 있는 17~18장 10+5에 `assert [r["total"] for r in result.quotas.values()] == [8,7]`를 검사한다.
- [ ] **Step 3: 실패 확인.** `"$P" -m pytest -q "$S/tests"/test_{selection,exam_plan,config}.py`에서 plans 인자 미지원 또는 새 선정 단언 실패를 확인한다.
- [ ] **Step 4: 기존 가족 매칭을 확장한다.** v3에서는 ID 중복을 거부하고 보류·미검토·검증 실패 후보를 제외한다. 검토 완료를 주장한 후보의 잘못된 근거·오답 설계는 ID를 붙여 명시적 오류로 돌린다. 가족 ID, 중복 fingerprint, 생성 발문 중복과 이전 생성 발문 재사용 금지를 유지한다. 기존 슬롯에 고정 계획 ID를 붙이고 희소한 슬롯 우선 재귀 재배정으로 채운다. 기출 전용만 남은 슬롯을 범위 내 같은 형식에서 채운다. 다른 장으로 이동한 후보의 기준은 실제 장에서 계산한다.
- [ ] **Step 5: 후보 순위와 교체를 같은 기준으로 계산한다.** 채울 수 있는 수와 장별 배정을 먼저 보장한다. 동일 조건에서 아래 비교를 왼쪽부터 적용한다. v3에서 종전 `priority`의 불리언 5개로 등급을 덮어쓰지 않는다.

```text
S, A, B, C 순으로 각 등급의 선정 수 최대화
→ 아직 충족하지 못한 계획 토픽·적용 기준 수 최소화
→ 수준 및 오답 패턴 불일치 수 최소화
→ 최신 근거를 반영한 문항 수, 반복 오답 패턴을 반영한 문항 수 최대화
→ 이전 사용 가족 수 최소화 → 출처 목표 절대편차 합 최소화 → 후보 ID 오름차순
```

- [ ] **Step 6: 마지막 교체를 검증한다.** 매칭 충족 후 같은 슬롯에서 가능한 교체를 고정 순서로 평가한다. 해당 슬롯을 뺀 나머지 기준을 먼저 집계한다. 등급별 수는 S부터 사전순으로 비교한다. 출처 개선만을 위한 교체는 등급과 이미 충족한 중요 토픽·기준·최신 패턴을 모두 지켜야 한다. 위 순위가 엄격히 개선되는 교체만 반영한다. ID는 동점 결정에만 쓴다. 개선이 멈추면 종료한다. 교체 후 실제 후보로 보고서를 다시 만들고 미달 원인을 기록한다. 전역 최적화를 주장하지 않는다.
- [ ] **Step 7: 통과 확인.** Step 3 명령과 `"$P" -m pytest -q "$S/tests/test_trends.py"` 모두 PASS. `selection.md`에 v2와 v3의 차이, 강한 기출의 재사용 및 공개 규칙을 반영한다.
- [ ] **Step 8: 커밋 경계.** `git add "$S"/{scripts/exam_selection.py,references/selection.md,tests/test_{selection,exam_plan,config}.py}` 후 `git commit -m "feat: preserve exam priorities through matching and source balancing"`.

### Task 5: 신규 실행을 v3로 전환하고 발행 자료 재검산

**Files:**
- Modify: `scripts/exam_sources.py:50-83`, `scripts/exam_cli.py:26-38,54-112`, `scripts/exam_contract.py:159-191`, `scripts/exam_build.py:36-65,83-96`, `scripts/exam_check.py:39-71,91-117`, `scripts/exam_plan.py`
- Modify: `SKILL.md:12-31`, `references/verification.md:3-14`
- Test: `tests/test_cli.py`, `tests/test_check.py`, `tests/test_trends.py`, `tests/test_config.py`, `tests/test_sources.py`, `tests/exam_fixtures.py`

**Interfaces:**
- Consumes: Tasks 1~4, `main(argv=None) -> int`, `write_pack(src,selection,scope_data,manifest,policy_notes,policy_summary) -> dict`, `check_set(html, *, require_reviews=False) -> list[str]`.
- Produces: 신규 실행마다 `run.json.policy_version=3`, `pack.json.plan_audit`, `exam_plan.render_audit(report: dict) -> str`. 기존 CLI 명령, 종료 코드 0/1, 발행 파일 이름을 유지한다.

- [ ] **Step 1: v3와 이전 버전의 테스트를 분리한다.** `test_cli.authored(repo,run)`이 run의 실제 범위·설정을 읽어 Task 3의 자료를 채우도록 한다. v2는 `policy_template(..., version=2)`로 직접 저장한 별도 합성 pack, 무버전은 `make_pack(repo)`로 검사한다. `test_config`에서 후보를 직접 바꾸는 경우도 새 필드를 보존한다. `test_cli.test_current_run_versions_do_not_make_false_shortages`와 `test_trends.test_tie_and_distinct_coverage`처럼 make_candidates로 직접 교체하는 테스트는 v3 입력용 후보와 기존 순위 테스트용 후보를 구분한다. 기존 검사의 기대값을 느슨하게 바꾸지 않는다.

```python
# test_v3_default_and_legacy (C01~03)
assert load(run/"run.json")["policy_version"] == load(run/"policy-summary.json")["version"] == 3
assert check_set(v2_html) == check_set(unversioned_html) == []
assert validate_pack(dict(v3_pack,trend_version=2))
assert validate_pack(dict(v3_pack,policy_summary=dict(v3_pack["policy_summary"],version=2)))
# test_policy_gap (P12), 미반영 기준의 사유 제거
assert main(["select","--run",str(run)]) == 1
assert load(run/"run.json")["state"] == "policy_gap"
assert main(["build","--run",str(run)]) == 1
# test_stale_plan (C04), 선정 후 reasoning 수정
assert main(["build","--run",str(selected_run)]) == 1
# test_report_integrity (C05), 본문 수치 및 pack.plan_audit를 각각 독립적으로 수정
assert check_set(tampered_html)
```

- [ ] **Step 2: 변경 감지 테스트 작성.** `test_new_pdf_after_prepare`(F5/R07)에서 4장 범위의 manifest를 만들고 새 14강 PDF 추가 시 `assert_fresh(repo,manifest)` 성공, 새 4강 PDF 추가 시 `pytest.raises(ExamError)`를 확인한다. `test_review_invalidation`(C06)은 승인된 합성본의 원본 날짜 또는 피드백을 바꾸고 `assert main(["check","--run",str(run),"--final"]) == 1`과 status의 complete 불가를 검사한다. `test_originals_reallocate_and_report`의 0개·부분 부족·재선정 동작도 유지한다.
- [ ] **Step 3: 실패 확인.** `"$P" -m pytest -q "$S/tests"/test_{cli,check,config,trends,sources}.py`에서 신규 실행의 v3 필드 누락과 PDF 추가 미감지를 확인한다.
- [ ] **Step 4: 준비와 재선정 경계를 연결한다.** 신규 prepare는 v3 template과 `plan_rows(allocate_quotas(scope,config))`를 기록한다. 기존 `_author_hash`에 정책 파일이 들어 있으므로 별도 계획 사본을 두지 않는다. 신규 manifest에 `past_pdf_chapters`와 `past_pdf_paths`를 저장하고, `assert_fresh`에서 범위 내 원본 경로 집합을 재탐색한다. 한글 정규화와 선두 숫자 전체를 비교한다. 기존 manifest에는 기존 검사를 적용한다.
- [ ] **Step 5: 선정 경로를 연결한다.** run 정책 버전 확인 → validate_policy → compile_profile → validate_plan → 기출 전용 verified_originals → select_candidates → coverage 및 audit_plan 순서다. 일반 부족·무문항은 shortage, 사유 없는 이탈은 policy_gap이다. 실패한 재선정 이후 과거 selected 상태로 build할 수 없도록 한다. `selection.json`에 대응된 문제와 차이를 저장하며 `selection-report.md`에는 기존 요약 다음에 계획 집계와 경향 섹션을 둔다.
- [ ] **Step 6: 저장과 확인 경로에서 다시 계산한다.** v3 전용으로 pack 구성 시 `trend_version`과 `plan_audit`를 validate_pack 전에 채운다. `policy_summary.version, trend_version, plan_audit, plan_id`의 조합이 섞인 경우 거부한다. `write_pack`과 `check_set`은 선정을 다시 하지 않고 pack의 정책·실제 문항·manifest로 프로필과 감사를 재계산한다. RUN과 pack의 보고서가 동일하도록 `render_audit`의 순서를 고정한다. 검사 시 재계산한 감사 객체와 보고서의 계획·경향 본문 전체가 일치해야 한다. `blueprint.md`는 기존 정답 대응표로 둔다. 리뷰 해시는 기존 pack·보고서 바인딩을 활용한다.
- [ ] **Step 7: 저작과 검토 지침을 통합한다.** 매 실행 자료 재독 → 범위별 관찰과 출처 충돌 확인 → 계획 작성 → 후보 저작 → 선정·보강 → 네 검토 순서로 `SKILL.md`를 갱신한다. 최초 계획을 결과에 맞춰 덮어쓰지 않는다. `verification.md`에는 같은 가족 판정, 근거와 보기 의미, 공식·분석 답 구별, 과집중·답 노출을 사람이 확인하도록 명시한다. 기존 독립 풀이자에게 계획·정답·근거는 제공하지 않는다.
- [ ] **Step 8: 통과 확인.** Step 3 명령과 `"$P" -m pytest -q "$S/tests"/test_{build,skill_files,selection,exam_plan}.py` 모두 PASS. 무버전·v2에는 새 보고서나 v3 필드가 필요하지 않다.
- [ ] **Step 9: 커밋 경계.** `git add "$S"/{SKILL.md,references/verification.md,scripts/exam_{sources,cli,contract,build,check,plan}.py,tests/{exam_fixtures,test_cli,test_check,test_trends,test_config,test_sources}.py}` 후 `git commit -m "feat: integrate v3 exam planning and verify published evidence"`.

### Task 6: 두 문제판·독립 풀이·해설 인계와 실제 자료 비교

**Files:**
- Modify: `tests/test_acceptance.py:11-끝`, `tests/test_blind.py`, `tests/test_handoff.py`, `tests/exam_fixtures.py`, `references/verification.md`
- Test: 기존 `tests/test_dual_html.py`, `tests/test_exam_browser.py`, `tests/test_exam_layout.py`, `tests/test_exam_results.py` 포함 전체 스킬
- Read only: `../bio-problem-explain/tests/test_exam_source.py`, `../bio-problem-explain/tests/test_exam_pipeline.py`, `../../../tests/question_bank_fixture.py`(저장소 루트의 `tests/question_bank_fixture.py`)

**Interfaces:**
- Consumes: `write_blind(html,output) -> Path`, `completion_status(question_html,explanation_html,workflow) -> dict`, `record_repair(run,reason) -> dict`, Task 5의 실제 CLI.
- Produces: 합성 테스트 보조 함수 `accept_case(repo: Path, tmp_path: Path, scope: str, config: ExamConfig) -> dict`. 반환 키는 `pack, practice, exam, blind, explanation, status, run`이다. 제품 API 추가는 없다.

- [ ] **Step 1: 여섯 범위에 같은 인수 테스트를 지정한다.** A~F는 기존 시험·해설 통합 테스트의 고정 75문항, 고정 파일명과 그림 전제를 각각 실제 수·범위·자료 조건에 맞춰 매개변수화한다. D는 합성 웹 원문을 17장 10개, 18장 8개로 고정한다. 현재 실제 후보 수를 제품 코드에 넣지 않는다.

| 사례 | 범위 | 객관식+단답 요청 | 원문 전용 | 기대 실제 수 | 중점 |
|---|---|---|---|---|---|
| A | 1~6 | 55+20 | 아니오 | 55+20 | SVG·표·래스터 보존, 기존 기본 동작 |
| B | 12~15 | 30+10 | 아니오 | 30+10 | 기출·웹·강의 교차 근거 |
| C | 17~18 | 10+5 | 아니오 | 10+5 | 기출 PDF가 없는 두 장 |
| D | 17~18 | 30+0 | 예 | 18+0 | 객관식 부족 12, 원문만 사용 |
| E | 17 | 1+0 | 아니오 | 1+0 | 단답 영역 생략 |
| F | 18 | 0+1 | 아니오 | 0+1 | 객관식 영역 생략 |

```python
# test_v3_acceptance (C07~09), expected는 위 표의 (mcq, short)
out = accept_case(repo, tmp_path, scope, config)
assert out["pack"]["counts"] == dict(zip(("mcq","short"),expected))
assert out["status"]["status"] == "complete"
assert not check_set(out["exam"], require_reviews=True)
assert not any(x in out["blind"].read_text() for x in
               ("plan_id","plan_audit","style_basis","exam-model","TEST_ONLY_PLAN_SECRET"))
source = load_exam_source(out["exam"],repo)
assert len(source.problems) == sum(expected)
assert [p.id for p in source.problems] == [p["id"] for p in out["pack"]["problems"]]
if config.past_only:
    assert out["pack"]["shortages"][0]["missing"] == 12
    assert all(p["mode"] == "original" for p in out["pack"]["problems"])
# test_shared_repair_budget (C10), 두 번 repair한 뒤 해설 RUN을 새로 열어도 유지
assert main(["repair","--run",str(run),"--reason","third"]) == 1
assert load(run/"run.json")["repairs_used"] == 2
```

- [ ] **Step 2: 실패 확인.** `"$P" -m pytest -q "$S/tests"/test_{acceptance,blind,handoff}.py`에서 신규 합성 시나리오 지원 누락을 확인한다. 이미 통과하는 보존 검사는 정상이다. 실패를 만들기 위해 제품 코드를 훼손하지 않는다.
- [ ] **Step 3: 합성 인수 경로를 완성한다.** 임시 repo에 범위별 자료와 실제 해시를 구성한다. D는 기존 make_bank를 바탕으로 장별 회차 ID, 문항별 고유 ID, 구분되는 발문, 4보기와 진단, 실제 합계·점수 및 검증된 payload를 사용한다. 각 장의 문항은 한 웹과제 회차로 구성한다. prepare → 저작 fixture → select → build → check → blind → 합성 검토 → check --final → 명시 시험형 경로로 해설 추출·검사·임시 발행 → status까지 실행한다. `TEST_ONLY_PLAN_SECRET`을 계획 reasoning에 넣고 두 HTML과 blind에 노출되지 않는지 검사한다. 기존 두 판 일치 검사와 해설 추출 결과에서 ID, 순서, 보기, 정답, 단답 허용답을 원본과 대조한다.
- [ ] **Step 4: 화면과 인계 검증.** Step 2 명령과 `"$P" -m pytest -q "$S/tests"/test_{dual_html,exam_browser,exam_layout,exam_results}.py` 모두 PASS. Chromium 1280×900·375×812 각각 light/dark에서 두 판 및 해설의 문항 수, 가로 넘침, 콘솔 오류, 제출 전 비노출과 채점·초기화·왕복 상태를 확인한다.
- [ ] **Step 5: 전체 회귀 비교.** 아래 로그를 Task 1과 비교한다. 스킬 테스트 전부 통과, 저장소 신규 실패·수집 오류 0개를 요구한다. 기존 실패는 같은 node ID와 원인일 때만 별도 보고한다.

```bash
"$P" -m pytest -q "$S/tests" --tb=short > "$LOG/skill.after" 2>&1
"$P" -m pytest -q --tb=short > "$LOG/repo.after" 2>&1
"$P" -m pytest -q .agents/skills/bio-problem-explain/tests/test_exam_{source,pipeline}.py
tail -n 2 "$LOG"/{skill,repo}.{before,after}
grep -E '^(FAILED|ERROR) ' "$LOG"/{skill,repo}.{before,after} || true
git diff --check
git status --short
```

- [ ] **Step 6: 실제 자료로 선정 결과를 비교한다.** 12~15장 30+10, 17~18장 10+5 두 범위에서 원자료와 후보를 검토한다. 임시 폴더에서 같은 후보·배정·이전 사용 이력·범위·기준으로 `select_candidates`의 기존 경로와 v3 경로를 각각 실행한다. 두 결과에 같은 근거 표를 적용하고 S 토픽과 최신 패턴은 고유 ID 집합으로 센다. 양쪽에서 달라진 문항 ID와 원인을 남긴다. 임시 실행에서 실자료에 합성 pass를 붙이거나 정식 build·publish를 실행하지 않는다.
- [ ] **Step 7: 내용 품질을 독립 확인한다.** 각 범위의 신규·변형을 각 1문항씩 표본으로 뽑는다. 해당 유형이 없으면 동일한 범위와 근거로 평가용 표본을 별도 저작하고 선정 비교에서는 제외한다. 출제 방식·근거·정답을 감춘 채 독립 검토자가 원자료와의 유사성, 오답의 자연스러움, 수준 1~3의 적절성을 판정하고 이견과 수정점을 기록한다. 독립 검토가 누락되면 해당 항목은 미검증으로 보고한다. `verification.md`에 아래 기준을 남긴다.

| 실자료 평가 항목 | 두 범위 각각의 합격 조건 |
|---|---|
| 출제 근거·계획 연결 | 최종 문항의 100% |
| 미반영 사유 | 모든 이탈의 100%. 이탈이 없으면 해당 없음 |
| 범위 위반·가족 중복·허위 반복·원문 변경·출처 교체로 인한 중요 개념 유실 | 각 0건 |
| S 토픽·검증된 최신 패턴 | 각각 기존 선정 수 이상. 비교 근거가 없으면 미평가로 명시 |
| 독립 표본 검토 | 문항별 판정과 근거 기록, 정답 충돌·미해결 모호성 0건 |

- [ ] **Step 8: 커밋 경계.** `git add "$S"/{tests/{test_acceptance,test_blind,test_handoff,exam_fixtures}.py,references/verification.md}` 후 `git commit -m "test: cover v3 forecast delivery and evidence quality checks"`. 임시 결과와 실제 강의 자료는 제외한다.

## 인계 체크

- 자동 시나리오 49개는 E01~10, R01~07, D01~07, P01~15, C01~10이다. F1~F5와 통합 A~F는 추가 검토 조건이다. pytest 수집 개수와 시나리오 수를 구분한다.
- 구현 보고에는 기준선과 최종 실패·통과 수, 시나리오별 결과, 실자료 두 범위의 비교표, 미검증 항목, 기존 파일 보존 여부를 적는다.
- 정식 시험 제작을 별도로 요청받을 때 새 실행의 실제 검토를 수행한다. 이 계획의 합성 승인과 품질 평가를 발행 승인으로 재사용하지 않는다.
