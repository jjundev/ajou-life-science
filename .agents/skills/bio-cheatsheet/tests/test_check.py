import json
from pathlib import Path
import shutil
import tempfile
import unittest

from _util import MINI

import build
import check


class Base(unittest.TestCase):
    """미니 fixture를 조립해 두고, 위반을 하나씩 심어 본다."""

    @classmethod
    def setUpClass(cls):
        cls.tmp = Path(tempfile.mkdtemp())
        cls.spec = json.loads((MINI / "spec.json").read_text(encoding="utf-8"))
        tpl = build.load_template()
        frags = build.load_fragments(cls.spec, MINI / "sections")
        cls.good = build.render(tpl, cls.spec, frags)

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp)

    def problems(self, html: str, spec: dict | None = None) -> list[str]:
        return check.check_html(html, spec or self.spec)

    def assertFlags(self, html: str, needle: str, spec: dict | None = None):
        probs = self.problems(html, spec)
        self.assertTrue(any(needle in p for p in probs), f"'{needle}' 위반을 못 잡음: {probs}")


class TestGood(Base):
    def test_good_passes(self):
        self.assertEqual(self.problems(self.good), [])


class TestStructure(Base):
    def test_unreplaced_slot(self):
        self.assertFlags(self.good.replace("세부 효소 이름", "{{TITLE}}"), "슬롯")

    def test_data_range_mismatch(self):
        self.assertFlags(self.good.replace('data-range="cheatsheet-9장"', 'data-range="0922"'), "data-range")

    def test_label_order(self):
        spec = json.loads(json.dumps(self.spec))
        spec["sections"][1], spec["sections"][2] = spec["sections"][2], spec["sections"][1]
        self.assertFlags(self.good, "라벨 순서", spec)

    def test_toc_broken_target(self):
        html = self.good.replace(
            '<a href="#s-main">9장 미니 시험</a>',
            '<a href="#s-main">9장 미니 시험</a><a href="#s-missing">없는 절</a>',
        )
        self.assertFlags(html, "목차")

    def test_sum_and_lead_required(self):
        no_sum = self.good.replace('<div class="sum" hidden>', '<div class="other">', 1)
        self.assertFlags(no_sum, "요약")
        no_lead = self.good.replace('class="sum-lead"', 'class="other-lead"', 1)
        self.assertFlags(no_lead, "요약")

    def test_broken_internal_router_link(self):
        html = self.good.replace(
            '<a href="#sec-02">용어 바꿔 부르기</a>',
            '<a href="#sec-99">없는 구역</a>',
        )
        self.assertFlags(html, "내부 링크")

    def test_topic_id_sequential(self):
        wrong_id = self.good.replace('id="sec-01"', 'id="wrong-id"', 1)
        self.assertFlags(wrong_id, "sec-01")
        no_id = self.good.replace(' id="sec-01"', "", 1)
        self.assertFlags(no_id, "sec-01")

    def test_nested_sum_rejected(self):
        # .sum이 .layer.formal 안에 중첩되면 직계 자식이 아니므로 위반이어야 함
        import re
        nested = re.sub(
            r'</div>\s*<div class="sum" hidden>(.*?)</div>\s*</article>',
            r'<div class="sum" hidden>\1</div></div></article>',
            self.good,
            count=1,
            flags=re.S,
        )
        self.assertNotEqual(nested, self.good)
        self.assertFlags(nested, "요약")
        hyphen = self.good.replace('<div class="sum" hidden>', '<div class="sum-note" hidden>', 1)
        self.assertFlags(hyphen, "요약")

    def test_basis_required(self):
        spec = json.loads(json.dumps(self.spec))
        del spec["basis"]
        self.assertFlags(self.good, "basis", spec)
        spec["basis"] = {"built": "2026-10-07", "webquiz": []}
        self.assertFlags(self.good, "panic_patterns", spec)


