---
title: Building an in-house performance review system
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

> Vibe coding series · Part 3 of 7

MAKESTAR ran its performance reviews on Flex and Lemonbase. Both services **charge per employee**. We have 120-some people, and reviews run for a few weeks each quarter or half, but the fees go out every month for every head.

So I decided to build our own review tool. I did the planning and design, and AI (Claude Code) wrote the code from start to finish. Today everything from publishing a review cycle to writing reviews and sharing results runs on our in-house system, and **review fees that scaled with headcount are now ₩0.**

<div class="rv-stats">
  <div><strong>120-some</strong><span>Employees who write reviews</span></div>
  <div><strong>Per-seat pricing</strong><span>How Flex and Lemonbase charge</span></div>
  <div><strong>₩0</strong><span>Review fees after building our own</span></div>
</div>

---

## A cost that grew with every head

Per-seat pricing doesn't hurt much when the team is small. But as the company grows, so does the cost, and it doesn't drop in months when nobody is writing reviews. The features we actually used were a fixed set: building review forms, pairing reviewees with reviewers, collecting reviews, and sharing results. We were paying the same per-seat fee for everything else, too.

Move the headcount and per-seat fee below to see how the same structure adds up over a year.

<figure class="wide-figure ds-demo">
  <iframe src="{{ '/assets/work/review-mvp/cost.html' | relative_url }}" title="12-month cumulative fees: per-seat pricing vs. running our own" loading="lazy" style="width:100%;height:380px;border:0;display:block"></iframe>
  <figcaption>Monthly per-seat fees vary by service and plan, so they're set as assumptions. Only fees that scale with headcount are compared.</figcaption>
</figure>

---

## Rebuilding only the features we use

### I scoped by order of use, not by feature list

Copying a review SaaS feature by feature would just turn subscription fees into development costs. So instead of feature names, I first looked at **the order in which HR and employees actually use the tool.** The flow common to several services was template → publish cycle → write reviews → track progress → share results. I made just that flow the first scope and dropped the extras that differed from service to service.

### I kept running costs independent of headcount, too

The first version used Google Sheets as the database and Apps Script as the API. That let us validate the real review flow with no server costs, and HR could check and fix data right in a familiar spreadsheet. As users grew and concurrent edits and data relationships got hard to manage, I moved storage to managed Postgres. I ran both side by side for a while so every step could be rolled back, and kept login on our company Google accounts.

At no stage do costs grow with headcount. If we add 10 people, there's nothing more to pay.

---

## How one review cycle runs

I didn't just get rid of subscription fees. I also designed it to cut the manual work people did each time a review cycle ran. Click through the steps.

<figure class="wide-figure ds-demo">
  <iframe src="{{ '/assets/work/review-mvp/tour.html' | relative_url }}" title="Review cycle steps and screens" loading="lazy" style="width:100%;height:560px;border:0;display:block"></iframe>
  <figcaption>All names and emails on screen are demo data. No real HR data is included.</figcaption>
</figure>

### I built people management before reviews

Names and emails alone weren't enough to decide who gets reviewed, who their manager is, and whom to ask for peer reviews. So I built people management before the review features. Each employee is linked to their org unit, manager, employment status, and permissions, and org units are managed as a tree.

Employees are linked to org units **by ID**, not by name. Names change with reorgs and naming conventions, but the ID stays as the anchor that review assignments and result lookups rely on. Thanks to that anchor, publishing a cycle automatically creates self, manager, and peer review relationships, and admins only have to fix the exceptions.

{% include figure.html src="/assets/images/review-mvp/reviewer.png" alt="Employee detail panel and reviewer assignment modal. The first-level reviewer is shown as the manager, assigned automatically; the second level is assigned manually." caption="The first-level reviewer comes from the org tree automatically; from the second level on, you assign them yourself only when needed. (Demo data)" width="wide" zoom=true iw=2880 ih=1800 %}

### Catching mistakes before publishing

Once a review is published, many people start writing at the same time, so a bad setting is hard to undo. That's why I put a **pre-flight check** in front of the publish button. Problems that would stop reviews from being created at all, like a reviewee with no reviewer, block publishing. Weekend deadlines and overlapping cycles show up as warnings.

{% include figure.html src="/assets/images/review-mvp/preflight.png" alt="Pre-flight check dialog showing 1 blocker for a reviewee with no reviewer, and 3 warnings for a weekend deadline and overlapping cycles." caption="Problems that must be stopped are [Blocked]; problems to double-check are [Warning]. Reviewee names are shown right there, so you don't have to hunt for what to fix. (Demo data)" width="wide" zoom=true iw=2880 ih=1800 %}

### Only what you're allowed to see gets sent

HR data loses trust the moment the wrong person sees it. Access control that the external services had handled was now our responsibility. So I made **the server, not the screen, decide who can see what.** The server verifies identity, then filters responses row by row, and every admin change is kept in an audit log.

<figure class="wide-figure">
<div class="diagram-scroll">{% include diagrams/review-structure.en.svg %}</div>
<figcaption>Conceptual structure of the in-house review system. Access decisions happen on the server, and every admin change is recorded. Actual components and detailed structure are omitted for security.</figcaption>
</figure>

---

## Results

**Review fees: ₩0.** The per-seat fee we paid every month for 120-some people is gone. Even as headcount grows, this cost won't come back.

**Rules on our own terms.** Things we used to bend to fit an external service's settings, like reviewer levels, private questions, and reflecting reorgs, we now change right away to match our own standards.

**Less hands-on work for HR.** Review relationships are generated from the org chart, and the pre-publish check and operations center take over checks people used to do by hand.

This is a case where a tool one designer built with AI replaced a recurring company cost. The AI wrote the code, but I had to decide what to build and what to leave out, what rules define review relationships, and where to cut off access.


<script>
addEventListener('message', e => {
  const h = e.data && e.data.dsHeight;
  if (h) document.querySelectorAll('.ds-demo iframe').forEach(f => { if (f.contentWindow === e.source) f.style.height = h + 'px'; });
});
</script>
