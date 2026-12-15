"""커닝페이퍼 HTML 기계 검사. 위반을 한 줄씩 출력하고, 하나라도 있으면 종료 코드 1.

사용: python3 check.py HTML SPEC
"""

from __future__ import annotations

import argparse
from collections import Counter
import json
from pathlib import Path
import re
import sys
from urllib.parse import unquote

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build  # noqa: E402

PLACEHOLDERS = ["키워드 A", "구역 제목", "견본", "박스 A", "오답 문장 예시"]
CIRCLED_INDEX = re.compile(r"[①-⑳]")
ASCII_FORMULA = re.compile(
    r"(?<![A-Za-z0-9])(CO2|H2O|O2|N2|C6H12O6|FADH2|NADH2)(?![0-9])|(?<![A-Za-z])(NADP?|H|Na|K|Ca|Cl)\+"
)
TOPIC_RE = re.compile(r'<article\b([^>]*\bclass="[^"]*\btopic\b[^"]*"[^>]*)>(.*?)</article>', re.S)
SLOT_RE = re.compile(r"\{\{[A-Z_]+\}\}")
DIV_TAG_RE = re.compile(r"<(/?)div\b([^>]*)>", re.S)
CLASS_ATTR_RE = re.compile(r'\bclass="([^"]*)"')
ID_ATTR_RE = re.compile(r'\bid="([^"]*)"')
SVG_RE = re.compile(r"<svg\b.*?</svg>", re.S)

MAX_SECTIONS = 12
MAX_BODY_CHARS = 850
MAX_CHECK_CHARS = 700
MAX_TERMS_CHARS = 1200
MAX_TERMS_ROWS = 15
MAX_CHAPTER_CHARS = 10500
MIN_PAIRS_ROWS = 2
MAX_PAIRS_ROWS = 4
MIN_COMPARE_ROWS = 2
MAX_COMPARE_ROWS = 5
MAX_BODY_TABLES = 2
MAX_SUM_TERMS = 4
MAX_SVGS = 4


def strip_comments(s: str) -> str:
    return re.sub(r"<!--.*?-->", "", s, flags=re.S)


def strip_code(s: str) -> str:
    return re.sub(r"<(script|style)\b.*?</\1>", " ", s, flags=re.S)


def text(html: str) -> str:
    t = strip_code(html)
    t = re.sub(r"<[^>]+>", " ", t)
    return re.sub(r"\s+", " ", t).strip()


def body_of(html: str) -> str:
    return html.split("<body", 1)[1] if "<body" in html else html


def topics_of(fragment: str) -> list[tuple[str, str | None, str]]:
    out: list[tuple[str, str | None, str]] = []
    for m in TOPIC_RE.finditer(fragment):
        attrs = m.group(1)
        m_id = ID_ATTR_RE.search(attrs)
        tid = m_id.group(1) if m_id else None
        out.append((build.label_of(m.group(0)), tid, m.group(2)))
    return out


def _direct_child_divs(s: str) -> list[tuple[set[str], int, int, str]]:
    """<article> 내부에서 깊이 0→1로 열리는 직계 자식 <div> 목록 (class_set, start, end, html)."""
    divs: list[tuple[set[str], int, int, str]] = []
    depth = 0
    cur_start: int | None = None
    cur_classes: set[str] = set()
    for m in DIV_TAG_RE.finditer(s):
        is_close = bool(m.group(1))
        if not is_close:
            if depth == 0:
                cur_start = m.start()
                mc = CLASS_ATTR_RE.search(m.group(2))
                cur_classes = set(mc.group(1).split()) if mc else set()
            depth += 1
        else:
            depth -= 1
            if depth == 0 and cur_start is not None:
                divs.append((cur_classes, cur_start, m.end(), s[cur_start:m.end()]))
                cur_start = None
    return divs


def _find_div(divs: list[tuple[set[str], int, int, str]], required: set[str]) -> tuple[int, int, str] | None:
    for classes, start, end, html in divs:
        if required <= classes:
            return (start, end, html)
    return None


