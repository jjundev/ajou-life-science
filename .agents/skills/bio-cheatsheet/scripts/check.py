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

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build  # noqa: E402

PLACEHOLDERS = ["키워드 A", "구역 제목", "견본", "박스 A", "오답 문장 예시"]
ASCII_FORMULA = re.compile(
    r"(?<![A-Za-z0-9])(CO2|H2O|O2|N2|C6H12O6|FADH2|NADH2)(?![0-9])|(?<![A-Za-z])(NADP?|H|Na|K|Ca|Cl)\+"
)
TOPIC_RE = re.compile(r'<article\b[^>]*\bclass="[^"]*\btopic\b[^"]*"[^>]*>(.*?)</article>', re.S)
SLOT_RE = re.compile(r"\{\{[A-Z_]+\}\}")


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


def topics_of(fragment: str) -> list[tuple[str, str]]:
    out: list[tuple[str, str]] = []
    for m in TOPIC_RE.finditer(fragment):
        out.append((build.label_of(m.group(0)), m.group(1)))
    return out


def _close_of(s: str, tag: str, start: int) -> int | None:
    """start에서 열린 <tag>의 짝 닫는 태그 끝 위치."""
    depth = 0
    for m in re.finditer(rf"<(/?){tag}\b[^>]*>", s[start:]):
        depth += -1 if m.group(1) else 1
        if depth == 0:
            return start + m.end()
    return None


def _extract_div_by_class(s: str, class_pat: str) -> tuple[int, int, str] | None:
    m = re.search(rf'<div\b[^>]*\bclass="[^"]*{class_pat}[^"]*"[^>]*>', s)
    if not m:
        return None
    end = _close_of(s, "div", m.start())
    if end is None:
        return None
    return (m.start(), end, s[m.start():end])


