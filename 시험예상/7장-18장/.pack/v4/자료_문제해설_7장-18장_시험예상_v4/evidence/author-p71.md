# 시험예상 7장-18장 v3 문제해설 저작 근거 (p71–p75 · 단답형)

- 대상: `exam` 프로파일 · `7장-18장` · `시험예상_v4` · 문항 `p71`–`p75` (단답형 5문항, 15·17·18장)
- 작성 조각: `explanations/p71.html` ~ `explanations/p75.html`
- 입력: `source.json`(p71–p75), `/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/.exam-draft-967135ae29a143658072263a6a7f00d4/7장-18장/.pack/v4/pack.json` problems(id 동일)
- 판정: **충돌 0건 · 문항 결함 0건 · 인쇄 정답 오류 0건**. 다섯 문항 모두 독립 재풀이 답이 카드 canonical과 같음.

## 1. 확인한 참조 자료

| 구분 | 절대 경로 | SHA-256 | 확인 범위 |
|---|---|---|---|
| 강의노트 15장 | /Users/hyunjun_macbook_pro/Documents/Univ/생명과학/강의노트/15장 동물 영양, 배설, 내분비.pdf | 0d433a8a3cfa5ba849cf566ff139d08c9d05222a75bd26b66b059250b87e02df | PDF 7쪽: 전엽 호르몬 목록 TSH, ACTH, FSH, LH, PRL, GH, MSH… (이름만, 기능 서술 없음) |
| 강의노트 17장 | /Users/hyunjun_macbook_pro/Documents/Univ/생명과학/강의노트/17장 개체군과 군집.pdf | e4e8375f14667313fec44371b4a7ea5d4e5f5259a61962a6796e198c91a851eb | PDF 2쪽 `dN/dt = rmaxN(K-N)/K`, `K: 수용능력`; PDF 3~4쪽 편리공생 0 + (황로와 아프리카들소, 그림 17.18), 상리공생 + +, 기생 − + |
| 강의노트 18장 | /Users/hyunjun_macbook_pro/Documents/Univ/생명과학/강의노트/18장 생태계와 기후변화.pdf | 95995772a7c8cd422e6ea647204e0b27713a6cf17b240d16b728035b90f34e32 | PDF 1쪽 `순(net) 1차 생산성: 총 1차 생산성 – 식물 호흡`; PDF 2쪽 18.3 `기후(climate): 장기간에 걸친 평균적인 기상 조건` |
| STT 1203 | /Users/hyunjun_macbook_pro/Documents/Univ/생명과학/STT/1203 생명.md | 16088cfa924b8d696123511f0ee8611c286e682092e93d9dc23c3c9f66c3fa4a | L223(범위: 뇌하수체 전엽까지), L233–239(여포·황체 설명, LH=배란 조절, FSH=난자 성장·발달, 남성에서 정자 생산, 남녀 모두 분비) |
| STT 1208 | /Users/hyunjun_macbook_pro/Documents/Univ/생명과학/STT/1208 생명.md | cbd6f317d7d354890d5d594a0b9f457a6756993d49da45ff56aa53a111a9ec99 | L203–219(r = r_max(K−N)/K, 경계 N=0·N=K, dN/dt = rN 대입), L307–321(공생 세 유형, 황로·들소 편리공생, 포식자 경보 시 상리공생) |
| STT 1210 | /Users/hyunjun_macbook_pro/Documents/Univ/생명과학/STT/1210 생명.md | c2c63b7597f412377d5339b2f18c60bf704285ee11f1773231a77f886e4eca27 | L21–25(총=순+호흡, 생산성=속도), L57–59(20,810 − 13,197 = 7,613 계산 구조), L145(날씨=순간 상태, 기후=장기간 평균 기상 조건) |
| 웹과제 17장 | /Users/hyunjun_macbook_pro/Documents/Univ/생명과학/웹과제/17장/questions.json | 542c6cea3e0056e7424e036396cae59b82f7c36ad9b90be22036336333a3fbc8 | q03(K=600, N=600에서 r=0) — p72 가족 원문 |
| 웹과제 18장 | /Users/hyunjun_macbook_pro/Documents/Univ/생명과학/웹과제/18장/questions.json | a02eea97b68fd1abea674436e3b13d8afb41529e4a406ce4db2ef9ab37f261a5 | q04(800·3,200·1,000·4,600, 1.5배, ‘총1차 생산량’ 표기) — p74 가족 원문 |
| 정리노트 1203 | /Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1203/정리노트_1203_Animal_Excretion_and_Endocrine_System.html | b69e7302fe2e08f996a39629bbdd380b04e878d1dab2ff30a440e5e73b04a0ee | `#s3-pituitary` 존재·내용 확인(FSH 여포 발달·정자 생산, LH 배란·황체, 남녀 모두 분비) |
| 정리노트 1208 | /Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1208/정리노트_1208_Populations_and_Communities.html | f6063fc9027572a644eba2f3eba92dded82f82252bbd52a6e3acd5fd6962d64a | `#s2-growth-models`(r = r_max(K−N)/K, dN/dt = rN), `#s3-symbiosis`(+0/++/+−, 황로·들소 조건별 판정) 확인 |
| 정리노트 1210 | /Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html | 627bd41c7e029dede73b9a91294959aaeff8ec1b66ae246b0b8283ed0aca9e35 | `#s0-productivity`(NPP = GPP − 호흡), `#s3-climate-seasons`(날씨/기후 정의) 확인 |

