---
layout: project
title: Multilingual UX writing I designed myself because I was tired of waiting my turn
company: MAKESTAR
period: 2026
role: Korean and translation guidelines, glossary, and automatic review rules
order: 1.5
card_year: "2026"
cover: /assets/work/makestar-ux-writing-cover.png
zoom_cover: true
cover_alt: A five-language standard glossary screen with native-speaker review badges, and part of the required steps in the translation guideline file
description: Even the shortest UI copy had to wait in line for translation. This is the story of a translation workflow that feeds a Korean guideline and a glossary to an LLM, so we get the multilingual copy we need right away.
tags: ["Global UX writing", "Multilingual service", "Design system"]
tint: blue
# List thumbnail: cycles through three sets — languages → glossary review → copy components (SVG)
thumb_cycle:
  - ["/assets/work/uxw-thumb/lang-1.svg", "/assets/work/uxw-thumb/lang-2.svg", "/assets/work/uxw-thumb/lang-3.svg"]
  - ["/assets/work/uxw-thumb/term-1.svg", "/assets/work/uxw-thumb/term-2.svg", "/assets/work/uxw-thumb/term-3.svg"]
  - ["/assets/work/uxw-thumb/copy-1.svg", "/assets/work/uxw-thumb/copy-2.svg", "/assets/work/uxw-thumb/copy-3.svg"]
cover_alt_cycle: Korean, English, and Japanese speech bubbles; a glossary highlighting Simplified vs. Traditional Chinese differences with a native-review check; a toast, an input error, and the translation guideline file
tldr:
  - "Each language was handled by one person alongside their main job, and Traditional Chinese had no one at all. Pushed back by urgent event translations, a single set of short UI copy could take 5 days to arrive."
  - "I first aligned the tone of customer-facing copy with a Korean voice guideline, then built a glossary of MAKESTAR terms and fed it into translation with the guideline."
  - "With the Korean writing guideline, translation tone, and glossary all in place, 98% of the LLM's translations had the right meaning."
lang: en
ref: makestar-ux-writing
permalink: /en/work/makestar-ux-writing/
---

{% include ai-notice.html %}

## Even a few-character label was number 211381239 in the translation queue

UI copy is mostly short labels like 'Save' or 'Applicant name', not sentences. If I spoke five languages, a line like 'Please enter your name correctly.' would take me a few seconds, but sadly my language skills are only so-so. MAKESTAR runs events in Korea and abroad, so event notices and on-site guidance often have to go out in a hurry. On top of that, translation was done by colleagues on other teams alongside their main jobs, so expertise was limited, and when someone was out or left the company, the tone stopped matching.

<figure class="wide-figure ds-table ds-col">
  <div class="scroll"><table><colgroup><col style="width:24%"><col style="width:38%"><col style="width:38%"></colgroup><thead><tr><th>Language</th><th>Owner</th><th>Situation</th></tr></thead><tbody><tr><td>English</td><td>1 colleague, business team</td><td>Alongside their main job</td></tr><tr><td>Japanese</td><td>1 colleague, operations team</td><td>Alongside their main job</td></tr><tr><td>Simplified Chinese</td><td>1 colleague, operations team</td><td>Alongside their main job</td></tr><tr><td>Traditional Chinese</td><td><b class="x">No one</b></td><td>Had to find someone first</td></tr></tbody></table></div>
  <figcaption>What it took for one piece of copy to get translated.</figcaption>
</figure>

The translation request channel on Slack got about 11 requests a week, and about 70% of them were event notices tagged 'today', 'urgent', or 'ASAP'. Screen copy kept getting pushed behind these urgent requests, and one set of UI translations could take five days. A few short labels were enough to hold up the whole job. For labels, the waiting took longer than the translating.

## One guideline for the Korean (source) voice

MAKESTAR had no dedicated UX writer, so each designer wrote UX copy in their own tone. The copy was all over the place, and you could even tell who had written it. So the designers and I agreed to first align everything to standardized, plain language.

I wrote what we agreed on into a Korean guideline. We adopted Korea's public-language writing guidelines as our rules and set detailed standards for cutting excessive honorifics, Sino-Korean words, passive voice, and noun-ending sentences.

Next, I extracted all of MAKESTAR's multilingual copy, fed it to an LLM with the guideline, and polished every piece of Korean copy shown on customer-facing screens. Work that used to mean fixing one screen at a time could now be done a whole sheet at once, thanks to AI.

