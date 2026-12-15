---
layout: project
title: Improving Address Entry for Global Shipping
company: MAKESTAR
period: 2026.09–12, first and second revamps
role: Policy design, UX design, UI design (80% contribution)
order: 2
card_year: "2026"
cover: /assets/ai-covers/global-address.png
show_card_description: true
cover_alt: "Three cards on a black background — a country list of KR, CN, JP, HK, and TW with CN selected, English place names under 广东省 and 深圳市, and a 35/35 character-count bar"
description: I replaced the single overseas address form, which every country shared, with forms built for each country and region, cutting the address re-entry rate of new users in Japan from 11.1% to 0.5% and UPS label address errors from 26.9% to 0.26%.
tags: ["Policy design", "Research", "Commerce"]
tldr:
  - "“Address” and “shipping” kept coming up in our internal issue channel, and every case ended with the logistics planning team reissuing labels by hand. The cause was not customer mistakes but a screen that took every country through one form."
  - "I moved the long address form out of the checkout page into a popup opened by a button, and designed a different starting point for mainland China, Taiwan, Hong Kong, and Japan. In Japan, one postal code finishes the entry."
  - "Address re-entry rate of new users in Japan 11.1% → 0.5%, mainland China 6.8% → 3.8%, UPS label address-length errors 26.9% → 0.26%."
lang: en
ref: global-address
permalink: /en/work/global-address/
---
{% include ai-notice.html %}

<figure class="wide-figure ds-stats ds-stats--plain ds-col" aria-label="Key metrics after the revamp">
  <div><strong>0.5%</strong><span>Address re-entry rate of new users in Japan</span><small>11.1% before</small></div>
  <div><strong>3.8%</strong><span>Address re-entry rate of new users in mainland China</span><small>6.8% before</small></div>
  <div><strong>0.26%</strong><span>UPS label address-length errors</span><small>26.9% before</small></div>
</figure>

## Overview

This project redesigned the screen where overseas customers enter their shipping address on the MAKESTAR official store. From Seoul to Tokyo, Shanghai, Taipei, and Hong Kong, customers who write addresses in very different ways were all filling in the same form.

- **Period:** September to December 2026. The first revamp shipped on October 15 and the second on December 3.
- **Role:** Policy design, UX design, and UI design, with an 80% contribution.
- **Team:** Two designers, frontend and backend developers, the logistics planning team, and the customer care team

## Problem: the hot keyword in the issue channel

### It started with two words that kept coming back

“Address” and “shipping” kept showing up in our internal issue and suggestion channel. Nobody had assigned it to me, but I searched for reports with those keywords, read them one by one, and sorted them myself. After merging reports with the same cause, 21 remained, and they all ended the same way: the logistics planning team reissuing a shipping label by hand.

### Errors only surfaced right before shipping

A wrong address caused no trouble at checkout. The problem appeared just before shipping. At one point, 1,636 overseas orders came in with names and addresses that were not in English, and the WMS could not issue their labels.

### How big the problem was

The address validation logs showed that of 38,285 users who went through validation, 2.6%, or 1,008 people, never passed. 92% of them were in mainland China.

Labels carried a cost too. Overseas carriers accept addresses only in English, with up to 35 characters per line. From July to September, 2,777 of 10,336 orders sent with UPS (26.9%) went over that limit and failed at label issuance. That was one in four UPS labels, or 44 a day on average.

### The cause was the screen, not the customer

The failed addresses had something in common. Some went over 35 characters in English because the customer wrote the region they had already chosen into the detailed address field again. And 73% of the failures in mainland China came from district and county names that did not match. Customers did not get their own addresses wrong. The screen was making them write the same thing twice. In the end, the cause was the screen we had built.

## Cause: how our top three markets enter addresses

I started by looking at how people enter addresses in mainland China, Japan, and Taiwan, our three biggest markets by revenue. We were searching mainland China addresses, where errors were most frequent, through the Google address API. The research showed that mainland China, Hong Kong, and Taiwan use completely different address systems, and that in Japan it is common to enter the postal code first and have the rest filled in. I found four problems.

