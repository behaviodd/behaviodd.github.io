---
layout: project
title: A design system that let us ship new features without new designs
company: 3boon1
period: 2022–2024
role: Planning, tokens, and components (1 designer, 1 frontend engineer)
order: 5
card_year: "2022~2024"
cover: /assets/work/third-ds-cover.png
cover_alt: 3boon1 design system elements, including a gray palette, buttons, toggles, checkboxes, and semantic tokens
show_card_description: true
description: With tokens and reusable components, some new features shipped from a development policy document alone, with no separate design. The same system let us finish the official store renewal in 6 weeks.
tags: ["Policy design", "Design system"]
tint: lilac
tldr:
  - "Every new feature meant defining and building new UI, which slowed releases."
  - "Planning, tokens, and components (1 designer, 1 frontend engineer)."
  - "Zero design days for some new features; official store renewal shipped in 6 weeks."
lang: en
ref: third-design-system
permalink: /en/work/third-design-system/
---
{% include ai-notice.html %}

The 3boon1 design system is a shared design language that everyone at 3boon1 can use across the company's products. Over several projects it made collaboration between designers and engineers more efficient, and it became the foundation that let the team move faster.

## Project overview

<dl class="td-role">
  <dt>Team</dt><dd><span>1 designer</span><span>1 frontend engineer</span></dd>
  <dt>Role and contribution</dt><dd class="list"><span>Wrote and published the design system planning docs <em class="td-pct">100%</em></span><span>Built the UI components <em class="td-pct">100%</em></span><span>Tokenized all design elements <em class="td-pct">100%</em></span></dd>
  <dt>Tools</dt><dd><span>Figma</span><span>Confluence</span><span>Storybook</span></dd>
</dl>

{% include figure.html src="/assets/work/third-ds/library.png" alt="The Toggle documentation page in the Figma library [ARGOS] Design Priciples, next to the Tokens Studio token panel" caption="The Figma library. Each page has a component description with light and dark examples, and tokens were managed in Tokens Studio." width="text" zoom=true iw=2436 ih=2436 %}

## The problem

### Background

The 3boon1 engineering team added and changed features often. Each time, someone had to define and build new UI, and that slowed the work down. We needed designers and engineers to work together more efficiently.

### A design language for a fast team

I set out to plan a design system that every project could share, and to turn design elements into tokens to cut repetitive work. By providing reusable components and design elements, the design system became the base that let the whole team work faster.

<figure class="wide-figure ds-demo">
  <iframe src="{{ '/assets/work/third-ds/problem.html' | relative_url }}" title="Before and after adopting the design system" loading="lazy" style="width:100%;height:420px;border:0;display:block"></iframe>
  <figcaption>Pick a role or hover over a card to see that role's before and after side by side.</figcaption>
</figure>

## How we rolled out the design system

### Building it in stages

When I started the design system, many projects were already in progress, and **applying it to all of them at once wasn't realistic.** So I started by clearly defining the basic design elements (color, size, spacing, typography) to set the foundation. On top of that, I first built the reusable components that projects used most (modular design).

I released those components as a Figma library first and shared them with the app and web engineers, then **applied them to designs step by step** to ease the implementation load. I published guide documents with detailed policies on Confluence and Storybook so they were easy to apply to real projects.

<figure class="wide-figure ds-demo">
  <iframe src="{{ '/assets/work/third-ds/process.html' | relative_url }}" title="Design system rollout process" loading="lazy" style="width:100%;height:520px;border:0;display:block"></iframe>
  <figcaption>Click a stage to see what happened in it. Click the blue section to see the bottleneck that delayed development.</figcaption>
</figure>

### An unexpected development delay

Even with a solid foundation of basic elements (color, size, spacing, typography), in practice **development slowed down every time we updated the design system docs and applied them to a project.** Between building components, publishing them as a library, and documenting them, a bottleneck formed: implementation couldn't keep up with the pace of design.

This taught me that a design system can't take hold across every project through a designer's effort alone. Documents and design files weren't enough for designers and engineers to communicate. We also needed to sit down together and align face to face.

## Design tokens

### A systematic set of design tokens

Design tokens are a data set holding the smallest design elements, such as color, size, spacing, and typography. Because they're managed as variables, they can be applied to many different development environments.

Before creating any tokens, I set the naming and hierarchy rules. Then I split the basic design elements into two layers, Base tokens and Semantic tokens, and designed it so that **changing only a Base token value changes every color that uses it.**

I grouped Semantic tokens by the UI element the color is applied to. The goal was for both designers and engineers to guess the actual value just from the token name. This rule helped not only internal collaboration but also work with designers at outside partner companies, and communication became smoother.

<figure class="wide-figure ds-demo">
  <iframe src="{{ '/assets/work/third-ds/token.html' | relative_url }}" title="Design token flow from raw value to code" loading="lazy" style="width:100%;height:420px;border:0;display:block"></iframe>
  <figcaption>Try changing the value of red.40. A single raw value flows through the Semantic tokens and updates the component, Figma, code, and CSS all at once.</figcaption>
</figure>

## Design strategy

### An accessible color palette and icons

