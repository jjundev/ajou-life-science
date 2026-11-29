# 최종 복습문제의 문제설명 연결

bio-problem-explain 스킬의 "실행" 1~7단계를 이 팩의 최종 복습문제에 적용한다. 절차를 여기서 다시 쓰지 않고 그 단계 번호를 가리킨다. 신규·보강 모두 전체 절차를 실행한다.

**준비** (팩 생성 시작 전, 0단계에서 확인)
- EXPLAIN_SKILL = 이 스킬의 형제 `bio-problem-explain`의 원본 절대 경로(`.agents/skills/bio-problem-explain`; `.claude/skills/` 링크 경로가 아니다).
- `EXPLAIN_SKILL/SKILL.md`와 `EXPLAIN_SKILL/scripts/mpe_cli.py`가 있어야 한다. 없으면 경로와 오류를 보고하고 팩 생성을 시작하지 않는다.

**입력**
- ABS_REVIEW = 검증·발행·MD 변환이 끝난 최종 복습문제 HTML의 절대 경로.
- REPO = 저장소 절대 경로. ABS_CLI = `EXPLAIN_SKILL/scripts/mpe_cli.py`.
- EXPLAIN_RUN = `<scratchpad>/bio-problem-explain/<range>/`(scratchpad가 없으면 `/tmp/bio-problem-explain/<range>/`). 팩마다 비어 있는 새 폴더다. 같은 range를 다시 돌리면 `<range>-2/`처럼 새 폴더를 쓴다.
- 5~8단계에 미해결 기계·내용·브라우저 검사가 있거나 0문항 팩이면 실행하지 않고 보류로 보고한다.

**메인이 하는 일** (컨텍스트 규율)
- 메인은 `EXPLAIN_SKILL/SKILL.md`만 읽는다. `references/authoring.md`는 저작 에이전트가, `references/verification.md`는 검토 에이전트가 읽는다. 메인이 두 파일·`source.json`·설명 조각·`review.json`·스크린샷을 통째로 열지 않는다.
- 메인은 CLI(`extract`, `build`, `check`, `compare-answers`, `review-merge`, `review-status`, `publish`)만 실행하고, 저작·독립 검산·`source_visual`·`content`·`browser` 검토는 모두 서브에이전트가 한다. 서브에이전트의 보고는 해설 스킬 「컨트롤러 컨텍스트와 보고 계약」의 영수증이다. 43문항짜리 표가 보고 본문으로 돌아오면 받아 적지 말고 파일로 다시 쓰게 한다.

  | 에이전트 (모델) | 메인이 넘기는 값 | 돌아오는 것 |
  |---|---|---|
  | 저작 (opus), 10문항당 1명 | EXPLAIN_SKILL, EXPLAIN_RUN, 대상 폴더, 담당 문항 id, REPO | 영수증 |
  | 독립 검산 (opus), 1명 | 문항 사본·정리노트·교과서·강의노트 경로(정답·풀이·조각은 주지 않는다) | 영수증, `independent-answers.tsv` |
  | source_visual 검토, content 검토 (opus), 각 1명 | EXPLAIN_SKILL, EXPLAIN_RUN, 대상 폴더, REPO | 영수증, `<종류>-review.json`, `<종류>-fixes.tsv` |
  | browser 검토 (sonnet), 1명 | EXPLAIN_SKILL, EXPLAIN_RUN | 영수증, `browser-review.json` |
- 검토가 fail이면 저작 에이전트에게 `<종류>-fixes.tsv` 경로만 보내 고치게 하고, build와 네 검토를 다시 한다.
- 원 복습문제 카드에서 오류가 드러나면 8b를 멈춘다. 기출 문구 교정은 아래 절의 임시 후보 검증·반영 절차를 따르고, 다른 카드 오류는 복습팩 6단계로 돌아가 4·5·8단계의 조립·검사·변환을 다시 통과시킨다. 카드가 갱신되면 새 EXPLAIN_RUN(`<range>-2/`)에서 extract부터 다시 한다. 카드 수정에 따른 재추출은 한 번만 하고, 다시 어긋나면 보류로 보고한다.