class TestContent(Base):
    def test_answer_words(self):
        self.assertFlags(self.good.replace("세부 효소 이름", "정답은 (3)"), "답 번호")

    def test_forbids_circled_index(self):
        self.assertFlags(self.good.replace("세부 효소 이름", "② 용어 참조"), "원문자 인덱스")
        bad_label_html = self.good.replace('data-label="시험장 체크"', 'data-label="① 시험장 체크"').replace(
            "<h3>시험장 체크</h3>", "<h3>① 시험장 체크</h3>"
        )
        bad_spec = json.loads(json.dumps(self.spec))
        bad_spec["sections"][0]["label"] = "① 시험장 체크"
        self.assertFlags(bad_label_html, "원문자 인덱스", bad_spec)

    def test_warn_must_precede_formal(self):
        warn_start = self.good.index('<div class="layer warn">')
        formal_start = self.good.index('<div class="layer formal">', warn_start)
        later_start = self.good.index('<div class="layer prof later">', formal_start)
        warn_block = self.good[warn_start:formal_start]
        formal_block = self.good[formal_start:later_start]
        swapped = self.good[:warn_start] + formal_block + warn_block + self.good[later_start:]
        self.assertFlags(swapped, "함정")

    def test_source_comment_allows_arrow(self):
        html = self.good.replace(
            "<!-- 출처: 복습노트/0922 정리노트 L122 -->",
            "<!-- 출처: 복습노트/0922 정리노트 ATP -> ADP (pH > 7) -->",
        )
        self.assertEqual(self.problems(html), [])

    def test_layer_title_required(self):
        html = self.good.replace('<span class="layer-title">함정</span>', "<h4>함정</h4>")
        self.assertFlags(html, "layer-title")

    def test_trap_without_source(self):
        html = self.good.replace("<!-- 출처: 복습노트/0922 정리노트 L122 -->", "")
        self.assertFlags(html, "출처 주석")

    def test_trap_count(self):
        row = "<!-- 출처: x -->\n<tr><td>질문</td><td><del>오답</del></td><td>맞는답</td></tr>\n"
        # 4개 초과 (③ 구역의 table.pairs tbody 끝에 3행 추가)
        pairs_pos = self.good.index('<table class="pairs">')
        tbody_end = self.good.index("</tbody>", pairs_pos)
        four = self.good[:tbody_end] + row * 3 + self.good[tbody_end:]
        self.assertFlags(four, "함정 4개")
        # 0개
        zero = self.good.replace(
            "<tr><td>동원체로 붙은 두 가닥</td><td><del>상동염색체</del></td><td>자매염색분체</td></tr>",
            "",
        )
        self.assertFlags(zero, "함정 0개")
        # traps: false 구역에 .layer.warn 추가
        in_fixed = self.good.replace(
            "<h3>시험장 체크</h3>",
            '<h3>시험장 체크</h3>\n<div class="layer warn"><table class="pairs"><tbody><!-- 출처: x --><tr><td>a</td><td><del>b</del></td><td>c</td></tr></tbody></table></div>',
        )
        self.assertFlags(in_fixed, "함정을 두지 않는")

    def test_later_must_be_last_before_sum_with_badge(self):
        html = self.good.replace(
            '<span class="badge">교수님: 몰라도 됨</span>',
            "",
        ).replace(
            "<p>세부 효소 이름.</p>",
            "<p>세부 효소 이름.</p>\n      </div>\n      <div class=\"layer formal\"><p>뒤에 더</p>",
        )
        probs = self.problems(html)
        self.assertTrue(any("later" in p and "배지" in p for p in probs), probs)
        self.assertTrue(any("later" in p and "직전" in p for p in probs), probs)

    def test_ascii_formula(self):
        for bad in ("CO2가 나온다", "NAD+ 환원", "H2O 분해"):
            with self.subTest(bad=bad):
                self.assertFlags(self.good.replace("세부 효소 이름", bad), "유니코드")

    def test_ascii_ok_inside_words(self):
        self.assertEqual(self.problems(self.good.replace("세부 효소 이름", "C4 식물, PSII")), [])

    def test_terms(self):
        self.assertFlags(self.good.replace("자매염색분체", "두 가닥"), "자매염색분체")

    def test_chapter_terms(self):
        self.assertFlags(self.good.replace("상동염색체", "다른 것"), "상동염색체")


class TestSvg(Base):
    def fig(self, svg: str) -> str:
        return self.good.replace(
            '<ol class="chain"><li>CO₂</li><li>포도당</li></ol>',
            f'<ol class="chain"><li>CO₂</li><li>포도당</li></ol>\n<figure class="figure">{svg}</figure>',
        )

    def test_svg_ok(self):
        svg = '<svg viewBox="0 0 520 200"><defs><marker id="m3a"></marker></defs><text class="fig-text">CO₂</text></svg>'
        self.assertEqual(self.problems(self.fig(svg)), [])

    def test_hardcoded_color(self):
        self.assertFlags(self.fig('<svg viewBox="0 0 300 100"><rect fill="#ff0000"/></svg>'), "색")

    def test_duplicate_ids(self):
        svg = '<svg viewBox="0 0 300 100"><marker id="arr"></marker><marker id="arr"></marker></svg>'
        self.assertFlags(self.fig(svg), "id 중복")


if __name__ == "__main__":
    unittest.main()
