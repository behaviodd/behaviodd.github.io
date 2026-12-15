---
layout: project
title: Improving Address Entry for Global Shipping
company: MAKESTAR
period: 2026.09–12, first and second revamps
role: Policy design and UI design
order: 2
card_year: "2026"
cover: /assets/ai-covers/global-address.png
show_card_description: true
cover_alt: "Three cards on a black background — a country list of KR, CN, JP, HK, and TW with CN selected, English place names under 广东省 and 深圳市, and a 35/35 character-count bar"
description: I rebuilt the overseas checkout so customers choose their country first and check the English shipping-label address themselves, cutting the UPS label address-length error rate from 26.9% to 0.26%.
tags: ["Policy design", "Research", "Commerce"]
tldr:
  - "Customers from every country wrote their addresses into the same fields, and long addresses got cut off on overseas shipping labels, so the logistics team fixed them by hand before shipping."
  - "Instead of cutting addresses at the label step, I chose to stop the problem in the checkout where addresses are first created, and designed country-specific starting points, an English address check, and a 35-character limit at entry, from policy to screens."
  - "UPS label address-length errors 26.9% → 0.26%, address re-entry rate of new users in Japan 11.1% → 0.5%."
lang: en
ref: global-address
permalink: /en/work/global-address/
---
{% include ai-notice.html %}

<figure class="wide-figure ds-stats ds-stats--plain ds-col" aria-label="Key metrics after the revamp">
  <div><strong>0.26%</strong><span>UPS label address-length error rate</span><small>26.9% before. About 44 a day down to 0.4</small></div>
  <div><strong>0.5%</strong><span>Address re-entry rate of new users in Japan</span><small>11.1% before</small></div>
  <div><strong>About 30</strong><span>Max address errors per event</span><small>About 400 before</small></div>
</figure>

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

## Overview

This project redesigned the structure and policies of the checkout where customers enter overseas shipping addresses on the MAKESTAR official store. Address entry had been revised several times since 2025, but in 2026 the limits of a structure that relied on the Google address API became clear. Requests for English label addresses sometimes came back in Chinese characters, and Google address search did not load at all in mainland China. So we decided to plan address entry again from scratch.

The first revamp (released October 15) rebuilt the entry flow and the country-specific entry structure, and the second revamp (released December 3) unified the search screens and entry rules that had differed by country. In both, I was responsible for gathering requirements, case research, setting policies, user scenarios, and design. I worked with the PM, frontend developers, the Logistics Planning team, and the Customer Experience team, and for most policies and scenarios I made the first decision and then got the PM's confirmation.

## Problem definition

### Nobody asked for this

Words like “address” and “shipping address” kept showing up in the internal report channel, and from June 2026 they never stopped. I gathered the reports by keyword and read them one by one. With follow-up threads there were about 30, and after merging those with the same cause, 21 remained.

