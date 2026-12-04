---
layout: project
title: 메이커와 LLM이 같이 쓰는 디자인 시스템과 UX 라이팅
company: 메이크스타
period: 2025–2026
role: 디자인 토큰·컴포넌트·가이드 제작 (디자이너 2명)
order: 2
card_year: "2025~2026"
cover: /assets/work/makestar-ds-cover.png
zoom_cover: true
cover_alt: 메이크스타 디자인 시스템 가이드의 버튼 페이지와 design.md의 Agent Rules Card
description: 커머스와 어드민을 하나로 묶은 디자인 시스템을 LLM이 읽는 design.md로 옮겨, 디자인·개발 밖의 팀도 AI로 화면과 문구를 만들 때 같은 기준을 쓰게 했습니다.
tags: ["UX 라이팅", "디자인 시스템"]
tint: blue
# 리스트 썸네일: 색 토큰 → 상태 → 컴포넌트 세 벌이 돌아갑니다 (SVG, 확대해도 안 깨짐)
thumb_cycle:
  - ["/assets/work/ds-thumb/color-1.svg", "/assets/work/ds-thumb/color-2.svg", "/assets/work/ds-thumb/color-3.svg"]
  - ["/assets/work/ds-thumb/state-1.svg", "/assets/work/ds-thumb/state-2.svg", "/assets/work/ds-thumb/state-3.svg"]
  - ["/assets/work/ds-thumb/shape-1.svg", "/assets/work/ds-thumb/shape-2.svg", "/assets/work/ds-thumb/shape-3.svg"]
cover_alt_cycle: 분홍·파랑·보라 색상 토큰, 버튼의 기본·포커스·비활성 상태, 칩·입력·카드 컴포넌트
frame: /assets/frames/makestar-design-system.jpg
tldr:
  - "시안만으로는 누른 뒤의 상태를 알 수 없었고, 디자이너 없이 만들어지는 화면과 문구가 팀마다 달라졌습니다."
  - "디자인 토큰·컴포넌트·사용 가이드 제작 (디자이너 2명). UX 라이팅과 5개 언어 번역 지침까지 같은 시스템에 담았습니다."
  - "시맨틱 토큰 60여 개, 운영 용어 151개(5개 언어)를 design.md로 전사 배포. 배송지 화면 감수에서 번역 오류 21건을 찾아 고쳤습니다."
---

## 프로젝트 개요

