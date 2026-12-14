# 범위·원문·단답형 저작

prepare가 만든 초안은 의미 검토 전 자료다. 실제 공통 MD 세 개와 해당 장 feedback을 열고 읽은 절/요약/적용/비적용 이유를 policy-notes에 적는다. 문항의 style_basis를 그 기록과 연결한다. 경향의 오래된 bank 상태는 현재 검증된 파일과 비교하여 불일치를 적는다. 유형·난이도는 최신 자료에서 실행별로 정한다. 고정 15문항·A~E 균등·이전 장 허용을 시험에 적용하지 않는다.

토픽은 강의노트/PDF/STT/교과서에 연결한다. 그림이 판단에 필요하면 PDF 페이지나 원본 이미지를 실제로 연다. 텍스트 추출 성공은 시각 확인이 아니다. 수업 설명 누락만으로 시험 제외를 단정하지 않는다. 해당 장의 `복습노트/*/.assets/장마감_*_<N>장.md`가 있으면 §1의 수업 미언급·노트 미수록 강의노트 항목을 확인하고, 제외 공지·오삽입과 원천 확인이 필요한 핵심 수치·성질·표기 차이를 `policy-notes.md`에 구분해 기록한다. required_chapters에는 정답뿐 아니라 모든 보기와 그림에 필요한 장을 넣는다. scope_status=uncertain은 최종 선정에서 제외하고 확정 근거를 찾는다.

웹과제는 complete validator를 통과한 bank에서만 원문으로 가져온다. observations.selected_option_id는 응시 선택, analysis.answer_option_id는 분석 답, official_answer는 별도 공식 답이다. reasoned 답을 공식이라 쓰지 않는다. 충돌/모호함/그림 미확인은 제외·보류한다. 원문은 조건·숫자·순서·그림 전체를 유지한다. 수정하거나 단답형으로 전환하면 variant다. 원문 payload hash를 새 저작에 맞춰 임의로 갈아끼우지 않는다.

기출 collector는 복습 카드 기반 발견 도구다. 카드 파일명/기존 답을 검증으로 간주하지 말고 `23, 24 소스/` PDF 원페이지·답안과 대조한다. PDF 근거 path/hash/locator를 source_refs에 추가한다. 원문 미확정이면 보류한다.

기출 전용에서는 카드 목록 외에 선택 범위의 원본 PDF에서 누락된 객관식과 실제 단답형을 직접 확인한다. 객관식은 exam_sources.draft, 단답형은 `exam_sources.past_short_draft(repo, chapter, pdf, locator, id_, problem_html, answer)`로 전사 초안을 만들 수 있다. pdf는 저장소 상대 경로, locator는 페이지와 문항 번호, answer는 계약의 단답 정답 객체다. PDF 근거 role은 past_pdf로 하고 웹과제는 수집기의 bank 근거와 ID를 유지한다. 발문·그림·보기·정답을 원본과 대조하고 검토 근거를 기록한 뒤에만 hold_reason을 제거한다. 검증된 웹과제 원문과 같은 시험 기출은 같은 family_id로 묶는다. 미반영 경향은 원문을 고치지 말고 deviation_reason에 사유를 적는다.

새 문제는 범위 내 포함 토픽으로 만든다. 낯선 표현에 대한 참 판정·개념 경계·방향/대상 비교 등 최신 MD의 기준을 문항에 실제 적용한다. 최소 추론 수(level 1~3)를 기록하고 이유 없는 복잡화는 피한다. 새로운 유형을 enum 제한 때문에 버리지 않는다. 변형 가족과 문제 간 답 노출을 점검한다.

v3 신규·변형 객관식의 `distractors`에는 `answer.option_id`를 제외한 모든 보기 ID를 키로 적는다. 각 보기에 혼동 지점(`confusion`), 그럴듯한 이유(`plausible_reason`), 발문에 따른 제외 이유(`rejection_reason`), 중의성과 복수 정답 가능성을 확인한 내용(`ambiguity_check`)을 적는다. 실제 관찰을 적용했다면 `origin=observed`와 오답 영역의 `pattern_id`를 기록한다. 해당 ID를 후보의 `pattern_ids`에 넣고 그 경향의 근거를 후보의 `evidence_ids`에도 연결한다. 새로 설계했다면 `origin=authored`와 `pattern_id=null`을 쓴다. ‘옳지 않은 것’을 묻는 문항에서는 사실인 진술이 발문의 선택 조건을 충족하지 않는 이유를 적는다. 원문에는 `distractors`를 선택적으로 기록하고 원문 payload와 `option_explanations`를 보존한다.

단답은 무엇을 어떤 단위와 형식으로 쓰는지 명시한다. 정답과 허용 표현, 대소문자 구별을 직접 정한다. Aa/aa, DNA/dna 등 의미가 다르면 대소문자를 보존한다. 1/2와 0.5 또는 기호·한글·영문 동의어를 허용하려면 `accepted`에 각각 적는다. 수치의 허용 범위와 표기 차이를 검토하고 허용 표현이 모두 같은 정답을 가리키는지 확인한다. v3 신규·변형 단답의 `rejected_answers`에는 대표 오답(`text`)과 혼동 이유(`reason`)를 한 쌍 이상 기록한다. 정답, 허용답, 오답에 같은 정규화 규칙을 적용해 서로 충돌하는지 확인한다. 원문은 확인한 답안과 허용 범위를 보존하며 오답 분석은 선택 사항이다. 미등록 답을 자동 오답으로 단정하지 않고 자기채점으로 넘긴다.

