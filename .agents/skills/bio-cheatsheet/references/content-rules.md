# 구역 조각 내용 규칙

구역 작성자와 리뷰어가 같이 본다. `check.py`가 기계로 잡는 규칙은 ⚙로 표시했다.

**정리노트와의 차이**: `note-template.html`을 그대로 쓰지만, 커닝페이퍼는 **비유(`eli5`)·줄글 설명 금지**, 30초 안에 보기를 소거·판별하는 전용 시트다.

## 조각 하나의 모양

파일 하나 = 구역 하나. 아래 순서 그대로다.

```html
<!-- 자매염색분체 출처: 0922 정리노트 30초 요약, L120–L140, 장마감 §2 -->
<article class="topic" id="sec-03" data-label="자매염색분체">
  <h3>자매염색분체</h3>
  <div class="tags">
    <span class="tag">단서: 동원체·자매염색분체</span>
    <span class="tag">교수님 강조</span>
  </div>
  <div class="layer warn">
    <span class="layer-title">함정</span>
    <div class="table-wrap"><table class="pairs">
      <thead><tr><th>묻는 것</th><th>틀리기 쉬운 답</th><th>맞는 답</th></tr></thead>
      <tbody>
        <!-- 출처: 0922 정리노트 L122, 0922 복습문제 P4 보기 3 -->
        <tr><td>동원체로 붙은 두 가닥</td><td><del>상동염색체</del></td><td><b>자매염색분체</b></td></tr>
      </tbody>
    </table></div>
  </div>
  <div class="layer formal">
    <span class="layer-title">핵심 판별</span>
    …스캔용 부품 1~3개 (`table.compare`, `ol.chain`, `ol.steps`, `p.define`, `ul`, `figure.figure`)…
  </div>
  <div class="layer prof later">
    <span class="badge">교수님: 몰라도 됨</span>
    <p>세부 항목.</p>
  </div>
  <div class="sum" hidden>
    <p class="sum-lead">동원체로 붙은 두 가닥은 자매염색분체, 부모에게서 하나씩 받은 짝이 상동염색체.</p>
    <p class="panel-label">판별 단서</p>
    <dl class="terms">
      <dt>동원체 두 가닥</dt><dd>자매염색분체 (상동염색체 X)</dd>
      <dt>감수 1분열 분리</dt><dd>상동염색체 분리</dd>
    </dl>
    <p class="define"><strong>혼동 주의 →</strong> <a href="#sec-04">감수분열 단계</a></p>
  </div>
</article>
```

- ⚙ `id`는 `spec.json` 순번대로 `sec-01`, `sec-02`, …, `data-label`은 `spec.json`의 `label`과 글자 하나까지 같다. 목차·제목·바닥글은 `build.py`가 만든다. 조각에 넣지 않는다.
- ⚙ **원문자 인덱스 금지**: 라벨(`data-label`), `<h3>`, 본문, `.sum` 어디에도 원문자 번호(`①`~`⑳`)를 쓰지 않는다. 좌측 목차와 페이저(`1 / N`)가 이미 순서를 표시하므로 번호 없이 구역 이름만 쓰고, 교차 참조는 `<a href="#sec-NN">구역 이름</a>` 또는 구역 이름 텍스트로 적는다.
- ⚙ **본문 구역(`traps: true`)**: 반드시 **1) `.layer.warn` 먼저** → **2) `.layer.formal` 다음** → **3) `.layer.prof.later`**(선택, `.sum` 직전) 순서를 따른다.
- ⚙ **고정 구역(`traps: false`, `시험장 체크`·`용어 바꿔 부르기`)**: `.layer.formal`만 둔다(`.layer.warn`·`table.pairs` 금지).
- ⚙ **우측 라우터(`.sum`)**: 모든 구역 맨 끝(직계 자식)에 `<div class="sum" hidden>`을 둔다. 안에는 비어 있지 않은 `<p class="sum-lead">`(10초 판별 결론 한 줄) + `<p class="panel-label">판별 단서</p>` + `<dl class="terms">`(문제 속 트리거 단어 → 즉시 판정)를 두고, 헷갈리는 인접 구역이 있으면 `<p class="define"><strong>혼동 주의 →</strong> <a href="#sec-NN">…</a></p>`로 바로 점프할 수 있게 연결한다(1화면 1구역 페이저에서 `⌘F`가 숨긴 구역을 못 찾는 한계를 보완). ⚙ 링크 대상 `#sec-NN`은 반드시 문서에 존재하는 `id`여야 한다.
- ⚙ 각 `.layer.warn` / `.layer.formal`의 소제목은 `<h4>`가 아니라 `<span class="layer-title">…</span>`를 쓴다(`note-template.html`의 경고 색·타이포 규칙 적용).
- 부품은 템플릿(`assets/note-template.html`)에 정의된 클래스만 쓴다: `table.pairs`, `table.compare`, `ol.chain`, `ol.steps`, `p.define`, `ul`, `figure.figure`. 새 CSS 클래스를 만들지 않는다.

