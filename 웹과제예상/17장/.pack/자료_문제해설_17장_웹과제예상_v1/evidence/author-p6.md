# 17장 웹과제 예상 v1 p6–p10 저작 근거

`source.json`의 p6–p10은 모두 partC 새 예상문항이다. 17강 시험 기출 0건인 점을 `pack.json`의 빈 `exam_sources`·`exam_counts`와 `blueprint.md`의 기출 처리 기록에서 확인했다. 예상 카드의 답 B, D, A, C, E를 `pack.json`의 `answer_key`, `blueprint.md`의 설계 답과 대조했다. 실제 웹과제 q03·q04·q08·q09·q10의 `observations.official_answer`는 모두 null이다. 개념 연계에는 문항별 풀이와 피드백을 사용했다. 실제 웹과제 공식 답 미확인. 저작 범위에서 자료 충돌이나 복수 정답은 발견되지 않았다.

| 문항 | 근거와 대조 | 저작 검산 |
|---|---|---|
| p6 B | 강의노트 PDF 2쪽 「개체군 성장 모형」의 `dN/dt = rN` 및 로지스트 식, 교재 388–389쪽(PDF 9–10쪽) 로지스트 모형 및 표 17.2의 `r`과 `dN/dt` 구별, 1208 HTML `#s2-growth-models`(MD 「지수 성장 모형과 로지스트 성장 모형」). STT 219행 및 q03·q08/feedback을 대조했다. q03은 평형에서의 `r`이고 q08은 다른 수치에서 전체 성장속도다. | 600/800 = 0.75, 0.20 × 0.75 = 0.15/년. 전체는 200 × 0.15 = 30마리/년. 채운 비중 1/4만큼 rmax에서 빼도 0.15/년이다. |
| p7 D | 강의노트 PDF 2쪽 「개체군 조절」에서 밀도에 따른 출생률·사망률 변화, 교재 390쪽(PDF 11쪽) 「밀도-의존 요인과 밀도-비의존 요인」에서 밀집과 개체 생존, 1208 HTML `#s2-regulation`(MD 「개체군 조절」)의 독성 노폐물 및 사망 수·사망률 대조. STT 223행과 q04/feedback을 대조했다. | 부피가 일정해 마릿수가 클수록 밀도가 높다. 높은 밀도에서만 생존율이 낮고 노폐물 제거로 회복된 결과를 함께 사용한다. 밀도 비의존 항목에 붙은 강의노트의 영문 오기는 한국어 정의 및 교재로 대조해 본문에 정확한 `density-independent`를 썼다. |
| p8 A | 강의노트 PDF 2쪽 생존곡선 II형의 일정한 사망률, 교재 384쪽(PDF 5쪽) 그림 17.4 및 II형 설명, 1208 HTML `#s1-survivorship`(MD 「개체군 통계학, 생명표와 생존곡선」)의 같은 로그 높이와 같은 비율. STT 117행 및 q09/feedback을 대조했다. q09의 발문은 III형 생활사이고, 새 문항은 두 구간의 사망 비율을 묻는다. | `source.json` 내 SVG는 1,000/100/10/1 눈금이 등간격이다. (나)의 1,000→100→10에서 900/1,000과 90/100은 모두 90%. (가)는 둘째 해, (다)는 첫해의 수직 하락이 크므로 조건에 해당하지 않는다. |
| p9 C | 강의노트 PDF 2쪽 「생활사의 진화」 및 표 17.1 안내, 교재 385–386쪽(PDF 6–7쪽) 에너지 수지와 생활사 대조(그림 17.5 포함), 1208 HTML `#s1-life-history`(MD 「생활사의 진화」 비교표). STT 149–163행과 q10/feedback에서 전형적 성숙 시기 및 자손당 돌봄을 대조했다. q10은 K 선택을 묻고 새 문항은 r 선택의 세 특징을 묻는다. | 성숙 시기가 이른 B·C·E 중 자손 수에서 B, 자손당 돌봄에서 E가 제외된다. 수업에서 다루는 전형적 경향에 적용했다. |
| p10 E | 강의노트 PDF 3쪽 생태적 지위와 코넬의 제거 실험, 교재 398–399쪽(PDF 19–20쪽) 그림 17.16–17.17의 기본·실제 지위 및 제거 결과, 1208 HTML `#s3-competition-niche`(MD 「종간 경쟁, 경쟁 배타 원리와 생태적 지위」). 교재의 양방향 제거 결과 중 이 지문에서 실제로 관찰한 방향은 아래쪽 종을 없앤 경우다. | 침수 조건이 그대로인 상태에서 (나)의 유무에 따라 (가)의 아래쪽 서식 여부가 달랐다. 아래쪽을 포함하는 기본 지위와 공존 시 위쪽의 실제 지위를 구분했다. (가) 제거에 대한 (나)의 반응은 주어진 실험으로 판단할 수 없다. |

## 참조 파일과 SHA-256

- `/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/강의노트/17장 개체군과 군집.pdf` — `e4e8375f14667313fec44371b4a7ea5d4e5f5259a61962a6796e198c91a851eb`
- `/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/교과서/생명과학_기초와_응용_2판/17장_개체군과_군집.pdf` — `b94c7ece30ad198273cbae69c95fdaf9d11844ff992adcd31998f92048425257`
- `/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1208/정리노트_1208_Populations_and_Communities.html` — `f6063fc9027572a644eba2f3eba92dded82f82252bbd52a6e3acd5fd6962d64a`
- `/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1208/.assets/정리노트_1208_Populations_and_Communities.md` — `463395431fce5eb613ba553cbfb0aa6fd4a8bea7217ab48b37f56e400a620f82`
- `/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/웹과제/17장/questions.json` — `542c6cea3e0056e7424e036396cae59b82f7c36ad9b90be22036336333a3fbc8`
- `/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/웹과제/17장/note-feedback.md` — `3a1297271ca54725deb34a2bf7321d0de838d5eb8d402c80b61cc9341dc337d4`
- `/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/웹과제예상/17장/.pack/v1/pack.json` — `e1935c82e4d2d0ffa65b72e13fcd92f7e340a79b8311445bd17f60bb067a262b`
- `/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/웹과제예상/17장/.pack/v1/blueprint.md` — `fa25d8510a65cdd4cf299e794d280b619055345c5663528da77c3958baffa4b1`
- `/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/STT/1208 생명.md` — `cbd6f317d7d354890d5d594a0b9f457a6756993d49da45ff56aa53a111a9ec99`
- `/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/.agents/skills/bio-review-pack/references/note-feedback.md` — `545dc4b54e5b25537b4811337089b7ad49bad379686e400977f7075ea182121c`
