# 1210 (18장 생태계와 기후변화) `source_visual` 검토 기록

- **대상 팩**: `복습노트/1210/복습문제_1210_Ecosystems_and_Climate_Change.html` (SHA-256: `61a828d80ff99b10eb04121da706bd3e11054cff7e05dfaa6c778577bfe50247`)
- **현재 stage**: `aa5a36819544417daad9951c14e65165`
  - HTML: `문제설명_1210_Ecosystems_and_Climate_Change.html` (`9f35a51f37f0611618f1260de13c99c8645603959ff0df91daecacca7dda4083`)
  - MD: `.assets/문제설명_1210_Ecosystems_and_Climate_Change.md` (`eb03a9f33319d666062c801ccaa86c47a6286ce2033374e0c488a6e1cd2f5565`)
  - SVG 자산 3종: `p4-source-p4-fig-energy-flow.svg` (`b4db5514...`), `p6-source-p6-fig-biomass-pyramid.svg` (`f2233cd8...`), `p11-source-p11-fig-seasons.svg` (`da9df2cc...`)
- **검토 판정**: **pass** (문항 12 · pass 12 · fail 0 · disputed 0)

## 1. 원문 부재 및 `partC` 100% 생성 변형 팩 확인

- **기출 합본 확인**: `23, 24 소스/`에 1강~9강, 12강~15강만 존재하며 `18강*.pdf` 없음(기출 원문 0문항).
- **웹과제 확인**: `웹과제/`에 1장~9장, 12장만 존재하며 `웹과제/18장/` 없음(웹과제 원문 0문항).
- **`.pack/` 기록 대조**:
  - `복습노트/1210/.pack/question-audit.md`: `partA` 0, `partB` 0, `partC` 12문항(`p1`~`p12`) 기록 일치.
  - `복습노트/1210/.pack/key-check.md`: 원문 없음(답안지 오류 0건, 모호 문항 0건) 기록 일치.
  - `복습노트/1210/.pack/manifest.json` 및 `복습노트/1210/.pack/variants.md`: `p1`~`p12` 전원 `partC` (`data-source="생성 변형 <토픽 id>"`), 각 문항의 근거 토픽·정답·유형·형태 일치.
- **해시 및 artifact 대조**: `source.json`의 `sha256`과 실제 복습문제 HTML SHA-256 일치, `review.json`의 `artifact_hashes` 전 항목과 현재 stage 파일 일치(불일치 0건).

## 2. 공통 구조 및 원문 탭 대조

- **문제 패널 보존**: `p1`~`p12` 모두 `복습문제` HTML `<div class="problem">` ↔ `source.json` `conditions_html` ↔ stage HTML `<div data-source-field="conditions">` ↔ stage MD 본문(지문·표·ㄱㄴㄷ 진술·5개 선택지·그림 링크)이 공백 정규화 기준 100% 일치.
- **소문항·보기 모델**: 전 문항 `subparts: ["main"]`, `ask_html: ""`, `short_answer: null`. `#explain-choice-model` JSON의 `answer`·`mode: "single"`·`options: ["1","2","3","4","5"]`가 `복습문제` 정답 및 `source.json`과 12/12 일치.
- **원문 탭 유무**: 원 복습문제의 모든 카드(`p1`~`p12`)에 `<details class="original">` 생성 변형 안내문(`원문 기출이 아닌 생성 변형이에요. 다루는 혼동: … + 정리노트 절 링크`)이 들어 있으며, stage HTML에서는 12문항 모두 `<details class="original" data-original-problem="pN">`로 보존되어 넓은 화면의 `원문` 탭(`#tab-original`) 및 좁은 화면의 문제 패널 접힘, MD의 `<details><summary>기출 원문 보기</summary>`로 누락 없이 전달됨(원문 기출로 오표기하지 않고 생성 변형 안내와 정리노트 앵커 링크를 그대로 보존).
- **링크 대조**: 전 문항의 `원 문제 보기` 링크(`복습문제_1210_Ecosystems_and_Climate_Change.html#pN`)와 `details.original`의 정리노트 절 앵커 링크가 실제 파일 및 DOM `id`와 12/12 일치.

