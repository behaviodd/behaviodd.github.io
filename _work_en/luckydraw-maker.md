---
title: "Luckydraw Maker"
date: 2026-06-03
layout: post
series_tag: with LLM
card_title: "Luckydraw Maker"
cover: /assets/ai-covers/luckydraw-maker.png
cover_alt: Character choices and a winning card from an event lucky draw
order: 16
kind: lab
card_year: "2026"
description: A tool that turns the lucky draws used at event cafés into a web app you share with a single URL. Guests scan a QR code and draw right away, no login needed.
tags: ["with LLM", "Prototyping"]
tint: pink
lang: en
ref: luckydraw-maker
permalink: /en/blog/luckydraw-maker/
---
{% include ai-notice.html %}

> Vibe coding series, part 2 of 7

A tool that turns the lucky draws used at event cafés into a web app you share with a single URL. Guests scan a QR code and draw right away, no login needed. [luckydraw-maker.vercel.app](https://luckydraw-maker.vercel.app)

<div class="shots">
  <img src="/assets/images/luckydraw-maker/play.png" alt="Draw waiting screen" style="height:320px;border:2px solid #333;">
  <img src="/assets/images/luckydraw-maker/drawing.png" alt="Shuffle animation" style="height:320px;border:2px solid #333;">
  <img src="/assets/images/luckydraw-maker/result.png" alt="Winning result" style="height:320px;border:2px solid #333;">
</div>

## Why I built it

Idol event cafés often run a lucky draw. Photocards or bonus items go into a box, and each guest pulls one out. The operator has to count by hand how many of each item are left.

When you take something out of a box, it is gone from the box. Probabilities in code are independent trials every time. Even with correct odds, the first guests can take all the rare items. So in this tool I used two standards: whether the odds are right, and whether guests can accept the result as fair.

## How it works

The operator logs in, creates a draw, adds items, quantities and images, and shares the URL. Guests open the `/play/{id}` link or scan the QR code and draw without signing up. A winning item is subtracted from the remaining stock, and when it reaches 0 it is removed from the candidates. The operator chooses between a mode where every item has the same odds and a mode where odds follow quantity.

## Changing the probability model three times

At first, draws were weighted by remaining quantity. With this method the odds change with every draw. Once common items run out, the odds of rare items go up, and guests who come late get an advantage.

Next, I fixed the odds to the original quantities. The odds stayed the same from start to finish. But because each draw is an independent trial, the 5 rare items out of 100 could still come out near the beginning.

The third version uses debt-based drawing. On every draw, it checks whether each item has come out as often as its share so far, and gives more weight to items that are behind.

> `debt = (draws so far + 1) × own share − actual times drawn`

The larger the debt, the higher the chance of being drawn. As a result, each item is spread evenly across the whole sequence according to its share. Of the three models, this one was the closest to drawing from a box.

## Draws happen on the server

If the browser decides the result, anyone who knows developer tools can pick the item they want. Goods have monetary value, so I had to avoid a structure that could invite claims of rigging.

All draws run in a server API. Quantities and remaining counts are never sent to the browser. Decrementing stock and recording the win happen together in one database function. I also limited draws to 30 per minute per IP and draw.

## No login for guests

Adding participant authentication would prevent duplicate entries. But if guests standing in line at a café had to sign up, operators would find the tool hard to use.

Instead of authentication, I reduced what is shown. People who are not logged in only see active draws, and internal values such as remaining quantities are left out of the response. Duplicate entries are checked by the operator on site.

## Two kinds of screens

The participant screens use a neobrutalism style: thick black borders, offset solid shadows and primary colors. A draw is an event, so I chose a screen that stands out.

The operator screens for creating, editing and archiving draws have a separate work-tool style. On screens for counting stock and uploading images, decoration gets in the way. The two styles are split by the `[data-admin]` container, and the background textures are turned off inside it.

## Options go to the least-given first

Later I added options under an item. For example, drawing "Photocard, 1 of N" then decides which member's card you get.

Options do not use probability. Among the available options, the one given out the fewest times so far comes first, and only ties are broken at random. With probability, one member could keep coming up. Items follow rarity, and options are spread evenly.

## What I did and what the LLM did

The LLM implemented the debt-based weight formula, the RLS policies and database functions, automatic WebP compression for images, the shuffle and confetti effects, and 11 migrations. Each time the probability model changed, it also updated stock depletion, multiple draws and the preview.

I decided what counts as a fair result. All three models were mathematically correct. What changed was the standard. Between odds that stay the same on every draw and results spread evenly across the whole sequence, I chose the second. When I asked the LLM to "draw by probability," it built exactly that, but it did not deal with rare items bunching up at the start unless I raised it.

## Open issues

- The client-side draw code is still in a file. Nothing calls it now, but it should be removed.
- Editing a draw deletes the items and inserts them again. This also deletes options and winning records, so editing during an event loses records.
- Preventing duplicate entries is left to on-site operators. I have not yet looked at limiting draws per device.

---

<details markdown="1">
<summary>Technical details: stack, draw algorithm, data model, design tokens</summary>

## Tech stack

| Item | Choice | Reason |
| --- | --- | --- |
| Framework | Next.js 16 (App Router) + React 19 | Draws handled in server routes |
| Language | TypeScript | — |
| Styling | Tailwind CSS 4 (CSS variable themes) | Theme switching via variables |
| UI | Radix UI (dialog, select, slider, switch, toast) | Headless structure and accessibility |
| Motion | Framer Motion | Shuffle, springs, confetti |
| DB, auth, storage | Supabase (Postgres, OAuth, RLS, Storage) | Single backend |
| Images | browser-image-compression | Compresses to WebP before upload when over 2MB |
| Deployment | Vercel | — |

## Draw algorithm

Draws happen only at `POST /api/draw/[id]/pick`. The steps are UUID format check, rate limit per IP and draw (30 per minute), fetching the draw and items, the draw, and the decrement. One request can draw up to 10 times, and on repeats the decrement is applied to a local copy so stock does not overlap within the same request.

equal mode picks uniformly at random among items with a remaining quantity of 1 or more.

weighted mode picks by debt.

```js
const CONCENTRATION = 2;

const step     = totalQuantity - totalRemaining;      // draws so far
const expected = ((step + 1) * quantity) / totalQuantity;  // expected cumulative appearances
const actual   = quantity - remaining;                // actual cumulative appearances
const debt     = expected - actual;                   // the more positive, the more it should come up

weight = Math.pow(Math.max(0.001, debt), CONCENTRATION);
```

The higher `CONCENTRATION`, the more even the distribution. 1 is gentle, and 2 to 3 is recommended. Negative debt is clamped to `0.001` instead of 0, so an item can still be drawn if every other candidate runs out at the end.

The `decrement_item_quantity` function (SECURITY DEFINER) handles the decrement. It subtracts item and option quantities and inserts the winning record in one step.

When an item has options, they are chosen so the number given out stays even.

```sql
ORDER BY (o.quantity - o.remaining) ASC, random()
```

## Data model

| Table | Role |
| --- | --- |
| `lucky_draws` | Draws. `probability_mode` (equal, weighted), `theme`, `is_active` |
| `draw_items` | Items. `quantity` / `remaining` (a cached total when there are options) |
| `draw_item_options` | Options under an item (n kinds, random) |
| `draw_results` | Winning records (including option id and name) |
| `feedbacks` | User feedback |

RLS: users who are not logged in can only read draws and items where `is_active = true`, and quantities and remaining counts are read only through server routes. Of the 11 migrations, `20260323_security_hardening.sql` is where this boundary was set.

## Design

The participant screens use a Neobrutalism style.

```
Primary #eb6b34   Yellow #FFC900   Green #23D18C
Blue    #90B8F8   Purple #C9B1FF   Coral #FF6B6B
```

```css
--shadow-brutal:    4px 4px 0px #1C1C1C;   /* default */
--shadow-brutal-lg: 6px 6px 0px #1C1C1C;   /* card hover */
--shadow-brutal-sm: 2px 2px 0px #1C1C1C;   /* input, badge */
```

On input focus, the shadow color changes and the input moves `-1px, -1px`.
Typefaces: Bagel Fat One for display, Chiron GoRound TC for body text, DM Mono for numbers.

Operator screens are overridden to a work-tool style inside the `[data-admin]` container. The scanline, dot and grain textures are hidden with `body:has([data-admin])`.

For each draw, the operator can choose a theme: `dark-glass`, `retro-pc` or `limited-pairing`. The participant and operator screens switch to that theme on entry and return to the original theme on exit.

</details>
