---
title: K-POP을 빼고 추천하는 음악 탐색기와 멈춘 필터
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
description: 좋아하는 K-POP 한 곡을 넣으면 K-POP을 뺀 전 세계 곡을 찾아 주는 사이드 프로젝트입니다. 외부 API가 유료로 바뀌면서 K-POP 필터가 경고 없이 꺼졌고, 지금은 탐색을 멈춰 두었습니다.
tags: ["사이드 프로젝트"]
panel: sand
---

> 바이브 코딩 시리즈 7편 중 1편

좋아하는 K-POP 트랙 하나를 넣으면 K-POP을 뺀 전 세계 곡을 최대 30곡 찾아 주는 음악 탐색 도구입니다. 사용자가 추천 결과를 믿을 수 있도록 화면에 근거를 보여 주는 데 시간을 많이 썼습니다. 2026년 12월 외부 API 하나가 유료로 바뀐 뒤 K-POP 필터가 경고 없이 꺼졌고, 지금은 탐색을 멈춰 두었습니다. 이 글은 무엇을 설계했고 어디가 잘못되었는지에 대한 기록입니다.

<dl class="td-role">
  <dt>형태</dt><dd><span>1인 사이드 프로젝트</span><span>2026.02~</span></dd>
  <dt>역할</dt><dd><span>기획</span><span>UX, UI 디자인</span><span>LLM과 함께 개발</span></dd>
  <dt>구성</dt><dd><span>정적 페이지(GitHub Pages)</span><span>Cloudflare Worker 프록시</span><span>외부 음악 API 6종</span></dd>
  <dt>상태</dt><dd><span>탐색 일시 중단 (2026.12)</span></dd>
</dl>

{% include figure.html src="/assets/images/digging/hero.jpg" alt="NewJeans Ditto를 시드로 넣은 결과. 30곡, 7개 소스 중 6개 가동, Sabrina Carpenter, Ashanti, The Weeknd 등 K-POP이 아닌 곡들" caption="정상적으로 동작하던 때의 결과입니다. Ditto를 넣으면 Sabrina Carpenter, Ashanti, The Weeknd처럼 K-POP이 아닌 곡이 나왔습니다." width="narrow" iw=588 ih=904 %}

## 만든 이유

스트리밍 서비스는 "이 곡을 들은 사람이 함께 들은 곡"을 추천합니다. 그래서 K-POP을 들으면 K-POP이 더 추천됩니다. 청취 데이터가 쌓일수록 추천은 정확해지지만 범위는 좁아집니다.

제가 어떤 곡을 좋아하는 이유는 장르보다 소리의 질감에 있는 경우가 많았습니다. 비슷한 질감의 곡은 다른 나라에도 있지만 스트리밍 추천으로는 찾기 어려웠습니다. 그래서 좋아하는 곡의 음악적 특징만 뽑고 원래 장르는 결과에서 빼는 도구를 만들었습니다.

## 추천을 믿을 수 있게 만든 장치

처음 듣는 곡 30개가 정말 내 취향과 비슷한지는 들어 보기 전에는 알 수 없습니다. 그래서 결과와 함께 결과를 믿어도 되는지 판단할 단서를 화면에 두었습니다.

### 기다리는 동안 진행 단계 보여 주기

결과 하나를 내려면 외부 API 여섯 곳을 수십 번 호출합니다. 몇 초에서 십몇 초가 걸리고, 그동안 스피너만 돌면 사용자는 멈춘 것인지 진행 중인지 알 수 없습니다.

입력한 곡을 먼저 카드로 보여 줘서 어떤 곡으로 검색하는지 확인하게 했습니다. 그 아래에는 `Finding similar tracks`, `Expanding genre map`, `Discovering similar vibes`, `Analyzing tracks` 순서로 탐색 단계를 표시합니다. 각 문장은 코드의 실제 단계 이름과 하나씩 맞췄습니다.

{% include figure.html src="/assets/images/digging/loading.jpg" alt="Ditto 시드 카드 아래에 Analyzing tracks... 문구와 로딩 표시가 있는 화면" caption="시드 곡을 먼저 보여 주고 지금 어느 단계인지 문장으로 알려 줍니다." width="narrow" iw=1280 ih=900 %}

### 좋은 추천의 기준을 점수로 정하기

