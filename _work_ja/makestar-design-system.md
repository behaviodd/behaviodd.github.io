---
layout: project
title: デザイナーと開発者、LLMが一緒に使うデザインシステム
company: MAKESTAR
period: 2025–2026
role: デザイントークン・コンポーネント・ガイド制作（デザイナー2名）
order: 1
card_year: "2025~2026"
cover: /assets/work/makestar-ds-cover.png
zoom_cover: true
cover_alt: MAKESTARデザインシステムガイドのボタンページと、design.mdのAgent Rules Card
description: MAKESTARのコマースと管理画面で使われているデザインシステムです。デザイナーと開発者、LLMが同じルールを読み、社員の誰もがMAKESTARらしい画面をつくれるようにしました。
tags: ["with LLM", "デザインシステム"]
tint: blue
# 一覧サムネイル：カラートークン → 状態 → コンポーネントの3セットが切り替わります（SVGなので拡大しても崩れません）
thumb_cycle:
  - ["/assets/work/ds-thumb/color-1.svg", "/assets/work/ds-thumb/color-2.svg", "/assets/work/ds-thumb/color-3.svg"]
  - ["/assets/work/ds-thumb/state-1.svg", "/assets/work/ds-thumb/state-2.svg", "/assets/work/ds-thumb/state-3.svg"]
  - ["/assets/work/ds-thumb/shape-1.svg", "/assets/work/ds-thumb/shape-2.svg", "/assets/work/ds-thumb/shape-3.svg"]
cover_alt_cycle: ピンク・ブルー・パープルのカラートークン、ボタンの通常・フォーカス・無効状態、チップ・入力・カードのコンポーネント
frame: /assets/frames/makestar-design-system.jpg
tldr:
  - "全社に下ったAXの大号令。バイブコーディングで次々と生まれる社内ツールと、デザインシステムを知らないエージェントがそれぞれの好みで描く画面。"
  - "デザイナーと開発者のためのトークン・コンポーネント・ガイド。エージェントのためのdesign.md。デザイナー2名、貢献度70%。"
  - "コンポーネント19種とセマンティックトークン215個。デザイナーなしでつくった運用ツールにも行き渡ったMAKESTARのデザイン。"
lang: ja
ref: makestar-design-system
permalink: /ja/work/makestar-design-system/
---

{% include ai-notice.html %}

