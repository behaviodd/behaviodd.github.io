---
layout: project
title: 글로벌 배송의 주소 입력 개선
company: 메이크스타
period: 2026.09–12, 1차와 2차 개편
role: 정책 기획, 디자인
order: 2
card_year: "2026"
cover: /assets/ai-covers/global-address.png
show_card_description: true
cover_alt: 검은 바탕에 놓인 세 장의 카드. KR, CN, JP, HK, TW 중 CN이 선택된 국가 목록, 广东省과 深圳市 아래 영문 지명, 35/35 글자 수 막대
description: 해외 주문서를 국가부터 고르고 송장용 영문 주소를 직접 확인하는 구조로 바꿔, UPS 송장 주소 길이 오류율을 26.9%에서 0.26%로 낮췄습니다.
tags: ["정책 기획", "리서치", "커머스"]
tldr:
  - "모든 나라 고객이 같은 입력 칸에 주소를 적었고, 길어진 주소가 해외 송장에서 잘려 물류팀이 출고 전에 손으로 고치고 있었습니다."
  - "송장 단계에서 자르는 대신 주소가 처음 만들어지는 주문서에서 막기로 하고, 나라마다 다른 출발점과 영문 주소 확인, 입력 단계의 35자 제한을 정책부터 화면까지 설계했습니다."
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

## 프로젝트 개요

메이크스타 공식몰에서 해외 배송지를 입력하는 주문서의 구조와 정책을 다시 설계한 프로젝트입니다. 주소 입력은 2025년부터 여러 번 손봐 온 과제였지만, 2026년 들어 Google 주소 API에 기댄 구조의 한계가 드러났습니다. 송장용 영문 주소를 요청해도 한자로 돌려받는 경우가 생겼고, 중국 본토에서는 Google 주소 검색 자체가 열리지 않았습니다. 그래서 주소 입력을 처음부터 다시 기획하기로 했습니다.

1차 개편(10월 15일 배포)에서는 입력 흐름과 국가별 입력 구조를 새로 만들었고, 2차 개편(12월 3일 배포)에서는 국가마다 달랐던 검색 화면과 입력 규칙을 하나로 정리했습니다. 두 번 모두 요구사항 수집, 사례 리서치, 정책 설정, 사용자 시나리오, 디자인을 맡았습니다. PM, 프론트엔드 개발자, 물류기획팀, 고객감동팀과 함께 일했고, 정책과 시나리오는 대부분 제가 먼저 정한 뒤 PM의 컨펌을 받는 방식으로 진행했습니다.

## 문제 정의

### 누가 요청한 일은 아니었습니다

사내 제보건의 채널에 ‘주소’, ‘배송지’라는 말이 자주 보였고, 2026년 6월부터는 끊이지 않았습니다. 키워드로 제보를 모아 하나씩 읽었습니다. 후속 스레드까지 약 30건을 모으고 같은 원인끼리 합치니 21건이 남았습니다.

<details markdown="1">
<summary>제보 21건 보기</summary>

