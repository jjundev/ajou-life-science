#!/usr/bin/env python3
"""
정리노트/복습문제 HTML 검사기 (표준 라이브러리만 사용).

- 공통 검사: lang, 중복 id, 외부 리소스 허용 목록, 수식 구분자, 링크, 남은 슬롯, 위젯 정적 대체물, 로컬 그림 파일, 용어 목록의 "용어" 라벨,
  토픽 본문의 함정 표(3열)·사슬(고리 2~5개)·접힘 제목
- manifest 검사: 섹션·토픽 id, 필수 용어, 레이어, 보충 배지, 예고 밖 금지어, 링크, 문제 카드
CLI:
  check_html.py FILE [FILE ...]
  check_html.py --manifest run/manifest.json --note NOTE.html --review REVIEW.html
"""

from __future__ import annotations

import argparse
import json
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from html.parser import HTMLParser
from pathlib import Path
import re
import sys
import unicodedata
from urllib.parse import unquote

sys.path.insert(0, str(Path(__file__).resolve().parent))
import manifest as manifest_mod  # noqa: E402

VOID_TAGS = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}
CONTAINER_CLASSES = {"topic", "card"}
# 블록 경계에서 텍스트를 끊어 인접 수식이 "$$"로 붙지 않게 한다.
BLOCK_TAGS = {"p", "div", "li", "ol", "ul", "td", "th", "tr", "table", "h1", "h2", "h3", "h4", "section", "article",
              "details", "summary", "figure", "figcaption", "blockquote", "header", "footer", "label", "br"}
ALLOWED_EXTERNAL_PREFIXES = (
    "https://cdn.jsdelivr.net/npm/katex@0.16.11/",
    "https://cdn.jsdelivr.net/npm/pretendard@1.3.9/",
)
SUPP_LABEL = "보충 · 수업에서 다루지 않았어요"
SUPP_LABEL_NOTE_GAP = "보충 · 노트에 빠졌던 수업 내용"
SUPP_LABELS = (SUPP_LABEL, SUPP_LABEL_NOTE_GAP)
# 스킬 템플릿을 바꾸기 전에 만든 팩의 라벨도 받아 준다.
LEGACY_SUPP_LABELS = ("📎 보충 · 수업 미유도",)
CARD_PARTS = {"problem", "original", "hint", "solution", "answer"}
SUM_PANEL_ID = "sum-for"
SLOT_RE = re.compile(r"\{\{[A-Z_]+\}\}")
REMOTE_PREFIXES = ("http://", "https://", "//")
# CSS 안의 url(...) 과 @import "..." 대상
CSS_URL_RE = re.compile(r"""url\(\s*['"]?([^'")\s]+)|@import\s+['"]([^'"]+)['"]""", re.IGNORECASE)
STT_CLOCK_RE = re.compile(r"(?<!\d)\d{1,3}:[0-5]\d(?!\d)")
STT_PART_RE = re.compile(r"\bPart\s*\d+")
CALENDAR_DATE_RE = re.compile(r"(?:\d{1,2}월\s*)?\d{1,2}일\s*$")


def is_remote(url: str) -> bool:
    return url.strip().lower().startswith(REMOTE_PREFIXES)


@dataclass
class Container:
    id: str
    classes: set[str]
    attrs: dict[str, str]
    section: str | None
    text: str = ""
    hrefs: list[str] = field(default_factory=list)
    child_classes: set[str] = field(default_factory=set)
    open_non_hint_details: list[str] = field(default_factory=list)


@dataclass
class Doc:
    lang: str | None = None
    ids: set[str] = field(default_factory=set)
    duplicate_ids: set[str] = field(default_factory=set)
    id_section: dict[str, str | None] = field(default_factory=dict)
    hrefs: list[str] = field(default_factory=list)
    img_srcs: list[str] = field(default_factory=list)
    external_resources: list[str] = field(default_factory=list)
    section_text: dict[str, str] = field(default_factory=lambda: defaultdict(str))
    containers: dict[str, Container] = field(default_factory=dict)
    widgets: dict[str, set[str]] = field(default_factory=dict)
    scripts_by_id: dict[str, str] = field(default_factory=dict)
    body_text: str = ""


