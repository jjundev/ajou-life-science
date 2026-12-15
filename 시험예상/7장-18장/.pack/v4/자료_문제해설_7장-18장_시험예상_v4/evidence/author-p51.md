# 저작 근거 기록 — p51–p60 (exam · 7장-18장 v3)

- 범위: p51–p55 객관식(18장), p56–p60 단답형(7·8장)
- 입력: T/source.json (문항 id로 추출), 메타: `/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/.exam-draft-967135ae29a143658072263a6a7f00d4/7장-18장/.pack/v4/pack.json` (sha256 bd44c8119631f0c0d0682dec125e7137e44897287a6a06c524dc55b02c43acce) 의 problems[p51..p60] — answer, option_explanations, solution_steps, source_refs
- 출력: explanations/p51.html … p60.html. 독자용 본문·sum에 자료 위치 출처 0건, 모든 recall에 실제 존재하는 정리노트 앵커 링크 확인(상대경로 ../../복습노트/… 를 .exam-draft…/7장-18장/ 기준으로 해석해 파일·id 존재 확인).

## 1. 확인한 참조 자료

| 자료 | 절대 경로 | SHA-256 | 확인 위치 |
|---|---|---|---|
| 정리노트 1210 | /Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html | 627bd41c7e029dede73b9a91294959aaeff8ec1b66ae246b0b8283ed0aca9e35 | #s0-productivity, #s1-efficiency, #s1-pyramids, #s2-trophic-cascade, #s3-biogeochemical |
| 정리노트 1027 | /Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1027/정리노트_1027_Evolutionary_Thought_and_Microevolution.html | eff1dd062d9be847b177dfb908222290919941b76a4f16a93c667088aa43197d | #s3-variation, #s3-frequency |
| 정리노트 1029 | /Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1029/정리노트_1029_Microevolution_and_Speciation.html | 064efa87bffaa2716dabef6f1c010ace619b75ccfb1fc87334452336a2734494 | #s0-factors, #s3-allopatric, #s3-sympatric |
| 정리노트 1103 | /Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1103/정리노트_1103_Macroevolution_and_Taxonomy.html | d7e90e41b3f87595c7917108dcde1a402cb16d1318c3beb7c95e87a15f0de7ad | #s0-dating, #s0-geologic |
| 웹과제 18장 | /Users/hyunjun_macbook_pro/Documents/Univ/생명과학/웹과제/18장/questions.json | a02eea97b68fd1abea674436e3b13d8afb41529e4a406ce4db2ef9ab37f261a5 | q02(초식·육식 보기), q03(=p51 원문, analysis E, reasoned), q08(에너지/물질), q09(=p52 원문, analysis D, reasoned). official_answer 모두 null |
| 강의노트 18장 | /Users/hyunjun_macbook_pro/Documents/Univ/생명과학/강의노트/18장 생태계와 기후변화.pdf | 95995772a7c8cd422e6ea647204e0b27713a6cf17b240d16b728035b90f34e32 | PDF 1쪽(1차 생산성·현존 생물량 정의, 2차 생산성, 생태 효율 정의·5~20%, "초식은 육식보다 훨씬 많은 사람을 먹일 수 있음"), PDF 2쪽(영양단계 연쇄조절, 생지화학적 순환 정의) |
| 강의노트 7장 | /Users/hyunjun_macbook_pro/Documents/Univ/생명과학/강의노트/7장 진화.pdf | d876e3dcdbfbc9893e2e8a3fc1f619b361a8a574cc35859b692c3a3d20d5d89d | PDF 3쪽(유전적 변이의 생성: 새 대립유전자=DNA 소규모 돌연변이 / 재배열=교차·독립 분배·무작위 수정), PDF 4쪽(대립유전자 빈도, HW 조건 "돌연변이 없음", 돌연변이·유전자 확산) |
| 강의노트 8장 | /Users/hyunjun_macbook_pro/Documents/Univ/생명과학/강의노트/8장 대진화와 종분화.pdf | 002e72a2f499d1025e4266a686556886ade1e978de69e5b10697c62cf32fcf65 | PDF 2쪽(이소적/동소적 종분화 정의, 이소적 과정 4단계, 파나마 지협 놀래기), PDF 3쪽(방사성 연대측정, C-14 반감기 5,730년, 4개 이언, 고생대 시작=캄브리아기 대폭발, 끝=페름기 대멸종) |
| 기출 7강 합본 | /Users/hyunjun_macbook_pro/Documents/Univ/생명과학/23, 24 소스/7강 합본.pdf | 7918c8dfeb4a77441cde6d38fef7e487b01879cfe89a25c5ee6a28183656f624 | PDF 7쪽 q58(새롭고 독특한 유전자의 주요 원인: ③ 돌연변이). 텍스트층만 확인, 붉은 인쇄 정답 표시는 렌더 확인 안 함 |
| 기출 8강 합본 | /Users/hyunjun_macbook_pro/Documents/Univ/생명과학/23, 24 소스/8강 합본.pdf | a4a32d84ae1ec0a013930c2f2ef863e7478140618e26752b3939e3daa3dc4e02 | PDF 4쪽 q29(파나마 지협 놀래기: ③ 지협 융기로 인한 서식지 분리). 텍스트층만 확인 |
| STT 1210 | /Users/hyunjun_macbook_pro/Documents/Univ/생명과학/STT/1210 생명.md | c2c63b7597f412377d5339b2f18c60bf704285ee11f1773231a77f886e4eca27 | L25–29(현존 생물량=잔고, 순 1차 생산성=속도), L63–77(생태 효율 1,103/7,613, 760 kcal 기준 초식 10명 vs 육식 1.5명), L119–123(호수 연쇄조절 역추론), L137–141(에너지는 흐르고 원소는 순환) |
| STT 1027 | /Users/hyunjun_macbook_pro/Documents/Univ/생명과학/STT/1027 생명.md | 8cedeffa905cae21afd09cbb454038c14516e26acbfe130c449712ec62d4a3c4 | L587–593(대립유전자는 돌연변이로 생김, 교차 등), L609–620(450·500·50 개체 수로 빈도 계산) |
| STT 1029 | /Users/hyunjun_macbook_pro/Documents/Univ/생명과학/STT/1029 생명.md | 66661ac9f68df4822a46bdf0fafd3f230b75f6a97f728c4a55787cc503b2e595 | L461–477(파나마, 빙하 녹은 강 → 이소적 종분화, 생식적 격리가 필요) |
| STT 1103 | /Users/hyunjun_macbook_pro/Documents/Univ/생명과학/STT/1103 생명.md | 43ee3b4a67b87decf8f21d798dc4a1eeb65bb722e6ae345b2262275bfb3bd23b | L33–57(C-14 반감기, 사후 교환 중단, 25%→2번, 12.5%→3번), L123–127·L147–153(캄브리아기 폭발적 등장, 식물이 먼저 육상), L175(큰 사건 목록) |

