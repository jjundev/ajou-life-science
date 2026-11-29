# 1208-2 문제설명 저작 근거 p11–p15

## 직접 대조 자료

- `source.json`: `C:\Users\Hyunjun\.gemini\antigravity\brain\ef8959ba-6938-4210-9e6f-08b425feaf4c\scratch\bio-problem-explain\1208-2\review-1208-Populations_and_Communities\source.json` (SHA-256 of input review HTML: `7cc8d913dd3de081780213e0447e139e39aae48ae4fdc9bfa68fd28cb99319d1`)
- 원문 기출·웹과제 부재 확인: `복습노트/1208/.pack/key-check.md`(원문 정답 대조 대상 0개), `복습노트/1208/.pack/question-audit.md`(17강 기출 합본 PDF 및 `웹과제/17장/questions.json` 미제공으로 원문 문항 0개), `복습노트/1208/.pack/variants.md`(`partC` 생성 변형 15문항 설계표)을 직접 확인했다.
- 정리노트(파일 및 앵커 실재 확인):
  - `복습노트/1208/정리노트_1208_Populations_and_Communities.html`: `#s3-predation-defense`(L1007), `#s3-symbiosis`(L1204), `#s4-diversity-trophic`(L1293), `#s4-keystone-conservation`(L1455).
  - `복습노트/0915/정리노트_0915_Cellular_Respiration_and_Photosynthesis.html`: `#s2-reverse`(L710, `p14` 장섞기 연결).
- 강의노트: `강의노트/17장 개체군과 군집.pdf` 3–5쪽 텍스트를 직접 추출해 대조했다.
- 교과서: `교과서/생명과학_기초와_응용_2판/17장_개체군과_군집.pdf`(총 32쪽, 스캔 이미지 PDF)를 PyMuPDF로 PNG 렌더링해 인쇄면 395–396쪽(PDF 16–17쪽), 399–404쪽(PDF 20–25쪽), 406–409쪽(PDF 27–30쪽)을 직접 눈으로 확인했다.
- 보조 전사: `STT/1208 생명.md` L250–431을 확인해 수업 용어 대응(은폐색=보호색, 황로–들소 조건부 상리공생, 종 부유도=종 풍부도, 청소동물=부니동물, 옐로스톤 늑대 등)을 대조했다.
- 화면 표시 원칙 준수: 독자용 HTML(`explanations/p11.html`–`p15.html`)에는 자료·장·쪽·그림 번호 출처를 표시하지 않았고, `p15` (4)의 수업 밖 보충 사실 여부만 밝혔다.

## 문항별 대조 결과

| 문항 | 설계 출처와 의도한 답 | 독립 판정 및 정리노트 앵커 | 강의노트·교재·전사 대조 및 반영 사항 |
|---|---|---|---|
| p11 | 생성 변형 `s3-predation-defense`, `variants.md`·`source.json` 답 (1) | (1) 뮬러 의태 독성 조건 거짓, `#s3-predation-defense` | 강의노트 3쪽, 교재 인쇄면 395–396쪽(그림 17.10–17.13), STT L255–264 확인. 특히 교재 p.395 그림 17.10의 `(a) 조류의 배설물을 닮은 큰산호랑나비(Papilio cresphontes) 유충`과 `(b) 곤충에 먹힌 잎을 닮은 일부 여치류(Mimetica 속)` 구분을 갱신된 `source.json` p11 카드 해설과 정확히 일치시켜 `(2)` 판정에 반영했다. 경고색(`warning coloration`, 교재 `aposematic coloration`), 베이츠 의태(무해→유독), 뮬러 의태(유독↔유독, 교재 ‘뮐러 의태’), 화학적 방어 확인. |
| p12 | 생성 변형 `s3-symbiosis`, `variants.md`·`source.json` 답 (5) | (5) 경보 조건 포함 시 상리공생(+ +), `#s3-symbiosis` | 강의노트 3–4쪽, 교재 인쇄면 399–400쪽(그림 17.18 황로–아프리카들소, 라이조비움, 외부기생자, 포식기생충), STT L307–365 확인. 초식·포식 구분, 황로–들소의 조건부 상리공생(+ 0 vs + +), 뿌리혹박테리아(세균) vs 균근(균류), 말벌 유충 포식 기생(내부 섭식·치사) 확인. |
| p13 | 생성 변형 `s4-diversity-trophic`, `variants.md`·`source.json` 답 (3) | (3) I=II 종 부유도, II 종 다양도 우위, III 최저 종 부유도, `#s4-diversity-trophic` | 강의노트 4쪽, 교재 인쇄면 401쪽(그림 17.21 삼림 A–C), STT L367–379 확인. 종 부유도(=종 풍부도)·상대 수도(=상대 풍부도)·종 다양도(=종 다양성) 대응과 표 판독(I: 4종 편중, II: 4종 균등, III: 2종) 확인. `start`에 0그루 제외 종 수·비율 요약 배치. |
| p14 | 생성 변형 `s4-diversity-trophic`, `variants.md`·`source.json` 답 (4) | (4) ㄴ, ㄷ (`ㄱ` 두 용어 뒤바뀜), `#s4-diversity-trophic` 및 `../0915/정리노트_0915_Cellular_Respiration_and_Photosynthesis.html#s2-reverse` | 강의노트 4쪽, 교재 인쇄면 401–402쪽, STT L387–400 및 `0915#s2-reverse` 확인. 청소동물(부니동물, `scavenger`/`detritivore`: 지렁이·독수리)·분해자(세균·균류, `decomposer`, 종속영양생물)·잡식성 동물(`omnivore`) 구분 및 광합성–세포호흡 탄소 순환 연결 확인. ㄱ·ㄴ·ㄷ 각각 판정 후 (1)~(5) 조합 대조. |
| p15 | 생성 변형 `s4-keystone-conservation`, `variants.md`·`source.json` 답 (2) | (2) 불가사리 제거 결과 거짓(18종→2종 감소), `#s4-keystone-conservation` | 강의노트 4–5쪽, 교재 인쇄면 403–404쪽(그림 17.23 페인 실험 18종→2~3종, 그림 17.24 중간교란가설, 404쪽 틸만 초지 가뭄 회복 실험) 및 406–409쪽(HIPPO, 서식지 단편화, 외래종, 오염·지구온난화, 남획), STT L405–431 확인. (4)는 독자용 HTML에 쪽수 없이 수업 밖 보충 참 진술로 표시. |

## 충돌·결함 점검

- 문항 결함·인쇄 정답 오류·원자료 충돌: 0건 (`key-check.md` 원문 0개, 5문항 모두 `source.json`·`variants.md`·교재·강의노트·독립 판정 일치).
- 모든 조각(`p11`–`p15`)은 필수 직계 구역(`understand`·`recall`·`solve`·`verify`), `data-subpart="main"`, 실재 검증된 정리노트 개념 앵커 링크, 직계 `sum[hidden]`을 갖추었으며 인라인 `style`·`details`·출처 위치 표기를 포함하지 않는다.