<details>
<summary>Evidence: see the 21 collected reports (newest first)</summary>
<figure class="wide-figure ds-table">
  <div class="scroll"><table><colgroup><col style="width:13%"><col style="width:17%"><col style="width:12%"><col style="width:38%"><col style="width:20%"></colgroup><thead><tr><th>Date</th><th>Reporting team</th><th>Country / scope</th><th>Issue</th><th>Outcome</th></tr></thead><tbody><tr><td>12/03</td><td>China Business team</td><td>China</td><td>682 customs issues due to missing recipient ID information</td><td>Under review</td></tr><tr><td>12/02</td><td>Customer Experience team</td><td>Bahrain, etc.</td><td>When adding a shipping address, the save button is disabled with no guidance on what to fix</td><td>Fixed in a regular release</td></tr><tr><td>12/02</td><td>B2B Business team</td><td>All</td><td>Question about whether the shipping address can be changed on orders awaiting payment</td><td>Inquiry</td></tr><tr><td>11/13~11/23</td><td>Logistics Planning team</td><td>China</td><td>Foreign permanent resident numbers sent as a different ID type, so labels were rejected</td><td>Code value change needed</td></tr><tr><td>11/19~11/24</td><td>Customer Experience team · Logistics Planning team</td><td>Taiwan, etc.</td><td>Need for guidance on the recipient's English name (passport name) and EZ WAY real-name verification</td><td>EZ WAY guidance implemented</td></tr><tr><td>11/19</td><td>B2B Business team</td><td>All</td><td>Shipping fee recalculated even though the country and postal code were unchanged</td><td>Fixed in a regular release</td></tr><tr><td>11/13</td><td>Logistics Planning team</td><td>Overseas</td><td>Carrier refused PO Box addresses, so boxes were put on hold</td><td>Customer Experience team asked customers again</td></tr><tr><td>10/15</td><td>Logistics Planning team</td><td>Overseas</td><td>Label errors from non-English recipient names and addresses</td><td>Blocked to accept English only</td></tr><tr><td>10/13</td><td>Customer Experience team</td><td>Overseas (admin)</td><td>State/province and city could not be selected when changing addresses in the admin</td><td>Fixed in a regular release</td></tr><tr><td>10/12</td><td>Customer Experience team</td><td>Japan</td><td>Outdated romanized data for merged address areas caused registration to fail; the customer couldn't purchase before the event entry deadline</td><td>Data cleaned up; weekly checks</td></tr><tr><td>10/12</td><td>Logistics team</td><td>Overseas (UPS)</td><td>Long addresses saved earlier hit the UPS character limit, so labels failed to issue</td><td>Automatic splitting at the label step released (10/15); some handled manually</td></tr><tr><td>10/12</td><td>Logistics Planning team</td><td>China</td><td>Leftover Taiwan address values caused the wrong state/province to be sent</td><td>Recurrence-prevention release</td></tr><tr><td>10/01~10/06</td><td>Customer Experience team</td><td>Singapore</td><td>After entering an address, checkout would not move to payment and the address failed to save</td><td>Resolved</td></tr><tr><td>Sep.~12/03</td><td>Customer Experience team</td><td>All</td><td>The country-change notice shown when changing addresses did not match actual behavior</td><td>Policy under discussion</td></tr><tr><td>8/28</td><td>IX team</td><td>China</td><td>Address and postal code combination fell in a zone the carrier can't deliver to</td><td>Carrier confirmation needed</td></tr><tr><td>8/13</td><td>Customer Experience team</td><td>Korea</td><td>Value changed because the user typed directly into the postal code field</td><td>Guided to use the search box</td></tr><tr><td>8/11</td><td>Customer Experience team</td><td>Overseas → Korea</td><td>Customer couldn't change the shipping address themselves even before the shipping instruction</td><td>Confirmed</td></tr><tr><td>7/22~7/23</td><td>Customer Experience team</td><td>USA</td><td>Repeated “save failed”; the detailed address marked “optional” was actually required</td><td>Explained how to enter</td></tr><tr><td>7/8~7/16</td><td>FX team · Logistics Planning team</td><td>France</td><td>Address on screen differed from the English label address (automatic conversion picked a different candidate)</td><td>Conversion logic improved</td></tr><tr><td>6/26</td><td>Customer Experience team</td><td>All</td><td>Required values empty in shipping addresses saved before the revamp</td><td>Asked to re-enter</td></tr><tr><td>2/5~2/9</td><td>Customer Experience team</td><td>Korea · admin</td><td>Postal code entered incorrectly, postal code module display issue, admin edits only reflected after refresh</td><td>Fixed</td></tr></tbody></table></div>
  <figcaption>Address-related reports collected from the internal report and suggestion channel in 2026. Follow-up comments with the same cause are grouped into one row, and ticket numbers, customer information, and order numbers have been removed.</figcaption>
</figure>
</details>

The most frequent problem was customers entering the same address twice and exceeding the length carriers accept. But once grouped, the problem wasn't in a single field. The reports fell into five types: two that customers ran into directly, and three that blew up behind the scenes without customers knowing.

<figure class="wide-figure ds-table">
  <div class="scroll"><table><colgroup><col style="width:28%"><col style="width:50%"><col style="width:22%"></colgroup><thead><tr><th>Type</th><th>What's wrong</th><th>Where it surfaces</th></tr></thead><tbody><tr><td><b>1. Blocked without knowing why</b></td><td>Saving or payment is blocked, but nothing says which field is the problem</td><td>Customer entry</td></tr><tr><td><b>2. Country formats don't fit the screen</b></td><td>Regions, cities, postal code systems, and romanization differ by country, but one form takes them all</td><td>Customer entry</td></tr><tr><td><b>3. Entered value differs from the label value</b></td><td>The on-screen address and the English label address are stored separately, and conversion errors or old values slip in between</td><td>Label issuing</td></tr><tr><td><b>4. Carrier rules aren't part of entry</b></td><td>Each carrier accepts different addresses, names, and IDs, but nothing checks them at entry</td><td>Label issuing, customs</td></tr><tr><td><b>5. Change policies and copy don't match</b></td><td>When addresses can change, country changes, and shipping fee differences don't match the on-screen copy</td><td>After ordering</td></tr></tbody></table></div>
  <figcaption>The 21 reports grouped into five types. The first revamp mainly handled types 2 and 3, and the second mainly handled 1, 3, 4, and 5.</figcaption>
