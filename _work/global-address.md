---
layout: project
title: 글로벌 배송의 주소 입력 개선
company: 메이크스타
period: 2026.09–12, 1차와 2차 개편
role: 정책 기획, UX 설계, UI 디자인 (기여도 80%)
order: 2
card_year: "2026"
cover: /assets/ai-covers/global-address.png
show_card_description: true
cover_alt: 검은 바탕에 놓인 세 장의 카드. KR, CN, JP, HK, TW 중 CN이 선택된 국가 목록, 广东省과 深圳市 아래 영문 지명, 35/35 글자 수 막대
description: 모든 나라가 같은 칸에 적던 해외 배송지 입력을 국가와 지역마다 다른 입력 폼으로 바꿔, 일본 신규 사용자의 주소 재입력률을 11.1%에서 0.5%로, UPS 송장 주소 오류를 26.9%에서 0.26%로 낮췄습니다.
tags: ["정책 기획", "리서치", "커머스"]
tldr:
  - "사내 제보 채널에 ‘주소’와 ‘배송지’가 끊이지 않았고, 끝은 늘 물류기획팀이 송장을 손으로 다시 발행하는 일이었습니다. 원인은 고객의 실수가 아니라 모든 나라를 하나의 폼으로 받는 화면에 있었습니다."
  - "결제 화면에 길게 펼쳐지던 입력 폼을 버튼으로 여는 팝업으로 옮기고, 중국 본토, 대만, 홍콩, 일본마다 주소를 찾는 출발점을 다르게 설계했습니다. 일본은 우편번호 하나로 입력이 끝납니다."
  - "일본 신규 사용자 주소 재입력률 11.1% → 0.5%, 중국 본토 6.8% → 3.8%, UPS 송장 주소 길이 오류 26.9% → 0.26%."
---

<figure class="wide-figure ds-stats ds-stats--plain ds-col" aria-label="개편 후 핵심 지표">
  <div><strong>0.5%</strong><span>일본 신규 사용자 주소 재입력률</span><small>개편 전 11.1%</small></div>
  <div><strong>3.8%</strong><span>중국 본토 신규 사용자 주소 재입력률</span><small>개편 전 6.8%</small></div>
  <div><strong>0.26%</strong><span>UPS 송장 주소 길이 오류</span><small>개편 전 26.9%</small></div>
</figure>

## 프로젝트 개요

메이크스타 공식몰에서 해외 고객이 배송지를 입력하는 화면을 다시 설계한 프로젝트입니다. 서울에서 도쿄, 상하이, 타이베이, 홍콩까지, 주소를 쓰는 방식이 서로 다른 고객들이 같은 입력 폼 하나로 주소를 적고 있었습니다.

- **기간:** 2026년 9월부터 12월까지. 1차 개편은 10월 15일, 2차 개편은 12월 3일에 배포했습니다.
- **역할:** 정책 기획, UX 설계, UI 디자인. 기여도는 80%입니다.
- **협업:** 디자이너 2명, 프론트엔드와 백엔드 개발자, 물류기획팀, 고객감동팀

## 문제: 제보 채널의 핫 키워드

### 출발점은 반복되는 두 단어였습니다

사내 제보건의 채널에 ‘주소’와 ‘배송지’라는 말이 계속 올라왔습니다. 누가 맡긴 일은 아니었지만, 같은 키워드로 올라온 제보를 찾아 하나씩 읽고 직접 분류했습니다. 같은 원인끼리 묶으니 21건이 남았고, 끝은 늘 같았습니다. 물류기획팀이 송장을 손으로 다시 발행하는 일이었습니다.

### 오류는 출고 직전에야 드러났습니다

주소가 잘못 들어와도 주문 단계에서는 아무 일도 일어나지 않았습니다. 문제는 출고 직전에 터졌습니다. 이름과 주소가 영문이 아닌 해외 주문 1,636건이 그대로 들어와 WMS에서 송장을 발행하지 못하고 멈춘 적도 있습니다.

### 문제의 크기

주소 검증 로그를 열어 보니 검증을 거친 38,285명 중 2.6%인 1,008명이 끝내 통과하지 못했습니다. 그중 92%가 중국 본토 사용자였습니다.

