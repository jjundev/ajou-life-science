# p6~p10 문제해설 저작 근거 (`forecast-15장-웹과제예상_v1`)

## 공통 확인 파일
- 입력 추출본: `scratch/bio-problem-explain/15장-v1/forecast-15장-웹과제예상_v1/source.json` (`sha256: f371d5b8daa6e4ef8e38ae6908581da9e2ba4ee5e2faaea3424907625f62aae6`)
- 팩 메타·설계표: `웹과제예상/15장/.pack/v1/pack.json`, `웹과제예상/15장/.pack/v1/blueprint.md`
- 정리노트 MD·HTML 앵커 실존 확인:
  - `복습노트/1201/.assets/정리노트_1201_Animal_Nutrition.md` 및 `복습노트/1201/정리노트_1201_Animal_Nutrition.html` (`#s0-nutrition`, `#s0-vitamins`, `#s1-villi`, `#s2-portal` 실존 확인)
  - `복습노트/1203/.assets/정리노트_1203_Animal_Excretion_and_Endocrine_System.md` 및 `복습노트/1203/정리노트_1203_Animal_Excretion_and_Endocrine_System.html` (`#s0-appetite`, `#s1-waste`, `#s1-loop`, `#s3-receptors` 실존 확인)
- 15장 웹과제 학습 피드백: `웹과제/15장/note-feedback.md` (`q03`, `q05`, `q07`, `q08`, `q11` 판별 기준 대조)

## 문항별 출처 대조 및 독립 재풀이

### p6 — 소장 돌기 단면의 두 이동 통로 (새 문제 · 그림 · 정답 A)
- **정답 일치**: `pack.json` = `A`, `source.json` = `A`, 독립 재풀이 = `A` (일치, 결함 없음).
- **자료 대조**:
  - `정리노트_1201_Animal_Nutrition.md` `#s1-villi`(1201 수업 · 15장 p3): 포도당·아미노산(극성 소단위 → 수송체 → 모세혈관 → 간문맥 → 간) vs 지방산·모노글리세라이드(확산 → 중성지방 재조립·포장 → 유미입자 → 림프관 → 혈액 합류), 유미죽(소장 내강)과 유미입자(림프관) 구분.
  - `정리노트_1201_Animal_Nutrition.md` `#s2-portal`(1201 수업 · 15장 p4 · 교재 p.338–339): 소장 모세혈관 → 간문맥 → 간 → 심장 경로.
  - `웹과제/15장/note-feedback.md` `q08`(교과서 15장 PDF 9쪽 / 인쇄 p.338): 담즙산 형성 교질입자는 소장 내강에서 지방산·모노글리세라이드 등 소수성 분해 산물의 흡수를 돕는 구조이며 교질입자 자체가 림프관으로 이동하는 것이 아님.
- **사용 개념 앵커**: `../../복습노트/1201/정리노트_1201_Animal_Nutrition.html#s1-villi`, `../../복습노트/1201/정리노트_1201_Animal_Nutrition.html#s2-portal`.

### p7 — 질소 노폐물 세 형태의 성질 비교 (새 문제 · 표 · 정답 B)
- **정답 일치**: `pack.json` = `B`, `source.json` = `B`, 독립 재풀이 = `B` (일치, 결함 없음).
- **자료 대조**:
  - `정리노트_1203_Animal_Excretion_and_Endocrine_System.md` `#s1-waste`(1203 수업 · 15장 p4–5):
    - (가) 요산: 독성 낮음, 물에 잘 녹지 않음, 합성 에너지 비용 가장 큼, 물 사용량 가장 적음, 조류·많은 육상 파충류.
    - (나) 암모니아: 독성 큼, 물에 잘 녹음, 전환 비용 가장 작음, 물 사용량 가장 많음, 경골어류·수서 무척추동물·양서류 유생(올챙이).
    - (다) 요소: 독성·합성 비용·물 사용량 중간, 물에 잘 녹음, 포유류(간에서 전환 → 콩팥 배설)·성체 양서류·일부 수생 파충류. 사람은 주로 요소, 소량의 암모니아·요산도 배설.
- **사용 개념 앵커**: `../../복습노트/1203/정리노트_1203_Animal_Excretion_and_Endocrine_System.html#s1-waste`.

