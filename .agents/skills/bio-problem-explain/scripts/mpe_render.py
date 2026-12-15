"""Assemble explanation notes with local resources and auditable preservation."""
import hashlib
import html
import json
import os
import re
import shutil
from collections import Counter
from pathlib import Path
from urllib.parse import unquote, urlsplit, quote
from bio_web_assets import SHARED_DIR, asset_url, verified_files
from mpe_contract import validate_fragment, payload_hash, markup_errors
from mpe_citations import clean_explanation_citations
from mpe_shared import Node, parse, inner, outer, compact, Ctx, convert, check_md, SIDE, PACK, rebase_md
from mpe_source import sha256, inside, existing_path
from mpe_types import ExplainError, Artifacts

ASSETS = Path(__file__).resolve().parents[1] / 'assets'

SIDES = {'review': SIDE, 'forecast': PACK}  # profile → hidden folder for side files (homework: none)

def side_of(pack):
    if pack.profile == 'exam':
        return PACK + '/' + pack.slug.rsplit('_', 1)[1]
    return SIDES.get(pack.profile)

def names(pack):
    if pack.profile in ('forecast', 'exam'):
        stem = f'문제해설_{pack.range}_{pack.slug}'
        fig, data = f'figures_{stem}', f'자료_{stem}'
    else:
        stem = f'과제{pack.range}_문제설명_{pack.slug}' if pack.profile == 'homework' else f'문제설명_{pack.range}_{pack.slug}'
        range_ = f'hw{pack.range}' if pack.profile == 'homework' else pack.range
        fig, data = f'figures_문제설명_{range_}_{pack.slug}', f'자료_문제설명_{range_}_{pack.slug}'
    side = side_of(pack)
    return (stem, f'{side}/{fig}', f'{side}/{data}') if side else (stem, fig, data)

def short_answer_html(problem):
    model = problem.short_answer
    return ('<div class="short-answer-reference" data-short-answer="' + problem.id + '"><h4>단답형 정답과 허용답</h4><p>'
            + html.escape(model.canonical) + ' · 허용답: ' + html.escape(', '.join(model.accepted))
            + ' · 대소문자 구별: ' + ('예' if model.case_sensitive else '아니요') + '</p></div>')

