---
layout: project
title: UX writing guidelines an LLM applies across five languages
company: MAKESTAR
period: 2025–2026
role: UX writing and translation guidelines, glossary and phrase table curation
order: 1.5
card_year: "2025~2026"
cover: /assets/work/makestar-ux-writing-cover.png
zoom_cover: true
cover_alt: A five-language standard glossary screen with native-speaker review badges, and part of the required steps in the translation guideline file
description: Using a standard glossary and phrase table reviewed by native speakers of each language, I wrote guidelines so that LLMs produce Korean, English, Chinese (Simplified and Traditional), and Japanese UX copy to the same standard.
tags: ["Global UX writing", "Multilingual service", "Design system"]
tint: blue
# List thumbnail: cycles through three sets — languages → glossary review → copy components (SVG)
thumb_cycle:
  - ["/assets/work/uxw-thumb/lang-1.svg", "/assets/work/uxw-thumb/lang-2.svg", "/assets/work/uxw-thumb/lang-3.svg"]
  - ["/assets/work/uxw-thumb/term-1.svg", "/assets/work/uxw-thumb/term-2.svg", "/assets/work/uxw-thumb/term-3.svg"]
  - ["/assets/work/uxw-thumb/copy-1.svg", "/assets/work/uxw-thumb/copy-2.svg", "/assets/work/uxw-thumb/copy-3.svg"]
cover_alt_cycle: Korean, English, and Japanese speech bubbles; a glossary highlighting Simplified vs. Traditional Chinese differences with a native-review check; a toast, an input error, and the translation guideline file
tldr:
  - "The same situation was explained in a different tone on each screen, and the same perk was translated under different names across languages and screens. There was no place to check the standard wording."
  - "Set the Korean UX writing standard and, based on a glossary and phrase table reviewed by native speakers, wrote guidelines for LLMs to produce copy in five languages."
  - "Made 61 native-reviewed terms and 61 phrase patterns mandatory lookups in the guidelines. A review of 74 shipping address screen strings found and fixed 21 translation errors."
lang: en
ref: makestar-ux-writing
permalink: /en/work/makestar-ux-writing/
---
{% include ai-notice.html %}

> Part 2 of the design system series. [Part 1]({{ '/en/work/makestar-design-system/' | relative_url }}) covered tokens, components, and the structure of `design.md` for LLMs.

## Overview

These are the UX writing and translation guidelines of MAKESTAR Design System Vol.2. They cover all copy that appears on screen, from product details, orders and shipping, and event entries to error messages and push notifications, in five languages: Korean, English, Chinese (Simplified), Chinese (Traditional, Taiwan), and Japanese. The main users are K-POP fans in many countries who access the service on mobile.

The core deliverable is the guideline an LLM follows when writing UX copy in five languages. It consists of the Korean writing style and per-component copy standards, a standard glossary and a common phrase table reviewed by native speakers of each language, and per-language translation standards and an output format. This article covers how the Korean standards were set (1–4) and how those standards were applied to other languages and LLM translation (5–9).

## Problem

### Same situation, different copy

The same payment failure or sold-out state was explained with different tones and words on each screen. When "처리가 정상적으로 완료되었습니다" (Processing has been completed successfully) and "담았어요" (Added!) are mixed within one service, users have difficulty recognizing it as the same service. Visual standards for components had been set, but the copy inside them had no standard.

### Inconsistencies multiplied by the number of languages

Even after the Korean copy is organized, if terms change during translation, the same perk appears under different names on the product page and the order form. A glossary existed, but it was split into two files, and of the 54 terms present in both files, 32 were translated differently in at least one language. There was no way to determine which was the standard wording.

