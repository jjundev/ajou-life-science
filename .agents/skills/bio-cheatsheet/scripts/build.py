"""spec.json과 구역 조각(<article class="topic">)을 정리노트 템플릿에 조립해 커닝페이퍼 HTML을 만든다.

사용: python3 build.py SPEC SECTIONS_DIR OUT_DIR
출력: OUT_DIR/cheatsheet_<N>장.html
"""

from __future__ import annotations

import argparse
from html import escape, unescape
import json
from pathlib import Path
import re
import sys

SKILL = Path(__file__).resolve().parents[1]
TEMPLATE = SKILL / "assets" / "note-template.html"
SLOT_RE = re.compile(r"\{\{([A-Z_]+)\}\}")
ARTICLE_OPEN_RE = re.compile(r"<article\b([^>]*)>", re.S)
CLASS_TOPIC_RE = re.compile(r'\bclass="[^"]*\btopic\b[^"]*"')
DATA_LABEL_RE = re.compile(r'\bdata-label="([^"]+)"')
PAD = "      "

SEARCH_SNIPPET = """  <style id="cs-search-style">
    .cs-search-wrap { position: relative; flex: 0 1 260px; min-width: 110px; }
    .cs-search-input { width: 100%; min-height: 36px; padding: 4px 10px; border: 1px solid var(--line);
      border-radius: var(--radius); background: var(--surface); color: var(--ink);
      font: 500 var(--fs-small)/1.3 var(--font); }
    .cs-search-input::placeholder { color: var(--ink-2); }
    .cs-search-input:focus { outline: 2px solid var(--accent); outline-offset: 1px; background: var(--bg); }
    .cs-search-list { position: absolute; top: calc(100% + 4px); right: 0; left: 0; min-width: 280px;
      max-height: 60vh; overflow-y: auto; z-index: 50; margin: 0; padding: 4px; list-style: none;
      background: var(--bg); border: 1px solid var(--line); border-radius: var(--radius);
      box-shadow: 0 8px 24px rgba(0, 0, 0, .18); }
    .cs-search-list[hidden] { display: none; }
    .cs-search-item { display: block; width: 100%; text-align: left; border: 0; border-radius: 6px;
      padding: 8px 10px; background: transparent; color: var(--ink); cursor: pointer; font-family: var(--font); }
    .cs-search-item:hover, .cs-search-item[aria-selected="true"] { background: var(--surface); }
    .cs-search-sec { display: block; font-size: var(--fs-label); font-weight: 700; color: var(--accent-ink); }
    .cs-search-snip { display: block; font-size: var(--fs-small); color: var(--ink-2); margin-top: 2px;
      overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
    .cs-search-empty { padding: 10px; font-size: var(--fs-small); color: var(--ink-2); text-align: center; }
    .cs-hit { animation: cs-flash 1.6s ease-out; }
    @keyframes cs-flash { 0%, 30% { background: color-mix(in srgb, var(--accent) 22%, transparent); } 100% { background: transparent; } }
    @media (max-width: 600px) {
      /* 좁은 화면에서는 검색창 대신 상단 바를 기준으로 결과를 가운데 놓는다. */
      .cs-search-wrap { position: static; flex: 1 1 130px; min-width: 0; }
      .cs-search-list { width: min(92vw, 340px); min-width: 0; margin-inline: auto; }
    }
    @media (max-width: 440px) { .topbar-inner .brand { display: none; } }
    @media (max-width: 352px) { .pager-inner .btn { min-width: 0; padding-inline: var(--s2); } }
    html:not(.js) .cs-search-wrap { display: none; }
    @media print { .cs-search-wrap { display: none !important; } }
  </style>
  <script id="cs-search">
    (function () {
      const bar = document.querySelector('.topbar-inner');
      const themeBtn = document.getElementById('theme-toggle');
      if (!bar || !themeBtn) return;
      const entries = [];
      document.querySelectorAll('main article.topic').forEach((art) => {
        const id = art.id;
        const label = art.dataset.label || (art.querySelector('h3') || {}).textContent || '';
        const push = (el, txt) => {
          const clean = (txt || '').replace(/\\s+/g, ' ').trim();
          if (clean) entries.push({ id, label, el, text: clean, low: (label + ' ' + clean).toLowerCase() });
        };
        art.querySelectorAll('tbody tr').forEach((tr) => push(tr, Array.from(tr.cells).map((c) => c.textContent.replace(/\\s+/g, ' ').trim()).filter(Boolean).join(' · ')));
        art.querySelectorAll('.tags .tag, .layer.formal > .define, .layer.formal > ul li, .layer.formal > ol li').forEach((el) => push(el, el.textContent));
        if (!entries.some((e) => e.id === id)) push(art, art.textContent);
      });

      const wrap = document.createElement('div');
      wrap.className = 'cs-search-wrap';
      wrap.innerHTML = '<input class="cs-search-input" id="cs-search-input" type="search" placeholder="키워드 검색 (/)" aria-label="장 전체 키워드 검색" autocomplete="off"><ul class="cs-search-list" id="cs-search-list" role="listbox" hidden></ul>';
      bar.insertBefore(wrap, themeBtn);
      const input = wrap.querySelector('#cs-search-input');
      const list = wrap.querySelector('#cs-search-list');
      let shown = [];
      let active = -1;

      function close() { list.hidden = true; active = -1; }
      function jump(item) {
        if (!item) return;
        close();
        input.blur();
        const targetHash = '#' + item.id;
        if (location.hash !== targetHash) location.hash = targetHash;
        requestAnimationFrame(() => {
          if (item.el && item.el.isConnected) {
            item.el.scrollIntoView({ block: 'center', behavior: 'smooth' });
            item.el.classList.remove('cs-hit');
            void item.el.offsetWidth;
            item.el.classList.add('cs-hit');
          }
        });
      }
      function paint() {
        const q = input.value.trim().toLowerCase();
        if (!q) { close(); return; }
        const toks = q.split(/\\s+/).filter(Boolean);
        const hits = [];
        for (const e of entries) {
          if (toks.every((t) => e.low.includes(t))) {
            hits.push(e);
            if (hits.length >= 8) break;
          }
        }
        shown = hits;
        active = hits.length ? 0 : -1;
        list.innerHTML = '';
        if (!hits.length) {
          const li = document.createElement('li');
          li.className = 'cs-search-empty';
          li.textContent = '일치하는 단서가 없어요.';
          list.appendChild(li);
        } else {
          hits.forEach((h, idx) => {
            const li = document.createElement('li');
            const btn = document.createElement('button');
            btn.type = 'button';
            btn.className = 'cs-search-item';
            btn.setAttribute('role', 'option');
            btn.setAttribute('aria-selected', String(idx === 0));
            const s1 = document.createElement('span');
            s1.className = 'cs-search-sec';
            s1.textContent = h.label;
            const s2 = document.createElement('span');
            s2.className = 'cs-search-snip';
            s2.textContent = h.text.slice(0, 80);
            btn.append(s1, s2);
            btn.addEventListener('mousedown', (ev) => { ev.preventDefault(); jump(h); });
            li.appendChild(btn);
            list.appendChild(li);
          });
        }
        list.hidden = false;
      }
      function setActive(next) {
        if (!shown.length) return;
        active = (next + shown.length) % shown.length;
        list.querySelectorAll('.cs-search-item').forEach((b, i) => b.setAttribute('aria-selected', String(i === active)));
      }
      input.addEventListener('input', paint);
      input.addEventListener('focus', () => { if (input.value.trim()) paint(); });
      input.addEventListener('blur', () => setTimeout(close, 120));
      input.addEventListener('keydown', (e) => {
        if (e.key === 'ArrowDown') { e.preventDefault(); setActive(active + 1); }
        else if (e.key === 'ArrowUp') { e.preventDefault(); setActive(active - 1); }
        else if (e.key === 'Enter') { e.preventDefault(); jump(shown[active >= 0 ? active : 0]); }
        else if (e.key === 'Escape') { e.preventDefault(); close(); input.blur(); }
      });
      document.addEventListener('keydown', (e) => {
        if (e.key === '/' && !e.metaKey && !e.ctrlKey && !e.altKey && !e.target.closest('input, textarea, select, [contenteditable="true"]')) {
          e.preventDefault();
          input.focus();
          input.select();
        }
      });
    })();
  </script>"""


