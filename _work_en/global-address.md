---
layout: project
title: Improving Address Entry for Global Shipping
company: MAKESTAR
period: 2-week sprints
role: Policy design and UI design
order: 1
card_year: "2026"
cover: /assets/ai-covers/global-address.png
show_card_description: true
cover_alt: "Three cards on a black background — a country list with CN selected, English place names under 广东省 and 深圳市, and a 35/35 character-count bar"
description: I cut overseas orders with address errors from up to about 400 per event to about 30. I redesigned the checkout so customers choose their country first and check the English shipping-label address themselves before they order.
tags: ["Policy design", "Commerce"]
tldr:
  - "The overseas checkout let addresses get entered twice or cut off on shipping labels, so the Logistics Planning team had to fix them one by one right before shipping."
  - "Policy design and UI design. I sorted 21 reports by cause, then set country-specific entry policies and user scenarios first."
  - "Max address errors per event: about 400 → about 30. Some events now have zero."
lang: en
ref: global-address
permalink: /en/work/global-address/
---
{% include ai-notice.html %}

## Overview

This project redesigned the structure and policies of the checkout form where customers enter an overseas shipping address on the MAKESTAR official store. The goal was to let customers find their address in a way that feels familiar for their shipping country, and to let them check the English address that will go on the shipping label before they order. That way, logistics staff would no longer have to fix addresses one at a time right before shipping.

Address entry had been patched several times since 2025. But in 2026, the limits of a structure built on the Google address API became clear. Sometimes we asked for a short English address for the label and got Chinese characters back. And in mainland China, Google address search didn't load at all. So in 2026 we decided to rethink address entry from scratch.

The first revamp (September 2026) rebuilt the checkout's entry flow and the per-country entry structure. The second revamp (November–December 2026) unified the search screens and input rules, which had differed by country. In both, I handled requirements gathering, policy, user scenario review, and design. I worked with a PM, a front-end developer, the Logistics Planning team, and the Customer Experience team. For most policies and user scenarios, I drafted them first and then got the PM's sign-off.

## Problem definition

Nobody asked for this project. Address-related reports kept coming into the internal report and suggestion channel, and from June 2026 they never stopped. Reports in the channel were filed as Jira tickets, so I started by pulling tickets with keywords like "address" and "postal code" and reading them one by one.

### Evidence: 30 reports

From February to December 2026, I collected about 30 reports and follow-up threads about addresses, shipping destinations, and postal codes. After merging follow-up comments with the same cause, 21 remained.

