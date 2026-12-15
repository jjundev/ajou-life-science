# Explanation Author 1 Evidence (`p1`–`p10`)

- Source file: `/Users/hyunjun_macbook_pro/.gemini/antigravity/brain/5aa67d63-7073-4450-81cb-d66983253063/scratch/explain-run-7-18-v3/exam-7장-18장-시험예상_v3/source.json`
- Verified lecture digests:
  - `/Users/hyunjun_macbook_pro/.gemini/antigravity/brain/5aa67d63-7073-4450-81cb-d66983253063/scratch/digests/lecture_ch7.txt` (`강의노트/7장 진화.pdf`, p1–p5)
  - `/Users/hyunjun_macbook_pro/.gemini/antigravity/brain/5aa67d63-7073-4450-81cb-d66983253063/scratch/digests/lecture_ch8.txt` (`강의노트/8장 대진화와 종분화.pdf`, p1–p6)
- Verified review notes & anchors:
  - `복습노트/1027/정리노트_1027_Evolutionary_Thought_and_Microevolution.html`
  - `복습노트/1029/정리노트_1029_Microevolution_and_Speciation.html`
  - `복습노트/1103/정리노트_1103_Macroevolution_and_Taxonomy.html`

## Item-by-Item Verification

### p1 — 하디-바인베르크 평형 유전자형 비율 역산 (`36%`)
- **Lecture / Note Basis**:
  - `강의노트/7장 진화.pdf` p4 (7.2.2 개체군 유전학: 유전자형 빈도, 대립유전자 빈도, 하디-바인베르크 원리, 유전적 평형).
  - `복습노트/1027/정리노트_1027_Evolutionary_Thought_and_Microevolution.html#s3-hardy-weinberg` (`p^2 + 2pq + q^2 = 1`, 유전적 평형 정의).
  - `복습노트/1029/정리노트_1029_Microevolution_and_Speciation.html#s0-hw-practice` (열성 표현형 $q^2$에서 $q = \sqrt{q^2}$, $p = 1 - q$, $AA = p^2$ 역산 및 완전우성 표현형 $p^2 + 2pq$와의 구별).
- **Independent Check**: $q^2 = 0.16 \implies q = 0.4$, $p = 0.6$, $p^2 = 0.36$ (36%), $2pq = 0.48$ (48%), sum $= 1.00$; back-calc $q = 0.16 + 0.48/2 = 0.4$, $q^2 = 0.16$.
- **Answer / Accepted**: `36%` (`36%`, `36`, `0.36`, `case_sensitive: false`). No conflicts or defects.

### p2 — 선택적·근친 교배와 평형 유지 조건 (`무작위 교배`)
- **Lecture / Note Basis**:
  - `강의노트/7장 진화.pdf` p4 (하디-바인베르크 원리 5조건: 1. 돌연변이 없음, 2. 유입 없음, 3. 개체군 크기 무한, 4. 자연선택 없음, 5. 무작위 교배), p5 (선택적 교배 <-> 무작위 교배, 근친교배: 동형접합자 빈도 증가·이형접합자 빈도 감소).
  - `복습노트/1027/정리노트_1027_Evolutionary_Thought_and_Microevolution.html#s3-hardy-weinberg` (5조건 중 5번 무작위 교배가 짝짓기 방식을 규정).
  - `복습노트/1029/정리노트_1029_Microevolution_and_Speciation.html#s0-factors` 및 `#s0-factors-supp-1` (교재 7장 p.151 표 7.3·p.152: 선택적 교배·근친교배는 $p, q$에 직접 영향 없이 유전자형 빈도를 평형에서 벗어나게 함).
- **Answer / Accepted**: `무작위 교배` (`무작위 교배`, `무작위교배`, `무작위적인 교배`, `무작위 짝짓기`, `무작위짝짓기`, `임의 교배`, `임의교배`, `random mating`, `case_sensitive: false`). No conflicts or defects.

