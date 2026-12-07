---
layout: project
title: LLM이 5개 언어로 쓰는 UX 라이팅 지침
company: 메이크스타
period: 2025–2026
role: UX 라이팅·번역 지침 작성, 용어표·표현법 표 정리
order: 1.5
card_year: "2025~2026"
cover: /assets/work/makestar-ux-writing-cover.png
zoom_cover: true
cover_alt: 원어민 검수 배지가 붙은 5개 언어 표준 용어표 화면과 번역 지침 파일의 필수 절차 일부
description: 각 언어 원어민의 검수를 거친 표준 용어표와 표현법 표를 기준으로, LLM이 국문과 영어·중국어(간체·번체)·일본어 UX 문구를 같은 기준으로 작성하도록 지침을 만들었습니다.
tags: ["글로벌 UX 라이팅", "다국어 서비스", "디자인 시스템"]
tint: blue
# 리스트 썸네일: 언어 → 용어표 검수 → 문구 컴포넌트 세 벌이 돌아갑니다 (SVG)
thumb_cycle:
  - ["/assets/work/uxw-thumb/lang-1.svg", "/assets/work/uxw-thumb/lang-2.svg", "/assets/work/uxw-thumb/lang-3.svg"]
  - ["/assets/work/uxw-thumb/term-1.svg", "/assets/work/uxw-thumb/term-2.svg", "/assets/work/uxw-thumb/term-3.svg"]
  - ["/assets/work/uxw-thumb/copy-1.svg", "/assets/work/uxw-thumb/copy-2.svg", "/assets/work/uxw-thumb/copy-3.svg"]
cover_alt_cycle: 한국어·영어·일본어 말풍선, 간체와 번체 차이를 강조한 용어표와 원어민 검수 표시, 토스트·입력 오류·번역 지침 문서
tldr:
  - "같은 상황이 화면마다 다른 말투로 안내되고, 같은 특전이 언어와 화면마다 다른 이름으로 번역되었습니다. 기준 표기를 확인할 곳도 없었습니다."
  - "국문 UX 라이팅 기준을 정하고, 원어민 검수를 거친 용어표·표현법 표를 바탕으로 LLM이 5개 언어 문구를 작성하는 지침을 만들었습니다."
  - "원어민이 검수한 용어 61개와 문구 패턴 61개를 지침의 필수 조회 대상으로 두었고, 배송지 화면 문자열 74개 감수에서 번역 오류 21건을 찾아 수정했습니다."
---

> 디자인 시스템 구축기 2편. [1편]({{ '/work/makestar-design-system/' | relative_url }})에서는 토큰·컴포넌트와 LLM용 `design.md`의 구조를 다뤘습니다.

## 프로젝트 개요

메이크스타 디자인 시스템 Vol.2의 UX 라이팅·번역 지침입니다. 상품 상세, 주문·배송, 이벤트 응모, 에러 메시지, 푸시까지 화면에 들어가는 문구 전체를 대상으로 하며, 국문과 영어·중국어(간체)·중국어(번체, 대만)·일본어의 5개 언어를 다룹니다. 주 사용자는 모바일로 접속하는 여러 국가의 K-POP 팬입니다.

핵심 산출물은 LLM이 5개 언어 UX 문구를 작성할 때 따르는 지침입니다. 지침은 국문 문체와 컴포넌트별 문구 기준, 각 언어 원어민의 검수를 거친 표준 용어표와 자주 쓰는 표현법 표, 언어별 번역 기준과 출력 형식으로 구성됩니다. 이 글은 국문 기준을 정한 과정(1~4)과 그 기준을 다른 언어와 LLM 번역에 적용한 과정(5~9)을 다룹니다.

## 문제 정의

### 같은 상황, 다른 문구

같은 결제 실패나 품절도 화면마다 다른 말투와 단어로 안내되고 있었습니다. ‘처리가 정상적으로 완료되었습니다’와 ‘담았어요’가 한 서비스 안에 섞여 있으면 사용자는 같은 서비스로 인식하기 어렵습니다. 컴포넌트의 시각 기준은 정해졌지만, 그 안에 들어가는 문구에는 기준이 없었습니다.

### 언어 수만큼 늘어나는 불일치

국문을 정리해도 번역 단계에서 용어가 달라지면 같은 특전이 상품 페이지와 주문서에서 다른 이름으로 표시됩니다. 용어집이 있었지만 두 개의 파일로 나뉘어 있었고, 두 파일에 모두 있는 용어 54개 중 32개가 하나 이상의 언어에서 다르게 번역되어 있었습니다. 어느 쪽이 기준 표기인지 확인할 방법이 없었습니다.

