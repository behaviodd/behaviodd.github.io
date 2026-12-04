---
layout: project
title: 글로벌 배송의 주소 입력 개선
company: 메이크스타
period: 2주 스프린트
role: 정책 기획·디자인
order: 3
card_year: "2026"
cover: /assets/ai-covers/global-address.png
show_card_description: true
cover_alt: 검은 바탕에 놓인 세 장의 카드 — CN이 선택된 국가 목록, 广东省·深圳市 아래 영문 지명, 35/35 글자 수 막대
description: 해외 배송 주문서에서 반복되던 주소 중복 표기와 송장 주소 잘림 문제를 국가별 입력 방식과 영문 주소 확인 절차로 개선했습니다.
tags: ["정책 기획", "커머스"]
---

## 프로젝트 개요

글로벌 배송의 주소 입력 개선은 메이크스타 공식몰에서 해외 배송지를 입력하는 주문서의 구조와 정책을 다시 설계한 프로젝트입니다. 배송 국가에 따라 사용자가 익숙한 방식으로 주소를 찾고, 송장에 쓰일 영문 주소를 주문 전에 직접 확인할 수 있도록 개선하여 물류 담당자가 출고 직전에 주소를 하나씩 손보던 작업을 줄이고자 했습니다.

주소 입력은 2025년부터 여러 번 손봐 온 과제였습니다. 그런데 2026년 들어 Google 주소 API에 기댄 구조의 한계가 드러났습니다. 송장용 짧은 영문 주소를 요청해도 한자로 돌려받는 경우가 생겼고, 중국 본토에서는 Google 주소 검색 자체가 열리지 않았습니다. 그래서 2026년에 주소 입력을 처음부터 다시 기획하기로 했습니다.

1차 개편(2026년 9월)에서는 주문서의 입력 흐름과 국가별 입력 구조를 새로 만들었고, 2차 개편(2026년 11월~12월)에서는 국가마다 달랐던 검색 화면과 입력 규칙을 하나로 정리했습니다. 두 번의 개편 모두 요구사항 수집, 정책 설정, 사용자 시나리오 확인, 디자인 설계를 맡았습니다. PM, 프론트엔드 개발자, 물류기획팀, 고객감동팀과 함께 일했고, 정책과 사용자 시나리오는 대부분 제가 먼저 정한 뒤 PM의 컨펌을 받는 방식으로 진행했습니다.

## 문제 정의

이 과제는 누가 처음 요청한 일이 아니었습니다. 사내 제보·건의 채널에는 주소 관련 제보가 꾸준히 올라왔고, 2026년 6월부터는 끊이지 않았습니다. 채널에 올라온 제보는 Jira 티켓으로 쌓였기 때문에, 저는 ‘주소’, ‘우편번호’ 같은 키워드로 티켓을 모아 하나씩 읽는 데서 시작했습니다.

### 근거: 제보 30건

2026년 2월부터 12월까지 주소·배송지·우편번호와 관련된 제보와 후속 스레드 약 30건을 모았습니다. 같은 원인의 후속 댓글은 하나로 합치니 21건이 남았습니다.

