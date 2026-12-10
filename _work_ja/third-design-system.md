---
layout: project
title: 新機能をデザインなしでリリースできるようにしたデザインシステム
company: 3boon1
period: 2022–2024
role: 企画・トークン・コンポーネント制作（デザイナー1名、フロントエンド1名）
order: 5
card_year: "2022~2024"
cover: /assets/work/third-ds-cover.png
cover_alt: グレーのパレット、ボタン、トグル、チェックボックス、セマンティックトークンを収めた3boon1デザインシステムの要素
show_card_description: true
description: トークンと再利用できるコンポーネントにより、一部の新機能は個別のデザインなしに開発ポリシー文書だけでリリースできるようになりました。このシステムで公式ストアのリニューアルを6週間で終えました。
tags: ["ポリシー設計", "デザインシステム"]
tint: lilac
tldr:
  - "機能を追加するたびに新しいUIを定義・実装する必要があり、リリースが遅れていました。"
  - "企画・トークン・コンポーネント制作（デザイナー1名、フロントエンド1名）。"
  - "一部の新機能でデザイン工数0日、公式ストアのリニューアルを6週間でリリース。"
lang: ja
ref: third-design-system
permalink: /ja/work/third-design-system/
---
{% include ai-notice.html %}

3boon1デザインシステムは、3boon1のメンバー全員が会社の提供するプロダクトで共通して使えるデザイン言語です。複数のプロジェクトを通じてデザイナーとエンジニアの協業効率を高め、チームがより速く動ける土台になりました。

## プロジェクト概要

<dl class="td-role">
  <dt>チーム構成</dt><dd><span>デザイナー1名</span><span>フロントエンド1名</span></dd>
  <dt>役割と貢献度</dt><dd class="list"><span>デザインシステム企画書の作成と公開 <em class="td-pct">100%</em></span><span>UIコンポーネント制作 <em class="td-pct">100%</em></span><span>全デザイン要素のトークン化 <em class="td-pct">100%</em></span></dd>
  <dt>ツール</dt><dd><span>Figma</span><span>Confluence</span><span>Storybook</span></dd>
</dl>

{% include figure.html src="/assets/work/third-ds/library.png" alt="Figmaライブラリ [ARGOS] Design PriciplesのToggleドキュメントページとTokens Studioのトークンパネル" caption="Figmaライブラリ。ページごとにコンポーネントの説明とライト・ダークの例を置き、トークンはTokens Studioで管理しました。" width="text" zoom=true iw=2436 ih=2436 %}

## 課題の定義

### プロジェクトの背景

3boon1の開発チームは、機能の追加や修正を頻繁に行っていました。そのたびに新しいUIを定義して実装する必要があり、業務のスピードが落ちていました。そこで、プロジェクトを進めるデザイナーとエンジニアの協業効率を高める必要がありました。

### 速く動けるチームのためのデザイン言語

複数のプロジェクトで共通して使えるデザインシステムを企画し、デザイン要素をトークン化して繰り返し作業を減らそうと考えました。再利用できるコンポーネントとデザイン要素を提供することで、デザインシステムはチーム全体がより速く動ける土台になりました。

<figure class="wide-figure ds-demo">
  <iframe src="{{ '/assets/work/third-ds/problem.html' | relative_url }}" title="デザインシステム導入前後の比較" loading="lazy" style="width:100%;height:420px;border:0;display:block"></iframe>
  <figcaption>役割を選ぶかカードにマウスを乗せると、同じ役割の導入前と導入後が対になって表示されます。</figcaption>
</figure>

## デザインシステムの適用プロセス

### 段階的に構築したデザインシステム

デザインシステムを作り始めたとき、すでに多くのプロジェクトが進行中で、**一度にすべてのプロジェクトへ適用するのは現実的に難しい状況でした。** そこで、基本となるデザイン要素（色、サイズ、余白、フォント）から明確に定めて基礎を固めました。その上で、プロジェクトでよく使う再利用コンポーネント（モジュラーデザイン）から先に作りました。

作ったコンポーネントはまずFigmaライブラリとしてリリースし、アプリ・Webのエンジニアと共有しました。そして**順次デザインに適用して**、開発の実装負担を減らしました。詳細なポリシーをまとめたガイド文書はConfluenceとStorybookで公開し、実際のプロジェクトに適用しやすくしました。