비용은 송장에서도 나왔습니다. 해외 배송사는 주소를 영문으로, 한 줄에 35자까지만 받습니다. 7~9월 UPS로 보낸 주문 10,336건 중 2,777건(26.9%)이 이 35자를 넘겨 송장 발행에 실패했습니다. UPS 송장 네 건 중 한 건, 하루 평균 44건이었습니다.

### 원인은 고객이 아니라 화면에 있었습니다

실패한 주소를 들여다보니 공통점이 있었습니다. 상세주소 칸에 이미 고른 지역명을 다시 적어 35자를 넘긴 영문 주소, 그리고 중국 본토 실패의 73%를 차지한 구, 군 이름 불일치였습니다. 고객이 주소를 잘못 안 것이 아니라, 화면이 같은 내용을 두 번 적게 만들고 있었습니다. 문제의 원인이 결국 우리가 만든 화면이었던 셈입니다.

## 원인: 매출 상위 세 곳의 주소 입력 환경

매출이 가장 많은 중국 본토, 일본, 대만의 주소 입력 환경부터 조사했습니다. 오류가 가장 잦은 중국 본토 주소를 Google 주소 API로 검색하고 있었는데, 조사해 보니 중국 본토와 홍콩, 대만은 주소 체계가 전혀 달랐습니다. 일본은 우편번호를 먼저 넣으면 나머지 주소가 채워지는 방식이 일반적이었습니다. 찾은 문제는 네 가지였습니다.

1. **주소 입력 공간이 너무 길었습니다.** 결제 화면 한 곳에서 할 일이 많아 스크롤이 길었고, 주소 체계가 다른 나라도 모두 같은 폼을 썼습니다. 고객이 지금 ‘주소’를 입력하고 있다는 걸 분명히 알 수 있는 별도의 단계가 필요했습니다.
2. **중국 본토에서는 Google API가 열리지 않았습니다.** VPN을 켜도 주소 데이터가 최신이 아니었습니다. 중국에서도 VPN이나 가속기 없이 쓸 수 있는 방법이 필요했습니다.
3. **주소를 두 번 입력하게 되는 구조였습니다.** 검색 결과가 없으면 ‘주소 추가하기’를 눌러 직접 입력한 뒤, 구역 선택에서 같은 구역을 다시 골라야 했습니다. 주소가 두 번 적히는 문제는 여기서 생기고 있었습니다.
4. **우편번호의 자리가 나라마다 달랐습니다.** 중국은 우편번호를 맨 마지막에, 일본은 맨 처음에 쓰고, 홍콩은 아예 쓰지 않습니다. 나라와 지역이 공식으로 제공하는 주소 DB나 API가 필요했습니다.

## 해결 1: 버튼으로 여는 배송지 입력

결제 페이지에 길게 펼쳐지던 배송지 입력 폼을 ‘배송지 입력’ 버튼으로 여는 팝업 하나로 정리했습니다. 개편 전에는 주문서 안에서 칸을 하나씩 채웠고, 입력한 주소도 주문서에 그대로 펼쳐졌습니다. 이제는 버튼을 눌러 주소를 입력하는 단계로 들어가고, 칸마다 ‘예:’로 시작하는 실제 형식의 예시와 입력 가이드가 붙습니다.

