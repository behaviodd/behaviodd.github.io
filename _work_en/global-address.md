---
layout: project
title: Improving Address Entry for Global Shipping
company: MAKESTAR
period: 2026.09–12, first and second revamps
role: Policy design and UI design
order: 3
card_year: "2026"
cover: /assets/ai-covers/global-address.png
show_card_description: true
cover_alt: "Three cards on a black background — a country list of KR, CN, JP, HK, and TW with CN selected, English place names under 广东省 and 深圳市, and a 35/35 character-count bar"
description: I cut the UPS label address-length error rate from 26.9% to 0.26% and the address re-entry rate of new users in Japan from 11.1% to 0.5%. I redesigned the checkout so customers choose their country first and check the English shipping-label address themselves before they order.
tags: ["Policy design", "Research", "Commerce"]
tldr:
  - "The overseas checkout let addresses get entered twice or cut off on shipping labels, so the Logistics Planning team had to fix addresses one by one right before shipping."
  - "Policy design and UI design. I found the problem through internal reports, refined the problem definition with address-entry cases from overseas commerce, then sorted 21 reports to set country-specific entry policies and user scenarios."
  - "UPS label address-length errors 26.9% → 0.26% (about 44 a day → 0.4), address re-entry rate of new users in Japan 11.1% → 0.5%. Max address errors per event also fell from about 400 to about 30."
lang: en
ref: global-address
permalink: /en/work/global-address/
---
{% include ai-notice.html %}

## Overview

Improving Address Entry for Global Shipping was a project to redesign the structure and policies of the checkout where customers enter overseas shipping addresses on the MAKESTAR official store. The goal was to let customers find their address in the way they are used to for their shipping country, and to check the English address that will appear on the shipping label before they order, so that logistics staff would no longer have to fix addresses one by one right before shipping.

Address entry had been revised several times since 2025. But in 2026, the limits of a structure that relied on the Google address API became clear. Requests for short English addresses for shipping labels sometimes came back in Chinese characters, and Google address search did not load at all in mainland China. So in 2026 we decided to plan address entry again from scratch.

The first revamp (released October 15, 2026) rebuilt the checkout's entry flow and the country-specific entry structure. The second revamp (released December 3, 2026) unified the search screens and entry rules that had differed by country. In both revamps, I was responsible for gathering requirements, case research, setting policies, checking user scenarios, and design. I worked with the PM, frontend developers, the Logistics Planning team, and the Customer Experience team. For most policies and user scenarios, I made the first decision and then got the PM's confirmation.

## Case research: who faced the same problem first

The address problem first came to my attention through an internal report channel. But address entry is a problem every service that ships overseas faces. Before narrowing the reports down to symptoms of our product alone, I looked at how services that had run overseas shipping and multilingual checkouts before us defined and solved this problem. I reviewed address-entry components from global commerce platforms and payment services, usability research on international checkout, web-standard address form guides, carriers' shipping-label rules, and commerce checkouts in China, Japan, and Korea.

<figure class="wide-figure ds-table">
  <div class="scroll"><table><colgroup><col style="width:20%"><col style="width:30%"><col style="width:26%"><col style="width:24%"></colgroup><thead><tr><th>Source</th><th>Problem defined</th><th>Common solution</th><th>What we took from it</th></tr></thead><tbody>
  <tr><td><b>Global commerce platforms</b></td><td>A single address form cannot hold the order and fields that differ by country</td><td>Keep each country's address format as data, and change field order and labels when a country is chosen</td><td>A structure that asks for the country first</td></tr>
  <tr><td><b>Usability research on international checkout</b></td><td>When labels and formats differ from their own country's, users can't finish entry, and manually typed addresses contain typos</td><td>Country-specific labels, and address lookup that searches and fills fields automatically</td><td>Fill what was found; type only what is missing</td></tr>
  <tr><td><b>Web-standard address form guides</b></td><td>Validation that assumes a “typical address,” and a second address line with an unclear role</td><td>Accept a wide range of formats, and explain each field's role and errors field by field</td><td>Explain the roles within the detail address field; show errors under the relevant field</td></tr>
  <tr><td><b>Payment services' address components</b></td><td>The same address is needed in two forms: local script and romanized</td><td>Store both local and romanized values and use whichever fits the purpose</td><td>Handle both the local and English address</td></tr>
  <tr><td><b>Carrier shipping-label rules</b></td><td>Overseas carriers limit each address line to around 35 characters; anything longer is cut off or the label is rejected</td><td>Split the overflow onto the next line, or limit length at entry</td><td>Move the 35-character limit to the entry step</td></tr>
  <tr><td><b>Mainland China commerce</b></td><td>Addresses are written from largest to smallest unit, and foreign map search is unavailable</td><td>Select province → city → district step by step, then type only the detailed address</td><td>Province, city, and district selection for mainland China</td></tr>
  <tr><td><b>Japanese commerce</b></td><td>Forced full-width/half-width characters and manual address entry cause drop-off</td><td>A postal code fills in everything from prefecture down to town (町)</td><td>Japanese 7-digit postal code search</td></tr>
  <tr><td><b>Korean overseas shipping services</b></td><td>Splitting state, city, and detailed address into separate fields is hard</td><td>Paste the whole address and it is split into fields automatically</td><td>Considered but not adopted (section 8)</td></tr>
  </tbody></table></div>
  <figcaption>A summary of how services that ran overseas shipping and multilingual checkouts before us defined and solved the address-entry problem.</figcaption>
