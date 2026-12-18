---
title: "Emoji Studio"
date: 2026-07-31
layout: post
series_tag: with LLM
card_title: "Emoji Studio"
show_card_description: true
description: A tool that turns one image into a 3D emoji for the same set. I compared three early results with four final ones to set rules for size, lighting, material and brand color, and used it to move our icons to 3D during a product redesign.
cover: /assets/ai-covers/gen-emoji.png
cover_alt: A pink heart balloon, a bouquet and a gift box generated with the same lighting and material
order: 13
kind: lab
card_year: "2026"
tags: ["with LLM", "Prototyping"]
frame: /assets/frames/gen-emoji.jpg
thumb_cycle:
  - ["/assets/images/gen-emoji/icons/party.jpg", "/assets/images/gen-emoji/icons/cake.jpg", "/assets/images/gen-emoji/icons/star.jpg"]
  - ["/assets/images/gen-emoji/icons/cat.jpg", "/assets/images/gen-emoji/icons/headphone.jpg", "/assets/images/gen-emoji/icons/takeoutcoffee.jpg"]
  - ["/assets/images/gen-emoji/icons/ticket.jpg", "/assets/images/gen-emoji/icons/lock.jpg", "/assets/images/gen-emoji/icons/weather-sun.jpg"]
lang: en
ref: gen-emoji
permalink: /en/blog/gen-emoji/
---
{% include ai-notice.html %}

> Vibe coding series, part 5 of 7

