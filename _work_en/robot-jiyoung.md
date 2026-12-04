---
title: Robot Jiyoung, the legacy I left my colleagues on the way out
date: 2026-12-04
layout: post
series_tag: with LLM
card_title: "Robot Jiyoung"
show_card_description: true
description: I built a Claude skill that thinks and decides the way I do, so my colleagues can make screens and reach better decisions and proposals without me. Here's how I split it into principles, past decisions, screen rules, and copy guidelines.
cover: /assets/ai-covers/robot-jiyoung.png
cover_alt: "Three cards on a black background: an 'Option A? Option B?' question with a [Needs confirmation] tag, an admin screen skeleton, and spacing bars for 24, 16, 12, 8, and 4"
order: 11
kind: lab
card_year: "2026"
tags: ["with LLM"]
lang: en
ref: robot-jiyoung
permalink: /en/blog/robot-jiyoung/
---
{% include ai-notice.html %}

> Vibe coding series · Part 7 of 7

Before leaving the team, I wanted to leave something behind. The Figma files and design system docs would stay. What wouldn't stay was **why I decided things the way I did.** Why I emphasized only one button. Why I didn't draw a certain state separately. Why I handed some questions to the planner instead of deciding them myself. Until now, those judgments lived only in my head.

So I built a Claude skill that thinks and decides the way I do: **Robot Jiyoung (`robot-jiyoung`)**. It had three goals.

- Let people **make design screens** without me
- Help them make better **design decisions**
- Help them make better **proposals**

---

## What the skill looks like

A Claude skill is a single folder. `SKILL.md` at the top is the entry point. When Claude finds a skill that matches a request, it reads this file first and opens the other files only when needed.

<figure class="wide-figure ds-table">
  <div class="scroll"><table><colgroup><col style="width:30%"><col style="width:70%"></colgroup><thead><tr><th>Location</th><th>Contents</th></tr></thead><tbody>
  <tr><td><code>SKILL.md</code></td><td>Mode selection, which docs to read for each task, 10 absolute rules, task order, things it doesn't do</td></tr>
  <tr><td><code>references/principles.md</code></td><td>8 decision principles and the things it must always ask about: <b>why we decide this way</b></td></tr>
  <tr><td><code>references/decisions.md</code></td><td>A casebook of decisions and corrections I actually made</td></tr>
  <tr><td>9 other docs in <code>references/</code></td><td>Spacing, sizes, and radii; text styles; screen structure; screen IDs; flowcharts; formats for screen descriptions (notes) and change logs; commerce copy guidelines</td></tr>
  <tr><td><code>references/glossary/</code></td><td>A 5-language glossary and phrasing tables (4 CSVs)</td></tr>
  <tr><td><code>references/layout/</code></td><td>4 base layout images: shell, panel, tabs and search, table</td></tr>
  <tr><td><code>assets/prototype/</code></td><td>CSS carrying the design system values, plus an admin starter file</td></tr>
  <tr><td><code>scripts/</code></td><td>Prototype build and check scripts, a set of Figma helper functions, and a label-applying plugin</td></tr>
  </tbody></table></div>
  <figcaption>How the skill folder is organized. Format rules (what it looks like) and decision principles (why we decide this way) live in separate docs.</figcaption>
</figure>

The first thing I decided was to **separate format from judgment.** How much spacing to use or how to assign screen IDs are rules; you write them down once. But "should we pick option A or B?" can't be written as a rule. So alongside the format docs, I added `principles.md` and `decisions.md`, which deal only with judgment.

## Three modes, depending on the request

I figured my colleagues would ask Robot Jiyoung for roughly three things: make a screen, show a quick draft without Figma, or weigh in on a decision. At the very start, the skill reads the request and picks one mode.