<figure class="wide-figure ds-table ds-col">
  <div class="scroll"><table><colgroup><col style="width:22%"><col style="width:10%"><col style="width:34%"><col style="width:34%"></colgroup><thead><tr><th>국문</th><th>언어</th><th>표준 용어</th><th>표준 용어표(2026)</th></tr></thead><tbody><tr><td>추후공지</td><td>JA</td><td>後日ご案内</td><td>後ほどお知らせ</td></tr><tr><td>기명 사인지</td><td>JA</td><td>宛名入りサイン紙</td><td>記名サイン紙</td></tr><tr><td>호명 영상</td><td>EN</td><td>personalized video message</td><td>A video message</td></tr><tr><td>접지 배송</td><td>EN</td><td>folded shipping</td><td>folded poster</td></tr><tr><td>응모권은 배송되지 않습니다.</td><td>JA</td><td>応募券の実物発送はございません。</td><td>応募券は配送されません。</td></tr></tbody></table></div>
  <figcaption>두 용어표에 모두 있는 용어 54개 중 32개가 하나 이상의 언어에서 다르게 번역되어 있습니다. 띄어쓰기·구두점·대소문자 차이는 제외한 수치입니다.</figcaption>
</figure>

실제 서비스 문자열에서도 같은 문제가 확인되었습니다. 커머스 웹의 언어셋은 32개 영역, 1,446개 키로 관리되는데, 같은 국문 172개가 469개 키에 중복 등록되어 있었고 그중 32개는 키마다 번역이 달랐습니다. 문자열을 화면 단위로 등록하다 보니 이미 번역된 문구가 있는지 확인하지 않고 새 키를 만든 결과입니다.

<figure class="wide-figure ds-table ds-col">
  <div class="scroll"><table><colgroup><col style="width:24%"><col style="width:38%"><col style="width:38%"></colgroup><thead><tr><th>국문</th><th>키 A</th><th>키 B</th></tr></thead><tbody><tr><td>홈으로 이동</td><td>Go Home · ホームへ</td><td>Go to Home · ホームへ移動</td></tr><tr><td>응원글</td><td>Support Messages · 応援メッセージ</td><td>Cheer Posts · 応援コメント</td></tr><tr><td>식별번호</td><td>Order Number</td><td>Identification No</td></tr><tr><td>공지사항</td><td>JA お知らせ</td><td>JA <code>Notice</code> (미번역)</td></tr></tbody></table></div>
  <figcaption>커머스 웹 언어셋에서 같은 국문이 키마다 다르게 번역된 사례. 화면 위치에 따라 같은 기능이 다른 이름으로 표시됩니다.</figcaption>
</figure>

### 문구 작성자의 변화

전사 AX 전환 이후 디자이너가 아닌 구성원도 LLM으로 화면 문구와 번역문을 작성하기 시작했습니다. LLM은 용어집을 조회하지 않으면 매번 새로 번역하고, 한국어 경어 수준도 요청마다 달라집니다. 사람이 읽는 지침과 함께 LLM이 그대로 따를 수 있는 절차가 필요했습니다.

## 솔루션 과정

1~4는 국문 문구 기준을 정한 단계, 5~9는 그 기준을 다른 언어와 LLM 번역에 적용한 단계입니다.

### 1. 보이스 정의와 우선순위

지침의 기준은 한 문장으로 정했습니다. 화면 속 모든 문장을 ‘친근한 존댓말을 쓰는 한 사람’의 목소리로 통일하고, 같은 눈높이를 5개 언어에 맞춘다는 것입니다. 보이스는 화면과 상황에 관계없이 유지하고, 톤은 콘텐츠 유형에 따라 조정합니다.

판단이 충돌할 때의 우선순위는 정확함, 친근함, 재치 순으로 정했습니다. 친근한 표현이 정보를 흐리면 정확한 표현을 택하고, 재치는 앞의 두 기준을 충족할 때만 사용합니다.

### 2. 공공 가이드라인을 참고한 쉬운 말

「디지털 정부서비스 UI/UX 가이드라인」을 참고해, 처음 쓰는 사용자도 바로 이해할 수 있는 쉬운 말이 무엇인지 검토했습니다. 버튼 레이블은 실행될 기능을 예측할 수 있는 동사형으로, 링크 레이블은 이동할 곳을 예측할 수 있게, 오류 메시지는 무엇이 잘못됐는지와 해결 방법을 함께 쓰는 원칙은 메이크스타 디자인 시스템의 컴포넌트 규칙과도 맞았습니다.

