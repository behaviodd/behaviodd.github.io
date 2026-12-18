---
layout: project
title: Cutting each winner announcement from 1–2 hours to 30 minutes
company: MAKESTAR
period: 2025.09–2026.03, maintenance after launch
role: Workflow proposal, policy design, UX/UI design
order: 3
card_year: "2025~2026"
cover: /assets/work/winners-cover.png
cover_include: winners-cover.html
cover_alt: Three cards on a black background. A winner list with the middle of each name masked, a spreadsheet for final confirmation, and a notification email with tabs for four languages
description: MAKESTAR runs close to 100 fan events a month. I moved the manual work PMs did for each winner announcement into the admin, step by step. Each announcement went from 1–2 hours to 30 minutes or less, and spreadsheets per event went from 10 to 2.
tags: ["Policy design", "Prototyping", "LLM usage", "Workflow"]
tldr:
  - "Winner announcements run separately by 10+ event PMs with Excel, email, and messengers. 1–2 hours per announcement, up to 10 spreadsheets per event."
  - "Merging, ordering, masking, notices in four languages, and logistics handoff automated in five admin tabs. Judgment calls such as agency review left to people. Overseas orders outside the admin handled with a tool I built, Simple Winner Announcement."
  - "1–2 hours per announcement down to 30 minutes or less. Spreadsheets per event down from 10 to 2."
lang: en
ref: winners
permalink: /en/work/winners/
---
{% include ai-notice.html %}

MAKESTAR runs close to 100 fan events a month. Every event ends with a winner announcement, and each one took an event PM 1–2 hours. I brought that down to 30 minutes or less. I handled the workflow proposal, policy design, and UX/UI design, and after launch I also ran PM training and distributed the operations manual.

## Why winner announcements took so long

In a fan event, fans who buy an album get entry tickets, and the winners join a fan signing or a video call. When entries close, the PM adds up tickets per person and picks the winners. The PM gets the agency's confirmation, fixes the list, announces it, and sends notification emails.

My first assignment was the winner selection screen. After going through PM interview notes, the logistics team's work, and event sites, I found that changing the selection screen alone would not reduce the PMs' work. The admin was used only to extract lists and send emails. Everything else was done in Excel, email, and messengers.

Tickets were added up by hand in Excel. The same fan often entered their phone number or name in a different format on each order, so PMs had to find and add up each entry one by one. When the agency asked to exclude someone or an artist's schedule changed, PMs rebuilt the order and the multilingual notices, and a single event could pile up to 10 spreadsheets. From one confirmed list they made a masked announcement list, notices in four languages, and deduction details for logistics, every time. Selection criteria also differed by PM.

I split the period from the entry deadline to the end of the event into six steps. This project covered the first three, where the list is made: confirming winners, assigning order, and sending advance notices.

## Moving manual tasks one by one

I listed the tasks PMs did by hand and decided how the admin would handle each one.

<figure class="wide-figure ds-table">
  <div class="scroll"><table><colgroup><col style="width:22%"><col style="width:39%"><col style="width:39%"></colgroup><thead><tr><th>Task</th><th>Before</th><th>Now</th></tr></thead><tbody><tr><th scope="row">Merging duplicate entries</th><td>Found the same fan in Excel and added them up with SUM</td><td>Merged automatically on normalized values in the Orders tab</td></tr><tr><th scope="row">Selection criteria</th><td>Different for each PM</td><td>One order: number of tickets, purchase amount, purchase time</td></tr><tr><th scope="row">Applying agency review</th><td>Sent sheets back and forth by email and rebuilt the list</td><td>Download a winner draft, send it, and exclude or restore entrants based on the reply</td></tr><tr><th scope="row">Announcement list</th><td>Ordered by hand, names masked by hand</td><td>Names masked automatically, public order fixed with Save order</td></tr><tr><th scope="row">Notices in four languages</th><td>Extracted recipients and contacted them one by one by messenger and a notice phone</td><td>Sent in four languages at once from the Email notification tab</td></tr><tr><th scope="row">Telling logistics about deductions</th><td>Sent separately to the logistics team by messenger</td><td>“Exclude 1 album” written automatically in the delivery request</td></tr></tbody></table></div>
  <figcaption>Tasks PMs did by hand for a winner announcement, and how they are done now.</figcaption>
