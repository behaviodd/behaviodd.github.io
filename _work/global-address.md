---
layout: project
title: 주문서에 쓴 호실이 송장에서 사라지는 이유
company: 메이크스타
order: 1
cover: /assets/work/address-ko-zh.svg
zoom_cover: true
show_card_description: true
cover_alt: 배송지 등록 화면의 국문과 중문 예시. 같은 위치에서 배송 국가를 고른 뒤 현지 주소를 입력합니다.
description: 메이크스타의 해외 배송지 입력을 개편했습니다. 고객이 현지 주소를 찾는 단계부터 물류팀이 사용할 영문 주소를 확인하는 단계까지 연결했습니다.
---

고객은 건물과 호실까지 적었는데 물류팀이 받은 주소는 중간에서 끝나는 주문이 있었습니다. 물류팀은 원래 주문서를 열어 누락된 내용을 찾아야 했습니다. 그래도 어느 곳으로 보내야 할지 알 수 없으면 고객에게 다시 물었습니다. 잘못된 주소로 발송해 반송되면 배송비가 두 배로 드는 경우도 있었습니다.

## 주문서에서 시작된 오류가 물류 단계에서 드러났습니다

기존 주문서는 Google 주소 검색을 사용했습니다. 중국 본토에서는 검색이 열리지 않았고, 고객이 현지 지명을 영문으로 옮기는 과정에서 철자가 틀리기도 했습니다. 검색에 성공해도 문제가 남았습니다. 검색 결과에 이미 포함된 지역명과 고객이 직접 입력해야 하는 상세주소의 경계가 분명하지 않았습니다.

고객이 상세주소에 같은 지역명을 다시 쓰면 전체 주소가 길어졌습니다. 이 주소가 물류관리시스템(WMS)의 글자 수 제한을 넘으면 뒤쪽이 잘렸습니다. 물류팀이 호실을 복원하는 데 시간을 쓰고 있었지만, 제가 먼저 바꿀 수 있는 지점은 고객이 주문서에서 **이미 채워진 주소와 더 써야 할 주소를 구분하는 순간**이었습니다. 또 하나는 주문을 마치기 전에 **송장에 쓰일 영문 표기를 직접 확인하는 순간**이었습니다.

<figure class="design-detail">
  <a href="{{ '/assets/work/address-flow-comparison.png' | relative_url }}" aria-label="배송지 입력 개편 전후 흐름 크게 보기"><img src="{{ '/assets/work/address-flow-comparison.png' | relative_url }}" alt="배송지 입력, 국가 선택, 주소 입력, 저장·확인 네 단계별 기존 문제와 개편 화면" loading="lazy"></a>
  <figcaption>기존 흐름에서 문제가 생긴 지점과 개편 화면을 네 단계로 대응시켰습니다.</figcaption>
</figure>

## 배송 국가를 먼저 받아, 고객이 익숙한 정보로 주소를 찾게 했습니다

개편한 주문서에서는 배송 국가를 고르면 그 지역에서 쓸 수 있는 검색 방식과 입력 항목이 나타납니다. 한국에서는 도로명을 검색합니다. 중국 본토에서는 검색창에 전체 주소를 쓰는 대신 **성 → 시 → 구**를 차례로 고릅니다. 그 아래 첫 번째 상세주소에는 도로명과 번지를, 두 번째 상세주소에는 건물과 호실을 적습니다. 이미 선택한 지역명을 상세주소에 반복할 이유가 줄고, 고객이 직접 입력해야 할 시작점도 분명해집니다.

<figure class="design-detail">
  <a href="{{ '/assets/work/address-region.png' | relative_url }}" aria-label="성·시·구 선택란과 상세주소 입력 예시 원본 크게 보기"><img src="{{ '/assets/work/address-region.png' | relative_url }}" alt="성·시·구 선택란과 상세주소 입력 예시" loading="lazy"></a>
  <figcaption>중국 본토 배송지의 지역 선택과 직접 입력 항목</figcaption>
</figure>

다른 지역에도 같은 선택 목록을 적용할 수는 없었습니다. 홍콩에서는 **건물명**으로 검색한 뒤 층과 호를 적도록 했습니다. 대만에서는 **시·현과 구**를 선택하면 우편번호가 채워집니다. 일본에서는 **우편번호**로 주소를 찾도록 일본우정국 데이터를 활용했습니다. 대만과 홍콩에는 현지 주소 API를 사용했습니다. 국가마다 검색의 출발점은 달라도, 찾은 정보는 다시 쓰지 않고 빠진 부분만 보완하는 흐름은 같습니다.

