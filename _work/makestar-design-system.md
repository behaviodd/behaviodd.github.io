---
layout: project
title: 메이커와 LLM이 함께 쓰는 메이크스타 디자인 시스템
company: 메이크스타
period: 2025–2026
role: 디자인 토큰·컴포넌트·가이드 제작 (디자이너 2명)
order: 1
card_year: "2025~2026"
cover: /assets/work/makestar-ds-cover.png
zoom_cover: true
cover_alt: 메이크스타 디자인 시스템 가이드의 버튼 페이지와 design.md의 Agent Rules Card
description: 메이크스타 공식몰의 사용자 커머스 페이지와 주문·정산을 처리하는 어드민을 하나의 컴포넌트로 묶은 디자인 시스템입니다. Figma에서 정한 상태와 규칙을 LLM이 읽는 design.md와 동작하는 가이드로 옮겨 전사에 배포했고, 디자인·개발과 관계없는 팀도 AX 전환 과정에서 같은 기준을 쓰게 됐습니다.
tags: ["with LLM", "UX 라이팅", "디자인 시스템"]
tint: blue
# 리스트 썸네일: 색 토큰 → 상태 → 컴포넌트 세 벌이 돌아갑니다 (SVG, 확대해도 안 깨짐)
thumb_cycle:
  - ["/assets/work/ds-thumb/color-1.svg", "/assets/work/ds-thumb/color-2.svg", "/assets/work/ds-thumb/color-3.svg"]
  - ["/assets/work/ds-thumb/state-1.svg", "/assets/work/ds-thumb/state-2.svg", "/assets/work/ds-thumb/state-3.svg"]
  - ["/assets/work/ds-thumb/shape-1.svg", "/assets/work/ds-thumb/shape-2.svg", "/assets/work/ds-thumb/shape-3.svg"]
cover_alt_cycle: 분홍·파랑·보라 색상 토큰, 버튼의 기본·포커스·비활성 상태, 칩·입력·카드 컴포넌트
frame: /assets/frames/makestar-design-system.jpg
---

## 프로젝트 개요

