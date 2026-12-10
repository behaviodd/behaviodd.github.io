---
layout: project
title: Moving mattress showroom consultations online during the pandemic
company: 3boon1
period: 2020–2024
role: "UX/UI design (1 designer, 1 frontend engineer, 1 backend engineer, 2 marketers)"
order: 6
card_year: "2020~2024"
cover: /assets/work/showroom-card.png
card_video: /assets/work/showroom-card.webm
cover_alt: Mobile product profile screen from the 3boon1 online showroom
show_card_description: true
description: We sold mattresses through in-store consultations. I redesigned the official store so customers could choose one online, and shipped it in 6 weeks. I also designed the admin that connects showroom purchase contracts to purchase orders.
tags: ["Research", "Commerce"]
tint: sand
tldr:
  - "The pandemic shut down showroom consultations, and the official store couldn't support the way customers found and chose the products they saw in ads."
  - "UX/UI design 100%, project management 90%, back-office and logistics planning 50%."
  - "Shipped the official store redesign in 6 weeks on top of our design system. Moved handwritten contracts and Excel purchase orders into an admin."
lang: en
ref: third-online-showroom
permalink: /en/work/third-online-showroom/
---
{% include ai-notice.html %}

The 3boon1 online showroom is 3boon1's official store, built so that customers in the pandemic era could get the same buying experience online as in our offline showrooms. Before reaching out to customers, we automated our internal systems first, which gave us the foundation to try many kinds of online sales.

## Project overview

<dl class="td-role">
  <dt>Team</dt><dd><span>1 designer</span><span>1 frontend engineer</span><span>1 backend engineer</span><span>2 marketers</span></dd>
  <dt>Role and contribution</dt><dd class="list"><span>UX/UI design <em class="td-pct">100%</em></span><span>Project management and workflow setup <em class="td-pct">90%</em></span><span>Back-office and logistics system planning <em class="td-pct">50%</em></span></dd>
  <dt>Scope</dt><dd><span>Official store (website)</span><span>Showroom purchase contract system</span><span>Admin (back office)</span></dd>
</dl>

## Problem definition

### Showrooms in the pandemic

COVID-19 hit right after I joined 3boon1, and it immediately affected our offline showrooms. I looked for ways to respond quickly to changing customer behavior by expanding online sales channels and automating internal systems.

### What made customers hesitate to buy online

A 3boon1 mattress costs over 1,000,000 won per order. Lying on it in a showroom and talking with staff had a much bigger effect on purchases than anything online. When social distancing rules made it hard to keep showrooms open, offline sales were bound to drop.

So before the project, I mapped how customers who saw an online ad went on to buy, through the showroom and through the official store, and found the pain points at each step. My conclusion: **if we could bring the purchase motivation the showroom provided online, the official store could sell a high-involvement product just fine.**

<figure class="wide-figure ds-demo">
  <iframe src="{{ '/assets/work/showroom/journey.html' | relative_url }}" title="Purchase journey and pain points after an online ad" loading="lazy" style="width:100%;height:470px;border:0;display:block"></iframe>
  <figcaption>Orange marks pain points. Click a pain point on the online path to see which screen solved it.</figcaption>
</figure>

## Improving product discovery

I made it easy for customers arriving from an ad to find the product they saw and skim its key information. I placed action buttons so they could act from the landing screen without scrolling.

**Store main page.** The old first screen gave a lot of space to a promotion banner, so finding products meant scrolling a long way down. I shrank the banner and put category buttons right below it. Instead of a big banner, promotions appear on product thumbnails, so customers see what's on sale while browsing. We also listed showroom-only products so they could be bought online.

{% include figure.html src="/assets/work/showroom/store.jpg" alt="Store main page, as-is and to-be. The redesigned screen with category buttons and promotion thumbnails instead of a large banner, with annotations on the changes" caption="Store main page, as-is → to-be" width="wide" zoom=true iw=2595 ih=2220 %}

**Product profile.** Once customers found a product, they needed the price and what other buyers thought. I removed the product thumbnails at the top and grouped the price and a review summary next to the product name. Tapping the review summary jumps straight to the reviews, so customers no longer had to scroll to the end of the detail page to find them.

{% include figure.html src="/assets/work/showroom/product.jpg" alt="Product profile, as-is and to-be. The redesigned screen with price and review summary next to the product name, with annotations on the changes" caption="Product profile, as-is → to-be" width="wide" zoom=true iw=2551 ih=2050 %}

## Bringing the showroom sales scenario online

Until then, 3boon1's showrooms relied on word of mouth. Apart from blog or social media reviews, there was no way to see inside a showroom or what the experience was like before visiting. For customers who'd rather not go out or into unfamiliar places, I explained the options with **UX writing that sounds like a sales manager talking to you directly**, so they could choose from home. For customers unsure about visiting, we opened up the showroom's content and process, growing the showroom into content and a brand unique to 3boon1.

**Option selection.** In the showroom, customers could choose without knowing option names, because a manager explained them. On the old official store, they had to open a list and choose by name alone. I laid out the choices as buttons, added an explanation of what's being chosen at each step, and linked related articles for customers who wanted to know more. A sticky header at the top lets customers jump back to reviews or option selection from anywhere on the page.

