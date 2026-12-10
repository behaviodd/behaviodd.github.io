---
layout: project
title: Moving winner selection and announcement from spreadsheets into a system
company: MAKESTAR
period: 2025.09–2026.03, maintenance after launch
role: Product designer
order: 2
card_year: "2025~2026"
cover: /assets/work/winners-cover.png
cover_include: winners-cover.html
cover_alt: Three cards on a black background — a winner list with the middle of each name masked, a spreadsheet for final confirmation, and a notification email with tabs for four languages
description: I researched how event PMs handled winner announcements with spreadsheets, messengers, and printed lists, mapped it as a user journey, and moved the work from tallying entry tickets through agency review to the announcement into an admin workflow. Each winner announcement went from 1–2 hours to 30 minutes or less.
tags: ["Policy design", "Prototyping", "LLM usage", "Workflow"]
tldr:
  - "More than 10 event PMs each ran winner announcements with spreadsheets, messengers, and printed lists. Criteria differed by PM, and one announcement took 1–2 hours."
  - "Product designer. Field research on manual work and the user journey, workflow proposal 90%; policy and UX/UI design 60%; event PM training and manual distribution 100%."
  - "1–2 hours per announcement → 30 minutes or less. Spreadsheets per event: 10 → 2. LLM prototypes cut implementation time with developers, and I built a tool for overseas (China) orders myself."
lang: en
ref: winners
permalink: /en/work/winners/
---
{% include ai-notice.html %}

## Overview

MAKESTAR fan events work like this: fans who buy an album receive entry tickets, and the winners among them join a fan signing or a video call. Close to 100 events run each month. When entries close, the event PM adds up tickets per person, picks the winners, gets the artist's agency to confirm, revises the list, announces it, and sends notification emails.

Most of this work happened outside the admin. The PMs' tools were spreadsheet files, messengers, and printed lists. This project covered four things.

- **Field research on manual work.** I followed the actual work of PMs and logistics staff, and the event sites, and mapped the user journey from entry close to the end of the event.
- **From field files to an admin workflow.** I moved the early steps of the journey, which had been handled in spreadsheets and messengers, into five tabs in the admin. One winner announcement went from 1–2 hours to **30 minutes or less**.
- **LLM prototypes.** Instead of screen specifications, I built working prototypes with Claude Code and reviewed them with developers to align on policies and exceptions.
- **An external tool compatible with the admin.** To handle overseas (China) platform orders that never reach the admin, I built a tool with an LLM that follows the same winner policy.

<figure class="wide-figure ds-table">
  <div class="scroll"><table><colgroup><col style="width:24%"><col style="width:56%"><col style="width:20%"></colgroup><thead><tr><th>Role</th><th>Scope</th><th>Contribution</th></tr></thead><tbody><tr><th scope="row">Workflow proposal</th><td>Field research on manual work and the user journey; defining what each step automates and what stays an operational decision</td><td>90%</td></tr><tr><th scope="row">Policy and UX/UI design</th><td>Entry data normalization, tallying, and selection policies; admin screens and entry screens</td><td>60%</td></tr><tr><th scope="row">Event PM training and manual distribution</th><td>PM training after launch; writing and distributing the operations manual</td><td>100%</td></tr></tbody></table></div>
  <figcaption>Period 2025.09–2026.03, maintenance after launch. Carried out with one backend developer, one frontend developer, and QA.</figcaption>
</figure>

## Field research: a user journey that follows the manual work

### Looking first at what happened outside the admin

The initial assignment was a winner selection screen. But a selection screen alone would not reduce the PMs' work. The admin appeared only for exporting lists and sending emails; everything connecting one step to the next was done by hand and with files.

So I researched interview materials, the actual work of event PMs and logistics staff, and the event sites directly. I divided the period from entry close to the end of the event into six steps and noted, for each step, what the PM does, the tools used, and the problems. The table below summarizes that journey and the result of the redesign.