<details>
<summary>근거: 수집한 제보 21건 보기 (최신순)</summary>
<figure class="wide-figure ds-table">
  <div class="scroll"><table><colgroup><col style="width:13%"><col style="width:17%"><col style="width:12%"><col style="width:38%"><col style="width:20%"></colgroup><thead><tr><th>날짜</th><th>제보 팀</th><th>국가·대상</th><th>현상</th><th>처리 결과</th></tr></thead><tbody><tr><td>12/03</td><td>중국사업팀</td><td>중국</td><td>수취인 신분증 정보 누락으로 통관 이상 682건</td><td>확인 중</td></tr><tr><td>12/02</td><td>고객감동팀</td><td>바레인 등</td><td>배송지 추가 시 저장 버튼이 비활성화되지만 무엇을 고쳐야 하는지 안내 없음</td><td>정기 배포로 해결</td></tr><tr><td>12/02</td><td>B2B사업팀</td><td>공통</td><td>입금대기 주문의 배송지 변경 가능 여부 문의</td><td>문의</td></tr><tr><td>11/13~11/23</td><td>물류기획팀</td><td>중국</td><td>외국인 영주권 번호를 다른 신분증 유형으로 보내 송장 발행 거절</td><td>코드값 변경 필요</td></tr><tr><td>11/19~11/24</td><td>고객감동팀·물류기획팀</td><td>대만 등</td><td>수취인 영문명(여권명) 기준과 EZ WAY 실명인증 안내 필요</td><td>EZ WAY 안내 구현</td></tr><tr><td>11/19</td><td>B2B사업팀</td><td>공통</td><td>국가·우편번호가 그대로인데도 배송비 재계산</td><td>정기 배포로 해결</td></tr><tr><td>11/13</td><td>물류기획팀</td><td>해외</td><td>사서함(PO Box) 주소를 배송사가 접수 거절해 박스 보류</td><td>고객감동팀이 고객에게 재요청</td></tr><tr><td>10/15</td><td>물류기획팀</td><td>해외</td><td>영문이 아닌 수취인명·주소로 송장 오류</td><td>영문만 입력받도록 차단</td></tr><tr><td>10/13</td><td>고객감동팀</td><td>해외(어드민)</td><td>어드민 주소 변경에서 주/도·도시 선택 불가</td><td>정기 배포로 해결</td></tr><tr><td>10/12</td><td>고객감동팀</td><td>일본</td><td>주소 통폐합 지역의 로마자 데이터가 낡아 등록 실패, 이벤트 응모 마감까지 구매 못 함</td><td>데이터 정제, 주 1회 점검</td></tr><tr><td>10/12</td><td>물류팀</td><td>해외(UPS)</td><td>예전에 저장된 긴 주소가 UPS 글자 수 제한에 걸려 송장 발급 실패</td><td>방어 로직 개발 예정</td></tr><tr><td>10/12</td><td>물류기획팀</td><td>중국</td><td>예전 대만 주소값이 남아 주·도가 잘못 전송</td><td>재발 차단 배포</td></tr><tr><td>10/01~10/06</td><td>고객감동팀</td><td>싱가포르</td><td>주소를 입력해도 결제 단계로 넘어가지 않고 배송지 저장도 실패</td><td>해결</td></tr><tr><td>9월~12/03</td><td>고객감동팀</td><td>공통</td><td>주소 변경 시 국가 변경 안내 문구가 실제 동작과 다름</td><td>정책 논의 중</td></tr><tr><td>8/28</td><td>IX팀</td><td>중국</td><td>주소·우편번호 조합이 배송사의 배송 불가 구간</td><td>배송사 확인 필요</td></tr><tr><td>8/13</td><td>고객감동팀</td><td>한국</td><td>우편번호 칸에 직접 입력해 값이 바뀜</td><td>검색창 사용 안내</td></tr><tr><td>8/11</td><td>고객감동팀</td><td>해외→한국</td><td>출고 지시 전인데도 고객이 직접 배송지를 바꿀 수 없음</td><td>확인</td></tr><tr><td>7/22~7/23</td><td>고객감동팀</td><td>미국</td><td>‘저장 실패’ 반복, ‘선택’으로 표시된 상세주소가 실제로는 필수</td><td>입력 방법 안내</td></tr><tr><td>7/8~7/16</td><td>FX팀·물류기획팀</td><td>프랑스</td><td>화면의 주소와 송장용 영문 주소가 다름(자동 변환이 다른 후보를 고름)</td><td>변환 로직 보강</td></tr><tr><td>6/26</td><td>고객감동팀</td><td>공통</td><td>개편 전에 저장한 배송지에 필수값이 비어 있음</td><td>재입력 안내</td></tr><tr><td>2/5~2/9</td><td>고객감동팀</td><td>한국·어드민</td><td>우편번호 오기입, 우편번호 모듈 표시 문제, 어드민에서 고친 뒤 새로고침해야 반영</td><td>수정</td></tr></tbody></table></div>
  <figcaption>2026년 사내 제보·건의 채널에서 모은 주소 관련 제보입니다. 같은 원인의 후속 댓글은 한 행으로 묶었고, 티켓 번호·고객 정보·주문번호는 지웠습니다.</figcaption>
</figure>
</details>

가장 자주 보인 것은 같은 주소를 두 번 입력해 배송사가 받는 글자 수를 넘기는 문제였지만, 묶어 놓고 보니 문제는 입력 칸 하나에 있지 않았습니다. 제보는 다섯 유형으로 나뉘었습니다.

