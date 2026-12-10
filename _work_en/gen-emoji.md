---
title: "Emoji Studio · Making 3D emoji in one consistent style from a single reference"
date: 2026-07-31
layout: post
series_tag: with LLM
card_title: "Emoji Studio"
show_card_description: true
description: A tool that turns one image into a 3D emoji that fits an existing set. I compared three early results with four final ones to set rules for size, lighting, material and brand color, and used it to move our icons to 3D during a product redesign.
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

> Vibe coding series · Part 5 of 7

Give it an image or a keyword, and it makes a 3D emoji you can drop straight into an existing set. Generating an image wasn't the goal. **Producing one after another in the same style** was. [Emoji Studio generator](https://gen-emoji-tawny.vercel.app/#generator)

---

## Why I built it

I lined up the first three I made: a smiley face, a hamburger and a headset. The smiley had a wide bright patch on the upper left of its yellow surface. The hamburger was detailed down to the sesame seeds on the bun and the ridges of the patty. On the headset, the first thing you noticed was a long highlight running along the pink band. Each one clearly showed what it was. But at the same size, their padding, light direction and level of detail were all different, so they didn't work as one set.

![Early results. Comparing the padding and surface gloss of a yellow smiley, a hamburger and a pink headset](/assets/images/gen-emoji/initial.webp)

Making one convincing emoji isn't hard anymore. The problem starts **with the second one**. The same prompt gives you different lighting and saturation. Each looks fine alone, but side by side they aren't a set. If you have to describe the same lighting and material again for every new icon, keeping the style consistent is still the user's job.

So what I wanted was simple: **drop in one reference image, get an emoji you can add to the existing set.** The tool keeps the rules. The user only picks what to make.

---

## What I built

**Images are the main input.** It takes photos, and also complex images like characters or flat emoji, then simplifies the shape into a 3D icon.

**No photo? Use a keyword.** The tool finds matching examples among labeled references and passes them along as style hints. You can click to exclude them on screen.

**The brand color is on by default.** You only choose "Exclude accent color" when you want to keep the original colors.

![Emoji Studio generation screen. Image upload, optional keywords, three removable style references, the exclude-accent-color option, and the rendering standard version shown at the top](/assets/images/gen-emoji/hero.jpg)

## Where I actually used it

I used it at work when we redesigned a product and moved its icons to 3D. It's not a tool you open every day. It's the tool you need when a whole batch of icons has to move to a new style at once. At that point, the key requirement was that icons made separately still had to look like one set.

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
<figcaption>Twelve of the icons I made with this tool and actually shipped. The subjects are very different (events, food, animals, emotions, weather, status), but the light direction, material and level of simplification match, so they read as one set.</figcaption>
</figure>

<div class="shots">
  <img src="/assets/images/gen-emoji/product-signup-complete.jpg" alt="Sign-up complete screen. A 3D icon of a pink-and-white striped party popper bursting with confetti" style="height:360px;border:1px solid #e5e7eb;border-radius:8px;" loading="lazy">
  <img src="/assets/images/gen-emoji/product-error.jpg" alt="Temporary error screen. A 3D icon of a white exclamation mark in a pink circle" style="height:360px;border:1px solid #e5e7eb;border-radius:8px;" loading="lazy">
  <img src="/assets/images/gen-emoji/product-password-changed.jpg" alt="Password changed screen. A 3D padlock icon with a yellow body and a pink band" style="height:360px;border:1px solid #e5e7eb;border-radius:8px;" loading="lazy">
</div>

*Sign-up complete, error and password changed screens from the redesigned product. The icons cover different situations, but they share the same light direction and material, and all three have MAKESTAR pink on at least one surface.*

### After opening it to the Design Center

I released the MVP in our internal Design Center channel, with instructions and how to get an API key. I expected people to use it to "drop in a reference image and get an icon that fits the set." The feedback that came back was about inputs I had never tested.

- **Low-quality real photos.** Someone on a product squad tried a low-resolution reference photo and told me even that converted well. I had only been testing clean references.
- **Cropped images and keyword-only input.** Someone on the design team tried a partly cropped image and said the missing parts were filled in convincingly. They also checked the keyword-only path, with no image.

