---
layout: project
title: Moving mattress showroom consultations online during the pandemic
company: 3boon1
period: 2020~2024
role: "UX/UI design (1 designer, 1 frontend engineer, 1 backend engineer, 2 marketers)"
order: 6
card_year: "2020~2024"
cover: /assets/work/showroom-card.png
card_video: /assets/work/showroom-card.webm
cover_alt: Mobile product profile screen from the 3boon1 online showroom
show_card_description: true
description: I redesigned the official store so mattresses once sold through showroom consultations could be chosen online, and shipped it in 6 weeks. I also designed the admin that connects showroom purchase contracts to purchase orders.
tags: ["Research", "Commerce"]
tint: sand
tldr:
  - "Showroom consultations blocked by the pandemic. An official store where products seen in ads were hard to find and choose. Logistics orders placed by hand."
  - "Based on interviews with staff in each department, the order automation admin and the showroom purchase contract system came first. Then a redesign of store browsing, option selection and trial booking."
  - "Official store renewal shipped in 6 weeks on the design system. Handwritten contracts and Excel orders moved into the admin."
lang: en
ref: third-online-showroom
permalink: /en/work/third-online-showroom/
---
{% include ai-notice.html %}

The 3boon1 online showroom is 3boon1's official store, built so mattresses once bought after a showroom consultation could also be chosen and bought online. Before changing the store, I first built an admin that automates purchase orders and a showroom purchase contract system. The store renewal shipped in 6 weeks.

<dl class="td-role">
  <dt>Team</dt><dd><span>1 designer</span><span>1 frontend engineer</span><span>1 backend engineer</span><span>2 marketers</span></dd>
  <dt>Role and contribution</dt><dd class="list"><span>UX/UI design</span><span>Project management and building the workflow</span><span>Planning the back office and logistics system</span></dd>
  <dt>Scope</dt><dd><span>Official store (website)</span><span>Showroom purchase contract system</span><span>Admin (back office)</span></dd>
</dl>

## The pandemic and the showroom

COVID-19 began right after I joined 3boon1. A 3boon1 mattress costs over KRW 1 million, so lying on it in a showroom and getting a consultation had a large effect on purchases. As restrictions made it hard to keep showrooms open, offline sales fell.

I mapped how customers who saw an online ad went on to buy, through the showroom and through the official store, and found the pain points at each step. I concluded that if the store could give the information and explanations customers got in the showroom, high-priced products could sell online too.

<figure class="wide-figure ds-demo">
  <iframe src="{{ '/assets/work/showroom/journey.html' | relative_url }}" title="Purchase journey and pain points after an online ad" loading="lazy" style="width:100%;height:470px;border:0;display:block"></iframe>
  <figcaption>Orange marks the pain points. Click a pain point on the online path to see which screen addressed it.</figcaption>
</figure>

## Finding the product from the ad right away

I made it possible for customers arriving from an ad to find the product in the ad and scan its information quickly. The buttons sit where they can be tapped on the first screen without scrolling.

On the old store main page, promotional banners took up much of the screen, so finding a product meant scrolling a long way. I made the banners smaller and put category buttons below them. Promotions are shown on product thumbnails so customers notice discounts while browsing, and showroom-only products were added so they can be bought online.

{% include figure.html src="/assets/work/showroom/store.jpg" alt="Store main page, as-is and to-be. The redesigned screen with category buttons and promotion thumbnails instead of a large banner, with annotations on the changes" caption="Store main page, as-is and to-be" width="wide" zoom=true iw=2595 ih=2220 %}

After finding a product, customers check the price and other buyers' reviews. I made the product thumbnail at the top smaller and grouped the price and review summary next to the product name. Tapping the review summary jumps to the reviews.

{% include figure.html src="/assets/work/showroom/product.jpg" alt="Product profile, as-is and to-be. The redesigned screen with price and review summary next to the product name, with annotations on the changes" caption="Product profile, as-is and to-be" width="wide" zoom=true iw=2551 ih=2050 %}

## Bringing the showroom's explanations to the store

