---
title: "K-POP Digging Club"
date: 2026-02-19
layout: post
series_tag: with LLM
card_title: "K-POP Digging Club"
cover: /assets/ai-covers/digging.png
cover_alt: Search results showing two non-K-POP tracks found from NewJeans' Ditto
order: 15
kind: lab
card_year: "2026"
description: A side project that takes one K-POP song you love and finds songs from around the world, minus K-POP. When an external API went paid, the K-POP filter turned off without warning, and search is now paused.
tags: ["Side project"]
panel: sand
lang: en
ref: digging
permalink: /en/blog/digging/
---
{% include ai-notice.html %}

> Vibe coding series, part 1 of 7

Give it one K-POP track you love, and this music explorer finds up to 30 songs from around the world, minus K-POP. I spent a lot of time showing the reasons behind the results on screen so users could trust the recommendations. In December 2026, after one external API went paid, the K-POP filter turned off without warning, and search is now paused. This post is a record of what I designed and where it went wrong.

<dl class="td-role">
  <dt>Format</dt><dd><span>Solo side project</span><span>2026.02~</span></dd>
  <dt>Role</dt><dd><span>Planning</span><span>UX and UI design</span><span>Development with an LLM</span></dd>
  <dt>Stack</dt><dd><span>Static page (GitHub Pages)</span><span>Cloudflare Worker proxy</span><span>6 external music APIs</span></dd>
  <dt>Status</dt><dd><span>Search paused (2026.12)</span></dd>
</dl>

{% include figure.html src="/assets/images/digging/hero.jpg" alt="Results with NewJeans' Ditto as the seed. 30 tracks, 6 of 7 sources running, non-K-POP songs from Sabrina Carpenter, Ashanti, The Weeknd and others" caption="Results from when it worked. Entering Ditto returned non-K-POP songs such as Sabrina Carpenter, Ashanti and The Weeknd." width="narrow" iw=588 ih=904 %}

## Why I built it

Streaming services recommend "what people who played this song also played." So if you listen to K-POP, you get more K-POP. The more listening data builds up, the more accurate the recommendations get, and the narrower their range.

The reason I like a song was often the texture of the sound more than the genre. Songs with a similar texture exist in other countries, but they were hard to find through streaming recommendations. So I built a tool that takes only the musical features of a song you like and removes its original genre from the results.

## Making the recommendations trustworthy

You cannot tell whether 30 songs you have never heard match your taste until you listen. So along with the results, I put clues on the screen to judge whether the results can be trusted.

### Showing the steps while you wait

One result takes dozens of calls to six external APIs. It takes a few seconds to over ten, and if only a spinner turns during that time, users cannot tell whether it has stopped or is still working.

The track you entered is shown first as a card, so you can confirm which track is being searched. Below it, the search steps appear in order: `Finding similar tracks`, `Expanding genre map`, `Discovering similar vibes`, `Analyzing tracks`. Each line matches the name of an actual step in the code.

{% include figure.html src="/assets/images/digging/loading.jpg" alt="Screen with the text Analyzing tracks... and a loading indicator below the Ditto seed card" caption="The seed track is shown first, and a line of text says which step is running." width="narrow" iw=1280 ih=900 %}

### Setting the standard for a good recommendation as a score

If the similarity score centers on popularity, songs you already know rise to the top. So the largest weight (23 points) goes to the Digging Index. It is plays divided by listeners, that is, how many times one person replayed it, plus a rarity score. A song that 10,000 people played twenty times each ranks above a song that 1 million people played once.

I also made sure songs with missing data are not penalized. Less known songs often lack BPM or audio information. Scoring missing fields as 0 would favor songs with well-kept metadata. So missing fields are left out of the calculation, and the remaining points are rescaled to 100.

<figure class="wide-figure ds-demo">
  <iframe src="{{ '/assets/work/digging/score.html' | relative_url }}" title="Score comparison between scoring missing fields as zero and proportional renormalization" loading="lazy" style="width:100%;height:520px;border:0;display:block"></iframe>
  <figcaption>Try switching to "missing field = 0 points." Less known songs drop because they lack data. The weights are the actual values from the code, and the per-factor scores are examples.</figcaption>
</figure>

### Showing failed sources

The tool depends only on external APIs, so one of the seven sources often does not respond. Results still come out, so I could have hidden it, but I showed `6/7 sources` above the results. The same 30 songs from seven sources and from four sources differ in reliability, and users cannot know the difference unless it is shown.

