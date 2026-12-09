# source_visual 검토 기록 — 생명과학 13장 웹과제 예상 v1

- 검토 대상: `웹과제예상/13장/복습문제_13장_웹과제예상_v1.html` (p1–p15, o1·o2 제외), `source.json`, `explanations/p1.html`~`p15.html`
- 문맥 대조: `웹과제예상/13장/.pack/v1/pack.json`, `웹과제예상/13장/.pack/v1/blueprint.md`
- 6단계 원문 대조 검사: `check.py --strict` 실행 결과 `OK` (`[exam-verbatim]`·`[exam-twin]`·`[exam-number]` 전부 통과)

## 1. 기출 카드 p1–p5 (`23, 24 소스/13강+합본.pdf` p.1·2·3·5, 170 dpi 렌더 직접 대조)

렌더 파일: `evidence/source-pages/13강합본_p1.png`, `13강합본_p2.png`, `13강합본_p3.png`, `13강합본_p5.png` (총 4쪽)

| 문항 | 기출 출처·모드 | PDF 쪽·번호 | 원문·인쇄 정답 대조 | 변형·카드·해설 대조 | 판정 |
|---|---|---|---|---|---|
| p1 | 기출 13강 42 · 기출그대로 | p.5 #42 (`13강합본_p5.png`) | 발문·보기 5개 원문 일치, 인쇄 정답 ④ = 카드 A(보기 순서 재배열) | `original_html`·정답 A·`explanations/p1.html` 선지 A–E 대응 일치 | pass |
| p2 | 기출 13강 27 · 기출그대로 | p.3 #27 (`13강합본_p3.png`) | 발문·보기 5개 원문 일치, 인쇄 정답 ④ = 카드 B(보기 순서 재배열) | `original_html`·정답 B·`explanations/p2.html` 선지 A–E 대응 일치 | pass |
| p3 | 기출 13강 14 · 기출쌍둥이 | p.2 #14 (`13강합본_p2.png`) | 원문 발문 유지, 원문 인쇄 정답 ②(폐순환 오류) 대신 심방·심실 크기·벽 두께·역할을 뒤바꾼 C로 새 오답 구성 | `original_html`·"원문 정답과 달라진 점"·정답 C·`explanations/p3.html` 일치 | pass |
| p4 | 기출 13강 16 · 기출쌍둥이 | p.2 #16 (`13강합본_p2.png`) | 원문 발문 유지, 원문 인쇄 정답 ④(부신속질 에피네프린) 대신 압력수용체→연수→자율신경→심장 경로 D로 새 정답 구성 | `original_html`·"원문 정답과 달라진 점"·정답 D·`explanations/p4.html` 일치 | pass |
| p5 | 기출 13강 11 · 기출숫자 | p.1 #11 (`13강합본_p1.png`) | 원문 흡기 조건(인쇄 정답 ③ 증가·감소)을 조용한 호기(이완·감소·높아진다)로 전환 | `original_html`·정답 E·`explanations/p5.html` 일치 | pass |

## 2. 새 문제 p6–p15 (정리노트 MD 앵커·그림·표 텍스트 대조)