The person who builds a tool tends to feed it only the inputs it handles well. Watching people in other roles drop in their own work material showed me the range of inputs was wider than I had designed for.

{% include figure.html src="/assets/images/gen-emoji/slack-post.jpg" alt="The announcement posted in an internal channel. It has an intro to the tool, three usage steps, the P1 plan through July, and six emoji made with the tool attached." caption="My announcement post. Along with how to use it, I explained up front how to enter a personal API key, because I knew the company account key had a call limit. Names and channel names are blurred." iw=1261 ih=952 %}

{% include figure.html src="/assets/images/gen-emoji/slack-replies.jpg" alt="Four replies to the announcement. Two results are attached: a bear photo turned into a 3D bear emoji, and a partly cropped character image with the face completed." caption="The responses. The middle two are inputs I hadn't tested: a low-quality bear photo and a partly cropped character image. The last reply is about the API key being revoked the next day." width="text" iw=924 ih=1175 %}

The day after launch, the API key issued under the company account was revoked. It had a call limit, so it couldn't handle several people using it at once. Including a personal-key option from the start was the only safeguard I had.

---

## How I split 200 references into search axes

To get set-ready results even without a photo, the tool had to find the right references from the words the user typed. So I labeled 200 Fluent 3D references by hand. Deciding which axes to split them on is the part of this work I spent the longest on.

First I defined the fields each sample needs. `id` · `label` · `category` · `keywords` · `colors` are required. `shape` and `mood` are recommended.

{% include figure.html src="/assets/images/gen-emoji/sheet-dataset.jpg" alt="Reference dataset sheet. 200 rows filled across nine columns: id, label, category, shape, mood, colors, keywords, src and sourcePath." caption="The first 18 rows of the reference dataset sheet. Each column becomes a search axis. The keywords include both English and Korean aliases." iw=1568 ih=575 %}

I split search into five axes, **meaning (category) · alias (keyword) · shape · mood · color**, because people don't all search the same way. Some search "medal," some search "first place," and some can't think of the word and search "round gold thing." That's also why the keywords include Korean aliases.

There are 39 categories. The largest are faces 32 · gestures 13 · nature 11 · animals 11 · commerce 10 · food 9 · events 8 · media 8 · emotions 7 · fandom 7 · finance 6 · achievement 6. Commerce and fandom became their own categories because this tool is used for K-pop commerce. Those axes wouldn't exist if I had just borrowed a general emoji taxonomy.

Then I fixed the visual conditions the set has to share in a table: 17 items in six groups (lighting, color, specular, shape, framing, background). The current version is `phase3-render-standard-v6-3`.

{% include figure.html src="/assets/images/gen-emoji/sheet-render-standard.jpg" alt="Rendering standard sheet. Seventeen criteria in six groups: lighting, color and surface, specular, shape and outline, framing, and background." caption="The rendering standard sheet. Instead of phrases like “leave generous padding,” I wrote numbers like value 0.82–0.92 and 86–88% of the canvas, to leave the model less room to interpret." iw=1568 ih=545 %}

Finally, I added a checklist for making each asset: secure a reference image → fill in metadata fields → pin the prompt version → generate → check against the rendering standard → check background, size and format → classify as good/hold/reject → record source and license. For the next person to continue with the same standard, I felt this procedure needed to outlast the outputs themselves.

## How the prompt is assembled

On screen, the user picks a keyword, an image, an emoji type, a quality preset, and whether to exclude the accent color. The tool assembles these choices into a single English prompt and sends it to the model. The prompt has nine blocks, and most of them don't change no matter what the user picks.

