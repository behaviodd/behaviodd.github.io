# 작업기 포스트 양식

바이브 코딩 시리즈(작업기) 글은 아래 양식으로 통일한다.
기준 구현: `_work/digging.md`

## 원칙

스펙 나열이 아니라 **판단의 기록**을 쓴다. "무엇을 만들었다"보다 "왜 그렇게 정했다"에 지면을 쓰고,
기능 목록·스택·데이터 모델처럼 검증 가능한 사실은 접힘 영역으로 내린다.

## 골격

```markdown
---
title: {서비스명} 작업기          # '구축기' 아님. 본문에 H1을 다시 쓰지 않는다
date: YYYY-MM-DD                  # 기존 발행일 유지
layout: post
permalink: /blog/{slug}/           # 기존 글은 주소 유지
card_title: {서비스명}             # 목록에 표시할 제목
cover: /assets/ai-covers/{slug}.png
cover_alt: {표지 이미지 설명}
order: 11                         # 작은 숫자부터 목록에 표시
---

> 바이브 코딩 시리즈 · 7편 중 N편

{2~3줄 리드. 무엇인지 한 문장 + URL 공개 여부}

<!-- 이미지 자리 ①: 히어로 -->

---

## 왜 만들었나
## 무엇을 만들었나
## 판단이 필요했던 순간들
## AI가 한 것 / 내가 한 것
## 회고

---

<details markdown="1">
<summary><b>기술 상세</b> — 스택 · 아키텍처 · 데이터 모델 · 프로젝트 구조</summary>
...
</details>
```

## 섹션별 규칙

| 섹션 | 분량 | 내용 |
| --- | --- | --- |
| 왜 만들었나 | 2~3문단 | 원래 어떻게 하고 있었는지 → 그 방식의 **구조적 결함** 한 가지 |
| 무엇을 만들었나 | 4개 이내 | `**굵은 리드문.**` + 1~2문장. 기능 목록이 아니라 사용자가 얻는 것 |
| 판단이 필요했던 순간들 | 3~5개 | `### N. {결정}` + **2문단**. 1문단=상황/딜레마, 2문단=선택과 근거 |
| AI가 한 것 / 내가 한 것 | 4문단 | 잘 위임된 것 / 넘길 수 없었던 것 / 그래서 무엇이 바뀌었나 |
| 회고 | 각 3~4개 | `### 잘된 점` `### 개선할 점`. 한 항목 1~2문장 |

## 세부 규약

- **제목**: front matter `title`만 사용. 본문 H1 금지 (`post.html`이 이미 출력 → 중복)
- **시리즈 표기**: `> 바이브 코딩 시리즈 · 7편 중 N편`
  1. K-POP Digging Club / 2. Luckydraw Maker / 3. 사내 리뷰 시스템 /
  4. WHAT'S IN MY JO?(photobooth) / 5. Emoji Studio(gen-emoji) / 6. 한 문장 칭찬(praise-mvp)
  ※ Matome Keyword는 서비스 종료(배포 내려감)로 2026-08-07 글 삭제 — 시리즈에서 제외
  ※ 번호는 **최초 발행 순서로 고정**한다. 글 내용이 발행일 이후까지 확장돼 `date`를 갱신해도
    번호는 바꾸지 않는다(목록 정렬 순서와 시리즈 번호는 어긋날 수 있다).
  ※ Design System 작업기는 시리즈 제외
- **발행일**: 기존 발행일 유지가 기본. 단 글이 다루는 사건이 발행일 이후까지 이어지면
  마지막 작업 시점으로 `date`를 갱신한다. 파일명과 `permalink`는 유지한다.
- **접힘 영역**: `<details markdown="1">` 필수 (`markdown="1"` 없으면 kramdown이 내부를 렌더하지 않음).
  스타일은 `_layouts/default.html`의 `.prose details` / `.prose summary` — `[+]`/`[-]` 마커
- **이미지**: 확보 전에는 HTML 주석으로 자리·요구사항·권장 경로를 남긴다.
  경로 규칙 `assets/images/{slug}/{name}.{ext}`
- **추정으로 쓴 문장**: 삭제하지 말고 위에 `<!-- 확인 필요: ... -->` 주석
- **분량 기준**: 접힘 위 본문 2,000~2,500자. 넘으면 판단 항목 수를 줄인다
- **문체**: 존댓말. 수식어·부연 최소화. 같은 일화를 두 섹션에서 반복하지 않는다

## 그림·주석 표기 (2026-12 추가)

GitHub Pages 자동 빌드라 커스텀 플러그인이 동작하지 않는다. 그래서 **kramdown IAL**과
**Jekyll include** 두 가지만 쓴다. 손으로 `<figure>` HTML을 쓰던 방식은 그대로 두되
새 글에서는 아래를 쓴다.