<details>
<summary>Evidence: see the 21 collected reports (newest first)</summary>
<figure class="wide-figure ds-table">
  <div class="scroll"><table><colgroup><col style="width:13%"><col style="width:17%"><col style="width:12%"><col style="width:38%"><col style="width:20%"></colgroup><thead><tr><th>Date</th><th>Reporting team</th><th>Country / target</th><th>Issue</th><th>Outcome</th></tr></thead><tbody><tr><td>12/03</td><td>China Business team</td><td>China</td><td>682 customs exceptions due to missing recipient ID information</td><td>Under review</td></tr><tr><td>12/02</td><td>Customer Experience team</td><td>Bahrain, etc.</td><td>When adding an address, the Save button is disabled with no hint about what to fix</td><td>Fixed in regular release</td></tr><tr><td>12/02</td><td>B2B Business team</td><td>All</td><td>Question about whether the address can be changed on orders awaiting payment</td><td>Inquiry</td></tr><tr><td>11/13–11/23</td><td>Logistics Planning team</td><td>China</td><td>Foreign permanent resident numbers sent as a different ID type, so label issuance was rejected</td><td>Code value change needed</td></tr><tr><td>11/19–11/24</td><td>Customer Experience team, Logistics Planning team</td><td>Taiwan, etc.</td><td>Need guidance on the recipient's English (passport) name and EZ WAY real-name verification</td><td>EZ WAY guidance implemented</td></tr><tr><td>11/19</td><td>B2B Business team</td><td>All</td><td>Shipping fee recalculated even though country and postal code didn't change</td><td>Fixed in regular release</td></tr><tr><td>11/13</td><td>Logistics Planning team</td><td>Overseas</td><td>Carrier rejected PO Box addresses, so boxes were held</td><td>Customer Experience team asked customers again</td></tr><tr><td>10/15</td><td>Logistics Planning team</td><td>Overseas</td><td>Label errors from non-English recipient names and addresses</td><td>Blocked non-English input</td></tr><tr><td>10/13</td><td>Customer Experience team</td><td>Overseas (admin)</td><td>State/province and city couldn't be selected when changing an address in the admin</td><td>Fixed in regular release</td></tr><tr><td>10/12</td><td>Customer Experience team</td><td>Japan</td><td>Outdated romanized data for merged municipalities caused registration to fail; customer couldn't buy before the event entry deadline</td><td>Data cleaned up, checked weekly</td></tr><tr><td>10/12</td><td>Logistics team</td><td>Overseas (UPS)</td><td>Long addresses saved earlier hit the UPS character limit, so labels failed</td><td>Safeguard logic planned</td></tr><tr><td>10/12</td><td>Logistics Planning team</td><td>China</td><td>Leftover Taiwan address values sent the wrong state/province</td><td>Release to prevent recurrence</td></tr><tr><td>10/01–10/06</td><td>Customer Experience team</td><td>Singapore</td><td>Entering an address didn't move on to payment, and saving the address failed</td><td>Resolved</td></tr><tr><td>Sep–12/03</td><td>Customer Experience team</td><td>All</td><td>Guidance text about changing the country when editing an address didn't match actual behavior</td><td>Policy under discussion</td></tr><tr><td>8/28</td><td>IX team</td><td>China</td><td>Address and postal code combination fell in the carrier's non-deliverable zone</td><td>Needs carrier check</td></tr><tr><td>8/13</td><td>Customer Experience team</td><td>Korea</td><td>Typing directly into the postal code field changed the value</td><td>Guided to use the search box</td></tr><tr><td>8/11</td><td>Customer Experience team</td><td>Overseas → Korea</td><td>Customer couldn't change the address themselves even before the shipping order was issued</td><td>Confirmed</td></tr><tr><td>7/22–7/23</td><td>Customer Experience team</td><td>US</td><td>Repeated "Save failed"; the address line 2 marked "optional" was actually required</td><td>Explained how to enter it</td></tr><tr><td>7/8–7/16</td><td>FX team, Logistics Planning team</td><td>France</td><td>On-screen address differed from the English label address (auto-conversion picked a different candidate)</td><td>Conversion logic improved</td></tr><tr><td>6/26</td><td>Customer Experience team</td><td>All</td><td>Addresses saved before the revamp were missing required values</td><td>Asked customers to re-enter</td></tr><tr><td>2/5–2/9</td><td>Customer Experience team</td><td>Korea, admin</td><td>Wrong postal codes, display issues in the postal code module, and admin fixes only showing after a refresh</td><td>Fixed</td></tr></tbody></table></div>
  <figcaption>Address-related reports collected from the internal report and suggestion channel in 2026. Follow-up comments with the same cause are grouped into one row, and ticket numbers, customer details, and order numbers are removed.</figcaption>
</figure>
</details>

The most common issue was customers entering the same address twice and going over the carrier's character limit. But once I grouped the reports, it was clear the problem wasn't one input field. The reports fell into five types.

<figure class="wide-figure ds-table">
  <div class="scroll"><table><colgroup><col style="width:20%"><col style="width:30%"><col style="width:34%"><col style="width:16%"></colgroup><thead><tr><th>Type</th><th>What's wrong</th><th>Typical cases</th><th>Where it shows up</th></tr></thead><tbody><tr><td><b>1. Blocked without knowing why</b></td><td>When saving or payment is blocked, nothing says which field is the problem</td><td>Only a disabled Save button or a repeated "Save failed"; address line 2 marked "optional" is actually required</td><td>Customer input</td></tr><tr><td><b>2. Country formats don't fit the screen</b></td><td>State/province, city, postal code systems, and romanization differ by country, but one template takes them all</td><td>Outdated romanized data for merged municipalities in Japan; typing directly into the Korean postal code field</td><td>Customer input</td></tr><tr><td><b>3. Input and label values differ</b></td><td>The on-screen address and the English label address are stored separately, and conversion errors or old values slip in between</td><td>A French address where auto-conversion picked the wrong candidate; leftover Taiwan values sending the wrong state/province</td><td>Label issuance</td></tr><tr><td><b>4. Carrier rules aren't in the input step</b></td><td>Each carrier accepts different address, name, and ID conditions, but none are checked at input</td><td>PO Box rejections, UPS character limit, non-English names, real-name verification for Taiwan customs</td><td>Label issuance, customs</td></tr><tr><td><b>5. Change policy and copy don't match</b></td><td>Rules for when an address can be changed, changing countries, and shipping fee differences don't match the on-screen copy, and each team understands them differently</td><td>Customer can't change the address even before the shipping order; country-change guidance text doesn't match actual behavior</td><td>After ordering</td></tr></tbody></table></div>
  <figcaption>About 30 address-related reports posted to the internal report and suggestion channel from February to December 2026, grouped into five types. Customers run into types 1 and 2 directly; types 3–5 blow up behind the scenes without the customer knowing.</figcaption>