## 영문 지명은 입력 중에, 호실까지 포함한 전체 주소는 저장 후에 확인합니다

입력란을 나누는 것만으로는 고객이 쓴 현지어 주소가 어떻게 영문 송장으로 옮겨지는지 알기 어려웠습니다. 중국 주소를 예로 들면, 고객이 ‘深圳市’를 고르는 즉시 해당 입력란 아래에 ‘Shenzhen’을 표시했습니다. 지명을 직접 영문으로 옮길 필요가 없고, 다른 지역을 골랐다면 해당 항목에서 바로 다시 선택할 수 있습니다.

<figure class="design-detail">
  <a href="{{ '/assets/work/address-pinyin.png' | relative_url }}" aria-label="선택한 广东省 아래에 Guangdong, 深圳市 아래에 Shenzhen이 표시된 화면 원본 크게 보기"><img src="{{ '/assets/work/address-pinyin.png' | relative_url }}" alt="선택한 广东省 아래에 Guangdong, 深圳市 아래에 Shenzhen이 표시된 화면" loading="lazy"></a>
  <figcaption>입력란 바로 아래에서 확인하는 영문 지명</figcaption>
</figure>

저장 후에는 **현지어 주소와 송장용 영문 주소를 주문서에 함께 표시**했습니다. 아래 예시에서 현지어 주소의 맨 뒤에 있는 ‘A座1201室’는 영문 주소 맨 앞의 ‘Room 1201, Block A’에 해당합니다. 고객은 가장 구체적인 배송 정보인 호실까지 영문 표기에 들어갔는지 대조하고, 빠진 내용이 있으면 주문서의 ‘변경’에서 수정할 수 있습니다.

<figure class="design-detail">
  <a href="{{ '/assets/work/address-saved.png' | relative_url }}" aria-label="저장된 현지어 주소와 송장용 영문 주소가 함께 표시된 배송 정보 원본 크게 보기"><img src="{{ '/assets/work/address-saved.png' | relative_url }}" alt="저장된 현지어 주소와 송장용 영문 주소가 함께 표시된 배송 정보" loading="lazy"></a>
  <figcaption>주문 전에 대조하고 수정할 수 있는 최종 배송지</figcaption>
</figure>

## 물류팀이 확인한 이벤트당 최대 주소 오류는 약 400건에서 30건으로 줄었습니다

물류기획팀이 개편 전후 각각 **주소 오류가 가장 많았던 이벤트**를 집계했습니다. 개편 전에는 한 이벤트에서 약 400건이 확인됐고, 개편 후 가장 많았던 이벤트에서는 약 30건이었습니다. 주소 오류가 한 건도 없었던 이벤트도 있었습니다. 이벤트별 총주문량은 집계되지 않아, 이 수치로 비교할 수 있는 범위는 주문 대비 오류율이 아니라 이벤트당 최대 오류 건수입니다.

<figure style="margin: 1.5rem 0" aria-label="물류기획팀이 확인한 이벤트당 최대 주소 오류 건수. 이전 약 400건, 최근 약 30건.">
  <figcaption><strong>이벤트당 최대 주소 오류 건수</strong></figcaption>
  <div style="display:grid;grid-template-columns:2.5em 1fr 5em;align-items:center;gap:.65em;margin-top:1em">
    <span>이전</span><span aria-hidden="true" style="background:#edf0f2"><span style="display:block;width:100%;height:1.15em;background:#657487"></span></span><strong>약 400건</strong>
    <span>최근</span><span aria-hidden="true" style="background:#edf0f2"><span style="display:block;width:7.5%;height:1.15em;background:#176b64"></span></span><strong>약 30건</strong>
  </div>
</figure>

## 배송지 입력해 보기

아래에서 ‘배송지’ → ‘예시 배송지’를 선택하고 호실을 바꿔 보세요. ‘수정하기’를 누르면 주문서에 남는 현지어 주소와 영문 주소를 대조할 수 있습니다.

<iframe class="address-prototype" src="{{ '/assets/work/address-demo.html' | relative_url }}" title="국가별 배송지 입력 프로토타입"></iframe>