<figure class="wide-figure ds-table">
  <div class="scroll"><table><colgroup><col style="width:13%"><col style="width:17%"><col style="width:12%"><col style="width:38%"><col style="width:20%"></colgroup><thead><tr><th>날짜</th><th>제보 팀</th><th>국가, 대상</th><th>현상</th><th>처리 결과</th></tr></thead><tbody><tr><td>12/03</td><td>중국사업팀</td><td>중국</td><td>수취인 신분증 정보 누락으로 통관 이상 682건</td><td>확인 중</td></tr><tr><td>12/02</td><td>고객감동팀</td><td>바레인 등</td><td>배송지 추가 시 저장 버튼이 비활성화되지만 무엇을 고쳐야 하는지 안내 없음</td><td>정기 배포로 해결</td></tr><tr><td>12/02</td><td>B2B사업팀</td><td>공통</td><td>입금대기 주문의 배송지 변경 가능 여부 문의</td><td>문의</td></tr><tr><td>11/13~11/23</td><td>물류기획팀</td><td>중국</td><td>외국인 영주권 번호를 다른 신분증 유형으로 보내 송장 발행 거절</td><td>코드값 변경 필요</td></tr><tr><td>11/19~11/24</td><td>고객감동팀, 물류기획팀</td><td>대만 등</td><td>수취인 영문명(여권명) 기준과 EZ WAY 실명인증 안내 필요</td><td>EZ WAY 안내 구현</td></tr><tr><td>11/19</td><td>B2B사업팀</td><td>공통</td><td>국가, 우편번호가 그대로인데도 배송비 재계산</td><td>정기 배포로 해결</td></tr><tr><td>11/13</td><td>물류기획팀</td><td>해외</td><td>사서함(PO Box) 주소를 배송사가 접수 거절해 박스 보류</td><td>고객감동팀이 고객에게 재요청</td></tr><tr><td>10/15</td><td>물류기획팀</td><td>해외</td><td>영문이 아닌 수취인명, 주소로 송장 오류</td><td>영문만 입력받도록 차단</td></tr><tr><td>10/13</td><td>고객감동팀</td><td>해외(어드민)</td><td>어드민 주소 변경에서 주/도, 도시 선택 불가</td><td>정기 배포로 해결</td></tr><tr><td>10/12</td><td>고객감동팀</td><td>일본</td><td>주소 통폐합 지역의 로마자 데이터가 낡아 등록 실패, 이벤트 응모 마감까지 구매 못 함</td><td>데이터 정제, 주 1회 점검</td></tr><tr><td>10/12</td><td>물류팀</td><td>해외(UPS)</td><td>예전에 저장된 긴 주소가 UPS 글자 수 제한에 걸려 송장 발급 실패</td><td>송장 단계 자동 분할 배포(10/15), 일부 수기 처리</td></tr><tr><td>10/12</td><td>물류기획팀</td><td>중국</td><td>예전 대만 주소값이 남아 주, 도가 잘못 전송</td><td>재발 차단 배포</td></tr><tr><td>10/01~10/06</td><td>고객감동팀</td><td>싱가포르</td><td>주소를 입력해도 결제 단계로 넘어가지 않고 배송지 저장도 실패</td><td>해결</td></tr><tr><td>9월~12/03</td><td>고객감동팀</td><td>공통</td><td>주소 변경 시 국가 변경 안내 문구가 실제 동작과 다름</td><td>정책 논의 중</td></tr><tr><td>8/28</td><td>IX팀</td><td>중국</td><td>주소, 우편번호 조합이 배송사의 배송 불가 구간</td><td>배송사 확인 필요</td></tr><tr><td>8/13</td><td>고객감동팀</td><td>한국</td><td>우편번호 칸에 직접 입력해 값이 바뀜</td><td>검색창 사용 안내</td></tr><tr><td>8/11</td><td>고객감동팀</td><td>해외→한국</td><td>출고 지시 전인데도 고객이 직접 배송지를 바꿀 수 없음</td><td>확인</td></tr><tr><td>7/22~7/23</td><td>고객감동팀</td><td>미국</td><td>‘저장 실패’ 반복, ‘선택’으로 표시된 상세주소가 실제로는 필수</td><td>입력 방법 안내</td></tr><tr><td>7/8~7/16</td><td>FX팀, 물류기획팀</td><td>프랑스</td><td>화면의 주소와 송장용 영문 주소가 다름(자동 변환이 다른 후보를 고름)</td><td>변환 로직 보강</td></tr><tr><td>6/26</td><td>고객감동팀</td><td>공통</td><td>개편 전에 저장한 배송지에 필수값이 비어 있음</td><td>재입력 안내</td></tr><tr><td>2/5~2/9</td><td>고객감동팀</td><td>한국, 어드민</td><td>우편번호 오기입, 우편번호 모듈 표시 문제, 어드민에서 고친 뒤 새로고침해야 반영</td><td>수정</td></tr></tbody></table></div>
  <figcaption>2026년 사내 제보건의 채널에서 모은 주소 관련 제보입니다. 같은 원인의 후속 댓글은 한 행으로 묶었고, 티켓 번호, 고객 정보, 주문번호는 지웠습니다.</figcaption>
</figure>

</details>

가장 자주 보인 건 같은 주소를 두 번 입력해 배송사가 받는 글자 수를 넘기는 문제였습니다. 그런데 묶어 놓고 보니 문제는 입력 칸 하나에 있지 않았습니다. 제보는 다섯 유형으로 나뉘었고, 그중 두 가지는 고객이 직접 겪고 세 가지는 고객이 모르는 사이 뒤에서 터졌습니다.

