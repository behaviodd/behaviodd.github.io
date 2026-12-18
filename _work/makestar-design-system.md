---
layout: project
title: 디자이너와 개발자, LLM이 함께 쓰는 디자인 시스템
company: 메이크스타
period: 2025–2026
role: 디자인 토큰과 컴포넌트, 가이드 제작 (디자이너 2명)
order: 1
card_year: "2025~2026"
cover: /assets/work/makestar-ds-cover.png
zoom_cover: true
cover_alt: 메이크스타 디자인 시스템 가이드의 버튼 페이지와 design.md의 Agent Rules Card
description: 메이크스타 커머스와 어드민에 쓰이는 디자인 시스템입니다. 디자이너와 개발자, LLM이 같은 규칙을 읽고 모든 구성원이 메이크스타다운 화면을 만들 수 있게 했습니다.
tags: ["with LLM", "디자인 시스템"]
tint: blue
# 리스트 썸네일: 색 토큰 → 상태 → 컴포넌트 세 벌이 돌아갑니다 (SVG, 확대해도 안 깨짐)
thumb_cycle:
  - ["/assets/work/ds-thumb/color-1.svg", "/assets/work/ds-thumb/color-2.svg", "/assets/work/ds-thumb/color-3.svg"]
  - ["/assets/work/ds-thumb/state-1.svg", "/assets/work/ds-thumb/state-2.svg", "/assets/work/ds-thumb/state-3.svg"]
  - ["/assets/work/ds-thumb/shape-1.svg", "/assets/work/ds-thumb/shape-2.svg", "/assets/work/ds-thumb/shape-3.svg"]
cover_alt_cycle: 분홍, 파랑, 보라 색상 토큰, 버튼의 기본, 포커스, 비활성 상태와 칩, 입력, 카드 컴포넌트
frame: /assets/frames/makestar-design-system.jpg
tldr:
  - "전사에 떨어진 AX 불호령. 바이브 코딩으로 쏟아지는 사내 툴과 디자인 시스템을 모르는 에이전트가 각자 취향대로 그리는 화면."
  - "디자이너와 개발자를 위한 토큰과 컴포넌트, 가이드. 에이전트를 위한 design.md. 디자이너 2명, 기여도 70%."
  - "컴포넌트 19종과 시맨틱 토큰 215개. 디자이너 없이 만든 운영 툴에도 입혀진 메이크스타의 디자인."
---

