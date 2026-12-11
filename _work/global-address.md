---
layout: project
title: 글로벌 배송의 주소 입력 개선
company: 메이크스타
period: 2026.09–12, 1차와 2차 개편
role: 정책 기획, 디자인
order: 3
card_year: "2026"
cover: /assets/ai-covers/global-address.png
show_card_description: true
cover_alt: 검은 바탕에 놓인 세 장의 카드. KR, CN, JP, HK, TW 중 CN이 선택된 국가 목록, 广东省과 深圳市 아래 영문 지명, 35/35 글자 수 막대
description: 해외 주문서를 국가부터 고르고 송장용 영문 주소를 직접 확인하는 구조로 바꿔, UPS 송장 주소 길이 오류율을 26.9%에서 0.26%로 낮췄습니다.
tags: ["정책 기획", "리서치", "커머스"]
tldr:
  - "모든 나라 고객이 같은 입력 칸에 주소를 적었고, 길어진 주소가 해외 송장에서 잘려 물류팀이 출고 전에 손으로 고치고 있었습니다."
  - "제보 21건을 직접 분류해 문제를 찾고, 입력 순서와 나라별 입력 방식, 저장 규칙을 정책부터 화면까지 설계했습니다."
  - "UPS 송장 주소 길이 오류율 26.9% → 0.26%, 일본 신규 사용자 주소 재입력률 11.1% → 0.5%."
---

<figure class="wide-figure ds-stats ds-stats--plain ds-col" aria-label="개편 후 핵심 지표">
  <div><strong>0.26%</strong><span>UPS 송장 주소 길이 오류율</span><small>개편 전 26.9%. 하루 약 44건이 0.4건으로</small></div>
  <div><strong>0.5%</strong><span>일본 신규 사용자 주소 재입력률</span><small>개편 전 11.1%</small></div>
  <div><strong>약 30건</strong><span>이벤트당 최대 주소 오류</span><small>개편 전 약 400건</small></div>
</figure>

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

## 시작

사내 제보건의 채널에 ‘주소’, ‘배송지’라는 말이 자주 보였습니다. 티켓을 키워드로 모아 직접 분류해 보니 21건이었고, 대부분 같은 곳에서 터지고 있었습니다. 일본 고객도 중국 고객도 미국 고객도 같은 입력 칸에 주소를 적고 있었습니다.

고객은 검색으로 고른 성, 시, 구를 상세주소에 또 적었습니다. 그렇게 길어진 주소는 한 줄에 35자까지만 받는 해외 송장에서 잘렸고, 물류팀은 출고 전날 주소를 손으로 줄였습니다. 많을 땐 이벤트 하나에 400건이 넘었습니다. 중국 본토에서는 Google 주소 검색이 아예 열리지 않았습니다.

<details markdown="1">
<summary>제보 21건 보기</summary>

