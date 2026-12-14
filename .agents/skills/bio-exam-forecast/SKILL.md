---
name: bio-exam-forecast
description: 생명과학 중간·기말 시험 예상문제를 사용자 지정 장 범위와 문항 수로 기출 전용 또는 일반 모드에서 연습형·시험형의 별도 HTML과 공통 상세 해설로 만들 때 사용한다. "1장~6장 시험 예상문제", "중간고사 모의시험", /bio-exam-forecast [장 범위]에 사용한다. 장별 웹과제 예상은 bio-webquiz-forecast, 수업 정리·복습문제는 bio-review-pack을 사용한다.
---

# 생명과학 시험 예상문제

입력 범위에서 요청한 문항(기본 객관식 55문항과 단답형 20문항)을 한 번 저작하여 연습형·시험형 문제 HTML을 각각 만들고, 공통 상세 해설 HTML을 만든다. **HTML 3개가 모두 검증·발행되어야 완료**다. [두 풀이형 공통 계약](references/dual-html.md)을 먼저 읽는다. 55+20은 사용자 가정이며 실제 시험의 확정 형식·적중률이 아니다. 장별 균등·출처 배합은 생성 정책이다. 웹과제 재출제 비율은 알려져 있지 않다.

`SKILL`은 이 파일의 실제 폴더, `REPO`는 저장소, `RUN`은 새 빈 임시 폴더다. Python 3.10+, 기존 `requirements-question-bank.txt`의 jsonschema가 필요하다. 실제 경로를 넣어 `python3 SKILL/scripts/exam_cli.py COMMAND ...`로 실행한다. CLI는 저작·의미 검토를 자동 수행하거나 pass를 만들지 않는다.

## 입력 옵션

- 연속 범위 안에서 사용자가 제외한 장은 prepare에 `--exclude 10 11 16`처럼 지정한다. 양 끝 장은 범위 자체를 조정한다. 제외는 run.json과 scope.json에 보존하고 나머지 장에 전 문항을 배정한다. 폴더명은 입력 범위를 유지하며 실제 포함·제외 장을 보고한다.

- `prepare`에 `--mcq 55 --short 20`을 기본으로 사용한다. 각각 0 이상 정수이며 합계는 1 이상이다. “객관식만 30개”는 `--mcq 30 --short 0`, “단답형만 10개”는 `--mcq 0 --short 10`이다. 한 형식의 수만 명시하고 단독 요청이 없으면 다른 형식은 기본값을 유지한다.
- “기출만”, “기출 전용”은 `--past-only`를 추가한다(기본 false). **시험 기출 원문과 웹과제 원문**만 허용한다. 변형·형식 전환·창작은 금지한다. 원문은 그대로 두고 최신 경향을 선정에 반영한다.
- 예시 `$bio-exam-forecast 7장~15장 --mcq 30 --short 0 --past-only`. 설정은 prepare에서 한 번 지정하고 후속 명령은 RUN에서 읽는다. 새 RUN의 정책 버전은 3이다. 기존 RUN과 발행본은 원래 정책을 유지한다.

## 실행

