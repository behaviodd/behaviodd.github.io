---
layout: project
title: A design system shared by designers, developers, and LLMs
company: MAKESTAR
period: 2025–2026
role: Design tokens, components, and guidelines (team of 2 designers)
order: 1
card_year: "2025~2026"
cover: /assets/work/makestar-ds-cover.png
zoom_cover: true
cover_alt: The Button page of the MAKESTAR design system guide and the Agent Rules Card in design.md
description: The design system used across MAKESTAR commerce and admin. Designers, developers, and even LLMs read the same rules, so everyone in the company can build one product together.
tags: ["with LLM", "Design system"]
tint: blue
# List thumbnail: cycles through three sets — color tokens → states → components (SVG, stays sharp when zoomed)
thumb_cycle:
  - ["/assets/work/ds-thumb/color-1.svg", "/assets/work/ds-thumb/color-2.svg", "/assets/work/ds-thumb/color-3.svg"]
  - ["/assets/work/ds-thumb/state-1.svg", "/assets/work/ds-thumb/state-2.svg", "/assets/work/ds-thumb/state-3.svg"]
  - ["/assets/work/ds-thumb/shape-1.svg", "/assets/work/ds-thumb/shape-2.svg", "/assets/work/ds-thumb/shape-3.svg"]
cover_alt_cycle: Pink, blue, and purple color tokens; default, focused, and disabled button states; chip, input, and card components
frame: /assets/frames/makestar-design-system.jpg
tldr:
  - "A company-wide AX order (of sorts) comes down. Everyone starts 'vibe coding' with Codex and Claude Code, and in-house 'convenience tools' pop up everywhere. Can we keep the design of all those tools truly MAKESTAR?"
  - "I built design tokens, components, and usage guidelines for designers, developers, and everyone's agents. Agents get a design.md file; makers get token and component specs. (Team of 2 designers, my share about 70%)"
  - "I published well-organized token specs, the most-used components, and design guidelines as files. As a result, even tools built by people outside the product organization ship with MAKESTAR's design."
lang: en
ref: makestar-design-system
permalink: /en/work/makestar-design-system/
---

{% include ai-notice.html %}

## Overview

