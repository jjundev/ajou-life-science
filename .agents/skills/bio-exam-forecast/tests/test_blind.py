import pytest
from exam_fixtures import make_pack
from exam_blind import write_blind
from exam_dom import parse
from exam_contract import ExamError


def assert_blind(path, mcq, short):
    text = path.read_text()
    root = parse(text)
    cards = list(root.find_all(lambda n: n.tag == 'article'))
    assert [card.attrs['id'] for card in cards] == [f'p{i}' for i in range(1, mcq + short + 1)]
    assert len(list(root.find_all(lambda n: n.tag == 'input' and n.attrs.get('type') == 'text'))) == short
    for forbidden in ('plan_id', 'plan_audit', 'style_basis', 'exam-model', 'TEST_ONLY_PLAN_SECRET',
                      'solution', 'provenance', 'Aa', '합성 답', 'source_refs', 'evidence_ids', '<script'):
        assert forbidden not in text
    for img in root.find_all(lambda n: n.tag == 'img'):
        assert (path.parent / img.attrs['src']).is_file()


def test_blind_retains_visuals_and_short(repo, tmp_path):
    p = make_pack(repo)
    out = write_blind(p, tmp_path / 'blind/index.html')
    assert_blind(out, 55, 20)
    p.write_text('<main></main>')
    with pytest.raises(ExamError):
        write_blind(p, tmp_path / 'empty.html')
