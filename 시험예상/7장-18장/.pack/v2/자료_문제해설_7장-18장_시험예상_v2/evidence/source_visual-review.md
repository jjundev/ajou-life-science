# `source_visual` 검토 근거 보고서 (`exam-7장-18장-시험예상_v2`)

- **검토자**: `source_visual-reviewer-subagent`
- **최종 판정**: **PASS** (재검토 완료 · 전 75문항 **75/75 pass · fail 0 · disputed 0**)
- **최종 검증 대상 (재빌드 스테이지)**:
  - `source.json` (`sha256: 9269097d3b27c23d72d70dfa8e91bec9ef26696d50e01141d87726346eb4a68c`)
  - `.exam-draft-8699206420ba4a66b77d84eff6c3497d/7장-18장/.pack/v2/{pack.json, source-manifest.json, presentations.json}`
  - Stage HTML: `stage/bfc1a66d4fa5457eb98bdbdad41ee375/문제해설_7장-18장_시험예상_v2.html` (`sha256: 9dff70072963764a06b4ac33c0b0ebf380633edbaa24aee47fb4671311434a4c`)
  - Stage MD: `stage/bfc1a66d4fa5457eb98bdbdad41ee375/.pack/v2/문제해설_7장-18장_시험예상_v2.md` (`sha256: e579fe10c7ccab88c25981ce3a6135d0277aec50f04f75fc77da3f50e0bf5576`)
  - `machine.json`: `status: pass`, `errors: []`

---

## 0. 1차 결함 교정 재확인 (`stage/5334bd95...` → `stage/bfc1a66d...`)

- **변경 범위 확인**: 이전 스테이지(`5334bd9591054125bf3c7e8d59b2dc45`) 대비 변경된 해설 조각은 정확히 `p25.html`, `p29.html` 2개뿐이며 나머지 73개 조각은 바이트 동일(회귀 0건).
- **`p25` 교정 확인**: `explanations/p25.html` 및 새 스테이지 HTML·MD `understand`에서 `"기출 원문의 인쇄 정답은 확인되지 않았어요."` 오기 문구가 삭제되어 `"다섯 가지 고위 뇌 기능 가운데 대뇌의 좌측반구에서 조절하지 않는 능력(즉, 우측반구가 주로 담당하는 능력) 한 개를 골라요."`로 정상 반영됨. `evidence/author-p21.md`(RUN·새 스테이지 동기화 파일 동일) L6·L16·L77에도 `12강 합본.pdf` p.1 q.7 붉은색(`#c75252`) 인쇄 정답 ② 일치로 정정 완료.
- **`p29` 교정 확인**: `explanations/p29.html` 및 새 스테이지 HTML·MD `understand`에서 `"기출 원문의 인쇄 정답은 확인되지 않았어요."` 오기 문구가 삭제되어 `"헤모글로빈(hemoglobin, Hb)의 O₂ 해리곡선(산소 포화도 곡선)과 혈액 pH·CO₂ 변화의 관계를 옳게 설명한 빈칸 문장 한 개를 골라요."`로 정상 반영됨. `evidence/author-p21.md`(RUN·새 스테이지 동기화 파일 동일) L6·L20·L121에도 `13강+합본.pdf` p.5 q.42 붉은색(`#c75252`) 인쇄 정답 ④ 일치로 정정 완료.

---

## 1. Freshness 및 입력 무결성 대조

- `source-manifest.json`: 총 2,014개 항목 전부 `present`이며 현재 디스크 파일 SHA-256과 **2,014/2,014 일치** (변경 0, 누락 0, 부재 파일 신규 등장 0, 경고 0).
- `source.json` `context_hashes`: **2,191/2,191 SHA-256 일치**, `source.json.path` (`시험예상문제_7장-18장_v2.html`) SHA-256 일치.
- `presentations.json`: 시험형(`시험예상문제_7장-18장_v2.html`)·연습형(`시험예상문제_7장-18장_연습형_v2.html`) 모두 존재, SHA-256 일치, 문항 ID `p1`–`p75` 75/75 일치.
- `pack.json` `source_refs`: 전 75문항 총 134건 모두 디스크 존재 및 SHA-256 일치.
- 75문항 지문·조건 일치: `pack.json` == `source.json` == Stage HTML 문제 패널 **75/75 일치**.

---

