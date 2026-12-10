---
title: K-POP을 빼고 추천하는 음악 탐색기, 그리고 조용히 무너진 필터
date: 2026-02-19
layout: post
series_tag: with LLM
permalink: /blog/digging/
card_title: "K-POP Digging Club"
cover: /assets/ai-covers/digging.png
cover_alt: 뉴진스 Ditto에서 찾은 해외 음악 두 곡이 보이는 검색 결과
order: 15
kind: lab
card_year: "2026"
description: 좋아하는 K-POP 한 곡을 넣으면 K-POP을 뺀 전 세계 곡을 찾아 주는 사이드 프로젝트입니다. 추천을 믿게 만드는 장치를 설계했지만, 외부 API가 유료로 바뀌자 가장 중요한 필터가 소리 없이 무너졌습니다.
tags: ["사이드 프로젝트"]
panel: sand
---

> 바이브 코딩 시리즈 · 7편 중 1편

좋아하는 K-POP 트랙 하나를 넣으면, **K-POP을 뺀** 전 세계 곡을 최대 30곡 찾아 주는 음악 탐색 도구입니다. 추천 결과를 사용자가 믿을 수 있게 만드는 데 가장 공을 들였는데, 2026년 12월 외부 API 하나가 유료로 바뀌자 바로 그 신뢰가 가장 먼저 무너졌습니다. 이 글은 무엇을 설계했고, 어디서 틀렸는지에 대한 기록입니다.

<dl class="td-role">
  <dt>형태</dt><dd><span>1인 사이드 프로젝트</span><span>2026.02~</span></dd>
  <dt>역할</dt><dd><span>기획</span><span>UX·UI 디자인</span><span>AI와 함께 개발</span></dd>
  <dt>구성</dt><dd><span>정적 페이지(GitHub Pages)</span><span>Cloudflare Worker 프록시</span><span>외부 음악 API 6종</span></dd>
  <dt>상태</dt><dd><span>탐색 일시 중단 (2026.12)</span></dd>
</dl>

{% include figure.html src="/assets/images/digging/hero.jpg" alt="NewJeans Ditto를 시드로 넣은 결과. 30곡, 7개 소스 중 6개 가동, Sabrina Carpenter·Ashanti·The Weeknd 등 K-POP이 아닌 곡들" caption="잘 동작하던 때의 결과. Ditto를 넣으면 Sabrina Carpenter, Ashanti, The Weeknd처럼 K-POP이 아닌 곡이 나왔습니다." width="narrow" iw=588 ih=904 %}

## 왜 만들었나

스트리밍 서비스의 추천은 "이 곡을 들은 사람이 또 들은 곡"을 줍니다. 그래서 K-POP을 들으면 K-POP이 더 옵니다. 청취 데이터가 쌓일수록 추천은 정확해지지만 동시에 좁아집니다.

그런데 내가 그 곡에서 좋아한 건 "K-POP이라서"가 아니라 특정한 질감이었을 겁니다. 그 질감을 공유하는 곡이 노르웨이나 브라질에도 분명히 있을 텐데, 어떤 플랫폼도 거기까지 데려다주지 않습니다. 그래서 **좋아하는 곡의 음악적 DNA만 뽑아내고, 원래 장르는 결과에서 빼는** 도구를 만들었습니다.

## 추천을 믿게 만드는 세 가지 장치

추천 도구의 결과는 사용자가 검증할 수 없습니다. 처음 듣는 곡 30개가 정말 내 취향과 닮았는지는 들어 보기 전엔 모릅니다. 그래서 결과 자체보다 **결과를 믿어도 되는지 판단할 단서**를 화면에 두는 데 집중했습니다.

### 1. 기다리는 동안 무엇을 하는지 말하기

결과 하나를 내는 데 외부 API 여섯 곳과 수십 번의 호출이 오갑니다. 몇 초에서 십몇 초가 걸리는데, 그동안 스피너만 돌면 사용자는 멈춘 건지 일하는 건지 알 수 없습니다.