**절차** (`EXPLAIN_SKILL/SKILL.md`를 읽고 그대로 따른다)
1. `EXPLAIN_SKILL/SKILL.md`를 읽는다(`references/authoring.md`와 `references/verification.md`는 서브에이전트가 읽는다).
2. 실행 1단계: `--target ABS_REVIEW`(최종 HTML 절대 경로)로 `extract`한다. 날짜나 최신 팩 선택에 맡기지 않는다. 모든 ABS 자리는 실제 절대 경로다.
3. 실행 2~3단계: `source.json`의 전체 문항·소문항을 읽고 기출 합본·웹과제·교과서·강의노트·정리노트·`.pack/`의 해당 쪽을 실제로 대조한 뒤 `explanations/pN.html`을 쓴다. 필수 구역·선택 구역과 요약은 해설기의 `references/authoring.md`를 따른다. 객관식은 판단 기준을 먼저 제시하고 모든 선지에 적용해 선택·제외 이유를 설명하며 불필요한 반복을 덜어낸다. CLI는 설명을 자동 저작하지 않는다.
4. 실행 4단계: 정답을 보지 않은 별도 재풀이와 교과서 대조로 모든 소문항을 검산하고 `evidence/`에 둔다. 문제설명 스킬의 (A) 충돌·(B) 결함 공개·(C) 인쇄 정답 오류·(D) 기출 문구 교정을 적용한다.
5. 실행 5단계: `build` 후 `check`. build는 검토를 `not_run`으로 되돌리며 기계 통과는 정답·실화면 승인이 아니다.
6. 실행 6단계: `source_visual`/`content`/`independent`/`browser`를 실제로 수행해 `review.json`에 기록한다. 끝나면 서버를 종료한다.
7. 실행 7단계: 네 검토가 모두 `pass`일 때만 `publish`한다. 발행 뒤 최종 경로·원본 보존을 다시 확인한다. 원본이 바뀌면 extract부터, 조각이나 stage가 바뀌면 build와 전체 검토부터 다시 한다.

**보존과 산출**
- 산출은 `복습노트/<range>/문제설명_<range>_<slug>.html`과 `복습노트/<range>/.assets/`의 `문제설명_<range>_<slug>.md`, `figures_문제설명_<range>_<slug>/`, `자료_문제설명_<range>_<slug>/`다.
- 해설 단계는 설명 소유 파일만 백업·교체한다. 연습용 교정이 필요할 때는 아래 절차의 복습팩 단계에서 해당 복습문제 HTML·MD와 정답 대조 기록을 갱신한다. 정리노트·그림·`.assets/풀이기록/`은 보존하고 정리노트·복습문제에 링크를 넣지 않는다.
- 커밋·푸시는 별도 요청이 있을 때만 한다(커밋 제안은 `git add 복습노트/<range>`에 설명 파일이 포함된다). stop hook이 커밋·푸시를 요구하는 환경은 SKILL.md 「컨텍스트 규율」 5번을 따른다.

**결과 보고**
- 발행(published) 또는 보류(withheld)와 이유, HTML/MD 경로, EXPLAIN_RUN, 백업 경로, 네 검토 결과를 적는다.
- 해설 저작·검산·검토·발행 중 하나라도 실패하면 검증된 복습팩과 이전 문제설명을 그대로 두고 "복습팩 생성됨 / 문제설명 보류"로 보고한다. 독립된 다른 팩은 계속 처리한다.
- 기존 range를 전체 재생성(augment 아님)했거나 교정 복습문제를 반영한 뒤 문제설명이 보류·실패하면 보고서의 미해결에 "기존 문제설명 파일은 이전 카드 기준(stale)"이라고 적는다.

## 기출 문구의 연습용 교정

