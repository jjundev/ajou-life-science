# 저작 근거 기록: p1~p10 (exam-7장-18장-시험예상_v4, 7~8장)

## 1. 확인한 참조 자료와 SHA-256

| 구분 | 절대 경로 | SHA-256 | 확인 범위 |
|---|---|---|---|
| 문항 입력 | /private/tmp/claude-501/s/671954782782/scratchpad/bio-problem-explain/exam-7-18-v4/exam-7장-18장-시험예상_v4/source.json | ee42f9efd0ef17c06ca08d682f3e3a2406069467aa48848ec3af4c181a192e9c | p1~p10 발문·보기·reference_answer |
| pack | /Users/hyunjun_macbook_pro/Documents/Univ/생명과학/.exam-draft-967135ae29a143658072263a6a7f00d4/7장-18장/.pack/v4/pack.json | bd44c8119631f0c0d0682dec125e7137e44897287a6a06c524dc55b02c43acce | p1~p10 answer, option_explanations, review.key/source, source_refs, transformation |
| 강의노트 7장 | /Users/hyunjun_macbook_pro/Documents/Univ/생명과학/강의노트/7장 진화.pdf | d876e3dcdbfbc9893e2e8a3fc1f619b361a8a574cc35859b692c3a3d20d5d89d | pdftotext: 다윈 이론의 차별성 1~4(PDF 2쪽), 소진화·대진화 정의와 증거 목록(역사 생물지리학·비교형태학 상동/상사, PDF 3쪽), 하디-바인베르크 조건 1~5(PDF 4쪽), 유전적 부동·병목·창시자 효과, 상대적 적응도, 자연선택 세 양상(PDF 4~5쪽) |
| 강의노트 8장 | /Users/hyunjun_macbook_pro/Documents/Univ/생명과학/강의노트/8장 대진화와 종분화.pdf | 002e72a2f499d1025e4266a686556886ade1e978de69e5b10697c62cf32fcf65 | pdftotext: 접합 전 장벽(생태적·시간적·행동적·기계적·배우자), 접합 후 장벽(생존불능·불임·붕괴)(PDF 1~2쪽), 단속평형·점진주의 정의(PDF 4쪽) |
| 기출 7강 합본 | /Users/hyunjun_macbook_pro/Documents/Univ/생명과학/23, 24 소스/7강 합본.pdf | 7918c8dfeb4a77441cde6d38fef7e487b01879cfe89a25c5ee6a28183656f624 | pdftotext로 q11·q50·q63 발문·보기 원문 대조. PDF 8쪽을 렌더해 q63 붉은 정답 ① 직접 확인. q11(①)·q50(①)의 붉은 정답은 pack review.source 기록에 의존 |
| 웹과제 7장 | /Users/hyunjun_macbook_pro/Documents/Univ/생명과학/웹과제/7장/questions.json | f8bd834e14190603a7745b0b7ceae43ba4c05e880c6d85932a77eb018bd3acd5 | q06(p1 원문), q04(p2 변형 원천) 존재 확인 |
| 웹과제 8장 | /Users/hyunjun_macbook_pro/Documents/Univ/생명과학/웹과제/8장/questions.json | a663e4c6981e39d5c43c1b1656a904aba1a63f07ce21c55ef37cdcec3b22965a | q12 원문·analysis 답 C(reasoned, official null) 확인. q01, q07 존재 확인 |
| 정리노트 1027 | /Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1027/정리노트_1027_Evolutionary_Thought_and_Microevolution.html | eff1dd062d9be847b177dfb908222290919941b76a4f16a93c667088aa43197d | #s0-geology, #s1-beagle(섬 종-가까운 대륙), #s1-natural-selection, #s1-tree(차별성 1~4가 이 article 안에 있음), #s2-synthesis, #s2-evidence, #s2-homology, #s3-hardy-weinberg 본문 확인 |
| 정리노트 1029 | /Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1029/정리노트_1029_Microevolution_and_Speciation.html | 064efa87bffaa2716dabef6f1c010ace619b75ccfb1fc87334452336a2734494 | #s0-hw-practice, #s0-factors, #s0-drift, #s1-fitness, #s2-prezygotic, #s2-postzygotic 본문 확인 |
| 정리노트 1103 | /Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1103/정리노트_1103_Macroevolution_and_Taxonomy.html | d7e90e41b3f87595c7917108dcde1a402cb16d1318c3beb7c95e87a15f0de7ad | #s2-tempo 본문 확인 |

교과서 스캔본은 이번에 직접 렌더하지 않았다. 교과서 근거(7장 PDF 7·14·15쪽, 8장 PDF 5·6·14쪽)는 pack review.key 기록과 정리노트 본문 대조로 갈음했다. STT도 직접 열지 않고 pack review.key의 인용(1027 L289-297, L469-473, L527-549 / 1029 L145-163, L361-369, L421-457 / 1103 L205-213, L407-411)을 근거로 삼았다.