</figure>

The cases started from different places, but the ways they defined the problem came down to four.

1. **One form can't hold every country's format.** Address order, units, and notation differ by country.
2. **Errors come with manual entry.** Especially when people are asked to retype information that is already known, or when it is unclear what goes where.
3. **Carrier rules only surface after entry.** Character counts and character restrictions are first checked when the label is created.
4. **The value on screen differs from the value actually used.** Customers enter addresses in their local language, but the label uses a romanized address.

Using these four as criteria, I gathered and sorted the reports that had piled up internally.

## Problem definition

No one asked for this project at first. Address-related reports kept coming into the internal report and suggestion channel, and from June 2026 they never stopped. Since reports in the channel were filed as Jira tickets, I started by collecting tickets with keywords such as “address” and “postal code” and reading them one by one.

### Evidence: 21 reports

From February to December 2026, I collected about 30 reports and follow-up threads related to addresses, shipping destinations, and postal codes. After merging follow-up comments with the same cause, 21 remained.

<details>
<summary>Evidence: see the 21 collected reports (newest first)</summary>
<figure class="wide-figure ds-table">
  <div class="scroll"><table><colgroup><col style="width:13%"><col style="width:17%"><col style="width:12%"><col style="width:38%"><col style="width:20%"></colgroup><thead><tr><th>Date</th><th>Reporting team</th><th>Country / scope</th><th>Issue</th><th>Outcome</th></tr></thead><tbody><tr><td>12/03</td><td>China Business team</td><td>China</td><td>682 customs issues due to missing recipient ID information</td><td>Under review</td></tr><tr><td>12/02</td><td>Customer Experience team</td><td>Bahrain, etc.</td><td>When adding a shipping address, the save button is disabled with no guidance on what to fix</td><td>Fixed in a regular release</td></tr><tr><td>12/02</td><td>B2B Business team</td><td>All</td><td>Question about whether the shipping address can be changed on orders awaiting payment</td><td>Inquiry</td></tr><tr><td>11/13~11/23</td><td>Logistics Planning team</td><td>China</td><td>Foreign permanent resident numbers sent as a different ID type, so labels were rejected</td><td>Code value change needed</td></tr><tr><td>11/19~11/24</td><td>Customer Experience team · Logistics Planning team</td><td>Taiwan, etc.</td><td>Need for guidance on the recipient's English name (passport name) and EZ WAY real-name verification</td><td>EZ WAY guidance implemented</td></tr><tr><td>11/19</td><td>B2B Business team</td><td>All</td><td>Shipping fee recalculated even though the country and postal code were unchanged</td><td>Fixed in a regular release</td></tr><tr><td>11/13</td><td>Logistics Planning team</td><td>Overseas</td><td>Carrier refused PO Box addresses, so boxes were put on hold</td><td>Customer Experience team asked customers again</td></tr><tr><td>10/15</td><td>Logistics Planning team</td><td>Overseas</td><td>Label errors from non-English recipient names and addresses</td><td>Blocked to accept English only</td></tr><tr><td>10/13</td><td>Customer Experience team</td><td>Overseas (admin)</td><td>State/province and city could not be selected when changing addresses in the admin</td><td>Fixed in a regular release</td></tr><tr><td>10/12</td><td>Customer Experience team</td><td>Japan</td><td>Outdated romanized data for merged address areas caused registration to fail; the customer couldn't purchase before the event entry deadline</td><td>Data cleaned up; weekly checks</td></tr><tr><td>10/12</td><td>Logistics team</td><td>Overseas (UPS)</td><td>Long addresses saved earlier hit the UPS character limit, so labels failed to issue</td><td>Automatic splitting at the label step released (10/15); some handled manually</td></tr><tr><td>10/12</td><td>Logistics Planning team</td><td>China</td><td>Leftover Taiwan address values caused the wrong state/province to be sent</td><td>Recurrence-prevention release</td></tr><tr><td>10/01~10/06</td><td>Customer Experience team</td><td>Singapore</td><td>After entering an address, checkout would not move to payment and the address failed to save</td><td>Resolved</td></tr><tr><td>Sep.~12/03</td><td>Customer Experience team</td><td>All</td><td>The country-change notice shown when changing addresses did not match actual behavior</td><td>Policy under discussion</td></tr><tr><td>8/28</td><td>IX team</td><td>China</td><td>Address and postal code combination fell in a zone the carrier can't deliver to</td><td>Carrier confirmation needed</td></tr><tr><td>8/13</td><td>Customer Experience team</td><td>Korea</td><td>Value changed because the user typed directly into the postal code field</td><td>Guided to use the search box</td></tr><tr><td>8/11</td><td>Customer Experience team</td><td>Overseas → Korea</td><td>Customer couldn't change the shipping address themselves even before the shipping instruction</td><td>Confirmed</td></tr><tr><td>7/22~7/23</td><td>Customer Experience team</td><td>USA</td><td>Repeated “save failed”; the detailed address marked “optional” was actually required</td><td>Explained how to enter</td></tr><tr><td>7/8~7/16</td><td>FX team · Logistics Planning team</td><td>France</td><td>Address on screen differed from the English label address (automatic conversion picked a different candidate)</td><td>Conversion logic improved</td></tr><tr><td>6/26</td><td>Customer Experience team</td><td>All</td><td>Required values empty in shipping addresses saved before the revamp</td><td>Asked to re-enter</td></tr><tr><td>2/5~2/9</td><td>Customer Experience team</td><td>Korea · admin</td><td>Postal code entered incorrectly, postal code module display issue, admin edits only reflected after refresh</td><td>Fixed</td></tr></tbody></table></div>
  <figcaption>Address-related reports collected from the internal report and suggestion channel in 2026. Follow-up comments with the same cause are grouped into one row, and ticket numbers, customer information, and order numbers have been removed.</figcaption>
