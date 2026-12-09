# p11–p15 저작 근거

13장 웹과제 예상 v1의 새 예상문항 다섯 개(`p11`–`p15`)를 원천 자료와 대조해 재풀이하고 해설 조각을 작성했다. 최종 발문·표·인라인 SVG 도식(`p12-fig`)·보기는 `source.json`과 대조했다. 독립 검산과 build·check·브라우저 검사는 이 저작 단계 범위 밖이다.

## 읽은 파일

- 최종 문항과 카드 답: `/Users/hyunjun_macbook_pro/.gemini/antigravity/brain/50851623-1a8a-46e3-acb5-11f90632d9a3/scratch/bio-problem-explain/13장-v1/forecast-13장-웹과제예상_v1/source.json` (`p11`–`p15`).
- 설계표와 답안 키: `/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/웹과제예상/13장/.pack/v1/pack.json`, `/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/웹과제예상/13장/.pack/v1/blueprint.md`.
- 정리노트 MD 및 HTML 앵커 확인:
  - `/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1117/.assets/정리노트_1117_Nervous_and_Sensory_Systems_and_Respiratory_and_Circulatory_Systems.md` (`#s1-protection`)
  - `/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1119/.assets/정리노트_1119_Respiratory_and_Circulatory_Systems.md` (`#s3-cycle`, `#s3-pacemaker`, `#s3-vessels`)
  - `/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1124/.assets/정리노트_1124_Respiratory_and_Circulatory_Systems_and_Immune_System.md` (`#s0-fluid`, `#s1-lymph`, `#s0-venous`, `#s0-distribution`, `#s1-cholesterol`)
  - 실제 발행 정리노트 HTML 3종에서 위 앵커 `id` 존재 확인.
- 강의노트: `/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/강의노트/13장 호흡계과 순환계.pdf` (PDF 1–7쪽, 특히 5–7쪽 순환계·혈관·심장주기·정맥 환류·플라크·림프계).
- 교과서 원본: `/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/교과서/생명과학_기초와_응용_2판/13장_호흡계와_순환계.pdf` (PDF 14–20쪽 = 책 p.301–307 렌더 시각 확인).
- 실제 웹과제 피드백: `/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/웹과제/13장/note-feedback.md` (`q04`, `q09`, `q12` 관련 판별 기준 확인).

## 문항별 대조

| 카드 | 작성자 재풀이 / 카드 답 | 강의노트·정리노트 대조 | 교과서 대조 | 연결 개념 링크 |
| --- | --- | --- | --- | --- |
| p11 | B / B | `1124#s0-fluid`(단순 스타링 모형: 혈압 &gt; 삼투압 유출, 삼투압 &gt; 혈압 유입; 가상 기준 40/20/30, 단백질 부족 40/20/14, 삼투압 상승 40/20/38; 기아성 부종) 및 `1124#s1-lymph`(림프관이 빠져나간 체액을 모아 혈액으로 돌려보냄, 림프절은 면역세포 검문소). 강의노트 13장 p7 림프계·림프절 정의 대조. | PDF 17쪽(책 p.304) 혈장 단백질의 모세혈관 잔류, PDF 18쪽(책 p.305) 대량이동, PDF 19–20쪽(책 p.306–307) 림프계의 여유분 세포간질액 회수·림프절 기능(그림 13.20) 확인. | `1124#s0-fluid`, `1124#s1-lymph` |
| p12 | D / D | `1124#s0-venous`(정맥 혈압 최저, 골격근 수축으로 압력 증가, 심장 방향 기준으로 심장 쪽 판막 열림·반대쪽 닫힘, 판막은 수동 개폐, 이완 시 판막 닫혀 역류 방지). 강의노트 13장 p6 정맥 환류 메커니즘 대조. `source.json`의 `p12-fig` SVG 화살표(`M225 28 H115`)가 왼쪽을 심장 방향으로 가리키며 왼쪽이 판막 (가), 오른쪽이 판막 (나)임을 확인. | PDF 18쪽(책 p.305) 본문 및 그림 13.18(근육이완 시 판막 닫힘, 근육수축 시 심장 쪽 판막 열림·반대쪽 판막 닫힘 및 역류 방지) 확인. | `1124#s0-venous` |
| p13 | A / A | `1119#s3-cycle`(방실판막·반월판막 압력차 개폐, `심방압 < 심실압 < 동맥압` 시 두 판막 모두 닫힘, 방실판막 폐쇄=첫 심장음, 반월판막 폐쇄=두 번째 심장음) 및 `1119#s3-pacemaker`(동방결절 시작 → 심방 수축 → 방실결절 전달 지연으로 심실 채우기 완료 지원 → 푸르키네 섬유 → 심실 수축). 강의노트 13장 p5 심장주기·굴심방결절 대조. | PDF 14쪽(책 p.301) 심장주기 본문과 그림 13.13(단계 1~5, '콩' 방실판 닫힘·'닥' 반월판 닫힘), PDF 15쪽(책 p.302) 그림 13.14(굴심방결절→방실결절 지체→푸르키네 섬유) 확인. | `1119#s3-cycle`, `1119#s3-pacemaker` |
| p14 | C / C | `1124#s0-distribution`(세동맥 벽 평활근=교재 표기 민무늬근, 자율신경 영향·불수의적, 모세혈관 시작 부위 괄약근, 이완 시 혈류 증가, 모세혈관 자체에는 벽이 얇아 근육 없음), `1117#s1-protection`(일반 모세혈관 느슨한 틈 vs 뇌 모세혈관 밀착연접 혈액뇌장벽·약물 통과 제한), `1119#s3-vessels`(보충: 내피세포 한 겹·뇌 밀착연접). | PDF 16쪽(책 p.303) 본문("모세혈관벽은 단 한 겹의 내피세포층", "소동맥의 민무늬근 수축", "모세혈관 자체는 민무늬근이 없지만... 모세혈관전 괄약근") 및 그림 13.15('평활근' 표기), PDF 17쪽(책 p.304) 그림 13.16(이완/수축 혈류) 및 뇌 모세혈관 내피세포의 단단한 접착 확인. | `1124#s0-distribution`, `1117#s1-protection` |
| p15 | E / E | `1124#s1-cholesterol`(콜레스테롤 간 합성·세포막 성분·스테로이드 호르몬 재료, 지질단백질 이동, LDL 세포 공급·낮을수록 바람직, HDL 간 수거·높을수록 바람직, HDL 대 LDL 비율 중요, 면역세포 공격·염증·플라크 형성, 허혈성 뇌졸중·심근경색). 강의노트 13장 p6 죽상경화판·심근경색·뇌졸중 대조. | PDF 18–19쪽(책 p.305–306) 죽상경화판(플라크, 그림 13.19)·심근경색·뇌졸중(중풍) 확인. LDL/HDL 방향 및 간 합성·면역세포 염증 설명은 `1124#s1-cholesterol` 수업 본문 근거 확인. | `1124#s1-cholesterol` |

## 점검 결과

- 다섯 문항(`p11`–`p15`) 모두 작성자 재풀이 답이 `source.json`·`pack.json`·`blueprint.md`의 정답 키(`B, D, A, C, E`)와 일치했다.
- 모두 새 예상문항이므로 기출 인쇄 답 대조 대상은 없다.
- 문항 결함, 자료 충돌, 금지어(`pack.json` `forbidden`) 사용, 해설 본문 내 자료 위치 출처 표시는 확인되지 않았다.
