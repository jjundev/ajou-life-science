# 구역 조각 내용 규칙

구역 작성자와 리뷰어가 같이 본다. `check.py`가 기계로 잡는 규칙은 ⚙로 표시했다.

**정리노트와의 차이**: `note-template.html`을 그대로 쓰지만, 커닝페이퍼는 **비유(`eli5`)·개념 백과·배경 설명·일화·일반 서술 불릿(`<ul>`)을 금지**한다. 시험 중 10~30초 안에 선지를 바로 고르고 거르는 **“단어 → 즉시 연상” + “발문 → 판별 기준 → 선지 선택”** 전용 초압축 시트다. 어투는 정리노트와 같은 **해요체**를 유지한다.

## 조각 하나의 모양 (본문 구역 `traps: true`)

파일 하나 = 구역 하나. 아래 순서 그대로다.

```html
<!-- 자매염색분체 출처: 0922 정리노트 30초 요약, L120–L140, 장마감 §2 -->
<article class="topic" id="sec-03" data-label="자매염색분체">
  <h3>자매염색분체</h3>
  <div class="tags">
    <span class="tag">단서: 동원체·자매염색분체·상동염색체</span>
    <span class="tag">교수님 강조</span>
  </div>
  <div class="layer warn">
    <span class="layer-title">단어 → 즉시 연상</span>
    <div class="table-wrap"><table class="pairs">
      <thead><tr><th>나오는 단어·표현</th><th>떠올릴 것 · 고를 선지</th><th>속지 말 것</th></tr></thead>
      <tbody>
        <!-- 출처: 0922 정리노트 L122, 0922 복습문제 P4 보기 3 -->
        <tr><td>동원체로 붙은 두 가닥</td><td><b>자매염색분체</b>를 떠올려요.</td><td><del>상동염색체</del></td></tr>
        <!-- 출처: 0922 정리노트 L134 -->
        <tr><td>부모에게서 하나씩 받은 짝</td><td><b>상동염색체</b>, 감수 1분열 분리를 떠올려요.</td><td><del>자매염색분체</del></td></tr>
      </tbody>
    </table></div>
  </div>
  <div class="layer formal">
    <span class="layer-title">발문별 선지 판별</span>
    <div class="table-wrap"><table class="compare">
      <thead><tr><th>발문·내용 단서</th><th>묻는 것</th><th>선지 판별 기준</th></tr></thead>
      <tbody>
        <tr><th>두 가닥 연결·복제 직후가 나오면</th><td>자매염색분체와 상동염색체 구분을 묻는 거예요.</td><td>동원체로 붙어 유전 정보가 같으면 <b>자매염색분체</b>, 크기·모양이 같은 부모 짝이면 <b>상동염색체</b>가 들어간 선지를 골라요.</td></tr>
        <tr><th>감수 1·2분열 분리 대상이 나오면</th><td>어느 분열에서 무엇이 갈라지는지 묻는 거예요.</td><td>1분열은 <b>상동염색체 분리</b>, 2분열은 <b>자매염색분체 분리</b>로 짝지어진 선지를 고르면 돼요.</td></tr>
      </tbody>
    </table></div>
  </div>
  <div class="layer prof later">
    <span class="badge">교수님: 몰라도 됨</span>
    <p>세부 부착 단백질 이름은 시험 범위 밖이라 걸러요.</p>
  </div>
  <div class="sum" hidden>
    <p class="sum-lead">동원체로 붙은 두 가닥은 자매염색분체, 부모에게서 하나씩 받은 짝은 상동염색체예요.</p>
    <p class="panel-label">판별 단서</p>
    <dl class="terms">
      <dt>동원체 두 가닥</dt><dd>자매염색분체 (상동염색체 X)</dd>
      <dt>감수 1분열 분리</dt><dd>상동염색체 분리</dd>
    </dl>
    <p class="define"><strong>혼동 주의 →</strong> <a href="#sec-04">감수분열 단계</a></p>
    <p class="define"><strong>정리노트 →</strong> <a href="../../../복습노트/0922/정리노트_0922_Cell_Division_and_Heredity.html#s1-chromosomes">0922 염색체와 염색분체</a></p>
  </div>
</article>
```

