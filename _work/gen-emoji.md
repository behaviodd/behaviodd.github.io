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
order: 2
card_year: "2026"
tags: ["with LLM", "프로토타이핑"]
frame: /assets/frames/gen-emoji.jpg
---

> 바이브 코딩 시리즈 · 6편 중 5편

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
  <img src="/assets/images/gen-emoji/icons/alert.jpg" alt="" width="240" height="240" loading="lazy" decoding="async">
  <img src="/assets/images/gen-emoji/icons/arrow-left.jpg" alt="" width="240" height="240" loading="lazy" decoding="async">
  <img src="/assets/images/gen-emoji/icons/balloon.jpg" alt="" width="240" height="240" loading="lazy" decoding="async">
  <img src="/assets/images/gen-emoji/icons/bubbleheart.jpg" alt="" width="240" height="240" loading="lazy" decoding="async">
  <img src="/assets/images/gen-emoji/icons/cake.jpg" alt="" width="240" height="240" loading="lazy" decoding="async">
  <img src="/assets/images/gen-emoji/icons/calendar.jpg" alt="" width="240" height="240" loading="lazy" decoding="async">
  <img src="/assets/images/gen-emoji/icons/cancel-circle.jpg" alt="" width="240" height="240" loading="lazy" decoding="async">
  <img src="/assets/images/gen-emoji/icons/cat.jpg" alt="" width="240" height="240" loading="lazy" decoding="async">
  <img src="/assets/images/gen-emoji/icons/chair.jpg" alt="" width="240" height="240" loading="lazy" decoding="async">
  <img src="/assets/images/gen-emoji/icons/check-circle.jpg" alt="" width="240" height="240" loading="lazy" decoding="async">
  <img src="/assets/images/gen-emoji/icons/check-in.jpg" alt="" width="240" height="240" loading="lazy" decoding="async">
  <img src="/assets/images/gen-emoji/icons/checkin.jpg" alt="" width="240" height="240" loading="lazy" decoding="async">
  <img src="/assets/images/gen-emoji/icons/chevron-left.jpg" alt="" width="240" height="240" loading="lazy" decoding="async">
  <img src="/assets/images/gen-emoji/icons/close.jpg" alt="" width="240" height="240" loading="lazy" decoding="async">
  <img src="/assets/images/gen-emoji/icons/clover.jpg" alt="" width="240" height="240" loading="lazy" decoding="async">
  <img src="/assets/images/gen-emoji/icons/comment.jpg" alt="" width="240" height="240" loading="lazy" decoding="async">
  <img src="/assets/images/gen-emoji/icons/cs-headphone.jpg" alt="" width="240" height="240" loading="lazy" decoding="async">
  <img src="/assets/images/gen-emoji/icons/do-not-disturb.jpg" alt="" width="240" height="240" loading="lazy" decoding="async">
  <img src="/assets/images/gen-emoji/icons/empty-shopping-bag.jpg" alt="" width="240" height="240" loading="lazy" decoding="async">
  <img src="/assets/images/gen-emoji/icons/fruitdrink.jpg" alt="" width="240" height="240" loading="lazy" decoding="async">
  <img src="/assets/images/gen-emoji/icons/gun.jpg" alt="" width="240" height="240" loading="lazy" decoding="async">
  <img src="/assets/images/gen-emoji/icons/hamberger.jpg" alt="" width="240" height="240" loading="lazy" decoding="async">
  <img src="/assets/images/gen-emoji/icons/hamberger2.jpg" alt="" width="240" height="240" loading="lazy" decoding="async">
  <img src="/assets/images/gen-emoji/icons/headphone.jpg" alt="" width="240" height="240" loading="lazy" decoding="async">
  <img src="/assets/images/gen-emoji/icons/heartbubble.jpg" alt="" width="240" height="240" loading="lazy" decoding="async">
  <img src="/assets/images/gen-emoji/icons/heartcandy.jpg" alt="" width="240" height="240" loading="lazy" decoding="async">
  <img src="/assets/images/gen-emoji/icons/hourglass.jpg" alt="" width="240" height="240" loading="lazy" decoding="async">
  <img src="/assets/images/gen-emoji/icons/letter.jpg" alt="" width="240" height="240" loading="lazy" decoding="async">
  <img src="/assets/images/gen-emoji/icons/lined.jpg" alt="" width="240" height="240" loading="lazy" decoding="async">
  <img src="/assets/images/gen-emoji/icons/lock.jpg" alt="" width="240" height="240" loading="lazy" decoding="async">
  <img src="/assets/images/gen-emoji/icons/meki.jpg" alt="" width="240" height="240" loading="lazy" decoding="async">
  <img src="/assets/images/gen-emoji/icons/minus-circle.jpg" alt="" width="240" height="240" loading="lazy" decoding="async">
  <img src="/assets/images/gen-emoji/icons/msbadge.jpg" alt="" width="240" height="240" loading="lazy" decoding="async">
  <img src="/assets/images/gen-emoji/icons/name.jpg" alt="" width="240" height="240" loading="lazy" decoding="async">
  <img src="/assets/images/gen-emoji/icons/party.jpg" alt="" width="240" height="240" loading="lazy" decoding="async">
  <img src="/assets/images/gen-emoji/icons/plus-circle.jpg" alt="" width="240" height="240" loading="lazy" decoding="async">
  <img src="/assets/images/gen-emoji/icons/potato.jpg" alt="" width="240" height="240" loading="lazy" decoding="async">
  <img src="/assets/images/gen-emoji/icons/ricebuger.jpg" alt="" width="240" height="240" loading="lazy" decoding="async">
  <img src="/assets/images/gen-emoji/icons/speaker.jpg" alt="" width="240" height="240" loading="lazy" decoding="async">
  <img src="/assets/images/gen-emoji/icons/star.jpg" alt="" width="240" height="240" loading="lazy" decoding="async">
  <img src="/assets/images/gen-emoji/icons/takeoutcoffee.jpg" alt="" width="240" height="240" loading="lazy" decoding="async">
  <img src="/assets/images/gen-emoji/icons/thumbs-up.jpg" alt="" width="240" height="240" loading="lazy" decoding="async">
  <img src="/assets/images/gen-emoji/icons/ticket.jpg" alt="" width="240" height="240" loading="lazy" decoding="async">
  <img src="/assets/images/gen-emoji/icons/weather-clear-night.jpg" alt="" width="240" height="240" loading="lazy" decoding="async">
  <img src="/assets/images/gen-emoji/icons/weather-mostly-cloudy.jpg" alt="" width="240" height="240" loading="lazy" decoding="async">
  <img src="/assets/images/gen-emoji/icons/weather-overcast.jpg" alt="" width="240" height="240" loading="lazy" decoding="async">
  <img src="/assets/images/gen-emoji/icons/weather-partly-cloudy-day.jpg" alt="" width="240" height="240" loading="lazy" decoding="async">
  <img src="/assets/images/gen-emoji/icons/weather-partly-cloudy-night.jpg" alt="" width="240" height="240" loading="lazy" decoding="async">
  <img src="/assets/images/gen-emoji/icons/weather-rain.jpg" alt="" width="240" height="240" loading="lazy" decoding="async">
  <img src="/assets/images/gen-emoji/icons/weather-shower.jpg" alt="" width="240" height="240" loading="lazy" decoding="async">
  <img src="/assets/images/gen-emoji/icons/weather-sun.jpg" alt="" width="240" height="240" loading="lazy" decoding="async">
  <img src="/assets/images/gen-emoji/icons/weather-thunderstorm.jpg" alt="" width="240" height="240" loading="lazy" decoding="async">