### p8 — 필수 영양소와 비타민의 분류 (새 문제 · 부정형 · 정답 C)
- **정답 일치**: `pack.json` = `C`, `source.json` = `C`, 독립 재풀이 = `C` (일치, 결함 없음).
- **자료 대조**:
  - `정리노트_1201_Animal_Nutrition.md` `#s0-nutrition`(1201 수업 · 15장 p1–2): 필수 영양소 두 조건(필요+체내 충분 합성 불가), 리놀레산=오메가-6, 알파-리놀렌산=오메가-3(메틸 말단 기준 첫 이중결합).
  - `정리노트_1201_Animal_Nutrition.md` `#s0-vitamins`(1201 수업 · 15장 p1–2): 지용성(A·D·E·K, 과잉분 축적)·수용성(B₁·엽산·C, 과잉분 소변 배출), 비타민 D 피부 햇빛 합성, 비타민 K 장내 세균 합성, 비타민 C 마지막 단계 효소는 DNA 서열이 남아 있으면서 기능을 잃은 가짜 유전자(pseudogene).
  - `웹과제/15장/note-feedback.md` `q07`(강의노트 15장 p1, 교과서 15장 PDF 5쪽 / 인쇄 p.334 표 15.1): 필수 영양소 정의 및 비타민 D·C 분류 대조.
- **사용 개념 앵커**: `../../복습노트/1201/정리노트_1201_Animal_Nutrition.html#s0-nutrition`, `../../복습노트/1201/정리노트_1201_Animal_Nutrition.html#s0-vitamins`.

### p9 — U자형 세뇨관 구간별 여과액 농도 변화 (새 문제 · 그림 · 정답 D)
- **정답 일치**: `pack.json` = `D`, `source.json` = `D`, 독립 재풀이 = `D` (일치, 결함 없음).
- **자료 대조**:
  - `정리노트_1203_Animal_Excretion_and_Endocrine_System.md` `#s1-loop`(1203 수업 · 15장 p5 · 교재 p.344–345):
    - Ⅰ(하행지 입구) → Ⅱ(하행지: 물 유출로 농축, 같은 깊이의 관 밖 속질이 더 진하면 바닥까지 계속 유출) → Ⅲ(고리 바닥: 삼투 농도 최고) → Ⅳ(상행지: 물 거의 불투과, Na⁺·Cl⁻ 유출로 희석 및 속질 삼투 농도 기울기 유지에 기여).
  - `웹과제/15장/note-feedback.md` `q03`·`q11`(교과서 15장 PDF 15–16쪽 / 인쇄 p.344–345): 하행지 물 투과·농축(바닥 최고), 상행지 Na⁺·Cl⁻ 투과·물 불투과 대조.
- **사용 개념 앵커**: `../../복습노트/1203/정리노트_1203_Animal_Excretion_and_Endocrine_System.html#s1-loop`.

### p10 — 호르몬의 표적 반응과 신호 전달 조건 (새 문제 · ㄱㄴㄷ형 · 정답 E)
- **정답 일치**: `pack.json` = `E`, `source.json` = `E`, 독립 재풀이 = `E` (일치, 결함 없음).
- **자료 대조**:
  - `정리노트_1203_Animal_Excretion_and_Endocrine_System.md` `#s3-receptors`(1203 수업 · 15장 p6–7): 스테로이드 호르몬(콜레스테롤 유래 소수성 → 막 통과 → 세포질/핵 수용체 결합 → 복합체가 DNA 조절 부위 전사 조절), 펩타이드 호르몬(친수성 → 원형질막 수용체 → 세포 내부 신호 전달 연쇄 활성화, 막 수용체가 직접 DNA 결합 전사인자 아님).
  - `정리노트_1203_Animal_Excretion_and_Endocrine_System.md` `#s0-appetite`(1203 수업 · 15장 p4): 렙틴이 충분해도 시상하부 표적세포의 수용체나 신호 반응이 떨어지면 식욕 억제 효과 약화 가능.
  - `웹과제/15장/note-feedback.md` `q05`(교과서 15장 PDF 20쪽 / 인쇄 p.349 그림 15.18, 1203 STT 185–187행): 원형질막 수용체(신호 전달)와 세포 내부 수용체(전사인자) 구분 대조.
- **사용 개념 앵커**: `../../복습노트/1203/정리노트_1203_Animal_Excretion_and_Endocrine_System.html#s3-receptors`, `../../복습노트/1203/정리노트_1203_Animal_Excretion_and_Endocrine_System.html#s0-appetite`.