1. `prepare --repo REPO --scope '1장~6장' --run RUN [--mcq M] [--short S] [--past-only]`. 단일 장·연속 범위만 받는다. [계약](references/pack-contract.md)을 읽는다. 문제·모든 보기·그림을 판단하는 데 필요한 지식이 입력 범위에 속해야 한다. 이전 장도 범위 밖이면 필수 지식으로 쓰지 않는다.
2. **매 실행에 원본을 새로 읽는다.** 다음 자료를 모두 확인한다. [공통 출제 경향](../bio-review-pack/references/webquiz-style.md), [장별 원본 관찰](../bio-review-pack/references/webquiz-observations.md), [공통 노트 피드백](../bio-review-pack/references/note-feedback.md), 선택 범위의 `웹과제/N장/note-feedback.md`, `questions.json`, `intake.md`. 공통 MD는 필수, 장별 부재는 manifest의 missing 기록으로 남긴다. 실제 은행·파일 상태가 오래된 MD 서술과 다르면 현재 검증된 파일을 사용하고 불일치를 공개한다. 경향 본문을 여기 복제하지 않는다.
3. [저작 규칙](references/authoring.md)에 따라 강의노트·STT·교과서·기출을 읽고 `RUN/scope.json`의 포함 토픽/근거를 작성한다. 읽은 절·판별 기준·장별 적용/비적용을 `policy-notes.md`에 기록한다. 선택 범위의 `복습노트/*/.assets/장마감_*_<N>장.md`가 있으면 §1의 노트 미수록 강의노트 항목을 함께 열어 원천 확인 결과(포함 후보 vs 제외 공지·오삽입 제외)를 `policy-notes.md`에 적는다. [장별 경향 기록 규칙](references/pack-contract.md)에 따라 웹과제·기출·강의 근거를 분리하고 유형·난이도·오답 설계 기준을 정해 `policy-summary.json`에 기록한다. 불명확하면 target은 null과 이유를 둔다. 해시만 기록하고 실제 읽기를 대신하지 않는다. 새 유형을 고정 enum으로 제한하지 않는다.
4. [근거와 경향](references/authoring.md)에 따라 `policy-summary.json`에 장별 원문 관찰과 토픽별 `evidence`를 연결한다. 원문 가족과 회차를 구별하고 날짜의 의미와 비교 가능성을 확인한다. 출처가 충돌하면 `conflicts`에 판단 근거를 기록한다. 범위 전체의 발문·개념·추론·오답·자료·재출제 관찰을 `patterns`로 묶고 단일 관찰과 독립 재등장을 구별한다.
5. **후보를 검토·저작하기 전에** [사전 출제계획](references/pack-contract.md)의 `plan`을 요청 수만큼 채운다. 배정된 ID·형식·장을 유지하고 주 토픽과 등급, 근거, 적용 기준, 수준, 판단 과정과 관찰한 오답 패턴을 정한다. 선정 결과에 맞춰 최초 계획을 덮어쓰지 않는다.
6. 원문 초안과 일반 모드에서만 허용하는 새 문제를 `candidates.json`에서 검토·저작한다. 각 후보의 `primary_topic_id`와 실제 적용한 `evidence_ids`, `pattern_ids`를 기록한다. 신규·변형 객관식은 정답키 이외의 보기마다 `distractors`에서 관찰과 창작을 구분하고 단답은 `rejected_answers`와 허용답의 충돌을 점검한다. 문항별 `style_basis`에 `criterion_id`·경로·SHA·절·판별 기준·실제 적용을 연결한다. 미확인 정답·결함·불필요한 범위 확장은 제외한다. 응시 선택을 공식 답으로 간주하지 않는다. 원문 재사용은 조건·수치·보기 순서·그림을 그대로 보존하고 수정 시 variant로 표시한다.
7. [선정](references/selection.md)에 따라 `select --run RUN`. `selection-report.md`에서 계획별 일치·대체·미배정과 실제 번호, 반영 기준과 최신 패턴의 근거를 대조한다. 차이가 있으면 후보를 보강하고 다시 선정한다. 불가피한 대체는 계획 행에, 미반영·목표 이탈은 해당 기준에 각각 `deviation_reason`을 기록하고 재선정한다. `policy_gap`이나 선정 오류를 해소하기 전에는 빌드할 수 없다. 일반 모드는 부족하면 범위 내에서 추가 저작한다. 기출 전용은 해당 장의 원본 PDF까지 확인하고 같은 범위의 다른 장에서 같은 형식으로 보충한다. 그래도 부족하면 확보한 수만 발행하고, 합계 0이면 부족을 보고하고 중단한다. 반복·빈 문제로 수를 채우지 않는다.
8. **생성 전에 [확정 화면·동작 양식](references/exam-ui.md)을 읽는다.** 사용자 확정 레퍼런스는 1장~6장 v9이며 시험형의 화면·동작 기준으로만 사용한다. 새 문제는 최신 원자료와 경향으로 저작한다. 시험형은 `concept_summary`, 객관식 자동 이동, 상단 `다시 풀기`, 마지막 `전체 제출`, 제출 후 결과·5열 채점표·복기 프롬프트를 유지한다. 연습형은 기존 웹과제 복습문제 템플릿·상호작용을 사용하며 보기별 설명·다시 풀기·애매함 표시·단답형 입력과 `답 확인`·복기 프롬프트를 제공한다. 객관식에는 `option_explanations`를 모든 보기에 명시한다. `build --run RUN`이 두 문제판과 `presentations.json`을 함께 생성하고 `check --run RUN`이 둘을 검사한다. 한 요청에서는 최종본 한 세트만 남긴다. 첫 세트는 v1이며 같은 범위의 별도 새 시험지 요청에만 다음 번호를 쓴다. 재선정·검토·수정은 동일 RUN과 번호를 유지한다. 초안은 저장소의 숨김 작업 폴더에서 검토한다. build가 출력한 절대 경로를 사용하고 초안을 시험예상 폴더에 직접 복사하지 않는다.
9. [검토](references/verification.md)를 읽고 `blind --run RUN --out NEW/index.html`로 만든 **그림·표를 보존한 HTML**을 별도 독립 풀이자에게 준다. 계획·선정 보고서·문항별 근거·정답키·풀이·출처·설계표·모델은 주지 않는다. 학습 근거는 제공한다. 작성자가 독립 검토를 자처하지 않는다. `source_visual/content_scope_style/independent/browser` 네 검토를 실제 N문항 각각 실제 수행하고 현재 input_hash의 question-review.json에 근거를 적는다. 자동 검사는 학술·범위·경향·문항 간 답 노출 검토를 대신하지 않는다. `check --run RUN --final`.
10. [해설 인계](references/explanation-handoff.md)에 따라 `bio-problem-explain`을 **명시 문제 HTML 경로**로 실행한다. exam profile은 p1~pN과 실제 단답형의 정답·허용답을 보존한다. 기존 all/최신 자동 선택은 복습노트만 유지한다. 해설 네 검토와 발행 게이트도 통과한다.
11. 최초 검토 후 수정은 문제·해설 합계 최대 2회다. 수정 전 `repair --run RUN --reason '구체적 원인'`. 새 해설 RUN으로 예산을 초기화하지 않는다. 문제 변경은 두 문제판 재빌드·재검토+새 해설 추출, 해설 변경은 build/check+네 검토다. `status --run RUN --explanation ABS_HTML`로 현재 근거·검토·산출물을 확인한다. `ready_to_publish`이면 다음 단계로 진행한다. 두 문제판만 검증되면 partial, 어느 문제판이든 미검증이면 unverified로 보고하고 파일별 상태를 밝힌다.

