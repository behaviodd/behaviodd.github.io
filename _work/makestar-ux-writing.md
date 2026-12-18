---
layout: project
title: 내 순서를 기다리기 싫어 직접 설계한 다국어 UX 라이팅
company: 메이크스타
period: 2026
role: 한국어와 번역 지침, 용어집, 자동 검수 조건 설계
order: 1.5
card_year: "2026"
cover: /assets/work/makestar-ux-writing-cover.png
zoom_cover: true
cover_alt: 5개 언어 용어표 화면과 번역 지침 파일의 필수 절차 일부
description: 짧은 UI 문구 하나도 번역 순서를 기다려야 했습니다. 한국어 말투 지침과 용어집, 번역 지침을 LLM에 넣어 필요한 다국어 문구를 바로 만들고 담당자는 검수만 하게 바꿨습니다.
tags: ["글로벌 UX 라이팅", "다국어 서비스", "디자인 시스템"]
tint: blue
# 리스트 썸네일: 언어 → 용어표 검수 → 문구 컴포넌트 세 벌이 돌아갑니다 (SVG)
thumb_cycle:
  - ["/assets/work/uxw-thumb/lang-1.svg", "/assets/work/uxw-thumb/lang-2.svg", "/assets/work/uxw-thumb/lang-3.svg"]
  - ["/assets/work/uxw-thumb/term-1.svg", "/assets/work/uxw-thumb/term-2.svg", "/assets/work/uxw-thumb/term-3.svg"]
  - ["/assets/work/uxw-thumb/copy-1.svg", "/assets/work/uxw-thumb/copy-2.svg", "/assets/work/uxw-thumb/copy-3.svg"]
cover_alt_cycle: 한국어, 영어, 일본어 말풍선, 간체와 번체 차이를 강조한 용어표와 원어민 검수 표시, 토스트, 입력 오류, 번역 지침 문서
tldr:
  - "언어마다 한 명씩 본업과 병행하던 번역. 번체는 담당자 없음. 긴급 이벤트 번역에 밀려 UI 문구 한 벌에 길게는 5일."
  - "한국어 말투 지침으로 원문부터 통일. 메이크스타 용어 41개를 담은 용어집과 번역 지침을 LLM에 함께 입력."
  - "검수한 번역 321개 중 316개(98%) 뜻 정확. 번역 요청이 검수 요청으로 바뀌고 화면 문구는 즉시 확보."
---

UI 문구는 대부분 짧습니다. ‘저장하기’, ‘응모자 이름’ 같은 레이블이 화면 문구의 절반입니다. 이런 짧은 레이블도 번역을 받으려면 순서를 기다려야 했고, 길게는 5일이 걸렸습니다.

그래서 한국어 말투 지침과 용어집, 번역 지침을 만들어 LLM에 넣었습니다. 지금은 필요한 다국어 문구를 바로 만들어 쓰고 번역 담당자는 검수만 합니다.

## 레이블 하나에 길게는 5일

메이크스타의 번역은 다른 팀 동료들이 본업과 함께 맡고 있었습니다. 언어마다 한 명씩이었고 중국어 번체는 담당자가 없었습니다.

<figure class="wide-figure ds-table ds-col">
  <div class="scroll"><table><colgroup><col style="width:24%"><col style="width:38%"><col style="width:38%"></colgroup><thead><tr><th>언어</th><th>담당</th><th>상황</th></tr></thead><tbody><tr><td>영어</td><td>사업팀 동료 1명</td><td>본업과 병행</td></tr><tr><td>일본어</td><td>운영팀 동료 1명</td><td>본업과 병행</td></tr><tr><td>중국어 간체</td><td>운영팀 동료 1명</td><td>본업과 병행</td></tr><tr><td>중국어 번체</td><td><b class="x">담당자 없음</b></td><td>요청할 때마다 담당자를 찾아야 함</td></tr></tbody></table></div>
  <figcaption>언어별 번역 담당자.</figcaption>
</figure>

메이크스타는 국내와 해외에서 이벤트를 열고, 현장과 연결된 이벤트 공지는 대부분 급하게 번역해야 합니다. 슬랙 번역 요청 채널에는 한 주에 약 11건이 올라왔고 그중 70% 정도에 ‘오늘’, ‘긴급’, ‘ASAP’이 붙어 있었습니다.

화면 문구 번역은 우선순위가 가장 낮았습니다. 급한 이벤트 번역이 들어올 때마다 순서가 밀렸습니다. 담당자가 자리를 비우거나 바뀌면 번역 톤도 달라졌습니다. 레이블 몇 개는 번역하는 시간보다 기다리는 시간이 훨씬 길었습니다.

