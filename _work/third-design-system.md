---
layout: project
title: 새 기능을 디자인 없이 출시할 수 있게 한 디자인 시스템
company: 삼분의일
period: 2022–2024
role: 기획, 토큰, 컴포넌트 제작 (디자인 1명, 프론트엔드 1명)
order: 5
card_year: "2022~2024"
cover: /assets/work/third-ds-cover.png
cover_alt: 회색 팔레트, 버튼, 토글, 체크박스, 시맨틱 토큰을 담은 삼분의일 디자인 시스템 요소
show_card_description: true
description: 디자이너 한 명이 병목이던 팀에 토큰과 재사용 컴포넌트를 만들어, 일부 신규 기능은 별도 디자인 없이 개발 정책 문서만으로 출시할 수 있게 했습니다.
tags: ["정책 기획", "디자인 시스템"]
tint: lilac
tldr:
  - "기능을 더할 때마다 새 UI를 정의하고 구현하느라 늦어지던 출시."
  - "디자이너 1명, 프론트엔드 1명. 2층 디자인 토큰, 코드 props와 같은 이름의 컴포넌트, Figma 라이브러리와 Storybook 문서."
  - "일부 신규 기능의 디자인 소요 0일. 어드민 입고 요청과 체험관 예약 화면을 컴포넌트 조합만으로 출시. 온라인 체험관 리뉴얼 6주."
---

삼분의일 디자인 시스템은 삼분의일의 앱, 웹, 어드민에 공통으로 쓰는 토큰과 컴포넌트, 문서입니다. 2022년부터 2024년까지 디자이너 1명과 프론트엔드 개발자 1명이 만들었습니다. 이 시스템을 쓰면서 일부 신규 기능은 별도 디자인 없이 개발 정책 문서만으로 출시했습니다.

<dl class="td-role">
  <dt>팀 구성</dt><dd><span>디자인 1명</span><span>프론트엔드 1명</span></dd>
  <dt>역할 및 기여도</dt><dd class="list"><span>디자인 시스템 기획 문서 제작 및 배포</span><span>UI 컴포넌트 제작</span><span>전체 디자인 요소 토큰화</span></dd>
  <dt>도구</dt><dd><span>Figma</span><span>Confluence</span><span>Storybook</span></dd>
</dl>

{% include figure.html src="/assets/work/third-ds/library.png" alt="Figma 라이브러리 [ARGOS] Design Priciples의 Toggle 문서 페이지와 Tokens Studio 토큰 패널" caption="Figma 라이브러리. 페이지마다 컴포넌트 설명과 라이트, 다크 예시를 두고, 토큰은 Tokens Studio로 관리했습니다." width="text" zoom=true iw=2436 ih=2436 %}

## 기능을 더할 때마다 늦어지던 출시

삼분의일 개발팀은 기능을 자주 더하고 고쳤습니다. 그때마다 디자이너가 새 UI를 정의하고 개발자가 새로 구현해야 했습니다. 디자이너가 한 명이라 디자인이 나올 때까지 개발이 기다리는 일도 많았습니다. 자주 쓰는 UI를 토큰과 컴포넌트로 만들어 두면 이 반복을 줄일 수 있다고 봤습니다.

<figure class="wide-figure ds-demo">
  <iframe src="{{ '/assets/work/third-ds/problem.html' | relative_url }}" title="디자인 시스템 도입 전후 비교" loading="lazy" style="width:100%;height:420px;border:0;display:block"></iframe>
  <figcaption>역할을 고르거나 카드에 마우스를 올리면, 같은 역할의 도입 전과 후가 짝지어 보입니다.</figcaption>
</figure>

## 기초부터 단계적으로

시작했을 때는 이미 여러 프로젝트가 진행 중이라 한 번에 모두 적용할 수 없었습니다. 그래서 색상, 크기, 간격, 글꼴 같은 기초 요소를 먼저 정하고, 그 위에서 자주 쓰는 컴포넌트부터 만들었습니다. 만든 컴포넌트는 Figma 라이브러리로 먼저 배포해 앱과 웹 개발자와 공유하고, 진행 중인 디자인에 차례로 적용했습니다. 상세 정책은 Confluence와 Storybook 문서로 배포했습니다.

