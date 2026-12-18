---
layout: project
title: From an app that set bed temperature to one that shows how you slept last night
company: 3boon1
period: 2022~2024.10
role: Sole product designer, roadmap owner (1 designer, 1 planner, 2 OS developers, 2 backend developers, 1 marketer)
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
  - "Getting people to set up an unfamiliar IoT mattress on their own and check their sleep results every morning."
  - "Sole product designer. A three-stage roadmap with milestones, the setup tutorial, and the move from a circular graph UI to feature panels."
  - "4.5 App Store rating, 20+ partner companies, over KRW 12 billion in cumulative investment."
lang: en
ref: sleepcube
permalink: /en/work/sleepcube/
---
{% include ai-notice.html %}

SleepCube is a smart mattress that controls bed temperature to find the right sleep temperature for each person. Sensors in the mattress collect sleep data, and the app controls temperature and shows sleep results. From 2022 to October 2024 I was the only designer on this app, responsible for the setup flow, every screen and the product roadmap.

<dl class="sc-role">
  <dt>Team</dt>
  <dd><span>1 designer</span><span>1 planner</span><span>2 OS developers</span><span>2 backend developers</span><span>1 marketer</span></dd>
  <dt>Role and contribution</dt>
  <dd class="list">
    <span>UX flow design and UI design for every screen</span>
    <span>Project leadership and the overall product roadmap</span>
    <span>Workflow design, sprint planning and retrospectives</span>
    <span>Improvement backlog based on user feedback</span>
  </dd>
</dl>

## From a mattress brand to a sleep care brand

3boon1 started as a mattress brand built around offline showrooms and moved its sales online during the pandemic. As the next step toward becoming a sleep care brand, the company planned an IoT product.

Before starting, I researched how lifestyles and buying habits had changed as the pandemic ended and organized users' pain points.

<div class="sc-cards">
  <div><b>The rise of digital healthcare as daily life returns</b><p>Sleep is known as one of the key health indicators, but most people do not know what good sleep looks like or what to do to sleep well.</p></div>
  <div><b>The limits of existing bed temperature devices</b><p>Even with existing products such as hot-water mats, it is hard to sleep cool in summer or keep the right temperature through the night without waking up too hot or too cold.</p></div>
  <div><b>Sleep aids and tests that are hard to access</b><p>CPAP machines and polysomnography, used to improve sleep quality, are expensive, so it takes a long time to get a medical diagnosis.</p></div>
</div>

Based on this, I split the path from product launch to a full service into a three-stage roadmap. The MVP tests hypotheses, the launch version defines what sets the product apart, and the service stage looks for new business directions.

<div class="sc-cards">
  <div><span class="sc-badge mvp">MVP</span><span class="sc-badge mvp-s">Validate</span><b>Define good sleep and enter the market fast</b><p>Show that sleep temperature matters for deep sleep, and build an app with only the minimum features so people who discover the product can operate it easily.</p></div>
  <div><span class="sc-badge rel">Launch</span><span class="sc-badge rel-s">Define</span><b>Strengthen the product experience (stand apart from existing products)</b><p>Add advanced personalization so users see it as a product whose effect they feel right away, and create reasons to keep using it.</p></div>
  <div><span class="sc-badge svc">Service</span><span class="sc-badge svc-s">Discover</span><b>Propose a new service direction</b><p>Grow it into a platform that manages a range of sleep IoT devices, and find new business models with insurers and sleep medicine clinics.</p></div>
</div>

## Milestones

I split the roadmap into milestones by date. What to include and what to postpone at the MVP beta test, launch and post-launch stages was decided against these milestones.

<ol class="sc-ms">
  <li><span class="d mvp">2022.10</span><b>Product planning and design</b><span class="t">Product requirements, design, and user experience (UX) design</span></li>
  <li><span class="d">2023.3</span><b>MVP app development</b><span class="t">Recruiting beta testers and testing core features with them</span></li>
  <li><span class="d">2023.9</span><b>Private investor demo</b><span class="t">Preparing the investor demo and IR materials, applying internal feedback, and testing the whole system</span><em>Reached KRW 12 billion in cumulative investment</em></li>
  <li><span class="d rel">2024.2</span><b>App development complete</b><span class="t">App Store submission and release, marketing promotion prep, and sales training</span></li>
  <li><span class="d">2024.6</span><b>Product launch</b><span class="t">Online ad release, sales website, and showroom bookings opened</span></li>
  <li><span class="d svc">2024.9</span><b>Post-launch support</b><span class="t">Logistics back-office design, CS manual, and FAQ website</span><em>Decided on a Bluetooth-based launch for North America</em></li>
</ol>