def _section_body_text(inner_clean: str, sum_blk: tuple[int, int, str] | None) -> str:
    """주석·.sum·SVG <text>를 제외한 구역 본문 순수 텍스트."""
    body_part = inner_clean[: sum_blk[0]] + inner_clean[sum_blk[1] :] if sum_blk else inner_clean
    body_part = SVG_RE.sub(" ", body_part)
    return text(body_part)


def _check_relative_links(clean: str, html_dir: Path) -> list[str]:
    """문서 내 상대 경로 HTML 링크의 대상 파일 및 #id 앵커 실존 여부를 확인한다."""
    probs: list[str] = []
    repo_root = Path(__file__).resolve().parents[4]
    has_repo_notes = (repo_root / "복습노트").is_dir()
    id_cache: dict[Path, set[str]] = {}

    for raw_href in re.findall(r'href="([^"]+)"', clean):
        if raw_href.startswith(("#", "http://", "https://", "mailto:", "javascript:", "data:")):
            continue
        rel_part, _, frag_part = raw_href.partition("#")
        rel_path = unquote(rel_part)
        frag = unquote(frag_part)
        if not rel_path:
            continue
        target = (html_dir / rel_path).resolve()
        if not target.exists() and has_repo_notes and rel_path.startswith("../../../"):
            fallback = (repo_root / rel_path[len("../../../") :]).resolve()
            if fallback.exists():
                target = fallback
        if not target.exists():
            probs.append(f'깨진 상대 링크: href="{raw_href}" — 대상 파일이 없음')
            continue
        if frag and target.suffix.lower() == ".html":
            if target not in id_cache:
                target_clean = strip_comments(strip_code(target.read_text(encoding="utf-8", errors="ignore")))
                id_cache[target] = set(re.findall(r'\bid="([^"]+)"', target_clean))
            if frag not in id_cache[target]:
                probs.append(f'깨진 상대 앵커 링크: href="{raw_href}" — 대상 파일에 id="{frag}"가 없음')
    return probs