유사도 점수를 인기도 중심으로 매기면 이미 아는 곡이 위로 올라옵니다. 그래서 가장 큰 배점(23점)을 Digging Index에 줬습니다. 재생 수를 청취자 수로 나눈 값, 즉 한 사람이 몇 번 다시 들었는지에 희소성 점수를 더한 지표입니다. 100만 명이 한 번씩 들은 곡보다 1만 명이 스무 번씩 들은 곡이 위로 옵니다.

데이터가 없는 곡이 불리하지 않게도 했습니다. 덜 알려진 곡일수록 BPM이나 오디오 정보가 없는 경우가 많습니다. 없는 항목을 0점으로 계산하면 메타데이터가 잘 정리된 곡이 순위에서 유리해집니다. 그래서 빠진 항목은 계산에서 빼고 남은 배점을 100점 기준으로 다시 맞췄습니다.

<figure class="wide-figure ds-demo">
  <iframe src="{{ '/assets/work/digging/score.html' | relative_url }}" title="빈 항목을 0점으로 칠 때와 비례 재정규화할 때의 점수 비교" loading="lazy" style="width:100%;height:520px;border:0;display:block"></iframe>
  <figcaption>‘빈 항목 = 0점’으로 바꿔 보세요. 덜 알려진 곡이 데이터가 없다는 이유로 아래로 내려갑니다. 배점은 실제 코드의 값이고, 항목별 달성률은 설명용 예시입니다.</figcaption>
</figure>

### 실패한 소스를 표시하기

외부 API에만 의존하는 도구라 일곱 개 소스 중 하나는 응답하지 않는 경우가 자주 있습니다. 결과는 나오니 표시하지 않을 수도 있었지만 결과 위에 `6/7 sources`를 띄웠습니다. 같은 30곡이라도 일곱 개 소스에서 뽑은 결과와 네 개 소스에서 뽑은 결과는 신뢰도가 다르고, 사용자는 화면에 표시하지 않으면 그 차이를 알 수 없습니다.

결과마다 좋아요와 건너뛰기 버튼도 두었습니다. 가입하지 않아도 두 번째 방문부터 취향이 반영됩니다(브라우저에 저장, 7일 반감기). Spotify 플레이리스트 저장은 제 서버를 거치지 않고 브라우저가 Spotify와 직접 인증합니다. 사용자의 계정 토큰은 서버에 저장하지 않습니다.

## 2026년 12월에 확인한 문제

포트폴리오를 정리하면서 Ditto를 다시 넣어 봤습니다. 결과 15곡이 모두 K-POP이었습니다. TWICE, LE SSERAFIM, Red Velvet, aespa, ILLIT이 나왔고, 화면 위에는 `3/7 sources`만 표시되어 있었습니다.

{% include figure.html src="/assets/images/digging/flood.jpg" alt="Ditto 결과 15곡이 TWICE, LE SSERAFIM, Red Velvet, aespa, ILLIT, FIFTY FIFTY, BLACKPINK, IVE 등 모두 K-POP이고, 오른쪽 위에 3/7 sources라고만 표시된 화면" caption="2026년 12월의 결과입니다. 소스 표시는 줄었지만 K-POP이 섞였다는 경고는 없었습니다." width="narrow" iw=1280 ih=1400 %}

원인은 Last.fm이었습니다. Last.fm API가 유료(Pro) 구독이 있어야 응답하도록 바뀌었습니다. 이 도구에서 Last.fm은 일곱 개 소스 중 하나 이상의 역할을 하고 있었습니다.

- K-POP 차단 목록을 Last.fm 태그 상위 아티스트로 만들고 있었습니다. 호출이 실패하면 빈 목록으로 넘어가게 짜 두었기 때문에 한글 이름이 없는 K-POP 그룹이 모두 통과했습니다.
- 장르를 넘어가는 데 쓰는 곡의 태그(dance pop, synthpop, r&b 등)도 Last.fm에서 가져왔습니다. 무료 대체 소스인 MusicBrainz와 ListenBrainz에는 Ditto의 태그가 'k-pop' 하나뿐이었습니다.

제가 만든 실패 표시는 응답한 소스의 개수만 셌습니다. K-POP 필터가 작동하는지는 표시하지 않았습니다. 소스 하나가 실패하는 것과 K-POP 필터가 꺼지는 것은 결과에 미치는 영향이 전혀 다릅니다. 하지만 화면에서는 둘 다 점 하나가 꺼지는 것으로 표시되었습니다.

