---
layout: project
title: 새 기능을 디자인 없이 출시할 수 있게 한 디자인 시스템
company: 삼분의일
period: 2022–2024
role: 기획·토큰·컴포넌트 제작 (디자인 1명, 프론트엔드 1명)
order: 12
card_year: "2022~2024"
cover: /assets/work/third-ds-cover.png
cover_alt: 회색 팔레트, 버튼, 토글, 체크박스, 시맨틱 토큰을 담은 삼분의일 디자인 시스템 요소
show_card_description: true
description: 기능을 추가할 때마다 새 UI를 정의하고 구현하느라 속도가 늦어지던 팀을 위해 디자인 토큰과 재사용 컴포넌트를 만들었습니다. 이후 신규 기능 일부는 별도 디자인 없이 개발 정책 문서만으로 출시됐습니다.
tags: ["정책 기획", "디자인 시스템"]
tint: lilac
---

삼분의일 디자인 시스템은 삼분의일의 모든 구성원이 회사가 서비스하는 프로덕트에 공통으로 쓸 수 있는 디자인 언어입니다. 여러 프로젝트를 진행하면서 디자이너와 개발자의 협업 효율을 높였고, 팀이 더 빠르게 일할 수 있는 기반이 됐습니다.

## 프로젝트 개요

<dl class="td-role">
  <dt>팀 구성</dt><dd><span>디자인 1명</span><span>프론트엔드 1명</span></dd>
  <dt>역할 및 기여도</dt><dd class="list"><span>디자인 시스템 기획 문서 제작 및 배포 <em class="td-pct">100%</em></span><span>UI 컴포넌트 제작 <em class="td-pct">100%</em></span><span>전체 디자인 요소 토큰화 <em class="td-pct">100%</em></span></dd>
  <dt>도구</dt><dd><span>Figma</span><span>Confluence</span><span>Storybook</span></dd>
</dl>

{% include figure.html src="/assets/work/third-ds/library.png" alt="Figma 라이브러리 [ARGOS] Design Priciples의 Toggle 문서 페이지와 Tokens Studio 토큰 패널" caption="Figma 라이브러리. 페이지마다 컴포넌트 설명과 라이트·다크 예시를 두고, 토큰은 Tokens Studio로 관리했습니다." width="text" zoom=true %}

## 문제 정의

### 프로젝트 배경

삼분의일 개발팀은 기능을 자주 추가하고 고쳤습니다. 그때마다 새 UI를 정의하고 구현하느라 업무 속도가 늦어졌습니다. 그래서 프로젝트를 진행하는 디자이너와 개발자 사이의 협업 효율을 높여야 했습니다.

### 빠르게 일하는 팀을 만들기 위한 디자인 언어

여러 프로젝트에 공통으로 쓸 수 있는 디자인 시스템을 기획하고, 디자인 요소를 토큰으로 만들어 반복 작업을 줄이고자 했습니다. 재사용할 수 있는 컴포넌트와 디자인 요소를 제공하면서, 디자인 시스템은 팀 전체가 더 빠르게 일할 수 있는 기반이 됐습니다.

<figure class="wide-figure ds-demo">
  <iframe src="{{ '/assets/work/third-ds/problem.html' | relative_url }}" title="디자인 시스템 도입 전후 비교" loading="lazy" style="width:100%;height:420px;border:0;display:block"></iframe>
  <figcaption>역할을 고르거나 카드에 마우스를 올리면, 같은 역할의 도입 전과 후가 짝지어 보입니다.</figcaption>
</figure>

## 디자인 시스템 적용 프로세스

### 단계적으로 구축한 디자인 시스템

디자인 시스템을 만들기 시작했을 때는 이미 많은 프로젝트가 진행 중이었고, **한 번에 모든 프로젝트에 적용하기는 현실적으로 어려웠습니다.** 그래서 기본이 되는 디자인 요소(색상, 크기, 간격, 글꼴)부터 명확하게 정해 기초를 다졌습니다. 그 위에서 프로젝트에 자주 쓰는 재사용 컴포넌트(모듈러 디자인)를 먼저 만들었습니다.

만든 컴포넌트는 Figma 라이브러리로 먼저 릴리즈해 앱·웹 개발자와 공유했고, **순차적으로 디자인에 적용해** 개발 구현 부담을 덜었습니다. 상세 정책을 담은 가이드 문서는 Confluence와 Storybook으로 배포해 실제 프로젝트에 적용하기 쉽게 했습니다.

<figure class="wide-figure ds-demo">
  <iframe src="{{ '/assets/work/third-ds/process.html' | relative_url }}" title="디자인 시스템 적용 프로세스" loading="lazy" style="width:100%;height:520px;border:0;display:block"></iframe>
  <figcaption>단계를 누르면 그 단계에서 한 일이 보입니다. ‘순서대로 보기’를 누르면 처음부터 차례로 진행됩니다.</figcaption>
</figure>

## 디자인 토큰

### 체계적인 디자인 토큰

디자인 토큰은 색상, 크기, 간격, 글꼴처럼 가장 작은 단위의 디자인 요소를 담은 데이터 세트입니다. 변수로 관리하기 때문에 여러 개발 환경에 맞춰 적용할 수 있습니다.

토큰을 만들기 전에 네이밍과 위계 규칙부터 정했습니다. 그리고 기초 디자인 요소를 Base 토큰과 Semantic 토큰 두 층으로 나눠, **Base 토큰 값만 바꾸면 전체 컬러가 함께 바뀌는 구조**로 설계했습니다.