</figure>

### Who pays, and when

Errors surfaced in three places: when the customer enters the address, when an operator fixes it in the admin, and when the label is issued and the package clears customs. Seen from each side, the same error turns into a different cost.

- **Customers:** When saving or payment is blocked, they don't know which field to fix. For purchases with an event entry deadline, that's simply a missed chance.
- **Customer Experience team:** They can't tell the cause, so they ask in the report channel every time, contact the customer again for the address, and fix it on their behalf. The admin edit screen also didn't allow some selections or was slow to reflect changes.
- **Logistics team:** Errors first show up when labels are issued the day before shipping. They hold the boxes and have to sort things out before the carrier pickup the next day to ship on schedule.

The last stage was the most expensive. And because the logistics team handles simple address errors themselves and only posts the hard ones to the channel, there were far more actual errors than reports.

### Root cause hypotheses

Working back from the five types, I set up four hypotheses about the root causes. Reports only show symptoms, so I kept the causes as hypotheses and planned to check them one by one while solving the problem.

<figure class="wide-figure ds-table">
  <div class="scroll"><table><colgroup><col style="width:46%"><col style="width:22%"><col style="width:32%"></colgroup><thead><tr><th>Hypothesis</th><th>Supporting types</th><th>How I checked it</th></tr></thead><tbody><tr><td><b>Address rules don't live in one place.</b> Country address formats, carrier limits, and customs information are scattered across the customer screens, conversion logic, and logistics steps.</td><td>2. Country formats · 4. Carrier rules</td><td>Redefined the per-country entry structure (step 3)</td></tr><tr><td><b>Validation comes too late.</b> Addresses are checked when the label is issued, not when they're entered.</td><td>4. Carrier rules</td><td>Moved the 35-character limit to the input step (step 6)</td></tr><tr><td><b>Customers can't see the label address.</b> The on-screen address differs from the English address that's actually sent.</td><td>3. Input vs. label values</td><td>Brought the English address onto the screen (step 4)</td></tr><tr><td><b>Failure messages aren't per field.</b> Customers only see a disabled button or a message like "Save failed."</td><td>1. Not knowing why</td><td>Moved error messages under the relevant field (step 6)</td></tr></tbody></table></div>
  <figcaption>The causes are hypotheses built backward from the reports. The right column shows where this case study deals with each one.</figcaption>
</figure>

### Problem statement

> Overseas customers enter addresses the way their own country does, but the checkout takes them all in one template without knowing country address formats or carrier conditions. So customers get blocked without knowing why, and even addresses that pass get caught again at the label stage, delaying shipments.

Turned into design questions, that became four:

1. How might we let customers see right away which field to fix when saving is blocked?
2. How might we make an address entered the local way into one the carrier will accept?
3. How might we catch, at input, the addresses that would fail at the label stage?
4. How might we let customers see and check the English address that will actually be shipped to?

The three scenes below are the problems that showed up most often and hit hardest.

### The same address, written twice

The old checkout had customers enter the address name, shipping country, recipient, phone number, and address all at once, inside the payment screen. Even after picking a region through Google address search, it was hard to tell how much of the address had been filled in, and the detail field gave no hint about where to start. As a result, customers retyped the province, city, district, or street they had already selected into the detail field, and the address got written twice.

### Addresses cut off on the label

Addresses made longer by duplication caused trouble again at shipping. Overseas carriers accept addresses only in English, and only up to 35 characters per line. The WMS and labels split addresses into 35-character chunks to match, so any address over the limit lost its end or got cut mid-word. Even when a label was issued, the carrier would judge the address unclear and ask again for the exact address.

When I checked with the Logistics Planning team, orders whose addresses couldn't be shortened to 35 characters showed up in every event: fewer than 10 at the low end and over 400 at the high end. Events with many overseas fans have over 1,000 overseas shipments alone, and at worst close to 40% of them needed address re-checks. Most of these orders came from Greater China and Japan. While staff shortened each one to 35 characters and compared it with the original address in the admin, on-site shipping got delayed too.

