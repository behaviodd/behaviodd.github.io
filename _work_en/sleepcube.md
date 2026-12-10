---
layout: project
title: From an app that set bed temperature to one that shows how you slept last night
company: 3boon1
period: 2022–2024.10
role: Sole product designer · roadmap owner (1 designer, 1 planner, 2 OS developers, 2 backend developers, 1 marketer)
order: 4
card_year: "2022~2024"
cover: /assets/work/sleepcube-cover.png
card_video: /assets/work/sleepcube-card.webm
cover_alt: SleepCube smart mattress with app screens for temperature control and sleep reports
show_card_description: true
description: As the only designer on a smart mattress app, I owned everything from the setup flow to the full UI and the product roadmap. The product earned a 4.5 App Store rating and over KRW 12 billion in cumulative investment.
tags: ["Mobile app", "IoT"]
body_class: theme-dark
cover_include: sleepcube-cover.html
tldr:
  - "First-time users of an unfamiliar IoT mattress had to finish setup on their own and then check their sleep results every morning."
  - "Sole product designer. 100% of UX/UI, 90% of project leadership and roadmap planning."
  - "4.5 App Store rating, 20+ partner companies, over KRW 12 billion in cumulative investment."
lang: en
ref: sleepcube
permalink: /en/work/sleepcube/
---
{% include ai-notice.html %}

SleepCube is an integrated sleep management solution for people who care about sleep quality. It controls bed temperature to create the best sleep environment and finds the right sleep temperature for each person. We built a service that connects to a smart mattress (hardware) installed in the bed, analyzes the collected sleep data with algorithms, and helps users sleep well.

## Project overview

<dl class="sc-role">
  <dt>Team</dt>
  <dd><span>1 designer</span><span>1 planner</span><span>2 OS developers</span><span>2 backend developers</span><span>1 marketer</span></dd>
  <dt>Role and contribution</dt>
  <dd class="list">
    <span>UX flow design and UI design for every screen<span class="sc-pct">100%</span></span>
    <span>Project leadership and overall product roadmap<span class="sc-pct">90%</span></span>
    <span>Workflow design, sprint planning and retrospectives<span class="sc-pct">80%</span></span>
    <span>Improvement backlog based on user feedback<span class="sc-pct">80%</span></span>
  </dd>
</dl>

## Defining the problem

### Background

3boon1 started as a mattress brand built around offline showrooms and moved its sales online during the pandemic. To go further than a mattress brand and become a sustainable sleep brand offering new value to more people, the company planned an IoT product.

<p class="sc-eyebrow">User pain points</p>

Before starting the project, I researched how people's lifestyles and buying habits had changed as the pandemic wound down, and organized their pain points.

<div class="sc-cards">
  <div><b>The rise of digital healthcare as daily life returns</b><p>Sleep is now known as one of the key health indicators, but most people don't know what good sleep looks like or what to do to sleep well.</p></div>
  <div><b>The limits of existing bed temperature devices</b><p>Even with existing products like hot-water mats, it's hard to sleep cool in summer or to keep the right temperature through the night without waking up too hot or too cold.</p></div>
  <div><b>Sleep aids and tests that are hard to access</b><p>CPAP machines and polysomnography, used to improve sleep quality, are expensive, so it takes a long time to get a medical diagnosis.</p></div>
</div>

<p class="sc-eyebrow">Problem definition and roadmap</p>

Based on these pain points, I split the path from product launch to full service into a **three-stage roadmap**, and decided to tackle the problems at each stage by **validating, defining and discovering** them in turn.

<div class="sc-cards">
  <div><span class="sc-badge mvp">MVP</span><span class="sc-badge mvp-s">Validate</span><b>Define good sleep and enter the market fast</b><p>Show that sleep temperature matters for deep sleep, and build an app with only the minimum features so that people who discover the product can operate it easily.</p></div>
  <div><span class="sc-badge rel">Launch</span><span class="sc-badge rel-s">Define</span><b>Strengthen the product experience (stand apart from existing products)</b><p>Add advanced personalization so users see it as an experiential product whose effect they feel right away, and create reasons to keep using it.</p></div>
  <div><span class="sc-badge svc">Service</span><span class="sc-badge svc-s">Discover</span><b>Propose a new service direction</b><p>Grow it into a platform that manages a range of sleep IoT devices, and find new business models with insurers and sleep medicine clinics.</p></div>
</div>

## Design strategy and milestones

Based on the three-stage roadmap, I set milestones for what the product needed to achieve at each point in the mid to long term. This let us add or propose features that fit the strategy at each stage (MVP beta test, launch, and post-launch service), and build an integrated sleep solution that could run reliably and scale.

<ol class="sc-ms">
  <li><span class="d mvp">2022.10</span><b>Product planning and design</b><span class="t">Product requirements, design, and user experience (UX) design</span></li>
  <li><span class="d">2023.3</span><b>MVP app development</b><span class="t">Recruiting beta testers and testing core features with them</span></li>
  <li><span class="d">2023.9</span><b>Private investor demo</b><span class="t">Preparing the investor demo and IR materials, applying internal feedback, and testing the whole system</span><em>Reached KRW 12 billion in cumulative investment</em></li>
  <li><span class="d rel">2024.2</span><b>App development complete</b><span class="t">App Store submission and release, marketing promotion prep, and sales training</span></li>
  <li><span class="d">2024.6</span><b>Product launch</b><span class="t">Online ad release, sales website, and showroom bookings opened</span></li>
  <li><span class="d svc">2024.9</span><b>Post-launch support</b><span class="t">Logistics back-office design, CS manual, and FAQ website</span><em>Decided on a Bluetooth-based launch for North America</em></li>