교과서(18장 PDF 5·6·9·13쪽, 8장 PDF 7·9쪽)는 pack source_refs에 있으나 이번 저작에서 별도 렌더하지 않았다. 해당 수치(실버스프링스 7,613/1,103/111 등)는 정리노트 1210 #s1-efficiency의 교재 그림 정리와 강의노트·STT로 대조했다.

## 2. 문항별 대조

| 문항 | 출처 | 카드 정답 | 독립 재풀이 | 링크 앵커 | 결함·충돌 |
|---|---|---|---|---|---|
| p51 | web/original q03 | E | E (강의노트 정의 문장 그대로) | 1210#s1-efficiency, #s0-productivity | 없음. 생산성·생산력·생산량 혼용은 같은 뜻으로 읽는다고 recall에 한 줄 명시 |
| p52 | web/original q09 | D | D (해달↓→불가사리↑→이매패류↓) | 1210#s2-trophic-cascade | 표현 결함(B 유형): 사슬에 이미 해달⇨돌고래가 있는데 "먹이를 해달로 바꾸었다". understand에 `문항 결함:` 한 줄, pitfall·sum에 읽는 방법 명시. 답은 유일 |
| p53 | web/variant (q02 보기 C 수치화) | D | D (9,000/300=30, 1,200/300=4) | 1210#s1-efficiency | 없음. 가축 효율 13.3%는 5~20% 범위 |
| p54 | web/variant (q08 사례 적용) | A | A | 1210#s3-biogeochemical | 없음 |
| p55 | new/generated | C | C (20,000>1,000 / 800<1,500) | 1210#s0-productivity | 없음 |
| p56 | past/variant (7강 q58) | 돌연변이 | 돌연변이 | 1027#s3-variation, 1029#s0-factors | 없음. 강의노트는 "염색체 구조·수의 대규모 변화"를 재배열 항목 아래 적어서 `염색체 돌연변이` 같은 답은 경계 — 본문에는 예시로 쓰지 않고 목록 밖 표기 = 자기채점으로 일반 안내 |
| p57 | new/generated | 0.6 | 0.6 (240/400), a=0.4 검산 | 1027#s3-frequency | 없음. 평형 가정 함정(√0.25→0.5) pitfall로 설명, 관찰 AA 90 vs 평형 기대 72 |
| p58 | web/variant (8장 q14) | 캄브리아기 대폭발 | 동일 | 1103#s0-geologic | 없음 |
| p59 | past/variant (8강 q29) | 이소적 종분화 | 동일 | 1029#s3-allopatric, #s3-sympatric | 없음. 허용답에 `이소적`, `이소`까지 있음(형식 요구보다 느슨) — 결함 아님, 그대로 안내 |
| p60 | new/generated | 1/32 | 1/32 (28,650/5,730=5) | 1103#s0-dating | 없음 |