def check_html(html: str, spec: dict, html_dir: Path | None = None) -> list[str]:
    probs: list[str] = []

    # 1. 구조
    unreplaced = sorted(set(SLOT_RE.findall(html)))
    if unreplaced:
        probs.append(f"미치환 슬롯 남음: {unreplaced}")

    want_range = f"cheatsheet-{spec['chapter']}장"
    m_body = re.search(r"<body\b([^>]*)>", html, re.S)
    m_range = re.search(r'\bdata-range="([^"]*)"', m_body.group(1)) if m_body else None
    if not m_range or m_range.group(1) != want_range:
        got_range = m_range.group(1) if m_range else None
        probs.append(f"body data-range 불일치: {got_range!r} ≠ {want_range!r}")

    b = spec.get("basis")
    missing = [k for k in ("built", "webquiz", "panic_patterns") if not isinstance(b, dict) or k not in b]
    if missing:
        probs.append(f"spec.json basis 키 없음: {missing} — stale.py --basis 값을 넣는다")

    if len(spec.get("sections", [])) > MAX_SECTIONS:
        probs.append(f"구역 {len(spec['sections'])}개 — 최대 {MAX_SECTIONS}개(8~12개 권장)")

    body = body_of(html)
    body_nocode = strip_code(body)
    clean = strip_comments(body_nocode)

    # 목차(TOC) 대상 section id 확인
    section_ids = set(re.findall(r'<section\b[^>]*\bid="([^"]+)"', clean))
    m_toc = re.search(r'<nav\b[^>]*\bclass="[^"]*\btoc\b[^"]*"[^>]*>(.*?)</nav>', clean, re.S)
    if not m_toc:
        probs.append('목차(<nav class="toc">)가 없음')
    else:
        for target in re.findall(r'href="#([^"]+)"', m_toc.group(1)):
            if target not in section_ids:
                probs.append(f"목차 링크가 존재하지 않는 구역(<section id={target!r}>)을 가리킴")

    # 문서 전체 내부 앵커 링크 검증 (TOC, .sum 라우터 포함)
    all_ids = set(re.findall(r'\bid="([^"]+)"', clean))
    for target in re.findall(r'href="#([^"]+)"', clean):
        if target not in all_ids:
            probs.append(f'깨진 내부 링크: href="#{target}" — 문서에 해당 id가 없음')

    if html_dir is not None:
        probs.extend(_check_relative_links(clean, html_dir))

    # 토픽 라벨 순서 및 순번 id(sec-01, sec-02, …)
    raw_topics = topics_of(body_nocode)
    clean_topics = topics_of(clean)
    raw_map = {lab: inner for lab, _, inner in raw_topics}
    clean_map = {lab: inner for lab, _, inner in clean_topics}
    want = [s["label"] for s in spec["sections"]]
    got_labels = [lab for lab, _, _ in clean_topics]
    if got_labels != want:
        probs.append(f"라벨 순서가 spec과 다름: {got_labels} ≠ {want}")

    want_ids = [f"sec-{i:02d}" for i in range(1, len(spec["sections"]) + 1)]
    got_ids = [tid for _, tid, _ in clean_topics]
    if got_ids != want_ids:
        probs.append(f"토픽 id가 순번({want_ids})과 다름: {got_ids}")

    t_all = text(clean)
    for ph in PLACEHOLDERS:
        if ph in t_all:
            probs.append(f"템플릿 견본 문구가 남음: '{ph}'")

    # 2. 구역별 내용 및 분량 상한
    if "정답" in t_all or re.search(r"\([1-5]\)", t_all):
        probs.append("답 번호·'정답' 표기가 있음 — 보기 번호는 바뀌므로 쓰지 않는다")

    circled_found = sorted(
        set(CIRCLED_INDEX.findall(t_all)) | {m for lab in got_labels for m in CIRCLED_INDEX.findall(lab)}
    )
    if circled_found:
        probs.append(f"원문자 인덱스({''.join(circled_found)}) 사용 금지 — 번호 없이 구역 이름만 사용한다")

    chapter_body_chars = 0
    total_svgs = 0

    for s in spec["sections"]:
        lab = s["label"]
        if lab not in clean_map:
            continue
        inner_clean = clean_map[lab]
        inner_raw = raw_map[lab]
        divs_clean = _direct_child_divs(inner_clean)
        divs_raw = _direct_child_divs(inner_raw)

        # 우측 요약(.sum + .sum-lead + dt ≤ 4) 직계 자식 필수
        sum_blk = _find_div(divs_clean, {"sum"})
        if not sum_blk:
            probs.append(f"{lab}: 우측 요약(.sum)이 <article> 직계 자식으로 없음")
        else:
            m_lead = re.search(r'<p\b[^>]*\bclass="[^"]*\bsum-lead\b[^"]*"[^>]*>(.*?)</p>', sum_blk[2], re.S)
            if not m_lead or not text(m_lead.group(1)):
                probs.append(f"{lab}: 우측 요약(.sum) 안에 비어 있지 않은 .sum-lead가 없음")
            dt_count = len(re.findall(r"<dt\b", sum_blk[2]))
            if dt_count > MAX_SUM_TERMS:
                probs.append(f"{lab}: 우측 요약(.sum) 판별 단서 <dt> {dt_count}개 — 최대 {MAX_SUM_TERMS}개")

        body_chars = len(_section_body_text(inner_clean, sum_blk))
        chapter_body_chars += body_chars
        total_svgs += len(re.findall(r"<svg\b", inner_clean))

        warn_blk = _find_div(divs_clean, {"layer", "warn"})
        formal_blk = _find_div(divs_clean, {"layer", "formal"})

        if formal_blk and not re.search(r'<span\b[^>]*\bclass="[^"]*\blayer-title\b[^"]*"[^>]*>', formal_blk[2]):
            probs.append(f'{lab}: .layer.formal에 <span class="layer-title"> 소제목이 없음')

        if s.get("traps", True):
            if body_chars > MAX_BODY_CHARS:
                probs.append(f"{lab}: 본문 분량 초과 {body_chars}자 — 최대 {MAX_BODY_CHARS}자")
            body_part = inner_clean[: sum_blk[0]] + inner_clean[sum_blk[1] :] if sum_blk else inner_clean
            if re.search(r"<ul\b", body_part):
                probs.append(f"{lab}: 본문 구역에 <ul> 불릿 금지 — 표 행으로만 작성한다")
            table_count = len(re.findall(r"<table\b", body_part))
            if table_count > MAX_BODY_TABLES:
                probs.append(f"{lab}: 본문 표 {table_count}개 — 최대 {MAX_BODY_TABLES}개(table.pairs + table.compare)")

            if not warn_blk:
                probs.append(f"{lab}: 함정(.layer.warn) 블록이 없음 — 본문 구역은 단어→연상 {MIN_PAIRS_ROWS}~{MAX_PAIRS_ROWS}행 필수")
            else:
                if not re.search(r'<span\b[^>]*\bclass="[^"]*\blayer-title\b[^"]*"[^>]*>', warn_blk[2]):
                    probs.append(f'{lab}: .layer.warn에 <span class="layer-title"> 소제목이 없음')
                if formal_blk and warn_blk[0] > formal_blk[0]:
                    probs.append(f"{lab}: 함정(.layer.warn)이 핵심 판별(.layer.formal)보다 앞에 있어야 함")
                warn_raw = _find_div(divs_raw, {"layer", "warn"})
                warn_src = warn_raw[2] if warn_raw else ""
                m_pairs = re.search(
                    r'<table\b[^>]*\bclass="[^"]*\bpairs\b[^"]*"[^>]*>.*?<tbody\b[^>]*>(.*?)</tbody>',
                    warn_src,
                    re.S,
                )
                if not m_pairs:
                    probs.append(f'{lab}: 함정 0개 — .layer.warn 안에 <table class="pairs"><tbody>가 필요')
                else:
                    tbody_raw = m_pairs.group(1)
                    tbody_clean = strip_comments(tbody_raw)
                    tr_count = len(re.findall(r"<tr\b", tbody_clean))
                    if not MIN_PAIRS_ROWS <= tr_count <= MAX_PAIRS_ROWS:
                        probs.append(f"{lab}: 함정 {tr_count}개 — {MIN_PAIRS_ROWS}~{MAX_PAIRS_ROWS}개")
                    sourced = len(re.findall(r"<!--\s*출처:(?:(?!-->).)*?-->\s*<tr\b", tbody_raw, re.S))
                    if sourced != tr_count:
                        probs.append(f"{lab}: 출처 주석 없는 함정 {tr_count - sourced}개 — <tr> 바로 앞에 <!-- 출처: … -->")

            if formal_blk:
                m_cmp = re.search(
                    r'<table\b[^>]*\bclass="[^"]*\bcompare\b[^"]*"[^>]*>.*?<tbody\b[^>]*>(.*?)</tbody>',
                    formal_blk[2],
                    re.S,
                )
                if not m_cmp:
                    probs.append(f'{lab}: 발문별 선지 판별 <table class="compare"><tbody>가 없음')
                else:
                    cmp_rows = len(re.findall(r"<tr\b", m_cmp.group(1)))
                    if not MIN_COMPARE_ROWS <= cmp_rows <= MAX_COMPARE_ROWS:
                        probs.append(f"{lab}: 발문별 판별 표 {cmp_rows}행 — {MIN_COMPARE_ROWS}~{MAX_COMPARE_ROWS}행")
        else:
            if warn_blk or re.search(r'<table\b[^>]*\bclass="[^"]*\bpairs\b', inner_clean):
                probs.append(f"{lab}: 함정을 두지 않는 고정 구역인데 함정(.layer.warn/table.pairs)이 있음")
            if lab == "시험장 체크" and body_chars > MAX_CHECK_CHARS:
                probs.append(f"{lab}: 분량 초과 {body_chars}자 — 최대 {MAX_CHECK_CHARS}자")
            if lab == "용어 바꿔 부르기":
                if body_chars > MAX_TERMS_CHARS:
                    probs.append(f"{lab}: 분량 초과 {body_chars}자 — 최대 {MAX_TERMS_CHARS}자")
                m_terms_tbl = re.search(
                    r'<table\b[^>]*\bclass="[^"]*\bcompare\b[^"]*"[^>]*>.*?<tbody\b[^>]*>(.*?)</tbody>',
                    inner_clean,
                    re.S,
                )
                if m_terms_tbl:
                    t_rows = len(re.findall(r"<tr\b", m_terms_tbl.group(1)))
                    if t_rows > MAX_TERMS_ROWS:
                        probs.append(f"{lab}: 용어 대조 {t_rows}행 — 최대 {MAX_TERMS_ROWS}행")

        # .layer.prof.later 검사
        later_blk = _find_div(divs_clean, {"later"})
        if later_blk:
            l_start, l_end, l_html = later_blk
            open_end = l_html.index(">") + 1
            if not l_html[open_end:].lstrip().startswith('<span class="badge">교수님: 몰라도 됨</span>'):
                probs.append(f"{lab}: later 블록 첫 요소에 '교수님: 몰라도 됨' 배지가 없음")
            tail_end = sum_blk[0] if sum_blk else len(inner_clean)
            if l_end > tail_end or text(inner_clean[l_end:tail_end]):
                probs.append(f"{lab}: later 블록이 .sum 직전이 아님")

        st = text(inner_clean)
        for term in s.get("terms", []):
            if term not in st:
                probs.append(f"{lab}: 필수 용어 '{term}' 없음")

    if chapter_body_chars > MAX_CHAPTER_CHARS:
        probs.append(f"장 전체 본문 분량 초과 {chapter_body_chars}자 — 최대 {MAX_CHAPTER_CHARS}자")

    for term in spec.get("chapter_terms", []):
        if term not in t_all:
            probs.append(f"장마감 필수 용어 '{term}'이 시트 어디에도 없음")

    for m in ASCII_FORMULA.finditer(t_all):
        probs.append(f"ASCII 화학식 '{m.group(0)}' — 유니코드 첨자(CO₂, NAD⁺)로")

    # 3. SVG & id 유일성
    if total_svgs > MAX_SVGS:
        probs.append(f"SVG {total_svgs}개 — 그림 출제 구역만 최대 {MAX_SVGS}개")
    if re.search(r'(fill|stroke)="#|style="[^"]*#[0-9a-fA-F]{3}', clean):
        probs.append("SVG에 색을 직접 적음 — fig-* 클래스만")
    dup = [i for i, c in Counter(re.findall(r'\sid="([^"]+)"', clean)).items() if c > 1]
    if dup:
        probs.append(f"id 중복: {dup} — 문서 전체에서 유일하게")
    return probs


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("html", type=Path)
    ap.add_argument("spec", type=Path)
    ap.add_argument("--no-files", action="store_true", help="상대 경로 외부 파일·앵커 실존 검사를 건너뜀")
    a = ap.parse_args(argv)
    spec = json.loads(a.spec.read_text(encoding="utf-8"))
    html_dir = None if a.no_files else a.html.resolve().parent
    probs = check_html(a.html.read_text(encoding="utf-8"), spec, html_dir=html_dir)
    for p in probs:
        print(p)
    print("OK" if not probs else f"위반 {len(probs)}건")
    return 1 if probs else 0


if __name__ == "__main__":
    sys.exit(main())