<figure class="wide-figure flow-slider">
  <div class="fs-tabs" role="tablist"><button type="button" role="tab" aria-selected="true" data-step="0"><span>1</span>배송지 입력</button><button type="button" role="tab" aria-selected="false" data-step="1"><span>2</span>국가 선택</button><button type="button" role="tab" aria-selected="false" data-step="2"><span>3</span>주소 입력</button><button type="button" role="tab" aria-selected="false" data-step="3"><span>4</span>저장과 확인</button></div>
  <div class="fs-panel" data-step="0">
    <div class="fs-text fs-asis"><span class="fs-tag">AS-IS</span><strong>입력 방법과 필수 정보 안내가 부족했습니다</strong><p>배송지 등록 화면의 모든 칸이 한 번에 펼쳐져, 무엇부터 채워야 하는지 보이지 않았습니다.</p></div>
    <div class="fs-stage">
      <img src="{{ '/assets/work/address-flow/tobe-1.png' | relative_url }}" alt="개편 후 배송지 입력 단계 화면" loading="lazy" width="402" height="874">
      <img class="fs-top" src="{{ '/assets/work/address-flow/asis-1.png' | relative_url }}" alt="개편 전 배송지 입력 단계 화면" loading="lazy" width="402" height="874">
      <span class="fs-label fs-l">AS-IS</span><span class="fs-label fs-r">TO-BE</span>
      <span class="fs-handle" aria-hidden="true"></span>
      <input type="range" min="0" max="100" value="50" aria-label="배송지 입력 단계 개편 전후 비교 위치">
    </div>
    <div class="fs-text fs-tobe"><span class="fs-tag">TO-BE</span><strong>명확한 입력 진입점</strong><p>결제 화면의 배송 정보에서 ‘배송지 입력’ 버튼 하나로 시작합니다.</p></div>
  </div>
  <div class="fs-panel" data-step="1" hidden>
    <div class="fs-text fs-asis"><span class="fs-tag">AS-IS</span><strong>국가를 바꿔도 주소 칸은 그대로였습니다</strong><p>어느 국가를 골라도 같은 도로명 검색창과 주, 도시, 우편번호 칸이 나왔습니다.</p></div>
    <div class="fs-stage">
      <img src="{{ '/assets/work/address-flow/tobe-2.png' | relative_url }}" alt="개편 후 국가 선택 단계 화면" loading="lazy" width="402" height="874">
      <img class="fs-top" src="{{ '/assets/work/address-flow/asis-2.png' | relative_url }}" alt="개편 전 국가 선택 단계 화면" loading="lazy" width="402" height="874">
      <span class="fs-label fs-l">AS-IS</span><span class="fs-label fs-r">TO-BE</span>
      <span class="fs-handle" aria-hidden="true"></span>
      <input type="range" min="0" max="100" value="50" aria-label="국가 선택 단계 개편 전후 비교 위치">
    </div>
    <div class="fs-text fs-tobe"><span class="fs-tag">TO-BE</span><strong>국가부터 고르는 입력 구조</strong><p>국가를 먼저 고르면 그 국가에 맞는 입력 항목과 안내가 나타납니다.</p></div>
  </div>
  <div class="fs-panel" data-step="2" hidden>
    <div class="fs-text fs-asis"><span class="fs-tag">AS-IS</span><strong>검색 결과가 어디까지 채워졌는지 보이지 않았습니다</strong><p>상세주소에 어디부터 쓸지 안내가 없어, 지역명을 다시 적는 일이 생겼습니다.</p></div>
    <div class="fs-stage">
      <img src="{{ '/assets/work/address-flow/tobe-3.png' | relative_url }}" alt="개편 후 주소 입력 단계 화면" loading="lazy" width="402" height="874">
      <img class="fs-top" src="{{ '/assets/work/address-flow/asis-3.png' | relative_url }}" alt="개편 전 주소 입력 단계 화면" loading="lazy" width="402" height="874">
      <span class="fs-label fs-l">AS-IS</span><span class="fs-label fs-r">TO-BE</span>
      <span class="fs-handle" aria-hidden="true"></span>
      <input type="range" min="0" max="100" value="50" aria-label="주소 입력 단계 개편 전후 비교 위치">
    </div>
    <div class="fs-text fs-tobe"><span class="fs-tag">TO-BE</span><strong>자동 입력과 직접 입력을 나눔</strong><p>선택한 지역은 다시 적지 않고, 상세주소에는 도로와 번지, 건물과 호실만 적습니다.</p></div>
  </div>
  <div class="fs-panel" data-step="3" hidden>
    <div class="fs-text fs-asis"><span class="fs-tag">AS-IS</span><strong>송장용 영문 주소를 확인할 수 없었습니다</strong><p>‘저장’을 누르면 끝나고, 송장에 쓰일 영문 주소는 보이지 않았습니다.</p></div>
    <div class="fs-stage">
      <img src="{{ '/assets/work/address-flow/tobe-4.png' | relative_url }}" alt="개편 후 저장과 확인 단계 화면" loading="lazy" width="402" height="874">
      <img class="fs-top" src="{{ '/assets/work/address-flow/asis-4.png' | relative_url }}" alt="개편 전 저장과 확인 단계 화면" loading="lazy" width="402" height="874">
      <span class="fs-label fs-l">AS-IS</span><span class="fs-label fs-r">TO-BE</span>
      <span class="fs-handle" aria-hidden="true"></span>
      <input type="range" min="0" max="100" value="50" aria-label="저장과 확인 단계 개편 전후 비교 위치">
    </div>
    <div class="fs-text fs-tobe"><span class="fs-tag">TO-BE</span><strong>저장 결과 확인과 수정</strong><p>현지어 주소와 영문 표기를 함께 보여주고 ‘변경’으로 바로 고칩니다.</p></div>
  </div>
  <figcaption>배송지 입력의 네 단계마다 개편 전(AS-IS)과 개편 후(TO-BE) 화면을 겹쳐 놓았습니다. 가운데 손잡이를 좌우로 끌어 비교해 보세요.</figcaption>