class _Parser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.doc = Doc()
        # (tag, section_id, container_id, widget_id)
        self.stack: list[tuple[str, str | None, str | None, str | None]] = []
        self.raw_tag: str | None = None
        self.script_id: str | None = None

    def _context(self) -> tuple[str | None, str | None, str | None]:
        if not self.stack:
            return None, None, None
        _, sec, con, wid = self.stack[-1]
        return sec, con, wid

    def handle_starttag(self, tag, attrs):
        a = {k: (v or "") for k, v in attrs}
        sec, con, wid = self._context()
        classes = set(a.get("class", "").split())
        if tag == "html":
            self.doc.lang = a.get("lang")
        el_id = a.get("id")
        if el_id:
            if el_id in self.doc.ids:
                self.doc.duplicate_ids.add(el_id)
            self.doc.ids.add(el_id)
        if tag == "section" and el_id:
            sec = el_id
        if el_id:
            self.doc.id_section[el_id] = sec
        if con is not None:
            self.doc.containers[con].child_classes |= classes
            if tag == "details" and "open" in a and "card" in self.doc.containers[con].classes and "hint" not in classes:
                self.doc.containers[con].open_non_hint_details.append(a.get("class") or "(none)")
        if wid is not None:
            self.doc.widgets[wid] |= classes
        if el_id and classes & CONTAINER_CLASSES:
            self.doc.containers[el_id] = Container(el_id, classes, a, sec)
            con = el_id
        if el_id and "widget" in classes:
            self.doc.widgets[el_id] = set()
            wid = el_id
        if tag == "a" and "href" in a:
            self.doc.hrefs.append(a["href"])
            if con is not None:
                self.doc.containers[con].hrefs.append(a["href"])
        src = a.get("src", "")
        if tag == "img" and src and not is_remote(src) and not src.startswith("data:"):
            self.doc.img_srcs.append(src)
        # 원격 리소스: 모든 태그의 src, 모든 <link>의 href (<a href>는 broken_links 담당)
        if is_remote(a.get("src", "")):
            self.doc.external_resources.append(a["src"])
        if tag == "link" and is_remote(a.get("href", "")):
            self.doc.external_resources.append(a["href"])
        if tag in ("script", "style"):
            self.raw_tag = tag
            self.script_id = el_id if tag == "script" else None
            if self.script_id:
                self.doc.scripts_by_id[self.script_id] = ""
        if tag in BLOCK_TAGS:
            self._emit("\n")
        if tag not in VOID_TAGS:
            self.stack.append((tag, sec, con, wid))

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in VOID_TAGS:
            self.handle_endtag(tag)

    def handle_endtag(self, tag):
        if tag in ("script", "style"):
            self.raw_tag = None
            self.script_id = None
        if tag in BLOCK_TAGS:
            self._emit("\n")
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                del self.stack[i:]
                break

    def handle_data(self, data):
        if self.raw_tag == "script":
            if self.script_id:
                self.doc.scripts_by_id[self.script_id] += data
            return
        if self.raw_tag == "style":
            for m in CSS_URL_RE.finditer(data):
                url = m.group(1) or m.group(2)
                if is_remote(url):
                    self.doc.external_resources.append(url)
            return
        self._emit(data)

    def _emit(self, data):
        if self.raw_tag:
            return
        sec, con, _ = self._context()
        self.doc.body_text += data
        if sec:
            self.doc.section_text[sec] += data
        if con:
            self.doc.containers[con].text += data


def parse_html(source: str) -> Doc:
    parser = _Parser()
    parser.feed(source)
    parser.close()
    return parser.doc


def parse_file(path: Path | str) -> Doc:
    return parse_html(Path(path).read_text(encoding="utf-8"))


def math_delimiter_errors(text: str) -> list[str]:
    errors: list[str] = []
    t = text.replace("\\$", "")
    if t.count("$$") % 2:
        errors.append("unbalanced $$ (display math)")
    t = re.sub(r"\$\$.*?\$\$", "", t, flags=re.S)
    if t.count("$") % 2:
        errors.append("unbalanced $ (inline math)")
    return errors


def broken_links(doc: Doc, base_dir: Path) -> list[str]:
    broken: list[str] = []
    cache: dict[Path, Doc] = {}
    for href in doc.hrefs:
        if href.startswith(("http://", "https://", "mailto:")):
            continue
        path_part, _, frag = href.partition("#")
        if not path_part:
            if frag not in doc.ids:
                broken.append(href)
            continue
        target = (Path(base_dir) / unquote(path_part)).resolve()
        if not target.exists():
            broken.append(href)
            continue
        if frag and target.suffix == ".html":
            if target not in cache:
                cache[target] = parse_file(target)
            if frag not in cache[target].ids:
                broken.append(href)
    return broken