<figure class="wide-figure ds-table">
  <div class="scroll"><table><colgroup><col style="width:28%"><col style="width:50%"><col style="width:22%"></colgroup><thead><tr><th>유형</th><th>무엇이 문제인가</th><th>드러나는 곳</th></tr></thead><tbody><tr><td><b>1. 막혔는데 이유를 모름</b></td><td>저장이나 결제가 막혀도 어떤 칸이 문제인지 알려 주지 않음</td><td>고객 입력</td></tr><tr><td><b>2. 국가별 형식이 화면과 맞지 않음</b></td><td>주·도, 도시, 우편번호 체계와 로마자 표기가 국가마다 다른데 하나의 틀로 받음</td><td>고객 입력</td></tr><tr><td><b>3. 입력값과 송장값이 다름</b></td><td>화면용 주소와 송장용 영문 주소를 따로 저장하고, 그 사이에 변환 오류나 이전 값이 끼어듦</td><td>송장 발급</td></tr><tr><td><b>4. 배송사 규칙이 입력 단계에 없음</b></td><td>배송사마다 받는 주소, 이름, 신분증 조건이 다른데 입력할 때 확인하지 않음</td><td>송장 발급, 통관</td></tr><tr><td><b>5. 변경 정책과 문구가 어긋남</b></td><td>주소를 바꿀 수 있는 시점, 국가 변경, 배송비 차액 규칙이 화면 문구와 다름</td><td>주문 후</td></tr></tbody></table></div>
  <figcaption>제보 21건을 다섯 유형으로 묶었습니다. 1차 개편은 2·3번을, 2차 개편은 1·3·4·5번을 주로 다뤘습니다.</figcaption>
</figure>

같은 오류라도 누가 언제 발견하느냐에 따라 비용이 달랐습니다. 고객은 막혀도 어떤 칸을 고쳐야 하는지 몰랐고, 이벤트 응모 마감이 걸린 구매에서는 그대로 기회를 놓쳤습니다. 고객감동팀은 원인을 몰라 매번 채널에 묻고 고객에게 다시 연락해 주소를 대신 고쳤습니다. 비용이 가장 큰 곳은 물류팀이었습니다. 오류가 출고 전날 송장을 발급할 때 처음 드러나서, 박스를 보류하고 다음 날 배송사가 픽업하기 전까지 풀어야 했습니다.

주소 검증 로그도 같은 곳을 가리켰습니다. 검증을 거친 38,285명 중 1,008명(2.6%)은 끝내 통과하지 못했고, 그중 92%가 중국 본토 사용자였습니다. 중국 본토 실패의 73%는 구, 군 이름이 검증 데이터와 맞지 않아 생겼습니다. 출고 직전에는 이름과 주소가 영문이 아닌 해외 주문 1,636건이 WMS에서 송장을 발행하지 못해 멈추기도 했습니다.

### 송장에서 잘리는 주소

해외 배송사는 주소를 영문으로, 한 줄에 35자까지만 받습니다. WMS와 송장도 이 규칙에 맞춰 주소를 35자씩 나누기 때문에, 중복 표기로 길어진 주소는 단어 중간에서 끊긴 채로 전달됐습니다. 원인을 따라가 보니 글자 수 제한 하나가 아니었습니다. UPS는 35자짜리 주소 칸을 세 개 받는데, 우리 송장 연동은 그중 두 칸만 쓰고 있어서 70자를 넘는 주소는 뒷부분이 아예 전달되지 않았습니다.