<figure class="wide-figure ds-demo">
  <iframe src="{{ '/assets/work/third-ds/process.html' | relative_url }}" title="디자인 시스템 적용 프로세스" loading="lazy" style="width:100%;height:520px;border:0;display:block"></iframe>
  <figcaption>단계를 누르면 그 단계에서 한 일이 보입니다. 파란 구간을 누르면 개발이 지연됐던 병목이 보입니다.</figcaption>
</figure>

진행해 보니 문서를 고치고 프로젝트에 적용하는 시점마다 개발이 늦어졌습니다. 컴포넌트를 만들고 배포하고 문서로 정리하는 동안 구현이 디자인 속도를 따라오지 못했습니다. 문서와 디자인 파일만 주고받아서는 부족했고, 개발자와 같이 앉아 맞춰 보는 시간을 따로 잡았습니다.

## 디자인 토큰

디자인 토큰은 색상, 크기, 간격, 글꼴 같은 가장 작은 디자인 요소를 변수로 담은 데이터입니다. 토큰을 만들기 전에 이름과 위계 규칙부터 정했습니다. 그리고 Base 토큰과 Semantic 토큰 두 층으로 나눠 Base 토큰 값만 바꾸면 전체 색이 함께 바뀌게 했습니다.

Semantic 토큰은 색이 쓰이는 UI 요소를 기준으로 이름을 붙였습니다. 디자이너와 개발자 모두 이름만 보고 어디에 쓰는 색인지 알 수 있게 하기 위해서입니다. 이 규칙은 외부 파트너사 디자이너와 일할 때도 그대로 썼습니다.

<figure class="wide-figure ds-demo">
  <iframe src="{{ '/assets/work/third-ds/token.html' | relative_url }}" title="Raw value에서 코드까지 이어지는 디자인 토큰 흐름" loading="lazy" style="width:100%;height:420px;border:0;display:block"></iframe>
  <figcaption>red.40의 값을 바꿔 보세요. Raw value 하나가 Semantic 토큰을 거쳐 컴포넌트와 Figma, 코드, CSS까지 한 번에 바뀝니다.</figcaption>
</figure>

## 컬러 팔레트와 아이콘

컬러와 아이콘은 설계 단계부터 웹 접근성 기준(WCAG)에 맞췄습니다. 아이콘은 외부 라이브러리를 쓰지 않고 필요한 기능을 모두 표현할 수 있는 세트로 직접 그렸습니다.

<div class="td-pair">
{% include figure.html src="/assets/work/third-ds/palette.png" alt="회색 단계별 HEX, RGB, HSL 값과 WCAG 대비 등급(AA, AAA)을 표시한 컬러 팔레트" caption="웹 접근성 기준에 맞춘 컬러 팔레트. 라이트와 다크 모드의 시각적 위계를 나타내는 색 번호가 서로 대칭되도록 HSL로 설계했습니다. 개발자는 색상 샘플이나 코드 없이 번호만으로 쓸 색을 알 수 있습니다." width="text" zoom=true iw=1676 ih=1118 %}
{% include figure.html src="/assets/work/third-ds/icons.png" alt="화살표, 종, 스마일 아이콘의 그리드와 키라인, 그리고 아이콘 세트 일부" caption="일관된 아이콘 세트. 크기와 선 두께를 통일해 삼분의일만의 아이콘 세트를 만들었고, 삼분의일 디자인 산출물 전반에 쓰였습니다." width="text" zoom=true iw=1677 ih=1118 %}
</div>

