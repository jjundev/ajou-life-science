# 15장 웹과제 피드백 지침 반영 결과 (`apply`)

## 1. 핵심 결론·재사용 검증

- **실행 범위:** 사용자 승인(“추천대로 구현해줘”, `#5=observations + style + problem-selection`, `#6=함께 정정`, `#7=기존 복습팩 유지, 기말 시험예상에 공백 집중 반영`)에 따라 (1) `bio-webquiz-feedback 15장 apply` 절차에 따른 15장 장별 원본 관찰 및 `webquiz-style.md` §3 `그림` 보강, (2) 승인된 `problem-selection.md` §6 보강, (3) `웹과제/15장/note-feedback.md` 5행 문구 불일치 정정을 수행했다. 기존 `복습노트/1201`·`1203` 복습팩은 수정하지 않았으며, Git 커밋·푸시는 수행하지 않았다.
- **정본 bank 재검증:** `.venv-question-bank/bin/python -B -m scripts.question_bank validate '웹과제/15장/questions.json' --complete` → `Valid: 14 questions (complete)` 통과.
- **기존 분석 보고서 재사용:** 직전 분석 보고서 [웹과제/15장/feedback/20261210-141545-f6d06b3c/report.md](../20261210-141545-f6d06b3c/report.md) (SHA256 `9864a594d46d2b2d3ba4bcd0e9ed88054e6eaa3f5d0859e6d8e3077ebbabf80b`)와 핵심 원천·반영 전 대상 파일(`questions.json` `528dce5f…`, `raw/웹과제_15장.pdf` `bf9ae273…`, `15강+합본.pdf` `25c49c42…`, 반영 전 `webquiz-observations.md` `b47b8b84…`, `webquiz-style.md` `31fc61d3…`, `problem-selection.md` `4043bc03…`, `note-feedback.md` `9d9d36fa…`)의 SHA256이 모두 일치함을 확인하고 분석 결과를 재사용했다. 기존 분석 보고서는 수정하지 않고 보존했다.
- **한계 유지:** 전 문항 무선택(`selected_option_id: null`) 및 공식 답 미확인(`official_answer: null`) 상태는 그대로 유지된다. 이번 반영은 출제 지침·기록 갱신이며 기존 학습 자료 반영이나 학습 효과 검증이 아니다.

## 2. 사용·수정 파일

| 역할 | 실제 파일 경로 | 반영 후 SHA256 | 비고 |
|---|---|---|---|
| 재사용 분석 보고서 | [웹과제/15장/feedback/20261210-141545-f6d06b3c/report.md](../20261210-141545-f6d06b3c/report.md) | `9864a594d46d2b2d3ba4bcd0e9ed88054e6eaa3f5d0859e6d8e3077ebbabf80b` | 읽기 전용 보존 |
| 정본 bank | [웹과제/15장/questions.json](../../questions.json) | `528dce5f7fc3ea8c74da69fd75d652aff18b566a66189d69bf65663cc74be97f` | `validate --complete` 통과 |
| 장별 원본 관찰(수정) | [.agents/skills/bio-review-pack/references/webquiz-observations.md](../../../../.agents/skills/bio-review-pack/references/webquiz-observations.md) | `09b40f999ea89ff89cf35b0c6d67925cdc764f7ee711de1548276ead2dbdc0a2` | `### 15장 원본 관찰` 절 신설 (+16행) |
| 공통 출제 기준(수정) | [.agents/skills/bio-review-pack/references/webquiz-style.md](../../../../.agents/skills/bio-review-pack/references/webquiz-style.md) | `ec619bda45e50c5830d495d4377c88ff5dafb0214e1da60b76cd27ea7f36450a` | 3절 `그림` 42행에 되먹임 화살표 생략 변형 1문장 추가 |
| 문항 감사·변형(수정) | [.agents/skills/bio-review-pack/references/problem-selection.md](../../../../.agents/skills/bio-review-pack/references/problem-selection.md) | `635392c9de575596cf4f3cbc94dd8484197900296d500f9c54ab7c7d37436660` | 6절 107행에 `partB` 0문항 토픽 검토 1문장 추가 |
| 문항별 피드백(정정) | [웹과제/15장/note-feedback.md](../../note-feedback.md) | `c583444fa48f9cb11aaade88d51267ffcc57568aa78c45f27d52494f98b9d7d9` | 사용자 승인하에 5행 `7문항(... 8문항)` → `8문항` 정정 |