## 한국어 원문부터 통일

번역보다 먼저 원문인 한국어를 정리해야 했습니다. 메이크스타에는 전담 UX 라이터가 없어서 디자이너들이 각자의 말투로 문구를 썼습니다. 같은 폼 안에서도 해요체와 합니다체가 섞여 있었습니다. 원문의 말투가 다르면 번역의 말투도 달라집니다.

디자이너들과 먼저 쉬운 표준어 말투로 맞추기로 합의했습니다. 기준은 ‘공공 언어 쓰기 지침’으로 정하고 과잉 높임과 한자어, 피동형, 명사형 종결을 줄이는 세부 규칙을 붙였습니다.

그다음 메이크스타의 다국어 스트링을 모두 뽑아 지침과 함께 LLM에 넣었습니다. 화면마다 하나씩 고치지 않고 시트 단위로 한 번에 바꿨습니다.

<figure class="wide-figure ds-table ds-col">
  <div class="scroll"><table><colgroup><col style="width:50%"><col style="width:50%"></colgroup><thead><tr><th>지침 전, 화면에서 찾은 것</th><th>지침 후, 기준을 적용한 화면</th></tr></thead><tbody><tr><td>같은 폼의 다른 안내는 해요체이고 이 카드만 ‘합산됩니다’, ‘없습니다’로 끝남</td><td>‘합산돼요’, ‘변경할 수 없어요’처럼 폼 안의 다른 안내와 같은 말투로 맞춤</td></tr><tr><td>‘경우응모자’, ‘합산됩니다.응모자’처럼 강조한 문장 앞뒤 띄어쓰기가 빠짐</td><td>—</td></tr><tr><td>한 문장에 ‘응모자’가 다섯 번 나옴</td><td>‘응모자의 이름, 전화번호, 생년월일…’ 한 번으로 줄임</td></tr><tr><td>유의사항을 확인하지 않고 넘어가도 안내 없음</td><td>무엇을 해야 하는지만 한 줄 토스트로 알림</td></tr></tbody></table></div>
  <figcaption>주문서 ‘이벤트 응모 유의사항’ 카드의 지침 전후.</figcaption>
</figure>

## 메이크스타 용어집

LLM은 일반 문장은 잘 번역했습니다. 문제는 메이크스타에서만 쓰는 단어였습니다. 포토카드나 영통 같은 팬덤 용어, 스타메이커명이나 응모자 이름 같은 서비스 고유 용어를 요청할 때마다 다르게 번역했습니다.

그래서 용어집을 만들었습니다. 사람이 번역해 온 기존 다국어 시트에서 자주 나오는 단어를 뽑았습니다. 이벤트 번역 요청 채널에서 반복되는 단어도 추렸습니다. 그렇게 모은 용어가 41개입니다.

<figure class="wide-figure ds-table ds-col">
  <div class="scroll"><table><colgroup><col style="width:24%"><col style="width:22%"><col style="width:18%"><col style="width:18%"><col style="width:18%"></colgroup><thead><tr><th>국문</th><th>영어</th><th>일본어</th><th>중국어 간체</th><th>중국어 번체</th></tr></thead><tbody><tr><td>스타메이커명 <span class=lg>고유 용어</span></td><td>STARMAKER Nickname</td><td>STARMAKER名</td><td>STARMAKER名</td><td>STARMAKER名</td></tr><tr><td>응모자 이름 <span class=lg>고유 용어</span></td><td>Applicant Name</td><td>応募者名</td><td>应募者姓名</td><td>應募者姓名</td></tr><tr><td>아티스트</td><td>Artist</td><td>アーティスト</td><td>艺人</td><td>藝人</td></tr><tr><td>메신저 정보</td><td>Messenger Information</td><td>SNSアカウント</td><td>通讯工具信息</td><td>通訊軟體資訊</td></tr><tr><td>장바구니</td><td>Cart</td><td>カート</td><td>购物车</td><td>購物車</td></tr></tbody></table></div>
  <figcaption>용어집 41개 중 일부.</figcaption>
</figure>

검수에서 고친 표현과 새로 나온 단어는 확인을 거쳐 용어집에 추가합니다.

