---
title: Emoji Studio · 레퍼런스 한 장으로 같은 스타일의 3D 이모지 만들기
date: 2026-07-31
layout: post
series_tag: with LLM
permalink: /blog/gen-emoji/
card_title: "Emoji Studio"
show_card_description: true
description: 이미지 한 장을 넣으면 같은 세트에 쓸 3D 이모지를 만드는 도구입니다. 초기 결과 세 점과 최종 네 점을 비교하며 크기, 조명, 재질과 브랜드 색의 기준을 정했고, 프로덕트 개편 때 아이콘을 3D로 바꾸는 데 썼습니다.
cover: /assets/ai-covers/gen-emoji.png
cover_alt: 같은 조명과 재질로 생성한 분홍색 하트 풍선, 꽃다발, 선물 상자
order: 13
kind: lab
card_year: "2026"
tags: ["with LLM", "프로토타이핑"]
frame: /assets/frames/gen-emoji.jpg
thumb_cycle:
  - ["/assets/images/gen-emoji/icons/party.jpg", "/assets/images/gen-emoji/icons/cake.jpg", "/assets/images/gen-emoji/icons/star.jpg"]
  - ["/assets/images/gen-emoji/icons/cat.jpg", "/assets/images/gen-emoji/icons/headphone.jpg", "/assets/images/gen-emoji/icons/takeoutcoffee.jpg"]
  - ["/assets/images/gen-emoji/icons/ticket.jpg", "/assets/images/gen-emoji/icons/lock.jpg", "/assets/images/gen-emoji/icons/weather-sun.jpg"]
---

> 바이브 코딩 시리즈 · 7편 중 5편