## 3. 적용 결과표 (`apply`)

| 장 또는 공통 변경 | 대상 파일·절 | 결과(반영 / 변경 없음 / 보류) | 근거 문항·보고서·재검토 범위 | 실제 검증 또는 보류 이유 |
|---|---|---|---|---|
| 15장 장별 원본 관찰 | `.agents/skills/bio-review-pack/references/webquiz-observations.md` · `### 15장 원본 관찰` | **반영** | `q01`–`q14`, [20261210-141545 분석 보고서](../20261210-141545-f6d06b3c/report.md) (`9864a594…`) 재사용(SHA256 일치) | `validate --complete` 통과, `### 15장 원본 관찰` 단일 헤더(`count=1`) 확인, 기존 4~14장 절 diff 0, 문항 수(14)·보기 수(68)·ID(`q01`~`q14`) 대조 완료 |
| 공통 출제 기준 (`그림`) | `.agents/skills/bio-review-pack/references/webquiz-style.md` · 3절 `그림` (42행) | **반영** | `q09` vs `1203` P27, [20261210-141545 분석 보고서](../20261210-141545-f6d06b3c/report.md) §6 제안 3 | 1문장 최소 추가 및 기존 `그림` 규칙 무변경 확인(`git diff`). 이후 조절 경로 그림 변형 설계(`variants.md`·`blueprint.md`)에서 화살표 생략 도식 적용 여부로 확인 예정(대표 비교 사례: `1203` P27 억제 표지 포함 vs `q09` 정방향 도식) |
| 공통 출제 기준 (`용어 바꿔 쓰기`·`비교 단위`) | `.agents/skills/bio-review-pack/references/webquiz-style.md` · 3절 (59~90행) | **변경 없음** | `q01`·`q05`·`q07`·`q08`·`q09`, [20261210-141545 분석 보고서](../20261210-141545-f6d06b3c/report.md) §6 | 현행 규칙으로 15장 용어·경계 공백을 수용 가능해 중복 규칙 미추가 |
| 문항 감사·변형(`partC` 대상, 별도 승인) | `.agents/skills/bio-review-pack/references/problem-selection.md` · 6절 (107행) | **반영** | `q07` vs `1201` `#s0-nutrition`·`#s0-vitamins`(`partB`/`partC` 0문항), [20261210-141545 분석 보고서](../20261210-141545-f6d06b3c/report.md) §6 제안 2 및 사용자 승인(`#5`) | 1문장 최소 추가(의무 하한 없음 명시) 및 기존 6절 계약 보존 확인(`git diff`). 이후 `bio-review-pack` 실행 시 `RUN/variants.md`에서 `partB` 0문항 토픽 검토 여부로 확인 예정 |
| 15장 문항별 피드백 기록 정비(별도 승인) | `웹과제/15장/note-feedback.md` · 5행 | **반영** | `q01`·`q03`·`q05`·`q07`·`q08`·`q12`·`q13`·`q14`, [20261210-141545 분석 보고서](../20261210-141545-f6d06b3c/report.md) §2·§7 및 사용자 승인(`#6`) | 5행 부정형 문항 수(`8문항`)와 `questions.json` 원문 전수 집계(8/14) 일치 확인 |
| 15장 학습 자료 보강(`1201`·`1203` 복습팩 / 기말 `시험예상`) | `복습노트/1201`·`복습노트/1203` · `시험예상/` | **보류** | `q05`·`q07`·`q08`·`q09`·`q14` 공백 | 사용자 확정 결정(`#7`): 기존 `1201`·`1203` 복습팩은 유지하고 추후 기말 `시험예상` 생성 시 15장 공백 항목 집중 반영 |
