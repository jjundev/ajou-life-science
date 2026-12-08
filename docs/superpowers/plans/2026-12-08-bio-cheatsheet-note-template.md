# `bio-cheatsheet` 정리노트 HTML 형식 통일 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** `.agents/skills/bio-cheatsheet`의 출력 형식을 `bio-review-pack`의 정리노트 HTML(`assets/note-template.html`)과 완전히 동일하게 전환하고, 본문 구조를 **함정 우선 판별 카드 + 우측 라우터(`.sum`)** 모델로 개편한다.

**Architecture:** `bio-cheatsheet/assets/note-template.html`을 `../../bio-review-pack/assets/note-template.html` 심링크로 공유(`bio-preview-note` 패턴)하고 기존 A4 2단 템플릿·Chrome 쪽 나눔·PDF 출력을 제거한다. `build.py`는 `spec.json` 스키마를 유지한 채 구역 조각(`<article class="topic" id="sec-NN" data-label="...">`)을 고정 구역(`s-check`)과 본문 구역(`s-main`) 2개 `<section>`으로 묶어 템플릿 슬롯에 채우며, `extract.py`와 `check.py`, `SKILL.md`, `references/*`를 새 마크업과 검증 규칙에 맞게 갱신한다.

**Tech Stack:** Python 3 (stdlib only: `pathlib`, `json`, `re`, `html`, `argparse`, `unittest`), `bio-review-pack/assets/note-template.html` (Pretendard, KaTeX, 좌우 drawer 패널, 1화면 1토픽 페이저, `od-theme`).

**Spec:** 본 대화의 `/grill-yourself` 설계(결정 `#0~#8`, `#1~#3` 기본값 확정) 및 `/lateral` (`inversion`) 본문 설계(방향 1 "함정 우선 · 판별 카드형" + 방향 3 "우측 라우터 + 역방향 단서형" 조합).

## Global Constraints

- `bio-review-pack/assets/note-template.html` 원본 파일은 수정하지 않는다(심링크로 무수정 공유).
- 산출물은 `웹과제예상/커닝페이퍼/<N>장/cheatsheet_<N>장.html` 단일 HTML이다(`cheatsheet_<N>장.pdf` 자동 생성 및 Chrome 쪽 나눔 제거).
- `spec.json` 스키마(`chapter`, `title`, `sections[{label, traps, terms, sources}]`, `chapter_terms`, `later`, `basis`)는 `stale.py` 호환을 위해 변경하지 않는다.
- 상태 저장 키 분리: `body[data-range="cheatsheet-<N>장"]`, `BRAND="커닝페이퍼"`, 테마(`od-theme`)는 정리노트와 공유.
- 커닝페이퍼 본문 불변 원칙 유지: 강의·과정 순서, 원천 사실만 수록, `정답`·`(1)~(5)` 금지, 함정별 `<!-- 출처: … -->` 필수, 유니코드 화학식(`CO₂`, `NAD⁺`), SVG 하드코딩 색 금지 및 ID 유일성.
- 기존 `웹과제예상/커닝페이퍼/2장~9장/` 파일은 이 계획에서 건드리지 않는다.

## Review Focus

- 구형 A4 시트(`<section class="sec">`)에 `extract.py`(refresh 모드)를 실행했을 때 모호한 오류 대신 구형 형식 안내와 전체 재생성 권고 `BuildError`를 내야 한다 → Task 3에서 테스트 고정.
- `spec.json`에 `traps: false` 고정 구역이나 `traps: true` 본문 구역 중 한쪽이 비어 있을 때 빈 `<section>`이나 빈 TOC 링크가 생성되지 않아야 한다 → Task 2에서 테스트 고정.
- 우측 라우터(`.sum`)에 존재하지 않는 구역 앵커(`<a href="#sec-99">`)가 들어갔을 때 `check.py`가 깨진 내부 링크로 잡아야 한다 → Task 4에서 테스트 고정.
- 본문 구역(`traps: true`)에서 `.layer.warn`이 `.layer.formal`보다 뒤에 오거나 `table.pairs tbody tr` 중 일부만 `<!-- 출처: -->`가 누락됐을 때 `check.py`가 위반으로 잡아야 한다 → Task 4에서 테스트 고정.
- `spec["title"]`/`subtitle`에 HTML 특수문자(`<`, `&`, `"`)가 있거나 `basis`가 빠진 dict로 `build.render()`를 호출해도 예외나 마크업 깨짐 없이 이스케이프 렌더링되고 `check.py`가 `basis` 누락을 잡아야 한다 → Task 2에서 테스트 고정.

