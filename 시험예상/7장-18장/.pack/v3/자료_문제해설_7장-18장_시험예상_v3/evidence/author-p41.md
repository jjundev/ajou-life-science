# 시험예상 7장-18장 v3 문제해설 저작 근거 (p41–p50 · 17장·18장 단답형)

- 대상: `exam` 프로파일 · `7장-18장` · `시험예상_v3` · 문항 `p41`–`p50` (17장 5문항 + 18장 5문항, 전부 단답형)
- 작성 조각: `explanations/p41.html` ~ `explanations/p50.html` (계산 문항 `p41`, `p42`, `p46`은 `start` 포함)
- 충돌·결함 판정: **충돌 0건 · 문항 결함 0건 · 인쇄 정답 오류 0건** (`p41`–`p50` 전부 원자료 및 독립 재풀이와 일치하며 정답 유일)

## 1. 확인한 참조 자료 (절대 경로 및 SHA-256)

| 구분 | 절대 경로 | SHA-256 | 확인 범위 |
|---|---|---|---|
| 추출 원본 | `/Users/hyunjun_macbook_pro/.gemini/antigravity/brain/5aa67d63-7073-4450-81cb-d66983253063/scratch/explain-run-7-18-v3/exam-7장-18장-시험예상_v3/source.json` | `6d0fe1582aa73afd1b4a9b873b467629acb0aa41bdad2a2e5cfaa32b7a087351` | `p41`–`p50` 지문·`short_answer`(`canonical`/`accepted`/`case_sensitive`)·참고풀이 |
| v3 후보 메타데이터 | `/Users/hyunjun_macbook_pro/.gemini/antigravity/brain/5aa67d63-7073-4450-81cb-d66983253063/scratch/exam-run-7-18-short50/candidates.json` | (실행 산출물) | `v3-C17-short-01`~`05`, `v3-C18-short-01`~`05` 출처·변형 근거·`rejected_answers` |
| 정리노트 1208 | `/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1208/정리노트_1208_Populations_and_Communities.html` | `f6063fc9027572a644eba2f3eba92dded82f82252bbd52a6e3acd5fd6962d64a` | `#s0-size-density`, `#s2-growth-models`, `#s3-predation-defense`, `#s3-competition-niche`, `#s4-keystone-conservation` 본문·ID 직접 확인 |
| 정리노트 1210 | `/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html` | `627bd41c7e029dede73b9a91294959aaeff8ec1b66ae246b0b8283ed0aca9e35` | `#s0-productivity`, `#s1-pyramids`, `#s2-trophic-cascade`, `#s3-climate-seasons` 본문·ID 직접 확인 |
| 강의노트 17장 | `/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/강의노트/17장 개체군과 군집.pdf` | `e4e8375f14667313fec44371b4a7ea5d4e5f5259a61962a6796e198c91a851eb` | PDF p1(표식-놓아주기-재포획법), p2(로지스트 모형), p3(베이츠/뮐러 의태·경쟁배타원리), p4(핵심종) |
| 강의노트 18장 | `/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/강의노트/18장 생태계와 기후변화.pdf` | `95995772a7c8cd422e6ea647204e0b27713a6cf17b240d16b728035b90f34e32` | PDF p1(총/순 1차 생산성·현존 생물량·제한 영양소·역전된 생물량 피라미드), p2(영양단계 연쇄조절·기후) |
| STT 1208 | `/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/STT/1208 생명.md` | `cbd6f317d7d354890d5d594a0b9f457a6756993d49da45ff56aa53a111a9ec99` | L35–67(표식-재포획), L195–219(로지스트 모형), L263(베이츠/뮬러 의태), L275–277(경쟁배타원리·짚신벌레), L409–411(핵심종·아치 쐐기돌·불가사리) |
| STT 1210 | `/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/STT/1210 생명.md` | `c2c63b7597f412377d5339b2f18c60bf704285ee11f1773231a77f886e4eca27` | L23·L29(순 1차 생산성·현존 생물량 은행 잔고 비유), L35–37(제한 영양소), L119–121(호수 4단계 영양단계 연쇄조절), L147·L155–157(자전축 23.5°·계절성) |
| 웹과제 17장 | `/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/웹과제/17장/questions.json` | `542c6cea3e0056e7424e036396cae59b82f7c36ad9b90be22036336333a3fbc8` | `bio-ch17-20261214:q02`(표식-재포획), `bio-ch17-20261214:q08`(로지스트 성장속도) 원문 분석 대조 |
| 웹과제 18장 | `/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/웹과제/18장/questions.json` | `a02eea97b68fd1abea674436e3b13d8afb41529e4a406ce4db2ef9ab37f261a5` | `bio-ch18-20261214:q04`(두 해의 순 1차 생산량 비교) 원문 분석 대조 |

