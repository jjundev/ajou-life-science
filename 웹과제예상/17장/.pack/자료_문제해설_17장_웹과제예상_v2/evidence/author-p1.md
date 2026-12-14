# 17장 웹과제 예상 v2 문제해설 저작 근거 (p1–p5)

## 참조 자료

- `source.json`: `/Users/hyunjun_macbook_pro/.gemini/antigravity/brain/2766bf54-a4ad-453a-947b-0c539f613fed/scratch/problem-explain/17장-v2-r1/forecast-17장-웹과제예상_v2/source.json`
- `pack.json`: `/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/웹과제예상/17장/.pack/v2/pack.json`
- `blueprint.md`: `/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/웹과제예상/17장/.pack/v2/blueprint.md`
- `정리노트_1208_Populations_and_Communities.md`: `/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1208/.assets/정리노트_1208_Populations_and_Communities.md`
- `정리노트_1208_Populations_and_Communities.html`: `/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1208/정리노트_1208_Populations_and_Communities.html` (앵커 존재 확인: `s0-distribution`, `s0-size-density`, `s2-growth-models`, `s2-regulation`, `s1-life-history`, `s1-survivorship`)
- `note-feedback.md`: `/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/웹과제/17장/note-feedback.md`

## 문항별 대조 기록

### p1 (답 A — 일치, 결함 없음)
- 출처 성격: 17장 웹과제 q01 변형(시험 기출 없음).
- 대조 근거:
  - `정리노트_1208` `#s0-distribution` (17장 p1): 같은 크기의 조사구에 점 개수가 같으면 밀도가 같고, 자원 편재로 무리 지어 모이면 집중 분포, 일정 간격은 균일 분포, 패턴 없음은 무작위 분포.
  - `정리노트_1208` `#s0-size-density` (17장 p1): 개체군 밀도 = 단위 면적당 개체 수.
  - SVG 검증: 세 `<rect>` 모두 `width="92" height="92"`. (가) 4×4 격자 16점, (나) 2개 군집 각 8점 합 16점, (다) 무작위 16점.
- pack.json 정답 `A` · blueprint.md 정답 `A` · 독립 풀이 `A` 일치.

### p2 (답 D — 일치, 결함 없음)
- 출처 성격: 17장 웹과제 q02 변형.
- 대조 근거:
  - `정리노트_1208` `#s0-size-density` (17장 p1): $M/N = R/C \Rightarrow N = (M \times C)/R$. 표식 개체가 소실되거나 더 많이 죽어 재포획 표식 수 $R$(분모)이 줄어들면 추정치 $N$이 과대 추정됨.
  - `note-feedback.md` q02: 전체 표식 비율 = 재포획 표본 표식 비율, 2번째 표본에 재포획 표식 개체가 포함됨.
  - 독립 재계산: 잔존 표식 $50 \times 1/2 = 25$마리, 실제 표식 비율 $25/200 = 1/8$, $C = 80$일 때 기대 $R = 80 \times (1/8) = 10$마리. 연구자가 $M = 50$을 그대로 대입하면 $N = (50 \times 80)/10 = 400$마리(실제 200마리의 2배 과대 추정).
- pack.json 정답 `D` · blueprint.md 정답 `D` · 독립 풀이 `D` 일치.

### p3 (답 B — 일치, 결함 없음)
- 출처 성격: 17장 웹과제 q03·q08 변형.
- 대조 근거:
  - `정리노트_1208` `#s2-growth-models` (17장 p2, 교재 p.387–390): $r = r_{\max}(K-N)/K$ (단위: 1/시간), $dN/dt = rN = r_{\max}N(K-N)/K$ (단위: 마리/시간). $N = K/2$에서 $dN/dt$ 최대($r_{\max}K/4$), $N = K$에서 0.
  - `note-feedback.md` q03·q08: 강의노트 17장 p2 식 대조 및 $r$과 $dN/dt$ 구분.
  - SVG 검증: 세로축 눈금 0(`y=184`), 200(`y=144`), 400(`y=104`), 600(`y=64`), 800(`y=24`). 수평 점선 `M54 64 H296` → $K = 600$마리.
  - 독립 재계산: $r_{\max} = 0.20/\text{월}$, $N = 300$, $K = 600$ → $dN/dt = 0.20 \times 300 \times (600-300)/600 = 30$마리/월. 검산: $N = K/2$이므로 $r_{\max}K/4 = 0.20 \times 600 / 4 = 30$마리/월.
- pack.json 정답 `B` · blueprint.md 정답 `B` · 독립 풀이 `B` 일치.

### p4 (답 E — 일치, 결함 없음, 부정형)
- 출처 성격: 17장 웹과제 q04 변형.
- 대조 근거:
  - `정리노트_1208` `#s2-regulation` (17장 p2, 교재 p.390): 밀도 의존적 요인(종내 경쟁, 포식, 독성 노폐물 축적) vs 밀도 비의존적 요인(불·지진·태풍 등 자연재해). 죽은 개체 수 차이가 아니라 밀도에 따른 사망률(비율) 변화로 판단. (강의노트 17장 p2의 영문 오타 `density-dependent`는 따르지 않음.)
  - `note-feedback.md` q04: 밀도 증가에 따른 영향 변화로 밀도 의존성 판별.
  - 독립 재계산: 넓이 동일 → 산불 전 밀도는 숲 B(400)가 숲 A(100)의 4배(A 맞음). 사망률: 숲 A $15/100 = 15\%$, 숲 B $60/400 = 15\%$로 동일(B 맞음). 밀도와 무관하게 동일 비율 감소 → 밀도 비의존적 요인(C 맞음). D 정의 맞음. E는 사망 수 4배를 밀도 의존으로 잘못 해석해 틀림 → 부정형 정답 E.
- pack.json 정답 `E` · blueprint.md 정답 `E` · 독립 풀이 `E` 일치.

### p5 (답 C — 일치, 결함 없음)
- 출처 성격: 17장 웹과제 q10 변형.
- 대조 근거:
  - `정리노트_1208` `#s1-life-history` (17장 p2, 교재 p.385–386): 에너지 수지와 맞교환, 식물의 r/K-선택 분류(퀴노아 r-선택 vs 코코넛 야자수 K-선택), 세대 기간과 $r_{\max}$ 관계.
  - `정리노트_1208` `#s1-survivorship` (17장 p2, 교재 p.384): 1형(어린 시기 생존율 높고 말기 급감) vs 3형(어린 시기 사망률 매우 높음, 종자를 많이 뿌리는 r-선택 식물).
  - `note-feedback.md` q09·q10: K-선택은 성숙이 늦고 세대가 길며 적은 자손에 많은 투자; 3형은 생애 초기 급락.
  - 독립 판정: A(분류군 일반화 오류), B(식물 에너지 수지 제한·맞교환 무시), C(코코넛 야자수 K-선택, 한해살이 풀 r-선택 — 맞음), D(세대 기간·$r_{\max}$ 반대), E(1형·3형 생존곡선 혼동).
- pack.json 정답 `C` · blueprint.md 정답 `C` · 독립 풀이 `C` 일치.