---

## File Structure

| 파일 | 역할 | 변경 |
|---|---|---|
| `.agents/skills/bio-cheatsheet/assets/cheatsheet-template.html` | 구형 A4 2단 템플릿 | 삭제 |
| `.agents/skills/bio-cheatsheet/assets/note-template.html` | `../../bio-review-pack/assets/note-template.html` 심링크 | 생성 |
| `.agents/skills/bio-cheatsheet/scripts/build.py` | `spec.json` + `<article class="topic">` 조각 → `note-template.html` 슬롯 조립 | 수정 |
| `.agents/skills/bio-cheatsheet/scripts/extract.py` | 완성 HTML → `NN.html` 조각 역추출 + 구형 A4 감지 | 수정 |
| `.agents/skills/bio-cheatsheet/scripts/check.py` | 템플릿 구조·함정 우선·우측 라우터·사실 규칙 기계 검사 | 수정 |
| `.agents/skills/bio-cheatsheet/SKILL.md` | 스킬 실행 절차·산출물·refresh 모드 문서 | 수정 |
| `.agents/skills/bio-cheatsheet/references/content-rules.md` | 새 조각 마크업·함정 우선·우측 라우터 규칙 | 수정 |
| `.agents/skills/bio-cheatsheet/references/section-brief.md` | 구역 작성 서브에이전트 브리프 | 수정 |
| `.agents/skills/bio-cheatsheet/references/review-brief.md` | 사실 리뷰 서브에이전트 브리프 | 수정 |
| `.agents/skills/bio-cheatsheet/tests/_util.py` | 테스트 공통 경로 (`TEMPLATE`, `REVIEW_TEMPLATE`) | 수정 |
| `.agents/skills/bio-cheatsheet/tests/fixtures/mini/sections/01.html~03.html` | 신형 `<article class="topic">` 미니 픽스처 | 수정 |
| `.agents/skills/bio-cheatsheet/tests/test_skill_files.py` | 심링크·문서 참조 경로 테스트 | 수정 |
| `.agents/skills/bio-cheatsheet/tests/test_build.py` | 조립·그룹핑·슬롯 치환·이스케이프 테스트 | 수정 |
| `.agents/skills/bio-cheatsheet/tests/test_extract.py` | 역추출·왕복·구형 A4 감지 테스트 | 수정 |
| `.agents/skills/bio-cheatsheet/tests/test_check.py` | 구조·함정 순서·출처·우측 라우터·SVG 검사 테스트 | 수정 |

---

### Task 1: 템플릿 심링크 교체 및 테스트 공통 경로·미니 픽스처 전환

**Files:**
- Delete: `.agents/skills/bio-cheatsheet/assets/cheatsheet-template.html`
- Create (symlink): `.agents/skills/bio-cheatsheet/assets/note-template.html` → `../../bio-review-pack/assets/note-template.html`
- Modify: `.agents/skills/bio-cheatsheet/tests/_util.py:1-18`
- Modify: `.agents/skills/bio-cheatsheet/tests/test_skill_files.py:1-33`
- Modify: `.agents/skills/bio-cheatsheet/tests/fixtures/mini/sections/01.html`, `02.html`, `03.html`

**Interfaces:**
- Consumes: `.agents/skills/bio-review-pack/assets/note-template.html`
- Produces:
  - `_util.TEMPLATE: Path` (`SKILL / "assets" / "note-template.html"`)
  - `_util.REVIEW_TEMPLATE: Path` (`SKILL.parent / "bio-review-pack" / "assets" / "note-template.html"`)
  - 미니 픽스처 조각 계약: 각 파일은 정확히 1개의 `<article class="topic" id="sec-NN" data-label="…">`와 맨 끝 `<div class="sum" hidden>`을 포함.

- [ ] **Step 1: Write the failing template symlink test in `tests/test_skill_files.py`**

`tests/_util.py`에 `TEMPLATE = SKILL / "assets" / "note-template.html"`과 `REVIEW_TEMPLATE = SKILL.parent / "bio-review-pack" / "assets" / "note-template.html"`을 정의하고, `tests/test_skill_files.py`에 아래 테스트를 추가한다:

