---
layout: project
title: 디자이너와 개발자, LLM이 함께 쓰는 디자인 시스템
company: 메이크스타
period: 2025–2026
role: 디자인 토큰·컴포넌트·가이드 제작 (디자이너 2명)
order: 1
card_year: "2025~2026"
cover: /assets/work/makestar-ds-cover.png
zoom_cover: true
cover_alt: 메이크스타 디자인 시스템 가이드의 버튼 페이지와 design.md의 Agent Rules Card
description: 메이크스타 커머스와 어드민에서 폭넓게 사용되는 디자인 시스템. 디자이너와 개발자는 물론 LLM이 읽어 모든 구성원들이 하나의 프로덕트를 만드는 경험을 만들기.
tags: ["with LLM", "디자인 시스템"]
tint: blue
# 리스트 썸네일: 색 토큰 → 상태 → 컴포넌트 세 벌이 돌아갑니다 (SVG, 확대해도 안 깨짐)
thumb_cycle:
  - ["/assets/work/ds-thumb/color-1.svg", "/assets/work/ds-thumb/color-2.svg", "/assets/work/ds-thumb/color-3.svg"]
  - ["/assets/work/ds-thumb/state-1.svg", "/assets/work/ds-thumb/state-2.svg", "/assets/work/ds-thumb/state-3.svg"]
  - ["/assets/work/ds-thumb/shape-1.svg", "/assets/work/ds-thumb/shape-2.svg", "/assets/work/ds-thumb/shape-3.svg"]
cover_alt_cycle: 분홍·파랑·보라 색상 토큰, 버튼의 기본·포커스·비활성 상태, 칩·입력·카드 컴포넌트
frame: /assets/frames/makestar-design-system.jpg
tldr:
  - "전사에 AX 불호령(?)이 떨어집니다. 모두가 Codex와 Claude code로 '바이브 코딩'을 하기 시작합니다. 난립하는 사내 '편의성 툴'의 디자인들을 오롯이 메이크스타만의 것으로 지켜낼 수 있을까요?"
  - "구성원들의 에이전트와 디자이너, 개발자를 위한 디자인 토큰, 컴포넌트, 사용 가이드 제작. 에이전트에겐 design.md파일을, 메이커에게는 토큰, 컴포넌트 명세서를. (디자이너 2명, 기여도70%)"
  - "체계적으로 토큰화 된 디자인 토큰 명세, 자주쓰는 컴포넌트 그리고 디자인 지침을 담은 파일을 공개했고 프로덕트 조직이 아닌 구성원들이 만드는 모든 툴에 메이크스타만의 디자인을 입혀 내보낼 수 있었습니다."
---

## 프로젝트 개요

