---
title: "K-POP Digging Club"
date: 2026-02-19
layout: post
series_tag: with LLM
card_title: "K-POP Digging Club"
cover: /assets/ai-covers/digging.png
cover_alt: NewJeansの「Ditto」から見つけた海外の曲2曲が表示された検索結果
order: 15
kind: lab
card_year: "2026"
description: 好きなK-POPを1曲入れると、K-POPを除いた世界中の曲を探してくれるサイドプロジェクトです。外部APIが有料化されてK-POPフィルターが警告なしにオフになり、今は探索を止めています。
tags: ["サイドプロジェクト"]
panel: sand
lang: ja
ref: digging
permalink: /ja/blog/digging/
---
{% include ai-notice.html %}

> バイブコーディングシリーズ 全7回中の第1回

好きなK-POPのトラックを1曲入れると、K-POPを除いた世界中の曲を最大30曲探してくれる音楽探索ツールです。ユーザーがおすすめの結果を信頼できるように、画面に根拠を見せることに多くの時間を使いました。2026年12月に外部APIのひとつが有料化されたあと、K-POPフィルターが警告なしにオフになり、今は探索を止めています。この記事は、何を設計し、どこが間違っていたのかの記録です。

<dl class="td-role">
  <dt>形態</dt><dd><span>個人のサイドプロジェクト</span><span>2026.02~</span></dd>
  <dt>役割</dt><dd><span>企画</span><span>UXとUIのデザイン</span><span>LLMと一緒に開発</span></dd>
  <dt>構成</dt><dd><span>静的ページ（GitHub Pages）</span><span>Cloudflare Workerプロキシ</span><span>外部音楽API 6種</span></dd>
  <dt>状態</dt><dd><span>探索を一時停止中（2026.12）</span></dd>
</dl>

{% include figure.html src="/assets/images/digging/hero.jpg" alt="NewJeansの「Ditto」をシードにした結果。30曲、7つのソースのうち6つが稼働中。Sabrina Carpenter、Ashanti、The WeekndなどK-POPではない曲" caption="正常に動いていたときの結果です。Dittoを入れると、Sabrina Carpenter、Ashanti、The WeekndのようにK-POPではない曲が出てきました。" width="narrow" iw=588 ih=904 %}

## つくった理由

ストリーミングサービスは「この曲を聴いた人が一緒に聴いた曲」をおすすめします。そのためK-POPを聴くと、さらにK-POPがおすすめされます。再生データがたまるほどおすすめは正確になりますが、範囲は狭くなります。

私がある曲を好きな理由は、ジャンルより音の質感にあることが多くありました。似た質感の曲はほかの国にもありますが、ストリーミングのおすすめでは見つけにくいものでした。そこで、好きな曲の音楽的な特徴だけを取り出し、元のジャンルは結果から外すツールをつくりました。

## おすすめを信頼できるようにした仕組み

初めて聴く30曲が本当に自分の好みに近いかどうかは、聴いてみるまでわかりません。そこで結果と一緒に、結果を信頼してよいかを判断する手がかりを画面に置きました。

### 待っている間に進行段階を見せる

結果をひとつ出すには、外部APIの6か所を数十回呼び出します。数秒から十数秒かかり、その間スピナーだけが回っていると、ユーザーは止まっているのか進んでいるのかわかりません。

入力した曲をまずカードで見せ、どの曲で検索しているかを確認できるようにしました。その下に、`Finding similar tracks`、`Expanding genre map`、`Discovering similar vibes`、`Analyzing tracks` の順で探索の段階を表示します。それぞれの文は、コードの実際の段階名とひとつずつ合わせました。

{% include figure.html src="/assets/images/digging/loading.jpg" alt="「Ditto」のシードカードの下に、Analyzing tracks...の文言とローディング表示がある画面" caption="シードの曲を先に見せ、いまどの段階かを文で知らせます。" width="narrow" iw=1280 ih=900 %}

### 良いおすすめの基準を点数で決める

類似度のスコアを人気度中心につけると、すでに知っている曲が上に来ます。そこでいちばん大きな配点（23点）をDigging Indexに与えました。再生数をリスナー数で割った値、つまり1人が何回聴き直したかに、希少性のスコアを足した指標です。100万人が1回ずつ聴いた曲より、1万人が20回ずつ聴いた曲が上に来ます。