</figure>

The same error cost different people different things depending on who found it and when. Customers didn't know which field to fix, and for purchases with an event entry deadline, that meant a missed chance. The Customer Experience team didn't know the cause, so they asked in the channel every time, contacted customers again, and fixed addresses on their behalf. The logistics team paid the most. Errors first surfaced when labels were issued the day before shipping, so boxes went on hold and the problem had to be solved before the carrier's pickup the next day.

The address validation logs pointed the same way. Of 38,285 people who went through validation, 1,008 (2.6%) never passed, and 92% of them were in mainland China. In mainland China, 73% of failures came from district and county names that didn't match the validation data. Right before shipping, 1,636 overseas orders whose names and addresses weren't in English also got stuck because the WMS couldn't issue their labels.

### Addresses cut off on the label

Overseas carriers take addresses in English, up to 35 characters per line. The WMS and labels split addresses into 35-character lines to match, so addresses lengthened by duplicate entry were passed on cut off mid-word. Following the cause, it wasn't just one character limit. UPS accepts three 35-character address fields, but our label integration used only two, so anything past 70 characters was never sent at all.

<figure class="report-quotes">
  <div class="rq">
    <p class="rq-meta"><span class="rq-av rq-av3">L</span><b>Inquiry from the logistics center</b><span>September 2026 · WMS development inquiry channel</span></p>
    <p class="rq-title">Addresses entered by users are not printed as entered on shipping labels</p>
    <blockquote>Each carrier has a different character limit for address fields. UPS provides three address fields, each limited to 35 characters. With the current implementation, UPS can only take up to 70 characters, and anything in a user's address beyond 70 characters is not sent.</blockquote>
    <blockquote>Solutions: ① Add a third address field and use it for label printing — requires WMS work ② Build a UI/UX that applies each carrier's policies in common — requires improvements to the commerce site</blockquote>
    <div class="rq-reply"><p class="rq-meta"><span class="rq-av rq-av2">W</span><b>Reply from the WMS vendor</b></p>
    <blockquote>Adding a new address column looks like it would require many changes to the WMS, so it would be good to discuss this in detail when we work on the upgrade.</blockquote></div>
  </div>
  <figcaption>Excerpt from an internal channel where the logistics center asked the WMS vendor why label addresses were being cut off. Of the two solutions in this inquiry, ② is this checkout revamp, and ① remains a task for the logistics system upgrade.</figcaption>
</figure>

When I checked with the Logistics Planning team, orders whose address couldn't be shortened to 35 characters showed up in every event, from fewer than 10 to more than 400 per event. In events with over 1,000 overseas orders, close to 40% sometimes needed their address checked again, mostly from Greater China and Japan. In June 2026, two events in Malaysia alone produced 195 and 353 label errors at once.

<figure class="report-quotes">
  <div class="rq">
    <p class="rq-meta"><span class="rq-av rq-av3">L</span><b>Reply from the Logistics Planning team</b><span>September 2026 · Discussion on improving address entry</span></p>
    <blockquote>The cases you mentioned where addresses can't be shortened are occurring continuously in every event. Per event, there are as few as under 10 and as many as over 400.</blockquote>
    <blockquote>This work takes a considerable amount of time and is also delaying on-site shipping, so the urgency of the improvement is fairly high.</blockquote>
    <p class="rq-ex"><span>Label line 1</span><code>Flat ○○ ○/F Tsim Sha Tsui Distr</code><span>Label line 2</span><code>ict ○○○○</code></p>
  </div>
  <figcaption>Excerpt from an internal channel where improvements to address entry were discussed. Label addresses split into 35-character chunks break in the middle of words (only the structure of the address is kept).</figcaption>
</figure>

> Overseas customers enter addresses the way their own country does, but the checkout takes them all in one form without knowing each country's address format or carrier conditions. So customers get blocked without knowing why, and even addresses that pass get caught again at the label step, delaying shipping.

## Moments that called for judgment

### 1. Fixing it in the checkout, not on the label

The fix could live in three places. The logistics center's inquiry to the WMS vendor already named two: add a third address field and pass addresses split all the way to the WMS (①), or change the checkout to reflect carrier rules (②). On top of that, long addresses could be split automatically at the step where labels are sent.