```python
def test_note_template_symlink(self):
    self.assertTrue(TEMPLATE.is_symlink())
    self.assertEqual(os.readlink(TEMPLATE), "../../bio-review-pack/assets/note-template.html")
    self.assertEqual(TEMPLATE.resolve(), REVIEW_TEMPLATE.resolve())
    self.assertFalse((SKILL / "assets" / "cheatsheet-template.html").exists())
```

- [ ] **Step 2: Run test to verify it fails**

Run: `python3 -m unittest .agents/skills/bio-cheatsheet/tests/test_skill_files.py -v`
Expected: FAIL (`test_note_template_symlink` fails because `note-template.html` symlink does not exist and `cheatsheet-template.html` still exists).

- [ ] **Step 3: Replace template with symlink and update mini fixture sections**

1. `git rm .agents/skills/bio-cheatsheet/assets/cheatsheet-template.html` 후 `ln -s ../../bio-review-pack/assets/note-template.html .agents/skills/bio-cheatsheet/assets/note-template.html` 실행.
2. `tests/fixtures/mini/sections/01.html` (`id="sec-01"`, `data-label="① 시험장 체크"`, `traps: false`), `02.html` (`id="sec-02"`, `data-label="② 용어 바꿔 부르기"`, `traps: false`), `03.html` (`id="sec-03"`, `data-label="③ 미니 구역"`, `traps: true`)을 신형 마크업으로 교체:
   - `01.html`: `<h3>① 시험장 체크</h3>`, `.layer.formal`(본문에 `"1장"` 포함), `<div class="sum" hidden>`(`.sum-lead` + `dl.terms`).
   - `02.html`: `<h3>② 용어 바꿔 부르기</h3>`, `.layer.formal`(본문에 `"전자전달사슬"` 포함), `<div class="sum" hidden>`(`.sum-lead` + `dl.terms`).
   - `03.html`: 앞 주석 `<!-- 출처: 복습노트/0922 정리노트 L122 -->`, `<h3>③ 미니 구역</h3>`, `.tags`(`<span class="tag">교수님 강조</span>`), `.layer.warn` 먼저(`<table class="pairs">` `tbody`에 `<!-- 출처: 복습노트/0922 정리노트 L122 -->` 바로 아래 `<tr>` 1행: `동원체로 붙은 두 가닥` | `<del>상동염색체</del>` | `자매염색분체`), `.layer.formal` 다음(`ol.chain`에 `CO₂` → `포도당`), `.layer.prof.later`(`<span class="badge">교수님: 몰라도 됨</span> 세부 효소 이름.`), 맨 끝 `<div class="sum" hidden>`(`.sum-lead` + `dl.terms` + `<p class="define"><strong>혼동 주의 →</strong> <a href="#sec-02">② 용어 바꿔 부르기</a></p>`).
3. `tests/_util.py`에서 미사용 `CHROME`, `HAS_CHROME`, `HAS_POPPLER` 제거.

- [ ] **Step 4: Run test to verify symlink test passes**

Run: `python3 -m unittest .agents/skills/bio-cheatsheet/tests/test_skill_files.py -k test_note_template_symlink -v`
Expected: PASS.

- [ ] **Step 5: Commit**

```bash
git add .agents/skills/bio-cheatsheet/assets .agents/skills/bio-cheatsheet/tests/_util.py .agents/skills/bio-cheatsheet/tests/test_skill_files.py .agents/skills/bio-cheatsheet/tests/fixtures/mini/sections
git commit -m "refactor(bio-cheatsheet): symlink note-template and update mini fixtures"
```

---

### Task 2: `scripts/build.py` — `note-template.html` 슬롯 조립기로 개편

**Files:**
- Modify: `.agents/skills/bio-cheatsheet/scripts/build.py:1-198`
- Modify: `.agents/skills/bio-cheatsheet/tests/test_build.py:1-144`