메이크스타 디자인 시스템 Vol.2는 커머스와 운영을위한 어드민을 한 벌의 토큰과 컴포넌트 체계로 통합한 디자인 시스템입니다. [메이크스타 공식몰](https://www.makestar.com/)의 PDP를 포함한 결제, 마이페이지, 운영을 위한 어드민 등 모든 프로덕트에 우리 디자인 시스템이 적용되어 있습니다.

그러던 어느날, 전사에 AX 바람이 불기 시작했습니다. AX팀이 신설되고 구성원들이 에이전트를 충분히 활용할 수 있도록 매주 AI Thursday 스터디가 진행 되었습니다. 곧 '바이브 코딩'으로 일컬어지는 구성원 각자의 편의를 담은 사내 업무용 툴들이 난립하기 시작합니다. 우리 회사에 PD는 4명, 그 중 디자인 시스템을 주로 제작하는 사람은 단 두 명. 두 명이서 사내 모든 구성원들의 '못생긴' 바이브 코딩을 멈출 수 있었을까요? 프로덕트 디자이너는 어디까지 가야하죠?

## 문제 정의

### 디자이너 없이 만들어지는 화면(가장 큰 문제)

사내에서 AX라는 개념이 퍼지고 LLM 사용을 적극 권장 하자 프로덕트 개발 외 직군도 LLM으로 각자의 생각을 담은 프로토타입, 자동화 도구들을 만들기 시작했습니다. 이전에 Figma로 그려서 설명되던 '디자인 시안'이 사라지고 각 구성원의 AI 에이전트 들은 취향을 가득 담겨진 제품과 툴들이 만들어졌습니다. 디자인 시스템이 있다는 사실을 전혀 몰랐던 구성원도 있었고, 별로 중요하지 않다고 생각하는 구성원도 있었습니다. 때문에 이러한 디자인 규범을 명시적으로 전달할 수단이 필요했습니다.

### 개발자의 시선과 디자이너의 시선이 다름

운명처럼 평생을 싸우고 이겨서 강한 디자인만이 살아남는 프로덕트 조직에서 개발자가 구현한 디자인 시스템은 대부분(?) 디자이너의 마음속에 '쏙'들지 않습니다. 한 번에 디자인 검수를 패스하는 경우는 거의 없다고 봐도 무방합니다. 게다가 모션속도, 움직임, 스켈레톤 같은 요소들은 말로 설명하기도, 문서로 설명하기도 뭔가 부족했습니다.

## 솔루션 과정

### 1. 공통 기준과 서피스별 기준 분리

주로 어드민 화면과 함께 업무를 하는 사내 구성원들을 위해 먼저 어드민의 구조(레이아웃)을 1종으로 고정했습니다. (이 때까지만 해도 커머스 화면은 디자이너들만 수정할 수 있는 성역이었음.) 세상은 나날이 발전을 거듭했습니다. 드디어 사업부가 사용자향 이벤트 페이지나 기획전 등 다양한 시도를 할 수 있게 될 때쯤, 사용자향 프로덕트는 레이아웃의 자유도는 어느정도 풀어주면서 메이크스타만의 디자인철학을 담을 수 있도록 주로 컴포넌트와 패널 사용 지침을 고정했습니다.

외에 이런 것들을 공통 기준으로 삼았습니다.

**공통기준**

- 토큰 이름대로 쓰임새를 고정한다.
- 화면 하나에는 단 하나의 대표 CTA만 노출된다.
- 대표 CTA의 색상은 반드시 메이크스타의 대표 컬러이어야 한다.

<figure class="wide-figure ds-demo ds-col">
  <iframe src="{{ '/assets/work/ds/surface.html' | relative_url }}" title="Internal과 Consumer 서피스 비교 미리보기" loading="lazy" style="width:100%;height:760px;border:0;display:block"></iframe>
</figure>

### 2. 쓰임새 기반 토큰 이름

디자인 토큰은 팔레트, 시맨틱 2계층으로 구성하고 컴포넌트에는 시맨틱 토큰만 사용하도록 강제했습니다. 시맨틱 토큰은 foreground(`fg`), background(`bg`), 선(`border`), 을 필두로 surface, blanket, shadow 같은 요소로 구성되어있어 예를 들어 `--token-border-focused`는 포커스 상태의 테두리 색상입니다. 단순히 이름만으로도 용도를 알 수 있고 추후 다크모드나 테마를 추가하더라도 쉽게 알아볼 수 있습니다.

<figure class="wide-figure ds-col">
  <a href="{{ '/assets/work/makestar-token-names.png' | relative_url }}"><img src="{{ '/assets/work/makestar-token-names.png' | relative_url }}" alt="메이크스타 컬러 가이드의 토큰 이름 구조와 전경·배경·포커스 테두리 예시" loading="lazy"></a>
  <figcaption>색상 토큰 이름은 역할을 기준으로 구성하고, 필요한 경우 브랜드와 상태를 덧붙입니다.</figcaption>
</figure>

### 3. 패딩과 간격, 모서리, 모션, 로딩의 기준

컬러 다음으로 가장 많이 사용하는 것은 패딩과 간격일 것입니다. 화면 하나만 보면 차이가 적어 보여도 제각각의 다른 간격들이 모이면 단 1px만 흔들려도 일관성이 흐트러지게 됩니다. 그래서 컬러 토큰과 마찬가지로 먼저 스케일을 정하고 단계마다 사용조건을 토큰 값으로 만듭니다.

<figure class="wide-figure ds-col">
  <div class="ds-shots">
    <a href="{{ '/assets/work/ds-objects/radius.png' | relative_url }}"><img src="{{ '/assets/work/ds-objects/radius.png' | relative_url }}" alt="Figma 오브젝트 스타일 가이드의 Radius 페이지. 4·8·12·16과 원형 반경을 쓰는 컴포넌트 예시와 설명" loading="lazy"></a>
    <a href="{{ '/assets/work/ds-objects/shadow.png' | relative_url }}"><img src="{{ '/assets/work/ds-objects/shadow.png' | relative_url }}" alt="Figma 오브젝트 스타일 가이드의 Drop Shadow 페이지. 그림자를 쓰는 툴팁·토스트·드롭다운·다이얼로그 예시와 적용 기준" loading="lazy"></a>
  </div>
  <figcaption>Figma 오브젝트 스타일 가이드의 Radius·Drop Shadow 페이지. 이미지를 누르면 원본이 열립니다.</figcaption>
</figure>

모션은 목적성, 자연스러운 가속-감속, 작업을 방해하지 않는지, 일관성이 있는지의 네 가지 원칙을 바탕으로 4종과 지속 시간 4단계를 정의했습니다. 핵심 규칙은 등장 `ease-out`, 퇴장 `ease-in`의 비대칭이며, 색과 불투명도만 바뀌는 전환에는 `linear`를 사용합니다. 기본 지속 시간은 200ms이고, 이동 거리와 크기에 비례해 늘리되 퇴장은 더 짧게 설정합니다.

접근성 기준또한. `prefers-reduced-motion: reduce` 설정에서는 큰 이동, 확대, 패럴랙스를 불투명도 전환이나 즉시 전환으로 대체하고, 깜빡임은 초당 3회 이하로 제한합니다. 모션만으로 의미를 전달하지 않도록 텍스트, 아이콘, 색 같은 정지 단서를 함께 제공합니다.

<figure class="wide-figure ds-col">
  <div class="ds-shots ds-shots--one"><a href="{{ '/assets/work/ds-objects/motion.png' | relative_url }}"><img src="{{ '/assets/work/ds-objects/motion.png' | relative_url }}" alt="Figma 오브젝트 스타일 가이드의 Motion 페이지. 모션 원칙 4가지, 이징 곡선 4종, 지속 시간 4단계" loading="lazy"></a></div>
  <figcaption>Motion 페이지의 원칙·이징·지속 시간. 값은 Figma 변수 컬렉션 Motion에 등록해 컴포넌트가 참조합니다.</figcaption>
</figure>

로딩 표시는 확보한 정보에 따라 선택합니다. 진행률을 알면 Progress, 레이아웃을 알면 Skeleton, 둘 다 모르면 Spinner를 사용하고, 0.3초 안에 끝나는 작업에는 표시하지 않습니다.

<figure class="wide-figure ds-col">
  <div class="ds-shots">
    <a href="{{ '/assets/work/ds-objects/skeleton.png' | relative_url }}"><img src="{{ '/assets/work/ds-objects/skeleton.png' | relative_url }}" alt="Figma 오브젝트 스타일 가이드의 Skeleton 페이지. 텍스트·원형·사각·둥근 사각·조합 프리미티브" loading="lazy"></a>
    <a href="{{ '/assets/work/ds-objects/spinner.png' | relative_url }}"><img src="{{ '/assets/work/ds-objects/spinner.png' | relative_url }}" alt="Figma 오브젝트 스타일 가이드의 Spinner 페이지. 구조, 크기, 색상 토큰, 배치, 사용 조건" loading="lazy"></a>
  </div>
  <figcaption>Skeleton·Spinner 페이지. 프리미티브 구성과 크기·배치·사용 조건을 정의했습니다.</figcaption>
</figure>

### 4. 버튼의 상호작용 상태 정의

사용 빈도가 가장 높은 버튼부터 상태를 정의했습니다. `취소`와 `응모하기`가 나란히 있으면 주요 행동인 `응모하기`만 핑크로 지정합니다. 키보드 포커스가 이동하면 핑크 면을 유지한 채 바깥에 파란 링을 더해 주요 행동과 현재 포커스를 동시에 표시합니다.

<figure class="wide-figure ds-demo ds-col">
  <iframe src="{{ '/assets/work/ds/button.html' | relative_url }}" title="버튼 상태와 토큰 미리보기" loading="lazy" style="width:100%;height:520px;border:0;display:block"></iframe>
  <figcaption>Type, Style, Size와 라이트~다크 모드별 버튼 상태 6종. 상태를 선택하면 적용된 토큰이 표시되고, ’응모하기’를 누르면 처리 중 상태를 확인할 수 있습니다. (<a href="{{ '/assets/work/ds/button.html' | relative_url }}">새 창에서 열기</a>)</figcaption>
</figure>

### 5. 데이터 테이블의 시각 요소와 조작 영역 분리

운영 화면의 데이터 테이블은 반복해서 조작하는 컴포넌트입니다. 열 너비 조절 경계는 보이는 선 3px과 포인터 인식 영역 16px로 분리해, 표 안의 선을 굵게 하지 않고도 조작 정확도를 확보했습니다. 정렬은 헤더 호버 상태와 정렬 방향(미정렬·오름차순·내림차순)을 별도 속성으로 관리하고, 셀은 읽기·선택·입력·이미지 확인 용도에 따라 유형을 나눴습니다.

<figure class="wide-figure ds-demo ds-col">
  <iframe src="{{ '/assets/work/ds/table.html' | relative_url }}" title="데이터 테이블 열 너비 조절 미리보기" loading="lazy" style="width:100%;height:440px;border:0;display:block"></iframe>
  <figcaption>열 경계를 드래그해 너비를, 헤더를 눌러 정렬 방향을 바꿀 수 있습니다.</figcaption>
</figure>

### 6. 사람과 LLM에 맞춘 문서 분리

웹 가이드는 사람이 보고 조작하며 이해하도록 만든 문서여서 미리보기와 스타일 코드의 비중이 높기 때문에 LLM이 규칙만 추출하기 어렵습니다.

그래서 판단이 필요한 내용과 소스에서 생성할 수 있는 내용을 분리했습니다. `llms.txt`가 파일 열람 순서를 안내하고, 토큰 값과 컴포넌트 명세는 소스에서 파일로 자동 생성합니다. 직접 작성하는 문서는 선택 기준, 금지 사항, 검수 기준을 담은 `design.md` 하나로 제한해 수작업 문서와 소스가 어긋날 범위를 최소화했습니다.

<figure class="wide-figure ds-table ds-col">
  <div class="scroll"><table><colgroup><col style="width:30%"><col style="width:46%"><col style="width:24%"></colgroup><thead><tr><th>파일</th><th>내용</th><th>작성 방식</th></tr></thead><tbody><tr><td><code>llms.txt</code></td><td>LLM용 사이트 안내, 파일 열람 순서</td><td>자동 생성</td></tr><tr><td><code>design.md</code></td><td>선택 기준, 금지 사항과 대체 방법, 검수 기준</td><td><b>직접 작성</b></td></tr><tr><td><code>tokens.json</code> · <code>tokens.css</code></td><td>컬러, 타이포그래피, 반경, 간격 값</td><td>토큰 소스에서 생성</td></tr><tr><td><code>components.json</code></td><td>컴포넌트 목록, 속성, 사용 예시, 디자인·코드 속성명 대응</td><td>컴포넌트 명세에서 생성</td></tr><tr><td><code>icons.json</code></td><td>아이콘 이름 목록</td><td>아이콘 세트에서 생성</td></tr></tbody></table></div>
  <figcaption>LLM에 제공하는 파일 6종. 직접 작성하는 문서는 <code>design.md</code> 하나이며, 나머지는 소스가 바뀌면 함께 재생성됩니다.</figcaption>
</figure>

### 7. 반드시 한 개의 문서를 바라보도록 명시

파일을 분리하더라도 `design.md`에 별도의 값이 포함되어있으면 소스와 충돌해 또 다른 무언가가(?) 태어날 수도 있었습니다. 그래서 `llms.txt` 문서 첫머리에 항목별 소스 위치를 명시하고 만약 design.md 파일과 소스가 다르면 소스를 따르도록 명시했습니다.

### 8. 상시 규칙과 선택 로드 구조

`design.md`는 서피스, 색, 간격, 타이포그래피, 반경, 버튼, 모션, 아이콘, 접근성 등 15개 절로 구성됩니다. 전체를 매번 읽게 하면 현재 작업과 무관한 규칙이 무시무시한 토큰을 먹습니다. (어느날 쌓여있는 20억토큰)

{% include figure.html src="/assets/work/ds/token-cost-chat.png" alt="사내 메신저에 남긴 메시지: 와! 디자이너 토큰보다 싸다!" width="narrow" iw=580 ih=108 %}

이에 따라 문서 맨 앞에 7개 규칙으로 구성한 Agent Rules Card를 두고, LLM이 이 영역만 상시 로드하도록 했습니다. 재구현 금지, 시맨틱 토큰 사용, 상태색 고정, 라이트 모드 우선, 그라데이션과 패키지 컴포넌트 재정의 금지처럼 모든 화면에 예외 없이 적용되는 항목입니다.

<details markdown="1" open>
<summary><b>design.md 일부</b>: 상시 로드되는 Agent Rules Card</summary>

````markdown
> ## ⚡ Agent Rules Card — 이것만 항상 로드 (나머지는 필요할 때)
>
> 1. **import, 재구현 금지.** UI = 패키지 컴포넌트 조합. DS export와
>    겹치는 컴포넌트를 로컬에 새로 만들지 않습니다.
> 2. **시맨틱 토큰만.** hex·팔레트(`--color-*`) 직접 사용 금지.
>    색은 `--token-fg-*`·`--token-bg-*`·`--token-border-*`로만.
> 3. **상태색 고정.** Focused=Blue(`--token-border-focused`).
>    Brand1 핑크 솔리드 CTA는 **화면당 1개**.
>
> …(4 라이트 우선 · 5 금지 · 6 반경·아이콘 · 7 서피스 생략)
````

</details>

### 9. 판정이 가능한 규칙 문장으로 쓰기

초기 규칙에는 ‘되도록 피한다’ 같은 권고형 표현이 섞여 있었습니다. 사람은 맥락으로 판단하지만 LLM은 이를 예외 허용으로 해석할 수 있습니다.

권고형 표현은 모두 통과 조건으로 바꿨습니다. ‘화면당 핑크 CTA 정확히 1개’, ’터치 화면 버튼 48px 이상’처럼 수치로 판정할 수 있게 쓰고, 모든 금지 항목 뒤에는 `→`로 대체 방법을 명시했습니다. 문서 앞에는 강제 규약을 두어 금지(✗) 위반은 반려, 필수(✓)는 통과 조건으로 정하고, 판단이 모호하면 더 엄격한 쪽을 따르며 예외는 컴포넌트 명세에 정의된 값만 인정하도록 했습니다.

<details markdown="1" open>
<summary><b>design.md 일부</b>: 서피스 절의 필수 항목과 금지 항목</summary>

````markdown
**✓ DO — 필수**
- 서피스에 맞는 기본 크기·내비·모달을 쓴다
  (Consumer=BottomSheet·xl, Internal=Dialog·md).

**✗ DON'T — 위반 시 반려**
- Consumer에 데스크톱 밀도(md 버튼·다중 CTA). → xl·단일 CTA.
- Internal에 모바일 전용 패턴(BottomSheet를 데스크톱 기본 모달로). → Dialog.
````

</details>

<figure class="wide-figure ds-demo ds-col">
  <iframe src="{{ '/assets/work/ds/designmd.html' | relative_url }}" title="design.md 검수 예시 미리보기" loading="lazy" style="width:100%;height:720px;border:0;display:block"></iframe>
</figure>

같은 정보를 MCP 서버로 제공하는 방식도 검토했지만, 연결과 설정 과정이 필요해 LLM 사용에 익숙하지 않은 구성원에게는 진입 장벽이 높았습니다. 그래서 URL만 전달하면 바로 읽을 수 있는 정적 파일 형태로 배포했습니다.

## 결과

시안에 없던 상호작용 상태는 컴포넌트별 6가지 상태로 정의했고, 밀도가 다른 두 서피스는 공통 기준과 서피스별 기준으로 나눠 하나의 시스템에 통합했습니다. 디자이너가 참여하지 않는 작업에서는 `design.md`가 선택 기준을, 소스에서 생성된 파일이 값과 컴포넌트 명세를 제공합니다.

{% include figure.html src="/assets/work/makestar-ds-ops-tool.png" alt="사업운영팀이 만든 재고 할당 운영 툴의 고객 특이사항 화면. 사이드바, 탭, 검색 필드, 데이터 테이블로 구성되어 있고 고객 정보는 흐리게 가려져 있다" caption="사업운영팀이 디자이너 없이 제작한 운영 툴의 고객 특이사항 화면." width="text" zoom=true iw=2880 ih=1800 %}

디자이너는 Figma, 구현자는 웹 가이드, LLM은 `design.md`에서 같은 상태와 규칙을 확인합니다. [메이크스타 디자인 시스템 가이드](https://makestar-ds-docs.vercel.app/) · [design.md](https://makestar-ds-docs.vercel.app/design.md)

## 한계와 다음 단계

- 문서 기반 규칙은 LLM의 준수 여부에 의존합니다. 색상값 직접 입력처럼 기계적으로 판정할 수 있는 규칙은 린트 등 자동 검사로 옮길 계획입니다.
- 규칙 준수 정도를 측정하는 지표가 없습니다. 위반 건수 집계 등으로 정량 기준을 마련할 계획입니다.

코드 라이브러리를 처음 구축한 과정은 [Design System 구축기]({{ '/blog/design-system/' | relative_url }})에 정리했습니다.

<script>
addEventListener('message', e => {
  const h = e.data && e.data.dsHeight;
  if (h) document.querySelectorAll('.ds-demo iframe').forEach(f => { if (f.contentWindow === e.source) f.style.height = h + 'px'; });
});
</script>
