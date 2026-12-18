---
title: 사내 리뷰 시스템 작업기
date: 2026-08-07
layout: post
series_tag: with LLM
permalink: /blog/review-mvp/
card_title: "사내 리뷰 시스템"
cover: /assets/work/review-mvp-cover.png
cover_alt: 리뷰 사용료 월 0원, 1인당 과금에 취소선, 120여 명 구성원 아바타
order: 12
kind: lab
card_year: "2026"
description: 1인당 과금이던 Flex와 레몬베이스 리뷰를 AI로 100% 직접 만든 사내 시스템으로 옮겨, 120여 명분의 리뷰 사용료를 0원으로 만들었습니다.
tags: ["with LLM", "어드민"]
tint: green
---

> 바이브 코딩 시리즈 7편 중 3편

메이크스타는 인사 리뷰를 Flex와 레몬베이스로 진행해 왔습니다. 두 서비스 모두 구성원 1명당 요금을 받습니다. 사내 인원은 120여 명이고 리뷰는 분기나 반기마다 몇 주만 진행하지만 요금은 사람 수만큼 매달 나갔습니다.

그래서 리뷰 도구를 직접 만들었습니다. 기획과 디자인은 제가 했고 코드는 Claude Code가 작성했습니다. 지금은 평가 주기 발행부터 리뷰 작성, 결과 공유까지 사내 시스템에서 진행하고, 인원수에 비례하던 리뷰 사용료는 0원이 됐습니다.

<div class="rv-stats">
  <div><strong>120여 명</strong><span>리뷰를 쓰는 사내 구성원</span></div>
  <div><strong>1인당 과금</strong><span>Flex와 레몬베이스의 요금 구조</span></div>
  <div><strong>0원</strong><span>직접 만든 뒤의 리뷰 사용료</span></div>
</div>

## 사람 수만큼 나가던 비용

1인당 과금은 인원이 적을 때는 부담이 작습니다. 회사가 커질수록 비용도 같이 커지고 리뷰를 쓰지 않는 달에도 줄지 않습니다. 실제로 쓰는 기능은 리뷰 양식 만들기, 대상자와 평가자 짝짓기, 리뷰 걷기, 결과 공유 정도였습니다. 쓰지 않는 기능에도 같은 요금을 내고 있었습니다.

아래에서 인원과 1인당 요금을 바꿔 보면 1년 동안 쌓이는 사용료를 비교할 수 있습니다.

<figure class="wide-figure ds-demo">
  <iframe src="{{ '/assets/work/review-mvp/cost.html' | relative_url }}" title="1인당 과금과 자체 운영의 12개월 누적 사용료 비교" loading="lazy" style="width:100%;height:380px;border:0;display:block"></iframe>
  <figcaption>1인당 월 요금은 서비스와 요금제마다 달라 가정 값으로 두었습니다. 인원 수에 비례하는 사용료만 비교합니다.</figcaption>
</figure>

## 쓰는 순서대로 범위 정하기

리뷰 서비스의 기능을 모두 따라 만들면 구독료 대신 개발 비용이 많이 듭니다. 그래서 기능 목록보다 인사 담당자와 구성원이 실제로 쓰는 순서를 먼저 살폈습니다. 여러 서비스에서 공통으로 확인한 흐름은 템플릿, 사이클 발행, 리뷰 작성, 진행 관리, 결과 공유 순서였습니다. 첫 범위는 이 흐름으로 정하고 서비스마다 다른 부가 기능은 뺐습니다.

첫 버전은 Google Sheets를 데이터베이스로, Apps Script를 API로 썼습니다. 서버 비용 없이 실제 평가 흐름을 검증할 수 있었고, 인사 담당자는 익숙한 표에서 데이터를 바로 확인하고 고칠 수 있었습니다. 사용자가 늘면서 동시 수정과 데이터 관계를 관리하기 어려워져 저장소를 관리형 Postgres로 옮겼습니다. 한동안 둘을 함께 쓰며 단계마다 되돌릴 수 있게 옮겼고, 로그인은 사내 Google 계정을 그대로 썼습니다. 어느 단계에서도 비용은 사람 수에 따라 늘지 않습니다.

## 리뷰 한 번이 진행되는 순서

구독료와 함께 리뷰 한 번을 진행할 때 사람이 손으로 하던 일도 줄였습니다. 아래에서 단계를 눌러 보면 화면을 볼 수 있습니다.

