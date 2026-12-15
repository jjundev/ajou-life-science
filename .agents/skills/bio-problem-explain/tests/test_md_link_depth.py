"""Side-folder Markdown links must reach real files from where the MD is published.

Exam MD lives two levels down (`시험예상/<범위>/.pack/vK/`); review (`.assets/`) and
forecast (`.pack/`) MD one level down. A single `../` broke every exam MD link.
"""
import json
import os
import re
from urllib.parse import unquote

import pytest
from exam_helpers import repo, approved_exam  # noqa: F401  (fixtures)
from helpers import approved
from mpe_cli import load_run, load_artifacts, load_fragments
from mpe_shared import rebase_md
from mpe_source import sha256
from test_cli import call, published_pack
from test_exam_pipeline import build_exam_run
from test_forecast_pipeline import build_run, approve

LINK = re.compile(r'(?<!!)\[[^\]]*\]\(([^)\s]+)\)')


def file_links(md):
    """Relative file links of a Markdown file (anchors-only and external links skipped)."""
    return [t for t in LINK.findall(md.read_text(encoding='utf-8'))
            if not t.startswith('#') and not re.match(r'^[A-Za-z][A-Za-z0-9+.-]*:', t)]


def unresolved(md):
    return [t for t in file_links(md) if not (md.parent / unquote(t.partition('#')[0])).is_file()]


@pytest.mark.parametrize('side,expected', [('.assets', '../a.html'), ('.pack', '../a.html'),
                                           ('.pack/v5', '../../a.html'), ('.pack/v5/', '../../a.html')])
def test_rebase_md_climbs_one_level_per_side_segment(side, expected):
    assert rebase_md('[x](a.html#s) [y](#k) [z](https://e.x)', side) == f'[x]({expected}#s) [y](#k) [z](https://e.x)'


def test_rebase_md_strips_own_multi_level_side_prefix():
    assert rebase_md('![f](.pack/v5/figures_a/1.svg)', '.pack/v5') == '![f](figures_a/1.svg)'


def test_published_exam_md_links_reach_files(tmp_path, repo, approved_exam):
    run, item = build_exam_run(tmp_path, repo, approved_exam)
    (item['folder'] / 'review.json').write_text(json.dumps(approved(item['pack'], load_fragments(item), load_artifacts(item))))
    result = call('publish', '--run', run)
    assert result.returncode == 0, result.stderr
    md = approved_exam.parent / '.pack/v1/문제해설_1장-6장_시험예상_v1.md'
    links = file_links(md)
    assert any(unquote(t).startswith('../../') for t in links)  # presentation/original links leave .pack/v1
    assert links and unresolved(md) == []


def test_exam_check_rejects_md_link_one_level_short(tmp_path, repo, approved_exam):
    run, item = build_exam_run(tmp_path, repo, approved_exam)
    artifacts = load_artifacts(item)
    # Reproduce the old output (one `../` for a two-level side folder) with a consistent manifest.
    text = artifacts.md.read_text(encoding='utf-8')
    broken = re.sub(r'(?<!!)(\[[^\]]*\]\()\.\./\.\./', r'\1../', text)
    assert broken != text
    artifacts.md.write_text(broken, encoding='utf-8')
    manifest = json.loads(artifacts.manifest.read_text(encoding='utf-8'))
    manifest['files'][artifacts.md.relative_to(artifacts.html.parent).as_posix()] = sha256(artifacts.md)
    artifacts.manifest.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    result = call('check', '--run', run)
    assert result.returncode == 1
    assert '링크 파일 없음' in result.stdout + result.stderr


def test_published_forecast_md_links_reach_files(tmp_path):
    source, run, item = build_run(tmp_path)
    approve(item)
    result = call('publish', '--run', run)
    assert result.returncode == 0, result.stderr
    md = source.parent / '.pack/문제해설_4장_웹과제예상_v5.md'
    assert file_links(md) and unresolved(md) == []


def test_published_review_md_links_reach_files(tmp_path):
    repo, source = published_pack(tmp_path)
    mds = [p for p in (source.parent / '.assets').glob('*.md') if p.name.startswith('문제설명_')]
    assert len(mds) == 1
    assert file_links(mds[0]) and unresolved(mds[0]) == []


# Shared-template rendering checks (same note-template for every profile).
TABLE = ('<table><thead><tr><th>구분</th><th>1분기</th><th>2분기</th><th>3분기</th><th>4분기</th><th>합계</th></tr></thead>'
         '<tbody><tr><td>개체수</td><td>4,200</td><td>2,900</td><td>3,150</td><td>1,875</td><td>12,125</td></tr>'
         '<tr><td>출생률</td><td>0.42</td><td>0.29</td><td>0.315</td><td>0.1875</td><td>1.2125</td></tr></tbody></table>')

SPLIT_TOKENS = '''(pane) => {
  const out = [];
  for (const cell of pane.querySelectorAll('td, th')) {
    const walker = document.createTreeWalker(cell, NodeFilter.SHOW_TEXT);
    for (let n = walker.nextNode(); n; n = walker.nextNode()) {
      for (const m of n.data.matchAll(/\\S+/g)) {
        const r = document.createRange(); r.setStart(n, m.index); r.setEnd(n, m.index + m[0].length);
        if (new Set([...r.getClientRects()].filter((x) => x.width > 0).map((x) => Math.round(x.top))).size > 1) out.push(m[0]);
      }
    }
  }
  return out;
}'''


@pytest.fixture
def table_page_url(tmp_path):
    import threading
    from dataclasses import replace
    from helpers import acceptance_pack
    from mpe_render import build_explanation
    from mpe_browser import preview_server
    pack, fragments = acceptance_pack(tmp_path / 'repo')
    first = replace(pack.problems[0], conditions_html=pack.problems[0].conditions_html + TABLE)
    pack = replace(pack, problems=(first, *pack.problems[1:]))
    artifacts = build_explanation(pack, fragments, tmp_path / 'stage', tmp_path / 'repo')
    server, path = preview_server(artifacts, tmp_path / 'repo', pack.path.parent)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    yield f'http://127.0.0.1:{server.server_port}/{path}'
    server.shutdown()
    thread.join()
    server.server_close()


def test_table_cells_keep_numbers_whole_and_toc_marks_current(table_page_url):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        try:
            for width, height in ((1280, 900), (375, 812)):
                page = browser.new_page(viewport={'width': width, 'height': height})
                page.goto(table_page_url + '#p1')
                page.wait_for_timeout(300)
                pane = page.locator('.problem-pane[data-problem-for="p1"]')
                if not pane.is_visible():
                    page.get_by_role('button', name='문제 보기').filter(visible=True).first.click()
                    page.wait_for_timeout(300)
                assert pane.is_visible(), width
                assert pane.locator('td', has_text='4,200').count() == 1
                assert pane.evaluate(SPLIT_TOKENS) == [], width
                assert page.evaluate('document.scrollingElement.scrollWidth <= document.documentElement.clientWidth'), width
                for pid in ('p1', 'p3'):
                    page.goto(table_page_url + '#' + pid)
                    page.wait_for_timeout(200)
                    current = page.locator('#panel-left .toc-list a[aria-current="true"]')
                    assert current.count() == 1 and current.get_attribute('href') == '#' + pid, (width, pid)
                page.close()
        finally:
            browser.close()