def dump(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')

def artifact_hashes(artifacts):
    root = artifacts.html.parent
    return {p.relative_to(root).as_posix(): sha256(p) for p in artifacts.files}

def convert_markdown(html_path, md_path, ctx):
    """Reuse the converter while supplying its missing raster-image support."""
    document = parse(html_path.read_text(encoding='utf-8'))
    main = next(document.find_all(lambda n: n.tag == 'main'))
    for node in list(main.find_all(lambda n: n.tag == 'figure')):
        if list(node.find_all(lambda n: n.tag == 'img')) and not list(node.find_all(lambda n: n.tag == 'svg')):
            node.tag = 'div'  # html2md's figure branch handles SVG only.
    for node in list(main.find_all(lambda n: n.tag == 'img')):
        alt = node.attrs.get('alt', '그림').replace('[', '(').replace(']', ')')
        src = quote(node.attrs['src'], safe='/')
        node.tag, node.attrs, node.children = 'p', {}, [f'![{alt}]({src})']
    footer = next(document.find_all(lambda n: n.tag == 'footer'), None)
    temporary = html_path.with_name('.' + html_path.stem + '-md-input.html')
    temporary.write_text('<html><body>' + outer(main) + (outer(footer) if footer else '') + '</body></html>', encoding='utf-8')
    try:
        convert(str(temporary), str(md_path), ctx, ['문제의 첫 줄부터 검산까지 설명해요.'])
    finally:
        temporary.unlink(missing_ok=True)

SVG_STROKE_TAGS = ('rect', 'circle', 'ellipse', 'line', 'polyline', 'polygon', 'path', 'g', 'text')

def _inside_svg(node):
    parent = node.parent
    while parent is not None:
        if getattr(parent, 'tag', None) == 'svg':
            return True
        parent = getattr(parent, 'parent', None)
    return False

def resources(markup, problem, pack, repo, stage, fig_name, destination, scope):
    root = parse(markup)
    nodes = list(root.find_all(lambda n: True))
    errors = markup_errors(root, allow_summary=True)
    # Existing textbook figures carry static presentation; authored styles stay forbidden.
    if scope in ('source', 'original'):
        for node in nodes:
            value = node.attrs.get('style', '')
            allowed = (node.tag == 'figure' and value == 'margin:16px 0') or (
                node.tag == 'div' and 'figure-scroll' in node.classes and
                value == 'max-width:100%;overflow-x:auto;background:white') or (
                node.tag == 'svg' and re.fullmatch(
                    r'background:white;width:[1-9][0-9]{0,3}px;max-width:none;height:auto', value)) or (
                node.tag in SVG_STROKE_TAGS and
                re.fullmatch(r'stroke-width:[0-9]+(\.[0-9]+)?(px)?;?', value) and
                _inside_svg(node))
            if allowed:
                errors.remove('허용하지 않는 속성: style')
    if errors:
        raise ExplainError(f'{problem.id}: 원문/설명 마크업 오류: ' + ' / '.join(errors))
    # Scope SVG identifiers per occurrence (original English and reading may repeat media).
    for index, svg in enumerate(root.find_all(lambda n: n.tag == 'svg')):
        all_svg = [svg, *svg.find_all(lambda n: True)]
        ids = [n.attrs['id'] for n in all_svg if 'id' in n.attrs]
        if len(ids) != len(set(ids)):
            raise ExplainError(f'{problem.id}: 중복 SVG ID')
        suffix = '' if index == 0 else f'-svg{index+1}'
        mapping = {id_: f'{problem.id}-{scope}{suffix}-{id_}' for id_ in ids}
        for node in all_svg:
            for key, value in list(node.attrs.items()):
                if key == 'id':
                    node.attrs[key] = mapping[value]
                elif key in ('href', 'xlink:href') and value.startswith('#') and value[1:] in mapping:
                    node.attrs[key] = '#' + mapping[value[1:]]
                else:
                    node.attrs[key] = re.sub(r'url\(#([^)]*)\)', lambda m: f'url(#{mapping.get(m[1],m[1])})', value)
    for node in nodes:
        if node.tag == 'img':
            url = urlsplit(node.attrs.get('src', ''))
            if url.scheme or url.netloc or not url.path:
                raise ExplainError(f'{problem.id}: 저장소 내부 그림만 허용')
            source = inside(existing_path(pack.path.parent / unquote(url.path)), repo)
            if not source.is_file():
                raise ExplainError(f'{problem.id}: 그림 없음: {source}')
            target = stage / fig_name / (sha256(source)[:16] + '-' + source.name)
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source, target)
            node.attrs['src'] = target.relative_to(stage).as_posix()
            node.attrs.pop('srcset', None)
        if node.tag == 'a':
            href = node.attrs.get('href', '')
            url = urlsplit(href)
            if url.scheme or url.netloc:
                raise ExplainError(f'{problem.id}: 개념 링크는 실제 저장소 자료만 허용')
            if not url.path:
                continue
            target = inside(existing_path(pack.path.parent / unquote(url.path)), repo)
            if not target.is_file():
                raise ExplainError(f'{problem.id}: 링크 파일 없음')
            if url.fragment:
                anchors = {n.attrs.get('id') for n in parse(target.read_text(encoding='utf-8')).find_all(lambda n: True)}
                if unquote(url.fragment) not in anchors:
                    raise ExplainError(f'{problem.id}: 링크 앵커 없음: {href}')
            # These links must remain usable after publication; stage checks resolve against destination.
            node.attrs['href'] = quote(Path(os.path.relpath(target, destination)).as_posix(), safe='/') + (f'#{url.fragment}' if url.fragment else '')
    return inner(root)