<figure class="wide-figure ds-table">
  <div class="scroll"><table><colgroup><col style="width:20%"><col style="width:30%"><col style="width:34%"><col style="width:16%"></colgroup><thead><tr><th>유형</th><th>무엇이 문제인가</th><th>대표 사례</th><th>드러나는 곳</th></tr></thead><tbody><tr><td><b>1. 막혔는데 이유를 모름</b></td><td>저장이나 결제가 막혀도 어떤 칸이 문제인지 알려 주지 않음</td><td>저장 버튼만 비활성화되거나 ‘저장 실패’만 반복, ‘선택’으로 표시된 상세주소가 실제로는 필수</td><td>고객 입력</td></tr><tr><td><b>2. 국가별 형식이 화면과 맞지 않음</b></td><td>주·도, 도시, 우편번호 체계와 로마자 표기가 국가마다 다른데 하나의 틀로 받음</td><td>일본 주소 통폐합 지역의 낡은 로마자 데이터, 한국 우편번호 칸 직접 입력</td><td>고객 입력</td></tr><tr><td><b>3. 입력값과 송장값이 다름</b></td><td>화면용 주소와 송장용 영문 주소를 따로 저장하고, 그 사이에 변환 오류나 이전 값이 끼어듦</td><td>자동 변환이 엉뚱한 후보를 고른 프랑스 주소, 이전 대만 주소값이 남아 잘못 전송된 주·도</td><td>송장 발급</td></tr><tr><td><b>4. 배송사 규칙이 입력 단계에 없음</b></td><td>배송사마다 받는 주소·이름·신분증 조건이 다른데 입력할 때 확인하지 않음</td><td>사서함 주소 거절, UPS 글자 수 제한, 비영문 이름, 대만 통관용 실명인증</td><td>송장 발급·통관</td></tr><tr><td><b>5. 변경 정책과 문구가 어긋남</b></td><td>주소를 바꿀 수 있는 시점, 국가 변경, 배송비 차액 규칙이 화면 문구와 다르고 팀마다 이해가 다름</td><td>출고 지시 전인데도 고객이 배송지를 못 바꿈, 국가 변경 안내 문구와 실제 동작이 다름</td><td>주문 후</td></tr></tbody></table></div>
  <figcaption>2026년 2월부터 12월까지 사내 제보·건의 채널에 올라온 주소 관련 제보 약 30건을 다섯 유형으로 묶었습니다. 1·2번은 고객이 직접 겪고, 3~5번은 고객이 모르는 사이 뒤에서 터집니다.</figcaption>
</figure>

### 누가, 언제 비용을 치르는가

오류가 드러나는 곳은 고객이 입력하는 단계, 운영자가 어드민에서 고치는 단계, 송장을 발급하고 통관하는 단계 세 곳이었습니다. 관점별로 나누면 같은 오류가 서로 다른 비용이 됩니다.

- **고객:** 저장이나 결제가 막혀도 어떤 칸을 고쳐야 하는지 모릅니다. 이벤트 응모 마감이 있는 구매에서는 그대로 놓친 기회가 됩니다.
- **고객감동팀:** 원인을 알 수 없어 매번 제보 채널에 묻고, 고객에게 다시 연락해 주소를 받아 대신 고칩니다. 어드민 수정 화면도 선택이 안 되거나 반영이 늦었습니다.
- **물류팀:** 오류가 출고 전날 송장 발급에서 처음 드러납니다. 박스를 보류하고, 다음 날 배송사가 픽업하기 전까지 풀어야 예정대로 출고할 수 있습니다.

가장 비싼 것은 마지막 단계였습니다. 게다가 물류팀은 단순한 주소 오류는 직접 처리하고 어려운 건만 채널에 올리기 때문에, 실제로 발생한 오류는 제보보다 훨씬 많았습니다.

### 원인 가설

다섯 유형을 거슬러 올라가 원인을 네 가지 가설로 세웠습니다. 제보로는 증상만 보이므로 원인은 가설로 두고, 해결 과정에서 하나씩 확인하기로 했습니다.

<figure class="wide-figure ds-table">
  <div class="scroll"><table><colgroup><col style="width:46%"><col style="width:22%"><col style="width:32%"></colgroup><thead><tr><th>가설</th><th>뒷받침하는 유형</th><th>확인한 방법</th></tr></thead><tbody><tr><td><b>주소 규칙이 한 곳에 없다.</b> 국가별 주소 형식, 배송사 제약, 통관 정보가 고객 화면·변환 로직·물류 단계에 흩어져 있다.</td><td>2. 국가별 형식 · 4. 배송사 규칙</td><td>국가별 입력 구조를 새로 정의(3번)</td></tr><tr><td><b>검증이 늦다.</b> 주소를 확인하는 시점이 입력할 때가 아니라 송장을 발급할 때다.</td><td>4. 배송사 규칙</td><td>35자 제한을 입력 단계로 이동(6번)</td></tr><tr><td><b>고객은 송장 주소를 볼 수 없다.</b> 화면의 주소와 실제로 전송되는 영문 주소가 다르다.</td><td>3. 입력값과 송장값</td><td>영문 주소를 화면으로 꺼냄(4번)</td></tr><tr><td><b>실패 안내가 칸 단위가 아니다.</b> 비활성화된 버튼이나 ‘저장 실패’ 같은 문구만 보인다.</td><td>1. 이유를 모름</td><td>오류 문구를 해당 입력란 아래로(6번)</td></tr></tbody></table></div>
  <figcaption>원인은 제보에서 거꾸로 세운 가설입니다. 오른쪽 열은 이 글의 해결 과정에서 각 가설을 다룬 곳입니다.</figcaption>
</figure>

