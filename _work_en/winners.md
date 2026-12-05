---
layout: project
title: Turning a winner announcement that kept breaking outside the admin into one workflow
company: MAKESTAR
period: 2025.06–2026.08
role: Design & policy planning (PM) — with one backend developer, one frontend developer, and QA
order: 3
card_year: "2025~2026"
cover: /assets/work/winners-cover.png
cover_alt: Three cards on a black background — a winner list with the middle of each name masked, a spreadsheet for final confirmation, and a notification email with tabs for four languages
description: Winner announcements used to take 100–200 hours a month. I cut that to about 10 minutes per event by moving tallying, review, announcement, and notification out of scattered spreadsheets and emails into a single workflow in one admin menu.
tags: ["Policy design", "Admin"]
tldr:
  - "Tallying entries, agency review, the announcement, and notification emails form one continuous job, yet it kept breaking off into spreadsheets and emails outside the admin."
  - "Design & policy planning (PM). I led the project from planning through stabilization with two developers and QA."
  - "1–2 hours per event → 10 minutes; 100–200 hours a month → about 17 hours. Spreadsheets per event: 10 → 2."
lang: en
ref: winners
permalink: /en/work/winners/
---
{% include ai-notice.html %}

## Overview

MAKESTAR fan events work like this: fans who buy an album get entry tickets, and the winners join a fan signing or a video call. When entries close, the PM adds up each person's tickets, picks the winners, gets the artist's agency to confirm, fixes the list, announces it, and emails the winners. These five tasks are one continuous job, but in the admin they were split across different menus and files.

I redesigned this flow into a single admin menu, "Event Winner Announcement." As the PM in charge of design and policy planning, I led planning, launch, testing, and stabilization from June 2025 to August 2026, working with one backend developer, one frontend developer, and QA. After launch, I turned the operations units' requests into a PRD myself and shipped another round of improvements. For external orders that never reach the admin, I built an operations tool called Simple Winner Announcement (심플당발) with Claude Code. It follows the same winner policy.

## AS-IS — Finding the problems in a journey map

I interviewed PMs, looked at how the logistics staff worked, and observed events on site. From that, I mapped everything a PM does from the close of entries to the end of the event in six stages. For each stage, I wrote down side by side what the PM does, what the winner goes through, the tools involved, and the problems.

{% include figure.html src="/assets/work/winners/journey.svg" alt="AS-IS journey map. Spreadsheet files pass between each of six stages: confirming winners, assigning sessions and order, advance notice, on-site check-in, on-site operation, and wrap-up and settlement. Problems 1, 2, and 3 are marked on the first three stages, which are grouped as the scope of this redesign; the last three are grouped as future work." caption="A condensed version of the AS-IS journey map. The same list moved between stages as spreadsheet files." width="wide" %}

With the map laid out, the problems weren't spread evenly across the six stages. The admin showed up only for exporting the list in the first stage and for email notifications. Everything that connected one stage to the next was people's hands and spreadsheet files. When I marked where the most time leaked and where mistakes happened most often, three problems stood out at the front of the flow.

### Problem 1. We couldn't recognize the same fan as the same person

Tickets have to be added up per person, but the system stored whatever the fan typed for each order. The same fan might enter `010-1234-5678` once, then `０１０ー１２３４ー５６７８` in full-width digits from a Japanese keyboard the next time, or add spaces to their name or a country code. To a person these are the same value; to Excel's duplicate check they're different people. PMs downloaded the list from the admin and compared rows by eye in Excel, and things got missed or duplicated along the way. With more than 10 PMs, each had their own answer to whether multiple orders counted as one person, and to who goes first when ticket counts tie.

Before it was a hassle, this was a problem where fans lost out directly. Without proper tallying, a fan with more tickets could still lose. If the entrant's name didn't match their ID, a winner couldn't be verified on site and couldn't take part. And when the same fan was picked under different criteria from event to event, nothing was left to explain the difference.

### Problem 2. The work happened outside the admin

Tallying and selection happened in Excel, agency review over email, and on-site coordination in a messenger. Only the final list went into the admin, so nothing in the system recorded what criteria and edits had produced it.

On top of that, the list kept changing after it was confirmed. An agency would name people to exclude, an artist's schedule would shift, or a member couldn't attend. Because the source of truth was a file, every change meant rebuilding the order and the multilingual notices from scratch. Versions piled up, up to 10 spreadsheets for a single event. Only the PM in charge knew which file was current and what stage the event was in.

### Problem 3. Repeating the same processing every time ate up hours

From one confirmed list, PMs built a public announcement list for fans, notification emails for winners, and deduction details for logistics, all by hand. They masked the middle of each name, wrote copy in four languages, and pulled recipients out separately in Excel because the admin could only send email by winner group. Requests to remove one album from shipping, because the winner would receive it on site, went to the logistics staff separately.

