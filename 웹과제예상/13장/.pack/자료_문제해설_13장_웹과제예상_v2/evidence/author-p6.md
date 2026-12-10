# 저작 근거 p6–p10 (forecast 13장 웹과제예상 v2)

공통: 다섯 문항 모두 blueprint.md 기출 출처 열 "—"인 새 예상문항. 실제 기출로 표시하지 않음. key-check/variants 없음(forecast이므로 pack.json/blueprint.md로 대조).
pack.json answer_key: p6 B, p7 D, p8 E, p9 A, p10 C. source.json choice.answer와 모두 일치. 저작자 독립 재풀이 답도 모두 일치. 충돌 0, 문항 결함 0, disputed 0.
링크 경로 기준: 카드 HTML 디렉터리 `웹과제예상/13장/` → `../../복습노트/...`. 모든 앵커 id가 HTML 정리노트에 존재함을 grep으로 확인(s6-airway, s6-diffusion, s0-airway, s2-blood-supp-1, s3-vessels, s3-pacemaker, s3-cycle, s0-bloodcells).

참조 자료
- 복습노트/1117/.assets/정리노트_1117_Nervous_and_Sensory_Systems_and_Respiratory_and_Circulatory_Systems.md 1529–1708행 (#s6-airway, #s6-diffusion, #s6-diffusion-supp-1)
- 복습노트/1119/.assets/정리노트_1119_Respiratory_and_Circulatory_Systems.md 59–120(#s0-airway), 564–633(#s2-blood, #s2-blood-supp-1), 638–838행(#s3-cycle, #s3-pacemaker, #s3-vessels)
- 복습노트/1124/.assets/정리노트_1124_Respiratory_and_Circulatory_Systems_and_Immune_System.md 73–155행 (#s0-bloodcells)
- 강의노트/13장 호흡계과 순환계.pdf (pdftotext): p1 확산율 "거리의 제곱에 반비례, 표면적에 비례, 농도 기울기·온도", 공기 경로 "코-인두-후두-기관-기관지-세기관지-폐"; p3 "혈액세포들은 골수에서 생성"; p4 "산소농도가 낮아지면 신장은 적혈구생성소(EPO)를 생산하여 골수에서 적혈구 생산을 증가", 수명 120일·비장/간/골수; p5 "굴심방결절(동방결절, SA node)", 박동원세포. 방실결절 지연은 강의노트 텍스트에 없음 → 1119 정리노트 #s3-pacemaker 근거.
- 교과서/생명과학_기초와_응용_2판/13장_호흡계와_순환계.pdf: 텍스트 레이어 없음(pdftotext 22바이트), 정리노트에 인용된 쪽(p.290, p.298–300, p.303–305)으로 대체 확인.

## p6 (B) blueprint: 1117#s6-airway, 보조 1119#s0-airway
- 도식 해석: 두 입구 합류 직하 (가)=인두, 넓어진 (나)=후두, 가로 무늬 한 줄기 (다)=기관, 첫 두 갈래 (라)=기관지, 더 가는 (마)=세기관지, 끝 송이=폐포. 1117 노트 순서 목록·"꼭 기억해요"(인두→후두, 기관지→세기관지, 폐포가 마지막) 일치.
- B: 기관 = "후두에서 가슴으로 내려가는 한 줄기 관"(1117), 말발굽 모양 연골 "기관 통로 열어 두기"(1119 표). 참.
- A 인두/후두 뒤바뀜, C 기관지/세기관지 뒤바뀜, D 기관 설명을 (라)에, E 세기관지를 폐포로. 모두 거짓.
- 선택 구역: start(기호 대응이 실제 첫 조작), pitfall(기관/기관지/세기관지 + 관/주머니 구별).

## p7 (D) blueprint: 1117#s6-diffusion
- 1117 노트: 높은 산 → 농도 차이 감소; 폐렴 → 물이 참 → 거리 증가; 폐포 많음 → 표면적 넓음(#s6-airway). (다) 폐포 수 감소 → 표면적 감소.
- D만 세 쌍 일치. E는 '농도 차이 증가'로 방향 오류. 거리 지수(수업 반비례 / 강의노트·교재 제곱 반비례) 차이는 방향 동일함을 recall에 공개.
- 선택 구역: start(세 쌍 선결정).

## p8 (E, 부정형) blueprint: 1124#s0-bloodcells, 보조 1119#s2-blood
- 1124 노트: 골수 = 모든 혈구; EPO 분비 증가 → 골수 적혈구 생성 촉진; 강의노트 기준 신장이 EPO 생산; 일생 순서(골수→동맥·세동맥→모세혈관 산소 전달→파괴); 생성·파괴 속도 같음 → 산소 운반 능력 유지.
- 1119 #s2-blood-supp-1: 혈소판은 골수 유래 세포 조각, 신장 EPO → 골수.
- A–D 참, E 거짓(생성/작용 장소 뒤바뀜). 강의노트 p4로 교차 확인.
- 선택 구역: pitfall(생성 장소 vs 작용 장소).

## p9 (A, 계산) blueprint: 1119#s3-vessels
- 노트: 안정 순환 시 각 단계 평균 총유량 동일, 평균 유속 = 총유량 ÷ 총 단면적, 예제 10÷2=5, 10÷10=1.
- 재계산: 12/3=4 cm/s, 12/24=0.5 cm/s, 비 1/8. 역검산 4×3=12, 0.5×24=12.
- B 8배 빠름(한 가닥 굵기 혼동), C 곱(cm⁵/s), D 역수(s/cm), E 유속 동일 — 모두 거짓.
- 선택 구역: start(대입 식), pitfall(한 가닥 vs 총 단면적, 단위 확인).

## p10 (C) blueprint: 1119#s3-pacemaker, 보조 1119#s3-cycle
- 1119 노트: "동방결절(굴심방결절, SA node)" 동의어 표기; 순서 동방결절 → 심방 먼저 수축 → 방실결절 지연 → 전도·푸르키네 섬유 → 심실 수축; "방실결절에서 신호가 잠시 늦어지는 동안 심방이 심실 채우기를 마칠 시간을 벌어요". 강의노트 p5도 "굴심방결절(동방결절, SA node)".
- C 참(지연 제거 → 채우기 전 심실 수축). A 시작점 오류, B 지연 목적 오류(휴식), D 신호 생성 소실 오류, E 순서 역전 오류.
- 명칭 경계: 굴심방결절 = 동방결절을 recall·pitfall에 명시(blueprint 명칭 변경 항목 반영).

출처 표시: 독자용 조각에는 자료 쪽 번호를 쓰지 않음. p8 verify에 "강의노트에도 … 적혀 있어요"로 확인 내용만 적음(쪽 번호 없음).
