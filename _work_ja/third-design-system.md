---
layout: project
title: 新機能をデザインなしでリリースできるようにしたデザインシステム
company: 3boon1
period: 2022~2024
role: 企画、トークン、コンポーネント制作（デザイナー1名、フロントエンド1名）
order: 5
card_year: "2022~2024"
cover: /assets/work/third-ds-cover.png
cover_alt: グレーのパレット、ボタン、トグル、チェックボックス、セマンティックトークンを収めた3boon1デザインシステムの要素
show_card_description: true
description: デザイナー1人がボトルネックだったチームにトークンと再利用できるコンポーネントをつくり、一部の新機能は別途のデザインなしで、開発ポリシーの文書だけでリリースできるようにしました。
tags: ["ポリシー設計", "デザインシステム"]
tint: lilac
tldr:
  - "機能を加えるたびに新しいUIを定義して実装するため遅れていたリリース。"
  - "デザイナー1名、フロントエンド1名。2層のデザイントークン、コードのpropsと同じ名前のコンポーネント、FigmaライブラリとStorybookのドキュメント。"
  - "一部の新機能のデザイン所要0日。管理画面の入庫リクエストと体験館予約の画面をコンポーネントの組み合わせだけでリリース。オンライン体験館のリニューアル6週間。"
lang: ja
ref: third-design-system
permalink: /ja/work/third-design-system/
---
{% include ai-notice.html %}

3boon1デザインシステムは、3boon1のアプリ、Web、管理画面で共通して使うトークンとコンポーネント、ドキュメントです。2022年から2024年まで、デザイナー1名とフロントエンド開発者1名でつくりました。このシステムを使うことで、一部の新機能は別途のデザインなしで、開発ポリシーの文書だけでリリースしました。

<dl class="td-role">
  <dt>チーム構成</dt><dd><span>デザイナー1名</span><span>フロントエンド1名</span></dd>
  <dt>役割と貢献</dt><dd class="list"><span>デザインシステム企画書の作成と公開</span><span>UIコンポーネントの制作</span><span>全デザイン要素のトークン化</span></dd>
  <dt>ツール</dt><dd><span>Figma</span><span>Confluence</span><span>Storybook</span></dd>
</dl>

{% include figure.html src="/assets/work/third-ds/library.png" alt="Figmaライブラリ [ARGOS] Design PriciplesのToggleドキュメントページとTokens Studioのトークンパネル" caption="Figmaライブラリ。ページごとにコンポーネントの説明とライト、ダークの例を置き、トークンはTokens Studioで管理しました。" width="text" zoom=true iw=2436 ih=2436 %}

## 機能を加えるたびに遅れていたリリース

3boon1の開発チームは、機能をよく加えたり直したりしていました。そのたびに、デザイナーが新しいUIを定義し、開発者が新しく実装する必要がありました。デザイナーが1人なので、デザインが出るまで開発が待つことも多くありました。よく使うUIをトークンとコンポーネントにしておけば、この繰り返しを減らせると考えました。

<figure class="wide-figure ds-demo">
  <iframe src="{{ '/assets/work/third-ds/problem.html' | relative_url }}" title="デザインシステム導入前後の比較" loading="lazy" style="width:100%;height:420px;border:0;display:block"></iframe>
  <figcaption>役割を選ぶか、カードにマウスを乗せると、同じ役割の導入前と導入後が対になって表示されます。</figcaption>
</figure>

## 基礎から段階的に

始めたときは、すでに複数のプロジェクトが進んでいたので、一度にすべてを適用することはできませんでした。そこで色、サイズ、間隔、フォントのような基礎要素を先に決め、その上でよく使うコンポーネントからつくりました。つくったコンポーネントはまずFigmaライブラリとして公開してアプリとWebの開発者と共有し、進行中のデザインに順に適用しました。詳しいポリシーは、ConfluenceとStorybookのドキュメントで公開しました。

<figure class="wide-figure ds-demo">
  <iframe src="{{ '/assets/work/third-ds/process.html' | relative_url }}" title="デザインシステムの適用プロセス" loading="lazy" style="width:100%;height:520px;border:0;display:block"></iframe>
  <figcaption>段階を押すと、その段階でしたことが表示されます。青い区間を押すと、開発が遅れたボトルネックが表示されます。</figcaption>
</figure>

進めてみると、ドキュメントを直してプロジェクトに適用するたびに開発が遅れました。コンポーネントをつくって公開し、ドキュメントにまとめる間、実装がデザインの速度についてこられませんでした。ドキュメントとデザインファイルをやり取りするだけでは足りず、開発者と一緒に座って合わせる時間を別に取りました。

## デザイントークン

デザイントークンは、色、サイズ、間隔、フォントのような最も小さなデザイン要素を変数として持つデータです。トークンをつくる前に、名前と階層のルールから決めました。そしてBaseトークンとSemanticトークンの2層に分け、Baseトークンの値を変えるだけで全体の色が一緒に変わるようにしました。

Semanticトークンは、色が使われるUI要素を基準に名前をつけました。デザイナーも開発者も、名前を見るだけでどこに使う色かわかるようにするためです。このルールは、外部パートナー企業のデザイナーと働くときもそのまま使いました。

<figure class="wide-figure ds-demo">
  <iframe src="{{ '/assets/work/third-ds/token.html' | relative_url }}" title="Raw valueからコードまでつながるデザイントークンの流れ" loading="lazy" style="width:100%;height:420px;border:0;display:block"></iframe>
  <figcaption>red.40の値を変えてみてください。Raw valueひとつがSemanticトークンを経て、コンポーネントとFigma、コード、CSSまで一度に変わります。</figcaption>
