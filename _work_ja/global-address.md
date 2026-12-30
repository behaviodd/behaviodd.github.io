---
layout: project
title: グローバル配送の住所入力改善
company: MAKESTAR
period: 2026.09~12、第1次と第2次改修
role: ポリシー設計、UX設計、UIデザイン(貢献度80%)
order: 2
card_year: "2026"
cover: /assets/ai-covers/global-address.png
show_card_description: true
cover_alt: 黒い背景に置かれた3枚のカード。KR、CN、JP、HK、TWのうちCNが選択された国リスト、广东省と深圳市の下の英語地名、35/35の文字数バー
description: すべての国が同じ欄に書いていた海外配送先を、国ごとに異なる入力フォームに変えました。日本の新規ユーザーの住所再入力率は11.1%から0.5%に、UPS送り状の住所文字数エラーは26.9%から0.26%に下がりました。
tags: ["ポリシー設計", "リサーチ", "コマース"]
tldr:
  - "社内の報告チャンネルに繰り返し上がった住所の報告21件。原因は、選んだ地域をもう一度書かせる注文フォームと、お客様が見られなかった送り状用の英語住所。"
  - "国から選ぶ配送先ポップアップ。国ごとに異なる住所の出発点。現地語の住所と送り状用の英語住所の並列表示。"
  - "日本の新規ユーザーの住所再入力率は11.1%から0.5%に減少。UPS送り状の住所文字数エラーは26.9%から0.26%に減少。"
lang: ja
ref: global-address
permalink: /ja/work/global-address/
---
{% include ai-notice.html %}

海外のファンがMAKESTAR公式ストアでアルバムを買うと、最後に配送先を書きます。この画面で間違って入った住所のせいで、物流企画チームはイベントのたびに送り状を手で直していました。多いときは1回のイベントで400件を超えました。2026年9月から12月まで、配送先入力を一から設計し直しました。

ポリシー設計、UX設計、UIデザインを担当し、貢献度は80%です。デザイナー2名とフロントエンドとバックエンドの開発者、物流企画チーム、カスタマーサポートチームと一緒に進めました。第1次改修は10月15日に、第2次改修は12月3日にリリースしました。

## 住所の報告21件

社内の報告提案チャンネルには「住所」と「配送先」という言葉がよく出てきました。担当業務ではありませんでした。配送先の画面は改修して間もないのに、同じ報告が繰り返されるのが不思議でした。報告のほとんどは、物流企画チームが送り状を手作業で再発行して終わっていました。

同じ問題が繰り返されているかを確かめるため、2月から上がった住所の報告と関連スレッドを約30件集めました。同じ原因のものをまとめると21件が残り、五つのタイプに分かれました。

<figure class="wide-figure ds-table ds-col">
  <div class="scroll"><table><colgroup><col style="width:62%"><col style="width:38%"></colgroup><thead><tr><th>報告のタイプ</th><th>表に出る場所</th></tr></thead><tbody><tr><td>保存できなくても、どの欄が問題かわからない</td><td>注文フォーム、お客様</td></tr><tr><td>国ごとに違う住所の形式を一つの型で受けている</td><td>注文フォーム、お客様</td></tr><tr><td>画面の住所と送り状用の英語住所が違う</td><td>出荷、物流企画チーム</td></tr><tr><td>配送会社のルール(文字数、私書箱、実名認証)が入力段階にない</td><td>出荷、物流企画チーム</td></tr><tr><td>住所変更のポリシーと画面の文言が食い違う</td><td>お客様の問い合わせ、カスタマーサポートチーム</td></tr></tbody></table></div>
  <figcaption>2026年2月から集めた住所の報告21件のタイプ。</figcaption>
</figure>

お客様が画面で直接ぶつかるのは上の二つです。残りの三つは、注文のあと出荷と問い合わせの段階で表に出ました。

## 出荷前日に発覚するエラー

海外の配送会社は英語の住所を1行35文字までしか受け付けません。超えると送り状の上で単語の途中が切れます。7〜9月のUPS注文10,336件のうち2,777件(26.9%)がこの長さを超えていました。1日平均44件です。