## 2. 그림 SVG 시각 대조 (6문항: `p20, p22, p32, p34, p38, p44`)

전 6건의 새 스테이지 SVG(`.pack/v2/figures_문제해설_7장-18장_시험예상_v2/*.svg`)가 원 `웹과제/*/image/q*.svg` 및 `questions.json`(`review.status == verified`)의 `exam.sha256`과 바이트 단위 일치하며, `svg_pngs/*.png` 시각 판독 결과 해설의 축·라벨·단계 번호·보기 기호 매핑과 모두 일치함.

| 문항 | 원천 그림 | Stage SVG (SHA-256 앞 16자) | 시각 대조 결과 |
|---|---|---|---|
| `p20` | `웹과제/12장/image/q03.svg` | `4ebbda48e5fc67c1` | PASS — 활동전위 곡선 A(역치 -50mV)·B(정점)·C(재분극)·D(과분극)·E(회복), 보기 A=C·B=B·C=A·D=E·E=D 매핑 정확 |
| `p22` | `웹과제/12장/image/q14.svg` | `0ca9a5a61fd10911` | PASS — 화학시냅스 1~5번 단계·확대 원(3,4,5) 및 시냅스전·후세포막 라벨 일치 |
| `p32` | `웹과제/14장/image/q02.svg` | `c489653e48428b74` | PASS — Y자 항체 1(팔 끝 타원)~6(줄기 말단 타원)·`-S-S-`(4), 보기 D=1 매핑 정확 |
| `p34` | `웹과제/14장/image/q11.svg` | `672986969b7cd7e1` | PASS — 줄기세포→(가)→(나) X표 제거→항원→(다)→활성화된 세포집단→(라)→작동세포(마)·항체 일치 |
| `p38` | `웹과제/15장/image/q03.svg` | `bb29d8ee08091cc5` | PASS — 네프론 A(사구체)·B(보먼주머니)·C(헨레고리 하행지)·D(모세혈관)·집합관 하향 화살표 일치 |
| `p44` | `웹과제/17장/image/q03.svg` | `08eb9ea0ff0b833d` | PASS — `지수적 생장 dN/dt = 1.2N`, `로지스트형 생장`, 수평선 `N = 600` 축·범례 일치 |

---

## 3. 기출 원문 10문항 시각·PDF 직접 대조 (`past_pages/*.png` & `23, 24 소스/*합본.pdf`)

10문항 모두 PDF 페이지 이미지(`past_pages/*.png`) 시각 판독과 PyMuPDF 스팬 색상(`#c75252` 붉은 인쇄 정답) 직접 검사로 대조함. 재빌드 스테이지에서 지문·보기·카드 정답키·해설 기술 **10/10 완전 일치**.

| 문항 | 원 PDF 위치 | PDF 붉은 인쇄 정답 (`#c75252`) | 카드 답 | 대조 판정 |
|---|---|---|---|---|
| `p1` | `7강 합본.pdf` p.9 q.68 (`ch7_p9.png`) | ③ `0.49 AA, 0.42 Aa, 0.09 aa` | C | PASS |
| `p2` | `7강 합본.pdf` p.2 q.14 (`ch7_p2.png`) | ① `허튼 – ... 격변설` | A | PASS |
| `p3` | `7강 합본.pdf` p.8 q.62 (`ch7_p8.png`) | ② `방향성 선택` | B | PASS |
| `p10` | `8강 합본.pdf` p.2 q.14 (`ch8_p2.png`) | ① `한 종의 수컷 파리의 “날개 흔들기” 춤...` | A | PASS |
| `p11` | `8강 합본.pdf` p.2 q.13 (`ch8_p2.png`) | ⑤ `개체군 사이에서 유전자 확산을 방해한다` | E | PASS |
| `p18` | `9강 합본.pdf` p.2 q.17 (`ch9_p2.png`) | ② `양막류` | B | PASS |
| `p25` | `12강 합본.pdf` p.1 q.7 (`ch12_p1.png`) | ② `음악적 예술적 능력` | B | PASS (1차 오기 교정 완료) |
| `p29` | `13강+합본.pdf` p.5 q.42 (`ch13_p5.png`) | ④ `폐의 높은 pH에서 ... 설명한다` | D | PASS (1차 오기 교정 완료) |
| `p37` | `14강+합본.pdf` p.4 q.30 (`ch14_p4.png`) | ③ `BCR과 TCR을 암호화 하는 유전자는 같다` | C | PASS (문항 결함 E 엄밀성 공개 일관) |
| `p43` | `15강+합본.pdf` p.2 q.19 (`ch15_p2.png`) | ⑤ `집합관이 물에 대하여 투과성이 되도록 아쿠아포린 분자 수를 증가시킨다` | E | PASS |