Each result also has like and skip buttons. Without signing up, your taste is reflected from the second visit (stored in the browser, with a 7-day half-life). Saving a Spotify playlist does not go through my server. The browser authenticates directly with Spotify, and users' account tokens are not stored on the server.

## The problem found in December 2026

While organizing my portfolio, I entered Ditto again. All 15 results were K-POP. TWICE, LE SSERAFIM, Red Velvet, aespa and ILLIT came up, and the top of the screen showed only `3/7 sources`.

{% include figure.html src="/assets/images/digging/flood.jpg" alt="Screen where all 15 Ditto results are K-POP, including TWICE, LE SSERAFIM, Red Velvet, aespa, ILLIT, FIFTY FIFTY, BLACKPINK and IVE, with only 3/7 sources shown at the top right" caption="The results in December 2026. The source count dropped, but there was no warning that K-POP had come back in." width="narrow" iw=1280 ih=1400 %}

The cause was Last.fm. The Last.fm API changed to respond only with a paid (Pro) subscription. In this tool, Last.fm did more than act as one of the seven sources.

- The K-POP blocklist was built from Last.fm's top artists for the tag. The code moved on with an empty list when the call failed, so every K-POP group without a Korean name got through.
- The track tags used to cross genres (dance pop, synthpop, r&b and so on) also came from Last.fm. In the free alternatives, MusicBrainz and ListenBrainz, Ditto had only one tag: "k-pop."

The failure display I built counted only how many sources responded. It did not show whether the K-POP filter was working. One source failing and the K-POP filter turning off have very different effects on the results. But on screen, both showed as one dot turning off.

<figure class="wide-figure ds-demo">
  <iframe src="{{ '/assets/work/digging/failure.html' | relative_url }}" title="Comparison of result screens from the original and the revised design when sources go down" loading="lazy" style="width:100%;height:560px;border:0;display:block"></iframe>
  <figcaption>Try clicking "Last.fm goes paid." The original design only lowers the source count and shows results full of K-POP. The revised design keeps the filter and shows no results.</figcaption>
</figure>

## What I fixed and what I paused

First, I made the filter independent of Last.fm. I collected about 520 main artists from Apple Music's K-Pop genre charts and stored them on the site, and Last.fm adds to the list only when it responds. The results screen shows the filter status separately (`K-POP filter on · 524 artists blocked`) and shows a warning if the filter cannot be built.

Then Ditto returned 0 results. After filtering out K-POP, there were no tags to cross genres with, so no songs were left. Plays and listener counts could be replaced with ListenBrainz, but no source could replace the tags that describe a song's texture.

There were three options: subscribe to Last.fm, write a new algorithm with other data, or pause search. I judged that pausing was better than showing wrong results, so I paused search and wrote the reason on the tool's screen.

{% include figure.html src="/assets/images/digging/paused.jpg" alt="Digging Club screen with a maintenance notice above the input, and the input and Dig button disabled" caption="The tool screen today. It shows why it is paused instead of results." width="narrow" iw=1280 ih=520 %}

## What I did and what the LLM did

The LLM implemented TF-IDF tag similarity, harmonic BPM matching, seven external API clients, the cache design and proportional renormalization. In this outage too, it called the proxy directly to confirm error 33 and looked up Ditto's tags in each alternative source within a few minutes.

I set the weights and the priority of failures. Numbers like 23 points for the Digging Index and 22 for Vibe Match have no right answer, and changing the standard changes the results a lot. Which failures to report and move past, and which ones should stop the tool, also had to be decided from the conditions the tool must keep. At first I did not make this distinction, and that was the cause of this problem.

## If I built it again

The source display was a needed feature, but showing every failure the same way was a mistake. If I built it again, I would separate the parts that keep this tool's condition, "no K-POP in the results," and stop showing results when they fail. Failures of other sources would be shown and passed over as they are now.

I thought splitting the data into seven sources kept it from leaning one way, but three of them used Last.fm data. I should have checked how many data origins there were, not how many sources.

To turn it back on, I need to subscribe to Last.fm or find other data that describes a song's texture. At that point, I plan to add a structure that stops search when the filter fails, and then turn it on.

---

<details markdown="1">
<summary>Technical details: stack, scoring, architecture, algorithm flow</summary>

## Tech stack

