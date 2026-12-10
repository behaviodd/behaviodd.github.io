---
layout: project
title: つくり手とLLMが一緒に使うデザインシステム
company: MAKESTAR
period: 2025–2026
role: デザイントークン・コンポーネント・ガイド制作（デザイナー2名）
order: 1
card_year: "2025~2026"
cover: /assets/work/makestar-ds-cover.png
zoom_cover: true
cover_alt: MAKESTARデザインシステムガイドのボタンページと、design.mdのAgent Rules Card
description: コマースと管理画面をひとつのトークンとコンポーネントでまとめ、その判断を人が見るガイドとLLMが読むdesign.mdに分けて移すことで、デザイナーがいない場でも同じルールで画面がつくられるようにしました。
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
  - "カンプには押す前の姿しか残らず、デザイン・開発以外のチームがLLMで画面をつくり始めたことで、つくる人によって結果が変わるおそれがありました。"
  - "デザイントークン・コンポーネント・利用ガイドを制作（デザイナー2名）。同じ判断を、人が見るWebガイドと、LLMが読むdesign.md・トークン・コンポーネント仕様に分けて配布しました。"
  - "セマンティックトークン60個超とコンポーネント19種を、LLMがそのまま読める6種類のファイルとして公開し、事業運営チームがデザイナーなしでつくった運用ツールも同じルールに従っています。"
lang: ja
ref: makestar-design-system
permalink: /ja/work/makestar-design-system/
---
{% include ai-notice.html %}

> デザインシステム構築記・第1回。[第2回]({{ '/ja/work/makestar-ux-writing/' | relative_url }})では、UXライティングと5言語の翻訳ガイドラインを扱います。

## プロジェクト概要