문체는 메이크스타의 사용자층에 맞춰 해요체를 기본으로 정했습니다. 어휘 규칙은 과잉 높임 제거(‘확인하시거나’ → ‘확인하거나’), 한자어를 일상어로(‘촬영해 주세요’ → ‘찍어 주세요’), 피동형을 능동형으로, 명사형 종결을 서술형으로(‘업로드 가능합니다’ → ‘올릴 수 있어요’), 중복 수식과 동어 반복 제거입니다. 유행어와 반말, 문장당 2개 이상의 느낌표는 사용하지 않습니다.

### 3. 콘텐츠 유형별 문체와 예외

규칙마다 허용 예외를 함께 정했습니다. 되돌릴 수 없는 결정이나 중요한 경고는 부정형으로 분명하게 쓰고, 한 화면 안에서는 어미를 하나로 통일합니다. 분량은 모바일 한 줄 기준 25자 내외, 문자열당 최대 2문장입니다.

모든 문구에 해요체를 적용하지는 않습니다. 환불, 개인정보, 통관 책임 조항까지 부드럽게 바꾸면 법적 의미가 달라질 수 있어, 콘텐츠 유형별로 문체를 정하고 **법적 문구와 정형 문구는 톤 규칙보다 우선**하도록 했습니다. 요청과 법적 고지가 한 문장에 있으면 문장을 나눠 각각 적용합니다. 예를 들어 ‘신분증을 올려 주세요.’는 해요체로, ‘훼손된 신분증은 통관이 거절될 수 있습니다.’는 합니다체로 씁니다.

<figure class="wide-figure ds-table ds-col">
  <div class="scroll"><table><colgroup><col style="width:26%"><col style="width:26%"><col style="width:48%"></colgroup><thead><tr><th>콘텐츠 유형</th><th>문체</th><th>예시</th></tr></thead><tbody><tr><td>버튼 · 탭 · 라벨</td><td>종결어미 없음 (명사형 / ~하기)</td><td><code>저장하기</code> <code>주소 검색하기</code></td></tr><tr><td>플레이스홀더</td><td>종결어미 없음, 실제 예시 제시</td><td><code>예: 문 앞에 놓아 주세요</code></td></tr><tr><td>인풋 힌트 · 헬프텍스트</td><td><b>해요체</b></td><td>배송지 이름은 35자까지 쓸 수 있어요.</td></tr><tr><td>에러 · 시스템 메시지</td><td><b>해요체 + 해결 행동</b></td><td>전화번호를 다시 확인해 주세요.</td></tr><tr><td>프로모션 · 배너 · 푸시</td><td><b>해요체</b> (짧게, 감탄사 절제)</td><td>지금 예약하면 특전이 함께 와요.</td></tr><tr><td>주문 · 배송 일반 안내</td><td><b>해요체</b></td><td>주소를 바꾸면 배송비가 달라질 수 있어요.</td></tr><tr><td>환불 · 개인정보 · 통관 책임</td><td><b class="x">합니다체 유지</b></td><td>훼손된 신분증은 통관이 거절될 수 있습니다.</td></tr><tr><td>약관 · 법적 고지</td><td><b class="x">합니다체 유지</b></td><td>—</td></tr><tr><td>특전 정형 문구 (표 등재분)</td><td><b class="x">표의 문장 그대로</b></td><td>랜덤으로 제공됩니다.</td></tr></tbody></table></div>
  <figcaption>콘텐츠 유형별 문체. 하단 세 행(법적·정책 문구, 정형 문구)은 톤 규칙보다 우선합니다.</figcaption>
</figure>

### 4. 컴포넌트별 문구 기준

문구 기준은 컴포넌트의 역할과 함께 정리했습니다. 토스트는 핵심 메시지 한 줄, 다이얼로그는 결과와 되돌릴 수 있는지, 입력 오류는 원인보다 해결 방법, 빈 상태는 다음 행동으로 이어지는 버튼을 함께 씁니다. 플레이스홀더는 레이블을 반복하지 않고 해당 필드의 실제 예시를 ‘예: ○○○’ 형식으로 제시합니다.

에러 메시지는 ‘무슨 일이 있었는지 → (왜) → 어떻게 하면 되는지’의 3단 구성을 따릅니다. 원인은 생략할 수 있지만 해결 방법은 생략하지 않습니다. ‘이메일 주소 형식이 맞지 않습니다’는 ‘이메일 주소를 다시 확인해 주세요. @와 뒤 주소(.com 등)가 모두 필요해요’로 바꿉니다.

<details markdown="1" open>
<summary><b>UX 라이팅 지침 일부</b>: 1.5 에러 메시지 3단 공식</summary>

````markdown
## 1.5 에러 메시지 3단 공식

```
무슨 일이 있었는지  →  (왜)  →  어떻게 하면 되는지
```