<figure class="wide-figure ds-table ds-col">
  <div class="scroll"><table><colgroup><col style="width:22%"><col style="width:10%"><col style="width:34%"><col style="width:34%"></colgroup><thead><tr><th>Korean</th><th>Language</th><th>Standard term</th><th>Standard glossary (2026)</th></tr></thead><tbody><tr><td>추후공지 (to be announced)</td><td>JA</td><td>後日ご案内</td><td>後ほどお知らせ</td></tr><tr><td>기명 사인지 (personalized signed paper)</td><td>JA</td><td>宛名入りサイン紙</td><td>記名サイン紙</td></tr><tr><td>호명 영상 (name-call video)</td><td>EN</td><td>personalized video message</td><td>A video message</td></tr><tr><td>접지 배송 (folded shipping)</td><td>EN</td><td>folded shipping</td><td>folded poster</td></tr><tr><td>응모권은 배송되지 않습니다. (Entry tickets are not shipped.)</td><td>JA</td><td>応募券の実物発送はございません。</td><td>応募券は配送されません。</td></tr></tbody></table></div>
  <figcaption>Of the 54 terms present in both glossaries, 32 are translated differently in at least one language. The figure excludes differences in spacing, punctuation, and capitalization.</figcaption>
</figure>

The same problem was found in actual service strings. The commerce web language set is managed as 1,446 keys across 32 areas, and 172 identical Korean strings were registered under 469 duplicate keys, 32 of which had different translations per key. This resulted from registering strings screen by screen and creating new keys without checking whether a translation already existed.

<figure class="wide-figure ds-table ds-col">
  <div class="scroll"><table><colgroup><col style="width:24%"><col style="width:38%"><col style="width:38%"></colgroup><thead><tr><th>Korean</th><th>Key A</th><th>Key B</th></tr></thead><tbody><tr><td>홈으로 이동 (go to home)</td><td>Go Home · ホームへ</td><td>Go to Home · ホームへ移動</td></tr><tr><td>응원글 (support messages)</td><td>Support Messages · 応援メッセージ</td><td>Cheer Posts · 応援コメント</td></tr><tr><td>식별번호 (identification number)</td><td>Order Number</td><td>Identification No</td></tr><tr><td>공지사항 (notices)</td><td>JA お知らせ</td><td>JA <code>Notice</code> (untranslated)</td></tr></tbody></table></div>
  <figcaption>Cases in the commerce web language set where the same Korean was translated differently per key. The same feature is shown under different names depending on where it appears.</figcaption>
</figure>

### A change in who writes copy

After the company-wide AX transition, members who are not designers also began writing screen copy and translations with LLMs. Without consulting a glossary, an LLM translates from scratch each time, and its level of Korean politeness also varies from request to request. Alongside guidelines for people, a procedure that LLMs can follow as written was needed.

## Process

Steps 1–4 set the Korean copy standards. Steps 5–9 apply those standards to other languages and LLM translation.

### 1. Defining the voice and priorities

The basis of the guidelines was stated in one sentence: every sentence on screen speaks in the voice of "one person who uses friendly polite speech," and that same register is matched across five languages. The voice stays the same regardless of screen or situation, while the tone is adjusted by content type.

When judgments conflict, the priority is accuracy, friendliness, then wit. If a friendly expression blurs the information, the accurate expression is chosen, and wit is used only when the first two criteria are met.

### 2. Plain language based on public guidelines

With reference to the Korean government's "Digital Government Service UI/UX Guidelines," we reviewed what plain language a first-time user can understand immediately. The principles of button labels as verbs that predict the function to be executed, link labels that predict the destination, and error messages that state both what went wrong and how to fix it were also consistent with the component rules of the MAKESTAR design system.

The haeyo register (polite but friendly) was set as the default style to fit MAKESTAR's user base. The vocabulary rules are: remove excessive honorifics ("확인하시거나" → "확인하거나," dropping the extra honorific), replace Sino-Korean words with everyday words ("촬영해 주세요" → "찍어 주세요," both "please take a photo"), turn passive into active voice, turn noun-form endings into predicate form ("업로드 가능합니다" → "올릴 수 있어요," "upload is possible" → "you can upload"), and remove redundant modifiers and repetition. Slang, casual speech, and more than one exclamation mark per sentence are not used.