**Interfaces:**
- Consumes: `assets/note-template.html` (10개 슬롯: `PAGE_TITLE`, `BRAND`, `DESCRIPTION`, `TOC`, `TITLE`, `SUBTITLE`, `SECTIONS`, `FOOTER`, `SCRIPTS`, `RANGE`)
- Produces:
  - `TEMPLATE: Path` (`SKILL / "assets" / "note-template.html"`)
  - `class BuildError(Exception)`
  - `load_template(path: Path = TEMPLATE) -> str`
  - `label_of(fragment: str) -> str` (`<article class="topic" ... data-label="...">`에서 `data-label` 추출, HTML 언이스케이프 및 공백 정규화)
  - `load_fragments(spec: dict, sections_dir: Path) -> list[str]` (조각마다 `<article class="topic"` 정확히 1개 검증, `spec["sections"]` 순서 반환)
  - `render(template: str, spec: dict, frags: list[str]) -> str` (`s-check`/`s-main` 그룹핑, 빈 그룹 생략, 슬롯 치환 및 미치환 슬롯 검증)
  - `build(spec_path: Path, sections_dir: Path, out_dir: Path) -> Path` (`OUT_DIR/cheatsheet_<N>장.html` 단일 파일 출력)
  - `main(argv=None) -> int` (CLI: `build.py SPEC SECTIONS_DIR OUT_DIR`)

- [ ] **Step 1: Write failing tests in `tests/test_build.py`**

기존 A4/Chrome 쪽 나눔 테스트를 교체해 아래 테스트를 작성한다:
- `test_render_slots_and_groups`: `MINI` 픽스처로 `render()` 실행 → 미치환 `{{...}}` 없음, `<strong class="brand">커닝페이퍼</strong>`, `data-range="cheatsheet-9장"`, `<title>9장 미니 시험 커닝페이퍼</title>`, `<h1>9장 미니 시험</h1>`, `<a href="#s-check">시험 준비</a><a href="#s-main">9장 미니 시험</a>`, `<section id="s-check">`에 ①②, `<section id="s-main">`에 ③ 포함, `<footer>`에 `2026-10-07`과 `1장` 포함.
- `test_render_omits_empty_group`: 모든 구역이 `traps: true`이면 `id="s-check"`와 `#s-check` TOC 링크가 없고 `s-main`만 존재; 모두 `traps: false`이면 `s-check`만 존재.
- `test_render_escapes_special_chars_and_missing_basis`: `title`에 `A & B <C>`가 들어가고 `basis`가 없어도 `render()`가 예외 없이 이스케이프(`A &amp; B &lt;C&gt;`)된 HTML을 생성.
- `test_order_by_spec` 및 `test_missing_and_extra_fragments_fail`: `load_fragments()`가 앞 출처 주석을 보존하고 누락·여분·중복 라벨·`<article class="topic"` 개수 불일치 시 `BuildError` 발생.
- `test_build_writes_html_only`: `build()`가 `cheatsheet_9장.html`만 쓰고 `.pdf`는 생성하지 않음.

- [ ] **Step 2: Run test to verify it fails**

Run: `python3 -m unittest .agents/skills/bio-cheatsheet/tests/test_build.py -v`
Expected: FAIL (`label_of` / `render` signature and markup mismatch).

- [ ] **Step 3: Implement `scripts/build.py`**

`scripts/build.py`에서 Chrome·PDF·쪽 나눔 코드(`CHROME`, `PAGE1_MARK`, `TAIL_MARK`, `MAX_PAGES`, `Template`, `_page`, `parse_overflow`, `chrome_overflow`, `paginate`, `print_pdf`)를 제거하고 위 Interfaces 시그니처대로 구현한다:
- `SLOT_RE = re.compile(r"\{\{([A-Z_]+)\}\}")`로 모든 슬롯 치환; 누락 슬롯이 있으면 `BuildError`.
- `label_of(fragment)`는 `<article\b[^>]*\bclass="topic"[^>]*\bdata-label="([^"]+)"` (속성 순서 무관하게 `article` 시작 태그에서 `data-label` 추출)를 파싱해 `html.unescape` + 공백 정규화.
- `render(template, spec, frags)`는 `spec["sections"]`의 `traps` 값(`s.get("traps", True)`)으로 `check_frags`와 `main_frags`를 분리하고, 비어 있지 않은 그룹만 `<section id="s-check"><h2>시험 준비</h2>...` / `<section id="s-main"><h2>{esc(title)}</h2>...` 및 대응 TOC `<a>`로 생성. 조각은 6칸 들여쓰기(`"      "`).
- `FOOTER`는 `basis = spec.get("basis") or {}`에서 `built`, `webquiz`를 안전하게 읽어 `기준일 {built} · 반영 웹과제: {', '.join(webquiz) or '없음'}` 형식으로 포맷.
- `RANGE`는 `f"cheatsheet-{spec['chapter']}장"`.

- [ ] **Step 4: Run test to verify it passes**