1. **The address section was too long.** The checkout page asked for too much at once, so the scroll was long, and countries with different address systems all used the same form. Customers needed a separate step that made it clear they were now entering an address.
2. **The Google API does not open in mainland China.** Even with a VPN, the address data was out of date. We needed something that worked in China without a VPN or accelerator.
3. **The structure made people enter addresses twice.** When a search returned nothing, customers tapped “Add address,” typed it in, and then had to pick the same district again in the region selector. This is where duplicated addresses came from.
4. **The postal code sits in a different place in each country.** China puts it last, Japan puts it first, and Hong Kong does not use one at all. We needed address databases or APIs published officially by each country or region.

## Solution 1: address entry opened by a button

I replaced the long address form on the checkout page with a single popup opened by a “Enter shipping address” button. Before, customers filled in the fields one by one inside the order form, and the entered address stayed spread out on the page. Now the button takes them into an address step, and each field comes with an example in the real format, starting with “e.g.,” and an input guide.

<figure class="wide-figure flow-slider">
  <div class="fs-tabs" role="tablist"><button type="button" role="tab" aria-selected="true" data-step="0"><span>1</span>Enter address</button><button type="button" role="tab" aria-selected="false" data-step="1"><span>2</span>Choose country</button><button type="button" role="tab" aria-selected="false" data-step="2"><span>3</span>Enter details</button><button type="button" role="tab" aria-selected="false" data-step="3"><span>4</span>Save and check</button></div>
  <div class="fs-panel" data-step="0">
    <div class="fs-text fs-asis"><span class="fs-tag">AS-IS</span><strong>Little guidance on how to enter or what was required</strong><p>Every field on the shipping address screen was laid out at once, so it wasn't clear what to fill in first.</p></div>
    <div class="fs-stage">
      <img src="{{ '/assets/work/address-flow/tobe-1.png' | relative_url }}" alt="Address entry step after the revamp" loading="lazy" width="402" height="874">
      <img class="fs-top" src="{{ '/assets/work/address-flow/asis-1.png' | relative_url }}" alt="Address entry step before the revamp" loading="lazy" width="402" height="874">
      <span class="fs-label fs-l">AS-IS</span><span class="fs-label fs-r">TO-BE</span>
      <span class="fs-handle" aria-hidden="true"></span>
      <input type="range" min="0" max="100" value="50" aria-label="Before and after comparison position for the address entry step">
    </div>
    <div class="fs-text fs-tobe"><span class="fs-tag">TO-BE</span><strong>A clear entry point</strong><p>It starts with a single “Enter shipping address” button in the shipping information on the payment screen.</p></div>
  </div>
  <div class="fs-panel" data-step="1" hidden>
    <div class="fs-text fs-asis"><span class="fs-tag">AS-IS</span><strong>Changing the country didn't change the address fields</strong><p>Whichever country was chosen, the same street search box and state, city, and postal code fields appeared.</p></div>
    <div class="fs-stage">
      <img src="{{ '/assets/work/address-flow/tobe-2.png' | relative_url }}" alt="Country selection step after the revamp" loading="lazy" width="402" height="874">
      <img class="fs-top" src="{{ '/assets/work/address-flow/asis-2.png' | relative_url }}" alt="Country selection step before the revamp" loading="lazy" width="402" height="874">
      <span class="fs-label fs-l">AS-IS</span><span class="fs-label fs-r">TO-BE</span>
      <span class="fs-handle" aria-hidden="true"></span>
      <input type="range" min="0" max="100" value="50" aria-label="Before and after comparison position for the country selection step">
    </div>
    <div class="fs-text fs-tobe"><span class="fs-tag">TO-BE</span><strong>An entry structure that starts with the country</strong><p>Choosing the country first brings up the fields and guidance for that country.</p></div>
  </div>
  <div class="fs-panel" data-step="2" hidden>
    <div class="fs-text fs-asis"><span class="fs-tag">AS-IS</span><strong>It wasn't clear how much the search result had filled in</strong><p>With no guidance on where to start the detailed address, people retyped the region name.</p></div>
    <div class="fs-stage">
      <img src="{{ '/assets/work/address-flow/tobe-3.png' | relative_url }}" alt="Address details step after the revamp" loading="lazy" width="402" height="874">
      <img class="fs-top" src="{{ '/assets/work/address-flow/asis-3.png' | relative_url }}" alt="Address details step before the revamp" loading="lazy" width="402" height="874">
      <span class="fs-label fs-l">AS-IS</span><span class="fs-label fs-r">TO-BE</span>
      <span class="fs-handle" aria-hidden="true"></span>
      <input type="range" min="0" max="100" value="50" aria-label="Before and after comparison position for the address details step">
    </div>
    <div class="fs-text fs-tobe"><span class="fs-tag">TO-BE</span><strong>Separating auto-filled and typed parts</strong><p>The selected region isn't retyped; the detailed address holds only the street, number, building, and unit.</p></div>
  </div>
  <div class="fs-panel" data-step="3" hidden>
    <div class="fs-text fs-asis"><span class="fs-tag">AS-IS</span><strong>No way to check the English label address</strong><p>Pressing “Save” ended the process, and the English address used on the label was never shown.</p></div>
    <div class="fs-stage">
      <img src="{{ '/assets/work/address-flow/tobe-4.png' | relative_url }}" alt="Save and check step after the revamp" loading="lazy" width="402" height="874">
      <img class="fs-top" src="{{ '/assets/work/address-flow/asis-4.png' | relative_url }}" alt="Save and check step before the revamp" loading="lazy" width="402" height="874">
      <span class="fs-label fs-l">AS-IS</span><span class="fs-label fs-r">TO-BE</span>
      <span class="fs-handle" aria-hidden="true"></span>
      <input type="range" min="0" max="100" value="50" aria-label="Before and after comparison position for the save and check step">
    </div>
    <div class="fs-text fs-tobe"><span class="fs-tag">TO-BE</span><strong>Checking and editing the saved result</strong><p>The local address and its English form are shown together and can be fixed right away with “Change.”</p></div>
  </div>
  <figcaption>For each of the four steps of shipping address entry, the before (AS-IS) and after (TO-BE) screens are layered. Drag the handle in the middle left and right to compare.</figcaption>