</figure>
<script>
document.querySelectorAll('.flow-slider').forEach(f => {
  const tabs = f.querySelectorAll('.fs-tabs button'), panels = f.querySelectorAll('.fs-panel');
  tabs.forEach(t => t.addEventListener('click', () => {
    tabs.forEach(x => x.setAttribute('aria-selected', x === t));
    panels.forEach(p => p.hidden = p.dataset.step !== t.dataset.step);
  }));
  f.querySelectorAll('.fs-stage').forEach(st => {
    const r = st.querySelector('input');
    const set = () => st.style.setProperty('--pos', r.value + '%');
    r.addEventListener('input', set); set();
  });
});
</script>

## 해결 2: 나라와 지역마다 다른 입력 폼

버튼을 눌러 들어온 뒤에는 고른 국가와 지역에 따라 입력 폼이 바뀝니다. 출발점은 한국 주소에만 익숙한 제가 짐작으로 정할 수 없어서, 각 지역 출신 동료에게 한 명씩 묻고 그 지역에서 많이 쓰는 쇼핑몰 주문서를 같이 열어 보며 입력 순서를 정했습니다.

- **중국 본토:** 성, 시, 구 순서로 고르면 바로 아래에 영문 지명이 보이고, 상세주소에는 도로와 번지, 호실만 적습니다.
- **대만:** 시나 현, 구를 고르면 우편번호가 자동으로 채워지고, 상세주소는 영문으로 바꿔 함께 보여 줍니다.
- **홍콩:** 건물명을 검색하면 지역과 도로가 함께 정해지고, 고객은 층과 호실만 적습니다.

중국 본토는 공식 주소 데이터가 없고 양도 방대해서 오픈소스 데이터 중 가장 믿을 만한 것을 골랐고, 대만, 홍콩, 일본은 정부가 공개한 주소 데이터를 메이크스타 DB로 내려받아 API로 제공했습니다. Google API 없이도 중국에서 주소를 찾을 수 있게 된 이유입니다.

<figure class="wide-figure ds-col address-compare">
  <iframe src="{{ '/assets/work/address-regions.html' | relative_url }}" title="국가별 배송지 입력 화면 프로토타입" loading="lazy" style="width:100%;height:860px;border:0;display:block"></iframe>
  <figcaption>위의 버튼으로 국가를 바꾸면 같은 배송지 화면에서 어떤 칸이 달라지는지 비교할 수 있습니다. 흐리게 표시된 칸은 모든 국가에 공통이고, ‘○○ 배송지에만 있는 항목’ 아래가 해당 국가에만 있는 칸입니다. ‘저장 후’를 누르면 결제 화면에 남는 현지어와 영문 주소가 보입니다. (<a href="{{ '/assets/work/address-regions.html' | relative_url }}">새 창에서 열기</a>)</figcaption>
</figure>
<script>
addEventListener('message', e => {
  const h = e.data && e.data.addressCompareHeight;
  if (h) document.querySelectorAll('.address-compare iframe').forEach(f => { if (f.contentWindow === e.source) f.style.height = h + 'px'; });
});
</script>

결제 전에는 고객이 입력한 현지어 주소와 해외 배송에 실제로 쓰일 영문 주소를 나란히 보여 줍니다. 송장에 찍힐 주소를 고객이 직접 대조하고, 틀리면 그 자리에서 고칠 수 있습니다.

<div class="design-pair">
<figure class="design-detail">
  <a href="{{ '/assets/work/address-pinyin.png' | relative_url }}" aria-label="선택한 广东省 아래에 Guangdong, 深圳市 아래에 Shenzhen이 표시된 화면 원본 크게 보기"><img src="{{ '/assets/work/address-pinyin.png' | relative_url }}" alt="선택한 广东省 아래에 Guangdong, 深圳市 아래에 Shenzhen이 표시된 화면" loading="lazy"></a>
  <figcaption>입력란 바로 아래에서 확인하는 영문 지명</figcaption>
