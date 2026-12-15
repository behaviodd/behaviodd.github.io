---
layout: project
title: グローバル配送の住所入力改善
company: MAKESTAR
period: 2026.09–12、第1次・第2次改修
role: ポリシー設計、UX設計、UIデザイン(貢献度80%)
order: 2
card_year: "2026"
cover: /assets/ai-covers/global-address.png
show_card_description: true
cover_alt: 黒い背景に置かれた3枚のカード — KR・CN・JP・HK・TWのうちCNが選択された国リスト、广东省・深圳市の下の英語地名、35/35の文字数バー
description: すべての国が同じ欄に書いていた海外配送先の入力を、国・地域ごとに異なる入力フォームに変え、日本の新規ユーザーの住所再入力率を11.1%から0.5%に、UPS送り状の住所エラーを26.9%から0.26%に下げました。
tags: ["ポリシー設計", "リサーチ", "コマース"]
tldr:
  - "社内の報告チャンネルに「住所」と「配送先」が途切れず、最後はいつも物流企画チームが送り状を手作業で再発行していました。原因はお客様のミスではなく、すべての国を一つのフォームで受ける画面にありました。"
  - "決済画面に長く広がっていた入力フォームをボタンで開くポップアップに移し、中国本土、台湾、香港、日本ごとに住所を探す出発点を変えて設計しました。日本は郵便番号ひとつで入力が終わります。"
  - "日本の新規ユーザーの住所再入力率 11.1% → 0.5%、中国本土 6.8% → 3.8%、UPS送り状の住所文字数エラー 26.9% → 0.26%。"
lang: ja
ref: global-address
permalink: /ja/work/global-address/
---
{% include ai-notice.html %}

<figure class="wide-figure ds-stats ds-stats--plain ds-col" aria-label="改修後の主要指標">
  <div><strong>0.5%</strong><span>日本の新規ユーザーの住所再入力率</span><small>改修前 11.1%</small></div>
  <div><strong>3.8%</strong><span>中国本土の新規ユーザーの住所再入力率</span><small>改修前 6.8%</small></div>
  <div><strong>0.26%</strong><span>UPS送り状の住所文字数エラー</span><small>改修前 26.9%</small></div>
</figure>

## プロジェクト概要

MAKESTAR公式ストアで、海外のお客様が配送先を入力する画面を設計し直したプロジェクトです。ソウルから東京、上海、台北、香港まで、住所の書き方がまったく違うお客様が、同じ入力フォームひとつで住所を書いていました。

- **期間:** 2026年9月から12月まで。第1次改修は10月15日、第2次改修は12月3日にリリースしました。
- **役割:** ポリシー設計、UX設計、UIデザイン。貢献度は80%です。
- **協業:** デザイナー2名、フロントエンドとバックエンドの開発者、物流企画チーム、カスタマーサポートチーム

## 課題: 報告チャンネルで目立っていたキーワード

### きっかけは繰り返し出てくる二つの言葉でした

社内の報告・提案チャンネルに「住所」と「配送先」という言葉が上がり続けていました。誰かに頼まれた仕事ではありませんでしたが、同じキーワードの報告を探して一件ずつ読み、自分で分類しました。同じ原因のものをまとめると21件が残り、結末はいつも同じでした。物流企画チームが送り状を手作業で再発行することです。

### エラーは出荷の直前まで見えませんでした

住所が間違って入力されても、注文の段階では何も起きませんでした。問題が表に出るのは出荷の直前です。名前と住所が英語ではない海外注文1,636件がそのまま入り、WMSで送り状を発行できずに止まったこともあります。

### 問題の大きさ

住所検証のログを開くと、検証を受けた38,285人のうち2.6%にあたる1,008人が最後まで通過できていませんでした。そのうち92%が中国本土のユーザーでした。