Color and icons are the basic building blocks of UI components, so I followed web accessibility standards (WCAG) from the design stage. Instead of relying on an outside library, I drew a lightweight icon set that could express every feature.

<div class="td-pair">
{% include figure.html src="/assets/work/third-ds/palette.png" alt="Color palette showing HEX, RGB, and HSL values for each gray step with WCAG contrast ratings (AA, AAA)" caption="<b>A color palette built to web accessibility standards</b> I designed it in HSL so that the color numbers expressing visual hierarchy mirror each other between light and dark mode. Engineers can tell which color to use from the number alone, without color samples or codes." width="text" zoom=true iw=1676 ih=1118 %}
{% include figure.html src="/assets/work/third-ds/icons.png" alt="Grid and keylines for arrow, bell, and smile icons, plus part of the icon set" caption="<b>Clear, consistent icons</b> I unified size and stroke weight to create an icon set unique to 3boon1, used across all of 3boon1's design output." width="text" zoom=true iw=1677 ih=1118 %}
</div>

For each step in the palette, I also showed the contrast rating for text placed on it. For example, white text on gray 40 (#5B6471) is 6.0:1, which meets AA, and white text on gray 30 (#444B55) is 8.8:1, which meets AAA. That way you know which text color works on which step the moment you pick a color.

### Grid-fitted icons that stay sharp on any display

I drew every icon inside a 24 × 24 pixel artboard. To keep the metaphor from distorting or blurring when resized, I aligned corners and anchor points exactly to the pixel grid. I put the corrected icons back into the design system so they look equally polished in any environment.

<figure class="wide-figure ds-demo">
  <iframe src="{{ '/assets/work/third-ds/icongrid.html' | relative_url }}" title="Icon rendering before and after fitting to the pixel grid" loading="lazy" style="width:100%;height:440px;border:0;display:block"></iframe>
  <figcaption>Toggle between before and after grid fitting. When an anchor point sits between pixels, the line splits across two pixels and blurs into gray.</figcaption>
</figure>

## Components

### Modular UI components

UI components are the reusable UI elements at the core of a design system. I defined each one's function clearly, offered a range of property options, and documented them. This cut down repetitive work for engineers and made projects more scalable and easier to maintain.

### Components built in the engineers' language

What I cared about most when building components was communicating function and structure clearly so engineers could implement them easily. So I expressed Figma component states like `isSelected` and `isDisabled`, **using the same names and shapes as the props in the frontend code.** The properties a designer picked in Figma became the code as-is, so the words describing a screen didn't need to be translated a second time.

<figure class="wide-figure ds-demo">
  <iframe src="{{ '/assets/work/third-ds/props.html' | relative_url }}" title="Figma component properties and React props with the same names" loading="lazy" style="width:100%;height:440px;border:0;display:block"></iframe>
  <figcaption>Change the Figma properties on the left and the button and code change with them. Only properties that differ from the defaults stay in the code.</figcaption>
</figure>

{% include figure.html src="/assets/work/third-ds/components.png" alt="Collection of components: buttons, text input, radio buttons and checkboxes, toggles, date picker, lists, slider, toast, time picker, and dialog" caption="Components from buttons to dialogs, each defined with its states and property options" width="wide" zoom=true iw=3264 ih=1301 %}

## Results

<div class="td-stats">
  <div><strong>0 days</strong><b>Design time for new features</b><p>Using the published reusable components, we could build and release new features from a ‘development policy’ document alone.</p></div>
  <div><strong>6 weeks</strong><b>New brand and commerce site renewal</b><p>Built on this system, the <a href="{{ '/en/work/third-online-showroom/' | relative_url }}">3boon1 online showroom renewal</a> went from start to user launch in 6 weeks.</p></div>
</div>

In the 3boon1 admin, the inbound stock request, showroom booking management, and booking detail screens were built by combining design system components, with no separate screen design.

{% include figure.html src="/assets/work/third-ds/admin.jpg" alt="Overlapping 3boon1 admin screens: an inbound stock request table, a booking management calendar for the Gangnam showroom, and a booking detail (Booking) screen" caption="Admin screens built only from components and a development policy document, with no separate design" width="text" zoom=true iw=3267 ih=2766 %}

## Retrospective

### Designers need a language

One reason I built the design system was to cut simple, repetitive work. But once I built it and applied it in stages, I found that having a ‘designer's language’ did more than lower the cost of communicating with engineers. Team productivity and product quality naturally rose together.

Naming hundreds of tokens and writing the guides wasn't easy. Still, a design system with a solid foundation helped us become a more efficient organization than before.

{% include figure.html src="/assets/work/third-ds/docs.jpg" alt="Documentation pages for the Button, Checkbox, Toggle, Text Input, and Dialog components. Each page has a description, author, last-modified date, and light and dark examples" caption="Design system docs describing each component's use and states. Author and last-modified date kept track of the history." width="text" zoom=true iw=3237 ih=2883 %}

<script>
addEventListener('message', e => {
  const h = e.data && e.data.dsHeight;
  if (h) document.querySelectorAll('.ds-demo iframe').forEach(f => { if (f.contentWindow === e.source) f.style.height = h + 'px'; });
});
</script>