def build_explanation(pack, fragments, stage: Path, repo: Path) -> Artifacts:
    stage = Path(stage).resolve()
    if stage.exists() and any(stage.iterdir()):
        raise ExplainError('stage는 비어 있어야 해요: ' + str(stage))
    if set(fragments) != {p.id for p in pack.problems}:
        raise ExplainError('문항별 설명 조각 집합 불일치')
    errors = [e for p in pack.problems for e in validate_fragment(p, fragments[p.id])]
    if errors:
        raise ExplainError(' / '.join(errors))
    try:
        shared_assets = verified_files(repo)
    except ValueError as exc:
        raise ExplainError(str(exc)) from exc
    stage.mkdir(parents=True, exist_ok=True)
    stem, fig_name, data_name = names(pack)
    side = side_of(pack)
    html_path = stage / f'{stem}.html'
    md_path = (stage / side if side else stage) / f'{stem}.md'
    data_dir = stage / data_name
    data_dir.mkdir(parents=True)
    (stage / fig_name).mkdir(parents=True)
    shutil.copy2(ASSETS / 'template-provenance.json', data_dir / 'template-provenance.json')
    articles = []
    toc = []
    choices = {}
    for p in pack.problems:
        reading = (f'<div class="layer formal" data-source-problem="{p.id}">'
                   + '<div data-source-field="conditions">' + p.conditions_html + '</div>'
                   + ('<h4>구할 것</h4><div data-source-field="ask">' + p.ask_html + '</div>' if p.ask_html else '')
                   + ''.join(p.figures_html) + '</div>')
        # Validate each block separately: details wraps the original only after its content passed.
        reading = resources(reading, p, pack, repo, stage, fig_name, pack.path.parent, 'source')
        if p.original_html:
            label = '원문·출처 정보 보기' if pack.profile in ('forecast', 'exam') else '기출 원문 보기'
            original = resources(p.original_html, p, pack, repo, stage, fig_name, pack.path.parent, 'original')
            reading += ('<details class="original" data-original-problem="' + p.id + '"><summary>' + label + '</summary>'
                        + original + '</details>')
        reading = f'<div class="problem-pane" data-problem-for="{p.id}">' + reading + '</div>'
        if p.choice:
            choices[p.id] = {'answer': p.choice.answer, 'mode': p.choice.mode, 'options': list(p.choice.option_ids)}
            if pack.profile == 'exam':
                choices[p.id]['showOptionIds'] = True
        explanation = resources(clean_explanation_citations(fragments[p.id]), p, pack, repo, stage, fig_name, pack.path.parent, 'explain')
        if p.short_answer:
            explanation += short_answer_html(p)
        original_link = quote(pack.path.name, safe='') + '#' + p.id
        problem_links = f'<a href="{original_link}">원 문제 보기</a>'
        version = pack.slug.rsplit('_v', 1)[-1]
        presentation_record = pack.path.parent / '.pack' / ('v' + version) / 'presentations.json'
        if pack.profile in ('forecast', 'exam') and presentation_record.is_file():
            record = json.loads(presentation_record.read_text(encoding='utf-8'))
            problem_links = ' · '.join(f'<a href="{quote(record["files"][mode]["name"], safe="")}#{p.id}">{label} 문제 보기</a>'
                                       for mode,label in (('practice','연습형'),('exam','시험형')))
        articles.append(f'<article class="topic" id="{p.id}"><h3>{html.escape(p.title)}</h3>'
                        + f'<p class="panel-meta">{html.escape(p.source)} · {problem_links}</p>'
                        + reading + explanation + '</article>')
        toc.append(f'<li><a href="#{p.id}">{html.escape(p.title)}</a></li>')
        (data_dir / 'fragments').mkdir(exist_ok=True)
        (data_dir / 'fragments' / f'{p.id}.html').write_text(fragments[p.id], encoding='utf-8')
    title = f'생명과학 {"과제" if pack.profile == "homework" else "복습"} {pack.range} 문제설명'
    if pack.profile == 'forecast':
        title = f'생명과학 {pack.range} 웹과제 예상 {pack.slug.split("_")[-1]} 문제해설'
    if pack.profile == 'exam':
        title = f'생명과학 {pack.range} 시험 예상 문제해설'
    values = {'PAGE_TITLE': html.escape(title), 'BRAND': '문제풀이 입문 설명', 'DESCRIPTION': '첫 줄부터 완성 답과 검산까지 설명해요.',
              'TOC': '<ul class="toc-list">' + ''.join(toc) + '</ul>', 'TITLE': html.escape(title),
              'SUBTITLE': '왼쪽 목차로 문항을 고르고, 오른쪽 문제를 보며 해설을 따라가요.',
              'SECTIONS': '<section id="problems"><h2>문항별 설명</h2>' + ''.join(articles) + '</section>',
              'FOOTER': '원 문제·정리노트·PDF는 보존해요.',
              'SCRIPTS': ('<script type="application/json" id="explain-choice-model">'
                          + json.dumps(choices, ensure_ascii=False).replace('</', '<\\/') + '</script>'),
              'RANGE': f'bio-problem-explain-{pack.profile}-{pack.range}-{pack.slug}', 'VENDOR': asset_url(repo, pack.path.parent)}
    text = (ASSETS / 'note-template.html').read_text(encoding='utf-8')
    for key, value in values.items():
        text = text.replace('{{' + key + '}}', value)
    if re.search(r'\{\{[A-Z_]+\}\}', text):
        raise ExplainError('미치환 템플릿 슬롯')
    html_path.write_text(text, encoding='utf-8')
    md_ref = f'{side}/{md_path.name}' if side else md_path.name
    ctx = Ctx([(html_path.name, md_ref)], str(stage / fig_name), fig_name, prefix='explain')
    convert_markdown(html_path, md_path, ctx)
    if side:  # MD was written relative to the HTML folder; it lives in the side folder, so rebase once
        md_path.write_text(rebase_md(md_path.read_text(encoding='utf-8'), side), encoding='utf-8')
    manifest_path = data_dir / 'manifest.json'
    files = tuple(sorted(p for p in stage.rglob('*') if p.is_file()))
    dump(manifest_path, {'version': 1, 'profile': pack.profile, 'range': pack.range, 'slug': pack.slug,
                         'source': str(pack.path), 'source_sha256': pack.sha256,
                         'context_hashes': [list(pair) for pair in pack.context_hashes],
                         'input_hash': payload_hash(pack, fragments), 'reading_key': values['RANGE'],
                         'destination': str(pack.path.parent), 'repo': str(repo.resolve()),
                         'problems': [{'id': p.id, 'subparts': list(p.subparts)} for p in pack.problems],
                         'shared_assets': {'directory': SHARED_DIR.as_posix(), 'files': shared_assets},
                         'files': {p.relative_to(stage).as_posix(): sha256(p) for p in files}})
    return Artifacts(html_path, md_path, manifest_path, tuple(sorted((*files, manifest_path))))

