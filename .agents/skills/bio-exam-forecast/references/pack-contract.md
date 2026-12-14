# 데이터 계약

scripts/exam_contract.py가 기계 계약을 검사한다. `parse_scope`는 단일 장/연속 범위를 Scope(chapters tuple, label)로 만든다. `Selection`은 problems/quotas/shortages/deviations를 가진다. 일반 모드는 shortage가 있으면 build 금지다. 기출 전용은 합계가 양수면 부족량을 기록하고 진행한다.

`scope.json`: chapters, topics. topic은 id/chapter/title/evidence/scope_status(included|excluded|uncertain)/reason. evidence는 path(repo-relative POSIX), sha256, locator, role. 토픽을 모든 보기·조건과 실제로 대조하며 included만 선정한다.

후보의 필수 필드:

- id, family_id, format(mcq|short), origin(web|past|new), mode(original|variant|generated).
- primary_chapter, required_chapters, topic_ids, level(1..3), priority(다섯 순위의 bool 배열).
- types(열린 문자열 배열), selection_reason, problem_html(전체 조건/그림/보기), options(순서대로 id/text; 단답형은 빈 배열).
- answer: 객관식 `{kind:"choice",option_id:"B"}`. 단답형 `{kind:"short",canonical:"Aa",accepted:["Aa","명시 동의어"],case_sensitive:true}`.
- rejected_answers의 text/reason, solution_steps의 비어 있지 않은 HTML 단계, minimum_steps(실제 추론 수).
- source_refs(path/sha256/locator/role), style_basis(path/sha256/locator/criterion/application).
- transformation(변형/생성 설명), original_payload_sha256(원문이면 `payload(candidate)`, 그 외 null).
- review의 scope/key/source/style/family 각각 status/pass와 evidence. collector 초안은 not_run이며 의미 판단을 마치기 전 선정하지 않는다.

`concept_summary`는 문항별 짧은 일반 텍스트 제목이다. 후보에 작성하면 pack에 보존하고, 생략하면 포함 토픽 제목으로 채운다. 새 발행본은 [확정 양식](exam-ui.md)에 따라 적절한 개념 요약과 답 노출 여부를 검토한다. 제목은 HTML 이스케이프해 `pN. 개념 요약`으로 표시하며, 문제·정답·풀이 데이터와 구분한다.

문제 HTML은 정답·힌트·풀이·모델을 포함하지 않는다. 객관식은 4~5보기 ul.choices의 순서/텍스트와 options가 같아야 한다. 그림 src는 저장소 상대 경로다. HTML은 수동 저작이며 실행 코드/외부 URL/이벤트 속성을 넣지 않는다.

`pack.json`: schema_version=1, profile=exam, scope, range, version, config(요청 mcq, short, past_only), counts(실제 mcq, short), shortages(부족량), targets(생성 정책), policy_summary, scope_data, source_manifest, problems. problems는 객관식부터 단답형 순서로 실제 합계 N까지 p1..pN을 부여한다. 원래 id는 candidate_id다. config가 없는 이전 버전은 기본 55+20 일반 모드로 읽는다. scope/pack/blueprint/candidates/cards/HTML이 서로 일치해야 한다.

새 build는 같은 pack에서 연습형·시험형 문제판을 생성한다. `presentations.json`은 두 파일의 이름·SHA-256·공통 문제 집합과 원본 해시를 기록하며 문제 검토와 해설 문맥에 함께 묶인다. [두 풀이형 계약](dual-html.md)을 따른다. 문항 수나 출제 이력은 두 배로 세지 않는다.

policy_summary는 type_targets[{chapter,type,target,reason,source_ref}], difficulty_targets[{chapter,basic,advanced,reason,source_ref}], reason을 가진다. 불명확한 target은 null/이유를 쓴다. 코드가 경향 본문을 통계로 해석하지 않는다.

source-manifest는 sources[{path,role,status:present|missing,sha256:null 또는 digest}],warnings. 실제 사용한 PDF·원본 이미지·그림·근거도 등록한다. prepare 후 에이전트가 추가한 근거는 build에서 현재 해시와 대조한다.

단답형 정규화는 NFC+양끝 공백 제거뿐이다. case_sensitive=false일 때만 casefold. 내부 공백/단위/분수/소수는 동치화하지 않는다. 허용하려면 accepted에 직접 적는다. 빈 답은 미응답이며 낯선 답은 자기채점 대기다.

새로 생성하는 두 문제판의 객관식은 `option_explanations`(보기 ID → 검토된 설명 HTML)를 모든 보기에 제공한다. 일반 `solution_steps`와 구분하며 연습형 생성기가 누락·빈 설명을 거부한다. 기존 발행 단일 HTML의 정답·문항 계약은 유지한다.

## 장별 경향 기록 (policy_summary.version 2)

새 prepare가 만든 policy-summary.json의 reason에 전체 목표 설정 이유를 쓴다. 기존 type_targets와 difficulty_targets는 설계 참고용이며 선정과 차이 검사는 criteria로 수행한다.

