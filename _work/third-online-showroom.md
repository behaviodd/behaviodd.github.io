---
layout: project
title: 팬데믹 시대, 매트리스 체험관의 상담을 온라인으로 옮기기
company: 삼분의일
period: 2020~2024
role: UX/UI 디자인 (디자인 1명, 프론트엔드 1명, 백엔드 1명, 마케팅 2명)
order: 6
card_year: "2020~2024"
cover: /assets/work/showroom-card.png
card_video: /assets/work/showroom-card.webm
cover_alt: 삼분의일 온라인 체험관의 제품 프로필 모바일 화면
show_card_description: true
description: 매장 상담으로 팔던 매트리스를 온라인에서 고를 수 있게 공식몰을 개편해 6주 만에 출시했습니다. 체험관 구매계약과 발주를 잇는 어드민도 함께 설계했습니다.
tags: ["리서치", "커머스"]
tint: sand
tldr:
  - "팬데믹으로 막힌 체험관 상담. 광고에서 본 제품을 찾고 고르기 어려운 공식몰. 수작업으로 하던 물류 발주."
  - "부서별 담당자 인터뷰를 바탕으로 발주 자동화 어드민과 체험관 구매계약 시스템을 먼저 설계. 이후 공식몰 탐색, 옵션 선택, 체험 예약 화면 개편."
  - "디자인 시스템을 바탕으로 공식몰 리뉴얼 6주 만에 출시. 수기 계약과 엑셀 발주를 어드민으로 이전."
---

삼분의일 온라인 체험관은 체험관에서 상담받고 사던 매트리스를 온라인에서도 고르고 살 수 있게 만든 삼분의일 공식몰입니다. 공식몰을 바꾸기 전에 발주를 자동화하는 어드민과 체험관 구매계약 시스템을 먼저 만들었고, 공식몰 리뉴얼은 6주 만에 출시했습니다.

<dl class="td-role">
  <dt>팀 구성</dt><dd><span>디자인 1명</span><span>프론트엔드 1명</span><span>백엔드 1명</span><span>마케팅 2명</span></dd>
  <dt>역할 및 기여도</dt><dd class="list"><span>UX/UI 디자인</span><span>프로젝트 진행 및 워크플로우 구축</span><span>백오피스, 물류 시스템 기획</span></dd>
  <dt>범위</dt><dd><span>공식몰(웹사이트)</span><span>체험관 구매계약 시스템</span><span>어드민(백오피스)</span></dd>
</dl>

## 팬데믹과 체험관

삼분의일에 합류한 직후 코로나19가 시작됐습니다. 삼분의일 매트리스는 객단가가 100만 원이 넘는 제품이라 체험관에서 직접 누워 보고 상담받는 과정이 구매에 큰 영향을 줬습니다. 방역 조치로 체험관 영업이 어려워지면서 오프라인 매출이 줄었습니다.

온라인 광고를 본 고객이 체험관과 공식몰에서 각각 어떤 과정을 거쳐 구매하는지 정리하고 단계마다 생기는 불편을 찾았습니다. 체험관에서 고객이 얻던 정보와 설명을 공식몰에서도 줄 수 있으면 온라인에서도 고가 제품을 팔 수 있다고 판단했습니다.

<figure class="wide-figure ds-demo">
  <iframe src="{{ '/assets/work/showroom/journey.html' | relative_url }}" title="온라인 광고 이후의 구매 여정과 페인포인트" loading="lazy" style="width:100%;height:470px;border:0;display:block"></iframe>
  <figcaption>주황색이 페인포인트입니다. 온라인 경로의 페인포인트를 누르면 그 문제를 어떤 화면으로 풀었는지 보입니다.</figcaption>
</figure>

## 광고에서 본 제품을 바로 찾게

광고를 보고 들어온 고객이 광고 속 제품을 찾고 제품 정보를 빠르게 훑을 수 있게 했습니다. 첫 화면에서 스크롤하지 않아도 누를 수 있는 위치에 버튼을 두었습니다.

기존 스토어 메인은 프로모션 배너가 화면을 크게 차지해 제품을 찾으려면 한참 내려야 했습니다. 배너를 줄이고 그 아래에 카테고리 버튼을 두었습니다. 프로모션은 제품 썸네일에 표시해 할인 대상을 탐색 중에 알 수 있게 했고, 체험관 전용 제품도 온라인에서 살 수 있게 올렸습니다.

{% include figure.html src="/assets/work/showroom/store.jpg" alt="스토어 메인 As-is와 To-be. 큰 배너 대신 카테고리 버튼과 프로모션 썸네일을 둔 개편 화면과 변경점 주석" caption="스토어 메인 As-is와 To-be" width="wide" zoom=true iw=2595 ih=2220 %}

제품을 찾은 다음에는 가격과 다른 구매자의 평가를 확인하게 됩니다. 상단의 제품 썸네일을 줄이고 제품명 옆에 가격과 리뷰 요약을 모았습니다. 리뷰 요약을 누르면 리뷰 영역으로 바로 이동합니다.

{% include figure.html src="/assets/work/showroom/product.jpg" alt="제품 프로필 As-is와 To-be. 제품명 옆에 가격과 리뷰 요약을 배치한 개편 화면과 변경점 주석" caption="제품 프로필 As-is와 To-be" width="wide" zoom=true iw=2551 ih=2050 %}

## 체험관의 설명을 공식몰로

체험관에서는 옵션 이름을 몰라도 세일즈 매니저의 설명을 듣고 고를 수 있었습니다. 기존 공식몰에서는 목록을 열어 이름만 보고 골라야 했습니다. 선택지를 버튼으로 펼치고 단계마다 무엇을 고르는지 설명을 붙였습니다. 설명 문구는 세일즈 매니저가 직접 말하는 듯한 말투로 썼고, 더 알고 싶은 고객에게는 관련 글을 연결했습니다. 페이지 어디서든 리뷰나 옵션 선택으로 돌아갈 수 있게 상단에 고정 헤더를 두었습니다.

