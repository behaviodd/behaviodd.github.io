---
title: K-POPを除いておすすめする音楽探索ツールと、静かに崩れたフィルター
date: 2026-02-19
layout: post
series_tag: with LLM
card_title: "K-POP Digging Club"
cover: /assets/ai-covers/digging.png
cover_alt: NewJeansの「Ditto」から見つけた海外の曲2曲が表示された検索結果
order: 15
kind: lab
card_year: "2026"
description: 好きなK-POPを1曲入れると、K-POPを除いた世界中の曲を探してくれるサイドプロジェクトです。おすすめを信頼してもらうための仕組みを設計しましたが、外部APIが有料化されると、いちばん重要なフィルターが音もなく崩れました。
tags: ["サイドプロジェクト"]
panel: sand
lang: ja
ref: digging
permalink: /ja/blog/digging/
---
{% include ai-notice.html %}

> バイブコーディング・シリーズ · 全7回中の第1回

好きなK-POPのトラックを1曲入れると、**K-POPを除いた**世界中の曲を最大30曲探してくれる音楽探索ツールです。おすすめ結果をユーザーが信頼できるようにすることにいちばん力を入れましたが、2026年12月にある外部APIが有料化されると、まさにその信頼が真っ先に崩れました。この記事は、何を設計し、どこで間違えたのかの記録です。

<dl class="td-role">
  <dt>形態</dt><dd><span>個人のサイドプロジェクト</span><span>2026.02~</span></dd>
  <dt>役割</dt><dd><span>企画</span><span>UX・UIデザイン</span><span>AIと共同で開発</span></dd>
  <dt>構成</dt><dd><span>静的ページ（GitHub Pages）</span><span>Cloudflare Workerプロキシ</span><span>外部音楽API 6種</span></dd>
  <dt>状態</dt><dd><span>探索を一時停止中（2026.12）</span></dd>
</dl>

{% include figure.html src="/assets/images/digging/hero.jpg" alt="NewJeansの「Ditto」をシードにした結果。30曲、7つのソースのうち6つが稼働中。Sabrina Carpenter、Ashanti、The WeekndなどK-POPではない曲" caption="うまく動いていた頃の結果。「Ditto」を入れると、Sabrina Carpenter、Ashanti、The WeekndのようなK-POPではない曲が出てきました。" width="narrow" iw=588 ih=904 %}

## なぜ作ったのか

ストリーミングサービスのおすすめは「この曲を聴いた人がほかに聴いた曲」を提示します。だからK-POPを聴けば、さらにK-POPが届きます。再生データが増えるほどおすすめは正確になりますが、同時に狭くもなります。

でも、私がその曲で好きだったのは「K-POPだから」ではなく、特定の質感だったはずです。その質感を共有する曲はノルウェーやブラジルにもきっとあるのに、どのプラットフォームもそこまでは連れて行ってくれません。そこで、**好きな曲の音楽的なDNAだけを抽出し、もとのジャンルは結果から除く**ツールを作りました。

## おすすめを信頼してもらうための3つの仕組み

おすすめツールの結果は、ユーザーには検証できません。初めて聴く30曲が本当に自分の好みに近いかどうかは、聴いてみるまでわかりません。そこで結果そのものよりも、**結果を信頼してよいか判断するための手がかり**を画面に置くことに集中しました。

### 1. 待っている間に何をしているかを伝える

結果を1つ出すまでに、6つの外部APIと数十回の呼び出しが行き交います。数秒から十数秒かかりますが、その間スピナーが回っているだけでは、止まっているのか動いているのかユーザーにはわかりません。

まず入力された曲をカードで見せて「この曲をきちんと認識しました」という確認を先に返し、その下で探索の段階をそのまま実況しました。`Finding similar tracks` → `Expanding genre map` → `Discovering similar vibes` → `Analyzing tracks`。各文は実際のコードの段階名と1対1で対応させ、画面の言葉と実際の処理がずれないようにしました。