Fundamentally, ① was right. But the scope of WMS changes was large, so it was decided to handle it with the logistics system upgrade. Splitting at the label step got a real test. On October 12, three days before the first release, 278 long addresses saved before the revamp hit the UPS character limit and stopped overseas shipping for two events. The development team released a safeguard that split addresses to UPS specs at the label step and solved most of them, but 11 addresses from Japan and Taiwan had irregular patterns and had to be handled by hand.

When a machine cuts from behind, it doesn't know where to break. Even the Logistics Planning team, right before shipping, could only tell which part was duplicated by comparing each address with the original. The person who knew the address exactly was the user, and the place where addresses grew long and got scrambled was the checkout where users first entered them. So I kept label-step splitting as a safeguard for addresses already saved, and changed the checkout so new addresses would be created within the rules from the start.

### 2. A different starting point for each country, not one search box

Every service that ships abroad runs into address entry, so before narrowing the reports down to symptoms of our own product, I looked at services that had faced the same problem first: address components from global commerce platforms and payment services, overseas checkout usability research, carrier label rules, and checkouts from Chinese and Japanese commerce. Most kept each country's address format as data and changed the order and labels of fields when a country was chosen. So I moved the country to the front and separated entry from payment, leaving only an “Enter shipping address” button on the payment screen.

The most common solution in the cases was to let users search and pick an address, then fill in the rest. But the assumption that search would load everywhere didn't hold for us. Instead, I decided to use what users think of first when writing an address in each country as the starting point, and as someone used only to Korean addresses, I couldn't decide that by guessing. I asked colleagues from each region, one by one, “what do you enter first when typing an address,” and opened checkouts from shopping sites widely used in their region, such as Amazon or Taobao, together to see which form felt familiar.

<figure class="wide-figure ds-table">
  <div class="scroll"><table><colgroup><col style="width:16%"><col style="width:32%"><col style="width:52%"></colgroup><thead><tr><th>Country</th><th>Starting point for finding the address</th><th>Why we chose it</th></tr></thead><tbody><tr><td>Korea</td><td>Street name search</td><td>The search method most familiar to users</td></tr><tr><td>Mainland China</td><td>Select province, city, and district in order</td><td>Google address search doesn't load, so an administrative-division list is needed instead of search</td></tr><tr><td>Hong Kong</td><td>Search by building name, then enter floor and unit</td><td>Addresses are written by building, so finding the building also sets the district and street</td></tr><tr><td>Taiwan</td><td>Select city/county and district, and the postal code fills in</td><td>Local address data can match administrative divisions and postal codes</td></tr><tr><td>Japan</td><td>7-digit postal code search</td><td>Japan Post data can fill in everything from the prefecture to the town (町)</td></tr></tbody></table></div>
  <figcaption>We targeted the five places with the most orders, and put mainland China, where Google search doesn't load, first in line.</figcaption>
</figure>

Once the starting points were set, we needed data to fill them. Japan, Taiwan, and Hong Kong had government-published address data, but mainland China had no official data and the volume was huge, so we chose the most reliable open-source dataset. Getting permission for public data APIs took a long time, so we downloaded the data into a DB and served it through the MAKESTAR API.

The starting points differ, but the flow stays the same: what is found gets filled in automatically, and users type only what is missing. In mainland China, after choosing the province, city, and district, users are guided to enter only the street, number, building, and unit in the detailed address, which removes any reason to retype the region. Each field also has a real-format example starting with “e.g.” and a guide saying what goes in that field.

For Japan, a postal code alone is enough to finish the address. When Japan is chosen, the postal code field turns into a “Find address by postal code” search, and entering the 7 digits and picking a result fills in everything from the prefecture down to the town (町). The fields that will be filled are locked in advance with a faded example, so nobody types the region again, and the romanized text that will print on the label appears right under each field so it can be checked before saving. The only field users type in is a single one for the block number, building name, and room, and its example follows the order in which addresses are written in Japan.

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

Before release, I turned the country-specific screens into a prototype and asked the same colleagues to enter their own home addresses. Separating entry from payment added one step, but the number of fields didn't grow, and many said it was easy to see what they had entered and how far.

### 3. Showing the English address instead of translating it

Even with separate entry methods, users still couldn't tell what English address their local address would become on the label. We considered translating or shortening English addresses automatically, but didn't adopt it. More users than expected weren't familiar with English addresses, and in Japanese addresses the same characters are read differently by place name, so machine output couldn't be trusted as is. Above all, automatic translation needed the Google API, which meant it couldn't help the mainland China users who needed help most.

