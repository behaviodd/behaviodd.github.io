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
description: Even one short piece of UI copy had to wait its turn for translation. This is how I fed a Korean guideline and a glossary to an LLM so we could pull the multilingual copy we need right away.
tags: ["Global UX writing", "Multilingual service", "Design system"]
tint: blue
# List thumbnail: cycles through three sets — languages → glossary review → copy components (SVG)
thumb_cycle:
  - ["/assets/work/uxw-thumb/lang-1.svg", "/assets/work/uxw-thumb/lang-2.svg", "/assets/work/uxw-thumb/lang-3.svg"]
  - ["/assets/work/uxw-thumb/term-1.svg", "/assets/work/uxw-thumb/term-2.svg", "/assets/work/uxw-thumb/term-3.svg"]
  - ["/assets/work/uxw-thumb/copy-1.svg", "/assets/work/uxw-thumb/copy-2.svg", "/assets/work/uxw-thumb/copy-3.svg"]
cover_alt_cycle: Korean, English, and Japanese speech bubbles; a glossary highlighting Simplified vs. Traditional Chinese differences with a native-review check; a toast, an input error, and the translation guideline file
tldr:
  - "Translation done by one person per language on top of their main job. No one for Traditional Chinese. One set of UI copy up to 5 days late, pushed back by urgent event translations."
  - "Korean source unified first with a Korean voice guideline. A 41-term MAKESTAR glossary and a translation guideline fed to the LLM together."
  - "316 of 321 reviewed translations (98%) with the right meaning. Translation requests turned into review requests, screen copy available instantly."
lang: en
ref: makestar-ux-writing
permalink: /en/work/makestar-ux-writing/
---

{% include ai-notice.html %}

Most UI copy is short. Labels like 'Save' and 'Applicant name' make up half a screen. If I spoke five languages, these would take me a few seconds. Sadly my language skills are only so-so. So I waited my turn in the translation queue for one short label. Sometimes for five days.

I didn't want to wait anymore, so I built a way to pull translations myself. I wrote a Korean voice guideline, a glossary, and a translation guideline, and fed them to an LLM. Now I pull the multilingual copy I need on the spot, and the translators only review it.

## Five days for one label

At MAKESTAR, colleagues on other teams handled translation on top of their main jobs. There was one person per language, and no one for Traditional Chinese.

<figure class="wide-figure ds-table ds-col">
  <div class="scroll"><table><colgroup><col style="width:24%"><col style="width:38%"><col style="width:38%"></colgroup><thead><tr><th>Language</th><th>Owner</th><th>Situation</th></tr></thead><tbody><tr><td>English</td><td>1 colleague, business team</td><td>Alongside their main job</td></tr><tr><td>Japanese</td><td>1 colleague, operations team</td><td>Alongside their main job</td></tr><tr><td>Simplified Chinese</td><td>1 colleague, operations team</td><td>Alongside their main job</td></tr><tr><td>Traditional Chinese</td><td><b class="x">No one</b></td><td>Had to find someone first</td></tr></tbody></table></div>
  <figcaption>What it took for one piece of copy to get translated.</figcaption>
</figure>

MAKESTAR runs events in Korea and abroad. Event notices tied to on-site operations are always urgent. The Slack channel for translation requests got about 11 requests a week, and about 70% of them were tagged 'today', 'urgent', or 'ASAP'.

Screen copy stood at the very back of that line. Every urgent event translation pushed it back again. When a translator was out or changed, the tone changed too. For a handful of labels, the waiting took far longer than the translating.

## Korean first

Something needed fixing before translation. The Korean source itself. MAKESTAR had no dedicated UX writer, so each designer wrote copy in their own voice. Polite and formal endings were mixed within a single form, and you could even tell the writer's personality. A messy source makes for messy translations.

First, the designers and I agreed to align everything to standardized, plain language. We took Korea's public-language writing guidelines as the base and added detailed rules for cutting excessive honorifics, Sino-Korean words, passive voice, and noun-ending sentences.

Then I extracted all of MAKESTAR's multilingual strings and fed them to an LLM with the guideline. Work that once meant fixing one screen at a time got done a whole sheet at once.