<figure class="wide-figure ds-table">
  <div class="scroll"><table><colgroup><col style="width:20%"><col style="width:42%"><col style="width:38%"></colgroup><thead><tr><th>Journey step</th><th>What was done in the field</th><th>After the redesign</th></tr></thead><tbody>
  <tr><th scope="row">1. Confirm winners</th><td>Manually add up the same fan's duplicate entries in a spreadsheet, then email the sheet to the agency for confirmation</td><td>Automatic tallying in the <b>admin</b> Orders tab; select, exclude, and restore in the Winner selection tab. Only one sheet left for confirmation</td></tr>
  <tr><th scope="row">2. Assign order and time slots</th><td>Arrange order and times by hand in a spreadsheet. When the schedule changes, rewrite the multilingual notice from scratch</td><td>Automatic name masking in the <b>admin</b> Winner announcement tab; saving the sort keeps the on-screen order and the published order the same</td></tr>
  <tr><th scope="row">3. Advance notice</th><td>Extract recipients by hand and contact each by messenger or a notification phone. Logistics deductions passed along separately</td><td>Send in four languages from one screen in the <b>admin</b> Email notifications tab. Logistics deductions recorded automatically in the delivery request</td></tr>
  <tr><th scope="row">4. On-site entry and ID check</th><td>Check in by hand on a printed list and compare each person with their ID</td><td>Next task. In the meantime, the entry screen now asks for the same name as on the ID</td></tr>
  <tr><th scope="row">5. On-site operation</th><td>Check the next number by hand to call people; control time with a stopwatch</td><td>Next task</td></tr>
  <tr><th scope="row">6. Wrap-up and settlement</th><td>Count attendance and no-shows by hand and write the agency report</td><td>Next task</td></tr>
  </tbody></table></div>
  <figcaption>The six-step user journey mapped from field research. This redesign moved the first three steps, where the list is created, into the admin.</figcaption>
</figure>

### Three problems found in the journey

**The same fan was not recognized as the same person.** Tickets need to be added up per person, but the system stored the values fans typed for each order. If a fan enters `010-1234-5678` once and then `０１０ー１２３４ー５６７８` in full-width digits on a Japanese keyboard, the spreadsheet's duplicate check treats them as different people. Whether to treat a fan with several orders as one person, and whom to pick first when ticket counts tie, also differed by PM.

**The work happened in files outside the admin.** Tallying and selection were done in spreadsheets, agency review by email, and on-site sharing by messenger. The list kept changing even after it was confirmed: the agency named people to exclude, the artist's schedule changed, or a member could not attend. Each time, the order and the multilingual notice were rebuilt from scratch, and up to 10 spreadsheets piled up for a single event. Only the PM in charge knew which file was the latest.

**The same processing was repeated every time.** From one confirmed list, the PM made by hand a public list with the middle characters of names masked, notification emails in four languages, and the deduction details to pass to logistics.

Fans were affected too. Without tallying, a fan holding more tickets could still lose. If an entrant's name did not match their ID, they could not be verified on site and could not join the event even after winning.

### Scope: starting from the steps where the list is created

The three problems were connected. Because input values were inconsistent, people had to compare them by hand; to compare them, the list had to be exported to a spreadsheet; and once outside, the list had to be reprocessed by hand at each step. So I decided to solve them in this order: **make the data consistent first, keep the work inside the admin on top of that, and then reduce the remaining repetitive work.**

Entry, operation, and settlement on the event day also involved a lot of manual work, but fixing the early steps where the list is created also makes the list used on site accurate. I set this project's scope from tallying entry tickets through the announcement and on-site preparation.


## From field files to an admin workflow

### Automating repetitive tallying, keeping operational decisions

I designed the system to aggregate and tally entry data, turning the work PMs had done in spreadsheets into **a flow of checking tallied results per entrant**. Agency review and decisions on whom to exclude stayed with people, and those decisions continue inside the admin.

{% include figure.html src="/assets/work/winners/merge.svg" alt="AS-IS shows four entry rows for the same Starmaker name (names and ticket counts blurred) being found in a spreadsheet and added up manually with SUM. TO-BE shows duplicate entry groups in the admin Orders tab, a ‘Merge all groups’ button, and a toast reading ‘Tickets from {0} duplicate entry groups were merged and the list has been re-sorted.’" caption="AS-IS: cleaning up entry records by hand → TO-BE: checking tallied results per entrant." width="wide" zoom=true iw=1710 ih=696 %}