As a result, one winner announcement took 1–2 hours. With close to 100 events a month, PMs were spending **100–200 hours a month** on winner announcements.

## Root cause and scope

The three problems were linked. Inconsistent input meant people had to compare records themselves (Problem 1). To compare them, they had to take the list out of the admin and into Excel (Problem 2). And once the list was outside, it had to be reworked by hand at every stage (Problem 3). So I decided to solve them in order from the front: **make the data consistent first, keep the work inside the admin on top of that data, then cut the repetitive work that remained.**

That also set the scope. The last three stages, check-in, operation, and settlement, involved plenty of manual work too, but fixing them meant changing devices, on-site staff, and even video-call tools. The first three stages are where the list is created. Fixing the source there makes the list used downstream accurate as well. So I narrowed this redesign to **everything from ticket tallying through the announcement and notifications.**

<figure class="wide-figure ds-table">
  <div class="scroll"><table><colgroup><col style="width:22%"><col style="width:22%"><col style="width:38%"><col style="width:18%"></colgroup><thead><tr><th>Problem</th><th>Cause</th><th>Direction</th><th>Role of the admin</th></tr></thead><tbody><tr><td><b>1. Can't recognize the same fan</b></td><td>Inconsistent input; criteria vary by person</td><td>Unify stored values with normalization rules to tally automatically, and use a single selection criterion</td><td>Replace</td></tr><tr><td><b>2. Work happens outside the admin</b></td><td>The list's source of truth is a file</td><td>A five-tab workflow; apply review results in the admin too, and confirm with the top button to move to the next stage</td><td>People judge, the admin carries the flow</td></tr><tr><td><b>3. Time lost to repeated processing</b></td><td>Manual work for every output</td><td>Automatic masking and announcement-order options, automatic deduction notes, four-language email</td><td>Support repetitive work</td></tr></tbody></table></div>
  <figcaption>Each problem with its cause, direction, and the role the admin took on.</figcaption>
</figure>

I set the goals in numbers: **about 10 minutes per winner announcement, and just one spreadsheet per event.** Cutting time meant removing the copying and reworking between stages. Cutting sheets meant the edit history had to live inside the system, not in file versions.

## The redesign

All three solutions live in one screen flow. Follow the guide in the prototype below and you can go from tallying to sending email yourself in 2–3 minutes.

<figure class="wide-figure ds-demo">
  <iframe src="{{ '/assets/work/winners/prototype.html' | relative_url }}" title="Winner announcement admin prototype" loading="lazy" style="width:100%;height:760px;border:1px solid #e4e4e7;display:block;border-radius:12px;background:#ebecf0"></iframe>
  <figcaption>A prototype built with fictional data. It follows the real admin's tab structure and policies but keeps only the features needed to explain them, and it doesn't save or send anything. (<a href="{{ '/assets/work/winners/prototype.html' | relative_url }}">Open in a new window</a>)</figcaption>
</figure>

### Solution 1. Setting normalization rules for entry data

Automatic tallying only works if the information collected at entry is accurate. Finding one person's orders requires consistent identifying information, and the entrant's name is also the name checked against their ID on event day. So before touching the admin, I reworked the entry screen fans see. I split the name into family name and given name so fans using different writing systems know what to enter, and added a note right below the field asking them to write it as it appears on the ID they'll show on site.

Guidance alone didn't make input consistent. So I wrote **entry data normalization rules** for each input on the commerce entry screen. They define what changes at the moment of typing, when the field loses focus, on save, and on export to a sheet. Even when customers type something wrong, the same person is stored with the same values and filtered by the same criteria.

<figure class="wide-figure ds-table">
  <div class="scroll"><table><colgroup><col style="width:14%"><col style="width:30%"><col style="width:22%"><col style="width:34%"></colgroup><thead><tr><th>Field</th><th>What the customer typed</th><th>Stored value</th><th>Rule</th></tr></thead><tbody><tr><td><b>All fields</b></td><td><code>ｋｉｍ</code> · <code>０１０</code> · <code>＠</code></td><td><code>kim</code> · <code>010</code> · <code>@</code></td><td>As the first step for all text, convert full-width letters, digits, symbols, and spaces to half-width. Hangul, kana, and kanji stay as they are</td></tr><tr><td><b>Name</b></td><td><code>␣␣kim␣</code> · <code>KIM</code> · <code>␣김␣재면␣</code></td><td><code>Kim</code> · <code>Kim</code> · <code>김재면</code></td><td>Latin names: trim spaces, then Title Case. Korean, Chinese, and Japanese names: remove all spaces</td></tr><tr><td><b>Phone</b></td><td><code>010-1234-5678</code> · <code>０１０ー１２３４ー５６７８</code></td><td><code>+821012345678</code></td><td>Keep digits only, drop the country-specific leading 0, and add the country code for E.164. Validate digit count per country</td></tr><tr><td><b>Email</b></td><td><code>␣Young@Email.COM</code> · <code>user␣@␣test.com</code></td><td><code>young@email.com</code> · <code>user@test.com</code></td><td>Remove spaces as you type; lowercase on save</td></tr><tr><td><b>Messenger ID</b></td><td><code>user</code> · <code>@@user</code> (Telegram)</td><td><code>@user</code></td><td>Separate spacing and format rules per messenger. Telegram: a single <code>@</code>; WhatsApp: digits only</td></tr><tr><td><b>Date of birth</b></td><td>Select 1995 · 3 · 8</td><td><code>1995-03-08</code></td><td>Collect by year/month/day selection, correct for leap years and days per month, and store in ISO format</td></tr></tbody></table></div>
  <figcaption>Fields from the entry data normalization rules that serve as tallying criteria. <code>␣</code> is a space. Because values are stored and exported under the same rules, the admin's tallies and the sheet's values never diverge.</figcaption>
