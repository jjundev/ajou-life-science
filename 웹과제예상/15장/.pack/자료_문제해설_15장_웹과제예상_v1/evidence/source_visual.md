# 15장 웹과제 예상 v1 — source_visual 검토 기록

- 대상: `웹과제예상/15장/복습문제_15장_웹과제예상_v1.html` (p1–p15, o1·o2 제외)
- 문맥 대조: `웹과제예상/15장/.pack/v1/pack.json`, `웹과제예상/15장/.pack/v1/blueprint.md`
- 6단계 원문 대조: `bio-webquiz-forecast/scripts/check.py --strict 웹과제예상/15장/복습문제_15장_웹과제예상_v1.html` → `OK` (`[exam-verbatim]`·`[exam-twin]`·`[exam-number]` 통과)

## p1–p5 기출 카드 육안 대조 (`23, 24 소스/15강+합본.pdf`)

렌더 PNG:
- `evidence/pdf-pages/15강합본_p02.png` (2쪽: 12·16·19번)
- `evidence/pdf-pages/15강합본_p04.png` (4쪽: 31·37번)

| 문항 | 기출 출처·모드 | PDF 쪽 | 대조 결과 | 판정 |
|---|---|---|---|---|
| p1 | 기출 15강 16 (`기출그대로`) | p.2 Q16 | 발문("췌장(이자)에서 분비되지 않는 것은?")·5개 선지 원문 일치(보기 순서만 재배열: ②펩신→A). PDF 인쇄 정답 ②=카드 정답 A 일치. | pass |
| p2 | 기출 15강 19 (`기출그대로`) | p.2 Q19 | 발문("ADH는 세포 수준에서 어떤 기능을 하는가?")·5개 선지 원문 일치(보기 순서만 재배열: ⑤아쿠아포린→B). PDF 인쇄 정답 ⑤=카드 정답 B 일치. | pass |
| p3 | 기출 15강 37 (`기출쌍둥이`) | p.4 Q37 | 발문("콜레시스토키닌(CCK)에 대한 설명으로 옳지 않은 것은?") 원문 일치. 새 5개 선지(정답 C: 세크레틴의 산성 자극·중탄산염 작용) 및 원문 정답(① 위 활성화 촉진) 변경 안내 일치. | pass |
| p4 | 기출 15강 31 (`기출쌍둥이`) | p.4 Q31 | 발문("인체에서 심부온도가 지정온도 이하로 떨어질 때의 보상반응으로 잘못된 것은?") 원문 일치. 새 5개 선지(정답 D: 피부 혈관 확장·혈류 증가) 및 원문 정답(② 땀 분비 증가) 변경 안내 일치. | pass |
| p5 | 기출 15강 12 (`기출숫자`) | p.2 Q12 | 원문 조건("많은 물을 마실 때", 인쇄 정답 ② 낮추는, 감소, 묽은)을 탈수·체액 삼투 농도 상승 조건으로 반전한 발문·안내 일치. 반전 조건 정답 E(높이는, 증가, 진한) 일치. | pass |

## p6–p15 새 문제 텍스트 대조 (정리노트 MD 앵커)

모든 새 문제는 `original_html`에 원문 기출이 아닌 새 예상 문제임을 명시했으며, 교과서 그림·표 전재 없이 자체 SVG/표·텍스트로 구성됨.

| 문항 | 노트 앵커 (MD) | 대조 결과 | 판정 |
|---|---|---|---|
| p6 | `복습노트/1201/.assets/정리노트_1201_Animal_Nutrition.md` `#s1-villi` | 융모 SVG((가) 모세혈관망·(나) 중앙 림프관)와 포도당·아미노산(간문맥→간)/유미입자(림프관)/유미죽 구분 일치(정답 A). | pass |
| p7 | `복습노트/1203/.assets/정리노트_1203_Animal_Excretion_and_Endocrine_System.md` `#s1-waste` | 표의 (가) 요산·(나) 암모니아·(다) 요소 성질·트레이드오프·대표 동물·사람 소량 암모니아/요산 병행 배설 일치(정답 B). | pass |
| p8 | `복습노트/1201/.assets/정리노트_1201_Animal_Nutrition.md` `#s0-nutrition`, `#s0-vitamins` | 필수 영양소 정의, 리놀레산 오메가-6/알파-리놀렌산 오메가-3, 지용성/수용성 비타민, 비타민 C 가짜 유전자(서열 잔존·기능 상실) 일치(정답 C). | pass |
| p9 | `복습노트/1203/.assets/정리노트_1203_Animal_Excretion_and_Endocrine_System.md` `#s1-loop` | 헨레고리 SVG(Ⅰ~Ⅳ)와 하행지 물 유출·바닥 Ⅲ 최고 농도·상행지 Ⅳ NaCl 유출 및 속질 삼투 기울기 유지 조건 일치(정답 D). | pass |
| p10 | `복습노트/1203/.assets/정리노트_1203_Animal_Excretion_and_Endocrine_System.md` `#s3-receptors`, `#s0-appetite` | 스테로이드 내부 수용체 전사 조절(ㄱ 참), 펩타이드 막 수용체 신호전달(ㄴ 거짓), 렙틴 수용체·신호 반응 조건(ㄷ 참) 일치(정답 E). | pass |
| p11 | `복습노트/1203/.assets/정리노트_1203_Animal_Excretion_and_Endocrine_System.md` `#s3-pituitary` | ADH·옥시토신 후엽 방출, 시상하부 전엽 조절, FSH·LH 남녀 공통, TSH·ACTH·PRL·엔도르핀 기능 일치(정답 A). | pass |
| p12 | `복습노트/1201/.assets/정리노트_1201_Animal_Nutrition.md` `#s1-stomach`, `#s3-gastrin` | 주세포 펩시노겐·벽세포 염산(변성/활성화)·점액세포 보호층·G세포 가스트린 혈액 이동 및 위샘 분비 촉진 일치(정답 B). | pass |
| p13 | `복습노트/1203/.assets/정리노트_1203_Animal_Excretion_and_Endocrine_System.md` `#s3-feedback` | 정방향 도식 SVG(Ⅰ~Ⅲ, A~C)와 요오드 결핍 → 호르몬 C 감소 → 음성 되먹임 억제 약화 → TRH·TSH 증가 및 갑상샘 비대 일치(정답 C). | pass |
| p14 | `복습노트/1201/.assets/정리노트_1201_Animal_Nutrition.md` `#s2-bile`, `#s2-portal`, `#s2-colon` | 간문맥→간 우선 도달, 간 지질단백질(LDL/HDL)·글리코겐·해독, 담낭 절제 후 간 담즙 생산 지속, 대장 물·무기질 흡수·장내 세균 비타민 K 일치(정답 D). | pass |
| p15 | `복습노트/1201/.assets/정리노트_1201_Animal_Nutrition.md` `#s1-mouth`, `#s1-stomach`, `복습노트/1124/.assets/정리노트_1124_Respiratory_and_Circulatory_Systems_and_Immune_System.md` `#s2-barrier` | 침 라이소자임(세균 세포벽)·침아밀레이스(위산 변성)·위 염산/점액과 14장 비특이적 첫 번째 방어선(두 번째 방어선·적응면역 구분) 일치(정답 E). | pass |