- observations의 기본 web-N 행은 그대로 두고 finding에 실제 확인한 특징과 표본 범위를 쓴다. status가 missing이면 누락과 대체 근거를 설명하고, 해당 장의 검증된 문제은행 또는 강의 자료를 별도 행으로 추가한다. missing 자체를 문항 근거로 쓰지 않는다.
- 추가 행은 고유 id, chapter, kind(web/past/teaching), status(present), manifest의 path와 sha256, locator(절·쪽·문항), finding을 갖는다. past는 해당 장의 23, 24 소스 원본 PDF를 사용한다. 관찰마다 적용 또는 비적용 기준을 하나 이상 둔다. 장마다 실제 적용 기준이 필요하다.
- criteria 예시는 아래와 같다. target은 최종 문항 수 [최소, 최대] 또는 null이다. reason에 정성 판단이나 비적용 이유를 적는다. apply=true인 기준이 0문항이거나 목표 범위를 벗어나면 deviation_reason에 구체적인 이유가 필요하다.

```json
{"id":"ch15-role","observation_id":"web-15","chapter":15,"format":"mcq","criterion":"기관별 역할 구별","apply":true,"target":null,"reason":"역할을 바꾼 오답을 설계하되 웹과제 표본만으로 시험 빈도를 추정하기 어렵다."}
```

style_basis의 각 항목은 criterion_id에 기준 id를 쓰고 criterion은 그 기준과, path·sha256·locator는 연결된 관찰과 일치시킨다. format은 mcq/short/any 중 하나이며 primary_chapter와 형식에 맞는 적용 기준만 허용한다. application은 문항별로 직접 쓴다. 기존 버전 없는 정책의 발행본은 기존 계약으로 검증한다.

## 사전 출제계획과 결과 대조 (policy_summary.version 3)

v2의 관찰·기준·목표를 유지하고 [근거와 경향](authoring.md)의 `evidence`, `patterns`, `conflicts`와 `plan` 목록을 추가한다. 후보 원문을 검토하거나 새 문제를 쓰기 전에 배정된 모든 행을 채운다. 객관식부터 장·순번 오름차순으로 생성된 ID와 장, 형식을 보존한다. 0문항인 장은 계획 행이 없다.

`plan`의 한 행 예시

```json
{"id":"C17-mcq-01","chapter":17,"format":"mcq","topic_id":"t17-competition","priority_tier":"B","evidence_ids":["e17-web","e17-lecture"],"criterion_ids":["r17-effect"],"target_level":2,"reasoning":"두 종의 개체 수 변화를 각각 읽고 종 사이의 관계를 판별한다.","distractor_patterns":["reverse-effect"],"deviation_reason":""}
```

- `topic_id`는 해당 장의 포함 토픽이다. `priority_tier`는 이 토픽의 전체 근거로 계산한 등급과 일치해야 한다. `evidence_ids`에는 이 토픽의 근거를 한 건 이상 연결한다. 예시에서는 평가와 강의 강조가 B를 뒷받침한다.
- `criterion_ids`는 같은 장·형식에 적용할 기준을 한 개 이상 담는다. `target_level`은 정수 1~3이고 `reasoning`에는 판단 과정을 적는다. `distractor_patterns`에는 연결된 근거에서 관찰한 오답 패턴 ID만 넣는다. 미관찰·단답형은 빈 목록을 쓴다.
- 후보의 `primary_topic_id`는 `topic_ids` 중 주 장 소속이다. `evidence_ids`에는 해당 주 토픽의 근거를, `pattern_ids`에는 그 근거와 연결된 실제 적용 패턴을 넣는다. 신규·변형 객관식의 오답 패턴은 실제 보기 분석과 일치해야 한다. 표본 없음은 인용할 수 없다.
- 선정된 복사본의 `plan_id`로 발행 순서의 p1~pN과 최초 계획을 연결한다. 주 장, 주 토픽, 필수 기준, 수준, 필수 오답 패턴 순서로 차이를 기록한다. `matched`는 일치, `substituted`는 대체, `missing`은 미배정이다. 대체는 계획의 `deviation_reason`에 구체적인 사유가 필요하다. 중복·미연결·형식·범위 오류를 사유로 면제할 수 없다.
- 기출 전용의 같은 형식 장 이동과 실제 원문 부족에는 각각 재배정·부족 사유가 자동 기록된다. 이동분은 실제 장·기준에만 집계한다. 일반 모드 부족이나 합계 0은 발행할 수 없다. 모든 모드에서 기준 미반영·목표 이탈은 기존 기준별 사유 검사도 통과해야 한다.
- 감사 결과의 일치와 대체 합계는 실제 문항 수이며 여기에 형식별 부족분을 더하면 계획 수가 된다. 실제 장·적용 기준별 번호, 등급별 고유 주 토픽 수, 장별 난이도 분포를 집계한다. 최신 패턴 목표는 계획 근거와 연결된 최신 패턴의 고유 ID 집합이며 오답 영역은 명시한 패턴만 포함한다. 실제는 후보의 적용 패턴에 연결된 후보 근거가 최신일 때만 센다. 달성 비율은 목표 중 실제 반영된 비율이며 분모가 0이면 null(해당 없음)이다.