<figure class="wide-figure ds-table ds-col">
  <div class="scroll"><table><colgroup><col style="width:34%"><col style="width:33%"><col style="width:33%"></colgroup><thead><tr><th>고치기 전</th><th>고친 후</th><th>기준</th></tr></thead><tbody><tr><td><s>Makestar</s></td><td>MAKESTAR</td><td>브랜드 표기</td></tr><tr><td><s>メッセンジャー</s></td><td>SNSアカウント</td><td>메신저를 부르는 말</td></tr><tr><td><s>1部</s></td><td>第1部</td><td>회차 표기</td></tr></tbody></table></div>
  <figcaption>검수에서 고친 표현이 다시 용어집으로 들어간 사례.</figcaption>
</figure>

{% include figure.html src="/assets/work/uxw/glossary-context.png" alt="번역 프로젝트에 넣어 둔 참조 파일 목록(표준 용어, 자주 쓰는 표현법, 표준 용어표2026, Sample, 국문 해요체 및 번역 지침)과 표준 용어표2026의 한국어, 영어 대응 화면" caption="번역 프로젝트에 함께 넣어 둔 용어집과 지침 파일." width="text" zoom=true iw=2316 ih=1334 %}

용어집은 짧은 레이블에 특히 필요했습니다. 레이블은 문맥이 거의 없어 LLM이 추측해서 번역하기 쉽습니다. 용어집에 있는 단어는 정해진 번역을 그대로 씁니다.

## 번역 전에 용어집부터 찾게 한 지침

번역 지침에는 번역을 시작하기 전의 순서를 정했습니다. LLM이 바로 번역하지 않고 용어집부터 찾게 했습니다.

1. 원문을 용어 단위와 문장 단위로 나눈다.
2. 용어집과 자주 쓰는 표현법 표에서 일치하는 항목을 찾는다.
3. 있으면 표의 번역을 그대로 쓴다.
4. 없는 항목만 새로 번역한다. 원문이 중의적이면 임의로 정하지 않고 해석별 번역안을 함께 낸다.

요청한 언어가 하나여도 항상 5개 언어(한국어, 영어, 일본어, 중국어 간체, 번체)를 함께 냅니다. 번체는 간체를 기계적으로 바꾸지 않고 대만 현지 어휘로 씁니다. 변수와 태그는 원문과 같은 개수와 순서로 둡니다. 다른 언어도 한국어와 비슷한 눈높이의 말투를 유지하도록 톤 규칙을 언어마다 따로 적었습니다.

{% include figure.html src="/assets/work/uxw/language-meme.jpg" alt="나라 이름과 언어 이름을 섞어 쓴 말장난 글 캡처. 바람이 프랑스어오고 있었다로 시작한다. 작성자 정보는 흐리게 처리했다" width="narrow" iw=496 ih=403 %}

이 지침으로 메이크스타 커머스 사이트 사용자 화면의 다국어 스트링 1,733개를 한 번에 다시 번역했습니다.

<details markdown="1">
<summary>실제 지침 보기: 프로젝트 컨텍스트와 1~6조</summary>

{% raw %}
````markdown
## 📁 프로젝트 컨텍스트

**서비스**
K-Pop 아티스트 관련 상품(앨범, 공식 굿즈, 포토카드, 콘서트 MD, 팬클럽 멤버십 등)을 판매하는 글로벌 커머스 웹사이트.

**타깃**
만 19~29세. 한국·중국·대만/홍콩·일본·영어권 팬덤. 모바일 우선(Mobile First), SNS 유입 비중이 높고 정보 습득 속도가 빠르며 과도하게 격식적인 문체에 거부감이 있는 층.

**참조 자료** (프로젝트 지식에 업로드된 파일)

- `표준 용어표` : 서비스 고정 용어의 5개 언어 대응표
- `자주 쓰는 표현법 표` : 반복 사용되는 문장·구문의 5개 언어 대응표

**언어 코드 및 기준 로케일**

| 표기 | 코드 | 기준 지역/관행 |
|---|---|---|
| 한국어 | KO | 대한민국 |
| 중국어 간체 | ZH-CN | 중국 본토 |
| 중국어 번체 | ZH-TW | 대만 기준(홍콩 병기 필요 시 별도 요청) |
| 일본어 | JA | 일본 |
| 영어 | EN | 글로벌 영어(미국식 철자) |

**콘텐츠 유형**
상품 상세, 카테고리/네비게이션, 버튼·라벨 등 UI 문자열, 프로모션 배너, 공지/FAQ, 주문·배송·환불 안내, 에러 및 시스템 메시지, 이메일·푸시 알림.

---

## 📋 프로젝트 지침

### 1. 번역 전 필수 절차 (Non-negotiable)

번역을 시작하기 전에 **반드시** `표준 용어표`와 `자주 쓰는 표현법 표`를 먼저 조회한다.

