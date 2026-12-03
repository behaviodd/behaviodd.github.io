---
layout: project
title: 글로벌 배송의 주소 입력 개선
company: 메이크스타
period: 2주 스프린트
role: 정책 기획·디자인
order: 3
card_year: "2026"
cover: /assets/work/address-ko-zh.svg
zoom_cover: true
show_card_description: true
cover_alt: 배송지 등록 화면의 국문과 중문 예시. 같은 위치에서 배송 국가를 고른 뒤 현지 주소를 입력합니다.
description: 해외 배송 주문서에서 반복되던 주소 중복 표기와 송장 주소 잘림 문제를 국가별 입력 방식과 영문 주소 확인 절차로 개선했습니다.
tags: ["정책 기획", "커머스"]
tint: sand
frame: /assets/frames/global-address.jpg
---

## 프로젝트 개요

글로벌 배송의 주소 입력 개선은 메이크스타 공식몰에서 해외 배송지를 입력하는 주문서의 구조와 정책을 다시 설계한 프로젝트입니다. 배송 국가에 따라 사용자가 익숙한 방식으로 주소를 찾고, 송장에 쓰일 영문 주소를 주문 전에 직접 확인할 수 있도록 개선하여 물류 담당자가 출고 직전에 주소를 하나씩 손보던 작업을 줄이고자 했습니다.

1차 개편(2026년 9월)에서는 주문서의 입력 흐름과 국가별 입력 구조를 새로 만들었고, 2차 개편(2026년 11월~12월)에서는 국가마다 달랐던 검색 화면과 입력 규칙을 하나로 정리했습니다. 두 번의 개편 모두 정책 기획과 디자인을 맡았습니다.

## 문제 정의

### 같은 주소, 두 번의 표기

기존 주문서는 결제 화면 안에서 배송지 이름, 배송 국가, 받는 사람, 연락처, 주소를 한 번에 입력하는 구조였습니다. 사용자가 Google 주소 검색으로 지역을 선택해도 어느 부분까지 주소가 채워졌는지 확인하기 어려웠고, 상세주소 칸에는 어디서부터 입력해야 하는지에 대한 안내가 없었습니다. 이로인해 이미 선택한 성·시·구나 도로명을 상세주소에 다시 입력하는 주소 중복 표기가 발생했습니다.

### 송장에서 잘리는 주소

중복 표기로 길어진 주소는 출고 단계에서 다시 문제가 되었습니다. WMS와 택배사 송장은 주소를 한 줄에 35자씩 받기 때문에 제한을 넘은 주소는 뒷부분이 잘리거나 단어 중간에서 끊긴 채로 전달되었고, 송장이 발급되더라도 택배사가 주소가 불확실하다고 판단하여 정확한 주소 확인을 다시 요청했습니다.

물류기획팀에 확인해 보니 주소를 35자 이내로 줄일 수 없는 주문은 모든 이벤트에서 꾸준히 발생하고 있었고, 이벤트별로 적게는 10건 미만, 많게는 400건 이상이었습니다. 담당자가 이 주문들을 한 건씩 35자 이내로 줄이고 어드민에서 원문 주소와 대조하는 동안 현장 출고까지 함께 지연되는 상황이었습니다.

<figure class="report-quotes">
  <div class="rq">
    <p class="rq-meta"><span class="rq-av rq-av3">물</span><b>물류기획팀 답변</b><span>2026년 9월 · 주소 입력 고도화 논의</span></p>
    <blockquote>말씀하신 주소 축약 불가 사례는 모든 이벤트에서 지속적으로 발생하고 있습니다. 이벤트별로 적게는 10건 미만, 많게는 400건 이상 발생합니다.</blockquote>
    <blockquote>이 작업에 상당한 시간이 소요되며 현장 출고까지 함께 지연되고 있어, 개선 긴급도는 높은 편입니다.</blockquote>
    <p class="rq-ex"><span>송장 1줄</span><code>Flat ○○ ○/F Tsim Sha Tsui Distr</code><span>송장 2줄</span><code>ict ○○○○</code></p>
  </div>
  <figcaption>주소 입력 고도화 과제를 논의한 사내 채널에서 발췌했습니다. 35자 단위로 나뉜 송장 주소는 단어 중간에서 끊깁니다(주소는 구조만 남겼습니다).</figcaption>
</figure>

### 검색이 열리지 않는 지역