Payment services in the cases also handle both local and romanized addresses, but they usually store the romanized value behind the scenes without showing it. We were different in that this value goes straight onto the label, and only the customer can correct it when it's wrong. So we brought the English address that had lived only inside the system onto the screen twice. While entering, the English name appears under the field as soon as a place is selected, and after saving, the local address and the English label address appear side by side. Users can check for themselves that “A座1201室” at the end of the local address made it into “Room 1201, Block A” at the start of the English one.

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

### 4. Cleaning up on save, then blocking 35 characters at entry

In the first revamp, addresses were cleaned up the moment they were saved. Even the same address changes length when full-width and half-width digits, differently shaped quotes and dashes, or doubled spaces get mixed in, and characters a label can't take slip through. Some customers always skip the guidance or paste an address from somewhere else, so on save we convert full-width to half-width, unify quotes and dashes, check for disallowed characters, and collapse spaces, in that order. Then we check that no label line goes over 35 characters and that every street and unit number in the original appears in the English address, and if any check fails, the field to fix is pointed out right under it. The English address the customer checked is not translated again on save, so the address the customer saw is the one that reaches the label.

After the first release, the UPS address-length error rate dropped from 26.9% to 1.2%. But as I kept watching the report channel, problems now came from outside the checkout. When operators fixed an address in the admin, the old English address stayed behind, and operators fixed addresses in the admin on customers' behalf 22 times in October and 56 times in November. The checkout now showed the English address, but the admin didn't yet.

<figure class="report-quotes">
  <div class="rq">
    <p class="rq-meta"><span class="rq-av">C</span><b>Report from the Customer Experience team</b><span>August 2026 · Before the first revamp · Shipping</span></p>
    <p class="rq-title">Detail address shown in the English address field after an address change</p>
    <blockquote>The customer originally entered a shipping address in China, changed it to a Korean address, and then asked to change it back to the Chinese address. We changed it to the requested address, but the text inside the parentheses of the street address is showing up as the detailed address. Could you please check whether the change went through correctly?</blockquote>
  </div>
  <div class="rq">
    <p class="rq-meta"><span class="rq-av">C</span><b>Report from the Customer Experience team</b><span>October 2026 · Right after the first revamp · Shipping</span></p>
    <p class="rq-title">Reflecting English address changes when the address is changed</p>
    <blockquote>The customer had entered their address in the wrong order, so we corrected it, but when they checked again after ordering, it had changed back to the previous wrong order, and they contacted us. (…) We changed the address in the admin, but the English address field still shows ‘(…)’, the English conversion of the previously entered content, in the same order.</blockquote>
    <p class="rq-ex"><span>Wrong format</span><code>(block no.) 地名 4丁目、(unit)</code><span>Correct format</span><code>地名 4-(block no.)-(unit)</code></p>
    <div class="rq-reply"><p class="rq-meta"><span class="rq-av rq-av2">I</span><b>Reply from the IX team</b></p>
    <blockquote>For Japanese orders, there was a bug where changing the address in the admin didn't clear the existing English address, and it stayed in front of the new English address when saved.</blockquote></div>
  </div>
  <figcaption>Excerpts from the internal issue report channel. Order numbers, customer information, and actual addresses have been removed, leaving only the address structure.</figcaption>
</figure>

The bug was fixed in a regular release, but the bigger problem was that the checkout and the admin calculated the same address differently. Left as is, the same problem could return even after fixing one bug. The search screens and error guidance built separately for each country in the first revamp were also inconsistent, and addresses over 35 characters were still caught only after pressing save. In the second revamp, we unified the calculation that splits label addresses into two lines across the checkout and the admin, unified the Japan and Hong Kong search into the same “Find address” window, and moved the 35-character limit to the moment of entry.

Blocking input beyond 35 characters took some thought, since it could make some people give up on ordering. But 35 characters is a rule set by carriers, and if it isn't followed, shipping gets blocked in the end. MAKESTAR customers know exactly which album and event they want, so we expected drop-off to be small, and addresses that still didn't fit after shortening were directed to customer support. In fact, from September 30 to November 25, 80% of orders that changed their shipping country after ordering switched from the original country to Korea, which we read as more customers using package forwarding addresses.

Situations hard to check with mockups alone, such as no search results, were built as HTML prototypes for Japan and Hong Kong and matched one by one with the developers. That's when we set the policies: “Enter address manually” appears only when there are no search results, a failed region list lets users type directly instead of asking them to retry, and error messages always sit directly under the relevant field.