</figure>
</details>

The most frequent problem was the same address being entered twice and going over the character count the carrier accepts. But once grouped, it was clear that the problem was not in a single input field. The reports fell into five types.

<figure class="wide-figure ds-table">
  <div class="scroll"><table><colgroup><col style="width:20%"><col style="width:30%"><col style="width:34%"><col style="width:16%"></colgroup><thead><tr><th>Type</th><th>What's wrong</th><th>Typical cases</th><th>Where it shows up</th></tr></thead><tbody><tr><td><b>1. Blocked without knowing why</b></td><td>When saving or payment is blocked, nothing says which field is the problem</td><td>Only the save button is disabled or “save failed” repeats; the detailed address marked “optional” is actually required</td><td>Customer entry</td></tr><tr><td><b>2. Country formats don't fit the screen</b></td><td>State/province, city, postal code systems, and romanization differ by country, but one form takes them all</td><td>Outdated romanized data for merged address areas in Japan; typing directly into the Korean postal code field</td><td>Customer entry</td></tr><tr><td><b>3. Input value differs from label value</b></td><td>The on-screen address and the English label address are stored separately, and conversion errors or old values creep in between</td><td>A French address where automatic conversion picked the wrong candidate; a state/province sent wrongly because an old Taiwan address value remained</td><td>Label issuing</td></tr><tr><td><b>4. Carrier rules missing at entry</b></td><td>Each carrier accepts different address, name, and ID conditions, but none are checked at entry</td><td>PO Box addresses refused, UPS character limit, non-English names, real-name verification for Taiwan customs</td><td>Label issuing · customs</td></tr><tr><td><b>5. Change policy and copy don't match</b></td><td>When addresses can be changed, country changes, and shipping fee difference rules differ from the on-screen copy, and teams understand them differently</td><td>Customer can't change the address even before the shipping instruction; the country-change notice doesn't match actual behavior</td><td>After ordering</td></tr></tbody></table></div>
  <figcaption>About 30 address-related reports posted to the internal report and suggestion channel from February to December 2026, grouped into five types. Customers experience types 1 and 2 directly; types 3–5 break out behind the scenes without the customer knowing.</figcaption>
</figure>

