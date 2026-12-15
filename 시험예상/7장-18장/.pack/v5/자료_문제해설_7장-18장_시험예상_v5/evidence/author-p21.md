# 저작 근거 기록: p21~p30 (exam-7장-18장-시험예상_v5, 12장 p21~p24 · 13장 p25~p30)

전 문항 단답형(case_sensitive = false). 저작자는 build·check·브라우저 검사를 돌리지 않았다. 저장소는 읽기만 했다(작업 뒤 `git status --short` 0줄).

## 1. 확인한 참조 자료와 SHA-256

REPO = /Users/hyunjun_macbook_pro/Documents/Univ/생명과학

| 구분 | 절대 경로 | SHA-256 | 확인 범위 |
|---|---|---|---|
| 문항 입력 | /private/tmp/claude-501/s/803554500568/scratchpad/explain/exam-7장-18장-시험예상_v5/source.json | df05e849a44e1f6f4e67607033354b4092cb48f8746414dfa34d924943fbda92 | p21~p30 발문, reference_steps, short_answer(canonical·accepted·case_sensitive). 50문항 canonical 목록(교차 누설 점검용) |
| pack | REPO/.exam-draft-ba014a5a1cf34777b59a2a271188633c/7장-18장/.pack/v5/pack.json | 4ab9f4ca074a8e88a002edef3c8110d5bdf6c43385c8930b0f6c57e046196adf | p21~p30 answer, rejected_answers, solution_steps, source_refs, transformation, selection_reason, origin/mode. answer가 source.json의 short_answer와 같은지 스크립트로 대조(10문항 일치) |
| 저작 규칙 | REPO/.agents/skills/bio-problem-explain/references/authoring.md | c070f11548b232cf3d240efd8bd60fa10c059e3b70b7c89572229776faa9db32 | 전문 |
| 강의노트 12장 | REPO/강의노트/12장 신경계와 감각계.pdf | ff1c6ce2762183da3cee56fed83a63bc6f24612f41fa0785e225cefd10a7eb14 | pdftotext 전문. PDF 1쪽(미엘린수초·랑비에결절 "슈반세포 사이의 틈"), 2~3쪽(전압개폐성 이온채널 정의, 리간드개폐성 이온통로 정의), 3~4쪽(뇌척수액), 4~5쪽(해마, 기억), 6쪽(간상·원추세포, 로돕신, 포톱신). '편도' 문자열 0건 확인 |
| 강의노트 13장 | REPO/강의노트/13장 호흡계과 순환계.pdf | 86de273086b828ee72c6bbe8ca8aeb85a5b8afe8bc2be01b97ba3692023ab495 | pdftotext 전문. PDF 1쪽(확산율 요인), 2쪽(화학수용체 ①②, 부분압, Hb 4분자), 3~4쪽(혈액세포 골수, EPO, 비장·간·골수 파괴, 적색 골수), 4쪽(체순환·폐순환 경로), 5쪽(혈압, 모세혈관 느린 흐름), 7쪽(림프계 기관에 편도선) |
| 교과서 12장 | REPO/교과서/생명과학_기초와_응용_2판/12장_신경계_감각계_근육계.pdf | 73de4f951a8ccc2c185423f8ad7a3c96acdba1ef6c142accd68ed8ace8484af7 | PDF 6쪽(인쇄 p.265), 13쪽(p.272), 17쪽(p.276)을 렌더해 직접 읽음 |
| 교과서 13장 | REPO/교과서/생명과학_기초와_응용_2판/13장_호흡계와_순환계.pdf | c22a5e850da87e75d2c2467265f0a0cb6c3c00ad7422ad318e7c222dd94474a1 | PDF 7쪽(p.294), 8쪽(p.295), 13쪽(p.300), 17쪽(p.304)을 렌더해 직접 읽음 |
| 기출 12강 합본 | REPO/23, 24 소스/12강 합본.pdf | dd3743b83e7c2d192cee4ec92a3b1dcf9846dadcbf5cdf0b47a107ae64a92f12 | PDF 3쪽 렌더. q25 발문·보기와 붉은 정답 ① 로돕신 직접 확인 |
| 기출 13강 합본 | REPO/23, 24 소스/13강+합본.pdf | 77996b433e20daaa498a1c8b11a7f9ba0873c1e76c6ba5253e1d2ac7f1f9b24e | PDF 1쪽 렌더. q1 붉은 정답 ① 적색골수, q4 붉은 정답 ③ 모세혈관 직접 확인 |
| 웹과제 12장 | REPO/웹과제/12장/questions.json | 50b1b7e60d428dc0daf20ec816fb34af7c7889c3d625c38ba06af7358beaec58 | q15 원문·analysis 답 D(변연계, reasoned), official_answer null 확인 |
| 웹과제 13장 | REPO/웹과제/13장/questions.json | ab1369061cf889bfce221fceacb9c0685617c0faab421374dcca9b29708f544c | q05(analysis B), q11(analysis C) 원문과 official_answer null 확인 |
| 웹과제 피드백 12장 | REPO/웹과제/12장/note-feedback.md | 66b0c87d8e5c76045a6938a0074cb091f18a8338299d59b76b589c904df6a51f | q15 판별 기준(구조 하나 vs 기능적 신경망), 대상 토픽 1117#s2-limbic |
| 웹과제 피드백 13장 | REPO/웹과제/13장/note-feedback.md | 5811d92f69b420fd16afa9cd2a114430dd460f977f9488a2d1d33e490e8a3fc0 | q05 판별 기준(중추·말초 수용체 위치별 구분, 1119#s1-control), q11 판별 기준(심방=유입, 심실=유출, 1119#s2-circuits) |
| STT 1112 | REPO/STT/1112 생명.md | cab74cacfe287919683c1e741233b29c5b25896ad857191b4a7754b322100eab | L17-21, L193-199, L237-249 |
| STT 1117 | REPO/STT/1117 생명.md | 3b9ac4b9103657ba80ccdee76cfb5e266fa30d61823bc116e04ecbe71eedf4f0 | L45-47, L147-179, L388-394, L494-510, L764-776 |
| STT 1119 | REPO/STT/1119 생명.md | 943a88f7a20b0d272cfb315810a9ca0cb110cc9ba4308208dcd7d36ac1f87d05 | L179-199, L217-241, L251-267, L279-289, L337-359, L381-385, L483-501 |
| STT 1124 | REPO/STT/1124 생명.md | 9422f8e90e96352f7a04fb468cb18adbdd67c12e32f3ac8499d1a957a4d9fb0f | L101-115 |
| 정리노트 1112 | REPO/복습노트/1112/정리노트_1112_Nervous_and_Sensory_Systems.html | a65376781fdc879bed493318bb968e426aec768a6ac3cc454c45694efa673e20 | article #s0-glia, #s2-conduction, #s3-release 본문 |
| 정리노트 1117 | REPO/복습노트/1117/정리노트_1117_Nervous_and_Sensory_Systems_and_Respiratory_and_Circulatory_Systems.html | cc1f52d683c7a9fb1b0872211f89129aee89004f2a9215cffff8f72b3ef7cead | article #s1-protection, #s2-thalamus, #s2-limbic, #s5-photoreceptors, #s6-diffusion 본문 |
| 정리노트 1119 | REPO/복습노트/1119/정리노트_1119_Respiratory_and_Circulatory_Systems.html | c22e147206141fa128cf36e1bf42485b9c95cd50a1eaa9b16e2346c9ba76f717 | article #s1-control, #s1-oxygen, #s2-circuits, #s2-blood, #s3-vessels 본문 |
| 정리노트 1124 | REPO/복습노트/1124/정리노트_1124_Respiratory_and_Circulatory_Systems_and_Immune_System.html | ed6c782fdf2587b6377cecd3b62a5ae62f1690aacad4ffd986bfdedcbbeda2a7 | article #s0-recap, #s0-bloodcells 본문 |

pack의 source_refs에 적힌 SHA-256(강의노트 12장, 교과서 12장, 웹과제 12장 questions.json, STT 1117)은 현재 파일과 같다.

형식 참고로만 본 파일: REPO/시험예상/7장-18장/.pack/v4/자료_문제해설_7장-18장_시험예상_v4/fragments/p56·p57·p63·p66.html (내용은 옮기지 않음).

## 2. 문항별 대조·재풀이·앵커

| ID | 출처(origin/mode) | 카드 정답 | 독립 재풀이 | 상태 | 링크 앵커 | 핵심 근거 |
|---|---|---|---|---|---|---|
| p21 | web/variant (ch12 q15 변형) | 편도체 | 편도체. 기억 전환 정상 → 해마 배제, 공포 반응 소실 → 편도체 | pass | 1117#s2-limbic | STT 1117 L151-153(편도체 = 공포와 관련된 기억, 편도체 없앤 쥐는 고양이를 무서워하지 않음), L159-171(해마 = 단기→장기기억 전환), L177(시상하부 = 항상성 조절 중추, 체온·Na⁺ 농도·식욕). 교과서 12장 p.272(편도체는 정서적 요소를 가진 경험 정보를 대뇌변연계로 보냄, 대뇌변연계 = 기능적 신경망). 강의노트 12장에는 편도체 없음(문자열 0건), 해마만 PDF 4~5쪽. 편도선은 강의노트 13장 PDF 7쪽의 림프계 기관 |
| p22 | past/variant (기출 12강 25 변형) | 로돕신 | 로돕신. 약한 빛·흑백·한 종류 → 간상세포 → 로돕신 | pass | 1117#s5-photoreceptors | 기출 12강 q25 붉은 정답 ① 로돕신(PDF 3쪽 렌더). 강의노트 12장 PDF 6쪽("간상세포의 레티날-옵신 광색소: 로돕신", 원추세포는 포톱신 세 종류 중 하나). STT 1117 L496-508(간상 1종류·약한 빛·흑백, 원반 막 속 광색소, 포톱신 "포토, 컬러 사진", 레티날이 빛 흡수). 교과서 12장 p.276(레티날이 여러 옵신 중 하나와 결합해 광색소, 디스크 막에 박혀 있음) |
| p23 | new/generated | 랑비에 결절 | 랑비에 결절 | pass | 1112#s0-glia, 1112#s2-conduction | 강의노트 12장 PDF 1쪽("랑비에결절: 슈반세포 사이의 틈", 미엘린수초 = 전기적 절연체). STT 1112 L19("랑비에르 결절, 랑비에르 마디"), L195-197(수초가 있으면 채널이 랑비에 결절에만 존재). 교과서 12장 p.265(랑비에 결절에 밀집한 전압개폐성 통로가 그 지점에서 활동전위를 일으킴, 도약전도) |
| p24 | new/generated | 리간드개폐성 이온통로 | 리간드개폐성 이온통로 | pass | 1112#s3-release | 강의노트 12장 PDF 2~3쪽(전압개폐성 이온채널 = 막전위 변화로 열리고 닫히는 세포막 단백질, 리간드개폐성 이온통로 = 신경전달물질이 결합하면 열리고 닫히는 채널). STT 1112 L239-247(수용체 자체가 채널, 결합하는 물질이 리간드, 카드키 비유). 교과서 12장 p.265. 기계적 개폐성 채널은 STT 1117 L392(모세포의 털이 구부러지면 열림) |
| p25 | web/variant (ch13 q11 변형) | 폐동맥 | 폐동맥. 우심실에서 나감 → 동맥, 폐로 감 → 폐동맥 | pass | 1119#s2-circuits | 강의노트 13장 PDF 4쪽(폐순환: 우심실 → 폐동맥 → 폐의 모세혈관 → 폐정맥 → 좌심방). STT 1119 L339-357(심실에서 나가면 동맥, 폐로 가서 폐동맥. 한 바퀴 순서). 교과서 13장 p.300 순환고리 그림 |
| p26 | web/variant (ch13 q05 변형) | 뇌척수액 | 뇌척수액 | pass | 1119#s1-control, 1117#s1-protection | 강의노트 13장 PDF 2쪽(② 연수의 화학수용체 → 뇌척수액의 pH변화 탐지, ① 목동맥소체·대동맥소체는 대동맥 혈액의 pH·CO₂, O₂). STT 1119 L181-197("우물 안 개구리", 뇌 속 뇌척수액의 pH는 측정, 동맥 쪽 센서가 연수에 신호). 교과서 13장 p.294. 뇌척수액의 정의는 강의노트 12장 PDF 3~4쪽, STT 1117 L45-47 |
| p27 | past/variant (기출 13강 4 변형) | 모세혈관 | 모세혈관. 총 단면적 최대 → 유속 최소 | pass | 1119#s3-vessels | 기출 13강 q4 붉은 정답 ③ 모세혈관(PDF 1쪽 렌더). STT 1119 L483-499(총 단면적은 모세혈관에서 제일 넓음, 고무호스, 같은 부피). 강의노트 13장 PDF 5쪽(혈압은 동맥에서 가장 높고 낮아짐, 모세혈관의 느린 흐름과 물질교환 시간). 교과서 13장 p.304 총 단면적·유속 그림(모세혈관에서 유속 최저, 정맥에서 다시 증가, 대동맥·동맥에서 빠름) |
| p28 | past/variant (기출 13강 1 변형) | 골수 | 골수(적색골수) | pass | 1124#s0-bloodcells, 1119#s2-blood | 기출 13강 q1 붉은 정답 ① 적색골수(PDF 1쪽 렌더). 강의노트 13장 PDF 3~4쪽(혈액세포들은 골수에서 생성, 신장이 EPO를 생산해 골수에서 적혈구 생산 증가, 수명이 다한 적혈구는 비장·간·골수에서 대식세포에 의해 파괴, 백혈구는 적색 골수의 줄기세포에서 발생). STT 1119 L383, STT 1124 L103-113. 교과서 13장 p.300 |
| p29 | new/generated | 3 | 3. 4 × (1.00 − 0.25) = 3, 검산 4 − 1 = 3 | pass | 1119#s1-oxygen | 강의노트 13장 PDF 2쪽(4개의 헴, 한 분자의 Hb에 4분자의 O₂). STT 1119 L219-239(최대 4분자, 산소포화도, 25% = 4분의 1만 결합), L253-265·L281-287(조직에서 결합 못 한 만큼 내놓음). 교과서 13장 p.295 곡선 그림 설명(몸조직에서 O₂ 분자 2개 또는 3개 방출, 약 25~50% 포화) |
| p30 | new/generated | 농도 차 | 농도 차. 폐가 건강 → 표면적·거리 불변, 고산 → 농도 차 감소 | pass | 1117#s6-diffusion | STT 1117 L766-774(확산 속도는 면적에 비례, 거리에 반비례, 농도 차이에 비례. 높은 산은 농도 차이 감소, 코로나 폐렴은 거리 증가. 바깥 산소가 많을수록 농도 차이가 커져 빨라짐). 강의노트 13장 PDF 1쪽(확산율 요인), PDF 2쪽(부분압: 표면 밖의 부분압이 안쪽보다 커야 확산) |

## 3. 판정 메모

- 10문항 모두 카드 정답(canonical)과 독립 재풀이 답이 같다. 원자료 충돌, 인쇄 정답 오류, 문항 결함으로 공개할 사항 없음. disputed 없음.
- 허용답 대조: 조각의 "허용 표현" 문단에 `<code>`로 적은 표기가 모두 source.json accepted에 들어 있는지, "자기채점 대기" 문단에 목록 밖 예로 든 표기(편도, cerebrospinal fluid, capillary, bone marrow, 3분자의 산소, 산소 분압 차)가 accepted에 없는지를 스크립트로 대조했다(대소문자 무시). 대소문자 예(Amygdala, Rhodopsin, node of ranvier, Ligand-gated ion channel, csf, o2 농도 차)도 대소문자 무시 기준으로 accepted와 일치한다.
- pack의 rejected_answers(문항당 2~3개)를 모두 solve에서 이유와 함께 다뤘다. 사유는 pack 기록을 따르되 표현만 풀어 썼다.
- p21: 브리프 전달 사항대로 recall에 "편도체는 강의노트에는 이름이 나오지 않고 수업의 쥐 실험 설명과 교과서에서 다룬 내용"임을 한 줄로 밝혔다(수업 밖 보충 표지는 쓰지 않음. 수업에서 다룬 내용이기 때문). '편도'는 편도선과 겹치는 표기라 허용답에 없고 자기채점 대기라는 점을 solve에 적었다. 웹과제 원문 답은 pitfall에서 "분석 답(공식 답 미확인)"으로만 불렀다.
- p23: 발문은 통로가 틈에 "모여 있다"고 적는다. 수업은 "채널이 랑비에 결절에만 존재"(STT 1112 L197), 교과서는 "밀집", 1112 정리노트는 "수초가 덮인 부분에도 이온 채널이 있어요"라고 적어 표현 세기가 다르다. 해설은 발문·교과서와 같은 "모여 있다"로만 썼고 답에는 영향이 없다.
- p23·p24: 통로가 통과시키는 이온의 이름은 발문이 일부러 비웠고 같은 세트 p19의 답과 겹치므로 해설에도 쓰지 않았다.
- p25: 경로를 "우심실 → 폐동맥 → 폐 → 폐정맥 → 좌심방"으로 적었다(강의노트의 "폐의 모세혈관" 단계는 수업 발언처럼 "폐"로 줄임). 뒤 문항의 답 용어를 앞 문항 해설에 내지 않기 위해서다.
- p27: verify의 숫자(1초에 10 mL, 총 단면적 2 cm²와 10 cm²)는 관계를 보이려고 가정한 값이라고 본문에 밝혔다. 1119 정리노트 #s3-vessels의 예와 같은 값이다. "기출 원문은 총 단면적이 가장 넓은 혈관을 물었고 정답은 모세혈관"이라는 서술은 기출 13강 q4의 붉은 정답을 렌더로 확인했다.
- p28: 수업 표기 '골수'와 기출 원문·강의노트의 '적색골수'가 모두 허용답이라는 점을 recall에 적었다.
- p29: 포화도는 결합 자리 전체의 비율이라 한 분자당 값은 평균이라는 점을 recall에 적었다(1119 정리노트의 "25% = 전체 결합 자리 중 4분의 1" 주의와 맞춤). 조직 쪽 25%는 교과서 설명 범위(약 25~50%, 2개 또는 3개 방출)의 끝값이다. retry 1개(포화도 50%인 경우)는 같은 식으로 풀 수 있는 과제이고 답은 적지 않았다.
- p30: 거리 요인은 수업 "거리에 반비례", 강의노트 "거리의 제곱에 반비례"로 문구가 다르다. 해설은 두 문구에 공통인 방향("거리가 가까울수록 빠르다")만 썼다. 고산의 원인은 수업 발언("산소가 부족하니까 농도 차이가 줄어들죠")을 따랐다. 1117 정리노트는 같은 사례를 "기압이 낮아 산소 분압 차가 작아진다"로도 적는다. '분압 차'가 허용답인 근거로 강의노트의 부분압 서술을 recall에 넣었다.
- 화면 본문에 자료 위치 출처(쪽, 그림 번호, STT 줄 번호)를 쓰지 않았다. 다른 문항의 답을 직접 말한 곳이 없다(50문항 canonical 목록과 대조).
- 링크는 모두 입력 카드 디렉터리(REPO/.exam-draft-ba014a5a1cf34777b59a2a271188633c/7장-18장/) 기준 `../../복습노트/<날짜>/정리노트_*.html#<id>` 상대경로다. 대상 파일과 `<article id>` 존재를 스크립트로 확인했다. data-note-link-omitted는 쓰지 않았다.

## 4. 자체 점검(공식 build·check 아님)

- 임시 스크립트: /private/tmp/claude-501/s/803554500568/scratchpad/agent-tmp/explain-p21/selfcheck.py. 구역 순서·필수 구역·layer 종류·data-subpart="main"(solve, verify)·직계 sum[hidden]·태그 짝·링크 파일과 앵커·자료 위치 패턴·허용답 대조·rejected_answers 언급·`$` 짝·'~다.' 문체를 10개 조각에 대해 확인. 결과 ALL OK.
- 스킬의 순수 함수만 읽기 전용으로 불러(`python -B`, 바이트코드 미기록) mpe_contract.validate_fragment와 mpe_citations.clean_explanation_citations를 10개 조각에 적용. 오류 0건, 인용 정리기에 의한 본문 변경 0건. CLI의 build·check 단계는 실행하지 않았다.
- 조각 SHA-256(저작 종료 시점):
  - p21 b699ba21c5c7e0dfc5c570aa21574c8d2e87fb6fe8621ff316db924dde42a050
  - p22 f527fe515c9cd7df129d236458415f7b87a4bae1eaed9e7335b2984eb261edbb
  - p23 a3888502413020919302c6c224bd7405a5a57aa30a2f64a638b875561899efd5
  - p24 77b06cab81435b5161fa15cb7c6dc40e5965580da7d564d1f1701872c13d72be
  - p25 f8a9213e8b9031cc98f6880f6d750c31f51ddcebeceb18673a059e41a79a060a
  - p26 a0118298f2b6692ae51a2c59e01b35fca23b756d33900703da4fed8b6fc05893
  - p27 4a85341b176c07e2260e586f50f8381f298ef38367a3a6f410c744ef4bc23e40
  - p28 284f819cbf7314ddf753f942c3396f6d9644ec3fe0f3557e14ead7a244d702b2
  - p29 b590661c945e4bf6d268762be33a6812e903fd9e2c90eeabbab96c5646ac1303
  - p30 d7aaf7630f4602823998c6c9a8b0471c8d3ede309d6c5ee87a7b9de3e19b15ec