- ⚙ `id`는 `spec.json` 순번대로 `sec-01`, `sec-02`, …, `data-label`은 `spec.json`의 `label`과 글자 하나까지 같다. 목차·제목·바닥글·검색 바는 `build.py`가 만든다. 조각에 넣지 않는다.
- ⚙ **구역 수**: 장당 **8~12개**(고정 구역 포함). 얇은 인접 주제는 합쳐서 찾기 속도를 높인다.
- ⚙ **원문자 인덱스 금지**: 라벨(`data-label`), `<h3>`, 본문, `.sum` 어디에도 원문자 번호(`①`~`⑳`)를 쓰지 않는다. 교차 참조는 `<a href="#sec-NN">구역 이름</a>` 또는 구역 이름 텍스트로 적는다.
- ⚙ **본문 구역(`traps: true`)**: 반드시 **1) `.layer.warn` 먼저** → **2) `.layer.formal` 다음** → **3) `.layer.prof.later`**(선택, `.sum` 직전) 순서를 따른다.
- ⚙ **고정 구역(`traps: false`, `시험장 체크`·`용어 바꿔 부르기`)**: `.layer.formal`만 둔다(`.layer.warn`·`table.pairs` 금지).
  - `sec-01 시험장 체크`: 1줄 출제 요약(`p.define`) + 이 장에 자주 나오는 핵심 출제 유형 Top 4~6을 `table.compare` 또는 짧은 `ul.pts`로 적고 각 줄 끝에 `<a href="#sec-NN">구역 이름</a>`을 연결한다.
  - `sec-02 용어 바꿔 부르기`: 원천에서 실제 표기·번역 충돌이나 명칭 혼동이 확인된 쌍만 `table.compare` **최대 15행**으로 모은다(`시험 표기` | `같은 말·영어` | `떠올릴 1줄 단서`). 일반 개념 사전처럼 늘리지 않는다.
- ⚙ **우측 라우터(`.sum`)**: 모든 구역 맨 끝(직계 자식)에 `<div class="sum" hidden>`을 둔다. 안에는 비어 있지 않은 `<p class="sum-lead">`(해요체 1줄 결론) + `<p class="panel-label">판별 단서</p>` + `<dl class="terms">`(⚙ **`<dt>` 최대 4개**, 짧은 어구)를 두고, 헷갈리는 인접 구역이 있으면 `<p class="define"><strong>혼동 주의 →</strong> <a href="#sec-NN">…</a></p>`로 연결한다. 맨 마지막 줄에는 해당 구역의 근거 정리노트로 바로 이동하는 현재 탭 링크(`<p class="define"><strong>정리노트 →</strong> <a href="../../../복습노트/MMDD/정리노트_MMDD_….html#topic-id">MMDD 토픽 이름</a></p>`, `target` 속성 없음; `sec-01`·`sec-02` 고정 구역은 파일 루트 링크, 본문 구역은 대표 토픽 1~3개 앵커)를 둔다. ⚙ 내부 `#sec-NN` 링크와 상대 경로 정리노트 파일·`#id` 앵커는 모두 실제로 존재해야 한다.
- ⚙ 각 `.layer.warn` / `.layer.formal`의 소제목은 `<h4>`가 아니라 `<span class="layer-title">…</span>`를 쓴다.
- 부품은 템플릿(`assets/note-template.html`)에 정의된 클래스만 쓴다: `table.pairs`, `table.compare`, `ol.chain`, `p.define`, `ul.pts`(`sec-01` 전용), `figure.figure`. 새 CSS 클래스를 만들지 않는다.

## 분량 상한 (⚙ 기계 검사)

주석·`<script>`·`<style>`·`.sum`·SVG `<text>`를 제외한 구역 본문 순수 텍스트 글자 수를 잰다.