@dataclass(frozen=True)
class Problem:
    code: str
    where: str
    detail: str

    def __str__(self) -> str:
        return f"[{self.code}] {self.where}: {self.detail}"


def stt_time_problems(text: str, where: str) -> list[Problem]:
    """Find recording clock tokens in reader-facing text, one diagnostic per line."""
    problems: list[Problem] = []
    for n, line in enumerate(text.splitlines(), 1):
        for match in STT_CLOCK_RE.finditer(line):
            before, after = line[:match.start()], line[match.end():]
            is_deadline = CALENDAR_DATE_RE.search(before) and re.match(r"\s*(?:까지|부터|에)", after)
            is_ratio = re.match(r"\s*비율", after)
            if is_deadline or is_ratio:
                continue
            problems.append(Problem("stt-time", where, f"text line {n}: {line.strip()[:120]}"))
            break
        else:
            if STT_PART_RE.search(line):
                problems.append(Problem("stt-part", where, f"text line {n}: {line.strip()[:120]}"))
    return problems


TERMS_RE = re.compile(r'(<p class="panel-label">용어</p>\s*|<div class="sum-supp"[^>]*>\s*)?<dl class="terms">')


def topic_heading_problems(source: str) -> list[Problem]:
    """토픽 <h3> 제목에 섹션 번호와 중복되는 앞 번호(0., 1., 2-1. 등)가 붙지 않았는지 검사한다."""
    from html2md import Builder, Node
    tree = Builder()
    tree.feed(source)
    out: list[Problem] = []
    for topic in tree.root.find_all(lambda n: n.tag == 'article' and 'topic' in n.classes):
        where = topic.attrs.get('id', 'topic')
        for child in topic.children:
            if isinstance(child, Node) and child.tag == 'h3':
                heading = ' '.join(child.text().split())
                if manifest_mod.TOPIC_NUMBER_PREFIX_RE.match(heading):
                    out.append(Problem('topic-heading-number', where, f'토픽 <h3>에 번호를 붙이지 않음: {heading}'))
    return out


def page_summary_problems(source: str) -> list[Problem]:
    """패널 요약의 구조·용어 설명과의 완전 반복을 검사한다. 의미는 본문 대조로 검토한다."""
    from html2md import Builder, Node
    tree = Builder()
    tree.feed(source)
    if not any(n.attrs.get('id') == SUM_PANEL_ID for n in tree.root.find_all(lambda n: True)):
        return []
    out = []
    for topic in tree.root.find_all(lambda n: n.tag == 'article' and 'topic' in n.classes):
        where = topic.attrs.get('id', 'topic')
        sums = [n for n in topic.children if isinstance(n, Node) and 'sum' in n.classes]
        # 요약 필수 여부는 manifest의 layers를 아는 check_note가 판정한다.
        if len(sums) > 1:
            out.append(Problem('sum-duplicate', where, '직계 자식 페이지 요약은 하나만 필요'))
        for summary in sums:
            if not summary.text().strip():
                out.append(Problem('sum-empty', where, '페이지 요약 내용 없음'))
            leads = [n for n in summary.children if isinstance(n, Node) and 'sum-lead' in n.classes]
            if not leads:
                out.append(Problem('sum-lead-missing', where, '직계 자식 핵심 문장 없음'))
            elif len(leads) > 1:
                out.append(Problem('sum-lead-duplicate', where, '핵심 문장은 하나만 필요'))
            if any(not n.text().strip() for n in leads):
                out.append(Problem('sum-lead-empty', where, '핵심 문장 내용 없음'))
            lead_texts = {' '.join(unicodedata.normalize('NFC', n.text()).split()) for n in leads}
            lead_texts.discard('')
            for terms in summary.find_all(lambda n: n.tag == 'dl' and 'terms' in n.classes):
                term_name = '이름 없는 용어'
                for entry in terms.children:
                    if not isinstance(entry, Node):
                        continue
                    text = ' '.join(unicodedata.normalize('NFC', entry.text()).split())
                    if entry.tag == 'dt':
                        term_name = text or '이름 없는 용어'
                    elif entry.tag == 'dd' and text in lead_texts:
                        out.append(Problem('sum-lead-repeats-term', where,
                                           f'핵심 문장이 용어 설명과 동일함: {term_name}'))
    return out