Three of the five types overlapped directly with the definitions from the case research. Type 2 was the same problem as “one form can't hold every country's format,” type 3 as “the value on screen differs from the value actually used,” and type 4 as “carrier rules only surface after entry.” “Errors come with manual entry” was mixed throughout types 2 and 3. In contrast, type 1 (blocked without knowing why) and type 5 (change policy and copy don't match) were not major topics in the cases; they came from how our own product was operated.

### Who pays, and when

Errors surfaced in three places: when the customer enters the address, when an operator fixes it in the admin, and when the label is issued and the package clears customs. Seen from each perspective, the same error becomes a different cost.

- **Customers:** When saving or payment is blocked, they don't know which field to fix. For purchases with an event entry deadline, that becomes a missed chance.
- **Customer Experience team:** With no way to know the cause, they ask in the report channel every time, contact the customer again for the address, and fix it on their behalf. The admin edit screen also had fields that couldn't be selected or changes that were slow to reflect.
- **Logistics team:** Errors first surface when labels are issued the day before shipping. Boxes are put on hold, and the problem has to be solved before the carrier's pickup the next day to ship on schedule. Fixing addresses and reissuing labels all landed on the logistics team, and event shipments were held up by this work.

The last stage was the most expensive. On top of that, the logistics team handled simple address errors themselves and only posted difficult cases to the channel, so far more errors actually occurred than were reported.

The more reports I read, the clearer one thing became. In the name of “global” commerce, customers in Japan, mainland China, and the US were all writing their addresses into the same fields.

### Problem statement

> Overseas customers enter addresses the way their own country does, but the checkout takes them all in one form without knowing each country's address format or carrier conditions. So customers get blocked without knowing why, and even addresses that pass get caught again at the label step, delaying shipping.

Turned into design questions, the statement became four.

1. How might we let customers see right away which field to fix when saving is blocked?
2. How might an address entered the way the customer's country does it become one the carrier can accept?
3. How might we filter out, at entry, addresses that would get caught at the label step?
4. How might customers see and check the English address that will actually be shipped?

The three scenes below are the problems that appeared most often and with the most impact.

### The same address, written twice

The old checkout had customers enter the address name, shipping country, recipient, contact, and address all at once inside the payment screen. Even when users selected an area with Google address search, it was hard to tell how much of the address had been filled in, and the detailed address field gave no guidance on where to start. As a result, users retyped the province, city, district, or street name they had already selected into the detailed address, producing duplicated addresses.

### Addresses cut off on the label

Addresses made longer by duplication became a problem again at shipping. Overseas carriers accept addresses only in English, up to 35 characters per line. Because the WMS and the labels also split addresses into 35-character chunks to fit this rule, addresses over the limit were sent with their ends cut off or broken in the middle of a word. Even when a label was issued, the carrier would judge the address unclear and ask again for the exact address.

The problem was not only the character limit. UPS accepts three 35-character address fields, but our label integration used only two of them. So the most we could send to UPS was 70 characters, and anything beyond 70 characters was not sent at all.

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

When I checked with the Logistics Planning team, orders whose addresses couldn't be shortened to 35 characters or fewer were occurring steadily in every event, from fewer than 10 to more than 400 per event. Events with many overseas fans had over 1,000 overseas shipments alone, and at peak, close to 40% of them needed their addresses checked again. Most of these orders came from users in Greater China and Japan. While staff shortened each of these orders to 35 characters and compared them with the original address in the admin, on-site shipping was delayed as well.

Sometimes errors came all at once. In June 2026, two events held in Malaysia alone produced 195 and 353 label errors. UPS accepts only 35 characters in the first address line, but long addresses had been put entirely in the first line.

<figure class="report-quotes">
  <div class="rq">
    <p class="rq-meta"><span class="rq-av rq-av3">L</span><b>Reply from the Logistics Planning team</b><span>September 2026 · Discussion on improving address entry</span></p>
    <blockquote>The cases you mentioned where addresses can't be shortened are occurring continuously in every event. Per event, there are as few as under 10 and as many as over 400.</blockquote>
    <blockquote>This work takes a considerable amount of time and is also delaying on-site shipping, so the urgency of the improvement is fairly high.</blockquote>
    <p class="rq-ex"><span>Label line 1</span><code>Flat ○○ ○/F Tsim Sha Tsui Distr</code><span>Label line 2</span><code>ict ○○○○</code></p>
  </div>
  <figcaption>Excerpt from an internal channel where improvements to address entry were discussed. Label addresses split into 35-character chunks break in the middle of words (only the structure of the address is kept).</figcaption>
</figure>

### Regions where search doesn't load

The Google address search used in the old checkout did not load in mainland China, so users had to translate local place names into English themselves. This sometimes led to spelling errors, and even though users knew their own address, they had to know its English form used for overseas shipping to complete their order.

## Solution process

I used the five types grouped in the problem definition as the units of the solution. I set a direction for each type and split them between the first and second revamps.

<figure class="wide-figure ds-table">
  <div class="scroll"><table><colgroup><col style="width:30%"><col style="width:48%"><col style="width:22%"></colgroup><thead><tr><th>Problem type</th><th>Solution direction</th><th>Covered in</th></tr></thead><tbody><tr><td><b>1. Blocked without knowing why</b></td><td>Show guidance and error messages directly under the relevant field</td><td><a href="#7-problems-found-in-operation-and-the-second-revamp">7 (2nd)</a></td></tr><tr><td><b>2. Country formats don't fit the screen</b></td><td>Choose the country first, and let users find the address from a starting point familiar in each country</td><td><a href="#2-a-checkout-that-asks-for-the-country-first">2</a>·<a href="#3-a-different-starting-point-for-each-country">3 (1st)</a></td></tr><tr><td><b>3. Input value differs from label value</b></td><td>Bring the English label address onto the screen, normalize the address on save, and unify the calculations in the checkout and the admin</td><td><a href="#4-bringing-the-english-address-onto-the-screen">4 (1st)</a> · <a href="#5-filtering-once-more-on-save">5 (1st)</a> · <a href="#7-problems-found-in-operation-and-the-second-revamp">7 (2nd)</a></td></tr><tr><td><b>4. Carrier rules missing at entry</b></td><td>Enforce the 35-character limit at entry, and put Taiwan real-name verification guidance on the entry screen</td><td><a href="#7-problems-found-in-operation-and-the-second-revamp">7 (2nd)</a></td></tr><tr><td><b>5. Change policy and copy don't match</b></td><td>Include the path for changing addresses after ordering in the second revamp's scope</td><td><a href="#7-problems-found-in-operation-and-the-second-revamp">7 (2nd)</a></td></tr></tbody></table></div>
  <figcaption>How, and at which step, each of the five problem types was addressed. The first revamp mainly covered the format problems customers experience directly (2 and 3), and the second revamp the problems that break out at the label and operations stages (1, 4, and 5).</figcaption>
</figure>

With the five types in hand, the first thing I checked was at which step addresses went wrong, and who could correct them at that step.

### 1. Finding where addresses get long

Right before shipping, all the Logistics Planning team could do was shorten addresses that had already grown long to fit 35 characters, and they could only tell which parts were duplicated by comparing each one with the original. Users, on the other hand, knew their own address exactly but had no way to check what English address would be used on the label. The point where addresses grew long and their order got scrambled was the checkout where users first entered them, and the person who knew the address best was the user.

Fundamentally, the right approach was to split addresses into three fields and pass them all the way through to the WMS. The logistics center did ask the WMS vendor to add a third address field, but the scope of WMS changes was large, so it was decided to handle it with the logistics system upgrade. So we decided to start with what we could change right away: the checkout, where addresses are first created. The first revamp had two goals.

- Entry: let users find their address with the information used locally, and not retype parts that are already filled in.
- Saving: show the English label address alongside the original, and let users edit it before ordering.

### 2. A checkout that asks for the country first

<p class="solves">Problem addressed <b>2. Country formats don't fit the screen</b></p>

The global commerce platforms in the case research kept each country's address format as data and changed the order and labels of fields when a country was chosen. Looking at the old checkout against our two goals, the first thing we needed to change was also the entry order. The old checkout had users enter the address name first and select the shipping country only in the third field, so showing a different entry method per country required a structure that set the country first. The payment amount and terms agreement were also mixed into the same screen, leaving no place for users to check the address they had entered.

So I separated entry from payment: the payment screen keeps only an “Enter shipping address” button, which opens a separate entry screen that starts with selecting the shipping country. After saving, the payment screen shows a card summarizing the recipient, contact, and address, with a “Change” button, so users can check once more before paying.

### 3. A different starting point for each country

<p class="solves">Problem addressed <b>2. Country formats don't fit the screen</b></p>

Once the country came first, I mapped out, for each country, what information users think of first when looking up an address, and what data could fill it in. The old approach of using one search box for every country couldn't handle regions where search doesn't load, like mainland China, or regions where addresses are written in a different order.

The widely used solution in the cases was to let users search and pick an address, then fill in the rest automatically. But the assumption that this search would load everywhere didn't hold for us. So instead of a single search box, we decided to follow the starting point local commerce uses in each country.

We targeted the five places with the most orders, and among them put mainland China, where Google address search doesn't load, first in line.

How people look up addresses in each country couldn't be decided at a desk. Fortunately, as a global company, we had native-speaker colleagues from each region. I asked them “what do you enter first when typing an address,” and with each of them looked at checkouts from shopping sites widely used in their region, such as Amazon or Taobao, to confirm which form felt most familiar.

| Country | Starting point for finding the address | Why we chose it |
| --- | --- | --- |
| Korea | Street name search | The search method most familiar to users |
| Mainland China | Select province → city → district in order | Google address search doesn't load, so an administrative-division list is needed instead of search |
| Hong Kong | Search by building name, then enter floor and unit | Addresses are written by building, so finding the building also sets the district and street |
| Taiwan | Select city/county and district, then the postal code fills in automatically | A local address API can match administrative divisions and postal codes |
| Japan | 7-digit postal code search | Japan Post data can fill in the prefecture, municipality, and town (町) |

Once the starting points were set, we needed data to fill them. Japan, Taiwan, and Hong Kong had government-published address data, but mainland China had no published official data and the volume was huge, so we chose the most reliable open-source dataset. Getting permission to use public data APIs took a long time, so we chose to download the data into a DB and serve it through the MAKESTAR API.

The starting point differs by country, but the flow stays the same everywhere: information found through search or selection is filled in automatically, and users type only what is missing. For example, in mainland China, after choosing the province, city, and district, users are guided to enter only the street, number, building, and unit in the detailed address, which removes any reason to retype the region they already selected.

I also fixed the fact that field labels alone didn't say what to write or in what format. The long set of fields spread across the payment screen moved into one popup opened by the “Enter shipping address” button, and each field got an example starting with “e.g.” in the real format. Under each field, an input guide says how much belongs in that field, so customers can read what a field is for before they fill it in.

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

### 4. Bringing the English address onto the screen

<p class="solves">Problem addressed <b>3. Input value differs from label value</b></p>

Splitting the entry methods alone couldn't meet the second goal, because users still couldn't tell what English address their local-language address would become on the label. We considered automatically translating or shortening the English address, but didn't adopt it. More users than expected were unfamiliar with English addresses, and in Japanese addresses the same Chinese characters are read differently depending on the place name, so machine-converted results couldn't be trusted as is. Above all, automatic translation required the Google API, so it couldn't be used for the mainland China users who needed help the most.

The payment services in the cases also handle both local and romanized values, but they often only store the romanized value in the background without showing it to the customer. Our situation differed in that this value is used as is on the label, and the only person who can correct it when it's wrong is the customer. So we let users judge whether the English address is correct, and decided to bring the English address, which had existed only inside the system, onto the screen twice: during entry and after saving.

During entry, the English spelling appears under the field as soon as a place name is selected. Taking a Chinese address as an example, selecting “深圳市” immediately shows “Shenzhen” just below it, so users don't need to translate the place name into English themselves, and if they picked the wrong area they can choose again right away.

<figure class="design-detail">
  <a href="{{ '/assets/work/address-pinyin.png' | relative_url }}" aria-label="View full size: screen showing Guangdong under the selected 广东省 and Shenzhen under 深圳市"><img src="{{ '/assets/work/address-pinyin.png' | relative_url }}" alt="Screen showing Guangdong under the selected 广东省 and Shenzhen under 深圳市" loading="lazy"></a>
  <figcaption>English place names checked directly under the field</figcaption>
</figure>

After saving, the local address and the English label address are shown together, so users can compare the two side by side and fix anything missing right away via “Change.” Just as “A座1201室” at the end of the local address corresponds to “Room 1201, Block A” at the start of the English address, users can check for themselves that even the most specific delivery details made it into the English address.

<figure class="design-detail">
  <a href="{{ '/assets/work/address-saved.png' | relative_url }}" aria-label="View full size: shipping information showing the saved local address together with the English label address"><img src="{{ '/assets/work/address-saved.png' | relative_url }}" alt="Shipping information showing the saved local address together with the English label address" loading="lazy"></a>
  <figcaption>The final shipping address, which can be compared and edited before ordering</figcaption>
</figure>

### 5. Filtering once more on save

<p class="solves">Problem addressed <b>3. Input value differs from label value</b>, <b>4. Carrier rules missing at entry</b></p>

The very first thing built in the first revamp was the address normalization rule. Even the same address changes length when full-width and half-width digits, differently shaped quotes and dashes, or doubled spaces get mixed in, and characters a label can't take slip through. Some customers always skip the guidance or paste an address copied from somewhere else, so on save, the address is always cleaned up in the same order.

1. Convert full-width characters to half-width.
2. Unify differently shaped apostrophes and dashes.
3. Check for characters that can't be used on a label.
4. Collapse consecutive spaces into one.

Length is counted on the cleaned-up English, too. Putting only a length limit on the original input field could block input that would fit once cleaned up.

The cleaned-up address is checked once more right before saving: that no label line goes over 35 characters, that only allowed characters remain, that every street and unit number in the original appears in the English address, and that required fields are filled. If any check fails, saving and ordering are blocked, the field to fix is pointed out right under it, and an address already saved is kept as it was. The English address the customer checked is not translated again on save, so the address the customer saw is the one that reaches the label.

Address errors are now filtered three times: once at entry by examples and guides, once on save by normalization, and once before payment when the customer checks the English label address themselves. A structure where errors were first found when labels were issued became one where errors stop before they reach the admin.

<figure class="wide-figure" style="max-width:1000px;margin-inline:auto"><div class="diagram-scroll">{% include diagrams/address-flow.en.svg %}</div><figcaption>Address errors that used to surface first at label issuing are now filtered three times before they reach the admin.</figcaption></figure>

### 6. Testing with native-speaker colleagues' home addresses

Before release, after internal team testing, I built prototypes of the entry screen for each country and asked colleagues from each region to enter their own home address. Watching them enter their addresses without getting stuck gave me confidence that following each country's own address format and entry order was the right call.

Separating entry from payment added one level of depth to the screens, but the number of fields to fill in did not increase. Many of the colleagues who took part in the test said it was easy to see what they had entered and how far they had gotten.

### 7. Problems found in operation and the second revamp

<p class="solves">Problem addressed <b>1. Not knowing why · 3. Input vs. label values · 4. Carrier rules · 5. Change policy</b></p>

After the first revamp, I kept watching the report and suggestion channel, this time for problems occurring outside the checkout. Reports that the English spelling looked wrong on orders with a changed address had existed since August 2026, before the first revamp, and in October, right after the first revamp, the same problem occurred again in the path where operators edit addresses in the admin. The checkout now had a way to show the local and English addresses together, but the admin did not have anything like it yet. And the number of cases where operators fixed addresses in the admin on customers' behalf was not small: 22 in October and 56 in November.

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

The admin's English conversion bug was fixed in a regular release, but the bigger problem was that the checkout and the admin calculated the same address differently. In the first revamp, the search screens and error guidance built separately for each country were also inconsistent, and addresses over 35 characters could only be shortened by the Logistics Planning team after being saved. Because the first revamp changed only newly entered addresses, long addresses saved before the revamp remained as they were. On October 12, three days before the first release, 278 such addresses across two events hit the UPS character limit and their labels could not be issued, so overseas shipping for those events had to be pushed back to the October 15 regular release. The development team released defensive logic that splits long addresses to fit the UPS format at the step where labels are sent, which solved most of them, but 11 Japanese and Taiwanese addresses had irregular patterns and were handled manually. Automatic splitting at the label step was only a safety net for addresses already saved; new addresses needed to be created within the format from the start.

In the second revamp, which began in November 2026, we decided to address these three issues along with the path for changing addresses after ordering. This is when we applied the carrier character-limit handling and field-level error guidance seen in the cases.

- **Moving the 35-character limit to entry:** Fields sent as a single label line, such as the detailed address, now block input beyond 35 characters from the start and show the guidance “You can enter up to 35 characters in English,” so users can adjust the length of their address themselves while entering it. Blocking input could cause some people to give up on ordering, but 35 characters is a rule set by carriers, and if it isn't followed, shipping gets blocked in the end. MAKESTAR customers know exactly which album and event they want, so we expected drop-off to be small, and addresses that still don't fit after shortening are directed to customer support. More customers also started using package forwarding addresses. Among orders whose shipping country was changed after ordering between September 30 and November 25, 2026, 80% were changes from the original country to Korea.
- **Unifying the search screens:** Japan and Hong Kong now use the same “Find address” window to search by postal code or by street or building name, and for Taiwan, EZ WAY real-name verification guidance is placed directly under the shipping country and under the recipient and phone number.
- **Unifying calculations in the checkout and the admin:** We unified the calculation that splits label addresses into two lines, and reviewed the admin's order address edit screen as well.

Situations that are hard to check with mockups alone, such as failed searches or no results, were checked by building the Japan and Hong Kong address entry as HTML prototypes. During development, I went through the screens one by one with the developers and set the following policies.

- “Enter address manually” is hidden when there are search results and shown only when there are none
- If the region list fails to load, users can type directly into the empty list instead of being asked to retry
- Guidance and error messages always appear directly under the relevant field, and when disallowed characters are included, only the guidance message is shown instead of listing the characters

The second revamp went live in the December 3 regular release. Since then, the UPS label address-length error rate has come down to 0.26%, about 0.4 errors a day.

### 8. Solutions we didn't adopt

We didn't bring over every solution from the cases. Those that didn't fit our constraints were reviewed and not adopted.

- **Automatic splitting of pasted addresses:** Pasting a whole address and having it split into fields greatly reduces the entry burden. But Greater China and Japanese addresses have no spaces between units, so the split results are hard to trust, and the burden of checking wrongly split addresses falls back on the customer.
- **Single-field address entry:** Taking addresses of many formats freely in one field avoids the country-format problem. But labels take addresses split into 35-character lines, so an address taken in one field has to be split again right before shipping anyway.
- **Automatic translation and shortening:** As explained in section 4, machine conversion can't be trusted in some cases, such as Japanese place names, and it couldn't be used in mainland China.
- **Passing addresses as three fields all the way to the WMS:** The most fundamental solution, but it requires external development, so it was moved to the logistics system upgrade schedule.

## Results

After the revamp, address entry changed from filling everything in at once inside the payment screen to a flow where users choose the country first, find the address in the way that suits that country, then check the English label address and save.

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

Users can now check and fix how their address will look on the label before they order, and the Logistics Planning team was relieved of much of the work of shortening addresses while comparing them with the original right before shipping. The second revamp moved the 35-character limit to the entry step and unified the calculations in the checkout and the admin, taking care of the problems the first revamp had left outside the checkout.

## Quantitative results

I checked the effect in three places: the error rate at the label step, the share of customers who re-entered their address, and the error count per event as felt by the Logistics Planning team.

<figure class="wide-figure ds-stats ds-col" aria-label="Key metrics of the address entry improvement">
  <div><strong>26.9% → 0.26%</strong><span>UPS label address-length error rate</span><small>From about 44 a day to 0.4</small></div>
  <div><strong>11.1% → 0.5%</strong><span>Address re-entry rate, new users in Japan</span><small>576/5,180 to 25/4,591, p&lt;0.001</small></div>
  <div><strong>6.8% → 3.8%</strong><span>Address re-entry rate, new users in mainland China</span><small>p&lt;0.001</small></div>
  <div><strong>~400 → ~30</strong><span>Max address errors per event</span><small>Checked by Logistics Planning; some events now have zero</small></div>
</figure>

### Label step: address-length error rate

The share of UPS labels with address-length errors was 26.9% in July to September. It stayed almost the same at 26.2% on October 1 to 14, before the revamp, then fell to 1.2% after the first release on October 15, and to 0.26% after the second release on December 3, which moved the 35-character limit to entry. Errors went from about 44 a day to 0.4.

<figure class="wide-figure" style="max-width:var(--col);margin-inline:auto"><div class="diagram-scroll">{% include diagrams/address-ups.en.svg %}</div><figcaption>UPS label address-length error rate, split by release. The transition period before the revamp (October 1 to 14) was almost unchanged.</figcaption></figure>

### Entry step: address re-entry rate of new users

I compared the share of new users who re-entered a saved address between July to September and after the first release (October 15 to December 11). Japan fell from 11.1% (576 of 5,180) to 0.5% (25 of 4,591), and mainland China from 6.8% to 3.8%. Both differences were statistically significant (p&lt;0.001). Mainland China dropped by almost half but is still higher than Japan, which leaves it as the next place to look.

<figure class="wide-figure" style="max-width:var(--col);margin-inline:auto"><div class="diagram-scroll">{% include diagrams/address-reentry.en.svg %}</div><figcaption>Share of new users who saved an address at checkout and then entered it again.</figcaption></figure>

### In logistics: errors per event

Before the revamp, a single event produced anywhere from fewer than 10 to more than 400 orders that needed checking because of address errors, and shipping was sometimes delayed while the Logistics Planning team shortened and fixed them one by one.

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

After the first revamp, address-error orders dropped from up to about 400 per event to around 30, and some events had no address errors at all. The nature of the remaining errors also changed. They now come not from address format but from customs information each carrier requires, such as recipient IDs for SF and M-PID for FedEx shipments to Europe.

## Limitations and next steps

- **The comparison is between periods.** Re-entry and error rates compare the periods before and after the revamp; there was no A/B test. The period after the second release is only a little over a week long, and we keep checking by the same measure.
- **Customs information isn't part of entry yet.** Customs information carriers require, such as recipient IDs for China and M-PID for shipments to Europe, is the remaining part of the third definition from the case research (carrier rules only surface after entry).
- **The policy for changing addresses after ordering needs to be settled.** Policy discussions are underway to align on-screen copy with actual behavior for when addresses can be changed, country changes, and shipping fee difference rules.
- **A structure that passes addresses as three fields all the way through** will proceed together with the logistics system upgrade.
