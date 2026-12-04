---
title: Making One-Sentence Praise
date: 2026-11-05
layout: post
series_tag: with LLM
card_title: "One-Sentence Praise"
show_card_description: true
description: An anonymous praise service I made for fun with friends after watching an &TEAM video, and how one offhand remark grew it into Exchange Reading, where friends read the same text together.
cover: /assets/ai-covers/praise-mvp.png
cover_alt: The first screen of One-Sentence Praise, explaining how to get praise from your friends
order: 14
kind: lab
card_year: "2026"
tags: ["with LLM", "Side project"]
panel: lilac
lang: en
ref: praise-mvp
permalink: /en/blog/praise-mvp/
---
{% include ai-notice.html %}

> Vibe Coding series · Part 6 of 7

**One-Sentence Praise** is a mobile web app where your profile unlocks once nine friends have each left you one sentence. **Exchange Reading** is a reading room where friends read the same text together, leaving highlights and comments on it. I didn't build either to solve a problem. I built them to have fun with my friends. [One-Sentence Praise](https://homekyu.com/) · [Demo profile](https://homekyu.com/u/u_me) · [Exchange Reading](https://read.homekyu.com/) · [Update notes](https://homekyu.com/updates)

![A profile unlocked after nine arrived — each praise stacks up as a card with its own color, typeface and tilt (demo profile)](/assets/images/praise-mvp/hero.jpg)

---

## How it got here

<ol class="tl">
<li class="tl-item">
  <p class="tl-date">The start</p>
  <h3>A praise game of catch in an &amp;TEAM video</h3>
  <p>In one of &amp;TEAM's own videos, the members toss a baseball back and forth while each gives the other a line of praise. Both the one giving and the one receiving get flustered, and that's exactly what makes it so fun to watch.</p>
  <figure class="tl-video"><iframe src="https://www.youtube-nocookie.com/embed/iq390EWtlVI?start=570" title="&amp;TEAM Baseball Club #1 | Let's head for Koshien! | &amp;TEAM" loading="lazy" allow="encrypted-media; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe><figcaption>&amp;TEAM Baseball Club #1, "Let's head for Koshien!" Plays from the praise catch scene (9:30). Source: <a href="https://www.youtube.com/watch?v=iq390EWtlVI&amp;t=570s">&amp;TEAM official YouTube</a></figcaption></figure>
  <p>I wanted to try it with my friends. But praising each other face to face is way too embarrassing. So instead of a ball, we'd pass a sentence, and instead of names, we'd stay anonymous.</p>
</li>
<li class="tl-item">
  <p class="tl-date">2026.07.29 – 07.31</p>
  <h3>Homekyu: a first version in two days</h3>
  <p>The service name <strong>Homekyu (homekyu)</strong> joins the Japanese "homeru" (ほめる, to praise) and "kyuu" (九, nine). It means nine pieces of praise, and the name is the rule. You make a profile, send the link to friends, and it unlocks when nine arrive.</p>
  <figure class="tl-shot"><img src="/assets/images/praise-mvp/tl/home.jpg" alt="The first screen of One-Sentence Praise. Under a title about the strengths your friends see in you, it lists three steps: make a profile, share it with friends, and it unlocks when nine arrive." width="1206" height="2622" loading="lazy"></figure>
</li>
<li class="tl-item">
  <p class="tl-date">2026.08</p>
  <h3>"Another annoying thing, huh"</h3>
  <p>When I first sent the link around, my friends' reaction was roughly this: "Oh great, another annoying thing."</p>
  <p>But when I opened it, my friends had written far more moving praise on my profile than I expected. It was the best moment for the person who made it. Until nine arrive, only blurred cards pile up at an angle, and when the ninth one lands, they all open.</p>
  <figure class="tl-shot"><img src="/assets/images/praise-mvp/tl/profile.jpg" alt="A demo profile unlocked after nine pieces of praise arrived. Praise cards with different colors, typefaces and tilts are stacked in layers." width="1206" height="2622" loading="lazy"><figcaption>The demo profile. Each piece of praise has its own color, typeface and tilt.</figcaption></figure>
</li>
<li class="tl-item">
  <p class="tl-date">2026.08.14</p>
  <h3>Moving to homekyu.com</h3>
  <p>I dropped the temporary address and moved to homekyu.com. I also opened update notes so friends could notice new features. There have been six updates so far.</p>
  <figure class="tl-shot"><img src="/assets/images/praise-mvp/tl/updates.jpg" alt="The update notes screen. The sixth update, dated 2026-11-05, lists changes such as Exchange Reading profile integration and a toggle for viewing comments." width="1206" height="2622" loading="lazy"></figure>
</li>
<li class="tl-item">
  <p class="tl-date">2026.08.18</p>
  <h3>After praise, questions</h3>
  <p>I added a Questions tab for anonymous Q&amp;A. Friends can send questions without logging in, and answers are turned into images to share on places like X.</p>
