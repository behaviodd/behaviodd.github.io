---
layout: project
title: パンデミック下で、マットレス体験館の接客をオンラインへ移す
company: 3boon1
period: 2020~2024
role: UX/UIデザイン(デザイン1名、フロントエンド1名、バックエンド1名、マーケティング2名)
order: 6
card_year: "2020~2024"
cover: /assets/work/showroom-card.png
card_video: /assets/work/showroom-card.webm
cover_alt: 3boon1オンライン体験館の製品プロフィールのモバイル画面
show_card_description: true
description: 店舗での接客で販売していたマットレスをオンラインで選べるよう公式ストアを改修し、6週間でリリースしました。体験館の購入契約と発注をつなぐ管理画面もあわせて設計しました。
tags: ["リサーチ", "コマース"]
tint: sand
tldr:
  - "パンデミックで止まった体験館の接客。広告で見た製品を探して選びにくい公式ストア。手作業で行っていた物流の発注。"
  - "部署ごとの担当者へのインタビューをもとに、発注を自動化する管理画面と体験館の購入契約システムを先に設計。その後、公式ストアの探索、オプション選択、体験予約の画面を改修。"
  - "デザインシステムをもとに公式ストアのリニューアルを6週間でリリース。手書きの契約とExcelでの発注を管理画面に移行。"
lang: ja
ref: third-online-showroom
permalink: /ja/work/third-online-showroom/
---
{% include ai-notice.html %}

3boon1オンライン体験館は、体験館で接客を受けて買っていたマットレスを、オンラインでも選んで買えるようにした3boon1の公式ストアです。公式ストアを変える前に、発注を自動化する管理画面と体験館の購入契約システムを先につくり、公式ストアのリニューアルは6週間でリリースしました。

<dl class="td-role">
  <dt>チーム構成</dt><dd><span>デザイン1名</span><span>フロントエンド1名</span><span>バックエンド1名</span><span>マーケティング2名</span></dd>
  <dt>役割と貢献</dt><dd class="list"><span>UX/UIデザイン</span><span>プロジェクトの推進とワークフローの構築</span><span>バックオフィスと物流システムの企画</span></dd>
  <dt>範囲</dt><dd><span>公式ストア（Webサイト）</span><span>体験館の購入契約システム</span><span>管理画面（バックオフィス）</span></dd>
</dl>

## パンデミックと体験館

3boon1に入社した直後に、新型コロナウイルスの流行が始まりました。3boon1のマットレスは客単価が100万ウォンを超える製品なので、体験館で実際に横になって接客を受ける過程が購入に大きく影響していました。防疫措置で体験館の営業が難しくなり、オフラインの売上が減りました。

オンライン広告を見たお客さまが、体験館と公式ストアでそれぞれどんな過程を経て購入するかを整理し、段階ごとに生じる不便を探しました。体験館でお客さまが得ていた情報と説明を公式ストアでも提供できれば、オンラインでも高価な製品を売れると判断しました。

<figure class="wide-figure ds-demo">
  <iframe src="{{ '/assets/work/showroom/journey.html' | relative_url }}" title="オンライン広告以降の購入ジャーニーとペインポイント" loading="lazy" style="width:100%;height:470px;border:0;display:block"></iframe>
  <figcaption>オレンジ色がペインポイントです。オンラインの経路のペインポイントを押すと、その問題をどの画面で解いたかが表示されます。</figcaption>
</figure>

## 広告で見た製品をすぐに見つけられるように

広告を見て訪れたお客さまが、広告の製品を見つけ、製品情報を素早く確認できるようにしました。最初の画面で、スクロールしなくても押せる位置にボタンを置きました。

既存のストアのトップは、プロモーションのバナーが画面の大部分を占め、製品を探すにはかなり下までスクロールする必要がありました。バナーを小さくし、その下にカテゴリボタンを置きました。プロモーションは製品のサムネイルに表示して、割引の対象を探索中に知れるようにし、体験館限定の製品もオンラインで買えるように載せました。

{% include figure.html src="/assets/work/showroom/store.jpg" alt="ストアのトップのAs-isとTo-be。大きなバナーの代わりにカテゴリボタンとプロモーションのサムネイルを置いた改修画面と変更点の注釈" caption="ストアのトップのAs-isとTo-be" width="wide" zoom=true iw=2595 ih=2220 %}

製品を見つけたあとは、価格と他の購入者の評価を確認することになります。上部の製品サムネイルを小さくし、製品名の横に価格とレビューの要約をまとめました。レビューの要約を押すと、レビューの領域にすぐ移動します。

{% include figure.html src="/assets/work/showroom/product.jpg" alt="製品プロフィールのAs-isとTo-be。製品名の横に価格とレビュー要約を配置した改修画面と変更点の注釈" caption="製品プロフィールのAs-isとTo-be" width="wide" zoom=true iw=2551 ih=2050 %}

## 体験館の説明を公式ストアへ