**"왜"는 생략 가능하지만 "어떻게"는 절대 생략하지 않습니다.**
사용자를 판정하지 말고, 다음 행동을 알려주세요.

| ❌ Before | ✅ After |
|---|---|
| 이메일 주소 형식이 맞지 않습니다. | 이메일 주소를 다시 확인해 주세요. @와 뒤 주소(.com 등)가 모두 필요해요. |
| 유효하지 않은 전화번호 입니다. | 전화번호를 다시 확인해 주세요. 국가 번호가 맞는지도 함께 봐 주세요. |
````

</details>

### 5. 언어별 대응 레지스터 지정

해요체는 한국어의 문법 체계여서 그대로 번역할 수 없습니다. 한국어만 친근하고 다른 언어는 딱딱하면 언어마다 서비스의 인상이 달라지기 때문에, **각 언어에서 같은 눈높이에 해당하는 레지스터**를 지정했습니다. 일본어는 です・ます체에 버튼·레이블은 체언 종결, 영어는 간결한 능동태에 버튼은 Title Case, 안내문은 Sentence case를 사용합니다.

실제로 국문 ‘이런 사진은 안 돼요!’가 영문 ‘Don't!’로 번역되어 정보량과 길이가 모두 맞지 않았던 사례가 있었고, ‘Avoid these!’로 수정했습니다.

<figure class="wide-figure ds-table ds-col">
  <div class="scroll"><table><colgroup><col style="width:18%"><col style="width:24%"><col style="width:58%"></colgroup><thead><tr><th>언어</th><th>대응 레지스터</th><th>세부 규칙</th></tr></thead><tbody><tr><td><b>KO</b> 한국어</td><td>해요체</td><td>합쇼체 ✕ · 반말 ✕</td></tr><tr><td><b>ZH-CN</b> 중국 본토</td><td>본토 커머스 간결체</td><td><code>您</code> 남발 ✕ · 번체 기계 변환 ✕ · 어휘 자체를 현지화 <code>搜索</code></td></tr><tr><td><b>ZH-TW</b> 대만</td><td>대만 현지 관용 표현</td><td>본토 어휘(<code>视频</code> <code>网络</code>) 직역 ✕ · <code>搜尋</code> <code>儲存</code> <code>字元</code></td></tr><tr><td><b>JA</b> 일본</td><td>です・ます체</td><td>버튼·라벨은 체언 종결 (<code>保存する</code> → <code>保存</code>)</td></tr><tr><td><b>EN</b> 영어</td><td>간결한 능동태</td><td>버튼·메뉴 Title Case / 안내문 Sentence case · 팬덤 통용어 사용</td></tr></tbody></table></div>
  <figcaption>언어별 대응 레지스터. 번체는 간체를 기계 변환하지 않고 어휘를 대만 현지 표현으로 바꿉니다.</figcaption>
</figure>

### 6. 원어민 검수를 거친 용어표와 표현법 표

번역 기준을 하나로 정하기 위해 각 언어 원어민에게 용어표와 표현법 표의 검수를 요청했습니다. 특전·이벤트 안내에서 반복되는 용어 61개를 담은 표준 용어표(2026)와, ‘구매자 중 N명을 선정하여’처럼 공지에 반복되는 문구 패턴 61개를 담은 자주 쓰는 표현법 표가 대상입니다. 원어민이 현지 사용자가 실제로 쓰는 표현인지, 문맥에 맞는지를 확인했습니다.

검수를 거친 두 표를 번역의 기준으로 삼았습니다. 기존 운영 용어 151개는 두 표에 없는 항목과 번체(대만) 표기를 보완하는 데 사용합니다. 용어는 이벤트 유형, 특전, 랜덤·수량·구성, 정책·공지 문구 등으로 분류하고, 언어별로 다르게 적용해야 하는 규칙을 용어 옆에 함께 기록했습니다.

간체와 번체는 글자만 바꾸지 않고 별도 언어로 다룹니다. 당첨자는 간체 中选者, 번체 中獎者로 단어 자체가 다르고, 일본어 サイン은 단독으로 쓸 때와 포토카드와 함께 쓸 때(サイン入り)를 구분합니다. ‘_당’처럼 중국어에서 단독으로 의미가 없는 표현은 앨범 1매당(每張專輯), 주문 건당(每個訂單)처럼 문맥에 맞춰 옮깁니다.

