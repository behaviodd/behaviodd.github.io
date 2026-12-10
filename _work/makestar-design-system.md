---
layout: project
title: 메이커와 LLM이 함께 쓰는 디자인 시스템
company: 메이크스타
period: 2025–2026
role: 디자인 토큰·컴포넌트·가이드 제작 (디자이너 2명)
order: 1
card_year: "2025~2026"
cover: /assets/work/makestar-ds-cover.png
zoom_cover: true
cover_alt: 메이크스타 디자인 시스템 가이드의 버튼 페이지와 design.md의 Agent Rules Card
description: 커머스와 어드민을 하나의 토큰과 컴포넌트로 묶고, 그 결정을 사람이 보는 가이드와 LLM이 읽는 design.md로 나눠 옮겨 디자이너가 없는 자리에서도 같은 규칙으로 화면이 만들어지게 했습니다.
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
  - "시안에는 누르기 전의 모습만 남았고, 디자인·개발 밖의 팀이 LLM으로 화면을 만들기 시작하면서 결과가 만드는 사람마다 달라질 수 있었습니다."
  - "디자인 토큰·컴포넌트·사용 가이드 제작 (디자이너 2명). 같은 결정을 사람이 보는 웹 가이드와 LLM이 읽는 design.md·토큰·컴포넌트 명세로 나눠 배포했습니다."
  - "시맨틱 토큰 60여 개와 컴포넌트 19종을 LLM이 바로 읽는 파일 6종으로 공개했고, 사업운영팀이 디자이너 없이 만든 운영 툴이 같은 규칙을 따르고 있습니다."
---

> 디자인 시스템 구축기 1편. [2편]({{ '/work/makestar-ux-writing/' | relative_url }})에서는 UX 라이팅과 5개 언어 번역 지침을 다룹니다.

## 프로젝트 개요

