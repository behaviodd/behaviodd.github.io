---
title: A music explorer that recommends everything but K-POP, and the filter that quietly broke
date: 2026-02-19
layout: post
series_tag: with LLM
card_title: "K-POP Digging Club"
cover: /assets/ai-covers/digging.png
cover_alt: Search results showing two non-K-POP tracks found from NewJeans' Ditto
order: 15
kind: lab
card_year: "2026"
description: A side project that takes one K-POP song you love and finds songs from around the world, minus K-POP. I designed features to make the recommendations trustworthy, but when an external API went paid, the most important filter broke without a sound.
tags: ["Side project"]
panel: sand
lang: en
ref: digging
permalink: /en/blog/digging/
---
{% include ai-notice.html %}

> Vibe Coding series · Part 1 of 7

Give it one K-POP track you love, and this music explorer finds up to 30 songs from around the world, **minus K-POP**. I put the most effort into making the results something users could trust. Then in December 2026, one external API went paid, and that trust was the first thing to break. This is a record of what I designed and where I got it wrong.

<dl class="td-role">
  <dt>Format</dt><dd><span>Solo side project</span><span>2026.02~</span></dd>
  <dt>Role</dt><dd><span>Planning</span><span>UX/UI design</span><span>Development with AI</span></dd>
  <dt>Stack</dt><dd><span>Static page (GitHub Pages)</span><span>Cloudflare Worker proxy</span><span>6 external music APIs</span></dd>
  <dt>Status</dt><dd><span>Search paused (2026.12)</span></dd>
</dl>

{% include figure.html src="/assets/images/digging/hero.jpg" alt="Results with NewJeans' Ditto as the seed. 30 tracks, 6 of 7 sources running, non-K-POP songs from Sabrina Carpenter, Ashanti, The Weeknd and others" caption="Results back when it worked. Enter Ditto and you got non-K-POP songs like Sabrina Carpenter, Ashanti and The Weeknd." width="narrow" iw=588 ih=904 %}

## Why I built it

Streaming recommendations give you "what people who played this song also played." So if you listen to K-POP, you get more K-POP. The more listening data piles up, the more accurate the recommendations get, and the narrower.

But what I liked about a song probably wasn't that it was K-POP. It was a certain texture. There must be songs in Norway or Brazil that share that texture, yet no platform takes you there. So I built a tool that **extracts only the musical DNA of a song you love and removes its original genre from the results**.

## Three ways to make recommendations trustworthy

Users can't verify a recommendation tool's output. You don't know whether 30 songs you've never heard actually match your taste until you listen. So rather than the results themselves, I focused on putting **clues on screen that help you judge whether to trust the results**.

### 1. Say what's happening while you wait

Producing one set of results takes dozens of calls across six external APIs. It takes anywhere from a few seconds to over ten. If all you see is a spinner, you can't tell whether it's stuck or working.

I first show the song you entered as a card, confirming "I understood this song correctly," and below it I narrate the search steps as they happen: `Finding similar tracks` → `Expanding genre map` → `Discovering similar vibes` → `Analyzing tracks`. Each line maps one-to-one to a step name in the actual code, so what the screen says never drifts from what the tool is actually doing.

{% include figure.html src="/assets/images/digging/loading.jpg" alt="Screen with the text Analyzing tracks... and a loading indicator below the Ditto seed card" caption="It confirms the seed song first, then tells you in words which step it's on." width="narrow" iw=1280 ih=900 %}

### 2. Define a good recommendation with a score

The easiest axis for a similarity score is popularity. But then songs you already know float to the top. So I gave the largest weight (23 points) to the **Digging Index**: plays divided by listeners, in other words *how many times each person came back to it*, plus a rarity bonus. A song that 10,000 people played twenty times each ranks above one that a million people played once.

The other principle was **not penalizing songs for missing data**. The more obscure a song, the more likely it lacks BPM or audio data. If you score missing fields as zero, songs rank higher because their metadata is tidy, not because the music is good. So I dropped missing fields from the calculation and rescaled the remaining weights to a 100-point basis.

<figure class="wide-figure ds-demo">
  <iframe src="{{ '/assets/work/digging/score.html' | relative_url }}" title="Score comparison between scoring missing fields as zero and proportional renormalization" loading="lazy" style="width:100%;height:520px;border:0;display:block"></iframe>
  <figcaption>Try switching to "missing field = 0 points." Lesser-known songs get pushed down just for lacking data. The weights are the actual values from the code; the per-field scores are illustrative examples.</figcaption>
</figure>

### 3. Don't hide failures