기존 주문서에서 사용하던 Google 주소 검색은 중국 본토에서는 열리지 않아, 사용자가 현지 지명을 직접 영어로 옮겨 적어야 했습니다. 이 과정에서 철자 오류가 생기기도 했고, 사용자는 자신의 주소를 알고 있음에도 해외 배송에 쓰이는 영문 표기까지 알아야 주문을 마칠 수 있었습니다.

## 솔루션 과정

문제를 해결하기 위해 가장 먼저 주소가 어디에서 길어지고, 누가 그것을 바로잡을 수 있는지부터 다시 살펴봤습니다.

### 1. 주소가 길어지는 지점 찾기

물류기획팀이 출고 직전에 할 수 있는 일은 이미 길어진 주소를 35자에 맞춰 줄이는 것뿐이었고, 어느 부분이 중복인지는 원문과 한 건씩 대조해야만 알 수 있었습니다. 반면 사용자는 자신의 주소를 정확히 알고 있지만 송장에 어떤 영문 주소가 쓰일지는 확인할 방법이 없었습니다. 주소가 길어지고 순서가 흐트러지는 지점은 출고 단계가 아니라 사용자가 처음 주소를 입력하는 주문서였고, 주소를 가장 잘 아는 사람도 사용자였습니다.

근본적으로는 주소를 세 개의 필드로 나누어 WMS까지 그대로 전달하는 방법도 함께 검토했지만, 이 방법은 WMS 업데이트와 외부 개발이 필요해 물류 시스템 고도화 일정과 묶어 따로 진행하기로 했습니다. 그래서 1차 개편은 주문서 입력 단계에 집중하고 다음 두 가지를 목표로 세웠습니다.

- 입력 단계: 현지에서 쓰는 정보로 주소를 찾고, 이미 채워진 부분은 다시 입력하지 않도록 한다.
- 저장 단계: 송장에 쓰일 영문 주소를 원문과 함께 보여주고 주문 전에 수정할 수 있도록 한다.

### 2. 국가를 먼저 고르는 주문서

두 목표를 기준으로 기존 주문서를 다시 보니, 가장 먼저 바꿔야 할 것은 입력 순서였습니다. 기존 주문서는 배송지 이름을 먼저 입력하고 세 번째 칸에서야 배송 국가를 선택하는 구조였기 때문에, 국가마다 다른 입력 방식을 보여주려면 국가를 먼저 정하는 구조가 필요했습니다. 또한 결제 금액과 약관 동의까지 한 화면에 섞여 있어 사용자가 입력한 주소를 따로 확인할 자리도 없었습니다.

그래서 결제 화면에는 ‘배송지 입력’ 버튼만 남기고, 버튼을 누르면 배송 국가부터 선택하는 별도의 입력 화면으로 이동하도록 입력과 결제를 분리했습니다. 저장한 뒤에는 결제 화면에 받는 사람, 연락처, 주소를 요약한 카드와 ‘변경’ 버튼이 남아 결제 전에 한 번 더 확인할 수 있습니다.

<figure class="wide-figure address-compare">
  <iframe src="{{ '/assets/work/address-compare.html' | relative_url }}" title="배송지 입력 개편 전후 비교 프로토타입" loading="lazy" style="width:100%;height:860px;border:0;display:block"></iframe>
  <figcaption>두 화면 모두 당시 Figma 시안을 옮긴 것이고 직접 입력해 볼 수 있습니다. ‘개편 전’에서 국가를 바꾸거나 주소를 검색하면 그 단계에서 생긴 문제가, ‘개편 후’에서 배송지를 입력하고 저장하면 바뀐 점이 오른쪽에 표시됩니다. (<a href="{{ '/assets/work/address-compare.html' | relative_url }}">새 창에서 열기</a>)</figcaption>
</figure>
<script>
addEventListener('message', e => {
  const h = e.data && e.data.addressCompareHeight;
  if (h) document.querySelectorAll('.address-compare iframe').forEach(f => { if (f.contentWindow === e.source) f.style.height = h + 'px'; });
});
</script>

### 3. 국가마다 다른 출발점

국가를 먼저 고르게 한 다음에는 국가마다 사용자가 주소를 찾을 때 가장 먼저 떠올리는 정보가 무엇인지, 그리고 그 정보를 어떤 데이터로 채울 수 있는지를 정리했습니다. 모든 국가에 하나의 검색창을 쓰던 기존 방식으로는 중국 본토처럼 검색이 열리지 않는 지역이나, 주소를 쓰는 순서가 다른 지역에 대응할 수 없었기 때문입니다.