</figure>

Some tasks were not automated. Agency review is a judgment about who to exclude, so it stayed with people. Instead, the result of that judgment can be applied right in the admin, so a changed list does not mean picking winners again from scratch.

## What automatic merging needs

Automatic merging only works when stored values are consistent. I set normalization rules for each input on the entry screen, deciding what changes when typing, when leaving the field, when saving, and when exporting to a sheet. Even if a customer mixes in full-width characters or spaces, the same person is saved with the same value.

<figure class="wide-figure ds-table">
  <div class="scroll"><table><colgroup><col style="width:14%"><col style="width:30%"><col style="width:22%"><col style="width:34%"></colgroup><thead><tr><th>Field</th><th>Customer input</th><th>Stored value</th><th>Rule</th></tr></thead><tbody><tr><th scope="row">Common</th><td><code>ｋｉｍ</code> · <code>０１０</code> · <code>＠</code></td><td><code>kim</code> · <code>010</code> · <code>@</code></td><td>Full-width letters, digits, symbols, and spaces to half-width. Hangul, kana, and kanji unchanged</td></tr><tr><th scope="row">Name</th><td><code>␣␣kim␣</code> · <code>KIM</code> · <code>␣김␣재면␣</code></td><td><code>Kim</code> · <code>Kim</code> · <code>김재면</code></td><td>Latin names: trim spaces, then Title Case. Korean, Chinese, and Japanese names: remove spaces</td></tr><tr><th scope="row">Phone</th><td><code>010-1234-5678</code> · <code>０１０ー１２３４ー５６７８</code></td><td><code>+821012345678</code></td><td>Keep digits only and add the country code for E.164. Digit count validated per country</td></tr><tr><th scope="row">Email</th><td><code>␣Young@Email.COM</code></td><td><code>young@email.com</code></td><td>Remove spaces on input; lowercase on save</td></tr><tr><th scope="row">Messenger ID</th><td><code>@@user</code> (Telegram)</td><td><code>@user</code></td><td>A separate format per messenger. Telegram: a single <code>@</code>; WhatsApp: digits only</td></tr><tr><th scope="row">Date of birth</th><td>Select 1995 · 3 · 8</td><td><code>1995-03-08</code></td><td>Collected by selecting year, month, and day; corrected for leap years and days per month; stored in ISO format</td></tr></tbody></table></div>
  <figcaption>Normalization rules for the fields used as tallying keys. <code>␣</code> is a space. Because values are stored and exported with the same rules, the admin's tallies and the sheet's values do not diverge.</figcaption>
</figure>

Merged tickets go to the order number with more tickets. Expanding a merged row shows the original orders.

{% include figure.html src="/assets/work/winners/merge.svg" alt="AS-IS shows four entry rows for the same Starmaker name (names and ticket counts blurred) being found in a spreadsheet and added up manually with SUM. TO-BE shows duplicate entry groups in the admin Orders tab, a ‘Merge all groups’ button, and a toast reading ‘Tickets from {0} duplicate entry groups were merged and the list has been re-sorted.’" caption="AS-IS: cleaning up entry records by hand → TO-BE: checking tallied results per entrant." width="wide" zoom=true iw=1710 ih=696 %}

## Five tabs in the order PMs work

I gathered the steps done in Excel, email, and messengers into five tabs within one event: Sales, Orders, Winner selection, Winner announcement, and Email notification. This is the order PMs actually work in. Each tab's result carries straight into the next, so there is no more downloading files to move them between steps. The Winner selection tab starts from a list that is already merged and sorted, and the PM only sets how many winners to pick.

The public order of the announcement list only applies after clicking Save order, so the order on screen matches the order that goes public. Even when special winners are picked by purchase quantity, the list is not published in that order, because the order would hint at how much each person bought. The notification email copy follows the [multilingual UX writing]({{ '/en/work/makestar-ux-writing/' | relative_url }}) guidelines.