</figure>

In the Orders tab, the PM picks which field to tally on, and orders with the same value have their tickets combined. Combined tickets roll up to the order number with more tickets, or to the earlier order if the counts are equal. Combined rows are collapsed by default and expand to show the original orders, so the PM can trace the basis for any automatic merge. In step 1 of the prototype, you can see an order entered in full-width digits merged with the same person.

Alongside the tallying criteria, I turned the selection criteria into a rule. The priorities that differed by PM became a single order: **number of tickets → purchase amount → purchase time (earliest first).** The Winner Selection tab starts from a list sorted in this order, so the PM only has to set how many winners to take from the top. For each reward, it shows the number selected next to the target number and marks it with color when it's full. The yellow highlight in step 2 of the prototype shows which criterion broke a tie.

### Solution 2. Bringing work from outside the admin inside it

I gathered the scattered stages into five tabs within a single event. The order **Sales → Orders → Winner Selection → Winner Announcement → Email Notification** matches the order PMs actually work in, and each tab picks up the previous tab's results as they are. There's no downloading and re-uploading files between stages, and the history of list changes stays in the admin.

The event list shows where each event is in this flow. It combines the sales period, visibility, whether an announcement is scheduled, and the event date to show one of: "Before sale," "On sale," "Sale ended," "Announcement scheduled," "Announced," or "Event ended." At first, we called the post-sale state "Selecting winners." But winner selection is something that starts only after sales end, so calling it "Sale ended," on the same axis as "Before sale" and "On sale," was more intuitive for PMs. During design QA, I renamed it so that seeing "Sale ended" in the list immediately tells the PM it's time to select.

Agency review is the one stage we chose not to automate. Who to exclude is for the agency and the PM to decide; the system can't decide it for them. Instead, I made sure that judgment didn't leak out of the admin. At any point during selection, the PM can download a "winner draft" to send to the agency, then, based on the feedback, cancel a win or exclude an entrant from winning. Excluded entrants can't be selected again but can be restored, so if the agency changes its mind, there's no need to redraw from scratch.

I didn't add a separate confirmation screen. Winners are set the moment they're selected, and when the PM finishes review and presses the "Announce winners" button at the top, that is the confirmation. By giving the button that moves to the next stage the meaning of confirmation, only reviewed lists move on to the announcement, without adding another verification step.

### Solution 3. Cutting repetitive work to save time

The outputs built from a confirmed list looked similar every time but varied slightly by event. So rather than fixing a single output format, I put the options PMs chose most often into the admin. For the announcement list, PMs choose whether to show the StarMaker name or the entrant's name, and either way the middle of the name is masked. They set the order by picking a sort rule or by dragging rows, and it only takes effect when they press "Save order." If they try to announce without saving, the admin asks them to save first, so the order seen on screen always matches the order published. Before announcing, they check the fan-facing view in a preview, then announce immediately or schedule it. For notice copy, writing in English fills in Chinese and Japanese too. Winner notification emails are written in four languages on one screen and sent, and failed addresses are collected separately.

For events with special winners, the word "random" referred to two different tasks. **Randomness at selection decides who gets the special benefit; order at announcement decides how names already chosen are displayed.** The difference was clearest when special winners were picked by purchase quantity. Purchase quantity is the criterion for picking, but publishing the list in that order would let people guess purchase rankings from where a name appears. So special winners are assigned by choosing "Random" or "By purchase quantity" plus a headcount, and purchase quantity is used only to decide who gets the benefit.

Winners who receive a signed album on site get one of their purchased albums there, so that one copy has to come off the shipping quantity. PMs used to tell the logistics staff about this separately. Now, when a deduction is applied to a winner, **"Exclude 1 album" is written automatically into the order's shipping notes**, and the logistics staff see it in the fulfillment info they already use.