<figure class="wide-figure ds-demo">
  <iframe src="{{ '/assets/work/digging/failure.html' | relative_url }}" title="소스가 꺼질 때 처음 설계와 고친 설계의 결과 화면 비교" loading="lazy" style="width:100%;height:560px;border:0;display:block"></iframe>
  <figcaption>‘Last.fm 유료화’를 눌러 보세요. 처음 설계는 소스 표시만 줄인 채 K-POP으로 가득한 결과를 내고, 고친 설계는 필터를 지키고 결과를 내지 않습니다.</figcaption>
</figure>

## 고친 것과 멈춘 것

먼저 필터가 Last.fm에 의존하지 않게 바꿨습니다. Apple Music의 K-Pop 장르 차트에서 메인 아티스트 약 520명을 모아 사이트에 저장하고, Last.fm은 응답할 때만 목록에 더하도록 했습니다. 결과 화면에는 필터 상태(`K-POP filter on · 524 artists blocked`)를 따로 표시하고, 필터를 만들지 못하면 경고를 띄우게 했습니다.

그러자 Ditto의 결과가 0곡이 되었습니다. K-POP을 걸러 내고 나면 장르를 넘어갈 태그가 없어서 남는 곡이 없었습니다. 재생 수와 청취자 수는 ListenBrainz로 대체할 수 있었지만 곡의 질감을 나타내는 태그는 대체할 소스가 없었습니다.

방법은 세 가지였습니다. Last.fm을 유료로 구독하는 것, 다른 데이터로 알고리즘을 새로 짜는 것, 탐색을 멈추는 것입니다. 틀린 결과를 보여 주는 것보다 멈추는 것이 낫다고 판단해 탐색을 일시 중단하고 도구 화면에 이유를 적었습니다.

{% include figure.html src="/assets/images/digging/paused.jpg" alt="Digging Club 입력창 위에 maintenance 안내가 있고 입력창과 Dig 버튼이 비활성화된 화면" caption="지금의 도구 화면입니다. 결과 대신 멈춘 이유를 보여 줍니다." width="narrow" iw=1280 ih=520 %}

## LLM과 나눈 일

TF-IDF 태그 유사도, 하모닉 BPM 매칭, 외부 API 클라이언트 일곱 개, 캐시 설계, 비례 재정규화는 LLM이 구현했습니다. 이번 장애에서도 프록시를 직접 호출해 error 33을 확인하고 대체 소스마다 Ditto의 태그를 조회하는 일을 몇 분 안에 끝냈습니다.

배점과 실패의 우선순위는 제가 정했습니다. Digging Index 23점, Vibe Match 22점 같은 숫자에는 정답이 없고, 기준을 바꾸면 결과가 크게 바뀝니다. 어떤 실패는 알리고 넘어가고 어떤 실패에서는 멈춰야 하는지도 도구가 지켜야 할 조건에서 출발해 정해야 했습니다. 처음에는 이 구분을 하지 않았고, 그것이 이번 문제의 원인이었습니다.

## 다시 만든다면

소스 표시는 필요한 기능이었지만 모든 실패를 같은 방식으로 표시한 것은 잘못이었습니다. 다시 만든다면 이 도구의 조건인 "결과에 K-POP이 없다"를 지키는 장치를 따로 구분하고, 그 장치가 실패하면 결과를 내지 않게 하겠습니다. 다른 소스의 실패는 지금처럼 표시하고 넘어갑니다.

소스를 일곱 개로 나눠 한쪽으로 치우치지 않게 했다고 생각했지만, 그중 세 개가 Last.fm 데이터를 쓰고 있었습니다. 소스 개수보다 데이터 출처가 몇 곳인지를 확인했어야 했습니다.

다시 켜려면 Last.fm을 구독하거나 곡의 질감을 알려 주는 다른 데이터를 찾아야 합니다. 그때는 필터가 실패하면 탐색을 멈추는 구조를 먼저 넣고 켤 계획입니다.

---

<details markdown="1">
<summary>기술 상세: 스택, 스코어링, 아키텍처, 알고리즘 흐름</summary>

## 기술 스택