## Shortening development too

How the list re-sorts when the merge criteria change, or how the order shifts when an excluded entrant is restored, was hard to convey in a screen spec. I built a working prototype with Claude Code and went through it with the developers to agree on policies and edge cases. Questions that would have come up during development were settled before it started. The prototype below runs on fictional data, and you can try everything from merging to sending emails.

<figure class="wide-figure ds-col">
  <a href="{{ '/assets/work/winners/prototype.html' | relative_url }}" target="_blank" rel="noopener"><img src="{{ '/assets/work/winners/prototype-preview.png' | relative_url }}" alt="The Sales tab of the winner announcement admin prototype, with Sales, Orders, Winner selection, Winner announcement, and Email notifications tabs, a sales list, and a usage guide at the bottom left" width="2560" height="1520" loading="lazy"></a>
  <figcaption>A prototype built with fictional data. It follows the tab structure and policies of the actual admin but keeps only the features needed for explanation, and it does not save or send anything. <a href="{{ '/assets/work/winners/prototype.html' | relative_url }}" target="_blank" rel="noopener">Open the prototype in a new window ↗</a></figcaption>
</figure>

## Simple Winner Announcement for orders outside the admin

The new admin only handles orders from our own store. Orders from external platforms such as Weidian, which Chinese fans mostly use, do not come into the admin, so events run on those orders still had to be organized in Excel. During the system transition, large overseas orders piled up as well. So I built a tool that follows the same winner policy, Simple Winner Announcement (심플당발), with Claude Code.

PMs upload the same store and Weidian order files they already use, and merging, selection, masking, and download all happen in the browser. Personal data does not leave it. The rules for deciding who counts as the same person and how ties are broken are written in the same policy document as the admin, in a form Claude can read.

{% include figure.html src="/assets/work/winners/tool-options.png" alt="Simple Winner Announcement basic settings: winner type (random, by ticket count), announcement type (masked Starmaker name or entrant name), announcement numbering, checkboxes for duplicate entrant tallying keys, special winner settings, and number of winners per ticket" caption="The settings screen of Simple Winner Announcement. The same policies as the admin, turned into options. The data shown is fictional." width="wide" zoom=true iw=3120 ih=2500 %}

Eight days after launch, a sheet made with Simple Winner Announcement went to an agency for the first time, and four months later it is still used in daily work.

{% include figure.html src="/assets/work/winners/simple.svg" alt="Simple Winner Announcement flow: issue arises (overseas orders) → problem definition → building the tool myself → applying it in practice and extending features → used for agency sheets 8 days after release → still in active use 4 months later. Below, an admin screen with a winner draft file download button and a thank-you message from the business team (names masked)." caption="From the issue to adoption in daily work. On the right is the reaction from the business team that used it. Names and profile photos are masked." width="wide" zoom=true iw=1660 ih=730 %}

## Results

Each winner announcement went from 1–2 hours to 30 minutes or less. Spreadsheets per event went from 10 to 2. With close to 100 events a month, a simple calculation puts the saving at about 50–150 hours a month across all PMs.

<figure class="wide-figure ds-stats ds-stats--2 ds-col" aria-label="Winner announcement before and after">
  <div><strong>1–2h → 30m</strong><span>Time per winner announcement</span><small>30 minutes or less</small></div>
  <div><strong>10 → 2</strong><span>Spreadsheets per event</span><small>Only the agency confirmation and on-site check sheets remain</small></div>
</figure>

The two remaining sheets are for agency confirmation and for checking IDs on site. They are documents that go to outside parties or get printed on site, so I kept them, and made sure they download in the same order and with the same values as the screen.

A few months after launch, I gathered improvement requests from the domestic and overseas operations units and wrote a PRD. Requests that needed structural changes went to the next backlog, and requests that could be solved within the current structure were addressed first. Most requests were cases where the result of one step did not match the next, such as the order on screen differing from the order in the downloaded sheet.
