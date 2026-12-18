---
title: "In-house review system"
date: 2026-08-07
layout: post
series_tag: with LLM
card_title: "In-house review system"
cover: /assets/work/review-mvp-cover.png
cover_alt: Review fees of ₩0 a month, per-seat pricing struck through, and avatars for 120-some employees
order: 12
kind: lab
card_year: "2026"
description: I moved our performance reviews off per-seat Flex and Lemonbase onto an in-house system built 100% with AI, bringing review fees for 120-some employees down to ₩0.
tags: ["with LLM", "Admin"]
tint: green
lang: en
ref: review-mvp
permalink: /en/blog/review-mvp/
---
{% include ai-notice.html %}

> Vibe coding series, part 3 of 7

MAKESTAR ran its performance reviews on Flex and Lemonbase. Both services charge per employee. We have 120-some people, and reviews run for only a few weeks each quarter or half, but the fees went out every month for every person.

So I built our own review tool. I did the planning and design, and Claude Code wrote the code. Today everything from publishing a review cycle to writing reviews and sharing results runs on our in-house system, and the review fees that scaled with headcount are now ₩0.

<div class="rv-stats">
  <div><strong>120-some</strong><span>Employees who write reviews</span></div>
  <div><strong>Per-seat pricing</strong><span>How Flex and Lemonbase charge</span></div>
  <div><strong>₩0</strong><span>Review fees after building our own</span></div>
</div>

## A cost that grew with headcount

Per-seat pricing is a small burden when the team is small. As the company grows, the cost grows with it, and it does not drop in months when nobody writes reviews. The features we actually used were building review forms, pairing reviewees with reviewers, collecting reviews and sharing results. We paid the same fee for features we did not use.

Change the headcount and per-seat fee below to compare the fees that add up over a year.

<figure class="wide-figure ds-demo">
  <iframe src="{{ '/assets/work/review-mvp/cost.html' | relative_url }}" title="12-month cumulative fees: per-seat pricing vs. running our own" loading="lazy" style="width:100%;height:380px;border:0;display:block"></iframe>
  <figcaption>Monthly per-seat fees vary by service and plan, so they are set as assumptions. Only fees that scale with headcount are compared.</figcaption>
</figure>

## Scoping by the order of use

Copying every feature of a review service would trade the subscription for a large development cost. So before looking at feature lists, I looked at the order in which HR and employees actually use the tool. The flow common to several services was templates, publishing a cycle, writing reviews, tracking progress and sharing results. I set the first scope to this flow and left out the extra features that differ from service to service.

The first version used Google Sheets as the database and Apps Script as the API. This let us test the real review flow without server costs, and HR could check and fix data directly in a familiar spreadsheet. As more people used it, concurrent edits and data relationships became hard to manage, so I moved storage to managed Postgres. For a while the two ran side by side so each step could be rolled back, and login kept using our company Google accounts. At no stage does the cost grow with headcount.

## How one review cycle runs

Along with the subscription, I also cut the manual work of running one review cycle. Click the steps below to see the screens.

<figure class="wide-figure ds-demo">
  <iframe src="{{ '/assets/work/review-mvp/tour.html' | relative_url }}" title="Review cycle steps and screens" loading="lazy" style="width:100%;height:560px;border:0;display:block"></iframe>
  <figcaption>All names and emails on screen are demo data. No real HR data is included.</figcaption>
</figure>

### Starting with people management

To decide who is reviewed, who their manager is and whom to ask for peer reviews, names and emails were not enough. So I built people management before the review features. Each employee is linked to their team, manager, employment status and permissions, and teams are managed as a tree.

Employees are linked to teams by ID, not by team name, because names change with reorganizations or naming conventions. When a cycle is published, self, manager and peer review relationships are created automatically, and admins only fix the exceptions.

{% include figure.html src="/assets/images/review-mvp/reviewer.png" alt="Employee detail panel and reviewer assignment modal. The first-level reviewer is the manager, assigned automatically, and the second level is assigned manually." caption="The first-level reviewer comes from the org tree automatically. From the second level on, you assign reviewers only when needed. (Demo data)" width="wide" zoom=true iw=2880 ih=1800 %}

### Checks before publishing

Once a review is published, many people start writing at the same time, so a wrong setting is hard to undo. I put a pre-flight check in front of the publish button. Problems that stop a review from being created, such as a reviewee with no reviewer, block publishing. Weekend deadlines and overlapping cycles show as warnings.

{% include figure.html src="/assets/images/review-mvp/preflight.png" alt="Pre-flight check dialog showing 1 blocker for a reviewee with no reviewer, and 3 warnings for a weekend deadline and overlapping cycles." caption="Problems that must be stopped are [Blocked], and problems to check are [Warning]. Reviewee names are shown right there, so you do not have to search for what to fix. (Demo data)" width="wide" zoom=true iw=2880 ih=1800 %}

### Permissions on the server

HR data must not be visible to people who are not allowed to see it. Access control that the outside services used to handle was now our responsibility. The server decides who can see what. It verifies identity, filters the response row by row, and records every admin change in an audit log.

<figure class="wide-figure">
<div class="diagram-scroll">{% include diagrams/review-structure.en.svg %}</div>
<figcaption>Conceptual structure of the in-house review system. Access decisions happen on the server, and every admin change is recorded. Actual components and detailed structure are omitted for security.</figcaption>
</figure>

## Results

The per-seat review fees paid every month for 120-some people are now ₩0. This cost does not come back as headcount grows.

Rules that used to be limited by the outside services' settings, such as reviewer levels, private questions and reflecting reorganizations, can now be changed right away by our own standards. Review relationships are created from the org chart, and the pre-flight check replaces checks that people used to do by hand.

Claude Code wrote the code, but I decided what to build and what to leave out, how review relationships are set, and where access is blocked.

<script>
addEventListener('message', e => {
  const h = e.data && e.data.dsHeight;
  if (h) document.querySelectorAll('.ds-demo iframe').forEach(f => { if (f.contentWindow === e.source) f.style.height = h + 'px'; });
});
</script>