<figure class="wide-figure ds-demo">
  <iframe src="{{ '/assets/work/third-ds/process.html' | relative_url }}" title="デザインシステムの適用プロセス" loading="lazy" style="width:100%;height:520px;border:0;display:block"></iframe>
  <figcaption>ステップを押すと、その段階で行ったことが表示されます。青い区間を押すと、開発が遅れたボトルネックが表示されます。</figcaption>
</figure>

### 予期しなかった開発の遅れ

基礎要素（色、サイズ、余白、フォント）を先に定めてしっかり基礎を固めたにもかかわらず、実際には**デザインシステムの文書を更新してプロジェクトに適用するたびに開発が遅れました。** コンポーネントを作り、ライブラリとして公開し、文書にまとめる区間で、開発の実装がデザインのスピードに追いつけないボトルネックが生まれていたのです。

この過程で、デザインシステムがすべてのプロジェクトに定着するには、デザイナーひとりの努力では足りないと気づきました。デザイナーとエンジニアのコミュニケーションは文書とデザインファイルだけでは不十分で、一緒に座ってすり合わせる対面のコミュニケーションも必要でした。

## デザイントークン

### 体系的なデザイントークン

デザイントークンは、色、サイズ、余白、フォントのように最小単位のデザイン要素を収めたデータセットです。変数として管理するため、さまざまな開発環境に合わせて適用できます。

トークンを作る前に、まず命名と階層のルールを決めました。そして基礎デザイン要素をBaseトークンとSemanticトークンの2層に分け、**Baseトークンの値を変えるだけで全体の色が一緒に変わる構造**に設計しました。

Semanticトークンは、色が適用されるUI要素を基準に分類しました。デザイナーもエンジニアも、トークン名を見るだけで実際の値を推測できるようにするためです。このルールは社内の協業だけでなく、外部パートナー企業のデザイナーと仕事をするときにも役立ち、コミュニケーションがスムーズになりました。

<figure class="wide-figure ds-demo">
  <iframe src="{{ '/assets/work/third-ds/token.html' | relative_url }}" title="Raw valueからコードまでつながるデザイントークンの流れ" loading="lazy" style="width:100%;height:420px;border:0;display:block"></iframe>
  <figcaption>red.40の値を変えてみてください。Raw valueひとつがSemanticトークンを経て、コンポーネント、Figma、コード、CSSまで一度に変わります。</figcaption>
</figure>

## デザイン戦略

### アクセシビリティに配慮したカラーパレットとアイコン

UIコンポーネントを構成する基礎要素である色とアイコンは、設計段階からWebアクセシビリティ基準（WCAG）を守りました。アイコンは外部ライブラリに頼らず、すべての機能を表現できる軽量なセットを自分で作りました。

<div class="td-pair">
{% include figure.html src="/assets/work/third-ds/palette.png" alt="グレーの段階ごとのHEX・RGB・HSL値とWCAGコントラスト等級（AA、AAA）を表示したカラーパレット" caption="<b>Webアクセシビリティ基準に合わせたカラーパレット</b> ライト・ダークモードの視覚的な階層を表す色番号が互いに対称になるよう、HSLで設計しました。エンジニアは色見本やコードがなくても、番号だけで使う色がわかります。" width="text" zoom=true iw=1676 ih=1118 %}
{% include figure.html src="/assets/work/third-ds/icons.png" alt="矢印、ベル、スマイルアイコンのグリッドとキーライン、アイコンセットの一部" caption="<b>明確で一貫したアイコン</b> サイズと線の太さを統一して3boon1独自のアイコンセットを作り、3boon1のデザイン成果物全般で使われました。" width="text" zoom=true iw=1677 ih=1118 %}
</div>

パレットには、各段階にテキストを乗せたときのコントラスト等級も併記しました。たとえば、グレー40（#5B6471）の上の白文字は6.0:1でAA、グレー30（#444B55）の上の白文字は8.8:1でAAAを満たします。どの段階にどの文字色を乗せてよいかが、色を選んだ瞬間にわかるようにしました。

### どのディスプレイでも鮮明な、グリッドに合わせたアイコン

すべてのアイコンは24×24ピクセルのアートボード内に描きました。サイズが変わってもメタファーが歪んだりぼやけたりしないよう、角と基準点をピクセルグリッドに正確に合わせました。こうして修正したアイコンをデザインシステムに戻し、どの環境でも同じ完成度で見えるようにしました。

