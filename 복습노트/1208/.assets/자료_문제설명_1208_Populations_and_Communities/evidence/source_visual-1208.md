# source_visual 검토 기록 — 1208 (Populations_and_Communities)

- 대상 stage: `stage\4d85510a7865426989549c0400c517f9`
- 입력 복습문제: `복습노트\1208\복습문제_1208_Populations_and_Communities.html` (`sha256: 7cc8d913dd3de081780213e0447e139e39aae48ae4fdc9bfa68fd28cb99319d1`)
- 검토 결과: **15/15 pass (결함 0건, disputed 0건)**

## 1. 원천 자료 존재 여부 및 stage 보존 점검

- 기출 합본(`23, 24 소스\`): 1강~9강, 12강~15강만 존재하며 **17강 합본 PDF 없음**(`.pack/question-audit.md`, `.pack/key-check.md`와 일치).
- 웹과제(`웹과제\`): 1장~9장, 12장만 존재하며 **17장 `questions.json` 없음**.
- 따라서 15문항(`p1`~`p15`)은 모두 `data-source="생성 변형 <topic-id>"` 카드이며 소문항은 모두 `main` 단일이다.
- stage HTML(`문제설명_1208_Populations_and_Communities.html`) 및 stage MD(`.assets\문제설명_1208_Populations_and_Communities.md`) 전 문항 대조 결과:
  - 모든 문항의 지문 문단, `ㄱ·ㄴ·ㄷ` 진술(`p8`, `p14`), 5개 보기, 표(`p6`, `p13`), 수식(`p6`, `p7`), 원문 정보 탭 내용이 원 복습문제 HTML·`source.json`과 누락·변형 없이 일치.
  - 그림 문항 3종(`p4`, `p5`, `p10`)은 stage HTML 내 인라인 SVG(`p4-source-p4-fig-distribution`, `p5-source-p5-fig-survivorship`, `p10-source-p10-fig-barnacle`)와 stage `.assets\figures_문제설명_1208_Populations_and_Communities\*.svg` 및 stage MD 이미지 링크가 일치하며, Chromium 렌더 시각 확인에서 축·눈금·도형·라벨 잘림·겹침 없음 확인.
  - 독자용 stage HTML(문제 패널 제외)·stage MD 내 교재/강의노트 장·쪽·그림 번호 출처 누출 0건 확인.

## 2. 대조한 원자료

1. `복습노트\1208\복습문제_1208_Populations_and_Communities.html`
2. `복습노트\1208\.pack\variants.md` (`p1`~`p15` 전체 행), `.pack\question-audit.md`, `.pack\key-check.md`
3. `복습노트\1208\정리노트_1208_Populations_and_Communities.html` (12개 토픽 절 전부: `#s0-levels`, `#s0-size-density`, `#s0-distribution`, `#s1-survivorship`, `#s1-life-history`, `#s2-growth-models`, `#s2-regulation`, `#s3-predation-defense`, `#s3-competition-niche`, `#s3-symbiosis`, `#s4-diversity-trophic`, `#s4-keystone-conservation`)
4. 이전 팩 정리노트 앵커 실재 확인:
   - `복습노트\1029\정리노트_1029_Microevolution_and_Speciation.html#s2-species` ("종 개념과 아종")
   - `복습노트\1029\정리노트_1029_Microevolution_and_Speciation.html#s0-factors` ("조건이 깨지면 소진화: 돌연변이와 유전자 확산")
   - `복습노트\0915\정리노트_0915_Cellular_Respiration_and_Photosynthesis.html#s2-reverse` ("광합성은 세포호흡을 거꾸로 돌린 것")
5. `교과서\생명과학_기초와_응용_2판\17장_개체군과_군집.pdf` 스캔본 페이지 직접 렌더·시각 대조:
   - PDF 3쪽 (교재 p.382): 17.1 생태학 수준, 17.2 개체군 크기·밀도
   - PDF 4쪽 (교재 p.383): 그림 17.2(표식-놓아주기-재포획법 표식 수단·가정 ①~④), 그림 17.3(집중·무작위·균일 분포 패턴)
   - PDF 5쪽 (교재 p.384): 그림 17.4(I·II·III형 생존곡선 및 수명 백분율·로그 눈금)
   - PDF 6–7쪽 (교재 pp.385–386): 표 17.1(r-선택·K-선택 특성), 그림 17.5(퀴노아·코코넛야자수)
   - PDF 18–20쪽 (교재 pp.397–399): 그림 17.15(가우스 짚신벌레), 그림 17.16(기본·실제 지위), 그림 17.17(코넬 두 따개비 제거 실험), p.399 비대칭 경쟁 본문 및 그림 17.18(황로·아프리카들소)
   - PDF 22–23쪽 (교재 pp.401–402): 그림 17.21(삼림 A·B·C 종다양성), 청소동물(부니동물)·분해자·잡식성 동물 본문
   - PDF 24–25쪽 (교재 pp.403–404): 그림 17.23(페인 불가사리 제거 실험 18종→2~3종), 그림 17.24(중간교란가설), p.404 틸만 초지 회복 실험 본문
6. `강의노트\17장 개체군과 군집.pdf` (pp.1–5, 특히 p.2 `밀도-비의존적(density-dependent)` 영문 오타 및 로지스트 모형의 밀도-의존적 분류 확인)

## 3. 문항별 대조 결과 (`p1`~`p15`)

| id | data-source | 대조 원자료(쪽·그림·절) | 조건·보기·그림·소문항 판정 |
|---|---|---|---|
| p1 | 생성 변형 s0-levels | `variants.md` p1, 정리노트 `1208#s0-levels`·`1029#s2-species`·`1029#s0-factors`, 교재 p.382(PDF 3) | **pass** — 습지 (가)~(다) 설정·5개 보기·원문 탭·stage 보존 일치 |
| p2 | 생성 변형 s0-size-density | `variants.md` p2, 정리노트 `1208#s0-size-density`, 교재 p.382–383(PDF 3–4, 그림 17.2 표식 수단·가정 ④) | **pass** — (4) 교재 원문("새의 경우 다리에 반지·포유동물 귀나 목 표식", "포획되는 정도가 비슷하다") 시각 일치, 5개 보기·stage 보존 일치 |
| p3 | 생성 변형 s0-size-density | `variants.md` p3, 정리노트 `1208#s0-size-density`, 교재 p.383(PDF 4, 그림 17.2 가정 ①) | **pass** — 80/100/20 조건·추가 사망 조건·5개 보기·stage 보존 일치 |
| p4 | 생성 변형 s0-distribution | `variants.md` p4, 정리노트 `1208#s0-distribution`, 교재 p.383(PDF 4, 그림 17.3), stage SVG `p4-source-p4-fig-distribution.svg` | **pass** — SVG 렌더 (가)집중·(나)균일·(다)무작위 도식이 그림 17.3 및 보기·정답 (3)과 정확 일치, stage HTML·MD 그림 보존 일치 |
| p5 | 생성 변형 s1-survivorship | `variants.md` p5, 정리노트 `1208#s1-survivorship`, 교재 p.384(PDF 5, 그림 17.4), stage SVG `p5-source-p5-fig-survivorship.svg` | **pass** — SVG 렌더 세로축 로그 눈금(1,000·100·10·1)·가로축 수명(0·50·100)·곡선 A(1형)/B(2형)/C(3형)이 그림 17.4 및 정리노트와 일치, stage HTML·MD 그림 보존 일치 |
| p6 | 생성 변형 s1-life-history | `variants.md` p6, 정리노트 `1208#s1-life-history`, 교재 pp.385–386(PDF 6–7, 표 17.1·그림 17.5) | **pass** — (가)(나)(다) 비교 표 5행×4열·수식 `$r_{\max}$`·5개 보기·stage 보존 일치 |
| p7 | 생성 변형 s2-growth-models | `variants.md` p7, 정리노트 `1208#s2-growth-models`, 강의노트 p.2 | **pass** — $K=1,000, r_{\max}=0.2/\text{월}, N=500/1,250$ 조건·수식·단위·5개 보기·stage 보존 일치 |
| p8 | 생성 변형 s2-regulation | `variants.md` p8, 정리노트 `1208#s2-regulation`, 강의노트 p.2(영문 오타·로지스트 모형=밀도-의존적) | **pass** — 합답형 ㄱ·ㄴ·ㄷ 3개 진술 및 조합 보기 5개·stage 보존 일치 |
| p9 | 생성 변형 s3-predation-defense | `variants.md` p9, 정리노트 `1208#s3-predation-defense`, 강의노트 p.3 | **pass** — 박새·애벌레·떡갈나무 사례·부호(+ -, - -)·최적 섭식 이론·5개 보기·stage 보존 일치 |
| p10 | 생성 변형 s3-competition-niche | `variants.md` p10, 정리노트 `1208#s3-competition-niche`, 교재 pp.398–399(PDF 19–20, 그림 17.17), stage SVG `p10-source-p10-fig-barnacle.svg` | **pass** — SVG 렌더 (가)공존·(나)Y 제거 후 X 위·아래 확장·(다)X 제거 후 Y 아래쪽 잔류가 그림 17.17과 정확 일치, stage HTML·MD 그림 보존 일치 |
| p11 | 생성 변형 s3-predation-defense | `variants.md` p11, 정리노트 `1208#s3-predation-defense`, 강의노트 p.3 | **pass** — 용어 변형(은폐색 병기 없음)·5개 보기·stage 보존 일치 |
| p12 | 생성 변형 s3-symbiosis | `variants.md` p12, 정리노트 `1208#s3-symbiosis`, 교재 p.399(PDF 20, 그림 17.18), 강의노트 p.4 | **pass** — (가)(나)(다) 3개 사례·5개 보기·stage 보존 일치 |
| p13 | 생성 변형 s4-diversity-trophic | `variants.md` p13, 정리노트 `1208#s4-diversity-trophic`, 교재 p.401(PDF 22, 그림 17.21) | **pass** — 군집 I·II·III 개체 수 표(5행×4열)·용어 변형(종 부유도·상대 수도·종 다양도)·5개 보기·stage 보존 일치 |
| p14 | 생성 변형 s4-diversity-trophic | `variants.md` p14, 정리노트 `1208#s4-diversity-trophic`·`0915#s2-reverse`, 교재 pp.401–402(PDF 22–23) | **pass** — 합답형 ㄱ·ㄴ·ㄷ 3개 진술(청소동물 용어)·조합 보기 5개·stage 보존 일치 |
| p15 | 생성 변형 s4-keystone-conservation | `variants.md` p15, 정리노트 `1208#s4-keystone-conservation`, 교재 pp.403–404(PDF 24–25, 그림 17.23·17.24·틸만 초지 실험), 강의노트 p.5 | **pass** — (4) 교재 p.404 틸만 초지 실험 원문 시각 일치, 페인 실험(18종→2종)·5개 보기·stage 보존 일치 |