입력한 곡을 먼저 카드로 보여 줘서 "이 곡을 제대로 알아들었다"는 확인부터 주고, 그 아래에서 탐색 단계를 그대로 중계했습니다. `Finding similar tracks` → `Expanding genre map` → `Discovering similar vibes` → `Analyzing tracks`. 각 문장은 실제 코드의 단계 이름과 일대일로 맞춰, 화면의 말이 실제로 하는 일과 어긋나지 않게 했습니다.

{% include figure.html src="/assets/images/digging/loading.jpg" alt="Ditto 시드 카드 아래에 Analyzing tracks... 문구와 로딩 표시가 있는 화면" caption="시드 곡을 먼저 확인시키고, 지금 어느 단계인지 문장으로 알려 줍니다." width="narrow" iw=1280 ih=900 %}

### 2. 좋은 추천이 무엇인지 점수로 정의하기

유사도 점수에서 가장 쉬운 축은 인기도입니다. 그러면 이미 아는 곡이 위로 올라옵니다. 그래서 가장 큰 배점(23점)을 **Digging Index**에 줬습니다. 재생 수를 청취자 수로 나눈 값, 즉 *한 사람이 몇 번이나 다시 들었는가*에 희소성 보너스를 얹은 지표입니다. 100만 명이 한 번씩 들은 곡보다 1만 명이 스무 번씩 들은 곡이 위로 옵니다.

또 하나는 **데이터가 없는 곡을 벌하지 않는 것**이었습니다. 무명 곡일수록 BPM이나 오디오 정보가 없는데, 없는 항목을 0점으로 치면 음악이 좋아서가 아니라 메타데이터가 정리돼 있어서 순위가 오릅니다. 그래서 빠진 항목은 계산에서 빼고, 남은 배점을 100점 기준으로 다시 맞췄습니다.

<figure class="wide-figure ds-demo">
  <iframe src="{{ '/assets/work/digging/score.html' | relative_url }}" title="빈 항목을 0점으로 칠 때와 비례 재정규화할 때의 점수 비교" loading="lazy" style="width:100%;height:520px;border:0;display:block"></iframe>
  <figcaption>‘빈 항목 = 0점’으로 바꿔 보세요. 덜 알려진 곡이 데이터가 없다는 이유만으로 밀려납니다. 배점은 실제 코드의 값이고, 항목별 달성률은 설명용 예시입니다.</figcaption>
</figure>

### 3. 실패를 숨기지 않기

남의 API에만 기대는 도구라 일곱 갈래 소스 중 하나쯤은 늘 죽어 있습니다. 결과는 어차피 나오니 조용히 넘어갈 수도 있었지만, 결과 위에 `6/7 sources`를 띄웠습니다. 같은 30곡이라도 일곱 갈래에서 뽑은 것과 네 갈래에서 뽑은 것은 신뢰도가 다르고, **그 차이를 아는 쪽은 도구지 사용자가 아니기** 때문입니다.

이 밖에 결과마다 좋아요·건너뛰기 버튼을 두어, 가입 없이도 두 번째 방문부터 취향이 반영되게 했습니다(브라우저에 저장, 7일 반감기). Spotify 플레이리스트 저장은 내 서버를 거치지 않고 브라우저가 Spotify와 직접 인증하게 해서, 사용자의 계정 토큰을 제가 만질 일이 없게 했습니다.

## 2026년 12월, 조용히 무너진 필터

포트폴리오를 정리하며 오랜만에 Ditto를 다시 넣어 봤습니다. 결과 15곡이 **전부 K-POP**이었습니다. TWICE, LE SSERAFIM, Red Velvet, aespa, ILLIT. 화면 위에는 `3/7 sources`만 조용히 떠 있었습니다.

{% include figure.html src="/assets/images/digging/flood.jpg" alt="Ditto 결과 15곡이 TWICE, LE SSERAFIM, Red Velvet, aespa, ILLIT, FIFTY FIFTY, BLACKPINK, IVE 등 모두 K-POP이고, 오른쪽 위에 3/7 sources라고만 표시된 화면" caption="2026년 12월의 결과. 소스 표시는 줄었지만, K-POP이 섞였다는 경고는 어디에도 없었습니다." width="narrow" iw=1280 ih=1400 %}