</figure>
<figure class="design-detail">
  <a href="{{ '/assets/work/address-saved.png' | relative_url }}" aria-label="저장된 현지어 주소와 송장용 영문 주소가 함께 표시된 배송 정보 원본 크게 보기"><img src="{{ '/assets/work/address-saved.png' | relative_url }}" alt="저장된 현지어 주소와 송장용 영문 주소가 함께 표시된 배송 정보" loading="lazy"></a>
  <figcaption>주문 전에 대조하고 수정할 수 있는 최종 배송지</figcaption>
</figure>
</div>

## 해결 3: 일본은 우편번호 하나로

일본 주소는 우편번호 하나로 나머지가 채워지도록 했습니다. 빈 배송 정보에서 입력 버튼을 누르고, 일본을 고르면 폼이 일본 주소 양식으로 바뀝니다. 우편번호 7자리를 넣고 검색 결과에서 주소를 고르면 도도부현부터 정(町)까지 채워지고, 입력이 끝난 주문서에서는 받는 사람, 연락처, 주소를 한 번에 확인합니다.

<figure class="wide-figure">
<ol style="list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:20px 16px">
  <li style="margin:0"><img src="{{ '/assets/work/address-jp-flow-1.png' | relative_url }}" alt="일본 배송지 입력 1단계 화면: 입력 전 주문서" loading="lazy" width="804" height="1748" style="width:100%;height:auto;display:block;border-radius:12px;box-shadow:0 0 0 1px var(--rule)"><p style="margin:.6rem 0 0;font-size:14px;line-height:1.45"><b>1. 입력 전 주문서</b><br><span style="color:var(--muted)">빈 배송 정보에 입력 버튼 하나</span></p></li>
  <li style="margin:0"><img src="{{ '/assets/work/address-jp-flow-2.png' | relative_url }}" alt="일본 배송지 입력 2단계 화면: 배송 국가/지역 선택" loading="lazy" width="804" height="1748" style="width:100%;height:auto;display:block;border-radius:12px;box-shadow:0 0 0 1px var(--rule)"><p style="margin:.6rem 0 0;font-size:14px;line-height:1.45"><b>2. 배송 국가/지역 선택</b><br><span style="color:var(--muted)">일본을 고르면 일본 주소 양식으로 전환</span></p></li>
  <li style="margin:0"><img src="{{ '/assets/work/address-jp-flow-3.png' | relative_url }}" alt="일본 배송지 입력 3단계 화면: 우편번호 7자리 입력" loading="lazy" width="804" height="1748" style="width:100%;height:auto;display:block;border-radius:12px;box-shadow:0 0 0 1px var(--rule)"><p style="margin:.6rem 0 0;font-size:14px;line-height:1.45"><b>3. 우편번호 7자리 입력</b><br><span style="color:var(--muted)">나머지 주소는 자동 입력</span></p></li>
  <li style="margin:0"><img src="{{ '/assets/work/address-jp-flow-4.png' | relative_url }}" alt="일본 배송지 입력 4단계 화면: 검색 결과에서 주소 선택" loading="lazy" width="804" height="1748" style="width:100%;height:auto;display:block;border-radius:12px;box-shadow:0 0 0 1px var(--rule)"><p style="margin:.6rem 0 0;font-size:14px;line-height:1.45"><b>4. 검색 결과에서 주소 선택</b><br><span style="color:var(--muted)">일본어 주소와 우편번호를 함께 표시</span></p></li>
  <li style="margin:0"><img src="{{ '/assets/work/address-jp-flow-5.png' | relative_url }}" alt="일본 배송지 입력 5단계 화면: 주소 자동 입력" loading="lazy" width="804" height="1748" style="width:100%;height:auto;display:block;border-radius:12px;box-shadow:0 0 0 1px var(--rule)"><p style="margin:.6rem 0 0;font-size:14px;line-height:1.45"><b>5. 주소 자동 입력</b><br><span style="color:var(--muted)">도도부현부터 정까지 채움, 로마자 병기</span></p></li>
  <li style="margin:0"><img src="{{ '/assets/work/address-jp-flow-6.png' | relative_url }}" alt="일본 배송지 입력 6단계 화면: 입력 후 주문서" loading="lazy" width="804" height="1748" style="width:100%;height:auto;display:block;border-radius:12px;box-shadow:0 0 0 1px var(--rule)"><p style="margin:.6rem 0 0;font-size:14px;line-height:1.45"><b>6. 입력 후 주문서</b><br><span style="color:var(--muted)">받는 사람, 연락처, 주소를 한 번에 확인</span></p></li>