<figure class="report-quotes">
  <div class="rq">
    <p class="rq-meta"><span class="rq-av rq-av3">물</span><b>물류센터 문의</b><span>2026년 9월 · WMS 개발 문의 채널</span></p>
    <p class="rq-title">송장 출력 시 사용자가 입력한 주소가 그대로 입력되지 않는 문제</p>
    <blockquote>배송사 별로 주소 필드의 제한 글자수가 다릅니다. UPS는 3개의 주소 필드를 제공하고, 각각 35자 글자수 제한이 있습니다. 현재 구현 상태에서는 UPS의 경우 최대 70자의 글자수 입력만 가능하고, 70자 이상의 사용자 주소는 뒷부분이 전송되지 않습니다.</blockquote>
    <blockquote>해결 방법: ① 세 번째 주소 필드를 추가하여 송장 출력에 이용 — WMS 구현 필요 ② 배송사 별 정책을 공통으로 반영한 UI/UX 구성 — 커머스 사이트 개선 필요</blockquote>
    <div class="rq-reply"><p class="rq-meta"><span class="rq-av rq-av2">W</span><b>WMS 개발사 답변</b></p>
    <blockquote>새로운 주소 컬럼이 추가되면 WMS 수정해야 할 사항이 많이 생길 것으로 보이고, 고도화를 진행할 때 자세히 이야기하면 좋을 것 같습니다.</blockquote></div>
  </div>
  <figcaption>송장 주소가 잘리는 원인을 물류센터가 WMS 개발사에 문의한 사내 채널에서 발췌했습니다. 이 문의의 두 해법 중 ②가 이번 주문서 개편이고, ①은 물류 시스템 고도화 과제로 남았습니다.</figcaption>
</figure>

물류기획팀에 확인해 보니 35자 안으로 줄일 수 없는 주문은 모든 이벤트에서 꾸준히 나왔고, 적게는 10건 미만, 많게는 400건이 넘었습니다. 해외 배송만 1천 건이 넘는 이벤트에서는 많을 때 40% 가까이가 주소를 다시 확인해야 하는 주문이었고, 대부분 중화권과 일본 사용자였습니다. 2026년 6월 말레이시아 이벤트 두 건에서는 송장 발급 오류가 각각 195건, 353건 한꺼번에 터지기도 했습니다.

<figure class="report-quotes">
  <div class="rq">
    <p class="rq-meta"><span class="rq-av rq-av3">물</span><b>물류기획팀 답변</b><span>2026년 9월 · 주소 입력 고도화 논의</span></p>
    <blockquote>말씀하신 주소 축약 불가 사례는 모든 이벤트에서 지속적으로 발생하고 있습니다. 이벤트별로 적게는 10건 미만, 많게는 400건 이상 발생합니다.</blockquote>
    <blockquote>이 작업에 상당한 시간이 소요되며 현장 출고까지 함께 지연되고 있어, 개선 긴급도는 높은 편입니다.</blockquote>
    <p class="rq-ex"><span>송장 1줄</span><code>Flat ○○ ○/F Tsim Sha Tsui Distr</code><span>송장 2줄</span><code>ict ○○○○</code></p>
  </div>
  <figcaption>주소 입력 고도화 과제를 논의한 사내 채널에서 발췌했습니다. 35자 단위로 나뉜 송장 주소는 단어 중간에서 끊깁니다(주소는 구조만 남겼습니다).</figcaption>
</figure>

> 해외 배송 고객은 자기 나라 방식대로 주소를 입력하지만, 주문서는 국가별 주소 형식과 배송사 조건을 모른 채 하나의 틀로 받는다. 그래서 고객은 막혀도 이유를 모르고, 통과한 주소도 송장 단계에서 다시 걸려 출고가 늦어진다.

## 판단이 필요했던 순간들

### 1. 송장이 아니라 주문서에서 고치기로 한 것

해법은 세 군데에 있었습니다. 물류센터가 WMS 개발사에 낸 문의에도 두 가지가 적혀 있었습니다. 세 번째 주소 칸을 추가해 WMS까지 주소를 나눠 보내는 방법(①)과, 배송사 규칙을 반영해 주문서를 바꾸는 방법(②)입니다. 여기에 송장을 보내는 단계에서 긴 주소를 자동으로 나누는 방법도 있었습니다.

근본적으로는 ①이 맞았습니다. 하지만 WMS 쪽 수정 범위가 커서 물류 시스템 고도화 때 함께 다루기로 했습니다. 송장 단계에서 나누는 방법은 실제로 써 볼 기회가 있었습니다. 1차 배포 사흘 전인 10월 12일, 개편 전에 저장된 긴 주소 278건이 UPS 글자 수 제한에 걸려 이벤트 두 건의 해외 출고가 멈췄습니다. 개발팀이 송장 단계에서 주소를 UPS 규격에 맞게 나누는 방어 로직을 배포해 대부분 해결했지만, 일본과 대만 주소 11건은 패턴이 불규칙해 결국 손으로 처리했습니다.