## 문구는 원천에서만

- 모든 사실은 원천 파일(정리노트·복습문제 MD, 장마감, 강의노트·교과서 텍스트, 웹과제 questions.json)에 있는 것만 쓴다. 기억으로 보태지 않는다. 원천에 없는 동의어·별칭·메커니즘 이름은 맞는 말이어도 뺀다.
- 구역 맨 앞 주석과 각 함정 `<tr>` 바로 앞 주석에 출처를 적는다(파일 약칭 + 줄 번호나 소제목). ⚙ 함정 `<tr>` 앞 `<!-- 출처: … -->` 주석은 필수.
- 장 범위를 지킨다. 다른 장의 수치·사실을 쓰면 문장 안에 "1장:"처럼 장을 밝힌다.
- 다음 장 개념도 원천이 될 수 있다. 웹과제는 응시일까지 배운 다음 장 개념을 보기나 정답으로 섞는다(3장 Q7 "연관"). 그래서 시트 응시일(모르면 만드는 날)까지 수업한 다음 장의 정리노트·복습문제는 원천으로 쓴다. 쓸 때는 문장 안에 "4장:"처럼 장을 밝히고, 아래 `기출 밖` 기준에 따라 `.tags`에 `<span class="tag">기출 밖</span>`을 단다. 수업하지 않은 장은 쓰지 않는다.
- `시험장 체크`(`sec-01`)에는 시간 제한·공식 답처럼 시험 운영에 직접 영향이 있는 미확인 사실만 적는다. `panic-patterns.md`에 기출 재사용 대조 기록이 없는 장에서는 `"기출 재사용은 미확인"` 같은 부재 문구를 쓰지 않는다.

## 명칭·단위·단계 단서

[공통 피드백](../../bio-review-pack/references/note-feedback.md)의 해당 장 판별 기준과 실제 근거를 대조한다. `용어 바꿔 부르기`에는 원천에서 확인한 한국어·영어·다른 번역명과 짧은 현상 단서를 함께 둔다. 예: 근거가 있는 정지/넌센스/nonsense는 조기 종결, 틀이동은 이후 삼염기 구분 변화로 구별한다. 명칭을 찾는 자료이므로 다른 이름에서도 확인할 수 있게 쓰되 원천에 없는 동의어는 제외한다. 개인 미확인 가설을 이 장의 출제 사실이나 확정 취약점으로 쓰지 않는다.

비교가 필요한 구역은 대상을 먼저 적는다. 전구체 한 개/성숙 mRNA 한 종류, DNA/히스톤 변형, 전사/전사 후 조절의 조건·결과 차이를 짧게 보존한다. 절대어만으로 참·거짓을 정하지 않는다. 모든 구역에 같은 표·장문의 설명을 붙이지 않는다. refresh에서는 기존 본문·`용어 바꿔 부르기`를 재작성하지 않는 경계를 유지한다.