#### Making the data consistent first: entry data normalization

Automatic tallying works only when stored values are consistent. So I set **normalization rules** for each input on the entry screen. I defined what changes at the moment of input, when leaving the field, on save, and on export to a sheet, so that even if customers type incorrectly, the same person is stored with the same value and filtered by the same criteria.

<figure class="wide-figure ds-table">
  <div class="scroll"><table><colgroup><col style="width:14%"><col style="width:30%"><col style="width:22%"><col style="width:34%"></colgroup><thead><tr><th>Field</th><th>Customer input</th><th>Stored value</th><th>Rule</th></tr></thead><tbody><tr><th scope="row">Common</th><td><code>ｋｉｍ</code> · <code>０１０</code> · <code>＠</code></td><td><code>kim</code> · <code>010</code> · <code>@</code></td><td>Full-width letters, digits, symbols, and spaces to half-width. Hangul, kana, and kanji unchanged</td></tr><tr><th scope="row">Name</th><td><code>␣␣kim␣</code> · <code>KIM</code> · <code>␣김␣재면␣</code></td><td><code>Kim</code> · <code>Kim</code> · <code>김재면</code></td><td>Latin names: trim spaces, then Title Case. Korean, Chinese, and Japanese names: remove spaces</td></tr><tr><th scope="row">Phone</th><td><code>010-1234-5678</code> · <code>０１０ー１２３４ー５６７８</code></td><td><code>+821012345678</code></td><td>Keep digits only and add the country code for E.164. Digit count validated per country</td></tr><tr><th scope="row">Email</th><td><code>␣Young@Email.COM</code></td><td><code>young@email.com</code></td><td>Remove spaces on input; lowercase on save</td></tr><tr><th scope="row">Messenger ID</th><td><code>@@user</code> (Telegram)</td><td><code>@user</code></td><td>A separate format per messenger. Telegram: a single <code>@</code>; WhatsApp: digits only</td></tr><tr><th scope="row">Date of birth</th><td>Select 1995 · 3 · 8</td><td><code>1995-03-08</code></td><td>Collected by selecting year, month, and day; corrected for leap years and days per month; stored in ISO format</td></tr></tbody></table></div>
  <figcaption>Normalization rules for the fields used as tallying keys. <code>␣</code> is a space. Because values are stored and exported with the same rules, the admin's tallies and the sheet's values do not diverge.</figcaption>
</figure>

#### One standard: tallying and selection policies

- When the PM chooses the tallying key fields, orders with the same values have their tickets combined. Combined tickets go to the order number with more tickets; if counts are equal, to the earlier order.
- Tallied rows are collapsed by default and can be expanded to show the original orders, so the PM can trace the basis of any automatic merge.
- The priority that had differed by PM became one rule: **ticket count → purchase amount → purchase time (earliest first)**. The selection tab starts from a list sorted in this order, so the PM only needs to set the number of winners from the top.

#### Five tabs instead of files

I gathered the steps scattered across spreadsheets, email, and messengers into five tabs within a single event. The order **Sales → Orders → Winner selection → Winner announcement → Email notifications** matches the order in which PMs actually work, and each tab carries over the previous tab's result as is.

Agency review was not automated, because deciding whom to exclude is for the agency and the PM. Instead, I kept that decision from leaking outside the admin. At any point during selection, the PM downloads the ‘Winner draft’ and sends it to the agency, then excludes entrants from the winners based on the feedback. Excluded entrants can be restored, so if the agency changes its decision, there is no need to draw again from the start.

There is no separate screen for confirmation. When the PM finishes review and presses the ‘Winner announcement’ button at the top, that is the confirmation. Status names in the event list follow the same principle. At first, the state after sales ended was called ‘Selecting winners,’ but I changed it to ‘Sales ended’ to sit on the same axis as the preceding ‘Before sale’ and ‘On sale.’ Seeing ‘Sales ended’ in the list tells the PM right away that selection is next.