메이크스타 디자인 시스템 Vol.2는 커머스와 운영 어드민을 한 벌의 토큰과 컴포넌트로 묶은 디자인 시스템입니다. [메이크스타 공식몰](https://www.makestar.com/)의 상품 상세부터 결제와 마이페이지, 운영 어드민까지 모든 화면이 이 시스템으로 만들어집니다.

원래 이 시스템을 읽는 사람은 디자이너와 개발자였습니다. 지금은 하나가 더 있습니다. 구성원들의 AI 에이전트입니다.

## 모두가 바이브 코딩을 시작한 날

어느 날 전사에 AX 바람이 불었습니다. AX팀이 새로 생겼고 매주 목요일에는 AI Thursday 스터디가 열렸습니다. 얼마 지나지 않아 사내 곳곳에서 바이브 코딩으로 만든 업무용 툴이 우후죽순 생겨났습니다.

반가운 일이었습니다. 화면만 빼면요. Figma 시안은 사라지고 구성원마다 에이전트가 제 취향대로 화면을 그렸습니다. 디자인 시스템이 있는 줄 모르는 구성원도 있었고 알아도 크게 중요하지 않다고 여기는 구성원도 있었습니다.

메이크스타의 프로덕트 디자이너는 4명입니다. 디자인 시스템을 주로 만드는 사람은 그중 둘입니다. 두 사람이 모든 구성원의 툴을 하나하나 검수할 수는 없었습니다. 디자이너가 없는 자리에서도 규칙이 전달되어야 했습니다.

## 원래 있던 숙제

에이전트 이전에도 풀리지 않던 문제가 있었습니다. 개발자가 구현한 디자인 시스템은 한 번에 디자인 검수를 통과하는 일이 거의 없었습니다. 모션의 속도나 스켈레톤의 모양처럼 말로도 문서로도 설명하기 애매한 것들이 특히 그랬습니다.

사람에게도 전달이 어려운 규칙을 에이전트에게 전달해야 했습니다. 그래서 규칙을 두 가지 방향으로 정리했습니다. 사람이 보고 만지며 이해하는 가이드, 그리고 LLM이 읽고 판정할 수 있는 문서입니다.

## 어드민과 커머스, 규칙을 둘로

구성원이 주로 만드는 건 어드민 화면입니다. 그래서 어드민의 레이아웃은 한 가지로 고정했습니다.

커머스 화면은 원래 디자이너만 손대는 영역이었습니다. 그러다 사업부가 이벤트 페이지나 기획전을 직접 만들 수 있게 되었습니다. 사용자 화면은 레이아웃의 자유를 어느 정도 주는 대신 컴포넌트와 패널 사용 지침을 고정했습니다.

두 화면 모두에 적용하는 기준은 세 줄입니다.

- 토큰은 이름에 적힌 쓰임새로만 쓴다.
- 화면 하나에 대표 CTA는 하나만 둔다.
- 대표 CTA는 메이크스타의 대표 컬러로 칠한다.

<figure class="wide-figure ds-demo ds-col">
  <iframe src="{{ '/assets/work/ds/surface.html' | relative_url }}" title="Internal과 Consumer 서피스 비교 미리보기" loading="lazy" style="width:100%;height:760px;border:0;display:block"></iframe>
</figure>

## 이름만 보고 쓰는 토큰

토큰은 팔레트와 시맨틱 두 층으로 나눴고 컴포넌트에는 시맨틱 토큰만 쓰게 했습니다. 시맨틱 토큰은 글자색(`fg`)과 배경(`bg`), 선(`border`)을 중심으로 surface와 blanket, shadow로 이어집니다.

`--token-border-focused`는 포커스 상태의 테두리 색입니다. 이름만 읽어도 어디에 쓰는지 압니다. 사람에게도 편하지만 에이전트에게 특히 중요합니다. 에이전트는 색 대신 이름을 읽고 토큰을 고르기 때문입니다.

<figure class="wide-figure ds-col">
  <a href="{{ '/assets/work/makestar-token-names.png' | relative_url }}"><img src="{{ '/assets/work/makestar-token-names.png' | relative_url }}" alt="메이크스타 컬러 가이드의 토큰 이름 구조와 전경, 배경, 포커스 테두리 예시" loading="lazy"></a>
  <figcaption>색상 토큰 이름은 역할을 기준으로 구성하고, 필요한 경우 브랜드와 상태를 덧붙입니다.</figcaption>
</figure>

## 1px이 모이면

컬러 다음으로 많이 쓰는 값은 패딩과 간격입니다. 1px씩 어긋난 간격도 화면이 여러 장 모이면 금방 티가 납니다. 간격도 컬러처럼 스케일을 먼저 정하고 단계마다 쓰는 조건을 토큰으로 만들었습니다. 모서리 반경은 4, 8, 12, 16과 원형으로 정했고 그림자는 툴팁과 토스트, 드롭다운, 다이얼로그처럼 떠 있는 요소에만 씁니다.

<figure class="wide-figure ds-col">
  <div class="ds-shots">
    <a href="{{ '/assets/work/ds-objects/radius.png' | relative_url }}"><img src="{{ '/assets/work/ds-objects/radius.png' | relative_url }}" alt="Figma 오브젝트 스타일 가이드의 Radius 페이지. 4, 8, 12, 16과 원형 반경을 쓰는 컴포넌트 예시와 설명" loading="lazy"></a>
    <a href="{{ '/assets/work/ds-objects/shadow.png' | relative_url }}"><img src="{{ '/assets/work/ds-objects/shadow.png' | relative_url }}" alt="Figma 오브젝트 스타일 가이드의 Drop Shadow 페이지. 그림자를 쓰는 툴팁, 토스트, 드롭다운, 다이얼로그 예시와 적용 기준" loading="lazy"></a>
  </div>
  <figcaption>Figma 오브젝트 스타일 가이드의 Radius와 Drop Shadow 페이지. 이미지를 누르면 원본이 열립니다.</figcaption>
</figure>

## 말로 설명이 안 되는 것들

가장 애먹은 건 모션입니다. “조금 더 부드럽게”는 사람마다 다르게 읽힙니다. 그래서 숫자로 정했습니다.

이징은 4종, 지속 시간은 4단계입니다. 기본은 200ms입니다. 들어올 때는 `ease-out`, 나갈 때는 `ease-in`을 쓰고 색이나 불투명도만 바뀌면 `linear`를 씁니다. 이동 거리가 길고 크기가 클수록 시간을 늘리고 퇴장은 등장보다 짧게 합니다.

접근성 기준도 같이 정했습니다. 동작 줄이기(`prefers-reduced-motion: reduce`)를 켠 사용자에게는 큰 이동과 확대, 패럴랙스 대신 불투명도 전환이나 즉시 전환을 보여 줍니다. 깜빡임은 초당 3회를 넘지 않습니다. 모션만으로 뜻을 전하지 않고 글자나 아이콘, 색 같은 멈춰 있는 단서를 함께 둡니다.

<figure class="wide-figure ds-col">
  <div class="ds-shots ds-shots--one"><a href="{{ '/assets/work/ds-objects/motion.png' | relative_url }}"><img src="{{ '/assets/work/ds-objects/motion.png' | relative_url }}" alt="Figma 오브젝트 스타일 가이드의 Motion 페이지. 모션 원칙 4가지, 이징 곡선 4종, 지속 시간 4단계" loading="lazy"></a></div>
  <figcaption>Motion 페이지의 원칙과 이징, 지속 시간. 값은 Figma 변수 컬렉션 Motion에 등록해 컴포넌트가 참조합니다.</figcaption>
</figure>

로딩 표시는 아는 정보에 따라 고릅니다. 진행률을 알면 Progress, 레이아웃을 알면 Skeleton, 둘 다 모르면 Spinner입니다. 0.3초 안에 끝나는 작업에는 아무것도 보여 주지 않습니다.

<figure class="wide-figure ds-col">
  <div class="ds-shots">
    <a href="{{ '/assets/work/ds-objects/skeleton.png' | relative_url }}"><img src="{{ '/assets/work/ds-objects/skeleton.png' | relative_url }}" alt="Figma 오브젝트 스타일 가이드의 Skeleton 페이지. 텍스트, 원형, 사각, 둥근 사각, 조합 프리미티브" loading="lazy"></a>
    <a href="{{ '/assets/work/ds-objects/spinner.png' | relative_url }}"><img src="{{ '/assets/work/ds-objects/spinner.png' | relative_url }}" alt="Figma 오브젝트 스타일 가이드의 Spinner 페이지. 구조, 크기, 색상 토큰, 배치, 사용 조건" loading="lazy"></a>
  </div>
  <figcaption>Skeleton과 Spinner 페이지. 프리미티브 구성과 크기, 배치, 사용 조건을 정의했습니다.</figcaption>
</figure>

## 가장 많이 누르는 버튼부터

컴포넌트 상태는 가장 많이 쓰는 버튼부터 정의했습니다. `취소`와 `응모하기`가 나란히 있으면 주요 행동인 `응모하기`만 핑크로 칠합니다. 키보드로 포커스가 옮겨 오면 핑크는 그대로 두고 바깥에 파란 링을 두릅니다. 무엇이 주요 행동인지와 지금 어디에 있는지를 한 번에 보여 줍니다.

<figure class="wide-figure ds-demo ds-col">
  <iframe src="{{ '/assets/work/ds/button.html' | relative_url }}" title="버튼 상태와 토큰 미리보기" loading="lazy" style="width:100%;height:520px;border:0;display:block"></iframe>
  <figcaption>Type, Style, Size와 라이트, 다크 모드별 버튼 상태 6종. 상태를 선택하면 적용된 토큰이 표시되고, ‘응모하기’를 누르면 처리 중 상태를 확인할 수 있습니다. (<a href="{{ '/assets/work/ds/button.html' | relative_url }}">새 창에서 열기</a>)</figcaption>
</figure>

## 하루 종일 만지는 표

운영 화면에서 가장 오래 만지는 건 데이터 테이블입니다. 열 너비를 조절하는 경계는 눈에 보이는 선 3px과 포인터가 잡히는 영역 16px로 나눴습니다. 표의 선을 굵게 만들지 않고도 정확히 잡을 수 있습니다. 정렬은 헤더의 호버 상태와 정렬 방향을 따로 관리하고 셀은 읽기와 선택, 입력, 이미지 확인 용도로 나눴습니다.

<figure class="wide-figure ds-demo ds-col">
  <iframe src="{{ '/assets/work/ds/table.html' | relative_url }}" title="데이터 테이블 열 너비 조절 미리보기" loading="lazy" style="width:100%;height:440px;border:0;display:block"></iframe>
  <figcaption>열 경계를 드래그해 너비를, 헤더를 눌러 정렬 방향을 바꿀 수 있습니다.</figcaption>
</figure>

## 사람이 읽는 문서, LLM이 읽는 문서

웹 가이드는 사람이 보고 눌러 보며 이해하도록 만든 문서입니다. 미리보기와 스타일 코드가 대부분이라 LLM이 여기서 규칙만 골라내기는 어렵습니다.

그래서 문서를 나눴습니다. 판단이 필요한 내용은 사람이 쓰고 소스에서 만들 수 있는 내용은 자동으로 만듭니다. 손으로 쓰는 문서는 `design.md` 하나뿐입니다. 선택 기준과 금지 사항, 검수 기준이 들어 있습니다. 토큰 값과 컴포넌트 명세는 소스가 바뀌면 파일도 다시 만들어집니다.

<figure class="wide-figure ds-table ds-col">
  <div class="scroll"><table><colgroup><col style="width:30%"><col style="width:46%"><col style="width:24%"></colgroup><thead><tr><th>파일</th><th>내용</th><th>작성 방식</th></tr></thead><tbody><tr><td><code>llms.txt</code></td><td>LLM용 사이트 안내, 파일 열람 순서</td><td>자동 생성</td></tr><tr><td><code>design.md</code></td><td>선택 기준, 금지 사항과 대체 방법, 검수 기준</td><td><b>직접 작성</b></td></tr><tr><td><code>tokens.json</code> · <code>tokens.css</code></td><td>컬러, 타이포그래피, 반경, 간격 값</td><td>토큰 소스에서 생성</td></tr><tr><td><code>components.json</code></td><td>컴포넌트 목록, 속성, 사용 예시, 디자인과 코드의 속성명 대응</td><td>컴포넌트 명세에서 생성</td></tr><tr><td><code>icons.json</code></td><td>아이콘 이름 목록</td><td>아이콘 세트에서 생성</td></tr></tbody></table></div>
  <figcaption>LLM에 제공하는 파일 6종. 직접 작성하는 문서는 <code>design.md</code> 하나이며, 나머지는 소스가 바뀌면 함께 재생성됩니다.</figcaption>
</figure>

파일을 나눠도 `design.md`에 값이 따로 적혀 있으면 소스와 어긋날 수 있습니다. 그래서 `llms.txt` 첫머리에 항목별 소스 위치를 적고 둘이 다르면 소스를 따르라고 못 박았습니다.

MCP 서버로 제공하는 방법도 검토했습니다. 연결하고 설정하는 과정이 LLM에 익숙하지 않은 구성원에게는 높은 문턱이었습니다. 그래서 URL만 건네면 바로 읽히는 정적 파일로 배포했습니다.

## 20억 토큰

`design.md`는 서피스와 색, 간격, 타이포그래피, 반경, 버튼, 모션, 아이콘, 접근성까지 15개 절입니다. 에이전트가 매번 전부 읽으면 지금 작업과 상관없는 규칙까지 읽느라 토큰을 무시무시하게 먹습니다. 어느 날 보니 20억 토큰이 쌓여 있었습니다.

{% include figure.html src="/assets/work/ds/token-cost-chat.png" alt="사내 메신저에 남긴 메시지: 와! 디자이너 토큰보다 싸다!" width="narrow" iw=580 ih=108 %}

그래서 문서 맨 앞에 규칙 7개짜리 Agent Rules Card를 두고 에이전트가 이것만 항상 읽게 했습니다. 재구현 금지, 시맨틱 토큰만 사용, 상태색 고정, 라이트 모드 우선, 그라데이션과 패키지 컴포넌트 재정의 금지처럼 모든 화면에 예외 없이 걸리는 규칙입니다. 나머지 절은 필요할 때만 불러옵니다.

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

## ‘되도록’은 허락이다

처음 쓴 규칙에는 ‘되도록 피한다’ 같은 말이 섞여 있었습니다. 사람은 맥락을 보고 판단합니다. LLM은 이걸 예외를 허락한다는 뜻으로 읽습니다.

그래서 권하는 말을 모두 통과 조건으로 바꿨습니다. ‘화면당 핑크 CTA 정확히 1개’, ‘터치 화면 버튼 48px 이상’처럼 숫자로 판정할 수 있게 썼습니다. 금지 항목 뒤에는 `→`로 대신 쓸 방법을 붙였습니다. 금지(✗)를 어기면 반려, 필수(✓)를 지키면 통과입니다. 판단이 애매하면 더 엄격한 쪽을 따르고 예외는 컴포넌트 명세에 적힌 값만 인정합니다.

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

## 디자이너 없이 나온 화면

지금 디자인 시스템은 컴포넌트 19종과 시맨틱 토큰 215개입니다. 시안에 없던 상호작용 상태는 컴포넌트마다 6가지로 정의했습니다. 밀도가 다른 어드민과 커머스는 공통 기준과 서피스별 기준으로 나눠 한 시스템에 담았습니다.

아래는 사업운영팀이 디자이너 없이 만든 운영 툴입니다. 사이드바와 탭, 검색 필드, 데이터 테이블이 모두 시스템의 것입니다.

{% include figure.html src="/assets/work/makestar-ds-ops-tool.png" alt="사업운영팀이 만든 재고 할당 운영 툴의 고객 특이사항 화면. 사이드바, 탭, 검색 필드, 데이터 테이블로 구성되어 있고 고객 정보는 흐리게 가려져 있다" caption="사업운영팀이 디자이너 없이 제작한 운영 툴의 고객 특이사항 화면." width="text" zoom=true iw=2880 ih=1800 %}

디자이너는 Figma에서, 개발자는 웹 가이드에서, 에이전트는 `design.md`에서 같은 규칙을 봅니다. [메이크스타 디자인 시스템 가이드](https://makestar-ds-docs.vercel.app/) · [design.md](https://makestar-ds-docs.vercel.app/design.md)

쓰임새가 적힌 토큰 이름은 사람보다 에이전트에게 더 큰 차이를 만들었습니다. 규칙도 읽는 때를 나눴습니다. 에이전트가 매번 읽는 건 맨 앞의 규칙 7개뿐이고 나머지는 필요할 때만 엽니다. 토큰을 아끼면서도 꼭 지켜야 할 규칙은 빠지지 않습니다.

‘되도록’ 같은 말도 걷어 냈습니다. 사람에게는 친절한 표현이 에이전트에게는 빠져나갈 구멍이었습니다. 그래서 design.md의 규칙은 지켰는지 판정할 수 있는 문장으로 썼습니다.

코드 라이브러리를 처음 만든 이야기는 [Design System 구축기]({{ '/blog/design-system/' | relative_url }})에 따로 썼습니다.

<script>
addEventListener('message', e => {
  const h = e.data && e.data.dsHeight;
  if (h) document.querySelectorAll('.ds-demo iframe').forEach(f => { if (f.contentWindow === e.source) f.style.height = h + 'px'; });
});
</script>