| 국가 | 주소를 찾는 출발점 | 이렇게 정한 이유 |
| --- | --- | --- |
| 한국 | 도로명 검색 | 사용자에게 가장 익숙한 검색 방식 |
| 중국 본토 | 성 → 시 → 구 순서로 선택 | Google 주소 검색이 열리지 않아 검색 대신 행정구역 목록이 필요 |
| 홍콩 | 건물명 검색 후 층·호 입력 | 주소가 건물 단위로 쓰여 건물을 찾으면 지역·도로가 함께 정해짐 |
| 대만 | 시·현, 구 선택 후 우편번호 자동 입력 | 현지 주소 API로 행정구역과 우편번호를 맞출 수 있음 |
| 일본 | 7자리 우편번호 검색 | 일본우정국 데이터로 도도부현·시구정촌·정(町)을 채울 수 있음 |

출발점은 국가마다 다르지만, 검색이나 선택으로 찾은 정보는 자동으로 채우고 사용자는 빠진 부분만 직접 입력하는 흐름은 모든 국가에서 같게 유지했습니다. 예를 들어 중국 본토는 성·시·구를 고른 뒤 첫 번째 상세주소에는 도로명과 번지를, 두 번째 상세주소에는 건물과 호실만 입력하도록 하여, 이미 선택한 지역명을 상세주소에 다시 입력할 이유를 없앴습니다.

<figure class="wide-figure address-compare">
  <iframe src="{{ '/assets/work/address-regions.html' | relative_url }}" title="국가별 배송지 입력 화면 프로토타입" loading="lazy" style="width:100%;height:860px;border:0;display:block"></iframe>
  <figcaption>위의 버튼으로 국가를 바꾸면 같은 배송지 화면에서 어떤 칸이 달라지는지 비교할 수 있습니다. 흐리게 표시된 칸은 모든 국가에 공통이고, ‘○○ 배송지에만 있는 항목’ 아래가 해당 국가에만 있는 칸입니다. ‘저장 후’를 누르면 결제 화면에 남는 현지어·영문 주소가 보입니다. (<a href="{{ '/assets/work/address-regions.html' | relative_url }}">새 창에서 열기</a>)</figcaption>
</figure>

### 4. 영문 주소를 화면으로 꺼내기

입력 방식을 나누는 것만으로는 두 번째 목표를 달성할 수 없었습니다. 사용자는 여전히 자신이 입력한 현지어 주소가 송장에서 어떤 영문 주소로 바뀌는지 알 수 없었기 때문입니다. 그래서 그동안 시스템 안에만 있던 영문 주소를 입력 중과 저장 후, 두 번에 걸쳐 화면으로 꺼내기로 했습니다.

입력 중에는 지명을 선택하는 즉시 입력란 아래에 영문 표기를 보여줍니다. 중국 주소를 예로 들면 ‘深圳市’를 선택하면 바로 아래에 ‘Shenzhen’이 표시되기 때문에, 사용자가 지명을 직접 영문으로 옮길 필요가 없고 다른 지역을 선택했다면 바로 다시 고를 수 있습니다.

<figure class="design-detail">
  <a href="{{ '/assets/work/address-pinyin.png' | relative_url }}" aria-label="선택한 广东省 아래에 Guangdong, 深圳市 아래에 Shenzhen이 표시된 화면 원본 크게 보기"><img src="{{ '/assets/work/address-pinyin.png' | relative_url }}" alt="선택한 广东省 아래에 Guangdong, 深圳市 아래에 Shenzhen이 표시된 화면" loading="lazy"></a>
  <figcaption>입력란 바로 아래에서 확인하는 영문 지명</figcaption>
</figure>

저장 후에는 현지어 주소와 송장용 영문 주소를 함께 표시하여, 사용자가 두 주소를 나란히 대조하고 빠진 내용이 있으면 ‘변경’에서 바로 수정할 수 있도록 했습니다. 현지어 주소 맨 뒤의 ‘A座1201室’가 영문 주소 맨 앞의 ‘Room 1201, Block A’에 해당하는 것처럼, 사용자는 가장 구체적인 배송 정보까지 영문 주소에 들어갔는지 직접 확인할 수 있습니다.