| 대상 | 상한 | 권장 / 비고 |
|---|---|---|
| 본문 구역 1개 (`traps: true`) | **≤850자** | 권장 450~650자 |
| `sec-01 시험장 체크` | **≤700자** | Top 4~6 패턴만 |
| `sec-02 용어 바꿔 부르기` | **≤1,200자** | 실제 표기 충돌·혼동 **≤15행** |
| 장 전체 본문 합계 | **≤10,500자** | 기존 대비 60~65% 감량 |
| 본문 구역 표 개수 | **≤2개** | `table.pairs` 1 + `table.compare` 1 |
| 본문 구역 `<ul>` | **0개 (금지)** | 규칙은 표 행으로만 작성 (`sec-01`의 `ul.pts`만 예외) |
| `.layer.warn` `table.pairs` 행 수 | **2~4행** | 각 `<tr>` 직전 `<!-- 출처: … -->` 필수 |
| `.layer.formal` `table.compare` 행 수 | **2~5행** | 보조 부품(`ol.chain`·`p.define`·`figure.figure`) 구역당 최대 1개 |
| `.sum` 안 `dl.terms` 항목(`dt`) | **≤4개** | 본문 내용 재복사 금지 |
| 그림(SVG) 장 전체 개수 | **≤4개** | 그림·그래프 출제 구역만 컴팩트 유지 |

## 문체 규칙 (정리노트 해요체)

- 문장형 칸(`.layer.warn`의 `떠올릴 것 · 고를 선지` 열, `.layer.formal`의 `묻는 것`·`선지 판별 기준` 열, `.sum-lead`, `figcaption`, `.layer.prof.later`, `sec-01`)은 정리노트와 같은 **해요체**로 쓴다.
  - 좋은 예: `~를 떠올려요.`, `~를 묻는 거예요.`, `~가 들어간 선지를 고르면 돼요.`, `~라고 바꾼 선지는 걸러요.`
  - 나쁜 예: `~함`, `~임`, `~이다.`, `~선택할 것`, `~판정한다.` (개조식 반말·한다체 금지)
- 빠른 스캔이 필요한 칸(`나오는 단어·표현`, `속지 말 것`, `sec-02` 1·2열, `.sum`의 `dl.terms`)은 짧은 명사구·어구로 적는다.
- **3중 중복 금지**: `.layer.warn`은 “단어→즉시 연상·소거”, `.layer.formal`은 “발문/상황→묻는 의도→선지 판별 기준”, `.sum`은 “1줄 결론 + 최상위 단서 4개”로 역할을 나눈다. 같은 문장을 세 곳에 복사하지 않는다.

## 문구는 원천에서만 · 과일반화 금지

- 모든 사실은 원천 파일(정리노트·복습문제 MD, 장마감, 강의노트·교과서 텍스트, 웹과제 `questions.json`·`note-feedback.md`)에 있는 것만 쓴다. 기억으로 보태지 않는다. 원천에 없는 동의어·별칭·메커니즘 이름은 맞는 말이어도 뺀다.
- **과일반화 금지**: "~가 들어간 선지를 골라요" 같은 판별 규칙은 원천 정의나 기출·웹과제의 반복 검증된 기준이 뒷받침할 때만 쓴다. 특정 문항 하나에만 우연히 나온 문구나 오타를 보편 정답 규칙처럼 쓰지 않는다.
- 구역 맨 앞 주석과 각 `.layer.warn` `<tr>` 바로 앞 주석에 출처를 적는다(파일 약칭 + 줄 번호나 소제목). ⚙ `table.pairs` `<tr>` 앞 `<!-- 출처: … -->` 주석은 필수.
- 장 범위를 지킨다. 다른 장의 수치·사실을 쓰면 문장 안에 "1장:"처럼 장을 밝힌다.
- 다음 장 개념도 원천이 될 수 있다. 시트 응시일(모르면 만드는 날)까지 수업한 다음 장의 정리노트·복습문제는 원천으로 쓰되 문장 안에 "4장:"처럼 장을 밝히고 `.tags`에 `<span class="tag">기출 밖</span>`을 단다.
- `시험장 체크`(`sec-01`)에는 시간 제한·공식 답처럼 시험 운영에 직접 영향이 있는 미확인 사실만 적는다. `panic-patterns.md`에 기출 재사용 대조 기록이 없는 장에서는 `"기출 재사용은 미확인"` 같은 부재 문구를 쓰지 않는다.

