"""TEST ONLY: table cells keep words whole and wide tables scroll inside themselves."""
import json
import re

import pytest
from playwright.sync_api import sync_playwright, expect

import exam_fixtures
from exam_fixtures import make_candidates

# Long header text squeezes the columns, which used to split the numbers at 375px.
NUMBERS = ('<table><thead><tr><th>포도당 한 분자가 분해될 때 단계별로 생성되는 ATP의 양</th><th>1단계</th>'
           '<th>2단계</th><th>3단계</th><th>4단계</th><th>합계</th></tr></thead><tbody>'
           '<tr><td>세포호흡</td><td>4,200</td><td>2,900</td><td>12,600</td><td>8,750</td><td>28,450</td></tr>'
           '</tbody></table>')
WIDE = ('<table><thead><tr>' + ''.join(f'<th>구간{i}</th>' for i in range(14)) + '</tr></thead><tbody><tr>'
        + ''.join('<td>120,000</td>' for _ in range(14)) + '</tr></tbody></table>')
BLOCK = re.compile(r'<style id="exam-tables">.*?</style>', re.S)

MEASURE = """() => {
  const card = [...document.querySelectorAll('article.card')].find(c => c.getClientRects().length);
  const splits = [];
  for (const cell of card.querySelectorAll('table th, table td')) {
    const walker = document.createTreeWalker(cell, NodeFilter.SHOW_TEXT);
    for (let n = walker.nextNode(); n; n = walker.nextNode()) {
      for (const m of n.data.matchAll(/\\S+/g)) {
        const r = document.createRange();
        r.setStart(n, m.index); r.setEnd(n, m.index + m[0].length);
        const tops = new Set([...r.getClientRects()].filter(x => x.width > 0).map(x => Math.round(x.top)));
        if (tops.size > 1) splits.push(m[0]);
      }
    }
  }
  const vw = document.documentElement.clientWidth;
  const boxes = [document.documentElement, document.body, document.querySelector('main'), card];
  const overflow = boxes.filter(e => e && e.scrollWidth > e.clientWidth + 1).map(e => e.tagName);
  const tables = [...card.querySelectorAll('table')].map(t => ({
    right: t.getBoundingClientRect().right, scroll: t.scrollWidth > t.clientWidth + 1, display: getComputedStyle(t).display}));
  return {id: card.id, splits, overflow, tables, vw};
}"""


def _build(repo, monkeypatch):
    def with_tables(*args, **kwargs):
        rows = make_candidates(*args, **kwargs)
        for row in rows:
            row['problem_html'] = re.sub(r'(<ul class="choices">|$)', NUMBERS + WIDE + r'\1', row['problem_html'], count=1)
        return rows
    monkeypatch.setattr(exam_fixtures, 'make_candidates', with_tables)
    question = exam_fixtures.make_pack(repo)
    practice = question.with_name(question.name.replace('_v', '_연습형_v'))
    return question, practice


def _measure(page, path, ids):
    rows = []
    for id_ in ids:
        page.goto(path.as_uri() + '#' + id_)
        expect(page.locator('#' + id_)).to_be_visible()
        rows.append(page.evaluate(MEASURE))
    return rows


@pytest.fixture
def built(repo, monkeypatch):
    return _build(repo, monkeypatch)


def test_practice_mirrors_exam_table_rules_and_old_exams_rerender_unchanged(built):
    from exam_presentations import practice_from_exam, set_hash
    question, practice = built
    src = question.parent / '.pack' / 'v1'
    pack = json.loads((src / 'pack.json').read_text())
    exam = question.read_text()
    block = BLOCK.search(exam)[0]
    assert BLOCK.search(practice.read_text())[0] == block
    # An exam published before the rule has no block, so its practice rerender keeps its old bytes.
    old = practice_from_exam(BLOCK.sub('', exam), pack, set_hash(src))
    assert 'exam-tables' not in old
    assert old == practice.read_text().replace(block, '', 1)


@pytest.mark.parametrize('width', [1280, 375])
def test_table_cells_do_not_split_and_page_does_not_overflow(built, width):
    question, practice = built
    with sync_playwright() as pw:
        browser = pw.chromium.launch(headless=True)
        # Card changes slide in by 24px; measure the settled layout.
        page = browser.new_page(viewport=dict(width=width, height=900), reduced_motion='reduce')
        for path in (question, practice):
            for row in _measure(page, path, ['p1', 'p56']):
                where = f'{path.name} {row["id"]} {width}px'
                assert row['splits'] == [], where
                assert row['overflow'] == [], where
                assert len(row['tables']) == 2, where
                assert all(t['display'] == 'block' and t['right'] <= row['vw'] + 1 for t in row['tables']), where
                if width == 375:
                    assert row['tables'][1]['scroll'], where + ': 넓은 표는 표 안에서 가로 스크롤'
        # The scorecard is a fixed grid built after submission; the rule leaves it a table.
        page.goto(question.as_uri() + '#p75')
        page.locator('#submit-exam').click()
        page.locator('#exam-scorecard').wait_for(state='attached')
        assert page.evaluate("getComputedStyle(document.getElementById('exam-scorecard')).display") == 'table'
        browser.close()


def test_without_table_rules_the_cells_split(built, tmp_path):
    """Control: the measurement detects the original defect."""
    question, _ = built
    broken = question.with_name('broken.html')
    broken.write_text(BLOCK.sub('', question.read_text()))
    with sync_playwright() as pw:
        browser = pw.chromium.launch(headless=True)
        page = browser.new_page(viewport=dict(width=375, height=900), reduced_motion='reduce')
        row = _measure(page, broken, ['p1'])[0]
        browser.close()
    assert {'4,200', '2,900'} <= set(row['splits'])
    assert row['overflow'], '넓은 표가 스크롤 영역 없이 페이지를 넘친다'
