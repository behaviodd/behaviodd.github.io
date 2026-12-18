---
title: "Emoji Studio"
date: 2026-07-31
layout: post
series_tag: with LLM
card_title: "Emoji Studio"
show_card_description: true
description: 画像を1枚入れると、同じセットで使える3D絵文字をつくるツールです。初期の3点と最終の4点を比べながらサイズ、照明、質感、ブランドカラーの基準を決め、プロダクト改修時にアイコンを3Dに置き換えるのに使いました。
cover: /assets/ai-covers/gen-emoji.png
cover_alt: 同じ照明と質感で生成したピンクのハート風船、花束、ギフトボックス
order: 13
kind: lab
card_year: "2026"
tags: ["with LLM", "プロトタイピング"]
frame: /assets/frames/gen-emoji.jpg
thumb_cycle:
  - ["/assets/images/gen-emoji/icons/party.jpg", "/assets/images/gen-emoji/icons/cake.jpg", "/assets/images/gen-emoji/icons/star.jpg"]
  - ["/assets/images/gen-emoji/icons/cat.jpg", "/assets/images/gen-emoji/icons/headphone.jpg", "/assets/images/gen-emoji/icons/takeoutcoffee.jpg"]
  - ["/assets/images/gen-emoji/icons/ticket.jpg", "/assets/images/gen-emoji/icons/lock.jpg", "/assets/images/gen-emoji/icons/weather-sun.jpg"]
lang: ja
ref: gen-emoji
permalink: /ja/blog/gen-emoji/
---
{% include ai-notice.html %}

> バイブコーディングシリーズ 全7回中の第5回

