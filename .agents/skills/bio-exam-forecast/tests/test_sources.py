import pytest
from exam_contract import parse_scope,ExamError
from exam_sources import inventory,assert_fresh,web_candidates,past_candidates,local
from exam_fixtures import POLICY

def test_inventory_reads_live_policy(repo):
 m=inventory(repo,parse_scope('1~6'));p=repo/POLICY/'webquiz-style.md';p.write_text('정책 B')
 assert inventory(repo,parse_scope('1~6'))!=m
 with pytest.raises(ExamError):assert_fresh(repo,m)
def test_missing_feedback_becomes_present(repo):
 m=inventory(repo,parse_scope('1~6'))
 row=next(s for s in m['sources'] if s['path']=='웹과제/6장/note-feedback.md')
 assert row['status']=='missing' and row['sha256'] is None
 p=repo/row['path'];p.parent.mkdir(parents=True);p.write_text('new')
 with pytest.raises(ExamError):assert_fresh(repo,m)
 (repo/POLICY/'webquiz-style.md').unlink()
 with pytest.raises(ExamError):inventory(repo,parse_scope('1~6'))
def test_nfc_nfd_and_path_escape(repo,tmp_path):
 import unicodedata
 p=repo/unicodedata.normalize('NFD','자료');p.mkdir();(p/'note.md').write_text('x')
 assert local(repo,'자료/note.md').is_file()
 (repo/'escape').symlink_to(tmp_path)
 with pytest.raises(ExamError):local(repo,'escape/out')
 with pytest.raises(ExamError):local(repo,'../out')
def test_invalid_bank_excluded(repo):
 p=repo/'웹과제/1장/questions.json';p.parent.mkdir(parents=True);p.write_text('{}')
 cs,excluded=web_candidates(repo,parse_scope('1'))
 assert cs==[] and excluded and 'reason' in excluded[0]
def test_past_collector_is_unreviewed(repo):
 assert past_candidates(repo,parse_scope('1~6'))==[]

def four_options(repo, chapter=1):
 import sys
 from exam_sources import ROOT
 sys.path.insert(0,str(ROOT/'tests'))
 try:
  from question_bank_fixture import make_bank
 finally:
  sys.path.pop(0)
 path,bank=make_bank(repo/f'웹과제/{chapter}장');q=bank['questions'][0]
 bank['assessment']['chapter'] = chapter
 q['original']['options'] += [dict(id='C',text='단백질'),dict(id='D',text='물')]
 q['analysis']['option_diagnostics'].update({letter:dict(is_answer=False,explanation='틀림',requirement_ids=['r1']) for letter in 'CD'})
 q['original']['content'].append(dict(type='statements',items=[dict(id='a',text='조건 목록')]))
 q['analysis']['requirements'][0]['evidence'][0]['path']=f'웹과제/{chapter}장/evidence.md'
 return path,bank

def save_bank(repo,path,bank):
 import json
 from exam_sources import bank_model
 q=bank["questions"][0]
 model=bank_model();q['review']=dict(status='verified',payload_sha256=model.canonical_digest(model.question_payload(bank,q,path.parent,repo_root=repo)),notes='TEST ONLY')
 path.write_text(json.dumps(bank,ensure_ascii=False))

def test_selected_is_not_answer_and_bank_assets(repo):
 save_bank(repo,*four_options(repo))
 cs,excluded=web_candidates(repo,parse_scope('1'))
 assert not excluded and len(cs)==1
 assert cs[0]['answer']==dict(kind='choice',option_id='A')
 assert cs[0]['official_answer'] is None and cs[0]['answer_status']=='reasoned'
 assert all(x['status']=='not_run' for x in cs[0]['review'].values())
 manifest=inventory(repo,parse_scope('1'));assert any(s['role']=='bank_raw' for s in manifest['sources'])
 assert any(s['role']=='bank_evidence' for s in manifest['sources'])
 from exam_sources import verified_originals
 from exam_contract import ExamConfig
 assert ExamConfig(past_only=True).allows(cs[0])
 assert list(verified_originals(repo,parse_scope('1'),manifest,cs))==cs
 cs[0]['problem_html']+='바뀐 조건'
 assert not list(verified_originals(repo,parse_scope('1'),manifest,cs))


