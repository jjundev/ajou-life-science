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

    def test_sum_max_four_terms(self):
        extra = "<dt>a</dt><dd>1</dd><dt>b</dt><dd>2</dd><dt>c</dt><dd>3</dd>"
        html = self.good.replace("<dt>CO₂</dt><dd>포도당 합성의 원료</dd>", "<dt>CO₂</dt><dd>포도당 합성의 원료</dd>" + extra)
        self.assertFlags(html, "최대 4개")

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

    def test_max_sections_limit(self):
        spec = json.loads(json.dumps(self.spec))
        for i in range(10):
            spec["sections"].append({"label": f"추가{i}", "terms": []})
        self.assertFlags(self.good, "최대 12개", spec)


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
        html = self.good.replace('<span class="layer-title">단어 → 즉시 연상</span>', "<h4>함정</h4>")
        self.assertFlags(html, "layer-title")

    def test_trap_without_source(self):
        html = self.good.replace("<!-- 출처: 복습노트/0922 정리노트 L122 -->", "")
        self.assertFlags(html, "출처 주석")

    def test_trap_count(self):
        row = "<!-- 출처: x -->\n<tr><td>질문</td><td>맞는답을 떠올려요.</td><td><del>오답</del></td></tr>\n"
        # 5개 초과 (2행 + 3행 = 5행)
        pairs_pos = self.good.index('<table class="pairs">')
        tbody_end = self.good.index("</tbody>", pairs_pos)
        five = self.good[:tbody_end] + row * 3 + self.good[tbody_end:]
        self.assertFlags(five, "함정 5개")
        # 1개 미만 (2행 중 1행 삭제 -> 1행)
        one = self.good.replace(
            "<tr><td>부모에게서 하나씩 받은 짝</td><td><b>상동염색체</b>를 떠올려요.</td><td><del>자매염색분체</del></td></tr>",
            "",
        ).replace("<!-- 출처: 복습노트/0922 정리노트 L130 -->", "")
        self.assertFlags(one, "함정 1개")
        # traps: false 구역에 .layer.warn 추가
        in_fixed = self.good.replace(
            "<h3>시험장 체크</h3>",
            '<h3>시험장 체크</h3>\n<div class="layer warn"><table class="pairs"><tbody><!-- 출처: x --><tr><td>a</td><td>b</td><td><del>c</del></td></tr></tbody></table></div>',
        )
        self.assertFlags(in_fixed, "함정을 두지 않는")

    def test_compare_table_rows_and_ul_forbidden_in_body(self):
        # 본문 <ul> 금지
        with_ul = self.good.replace(
            '<ol class="chain"><li>CO₂</li><li>포도당</li></ol>',
            "<ul><li>불릿</li></ul>",
        )
        self.assertFlags(with_ul, "<ul> 불릿 금지")
        # sec-01의 ul.pts는 허용
        sec1_ul = self.good.replace(
            '<p class="define"><strong>1장</strong> 기본 확인 항목: 문제에서 요구하는 기준과 단위를 먼저 체크해요.</p>',
            '<p class="define"><strong>1장</strong> 기본 확인 항목이에요.</p><ul class="pts"><li>기준부터 체크해요.</li></ul>',
        )
        self.assertEqual(self.problems(sec1_ul), [])
        # table.compare 6행 초과
        extra_cmp = "<tr><th>단서</th><td>물음</td><td>기준</td></tr>" * 4
        cmp_pos = self.good.index('<table class="compare">', self.good.index('id="sec-03"'))
        cmp_end = self.good.index("</tbody>", cmp_pos)
        six_cmp = self.good[:cmp_end] + extra_cmp + self.good[cmp_end:]
        self.assertFlags(six_cmp, "발문별 판별 표 6행")
        # 본문 표 3개 초과
        extra_tbl = self.good.replace(
            '<ol class="chain"><li>CO₂</li><li>포도당</li></ol>',
            "<table><tbody><tr><td>추가</td></tr></tbody></table>",
        )
        self.assertFlags(extra_tbl, "본문 표 3개")

    def test_length_budgets(self):
        # 본문 850자 초과
        long_body = self.good.replace("세부 효소 이름", "가" * 800)
        self.assertFlags(long_body, "본문 분량 초과")
        # sec-01 700자 초과
        long_check = self.good.replace("기본 확인 항목", "나" * 700)
        self.assertFlags(long_check, "시험장 체크: 분량 초과")
        # sec-02 1200자 초과
        long_terms = self.good.replace("같은 경로를 뜻해요.", "다" * 1200)
        self.assertFlags(long_terms, "용어 바꿔 부르기: 분량 초과")
        # sec-02 16행 초과
        extra_t = "<tr><th>가</th><td>나</td><td>다</td></tr>" * 15
        t_pos = self.good.index('<table class="compare">')
        t_end = self.good.index("</tbody>", t_pos)
        too_many_terms = self.good[:t_end] + extra_t + self.good[t_end:]
        self.assertFlags(too_many_terms, "용어 대조 16행")

    def test_later_must_be_last_before_sum_with_badge(self):
        html = self.good.replace(
            '<span class="badge">교수님: 몰라도 됨</span>',
            "",
        ).replace(
            "<p>세부 효소 이름은 시험 범위 밖이라 걸러요.</p>",
            '<p>세부 효소 이름은 시험 범위 밖이라 걸러요.</p>\n      </div>\n      <div class="layer formal"><p>뒤에 더</p>',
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

    def test_max_four_svgs(self):
        svgs = "".join(f'<figure class="figure"><svg viewBox="0 0 100 50"><text class="fig-text">s{i}</text></svg></figure>' for i in range(5))
        html = self.good.replace('<ol class="chain"><li>CO₂</li><li>포도당</li></ol>', svgs)
        self.assertFlags(html, "SVG 5개")

    def test_hardcoded_color(self):
        self.assertFlags(self.fig('<svg viewBox="0 0 300 100"><rect fill="#ff0000"/></svg>'), "색")

    def test_duplicate_ids(self):
        svg = '<svg viewBox="0 0 300 100"><marker id="arr"></marker><marker id="arr"></marker></svg>'
        self.assertFlags(self.fig(svg), "id 중복")


class TestRelativeLinks(Base):
    def _with_link(self, href: str) -> str:
        return self.good.replace(
            '<p class="define"><strong>혼동 주의 →</strong> <a href="#sec-02">용어 바꿔 부르기</a></p>',
            f'<p class="define"><strong>혼동 주의 →</strong> <a href="#sec-02">용어 바꿔 부르기</a></p>\n'
            f'<p class="define"><strong>정리노트 →</strong> <a href="{href}">정리노트</a></p>',
            1,
        )

    def test_valid_relative_file_and_anchor(self):
        note = self.tmp / "note.html"
        note.write_text('<html><body><article id="s1-ok"><h3>OK</h3></article></body></html>', encoding="utf-8")
        self.assertEqual(check.check_html(self._with_link("note.html"), self.spec, html_dir=self.tmp), [])
        self.assertEqual(check.check_html(self._with_link("note.html#s1-ok"), self.spec, html_dir=self.tmp), [])

    def test_missing_relative_file_flagged(self):
        probs = check.check_html(self._with_link("missing.html"), self.spec, html_dir=self.tmp)
        self.assertTrue(any("상대 링크" in p for p in probs), probs)

    def test_missing_relative_anchor_flagged(self):
        note = self.tmp / "note2.html"
        note.write_text('<html><body><article id="s1-real"><h3>Real</h3></article></body></html>', encoding="utf-8")
        probs = check.check_html(self._with_link("note2.html#s1-nope"), self.spec, html_dir=self.tmp)
        self.assertTrue(any("상대 앵커 링크" in p for p in probs), probs)


if __name__ == "__main__":
    unittest.main()