### 문제 진술

> 해외 배송 고객은 자기 나라 방식대로 주소를 입력하지만, 주문서는 국가별 주소 형식과 배송사 조건을 모른 채 하나의 틀로 받는다. 그래서 고객은 막혀도 이유를 모르고, 통과한 주소도 송장 단계에서 다시 걸려 출고가 늦어진다.

이 진술을 디자인 질문으로 바꾸면 다음 네 가지였습니다.

1. 어떻게 하면 저장이 막혔을 때 고객이 고쳐야 할 칸을 바로 알 수 있을까?
2. 어떻게 하면 자기 나라 방식대로 입력해도 배송사가 받을 수 있는 주소가 될까?
3. 어떻게 하면 송장 단계에서 걸릴 주소를 입력 단계에서 미리 걸러낼 수 있을까?
4. 어떻게 하면 실제로 발송될 영문 주소를 고객이 보고 확인할 수 있을까?

아래 세 장면은 그중 가장 자주, 가장 크게 드러난 문제입니다.

### 같은 주소, 두 번의 표기

기존 주문서는 결제 화면 안에서 배송지 이름, 배송 국가, 받는 사람, 연락처, 주소를 한 번에 입력하는 구조였습니다. 사용자가 Google 주소 검색으로 지역을 선택해도 어느 부분까지 주소가 채워졌는지 확인하기 어려웠고, 상세주소 칸에는 어디서부터 입력해야 하는지에 대한 안내가 없었습니다. 이로 인해 이미 선택한 성·시·구나 도로명을 상세주소에 다시 입력하는 주소 중복 표기가 발생했습니다.

### 송장에서 잘리는 주소

중복 표기로 길어진 주소는 출고 단계에서 다시 문제가 되었습니다. 해외 배송사는 주소를 영문으로, 한 줄에 35자까지만 받습니다. WMS와 송장도 이 규칙에 맞춰 주소를 35자씩 나누기 때문에 제한을 넘은 주소는 뒷부분이 잘리거나 단어 중간에서 끊긴 채로 전달되었고, 송장이 발급되더라도 배송사가 주소가 불확실하다고 판단하여 정확한 주소 확인을 다시 요청했습니다.

물류기획팀에 확인해 보니 주소를 35자 이내로 줄일 수 없는 주문은 모든 이벤트에서 꾸준히 발생하고 있었고, 이벤트별로 적게는 10건 미만, 많게는 400건 이상이었습니다. 해외 팬이 많은 이벤트는 해외 배송만 1천 건이 넘는데, 많을 때는 그중 40% 가까이가 주소를 다시 확인해야 하는 주문이었고, 이런 주문은 대부분 중화권과 일본 사용자에게서 나왔습니다. 담당자가 이 주문들을 한 건씩 35자 이내로 줄이고 어드민에서 원문 주소와 대조하는 동안 현장 출고까지 함께 늦어졌습니다.

한꺼번에 터지는 경우도 있었습니다. 2026년 6월에는 말레이시아에서 열린 이벤트 두 건에서만 송장 발급 오류가 각각 195건, 353건 나왔습니다. UPS는 주소 첫 줄을 35자까지만 받는데, 긴 주소가 모두 첫 줄에 들어가 있었기 때문입니다.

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

문제 정의에서 묶은 다섯 유형을 해결의 단위로 삼았습니다. 유형마다 해결 방향을 정하고, 1차와 2차 개편에 나눠 담았습니다.

<figure class="wide-figure ds-table">
  <div class="scroll"><table><colgroup><col style="width:30%"><col style="width:48%"><col style="width:22%"></colgroup><thead><tr><th>문제 유형</th><th>해결 방향</th><th>다룬 단계</th></tr></thead><tbody><tr><td><b>1. 막혔는데 이유를 모름</b></td><td>안내와 오류 문구를 해당 입력란 바로 아래에 표시</td><td><a href="#6-운영에서-다시-발견한-문제와-2차-개편">6 (2차)</a></td></tr><tr><td><b>2. 국가별 형식이 화면과 맞지 않음</b></td><td>국가를 먼저 고르고, 국가마다 익숙한 출발점으로 주소를 찾게 함</td><td><a href="#2-국가를-먼저-고르는-주문서">2</a>·<a href="#3-국가마다-다른-출발점">3 (1차)</a></td></tr><tr><td><b>3. 입력값과 송장값이 다름</b></td><td>송장용 영문 주소를 화면에 꺼내고, 주문서와 어드민의 계산을 하나로 맞춤</td><td><a href="#4-영문-주소를-화면으로-꺼내기">4 (1차)</a> · <a href="#6-운영에서-다시-발견한-문제와-2차-개편">6 (2차)</a></td></tr><tr><td><b>4. 배송사 규칙이 입력 단계에 없음</b></td><td>35자 제한을 입력 단계에서 막고, 대만 실명인증 안내를 입력 화면에 둠</td><td><a href="#6-운영에서-다시-발견한-문제와-2차-개편">6 (2차)</a></td></tr><tr><td><b>5. 변경 정책과 문구가 어긋남</b></td><td>주문 후 주소를 바꾸는 경로를 2차 범위에 포함</td><td><a href="#6-운영에서-다시-발견한-문제와-2차-개편">6 (2차)</a></td></tr></tbody></table></div>
  <figcaption>문제 정의의 다섯 유형을 어떤 방향으로, 어느 단계에서 풀었는지 정리했습니다. 1차 개편은 고객이 직접 겪는 형식 문제(2·3)를, 2차 개편은 송장과 운영 단계에서 터지는 문제(1·4·5)를 주로 다뤘습니다.</figcaption>
