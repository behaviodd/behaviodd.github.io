---
layout: project
title: A design system written for both makers and LLMs
company: MAKESTAR
period: 2025–2026
role: Design tokens, components, and guidelines (team of 2 designers)
order: 1
card_year: "2025~2026"
cover: /assets/work/makestar-ds-cover.png
zoom_cover: true
cover_alt: The Button page of the MAKESTAR design system guide and the Agent Rules Card in design.md
description: I brought commerce and admin under one set of tokens and components, then split those decisions into a guide for people and a design.md for LLMs, so screens follow the same rules even where no designer is involved.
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
  - "Mockups only showed what a screen looks like before it is pressed, and once teams outside design and engineering began building screens with LLMs, results could differ from person to person."
  - "Built design tokens, components, and usage guidelines (team of 2 designers). Shipped the same decisions as a web guide for people and as design.md plus token and component specs for LLMs."
  - "Published 60+ semantic tokens and 19 components as 6 files LLMs can read directly. The operations tool the Business Operations team built without a designer follows the same rules."
lang: en
ref: makestar-design-system
permalink: /en/work/makestar-design-system/
---
{% include ai-notice.html %}

> Part 1 of the design system series. [Part 2]({{ '/en/work/makestar-ux-writing/' | relative_url }}) covers UX writing and translation guidelines for five languages.

## Overview