def check_artifacts(pack, artifacts):
    errors = []
    try:
        if pack.profile == 'exam':
            from mpe_exam import assert_exam_fresh
            assert_exam_fresh(pack)
        root = artifacts.html.parent.resolve()
        manifest = json.loads(artifacts.manifest.read_text(encoding='utf-8'))
        if manifest['source_sha256'] != pack.sha256 or manifest['source'] != str(pack.path):
            errors.append('manifest 입력 불일치')
        if manifest.get('context_hashes', []) != [list(pair) for pair in pack.context_hashes]:
            errors.append('manifest 문맥 불일치')
        for name, digest in pack.context_hashes:
            path = inside(Path(name), Path(manifest['repo']))
            if not path.is_file() or sha256(path) != digest:
                errors.append('문맥 자료 변경/누락: ' + name)
        if manifest['problems'] != [{'id': p.id, 'subparts': list(p.subparts)} for p in pack.problems]:
            errors.append('manifest 문항 집합 불일치')
        owned = set(manifest['files']) | {artifacts.manifest.relative_to(root).as_posix()}
        if owned != {p.relative_to(root).as_posix() for p in artifacts.files}:
            errors.append('산출 파일 집합 불일치')
        for name, digest in manifest['files'].items():
            file = root / name
            if not file.resolve().is_relative_to(root) or not file.is_file() or sha256(file) != digest:
                errors.append('생성 파일 변경/누락: ' + name)
        repo = Path(manifest['repo'])
        destination = pack.path.parent
        shared_assets = manifest.get('shared_assets')
        if shared_assets is not None:
            shared_dir = Path(shared_assets['directory'])
            if shared_assets['files'] != verified_files(repo, shared_dir):
                errors.append('공용 자원 검토 해시 변경')
            shared_root = (repo / shared_dir).resolve()
        document = parse(artifacts.html.read_text(encoding='utf-8'))
        main = next(document.find_all(lambda n: n.tag == 'main'))
        # Side-folder MD (review .assets, forecast .pack) drops that prefix from image paths.
        side = side_of(pack)
        prefix = side + '/' if side else ''
        wanted_images = Counter(unquote(n.attrs.get('src', '')).removeprefix(prefix) for n in main.find_all(lambda n: n.tag == 'img'))
        markdown = artifacts.md.read_text(encoding='utf-8')
        md_images = Counter(unquote(path) for path in re.findall(r'!\[[^\]]*\]\(([^)]+)\)', markdown))
        for image, count in wanted_images.items():
            if md_images[image] < count:
                errors.append('래스터 그림 누락: ' + image)
        ids = [n.attrs['id'] for n in document.find_all(lambda n: 'id' in n.attrs)]
        if len(ids) != len(set(ids)):
            errors.append('중복 문서 ID')
        topics = list(document.find_all(lambda n: n.tag == 'article' and 'topic' in n.classes))
        if [n.attrs.get('id') for n in topics] != [p.id for p in pack.problems]:
            errors.append('문항 순서/ID 불일치')
        for p in pack.problems:
            reading = list(document.find_all(lambda n: n.attrs.get('data-source-problem') == p.id))
            if len(reading) != 1:
                errors.append(f'{p.id}: 원문 보존 실패')
            else:
                for field, expected in [('conditions', p.conditions_html), ('ask', p.ask_html)]:
                    nodes = list(reading[0].find_all(lambda n: n.attrs.get('data-source-field') == field))
                    if (expected and (len(nodes) != 1 or compact(inner(nodes[0])) != compact(expected))) or (not expected and nodes):
                        errors.append(f'{p.id}: {field} 원문 보존 실패')
            if p.short_answer:
                short_nodes = list(document.find_all(lambda n: n.attrs.get('data-short-answer') == p.id))
                if len(short_nodes) != 1 or compact(inner(short_nodes[0])) != compact(inner(next(parse(short_answer_html(p)).find_all(lambda n: n.tag == 'div')))):
                    errors.append(f'{p.id}: 단답형 허용답 보존 실패')
            if p.original_html:
                original = list(document.find_all(lambda n: n.attrs.get('data-original-problem') == p.id))
                if len(original) != 1 or compact(p.original_html) not in re.sub(r'\s+', '', original[0].text()):
                    errors.append(f'{p.id}: 기출 원문 보존 실패')
        for node in document.find_all(lambda n: n.tag in ('img', 'link', 'script', 'a')):
            href = node.attrs.get('src') or node.attrs.get('href')
            if not href:
                continue
            url = urlsplit(href)
            if url.scheme or url.netloc:
                errors.append('외부 자원/링크: ' + href)
                continue
            if not url.path:
                if url.fragment and unquote(url.fragment) not in ids:
                    errors.append('링크 앵커 없음: ' + href)
                continue
            path = root / unquote(url.path)
            if node.tag == 'a':
                path = destination / unquote(url.path)
            elif shared_assets is not None and node.tag in ('link', 'script'):
                path = (destination / unquote(url.path)).resolve()
                if not path.is_relative_to(shared_root):
                    errors.append('공용 자원 경로 불일치: ' + href)
                    continue
                if (shared_dir / path.relative_to(shared_root)).as_posix() not in shared_assets['files']:
                    errors.append('기록에 없는 공용 자원: ' + href)
                    continue
            if not path.is_file():
                errors.append('자원 없음: ' + href)
            elif node.tag == 'a' and url.fragment:
                target_ids = {n.attrs.get('id') for n in parse(path.read_text(encoding='utf-8')).find_all(lambda n: True)}
                if unquote(url.fragment) not in target_ids:
                    errors.append('링크 앵커 없음: ' + href)
        # The Markdown checker resolves links from the staged MD. Course links (original problem,
        # presentations, review notes) only exist beside the published MD, so a link the stage
        # cannot reach must resolve from the MD's published folder (destination/side) instead.
        published_md_dir = destination / side if side else destination
        for error in check_md(str(artifacts.html), str(artifacts.md)):
            if error.startswith('링크 파일 없음: '):
                target = error.removeprefix('링크 파일 없음: ').partition('#')[0]
                # normpath: the side folder may not exist before the first publication.
                if Path(os.path.normpath(published_md_dir / unquote(target))).is_file():
                    continue
            errors.append(error)
    except (OSError, ValueError, KeyError, TypeError) as exc:
        errors.append('산출 검사 실패: ' + str(exc))
    return errors
