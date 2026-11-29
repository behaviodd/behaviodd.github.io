---
layout: project
title: 메이커와 LLM이 함께 쓰는 디자인 시스템
company: 메이크스타
period: 2025–2026
order: 3
cover: /assets/work/makestar-system-cover.png
cover_alt: Figma 라이브러리의 모서리 반경 기준과 design.md 구현 규칙
description: 메이크스타의 고객용 서비스와 내부 도구에 함께 쓸 디자인 기준을 정했습니다. Figma에서 만든 컴포넌트가 코드로 옮겨지는 과정을 따라, 제가 정한 규칙과 LLM으로 구현한 가이드를 소개합니다.
---

## Figma에서 고른 컴포넌트를 코드로 옮길 때

팬이 이벤트에 응모하는 화면과 담당자가 주문을 확인하는 화면에는 서로 다른 정보가 필요합니다. 그래도 지금 어떤 행동을 할 수 있는지, 방금 요청한 일이 처리 중인지는 두 화면에서 같은 방식으로 알아볼 수 있어야 했습니다.

Figma에서는 디자이너가 상황에 맞는 컴포넌트를 골라 배치합니다. 개발자가 그 화면을 구현할 때는 시안 한 장에 드러나지 않는 결정도 필요합니다. 키보드로 이동하면 어느 요소에 테두리가 생기는지, 요청을 처리하는 동안 다시 누를 수 있는지가 그런 예입니다. LLM으로 화면을 만들 때도 같은 질문이 남았습니다.

메이크스타 디자인 시스템 Vol.2는 디자이너 두 명이 함께 작업했습니다. 저는 디자인 토큰과 UI 컴포넌트를 만들고, 어떤 상황에 무엇을 쓰는지 정리한 기획 문서를 작성해 배포했습니다. 버튼, 체크박스, 입력란처럼 자주 쓰는 요소부터 범위를 정하고, 실제 화면에 조합해 보면서 규칙을 보완했습니다.

<figure class="design-detail">
  <a href="{{ '/assets/work/makestar-system-process.png' | relative_url }}"><img src="{{ '/assets/work/makestar-system-process.png' | relative_url }}" alt="버튼·체크박스·입력란에서 시작해 토큰과 Figma 속성을 정하고 입력란과 버튼을 함께 적용한 과정도" loading="lazy"></a>
  <figcaption>먼저 정리할 요소를 고르고, 입력란과 버튼이 한 화면에 놓였을 때까지 살폈습니다.</figcaption>
</figure>

## 색을 고를 때 먼저 정한 것은 쓰임새였습니다

같은 핑크라도 글자를 강조하는 데 쓸 때와 배경을 채우는 데 쓸 때는 역할이 다릅니다. 그래서 토큰 이름에 글자와 아이콘에는 `fg`, 배경에는 `bg`, 테두리에는 `border`를 넣었습니다. 가령 `--token-border-focused`라는 이름을 보면, 정확한 색상값을 외우지 않아도 키보드 포커스를 표시하는 테두리에 쓸 값이라는 것을 알 수 있습니다.

<figure class="design-detail">
  <a href="{{ '/assets/work/makestar-token-names.png' | relative_url }}"><img src="{{ '/assets/work/makestar-token-names.png' | relative_url }}" alt="메이크스타 컬러 가이드의 토큰 이름 구조와 전경·배경·포커스 테두리 예시" loading="lazy"></a>
  <figcaption>가이드의 색상 토큰 이름에는 역할이 들어갑니다. 필요한 경우 브랜드나 상태를 덧붙입니다.</figcaption>
</figure>

컴포넌트마다 달라지는 선택지도 정리했습니다. 버튼에서는 동작의 우선순위, 크기, 강조 방식, 현재 상태를 각각 속성으로 고를 수 있습니다. 반면 한 화면에 주요 행동을 몇 개까지 강조할지는 버튼 하나의 속성만으로 정하기 어렵습니다.

<figure class="design-detail">
  <a href="{{ '/assets/work/makestar-figma-button-row.png' | relative_url }}"><img src="{{ '/assets/work/makestar-figma-button-row.png' | relative_url }}" alt="Figma의 56px Solid 버튼 행. 기본, 호버, 누름, 포커스, 로딩, 비활성과 선택 상태의 버튼이 이어집니다." loading="lazy"></a>
  <figcaption>Figma 작업 화면에서 발췌한 56px 버튼입니다. 크기와 스타일을 고정하고, 상태가 바뀔 때 테두리와 아이콘이 어떻게 달라지는지 나란히 비교했습니다.</figcaption>