</div>
<figcaption>이 도구로 만들어 실제로 쓴 아이콘 52개입니다. 얼굴·음식·날씨·상태 표시처럼 성격이 다른 대상이 섞여 있는데도, 빛의 방향과 재질·단순화 정도가 같아 한 세트로 읽힙니다. 세트를 맞추는 일이 한 장을 잘 만드는 일보다 어려웠습니다.</figcaption>
</figure>

<div class="shots">
  <img src="/assets/images/gen-emoji/product-signup-complete.jpg" alt="가입 완료 화면. 분홍·흰색 줄무늬 폭죽에서 색종이가 터지는 3D 아이콘" style="height:360px;border:1px solid #e5e7eb;border-radius:8px;" loading="lazy">
  <img src="/assets/images/gen-emoji/product-error.jpg" alt="일시적인 오류 화면. 분홍색 원 안에 흰 느낌표가 있는 3D 아이콘" style="height:360px;border:1px solid #e5e7eb;border-radius:8px;" loading="lazy">
  <img src="/assets/images/gen-emoji/product-password-changed.jpg" alt="비밀번호 변경 완료 화면. 노란 몸체에 분홍 띠가 둘린 3D 자물쇠 아이콘" style="height:360px;border:1px solid #e5e7eb;border-radius:8px;" loading="lazy">