<figure class="design-detail">
  <a href="{{ '/assets/work/address-saved.png' | relative_url }}" aria-label="저장된 현지어 주소와 송장용 영문 주소가 함께 표시된 배송 정보 원본 크게 보기"><img src="{{ '/assets/work/address-saved.png' | relative_url }}" alt="저장된 현지어 주소와 송장용 영문 주소가 함께 표시된 배송 정보" loading="lazy"></a>
  <figcaption>주문 전에 대조하고 수정할 수 있는 최종 배송지</figcaption>
</figure>

### 5. 운영에서 다시 발견한 문제와 2차 개편

1차 개편 이후에는 고객감동팀의 이슈 제보 채널을 통해 주문서 밖에서 생기는 문제를 확인할 수 있었습니다. 주소를 변경한 주문의 영문 표기가 이상하게 보인다는 제보는 1차 개편 전인 2026년 8월부터 있었고, 1차 개편 직후인 10월에는 운영자가 어드민에서 주소를 수정하는 경로에서 같은 문제가 다시 발생했습니다. 주문서에는 현지어 주소와 영문 주소를 함께 보여주는 장치를 추가했지만, 어드민에는 아직 이러한 장치가 없었기 때문입니다.

<figure class="report-quotes">
  <div class="rq">
    <p class="rq-meta"><span class="rq-av">고</span><b>고객감동팀 제보</b><span>2026년 8월 · 1차 개편 전 · 배송 관련</span></p>
    <p class="rq-title">주소변경 시, 주소 영문표기 란에 상세주소 표기</p>
    <blockquote>기존 중국으로 배송지 입력하셨다가 고객님께서 한국 주소로 변경 진행, 다시 중국 주소지로 변경 요청 주신 상황입니다. 요청주신 주소지로 주소 변경 진행하였으나, 도로명주소 부분의 괄호 안 내용이 상세주소 내용으로 보여지고 있어 정상적으로 변경된 것이 맞을 지 확인해주신다면 감사하겠습니다!</blockquote>
  </div>
  <div class="rq">
    <p class="rq-meta"><span class="rq-av">고</span><b>고객감동팀 제보</b><span>2026년 10월 · 1차 개편 직후 · 배송 관련</span></p>
    <p class="rq-title">주소변경 시 영문주소 변경 내용 반영</p>
    <blockquote>고객님께서 주소입력 시 순서가 잘못 기재되어 있어 수정하였으나 주문 후 다시 확인해보니, 이전 잘못 기재된 순서로 변경되어 있어 문의주셨습니다. (…) 어드민에서 주소변경 진행하였으나, 영문주소란에서는 기존 입력내용의 영문변환 내용인 ‘(…)’ 순서 그대로 보여지고 있는 것으로 확인됩니다.</blockquote>
    <p class="rq-ex"><span>잘못된 표기</span><code>(번지) 地名 4丁目、(호)</code><span>올바른 표기</span><code>地名 4-(번지)-(호)</code></p>
    <div class="rq-reply"><p class="rq-meta"><span class="rq-av rq-av2">I</span><b>IX팀 답변</b></p>
    <blockquote>일본 주문은 어드민에서 주소를 변경하면, 기존 영문주소가 지워지지 않고 새 영문주소 앞에 그대로 남아 저장되는 버그가 있었습니다.</blockquote></div>
  </div>
  <figcaption>사내 이슈 제보 채널에서 발췌했습니다. 주문번호, 고객 정보, 실제 주소는 지우고 주소 구조만 남겼습니다.</figcaption>
</figure>

어드민의 영문 변환 버그는 정기 배포로 수정되었지만, 같은 주소를 주문서와 어드민이 서로 다르게 계산하고 있다는 점이 더 큰 문제였습니다. 또한 1차에서는 국가마다 따로 만든 검색 화면과 오류 안내가 제각각이었고, 35자를 넘는 주소도 저장된 뒤에야 물류기획팀이 줄일 수 있었습니다. 2026년 11월에 시작한 2차 개편에서는 이 세 가지를 함께 정리하기로 했습니다.

