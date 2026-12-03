# 13장 웹과제 피드백 적용 결과

## 1. 핵심 결론·적용 범위

- **대상 및 검증:** `웹과제/13장/questions.json`에 대해 `.venv-question-bank/bin/python -B -m scripts.question_bank validate '웹과제/13장/questions.json' --complete`를 재실행해 `Valid: 12 questions (complete)`를 확인했다.
- **기존 분석 보고서 재사용:** 직전 13장 분석 보고서([20261203-130630-e5384aed/report.md](../20261203-130630-e5384aed/report.md), SHA256 `d4c29f325e3aeb80606aed5363950e1aa644b95f572a470342e7016370ae12a4`)를 보존·재사용했다. 쓰기 직전 해당 보고서 2절의 근거 파일 32건 SHA256이 현재 디스크와 32/32 일치함을 확인했다(재검토 필요 항목 없음).
- **이번 적용 내용(사용자 확정 설계 #1·#4·#7·#9 기준):**
  1. **장별 원본 관찰 반영:** [webquiz-observations.md](../../../../.agents/skills/bio-review-pack/references/webquiz-observations.md)에 `### 13장 원본 관찰` 절을 추가했다. 기존 4~9·12장 절은 변경하지 않았다.
  2. **공통 출제 기준 유지:** [webquiz-style.md](../../../../.agents/skills/bio-review-pack/references/webquiz-style.md) 1~4절은 `변경 없음`으로 유지했다.
  3. **`장마감` §1 미수록 항목 검토 규칙 배선:** 13장에서 실제 공백(`q01` 동맥혈 O₂ 정상 60% 이하 예비시스템, `q09` 정맥 엘라스틴 희소)이 응시 전 [장마감_1124_13장.md](../../../../%EB%B3%B5%EC%8A%B5%EB%85%B8%ED%8A%B8/1124/.assets/%EC%9E%A5%EB%A7%88%EA%B0%90_1124_13%EC%9E%A5.md) 21행에 이미 적혀 있었음에도 소비 스킬로 연결되지 못한 단절을 메우기 위해, `bio-webquiz-forecast`·`bio-cheatsheet`·`bio-exam-forecast` 3개 스킬의 원천 수집·설계 문서에 `장마감` §1 노트 미수록 강의노트 항목 판별 규칙을 추가했다(`pack.json`·`spec.json` 스키마 및 검사기 무변경).
  4. **13장 피드백 오기 앵커 정정(사용자 명시 승인):** [웹과제/13장/note-feedback.md](../../note-feedback.md)에서 `q02`(27행)에 `1117 #s6-diffusion`을 1차 토픽으로 추가하고, `q06`(63행)의 잘못된 `#s2-circuits-supp-1`을 `#s2-blood`·`#s2-blood-supp-1`로 정정했다.
- **비적용 경계:** 이번 적용은 지침·연결 문서 갱신이며, 기존 복습팩(`1117`·`1119`·`1124`) 본문 반영, 신규 예상문제·커닝페이퍼 생성, 학습자 이해도 검증을 뜻하지 않는다.

## 2. 재사용 근거 및 수정 파일 해시

수정 대상 파일의 해시는 **수정 후 현재 파일** 기준이며, 수정 전 원천 대조에서는 재사용 분석 보고서 2절의 32개 해시(`note-feedback.md` 수정 전 `11021d78...`, `webquiz-observations.md` 수정 전 `7462b0fb...` 포함)가 모두 일치했다.

| 역할 | 실제 파일 경로 | SHA256 | 확인·수정 내용 |
| --- | --- | --- | --- |
| 재사용 분석 보고서 | [웹과제/13장/feedback/20261203-130630-e5384aed/report.md](../20261203-130630-e5384aed/report.md) | `d4c29f325e3aeb80606aed5363950e1aa644b95f572a470342e7016370ae12a4` | 원형 보존 · 13장 전체 문항 대조·유형 집계·기출 대조 재사용 |
| 정본 bank | [웹과제/13장/questions.json](../../questions.json) | `ab1369061cf889bfce221fceacb9c0685617c0faab421374dcca9b29708f544c` | `validate --complete` 통과(12문항·59보기, 무수정) |
| 등록 기록 | [웹과제/13장/intake.md](../../intake.md) | `3a631dcfa96df8e7a0b744f355f4161af0e83aeeefe60e1fb0de485a72d7b1b4` | 예외 승인·평가 메타데이터 근거(무수정) |
| 원본 PDF | [웹과제/13장/raw/13장_웹과제.pdf](../../raw/13%EC%9E%A5_%EC%9B%B9%EA%B3%BC%EC%A0%9C.pdf) | `fcc21079c7dddf550c4c7b26c98e28271429f7aa199ef639fe121a8de7ffe3aa` | 1–12쪽 원본 확인 근거(무수정) |
| 13장 장마감 | [복습노트/1124/.assets/장마감_1124_13장.md](../../../../%EB%B3%B5%EC%8A%B5%EB%85%B8%ED%8A%B8/1124/.assets/%EC%9E%A5%EB%A7%88%EA%B0%90_1124_13%EC%9E%A5.md) | `617bcd32dd4bc0530a6992a80452fa947d7138dca6fee3e8059765986d367a07` | §1(21행) O₂ 60%·정맥 엘라스틴 미수록 근거(무수정) |
| 14장 장마감 | [복습노트/1126/.assets/장마감_1126_14장.md](../../../../%EB%B3%B5%EC%8A%B5%EB%85%B8%ED%8A%B8/1126/.assets/%EC%9E%A5%EB%A7%88%EA%B0%90_1126_14%EC%9E%A5.md) | `752730948b73c8fbeeced23cd6245de6664d87be334304aa6707c23562ca62c0` | §1 미수록 항목 구조 확인(무수정) |
| 15장 장마감 | [복습노트/1203/.assets/장마감_1203_15장.md](../../../../%EB%B3%B5%EC%8A%B5%EB%85%B8%ED%8A%B8/1203/.assets/%EC%9E%A5%EB%A7%88%EA%B0%90_1203_15%EC%9E%A5.md) | `a17d6ae8fefa3de87c1cae7f13f26ed14c661877d0177f1cb634cce1944e53df` | 범위·절 번호 불일치 구조 확인(무수정) |
| 17장 장마감 | [복습노트/1208/.assets/장마감_1208_17장.md](../../../../%EB%B3%B5%EC%8A%B5%EB%85%B8%ED%8A%B8/1208/.assets/%EC%9E%A5%EB%A7%88%EA%B0%90_1208_17%EC%9E%A5.md) | `ceb44af24f5b2d77d0049fb0942ad7ba3633c4c28fafcb3bb36db4d5d6b02109` | §1 미수록 항목·오삽입 분리 근거 확인(무수정) |
| 18장 장마감 | [복습노트/1210/.assets/장마감_1210_18장.md](../../../../%EB%B3%B5%EC%8A%B5%EB%85%B8%ED%8A%B8/1210/.assets/%EC%9E%A5%EB%A7%88%EA%B0%90_1210_18%EC%9E%A5.md) | `224ffde14a5853cb3ed0ac1223c554895d86bfb2c019ad57d08a7cdba317e968` | §1 생략 항목·표기 차이 구조 확인(무수정) |
| 공통 출제 기준 | [.agents/skills/bio-review-pack/references/webquiz-style.md](../../../../.agents/skills/bio-review-pack/references/webquiz-style.md) | `31fc61d348e083265b10f0bdf35ec95f4ac88aa76d2a7e2ca49b37132014a728` | 변경 없음(1~4절 현행 규칙 유지) |
| 장별 원본 관찰(수정) | [.agents/skills/bio-review-pack/references/webquiz-observations.md](../../../../.agents/skills/bio-review-pack/references/webquiz-observations.md) | `b795ac1af4bea7d832dd57f0127994e47c99fc027ba3b36427b25065a06d65bd` | `### 13장 원본 관찰` 절 신설(74–90행) |
| 웹과제 예상 진입점(수정) | [.agents/skills/bio-webquiz-forecast/SKILL.md](../../../../.agents/skills/bio-webquiz-forecast/SKILL.md) | `9999f9ca5b4fe213616e70ccdb57fde387cf9d0a184d53bdf7150c14d6f239c1` | 2절(25행) `장마감` §1 미수록 항목 읽기 연결 |
| 웹과제 예상 설계표(수정) | [.agents/skills/bio-webquiz-forecast/references/question-blueprint.md](../../../../.agents/skills/bio-webquiz-forecast/references/question-blueprint.md) | `18aec25cf17b186c64358df7f918597e810ff611883aa8ebfa6ca38d74475efc` | `## 장마감 미수록 항목 점검` 절 추가(68–72행) |
| 커닝페이퍼 진입점(수정) | [.agents/skills/bio-cheatsheet/SKILL.md](../../../../.agents/skills/bio-cheatsheet/SKILL.md) | `d8a1074fb823e6ab7e0cc398182f28dcf46fc7d616bd256bc8c15565be4fdb62` | 1절(39·49행) `장마감` §1 미수록 항목 검토·manifest 기록 연결 |
| 시험 예상 진입점(수정) | [.agents/skills/bio-exam-forecast/SKILL.md](../../../../.agents/skills/bio-exam-forecast/SKILL.md) | `4720ebd442ece8a3fcd88cad69546babcab5cbf131ad2a3ab9cfd2b9f1cb7ef8` | 3번(14행) `장마감` §1 미수록 항목 `policy-notes.md` 기록 연결 |
| 시험 예상 저작 규칙(수정) | [.agents/skills/bio-exam-forecast/references/authoring.md](../../../../.agents/skills/bio-exam-forecast/references/authoring.md) | `28bc9d2173d6159a4ce99fe5e63126733c1f596c1ba2c03706772734d0ca087d` | 5행 `장마감` §1 미수록·오삽입 구분 기록 연결 |
| 문항별 피드백(수정) | [웹과제/13장/note-feedback.md](../../note-feedback.md) | `5811d92f69b420fd16afa9cd2a114430dd460f977f9488a2d1d33e490e8a3fc0` | 사용자 명시 승인하에 `q02`(27행)·`q06`(63행) 대상 토픽 앵커 정정 |

## 7. 구현 인계·보류 및 적용 결과

| 구분 | 대상 파일·절 | 판정 | 적용 내용 또는 근거 | 이번 실행 검증 / 이후 확인 기준 |
| --- | --- | --- | --- | --- |
| 장별 원본 관찰 | `.agents/skills/bio-review-pack/references/webquiz-observations.md` (`### 13장 원본 관찰`) | **반영** | 13장 12문항·59보기(`q03` 4보기, `q01`·`q03` 보기 미촬영 예외 재구성), 무선택·공식 답 미확인, 유형별 집계, `13강+합본.pdf` 직접 대조(재사용·변형 5/12, 신작 7/12), 설계 포인트를 12장 절 형식으로 추가 | **이번 확인:** 1~9·12장 절 보존, 13장 절 1회만 존재, 상대 링크·문항 수·ID 대조 일치. **이후 확인:** 13장 예상·기말 생성 시 13장 관찰값 참조 |
| 공통 출제 기준 | `.agents/skills/bio-review-pack/references/webquiz-style.md` (1~4절) | **변경 없음** | 13장 문항 공백은 현행 쌍둥이·그림·상황 전이·용어 바꿔 쓰기·비교 단위 규칙으로 모두 수용되며 새 공통 의무 규칙 근거 없음 | **이번 확인:** 파일 무수정(`31fc61d3...` 유지) |
| `장마감` 사전 배선 (1) | `.agents/skills/bio-webquiz-forecast/SKILL.md` (2절) · `references/question-blueprint.md` (`## 장마감 미수록 항목 점검`) | **반영** | `장마감` §1 미수록 항목을 원천 대조해 `항목 / 원천 위치 / 처리(반영·제외 사유)`로 기록하도록 추가(`pack.json` 필드·의무 개수 추가 없음) | **이번 확인:** 기존 스키마·검사기 규격 비침해 확인. **이후 확인:** 14·15·17·18장 예상 생성 시 `blueprint.md` 점검 목록 작성 여부 |
| `장마감` 사전 배선 (2) | `.agents/skills/bio-cheatsheet/SKILL.md` (1절 39·49행) | **반영** | `장마감` §1 미수록 항목 중 생략 공지(`later`)·오삽입을 제외한 핵심 수치·성질·표기 차이를 원천 확인 후 `RUN/sources/manifest.md`에 반영 여부와 근거 쪽 기록(`spec.json` 필드 추가 없음) | **이번 확인:** 기존 `spec.json`·`stale.py` 계약 비침해 확인. **이후 확인:** 다음 장 커닝페이퍼 생성 시 `manifest.md` 반영 기록 여부 |
| `장마감` 사전 배선 (3) | `.agents/skills/bio-exam-forecast/SKILL.md` (3번) · `references/authoring.md` (5행) | **반영** | 범위 내 `장마감` §1 미수록 항목을 확인해 포함 후보와 제외 공지·오삽입을 `RUN/policy-notes.md`에 구분 기록하도록 추가 | **이번 확인:** `exam_cli.py` 입력·스키마 비침해 확인. **이후 확인:** 기말 통합 예상 실행 시 `policy-notes.md` 장별 기록 여부 |
| 피드백 앵커 정정 | `웹과제/13장/note-feedback.md` (27·63행) | **반영** | 사용자 명시 승인(#7)으로 `q02`에 `1117 #s6-diffusion` 추가, `q06`의 `#s2-circuits-supp-1` → `#s2-blood`·`#s2-blood-supp-1` 정정(`q10`은 원형 유지) | **이번 확인:** `1117` HTML `#s6-diffusion`, `1119` HTML `#s2-blood`·`#s2-blood-supp-1` 실존 확인 |
| 당황 패턴 갱신 | `.agents/skills/bio-cheatsheet/references/panic-patterns.md` | **보류** | 9·12·13장 미등록 장을 `bio-cheatsheet` 0단계가 일괄 갱신하고 `stale.py` 해시를 관리하는 자체 소유 파일 | 다음 `bio-cheatsheet` 실행 시 0단계에서 일괄 반영 |
| 기존 학습 자료·신규 세트 | `복습노트/1117`·`1119`·`1124`, `웹과제예상/13장/`, 기말 `시험예상/` | **보류** | 기존 팩 본문 반영은 전체 재생성 대상이며, 신규 예상·커닝페이퍼·기말 세트는 별도 생성 요청 범위 | 별도 요청 시 최신 `webquiz-observations.md`·`note-feedback.md`·`장마감` 배선 규칙으로 생성·검증 |
