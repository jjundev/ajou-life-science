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