class BuildError(Exception):
    pass


def load_template(path: Path = TEMPLATE) -> str:
    if not path.exists():
        raise BuildError(f"템플릿 파일이 없음: {path}")
    return path.read_text(encoding="utf-8")


def _topic_open_tags(fragment: str) -> list[str]:
    return [m.group(1) for m in ARTICLE_OPEN_RE.finditer(fragment) if CLASS_TOPIC_RE.search(m.group(1))]


def label_of(fragment: str) -> str:
    tags = _topic_open_tags(fragment)
    if not tags:
        raise BuildError(f'<article class="topic"> 없는 조각: {fragment[:80]!r}')
    m = DATA_LABEL_RE.search(tags[0])
    if not m:
        raise BuildError(f"data-label 없는 조각: {fragment[:80]!r}")
    return re.sub(r"\s+", " ", unescape(m.group(1))).strip()


def load_fragments(spec: dict, sections_dir: Path) -> list[str]:
    """조각 파일(*.html)을 읽어 spec의 라벨 순서로 돌려준다."""
    by_label: dict[str, str] = {}
    for f in sorted(sections_dir.glob("*.html")):
        text = f.read_text(encoding="utf-8").strip()
        if len(_topic_open_tags(text)) != 1:
            raise BuildError(f'{f.name}: <article class="topic">가 정확히 하나여야 함')
        lab = label_of(text)
        if lab in by_label:
            raise BuildError(f"라벨 중복: {lab}")
        by_label[lab] = text
    want = [s["label"] for s in spec["sections"]]
    missing = [l for l in want if l not in by_label]
    extra = [l for l in by_label if l not in want]
    if missing or extra:
        raise BuildError(f"조각 불일치 — 없음: {missing}, spec에 없는 조각: {extra}")
    return [by_label[l] for l in want]