データがない曲が不利にならないようにもしました。知られていない曲ほど、BPMやオーディオ情報がないことが多くあります。ない項目を0点で計算すると、メタデータがよく整った曲が順位で有利になります。そこで欠けた項目は計算から外し、残りの配点を100点基準に合わせ直しました。

<figure class="wide-figure ds-demo">
  <iframe src="{{ '/assets/work/digging/score.html' | relative_url }}" title="欠けた項目を0点とする場合と、比例して再正規化する場合のスコア比較" loading="lazy" style="width:100%;height:520px;border:0;display:block"></iframe>
  <figcaption>「空の項目 = 0点」に切り替えてみてください。知られていない曲が、データがないという理由で下に落ちます。配点は実際のコードの値で、項目ごとの達成率は説明用の例です。</figcaption>
</figure>

### 失敗したソースを表示する

外部APIだけに頼るツールなので、7つのソースのうちひとつが応答しないことがよくあります。結果は出るので表示しないこともできましたが、結果の上に `6/7 sources` を出しました。同じ30曲でも、7つのソースから選んだ結果と4つのソースから選んだ結果では信頼度が違い、画面に表示しなければユーザーはその違いを知ることができません。

結果ごとに、いいねとスキップのボタンも置きました。登録しなくても、2回目の訪問から好みが反映されます（ブラウザに保存、7日の半減期）。Spotifyのプレイリスト保存は私のサーバーを通らず、ブラウザがSpotifyと直接認証します。ユーザーのアカウントのトークンはサーバーに保存しません。

## 2026年12月に確認した問題

ポートフォリオを整理しながら、Dittoをもう一度入れてみました。結果の15曲はすべてK-POPでした。TWICE、LE SSERAFIM、Red Velvet、aespa、ILLITが出てきて、画面の上には `3/7 sources` とだけ表示されていました。

{% include figure.html src="/assets/images/digging/flood.jpg" alt="「Ditto」の結果15曲がTWICE、LE SSERAFIM、Red Velvet、aespa、ILLIT、FIFTY FIFTY、BLACKPINK、IVEなどすべてK-POPで、右上に3/7 sourcesとだけ表示された画面" caption="2026年12月の結果です。ソースの表示は減りましたが、K-POPが混ざったという警告はありませんでした。" width="narrow" iw=1280 ih=1400 %}

原因はLast.fmでした。Last.fm APIが、有料（Pro）のサブスクリプションがないと応答しないように変わりました。このツールでLast.fmは、7つのソースのうちのひとつ以上の役割をしていました。

- K-POPのブロックリストを、Last.fmのタグの上位アーティストからつくっていました。呼び出しが失敗すると空のリストで進むように組んでいたので、ハングルの名前がないK-POPグループがすべて通り抜けました。
- ジャンルを越えるのに使う曲のタグ（dance pop、synthpop、r&bなど）もLast.fmから取っていました。無料の代わりのソースであるMusicBrainzとListenBrainzでは、Dittoのタグは「k-pop」ひとつだけでした。

私がつくった失敗の表示は、応答したソースの数だけを数えていました。K-POPフィルターが動いているかどうかは表示していませんでした。ソースがひとつ失敗することと、K-POPフィルターがオフになることは、結果への影響がまったく違います。しかし画面では、どちらも点がひとつ消えるだけで表示されていました。

<figure class="wide-figure ds-demo">
  <iframe src="{{ '/assets/work/digging/failure.html' | relative_url }}" title="ソースが落ちたときの、最初の設計と修正後の設計の結果画面の比較" loading="lazy" style="width:100%;height:560px;border:0;display:block"></iframe>
  <figcaption>「Last.fm有料化」を押してみてください。最初の設計はソースの表示だけを減らしてK-POPだらけの結果を出し、直した設計はフィルターを守って結果を出しません。</figcaption>
</figure>

## 直したことと止めたこと

