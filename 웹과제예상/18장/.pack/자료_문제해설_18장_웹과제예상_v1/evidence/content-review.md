# 18장 웹과제 예상 v1 해설 내용 검토

- 검토한 조립본은 `stage/2e59a710788641c3ac8aedf4fff219b1`이며 조각 입력 해시는 `1a20ec7b949b3a5e7feb15d3817c457818f9e5a1ef115624e31544141baf5355`이다.
- HTML SHA-256 `9e8e9070b0b6f3749d7a5eafd05670aa7badadc541b44c0ee27e3f01fca26c1c`, MD SHA-256 `2bfa138e3a09e2524d58ce8b4a234c89d948fa59917bf1c5bd09de6488a2030b`
- 15문항의 추출 원문 A–E, 조각, 조립 HTML과 MD를 짝지어 확인했다. 강의 PDF 1–2쪽과 1210 정리노트의 해당 개념을 대조하고, 명시 자료가 있는 경우 웹과제 q01–q09 또는 교재 그림을 참고했다.
- 1회 재검토에서 p2의 MD 표 단위가 문제 이해 문장에 정확히 옮겨졌고 p12 B가 산소 저장 주장과 시점을 모두 판정함을 확인했다. 그 외 13문항의 HTML 문항 절·MD 문항 절·저작 조각 및 참조 파일은 최초 검토와 일치한다.
- 기출 18강 합본 없음. 웹과제 문항의 공식 답은 확인되지 않아 원문의 판별 기준만 비교했다. 예상문항 자체 정답은 카드·설계표·정답키 및 아래 풀이가 일치한다.

## 참조 파일

- `/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html` SHA-256 `627bd41c7e029dede73b9a91294959aaeff8ec1b66ae246b0b8283ed0aca9e35`
- `/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/웹과제예상/18장/.pack/v1/pack.json` SHA-256 `b816d6ca6eaf634b4ef42d770696ff385d875860684c9de40fc595c49655b6d4`
- `/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/웹과제예상/18장/.pack/v1/blueprint.md` SHA-256 `99244fe4e10316c95e977a1e1d82cc7b100fb2d775e1bb066a7f380fbaa8b7bf`
- `/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/웹과제/18장/questions.json` SHA-256 `a02eea97b68fd1abea674436e3b13d8afb41529e4a406ce4db2ef9ab37f261a5`
- `/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/강의노트/18장 생태계와 기후변화.pdf` SHA-256 `95995772a7c8cd422e6ea647204e0b27713a6cf17b240d16b728035b90f34e32`
- `/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/교과서/생명과학_기초와_응용_2판/18장_생태계와_기후_변화.pdf` SHA-256 `23a3bbdfd9ef5ad93b250dd174126627ae2217598740700d48dfad073da0f158`

<a id="p1-main"></a>

## p1:main · C · pass

- 판단 기준과 개념 앵커 · 같은 면적·기간의 총 = 순 + 생산자 호흡량. 생산량과 시작 순간 저장량을 가른다. [s0-productivity](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s0-productivity)
- 검산·요약 대조 · 70 + 30 = 100에서 생산자 호흡 30을 빼 70을 복원한다.

| 문항/소문항 | 선지 | 실제 주장 | 적용 기준 | 적용 결과와 판정 | 근거 위치 |
|---|---|---|---|---|---|
| p1:main | A | 초식동물이 풀을 먹어 얻은 에너지 | 호흡에 쓴 주체와 에너지 이동 | 초식자가 섭식해 얻은 에너지는 소비자로 이동한 몫이다. 생산자의 호흡 비용이 아니어서 제외한다. | 정리노트 [s0-productivity](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s0-productivity), 강의 PDF 1쪽, 웹 q01 |
| p1:main | B | 풀에 흡수되지 않고 지나간 빛에너지 | 광합성으로 전환된 몫의 범위 | 지나간 빛은 애초에 화학에너지로 고정되지 않았다. 총생산량에 포함되지 않아 제외한다. | 정리노트 [s0-productivity](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s0-productivity), 강의 PDF 1쪽, 웹 q01 |
| p1:main | C | 풀이 자신의 세포 호흡에 쓴 에너지 | 순생산을 계산할 때 뺀 항목 | 생산자인 풀이 자기 호흡에 쓴 몫이다. 같은 면적·기간의 순생산량에 다시 더하므로 선택한다. | 정리노트 [s0-productivity](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s0-productivity), 강의 PDF 1쪽, 웹 q01 |
| p1:main | D | 분해자가 낙엽을 분해하며 세포 호흡에 쓴 에너지 | 호흡에 쓴 주체 | 분해자 자신의 호흡이다. 풀의 총량과 순량 간 차이에는 들어가지 않아 제외한다. | 정리노트 [s0-productivity](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s0-productivity), 강의 PDF 1쪽, 웹 q01 |
| p1:main | E | 조사 시작 시점에 살아 있던 풀에 저장된 에너지 | 기간 동안의 고정량과 시작 시점의 저장량 | 조사 시작 시점의 저장량에는 과거에 고정된 몫도 있다. 올해 총량을 복원할 호흡 항목이 아니어서 제외한다. | 정리노트 [s0-productivity](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s0-productivity), 강의 PDF 1쪽, 웹 q01 |

<a id="p2-main"></a>

## p2:main · E · pass

- 판단 기준과 개념 앵커 · 동일 기간·면적의 총량에서 각 식물 호흡량을 빼고, 증가량을 기준인 A의 순생산량으로 나눈다. [s0-productivity](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s0-productivity)
- 검산·요약 대조 · 800 − 200 = 600, 1,000 − 280 = 720. 총량 차이 200에서 호흡량 차이 80을 빼도 순량 차이 120이다. 원 HTML과 조립 HTML은 표 caption을 유지한다. MD의 문제 이해 구역과 조립 HTML에도 ‘연간 기록(kcal/m²)’와 1 m²·1년의 뜻이 적혀 있어 표의 수치 단위를 바로 복원할 수 있다.