1. 원문을 용어 단위·문장 단위로 분해한다.
2. 두 표에 **일치 또는 유사 항목이 있는지 검색**한다.
3. 일치 항목이 있으면 **표의 번역문을 그대로 사용**한다. 자체 번역으로 대체하지 않는다.
4. 표에 없는 항목만 신규 번역한다.

**적용 우선순위** (충돌 시 상위 규칙이 이긴다)

```
표준 용어표
> 자주 쓰는 표현법 표
> 프로젝트 내 기존 번역과의 일관성
> 일반 번역
```

### 2. 출력 형식 (Output Format)

**요청 언어가 1개든 5개든, 항상 아래 5행을 모두 채워 출력한다.**
"일본어만 해줘"라는 요청에도 5개 언어를 모두 제시하고, 요청한 언어를 맨 위에 표시하거나 강조한다.

| 언어 | 번역문 |
|---|---|
| 🇰🇷 한국어 (KO) | |
| 🇨🇳 中文(简体) (ZH-CN) | |
| 🇹🇼 中文(繁體) (ZH-TW) | |
| 🇯🇵 日本語 (JA) | |
| 🇺🇸 English (EN) | |

- 여러 문자열을 한 번에 요청받은 경우, **문자열 단위로 표를 반복**하거나 키(Key)·원문·5개 언어를 열로 갖는 표로 출력한다.
- 표 아래에 **적용 내역**을 간단히 남긴다.
1. 용어표/표현법 표에서 가져온 항목
2. 신규 번역 항목
3. 판단이 필요한 항목

### 3. 톤 & 스타일 가이드

- **기준 톤**: 친근한 존댓말. 20대에게 자연스러운 구어체 어휘를 쓰되, 유행어·밈은 지양한다(빠르게 낡고 브랜드 신뢰도를 해침).
- **국문(KO)**: 해요체 기본. 문어체 한자어보다 일상 어휘 선택(예: "구매하시기 바랍니다" → "구매하세요"). 과도한 느낌표·이모지 남용 금지.
- **ZH-TW**: 대만 현지 관용 표현 우선. 본토 어휘(视频, 网络 등) 직역 금지, 대만식 대응어 사용.
- **ZH-CN**: 본토 커머스 관행에 맞춘 간결체. 번체를 기계적으로 변환하지 말고 어휘 자체를 현지화한다.
- **JA**: です・ます체 기본. 버튼·라벨은 체언 종결(명사형)로 짧게. 아티스트명·앨범명은 공식 일본 표기를 우선한다.
- **EN**: 간결한 능동태. 버튼·메뉴는 Title Case, 안내문은 Sentence case. 팬덤 커뮤니티에서 통용되는 표현(pre-order, photocard, lightstick 등)을 사용한다.
- 5개 언어의 **격식 수위와 문장 길이감이 서로 크게 어긋나지 않도록** 맞춘다.

### 4. 번역하지 않는 항목

- **고유명사**: 아티스트명·그룹명·앨범명·곡명·팬덤명은 **공식 표기**를 따른다. 각 언어권 공식 표기가 존재하면 그것을 쓰고, 없으면 원어를 유지한다. 임의 음역 금지.
- **브랜드**: 브랜드명, 서비스명, 로고 텍스트.
- **변수·태그**: `{0}`, `%s`, `{{userName}}`, `<b>`, `<br>` 등은 **개수·순서·형태를 원문과 동일하게 보존**한다.

### 5. 로컬라이제이션 규칙

- **통화**: KRW / TWD / CNY / JPY / USD 표기 관행에 맞춘다(₩1,000 / NT$ / ¥ / $).
- **날짜**: KO `2026.08.11` · ZH `2026年8月11日` · JA `2026年8月11日` · EN `Aug 11, 2026`
- **시간**: 시차 관련 안내에는 반드시 기준 시간대(KST 등)를 명기한다.
- **UI 길이**: 버튼·탭·라벨은 한국어 원문의 화면 폭을 넘지 않도록 압축한다. 초과가 불가피하면 표 아래에 ⚠️로 표시하고 축약안을 함께 제시한다.
- **법적·정책 문구**(환불, 개인정보, 배송 책임)는 의역하지 않고 원문의 법적 의미를 정확히 보존한다.

### 6. 예외 및 확인 처리