## 함정 표 (`.layer.warn` / `table.pairs`)

- ⚙ 고정 구역(`traps: false`, `시험장 체크`·`용어 바꿔 부르기`)에는 `.layer.warn`과 `table.pairs`를 두지 않는다. 나머지 구역마다 `table.pairs` `tbody`에 `<tr>` 1~3행.
- 재료 우선순위: 정리노트의 `**착각:** … **바른 구분:** …` 줄 → 기출(복습문제 MD)의 틀린 보기와 그 해설 → 웹과제 questions.json의 `option_diagnostics`(raw 화면뿐이면 `webquiz_<N>장.md`의 보기). 기출 원문만 있고 해설이 없는 보기는, 정리노트가 참·거짓을 가려 줄 때만 함정으로 쓴다. 가려 주지 않으면 쓰지 않는다.
- 열 구성: `묻는 것` | `틀리기 쉬운 답`(`<del>`로 표시) | `맞는 답`(핵심 바뀐 단어는 `<b>`).
- 절대어("늘", "모든", "만")와 포함·제외(속한다/속하지 않는다)를 바꾼 행이 좋은 함정이다.

## 태그·배지

| 표기 | 쓰임 |
|---|---|
| `<span class="tag">교수님 강조</span>` | STT·정리노트에 교수님이 강조했다고 적힌 것만 (`.tags` 안) |
| `<span class="tag">단서: RuBP·루비스코</span>` | 이 말이 보이면 이 구역이라는 결정 단서 (`.tags` 안) |
| `<span class="tag">기출 밖</span>` | 해당 장 기출(`23, 24 소스/N강*합본.pdf`·`복습문제_*.md`)에는 없고 웹과제·강의에만 나온 내용(응시일까지 수업한 다음 장 선행 개념 포함) (`.tags` 안) |
| `<span class="badge">교수님: 몰라도 됨</span>` | `.layer.prof.later` 첫 요소로만 |

- ⚙ "몰라도 됨"(장마감 §4, 정리노트의 시험 범위 밖 표시) 항목은 `<div class="layer prof later">`에 두고 첫 요소를 `<span class="badge">교수님: 몰라도 됨</span>`으로 시작한다. `.layer.prof.later`는 반드시 `<div class="sum" hidden>` 직전에 두고, 그 사이에 다른 본문을 넣지 않는다.

## 표기

- ⚙ 화학식은 유니코드 첨자만: CO₂, H₂O, O₂, C₆H₁₂O₆, NAD⁺, NADP⁺, FADH₂, H⁺.
- ⚙ "정답"이라는 말과 `(1)`~`(5)` 보기 번호를 쓰지 않는다. 웹과제는 보기 순서가 바뀐다.
- 강조는 `<b>`·`<strong>`만. 색은 템플릿 토큰에 맡기고 인라인 색상을 쓰지 않는다.

## 그림 (SVG)

- 시험이 그림을 바꿔 낼 만한 구조(막·소기관·경로·그래프)만 `<figure class="figure"><svg viewBox="…">…</svg><figcaption>…</figcaption></figure>`로 그린다. 원천에 그림이 없으면 원천 서술대로 도식화한다.
- `note-template.html` 기준(`max-width: 560px`)에 맞춰 보기 좋은 `viewBox`를 잡는다(구형 A4 360px/35mm 제한 없음).
- ⚙ `fig-ink`·`fig-accent`·`fig-dot`·`fig-text`·`fig-muted` 등 템플릿 `fig-*` 클래스만 쓰고 색(`#...`)을 직접 적지 않는다(다크 모드에서 사라진다).
- ⚙ `id`(marker 등)는 문서 전체에서 유일하게: 구역 번호를 붙인다(`m7-arrow`).
- 라벨 글자가 선·도형과 겹치지 않게 좌표를 잡는다. 화살표가 글자를 지나가면 선을 둘로 끊는다.
- 모든 글자는 `<text>`로 넣는다(검색·확대 가능).
