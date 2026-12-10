# 14장 웹과제 피드백 지침 반영 결과 (`apply`)

## 1. 핵심 결론·재사용 검증

- **실행 범위:** 사용자 승인에 따라 (1) `bio-webquiz-feedback 14장 apply` 절차에 따른 장별 원본 관찰 반영과 (2) 읽기 전용이던 [웹과제/14장/note-feedback.md](../../note-feedback.md)의 앵커 9곳·5행 오타 정정을 함께 수행했다. 기존 1124·1126 복습팩과 `webquiz-style.md` 1~4절은 변경하지 않았으며, Git 커밋·푸시는 수행하지 않았다.
- **정본 bank 재검증:** `.venv-question-bank/bin/python -B -m scripts.question_bank validate '웹과제/14장/questions.json' --complete` → `Valid: 14 questions (complete)` 통과.
- **기존 분석 보고서 재사용:** 직전 분석 보고서 [웹과제/14장/feedback/20261210-140704-71f9009a/report.md](../20261210-140704-71f9009a/report.md) (SHA256 `98823d4eba807a22ca0781f8e996f7696d9e08f269ae8745e83e778e6fc9e910`)와 핵심 원천 파일(`questions.json` `6b27e99e…`, `raw/웹과제_14장.pdf` `543ba266…`, `14강+합본.pdf` `94e1f509…`, 반영 전 `webquiz-observations.md` `b795ac1a…`, `webquiz-style.md` `31fc61d3…`)의 SHA256이 모두 일치함을 확인하고 분석 결과를 재사용했다. 기존 분석 보고서는 수정하지 않고 보존했다.
- **한계 유지:** 전 문항 무선택(`selected_option_id: null`) 및 공식 답 미확인(`official_answer: null`) 상태는 그대로 유지되며, 이번 반영은 출제 지침·기록 갱신이지 기존 학습 자료 반영이나 학습 효과 검증이 아니다.

## 2. 사용·수정 파일

| 역할 | 실제 파일 경로 | 반영 후 SHA256 | 비고 |
| --- | --- | --- | --- |
| 재사용 분석 보고서 | [웹과제/14장/feedback/20261210-140704-71f9009a/report.md](../20261210-140704-71f9009a/report.md) | `98823d4eba807a22ca0781f8e996f7696d9e08f269ae8745e83e778e6fc9e910` | 읽기 전용 보존 |
| 정본 bank | [웹과제/14장/questions.json](../../questions.json) | `6b27e99e70e3b265f42d7453ea8a9134a2c1a0181cd2da5295d0257368491c7d` | `validate --complete` 통과 |
| 장별 원본 관찰(수정) | [.agents/skills/bio-review-pack/references/webquiz-observations.md](../../../../.agents/skills/bio-review-pack/references/webquiz-observations.md) | `b47b8b8435ec75d8ef540ca26ab6fd2d967acc51521cf0d0aacb731746aab0ad` | `### 14장 원본 관찰` 절 신설 |
| 공통 출제 기준(유지) | [.agents/skills/bio-review-pack/references/webquiz-style.md](../../../../.agents/skills/bio-review-pack/references/webquiz-style.md) | `31fc61d348e083265b10f0bdf35ec95f4ac88aa76d2a7e2ca49b37132014a728` | 변경 없음 |
| 문항별 피드백(정정) | [웹과제/14장/note-feedback.md](../../note-feedback.md) | `88472acc757291d8e50af23e30805d4a1882ee754f8253a47c7e8f2aad226568` | 사용자 승인하에 5행 오타·앵커 9곳 정정 |

## 3. 적용 결과표 (`apply`)

| 장 또는 공통 변경 | 대상 파일·절 | 결과(반영 / 변경 없음 / 보류) | 근거 문항·보고서·재검토 범위 | 실제 검증 또는 보류 이유 |
| --- | --- | --- | --- | --- |
| 14장 장별 원본 관찰 | `.agents/skills/bio-review-pack/references/webquiz-observations.md` · `### 14장 원본 관찰` | **반영** | `q01`–`q14`, [20261210-140704 분석 보고서](../20261210-140704-71f9009a/report.md) (`98823d4e…`) 재사용(SHA256 일치) | `validate --complete` 통과, `### 14장 원본 관찰` 단일 헤더 확인(중복 0), 다른 장 절 무변경 확인 |
| 공통 출제 기준 | `.agents/skills/bio-review-pack/references/webquiz-style.md` · §1–§4 | **변경 없음** | `q01`·`q03`·`q10`·`q11`, [20261210-140704 분석 보고서](../20261210-140704-71f9009a/report.md) §6 재사용 | 14장 공백 4건 모두 현행 규칙으로 수용 가능하며 1회차 배합을 공통 의무로 올릴 근거 없음(`SHA256 31fc61d3…` 유지) |
| 14장 문항별 피드백 기록 정비(별도 승인) | `웹과제/14장/note-feedback.md` · 5행 및 `q01`·`q02`·`q03`·`q05`·`q06`·`q07`·`q13`·`q14` 대상 토픽 링크 | **반영** | [20261210-140704 분석 보고서](../20261210-140704-71f9009a/report.md) §6·§7 및 사용자 명시 승인 | 1124·1126 정리노트 HTML `<article class="topic" id="...">`와 19/19 링크 1:1 일치(불일치 0) 확인 |
| 14장 학습 자료 보강(1124·1126 복습팩 / 예상 v1) | `복습노트/1124`·`복습노트/1126` · `웹과제예상/14장/` | **보류** | `q11`·`q03`·`q01`·`q10` | 사용자 확정 결정(`#7`): 기존 1124·1126 복습팩 유지, 추후 기말 예상 또는 필요 시 14장 예상에서 공백 4건 집중 연습 |
