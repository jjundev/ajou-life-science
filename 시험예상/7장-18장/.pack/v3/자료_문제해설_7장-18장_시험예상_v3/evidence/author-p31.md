# Explanation Author 4 근거 기록 (`p31`–`p40`)

- 대상 팩: `exam-7장-18장-시험예상_v3` (`source.json` SHA-256: `df352aa19d1f65e68c288a5bb6ee4223ec60946b26679470b81e95423cfff5c3`)
- 담당 범위: `p31`–`p40` (14장 면역계 5문항, 15장 동물 영양·배설·내분비 5문항 — 전원 단답형 `short_answer`, `case_sensitive: false`)
- 확인한 공통 자료:
  - `.agents/skills/bio-problem-explain/references/authoring.md`
  - `.agents/skills/bio-review-pack/references/note-feedback.md`
  - `.exam-draft-ba82564252314d72ab80e2099ce4b352/7장-18장/.pack/v3/blueprint.md`
  - `.exam-draft-ba82564252314d72ab80e2099ce4b352/7장-18장/.pack/v3/candidates.json`
  - `scratch/note_anchors.json`
  - `scratch/digests/lecture_ch14.txt` (강의노트 `14장 면역계.pdf` p1–p8)
  - `scratch/digests/lecture_ch15.txt` (강의노트 `15장 동물 영양, 배설, 내분비.pdf` p1–p7)
  - `복습노트/1124/정리노트_1124_Respiratory_and_Circulatory_Systems_and_Immune_System.html`
  - `복습노트/1126/정리노트_1126_Immune_System.html`
  - `복습노트/1201/정리노트_1201_Animal_Nutrition.html`
  - `복습노트/1203/정리노트_1203_Animal_Excretion_and_Endocrine_System.html`

## 문항별 대조 및 근거

