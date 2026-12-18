---
title: "Robot Jiyoung"
date: 2026-12-04
layout: post
series_tag: with LLM
card_title: "Robot Jiyoung"
show_card_description: true
description: A Claude skill that thinks and decides the way I do, so my colleagues can make screens and reach better decisions and proposals without me. Here is how I left behind its principles, past decisions, screen rules and copy guidelines.
cover: /assets/ai-covers/robot-jiyoung.png
cover_alt: "Three cards on a black background: an 'Option A? Option B?' question with a [Needs confirmation] tag, an admin screen skeleton, and spacing bars for 24, 16, 12, 8 and 4"
order: 11
kind: lab
card_year: "2026"
tags: ["with LLM"]
lang: en
ref: robot-jiyoung
permalink: /en/blog/robot-jiyoung/
---
{% include ai-notice.html %}

> Vibe coding series, part 7 of 7

Before leaving the team, I wanted to leave something behind. Figma files and design system docs keep the screens and components. They do not keep the decisions, such as why a screen was drawn that way or why it has only one button. A design system can express some of this, but it was hard to capture every decision made along the way.

So I built a Claude skill that thinks and decides the way I do, Robot Jiyoung (`robot-jiyoung`), and left it to my colleagues. Its purpose is to let them make screens that follow the MAKESTAR design system, and make design decisions and proposals, without me.

<figure class="design-detail">
  <a href="{{ '/assets/work/robot-jiyoung-first-use.webp' | relative_url }}" aria-label="View full size: a colleague shares a copy proposal table made with Robot Jiyoung on the company messenger and trades comments"><img src="{{ '/assets/work/robot-jiyoung-first-use.webp' | relative_url }}" alt="A colleague shares a copy proposal table made with Robot Jiyoung on the company messenger and trades comments" loading="lazy"></a>
  <figcaption>A colleague sharing the first copy proposal they made with Robot Jiyoung. The response was that it was clear because it named who needs to confirm each item. Colleague names are hidden.</figcaption>
</figure>

## What the skill contains

<figure class="wide-figure ds-table ds-table--stack">
  <div class="scroll"><table><colgroup><col style="width:30%"><col style="width:70%"></colgroup><thead><tr><th>Location</th><th>Contents</th></tr></thead><tbody>
  <tr><td><code>SKILL.md</code></td><td>Mode selection, which docs to read for each task, 10 absolute rules, task order, things it does not do</td></tr>
  <tr><td><code>references/principles.md</code></td><td>8 decision principles and the things it must always ask about</td></tr>
  <tr><td><code>references/decisions.md</code></td><td>A casebook of decisions and corrections I actually made</td></tr>
  <tr><td>9 other docs in <code>references/</code></td><td>Spacing, sizes, radii, text styles, screen structure, screen IDs, flowcharts, formats for screen descriptions (notes) and change logs, commerce copy guidelines</td></tr>
  <tr><td><code>references/glossary/</code></td><td>A 5-language glossary and phrasing tables (4 CSVs)</td></tr>
  <tr><td><code>references/layout/</code></td><td>4 base layout images: shell, panel, tabs and search, table</td></tr>
  <tr><td><code>assets/prototype/</code></td><td>CSS carrying the design system values, plus an admin starter file</td></tr>
  <tr><td><code>scripts/</code></td><td>Prototype build and check scripts, a set of Figma helper functions, and a label-applying plugin</td></tr>
  </tbody></table></div>
</figure>

## Three modes chosen by the request

I expected my colleagues' requests to Robot Jiyoung to fall into three kinds: make a screen, show a quick draft without Figma, or weigh in on a decision. The skill reads the first request and picks one mode.

<figure class="wide-figure ds-table ds-table--stack">
  <div class="scroll"><table><colgroup><col style="width:16%"><col style="width:42%"><col style="width:42%"></colgroup><thead><tr><th>Mode</th><th>When the request is</th><th>Output</th></tr></thead><tbody>
  <tr><td>Decision</td><td data-label="When the request is">"What should we do?", "Option A or B?", copy, policy or UI calls, PRD reviews</td><td data-label="Output">An answer, the number of the principle behind it, and <code>[Needs confirmation]</code> questions. No screens</td></tr>
  <tr><td>Prototype</td><td data-label="When the request is">No Figma file, or "quickly", "in HTML"</td><td data-label="Output">A single HTML file with screen IDs, descriptions and a change log</td></tr>
  <tr><td>Figma</td><td data-label="When the request is">There is a Figma file or URL</td><td data-label="Output">Figma screens assembled from design system components, plus a flowchart</td></tr>
  </tbody></table></div>
</figure>

When a request is unclear, it does not ask. It builds a prototype first and adds one line: "Want me to move this to Figma?" Putting out something visible first makes the next exchange faster than trading questions. The tools differ, but the output format is the same. Prototypes also carry the same screen IDs, screen descriptions and change logs as Figma screens.

## Decision principles

I turned "how would Jiyoung decide?" into a list of questions and answered them myself. I moved those answers into the guidelines without editing them.

