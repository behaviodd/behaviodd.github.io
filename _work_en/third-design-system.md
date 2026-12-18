---
layout: project
title: A design system that let us ship new features without new designs
company: 3boon1
period: 2022~2024
role: Planning, tokens and components (1 designer, 1 frontend engineer)
order: 5
card_year: "2022~2024"
cover: /assets/work/third-ds-cover.png
cover_alt: 3boon1 design system elements, including a gray palette, buttons, toggles, checkboxes and semantic tokens
show_card_description: true
description: On a team where one designer was the bottleneck, I built tokens and reusable components so some new features could ship from a development policy document alone, with no separate design.
tags: ["Policy design", "Design system"]
tint: lilac
tldr:
  - "Releases slowed by defining and building new UI for every new feature."
  - "1 designer and 1 frontend engineer. Two-layer design tokens, components named like the code props, a Figma library and Storybook docs."
  - "Zero design days for some new features. Admin stock request and showroom booking screens shipped from components alone. Online showroom renewal in 6 weeks."
lang: en
ref: third-design-system
permalink: /en/work/third-design-system/
---
{% include ai-notice.html %}

The 3boon1 design system is the tokens, components and docs shared across 3boon1's app, web and admin. One designer and one frontend engineer built it from 2022 to 2024. With this system, some new features shipped from a development policy document alone, without a separate design.

<dl class="td-role">
  <dt>Team</dt><dd><span>1 designer</span><span>1 frontend engineer</span></dd>
  <dt>Role and contribution</dt><dd class="list"><span>Writing and publishing the design system planning docs</span><span>Building UI components</span><span>Turning every design element into tokens</span></dd>
  <dt>Tools</dt><dd><span>Figma</span><span>Confluence</span><span>Storybook</span></dd>
</dl>

{% include figure.html src="/assets/work/third-ds/library.png" alt="The Toggle documentation page in the Figma library [ARGOS] Design Priciples, next to the Tokens Studio token panel" caption="The Figma library. Each page has a component description with light and dark examples, and tokens were managed in Tokens Studio." width="text" zoom=true iw=2436 ih=2436 %}

## Releases that slowed with every new feature

The 3boon1 development team added and changed features often. Each time, the designer had to define new UI and the developers had to build it from scratch. With only one designer, development often waited for designs. I expected that turning frequently used UI into tokens and components would cut down this repetition.

<figure class="wide-figure ds-demo">
  <iframe src="{{ '/assets/work/third-ds/problem.html' | relative_url }}" title="Before and after adopting the design system" loading="lazy" style="width:100%;height:420px;border:0;display:block"></iframe>
  <figcaption>Pick a role or hover over a card to see the before and after for the same role side by side.</figcaption>
</figure>

## Step by step from the foundations

When I started, several projects were already underway, so I could not apply everything at once. I first set foundations such as color, size, spacing and type, and then built the most frequently used components on top of them. Finished components were first published as a Figma library and shared with the app and web developers, then applied to ongoing designs one by one. Detailed policies were published in Confluence and Storybook docs.

<figure class="wide-figure ds-demo">
  <iframe src="{{ '/assets/work/third-ds/process.html' | relative_url }}" title="Design system rollout process" loading="lazy" style="width:100%;height:520px;border:0;display:block"></iframe>
  <figcaption>Click a step to see what was done at that stage. Click the blue section to see the bottleneck where development was delayed.</figcaption>
</figure>

In practice, development slowed each time docs were revised and applied to a project. While components were being built, published and documented, implementation could not keep up with design. Passing docs and design files back and forth was not enough, so we set aside time to sit down with the developers and align.

## Design tokens

Design tokens are data that hold the smallest design elements, such as color, size, spacing and type, as variables. Before making tokens, I set rules for names and hierarchy. I then split them into two layers, Base tokens and Semantic tokens, so that changing a Base token value changes the colors everywhere.

Semantic tokens are named after the UI element where the color is used, so designers and developers can tell where a color is used from its name alone. We kept the same rules when working with designers at outside partner companies.

<figure class="wide-figure ds-demo">
  <iframe src="{{ '/assets/work/third-ds/token.html' | relative_url }}" title="Design token flow from raw value to code" loading="lazy" style="width:100%;height:420px;border:0;display:block"></iframe>
  <figcaption>Try changing the value of red.40. One raw value passes through the Semantic token and changes the component, Figma, code and CSS at once.</figcaption>