Run: `python3 -m unittest .agents/skills/bio-cheatsheet/tests/test_build.py -v`
Expected: PASS (all tests in `test_build.py`).

- [ ] **Step 5: Commit**

```bash
git add .agents/skills/bio-cheatsheet/scripts/build.py .agents/skills/bio-cheatsheet/tests/test_build.py
git commit -m "refactor(bio-cheatsheet): assemble cheatsheet HTML via note-template"
```

---

### Task 3: `scripts/extract.py` — `<article class="topic">` 역추출 및 구형 A4 시트 감지

**Files:**
- Modify: `.agents/skills/bio-cheatsheet/scripts/extract.py:1-85`
- Modify: `.agents/skills/bio-cheatsheet/tests/test_extract.py:1-53`

**Interfaces:**
- Consumes: `build.BuildError`, `build.label_of`, `build.load_template`, `build.load_fragments`, `build.render`
- Produces:
  - `extract(html: str) -> list[str]` (문서 순서대로 앞 출처 주석 포함 `<article class="topic" ...>...</article>` 조각 리스트 반환, 6칸 들여쓰기 제거)
  - `write(frags: list[str], out_dir: Path) -> None` (`01.html`, `02.html`, … 저장)
  - `main(argv=None) -> int` (CLI: `extract.py HTML SECTIONS_DIR [--spec SPEC]`)

- [ ] **Step 1: Write failing tests in `tests/test_extract.py`**

`tests/test_extract.py`를 새 `build.render(tpl, spec, frags)` 기반으로 갱신하고 아래 테스트를 작성/유지한다:
- `test_fragments_match_sources`: `extract.extract(html) == frags`
- `test_leading_source_comment_kept`: `frags[2]`가 `<!-- 출처: 복습노트/0922`로 시작.
- `test_round_trip`: `extract` → `write` → `build.load_fragments` → `build.render` 결과가 원본 `html`과 바이트 단위 일치.
- `test_legacy_a4_html_raises_clear_error`: `<section class="sec"><span class="sec-label">① 시험장 체크</span></section>`만 있는 구형 HTML을 넘기면 `build.BuildError` 메시지에 `"구형 A4"`와 `"전체 재생성"`이 포함됨.
- `test_spec_mismatch_fails` 및 `test_no_sections_fails`.

- [ ] **Step 2: Run test to verify it fails**

Run: `python3 -m unittest .agents/skills/bio-cheatsheet/tests/test_extract.py -v`
Expected: FAIL (`extract.py` still looks for `<section class="sec">`).

- [ ] **Step 3: Implement `scripts/extract.py`**

- 정규식을 `TOPIC = re.compile(r'<article\b[^>]*\bclass="topic"[^>]*>.*?</article>', re.S)`로 변경하고 `PAD = "      "`(6칸, `build.py` 들여쓰기와 일치)로 조정.
- `TOPIC` 매치가 0건일 때 `'<section class="sec">' in body`이면 `raise build.BuildError("구형 A4 형식 시트입니다 — refresh 대신 전체 재생성이 필요합니다")`를 발생시키고, 그 외에는 `raise build.BuildError('구역(<article class="topic">)을 하나도 찾지 못함')`을 발생시킨다.

- [ ] **Step 4: Run test to verify it passes**

Run: `python3 -m unittest .agents/skills/bio-cheatsheet/tests/test_extract.py -v`
Expected: PASS.

- [ ] **Step 5: Commit**

```bash
git add .agents/skills/bio-cheatsheet/scripts/extract.py .agents/skills/bio-cheatsheet/tests/test_extract.py
git commit -m "refactor(bio-cheatsheet): extract topic articles and flag legacy A4 sheets"
```

---

### Task 4: `scripts/check.py` — `note-template.html` 구조·함정 우선·우측 라우터 기계 검사 개편

**Files:**
- Modify: `.agents/skills/bio-cheatsheet/scripts/check.py:1-187`
- Modify: `.agents/skills/bio-cheatsheet/tests/test_check.py:1-151`

**Interfaces:**
- Consumes: `build.label_of`
- Produces:
  - `check_html(html: str, spec: dict) -> list[str]` (위반 문자열 목록; 빈 리스트면 통과)
  - `main(argv=None) -> int` (CLI: `check.py HTML SPEC`, 위반 0건이면 `"OK"` 출력 후 종료 코드 0, 1건 이상이면 위반 줄 + `"위반 N건"` 출력 후 종료 코드 1. 기존 `--no-files` 플래그는 호환용 no-op으로 허용하거나 제거 — 스킬/테스트 호출부 일관 유지)