<figure class="wide-figure ds-table">
  <div class="scroll"><table><colgroup><col style="width:24%"><col style="width:42%"><col style="width:34%"></colgroup><thead><tr><th>Block</th><th>What it contains</th><th>Who decides</th></tr></thead><tbody><tr><td><code>Task</code></td><td>What to make, in one line</td><td>Wording changes depending on keyword and whether there's an image</td></tr><tr><td><code>Output format</code></td><td>One square image; no text, watermark or mockup</td><td>Fixed</td></tr><tr><td><code>Subject specification</code></td><td>Emoji type and quality preset</td><td><b>User choice</b> — 6 types × 4 presets</td></tr><tr><td><code>Style direction</code></td><td>One subject, big silhouette, 2–3 colors</td><td>Fixed</td></tr><tr><td><code>Rendering standard</code></td><td>Lighting, color, gloss, outline, framing, background</td><td>Fixed · same numbers as the rendering standard sheet</td></tr><tr><td><code>Brand accent color</code></td><td>MAKESTAR pink on at least one surface</td><td><b>Included by default</b> · removed when “Exclude accent color” is chosen</td></tr><tr><td><code>Reference image handling</code></td><td>What to take from the image and what to drop</td><td>Included <b>only when an image is attached</b></td></tr><tr><td><code>Negative constraints</code></td><td>No photorealism, illustration, screens, scenes or multiple objects</td><td>Fixed</td></tr><tr><td><code>Final quality target</code></td><td>“Like one set of app emoji”</td><td>Fixed</td></tr></tbody></table></div>
  <figcaption>The nine blocks of the generation prompt. User choices only affect three places: type and preset, the pink rule, and the image block.</figcaption>
</figure>

The blocks that change swap in a predefined sentence whole. There are six types: Basic · Cute · Event/Gift · Finance/Reward · Profile · App Icon, each with a one-line direction. For example, App Icon is “a small, centered symbol, a clear silhouette, no small decorations.” There are four presets, Simple · Cute · Icon · Reward, which set how much detail is allowed. The default, Simple, is “one subject, minimal detail, 2–3 colors.” Only Reward allows one celebratory element.

I didn't let users write free-form text for the same reason as the early results above: different sentences give different results. I bundled the choices into a few names and let the tool own the sentences behind those names.

Below is part of a real prompt, for a keyword-only input with the Basic type and Simple preset.

```text
Subject specification
- Emoji type: Basic
- Type direction: minimal polished 3D emoji asset, one clear subject,
  bold simple silhouette, readable at small sizes
- Quality preset: Simple
- Prioritize a clear silhouette over decoration.
- Use 2-3 colors maximum.
```

The numbers from the rendering standard sheet go into the prompt as is. I didn't use phrases like “bright and vivid” or “reasonable padding.”

```text
Color and surface
- bright, vivid candy/toy colors: high brightness (value ~0.82-0.92)
  with medium-high saturation (~0.5-0.7), never neon, never muted
Framing
- the subject fills the frame tightly: it should span about 86-88%
  of the square canvas with only ~6-10% margin on each side
- do not change zoom level or camera distance between variations
```

The MAKESTAR pink rule, covered below, is attached as its own block. Choosing “Exclude accent color” removes only this block and leaves the rest as is.

```text
Brand accent color
- include Makestar's signature pink on at least one surface of the subject
- decide which surface and how much area from the subject itself
- keep the colors that identify the subject in their own tone;
  add the pink, do not recolor the whole subject
```

## Moments that needed a judgment call

### 1. Writing down, in numbers, what users shouldn't have to decide every time

“Make it in Fluent 3D style” isn't an instruction. It's a hope. The model reads it differently every time. So I defined the conditions that must hold even when the user doesn't write them in the prompt, and wrote them as numbers and rules that leave no room for interpretation.

The first thing I set was how much of the square canvas the subject fills. So that a wide hamburger next to a tall headset wouldn't look oddly small, I had the subject fill 86–88% of the canvas. Then I generated many different subjects, compared them, and tuned the light direction, its strength and the surface gloss. Light comes in softly from the upper left, and glass or metal keeps its own color and reflections.

### 2. Deciding what to take from an image and what to drop

If you pass the attached image straight through, you get a copy of the original. With someone else's photo or a brand image, that's a problem in itself. But drop too much, and what the user picked disappears.

So the tool first analyzes the image and reads only the subject's shape, orientation and main colors. Backgrounds, text and logos in the photo never reach the generation step. For a photo of a cake with candles, it keeps the cake's shape and the candle positions, and replaces the lighting of wherever the photo was taken with the set's standard. Reference stops at “this shape and these colors.” Beyond that is copying. The tool draws that line, not the user.