## 명칭·단위·단계 단서

[공통 피드백](../../bio-review-pack/references/note-feedback.md)의 해당 장 판별 기준과 실제 근거를 대조한다. `용어 바꿔 부르기`에는 원천에서 확인한 한국어·영어·다른 번역명과 짧은 현상 단서를 함께 둔다. 개인 미확인 가설을 이 장의 출제 사실이나 확정 취약점으로 쓰지 않는다. 비교 단위·작용 대상·단계 차이는 `table.compare`의 `선지 판별 기준` 열에 짧게 넣는다.

## 태그·배지

| 표기 | 쓰임 |
|---|---|
| `<span class="tag">교수님 강조</span>` | STT·정리노트에 교수님이 강조했다고 적힌 것만 (`.tags` 안) |
| `<span class="tag">단서: RuBP·루비스코</span>` | 이 말이 보이면 이 구역이라는 결정 단서 3~5개 (`.tags` 안) |
| `<span class="tag">기출 밖</span>` | 해당 장 기출(`23, 24 소스/N강*합본.pdf`·`복습문제_*.md`)에는 없고 웹과제·강의에만 나온 내용 (`.tags` 안) |
| `<span class="badge">교수님: 몰라도 됨</span>` | `.layer.prof.later` 첫 요소로만 |

- ⚙ "몰라도 됨"(장마감 §4, 정리노트의 시험 범위 밖 표시) 항목은 `<div class="layer prof later">`에 두고 첫 요소를 `<span class="badge">교수님: 몰라도 됨</span>`으로 시작한다. `.layer.prof.later`는 반드시 `<div class="sum" hidden>` 직전에 두고, 그 사이에 다른 본문을 넣지 않는다.

## 표기

- ⚙ 화학식은 유니코드 첨자만: CO₂, H₂O, O₂, C₆H₁₂O₆, NAD⁺, NADP⁺, FADH₂, H⁺, Na⁺, K⁺, Ca²⁺, Cl⁻.
- ⚙ "정답"이라는 말과 `(1)`~`(5)` 보기 번호를 쓰지 않는다("고를 선지", "고르면 돼요" 사용). 웹과제는 보기 순서가 바뀐다.
- 강조는 `<b>`·`<strong>`만. 색은 템플릿 토큰에 맡기고 인라인 색상을 쓰지 않는다.

## 그림 (SVG)

- 기출·웹과제에 그림·그래프 문항이 실재하거나 구조 라벨을 바꿔 낼 구역만 `<figure class="figure"><svg viewBox="…">…</svg><figcaption>…</figcaption></figure>`로 그린다(장당 최대 4개). 텍스트로만 출제되는 구역에는 장식용 SVG를 넣지 않는다.
- 높이를 줄인 컴팩트 `viewBox`를 쓰고, `<figcaption>`은 **해요체 라벨 판별 규칙 1줄**로 쓴다(예: `그림에서 A가 나오면 사구체 여과, B가 나오면 보먼주머니를 떠올려요.`).
- ⚙ `fig-ink`·`fig-accent`·`fig-dot`·`fig-text`·`fig-muted` 등 템플릿 `fig-*` 클래스만 쓰고 색(`#...`)을 직접 적지 않는다(다크 모드에서 사라진다).
- ⚙ `id`(marker 등)는 문서 전체에서 유일하게: 구역 번호를 붙인다(`m7-arrow`).
- 라벨 글자가 선·도형과 겹치지 않게 좌표를 잡는다. 화살표가 글자를 지나가면 선을 둘로 끊는다.
- 모든 글자는 `<text>`로 넣는다(검색·확대 가능).