送り状でもコストが出ていました。海外の配送会社は住所を英語で、1行35文字までしか受け付けません。7〜9月にUPSで送った注文10,336件のうち2,777件(26.9%)がこの35文字を超え、送り状の発行に失敗しました。UPSの送り状4件に1件、1日平均44件です。

### 原因はお客様ではなく画面にありました

失敗した住所を見ていくと共通点がありました。すでに選んだ地域名を詳細住所欄にもう一度書いて35文字を超えた英語住所、そして中国本土の失敗の73%を占めた区・県名の不一致です。お客様が住所を間違えたのではなく、画面が同じ内容を二度書かせていました。問題の原因は、結局私たちが作った画面だったのです。

## 原因: 売上上位3地域の住所入力環境

売上が最も多い中国本土、日本、台湾の住所入力環境から調べました。エラーが最も多い中国本土の住所をGoogleの住所APIで検索していましたが、調べてみると中国本土と香港、台湾は住所体系がまったく違いました。日本は郵便番号を先に入れると残りの住所が埋まる方式が一般的でした。見つかった問題は四つです。

1. **住所の入力スペースが長すぎました。** 決済画面ひとつでやることが多くスクロールが長く、住所体系の違う国もすべて同じフォームでした。お客様が今「住所」を入力していると、はっきりわかる別のステップが必要でした。
2. **中国本土ではGoogle APIが開きませんでした。** VPNをつけても住所データが最新ではありません。中国でもVPNや加速ツールなしで使える方法が必要でした。
3. **住所を二度入力させる構造でした。** 検索結果がないと「住所を追加」を押して手入力したあと、地域選択で同じ地域をもう一度選ぶ必要がありました。住所が二重に書かれる問題はここで起きていました。
4. **郵便番号の位置が国ごとに違いました。** 中国は郵便番号を最後に、日本は最初に書き、香港はそもそも使いません。国や地域が公式に提供する住所DBやAPIが必要でした。

## 解決1: ボタンで開く配送先入力

決済ページに長く広がっていた配送先入力フォームを、「配送先を入力」ボタンで開くポップアップひとつにまとめました。改修前は注文フォームの中で欄を一つずつ埋め、入力した住所もそのまま注文フォームに広がっていました。今はボタンを押して住所を入力するステップに入り、各欄に「例:」で始まる実際の形式の例と入力ガイドが付きます。