<figure class="wide-figure ds-table ds-col">
  <div class="scroll"><table><colgroup><col style="width:17%"><col style="width:22%"><col style="width:21%"><col style="width:21%"><col style="width:19%"></colgroup><thead><tr><th>국문</th><th>English</th><th>中文(简体)</th><th>中文(繁體)</th><th>日本語</th></tr></thead><tbody><tr><td>대면 팬사인회</td><td>Face-to-face Fansign</td><td>线下签名会</td><td>線下簽名會</td><td>対面ファンサイン会</td></tr><tr><td>영상통화 이벤트</td><td>Video Call</td><td><b class="hl">视频通话</b></td><td><b class="hl">視訊通話</b></td><td>ビデオ通話イベント</td></tr><tr><td>1:1 랜선 미니 팬미팅</td><td>1:1 Online Mini Fanmeeting</td><td>1:1 线上迷你粉丝见面会</td><td>1:1 線上迷你粉絲見面會</td><td>1:1 オンラインミニファンミーティング</td></tr><tr><td>온라인 하이터치</td><td>Online Hi-Touch</td><td>线上拍手会</td><td>線上拍手會</td><td>オンラインハイタッチ</td></tr><tr><td>일일점장 이벤트</td><td>ONE-DAY Manager Event</td><td>一日店长</td><td>一日店長</td><td>一日店長イベント</td></tr><tr><td>당첨자 발표</td><td>Winner Announcement</td><td><b class="hl">中选者</b>公布</td><td><b class="hl">中獎者</b>公布</td><td>当選者発表</td></tr><tr><td>응모자 정보</td><td>applicant information</td><td>应募者信息</td><td>應募者資訊</td><td>応募者情報</td></tr><tr><td>주문정보</td><td>order information</td><td>订单信息</td><td>訂單資訊</td><td>注文情報</td></tr><tr><td>연락처</td><td>phone number</td><td>联系方式</td><td>聯絡方式</td><td>電話番号</td></tr><tr><td>접지 배송</td><td>folded shipping</td><td>折叠配送</td><td>折疊配送</td><td>折りたたみ配送</td></tr><tr><td>초도한정</td><td>first edition limited</td><td>初回限定</td><td>初回限定</td><td>初回限定</td></tr><tr><td>현지시간</td><td>local time</td><td>当地时间</td><td>當地時間</td><td>現地時間</td></tr></tbody></table></div>
  <figcaption>운영 용어집 일부. 강조한 칸은 간체와 번체의 어휘가 다른 항목입니다(영상통화 视频通话/視訊通話, 당첨자 中选者/中獎者).</figcaption>
</figure>

### 7. 기계 번역 감수

기계 번역은 초안으로만 사용했습니다. 배송지 입력 화면의 문자열 74개를 5개 언어로 감수한 결과, **문체 교정은 30건, 번역 오류는 21건**이었습니다. 문체보다 정확성이 더 큰 문제였습니다.

‘예:’가 일본어 はい(네)로, ‘배송지 이름’이 중국어 船名(배 이름)으로 바뀌는 동형이의어 오류가 대표적이었습니다. 이름·전화번호 같은 예시값은 각 국가의 실제 형식으로 바꾸고, 일본은 한자 이름과 후리가나, 중국은 통관용 실명처럼 국가마다 필요한 정보가 다른 항목은 레이블부터 다르게 정했습니다.

<figure class="wide-figure ds-table ds-col">
  <div class="scroll"><table><colgroup><col style="width:22%"><col style="width:28%"><col style="width:24%"><col style="width:26%"></colgroup><thead><tr><th>국문</th><th>검수 번역</th><th>기계 번역 (DeepL)</th><th>무엇이 어긋났나</th></tr></thead><tbody><tr><td>배송지 이름</td><td>地址名称 <span class=lg>간체</span></td><td><b class="er">船名</b></td><td>‘배송지’를 <b>배(船)</b>로 읽었습니다</td></tr><tr><td>배송지</td><td>收货地址 <span class=lg>간체</span></td><td><b class="er">寄往</b></td><td>명사 자리에 ‘~로 보냄’이 들어왔습니다</td></tr><tr><td>받는 사람</td><td>收件人(中文实名) <span class=lg>간체</span></td><td><b class="er">至</b></td><td>라벨이 전치사 ‘~에게’가 됐습니다</td></tr><tr><td>예: 우리집</td><td>例）自宅 <span class=lg>일문</span></td><td><b class="er">はい：我が家</b></td><td>‘예:’를 <b>네(はい)</b>로 읽었습니다</td></tr><tr><td>예: 우리집</td><td>例如：我家 <span class=lg>간체</span></td><td><b class="er">举例说明：我的房子</b></td><td>플레이스홀더가 설명문이 됐습니다</td></tr><tr><td>통관번호</td><td>身份证号码 <span class=lg>간체</span></td><td><b class="er">海关清关（ID）编号</b></td><td>현지에서 실제로 쓰는 용어가 아닙니다</td></tr><tr><td>원활한 통관을 위해 여권과 동일한 로마자로…</td><td>为了通关，请务必输入与护照相同的罗马字…<span class=lg>간체</span></td><td><b class="er">您只能用韩语或英语参赛。</b></td><td>다른 행의 문장이 들어왔습니다</td></tr><tr><td>예: 김원영</td><td>例如：张伟 or ZHANG WEI <span class=lg>간체</span></td><td><b class="er">示例：Won-Young Kim</b></td><td>예시 이름을 현지 형식으로 바꾸지 않았습니다</td></tr><tr><td>예: 학동로23길 29</td><td>例如：朝阳区建国路88号 <span class=lg>간체</span></td><td><b class="er">例如：鹤洞路 23 街 29 号</b></td><td>한국 주소를 그대로 음역했습니다</td></tr></tbody></table></div>
  <figcaption>배송지 입력 화면 문자열의 검수 번역과 기계 번역 비교. 동형이의어 오류 외에 다른 행의 문장이 들어오거나 예시값이 현지 형식으로 바뀌지 않은 사례가 있었습니다.</figcaption>