</figure>

원인은 네 가지였지만, 해결은 하나의 질문에서 시작했습니다. 주소는 어디에서 잘못되고, 누가 그것을 가장 먼저 바로잡을 수 있는가입니다.

### 1. 주소가 길어지는 지점 찾기

물류기획팀이 출고 직전에 할 수 있는 일은 이미 길어진 주소를 35자에 맞춰 줄이는 것뿐이었고, 어느 부분이 중복인지는 원문과 한 건씩 대조해야만 알 수 있었습니다. 반면 사용자는 자신의 주소를 정확히 알고 있지만 송장에 어떤 영문 주소가 쓰일지는 확인할 방법이 없었습니다. 주소가 길어지고 순서가 흐트러지는 지점은 출고 단계가 아니라 사용자가 처음 주소를 입력하는 주문서였고, 주소를 가장 잘 아는 사람도 사용자였습니다.

근본적으로는 주소를 세 개의 필드로 나누어 WMS까지 그대로 전달하는 방법도 함께 검토했지만, 이 방법은 WMS 업데이트와 외부 개발이 필요해 물류 시스템 고도화 일정과 묶어 따로 진행하기로 했습니다. 그래서 1차 개편은 주문서 입력 단계에 집중하고 다음 두 가지를 목표로 세웠습니다.

- 입력 단계: 현지에서 쓰는 정보로 주소를 찾고, 이미 채워진 부분은 다시 입력하지 않도록 한다.
- 저장 단계: 송장에 쓰일 영문 주소를 원문과 함께 보여주고 주문 전에 수정할 수 있도록 한다.

### 2. 국가를 먼저 고르는 주문서

<p class="solves">풀려는 문제 <b>2. 국가별 형식이 화면과 맞지 않음</b></p>

두 목표를 기준으로 기존 주문서를 다시 보니, 가장 먼저 바꿔야 할 것은 입력 순서였습니다. 기존 주문서는 배송지 이름을 먼저 입력하고 세 번째 칸에서야 배송 국가를 선택하는 구조였기 때문에, 국가마다 다른 입력 방식을 보여주려면 국가를 먼저 정하는 구조가 필요했습니다. 또한 결제 금액과 약관 동의까지 한 화면에 섞여 있어 사용자가 입력한 주소를 따로 확인할 자리도 없었습니다.

그래서 결제 화면에는 ‘배송지 입력’ 버튼만 남기고, 버튼을 누르면 배송 국가부터 선택하는 별도의 입력 화면으로 이동하도록 입력과 결제를 분리했습니다. 저장한 뒤에는 결제 화면에 받는 사람, 연락처, 주소를 요약한 카드와 ‘변경’ 버튼이 남아 결제 전에 한 번 더 확인할 수 있습니다.

### 3. 국가마다 다른 출발점

<p class="solves">풀려는 문제 <b>2. 국가별 형식이 화면과 맞지 않음</b></p>

국가를 먼저 고르게 한 다음에는 국가마다 사용자가 주소를 찾을 때 가장 먼저 떠올리는 정보가 무엇인지, 그리고 그 정보를 어떤 데이터로 채울 수 있는지를 정리했습니다. 모든 국가에 하나의 검색창을 쓰던 기존 방식으로는 중국 본토처럼 검색이 열리지 않는 지역이나, 주소를 쓰는 순서가 다른 지역에 대응할 수 없었기 때문입니다.

대상은 주문이 가장 많은 다섯 곳으로 정했고, 그중에서도 Google 주소 검색이 열리지 않는 중국 본토를 가장 먼저 바꿔야 할 곳으로 두었습니다.

국가마다 주소를 어떻게 찾는지는 책상 앞에서 정할 수 없었습니다. 다행히 글로벌 회사라 각 지역 출신의 원어민 동료들이 있었습니다. 동료들에게 “주소를 입력할 때 무엇부터 입력하는지” 물었고, Amazon이나 Taobao처럼 각 지역에서 많이 쓰는 쇼핑몰의 주문서를 함께 보며 어떤 형태가 가장 익숙한지 한 명씩 확인했습니다.