- **35자 제한을 입력 단계로:** 상세주소처럼 송장 한 줄로 전달되는 칸은 35자를 넘는 순간 ‘영문 기준 35자까지 입력할 수 있어요’ 안내를 표시하고 저장 버튼을 비활성화하여, 사용자가 입력하는 단계에서 주소 길이를 직접 조절할 수 있도록 했습니다.
- **검색 화면 통일:** 일본과 홍콩은 같은 ‘주소 찾기’ 창에서 우편번호나 도로명·건물명으로 검색하도록 맞추고, 대만은 배송 국가 바로 아래와 받는 사람·전화번호 아래에 EZ WAY 실명인증 안내를 배치했습니다.
- **주문서와 어드민의 계산 통일:** 송장 주소를 두 줄로 나누는 계산을 하나로 맞추고, 어드민의 주문 주소 수정 화면도 함께 점검했습니다.

검색 실패나 결과가 없는 경우처럼 시안만으로는 확인하기 어려운 상황은 일본·홍콩 주소 입력을 HTML 프로토타입으로 만들어 확인했고, 개발 과정에서는 개발자와 화면을 하나씩 맞춰 보며 다음과 같은 정책을 정했습니다.

- ‘주소 직접 입력하기’는 검색 결과가 있을 때는 노출하지 않고, 검색 결과가 없을 때만 노출
- 지역 목록을 불러오지 못한 경우 다시 시도를 요구하는 대신 빈 목록에서 직접 입력할 수 있도록 처리
- 안내와 오류 문구는 항상 해당 입력란 바로 아래에 표시하고, 입력할 수 없는 문자가 포함되면 문자를 나열하지 않고 안내 문구만 표시

2차 개편은 12월 첫째 주 정기 배포에 포함될 예정입니다.

## 결과

개편 이후 주소를 입력하는 과정은 결제 화면 안의 한 칸에서, 국가를 먼저 고르고 그 국가에 맞는 방식으로 주소를 찾은 뒤 송장에 쓰일 영문 주소를 확인하고 저장하는 흐름으로 바뀌었습니다.

<figure class="wide-figure flow-compare">
  <ol>
    <li class="fc-step">
      <p class="fc-name"><span>1</span>배송지 입력</p>
      <div class="fc-card fc-asis"><span class="fc-tag">AS-IS</span><strong>입력 방법과 필수 정보 안내가 부족했습니다.</strong><p>결제 화면 안에 입력란이 모두 펼쳐져, 어디서부터 채워야 하는지 보이지 않았습니다.</p>
        <a href="{{ '/assets/work/address-flow/asis-1.png' | relative_url }}"><img src="{{ '/assets/work/address-flow/asis-1.png' | relative_url }}" alt="개편 전 배송지 입력 단계 화면" loading="lazy"></a></div>
      <div class="fc-card fc-tobe"><span class="fc-tag">TO-BE</span><strong>명확한 입력 진입점</strong><p>배송 정보에서 ‘배송지 입력’ 버튼 하나로 시작합니다.</p>
        <a href="{{ '/assets/work/address-flow/tobe-1.png' | relative_url }}"><img src="{{ '/assets/work/address-flow/tobe-1.png' | relative_url }}" alt="개편 후 배송지 입력 단계 화면" loading="lazy"></a></div>
    </li>
    <li class="fc-step">
      <p class="fc-name"><span>2</span>국가 선택</p>
      <div class="fc-card fc-asis"><span class="fc-tag">AS-IS</span><strong>일부 국가는 주소를 검색·입력하기 어려웠습니다.</strong><p>국가는 세 번째 칸에서야 고르고, 바꿔도 아래 주소 칸은 그대로였습니다.</p>
        <a href="{{ '/assets/work/address-flow/asis-2.png' | relative_url }}"><img src="{{ '/assets/work/address-flow/asis-2.png' | relative_url }}" alt="개편 전 국가 선택 단계 화면" loading="lazy"></a></div>
      <div class="fc-card fc-tobe"><span class="fc-tag">TO-BE</span><strong>국가에 맞는 입력 구조</strong><p>국가를 먼저 고르면 그 국가의 입력 항목과 안내가 나타납니다.</p>
        <a href="{{ '/assets/work/address-flow/tobe-2.png' | relative_url }}"><img src="{{ '/assets/work/address-flow/tobe-2.png' | relative_url }}" alt="개편 후 국가 선택 단계 화면" loading="lazy"></a></div>
    </li>
    <li class="fc-step">
      <p class="fc-name"><span>3</span>주소 입력</p>
      <div class="fc-card fc-asis"><span class="fc-tag">AS-IS</span><strong>검색 결과 매칭과 칸별 오류 안내가 부족했습니다.</strong><p>검색 결과가 어느 칸까지 채워졌는지 보이지 않고, 상세주소에 어디부터 쓸지 안내가 없었습니다.</p>
        <a href="{{ '/assets/work/address-flow/asis-3.png' | relative_url }}"><img src="{{ '/assets/work/address-flow/asis-3.png' | relative_url }}" alt="개편 전 주소 입력 단계 화면" loading="lazy"></a></div>
      <div class="fc-card fc-tobe"><span class="fc-tag">TO-BE</span><strong>입력 상태와 오류 안내</strong><p>자동으로 채워지는 칸과 직접 적는 칸을 나누고, 고칠 항목을 표시합니다.</p>
        <a href="{{ '/assets/work/address-flow/tobe-3.png' | relative_url }}"><img src="{{ '/assets/work/address-flow/tobe-3.png' | relative_url }}" alt="개편 후 주소 입력 단계 화면" loading="lazy"></a></div>
    </li>
    <li class="fc-step">
      <p class="fc-name"><span>4</span>저장·확인</p>
      <div class="fc-card fc-asis"><span class="fc-tag">AS-IS</span><strong>입력한 주소와 송장용 영문 주소가 맞는지 확인할 수 없었습니다.</strong><p>‘수정하기’를 누르면 저장만 되고, 송장에 쓰일 영문 주소는 보이지 않았습니다.</p>
        <a href="{{ '/assets/work/address-flow/asis-4.png' | relative_url }}"><img src="{{ '/assets/work/address-flow/asis-4.png' | relative_url }}" alt="개편 전 저장·확인 단계 화면" loading="lazy"></a></div>
      <div class="fc-card fc-tobe"><span class="fc-tag">TO-BE</span><strong>저장 결과 확인과 수정</strong><p>현지어 주소와 영문 표기를 함께 보여주고 ‘변경’으로 바로 고칩니다.</p>
        <a href="{{ '/assets/work/address-flow/tobe-4.png' | relative_url }}"><img src="{{ '/assets/work/address-flow/tobe-4.png' | relative_url }}" alt="개편 후 저장·확인 단계 화면" loading="lazy"></a></div>
    </li>
  </ol>
  <figcaption>배송지 입력의 네 단계마다 개편 전(AS-IS)과 개편 후(TO-BE) 화면을 맞대어 놓았습니다. 화면을 누르면 크게 볼 수 있습니다.</figcaption>