| 문항/소문항 | 선지 | 실제 주장 | 적용 기준 | 적용 결과와 판정 | 근거 위치 |
|---|---|---|---|---|---|
| p2:main | A | 약 16.7% | 기준 초지의 순생산량은 A | 120 ÷ 720 ≈ 16.7%는 B를 분모로 쓴 값이다. A보다 B가 얼마나 많은지에는 부적합하다. | 정리노트 [s0-productivity](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s0-productivity), 강의 PDF 1쪽, 웹 q04, 원 카드 표 |
| p2:main | B | 25% | 총생산에서 호흡을 차감 | 200 ÷ 800 = 25%는 총생산량의 증가율이다. 순생산량 기준에 부적합하다. | 정리노트 [s0-productivity](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s0-productivity), 강의 PDF 1쪽, 웹 q04, 원 카드 표 |
| p2:main | C | 40% | 비교할 대상은 순생산량 | 80 ÷ 200 = 40%는 호흡량의 증가율이다. 순생산량 기준에 부적합하다. | 정리노트 [s0-productivity](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s0-productivity), 강의 PDF 1쪽, 웹 q04, 원 카드 표 |
| p2:main | D | 120% | 증가율은 기준량을 넘는 부분의 비율 | 720 ÷ 600을 백분율로 쓰면 120%다. 기준 몫 100%를 포함한 상대량이어서 제외한다. | 정리노트 [s0-productivity](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s0-productivity), 강의 PDF 1쪽, 웹 q04, 원 카드 표 |
| p2:main | E | 20% | 순생산량 차이 ÷ A의 순생산량 | 120 ÷ 600 = 0.20 = 20%다. 질문의 순생산 증가율에 맞아 선택한다. | 정리노트 [s0-productivity](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s0-productivity), 강의 PDF 1쪽, 웹 q04, 원 카드 표 |

<a id="p3-main"></a>

## p3:main · A · pass

- 판단 기준과 개념 앵커 · 먹히는 단계의 순생산성을 분모, 그다음 먹는 단계의 순생산성을 분자로 하며 같은 단위를 쓴다. [s1-efficiency](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s1-efficiency)
- 검산·요약 대조 · 초식자 100과 육식자 10의 예에서 10%가 나오는 방향을 확인한다.

| 문항/소문항 | 선지 | 실제 주장 | 적용 기준 | 적용 결과와 판정 | 근거 위치 |
|---|---|---|---|---|---|
| p3:main | A | 육식자의 순생산성 ÷ 초식자의 순생산성 × 100 | 다음 단계 ÷ 앞 단계 | 먹는 육식자가 분자이고 먹히는 초식자가 분모다. 두 순생산성의 비로 선택한다. | 정리노트 [s1-efficiency](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s1-efficiency), 강의 PDF 1쪽, 웹 q03 |
| p3:main | B | 초식자의 순생산성 ÷ 육식자의 순생산성 × 100 | 분자·분모가 가리키는 영양단계 | 앞 단계가 분자에 와 출발과 도착을 뒤집으므로 제외한다. | 정리노트 [s1-efficiency](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s1-efficiency), 강의 PDF 1쪽, 웹 q03 |
| p3:main | C | (초식자의 순생산성 − 육식자의 순생산성) ÷ 초식자의 순생산성 × 100 | 다음 단계로 넘어간 몫과 남지 않은 몫 | 분자의 차이는 육식자의 순생산성에 해당하지 않는 몫이다. 전달률의 여집합이므로 제외한다. | 정리노트 [s1-efficiency](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s1-efficiency), 강의 PDF 1쪽, 웹 q03 |
| p3:main | D | 육식자의 순생산성 ÷ (초식자의 순생산성 + 육식자의 순생산성) × 100 | 출발량은 앞 단계의 순생산성 | 분모가 두 단계의 합이다. 두 값의 합 중 육식자 몫이며 전달률에는 부적합하다. | 정리노트 [s1-efficiency](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s1-efficiency), 강의 PDF 1쪽, 웹 q03 |
| p3:main | E | 육식자의 순생산성 ÷ 육식자의 단위 시간당 에너지 동화량 × 100 | 인접 영양단계의 순생산성을 비교 | 육식자 자체 동화량은 소비자 내부의 출발량이다. 앞 단계 초식자 순생산성으로 바꿔야 하므로 제외한다. | 정리노트 [s1-efficiency](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s1-efficiency), 강의 PDF 1쪽, 웹 q03 |

<a id="p4-main"></a>

## p4:main · D · pass

- 판단 기준과 개념 앵커 · 동일 조직 질량당 농도로 비교하고, 먹이에 남은 DDT의 반복 유입과 체내 잔류를 찾는다. [s2-biomagnification](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s2-biomagnification)
- 검산·요약 대조 · 교재 그림 a의 소형 어류 0.5 ppm과 대형 어류 2 ppm을 직접 확인했다. 두 농도의 4배 차이는 문제와 별도 사례다.