### p3 — 퇴화한 동굴 생물 구조의 해부학적 분류 (`흔적기관`)
- **Lecture / Note Basis**:
  - `강의노트/7장 진화.pdf` p1 (비교해부학의 질문: 왜 쓸데없는 구조(흔적기관 등)가 존재하는가?), p3 (비교형태학: 상동형질 vs 상사형질).
  - `복습노트/1027/정리노트_1027_Evolutionary_Thought_and_Microevolution.html#s2-homology` 및 `#s2-homology-supp-1` (교재 7장 p.140: 흔적기관은 과거 조상에서 기능했으나 현재 기능이 사라지거나 줄어 남은 구조이며, 상사가 아니라 공통조상·상동성의 증거).
- **Answer / Accepted**: `흔적기관` (`흔적기관`, `흔적 기관`, `흔적 구조`, `흔적구조`, `vestigial structure`, `vestigial organ`, `case_sensitive: false`). No conflicts or defects.

### p4 — 소수 개체의 새 서식지 정착과 빈도 변화 (`창시자 효과`)
- **Lecture / Note Basis**:
  - `강의노트/7장 진화.pdf` p4–p5 (유전적 부동: 개체군 병목현상 = 시간적 급감 vs 창시자 효과 = 공간적으로 적은 수의 개체가 멀리 떨어진 새 지역에서 새 개체군을 시작할 때 왜곡된 유전적 조성 유지).
  - `복습노트/1029/정리노트_1029_Microevolution_and_Speciation.html#s0-drift` (병목 현상·창시자 효과·유전자 확산·자연선택 판별 기준).
- **Answer / Accepted**: `창시자 효과` (`창시자 효과`, `창시자효과`, `설립자 효과`, `설립자효과`, `founder effect`, `case_sensitive: false`). No conflicts or defects.

### p5 — 중간 표현형 유리와 변이 폭 축소 (`안정화 선택`)
- **Lecture / Note Basis**:
  - `강의노트/7장 진화.pdf` p5 (자연선택의 양상 그림 7.15: 방향성 선택, 안정화 선택, 분단성 선택).
  - `복습노트/1029/정리노트_1029_Microevolution_and_Speciation.html#s1-fitness` (직접 확인한 `<article class="topic" id="s1-fitness">`, line 670; 출생 체중 사례 line 701; 교재 7장 p.151–152: 안정화 선택은 양 극단이 불리해 평균은 유지되고 변이 폭이 축소).
  - Note: `note_anchors.json` omitted the first `<article>` of each `<section>`, so `#s1-fitness` was directly verified in `복습노트/1029/정리노트_1029_Microevolution_and_Speciation.html` line 670.
- **Answer / Accepted**: `안정화 선택` (`안정화 선택`, `안정화선택`, `안정 선택`, `안정선택`, `stabilizing selection`, `case_sensitive: false`). No conflicts or defects.

### p6 — 개체군 간 이주와 유전적 차이 감소 (`유전자 확산`)
- **Lecture / Note Basis**:
  - `강의노트/7장 진화.pdf` p4 (유전자 확산 gene flow: 꽃가루나 씨앗의 확산, 개체의 이주 등으로 새 유전적 변이 도입; 하디-바인베르크 조건 2 '유입 없음'의 위배).
  - `복습노트/1029/정리노트_1029_Microevolution_and_Speciation.html#s0-factors` (유전자 확산 = 유전자 흐름, 기존 두 집단 사이 이동으로 대립유전자 교환 및 창시자 효과와 구별).
- **Answer / Accepted**: `유전자 확산` (`유전자 확산`, `유전자확산`, `유전자 흐름`, `유전자흐름`, `유전자 이동`, `유전자이동`, `gene flow`, `case_sensitive: false`). No conflicts or defects.