画像やキーワードを入れると、既存のセットに加えられる3D絵文字をつくるツールです。1つをうまくつくることより、たくさんの絵文字を同じスタイルでつくり続けることを目標にしました。[Emoji Studio生成ツール](https://gen-emoji-tawny.vercel.app/#generator)

## つくった理由

最初に生成した笑顔とハンバーガー、ヘッドセットを並べて比べました。笑顔は黄色い表面の左上が広く明るく、ハンバーガーはゴマやパティの凹凸まで細かく描かれていました。ヘッドセットはピンクのバンドに沿って長くツヤが入っていました。1つずつ見れば何を描いたかははっきりしていましたが、同じサイズで並べると、余白と光の向き、ディテールの量がそれぞれ違いました。1つのセットとして使うのは難しいものでした。

![初期の生成結果。黄色い笑顔、ハンバーガー、ピンクのヘッドセットの余白と表面のツヤの比較](/assets/images/gen-emoji/initial.webp)

同じプロンプトを入れても、照明と彩度は毎回変わります。アイコンを1つ増やすたびに照明と質感を説明し直す必要があるなら、スタイルを合わせる作業はずっと人がすることになります。そこで、リファレンス画像を1枚入れれば既存のセットに合う絵文字が出るようにすることにしました。スタイルのルールはツールに入れ、ユーザーは何をつくるかだけを選ぶ方式です。

## 使い方

主な入力は画像です。写真、キャラクター、平面の絵文字のような複雑な画像も、形を単純にして3Dアイコンにします。写真がなければキーワードでつくります。ラベルを付けたリファレンスからキーワードに合う例を探してスタイルの参考として渡し、ユーザーは画面でその例を外せます。MAKESTARのブランドカラーはデフォルトで入り、元の色を残したいときだけ「ポイントカラーを除外」を選びます。

![Emoji Studioの生成画面。画像の添付、任意のキーワード、除外できる3つのスタイルリファレンス、ポイントカラー除外オプション、上部のレンダリング標準バージョン表示](/assets/images/gen-emoji/hero.jpg)

## 実際に使った場所

業務でプロダクトを改修するとき、アイコンを3Dに変えるのにこのツールを使いました。複数のアイコンを別々につくっても、1つのセットに見える必要がありました。

<figure class="fig icon-grid">
<div class="icon-grid-items">
  <img src="/assets/images/gen-emoji/icons/party.jpg" alt="" width="240" height="240" loading="lazy" decoding="async">
  <img src="/assets/images/gen-emoji/icons/cake.jpg" alt="" width="240" height="240" loading="lazy" decoding="async">
  <img src="/assets/images/gen-emoji/icons/cat.jpg" alt="" width="240" height="240" loading="lazy" decoding="async">
  <img src="/assets/images/gen-emoji/icons/heartbubble.jpg" alt="" width="240" height="240" loading="lazy" decoding="async">
  <img src="/assets/images/gen-emoji/icons/headphone.jpg" alt="" width="240" height="240" loading="lazy" decoding="async">
  <img src="/assets/images/gen-emoji/icons/takeoutcoffee.jpg" alt="" width="240" height="240" loading="lazy" decoding="async">
  <img src="/assets/images/gen-emoji/icons/star.jpg" alt="" width="240" height="240" loading="lazy" decoding="async">
  <img src="/assets/images/gen-emoji/icons/ticket.jpg" alt="" width="240" height="240" loading="lazy" decoding="async">
  <img src="/assets/images/gen-emoji/icons/lock.jpg" alt="" width="240" height="240" loading="lazy" decoding="async">
  <img src="/assets/images/gen-emoji/icons/weather-sun.jpg" alt="" width="240" height="240" loading="lazy" decoding="async">
  <img src="/assets/images/gen-emoji/icons/alert.jpg" alt="" width="240" height="240" loading="lazy" decoding="async">
  <img src="/assets/images/gen-emoji/icons/thumbs-up.jpg" alt="" width="240" height="240" loading="lazy" decoding="async">
</div>
<figcaption>このツールでつくり、実際に使ったアイコンのうち代表的な12個です。イベント、食べ物、動物、感情、天気、ステータス表示のように対象が違っても、光の向きと質感、単純化の度合いが同じです。</figcaption>
</figure>

<div class="shots">
  <img src="/assets/images/gen-emoji/product-signup-complete.jpg" alt="会員登録完了画面。ピンクと白のストライプのクラッカーから紙吹雪が飛び出す3Dアイコン" style="height:360px;border:1px solid #e5e7eb;border-radius:8px;" loading="lazy">
  <img src="/assets/images/gen-emoji/product-error.jpg" alt="一時的なエラー画面。ピンクの円の中に白い感嘆符がある3Dアイコン" style="height:360px;border:1px solid #e5e7eb;border-radius:8px;" loading="lazy">
  <img src="/assets/images/gen-emoji/product-password-changed.jpg" alt="パスワード変更完了画面。黄色い本体にピンクの帯が巻かれた3D南京錠アイコン" style="height:360px;border:1px solid #e5e7eb;border-radius:8px;" loading="lazy">
</div>

*改修したプロダクトの会員登録完了、エラー、パスワード変更の画面です。3つのアイコンはどれも光の向きと質感が同じで、1面以上にMAKESTARのピンクが入っています。*

## 社内に公開したあとにもらったフィードバック

MVPを社内のデザインセンターのチャンネルに公開し、APIキーの発行方法と使い方を投稿しました。私は、リファレンス画像を入れてセットに合うアイコンをつくる使い方を想定していました。返ってきたフィードバックには、私が試していない入力がありました。

- プロダクトスクワッドの方が、解像度の低い参考写真を入れてみて、こうした写真もきれいに変わると教えてくれました。私はきれいなリファレンスだけを入れて試していました。
- デザインチームの方が、一部が切れた画像を入れてみて、切れた部分まで埋まると教えてくれました。画像なしでキーワードだけを入れる方法も一緒に確認してくれました。

{% include figure.html src="/assets/images/gen-emoji/slack-post.jpg" alt="社内チャンネルに投稿した公開告知。ツールの紹介と3ステップの使い方、7月までのP1計画、このツールでつくった絵文字6枚が添付されています。" caption="私が投稿した公開告知です。使い方とあわせて、個人のAPIキーを入れる方法を先に書きました。会社アカウントのキーには呼び出し上限があると分かっていたからです。名前とチャンネル名はぼかしています。" iw=1261 ih=952 %}

{% include figure.html src="/assets/images/gen-emoji/slack-replies.jpg" alt="公開告知についた4件のコメント。クマの写真を3Dのクマ絵文字に変えた結果と、一部が切れたキャラクター画像から顔を完成させた結果の2枚が添付されています。" caption="返ってきた反応です。真ん中の2件が私の試していなかった入力で、画質の低いクマの写真1枚と、一部が切れたキャラクター画像です。最後のコメントは、翌日APIキーが回収された件です。" width="text" iw=924 ih=1175 %}

公開の翌日、会社のアカウントで発行したAPIキーは回収されました。呼び出しの上限があり、複数の人で一緒に使うには合いませんでした。公開の投稿に個人のキーを入れる方法も書いておいたので、その後も個人のキーで使い続けられました。

## リファレンス200個のラベル付け

写真なしでキーワードだけを入れてもセットに合う結果が出るには、入力した言葉から参考にするリファレンスを探せる必要がありました。そこでFluent 3Dのリファレンス200個に、自分でラベルを付けました。

サンプル1件のフィールドから決めました。`id`、`label`、`category`、`keywords`、`colors` は必須で、`shape` と `mood` は推奨です。

{% include figure.html src="/assets/images/gen-emoji/sheet-dataset.jpg" alt="リファレンスデータセットのシート。id、label、category、shape、mood、colors、keywords、src、sourcePathの9列に200行が入っています。" caption="リファレンスデータセットのシートの先頭18行です。列の1つひとつが検索軸になります。keywordsには英語と韓国語の別名を両方入れました。" iw=1568 ih=575 %}

検索の基準は、カテゴリ、キーワード、形、ムード、色の5つに分けました。同じ対象でも、人によって探す言葉が違うからです。「メダル」で探す人もいれば、「1位」や「金色の丸いもの」で探す人もいます。キーワードに韓国語の別名を一緒に入れたのも同じ理由です。

カテゴリは39個です。顔32個、ジェスチャー13個、自然11個、動物11個、コマース10個、食べ物9個、イベント8個、メディア8個、感情7個、ファンダム7個、金融6個、達成6個の順に多くあります。コマースとファンダムを別にしたのは、このツールをK-POPのコマースで使うからです。

セットが一緒に守るべき見た目の条件は、表で決めました。照明、色、鏡面反射、形、フレーミング、背景の6つのまとまりに17項目で、現在のバージョンは `phase3-render-standard-v6-3` です。

{% include figure.html src="/assets/images/gen-emoji/sheet-render-standard.jpg" alt="レンダリング標準のシート。照明、色と表面、鏡面反射、形と輪郭、フレーミング、背景の6グループに17の基準が書かれています。" caption="レンダリング標準のシートです。「余白をたっぷり」のような言葉の代わりに、明度0.82〜0.92、キャンバスの86〜88%といった数字で書きました。モデルが解釈する余地を減らすためです。" iw=1568 ih=545 %}

アセットを1件つくるときに確認する順番も決めました。参照画像の確保、メタフィールドの記入、プロンプトのバージョンの固定、生成、レンダリング基準の確認、背景とサイズとフォーマットの確認、good/hold/rejectの分類、出典とライセンスの記録の順です。ほかの人が同じ基準で続きをつくれるようにするためです。

## プロンプトの構成

ユーザーが画面で選ぶのは、キーワード、画像、絵文字のタイプ、品質のプリセット、ポイントカラーを除外するかどうかです。ツールはこの選択を英語のプロンプト1つにまとめてモデルに渡します。プロンプトは9つのブロックに分かれ、ほとんどはユーザーの選択に関係なく固定です。

<figure class="wide-figure ds-table">
  <div class="scroll"><table><colgroup><col style="width:24%"><col style="width:42%"><col style="width:34%"></colgroup><thead><tr><th>ブロック</th><th>内容</th><th>誰が決めるか</th></tr></thead><tbody><tr><td><code>Task</code></td><td>何をつくるかを1行で</td><td>キーワードと画像の有無によって文が変わる</td></tr><tr><td><code>Output format</code></td><td>正方形の画像1枚、文字、透かし、モックアップなし</td><td>固定</td></tr><tr><td><code>Subject specification</code></td><td>絵文字のタイプと品質のプリセット</td><td>ユーザーの選択（タイプ6種、プリセット4種）</td></tr><tr><td><code>Style direction</code></td><td>1つの対象、大きなシルエット、2〜3色</td><td>固定</td></tr><tr><td><code>Rendering standard</code></td><td>照明、色、ツヤ、輪郭、フレーミング、背景</td><td>固定（レンダリング基準シートと同じ数字）</td></tr><tr><td><code>Brand accent color</code></td><td>1面以上にMAKESTARのピンク</td><td>デフォルトで入り、「ポイントカラーを除外」を選ぶと外れる</td></tr><tr><td><code>Reference image handling</code></td><td>画像から取り込むものと捨てるもの</td><td>画像を添付したときだけ入る</td></tr><tr><td><code>Negative constraints</code></td><td>実写、イラスト、画面、場面、複数の対象は禁止</td><td>固定</td></tr><tr><td><code>Final quality target</code></td><td>「1つのセットのアプリ絵文字のように」</td><td>固定</td></tr></tbody></table></div>
  <figcaption>生成プロンプトの9つのブロック。ユーザーの選択で変わるのは、タイプとプリセット、ピンクのルール、画像ブロックの3か所です。</figcaption>
</figure>

選択によって変わるブロックは、あらかじめ書いておいた文に丸ごと入れ替わります。タイプはBasic、Cute、Event/Gift、Finance/Reward、Profile、App Iconの6つで、タイプごとに方向を1行で書きました。たとえばApp Iconは「小さく中央にまとまったシンボル、はっきりしたシルエット、小さな装飾なし」です。プリセットはSimple、Cute、Icon、Rewardの4つで、ディテールをどこまで許すかを決めます。デフォルトのSimpleは「1つの対象、最小限のディテール、2〜3色」で、Rewardだけがお祝いの要素を1つ許します。

ユーザーが文を直接書かないようにしたのは、初期の結果で見た問題のためです。文が変わると結果も変わります。そこで選択肢は名前だけで見せ、それぞれの名前にあたる文はツールに固定しました。

以下は実際のプロンプトの一部です。画像なしでキーワードだけを入れ、BasicタイプとSimpleプリセットを選んだ場合です。

```text
Subject specification
- Emoji type: Basic
- Type direction: minimal polished 3D emoji asset, one clear subject,
  bold simple silhouette, readable at small sizes
- Quality preset: Simple
- Prioritize a clear silhouette over decoration.
- Use 2-3 colors maximum.
```

レンダリング基準シートの数字は、そのままプロンプトに入ります。「明るく鮮やかに」や「余白を適度に」のような表現は使いませんでした。

```text
Color and surface
- bright, vivid candy/toy colors: high brightness (value ~0.82-0.92)
  with medium-high saturation (~0.5-0.7), never neon, never muted
Framing
- the subject fills the frame tightly: it should span about 86-88%
  of the square canvas with only ~6-10% margin on each side
- do not change zoom level or camera distance between variations
```

## 数字で決めたサイズと照明

「Fluent 3Dスタイルでつくって」と書くと、モデルは毎回違う解釈をします。そこで、ユーザーが書かなくても守るべき条件を、数字とルールで書きました。

最初に決めたのは、正方形のキャンバスの中で対象が占める割合です。横に長いハンバーガーと縦に長いヘッドセットを並べてもサイズが近く見えるように、対象がキャンバスの86〜88%を埋めるようにしました。次に、いろいろな題材を生成して比べながら、光の向きと強さ、表面のツヤを調整しました。光は左上からやわらかく入り、ガラスと金属は自分の色と反射を保ちます。

## 画像から取り込むものと外すもの

添付した画像をそのまま渡すと、元の画像をなぞった結果が出ます。他人の写真やブランドの画像なら問題になります。逆に外しすぎると、ユーザーが何を入れたのかわからなくなります。

そこで画像をまず分析し、対象の形と向き、主な色だけを取り込み、背景と文字、ロゴは生成の段階に渡しません。ろうそくが立ったケーキの写真なら、ケーキの形とろうそくの位置は保ち、照明はセットの基準に変えます。

<figure class="fig pairs">
<ul class="pairs-list">
  <li><img src="/assets/images/gen-emoji/pairs/in-hourglass.jpg" alt="グレーの背景で撮った砂時計の写真" loading="lazy"><span class="pairs-arrow" aria-hidden="true">→</span><img src="/assets/images/gen-emoji/pairs/out-hourglass.jpg" alt="白背景の3D砂時計絵文字" loading="lazy"></li>
  <li><img src="/assets/images/gen-emoji/pairs/in-burger.jpg" alt="木のまな板にのったハンバーガーの写真" loading="lazy"><span class="pairs-arrow" aria-hidden="true">→</span><img src="/assets/images/gen-emoji/pairs/out-burger.jpg" alt="白背景の3Dハンバーガー絵文字" loading="lazy"></li>
  <li><img src="/assets/images/gen-emoji/pairs/in-fries.jpg" alt="マクドナルドのロゴが入ったフライドポテトのパッケージ写真" loading="lazy"><span class="pairs-arrow" aria-hidden="true">→</span><img src="/assets/images/gen-emoji/pairs/out-fries.jpg" alt="ロゴが消えた3Dフライドポテト絵文字" loading="lazy"></li>
</ul>
<figcaption>写真から取り込むのは形と主な色だけです。撮影した場所の背景と照明、パッケージのロゴは生成の段階に渡しません。右側はすべて同じ照明と質感でつくり直した結果です。</figcaption>
</figure>

<figure class="fig pairs">
<ul class="pairs-list">
  <li><img src="/assets/images/gen-emoji/pairs/in-balloon.jpg" alt="HAPPY BIRTHDAYの文字が入った風船のカード画像" loading="lazy"><span class="pairs-arrow" aria-hidden="true">→</span><img src="/assets/images/gen-emoji/pairs/out-balloon.jpg" alt="文字がなく風船の束だけが残った3D絵文字" loading="lazy"></li>
  <li><img src="/assets/images/gen-emoji/pairs/in-drinks.jpg" alt="屋外のテーブルに置かれた3杯のドリンクの写真" loading="lazy"><span class="pairs-arrow" aria-hidden="true">→</span><img src="/assets/images/gen-emoji/pairs/out-drinks.jpg" alt="1杯に単純化された3Dドリンク絵文字" loading="lazy"></li>
</ul>
<figcaption>複雑な構成は1つの対象に減らします。カードの文字は外して風船だけを残し、3杯のドリンクは1杯にしました。</figcaption>
</figure>

写真がないときは、ラベルを付けたリファレンス200個から、入力した言葉に合う候補を最大3つまで探して参考として渡します。ユーザーがライブラリで自分で例を探していた作業を、ツールが代わりにします。

## ブランドカラーのルール

構図と照明、質感を何度も合わせたあと、プロンプトに「1面以上の表面にMAKESTARの代表カラーを含めること」という条件を入れました。どの部分にどれだけ塗るかは、対象によって決まるように開けておきました。この条件はデフォルトでオンになっていて、元の色をそのまま使いたいときだけ、生成画面で「ポイントカラーを除外」を選びます。これを選ぶと、以下のブロックだけが外れ、残りはそのままです。

```text
Brand accent color
- include Makestar's signature pink on at least one surface of the subject
- decide which surface and how much area from the subject itself
- keep the colors that identify the subject in their own tone;
  add the pink, do not recolor the whole subject
```

![最終の生成結果。ハート、ケーキ、通知、封筒に異なる面積で適用されたMAKESTARピンク](/assets/images/gen-emoji/final.webp)

ハートは表面全体がピンクで、白い封筒は封の位置に付いた小さなハートにだけ同じ色が入りました。ケーキはろうそくの炎の黄色を保ち、ろうそくと台にピンクが入りました。通知の絵文字は、白いびっくりマークの後ろの丸い面がピンクです。

ピンクの面積がいちばん広いハートと、いちばん狭い封筒を並べて比べました。色の面積は違っても、光の向きと丸い表面のツヤは同じでした。この結果を見て、リファレンス1枚で次の絵文字を加えられると判断しました。

## 画面に表示したルールのバージョン

生成結果がおかしいと、ユーザーはまず自分の入力を疑います。原因がプロンプトのルールにあることもあります。ルールは変わり続けます。変わったことが画面に見えないと、ユーザーは同じ入力を何度も入れ直すことになります。

そこで生成画面の上部に、現在のレンダリング基準のバージョン（`phase3-render-standard-v6-3`）と使っているモデルを常に表示し、結果ごとにどのバージョンでつくったかを一緒に記録しました。結果を比べるとき、入力が違ったのかルールが違ったのかを区別でき、ルールを直したあとに結果が良くなったかも確認できます。