def supplement_summary_problems(source: str) -> list[Problem]:
    """패널을 가진 노트의 보충별 대응만 검사한다. 요약의 의미 충족도는 검토자가 판단한다."""
    from html2md import Builder, Node
    tree = Builder()
    tree.feed(source)
    if not any(n.attrs.get('id') == SUM_PANEL_ID for n in tree.root.find_all(lambda n: True)):
        return []
    out = []
    for topic in tree.root.find_all(lambda n: n.tag == 'article' and 'topic' in n.classes):
        where = topic.attrs.get('id', 'topic')
        children = [n for n in topic.children if isinstance(n, Node)]
        sources = [n for n in children if {'layer', 'supp'} <= n.classes]
        sums = [n for n in children if 'sum' in n.classes]
        entries = [n for s in sums for n in s.find_all(lambda n: 'sum-supp' in n.classes)]
        source_ids = {n.attrs.get('id') for n in sources if n.attrs.get('id')}
        for src in sources:
            anchor = src.attrs.get('id')
            if not anchor:
                out.append(Problem('supp-source-id', where, '본문 보충에 고유 id 필요'))
                continue
            matched = [n for n in entries if n.attrs.get('data-supp-source') == anchor]
            if not matched:
                out.append(Problem('supp-summary-missing', where, anchor))
                continue
            if len(matched) != 1:
                out.append(Problem('supp-summary-duplicate', where, anchor))
            badges = list(src.find_all(lambda n: {'badge', 'supp'} <= n.classes))
            label = badges[0].text().strip() if badges else ''
            if not badges:
                out.append(Problem('supp-source-label', where, '본문 보충 배지 없음'))
            for entry in matched:
                if badges and (label not in SUPP_LABELS or entry.attrs.get('data-supp-label') != label):
                    out.append(Problem('supp-summary-label', where, anchor))
                terms = list(entry.find_all(lambda n: n.tag == 'dl' and 'terms' in n.classes))
                titles = list(entry.find_all(lambda n: n.tag == 'dt'))
                descriptions = list(entry.find_all(lambda n: n.tag == 'dd'))
                if (len(terms) != 1 or len(titles) != 1 or len(descriptions) != 1
                        or not titles[0].text().strip().startswith('(보충) ')
                        or not titles[0].text().strip()[len('(보충) '):].strip()):
                    out.append(Problem('supp-summary-format', where, anchor))
                if not descriptions or any(not n.text().strip() for n in descriptions):
                    out.append(Problem('supp-summary-empty', where, anchor))
                if list(entry.find_all(lambda n: n.tag in ('a', 'ul', 'ol') or 'sum-supp-label' in n.classes)):
                    out.append(Problem('supp-summary-format', where, anchor))
        for entry in entries:
            if entry.attrs.get('data-supp-source') not in source_ids:
                out.append(Problem('supp-summary-source', where, entry.attrs.get('data-supp-source', '')))
    return out


CHAIN_LINKS = (2, 5)