<figure class="wide-figure flow-slider">
  <div class="fs-tabs" role="tablist"><button type="button" role="tab" aria-selected="true" data-step="0"><span>1</span>配送先の入力</button><button type="button" role="tab" aria-selected="false" data-step="1"><span>2</span>国の選択</button><button type="button" role="tab" aria-selected="false" data-step="2"><span>3</span>住所の入力</button><button type="button" role="tab" aria-selected="false" data-step="3"><span>4</span>保存・確認</button></div>
  <div class="fs-panel" data-step="0">
    <div class="fs-text fs-asis"><span class="fs-tag">AS-IS</span><strong>入力方法や必須情報の案内が足りませんでした</strong><p>配送先登録画面のすべての欄が一度に広がり、何から埋めればよいのかが見えませんでした。</p></div>
    <div class="fs-stage">
      <img src="{{ '/assets/work/address-flow/tobe-1.png' | relative_url }}" alt="改修後の配送先入力ステップの画面" loading="lazy" width="402" height="874">
      <img class="fs-top" src="{{ '/assets/work/address-flow/asis-1.png' | relative_url }}" alt="改修前の配送先入力ステップの画面" loading="lazy" width="402" height="874">
      <span class="fs-label fs-l">AS-IS</span><span class="fs-label fs-r">TO-BE</span>
      <span class="fs-handle" aria-hidden="true"></span>
      <input type="range" min="0" max="100" value="50" aria-label="配送先入力ステップの改修前後の比較位置">
    </div>
    <div class="fs-text fs-tobe"><span class="fs-tag">TO-BE</span><strong>はっきりした入力の入り口</strong><p>決済画面の配送情報にある「配送先を入力」ボタン一つから始まります。</p></div>
  </div>
  <div class="fs-panel" data-step="1" hidden>
    <div class="fs-text fs-asis"><span class="fs-tag">AS-IS</span><strong>国を変えても住所欄は同じままでした</strong><p>どの国を選んでも、同じ道路名検索窓と州・都市・郵便番号の欄が表示されました。</p></div>
    <div class="fs-stage">
      <img src="{{ '/assets/work/address-flow/tobe-2.png' | relative_url }}" alt="改修後の国選択ステップの画面" loading="lazy" width="402" height="874">
      <img class="fs-top" src="{{ '/assets/work/address-flow/asis-2.png' | relative_url }}" alt="改修前の国選択ステップの画面" loading="lazy" width="402" height="874">
      <span class="fs-label fs-l">AS-IS</span><span class="fs-label fs-r">TO-BE</span>
      <span class="fs-handle" aria-hidden="true"></span>
      <input type="range" min="0" max="100" value="50" aria-label="国選択ステップの改修前後の比較位置">
    </div>
    <div class="fs-text fs-tobe"><span class="fs-tag">TO-BE</span><strong>国から選ぶ入力構造</strong><p>国を先に選ぶと、その国に合った入力項目と案内が表示されます。</p></div>
  </div>
  <div class="fs-panel" data-step="2" hidden>
    <div class="fs-text fs-asis"><span class="fs-tag">AS-IS</span><strong>検索結果がどこまで埋まったのかが見えませんでした</strong><p>詳細住所にどこから書けばよいかの案内がなく、地域名をもう一度書いてしまうことがありました。</p></div>
    <div class="fs-stage">
      <img src="{{ '/assets/work/address-flow/tobe-3.png' | relative_url }}" alt="改修後の住所入力ステップの画面" loading="lazy" width="402" height="874">
      <img class="fs-top" src="{{ '/assets/work/address-flow/asis-3.png' | relative_url }}" alt="改修前の住所入力ステップの画面" loading="lazy" width="402" height="874">
      <span class="fs-label fs-l">AS-IS</span><span class="fs-label fs-r">TO-BE</span>
      <span class="fs-handle" aria-hidden="true"></span>
      <input type="range" min="0" max="100" value="50" aria-label="住所入力ステップの改修前後の比較位置">
    </div>
    <div class="fs-text fs-tobe"><span class="fs-tag">TO-BE</span><strong>自動入力と手入力を分ける</strong><p>選んだ地域はもう一度書かず、詳細住所には道路・番地と建物・部屋番号だけを書きます。</p></div>
  </div>
  <div class="fs-panel" data-step="3" hidden>
    <div class="fs-text fs-asis"><span class="fs-tag">AS-IS</span><strong>送り状用の英語住所を確認できませんでした</strong><p>「保存」を押せば終わりで、送り状に使われる英語住所は表示されませんでした。</p></div>
    <div class="fs-stage">
      <img src="{{ '/assets/work/address-flow/tobe-4.png' | relative_url }}" alt="改修後の保存・確認ステップの画面" loading="lazy" width="402" height="874">
      <img class="fs-top" src="{{ '/assets/work/address-flow/asis-4.png' | relative_url }}" alt="改修前の保存・確認ステップの画面" loading="lazy" width="402" height="874">
      <span class="fs-label fs-l">AS-IS</span><span class="fs-label fs-r">TO-BE</span>
      <span class="fs-handle" aria-hidden="true"></span>
      <input type="range" min="0" max="100" value="50" aria-label="保存・確認ステップの改修前後の比較位置">
    </div>
    <div class="fs-text fs-tobe"><span class="fs-tag">TO-BE</span><strong>保存結果の確認と修正</strong><p>現地語の住所と英語表記を一緒に表示し、「変更」からすぐに直せます。</p></div>
  </div>
  <figcaption>配送先入力の四つのステップごとに、改修前(AS-IS)と改修後(TO-BE)の画面を重ねています。中央のハンドルを左右にドラッグして比べてみてください。</figcaption>