## 2. 문항별 대조·재풀이·앵커

| ID | 출처 | 카드 답 | 원문 답 / 재풀이 | 상태 | 링크 앵커 | 핵심 근거 |
|---|---|---|---|---|---|---|
| p1 | web/original bio-ch7-20261112:q06 | D | 은행 analysis D, 공식 답 미확인 / 재풀이 D | pass | 1027#s3-hardy-weinberg, 1029#s0-factors | 강의노트 7장 PDF 4쪽 조건 1~5. A–1, B–2, E–3, C–4, D는 조건 5 반전. E의 이중 공백은 원문 표기 그대로 |
| p2 | web/variant (q04 변형) | B | 재풀이 B: q=0.6, p=0.4, BB 0.16, Bb 0.48, 줄무늬 0.64, 0.48/0.64=0.75 | pass | 1027#s3-hardy-weinberg, 1029#s0-hw-practice | 강의노트 7장 PDF 4쪽. 보기 오답값 48%=2pq, 24%=pq, 64%=1−q², 40%=p 확인 |
| p3 | past/original 기출 7강 11 | A | 인쇄 붉은 ①(pack 기록) / 재풀이 A | pass | 1027#s2-homology | 강의노트 7장 PDF 3쪽 비교형태학 상동 vs 상사, 정리노트 상동 정의(공통조상, 상완골-요·척골-수근골-손가락). 기출 원문 pdftotext 대조 일치 |
| p4 | past/original 기출 7강 63 | A | 인쇄 붉은 ① 직접 확인(PDF 8쪽 렌더) / 재풀이 A | pass | 1027#s1-tree, 1027#s1-natural-selection | 강의노트 7장 PDF 2쪽 차별성 1~4: B–1, E–2, D–3, C–4. A는 원문 어색한 문장 그대로이며 understand에 뜻을 풀어 밝힘(브리프 전달 사항 반영) |
| p5 | past/original 기출 7강 50 | A | 인쇄 붉은 ①(pack 기록) / 재풀이 A | pass | 1027#s2-synthesis | 강의노트 7장 PDF 3쪽 소진화·대진화 정의. D의 ‘조류’=藻類 해설에 명시 |
| p6 | new/generated new-v3-C7-mcq-06 | C | 재풀이 C(ㄱ○ ㄴ○ ㄷ×) | pass | 1027#s1-beagle, 1027#s2-evidence, 1029#s0-drift | 강의노트 7장 PDF 3쪽 역사 생물지리학, PDF 4~5쪽 병목(시간적 급감)·창시자 효과(공간적 소수의 새 개체군), 부동은 변이 감소 |
| p7 | new/generated new-v3-C7-mcq-07 | E | 재풀이 E((가) 안정화, (나) 방향성, (다) 분단성) | pass | 1029#s1-fitness | 강의노트 7장 PDF 5쪽 세 양상, 정리노트 위젯 설명(꼬리 길이) |
| p8 | web/original bio-ch8-20261112:q12 | C | 은행 analysis C(reasoned), 공식 답 미확인 / 재풀이 C | pass | 1029#s2-prezygotic | 강의노트 8장 PDF 1~2쪽 접합 전 장벽 5종(지리적 격리는 목록에 없음, 생태적 격리가 있음) |
| p9 | web/original bio-ch8-20261112:q01 | A | 은행 analysis A, 공식 답 미확인 / 재풀이 A | pass | 1103#s2-tempo, 1027#s0-geology | 강의노트 8장 PDF 4쪽 점진주의·단속평형 정의. 동일과정설·격변설은 7장 지질학 이론 |
| p10 | web/variant (q07 변형) | D | 재풀이 D(ㄱ○ ㄴ× ㄷ○) | pass | 1029#s2-prezygotic, 1029#s2-postzygotic | 강의노트 8장 PDF 2쪽 접합 후 장벽 3종. ‘–’=관찰 불가 해석은 정리노트 교배표 예와 같은 원칙 |

## 3. 판정 메모

- 10문항 모두 카드 정답과 독립 재풀이 답이 같다. 원자료 충돌·인쇄 정답 오류 없음.
- p4 보기 A: 기출 원문의 어색한 문장(“유리한 형질들이 각 개체들이 선택하여”)을 고치지 않고 understand에서 뜻을 풀어 밝혔다. 뜻이 분명해 문항 결함 공개 대상(답이 갈리는 결함)으로 보지 않았다.
- p8 보기 D: ‘지리적 격리’는 강의노트 접합 전 장벽 목록에 없고(목록은 생태적 격리), 이소적 종분화의 조건으로 다룬다는 점을 solve에 밝혔다.
- 화면 본문에는 자료 위치 출처를 쓰지 않았다. 링크는 모두 입력 카드 디렉터리(.exam-draft-…/7장-18장/) 기준 `../../복습노트/...` 상대경로이며, 파일과 id 앵커 존재를 스크립트로 확인했다.
