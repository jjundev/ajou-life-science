# 18장 웹과제 예상 v1 원자료 대조

수정 1회 뒤 `stage/2e59a710788641c3ac8aedf4fff219b1`의 문제해설을 다시 대조했다. p1–p15 모두 통과했다. 최초 검토에서 확인한 p2의 Markdown 단위 누락은 해설의 문제 읽기 문단에 단위와 의미를 명시해 해결했다. p12는 B의 양분 흡수와 용존 산소 주장을 해설에서 직접 판정하도록 수정했고, 문제에 주어진 조류 사멸 이후라는 조건을 유지했다.

`exam_pool.py`의 18강 풀은 0건이며 `pack.json`의 기출 출처·모드·사용 출처도 비어 있다. `check.py --strict`는 연습형·시험형 모두 `OK`를 출력했다. `[exam-verbatim]`·`[exam-twin]`·`[exam-number]`는 대조 대상 0건으로 적용되지 않는다. 실제 웹과제에서 9문항과 42개 보기를 원본 PDF 연락표 `raw.png` 및 정본 `questions.json`에서 확인했다. 공식 답과 제출 상태는 미확인이다.

문항 카드의 발문·조건·보기 문구와 순서·표·그림을 두 문제판과 `source.json` 및 해설 HTML 문제 패널에서 공백만 정규화해 비교했다. 15문항 모두 일치했다. 각 문항의 소문항은 main 하나다. 두 문제판의 파일 해시는 presentations.json과 일치한다. 시험형의 선택 컨트롤과 해설 채점 모델은 A–E 보기와 일치한다. `pack.json`·blueprint·추출 및 해설의 예상문제 정답 키가 일치한다. 해설 HTML의 연습형과 시험형 링크 및 `원문` 탭의 출처 안내를 확인했다. 해설 MD의 발문과 A–E 보기는 15문항에서 모두 보존됐다.

| 문항 | 원자료·정리노트 앵커 | 대조 결과 |
|---|---|---|
| p1 | 웹과제 q01 / `s0-productivity` | 광합성으로 고정한 양에서 세포 호흡을 빼는 정의를, 같은 면적·기간의 순생산량에서 총생산량을 복원하는 문항으로 변형했다. |
| p2 | 웹과제 q04 / `s0-productivity` | 원문은 호흡 800·1,000, 총생산 3,200·4,600인 두 해의 배수 비교다. 변형은 두 초지의 총생산 800·1,000, 호흡 200·280이며 A를 기준으로 600·720의 차이가 20%다. 세 HTML을 Chromium에서 열었을 때 ‘연간 기록(kcal/m²)’과 수치가 일치했다. 해설 MD는 표의 네 수치와 보기 A–E를 유지하고, 바로 이어지는 문제 읽기 문단에 ‘연간 기록(kcal/m²)’ 및 1 m²에서 1년 동안 측정한 에너지라는 뜻을 표시한다. |
| p3 | 웹과제 q03 / `s1-efficiency` | 두 단계 순생산성 비율의 명칭을 묻는 원문을 육식자/초식자 × 100의 계산식을 묻는 문항으로 변형했다. |
| p4 | 웹과제 q05 / `s2-biomagnification` | 가장 높은 DDT 농도의 생물을 찾는 원문을 작은 물고기의 잔류 DDT가 여러 먹이를 거쳐 큰 물고기 몸에 남는 이유를 묻도록 변형했다. |
| p5 | 웹과제 q09 / `s2-trophic-cascade` | 원문은 식물성 플랑크톤→이매패류→불가사리→해달→돌고래와 돌고래의 먹이 전환이다. 변형은 풀→메뚜기→개구리→뱀의 네 단계이며, 2배×1/3로 전체 포식량이 이전의 2/3가 되는 조건과 다른 먹이의 상호작용 제한을 유지한다. |
| p6 | `s0-energy-input` | 먹이에서 섭식자로 이어지는 화살표 방향, 살아 있는 조직과 바닥에 쌓인 낙엽의 구별을 유지한다. |
| p7 | `s0-productivity` | 같은 호숫물과 빛·수온·이산화탄소 조건에서 철·질소·인을 각각 보충하고 철 처리만 대조군보다 높은 생장을 보인다는 발문을 확인했다. |
| p8 | `s1-pyramids` | 같은 날의 건중량(g/m²)을 비교한다. 해역 가의 소비자·생산자 3·6, 해역 나는 5·2로, SVG의 막대 폭 60·120·100·40 및 접근성 라벨과 일치한다. 세 HTML의 Chromium 화면과 해설 MD가 참조하는 외부 SVG에서도 이 값과 단위가 일치한다. 이 그림은 예상문제용 가상 수치로 직접 제작했으며 1210 노트의 순간 생물량·회전율 개념과 대조했다. |
| p9 | `s1-efficiency`, `s0-productivity` (웹 q02·q03 참고) | 1,500−300의 순생산성에 20%와 15%를 순서대로 적용한다. 발문과 보기의 kcal/m²/년 단위가 일치한다. |
| p10 | `s1-efficiency` (웹 q02 참고) | 같은 종류와 양의 곡물, 가축 사료가 그 곡물뿐이라는 가정, 수확·조리 손실 무시 조건, 부정형 질문을 보존했다. |
| p11 | `s2-trophic-cascade` (웹 q07 참고) | 물벼룩을 먹는 물고기 감소→물벼룩 증가→식물성 플랑크톤 감소 사례로 포식 영향의 간접 전파를 묻는다. |
| p12 | `s2-trophic-cascade` | 비료 유입 후 조류 증가·사멸·용존 산소 저하를 제시하고 사멸 이후의 산소 소비를 묻는 조건과 일치한다. 최종 HTML·MD에서 B의 ‘용존 산소를 유기물에 저장’ 주장을 직접 판정하고 산소 급감 시점을 다시 짚는 설명을 확인했다. |
| p13 | `s3-biogeochemical` (웹 q08 참고) | 잎의 호흡에서 나온 이산화탄소 속 탄소의 재고정과 방출 열의 분산을 구별한다. |
| p14 | `s3-climate-seasons` | 북반구 중위도라는 조건에서 하지의 낮 길이·정오 태양 고도를 동지와 비교한다. |
| p15 | `s3-global-warming` (웹 q06 참고) | 20년간의 관찰 및 부정형 발문과 개화 시점·서식 위치·종 목록·개체 비율을 분류하는 다섯 선택지를 보존한다. |