</figure>
<script>
document.querySelectorAll('.flow-slider').forEach(f => {
  const tabs = f.querySelectorAll('.fs-tabs button'), panels = f.querySelectorAll('.fs-panel');
  tabs.forEach(t => t.addEventListener('click', () => {
    tabs.forEach(x => x.setAttribute('aria-selected', x === t));
    panels.forEach(p => p.hidden = p.dataset.step !== t.dataset.step);
  }));
  f.querySelectorAll('.fs-stage').forEach(st => {
    const r = st.querySelector('input');
    const set = () => st.style.setProperty('--pos', r.value + '%');
    r.addEventListener('input', set); set();
  });
});
</script>

## 解決2: 国・地域ごとに異なる入力フォーム

ボタンから入ったあとは、選んだ国・地域に合わせて入力フォームが変わります。韓国の住所にしか慣れていない私が推測で出発点を決めるわけにはいかず、各地域出身の同僚に一人ずつ聞き、その地域でよく使われるショッピングサイトの注文フォームを一緒に開きながら入力の順番を決めました。

- **中国本土:** 省、市、区の順に選ぶとすぐ下に英語の地名が表示され、詳細住所には道路と番地、部屋番号だけを書きます。
- **台湾:** 市・県と区を選ぶと郵便番号が自動で入り、詳細住所は英語に変えて一緒に表示します。
- **香港:** 建物名を検索すると地域と道路が一緒に決まり、お客様は階と部屋番号だけを書きます。

中国本土には公式の住所データがなく量も膨大なため、オープンソースのデータのうち最も信頼できるものを選びました。台湾、香港、日本は政府が公開している住所データをMAKESTARのDBに取り込み、自社APIで提供しました。Google APIなしでも中国で住所を探せるようになったのはこのためです。

<figure class="wide-figure address-compare">
  <iframe src="{{ '/assets/work/address-regions.html' | relative_url }}" title="国別の配送先入力画面のプロトタイプ" loading="lazy" style="width:100%;height:860px;border:0;display:block"></iframe>
  <figcaption>上のボタンで国を切り替えると、同じ配送先画面でどの欄が変わるかを比較できます。薄く表示された欄はすべての国に共通で、「○○の配送先にだけある項目」の下が、その国にしかない欄です。「保存後」を押すと、決済画面に残る現地語・英語の住所が表示されます。(<a href="{{ '/assets/work/address-regions.html' | relative_url }}">新しいウィンドウで開く</a>)</figcaption>
</figure>
<script>
addEventListener('message', e => {
  const h = e.data && e.data.addressCompareHeight;
  if (h) document.querySelectorAll('.address-compare iframe').forEach(f => { if (f.contentWindow === e.source) f.style.height = h + 'px'; });
});
</script>

決済の前には、お客様が入力した現地語の住所と、海外配送で実際に使われる英語の住所を並べて表示します。送り状に印字される住所をお客様が自分で照らし合わせ、間違っていればその場で直せます。

<div class="design-pair">
<figure class="design-detail">
  <a href="{{ '/assets/work/address-pinyin.png' | relative_url }}" aria-label="選択した广东省の下にGuangdong、深圳市の下にShenzhenが表示された画面を原寸で大きく見る"><img src="{{ '/assets/work/address-pinyin.png' | relative_url }}" alt="選択した广东省の下にGuangdong、深圳市の下にShenzhenが表示された画面" loading="lazy"></a>
  <figcaption>入力欄のすぐ下で確認できる英語の地名</figcaption>