</figure>

## LLM이 화면을 만들 때 무엇부터 읽어야 할까

Figma에서는 버튼을 골라 속성을 바꾸면 됩니다. LLM이 같은 버튼을 코드로 옮길 때는 어느 컴포넌트를 가져올지, Figma에서 본 속성이 코드에서는 어떤 이름인지도 알아야 합니다. 이 판단을 매번 프롬프트에 풀어 쓰는 대신, 구현을 시작할 때 읽는 `design.md` 첫머리에 공통 규칙을 모았습니다. 기존 컴포넌트를 가져와 조합하고, 색은 쓰임새에 맞는 토큰에서 고르고, 고객용 서비스인지 내부 도구인지 먼저 구분하도록 했습니다.

가령 상품 카드를 만드는 경우를 보면, 문서에 적힌 출발점은 `Card`, `Badge`, `Button` 세 컴포넌트입니다. LLM은 이 조합에서 시작해 버튼을 구현할 때 필요한 속성만 가이드의 API에서 확인할 수 있습니다. Figma에서 쓰는 이름과 실제 코드의 속성 이름이 다른 경우에는 `components.json`에서 둘의 대응 관계를 찾도록 했습니다. 모든 예시를 한꺼번에 읽히지 않아도, 지금 결정할 일에 맞는 자료를 찾을 수 있는 구조입니다.

검수 기준도 같은 문서에 뒀습니다. 응모 화면이라면 기존 버튼을 사용했는지, 주요 행동에만 핑크색을 썼는지, 키보드로 이동했을 때 포커스가 보이는지를 차례로 확인합니다. 이렇게 구현과 검수가 같은 기준에서 출발하도록 했습니다. [구현·검수 규칙](https://makestar-ds-docs.vercel.app/design.md) · [디자인 속성과 코드 속성의 대응표](https://makestar-ds-docs.vercel.app/components.json)

## ‘응모하기’를 누르기 전과 누른 뒤

이 기준을 실제 화면에서 확인할 수 있도록 LLM으로 컴포넌트 가이드를 구현했습니다. 버튼 가이드에서는 먼저 네 가지 속성이 각각 어떤 선택을 바꾸는지 보여줍니다.

<figure class="design-detail">
  <a href="{{ '/assets/work/makestar-button-properties.png' | relative_url }}"><img src="{{ '/assets/work/makestar-button-properties.png' | relative_url }}" alt="버튼 가이드에서 Type, Size, Style, State별 선택지와 용도를 정리한 화면" loading="lazy"></a>
  <figcaption>Type은 동작의 우선순위, Style은 같은 유형 안에서의 강조 정도를 정합니다.</figcaption>
</figure>

‘응모하기’와 ‘취소’를 나란히 놓는 예시에서는 오른쪽의 ‘응모하기’만 핑크색으로 채웠습니다. 한 화면에서 가장 중요한 행동 하나에 이 스타일을 쓰기로 했기 때문입니다. 키보드로 ‘응모하기’에 이동하면 버튼 바깥에 파란 링이 생깁니다. 버튼의 핑크색은 그대로 두고 앞에서 정의한 포커스 테두리를 더해, 주요 행동과 현재 키보드 위치를 함께 보여줍니다.

<figure class="design-detail">
  <a href="{{ '/assets/work/makestar-button-states.png' | relative_url }}"><img src="{{ '/assets/work/makestar-button-states.png' | relative_url }}" alt="실제 가이드에서 파란 포커스 링이 생긴 버튼 두 개와 로딩 스피너가 표시된 버튼 두 개를 비교한 화면" loading="lazy"></a>
  <figcaption>포커스 상태에서는 테두리가 더해지고, 요청을 처리하는 동안에는 라벨 자리에 스피너가 나타납니다.</figcaption>
</figure>

요청을 처리하는 동안에는 버튼을 다시 누를 수 없습니다. 가이드에 상태별 예시와 구현 속성을 함께 둔 이유입니다. 구현한 화면을 검토할 때 버튼 색이 맞는지부터, 응모 요청이 진행 중일 때 중복 입력을 막는지까지 같은 예시를 두고 확인할 수 있습니다. [버튼 컴포넌트 가이드](https://makestar-ds-docs.vercel.app/components/button) · [전체 가이드](https://makestar-ds-docs.vercel.app/)
