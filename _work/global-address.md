---
layout: project
title: 주문서에 쓴 호실이 송장에서 사라지는 이유
company: 메이크스타
period: 2주 스프린트
role: 정책 기획·디자인
order: 3
cover: /assets/work/address-ko-zh.svg
zoom_cover: true
show_card_description: true
cover_alt: 배송지 등록 화면의 국문과 중문 예시. 같은 위치에서 배송 국가를 고른 뒤 현지 주소를 입력합니다.
description: 고객이 호실까지 적어도 출고 단계에서 주소를 다시 묻는 일이 있었습니다. 그 원인을 주문서에서 찾아 국가별 입력 방식과 영문 주소 확인 절차를 개편했습니다.
---

물류팀이 받은 해외 주문 중에는 배송지에 호실이 빠진 건이 있었습니다. 그런데 원래 주문서를 열어 보면 고객은 호실까지 적어 둔 경우가 있었습니다. 담당자는 두 주소를 대조해 빠진 정보를 찾아야 했고, 원문만으로 판단하기 어려우면 고객에게 주소를 다시 물었습니다. 잘못된 주소로 발송해 반송되면 배송비가 두 배로 드는 경우도 있었습니다.

## 고객은 자기 주소를 아는데, 왜 출고할 때 다시 물어야 했을까

첫 번째 단서는 상세주소 칸에 있었습니다. 고객이 검색 결과에서 지역을 골라도, 어느 부분까지 주문서에 반영됐는지, 다음 칸에는 어디부터 써야 하는지가 분명하지 않았습니다. 상세주소에 같은 지역명을 한 번 더 적으면 주소가 길어졌습니다. 송장으로 넘어가는 주소는 한 줄에 35자로 제한돼 있었습니다. 이를 넘은 주소는 뒤가 잘리거나 단어 중간에서 끊겼고, 그 끝에 있던 건물이나 호실도 함께 누락될 수 있었습니다. 고객이 정확한 호실을 써도 출고용 주소에는 남지 않을 수 있었던 이유입니다.

규모도 작지 않았습니다. 주소를 35자 안으로 줄일 수 없는 주문은 모든 이벤트에서 나왔고, 이벤트마다 적게는 10건 미만, 많게는 400건이 넘었습니다. 이런 주문은 물류기획팀이 한 건씩 35자 이내로 줄인 뒤, 어드민에서 원문 주소와 대조해 맞는지 확인했습니다. 그동안 현장 출고도 함께 늦어졌습니다. 단어 중간에서 끊긴 주소로도 송장은 발급되지만, 배송사가 주소가 불확실하다고 판단해 정확한 주소를 다시 확인해 달라고 요청했습니다.

<figure class="report-quotes">
  <div class="rq">
    <p class="rq-meta"><span class="rq-av rq-av3">물</span><b>물류기획팀 답변</b><span>2026년 9월 · 주소 입력 고도화 논의</span></p>
    <blockquote>말씀하신 주소 축약 불가 사례는 모든 이벤트에서 지속적으로 발생하고 있습니다. 이벤트별로 적게는 10건 미만, 많게는 400건 이상 발생합니다.</blockquote>
    <blockquote>이 작업에 상당한 시간이 소요되며 현장 출고까지 함께 지연되고 있어, 개선 긴급도는 높은 편입니다.</blockquote>
    <p class="rq-ex"><span>송장 1줄</span><code>Flat ○○ ○/F Tsim Sha Tsui Distr</code><span>송장 2줄</span><code>ict ○○○○</code></p>
  </div>
  <figcaption>주소 입력 고도화 과제를 논의한 사내 채널에서 발췌했습니다. 35자 단위로 나뉜 송장 주소는 단어 중간에서 끊깁니다(주소는 구조만 남겼습니다).</figcaption>
</figure>

검색이 되기 전부터 막히는 지역도 있었습니다. 기존 주문서가 사용하던 Google 주소 검색은 중국 본토에서 열리지 않았습니다. 현지 지명을 직접 영어로 옮겨 적다가 철자가 틀리는 경우도 있었습니다. 고객은 자신이 사는 곳을 알고 있었지만, 주문서를 완성하려면 해외 배송에 쓰이는 영문 표기까지 알아야 했습니다.

현지어 주소와 영문 주소가 어긋나는 문제는 고객감동팀의 이슈 제보 채널에도 꾸준히 올라왔습니다. 1차 개편 한 달 전인 2026년 8월에는 주소를 여러 번 바꾼 주문의 영문 표기가 이상하게 보인다는 제보가 있었고, 1차 개편을 배포한 직후인 10월에는 주문서가 아니라 **운영자가 어드민에서 주소를 고치는 경로**에서 같은 문제가 나왔습니다. 주문서에는 현지어 주소와 영문 주소를 나란히 보여주는 장치를 넣었지만, 어드민에는 아직 그런 장치가 없었기 때문입니다.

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

두 건 모두 **현지어 주소와 송장용 영문 주소가 따로 움직였고**, 누군가 두 주소를 나란히 놓고 대조하기 전까지는 드러나지 않았습니다. 어드민의 영문 변환 버그는 정기 배포로 고쳐졌고, 어드민과 주문서가 주소를 다르게 계산하던 부분(송장 주소를 두 줄로 나누는 방식 등)을 맞추는 일은 2차 개편 범위에 넣었습니다. 이 사례로 원칙이 분명해졌습니다. 칸마다 무엇을 적는지가 분명하지 않으면 입력 순서가 흐트러지고, 영문 주소가 화면에 보이지 않으면 그 흐트러짐은 고객이든 운영자든 알아채지 못합니다. 주소가 바뀌는 모든 경로에서 영문 주소를 함께 보여줘야 했습니다.