Sometimes it all hit at once. In June 2026, just two events held in Malaysia produced 195 and 353 label errors. UPS only accepts 35 characters on the first address line, and the long addresses had all been put on the first line.

<figure class="report-quotes">
  <div class="rq">
    <p class="rq-meta"><span class="rq-av rq-av3">L</span><b>Reply from the Logistics Planning team</b><span>September 2026 · Discussion on improving address entry</span></p>
    <blockquote>The cases you mentioned, where addresses can't be shortened, keep happening in every event. Per event it ranges from fewer than 10 to over 400.</blockquote>
    <blockquote>This work takes a lot of time and delays on-site shipping as well, so the urgency of improving it is fairly high.</blockquote>
    <p class="rq-ex"><span>Label line 1</span><code>Flat ○○ ○/F Tsim Sha Tsui Distr</code><span>Label line 2</span><code>ict ○○○○</code></p>
  </div>
  <figcaption>Excerpt from the internal channel where we discussed improving address entry. Label addresses split into 35-character chunks get cut mid-word (only the address structure is kept).</figcaption>
</figure>

### Regions where search doesn't load

The Google address search used in the old checkout doesn't load in mainland China, so customers had to transliterate local place names into English themselves. That led to spelling mistakes, and customers who knew their own address perfectly well still had to know its English spelling for overseas shipping to finish their order.

## Solution process

I used the five types from the problem definition as the units of the solution. For each type I set a direction and split the work between the first and second revamps.

<figure class="wide-figure ds-table">
  <div class="scroll"><table><colgroup><col style="width:30%"><col style="width:48%"><col style="width:22%"></colgroup><thead><tr><th>Problem type</th><th>Direction</th><th>Where it's covered</th></tr></thead><tbody><tr><td><b>1. Blocked without knowing why</b></td><td>Show guidance and error messages right under the relevant field</td><td><a href="#6-problems-found-in-operation-and-the-second-revamp">6 (2nd)</a></td></tr><tr><td><b>2. Country formats don't fit the screen</b></td><td>Choose the country first, then find the address from a starting point familiar to that country</td><td><a href="#2-a-checkout-that-asks-for-the-country-first">2</a>·<a href="#3-a-different-starting-point-for-each-country">3 (1st)</a></td></tr><tr><td><b>3. Input and label values differ</b></td><td>Show the English label address on screen, and unify the calculation between checkout and admin</td><td><a href="#4-bringing-the-english-address-onto-the-screen">4 (1st)</a> · <a href="#6-problems-found-in-operation-and-the-second-revamp">6 (2nd)</a></td></tr><tr><td><b>4. Carrier rules aren't in the input step</b></td><td>Enforce the 35-character limit at input, and put Taiwan real-name verification guidance on the input screen</td><td><a href="#6-problems-found-in-operation-and-the-second-revamp">6 (2nd)</a></td></tr><tr><td><b>5. Change policy and copy don't match</b></td><td>Include the post-order address change path in the second revamp's scope</td><td><a href="#6-problems-found-in-operation-and-the-second-revamp">6 (2nd)</a></td></tr></tbody></table></div>
  <figcaption>How, and at which step, each of the five types from the problem definition was solved. The first revamp mainly covered format problems customers hit directly (2, 3); the second covered problems that blow up at the label and operations stages (1, 4, 5).</figcaption>
</figure>

There were four causes, but the solution started from one question: where does the address go wrong, and who can fix it first?

### 1. Finding where addresses get long

Right before shipping, all the Logistics Planning team could do was trim already-long addresses to 35 characters, and the only way to tell which part was duplicated was to compare each one against the original. Customers, on the other hand, knew their address exactly but had no way to see which English address would go on the label. Addresses got long and out of order not at shipping, but in the checkout where customers first entered them, and the person who knew the address best was the customer.

As a root fix, we also considered splitting the address into three fields and passing them all the way to the WMS. But that needed a WMS update and outside development, so we decided to handle it separately alongside the logistics system upgrade schedule. The first revamp focused on the checkout input step, with two goals:

- Input: Let customers find their address with information used locally, and never retype parts that are already filled in.
- Save: Show the English label address alongside the original, and let customers edit it before ordering.

### 2. A checkout that asks for the country first

<p class="solves">Problem addressed <b>2. Country formats don't fit the screen</b></p>