まず、フィルターがLast.fmに頼らないように変えました。Apple MusicのK-Popジャンルのチャートからメインアーティスト約520人を集めてサイトに保存し、Last.fmは応答したときだけリストに加えるようにしました。結果画面にはフィルターの状態（`K-POP filter on · 524 artists blocked`）を別に表示し、フィルターをつくれなければ警告を出すようにしました。

すると、Dittoの結果が0曲になりました。K-POPを除くと、ジャンルを越えるためのタグがなく、残る曲がありませんでした。再生数とリスナー数はListenBrainzで代わりにできましたが、曲の質感を表すタグは代わりになるソースがありませんでした。

方法は3つでした。Last.fmを有料で購読すること、別のデータでアルゴリズムを新しく組むこと、探索を止めることです。間違った結果を見せるより止めるほうがいいと判断し、探索を一時停止して、ツールの画面に理由を書きました。

{% include figure.html src="/assets/images/digging/paused.jpg" alt="Digging Clubの入力欄の上にmaintenanceの案内があり、入力欄とDigボタンが無効化された画面" caption="今のツールの画面です。結果の代わりに、止めた理由を表示します。" width="narrow" iw=1280 ih=520 %}

## LLMと分担したこと

TF-IDFのタグ類似度、ハーモニックなBPMマッチング、外部APIクライアント7つ、キャッシュの設計、比例による再正規化は、LLMが実装しました。今回の障害でも、プロキシを直接呼び出してerror 33を確認し、代わりのソースごとにDittoのタグを照会する作業を数分で終えました。

配点と失敗の優先順位は私が決めました。Digging Index 23点、Vibe Match 22点のような数字には正解がなく、基準を変えると結果が大きく変わります。どの失敗は知らせて進み、どの失敗では止まるべきかも、ツールが守るべき条件から出発して決める必要がありました。最初はこの区別をしておらず、それが今回の問題の原因でした。

## もう一度つくるなら

ソースの表示は必要な機能でしたが、すべての失敗を同じ方法で表示したのは間違いでした。もう一度つくるなら、このツールの条件である「結果にK-POPがない」を守る仕組みを別に分け、その仕組みが失敗したら結果を出さないようにします。ほかのソースの失敗は、今のように表示して進みます。

ソースを7つに分けて一方に偏らないようにしたつもりでしたが、そのうち3つがLast.fmのデータを使っていました。ソースの数より、データの出どころが何か所あるかを確認するべきでした。

もう一度オンにするには、Last.fmを購読するか、曲の質感を教えてくれる別のデータを見つける必要があります。そのときは、フィルターが失敗したら探索を止める構造を先に入れてからオンにする予定です。

---

<details markdown="1">
<summary>技術詳細：スタック、スコアリング、アーキテクチャ、アルゴリズムの流れ</summary>

## 技術スタック

| 項目 | 選択 | 理由 |
| --- | --- | --- |
| フロント | Jekyll（GitHub Pages）+ 素のJS | フレームワークなし、単一ページのインラインスクリプト |
| UI | ターミナル風（Pretendard、scanline） | ブログ本体と同じトーン |
| プロキシ | Cloudflare Worker（`kpop-digging-proxy`） | APIキーの保護、CORS、キャッシュ |
| キャッシュ | Worker Cache + KV | 検索7日 / トラック30日 |
| 認証 | Spotify PKCE（ブラウザから直接） | ユーザートークンをサーバーが保持しない |
| プレビュー | iTunes（JSONP）→ Deezerにフォールバック | iTunesはURLの有効期限がない |

### 外部API

| API | 用途 | 認証 |
| --- | --- | --- |
| Spotify Web API | シードトラック、検索、プレイリスト | Client Credentials + PKCE |
| Last.fm | 類似トラック、タグ、タグ類似度 | API Key |
| Deezer | タグ検索、関連アーティスト、BPM、プレビュー | 公開 |
| iTunes Search | Apple Musicのメタデータ、プレビュー | JSONP |
| MusicBrainz | アーティスト/録音のMBID | User-Agent |
| ListenBrainz Labs | セッションベースの類似アーティスト | 公開 |

## スコアリング（100点満点）

### Stage 1：コア（85点）