### 3. Style and exceptions by content type

Each rule comes with its allowed exceptions. Irreversible decisions and important warnings are written clearly in the negative, and sentence endings are unified within a single screen. Length is about 25 characters for one line on mobile, with a maximum of 2 sentences per string.

The haeyo register is not applied to all copy. Softening refund, privacy, and customs liability clauses could change their legal meaning, so the style was set per content type, and **legal and fixed copy take priority over the tone rules**. When a request and a legal notice share one sentence, the sentence is split and each part follows its own rule. For example, "신분증을 올려 주세요." (Please upload your ID.) is written in the haeyo register, and "훼손된 신분증은 통관이 거절될 수 있습니다." (A damaged ID may be rejected at customs.) in the formal hamnida register.

<figure class="wide-figure ds-table ds-col">
  <div class="scroll"><table><colgroup><col style="width:26%"><col style="width:26%"><col style="width:48%"></colgroup><thead><tr><th>Content type</th><th>Style</th><th>Example</th></tr></thead><tbody><tr><td>Buttons · tabs · labels</td><td>No sentence ending (noun form / verb-noun form)</td><td><code>Save</code> <code>Search address</code></td></tr><tr><td>Placeholders</td><td>No sentence ending, show a real example</td><td><code>e.g., Please leave it at the door</code></td></tr><tr><td>Input hints · help text</td><td><b>Haeyo register</b></td><td>Address names can be up to 35 characters.</td></tr><tr><td>Errors · system messages</td><td><b>Haeyo register + fix action</b></td><td>Please check your phone number again.</td></tr><tr><td>Promotions · banners · push</td><td><b>Haeyo register</b> (short, restrained exclamations)</td><td>Pre-order now and the perk comes with it.</td></tr><tr><td>General order · shipping notices</td><td><b>Haeyo register</b></td><td>Changing the address may change the shipping fee.</td></tr><tr><td>Refunds · privacy · customs liability</td><td><b class="x">Keep the hamnida register</b></td><td>A damaged ID may be rejected at customs.</td></tr><tr><td>Terms · legal notices</td><td><b class="x">Keep the hamnida register</b></td><td>—</td></tr><tr><td>Fixed perk copy (listed in the table)</td><td><b class="x">Exact sentence from the table</b></td><td>Provided at random.</td></tr></tbody></table></div>
  <figcaption>Style by content type. The bottom three rows (legal and policy copy, fixed copy) take priority over the tone rules.</figcaption>
</figure>

### 4. Copy standards by component

Copy standards were organized together with each component's role. A toast carries one line with the key message; a dialog states the result and whether it can be undone; an input error describes how to fix it rather than the cause; and an empty state comes with a button leading to the next action. Placeholders do not repeat the label and instead give a real example for the field in the form "예: ○○○" (e.g., ○○○).

Error messages follow a three-part structure: "what happened → (why) → what to do." The cause may be omitted, but the fix may not. "The email address format is invalid" becomes "Please check your email address again. It needs both an @ and the domain after it (.com, etc.)."

<details markdown="1" open>
<summary><b>Excerpt from the UX writing guidelines</b>: 1.5 The three-part error message formula</summary>

````markdown
## 1.5 The three-part error message formula

```
What happened  →  (Why)  →  What to do
```

**"Why" can be omitted, but "what to do" never is.**
Don't judge the user. Tell them the next step.

| ❌ Before | ✅ After |
|---|---|
| The email address format is invalid. | Please check your email address again. It needs both an @ and the domain after it (.com, etc.). |
| Invalid phone number. | Please check your phone number again. Also make sure the country code is correct. |
````

</details>

### 5. Assigning a matching register per language