| ID | 출처·모드 | 표준 정답 / 허용 답안 수 | 원자료 위치 (강의노트·기출/웹과제·정리노트) | 연결한 정리노트 앵커 (실제 HTML 확인 완료) | 원자료 충돌·결함 |
|---|---|---|---|---|---|
| `p31` | `web/variant · v3-C14-short-01` (`bio-ch14-20261210:q05`) | `형질세포` / 6건 (`case_sensitive: false`) | `강의노트/14장 면역계.pdf` p3–p5(항체매개면역·B세포 활성화·형질세포/기억 B세포 분화); `웹과제/14장/questions.json` q05; `1124` `#s5-clonal`, `#s5-helper`; `1126` `#s1-linked-help` | `../../복습노트/1124/정리노트_1124_Respiratory_and_Circulatory_Systems_and_Immune_System.html#s5-clonal`, `../../복습노트/1126/정리노트_1126_Immune_System.html#s1-linked-help` | 없음 (정답·허용답·오답 경계 일치) |
| `p32` | `web/variant · v3-C14-short-02` (`bio-ch14-20261210:q09`) | `히스타민` / 2건 (`case_sensitive: false`) | `강의노트/14장 면역계.pdf` p1(비만세포 히스타민 분비·혈관 확장·충혈·부종), p7(알레르기 비만세포 히스타민·항히스타민제); `STT/1124 생명.md` L249; `웹과제/14장/questions.json` q09; `1124` `#s2-inflammation` | `../../복습노트/1124/정리노트_1124_Respiratory_and_Circulatory_Systems_and_Immune_System.html#s2-inflammation` | 없음 (정답·허용답·오답 경계 일치) |
| `p33` | `past/variant · v3-C14-short-03` (`past-14-p5:q47`) | `MHC` / 6건 (`case_sensitive: false`) | `강의노트/14장 면역계.pdf` p4(MHC 항원 제시·조직 이식 거부 반응), p6(숙주세포 MHC 항원 제시); `23, 24 소스/14강+합본.pdf` p5:q47; `1126` `#s1-mhc`(교재 p.317–319), `#s2-cytotoxic`(I형 MHC·CD8) | `../../복습노트/1126/정리노트_1126_Immune_System.html#s1-mhc`, `../../복습노트/1126/정리노트_1126_Immune_System.html#s2-cytotoxic` | 없음 (`HLA`는 사람 MHC 별칭이나 채점 허용 표기는 `MHC`/`주조직적합성복합체`임을 pitfall에 안내) |
| `p34` | `new/generated · v3-C14-short-04` | `보체계` / 6건 (`case_sensitive: false`) | `강의노트/14장 면역계.pdf` p2(보체계 30여 종 수용성 단백질·MAC·옵소닌화), p5(항원 결합 항체의 보체 활성화); `1124` `#s3-complement`(HTML L840), `#s5-effect`(HTML L1101) | `../../복습노트/1124/정리노트_1124_Respiratory_and_Circulatory_Systems_and_Immune_System.html#s3-complement`, `../../복습노트/1124/정리노트_1124_Respiratory_and_Circulatory_Systems_and_Immune_System.html#s5-effect` | 없음 (정답·허용답·오답 경계 일치) |
| `p35` | `new/generated · v3-C14-short-05` | `수동면역` / 3건 (`case_sensitive: false`) | `강의노트/14장 면역계.pdf` p5–p6(능동면역 vs 수동면역, 태반 IgG·모유 IgA·항뱀독소·약 1개월 지속); `1126` `#s2-passive`(HTML L679, 교재 p.321), `1124` `#s5-clonal` | `../../복습노트/1126/정리노트_1126_Immune_System.html#s2-passive`, `../../복습노트/1124/정리노트_1124_Respiratory_and_Circulatory_Systems_and_Immune_System.html#s5-clonal` | 없음 (정답·허용답·오답 경계 일치) |
| `p36` | `web/variant · v3-C15-short-01` (`bio-ch15-20261210:q11`) | `헨레고리 하행지` / 11건 (`case_sensitive: false`) | `강의노트/15장 동물 영양, 배설, 내분비.pdf` p5(네프론·헨레고리); `웹과제/15장/questions.json` q11; `1203` `#s1-loop`(교재 p.344–345, 그림 15.14: 300→1,200→150 mOsm/L) | `../../복습노트/1203/정리노트_1203_Animal_Excretion_and_Endocrine_System.html#s1-loop` | 없음 (정답·허용답·오답 경계 일치) |
| `p37` | `web/variant · v3-C15-short-02` (`bio-ch15-20261210:q12`) | `췌장` / 3건 (`case_sensitive: false`) | `강의노트/15장 동물 영양, 배설, 내분비.pdf` p3(췌장 중탄산염·소화효소), p4(인슐린·글루카곤 간 조절); `강의노트/14장 면역계.pdf` p7(제1형 당뇨병 췌장 베타세포); `웹과제/15장/questions.json` q12; `1201` `#s1-enzymes`, `#s2-portal` | `../../복습노트/1201/정리노트_1201_Animal_Nutrition.html#s1-enzymes`, `../../복습노트/1201/정리노트_1201_Animal_Nutrition.html#s2-portal` | 없음 (정답·허용답·오답 경계 일치) |
| `p38` | `past/variant · v3-C15-short-03` (`past-15-p1:q6`) | `가스트린` / 2건 (`case_sensitive: false`) | `강의노트/15장 동물 영양, 배설, 내분비.pdf` p2–p4; `STT/1201 생명.md` L301; `23, 24 소스/15강+합본.pdf` p1:q6; `1201` `#s3-gastrin`(HTML L806), `#s3-duodenum`(HTML L819) | `../../복습노트/1201/정리노트_1201_Animal_Nutrition.html#s3-gastrin`, `../../복습노트/1201/정리노트_1201_Animal_Nutrition.html#s3-duodenum` | 없음 (정답·허용답·오답 경계 일치) |
| `p39` | `past/variant · v3-C15-short-04` (`past-15-p3:q30`) | `ADH` / 5건 (`case_sensitive: false`) | `강의노트/15장 동물 영양, 배설, 내분비.pdf` p5, p7(뇌하수체 후엽 ADH·옥시토신); `23, 24 소스/15강+합본.pdf` p3:q30; `1203` `#s1-adh`(교재 p.346), `#s3-pituitary` | `../../복습노트/1203/정리노트_1203_Animal_Excretion_and_Endocrine_System.html#s1-adh`, `../../복습노트/1203/정리노트_1203_Animal_Excretion_and_Endocrine_System.html#s3-pituitary` | 없음 (정답·허용답·오답 경계 일치) |
| `p40` | `new/generated · v3-C15-short-05` | `음성 되먹임` / 6건 (`case_sensitive: false`) | `강의노트/15장 동물 영양, 배설, 내분비.pdf` p7(TRH→TSH→갑상샘호르몬 음성되먹임); `STT/1203 생명.md` L223; `1203` `#s3-feedback`(요오드 부족 시 갑상샘 비대 포함) | `../../복습노트/1203/정리노트_1203_Animal_Excretion_and_Endocrine_System.html#s3-feedback` | 없음 (정답·허용답·오답 경계 일치) |

## 자체 점검 (기계 검사 전 형식 확인)

- 10개 조각(`p31.html`–`p40.html`) 모두 직계 `<div class="layer ..." data-explanation="...">` 순서(`understand` → `recall` → `solve` → `verify` → `pitfall`)와 말미 직계 `<div class="sum" hidden>` 준수.
- 모든 `recall`의 제목이 `<h4>이 문제를 봤을 때 떠올릴 개념과 공식</h4>`이며, 실제 존재하는 `../../복습노트/<MMDD>/정리노트_<MMDD>_<Slug>.html#<anchor>` 링크를 1개 이상 포함.
- 모든 `solve`와 `verify`에 `<div data-subpart="main">` 포함, `short_answer`의 모든 허용 답안과 `case_sensitive: false`(영어 대소문자 무관) 명시, 대표 혼동 오답 반박 포함.
- HTML 본문 내 자료 위치 인용(`(교재 ... p.X)`, `(강의노트 ... pX)` 등), 인라인 `style`, `<details>`, `<script>`, 외부 URL, `<div class="sum" hidden>` 외 `hidden` 속성 없음.