메이크스타 디자인 시스템 Vol.2는 커머스 페이지(Consumer)와 운영 어드민(Internal)을 하나의 토큰·컴포넌트 체계로 통합한 디자인 시스템입니다. [메이크스타 공식몰](https://www.makestar.com/)의 추천·이벤트·쇼핑·펀딩 페이지와 장바구니·결제 화면에 적용되어 있습니다. 디자인센터 디자이너 2명이 구축했으며, 저는 디자인 토큰과 UI 컴포넌트 설계, 컴포넌트별 사용 기준 문서의 작성과 배포를 맡았습니다.

산출물은 세 가지입니다. 디자이너가 쓰는 Figma 라이브러리, 구현자가 참고하는 웹 가이드, LLM이 읽는 `design.md`와 토큰·컴포넌트 명세 파일입니다. 이 글은 화면 기준을 정의한 과정(1~5)과 그 기준을 LLM이 적용할 수 있는 형태로 배포한 과정(6~10)을 다룹니다. 본문의 미리보기는 가이드의 토큰 값으로 구현했으며, 각 상태를 직접 조작해 확인할 수 있습니다.

## 문제 정의

### 시안에 정의되지 않은 상태

구매·응모 버튼을 누른 뒤 응답을 기다리는 동안 무엇을 표시하고 중복 클릭을 허용할지는 시안에서 확인할 수 없었습니다. 시안은 기본 상태만 보여 주기 때문에 키보드 포커스, 처리 중, 비활성 같은 상태는 구현자가 화면마다 판단했습니다.

### 정보 밀도가 다른 두 서피스

커머스 사용자는 모바일에서 다음 행동 하나를 찾고, 운영자는 데스크톱에서 여러 행을 비교합니다. 같은 버튼이라도 필요한 크기와 모달 방식이 달라, 하나의 시스템 안에서 공통으로 둘 기준과 서피스별로 나눌 기준을 먼저 정해야 했습니다.

### 디자이너 없이 만들어지는 화면

전사 AX 전환 이후 개발 외 직군도 LLM으로 프로토타입을 만들기 시작했습니다. 시안을 말로 설명하는 방식에서는 작성자마다 색, 간격, 버튼 개수가 달라졌습니다. 디자인 시스템은 같은 조건에서 같은 결과를 보장해야 하지만 LLM은 같은 요청에도 결과가 달라지므로, 규칙을 명시적으로 전달할 수단이 필요했습니다.

### 문서마다 복제된 값

색과 간격 값을 여러 문서에 복사해 두면 값이 바뀔 때마다 문서 간 불일치가 생깁니다. 사람은 불일치를 발견하면 확인을 요청하지만, LLM은 문서에 적힌 값을 그대로 적용하기 때문에 오래된 값이 화면에 반영됩니다.

## 솔루션 과정

1~5는 화면에서 반복되는 결정을 기준으로 정의한 단계, 6~10은 그 기준을 LLM이 읽고 적용할 수 있도록 배포한 단계입니다.

### 1. 공통 기준과 서피스별 기준 분리

상태를 읽는 기준은 공유하고 정보 밀도에 관한 결정만 서피스별로 나눴습니다. 기본 버튼 높이는 Consumer 48px, Internal 40px로 정하고, 추가 선택이 필요할 때 모바일은 바텀시트, 데스크톱은 다이얼로그를 기본으로 사용합니다. 토큰, 상태색, 화면당 하나의 핑크 CTA, 파란 포커스 링은 두 서피스에 동일하게 적용합니다.

<figure class="wide-figure ds-demo ds-col">
  <iframe src="{{ '/assets/work/ds/surface.html' | relative_url }}" title="Consumer와 Internal 서피스 비교 미리보기" loading="lazy" style="width:100%;height:760px;border:0;display:block"></iframe>
  <figcaption>같은 버튼과 토큰으로 구성한 커머스 화면과 운영 화면. 상단에서 서피스를 전환하고 ‘구매하기’와 ‘정산 승인’을 눌러 바텀시트와 다이얼로그 동작을 비교할 수 있습니다. (<a href="{{ '/assets/work/ds/surface.html' | relative_url }}">새 창에서 열기</a>)</figcaption>
</figure>

### 2. 쓰임새 기반 토큰 이름

토큰은 팔레트, 시맨틱, 컴포넌트 3계층으로 구성하고, 컴포넌트에는 전경(`fg`)·면(`bg`)·선(`border`)과 상태를 이름에 포함한 시맨틱 토큰만 사용하도록 했습니다. 예를 들어 `--token-border-focused`는 포커스 상태의 테두리 색입니다. 이름만으로 용도를 알 수 있고, 다크 모드에서는 같은 이름에 다른 값이 연결됩니다. 구현자는 색상값이 아니라 용도로 토큰을 선택합니다.

<figure class="wide-figure ds-col">
  <a href="{{ '/assets/work/makestar-token-names.png' | relative_url }}"><img src="{{ '/assets/work/makestar-token-names.png' | relative_url }}" alt="메이크스타 컬러 가이드의 토큰 이름 구조와 전경·배경·포커스 테두리 예시" loading="lazy"></a>
  <figcaption>색상 토큰 이름은 역할을 기준으로 구성하고, 필요한 경우 브랜드와 상태를 덧붙입니다.</figcaption>
</figure>

### 3. 반경·그림자·모션·로딩 기준

색 다음으로 반복해서 결정하는 값은 반경, 그림자, 전환 시간이었습니다. 화면 하나에서는 차이가 작아도 누적되면 화면 간 일관성이 떨어지기 때문에, 색과 같은 방식으로 스케일을 정하고 단계마다 사용 조건을 명시했습니다.

반경은 4·8·12·16의 네 단계와 원형으로 정리하고, 안쪽 요소가 바깥 요소보다 한 단계 작아야 한다는 중첩 규칙을 기준으로 삼았습니다. 컨트롤(8)이 컨테이너(12) 안에 들어가면 곡률이 맞물리고, 반대의 경우 모서리가 어긋납니다.

그림자는 요소를 분리하는 마지막 수단으로 정했습니다. 분리 수단의 우선순위는 여백 → 표면 톤 → 1px 헤어라인 → 그림자이며, 그림자 토큰은 떠오른 표면(`raised`)과 오버레이(`overlay`) 두 단계만 둡니다. 드롭다운·툴팁·다이얼로그·토스트·바텀시트처럼 일시적으로 나타나는 레이어에만 그림자를 적용하고, 카드와 입력 필드 같은 정적 컨테이너는 헤어라인으로 구분합니다. 다크 모드에서는 그림자의 불투명도를 높이고 표면 톤도 한 단계 올립니다.

<figure class="wide-figure ds-col">
  <div class="ds-shots">
    <a href="{{ '/assets/work/ds-objects/radius.png' | relative_url }}"><img src="{{ '/assets/work/ds-objects/radius.png' | relative_url }}" alt="Figma 오브젝트 스타일 가이드의 Radius 페이지. 4·8·12·16과 원형 반경을 쓰는 컴포넌트 예시와 설명" loading="lazy"></a>
    <a href="{{ '/assets/work/ds-objects/shadow.png' | relative_url }}"><img src="{{ '/assets/work/ds-objects/shadow.png' | relative_url }}" alt="Figma 오브젝트 스타일 가이드의 Drop Shadow 페이지. 그림자를 쓰는 툴팁·토스트·드롭다운·다이얼로그 예시와 적용 기준" loading="lazy"></a>
  </div>
  <figcaption>Figma 오브젝트 스타일 가이드의 Radius·Drop Shadow 페이지. 이미지를 누르면 원본이 열립니다.</figcaption>
</figure>

모션은 목적성, 자연스러운 가감속, 작업 비방해, 일관성의 네 가지 원칙을 바탕으로 이징 4종과 지속 시간 4단계를 정의했습니다. 핵심 규칙은 등장 `ease-out`, 퇴장 `ease-in`의 비대칭이며, 색과 불투명도만 바뀌는 전환에는 `linear`를 사용합니다. 기본 지속 시간은 200ms이고, 이동 거리와 크기에 비례해 늘리되 퇴장은 더 짧게 설정합니다.

접근성 기준도 함께 정했습니다. `prefers-reduced-motion: reduce` 설정에서는 큰 이동·확대·패럴랙스를 불투명도 전환이나 즉시 전환으로 대체하고, 깜빡임은 초당 3회 이하로 제한합니다. 모션만으로 의미를 전달하지 않도록 텍스트·아이콘·색 같은 정지 단서를 함께 제공합니다.

<figure class="wide-figure ds-col">
  <div class="ds-shots ds-shots--one"><a href="{{ '/assets/work/ds-objects/motion.png' | relative_url }}"><img src="{{ '/assets/work/ds-objects/motion.png' | relative_url }}" alt="Figma 오브젝트 스타일 가이드의 Motion 페이지. 모션 원칙 4가지, 이징 곡선 4종, 지속 시간 4단계" loading="lazy"></a></div>
  <figcaption>Motion 페이지의 원칙·이징·지속 시간. 값은 Figma 변수 컬렉션 Motion에 등록해 컴포넌트가 참조합니다.</figcaption>
</figure>

로딩 표시는 확보한 정보에 따라 선택합니다. 진행률을 알면 Progress, 레이아웃을 알면 Skeleton, 둘 다 모르면 Spinner를 사용하고, 0.3초 안에 끝나는 작업에는 표시하지 않습니다. 스켈레톤은 텍스트·원형·사각·둥근 사각·조합의 다섯 가지 프리미티브를 실제 레이아웃(Stack·Grid)에 맞춰 조립해 로딩 후 레이아웃 이동을 방지합니다. 스피너는 화면당 하나만 두며 크기는 인라인 16px, 콘텐츠 영역 24px, 페이지 32px입니다.

<figure class="wide-figure ds-col">
  <div class="ds-shots">
    <a href="{{ '/assets/work/ds-objects/skeleton.png' | relative_url }}"><img src="{{ '/assets/work/ds-objects/skeleton.png' | relative_url }}" alt="Figma 오브젝트 스타일 가이드의 Skeleton 페이지. 텍스트·원형·사각·둥근 사각·조합 프리미티브" loading="lazy"></a>
    <a href="{{ '/assets/work/ds-objects/spinner.png' | relative_url }}"><img src="{{ '/assets/work/ds-objects/spinner.png' | relative_url }}" alt="Figma 오브젝트 스타일 가이드의 Spinner 페이지. 구조, 크기, 색상 토큰, 배치, 사용 조건" loading="lazy"></a>
  </div>
  <figcaption>Skeleton·Spinner 페이지. 프리미티브 구성과 크기·배치·사용 조건을 정의했습니다.</figcaption>
</figure>

### 4. 버튼의 상호작용 상태 정의

사용 빈도가 가장 높은 버튼부터 상태를 정의했습니다. ‘취소’와 ‘응모하기’가 나란히 있으면 주요 행동인 ‘응모하기’만 핑크로 채웁니다. 키보드 포커스가 이동하면 핑크 면을 유지한 채 바깥에 파란 링을 더해 주요 행동과 현재 포커스를 동시에 표시합니다. 요청을 보낸 뒤에는 라벨 자리에 진행 표시를 노출하고 처리 중 재클릭을 막습니다. 이에 따라 검수 범위도 색상 일치 여부에서 사용자가 받는 피드백까지 넓어졌습니다.

<figure class="wide-figure ds-demo ds-col">
  <iframe src="{{ '/assets/work/ds/button.html' | relative_url }}" title="버튼 상태와 토큰 미리보기" loading="lazy" style="width:100%;height:520px;border:0;display:block"></iframe>
  <figcaption>Type·Style·Size와 라이트·다크 모드별 버튼 상태 6종. 상태를 선택하면 적용된 토큰이 표시되고, ‘응모하기’를 누르면 처리 중 상태를 확인할 수 있습니다. (<a href="{{ '/assets/work/ds/button.html' | relative_url }}">새 창에서 열기</a>)</figcaption>
</figure>

### 5. 데이터 테이블의 시각 요소와 조작 영역 분리

운영 화면의 데이터 테이블은 반복해서 조작하는 컴포넌트입니다. 열 너비 조절 경계는 보이는 선 3px과 포인터 인식 영역 16px로 분리해, 표 안의 선을 굵게 하지 않고도 조작 정확도를 확보했습니다. 정렬은 헤더 호버 상태와 정렬 방향(미정렬·오름차순·내림차순)을 별도 속성으로 관리하고, 셀은 읽기·선택·입력·이미지 확인 용도에 따라 유형을 나눴습니다.

<figure class="wide-figure ds-demo ds-col">
  <iframe src="{{ '/assets/work/ds/table.html' | relative_url }}" title="데이터 테이블 열 너비 조절 미리보기" loading="lazy" style="width:100%;height:440px;border:0;display:block"></iframe>
  <figcaption>열 경계를 드래그해 너비를, 헤더를 눌러 정렬 방향을 바꿀 수 있습니다. ‘잡을 수 있는 영역 보기’를 켜면 16px 조작 영역이 표시됩니다. 데이터 테이블은 작업 중인 컴포넌트입니다. (<a href="{{ '/assets/work/ds/table.html' | relative_url }}">새 창에서 열기</a>)</figcaption>
</figure>

### 6. 사람과 LLM에 맞춘 문서 분리

웹 가이드는 사람이 보고 조작하며 이해하도록 만든 문서여서 미리보기와 스타일 코드의 비중이 높고, LLM이 규칙만 추출하기 어렵습니다. 반면 LLM용 규칙 문서를 따로 작성하면 값이 다시 한 곳에 복제됩니다.

그래서 판단이 필요한 내용과 소스에서 생성할 수 있는 내용을 분리했습니다. `llms.txt`가 파일 열람 순서를 안내하고, 토큰 값과 컴포넌트 명세는 소스에서 파일로 자동 생성합니다. 직접 작성하는 문서는 선택 기준, 금지 사항, 검수 기준을 담은 `design.md` 하나로 제한해 수작업 문서와 소스가 어긋날 범위를 최소화했습니다.

<figure class="wide-figure ds-table ds-col">
  <div class="scroll"><table><colgroup><col style="width:30%"><col style="width:46%"><col style="width:24%"></colgroup><thead><tr><th>파일</th><th>내용</th><th>작성 방식</th></tr></thead><tbody><tr><td><code>llms.txt</code></td><td>LLM용 사이트 안내, 파일 열람 순서</td><td>자동 생성</td></tr><tr><td><code>design.md</code></td><td>선택 기준, 금지 사항과 대체 방법, 검수 기준</td><td><b>직접 작성</b></td></tr><tr><td><code>tokens.json</code> · <code>tokens.css</code></td><td>색·타이포그래피·반경·간격 값 (라이트·다크)</td><td>토큰 소스에서 생성</td></tr><tr><td><code>components.json</code></td><td>컴포넌트 목록, 속성, 사용 예시, 디자인·코드 속성명 대응</td><td>컴포넌트 명세에서 생성</td></tr><tr><td><code>icons.json</code></td><td>아이콘 이름 목록</td><td>아이콘 세트에서 생성</td></tr></tbody></table></div>
  <figcaption>LLM에 제공하는 파일 6종. 직접 작성하는 문서는 <code>design.md</code> 하나이며, 나머지는 소스가 바뀌면 함께 재생성됩니다.</figcaption>
</figure>

### 7. 정본 위치 명시

파일을 분리해도 `design.md`에 수치가 남아 있으면 소스와 어긋날 수 있습니다. 그래서 문서 첫머리에 항목별 정본 위치를 명시하고, 문서와 소스가 다르면 소스를 따르도록 규정했습니다. 토큰 값은 토큰 소스, 컴포넌트 속성은 컴포넌트 타입과 `components.json`, 사용 규칙은 `design.md`가 정본입니다.

규칙이 충돌할 때의 우선순위도 함께 정했습니다. 버튼 값이 바뀌어도 문서를 수정할 필요가 없고, 작업 시작 시 서피스(Consumer 또는 Internal)를 선언하면 기본 크기, 정보 밀도, 모달 방식이 함께 결정됩니다.

<figure class="wide-figure ds-table ds-col">
  <div class="scroll"><table><colgroup><col style="width:30%"><col style="width:44%"><col style="width:26%"></colgroup><thead><tr><th>항목</th><th>정본</th><th>design.md의 역할</th></tr></thead><tbody><tr><td>토큰 값 (색·타이포그래피·반경·간격)</td><td>토큰 소스(Figma Vol.2와 동일) → <code>tokens.json</code> · <code>tokens.css</code></td><td>규칙과 참조</td></tr><tr><td>컴포넌트 API (속성·변형·이벤트)</td><td>컴포넌트 타입 · 가이드 API 섹션 · <code>components.json</code></td><td>요약과 대응표</td></tr><tr><td>사용 규칙 (조건·이유·금지)</td><td><b>design.md</b></td><td>—</td></tr></tbody></table></div>
  <figcaption><code>design.md</code> 첫머리의 정본 위치 표. 규칙이 충돌하면 접근성·안전 → 토큰·스케일 → Do/Don't → 컴포넌트 API → 시각적 선호 순으로 적용합니다.</figcaption>
</figure>

### 8. 상시 규칙과 선택 로드 구조

`design.md`는 서피스, 색, 간격, 타이포그래피, 반경, 버튼, 모션, 아이콘, 접근성 등 15개 절로 구성됩니다. 전체를 매번 읽게 하면 현재 작업과 무관한 규칙이 컨텍스트를 차지합니다.

이에 따라 문서 맨 앞에 7개 규칙으로 구성한 Agent Rules Card를 두고, LLM이 이 영역만 상시 로드하도록 했습니다. 재구현 금지, 시맨틱 토큰 사용, 상태색 고정, 라이트 모드 우선, 그라데이션과 패키지 컴포넌트 재정의 금지처럼 모든 화면에 예외 없이 적용되는 항목입니다. 나머지 절(Setup·Components·Recipes·Surfaces·Tokens·Accessibility·Automation)은 해당 작업에서만 참조하도록 문서에 로드 범위를 명시했습니다.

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

### 9. 판정 가능한 규칙 문장

초기 규칙에는 ‘되도록 피한다’ 같은 권고형 표현이 섞여 있었습니다. 사람은 맥락으로 판단하지만 LLM은 이를 예외 허용으로 해석할 수 있습니다.

권고형 표현은 모두 통과 조건으로 바꿨습니다. ‘화면당 핑크 CTA 정확히 1개’, ‘터치 화면 버튼 48px 이상’처럼 수치로 판정할 수 있게 쓰고, 모든 금지 항목 뒤에는 `→`로 대체 방법을 명시했습니다. 문서 앞에는 강제 규약을 두어 금지(✗) 위반은 반려, 필수(✓)는 통과 조건으로 정하고, 판단이 모호하면 더 엄격한 쪽을 따르며 예외는 컴포넌트 명세에 정의된 값만 인정하도록 했습니다. 반려된 구현의 수정 방법은 문서 안에서 바로 확인할 수 있습니다.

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
  <figcaption>design.md 규칙 적용 전후의 상품 카드를 비교한 예시. 항목을 선택하면 해당 규칙을 위반한 코드와 화면 영역이 표시됩니다. (<a href="{{ '/assets/work/ds/designmd.html' | relative_url }}">새 창에서 열기</a>)</figcaption>
</figure>

### 10. 파일만으로 적용 가능한지 검증

배포 전, LLM이 사이트의 파일만으로 디자인 시스템을 적용할 수 있는지를 기준으로 6개 파일을 점검했습니다. 기존 가이드는 디자인 명세 중심이어서 토큰 기준의 화면 구성은 가능했지만, 코드 구현에 필요한 정보가 세 군데 빠져 있었습니다.

토큰을 쓰려면 패키지 설치와 빌드가 필요했고, 일부 속성은 문서와 코드의 이름이 달랐으며, 컴포넌트 속성은 각 페이지의 화면 코드에 분산되어 있었습니다. 이를 보완하기 위해 `<link>` 한 줄로 쓰는 `tokens.css`를 추가하고, 이름이 다른 속성만 `components.json`에 대응표로 정리했습니다. 19개 컴포넌트의 속성과 사용 예시는 JSON 하나로 통합하고 가이드 페이지와 `components.json`이 같은 파일을 참조하게 해, 페이지 명세와 LLM용 명세가 어긋나지 않는 구조를 만들었습니다.

<figure class="wide-figure ds-table ds-col">
  <div class="scroll"><table><colgroup><col style="width:36%"><col style="width:64%"></colgroup><thead><tr><th>누락된 정보</th><th>보완 방법</th></tr></thead><tbody><tr><td>토큰 사용에 패키지 설치와 빌드 필요</td><td><code>tokens.css</code> 추가. <code>&lt;link&gt;</code> 한 줄로 빌드 없이 <code>var(--token-*)</code> 사용, 다크 모드는 상위 요소의 <code>.dark</code>로 전환</td></tr><tr><td>문서와 코드의 속성 이름 불일치<br><small>예: 탭 <code>items</code>·<code>onChange</code> ↔ <code>children</code>·<code>onValueChange</code></small></td><td><code>components.json</code>에 이름이 다른 속성만 대응표로 정리</td></tr><tr><td>컴포넌트 속성이 각 페이지 화면 코드에 분산</td><td>19개 컴포넌트의 속성·사용 예시를 JSON 하나로 통합하고, 가이드 페이지와 <code>components.json</code>이 같은 파일을 참조</td></tr></tbody></table></div>
  <figcaption>파일만으로 적용 가능한지 점검해 찾은 누락 정보 3건과 보완 방법.</figcaption>
</figure>

같은 정보를 MCP 서버로 제공하는 방식도 검토했지만, 연결과 설정 과정이 필요해 LLM 사용에 익숙하지 않은 구성원에게는 진입 장벽이 높았습니다. 그래서 URL만 전달하면 바로 읽을 수 있는 정적 파일 형태로 배포했습니다.

## 결과

시안에 없던 상호작용 상태는 컴포넌트별 6가지 상태로 정의했고, 밀도가 다른 두 서피스는 공통 기준과 서피스별 기준으로 나눠 하나의 시스템에 통합했습니다. 디자이너가 참여하지 않는 작업에서는 `design.md`가 선택 기준을, 소스에서 생성된 파일이 값과 컴포넌트 명세를 제공합니다.

사업운영팀은 디자이너 없이 LLM으로 재고 할당·배송 요청 운영 툴을 제작했습니다. 별도 시안 없이 만든 화면이지만 사이드바, 탭, 데이터 테이블로 구성된 Internal 서피스 구조와 메이크스타의 색·상태 규칙을 따릅니다.

{% include figure.html src="/assets/work/makestar-ds-ops-tool.png" alt="사업운영팀이 만든 재고 할당 운영 툴의 고객 특이사항 화면. 사이드바, 탭, 검색 필드, 데이터 테이블로 구성되어 있고 고객 정보는 흐리게 가려져 있다" caption="사업운영팀이 디자이너 없이 제작한 운영 툴의 고객 특이사항 화면. 고객 정보는 블러 처리했습니다." width="text" zoom=true iw=2880 ih=1800 %}

디자이너는 Figma, 구현자는 웹 가이드, LLM은 `design.md`에서 같은 상태와 규칙을 확인합니다. [메이크스타 디자인 시스템 가이드](https://makestar-ds-docs.vercel.app/) · [design.md](https://makestar-ds-docs.vercel.app/design.md)

## 정량적 결과

<figure class="wide-figure ds-stats ds-col" aria-label="메이크스타 디자인 시스템 Vol.2의 핵심 지표">
  <div><strong>19</strong><span>웹 가이드 컴포넌트</span><small>상태별 예시 포함</small></div>
  <div><strong>60+</strong><span>시맨틱 토큰</span><small>라이트·다크 공통 이름</small></div>
  <div><strong>6</strong><span>LLM용 파일</span><small>직접 작성 1, 자동 생성 5</small></div>
  <div><strong>7</strong><span>상시 로드 규칙</span><small>Agent Rules Card</small></div>
</figure>

## 한계와 다음 단계

- 문서 기반 규칙은 LLM의 준수 여부에 의존합니다. 색상값 직접 입력처럼 기계적으로 판정할 수 있는 규칙은 린트 등 자동 검사로 옮길 계획입니다.
- 규칙 준수 정도를 측정하는 지표가 없습니다. 위반 건수 집계 등으로 정량 기준을 마련할 계획입니다.
- 데이터 테이블과 타임피커는 작업 중입니다.

코드 라이브러리를 처음 구축한 과정은 [Design System 구축기]({{ '/blog/design-system/' | relative_url }})에 정리했습니다.

<script>
addEventListener('message', e => {
  const h = e.data && e.data.dsHeight;
  if (h) document.querySelectorAll('.ds-demo iframe').forEach(f => { if (f.contentWindow === e.source) f.style.height = h + 'px'; });
});
</script>