<figure class="wide-figure ds-demo">
  <iframe src="{{ '/assets/work/third-ds/icongrid.html' | relative_url }}" title="ピクセルグリッドに合わせる前と後のアイコンのレンダリング" loading="lazy" style="width:100%;height:440px;border:0;display:block"></iframe>
  <figcaption>グリッド合わせの前と後を切り替えてみてください。基準点がピクセルの間にかかると、線が2ピクセルに分かれてグレーににじみます。</figcaption>
</figure>

## コンポーネント

### モジュール化されたUIコンポーネント

UIコンポーネントは、デザインシステムの核となる再利用可能なUI要素です。機能を明確に定義し、多様なプロパティのオプションを用意し、文書に残しました。そのおかげでエンジニアの繰り返し作業が減り、プロジェクトの拡張性と保守性が高まりました。

### エンジニアの言葉で作ったコンポーネント

コンポーネントを作るときに最も気を配ったのは、エンジニアが実装しやすいよう機能と構造を明確に伝えることでした。そのため、Figmaコンポーネントの状態を`isSelected`、`isDisabled`のように、**フロントエンドのコードのpropsと同じ名前と形**で表現しました。デザイナーがFigmaで選んだプロパティがそのままコードになるので、画面を説明する言葉をもう一度翻訳する必要がありませんでした。

<figure class="wide-figure ds-demo">
  <iframe src="{{ '/assets/work/third-ds/props.html' | relative_url }}" title="Figmaコンポーネントのプロパティと同じ名前のReact props" loading="lazy" style="width:100%;height:440px;border:0;display:block"></iframe>
  <figcaption>左のFigmaプロパティを変えると、ボタンとコードが一緒に変わります。デフォルト値と異なるプロパティだけがコードに残ります。</figcaption>
</figure>

{% include figure.html src="/assets/work/third-ds/components.png" alt="ボタン、テキスト入力、ラジオボタン・チェックボックス、トグル、日付選択、リスト、スライダー、トースト、時間選択、ダイアログのコンポーネント一覧" caption="ボタンからダイアログまで、状態とプロパティのオプションをあわせて定義したコンポーネント" width="wide" zoom=true iw=3264 ih=1301 %}

## 成果

<div class="td-stats">
  <div><strong>0日</strong><b>新機能のためのデザイン工数</b><p>公開済みの再利用コンポーネントを使えば、「開発ポリシー」文書だけで新機能を開発してリリースできました。</p></div>
  <div><strong>6週間</strong><b>新ブランド・コマースサイトのリニューアル</b><p>このシステムをもとに、<a href="{{ '/ja/work/third-online-showroom/' | relative_url }}">3boon1オンライン体験館のリニューアル</a>を6週間でユーザー向けリリースまで終えました。</p></div>
</div>

3boon1管理画面の入庫リクエスト、体験館の予約管理、予約詳細の画面は、個別に画面をデザインせず、デザインシステムのコンポーネントを組み合わせて作りました。

{% include figure.html src="/assets/work/third-ds/admin.jpg" alt="3boon1管理画面の入庫リクエスト表、江南体験館の予約管理カレンダー、予約詳細（Booking）画面が重なっている様子" caption="個別のデザインなしに、コンポーネントと開発ポリシー文書だけで作った管理画面" width="text" zoom=true iw=3267 ih=2766 %}

## 振り返り

### デザイナーには言語が必要だ

デザインシステムを作った理由のひとつは、単純な繰り返し作業を減らすことでした。ところが実際に作って段階的に適用してみると、「デザイナーの言語」を持つことは、エンジニアとのコミュニケーションコストを減らすだけにとどまりませんでした。自然とチームの生産性とプロダクトの完成度も一緒に上がりました。

数百個のトークンに名前を付け、ガイドを書くのは簡単ではありませんでした。それでも、基礎をしっかり固めたデザインシステムのおかげで、以前より効率的な組織になることができました。

{% include figure.html src="/assets/work/third-ds/docs.jpg" alt="Button、Checkbox、Toggle、Text Input、Dialogコンポーネントのドキュメントページ。各ページに説明、作成者、更新日、ライト・ダークの例があります" caption="コンポーネントごとに用途と状態を記したデザインシステム文書。作成者と最終更新日で履歴を管理しました。" width="text" zoom=true iw=3237 ih=2883 %}

<script>
addEventListener('message', e => {
  const h = e.data && e.data.dsHeight;
  if (h) document.querySelectorAll('.ds-demo iframe').forEach(f => { if (f.contentWindow === e.source) f.style.height = h + 'px'; });
});
</script>