このエラーは注文のときには見えず、出荷前日に送り状を出力するときに初めてわかります。物流企画チームは箱を保留にし、翌日の集荷までに住所を原文と一件ずつ照らし合わせて35文字に縮めていました。イベントごとに少なくて10件、多いと400件を超えました。6月のマレーシアのイベント2件だけで195件と353件です。名前と住所が英語ではない注文1,636件がそのまま入り、WMSで送り状の発行が止まった日もありました。

住所検証のログも開いてみました。検証を受けた38,285人のうち1,008人(2.6%)が最後まで通過できませんでした。そのうち92%が中国本土のユーザーでした。

## 原因は注文フォーム

失敗した住所を一件ずつ開いてみました。35文字を超えた住所は、ほとんどが同じ形でした。検索ですでに選んだ省・市・区が、詳細住所にもう一度書かれていました。

最初はお客様の書き間違いだと思いました。注文フォームを確認し直すと、検索で選んだ地域がどこまで埋まったのか画面に表示されていませんでした。お客様はどこまで埋まったのかわからないまま、住所を最初から全部書いていました。中国本土にはもうひとつ問題がありました。Googleの住所検索が開かないので、地名を自分で英語に書き直す必要がありました。中国本土の検証失敗の73%は、区や県の名前が合わないケースでした。

住所をいちばんよく知っているお客様は、送り状に印字される英語住所を見られませんでした。英語住所を直す物流担当者は原文を知りませんでした。間違った住所は注文フォームで作られ、修正は出荷の段階で行われていました。物流の段階で直す作業を減らすには、入力の段階を変える必要がありました。

## 国ごとに異なる住所の入力順

住所を書く順番は国ごとに違います。郵便番号だけ見ても、中国は最後に、日本は最初に書き、香港は書きません。しかし以前の注文フォームは、どの国を選んでも同じ道路名の検索窓と州、都市、郵便番号の欄を出していました。

よその国の住所の順番を、私が推測で決めることはできませんでした。注文の多い5地域出身の同僚に、住所を何から書くかを一人ずつ聞きました。AmazonやTaobaoのような現地のショッピングサイトの注文フォームも一緒に確認しました。そうして決めた地域別の入力順です。

<figure class="wide-figure ds-table ds-col">
  <div class="scroll"><table><colgroup><col style="width:20%"><col style="width:42%"><col style="width:38%"></colgroup><thead><tr><th>地域</th><th>住所を探す出発点</th><th>お客様が自分で書くもの</th></tr></thead><tbody><tr><td>韓国</td><td>道路名検索</td><td>詳細住所</td></tr><tr><td>中国本土</td><td>省 → 市 → 区を選択</td><td>道路と番地、部屋番号</td></tr><tr><td>香港</td><td>建物名検索</td><td>階と部屋番号</td></tr><tr><td>台湾</td><td>市・県と区を選択、郵便番号は自動入力</td><td>詳細住所(英語併記)</td></tr><tr><td>日本</td><td>郵便番号7桁で検索</td><td>番地と建物名、部屋番号</td></tr></tbody></table></div>
  <figcaption>注文の多い5地域の入力の出発点。</figcaption>
</figure>

お客様が自由に書く部分が多いほどエラーが増えていました。そこで公的な住所情報を見せて、お客様に選んでもらうことにしました。検索で見つかった情報は自動で埋め、残りの部分だけをお客様が書きます。選んだ地域をもう一度書く必要はありません。

住所データも国ごとに用意しました。中国本土には公式データがないので、オープンソースのデータの中から選びました。台湾と香港は政府が公開している住所データをMAKESTARのDBに取り込み、APIで提供しました。日本は日本郵便が提供する公式の住所APIを使いました。中国のお客様も、今はVPNなしで住所を検索できます。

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

## 配送先入力を決済から切り離す

以前の注文フォームは、決済画面1枚にすべての入力欄を並べていました。スクロールが長く、配送先の欄はほかの欄の間にありました。また、国ごとの入力方式を見せるには、先に国が決まっている必要がありました。