- [ ] **Step 1: Write failing tests in `tests/test_check.py`**

`Base.setUpClass`를 `build.render(tpl, cls.spec, frags)`로 바꾸고 다음 테스트 클래스를 구성한다:
- `TestGood`: `test_good_passes` (`check_html(self.good, self.spec) == []`).
- `TestStructure`:
  - `test_unreplaced_slot`: `{{TITLE}}` 잔존 시 `"슬롯"` 위반.
  - `test_data_range_mismatch`: `data-range="0922"` 변경 시 `"data-range"` 위반.
  - `test_label_order`: `spec["sections"]` 순서 변경 시 `"라벨 순서"` 위반.
  - `test_toc_broken_target`: TOC에 `<a href="#s-missing">` 삽입 시 `"목차"` 위반.
  - `test_sum_and_lead_required`: `.sum` 또는 `.sum-lead` 제거 시 `"요약"` 위반.
  - `test_broken_internal_router_link`: `.sum` 안에 `<a href="#sec-99">없는 구역</a>` 삽입 시 `"내부 링크"` 위반.
  - `test_basis_required`: `basis` 또는 `panic_patterns` 누락 시 `"basis"` / `"panic_patterns"` 위반.
- `TestContent`:
  - `test_answer_words`: `정답은 (3)` → `"답 번호"` 위반.
  - `test_warn_must_precede_formal`: `traps: true` 구역에서 `.layer.formal`을 `.layer.warn` 앞으로 옮기면 `"함정"` 순서 위반.
  - `test_trap_without_source`: `table.pairs tbody`의 `<tr>` 바로 앞 `<!-- 출처: ... -->` 제거 시 `"출처 주석"` 위반.
  - `test_trap_count`: `traps: true` 구역에 `table.pairs tbody tr`이 0개 또는 4개면 `"함정"` 개수 위반; `traps: false` 구역에 `.layer.warn`이 있으면 `"함정을 두지 않는"` 위반.
  - `test_later_must_be_last_before_sum_with_badge`: `.layer.prof.later`에서 `교수님: 몰라도 됨` 배지 제거 또는 뒤에 다른 본문 추가 시 `"later"` 위반.
  - `test_ascii_formula` 및 `test_ascii_ok_inside_words` (`CO2`, `NAD+`, `H2O` 위반 / `C4 식물, PSII` 통과).
  - `test_terms` 및 `test_chapter_terms`.
- `TestSvg`:
  - `test_svg_ok`: `<figure class="figure"><svg viewBox="0 0 520 200"><defs><marker id="m3a"></marker></defs><text class="fig-text">CO₂</text></svg></figure>` 통과 (기존 360px/35mm 제한 완화 검증).
  - `test_hardcoded_color`: `fill="#ff0000"` → `"색"` 위반.
  - `test_duplicate_ids`: 중복 `id="arr"` → `"id 중복"` 위반.

- [ ] **Step 2: Run test to verify it fails**

Run: `python3 -m unittest .agents/skills/bio-cheatsheet/tests/test_check.py -v`
Expected: FAIL (`check.py` still validates `.page`/`.sec`/`.trap-x`/35mm SVG).

- [ ] **Step 3: Implement `scripts/check.py`**

A4/PDF 전용 함수(`pages_of`, `check_files`, `FIG_COL_PX`, `FIG_MAX_PX`, `PLACEHOLDERS` 중 A4 전용 문구)를 정리하고 `check_html(html, spec)`에 아래 검사를 구현한다:
1. **구조**:
   - 미치환 슬롯 `re.search(r"\{\{[A-Z_]+\}\}", html)` 금지.
   - `body`의 `data-range`가 `f"cheatsheet-{spec['chapter']}장"`인지 확인.
   - `basis` 키(`built`, `webquiz`, `panic_patterns`) 존재 확인.
   - `<nav class="toc">…</nav>` 안의 모든 `href="#<id>"`가 본문 `<section id="<id>">`에 존재하는지 확인.
   - `<article class="topic" ...>`들의 `data-label` 순서가 `[s["label"] for s in spec["sections"]]`와 일치하는지 확인.
   - 문서 내 모든 내부 앵커 `href="#<id>"`(TOC 포함, `.sum` 라우터 링크 포함)가 문서 내 실제 `id="<id>"`를 가리키는지 확인.
