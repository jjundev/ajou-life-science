# 1210 문제설명 브라우저 및 시각 검토 기록

- 대상 HTML: `stage/aa5a36819544417daad9951c14e65165/문제설명_1210_Ecosystems_and_Climate_Change.html` (`sha256: 9f35a51f37f0611618f1260de13c99c8645603959ff0df91daecacca7dda4083`)
- 공식 CLI 실행: `mpe_cli.py browser --run ...\1210 --shots` → `evidence/explain-browser.json` `pass` (6회, 1280×900·1024×768·375×812 × light/dark, 문항 `p1`~`p12`, 실패 0건)
- 콘솔 오류 0, KaTeX 오류 0, 로컬 4xx/누락 자원 0, 외부 요청 차단 0, 문서 가로 넘침 0.

## 직접 시각 열람 결과
- `browser-shots/` 12장(`1280x900`, `1024x768`, `375x812` × `light`/`dark` × `p1`, `p4`) 전량 직접 열람:
  - 1280×900 / 1024×768에서 좌측 목차 + 본문 왼쪽 문제 패널(`문제 | 원문` 탭) 기본 동시 열림, 간격·정렬 정상, 겹침·잘림 없음.
  - 375×812에서 `문제 보기/접기` 토글이 해설 위에 위치하며 가로 넘침 0, 라이트/다크 대비 양호.
- 추가 화면(표·SVG·요약·패널·확대) 직접 확인:
  - `p2` 표: 데스크톱 문제 패널과 375×812 모바일 모두 잘림·가로 넘침 없이 깔끔하게 렌더.
  - `p4`(에너지 흐름 도식), `p6`(생태 피라미드), `p11`(자전축 23.5° 기울기와 태양 빛 입사각) SVG: light/dark 모두 `currentColor` 및 강조색이 선명하고 글자 겹침·잘림 없음. 세 도식 모두 클릭 시 `<dialog class="sheet figure-sheet">`(1100px) 확대 및 `Escape` 닫힘 확인.
  - 우측 요약 패널(`#panel-right`): 고정 제목 `페이지 요약` 아래 `판단 기준`/`답` 등 요약부터 표시되며 중앙 문항 제목 반복 없음(`p1`~`p12` 전환 후에도 동일).
  - 간격·수식·판정 카드: 구역 `margin-top: 24px`·`padding-top: 24px`, `h4 margin-bottom: 12px`, `p1`~`p12` 전 문항 `solve` 보기 판정이 회색 `.verdict-card`로 표시되고 결론 문단은 카드 밖 유지. 인라인 KaTeX 스크롤 컨테이너 0, 디스플레이 수식 넘침 0.
  - 문제 패널 3방식 전환: `left` → `right`(우측 요약 패널과 동시 열림 확인) → `float`(이동·화면 안 clamp 및 `od-panels:explain:v2:prob` 저장 확인) → `left` 복귀 정상. 원문 탭 전환(`#tab-original`) 정상.

## 링크 대조 (`복습노트/1210` 발행 폴더 기준)
- 총 22개 상대 링크(원 문제 `복습문제_1210_Ecosystems_and_Climate_Change.html#p1`~`#p12`, 정리노트 `정리노트_1210_Ecosystems_and_Climate_Change.html` 및 `p8`의 `../1201/정리노트_1201_Animal_Nutrition.html#s0-vitamins`) 모두 실제 파일과 목표 `id` 앵커 존재 확인.

## 결함
- 없음.