## 3. 문항별 원자료·쪽·시각 요소 대조 (`p1`~`p12`)

- **`p1`** (`생성 변형 s0-energy-input`, 답 `(3)`): 지문·5개 보기(100%·50%·뼈/가죽/노폐물·육식동물 1차 소비자·에너지 역행)가 원 복습문제·`source.json`·stage HTML/MD에서 완전 일치. `.pack/variants.md` 행, 정리노트 `#s0-energy-input`, 강의노트 18장 p.1, 교과서 18장 p.414–415(그림 18.2)와 일치.
- **`p2`** (`생성 변형 s0-productivity`, 답 `(4)`): 지문, 4열×4행 가상 표(`(가)` 3%·45,000·2,200 / `(나)` 2%·1,600·600 / `(다)` 65%·3·125, 단위 `%`·`g/m²`·`g/m²/yr`), 5개 보기가 HTML 표·MD 마크다운 표 모두 누락·변형 없이 일치. `.pack/variants.md` 행, 정리노트 `#s0-productivity`, 강의노트 18장 p.1, 교과서 18장 p.417(표 18.1: 열대우림 45,000·2,200 / 온대초원 1,600·600 / 대양 3·125)·p.418(그림 18.5: 점유율 3.3%·1.8%·65.1% 반올림 가상화) 대조 일치.
- **`p3`** (`생성 변형 s0-productivity`, 답 `(2)`): 지문 수치(`12,000 kcal/m²/yr`, `4,800 kcal/m²/yr`), 5개 보기(`7,200 kcal/m²/yr`, `50~90%` 포함) 완전 일치. `.pack/variants.md` 행(`교재 18장 p.415` 참 진술 명시), 정리노트 `#s0-productivity`, 강의노트 18장 p.1, 교과서 18장 p.415("대부분의 생태계에서, 순 1차 생산성은 총 1차 생산성의 50~90%에 이른다")·p.416–417 실제 쪽 대조 일치.
- **`p4`** (`생성 변형 s1-efficiency`, 답 `(1)`): 지문·5개 보기(`15%, 10%` 등) 및 인라인 SVG(`p4-fig-energy-flow` → `p4-source-p4-fig-energy-flow`, `viewBox="0 0 520 326"`, 요소 26개, `aria-label` 포함)와 `.assets/figures_…/p4-source-p4-fig-energy-flow.svg`·MD 이미지 참조가 완전 일치. 도식 수치(`(가)` 총 유입 `10,000` / 호흡 `6,000` / `4,000` / 다음 이동 `1,600`; `(나)` 섭식 `1,600` / 호흡 `1,000` / `600` / 다음 이동 `180`; `(다)` 섭식 `180` / 호흡 `120` / `60`, 단위 `kcal/m²/yr`) 및 상자 구조가 `.pack/variants.md`·정리노트 `#s1-efficiency`·강의노트 18장 p.1·교과서 18장 p.419(그림 18.6 실버스프링스 에너지 흐름 도식 변형)와 일치.
- **`p5`** (`생성 변형 s1-efficiency`, 답 `(5)`): 지문 수치(`8,000 kcal/m²/yr`, `1,000 kcal/m²/yr`, `500 kcal`, `10%`, `1 m²`), 5개 보기(`8명/4명`, `12.5%`, `16명/2명`, `4~5단계`) 완전 일치. `.pack/variants.md` 행, 정리노트 `#s1-efficiency`, 강의노트 18장 p.1, 교과서 18장 p.418–420 대조 일치.
- **`p6`** (`생성 변형 s1-pyramids`, 답 `(3)`): 지문·5개 보기 및 인라인 SVG(`p6-fig-biomass-pyramid` → `p6-source-p6-fig-biomass-pyramid`, `viewBox="0 0 540 175"`, 요소 15개, `aria-label` 포함)와 `.assets/figures_…/p6-source-p6-fig-biomass-pyramid.svg`·MD 이미지 참조가 완전 일치. 도식 수치(`(가)` `1차 생산자 800`, `1차 소비자` `40`, `2차 소비자` `10`; `(나)` `1차 생산자` `5`, `1차 소비자 25`) 및 정삼각형/역삼각형 구조가 `.pack/variants.md`·정리노트 `#s1-pyramids`·강의노트 18장 p.1·교과서 18장 p.420(그림 18.8 생물량 피라미드 a·b 변형)·p.421(회전율)과 일치.
- **`p7`** (`생성 변형 s1-pyramids`, 답 `(1)`): 지문·5개 보기 완전 일치. `.pack/variants.md` 행, 정리노트 `#s1-pyramids`, 강의노트 18장 p.1, 교과서 18장 p.420–421(그림 18.7–18.9, 최상위 육식자 서식지·독성 물질 축적) 대조 일치.
- **`p8`** (`생성 변형 s2-biomagnification`, 답 `(2)`): 지문(동물성 플랑크톤·작은 물고기·큰 물고기·독수리, `DDT`, `비타민 C`·수용성 물질 `X`)·5개 보기 완전 일치. `.pack/variants.md` 행(`+장섞기`), 정리노트 `#s2-biomagnification`·`1201/정리노트_1201_Animal_Nutrition.html#s0-vitamins`, 강의노트 18장 p.2, 교과서 18장 p.421–422(생물농축 박스·그림 a) 대조 일치.
- **`p9`** (`생성 변형 s2-trophic-cascade`, 답 `(3)`): 지문, `<ul class="statements">` ㄱ·ㄴ·ㄷ 3개 진술, 5개 조합 보기(`(1) ㄱ` ~ `(5) ㄱ, ㄴ, ㄷ`)가 stage HTML/MD에서 누락·변형 없이 완전 일치. `.pack/variants.md` 행, 정리노트 `#s2-trophic-cascade`, 강의노트 18장 p.2, 교과서 18장 p.422–423(그림 18.10) 대조 일치.
- **`p10`** (`생성 변형 s3-biogeochemical`, 답 `(5)`): 지문·5개 보기 완전 일치. `.pack/variants.md` 행, 정리노트 `#s3-biogeochemical`, 강의노트 18장 p.2, 교과서 18장 p.424(그림 18.11) 대조 일치.
- **`p11`** (`생성 변형 s3-climate-seasons`, 답 `(4)`): 지문(`23.5°`), 5개 보기(`12월 22일경`, `90°` 포함) 및 인라인 SVG(`p11-fig-seasons` → `p11-source-p11-fig-seasons`, `viewBox="0 0 560 245"`, 요소 25개, `aria-label` 포함)와 `.assets/figures_…/p11-source-p11-fig-seasons.svg`·MD 이미지 참조가 완전 일치. SVG 기하 확인: 왼쪽 `(가)`·오른쪽 `(나)` 모두 자전축이 수직선에서 오른쪽으로 `23.5°` 기울어지고 적도 점선이 자전축에 직교하며, 태양에서 향하는 동일 폭(`18px`) 평행 광선이 `(가)` 북반구의 좁은 호(약 `19.7px`)와 `(나)` 북반구의 넓은 호(약 `35.2px`)에 닿아 물리·기하 모순 없음. `.pack/variants.md` 행, 정리노트 `#s3-climate-seasons`, 강의노트 18장 p.2, 교과서 18장 p.430·432(그림 18.16–18.17) 대조 일치.
- **`p12`** (`생성 변형 s3-global-warming`, 답 `(2)`): 지문·5개 보기(`생물계절의 앞당김`, `한랭적응종`, `종조성과 상대수도`, `온난적응종`, `모기`) 완전 일치. `.pack/variants.md` 행, 정리노트 `#s3-global-warming`, 강의노트 18장 p.2, 교과서 18장 p.436 대조 일치.