</figure>

## カラーパレットとアイコン

カラーとアイコンは、設計の段階からWebアクセシビリティの基準（WCAG）に合わせました。アイコンは外部ライブラリを使わず、必要な機能をすべて表せるセットを自分で描きました。

<div class="td-pair">
{% include figure.html src="/assets/work/third-ds/palette.png" alt="グレーの段階ごとのHEX、RGB、HSL値とWCAGコントラスト等級（AA、AAA）を表示したカラーパレット" caption="Webアクセシビリティの基準に合わせたカラーパレット。ライトモードとダークモードの視覚的な階層を表す色番号が互いに対称になるよう、HSLで設計しました。開発者は色見本やコードなしで、番号だけで使う色がわかります。" width="text" zoom=true iw=1676 ih=1118 %}
{% include figure.html src="/assets/work/third-ds/icons.png" alt="矢印、ベル、スマイルアイコンのグリッドとキーライン、アイコンセットの一部" caption="一貫したアイコンセット。サイズと線の太さをそろえて3boon1のアイコンセットをつくり、3boon1のデザイン成果物全般で使いました。" width="text" zoom=true iw=1677 ih=1118 %}
</div>

パレットには、段階ごとに白い文字を乗せたときのコントラスト等級も書きました。グレー40（#5B6471）の上の白い文字は6.0:1でAA、グレー30（#444B55）の上の白い文字は8.8:1でAAAです。色を選ぶとき、どの文字色を乗せてよいかをすぐに確認できます。

アイコンはすべて24ピクセルのアートボードの中に描き、角と基準点をピクセルグリッドに合わせました。基準点がピクセルの間にかかると、線が2ピクセルに分かれてぼやけて見えるからです。

<figure class="wide-figure ds-demo">
  <iframe src="{{ '/assets/work/third-ds/icongrid.html' | relative_url }}" title="ピクセルグリッドに合わせる前と後のアイコンのレンダリング" loading="lazy" style="width:100%;height:440px;border:0;display:block"></iframe>
  <figcaption>グリッド合わせの前と後を切り替えてみてください。基準点がピクセルの間にかかると、線が2ピクセルに分かれてグレーににじみます。</figcaption>
</figure>

## コードと同じ名前のコンポーネント

コンポーネントごとに機能とプロパティのオプションを決め、ドキュメントに残しました。Figmaコンポーネントの状態は、`isSelected`、`isDisabled` のように、フロントエンドのコードのpropsと同じ名前と形でつくりました。デザイナーがFigmaで選んだプロパティがそのままコードになるので、画面を説明する言葉をもう一度移す必要がありませんでした。

<figure class="wide-figure ds-demo">
  <iframe src="{{ '/assets/work/third-ds/props.html' | relative_url }}" title="Figmaコンポーネントのプロパティと同じ名前のReact props" loading="lazy" style="width:100%;height:440px;border:0;display:block"></iframe>
  <figcaption>左のFigmaのプロパティを変えると、ボタンとコードが一緒に変わります。デフォルト値と違うプロパティだけがコードに残ります。</figcaption>
</figure>

{% include figure.html src="/assets/work/third-ds/components.png" alt="ボタン、テキスト入力、ラジオボタン、チェックボックス、トグル、日付選択、リスト、スライダー、トースト、時間選択、ダイアログのコンポーネント集" caption="ボタンからダイアログまで、状態とプロパティのオプションを一緒に定義したコンポーネント" width="wide" zoom=true iw=3264 ih=1301 %}

## 結果

<div class="td-stats">
  <div><strong>0日</strong><b>新機能のためのデザイン所要時間</b><p>公開された再利用コンポーネントを使えば、「開発ポリシー」の文書だけで新機能を開発してリリースできました。</p></div>
  <div><strong>6週間</strong><b>新ブランドとコマースサイトのリニューアル</b><p>このシステムをもとに、<a href="{{ '/ja/work/third-online-showroom/' | relative_url }}">3boon1オンライン体験館のリニューアル</a>を6週間でユーザー向けリリースまで終えました。</p></div>
</div>

3boon1管理画面の入庫リクエスト、体験館の予約管理、予約詳細の画面は、別にデザインせず、コンポーネントを組み合わせてつくりました。

{% include figure.html src="/assets/work/third-ds/admin.jpg" alt="3boon1管理画面の入庫リクエスト表、江南体験館の予約管理カレンダー、予約詳細（Booking）画面が重なっている様子" caption="別途のデザインなしで、コンポーネントと開発ポリシーの文書だけでつくった管理画面" width="text" zoom=true iw=3267 ih=2766 %}

デザイナーと開発者がトークンとコンポーネントを同じ名前で呼ぶようになり、画面を説明して確認する会話も減りました。コンポーネントのドキュメントには、使い方と状態、作成者、最終更新日を一緒に書き、変更履歴を管理しました。

{% include figure.html src="/assets/work/third-ds/docs.jpg" alt="Button、Checkbox、Toggle、Text Input、Dialogコンポーネントのドキュメントページ。各ページに説明、作成者、更新日、ライトとダークの例がある" caption="コンポーネントごとに使い方と状態を書いたデザインシステムのドキュメント。作成者と最終更新日で履歴を管理しました。" width="text" zoom=true iw=3237 ih=2883 %}

<script>
addEventListener('message', e => {
  const h = e.data && e.data.dsHeight;
  if (h) document.querySelectorAll('.ds-demo iframe').forEach(f => { if (f.contentWindow === e.source) f.style.height = h + 'px'; });
});
</script>