원인은 Last.fm이었습니다. Last.fm API가 이제 유료(Pro) 구독이 있어야만 응답합니다. 그런데 이 도구에서 Last.fm은 소스 일곱 개 중 하나가 아니었습니다.

- **K-POP 차단 목록**을 Last.fm 태그 상위 아티스트로 만들고 있었습니다. 실패하면 빈 목록으로 넘어가게 짜 두었기 때문에, 한글 이름이 아닌 K-POP 그룹이 전부 통과했습니다.
- **장르를 넘어가는 단서**인 곡의 태그(dance pop, synthpop, r&b 같은 질감)도 Last.fm에서 왔습니다. 대체 무료 소스인 MusicBrainz와 ListenBrainz에는 Ditto의 태그가 'k-pop' 하나뿐이었습니다.

제가 설계한 실패 표시는 "소스가 몇 개 살아 있는가"를 셀 뿐, **도구의 약속을 지키는 장치가 살아 있는가**는 말하지 않았습니다. 소스 하나가 죽는 것과 K-POP 필터가 죽는 것은 같은 무게의 실패가 아니었는데, 화면에서는 둘 다 점 하나가 꺼지는 것으로 끝났습니다.

<figure class="wide-figure ds-demo">
  <iframe src="{{ '/assets/work/digging/failure.html' | relative_url }}" title="소스가 꺼질 때 처음 설계와 고친 설계의 결과 화면 비교" loading="lazy" style="width:100%;height:560px;border:0;display:block"></iframe>
  <figcaption>‘Last.fm 유료화’를 눌러 보세요. 처음 설계는 소스 표시만 줄인 채 K-POP으로 가득한 결과를 내고, 고친 설계는 필터를 지키고 결과를 내지 않습니다.</figcaption>
</figure>

### 고친 것, 그리고 멈춘 것

먼저 필터를 Last.fm에서 떼어 냈습니다. Apple Music의 K-Pop 장르 차트에서 메인 아티스트 약 520명을 모아 사이트에 저장하고, Last.fm은 응답할 때만 보태는 보조로 돌렸습니다. 결과 화면에는 필터 상태(`K-POP filter on · 524 artists blocked`)를 따로 적고, 필터를 만들지 못하면 경고를 띄우게 했습니다.

그러자 Ditto의 결과가 **0곡**이 됐습니다. K-POP을 걸러 내고 나니, 장르를 넘어갈 단서가 없어 남는 곡이 없었습니다. ListenBrainz로 재생 수와 청취자 수는 대체할 수 있었지만, 곡의 질감을 말해 주는 태그는 대체할 곳이 없었습니다.

선택지는 셋이었습니다. Last.fm을 유료로 구독하거나, 다른 데이터로 알고리즘을 새로 짜거나, 멈추거나. 틀린 결과를 보여 주는 도구보다 멈춘 도구가 낫다고 판단해 **탐색을 일시 중단**하고, 도구 화면에 이유를 적어 두었습니다.

{% include figure.html src="/assets/images/digging/paused.jpg" alt="Digging Club 입력창 위에 maintenance 안내가 있고 입력창과 Dig 버튼이 비활성화된 화면" caption="지금의 도구 화면. 틀린 결과 대신, 왜 멈췄는지를 보여 줍니다." width="narrow" iw=1280 ih=520 %}

## AI가 한 것 / 내가 한 것

**AI가 잘한 것.** TF-IDF 태그 유사도, 하모닉 BPM 매칭, 일곱 개 외부 API 클라이언트, 캐시 설계, 비례 재정규화 구현. 명세가 서면 정확히 나왔습니다. 이번 장애도 원인을 좁히는 데는 빨랐습니다. 프록시를 직접 호출해 error 33을 확인하고, 대체 소스마다 Ditto의 태그를 조회해 보는 일까지 몇 분 만에 끝났습니다.

