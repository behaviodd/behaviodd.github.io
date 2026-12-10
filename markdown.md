---
layout: post
title: 마크다운 서식 기준 아티클
date: 2026-12-03
permalink: /markdown/
sitemap: false
description: 이 사이트에서 쓸 수 있는 모든 마크다운 서식과 커스텀 요소를 한 페이지에 모은 참고용 문서입니다.
---

이 페이지는 **글을 쓸 때 참고하는 기준표**입니다. 아래 서식은 전부 이 사이트에서 실제로 동작하는 것만 모았습니다. 왼쪽에 쓰는 법, 바로 아래에 그 결과가 나옵니다.

> 이 저장소는 GitHub Pages 자동 빌드라 **커스텀 플러그인이 동작하지 않습니다.** 그래서 kramdown(GFM 입력)이 기본 제공하는 것과 Jekyll `include`만 씁니다.

## 제목

본문 H1은 쓰지 않습니다. `post.html`이 front matter의 `title`로 이미 H1을 출력하기 때문에 중복됩니다. H2부터 씁니다.

```markdown
## 2단계 제목
### 3단계 제목
#### 4단계 제목
```

### 3단계 제목은 이렇게 보입니다

#### 4단계 제목은 이렇게 보입니다

## 글자 꾸미기

```markdown
**굵게** · *기울임* · ***굵은 기울임*** · ~~취소선~~ · `인라인 코드`
```

**굵게** · *기울임* · ***굵은 기울임*** · ~~취소선~~ · `인라인 코드`

줄을 바꾸려면 줄 끝에 **공백 두 칸**을 넣습니다.  
이렇게 같은 문단 안에서 줄만 바뀝니다.

## 링크

```markdown
[사이트 안 링크](/works/) · [바깥 링크](https://www.figma.com) · <https://example.com>
```