</ol>
  <figcaption>일본 배송지를 입력하는 여섯 단계입니다.</figcaption>
</figure>

우편번호 입력 하나로 주소 입력이 끝나도록 화면 안에 네 가지 디테일을 넣었습니다.

1. **눌러서 검색하는 우편번호 칸.** 칸 안에 ‘우편번호로 주소 찾기’를 넣어 직접 입력 대신 검색으로 시작하게 했습니다.
2. **채워질 자리를 미리 보여 주는 잠긴 칸.** 도도부현, 시구정촌, 정은 흐린 예시와 함께 잠가 두어, 지역명을 또 적는 일을 막았습니다.
3. **칸마다 바로 아래에 로마자.** 송장에 찍힐 영문 표기를 저장하기 전, 입력하는 동안 확인할 수 있습니다.
4. **직접 적는 칸은 하나.** 번지, 건물명, 호실만 한 칸에 적고, 예시도 일본에서 주소를 쓰는 순서 그대로 넣었습니다.

<div class="design-pair">
<figure class="design-detail">
  <a href="{{ '/assets/work/address-jp-detail-before.png' | relative_url }}" aria-label="입력 전"><img src="{{ '/assets/work/address-jp-detail-before.png' | relative_url }}" alt="입력 전: 우편번호 검색으로 시작하고, 채워질 칸은 흐린 예시와 함께 잠겨 있습니다." loading="lazy" width="1206" height="1066"></a>
  <figcaption><b>입력 전</b> 우편번호 검색으로 시작하고, 채워질 칸은 흐린 예시와 함께 잠겨 있습니다.</figcaption>
</figure>
<figure class="design-detail">
  <a href="{{ '/assets/work/address-jp-detail-after.png' | relative_url }}" aria-label="우편번호 검색 후"><img src="{{ '/assets/work/address-jp-detail-after.png' | relative_url }}" alt="우편번호 검색 후: 도도부현부터 정까지 채워지고, 칸마다 아래에 로마자가 보입니다." loading="lazy" width="1206" height="1308"></a>
  <figcaption><b>우편번호 검색 후</b> 도도부현부터 정까지 채워지고, 칸마다 아래에 로마자가 보입니다.</figcaption>
</figure>
</div>

## 결과

1차 개편 뒤 주소를 다시 입력한 일본 신규 사용자는 11.1%에서 0.5%로 줄었습니다. 95% 감소입니다. 처음 배송지를 입력한 사용자 중 같은 날 주소를 고쳐 다시 검증받은 사용자의 비율로, 7~9월과 10월 15일~12월 11일을 비교했습니다. 같은 기간 중국 본토는 6.8%에서 3.8%로 낮아졌고, 두 지역 모두 차이는 통계적으로 유의했습니다(p&lt;0.001).

<figure class="wide-figure" style="max-width:var(--col);margin-inline:auto"><div class="diagram-scroll">{% include diagrams/address-reentry.svg %}</div><figcaption>주문서에서 주소를 저장한 신규 사용자 중 주소를 다시 입력한 사용자의 비율입니다. 주소 검증 로그, 신규 사용자 기준.</figcaption></figure>

UPS 송장 주소 길이 오류는 26.9%에서 1차 배포 뒤 1.2%, 35자 제한을 입력 단계로 옮긴 2차 배포 뒤 0.26%가 되었습니다. 하루 약 44건이던 오류가 0.4건으로 줄었습니다.

<figure class="wide-figure" style="max-width:var(--col);margin-inline:auto"><div class="diagram-scroll">{% include diagrams/address-ups.svg %}</div><figcaption>UPS 송장 요청 기록을 주문 기준으로 세어, 배포 시점으로 나눠 비교했습니다.</figcaption></figure>

## 다음 과제

- **중국 본토 재입력률:** 절반 가까이 줄었지만 3.8%로 아직 일본보다 높습니다.
- **통관 정보:** 중국 수취인 신분증처럼 배송사가 통관에 요구하는 정보도 주소처럼 입력 단계에서 받을 수 있어야 합니다.