**넘길 수 없었던 것.** 배점표와 실패의 위계입니다. Digging Index 23점, Vibe Match 22점 같은 숫자에는 정답이 없고, 정의를 바꾸면 결과가 통째로 바뀝니다. 마찬가지로 "어떤 실패는 알리고 넘어가도 되고, 어떤 실패는 멈춰야 하는가"도 도구가 사용자에게 한 약속에서 거꾸로 정해야 하는 일이었습니다. 처음엔 그 구분을 하지 않았고, 그게 이번 장애의 진짜 원인이었습니다.

## 회고

### 실패에도 급이 있다

소스 표시는 좋은 설계였지만, 모든 실패를 같은 점 하나로 다룬 건 틀렸습니다. 다시 만든다면 도구의 약속(이 도구에서는 "K-POP이 없다")을 지키는 장치를 따로 골라, 그것이 실패하면 **결과를 내지 않는 쪽**으로 설계하겠습니다. 덜 중요한 소스는 지금처럼 알리고 넘어가고요.

### 남의 데이터 위에 지은 집

핵심 신호 하나를 한 회사의 무료 API에 통째로 기대고 있었습니다. 일곱 갈래로 나눠 편향을 상쇄한다고 생각했지만, 그중 세 갈래의 뿌리가 같은 Last.fm이었습니다. 갈래 수가 아니라 **뿌리가 몇 개인지**를 셌어야 했습니다.

### 그래도 남은 것

- **비례 재정규화.** 데이터 유무가 순위에 끼어들지 않게 한 것은 추천 품질에 가장 크게 기여했습니다.
- **프록시 경계.** 내 키는 Worker 뒤로, 사용자 토큰은 브라우저에서 직접. 서버 없이도 선이 분명합니다.
- **멈추는 화면.** 잘못된 결과를 내는 대신 이유를 적고 멈춘 것이, 이번에 도구가 사용자에게 줄 수 있는 가장 정직한 답이었습니다.

다시 켜려면 Last.fm을 구독하거나, 곡의 질감을 말해 주는 다른 데이터를 찾아야 합니다. 그때는 필터가 죽으면 멈추는 구조부터 갖춘 채로 켤 생각입니다.

---

<details markdown="1">
<summary><b>기술 상세</b> — 스택 · 스코어링 · 아키텍처 · 알고리즘 흐름</summary>

## 기술 스택

| 항목 | 선택 | 이유 |
| --- | --- | --- |
| 프론트 | Jekyll (GitHub Pages) + 순수 JS | 프레임워크 없이 단일 페이지 인라인 스크립트 |
| UI | 터미널 스타일 (Pretendard, scanline) | 블로그 본체와 같은 결 |
| 프록시 | Cloudflare Worker (`kpop-digging-proxy`) | API 키 보호 + CORS + 캐시 |
| 캐시 | Worker Cache + KV | 검색 7일 / 트랙 30일 |
| 인증 | Spotify PKCE (브라우저 직결) | 사용자 토큰을 서버가 보관하지 않음 |
| 프리뷰 | iTunes(JSONP) → Deezer 폴백 | iTunes는 URL 만료 없음 |

### 외부 API

| API | 용도 | 인증 |
| --- | --- | --- |
| Spotify Web API | 시드 트랙, 검색, 플레이리스트 | Client Credentials + PKCE |
| Last.fm | 유사 트랙, 태그, 태그 유사도 | API Key |
| Deezer | 태그 검색, 관련 아티스트, BPM, 프리뷰 | 공개 |
| iTunes Search | Apple Music 메타데이터, 프리뷰 | JSONP |
| MusicBrainz | 아티스트/녹음 MBID | User-Agent |
| ListenBrainz Labs | 세션 기반 유사 아티스트 | 공개 |

## 스코어링 (100점 만점)

### Stage 1 — 코어 (85점)

| 요소 | 배점 | 설명 |
| --- | --- | --- |
| Digging Index | 23 | 청취 깊이(재생/리스너) + 희소성 |
| Vibe Match | 22 | TF-IDF 가중 태그 유사도 |
| Multi-Source Confidence | 12 | 다중 소스 교차 검증 |
| Listener Behavior | 10 | Last.fm 청취 패턴 |
| BPM Match | 10 | 하모닉 템포 매칭 (half/double) |
| Cross-Platform | 8 | 플랫폼 간 존재 확인 |
| Feedback Bias | ±8 | 취향 프로필 보정 (7일 반감기) |