<figure class="wide-figure ds-demo">
  <iframe src="{{ '/assets/work/review-mvp/tour.html' | relative_url }}" title="리뷰 사이클 진행 순서와 화면" loading="lazy" style="width:100%;height:560px;border:0;display:block"></iframe>
  <figcaption>화면의 이름과 이메일은 모두 데모 데이터입니다. 실제 인사 데이터는 싣지 않았습니다.</figcaption>
</figure>

### 구성원 관리부터

누가 평가 대상인지, 조직장이 누구인지, 동료 리뷰를 누구에게 요청할지를 정하려면 이름과 이메일만으로는 부족했습니다. 그래서 평가 기능보다 구성원 관리를 먼저 만들었습니다. 구성원마다 소속 조직, 조직장, 재직 상태, 권한을 연결하고 조직은 트리 구조로 관리합니다.

구성원은 조직 이름 대신 ID로 조직에 연결했습니다. 조직 이름은 개편이나 표기 방식에 따라 바뀌기 때문입니다. 사이클을 발행하면 셀프 평가, 조직장 평가, 동료 평가 관계가 자동으로 만들어지고 관리자는 예외만 고치면 됩니다.

{% include figure.html src="/assets/images/review-mvp/reviewer.png" alt="구성원 상세 패널과 평가권자 배정 모달. 1차 평가권자는 조직장 자동, 2차는 수동 지정으로 표시됩니다." caption="1차 평가권자는 조직 트리에서 자동으로 정해지고, 2차부터는 필요할 때만 직접 지정합니다. (데모 데이터)" width="wide" zoom=true iw=2880 ih=1800 %}

### 발행 전 점검

리뷰는 발행되면 여러 사람이 동시에 작성을 시작해서 잘못된 설정을 되돌리기 어렵습니다. 그래서 발행 버튼 앞에 사전 점검을 두었습니다. 평가권자가 없는 대상자처럼 리뷰가 만들어지지 않는 문제는 발행을 막고, 주말 마감이나 겹치는 사이클은 경고로 알립니다.

{% include figure.html src="/assets/images/review-mvp/preflight.png" alt="사전 점검 대화상자. 평가권자 없는 대상자 차단 1건과 주말 마감, 사이클 겹침 경고 3건이 표시됩니다." caption="막아야 할 문제는 [차단], 확인할 문제는 [경고]. 대상자 이름까지 바로 보여 줘서 어디를 고칠지 찾지 않아도 됩니다. (데모 데이터)" width="wide" zoom=true iw=2880 ih=1800 %}

### 권한은 서버에서

인사 데이터는 볼 수 없는 사람에게 보이면 안 됩니다. 외부 서비스가 맡던 권한 관리를 이제 직접 책임져야 했습니다. 누가 무엇을 볼 수 있는지는 서버가 정합니다. 서버가 신원을 확인한 뒤 응답을 행 단위로 걸러 보내고, 관리자의 변경은 모두 감사 로그로 남습니다.

<figure class="wide-figure">
<div class="diagram-scroll">{% include diagrams/review-structure.svg %}</div>
<figcaption>사내 리뷰 시스템의 개념 구조. 권한 판정은 서버에서 일어나고, 관리자의 변경은 모두 기록으로 남습니다. 보안을 위해 실제 구성 요소와 세부 구조는 생략했습니다.</figcaption>
</figure>

## 결과

120여 명에게 매달 나가던 1인당 리뷰 사용료가 0원이 됐습니다. 인원이 늘어도 이 비용은 다시 생기지 않습니다.

평가권자 차수, 비공개 문항, 조직 개편 반영처럼 외부 서비스의 설정 범위에 맞춰야 했던 규칙도 사내 기준대로 바로 고칩니다. 평가 관계는 조직도에서 자동으로 만들어지고, 발행 전 점검이 사람이 하던 확인 작업을 대신합니다.

코드는 Claude Code가 썼지만 무엇을 만들고 뺄지, 평가 관계를 어떤 기준으로 정하고 권한을 어디서 막을지는 직접 정했습니다.

<script>
addEventListener('message', e => {
  const h = e.data && e.data.dsHeight;
  if (h) document.querySelectorAll('.ds-demo iframe').forEach(f => { if (f.contentWindow === e.source) f.style.height = h + 'px'; });
});
</script>