교과서는 별도로 렌더하지 않음. pack.json review.key가 기록한 교과서 근거(15장 표 15.2 FSH/LH, 17장 표 17.2·17.3, 18장 교재 430쪽 기후 정의)는 강의노트·STT·정리노트와 내용이 같아 판정에 추가 정보가 없음.

## 2. 문항별 근거·판정

| 문항 | 출처 | canonical / accepted / case | 독립 재풀이 | 정리노트 링크 | 메모 |
|---|---|---|---|---|---|
| p71 | new · new-v3-C15-short-02 | 여포자극호르몬 / 여포자극호르몬, 여포 자극 호르몬, 여포자극 호르몬, 여포자극호르몬(FSH), FSH, 난포자극호르몬, 난포 자극 호르몬, follicle-stimulating hormone, follicle stimulating hormone / false | 표적 난소·정소 → FSH·LH, 기능 난자 성장·발달+정자 생산 → FSH. 일치 | 1203 `#s3-pituitary` | STT 1203 L235–237이 기능 근거. 강의노트에는 이름만. ‘난포’는 수업 자료에 없는 동의 번역어로 허용답에 포함됨(해설에 같은 구조의 다른 번역어로 설명). |
| p72 | web/variant · bio-ch17-20261214:q03 | 0.3 / 0.3, 0.30, .3, 3/10, 0.3/개체 / false | (800−200)/800 = 0.75, 0.4×0.75 = 0.3. 일치 | 1208 `#s2-growth-models` | start 구역에 첫 줄 사용. 오답 60(dN/dt)·0.4·0.75·0.1 판정. 브리프 지시대로 p45와 같은 식이지만 p45의 답은 언급하지 않음. 참고: 허용답 ‘0.3/개체’의 단위 표기는 r의 차원(시간당)과 엄밀히 맞지 않지만 채점 허용 범위 문제일 뿐 정답 판정과 무관 — 해설에서는 목록 그대로 나열. |
| p73 | new · new-v3-C17-short-02 | 상리공생 / 상리공생, 상리 공생, 상리공생 관계, 상리 공생 관계, 상리공생(mutualism), mutualism / false | 새 +, 초식동물 +(경보) → + + 상리공생. 일치 | 1208 `#s3-symbiosis` | 브리프 전달 사항 반영: 강의노트는 황로·들소를 편리공생 예로 싣고, 수업(STT L319–321)은 포식자 경보까지 보면 상리공생이라 함. 발문이 초식동물 이익을 명시하므로 상리공생 — verify와 pitfall에 대비 기술. |
| p74 | web/variant · bio-ch18-20261214:q04 | 2000 / 2000, 2,000, 2000kcal, 2000 kcal, 2,000kcal, 2,000 kcal, 2000킬로칼로리, 2000 킬로칼로리 / false | 3,600−1,200 = 2,400; ×1.25 = 3,000; 5,000−3,000 = 2,000. 역검산 3,000/2,400 = 1.25. 일치 | 1210 `#s0-productivity` | 브리프 전달 사항 반영: 수업 정의는 ‘생산성’(속도), 발문·웹과제는 ‘생산량’ 표기 → recall에 생산력·생산성·생산량을 같은 뜻으로 읽는다고 한 줄 명시. 오답 3000·1500·500 판정. |
| p75 | new · new-v3-C18-short-02 | 기후 / 기후, climate, 기후(climate) / false | 장기간 평균 기상 조건 = 기후. 일치 | 1210 `#s3-climate-seasons` | 강의노트 PDF 2쪽, STT L145, 정리노트 정의 문구 일치. 오답 날씨·기상·계절 판정. |

## 3. 단답형 공통 처리

- 각 문항 solve 끝 문단과 sum 결론에 canonical·accepted 전체·대소문자 규칙(구분 없음)을 명시.
- verify에 대소문자 예시와 “목록에 없는 표현은 자동 정답 처리되지 않고 자기채점 대기”를 명시하고, 자기채점 시 판단 기준을 한 줄로 제시.
- 화면 본문에 자료 위치(쪽·행) 출처 없음. 링크 상대경로는 v2 발행본과 같은 `../../복습노트/<날짜>/정리노트_*.html#앵커` 형식.