기계가 뒤에서 자르면 어디서 끊어야 하는지 모릅니다. 출고 직전의 물류기획팀도 원문과 한 건씩 대조해야만 어느 부분이 중복인지 알 수 있었습니다. 주소를 정확히 아는 사람은 사용자였고, 주소가 길어지고 순서가 흐트러지는 곳도 사용자가 처음 주소를 적는 주문서였습니다. 그래서 송장 단계의 분할은 이미 저장된 주소를 위한 안전장치로 두고, 새 주소는 처음부터 규격 안에서 만들어지도록 주문서를 바꾸기로 했습니다.

### 2. 검색창 하나 대신, 나라마다 다른 출발점

주소 입력은 해외로 물건을 보내는 모든 서비스가 겪는 문제라, 제보를 우리 제품만의 증상으로 좁히기 전에 같은 문제를 먼저 겪은 서비스들을 살펴봤습니다. 글로벌 커머스 플랫폼과 결제 서비스의 주소 컴포넌트, 해외 체크아웃 사용성 연구, 배송사 송장 규칙, 그리고 중국과 일본의 커머스 주문서였습니다. 대부분은 국가별 주소 형식을 데이터로 두고, 국가를 고르면 칸의 순서와 이름을 바꿨습니다. 그래서 국가를 맨 앞으로 옮기고, 결제 화면에는 ‘배송지 입력’ 버튼만 남겨 입력과 결제를 분리했습니다.

사례에서 가장 널리 쓰인 해법은 주소를 검색해 고르면 나머지를 채워 주는 방식이었습니다. 다만 그 검색이 어디서나 열린다는 전제가 우리에게는 맞지 않았습니다. 대신 국가마다 사용자가 주소를 쓸 때 무엇부터 떠올리는지를 출발점으로 삼기로 했는데, 한국 주소에만 익숙한 제가 짐작으로 정할 수는 없었습니다. 각 지역 출신 동료들에게 “주소를 입력할 때 무엇부터 입력하는지” 한 명씩 물었고, Amazon이나 Taobao처럼 그 지역에서 많이 쓰는 쇼핑몰의 주문서를 같이 열어 어떤 형태가 익숙한지 확인했습니다.

<figure class="wide-figure ds-table">
  <div class="scroll"><table><colgroup><col style="width:16%"><col style="width:32%"><col style="width:52%"></colgroup><thead><tr><th>국가</th><th>주소를 찾는 출발점</th><th>이렇게 정한 이유</th></tr></thead><tbody><tr><td>한국</td><td>도로명 검색</td><td>사용자에게 가장 익숙한 검색 방식</td></tr><tr><td>중국 본토</td><td>성, 시, 구 순서로 선택</td><td>Google 주소 검색이 열리지 않아 검색 대신 행정구역 목록이 필요</td></tr><tr><td>홍콩</td><td>건물명 검색 후 층과 호 입력</td><td>주소가 건물 단위로 쓰여, 건물을 찾으면 지역과 도로가 함께 정해짐</td></tr><tr><td>대만</td><td>시·현과 구를 고르면 우편번호 자동 입력</td><td>현지 주소 데이터로 행정구역과 우편번호를 맞출 수 있음</td></tr><tr><td>일본</td><td>7자리 우편번호 검색</td><td>일본우정국 데이터로 도도부현부터 정(町)까지 채울 수 있음</td></tr></tbody></table></div>
  <figcaption>주문이 가장 많은 다섯 곳을 대상으로 했고, 그중 Google 검색이 열리지 않는 중국 본토를 가장 먼저 바꿔야 할 곳으로 두었습니다.</figcaption>
</figure>

출발점을 정한 다음에는 그걸 채울 데이터가 필요했습니다. 일본, 대만, 홍콩은 정부가 공개하는 주소 데이터가 있었지만, 중국 본토는 공식 데이터가 없고 양도 방대해 오픈소스 데이터 중 가장 신뢰할 수 있는 것을 골랐습니다. 공공 데이터 API는 사용 허가를 받는 데 시간이 오래 걸려서, 데이터를 DB로 내려받아 메이크스타 API로 제공하는 방식을 택했습니다.

출발점은 달라도 흐름은 같게 유지했습니다. 찾은 정보는 자동으로 채우고, 사용자는 빠진 부분만 적습니다. 중국 본토라면 성, 시, 구를 고른 뒤 상세주소에는 도로와 번지, 건물과 호실만 적도록 안내해서 이미 고른 지역명을 다시 적을 이유를 없앴습니다. 칸마다 ‘예:’로 시작하는 실제 형식의 예시와, 그 칸에 무엇까지 적는지 알려 주는 입력 가이드도 붙였습니다.