<figure class="wide-figure ds-table ds-col">
  <div class="scroll"><table><colgroup><col style="width:50%"><col style="width:50%"></colgroup><thead><tr><th>Before the guideline: what we found on screen</th><th>After: the screen with the standard applied</th></tr></thead><tbody><tr><td>Other notes in the same form used the friendly polite style, but this card alone ended in the stiff formal style</td><td>Rewritten in the same voice as the rest of the form</td></tr><tr><td>Spaces missing before and after emphasized sentences, gluing words together</td><td>—</td></tr><tr><td>“Applicant” appeared five times in one sentence</td><td>Cut to once: “the applicant’s name, phone number, date of birth…”</td></tr><tr><td>No message when users skipped the notes without checking them</td><td>A one-line toast that says only what to do</td></tr></tbody></table></div>
  <figcaption>The “Event entry notes” card on the order form, before and after the guideline.</figcaption>
</figure>

## MAKESTAR decides MAKESTAR's words

LLMs translate sentences well. The trouble was words used only at MAKESTAR. Fandom terms like photocard and video call events, and service terms like STARMAKER Nickname and applicant name, came out differently every time I asked.

So I made a glossary. I pulled frequent words from the existing multilingual sheets that people had translated. I also picked out words that kept coming up in the event translation request channel. That came to 41 terms.

<figure class="wide-figure ds-table ds-col">
  <div class="scroll"><table><colgroup><col style="width:24%"><col style="width:22%"><col style="width:18%"><col style="width:18%"><col style="width:18%"></colgroup><thead><tr><th>Korean</th><th>English</th><th>Japanese</th><th>Simplified Chinese</th><th>Traditional Chinese</th></tr></thead><tbody><tr><td>스타메이커명 <span class=lg>service term</span></td><td>STARMAKER Nickname</td><td>STARMAKER名</td><td>STARMAKER名</td><td>STARMAKER名</td></tr><tr><td>응모자 이름 <span class=lg>service term</span></td><td>Applicant Name</td><td>応募者名</td><td>应募者姓名</td><td>應募者姓名</td></tr><tr><td>아티스트</td><td>Artist</td><td>アーティスト</td><td>艺人</td><td>藝人</td></tr><tr><td>메신저 정보</td><td>Messenger Information</td><td>SNSアカウント</td><td>通讯工具信息</td><td>通訊軟體資訊</td></tr><tr><td>장바구니</td><td>Cart</td><td>カート</td><td>购物车</td><td>購物車</td></tr></tbody></table></div>
  <figcaption>Part of the 41-term glossary.</figcaption>
</figure>

The glossary grows with use. When review fixes an expression or a new word shows up, the LLM asks whether to add it to the glossary.

<figure class="wide-figure ds-table ds-col">
  <div class="scroll"><table><colgroup><col style="width:34%"><col style="width:33%"><col style="width:33%"></colgroup><thead><tr><th>Before</th><th>After</th><th>Rule</th></tr></thead><tbody><tr><td><s>Makestar</s></td><td>MAKESTAR</td><td>Brand spelling</td></tr><tr><td><s>メッセンジャー</s></td><td>SNSアカウント</td><td>What to call messengers</td></tr><tr><td><s>1部</s></td><td>第1部</td><td>Session numbering</td></tr></tbody></table></div>
  <figcaption>Expressions fixed in review that went back into the glossary.</figcaption>
</figure>

{% include figure.html src="/assets/work/uxw/glossary-context.png" alt="The reference files in the translation project (standard terms, common expressions, standard glossary 2026, a sample, and the Korean style and translation guideline) next to the Korean and English columns of the 2026 glossary" caption="The glossary and guideline files kept together in the translation project." width="text" zoom=true iw=2316 ih=1334 %}

Short labels gained the most. Labels have almost no context, so an LLM tends to guess. If the word is in the glossary, there is nothing to guess.

## Giving the LLM an order of steps

The heart of the translation guideline is what happens before translating. The LLM doesn't translate right away. It checks the glossary first.

1. Split the source into terms and sentences.
2. Look for matching entries in the glossary and the common expressions table.
3. If there is a match, use the table's translation as is.
4. Translate only what is missing. If the source is ambiguous, don't pick one reading. Give a translation for each reading.

