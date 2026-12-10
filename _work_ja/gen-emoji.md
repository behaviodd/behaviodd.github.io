---
title: "Emoji Studio · リファレンス1枚から同じスタイルの3D絵文字をつくる"
date: 2026-07-31
layout: post
series_tag: with LLM
card_title: "Emoji Studio"
show_card_description: true
description: 画像を1枚入れると、同じセットで使える3D絵文字をつくるツールです。初期の3点と最終の4点を比べながらサイズ・照明・質感・ブランドカラーの基準を決め、プロダクト改修時にアイコンを3Dに置き換えるのに使いました。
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

> バイブコーディング・シリーズ · 全7回中の第5回

画像やキーワードを入れると、既存のセットにそのまま追加できる3D絵文字をつくる生成ツールです。目的は生成そのものより、**同じスタイルで作り続けられること**でした。[Emoji Studio 生成ツール](https://gen-emoji-tawny.vercel.app/#generator)

---

## なぜつくったのか

最初につくった笑顔、ハンバーガー、ヘッドセットを並べてみました。笑顔は黄色い表面の左上が広く明るく、ハンバーガーはバンズのゴマやパティの凹凸まで細かく描かれていました。ヘッドセットではピンクのバンドに沿って長く入ったツヤがまず目に入りました。それぞれ何を描いたかははっきりしていましたが、同じサイズで並べると余白も光の向きもディテールの密度もばらばらで、ひとつのセットとしては使いにくいものでした。

![初期の生成結果。黄色い笑顔、ハンバーガー、ピンクのヘッドセットの余白と表面のツヤの比較](/assets/images/gen-emoji/initial.webp)

絵文字を1つそれらしくつくること自体は、もう難しくありません。問題は**2つ目から**です。同じプロンプトでも照明や彩度が変わり、単体では良くても並べるとセットに見えません。次のアイコンをつくるたびに同じ照明と質感を説明し直さなければならないなら、スタイルをそろえる作業は結局ユーザーの負担のままです。

そこで目指した使い方はシンプルでした。**リファレンス画像を1枚入れると、既存のセットに追加できる絵文字が出てくること。** ルールはツールが守り、ユーザーは何をつくるかを選ぶだけです。

---

## 何をつくったのか

**主な入力は画像です。** 写真だけでなく、キャラクターや平面の絵文字のような複雑な画像も受け取り、形を単純化して3Dアイコンにします。

**写真がなければキーワードでつくります。** ラベル付けしたリファレンスから合う例を探し、スタイルのヒントとして渡します。画面上でクリックして除外することもできます。

**ブランドカラーはデフォルトで入ります。** 元の色を残したいときだけ「ポイントカラーを除外」を選びます。

![Emoji Studioの生成画面。画像の添付、任意のキーワード、除外できる3つのスタイルリファレンス、ポイントカラー除外オプション、上部のレンダリング標準バージョン表示](/assets/images/gen-emoji/hero.jpg)

## 実際に使った場面

業務でプロダクトを改修し、アイコン全体を3Dに切り替えるときにこのツールを使いました。毎日開くツールではありませんが、アイコンをまとめて新しいスタイルに移す時期には欠かせないものでした。このとき最も重要だったのは、別々につくってもひとつのセットに見えることでした。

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
<figcaption>このツールでつくり、実際に使ったアイコンから代表的な12個です。イベント・食べ物・動物・感情・天気・ステータス表示と性格の異なる対象ですが、光の向きと質感、単純化の度合いがそろっているため、ひとつのセットとして読めます。</figcaption>
</figure>

<div class="shots">
  <img src="/assets/images/gen-emoji/product-signup-complete.jpg" alt="会員登録完了画面。ピンクと白のストライプのクラッカーから紙吹雪が飛び出す3Dアイコン" style="height:360px;border:1px solid #e5e7eb;border-radius:8px;" loading="lazy">
  <img src="/assets/images/gen-emoji/product-error.jpg" alt="一時的なエラー画面。ピンクの円の中に白い感嘆符がある3Dアイコン" style="height:360px;border:1px solid #e5e7eb;border-radius:8px;" loading="lazy">
  <img src="/assets/images/gen-emoji/product-password-changed.jpg" alt="パスワード変更完了画面。黄色い本体にピンクの帯が巻かれた3D南京錠アイコン" style="height:360px;border:1px solid #e5e7eb;border-radius:8px;" loading="lazy">
</div>

*改修したプロダクトの会員登録完了・エラー・パスワード変更画面。場面の異なるアイコンですが光の向きと質感が同じで、3つとも1面以上にMAKESTARピンクが入っています。*

### デザインセンターに公開してから

MVPを社内のデザインセンターのチャンネルで公開し、APIキーの発行方法とあわせて使い方を投稿しました。想定していた使い方は「リファレンス画像を入れてセットに合うアイコンをつくること」でしたが、実際に返ってきたフィードバックは、私が試していない入力についてのものでした。

- **画質の低い実写写真。** プロダクトスクワッドの方が解像度の低い参考写真を入れてみて、そういう写真でもきれいに変換されると教えてくれました。私はきれいなリファレンスしか試していませんでした。
- **切れた画像とキーワードのみの入力。** デザインチームの方は一部が切れた画像を入れてみて、切れた部分までそれらしく補完されると言ってくれました。画像なしでキーワードだけを入れる経路もあわせて確認してくれました。

ツールをつくった本人は、ツールがうまく動く入力ばかり試してしまいがちです。ほかの職種の人がそれぞれの業務資料をそのまま入れてみたことで、入力の幅が自分の設計より広いことに気づきました。

{% include figure.html src="/assets/images/gen-emoji/slack-post.jpg" alt="社内チャンネルに投稿した公開告知。ツールの紹介と3ステップの使い方、7月までのP1計画、このツールでつくった絵文字6枚が添付されています。" caption="私が投稿した公開告知です。使い方とあわせて、個人のAPIキーを入れる方法を先に書きました。会社アカウントのキーには呼び出し上限があると分かっていたからです。名前とチャンネル名はぼかしています。" iw=1261 ih=952 %}

{% include figure.html src="/assets/images/gen-emoji/slack-replies.jpg" alt="公開告知についた4件のコメント。クマの写真を3Dのクマ絵文字に変えた結果と、一部が切れたキャラクター画像から顔を完成させた結果の2枚が添付されています。" caption="返ってきた反応です。真ん中の2件が私の試していなかった入力で、画質の低いクマの写真1枚と、一部が切れたキャラクター画像です。最後のコメントは、翌日APIキーが回収された件です。" width="text" iw=924 ih=1175 %}

公開の翌日、会社アカウントで発行したAPIキーは回収されました。呼び出し上限があり、複数人が同時に使うには向いていなかったためです。個人キーを入れる経路を最初から用意しておいたことが、このときの唯一の備えでした。

---

## 200個のリファレンスをどの軸で分けたか

写真がなくてもセットに合う結果を出すには、入力された単語から参照すべきリファレンスを見つけられる必要がありました。そこでFluent 3Dのリファレンス200個に自分でラベルを付けました。この分類をどの軸で分けるかが、この作業でいちばん長く悩んだ部分です。

まず、サンプル1件が持つべきフィールドを決めました。`id` · `label` · `category` · `keywords` · `colors`は必須、`shape`と`mood`は推奨です。

{% include figure.html src="/assets/images/gen-emoji/sheet-dataset.jpg" alt="リファレンスデータセットのシート。id・label・category・shape・mood・colors・keywords・src・sourcePathの9列に200行が入っています。" caption="リファレンスデータセットのシートの先頭18行です。列の1つひとつが検索軸になります。keywordsには英語と韓国語の別名を両方入れました。" iw=1568 ih=575 %}

検索軸を**意味(カテゴリ) · 別名(キーワード) · 形 · ムード · 色**の5つに分けたのは、ユーザーの探し方が1つではないからです。「メダル」で探す人もいれば「1位」で探す人もいて、言葉が思い浮かばず「金色の丸いもの」で探す人もいます。キーワードに韓国語の別名を入れたのも同じ理由です。

カテゴリは39個に分けました。多い順に、顔32 · ジェスチャー13 · 自然11 · 動物11 · コマース10 · 食べ物9 · イベント8 · メディア8 · 感情7 · ファンダム7 · 金融6 · 達成6です。コマースとファンダムが独立したカテゴリになったのは、このツールの使われる場がK-POPコマースだからです。汎用的な絵文字の分類をそのまま持ってきていたら生まれなかった軸です。

そして、セットが共有すべき視覚条件を表で固定しました。照明・色・鏡面反射・形・フレーミング・背景の6グループに17項目で、現在のバージョンは`phase3-render-standard-v6-3`です。

{% include figure.html src="/assets/images/gen-emoji/sheet-render-standard.jpg" alt="レンダリング標準のシート。照明・色と表面・鏡面反射・形と輪郭・フレーミング・背景の6グループに17の基準が書かれています。" caption="レンダリング標準のシートです。「余白をたっぷり」のような言葉の代わりに、明度0.82〜0.92、キャンバスの86〜88%といった数字で書きました。モデルが解釈する余地を減らすためです。" iw=1568 ih=545 %}

最後に、アセットを1件つくるときのチェックリストを用意しました。参照画像の確保 → メタフィールドの記入 → プロンプトバージョンの固定 → 生成 → レンダリング標準への適合確認 → 背景・サイズ・フォーマットの確認 → good/hold/rejectの分類 → 出典・ライセンスの記録、の順です。同じ基準で次の人が続けてつくれるようにするには、成果物よりもこの手順が残るべきだと考えました。

## プロンプトはこう組み立てられます

ユーザーが画面で選ぶのは、キーワード、画像、絵文字のタイプ、品質プリセット、そしてポイントカラーを外すかどうかです。ツールはこれらの選択を英語のプロンプト1枚に組み立ててモデルに渡します。プロンプトは9つのブロックに分かれていて、そのほとんどはユーザーが何を選んでも変わりません。

<figure class="wide-figure ds-table">
  <div class="scroll"><table><colgroup><col style="width:24%"><col style="width:42%"><col style="width:34%"></colgroup><thead><tr><th>ブロック</th><th>内容</th><th>誰が決めるか</th></tr></thead><tbody><tr><td><code>Task</code></td><td>何をつくるかを1行で</td><td>キーワード・画像の有無によって文が変わる</td></tr><tr><td><code>Output format</code></td><td>正方形の画像1枚、文字・透かし・モックアップなし</td><td>固定</td></tr><tr><td><code>Subject specification</code></td><td>絵文字のタイプと品質プリセット</td><td><b>ユーザーが選択</b> — タイプ6種 × プリセット4種</td></tr><tr><td><code>Style direction</code></td><td>対象は1つ、大きなシルエット、2〜3色</td><td>固定</td></tr><tr><td><code>Rendering standard</code></td><td>照明・色・ツヤ・輪郭・フレーミング・背景</td><td>固定 · レンダリング標準シートと同じ数字</td></tr><tr><td><code>Brand accent color</code></td><td>1面以上にMAKESTARピンク</td><td><b>デフォルトで入る</b> · 「ポイントカラーを除外」を選ぶと外れる</td></tr><tr><td><code>Reference image handling</code></td><td>画像から取り込むものと捨てるもの</td><td><b>画像を添付したときだけ</b>入る</td></tr><tr><td><code>Negative constraints</code></td><td>実写・イラスト・画面・シーン・複数の対象は禁止</td><td>固定</td></tr><tr><td><code>Final quality target</code></td><td>「ひとつのセットのアプリ絵文字のように」</td><td>固定</td></tr></tbody></table></div>
  <figcaption>生成プロンプトの9つのブロック。ユーザーの選択で変わるのは、タイプ・プリセット、ピンクのルール、画像ブロックの3か所だけです。</figcaption>
</figure>

変わるブロックは、あらかじめ決めた文をまるごと差し替えます。タイプはBasic · Cute · Event/Gift · Finance/Reward · Profile · App Iconの6種類で、それぞれ方向性を1行で書きました。たとえばApp Iconは「小さく中央にまとまったシンボル、はっきりしたシルエット、細かい装飾なし」です。プリセットはSimple · Cute · Icon · Rewardの4種類で、ディテールをどこまで許すかを決めます。デフォルトのSimpleは「対象は1つ、最小限のディテール、2〜3色」で、Rewardだけがお祝いの要素を1つ許します。

ユーザーに自由に文を書かせなかったのは、先ほどの初期結果と同じ理由です。文が変われば結果も変わります。選べるものはいくつかの名前にまとめ、その名前が指す文はツール側で決めておきました。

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

レンダリング標準シートの数字は、そのままプロンプトに入ります。「明るく鮮やかに」や「余白は適度に」といった表現は使いませんでした。

```text
Color and surface
- bright, vivid candy/toy colors: high brightness (value ~0.82-0.92)
  with medium-high saturation (~0.5-0.7), never neon, never muted
Framing
- the subject fills the frame tightly: it should span about 86-88%
  of the square canvas with only ~6-10% margin on each side
- do not change zoom level or camera distance between variations
```

後で触れるMAKESTARピンクのルールも、独立したブロックとして付きます。「ポイントカラーを除外」を選ぶとこのブロックだけが外れ、残りはそのままです。

```text
Brand accent color
- include Makestar's signature pink on at least one surface of the subject
- decide which surface and how much area from the subject itself
- keep the colors that identify the subject in their own tone;
  add the pink, do not recolor the whole subject
```

## 判断が必要だった場面

### 1. ユーザーが毎回決めなくてよいことを数字で書いた

「Fluent 3Dスタイルでつくって」は指示ではなく期待です。モデルは毎回違うように解釈します。そこで、ユーザーがプロンプトに書かなくても守られるべき条件を決め、解釈の余地がないよう数字とルールで書きました。

最初に決めたのは、正方形のキャンバスの中で対象が占める割合でした。横長のハンバーガーと縦長のヘッドセットを並べても片方だけが妙に小さく見えないよう、対象がキャンバスの86〜88%を占めるようにしました。続いて、さまざまな題材を生成して比べながら、光の向きと強さ、表面のツヤを調整しました。光は左上からやわらかく入り、ガラスや金属は固有の色と反射を残します。

### 2. 画像1枚から何を取り込み、何を捨てるかを決めた

添付画像をそのまま渡すと、元の画像をまねた結果が出てきます。他人の写真やブランドの画像なら、それ自体が問題になります。逆に捨てすぎると、ユーザーが選んだ対象が何だったのかが消えてしまいます。

そこで、まず画像を分析して対象の形と向き、主な色だけを読み取り、写真の背景や文字、ロゴは生成段階に渡さないようにしました。ろうそくの立ったケーキの写真なら、ケーキの形とろうそくの位置は活かし、撮影場所の照明はセットの基準に置き換えます。参照は「こういう形と色」まで。その先は複製です。その線を引くのはユーザーではなくツールです。

<figure class="fig pairs">
<ul class="pairs-list">
  <li><img src="/assets/images/gen-emoji/pairs/in-hourglass.jpg" alt="グレーの背景で撮った砂時計の写真" loading="lazy"><span class="pairs-arrow" aria-hidden="true">→</span><img src="/assets/images/gen-emoji/pairs/out-hourglass.jpg" alt="白背景の3D砂時計絵文字" loading="lazy"></li>
  <li><img src="/assets/images/gen-emoji/pairs/in-burger.jpg" alt="木のまな板にのったハンバーガーの写真" loading="lazy"><span class="pairs-arrow" aria-hidden="true">→</span><img src="/assets/images/gen-emoji/pairs/out-burger.jpg" alt="白背景の3Dハンバーガー絵文字" loading="lazy"></li>
  <li><img src="/assets/images/gen-emoji/pairs/in-fries.jpg" alt="マクドナルドのロゴが入ったフライドポテトのパッケージ写真" loading="lazy"><span class="pairs-arrow" aria-hidden="true">→</span><img src="/assets/images/gen-emoji/pairs/out-fries.jpg" alt="ロゴが消えた3Dフライドポテト絵文字" loading="lazy"></li>
</ul>
<figcaption>写真から取り込むのは形と主な色だけです。撮影場所の背景や照明、パッケージのロゴは生成段階に渡しません。右側はすべて同じ照明と質感でつくり直した結果です。</figcaption>
</figure>

<figure class="fig pairs">
<ul class="pairs-list">
  <li><img src="/assets/images/gen-emoji/pairs/in-balloon.jpg" alt="HAPPY BIRTHDAYの文字が入った風船のカード画像" loading="lazy"><span class="pairs-arrow" aria-hidden="true">→</span><img src="/assets/images/gen-emoji/pairs/out-balloon.jpg" alt="文字がなく風船の束だけが残った3D絵文字" loading="lazy"></li>
  <li><img src="/assets/images/gen-emoji/pairs/in-drinks.jpg" alt="屋外のテーブルに置かれた3杯のドリンクの写真" loading="lazy"><span class="pairs-arrow" aria-hidden="true">→</span><img src="/assets/images/gen-emoji/pairs/out-drinks.jpg" alt="1杯に単純化された3Dドリンク絵文字" loading="lazy"></li>
</ul>
<figcaption>複雑な構成も1つの対象に単純化されます。左のカードの文字は消えて風船だけが残り、3杯のドリンクは1杯になりました。</figcaption>
</figure>

写真がないときは、先ほどラベル付けした200個のリファレンスから入力した単語に合う候補を探し、最大3つを参照として渡します。ユーザーが毎回ライブラリを探して例を見つけていた作業を、ツールに移したわけです。

### 3. 最後に加えた条件は「1面」でした

構図と照明、質感を何度も調整したあと、プロンプトに1行を加えました。**「1面以上の表面にMAKESTARの代表カラーを含めること。」** どの部分をどれだけ塗るかは、対象によって変わるよう開けておきました。このルールはデフォルトでオンになっていて、元の色をそのまま使いたいときだけ生成画面で「ポイントカラーを除外」を選びます。ルールはデフォルト値が守り、例外は人が明示的に開くほうが正しいと考えました。

![最終の生成結果。ハート、ケーキ、通知、封筒に異なる面積で適用されたMAKESTARピンク](/assets/images/gen-emoji/final.webp)

ハートは表面全体がMAKESTARのピンクで、白い封筒には封印のように貼られた小さなハートにだけ同じ色が入りました。ケーキではろうそくの炎の黄色が活きていて、ろうそくと台座にピンクが見えます。通知の絵文字では、白い感嘆符の後ろの丸い面がその役割を担っています。

最後の比較では、ピンクを最も広く使ったハートと、最も少なく使った封筒を並べて見ました。色が占める面積は違っても、光の当たる向きと丸い表面に浮かぶツヤはつながっていました。異なるモノがそれぞれの特徴を保ちながら、同じセットに見えました。リファレンス1枚で次の絵文字を追加できると判断したのは、このときです。

### 4. 今どのルールで生成しているかを画面に表示した

生成結果がおかしいとき、ユーザーはまず自分の入力を疑います。しかし原因がプロンプトのルールにあることも少なくありません。ルールは修正され続けるのに、そのことが画面に見えなければ、ユーザーは同じ入力を何度も入れ直すことになります。

そこで生成画面の上部に、現在のレンダリング標準のバージョン(`phase3-render-standard-v6-3`)と使用中のモデルを常に表示し、結果ごとにどのバージョンで生成されたかも残しました。結果を比べるときに入力が違ったのかルールが違ったのかを区別でき、ルールを直したあとに良くなったのか悪くなったのかも数えられます。