## Setup tutorial

Users install SleepCube on their bed themselves. My first design focused on how to connect the phone to the device. But before how to connect, users needed to know what product they were installing. So I put a product introduction at the start of the tutorial and reordered the steps so users learn the real installation by following the app. Users who are already connected can skip steps they do not need, and features are introduced one at a time when they are used.

I drew the flow with app screens, SleepCube's state and user actions kept separate. The app cannot tell whether the device is actually connected just because the user tapped Next. So I first decided which steps a person confirms and which the system confirms. If a partner has already connected the same bed, the user joins right away by scanning a QR code. If the connection fails, the app explains the error on the spot and leads to customer support.

<figure class="wide-figure ds-demo">
  <iframe src="{{ '/assets/work/sleepcube/flow.html' | relative_url }}" title="SleepCube user tutorial flow" loading="lazy" style="width:100%;height:640px;border:0;display:block"></iframe>
  <figcaption>The full installation tutorial flow. Click the legend to highlight only app screens, SleepCube states or user actions. (<a href="{{ '/assets/work/sleepcube/flow.html' | relative_url }}">Open in a new window</a>)</figcaption>
</figure>

## From a circular graph to panels

The MVP's circular graph UI was hard to build, and the more features we added, the less room there was. For the launch version, I switched to building screens from feature-specific panels. After that, adding features beyond device control or fixing existing screens could be handled panel by panel.

{% include figure.html src="/assets/work/sleepcube-homes.png" alt="From left: the MVP home with a circular temperature dial, the launch version home built from feature panels, and the sleep schedule and sleep report screens" caption="From left: the MVP home (circular temperature dial), the launch version home (feature panels), and the sleep schedule and sleep report screens." width="wide" zoom=true iw=1683 ih=817 %}

### Home screen

In the early launch home, I put the device control panel at the top, since users who had just finished setup used it most. Service areas such as sleep data were visually separated.

After launch, more people used Smart Sleep, which adjusts temperature automatically. Looking at how often each panel was used and how long people stayed in the app, I gradually changed the home screen into one that shows last night's sleep summary right away.

### Sleep schedule and anti-snooze mode

The sleep schedule lets users set different sleep times and alarms for each day of the week. At the set wake-up time, the mattress gradually changes temperature or plays a gentle vibration to wake the user without an alarm sound. With anti-snooze mode on, the temperature and vibration alarms continue until the system detects that the user has fully left the bed.

### Sleep report

The sleep report shows last night's sleep in numbers every morning. Users can see weekly and monthly stats, and the data syncs with Apple Health, Samsung Health and others. Combining sensor data such as tossing and turning and breathing rate, it calculates snoring and sleep stages (deep sleep, light sleep and so on) and shows sleep quality.

### Light mode and the design system

Data showed that many users opened the app in the morning, so I added a light mode to the existing dark theme. To manage both themes by the same standard, I built the [3boon1 design system]({{ '/en/work/third-design-system/' | relative_url }}) and organized colors with design tokens.

## Results

<div class="sc-stats">
  <div><strong>₩12B+</strong><b>Cumulative investment</b><p>The SleepCube project raised over KRW 12 billion from four investors in total.</p></div>
  <div><strong>20+</strong><b>Partner companies</b><p>Starting with a CES collaboration with Samsung Electronics, we partnered with a range of manufacturers and offered solutions combining their sensor technology with our platform.</p></div>
  <div><strong>4.5</strong><b>App Store rating</b><p>As an unfamiliar IoT product, it took people time to decide to buy, but those who did were highly satisfied.</p></div>
</div>

On SleepCube, beyond screen design, I took part as a designer in product direction, market research, feature definition, content, marketing and sales. The fields I worked with, from hardware engineers to sleep medicine doctors, are below.

<div class="sc-chips">
  <span>CEO</span><span>COO</span><span>Brand marketer</span><span>Sales manager</span><span>Hardware engineer</span><span>Content marketer</span><span>Commerce photographer</span><span>Modeling agency manager</span><span>Physical product designer</span><span>Data science engineer</span><span>iOS developer</span><span>Android developer</span><span>Server developer</span><span>Web (React) developer</span><span>SleepCube's first customer</span><span>Korean Intellectual Property Office</span><span>Sleep medicine doctor</span><span>Print shop</span><span>Hardware assembly plant manager</span><span class="more">Experts from 19 (or more) fields…</span>
</div>

<script>
addEventListener('message', e => {
  const h = e.data && e.data.dsHeight;
  if (h) document.querySelectorAll('.ds-demo iframe').forEach(f => { if (f.contentWindow === e.source) f.style.height = h + 'px'; });
});
</script>