| 문항/소문항 | 선지 | 실제 주장 | 적용 기준 | 적용 결과와 판정 | 근거 위치 |
|---|---|---|---|---|---|
| p4:main | A | 큰 물고기는 몸 전체에 DDT를 더 많이 담을 수 있으므로 조직의 농도도 높아져요. | 전체 양 ÷ 조직 질량으로 본 농도 | 몸집 때문에 전체 양이 커져도 조직 질량당 양이 늘었다는 뜻은 아니다. 몸집만으로 농축을 설명할 수 없어 제외한다. | 정리노트 [s2-biomagnification](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s2-biomagnification), 강의 PDF 2쪽, 웹 q05, 교재 p.422 그림 a PDF 11쪽 |
| p4:main | B | 작은 물고기가 배출한 DDT가 물에 녹아 주로 주변 물에서 큰 물고기의 몸으로 들어와요. | 포식자가 DDT를 얻는 주된 경로 | 물에서 직접 들어온다는 설명은 먹이 조직에 남은 DDT가 섭식으로 옮겨 가는 지문의 생물농축 경로와 다르므로 제외한다. | 정리노트 [s2-biomagnification](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s2-biomagnification), 강의 PDF 2쪽, 웹 q05, 교재 p.422 그림 a PDF 11쪽 |
| p4:main | C | 먹이에 있던 에너지와 DDT가 모두 빠짐없이 큰 물고기의 조직에 저장돼요. | 에너지 손실과 물질 잔류의 구별 | 섭식 에너지는 호흡 등에 쓰여 일부만 남고, DDT도 전량 저장을 전제할 필요 없이 분해·배출이 느려 쌓인다. ‘모두’가 틀려 제외한다. | 정리노트 [s2-biomagnification](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s2-biomagnification), 강의 PDF 2쪽, 웹 q05, 교재 p.422 그림 a PDF 11쪽 |
| p4:main | D | 작은 물고기 여러 마리에서 들어온 DDT가 큰 물고기 몸에서 잘 분해되거나 배출되지 않아 쌓여요. | 반복 섭식과 낮은 제거 속도 | 여러 작은 물고기에 남던 DDT가 반복 유입돼 큰 물고기 몸에 남는다. 농도차의 먹이 경로를 제시하므로 선택한다. | 정리노트 [s2-biomagnification](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s2-biomagnification), 강의 PDF 2쪽, 웹 q05, 교재 p.422 그림 a PDF 11쪽 |
| p4:main | E | 큰 물고기의 몸속 DDT 양이 그대로인 상태에서 조직 질량이 늘어 농도가 높아져요. | 양 고정 상태에서 농도 분모의 변화 | DDT 양은 그대로이고 조직 질량만 늘면 단위 질량당 농도가 낮아져 제외한다. | 정리노트 [s2-biomagnification](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s2-biomagnification), 강의 PDF 2쪽, 웹 q05, 교재 p.422 그림 a PDF 11쪽 |

<a id="p5-main"></a>

## p5:main · B · pass

- 판단 기준과 개념 앵커 · 전체 하루 섭식량 = 개체 수 × 마리당 섭식량. 다른 먹이의 직접 효과를 배제하고 포식 변화만 한 단계씩 추적한다. [s2-trophic-cascade](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s2-trophic-cascade)
- 검산·요약 대조 · 2 × 1/3 = 2/3. 예를 들어 하루 6 × 3 = 18마리에서 12 × 1 = 12마리로 줄고 개구리 증가 → 메뚜기 감소 → 풀 증가로 이어진다.

| 문항/소문항 | 선지 | 실제 주장 | 적용 기준 | 적용 결과와 판정 | 근거 위치 |
|---|---|---|---|---|---|
| p5:main | A | 개구리 증가, 메뚜기 감소, 풀 감소 | 메뚜기 감소 시 풀이 받는 섭식 압력 | 개구리·메뚜기 방향은 맞지만, 메뚜기가 줄면 풀은 덜 먹혀 늘어난다. 풀 감소가 틀려 제외한다. | 정리노트 [s2-trophic-cascade](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s2-trophic-cascade), 강의 PDF 2쪽, 웹 q09 |
| p5:main | B | 개구리 증가, 메뚜기 감소, 풀 증가 | 전체 개구리 포식량과 각 먹이 관계 | 포식량 감소로 개구리가 늘고, 메뚜기는 더 먹혀 줄며, 풀은 덜 먹혀 늘어난다. 세 방향이 모두 맞아 선택한다. | 정리노트 [s2-trophic-cascade](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s2-trophic-cascade), 강의 PDF 2쪽, 웹 q09 |
| p5:main | C | 개구리 증가, 메뚜기 증가, 풀 감소 | 개구리 증가가 메뚜기에게 미치는 방향 | 개구리가 늘면 개구리의 먹이인 메뚜기의 포식 압력이 커진다. 메뚜기 증가가 틀려 제외한다. | 정리노트 [s2-trophic-cascade](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s2-trophic-cascade), 강의 PDF 2쪽, 웹 q09 |
| p5:main | D | 개구리 감소, 메뚜기 증가, 풀 감소 | 뱀 수가 아니라 전체 개구리 포식량 | 뱀은 늘었지만 전체 개구리 섭식량이 2/3로 줄었으므로 개구리 감소부터 성립하지 않아 제외한다. | 정리노트 [s2-trophic-cascade](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s2-trophic-cascade), 강의 PDF 2쪽, 웹 q09 |
| p5:main | E | 개구리 감소, 메뚜기 감소, 풀 증가 | 첫 방향과 인접한 두 방향의 일관성 | 개구리는 증가한다. 만일 감소해도 먹이 메뚜기는 줄지 않고 늘 것으로 추론하므로 이 조합은 부적합하다. | 정리노트 [s2-trophic-cascade](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s2-trophic-cascade), 강의 PDF 2쪽, 웹 q09 |

<a id="p6-main"></a>

## p6:main · D · pass

- 판단 기준과 개념 앵커 · 화살표의 시작점이 살아 있는 생산자 조직인지 죽거나 남겨진 유기물인지 구별한다. [s0-energy-input](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s0-energy-input)
- 검산·요약 대조 · 첫 먹이만 뽑아 보면 낙엽만 죽은 조직이다. 뒤에서 새가 먹어도 시작점은 바뀌지 않는다.