<figure class="fig pairs">
<ul class="pairs-list">
  <li><img src="/assets/images/gen-emoji/pairs/in-hourglass.jpg" alt="Photo of an hourglass on a gray background" loading="lazy"><span class="pairs-arrow" aria-hidden="true">→</span><img src="/assets/images/gen-emoji/pairs/out-hourglass.jpg" alt="3D hourglass emoji on a white background" loading="lazy"></li>
  <li><img src="/assets/images/gen-emoji/pairs/in-burger.jpg" alt="Photo of a hamburger on a wooden cutting board" loading="lazy"><span class="pairs-arrow" aria-hidden="true">→</span><img src="/assets/images/gen-emoji/pairs/out-burger.jpg" alt="3D hamburger emoji on a white background" loading="lazy"></li>
  <li><img src="/assets/images/gen-emoji/pairs/in-fries.jpg" alt="Photo of french fries in packaging printed with the McDonald's logo" loading="lazy"><span class="pairs-arrow" aria-hidden="true">→</span><img src="/assets/images/gen-emoji/pairs/out-fries.jpg" alt="3D french fries emoji with the logo removed" loading="lazy"></li>
</ul>
<figcaption>Only the shape and main colors come from the photo. The background and lighting where it was shot, and the logo on the packaging, never reach the generation step. Everything on the right is rebuilt with the same lighting and material.</figcaption>
</figure>

<figure class="fig pairs">
<ul class="pairs-list">
  <li><img src="/assets/images/gen-emoji/pairs/in-balloon.jpg" alt="Balloon card image with the text HAPPY BIRTHDAY" loading="lazy"><span class="pairs-arrow" aria-hidden="true">→</span><img src="/assets/images/gen-emoji/pairs/out-balloon.jpg" alt="3D emoji with only the balloon bunch left, no text" loading="lazy"></li>
  <li><img src="/assets/images/gen-emoji/pairs/in-drinks.jpg" alt="Photo of three drinks on an outdoor table" loading="lazy"><span class="pairs-arrow" aria-hidden="true">→</span><img src="/assets/images/gen-emoji/pairs/out-drinks.jpg" alt="3D drink emoji simplified to a single glass" loading="lazy"></li>
</ul>
<figcaption>Complex compositions get simplified to one subject. The text on the card on the left is gone and only the balloons remain, and three drinks became one.</figcaption>
</figure>

Without a photo, the tool searches the 200 labeled references for candidates that match the typed word and passes up to three as references. It moves the work of digging through a library for examples every time from the user to the tool.

### 3. The last condition I added was “one surface”

After several rounds of tuning composition, lighting and material, I added one line to the prompt: **“Include MAKESTAR's signature color on at least one surface.”** Which part gets it, and how much, I left open to vary by subject. The rule is on by default, and you choose “Exclude accent color” on the generation screen only when you want to keep the original colors. I felt the default should keep the rule, and exceptions should be something a person opts into explicitly.

![Final results. MAKESTAR pink applied in different amounts to a heart, a cake, an alert and an envelope](/assets/images/gen-emoji/final.webp)

The heart is MAKESTAR pink over its whole surface, while the white envelope has the color only on a small heart stuck on like a seal. The cake keeps the yellow of the candle flames and shows pink on the candles and the stand. On the alert emoji, the round surface behind the white exclamation mark plays that role.

In the final comparison, I looked at the heart, which uses the most pink, together with the envelope, which uses the least. The color covered very different areas, but the direction of the light and the gloss on the rounded surfaces carried through. Different objects kept their own character and still looked like one set. That's when I decided one reference would be enough to add the next emoji.

### 4. Showing on screen which rules are generating right now

When a result looks off, users suspect their own input first. But often the cause is in the prompt rules. The rules keep changing, and if that isn't visible on screen, users keep feeding in the same input again and again.

So I always show the current rendering standard version (`phase3-render-standard-v6-3`) and the model in use at the top of the generation screen, and record which version produced each result. When comparing results, you can tell whether the input or the rules differed, and after changing the rules you can count whether things got better or worse.
