---
title: "One-Sentence Praise"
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

> Vibe coding series, part 6 of 7

One-Sentence Praise is a mobile web app where your profile unlocks once nine friends have each left you one sentence. Exchange Reading is a reading room where friends read the same text together, leaving highlights and comments on it. I made both to have fun with my friends.

[One-Sentence Praise](https://homekyu.com/), [Demo profile](https://homekyu.com/u/u_me), [Exchange Reading](https://read.homekyu.com/), [Update notes](https://homekyu.com/updates)

![A profile unlocked after nine arrived. Each piece of praise stacks up as a card with its own color, typeface and tilt (demo profile)](/assets/images/praise-mvp/hero.jpg)

---

## The order I made things in

<ol class="tl">
<li class="tl-item">
  <p class="tl-date">Start</p>
  <h3>A praise catch in an &amp;TEAM video</h3>
  <p>In one of &amp;TEAM's own videos, the members pass a baseball back and forth while each says one nice thing about the other. Both the one giving the praise and the one receiving it get shy, and that is fun to watch.</p>
  <figure class="tl-video"><iframe src="https://www.youtube-nocookie.com/embed/iq390EWtlVI?start=570" title="&amp;TEAM Baseball Club #1 | Let's head for Koshien! | &amp;TEAM" loading="lazy" allow="encrypted-media; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe><figcaption>&amp;TEAM Baseball Club #1, "Let's head for Koshien!" Plays from the praise catch scene (9:30). Source: <a href="https://www.youtube.com/watch?v=iq390EWtlVI&amp;t=570s">&amp;TEAM official YouTube</a></figcaption></figure>
  <p>I wanted to try it with my friends. But praising each other face to face is embarrassing. So we decided to pass one sentence instead of a ball, and to stay anonymous instead of using names.</p>
</li>
<li class="tl-item">
  <p class="tl-date">2026.07.29~07.31</p>
  <h3>Homekyu, a first version in two days</h3>
  <p>The name homekyu combines the Japanese "homeru" (ほめる, to praise) and "kyu" (九, nine). It means nine pieces of praise, and the name is the rule. You make a profile, send the link to friends, and it unlocks when nine arrive.</p>
  <figure class="tl-shot"><img src="/assets/images/praise-mvp/tl/home.jpg" alt="The first screen of One-Sentence Praise. Under a title about the strengths your friends see in you, it lists three steps: make a profile, share it with friends, and it unlocks when nine arrive." width="1206" height="2622" loading="lazy"></figure>
</li>
<li class="tl-item">
  <p class="tl-date">2026.08</p>
  <h3>"You made another annoying thing"</h3>
  <p>When I first sent the link around, my friends said I had made another annoying thing.</p>
  <p>When the profile opened, my friends had written much more moving praise than I expected. Until nine arrive, only blurred cards pile up at a tilt, and when the ninth one arrives, they all open.</p>
  <figure class="tl-shot"><img src="/assets/images/praise-mvp/tl/profile.jpg" alt="A demo profile unlocked after nine pieces of praise arrived. Praise cards with different colors, typefaces and tilts are stacked in layers." width="1206" height="2622" loading="lazy"><figcaption>The demo profile. Each piece of praise has its own color, typeface and tilt.</figcaption></figure>
</li>
<li class="tl-item">
  <p class="tl-date">2026.08.14</p>
  <h3>Moving to homekyu.com</h3>
  <p>I dropped the temporary address and moved to homekyu.com. I also started update notes so friends could notice new features. There have been six updates so far.</p>
  <figure class="tl-shot"><img src="/assets/images/praise-mvp/tl/updates.jpg" alt="The update notes screen. The sixth update, dated 2026-11-05, lists changes such as Exchange Reading profile integration and a toggle for viewing comments." width="1206" height="2622" loading="lazy"></figure>
</li>
<li class="tl-item">
  <p class="tl-date">2026.08.18</p>
  <h3>After praise, questions</h3>
  <p>I added a questions tab for anonymous Q&amp;A. Friends who are not logged in can send questions too, and answers are turned into images to share on places like X.</p>
</li>
<li class="tl-item">
  <p class="tl-date">One day</p>
  <h3>"If we get nine people, let's do exchange reading!"</h3>
  <p>While talking with friends, someone said we should do exchange reading once nine of us got together.</p>
  <p>Exchange reading is a game where friends pass a book around, underlining it and leaving notes in the margins. Where a friend stopped and what they thought stays in the book. Many texts have no physical copy, such as writing published only on the web or PDFs, so I moved this game to the web.</p>
</li>
<li class="tl-item">
  <p class="tl-date">2026.10</p>
  <h3>Exchange Reading opens</h3>
  <p>Upload a PDF or a link to web writing such as a Postype post, and a reading room is created. Up to nine people can join a room. The number from a joke became the rule.</p>
  <p>Each participant highlights in their own color and leaves comments at the end of sentences. When several people highlight the same passage, the colors overlap, and a sentence where most people stopped gets a pink underline and a sparkle. Comments are hidden at first, so people read the text before their friends' thoughts.</p>
  <figure class="tl-shot"><img src="/assets/images/praise-mvp/reading-room.jpg" alt="An Exchange Reading room. Highlights from five people, each in their own color, overlap, and the last sentence that everyone highlighted shows a pink underline and a sparkle." width="1070" height="1150" loading="lazy"><img src="/assets/images/praise-mvp/reading-room-comments.jpg" alt="The same reading room with all comments expanded. Speech-bubble comments in each participant's color are attached to the ends of the highlights." width="1070" height="1150" loading="lazy"><figcaption>Left: when you first enter. Right: with all comments expanded. The text and participants are sample data.</figcaption></figure>
</li>
<li class="tl-item">
  <p class="tl-date">2026.11.05</p>
  <h3>One account</h3>
  <p>Logging in to One-Sentence Praise now carries the same account over to Exchange Reading. Changing your nickname also updates your name in reading rooms you have joined and on the comments you wrote.</p>
</li>
<li class="tl-item is-now">
  <p class="tl-date">Now</p>
  <h3>200 to 300 members</h3>
  <p>There are about 200 to 300 members, and they keep exchanging praise and reading together.</p>
</li>
</ol>

---

## Protecting anonymity and records

Even in a service for friends, once anonymity breaks, nobody writes honestly. In Exchange Reading, it mattered that one host could not wipe out records left by many people.

<details markdown="1">
<summary>Five decisions made to protect anonymity and records</summary>

### Anonymity guaranteed in the schema

The easiest implementation is an `authorId` column in the praise table that the screen does not show. Then anonymity is kept only on the screen, and one query or one response widened by mistake breaks it.

So I moved the author into a separate table. A praise record has no field pointing to the writer, and the objects sent to the client are built from an allowlist, so a new field does not go out unless it is listed. Sorting uses a random key instead of the time written, so nobody can guess who wrote first from the order of the list.

### A profile that opens at nine

Showing praise as soon as one arrives would be much easier to build. But one piece of praise is one person's opinion, and only with nine can you see what repeats. To keep people exchanging praise instead of receiving it once and stopping, I set nine as the number that opens a profile.

Once a profile opens, it does not lock again, even if hidden or deleted praise lowers the count. While it is locked, blurred cards pile up at a tilt, with nine dots above them that light up as they fill. A stack of cards you cannot read yet is noticed faster than the number "5 / 9".

### Only one function reveals the author

Even an anonymous service gets reports. If someone sends abuse, an admin needs to check who wrote it.

There is only one function that reveals the author, and it works only with a report and a reason. It writes an audit log before returning the identity, and if the log fails, it does not return the identity. The log cannot be edited or deleted, so even admins cannot erase their own access records.

### One login, one account

Google login is blocked in the in-app browsers of KakaoTalk and Instagram. With two services, the same person also had to log in to each one and set a nickname twice.

When an in-app browser is detected, the text you wrote is saved on the server first, you are sent to an external browser, and it is submitted after login. Google login is synced across homekyu's services, so logging in to one carries the same account to the other. The profile only needs to be changed in one place. All the user does is write a sentence, log in and choose a nickname.

### Showing records before deleting them

The source text in Exchange Reading can change. A Postype post may be edited, or a host may reload a PDF with better formatting. But highlights, comments and notes are attached to sentences. Simply updating the source could make records left by other participants disappear without warning.

So records whose sentences can be found again are kept, and only the ones that cannot be found are marked for deletion. Before applying the change, the host sees how many records will be kept and deleted, and what they are. Existing PDFs do not change automatically, only when the host confirms. When deleting a reading room, the host first confirms a notice that the whole series and everyone's records will be deleted permanently. The records belong to everyone who read together.

</details>
