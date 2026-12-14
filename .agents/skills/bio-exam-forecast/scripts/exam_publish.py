"""Keep revisions private until the complete exam passes both review gates."""
import re
import shutil
import sys
from pathlib import Path
from types import SimpleNamespace

from exam_build import dump, load, next_version
from exam_check import completion_status
from exam_contract import ExamError
from exam_presentations import explanation_name, names
from exam_sources import local, sha


def draft_root(repo, workflow):
    token = workflow['draft_id']
    if not re.fullmatch('[0-9a-f]{32}', token):
        raise ExamError('초안 식별자 오류')
    root = repo / ('.exam-draft-' + token)
    if root.is_symlink():
        raise ExamError('초안 경로 오류')
    return root


def start_revision(repo, scope, workflow, run):
    root = draft_root(repo, workflow)
    folder = root / scope.label
    if 'edition' not in workflow:
        workflow['edition'] = next_version(repo, scope)
        root.mkdir()
        (root / 'owner').write_text(str(run))
        dump(run / 'run.json', workflow)
    if type(workflow['edition']) is not int or workflow['edition'] < 1:
        raise ExamError('초안 버전 오류')
    if (root / 'owner').read_text() != str(run) or folder.is_symlink():
        raise ExamError('다른 RUN의 초안')
    # Remove stale reviews and explanations together before re-authoring.
    if folder.exists():
        shutil.rmtree(folder)
    src = folder / '.pack' / f"v{workflow['edition']}"
    src.mkdir(parents=True)
    return src


def relocate_review(src, old, new, explanation):
    """Only absolute paths change. Retain all reviewed file digests."""
    sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'bio-problem-explain/scripts'))
    try:
        from mpe_contract import payload_hash
    finally:
        sys.path.pop(0)

    def relocate(value):
        path = Path(value)
        return str(new / path.relative_to(old)) if path.is_relative_to(old) else value

    data = src / ('자료_' + explanation.stem)
    manifest = data / 'manifest.json'
    validation = data / 'validation.json'
    m, v = load(manifest), load(validation)
    m['source'] = relocate(m['source'])
    m['destination'] = str(new)
    contexts = sorted((relocate(path), digest) for path, digest in m['context_hashes'])
    m['context_hashes'] = contexts
    fragments = {p['id']: (data/'fragments'/(p['id']+'.html')).read_text() for p in m['problems']}
    binding = SimpleNamespace(sha256=m['source_sha256'], context_hashes=contexts)
    m['input_hash'] = v['input_hash'] = payload_hash(binding, fragments)
    for ref in v['references']:
        ref['path'] = relocate(ref['path'])
    dump(manifest, m)
    v['artifact_hashes'][manifest.relative_to(new).as_posix()] = sha(manifest)
    dump(validation, v)


def publish(run, workflow, repo, scope, explanation):
    root = draft_root(repo, workflow)
    old = root / scope.label
    src = old / '.pack' / f"v{workflow['edition']}"
    pack = load(src / 'pack.json')
    question = old / names(pack)['exam']
    if (root/'owner').read_text() != str(run) or question != Path(workflow['question_html']):
        raise ExamError('초안 소유권 또는 문제 경로 불일치')
    if explanation != old / explanation_name(pack):
        raise ExamError('초안 해설 경로 불일치')
    result = completion_status(question, explanation, workflow)
    if result['status'] != 'complete':
        raise ExamError(str(result))
    new = local(repo, '시험예상/' + scope.label)
    dest = new / '.pack' / src.name
    if dest.parent.is_symlink() or next_version(repo, scope) != workflow['edition']:
        raise ExamError('발행 번호 충돌. 기존 세트를 보존합니다.')
    dest.mkdir(parents=True, exist_ok=False)
    created = []
    try:
        shutil.copytree(src, dest, dirs_exist_ok=True)
        relocate_review(dest, old, new, explanation)
        for name in [*names(pack).values(), explanation.name]:
            target = new / name
            with target.open('xb') as stream:
                created.append(target)
                stream.write((old / name).read_bytes())
        result = completion_status(new / question.name, new / explanation.name, workflow)
        if result['status'] != 'complete':
            raise ExamError(str(result))
        final = dict(workflow, state='published', src=str(dest), question_html=str(new/question.name),
                     explanation_html=str(new/explanation.name))
        dump(run/'published.tmp', final)
        (run/'published.tmp').replace(run/'run.json')
    except BaseException:
        for path in created:
            path.unlink(missing_ok=True)
        shutil.rmtree(dest)
        raise
    try:
        shutil.rmtree(root)
    except OSError as exc:
        print(f'발행 성공, 임시 폴더 정리 실패: {exc}', file=sys.stderr)
    return final['question_html']