#### Continuing through the announcement and on-site preparation

- **Public list:** once the PM chooses whether to publish by Starmaker name or entrant name, the middle characters of names are masked automatically. The order is applied only after choosing a sort rule or dragging rows manually and pressing ‘Save order,’ so the order seen on screen and the actual published order do not diverge.
- **Special winners** are assigned by ‘Random’ or ‘By purchase quantity.’ Even when selected by purchase quantity, publishing the list in that order would let people infer purchase rank from where a name sits, so purchase quantity is used only to decide who receives the benefit.
- **Notification emails:** the body in four languages is written and sent from one screen, and only failed addresses are collected separately. The entry screen and notification copy were refined following the five-language UX writing guidelines. How those guidelines were made is covered separately in [UX writing guidelines an LLM applies across five languages]({{ '/en/work/makestar-ux-writing/' | relative_url }}).
- **Logistics deduction:** when applied to a winner who receives a signed album on site, ‘Exclude 1 album’ is written automatically in the order's delivery request. Previously, the PM had to tell logistics staff separately by messenger.

## Note 1. Shortening implementation time with LLM prototypes

For screens with many policies and exceptions, static screen specifications alone make it hard to share the same picture with developers. How the list re-sorts when the tallying key changes, or what happens to the order when an excluded entrant is restored, only becomes clear by operating it.

So while organizing the design and policies, I built a working prototype with Claude Code. Clicking through the prototype with developers, we checked policies and exception conditions, and questions that would have surfaced only during development had we exchanged documents were settled before work began. The prototype lets you try everything from tallying to sending emails in 2–3 minutes. The screen is wide, so opening it in a new window is recommended.

<figure class="wide-figure ds-col">
  <a href="{{ '/assets/work/winners/prototype.html' | relative_url }}" target="_blank" rel="noopener"><img src="{{ '/assets/work/winners/prototype-preview.png' | relative_url }}" alt="The Sales tab of the winner announcement admin prototype, with Sales, Orders, Winner selection, Winner announcement, and Email notifications tabs, a sales list, and a usage guide at the bottom left" width="2560" height="1520" loading="lazy"></a>
  <figcaption>A prototype built with fictional data. It follows the tab structure and policies of the actual admin but keeps only the features needed for explanation, and it does not save or send anything. <a href="{{ '/assets/work/winners/prototype.html' | relative_url }}" target="_blank" rel="noopener">Open the prototype in a new window ↗</a></figcaption>
</figure>

## Note 2. Building a tool for overseas (China) orders myself

### Orders that never reach the admin

The new admin handles only orders from MAKESTAR's own store. Orders from external platforms such as Weidian, which Chinese fans mainly use, do not reach the admin, so events run on those orders still had to be tallied and organized in spreadsheets. During the system transition, a surge of large overseas orders even created an operational gap.

Instead of putting this gap on the development schedule, I built a tool that follows the same policy as the admin, Simple Winner Announcement (심플당발), myself with Claude Code.

{% include figure.html src="/assets/work/winners/simple.svg" alt="Simple Winner Announcement flow: issue arises (overseas orders) → problem definition → building the tool myself → applying it in practice and extending features → used for agency sheets 8 days after release → still in active use 4 months later. Below, an admin screen with a winner draft file download button and a thank-you message from the business team (names masked)." caption="From the issue to adoption in daily work. On the right is the reaction from the business team that used it. Names and profile photos are masked." width="wide" zoom=true iw=1660 ih=730 %}

<figure class="wide-figure ds-table">
  <div class="scroll"><table><colgroup><col style="width:22%"><col style="width:78%"></colgroup><tbody><tr><th scope="row">Issue</th><td>An operational gap opened during the system transition; processing large overseas orders and repetitive manual work became a problem.</td></tr><tr><th scope="row">Problem definition</th><td>Operators had to add up duplicate entries by hand and clean up spreadsheets “again” and again.</td></tr><tr><th scope="row">Building the tool</th><td>File upload → option settings → ticket tallying and selection → review and download results.</td></tr><tr><th scope="row">Use in practice and extension</th><td>Supports orders from the own store and Weidian, and provides sheets for agency confirmation and announcement images.</td></tr></tbody></table></div>
  <figcaption>The flow of Simple Winner Announcement.</figcaption>