[사이트 안 링크](/works/) · [바깥 링크](https://www.figma.com) · <https://example.com>

바깥 링크는 `philosophy.js`가 자동으로 새 탭(`target="_blank"`)으로 바꿉니다. 따로 쓸 필요가 없습니다.

## 목록

```markdown
- 순서 없는 목록
- 두 번째
  - 들여쓴 항목
1. 순서 있는 목록
2. 두 번째
- [x] 완료한 일
- [ ] 남은 일
```

- 순서 없는 목록
- 두 번째
  - 들여쓴 항목
1. 순서 있는 목록
2. 두 번째

- [x] 완료한 일
- [ ] 남은 일

## 인용

시리즈 표기에 쓰는 형태입니다.

```markdown
> 바이브 코딩 시리즈 · 6편 중 1편
```

> 바이브 코딩 시리즈 · 6편 중 1편

## 코드

````markdown
```css
.card-thumb { aspect-ratio: 16 / 9; }
```
````

```css
.card-thumb { aspect-ratio: 16 / 9; }
```

```liquid
{% raw %}{% include figure.html src="/assets/work/x.png" alt="설명" %}{% endraw %}
```

## 표

```markdown
| 항목 | 값 | 설명 |
|---|---:|---|
| 컨테이너 | 1632px | 390×4 + 24×3 |
| 본문 | 804px | 가운데 정렬 |
```

| 항목 | 값 | 설명 |
|---|---:|---|
| 컨테이너 | 1632px | 390×4 + 24×3 |
| 본문 | 804px | 가운데 정렬 |

## 구분선

```markdown
---
```

---

## 그림 — 플레인 마크다운

아무것도 안 붙이면 **컨테이너 전체 폭(1632px)**으로 나갑니다.

```markdown
![토큰 이름 구조](/assets/work/makestar-token-names.png)
```

![토큰 이름 구조](/assets/work/makestar-token-names.png)

`{: .text}`를 붙이면 본문 폭(804px)으로 줄어듭니다.

```markdown
![토큰 이름 구조](/assets/work/makestar-token-names.png)
{: .text}
```

![토큰 이름 구조](/assets/work/makestar-token-names.png)
{: .text}

`{: .narrow}`는 한 단(390px)입니다. **세로로 긴 폰 화면은 반드시 이걸로** 써야 합니다.

```markdown
![뽑기 결과](/assets/images/luckydraw-maker/result.png)
{: .narrow}
```

![뽑기 결과](/assets/images/luckydraw-maker/result.png)
{: .narrow}

## 그림 — 캡션이 필요할 때

캡션을 붙이려면 `figure.html`을 씁니다.

```liquid
{% raw %}{% include figure.html src="/assets/work/third-system-colors.png"
                       alt="컬러 스케일" caption="캡션은 본문 폭에 맞춰 들어갑니다."
                       width="wide" zoom=true iw=1680 ih=1120 %}{% endraw %}
```

{% include figure.html src="/assets/work/third-system-colors.png" alt="컬러 스케일" caption="width=wide(기본). 그림은 전체 폭, 캡션은 본문 폭에 맞춰 들어갑니다. zoom=true라 눌러서 원본을 볼 수 있습니다." width="wide" zoom=true iw=1680 ih=1120 %}

{% include figure.html src="/assets/work/winners-writing.png" alt="응모 화면 문구" caption="width=text. 본문과 같은 폭입니다." width="text" iw=1640 ih=1140 %}

{% include figure.html src="/assets/images/luckydraw-maker/landing.png" alt="뽑기 첫 화면" caption="width=narrow. 한 단(390px)." width="narrow" iw=780 ih=1688 %}

인자는 이렇습니다.

| 인자 | 설명 |
|---|---|
| `src` | 이미지 경로 (필수) |
| `alt` | 대체 텍스트 (필수) |
| `caption` | 캡션. 없으면 생략됩니다 |
| `width` | `wide`(기본) · `text` · `narrow` |
| `zoom` | `true`면 눌러서 원본 보기 |
| `src2` | 2배 해상도 파일이 있으면 `srcset`으로 함께 |

## 여백 주석

본문을 끊지 않고 옆에 덧붙일 때 씁니다. 넓은 화면에서는 본문 오른쪽 여백(390px)으로 빠지고, 좁은 화면에서는 본문 흐름 안으로 들어옵니다.

```liquid
{% raw %}{% include note.html label="작은 제목" text="보조 설명" %}{% endraw %}
```

{% include note.html label="주석이 놓이는 자리" text="본문 오른쪽 414px 여백에 390px 폭으로 붙습니다. 쓴 자리의 세로 위치를 그대로 지킵니다." %}

## 화면 여러 장 나란히

폰 화면처럼 세로로 긴 그림을 여러 장 늘어놓을 때 씁니다. 컨테이너 폭으로 넓어지고 가운데로 모입니다. 좁은 화면에서는 가로 스크롤 대신 **줄바꿈**됩니다.

```html
<div class="shots">
  <img src="/assets/images/luckydraw-maker/play.png" alt="뽑기 대기 화면" style="height:320px;">
  <img src="/assets/images/luckydraw-maker/drawing.png" alt="셔플 애니메이션" style="height:320px;">
</div>
```

<div class="shots">
  <img src="/assets/images/luckydraw-maker/play.png" alt="뽑기 대기 화면" style="height:320px;border:2px solid #333;" loading="lazy">
  <img src="/assets/images/luckydraw-maker/drawing.png" alt="셔플 애니메이션" style="height:320px;border:2px solid #333;" loading="lazy">
  <img src="/assets/images/luckydraw-maker/result.png" alt="당첨 결과" style="height:320px;border:2px solid #333;" loading="lazy">
</div>

*캡션은 바로 아래 문단에 기울임으로 답니다.*

장마다 높이(`height`)나 폭(`width`)을 인라인으로 지정해 크기를 맞춥니다. 테두리·모서리도 여기서 정합니다.

## 접는 영역

`markdown="1"`이 **없으면 안쪽이 렌더링되지 않습니다.** 꼭 넣어야 합니다.

```html
<details markdown="1">
<summary>눌러서 펼치기</summary>

안쪽에서도 **마크다운**이 동작합니다.

</details>
```

<details markdown="1">
<summary>눌러서 펼치기</summary>

안쪽에서도 **마크다운**이 동작합니다.

- 목록도 됩니다
- 두 번째

</details>

## 각주

```markdown
본문에 각주를 답니다[^1].

[^1]: 각주 내용은 글 맨 아래로 모입니다.
```

본문에 각주를 답니다[^1].

## 용어 정의

```markdown
디자인 토큰
: 색·간격 같은 값에 이름을 붙여 재사용하는 단위.
```

디자인 토큰
: 색·간격 같은 값에 이름을 붙여 재사용하는 단위.

컴포넌트
: 토큰을 조합해 만든, 반복해서 쓰는 UI 조각.

## 특수 문자

`*`, `_`, `#` 같은 기호를 그대로 쓰려면 앞에 `\`를 붙입니다. 예: \*별표\* · \_밑줄\_

## 아직 확인이 필요한 것

- **동영상**: 이 저장소에 영상 파일이 없고 변환 도구(ffmpeg)도 없습니다. 필요해지면 `<video>` 태그를 직접 쓰거나 iframe을 씁니다.
- **다이어그램**: `_includes/diagrams/`에 SVG를 넣고 `{% raw %}{% include diagrams/이름.svg %}{% endraw %}`로 불러옵니다.

[^1]: 각주 내용은 글 맨 아래로 모입니다. 본문에서 번호를 누르면 여기로 오고, 뒤 화살표를 누르면 원래 자리로 돌아갑니다.