In the showroom, customers could choose options without knowing their names by listening to a sales manager. In the old store, they had to open a list and choose by name alone. I laid the choices out as buttons and added an explanation of what is being chosen at each step. The explanations were written as if a sales manager were speaking, and customers who want more are linked to related articles. A sticky header at the top lets customers go back to reviews or option selection from anywhere on the page.

{% include figure.html src="/assets/work/showroom/options.jpg" alt="Option selection, as-is and to-be. A list-style option picker replaced with explained button choices and a sticky header" caption="Option selection, as-is and to-be" width="wide" zoom=true iw=2685 ih=2050 %}

Showrooms had relied on word of mouth, so apart from blog and social media reviews there was no way to see the inside or the trial process in advance. I looked at showroom visitor data with the marketing team and made the booking page show photos of the showroom interior and the trial process first. Part of the step-by-step selection flow from the product page was also brought in, so booking can be completed within the page.

{% include figure.html src="/assets/work/showroom/booking.jpg" alt="Trial booking, as-is and to-be. A booking page led by photos of the showroom interior and the slogan" caption="Trial booking, as-is and to-be" width="wide" zoom=true iw=2658 ih=2050 %}

## The admin came before the store

While planning, I found a more urgent problem. The company was approaching KRW 10 billion in sales, but every logistics order, including those from showrooms, was placed by hand. Ordering errors were frequent, and the more sales grew, the more work the staff had.

So I put the store renewal on hold and first built an admin that automates logistics orders, along with a showroom purchase contract system connected to it. With the admin in place, staff spent less time and made fewer mistakes, and remote work became possible during COVID-19.

<figure class="wide-figure ds-demo">
  <iframe src="{{ '/assets/work/showroom/blueprint.html' | relative_url }}" title="Roles of the official store, purchase contract system and admin at each purchase stage" loading="lazy" style="width:100%;height:470px;border:0;display:block"></iframe>
  <figcaption>Click a customer purchase stage to highlight what the official store, the purchase contract system and the admin each handle at that stage.</figcaption>
</figure>

I interviewed staff in each department, collected their pain points and organized solutions. Starting from the structure of a typical shopping mall admin, I added the features 3boon1 needed, such as showroom booking and automatic purchase orders when a contract is signed.

<figure class="wide-figure ds-demo">
  <iframe src="{{ '/assets/work/showroom/roles.html' | relative_url }}" title="Pain points by department and admin requirements" loading="lazy" style="width:100%;height:520px;border:0;display:block"></iframe>
  <figcaption>Pick an admin area to highlight the departments that needed that feature and their requirements.</figcaption>
</figure>

## Different channels, one admin

The 3boon1 admin is a single back office for official store orders, trial bookings and offline purchase contracts. Order information that used to pile up separately in each channel came together in one place.

Sales managers check showroom visitor information in the admin and fill out the purchase contract on a tablet after the consultation. When the contract is signed, the order moves to the admin, and logistics staff check the order and place the purchase order in the same admin.

{% include figure.html src="/assets/work/showroom/admin.jpg" alt="A flow connected by arrows: the admin's showroom booking management, the tablet purchase contract, and the admin's order confirmation and purchase order screens" caption="The flow from showroom booking management to purchase contract and logistics purchase order. Showroom sales managers and headquarters logistics staff use the same admin." width="wide" zoom=true iw=3264 ih=1062 %}

## Results

The store renewal shipped in 6 weeks, built on components from the [3boon1 design system]({{ '/en/work/third-design-system/' | relative_url }}). Handwritten purchase contracts and Excel purchase orders moved into the admin.

{% include figure.html src="/assets/work/showroom/retro.jpg" alt="A collection of redesigned screens: official store, reviews, showroom booking, orders and shipping, order form, and the SleepCube landing page" caption="Redesigned official store and order and shipping screens" width="wide" zoom=true iw=2599 ih=1778 %}

When I joined, 3boon1 was a three-year-old startup, but it had almost no internal systems that could be called digital products. People who worked outside IT, such as sales managers and logistics staff, were the first users of this system, and the admin was designed around the work steps gathered from interviewing them.

<script>
addEventListener('message', e => {
  const h = e.data && e.data.dsHeight;
  if (h) document.querySelectorAll('.ds-demo iframe').forEach(f => { if (f.contentWindow === e.source) f.style.height = h + 'px'; });
});
</script>