</figure>
<figure class="design-detail">
  <a href="{{ '/assets/work/address-saved.png' | relative_url }}" aria-label="保存された現地語の住所と送り状用の英語住所が一緒に表示された配送情報を原寸で大きく見る"><img src="{{ '/assets/work/address-saved.png' | relative_url }}" alt="保存された現地語の住所と送り状用の英語住所が一緒に表示された配送情報" loading="lazy"></a>
  <figcaption>注文前に照合して修正できる最終的な配送先</figcaption>
</figure>
</div>

## 解決3: 日本は郵便番号ひとつで

日本の住所は郵便番号ひとつで残りが埋まるようにしました。空の配送情報で入力ボタンを押し、日本を選ぶとフォームが日本の住所様式に切り替わります。郵便番号7桁を入れて検索結果から住所を選ぶと都道府県から町まで入力され、入力が終わった注文フォームでは受取人、連絡先、住所をまとめて確認できます。

<figure class="wide-figure">
<ol style="list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:20px 16px">
  <li style="margin:0"><img src="{{ '/assets/work/address-jp-flow-1.png' | relative_url }}" alt="日本の配送先入力 ステップ1の画面: 入力前の注文フォーム" loading="lazy" width="804" height="1748" style="width:100%;height:auto;display:block;border-radius:12px;box-shadow:0 0 0 1px var(--rule)"><p style="margin:.6rem 0 0;font-size:14px;line-height:1.45"><b>1. 入力前の注文フォーム</b><br><span style="color:var(--muted)">空の配送情報に入力ボタンがひとつ</span></p></li>
  <li style="margin:0"><img src="{{ '/assets/work/address-jp-flow-2.png' | relative_url }}" alt="日本の配送先入力 ステップ2の画面: 配送先の国・地域を選択" loading="lazy" width="804" height="1748" style="width:100%;height:auto;display:block;border-radius:12px;box-shadow:0 0 0 1px var(--rule)"><p style="margin:.6rem 0 0;font-size:14px;line-height:1.45"><b>2. 配送先の国・地域を選択</b><br><span style="color:var(--muted)">日本を選ぶと日本の住所様式に切り替え</span></p></li>
  <li style="margin:0"><img src="{{ '/assets/work/address-jp-flow-3.png' | relative_url }}" alt="日本の配送先入力 ステップ3の画面: 郵便番号7桁を入力" loading="lazy" width="804" height="1748" style="width:100%;height:auto;display:block;border-radius:12px;box-shadow:0 0 0 1px var(--rule)"><p style="margin:.6rem 0 0;font-size:14px;line-height:1.45"><b>3. 郵便番号7桁を入力</b><br><span style="color:var(--muted)">残りの住所は自動入力</span></p></li>
  <li style="margin:0"><img src="{{ '/assets/work/address-jp-flow-4.png' | relative_url }}" alt="日本の配送先入力 ステップ4の画面: 検索結果から住所を選択" loading="lazy" width="804" height="1748" style="width:100%;height:auto;display:block;border-radius:12px;box-shadow:0 0 0 1px var(--rule)"><p style="margin:.6rem 0 0;font-size:14px;line-height:1.45"><b>4. 検索結果から住所を選択</b><br><span style="color:var(--muted)">日本語の住所と郵便番号を一緒に表示</span></p></li>
  <li style="margin:0"><img src="{{ '/assets/work/address-jp-flow-5.png' | relative_url }}" alt="日本の配送先入力 ステップ5の画面: 住所の自動入力" loading="lazy" width="804" height="1748" style="width:100%;height:auto;display:block;border-radius:12px;box-shadow:0 0 0 1px var(--rule)"><p style="margin:.6rem 0 0;font-size:14px;line-height:1.45"><b>5. 住所の自動入力</b><br><span style="color:var(--muted)">都道府県から町まで入力、ローマ字を併記</span></p></li>
  <li style="margin:0"><img src="{{ '/assets/work/address-jp-flow-6.png' | relative_url }}" alt="日本の配送先入力 ステップ6の画面: 入力後の注文フォーム" loading="lazy" width="804" height="1748" style="width:100%;height:auto;display:block;border-radius:12px;box-shadow:0 0 0 1px var(--rule)"><p style="margin:.6rem 0 0;font-size:14px;line-height:1.45"><b>6. 入力後の注文フォーム</b><br><span style="color:var(--muted)">受取人、連絡先、住所をまとめて確認</span></p></li>