일본은 우편번호 하나로 입력이 끝나도록 했습니다. 일본을 고르면 우편번호 칸이 ‘우편번호로 주소 찾기’ 검색으로 바뀌고, 7자리를 넣어 결과를 고르면 도도부현부터 정(町)까지 채워집니다. 채워질 칸은 흐린 예시와 함께 미리 잠가 두어 지역명을 또 적을 일을 막았고, 칸마다 바로 아래에 송장에 찍힐 로마자를 보여 줘 저장 전에 확인하게 했습니다. 직접 적는 칸은 번지와 건물명, 호실을 적는 한 칸뿐이고, 예시도 일본에서 주소를 쓰는 순서 그대로 넣었습니다.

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

배포 전에는 국가별 입력 화면을 프로토타입으로 만들어 같은 동료들에게 자기 집 주소를 입력해 달라고 부탁했습니다. 입력과 결제를 나누면서 화면이 한 단계 깊어졌지만 입력하는 칸의 수는 늘지 않았고, 무엇을 어디까지 입력했는지 잘 보인다는 반응이 많았습니다.

### 3. 번역해 주는 대신, 영문 주소를 보여주기로 한 것

입력 방식을 나눠도 사용자는 여전히 자기 주소가 송장에서 어떤 영문 주소로 바뀌는지 알 수 없었습니다. 영문 주소를 자동으로 번역하거나 줄여 주는 방법도 검토했지만 택하지 않았습니다. 생각보다 영문 주소에 익숙하지 않은 사용자가 많았고, 일본 주소는 같은 한자도 지명마다 읽는 법이 달라 기계가 옮긴 결과를 그대로 믿을 수 없었습니다. 무엇보다 자동 번역에는 Google API가 필요해, 가장 도움이 필요한 중국 본토 사용자에게는 쓸 수 없는 기능이었습니다.

사례 속 결제 서비스들도 현지어와 로마자 주소를 함께 다루지만, 로마자 값은 뒤에서 저장만 하고 고객에게는 잘 보여주지 않았습니다. 우리는 그 값이 송장에 그대로 쓰이고, 틀렸을 때 바로잡을 수 있는 사람이 고객뿐이라는 점에서 달랐습니다. 그래서 시스템 안에만 있던 영문 주소를 두 번 꺼냈습니다. 입력 중에는 지명을 고르는 즉시 입력란 아래에 영문 표기를 보여주고, 저장 후에는 현지어 주소와 송장용 영문 주소를 나란히 보여줍니다. 현지어 주소 맨 뒤의 ‘A座1201室’가 영문 주소 맨 앞의 ‘Room 1201, Block A’로 들어갔는지 사용자가 직접 대조할 수 있습니다.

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

### 4. 저장할 때 정리하고, 35자는 입력할 때 막은 것

1차에서는 저장하는 순간 주소를 정리했습니다. 같은 주소라도 전각과 반각 숫자, 모양이 다른 따옴표와 대시, 겹친 공백이 섞이면 글자 수가 달라지고 송장에 쓸 수 없는 문자가 끼어듭니다. 안내를 건너뛰거나 다른 곳에서 주소를 복사해 붙여 넣는 고객은 늘 있기 때문에, 저장할 때 전각을 반각으로 바꾸고, 따옴표와 대시를 맞추고, 쓸 수 없는 문자를 검사하고, 공백을 줄이는 순서를 정했습니다. 그다음 송장 한 줄이 35자를 넘는지, 원문의 번지와 호수 숫자가 영문 주소에 빠짐없이 있는지 확인해 하나라도 걸리면 고칠 칸 바로 아래에서 알려 줬습니다. 고객이 확인한 영문 주소는 저장할 때 다시 번역하지 않아서, 고객이 본 주소가 그대로 송장까지 갑니다.

1차 배포 뒤 UPS 주소 길이 오류율은 26.9%에서 1.2%로 떨어졌습니다. 하지만 제보 채널을 계속 지켜보니 이번에는 주문서 밖에서 문제가 나왔습니다. 운영자가 어드민에서 주소를 고치면 예전 영문 주소가 그대로 남는 문제였고, 고객 대신 어드민에서 주소를 고친 건도 10월 22건, 11월 56건이었습니다. 주문서에는 영문 주소를 보여주는 장치를 만들었지만, 어드민에는 아직 없었던 겁니다.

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