| 국가 | 주소를 찾는 출발점 | 이렇게 정한 이유 |
| --- | --- | --- |
| 한국 | 도로명 검색 | 사용자에게 가장 익숙한 검색 방식 |
| 중국 본토 | 성 → 시 → 구 순서로 선택 | Google 주소 검색이 열리지 않아 검색 대신 행정구역 목록이 필요 |
| 홍콩 | 건물명 검색 후 층·호 입력 | 주소가 건물 단위로 쓰여 건물을 찾으면 지역·도로가 함께 정해짐 |
| 대만 | 시·현, 구 선택 후 우편번호 자동 입력 | 현지 주소 API로 행정구역과 우편번호를 맞출 수 있음 |
| 일본 | 7자리 우편번호 검색 | 일본우정국 데이터로 도도부현·시구정촌·정(町)을 채울 수 있음 |

출발점을 정한 다음에는 그 출발점을 채울 데이터가 필요했습니다. 일본, 대만, 홍콩은 정부가 공개하는 주소 데이터가 있었지만, 중국 본토는 공개된 공식 데이터가 없고 양도 방대해 오픈소스 데이터 중 가장 신뢰할 수 있는 것을 골랐습니다. 공공 데이터의 API 사용 허가를 받는 데는 시간이 오래 걸려서, 데이터를 DB로 내려받아 메이크스타 API로 제공하는 방식을 택했습니다.

출발점은 국가마다 다르지만, 검색이나 선택으로 찾은 정보는 자동으로 채우고 사용자는 빠진 부분만 직접 입력하는 흐름은 모든 국가에서 같게 유지했습니다. 예를 들어 중국 본토는 성·시·구를 고른 뒤 첫 번째 상세주소에는 도로명과 번지를, 두 번째 상세주소에는 건물과 호실만 입력하도록 하여, 이미 선택한 지역명을 상세주소에 다시 입력할 이유를 없앴습니다.

<figure class="wide-figure address-compare">
  <iframe src="{{ '/assets/work/address-regions.html' | relative_url }}" title="국가별 배송지 입력 화면 프로토타입" loading="lazy" style="width:100%;height:860px;border:0;display:block"></iframe>
  <figcaption>위의 버튼으로 국가를 바꾸면 같은 배송지 화면에서 어떤 칸이 달라지는지 비교할 수 있습니다. 흐리게 표시된 칸은 모든 국가에 공통이고, ‘○○ 배송지에만 있는 항목’ 아래가 해당 국가에만 있는 칸입니다. ‘저장 후’를 누르면 결제 화면에 남는 현지어·영문 주소가 보입니다. (<a href="{{ '/assets/work/address-regions.html' | relative_url }}">새 창에서 열기</a>)</figcaption>
</figure>
<script>
addEventListener('message', e => {
  const h = e.data && e.data.addressCompareHeight;
  if (h) document.querySelectorAll('.address-compare iframe').forEach(f => { if (f.contentWindow === e.source) f.style.height = h + 'px'; });
});
</script>

### 4. 영문 주소를 화면으로 꺼내기

<p class="solves">풀려는 문제 <b>3. 입력값과 송장값이 다름</b></p>

입력 방식을 나누는 것만으로는 두 번째 목표를 달성할 수 없었습니다. 사용자는 여전히 자신이 입력한 현지어 주소가 송장에서 어떤 영문 주소로 바뀌는지 알 수 없었기 때문입니다. 영문 주소를 자동으로 번역하거나 줄여 주는 방법도 검토했지만 택하지 않았습니다. 생각보다 영문 주소에 익숙하지 않은 사용자가 많았고, 일본 주소는 같은 한자도 지명마다 읽는 법이 달라 기계가 옮긴 결과를 그대로 믿을 수 없었습니다. 무엇보다 자동 번역에는 Google API가 필요해, 가장 도움이 필요한 중국 본토 사용자에게는 쓸 수 없는 기능이었습니다. 결국 주소가 맞는지 판단할 수 있는 사람은 사용자뿐이었습니다.

그래서 그동안 시스템 안에만 있던 영문 주소를 입력 중과 저장 후, 두 번에 걸쳐 화면으로 꺼내기로 했습니다.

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

### 5. 원어민 동료의 집 주소로 확인하기

배포 전에는 팀 내부 테스트를 마친 뒤, 국가별 입력 화면을 프로토타입으로 만들어 각 지역 출신 동료들에게 자기 집 주소를 입력해 달라고 부탁했습니다. 동료들이 막힘없이 주소를 입력하는 것을 보고, 국가마다 다른 주소 형식과 입력 순서를 가져가는 것이 맞다는 확신을 얻었습니다.