</div>

*개편한 프로덕트의 가입 완료·오류·비밀번호 변경 화면. 서로 다른 상황의 아이콘이지만 빛의 방향과 재질이 같고, 세 아이콘 모두 한 면 이상에 메이크스타 핑크가 들어갔습니다.*

---

## 판단이 필요했던 순간들

### 1. 사용자가 매번 정하지 않아도 되는 것을 숫자로 적은 것

“Fluent 3D 스타일로 만들어줘”는 지시가 아니라 기대입니다. 모델은 매번 다르게 해석합니다. 그래서 사용자가 프롬프트에 쓰지 않아도 지켜져야 할 조건을 정하고, 해석의 여지가 없도록 숫자와 규칙으로 적었습니다.

가장 먼저 정한 것은 정방형 캔버스 안에서 대상이 차지하는 비율이었습니다. 가로로 긴 햄버거와 세로로 긴 헤드셋을 나란히 놓아도 하나가 유난히 작아 보이지 않도록, 대상을 캔버스의 86~88%까지 채우게 했습니다. 이어서 여러 소재를 생성해 비교하면서 빛의 방향과 세기, 표면의 광택을 조정했습니다. 빛은 왼쪽 위에서 부드럽게 들어오고, 유리나 금속은 고유한 색과 반사를 남깁니다.

### 2. 이미지 한 장에서 무엇을 가져오고, 무엇을 버릴지 정한 것

첨부한 이미지를 그대로 넘기면 원본을 흉내 낸 결과가 나옵니다. 남의 사진이나 브랜드 이미지라면 그대로 문제가 됩니다. 반대로 너무 많이 버리면 사용자가 고른 대상이 무엇이었는지 사라집니다.

그래서 이미지를 먼저 분석해 대상의 형태와 방향, 주요 색만 읽고, 사진 속 배경이나 글자, 로고는 생성 단계로 넘기지 않습니다. 촛불이 꽂힌 케이크 사진이라면 케이크의 형태와 초의 위치는 살리고, 사진을 찍은 곳의 조명은 세트의 기준으로 바꿉니다. 참조는 “이런 형태와 색”까지이고, 그 너머는 복제입니다. 그 선을 사용자가 아니라 도구가 긋습니다.

![사진과 생성 결과를 나란히 놓은 예시. 대상의 특징을 남기고 공통 조명과 재질을 적용했습니다.](/assets/images/gen-emoji/before-after.jpg)

![풍선 사진, 평면 고양이 이모지, 별 모양 캐릭터, 음료 사진이 같은 규칙의 3D 아이콘으로 바뀐 예시](/assets/images/gen-emoji/complex-input.jpg)

사진이 없을 때를 위해 Fluent 3D 레퍼런스 200개에 형태·색·분위기 등의 라벨을 직접 달았습니다. 입력한 단어와 어울리는 후보를 찾아 최대 세 개를 참조로 전달합니다. 사용자가 매번 라이브러리를 뒤져 예시를 찾던 일을 도구로 옮긴 것입니다.

### 3. 마지막으로 더한 조건은 ‘한 면’이었습니다