Looking at the old checkout against those two goals, the first thing to change was the input order. The old checkout asked for the address name first and only asked for the shipping country in the third field. To show different input methods per country, the country had to come first. The payment amount and terms agreement were also mixed into the same screen, leaving no room for customers to review the address they had entered.

So I separated input from payment. The payment screen keeps only an "Enter address" button, which opens a separate input screen that starts with choosing the shipping country. After saving, the payment screen shows a summary card with the recipient, phone number, and address, plus a "Change" button, so customers can check once more before paying.

### 3. A different starting point for each country

<p class="solves">Problem addressed <b>2. Country formats don't fit the screen</b></p>

With the country chosen first, I mapped out what information people in each country think of first when looking up an address, and what data could fill it in. The old approach of one search box for every country couldn't handle regions where search doesn't load, like mainland China, or regions that write addresses in a different order.

I scoped it to the five places with the most orders, and put mainland China, where Google address search doesn't load, first in line.

How people in each country look up addresses wasn't something I could decide at my desk. Luckily, as a global company, we had native-speaker colleagues from each region. I asked them, "What do you type first when you enter an address?" and went through the checkouts of popular local stores like Amazon and Taobao with each of them, one by one, to see which form felt most familiar.

| Country | Starting point for finding an address | Why |
| --- | --- | --- |
| Korea | Street name search | The search method customers know best |
| Mainland China | Select province → city → district | Google address search doesn't load, so an administrative-area list is needed instead of search |
| Hong Kong | Search by building name, then enter floor and unit | Addresses are written by building, so finding the building also sets the district and street |
| Taiwan | Select city/county and district, then postal code fills in automatically | A local address API can match administrative areas and postal codes |
| Japan | Search by 7-digit postal code | Japan Post data can fill in the prefecture, municipality, and town (町) |

Once the starting points were set, we needed data to fill them. Japan, Taiwan, and Hong Kong had government-published address data. Mainland China had no public official data and a huge volume, so we picked the most reliable open-source dataset. Getting API permission for public data took a long time, so we chose to download the data into our DB and serve it through the MAKESTAR API.

The starting point differs by country, but the flow is the same everywhere: whatever is found by search or selection fills in automatically, and the customer types only what's missing. For example, in mainland China, after choosing province, city, and district, the first detail line takes only the street and number, and the second only the building and unit. That removes any reason to retype the region name already selected.

<figure class="wide-figure address-compare">
  <iframe src="{{ '/assets/work/address-regions.html' | relative_url }}" title="Prototype of the shipping address input screen by country" loading="lazy" style="width:100%;height:860px;border:0;display:block"></iframe>
  <figcaption>Switch countries with the buttons above to compare which fields change on the same address screen. Dimmed fields are common to all countries; the fields under "Only for ○○ addresses" are specific to that country. Click "After saving" to see the local and English addresses that remain on the payment screen. (<a href="{{ '/assets/work/address-regions.html' | relative_url }}">Open in a new window</a>)</figcaption>
</figure>
<script>
addEventListener('message', e => {
  const h = e.data && e.data.addressCompareHeight;
  if (h) document.querySelectorAll('.address-compare iframe').forEach(f => { if (f.contentWindow === e.source) f.style.height = h + 'px'; });
});
</script>

### 4. Bringing the English address onto the screen

<p class="solves">Problem addressed <b>3. Input and label values differ</b></p>

Splitting input methods alone didn't meet the second goal. Customers still couldn't tell what English address their local-language address would turn into on the label. I considered automatically translating or shortening the English address, but didn't go that way. More customers than expected weren't familiar with English addresses, and in Japanese addresses the same kanji is read differently depending on the place name, so machine output couldn't be trusted as is. Above all, auto-translation needed the Google API, so it wouldn't work for the mainland China customers who needed help most. In the end, only the customer could judge whether the address was right.

So I decided to bring the English address, which had lived only inside the system, onto the screen twice: during input and after saving.

During input, the English spelling appears under the field as soon as a place name is selected. For a Chinese address, choosing "深圳市" shows "Shenzhen" right below it, so customers don't have to transliterate place names themselves, and if they picked the wrong region, they can re-select right away.

<figure class="design-detail">
  <a href="{{ '/assets/work/address-pinyin.png' | relative_url }}" aria-label="View full size: screen showing Guangdong under the selected 广东省 and Shenzhen under 深圳市"><img src="{{ '/assets/work/address-pinyin.png' | relative_url }}" alt="Screen showing Guangdong under the selected 广东省 and Shenzhen under 深圳市" loading="lazy"></a>
  <figcaption>English place names, checked right under the input field</figcaption>