| 문항/소문항 | 선지 | 실제 주장 | 적용 기준 | 적용 결과와 판정 | 근거 위치 |
|---|---|---|---|---|---|
| p6:main | A | 나무에 달린 어린 잎 → 애벌레 → 작은 새 | 첫 먹이의 생존 상태 | 나무에 달린 어린 잎은 살아 있는 생산자 조직이다. 초식으로 시작하므로 부적합하다. | 정리노트 [s0-energy-input](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s0-energy-input), 강의 PDF 1쪽 |
| p6:main | B | 자라는 풀잎 → 메뚜기 → 개구리 | 첫 먹이의 생존 상태 | 자라는 풀잎을 메뚜기가 먹는다. 살아 있는 생산자 조직이 시작점이어서 부적합하다. | 정리노트 [s0-energy-input](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s0-energy-input), 강의 PDF 1쪽 |
| p6:main | C | 연못에서 자라는 조류 → 물벼룩 → 작은 물고기 | 수중 첫 생산자의 생존 상태 | 자라는 조류는 물의 생산자이며 살아 있다. 물벼룩이 조류를 먹는 것은 초식으로 시작하므로 부적합하다. | 정리노트 [s0-energy-input](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s0-energy-input), 강의 PDF 1쪽 |
| p6:main | D | 숲 바닥에 쌓인 낙엽 → 지렁이 → 새 | 낙엽의 상태와 전달 방향 | 숲 바닥에 쌓인 낙엽은 식물 잔해다. 낙엽에서 지렁이로 이어지는 경로가 조건에 맞아 선택한다. | 정리노트 [s0-energy-input](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s0-energy-input), 강의 PDF 1쪽 |
| p6:main | E | 자라는 풀의 뿌리 → 딱정벌레 유충 → 두더지 | 생장 중인 뿌리의 상태 | 땅에 있어도 자라는 풀뿌리는 살아 있는 생산자 조직이다. 잔해에서 시작하지 않으므로 제외한다. | 정리노트 [s0-energy-input](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s0-energy-input), 강의 PDF 1쪽 |

<a id="p7-main"></a>

## p7:main · A · pass

- 판단 기준과 개념 앵커 · 같은 출발 조건과 조절 변인에서 영양소 하나를 넣은 결과를 무첨가 병과 비교한다. [s0-productivity](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s0-productivity)
- 검산·요약 대조 · 반응 병을 먼저 골라 처리표를 대조하면 철만 다르다. 비교한 조건 안의 제한 요인이라는 범위를 유지한다.

| 문항/소문항 | 선지 | 실제 주장 | 적용 기준 | 적용 결과와 판정 | 근거 위치 |
|---|---|---|---|---|---|
| p7:main | A | 원래 물에서 철 부족이 조류의 생장을 제한했어요. | 한 영양소만 늘린 처리의 성장 반응 | 철 처리 병에서만 대조보다 생장이 빨라져 실험 조건에서 원래 철 부족이 생장을 제한했다는 해석을 뒷받침한다. | 정리노트 [s0-productivity](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s0-productivity), 강의 PDF 1쪽, 카드 실험 조건 |
| p7:main | B | 원래 물에서 질소 부족이 조류의 생장을 제한했어요. | 질소 병과 대조의 성장 비교 | 질소 단독 처리에서 향상이 없으므로 질소 부족을 제한 원인으로 직접 지지하지 않는다. 다른 환경에 대한 일반화는 하지 않는다. | 정리노트 [s0-productivity](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s0-productivity), 강의 PDF 1쪽, 카드 실험 조건 |
| p7:main | C | 원래 물에서 인 부족이 조류의 생장을 제한했어요. | 인 병과 대조의 성장 비교 | 인 단독 처리에서 향상이 없으므로 인 부족을 제한 원인으로 직접 지지하지 않는다. | 정리노트 [s0-productivity](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s0-productivity), 강의 PDF 1쪽, 카드 실험 조건 |
| p7:main | D | 철을 넣은 병에서 빛이 강해져 조류가 더 빨리 자랐어요. | 빛은 통제된 요인 | 모든 병에서 빛이 같으므로 철 처리 병만 빛이 강해졌다는 설명은 틀리다. | 정리노트 [s0-productivity](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s0-productivity), 강의 PDF 1쪽, 카드 실험 조건 |
| p7:main | E | 철을 넣은 병에서 수온이 높아져 조류가 더 빨리 자랐어요. | 수온은 통제된 요인 | 모든 병에서 수온이 같으므로 철 처리 병만 수온이 올랐다는 설명은 틀리다. | 정리노트 [s0-productivity](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s0-productivity), 강의 PDF 1쪽, 카드 실험 조건 |

<a id="p8-main"></a>

## p8:main · E · pass

- 판단 기준과 개념 앵커 · 그날의 g/m²는 순간량이다. 소비자 막대가 더 긴 해역을 찾고 생산자의 재생과 소모를 연결한다. [s1-pyramids](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s1-pyramids)
- 검산·요약 대조 · 소비자 − 생산자는 가에서 3 − 6 = −3, 나에서 5 − 2 = +3 g/m²다. 나에서 생산자 회전율이 높을 수 있음을 확인한다.