<figure class="wide-figure ds-table">
  <div class="scroll"><table><colgroup><col style="width:13%"><col style="width:17%"><col style="width:12%"><col style="width:38%"><col style="width:20%"></colgroup><thead><tr><th>날짜</th><th>제보 팀</th><th>국가, 대상</th><th>현상</th><th>처리 결과</th></tr></thead><tbody><tr><td>12/03</td><td>중국사업팀</td><td>중국</td><td>수취인 신분증 정보 누락으로 통관 이상 682건</td><td>확인 중</td></tr><tr><td>12/02</td><td>고객감동팀</td><td>바레인 등</td><td>배송지 추가 시 저장 버튼이 비활성화되지만 무엇을 고쳐야 하는지 안내 없음</td><td>정기 배포로 해결</td></tr><tr><td>12/02</td><td>B2B사업팀</td><td>공통</td><td>입금대기 주문의 배송지 변경 가능 여부 문의</td><td>문의</td></tr><tr><td>11/13~11/23</td><td>물류기획팀</td><td>중국</td><td>외국인 영주권 번호를 다른 신분증 유형으로 보내 송장 발행 거절</td><td>코드값 변경 필요</td></tr><tr><td>11/19~11/24</td><td>고객감동팀, 물류기획팀</td><td>대만 등</td><td>수취인 영문명(여권명) 기준과 EZ WAY 실명인증 안내 필요</td><td>EZ WAY 안내 구현</td></tr><tr><td>11/19</td><td>B2B사업팀</td><td>공통</td><td>국가, 우편번호가 그대로인데도 배송비 재계산</td><td>정기 배포로 해결</td></tr><tr><td>11/13</td><td>물류기획팀</td><td>해외</td><td>사서함(PO Box) 주소를 배송사가 접수 거절해 박스 보류</td><td>고객감동팀이 고객에게 재요청</td></tr><tr><td>10/15</td><td>물류기획팀</td><td>해외</td><td>영문이 아닌 수취인명, 주소로 송장 오류</td><td>영문만 입력받도록 차단</td></tr><tr><td>10/13</td><td>고객감동팀</td><td>해외(어드민)</td><td>어드민 주소 변경에서 주/도, 도시 선택 불가</td><td>정기 배포로 해결</td></tr><tr><td>10/12</td><td>고객감동팀</td><td>일본</td><td>주소 통폐합 지역의 로마자 데이터가 낡아 등록 실패, 이벤트 응모 마감까지 구매 못 함</td><td>데이터 정제, 주 1회 점검</td></tr><tr><td>10/12</td><td>물류팀</td><td>해외(UPS)</td><td>예전에 저장된 긴 주소가 UPS 글자 수 제한에 걸려 송장 발급 실패</td><td>송장 단계 자동 분할 배포(10/15), 일부 수기 처리</td></tr><tr><td>10/12</td><td>물류기획팀</td><td>중국</td><td>예전 대만 주소값이 남아 주, 도가 잘못 전송</td><td>재발 차단 배포</td></tr><tr><td>10/01~10/06</td><td>고객감동팀</td><td>싱가포르</td><td>주소를 입력해도 결제 단계로 넘어가지 않고 배송지 저장도 실패</td><td>해결</td></tr><tr><td>9월~12/03</td><td>고객감동팀</td><td>공통</td><td>주소 변경 시 국가 변경 안내 문구가 실제 동작과 다름</td><td>정책 논의 중</td></tr><tr><td>8/28</td><td>IX팀</td><td>중국</td><td>주소, 우편번호 조합이 배송사의 배송 불가 구간</td><td>배송사 확인 필요</td></tr><tr><td>8/13</td><td>고객감동팀</td><td>한국</td><td>우편번호 칸에 직접 입력해 값이 바뀜</td><td>검색창 사용 안내</td></tr><tr><td>8/11</td><td>고객감동팀</td><td>해외→한국</td><td>출고 지시 전인데도 고객이 직접 배송지를 바꿀 수 없음</td><td>확인</td></tr><tr><td>7/22~7/23</td><td>고객감동팀</td><td>미국</td><td>‘저장 실패’ 반복, ‘선택’으로 표시된 상세주소가 실제로는 필수</td><td>입력 방법 안내</td></tr><tr><td>7/8~7/16</td><td>FX팀, 물류기획팀</td><td>프랑스</td><td>화면의 주소와 송장용 영문 주소가 다름(자동 변환이 다른 후보를 고름)</td><td>변환 로직 보강</td></tr><tr><td>6/26</td><td>고객감동팀</td><td>공통</td><td>개편 전에 저장한 배송지에 필수값이 비어 있음</td><td>재입력 안내</td></tr><tr><td>2/5~2/9</td><td>고객감동팀</td><td>한국, 어드민</td><td>우편번호 오기입, 우편번호 모듈 표시 문제, 어드민에서 고친 뒤 새로고침해야 반영</td><td>수정</td></tr></tbody></table></div>
  <figcaption>2026년 사내 제보건의 채널에서 모은 주소 관련 제보입니다. 같은 원인의 후속 댓글은 한 행으로 묶었고, 티켓 번호, 고객 정보, 주문번호는 지웠습니다.</figcaption>
</figure>

</details>

## 바꾼 것

제일 어려웠던 건 일본이나 홍콩 고객이 주소를 쓸 때 무엇부터 떠올리는지 아는 일이었습니다. 한국 주소에만 익숙한 제가 짐작으로 정할 수는 없어서, 각 지역 출신 동료들에게 한 명씩 묻고 그 지역 쇼핑몰 주문서를 같이 열어 봤습니다.

- 국가를 먼저 고릅니다. 결제 화면에는 ‘배송지 입력’ 버튼만 두고 입력은 팝업으로 옮겼습니다. 칸마다 ‘예:’로 시작하는 예시와 입력 가이드를 붙였습니다.
- 나라마다 출발점이 다릅니다. 한국은 도로명, 일본은 우편번호, 중국 본토는 성과 시와 구 선택, 대만은 시와 구 선택, 홍콩은 건물명 검색에서 시작합니다.
- 송장에 찍힐 영문 주소를 보여 줍니다. 자동 번역은 일본 지명에서 틀리기 쉽고 중국 본토에서는 쓸 수 없어서, 고객이 직접 보고 고치게 했습니다.
- 저장할 때 주소를 정리합니다. 전각과 반각, 따옴표, 공백을 맞추고 35자와 번지 숫자를 확인한 다음에야 어드민으로 넘깁니다. 2차 개편에서는 35자 제한을 입력하는 순간으로 앞당겼습니다.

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

## 결과

1차(10월 15일)와 2차(12월 3일) 배포를 거치며 UPS 송장 주소 길이 오류율은 26.9%에서 1.2%, 다시 0.26%로 내려갔습니다. 신규 사용자가 주소를 다시 입력하는 비율도 일본은 11.1%에서 0.5%로, 중국 본토는 6.8%에서 3.8%로 줄었습니다.

<figure class="wide-figure ds-col"><div class="diagram-scroll">{% include diagrams/address-ups.svg %}</div><figcaption>UPS 송장 주소 길이 오류율을 배포 시점으로 나눠 비교했습니다.</figcaption></figure>

요즘 물류팀에서 나오는 오류는 주소보다 통관 정보 쪽이 많습니다. 아직 일본보다 높은 중국 본토 재입력률과, 통관 정보를 입력 단계에서 받는 일이 다음 과제입니다.