## 3. 객관식 보기별 판정 기준

| 문항 | 보기 | 실제 주장 | 기준 | 판정 |
|---|---|---|---|---|
| p51 | A | 생지화학적 순환 | 두 단계 값의 비율인가 | 원소 순환 과정 → 부적합 |
| p51 | B | 생태 피라미드 | 〃 | 단계별 도표 → 부적합 |
| p51 | C | 2차 생산성 | 〃 | 소비자 한 단계 속도 → 부적합 |
| p51 | D | 순 1차 생산성 | 〃 | 생산자 한 단계 값(분모 재료) → 부적합 |
| p51 | E | 생태효율 | 〃 | 다음/이전 순생산성 비 → 정답 |
| p52 | A | 밀도 증가 | 포식 한 칸마다 증감 교대 | 불가사리↑이므로 반대 → 틀림 |
| p52 | B | 영향 없음 | 〃 | 해달·불가사리 경유 전달 → 틀림 |
| p52 | C | 돌고래가 이매패류로 전환 | 지문 조건 | 근거 없음 → 틀림 |
| p52 | D | 밀도 감소 | 〃 | −·−·− 교대 결과와 일치 → 정답 |
| p53 | A | 4, 30 | 먹는 단계 순생산량 ÷ 300 | 값 맞바꿈 → 틀림 |
| p53 | B | 30, 30 | 〃 | 가축 경유 손실 무시 → 틀림 |
| p53 | C | 30, 34 | 〃 | 9,000+1,200 합산 → 틀림 |
| p53 | D | 30, 4 | 〃 | 일치 → 정답 |
| p53 | E | 26, 4 | 〃 | (가)에서 1,200 차감 → 틀림 |
| p54 | A | X 재사용 O, 열 X | 원소 순환·에너지 일방 흐름 | 둘 다 일치 → 정답 |
| p54 | B | X 재사용 X, 열 O | 〃 | 맞바꿈 → 틀림 |
| p54 | C | 둘 다 O | 〃 | 열 부분 틀림 |
| p54 | D | 둘 다 X | 〃 | X 부분 틀림 |
| p54 | E | 생태계별로 다름 | 〃 | 원리는 생태계 무관 → 틀림 |
| p55 | A | 현존 (나)↑, 속도 (가)↑ | g/m² vs g/m²/yr | 맞바꿈 → 틀림 |
| p55 | B | 둘 다 (가)↑ | 〃 | 속도 틀림 |
| p55 | C | 현존 (가)↑, 속도 (나)↑ | 〃 | 일치 → 정답 |
| p55 | D | 둘 다 (나)↑ | 〃 | 현존 틀림 |
| p55 | E | 현존 비교 불가 | 〃 | 조사일 건중량 제공 → 틀림 |

## 4. 단답형 허용답 안내
각 solve에 canonical·accepted 전체 목록, case_sensitive=false(대소문자 구분 없음), 목록 밖 표기는 자기채점 대기로 남는다는 점을 적었다. 수치형(p57·p60)은 대소문자 영향이 없다고 명시했다.

## 5. 브리프 전달 사항 반영
- p51: 생산력·생산성·생산량 같은 뜻으로 읽음을 recall에 한 줄 명시(p51 원문 자체는 "순 생산성"만 사용).
- p52: 해달 ⇨ 돌고래 중복 표현을 understand의 `문항 결함:` 줄과 pitfall·sum에 공개.