| 문항/소문항 | 선지 | 실제 주장 | 적용 기준 | 적용 결과와 판정 | 근거 위치 |
|---|---|---|---|---|---|
| p8:main | A | 해역 가. 식물성 플랑크톤이 빠르게 증식하고 새로 생긴 개체가 곧바로 먹혀요. | 소비자와 생산자 건중량의 대소 | 빠른 증식과 섭식은 가능한 과정이지만, 가의 소비자 3은 생산자 6보다 작으므로 해역이 틀리다. | 정리노트 [s1-pyramids](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s1-pyramids), 강의 PDF 1쪽, 카드와 stage SVG 막대 |
| p8:main | B | 해역 나. 소비자가 거의 먹지 않고 식물성 플랑크톤이 빠르게 쌓여요. | 소비가 적을 때 생산자의 순간 축적 방향 | 해역 나는 맞지만 빠르게 쌓이는 생산자는 순간 건중량을 늘리는 방향이다. 소비자가 상대적으로 더 무거운 상태를 설명하는 기전이 아니다. | 정리노트 [s1-pyramids](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s1-pyramids), 강의 PDF 1쪽, 카드와 stage SVG 막대 |
| p8:main | C | 해역 가. 생산자에서 소비자로 전달되는 에너지의 비율이 100%를 넘어요. | 막대 판독과 전달 에너지의 손실 | 해역 가는 역전되지 않았다. g/m² 순간량에서 에너지 전달률을 읽을 수도 없으며 100% 초과 전달을 원인으로 삼을 수 없다. | 정리노트 [s1-pyramids](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s1-pyramids), 강의 PDF 1쪽, 카드와 stage SVG 막대 |
| p8:main | D | 해역 나. 식물성 플랑크톤의 1년 순생산량이 동물성 플랑크톤보다 많으면 이런 모양이 정해져요. | 누적 생산량과 순간 재고의 차이 | 해역 나는 맞다. 연간 순생산량이 더 크더라도 섭식 등이 달라질 수 있어 그날의 막대 순서가 결정되지는 않는다. | 정리노트 [s1-pyramids](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s1-pyramids), 강의 PDF 1쪽, 카드와 stage SVG 막대 |
| p8:main | E | 해역 나. 식물성 플랑크톤이 빠르게 증식하고 새로 생긴 개체가 곧바로 먹혀요. | 역전 해역과 높은 생산자 회전율 | 나에서 소비자 5가 생산자 2보다 크다. 생산자가 빠르게 늘고 빠르게 먹히는 과정은 그날의 작은 생산자 건중량을 설명할 수 있다. | 정리노트 [s1-pyramids](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s1-pyramids), 강의 PDF 1쪽, 카드와 stage SVG 막대 |

<a id="p9-main"></a>

## p9:main · B · pass

- 판단 기준과 개념 앵커 · 식물 순생산성으로 출발해, 구간마다 앞 단계 순생산성에 그 구간의 주어진 효율을 곱한다. [s0-productivity](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s0-productivity), [s1-efficiency](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s1-efficiency)
- 검산·요약 대조 · 1,500 − 300 = 1,200. 전체 비율 0.20 × 0.15 = 0.03과 해설의 36 ÷ 1,200 = 0.03을 대조한다.

| 문항/소문항 | 선지 | 실제 주장 | 적용 기준 | 적용 결과와 판정 | 근거 위치 |
|---|---|---|---|---|---|
| p9:main | A | 12 kcal/m²/년 | 문제의 구간별 효율 적용 | 1,200 × 0.10 × 0.10 = 12로 평균만 적용했다. 주어진 20%, 15%를 안 써 틀리다. | 정리노트 [s0-productivity](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s0-productivity), [s1-efficiency](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s1-efficiency), 강의 PDF 1쪽, 웹 q02·q03 |
| p9:main | B | 36 kcal/m²/년 | 순생산에서 두 번 전달 | 1,200 × 0.20 = 240, 240 × 0.15 = 36 kcal/m²/년. 육식자 순생산성과 일치해 선택한다. | 정리노트 [s0-productivity](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s0-productivity), [s1-efficiency](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s1-efficiency), 강의 PDF 1쪽, 웹 q02·q03 |
| p9:main | C | 45 kcal/m²/년 | 계산 출발점은 식물 순생산성 | 1,500 × 0.20 × 0.15는 45다. 식물이 호흡한 몫을 차감하지 않아 틀리다. | 정리노트 [s0-productivity](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s0-productivity), [s1-efficiency](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s1-efficiency), 강의 PDF 1쪽, 웹 q02·q03 |
| p9:main | D | 180 kcal/m²/년 | 15% 구간의 이전 영양단계 | 1,200 × 0.15 = 180은 식물에서 육식자 구간을 한 번에 적용했다. 분모가 초식자 순생산성이 되어야 하므로 틀리다. | 정리노트 [s0-productivity](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s0-productivity), [s1-efficiency](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s1-efficiency), 강의 PDF 1쪽, 웹 q02·q03 |
| p9:main | E | 240 kcal/m²/년 | 첫 구간과 둘째 구간의 구분 | 1,200 × 0.20 = 240은 초식자의 값이다. 육식자로의 15% 전달까지 반영하지 않아 틀리다. | 정리노트 [s0-productivity](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s0-productivity), [s1-efficiency](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s1-efficiency), 강의 PDF 1쪽, 웹 q02·q03 |

<a id="p10-main"></a>

## p10:main · C · pass

- 판단 기준과 개념 앵커 · 동일 곡물에서 가축의 호흡·배설·저장 몫을 구별한다. 식품으로 얻는 양을 비교하고 틀린 보기를 찾는다. [s1-efficiency](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s1-efficiency)
- 검산·요약 대조 · 가축에 남은 몫과 빠진 몫으로 에너지 예산을 나누면 저장분은 전체보다 작다. C만 옳지 않다.