MAKESTAR Design System Vol.2 brings commerce and the operations admin under one set of tokens and components. It is applied to every product, from product detail pages (PDP) on the [MAKESTAR official store](https://www.makestar.com/) to checkout, My Page, and the operations admin.

Then one day, an AX wave swept through the company. An AX team was formed, and a weekly AI Thursday study started so people could make full use of agents. Soon, internal work tools built through 'vibe coding', each made for its maker's own convenience, began popping up everywhere. We had four product designers, and only two of us mainly worked on the design system. Could two people stop the 'ugly' vibe coding of the whole company? How far should a product designer go?

## Problem

### Screens built without a designer (the biggest problem)

As AX spread and the company actively encouraged LLM use, people outside product development started building prototypes and automation tools with LLMs to try their own ideas. The Figma mockups we used to explain designs disappeared, and each person's AI agent turned out products and tools full of its owner's taste. Some people had no idea a design system existed, and others didn't think it mattered much. We needed a way to state our design rules explicitly.

### Developers and designers see things differently

In a product organization where designers and developers seem fated to fight and only the winning design survives, a design system implemented by developers rarely(?) fits a designer's picture perfectly. It almost never passes design QA on the first try. On top of that, things like motion speed, movement, and skeletons were hard to explain well in words or in documents.

## Process

### 1. Separating shared standards from surface-specific ones

Most people in the company work in admin screens, so I first fixed the admin structure (layout) to a single type. (At that point, commerce screens were still a sanctuary only designers could change.) Then business teams could try things on their own, like customer-facing event pages and promotions. So for customer-facing products, I loosened layout freedom to some extent but fixed the guidelines for components and panels, so every page still carries MAKESTAR's design philosophy.

Beyond that, three rules became shared standards.

**Shared standards**

- Use each token only for what its name says.
- Show only one primary CTA per screen.
- The primary CTA always uses MAKESTAR's brand color.

<figure class="wide-figure ds-demo ds-col">
  <iframe src="{{ '/assets/work/ds/surface.html' | relative_url }}" title="Preview comparing the Consumer and Internal surfaces" loading="lazy" style="width:100%;height:760px;border:0;display:block"></iframe>
</figure>

### 2. Token names based on usage

Design tokens have two layers, palette and semantic, and components are only allowed to use semantic tokens. Semantic tokens start with foreground (`fg`), background (`bg`), and line (`border`), plus elements such as surface, blanket, and shadow. For example, `--token-border-focused` is the border color in the focused state. The name alone tells you what a token is for, and it stays easy to read when dark mode or new themes are added later.

<figure class="wide-figure ds-col">
  <a href="{{ '/assets/work/makestar-token-names.png' | relative_url }}"><img src="{{ '/assets/work/makestar-token-names.png' | relative_url }}" alt="The token naming structure from the MAKESTAR color guide, with examples of foreground, background, and focus border" loading="lazy"></a>
  <figcaption>Color token names are built around role, with brand and state appended where needed.</figcaption>
</figure>

### 3. Standards for padding and spacing, corners, motion, and loading

After color, the values we use most are padding and spacing. On a single screen the differences look small, but when spacing that differs by 1px piles up across screens, consistency breaks down. So, as with color tokens, I set a scale first and turned the usage conditions for each step into token values.

<figure class="wide-figure ds-col">
  <div class="ds-shots">
    <a href="{{ '/assets/work/ds-objects/radius.png' | relative_url }}"><img src="{{ '/assets/work/ds-objects/radius.png' | relative_url }}" alt="The Radius page of the Figma object style guide, with examples and descriptions of components using 4, 8, 12, 16, and full-round radius" loading="lazy"></a>
    <a href="{{ '/assets/work/ds-objects/shadow.png' | relative_url }}"><img src="{{ '/assets/work/ds-objects/shadow.png' | relative_url }}" alt="The Drop Shadow page of the Figma object style guide, with examples of tooltips, toasts, dropdowns, and dialogs that use shadows, and the criteria for applying them" loading="lazy"></a>
  </div>
  <figcaption>The Radius and Drop Shadow pages of the Figma object style guide. Click an image to open the original.</figcaption>
</figure>

For motion, I defined 4 easings and 4 duration steps based on four principles: purpose, natural acceleration and deceleration, not getting in the way of work, and consistency. The core rule is an asymmetry: `ease-out` for entering and `ease-in` for exiting, with `linear` for transitions that change only color and opacity. The default duration is 200ms, longer in proportion to distance and size, and exits are always shorter.

I set accessibility standards as well. With `prefers-reduced-motion: reduce`, large movement, zoom, and parallax are replaced with opacity or instant transitions, and flashing is limited to three times per second or less. Motion never carries meaning on its own; static cues such as text, icons, and color come with it.

<figure class="wide-figure ds-col">
  <div class="ds-shots ds-shots--one"><a href="{{ '/assets/work/ds-objects/motion.png' | relative_url }}"><img src="{{ '/assets/work/ds-objects/motion.png' | relative_url }}" alt="The Motion page of the Figma object style guide: four motion principles, four easing curves, and four duration steps" loading="lazy"></a></div>
  <figcaption>Principles, easings, and durations on the Motion page. The values are registered in the Figma variable collection Motion and referenced by components.</figcaption>
</figure>

The loading indicator depends on what we know. If progress is known, use Progress; if the layout is known, use Skeleton; if neither, use Spinner. Tasks that finish within 0.3 seconds show nothing.

<figure class="wide-figure ds-col">
  <div class="ds-shots">
    <a href="{{ '/assets/work/ds-objects/skeleton.png' | relative_url }}"><img src="{{ '/assets/work/ds-objects/skeleton.png' | relative_url }}" alt="The Skeleton page of the Figma object style guide: text, circle, rectangle, rounded rectangle, and composite primitives" loading="lazy"></a>
    <a href="{{ '/assets/work/ds-objects/spinner.png' | relative_url }}"><img src="{{ '/assets/work/ds-objects/spinner.png' | relative_url }}" alt="The Spinner page of the Figma object style guide: structure, sizes, color tokens, placement, and usage conditions" loading="lazy"></a>
  </div>
  <figcaption>The Skeleton and Spinner pages, defining the primitive composition and the size, placement, and usage conditions.</figcaption>
</figure>

### 4. Defining button interaction states

I started with buttons, the most used component. When `Cancel` and `Enter` sit side by side, only the primary action, `Enter`, is filled with pink. When keyboard focus moves onto it, the pink fill stays and a blue ring is added outside, showing the primary action and the current focus at the same time.

<figure class="wide-figure ds-demo ds-col">
  <iframe src="{{ '/assets/work/ds/button.html' | relative_url }}" title="Preview of button states and tokens" loading="lazy" style="width:100%;height:520px;border:0;display:block"></iframe>
  <figcaption>Six button states by Type, Style, Size, and light/dark mode. Select a state to see the tokens applied, and press "Enter" to see the processing state. (<a href="{{ '/assets/work/ds/button.html' | relative_url }}">Open in a new window</a>)</figcaption>
</figure>

### 5. Separating visual elements from interaction areas in the data table

The data table in operations screens is a component people work with over and over. The column resize boundary is split into a 3px visible line and a 16px pointer area, so it is easy to grab without making the table lines heavier. Sorting manages header hover and sort direction (unsorted, ascending, descending) as separate properties, and cells are split into types by purpose: reading, selecting, input, and checking images.

<figure class="wide-figure ds-demo ds-col">
  <iframe src="{{ '/assets/work/ds/table.html' | relative_url }}" title="Preview of data table column resizing" loading="lazy" style="width:100%;height:440px;border:0;display:block"></iframe>
  <figcaption>Drag a column boundary to change its width, and click a header to change the sort direction.</figcaption>
</figure>

### 6. Separate documents for people and LLMs

The web guide is made for people to look at, play with, and understand, so it is heavy on previews and style code. That makes it hard for an LLM to pull out just the rules.

So I separated what needs judgment from what can be generated from the source. `llms.txt` tells the LLM which files to read in what order, and token values and component specs are generated from the source as files. The only hand-written document is `design.md`, which holds selection criteria, prohibitions, and review criteria, keeping the room for drift between hand-written docs and the source as small as possible.

<figure class="wide-figure ds-table ds-col">
  <div class="scroll"><table><colgroup><col style="width:30%"><col style="width:46%"><col style="width:24%"></colgroup><thead><tr><th>File</th><th>Contents</th><th>How it is written</th></tr></thead><tbody><tr><td><code>llms.txt</code></td><td>Site guide for LLMs, file reading order</td><td>Auto-generated</td></tr><tr><td><code>design.md</code></td><td>Selection criteria, prohibitions and alternatives, review criteria</td><td><b>Hand-written</b></td></tr><tr><td><code>tokens.json</code> · <code>tokens.css</code></td><td>Color, typography, radius, and spacing values</td><td>Generated from token source</td></tr><tr><td><code>components.json</code></td><td>Component list, properties, usage examples, mapping between design and code property names</td><td>Generated from component specs</td></tr><tr><td><code>icons.json</code></td><td>List of icon names</td><td>Generated from the icon set</td></tr></tbody></table></div>
  <figcaption>The 6 files provided to LLMs. <code>design.md</code> is the only hand-written document; the rest are regenerated whenever the source changes.</figcaption>
</figure>

### 7. Read values from one source only

Even with separate files, if `design.md` carried its own values, they could clash with the source and give birth to something else entirely(?). So the top of `llms.txt` lists where each item's source lives, and states that when `design.md` and the source disagree, the source wins.

### 8. Always-on rules and sections loaded on demand

`design.md` has 15 sections, including surfaces, color, spacing, typography, radius, buttons, motion, icons, and accessibility. Making the LLM read all of it every time means reading rules that have nothing to do with the task at hand, and that eats a frightening number of tokens. (One day we found 2 billion tokens piled up.)

{% include figure.html src="/assets/work/ds/token-cost-chat.png" alt="A message in the company messenger: Wow! Cheaper than designer tokens!" width="narrow" iw=580 ih=108 %}

So I put an Agent Rules Card of 7 rules at the very top of the document and had the LLM always read only that part. These are the rules that apply to every screen without exception: no reimplementation, semantic tokens only, fixed state colors, light mode first, and no gradients or overriding package components.

<details markdown="1" open>
<summary><b>Excerpt from design.md</b>: the always-loaded Agent Rules Card</summary>

````markdown
> ## ⚡ Agent Rules Card — always load only this (the rest when needed)
>
> 1. **Import, don't reimplement.** UI = a composition of package components.
>    Don't build new local components that overlap DS exports.
> 2. **Semantic tokens only.** No direct hex or palette (`--color-*`).
>    Color only through `--token-fg-*` · `--token-bg-*` · `--token-border-*`.
> 3. **Fixed state colors.** Focused=Blue (`--token-border-focused`).
>    Brand1 pink solid CTA: **1 per screen**.
>
> …(4 Light first · 5 Prohibited · 6 Radius & icons · 7 Surfaces omitted)
````

</details>

### 9. Writing rules that can be judged pass or fail

Early rules mixed in advisory phrases like 'avoid where possible'. People judge these from context, but an LLM can read them as permission for exceptions.

So I turned every advisory phrase into a pass condition. Rules are written so they can be judged by numbers, like 'exactly 1 pink CTA per screen' and 'buttons on touch screens at least 48px', and every prohibition is followed by an alternative after `→`. An enforcement convention at the top of the document says breaking a prohibition (✗) means rejection and a requirement (✓) is a pass condition. When a call is unclear, the stricter reading wins, and only values defined in component specs count as exceptions.

<details markdown="1" open>
<summary><b>Excerpt from design.md</b>: required and prohibited items in the Surfaces section</summary>

````markdown
**✓ DO — required**
- Use the default size, navigation, and modal for the surface
  (Consumer=BottomSheet·xl, Internal=Dialog·md).

**✗ DON'T — rejected if violated**
- Desktop density on Consumer (md buttons, multiple CTAs). → xl, single CTA.
- Mobile-only patterns on Internal (BottomSheet as the default desktop modal). → Dialog.
````

</details>

<figure class="wide-figure ds-demo ds-col">
  <iframe src="{{ '/assets/work/ds/designmd.html' | relative_url }}" title="Preview of a design.md review example" loading="lazy" style="width:100%;height:720px;border:0;display:block"></iframe>
</figure>

I also considered serving the same information through an MCP server, but the connection and setup steps were too high a barrier for people new to LLMs. So I shipped them as static files that anyone can read just by passing along a URL.

## Results

The current design system has 19 components and 215 semantic tokens. Interaction states missing from mockups are now defined as 6 states per component, and the two surfaces with different density share one system, split into shared and surface-specific standards. In work without a designer, `design.md` provides the selection criteria, and files generated from the source provide values and component specs.

{% include figure.html src="/assets/work/makestar-ds-ops-tool.png" alt="The customer notes screen of the inventory allocation tool built by the Business Operations team, made up of a sidebar, tabs, a search field, and a data table, with customer information blurred" caption="The customer notes screen of the operations tool the Business Operations team built without a designer." width="text" zoom=true iw=2880 ih=1800 %}

Designers check Figma, implementers check the web guide, and LLMs check `design.md`, and all of them see the same states and rules. [MAKESTAR Design System guide](https://makestar-ds-docs.vercel.app/) · [design.md](https://makestar-ds-docs.vercel.app/design.md)

## Limitations and next steps

- Document-based rules depend on whether the LLM follows them. Rules that can be checked mechanically, such as hard-coded color values, will move to automated checks like lint.
- There is no metric yet for how well the rules are followed. I plan to set a quantitative baseline, for example by counting violations.

The process of first building the code library is written up in [Building the Design System]({{ '/blog/design-system/' | relative_url }}) (in Korean).

<script>
addEventListener('message', e => {
  const h = e.data && e.data.dsHeight;
  if (h) document.querySelectorAll('.ds-demo iframe').forEach(f => { if (f.contentWindow === e.source) f.style.height = h + 'px'; });
});
</script>