</figure>

### Compatible with the admin: the same policy document

Simple Winner Announcement follows **the same winner policy** as the admin. My part was to turn criteria such as what counts as the same person, how to break ties, and how far the special-winner order is used into a policy document Claude can read. Running it on real order files showed more cases than expected of orders split within one platform and of the same fan buying on different platforms, and most fixes along the way were to the policy document. Because both tools follow the same document, the same fan is selected by the same criteria wherever the order came from.

PMs only need to upload the own-store and Weidian order files they already use. Everything from spreadsheet upload to selection, masking, and download is processed in the browser, so personal data does not leave it.

{% include figure.html src="/assets/work/winners/tool-options.png" alt="Simple Winner Announcement basic settings: winner type (random, by ticket count), announcement type (masked Starmaker name or entrant name), announcement numbering, checkboxes for duplicate entrant tallying keys, special winner settings, and number of winners per ticket" caption="The settings screen of Simple Winner Announcement. The same policies as the admin, turned into options. The data shown is fictional." width="wide" zoom=true iw=3120 ih=2500 %}

Eight days after release, a sheet made with Simple Winner Announcement was delivered to an agency for the first time, and four months later it is still in use in daily work.

<!-- 심플당발 링크는 대외비 — 공개하지 않음 -->

## After launch: turning operations units' requests into a PRD

A few months after launch, I met the domestic and overseas operations units, gathered improvement requests from their actual use, and wrote the PRD myself. I sorted requests into must-haves and nice-to-haves, deferred requests that required structural changes to the next backlog, and chose only those that could be solved without touching the structure. I aligned screen definitions and exception conditions with developers and stabilized the changes through QA. I also took on event PM training and distribution of the operations manual during this period.

Most requests were about mismatches between the results of earlier and later steps, such as counting the same person as different people, or the order on screen differing from the order in the downloaded sheet. If the sheet used to check IDs on site differs from the screen, the flow moved into the admin breaks again at the last step. So the standard for improvements was again whether each step carries over the previous step's result as is.

## Results

<figure class="wide-figure ds-stats ds-stats--2 ds-col" aria-label="Winner announcement before and after the redesign">
  <div><strong>1–2h → 30m</strong><span>Time per winner announcement</span><small>30 minutes or less, by removing copying and processing between steps</small></div>
  <div><strong>10 → 2</strong><span>Spreadsheets per event</span><small>Only sheets for agency confirmation and on-site checks remain</small></div>
  <div><strong>6 steps</strong><span>User journey mapped from field research</span><small>First 3 steps moved into the admin</small></div>
  <div><strong>D+8</strong><span>First real use of Simple Winner Announcement</span><small>Still used in daily work 4 months later</small></div>
</figure>

I consider the flow up to the winner announcement to be inside the system now, for three reasons.

- **Time.** One winner announcement went from 1–2 hours to 30 minutes or less.
- **Criteria.** The same fan is tallied with the same normalization rules, and selection criteria are now one standard rather than differing by PM. Overseas orders outside the admin follow the same policy through Simple Winner Announcement.
- **Record.** Work that was scattered across spreadsheets, email, and messengers continues within five tabs, and when the list changes, it is fixed in place. The reduction in list versions comes from this record.

The spreadsheets were not cut to one because the **final confirmation sheet** used for agency confirmation and on-site ID checks was kept on purpose. Documents exchanged with outside parties and printed on site stay outside the admin, but they are output in the same order and with the same values as the screen.

## Limits and next steps

- The last three steps of the user journey — entry checks and operation control on the event day, and attendance and no-show counts — still rely on printed lists and messengers. If this redesign moved the flow up to the announcement into the system, the next task is to carry the same list through to the event site.
- Simple Winner Announcement shares the policy document with the admin but is a separate tool. If an integration brings external platform orders into the admin, the two can be merged.