### p7 — 화석의 장기 정체와 급격한 종분화 모형 (`단속평형설`)
- **Lecture / Note Basis**:
  - `강의노트/8장 대진화와 종분화.pdf` p4 (8.2.2 형태학적 변화의 속도: 단속 평형 punctuated equilibrium 이론 = 외견상 변하지 않는 평형 상태가 갑자기 종분화에 의해 단속되는 패턴 vs 점진주의 gradualism 이론).
  - `복습노트/1103/정리노트_1103_Macroevolution_and_Taxonomy.html#s2-tempo` (점진주의 vs 단속평형 비교표, '급격함'은 지질학적 시간 척도이며 개체의 순간 변신이 아님).
- **Answer / Accepted**: `단속평형설` (`단속평형설`, `단속 평형설`, `단속평형`, `단속 평형`, `단속평형모형`, `punctuated equilibrium`, `case_sensitive: false`). No conflicts or defects.

### p8 — 물리적 장벽 없는 동일 서식지 종분화 (`동소적 종분화`)
- **Lecture / Note Basis**:
  - `강의노트/8장 대진화와 종분화.pdf` p2 (8.1.3 종분화의 지리학: 동소적 종분화 sympatric speciation = 한 지리적 지역에 서식하는 개체군 내에서 지리적 격리 없이 서식지 분화·다배수성 등으로 발생).
  - `복습노트/1029/정리노트_1029_Microevolution_and_Speciation.html#s3-sympatric` (서식지 분화·성선택·사과파리) 및 `#s3-polyploidy` (다배수성).
- **Answer / Accepted**: `동소적 종분화` (`동소적 종분화`, `동소적종분화`, `동소 종분화`, `동소종분화`, `sympatric speciation`, `case_sensitive: false`). No conflicts or defects.

### p9 — 먼 계통 생물의 유사 환경 독립 적응 (`수렴진화`)
- **Lecture / Note Basis**:
  - `강의노트/8장 대진화와 종분화.pdf` p3–p4 (수렴진화는 연관이 먼 생물들 간에 유사한 적응을 생성: 해양 척추동물의 수렴진화 — 상어 어류, 펭귄 조류, 돌고래 포유류의 유선형 체형과 부속지).
  - `복습노트/1103/정리노트_1103_Macroevolution_and_Taxonomy.html#s1-convergence` (수렴진화 = 과정, 상사성 = 유사성 자체; 형질별 상동/상사 구분).
  - `복습노트/1027/정리노트_1027_Evolutionary_Thought_and_Microevolution.html#s2-homology` (상어·펭귄·돌고래 유선형의 상사 vs 앞다리 뼈 배열의 상동).
- **Answer / Accepted**: `수렴진화` (`수렴진화`, `수렴 진화`, `convergent evolution`, `case_sensitive: false`). No conflicts or defects.

### p10 — 파나마 지협 융기와 놀래기 두 종의 분화 (`이소적 종분화`)
- **Lecture / Note Basis**:
  - `강의노트/8장 대진화와 종분화.pdf` p2 (8.1.3 이소적 종분화 allopatric speciation: 지리적 장벽 → 유전자 풀 분리 → 돌연변이·자연선택·유전적 부동 → 생식적 격리; 증거 사례: 파나마 지협으로 태평양 쪽과 대서양 쪽 놀래기의 지리적 격리).
  - `복습노트/1029/정리노트_1029_Microevolution_and_Speciation.html#s3-allopatric` (직접 확인한 `<article class="topic" id="s3-allopatric">`, line 1228; 파나마 지협 놀래기 사례 line 1269; 지리적 격리는 출발점이고 생식적 격리가 종분화 판정 기준).
  - Note: `note_anchors.json` omitted the first `<article>` of each `<section>`, so `#s3-allopatric` was directly verified in `복습노트/1029/정리노트_1029_Microevolution_and_Speciation.html` line 1228.
- **Answer / Accepted**: `이소적 종분화` (`이소적 종분화`, `이소적종분화`, `이소 종분화`, `이소종분화`, `allopatric speciation`, `case_sensitive: false`). No conflicts or defects.