<figure class="wide-figure ds-table ds-col">
  <div class="scroll"><table><colgroup><col style="width:50%"><col style="width:50%"></colgroup><thead><tr><th>Before the guideline: what we found on screen</th><th>After: the screen with the standard applied</th></tr></thead><tbody><tr><td>Other notes in the same form used the friendly polite style, but this card alone ended in the stiff formal style</td><td>Rewritten in the same voice as the rest of the form</td></tr><tr><td>Spaces missing before and after emphasized sentences, gluing words together</td><td>—</td></tr><tr><td>“Applicant” appeared five times in one sentence</td><td>Cut to once: “the applicant’s name, phone number, date of birth…”</td></tr><tr><td>No message when users skipped the notes without checking them</td><td>A one-line toast that says only what to do</td></tr></tbody></table></div>
  <figcaption>The “Event entry notes” card on the order form, before and after the guideline.</figcaption>
</figure>

## A glossary narrowed down with an LLM that grows with use

The real problem was the other languages. AI translates sentences well, but it translated words used only at MAKESTAR differently every time we asked: fandom terms like photocard and video call events, and service terms like STARMAKER Nickname and applicant name. So I pulled frequently used words from the existing multilingual sheets that people had translated, gathered words that kept repeating in the Slack channel for event translation requests, and built a glossary.

<figure class="wide-figure ds-table ds-col">
  <div class="scroll"><table><colgroup><col style="width:24%"><col style="width:22%"><col style="width:18%"><col style="width:18%"><col style="width:18%"></colgroup><thead><tr><th>Korean</th><th>English</th><th>Japanese</th><th>Simplified Chinese</th><th>Traditional Chinese</th></tr></thead><tbody><tr><td>스타메이커명 <span class=lg>service term</span></td><td>STARMAKER Nickname</td><td>STARMAKER名</td><td>STARMAKER名</td><td>STARMAKER名</td></tr><tr><td>응모자 이름 <span class=lg>service term</span></td><td>Applicant Name</td><td>応募者名</td><td>应募者姓名</td><td>應募者姓名</td></tr><tr><td>아티스트</td><td>Artist</td><td>アーティスト</td><td>艺人</td><td>藝人</td></tr><tr><td>메신저 정보</td><td>Messenger Information</td><td>SNSアカウント</td><td>通讯工具信息</td><td>通訊軟體資訊</td></tr><tr><td>장바구니</td><td>Cart</td><td>カート</td><td>购物车</td><td>購物車</td></tr></tbody></table></div>
  <figcaption>Part of the 41-term glossary.</figcaption>
</figure>

The glossary is not a one-time job. Following the guideline, the LLM asks whether expressions fixed in review and newly appearing words should be added to the glossary.

<figure class="wide-figure ds-table ds-col">
  <div class="scroll"><table><colgroup><col style="width:34%"><col style="width:33%"><col style="width:33%"></colgroup><thead><tr><th>Before</th><th>After</th><th>Rule</th></tr></thead><tbody><tr><td><s>Makestar</s></td><td>MAKESTAR</td><td>Brand spelling</td></tr><tr><td><s>メッセンジャー</s></td><td>SNSアカウント</td><td>What to call messengers</td></tr><tr><td><s>1部</s></td><td>第1部</td><td>Session numbering</td></tr></tbody></table></div>
  <figcaption>Expressions fixed in review that went back into the glossary.</figcaption>
</figure>

{% include figure.html src="/assets/work/uxw/glossary-context.png" alt="The reference files in the translation project (standard terms, common expressions, standard glossary 2026, a sample, and the Korean style and translation guideline) next to the Korean and English columns of the 2026 glossary" caption="The glossary and guideline files kept together in the translation project." width="text" zoom=true iw=2316 ih=1334 %}

As the glossary grew, translations of short labels became especially accurate. Labels have almost no context, so an LLM easily guesses, but if the word is in the glossary, there is nothing to guess.

## Making the LLM check the glossary first

Before any translation starts, the translation guideline has the LLM go through the Korean guideline and the glossary. I wrote it so other languages keep a tone at the same level as the Korean, and with it I boldly replaced all of our multilingual copy in one go. That is 1,733 pieces of copy on the customer-facing screens of the MAKESTAR commerce site.