이미지나 키워드를 넣으면 기존 세트에 바로 추가할 수 있는 3D 이모지를 만드는 생성 도구입니다. 생성 자체보다 **같은 스타일로 계속 뽑아내는 것**이 목표였습니다. [Emoji Studio 생성기](https://gen-emoji-tawny.vercel.app/#generator)

---

## 왜 만들었나

처음 만든 웃는 얼굴과 햄버거, 헤드셋을 나란히 놓았습니다. 웃는 얼굴은 노란 표면의 왼쪽 위가 넓게 밝았고, 햄버거는 빵 위의 참깨와 패티의 굴곡까지 세밀했습니다. 헤드셋에서는 분홍색 밴드를 따라 길게 맺힌 광택이 먼저 눈에 띄었습니다. 각각 무엇을 그렸는지는 분명했지만, 같은 크기로 놓으니 여백과 빛의 방향, 디테일의 밀도가 달라 한 세트로 쓰기 어려웠습니다.

![초기 생성 결과. 노란 웃는 얼굴, 햄버거, 분홍색 헤드셋의 여백과 표면 광택 비교](/assets/images/gen-emoji/initial.webp)

이모지 한 개를 그럴듯하게 만드는 일은 이제 어렵지 않습니다. 문제는 **두 번째부터**입니다. 같은 프롬프트를 넣어도 조명과 채도가 달라지고, 낱개로는 괜찮은데 나란히 놓으면 한 세트가 아닙니다. 다음 아이콘을 만들 때마다 같은 조명과 재질을 다시 설명해야 한다면, 스타일을 맞추는 일은 여전히 사용자의 몫입니다.

그래서 제가 원한 사용법은 간단했습니다. **레퍼런스 이미지 한 장을 넣으면 기존 세트에 추가할 수 있는 이모지가 나오는 것.** 규칙은 도구가 지키고, 사용자는 무엇을 만들지만 고르면 됩니다.

---

## 무엇을 만들었나

**이미지가 주 입력입니다.** 사진뿐 아니라 캐릭터나 평면 이모지처럼 복잡한 이미지도 받아, 형태를 단순화해 3D 아이콘으로 만듭니다.

**사진이 없으면 키워드로 만듭니다.** 라벨을 단 레퍼런스에서 어울리는 예시를 찾아 스타일 힌트로 넘깁니다. 화면에서 눌러 제외할 수 있습니다.

**브랜드 색은 기본으로 들어갑니다.** 원래 색을 지키고 싶을 때만 ‘포인트 컬러 제외’를 고릅니다.

![Emoji Studio 생성 화면. 이미지 첨부, 선택 키워드, 제외할 수 있는 스타일 레퍼런스 세 개, 포인트 컬러 제외 옵션과 상단의 렌더링 표준 버전 표시](/assets/images/gen-emoji/hero.jpg)

## 실제로 쓴 곳

업무에서 프로덕트를 개편하면서 아이콘 전반을 3D로 바꿀 때 이 도구를 썼습니다. 매일 여는 도구는 아니지만, 아이콘을 한꺼번에 새 스타일로 옮겨야 하는 시점에 필요한 도구였습니다. 여러 개를 따로 만들어도 한 세트로 보여야 한다는 조건이 이때 가장 중요했습니다.

<figure class="fig icon-grid">
<div class="icon-grid-items">
  <img src="/assets/images/gen-emoji/icons/party.jpg" alt="" width="240" height="240" loading="lazy" decoding="async">
  <img src="/assets/images/gen-emoji/icons/cake.jpg" alt="" width="240" height="240" loading="lazy" decoding="async">
  <img src="/assets/images/gen-emoji/icons/cat.jpg" alt="" width="240" height="240" loading="lazy" decoding="async">
  <img src="/assets/images/gen-emoji/icons/heartbubble.jpg" alt="" width="240" height="240" loading="lazy" decoding="async">
  <img src="/assets/images/gen-emoji/icons/headphone.jpg" alt="" width="240" height="240" loading="lazy" decoding="async">
  <img src="/assets/images/gen-emoji/icons/takeoutcoffee.jpg" alt="" width="240" height="240" loading="lazy" decoding="async">
  <img src="/assets/images/gen-emoji/icons/star.jpg" alt="" width="240" height="240" loading="lazy" decoding="async">
  <img src="/assets/images/gen-emoji/icons/ticket.jpg" alt="" width="240" height="240" loading="lazy" decoding="async">
  <img src="/assets/images/gen-emoji/icons/lock.jpg" alt="" width="240" height="240" loading="lazy" decoding="async">
  <img src="/assets/images/gen-emoji/icons/weather-sun.jpg" alt="" width="240" height="240" loading="lazy" decoding="async">
  <img src="/assets/images/gen-emoji/icons/alert.jpg" alt="" width="240" height="240" loading="lazy" decoding="async">
  <img src="/assets/images/gen-emoji/icons/thumbs-up.jpg" alt="" width="240" height="240" loading="lazy" decoding="async">
</div>
<figcaption>이 도구로 만들어 실제로 쓴 아이콘 중 대표 열두 개입니다. 이벤트·음식·동물·감정·날씨·상태 표시처럼 성격이 다른 대상인데도 빛의 방향과 재질, 단순화 정도가 같아 한 세트로 읽힙니다.</figcaption>
</figure>

<div class="shots">
  <img src="/assets/images/gen-emoji/product-signup-complete.jpg" alt="가입 완료 화면. 분홍·흰색 줄무늬 폭죽에서 색종이가 터지는 3D 아이콘" style="height:360px;border:1px solid #e5e7eb;border-radius:8px;" loading="lazy">
  <img src="/assets/images/gen-emoji/product-error.jpg" alt="일시적인 오류 화면. 분홍색 원 안에 흰 느낌표가 있는 3D 아이콘" style="height:360px;border:1px solid #e5e7eb;border-radius:8px;" loading="lazy">
  <img src="/assets/images/gen-emoji/product-password-changed.jpg" alt="비밀번호 변경 완료 화면. 노란 몸체에 분홍 띠가 둘린 3D 자물쇠 아이콘" style="height:360px;border:1px solid #e5e7eb;border-radius:8px;" loading="lazy">
</div>

*개편한 프로덕트의 가입 완료·오류·비밀번호 변경 화면. 서로 다른 상황의 아이콘이지만 빛의 방향과 재질이 같고, 세 아이콘 모두 한 면 이상에 메이크스타 핑크가 들어갔습니다.*

### 디자인센터에 열고 나서

MVP를 사내 디자인센터 채널에 공개하고 API 키 발급 방법과 함께 사용법을 올렸습니다. 제가 예상한 쓰임은 "레퍼런스 이미지를 넣어 세트에 맞는 아이콘을 뽑는 것"이었는데, 실제로 돌아온 피드백은 제가 시험해 보지 않은 입력이었습니다.

- **화질이 낮은 실사 사진.** 제품 스쿼드의 한 분이 해상도가 낮은 참고 사진을 넣어 보고, 그런 사진도 잘 바뀐다고 알려주셨습니다. 저는 깨끗한 레퍼런스만 넣어 보고 있었습니다.
- **잘린 이미지와 키워드 단독 입력.** 디자인팀의 한 분은 일부가 잘린 이미지를 넣어 보고, 잘린 부분까지 그럴듯하게 채워진다고 했습니다. 이미지 없이 키워드만 넣는 경로도 함께 확인해 주셨습니다.

도구를 만든 사람은 도구가 잘 돌아가는 입력만 넣어 보게 됩니다. 다른 직군이 각자의 업무 자료를 그대로 넣어 보면서 입력의 범위가 제가 설계한 것보다 넓다는 걸 알았습니다.

{% include figure.html src="/assets/images/gen-emoji/slack-post.jpg" alt="사내 채널에 올린 공개 글. 도구 소개와 사용 방법 세 단계, 7월까지의 P1 계획, 그리고 이 도구로 만든 이모지 여섯 장이 첨부돼 있습니다." caption="제가 올린 공개 글입니다. 사용 방법과 함께 개인 API 키를 넣는 방법을 먼저 적었습니다. 회사 계정 키에는 호출 상한이 있다는 걸 알고 있었기 때문입니다. 이름과 채널명은 흐리게 처리했습니다." iw=1261 ih=952 %}

{% include figure.html src="/assets/images/gen-emoji/slack-replies.jpg" alt="공개 글에 달린 댓글 네 개. 곰 사진을 3D 곰 이모지로 바꾼 결과와, 일부가 잘린 캐릭터 이미지를 넣어 얼굴을 완성한 결과 두 장이 첨부돼 있습니다." caption="돌아온 반응입니다. 가운데 두 개가 제가 시험해 보지 않은 입력 — 화질이 낮은 곰 사진 한 장과, 일부가 잘린 캐릭터 이미지입니다. 마지막 댓글이 다음 날 API 키가 회수된 일입니다." width="text" iw=924 ih=1175 %}

공개 다음 날, 회사 계정으로 발급한 API 키는 회수됐습니다. 호출 상한이 있어서 여러 사람이 동시에 쓰기에 맞지 않았기 때문입니다. 개인 키를 넣는 경로를 처음부터 함께 둔 것이 이때 유일한 대비책이었습니다.

---

## 레퍼런스 200개를 어떤 축으로 갈랐나

사진이 없을 때도 세트에 맞는 결과가 나오려면, 입력한 단어로 참조할 레퍼런스를 찾아낼 수 있어야 했습니다. 그래서 Fluent 3D 레퍼런스 200개를 직접 라벨링했습니다. 이 분류를 어떤 축으로 가를지가 이 작업에서 가장 오래 붙든 부분입니다.

샘플 한 건이 가져야 할 필드를 먼저 정했습니다. `id` · `label` · `category` · `keywords` · `colors`는 필수, `shape`와 `mood`는 권장입니다.

{% include figure.html src="/assets/images/gen-emoji/sheet-dataset.jpg" alt="레퍼런스 데이터셋 시트. id·label·category·shape·mood·colors·keywords·src·sourcePath 아홉 개 열에 200행이 채워져 있습니다." caption="레퍼런스 데이터셋 시트의 앞 18행입니다. 열 하나하나가 검색 축이 됩니다 — keywords에는 영문과 한글 별칭을 함께 넣었습니다." iw=1568 ih=575 %}

검색 축을 **의미(카테고리) · 별칭(키워드) · 형태 · 무드 · 색** 다섯으로 나눈 이유는, 사용자가 찾는 방식이 한 가지가 아니기 때문입니다. "메달"로 찾는 사람도 있고 "1등"으로 찾는 사람도 있으며, 단어가 떠오르지 않아 "금색 둥근 것"으로 찾는 사람도 있습니다. 한글 별칭을 키워드에 함께 넣은 것도 같은 이유입니다.

카테고리는 39개로 갈랐습니다. 얼굴 32 · 제스처 13 · 자연 11 · 동물 11 · 커머스 10 · 음식 9 · 이벤트 8 · 미디어 8 · 감정 7 · 팬덤 7 · 금융 6 · 성취 6 순으로 많습니다. 커머스와 팬덤이 별도 카테고리로 올라온 건 이 도구가 쓰일 곳이 K-POP 커머스이기 때문입니다. 범용 이모지 분류를 그대로 가져왔다면 나오지 않았을 축입니다.

그리고 세트가 공유해야 할 시각 조건을 표로 고정했습니다. 조명·색·정반사·형태·프레이밍·배경 여섯 묶음에 열일곱 항목이고, 현재 버전은 `phase3-render-standard-v6-3`입니다.

{% include figure.html src="/assets/images/gen-emoji/sheet-render-standard.jpg" alt="렌더링 표준 시트. 조명·색 표면·정반사·형태 외곽선·프레이밍·배경 여섯 묶음에 열일곱 개 기준이 적혀 있습니다." caption="렌더링 표준 시트입니다. “여백을 넉넉히” 같은 말 대신 명도 0.82~0.92, 캔버스의 86~88% 같은 숫자로 적었습니다. 모델이 해석할 여지를 줄이기 위해서입니다." iw=1568 ih=545 %}

마지막으로 에셋 한 건을 만들 때 확인할 체크리스트를 뒀습니다. 참조 이미지 확보 → 메타 필드 작성 → 프롬프트 버전 고정 → 생성 → 렌더링 표준 부합 확인 → 배경·크기·포맷 확인 → good/hold/reject 분류 → 출처·라이선스 기록 순입니다. 같은 기준으로 다음 사람이 이어 만들 수 있게 하려면 결과물보다 이 절차가 남아야 한다고 봤습니다.

## 프롬프트는 이렇게 조립됩니다

사용자가 화면에서 고르는 것은 키워드, 이미지, 이모지 유형, 품질 프리셋, 그리고 포인트 컬러를 뺄지 여부입니다. 도구는 이 선택을 영문 프롬프트 한 장으로 조립해 모델에 넘깁니다. 프롬프트는 아홉 블록으로 나뉘고, 대부분은 사용자가 무엇을 고르든 바뀌지 않습니다.

<figure class="wide-figure ds-table">
  <div class="scroll"><table><colgroup><col style="width:24%"><col style="width:42%"><col style="width:34%"></colgroup><thead><tr><th>블록</th><th>담은 내용</th><th>누가 정하나</th></tr></thead><tbody><tr><td><code>Task</code></td><td>무엇을 만들지 한 줄로</td><td>키워드·이미지 유무에 따라 문장이 바뀜</td></tr><tr><td><code>Output format</code></td><td>정사각 이미지 한 장, 글자·워터마크·목업 없음</td><td>고정</td></tr><tr><td><code>Subject specification</code></td><td>이모지 유형과 품질 프리셋</td><td><b>사용자 선택</b> — 유형 6종 × 프리셋 4종</td></tr><tr><td><code>Style direction</code></td><td>하나의 대상, 큰 실루엣, 2~3색</td><td>고정</td></tr><tr><td><code>Rendering standard</code></td><td>조명·색·광택·외곽선·프레이밍·배경</td><td>고정 · 렌더링 표준 시트와 같은 숫자</td></tr><tr><td><code>Brand accent color</code></td><td>한 면 이상에 메이크스타 핑크</td><td><b>기본으로 들어감</b> · ‘포인트 컬러 제외’를 고르면 빠짐</td></tr><tr><td><code>Reference image handling</code></td><td>이미지에서 가져올 것과 버릴 것</td><td><b>이미지를 첨부했을 때만</b> 들어감</td></tr><tr><td><code>Negative constraints</code></td><td>실사·일러스트·화면·장면·여러 개 금지</td><td>고정</td></tr><tr><td><code>Final quality target</code></td><td>“한 세트의 앱 이모지처럼”</td><td>고정</td></tr></tbody></table></div>
  <figcaption>생성 프롬프트의 아홉 블록. 사용자의 선택으로 달라지는 곳은 유형·프리셋, 핑크 규칙, 이미지 블록 세 곳뿐입니다.</figcaption>
</figure>

바뀌는 블록은 정해진 문장을 통째로 갈아 끼웁니다. 유형은 Basic · Cute · Event/Gift · Finance/Reward · Profile · App Icon 여섯 가지이고, 각각 방향을 한 줄로 적었습니다. 예를 들어 App Icon은 “작고 가운데 모인 심볼, 분명한 실루엣, 작은 장식 없음”입니다. 프리셋은 Simple · Cute · Icon · Reward 네 가지로, 디테일을 얼마나 허용할지를 정합니다. 기본값인 Simple은 “한 개의 대상, 최소한의 디테일, 2~3색”이고, Reward만 축하 요소 하나를 허용합니다.

사용자가 자유롭게 문장을 쓰게 하지 않은 이유는 앞에서 본 초기 결과와 같습니다. 문장이 달라지면 결과도 달라집니다. 고를 수 있는 것은 몇 개의 이름으로 묶고, 그 이름이 가리키는 문장은 도구가 정해 두었습니다.

아래는 실제 프롬프트의 일부입니다. 이미지 없이 키워드만 넣고 Basic 유형과 Simple 프리셋을 고른 경우입니다.

```text
Subject specification
- Emoji type: Basic
- Type direction: minimal polished 3D emoji asset, one clear subject,
  bold simple silhouette, readable at small sizes
- Quality preset: Simple
- Prioritize a clear silhouette over decoration.
- Use 2-3 colors maximum.
```

렌더링 표준 시트의 숫자는 프롬프트에 그대로 들어갑니다. “밝고 선명하게”나 “여백을 적당히” 같은 표현은 쓰지 않았습니다.

```text
Color and surface
- bright, vivid candy/toy colors: high brightness (value ~0.82-0.92)
  with medium-high saturation (~0.5-0.7), never neon, never muted
Framing
- the subject fills the frame tightly: it should span about 86-88%
  of the square canvas with only ~6-10% margin on each side
- do not change zoom level or camera distance between variations
```

아래에서 다룰 메이크스타 핑크 규칙도 별도 블록으로 붙습니다. ‘포인트 컬러 제외’를 고르면 이 블록만 빠지고 나머지는 그대로입니다.

```text
Brand accent color
- include Makestar's signature pink on at least one surface of the subject
- decide which surface and how much area from the subject itself
- keep the colors that identify the subject in their own tone;
  add the pink, do not recolor the whole subject
```

## 판단이 필요했던 순간들

### 1. 사용자가 매번 정하지 않아도 되는 것을 숫자로 적은 것

“Fluent 3D 스타일로 만들어줘”는 모델이 따를 수 있는 지시라기보다 기대에 가깝습니다. 모델은 매번 다르게 해석합니다. 그래서 사용자가 프롬프트에 쓰지 않아도 지켜져야 할 조건을 정하고, 해석의 여지가 없도록 숫자와 규칙으로 적었습니다.

가장 먼저 정한 것은 정방형 캔버스 안에서 대상이 차지하는 비율이었습니다. 가로로 긴 햄버거와 세로로 긴 헤드셋을 나란히 놓아도 하나가 유난히 작아 보이지 않도록, 대상을 캔버스의 86~88%까지 채우게 했습니다. 이어서 여러 소재를 생성해 비교하면서 빛의 방향과 세기, 표면의 광택을 조정했습니다. 빛은 왼쪽 위에서 부드럽게 들어오고, 유리나 금속은 고유한 색과 반사를 남깁니다.

### 2. 이미지 한 장에서 무엇을 가져오고, 무엇을 버릴지 정한 것

첨부한 이미지를 그대로 넘기면 원본을 흉내 낸 결과가 나옵니다. 남의 사진이나 브랜드 이미지라면 그대로 문제가 됩니다. 반대로 너무 많이 버리면 사용자가 고른 대상이 무엇이었는지 사라집니다.

그래서 이미지를 먼저 분석해 대상의 형태와 방향, 주요 색만 읽고, 사진 속 배경이나 글자, 로고는 생성 단계로 넘기지 않습니다. 촛불이 꽂힌 케이크 사진이라면 케이크의 형태와 초의 위치는 살리고, 사진을 찍은 곳의 조명은 세트의 기준으로 바꿉니다. 참조는 “이런 형태와 색”까지이고, 그 너머는 복제입니다. 그 선은 도구가 긋습니다.

<figure class="fig pairs">
<ul class="pairs-list">
  <li><img src="/assets/images/gen-emoji/pairs/in-hourglass.jpg" alt="회색 배경에서 찍은 모래시계 사진" loading="lazy"><span class="pairs-arrow" aria-hidden="true">→</span><img src="/assets/images/gen-emoji/pairs/out-hourglass.jpg" alt="흰 배경의 3D 모래시계 이모지" loading="lazy"></li>
  <li><img src="/assets/images/gen-emoji/pairs/in-burger.jpg" alt="나무 도마 위의 햄버거 사진" loading="lazy"><span class="pairs-arrow" aria-hidden="true">→</span><img src="/assets/images/gen-emoji/pairs/out-burger.jpg" alt="흰 배경의 3D 햄버거 이모지" loading="lazy"></li>
  <li><img src="/assets/images/gen-emoji/pairs/in-fries.jpg" alt="맥도날드 로고가 찍힌 감자튀김 포장 사진" loading="lazy"><span class="pairs-arrow" aria-hidden="true">→</span><img src="/assets/images/gen-emoji/pairs/out-fries.jpg" alt="로고가 사라진 3D 감자튀김 이모지" loading="lazy"></li>
</ul>
<figcaption>사진에서 형태와 주요 색만 가져옵니다. 촬영한 곳의 배경과 조명, 포장지의 로고는 생성 단계로 넘기지 않습니다. 오른쪽은 모두 같은 조명과 재질로 다시 세워진 결과입니다.</figcaption>
</figure>

<figure class="fig pairs">
<ul class="pairs-list">
  <li><img src="/assets/images/gen-emoji/pairs/in-balloon.jpg" alt="HAPPY BIRTHDAY 글자가 적힌 풍선 카드 이미지" loading="lazy"><span class="pairs-arrow" aria-hidden="true">→</span><img src="/assets/images/gen-emoji/pairs/out-balloon.jpg" alt="글자 없이 풍선 다발만 남은 3D 이모지" loading="lazy"></li>
  <li><img src="/assets/images/gen-emoji/pairs/in-drinks.jpg" alt="야외 테이블에 놓인 음료 세 잔 사진" loading="lazy"><span class="pairs-arrow" aria-hidden="true">→</span><img src="/assets/images/gen-emoji/pairs/out-drinks.jpg" alt="한 잔으로 단순화된 3D 음료 이모지" loading="lazy"></li>
</ul>
<figcaption>복잡한 구성도 하나의 대상으로 단순화됩니다. 왼쪽 카드의 글자는 사라지고 풍선만 남았고, 음료 세 잔은 한 잔이 됐습니다.</figcaption>
</figure>

사진이 없을 때는 앞에서 라벨링한 레퍼런스 200개에서 입력한 단어와 어울리는 후보를 찾아 최대 세 개를 참조로 전달합니다. 사용자가 매번 라이브러리를 뒤져 예시를 찾던 일을 도구로 옮긴 것입니다.

### 3. 마지막으로 더한 조건은 ‘한 면’이었습니다

구도와 조명, 재질을 여러 차례 맞춘 뒤 프롬프트에 한 줄을 더했습니다. **“1면 이상의 표면에 메이크스타의 대표 컬러를 포함할 것.”** 어느 부분을 얼마나 넓게 칠할지는 대상에 따라 달라지도록 열어두었습니다. 이 규칙은 기본으로 켜져 있고, 원래 색을 그대로 쓰고 싶을 때만 생성 화면에서 ‘포인트 컬러 제외’를 선택합니다. 규칙은 기본값이 지키고, 예외는 사람이 명시적으로 여는 쪽이 맞다고 봤습니다.

![최종 생성 결과. 하트, 케이크, 알림, 편지 봉투에 서로 다른 면적으로 적용된 메이크스타 핑크](/assets/images/gen-emoji/final.webp)

하트는 표면 전체가 메이크스타의 분홍색이고, 흰 봉투에는 봉인처럼 붙은 작은 하트에만 같은 색이 들어갔습니다. 케이크에서는 촛불의 노란색이 살아 있고 초와 받침에 분홍색이 보입니다. 알림 이모지에서는 흰 느낌표 뒤의 둥근 면이 그 역할을 합니다.

마지막 비교에서는 분홍색을 가장 넓게 쓴 하트와 가장 적게 쓴 봉투를 함께 봤습니다. 색이 차지하는 면적은 달라도 빛이 닿는 방향과 둥근 표면에 맺히는 광택이 이어졌습니다. 서로 다른 사물이 각각의 특징을 유지하면서도 같은 세트로 보였습니다. 레퍼런스 한 장으로 다음 이모지를 추가할 수 있겠다고 판단한 지점입니다.

### 4. 지금 어떤 규칙으로 생성하는지 화면에 띄운 것

생성 결과가 이상할 때 사용자는 자기 입력을 먼저 의심합니다. 하지만 원인이 프롬프트 규칙에 있는 경우도 많습니다. 규칙은 계속 고쳐지는데, 그 사실이 화면에 보이지 않으면 사용자는 같은 입력을 몇 번이고 다시 넣게 됩니다.

그래서 생성 화면 상단에 현재 렌더링 표준의 버전(`phase3-render-standard-v6-3`)과 쓰고 있는 모델을 늘 띄우고, 결과마다 어떤 버전에서 나왔는지 함께 남겼습니다. 결과를 비교할 때 입력이 달랐는지 규칙이 달랐는지 구분할 수 있고, 규칙을 고친 뒤 나아졌는지 나빠졌는지도 셀 수 있습니다.