def _indent(fragment: str, pad: str = PAD) -> str:
    return "\n".join(pad + line if line.strip() else "" for line in fragment.splitlines())


def _group_section(sec_id: str, heading: str, frags: list[str]) -> str:
    body = "\n\n".join(_indent(f) for f in frags)
    return (
        f'    <section id="{sec_id}">\n'
        f"      <h2>{escape(heading)}</h2>\n"
        f"{body}\n"
        f"    </section>"
    )


def render(template: str, spec: dict, frags: list[str]) -> str:
    sections_meta = spec.get("sections", [])
    if len(frags) != len(sections_meta):
        raise BuildError(f"조각 개수({len(frags)})와 spec 구역 개수({len(sections_meta)})가 다름")

    chapter = str(spec["chapter"])
    title = str(spec["title"])
    check_frags: list[str] = []
    main_frags: list[str] = []
    for meta, frag in zip(sections_meta, frags):
        if meta.get("traps", True):
            main_frags.append(frag)
        else:
            check_frags.append(frag)

    toc_parts: list[str] = []
    section_parts: list[str] = []
    if check_frags:
        toc_parts.append('<a href="#s-check">시험 준비</a>')
        section_parts.append(_group_section("s-check", "시험 준비", check_frags))
    if main_frags:
        toc_parts.append(f'<a href="#s-main">{escape(title)}</a>')
        section_parts.append(_group_section("s-main", title, main_frags))

    basis = spec.get("basis") or {}
    built = str(basis.get("built") or "미기재")
    webquiz_raw = basis.get("webquiz") or []
    webquiz = ", ".join(str(x) for x in webquiz_raw) if webquiz_raw else "없음"

    slots = {
        "PAGE_TITLE": escape(f"{title} 커닝페이퍼"),
        "BRAND": "커닝페이퍼",
        "DESCRIPTION": escape(f"{title} 웹과제·시험 커닝페이퍼", quote=True),
        "TOC": "".join(toc_parts),
        "TITLE": escape(title),
        "SUBTITLE": escape(f"{chapter}장 웹과제·시험 커닝페이퍼 · 구역 {len(frags)}개"),
        "SECTIONS": "\n\n".join(section_parts),
        "FOOTER": escape(f"기준일 {built} · 반영 웹과제: {webquiz}"),
        "SCRIPTS": SEARCH_SNIPPET,
        "RANGE": escape(f"cheatsheet-{chapter}장", quote=True),
    }

    missing_slots = sorted({m.group(1) for m in SLOT_RE.finditer(template)} - set(slots))
    if missing_slots:
        raise BuildError(f"템플릿의 알 수 없는 슬롯: {missing_slots}")

    out = SLOT_RE.sub(lambda m: slots[m.group(1)], template)
    leftover = SLOT_RE.findall(out)
    if leftover:
        raise BuildError(f"치환되지 않은 슬롯 남음: {sorted(set(leftover))}")
    return out


def build(spec_path: Path, sections_dir: Path, out_dir: Path) -> Path:
    spec = json.loads(spec_path.read_text(encoding="utf-8"))
    stem = f"cheatsheet_{spec['chapter']}장"
    tpl = load_template()
    frags = load_fragments(spec, sections_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    html = out_dir / f"{stem}.html"
    html.write_text(render(tpl, spec, frags), encoding="utf-8")
    print(f"{html} — 구역 {len(frags)}개")
    return html


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("spec", type=Path)
    ap.add_argument("sections", type=Path)
    ap.add_argument("out", type=Path)
    a = ap.parse_args(argv)
    try:
        build(a.spec, a.sections, a.out)
    except BuildError as e:
        print(f"오류: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