입력과 결제를 나누면서 화면이 한 단계 깊어졌지만, 입력하는 칸의 수는 늘지 않았습니다. 테스트에 참여한 동료들에게서는 무엇을 어디까지 입력했는지가 잘 보인다는 반응이 많았습니다.

### 6. 운영에서 다시 발견한 문제와 2차 개편

<p class="solves">풀려는 문제 <b>1. 이유를 모름 · 3. 입력값과 송장값 · 4. 배송사 규칙 · 5. 변경 정책</b></p>

1차 개편 이후에도 제보·건의 채널을 계속 지켜보며, 이번에는 주문서 밖에서 생기는 문제를 확인했습니다. 주소를 변경한 주문의 영문 표기가 이상하게 보인다는 제보는 1차 개편 전인 2026년 8월부터 있었고, 1차 개편 직후인 10월에는 운영자가 어드민에서 주소를 수정하는 경로에서 같은 문제가 다시 발생했습니다. 주문서에는 현지어 주소와 영문 주소를 함께 보여주는 장치를 추가했지만, 어드민에는 아직 이러한 장치가 없었기 때문입니다. 운영자가 고객 대신 어드민에서 주소를 고친 건도 10월 22건, 11월 56건으로 적지 않았습니다.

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

어드민의 영문 변환 버그는 정기 배포로 수정되었지만, 같은 주소를 주문서와 어드민이 서로 다르게 계산하고 있다는 점이 더 큰 문제였습니다. 또한 1차에서는 국가마다 따로 만든 검색 화면과 오류 안내가 제각각이었고, 35자를 넘는 주소도 저장된 뒤에야 물류기획팀이 줄일 수 있었습니다. 2026년 11월에 시작한 2차 개편에서는 주문 후 주소를 바꾸는 경로와 함께 이 세 가지를 정리하기로 했습니다.

- **35자 제한을 입력 단계로:** 상세주소처럼 송장 한 줄로 전달되는 칸은 35자를 넘겨 입력할 수 없도록 입력부터 막고 ‘영문 기준 35자까지 입력할 수 있어요’ 안내를 표시하여, 사용자가 입력하는 단계에서 주소 길이를 직접 조절할 수 있도록 했습니다. 입력을 막으면 주문을 포기하는 사람이 생길 수 있었지만, 35자는 배송사가 정한 규칙이라 지키지 않으면 결국 출고가 막힙니다. 메이크스타의 고객은 갖고 싶은 앨범과 이벤트가 분명한 사람들이라 이탈은 크지 않을 거라고 봤고, 줄여도 들어가지 않는 주소는 고객센터 문의로 안내했습니다. 배송대행지를 이용하는 고객도 늘어났습니다. 2026년 9월 30일부터 11월 25일까지 주문 후 배송 국가를 바꾼 주문을 보면, 80%가 원래 국가에서 한국으로 바꾼 경우였습니다.
- **검색 화면 통일:** 일본과 홍콩은 같은 ‘주소 찾기’ 창에서 우편번호나 도로명·건물명으로 검색하도록 맞추고, 대만은 배송 국가 바로 아래와 받는 사람·전화번호 아래에 EZ WAY 실명인증 안내를 배치했습니다.
- **주문서와 어드민의 계산 통일:** 송장 주소를 두 줄로 나누는 계산을 하나로 맞추고, 어드민의 주문 주소 수정 화면도 함께 점검했습니다.

검색 실패나 결과가 없는 경우처럼 시안만으로는 확인하기 어려운 상황은 일본·홍콩 주소 입력을 HTML 프로토타입으로 만들어 확인했고, 개발 과정에서는 개발자와 화면을 하나씩 맞춰 보며 다음과 같은 정책을 정했습니다.

- ‘주소 직접 입력하기’는 검색 결과가 있을 때는 노출하지 않고, 검색 결과가 없을 때만 노출
- 지역 목록을 불러오지 못한 경우 다시 시도를 요구하는 대신 빈 목록에서 직접 입력할 수 있도록 처리
- 안내와 오류 문구는 항상 해당 입력란 바로 아래에 표시하고, 입력할 수 없는 문자가 포함되면 문자를 나열하지 않고 안내 문구만 표시

2차 개편은 12월 첫째 주 정기 배포로 반영되었고, 배포 이후 아직 특이사항은 없습니다.

## 결과

개편 이후 주소를 입력하는 과정은 결제 화면 안에서 한 번에 채우던 방식에서, 국가를 먼저 고르고 그 국가에 맞는 방식으로 주소를 찾은 뒤 송장에 쓰일 영문 주소를 확인하고 저장하는 흐름으로 바뀌었습니다.