### 5. Solutions we didn't adopt

We didn't bring over every solution from the cases.

- **Automatic splitting of pasted addresses:** It greatly reduces the entry burden, but Greater China and Japanese addresses have no spaces between units, so the split results are hard to trust. The burden of checking wrongly split addresses falls back on the customer.
- **Single-field address entry:** It avoids the country-format problem, but labels take addresses in 35-character lines, so someone has to split them again right before shipping anyway.
- **Automatic translation and shortening, and passing three fields to the WMS:** For the reasons above, these were either not adopted or moved to the logistics system upgrade schedule.

## Results

The flow became: choose the country first, find the address the way that country does it, check the English label address, then save. We checked the effect in three places: the label, entry, and the logistics floor.

<figure class="wide-figure" style="max-width:var(--col);margin-inline:auto"><div class="diagram-scroll">{% include diagrams/address-ups.en.svg %}</div><figcaption>UPS label address-length error rate, split by release. The transition period before the revamp (October 1 to 14) was almost unchanged.</figcaption></figure>

The share of UPS labels with address-length errors was 26.9% in July to September and stayed at 26.2% just before the revamp, October 1 to 14. It fell to 1.2% after the first release on October 15 and to 0.26% after the second release on December 3, which moved the 35-character limit to entry, taking errors from about 44 a day to 0.4.

<figure class="wide-figure" style="max-width:var(--col);margin-inline:auto"><div class="diagram-scroll">{% include diagrams/address-reentry.en.svg %}</div><figcaption>Share of new users who saved an address at checkout and then entered it again.</figcaption></figure>

The share of new users who entered a saved address again fell from 11.1% (576 of 5,180) to 0.5% (25 of 4,591) in Japan and from 6.8% to 3.8% in mainland China, and both differences were statistically significant (p&lt;0.001). We compared July to September with the period after the first release (October 15 to December 11).

<figure class="bar-chart" aria-label="Maximum address errors per event, as checked by the Logistics Planning team. Before: about 400. Recently: about 30.">
  <figcaption><strong>Maximum address errors per event</strong></figcaption>
  <div class="bc-rows">
    <span>Before</span><span class="bc-track" aria-hidden="true"><span class="bc-bar bc-before" style="--v:100%"></span></span><strong>About 400</strong>
    <span>Recently</span><span class="bc-track" aria-hidden="true"><span class="bc-bar bc-after" style="--v:7.5%"></span></span><strong>About 30</strong>
  </div>
</figure>

<figure class="report-quotes">
  <div class="rq">
    <p class="rq-meta"><span class="rq-av rq-av3">L</span><b>Reply from the Logistics Planning team</b><span>After the revamp · Reply to a request to check the improvement rate</span></p>
    <blockquote>Before, there were as many as about 400 in a single event, but recently it's at most 30 in an event, and some events now have no address errors at all.</blockquote>
    <blockquote>Recently, rather than address errors, the trend is toward SF ID errors and FedEx Europe M-PID errors.</blockquote>
  </div>
  <figcaption>Excerpt from an internal channel with the Logistics Planning team's answer when asked about error counts after the revamp.</figcaption>
</figure>

The maximum address errors per event felt by the Logistics Planning team also fell from about 400 to about 30, and some events had no address errors at all. The kind of remaining errors changed too. They now come not from address formats but from customs information each carrier requires, such as recipient IDs for SF and M-PID for FedEx shipments to Europe.

## Limitations and next steps

- **The comparison is between periods.** There was no A/B test, and the period after the second release is still short, so we keep checking by the same measure.
- **Mainland China hasn't come down as far as Japan.** Its re-entry rate nearly halved, but at 3.8% it is still higher than Japan's, and it's the next place to look.
- **Customs information isn't part of entry yet.** Information carriers require, like recipient IDs for China and M-PID for Europe, should be checked at entry just like addresses.
- **The policy for changing addresses after ordering and passing three fields to the WMS** continue as a policy discussion and as part of the logistics system upgrade.

## Retrospective

What stayed with me most was that the people who fix errors and the people who can prevent them are different. Right before shipping, the Logistics Planning team could only shorten addresses that had already grown long, and even automatic splitting at the label step left 11 addresses to be handled by hand. In the end, the solution was to leave the check to the person who knows the address exactly, and to move carrier rules onto the screen that person sees.

The first release also wasn't the end. Once the checkout was fixed, the same problem came in through another door, the admin, and if I hadn't kept watching the report channel, I couldn't have set the scope of the second revamp.