</figure>
<script>
document.querySelectorAll('.flow-slider').forEach(f => {
  const tabs = f.querySelectorAll('.fs-tabs button'), panels = f.querySelectorAll('.fs-panel');
  tabs.forEach(t => t.addEventListener('click', () => {
    tabs.forEach(x => x.setAttribute('aria-selected', x === t));
    panels.forEach(p => p.hidden = p.dataset.step !== t.dataset.step);
  }));
  f.querySelectorAll('.fs-stage').forEach(st => {
    const r = st.querySelector('input');
    const set = () => st.style.setProperty('--pos', r.value + '%');
    r.addEventListener('input', set); set();
  });
});
</script>

## Solution 2: a different form for each country and region

Once inside, the form changes with the chosen country or region. Being used only to Korean addresses, I could not guess the starting points, so I asked colleagues from each region one by one and opened popular local shopping sites' checkouts with them to decide the order of entry.

- **Mainland China:** Choose province, city, and district in order, and the English place name appears right below. The detailed address field takes only the road, number, and room.
- **Taiwan:** Choose a city or county and a district, and the postal code fills in automatically. The detailed address is shown in English alongside.
- **Hong Kong:** Search for a building name and the area and road are set together. Customers enter only the floor and unit.

Mainland China has no official address data and the volume is huge, so we picked the most reliable open-source data set. For Taiwan, Hong Kong, and Japan, we downloaded government address data into the MAKESTAR database and served it through our own API. That is how customers in China can now find their address without the Google API.

<figure class="wide-figure address-compare">
  <iframe src="{{ '/assets/work/address-regions.html' | relative_url }}" title="Prototype of the shipping address entry screen by country" loading="lazy" style="width:100%;height:860px;border:0;display:block"></iframe>
  <figcaption>Switch countries with the buttons above to compare which fields change on the same shipping address screen. Dimmed fields are common to all countries, and the fields under “Only in ○○ addresses” exist only for that country. Press “After saving” to see the local and English addresses that remain on the payment screen. (<a href="{{ '/assets/work/address-regions.html' | relative_url }}">Open in a new window</a>)</figcaption>