메이크스타 디자인 시스템 Vol.2는 사용자가 상품을 둘러보고 구매하는 커머스 페이지(Consumer)와 운영자가 주문과 정산을 처리하는 어드민(Internal)을 하나의 토큰과 컴포넌트로 묶은 디자인 시스템입니다. [메이크스타 공식몰](https://www.makestar.com/)의 추천·이벤트·쇼핑·펀딩 페이지부터 장바구니와 결제까지 사이트 전반에서 이 시스템을 사용하고 있습니다. 디자인센터의 디자이너 두 명이 함께 구축했고, 저는 디자인 토큰과 UI 컴포넌트를 만들고 각 컴포넌트를 언제 어떻게 쓸지 정리한 문서를 작성해 배포했습니다.

Figma 라이브러리에서 정한 기준은 LLM과 함께 구현한 웹 가이드와, 사람과 LLM이 함께 읽는 구현·검수 규칙 문서인 `design.md`로 옮겼고, 화면의 생김새뿐 아니라 버튼 라벨과 안내 문구를 쓰는 UX 라이팅 지침과 다섯 개 언어의 번역 지침까지 같은 시스템 안에 담았습니다. 이 글의 미리보기는 모두 가이드의 토큰 값을 그대로 사용해 만들었기 때문에, 화면을 직접 눌러 보며 각 상태를 확인할 수 있습니다.

## 문제 정의

### 시안만으로는 답할 수 없는 상태

사용자가 ‘구매하기’나 ‘응모하기’를 누르면, 응답을 기다리는 동안 화면에는 무엇이 보여야 하고 버튼을 한 번 더 누를 수 있어야 할까요? Figma에서 핑크색 버튼 하나를 골라 배치하는 것만으로는 이 질문에 답하기 어려웠습니다. 시안에는 누르기 전의 모습만 남아 있기 때문에, 키보드로 이동했을 때나 요청을 처리하는 동안의 상태는 구현하는 사람이 그때마다 판단해야 했습니다.

### 밀도가 다른 두 화면

사용자가 휴대폰으로 상품을 고르고 구매할 때는 다음 행동 하나를 쉽게 찾는 것이 중요하지만, 주문을 확인하는 운영자는 데스크톱에서 여러 행을 훑고 값을 비교합니다. 같은 버튼이라도 두 화면에서 확보해야 할 공간과 열리는 창의 방식이 달랐고, 이를 하나의 시스템으로 다루려면 무엇을 같게 하고 무엇을 나눌지부터 정해야 했습니다.

### 화면마다 다른 말로 안내되는 같은 상황

같은 결제 실패와 품절도 화면마다 다른 말투와 다른 단어로 안내되고 있었습니다. ‘처리가 정상적으로 완료되었습니다’와 ‘담았어요’가 한 서비스 안에 섞이면 같은 제품으로 느껴지지 않습니다. 게다가 메이크스타의 사용자는 한국어뿐 아니라 영어, 중국어(간체·번체), 일본어로 같은 화면을 보기 때문에 이 문제는 다섯 배가 됩니다. 국문 문구를 다듬어도 번역에서 단어가 흔들리면 같은 특전이 상품 페이지와 주문서에서 다른 이름으로 불리는데, 어느 쪽이 맞는 표기인지 확인할 곳이 없었습니다.

### 디자이너 없이 만들어지는 화면

회사 전체가 AX로 전환하면서 개발자뿐 아니라 다른 직군의 구성원도 LLM으로 프로토타입을 직접 만들기 시작했습니다. LLM에 시안을 설명하는 방식으로는 만드는 사람마다 색과 간격, 버튼의 개수가 제각각이 될 수 있었습니다. 색이나 간격의 값을 여러 문서에 복사해 두면 값이 바뀔 때마다 문서끼리 어긋나는 문제도 있었습니다.

## 솔루션 과정

네 가지 문제를 해결하기 위해 화면과 문구에서 반복되는 결정을 찾아 기준으로 만들고, 그 기준을 사람과 LLM이 같은 방식으로 읽을 수 있는 형태로 옮기는 것을 목표로 했습니다. **1~5는 화면을, 6~7은 문구를, 8은 그 둘을 디자이너가 없는 자리에서도 쓸 수 있게 만드는 단계입니다.**

### 1. 공통으로 묶을 것과 서피스별로 나눌 것 정하기

먼저 두 화면의 차이를 정리하여, 사용자가 현재 상태를 읽는 기준은 공유하고 화면의 밀도와 관련된 결정만 서피스별로 나누기로 했습니다. 고객용 화면의 기본 버튼 높이는 48px, 내부 도구는 40px으로 정했고, 추가 선택이 필요한 경우에도 모바일에서는 아래에서 열리는 바텀시트를, 데스크톱에서는 다이얼로그를 기본으로 삼았습니다. 반면 토큰과 상태색, 화면당 하나의 핑크 CTA, 파란 포커스 링은 두 화면이 그대로 공유하도록 하여 어느 화면에서든 같은 방식으로 상태를 읽을 수 있게 했습니다.

<figure class="wide-figure ds-demo">
  <iframe src="{{ '/assets/work/ds/surface.html' | relative_url }}" title="Consumer와 Internal 서피스 비교 미리보기" loading="lazy" style="width:100%;height:760px;border:0;display:block"></iframe>
  <figcaption>같은 버튼과 토큰으로 만든 커머스 화면과 운영 화면입니다. 위의 버튼으로 서피스를 바꾸고, ‘구매하기’와 ‘정산 승인’을 눌러 바텀시트와 다이얼로그가 열리는 방식을 비교할 수 있습니다. (<a href="{{ '/assets/work/ds/surface.html' | relative_url }}">새 창에서 열기</a>)</figcaption>
</figure>

### 2. 색이 아니라 쓰임새로 이름 짓기

공유하는 기준을 구현할 때 정확한 색상값을 외우지 않아도 되도록, 토큰 이름에 쓰임새를 담았습니다. 토큰은 팔레트, 시맨틱, 컴포넌트의 3계층으로 나누고, 컴포넌트에서는 전경(`fg`)·면(`bg`)·선(`border`)과 상태를 이름으로 가진 시맨틱 토큰만 쓰도록 했습니다. 예를 들어 `--token-border-focused`는 요소가 포커스를 받았을 때 테두리에 적용할 색이기 때문에, 이름만 보고도 어디에 쓰는 값인지 알 수 있고 다크 모드에서는 같은 이름에 다른 값이 연결됩니다.

<figure class="wide-figure">
  <a href="{{ '/assets/work/makestar-token-names.png' | relative_url }}"><img src="{{ '/assets/work/makestar-token-names.png' | relative_url }}" alt="메이크스타 컬러 가이드의 토큰 이름 구조와 전경·배경·포커스 테두리 예시" loading="lazy"></a>
  <figcaption>가이드의 색상 토큰 이름에는 역할이 들어갑니다. 필요한 경우 브랜드나 상태를 덧붙입니다.</figcaption>
</figure>

### 3. 색 다음에 반복되는 결정 — 모양·깊이·움직임

색 이름을 정하고 나니 매번 다시 묻게 되는 값이 더 있었습니다. 모서리를 얼마나 둥글릴지, 그림자를 넣을지 말지, 전환을 몇 밀리초로 할지입니다. 하나하나는 시안마다 조금씩 달라도 티가 나지 않지만, 쌓이면 화면이 서로 다른 제품처럼 보입니다. 그래서 색과 같은 방식으로 스케일을 정하고 각 단계에 **언제 쓰는지**를 붙였습니다.

반경은 숫자를 네 개로 줄이되 **중첩을 기준으로** 갈랐습니다. 안쪽에 들어가는 요소가 바깥보다 항상 한 단계 작아야 합니다. 컨트롤(8)이 컨테이너(12) 안에 들어가면 두 곡률이 자연스럽게 맞물리고, 반대로 안쪽이 더 둥글면 모서리가 어긋나 보입니다.

<figure class="wide-figure ds-table">
  <div class="scroll"><table><colgroup><col style="width:12%"><col style="width:36%"><col style="width:52%"></colgroup><thead><tr><th>값</th><th>쓰는 곳</th><th>왜 이 값인가</th></tr></thead><tbody><tr><td><code>4</code></td><td>배지 · 체크박스 등 콘텐츠에 밀착된 가장 작은 요소</td><td>면적이 작아 곡률을 키우면 형태가 뭉개집니다. 다른 컴포넌트 안에 중첩되는 일이 많습니다</td></tr><tr><td><code>8</code></td><td>버튼 · 입력 · 툴팁 등 직접 조작하는 컨트롤</td><td>손이 닿는 요소라 모서리를 부드럽게 하되, 컨테이너로 오인되지 않을 만큼만 둥글립니다</td></tr><tr><td><code>12</code></td><td>드롭다운 · 인포박스 · 세그먼트 등 중간 컨테이너</td><td><b>안쪽 컨트롤(8)보다 한 단계 커야</b> 중첩 곡률이 맞물립니다</td></tr><tr><td><code>16</code></td><td>다이얼로그 · 토스트 · 패널 등 화면을 덮는 표면</td><td>곡률을 크게 줘 ‘떠 있음’과 ‘주목’을 시각적으로 전달합니다</td></tr><tr><td><code>원형</code></td><td>라디오 · 토글 · 아바타 · 칩</td><td>위 스케일과 별개로 다룹니다</td></tr></tbody></table></div>
  <figcaption>반경 네 단계와 원형. 안쪽이 바깥보다 한 단계 작다는 규칙 하나로 중첩이 해결됩니다.</figcaption>
</figure>

**그림자는 마지막 수단으로 두었습니다.** 요소를 분리하는 도구에 순서를 매겨 **여백 → 표면 톤 → 1px 헤어라인 → 그림자**로 정하고, 그림자는 "이 표면이 평면 위로 떠 있다"는 뜻일 때만 쓰도록 했습니다. 토큰도 떠오른 표면(`raised`)과 평면을 벗어난 오버레이(`overlay`) 두 단계만 두고, 임의의 blur·offset·색 그림자는 금지했습니다. 그래서 드롭다운·툴팁·다이얼로그·토스트·바텀시트처럼 **잠깐 떴다 닫히는 레이어에만** 그림자가 붙고, 카드나 입력창 같은 정적인 컨테이너는 헤어라인으로 구분됩니다. 다크 모드에서는 어두운 배경에서 그림자가 묻히기 때문에 같은 토큰의 알파를 올리고, 표면도 함께 한 단계 띄웁니다.

모션에는 네 가지 원칙을 먼저 적었습니다 — **목적이 있을 것, 현실의 물리를 따를 것, 작업을 방해하지 않을 것, 같은 의미에는 같은 움직임을 쓸 것.** 그 위에 이징 네 개와 지속 시간 네 개만 남겼습니다. 핵심은 **등장은 `ease-out`, 퇴장은 `ease-in`**이라는 비대칭입니다. 들어올 때는 빠르게 나타나 부드럽게 멈추고, 나갈 때는 천천히 시작해 빠르게 사라집니다. 색이나 불투명도만 바뀔 때는 `linear`로 충분하고, 튀거나 늘어나거나 갑자기 멈추는 곡선은 쓰지 않습니다. 기본값은 `200ms`이고, 이동 거리와 크기가 클수록 길게, 퇴장은 더 짧게 잡습니다.

<figure class="wide-figure ds-table">
  <div class="scroll"><table><colgroup><col style="width:22%"><col style="width:30%"><col style="width:24%"><col style="width:24%"></colgroup><thead><tr><th>이징 토큰</th><th>값</th><th>지속 시간 토큰</th><th>값</th></tr></thead><tbody><tr><td><code>Easing/out</code></td><td><code>cubic-bezier(0, 0, 0.2, 1)</code></td><td><code>Duration/fast</code></td><td>100ms</td></tr><tr><td><code>Easing/in</code></td><td><code>cubic-bezier(0.4, 0, 1, 1)</code></td><td><code>Duration/normal</code></td><td><b>200ms · 기본</b></td></tr><tr><td><code>Easing/in-out</code></td><td><code>cubic-bezier(0.4, 0, 0.2, 1)</code></td><td><code>Duration/moderate</code></td><td>300ms</td></tr><tr><td><code>Easing/linear</code></td><td><code>linear</code></td><td><code>Duration/slow</code></td><td>400ms</td></tr></tbody></table></div>
  <figcaption>이징과 지속 시간은 Figma 변수 컬렉션 "Motion"에 두고, 컴포넌트는 값을 하드코딩하지 않고 이 토큰을 참조합니다.</figcaption>
</figure>

**모션은 접근성 항목이기도 합니다.** 큰 이동과 확대, 패럴랙스는 전정기관 장애가 있는 사용자에게 멀미를 일으킬 수 있습니다. 그래서 `prefers-reduced-motion: reduce`를 켠 사용자에게는 단순 불투명도 전환이나 즉시 전환으로 대체하고, 깜빡임은 초당 3회 이하로 제한했습니다. 무엇보다 **모션이 의미를 전달하는 유일한 수단이 되지 않도록** 텍스트·아이콘·색 같은 정지 단서를 항상 함께 둡니다. 화면이 멈춘 상태로도 이해돼야 한다는 뜻입니다.

기다리는 화면도 같은 방식으로 갈랐습니다. 로딩 표현을 취향으로 고르지 않도록, **무엇을 알고 있느냐**를 기준으로 정했습니다.

<figure class="wide-figure ds-table">
  <div class="scroll"><table><colgroup><col style="width:24%"><col style="width:20%"><col style="width:56%"></colgroup><thead><tr><th>알고 있는 것</th><th>쓰는 것</th><th>메모</th></tr></thead><tbody><tr><td>진행률을 안다</td><td><b>Progress</b></td><td>—</td></tr><tr><td>레이아웃을 안다</td><td><b>Skeleton</b></td><td>실제 컴포넌트와 같은 레이아웃(Stack · Grid)을 재사용해 로딩이 끝나도 콘텐츠가 튀지 않게 합니다</td></tr><tr><td>둘 다 모른다</td><td><b>Spinner</b></td><td>한 화면에 하나만 둡니다. 크기는 인라인 16 · 콘텐츠 24 · 페이지 32</td></tr><tr><td>0.3초 안에 끝난다</td><td><b class="x">표시하지 않는다</b></td><td>—</td></tr></tbody></table></div>
  <figcaption>로딩은 취향이 아니라 조건으로 정합니다. 스켈레톤은 텍스트·원형·사각·둥근 사각·조합 다섯 가지 프리미티브로 나눠 실제 레이아웃에 맞춰 조립합니다.</figcaption>
</figure>

### 4. 버튼은 누른 뒤의 상태까지 설계하기

값의 체계를 세운 뒤에는 가장 자주 쓰이는 버튼부터 상태를 하나씩 정의했습니다. ‘취소’와 ‘응모하기’처럼 두 버튼이 나란히 있을 때는 주요 행동인 ‘응모하기’만 핑크색으로 채우고, 키보드로 그 버튼에 이동하면 핑크색은 그대로 두고 바깥에 파란 링을 더하여 가장 중요한 행동과 지금 실행할 행동을 동시에 확인할 수 있도록 했습니다. 요청을 보낸 뒤에는 라벨 자리에 진행 표시가 나타나고 처리 중에는 다시 누를 수 없게 하여, 버튼이 시안과 같은 색인지에서 멈추지 않고 요청을 보낸 사용자가 어떤 피드백을 받는지까지 검수할 수 있게 했습니다.

<figure class="wide-figure ds-demo">
  <iframe src="{{ '/assets/work/ds/button.html' | relative_url }}" title="버튼 상태와 토큰 미리보기" loading="lazy" style="width:100%;height:520px;border:0;display:block"></iframe>
  <figcaption>Type·Style·Size와 라이트·다크를 바꾸며 버튼의 여섯 가지 상태를 비교할 수 있습니다. 상태 칸을 누르면 그 상태에 쓰인 토큰이 오른쪽에 표시되고, ‘응모하기’를 누르면 처리 중 상태를 직접 확인할 수 있습니다. (<a href="{{ '/assets/work/ds/button.html' | relative_url }}">새 창에서 열기</a>)</figcaption>
</figure>

### 5. 운영 테이블의 보이는 선과 잡는 영역 나누기

버튼은 한 번 누르면 끝나지만, 운영 화면에는 계속 붙들고 조작하는 컴포넌트가 남아 있었습니다. 데이터 테이블이 그렇습니다. 운영자가 열 너비를 바꾸려면 열 사이의 경계를 찾아 마우스로 끌어야 하기 때문에, 이때 보이는 선은 3px로, 포인터로 잡을 수 있는 영역은 16px로 따로 정하여 표 안에 굵은 선을 늘리지 않으면서도 3px 위에 정확히 포인터를 맞춰야 하는 부담을 줄였습니다. 정렬도 헤더에 포인터가 올라온 상태와 데이터가 정렬된 방향(미정렬·오름차순·내림차순)을 별개로 다루었고, 셀은 텍스트를 읽는지, 값을 선택하는지, 직접 입력하는지, 이미지를 보는지를 기준으로 유형을 나눴습니다.

<figure class="wide-figure ds-demo">
  <iframe src="{{ '/assets/work/ds/table.html' | relative_url }}" title="데이터 테이블 열 너비 조절 미리보기" loading="lazy" style="width:100%;height:440px;border:0;display:block"></iframe>
  <figcaption>열 경계를 끌어 너비를 바꾸고, 헤더를 눌러 정렬 방향을 바꿔 볼 수 있습니다. ‘잡을 수 있는 영역 보기’를 켜면 16px 영역이 표시됩니다. 데이터 테이블은 아직 작업 중인 컴포넌트입니다. (<a href="{{ '/assets/work/ds/table.html' | relative_url }}">새 창에서 열기</a>)</figcaption>
</figure>

### 6. 버튼 라벨과 안내 문구까지 같은 기준으로

컴포넌트의 상태를 정의하고 나니, 그 안에 들어가는 문구도 기준이 필요했습니다. 같은 토스트와 다이얼로그를 쓰더라도 ‘처리가 정상적으로 완료되었습니다’와 ‘담았어요’는 전혀 다른 제품처럼 느껴지기 때문입니다. 그래서 「디지털 정부서비스 UI/UX 가이드라인(2025)」을 참고하여 UX 라이팅 지침을 만들고, 컴포넌트를 고르는 기준과 같은 위치에서 문구를 쓰는 기준을 확인할 수 있도록 했습니다. 가이드라인이 컴포넌트마다 정해 둔 문구 원칙, 예를 들어 버튼 레이블은 실행될 기능을 예측할 수 있는 동사형으로, 한 화면에 최상위 강조 버튼은 한 번만, 링크 레이블은 목적지를 예측할 수 있게, 오류 메시지는 무엇이 잘못됐는지와 고치는 방법을 정중한 문체로 알려 주도록 하는 원칙은 메이크스타 디자인 시스템의 컴포넌트 규칙과도 그대로 맞물렸습니다.

여기에 메이크스타의 말투를 더하여, 지침은 명확한(Clear), 간결한(Concise), 친근한(Casual), 존중하는(Respect), 공감하는(Emotional) 다섯 가지 핵심 가치를 바탕으로 해요체·능동형·긍정형·과도한 경어 제거·명사 중복 풀어쓰기의 다섯 가지 문체 규칙을 둡니다. 규칙마다 허용 예외도 함께 정하여, 예를 들어 되돌릴 수 없는 결정이나 중요한 경고는 부정형으로 분명하게, 오류 상황에서는 정중한 경어로 안내하도록 했습니다. 문구는 초안 → 문체 적용 → 잡초 제거 → 명확성 검토 → 감정 체크 → 최종 검토의 6단계로 다듬고, 마지막에는 핵심 가치·문체·원칙 13개 항목의 체크리스트로 확인합니다.

이 기준은 컴포넌트의 역할과 함께 읽히도록 정리했습니다. 잠깐 떴다 사라지는 토스트는 핵심 메시지 한 줄만, 반드시 읽고 결정해야 하는 다이얼로그는 결과와 되돌릴 수 있는지를, 입력 오류는 틀린 이유보다 고치는 방법을, 빈 상태는 다음 행동으로 이어지는 버튼을 함께 쓰는 식입니다.

다만 화면의 모든 문구를 해요체로 쓰지는 않습니다. 톤을 통일한다는 이유로 환불·개인정보·통관 책임 조항까지 부드럽게 바꾸면 법적 의미가 흐려지기 때문에, 콘텐츠 유형별로 문체를 따로 정하고 **법적 문구와 정형 문구는 톤 규칙보다 상위에 두었습니다.** 요청과 법적 고지가 한 문장에 붙어 있으면 문장 단위로 나눠 각각 적용합니다 — "신분증을 올려 **주세요.** 훼손된 신분증은 통관이 거절될 수 **있습니다.**"처럼요.

<figure class="wide-figure ds-table">
  <div class="scroll"><table><colgroup><col style="width:26%"><col style="width:26%"><col style="width:48%"></colgroup><thead><tr><th>콘텐츠 유형</th><th>문체</th><th>예시</th></tr></thead><tbody><tr><td>버튼 · 탭 · 라벨</td><td>종결어미 없음 (명사형 / ~하기)</td><td><code>저장하기</code> <code>주소 검색하기</code></td></tr><tr><td>플레이스홀더</td><td>종결어미 없음, 실제 예시 제시</td><td><code>예: 문 앞에 놓아 주세요</code></td></tr><tr><td>인풋 힌트 · 헬프텍스트</td><td><b>해요체</b></td><td>배송지 이름은 35자까지 쓸 수 있어요.</td></tr><tr><td>에러 · 시스템 메시지</td><td><b>해요체 + 해결 행동</b></td><td>전화번호를 다시 확인해 주세요.</td></tr><tr><td>프로모션 · 배너 · 푸시</td><td><b>해요체</b> (짧게, 감탄사 절제)</td><td>지금 예약하면 특전이 함께 와요.</td></tr><tr><td>주문 · 배송 일반 안내</td><td><b>해요체</b></td><td>주소를 바꾸면 배송비가 달라질 수 있어요.</td></tr><tr><td>환불 · 개인정보 · 통관 책임</td><td><b class="x">합니다체 유지</b></td><td>훼손된 신분증은 통관이 거절될 수 있습니다.</td></tr><tr><td>약관 · 법적 고지</td><td><b class="x">합니다체 유지</b></td><td>—</td></tr><tr><td>특전 정형 문구 (표 등재분)</td><td><b class="x">표의 문장 그대로</b></td><td>랜덤으로 제공됩니다.</td></tr></tbody></table></div>
  <figcaption>유형별로 문체를 따로 정했습니다. 아래 세 줄(법적 고지·정형 문구)은 톤 규칙보다 우선합니다.</figcaption>
</figure>

에러 메시지는 따로 공식을 뒀습니다. **무슨 일이 있었는지 → (왜) → 어떻게 하면 되는지**이고, "왜"는 생략해도 "어떻게"는 생략하지 않습니다. `이메일 주소 형식이 맞지 않습니다`가 `이메일 주소를 다시 확인해 주세요. @와 뒤 주소(.com 등)가 모두 필요해요`가 되는 식입니다. 사용자를 판정하는 대신 다음 행동을 알려 주는 쪽으로 바꿨습니다.

<details markdown="1" open>
<summary><b>UX 라이팅 지침 일부</b> — 1.5 에러 메시지 3단 공식</summary>

````markdown
## 1.5 에러 메시지 3단 공식

```
무슨 일이 있었는지  →  (왜)  →  어떻게 하면 되는지
```

**"왜"는 생략 가능하지만 "어떻게"는 절대 생략하지 않습니다.**
사용자를 판정하지 말고, 다음 행동을 알려주세요.

| ❌ Before | ✅ After |
|---|---|
| 이메일 주소 형식이 맞지 않습니다. | 이메일 주소를 다시 확인해 주세요. @와 뒤 주소(.com 등)가 모두 필요해요. |
| 유효하지 않은 전화번호 입니다. | 전화번호를 다시 확인해 주세요. 국가 번호가 맞는지도 함께 봐 주세요. |
````

</details>

<figure class="wide-figure ds-demo">
  <iframe src="{{ '/assets/work/ds/writing.html' | relative_url }}" title="UX 라이팅 작성 과정 미리보기" loading="lazy" style="width:100%;height:560px;border:0;display:block"></iframe>
  <figcaption>토스트·다이얼로그·입력 오류·빈 상태의 문구를 6단계 작성 프로세스에 따라 고쳐 나가는 예시입니다. 단계마다 바뀐 문구가 강조되고, 적용한 규칙이 오른쪽에 표시됩니다. (<a href="{{ '/assets/work/ds/writing.html' | relative_url }}">새 창에서 열기</a>)</figcaption>
</figure>

### 7. 다섯 개 언어로 같은 말을 하기

메이크스타의 사용자는 한국어뿐 아니라 영어, 중국어(간체·번체), 일본어로 같은 화면을 봅니다. 한국어 문구의 기준을 세워도 번역에서 단어가 흔들리면 같은 특전이 상품 페이지와 주문서에서 다른 이름으로 불리게 되기 때문에, 번역 지침도 디자인 시스템의 일부로 함께 정리했습니다.

먼저 이벤트와 상품 페이지에서 반복되는 운영 용어 151개와 자주 쓰는 문구 패턴 61개를 국문·영문·중문(간체)·중문(번체, 대만)·일문 다섯 개 언어로 용어집에 모았습니다. 용어는 공통 운영 용어, 이벤트 유형, 특전 용어, 랜덤·수량·구성, 정책·공지 문구 등으로 분류하고, 언어마다 다르게 적용해야 하는 규칙을 용어 옆에 함께 적었습니다. 예를 들어 간체와 번체는 글자만 바꾸지 않고 당첨자를 中选者와 中獎者로 따로 쓰며, 일본어 サイン은 단독일 때와 포토카드와 함께 쓸 때(サイン入り)를 구분하고, ‘_당’처럼 중국어에서 단독으로 의미가 없는 표현은 앨범 1매당(每張專輯), 주문 건당(每個訂單)처럼 문맥에 맞춰 옮기도록 했습니다.

톤도 함께 정했습니다. 해요체는 한국어만의 규칙이라 그대로 번역할 수 없고, 그렇다고 한국어만 다정하고 영어는 딱딱하면 같은 서비스가 언어마다 다른 사람처럼 보입니다. 그래서 **각 언어에서 같은 눈높이에 해당하는 레지스터를 지정**했습니다. 실제로 국문 `이런 사진은 안 돼요!`가 영문 `Don't!`로 옮겨져 정보량과 길이감이 모두 어긋난 사례가 있었고, `Avoid these!`로 고쳤습니다.

<figure class="wide-figure ds-table">
  <div class="scroll"><table><colgroup><col style="width:18%"><col style="width:24%"><col style="width:58%"></colgroup><thead><tr><th>언어</th><th>대응 레지스터</th><th>세부 규칙</th></tr></thead><tbody><tr><td><b>KO</b> 한국어</td><td>해요체</td><td>합쇼체 ✕ · 반말 ✕</td></tr><tr><td><b>ZH-CN</b> 중국 본토</td><td>본토 커머스 간결체</td><td><code>您</code> 남발 ✕ · 번체 기계 변환 ✕ · 어휘 자체를 현지화 <code>搜索</code></td></tr><tr><td><b>ZH-TW</b> 대만</td><td>대만 현지 관용 표현</td><td>본토 어휘(<code>视频</code> <code>网络</code>) 직역 ✕ · <code>搜尋</code> <code>儲存</code> <code>字元</code></td></tr><tr><td><b>JA</b> 일본</td><td>です・ます체</td><td>버튼·라벨은 체언 종결 (<code>保存する</code> → <code>保存</code>)</td></tr><tr><td><b>EN</b> 영어</td><td>간결한 능동태</td><td>버튼·메뉴 Title Case / 안내문 Sentence case · 팬덤 통용어 사용</td></tr></tbody></table></div>
  <figcaption>해요체를 번역하는 대신 각 언어의 대응 레지스터를 지정했습니다. 번체는 간체를 기계 변환하지 않고 어휘 자체를 현지 표현으로 바꿉니다.</figcaption>
</figure>

<figure class="wide-figure ds-table">
  <div class="scroll"><table><colgroup><col style="width:17%"><col style="width:22%"><col style="width:21%"><col style="width:21%"><col style="width:19%"></colgroup><thead><tr><th>국문</th><th>English</th><th>中文(简体)</th><th>中文(繁體)</th><th>日本語</th></tr></thead><tbody><tr><td>대면 팬사인회</td><td>Face-to-face Fansign</td><td>线下签名会</td><td>線下簽名會</td><td>対面ファンサイン会</td></tr><tr><td>영상통화 이벤트</td><td>Video Call</td><td><b class="hl">视频通话</b></td><td><b class="hl">視訊通話</b></td><td>ビデオ通話イベント</td></tr><tr><td>1:1 랜선 미니 팬미팅</td><td>1:1 Online Mini Fanmeeting</td><td>1:1 线上迷你粉丝见面会</td><td>1:1 線上迷你粉絲見面會</td><td>1:1 オンラインミニファンミーティング</td></tr><tr><td>온라인 하이터치</td><td>Online Hi-Touch</td><td>线上拍手会</td><td>線上拍手會</td><td>オンラインハイタッチ</td></tr><tr><td>일일점장 이벤트</td><td>ONE-DAY Manager Event</td><td>一日店长</td><td>一日店長</td><td>一日店長イベント</td></tr><tr><td>당첨자 발표</td><td>Winner Announcement</td><td><b class="hl">中选者</b>公布</td><td><b class="hl">中獎者</b>公布</td><td>当選者発表</td></tr><tr><td>응모자 정보</td><td>applicant information</td><td>应募者信息</td><td>應募者資訊</td><td>応募者情報</td></tr><tr><td>주문정보</td><td>order information</td><td>订单信息</td><td>訂單資訊</td><td>注文情報</td></tr><tr><td>연락처</td><td>phone number</td><td>联系方式</td><td>聯絡方式</td><td>電話番号</td></tr><tr><td>접지 배송</td><td>folded shipping</td><td>折叠配送</td><td>折疊配送</td><td>折りたたみ配送</td></tr><tr><td>초도한정</td><td>first edition limited</td><td>初回限定</td><td>初回限定</td><td>初回限定</td></tr><tr><td>현지시간</td><td>local time</td><td>当地时间</td><td>當地時間</td><td>現地時間</td></tr></tbody></table></div>
  <figcaption>팬덤 용어와 커머스 운영 용어를 같은 표에 모았습니다. 노랗게 표시한 자리가 간체를 그대로 바꾸면 안 되는 곳입니다 — 영상통화는 本土 视频通话 / 대만 視訊通話, 당첨자는 中选者 / 中獎者로 단어 자체가 다릅니다.</figcaption>
</figure>

화면 문구는 기계 번역을 초안으로만 사용했습니다. 배송지 입력 화면을 DeepL로 옮기면 ‘예:’가 일본어 はい(네)로, 상세주소의 ‘호수’가 영어 lake(湖)로, ‘배송지 이름’이 중국어 船名(배 이름)으로 바뀌는 동형이의어 오류가 생겼기 때문에, 언어마다 검수 번역과 기계 번역을 나란히 비교한 뒤 확정했습니다. 이름과 전화번호 같은 예시값은 그 나라 사용자가 실제로 쓰는 형식으로 바꾸고, 일본은 한자 이름과 후리가나를, 중국은 통관을 위한 실명을 받는 것처럼 국가마다 필요한 정보가 다른 항목은 라벨부터 다르게 정했습니다.

배송지 입력 화면의 문자열 74개를 다섯 개 언어로 감수해 보니, **문체 교정은 30건인데 실제 번역 오류가 21건**이었습니다. 톤보다 정확성이 더 큰 문제였던 셈입니다.

<figure class="wide-figure ds-table">
  <div class="scroll"><table><colgroup><col style="width:22%"><col style="width:28%"><col style="width:24%"><col style="width:26%"></colgroup><thead><tr><th>국문</th><th>검수 번역</th><th>기계 번역 (DeepL)</th><th>무엇이 어긋났나</th></tr></thead><tbody><tr><td>배송지 이름</td><td>地址名称 <span class=lg>간체</span></td><td><b class="er">船名</b></td><td>‘배송지’를 <b>배(船)</b>로 읽었습니다</td></tr><tr><td>배송지</td><td>收货地址 <span class=lg>간체</span></td><td><b class="er">寄往</b></td><td>명사 자리에 ‘~로 보냄’이 들어왔습니다</td></tr><tr><td>받는 사람</td><td>收件人(中文实名) <span class=lg>간체</span></td><td><b class="er">至</b></td><td>라벨이 전치사 ‘~에게’가 됐습니다</td></tr><tr><td>예: 우리집</td><td>例）自宅 <span class=lg>일문</span></td><td><b class="er">はい：我が家</b></td><td>‘예:’를 <b>네(はい)</b>로 읽었습니다</td></tr><tr><td>예: 우리집</td><td>例如：我家 <span class=lg>간체</span></td><td><b class="er">举例说明：我的房子</b></td><td>플레이스홀더가 설명문이 됐습니다</td></tr><tr><td>통관번호</td><td>身份证号码 <span class=lg>간체</span></td><td><b class="er">海关清关（ID）编号</b></td><td>현지에서 실제로 쓰는 용어가 아닙니다</td></tr><tr><td>원활한 통관을 위해 여권과 동일한 로마자로…</td><td>为了通关，请务必输入与护照相同的罗马字…<span class=lg>간체</span></td><td><b class="er">您只能用韩语或英语参赛。</b></td><td>다른 행의 문장이 들어왔습니다</td></tr><tr><td>예: 김원영</td><td>例如：张伟 or ZHANG WEI <span class=lg>간체</span></td><td><b class="er">示例：Won-Young Kim</b></td><td>예시 이름을 현지 형식으로 바꾸지 않았습니다</td></tr><tr><td>예: 학동로23길 29</td><td>例如：朝阳区建国路88号 <span class=lg>간체</span></td><td><b class="er">例如：鹤洞路 23 街 29 号</b></td><td>한국 주소를 그대로 음역했습니다</td></tr></tbody></table></div>
  <figcaption>배송지 입력 화면을 DeepL로 옮긴 결과입니다. ‘배송지 이름’이 船名(배 이름)이 되고 ‘예:’가 はい(네)가 되는 동형이의어 오류 외에, 다른 행의 문장이 통째로 들어오거나 예시값을 현지 형식으로 바꾸지 않는 문제도 있었습니다.</figcaption>
</figure>

<figure class="wide-figure ds-table">
  <div class="scroll"><table><colgroup><col style="width:20%"><col style="width:48%"><col style="width:32%"></colgroup><thead><tr><th>유형</th><th>실제 사례</th><th>영향</th></tr></thead><tbody><tr><td>의미 반전 오역</td><td><code>저장하기</code> → <code>节省 / 節省</code> (비용 절약)</td><td>버튼 기능이 통하지 않음</td></tr><tr><td>행 간 값 뒤바뀜</td><td>신분증 <code>앞면</code> 안내에 <code>背面</code>, <code>뒷면</code>에 <code>正面</code></td><td>서류 반려 직결</td></tr><tr><td>간체 · 번체 혼용</td><td>ZH-TW에 <code>编辑</code> <code>身份证</code> / ZH-CN에 <code>請</code> <code>號碼</code></td><td>현지 사용자에게 즉시 눈에 띔</td></tr><tr><td>다른 행 값 복사</td><td><code>받는 사람(후리가나)</code> ZH에 <code>收件人(中文实名)</code></td><td>필드 의미 상실</td></tr><tr><td>드롭다운 기본값 오류</td><td><code>선택</code> ZH-TW에 <code>臺灣</code></td><td>국가가 선택된 것처럼 보임</td></tr><tr><td>숫자 오기</td><td><code>18자리</code> → JA <code>8桁</code></td><td>입력 실패 유발</td></tr><tr><td>문장 누락</td><td>에러 메시지 두 번째 문장(해결 행동)만 미번역</td><td>국문 대비 정보 부족</td></tr><tr><td>동일 국문 중복 등록</td><td><code>통관번호</code> / <code>통관 번호</code>가 별개 키, 번역도 상이</td><td>화면마다 다른 표기 노출</td></tr></tbody></table></div>
  <figcaption>문자열 74개를 감수한 결과입니다. 신분증 앞면 안내에 背面이 붙은 것처럼, 눈에 띄지 않지만 서류 반려로 이어지는 오류가 많았습니다.</figcaption>
</figure>

유형을 모아 놓고 보니 원인이 하나로 모였습니다. **용어표에 없어서 매번 새로 번역한 것**입니다. 그래서 개별 오류를 잡는 대신, 배송·통관·폼 UI 용어 15종을 용어표 등재 후보로 정리했습니다. 기존 용어표가 이벤트·특전 도메인 중심이라 커머스 공통 용어가 빠져 있었기 때문입니다.

번역은 사람이 매번 표를 뒤지는 대신 **LLM에게 지침을 통째로 건네는 방식**으로 돌립니다. 아래는 그 작업 지침에서 핵심 두 절만 떼어낸 것입니다. 용어표 조회를 "하면 좋은 것"이 아니라 **번역 전 필수 절차(Non-negotiable)**로 둔 것과, 요청 언어가 하나여도 항상 다섯 언어를 모두 채우게 한 출력 형식이 이 지침의 전부라고 해도 됩니다.

<details markdown="1" open>
<summary><b>번역 작업 지침 일부</b> — 용어표 조회를 필수 절차로</summary>

````markdown
### 1. 번역 전 필수 절차 (Non-negotiable)

번역을 시작하기 전에 **반드시** `표준 용어표`와 `자주 쓰는 표현법 표`를
먼저 조회한다. 일치 항목이 있으면 **표의 번역문을 그대로 사용**하고,
자체 번역으로 대체하지 않는다. 표에 없는 항목만 신규 번역한다.

**적용 우선순위** (충돌 시 상위 규칙이 이긴다)

```
표준 용어표
> 자주 쓰는 표현법 표
> 프로젝트 내 기존 번역과의 일관성
> 일반 번역
```

…(2 출력 형식 · 3 톤 & 스타일 · 4 번역하지 않는 항목 ·
   5 로컬라이제이션 · 6 예외 처리 · 7 자가 점검 생략)
````

</details>



<figure class="wide-figure ds-demo">
  <iframe src="{{ '/assets/work/ds/translate.html' | relative_url }}" title="다국어 문구와 용어집 미리보기" loading="lazy" style="width:100%;height:600px;border:0;display:block"></iframe>
  <figcaption>배송지 입력 화면의 문구를 다섯 개 언어로 바꾸고, 검수 번역과 기계 번역(DeepL)을 비교할 수 있습니다. ‘운영 용어집’에서는 용어마다 정한 번역 기준을 확인할 수 있습니다. (<a href="{{ '/assets/work/ds/translate.html' | relative_url }}">새 창에서 열기</a>)</figcaption>
</figure>

### 8. LLM에게 시안 대신 규칙을 건네기

마지막으로 이 판단을 디자이너가 없는 자리에서도 재사용할 수 있도록 `design.md`를 작성했습니다. 문서는 사람과 LLM이 처음 읽는 단일 진입점으로, 맨 앞에 규칙 여덟 개짜리 Agent Rules Card를 두고 LLM은 이것만 항상 불러오게 했습니다. 재구현 금지, 시맨틱 토큰만 쓰기, 상태색 고정(포커스는 파랑), 그라데이션과 패키지 컴포넌트 override 금지처럼 예외를 두지 않는 항목들입니다. 값이 헷갈릴 때 무엇을 믿어야 하는지도 마지막 규칙에 적어, 이 문서가 아니라 토큰 소스와 컴포넌트 타입이 기준이 되도록 했습니다. 모든 금지 항목에는 반드시 취할 대체 방법을 함께 적고, 버튼 라벨은 ‘확인’ 대신 구체적인 동사로 쓰는 라이팅 규칙도 넣어 규칙을 어긴 구현을 반려할 때 어떻게 고쳐야 하는지가 문서 안에서 해결되도록 했습니다.

문서마다 맡는 역할도 나눴습니다. 색과 간격의 실제 값은 Figma와 토큰 소스에서, 코드가 지원하는 속성은 컴포넌트 명세와 `components.json`에서 확인하고, `design.md`에는 언제 무엇을 선택하고 결과를 어떤 기준으로 검수할지만 남겼습니다. 이로 인해 버튼의 값이 바뀌어도 여러 문서에 복사한 숫자를 대조할 필요가 없고, 문서의 첫 질문인 “사용자가 쓰는 화면인가, 운영자가 쓰는 화면인가”에 답하면 기본 크기와 정보 밀도, 창이 열리는 방식까지 함께 정해집니다.

<figure class="wide-figure ds-demo">
  <iframe src="{{ '/assets/work/ds/designmd.html' | relative_url }}" title="design.md 검수 예시 미리보기" loading="lazy" style="width:100%;height:720px;border:0;display:block"></iframe>
  <figcaption>같은 상품 카드를 규칙 없이 만든 경우와 design.md를 읽고 만든 경우를 비교한 예시입니다. 오른쪽 항목을 누르면 해당 규칙에 걸린 코드 줄과 화면 영역이 표시됩니다. (<a href="{{ '/assets/work/ds/designmd.html' | relative_url }}">새 창에서 열기</a>)</figcaption>
</figure>

아래는 `design.md`에서 **LLM이 항상 들고 가는 맨 앞 부분**만 떼어낸 것입니다. 나머지 절(Setup · Components · Recipes · Surfaces · Tokens · Accessibility · Automation)은 해당 작업을 할 때만 펼쳐 읽도록 나눠 두었습니다. 컨텍스트를 아끼려고 "문서 전체를 매번 읽지 말라"는 지시를 문서 스스로가 적어 둔 구조입니다.

<details markdown="1" open>
<summary><b>design.md 일부</b> — 항상 로드되는 Agent Rules Card</summary>

````markdown
> ## ⚡ Agent Rules Card — 이것만 항상 로드 (나머지 섹션은 필요할 때만)
>
> 1. **import, 재구현 금지.** UI = 패키지 컴포넌트 조합. DS export와
>    겹치는 컴포넌트를 로컬에 만들지 않습니다.
> 2. **시맨틱 토큰만.** hex(`#FF4D89`)·palette(`pink-400`) 직접 사용 금지.
>    색은 유틸리티로: `bg-bg-*` / `text-fg-*` / `border-border-*`
> 3. **상태색 고정.** Focused=Blue · Selected 면=Pink·외곽선=Blue.
>    Brand1 핑크 솔리드는 **화면당 1 CTA**.
>
> …(4 다크모드 · 5 금지 · 6 반경·아이콘 · 7 서피스 · 8 SSOT 생략)
````

</details>

## 결과

네 가지 문제에는 각각 이렇게 답했습니다. 시안에 없던 **누른 뒤의 상태**는 컴포넌트마다 여섯 가지 상태로 정의했고, **밀도가 다른 두 화면**은 공유할 기준과 서피스별로 나눌 기준을 갈라 하나의 시스템 안에 넣었습니다. **화면마다 다르던 말**은 콘텐츠 유형별 문체와 다섯 개 언어 용어표로 묶었고, **디자이너가 없는 자리**에서는 `design.md`가 대신 기준을 알려 줍니다.

`design.md`와 UX 라이팅 지침은 디자이너와 개발자만을 위한 문서로 끝나지 않았습니다. 전사에 배포하여 사업운영팀, 고객감동팀처럼 디자인이나 개발과 관계없는 직군의 구성원도 LLM으로 화면과 문구를 만들 때 같은 기준을 쓰게 되었고, 회사 전체가 AX로 전환하는 과정에서도 팀마다 다른 디자인이 생기지 않도록 하는 공통 기준이 되었습니다.

이제 버튼 하나를 검토할 때도 디자이너는 Figma에서 의도한 상태를, 구현자는 가이드에서 같은 상태의 동작을, LLM은 `design.md`와 라이팅 지침에서 같은 규칙과 말투를 확인할 수 있습니다. 팀에 남긴 것은 완성된 버튼과 테이블뿐 아니라, 다음 화면을 만드는 사람이 같은 질문에 같은 답을 할 수 있는 판단 기준입니다. [메이크스타 디자인 시스템 가이드](https://makestar-ds-docs.vercel.app/) · [design.md](https://makestar-ds-docs.vercel.app/design.md)

## 정량적 결과

<figure class="wide-figure ds-stats" aria-label="메이크스타 디자인 시스템 Vol.2의 구성 규모와 감수 결과">
  <h4>만든 것</h4>
  <div><strong>5</strong><span>Figma 기초 요소</span><small>색상·타이포그래피·아이콘·오브젝트 스타일·레이아웃</small></div>
  <div><strong>28</strong><span>Figma 컴포넌트 페이지</span><small>데이터 테이블·타임피커 작업 중</small></div>
  <div><strong>19</strong><span>웹 가이드 컴포넌트</span><small>상태를 직접 확인하는 예시 포함</small></div>
  <div><strong>60+</strong><span>시맨틱 토큰</span><small>10개 이상의 색상 계열</small></div>
  <div><strong>151</strong><span>다국어 운영 용어</span><small>문구 패턴 61개 · 5개 언어</small></div>
  <div><strong>183</strong><span>아이콘</span><small>1.5px 아웃라인</small></div>
  <div><strong>8</strong><span>design.md Agent Rules Card</span><small>LLM이 항상 로드하는 규칙</small></div>
  <div><strong>13</strong><span>UX 라이팅 체크 항목</span><small>핵심 가치 5 · 문체 5 · 원칙 3</small></div>
  <h4>달라진 것</h4>
  <div><strong>74</strong><span>다섯 개 언어로 감수한 문자열</span><small>배송지 입력 화면 전체</small></div>
  <div><strong>21</strong><span>찾아 고친 번역 오류</span><small>의미가 바뀌거나 값이 뒤바뀐 것</small></div>
  <div><strong>30</strong><span>다듬은 문체</span><small>톤 규칙을 적용한 문자열</small></div>
  <div><strong>15</strong><span>용어표 등재 후보</span><small>빠져 있던 배송·통관·폼 UI 용어</small></div>
  <figcaption>위는 Vol.2의 구성 규모, 아래는 배송지 입력 화면을 다섯 개 언어로 감수하며 실제로 고친 결과입니다.</figcaption>
</figure>

Figma 라이브러리에는 다섯 가지 기초 요소와 컴포넌트 페이지 28개를 정리했고, LLM으로 구현한 웹 가이드에는 19개 컴포넌트와 60여 개의 시맨틱 토큰, 31단계의 타입 스케일, 183종의 아이콘을 담아 문서만 읽고도 같은 값을 찾아 쓸 수 있게 했습니다. `design.md`에는 LLM이 항상 로드하는 규칙 여덟 개와 구현 체크리스트를, UX 라이팅 지침에는 5가지 핵심 가치와 5가지 문체 규칙, 13개 항목의 체크리스트를, 번역 지침에는 5개 언어의 운영 용어 151개와 문구 패턴 61개를 두어, 사람과 LLM 모두 같은 항목으로 화면과 문구를 검수할 수 있습니다.

코드 라이브러리를 처음 세운 과정은 [Design System 구축기]({{ '/blog/design-system/' | relative_url }})에 따로 기록했습니다.

<script>
addEventListener('message', e => {
  const h = e.data && e.data.dsHeight;
  if (h) document.querySelectorAll('.ds-demo iframe').forEach(f => { if (f.contentWindow === e.source) f.style.height = h + 'px'; });
});
</script>