버그는 정기 배포로 고쳐졌지만, 더 큰 문제는 같은 주소를 주문서와 어드민이 서로 다르게 계산하고 있다는 점이었습니다. 그대로 두면 버그 하나를 고쳐도 같은 문제가 다시 생길 수 있었습니다. 1차에서 국가마다 따로 만든 검색 화면과 오류 안내도 제각각이었고, 35자를 넘는 주소는 여전히 저장 버튼을 누른 뒤에야 걸렸습니다. 2차 개편에서는 송장 주소를 두 줄로 나누는 계산을 주문서와 어드민에서 하나로 맞추고, 일본과 홍콩의 검색 창을 같은 ‘주소 찾기’ 창으로 통일하고, 35자 제한을 입력하는 순간으로 앞당겼습니다.

35자를 넘겨 입력할 수 없게 막는 데는 고민이 있었습니다. 입력을 막으면 주문을 포기하는 사람이 생길 수 있었기 때문입니다. 하지만 35자는 배송사가 정한 규칙이라 지키지 않으면 결국 출고가 막힙니다. 메이크스타 고객은 갖고 싶은 앨범과 이벤트가 분명한 사람들이라 이탈은 크지 않을 거라고 봤고, 줄여도 들어가지 않는 주소는 고객센터 문의로 안내했습니다. 실제로 9월 30일부터 11월 25일까지 주문 후 배송 국가를 바꾼 주문의 80%는 원래 국가에서 한국으로 바꾼 경우였는데, 배송대행지를 이용하는 고객이 늘어난 것으로 봤습니다.

검색 결과가 없는 경우처럼 시안만으로 확인하기 어려운 상황은 일본과 홍콩 입력을 HTML 프로토타입으로 만들어 개발자와 하나씩 맞춰 봤습니다. ‘주소 직접 입력하기’는 검색 결과가 없을 때만 보여주고, 지역 목록을 불러오지 못하면 다시 시도하라고 하는 대신 직접 입력할 수 있게 하고, 오류 문구는 항상 해당 입력란 바로 아래에 두는 정책을 이때 정했습니다.

### 5. 택하지 않은 해법

사례에서 본 해법을 모두 가져오지는 않았습니다.

- **주소 붙여넣기 자동 분할:** 입력 부담은 크게 줄지만, 중화권과 일본 주소는 단위 사이에 띄어쓰기가 없어 분할 결과를 믿기 어렵습니다. 잘못 나뉜 주소를 확인하는 부담이 다시 고객에게 돌아갑니다.
- **주소 한 칸 입력:** 국가별 형식 문제는 피해 가지만, 송장은 주소를 35자 줄 단위로 받기 때문에 결국 출고 직전에 누군가 다시 나눠야 합니다.
- **자동 번역과 자동 축약, WMS까지 세 필드로 전달:** 앞에서 설명한 이유로 각각 택하지 않거나 물류 시스템 고도화 일정으로 나눴습니다.

## 결과

국가를 먼저 고르고, 그 나라에 맞는 방식으로 주소를 찾고, 송장에 쓰일 영문 주소를 확인한 뒤 저장하는 흐름으로 바뀌었습니다. 효과는 송장, 입력, 물류 현장 세 곳에서 확인했습니다.

<figure class="wide-figure" style="max-width:var(--col);margin-inline:auto"><div class="diagram-scroll">{% include diagrams/address-ups.svg %}</div><figcaption>UPS 송장 주소 길이 오류율을 배포 시점으로 나눠 비교했습니다. 개편 전 과도기(10월 1~14일)는 이전과 거의 같았습니다.</figcaption></figure>

UPS로 보낸 송장 중 주소 길이 때문에 오류가 난 비율은 7~9월 26.9%였고, 개편 직전인 10월 1~14일에도 26.2%로 거의 그대로였습니다. 10월 15일 1차 배포 뒤 1.2%, 35자 제한을 입력 단계로 옮긴 12월 3일 2차 배포 뒤 0.26%가 되어, 하루 약 44건이던 오류가 0.4건으로 줄었습니다.