선정 전에 review.scope/key/source/style/family의 실제 evidence를 작성한다. 일괄 pass 복제·TEST ONLY fixture의 실자료 사용은 금지한다. 스크립트는 답안 의미·경향 적용·학술 난이도를 증명하지 않는다.

## 경향을 문항으로 옮기는 방법

1~3장은 webquiz-style.md §1·2의 해당 장 열을, 4장부터는 webquiz-observations.md의 해당 장 절을 읽는다. 장별 원문과 대조하고 충돌·누락·대체 근거를 기록한다. 기출은 원본 PDF 쪽과 답을 확인한 자료만 별도 관찰로 등록한다. 중간·기말 구분이 불명확하면 ‘시험 구분 미상’으로 적는다. 웹과제와 기출에서 같은 문제를 발견해도 독립적인 두 표본으로 합산하지 않는다.

발문 형태, 판단할 개념 경계, 필요한 추론 단계, 오답이 그럴듯한 이유를 구분해 적용한다. 예를 들어 ‘옳지 않은 것’이라는 발문만으로 기관별 역할 구별을 집계하지 않는다. 역할을 뒤바꾼 보기가 어느 조건에서 틀리는지 application에 적는다. 단답형은 혼동하기 쉬운 용어와 허용답 경계를 적는다. 난이도 level은 실제 최소 추론 단계로 검토한다. 웹과제 빈도를 시험 배분에 그대로 옮기거나 미출제 주제를 배제하지 않는다.

## v3 근거와 경향 기록

장별 공통 MD 관찰과 기준을 유지한다. 복습 카드와 공통 MD로 원문을 찾은 뒤 원문 위치마다 별도 관찰을 등록한다. 각 관찰은 기존처럼 적용 또는 비적용 기준과 연결한다. `policy-summary.json`의 `evidence`에는 아래 필드를 모두 넣는다.

- `id`는 근거의 고유 ID, `observation_id`는 원문 관찰 ID, `topic_id`는 해당 장의 포함 토픽 ID다. 모든 포함 토픽에 등급을 정할 근거가 필요하다. `kind, chapter, locator`는 관찰과 같아야 한다. 경로와 SHA는 관찰에서 가져온다.
- `kind=web`은 해당 장 questions.json의 문항 ID를 locator로 쓴다. `assessment_id, date`는 은행의 assessment.id와 assessment.date를 옮기고 `series=web`으로 둔다. 실제 응시일을 확인했다면 `date_kind=assessment`, 원본 캡처일이면 `capture`, 구별할 수 없으면 `unknown`을 쓴다. 은행 날짜만으로 응시일임을 단정하지 않는다. 검증된 원문 ID에 연결된 보기 진단·분석 답 상태·공식 답은 각각 option_diagnostics, answer_status, official_answer로 조회한다.
- `kind=past`는 원본 PDF에서 2쪽 3번이면 `locator=p2:q3`으로 적는다. 검토자가 확인한 `assessment_id, series, date, date_kind`를 **관찰과 근거 양쪽**에 동일하게 적는다. series는 midterm, final 또는 unknown이다. 날짜는 문자열 YYYY-MM-DD 또는 YYYY, 미상이면 null이다. date_kind는 assessment 또는 unknown이다. 원문에서 회차를 구분할 수 없으면 assessment_id는 null이다.
- 평가 근거는 `emphasis=null`로 두고, 같은 회차에는 같은 assessment_id를 쓴다. 동일 원문은 웹·기출을 통틀어 같은 `family_id`로 묶는다. `kind=teaching`은 `assessment_id, series, date, date_kind, family_id`가 모두 null이다. `emphasis`는 명시적인 시험·중요 강조면 exam, 수업 강조면 lecture, 강의 핵심이면 core, 해당 없으면 null이다. 관찰 finding에 발언이나 해당 대목을 기록한다.

토픽 등급은 S(명시적 시험·중요 강조), A(회차와 가족이 모두 다른 평가 쌍), B(평가와 수업 강조), C(평가), D(강의 핵심·강조만 있음) 순으로 결정한다. 최신성은 같은 장·series·date_kind 안에서 알려진 두 회차 이상을 비교한다. 연도는 그해 전체 기간으로 취급한다. 가장 늦은 회차가 다른 모든 회차보다 확실히 뒤일 때만 해당 회차의 모든 근거 ID를 recent에 넣는다. 웹 은행 한 개로 이전 회차를 추정하지 않는다.

`patterns`는 각 항목에 고유 id, axis, label과 근거 ID 목록 evidence_ids를 적는다. 영역은 발문(stem), 개념(concept), 추론(reasoning), 오답(distractor), 자료(material), 재출제(reuse)다. 결과는 ID별로 출처 목록 sources와 status를 제공한다. 독립 평가 쌍이면 repeated, 그 외는 single이다. 관찰하지 못한 영역은 `none:<axis>`에 status=none으로 표시하므로 문항 근거로 인용하지 않는다.

상충하는 관찰은 한쪽 관찰의 `conflicts_with`에 상대 관찰 ID 목록을 적고 `conflicts`에 양쪽의 evidence_ids와 어느 쪽을 채택했는지 설명한 reason을 기록한다. 코드는 ID·장·경로·해시·위치와 기록 간 일치 여부를 확인한다. PDF 쪽의 실제 내용과 회차, 날짜의 성격, 원문 가족, 발언의 의미와 상충 여부는 저작자가 원자료를 열어 검토한다.
