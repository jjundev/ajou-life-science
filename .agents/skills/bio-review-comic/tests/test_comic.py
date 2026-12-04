"""Behavioral contracts for the comic pipeline; test images are never lesson art."""
import copy
import importlib.util
import json
from pathlib import Path
import struct
import sys
import tempfile
import unittest
import unicodedata
import zlib
from unittest.mock import patch

SCRIPTS = Path(__file__).resolve().parents[1] / 'scripts'
sys.path.insert(0, str(SCRIPTS))
SCRIPT = SCRIPTS / 'comic.py'


def png(path, rgb=(218, 231, 247), size=(640, 400)):
    """A valid, visibly synthetic test raster, not generated comic content."""
    def chunk(kind, data):
        return struct.pack('>I', len(data)) + kind + data + struct.pack('>I', zlib.crc32(kind + data))
    path.parent.mkdir(parents=True, exist_ok=True)
    width, height = size
    raw = (b'\x00' + bytes(rgb) * width) * height
    path.write_bytes(b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', struct.pack('>IIBBBBB', width, height, 8, 2, 0, 0, 0)) + chunk(b'IDAT', zlib.compress(raw)) + chunk(b'IEND', b''))
    return path


def source(repo):
    folder = repo / unicodedata.normalize('NFD', '복습노트') / '1105'
    folder.mkdir(parents=True)
    path = folder / unicodedata.normalize('NFD', '정리노트_1105_Test.html')
    path.write_text('''<!DOCTYPE html><html><head><title>생명 노트</title></head>
<body data-range="1105"><main><div class="hero"><h1>생명 노트</h1></div>
<section id="s0"><h2>생명의 재료</h2>
<article class="topic" id="s0-miller"><h3>유기물과 생명</h3>
<div class="layer eli5"><p>유기물이 검출되었어요.</p></div>
<div class="layer formal"><p>살아 있는 세포를 만든 것은 아니에요.</p></div>
<div class="layer supp" id="extra"><span class="badge supp">보충 · 수업에서 다루지 않았어요</span><p>반응에는 조건이 필요해요.</p></div>
<div class="sum" hidden><p class="sum-lead">재료와 세포는 달라요.</p></div></article>
<article class="topic" id="s0-recap"><h3>지난 수업 복습</h3><p>재료와 생명을 구별해요.</p></article>
</section><section id="s1"><h2>마무리</h2>
<article class="topic" id="s1-cheatsheet"><h3>시험 직전 한 장 요약</h3><table><tr><th>주제</th><th>핵심</th></tr><tr><td>실험</td><td>재료 검출</td></tr></table></article>
<article class="topic" id="s1-next"><h3>다음 시간 예고</h3><p>아직 배우지 않은 내용</p></article>
<article class="topic" id="s1-links"><h3>함께 보면 좋은 자료</h3><a href="other.html">자료</a></article>
</section></main></body></html>''', encoding='utf-8')
    return path


class ComicPipeline(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if not SCRIPT.exists():
            return
        spec = importlib.util.spec_from_file_location('bio_comic', SCRIPT)
        cls.api = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(cls.api)

    def setUp(self):
        self.assertTrue(SCRIPT.exists(), 'comic.py must implement the approved pipeline')
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.repo = Path(self.tmp.name) / 'repo'
        self.note = source(self.repo)
        self.run = Path(self.tmp.name) / 'run'
        self.api.extract(self.repo, '1105', self.run, review_version=1)

    def read(self, name):
        return json.loads((self.run / name).read_text())

    def write(self, name, data):
        (self.run / name).write_text(json.dumps(data, ensure_ascii=False), encoding='utf-8')

    def ready(self, held=False):
        book, src = self.read('storyboard.json'), self.read('source.json')
        book['characters'] = [{'id': 'guide', 'name': '안내자', 'role': '관계 설명', 'appearance': '남색 조끼와 둥근 안경', 'voice': '짧고 정확한 설명'}, {'id': 'student', 'name': '학생', 'role': '질문과 자기수정', 'appearance': '노란 후드와 검은 단발', 'voice': '구체적인 질문'}]
        book['style'] = '생물의 실제 구조를 살린 절제된 학습만화. 같은 대상의 색과 모양 유지.'
        for index, page in enumerate(book['pages']):
            if held and index == 1:
                page.update(status='held', reason='그림 검토 보류')
                continue
            evidence = src['topics'][index]['evidence']
            refs = [e['id'] for e in evidence]
            page.update(clarification={'confusion': '재료 검출과 생명 생성의 혼동', 'understanding': '두 성과를 구별한다', 'evidence': refs}, analogy={'familiar': '부품과 완성품', 'mapping': [{'familiar': '부품', 'biology': '작은 유기물', 'evidence': refs}], 'limit': '생명은 사람이 조립하는 기계와 같지 않다', 'panels': [1], 'limit_panel': 4}, narrative={'mode': 'dialogue', 'cast': ['guide', 'student']}, note_link={'before': '재료와 완성품의 차이를 ', 'label': '재료와 생명 만화', 'after': '에서 비교해 보세요.'})
            page.update(status='ready', question='무엇이 검출되었을까?', summary={'text': '재료와 살아 있는 세포를 구별해요.', 'evidence': refs}, terms=[],
                        source_dependencies={'topics': [], 'files': []},
                        coverage=[{'evidence': ref, 'panels': [1], 'reason': ''} for ref in refs],
                        panels=[{'scene': f'실험의 관찰 상태 {n}', 'caption': '검출 결과를 확인해요.', 'characters': ['guide', 'student'], 'dialogue': [{'speaker': 'guide', 'text': '세포가 만들어진 것은 아니야.'}, {'speaker': 'student', 'text': '재료 검출과 구별해야겠네요.'}], 'alt': f'실험 결과를 비교하는 장면 {n}', 'evidence': refs} for n in range(1, 5)])
        self.write('storyboard.json', book)
        return book

    def images(self):
        art = png(Path(self.tmp.name) / 'fixture.png')
        for page in self.read('storyboard.json')['pages']:
            if page['status'] == 'ready':
                for n in range(1, len(page['panels']) + 1):
                    self.api.register_image(self.run, page['id'], n, art)

    def reviews(self, browser=True, automatic=True):
        fp = self.api.fingerprints(self.run)
        for pid, data in fp['pages'].items():
            worker = {'page': pid, 'checked_panels': list(range(1, len(fp['review_inputs'][pid]['images']) + 1)), 'issues': []}
            worker.update({kind: {'status': 'passed', 'fingerprint': value, 'notes': ['Synthetic test verdict']} for kind, value in data.items()})
            self.write('test-worker.json', worker)
            self.api.record_review(self.run, self.run / 'test-worker.json')
        if browser:
            png(self.run / 'checks' / 'fixture.png')
            reports = self.read('review.json')
            reports['browser'] = {'status': 'passed', 'fingerprint': fp['browser'], 'notes': ['fixture browser evidence'], 'views': [{'width': w, 'height': h, 'theme': t, 'screenshot': 'checks/fixture.png'} for w, h in ((1440, 900), (375, 812)) for t in ('light', 'dark')]}
            self.write('review.json', reports)
            if automatic and (self.run / 'preview.html').is_file() and fp['pages']:
                self.preview_fixture()

    def preview_fixture(self):
        from comic_browser import inputs_for
        from comic_browser_evidence import PREVIEW_RECORD, VIEWS, ready_panels
        from comic_contract import write
        from comic_source import digest
        inputs = inputs_for(self.run.resolve(), 'preview')
        panels = ready_panels(inputs.pages)
        out = self.run / 'checks' / 'fixture-automatic'
        views = []
        for width, height, theme in VIEWS:
            shot = png(out / f'{width}-{theme}.png', size=(width, height))
            views.append({'width': width, 'height': height, 'theme': theme, 'screenshot': shot.name,
                          'screenshot_sha256': digest(shot.read_bytes()), 'failures': [],
                          'panels_by_topic': panels, 'returned_topics': list(panels),
                          'pages': len(panels), 'panels': sum(panels.values()), 'link_round_trips': len(panels)})
        path = out / 'report.json'
        write(path, {'schema_version': 2, 'stage': 'preview', 'status': 'passed', 'link_mode': 'history',
                     'run': str(self.run.resolve()), 'input_hashes': inputs.hashes(), 'local_resources': {},
                     'views': views, 'failures': [],
                     'held': [{'id': p['id'], 'reason': p['reason']} for p in inputs.pages if p['status'] == 'held']})
        self.write(PREVIEW_RECORD, {'report': str(path), 'sha256': digest(path.read_bytes())})

    def page_flow_fixture(self):
        self.run = Path(self.tmp.name) / 'page-flow'
        self.api.extract(self.repo, '1105', self.run)
        return self.ready()

    def page_report(self, task, status='passed'):
        snapshot = self.read(task['file'])
        result = {'task': snapshot['id'], 'checks': {
            kind: {'status': status, 'notes': ['Synthetic check'],
                   'checked_panels': snapshot['panels']}
            for kind in snapshot['checks']}}
        self.write('page-worker.json', result)
        return self.api.record_review(self.run, self.run / 'page-worker.json')

    def page_art(self, task):
        snapshot = self.read(task['file'])
        art = png(Path(self.tmp.name) / 'test-page-art.png')
        from comic_source import digest
        rows = [{'panel': job['panel'], 'prompt_sha256': job['prompt_sha256'],
                 'image': str(art), 'sha256': digest(art.read_bytes())}
                for job in snapshot['jobs']]
        self.write('generation.json', {'task': snapshot['id'], 'images': rows,
                                      'image_calls': len(rows)})
        return self.run / 'generation.json'

    def test_page_generation_waits_for_content_but_not_other_drafts(self):
        book = self.page_flow_fixture()
        book['pages'][1]['status'] = 'draft'
        self.write('storyboard.json', book)
        pid = book['pages'][0]['id']
        with self.assertRaisesRegex(ValueError, '내용'):
            self.api.prepare_page(self.run, pid, 'generate')
        content = self.api.prepare_page(self.run, pid, 'content')
        packet = self.read(content['file'])
        self.assertNotIn(book['pages'][1]['id'], packet['sources'])
        view = Path(content['file']).parent / packet['preview']['file']
        self.assertIn('data-planned-scene', view.read_text())
        self.page_report(content)
        task = self.api.prepare_page(self.run, pid, 'generate')
        self.assertEqual(task['pending'], 4)
        self.api.register_generation(self.run, self.page_art(task))
        self.assertEqual(self.api.prepare_page(self.run, pid, 'generate')['pending'], 0)

    def test_panel_art_gap_only_changes_composition(self):
        book = self.page_flow_fixture()
        pid = book['pages'][0]['id']
        self.page_report(self.api.prepare_page(self.run, pid, 'content'))
        generation = self.api.prepare_page(self.run, pid, 'generate')
        self.api.register_generation(self.run, self.page_art(generation))
        before = self.api.fingerprints(self.run, pid)['pages'][pid]

        book['pages'][0]['panels'][0]['art_gap_px'] = 12
        self.write('storyboard.json', book)
        after = self.api.fingerprints(self.run, pid)['pages'][pid]
        self.assertEqual(after['content'], before['content'])
        self.assertEqual(after['art'], before['art'])
        self.assertNotEqual(after['composition'], before['composition'])

        assignment = self.api.prepare_page(self.run, pid, 'review')
        preview = Path(assignment['file']).parent / 'preview.html'
        self.assertEqual(preview.read_text(encoding='utf-8').count('margin-block-start:12px'), 1)

    def test_copy_edits_keep_art_and_stale_approval_cannot_win(self):
        book = self.page_flow_fixture()
        pid = book['pages'][0]['id']
        self.page_report(self.api.prepare_page(self.run, pid, 'content'))
        generation = self.api.prepare_page(self.run, pid, 'generate')
        self.api.register_generation(self.run, self.page_art(generation))
        self.page_report(self.api.prepare_page(self.run, pid, 'review'))
        book['pages'][0]['analogy']['limit'] += ' 수정된 한계'
        self.write('storyboard.json', book)
        older = self.api.prepare_page(self.run, pid, 'content')
        self.assertEqual(self.page_report(older)['status'], 'recorded')
        self.assertEqual(self.api.prepare_page(self.run, pid, 'generate')['pending'], 0)
        review = self.api.prepare_page(self.run, pid, 'review')
        self.assertEqual(list(self.read(review['file'])['checks']), ['composition'])
        newer = self.api.prepare_page(self.run, pid, 'content')
        self.page_report(newer, 'failed')
        self.assertEqual(self.page_report(older)['status'], 'stale')
        with self.assertRaisesRegex(ValueError, '내용'):
            self.api.prepare_page(self.run, pid, 'generate')

    def test_snapshot_report_survives_a_concurrent_edit_and_old_art_is_rejected(self):
        book = self.page_flow_fixture()
        pid = book['pages'][0]['id']
        content = self.api.prepare_page(self.run, pid, 'content')
        self.page_report(content)
        generation = self.api.prepare_page(self.run, pid, 'generate')
        report = self.page_art(generation)
        book['pages'][0]['panels'][0]['scene'] += ' 방향을 반대로 그린다.'
        self.write('storyboard.json', book)
        self.assertEqual(self.page_report(content)['status'], 'stale')
        with self.assertRaisesRegex(ValueError, '지문'):
            self.api.register_generation(self.run, report)
        self.assertEqual(self.read('images.json'), {})
        self.page_report(self.api.prepare_page(self.run, pid, 'content'))
        self.assertEqual(self.api.prepare_page(self.run, pid, 'generate')['pending'], 4)

    def test_delayed_failed_report_blocks_restored_input_and_inheritance(self):
        book = self.page_flow_fixture()
        pid = book['pages'][0]['id']
        earlier_pass = self.api.prepare_page(self.run, pid, 'content')
        self.page_report(earlier_pass)
        failure = self.api.prepare_page(self.run, pid, 'content')
        earlier_run = Path(self.tmp.name) / 'earlier-pass'
        self.api.extract(self.repo, '1105', earlier_run, reuse=self.run)
        self.api.reuse_reviews(earlier_run, self.run)
        edited = copy.deepcopy(book)
        edited['pages'][0]['panels'].pop()
        self.write('storyboard.json', edited)
        self.assertEqual(self.page_report(failure, 'failed')['status'], 'stale')
        self.write('storyboard.json', book)
        self.api.reuse_reviews(self.run, earlier_run)
        with self.assertRaisesRegex(ValueError, '내용'):
            self.api.prepare_page(self.run, pid, 'generate')
        self.assertEqual(self.page_report(earlier_pass)['status'], 'stale')

    def test_v2_publishes_with_frozen_style_and_continuity_references(self):
        self.run = Path(self.tmp.name) / 'single-v2'
        self.api.extract(self.repo, '1105', self.run, page='s0-miller')
        book = self.ready()
        pid = book['pages'][0]['id']
        ref = png(self.repo / 'reference.png')
        book['pages'][0]['panels'][0]['art_references'] = [{'path': ref.name, 'kind': 'continuity'}]
        self.write('storyboard.json', book)
        self.page_report(self.api.prepare_page(self.run, pid, 'content'))
        task = self.api.prepare_page(self.run, pid, 'generate')
        self.api.register_generation(self.run, self.page_art(task))
        visual = self.api.prepare_page(self.run, pid, 'review')
        self.assertEqual(len(self.read(visual['file'])['art_references'][f'{pid}/01']), 2)
        self.page_report(visual)
        self.api.build(self.run)
        fp = self.api.fingerprints(self.run)
        reports = self.read('review.json')
        png(self.run / 'checks/fixture.png')
        reports['browser'] = {'status': 'passed', 'fingerprint': fp['browser'], 'notes': ['Synthetic browser verdict'],
                              'views': [{'width': w, 'height': h, 'theme': t, 'screenshot': 'checks/fixture.png'}
                                        for w, h in ((1440, 900), (375, 812)) for t in ('light', 'dark')]}
        self.write('review.json', reports)
        self.preview_fixture()
        version = Path(self.api.publish(self.run, link_notes=False)['version'])
        ref.unlink()
        self.assertEqual(self.api.check(version, 'reviewed')['ready'], 1)
        resumed = Path(self.tmp.name) / 'resumed'
        self.api.extract(self.repo, '1105', resumed, page=pid, reuse=version)
        self.api.reuse_reviews(resumed, version)
        self.assertEqual(self.api.prepare_page(resumed, pid, 'generate')['pending'], 0)

    def test_source_diagram_changes_reopen_art_and_accept_relative_parent(self):
        path = png(self.note.parent.parent / 'diagram.png')
        self.note.write_text(self.note.read_text().replace('<p>유기물이', '<img src="../diagram.png"><p>유기물이', 1))
        book = self.page_flow_fixture()
        pid = book['pages'][0]['id']
        self.page_report(self.api.prepare_page(self.run, pid, 'content'))
        self.api.register_generation(self.run, self.page_art(self.api.prepare_page(self.run, pid, 'generate')))
        self.page_report(self.api.prepare_page(self.run, pid, 'review'))
        png(path, rgb=(1, 2, 3))
        self.page_report(self.api.prepare_page(self.run, pid, 'content'))
        self.assertEqual(self.api.prepare_page(self.run, pid, 'generate')['pending'], 0)
        review = self.api.prepare_page(self.run, pid, 'review')
        self.assertEqual(set(self.read(review['file'])['checks']), {'art', 'composition'})

    def test_inventory_covers_review_summary_and_excludes_future_and_links(self):
        src = self.read('source.json')
        self.assertEqual([(t['id'], t['include']) for t in src['topics']], [('s0-miller', True), ('s0-recap', True), ('s1-cheatsheet', True), ('s1-next', False), ('s1-links', False)])
        evidence = src['topics'][0]['evidence']
        self.assertEqual([e['text'] for e in evidence], ['유기물이 검출되었어요.', '살아 있는 세포를 만든 것은 아니에요.', '반응에는 조건이 필요해요.'])
        self.assertEqual(evidence[-1]['scope'], 'supplement')

    def test_explicit_nfc_path_resolves_nfd_and_ambiguity_does_not_choose(self):
        self.assertEqual(self.api.resolve(self.repo, unicodedata.normalize('NFC', str(self.note))), self.note.resolve())
        other = self.note.with_name('정리노트_1105_Other.html')
        other.write_text(self.note.read_text())
        with self.assertRaisesRegex(ValueError, '여러 후보'):
            self.api.resolve(self.repo, '1105')

    def test_unknown_nonlearning_page_is_not_silently_excluded(self):
        self.note.write_text(self.note.read_text().replace('id="s1-links"', 'id="s1-custom"').replace('함께 보면 좋은 자료', '새로운 분류'))
        with self.assertRaisesRegex(ValueError, '근거|본문'):
            self.api.extract(self.repo, '1105', self.run / 'unknown', review_version=1)

    def test_source_drift_blocks_check_and_missing_source_blocks_build(self):
        self.ready()
        self.note.write_text(self.note.read_text().replace('유기물이 검출', '세포가 검출'))
        with self.assertRaisesRegex(ValueError, '원본.*변경'):
            self.api.check(self.run, 'storyboard')
        self.note.unlink()
        with self.assertRaisesRegex(ValueError, '원본'):
            self.api.build(self.run)

    def test_panel_limit_and_complete_evidence_coverage(self):
        book = self.ready()
        book['pages'][0]['panels'] = book['pages'][0]['panels'][:3]
        self.write('storyboard.json', book)
        with self.assertRaisesRegex(ValueError, '4.*8'):
            self.api.check(self.run, 'storyboard')
        book = self.ready()
        book['pages'][0]['coverage'].pop()
        self.write('storyboard.json', book)
        with self.assertRaisesRegex(ValueError, '근거.*누락|coverage'):
            self.api.check(self.run, 'storyboard')

    def test_unknown_refs_and_unsupported_omissions_are_rejected(self):
        book = self.ready()
        book['pages'][0]['panels'][0]['evidence'] = ['invented']
        self.write('storyboard.json', book)
        with self.assertRaisesRegex(ValueError, '근거'):
            self.api.check(self.run, 'storyboard')
        book = self.ready()
        book['pages'][0]['coverage'][0] = {'evidence': book['pages'][0]['coverage'][0]['evidence'], 'panels': [], 'reason': ''}
        self.write('storyboard.json', book)
        with self.assertRaisesRegex(ValueError, '생략'):
            self.api.check(self.run, 'storyboard')

    def test_prompt_reuse_requires_exact_prompt_and_image_hash(self):
        self.ready(); self.images()
        self.assertTrue(all(j['reusable'] for j in self.api.prompts(self.run)['jobs']))
        book = self.read('storyboard.json'); book['pages'][0]['panels'][0]['scene'] += ' 다른 방향'
        self.write('storyboard.json', book)
        jobs = self.api.prompts(self.run)['jobs']
        self.assertFalse(jobs[0]['reusable']); self.assertTrue(jobs[1]['reusable'])
        with self.assertRaisesRegex(ValueError, '그림.*변경|그림.*오래'):
            self.api.check(self.run, 'images')

    def test_missing_and_invalid_rasters_cannot_publish(self):
        self.ready()
        with self.assertRaisesRegex(ValueError, '그림'):
            self.api.check(self.run, 'images')
        bad = Path(self.tmp.name) / 'bad.png'; bad.write_text('<svg/>')
        with self.assertRaisesRegex(ValueError, '이미지|그림|PNG'):
            self.api.register_image(self.run, 's0-miller', 1, bad)

    def test_build_escapes_text_preserves_supplement_and_source_links(self):
        book = self.ready(); book['pages'][0]['panels'][0]['caption'] = '<script>alert(1)</script>'
        self.write('storyboard.json', book); self.images()
        output = self.api.build(self.run)
        text = output.read_text()
        self.assertIn('&lt;script&gt;alert(1)&lt;/script&gt;', text)
        self.assertIn('보충 · 수업에서 다루지 않았어요', text)
        self.assertIn('#s0-miller', text)
        self.assertIn('target="_self"', text)
        self.assertNotIn("'od-note-read:'", text)
        self.assertIn("'od-comic-read:'", text)

    def test_content_change_invalidates_reviews(self):
        self.ready(); self.images(); self.api.build(self.run); self.reviews()
        self.assertEqual(self.api.check(self.run, 'reviewed')['status'], 'complete')
        book = self.read('storyboard.json'); book['pages'][0]['panels'][0]['dialogue'][0]['text'] += ' 새 설명'
        self.write('storyboard.json', book)
        self.images()
        with self.assertRaisesRegex(ValueError, '검토'):
            self.api.check(self.run, 'reviewed')

    def test_publish_requires_browser_review_and_preserves_previous_version(self):
        self.ready(); self.images(); self.api.build(self.run); self.reviews(browser=False)
        with self.assertRaisesRegex(ValueError, '브라우저'):
            self.api.publish(self.run)
        self.reviews(); result = self.api.publish(self.run)
        old_html = Path(result['html']).read_bytes()
        old_version = Path(result['version'])
        self.assertTrue(old_version.is_dir())
        result2 = self.api.publish(self.run)
        self.assertEqual(result['version'], result2['version'])
        self.assertEqual(Path(result2['html']).read_bytes(), old_html)
        self.assertIn('data-bio-comic', self.note.read_text())

    def test_held_pages_stay_visible_and_are_not_complete(self):
        self.ready(held=True); self.images()
        output = self.api.build(self.run)
        self.assertIn('그림 검토 보류', output.read_text())
        self.assertIn('id="s0-recap"', output.read_text())
        self.reviews()
        self.assertEqual(self.api.check(self.run, 'browser')['status'], 'partial')
        result = self.api.publish(self.run)
        self.assertEqual(result['status'], 'partial')
        self.assertIn('일부 보류', Path(result['html']).read_text())

    def test_new_run_requires_preview_browser_evidence_before_writing_publication(self):
        self.ready(); self.images(); self.api.build(self.run); self.reviews(automatic=False)
        note = self.note.read_bytes()
        with self.assertRaisesRegex(ValueError, '미리보기.*browser-check'):
            self.api.publish(self.run)
        self.assertEqual(self.note.read_bytes(), note)
        self.assertFalse((self.run / 'publication.json').exists())
        self.assertFalse((self.note.parent / '.assets').exists())

    def test_existing_run_without_browser_gate_keeps_its_publication_contract(self):
        source = self.read('source.json')
        del source['browser_gate_version']
        self.write('source.json', source)
        self.ready(); self.images(); self.api.build(self.run); self.reviews(automatic=False)
        result = self.api.publish(self.run)
        self.assertTrue(Path(result['html']).is_file())
        self.assertNotIn('preview_report_sha256', result)
        new = Path(self.tmp.name) / 'new-with-legacy-inputs'
        self.api.extract(self.repo, '1105', new, reuse=Path(result['version']), review_version=1)
        self.assertEqual(json.loads((new / 'source.json').read_text())['browser_gate_version'], 1)
        self.assertFalse((new / 'browser-preview.json').exists())

    def test_extraction_is_non_destructive_and_reuses_only_unchanged_topics(self):
        self.ready(); self.images(); before = (self.run / 'storyboard.json').read_bytes()
        with self.assertRaisesRegex(ValueError, '이미'):
            self.api.extract(self.repo, '1105', self.run, review_version=1)
        self.assertEqual((self.run / 'storyboard.json').read_bytes(), before)
        self.note.write_text(self.note.read_text().replace('재료와 생명을 구별', '재료와 세포를 비교'))
        newer = Path(self.tmp.name) / 'newer'
        self.api.extract(self.repo, '1105', newer, reuse=self.run, review_version=1)
        pages = json.loads((newer / 'storyboard.json').read_text())['pages']
        self.assertEqual([p['status'] for p in pages], ['ready', 'draft', 'ready'])

    def test_review_reuse_checks_source_dependencies_and_preserves_original_report(self):
        book = self.ready()
        book['pages'][2]['source_dependencies'] = {'topics': ['s0-recap'], 'files': []}
        self.write('storyboard.json', book)
        self.images()
        self.api.build(self.run)
        self.reviews()
        archive = Path(self.api.publish(self.run)['version'])

        self.note.write_bytes(self.note.read_bytes().replace('재료와 생명을 구별'.encode(), '재료와 세포를 비교'.encode()))
        with self.assertRaisesRegex(ValueError, '원본.*변경'):
            self.api.check(archive, 'reviewed')
        newer = Path(self.tmp.name) / 'newer'
        self.api.extract(self.repo, '1105', newer, reuse=archive, review_version=1)
        before = (newer / 'review.json').read_bytes()
        result = self.api.reuse_reviews(newer, archive, dry_run=True)['pages']
        self.assertEqual((newer / 'review.json').read_bytes(), before)
        self.assertEqual(result['s0-miller']['status'], 'eligible')
        self.assertIn('source_changed', result['s0-recap']['reasons'])
        self.assertIn('related_source_changed', result['s1-cheatsheet']['reasons'])
        self.assertEqual(result['s1-cheatsheet']['related_topics'], ['s0-recap'])

        self.api.reuse_reviews(newer, archive)
        report = json.loads((newer / 'review.json').read_text())
        self.assertEqual(set(report['pages']), {'s0-miller'})
        self.assertNotIn('browser', report)
        original = self.read('review.json')['pages']['s0-miller']['origin']
        inherited = report['pages']['s0-miller']['origin']
        self.assertEqual(inherited['sha256'], original['sha256'])
        self.assertEqual((newer / inherited['report']).read_bytes(), (archive / original['report']).read_bytes())
        self.assertEqual(inherited['kind'], 'inherited')

    def test_review_reuse_rechecks_report_and_never_supplies_browser_review(self):
        self.ready(held=True)
        self.images()
        self.reviews()
        newer = Path(self.tmp.name) / 'newer'
        self.api.extract(self.repo, '1105', newer, reuse=self.run, review_version=1)
        pages = self.api.reuse_reviews(newer, self.run)['pages']
        self.assertEqual(pages['s0-recap']['status'], 'held')
        self.assertEqual(self.api.check(newer, 'reviewed')['status'], 'partial')
        with self.assertRaisesRegex(ValueError, '브라우저'):
            self.api.publish(newer)
        receipt = json.loads((newer / 'review.json').read_text())['pages']['s0-miller']['origin']
        (newer / receipt['report']).unlink()
        with self.assertRaisesRegex(ValueError, 's0-miller'):
            self.api.check(newer, 'reviewed')

    def test_review_reuse_detects_criteria_art_and_external_source_changes(self):
        book = self.ready()
        figure = self.repo / 'source-figure.png'
        png(figure)
        book['pages'][0]['source_dependencies']['files'] = [figure.name]
        self.write('storyboard.json', book)
        self.images()
        self.reviews(browser=False)
        newer = Path(self.tmp.name) / 'newer'
        self.api.extract(self.repo, '1105', newer, reuse=self.run, review_version=1)
        with patch('comic_reviews.criteria_digest', return_value='new criteria'):
            result = self.api.reuse_reviews(newer, self.run, dry_run=True)['pages']
            self.assertTrue(all(p['reasons'] == ['criteria_changed'] for p in result.values()))
        different = png(Path(self.tmp.name) / 'changed.png', rgb=(233, 215, 191))
        self.api.register_image(newer, 's0-recap', 1, different)
        figure.write_bytes(different.read_bytes())
        result = self.api.reuse_reviews(newer, self.run)['pages']
        self.assertEqual(result['s0-miller']['reasons'], ['source_files_changed'])
        self.assertEqual(result['s0-recap']['reasons'], ['images_changed'])
        self.assertEqual(result['s1-cheatsheet']['status'], 'inherited')

    def test_legacy_approval_cannot_be_inherited_even_when_inputs_match(self):
        self.ready()
        self.images()
        original = self.read('source.json')
        del original['review_version']
        self.write('source.json', original)
        fingerprints = self.api.fingerprints(self.run)['pages']
        self.write('review.json', {'pages': {pid: {kind: {'status': 'passed', 'fingerprint': fp, 'notes': ['Legacy fixture verdict']}
                                                 for kind, fp in values.items()} for pid, values in fingerprints.items()}})
        self.assertEqual(self.api.check(self.run, 'reviewed')['ready'], 3)
        newer = Path(self.tmp.name) / 'newer'
        self.api.extract(self.repo, '1105', newer, reuse=self.run, review_version=1)
        result = self.api.reuse_reviews(newer, self.run)['pages']
        self.assertTrue(all(p['reasons'] == ['legacy_review'] for p in result.values()))
        self.assertEqual(json.loads((newer / 'review.json').read_text()), {'pages': {}})

    def test_all_held_run_cannot_publish_empty_comic(self):
        book = self.ready()
        for page in book['pages']:
            page.update(status='held', reason='이미지 도구 사용 불가')
        self.write('storyboard.json', book)
        self.api.build(self.run); self.reviews()
        with self.assertRaisesRegex(ValueError, '모든|전부'):
            self.api.publish(self.run)

    def test_previous_html_keeps_working_image_and_original_links(self):
        self.ready(); self.images(); self.api.build(self.run); self.reviews()
        first = self.api.publish(self.run)
        book = self.read('storyboard.json'); book['pages'][0]['panels'][0]['dialogue'][0]['text'] += ' 한 번 더 확인하자.'
        self.write('storyboard.json', book)
        self.images()
        self.api.build(self.run); self.reviews()
        second = self.api.publish(self.run)
        self.assertNotEqual(first['version'], second['version'])
        from comic_render import validate_output
        backup = Path(second['version']) / 'previous.html'
        self.assertTrue(backup.is_file())
        validate_output(backup)

    def test_metadata_failure_does_not_delete_published_images(self):
        self.ready(); self.images(); self.api.build(self.run); self.reviews()
        import comic_render
        actual_write = comic_render.write
        def fail_latest(path, value):
            if Path(path).name == 'latest.json':
                raise OSError('simulated metadata disk failure')
            return actual_write(path, value)
        with patch.object(comic_render, 'write', side_effect=fail_latest):
            with self.assertRaisesRegex(OSError, 'metadata'):
                self.api.publish(self.run)
        published = next(self.note.parent.glob('학습만화_*.html'))
        comic_render.validate_output(published)
        recovered = self.api.publish(self.run)
        latest = Path(recovered['version']).parent.parent / 'latest.json'
        self.assertTrue(latest.is_file(), 'A successful retry must restore the publication index')
        self.assertEqual(json.loads(latest.read_text())['version'], recovered['version'])

    def test_clarification_analogy_and_speaker_contract(self):
        for field in ('clarification', 'analogy', 'narrative'):
            with self.subTest(field=field):
                book = self.ready(); del book['pages'][0][field]
                self.write('storyboard.json', book)
                with self.assertRaises(ValueError): self.api.check(self.run, 'storyboard')
        for mutation in ('unknown', 'no_dialogue', 'only_one', 'limit'):
            with self.subTest(mutation=mutation):
                book = self.ready(); page = book['pages'][0]
                if mutation == 'unknown': page['panels'][0]['dialogue'][0]['speaker'] = 'ghost'
                elif mutation == 'no_dialogue':
                    for panel in page['panels']: panel['dialogue'] = []
                elif mutation == 'only_one':
                    for panel in page['panels']: panel['dialogue'] = panel['dialogue'][:1]
                else: page['analogy']['limit'] = ''
                self.write('storyboard.json', book)
                with self.assertRaises(ValueError): self.api.check(self.run, 'storyboard')

    def test_character_and_dialogue_change_invalidates_image_prompt(self):
        self.ready(); self.images()
        book = self.read('storyboard.json'); book['characters'][0]['appearance'] += ' 빨간 가방'
        self.write('storyboard.json', book)
        self.assertFalse(self.api.prompts(self.run)['jobs'][0]['reusable'])
        self.images(); book['pages'][0]['panels'][0]['dialogue'][0]['text'] += ' 새 의미'
        self.write('storyboard.json', book)
        self.assertFalse(self.api.prompts(self.run)['jobs'][0]['reusable'])

    def test_object_only_page_keeps_registered_offscreen_conversation(self):
        book = self.ready()
        for page in book['pages']:
            for panel in page['panels']:
                panel['characters'] = []
                panel['scene'] = '책상 위 부품과 완성품만 확대한다. 사람은 화면 밖에 있다.'
        self.write('storyboard.json', book)
        self.assertEqual(self.api.check(self.run, 'storyboard')['status'], 'complete')
        self.assertIn('No humans, faces, hands', self.api.prompts(self.run)['jobs'][0]['prompt'])

    def test_dialogue_is_inside_scene_before_art_and_outside_caption(self):
        self.ready(); self.images()
        from comic_source import parse
        root = parse(self.api.build(self.run).read_text())
        scenes = [n for n in root.walk() if 'comic-scene' in n.classes]
        self.assertEqual(len(scenes), 12)
        for scene in scenes:
            nodes = list(scene.walk())
            balloons = [n for n in nodes if 'comic-dialogue' in n.classes]
            self.assertEqual(len(balloons), 2)
            self.assertLess(nodes.index(balloons[0]), next(i for i, n in enumerate(nodes) if n.tag == 'img'))
        for caption in [n for n in root.walk() if n.tag == 'figcaption']:
            self.assertFalse(any('comic-dialogue' in n.classes for n in caption.walk()))

    def test_links_dry_run_preserve_bytes_and_do_not_change_evidence(self):
        self.ready(); self.images(); self.api.build(self.run); self.reviews()
        before = self.note.read_bytes(); inventory = self.read('source.json')
        result = self.api.publish(self.run, link_notes=False)
        self.assertEqual(self.note.read_bytes(), before)
        dry = self.api.link_notes(self.run, dry_run=True)
        self.assertTrue(dry['changed']); self.assertEqual(self.note.read_bytes(), before)
        linked = self.api.link_notes(self.run)
        self.assertTrue(linked['changed'])
        from comic_links import strip_links
        self.assertEqual(strip_links(self.note.read_bytes().decode('utf-8')).encode(), before)
        self.assertEqual(self.api.check(self.run, 'browser')['status'], 'complete')
        self.assertFalse(self.api.link_notes(self.run)['changed'])
        newer = Path(self.tmp.name) / 'linked-new'
        self.api.extract(self.repo, '1105', newer, review_version=1)
        extracted = json.loads((newer / 'source.json').read_text())
        self.assertEqual(extracted['content_sha256'], inventory['content_sha256'])
        self.assertEqual(extracted['topics'], inventory['topics'])
        # Actual prose changes remain blocked even after linking.
        self.note.write_bytes(self.note.read_bytes().replace('유기물이 검출'.encode(), '세포가 검출'.encode()))
        with self.assertRaisesRegex(ValueError, '원본.*변경'):
            self.api.link_notes(self.run)

    def test_links_exact_fragments_and_held_pages(self):
        self.ready(held=True); self.images(); self.api.build(self.run); self.reviews()
        result = self.api.publish(self.run)
        note = self.note.read_text()
        self.assertIn('#s0-miller', note); self.assertIn('#s1-cheatsheet', note)
        self.assertNotIn('#s0-recap', note)
        self.assertEqual(note.count('data-bio-comic='), 2)
        self.assertEqual([x['status'] for x in result['note_links']['results']], ['added', 'skipped', 'added'])

    def test_missing_anchor_does_not_insert_in_wrong_place(self):
        book = self.ready(); book['pages'][0]['note_link']['anchor_id'] = 'absent'
        self.write('storyboard.json', book); self.images(); self.api.build(self.run); self.reviews()
        result = self.api.publish(self.run)
        self.assertEqual(result['note_links']['results'][0]['reason'], 'ANCHOR_MISSING')
        self.assertNotIn('#s0-miller', self.note.read_text())
        self.assertIn('#s1-cheatsheet', self.note.read_text())

    def test_managed_block_tampering_is_not_ignored(self):
        self.ready(); self.images(); self.api.build(self.run); self.reviews(); self.api.publish(self.run)
        self.note.write_text(self.note.read_text().replace('에서 비교해 보세요.', '다른 사실로 바뀌었어요.'))
        with self.assertRaises(ValueError): self.api.check(self.run, 'storyboard')

    def test_explicit_single_page_scope_and_v1_reuse(self):
        run = Path(self.tmp.name) / 'sample'
        self.api.extract(self.repo, '1105', run, page='s0-miller', review_version=1)
        src = json.loads((run / 'source.json').read_text())
        self.assertEqual([t['id'] for t in src['topics'] if t['include']], ['s0-miller'])
        self.assertEqual(src['selection'], ['s0-miller'])
        old = self.read('storyboard.json'); old['schema_version'] = 1
        self.write('storyboard.json', old)
        new = Path(self.tmp.name) / 'v2'
        self.api.extract(self.repo, '1105', new, reuse=self.run, review_version=1)
        self.assertEqual(json.loads((new / 'storyboard.json').read_text())['schema_version'], 2)

    def test_one_character_explanation_and_silent_detail_panel(self):
        book = self.ready()
        for page in book['pages']:
            page['narrative'] = {'mode': 'explanation', 'cast': ['guide']}
            for panel in page['panels']:
                panel['characters'] = ['guide']; panel['dialogue'] = panel['dialogue'][:1]
            page['panels'][2]['characters'] = []; page['panels'][2]['dialogue'] = []
        self.write('storyboard.json', book)
        self.assertEqual(self.api.check(self.run, 'storyboard')['ready'], 3)

    def test_crlf_note_bytes_and_user_links_are_preserved(self):
        raw = self.note.read_bytes().replace(b'\n', b'\r\n')
        raw = raw.replace(b'</h3>', b'</h3><a title="a target=original" rel="bookmark" target="_blank" href="manual.html">manual</a>', 1)
        self.note.write_bytes(raw)
        self.run = Path(self.tmp.name) / 'crlf'
        self.api.extract(self.repo, '1105', self.run, review_version=1)
        self.ready(); self.images(); self.api.build(self.run); self.reviews(); self.api.publish(self.run)
        from comic_links import strip_links
        self.assertEqual(strip_links(self.note.read_bytes().decode()).encode(), raw)
        self.assertFalse(self.api.link_notes(self.run)['changed'])

    def test_hidden_anchor_is_skipped(self):
        self.note.write_text(self.note.read_text().replace('<div class="sum" hidden>', '<div id="hidden-summary" class="sum" hidden>', 1))
        self.run = Path(self.tmp.name) / 'hidden'
        self.api.extract(self.repo, '1105', self.run, review_version=1)
        book = self.ready(); book['pages'][0]['note_link']['anchor_id'] = 'hidden-summary'
        self.write('storyboard.json', book); self.images(); self.api.build(self.run); self.reviews()
        result = self.api.publish(self.run)
        self.assertEqual(result['note_links']['results'][0].get('reason'), 'ANCHOR_INVALID')

    def test_link_write_failure_keeps_published_comic_and_retries(self):
        self.ready(); self.images(); self.api.build(self.run); self.reviews()
        import comic_links
        actual = comic_links.os.replace
        def fail_note(src, dest):
            if Path(dest).resolve() == self.note.resolve(): raise OSError('note write denied')
            return actual(src, dest)
        with patch.object(comic_links.os, 'replace', side_effect=fail_note):
            result = self.api.publish(self.run)
        self.assertTrue(Path(result['html']).is_file())
        self.assertEqual(result['note_links']['status'], 'failed')
        self.assertEqual(result['link_verification']['status'], 'failed')
        linked = self.api.link_notes(self.run)
        self.assertTrue(linked['changed'])
        self.assertEqual(linked['link_verification']['status'], 'pending')
        self.assertFalse(self.api.link_notes(self.run)['changed'])

    def test_archived_version_supports_link_only(self):
        self.ready(); self.images(); self.api.build(self.run); self.reviews()
        result = self.api.publish(self.run, link_notes=False)
        linked = self.api.link_notes(Path(result['version']))
        self.assertTrue(linked['changed'])
        self.assertFalse(self.api.link_notes(Path(result['version']))['changed'])

    def test_link_only_rejects_missing_or_changed_published_art(self):
        self.ready(); self.images(); self.api.build(self.run); self.reviews()
        result = self.api.publish(self.run, link_notes=False)
        art = Path(result['version']) / 'images' / 's0-miller' / '01.png'
        art.unlink()
        before = self.note.read_bytes()
        with self.assertRaises(ValueError): self.api.link_notes(self.run)
        self.assertEqual(self.note.read_bytes(), before)

    def test_analogy_supplement_cannot_be_omitted_or_lose_badge(self):
        book = self.ready(); page = book['pages'][0]
        supplementary = page['panels'][0]['evidence'][-1]
        page['analogy']['mapping'] = [{'familiar': '작동 조건', 'biology': '반응 조건', 'evidence': [supplementary]}]
        for panel in page['panels']: panel['evidence'] = panel['evidence'][:-1]
        page['coverage'][-1] = {'evidence': supplementary, 'panels': [], 'reason': '주변 설명 생략'}
        self.write('storyboard.json', book)
        with self.assertRaises(ValueError): self.api.check(self.run, 'storyboard')
        page['panels'][2]['evidence'].append(supplementary)
        page['coverage'][-1] = {'evidence': supplementary, 'panels': [3], 'reason': ''}
        self.write('storyboard.json', book); self.images()
        text = self.api.build(self.run).read_text()
        analogy = text.split('class="comic-analogy"', 1)[1].split('</p>', 1)[0]
        self.assertIn('badge supp', analogy)

    def _pass_published_link_check(self, result):
        from comic_browser import inputs_for
        from comic_browser_evidence import VIEWS, preserve_published_report, save_link_status
        from comic_contract import write
        from comic_source import digest
        version = Path(result['version'])
        inputs = inputs_for(self.run.resolve(), 'published')
        out = self.run / 'checks' / 'published-fixture'
        views = []
        for width, height, theme in VIEWS:
            shot = png(out / f'{width}-{theme}.png', size=(width, height))
            views.append({'width': width, 'height': height, 'theme': theme, 'screenshot': shot.name,
                          'screenshot_sha256': digest(shot.read_bytes()), 'failures': []})
        report_path = out / 'report.json'
        report = {'schema_version': 2, 'stage': 'published', 'status': 'passed',
                  'input_hashes': inputs.hashes(), 'local_resources': {}, 'views': views, 'failures': []}
        write(report_path, report)
        archived_report, report_sha = preserve_published_report(version, report_path, report)
        save_link_status(version, 'passed', stage='browser', report=archived_report,
                         report_sha256=report_sha, input_hashes=inputs.hashes(), local_resources={})

    def test_clean_run_archives_stats_and_removes_verified_tmp_run(self):
        from comic_browser_evidence import link_status
        self.run = self.repo / 'tmp' / 'bio-review-comic' / '1105-clean-ok'
        self.api.extract(self.repo, '1105', self.run, review_version=1)
        self.ready(); self.images(); self.api.build(self.run); self.reviews()
        result = self.api.publish(self.run)
        self._pass_published_link_check(result)
        (self.run / 'tasks' / 't1').mkdir(parents=True)
        (self.run / 'tasks' / 't1' / 'task.json').write_text(json.dumps({
            'id': 't1', 'page_id': 's0-miller', 'stage': 'content',
            'attempt_ns': 100, 'prepared_ns': 1_100_000_100,
        }), encoding='utf-8')
        dry = self.api.clean_run(self.run, dry_run=True)
        self.assertEqual(dry['status'], 'dry-run')
        self.assertGreater(dry['freed_bytes'], 0)
        self.assertTrue(self.run.is_dir())
        cleaned = self.api.clean_run(self.run)
        self.assertEqual(cleaned['status'], 'cleaned')
        self.assertFalse(self.run.exists())
        version = Path(result['version'])
        self.assertTrue(version.is_dir())
        stats_file = version / 'run-stats.json'
        self.assertTrue(stats_file.is_file())
        archived_stats = json.loads(stats_file.read_text(encoding='utf-8'))
        self.assertGreater(archived_stats['input_chars'], 0)
        self.assertEqual(archived_stats['stages']['content']['tasks'], 1)
        self.assertEqual(link_status(version)['status'], 'passed')

    def test_clean_run_enforces_path_symlink_publication_and_gate_guards(self):
        # 1. Outside REPO/tmp/bio-review-comic/ (self.run is under tmp.name/run)
        self.ready(); self.images(); self.api.build(self.run); self.reviews()
        outside_pub = self.api.publish(self.run)
        self._pass_published_link_check(outside_pub)
        with self.assertRaises(ValueError):
            self.api.clean_run(self.run)
        with self.assertRaises(ValueError):
            self.api.clean_run(Path(outside_pub['version']))

        # 2. Inside REPO/tmp/bio-review-comic/: unpublished rejected
        self.run = self.repo / 'tmp' / 'bio-review-comic' / '1105-guards'
        self.api.extract(self.repo, '1105', self.run, review_version=1)
        with self.assertRaises(ValueError):
            self.api.clean_run(self.run)

        # 3. Published with pending link verification: rejected without --force
        self.ready(); self.images(); self.api.build(self.run); self.reviews()
        result = self.api.publish(self.run)
        with self.assertRaises(ValueError):
            self.api.clean_run(self.run)
        self.assertTrue(self.run.is_dir())

        # 4. Symlink pointing to valid RUN is rejected even after verification
        self._pass_published_link_check(result)
        link = self.repo / 'tmp' / 'bio-review-comic' / '1105-symlink'
        link.symlink_to(self.run)
        with self.assertRaises(ValueError):
            self.api.clean_run(link)
        self.assertTrue(self.run.is_dir())
        link.unlink()

        # 5. Tampered published version is rejected even with --force
        art = Path(result['version']) / 'images' / 's0-miller' / '01.png'
        backup = art.read_bytes()
        art.unlink()
        with self.assertRaises(ValueError):
            self.api.clean_run(self.run, force=True)
        art.write_bytes(backup)

        # 6. CLI returns exit code 0 when clean succeeds
        self.assertEqual(self.api.main(['clean', '--run', str(self.run)]), 0)
        self.assertFalse(self.run.exists())

    def test_clean_run_keeps_held_partial_run_unless_forced(self):
        self.run = self.repo / 'tmp' / 'bio-review-comic' / '1105-partial'
        self.api.extract(self.repo, '1105', self.run, review_version=1)
        self.ready(held=True); self.images(); self.api.build(self.run); self.reviews()
        result = self.api.publish(self.run)
        self._pass_published_link_check(result)
        with self.assertRaises(ValueError):
            self.api.clean_run(self.run)
        self.assertTrue(self.run.is_dir())
        self.assertEqual(self.api.main(['clean', '--run', str(self.run)]), 1)
        cleaned = self.api.clean_run(self.run, force=True)
        self.assertEqual(cleaned['status'], 'cleaned')
        self.assertFalse(self.run.exists())


if __name__ == '__main__':
    unittest.main()