<figure class="wide-figure" style="max-width:var(--col);margin-inline:auto"><div class="diagram-scroll">{% include diagrams/address-reentry.svg %}</div><figcaption>주문서에서 주소를 저장한 신규 사용자 중 주소를 다시 입력한 사용자의 비율입니다.</figcaption></figure>

신규 사용자가 저장한 주소를 다시 입력한 비율은 일본이 11.1%(5,180명 중 576명)에서 0.5%(4,591명 중 25명)로, 중국 본토가 6.8%에서 3.8%로 낮아졌고, 두 국가 모두 차이는 통계적으로 유의했습니다(p&lt;0.001). 7~9월과 1차 배포 이후(10월 15일~12월 11일)를 나눠 비교했습니다.

<figure class="bar-chart" aria-label="물류기획팀이 확인한 이벤트당 최대 주소 오류 건수. 이전 약 400건, 최근 약 30건.">
  <figcaption><strong>이벤트당 최대 주소 오류 건수</strong></figcaption>
  <div class="bc-rows">
    <span>이전</span><span class="bc-track" aria-hidden="true"><span class="bc-bar bc-before" style="--v:100%"></span></span><strong>약 400건</strong>
    <span>최근</span><span class="bc-track" aria-hidden="true"><span class="bc-bar bc-after" style="--v:7.5%"></span></span><strong>약 30건</strong>
  </div>
</figure>

<figure class="report-quotes">
  <div class="rq">
    <p class="rq-meta"><span class="rq-av rq-av3">물</span><b>물류기획팀 답변</b><span>개편 후 · 개선율 확인 요청에 대한 답변</span></p>
    <blockquote>이전에는 많으면 한 이벤트에서 400건 정도 발생했었는데, 최근 한 이벤트에서 많으면 30건이거나, 아예 주소 오류는 발생하지 않는 이벤트가 생기고 있습니다.</blockquote>
    <blockquote>최근에는 주소 오류보다는 SF 신분증 오류나 FedEx 유럽 M-PID 오류 건이 생기는 추세입니다.</blockquote>
  </div>
  <figcaption>개편 이후 오류 건수를 묻는 질문에 물류기획팀이 답한 내용을 사내 채널에서 발췌했습니다.</figcaption>
</figure>

물류기획팀이 체감한 이벤트당 최대 주소 오류도 약 400건에서 약 30건으로 줄었고, 주소 오류가 한 건도 없는 이벤트도 생겼습니다. 남은 오류의 성격도 바뀌었습니다. 이제는 주소 형식이 아니라 SF의 수취인 신분증, FedEx 유럽 배송의 M-PID처럼 배송사마다 요구하는 통관 정보에서 오류가 나옵니다.

## 한계와 다음 단계

- **기간을 나눈 비교입니다.** A/B 테스트는 하지 않았고, 2차 배포 후 구간은 아직 짧아 같은 기준으로 계속 확인하고 있습니다.
- **중국 본토는 아직 일본만큼 내려오지 않았습니다.** 재입력률이 절반 가까이 줄었지만 3.8%로 일본보다 높아, 다음에 들여다볼 지점입니다.
- **통관 정보는 아직 입력 단계에 없습니다.** 중국 수취인 신분증, 유럽의 M-PID처럼 배송사가 요구하는 정보도 주소처럼 입력할 때 확인할 수 있어야 합니다.
- **주문 후 주소 변경 정책과 WMS 세 필드 전달**은 각각 정책 논의와 물류 시스템 고도화로 이어집니다.

## 회고

이 일을 하며 가장 크게 남은 건, 오류를 고치는 사람과 오류를 막을 수 있는 사람이 다르다는 점이었습니다. 출고 직전의 물류기획팀은 이미 길어진 주소를 줄일 수밖에 없었고, 송장 단계의 자동 분할도 11건은 끝내 손으로 처리해야 했습니다. 주소를 정확히 아는 사람에게 확인을 맡기고, 배송사 규칙을 그 사람이 보는 화면으로 옮기는 것이 결국 해법이었습니다.

1차 배포가 끝이 아니라는 것도 배웠습니다. 주문서를 고치자 어드민이라는 다른 입구에서 같은 문제가 나왔고, 제보 채널을 계속 지켜보지 않았다면 2차 개편의 범위를 정하지 못했을 겁니다.