| 문항/소문항 | 선지 | 실제 주장 | 적용 기준 | 적용 결과와 판정 | 근거 위치 |
|---|---|---|---|---|---|
| p10:main | A | 경로 2에서 사람은 경로 1보다 한 단계 높은 영양단계의 생물을 먹어요. | 생산자와 1차 소비자의 단계 | 사람이 곡물을 먹을 때는 생산자, 가축의 고기를 먹을 때는 1차 소비자를 먹는다. 참이므로 제외한다. | 정리노트 [s1-efficiency](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s1-efficiency), 강의 PDF 1쪽, 웹 q02 |
| p10:main | B | 경로 2에서는 가축이 곡물에서 얻은 에너지 일부를 세포 호흡에 써요. | 가축의 호흡 비용 | 가축은 곡물에서 얻은 에너지를 일부 자기 세포 호흡에 쓴다. 참이므로 제외한다. | 정리노트 [s1-efficiency](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s1-efficiency), 강의 PDF 1쪽, 웹 q02 |
| p10:main | C | 경로 2에서는 가축에게 먹인 곡물의 에너지보다 더 많은 에너지가 가축의 새 생물량에 저장돼요. | 새 조직의 저장량에 대한 상한 | 곡물이 유일한 에너지원이고 호흡·배설 비용이 있으므로 새 생물량이 원래 곡물보다 많은 에너지를 저장할 수 없다. 거짓이므로 선택한다. | 정리노트 [s1-efficiency](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s1-efficiency), 강의 PDF 1쪽, 웹 q02 |
| p10:main | D | 사람이 식품으로 얻을 수 있는 에너지 총량은 경로 1에서 더 커요. | 직접 경로와 가축을 거치는 경로의 총량 | 같은 곡물 양에서 조리·수확 손실을 무시하면 직접 경로에는 가축에 드는 에너지 비용이 없다. 참이므로 제외한다. | 정리노트 [s1-efficiency](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s1-efficiency), 강의 PDF 1쪽, 웹 q02 |
| p10:main | E | 경로 2에서 가축의 몸에 새로 저장된 에너지 중 일부가 고기와 함께 사람에게 전달돼요. | 가축에 저장된 것 중 사람이 먹는 부분 | 가축의 새 조직 중 고기에 담긴 일부 에너지는 사람을 향해 전달된다. 참이므로 제외한다. | 정리노트 [s1-efficiency](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s1-efficiency), 강의 PDF 1쪽, 웹 q02 |

<a id="p11-main"></a>

## p11:main · B · pass

- 판단 기준과 개념 앵커 · 포식 효과가 직접 먹이를 지나 그 먹이가 소비하는 종에도 닿는지 확인한다. [s2-trophic-cascade](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s2-trophic-cascade)
- 검산·요약 대조 · 플랑크톤에서 물벼룩을 거쳐 물고기까지 되짚었을 때 서로 잇닿은 두 섭식 관계를 확인한다. 웹 q07의 자료별 단계 표현 차이는 이 사례의 판정을 바꾸지 않는다.

| 문항/소문항 | 선지 | 실제 주장 | 적용 기준 | 적용 결과와 판정 | 근거 위치 |
|---|---|---|---|---|---|
| p11:main | A | 생물농축 | 물질 농도와 개체수의 구별 | 특정 물질의 조직 농도를 비교하지 않는다. 생물농축에 부적합하다. | 정리노트 [s2-trophic-cascade](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s2-trophic-cascade), 강의 PDF 2쪽, 웹 q07, s2-biomagnification·s3-biogeochemical·s0-energy-input |
| p11:main | B | 영양단계 연쇄조절 | 직접 먹이 다음까지 전달되는 포식 변화 | 물고기 감소로 물벼룩이 늘고, 물벼룩의 섭식으로 식물성 플랑크톤이 줄어든다. 영양단계 연쇄조절이므로 선택한다. | 정리노트 [s2-trophic-cascade](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s2-trophic-cascade), 강의 PDF 2쪽, 웹 q07, s2-biomagnification·s3-biogeochemical·s0-energy-input |
| p11:main | C | 부영양화 | 영양소 유입과 조류의 반응 | 영양소 과잉으로 조류가 는다고 제시한 것이 아니다. 플랑크톤 감소를 일으킨 요인이 물벼룩 섭식이어서 부적합하다. | 정리노트 [s2-trophic-cascade](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s2-trophic-cascade), 강의 PDF 2쪽, 웹 q07, s2-biomagnification·s3-biogeochemical·s0-energy-input |
| p11:main | D | 생지화학적 순환 | 원소가 이동하고 재사용되는지 | 사례가 추적하는 것은 생물의 개체수와 섭식이다. 생물과 비생물 환경 사이의 원소 순환과는 다르다. | 정리노트 [s2-trophic-cascade](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s2-trophic-cascade), 강의 PDF 2쪽, 웹 q07, s2-biomagnification·s3-biogeochemical·s0-energy-input |
| p11:main | E | 유기물 잔해 먹이그물 | 먹이 경로의 출발점이 잔해인지 | 사례의 식물성 플랑크톤과 물벼룩은 각각 살아 있는 먹이다. 사체나 배설물에서 시작하는 경로가 아니므로 부적합하다. | 정리노트 [s2-trophic-cascade](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s2-trophic-cascade), 강의 PDF 2쪽, 웹 q07, s2-biomagnification·s3-biogeochemical·s0-energy-input |

<a id="p12-main"></a>

## p12:main · E · pass

- 판단 기준과 개념 앵커 · 조류가 죽은 뒤, 실제로 용존 산소를 소비하는 살아 있는 주체와 과정을 찾는다. [s2-trophic-cascade](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s2-trophic-cascade)
- 검산·요약 대조 · 두 조건 ‘조류 사멸 뒤’와 ‘용존 산소 소비’를 함께 적용하면 E만 남는다. 해결한 B의 해설도 산소 저장 주장의 오류와 급감 시점을 각각 설명한다.