구도와 조명, 재질을 여러 차례 맞춘 뒤 프롬프트에 한 줄을 더했습니다. **“1면 이상의 표면에 메이크스타의 대표 컬러를 포함할 것.”** 어느 부분을 얼마나 넓게 칠할지는 대상에 따라 달라지도록 열어두었습니다. 이 규칙은 기본으로 켜져 있고, 원래 색을 그대로 쓰고 싶을 때만 생성 화면에서 ‘포인트 컬러 제외’를 선택합니다. 규칙은 기본값이 지키고, 예외는 사람이 명시적으로 여는 쪽이 맞다고 봤습니다.

![최종 생성 결과. 하트, 케이크, 알림, 편지 봉투에 서로 다른 면적으로 적용된 메이크스타 핑크](/assets/images/gen-emoji/final.webp)

하트는 표면 전체가 메이크스타의 분홍색이고, 흰 봉투에는 봉인처럼 붙은 작은 하트에만 같은 색이 들어갔습니다. 케이크에서는 촛불의 노란색이 살아 있고 초와 받침에 분홍색이 보입니다. 알림 이모지에서는 흰 느낌표 뒤의 둥근 면이 그 역할을 합니다.

마지막 비교에서는 분홍색을 가장 넓게 쓴 하트와 가장 적게 쓴 봉투를 함께 봤습니다. 색이 차지하는 면적은 달라도 빛이 닿는 방향과 둥근 표면에 맺히는 광택이 이어졌습니다. 서로 다른 사물이 각각의 특징을 유지하면서도 같은 세트로 보였습니다. 레퍼런스 한 장으로 다음 이모지를 추가할 수 있겠다고 판단한 지점입니다.

### 4. 지금 어떤 규칙으로 생성하는지 화면에 띄운 것

생성 결과가 이상할 때 사용자는 자기 입력을 먼저 의심합니다. 하지만 원인이 프롬프트 규칙에 있는 경우도 많습니다. 규칙은 계속 고쳐지는데, 그 사실이 화면에 보이지 않으면 사용자는 같은 입력을 몇 번이고 다시 넣게 됩니다.

그래서 생성 화면 상단에 현재 렌더링 표준의 버전(`phase3-render-standard-v6-3`)과 쓰고 있는 모델을 늘 띄우고, 결과마다 어떤 버전에서 나왔는지 함께 남겼습니다. 결과를 비교할 때 입력이 달랐는지 규칙이 달랐는지 구분할 수 있고, 규칙을 고친 뒤 나아졌는지 나빠졌는지도 셀 수 있습니다.

---

## AI가 한 것 / 내가 한 것

**AI가 잘한 것.** 첨부 이미지 분석과 생성의 두 단계 파이프라인, 레퍼런스 검색과 캔버스 합성, API 키를 개인 키와 서버 키로 나누는 분기, 생성 화면. 모델을 하나 더 붙일 때도 기존 경로를 건드리지 않고 갈래만 늘려줬습니다.

**넘길 수 없었던 것.** 렌더링 표준입니다. 대상이 캔버스의 86~88%를 채운다는 숫자도, 브랜드 색을 ‘한 면 이상’에 넣는다는 규칙도 모델이 알려주지 않습니다. 초기 결과와 레퍼런스를 나란히 놓고 이 세트가 공유하는 것이 무엇인지 뽑아낸 다음, 모델이 알아들을 문장으로 옮기는 일입니다.

디자이너가 하던 스타일 가이드 작성과 같은 작업이고, 독자가 사람에서 모델로 바뀌었을 뿐입니다. 레퍼런스 라벨링도 마찬가지입니다. AI에게 라벨을 달아 달라고 하면 달아주지만, 형태·색·분위기 중 무엇을 검색 축으로 삼을지는 이 도구를 어디에 쓸지 아는 사람이 먼저 정해야 했습니다.

---

## 회고

### 잘된 점

- **규칙을 숫자로 적은 것.** “여백을 넉넉히” 같은 표현을 빼자 결과가 흔들리는 폭이 줄었습니다.
- **브랜드 색을 기본값으로 둔 것.** 사람이 매번 켜지 않아도 세트의 일관성이 유지됩니다.
- **규칙의 버전을 노출한 것.** 결과가 이상할 때 입력과 규칙 중 어느 쪽을 고칠지 바로 판단할 수 있습니다.