### Stage 2 — Deezer Track Features (+15점)

| 피처 | 가중치 | 설명 |
| --- | --- | --- |
| Gain | 50% | 라우드니스 — 에너지 프록시 |
| BPM | 30% | 정밀 BPM |
| Duration | 20% | 곡 길이 유사도 |

### 비례 재정규화

| 시나리오 | 이론적 최대 |
| --- | --- |
| 모든 데이터 있음 | 100 |
| BPM 없음 | 100 |
| Track Features 없음 | 100 |
| BPM + TF 없음 | 100 |

## K-POP 3단계 필터링

1. **아티스트 블록리스트** — 사이트에 저장한 목록(Apple Music K-Pop 차트의 메인 아티스트 기반, 약 520명) + Last.fm의 k-pop / kpop / korean pop 태그 상위 아티스트(응답할 때만)
2. **한글 감지** — 아티스트명에 `가-힣`, `ㄱ-ㅎ` 포함 시 제외
3. **태그 필터** — 곡 태그에 K-POP 관련 키워드 포함 시 제외

## 아키텍처

```
[Browser]  digging.html · 인라인 JS
     │
     ├─▶ [Cloudflare Worker]  키 보호 · CORS · 캐시
     │        └─▶ Spotify / Last.fm / Deezer / MusicBrainz / ListenBrainz
     │
     ├─▶ [iTunes API]   JSONP 직결 — 메타데이터 + 프리뷰
     │
     └─▶ [Spotify Auth] PKCE 직결 — 플레이리스트 생성
```

## 알고리즘 흐름

```
Spotify / Apple Music Track URL
   │
   ▼
[1] 시드 분석        메타데이터 · 트랙/아티스트 태그 · 유사 트랙 · MBID
   │
   ▼
[1.5] 태그 확장      비음악적 태그 ~40개 제거 → tag.getSimilar 로 최대 +6개
   │
   ▼
[1.6] 병렬 후보 수집  K-POP 블록리스트 구축 후 소스 A·C·D·E·F + BPM 동시 호출
   │
   ▼
[2] 후보 압축        사전 스코어링으로 상위 80곡 → 재생수·리스너·태그·BPM 조회
   │
   ▼
[3] Stage 1 (85)     TF-IDF 코퍼스 · Digging Index Vibe 감쇠 · 취향 바이어스
   │
   ▼
[3.5] Stage 2 (+15)  Deezer /track 배치 호출 (KV 캐시) · gain/BPM/duration
   │
   ▼
[4] 다양성 필터      아티스트당 1곡 · 제목 정규화 중복 제거 · 최대 30곡
   │
   ▼
[결과]               추천 목록 + 소스 신뢰도 (●●●○●●● 6/7)
```

## 제한사항

- **2026년 12월부터 탐색 일시 중단.** Last.fm API가 Pro 구독을 요구하면서(error 33) Last.fm 기반 소스와 태그가 모두 끊겼습니다. K-POP 차단 목록은 사이트에 저장한 목록(`/assets/data/kpop-artists.json`)으로 옮겼습니다

- 프리뷰는 30초. 일부 국가에서는 제공되지 않습니다
- Last.fm 태그는 사용자 입력이라 노이즈가 있습니다
- Apple Music은 입력(메타데이터 조회)만 지원. 플레이리스트 생성은 Spotify만
- 취향 프로필은 localStorage 저장이라 기기 간 동기화되지 않습니다
- Track Features가 레이트 리밋에 걸리면 `(audio features limited)` 표시가 붙습니다

</details>

<script>
addEventListener('message', e => {
  const h = e.data && e.data.dsHeight;
  if (h) document.querySelectorAll('.ds-demo iframe').forEach(f => { if (f.contentWindow === e.source) f.style.height = h + 'px'; });
});
</script>