def body_format_problems(source: str) -> list[Problem]:
    """토픽 본문의 함정 표·사슬·접힘 마크업 모양을 검사한다. 내용 유형에 맞는 형식을 골랐는지는 검토자가 판단한다."""
    from html2md import Builder, Node
    tree = Builder()
    tree.feed(source)
    more_ui = any(tree.root.find_all(lambda n: n.tag == 'script' and n.attrs.get('id') == 'more-ui'))
    out = []
    for topic in tree.root.find_all(lambda n: n.tag == 'article' and 'topic' in n.classes):
        where = topic.attrs.get('id', 'topic')
        for table in topic.find_all(lambda n: n.tag == 'table' and 'pairs' in n.classes):
            rows = [[c for c in r.children if isinstance(c, Node) and c.tag in ('th', 'td')]
                    for r in table.find_all(lambda n: n.tag == 'tr')]
            if len(rows) < 2 or any(len(r) != 3 for r in rows) or any(c.tag != 'th' for c in rows[0]):
                out.append(Problem('pairs-shape', where, '함정 표는 3열 머리행 + 한 행 이상이어야 함'))
        for chain in topic.find_all(lambda n: n.tag == 'ol' and 'chain' in n.classes):
            links = [c for c in chain.children if isinstance(c, Node) and c.tag == 'li']
            if not CHAIN_LINKS[0] <= len(links) <= CHAIN_LINKS[1]:
                out.append(Problem('chain-shape', where, f'사슬 고리 {len(links)}개 (2~5개, 더 길면 ol.steps)'))
        for fold in topic.find_all(lambda n: n.tag == 'details'):
            summaries = [c for c in fold.children if isinstance(c, Node) and c.tag == 'summary']
            if not summaries or not summaries[0].text().strip():
                out.append(Problem('fold-summary', where, '접힘에 제목(summary) 필요'))
            if more_ui and 'more' in fold.classes:
                out.append(Problem('more-legacy', where, '보충은 본문 끝의 more-toggle과 more-panel로 연결'))
            if more_ui and 'prof' in fold.parent.classes and 'open' not in fold.attrs:
                out.append(Problem('prof-default-open', where, '교수님 말씀에 details open 필요'))
        buttons = list(topic.find_all(lambda n: 'more-toggle' in n.classes))
        panels = Counter(n.attrs.get('id', '') for n in topic.find_all(lambda n: 'more-panel' in n.classes))
        targets = Counter(n.attrs.get('aria-controls', '') for n in buttons)
        if targets != panels or '' in targets or any(count != 1 for count in targets.values()):
            out.append(Problem('more-target', where, '같은 토픽의 버튼과 보충 영역을 고유 id로 일대일 연결'))
        for button in buttons:
            if (button.tag != 'button' or button.attrs.get('type') != 'button'
                    or button.attrs.get('aria-expanded') != 'false' or 'hidden' not in button.attrs
                    or not button.attrs.get('aria-label', '').strip() or button.text().strip() != '+ 보충'):
                out.append(Problem('more-toggle', where, '보충 버튼의 초기 상태 또는 접근성 문구 확인'))
    return out


def check_common(doc: Doc, source: str, path: Path) -> list[Problem]:
    name = Path(path).name
    out: list[Problem] = []
    out += topic_heading_problems(source)
    out += page_summary_problems(source)
    out += supplement_summary_problems(source)
    out += body_format_problems(source)
    if doc.lang != "ko":
        out.append(Problem("lang", name, f"<html lang> = {doc.lang!r}"))
    out += [Problem("duplicate-id", name, i) for i in sorted(doc.duplicate_ids)]
    out += [Problem("external", name, u) for u in doc.external_resources if not u.startswith(ALLOWED_EXTERNAL_PREFIXES)]
    out += [Problem("math", name, e) for e in math_delimiter_errors(doc.body_text)]
    out += stt_time_problems(doc.body_text, name)
    out += [Problem("broken-link", name, h) for h in broken_links(doc, Path(path).parent)]
    out += [Problem("broken-image", name, s) for s in doc.img_srcs if not (Path(path).parent / unquote(s)).exists()]
    out += [Problem("leftover-slot", name, s) for s in sorted(set(SLOT_RE.findall(source)))]
    out += [Problem("terms-label-missing", name, f"용어 목록 {i + 1}번째")
            for i, m in enumerate(TERMS_RE.finditer(source)) if not m.group(1)]
    out += [Problem("widget-static-missing", wid, "위젯에 .widget-static 정적 대체물이 없음")
            for wid, classes in sorted(doc.widgets.items()) if "widget-static" not in classes]
    for con_id, con in doc.containers.items():
        if "card" in con.classes and con.open_non_hint_details:
            out.append(Problem("open-details", con_id,
                               f"힌트 외 details가 펼쳐져 있음: {', '.join(con.open_non_hint_details)}"))
    if 'review-interaction-model' in doc.scripts_by_id:
        import review_interaction
        try:
            model = json.loads(doc.scripts_by_id['review-interaction-model'])
            if isinstance(model, dict) and isinstance(model.get('cards'), dict):
                for card_id, card in model['cards'].items():
                    if isinstance(card, dict) and isinstance(card.get('notice'), str):
                        out += stt_time_problems(card['notice'], f'{name}#{card_id} notice')
            out += [Problem('review-interaction', e['cardId'] or name, e['reason'])
                    for e in review_interaction.validate_model(source, model)]
            if isinstance(model, dict) and model.get('documentId') != name:
                out.append(Problem('review-interaction', name, '문서 식별자 불일치'))
        except (ValueError, TypeError, KeyError) as exc:
            out.append(Problem('review-interaction', name, str(exc)))
    return out