Because the tool relies entirely on other people's APIs, one of its seven sources is almost always down. Results come out anyway, so I could have let it slide. Instead I put `6/7 sources` above the results. The same 30 songs carry different weight depending on whether they came from seven sources or four, and **the one who knows that difference is the tool, not the user**.

I also added like and skip buttons to each result, so your taste is reflected from your second visit with no sign-up (stored in the browser, with a 7-day half-life). For saving Spotify playlists, the browser authenticates directly with Spotify without going through my server, so I never touch users' account tokens.

## December 2026: the filter that quietly broke

While putting my portfolio together, I tried Ditto again after a long time. All 15 results were **K-POP**. TWICE, LE SSERAFIM, Red Velvet, aespa, ILLIT. Above them, `3/7 sources` sat quietly on the screen.

{% include figure.html src="/assets/images/digging/flood.jpg" alt="Screen where all 15 Ditto results are K-POP, including TWICE, LE SSERAFIM, Red Velvet, aespa, ILLIT, FIFTY FIFTY, BLACKPINK and IVE, with only 3/7 sources shown at the top right" caption="Results in December 2026. The source count dropped, but there was no warning anywhere that K-POP had slipped in." width="narrow" iw=1280 ih=1400 %}

The cause was Last.fm. The Last.fm API now responds only with a paid (Pro) subscription. And in this tool, Last.fm wasn't just one of seven sources.

- I was building the **K-POP blocklist** from Last.fm's top artists for the tag. I'd written it to fall back to an empty list on failure, so every K-POP group without a Korean-script name got through.
- The **clues for crossing genres**, a track's tags (textures like dance pop, synthpop, r&b), also came from Last.fm. In the free alternatives, MusicBrainz and ListenBrainz, Ditto had only one tag: 'k-pop'.

The failure indicator I designed only counted "how many sources are alive." It said nothing about **whether the mechanism that keeps the tool's promise was alive**. Losing one source and losing the K-POP filter were not failures of equal weight, but on screen both ended as one dot going dark.

<figure class="wide-figure ds-demo">
  <iframe src="{{ '/assets/work/digging/failure.html' | relative_url }}" title="Comparison of result screens from the original and the revised design when sources go down" loading="lazy" style="width:100%;height:560px;border:0;display:block"></iframe>
  <figcaption>Click "Last.fm goes paid." The original design just shrinks the source count and returns results full of K-POP. The revised design keeps the filter and returns no results.</figcaption>
</figure>

### What I fixed, and what I stopped

First, I decoupled the filter from Last.fm. I collected about 520 main artists from Apple Music's K-Pop genre charts and stored them on the site, and turned Last.fm into a supplement that adds to the list only when it responds. On the results screen I now show the filter status separately (`K-POP filter on · 524 artists blocked`), and show a warning if the filter can't be built.

Then Ditto's results dropped to **0 songs**. Once K-POP was filtered out, there were no clues for crossing genres, so nothing was left. ListenBrainz could replace play and listener counts, but nothing could replace the tags that describe a song's texture.

I had three options: pay for Last.fm, rebuild the algorithm on different data, or stop. I decided a stopped tool is better than one that shows wrong results, so I **paused search** and wrote the reason on the tool's screen.

{% include figure.html src="/assets/images/digging/paused.jpg" alt="Digging Club screen with a maintenance notice above the input, and the input and Dig button disabled" caption="The tool today. Instead of wrong results, it shows why it stopped." width="narrow" iw=1280 ih=520 %}

## What AI did / what I did

**What AI did well.** TF-IDF tag similarity, harmonic BPM matching, seven external API clients, cache design, and the proportional renormalization. Once the spec was set, the output was exact. It was also fast at narrowing down this outage: calling the proxy directly to confirm error 33, then checking Ditto's tags in each alternative source, all in a few minutes.

**What I couldn't hand off.** The scoring table and the hierarchy of failures. Numbers like 23 points for Digging Index and 22 for Vibe Match have no right answer, and changing a definition changes the results wholesale. Likewise, "which failures can be flagged and passed over, and which must stop the tool" had to be worked backward from the promise the tool makes to users. At first I didn't make that distinction, and that was the real cause of this outage.

## Retrospective

### Failures have ranks

The source indicator was good design, but treating every failure as the same single dot was wrong. If I built it again, I'd single out the mechanisms that keep the tool's promise (here, "no K-POP") and design them so that when they fail, **the tool returns no results**. Less important sources would still be flagged and passed over, as they are now.

### A house built on someone else's data

I had leaned one core signal entirely on one company's free API. I thought splitting into seven sources would offset bias, but three of them shared the same root: Last.fm. I should have counted **how many roots there were**, not how many branches.

### What still held up