## 참조 자료와 파일 해시

- `/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/웹과제/18장/questions.json` (SHA-256 `a02eea97b68fd1abea674436e3b13d8afb41529e4a406ce4db2ef9ab37f261a5`)
- `/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/웹과제/18장/raw/웹과제_18장.pdf` (SHA-256 `0030584aeedcebed16b79ac772f8b6ea508308ec2a65582f96fb3205e8a3381f`)
- `/private/tmp/bio-501-01a27390/webquiz-forecast/18장-v1/raw.png` (SHA-256 `8e6aba5c0d6ed4b43d9d3099bea9c7d6934b609c63035f1cfa41fcaa4b685f9f`)
- `/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/웹과제예상/18장/.pack/v1/pack.json` (SHA-256 `b816d6ca6eaf634b4ef42d770696ff385d875860684c9de40fc595c49655b6d4`)
- `/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/웹과제예상/18장/.pack/v1/blueprint.md` (SHA-256 `99244fe4e10316c95e977a1e1d82cc7b100fb2d775e1bb066a7f380fbaa8b7bf`)
- `/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/웹과제예상/18장/.pack/v1/presentations.json` (SHA-256 `dfb2445fc14e53571d01c1df0cc3096c203be1b1bbaf5ad1194e89779d042df9`)
- `/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/웹과제예상/18장/복습문제_18장_웹과제예상_v1.html` (SHA-256 `0d7861e8587eee36e4a2ba9ccafdd5a40dbb42eee0863c30665f24cd6a89c20d`)
- `/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/웹과제예상/18장/복습문제_18장_웹과제예상_시험형_v1.html` (SHA-256 `eddcd1b57e67356d7e8e87a0581966740f4d2834036da30eab30825b23fbec85`)
- `/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html` (SHA-256 `627bd41c7e029dede73b9a91294959aaeff8ec1b66ae246b0b8283ed0aca9e35`)
- `/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/.assets/정리노트_1210_Ecosystems_and_Climate_Change.md` (SHA-256 `a017ae036fe36cddb5d7fbbaef38c91b4fd00785935c6ac83e979b320297a558`)
- `/private/tmp/bio-501-01a27390/webquiz-forecast/18장-v1/explain-r0/forecast-18장-웹과제예상_v1/source.json` (SHA-256 `63bd289730b64077b02d3140b5933f637939345936ffd282ae98384ed83db8e5`)
- `/private/tmp/bio-501-01a27390/webquiz-forecast/18장-v1/explain-r0/forecast-18장-웹과제예상_v1/stage/2e59a710788641c3ac8aedf4fff219b1/문제해설_18장_웹과제예상_v1.html` (SHA-256 `9e8e9070b0b6f3749d7a5eafd05670aa7badadc541b44c0ee27e3f01fca26c1c`)
- `/private/tmp/bio-501-01a27390/webquiz-forecast/18장-v1/explain-r0/forecast-18장-웹과제예상_v1/stage/2e59a710788641c3ac8aedf4fff219b1/.pack/문제해설_18장_웹과제예상_v1.md` (SHA-256 `2bfa138e3a09e2524d58ce8b4a234c89d948fa59917bf1c5bd09de6488a2030b`)
- `/private/tmp/bio-501-01a27390/webquiz-forecast/18장-v1/explain-r0/forecast-18장-웹과제예상_v1/stage/2e59a710788641c3ac8aedf4fff219b1/.pack/figures_문제해설_18장_웹과제예상_v1/explain-fig-1.svg` (SHA-256 `fdb0a31db8967fe64e3691665ddd17e3fcb2512ffcc65c2d0488ff70d962f405`)