메이크스타 디자인 시스템 Vol.2는 사용자가 상품을 둘러보고 구매하는 커머스 페이지(Consumer)와 운영자가 주문과 정산을 처리하는 어드민(Internal)을 하나의 토큰과 컴포넌트로 묶은 디자인 시스템입니다. [메이크스타 공식몰](https://www.makestar.com/)의 추천·이벤트·쇼핑·펀딩 페이지부터 장바구니와 결제까지 사이트 전반에서 이 시스템을 사용하고 있습니다. 디자인센터의 디자이너 두 명이 함께 구축했고, 저는 디자인 토큰과 UI 컴포넌트를 만들고 각 컴포넌트를 언제 어떻게 쓸지 정리한 문서를 작성해 배포했습니다.

Figma 라이브러리에서 정한 기준은 LLM과 함께 구현한 웹 가이드와, 사람과 LLM이 함께 읽는 구현·검수 규칙 문서인 `design.md`로 옮겼고, 화면의 생김새뿐 아니라 버튼 라벨과 안내 문구를 쓰는 UX 라이팅 지침과 다섯 개 언어의 번역 지침까지 같은 시스템 안에 담았습니다. 이 글의 미리보기는 모두 가이드의 토큰 값을 그대로 사용해 만들었기 때문에, 화면을 직접 눌러 보며 각 상태를 확인할 수 있습니다.

## 문제 정의

### 시안만으로는 답할 수 없는 상태

사용자가 ‘구매하기’나 ‘응모하기’를 누르면, 응답을 기다리는 동안 화면에는 무엇이 보여야 하고 버튼을 한 번 더 누를 수 있어야 할까요? Figma에서 핑크색 버튼 하나를 골라 배치하는 것만으로는 이 질문에 답하기 어려웠습니다. 시안에는 누르기 전의 모습만 남아 있기 때문에, 키보드로 이동했을 때나 요청을 처리하는 동안의 상태는 구현하는 사람이 그때마다 판단해야 했습니다.

### 밀도가 다른 두 화면

사용자가 휴대폰으로 상품을 고르고 구매할 때는 다음 행동 하나를 쉽게 찾는 것이 중요하지만, 주문을 확인하는 운영자는 데스크톱에서 여러 행을 훑고 값을 비교합니다. 같은 버튼이라도 두 화면에서 확보해야 할 공간과 열리는 창의 방식이 달랐고, 이를 하나의 시스템으로 다루려면 무엇을 같게 하고 무엇을 나눌지부터 정해야 했습니다.

### 디자이너 없이 만들어지는 화면

회사 전체가 AX로 전환하면서 개발자뿐 아니라 다른 직군의 구성원도 LLM으로 프로토타입을 직접 만들기 시작했습니다. LLM에 시안을 설명하는 방식으로는 만드는 사람마다 색과 간격, 버튼의 개수가 제각각이 될 수 있었고, 같은 결제 실패나 품절 상황도 화면마다 다른 말투와 다른 단어로 안내될 수 있었습니다. 색이나 간격의 값을 여러 문서에 복사해 두면 값이 바뀔 때마다 문서끼리 어긋나는 문제도 있었습니다.

## 솔루션 과정

세 가지 문제를 해결하기 위해 화면과 문구에서 반복되는 결정을 찾아 기준으로 만들고, 그 기준을 사람과 LLM이 같은 방식으로 읽을 수 있는 형태로 옮기는 것을 목표로 했습니다.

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

### 3. 버튼은 누른 뒤의 상태까지 설계하기

이름 체계를 세운 뒤에는 가장 자주 쓰이는 버튼부터 상태를 하나씩 정의했습니다. ‘취소’와 ‘응모하기’처럼 두 버튼이 나란히 있을 때는 주요 행동인 ‘응모하기’만 핑크색으로 채우고, 키보드로 그 버튼에 이동하면 핑크색은 그대로 두고 바깥에 파란 링을 더하여 가장 중요한 행동과 지금 실행할 행동을 동시에 확인할 수 있도록 했습니다. 요청을 보낸 뒤에는 라벨 자리에 진행 표시가 나타나고 처리 중에는 다시 누를 수 없게 하여, 버튼이 시안과 같은 색인지에서 멈추지 않고 요청을 보낸 사용자가 어떤 피드백을 받는지까지 검수할 수 있게 했습니다.

<figure class="wide-figure ds-demo">
  <iframe src="{{ '/assets/work/ds/button.html' | relative_url }}" title="버튼 상태와 토큰 미리보기" loading="lazy" style="width:100%;height:520px;border:0;display:block"></iframe>
  <figcaption>Type·Style·Size와 라이트·다크를 바꾸며 버튼의 여섯 가지 상태를 비교할 수 있습니다. 상태 칸을 누르면 그 상태에 쓰인 토큰이 오른쪽에 표시되고, ‘응모하기’를 누르면 처리 중 상태를 직접 확인할 수 있습니다. (<a href="{{ '/assets/work/ds/button.html' | relative_url }}">새 창에서 열기</a>)</figcaption>
</figure>

### 4. 운영 테이블의 보이는 선과 잡는 영역 나누기

운영 화면에서는 데이터 테이블처럼 조작이 많은 컴포넌트를 함께 설계했습니다. 운영자가 열 너비를 바꾸려면 열 사이의 경계를 찾아 마우스로 끌어야 하기 때문에, 이때 보이는 선은 3px로, 포인터로 잡을 수 있는 영역은 16px로 따로 정하여 표 안에 굵은 선을 늘리지 않으면서도 3px 위에 정확히 포인터를 맞춰야 하는 부담을 줄였습니다. 정렬도 헤더에 포인터가 올라온 상태와 데이터가 정렬된 방향(미정렬·오름차순·내림차순)을 별개로 다루었고, 셀은 텍스트를 읽는지, 값을 선택하는지, 직접 입력하는지, 이미지를 보는지를 기준으로 유형을 나눴습니다.

<figure class="wide-figure ds-demo">
  <iframe src="{{ '/assets/work/ds/table.html' | relative_url }}" title="데이터 테이블 열 너비 조절 미리보기" loading="lazy" style="width:100%;height:440px;border:0;display:block"></iframe>
  <figcaption>열 경계를 끌어 너비를 바꾸고, 헤더를 눌러 정렬 방향을 바꿔 볼 수 있습니다. ‘잡을 수 있는 영역 보기’를 켜면 16px 영역이 표시됩니다. 데이터 테이블은 아직 작업 중인 컴포넌트입니다. (<a href="{{ '/assets/work/ds/table.html' | relative_url }}">새 창에서 열기</a>)</figcaption>
</figure>

### 5. 버튼 라벨과 안내 문구까지 같은 기준으로

컴포넌트의 상태를 정의하고 나니, 그 안에 들어가는 문구도 기준이 필요했습니다. 같은 토스트와 다이얼로그를 쓰더라도 ‘처리가 정상적으로 완료되었습니다’와 ‘담았어요’는 전혀 다른 제품처럼 느껴지기 때문입니다. 그래서 「디지털 정부서비스 UI/UX 가이드라인(2025)」을 참고하여 UX 라이팅 지침을 만들고, 컴포넌트를 고르는 기준과 같은 위치에서 문구를 쓰는 기준을 확인할 수 있도록 했습니다. 가이드라인이 컴포넌트마다 정해 둔 문구 원칙, 예를 들어 버튼 레이블은 실행될 기능을 예측할 수 있는 동사형으로, 한 화면에 최상위 강조 버튼은 한 번만, 링크 레이블은 목적지를 예측할 수 있게, 오류 메시지는 무엇이 잘못됐는지와 고치는 방법을 정중한 문체로 알려 주도록 하는 원칙은 메이크스타 디자인 시스템의 컴포넌트 규칙과도 그대로 맞물렸습니다.

여기에 메이크스타의 말투를 더하여, 지침은 명확한(Clear), 간결한(Concise), 친근한(Casual), 존중하는(Respect), 공감하는(Emotional) 다섯 가지 핵심 가치를 바탕으로 해요체·능동형·긍정형·과도한 경어 제거·명사 중복 풀어쓰기의 다섯 가지 문체 규칙을 둡니다. 규칙마다 허용 예외도 함께 정하여, 예를 들어 되돌릴 수 없는 결정이나 중요한 경고는 부정형으로 분명하게, 오류 상황에서는 정중한 경어로 안내하도록 했습니다. 문구는 초안 → 문체 적용 → 잡초 제거 → 명확성 검토 → 감정 체크 → 최종 검토의 6단계로 다듬고, 마지막에는 핵심 가치·문체·원칙 13개 항목의 체크리스트로 확인합니다.

이 기준은 컴포넌트의 역할과 함께 읽히도록 정리했습니다. 잠깐 떴다 사라지는 토스트는 핵심 메시지 한 줄만, 반드시 읽고 결정해야 하는 다이얼로그는 결과와 되돌릴 수 있는지를, 입력 오류는 틀린 이유보다 고치는 방법을, 빈 상태는 다음 행동으로 이어지는 버튼을 함께 쓰는 식입니다.

다만 화면의 모든 문구를 해요체로 쓰지는 않습니다. 톤을 통일한다는 이유로 환불·개인정보·통관 책임 조항까지 부드럽게 바꾸면 법적 의미가 흐려지기 때문에, 콘텐츠 유형별로 문체를 따로 정하고 **법적 문구와 정형 문구는 톤 규칙보다 상위에 두었습니다.** 요청과 법적 고지가 한 문장에 붙어 있으면 문장 단위로 나눠 각각 적용합니다 — "신분증을 올려 **주세요.** 훼손된 신분증은 통관이 거절될 수 **있습니다.**"처럼요.

{% include figure.html src="/assets/work/ds-writing-scope.jpg" alt="국문 문체 적용 범위 표. 콘텐츠 유형 아홉 가지에 각각 문체와 예시가 적혀 있습니다." caption="유형별로 문체를 따로 정했습니다. 아래 세 줄(법적 고지·정형 문구)은 톤 규칙보다 우선합니다." %}

에러 메시지는 따로 공식을 뒀습니다. **무슨 일이 있었는지 → (왜) → 어떻게 하면 되는지**이고, "왜"는 생략해도 "어떻게"는 생략하지 않습니다. `이메일 주소 형식이 맞지 않습니다`가 `이메일 주소를 다시 확인해 주세요. @와 뒤 주소(.com 등)가 모두 필요해요`가 되는 식입니다. 사용자를 판정하는 대신 다음 행동을 알려 주는 쪽으로 바꿨습니다.

<figure class="wide-figure ds-demo">
  <iframe src="{{ '/assets/work/ds/writing.html' | relative_url }}" title="UX 라이팅 작성 과정 미리보기" loading="lazy" style="width:100%;height:560px;border:0;display:block"></iframe>
  <figcaption>토스트·다이얼로그·입력 오류·빈 상태의 문구를 6단계 작성 프로세스에 따라 고쳐 나가는 예시입니다. 단계마다 바뀐 문구가 강조되고, 적용한 규칙이 오른쪽에 표시됩니다. (<a href="{{ '/assets/work/ds/writing.html' | relative_url }}">새 창에서 열기</a>)</figcaption>
</figure>

### 6. 다섯 개 언어로 같은 말을 하기

메이크스타의 사용자는 한국어뿐 아니라 영어, 중국어(간체·번체), 일본어로 같은 화면을 봅니다. 한국어 문구의 기준을 세워도 번역에서 단어가 흔들리면 같은 특전이 상품 페이지와 주문서에서 다른 이름으로 불리게 되기 때문에, 번역 지침도 디자인 시스템의 일부로 함께 정리했습니다.

먼저 이벤트와 상품 페이지에서 반복되는 운영 용어 151개와 자주 쓰는 문구 패턴 61개를 국문·영문·중문(간체)·중문(번체, 대만)·일문 다섯 개 언어로 용어집에 모았습니다. 용어는 공통 운영 용어, 이벤트 유형, 특전 용어, 랜덤·수량·구성, 정책·공지 문구 등으로 분류하고, 언어마다 다르게 적용해야 하는 규칙을 용어 옆에 함께 적었습니다. 예를 들어 간체와 번체는 글자만 바꾸지 않고 당첨자를 中选者와 中獎者로 따로 쓰며, 일본어 サイン은 단독일 때와 포토카드와 함께 쓸 때(サイン入り)를 구분하고, ‘_당’처럼 중국어에서 단독으로 의미가 없는 표현은 앨범 1매당(每張專輯), 주문 건당(每個訂單)처럼 문맥에 맞춰 옮기도록 했습니다.

톤도 함께 정했습니다. 해요체는 한국어만의 규칙이라 그대로 번역할 수 없고, 그렇다고 한국어만 다정하고 영어는 딱딱하면 같은 서비스가 언어마다 다른 사람처럼 보입니다. 그래서 **각 언어에서 같은 눈높이에 해당하는 레지스터를 지정**했습니다. 실제로 국문 `이런 사진은 안 돼요!`가 영문 `Don't!`로 옮겨져 정보량과 길이감이 모두 어긋난 사례가 있었고, `Avoid these!`로 고쳤습니다.

{% include figure.html src="/assets/work/ds-registers.jpg" alt="다섯 개 언어의 대응 레지스터 표. KO 해요체, ZH-CN 본토 커머스 간결체, ZH-TW 대만 관용 표현, JA です・ます체, EN 간결한 능동태." caption="해요체를 번역하는 대신 각 언어의 대응 레지스터를 지정했습니다. 번체는 간체를 기계 변환하지 않고 어휘 자체를 현지 표현으로 바꿉니다." %}

{% include figure.html src="/assets/work/ds-glossary.jpg" alt="표준 용어표 발췌. 대면 팬사인회·영상통화 이벤트·온라인 하이터치 같은 팬덤 용어와 주문정보·연락처·접지 배송 같은 커머스 용어가 다섯 개 언어로 정리돼 있습니다." caption="팬덤 용어와 커머스 운영 용어를 같은 표에 모았습니다. 노랗게 표시한 자리가 간체를 그대로 바꾸면 안 되는 곳입니다 — 영상통화는 本土 视频通话 / 대만 視訊通話, 당첨자는 中选者 / 中獎者로 단어 자체가 다릅니다." %}

화면 문구는 기계 번역을 초안으로만 사용했습니다. 배송지 입력 화면을 DeepL로 옮기면 ‘예:’가 일본어 はい(네)로, 상세주소의 ‘호수’가 영어 lake(湖)로, ‘배송지 이름’이 중국어 船名(배 이름)으로 바뀌는 동형이의어 오류가 생겼기 때문에, 언어마다 검수 번역과 기계 번역을 나란히 비교한 뒤 확정했습니다. 이름과 전화번호 같은 예시값은 그 나라 사용자가 실제로 쓰는 형식으로 바꾸고, 일본은 한자 이름과 후리가나를, 중국은 통관을 위한 실명을 받는 것처럼 국가마다 필요한 정보가 다른 항목은 라벨부터 다르게 정했습니다.

배송지 입력 화면의 문자열 74개를 다섯 개 언어로 감수해 보니, **문체 교정은 30건인데 실제 번역 오류가 21건**이었습니다. 톤보다 정확성이 더 큰 문제였던 셈입니다.

{% include figure.html src="/assets/work/ds-deepl.jpg" alt="DeepL 번역과 검수 번역을 나란히 놓은 표. 배송지 이름이 船名으로, 예:가 はい로 바뀐 사례 등 아홉 가지." caption="배송지 입력 화면을 DeepL로 옮긴 결과입니다. ‘배송지 이름’이 船名(배 이름)이 되고 ‘예:’가 はい(네)가 되는 동형이의어 오류 외에, 다른 행의 문장이 통째로 들어오거나 예시값을 현지 형식으로 바꾸지 않는 문제도 있었습니다." %}

{% include figure.html src="/assets/work/ds-translation-errors.jpg" alt="감수에서 나온 번역 오류 유형 표. 의미 반전 오역, 행 간 값 뒤바뀜, 간체·번체 혼용 등 여덟 가지 유형과 실제 사례, 영향이 적혀 있습니다." caption="문자열 74개를 감수한 결과입니다. 신분증 앞면 안내에 背面이 붙은 것처럼, 눈에 띄지 않지만 서류 반려로 이어지는 오류가 많았습니다." %}

번역은 사람이 매번 표를 뒤지는 대신 **LLM에게 지침을 통째로 건네는 방식**으로 돌립니다. 아래가 실제로 쓰는 작업 지침 전문입니다. 용어표 조회를 "하면 좋은 것"이 아니라 **번역 전 필수 절차(Non-negotiable)**로 두고, 요청 언어가 하나여도 항상 다섯 언어를 모두 채우게 한 것이 핵심입니다.

<details markdown="1">
<summary><b>번역 작업 지침 전문</b> — LLM에 그대로 넣는 프롬프트</summary>

````markdown
## 📁 프로젝트 컨텍스트

**서비스**
K-Pop 아티스트 관련 상품(앨범, 공식 굿즈, 포토카드, 콘서트 MD, 팬클럽 멤버십 등)을 판매하는 글로벌 커머스 웹사이트.

**타깃**
만 19~29세. 한국·중국·대만/홍콩·일본·영어권 팬덤. 모바일 우선(Mobile First), SNS 유입 비중이 높고 정보 습득 속도가 빠르며 과도하게 격식적인 문체에 거부감이 있는 층.

**참조 자료** (프로젝트 지식에 업로드된 파일)

- `표준 용어표` : 서비스 고정 용어의 5개 언어 대응표
- `자주 쓰는 표현법 표` : 반복 사용되는 문장·구문의 5개 언어 대응표

**언어 코드 및 기준 로케일**

| 표기 | 코드 | 기준 지역/관행 |
|---|---|---|
| 한국어 | KO | 대한민국 |
| 중국어 간체 | ZH-CN | 중국 본토 |
| 중국어 번체 | ZH-TW | 대만 기준(홍콩 병기 필요 시 별도 요청) |
| 일본어 | JA | 일본 |
| 영어 | EN | 글로벌 영어(미국식 철자) |

**콘텐츠 유형**
상품 상세, 카테고리/네비게이션, 버튼·라벨 등 UI 문자열, 프로모션 배너, 공지/FAQ, 주문·배송·환불 안내, 에러 및 시스템 메시지, 이메일·푸시 알림.

---

## 📋 프로젝트 지침

### 1. 번역 전 필수 절차 (Non-negotiable)

번역을 시작하기 전에 **반드시** `표준 용어표`와 `자주 쓰는 표현법 표`를 먼저 조회한다.

1. 원문을 용어 단위·문장 단위로 분해한다.
2. 두 표에 **일치 또는 유사 항목이 있는지 검색**한다.
3. 일치 항목이 있으면 **표의 번역문을 그대로 사용**한다. 자체 번역으로 대체하지 않는다.
4. 표에 없는 항목만 신규 번역한다.

**적용 우선순위** (충돌 시 상위 규칙이 이긴다)

```
표준 용어표
> 자주 쓰는 표현법 표
> 프로젝트 내 기존 번역과의 일관성
> 일반 번역
```

### 2. 출력 형식 (Output Format)

**요청 언어가 1개든 5개든, 항상 아래 5행을 모두 채워 출력한다.**
"일본어만 해줘"라는 요청에도 5개 언어를 모두 제시하고, 요청한 언어를 맨 위에 표시하거나 강조한다.

| 언어 | 번역문 |
|---|---|
| 🇰🇷 한국어 (KO) | |
| 🇨🇳 中文(简体) (ZH-CN) | |
| 🇹🇼 中文(繁體) (ZH-TW) | |
| 🇯🇵 日本語 (JA) | |
| 🇺🇸 English (EN) | |

- 여러 문자열을 한 번에 요청받은 경우, **문자열 단위로 표를 반복**하거나 키(Key)·원문·5개 언어를 열로 갖는 표로 출력한다.
- 표 아래에 **적용 내역**을 간단히 남긴다.
1. 용어표/표현법 표에서 가져온 항목
2. 신규 번역 항목
3. 판단이 필요한 항목

### 3. 톤 & 스타일 가이드

- **기준 톤**: 친근한 존댓말. 20대에게 자연스러운 구어체 어휘를 쓰되, 유행어·밈은 지양한다(빠르게 낡고 브랜드 신뢰도를 해침).
- **국문(KO)**: 해요체 기본. 문어체 한자어보다 일상 어휘 선택(예: "구매하시기 바랍니다" → "구매하세요"). 과도한 느낌표·이모지 남용 금지.
- **ZH-TW**: 대만 현지 관용 표현 우선. 본토 어휘(视频, 网络 등) 직역 금지, 대만식 대응어 사용.
- **ZH-CN**: 본토 커머스 관행에 맞춘 간결체. 번체를 기계적으로 변환하지 말고 어휘 자체를 현지화한다.
- **JA**: です・ます체 기본. 버튼·라벨은 체언 종결(명사형)로 짧게. 아티스트명·앨범명은 공식 일본 표기를 우선한다.
- **EN**: 간결한 능동태. 버튼·메뉴는 Title Case, 안내문은 Sentence case. 팬덤 커뮤니티에서 통용되는 표현(pre-order, photocard, lightstick 등)을 사용한다.
- 5개 언어의 **격식 수위와 문장 길이감이 서로 크게 어긋나지 않도록** 맞춘다.

### 4. 번역하지 않는 항목

- **고유명사**: 아티스트명·그룹명·앨범명·곡명·팬덤명은 **공식 표기**를 따른다. 각 언어권 공식 표기가 존재하면 그것을 쓰고, 없으면 원어를 유지한다. 임의 음역 금지.
- **브랜드**: 브랜드명, 서비스명, 로고 텍스트.
- **변수·태그**: `{0}`, `%s`, `{{userName}}`, `<b>`, `<br>` 등은 **개수·순서·형태를 원문과 동일하게 보존**한다.

### 5. 로컬라이제이션 규칙

- **통화**: KRW / TWD / CNY / JPY / USD 표기 관행에 맞춘다(₩1,000 / NT$ / ¥ / $).
- **날짜**: KO `2026.08.11` · ZH `2026年8月11日` · JA `2026年8月11日` · EN `Aug 11, 2026`
- **시간**: 시차 관련 안내에는 반드시 기준 시간대(KST 등)를 명기한다.
- **UI 길이**: 버튼·탭·라벨은 한국어 원문의 화면 폭을 넘지 않도록 압축한다. 초과가 불가피하면 표 아래에 ⚠️로 표시하고 축약안을 함께 제시한다.
- **법적·정책 문구**(환불, 개인정보, 배송 책임)는 의역하지 않고 원문의 법적 의미를 정확히 보존한다.

### 6. 예외 및 확인 처리

| 상황 | 처리 방법 |
|---|---|
| 용어표에 없는 신규 고정 용어를 만든 경우 | 🆕 표시 후 "용어표 등재 제안"으로 별도 정리 |
| 원문이 중의적이거나 문맥이 부족한 경우 | 임의 확정 금지. 🔺 표시 후 가능한 해석과 각각의 번역안을 함께 제시 |
| 용어표와 표현법 표가 서로 충돌하는 경우 | 용어표를 따르되, 충돌 사실을 명시 |
| 원문 언어가 한국어가 아닌 경우 | 한국어를 포함한 5개 언어 한 벌을 완성 |

### 7. 산출 전 자가 점검

- [ ] 5개 언어가 모두 채워졌는가?
- [ ] 용어표·표현법 표를 실제로 조회했고, 해당 항목을 표의 표현으로 대치했는가?
- [ ] 변수·태그가 원문과 정확히 일치하는가?
- [ ] 20대 타깃 톤에 맞는가? 지나치게 딱딱하거나 과하게 가볍지 않은가?
- [ ] 아티스트·상품 고유명사가 공식 표기인가?
````

</details>



유형을 모아 놓고 보니 원인이 하나로 모였습니다. **용어표에 없어서 매번 새로 번역한 것**입니다. 그래서 개별 오류를 잡는 대신, 배송·통관·폼 UI 용어 15종을 용어표 등재 후보로 정리했습니다. 기존 용어표가 이벤트·특전 도메인 중심이라 커머스 공통 용어가 빠져 있었기 때문입니다.

<figure class="wide-figure ds-demo">
  <iframe src="{{ '/assets/work/ds/translate.html' | relative_url }}" title="다국어 문구와 용어집 미리보기" loading="lazy" style="width:100%;height:600px;border:0;display:block"></iframe>
  <figcaption>배송지 입력 화면의 문구를 다섯 개 언어로 바꾸고, 검수 번역과 기계 번역(DeepL)을 비교할 수 있습니다. ‘운영 용어집’에서는 용어마다 정한 번역 기준을 확인할 수 있습니다. (<a href="{{ '/assets/work/ds/translate.html' | relative_url }}">새 창에서 열기</a>)</figcaption>
</figure>

### 7. LLM에게 시안 대신 규칙을 건네기

마지막으로 이 판단을 디자이너가 없는 자리에서도 재사용할 수 있도록 `design.md`를 작성했습니다. 문서는 사람과 LLM이 처음 읽는 단일 진입점으로, 충돌할 때의 우선순위(접근성 → 토큰 준수 → Do/Don't → 컴포넌트 API → 심미적 취향)와 예외 없는 절대 규칙 12개를 먼저 두고, LLM이 항상 불러오는 7줄짜리 Agent Rules Card를 따로 만들었습니다. 모든 금지 항목에는 반드시 취할 대체 방법을 함께 적고, 버튼 라벨은 ‘확인’ 대신 구체적인 동사로, 빈 상태에는 다음 행동을 두는 라이팅 규칙도 검수 항목에 포함하여 규칙을 어긴 구현을 반려할 때도 어떻게 고쳐야 하는지가 문서 안에서 해결되도록 했습니다.

문서마다 맡는 역할도 나눴습니다. 색과 간격의 실제 값은 Figma와 토큰 소스에서, 코드가 지원하는 속성은 컴포넌트 명세와 `components.json`에서 확인하고, `design.md`에는 언제 무엇을 선택하고 결과를 어떤 기준으로 검수할지만 남겼습니다. 이로인해 버튼의 값이 바뀌어도 여러 문서에 복사한 숫자를 대조할 필요가 없고, 문서의 첫 질문인 “사용자가 쓰는 화면인가, 운영자가 쓰는 화면인가”에 답하면 기본 크기와 정보 밀도, 창이 열리는 방식까지 함께 정해집니다.

<figure class="wide-figure ds-demo">
  <iframe src="{{ '/assets/work/ds/designmd.html' | relative_url }}" title="design.md 검수 예시 미리보기" loading="lazy" style="width:100%;height:720px;border:0;display:block"></iframe>
  <figcaption>같은 상품 카드를 규칙 없이 만든 경우와 design.md를 읽고 만든 경우를 비교한 예시입니다. 오른쪽 항목을 누르면 해당 규칙에 걸린 코드 줄과 화면 영역이 표시됩니다. (<a href="{{ '/assets/work/ds/designmd.html' | relative_url }}">새 창에서 열기</a>)</figcaption>
</figure>

아래가 실제 `design.md` 전문입니다. 맨 앞의 **Agent Rules Card**가 LLM이 항상 들고 가는 부분이고, 나머지 절(Components · Recipes · Surfaces · Tokens)은 해당 작업을 할 때만 펼쳐 읽도록 나눠 두었습니다. 컨텍스트를 아끼려고 "문서 전체를 매번 읽지 말라"는 지시를 문서 스스로가 2절에 적어 둔 구조입니다.

<details markdown="1">
<summary><b>design.md 전문</b> — 사람과 LLM이 함께 읽는 구현·검수 규칙</summary>

```` markdown
# Makestar Design System

하나의 디자인 시스템으로 **Consumer(외부)·Internal(내부)** 제품을 모두 구동합니다. 구현은 **`@makestarlab/design-system`(Vue)** · **`@makestarlab/design-system-react`(React)** 패키지에 있고, 화면은 이 컴포넌트를 **재구현하지 않고 import해서 조합**합니다.

> ## ⚡ Agent Rules Card — 이것만 항상 로드 (나머지 섹션은 필요할 때만)
>
> 1. **import, 재구현 금지.** UI = 패키지 컴포넌트 조합. DS export와 겹치는 컴포넌트를 로컬에 만들지 않습니다. 없는 패턴은 기존 컴포넌트 조합으로 해결(§Recipes). — *토큰·시간 절약의 1순위.*
> 2. **시맨틱 토큰만.** hex(`#FF4D89`)·palette(`pink-400`) 직접 사용 금지. 색은 유틸리티로: `bg-bg-*` / `text-fg-*` / `border-border-*` (예: `bg-bg-accent-brand1-default`, `text-fg-default`, `border-border-focused`).
> 3. **상태색 고정.** Focused=Blue(`border-focused`) · Selected 면=Pink(`bg-selected`)·외곽선=Blue(`border-selected`). Brand1 핑크 솔리드는 **화면당 1 CTA**, 병렬 트랙은 `type="brand2"`.
> 4. **다크모드 opt-in.** `.dark`를 붙인 루트/하위 트리에서만 켜집니다(안 붙이면 라이트 전용·부분 적용 가능). 그래도 시맨틱 토큰으로 작성해 **다크-레디** 유지(§Tokens).
> 5. **금지.** 그라데이션 · 4번째 표면 톤 · 패키지 컴포넌트 override(`:deep()`·`!important`·자손 셀렉터·fork) · 외부 아이콘 라이브러리 · 모호한 라벨("확인"/"제출" → 구체 동사).
> 6. **반경·아이콘.** 같은 컴포넌트 카테고리는 같은 반경. 아이콘은 `@makestarlab/design-system/icons`(181종, 1.5px 아웃라인) 먼저, 없을 때만 Material Symbols Rounded.
> 7. **서피스.** 이 앱 = `package.json`의 `makestarDesignSystem.surface`(`consumer`|`internal`). 밀도·내비·모달·기본 크기가 갈립니다(§Surfaces).
> 8. **SSOT(값이 헷갈리면 이 문서가 아니라 여기).** 토큰 = `packages/design-system/src/styles/{palette,semantic}.css` · 컴포넌트 API = 각 컴포넌트의 `*Props` 타입 · 실물·variant = showcase 앱.

## 이 문서를 싸게 쓰는 법 (토큰·시간 절약)

로컬 구현이 비싼 건 보통 ① 문서 전체를 매번 읽고 ② props를 매번 추론하고 ③ 컴포넌트를 처음부터 다시 생성하기 때문입니다. 줄이는 법:

- **컴포넌트를 만들지 말고 import해서 조합**합니다(룰 카드 #1). 생성 코드량이 가장 크게 줄어듭니다.
- **룰 카드만 상시 로드**하고, 아래 섹션·컴포넌트 표는 **해당 작업을 할 때만** 펼쳐 읽습니다(에이전트 컨텍스트 ≤200줄 권장).
- props는 산문 대신 **`*Props` 타입**(또는 생성된 `components.json` 매니페스트)에서 확인합니다.
- 반복 패턴은 **§Recipes 스니펫을 복사**해 조립합니다 — 매번 설계하지 않습니다.
- 토큰 값은 옮겨 적지 말고 **`@import '@makestarlab/design-system/styles'` 한 줄**로 가져와 시맨틱 유틸리티만 씁니다.

## Setup

```bash
# @makestarlab 스코프는 비공개(GitHub Packages). .npmrc에 인증 먼저:
#   @makestarlab:registry=https://npm.pkg.github.com
#   //npm.pkg.github.com/:_authToken=${GITHUB_TOKEN}
npm install @makestarlab/design-system        # React면 -react
```

```css
/* 토큰 전부(색·타이포·스페이싱·반경)를 한 줄로 */
@import 'tailwindcss';
@source "@makestarlab/design-system/dist";
@import '@makestarlab/design-system/styles';
```

```vue
<script setup lang="ts">
import { Button, Card, Input, cn } from '@makestarlab/design-system';
import type { ButtonProps } from '@makestarlab/design-system';
import { HeartLine, BagLine } from '@makestarlab/design-system/icons';
</script>
```

- `<script setup lang="ts">` (Options API 금지) · 조건부 클래스는 `cn(...)` · `lang="ko"`/`dir="ltr"` 기본.

## Components — import & compose

아래는 현재 export되는 컴포넌트입니다(v0.2.0). **props·variant의 최종 기준은 각 `*Props` 타입**이며, 표는 빠른 조회용 요약입니다. (✅ 안정, 🚧 작업 중)

| Component | import | 핵심 props (요약) | 언제 |
|---|---|---|---|
| **Button** 🚧 | `Button` | `type`: default/inverse/brand1/brand2/red/orange · `size`: `sm`(24)/`md`(32)/`lg`(40)/`xl`(48)/`2xl`(56)/`compact`(32) · `outline`·`ghost`·`isSelected`·`isDisabled` | 액션. brand1=화면당 1 |
| **ButtonGroup** | `ButtonGroup` | direction Horizontal/Vertical · `hasDesc` | 버튼 묶음 |
| **Input** | `Input` | `size`: `sm`(32)/`md`(40)/`lg`(48) · state default/hover/selected/typing/focus/error/filled | 텍스트 입력 |
| **Control** | `Control` | `type`: check/checkbox/radio/switch · `size`: md/lg | 체크/라디오/스위치 |
| **Selector** | `Selector` | 폼 선택 트리거+메뉴 | 기본 선택 UI |
| **DropdownList** | `DropdownList` | 메뉴 단독(트리거 커스텀), 검색형 별도 | 비표준 트리거일 때만 |
| **ListItem** | `ListItem` | `size`: sm/md/lg · `isSelected` | 선택 가능한 행 |
| **Chip** | `Chip` | `variant`: filled/line · `size`: sm/md/lg | 제거/선택 칩·필터 |
| **Badge** | `Badge` | `type`: sq/round · `size`: sm(20)/md(24)/lg(28) · `color`: default/inverse/brand1/brand2 + 8 accent | 정적 상태/분류(읽기전용) |
| **Avatar** | `Avatar` | `state`: initial/profile/icon · `size`: sm(16)/md(24)/lg(32)/xlg(48) | 사용자/아티스트 |
| **Card** | `Card` | `padding`: none/sm/md/lg · `border`·`shadow`·`hoverable` + 단일 slot | 범용 컨테이너 |
| **Infobox** | `Infobox` | `type`(10): default/brand1/brand2 + indigo/blue/green/lime/yellow/orange/red · `Bg`·`Border` on/off | 인페이지 지속 배너 |
| **Toast** | `Toast` | `type`: success/error/info/default/danger | 일시 알림 |
| **Tooltip** | `Tooltip` | 위치 Top/Bottom/Middle×Center/Left/Right · size sm/md | 호버 도움말 |
| **Tab / Tabs** | `Tab`,`Tabs` | `Tabs.type`: scrollable/fixed · `size`: sm(40)/md(48)/lg(52) | 같은 대상의 뷰 전환 |
| **SegmentControl** | `SegmentControl` | `size`: sm/md/lg · `isSelected`·`isDisabled` | 2지선다 토글 |
| **TopNavigation** | `TopNavigation` | `variant`: Title/Detail/Search · 높이 56px | 상단 바 |
| **BottomSheet** | `BottomSheet` | 슬롯 프레임, 상단 반경 16 | 모바일 시트(Consumer) |
| **Dialog** | `Dialog` | `type`: alert/custom · `size`: xs/sm/md/lg/xl | 확인 모달(Internal) |
| **DatePicker** | `DatePicker` | day default/today · `isSelected`·`isDisabled` | 날짜 선택 |
| **DataTable** | `DataTable` | Header/Cell parts · cell type Label/Input/Select/Img · `Sticky` · 기본 `sm` | 데이터 테이블(Internal) |
| **Pagination** | `Pagination` | `size`: sm/md/lg | 페이지네이션 |

**아직 패키지에 없음(🚧 추가 예정)** — import하지 말 것: `Panel`(→ 당분간 `Card`), `BottomNavigation`, `Accordion`, `Skeleton`, `Spinner`.

**컴포넌트가 없을 때**: ①기존 프리미티브 조합(§Recipes) → ②한 화면 전용이면 로컬 + `<!-- promotion candidate -->` → ③여러 화면 재사용이면 패키지에 PR. 새 색·반경·토큰이 필요하면 임의 도입 금지, 디자인팀에 제안.

## Recipes — 자주 쓰는 조합 (복사해서 조립)

props·event 이름은 각 `*Props`를 따릅니다. 패턴(어떤 컴포넌트를 어떻게 엮는지)에 집중하세요.

```vue
<!-- 상품 카드 = Card + Badge + Button (전용 상품카드 컴포넌트는 없음) -->
<Card padding="md" border hoverable>
  <img :src="thumb" class="rounded-lg w-full aspect-square object-cover" />
  <Badge type="round" color="brand1" size="sm" class="mt-2">신상</Badge>
  <p class="text-fg-default mt-1">{{ name }}</p>
  <p class="text-fg-accent-brand1-default font-bold">{{ price }}</p>
  <Button type="brand1" size="lg" class="w-full mt-2" @click="onBuy">담기</Button>
</Card>
```

```vue
<!-- 필터 바 = Selector + Chip -->
<div class="flex flex-wrap gap-2">
  <Selector v-model="category" :options="categories" size="md" />
  <Chip v-for="t in tags" :key="t" variant="line" size="md" @remove="remove(t)">{{ t }}</Chip>
</div>
```

```vue
<!-- 폼 필드 = label + Input + helper (라벨은 위, 필수 *) -->
<label class="block">
  <span class="text-fg-default">이메일 <span class="text-fg-danger-default">*</span></span>
  <Input v-model="email" size="lg" :state="error ? 'error' : 'default'" class="mt-1" />
  <p v-if="error" class="text-fg-danger-default mt-1">{{ error }}</p>
</label>
```

```vue
<!-- 확인 흐름 = Dialog(Internal) / 모바일은 BottomSheet -->
<Dialog v-model:open="open" type="alert" size="sm" @confirm="cancel">
  취소하면 응모 내역이 사라집니다.
</Dialog>
```

```vue
<!-- 빈 상태 = 다음 액션 제공 -->
<div class="py-10 text-center">
  <p class="text-fg-subtle">아직 상품이 없어요.</p>
  <Button type="brand1" size="lg" class="mt-3" @click="browse">둘러보기</Button>
</div>
```

## Surfaces — Consumer vs Internal

토큰·컴포넌트·접근성·상태색은 **공통**, 아래만 서피스에 맞춥니다. (서피스는 `makestarDesignSystem.surface`로 선언 → 에이전트·lint·빌드가 읽음.)

| 축 | Consumer (외부) | Internal (내부) |
|---|---|---|
| 디바이스 / 밀도 | 모바일 우선 / 낮음(이미지·여백) | 데스크톱 우선 / 높음(테이블·폼) |
| 1차 행동 수 | 1개(단일 CTA) | 여러 개 허용 |
| 1차 내비 / 모달 | BottomNav(예정)·TopNav / **BottomSheet** | 사이드바·TopNav / **Dialog** |
| 핵심 컴포넌트 | `Card`·`Chip`·`Badge` | `DataTable`·`Input`·`Selector` |
| 기본 크기 | 버튼 `xl`(48)·입력 `lg`(48) | 버튼 `md`(40)·데이터 `sm` |
| 라벨 톤 | "응모하기", "포토카드 받기" | "정산 승인", "주문 반려" |

## Tokens

값은 **`palette.css`(13단계 팔레트) → `semantic.css`(`:root`=Light/`.dark`=Dark) → `@theme inline`(컴포넌트가 쓰는 `--color-*`)** 3층입니다. 컴포넌트는 시맨틱만 참조하고, 전체 값은 패키지가 SSOT입니다. 자주 쓰는 시맨틱 역할:

- **Brand1/Pink** `bg-bg-accent-brand1-default`(#FF4D89, Light/Dark 동일) — 핵심 CTA·브랜드. **Brand2/Purple** `…-brand2-default`(#863DFF light → **#A066FF**=`purple-300` dark).
- **표면(면)**: 페이지 톤 `bg-default/subtle/subtlest`. **카드/패널 엘리베이션은 `bg-elevated-surface-*`**(sunken/default/raised/overlay) — 다크에서도 대비 유지(다크 sunken=black→default=`gray-990`→raised=`gray-800`). ⚠️ 다크에서 `bg-default`=`bg-subtle`(둘 다 `gray-900`)이므로 **카드 띄우기에 `bg-default/subtle` 대비를 쓰지 말 것.**
- **전경**: `text-fg-default`(순흑/백 아님) · `fg-subtle`/`fg-subtlest` · `fg-disabled`(알파).
- **상태**: `*-danger/success/warning/info` (fg/bg/border). Accent 8색은 의미 없는 분류, Status는 의미 있음 — 섞지 않기.
- **상호작용**: hover/pressed는 솔리드 회색이 아니라 `interaction-hovered`/`-pressed` 알파 오버레이.

**Dark mode (opt-in·부분 적용).** 기본은 라이트. `.dark`를 **루트 또는 하위 트리**에 붙일 때만 켜지고(`@custom-variant dark (&:where(.dark, .dark *))`), 안 붙이면 라이트 전용으로 출시 가능합니다. `prefers-color-scheme` 자동 분기 아님. 서피스별 독립 선택(예: Internal 라이트 전용, Consumer 다크 토글). **켜든 안 켜든 컴포넌트는 시맨틱 토큰으로만 작성**해 다크-레디를 유지합니다(라이트 전용 hex 하드코딩 금지). 규칙: 핑크는 모드 무관 동일, 퍼플만 다크에서 한 칸 밝게(400→300), 본문·배경 순흑백 금지(`bg-elevated-surface-sunken` 예외).

**Typography.** `--font-sans` = `'Pretendard Variable', 'Pretendard JP Variable', -apple-system, …`(1순위 Pretendard Variable). 기본 본문 14px(`Body/Medium`), line-height 1.4~1.55, letter-spacing −0.3px. 위계는 **여백·웨이트 먼저, 크기는 그다음** — 같은 14px에서 `Body/Medium` vs `Label/Medium`로 대비를 만든 뒤에야 크기를 키웁니다. 한 화면 3웨이트 이하. (전체 스케일: `tokens/typography`.)

**Spacing / Radius.** 4px 기반(8px 리듬). `tokens/spacing`(px~24 rem 스케일)·`radius`(`sm`4/`md`6/`lg`8/`xl`12/`2xl`16/`full`)가 export됩니다. 반경: Button `md~2xl`=8 / `sm`·`compact`=6 · Input 8 · Control 3~4 · Chip `full` · Dropdown/Infobox/SegmentControl 12 · Card/Toast/Dialog 16 · Avatar/Radio/Toggle `full`. 같은 카테고리는 같은 반경(단 Button·Control은 size별 차이가 정상).

## Layout & Elevation

- **그리드**: 브레이크포인트 540/800/1024/1240/1440. Consumer는 단일 컬럼→다단, 1240 캡. Internal은 사이드바+콘텐츠 풀폭.
- **분리 우선순위**: ①여백 ②표면 톤(페이지) 또는 `bg-elevated-surface-*`(카드) ③1px 헤어라인 `border-default` ④그림자(일시 UI에만).
- **Elevation**: Flat(면 없음) · Hairline(`border-default`) · Sunken(`bg-elevated-surface-sunken`) · Default(`…-default`, 그림자 없음) · Raised(`…-raised`+`shadow-raised`) · Overlay(드롭다운·토스트·다이얼로그·시트, `…-overlay`+`shadow-overlay`). 인라인 카드·입력·버튼엔 그림자 금지.
- **z-index**: 본문 0 → 고정 chrome(사이드바·sticky 헤더 포함) ≤10 → 오버레이(드롭다운·모달·툴팁·시트) 50 → Toast. 고정 chrome에 `z≥50` 금지. `Selector`·`DropdownList`는 in-DOM이라 조상의 `overflow:hidden`·`transform`(stacking context)에 갇히지 않게 — 잘리면 클립 제거 또는 Portal 오버레이로.

## Accessibility

- 키보드 포커스 링 = 파랑(`border-focused`), 모든 인터랙티브 요소 키보드 도달. 아이콘 단독 버튼 `aria-label`, 장식 아이콘 `aria-hidden`.
- 대비: 본문·배경 순흑백 금지(`bg-elevated-surface-sunken` 예외). `prefers-reduced-motion` 존중.
- 터치 48×48: 모바일 버튼 `xl`(48)/`2xl`(56)(`lg`=40은 미달), 입력 `lg`(48). 데스크톱 버튼 `md`~`lg`·입력 `md`. ※ `lg`는 컴포넌트별 픽셀이 다름(Button 40 / Input 48).

## Automation — 한 장으로 규칙을 강제하기

저장소엔 이미 **빌드 측 가이드 `docs/design.md`**(토큰 아키텍처·상태 패턴) · **`.claude/rules/`** · **`AGENTS.md`** · **`docs/component-sync-rules.md`**(Vue↔React 패리티)가 있습니다. 이 문서는 그 **소비 측 짝**이며, 아래 3층으로 적용을 자동화합니다.

1. **에이전트 컨텍스트** — 위 *Rules Card*를 각 앱 루트 `CLAUDE.md`(또는 기존 `.claude/rules/`)에 인라인(≤200줄)하고, 전체 문서·컴포넌트 표는 `@import`나 path-scoped로 **필요할 때만** 로드. `surface` 값을 명시.
2. **토큰 sync** — `palette.css`/`semantic.css`/`*Props`에서 이 문서의 표와 `components.json` 매니페스트를 **생성**하고 CI에서 드리프트 검사(문서가 패키지와 어긋나면 실패).
3. **Lint/CI 강제** — hex·palette 직접참조 금지, 외부 아이콘 import 금지, 그라데이션·override 금지, 반경/z-index 허용값만, **DS export와 겹치는 로컬 재구현 금지**. `surface`별 규칙은 공유 ESLint 팩토리로 토글. pre-commit+CI 게이트.

## Planned / Known Gaps

- **추가 예정 컴포넌트**: Panel · BottomNavigation · Accordion · Skeleton · Spinner(현재 미포함 — 당분간 조합/`Card`로 대체).
- 컴포넌트 props·slot·event의 최종 기준은 각 `*Props`·소스. 이 표는 요약.
- Motion 토큰(duration·easing)·Selector Portal 옵션·차트 다계열 색 순서는 컴포넌트 소스에서 확정.
- Button 🚧 등 일부는 작업 중 — 사용 전 최신 상태 확인.
````

</details>

## 결과

`design.md`와 UX 라이팅 지침은 디자이너와 개발자만을 위한 문서로 끝나지 않았습니다. 전사에 배포하여 사업운영팀, 고객감동팀처럼 디자인이나 개발과 관계없는 직군의 구성원도 LLM으로 화면과 문구를 만들 때 같은 기준을 쓰게 되었고, 회사 전체가 AX로 전환하는 과정에서도 팀마다 다른 디자인이 생기지 않도록 하는 공통 기준이 되었습니다.

이제 버튼 하나를 검토할 때도 디자이너는 Figma에서 의도한 상태를, 구현자는 가이드에서 같은 상태의 동작을, LLM은 `design.md`와 라이팅 지침에서 같은 규칙과 말투를 확인할 수 있습니다. 팀에 남긴 것은 완성된 버튼과 테이블뿐 아니라, 다음 화면을 만드는 사람이 같은 질문에 같은 답을 할 수 있는 판단 기준입니다. [메이크스타 디자인 시스템 가이드](https://makestar-ds-docs.vercel.app/) · [design.md](https://makestar-ds-docs.vercel.app/design.md)

## 정량적 결과

<figure class="wide-figure ds-stats" aria-label="메이크스타 디자인 시스템 Vol.2의 구성 규모">
  <div><strong>5</strong><span>Figma 기초 요소</span><small>색상·타이포그래피·아이콘·오브젝트 스타일·레이아웃</small></div>
  <div><strong>28</strong><span>Figma 컴포넌트 페이지</span><small>데이터 테이블·타임피커 작업 중</small></div>
  <div><strong>19</strong><span>웹 가이드 컴포넌트</span><small>상태를 직접 확인하는 예시 포함</small></div>
  <div><strong>60+</strong><span>시맨틱 토큰</span><small>10개 이상의 색상 계열</small></div>
  <div><strong>151</strong><span>다국어 운영 용어</span><small>문구 패턴 60개 · 5개 언어</small></div>
  <div><strong>183</strong><span>아이콘</span><small>1.5px 아웃라인</small></div>
  <div><strong>12</strong><span>design.md 절대 규칙</span><small>제출 전 체크리스트 12개 항목</small></div>
  <div><strong>13</strong><span>UX 라이팅 체크 항목</span><small>핵심 가치 5 · 문체 5 · 원칙 3</small></div>
  <figcaption>메이크스타 디자인 시스템 Vol.2의 구성 규모입니다.</figcaption>
</figure>

Figma 라이브러리에는 다섯 가지 기초 요소와 컴포넌트 페이지 28개를 정리했고, LLM으로 구현한 웹 가이드에는 19개 컴포넌트와 60여 개의 시맨틱 토큰, 31단계의 타입 스케일, 183종의 아이콘을 담아 문서만 읽고도 같은 값을 찾아 쓸 수 있게 했습니다. `design.md`에는 12개의 절대 규칙과 제출 전 12개 항목의 구현 체크리스트를, UX 라이팅 지침에는 5가지 핵심 가치와 5가지 문체 규칙, 13개 항목의 체크리스트를, 번역 지침에는 5개 언어의 운영 용어 151개와 문구 패턴 60개를 두어, 사람과 LLM 모두 같은 항목으로 화면과 문구를 검수할 수 있습니다.

코드 라이브러리를 처음 세운 과정은 [Design System 구축기]({{ '/blog/design-system/' | relative_url }})에 따로 기록했습니다.

<script>
addEventListener('message', e => {
  const h = e.data && e.data.dsHeight;
  if (h) document.querySelectorAll('.ds-demo iframe').forEach(f => { if (f.contentWindow === e.source) f.style.height = h + 'px'; });
});
</script>
