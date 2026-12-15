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
description: MAKESTARのコマースと管理画面全体で使われているデザインシステムです。デザイナーと開発者はもちろん、LLMまで同じルールを読み、全員でひとつのプロダクトをつくれるようにしました。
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
  - "全社にAXの号令(?)がかかります。誰もがCodexやClaude Codeで「バイブコーディング」を始め、社内の「便利ツール」が次々と生まれます。そのツールのデザインを、まるごとMAKESTARらしく守り抜けるでしょうか？"
  - "社員のエージェントとデザイナー、開発者のために、デザイントークン、コンポーネント、利用ガイドをつくりました。エージェントにはdesign.mdファイルを、つくり手にはトークンとコンポーネントの仕様を渡しました。（デザイナー2名、貢献度70%）"
  - "体系的に整理したトークン仕様とよく使うコンポーネント、デザインガイドラインをファイルとして公開しました。おかげで、プロダクト組織の外の社員がつくるツールにもMAKESTARのデザインをまとわせて出せるようになりました。"
lang: ja
ref: makestar-design-system
permalink: /ja/work/makestar-design-system/
---

{% include ai-notice.html %}

## プロジェクト概要

MAKESTARデザインシステムVol.2は、コマースと運用のための管理画面をひとそろいのトークンとコンポーネントでまとめたデザインシステムです。[MAKESTAR公式ストア](https://www.makestar.com/)の商品詳細（PDP）から決済、マイページ、運用の管理画面まで、すべてのプロダクトに適用されています。

そんなある日、全社にAXの風が吹き始めました。AXチームが新設され、社員がエージェントを十分に使いこなせるよう、毎週AI Thursdayという勉強会が開かれるようになりました。やがて「バイブコーディング」でつくられた、社員それぞれの使い勝手を詰め込んだ社内業務ツールが次々と生まれ始めました。うちの会社のプロダクトデザイナーは4人、そのうちデザインシステムを主につくっているのはたった2人でした。2人だけで、社員全員の「見た目のよくない」バイブコーディングを止められたでしょうか？ プロダクトデザイナーはどこまで踏み込むべきなのでしょう？

## 課題

### デザイナーなしでつくられる画面（いちばん大きな課題）

社内にAXという考え方が広まり、LLMの利用が強く推奨されると、プロダクト開発以外の職種もLLMで自分の考えを形にしたプロトタイプや自動化ツールをつくり始めました。Figmaで描いて説明していた「デザインカンプ」は姿を消し、社員一人ひとりのAIエージェントが、持ち主の好みをたっぷり詰め込んだ製品やツールを生み出していきました。デザインシステムがあることをまったく知らない社員もいれば、あまり重要ではないと考える社員もいました。そこで、デザインのルールを明示的に伝える手段が必要でした。

### 開発者とデザイナーでは見え方が違う

デザイナーと開発者が宿命のようにぶつかり合い、勝ち残ったデザインだけが生き残るプロダクト組織では、開発者が実装したデザインシステムはたいてい(?)デザイナーの思い描くとおりにはなりません。一度でデザインチェックを通ることは、ほぼないと言っていいでしょう。そのうえ、モーションの速さや動き、スケルトンのような要素は、言葉でも文書でも伝えきれないところがありました。

## 解決のプロセス

### 1. 共通の基準とサーフェスごとの基準を分ける

社員の多くは管理画面で仕事をしているため、まず管理画面の構造（レイアウト）を1種類に固定しました。（この時点では、コマース画面はまだデザイナーしか触れない聖域でした。）やがて事業部がユーザー向けのイベントページや特集ページなど、さまざまな試みを自分たちでできるようになりました。そこでユーザー向けのプロダクトでは、レイアウトの自由度をある程度ゆるめる代わりに、MAKESTARならではのデザイン哲学を込められるよう、コンポーネントとパネルの使い方のガイドラインを固定しました。

そのほか、次の3つを共通の基準にしました。

**共通の基準**

- トークンは名前どおりの用途にだけ使う。
- 1画面に表示する代表CTAはひとつだけ。
- 代表CTAの色は必ずMAKESTARのブランドカラーにする。

<figure class="wide-figure ds-demo ds-col">
  <iframe src="{{ '/assets/work/ds/surface.html' | relative_url }}" title="ConsumerとInternalのサーフェス比較プレビュー" loading="lazy" style="width:100%;height:760px;border:0;display:block"></iframe>
</figure>

### 2. 用途にもとづくトークン名

デザイントークンはパレットとセマンティックの2階層で構成し、コンポーネントにはセマンティックトークンだけを使うよう徹底しました。セマンティックトークンはforeground（`fg`）、background（`bg`）、線（`border`）を筆頭に、surface、blanket、shadowといった要素で構成されています。たとえば`--token-border-focused`はフォーカス状態の枠線の色です。名前だけで用途がわかり、あとからダークモードやテーマを追加しても迷いません。

<figure class="wide-figure ds-col">
  <a href="{{ '/assets/work/makestar-token-names.png' | relative_url }}"><img src="{{ '/assets/work/makestar-token-names.png' | relative_url }}" alt="MAKESTARカラーガイドのトークン名の構造と、前景・背景・フォーカス枠線の例" loading="lazy"></a>
  <figcaption>カラートークン名は役割を基準に構成し、必要に応じてブランドと状態を付け加えます。</figcaption>
</figure>

### 3. パディングと余白、角、モーション、ローディングの基準

色の次によく使う値は、パディングと余白です。1画面だけなら差は小さく見えても、1pxずつ違う余白が画面ごとに積み重なると、一貫性が崩れます。そこで、カラートークンと同じようにまずスケールを決め、段階ごとの使用条件をトークンの値にしました。

<figure class="wide-figure ds-col">
  <div class="ds-shots">
    <a href="{{ '/assets/work/ds-objects/radius.png' | relative_url }}"><img src="{{ '/assets/work/ds-objects/radius.png' | relative_url }}" alt="FigmaオブジェクトスタイルガイドのRadiusページ。4・8・12・16と円形の角丸を使うコンポーネントの例と説明" loading="lazy"></a>
    <a href="{{ '/assets/work/ds-objects/shadow.png' | relative_url }}"><img src="{{ '/assets/work/ds-objects/shadow.png' | relative_url }}" alt="FigmaオブジェクトスタイルガイドのDrop Shadowページ。影を使うツールチップ・トースト・ドロップダウン・ダイアログの例と適用基準" loading="lazy"></a>
  </div>
  <figcaption>FigmaオブジェクトスタイルガイドのRadius・Drop Shadowページ。画像を押すと原寸で開きます。</figcaption>
</figure>

モーションは、目的があること、自然な加速と減速、作業の邪魔をしないこと、一貫性の4つの原則にもとづき、イージング4種類と持続時間4段階を定義しました。核となるルールは、登場は`ease-out`、退場は`ease-in`という非対称で、色と不透明度だけが変わる切り替えには`linear`を使います。基本の持続時間は200msで、移動距離や大きさに比例して長くし、退場はより短くします。

アクセシビリティの基準もあわせて決めました。`prefers-reduced-motion: reduce`の設定では、大きな移動、拡大、パララックスを不透明度の切り替えか即時の切り替えに置き換え、点滅は1秒に3回以下に制限します。モーションだけで意味を伝えないよう、テキスト、アイコン、色といった静的な手がかりも一緒に示します。

<figure class="wide-figure ds-col">
  <div class="ds-shots ds-shots--one"><a href="{{ '/assets/work/ds-objects/motion.png' | relative_url }}"><img src="{{ '/assets/work/ds-objects/motion.png' | relative_url }}" alt="FigmaオブジェクトスタイルガイドのMotionページ。モーションの4つの原則、イージングカーブ4種、持続時間4段階" loading="lazy"></a></div>
  <figcaption>Motionページの原則・イージング・持続時間。値はFigmaの変数コレクション「Motion」に登録し、コンポーネントから参照します。</figcaption>
</figure>

ローディング表示は、わかっている情報に応じて選びます。進捗がわかればProgress、レイアウトがわかればSkeleton、どちらもわからなければSpinnerを使い、0.3秒以内に終わる処理では何も表示しません。

<figure class="wide-figure ds-col">
  <div class="ds-shots">
    <a href="{{ '/assets/work/ds-objects/skeleton.png' | relative_url }}"><img src="{{ '/assets/work/ds-objects/skeleton.png' | relative_url }}" alt="FigmaオブジェクトスタイルガイドのSkeletonページ。テキスト・円形・四角形・角丸四角形・組み合わせのプリミティブ" loading="lazy"></a>
    <a href="{{ '/assets/work/ds-objects/spinner.png' | relative_url }}"><img src="{{ '/assets/work/ds-objects/spinner.png' | relative_url }}" alt="FigmaオブジェクトスタイルガイドのSpinnerページ。構造、サイズ、カラートークン、配置、使用条件" loading="lazy"></a>
  </div>
  <figcaption>Skeleton・Spinnerページ。プリミティブの構成と、サイズ・配置・使用条件を定義しました。</figcaption>
</figure>

### 4. ボタンのインタラクション状態の定義

いちばんよく使うボタンから状態を定義しました。`キャンセル`と`応募する`が並ぶときは、主要な操作である`応募する`だけをピンクで塗ります。キーボードのフォーカスが移ると、ピンクの面はそのままに外側へ青いリングを加え、主要な操作と現在のフォーカスを同時に示します。

<figure class="wide-figure ds-demo ds-col">
  <iframe src="{{ '/assets/work/ds/button.html' | relative_url }}" title="ボタンの状態とトークンのプレビュー" loading="lazy" style="width:100%;height:520px;border:0;display:block"></iframe>
  <figcaption>Type・Style・Sizeとライト・ダークモードごとのボタンの6つの状態。状態を選ぶと適用されているトークンが表示され、「応募する」を押すと処理中の状態を確認できます。（<a href="{{ '/assets/work/ds/button.html' | relative_url }}">新しいウィンドウで開く</a>）</figcaption>
</figure>

### 5. データテーブルの視覚要素と操作領域の分離

運用画面のデータテーブルは、何度も繰り返し操作するコンポーネントです。列幅を調整する境界は、見える線3pxとポインターが反応する領域16pxに分け、表の線を太くせずに操作の正確さを確保しました。並べ替えは、ヘッダーのホバー状態と並び順（未ソート、昇順、降順）を別々のプロパティで管理し、セルは閲覧、選択、入力、画像確認といった用途ごとに種類を分けました。

<figure class="wide-figure ds-demo ds-col">
  <iframe src="{{ '/assets/work/ds/table.html' | relative_url }}" title="データテーブルの列幅調整プレビュー" loading="lazy" style="width:100%;height:440px;border:0;display:block"></iframe>
  <figcaption>列の境界をドラッグして幅を、ヘッダーを押して並び順を変えられます。</figcaption>
</figure>

### 6. 人とLLMに合わせたドキュメントの分離

Webガイドは人が見て、触って理解するためのドキュメントなので、プレビューとスタイルコードの比重が大きく、LLMがルールだけを抜き出すのは難しくなります。

そこで、判断が必要な内容と、ソースから生成できる内容を分けました。`llms.txt`がファイルを読む順序を案内し、トークンの値とコンポーネント仕様はソースからファイルとして自動生成します。手で書くドキュメントは、選択基準、禁止事項、検収基準をまとめた`design.md`ひとつに絞り、手書きのドキュメントとソースがずれる余地をできるだけ小さくしました。

<figure class="wide-figure ds-table ds-col">
  <div class="scroll"><table><colgroup><col style="width:30%"><col style="width:46%"><col style="width:24%"></colgroup><thead><tr><th>ファイル</th><th>内容</th><th>作成方法</th></tr></thead><tbody><tr><td><code>llms.txt</code></td><td>LLM向けのサイト案内、ファイルを読む順序</td><td>自動生成</td></tr><tr><td><code>design.md</code></td><td>選択基準、禁止事項と代替方法、検収基準</td><td><b>手書き</b></td></tr><tr><td><code>tokens.json</code> · <code>tokens.css</code></td><td>色・タイポグラフィ・角丸・余白の値</td><td>トークンソースから生成</td></tr><tr><td><code>components.json</code></td><td>コンポーネント一覧、プロパティ、使用例、デザインとコードのプロパティ名の対応</td><td>コンポーネント仕様から生成</td></tr><tr><td><code>icons.json</code></td><td>アイコン名の一覧</td><td>アイコンセットから生成</td></tr></tbody></table></div>
  <figcaption>LLMに提供する6種類のファイル。手で書くドキュメントは<code>design.md</code>ひとつで、残りはソースが変わると一緒に再生成されます。</figcaption>
</figure>

### 7. 値はひとつのソースだけを見るよう明記する

ファイルを分けても、`design.md`に独自の値が入っていると、ソースとぶつかって別の何か(?)が生まれかねませんでした。そこで`llms.txt`の冒頭に項目ごとのソースの場所を書き、`design.md`とソースが食い違うときはソースに従うと明記しました。

### 8. 常時ルールと必要なときだけ読み込む構造

`design.md`は、サーフェス、色、余白、タイポグラフィ、角丸、ボタン、モーション、アイコン、アクセシビリティなど15の節で構成されています。毎回すべてを読ませると、いまの作業に関係のないルールまで読むことになり、恐ろしいほどトークンを消費します。（ある日、積み上がっていた20億トークン）

{% include figure.html src="/assets/work/ds/token-cost-chat.png" alt="社内メッセンジャーのメッセージ：わあ！デザイナーのトークンより安い！" width="narrow" iw=580 ih=108 %}

そこでドキュメントの先頭に7つのルールからなるAgent Rules Cardを置き、LLMが常にこの部分だけを読むようにしました。再実装の禁止、セマンティックトークンの使用、状態色の固定、ライトモード優先、グラデーションとパッケージコンポーネントの再定義の禁止など、すべての画面に例外なく適用される項目です。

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

### 9. 合否を判定できるルールの文章で書く

初期のルールには「なるべく避ける」のような推奨型の表現が混ざっていました。人は文脈で判断しますが、LLMはこれを例外を許すという意味に読むことがあります。

そこで推奨型の表現をすべて合格条件に書き換えました。「1画面にピンクのCTAはちょうど1つ」「タッチ画面のボタンは48px以上」のように数値で判定できる形で書き、すべての禁止項目のあとには`→`で代わりの方法を記しました。ドキュメントの冒頭には強制規約を置き、禁止（✗）に違反すれば差し戻し、必須（✓）は合格条件と定めました。判断に迷うときはより厳しいほうに従い、例外はコンポーネント仕様で定義された値だけを認めます。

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

同じ情報をMCPサーバーで提供する方法も検討しましたが、接続や設定の手順が必要で、LLMに慣れていない社員にはハードルが高すぎました。そこで、URLを渡すだけですぐに読める静的ファイルとして公開しました。

## 成果

現在のデザインシステムは、コンポーネント19種とセマンティックトークン215個で構成されています。カンプになかったインタラクション状態はコンポーネントごとに6つの状態として定義し、密度の異なる2つのサーフェスは共通の基準とサーフェスごとの基準に分けて、ひとつのシステムに統合しました。デザイナーが関わらない作業では、`design.md`が選択基準を、ソースから生成されたファイルが値とコンポーネント仕様を提供します。

{% include figure.html src="/assets/work/makestar-ds-ops-tool.png" alt="事業運営チームがつくった在庫割り当て運用ツールの顧客特記事項画面。サイドバー、タブ、検索フィールド、データテーブルで構成され、顧客情報はぼかしで隠されている" caption="事業運営チームがデザイナーなしで制作した運用ツールの顧客特記事項画面。" width="text" zoom=true iw=2880 ih=1800 %}

デザイナーはFigmaで、実装者はWebガイドで、LLMは`design.md`で、同じ状態とルールを確認します。[MAKESTARデザインシステムガイド](https://makestar-ds-docs.vercel.app/) · [design.md](https://makestar-ds-docs.vercel.app/design.md)

## 限界と次のステップ

- ドキュメントにもとづくルールは、LLMが守るかどうかにかかっています。色の値の直接入力のように機械的に判定できるルールは、lintなどの自動チェックに移す予定です。
- ルールがどれだけ守られているかを測る指標がまだありません。違反件数の集計などで定量的な基準を設ける予定です。

コードライブラリを最初に構築した過程は、[Design System構築記]({{ '/blog/design-system/' | relative_url }})にまとめています。

<script>
addEventListener('message', e => {
  const h = e.data && e.data.dsHeight;
  if (h) document.querySelectorAll('.ds-demo iframe').forEach(f => { if (f.contentWindow === e.source) f.style.height = h + 'px'; });
});
</script>