{% include figure.html src="/assets/work/showroom/options.jpg" alt="옵션 선택 As-is와 To-be. 목록형 옵션을 설명이 붙은 버튼형 선택지와 고정 헤더로 바꾼 화면" caption="옵션 선택 As-is와 To-be" width="wide" zoom=true iw=2685 ih=2050 %}

체험관은 그동안 입소문에 기대고 있어서 블로그나 SNS 후기 말고는 내부나 체험 과정을 미리 볼 방법이 없었습니다. 마케팅팀과 체험관 방문 고객 데이터를 함께 보고, 예약 페이지에서 체험관 내부 사진과 체험 과정을 먼저 볼 수 있게 했습니다. 제품 페이지의 단계별 선택 흐름도 일부 가져와 페이지 안에서 예약까지 이어지게 했습니다.

{% include figure.html src="/assets/work/showroom/booking.jpg" alt="체험 예약 As-is와 To-be. 체험관 내부 사진과 슬로건을 앞세운 예약 페이지" caption="체험 예약 As-is와 To-be" width="wide" zoom=true iw=2658 ih=2050 %}

## 공식몰보다 먼저 만든 어드민

기획하면서 더 급한 문제를 찾았습니다. 매출 100억 원을 바라보는 회사였지만 체험관을 비롯한 모든 물류 발주를 손으로 하고 있었습니다. 발주 오류가 잦았고 매출이 늘수록 담당자의 일도 늘었습니다.

그래서 공식몰 리뉴얼을 잠시 미루고 물류 발주를 자동화하는 어드민과, 이 어드민과 연결되는 체험관 구매계약 시스템을 먼저 만들었습니다. 어드민이 생기자 담당자들의 작업 시간과 실수가 줄었고, 코로나19 시기에 재택근무를 할 수 있는 환경도 갖춰졌습니다.

<figure class="wide-figure ds-demo">
  <iframe src="{{ '/assets/work/showroom/blueprint.html' | relative_url }}" title="구매 단계별 공식몰, 구매계약 시스템, 어드민의 역할" loading="lazy" style="width:100%;height:470px;border:0;display:block"></iframe>
  <figcaption>고객의 구매 단계를 누르면, 그 단계에서 공식몰과 구매계약 시스템, 어드민이 각각 맡는 일이 강조됩니다.</figcaption>
</figure>

부서별 담당자를 인터뷰해 불편을 모으고 해결 방안을 정리했습니다. 일반 쇼핑몰 어드민의 구조를 바탕으로 체험관 예약, 구매계약 체결 시 자동 발주처럼 삼분의일에 필요한 기능을 더했습니다.

<figure class="wide-figure ds-demo">
  <iframe src="{{ '/assets/work/showroom/roles.html' | relative_url }}" title="부서별 페인포인트와 어드민 요구사항" loading="lazy" style="width:100%;height:520px;border:0;display:block"></iframe>
  <figcaption>어드민 영역을 고르면 그 기능을 필요로 한 부서와 요구사항이 함께 강조됩니다.</figcaption>
</figure>

## 채널은 달라도 어드민은 하나

삼분의일 어드민은 공식몰 주문, 체험 예약, 오프라인 구매계약을 모두 담는 하나의 백오피스입니다. 채널마다 따로 쌓이던 주문 정보가 한곳에 모였습니다.

세일즈 매니저는 어드민에서 체험관 방문 고객 정보를 확인하고, 상담이 끝나면 태블릿으로 구매계약서를 작성합니다. 계약이 체결되면 주문이 어드민으로 넘어가고, 물류 담당자는 같은 어드민에서 주문을 확인하고 발주합니다.

{% include figure.html src="/assets/work/showroom/admin.jpg" alt="어드민 체험관 예약관리, 태블릿 구매계약서, 어드민 주문 확인과 발주 화면이 화살표로 이어진 흐름" caption="체험관 예약관리에서 구매계약과 물류 발주로 이어지는 흐름. 체험관의 세일즈 매니저와 본사의 물류 담당자가 같은 어드민을 씁니다." width="wide" zoom=true iw=3264 ih=1062 %}

## 결과

공식몰 리뉴얼은 [삼분의일 디자인 시스템]({{ '/work/third-design-system/' | relative_url }})의 컴포넌트를 바탕으로 6주 만에 출시했습니다. 수기로 쓰던 구매계약과 엑셀로 하던 발주는 어드민으로 옮겼습니다.

{% include figure.html src="/assets/work/showroom/retro.jpg" alt="공식몰 스토어, 리뷰, 체험관 예약, 주문 및 배송, 주문서, 슬립큐브 랜딩 등 개편한 화면 모음" caption="개편한 공식몰과 주문, 배송 화면 모음" width="wide" zoom=true iw=2599 ih=1778 %}

합류했을 때 삼분의일은 3년 차 스타트업이었지만 디지털 프로덕트라고 할 만한 내부 시스템이 거의 없었습니다. 세일즈 매니저와 물류 담당자처럼 IT 밖에서 일하던 사람들이 이 시스템의 첫 사용자였고, 어드민은 이들을 인터뷰해 모은 업무 순서를 바탕으로 설계했습니다.

<script>
addEventListener('message', e => {
  const h = e.data && e.data.dsHeight;
  if (h) document.querySelectorAll('.ds-demo iframe').forEach(f => { if (f.contentWindow === e.source) f.style.height = h + 'px'; });
});
</script>