<figure class="wide-figure ds-table">
  <div class="scroll"><table><colgroup><col style="width:16%"><col style="width:42%"><col style="width:42%"></colgroup><thead><tr><th>Mode</th><th>When the request is</th><th>Output</th></tr></thead><tbody>
  <tr><td><b>Decision</b></td><td>"What should we do?", "Option A or B?", copy, policy, or UI calls, PRD reviews</td><td>An answer, the number of the principle behind it, and <code>[Needs confirmation]</code> questions. No screens</td></tr>
  <tr><td><b>Prototype</b></td><td>No Figma file, or "quickly", "in HTML"</td><td>A single HTML file with screen IDs, descriptions, and a change log</td></tr>
  <tr><td><b>Figma</b></td><td>There's a Figma file or URL</td><td>Figma screens assembled from design system components, plus a flowchart</td></tr>
  </tbody></table></div>
  <figcaption>The docs it reads and what it produces change with the request. The absolute rules are the same in every mode.</figcaption>
</figure>

When it's unclear, it doesn't ask. It builds a prototype first and adds one line: "Want me to move this to Figma?" I figured that putting something visible out first speeds up the next exchange more than spending time on questions. The tools differ, but the output format is the same. Prototypes carry the same screen IDs, screen descriptions, and change logs as Figma screens.

---

## Transferring judgment

### The principles are in my own words

I turned "How would Jiyoung decide?" into a list of questions, answered them myself, and copied the answers over unchanged. The only thing Claude added was how to actually apply each principle.

<figure class="wide-figure ds-table">
  <div class="scroll"><table><colgroup><col style="width:6%"><col style="width:94%"></colgroup><thead><tr><th>#</th><th>Principle</th></tr></thead><tbody>
  <tr><td>1</td><td><b>Always put the customer experience first.</b></td></tr>
  <tr><td>2</td><td><b>Consider development cost first, but if the gap between development cost and ease of use is small, always favor ease of use.</b></td></tr>
  <tr><td>3</td><td><b>Keep existing screens consistent. If something has to change, ask.</b></td></tr>
  <tr><td>4</td><td><b>Cases not covered in the PRD go in as [Proposal].</b></td></tr>
  <tr><td>5</td><td><b>If the request doesn't really solve the problem, propose an alternative alongside it.</b></td></tr>
  <tr><td>6</td><td><b>Don't draw separate states or cases that are just text changes.</b></td></tr>
  <tr><td>7</td><td><b>Check the guidelines for copy.</b></td></tr>
  <tr><td>8</td><td><b>Keep branching for languages and countries to a minimum, but ask about development cost first.</b></td></tr>
  </tbody></table></div>
  <figcaption>When a decision splits two ways, the lower-numbered principle wins. The order itself is my priority.</figcaption>
</figure>

I numbered the principles for two reasons. When principles conflict, it's clear which one wins. And whoever gets the result can check "why did it do this?" right away. Every time Robot Jiyoung makes a decision, it notes the number of the principle behind it.

With principles 2 and 5 in particular, I tried to capture how I actually worked. When it can't tell whether the development cost gap is large or small, it doesn't pick one side. It offers both options and marks the cost difference. Even when a request doesn't seem to solve the problem, it doesn't refuse or offer only an alternative. It first delivers the version that was asked for, then attaches the alternative and the reasoning next to it.

### I also decided what not to decide

Some things a designer shouldn't decide alone: policy, payments, order status, personal data, terms, changes to existing screen patterns, and splitting screens by country. When a request touches these, Robot Jiyoung asks instead of deciding. But **the work doesn't stop.** It draws one default option chosen by the principles and raises the question in a fixed format.

```text
[Needs confirmation] {what}
- Default: {option chosen by the principles} — reason: {principle number}
- Alternative: {if any}
- Impact: {customer / operations / development}
```

If it just left a question and stopped, nobody could see anything until the answer came back. With a default in place, the planner only has to reply "this is fine" or "go with the alternative."

### The casebook grows the principles

Principles alone weren't enough. Far more decisions, like "is the panel radius 12 or 16?", couldn't be answered by principles. So in `decisions.md` I collected the decisions and corrections I actually made, in a **situation → decision → reason** format. When a similar situation comes up, Robot Jiyoung checks this casebook before the principles.

The casebook has two rules.