| 문항/소문항 | 선지 | 실제 주장 | 적용 기준 | 적용 결과와 판정 | 근거 위치 |
|---|---|---|---|---|---|
| p12:main | A | 살아 있는 조류가 광합성을 하면서 용존 산소를 사용했어요. | 광합성과 산소를 쓰는 호흡의 구별 | 광합성 조류가 빛을 이용할 때 광합성은 산소를 내놓는다. 사체가 생긴 뒤 산소 소비를 설명하지 못한다. | 정리노트 [s2-trophic-cascade](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s2-trophic-cascade), 1210 정리노트 사체 분해 절, 강의 PDF 1쪽의 광합성·호흡 구분 |
| p12:main | B | 살아 있는 조류가 인과 질소를 흡수하면서 용존 산소를 유기물에 저장했어요. | 살아 있는 조류의 영양소 흡수와 산소 소비의 구별 | 인·질소가 흡수돼도 물에 녹은 산소 분자를 유기물에 저장하는 과정이 되는 것은 아니다. 성장기의 영양소 흡수 시점 역시 산소가 급감한 조류 사멸 후와 다르므로 제외한다. | 정리노트 [s2-trophic-cascade](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s2-trophic-cascade), 1210 정리노트 사체 분해 절, 강의 PDF 1쪽의 광합성·호흡 구분 |
| p12:main | C | 죽은 조류가 살아 있을 때보다 더 활발하게 세포 호흡을 했어요. | 세포 호흡을 할 수 있는 주체 | 죽은 조류가 사체 상태에서 더 활발하게 호흡할 수는 없다. 살아 있는 분해 미생물의 호흡을 구분하므로 제외한다. | 정리노트 [s2-trophic-cascade](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s2-trophic-cascade), 1210 정리노트 사체 분해 절, 강의 PDF 1쪽의 광합성·호흡 구분 |
| p12:main | D | 죽은 조류가 가라앉으면서 물속 산소도 함께 호수 바닥으로 옮겼어요. | 물질의 위치 이동과 산소 분자의 소비 | 사체 침강은 조류 사체의 위치가 바뀌는 현상이다. 물속 산소를 소비하는 과정으로 볼 수 없어 제외한다. | 정리노트 [s2-trophic-cascade](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s2-trophic-cascade), 1210 정리노트 사체 분해 절, 강의 PDF 1쪽의 광합성·호흡 구분 |
| p12:main | E | 미생물이 죽은 조류를 분해하는 과정에서 호흡에 용존 산소를 사용했어요. | 미생물의 호흡과 용존 산소 소비 | 조류 사체의 유기물을 분해하는 미생물이 호흡에 산소를 쓴다. 보충보다 소비가 크면 물고기에게도 산소가 부족해져 선택한다. | 정리노트 [s2-trophic-cascade](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s2-trophic-cascade), 1210 정리노트 사체 분해 절, 강의 PDF 1쪽의 광합성·호흡 구분 |

<a id="p13-main"></a>

## p13:main · D · pass

- 판단 기준과 개념 앵커 · 탄소는 이산화탄소와 유기물 사이에서 재이용되며, 방출 열은 주변으로 산일한다. 두 항목을 따로 판정한다. [s3-biogeochemical](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s3-biogeochemical)
- 검산·요약 대조 · 열의 재저장을 가정한 A·B를 먼저 걸러 내고, 탄소의 재고정 가능성으로 C·E를 걸러 D를 확인한다.

| 문항/소문항 | 선지 | 실제 주장 | 적용 기준 | 적용 결과와 판정 | 근거 위치 |
|---|---|---|---|---|---|
| p13:main | A | 탄소는 대기에 남고, 열은 광합성에 쓰여 잎에 저장될 수 있어요. | 탄소 고정의 재료와 광합성 에너지원 | 이산화탄소의 탄소는 대기에만 머물 필요가 없다. 광합성의 에너지원은 빛이고 방출 열은 아니어서 제외한다. | 정리노트 [s3-biogeochemical](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s3-biogeochemical), 강의 PDF 1·2쪽, 웹 q08 |
| p13:main | B | 탄소와 열은 모두 광합성을 거쳐 유기물에 저장될 수 있어요. | 다시 고정될 수 있는 물질과 방출 열 | 탄소는 유기물에 들어갈 수 있지만 호흡에서 나온 열은 주변으로 퍼진다. 두 항목이 모두 저장된다는 설명은 틀리다. | 정리노트 [s3-biogeochemical](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s3-biogeochemical), 강의 PDF 1·2쪽, 웹 q08 |
| p13:main | C | 탄소와 열은 모두 대기로 퍼지며, 탄소는 다시 생물에 들어갈 수 없어요. | 대기 이산화탄소의 재이용 | 이산화탄소가 잎을 떠난 뒤에도 광합성으로 탄소가 돌아갈 수 있다. 재이용을 금지한 설명은 틀리다. | 정리노트 [s3-biogeochemical](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s3-biogeochemical), 강의 PDF 1·2쪽, 웹 q08 |
| p13:main | D | 탄소는 광합성으로 다시 유기물에 들어갈 수 있고, 열은 주변으로 퍼져요. | 탄소의 재고정과 열의 확산 | 탄소가 유기물의 일부로 다시 들어갈 수 있고 열은 주변으로 전달된다. 두 판단이 모두 맞아 선택한다. | 정리노트 [s3-biogeochemical](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s3-biogeochemical), 강의 PDF 1·2쪽, 웹 q08 |
| p13:main | E | 탄소는 호흡에서 소모되어 사라지고, 열은 주변으로 퍼져요. | 세포 호흡 후 탄소 원자의 보존 | 열의 확산은 맞지만 유기물의 탄소는 이산화탄소 속에 남는다. 탄소 원자가 사라졌다는 주장이 틀려 제외한다. | 정리노트 [s3-biogeochemical](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s3-biogeochemical), 강의 PDF 1·2쪽, 웹 q08 |