| 문항 | 유형 | blueprint 노트 앵커 | 정리노트·그림·표·해설 대조 결과 | 판정 |
|---|---|---|---|---|
| p6 | 그림 | `1119#s1-oxygen` | SVG 좌표 검산: x축 `30/60/95 mmHg`→`128/206/297px`(선형), y축 `0/32/50/100%`→`172/127.2/102/32px`(선형). 곡선Ⅰ(pH 7.4) `30→50%, 40→68%, 95→96%`, 곡선Ⅱ(pH 7.2) `30→32%, 40→50%, 95→91%`로 `1119#s1-oxygen` `widget-o2` 표 및 본문(`18%p` 차이)과 완전 일치. `explanations/p6.html` 수치(46%p, 64%p, 18%p)·정답 C 일치. | pass |
| p7 | ㄱㄴㄷ | `1119#s1-control` (동의어 `1124#s1-pressure`) | 중추(연수·뇌척수액 pH)·말초(경동맥소체=목동맥소체·대동맥소체·동맥혈 pH·CO₂·심한 O₂ 저하)·숨 참기/과호흡 방향이 `1119#s1-control`·`1124#s1-pressure`와 일치. `explanations/p7.html` ㄱ·ㄴ·ㄷ 및 조합 A–E·정답 A 일치. | pass |
| p8 | 부정형 | `1119#s1-carbon` | CO₂ 세 운반 형태, 조직 정반응·폐 역반응, 동일 탄산무수화효소, 폐포 확산 형태(CO₂ 분자, HCO₃⁻ 이온 자체 아님)가 `1119#s1-carbon`과 일치. `explanations/p8.html` 정답 D 일치. | pass |
| p9 | 일반 | `1119#s0-ventilation` | 흉막강 공기 유입 → 흉막강압 상승 → 폐포압–흉막강압 차이 감소 → 폐 접힘(기흉), 대기압–폐포압 차이와의 구분이 `1119#s0-ventilation`과 일치. `explanations/p9.html` 정답 B 일치. | pass |
| p10 | 그림 | `1119#s0-volumes` | SVG 구간 좌표 검산: `(가)` 평소 들숨(86)~날숨(108)=1회 호흡량, `(나)` 최대 들숨(36)~최대 날숨(144)=폐활량, `(다)` 최대 날숨(144)~0(176) 음영=잔기량. `1119#s0-volumes` 정의·역할 및 `explanations/p10.html` 정답 E 일치. | pass |
| p11 | 표 | `1124#s0-fluid` (보조 `1124#s1-lymph`) | 표 수치 `Ⅰ(40/20/30)`, `Ⅱ(40/20/14)`, `Ⅲ(40/20/38)`가 `1124#s0-fluid` `widget-fluid` 세 설정과 완전 일치. 기아성 부종·림프계 회수(`1124#s1-lymph`) 및 `explanations/p11.html` start 표·정답 B 일치. | pass |
| p12 | 그림 | `1124#s0-venous` | SVG 도식 검산: 위쪽 `심장 방향` 화살표 왼쪽(`x=225→115`), 왼쪽 판막 `(가)`(`x=76`, 심장 쪽), 가운데 골격근 수축(`x=170`), 오른쪽 판막 `(나)`(`x=264`, 반대쪽). `1124#s0-venous` 가로·뒤집힌 도식 판별 원칙 및 `explanations/p12.html` 정답 D 일치. | pass |
| p13 | 표 | `1119#s3-cycle` (보조 `1119#s3-pacemaker`) | 표 4단계 `(가)` 수축 시작(`심방압<심실압<동맥압`), `(나)` 수축 지속(`심방압<심실압`, `심실압>동맥압`), `(다)` 이완 지속(`심방압>심실압`, `심실압<동맥압`), `(라)` 이완 시작(`심방압<심실압<동맥압`)이 `1119#s3-cycle`·`#s3-pacemaker` 및 `explanations/p13.html` start 표·정답 A와 완전 일치. | pass |
| p14 | 부정형 장섞기 | `1124#s0-distribution`, `1117#s1-protection` | 세동맥 민무늬근(평활근 동의어, `1124#s0-distribution` 명시)·괄약근 혈류 조절, 모세혈관 벽 근육 부재, 일반 모세혈관 틈 vs 뇌 모세혈관 밀착연접(혈액뇌장벽, `1117#s1-protection`) 일치. `explanations/p14.html` 정답 C 일치. | pass |
| p15 | 부정형 | `1124#s1-cholesterol` | 콜레스테롤 간 합성·세포막/스테로이드 호르몬 재료, LDL(세포 공급·낮아야 함) vs HDL(간 수거·높아야 함), 플라크 형성, 허혈성 뇌졸중·심근경색이 `1124#s1-cholesterol`과 일치. `explanations/p15.html` 정답 E 일치. | pass |

## 3. 공통 확인

- p6–p15 `original_html` 및 해설 모두 새 예상문항을 기출 원문으로 오기하지 않음.
- stage 내 추출 그림 3종(`p6-source-p6-fig.svg`, `p10-source-p10-fig.svg`, `p12-source-p12-fig.svg`) 정상 존재 및 `source.json` 일치.
- 결함 0건.