</ol>
  <figcaption>日本の配送先を入力する6つのステップです。</figcaption>
</figure>

郵便番号の入力ひとつで住所入力が終わるように、画面の中に四つのディテールを入れました。

1. **押して検索する郵便番号欄。** 欄の中に「郵便番号で住所を検索」を入れ、手入力ではなく検索から始まるようにしました。
2. **入力される場所を先に見せるロックされた欄。** 都道府県、市区町村、町は薄い例とともにロックし、地域名をもう一度書くことを防ぎました。
3. **各欄のすぐ下にローマ字。** 送り状に印字される英語表記を、保存する前、入力しながら確認できます。
4. **自分で書く欄はひとつ。** 番地、建物名、部屋番号だけを一つの欄に書き、例も日本で住所を書く順番どおりにしました。

<div class="design-pair">
<figure class="design-detail">
  <a href="{{ '/assets/work/address-jp-detail-before.png' | relative_url }}" aria-label="入力前"><img src="{{ '/assets/work/address-jp-detail-before.png' | relative_url }}" alt="入力前: 郵便番号の検索から始まり、入力される欄は薄い例とともにロックされています。" loading="lazy" width="1206" height="1066"></a>
  <figcaption><b>入力前</b> 郵便番号の検索から始まり、入力される欄は薄い例とともにロックされています。</figcaption>
</figure>
<figure class="design-detail">
  <a href="{{ '/assets/work/address-jp-detail-after.png' | relative_url }}" aria-label="郵便番号の検索後"><img src="{{ '/assets/work/address-jp-detail-after.png' | relative_url }}" alt="郵便番号の検索後: 都道府県から町まで入力され、各欄の下にローマ字が表示されます。" loading="lazy" width="1206" height="1308"></a>
  <figcaption><b>郵便番号の検索後</b> 都道府県から町まで入力され、各欄の下にローマ字が表示されます。</figcaption>
</figure>
</div>

## 結果

第1次改修のあと、住所を入力し直した日本の新規ユーザーは11.1%から0.5%に減りました。95%の減少です。初めて配送先を入力したユーザーのうち、同じ日に住所を直して再検証を受けたユーザーの割合で、7〜9月と10月15日〜12月11日を比べました。同じ期間に中国本土は6.8%から3.8%に下がり、両地域とも差は統計的に有意でした(p&lt;0.001)。

<figure class="wide-figure" style="max-width:var(--col);margin-inline:auto"><div class="diagram-scroll">{% include diagrams/address-reentry.ja.svg %}</div><figcaption>注文フォームで住所を保存した新規ユーザーのうち、住所をもう一度入力したユーザーの割合です。住所検証ログ、新規ユーザー基準。</figcaption></figure>

UPS送り状の住所文字数エラーは26.9%から、第1次リリース後に1.2%、35文字の制限を入力段階に移した第2次リリース後に0.26%になりました。1日約44件だったエラーが0.4件に減りました。

<figure class="wide-figure" style="max-width:var(--col);margin-inline:auto"><div class="diagram-scroll">{% include diagrams/address-ups.ja.svg %}</div><figcaption>UPSの送り状リクエスト記録を注文単位で数え、リリース時点で区切って比べました。</figcaption></figure>

## 次の課題

- **中国本土の再入力率:** 半分近く減りましたが、3.8%とまだ日本より高い状態です。
- **通関情報:** 中国の受取人の身分証のように配送会社が通関で求める情報も、住所と同じく入力段階で受け取れるようにする必要があります。