</figure>
<script>
addEventListener('message', e => {
  const h = e.data && e.data.addressCompareHeight;
  if (h) document.querySelectorAll('.address-compare iframe').forEach(f => { if (f.contentWindow === e.source) f.style.height = h + 'px'; });
});
</script>

Before payment, the local-language address the customer entered is shown next to the English address that will actually be used for overseas shipping. Customers can compare the address that will be printed on the label and fix it right there if something is wrong.

<div class="design-pair">
<figure class="design-detail">
  <a href="{{ '/assets/work/address-pinyin.png' | relative_url }}" aria-label="View full size: screen showing Guangdong under the selected 广东省 and Shenzhen under 深圳市"><img src="{{ '/assets/work/address-pinyin.png' | relative_url }}" alt="Screen showing Guangdong under the selected 广东省 and Shenzhen under 深圳市" loading="lazy"></a>
  <figcaption>English place names checked directly under the field</figcaption>
</figure>
<figure class="design-detail">
  <a href="{{ '/assets/work/address-saved.png' | relative_url }}" aria-label="View full size: shipping information showing the saved local address together with the English label address"><img src="{{ '/assets/work/address-saved.png' | relative_url }}" alt="Shipping information showing the saved local address together with the English label address" loading="lazy"></a>
  <figcaption>The final shipping address, which can be compared and edited before ordering</figcaption>
</figure>
</div>

## Solution 3: one postal code for Japan

For Japan, one postal code fills in the rest of the address. Customers tap the entry button in the empty shipping info, and choosing Japan switches the form to the Japanese address format. They enter the 7-digit postal code, pick an address from the results, and everything from the prefecture down to the town (町) is filled in. The finished checkout shows the recipient, phone number, and address at a glance.

<figure class="wide-figure">
<ol style="list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:20px 16px">
  <li style="margin:0"><img src="{{ '/assets/work/address-jp-flow-1.png' | relative_url }}" alt="Japanese address entry, step 1: Checkout before entry" loading="lazy" width="804" height="1748" style="width:100%;height:auto;display:block;border-radius:12px;box-shadow:0 0 0 1px var(--rule)"><p style="margin:.6rem 0 0;font-size:14px;line-height:1.45"><b>1. Checkout before entry</b><br><span style="color:var(--muted)">One entry button in the empty shipping info</span></p></li>
  <li style="margin:0"><img src="{{ '/assets/work/address-jp-flow-2.png' | relative_url }}" alt="Japanese address entry, step 2: Choose country or region" loading="lazy" width="804" height="1748" style="width:100%;height:auto;display:block;border-radius:12px;box-shadow:0 0 0 1px var(--rule)"><p style="margin:.6rem 0 0;font-size:14px;line-height:1.45"><b>2. Choose country or region</b><br><span style="color:var(--muted)">Picking Japan switches to the Japanese address form</span></p></li>
  <li style="margin:0"><img src="{{ '/assets/work/address-jp-flow-3.png' | relative_url }}" alt="Japanese address entry, step 3: Enter the 7-digit postal code" loading="lazy" width="804" height="1748" style="width:100%;height:auto;display:block;border-radius:12px;box-shadow:0 0 0 1px var(--rule)"><p style="margin:.6rem 0 0;font-size:14px;line-height:1.45"><b>3. Enter the 7-digit postal code</b><br><span style="color:var(--muted)">The rest of the address fills in</span></p></li>
  <li style="margin:0"><img src="{{ '/assets/work/address-jp-flow-4.png' | relative_url }}" alt="Japanese address entry, step 4: Pick an address from the results" loading="lazy" width="804" height="1748" style="width:100%;height:auto;display:block;border-radius:12px;box-shadow:0 0 0 1px var(--rule)"><p style="margin:.6rem 0 0;font-size:14px;line-height:1.45"><b>4. Pick an address from the results</b><br><span style="color:var(--muted)">Japanese address shown with its postal code</span></p></li>
  <li style="margin:0"><img src="{{ '/assets/work/address-jp-flow-5.png' | relative_url }}" alt="Japanese address entry, step 5: Address filled in" loading="lazy" width="804" height="1748" style="width:100%;height:auto;display:block;border-radius:12px;box-shadow:0 0 0 1px var(--rule)"><p style="margin:.6rem 0 0;font-size:14px;line-height:1.45"><b>5. Address filled in</b><br><span style="color:var(--muted)">Prefecture down to town, with romaji</span></p></li>
  <li style="margin:0"><img src="{{ '/assets/work/address-jp-flow-6.png' | relative_url }}" alt="Japanese address entry, step 6: Checkout after entry" loading="lazy" width="804" height="1748" style="width:100%;height:auto;display:block;border-radius:12px;box-shadow:0 0 0 1px var(--rule)"><p style="margin:.6rem 0 0;font-size:14px;line-height:1.45"><b>6. Checkout after entry</b><br><span style="color:var(--muted)">Recipient, phone, and address at a glance</span></p></li>