</ol>

## Designing the user tutorial

Following the app's tutorial, users had to install the IoT device themselves and connect their phone to the hardware smoothly. So I designed a tutorial flow that turns the hardware installation process into an app (software) experience.

- It guides users so they learn the real hardware installation by operating the app themselves.
- Users who are already connected or who know how it works can skip unneeded steps.
- It introduces features at the moment they're needed, so users learn gradually.

I drew the flow with app screens, SleepCube's state, and user actions kept separate. The app can't tell whether the device is actually connected just because the user tapped "Next," so I first decided which steps a person would confirm and which the system would confirm. If a partner had already connected the same bed, the user could join right away by scanning a QR code. If connection failed, the app explained the error on the spot and led to customer support.

<figure class="wide-figure ds-demo">
  <iframe src="{{ '/assets/work/sleepcube/flow.html' | relative_url }}" title="SleepCube user tutorial flow" loading="lazy" style="width:100%;height:640px;border:0;display:block"></iframe>
  <figcaption>The full installation tutorial flow. Click the legend to highlight only app screens, SleepCube states or user actions. (<a href="{{ '/assets/work/sleepcube/flow.html' | relative_url }}">Open in a new window</a>)</figcaption>
</figure>

## A panel UI built to scale

The MVP's circular graph UI was tricky to build, and the more features we added, the harder it was to find room for them. For the launch version, which would reach far more users, I switched to composing screens from feature-specific panels. That let us respond flexibly not only in the device control area but whenever existing UI needed updating or filling in.

{% include figure.html src="/assets/work/sleepcube-homes.png" alt="From left: the MVP home with a circular temperature dial, the launch version home built from feature panels, and the sleep schedule and sleep report screens" caption="From left: the MVP home (circular temperature dial), the launch version home (feature panels), and the sleep schedule and sleep report screens." width="wide" zoom=true iw=1683 ih=817 %}

### Home screen

In the early launch home, I put the device control panel first, since that's what users who had just finished installing the hardware used most. It gave direct access to the app's main function, while service areas like sleep data were visually separated so each feature's flow came across intuitively.

After launch, more people started using "Smart Sleep," which adjusts temperature automatically. Considering how often each panel was used and how long people stayed in the app, I gradually reshaped the home screen into a "shortcut" that shows last night's sleep summary at a glance.

### Sleep schedule and anti-snooze mode

The sleep schedule lets users set different sleep times and alarms for each day of the week. To help them wake up feeling good without a loud alarm, the mattress gradually changes temperature or plays a gentle vibration pattern at the set wake-up time.

With **anti-snooze mode** on, the temperature and vibration alarms keep going until the system detects that the user has fully left the bed (out bed).

### Sleep report

The sleep report is where users check last night's sleep in numbers and see their stats every morning. Daily sleep data rolls up into weekly and monthly stats, and the data syncs with Apple Health, Samsung Health and others.

Combining every piece of sleep data the sensors can measure, not just tossing and turning or breathing rate, the algorithm calculates snoring and sleep stages (deep sleep, light sleep and so on) and shows sleep quality. We also worked on connecting this data to new business models.

### 3boon1 design system

Data showed that SleepCube had more traffic in the morning, so I added a light mode to the existing dark theme to improve legibility. To keep the two color themes consistent, I built the [3boon1 design system]({{ '/en/work/third-design-system/' | relative_url }}) and used design tokens to deliver a design experience that fits different usage conditions.

## Results and retrospective

<div class="sc-stats">
  <div><strong>₩12B+</strong><b>Cumulative investment</b><p>The SleepCube project raised over KRW 12 billion from four investors in total.</p></div>
  <div><strong>20+</strong><b>Partner companies</b><p>Starting with a CES collaboration with Samsung Electronics, we partnered with a range of manufacturers and offered solutions combining their sensor technology with our platform.</p></div>
  <div><strong>4.5</strong><b>App Store rating</b><p>As an unfamiliar IoT product, it took people time to decide to buy, but those who did were highly satisfied.</p></div>
</div>

### Experiencing every part of a project

SleepCube wasn't just about making a good-looking UI. Starting from product and project planning, through product direction, market research, feature definition, UX design, GUI design, content, marketing and sales, I worked with people from every part of a huge project and shared responsibility with them.

I joined as a UI/UX designer and experienced the entire product process as the only designer, which taught me to work more strategically and systematically. I grew beyond a designer who "makes given screens pretty" into a product designer who plans the product strategically and balances the needs of users and the team.

<p class="sc-eyebrow">People I worked with on SleepCube</p>

<div class="sc-chips">
  <span>CEO</span><span>COO</span><span>Brand marketer</span><span>Sales manager</span><span>Hardware engineer</span><span>Content marketer</span><span>Commerce photographer</span><span>Modeling agency manager</span><span>Physical product designer</span><span>Data science engineer</span><span>iOS developer</span><span>Android developer</span><span>Server developer</span><span>Web (React) developer</span><span>SleepCube's first customer</span><span>Korean Intellectual Property Office</span><span>Sleep medicine doctor</span><span>Print shop</span><span>Hardware assembly plant manager</span><span class="more">Experts from 19 (or more) fields…</span>
</div>

<script>
addEventListener('message', e => {
  const h = e.data && e.data.dsHeight;
  if (h) document.querySelectorAll('.ds-demo iframe').forEach(f => { if (f.contentWindow === e.source) f.style.height = h + 'px'; });
});
</script>