<a id="p14-main"></a>

## p14:main · A · pass

- 판단 기준과 개념 앵커 · 같은 북반구 중위도에서 태양 쪽으로 기운 하지가 동지보다 낮이 길고 정오 태양이 높다. [s3-climate-seasons](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s3-climate-seasons)
- 검산·요약 대조 · 낮이 긴 A·B 가운데 더 가파른 정오 입사각을 만족하는 A만 남는다.

| 문항/소문항 | 선지 | 실제 주장 | 적용 기준 | 적용 결과와 판정 | 근거 위치 |
|---|---|---|---|---|---|
| p14:main | A | 동지보다 낮이 길고 정오 태양 고도가 높아요. | 낮 길이와 정오 태양 고도의 조합 | 하지에는 지평선 위에 더 오래 있고 정오 고도도 높다. 두 조건이 맞아 선택한다. | 정리노트 [s3-climate-seasons](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s3-climate-seasons), 1210 정리노트 계절 비교 표·모형, 강의 PDF 2쪽 기후 절 |
| p14:main | B | 동지보다 낮이 길고 정오 태양 고도가 낮아요. | 정오 태양 고도 비교 | 낮이 더 길다는 것은 맞다. 정오 태양 고도는 낮지 않고 더 높으므로 제외한다. | 정리노트 [s3-climate-seasons](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s3-climate-seasons), 1210 정리노트 계절 비교 표·모형, 강의 PDF 2쪽 기후 절 |
| p14:main | C | 동지보다 낮이 짧고 정오 태양 고도가 높아요. | 낮 길이 비교 | 정오 태양 고도가 높다는 것은 맞다. 낮이 짧지 않고 더 길므로 제외한다. | 정리노트 [s3-climate-seasons](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s3-climate-seasons), 1210 정리노트 계절 비교 표·모형, 강의 PDF 2쪽 기후 절 |
| p14:main | D | 동지보다 낮이 짧고 정오 태양 고도가 낮아요. | 동지에 해당하는 두 관측값 | 낮이 짧고 고도가 낮은 것은 동지의 특징이다. 하지 조건을 모두 뒤집어 제외한다. | 정리노트 [s3-climate-seasons](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s3-climate-seasons), 1210 정리노트 계절 비교 표·모형, 강의 PDF 2쪽 기후 절 |
| p14:main | E | 동지와 낮 길이가 같고 정오 태양 고도가 높아요. | 최장일과 최단일의 길이 | 높은 정오 태양 고도는 맞지만 하지와 동지의 낮 길이는 같지 않다. 하지가 더 길어 제외한다. | 정리노트 [s3-climate-seasons](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s3-climate-seasons), 1210 정리노트 계절 비교 표·모형, 강의 PDF 2쪽 기후 절 |

<a id="p15-main"></a>

## p15:main · C · pass

- 판단 기준과 개념 앵커 · 측정 대상이 때·장소·종 목록·군집 내 개체수 비율 중 무엇인지 분류하고 틀린 짝을 찾는다. [s3-global-warming](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s3-global-warming)
- 검산·요약 대조 · 생물계절로 분류된 A와 C를 비교하면 A는 날짜, C는 위치다. C만 잘못 분류됐다.

| 문항/소문항 | 선지 | 실제 주장 | 적용 기준 | 적용 결과와 판정 | 근거 위치 |
|---|---|---|---|---|---|
| p15:main | A | 같은 장소에서 식물의 첫 개화일이 빨라짐 — 생물계절의 변화 | 현상이 일어난 시기 | 같은 장소에서 첫 개화일이 빨라졌다. 생물계절로 분류한 진술이 맞아 제외한다. | 정리노트 [s3-global-warming](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s3-global-warming), 강의 PDF 2쪽, 웹 q06 |
| p15:main | B | 어느 곤충이 여름에 발견되는 범위가 더 높은 고도로 옮겨 감 — 종 분포의 변화 | 종이 발견되는 고도 범위 | 여름 관찰 조건은 같고 공간 범위가 더 높아졌다. 분포 변화로 분류한 진술이 맞아 제외한다. | 정리노트 [s3-global-warming](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s3-global-warming), 강의 PDF 2쪽, 웹 q06 |
| p15:main | C | 어떤 새의 월동 지역이 이전보다 북쪽으로 옮겨 감 — 생물계절의 변화 | 월동이 일어난 장소와 시작일 구별 | 바뀐 것은 새의 북쪽 월동지다. 월동을 시작하는 날짜의 변화가 아니므로 생물계절이라는 분류가 틀려 선택한다. | 정리노트 [s3-global-warming](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s3-global-warming), 강의 PDF 2쪽, 웹 q06 |
| p15:main | D | 한 조사 구역에서 발견되는 종의 목록이 달라짐 — 종조성의 변화 | 군집을 이루는 종의 목록 | 발견된 종의 목록을 비교한다. 종조성 변화로 분류한 진술이 맞아 제외한다. | 정리노트 [s3-global-warming](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s3-global-warming), 강의 PDF 2쪽, 웹 q06 |
| p15:main | E | 한 조사 구역에서 전체 개체 중 온난 적응 종이 차지하는 비율이 달라짐 — 상대수도의 변화 | 전체 개체 중 온난 적응 종의 비중 | 개체수 비율 자체가 달라졌다. 상대수도 변화로 분류한 진술이 맞아 제외한다. | 정리노트 [s3-global-warming](/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html#s3-global-warming), 강의 PDF 2쪽, 웹 q06 |