## 기존 주문서는 결제 화면 안에서 모든 칸을 한 번에 펼쳤습니다

기존에는 결제 화면의 배송 정보 안에 배송지 입력란이 그대로 펼쳐져 있었습니다. 배송지 이름을 먼저 적고, 세 번째 칸에서야 배송 국가를 고른 뒤, 받는 사람·이메일·전화번호와 주소 칸이 아래로 길게 이어졌습니다. 국가가 정해지기 전에 입력이 시작되니 국가에 맞는 입력 방식을 보여줄 자리가 없었고, 결제 금액과 약관 동의까지 한 화면에 섞여 있어 주소를 확인하는 단계가 따로 보이지 않았습니다.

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

개편 후 결제 화면에는 ‘배송지 입력’ 버튼 하나만 남겼습니다. 누르면 배송 국가부터 고르는 입력 화면으로 넘어가고, 저장하면 결제 화면에는 받는 사람과 연락처, 주소를 요약한 카드가 ‘변경’ 버튼과 함께 남습니다. 주소를 적는 일과 결제하는 일을 나누고, 그 사이에 확인하는 자리를 만든 것입니다.

## 오류를 발견하는 시점을 주문 전으로 앞당기기

물류팀이 출고 직전에 확인할 수 있는 것은 전달받은 주소입니다. 잘린 주소만으로는 원래 몇 호였는지 알 수 없습니다. 반면 주문 중인 고객은 호실을 바로 확인할 수 있지만, 자신이 입력한 현지어 주소만 보고는 송장에 어떤 영문 주소가 쓰일지 판단하기 어렵습니다. **주소를 가장 잘 아는 사람에게는 최종 표기가 보이지 않고, 최종 표기를 보는 사람에게는 빠진 정보를 복원할 단서가 부족했습니다.**

근본적으로는 주소를 세 개의 필드로 나눠 물류 시스템까지 그대로 전달해야 했습니다. 다만 이 작업은 WMS 업데이트와 외부 개발이 함께 필요해, 물류 시스템 고도화 일정과 묶어 따로 검토하기로 했습니다. 그래서 1차 개편은 **고객이 주소를 쓰는 주문서 입력 단계**에 집중했습니다. 물류 시스템이 바뀌기 전이라도, 주소가 길어지고 순서가 흐트러지는 지점은 입력 화면에 있었기 때문입니다.

그래서 개편의 목표를 두 가지로 정리했습니다. 입력할 때는 **현지에서 쓰는 정보로 주소를 찾고, 이미 채워진 부분은 다시 적지 않게 하는 것**. 저장한 뒤에는 **송장용 영문 주소를 원문과 대조해 주문 전에 고칠 수 있게 하는 것**입니다. 이 두 목표를 기준으로 배송 국가 선택부터 저장 후 확인까지의 흐름을 다시 설계했습니다.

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

## 배송 국가를 먼저 받아, 고객이 익숙한 정보로 주소를 찾게 했습니다

개편한 주문서에서는 배송 국가를 고르면 그 지역에서 쓸 수 있는 검색 방식과 입력 항목이 나타납니다. 한국에서는 도로명을 검색합니다. 중국 본토에서는 검색창에 전체 주소를 쓰는 대신 **성 → 시 → 구**를 차례로 고릅니다. 그 아래 첫 번째 상세주소에는 도로명과 번지를, 두 번째 상세주소에는 건물과 호실을 적습니다. 이미 선택한 지역명을 상세주소에 반복할 이유가 줄고, 고객이 직접 입력해야 할 시작점도 분명해집니다.

다른 지역에도 같은 선택 목록을 적용할 수는 없었습니다. 홍콩에서는 **건물명**으로 검색한 뒤 층과 호를 적도록 했습니다. 대만에서는 **시·현과 구**를 선택하면 우편번호가 채워집니다. 일본에서는 **우편번호**로 주소를 찾도록 일본우정국 데이터를 활용했습니다. 대만과 홍콩에는 현지 주소 API를 사용했습니다. 국가마다 검색의 출발점은 달라도, 찾은 정보는 다시 쓰지 않고 빠진 부분만 보완하는 흐름은 같습니다.

<figure class="wide-figure address-compare">
  <iframe src="{{ '/assets/work/address-regions.html' | relative_url }}" title="국가별 배송지 입력 화면 프로토타입" loading="lazy" style="width:100%;height:860px;border:0;display:block"></iframe>
  <figcaption>위의 버튼으로 국가를 바꾸면 같은 배송지 화면에서 어떤 칸이 달라지는지 볼 수 있습니다. 주황색 영역이 국가마다 달라지는 부분이고, ‘저장 후’를 누르면 결제 화면에 남는 현지어·영문 주소가 보입니다. Figma 시안을 옮긴 화면입니다. (<a href="{{ '/assets/work/address-regions.html' | relative_url }}">새 창에서 열기</a>)</figcaption>
</figure>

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

이 숫자에서 확인한 것은 오류를 고치는 시점이 바뀌었다는 점입니다. 출고 직전에 물류팀이 고객에게 다시 묻던 일을, 주문 중인 고객이 원문과 영문 주소를 대조하며 직접 바로잡는 일로 옮겼습니다. 배송 국가별 입력 화면은 [배송지 수정 프로토타입]({{ '/assets/work/address-demo.html' | relative_url }})에서 직접 입력해 볼 수 있습니다.