</figure>

오류를 유형별로 분류하자 공통 원인이 확인되었습니다. 용어표에 없는 용어를 작업할 때마다 새로 번역한 것입니다. 기존 용어표는 이벤트·특전 중심이어서 배송, 통관, 입력 폼 용어가 빠져 있었습니다. 개별 오류를 수정하는 데 그치지 않고 배송지, 통관번호, 받는 사람, 저장하기 등 커머스 공통 용어 15종을 용어표 등재 후보로 정리했습니다.

<figure class="wide-figure ds-table ds-col">
  <div class="scroll"><table><colgroup><col style="width:20%"><col style="width:48%"><col style="width:32%"></colgroup><thead><tr><th>유형</th><th>실제 사례</th><th>영향</th></tr></thead><tbody><tr><td>의미 반전 오역</td><td><code>저장하기</code> → <code>节省 / 節省</code> (비용 절약)</td><td>버튼 기능이 통하지 않음</td></tr><tr><td>행 간 값 뒤바뀜</td><td>신분증 <code>앞면</code> 안내에 <code>背面</code>, <code>뒷면</code>에 <code>正面</code></td><td>서류 반려 직결</td></tr><tr><td>간체 · 번체 혼용</td><td>ZH-TW에 <code>编辑</code> <code>身份证</code> / ZH-CN에 <code>請</code> <code>號碼</code></td><td>현지 사용자에게 즉시 눈에 띔</td></tr><tr><td>다른 행 값 복사</td><td><code>받는 사람(후리가나)</code> ZH에 <code>收件人(中文实名)</code></td><td>필드 의미 상실</td></tr><tr><td>드롭다운 기본값 오류</td><td><code>선택</code> ZH-TW에 <code>臺灣</code></td><td>국가가 선택된 것처럼 보임</td></tr><tr><td>숫자 오기</td><td><code>18자리</code> → JA <code>8桁</code></td><td>입력 실패 유발</td></tr><tr><td>문장 누락</td><td>에러 메시지 두 번째 문장(해결 행동)만 미번역</td><td>국문 대비 정보 부족</td></tr><tr><td>동일 국문 중복 등록</td><td><code>통관번호</code> / <code>통관 번호</code>가 별개 키, 번역도 상이</td><td>화면마다 다른 표기 노출</td></tr></tbody></table></div>
  <figcaption>문자열 74개 감수에서 확인한 오류 유형. 신분증 앞면 안내에 背面이 들어간 사례처럼 눈에 잘 띄지 않지만 서류 반려로 이어지는 오류가 다수였습니다.</figcaption>
</figure>

### 8. LLM용 5개 언어 UX 라이팅 지침

1~7의 기준을 LLM이 그대로 적용할 수 있도록 하나의 지침 문서로 정리했습니다. 이 프로젝트의 핵심 산출물입니다. 작성자는 지침을 LLM에 전달하고 국문 원문이나 수정할 문구를 요청하면, LLM이 국문 문체 교정과 5개 언어 번역을 같은 기준으로 수행합니다.

지침의 첫 단계는 원어민이 검수한 표의 조회입니다. 원문을 용어와 문장 단위로 나눈 뒤 표준 용어표, 자주 쓰는 표현법 표 순으로 검색하고, 일치 항목이 있으면 표의 번역문을 그대로 사용합니다. 표에 없는 항목만 새로 번역하며, 반복될 용어는 등재 제안(🆕)으로 표시합니다. LLM이 매번 새로 번역하면서 생기는 표기 차이를 원어민 검수 결과로 고정하는 구조입니다.