そこで配送先入力を、「配送先を入力」ボタンで開くポップアップに切り出しました。ポップアップは国の選択から始まります。各欄には「例:」で始まる実際の形式の例を付けました。画面は1段階深くなりましたが、入力欄の数は増えていません。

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

## 送り状の住所をお客様に見せる

自動翻訳で英語住所を作る方法も検討しました。でも日本の地名は同じ漢字でも読み方が違うことがあり、翻訳結果をそのまま使えませんでした。代わりに送り状用の英語住所をお客様の画面に見せることにしました。

地名を選ぶと、すぐ下に英語が表示されます。保存すると、現地語の住所と送り状用の英語住所を並べて見せます。間違いがあれば、お客様が決済の前にすぐ直せます。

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

第2次改修では、35文字の制限を入力段階に移しました。エラーの案内は問題のある欄のすぐ下に出します。注文フォームと管理画面が送り状の住所を同じ方法で計算するように揃えたのも、このときです。

## 日本は郵便番号7桁から

日本のお客様に馴染みのある方法は、郵便番号を先に入れることです。日本を選ぶとフォームが日本の住所様式に変わり、郵便番号欄の中に「郵便番号で住所を検索」があります。検索結果から住所を選ぶと、都道府県から町までがローマ字と一緒に埋まります。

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

埋まった欄はロックします。各欄の下には送り状に印字されるローマ字が付いているので、入力しながらその場で確認できます。お客様が自分で書くのは、番地と建物名、部屋番号を書く1欄だけです。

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

第1次改修のあと、住所を書き直す人は大きく減りました。初めて配送先を入力した日に住所を一度でも書き直した新規ユーザーは、日本では100人中11人から1人未満に(11.1% → 0.5%)、中国本土では100人中7人から4人に(6.8% → 3.8%)減りました。改修前の3か月(7〜9月)と改修後の2か月(10月15日〜12月11日)を比べたもので、偶然とは考えにくい差です。

最初に見ようとした指標は住所検証の失敗率でした。ところが10月1日以降、失敗ログは0件でした。データ分析の担当者と確認すると、検証の方式が変わり、このログでは失敗を測れなくなっていました。次に1日に2回以上検証した割合を見ましたが、同じ住所を繰り返し送ったケースが混ざっていました。そこで、住所を変えて再検証した場合だけを数える再入力率を指標にしました。物流側の効果はUPS送り状のエラーで別に確認しました。

<figure class="wide-figure" style="max-width:var(--col);margin-inline:auto"><div class="diagram-scroll">{% include diagrams/address-reentry.ja.svg %}</div><figcaption>注文フォームで住所を保存した新規ユーザーのうち、住所をもう一度入力したユーザーの割合です。住所検証ログ、新規ユーザー基準。</figcaption></figure>

UPS送り状の住所文字数エラーは26.9%から、第1次リリース後に1.2%、第2次リリース後に0.26%まで下がりました。検証方法だけを変えた10月1〜14日は26.2%でほぼ変わらず、入力画面を変えたあとに減りました。1日44件だったエラーは0.4件ほどに減りました。

<figure class="wide-figure" style="max-width:var(--col);margin-inline:auto"><div class="diagram-scroll">{% include diagrams/address-ups.ja.svg %}</div><figcaption>UPSの送り状リクエスト記録を注文単位で数え、リリース時点で区切って比べました。</figcaption></figure>

物流企画チームにも改めて聞きました。イベントあたり多いと400件だった住所エラーの注文は30件ほどに減り、住所エラーが1件もないイベントも出てきたそうです。リリース前には、各地域出身の同僚がプロトタイプに自分の家の住所を入れてみるテストを行い、全員が問題なく入力できました。

社内の報告から始めて、送り状の修正記録と検証ログを順に確認しました。送り状のエラーは注文フォームの入力画面で生まれていました。

地域別の入力順は、5地域出身の同僚に直接聞いて決めました。物流チームだけが見ていた送り状用の英語住所を決済前の画面に見せることで、お客様が自分で確認できるようになりました。