**글은 좁은 단(700px), 그림은 넓은 단(1200px)이 기본이다.** 왼쪽 끝선은 어느 폭에서나
본문과 같다. 캡션은 그림이 넓어도 본문 폭에 맞춘다.

- **그림 + 캡션** — `_includes/figure.html`

  ```liquid
  {% raw %}{% include figure.html src="/assets/work/x.png" alt="대체 텍스트"
                         caption="설명" width="wide" zoom=true %}{% endraw %}
  ```

  | 인자 | 값 |
  |---|---|
  | `width` | `wide`(기본, 컨테이너 폭) · `text`(본문 폭) · `narrow`(한 단) |
  | `zoom` | `true`면 원본을 새 탭에서 열 수 있게 감싼다 |
  | `src2` | 2배 해상도 파일이 있으면 `srcset`으로 함께 제공한다 |

- **여백 주석** — `_includes/note.html`. 1100px 이상에서 본문 오른쪽 여백(460px)으로
  빠지고, 좁은 화면에서는 본문 흐름 안에 들어간다.

  ```liquid
  {% raw %}{% include note.html label="작은 제목" text="본문을 끊지 않고 덧붙일 보조 설명" %}{% endraw %}
  ```

- **플레인 마크다운 이미지**는 기본이 넓은 단이다. 줄이려면 IAL을 붙인다.

  ```markdown
  ![설명](/assets/work/x.png)
  {: .narrow}
  ```

  `{: .text}`는 본문 폭, `{: .narrow}`는 480px. 아무것도 안 붙이면 1200px.

- **그림 최대 크기**: `wide`라도 이미지는 가로 3단(1218px)·세로 화면 80%에서 멈추고 가운데 정렬된다 (`--figure-max-w` / `--figure-max-h`). 표와 iframe 데모는 해당 없음.
- **세로로 긴 폰 화면**(비율 1 미만)은 반드시 `narrow`로. 넓은 단에 넣으면 화면 높이를
  다 차지한다.

## 케이스 스터디(`layout: project`) 규약

- **메타 줄**: `company` · `period` · `role` 순으로 제목 아래 한 줄에 표시된다. `role`에는 맡은 범위와 팀 구성을 적는다
  (예: `디자인 토큰·컴포넌트·가이드 제작 (디자이너 2명)`). 모르는 값은 지어내지 말고 `# role: 확인 필요 — ...` YAML 주석으로 남긴다.
- **기간 표기**: `YYYY–YYYY` 또는 `YYYY.MM–YYYY.MM`. en dash(–), 앞뒤 공백 없음.
- **성과**: 수치나 실사용 사실로 끝낸다. 아직 확보하지 못했으면 `<!-- 확인 필요: ... -->` 주석으로 자리를 남긴다.

## 목록 순서 (2026-12 카카오 Product Designer 지원 기준)

AI와 함께 만드는 방식 → AI가 사용자를 만나는 경험 → 복잡한 구조를 사용자 중심으로 → 0→1 모바일 → 바이브 코딩 시리즈 → 삼분의일 이전 작업.

| order | 글 |
| --- | --- |
| 1 | 메이크스타 디자인 시스템 |
| 2 | Emoji Studio |
| 3 | 주소 개편 |
| 4 | 당첨자 운영 |
| 5 | 슬립큐브 |
| 6–9 | 한 문장 칭찬 · Digging · Luckydraw · 사내 리뷰 |
| 10 | WHAT'S IN MY JO? — `hidden: true`로 목록에서 제외 중 (주소 유지) |
| 11–12 | 삼분의일 디자인 시스템 · 온라인 체험관 |

- **목록에서 잠시 빼기**: front matter에 `hidden: true`. `_includes/article-grid.html`이 걸러내고, 글 주소는 그대로 열린다.
- **사내 도구 글**: 내부 구조·테이블·환경변수·로그 형식·배포 방식·보안상 약점은 쓰지 않는다. 기술 상세는 사용 기술 수준까지만.
- **다이어그램**: `docs/diagrams/build.py`에서 그리고 `python3 docs/diagrams/build.py`로 `_includes/diagrams/*.svg`를 만든다.
  글에서는 {% raw %}`<figure class="wide-figure"><div class="diagram-scroll">{% include diagrams/이름.svg %}</div><figcaption>…</figcaption></figure>`{% endraw %}.
  흰 배경, 포인트 컬러는 주황(#ff5a00) 하나, 상자와 꺾이는 연결선은 둥근 모서리. 사내 시스템은 실제 구성 요소 이름 없이 개념 수준으로만 그린다.