{% include figure.html src="/assets/work/uxw/language-meme.jpg" alt="A screenshot of a Korean wordplay post that hides country and language names inside an ordinary story. The author is blurred" width="narrow" iw=496 ih=403 %}

The most important part of the guideline is the required steps before translating.

1. Split the source text into terms and sentences.
2. Look for matching entries in the glossary and the common expressions table.
3. If there is a match, use the table's translation as is.
4. Translate only what is not in the tables, and if the source is ambiguous, do not pick one reading; give a translation for each reading.

Even when only one language is requested, the output always includes all five (Korean, English, Japanese, Simplified Chinese, and Traditional Chinese). Traditional Chinese is not machine-converted from Simplified but written in local Taiwanese vocabulary, and variables and tags keep the same count and order as the source. Before submitting, the LLM runs through a self-check list.

<details markdown="1">
<summary><b>See the actual guideline</b>: project context and sections 1–6 (original Korean)</summary>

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

## Translation requests became review requests

Once we could produce translations right away with the guideline and glossary, the messages we sent to the translators changed.

<figure class="wide-figure ds-table ds-col">
  <div class="scroll"><table><colgroup><col style="width:22%"><col style="width:50%"><col style="width:28%"></colgroup><thead><tr><th>When</th><th>Message to the translator</th><th>Time taken</th></tr></thead><tbody><tr><td>April, translation request</td><td>Could you translate the [Event entry info] items?</td><td>About 5 days to get a reply</td></tr><tr><td>September, <b>review request</b></td><td>AI already did the first draft, so you just need to review it!!</td><td><b>Reviewed the same day</b></td></tr></tbody></table></div>
  <figcaption>Messages to the same person changed from translation requests to review requests.</figcaption>
</figure>

I checked how accurate these instant translations were using review records. In the sheet version history, I compared before and after review for 321 translations: 107 pieces of copy from the My Page and address input screens in August and September, translated into English, Japanese, and Simplified Chinese.

<figure class="wide-figure ds-table ds-col">
  <div class="scroll"><table><colgroup><col style="width:50%"><col style="width:25%"><col style="width:25%"></colgroup><thead><tr><th>Review result</th><th>Count</th><th>Share</th></tr></thead><tbody><tr><td>Used as is</td><td>199</td><td>62%</td></tr><tr><td>Only spelling and nuance polished</td><td>117</td><td>36%</td></tr><tr><td><b class="x">Wrong meaning, fixed</b></td><td>5</td><td>1.6%</td></tr></tbody></table></div>
  <figcaption>Review results for 321 translations the LLM produced on the spot. 316 of them (98%) had the right meaning.</figcaption>
</figure>

316 of the 321 (98%) had the right meaning. Only 5 needed a person to fix the meaning, and they were cases where a word was dropped or swapped, like 'Edit member info' losing 'Edit'. Instead of translating from scratch, the translators only polished spelling and nuance and were done.

## Accurate translations on the spot, with no more waiting

Our team can now produce multilingual copy that is 98% accurate on the spot, without waiting for human translation. The translators' job changed from translating to checking, and screen copy no longer competes with urgent event translations for a place in line.

<figure class="wide-figure ds-table ds-col">
  <div class="scroll"><table><colgroup><col style="width:14%"><col style="width:62%"><col style="width:24%"></colgroup><thead><tr><th></th><th>Getting one piece of screen copy</th><th>Time</th></tr></thead><tbody><tr><td>Before</td><td>Request → wait in line → human translation → on screen</td><td>Up to 5 days</td></tr><tr><td><b>Now</b></td><td>LLM translation with the guideline and glossary → on screen</td><td><b>Instant</b></td></tr></tbody></table></div>
</figure>

<figure class="wide-figure ds-stats ds-col" aria-label="Key numbers for multilingual UX writing">
  <div><strong>Instant</strong><span>Time to get copy</span><small>Up to 5 days before</small></div>
  <div><strong>98%</strong><span>Translations with the right meaning</span><small>316 of 321 reviewed</small></div>
  <div><strong>1,733</strong><span>Pieces of copy retranslated at once</span><small>Customer-facing commerce web</small></div>
  <div><strong>41</strong><span>Terms in the MAKESTAR glossary</span><small>Growing with use</small></div>
</figure>