The haeyo register is part of Korean grammar and cannot be translated directly. If only Korean is friendly and the other languages are stiff, the impression of the service differs by language, so **the register at the same level in each language** was assigned. Japanese uses the です・ます form with noun endings for buttons and labels; English uses concise active voice, with Title Case for buttons and Sentence case for messages.

In one actual case, the Korean "이런 사진은 안 돼요!" (These photos won't work!) had been translated into English as "Don't!", which matched neither the amount of information nor the length; it was corrected to "Avoid these!".

<figure class="wide-figure ds-table ds-col">
  <div class="scroll"><table><colgroup><col style="width:18%"><col style="width:24%"><col style="width:58%"></colgroup><thead><tr><th>Language</th><th>Matching register</th><th>Detailed rules</th></tr></thead><tbody><tr><td><b>KO</b> Korean</td><td>Haeyo register</td><td>Formal hapsyo register ✕ · casual speech ✕</td></tr><tr><td><b>ZH-CN</b> Mainland China</td><td>Concise mainland commerce style</td><td>Overusing <code>您</code> ✕ · machine conversion from Traditional ✕ · localize the vocabulary itself <code>搜索</code></td></tr><tr><td><b>ZH-TW</b> Taiwan</td><td>Local Taiwanese expressions</td><td>Literal use of mainland vocabulary (<code>视频</code> <code>网络</code>) ✕ · <code>搜尋</code> <code>儲存</code> <code>字元</code></td></tr><tr><td><b>JA</b> Japan</td><td>です・ます form</td><td>Buttons and labels end in a noun (<code>保存する</code> → <code>保存</code>)</td></tr><tr><td><b>EN</b> English</td><td>Concise active voice</td><td>Title Case for buttons and menus / Sentence case for messages · use common fandom terms</td></tr></tbody></table></div>
  <figcaption>Matching register per language. Traditional Chinese is not machine-converted from Simplified; its vocabulary is replaced with local Taiwanese expressions.</figcaption>
</figure>

### 6. A glossary and phrase table reviewed by native speakers

To settle on a single translation standard, native speakers of each language were asked to review the glossary and the phrase table. The subjects were the standard glossary (2026), with 61 terms that recur in perk and event notices, and the common phrase table, with 61 phrase patterns that recur in announcements, such as "구매자 중 N명을 선정하여" (selecting N people among purchasers). The native speakers checked whether each expression is one that local users actually use and whether it fits the context.

The two reviewed tables became the basis for translation. The existing 151 operational terms are used to fill in items missing from the two tables and the Traditional Chinese (Taiwan) wording. Terms are grouped into event types, perks, random/quantity/contents, policy and notice copy, and so on, and rules that must be applied differently in each language are recorded next to each term.

Simplified and Traditional Chinese are treated as separate languages rather than a character swap. "Winner" is 中选者 in Simplified and 中獎者 in Traditional, entirely different words, and the Japanese サイン is distinguished between standalone use and use with a photocard (サイン入り). Expressions such as the Korean suffix "-당" ("per"), which has no standalone meaning in Chinese, are translated to fit the context, as in per album (每張專輯) or per order (每個訂單).

<figure class="wide-figure ds-table ds-col">
  <div class="scroll"><table><colgroup><col style="width:17%"><col style="width:22%"><col style="width:21%"><col style="width:21%"><col style="width:19%"></colgroup><thead><tr><th>Korean</th><th>English</th><th>中文(简体)</th><th>中文(繁體)</th><th>日本語</th></tr></thead><tbody><tr><td>대면 팬사인회</td><td>Face-to-face Fansign</td><td>线下签名会</td><td>線下簽名會</td><td>対面ファンサイン会</td></tr><tr><td>영상통화 이벤트</td><td>Video Call</td><td><b class="hl">视频通话</b></td><td><b class="hl">視訊通話</b></td><td>ビデオ通話イベント</td></tr><tr><td>1:1 랜선 미니 팬미팅</td><td>1:1 Online Mini Fanmeeting</td><td>1:1 线上迷你粉丝见面会</td><td>1:1 線上迷你粉絲見面會</td><td>1:1 オンラインミニファンミーティング</td></tr><tr><td>온라인 하이터치</td><td>Online Hi-Touch</td><td>线上拍手会</td><td>線上拍手會</td><td>オンラインハイタッチ</td></tr><tr><td>일일점장 이벤트</td><td>ONE-DAY Manager Event</td><td>一日店长</td><td>一日店長</td><td>一日店長イベント</td></tr><tr><td>당첨자 발표</td><td>Winner Announcement</td><td><b class="hl">中选者</b>公布</td><td><b class="hl">中獎者</b>公布</td><td>当選者発表</td></tr><tr><td>응모자 정보</td><td>applicant information</td><td>应募者信息</td><td>應募者資訊</td><td>応募者情報</td></tr><tr><td>주문정보</td><td>order information</td><td>订单信息</td><td>訂單資訊</td><td>注文情報</td></tr><tr><td>연락처</td><td>phone number</td><td>联系方式</td><td>聯絡方式</td><td>電話番号</td></tr><tr><td>접지 배송</td><td>folded shipping</td><td>折叠配送</td><td>折疊配送</td><td>折りたたみ配送</td></tr><tr><td>초도한정</td><td>first edition limited</td><td>初回限定</td><td>初回限定</td><td>初回限定</td></tr><tr><td>현지시간</td><td>local time</td><td>当地时间</td><td>當地時間</td><td>現地時間</td></tr></tbody></table></div>
  <figcaption>Part of the operations glossary. Highlighted cells are items where the vocabulary differs between Simplified and Traditional (video call 视频通话/視訊通話, winner 中选者/中獎者).</figcaption>
</figure>

### 7. Reviewing machine translation

Machine translation was used only as a draft. A five-language review of the 74 strings on the shipping address input screen found **30 style corrections and 21 translation errors**. Accuracy was a bigger problem than style.

Typical cases were homonym errors, such as "예:" (e.g.) becoming the Japanese はい ("yes") and "배송지 이름" (address name) becoming the Chinese 船名 ("ship name"). Example values such as names and phone numbers were changed to each country's actual format, and for fields where the required information differs by country, such as kanji names with furigana in Japan and real names for customs in China, the labels themselves were defined differently.

<figure class="wide-figure ds-table ds-col">
  <div class="scroll"><table><colgroup><col style="width:22%"><col style="width:28%"><col style="width:24%"><col style="width:26%"></colgroup><thead><tr><th>Korean</th><th>Reviewed translation</th><th>Machine translation (DeepL)</th><th>What went wrong</th></tr></thead><tbody><tr><td>배송지 이름 (address name)</td><td>地址名称 <span class=lg>Simplified</span></td><td><b class="er">船名</b></td><td>Read "배송지" (shipping address) as <b>ship (船)</b></td></tr><tr><td>배송지 (shipping address)</td><td>收货地址 <span class=lg>Simplified</span></td><td><b class="er">寄往</b></td><td>"Send to" ended up where a noun belongs</td></tr><tr><td>받는 사람 (recipient)</td><td>收件人(中文实名) <span class=lg>Simplified</span></td><td><b class="er">至</b></td><td>The label became the preposition "to"</td></tr><tr><td>예: 우리집 (e.g., Home)</td><td>例）自宅 <span class=lg>Japanese</span></td><td><b class="er">はい：我が家</b></td><td>Read "예:" (e.g.) as <b>yes (はい)</b></td></tr><tr><td>예: 우리집 (e.g., Home)</td><td>例如：我家 <span class=lg>Simplified</span></td><td><b class="er">举例说明：我的房子</b></td><td>The placeholder became an explanatory sentence</td></tr><tr><td>통관번호 (customs ID number)</td><td>身份证号码 <span class=lg>Simplified</span></td><td><b class="er">海关清关（ID）编号</b></td><td>Not the term actually used locally</td></tr><tr><td>원활한 통관을 위해 여권과 동일한 로마자로… (For smooth customs clearance, in the same romanization as your passport…)</td><td>为了通关，请务必输入与护照相同的罗马字…<span class=lg>Simplified</span></td><td><b class="er">您只能用韩语或英语参赛。</b></td><td>A sentence from another row was pulled in</td></tr><tr><td>예: 김원영 (e.g., a Korean name)</td><td>例如：张伟 or ZHANG WEI <span class=lg>Simplified</span></td><td><b class="er">示例：Won-Young Kim</b></td><td>The example name was not changed to a local format</td></tr><tr><td>예: 학동로23길 29 (e.g., a Korean street address)</td><td>例如：朝阳区建国路88号 <span class=lg>Simplified</span></td><td><b class="er">例如：鹤洞路 23 街 29 号</b></td><td>The Korean address was transliterated as is</td></tr></tbody></table></div>
  <figcaption>Reviewed and machine translations of the shipping address input screen strings. Beyond homonym errors, there were cases where a sentence from another row was pulled in or example values were not converted to local formats.</figcaption>
</figure>

Classifying the errors by type revealed a common cause: terms not in the glossary were translated from scratch each time. The existing glossary centered on events and perks, so shipping, customs, and input form terms were missing. Rather than only fixing individual errors, 15 common commerce terms, such as shipping address, customs ID number, recipient, and save, were listed as candidates for the glossary.

<figure class="wide-figure ds-table ds-col">
  <div class="scroll"><table><colgroup><col style="width:20%"><col style="width:48%"><col style="width:32%"></colgroup><thead><tr><th>Type</th><th>Actual case</th><th>Impact</th></tr></thead><tbody><tr><td>Meaning-reversing mistranslation</td><td><code>저장하기</code> (Save) → <code>节省 / 節省</code> (saving money)</td><td>The button's function does not come across</td></tr><tr><td>Values swapped between rows</td><td><code>背面</code> in the ID <code>앞면</code> (front) guidance, <code>正面</code> in <code>뒷면</code> (back)</td><td>Leads directly to rejected documents</td></tr><tr><td>Simplified and Traditional mixed</td><td><code>编辑</code> <code>身份证</code> in ZH-TW / <code>請</code> <code>號碼</code> in ZH-CN</td><td>Immediately noticeable to local users</td></tr><tr><td>Value copied from another row</td><td><code>收件人(中文实名)</code> in ZH for <code>받는 사람(후리가나)</code> (recipient (furigana))</td><td>The field loses its meaning</td></tr><tr><td>Wrong dropdown default</td><td><code>臺灣</code> in ZH-TW for <code>선택</code> (Select)</td><td>Looks as if a country is already selected</td></tr><tr><td>Wrong number</td><td><code>18자리</code> (18 digits) → JA <code>8桁</code></td><td>Causes input failures</td></tr><tr><td>Missing sentence</td><td>Only the second sentence of an error message (the fix action) left untranslated</td><td>Less information than the Korean</td></tr><tr><td>Same Korean registered twice</td><td><code>통관번호</code> / <code>통관 번호</code> (customs ID number) as separate keys, with different translations</td><td>Different wording shown on different screens</td></tr></tbody></table></div>
  <figcaption>Error types found in the review of 74 strings. Many errors, such as 背面 ("back") appearing in the ID front guidance, were hard to notice but led to rejected documents.</figcaption>
</figure>

### 8. Five-language UX writing guidelines for LLMs

The standards from 1–7 were consolidated into one guideline document so that LLMs can apply them as written. This is the core deliverable of the project. The author passes the guideline to an LLM and submits the Korean source text or copy to revise, and the LLM performs Korean style correction and five-language translation to the same standard.

The first step in the guideline is looking up the native-reviewed tables. The source text is split into terms and sentences, which are searched first in the standard glossary and then in the common phrase table; when there is a match, the table's translation is used as is. Only items not in the tables are newly translated, and terms likely to recur are marked as registration proposals (🆕). This structure fixes the wording differences that arise when an LLM translates from scratch each time to the results of the native-speaker review.

The output format is fixed as well. All five languages are output even when only one is requested, and each string is marked with a status: kept (✅), style corrected (✏️), error fixed (⚠️), needs confirmation (🔺), or new term (🆕). If the source is ambiguous, the LLM does not settle on one reading arbitrarily but presents a translation for each possible interpretation. Finally, it checks 12 items on its own before submitting the results, including whether all five languages were written, whether the tables were consulted, mixed styles, preservation of legal copy, matching variables and tags, and mixed Simplified and Traditional Chinese.

<figure class="wide-figure ds-table ds-col">
  <div class="scroll"><table><colgroup><col style="width:28%"><col style="width:72%"></colgroup><thead><tr><th>Section</th><th>Contents</th></tr></thead><tbody><tr><td>Korean haeyo register guidelines</td><td>Style by content type, rules for endings, vocabulary, and length, three-part error messages, placeholder rules</td></tr><tr><td>Required steps before translating</td><td>Look up the native-reviewed glossary → phrase table; use the table's translation as is for matches; the glossary wins on conflict</td></tr><tr><td>Per-language standards</td><td>Matching register, items not to translate (proper nouns, brands, variables), currency, date, and address formats, frequent error types</td></tr><tr><td>Output format</td><td>Always output five languages; distinguish items taken from the tables, new translations, and items needing judgment; 5 status symbols</td></tr><tr><td>Self-check</td><td>12 items checked before submission (table lookup, mixed styles, legal copy, variables and tags, Simplified/Traditional, source width, etc.)</td></tr><tr><td>Registration proposals</td><td>15 shipping, customs, and input form terms that caused repeated errors because they were not in the tables</td></tr></tbody></table></div>
  <figcaption>Structure of the five-language UX writing guidelines for LLMs.</figcaption>
</figure>

<details markdown="1" open>
<summary><b>Excerpt from the translation guidelines</b>: glossary lookup as a required step</summary>

````markdown
### 1. Required steps before translating (Non-negotiable)

Before starting a translation, **always** check the `Standard glossary` and
the `Common phrase table` first. If there's a match, **use the table's
translation as is** and don't replace it with your own. Translate only items
that aren't in the tables.

**Priority** (on conflict, the higher rule wins)

```
Standard glossary
> Common phrase table
> Consistency with existing translations in the project
> General translation
```

…(2 Output format · 3 Tone & style · 4 Items not to translate ·
   5 Localization · 6 Exception handling · 7 Self-check omitted)
````

</details>

<figure class="wide-figure ds-demo ds-col">
  <iframe src="{{ '/assets/work/ds/translate.html' | relative_url }}" title="Preview of multilingual copy and the glossary" loading="lazy" style="width:100%;height:600px;border:0;display:block"></iframe>
  <figcaption>Switch the shipping address input screen copy between five languages and compare the reviewed translation with the machine translation (DeepL). The operations glossary tab shows the translation standard for each term. (<a href="{{ '/assets/work/ds/translate.html' | relative_url }}">Open in a new window</a>)</figcaption>
</figure>

### 9. Separating what is automated from what is reviewed

Repeating LLM translation requires criteria under which people do not have to re-review every result. For this, a QA protocol was designed that separates conditions that can be confirmed automatically from conditions that require human review. It is currently at the design stage and will be applied to translation work in the next phase.

Items that the glossaries translate differently are not resolved by automatically taking the newest file; they are marked `TERM_CONFLICT` so that an approved expression is designated per language. The 32 inconsistent terms identified in the problem definition are the first targets of this procedure. Errors from the earlier review, such as front/back reversal, mixed Simplified and Traditional Chinese, and confusion between the purchaser and applicant roles, are registered as regression test items and rechecked whenever the glossary or guidelines change.

<figure class="wide-figure ds-table ds-col">
  <div class="scroll"><table><colgroup><col style="width:26%"><col style="width:74%"></colgroup><thead><tr><th>Check</th><th>Criteria</th></tr></thead><tbody><tr><td>Automatic confirmation conditions (9)</td><td>Meaning, context, user role, and quantity relationships match; one candidate in the target cell; no open notes; no conflict in legal meaning; not a deprecated term. If any one fails, <code>REVIEW_REQUIRED</code></td></tr><tr><td>Protected elements</td><td>Variables (<code>{0}</code> <code>%s</code>), tags, URLs, order numbers, and line breaks must match the source in count, order, and form</td></tr><tr><td>Semantic equivalence (12 questions)</td><td>All languages must give the same answer to 12 questions, including target user, required action, whether it is mandatory, deadline, cost, quantity, whether it is random, duplicate entries, and whether it can be undone</td></tr><tr><td>UI length</td><td>When buttons, tabs, or labels are long, present a default and a shortened version together, and record the meaning lost by shortening</td></tr><tr><td>Legal and policy copy</td><td>9 kinds of automatic edits are prohibited, such as weakening an obligation into a recommendation, changing the responsible party, or deleting exception conditions; these are passed on as <code>LEGAL_REVIEW</code></td></tr><tr><td>Result status</td><td><code>READY</code> · <code>REVIEW_REQUIRED</code> · <code>BLOCKED</code>, with 17 issue codes indicating the reason for the verdict</td></tr></tbody></table></div>
  <figcaption>Checks in the translation automation QA protocol (draft). Conditions that can be confirmed automatically are defined first, and the rest are separated out for human review.</figcaption>
</figure>

## Results

Screen copy was organized under a single voice and per-content-type styles, and legal and fixed copy were separated out as exceptions to the tone rules. Multilingual copy is based on the native-reviewed glossary and phrase table, and LLMs write copy in five languages following guidelines that make looking up these tables a required step. Even people who are not designers or translators can get results to the same standard by passing the guidelines to an LLM.

The guidelines were distributed with standards for each role. Designers were given the standard of setting button width based on the Korean source and providing a shortened version when it is exceeded; developers, the standard of preserving variables and tags in the same count, order, and form as the source; and the legal team, the standard of excluding refund, privacy, and customs liability copy from the tone rules. Translators were given the procedure of prioritizing glossary lookup over new translation.

## Quantitative results

<figure class="wide-figure ds-stats ds-col" aria-label="Key figures of the UX writing and translation guidelines">
  <div><strong>61</strong><span>Native-reviewed terms</span><small>Standard glossary (2026)</small></div>
  <div><strong>61</strong><span>Native-reviewed phrase patterns</span><small>Common phrase table</small></div>
  <div><strong>5</strong><span>Languages output together</span><small>KO·EN·ZH-CN·ZH-TW·JA</small></div>
  <div><strong>21</strong><span>Translation errors fixed</span><small>Review of 74 strings</small></div>
</figure>

## Limitations and next steps

- The QA protocol is at the design stage. It will be applied to translation work, and the scope of automation will be adjusted based on the ratio of `READY` to `REVIEW_REQUIRED`.
- The standard glossary (2026) has no Traditional Chinese column, so Traditional Chinese relies on the existing glossary. The 32 inconsistencies with the existing glossary and the 172 duplicate Korean strings in the language set need to be resolved so that the glossary and service strings reference the same standard. The 15 registration candidates will also be added after an approval process.
- Mixing of the haeyo and hamnida registers is still checked by people. Items that can be judged mechanically, such as sentence-ending rules, will be moved to automated checks.

<script>
addEventListener('message', e => {
  const h = e.data && e.data.dsHeight;
  if (h) document.querySelectorAll('.ds-demo iframe').forEach(f => { if (f.contentWindow === e.source) f.style.height = h + 'px'; });
});
</script>