팔레트에는 단계마다 흰 글자를 올렸을 때의 대비 등급을 함께 적었습니다. 회색 40(#5B6471) 위의 흰 글자는 6.0:1로 AA, 회색 30(#444B55) 위의 흰 글자는 8.8:1로 AAA입니다. 색을 고를 때 어떤 글자색을 올려도 되는지 바로 확인할 수 있습니다.

아이콘은 모두 24픽셀 아트보드 안에 그렸고 모서리와 기준점을 픽셀 그리드에 맞췄습니다. 기준점이 픽셀 사이에 걸치면 선이 두 픽셀로 나뉘어 흐리게 보이기 때문입니다.

<figure class="wide-figure ds-demo">
  <iframe src="{{ '/assets/work/third-ds/icongrid.html' | relative_url }}" title="픽셀 그리드에 맞추기 전과 후의 아이콘 렌더링" loading="lazy" style="width:100%;height:440px;border:0;display:block"></iframe>
  <figcaption>그리드 맞춤 전과 후를 바꿔 보세요. 기준점이 픽셀 사이에 걸치면 선이 두 픽셀로 나뉘어 회색으로 번집니다.</figcaption>
</figure>

## 코드와 같은 이름의 컴포넌트

컴포넌트마다 기능과 속성 옵션을 정하고 문서로 남겼습니다. Figma 컴포넌트의 상태는 `isSelected`, `isDisabled`처럼 프론트엔드 코드의 props와 같은 이름과 형태로 만들었습니다. 디자이너가 Figma에서 고른 속성이 그대로 코드가 되므로 화면을 설명하는 말을 다시 옮길 필요가 없었습니다.

<figure class="wide-figure ds-demo">
  <iframe src="{{ '/assets/work/third-ds/props.html' | relative_url }}" title="Figma 컴포넌트 속성과 같은 이름의 React props" loading="lazy" style="width:100%;height:440px;border:0;display:block"></iframe>
  <figcaption>왼쪽 Figma 속성을 바꾸면 버튼과 코드가 함께 바뀝니다. 기본값과 다른 속성만 코드에 남습니다.</figcaption>
</figure>

{% include figure.html src="/assets/work/third-ds/components.png" alt="버튼, 텍스트 입력, 라디오, 체크박스, 토글, 날짜 선택, 리스트, 슬라이더, 토스트, 시간 선택, 다이얼로그 컴포넌트 모음" caption="버튼부터 다이얼로그까지, 상태와 속성 옵션을 함께 정의한 컴포넌트" width="wide" zoom=true iw=3264 ih=1301 %}

## 결과

<div class="td-stats">
  <div><strong>0일</strong><b>신규 기능을 위한 디자인 소요 시간</b><p>배포된 재사용 컴포넌트를 쓰면 ‘개발 정책’ 문서만으로 신규 기능을 개발하고 릴리즈할 수 있었습니다.</p></div>
  <div><strong>6주</strong><b>신규 브랜드와 커머스 사이트 리뉴얼</b><p>이 시스템을 바탕으로 <a href="{{ '/work/third-online-showroom/' | relative_url }}">삼분의일 온라인 체험관 리뉴얼</a>을 6주 만에 사용자 출시까지 마쳤습니다.</p></div>
</div>

삼분의일 어드민의 입고 요청, 체험관 예약 관리, 예약 상세 화면은 따로 디자인하지 않고 컴포넌트를 조합해 만들었습니다.

{% include figure.html src="/assets/work/third-ds/admin.jpg" alt="삼분의일 어드민의 입고요청 표, 강남체험관 예약관리 달력, 예약 상세(Booking) 화면이 겹쳐 있는 모습" caption="별도 디자인 없이 컴포넌트와 개발 정책 문서만으로 만든 어드민 화면" width="text" zoom=true iw=3267 ih=2766 %}

디자이너와 개발자가 토큰과 컴포넌트를 같은 이름으로 부르게 되면서 화면을 설명하고 확인하는 대화도 줄었습니다. 컴포넌트 문서에는 쓰임과 상태, 작성자, 마지막 수정일을 함께 적어 변경 이력을 관리했습니다.

{% include figure.html src="/assets/work/third-ds/docs.jpg" alt="Button, Checkbox, Toggle, Text Input, Dialog 컴포넌트 문서 페이지. 각 페이지에 설명, 작성자, 수정일, 라이트, 다크 예시가 있습니다" caption="컴포넌트마다 쓰임과 상태를 적은 디자인 시스템 문서. 작성자와 마지막 수정일로 히스토리를 관리했습니다." width="text" zoom=true iw=3237 ih=2883 %}

<script>
addEventListener('message', e => {
  const h = e.data && e.data.dsHeight;
  if (h) document.querySelectorAll('.ds-demo iframe').forEach(f => { if (f.contentWindow === e.source) f.style.height = h + 'px'; });
});
</script>