def check_note(doc: Doc, m: dict) -> list[Problem]:
    out: list[Problem] = []
    preview_section = None
    for sec in m["sections"]:
        if sec["id"] not in doc.ids:
            out.append(Problem("missing-section", sec["id"], "섹션 id 없음"))
        for t in sec["topics"]:
            if t["id"] == m["preview_topic"]:
                preview_section = sec["id"]
            con = doc.containers.get(t["id"])
            if con is None:
                out.append(Problem("missing-topic", t["id"], "토픽 없음"))
                continue
            if con.section != sec["id"]:
                out.append(Problem("wrong-section", t["id"], f"{con.section} 안에 있음 (기대: {sec['id']})"))
            out += [Problem("missing-term", t["id"], term) for term in t["required_terms"] if term not in con.text]
            out += [Problem("missing-layer", t["id"], layer) for layer in t["layers"] if layer not in con.child_classes]
            if t["supp"] and ("supp" not in con.child_classes
                              or not any(label in con.text for label in (*SUPP_LABELS, *LEGACY_SUPP_LABELS))):
                out.append(Problem("missing-supp", t["id"], f"layer supp + '{SUPP_LABEL}' 또는 '{SUPP_LABEL_NOTE_GAP}' 필요"))
            # 페이지 요약 패널(#sum-for)이 있는 템플릿으로 만든 팩만 검사한다.
            if SUM_PANEL_ID in doc.ids and t["layers"] and "sum" not in con.child_classes:
                out.append(Problem("missing-sum", t["id"], '<div class="sum" hidden> 페이지 요약 없음'))
    texts: dict[str, str] = {}
    for sec in m["sections"]:
        if sec["id"] != preview_section:
            texts[sec["id"]] = doc.section_text.get(sec["id"], "")
            continue
        for t in sec["topics"]:
            if t["id"] != m["preview_topic"] and t["id"] in doc.containers:
                texts[t["id"]] = doc.containers[t["id"]].text
    for where, text in texts.items():
        out += [Problem("forbidden-term", where, term) for term in m["forbidden_outside_preview"] if term in text]
    for link in m["links"]:
        con = doc.containers.get(link["topic"])
        if con is None or link["href"] not in con.hrefs:
            out.append(Problem("missing-link", link["topic"], link["href"]))
    return out


def check_review(doc: Doc, m: dict) -> list[Problem]:
    out: list[Problem] = []
    out += [Problem("forbidden-term", "review", term) for term in m["forbidden_outside_preview"] if term in doc.body_text]
    for q in m["problems"]:
        card = doc.containers.get(q["id"])
        if card is None:
            out.append(Problem("missing-card", q["id"], "카드 없음"))
            continue
        if card.attrs.get("data-source") != q["source"]:
            out.append(Problem("card-source", q["id"], f"data-source={card.attrs.get('data-source')!r}"))
        missing = CARD_PARTS - card.child_classes
        if missing:
            out.append(Problem("card-parts", q["id"], ", ".join(sorted(missing))))
        out += [Problem("card-term", q["id"], term) for term in q["terms"] if term not in card.text]
    return out


def check_file(path: Path | str) -> list[Problem]:
    source = Path(path).read_text(encoding="utf-8")
    return check_common(parse_html(source), source, Path(path))


def check_pack(m: dict, note_path: Path | str, review_path: Path | str) -> list[Problem]:
    out: list[Problem] = []
    for path, extra in ((note_path, check_note), (review_path, check_review)):
        source = Path(path).read_text(encoding="utf-8")
        doc = parse_html(source)
        out += check_common(doc, source, Path(path)) + extra(doc, m)
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("files", nargs="*")
    ap.add_argument("--manifest")
    ap.add_argument("--note")
    ap.add_argument("--review")
    args = ap.parse_args(argv)
    problems: list[Problem] = []
    if args.manifest:
        if not (args.note and args.review):
            ap.error("--manifest에는 --note와 --review가 필요")
        problems += check_pack(manifest_mod.load(args.manifest), args.note, args.review)
    for name in args.files:
        problems += check_file(name)
    for p in problems:
        print(p)
    print("OK" if not problems else f"FAIL ({len(problems)})")
    return int(bool(problems))


if __name__ == "__main__":
    sys.exit(main())