</figure>

After saving, the local-language address and the English label address are shown together, so customers can compare them side by side and fix anything missing right away via "Change." Just as "A座1201室" at the end of the local address corresponds to "Room 1201, Block A" at the start of the English address, customers can check for themselves that even the most specific delivery details made it into the English address.

<figure class="design-detail">
  <a href="{{ '/assets/work/address-saved.png' | relative_url }}" aria-label="View full size: shipping information showing the saved local-language address together with the English label address"><img src="{{ '/assets/work/address-saved.png' | relative_url }}" alt="Shipping information showing the saved local-language address together with the English label address" loading="lazy"></a>
  <figcaption>The final shipping address, ready to compare and edit before ordering</figcaption>
</figure>

### 5. Testing with native-speaker colleagues' home addresses

Before release, after internal team testing, I built prototypes of each country's input screen and asked colleagues from each region to enter their own home addresses. Watching them enter addresses without getting stuck convinced me that keeping a different address format and input order for each country was the right call.

Separating input from payment added one level of depth to the screens, but didn't add any input fields. Many of the colleagues in the test said it was easy to see what they had entered and how far they'd gotten.

### 6. Problems found in operation and the second revamp

<p class="solves">Problem addressed <b>1. Not knowing why · 3. Input vs. label values · 4. Carrier rules · 5. Change policy</b></p>

After the first revamp, I kept watching the report and suggestion channel, this time for problems happening outside the checkout. Reports that the English spelling looked wrong on orders with a changed address had existed since August 2026, before the first revamp. In October, right after it, the same problem came back in the path where operators edit addresses in the admin. The checkout now showed the local and English addresses together, but the admin had nothing like that yet. And operators fixing addresses in the admin on customers' behalf was not rare: 22 cases in October and 56 in November.

<figure class="report-quotes">
  <div class="rq">
    <p class="rq-meta"><span class="rq-av">C</span><b>Report from the Customer Experience team</b><span>August 2026 · Before the first revamp · Shipping</span></p>
    <p class="rq-title">Detail address shown in the English address field after an address change</p>
    <blockquote>The customer originally entered a shipping address in China, changed it to a Korean address, and then asked to change it back to the Chinese address. We changed it to the requested address, but the text inside the parentheses of the street address is showing up as the detail address. Could you please check whether the change went through correctly?</blockquote>
  </div>
  <div class="rq">
    <p class="rq-meta"><span class="rq-av">C</span><b>Report from the Customer Experience team</b><span>October 2026 · Right after the first revamp · Shipping</span></p>
    <p class="rq-title">Reflecting English address changes when the address is changed</p>
    <blockquote>The customer entered the address in the wrong order, so we corrected it, but when they checked again after ordering, it had reverted to the earlier wrong order and they contacted us. (…) We changed the address in the admin, but the English address field still shows "(…)", the English conversion of the original input, in the same order.</blockquote>
    <p class="rq-ex"><span>Wrong format</span><code>(block no.) 地名 4丁目、(unit)</code><span>Correct format</span><code>地名 4-(block no.)-(unit)</code></p>
    <div class="rq-reply"><p class="rq-meta"><span class="rq-av rq-av2">I</span><b>Reply from the IX team</b></p>
    <blockquote>For Japanese orders, when the address was changed in the admin, there was a bug where the old English address wasn't cleared and stayed in front of the new English address when saved.</blockquote></div>
  </div>
  <figcaption>Excerpts from the internal issue report channel. Order numbers, customer details, and actual addresses are removed; only the address structure is kept.</figcaption>
</figure>

The admin's English conversion bug was fixed in a regular release, but the bigger problem was that the checkout and the admin calculated the same address differently. Also, in the first revamp, the search screens and error messages built separately for each country were inconsistent, and addresses over 35 characters could only be shortened by the Logistics Planning team after they were saved. The second revamp, which started in November 2026, set out to clean up these three things, along with the path for changing an address after ordering.