### After launch — Turning operations units' requests into a PRD myself

In June 2026, a few months after launch, I met once each with the domestic and international operations units and gathered improvement requests based on real use. I organized them and wrote the PRD myself. I split the requests into must-haves and nice-to-haves, pushed those that required structural changes to the next backlog, and picked only what could be solved without touching the structure for this round of development. Through the August 2026 release, I aligned screen definitions and edge cases with the developers, went through QA, and stabilized it.

Most requests were about mismatches between the results of earlier and later stages: counting the same person as different people, or the order on screen differing from the order in the downloaded sheet. If the sheet used on site to check IDs differs from the screen, the flow we'd moved into the admin breaks again at the last step. So the yardstick for improvements was the same as before: does the next stage pick up the previous stage's results as they are?

## Simple Winner Announcement — Applying the same policy to orders that never reach the admin

Orders from external platforms like Weidian don't come into the admin. Even with the new admin, events run on those orders still had to be handled in Excel. So I built Simple Winner Announcement, a work tool that selects winners under the same policy as the redesigned winner announcement and lets PMs download the sheet for the agency and the announcement image. PMs just upload the MAKESTAR store and Weidian order files they were already using. Everything from Excel upload to selection, masking, and download runs in the browser, so personal data never leaves it.

{% include figure.html src="/assets/work/winners/tool-options.png" alt="Simple Winner Announcement default settings: winner type (random or by ticket count), announcement type (masked StarMaker name or entrant name), announcement numbering, checkboxes for duplicate-entrant tallying criteria, special winner settings, and number of winners per ticket type" caption="The settings screen of Simple Winner Announcement. The same policies as the admin, turned into options. The data shown is fictional, made for illustration." width="wide" zoom=true %}

I built Simple Winner Announcement entirely with Claude Code. My job wasn't writing code; it was **writing the winner policy down as a document and handing it over.** What counts as the same person, how ties are broken, how far the special-winner order is used and where it gets shuffled — I turned the criteria I'd set while designing the admin into sentences Claude could read. When I ran real order files through it, there were more cases than expected of fans splitting orders on one platform or buying from different platforms, and each time what I fixed was the policy document, not the code. Because both tools follow the same document, the same fan is selected under the same criteria no matter where the order came from.

{% include figure.html src="/assets/work/winners/tool-result.png" alt="Simple Winner Announcement results screen: download buttons for the confirmation sheet and the announcement sheet, checkboxes for included information, tabs per ticket type, and a winner list with masked StarMaker names and a '2 merged' label" caption="Selection results. Merged entrants are labeled '2 merged,' and the confirmation and announcement sheets can be downloaded right away." width="wide" zoom=true %}

Eight days after release, a sheet made in Simple Winner Announcement was sent to an agency for the first time. Four months later, the team is still using the tool in their daily work.

<!-- Simple Winner Announcement link is confidential — do not publish -->

## Results

Winner announcements that took 100–200 hours a month now take **about 10 minutes per event.** With the normalization rules, the same fan is tallied as one person and there's a single selection criterion. Work that was scattered across Excel, email, and messenger now flows through five tabs, and when the list changes, it's fixed right there. Repetitive work like masking, multilingual email, and passing on deductions has become options and automatic entries.

<figure class="wide-figure ds-stats" aria-label="Winner announcement before and after the redesign">
  <div><strong>1~2h → 10m</strong><span>Time per event</span><small>By removing copying and reworking between stages</small></div>
  <div><strong>100~200h → 17h</strong><span>Monthly time on winner announcements</span><small>About 100 events a month × 10 minutes each</small></div>
  <div><strong>10 → 2</strong><span>Spreadsheets per event</span><small>Sheets managed by version on site</small></div>
  <div><strong>D+8</strong><span>First real use of Simple Winner Announcement</span><small>Still in daily use 4 months later</small></div>
</figure>

The spreadsheets managed by version on site went **from 10 to 2.** The one we kept on purpose is the **final confirmation sheet**. It's the document used to get the agency's sign-off on winners and to check IDs at the venue. Documents that get exchanged with outside parties and printed on site belong outside the admin, I decided, so instead I made sure that sheet comes out in the same order and with the same values as the screen.

The journey map also makes clear what's still unsolved. Check-in and flow control on event day, and tallying attendance and no-shows, still rely on printed lists, messengers, and stopwatches. If this redesign moved the flow up to the announcement into the admin, the next task is carrying the same list all the way to the venue.

What I spent the most time on in this project wasn't what to automate but what not to automate. Leaving room for human judgment where it's needed, while keeping that judgment from scattering outside the admin, was, I think, the biggest reason we were able to reduce the number of list versions.