{% include figure.html src="/assets/images/digging/loading.jpg" alt="「Ditto」のシードカードの下に、Analyzing tracks...の文言とローディング表示がある画面" caption="シード曲を先に確認してもらい、いまどの段階かを文章で伝えます。" width="narrow" iw=1280 ih=900 %}

### 2. 良いおすすめとは何かをスコアで定義する

類似度スコアでいちばん簡単な軸は人気度です。でもそうすると、すでに知っている曲が上に来てしまいます。そこで最大の配点（23点）を**Digging Index**に割り当てました。再生回数をリスナー数で割った値、つまり*1人が何回聴き直したか*に、希少性ボーナスを加えた指標です。100万人が1回ずつ聴いた曲より、1万人が20回ずつ聴いた曲のほうが上に来ます。

もう1つは、**データがない曲にペナルティを与えないこと**でした。無名の曲ほどBPMやオーディオ情報がありません。欠けている項目を0点として扱うと、音楽が良いからではなく、メタデータが整っているから順位が上がってしまいます。そこで欠けた項目は計算から外し、残りの配点を100点基準に合わせ直しました。

<figure class="wide-figure ds-demo">
  <iframe src="{{ '/assets/work/digging/score.html' | relative_url }}" title="欠けた項目を0点とする場合と、比例して再正規化する場合のスコア比較" loading="lazy" style="width:100%;height:520px;border:0;display:block"></iframe>
  <figcaption>「欠けた項目 = 0点」に切り替えてみてください。あまり知られていない曲が、データがないという理由だけで押し下げられます。配点は実際のコードの値で、項目ごとの達成率は説明用の例です。</figcaption>
</figure>

### 3. 失敗を隠さない

他社のAPIだけに頼るツールなので、7系統のソースのうち1つくらいはいつも落ちています。結果はどのみち出るので黙ってやり過ごすこともできましたが、結果の上に`6/7 sources`を表示しました。同じ30曲でも、7系統から選んだものと4系統から選んだものでは信頼度が違います。そして**その違いを知っているのはツールであって、ユーザーではない**からです。

ほかにも、結果ごとに「いいね」と「スキップ」のボタンを置き、登録なしでも2回目の訪問から好みが反映されるようにしました（ブラウザに保存、半減期7日）。Spotifyのプレイリスト保存は私のサーバーを経由せず、ブラウザがSpotifyと直接認証するようにしたので、ユーザーのアカウントトークンに私が触れることはありません。

## 2026年12月、静かに崩れたフィルター

ポートフォリオを整理しながら、久しぶりに「Ditto」を入れてみました。結果の15曲は**すべてK-POP**でした。TWICE、LE SSERAFIM、Red Velvet、aespa、ILLIT。画面の上には`3/7 sources`とだけ、静かに表示されていました。

{% include figure.html src="/assets/images/digging/flood.jpg" alt="「Ditto」の結果15曲がTWICE、LE SSERAFIM、Red Velvet、aespa、ILLIT、FIFTY FIFTY、BLACKPINK、IVEなどすべてK-POPで、右上に3/7 sourcesとだけ表示された画面" caption="2026年12月の結果。ソース表示は減っていましたが、K-POPが混ざったという警告はどこにもありませんでした。" width="narrow" iw=1280 ih=1400 %}

原因はLast.fmでした。Last.fm APIは、いまでは有料（Pro）サブスクリプションがないと応答しません。しかもこのツールにとってLast.fmは、7つのソースのうちの1つにとどまりませんでした。

- **K-POPブロックリスト**を、Last.fmのタグ上位アーティストから作っていました。失敗したら空のリストで先に進むように書いていたため、ハングル表記ではない名前のK-POPグループがすべて通過しました。
- **ジャンルを越えるための手がかり**である曲のタグ（dance pop、synthpop、r&bのような質感）もLast.fmから来ていました。代わりの無料ソースであるMusicBrainzとListenBrainzでは、「Ditto」のタグは「k-pop」の1つだけでした。

私が設計した失敗表示は「ソースがいくつ生きているか」を数えるだけで、**ツールの約束を守る仕組みが生きているか**は伝えていませんでした。ソースが1つ落ちることとK-POPフィルターが落ちることは同じ重さの失敗ではなかったのに、画面上ではどちらも点が1つ消えるだけで終わっていました。