Semantic 토큰은 색이 적용되는 UI 요소를 기준으로 분류했습니다. 디자이너와 개발자 모두 토큰 이름만 보고 실제 값을 짐작할 수 있게 하려는 것이었습니다. 이 규칙은 내부 협업뿐 아니라 외부 파트너사 디자이너와 일할 때도 유용하게 쓰여 소통이 매끄러워졌습니다.

<figure class="wide-figure ds-demo">
  <iframe src="{{ '/assets/work/third-ds/token.html' | relative_url }}" title="Raw value에서 코드까지 이어지는 디자인 토큰 흐름" loading="lazy" style="width:100%;height:420px;border:0;display:block"></iframe>
  <figcaption>red.40의 값을 바꿔 보세요. Raw value 하나가 Semantic 토큰을 거쳐 컴포넌트와 Figma, 코드, CSS까지 한 번에 바뀝니다.</figcaption>
</figure>

## 디자인 전략

### 접근성을 고려한 컬러 팔레트와 아이콘

UI 컴포넌트를 이루는 기초 요소인 컬러와 아이콘은 설계 단계부터 웹 접근성 기준(WCAG)을 지켰습니다. 아이콘은 외부 라이브러리에 기대지 않고 모든 기능을 표현할 수 있는 가벼운 세트로 직접 만들었습니다.

<div class="td-pair">
{% include figure.html src="/assets/work/third-ds/palette.png" alt="회색 단계별 HEX·RGB·HSL 값과 WCAG 대비 등급(AA, AAA)을 표시한 컬러 팔레트" caption="<b>웹 접근성 기준에 맞춘 컬러 팔레트</b> 라이트·다크 모드의 시각적 위계를 나타내는 색 번호가 서로 대칭되도록 HSL로 설계했습니다. 개발자는 색상 샘플이나 코드 없이 번호만으로 쓸 색을 알 수 있습니다." width="text" zoom=true %}
{% include figure.html src="/assets/work/third-ds/icons.png" alt="화살표, 종, 스마일 아이콘의 그리드와 키라인, 그리고 아이콘 세트 일부" caption="<b>명확하고 일관된 아이콘</b> 크기와 선 두께를 통일해 삼분의일만의 아이콘 세트를 만들었고, 삼분의일 디자인 산출물 전반에 쓰였습니다." width="text" zoom=true %}
</div>

팔레트에는 단계마다 텍스트를 올렸을 때의 대비 등급을 함께 표시했습니다. 예를 들어 회색 40(#5B6471) 위의 흰 글자는 6.0:1로 AA, 회색 30(#444B55) 위의 흰 글자는 8.8:1로 AAA를 충족합니다. 어떤 단계에 어떤 글자색을 올려도 되는지 색을 고르는 순간 알 수 있게 했습니다.

## 컴포넌트

### 모듈화된 UI 컴포넌트

UI 컴포넌트는 디자인 시스템의 핵심인 재사용 UI 요소입니다. 기능을 명확히 정의하고, 다양한 속성 옵션을 제공하고, 문서로 남겼습니다. 덕분에 개발자의 반복 작업이 줄었고 프로젝트의 확장성과 유지 보수성이 높아졌습니다.

{% include figure.html src="/assets/work/third-ds/components.png" alt="버튼, 텍스트 입력, 라디오·체크박스, 토글, 날짜 선택, 리스트, 슬라이더, 토스트, 시간 선택, 다이얼로그 컴포넌트 모음" caption="버튼부터 다이얼로그까지, 상태와 속성 옵션을 함께 정의한 컴포넌트" width="wide" zoom=true %}

## 회고

### 디자이너에게는 언어가 필요하다

디자인 시스템을 만든 이유 중 하나는 단순 반복 작업을 줄이는 것이었습니다. 그런데 실제로 만들고 단계적으로 적용해 보니, ‘디자이너의 언어’를 갖추는 일은 개발자와의 커뮤니케이션 비용을 줄이는 데서 그치지 않았습니다. 자연스럽게 팀의 생산성과 프로덕트의 완성도가 함께 올라갔습니다.

수백 개의 토큰에 이름을 붙이고 가이드를 쓰는 일은 쉽지 않았습니다. 그래도 기초를 탄탄히 다진 디자인 시스템 덕분에 이전보다 효율적인 조직이 될 수 있었습니다.

<div class="td-stats">
  <div><strong>0일</strong><b>신규 기능을 위한 디자인 소요 시간</b><p>재사용 컴포넌트가 갖춰진 뒤에는 ‘개발 정책’ 문서만으로 신규 기능을 개발하고 릴리즈할 수 있었습니다.</p></div>
  <div><strong>6주</strong><b>신규 브랜드·커머스 사이트 리뉴얼</b><p>이 시스템을 바탕으로 <a href="{{ '/work/third-online-showroom/' | relative_url }}">삼분의일 온라인 체험관 리뉴얼</a>을 6주 만에 사용자 출시까지 마쳤습니다.</p></div>
</div>

<script>
addEventListener('message', e => {
  const h = e.data && e.data.dsHeight;
  if (h) document.querySelectorAll('.ds-demo iframe').forEach(f => { if (f.contentWindow === e.source) f.style.height = h + 'px'; });
});
</script>