def check_html(html: str, spec: dict) -> list[str]:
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

    body = body_of(html)
    body_nocode = strip_code(body)
    clean = strip_comments(body_nocode)

    # 목차(TOC) 대상 section id 확인
    section_ids = set(re.findall(r'<section\b[^>]*\bid="([^"]+)"', clean))
    m_toc = re.search(r'<nav\b[^>]*\bclass="[^"]*\btoc\b[^"]*"[^>]*>(.*?)</nav>', clean, re.S)
    if not m_toc:
        probs.append("목차(<nav class=\"toc\">)가 없음")
    else:
        for target in re.findall(r'href="#([^"]+)"', m_toc.group(1)):
            if target not in section_ids:
                probs.append(f"목차 링크가 존재하지 않는 구역(<section id={target!r}>)을 가리킴")

    # 문서 전체 내부 앵커 링크 검증 (TOC, .sum 라우터 포함)
    all_ids = set(re.findall(r'\bid="([^"]+)"', clean))
    for target in re.findall(r'href="#([^"]+)"', clean):
        if target not in all_ids:
            probs.append(f"깨진 내부 링크: href=\"#{target}\" — 문서에 해당 id가 없음")

    # 토픽 라벨 순서
    raw_topics = topics_of(body_nocode)
    clean_topics = topics_of(clean)
    raw_map = dict(raw_topics)
    clean_map = dict(clean_topics)
    want = [s["label"] for s in spec["sections"]]
    got_labels = [l for l, _ in clean_topics]
    if got_labels != want:
        probs.append(f"라벨 순서가 spec과 다름: {got_labels} ≠ {want}")

    t_all = text(clean)
    for ph in PLACEHOLDERS:
        if ph in t_all:
            probs.append(f"템플릿 견본 문구가 남음: '{ph}'")

    # 2. 구역별 내용
    if "정답" in t_all or re.search(r"\([1-5]\)", t_all):
        probs.append("답 번호·'정답' 표기가 있음 — 보기 번호는 바뀌므로 쓰지 않는다")

    for s in spec["sections"]:
        lab = s["label"]
        if lab not in clean_map:
            continue
        inner_clean = clean_map[lab]
        inner_raw = raw_map[lab]

        # 우측 요약(.sum + .sum-lead) 필수
        sum_blk = _extract_div_by_class(inner_clean, r"\bsum\b")
        if not sum_blk:
            probs.append(f"{lab}: 우측 요약(.sum)이 없음")
        else:
            m_lead = re.search(r'<p\b[^>]*\bclass="[^"]*\bsum-lead\b[^"]*"[^>]*>(.*?)</p>', sum_blk[2], re.S)
            if not m_lead or not text(m_lead.group(1)):
                probs.append(f"{lab}: 우측 요약(.sum) 안에 비어 있지 않은 .sum-lead가 없음")

        warn_blk = _extract_div_by_class(inner_clean, r"\blayer\b[^\"']*\bwarn\b|\bwarn\b[^\"']*\blayer\b")
        formal_blk = _extract_div_by_class(inner_clean, r"\blayer\b[^\"']*\bformal\b|\bformal\b[^\"']*\blayer\b")

        if s.get("traps", True):
            if not warn_blk:
                probs.append(f"{lab}: 함정(.layer.warn) 블록이 없음 — 본문 구역은 함정 1~3개 필수")
            else:
                if formal_blk and warn_blk[0] > formal_blk[0]:
                    probs.append(f"{lab}: 함정(.layer.warn)이 핵심 판별(.layer.formal)보다 앞에 있어야 함")
                # 원문에서 warn 블록의 table.pairs tbody 추출
                warn_raw = _extract_div_by_class(inner_raw, r"\blayer\b[^\"']*\bwarn\b|\bwarn\b[^\"']*\blayer\b")
                warn_src = warn_raw[2] if warn_raw else ""
                m_pairs = re.search(r'<table\b[^>]*\bclass="[^"]*\bpairs\b[^"]*"[^>]*>.*?<tbody\b[^>]*>(.*?)</tbody>', warn_src, re.S)
                if not m_pairs:
                    probs.append(f"{lab}: 함정 0개 — .layer.warn 안에 <table class=\"pairs\"><tbody>가 필요")
                else:
                    tbody_raw = m_pairs.group(1)
                    tbody_clean = strip_comments(tbody_raw)
                    tr_count = len(re.findall(r"<tr\b", tbody_clean))
                    if not 1 <= tr_count <= 3:
                        probs.append(f"{lab}: 함정 {tr_count}개 — 1~3개")
                    sourced = len(re.findall(r"<!--\s*출처:[^>]*?-->\s*<tr\b", tbody_raw))
                    if sourced != tr_count:
                        probs.append(f"{lab}: 출처 주석 없는 함정 {tr_count - sourced}개 — <tr> 바로 앞에 <!-- 출처: … -->")
        else:
            if warn_blk or re.search(r'<table\b[^>]*\bclass="[^"]*\bpairs\b', inner_clean):
                probs.append(f"{lab}: 함정을 두지 않는 고정 구역인데 함정(.layer.warn/table.pairs)이 있음")

        # .layer.prof.later 검사
        later_blk = _extract_div_by_class(inner_clean, r"\blater\b")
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

    for term in spec.get("chapter_terms", []):
        if term not in t_all:
            probs.append(f"장마감 필수 용어 '{term}'이 시트 어디에도 없음")

    for m in ASCII_FORMULA.finditer(t_all):
        probs.append(f"ASCII 화학식 '{m.group(0)}' — 유니코드 첨자(CO₂, NAD⁺)로")

    # 3. SVG & id 유일성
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
    ap.add_argument("--no-files", action="store_true", help="하위 호환용(동작 변화 없음)")
    a = ap.parse_args(argv)
    spec = json.loads(a.spec.read_text(encoding="utf-8"))
    probs = check_html(a.html.read_text(encoding="utf-8"), spec)
    for p in probs:
        print(p)
    print("OK" if not probs else f"위반 {len(probs)}건")
    return 1 if probs else 0


if __name__ == "__main__":
    sys.exit(main())