</ol>
  <figcaption>The six steps of entering a Japanese shipping address.</figcaption>
</figure>

I built four details into the screen so that a single postal code finishes the entry.

1. **A postal code field you tap to search.** “Find address by postal code” sits inside the field, so entry starts with a search instead of typing.
2. **Locked fields that preview what will be filled.** Prefecture, city, and town are locked with dimmed examples, so customers do not write the region again.
3. **Romaji right under each field.** Customers can check the English spelling that will be printed on the label while they type, before they save.
4. **Only one field to type.** Block number, building name, and room go into a single field, and the example follows the order Japanese people write addresses in.

<div class="design-pair">
<figure class="design-detail">
  <a href="{{ '/assets/work/address-jp-detail-before.png' | relative_url }}" aria-label="Before entry"><img src="{{ '/assets/work/address-jp-detail-before.png' | relative_url }}" alt="Before entry: Entry starts with a postal code search, and the fields to be filled are locked with dimmed examples." loading="lazy" width="1206" height="1066"></a>
  <figcaption><b>Before entry</b> Entry starts with a postal code search, and the fields to be filled are locked with dimmed examples.</figcaption>
</figure>
<figure class="design-detail">
  <a href="{{ '/assets/work/address-jp-detail-after.png' | relative_url }}" aria-label="After the postal code search"><img src="{{ '/assets/work/address-jp-detail-after.png' | relative_url }}" alt="After the postal code search: Prefecture down to town are filled in, with romaji under each field." loading="lazy" width="1206" height="1308"></a>
  <figcaption><b>After the postal code search</b> Prefecture down to town are filled in, with romaji under each field.</figcaption>
</figure>
</div>

## Results

After the first revamp, the share of new users in Japan who entered their address again fell from 11.1% to 0.5%, a 95% drop. This is the share of users entering a shipping address for the first time who corrected it and validated it again on the same day, comparing July to September with October 15 to December 11. Over the same period, mainland China went from 6.8% to 3.8%, and the difference was statistically significant in both regions (p&lt;0.001).

<figure class="wide-figure" style="max-width:var(--col);margin-inline:auto"><div class="diagram-scroll">{% include diagrams/address-reentry.en.svg %}</div><figcaption>Share of new users who saved an address at checkout and then entered it again. Based on address validation logs, new users only.</figcaption></figure>

UPS label address-length errors went from 26.9% to 1.2% after the first release, and to 0.26% after the second release moved the 35-character limit into the entry step. About 44 errors a day dropped to 0.4.

<figure class="wide-figure" style="max-width:var(--col);margin-inline:auto"><div class="diagram-scroll">{% include diagrams/address-ups.en.svg %}</div><figcaption>UPS label request records counted per order, split by release.</figcaption></figure>

## What comes next

- **Re-entry in mainland China:** It nearly halved, but at 3.8% it is still higher than Japan.
- **Customs information:** Information carriers need for customs, such as the recipient's ID in China, should also be collected at the entry step, just like the address.