- **Proportional renormalization.** Keeping data availability out of the ranking contributed the most to recommendation quality.
- **The proxy boundary.** My keys behind the Worker, user tokens directly from the browser. The lines are clear even without a server.
- **A screen that stops.** Writing down the reason and stopping, instead of returning wrong results, was the most honest answer the tool could give users this time.

To turn it back on, I'd need to subscribe to Last.fm or find other data that describes a song's texture. When I do, I plan to turn it on with a structure that stops when the filter dies already in place.

---

<details markdown="1">
<summary><b>Technical details</b> — stack · scoring · architecture · algorithm flow</summary>

## Tech stack

| Item | Choice | Reason |
| --- | --- | --- |
| Frontend | Jekyll (GitHub Pages) + vanilla JS | Single-page inline script, no framework |
| UI | Terminal style (Pretendard, scanline) | Same feel as the main blog |
| Proxy | Cloudflare Worker (`kpop-digging-proxy`) | API key protection + CORS + cache |
| Cache | Worker Cache + KV | Search 7 days / tracks 30 days |
| Auth | Spotify PKCE (direct from browser) | Server never stores user tokens |
| Preview | iTunes (JSONP) → Deezer fallback | iTunes URLs don't expire |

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

### Stage 1 — Core (85 points)

| Factor | Points | Description |
| --- | --- | --- |
| Digging Index | 23 | Listening depth (plays/listeners) + rarity |
| Vibe Match | 22 | TF-IDF weighted tag similarity |
| Multi-Source Confidence | 12 | Cross-validation across sources |
| Listener Behavior | 10 | Last.fm listening patterns |
| BPM Match | 10 | Harmonic tempo matching (half/double) |
| Cross-Platform | 8 | Presence across platforms |
| Feedback Bias | ±8 | Taste profile adjustment (7-day half-life) |

### Stage 2 — Deezer Track Features (+15 points)

| Feature | Weight | Description |
| --- | --- | --- |
| Gain | 50% | Loudness — energy proxy |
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

1. **Artist blocklist** — a list stored on the site (based on main artists from Apple Music's K-Pop charts, about 520) + Last.fm's top artists for the k-pop / kpop / korean pop tags (only when it responds)
2. **Hangul detection** — excluded if the artist name contains `가-힣` or `ㄱ-ㅎ`
3. **Tag filter** — excluded if the track's tags contain K-POP-related keywords

## Architecture

```
[Browser]  digging.html · inline JS
     │
     ├─▶ [Cloudflare Worker]  key protection · CORS · cache
     │        └─▶ Spotify / Last.fm / Deezer / MusicBrainz / ListenBrainz
     │
     ├─▶ [iTunes API]   direct JSONP — metadata + preview
     │
     └─▶ [Spotify Auth] direct PKCE — playlist creation
```

## Algorithm flow

```
Spotify / Apple Music Track URL
   │
   ▼
[1] Seed analysis      metadata · track/artist tags · similar tracks · MBID
   │
   ▼
[1.5] Tag expansion    remove ~40 non-musical tags → up to +6 via tag.getSimilar
   │
   ▼
[1.6] Parallel fetch   build K-POP blocklist, then call sources A·C·D·E·F + BPM at once
   │
   ▼
[2] Candidate pruning  pre-score to top 80 → look up plays · listeners · tags · BPM
   │
   ▼
[3] Stage 1 (85)       TF-IDF corpus · Digging Index Vibe decay · taste bias
   │
   ▼
[3.5] Stage 2 (+15)    batched Deezer /track calls (KV cache) · gain/BPM/duration
   │
   ▼
[4] Diversity filter   1 track per artist · dedupe by normalized title · max 30 tracks
   │
   ▼
[Result]               recommendations + source confidence (●●●○●●● 6/7)
```

## Limitations

- **Search paused since December 2026.** Once the Last.fm API began requiring a Pro subscription (error 33), all Last.fm-based sources and tags were cut off. The K-POP blocklist moved to a list stored on the site (`/assets/data/kpop-artists.json`)

- Previews are 30 seconds and unavailable in some countries
- Last.fm tags are user-entered, so they're noisy
- Apple Music is supported for input (metadata lookup) only. Playlist creation is Spotify only
- The taste profile is stored in localStorage, so it doesn't sync across devices
- When Track Features hits a rate limit, an `(audio features limited)` label is shown

</details>

<script>
addEventListener('message', e => {
  const h = e.data && e.data.dsHeight;
  if (h) document.querySelectorAll('.ds-demo iframe').forEach(f => { if (f.contentWindow === e.source) f.style.height = h + 'px'; });
});
</script>