<figure class="wide-figure ds-demo">
  <iframe src="{{ '/assets/work/digging/failure.html' | relative_url }}" title="ソースが落ちたときの、最初の設計と修正後の設計の結果画面の比較" loading="lazy" style="width:100%;height:560px;border:0;display:block"></iframe>
  <figcaption>「Last.fm有料化」を押してみてください。最初の設計はソース表示を減らしただけで、K-POPだらけの結果を返します。修正後の設計はフィルターを守り、結果を返しません。</figcaption>
</figure>

### 直したこと、そして止めたこと

まず、フィルターをLast.fmから切り離しました。Apple MusicのK-Popジャンルチャートからメインアーティスト約520人を集めてサイトに保存し、Last.fmは応答したときだけ補う補助的な役割に回しました。結果画面にはフィルターの状態（`K-POP filter on · 524 artists blocked`）を別に表示し、フィルターを作れなかった場合は警告を出すようにしました。

すると「Ditto」の結果は**0曲**になりました。K-POPを除外してみると、ジャンルを越えるための手がかりがなく、残る曲がなかったのです。再生回数とリスナー数はListenBrainzで代替できましたが、曲の質感を表すタグには代わりがありませんでした。

選択肢は3つでした。Last.fmを有料で契約するか、別のデータでアルゴリズムを作り直すか、止めるか。間違った結果を見せるツールより止まったツールのほうがよいと判断し、**探索を一時停止**して、ツールの画面に理由を書いておきました。

{% include figure.html src="/assets/images/digging/paused.jpg" alt="Digging Clubの入力欄の上にmaintenanceの案内があり、入力欄とDigボタンが無効化された画面" caption="現在のツール画面。間違った結果の代わりに、なぜ止めたのかを伝えています。" width="narrow" iw=1280 ih=520 %}

## AIがしたこと / 私がしたこと

**AIが得意だったこと。** TF-IDFによるタグ類似度、ハーモニックなBPMマッチング、7つの外部APIクライアント、キャッシュ設計、比例再正規化の実装。仕様が固まれば正確に出てきました。今回の障害でも、原因を絞り込むのは速かったです。プロキシを直接呼び出してerror 33を確認し、代替ソースごとに「Ditto」のタグを照会するところまで、数分で終わりました。

**任せられなかったこと。** 配点表と、失敗の優先度です。Digging Index 23点、Vibe Match 22点といった数字に正解はなく、定義を変えれば結果がまるごと変わります。同じように、「どの失敗は知らせて先に進んでよく、どの失敗では止まるべきか」も、ツールがユーザーにした約束から逆算して決めるべきことでした。最初はその区別をしておらず、それが今回の障害の本当の原因でした。

## 振り返り

### 失敗にも格がある

ソース表示は良い設計でしたが、すべての失敗を同じ点1つとして扱ったのは間違いでした。もう一度作るなら、ツールの約束（このツールでは「K-POPが出てこない」）を守る仕組みを別に選び出し、それが失敗したら**結果を返さない**ように設計します。重要度の低いソースは、いまのように知らせて先に進めばよいと考えています。

### 他人のデータの上に建てた家

中核となるシグナルの1つを、1社の無料APIにまるごと頼っていました。7系統に分けて偏りを打ち消しているつもりでしたが、そのうち3系統の根っこは同じLast.fmでした。系統の数ではなく、**根っこがいくつあるか**を数えるべきでした。

### それでも残ったもの

- **比例再正規化。** データの有無が順位に入り込まないようにしたことが、おすすめの品質にいちばん大きく貢献しました。
- **プロキシの境界。** 自分のキーはWorkerの後ろに、ユーザーのトークンはブラウザから直接。サーバーがなくても線引きが明確です。
- **止まる画面。** 間違った結果を出す代わりに理由を書いて止めたことが、今回ツールがユーザーに返せたいちばん誠実な答えでした。