2. **구역별 내용**:
   - 모든 `<article class="topic">`에 `<div class="sum" hidden>`과 그 안의 `class="sum-lead"`(비어 있지 않은 텍스트)가 있는지 확인.
   - `traps: true`(기본값): `.layer.warn`이 `.layer.formal`보다 앞에 있어야 함; `.layer.warn` 안의 `table.pairs` `tbody` 내 `<tr>` 개수가 1~3개여야 하며, 각 `<tr>` 바로 앞(주석 제거 전 원문 기준)에 `<!-- 출처: … -->` 주석이 있어야 함.
   - `traps: false`: `.layer.warn`이나 `table.pairs`가 없어야 함.
   - `.layer.prof.later`(있을 때): 첫 요소가 `<span class="badge">교수님: 몰라도 됨</span>`이고, 그 뒤에는 `<div class="sum" hidden>` 외 다른 본문 텍스트가 없어야 함.
   - `terms`, `chapter_terms`, `정답`/`(1)~(5)`, `ASCII_FORMULA` 기존 로직 유지.
3. **SVG**:
   - 하드코딩 hex 색(`(fill|stroke)="#` 또는 `style="[^"]*#[0-9a-fA-F]{3}`) 금지.
   - 문서 전체 `id="..."` 중복 금지.
   - 구형 360px/35mm `viewBox` 제한 제거.

- [ ] **Step 4: Run test to verify it passes**

Run: `python3 -m unittest .agents/skills/bio-cheatsheet/tests/test_check.py -v`
Expected: PASS.

- [ ] **Step 5: Commit**

```bash
git add .agents/skills/bio-cheatsheet/scripts/check.py .agents/skills/bio-cheatsheet/tests/test_check.py
git commit -m "refactor(bio-cheatsheet): update check.py for note-template and trap-first rules"
```

---

### Task 5: `SKILL.md` 및 `references/*` 문서·브리프 전면 갱신 및 전체 검증

**Files:**
- Modify: `.agents/skills/bio-cheatsheet/SKILL.md:1-122`
- Modify: `.agents/skills/bio-cheatsheet/references/content-rules.md:1-73`
- Modify: `.agents/skills/bio-cheatsheet/references/section-brief.md:1-31`
- Modify: `.agents/skills/bio-cheatsheet/references/review-brief.md:1-25`

**Interfaces:**
- Consumes: Task 1~4에서 확정한 `assets/note-template.html`, `build.py`, `extract.py`, `check.py` 인터페이스와 규칙.
- Produces: 에이전트가 모호함 없이 새 형식의 커닝페이퍼를 생성·검증·refresh할 수 있는 스킬 문서 일체.

- [ ] **Step 1: Update `SKILL.md`**

다음을 반영한다:
- frontmatter `description`에서 `HTML·PDF`를 `HTML`로 정리 (1024자 이하 유지).
- 산출물: `cheatsheet_<N>장.html`, `spec.json`, `찾기-점검.md` (`.pdf` 제거, `cheatsheet_<N>장_웹과제당일.*` 보존 규칙 유지).
- 4단계 제목을 "조립"으로 변경: `python3 "$SKILL/scripts/build.py" "$RUN/spec.json" "$RUN/sections" "$RUN/out"` — `assets/note-template.html`(정리노트 템플릿 심링크)에 고정 구역(`s-check`)·본문 구역(`s-main`)을 채워 단일 HTML 출력. 쪽 나눔·PDF·"한 쪽보다 큼" 오류 제거.
- 5단계 검사:
  1. `python3 "$SKILL/scripts/check.py" "$RUN/out/cheatsheet_<N>장.html" "$RUN/spec.json"` 위반 0건.
  2. `pdftoppm` 쪽 이미지 확인을 **브라우저 렌더링 확인**(로컬 `http.server` 또는 파일 열기로 좌측 목차·우측 요약 패널·1화면 1구역 이동·다크/라이트 전환·SVG/표 깨짐·내부 라우터 링크 동작 확인)으로 교체.
  3. `references/review-brief.md`로 opus 사실 리뷰.
