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
description: The design system behind MAKESTAR commerce and admin. Designers, developers, and LLMs read the same rules, so anyone in the company can build screens that look like MAKESTAR.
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
  - "A company-wide AX order from the top. Internal tools pouring out of vibe coding, and agents that don't know the design system drawing screens to their own taste."
  - "Tokens, components, and guides for designers and developers. A design.md for agents. 2 designers, my share 70%."
  - "19 components and 215 semantic tokens. MAKESTAR's design, even on operations tools built without a designer."
lang: en
ref: makestar-design-system
permalink: /en/work/makestar-design-system/
---

{% include ai-notice.html %}

MAKESTAR Design System Vol.2 ties commerce and the operations admin together with one set of tokens and components. Every screen is built on it, from product detail pages on the [MAKESTAR official store](https://www.makestar.com/) to checkout, My Page, and the operations admin.

The system used to have two kinds of readers: designers and developers. Now it has a third. Everyone's AI agents.

## The day everyone started vibe coding

One day an AX wave hit the company. A new AX team appeared, and an AI Thursday study group met every week. Before long, work tools built through vibe coding were sprouting up all over the company.

That was good news. Except for the screens. Figma mockups disappeared, and each person's agent drew screens to its own taste. Some people didn't know we had a design system. Others knew and didn't think it mattered much.

MAKESTAR has 4 product designers. Two of us do most of the design system work. Two people can't review every tool in the company one by one. The rules had to reach people even where no designer was in the room.

## The homework we already had

There was an unsolved problem even before agents. A design system built by developers almost never passed design QA on the first try. This was worst for things that are hard to explain in words or in documents, like motion speed or the shape of a skeleton.

If rules are hard to hand over to people, handing them to agents is harder. So I organized the rules in two directions. A guide people can look at and play with. And documents an LLM can read and use to judge.

## Admin and commerce, two sets of rules

Most of what people in the company build is admin screens. So I locked the admin layout to a single type.

Commerce screens used to be designers-only territory. Then business teams got the ability to build event pages and promotions on their own. For customer-facing screens I allowed some layout freedom and locked the guidelines for components and panels instead.

Both kinds of screens follow three lines.

- Use each token only for what its name says.
- One primary CTA per screen.
- The primary CTA is painted in MAKESTAR's brand color.

<figure class="wide-figure ds-demo ds-col">
  <iframe src="{{ '/assets/work/ds/surface.html' | relative_url }}" title="Preview comparing the Consumer and Internal surfaces" loading="lazy" style="width:100%;height:760px;border:0;display:block"></iframe>
</figure>

## Tokens you pick by name

Tokens have two layers, palette and semantic, and components may use only semantic tokens. Semantic tokens center on text color (`fg`), background (`bg`), and line (`border`), and extend to surface, blanket, and shadow.

`--token-border-focused` is the border color for the focused state. You know where it goes just by reading the name. That helps people, but it matters even more for agents. Agents don't pick colors by looking at them. They pick by reading names.

<figure class="wide-figure ds-col">
  <a href="{{ '/assets/work/makestar-token-names.png' | relative_url }}"><img src="{{ '/assets/work/makestar-token-names.png' | relative_url }}" alt="The token naming structure from the MAKESTAR color guide, with examples of foreground, background, and focus border" loading="lazy"></a>
  <figcaption>Color token names are built around role, with brand and state appended where needed.</figcaption>
</figure>

## When 1px adds up

After color, the values we use most are padding and spacing. Spacing that is off by 1px here and there shows quickly once you line up a few screens. So, as with color, I set a scale first and turned the conditions for each step into tokens. Corner radius comes in 4, 8, 12, 16, and full round. Shadows go only on floating elements like tooltips, toasts, dropdowns, and dialogs.

<figure class="wide-figure ds-col">
  <div class="ds-shots">
    <a href="{{ '/assets/work/ds-objects/radius.png' | relative_url }}"><img src="{{ '/assets/work/ds-objects/radius.png' | relative_url }}" alt="The Radius page of the Figma object style guide, with examples and descriptions of components using 4, 8, 12, 16, and full-round radius" loading="lazy"></a>
    <a href="{{ '/assets/work/ds-objects/shadow.png' | relative_url }}"><img src="{{ '/assets/work/ds-objects/shadow.png' | relative_url }}" alt="The Drop Shadow page of the Figma object style guide, with examples of tooltips, toasts, dropdowns, and dialogs that use shadows, and the criteria for applying them" loading="lazy"></a>
  </div>
  <figcaption>The Radius and Drop Shadow pages of the Figma object style guide. Click an image to open the original.</figcaption>
</figure>

## Things words can't explain

Motion gave me the most trouble. "A bit smoother" means something different to everyone. So I pinned it down with numbers.

There are 4 easings and 4 duration steps. The default is 200ms. Entering uses `ease-out`, exiting uses `ease-in`, and changes to color or opacity alone use `linear`. Longer distances and larger elements get more time. Exits are shorter than entrances.

I set accessibility rules at the same time. For users who turn on reduced motion (`prefers-reduced-motion: reduce`), large movement, zoom, and parallax become an opacity fade or an instant change. Nothing flashes more than 3 times per second. Motion never carries meaning alone. A static cue like text, an icon, or color always comes with it.

<figure class="wide-figure ds-col">
  <div class="ds-shots ds-shots--one"><a href="{{ '/assets/work/ds-objects/motion.png' | relative_url }}"><img src="{{ '/assets/work/ds-objects/motion.png' | relative_url }}" alt="The Motion page of the Figma object style guide: four motion principles, four easing curves, and four duration steps" loading="lazy"></a></div>
  <figcaption>Principles, easings, and durations on the Motion page. The values are registered in the Figma variable collection Motion and referenced by components.</figcaption>
</figure>

The loading indicator depends on what you know. If you know the progress, use Progress. If you know the layout, use Skeleton. If you know neither, use Spinner. Anything that finishes within 0.3s shows nothing at all.

<figure class="wide-figure ds-col">
  <div class="ds-shots">
    <a href="{{ '/assets/work/ds-objects/skeleton.png' | relative_url }}"><img src="{{ '/assets/work/ds-objects/skeleton.png' | relative_url }}" alt="The Skeleton page of the Figma object style guide: text, circle, rectangle, rounded rectangle, and composite primitives" loading="lazy"></a>
    <a href="{{ '/assets/work/ds-objects/spinner.png' | relative_url }}"><img src="{{ '/assets/work/ds-objects/spinner.png' | relative_url }}" alt="The Spinner page of the Figma object style guide: structure, sizes, color tokens, placement, and usage conditions" loading="lazy"></a>
  </div>
  <figcaption>The Skeleton and Spinner pages, defining the primitive composition and the size, placement, and usage conditions.</figcaption>
</figure>

## Starting with the most-pressed button

I defined component states starting with the button, the one we use most. When `Cancel` and `Enter` sit side by side, only the primary action, `Enter`, is filled pink. When keyboard focus lands on it, the pink stays and a blue ring goes around the outside. You see what the primary action is and where you are, both at once.

<figure class="wide-figure ds-demo ds-col">
  <iframe src="{{ '/assets/work/ds/button.html' | relative_url }}" title="Preview of button states and tokens" loading="lazy" style="width:100%;height:520px;border:0;display:block"></iframe>
  <figcaption>Six button states by Type, Style, Size, and light/dark mode. Select a state to see the tokens applied, and press "Enter" to see the processing state. (<a href="{{ '/assets/work/ds/button.html' | relative_url }}">Open in a new window</a>)</figcaption>
</figure>

## The table people touch all day

The thing people handle longest in operations screens is the data table. I split the column resize boundary into a 3px visible line and a 16px area the pointer can grab. You can grab it precisely without making the table lines heavier. Sorting tracks header hover and sort direction separately. Cells are split by purpose: reading, selecting, input, and checking images.

<figure class="wide-figure ds-demo ds-col">
  <iframe src="{{ '/assets/work/ds/table.html' | relative_url }}" title="Preview of data table column resizing" loading="lazy" style="width:100%;height:440px;border:0;display:block"></iframe>
  <figcaption>Drag a column boundary to change its width, and click a header to change the sort direction.</figcaption>
</figure>

## A document for people, a document for LLMs

The web guide is made for people to look at and click around in. It is mostly previews and style code, so it is hard for an LLM to pick out just the rules.

So I split the documents. People write what needs judgment. Anything that can be built from the source is generated automatically. The only hand-written document is `design.md`. It holds selection criteria, prohibitions, and review criteria. Token values and component specs are regenerated as files whenever the source changes.

<figure class="wide-figure ds-table ds-col">
  <div class="scroll"><table><colgroup><col style="width:30%"><col style="width:46%"><col style="width:24%"></colgroup><thead><tr><th>File</th><th>Contents</th><th>How it is written</th></tr></thead><tbody><tr><td><code>llms.txt</code></td><td>Site guide for LLMs, file reading order</td><td>Auto-generated</td></tr><tr><td><code>design.md</code></td><td>Selection criteria, prohibitions and alternatives, review criteria</td><td><b>Hand-written</b></td></tr><tr><td><code>tokens.json</code> · <code>tokens.css</code></td><td>Color, typography, radius, and spacing values</td><td>Generated from token source</td></tr><tr><td><code>components.json</code></td><td>Component list, properties, usage examples, mapping between design and code property names</td><td>Generated from component specs</td></tr><tr><td><code>icons.json</code></td><td>List of icon names</td><td>Generated from the icon set</td></tr></tbody></table></div>
  <figcaption>The 6 files provided to LLMs. <code>design.md</code> is the only hand-written document; the rest are regenerated whenever the source changes.</figcaption>
</figure>

Even with separate files, values written into `design.md` could drift from the source. So the top of `llms.txt` lists where each item's source lives, and says flatly that the source wins when the two disagree.

I also looked at serving all this through an MCP server. Connecting and configuring it was a high bar for people new to LLMs. So I shipped static files that an agent can read as soon as you hand it a URL.

## 2 billion tokens

`design.md` has 15 sections: surfaces, color, spacing, typography, radius, buttons, motion, icons, accessibility, and more. If an agent reads all of it every time, it also reads rules that have nothing to do with the task, and that eats a terrifying amount of tokens. One day I looked and found 2 billion tokens piled up.

{% include figure.html src="/assets/work/ds/token-cost-chat.png" alt="A message in the company messenger: Wow! Cheaper than designer tokens!" width="narrow" iw=580 ih=108 %}

So I put an Agent Rules Card with 7 rules at the very top of the document, and agents always read only that. These rules apply to every screen with no exceptions: no reimplementation, semantic tokens only, fixed state colors, light mode first, and no gradients or overriding package components. The other sections load only when needed.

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

## "Where possible" is a permission slip

My first rules had phrases like "avoid where possible" mixed in. People read the context and decide. An LLM reads it as permission to make an exception.

So I turned every soft recommendation into a pass condition. I wrote rules that can be judged by numbers, like "exactly 1 pink CTA per screen" and "buttons on touch screens at least 48px". Every prohibition gets an alternative after `→`. Break a prohibition (✗) and it is rejected. Meet a requirement (✓) and it passes. When a call is unclear, the stricter reading wins. Only values written in the component specs count as exceptions.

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

## Screens made without a designer

The design system now has 19 components and 215 semantic tokens. Interaction states that mockups never covered are defined as 6 states per component. Admin and commerce have different densities, and they live in one system through shared rules plus rules for each surface.

Below is an operations tool the Business Operations team built without a designer. The sidebar, tabs, search field, and data table all come from the system.

{% include figure.html src="/assets/work/makestar-ds-ops-tool.png" alt="The customer notes screen of the inventory allocation tool built by the Business Operations team, made up of a sidebar, tabs, a search field, and a data table, with customer information blurred" caption="The customer notes screen of the operations tool the Business Operations team built without a designer." width="text" zoom=true iw=2880 ih=1800 %}

Designers see the rules in Figma, developers in the web guide, and agents in `design.md`. They are the same rules. [MAKESTAR Design System guide](https://makestar-ds-docs.vercel.app/) · [design.md](https://makestar-ds-docs.vercel.app/design.md)

## What I took away

**Agents read names.** Token names that say what they are for made a bigger difference for agents than for people.

**Split what is always read from what is read on demand.** The only thing an agent reads every time is the 7 rules at the top. It saves tokens, and the rules that must hold never get skipped.

**A recommendation is not a rule.** "Where possible" is kind to people. For agents it was a loophole. Rules get followed when they can be judged.

The story of building the first code library is in [Building the Design System]({{ '/blog/design-system/' | relative_url }}) (in Korean).

<script>
addEventListener('message', e => {
  const h = e.data && e.data.dsHeight;
  if (h) document.querySelectorAll('.ds-demo iframe').forEach(f => { if (f.contentWindow === e.source) f.style.height = h + 'px'; });
});
</script>