Even when only one language is requested, it always outputs all five (Korean, English, Japanese, Simplified Chinese, and Traditional Chinese). Traditional Chinese is written in local Taiwanese vocabulary, not machine-converted from Simplified. Variables and tags keep the same count and order as the source. I also wrote tone rules for each language so the others stay at the same eye level as the Korean.

{% include figure.html src="/assets/work/uxw/language-meme.jpg" alt="A screenshot of a Korean wordplay post that hides country and language names inside an ordinary story. The author is blurred" width="narrow" iw=496 ih=403 %}

With this guideline I retranslated 1,733 strings on the customer-facing screens of the MAKESTAR commerce site in one go.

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

Once I could pull translations right away with the guideline and glossary, my messages to the translators changed.

<figure class="wide-figure ds-table ds-col">
  <div class="scroll"><table><colgroup><col style="width:22%"><col style="width:50%"><col style="width:28%"></colgroup><thead><tr><th>When</th><th>Message to the translator</th><th>Time taken</th></tr></thead><tbody><tr><td>April, translation request</td><td>Could you translate the [Event entry info] items?</td><td>About 5 days to get a reply</td></tr><tr><td>September, <b>review request</b></td><td>AI already did the first draft, so you just need to review it!!</td><td><b>Reviewed the same day</b></td></tr></tbody></table></div>
  <figcaption>Messages to the same person changed from translation requests to review requests.</figcaption>
</figure>

In April it took five days to get a reply. In September the same person finished the review the day I asked.

## 98% were right as is

I checked how accurate the instant translations were using review records. The sample was 321 translations: 107 strings from the My Page and address input screens in August and September, pulled into English, Japanese, and Simplified Chinese. I compared before and after review in the sheet's version history.

<figure class="wide-figure ds-table ds-col">
  <div class="scroll"><table><colgroup><col style="width:50%"><col style="width:25%"><col style="width:25%"></colgroup><thead><tr><th>Review result</th><th>Count</th><th>Share</th></tr></thead><tbody><tr><td>Used as is</td><td>199</td><td>62%</td></tr><tr><td>Only spelling and nuance polished</td><td>117</td><td>36%</td></tr><tr><td><b class="x">Wrong meaning, fixed</b></td><td>5</td><td>1.6%</td></tr></tbody></table></div>
  <figcaption>Review results for 321 translations the LLM produced on the spot. 316 of them (98%) had the right meaning.</figcaption>
</figure>

316 of the 321 (98%) had the right meaning. The 5 that needed fixing had a word dropped or swapped, like 'Edit member info' losing 'Edit'. For the rest, the translators only polished spelling and nuance.

<figure class="wide-figure ds-table ds-col">
  <div class="scroll"><table><colgroup><col style="width:14%"><col style="width:62%"><col style="width:24%"></colgroup><thead><tr><th></th><th>Getting one piece of screen copy</th><th>Time</th></tr></thead><tbody><tr><td>Before</td><td>Request → wait in line → human translation → on screen</td><td>Up to 5 days</td></tr><tr><td><b>Now</b></td><td>LLM translation with the guideline and glossary → on screen</td><td><b>Instant</b></td></tr></tbody></table></div>
</figure>

<figure class="wide-figure ds-stats ds-col" aria-label="Key numbers for multilingual UX writing">
  <div><strong>Instant</strong><span>Time to get copy</span><small>Up to 5 days before</small></div>
  <div><strong>98%</strong><span>Translations with the right meaning</span><small>316 of 321 reviewed</small></div>
  <div><strong>1,733</strong><span>Strings retranslated at once</span><small>Customer-facing commerce web</small></div>
  <div><strong>41</strong><span>Terms in the MAKESTAR glossary</span><small>Growing with use</small></div>
</figure>

## What stayed with me

**Translation quality starts with the source.** If I hadn't aligned the Korean voice first, the LLM would have translated a messy source into messy translations.

**An LLM does better with an order of steps than with answers.** Telling it to check the glossary first is what stopped it from guessing at short labels.

**People's work changes instead of going away.** The translators went from translating to checking. Screen copy no longer fights urgent event translations for a place in line.