体験館では、オプションの名前を知らなくても、セールスマネージャーの説明を聞いて選べました。既存の公式ストアでは、リストを開いて名前だけを見て選ぶ必要がありました。選択肢をボタンで広げ、段階ごとに何を選ぶのか説明を付けました。説明の文言はセールスマネージャーが直接話しているような口調で書き、もっと知りたいお客さまには関連記事をつなげました。ページのどこからでもレビューやオプション選択に戻れるよう、上部に固定ヘッダーを置きました。

{% include figure.html src="/assets/work/showroom/options.jpg" alt="オプション選択のAs-isとTo-be。リスト形式のオプションを、説明付きのボタン型選択肢と固定ヘッダーに変えた画面" caption="オプション選択のAs-isとTo-be" width="wide" zoom=true iw=2685 ih=2050 %}

体験館はこれまで口コミに頼っていたので、ブログやSNSのレビュー以外に、内部や体験の流れを事前に見る方法がありませんでした。マーケティングチームと体験館の来店客データを一緒に見て、予約ページで体験館の内部写真と体験の流れを先に見られるようにしました。製品ページの段階ごとの選択の流れも一部取り入れ、ページの中で予約まで進めるようにしました。

{% include figure.html src="/assets/work/showroom/booking.jpg" alt="体験予約のAs-isとTo-be。体験館の内部写真とスローガンを前面に出した予約ページ" caption="体験予約のAs-isとTo-be" width="wide" zoom=true iw=2658 ih=2050 %}

## 公式ストアより先につくった管理画面

企画を進めるなかで、もっと急ぐべき問題を見つけました。売上100億ウォンを目指す会社でしたが、体験館をはじめとするすべての物流の発注を手作業で行っていました。発注のミスが多く、売上が増えるほど担当者の仕事も増えていました。

そこで公式ストアのリニューアルをいったん後回しにし、物流の発注を自動化する管理画面と、この管理画面とつながる体験館の購入契約システムを先につくりました。管理画面ができると、担当者の作業時間とミスが減り、新型コロナウイルスの時期に在宅勤務ができる環境も整いました。

<figure class="wide-figure ds-demo">
  <iframe src="{{ '/assets/work/showroom/blueprint.html' | relative_url }}" title="購入段階ごとの公式ストア・購入契約システム・管理画面の役割" loading="lazy" style="width:100%;height:470px;border:0;display:block"></iframe>
  <figcaption>お客さまの購入段階を押すと、その段階で公式ストア、購入契約システム、管理画面がそれぞれ担うことが強調されます。</figcaption>
</figure>

部署ごとの担当者にインタビューして不便を集め、解決策を整理しました。一般的なショッピングモールの管理画面の構造をもとに、体験館の予約や、購入契約の締結時の自動発注のように、3boon1に必要な機能を加えました。

<figure class="wide-figure ds-demo">
  <iframe src="{{ '/assets/work/showroom/roles.html' | relative_url }}" title="部署ごとのペインポイントと管理画面の要件" loading="lazy" style="width:100%;height:520px;border:0;display:block"></iframe>
  <figcaption>管理画面の領域を選ぶと、その機能を必要とした部署と要件が一緒に強調されます。</figcaption>
</figure>

## チャネルは違っても管理画面はひとつ

3boon1の管理画面は、公式ストアの注文、体験予約、オフラインの購入契約をすべて扱うひとつのバックオフィスです。チャネルごとに別々にたまっていた注文情報が1か所に集まりました。

セールスマネージャーは管理画面で体験館の来店客の情報を確認し、接客が終わるとタブレットで購入契約書を作成します。契約が締結されると注文が管理画面に移り、物流担当者は同じ管理画面で注文を確認して発注します。

{% include figure.html src="/assets/work/showroom/admin.jpg" alt="管理画面の体験館予約管理、タブレットの購入契約書、管理画面の注文確認と発注画面が矢印でつながったフロー" caption="体験館予約管理から購入契約、物流発注へとつながる流れ。体験館のセールスマネージャーと本社の物流担当者が同じ管理画面を使います。" width="wide" zoom=true iw=3264 ih=1062 %}

## 結果

公式ストアのリニューアルは、[3boon1デザインシステム]({{ '/ja/work/third-design-system/' | relative_url }})のコンポーネントをもとに6週間でリリースしました。手書きで行っていた購入契約とExcelで行っていた発注は、管理画面に移しました。

{% include figure.html src="/assets/work/showroom/retro.jpg" alt="公式ストアのストア、レビュー、体験予約、注文と配送、注文書、SleepCubeのランディングなど改修した画面の一覧" caption="改修した公式ストアと注文と配送の画面の一覧" width="wide" zoom=true iw=2599 ih=1778 %}

入社したとき、3boon1は創業3年目のスタートアップでしたが、デジタルプロダクトと呼べる社内システムはほとんどありませんでした。セールスマネージャーや物流担当者のように、ITの外で働いていた人たちがこのシステムの最初のユーザーで、管理画面は彼らへのインタビューで集めた業務の順番をもとに設計しました。

<script>
addEventListener('message', e => {
  const h = e.data && e.data.dsHeight;
  if (h) document.querySelectorAll('.ds-demo iframe').forEach(f => { if (f.contentWindow === e.source) f.style.height = h + 'px'; });
});
</script>