출력 형식도 고정했습니다. 요청한 언어가 하나여도 5개 언어를 모두 출력하고, 문자열마다 유지(✅)·문체 교정(✏️)·오류 수정(⚠️)·확인 필요(🔺)·신규 용어(🆕) 상태를 표시합니다. 원문이 중의적이면 임의로 확정하지 않고 가능한 해석별 번역안을 함께 제시합니다. 마지막으로 5개 언어 작성 여부, 표 조회 여부, 문체 혼용, 법적 문구 보존, 변수·태그 일치, 간체·번체 혼용 등 12개 항목을 스스로 점검한 뒤 결과를 제출합니다.

<figure class="wide-figure ds-table ds-col">
  <div class="scroll"><table><colgroup><col style="width:28%"><col style="width:72%"></colgroup><thead><tr><th>구성</th><th>내용</th></tr></thead><tbody><tr><td>국문 해요체 지침</td><td>콘텐츠 유형별 문체, 어미·어휘·분량 규칙, 에러 메시지 3단 구성, 플레이스홀더 규칙</td></tr><tr><td>번역 전 필수 절차</td><td>원어민 검수 용어표 → 표현법 표 조회, 일치 항목은 표의 번역문 그대로 사용, 충돌 시 용어표 우선</td></tr><tr><td>언어별 기준</td><td>대응 레지스터, 번역하지 않는 항목(고유명사·브랜드·변수), 통화·날짜·주소 형식, 자주 발생하는 오류 유형</td></tr><tr><td>출력 형식</td><td>항상 5개 언어 출력, 표에서 가져온 항목·신규 번역·판단 필요 항목 구분, 상태 기호 5종</td></tr><tr><td>자가 점검</td><td>제출 전 12개 항목 확인 (표 조회, 문체 혼용, 법적 문구, 변수·태그, 간체·번체, 원문 폭 등)</td></tr><tr><td>등재 제안</td><td>표에 없어 반복 오류가 생긴 배송·통관·입력 폼 용어 15종</td></tr></tbody></table></div>
  <figcaption>LLM용 5개 언어 UX 라이팅 지침의 구성.</figcaption>
</figure>

<details markdown="1" open>
<summary><b>번역 작업 지침 일부</b>: 용어표 조회를 필수 절차로</summary>

````markdown
### 1. 번역 전 필수 절차 (Non-negotiable)

번역을 시작하기 전에 **반드시** `표준 용어표`와 `자주 쓰는 표현법 표`를
먼저 조회한다. 일치 항목이 있으면 **표의 번역문을 그대로 사용**하고,
자체 번역으로 대체하지 않는다. 표에 없는 항목만 신규 번역한다.

**적용 우선순위** (충돌 시 상위 규칙이 이긴다)

```
표준 용어표
> 자주 쓰는 표현법 표
> 프로젝트 내 기존 번역과의 일관성
> 일반 번역
```

…(2 출력 형식 · 3 톤 & 스타일 · 4 번역하지 않는 항목 ·
   5 로컬라이제이션 · 6 예외 처리 · 7 자가 점검 생략)
````

</details>

<figure class="wide-figure ds-demo ds-col">
  <iframe src="{{ '/assets/work/ds/translate.html' | relative_url }}" title="다국어 문구와 용어집 미리보기" loading="lazy" style="width:100%;height:600px;border:0;display:block"></iframe>
  <figcaption>배송지 입력 화면 문구를 5개 언어로 전환하고 검수 번역과 기계 번역(DeepL)을 비교할 수 있습니다. 운영 용어집 탭에서 용어별 번역 기준을 확인할 수 있습니다. (<a href="{{ '/assets/work/ds/translate.html' | relative_url }}">새 창에서 열기</a>)</figcaption>
</figure>

### 9. 자동화 범위와 검토 범위 구분

LLM 번역을 반복하려면 사람이 모든 결과를 다시 검토하지 않아도 되는 기준이 필요합니다. 이를 위해 자동으로 확정할 수 있는 조건과 사람이 검토해야 하는 조건을 나눈 QA 프로토콜을 설계했습니다. 현재는 설계 단계이며, 다음 단계에서 번역 작업에 적용할 예정입니다.

용어표가 서로 다르게 번역한 항목은 최신 파일을 자동으로 택하지 않고 `TERM_CONFLICT`로 표시해 언어별 승인 표현을 지정하도록 했습니다. 문제 정의에서 확인한 32개 불일치 용어가 이 절차의 첫 대상입니다. 이전 감수에서 발생한 앞면·뒷면 반전, 간체·번체 혼용, 구매자·응모자 역할 혼동 같은 오류는 회귀 테스트 항목으로 등록해 용어표나 지침이 바뀔 때마다 다시 확인합니다.