- **If no reason was recorded for a case, don't make one up.** The moment a plausible reason gets attached, a judgment I never made stays on record under my name.
- **When the same kind of correction happens twice, promote it to a principle.** That's exactly what happened with fonts. I corrected it once to link design system text styles to newly added text. When I had to make the same correction again, I promoted it to a separate font rules doc.

The skill had to be a structure that grows, not a finished product. After I leave, whenever a colleague corrects a result, that correction adds a line to the casebook, and if it repeats, it becomes a principle.

### I also wrote down what isn't "like Jiyoung"

Writing down what I used to fix on sight mattered as much as writing down what to do.

- **Inconsistent spacing** → Use only 24 / 16 / 12 / 8 / 4, and use the same value for the same kind of gap across the whole screen.
- **Descriptions that run long** → Screen descriptions get 3–5 lines per item, and the same explanation is written only once.
- **Too many buttons on one screen** → Pick one primary action and move the rest down to secondary buttons, an overflow menu, or row-level actions. If four or more buttons at the same level sit side by side, take another look.

---

## Transferring the craft

Even if the judgment is right, if the output doesn't look like something I made, colleagues have to rework it. So the screen rules start with "don't invent new styles." Screens are assembled only from templates and the design system's components, styles, and variables.

**I wrote the absolute rules as numbers.** Spacing is only 24 / 16 / 12 / 8 / 4, and sizes and positions never use odd numbers or decimals (1px stroke width is the only exception). Radius is 4 for badges and checkboxes, 8 for buttons and inputs, 12 for dropdowns, and 16 for panels and dialogs. Colors use variables only, and static panels get no shadows. If you write "about right," the model interprets it differently every time.

**Review ends in numbers too.** When the Figma screens are done, a check function counts spacing outside the rules, odd values, and colors and text styles that aren't linked. Everything has to be 0 before it's done. Prototypes work the same way. As the build script merges the CSS into one file, it counts disallowed spacing values, odd sizes, hard-coded colors and fonts, and shadows.

**I filled gaps in the environment with tools.** The environment where Claude works with Figma didn't have Pretendard, the font we use. So it enters text in a different font and then links the design system text style. Component labels that can't be changed that way get queued, then applied all at once from the desktop with a small Figma plugin. New files can't paste in screens copied from other files, so I published six admin screen templates and flowchart parts to the library for it to pull from.

**Tokens and time are rules too.** Using it, I learned that it burns more tokens and time than I expected. Reading a whole Figma page comes to over 1 million characters. So a table sets which docs to read for each task so it opens only what it needs, each screen is built in one or two calls, and it takes only one screenshot when done and one after edits. It doesn't even open the commerce copy guidelines or glossary for admin work.

## Copy rules differ by screen

I split the copy rules by who the screen is for.

- **Commerce (for customers)**: Read the UX writing guidelines first. Buttons and labels use nouns or the "~하기" (do X) form, guidance and errors use the polite 해요체 (haeyo-che) register, and refunds, personal data, and terms use the formal 합니다체 (hamnida-che) register. Errors follow "what happened → why → what to do," and "what to do" is never left out. When translating, it checks the glossary and phrasing tables first, always fills in all 5 languages, and flags items it had to translate fresh because they weren't in the tables.
- **Admin (for operators)**: Follow the tone of the existing admin screens as-is. Don't switch to 해요체 and don't translate.

If you rewrite admin copy like commerce copy, each line may look friendlier, but tones get mixed within the same menu. I decided that for operators, consistency matters more than friendliness.

---

## Parting words

What I did most while building this skill wasn't writing docs. It was **cutting them down.** At first I tried to put in everything I knew. But the longer the docs, the less both models and people read them. So I split them so each task opens only the docs it needs, kept each piece of content in one place only, and wrote numbers instead of sentences.

Robot Jiyoung doesn't replace me. It quickly puts out the **default** for the decision I would have made, and asks about what it shouldn't decide. The final call still belongs to the people working together. I just wanted to leave behind the order I thought things through in, so they don't have to start every decision from scratch.