- **Moving the 35-character limit to input:** Fields sent as a single label line, like the detail address, now block input beyond 35 characters and show "You can enter up to 35 characters in English," so customers can adjust the address length themselves while entering it. Blocking input could make some people abandon their order, but 35 characters is a carrier rule; if we don't follow it, shipping gets blocked anyway. MAKESTAR customers know exactly which album and event they want, so I expected little drop-off, and addresses that still don't fit after shortening are directed to customer support. More customers have also started using package forwarding services: of orders that changed the shipping country after ordering between September 30 and November 25, 2026, 80% changed from their original country to Korea.
- **Unifying the search screens:** Japan and Hong Kong now use the same "Find address" window to search by postal code or by street or building name. For Taiwan, I placed EZ WAY real-name verification guidance right under the shipping country and under the recipient and phone number.
- **Unifying checkout and admin calculations:** I aligned the logic that splits the label address into two lines into one, and reviewed the admin's order address edit screen as well.

For situations that mockups alone couldn't cover, like failed searches or no results, I built the Japan and Hong Kong address input as HTML prototypes to check them. During development, I went through the screens one by one with the developer and set these policies:

- Show "Enter address manually" only when there are no search results, not when results exist
- If the region list fails to load, let customers type into the empty list instead of asking them to retry
- Always show guidance and error messages right under the relevant field; if disallowed characters are entered, show only the guidance message without listing the characters

The second revamp shipped in the regular release in the first week of December, and nothing unusual has come up since.

## Results

After the revamp, entering an address changed from filling everything in at once inside the payment screen to a flow where customers choose the country first, find the address in the way that fits that country, check the English label address, and save.

<figure class="wide-figure flow-slider">
  <div class="fs-tabs" role="tablist"><button type="button" role="tab" aria-selected="true" data-step="0"><span>1</span>Enter address</button><button type="button" role="tab" aria-selected="false" data-step="1"><span>2</span>Choose country</button><button type="button" role="tab" aria-selected="false" data-step="2"><span>3</span>Enter details</button><button type="button" role="tab" aria-selected="false" data-step="3"><span>4</span>Save and check</button></div>
  <div class="fs-panel" data-step="0">
    <div class="fs-text fs-asis"><span class="fs-tag">AS-IS</span><strong>Little guidance on how to enter or what was required</strong><p>Every field on the address screen was laid out at once, so it wasn't clear what to fill in first.</p></div>
    <div class="fs-stage">
      <img src="{{ '/assets/work/address-flow/tobe-1.png' | relative_url }}" alt="Address entry step after the revamp" loading="lazy" width="402" height="874">
      <img class="fs-top" src="{{ '/assets/work/address-flow/asis-1.png' | relative_url }}" alt="Address entry step before the revamp" loading="lazy" width="402" height="874">
      <span class="fs-label fs-l">AS-IS</span><span class="fs-label fs-r">TO-BE</span>
      <span class="fs-handle" aria-hidden="true"></span>
      <input type="range" min="0" max="100" value="50" aria-label="Before/after comparison position for the address entry step">
    </div>
    <div class="fs-text fs-tobe"><span class="fs-tag">TO-BE</span><strong>A clear entry point</strong><p>It starts from a single "Enter address" button in the shipping info on the payment screen.</p></div>
  </div>
  <div class="fs-panel" data-step="1" hidden>
    <div class="fs-text fs-asis"><span class="fs-tag">AS-IS</span><strong>Changing the country didn't change the address fields</strong><p>Whichever country you picked, the same street search box and state, city, and postal code fields appeared.</p></div>
    <div class="fs-stage">
      <img src="{{ '/assets/work/address-flow/tobe-2.png' | relative_url }}" alt="Country selection step after the revamp" loading="lazy" width="402" height="874">
      <img class="fs-top" src="{{ '/assets/work/address-flow/asis-2.png' | relative_url }}" alt="Country selection step before the revamp" loading="lazy" width="402" height="874">
      <span class="fs-label fs-l">AS-IS</span><span class="fs-label fs-r">TO-BE</span>
      <span class="fs-handle" aria-hidden="true"></span>
      <input type="range" min="0" max="100" value="50" aria-label="Before/after comparison position for the country selection step">
    </div>
    <div class="fs-text fs-tobe"><span class="fs-tag">TO-BE</span><strong>Country comes first</strong><p>Once the country is chosen, the fields and guidance for that country appear.</p></div>
  </div>
  <div class="fs-panel" data-step="2" hidden>
    <div class="fs-text fs-asis"><span class="fs-tag">AS-IS</span><strong>You couldn't see how much the search had filled in</strong><p>With no hint about where the detail address should start, people retyped region names.</p></div>
    <div class="fs-stage">
      <img src="{{ '/assets/work/address-flow/tobe-3.png' | relative_url }}" alt="Address detail step after the revamp" loading="lazy" width="402" height="874">
      <img class="fs-top" src="{{ '/assets/work/address-flow/asis-3.png' | relative_url }}" alt="Address detail step before the revamp" loading="lazy" width="402" height="874">
      <span class="fs-label fs-l">AS-IS</span><span class="fs-label fs-r">TO-BE</span>
      <span class="fs-handle" aria-hidden="true"></span>
      <input type="range" min="0" max="100" value="50" aria-label="Before/after comparison position for the address detail step">
    </div>
    <div class="fs-text fs-tobe"><span class="fs-tag">TO-BE</span><strong>Auto-filled and typed parts are separated</strong><p>The selected region isn't retyped; the detail address takes only the street and number, and the building and unit.</p></div>
  </div>
  <div class="fs-panel" data-step="3" hidden>
    <div class="fs-text fs-asis"><span class="fs-tag">AS-IS</span><strong>No way to see the English label address</strong><p>Pressing "Save" was the end of it; the English address for the label never appeared.</p></div>
    <div class="fs-stage">
      <img src="{{ '/assets/work/address-flow/tobe-4.png' | relative_url }}" alt="Save and check step after the revamp" loading="lazy" width="402" height="874">
      <img class="fs-top" src="{{ '/assets/work/address-flow/asis-4.png' | relative_url }}" alt="Save and check step before the revamp" loading="lazy" width="402" height="874">
      <span class="fs-label fs-l">AS-IS</span><span class="fs-label fs-r">TO-BE</span>
      <span class="fs-handle" aria-hidden="true"></span>
      <input type="range" min="0" max="100" value="50" aria-label="Before/after comparison position for the save and check step">
    </div>
    <div class="fs-text fs-tobe"><span class="fs-tag">TO-BE</span><strong>Check and edit what was saved</strong><p>The local-language address and English spelling are shown together, with "Change" to fix them right away.</p></div>
  </div>
  <figcaption>Before (AS-IS) and after (TO-BE) screens are layered for each of the four address entry steps. Drag the handle in the middle left and right to compare.</figcaption>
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

