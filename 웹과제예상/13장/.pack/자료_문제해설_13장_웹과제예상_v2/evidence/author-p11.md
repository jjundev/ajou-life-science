# 저작 근거 p11–p15 (forecast 13장 웹과제예상 v2)

모두 새 예상문항(new/generated). 실제 기출·웹과제 원문으로 표시하지 않음. 원문 답 대조 대상 없음 → 독립 재풀이로 확인.

## 참조 파일 SHA-256
```
9f126b9b9095afa3c30aa6a7e97a5ca39e096ddb4e02e20e39d6ad03fe6e5285  /Users/hyunjun_macbook_pro/Documents/Univ/생명과학/웹과제예상/13장/.pack/v2/pack.json
f2461a7ef34bc4b69a0fd40eaca9aa6108e71ed65348b02ecd8ce7c07eb18630  /Users/hyunjun_macbook_pro/Documents/Univ/생명과학/웹과제예상/13장/.pack/v2/blueprint.md
7ee04bac3694b5be0dfc55d46a4a343efdfa0266f0ce7e9bf7c7cb2f9380506f  /Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1119/.assets/정리노트_1119_Respiratory_and_Circulatory_Systems.md
dbeb995cde256e0afc909defc0b43b3e69e9fb8be0586f255701f473528bf64d  /Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1124/.assets/정리노트_1124_Respiratory_and_Circulatory_Systems_and_Immune_System.md
86de273086b828ee72c6bbe8ca8aeb85a5b8afe8bc2be01b97ba3692023ab495  /Users/hyunjun_macbook_pro/Documents/Univ/생명과학/강의노트/13장 호흡계과 순환계.pdf
c22a5e850da87e75d2c2467265f0a0cb6c3c00ad7422ad318e7c222dd94474a1  /Users/hyunjun_macbook_pro/Documents/Univ/생명과학/교과서/생명과학_기초와_응용_2판/13장_호흡계와_순환계.pdf
```
정리노트 HTML 앵커 존재 확인: 1124 HTML의 s1-pressure, s1-pressure-supp-1, s1-pressure-supp-2 / 1119 HTML의 s1-oxygen, s1-oxygen-supp-1, s2-blood, s2-circuits (grep id=).
링크 기준 디렉터리: 입력 카드 웹과제예상/13장/복습문제_13장_웹과제예상_v2.html → ../../복습노트/... (source.json reference_steps와 동일 형식).

## 정답 대조
| 문항 | pack.json answer_key | source.json choice.answer | 독립 재풀이 | 판정 |
|---|---|---|---|---|
| p11 | E | E | E | pass |
| p12 | A | A | A | pass |
| p13 | C | C | C | pass |
| p14 | B | B | B | pass |
| p15 | D | D | D | pass |
disputed 0, 문항 결함 없음(B 공개 불필요).

## 문항별 근거
- p11 (blueprint: 표, 혈압 세 요인과 연수 조절, 노트 1124#s1-pressure, 설계 수준 3 / 블라인드 2)
  - 1124 MD 524–547행: 세 요인 표(각 행은 나머지 두 요인 같을 때), 센서→연수→박동 횟수·강도→심박출량. 547행 "수업은 '혈압이 너무 높아지면' 연수에 알린다는 계기를 말했어요. 되돌리는 방향은 위 표의 심박출량과 혈압 관계로 풀이" → 해설 recall·sum에 노트 풀이임을 명시(블라인드 참고 의견 반영).
  - 강의노트 13장 p6(13.2.5): 세 메커니즘(심박출량·혈관 수축 정도(주로 세동맥)·총 혈액량), 압력수용체→뇌간→박동 횟수·강도 조절.
  - 교과서 p.306(PDF 19쪽, 이미지 확인): "동맥혈압이 정상 수준 이하이면 더 빠르고 강하게 수축" → verify에서 반대 경우로 D 소거 근거. 높을 때 '줄임'은 이 서술의 역방향 추론임.
  - (가) 출혈=혈액량↓→혈압↓, (나) 심박출량↑→혈압↑, (다) 동맥 이완→혈압↓ → (나)뿐; 조절은 감소 → E.
- p12 (blueprint: 부신속질 에피네프린, 노트 1124#s1-pressure-supp-2, 보조 supp-1; 영감 출처 기출 13강 16이나 새 문항)
  - 1124 MD 575–600행: supp-1(강의노트 p6, 노트 표기 "수업에서는 말하지 않은 부분"): 부신속질 스트레스 반응 에피네프린·노르에피네프린 혈액 방출, 교감신경 강화. supp-2("수업에서 다루지 않았어요", 교재 p.306): 에피네프린 박동 횟수·강도 증가, 피부·장·신장 세동맥 수축, 심장·골격근·폐 세동맥 확장.
  - 교과서 p.306 이미지 직접 확인: 동일 내용(교재 용어는 '소동맥'). 강의노트 p6 텍스트 확인.
  - 해설 recall 첫 문단과 sum에 "수업에서 말하지 않은 노트 보충" 명시.
- p13 (blueprint: 그림, 원심분리 세 층, 1119#s2-blood)
  - 1119 MD 580–601행: 윗층 혈장/중간 백혈구·혈소판/아래 적혈구, 적혈구 용적률 정의, 혈장 단백질(알부민·글로불린·피브리노겐) 혈장에 녹음, 피브리노겐 응고, 철 단백질은 헤모글로빈.
  - 98.5%: 1119 s1-oxygen-supp-1(강의노트 p2 텍스트 "혈액의 O2의 98.5%는 Hb에 결합" 확인).
- p14 (blueprint: 그림, 네 방과 두 순환, 1119#s2-circuits)
  - 1119 MD 505–558행: 폐순환·체순환 경로, 동맥·정맥은 심장 기준 방향, 폐동맥 O₂ 적음·폐정맥 많음.
  - 도식 판독: (가) 바깥→우심방, (나) 우심실→바깥, (다) 바깥→좌심방, (라) 좌심실→바깥 (svg 화살표 좌표로 확인).
- p15 (blueprint: 부정형, 헤모글로빈 구조·협동 결합, 1119#s1-oxygen)
  - 1119 MD 330–416행: 폴리펩티드 4·헴 철 1·O₂ 1분자·최대 4, 포화도 정의, 협동 결합으로 S자, "S자 곡선의 원인 ~~네 결합 자리가 서로 독립적~~" 표. 98.5%는 supp-1.
  - recall에 s1-oxygen과 s1-oxygen-supp-1 두 링크.

## 화면 출처 규칙
본문·sum에 자료 위치(교재 p., 강의노트 p) 표기 없음. 수업 밖 보충(p12)과 노트 풀이(p11) 안내만 유지.
note-feedback.md: 13장 해당 판별 항목 없음.
