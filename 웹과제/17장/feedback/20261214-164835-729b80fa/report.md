# 17장 웹과제 출제 지침 적용 결과

2026-12-14 16:48:35 KST · 17장 한정

[기존 분석 보고서](../20261214-164557-79c4e124/report.md)의 문항 대조와 설계 권고를 재사용했다. 이 대화에서 사용자가 선택한 A안에 따라 장별 관찰을 갱신하고 공통 규칙과 기존 학습자료는 유지했다.

| 장 또는 공통 변경 | 대상 파일·절 | 결과 | 근거 문항·보고서·재검토 범위 | 실제 검증 또는 보류 이유 |
|---|---|---|---|---|
| 17장 | [장별 관찰](../../../../.agents/skills/bio-review-pack/references/webquiz-observations.md)의 ‘17장 원본 관찰’ | 반영 | 기존 분석 14–46행, 52–84행. q01–q11을 대조하고 q03·07·09의 판독 기준과 q06의 표현을 재검토했다. | 15장과 18장 사이에 절 1개를 추가했다. 해당 절을 제외한 문서 전체가 변경 전과 바이트 단위로 일치한다. |
| 공통 | [출제 기준](../../../../.agents/skills/bio-review-pack/references/webquiz-style.md) 25–27·38–43·85–89행 | 변경 없음 | 그림 수록과 필수 판독, 관찰과 결론, 발문에 없는 조건을 기존 규칙에서 이미 구분한다. | 분석 당시 SHA256과 일치한다. 기존 1~3장 통계와 공통 배합을 보존했다. |

## 검증 기록

- 적용 전후 `.venv-question-bank/bin/python -B -m scripts.question_bank validate 웹과제/17장/questions.json --complete` 통과. 11문항 모두 1점, 4보기 5개와 5보기 6개로 총 50보기다. 선택 표시·공식 답이 없고 제출 단계는 미상이다. 기출 재사용률은 원문 미확보로 집계하지 않았다.
- 부정형 q05, 수치 계산 q02·08, 그림 수록 q03·07·09, 제시된 자료에서 판독 필요 q03·07을 대조했다. q03은 상한에서의 경계 판단이다. q07은 사례 회상도 가능하지만 문제 안의 근거는 두 선에 있다. q09는 III형이 명시돼 있다. q06의 모호성 표시는 유지했다.
- 신규 절의 문항 ID, 표의 수와 ID 목록, 상대 링크 5개, 제목 중복 여부, 다른 장 보존을 검사했다. `git diff --check`를 통과했다.
- 차기 생성물 검토에서는 q07의 같은 해 처리구 비교와 한 구역의 시점 비교, q04의 배출과 축적, q03·08의 개체당과 전체 단위, q06의 행동 조건을 구분하는지 확인한다. 기존 노트나 문제를 재생성하지 않았으며 학습 효과를 검증한 결과는 없다.

## 분석 재사용과 근거 무결성

[분석 보고서](../20261214-164557-79c4e124/report.md) 88행 이하의 근거 목록 63개를 적용 직전에 대조했다. 62개가 일치했다. 유일한 차이는 장별 관찰 문서에 커밋 `50aa41e4`로 18장 절이 추가된 것이다. 직전 버전이 분석 당시 해시와 일치하고 18장 추가 전 본문이 보존됐음을 확인했다. 최신 문서에 17장 절이 없음을 확인하고 기존 보고서를 보존했다.

| 자료·위치 | SHA256 |
|---|---|
| `웹과제/17장/feedback/20261214-164557-79c4e124/report.md` | `e26782af979edf6deaf584858e1aebe87e3d5515f2029ad1866f19026e4252b1` |
| `.agents/skills/bio-review-pack/references/webquiz-observations.md · 분석 시점` | `09b40f999ea89ff89cf35b0c6d67925cdc764f7ee711de1548276ead2dbdc0a2` |
| `.agents/skills/bio-review-pack/references/webquiz-observations.md · 적용 직전` | `f890d5afeadb834c4a5726cfcb1e44dbb632023a0b05f6c08d04f364677718ce` |
| `.agents/skills/bio-review-pack/references/webquiz-observations.md · 적용 후` | `b50e6991623c52917ee0ad65f5019334e8c727228349c8d2263c48035082d92f` |
| `.agents/skills/bio-review-pack/references/webquiz-style.md` | `ec619bda45e50c5830d495d4377c88ff5dafb0214e1da60b76cd27ea7f36450a` |
| `웹과제/17장/questions.json` | `542c6cea3e0056e7424e036396cae59b82f7c36ad9b90be22036336333a3fbc8` |
| `웹과제/17장/intake.md` | `6049af8dcc2470f3a678d956aa12eb3aa8fbb87cf3e81b884f73f41474e36181` |
| `웹과제/17장/note-feedback.md` | `3a1297271ca54725deb34a2bf7321d0de838d5eb8d402c80b61cc9341dc337d4` |
| `웹과제/17장/raw/웹과제_17장.pdf` | `08f339a90837f699305d7c060804b9642f85affc0e2ff67c2d36916f6718b9b4` |
| `.agents/skills/bio-webquiz-feedback/references/apply.md` | `0bb823589e4ba8d0f77f7ba478b05be24ed3f2fc325d513b12922f8c9dac12ea` |
| `.agents/skills/bio-webquiz-feedback/references/report-format.md` | `1b0ebb11d8fce8da4425f888d743510a87a14d1e435ebba99aa84b622c5c528e` |