再開するには、Last.fmを契約するか、曲の質感を表す別のデータを見つける必要があります。そのときは、フィルターが落ちたら止まる構造を先に整えてから再開するつもりです。

---

<details markdown="1">
<summary><b>技術詳細</b> — スタック · スコアリング · アーキテクチャ · アルゴリズムの流れ</summary>

## 技術スタック

| 項目 | 選択 | 理由 |
| --- | --- | --- |
| フロント | Jekyll（GitHub Pages）+ 素のJS | フレームワークなし、単一ページのインラインスクリプト |
| UI | ターミナル風（Pretendard、scanline） | ブログ本体と同じトーン |
| プロキシ | Cloudflare Worker（`kpop-digging-proxy`） | APIキーの保護 + CORS + キャッシュ |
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

### Stage 1 — コア（85点）

| 要素 | 配点 | 説明 |
| --- | --- | --- |
| Digging Index | 23 | 聴き込みの深さ（再生/リスナー）+ 希少性 |
| Vibe Match | 22 | TF-IDFで重み付けしたタグ類似度 |
| Multi-Source Confidence | 12 | 複数ソースによるクロス検証 |
| Listener Behavior | 10 | Last.fmの再生パターン |
| BPM Match | 10 | ハーモニックなテンポマッチング（half/double） |
| Cross-Platform | 8 | プラットフォーム間での存在確認 |
| Feedback Bias | ±8 | 好みプロファイルによる補正（半減期7日） |

### Stage 2 — Deezer Track Features（+15点）

| 特徴量 | 重み | 説明 |
| --- | --- | --- |
| Gain | 50% | ラウドネス — エネルギーの代理指標 |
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

1. **アーティストのブロックリスト** — サイトに保存したリスト（Apple MusicのK-Popチャートのメインアーティストがベース、約520人）+ Last.fmのk-pop / kpop / korean popタグの上位アーティスト（応答したときのみ）
2. **ハングル検出** — アーティスト名に`가-힣`、`ㄱ-ㅎ`が含まれていれば除外
3. **タグフィルター** — 曲のタグにK-POP関連のキーワードが含まれていれば除外

## アーキテクチャ

```
[Browser]  digging.html · インラインJS
     │
     ├─▶ [Cloudflare Worker]  キー保護 · CORS · キャッシュ
     │        └─▶ Spotify / Last.fm / Deezer / MusicBrainz / ListenBrainz
     │
     ├─▶ [iTunes API]   JSONPで直接 — メタデータ + プレビュー
     │
     └─▶ [Spotify Auth] PKCEで直接 — プレイリスト作成
```

## アルゴリズムの流れ

```
Spotify / Apple Music Track URL
   │
   ▼
[1] シード分析        メタデータ · トラック/アーティストのタグ · 類似トラック · MBID
   │
   ▼
[1.5] タグ拡張        音楽的でないタグ約40個を除去 → tag.getSimilarで最大+6個
   │
   ▼
[1.6] 並列で候補収集  K-POPブロックリストを構築後、ソースA·C·D·E·F + BPMを同時に呼び出し
   │
   ▼
[2] 候補の絞り込み    事前スコアリングで上位80曲 → 再生数·リスナー·タグ·BPMを照会
   │
   ▼
[3] Stage 1 (85)      TF-IDFコーパス · Digging IndexのVibe減衰 · 好みバイアス
   │
   ▼
[3.5] Stage 2 (+15)   Deezer /trackをバッチ呼び出し（KVキャッシュ）· gain/BPM/duration
   │
   ▼
[4] 多様性フィルター  1アーティスト1曲 · タイトル正規化で重複除去 · 最大30曲
   │
   ▼
[結果]                おすすめリスト + ソースの信頼度（●●●○●●● 6/7）
```

## 制限事項

- **2026年12月から探索を一時停止。** Last.fm APIがProサブスクリプションを求めるようになり（error 33）、Last.fmベースのソースとタグがすべて途絶えました。K-POPブロックリストは、サイトに保存したリスト（`/assets/data/kpop-artists.json`）に移しました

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