MAKESTAR Design System Vol.2 unifies the commerce pages (Consumer) and the operations admin (Internal) under one system of tokens and components. It is applied to the recommendation, event, shopping, and funding pages and the cart and checkout screens of the [MAKESTAR official store](https://www.makestar.com/). Two designers at the Design Center built it. I was responsible for designing the design tokens and UI components, and for writing and shipping the usage guidelines for each component.

There are three deliverables: the Figma library designers use, the web guide implementers refer to, and `design.md` plus the token and component spec files that LLMs read. This article covers how the screen standards were defined (1–5) and how those standards were shipped in a form LLMs can apply (6–10). The previews in this article are built with the guide's token values, and each state can be operated directly.

## Problem

### States not defined in mockups

Mockups did not show what to display while waiting for a response after a purchase or entry button is pressed, or whether to allow repeat clicks. Because mockups only show the default state, states such as keyboard focus, processing, and disabled were decided by implementers screen by screen.

### Two surfaces with different information density

Commerce users look for a single next action on mobile, while operators compare many rows on desktop. Even the same button needs a different size and modal pattern on each, so we first had to decide which standards to share across one system and which to split by surface.

### Screens built without a designer

After the company-wide AX transition, people outside engineering also began building prototypes with LLMs. When mockups were described in words, colors, spacing, and the number of buttons varied by author. A design system must guarantee the same result under the same conditions, but LLMs return different results to the same request, so a way to deliver rules explicitly was needed.

### Values duplicated across documents

When color and spacing values are copied into several documents, every value change creates inconsistencies between them. People ask for confirmation when they notice an inconsistency, but LLMs apply whatever value is written in the document, so outdated values end up on screen.

## Process

Steps 1–5 define recurring screen decisions as standards. Steps 6–10 ship those standards so LLMs can read and apply them.

### 1. Separating shared standards from surface-specific ones

The standards for reading state are shared, and only decisions about information density are split by surface. The default button height is 48px for Consumer and 40px for Internal, and when an extra choice is needed, mobile defaults to a bottom sheet and desktop defaults to a dialog. Tokens, state colors, one pink CTA per screen, and the blue focus ring apply identically to both surfaces.

<figure class="wide-figure ds-demo ds-col">
  <iframe src="{{ '/assets/work/ds/surface.html' | relative_url }}" title="Preview comparing the Consumer and Internal surfaces" loading="lazy" style="width:100%;height:760px;border:0;display:block"></iframe>
  <figcaption>A commerce screen and an operations screen built from the same buttons and tokens. Switch surfaces at the top, then press "Buy Now" and "Approve Settlement" to compare the bottom sheet and dialog behavior. (<a href="{{ '/assets/work/ds/surface.html' | relative_url }}">Open in a new window</a>)</figcaption>
</figure>

### 2. Token names based on usage

Tokens have three tiers: palette, semantic, and component. Components may only use semantic tokens, whose names include foreground (`fg`), surface (`bg`), line (`border`), and state. For example, `--token-border-focused` is the border color for the focused state. The name alone indicates its purpose, and in dark mode the same name maps to a different value. Implementers choose tokens by purpose, not by color value.

<figure class="wide-figure ds-col">
  <a href="{{ '/assets/work/makestar-token-names.png' | relative_url }}"><img src="{{ '/assets/work/makestar-token-names.png' | relative_url }}" alt="The token naming structure from the MAKESTAR color guide, with examples of foreground, background, and focus border" loading="lazy"></a>
  <figcaption>Color token names are built around role, with brand and state appended where needed.</figcaption>
</figure>

### 3. Standards for radius, shadow, motion, and loading

After color, the values decided most often were radius, shadow, and transition duration. The differences are small on any single screen, but they accumulate and reduce consistency across screens, so scales were set the same way as for color, with usage conditions stated for each step.

Radius was reduced to four steps (4, 8, 12, 16) plus full round, with a nesting rule as the basis: an inner element must be one step smaller than the element outside it. When a control (8) sits inside a container (12), the curves fit together; in the reverse case, the corners misalign.

Shadow was defined as the last means of separating elements. The order of priority is spacing → surface tone → 1px hairline → shadow, and there are only two shadow tokens: raised surface (`raised`) and overlay (`overlay`). Shadows apply only to temporarily appearing layers such as dropdowns, tooltips, dialogs, toasts, and bottom sheets, while static containers such as cards and input fields are separated by hairlines. In dark mode, shadow opacity is increased and the surface tone is raised one step.

<figure class="wide-figure ds-col">
  <div class="ds-shots">
    <a href="{{ '/assets/work/ds-objects/radius.png' | relative_url }}"><img src="{{ '/assets/work/ds-objects/radius.png' | relative_url }}" alt="The Radius page of the Figma object style guide, with examples and descriptions of components using 4, 8, 12, 16, and full-round radius" loading="lazy"></a>
    <a href="{{ '/assets/work/ds-objects/shadow.png' | relative_url }}"><img src="{{ '/assets/work/ds-objects/shadow.png' | relative_url }}" alt="The Drop Shadow page of the Figma object style guide, with examples of tooltips, toasts, dropdowns, and dialogs that use shadows, and the criteria for applying them" loading="lazy"></a>
  </div>
  <figcaption>The Radius and Drop Shadow pages of the Figma object style guide. Click an image to open the original.</figcaption>
</figure>

For motion, four easings and four duration steps were defined based on four principles: purpose, natural acceleration and deceleration, not interfering with the task, and consistency. The core rule is an asymmetry of `ease-out` for entering and `ease-in` for exiting, and `linear` is used for transitions that change only color or opacity. The default duration is 200ms; it increases in proportion to travel distance and size, and exits are set shorter.

Accessibility standards were set at the same time. Under `prefers-reduced-motion: reduce`, large movements, zooms, and parallax are replaced with an opacity transition or an instant change, and flashing is limited to 3 times per second or less. To avoid conveying meaning through motion alone, static cues such as text, icons, and color are always provided alongside it.

<figure class="wide-figure ds-col">
  <div class="ds-shots ds-shots--one"><a href="{{ '/assets/work/ds-objects/motion.png' | relative_url }}"><img src="{{ '/assets/work/ds-objects/motion.png' | relative_url }}" alt="The Motion page of the Figma object style guide: four motion principles, four easing curves, and four duration steps" loading="lazy"></a></div>
  <figcaption>Principles, easings, and durations on the Motion page. The values are registered in the Figma variable collection Motion and referenced by components.</figcaption>
</figure>

The loading indicator is chosen based on the information available. Progress is used when the progress is known, Skeleton when the layout is known, and Spinner when neither is known; nothing is shown for tasks that finish within 0.3 seconds. Skeletons are assembled from five primitives (text, circle, rectangle, rounded rectangle, and composite) to match the real layout (Stack, Grid), which prevents layout shift after loading. Only one spinner is allowed per screen, at 16px inline, 24px for content areas, and 32px for pages.

<figure class="wide-figure ds-col">
  <div class="ds-shots">
    <a href="{{ '/assets/work/ds-objects/skeleton.png' | relative_url }}"><img src="{{ '/assets/work/ds-objects/skeleton.png' | relative_url }}" alt="The Skeleton page of the Figma object style guide: text, circle, rectangle, rounded rectangle, and composite primitives" loading="lazy"></a>
    <a href="{{ '/assets/work/ds-objects/spinner.png' | relative_url }}"><img src="{{ '/assets/work/ds-objects/spinner.png' | relative_url }}" alt="The Spinner page of the Figma object style guide: structure, sizes, color tokens, placement, and usage conditions" loading="lazy"></a>
  </div>
  <figcaption>The Skeleton and Spinner pages, defining the primitive composition and the size, placement, and usage conditions.</figcaption>
</figure>

### 4. Defining button interaction states

States were defined starting with the most frequently used component, the button. When "Cancel" and "Enter" sit side by side, only the primary action, "Enter," is filled pink. When keyboard focus moves to it, the pink fill is kept and a blue ring is added outside, showing the primary action and the current focus at the same time. After a request is sent, a progress indicator replaces the label and repeat clicks are blocked during processing. As a result, the scope of review expanded from color matching to the feedback the user receives.

<figure class="wide-figure ds-demo ds-col">
  <iframe src="{{ '/assets/work/ds/button.html' | relative_url }}" title="Preview of button states and tokens" loading="lazy" style="width:100%;height:520px;border:0;display:block"></iframe>
  <figcaption>Six button states by Type, Style, Size, and light/dark mode. Select a state to see the tokens applied, and press "Enter" to see the processing state. (<a href="{{ '/assets/work/ds/button.html' | relative_url }}">Open in a new window</a>)</figcaption>
</figure>

### 5. Separating visual elements from interaction areas in the data table

The data table on operations screens is a component that is manipulated repeatedly. The column resize boundary was split into a 3px visible line and a 16px pointer hit area, which secures interaction accuracy without thickening the lines in the table. For sorting, the header hover state and the sort direction (unsorted, ascending, descending) are managed as separate properties, and cells are typed by purpose: reading, selecting, input, and viewing images.

<figure class="wide-figure ds-demo ds-col">
  <iframe src="{{ '/assets/work/ds/table.html' | relative_url }}" title="Preview of data table column resizing" loading="lazy" style="width:100%;height:440px;border:0;display:block"></iframe>
  <figcaption>Drag a column boundary to change its width, and click a header to change the sort direction. Turn on "Show grab area" to see the 16px interaction area. The data table is a work in progress. (<a href="{{ '/assets/work/ds/table.html' | relative_url }}">Open in a new window</a>)</figcaption>
</figure>

### 6. Separate documents for people and LLMs

The web guide is designed for people to understand by viewing and interacting, so previews and style code make up much of it, and it is hard for an LLM to extract only the rules. On the other hand, writing a separate rules document for LLMs would duplicate values in yet another place.

So content that requires judgment was separated from content that can be generated from source. `llms.txt` guides the order in which files are read, and token values and component specs are generated automatically from source as files. The only hand-written document is `design.md`, which holds selection criteria, prohibitions, and review criteria, minimizing the range in which hand-written documents can drift from source.

<figure class="wide-figure ds-table ds-col">
  <div class="scroll"><table><colgroup><col style="width:30%"><col style="width:46%"><col style="width:24%"></colgroup><thead><tr><th>File</th><th>Contents</th><th>How it is written</th></tr></thead><tbody><tr><td><code>llms.txt</code></td><td>Site guide for LLMs, file reading order</td><td>Auto-generated</td></tr><tr><td><code>design.md</code></td><td>Selection criteria, prohibitions and alternatives, review criteria</td><td><b>Hand-written</b></td></tr><tr><td><code>tokens.json</code> · <code>tokens.css</code></td><td>Color, typography, radius, and spacing values (light and dark)</td><td>Generated from token source</td></tr><tr><td><code>components.json</code></td><td>Component list, properties, usage examples, mapping between design and code property names</td><td>Generated from component specs</td></tr><tr><td><code>icons.json</code></td><td>List of icon names</td><td>Generated from the icon set</td></tr></tbody></table></div>
  <figcaption>The 6 files provided to LLMs. <code>design.md</code> is the only hand-written document; the rest are regenerated whenever the source changes.</figcaption>
</figure>

### 7. Stating the source of truth

Even with separate files, any numbers left in `design.md` can drift from source. So the beginning of the document states the source of truth for each item and specifies that the source takes precedence when the document and source differ. Token values are owned by the token source, component properties by the component types and `components.json`, and usage rules by `design.md`.

The order of priority when rules conflict was defined as well. When button values change, the document does not need to be updated, and declaring the surface (Consumer or Internal) at the start of a task determines the default size, information density, and modal pattern together.

<figure class="wide-figure ds-table ds-col">
  <div class="scroll"><table><colgroup><col style="width:30%"><col style="width:44%"><col style="width:26%"></colgroup><thead><tr><th>Item</th><th>Source of truth</th><th>Role of design.md</th></tr></thead><tbody><tr><td>Token values (color, typography, radius, spacing)</td><td>Token source (identical to Figma Vol.2) → <code>tokens.json</code> · <code>tokens.css</code></td><td>Rules and references</td></tr><tr><td>Component API (properties, variants, events)</td><td>Component types · guide API sections · <code>components.json</code></td><td>Summary and mapping table</td></tr><tr><td>Usage rules (conditions, reasons, prohibitions)</td><td><b>design.md</b></td><td>—</td></tr></tbody></table></div>
  <figcaption>The source-of-truth table at the top of <code>design.md</code>. When rules conflict, they apply in the order accessibility and safety → tokens and scales → Do/Don't → component API → visual preference.</figcaption>
</figure>

### 8. Always-on rules and selectively loaded sections

`design.md` consists of 15 sections, including surfaces, color, spacing, typography, radius, buttons, motion, icons, and accessibility. Having the LLM read the whole document every time fills the context with rules unrelated to the current task.

Accordingly, an Agent Rules Card of 7 rules was placed at the very top of the document, and the LLM loads only this part at all times. These are items that apply to every screen without exception: no reimplementation, semantic tokens only, fixed state colors, light mode first, and no gradients or redefinition of package components. The document states that the remaining sections (Setup, Components, Recipes, Surfaces, Tokens, Accessibility, Automation) are referenced only for the relevant task.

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

### 9. Rule sentences that can be judged

The early rules included advisory phrasing such as "avoid where possible." People judge such phrasing from context, but LLMs can interpret it as permission for exceptions.

All advisory phrasing was rewritten as pass conditions. Rules are written so they can be judged numerically, such as "exactly 1 pink CTA per screen" and "buttons on touch screens 48px or larger," and every prohibition is followed by an alternative marked with `→`. An enforcement clause at the front of the document states that violating a prohibition (✗) means rejection and that requirements (✓) are pass conditions; when a judgment is ambiguous, the stricter side applies, and only exceptions defined in the component specs are accepted. How to fix a rejected implementation can be found directly in the document.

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
  <figcaption>An example comparing a product card before and after applying the design.md rules. Select an item to see the code and screen area that violated that rule. (<a href="{{ '/assets/work/ds/designmd.html' | relative_url }}">Open in a new window</a>)</figcaption>
</figure>

### 10. Verifying that the files alone are enough

Before release, the 6 files were checked against one criterion: whether an LLM can apply the design system using only the site's files. The existing guide was centered on design specs, so composing screens from tokens was possible, but information needed for code implementation was missing in three places.

Using the tokens required installing a package and building; some properties had different names in the documentation and the code; and component properties were scattered across the screen code of each page. To address this, `tokens.css`, usable with a single `<link>` line, was added, and only the properties with differing names were organized as a mapping table in `components.json`. The properties and usage examples of the 19 components were consolidated into a single JSON file, and both the guide pages and `components.json` reference that same file, so the page specs and the LLM specs cannot drift apart.

<figure class="wide-figure ds-table ds-col">
  <div class="scroll"><table><colgroup><col style="width:36%"><col style="width:64%"></colgroup><thead><tr><th>Missing information</th><th>Fix</th></tr></thead><tbody><tr><td>Using tokens required package installation and a build</td><td>Added <code>tokens.css</code>. A single <code>&lt;link&gt;</code> line enables <code>var(--token-*)</code> without a build; dark mode switches with <code>.dark</code> on an ancestor element</td></tr><tr><td>Property names differ between documentation and code<br><small>e.g., Tabs <code>items</code>·<code>onChange</code> ↔ <code>children</code>·<code>onValueChange</code></small></td><td>Only the properties with differing names are organized as a mapping table in <code>components.json</code></td></tr><tr><td>Component properties scattered across each page's screen code</td><td>Properties and usage examples of 19 components consolidated into one JSON file, referenced by both the guide pages and <code>components.json</code></td></tr></tbody></table></div>
  <figcaption>The 3 gaps found by checking whether the files alone are enough, and how each was addressed.</figcaption>
</figure>

Providing the same information through an MCP server was also considered, but it requires connection and setup steps, which raised the barrier for members unfamiliar with LLMs. So the files were shipped as static files that can be read immediately by passing a URL.

## Results

Interaction states missing from mockups were defined as 6 states per component, and the two surfaces with different density were integrated into one system through shared and surface-specific standards. In work without a designer, `design.md` provides the selection criteria, and the files generated from source provide the values and component specs.

The Business Operations team built inventory allocation and shipping request operations tools with LLMs, without a designer. The screens were made without separate mockups, yet they follow the Internal surface structure of sidebar, tabs, and data table, and MAKESTAR's color and state rules.

{% include figure.html src="/assets/work/makestar-ds-ops-tool.png" alt="The customer notes screen of the inventory allocation tool built by the Business Operations team, made up of a sidebar, tabs, a search field, and a data table, with customer information blurred" caption="The customer notes screen of the operations tool the Business Operations team built without a designer. Customer information is blurred." width="text" zoom=true iw=2880 ih=1800 %}

Designers check the same states and rules in Figma, implementers in the web guide, and LLMs in `design.md`. [MAKESTAR Design System Guide](https://makestar-ds-docs.vercel.app/) · [design.md](https://makestar-ds-docs.vercel.app/design.md)

## Quantitative results

<figure class="wide-figure ds-stats ds-col" aria-label="Key figures of MAKESTAR Design System Vol.2">
  <div><strong>19</strong><span>Web guide components</span><small>With examples for each state</small></div>
  <div><strong>60+</strong><span>Semantic tokens</span><small>Shared names for light and dark</small></div>
  <div><strong>6</strong><span>Files for LLMs</span><small>1 hand-written, 5 auto-generated</small></div>
  <div><strong>7</strong><span>Always-loaded rules</span><small>Agent Rules Card</small></div>
</figure>

## Limitations and next steps

- Document-based rules depend on whether the LLM complies. Rules that can be judged mechanically, such as entering color values directly, will be moved to automated checks such as linting.
- There is no metric for measuring rule compliance. A quantitative standard, such as counting violations, will be established.
- The data table and time picker are in progress.

The process of first building the code library is written up in [Building the Design System]({{ '/blog/design-system/' | relative_url }}) (in Korean).

<script>
addEventListener('message', e => {
  const h = e.data && e.data.dsHeight;
  if (h) document.querySelectorAll('.ds-demo iframe').forEach(f => { if (f.contentWindow === e.source) f.style.height = h + 'px'; });
});
</script>