def test_evidence_binding(repo, topics):
    from exam_fixtures import ev
    from exam_sources import assessment_refs
    from exam_trends import compile_profile
    path, bank = four_options(repo)
    save_bank(repo, path, bank)
    scope = parse_scope('1')
    manifest = inventory(repo, scope)
    key = 'web-test-ch01:q01'
    ref = assessment_refs(repo, scope)[key]
    assert ref['official_answer'] is None and ref['answer_status']=='reasoned'
    assert ref['option_diagnostics']['B']['is_answer'] is False
    row = ev('w','web',assessment_id='web-test-ch01',date='2026-09-17',
             date_kind='capture',locator=key)
    obs = dict(id='o-w', chapter=1, kind='web', locator=key, status='present',
               path='웹과제/1장/questions.json', sha256=ref['sha256'], finding='조건 판별')
    def compile(o, r):
        policy = dict(version=3, observations=[o], evidence=[r], patterns=[], conflicts=[])
        return compile_profile(repo, scope, manifest, policy, topics)
    assert compile(obs, row)['by_id']['w']['date_kind']=='capture'
    for change in [dict(path=POLICY+'webquiz-style.md'), dict(sha256='bad'), dict(chapter=2)]:
        with pytest.raises(ExamError):
            compile(dict(obs, **change), row)
    with pytest.raises(ExamError):
        compile(dict(obs, locator='missing'), dict(row, locator='missing'))
    q = bank['questions'][0]
    analysis = q['analysis']
    analysis['issues'] = [dict(kind='source-conflict',description='충돌',source_ids=['s1'])]
    save_bank(repo, path, bank)
    assert key not in assessment_refs(repo, scope)
    assert not web_candidates(repo, scope)[0]
    analysis.update(issues=[], answer_status='unresolved', answer_option_id=None, grading='unresolved')
    for diagnosis in analysis['option_diagnostics'].values():
        diagnosis['is_answer'] = None
    save_bank(repo, path, bank)
    assert key not in assessment_refs(repo, scope)
    assert not web_candidates(repo, scope)[0]


def test_assessment_refs_rejects_cross_chapter_id_collision(repo):
    from exam_sources import assessment_refs
    key = 'web-test-ch01:q01'
    for chapter in (1, 2):
        save_bank(repo, *four_options(repo, chapter))
        refs = assessment_refs(repo, parse_scope(str(chapter)))
        assert refs[key]['chapter'] == chapter
    with pytest.raises(ExamError) as error:
        assessment_refs(repo, parse_scope('1~2'))
    for detail in (key, '웹과제/1장/questions.json', '웹과제/2장/questions.json'):
        assert detail in str(error.value)


def test_new_pdf_after_prepare(repo):
    import unicodedata
    folder=repo/'23, 24 소스'
    manifest=inventory(repo,parse_scope('4'))
    folder.mkdir()
    (folder/'14강.pdf').write_text('TEST ONLY')
    assert_fresh(repo,manifest)
    (folder/unicodedata.normalize('NFD','4강 합본.pdf')).write_text('TEST ONLY')
    with pytest.raises(ExamError):
        assert_fresh(repo,manifest)
    assert manifest['past_pdf_chapters']==[4] and manifest['past_pdf_paths']==[]
    assert_fresh(repo,dict(sources=manifest['sources']))
    fresh=inventory(repo,parse_scope('4'))
    assert len(fresh['past_pdf_paths'])==1
    assert_fresh(repo,fresh)


def test_statement_label_formatting_avoids_duplicate_punctuation(repo):
    path, bank = four_options(repo, 1)
    q = bank['questions'][0]
    q['original']['content'] = [
        dict(type='text', text='다음 특징을 비교하라.'),
        dict(
            type='statements',
            items=[
                dict(id='(가):', text='선태식물 특징'),
                dict(id='ㄱ.', text='균류 특징'),
                dict(id='(나)', text='양치식물 특징'),
                dict(id='a', text='기본 기호'),
            ],
        ),
    ]
    save_bank(repo, path, bank)
    cs, excluded = web_candidates(repo, parse_scope('1'))
    assert not excluded and len(cs) == 1
    html_body = cs[0]['problem_html']
    assert '<li>(가): 선태식물 특징</li>' in html_body
    assert '<li>ㄱ. 균류 특징</li>' in html_body
    assert '<li>(나) 양치식물 특징</li>' in html_body
    assert '<li>a. 기본 기호</li>' in html_body
    assert ':.' not in html_body
    assert '..' not in html_body
    assert ').' not in html_body
