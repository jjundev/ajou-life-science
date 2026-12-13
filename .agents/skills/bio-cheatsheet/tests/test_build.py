import json
from pathlib import Path
import re
import shutil
import tempfile
import unittest

from _util import MINI, TEMPLATE

import build


def frag(idx: int, label: str, body: str = "<p>내용</p>") -> str:
    return (
        f'<article class="topic" id="sec-{idx:02d}" data-label="{label}">\n'
        f"  <h3>{label}</h3>\n"
        f'  <div class="layer formal">{body}</div>\n'
        f'  <div class="sum" hidden><p class="sum-lead">{label} 요약</p></div>\n'
        f"</article>"
    )


class TestRender(unittest.TestCase):
    def setUp(self):
        self.tpl = build.load_template(TEMPLATE)
        self.spec = json.loads((MINI / "spec.json").read_text(encoding="utf-8"))
        self.frags = build.load_fragments(self.spec, MINI / "sections")

    def test_render_slots_and_groups(self):
        html = build.render(self.tpl, self.spec, self.frags)
        self.assertIsNone(re.search(r"\{\{[A-Z_]+\}\}", html))
        self.assertIn('<strong class="brand">커닝페이퍼</strong>', html)
        self.assertIn('data-range="cheatsheet-9장"', html)
        self.assertIn("<title>9장 미니 시험 커닝페이퍼</title>", html)
        self.assertIn("<h1>9장 미니 시험</h1>", html)
        self.assertIn('<a href="#s-check">시험 준비</a><a href="#s-main">9장 미니 시험</a>', html)
        m_check = re.search(r'<section id="s-check">.*?</section>', html, re.S)
        m_main = re.search(r'<section id="s-main">.*?</section>', html, re.S)
        self.assertIsNotNone(m_check)
        self.assertIsNotNone(m_main)
        self.assertIn("시험장 체크", m_check.group(0))
        self.assertIn("용어 바꿔 부르기", m_check.group(0))
        self.assertNotIn("미니 구역", m_check.group(0))
        self.assertIn("미니 구역", m_main.group(0))
        self.assertNotIn("시험장 체크", m_main.group(0))
        m_footer = re.search(r"<footer>(.*?)</footer>", html, re.S)
        self.assertIsNotNone(m_footer)
        self.assertIn("2026-10-07", m_footer.group(1))
        self.assertIn("1장", m_footer.group(1))
        self.assertIn('id="cs-search"', html)
        self.assertIn('id="cs-search-style"', html)

    def test_render_omits_empty_group(self):
        only_main_spec = {
            "chapter": 9,
            "title": "9장 본문만",
            "sections": [{"label": "본문", "traps": True}],
            "basis": {"built": "2026-10-07", "webquiz": []},
        }
        html_main = build.render(self.tpl, only_main_spec, [frag(1, "본문")])
        self.assertNotIn('id="s-check"', html_main)
        self.assertNotIn('href="#s-check"', html_main)
        self.assertIn('id="s-main"', html_main)
        self.assertIn('href="#s-main"', html_main)

        only_check_spec = {
            "chapter": 9,
            "title": "9장 준비만",
            "sections": [{"label": "시험장 체크", "traps": False}],
            "basis": {"built": "2026-10-07", "webquiz": []},
        }
        html_check = build.render(self.tpl, only_check_spec, [frag(1, "시험장 체크")])
        self.assertIn('id="s-check"', html_check)
        self.assertIn('href="#s-check"', html_check)
        self.assertNotIn('id="s-main"', html_check)
        self.assertNotIn('href="#s-main"', html_check)

    def test_render_escapes_special_chars_and_missing_basis(self):
        spec = {
            "chapter": 9,
            "title": "A & B <C>",
            "sections": [{"label": "가"}],
        }
        html = build.render(self.tpl, spec, [frag(1, "가")])
        self.assertIn("<h1>A &amp; B &lt;C&gt;</h1>", html)
        self.assertIn("<title>A &amp; B &lt;C&gt; 커닝페이퍼</title>", html)
        self.assertIsNone(re.search(r"\{\{[A-Z_]+\}\}", html))


class TestOrder(unittest.TestCase):
    def test_order_by_spec(self):
        spec = json.loads((MINI / "spec.json").read_text(encoding="utf-8"))
        frags = build.load_fragments(spec, MINI / "sections")
        self.assertEqual(
            [build.label_of(f) for f in frags],
            ["시험장 체크", "용어 바꿔 부르기", "미니 구역"],
        )
        self.assertTrue(frags[2].startswith("<!-- 출처:"), "앞 출처 주석이 조각과 함께 간다")

    def test_missing_and_extra_fragments_fail(self):
        tmp = Path(tempfile.mkdtemp())
        try:
            shutil.copytree(MINI / "sections", tmp / "s")
            (tmp / "s" / "03.html").unlink()
            (tmp / "s" / "09.html").write_text(frag(9, "남는 구역"), encoding="utf-8")
            spec = json.loads((MINI / "spec.json").read_text(encoding="utf-8"))
            with self.assertRaises(build.BuildError) as cm:
                build.load_fragments(spec, tmp / "s")
            self.assertIn("미니 구역", str(cm.exception))
            self.assertIn("남는 구역", str(cm.exception))
        finally:
            shutil.rmtree(tmp)

    def test_duplicate_label_and_bad_article_count_fail(self):
        tmp = Path(tempfile.mkdtemp())
        try:
            spec = {"chapter": 9, "title": "t", "sections": [{"label": "가"}]}
            sec = tmp / "s"
            sec.mkdir()
            (sec / "01.html").write_text(frag(1, "가"), encoding="utf-8")
            (sec / "02.html").write_text(frag(2, "가"), encoding="utf-8")
            with self.assertRaises(build.BuildError):
                build.load_fragments(spec, sec)

            (sec / "02.html").unlink()
            (sec / "01.html").write_text(frag(1, "가") + "\n" + frag(2, "나"), encoding="utf-8")
            with self.assertRaises(build.BuildError):
                build.load_fragments(spec, sec)
        finally:
            shutil.rmtree(tmp)


class TestBuild(unittest.TestCase):
    def test_build_writes_html_only(self):
        tmp = Path(tempfile.mkdtemp())
        try:
            out = build.build(MINI / "spec.json", MINI / "sections", tmp / "out")
            self.assertEqual(out.name, "cheatsheet_9장.html")
            self.assertTrue(out.exists())
            self.assertFalse(out.with_suffix(".pdf").exists())
        finally:
            shutil.rmtree(tmp)


if __name__ == "__main__":
    unittest.main()