---

## 4. 웹과제 원문 20문항 및 변형·신규 45문항 대조

- **웹과제 원문 20문항** (`p8, p14, p15, p16, p20, p21, p22, p26, p27, p31, p32, p33, p34, p38, p40, p44, p45, p46, p50, p51`): `웹과제/{8,9,12,13,14,15,17,18}장/questions.json`(전부 `review.status == verified`)과 지문·보기·그림·추론답(`official_answer: null`, `answer_status: reasoned`) 20/20 일치.
- **변형·신규 45문항**:
  - `past/variant` 4문항(`p56` ← 7강 p.9 q.67, `p58` ← 8강 p.3 q.17, `p61` ← 9강 p.2 q.11, `p65` ← 12강 p.2 q.15): 합본 PDF 이미지(`ch7_p9.png`, `ch8_p3.png`, `ch9_p2.png`, `ch12_p2.png`) 시각 대조 완료; 모두 단답형 변형으로 `[기출 변형]` 정확 표기.
  - `web/variant` 18문항: 원 `questions.json` 문항 존재 및 실질 변형 확인, `[웹과제 변형]` 정확 표기.
  - `new/generated` 23문항: `[새 예상문제]` 정확 표기, `source_refs` 전원 실존·SHA-256 일치.
  - 45문항 전체에서 기출 원문·웹과제 원문 사칭 표기 **0건**.

---

## 5. Exam-Profile 화면 표시 및 단답형 계약 대조

- **제목·목차·앵커**: HTML `<nav>` 목차, HTML `<h3>`, MD 목차, MD `###` 모두 75/75 `[출제 방식] PN. 문제개념`(`concept_summary` 재사용, `#p1`–`#p75`) 정확 일치. 화면 `<title>`·상단 제목·MD H1에 내부 버전 번호(`v2`) 미표시 확인.
- **문제 패널 보기·선두 번호**: 55/55 객관식이 `explain-choice-model`에 `showOptionIds: true`, `options: ["A".."E"]`(`p50`은 `["A".."D"]`)로 등록되어 `panels-ui`에서 `(1)` 선두 번호 제거 후 `A.`–`E.` 통일 표시됨. 75/75 첫 문단에 잔여 원본 문항 번호 0건.
- **독자용 출처 미노출**: 새 스테이지 HTML 본문·표·그림 설명·우측 요약(`sum`) 및 MD 해설 본문에서 교재·교과서·강의노트 장·쪽·그림 번호 출처 노출 **0건**.
- **단답형 20문항 (`p56`–`p75`)**: `canonical`·`accepted` 전체 별칭·`case_sensitive: false`가 `pack.json`·`source.json`·Stage HTML·Stage MD 4곳 모두 **20/20 일치**하며 대소문자·단위·띄어쓰기 채점 기준이 해설에 명시됨.
- **HTML 링크 검증**: 새 스테이지 HTML의 363개 `href`(정리노트 개념 링크 136개 포함) 파일·앵커 **0건 깨짐**.

---

## 6. 비차단 참고 메모 (업스트림·템플릿 고유 동작, 해설 저작 결함 아님)

1. `p14`(`ㄱ..`), `p15`(`(가):.`), `p16`(`가..`): 업스트림 `bio-exam-forecast`의 `exam_sources.py:155`가 `statements` 항목 `id` 뒤에 `". "`를 일괄 붙여 초안 시험 HTML에 들어간 미세 문장부호 중복이며, `bio-problem-explain`은 입력 `.problem` 원문을 보존하므로 그대로 유지됨.
2. Stage MD(`.pack/v2/문제해설_7장-18장_시험예상_v2.md`)의 원 문제·정리노트 상대 링크: `assets_path.py:79`(`rebase_md`)가 2단 숨김 폴더(`.pack/v2/`)에도 `../`를 1회만 붙여 1단계 부족하게 생성되는 템플릿/CLI 고유 동작이 관찰됨(HTML 링크 및 MD 그림 경로는 정상, `machine.json` `pass`).
