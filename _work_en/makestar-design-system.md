---
layout: project
title: A design system and UX writing guide shared by makers and LLMs
company: MAKESTAR
period: 2025–2026
role: Design tokens, components, and guidelines (team of 2 designers)
order: 1
card_year: "2025~2026"
cover: /assets/work/makestar-ds-cover.png
zoom_cover: true
cover_alt: The Button page of the MAKESTAR design system guide and the Agent Rules Card in design.md
description: I turned a design system that unifies commerce and admin into a design.md that LLMs can read, so teams outside design and engineering use the same standards when they build screens and copy with AI.
tags: ["UX writing", "Design system"]
tint: blue
# List thumbnail: cycles through three sets — color tokens → states → components (SVG, stays sharp when zoomed)
thumb_cycle:
  - ["/assets/work/ds-thumb/color-1.svg", "/assets/work/ds-thumb/color-2.svg", "/assets/work/ds-thumb/color-3.svg"]
  - ["/assets/work/ds-thumb/state-1.svg", "/assets/work/ds-thumb/state-2.svg", "/assets/work/ds-thumb/state-3.svg"]
  - ["/assets/work/ds-thumb/shape-1.svg", "/assets/work/ds-thumb/shape-2.svg", "/assets/work/ds-thumb/shape-3.svg"]
cover_alt_cycle: Pink, blue, and purple color tokens; default, focused, and disabled button states; chip, input, and card components
frame: /assets/frames/makestar-design-system.jpg
tldr:
  - "Mockups couldn't show what happens after a press, and screens and copy built without a designer looked different on every team."
  - "Built design tokens, components, and usage guidelines (team of 2 designers). Put UX writing and translation guidelines for 5 languages into the same system."
  - "Shipped 60+ semantic tokens and 151 operational terms (5 languages) company-wide through design.md. A review of the shipping address screen found and fixed 21 translation errors."
lang: en
ref: makestar-design-system
permalink: /en/work/makestar-design-system/
---
{% include ai-notice.html %}

## Overview