{% include figure.html src="/assets/work/showroom/options.jpg" alt="Option selection, as-is and to-be. A list-style option picker replaced with explained button choices and a sticky header" caption="Option selection, as-is → to-be" width="wide" zoom=true iw=2685 ih=2050 %}

**Trial booking.** For customers who wanted to lie down on the mattress themselves, information before the visit mattered. I reviewed showroom visitor data with the marketing team and made the booking page show photos of the showroom and the trial process first. A signature slogan presents the brand, and I brought over part of the step-by-step selection flow from the product page so customers could go all the way to booking within the page.

{% include figure.html src="/assets/work/showroom/booking.jpg" alt="Trial booking, as-is and to-be. A booking page led by photos of the showroom interior and the slogan" caption="Trial booking, as-is → to-be" width="wide" zoom=true iw=2658 ih=2050 %}

## Defining the admin problem

### The admin and the purchase contract process

The biggest problem I found while planning the project was somewhere else. 3boon1 was **a startup aiming for 10 billion won in revenue, yet every logistics purchase order, including those from showrooms, was done by hand.** Ordering errors were frequent, and the more sales grew, the more worn out the staff became. Frequent errors kept us from managing a large share of revenue efficiently, and that had to be fixed first.

### Starting where the work starts

So I temporarily lowered the priority of the online showroom redesign and decided to build two things at once: **an admin that automates logistics purchase orders**, and **a showroom purchase contract system** connected to it. Once the admin, where the work starts, was in place, staff spent less time on tasks and made fewer of the mistakes that came with them. Automating internal systems quickly also went a long way toward making remote work possible during COVID-19.

<figure class="wide-figure ds-demo">
  <iframe src="{{ '/assets/work/showroom/blueprint.html' | relative_url }}" title="Roles of the official store, purchase contract system and admin at each purchase stage" loading="lazy" style="width:100%;height:470px;border:0;display:block"></iframe>
  <figcaption>Click a stage of the customer's purchase to highlight what the official store, the purchase contract system and the admin each handle at that stage.</figcaption>
</figure>

## An admin built for 3boon1

I didn't want the admin to stop at automating logistics and shipping. I wanted it to include features specific to 3boon1 that our people asked for, like offline showroom bookings and automatic purchase orders when a purchase contract is signed. I interviewed staff in each department, collected their pain points and organized solutions. I used the kind of admin common in typical online stores as the skeleton, then designed 3boon1-specific features on top.

<figure class="wide-figure ds-demo">
  <iframe src="{{ '/assets/work/showroom/roles.html' | relative_url }}" title="Pain points by department and admin requirements" loading="lazy" style="width:100%;height:520px;border:0;display:block"></iframe>
  <figcaption>Choose an admin area to highlight the departments that needed it and their requirements.</figcaption>
</figure>

## Different channels, one admin

The 3boon1 admin is a single back office that holds official store orders, trial bookings and offline purchase contracts. Order data that used to pile up separately by channel came together in one place. Everyone worked from the same screens, and both task time and productivity improved.

Sales managers check showroom visitor information in the admin and fill out the purchase contract on a tablet once the consultation is done. When the contract is signed, the order moves into the admin, and logistics staff confirm it and place the purchase order in that same admin.

{% include figure.html src="/assets/work/showroom/admin.jpg" alt="A flow connected by arrows: the admin's showroom booking management, the tablet purchase contract, and the admin's order confirmation and purchase order screens" caption="Showroom booking management → purchase contract → logistics purchase order. Showroom sales managers and headquarters logistics staff use the same admin." width="wide" zoom=true iw=3264 ih=1062 %}

## Retrospective · Building 3boon1's “legacy”

People say that once a startup has some experience, it improves its old systems and code, breaking down and cleaning up its “legacy.” When I joined, 3boon1 was a three-year-old startup, yet it didn't even have a legacy worth improving or tearing down.

As the product designer in an organization with very little understanding of digital products, I worked with and persuaded people in every department to build a back office and official store of 3boon1's own. All of it was to help 3boon1 become an organization that works a bit more productively and moves faster.

I had only ever worked in IT. Working with people from a completely different field showed me new user perspectives and widened the range of my ideas. Going through the whole process up to a product launch, and running a commerce site, was a chance to grow a step further.

{% include figure.html src="/assets/work/showroom/retro.jpg" alt="A collection of redesigned screens: official store, reviews, showroom booking, orders and shipping, order form, and the SleepCube landing page" caption="Redesigned official store and order and shipping screens" width="wide" zoom=true iw=2599 ih=1778 %}

The official store redesign was built on components from the [3boon1 design system]({{ '/en/work/third-design-system/' | relative_url }}) and shipped to users in 6 weeks.

<script>
addEventListener('message', e => {
  const h = e.data && e.data.dsHeight;
  if (h) document.querySelectorAll('.ds-demo iframe').forEach(f => { if (f.contentWindow === e.source) f.style.height = h + 'px'; });
});
</script>