### 개선할 점

- 생성 모델이 업데이트될 때마다 같은 규칙으로도 결과가 조금씩 달라집니다. 렌더링 표준은 한 번 정하고 끝나는 문서가 아니라, 모델이 바뀔 때마다 다시 맞춰야 하는 기준입니다.

---

<details markdown="1">
<summary><b>기술 상세</b> — 스택 · 키 라우팅 · 렌더링 표준 · 레퍼런스</summary>

생성 모델은 업데이트에 따라 바뀌고, 그때마다 렌더링 표준을 조금씩 다시 맞춥니다. 아래 모델과 버전은 2026년 8월 기준입니다.

## 기술 스택

| 항목 | 선택 | 이유 |
| --- | --- | --- |
| 프레임워크 | Next.js (바닐라 프로토타입에서 이관) | 정적 배포와 서버 경로를 함께 지원 |
| 서버 | `/api/generate` 프록시 | 개인 키가 없을 때만 사용 |
| 생성 | Gemini `gemini-3.1-flash-image` / OpenAI `dall-e-3` | 같은 렌더링 표준을 양쪽에 적용 |
| 분석 | Gemini 동일 모델 / OpenAI GPT-4o vision | 첨부 이미지 2단계 분석 |
| 저장 | `localStorage` + `data/history.json` | 브라우저 라이브러리 + 서버 동기화 |
| 배포 | Vercel | — |

## 키 라우팅

```
생성 요청
   │
   ├── provider = openai          → 브라우저가 OpenAI 직접 호출 (개인 키, localStorage)
   │
   ├── 개인 Gemini 키 있음         → 브라우저가 Google 직접 호출 (개인 키, localStorage)
   │
   └── 개인 키 없음               → /api/generate 로 요청
                                    서버가 내장 키를 붙여 대신 호출
                                    (키는 브라우저에 내려가지 않음)
```

서버 내장 키는 사용자에게 보이지 않을 뿐, 서버에 접근할 수 있는 사람은 누구나 쓸 수 있습니다. 공개 배포에는 인증과 사용량 제한이 따로 필요합니다.

## 렌더링 표준 `phase3-render-standard-v6-3`

| 항목 | 규칙 |
| --- | --- |
| 조명 | 좌상단에서 오는 부드럽고 넓은 키 라이트 |
| 바디 | 위가 밝고 아래로 진해지는 세로 그라디언트 |
| 색 | 명도 ~0.82–0.92 · 채도 ~0.5–0.7 · 주요 색 2–3개 |
| 재질 예외 | 중성·금속·유리·흰색은 본래 톤 유지 |
| 브랜드 색 | 1면 이상의 표면에 메이크스타 대표 컬러 (‘포인트 컬러 제외’로 끌 수 있음) |
| 외곽선 | 없음 |
| 시점 | 정면에서 살짝 튼 3/4 |
| 캔버스 | 1:1, 피사체가 86–88% |
| 배경 | 흰색 단색, 드리운 그림자 없음 |

## 레퍼런스 세트

Microsoft Fluent Emoji 3D PNG 200개를 39개 카테고리(얼굴 32 · 제스처 13 · 자연 11 · 동물 11 · 커머스 10 …)로 라벨링했습니다. 키워드 · 카테고리 · 형태 · 무드 · 색 · 표시 라벨로 검색하고, 매칭된 자산은 최대 3개까지 캔버스에 합성해 참조로 넘깁니다.

## 첨부 이미지 2단계 분석

```
[1] 분석      추출: 형태·범주 / 포즈·방향·구도 / 주요 색 팔레트
              제외: 사진 디테일 · 배경 · 텍스트 · 로고 · 브랜드 마크
       │
       ▼
[2] 생성      분석 결과를 최종 프롬프트에 덧붙여 생성
```

첨부 원본은 저장하지 않고 파일명 · MIME 타입 · 크기 같은 메타데이터만 남깁니다.

</details>