<figure class="wide-figure ds-table ds-col">
  <div class="scroll"><table><colgroup><col style="width:26%"><col style="width:74%"></colgroup><thead><tr><th>검사</th><th>기준</th></tr></thead><tbody><tr><td>자동 확정 조건 (9개)</td><td>의미·맥락·사용자 역할·수량 관계 일치, 대상 셀에 후보가 하나, 미결 메모 없음, 법적 의미 충돌 없음, 폐기 용어 아님. 하나라도 어긋나면 <code>REVIEW_REQUIRED</code></td></tr><tr><td>보호 요소</td><td>변수(<code>{0}</code> <code>%s</code>), 태그, URL, 주문번호, 줄바꿈의 개수·순서·형태가 원문과 같아야 함</td></tr><tr><td>의미 동등성 (12문항)</td><td>대상 사용자, 해야 할 행동, 필수 여부, 기한, 비용, 수량, 랜덤 여부, 중복 응모, 되돌릴 수 있는지 등 12개 질문에 모든 언어가 같은 답을 내야 함</td></tr><tr><td>UI 길이</td><td>버튼·탭·라벨이 길면 기본안과 축약안을 함께 제시하고, 축약으로 잃은 의미를 기록</td></tr><tr><td>법적·정책 문구</td><td>의무를 권장으로 약화, 책임 주체 변경, 예외 조건 삭제 등 9가지 자동 수정을 금지하고 <code>LEGAL_REVIEW</code>로 전달</td></tr><tr><td>결과 상태</td><td><code>READY</code> · <code>REVIEW_REQUIRED</code> · <code>BLOCKED</code>와 이슈 코드 17종으로 판정 사유를 표시</td></tr></tbody></table></div>
  <figcaption>번역 자동화 QA 프로토콜의 검사 항목(설계안). 자동으로 확정할 수 있는 조건을 먼저 정의하고, 나머지는 사람이 검토하도록 분리했습니다.</figcaption>
</figure>

## 결과

화면 문구는 하나의 보이스와 콘텐츠 유형별 문체로 정리했고, 법적·정형 문구는 톤 규칙의 예외로 분리했습니다. 다국어 문구는 원어민 검수를 거친 용어표와 표현법 표를 기준으로 하며, LLM은 이 표의 조회를 필수 절차로 하는 지침에 따라 5개 언어 문구를 작성합니다. 디자이너나 번역 담당자가 아니어도 지침을 LLM에 전달하면 같은 기준의 결과를 얻을 수 있습니다.

지침은 직군별 적용 기준과 함께 배포했습니다. 디자이너에게는 버튼 폭을 한국어 원문 기준으로 잡고 초과 시 축약안을 함께 제공한다는 기준을, 개발자에게는 변수와 태그를 원문과 같은 개수·순서·형태로 보존한다는 기준을, 법무에는 환불·개인정보·통관 책임 문구를 톤 규칙에서 제외한다는 기준을 전달했습니다. 번역 담당자에게는 신규 번역보다 용어표 조회를 우선한다는 절차를 공유했습니다.

## 정량적 결과

<figure class="wide-figure ds-stats ds-col" aria-label="UX 라이팅·번역 지침의 핵심 지표">
  <div><strong>61</strong><span>원어민 검수 용어</span><small>표준 용어표(2026)</small></div>
  <div><strong>61</strong><span>원어민 검수 문구 패턴</span><small>자주 쓰는 표현법 표</small></div>
  <div><strong>5</strong><span>동시 출력 언어</span><small>KO·EN·ZH-CN·ZH-TW·JA</small></div>
  <div><strong>21</strong><span>번역 오류 수정</span><small>문자열 74개 감수</small></div>
</figure>

## 한계와 다음 단계

- QA 프로토콜은 설계 단계입니다. 번역 작업에 적용하고 `READY`·`REVIEW_REQUIRED` 비율로 자동화 범위를 조정할 계획입니다.
- 표준 용어표(2026)에는 번체 열이 없어 번체는 기존 용어표에 의존합니다. 기존 용어표와의 불일치 32건과 언어셋의 중복 국문 172개를 정리해, 용어표와 서비스 문자열이 같은 기준을 참조하도록 통합해야 합니다. 등재 후보 15종도 승인 절차를 거쳐 반영할 예정입니다.
- 해요체와 합니다체의 혼용 여부는 아직 사람이 확인합니다. 어미 규칙처럼 기계적으로 판정할 수 있는 항목은 자동 검사로 옮길 계획입니다.

<script>
addEventListener('message', e => {
  const h = e.data && e.data.dsHeight;
  if (h) document.querySelectorAll('.ds-demo iframe').forEach(f => { if (f.contentWindow === e.source) f.style.height = h + 'px'; });
});
</script>