> **참고 (앵커 점검):** `note_anchors.json`에는 `정리노트_1208`의 `#s2-growth-models`와 `#s3-predation-defense`가 목록에서 누락돼 있으나, 실제 HTML(`복습노트/1208/정리노트_1208_Populations_and_Communities.html`)을 직접 파싱해 `<article class="topic" id="s2-growth-models">`와 `<article class="topic" id="s3-predation-defense">`가 정확히 존재함을 확인했다.

## 2. 문항별 단답 채점 모델·오답 변별·원천 근거 대조표

| 문항 | 출제 방식 / 원천 | 대표 정답 · 허용 답안 · 대소문자 규칙 | 변별한 대표 오답 (`rejected_answers` + 함정) | 연결한 검증 앵커 (실제 절 확인) | 실제 원천 위치 및 감사 메모 |
|---|---|---|---|---|---|
| `p41` | `web/variant` · `v3-C17-short-01` (`bio-ch17-20261214:q02` 변형) | 대표: `200` / 허용: `200`, `200마리`, `200 마리` / 대소문자 구분 없음 | `110`(단순 합·차 $50+80-20$), `250`($C=80$에 $R=20$을 중복 합산) + pitfall: 분모 $R$과 $C$ 혼동·표식 개체 사망 시 과대 추정 | `1208/정리노트_1208_Populations_and_Communities.html#s0-size-density` | 강의노트 17장 p1(표식-놓아주기-재포획법 그림 17.2), STT 1208 L35–67·L75, 웹과제 17장 q02(40·60·15→160)의 수치 변형(50·80·20→200). 역산 검산 $50/200 = 0.25$, $80 \times 0.25 = 20$ 일치. |
| `p42` | `web/variant` · `v3-C17-short-02` (`bio-ch17-20261214:q08` 변형) | 대표: `48` / 허용: `48`, `48마리`, `48.0` / 대소문자 구분 없음 | `0.08`(개체당 성장률 $r$만 계산), `120`(지수 성장식 $r_{\max}N$ 적용) + pitfall: $\frac{N}{K}=0.6$ 대입 오류($72$) | `1208/정리노트_1208_Populations_and_Communities.html#s2-growth-models` | 강의노트 17장 p2(로지스트 모형 $dN/dt = r_{\max}N(K-N)/K$, 그림 17.8), STT 1208 L195–219, 웹과제 17장 q08(K=500, r_max=0.1, N=400→8)의 수치 변형(1000, 0.2, 600→48). $r=0.08 \implies 0.08 \times 600 = 48$ 및 최댓값 $50$($N=500$) 대비 경계·역산 일치. |
| `p43` | `new/generated` · `v3-C17-short-03` | 대표: `핵심종` / 허용: `핵심종`, `핵심 종`, `쐐기돌종`, `키스톤종`, `keystone species` / 대소문자 구분 없음 | `우점종`(개체 수·생물량 최다 종), `침입종`(외래 교란종) | `1208/정리노트_1208_Populations_and_Communities.html#s4-keystone-conservation` | 강의노트 17장 p4(17.8 핵심종 정의), STT 1208 L409–411(아치 쐐기돌·Paine 1966 불가사리 실험·1208 정리노트 옐로스톤 늑대 사례) 일치. |
| `p44` | `new/generated` · `v3-C17-short-04` | 대표: `뮐러 의태` / 허용: `뮐러 의태`, `뮐러의태`, `뮬러 의태`, `뮬러의태`, `Müllerian mimicry`, `Mullerian mimicry` / 대소문자 구분 없음 | `베이츠 의태`(무해종→유해종 모방), `은폐색`(배경 위장) + pitfall: `경고색`(색채 자체) | `1208/정리노트_1208_Populations_and_Communities.html#s3-predation-defense` | 강의노트 17장 p3(의태 그림 17.13: 베이츠 의태 vs 뮐러 의태), STT 1208 L263(강의 표기 '뮬러'/교재 표기 '뮐러' 모두 허용) 일치. |
| `p45` | `new/generated` · `v3-C17-short-05` | 대표: `경쟁배타원리` / 허용: `경쟁배타원리`, `경쟁 배타 원리`, `경쟁배타 원리`, `경쟁 배타의 원리`, `경쟁배타의 원리`, `competitive exclusion principle` / 대소문자 구분 없음 | `중간 교란 가설`(중간 교란 시 종 풍부도 최대), `최적 섭식 이론`(섭식 비용-이득) + pitfall: 기본 지위 vs 실제 지위 조건 | `1208/정리노트_1208_Populations_and_Communities.html#s3-competition-niche` | 강의노트 17장 p3(경쟁배타원리 그림 17.15, 생태적 지위 그림 17.16–17.17), STT 1208 L275–277(가우스의 짚신벌레 혼합 배양 실험) 일치. |
| `p46` | `web/variant` · `v3-C18-short-01` (`bio-ch18-20261214:q04` 변형) | 대표: `1.5` / 허용: `1.5`, `1.5배`, `1.5 배`, `3/2` / 대소문자 구분 없음 | `0.5`(증가율 50%만 산출), `1.375`(호흡량 차감 없이 총생산량끼리 나눗셈) + pitfall: 기준 연도 역전($\frac{2500}{3750}$) | `1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s0-productivity` | 강의노트 18장 p1(순 1차 생산성 = 총 1차 생산성 − 식물 호흡), STT 1210 L23, 웹과제 18장 q04(2019/2020→1.5배)의 수치·연도 변형(2021년 2,500 vs 2022년 3,750→1.5배). 역산 $2500 \times 1.5 + 1750 = 5500$ 일치. |
| `p47` | `new/generated` · `v3-C18-short-02` | 대표: `현존 생물량` / 허용: `현존 생물량`, `현존생물량`, `현존량`, `현존 생체량`, `standing crop`, `standing biomass` / 대소문자 구분 없음 | `총 1차 생산성`(단위 시간당 광합성 총속도), `2차 생산성`(소비자 생물량 증가 속도) + pitfall: `건중량`·`생물량` 단독 표기 | `1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s0-productivity`, `#s1-pyramids` | 강의노트 18장 p1(현존 생물량 standing crop biomass: 주어진 시간에 존재하는 식물의 건중량, 역전된 생물량 피라미드 회전율), STT 1210 L29(매달 저금 vs 은행 잔고 비유), 교재 p.415–418·p.420–421(정리노트 태그 대조) 일치. |
| `p48` | `new/generated` · `v3-C18-short-03` | 대표: `제한 영양소` / 허용: `제한 영양소`, `제한영양소`, `제한 인자`, `제한인자`, `limiting nutrient` / 대소문자 구분 없음 | `필수 영양소`(동물 영양·체내 합성 불가), `부영양화`(영양염류 과다 유입 조류 번성 현상) | `1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s0-productivity` | 강의노트 18장 p1(1차 생산성 결정 요인: 빛·물·영양소·온도), STT 1210 L35–37(환경 결핍 영양소 = 제한 영양소), 정리노트 1210 `#s0-productivity`(호수 인(P)·해양 질소(N)·철(Fe)) 일치. |
| `p49` | `new/generated` · `v3-C18-short-04` | 대표: `영양단계 연쇄조절` / 허용: `영양단계 연쇄조절`, `영양단계 연쇄 조절`, `영양단계연쇄조절`, `영양단계 연쇄`, `영양단계연쇄`, `영양단계 연쇄효과`, `연쇄조절`, `연쇄 조절`, `영양 연쇄`, `영양연쇄`, `trophic cascade` / 대소문자 구분 없음 | `생물농축`(DDT 등 독성 물질 상위 농축), `부영양화`(영양 과잉 조류 번성) + pitfall: 직접 제거와 연쇄조절 구별 | `1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s2-trophic-cascade` | 강의노트 18장 p2(영양단계 연쇄조절 정의·그림 18.10 4단계 사슬), STT 1210 L119–121(큰 물고기→작은 물고기→동물성 플랑크톤→식물성 플랑크톤 연쇄 방향) 일치. |
| `p50` | `new/generated` · `v3-C18-short-05` | 대표: `23.5°` / 허용: `23.5°`, `23.5도`, `23.5 도`, `23.5` / 대소문자 구분 없음 | `10%`(평균 생태 효율), `45°`(오기 각도) + pitfall: `90°`(수직축 기준) 및 `66.5°`(공전면과의 각도) 혼동 | `1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s3-climate-seasons` | 강의노트 18장 p2(18.3 기후), STT 1210 L147(공전면 수직 90°에서 23.5° 기울어짐)·L155–157(하지·동지·춘분·추분), 정리노트 1210 `#s3-climate-seasons` 일치. |

## 3. 해설 표기·형식 자체 점검 요약

- 전 문항 필수 직계 구역 순서(`understand` → `recall` → [`start`: `p41, p42, p46`] → `solve` → `verify` → `pitfall` → `sum[hidden]`) 준수.
- `solve`와 `verify` 모두 `<div data-subpart="main">` 단일 소문항 표지 사용.
- 독자용 HTML 조각(`explanations/p41.html`–`p50.html`) 내 자료 위치 출처(`(교재 ... p.N)`, `(강의노트 ... pN)`, `STT ...` 등) 0건, 인라인 `style`/`<details>`/`<script>`/외부 URL/`hidden`(sum 제외) 0건.
- 모든 `recall` 링크는 `시험예상/7장-18장/` 기준 상대경로(`../../복습노트/<MMDD>/정리노트_<MMDD>_<Slug>.html#<anchor>`)이며 실제 파일과 `id` 앵커 존재 및 개념 정합성 확인 완료.
- 계산 문항(`p41`, `p42`, `p46`)은 역산·대안 경로·경계값으로, 개념·수치 문항(`p43`–`p45`, `p47`–`p50`)은 독립 사례·단위·대우/실험·기하 경계로 `verify` 검산을 구성.