MAKESTAR Design System Vol.2 brings the commerce pages where users browse and buy products (Consumer) and the admin where operators handle orders and settlements (Internal) under one set of tokens and components. The system runs across the [MAKESTAR official store](https://www.makestar.com/), from the recommendation, event, shopping, and funding pages to the cart and checkout. Two designers at the Design Center built it together. I made the design tokens and UI components, and I wrote and shipped the documentation on when and how to use each component.

The standards we set in the Figma library moved into a web guide I built with an LLM, and into `design.md`, an implementation and review rulebook that both people and LLMs read. Beyond how screens look, the same system holds UX writing guidelines for button labels and messages, and translation guidelines for five languages. Every preview in this article uses the guide's token values directly, so you can click through the screens and check each state yourself.

## Problem

### States a mockup can't answer

When a user taps "Buy Now" or "Enter," what should the screen show while it waits for a response, and should the button still be tappable? Picking a pink button in Figma and placing it didn't answer that. A mockup only shows the button before it's pressed, so whoever built it had to decide on the spot what it looked like under keyboard focus or while a request was processing.

### Two screens with different densities

A user picking and buying a product on their phone needs to find the one next action easily. An operator checking orders scans many rows on a desktop and compares values. The same button needed different amounts of space on the two screens, and opened windows in different ways. To handle both in one system, we first had to decide what stays the same and what gets split.

### The same situation, explained differently on every screen

The same payment failure or sold-out item was described with a different tone and different words on each screen. When "Processing has been completed successfully" and "Added!" sit side by side in one service, it doesn't feel like one product. And MAKESTAR users see the same screens not only in Korean but in English, Chinese (Simplified and Traditional), and Japanese, so the problem multiplies by five. Even with polished Korean copy, if words drift in translation, the same perk goes by different names on the product page and the order form, and there was nowhere to check which one was right.

### Screens built without a designer

As the whole company moved to AX (AI transformation), not just developers but people in other roles started building prototypes themselves with LLMs. If each person described a mockup to an LLM in their own way, colors, spacing, and even the number of buttons could vary from person to person. And when color and spacing values were copied into multiple documents, the documents drifted apart every time a value changed.

## Process

To solve these four problems, I looked for decisions that kept repeating in screens and copy, turned them into standards, and put those standards in a form that people and LLMs read the same way. **Steps 1–5 cover screens, 6–7 cover copy, and 8 makes both usable where no designer is present.**

### 1. Deciding what to share and what to split by surface

First, I laid out the differences between the two screens. We decided to share the cues users rely on to read the current state, and to split only the decisions tied to screen density by surface. The default button height is 48px on customer screens and 40px in internal tools. When an extra choice is needed, mobile defaults to a bottom sheet that opens from below, and desktop defaults to a dialog. Tokens, state colors, one pink CTA per screen, and the blue focus ring are shared as-is, so state reads the same way on any screen.

<figure class="wide-figure ds-demo">
  <iframe src="{{ '/assets/work/ds/surface.html' | relative_url }}" title="Preview comparing the Consumer and Internal surfaces" loading="lazy" style="width:100%;height:760px;border:0;display:block"></iframe>
  <figcaption>A commerce screen and an operations screen built from the same buttons and tokens. Switch surfaces with the buttons at the top, then press "Buy Now" and "Approve Settlement" to compare how the bottom sheet and the dialog open. (<a href="{{ '/assets/work/ds/surface.html' | relative_url }}">Open in a new window</a>)</figcaption>
</figure>

### 2. Naming by purpose, not by color

So nobody has to memorize exact color values when implementing the shared standards, I put each token's purpose in its name. Tokens have three tiers: palette, semantic, and component. Components may only use semantic tokens, whose names carry foreground (`fg`), surface (`bg`), line (`border`), and state. For example, `--token-border-focused` is the border color for an element with focus. The name alone tells you where it goes, and in dark mode the same name maps to a different value.

<figure class="wide-figure">
  <a href="{{ '/assets/work/makestar-token-names.png' | relative_url }}"><img src="{{ '/assets/work/makestar-token-names.png' | relative_url }}" alt="Token naming structure in the MAKESTAR color guide, with foreground, background, and focus border examples" loading="lazy"></a>
  <figcaption>Color token names in the guide include their role. Brand or state is added when needed.</figcaption>
</figure>

### 3. The decisions that repeat after color — shape, depth, motion

Once the color names were set, more values kept coming up again and again: how round the corners should be, whether to add a shadow, how many milliseconds a transition should take. Small differences between mockups go unnoticed one at a time, but they add up until screens look like different products. So I set scales the same way as for color and attached **when to use it** to each step.

I cut radius down to four values and split them **by nesting**. An inner element must always be one step smaller than the one outside it. When a control (8) sits inside a container (12), the two curves fit together naturally. When the inner one is rounder, the corners look misaligned.

<figure class="wide-figure ds-table">
  <div class="scroll"><table><colgroup><col style="width:12%"><col style="width:36%"><col style="width:52%"></colgroup><thead><tr><th>Value</th><th>Where it's used</th><th>Why this value</th></tr></thead><tbody><tr><td><code>4</code></td><td>The smallest elements that hug content, like badges and checkboxes</td><td>They're small, so a bigger curve blurs the shape. They're often nested inside other components</td></tr><tr><td><code>8</code></td><td>Controls people interact with directly, like buttons, inputs, and tooltips</td><td>They're touched, so the corners are softened, but only enough that they aren't mistaken for containers</td></tr><tr><td><code>12</code></td><td>Mid-level containers like dropdowns, info boxes, and segments</td><td><b>One step larger than the controls inside (8)</b> so the nested curves fit</td></tr><tr><td><code>16</code></td><td>Surfaces that cover the screen, like dialogs, toasts, and panels</td><td>A large curve signals "floating" and "look here"</td></tr><tr><td><code>Full</code></td><td>Radios, toggles, avatars, chips</td><td>Handled separately from the scale above</td></tr></tbody></table></div>
  <figcaption>Four radius steps plus full round. One rule — the inside is one step smaller than the outside — solves nesting.</figcaption>
</figure>

**Shadows are the last resort.** I ranked the tools for separating elements as **spacing → surface tone → 1px hairline → shadow**, and shadows are only used when they mean "this surface floats above the plane." There are just two shadow tokens, raised surface (`raised`) and overlay that leaves the plane (`overlay`), and arbitrary blur, offset, or colored shadows are not allowed. So only **layers that briefly appear and close** — dropdowns, tooltips, dialogs, toasts, bottom sheets — get shadows, and static containers like cards and inputs are separated by hairlines. In dark mode, shadows disappear into the dark background, so the same tokens get higher alpha and the surface is lifted one step too.

For motion, I wrote four principles first: **have a purpose, follow real-world physics, don't get in the way of the task, and use the same movement for the same meaning.** On top of that I kept only four easings and four durations. The key is an asymmetry: **`ease-out` for entering, `ease-in` for exiting.** Entering elements appear quickly and settle softly; exiting elements start slowly and leave quickly. When only color or opacity changes, `linear` is enough, and we don't use curves that bounce, stretch, or stop abruptly. The default is `200ms`; the longer the distance and the bigger the element, the longer the duration, and exits are shorter.

<figure class="wide-figure ds-table">
  <div class="scroll"><table><colgroup><col style="width:22%"><col style="width:30%"><col style="width:24%"><col style="width:24%"></colgroup><thead><tr><th>Easing token</th><th>Value</th><th>Duration token</th><th>Value</th></tr></thead><tbody><tr><td><code>Easing/out</code></td><td><code>cubic-bezier(0, 0, 0.2, 1)</code></td><td><code>Duration/fast</code></td><td>100ms</td></tr><tr><td><code>Easing/in</code></td><td><code>cubic-bezier(0.4, 0, 1, 1)</code></td><td><code>Duration/normal</code></td><td><b>200ms · default</b></td></tr><tr><td><code>Easing/in-out</code></td><td><code>cubic-bezier(0.4, 0, 0.2, 1)</code></td><td><code>Duration/moderate</code></td><td>300ms</td></tr><tr><td><code>Easing/linear</code></td><td><code>linear</code></td><td><code>Duration/slow</code></td><td>400ms</td></tr></tbody></table></div>
  <figcaption>Easings and durations live in the Figma variable collection "Motion." Components reference these tokens instead of hardcoding values.</figcaption>
</figure>

**Motion is also an accessibility issue.** Large movements, zooms, and parallax can cause motion sickness for users with vestibular disorders. So for users who turn on `prefers-reduced-motion: reduce`, we swap in a simple opacity transition or an instant change, and flashing is limited to 3 times per second or less. Above all, **motion is never the only way to convey meaning**: there's always a static cue like text, an icon, or color alongside it. The screen has to make sense even when nothing moves.

Waiting screens got the same treatment. So loading indicators wouldn't be picked by taste, I based the choice on **what we know**.

<figure class="wide-figure ds-table">
  <div class="scroll"><table><colgroup><col style="width:24%"><col style="width:20%"><col style="width:56%"></colgroup><thead><tr><th>What we know</th><th>What to use</th><th>Notes</th></tr></thead><tbody><tr><td>The progress</td><td><b>Progress</b></td><td>—</td></tr><tr><td>The layout</td><td><b>Skeleton</b></td><td>Reuses the same layout as the real component (Stack · Grid) so content doesn't jump when loading ends</td></tr><tr><td>Neither</td><td><b>Spinner</b></td><td>Only one per screen. Sizes: inline 16 · content 24 · page 32</td></tr><tr><td>It finishes within 0.3 seconds</td><td><b class="x">Show nothing</b></td><td>—</td></tr></tbody></table></div>
  <figcaption>Loading is decided by conditions, not taste. Skeletons are split into five primitives — text, circle, rectangle, rounded rectangle, and composite — and assembled to match the real layout.</figcaption>
</figure>

### 4. Designing buttons through what happens after the press

With the value system in place, I defined states one by one, starting with the most-used component: the button. When two buttons sit side by side, like "Cancel" and "Enter," only the primary action, "Enter," is filled pink. When you move to it with the keyboard, the pink stays and a blue ring is added outside, so you can see both the most important action and the one about to run. After a request is sent, a progress indicator replaces the label and the button can't be pressed again while processing. That way, review doesn't stop at whether the button matches the mockup's color; it covers what feedback the user gets after sending a request.

<figure class="wide-figure ds-demo">
  <iframe src="{{ '/assets/work/ds/button.html' | relative_url }}" title="Preview of button states and tokens" loading="lazy" style="width:100%;height:520px;border:0;display:block"></iframe>
  <figcaption>Switch Type, Style, Size, and light/dark to compare the button's six states. Click a state cell to see the tokens it uses on the right, and press "Enter" to see the processing state for yourself. (<a href="{{ '/assets/work/ds/button.html' | relative_url }}">Open in a new window</a>)</figcaption>
</figure>

### 5. Separating the visible line from the grab area in admin tables

A button is done after one press, but operations screens still had components people hold and manipulate continuously, like the data table. To change a column's width, an operator has to find the boundary between columns and drag it. So I set the visible line at 3px and the grabbable area at 16px separately. That keeps thick lines out of the table while removing the burden of landing the pointer exactly on a 3px line. For sorting, I treated the pointer hovering over a header and the sort direction of the data (unsorted, ascending, descending) as separate things. Cells are typed by what the user does with them: read text, select a value, type input, or view an image.

<figure class="wide-figure ds-demo">
  <iframe src="{{ '/assets/work/ds/table.html' | relative_url }}" title="Preview of data table column resizing" loading="lazy" style="width:100%;height:440px;border:0;display:block"></iframe>
  <figcaption>Drag a column boundary to change its width, and click a header to change the sort direction. Turn on "Show grab area" to see the 16px area. The data table is still a work in progress. (<a href="{{ '/assets/work/ds/table.html' | relative_url }}">Open in a new window</a>)</figcaption>
</figure>

### 6. Holding button labels and messages to the same standard

Once component states were defined, the copy inside them needed a standard too. Even with the same toast and dialog, "Processing has been completed successfully" and "Added!" feel like completely different products. So I wrote UX writing guidelines based on the Korean government's "Digital Government Service UI/UX Guidelines (2025)" and made the writing standards available right where people check which component to pick. The copy principles those guidelines set per component — button labels as verbs that let you predict what will happen, only one top-emphasis button per screen, link labels that let you predict the destination, and error messages that politely say what went wrong and how to fix it — lined up directly with the MAKESTAR design system's component rules.

On top of that I added MAKESTAR's voice. The guidelines rest on five core values — Clear, Concise, Casual, Respect, and Emotional — and five style rules: the polite-casual haeyo register, active voice, positive phrasing, no excessive honorifics, and unpacking stacked nouns. Each rule comes with allowed exceptions. For example, irreversible decisions and important warnings use clear negative phrasing, and error situations use polite honorifics. Copy is refined in six steps — draft → apply style → weed out → check clarity → check emotion → final review — and finally checked against a 13-item checklist covering the core values, style, and principles.

I organized these standards so they're read together with each component's role. A toast that appears briefly and disappears gets one line with the key message. A dialog that must be read and decided on states the result and whether it can be undone. An input error explains how to fix it rather than why it's wrong. An empty state comes with a button that leads to the next action.

That said, not every line on screen uses the haeyo register. If refund, privacy, and customs liability clauses were softened for the sake of a consistent tone, their legal meaning would blur. So I set a style per content type and **placed legal and fixed copy above the tone rules.** When a request and a legal notice share one sentence, it's split and each part follows its own rule — like "신분증을 올려 **주세요.** 훼손된 신분증은 통관이 거절될 수 **있습니다.**" ("Please upload your ID. A damaged ID may be rejected at customs.").

<figure class="wide-figure ds-table">
  <div class="scroll"><table><colgroup><col style="width:26%"><col style="width:26%"><col style="width:48%"></colgroup><thead><tr><th>Content type</th><th>Style</th><th>Example</th></tr></thead><tbody><tr><td>Buttons · tabs · labels</td><td>No sentence ending (noun / verb-noun form)</td><td><code>Save</code> <code>Search address</code></td></tr><tr><td>Placeholders</td><td>No sentence ending, show a real example</td><td><code>e.g., Please leave it at the door</code></td></tr><tr><td>Input hints · help text</td><td><b>Haeyo register</b></td><td>Address names can be up to 35 characters.</td></tr><tr><td>Errors · system messages</td><td><b>Haeyo register + fix action</b></td><td>Please check your phone number again.</td></tr><tr><td>Promotions · banners · push</td><td><b>Haeyo register</b> (short, restrained exclamations)</td><td>Pre-order now and the perk comes with it.</td></tr><tr><td>General order · shipping notices</td><td><b>Haeyo register</b></td><td>Changing the address may change the shipping fee.</td></tr><tr><td>Refunds · privacy · customs liability</td><td><b class="x">Keep the formal hamnida register</b></td><td>A damaged ID may be rejected at customs.</td></tr><tr><td>Terms · legal notices</td><td><b class="x">Keep the formal hamnida register</b></td><td>—</td></tr><tr><td>Fixed perk copy (listed in the table)</td><td><b class="x">Exact sentence from the table</b></td><td>Provided at random.</td></tr></tbody></table></div>
  <figcaption>Each content type has its own style. The bottom three rows (legal notices and fixed copy) take priority over the tone rules.</figcaption>
</figure>

Error messages got their own formula: **what happened → (why) → what to do**. "Why" can be dropped, but "what to do" never is. "The email address format is invalid" becomes "Please check your email address again. It needs both an @ and the domain after it (.com, etc.)." Instead of passing judgment on the user, the message tells them the next step.

<details markdown="1" open>
<summary><b>Excerpt from the UX writing guidelines</b> — 1.5 The three-part error message formula</summary>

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

<figure class="wide-figure ds-demo">
  <iframe src="{{ '/assets/work/ds/writing.html' | relative_url }}" title="Preview of the UX writing process" loading="lazy" style="width:100%;height:560px;border:0;display:block"></iframe>
  <figcaption>An example of revising copy for a toast, dialog, input error, and empty state through the six-step writing process. The changed copy is highlighted at each step, and the rule applied is shown on the right. (<a href="{{ '/assets/work/ds/writing.html' | relative_url }}">Open in a new window</a>)</figcaption>
</figure>

### 7. Saying the same thing in five languages

MAKESTAR users see the same screens in Korean, English, Chinese (Simplified and Traditional), and Japanese. Even with a standard for Korean copy, if words drift in translation, the same perk ends up with different names on the product page and the order form. So I made translation guidelines part of the design system too.

First, I gathered 151 operational terms that repeat across event and product pages, plus 61 common phrase patterns, into a glossary in five languages: Korean, English, Simplified Chinese, Traditional Chinese (Taiwan), and Japanese. Terms are grouped into common operational terms, event types, perk terms, random/quantity/contents, and policy/notice copy, and rules that apply differently in each language are written next to the term. For example, Simplified and Traditional Chinese aren't just a character swap: "winner" is 中选者 in one and 中獎者 in the other. In Japanese, サイン is handled differently on its own and when paired with a photocard (サイン入り). And the Korean suffix "-당" ("per"), which has no meaning on its own in Chinese, is translated to fit the context, as in per album (每張專輯) or per order (每個訂單).

I set the tone as well. The haeyo register is a Korean-only rule and can't be translated directly, but if Korean is warm and English is stiff, the same service sounds like a different person in each language. So I **assigned each language the register that sits at the same level.** In one real case, the Korean `이런 사진은 안 돼요!` ("These photos won't work!") had been rendered in English as `Don't!`, which matched neither the information nor the length. We changed it to `Avoid these!`.

<figure class="wide-figure ds-table">
  <div class="scroll"><table><colgroup><col style="width:18%"><col style="width:24%"><col style="width:58%"></colgroup><thead><tr><th>Language</th><th>Matching register</th><th>Detailed rules</th></tr></thead><tbody><tr><td><b>KO</b> Korean</td><td>Haeyo register</td><td>Formal hapsyo register ✕ · casual banmal ✕</td></tr><tr><td><b>ZH-CN</b> Mainland China</td><td>Concise mainland commerce style</td><td>Overusing <code>您</code> ✕ · machine conversion between Traditional and Simplified ✕ · localize the vocabulary itself <code>搜索</code></td></tr><tr><td><b>ZH-TW</b> Taiwan</td><td>Local Taiwanese expressions</td><td>Literal use of mainland vocabulary (<code>视频</code> <code>网络</code>) ✕ · <code>搜尋</code> <code>儲存</code> <code>字元</code></td></tr><tr><td><b>JA</b> Japan</td><td>です・ます form</td><td>Buttons and labels end in a noun (<code>保存する</code> → <code>保存</code>)</td></tr><tr><td><b>EN</b> English</td><td>Concise active voice</td><td>Title Case for buttons and menus / Sentence case for messages · use common fandom terms</td></tr></tbody></table></div>
  <figcaption>Instead of translating the haeyo register, I assigned each language a matching register. Traditional Chinese isn't machine-converted from Simplified; the vocabulary itself is replaced with local expressions.</figcaption>
</figure>

<figure class="wide-figure ds-table">
  <div class="scroll"><table><colgroup><col style="width:17%"><col style="width:22%"><col style="width:21%"><col style="width:21%"><col style="width:19%"></colgroup><thead><tr><th>Korean</th><th>English</th><th>中文(简体)</th><th>中文(繁體)</th><th>日本語</th></tr></thead><tbody><tr><td>대면 팬사인회</td><td>Face-to-face Fansign</td><td>线下签名会</td><td>線下簽名會</td><td>対面ファンサイン会</td></tr><tr><td>영상통화 이벤트</td><td>Video Call</td><td><b class="hl">视频通话</b></td><td><b class="hl">視訊通話</b></td><td>ビデオ通話イベント</td></tr><tr><td>1:1 랜선 미니 팬미팅</td><td>1:1 Online Mini Fanmeeting</td><td>1:1 线上迷你粉丝见面会</td><td>1:1 線上迷你粉絲見面會</td><td>1:1 オンラインミニファンミーティング</td></tr><tr><td>온라인 하이터치</td><td>Online Hi-Touch</td><td>线上拍手会</td><td>線上拍手會</td><td>オンラインハイタッチ</td></tr><tr><td>일일점장 이벤트</td><td>ONE-DAY Manager Event</td><td>一日店长</td><td>一日店長</td><td>一日店長イベント</td></tr><tr><td>당첨자 발표</td><td>Winner Announcement</td><td><b class="hl">中选者</b>公布</td><td><b class="hl">中獎者</b>公布</td><td>当選者発表</td></tr><tr><td>응모자 정보</td><td>applicant information</td><td>应募者信息</td><td>應募者資訊</td><td>応募者情報</td></tr><tr><td>주문정보</td><td>order information</td><td>订单信息</td><td>訂單資訊</td><td>注文情報</td></tr><tr><td>연락처</td><td>phone number</td><td>联系方式</td><td>聯絡方式</td><td>電話番号</td></tr><tr><td>접지 배송</td><td>folded shipping</td><td>折叠配送</td><td>折疊配送</td><td>折りたたみ配送</td></tr><tr><td>초도한정</td><td>first edition limited</td><td>初回限定</td><td>初回限定</td><td>初回限定</td></tr><tr><td>현지시간</td><td>local time</td><td>当地时间</td><td>當地時間</td><td>現地時間</td></tr></tbody></table></div>
  <figcaption>Fandom terms and commerce operations terms in one table. The cells highlighted in yellow are where Simplified can't simply be converted: "video call" is 视频通话 on the mainland and 視訊通話 in Taiwan, and "winner" is 中选者 / 中獎者 — entirely different words.</figcaption>
</figure>

Machine translation was used only as a first draft for screen copy. Running the shipping address screen through DeepL produced homonym errors: "예:" (e.g.) became the Japanese はい ("yes"), "호수" (unit number) in the detailed address became the English "lake" (湖), and "배송지 이름" (address name) became the Chinese 船名 ("ship name"). So for each language, we compared the reviewed translation and the machine translation side by side before finalizing. Example values like names and phone numbers were changed to formats people in each country actually use. For fields where the required information differs by country — kanji names with furigana in Japan, real names for customs in China — the labels themselves were defined differently.

When we reviewed the 74 strings on the shipping address screen in five languages, there were **30 style fixes but 21 actual translation errors**. Accuracy turned out to be a bigger problem than tone.

<figure class="wide-figure ds-table">
  <div class="scroll"><table><colgroup><col style="width:22%"><col style="width:28%"><col style="width:24%"><col style="width:26%"></colgroup><thead><tr><th>Korean</th><th>Reviewed translation</th><th>Machine translation (DeepL)</th><th>What went wrong</th></tr></thead><tbody><tr><td>배송지 이름 (address name)</td><td>地址名称 <span class=lg>Simplified</span></td><td><b class="er">船名</b></td><td>Read "배송지" (shipping address) as <b>ship (船)</b></td></tr><tr><td>배송지 (shipping address)</td><td>收货地址 <span class=lg>Simplified</span></td><td><b class="er">寄往</b></td><td>"Send to" ended up where a noun belongs</td></tr><tr><td>받는 사람 (recipient)</td><td>收件人(中文实名) <span class=lg>Simplified</span></td><td><b class="er">至</b></td><td>The label became the preposition "to"</td></tr><tr><td>예: 우리집 (e.g., Home)</td><td>例）自宅 <span class=lg>Japanese</span></td><td><b class="er">はい：我が家</b></td><td>Read "예:" (e.g.) as <b>yes (はい)</b></td></tr><tr><td>예: 우리집 (e.g., Home)</td><td>例如：我家 <span class=lg>Simplified</span></td><td><b class="er">举例说明：我的房子</b></td><td>The placeholder turned into an explanatory sentence</td></tr><tr><td>통관번호 (customs ID number)</td><td>身份证号码 <span class=lg>Simplified</span></td><td><b class="er">海关清关（ID）编号</b></td><td>Not the term actually used locally</td></tr><tr><td>원활한 통관을 위해 여권과 동일한 로마자로… (For smooth customs clearance, in the same romanization as your passport…)</td><td>为了通关，请务必输入与护照相同的罗马字…<span class=lg>Simplified</span></td><td><b class="er">您只能用韩语或英语参赛。</b></td><td>A sentence from another row was pulled in</td></tr><tr><td>예: 김원영 (e.g., a Korean name)</td><td>例如：张伟 or ZHANG WEI <span class=lg>Simplified</span></td><td><b class="er">示例：Won-Young Kim</b></td><td>The example name wasn't changed to a local format</td></tr><tr><td>예: 학동로23길 29 (e.g., a Korean street address)</td><td>例如：朝阳区建国路88号 <span class=lg>Simplified</span></td><td><b class="er">例如：鹤洞路 23 街 29 号</b></td><td>The Korean address was transliterated as is</td></tr></tbody></table></div>
  <figcaption>Results of running the shipping address screen through DeepL. Beyond homonym errors like "배송지 이름" (address name) becoming 船名 ("ship name") and "예:" (e.g.) becoming はい ("yes"), whole sentences from other rows got pulled in, and example values weren't converted to local formats.</figcaption>
</figure>

<figure class="wide-figure ds-table">
  <div class="scroll"><table><colgroup><col style="width:20%"><col style="width:48%"><col style="width:32%"></colgroup><thead><tr><th>Type</th><th>Real example</th><th>Impact</th></tr></thead><tbody><tr><td>Meaning-reversing mistranslation</td><td><code>저장하기</code> (Save) → <code>节省 / 節省</code> (saving money)</td><td>The button's function doesn't come across</td></tr><tr><td>Values swapped between rows</td><td><code>背面</code> on the ID <code>앞면</code> (front) guidance, <code>正面</code> on <code>뒷면</code> (back)</td><td>Leads directly to rejected documents</td></tr><tr><td>Simplified and Traditional mixed</td><td><code>编辑</code> <code>身份证</code> in ZH-TW / <code>請</code> <code>號碼</code> in ZH-CN</td><td>Immediately noticeable to local users</td></tr><tr><td>Value copied from another row</td><td><code>收件人(中文实名)</code> in ZH for <code>받는 사람(후리가나)</code> (recipient (furigana))</td><td>The field loses its meaning</td></tr><tr><td>Wrong dropdown default</td><td><code>臺灣</code> in ZH-TW for <code>선택</code> (Select)</td><td>Looks as if a country is already selected</td></tr><tr><td>Wrong number</td><td><code>18자리</code> (18 digits) → JA <code>8桁</code></td><td>Causes input failures</td></tr><tr><td>Missing sentence</td><td>Only the second sentence of an error message (the fix action) left untranslated</td><td>Less information than the Korean</td></tr><tr><td>Same Korean registered twice</td><td><code>통관번호</code> / <code>통관 번호</code> (customs ID number) as separate keys, with different translations</td><td>Different wording shown on different screens</td></tr></tbody></table></div>
  <figcaption>Results of reviewing 74 strings. Like 背面 ("back") attached to the ID front guidance, many errors were hard to spot but led to rejected documents.</figcaption>
</figure>

Once the types were laid out together, they pointed to one cause: **terms that weren't in the glossary got translated from scratch every time.** So instead of fixing individual errors, I listed 15 shipping, customs, and form UI terms as candidates for the glossary. The existing glossary centered on events and perks, so common commerce terms were missing.

Instead of having people dig through tables every time, translation runs by **handing the whole guideline to an LLM**. Below are the two key sections from that guideline. You could say the guideline comes down to two things: glossary lookup is a **required step before translating (Non-negotiable)**, not a nice-to-have, and the output format always fills in all five languages even when only one is requested.

<details markdown="1" open>
<summary><b>Excerpt from the translation guidelines</b> — glossary lookup as a required step</summary>

````markdown
### 1. Required steps before translating (Non-negotiable)

Before starting a translation, **always** check the `Standard glossary` and
the `Common expressions table` first. If there's a match, **use the table's
translation as is** and don't replace it with your own. Translate only items
that aren't in the tables.

**Priority** (on conflict, the higher rule wins)

```
Standard glossary
> Common expressions table
> Consistency with existing translations in the project
> General translation
```

…(2 Output format · 3 Tone & style · 4 Items not to translate ·
   5 Localization · 6 Exception handling · 7 Self-check omitted)
````

</details>



<figure class="wide-figure ds-demo">
  <iframe src="{{ '/assets/work/ds/translate.html' | relative_url }}" title="Preview of multilingual copy and the glossary" loading="lazy" style="width:100%;height:600px;border:0;display:block"></iframe>
  <figcaption>Switch the shipping address screen's copy between five languages and compare the reviewed translation with the machine translation (DeepL). The "Operations glossary" shows the translation standard set for each term. (<a href="{{ '/assets/work/ds/translate.html' | relative_url }}">Open in a new window</a>)</figcaption>
</figure>

### 8. Giving the LLM rules instead of mockups

Finally, I wrote `design.md` so these decisions could be reused where no designer is present. It's the single entry point that people and LLMs read first. At the very top is an eight-rule Agent Rules Card, and the LLM is set to always load only that. These are rules with no exceptions: don't reimplement, use semantic tokens only, fixed state colors (focus is blue), and no gradients or overrides of package components. The last rule says what to trust when values are unclear, so the token source and component types are the reference, not this document. Every prohibition comes with the alternative to use instead, and I included writing rules like using a specific verb instead of "OK" for button labels. That way, when an implementation that breaks the rules is sent back, how to fix it is answered inside the document.

I also split the role of each document. Actual color and spacing values are checked in Figma and the token source, and the properties the code supports are checked in the component specs and `components.json`. `design.md` keeps only when to choose what, and the criteria for reviewing the result. So when a button's values change, nobody has to cross-check numbers copied into several documents. And once you answer the document's first question — "Is this a screen for users or for operators?" — the default size, information density, and how windows open are all decided along with it.

<figure class="wide-figure ds-demo">
  <iframe src="{{ '/assets/work/ds/designmd.html' | relative_url }}" title="Preview of a design.md review example" loading="lazy" style="width:100%;height:720px;border:0;display:block"></iframe>
  <figcaption>An example comparing the same product card built without rules and built after reading design.md. Click an item on the right to see the code lines and screen areas that broke that rule. (<a href="{{ '/assets/work/ds/designmd.html' | relative_url }}">Open in a new window</a>)</figcaption>
</figure>

Below is only **the top part of `design.md` that the LLM always carries with it**. The other sections (Setup · Components · Recipes · Surfaces · Tokens · Accessibility · Automation) are split out to be opened only for the relevant task. To save context, the document itself tells the reader "don't read the whole document every time."

<details markdown="1" open>
<summary><b>Excerpt from design.md</b> — the always-loaded Agent Rules Card</summary>

````markdown
> ## ⚡ Agent Rules Card — always load only this (other sections only when needed)
>
> 1. **Import, don't reimplement.** UI = a composition of package components.
>    Don't build local components that overlap DS exports.
> 2. **Semantic tokens only.** No direct hex (`#FF4D89`) or palette (`pink-400`).
>    Use utilities for color: `bg-bg-*` / `text-fg-*` / `border-border-*`
> 3. **Fixed state colors.** Focused=Blue · Selected fill=Pink · outline=Blue.
>    Brand1 pink solid is **1 CTA per screen**.
>
> …(4 Dark mode · 5 Prohibited · 6 Radius & icons · 7 Surfaces · 8 SSOT omitted)
````

</details>

## Results

Here's how each of the four problems was answered. The **after-press states** missing from mockups were defined as six states per component. The **two screens with different densities** fit into one system by separating what's shared from what's split by surface. The **words that differed by screen** were tied together with a style per content type and a five-language glossary. And **where no designer is present**, `design.md` provides the standards instead.

`design.md` and the UX writing guidelines didn't stay documents for designers and developers only. They were rolled out company-wide, so people in roles unrelated to design or engineering, like the Business Operations team and the Customer Experience team, now use the same standards when they build screens and copy with LLMs. As the whole company moved to AX, they became the shared standard that keeps each team from ending up with its own design.

Now, even when reviewing a single button, the designer can check the intended state in Figma, the implementer can check how that state behaves in the guide, and the LLM can check the same rules and voice in `design.md` and the writing guidelines. What I left the team isn't only finished buttons and tables, but a way of deciding that lets the next person building a screen give the same answer to the same question. [MAKESTAR Design System Guide](https://makestar-ds-docs.vercel.app/) · [design.md](https://makestar-ds-docs.vercel.app/design.md)

## Quantitative results

<figure class="wide-figure ds-stats" aria-label="Scale and review results of MAKESTAR Design System Vol.2">
  <h4>What we built</h4>
  <div><strong>5</strong><span>Figma foundations</span><small>Color · typography · icons · object styles · layout</small></div>
  <div><strong>28</strong><span>Figma component pages</span><small>Data table and time picker in progress</small></div>
  <div><strong>19</strong><span>Web guide components</span><small>Includes examples for checking states directly</small></div>
  <div><strong>60+</strong><span>Semantic tokens</span><small>10+ color families</small></div>
  <div><strong>151</strong><span>Multilingual operational terms</span><small>61 phrase patterns · 5 languages</small></div>
  <div><strong>183</strong><span>Icons</span><small>1.5px outline</small></div>
  <div><strong>8</strong><span>design.md Agent Rules Card</span><small>Rules the LLM always loads</small></div>
  <div><strong>13</strong><span>UX writing checklist items</span><small>5 core values · 5 style · 3 principles</small></div>
  <h4>What changed</h4>
  <div><strong>74</strong><span>Strings reviewed in five languages</span><small>The entire shipping address screen</small></div>
  <div><strong>21</strong><span>Translation errors found and fixed</span><small>Changed meaning or swapped values</small></div>
  <div><strong>30</strong><span>Style fixes</span><small>Strings with tone rules applied</small></div>
  <div><strong>15</strong><span>Glossary candidates</span><small>Missing shipping, customs, and form UI terms</small></div>
  <figcaption>The top shows the scale of Vol.2; the bottom shows what we actually fixed while reviewing the shipping address screen in five languages.</figcaption>
</figure>

The Figma library holds five foundations and 28 component pages. The web guide I built with an LLM holds 19 components, 60+ semantic tokens, a 31-step type scale, and 183 icons, so anyone can find and use the same values just by reading the docs. `design.md` holds the eight rules the LLM always loads and an implementation checklist. The UX writing guidelines hold 5 core values, 5 style rules, and a 13-item checklist. The translation guidelines hold 151 operational terms and 61 phrase patterns in 5 languages. People and LLMs both review screens and copy against the same items.

I wrote up how I first set up the code library separately in [Building the Design System]({{ '/blog/design-system/' | relative_url }}).

<script>
addEventListener('message', e => {
  const h = e.data && e.data.dsHeight;
  if (h) document.querySelectorAll('.ds-demo iframe').forEach(f => { if (f.contentWindow === e.source) f.style.height = h + 'px'; });
});
</script>