- `refresh` 모드: 구형 A4 시트는 `extract.py`가 오류를 내므로 전체 재생성 안내. 5번 단계에서 추가 함정은 `table.pairs` `tbody` 끝(`</tbody>` 앞)에 `<!-- 출처: … -->` + `<tr>`로 덧붙이도록 명시(기존 합쳐 3행 이하).
- "흔한 실수" 표에서 A4 2쪽·넘침 관련 2행을 정리노트 형식에 맞는 실수(예: 정리노트처럼 `eli5` 비유나 긴 줄글로 늘어쓰기 → 함정 우선·스캔 표로, `.sum` 라우터에 없는 `#sec-NN` 적기 → `spec.json` 순번 ID 확인)로 교체.

- [ ] **Step 2: Update `references/content-rules.md`, `references/section-brief.md`, `references/review-brief.md`**

- `references/content-rules.md`:
  - 조각 하나의 모양을 `<article class="topic" id="sec-NN" data-label="…">` 예시로 전면 교체:
    - `<h3>` + `.tags`(`단서: …`, `교수님 강조`, `기출 밖`)
    - 본문 구역(`traps: true`): **1) `.layer.warn` 먼저** (`<table class="pairs">`, 1~3행, 각 `<tr>` 바로 앞 `<!-- 출처: … -->`) → **2) `.layer.formal` 다음** (`table.compare`, `ol.chain`, `ol.steps`, `p.define`, `ul`, `figure.figure`) → **3) `.layer.prof.later`** (선택, `.sum` 직전)
    - 고정 구역(`traps: false`, ①②): `.layer.formal`만(함정 없음)
    - 모든 구역 맨 끝: **`<div class="sum" hidden>`** (`p.sum-lead` 10초 판별 결론 한 줄 + `dl.terms` 트리거 단어→즉시 판정 + 혼동 인접 구역이 있을 때 `<p class="define"><strong>혼동 주의 →</strong> <a href="#sec-NN">…</a></p>`).
  - SVG 규칙에서 `viewBox 폭 ≤360, 높이 ≤35mm` 삭제하고 `note-template.html` 기준(`max-width: 560px`, `fig-*` 클래스, 하드코딩 색 금지, `id` 유일성, `<text>` 검색 가능)으로 갱신.
  - "정리노트와의 차이" 한 줄 원칙 명시: 비유(`eli5`)·줄글 설명 금지, 30초 보기 소거·판별 전용.
- `references/section-brief.md`:
  - 부품 견본 경로를 `{SKILL}/assets/note-template.html`로 변경.
  - `id="sec-{NN}"`, `data-label="{라벨}"`, `.sum` 작성(인접 구역 ID 목록을 메인 에이전트가 함께 전달) 명시.
  - 보고 3번 항목("반 쪽을 넘을 것 같으면")을 "우측 라우터로 연결한 혼동 인접 구역 목록"으로 교체.
  - `refresh` 블록을 `table.pairs` `tbody` 끝에 `<!-- 출처: … -->` + `<tr>` 추가 규칙으로 갱신.
- `references/review-brief.md`:
  - PDF 쪽 이미지(`page-*.png`) 참조 제거, 3번 항목을 `table.pairs`의 틀리기 쉬운 답(`<del>`)과 맞는 답 대조로 갱신, 6번 그림 확인을 HTML 내 SVG 기준으로 갱신, 7번으로 우측 `.sum`의 판별 결론·라우터 링크 정확성 확인 추가.

- [ ] **Step 3: Run full `bio-cheatsheet` test suite and smoke-test mini build**

Run:
```bash
python3 -m unittest discover -s .agents/skills/bio-cheatsheet/tests -v
python3 .agents/skills/bio-cheatsheet/scripts/build.py \
  .agents/skills/bio-cheatsheet/tests/fixtures/mini/spec.json \
  .agents/skills/bio-cheatsheet/tests/fixtures/mini/sections \
  /tmp/bio-cheatsheet-smoke
python3 .agents/skills/bio-cheatsheet/scripts/check.py \
  /tmp/bio-cheatsheet-smoke/cheatsheet_9장.html \
  .agents/skills/bio-cheatsheet/tests/fixtures/mini/spec.json
rm -rf /tmp/bio-cheatsheet-smoke
```
Expected: 모든 unittest PASS (`test_skill_files`, `test_build`, `test_extract`, `test_check`, `test_stale`), `build.py` 종료 코드 0, `check.py` 출력 `OK` 및 종료 코드 0.

- [ ] **Step 4: Commit**

```bash
git add .agents/skills/bio-cheatsheet/SKILL.md .agents/skills/bio-cheatsheet/references
git commit -m "docs(bio-cheatsheet): align skill instructions and briefs with note-template format"
```