<figure class="wide-figure ds-table ds-table--stack ds-table--num">
  <div class="scroll"><table><colgroup><col style="width:6%"><col style="width:94%"></colgroup><thead><tr><th>#</th><th>Principle</th></tr></thead><tbody>
  <tr><td>1</td><td>Always put the customer experience first.</td></tr>
  <tr><td>2</td><td>Consider development cost first, but if the gap between development cost and ease of use is small, always favor ease of use.</td></tr>
  <tr><td>3</td><td>Keep existing screens consistent. If something has to change, ask.</td></tr>
  <tr><td>4</td><td>Cases not covered in the PRD go in as [Proposal].</td></tr>
  <tr><td>5</td><td>If the request does not really solve the problem, propose an alternative alongside it.</td></tr>
  <tr><td>6</td><td>Do not draw separate states or cases that are just text changes.</td></tr>
  <tr><td>7</td><td>Check the guidelines for copy.</td></tr>
  <tr><td>8</td><td>Keep branching for languages and countries to a minimum, but ask about development cost first.</td></tr>
  </tbody></table></div>
</figure>

The principles are numbered so it is clear which one to follow when two conflict, and so the person receiving the result can check the reason right away. Every time Robot Jiyoung makes a decision, it writes down the number of the principle behind it.

Principles 2 and 5 hold the way I used to work. When it is unclear whether the cost difference is large or small, it does not pick one side. It puts out both options and marks the cost difference. When a request does not seem to solve the problem, it still does not refuse. It first puts out an option built as requested, then adds an alternative and the reason beside it.

## What it asks instead of deciding

Policy, payments, personal data, terms, changes to existing screen patterns and separate screens per country are things a designer should not decide alone. In these cases Robot Jiyoung asks instead of deciding. The work does not stop, though. It draws one default option chosen by the principles and posts the question in a fixed format.

```text
[Needs confirmation] {what}
- Default: {option chosen by the principles}. Reason: {principle number}
- Alternative: {if any}
- Impact: {customers / operations / development}
```

If it only left a question and stopped, there would be nothing to look at until the answer came. With a default in place, a developer only has to say that it works as is, or to go with the alternative.

## The decision casebook

Far more decisions could not be answered by principles, such as whether a panel radius should be 12 or 16. So in `decisions.md` I collected decisions and corrections I actually made, in the order of situation, decision and reason. When a similar situation comes up, Robot Jiyoung looks in the casebook before the principles.

The casebook has two rules. It does not invent a reason for a case where none was recorded, because a judgment I never made would then be left under my name. When the same kind of correction happens twice, it becomes a principle. Fonts went this way. I once corrected it to link new text to design system text styles, and when I had to make the same correction again, I turned it into a separate font rules doc.

After I leave, when colleagues correct a result, the correction is added to the casebook one line at a time, and if it repeats, it becomes a principle.

I also wrote down what I used to fix on sight. Spacing uses only 24, 16, 12, 8 and 4, and spacing with the same role uses the same value across the whole screen. Screen descriptions are 3 to 5 lines per item, and the same description is written only once. If four or more buttons of the same level sit side by side on one screen, one primary action is chosen and the rest move to secondary buttons, an overflow menu or row actions.

## Screen rules and checks

Even when the decision is right, colleagues have to fix the result again if it does not look like a screen I made. So the screen rules start with not creating new styles. Screens are assembled only from the templates and the design system's components, styles and variables.

The rules are written as numbers. Spacing uses only 24, 16, 12, 8 and 4, and sizes and positions use no odd numbers or decimals (the only exception is a 1px line). Radii are 4 for badges and checkboxes, 8 for buttons and inputs, 12 for dropdowns and 16 for panels and dialogs. Colors use only variables, and static panels get no shadows. If a rule says "about right," the model reads it differently each time.

Checks use numbers too. When a Figma screen is done, a check function counts spacing outside the rules, odd values, and colors and text styles that are not linked. It is finished only when all counts are 0. For prototypes, the build script merges the CSS into one file and counts disallowed spacing values, odd sizes, hard-coded colors and fonts, and shadows.

## Different copy standards for different screens

Commerce screens are seen by customers, so the skill reads the UX writing guidelines first. Buttons and labels use nouns or "do X" forms, notices and errors use the polite haeyo style, and refunds, personal data and terms use the formal hamnida style. Error messages state what happened, why it happened and what to do, in that order, and never leave out the last part. For translation, it checks the glossary and phrasing tables first and fills in all 5 languages, and marks items that were newly translated because they were not in the tables.

Admin screens are seen by operators, so the skill follows the copy tone of the existing admin. It does not switch to the haeyo style and does not translate. Changing admin copy to the commerce style would mix tones within the same menu.

## Why I cut the docs down

Most of my time on this skill went into cutting docs down. At first I tried to put in everything I knew. The longer the docs, the more tokens the model had to read and the more often it missed guidelines. So I split the docs so each task reads only what it needs, kept each piece of content in one place, and wrote numbers instead of sentences.

Robot Jiyoung quickly puts out a default for the decision I would have made, and asks about what should not be decided alone. The final decision belongs to the people working on it. So they do not have to make that decision from scratch, I left behind the order in which I thought.