</li>
<li class="tl-item">
  <p class="tl-date">One day</p>
  <h3>"Once we get nine people, let's do exchange reading!"</h3>
  <p>While chatting with friends, an offhand remark popped out: once we get nine people on this, let's do exchange reading.</p>
  <p>Search for exchange reading online and you'll find people who pass a single book between friends, underlining it and leaving comments in the margins. Where your friend paused and what they thought stays right there in the book. I wanted to bring that online as is. These days, plenty of reading has no physical copy, like pieces that only live on the web or PDFs.</p>
</li>
<li class="tl-item">
  <p class="tl-date">2026.10</p>
  <h3>Exchange Reading opens</h3>
  <p>Upload a PDF or a link to a web piece, like one on Postype, and a reading room is created. Each room holds up to nine people. A number that started as an offhand remark became the rule.</p>
  <p>Each participant highlights in their assigned color and leaves comments at the end of sentences. When several people highlight the same passage, the colors overlap, and a sentence where most people stopped together gets a pink underline and a sparkle. Comments are hidden at first, so you read the text before your friends' thoughts.</p>
  <figure class="tl-shot"><img src="/assets/images/praise-mvp/reading-room.jpg" alt="An Exchange Reading room. Highlights from five people, each in their own color, overlap, and the last sentence that everyone highlighted shows a pink underline and a sparkle." width="1070" height="1150" loading="lazy"><img src="/assets/images/praise-mvp/reading-room-comments.jpg" alt="The same reading room with all comments expanded. Speech-bubble comments in each participant's color are attached to the ends of the highlights." width="1070" height="1150" loading="lazy"><figcaption>Left: when you first enter. Right: with all comments expanded. The text and participants are sample data.</figcaption></figure>
</li>
<li class="tl-item">
  <p class="tl-date">2026.11.05</p>
  <h3>One account</h3>
  <p>I made it so that logging in to One-Sentence Praise carries the same account over to Exchange Reading. Change your nickname, and the name in reading rooms you've already joined and the author label on your comments change with it.</p>
</li>
<li class="tl-item is-now">
  <p class="tl-date">Now</p>
  <h3>200–300 people, steadily</h3>
  <p>There are about 200–300 members. Not many, but everyone keeps praising and keeps reading together.</p>
</li>
</ol>

---

## What I couldn't build carelessly, even for a game

Even for a service friends use to play around, once anonymity breaks, the game is over. The moment "oh, this person wrote that" shows, nobody writes honestly anymore. In Exchange Reading it was the other way around: what mattered was making sure one room host couldn't wipe out records left by many people.

<details markdown="1">
<summary>Five decisions I made to protect anonymity and records</summary>

### 1. Guaranteeing anonymity in the schema, not the screen

The easiest implementation is to put an `authorId` column in the praise table and just not show it on screen. Then anonymity becomes a **UI promise**. One query, or one response accidentally made too broad, and it breaks.

So I moved the author into a separate table entirely. A praise record has no field pointing to who wrote it, and the objects sent to the client are built from an allowlist, so even if a new field is added, it never goes out unless explicitly listed. Sort order is also set by a **random key** rather than the time written, so no one can guess "who wrote first" from the order of the list.

### 2. The threshold of nine

Showing praise as soon as one arrives would make the service much easier. I didn't do that. One piece of praise is one person's opinion, but when nine gather, **what repeats across them is who I am**. What this service wants to give you isn't the praise itself but that repetition.

Instead, once a profile unlocks, **it never locks again**. That holds even if you later hide or delete praise and the count drops. While it's locked, blurred cards pile up at an angle, with nine dots above that light up only as they fill. Cards you can't read yet stacking up in front of you register faster than a number like "5 / 9."

### 3. Narrowing the de-anonymization path to a single function

Even anonymous services get reports. If someone sends abuse, an admin eventually needs to know who it was. That requirement collides head-on with anonymity.

I kept **exactly one** function that can reveal an author, and it only works when given a report and a reason. It writes an audit log **before** returning the identity, and if logging fails, it doesn't return the identity. That log is locked against editing and deletion, so admins can't erase their own access records.

### 4. Log in once, one account

Google login is blocked in in-app browsers like KakaoTalk's or Instagram's. Once there were two services, another problem appeared: if the same person had to log in to One-Sentence Praise and Exchange Reading separately and set a nickname for each, the two services would be strangers.

The app detects in-app browsers automatically, **saves what you wrote to the server as a draft first**, hands you off to an external browser, and submits once you've logged in. I also synced Google login across Homekyu's services, so logging in to one carries the same account over to the other. You only need to update your profile in one place. All the user does is write a sentence, log in and pick a nickname.

### 5. Showing first, before deleting records left by many people

The source text in Exchange Reading can change. A Postype piece gets edited, or a room host reloads a PDF with better formatting. But highlights, comments and notes are attached to sentences. If the source were quietly updated, records other participants left could vanish without warning.

So records whose sentences can be found again are kept, and only those that can't be found are marked for deletion. But **before** applying it, the host sees how many records will be kept and deleted, and what they are. Existing PDFs don't change automatically either; they change only when the host confirms. Deleting a reading room also requires first confirming a notice that the whole series and everyone's records will be permanently deleted. The records don't belong to the host alone; they belong to everyone who read together.

</details>