</figure>

## Color palette and icons

Colors and icons followed web accessibility guidelines (WCAG) from the design stage. Instead of using an outside library, I drew an icon set that covers every function we needed.

<div class="td-pair">
{% include figure.html src="/assets/work/third-ds/palette.png" alt="Color palette showing HEX, RGB and HSL values for each gray step with WCAG contrast ratings (AA, AAA)" caption="A color palette that meets web accessibility guidelines. I designed it in HSL so the color numbers for visual hierarchy in light and dark modes mirror each other. Developers can tell which color to use from the number alone, without color samples or code." width="text" zoom=true iw=1676 ih=1118 %}
{% include figure.html src="/assets/work/third-ds/icons.png" alt="Grid and keylines for arrow, bell and smile icons, plus part of the icon set" caption="A consistent icon set. I unified size and stroke weight to make an icon set for 3boon1, used across its design work." width="text" zoom=true iw=1677 ih=1118 %}
</div>

The palette lists the contrast rating of white text on each step. White text on gray 40 (#5B6471) is 6.0:1, which is AA, and white text on gray 30 (#444B55) is 8.8:1, which is AAA. When picking a color, you can check right away which text colors can go on it.

All icons were drawn inside a 24-pixel artboard, with corners and anchor points snapped to the pixel grid. When an anchor point falls between pixels, a line splits across two pixels and looks blurry.

<figure class="wide-figure ds-demo">
  <iframe src="{{ '/assets/work/third-ds/icongrid.html' | relative_url }}" title="Icon rendering before and after fitting to the pixel grid" loading="lazy" style="width:100%;height:440px;border:0;display:block"></iframe>
  <figcaption>Switch between before and after grid fitting. When an anchor point falls between pixels, the line splits across two pixels and blurs into gray.</figcaption>
</figure>

## Components named like the code

For each component, I defined its functions and property options and documented them. States in Figma components use the same names and shapes as the frontend props, such as `isSelected` and `isDisabled`. The properties a designer picks in Figma become the code as is, so there was no need to translate descriptions of a screen again.

<figure class="wide-figure ds-demo">
  <iframe src="{{ '/assets/work/third-ds/props.html' | relative_url }}" title="Figma component properties and React props with the same names" loading="lazy" style="width:100%;height:440px;border:0;display:block"></iframe>
  <figcaption>Change the Figma properties on the left and the button and code change together. Only properties that differ from the defaults stay in the code.</figcaption>
</figure>

{% include figure.html src="/assets/work/third-ds/components.png" alt="Collection of components: buttons, text input, radio buttons, checkboxes, toggles, date picker, lists, slider, toast, time picker and dialog" caption="Components from buttons to dialogs, each defined with states and property options" width="wide" zoom=true iw=3264 ih=1301 %}

## Results

<div class="td-stats">
  <div><strong>0 days</strong><b>Design time for new features</b><p>With the published reusable components, new features could be built and released from a development policy document alone.</p></div>
  <div><strong>6 weeks</strong><b>New brand and commerce site renewal</b><p>On top of this system, the <a href="{{ '/en/work/third-online-showroom/' | relative_url }}">3boon1 online showroom renewal</a> went from start to user release in 6 weeks.</p></div>
</div>

The stock request, showroom booking management and booking detail screens in the 3boon1 admin were not designed separately. They were built by combining components.

{% include figure.html src="/assets/work/third-ds/admin.jpg" alt="Overlapping 3boon1 admin screens: an inbound stock request table, a booking management calendar for the Gangnam showroom, and a booking detail screen" caption="Admin screens built from components and a development policy document, with no separate design" width="text" zoom=true iw=3267 ih=2766 %}

Once designers and developers called tokens and components by the same names, there was less back and forth to describe and check screens. Component docs list usage, states, author and last edit date to track changes.

{% include figure.html src="/assets/work/third-ds/docs.jpg" alt="Documentation pages for the Button, Checkbox, Toggle, Text Input and Dialog components. Each page has a description, author, last edit date, and light and dark examples" caption="Design system docs that describe the usage and states of each component. History was tracked by author and last edit date." width="text" zoom=true iw=3237 ih=2883 %}

<script>
addEventListener('message', e => {
  const h = e.data && e.data.dsHeight;
  if (h) document.querySelectorAll('.ds-demo iframe').forEach(f => { if (f.contentWindow === e.source) f.style.height = h + 'px'; });
});
</script>
