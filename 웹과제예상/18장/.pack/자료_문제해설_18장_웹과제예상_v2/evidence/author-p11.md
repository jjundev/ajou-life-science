# 저작 근거 기록 (18장 웹과제 예상 v2 · p11–p15)

- 대상 소스: `/Users/hyunjun_macbook_pro/.gemini/antigravity/brain/f76f8a92-ab09-47fa-afb9-8402e451f649/scratch/bio-problem-explain/18장-v2/forecast-18장-웹과제예상_v2/source.json`
- 대조 자료:
  - `/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/웹과제예상/18장/.pack/v2/pack.json`
  - `/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/웹과제예상/18장/.pack/v2/blueprint.md`
  - `/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/.assets/정리노트_1210_Ecosystems_and_Climate_Change.md`
  - `/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/복습노트/1210/정리노트_1210_Ecosystems_and_Climate_Change.html` (앵커 존재 확인: `s2-trophic-cascade`, `s3-biogeochemical`, `s2-biomagnification`, `s3-climate-seasons`, `s3-global-warming`)
  - `/Users/hyunjun_macbook_pro/Documents/Univ/생명과학/웹과제/18장/note-feedback.md`

## 문항별 대조 결과

| 문항 | pack.json 정답 | source.json 정답 | 독립 재풀이 | 충돌/결함 | 근거 위치(내부 기록) | 연결 앵커 |
|---|---|---|---|---|---|---|
| p11 | E | E | E | 없음 | 정리노트 1210 `s2-trophic-cascade` (18장 p2), 웹과제 18장 `note-feedback.md` q07 (교재 18장 p.423·PDF 12쪽, 강의노트 18장 PDF 2쪽) | `#s2-trophic-cascade` |
| p12 | C | C | C | 없음 | 정리노트 1210 `s3-biogeochemical`·`s2-biomagnification` (18장 p2), 웹과제 18장 `note-feedback.md` q08 (강의노트 18장 PDF 1쪽, STT 1210 139·141행) | `#s3-biogeochemical`, `#s2-biomagnification` |
| p13 | A | A | A | 없음 | 정리노트 1210 `s3-climate-seasons` (18장 p2), `source.json` p13 SVG 좌표 판독(태양 x=170, 위치 나 중심 x=276, 북극 N=(291,63) 태양 반대쪽) | `#s3-climate-seasons` |
| p14 | B | B | B | 없음 | 정리노트 1210 `s3-climate-seasons` (18장 p2) | `#s3-climate-seasons` |
| p15 | D | D | D | 없음 | 정리노트 1210 `s3-global-warming` (18장 p2), 웹과제 18장 `note-feedback.md` q06 (강의노트 18장 PDF 2쪽, STT 1210 165행) | `#s3-global-warming` |

## 형식·규칙 점검

- 5문항 모두 필수 구역 순서(`understand → recall → [start] → solve → verify → [pitfall] → [retry]`)와 `<div class="sum" hidden>` 준수.
- `solve`·`verify` 모두 `<div data-subpart="main">` 단일 표지 사용.
- 부정형 문항(p14)의 `understand`에 `<strong>옳지 않은 것</strong>` 강조 및 `solve` 결론에 질문 방향 명시.
- 도식 판독 문항(p13)에 `start` 구역으로 자전축 기울기 판독 첫 줄 제공.
- 해설 본문·요약에 자료 위치 출처(`교재 p.xxx`, `강의노트 p.x`) 및 `pack.json` 금지어 미포함 확인.