Customers can now see and fix how their address will appear on the label before ordering, and the Logistics Planning team was spared much of the work of comparing against originals and trimming addresses right before shipping. The second revamp moved the 35-character limit to the input step and unified the checkout and admin calculations, cleaning up the problems the first revamp had left outside the checkout.

## Quantitative results

Before the revamp, a single event had anywhere from fewer than 10 to over 400 orders needing address checks, and shipping was sometimes delayed while the Logistics Planning team trimmed and fixed them one by one.

<figure class="bar-chart" aria-label="Maximum address errors per event, as checked by the Logistics Planning team. Before: about 400. Recent: about 30.">
  <figcaption><strong>Maximum address errors per event</strong></figcaption>
  <div class="bc-rows">
    <span>Before</span><span class="bc-track" aria-hidden="true"><span class="bc-bar bc-before" style="--v:100%"></span></span><strong>About 400</strong>
    <span>Recent</span><span class="bc-track" aria-hidden="true"><span class="bc-bar bc-after" style="--v:7.5%"></span></span><strong>About 30</strong>
  </div>
</figure>

<figure class="report-quotes">
  <div class="rq">
    <p class="rq-meta"><span class="rq-av rq-av3">L</span><b>Reply from the Logistics Planning team</b><span>After the revamp · Reply to a request to check the improvement</span></p>
    <blockquote>Before, there were up to about 400 in a single event. Recently it's at most 30 per event, and some events have no address errors at all.</blockquote>
    <blockquote>Lately, rather than address errors, the trend is SF ID errors and FedEx Europe M-PID errors.</blockquote>
  </div>
  <figcaption>Excerpt from an internal channel: the Logistics Planning team's answer when asked about error counts after the revamp.</figcaption>
</figure>

After the first revamp, orders with address errors dropped from up to about 400 per event to around 30, and some events had no address errors at all. Since we didn't also track total orders per event, this compares counts, not error rates. The nature of the remaining errors has changed, too. They now come not from address formats but from customs information each carrier requires, like recipient ID for SF and M-PID for FedEx shipments to Europe. That's the part of type 4 in the problem definition (carrier rules aren't in the input step) that hasn't moved into the input step yet, and it's the next task. The second revamp shipped in the first week of December, and I plan to check again on the same basis.
