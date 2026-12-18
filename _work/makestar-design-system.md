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
  - "전사 AX 전환 뒤 늘어난 바이브 코딩 사내 툴. 디자인 시스템을 모르는 에이전트가 각자 다르게 만든 화면."
  - "디자이너와 개발자를 위한 토큰과 컴포넌트, 가이드. 에이전트를 위한 design.md. 디자이너 2명, 기여도 70%."
  - "컴포넌트 19종과 시맨틱 토큰 215개. 디자이너 없이 만든 운영 툴에도 적용된 메이크스타 디자인 시스템."
---

메이크스타 디자인 시스템 Vol.2는 커머스와 운영 어드민을 한 벌의 토큰과 컴포넌트로 묶은 디자인 시스템입니다. [메이크스타 공식몰](https://www.makestar.com/)의 상품 상세부터 결제와 마이페이지, 운영 어드민까지 모든 화면이 이 시스템으로 만들어집니다.

처음에는 디자이너와 개발자가 이 시스템을 읽었습니다. 지금은 구성원들의 AI 에이전트도 읽습니다.

## 사내 툴이 늘어난 배경

회사가 AX 전환을 시작하면서 AX팀이 새로 생겼고, 매주 목요일에는 AI Thursday 스터디가 열렸습니다. 이후 여러 팀에서 바이브 코딩으로 업무용 툴을 만들기 시작했습니다.

이 툴들은 Figma 시안 없이 만들어졌고, 구성원마다 에이전트가 다른 스타일로 화면을 만들었습니다. 디자인 시스템이 있는 줄 모르는 구성원도 있었고 알아도 크게 중요하지 않다고 여기는 구성원도 있었습니다.

메이크스타의 프로덕트 디자이너는 4명입니다. 디자인 시스템을 주로 만드는 사람은 그중 두 명입니다. 두 사람이 모든 구성원의 툴을 하나씩 검수할 수는 없었습니다. 그래서 디자이너가 검수하지 않아도 규칙이 지켜지게 해야 했습니다.

## 개발 구현과 디자인 검수

에이전트를 쓰기 전에도 문제가 있었습니다. 개발자가 구현한 디자인 시스템 컴포넌트는 한 번에 디자인 검수를 통과하는 경우가 드물었습니다. 모션의 속도나 스켈레톤의 모양처럼 문서로 설명하기 어려운 부분에서 특히 그랬습니다.

사람에게도 전달하기 어려운 규칙을 에이전트에게도 전달해야 했습니다. 그래서 규칙을 두 가지 형태로 정리했습니다. 사람이 직접 보고 눌러 보며 이해하는 가이드와 LLM이 읽고 판정할 수 있는 문서입니다.

## 어드민과 커머스의 규칙

구성원이 주로 만드는 것은 어드민 화면입니다. 그래서 어드민의 레이아웃은 한 가지로 고정했습니다.

커머스 화면은 원래 디자이너만 손대는 영역이었습니다. 그러다 사업부가 이벤트 페이지나 기획전을 직접 만들 수 있게 되었습니다. 사용자 화면은 레이아웃을 어느 정도 자유롭게 두고 컴포넌트와 패널 사용 지침을 고정했습니다.

두 화면 모두에 적용하는 기준은 세 줄입니다.

- 토큰은 이름에 적힌 쓰임새로만 쓴다.
- 화면 하나에 대표 CTA는 하나만 둔다.
- 대표 CTA는 메이크스타의 대표 컬러로 칠한다.

<figure class="wide-figure ds-demo ds-col">
  <iframe src="{{ '/assets/work/ds/surface.html' | relative_url }}" title="Internal과 Consumer 서피스 비교 미리보기" loading="lazy" style="width:100%;height:760px;border:0;display:block"></iframe>
</figure>

## 이름만 보고 쓰는 토큰

토큰은 팔레트와 시맨틱 두 층으로 나눴고 컴포넌트에는 시맨틱 토큰만 쓰게 했습니다. 시맨틱 토큰은 글자색(`fg`)과 배경(`bg`), 선(`border`)을 중심으로 surface와 blanket, shadow로 이어집니다.

`--token-border-focused`는 포커스 상태의 테두리 색입니다. 이름만 읽어도 어디에 쓰는지 알 수 있습니다. 에이전트는 색 값 대신 이름을 읽고 토큰을 고르기 때문에 이 규칙이 특히 필요했습니다.

<figure class="wide-figure ds-col">
  <a href="{{ '/assets/work/makestar-token-names.png' | relative_url }}"><img src="{{ '/assets/work/makestar-token-names.png' | relative_url }}" alt="메이크스타 컬러 가이드의 토큰 이름 구조와 전경, 배경, 포커스 테두리 예시" loading="lazy"></a>
  <figcaption>색상 토큰 이름은 역할을 기준으로 구성하고, 필요한 경우 브랜드와 상태를 덧붙입니다.</figcaption>
</figure>

## 간격과 반경, 그림자

컬러 다음으로 많이 쓰는 값은 패딩과 간격입니다. 1px씩 어긋난 간격도 화면이 여러 장 모이면 눈에 띕니다. 간격도 컬러처럼 스케일을 먼저 정하고 단계마다 쓰는 조건을 토큰으로 만들었습니다. 모서리 반경은 4, 8, 12, 16과 원형으로 정했고 그림자는 툴팁과 토스트, 드롭다운, 다이얼로그처럼 떠 있는 요소에만 씁니다.

<figure class="wide-figure ds-col">
  <div class="ds-shots">
    <a href="{{ '/assets/work/ds-objects/radius.png' | relative_url }}"><img src="{{ '/assets/work/ds-objects/radius.png' | relative_url }}" alt="Figma 오브젝트 스타일 가이드의 Radius 페이지. 4, 8, 12, 16과 원형 반경을 쓰는 컴포넌트 예시와 설명" loading="lazy"></a>
    <a href="{{ '/assets/work/ds-objects/shadow.png' | relative_url }}"><img src="{{ '/assets/work/ds-objects/shadow.png' | relative_url }}" alt="Figma 오브젝트 스타일 가이드의 Drop Shadow 페이지. 그림자를 쓰는 툴팁, 토스트, 드롭다운, 다이얼로그 예시와 적용 기준" loading="lazy"></a>
  </div>
  <figcaption>Figma 오브젝트 스타일 가이드의 Radius와 Drop Shadow 페이지. 이미지를 누르면 원본이 열립니다.</figcaption>
</figure>

## 모션과 로딩

정의하기 가장 어려웠던 것은 모션입니다. “조금 더 부드럽게”는 사람마다 다르게 이해합니다. 그래서 숫자로 정했습니다.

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

## 버튼 상태

컴포넌트 상태는 가장 많이 쓰는 버튼부터 정의했습니다. `취소`와 `응모하기`가 나란히 있으면 주요 행동인 `응모하기`만 핑크로 칠합니다. 키보드로 포커스가 옮겨 오면 핑크는 그대로 두고 바깥에 파란 링을 표시합니다. 주요 행동과 현재 포커스 위치를 함께 보여 주기 위해서입니다.

<figure class="wide-figure ds-demo ds-col">
  <iframe src="{{ '/assets/work/ds/button.html' | relative_url }}" title="버튼 상태와 토큰 미리보기" loading="lazy" style="width:100%;height:520px;border:0;display:block"></iframe>
  <figcaption>Type, Style, Size와 라이트, 다크 모드별 버튼 상태 6종. 상태를 선택하면 적용된 토큰이 표시되고, ‘응모하기’를 누르면 처리 중 상태를 확인할 수 있습니다. (<a href="{{ '/assets/work/ds/button.html' | relative_url }}">새 창에서 열기</a>)</figcaption>
</figure>

## 데이터 테이블

운영 화면에서 가장 많이 쓰는 컴포넌트는 데이터 테이블입니다. 열 너비를 조절하는 경계는 눈에 보이는 선 3px과 포인터가 잡히는 영역 16px로 나눴습니다. 표의 선을 굵게 만들지 않아도 경계를 정확히 잡을 수 있습니다. 정렬은 헤더의 호버 상태와 정렬 방향을 따로 관리하고 셀은 읽기와 선택, 입력, 이미지 확인 용도로 나눴습니다.

<figure class="wide-figure ds-demo ds-col">
  <iframe src="{{ '/assets/work/ds/table.html' | relative_url }}" title="데이터 테이블 열 너비 조절 미리보기" loading="lazy" style="width:100%;height:440px;border:0;display:block"></iframe>
  <figcaption>열 경계를 드래그해 너비를, 헤더를 눌러 정렬 방향을 바꿀 수 있습니다.</figcaption>
</figure>

## 사람이 읽는 문서, LLM이 읽는 문서

웹 가이드는 사람이 보고 눌러 보며 이해하도록 만든 문서입니다. 미리보기와 스타일 코드가 대부분이라 LLM이 여기서 규칙만 골라내기는 어렵습니다.

그래서 문서를 나눴습니다. 판단이 필요한 내용은 사람이 쓰고, 소스에서 만들 수 있는 내용은 자동으로 생성합니다. 손으로 쓰는 문서는 `design.md` 하나뿐입니다. 선택 기준과 금지 사항, 검수 기준이 들어 있습니다. 토큰 값과 컴포넌트 명세는 소스가 바뀌면 파일도 다시 만들어집니다.

<figure class="wide-figure ds-table ds-col">
  <div class="scroll"><table><colgroup><col style="width:30%"><col style="width:46%"><col style="width:24%"></colgroup><thead><tr><th>파일</th><th>내용</th><th>작성 방식</th></tr></thead><tbody><tr><td><code>llms.txt</code></td><td>LLM용 사이트 안내, 파일 열람 순서</td><td>자동 생성</td></tr><tr><td><code>design.md</code></td><td>선택 기준, 금지 사항과 대체 방법, 검수 기준</td><td>직접 작성</td></tr><tr><td><code>tokens.json</code>, <code>tokens.css</code></td><td>컬러, 타이포그래피, 반경, 간격 값</td><td>토큰 소스에서 생성</td></tr><tr><td><code>components.json</code></td><td>컴포넌트 목록, 속성, 사용 예시, 디자인과 코드의 속성명 대응</td><td>컴포넌트 명세에서 생성</td></tr><tr><td><code>icons.json</code></td><td>아이콘 이름 목록</td><td>아이콘 세트에서 생성</td></tr></tbody></table></div>
  <figcaption>LLM에 제공하는 파일 6종. 직접 작성하는 문서는 <code>design.md</code> 하나이며, 나머지는 소스가 바뀌면 함께 재생성됩니다.</figcaption>
</figure>

파일을 나눠도 `design.md`에 값이 따로 적혀 있으면 소스와 어긋날 수 있습니다. 그래서 `llms.txt` 첫머리에 항목별 소스 위치를 적고, 둘이 다르면 소스를 따르도록 명시했습니다.

MCP 서버로 제공하는 방법도 검토했습니다. 하지만 연결하고 설정하는 과정이 LLM에 익숙하지 않은 구성원에게는 어려웠습니다. 그래서 URL만 건네면 바로 읽히는 정적 파일로 배포했습니다.

## 항상 읽는 규칙 7개

`design.md`는 서피스와 색, 간격, 타이포그래피, 반경, 버튼, 모션, 아이콘, 접근성까지 15개 절입니다. 에이전트가 매번 전부 읽으면 지금 작업과 관계없는 규칙까지 읽느라 토큰을 많이 씁니다. 사용량을 확인해 보니 20억 토큰이 쌓여 있었습니다.

{% include figure.html src="/assets/work/ds/token-cost-chat.png" alt="사내 메신저에 남긴 메시지: 와! 디자이너 토큰보다 싸다!" width="narrow" iw=580 ih=108 %}

그래서 문서 맨 앞에 규칙 7개짜리 Agent Rules Card를 두고 에이전트가 이것만 항상 읽게 했습니다. 재구현 금지, 시맨틱 토큰만 사용, 상태색 고정, 라이트 모드 우선, 그라데이션과 패키지 컴포넌트 재정의 금지처럼 모든 화면에 예외 없이 걸리는 규칙입니다. 나머지 절은 필요할 때만 불러옵니다.

<details markdown="1" open>
<summary>design.md 일부: 항상 읽는 Agent Rules Card</summary>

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

## 판정할 수 있는 문장

처음 쓴 규칙에는 ‘되도록 피한다’ 같은 표현이 섞여 있었습니다. 사람은 맥락을 보고 판단하지만 LLM은 이런 표현을 예외를 허용한다는 뜻으로 받아들였습니다.

그래서 권하는 말을 모두 통과 조건으로 바꿨습니다. ‘화면당 핑크 CTA 정확히 1개’, ‘터치 화면 버튼 48px 이상’처럼 숫자로 판정할 수 있게 썼습니다. 금지 항목 뒤에는 `→`로 대신 쓸 방법을 붙였습니다. 금지(✗)를 어기면 반려, 필수(✓)를 지키면 통과입니다. 판단이 애매하면 더 엄격한 쪽을 따르고 예외는 컴포넌트 명세에 적힌 값만 인정합니다.

<details markdown="1" open>
<summary>design.md 일부: 서피스 절의 필수 항목과 금지 항목</summary>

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

## 결과

지금 디자인 시스템은 컴포넌트 19종과 시맨틱 토큰 215개입니다. 시안에 없던 상호작용 상태는 컴포넌트마다 6가지로 정의했습니다. 밀도가 다른 어드민과 커머스는 공통 기준과 서피스별 기준으로 나눠 한 시스템에 담았습니다.

아래는 사업운영팀이 디자이너 없이 만든 운영 툴입니다. 사이드바와 탭, 검색 필드, 데이터 테이블이 모두 시스템의 것입니다.

{% include figure.html src="/assets/work/makestar-ds-ops-tool.png" alt="사업운영팀이 만든 재고 할당 운영 툴의 고객 특이사항 화면. 사이드바, 탭, 검색 필드, 데이터 테이블로 구성되어 있고 고객 정보는 흐리게 가려져 있다" caption="사업운영팀이 디자이너 없이 제작한 운영 툴의 고객 특이사항 화면." width="text" zoom=true iw=2880 ih=1800 %}

디자이너는 Figma에서, 개발자는 웹 가이드에서, 에이전트는 `design.md`에서 같은 규칙을 봅니다. [메이크스타 디자인 시스템 가이드](https://makestar-ds-docs.vercel.app/), [design.md](https://makestar-ds-docs.vercel.app/design.md)

토큰 이름에는 쓰임새를 적어 에이전트가 이름만 보고 고를 수 있게 했습니다. 에이전트가 매번 읽는 규칙은 맨 앞의 7개로 줄이고 나머지는 필요할 때만 읽게 했습니다. 꼭 지켜야 할 규칙은 항상 읽히고 토큰 사용량은 줄어듭니다.

‘되도록’ 같은 표현은 모두 뺐습니다. design.md의 규칙은 지켰는지 아닌지 판정할 수 있는 문장으로 썼습니다.

코드 라이브러리를 처음 만든 이야기는 [Design System 구축기]({{ '/blog/design-system/' | relative_url }})에 따로 썼습니다.

<script>
addEventListener('message', e => {
  const h = e.data && e.data.dsHeight;
  if (h) document.querySelectorAll('.ds-demo iframe').forEach(f => { if (f.contentWindow === e.source) f.style.height = h + 'px'; });
});
</script>