MAKESTARデザインシステムVol.2は、コマースページ（Consumer）と運用の管理画面（Internal）をひとつのトークン・コンポーネント体系に統合したデザインシステムです。[MAKESTAR公式ストア](https://www.makestar.com/)のおすすめ・イベント・ショッピング・ファンディングページと、カート・決済画面に適用されています。デザインセンターのデザイナー2名で構築し、私はデザイントークンとUIコンポーネントの設計、コンポーネントごとの利用基準ドキュメントの作成と配布を担当しました。

成果物は3つです。デザイナーが使うFigmaライブラリ、実装者が参照するWebガイド、そしてLLMが読む`design.md`とトークン・コンポーネント仕様ファイルです。この記事では、画面の基準を定義した過程（1〜5）と、その基準をLLMが適用できる形で配布した過程（6〜10）を扱います。本文のプレビューはガイドのトークン値で実装しており、各状態を実際に操作して確認できます。

## 課題

### カンプで定義されていない状態

購入・応募ボタンを押したあと、応答を待つあいだに何を表示し、重複クリックを許可するかどうかは、カンプからは確認できませんでした。カンプは基本状態しか示さないため、キーボードフォーカス、処理中、無効といった状態は、実装者が画面ごとに判断していました。

### 情報密度の異なるふたつのサーフェス

コマースのユーザーはモバイルで次の行動ひとつを探し、運営者はデスクトップで複数の行を比較します。同じボタンでも必要なサイズとモーダルの方式が異なるため、ひとつのシステムの中で共通にする基準とサーフェスごとに分ける基準を、まず決める必要がありました。

### デザイナーなしでつくられる画面

全社のAX（AIトランスフォーメーション）移行以降、開発以外の職種もLLMでプロトタイプをつくり始めました。カンプを言葉で説明するやり方では、作成者によって色、余白、ボタンの数が変わっていました。デザインシステムは同じ条件で同じ結果を保証する必要がありますが、LLMは同じ依頼でも結果が変わるため、ルールを明示的に伝える手段が必要でした。

### ドキュメントごとに複製された値

色や余白の値を複数のドキュメントにコピーしておくと、値が変わるたびにドキュメント間で不一致が生じます。人は不一致に気づけば確認を求めますが、LLMはドキュメントに書かれた値をそのまま適用するため、古い値が画面に反映されます。

## 解決のプロセス

1〜5は画面で繰り返される判断を基準として定義したステップ、6〜10はその基準をLLMが読んで適用できるように配布したステップです。

### 1. 共通の基準とサーフェスごとの基準を分ける

状態を読み取る基準は共有し、情報密度に関わる判断だけをサーフェスごとに分けました。基本のボタンの高さはConsumerを48px、Internalを40pxとし、追加の選択が必要な場合はモバイルではボトムシート、デスクトップではダイアログを基本とします。トークン、状態色、1画面にひとつのピンクのCTA、青いフォーカスリングは、ふたつのサーフェスに同じように適用します。

<figure class="wide-figure ds-demo ds-col">
  <iframe src="{{ '/assets/work/ds/surface.html' | relative_url }}" title="ConsumerとInternalのサーフェス比較プレビュー" loading="lazy" style="width:100%;height:760px;border:0;display:block"></iframe>
  <figcaption>同じボタンとトークンで構成したコマース画面と運用画面。上部でサーフェスを切り替え、「購入する」と「精算承認」を押すと、ボトムシートとダイアログの動作を比較できます。（<a href="{{ '/assets/work/ds/surface.html' | relative_url }}">新しいウィンドウで開く</a>）</figcaption>
</figure>

### 2. 用途にもとづくトークン名

トークンはパレット、セマンティック、コンポーネントの3階層で構成し、コンポーネントでは前景（`fg`）・面（`bg`）・線（`border`）と状態を名前に含むセマンティックトークンだけを使うようにしました。たとえば`--token-border-focused`はフォーカス状態の枠線の色です。名前だけで用途がわかり、ダークモードでは同じ名前に別の値がひもづきます。実装者は色の値ではなく用途でトークンを選びます。

<figure class="wide-figure ds-col">
  <a href="{{ '/assets/work/makestar-token-names.png' | relative_url }}"><img src="{{ '/assets/work/makestar-token-names.png' | relative_url }}" alt="MAKESTARカラーガイドのトークン名の構造と、前景・背景・フォーカス枠線の例" loading="lazy"></a>
  <figcaption>カラートークン名は役割を基準に構成し、必要に応じてブランドと状態を付け加えます。</figcaption>
</figure>

### 3. 角丸・影・モーション・ローディングの基準

色の次に繰り返し判断する値は、角丸、影、トランジション時間でした。ひとつの画面では差が小さくても、積み重なると画面間の一貫性が損なわれるため、色と同じ方法でスケールを決め、段階ごとに使用条件を明記しました。

角丸は4・8・12・16の4段階と円形に整理し、内側の要素は外側の要素より一段小さくするという入れ子のルールを基準にしました。コントロール（8）がコンテナ（12）の中に入ると曲率がかみ合い、逆の場合は角がずれます。

影は要素を分ける最後の手段と位置づけました。分離手段の優先順位は余白 → 面のトーン → 1pxのヘアライン → 影とし、影のトークンは浮き上がった面（`raised`）とオーバーレイ（`overlay`）の2段階だけにしています。ドロップダウン・ツールチップ・ダイアログ・トースト・ボトムシートのように一時的に現れるレイヤーにだけ影を適用し、カードや入力欄のような静的なコンテナはヘアラインで区切ります。ダークモードでは影の不透明度を上げ、面のトーンも一段上げます。

<figure class="wide-figure ds-col">
  <div class="ds-shots">
    <a href="{{ '/assets/work/ds-objects/radius.png' | relative_url }}"><img src="{{ '/assets/work/ds-objects/radius.png' | relative_url }}" alt="FigmaオブジェクトスタイルガイドのRadiusページ。4・8・12・16と円形の角丸を使うコンポーネントの例と説明" loading="lazy"></a>
    <a href="{{ '/assets/work/ds-objects/shadow.png' | relative_url }}"><img src="{{ '/assets/work/ds-objects/shadow.png' | relative_url }}" alt="FigmaオブジェクトスタイルガイドのDrop Shadowページ。影を使うツールチップ・トースト・ドロップダウン・ダイアログの例と適用基準" loading="lazy"></a>
  </div>
  <figcaption>FigmaオブジェクトスタイルガイドのRadius・Drop Shadowページ。画像を押すと原寸で開きます。</figcaption>
</figure>

モーションは、目的があること、自然な加減速、作業を妨げないこと、一貫性の4つの原則をもとに、イージング4種と持続時間4段階を定義しました。中心となるルールは登場`ease-out`、退場`ease-in`の非対称性で、色と不透明度だけが変わるトランジションには`linear`を使います。基本の持続時間は200msで、移動距離とサイズに比例して長くし、退場はより短く設定します。

アクセシビリティの基準もあわせて決めました。`prefers-reduced-motion: reduce`の設定では、大きな移動・拡大・パララックスを不透明度のトランジションか即時の切り替えで代替し、点滅は1秒あたり3回以下に制限します。モーションだけで意味を伝えないよう、テキスト・アイコン・色といった静的な手がかりを一緒に提供します。

<figure class="wide-figure ds-col">
  <div class="ds-shots ds-shots--one"><a href="{{ '/assets/work/ds-objects/motion.png' | relative_url }}"><img src="{{ '/assets/work/ds-objects/motion.png' | relative_url }}" alt="FigmaオブジェクトスタイルガイドのMotionページ。モーションの4つの原則、イージングカーブ4種、持続時間4段階" loading="lazy"></a></div>
  <figcaption>Motionページの原則・イージング・持続時間。値はFigmaの変数コレクション「Motion」に登録し、コンポーネントから参照します。</figcaption>
</figure>

ローディング表示は、把握できている情報に応じて選びます。進捗率がわかればProgress、レイアウトがわかればSkeleton、どちらもわからなければSpinnerを使い、0.3秒以内に終わる処理には表示しません。スケルトンはテキスト・円形・四角形・角丸四角形・組み合わせの5つのプリミティブを実際のレイアウト（Stack・Grid）に合わせて組み立て、読み込み後のレイアウトのずれを防ぎます。スピナーは1画面にひとつだけ置き、サイズはインライン16px、コンテンツ領域24px、ページ32pxです。

<figure class="wide-figure ds-col">
  <div class="ds-shots">
    <a href="{{ '/assets/work/ds-objects/skeleton.png' | relative_url }}"><img src="{{ '/assets/work/ds-objects/skeleton.png' | relative_url }}" alt="FigmaオブジェクトスタイルガイドのSkeletonページ。テキスト・円形・四角形・角丸四角形・組み合わせのプリミティブ" loading="lazy"></a>
    <a href="{{ '/assets/work/ds-objects/spinner.png' | relative_url }}"><img src="{{ '/assets/work/ds-objects/spinner.png' | relative_url }}" alt="FigmaオブジェクトスタイルガイドのSpinnerページ。構造、サイズ、カラートークン、配置、使用条件" loading="lazy"></a>
  </div>
  <figcaption>Skeleton・Spinnerページ。プリミティブの構成と、サイズ・配置・使用条件を定義しました。</figcaption>
</figure>

### 4. ボタンのインタラクション状態の定義

使用頻度がもっとも高いボタンから状態を定義しました。「キャンセル」と「応募する」が並ぶ場合は、主要な行動である「応募する」だけをピンクで塗ります。キーボードフォーカスが移動すると、ピンクの面を保ったまま外側に青いリングを加え、主要な行動と現在のフォーカスを同時に示します。リクエストを送ったあとはラベルの位置に進行表示を出し、処理中の再クリックを防ぎます。これにより、検収の範囲も色が一致しているかどうかから、ユーザーが受け取るフィードバックまで広がりました。

<figure class="wide-figure ds-demo ds-col">
  <iframe src="{{ '/assets/work/ds/button.html' | relative_url }}" title="ボタンの状態とトークンのプレビュー" loading="lazy" style="width:100%;height:520px;border:0;display:block"></iframe>
  <figcaption>Type・Style・Sizeとライト・ダークモードごとのボタンの6つの状態。状態を選ぶと適用されているトークンが表示され、「応募する」を押すと処理中の状態を確認できます。（<a href="{{ '/assets/work/ds/button.html' | relative_url }}">新しいウィンドウで開く</a>）</figcaption>
</figure>

### 5. データテーブルの視覚要素と操作領域の分離

運用画面のデータテーブルは、繰り返し操作するコンポーネントです。列幅を調整する境界は、見える線3pxとポインターが反応する領域16pxに分け、表の中の線を太くせずに操作の正確さを確保しました。並べ替えは、ヘッダーのホバー状態と並び順（未ソート・昇順・降順）を別々のプロパティで管理し、セルは読む・選ぶ・入力する・画像を確認するという用途に応じてタイプを分けました。

<figure class="wide-figure ds-demo ds-col">
  <iframe src="{{ '/assets/work/ds/table.html' | relative_url }}" title="データテーブルの列幅調整プレビュー" loading="lazy" style="width:100%;height:440px;border:0;display:block"></iframe>
  <figcaption>列の境界をドラッグして幅を、ヘッダーを押して並び順を変えられます。「つかめる領域を表示」をオンにすると16pxの操作領域が表示されます。データテーブルは制作中のコンポーネントです。（<a href="{{ '/assets/work/ds/table.html' | relative_url }}">新しいウィンドウで開く</a>）</figcaption>
</figure>

### 6. 人とLLMに合わせたドキュメントの分離

Webガイドは人が見て操作しながら理解するためのドキュメントなので、プレビューとスタイルコードの比重が大きく、LLMがルールだけを抜き出すのは困難です。一方、LLM用のルールドキュメントを別に書くと、値がまた別の場所に複製されます。

そこで、判断が必要な内容とソースから生成できる内容を分けました。`llms.txt`がファイルを読む順序を案内し、トークン値とコンポーネント仕様はソースからファイルとして自動生成します。手で書くドキュメントは、選択基準、禁止事項、検収基準をまとめた`design.md`ひとつに限定し、手書きのドキュメントとソースがずれる範囲を最小限にしました。

<figure class="wide-figure ds-table ds-col">
  <div class="scroll"><table><colgroup><col style="width:30%"><col style="width:46%"><col style="width:24%"></colgroup><thead><tr><th>ファイル</th><th>内容</th><th>作成方法</th></tr></thead><tbody><tr><td><code>llms.txt</code></td><td>LLM向けのサイト案内、ファイルを読む順序</td><td>自動生成</td></tr><tr><td><code>design.md</code></td><td>選択基準、禁止事項と代替方法、検収基準</td><td><b>手書き</b></td></tr><tr><td><code>tokens.json</code> · <code>tokens.css</code></td><td>色・タイポグラフィ・角丸・余白の値（ライト・ダーク）</td><td>トークンソースから生成</td></tr><tr><td><code>components.json</code></td><td>コンポーネント一覧、プロパティ、使用例、デザインとコードのプロパティ名の対応</td><td>コンポーネント仕様から生成</td></tr><tr><td><code>icons.json</code></td><td>アイコン名の一覧</td><td>アイコンセットから生成</td></tr></tbody></table></div>
  <figcaption>LLMに提供する6種類のファイル。手で書くドキュメントは<code>design.md</code>ひとつで、残りはソースが変わると一緒に再生成されます。</figcaption>
</figure>

### 7. 正本の場所を明記する

ファイルを分けても、`design.md`に数値が残っていればソースとずれる可能性があります。そこでドキュメントの冒頭に項目ごとの正本の場所を明記し、ドキュメントとソースが異なる場合はソースに従うと定めました。トークン値はトークンソース、コンポーネントのプロパティはコンポーネントの型と`components.json`、利用ルールは`design.md`が正本です。

ルールが衝突したときの優先順位もあわせて決めました。ボタンの値が変わってもドキュメントを修正する必要はなく、作業開始時にサーフェス（ConsumerまたはInternal）を宣言すれば、基本サイズ、情報密度、モーダルの方式が一緒に決まります。

<figure class="wide-figure ds-table ds-col">
  <div class="scroll"><table><colgroup><col style="width:30%"><col style="width:44%"><col style="width:26%"></colgroup><thead><tr><th>項目</th><th>正本</th><th>design.mdの役割</th></tr></thead><tbody><tr><td>トークン値（色・タイポグラフィ・角丸・余白）</td><td>トークンソース（Figma Vol.2と同一）→ <code>tokens.json</code> · <code>tokens.css</code></td><td>ルールと参照</td></tr><tr><td>コンポーネントAPI（プロパティ・バリアント・イベント）</td><td>コンポーネントの型 · ガイドのAPIセクション · <code>components.json</code></td><td>要約と対応表</td></tr><tr><td>利用ルール（条件・理由・禁止）</td><td><b>design.md</b></td><td>—</td></tr></tbody></table></div>
  <figcaption><code>design.md</code>冒頭の正本の場所の表。ルールが衝突した場合は、アクセシビリティ・安全 → トークン・スケール → Do/Don't → コンポーネントAPI → 視覚的な好みの順に適用します。</figcaption>
</figure>

### 8. 常時ルールと選択的に読み込む構造

`design.md`は、サーフェス、色、余白、タイポグラフィ、角丸、ボタン、モーション、アイコン、アクセシビリティなど15の節で構成されています。毎回すべてを読ませると、現在の作業と関係のないルールがコンテキストを占めます。

そこでドキュメントの先頭に7つのルールで構成したAgent Rules Cardを置き、LLMがこの領域だけを常に読み込むようにしました。再実装の禁止、セマンティックトークンの使用、状態色の固定、ライトモード優先、グラデーションとパッケージコンポーネントの再定義の禁止など、すべての画面に例外なく適用される項目です。残りの節（Setup・Components・Recipes・Surfaces・Tokens・Accessibility・Automation）は該当する作業でのみ参照するよう、ドキュメントに読み込み範囲を明記しました。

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

### 9. 判定できるルールの文章

初期のルールには「なるべく避ける」のような推奨型の表現が混ざっていました。人は文脈で判断しますが、LLMはこれを例外の許可と解釈することがあります。

推奨型の表現はすべて合格条件に書き換えました。「1画面にピンクのCTAはちょうど1つ」「タッチ画面のボタンは48px以上」のように数値で判定できるように書き、すべての禁止項目の後ろには`→`で代替方法を明記しました。ドキュメントの冒頭には強制規約を置き、禁止（✗）への違反は差し戻し、必須（✓）は合格条件とし、判断が曖昧な場合はより厳しいほうに従い、例外はコンポーネント仕様に定義された値だけを認めるようにしました。差し戻された実装の修正方法は、ドキュメントの中ですぐに確認できます。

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
  <figcaption>design.mdのルール適用前後の商品カードを比較した例。項目を選ぶと、そのルールに違反したコードと画面の領域が表示されます。（<a href="{{ '/assets/work/ds/designmd.html' | relative_url }}">新しいウィンドウで開く</a>）</figcaption>
</figure>

### 10. ファイルだけで適用できるかの検証

配布前に、LLMがサイトのファイルだけでデザインシステムを適用できるかを基準に、6つのファイルを点検しました。既存のガイドはデザイン仕様が中心だったため、トークンにもとづく画面構成はできましたが、コード実装に必要な情報が3か所抜けていました。

トークンを使うにはパッケージのインストールとビルドが必要で、一部のプロパティはドキュメントとコードで名前が異なり、コンポーネントのプロパティは各ページの画面コードに分散していました。これを補うため、`<link>`1行で使える`tokens.css`を追加し、名前が異なるプロパティだけを`components.json`に対応表としてまとめました。19のコンポーネントのプロパティと使用例はひとつのJSONに統合し、ガイドのページと`components.json`が同じファイルを参照するようにして、ページの仕様とLLM向けの仕様がずれない構造をつくりました。

<figure class="wide-figure ds-table ds-col">
  <div class="scroll"><table><colgroup><col style="width:36%"><col style="width:64%"></colgroup><thead><tr><th>抜けていた情報</th><th>補完方法</th></tr></thead><tbody><tr><td>トークンの使用にパッケージのインストールとビルドが必要</td><td><code>tokens.css</code>を追加。<code>&lt;link&gt;</code>1行でビルドなしに<code>var(--token-*)</code>を使用でき、ダークモードは上位要素の<code>.dark</code>で切り替え</td></tr><tr><td>ドキュメントとコードのプロパティ名の不一致<br><small>例：タブの<code>items</code>・<code>onChange</code> ↔ <code>children</code>・<code>onValueChange</code></small></td><td><code>components.json</code>に名前が異なるプロパティだけを対応表としてまとめる</td></tr><tr><td>コンポーネントのプロパティが各ページの画面コードに分散</td><td>19のコンポーネントのプロパティ・使用例をひとつのJSONに統合し、ガイドのページと<code>components.json</code>が同じファイルを参照</td></tr></tbody></table></div>
  <figcaption>ファイルだけで適用できるかを点検して見つかった、抜けていた情報3件と補完方法。</figcaption>
</figure>

同じ情報をMCPサーバーで提供する方法も検討しましたが、接続と設定の手順が必要で、LLMの利用に慣れていないメンバーにとってはハードルが高くなります。そこで、URLを渡すだけですぐに読める静的ファイルの形で配布しました。

## 成果

カンプになかったインタラクション状態はコンポーネントごとに6つの状態として定義し、密度の異なるふたつのサーフェスは共通の基準とサーフェスごとの基準に分けてひとつのシステムに統合しました。デザイナーが参加しない作業では、`design.md`が選択基準を、ソースから生成されたファイルが値とコンポーネント仕様を提供します。

事業運営チームは、デザイナーなしでLLMを使って在庫割り当て・配送依頼の運用ツールを制作しました。カンプなしでつくられた画面ですが、サイドバー、タブ、データテーブルで構成されたInternalサーフェスの構造と、MAKESTARの色・状態のルールに従っています。

{% include figure.html src="/assets/work/makestar-ds-ops-tool.png" alt="事業運営チームがつくった在庫割り当て運用ツールの顧客特記事項画面。サイドバー、タブ、検索フィールド、データテーブルで構成され、顧客情報はぼかしで隠されている" caption="事業運営チームがデザイナーなしで制作した運用ツールの顧客特記事項画面。顧客情報はぼかし処理しています。" width="text" zoom=true iw=2880 ih=1800 %}

デザイナーはFigma、実装者はWebガイド、LLMは`design.md`で、同じ状態とルールを確認します。[MAKESTARデザインシステムガイド](https://makestar-ds-docs.vercel.app/) · [design.md](https://makestar-ds-docs.vercel.app/design.md)

## 定量的な成果

<figure class="wide-figure ds-stats ds-col" aria-label="MAKESTARデザインシステムVol.2の主要指標">
  <div><strong>19</strong><span>Webガイドのコンポーネント</span><small>状態ごとの例を含む</small></div>
  <div><strong>60+</strong><span>セマンティックトークン</span><small>ライト・ダーク共通の名前</small></div>
  <div><strong>6</strong><span>LLM向けファイル</span><small>手書き1、自動生成5</small></div>
  <div><strong>7</strong><span>常時読み込むルール</span><small>Agent Rules Card</small></div>
</figure>

## 限界と次のステップ

- ドキュメントにもとづくルールは、LLMが守るかどうかに依存します。色の値の直接入力のように機械的に判定できるルールは、リントなどの自動チェックに移す予定です。
- ルールの遵守度を測る指標がありません。違反件数の集計などで定量的な基準を設ける予定です。
- データテーブルとタイムピッカーは制作中です。

コードライブラリを最初に構築した過程は、[Design System構築記]({{ '/blog/design-system/' | relative_url }})にまとめています。

<script>
addEventListener('message', e => {
  const h = e.data && e.data.dsHeight;
  if (h) document.querySelectorAll('.ds-demo iframe').forEach(f => { if (f.contentWindow === e.source) f.style.height = h + 'px'; });
});
</script>
