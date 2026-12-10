# 저작 근거 — p1–p5 (13장 웹과제 예상 v2, forecast)

## 대조 자료 (실제로 열어 읽음)
- source.json: /private/tmp/claude-501/s/148519643103/scratchpad/bio-problem-explain/13장-웹과제예상-v2/forecast-13장-웹과제예상_v2/source.json (p1–p5, 수정 안 함)
- pack.json: /Users/hyunjun_macbook_pro/Documents/Univ/생명과학/웹과제예상/13장/.pack/v2/pack.json — answer_key p1 A, p2 B, p3 C, p4 D, p5 E; exam_sources p1 기출 13강 29 기출그대로, p2 기출 13강 5 기출그대로, p3 기출 13강 26 기출쌍둥이, p4 기출 13강 22 기출쌍둥이, p5 기출 13강 7 기출숫자(조건 변경)
- blueprint.md: /Users/hyunjun_macbook_pro/Documents/Univ/생명과학/웹과제예상/13장/.pack/v2/blueprint.md — 9–13행(p1–p5 설계), 30행(p5 조건 변경), 40행(블라인드 참고 의견: p1 골수 구분 추론), 58–62행 "블라인드 1회차 뒤 교체"(p1: 13강 15→29, p2: 13강 22→5, p4: 13강 45→22 쌍둥이)
- 기출 합본: /Users/hyunjun_macbook_pro/Documents/Univ/생명과학/23, 24 소스/13강+합본.pdf (pdftotext) — 5번, 7번, 22번, 26번, 29번 원문 확인. 합본에 인쇄 정답표 없음 → 공식 답 미확인.
- 정리노트 1119: /Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1119/.assets/정리노트_1119_Respiratory_and_Circulatory_Systems.md — s1-control(248–315), s2-blood(566–635, 보충 s2-blood-supp-1), s3-cycle(640–698), s3-vessels(758–840, 보충 s3-vessels-supp-1)
- 정리노트 1124: /Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1124/.assets/정리노트_1124_Respiratory_and_Circulatory_Systems_and_Immune_System.md — s0-bloodcells(73–), s0-venous(278–358), s1-lymph(619–695, 보충 s1-lymph-supp-1)
- HTML 앵커 존재 확인(grep id=): 1119 s2-blood·s3-cycle·s3-vessels·s1-control, 1124 s0-bloodcells·s0-venous·s1-lymph 모두 1건씩
- 강의노트: /Users/hyunjun_macbook_pro/Documents/Univ/생명과학/강의노트/13장 호흡계과 순환계.pdf (pdftotext) — p2 화학수용체·CO₂→탄산→pH 하강; p3 혈액 기능(영양분·O₂ 공급, CO₂·노폐물 운반, pH·염 균형, 항체 이동, 열 전달 체온 조절), "혈액세포들은 골수에서 생성"; p4–5 판막·혈압 "동맥에서 가장 높고, 모세혈관, 정맥의 수준으로 낮아짐", 동맥 구조; p6 골격근 수축·정맥 판막 역류 방지; p7 림프계·림프액·지방 운반·림프모세관(큰 지름, 한 겹 내피)·일방판막·림프절 콩알 모양
- 교과서: /Users/hyunjun_macbook_pro/Documents/Univ/생명과학/교과서/생명과학_기초와_응용_2판/13장_호흡계와_순환계.pdf — 텍스트층 없음(스캔, pdftotext 22바이트). 정리노트 보충이 교재 13장 p.298–300(혈액), p.303–305(혈관), p.306–307(림프계)를 인용하며, 강의노트 문장과 일치해 별도 쪽 열람은 생략.

## 문항별 판정
- p1 (기출그대로, 13강 29, 보기 순서만 변경): 원문 ①호르몬 수송 ②면역 작용 ③체온조절 ④적혈구와 백혈구 합성 ⑤산소·영양소·노폐물 운반 → 카드 A=원문④. 독립 재풀이 A(혈구 생성은 골수, 순환계 구성 밖). 카드 답 A와 일치. 인쇄 답 없음. pass.
- p2 (기출그대로, 13강 5, 보기 순서만 변경): 원문 ①좌·우 양쪽 ②우만 ③좌만 ④대동맥 ⑤폐동맥 → 카드 B=원문①. 1119 s3-cycle 표 "좌·우 심방과 같은 쪽 심실 사이 두 개". 독립 재풀이 B. pass.
- p3 (기출쌍둥이, 13강 26 발문 동일, 보기 새로 씀; 실제 기출로 표시하지 않음): 원문 정답 성격 ①동맥 고압 구조. 카드 보기 재풀이 — A 모세혈관 특징(×), B 총 단면적 최대→유속 최소(×), C 정맥 최저 혈압·골격근·판막(○), D 방향 반대(×), E 판막 펌프 아님(×). 독립 답 C = 카드 C. 다른 보기 논쟁 여지 없음. pass.
- p4 (기출쌍둥이, 13강 22 발문 동일, 보기 새로 씀; 원문 정답 ⑤ 림프모세관 여러 겹): 카드 보기 재풀이 — A·B·C·E 강의노트 p7·1124 s1-lymph-supp-1과 일치(○), D 일방판막 부정(×). 독립 답 D = 카드 D. pass.
- p5 (기출숫자·조건 변경, 13강 7 "빨라진다"→"느려진다", 원문 ④"답이 없다"→"감소, 변화 없음"으로 교체): 원문 답 성격 ②증가,감소. 카드 조건에서 재풀이 — CO₂·pH 반대 방향 + pH 상승 시 자극 약화 → 감소, 증가 = E. 독립 답 E = 카드 E. 1119 s1-control "pH가 회복되는 방향으로 바뀌어 호흡을 촉진하던 자극이 약해져요" 근거. pass.

## 충돌·결함
- (A)~(D) 해당 없음. disputed 0. 문항 결함 없음.
- 변형 문항(p3·p4·p5)은 해설에서 실제 기출이라 표현하지 않음. p1·p2도 해설 본문에서 원문 인쇄 정답을 언급하지 않음(합본에 정답표 없음).
