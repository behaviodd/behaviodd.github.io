---
title: Emoji Studio, 레퍼런스 한 장으로 같은 스타일의 3D 이모지 만들기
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

> 바이브 코딩 시리즈 7편 중 5편

이미지나 키워드를 넣으면 기존 세트에 추가할 수 있는 3D 이모지를 만드는 도구입니다. 한 개를 잘 만드는 것보다 여러 개를 같은 스타일로 계속 만드는 것을 목표로 했습니다. [Emoji Studio 생성기](https://gen-emoji-tawny.vercel.app/#generator)

## 만든 이유

처음 생성한 웃는 얼굴과 햄버거, 헤드셋을 나란히 놓고 비교했습니다. 웃는 얼굴은 노란 표면의 왼쪽 위가 넓게 밝았고, 햄버거는 참깨와 패티의 굴곡까지 세밀했습니다. 헤드셋은 분홍색 밴드를 따라 광택이 길게 들어갔습니다. 하나씩 보면 무엇을 그렸는지 분명했지만 같은 크기로 놓으니 여백과 빛의 방향, 디테일의 양이 서로 달랐습니다. 한 세트로 쓰기는 어려웠습니다.

![초기 생성 결과. 노란 웃는 얼굴, 햄버거, 분홍색 헤드셋의 여백과 표면 광택 비교](/assets/images/gen-emoji/initial.webp)

같은 프롬프트를 넣어도 조명과 채도가 매번 달라집니다. 아이콘을 하나 더 만들 때마다 조명과 재질을 다시 설명해야 한다면 스타일을 맞추는 일은 계속 사람이 해야 합니다. 그래서 레퍼런스 이미지 한 장을 넣으면 기존 세트에 맞는 이모지가 나오도록 만들기로 했습니다. 스타일 규칙은 도구에 넣고, 사용자는 무엇을 만들지만 고르는 방식입니다.

## 쓰는 방법

주 입력은 이미지입니다. 사진, 캐릭터, 평면 이모지처럼 복잡한 이미지도 형태를 단순하게 줄여 3D 아이콘으로 만듭니다. 사진이 없으면 키워드로 만듭니다. 라벨을 단 레퍼런스에서 키워드와 맞는 예시를 찾아 스타일 참고로 넘기고, 사용자는 화면에서 그 예시를 뺄 수 있습니다. 메이크스타 브랜드 색은 기본으로 들어가고, 원래 색을 유지하고 싶을 때만 ‘포인트 컬러 제외’를 고릅니다.

![Emoji Studio 생성 화면. 이미지 첨부, 선택 키워드, 제외할 수 있는 스타일 레퍼런스 세 개, 포인트 컬러 제외 옵션과 상단의 렌더링 표준 버전 표시](/assets/images/gen-emoji/hero.jpg)

## 실제로 쓴 곳

업무에서 프로덕트를 개편하면서 아이콘을 3D로 바꿀 때 이 도구를 썼습니다. 여러 아이콘을 따로 만들어도 한 세트로 보여야 했습니다.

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
<figcaption>이 도구로 만들어 실제로 쓴 아이콘 중 대표 열두 개입니다. 이벤트, 음식, 동물, 감정, 날씨, 상태 표시처럼 대상이 달라도 빛의 방향과 재질, 단순화 정도가 같습니다.</figcaption>
</figure>

<div class="shots">
  <img src="/assets/images/gen-emoji/product-signup-complete.jpg" alt="가입 완료 화면. 분홍색과 흰색 줄무늬 폭죽에서 색종이가 터지는 3D 아이콘" style="height:360px;border:1px solid #e5e7eb;border-radius:8px;" loading="lazy">
  <img src="/assets/images/gen-emoji/product-error.jpg" alt="일시적인 오류 화면. 분홍색 원 안에 흰 느낌표가 있는 3D 아이콘" style="height:360px;border:1px solid #e5e7eb;border-radius:8px;" loading="lazy">
  <img src="/assets/images/gen-emoji/product-password-changed.jpg" alt="비밀번호 변경 완료 화면. 노란 몸체에 분홍 띠가 둘린 3D 자물쇠 아이콘" style="height:360px;border:1px solid #e5e7eb;border-radius:8px;" loading="lazy">
</div>

*개편한 프로덕트의 가입 완료, 오류, 비밀번호 변경 화면입니다. 세 아이콘 모두 빛의 방향과 재질이 같고 한 면 이상에 메이크스타 핑크가 들어갔습니다.*

## 사내에 공개한 뒤 받은 피드백

MVP를 사내 디자인센터 채널에 공개하고 API 키 발급 방법과 사용법을 올렸습니다. 저는 레퍼런스 이미지를 넣어 세트에 맞는 아이콘을 만드는 용도를 예상했습니다. 돌아온 피드백에는 제가 시험해 보지 않은 입력이 있었습니다.

- 제품 스쿼드의 한 분은 해상도가 낮은 참고 사진을 넣어 보고 이런 사진도 잘 바뀐다고 알려 주셨습니다. 저는 깨끗한 레퍼런스만 넣어 보고 있었습니다.
- 디자인팀의 한 분은 일부가 잘린 이미지를 넣어 보고 잘린 부분까지 채워진다고 알려 주셨습니다. 이미지 없이 키워드만 넣는 방법도 함께 확인해 주셨습니다.

{% include figure.html src="/assets/images/gen-emoji/slack-post.jpg" alt="사내 채널에 올린 공개 글. 도구 소개와 사용 방법 세 단계, 7월까지의 P1 계획, 그리고 이 도구로 만든 이모지 여섯 장이 첨부돼 있습니다." caption="제가 올린 공개 글입니다. 회사 계정 키에는 호출 상한이 있어서 개인 API 키를 넣는 방법을 먼저 적었습니다. 이름과 채널명은 흐리게 처리했습니다." iw=1261 ih=952 %}

{% include figure.html src="/assets/images/gen-emoji/slack-replies.jpg" alt="공개 글에 달린 댓글 네 개. 곰 사진을 3D 곰 이모지로 바꾼 결과와, 일부가 잘린 캐릭터 이미지를 넣어 얼굴을 완성한 결과 두 장이 첨부돼 있습니다." caption="공개 글에 달린 댓글입니다. 가운데 두 개는 제가 시험해 보지 않은 입력인 화질이 낮은 곰 사진과 일부가 잘린 캐릭터 이미지입니다. 마지막 댓글은 다음 날 API 키가 회수되었다는 내용입니다." width="text" iw=924 ih=1175 %}

공개 다음 날 회사 계정으로 발급한 API 키는 회수되었습니다. 호출 상한이 있어서 여러 사람이 함께 쓰기에는 맞지 않았습니다. 공개 글에 개인 키를 넣는 방법을 함께 적어 두었기 때문에 그 뒤에도 개인 키로 계속 쓸 수 있었습니다.

## 레퍼런스 200개 라벨링

사진 없이 키워드만 넣어도 세트에 맞는 결과가 나오려면 입력한 단어로 참고할 레퍼런스를 찾을 수 있어야 했습니다. 그래서 Fluent 3D 레퍼런스 200개에 직접 라벨을 달았습니다.

샘플 한 건의 필드부터 정했습니다. `id`, `label`, `category`, `keywords`, `colors`는 필수이고 `shape`와 `mood`는 권장입니다.

{% include figure.html src="/assets/images/gen-emoji/sheet-dataset.jpg" alt="레퍼런스 데이터셋 시트. id, label, category, shape, mood, colors, keywords, src, sourcePath 아홉 개 열에 200행이 채워져 있습니다." caption="레퍼런스 데이터셋 시트의 앞 18행입니다. 열마다 검색 기준이 됩니다. keywords에는 영문과 한글 별칭을 함께 넣었습니다." iw=1568 ih=575 %}

검색 기준은 카테고리, 키워드, 형태, 무드, 색 다섯 가지로 나눴습니다. 같은 대상도 사람마다 찾는 말이 다르기 때문입니다. "메달"로 찾는 사람도 있고 "1등"이나 "금색 둥근 것"으로 찾는 사람도 있습니다. 키워드에 한글 별칭을 함께 넣은 것도 같은 이유입니다.

카테고리는 39개입니다. 얼굴 32개, 제스처 13개, 자연 11개, 동물 11개, 커머스 10개, 음식 9개, 이벤트 8개, 미디어 8개, 감정 7개, 팬덤 7개, 금융 6개, 성취 6개 순으로 많습니다. 커머스와 팬덤을 따로 둔 것은 이 도구를 K-POP 커머스에서 쓰기 때문입니다.

세트가 함께 지켜야 할 시각 조건은 표로 정했습니다. 조명, 색, 정반사, 형태, 프레이밍, 배경 여섯 묶음에 17개 항목이고 현재 버전은 `phase3-render-standard-v6-3`입니다.

{% include figure.html src="/assets/images/gen-emoji/sheet-render-standard.jpg" alt="렌더링 표준 시트. 조명, 색 표면, 정반사, 형태 외곽선, 프레이밍, 배경 여섯 묶음에 열일곱 개 기준이 적혀 있습니다." caption="렌더링 표준 시트입니다. “여백을 넉넉히” 같은 말 대신 명도 0.82~0.92, 캔버스의 86~88%처럼 숫자로 적었습니다." iw=1568 ih=545 %}

에셋 한 건을 만들 때 확인할 순서도 정했습니다. 참조 이미지 확보, 메타 필드 작성, 프롬프트 버전 고정, 생성, 렌더링 표준 확인, 배경과 크기와 포맷 확인, good/hold/reject 분류, 출처와 라이선스 기록 순입니다. 다른 사람이 같은 기준으로 이어서 만들 수 있게 하기 위해서입니다.

## 프롬프트 구성

사용자가 화면에서 고르는 것은 키워드, 이미지, 이모지 유형, 품질 프리셋, 포인트 컬러 제외 여부입니다. 도구는 이 선택을 영문 프롬프트 하나로 묶어 모델에 넘깁니다. 프롬프트는 아홉 블록으로 나뉘고 대부분은 사용자의 선택과 관계없이 고정입니다.

<figure class="wide-figure ds-table">
  <div class="scroll"><table><colgroup><col style="width:24%"><col style="width:42%"><col style="width:34%"></colgroup><thead><tr><th>블록</th><th>담은 내용</th><th>누가 정하나</th></tr></thead><tbody><tr><td><code>Task</code></td><td>무엇을 만들지 한 줄로</td><td>키워드와 이미지 유무에 따라 문장이 바뀜</td></tr><tr><td><code>Output format</code></td><td>정사각 이미지 한 장, 글자, 워터마크, 목업 없음</td><td>고정</td></tr><tr><td><code>Subject specification</code></td><td>이모지 유형과 품질 프리셋</td><td>사용자 선택(유형 6종, 프리셋 4종)</td></tr><tr><td><code>Style direction</code></td><td>하나의 대상, 큰 실루엣, 2~3색</td><td>고정</td></tr><tr><td><code>Rendering standard</code></td><td>조명, 색, 광택, 외곽선, 프레이밍, 배경</td><td>고정(렌더링 표준 시트와 같은 숫자)</td></tr><tr><td><code>Brand accent color</code></td><td>한 면 이상에 메이크스타 핑크</td><td>기본으로 들어감, ‘포인트 컬러 제외’를 고르면 빠짐</td></tr><tr><td><code>Reference image handling</code></td><td>이미지에서 가져올 것과 버릴 것</td><td>이미지를 첨부했을 때만 들어감</td></tr><tr><td><code>Negative constraints</code></td><td>실사, 일러스트, 화면, 장면, 여러 개 금지</td><td>고정</td></tr><tr><td><code>Final quality target</code></td><td>“한 세트의 앱 이모지처럼”</td><td>고정</td></tr></tbody></table></div>
  <figcaption>생성 프롬프트의 아홉 블록. 사용자의 선택으로 달라지는 곳은 유형과 프리셋, 핑크 규칙, 이미지 블록 세 곳입니다.</figcaption>
</figure>

선택에 따라 바뀌는 블록은 미리 써 둔 문장으로 통째로 바뀝니다. 유형은 Basic, Cute, Event/Gift, Finance/Reward, Profile, App Icon 여섯 가지이고 유형마다 방향을 한 줄로 적었습니다. 예를 들어 App Icon은 “작고 가운데 모인 심볼, 분명한 실루엣, 작은 장식 없음”입니다. 프리셋은 Simple, Cute, Icon, Reward 네 가지로 디테일을 어디까지 허용할지 정합니다. 기본값인 Simple은 “한 개의 대상, 최소한의 디테일, 2~3색”이고 Reward만 축하 요소 하나를 허용합니다.

사용자가 문장을 직접 쓰지 않게 한 것은 초기 결과에서 본 문제 때문입니다. 문장이 달라지면 결과도 달라집니다. 그래서 선택지는 이름으로만 보여 주고, 각 이름에 해당하는 문장은 도구에 고정했습니다.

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

## 숫자로 정한 크기와 조명

“Fluent 3D 스타일로 만들어 줘”라고 쓰면 모델은 매번 다르게 해석합니다. 그래서 사용자가 쓰지 않아도 지켜야 할 조건을 숫자와 규칙으로 적었습니다.

먼저 정한 것은 정사각 캔버스 안에서 대상이 차지하는 비율입니다. 가로로 긴 햄버거와 세로로 긴 헤드셋을 나란히 놓아도 크기가 비슷해 보이도록 대상이 캔버스의 86~88%를 채우게 했습니다. 그다음 여러 소재를 생성해 비교하면서 빛의 방향과 세기, 표면 광택을 조정했습니다. 빛은 왼쪽 위에서 부드럽게 들어오고, 유리와 금속은 자기 색과 반사를 유지합니다.

## 이미지에서 가져올 것과 뺄 것

첨부한 이미지를 그대로 넘기면 원본을 따라 그린 결과가 나옵니다. 다른 사람의 사진이나 브랜드 이미지라면 문제가 됩니다. 반대로 너무 많이 빼면 사용자가 무엇을 넣었는지 알아볼 수 없습니다.

그래서 이미지를 먼저 분석해 대상의 형태와 방향, 주요 색만 가져오고 배경과 글자, 로고는 생성 단계로 넘기지 않습니다. 촛불이 꽂힌 케이크 사진이라면 케이크 모양과 초의 위치는 유지하고, 조명은 세트 기준으로 바꿉니다.

<figure class="fig pairs">
<ul class="pairs-list">
  <li><img src="/assets/images/gen-emoji/pairs/in-hourglass.jpg" alt="회색 배경에서 찍은 모래시계 사진" loading="lazy"><span class="pairs-arrow" aria-hidden="true">→</span><img src="/assets/images/gen-emoji/pairs/out-hourglass.jpg" alt="흰 배경의 3D 모래시계 이모지" loading="lazy"></li>
  <li><img src="/assets/images/gen-emoji/pairs/in-burger.jpg" alt="나무 도마 위의 햄버거 사진" loading="lazy"><span class="pairs-arrow" aria-hidden="true">→</span><img src="/assets/images/gen-emoji/pairs/out-burger.jpg" alt="흰 배경의 3D 햄버거 이모지" loading="lazy"></li>
  <li><img src="/assets/images/gen-emoji/pairs/in-fries.jpg" alt="맥도날드 로고가 찍힌 감자튀김 포장 사진" loading="lazy"><span class="pairs-arrow" aria-hidden="true">→</span><img src="/assets/images/gen-emoji/pairs/out-fries.jpg" alt="로고가 사라진 3D 감자튀김 이모지" loading="lazy"></li>
</ul>
<figcaption>사진에서 형태와 주요 색만 가져옵니다. 촬영한 곳의 배경과 조명, 포장지의 로고는 생성 단계로 넘기지 않습니다. 오른쪽은 모두 같은 조명과 재질로 다시 만든 결과입니다.</figcaption>
</figure>

<figure class="fig pairs">
<ul class="pairs-list">
  <li><img src="/assets/images/gen-emoji/pairs/in-balloon.jpg" alt="HAPPY BIRTHDAY 글자가 적힌 풍선 카드 이미지" loading="lazy"><span class="pairs-arrow" aria-hidden="true">→</span><img src="/assets/images/gen-emoji/pairs/out-balloon.jpg" alt="글자 없이 풍선 다발만 남은 3D 이모지" loading="lazy"></li>
  <li><img src="/assets/images/gen-emoji/pairs/in-drinks.jpg" alt="야외 테이블에 놓인 음료 세 잔 사진" loading="lazy"><span class="pairs-arrow" aria-hidden="true">→</span><img src="/assets/images/gen-emoji/pairs/out-drinks.jpg" alt="한 잔으로 단순화된 3D 음료 이모지" loading="lazy"></li>
</ul>
<figcaption>복잡한 구성은 하나의 대상으로 줄입니다. 카드의 글자는 빼고 풍선만 남겼고, 음료 세 잔은 한 잔으로 만들었습니다.</figcaption>
</figure>

사진이 없을 때는 라벨을 단 레퍼런스 200개에서 입력한 단어와 맞는 후보를 최대 세 개까지 찾아 참고로 넘깁니다. 사용자가 라이브러리에서 직접 예시를 찾던 일을 도구가 대신합니다.

## 브랜드 색 규칙

구도와 조명, 재질을 여러 번 맞춘 뒤 프롬프트에 “1면 이상의 표면에 메이크스타의 대표 컬러를 포함할 것”이라는 조건을 넣었습니다. 어느 부분을 얼마나 칠할지는 대상에 따라 정해지도록 열어 두었습니다. 이 조건은 기본으로 켜져 있고, 원래 색을 그대로 쓰고 싶을 때만 생성 화면에서 ‘포인트 컬러 제외’를 고릅니다. ‘포인트 컬러 제외’를 고르면 아래 블록만 빠지고 나머지는 그대로입니다.

```text
Brand accent color
- include Makestar's signature pink on at least one surface of the subject
- decide which surface and how much area from the subject itself
- keep the colors that identify the subject in their own tone;
  add the pink, do not recolor the whole subject
```

![최종 생성 결과. 하트, 케이크, 알림, 편지 봉투에 서로 다른 면적으로 적용된 메이크스타 핑크](/assets/images/gen-emoji/final.webp)

하트는 표면 전체가 분홍색이고, 흰 봉투는 봉인 자리에 붙은 작은 하트에만 같은 색이 들어갔습니다. 케이크는 촛불의 노란색을 유지하고 초와 받침에 분홍색이 들어갔습니다. 알림 이모지는 흰 느낌표 뒤의 둥근 면이 분홍색입니다.

분홍색 면적이 가장 넓은 하트와 가장 좁은 봉투를 함께 놓고 비교했습니다. 색 면적은 달라도 빛의 방향과 둥근 표면의 광택이 같았습니다. 이 결과를 보고 레퍼런스 한 장으로 다음 이모지를 추가할 수 있다고 판단했습니다.

## 화면에 표시한 규칙 버전

생성 결과가 이상하면 사용자는 자기 입력부터 의심합니다. 원인이 프롬프트 규칙에 있을 때도 있습니다. 규칙은 계속 바뀝니다. 바뀐 사실이 화면에 보이지 않으면 사용자는 같은 입력을 여러 번 다시 넣게 됩니다.

그래서 생성 화면 위쪽에 현재 렌더링 표준 버전(`phase3-render-standard-v6-3`)과 사용 중인 모델을 항상 표시하고, 결과마다 어떤 버전으로 만들었는지 함께 기록했습니다. 결과를 비교할 때 입력이 달랐는지 규칙이 달랐는지 구분할 수 있고, 규칙을 고친 뒤 결과가 나아졌는지도 확인할 수 있습니다.