| 要素 | 配点 | 説明 |
| --- | --- | --- |
| Digging Index | 23 | 聴き込みの深さ（再生/リスナー）+ 希少性 |
| Vibe Match | 22 | TF-IDFで重み付けしたタグ類似度 |
| Multi-Source Confidence | 12 | 複数ソースによるクロス検証 |
| Listener Behavior | 10 | Last.fmの再生パターン |
| BPM Match | 10 | ハーモニックなテンポマッチング（half/double） |
| Cross-Platform | 8 | プラットフォーム間での存在確認 |
| Feedback Bias | ±8 | 好みプロファイルによる補正（半減期7日） |

### Stage 2：Deezer Track Features（+15点）

| 特徴量 | 重み | 説明 |
| --- | --- | --- |
| Gain | 50% | ラウドネス（エネルギーの代理指標） |
| BPM | 30% | 精密なBPM |
| Duration | 20% | 曲の長さの類似度 |

### 比例再正規化

| シナリオ | 理論上の最大値 |
| --- | --- |
| すべてのデータあり | 100 |
| BPMなし | 100 |
| Track Featuresなし | 100 |
| BPM + TFなし | 100 |

## K-POPの3段階フィルタリング

1. アーティストのブロックリスト：サイトに保存したリスト（Apple MusicのK-Popチャートのメインアーティストがベース、約520人）+ Last.fmのk-pop、kpop、korean popタグの上位アーティスト（応答したときのみ）
2. ハングル検出：アーティスト名に`가-힣`、`ㄱ-ㅎ`が含まれていれば除外
3. タグフィルター：曲のタグにK-POP関連のキーワードが含まれていれば除外

## アーキテクチャ

```
[Browser]  digging.html、インラインJS
     │
     ├─▶ [Cloudflare Worker]  キー保護、CORS、キャッシュ
     │        └─▶ Spotify / Last.fm / Deezer / MusicBrainz / ListenBrainz
     │
     ├─▶ [iTunes API]   JSONPで直接、メタデータとプレビュー
     │
     └─▶ [Spotify Auth] PKCEで直接、プレイリスト作成
```

## アルゴリズムの流れ

```
Spotify / Apple Music Track URL
   │
   ▼
[1] シード分析        メタデータ、トラック/アーティストのタグ、類似トラック、MBID
   │
   ▼
[1.5] タグ拡張        音楽的でないタグ約40個を除去 → tag.getSimilarで最大+6個
   │
   ▼
[1.6] 並列で候補収集  K-POPブロックリストを構築後、ソースA、C、D、E、FとBPMを同時に呼び出し
   │
   ▼
[2] 候補の絞り込み    事前スコアリングで上位80曲 → 再生数、リスナー、タグ、BPMを照会
   │
   ▼
[3] Stage 1 (85)      TF-IDFコーパス、Digging IndexのVibe減衰、好みバイアス
   │
   ▼
[3.5] Stage 2 (+15)   Deezer /trackをバッチ呼び出し（KVキャッシュ）、gain/BPM/duration
   │
   ▼
[4] 多様性フィルター  1アーティスト1曲、タイトル正規化で重複除去、最大30曲
   │
   ▼
[結果]                おすすめリスト + ソースの信頼度（●●●○●●● 6/7）
```

## 制限事項

- 2026年12月から探索を一時停止しました。Last.fm APIがProサブスクリプションを求めるようになり（error 33）、Last.fmベースのソースとタグがすべて途絶えました。K-POPブロックリストは、サイトに保存したリスト（`/assets/data/kpop-artists.json`）に移しました

- プレビューは30秒。一部の国では提供されません
- Last.fmのタグはユーザー入力なので、ノイズがあります
- Apple Musicは入力（メタデータ照会）のみ対応。プレイリスト作成はSpotifyのみ
- 好みプロファイルはlocalStorageに保存されるため、デバイス間で同期されません
- Track Featuresがレート制限にかかると、`(audio features limited)`の表示が付きます

</details>

<script>
addEventListener('message', e => {
  const h = e.data && e.data.dsHeight;
  if (h) document.querySelectorAll('.ds-demo iframe').forEach(f => { if (f.contentWindow === e.source) f.style.height = h + 'px'; });
});
</script>