</figure>

사용자는 자신이 입력한 주소가 송장에서 어떻게 보일지 주문 전에 직접 확인하고 고칠 수 있게 되었고, 물류기획팀은 출고 직전에 원문과 대조하며 주소를 줄이던 작업을 크게 덜 수 있었습니다. 2차 개편에서는 35자 제한을 입력 단계로 옮기고 주문서와 어드민의 계산을 하나로 맞추어, 1차에서 주문서 밖에 남아 있던 문제까지 정리하고자 했습니다.

## 정량적 결과

개편 전에는 이벤트 하나에서 주소 오류로 확인이 필요한 주문이 적게는 10건, 많게는 400건 이상 발생했고, 물류기획팀이 이를 한 건씩 줄이고 수정하는 동안 출고가 늦어지기도 했습니다.

<figure style="margin: 1.5rem 0" aria-label="물류기획팀이 확인한 이벤트당 최대 주소 오류 건수. 이전 약 400건, 최근 약 30건.">
  <figcaption><strong>이벤트당 최대 주소 오류 건수</strong></figcaption>
  <div style="display:grid;grid-template-columns:2.5em 1fr 5em;align-items:center;gap:.65em;margin-top:1em">
    <span>이전</span><span aria-hidden="true" style="background:#edf0f2"><span style="display:block;width:100%;height:1.15em;background:#657487"></span></span><strong>약 400건</strong>
    <span>최근</span><span aria-hidden="true" style="background:#edf0f2"><span style="display:block;width:7.5%;height:1.15em;background:#176b64"></span></span><strong>약 30건</strong>
  </div>
</figure>

1차 개편 이후에는 이벤트당 최대 약 400건이던 주소 오류 주문이 약 30건 수준으로 줄었고, 주소 오류가 한 건도 발생하지 않은 이벤트도 있었습니다. 다만 이벤트별 전체 주문 수를 함께 집계하지 않았기 때문에 오류율이 아닌 건수 기준의 비교입니다. 2차 개편은 12월 첫째 주 배포 이후 같은 기준으로 다시 확인할 예정입니다.
