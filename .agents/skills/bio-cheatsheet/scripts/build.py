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
        "SCRIPTS": "",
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