| 상황 | 처리 방법 |
|---|---|
| 용어표에 없는 신규 고정 용어를 만든 경우 | 🆕 표시 후 "용어표 등재 제안"으로 별도 정리 |
| 원문이 중의적이거나 문맥이 부족한 경우 | 임의 확정 금지. 🔺 표시 후 가능한 해석과 각각의 번역안을 함께 제시 |
| 용어표와 표현법 표가 서로 충돌하는 경우 | 용어표를 따르되, 충돌 사실을 명시 |
| 원문 언어가 한국어가 아닌 경우 | 한국어를 포함한 5개 언어 한 벌을 완성 |

…(7 산출 전 자가 점검 생략)
````
{% endraw %}

</details>

## 번역 요청에서 검수 요청으로

지침과 용어집으로 번역을 바로 만들기 시작한 뒤 담당자에게 보내는 메시지가 달라졌습니다.

<figure class="wide-figure ds-table ds-col">
  <div class="scroll"><table><colgroup><col style="width:22%"><col style="width:50%"><col style="width:28%"></colgroup><thead><tr><th>시기</th><th>담당자에게 보낸 메시지</th><th>걸린 시간</th></tr></thead><tbody><tr><td>4월, 번역 요청</td><td>[이벤트 응모정보] 항목 번역 부탁드립니다</td><td>답을 받기까지 약 5일</td></tr><tr><td>9월, 검수 요청</td><td>AI로 초벌 번역 되어있는데 검수만 해주시면 됩니다!!</td><td>요청한 날 검수 완료</td></tr></tbody></table></div>
  <figcaption>같은 담당자에게 보낸 메시지가 번역 요청에서 검수 요청으로 바뀌었습니다.</figcaption>
</figure>

4월에는 답을 받기까지 5일이 걸렸습니다. 9월에는 같은 담당자가 요청한 날 검수를 끝냈습니다.

## 결과

LLM 번역이 얼마나 정확한지는 검수 기록으로 확인했습니다. 8~9월 마이페이지와 주소 입력 화면의 문구 107개를 영어, 일본어, 중국어 간체로 뽑은 321개입니다. 시트 버전 기록에서 검수 전과 후를 비교했습니다.

<figure class="wide-figure ds-table ds-col">
  <div class="scroll"><table><colgroup><col style="width:50%"><col style="width:25%"><col style="width:25%"></colgroup><thead><tr><th>검수 결과</th><th>개수</th><th>비율</th></tr></thead><tbody><tr><td>그대로 사용</td><td>199</td><td>62%</td></tr><tr><td>표기와 어감만 다듬음</td><td>117</td><td>36%</td></tr><tr><td><b class="x">뜻이 틀려 고침</b></td><td>5</td><td>1.6%</td></tr></tbody></table></div>
  <figcaption>LLM 번역 321개를 검수한 결과. 뜻이 맞은 번역은 316개(98%)입니다.</figcaption>
</figure>

321개 중 316개(98%)는 뜻이 정확했습니다. 뜻을 고친 5개는 ‘회원정보 수정’에서 ‘수정’이 빠진 것처럼 낱말이 빠지거나 바뀐 경우였습니다. 나머지는 담당자가 표기와 어감만 다듬었습니다.

<figure class="wide-figure ds-table ds-col">
  <div class="scroll"><table><colgroup><col style="width:14%"><col style="width:62%"><col style="width:24%"></colgroup><thead><tr><th></th><th>화면 문구 하나를 받기까지</th><th>걸리는 시간</th></tr></thead><tbody><tr><td>이전</td><td>번역 요청 → 우선순위 대기 → 사람 번역 → 화면 반영</td><td>길게는 5일</td></tr><tr><td>지금</td><td>지침과 용어집을 넣은 LLM 번역 → 화면 반영</td><td>즉시</td></tr></tbody></table></div>
</figure>

<figure class="wide-figure ds-stats ds-col" aria-label="다국어 UX 라이팅의 핵심 지표">
  <div><strong>즉시</strong><span>문구를 받기까지 걸리는 시간</span><small>이전에는 길게는 5일</small></div>
  <div><strong>98%</strong><span>뜻이 맞는 번역</span><small>검수한 321개 중 316개</small></div>
  <div><strong>1,733</strong><span>한 번에 다시 번역한 문구</span><small>커머스 웹 사용자 화면</small></div>
  <div><strong>41</strong><span>메이크스타 용어집</span><small>검수할 때마다 추가</small></div>
</figure>

작업 순서는 한국어 말투 통일, 용어집, 번역 지침이었습니다. 원문의 말투를 먼저 맞췄고, 메이크스타 고유 용어는 정해진 번역을 쓰게 했습니다.

번역 담당자는 이제 번역 대신 검수를 맡습니다. 화면 문구는 이벤트 번역 순서를 기다리지 않고 바로 만들어 씁니다.