<figure class="wide-figure flow-slider">
  <div class="fs-tabs" role="tablist"><button type="button" role="tab" aria-selected="true" data-step="0"><span>1</span>배송지 입력</button><button type="button" role="tab" aria-selected="false" data-step="1"><span>2</span>국가 선택</button><button type="button" role="tab" aria-selected="false" data-step="2"><span>3</span>주소 입력</button><button type="button" role="tab" aria-selected="false" data-step="3"><span>4</span>저장·확인</button></div>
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
    <div class="fs-text fs-asis"><span class="fs-tag">AS-IS</span><strong>국가를 바꿔도 주소 칸은 그대로였습니다</strong><p>어느 국가를 골라도 같은 도로명 검색창과 주·도시·우편번호 칸이 나왔습니다.</p></div>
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
    <div class="fs-text fs-tobe"><span class="fs-tag">TO-BE</span><strong>자동 입력과 직접 입력을 나눔</strong><p>선택한 지역은 다시 적지 않고, 상세주소에는 도로·번지와 건물·호실만 적습니다.</p></div>
  </div>
  <div class="fs-panel" data-step="3" hidden>
    <div class="fs-text fs-asis"><span class="fs-tag">AS-IS</span><strong>송장용 영문 주소를 확인할 수 없었습니다</strong><p>‘저장’을 누르면 끝나고, 송장에 쓰일 영문 주소는 보이지 않았습니다.</p></div>
    <div class="fs-stage">
      <img src="{{ '/assets/work/address-flow/tobe-4.png' | relative_url }}" alt="개편 후 저장·확인 단계 화면" loading="lazy" width="402" height="874">
      <img class="fs-top" src="{{ '/assets/work/address-flow/asis-4.png' | relative_url }}" alt="개편 전 저장·확인 단계 화면" loading="lazy" width="402" height="874">
      <span class="fs-label fs-l">AS-IS</span><span class="fs-label fs-r">TO-BE</span>
      <span class="fs-handle" aria-hidden="true"></span>
      <input type="range" min="0" max="100" value="50" aria-label="저장·확인 단계 개편 전후 비교 위치">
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

사용자는 자신이 입력한 주소가 송장에서 어떻게 보일지 주문 전에 직접 확인하고 고칠 수 있게 되었고, 물류기획팀은 출고 직전에 원문과 대조하며 주소를 줄이던 작업을 크게 덜 수 있었습니다. 주소와 관련한 고객 문의도 확실히 줄었고, 잘못 입력된 주소로 반송되면서 들던 반송 물류비도 줄었습니다. 2차 개편에서는 35자 제한을 입력 단계로 옮기고 주문서와 어드민의 계산을 하나로 맞추어, 1차에서 주문서 밖에 남아 있던 문제까지 정리했습니다.

## 정량적 결과

개편 전에는 이벤트 하나에서 주소 오류로 확인이 필요한 주문이 적게는 10건 미만, 많게는 400건 이상 발생했고, 물류기획팀이 이를 한 건씩 줄이고 수정하는 동안 출고가 늦어지기도 했습니다.

<figure style="margin-top:1.5rem;margin-bottom:1.5rem;width:100%;max-width:var(--col);margin-left:auto;margin-right:auto" aria-label="물류기획팀이 확인한 이벤트당 최대 주소 오류 건수. 이전 약 400건, 최근 약 30건.">
  <figcaption><strong>이벤트당 최대 주소 오류 건수</strong></figcaption>
  <div style="display:grid;grid-template-columns:2.5em 1fr 5em;align-items:center;gap:.65em;margin-top:1em">
    <span>이전</span><span aria-hidden="true" style="background:#edf0f2"><span style="display:block;width:100%;height:1.15em;background:#657487"></span></span><strong>약 400건</strong>
    <span>최근</span><span aria-hidden="true" style="background:#edf0f2"><span style="display:block;width:7.5%;height:1.15em;background:#176b64"></span></span><strong>약 30건</strong>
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

1차 개편 이후에는 이벤트당 최대 약 400건이던 주소 오류 주문이 약 30건 수준으로 줄었고, 주소 오류가 한 건도 발생하지 않은 이벤트도 있었습니다. 다만 이벤트별 전체 주문 수를 함께 집계하지 않았기 때문에 오류율이 아닌 건수 기준의 비교입니다. 남은 오류의 성격도 바뀌었습니다. 주소 형식이 아니라 SF의 수취인 신분증, FedEx 유럽 배송의 M-PID처럼 배송사마다 요구하는 통관 정보에서 오류가 생기고 있습니다. 문제 정의의 4번 유형(배송사 규칙이 입력 단계에 없음) 중 아직 입력 단계로 옮기지 못한 부분으로, 다음 과제입니다. 2차 개편은 12월 첫째 주에 배포했고, 같은 기준으로 다시 확인할 예정입니다.