| Item | Choice | Reason |
| --- | --- | --- |
| Frontend | Jekyll (GitHub Pages) + vanilla JS | Single-page inline script, no framework |
| UI | Terminal style (Pretendard, scanline) | Same feel as the main blog |
| Proxy | Cloudflare Worker (`kpop-digging-proxy`) | API key protection, CORS, cache |
| Cache | Worker Cache + KV | Search 7 days / tracks 30 days |
| Auth | Spotify PKCE (direct from browser) | Server never stores user tokens |
| Preview | iTunes (JSONP) → Deezer fallback | iTunes URLs do not expire |

### External APIs

| API | Use | Auth |
| --- | --- | --- |
| Spotify Web API | Seed track, search, playlists | Client Credentials + PKCE |
| Last.fm | Similar tracks, tags, tag similarity | API Key |
| Deezer | Tag search, related artists, BPM, previews | Public |
| iTunes Search | Apple Music metadata, previews | JSONP |
| MusicBrainz | Artist/recording MBID | User-Agent |
| ListenBrainz Labs | Session-based similar artists | Public |

## Scoring (out of 100)

### Stage 1: core (85 points)

| Factor | Points | Description |
| --- | --- | --- |
| Digging Index | 23 | Listening depth (plays/listeners) + rarity |
| Vibe Match | 22 | TF-IDF weighted tag similarity |
| Multi-Source Confidence | 12 | Cross-validation across sources |
| Listener Behavior | 10 | Last.fm listening patterns |
| BPM Match | 10 | Harmonic tempo matching (half/double) |
| Cross-Platform | 8 | Presence across platforms |
| Feedback Bias | ±8 | Taste profile adjustment (7-day half-life) |

### Stage 2: Deezer Track Features (+15 points)

| Feature | Weight | Description |
| --- | --- | --- |
| Gain | 50% | Loudness (energy proxy) |
| BPM | 30% | Precise BPM |
| Duration | 20% | Track length similarity |

### Proportional renormalization

| Scenario | Theoretical max |
| --- | --- |
| All data present | 100 |
| No BPM | 100 |
| No Track Features | 100 |
| No BPM + TF | 100 |

## Three-stage K-POP filtering

1. Artist blocklist: a list stored on the site (based on main artists from Apple Music's K-Pop charts, about 520) and Last.fm's top artists for the k-pop, kpop and korean pop tags (only when it responds)
2. Hangul detection: excluded if the artist name contains `가-힣` or `ㄱ-ㅎ`
3. Tag filter: excluded if the track's tags contain K-POP-related keywords

## Architecture

```
[Browser]  digging.html, inline JS
     │
     ├─▶ [Cloudflare Worker]  key protection, CORS, cache
     │        └─▶ Spotify / Last.fm / Deezer / MusicBrainz / ListenBrainz
     │
     ├─▶ [iTunes API]   direct JSONP, metadata and preview
     │
     └─▶ [Spotify Auth] direct PKCE, playlist creation
```

## Algorithm flow

```
Spotify / Apple Music Track URL
   │
   ▼
[1] Seed analysis      metadata, track/artist tags, similar tracks, MBID
   │
   ▼
[1.5] Tag expansion    remove ~40 non-musical tags → up to +6 via tag.getSimilar
   │
   ▼
[1.6] Parallel fetch   build K-POP blocklist, then call sources A, C, D, E, F and BPM at once
   │
   ▼
[2] Candidate pruning  pre-score to top 80 → look up plays, listeners, tags, BPM
   │
   ▼
[3] Stage 1 (85)       TF-IDF corpus, Digging Index Vibe decay, taste bias
   │
   ▼
[3.5] Stage 2 (+15)    batched Deezer /track calls (KV cache), gain/BPM/duration
   │
   ▼
[4] Diversity filter   1 track per artist, dedupe by normalized title, max 30 tracks
   │
   ▼
[Result]               recommendations + source confidence (●●●○●●● 6/7)
```

## Limitations

- Search has been paused since December 2026. Once the Last.fm API began requiring a Pro subscription (error 33), all Last.fm-based sources and tags were cut off. The K-POP blocklist moved to a list stored on the site (`/assets/data/kpop-artists.json`).

- Previews are 30 seconds and unavailable in some countries
- Last.fm tags are user-entered, so they are noisy
- Apple Music is supported for input (metadata lookup) only, and playlist creation is Spotify only
- The taste profile is stored in localStorage, so it does not sync across devices
- When Track Features hits a rate limit, an `(audio features limited)` label is shown

</details>

<script>
addEventListener('message', e => {
  const h = e.data && e.data.dsHeight;
  if (h) document.querySelectorAll('.ds-demo iframe').forEach(f => { if (f.contentWindow === e.source) f.style.height = h + 'px'; });
});
</script>