| 항목 | 선택 | 이유 |
| --- | --- | --- |
| 프론트 | Jekyll (GitHub Pages) + 순수 JS | 프레임워크 없이 단일 페이지 인라인 스크립트 |
| UI | 터미널 스타일 (Pretendard, scanline) | 블로그 본체와 같은 결 |
| 프록시 | Cloudflare Worker (`kpop-digging-proxy`) | API 키 보호, CORS, 캐시 |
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

### Stage 1: 코어 (85점)

| 요소 | 배점 | 설명 |
| --- | --- | --- |
| Digging Index | 23 | 청취 깊이(재생/리스너) + 희소성 |
| Vibe Match | 22 | TF-IDF 가중 태그 유사도 |
| Multi-Source Confidence | 12 | 다중 소스 교차 검증 |
| Listener Behavior | 10 | Last.fm 청취 패턴 |
| BPM Match | 10 | 하모닉 템포 매칭 (half/double) |
| Cross-Platform | 8 | 플랫폼 간 존재 확인 |
| Feedback Bias | ±8 | 취향 프로필 보정 (7일 반감기) |

### Stage 2: Deezer Track Features (+15점)

| 피처 | 가중치 | 설명 |
| --- | --- | --- |
| Gain | 50% | 라우드니스(에너지 프록시) |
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

1. 아티스트 블록리스트: 사이트에 저장한 목록(Apple Music K-Pop 차트의 메인 아티스트 기반, 약 520명)과 Last.fm의 k-pop, kpop, korean pop 태그 상위 아티스트(응답할 때만)
2. 한글 감지: 아티스트명에 `가-힣`, `ㄱ-ㅎ` 포함 시 제외
3. 태그 필터: 곡 태그에 K-POP 관련 키워드 포함 시 제외

## 아키텍처

```
[Browser]  digging.html, 인라인 JS
     │
     ├─▶ [Cloudflare Worker]  키 보호, CORS, 캐시
     │        └─▶ Spotify / Last.fm / Deezer / MusicBrainz / ListenBrainz
     │
     ├─▶ [iTunes API]   JSONP 직결, 메타데이터와 프리뷰
     │
     └─▶ [Spotify Auth] PKCE 직결, 플레이리스트 생성
```

## 알고리즘 흐름

```
Spotify / Apple Music Track URL
   │
   ▼
[1] 시드 분석        메타데이터, 트랙/아티스트 태그, 유사 트랙, MBID
   │
   ▼
[1.5] 태그 확장      비음악적 태그 ~40개 제거 → tag.getSimilar 로 최대 +6개
   │
   ▼
[1.6] 병렬 후보 수집  K-POP 블록리스트 구축 후 소스 A, C, D, E, F와 BPM 동시 호출
   │
   ▼
[2] 후보 압축        사전 스코어링으로 상위 80곡 → 재생수, 리스너, 태그, BPM 조회
   │
   ▼
[3] Stage 1 (85)     TF-IDF 코퍼스, Digging Index Vibe 감쇠, 취향 바이어스
   │
   ▼
[3.5] Stage 2 (+15)  Deezer /track 배치 호출(KV 캐시), gain/BPM/duration
   │
   ▼
[4] 다양성 필터      아티스트당 1곡, 제목 정규화 중복 제거, 최대 30곡
   │
   ▼
[결과]               추천 목록 + 소스 신뢰도 (●●●○●●● 6/7)
```

## 제한사항

- 2026년 12월부터 탐색을 일시 중단했습니다. Last.fm API가 Pro 구독을 요구하면서(error 33) Last.fm 기반 소스와 태그가 모두 끊겼습니다. K-POP 차단 목록은 사이트에 저장한 목록(`/assets/data/kpop-artists.json`)으로 옮겼습니다.

- 프리뷰는 30초이고 일부 국가에서는 제공되지 않습니다
- Last.fm 태그는 사용자 입력이라 노이즈가 있습니다
- Apple Music은 입력(메타데이터 조회)만 지원하고 플레이리스트 생성은 Spotify만 지원합니다
- 취향 프로필은 localStorage 저장이라 기기 간 동기화되지 않습니다
- Track Features가 레이트 리밋에 걸리면 `(audio features limited)` 표시가 붙습니다

</details>

<script>
addEventListener('message', e => {
  const h = e.data && e.data.dsHeight;
  if (h) document.querySelectorAll('.ds-demo iframe').forEach(f => { if (f.contentWindow === e.source) f.style.height = h + 'px'; });
});
</script>