Give it an image or a keyword, and it makes a 3D emoji you can add to an existing set. The goal was to keep making many emoji in the same style, more than making one emoji well. [Emoji Studio generator](https://gen-emoji-tawny.vercel.app/#generator)

## Why I built it

I put the first smiley, hamburger and headset I generated side by side. The smiley had a wide bright area at the top left of its yellow surface, and the hamburger showed every bump of the sesame seeds and patty. The headset had a long gloss along its pink band. Each one clearly showed what it was, but at the same size, their padding, light direction and amount of detail differed. They were hard to use as one set.

![Early results. Comparing the padding and surface gloss of a yellow smiley, a hamburger and a pink headset](/assets/images/gen-emoji/initial.webp)

The same prompt gives different lighting and saturation every time. If lighting and material have to be described again for every new icon, a person keeps doing the work of matching the style. So I decided to make a reference image produce an emoji that fits the existing set. The style rules live in the tool, and the user only chooses what to make.

## How it works

The main input is an image. Even complex images such as photos, characters and flat emoji are simplified into a 3D icon. Without a photo, it works from a keyword. It finds labeled references that match the keyword and passes them on as style examples, and the user can remove those examples on screen. MAKESTAR's brand color is included by default, and you choose "Exclude accent color" only when you want to keep the original colors.

![Emoji Studio generation screen. Image upload, optional keywords, three removable style references, the exclude-accent-color option, and the rendering standard version shown at the top](/assets/images/gen-emoji/hero.jpg)

## Where I used it

At work, I used this tool to switch our icons to 3D during a product redesign. Icons made separately had to look like one set.

<figure class="fig icon-grid">
<div class="icon-grid-items">
  <img src="/assets/images/gen-emoji/icons/party.jpg" alt="" width="240" height="240" loading="lazy" decoding="async">
  <img src="/assets/images/gen-emoji/icons/cake.jpg" alt="" width="240" height="240" loading="lazy" decoding="async">
  <img src="/assets/images/gen-emoji/icons/cat.jpg" alt="" width="240" height="240" loading="lazy" decoding="async">
  <img src="/assets/images/gen-emoji/icons/heartbubble.jpg" alt="" width="240" height="240" loading="lazy" decoding="async">
  <img src="/assets/images/gen-emoji/icons/headphone.jpg" alt="" width="240" height="240" loading="lazy" decoding="async">
  <img src="/assets/images/gen-emoji/icons/takeoutcoffee.jpg" alt="" width="240" height="240" loading="lazy" decoding="async">
  <img src="/assets/images/gen-emoji/icons/star.jpg" alt="" width="240" height="240" loading="lazy" decoding="async">
  <img src="/assets/images/gen-emoji/icons/ticket.jpg" alt="" width="240" height="240" loading="lazy" decoding="async">
  <img src="/assets/images/gen-emoji/icons/lock.jpg" alt="" width="240" height="240" loading="lazy" decoding="async">
  <img src="/assets/images/gen-emoji/icons/weather-sun.jpg" alt="" width="240" height="240" loading="lazy" decoding="async">
  <img src="/assets/images/gen-emoji/icons/alert.jpg" alt="" width="240" height="240" loading="lazy" decoding="async">
  <img src="/assets/images/gen-emoji/icons/thumbs-up.jpg" alt="" width="240" height="240" loading="lazy" decoding="async">
</div>
<figcaption>Twelve of the icons I made with this tool and actually used. The subjects differ, from events, food and animals to emotions, weather and status, but the light direction, material and level of simplification are the same.</figcaption>
</figure>

<div class="shots">
  <img src="/assets/images/gen-emoji/product-signup-complete.jpg" alt="Sign-up complete screen. A 3D icon of a pink-and-white striped party popper bursting with confetti" style="height:360px;border:1px solid #e5e7eb;border-radius:8px;" loading="lazy">
  <img src="/assets/images/gen-emoji/product-error.jpg" alt="Temporary error screen. A 3D icon of a white exclamation mark in a pink circle" style="height:360px;border:1px solid #e5e7eb;border-radius:8px;" loading="lazy">
  <img src="/assets/images/gen-emoji/product-password-changed.jpg" alt="Password changed screen. A 3D padlock icon with a yellow body and a pink band" style="height:360px;border:1px solid #e5e7eb;border-radius:8px;" loading="lazy">
</div>

*The sign-up complete, error and password changed screens of the redesigned product. All three icons share the light direction and material, and have MAKESTAR pink on at least one surface.*

## Feedback after sharing it internally

I shared the MVP in the company design center channel, with how to get an API key and how to use it. I expected it to be used to make icons that fit the set from reference images. The feedback included inputs I had not tried.

- Someone on a product squad tried a low-resolution reference photo and told me photos like that converted well too. I had only tried clean references.
- Someone on the design team tried a partly cropped image and told me the cropped part was filled in. They also checked that keywords alone, without an image, worked.

{% include figure.html src="/assets/images/gen-emoji/slack-post.jpg" alt="The announcement posted in an internal channel. It has an intro to the tool, three usage steps, the P1 plan through July, and six emoji made with the tool attached." caption="My announcement post. Along with how to use it, I explained up front how to enter a personal API key, because I knew the company account key had a call limit. Names and channel names are blurred." iw=1261 ih=952 %}

{% include figure.html src="/assets/images/gen-emoji/slack-replies.jpg" alt="Four replies to the announcement. Two results are attached: a bear photo turned into a 3D bear emoji, and a partly cropped character image with the face completed." caption="The responses. The middle two are inputs I hadn't tested: a low-quality bear photo and a partly cropped character image. The last reply is about the API key being revoked the next day." width="text" iw=924 ih=1175 %}

The API key issued under the company account was revoked the day after the announcement. It had a call limit, so it did not suit shared use. The announcement already explained how to use a personal key, so people could keep using it with their own keys.

## Labeling 200 references

For keywords alone to produce results that fit the set, the tool had to find references from the words entered. So I labeled 200 Fluent 3D references myself.

I started with the fields for one sample. `id`, `label`, `category`, `keywords` and `colors` are required, and `shape` and `mood` are recommended.

{% include figure.html src="/assets/images/gen-emoji/sheet-dataset.jpg" alt="Reference dataset sheet. 200 rows filled across nine columns: id, label, category, shape, mood, colors, keywords, src and sourcePath." caption="The first 18 rows of the reference dataset sheet. Each column becomes a search axis. The keywords include both English and Korean aliases." iw=1568 ih=575 %}

Search uses five criteria: category, keyword, shape, mood and color. People use different words for the same thing. Some search for "medal," others for "first place" or "round gold thing." That is also why Korean aliases are included in the keywords.

There are 39 categories. The largest are faces 32, gestures 13, nature 11, animals 11, commerce 10, food 9, events 8, media 8, emotions 7, fandom 7, finance 6 and achievement 6. Commerce and fandom are separate categories because the tool is used for K-POP commerce.

The visual conditions the set must share are set in a table: 17 items in six groups, lighting, color, specular, shape, framing and background. The current version is `phase3-render-standard-v6-3`.

{% include figure.html src="/assets/images/gen-emoji/sheet-render-standard.jpg" alt="Rendering standard sheet. Seventeen criteria in six groups: lighting, color and surface, specular, shape and outline, framing, and background." caption="The rendering standard sheet. Instead of phrases like “leave generous padding,” I wrote numbers like value 0.82–0.92 and 86–88% of the canvas, to leave the model less room to interpret." iw=1568 ih=545 %}

I also set the order of checks for making one asset: get the reference image, fill in the meta fields, fix the prompt version, generate, check the rendering standard, check background, size and format, sort into good, hold or reject, and record the source and license. This lets others continue by the same standard.

## How the prompt is built

On screen, the user chooses a keyword, an image, an emoji type, a quality preset, and whether to exclude the accent color. The tool combines these choices into one English prompt for the model. The prompt has nine blocks, and most of them stay fixed whatever the user chooses.

<figure class="wide-figure ds-table">
  <div class="scroll"><table><colgroup><col style="width:24%"><col style="width:42%"><col style="width:34%"></colgroup><thead><tr><th>Block</th><th>What it contains</th><th>Who decides</th></tr></thead><tbody><tr><td><code>Task</code></td><td>What to make, in one line</td><td>The sentence changes with the keyword and whether an image is attached</td></tr><tr><td><code>Output format</code></td><td>One square image, no text, watermark or mockup</td><td>Fixed</td></tr><tr><td><code>Subject specification</code></td><td>Emoji type and quality preset</td><td>User choice (6 types, 4 presets)</td></tr><tr><td><code>Style direction</code></td><td>One subject, a large silhouette, 2 to 3 colors</td><td>Fixed</td></tr><tr><td><code>Rendering standard</code></td><td>Lighting, color, gloss, outline, framing, background</td><td>Fixed (same numbers as the rendering standard sheet)</td></tr><tr><td><code>Brand accent color</code></td><td>MAKESTAR pink on at least one surface</td><td>Included by default, removed when "Exclude accent color" is chosen</td></tr><tr><td><code>Reference image handling</code></td><td>What to take from the image and what to drop</td><td>Included only when an image is attached</td></tr><tr><td><code>Negative constraints</code></td><td>No photorealism, illustration, screens, scenes or multiple subjects</td><td>Fixed</td></tr><tr><td><code>Final quality target</code></td><td>"Like app emoji from one set"</td><td>Fixed</td></tr></tbody></table></div>
  <figcaption>The nine blocks of the generation prompt. User choices only affect three places: type and preset, the pink rule, and the image block.</figcaption>
</figure>

Blocks that change with a choice are swapped as a whole for pre-written text. There are six types: Basic, Cute, Event/Gift, Finance/Reward, Profile and App Icon, each with a one-line direction. For example, App Icon is "small, centered symbol, clear silhouette, no small decorations." The four presets, Simple, Cute, Icon and Reward, set how much detail is allowed. The default, Simple, is "one subject, minimal detail, 2 to 3 colors," and only Reward allows one celebration element.

Users do not write sentences themselves because of the problem seen in the early results. When the sentence changes, the result changes. So the choices are shown only by name, and the sentence for each name is fixed in the tool.

Below is part of an actual prompt, with only a keyword, the Basic type and the Simple preset.

```text
Subject specification
- Emoji type: Basic
- Type direction: minimal polished 3D emoji asset, one clear subject,
  bold simple silhouette, readable at small sizes
- Quality preset: Simple
- Prioritize a clear silhouette over decoration.
- Use 2-3 colors maximum.
```

The numbers from the rendering standard sheet go into the prompt as is. I did not use phrases like "bright and vivid" or "moderate padding."

```text
Color and surface
- bright, vivid candy/toy colors: high brightness (value ~0.82-0.92)
  with medium-high saturation (~0.5-0.7), never neon, never muted
Framing
- the subject fills the frame tightly: it should span about 86-88%
  of the square canvas with only ~6-10% margin on each side
- do not change zoom level or camera distance between variations
```

## Size and lighting set as numbers

If you write "make it in Fluent 3D style," the model reads it differently every time. So I wrote the conditions that must hold, even when the user does not write them, as numbers and rules.

The first was how much of the square canvas the subject takes up. So that a wide hamburger and a tall headset look about the same size side by side, the subject fills 86 to 88% of the canvas. Then I compared results across many subjects and adjusted the light direction, intensity and surface gloss. Light comes softly from the top left, and glass and metal keep their own color and reflections.

## What to take from an image and what to leave out

Passing the attached image as is produces a result that copies the original. That is a problem for someone else's photo or a brand image. On the other hand, leaving out too much makes it impossible to recognize what the user put in.

So the image is analyzed first, and only the subject's shape, direction and main colors are kept. The background, text and logos are not passed to the generation step. For a photo of a cake with candles, the cake's shape and the candle positions stay, and the lighting changes to the set's standard.

<figure class="fig pairs">
<ul class="pairs-list">
  <li><img src="/assets/images/gen-emoji/pairs/in-hourglass.jpg" alt="Photo of an hourglass on a gray background" loading="lazy"><span class="pairs-arrow" aria-hidden="true">→</span><img src="/assets/images/gen-emoji/pairs/out-hourglass.jpg" alt="3D hourglass emoji on a white background" loading="lazy"></li>
  <li><img src="/assets/images/gen-emoji/pairs/in-burger.jpg" alt="Photo of a hamburger on a wooden cutting board" loading="lazy"><span class="pairs-arrow" aria-hidden="true">→</span><img src="/assets/images/gen-emoji/pairs/out-burger.jpg" alt="3D hamburger emoji on a white background" loading="lazy"></li>
  <li><img src="/assets/images/gen-emoji/pairs/in-fries.jpg" alt="Photo of french fries in packaging printed with the McDonald's logo" loading="lazy"><span class="pairs-arrow" aria-hidden="true">→</span><img src="/assets/images/gen-emoji/pairs/out-fries.jpg" alt="3D french fries emoji with the logo removed" loading="lazy"></li>
</ul>
<figcaption>Only the shape and main colors come from the photo. The background and lighting where it was taken, and the logo on the packaging, are not passed to the generation step. Everything on the right was remade with the same lighting and material.</figcaption>
</figure>

<figure class="fig pairs">
<ul class="pairs-list">
  <li><img src="/assets/images/gen-emoji/pairs/in-balloon.jpg" alt="Balloon card image with the text HAPPY BIRTHDAY" loading="lazy"><span class="pairs-arrow" aria-hidden="true">→</span><img src="/assets/images/gen-emoji/pairs/out-balloon.jpg" alt="3D emoji with only the balloon bunch left, no text" loading="lazy"></li>
  <li><img src="/assets/images/gen-emoji/pairs/in-drinks.jpg" alt="Photo of three drinks on an outdoor table" loading="lazy"><span class="pairs-arrow" aria-hidden="true">→</span><img src="/assets/images/gen-emoji/pairs/out-drinks.jpg" alt="3D drink emoji simplified to a single glass" loading="lazy"></li>
</ul>
<figcaption>Complex compositions are reduced to one subject. The text on the card was removed and only the balloons remain, and three drinks became one.</figcaption>
</figure>

Without a photo, it finds up to three candidates matching the entered word among the 200 labeled references and passes them on as examples. The tool does the work of users searching the library for examples themselves.

## The brand color rule

After matching composition, lighting and material several times, I added a condition to the prompt: "include MAKESTAR's signature color on at least one surface." Where and how much to color is left to the subject. This condition is on by default, and you choose "Exclude accent color" on the generation screen only when you want to keep the original colors. Choosing it removes only the block below and leaves the rest as is.

```text
Brand accent color
- include Makestar's signature pink on at least one surface of the subject
- decide which surface and how much area from the subject itself
- keep the colors that identify the subject in their own tone;
  add the pink, do not recolor the whole subject
```

![Final results. MAKESTAR pink applied in different amounts to a heart, a cake, an alert and an envelope](/assets/images/gen-emoji/final.webp)

The heart is pink across its whole surface, while the white envelope has the same color only on the small heart on its seal. The cake keeps the yellow of its candle flame, with pink on the candle and the stand. The alert emoji has pink on the round surface behind the white exclamation mark.

I compared the heart, with the largest pink area, and the envelope, with the smallest. The color areas differed, but the light direction and the gloss on the round surfaces were the same. From this result, I judged that the next emoji could be added from a single reference.

## The rule version shown on screen

When a result looks wrong, users suspect their own input first. Sometimes the cause is the prompt rules. The rules keep changing, and if the change is not visible on screen, users enter the same input again and again.

So the top of the generation screen always shows the current rendering standard version (`phase3-render-standard-v6-3`) and the model in use, and each result records which version made it. When comparing results, you can tell whether the input or the rules differed, and check whether results improved after a rule change.
