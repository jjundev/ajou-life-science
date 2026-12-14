# 저작 대조 근거 (p6–p10)

- 대상 팩: `웹과제예상/17장/복습문제_17장_웹과제예상_v2.html` (`forecast-17장-웹과제예상_v2`)
- 대조 자료:
  - `웹과제예상/17장/.pack/v2/pack.json`
  - `웹과제예상/17장/.pack/v2/blueprint.md`
  - `복습노트/1208/.assets/정리노트_1208_Populations_and_Communities.md` 및 `복습노트/1208/정리노트_1208_Populations_and_Communities.html` (실제 앵커 확인 완료)
  - `웹과제/17장/note-feedback.md`
- 비고: p6–p10은 모두 1208 정리노트를 바탕으로 새로 제작된 창작 예상 문항(17강 시험 기출 원문 0건). 원문 충돌·문항 결함·인쇄 정답 오류 없음.

## p6 — P6. [예상] 호수 조사 범위의 연구 수준
- 정답 대조: `source.json` A / `pack.json` A / `blueprint.md` A / 독립 풀이 A (일치).
- 근거: `정리노트_1208_Populations_and_Communities.md` `#s0-levels` (1208 수업 · 17장 p1). 개체군(한 종), 군집(여러 종, 비생물적 환경 제외), 생태계(군집 + 비생물적 환경) 비교표 및 연못 사례. 생태적 지위는 `#s3-competition-niche` (한 개체군이 살아가고 이용할 수 있는 환경 조건과 자원의 범위).
- 앵커 확인: `정리노트_1208_Populations_and_Communities.html#s0-levels` 존재 확인.
- 보기 유형: 용어·사례 선택형으로 적합/부적합 표현 구분.

## p7 — P7. [예상] 미생물 배양액 표본의 밀도 환산
- 정답 대조: `source.json` D / `pack.json` D / `blueprint.md` D / 독립 풀이 D (일치).
- 근거: `정리노트_1208_Populations_and_Communities.md` `#s0-size-density` (1208 수업 · 17장 p1). 표본 조사 항목: 미세하고 수가 많은 생물(플라스크 대장균·물속 식물성 플랑크톤)은 10 µL 등 일정 부피 표본을 현미경으로 세어 mL당 개체 수로 환산.
- 계산 확인: $1\,\text{mL} = 1{,}000\,\mu\text{L}$, 배수 $1{,}000 / 10 = 100$, $45 \times 100 = 4{,}500\text{개체/mL}$. 검산: $45 / 10 = 4.5\text{개체}/\mu\text{L} \to 4.5 \times 1{,}000 = 4{,}500\text{개체/mL}$.
- 앵커 확인: `정리노트_1208_Populations_and_Communities.html#s0-size-density` 존재 확인.

## p8 — P8. [예상] 나이에 따른 사망 시기 패턴
- 정답 대조: `source.json` B / `pack.json` B / `blueprint.md` B / 독립 풀이 B (일치).
- 근거: `정리노트_1208_Populations_and_Communities.md` `#s1-survivorship` (1208 수업 · 17장 p2 · 교재 p.384), `웹과제/17장/note-feedback.md` q09. 1형은 어린 시기 사망률 낮고 말기 급증(대형 포유류·인간), 2형은 세로축 로그 눈금에서 전 생애 일정한 기울기 직선, 3형은 어린 시기 급락 후 완만(종자·알 다량 생산).
- 앵커 확인: `정리노트_1208_Populations_and_Communities.html#s1-survivorship` 존재 확인.

## p9 — P9. [예상] 수용 능력 절반 아래에서의 개체군 성장 변화
- 정답 대조: `source.json` E / `pack.json` E / `blueprint.md` E / 독립 풀이 E (일치).
- 근거: `정리노트_1208_Populations_and_Communities.md` `#s2-growth-models` (1208 수업 · 17장 p2 · 교재 p.387–390), `웹과제/17장/note-feedback.md` q03·q08. $r = r_{\max}(K - N)/K$, $dN/dt = rN = r_{\max}N(K - N)/K$. $0 < N < K/2$ 구간에서 $N$ 증가 시 $r$ 감소, $dN/dt$ 증가($K/2$에서 최대).
- 계산 확인: $K = 1{,}000$, $N = 100 \implies r = 0.9\,r_{\max},\ dN/dt = 90\,r_{\max}$; $N = 400 \implies r = 0.6\,r_{\max},\ dN/dt = 240\,r_{\max}$. $r_{\max} > 0$이므로 $r$ 감소, $dN/dt$ 증가.
- 앵커 확인: `정리노트_1208_Populations_and_Communities.html#s2-growth-models` 존재 확인.

## p10 — P10. [예상] 포식자의 먹이 선택 기준
- 정답 대조: `source.json` C / `pack.json` C / `blueprint.md` C / 독립 풀이 C (일치).
- 근거: `정리노트_1208_Populations_and_Communities.md` `#s3-predation-defense` (1208 수업 · 17장 p2–3). 최적 섭식 이론(optimal foraging theory): 먹이로 얻는 에너지 이득이 찾고 잡는 데 드는 비용보다 클 때만 선택해 에너지 섭취를 최대화하고 비용을 최소화. 큰 먹이라도 포획 비용이 얻는 에너지보다 크면 선택하지 않음.
- 앵커 확인: `정리노트_1208_Populations_and_Communities.html#s3-predation-defense` 존재 확인.