MAKESTARデザインシステムVol.2は、コマースと運用の管理画面をひとそろいのトークンとコンポーネントでまとめたデザインシステムです。[MAKESTAR公式ストア](https://www.makestar.com/)の商品詳細から決済、マイページ、運用の管理画面まで、すべての画面がこのシステムでつくられています。

もともとこのシステムを読むのはデザイナーと開発者でした。いまはもうひとりいます。社員たちのAIエージェントです。

## みんながバイブコーディングを始めた日

ある日、全社にAXの風が吹きました。AXチームが新しくでき、毎週木曜日にはAI Thursdayという勉強会が開かれるようになりました。ほどなくして、バイブコーディングでつくった業務ツールが社内のあちこちで次々と生まれました。

うれしいことでした。画面さえ除けば。Figmaのカンプは消え、社員ごとのエージェントがそれぞれの好みで画面を描きました。デザインシステムがあることを知らない社員もいれば、知っていてもそれほど大事ではないと考える社員もいました。

MAKESTARのプロダクトデザイナーは4人です。デザインシステムを主につくっているのはそのうちの2人です。2人で全社員のツールをひとつずつチェックすることはできません。デザイナーがいない場所でもルールが伝わる必要がありました。

## もともとあった宿題

エージェント以前から解けていない問題がありました。開発者が実装したデザインシステムは、一度でデザインチェックを通ることがほとんどありませんでした。モーションの速さやスケルトンの形のように、言葉でも文書でも説明しにくいものは特にそうでした。

人にさえ伝えにくいルールを、エージェントに伝えなければなりません。そこでルールを2つの方向で整理しました。人が見て触って理解するガイドと、LLMが読んで判定できるドキュメントです。

## 管理画面とコマース、ルールを2つに

社員が主につくるのは管理画面です。そこで管理画面のレイアウトは1種類に固定しました。

コマースの画面は、もともとデザイナーだけが手を入れる領域でした。やがて事業部がイベントページや特集ページを自分たちでつくれるようになりました。ユーザー向けの画面ではレイアウトの自由をある程度認め、その代わりにコンポーネントとパネルの使い方を固定しました。

どちらの画面にも共通する基準は3行です。

- トークンは名前に書かれた用途にだけ使う。
- 1画面に代表CTAはひとつだけ。
- 代表CTAはMAKESTARのブランドカラーで塗る。

<figure class="wide-figure ds-demo ds-col">
  <iframe src="{{ '/assets/work/ds/surface.html' | relative_url }}" title="ConsumerとInternalのサーフェス比較プレビュー" loading="lazy" style="width:100%;height:760px;border:0;display:block"></iframe>
</figure>

## 名前だけで選べるトークン

トークンはパレットとセマンティックの2階層に分け、コンポーネントにはセマンティックトークンだけを使うようにしました。セマンティックトークンは文字色（`fg`）、背景（`bg`）、線（`border`）を中心に、surface、blanket、shadowへと続きます。

`--token-border-focused`はフォーカス状態の枠線の色です。名前を読むだけでどこに使うかがわかります。人にとっても便利ですが、エージェントにとっては特に重要です。エージェントは色を見て選びません。名前を読んで選びます。

<figure class="wide-figure ds-col">
  <a href="{{ '/assets/work/makestar-token-names.png' | relative_url }}"><img src="{{ '/assets/work/makestar-token-names.png' | relative_url }}" alt="MAKESTARカラーガイドのトークン名の構造と、前景・背景・フォーカス枠線の例" loading="lazy"></a>
  <figcaption>カラートークン名は役割を基準に構成し、必要に応じてブランドと状態を付け加えます。</figcaption>
</figure>

## 1pxが積み重なると

色の次によく使う値はパディングと余白です。1pxずつずれた余白も、画面が何枚も集まるとすぐに目立ちます。余白も色と同じようにまずスケールを決め、段階ごとの使用条件をトークンにしました。角丸は4、8、12、16と円形に決め、影はツールチップやトースト、ドロップダウン、ダイアログのように浮いている要素にだけ使います。

<figure class="wide-figure ds-col">
  <div class="ds-shots">
    <a href="{{ '/assets/work/ds-objects/radius.png' | relative_url }}"><img src="{{ '/assets/work/ds-objects/radius.png' | relative_url }}" alt="FigmaオブジェクトスタイルガイドのRadiusページ。4・8・12・16と円形の角丸を使うコンポーネントの例と説明" loading="lazy"></a>
    <a href="{{ '/assets/work/ds-objects/shadow.png' | relative_url }}"><img src="{{ '/assets/work/ds-objects/shadow.png' | relative_url }}" alt="FigmaオブジェクトスタイルガイドのDrop Shadowページ。影を使うツールチップ・トースト・ドロップダウン・ダイアログの例と適用基準" loading="lazy"></a>
  </div>
  <figcaption>FigmaオブジェクトスタイルガイドのRadius・Drop Shadowページ。画像を押すと原寸で開きます。</figcaption>
</figure>

## 言葉では説明できないもの

いちばん苦労したのはモーションです。「もう少しなめらかに」は人によって受け取り方が違います。そこで数字で決めました。

イージングは4種類、持続時間は4段階です。基本は200msです。登場は`ease-out`、退場は`ease-in`を使い、色や不透明度だけが変わるときは`linear`を使います。移動距離が長く、要素が大きいほど時間を長くし、退場は登場より短くします。

アクセシビリティの基準も一緒に決めました。視差効果を減らす設定（`prefers-reduced-motion: reduce`）をオンにしたユーザーには、大きな移動や拡大、パララックスの代わりに不透明度の切り替えか即時の切り替えを見せます。点滅は1秒に3回を超えません。モーションだけで意味を伝えることはせず、テキストやアイコン、色のような止まった手がかりを一緒に置きます。

<figure class="wide-figure ds-col">
  <div class="ds-shots ds-shots--one"><a href="{{ '/assets/work/ds-objects/motion.png' | relative_url }}"><img src="{{ '/assets/work/ds-objects/motion.png' | relative_url }}" alt="FigmaオブジェクトスタイルガイドのMotionページ。モーションの4つの原則、イージングカーブ4種、持続時間4段階" loading="lazy"></a></div>
  <figcaption>Motionページの原則・イージング・持続時間。値はFigmaの変数コレクション「Motion」に登録し、コンポーネントから参照します。</figcaption>
</figure>

ローディング表示は、わかっている情報によって選びます。進捗がわかればProgress、レイアウトがわかればSkeleton、どちらもわからなければSpinnerです。0.3秒以内に終わる処理では何も表示しません。

<figure class="wide-figure ds-col">
  <div class="ds-shots">
    <a href="{{ '/assets/work/ds-objects/skeleton.png' | relative_url }}"><img src="{{ '/assets/work/ds-objects/skeleton.png' | relative_url }}" alt="FigmaオブジェクトスタイルガイドのSkeletonページ。テキスト・円形・四角形・角丸四角形・組み合わせのプリミティブ" loading="lazy"></a>
    <a href="{{ '/assets/work/ds-objects/spinner.png' | relative_url }}"><img src="{{ '/assets/work/ds-objects/spinner.png' | relative_url }}" alt="FigmaオブジェクトスタイルガイドのSpinnerページ。構造、サイズ、カラートークン、配置、使用条件" loading="lazy"></a>
  </div>
  <figcaption>Skeleton・Spinnerページ。プリミティブの構成と、サイズ・配置・使用条件を定義しました。</figcaption>
</figure>

## いちばん押されるボタンから

コンポーネントの状態は、いちばんよく使うボタンから定義しました。`キャンセル`と`応募する`が並んでいるときは、主要な操作である`応募する`だけをピンクで塗ります。キーボードでフォーカスが移ってくると、ピンクはそのままにして外側に青いリングを付けます。どれが主要な操作か、いまどこにいるかを一度に見せます。

<figure class="wide-figure ds-demo ds-col">
  <iframe src="{{ '/assets/work/ds/button.html' | relative_url }}" title="ボタンの状態とトークンのプレビュー" loading="lazy" style="width:100%;height:520px;border:0;display:block"></iframe>
  <figcaption>Type・Style・Sizeとライト・ダークモードごとのボタンの6つの状態。状態を選ぶと適用されているトークンが表示され、「応募する」を押すと処理中の状態を確認できます。（<a href="{{ '/assets/work/ds/button.html' | relative_url }}">新しいウィンドウで開く</a>）</figcaption>
</figure>

## 一日中さわる表

運用画面でいちばん長くさわるのはデータテーブルです。列幅を調整する境界は、目に見える線3pxとポインターがつかめる領域16pxに分けました。表の線を太くしなくても正確につかめます。並べ替えはヘッダーのホバー状態と並び順を別々に管理し、セルは閲覧、選択、入力、画像確認の用途で分けました。

<figure class="wide-figure ds-demo ds-col">
  <iframe src="{{ '/assets/work/ds/table.html' | relative_url }}" title="データテーブルの列幅調整プレビュー" loading="lazy" style="width:100%;height:440px;border:0;display:block"></iframe>
  <figcaption>列の境界をドラッグして幅を、ヘッダーを押して並び順を変えられます。</figcaption>
</figure>

## 人が読むドキュメント、LLMが読むドキュメント

Webガイドは、人が見て押してみて理解するためにつくったドキュメントです。ほとんどがプレビューとスタイルコードなので、LLMがここからルールだけを拾い出すのは難しいです。

そこでドキュメントを分けました。判断が必要な内容は人が書き、ソースからつくれる内容は自動で生成します。手で書くドキュメントは`design.md`ひとつだけです。選択基準と禁止事項、検収基準が入っています。トークンの値とコンポーネント仕様は、ソースが変わるとファイルもつくり直されます。

<figure class="wide-figure ds-table ds-col">
  <div class="scroll"><table><colgroup><col style="width:30%"><col style="width:46%"><col style="width:24%"></colgroup><thead><tr><th>ファイル</th><th>内容</th><th>作成方法</th></tr></thead><tbody><tr><td><code>llms.txt</code></td><td>LLM向けのサイト案内、ファイルを読む順序</td><td>自動生成</td></tr><tr><td><code>design.md</code></td><td>選択基準、禁止事項と代替方法、検収基準</td><td><b>手書き</b></td></tr><tr><td><code>tokens.json</code> · <code>tokens.css</code></td><td>色・タイポグラフィ・角丸・余白の値</td><td>トークンソースから生成</td></tr><tr><td><code>components.json</code></td><td>コンポーネント一覧、プロパティ、使用例、デザインとコードのプロパティ名の対応</td><td>コンポーネント仕様から生成</td></tr><tr><td><code>icons.json</code></td><td>アイコン名の一覧</td><td>アイコンセットから生成</td></tr></tbody></table></div>
  <figcaption>LLMに提供する6種類のファイル。手で書くドキュメントは<code>design.md</code>ひとつで、残りはソースが変わると一緒に再生成されます。</figcaption>
</figure>

ファイルを分けても、`design.md`に値が別に書かれていればソースとずれることがあります。そこで`llms.txt`の冒頭に項目ごとのソースの場所を書き、2つが違うときはソースに従うと言い切りました。

MCPサーバーで提供する方法も検討しました。接続して設定する手順は、LLMに慣れていない社員にはハードルが高すぎました。そこで、URLを渡すだけですぐに読める静的ファイルとして公開しました。

## 20億トークン

`design.md`は、サーフェス、色、余白、タイポグラフィ、角丸、ボタン、モーション、アイコン、アクセシビリティまで15の節があります。エージェントが毎回すべてを読むと、いまの作業に関係のないルールまで読んでしまい、恐ろしいほどトークンを食います。ある日見てみたら、20億トークンが積み上がっていました。

{% include figure.html src="/assets/work/ds/token-cost-chat.png" alt="社内メッセンジャーのメッセージ：わあ！デザイナーのトークンより安い！" width="narrow" iw=580 ih=108 %}

そこでドキュメントの先頭にルール7つのAgent Rules Cardを置き、エージェントにはこれだけを常に読ませることにしました。再実装の禁止、セマンティックトークンのみ使用、状態色の固定、ライトモード優先、グラデーションとパッケージコンポーネントの再定義の禁止のように、すべての画面に例外なくかかるルールです。残りの節は必要なときだけ読み込みます。

<details markdown="1" open>
<summary><b>design.mdの一部</b>：常に読み込まれるAgent Rules Card</summary>

````markdown
> ## ⚡ Agent Rules Card — これだけ常に読み込む（残りは必要なときに）
>
> 1. **import、再実装禁止。** UI = パッケージコンポーネントの組み合わせ。DSのexportと
>    重なるコンポーネントをローカルに新しくつくりません。
> 2. **セマンティックトークンのみ。** hex・パレット（`--color-*`）の直接使用は禁止。
>    色は`--token-fg-*`・`--token-bg-*`・`--token-border-*`のみ。
> 3. **状態色の固定。** Focused=Blue（`--token-border-focused`）。
>    Brand1ピンクのソリッドCTAは**1画面に1つ**。
>
> …（4 ライト優先 · 5 禁止 · 6 角丸・アイコン · 7 サーフェス 省略）
````

</details>

## 「なるべく」は許可になる

最初に書いたルールには「なるべく避ける」のような言葉が混ざっていました。人は文脈を見て判断します。LLMはこれを例外を認めるという意味で読みます。

そこで、すすめる言葉をすべて合格条件に書き換えました。「1画面にピンクのCTAはちょうど1つ」「タッチ画面のボタンは48px以上」のように、数字で判定できるように書きました。禁止項目のあとには`→`で代わりの方法を付けました。禁止（✗）を破れば差し戻し、必須（✓）を守れば合格です。判断に迷うときはより厳しいほうに従い、例外はコンポーネント仕様に書かれた値だけを認めます。

<details markdown="1" open>
<summary><b>design.mdの一部</b>：サーフェスの節の必須項目と禁止項目</summary>

````markdown
**✓ DO — 必須**
- サーフェスに合った基本サイズ・ナビ・モーダルを使う
  （Consumer=BottomSheet·xl、Internal=Dialog·md）。

**✗ DON'T — 違反時は差し戻し**
- Consumerにデスクトップの密度（mdボタン・複数CTA）。→ xl・単一CTA。
- Internalにモバイル専用パターン（BottomSheetをデスクトップの基本モーダルに）。→ Dialog。
````

</details>

<figure class="wide-figure ds-demo ds-col">
  <iframe src="{{ '/assets/work/ds/designmd.html' | relative_url }}" title="design.md検収例のプレビュー" loading="lazy" style="width:100%;height:720px;border:0;display:block"></iframe>
</figure>

## デザイナーなしで生まれた画面

いまのデザインシステムは、コンポーネント19種とセマンティックトークン215個です。カンプになかったインタラクション状態は、コンポーネントごとに6つ定義しました。密度の違う管理画面とコマースは、共通の基準とサーフェスごとの基準に分けてひとつのシステムに収めました。

下は事業運営チームがデザイナーなしでつくった運用ツールです。サイドバー、タブ、検索フィールド、データテーブルはすべてシステムのものです。

{% include figure.html src="/assets/work/makestar-ds-ops-tool.png" alt="事業運営チームがつくった在庫割り当て運用ツールの顧客特記事項画面。サイドバー、タブ、検索フィールド、データテーブルで構成され、顧客情報はぼかしで隠されている" caption="事業運営チームがデザイナーなしで制作した運用ツールの顧客特記事項画面。" width="text" zoom=true iw=2880 ih=1800 %}

デザイナーはFigmaで、開発者はWebガイドで、エージェントは`design.md`で同じルールを見ます。[MAKESTARデザインシステムガイド](https://makestar-ds-docs.vercel.app/) · [design.md](https://makestar-ds-docs.vercel.app/design.md)

## やってみて残ったこと

**エージェントは名前を読みます。** 用途が書かれたトークン名は、人よりもエージェントにとって大きな違いを生みました。

**いつも読むものと、必要なときに読むものを分けます。** エージェントが毎回読むのは先頭のルール7つだけです。トークンを節約しながら、必ず守るべきルールは抜け落ちません。

**すすめる言葉はルールではありません。** 人にはやさしい「なるべく」が、エージェントには抜け道でした。判定できるように書いてこそ守られます。

コードライブラリを最初につくった話は、[Design System構築記]({{ '/blog/design-system/' | relative_url }})に別にまとめています。

<script>
addEventListener('message', e => {
  const h = e.data && e.data.dsHeight;
  if (h) document.querySelectorAll('.ds-demo iframe').forEach(f => { if (f.contentWindow === e.source) f.style.height = h + 'px'; });
});
</script>