복습팩 6단계·8b와 단독 `bio-problem-explain`의 `review` 입력에 적용한다. 카드 작성자와 문항 감사 담당이 기출 합본의 해당 쪽, 독립 풀이의 이의, 교과서·강의노트, `key-check.md`를 대조한다. **기출 문구가 답 불일치 또는 유일 정답 부재의 원인이며, 최소 문구 교정으로 같은 학습 목표와 근거가 확인된 카드 정답을 유일하게 만들 수 있을 때** 적용한다. 실제 인쇄 정답 오류는 문제설명 스킬 (C)에 따르고, 교정 근거·원문 확인·유일 정답 조건을 충족하지 못한 충돌은 (A)로 보고한다.

1. **카드와 원문** — 해당 카드의 `.problem`에서 필요한 발문 또는 보기의 표현만 교정한다. 카드 ID·보기 순서·정답 번호·기출 출처는 유지한다. `<details class="original">`에 기출 번호·PDF 쪽·원 지문·보기 전체·필요한 원 그림과 인쇄 답을 넣는다. 확인한 답은 `<p><strong>인쇄 답</strong> (4)</p>`처럼 기록하고, 답 표시가 없거나 판독할 수 없으면 그 상태를 적는다. 원문 보기는 채점 속성 없는 목록으로 넣는다. 기존 `.original`의 내용이 출처 안내뿐이면 PDF에 대조한 원문으로 채운다. 예를 들어 시작 위치의 뜻이 갈린 1201 P10은 연습 발문에 ‘주로’를 넣고 최초 소화로 읽히는 원 발문과 인쇄 답을 원문 탭에 담는다.
2. **범위와 기록** — 연습용 보기별 풀이와 채점 표시를 교정본에 맞춘다. 유일 정답이 확인되면 원문에만 해당했던 `data-grade-mode="ambiguous"`·주의 문구는 연습의 채점 판정에서 걷어내고 원문의 해석 차이는 해설에 적는다. `.pack/key-check.md`에 카드 ID·원문 출처·인쇄 답 상태·교정 전후 문구·교정본 판단 답과 근거를 남긴다. 기존 인쇄 답과 독립 풀이 이의 기록을 유지한다.
3. **복습문제 후보 검증** — 메인은 날짜 폴더의 이름과 상대 리소스 경로를 유지한 임시 복사본에서 검증한다. 카드 조각이 없으면 `python3 <복습팩 스킬>/scripts/augment.py extract <날짜 폴더> <교정 작업 폴더>`로 카드와 manifest를 복원한다. `assemble.build_review`로 후보를 조립한다. 기존 팩에서 재조립 결과가 대상 밖을 바꾸면 기존 HTML에 해당 카드만 교체하고 `review_interaction.install`이 만든 채점 모델만 갱신한다. 대상 카드·채점 데이터 외의 변경이 없는지 비교하고 후보의 정리노트·복습문제 경로로 `check_html.py`와 `html2md.py --only review --check`를 실행한다. 브라우저에서 교정본 오답·정답 채점과 원문 지문·보기·인쇄 답을 확인한다.
4. **독립 재검산과 반영** — 후보의 교정 카드를 새 블라인드 사본(`IDS`)에 포함한다. 검산자에게 연습용 지문·보기·그림과 해당 단계의 허용 학습 자료를 주고, 원문 탭·인쇄 답·힌트·풀이·이전 답 기록은 사본에서 제외한다. 교정본에 유일 답이 확인되고 독립 답이 일치하면 메인이 복습문제 HTML·MD와 정답 대조 기록을 백업한 뒤 후보 파일로 반영한다. 교정이 실패하거나 반영 중 오류가 나면 검증된 이전 파일을 보존하거나 복원한다.
5. **해설 재개** — 8b나 단독 해설에서 교정했다면 이전 RUN의 판단 근거를 보존하고, 반영한 복습문제 HTML로 새 EXPLAIN_RUN에서 `extract`부터 다시 수행한다. 최종 팩 전체의 독립 재풀이와 `compare-answers` 일치, `source_visual`·`content`·`independent`·`browser` 통과를 확인한 뒤 발행한다. 답 불일치 또는 유일 답 부재가 남으면 `disputed`로 기록하고 문제설명을 보류한다.
