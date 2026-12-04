---
title: Building Luckydraw Maker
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

> Vibe coding series · Part 2 of 7

A tool that turns the lucky draws used at event cafés into a web app you share with a single URL. Guests scan a QR code and draw right away, no login needed. [luckydraw-maker.vercel.app](https://luckydraw-maker.vercel.app)

<div class="shots">
  <img src="/assets/images/luckydraw-maker/play.png" alt="Draw waiting screen" style="height:320px;border:2px solid #333;">
  <img src="/assets/images/luckydraw-maker/drawing.png" alt="Shuffle animation" style="height:320px;border:2px solid #333;">
  <img src="/assets/images/luckydraw-maker/result.png" alt="Winning result" style="height:320px;border:2px solid #333;">
</div>

---

## Why I built it

Idol event cafés almost always have a lucky draw. Photocards or bonus items go in a box, and each guest pulls one out. The operator has to keep it running while counting by hand how many of each item are left.

When moving this to the web, the hard part wasn't the draw screen. It was **how to recreate the feel of drawing from a box.** Once you take something out of a box, it's gone. But probabilities in code are independent trials every time. Even with exactly correct odds, the first twenty people can easily take every rare item, and to the people after them, the tool looks broken.

So most of the decisions in this project weren't about "are the odds right?" They were about **"does it feel fair?"**

---

## What I built

**Create it, share it, done.** Log in, create a draw, add items, quantities, and images, then share the URL.

**Guests don't sign up.** They come in through a `/play/{id}` link or QR code and draw right away.

**Stock actually goes down.** A won item's remaining quantity is reduced, and when it hits 0 it drops out of the pool.

**There are two probability modes.** Draw everything at equal odds, or make rare items come up less often in proportion to quantity.

---

## Moments that called for judgment

### 1. Rebuilding the probability model three times

At first, I drew in proportion to remaining quantity. It looked natural, but **the odds keep shifting with every draw.** As common items run out, the odds of rare items rise, so guests who arrive late have the advantage.

The second version **fixed the odds in proportion to the original quantity**, not the remaining one. Now the odds stay the same from start to finish. But complaints still remained. Because each draw is independent, you can easily get sequences where all 5 rares out of 100 come out near the front.

So the third time, I switched to **debt-based drawing.** On every draw, it calculates "has this item come up as often as its share so far?" and gives extra weight to items that have fallen behind.

> `debt = (draws so far + 1) × own share − times actually drawn`

The bigger the debt, the higher the chance of being drawn. As a result, each item is spread across the whole sequence at **even intervals** according to its share. Of all the models, this was the closest to the feel of pulling from a box without replacement.

### 2. Not running the draw in the browser

If the client decides the result, anyone who knows developer tools can draw whatever they want. Merch has real monetary value, and once a café event faces a single suspicion of rigging, it's over.

So every draw happens in a server API. Quantities and remaining counts are never sent to the browser at all, and the decrement is handled in a single step inside a database function, together with the winning record. I also added a limit of 30 requests per minute per IP and draw. **Don't compute anything somewhere you can't trust.** That one line is the rule.

### 3. Not asking guests to log in

Adding participant authentication would block duplicate entries. But the moment you make a guest standing in line at a café sign up, nobody will use the tool.

Instead of authentication, I chose to **narrow what's exposed.** People who aren't logged in can see only active draws, and even then, internal values like remaining quantity aren't included in the response. I concluded that duplicate entries are a problem for the on-site operator to catch by eye, not for technology to solve. If you try to block everything with the system, you end up with a system nobody actually uses.

### 4. Two design languages in one app

The participant screens are neo-brutalist: thick black borders, offset solid shadows, primary colors. A draw is an event, so it should be loud.

The create, edit, and archive screens operators use, on the other hand, are kept separately in a quiet work-tool style. On screens where you count stock and upload images, popping shadows and clashing colors get in the way of the work. The two languages split at the `[data-admin]` container, and the background texture overlay turns off inside it too. **Being the same app is no reason to use the same tone.** If the viewer's purpose is different, it's a different screen.

### 5. Picking options by "least given so far," not by probability

Later, an option layer was added under items. For example, if you draw "1 photocard," the specific member is decided within it.

Here I didn't use probability. Among available options, it gives **the one handed out least so far first**, and only breaks ties at random. If you leave it to probability, you really do get accidents where one member keeps coming up. Items are a question of "how rare is it," but options are a question of "were they handed out evenly," so I used different rules even on the same screen.

---

## What AI did / What I did

**What AI did well.** Implementing the debt-based weighting formula, RLS policies and database functions, automatic WebP image compression, the slot-machine shuffle and confetti effects, and 11 migrations. The biggest help was that every time I changed the probability model, it also fixed all the side branches that came with it (handling sold-out items, bulk draws, preview displays) without missing any.

**What I couldn't hand off.** The definition of a "fair draw." All three probability models were mathematically correct. What changed was what we treated as fair: equal odds on every draw, or an even distribution across the whole sequence. Choosing the latter meant defining this tool not as a "probability calculator" but as "a replacement for the box."

You don't get this unless you ask for it. Tell AI to "draw by probability" and it builds exactly that, without telling you why a sequence with rares bunched at the front is a problem. You only see that problem when you picture a line forming in front of the café.

---

## Retrospective

### What went well

- **Server-authoritative drawing.** The code that decides results lives in one place, so even while I changed the probability model three times, there was only one place to touch.
- **Debt-based distribution.** Shifting the goal from "the odds are right" to "it feels right" is the core of this project.
- **Entry without sign-up.** A link and a QR code are all it takes, so there's no barrier to adopting it on site.

### What to improve

- Client-side draw code is still sitting in a file. It's dead code that nothing calls, but just being there is a trap for the next person. It needs to be deleted.
- Editing a draw deletes and re-inserts the items, so options and winning records get cascade-deleted. Edit during an event and the records are wiped out.
- Preventing duplicate entries depends entirely on on-site operation. That was intentional, but an alternative (something like a per-device buffer) is worth considering.

---

<details markdown="1">
<summary><b>Technical details</b> — stack · draw algorithm · data model · design tokens</summary>

## Tech stack

| Item | Choice | Reason |
| --- | --- | --- |
| Framework | Next.js 16 (App Router) + React 19 | Draws handled in server routes |
| Language | TypeScript | — |
| Styling | Tailwind CSS 4 (CSS variable themes) | Theme switching via variables |
| UI | Radix UI (dialog·select·slider·switch·toast) | Headless + accessible |
| Motion | Framer Motion | Shuffle, springs, confetti |
| DB, auth, storage | Supabase (Postgres · OAuth · RLS · Storage) | Single backend |
| Images | browser-image-compression | Compresses to WebP before upload when over 2MB |
| Deployment | Vercel | — |

## Draw algorithm

Draws happen only at `POST /api/draw/[id]/pick`. The order is: UUID format check → rate limit per IP and draw (30 per minute) → fetch draw and items → draw → decrement. You can draw up to 10 times in one request, and on repeats the decrement is applied to a local copy so stock doesn't overlap even within the same request.

**equal mode**: Uniform random among items with a remaining quantity of 1 or more.

**weighted mode**: Debt-based stratified:

```js
const CONCENTRATION = 2;

const step     = totalQuantity - totalRemaining;      // draws so far
const expected = ((step + 1) * quantity) / totalQuantity;  // expected cumulative appearances
const actual   = quantity - remaining;                // actual cumulative appearances
const debt     = expected - actual;                   // the more positive, the more it "should come up"

weight = Math.pow(Math.max(0.001, debt), CONCENTRATION);
```

The higher `CONCENTRATION`, the more strictly even the distribution (1 = gentle, 2–3 recommended). Negative debt isn't set to 0. It's clamped to `0.001`, so an item can still be drawn if every other candidate runs out at the very end.

**Decrement**: The `decrement_item_quantity` function (SECURITY DEFINER) handles item and option quantity decrements together with inserting the winning record.

**Option selection**: When an item has options, they're chosen for even distribution, not by probability.

```sql
ORDER BY (o.quantity - o.remaining) ASC, random()
```

## Data model

| Table | Role |
| --- | --- |
| `lucky_draws` | Draws. `probability_mode` (equal·weighted), `theme`, `is_active` |
| `draw_items` | Items. `quantity` / `remaining` (a cached total when there are options) |
| `draw_item_options` | Options under an item — n kinds, random |
| `draw_results` | Winning records (including option id and name) |
| `feedbacks` | User feedback |

RLS: Users who aren't logged in can only read draws and items where `is_active = true`, and quantities and remaining counts can only be read through server routes. Of the 11 migrations, `20260323_security_hardening.sql` is where this boundary was settled.

## Design

**Participant screens — Neobrutalism**

```
Primary #eb6b34   Yellow #FFC900   Green #23D18C
Blue    #90B8F8   Purple #C9B1FF   Coral #FF6B6B
```

```css
--shadow-brutal:    4px 4px 0px #1C1C1C;   /* default */
--shadow-brutal-lg: 6px 6px 0px #1C1C1C;   /* card hover */
--shadow-brutal-sm: 2px 2px 0px #1C1C1C;   /* input·badge */
```

On input focus, the shadow color changes and the input shifts `-1px, -1px` to give a pressed feel.
Typography: Bagel Fat One for display / Chiron GoRound TC for body / DM Mono for numbers.

**Operator screens**: Inside the `[data-admin]` container, styles are overridden to a work-tool tone, and the scanline, dot, and grain textures are hidden with `body:has([data-admin])`.

**Per-draw themes**: When an operator picks `dark-glass` / `retro-pc` / `limited-pairing`, the participant and operator screens switch to that theme on entry and restore the participant's original theme on exit.

</details>