12. 해설 스킬의 publish는 초안 검토 단계다. `exam_cli.py publish --run RUN --explanation ABS_초안_해설_HTML`로 최종 발행한다. 성공 후 RUN의 run.json에서 question_html과 explanation_html을 다시 읽고 최종 경로로 status를 실행한다. complete인 경우에만 `시험예상/<범위>/`의 HTML 세 개를 전달한다. 실패하면 발행을 보류하고 원인을 보고한다. 기존 완성본을 삭제하거나 버전 번호를 수동으로 바꾸지 않는다.

v9 양식 채택은 학술 검토 완료를 뜻하지 않는다. 새 문제·해설은 정해진 검토와 발행 게이트를 각각 통과해야 한다.

최종 보고: 연습형·시험형·상세 해설의 HTML 3개 링크와 각각의 검증 상태, 두 문제판 브라우저 검토 근거, 요청·실제·부족 수, 시험 기출·웹과제·신규 각각의 수, 장별 형식 수, 출처 목표/실제 차이와 사유, 장별 경향 근거·적용 문항 번호·난이도 분포·미반영 이유, 이전 버전 중복, 공식 답 미확인·미해결. 입력 파일 변경·삭제·missing 파일 신규 등장이나 범위 내 기출 PDF 추가는 검토를 무효화한다. 원자료가 바뀌면 새 RUN으로 prepare부터 다시 진행한다. 다음 실행은 최신 MD를 읽지만 기존 HTML이 자동 갱신되지는 않는다. 설치 검증은 합성 자료만 사용하며 실제 세트·커밋·푸시를 자동 추가하지 않는다.
