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
description: すべての国が同じ欄に書いていた海外配送先を国ごとに異なる入力フォームに変え、日本の新規ユーザーの住所再入力率を11.1%から0.5%に、UPS送り状の住所文字数エラーを26.9%から0.26%に下げた話です。
tags: ["ポリシー設計", "リサーチ", "コマース"]
tldr:
  - "社内の報告チャンネルに途切れず届く住所の報告。原因は、選んだ地域をもう一度書かせる注文フォームと、お客様には見えない送り状用の英語住所。"
  - "国から選ぶ配送先ポップアップ。国ごとに異なる住所の出発点。現地語の住所と送り状用の英語住所の並列表示。"
  - "日本の新規ユーザーの住所再入力率 11.1% → 0.5%。UPS送り状の住所文字数エラー 26.9% → 0.26%。"
lang: ja
ref: global-address
permalink: /ja/work/global-address/
---
{% include ai-notice.html %}

海外のファンがMAKESTAR公式ストアでアルバムを買うと、最後に配送先を書きます。この画面ひとつのせいで、物流企画チームはイベントが終わるたびに数百件の送り状を手で直していました。2026年9月から12月まで、この配送先入力を一から設計し直しました。

ポリシー設計、UX設計、UIデザインを担当し、貢献度は80%です。デザイナー2名とフロントエンド・バックエンドの開発者、物流企画チーム、カスタマーサポートチームと一緒に進めました。第1次改修は10月15日に、第2次改修は12月3日にリリースしました。

## 誰にも頼まれなかった仕事

社内の報告・提案チャンネルには、やけによく見かける言葉がありました。「住所」と「配送先」です。誰かに頼まれた仕事ではありませんでした。でも見るたびに結末は同じでした。物流企画チームが送り状を手作業で再発行し、スレッドが閉じられます。

どうしても気になって、2月から上がった住所の報告と関連スレッドを約30件集めました。同じ原因のものをまとめると21件が残り、五つのタイプに分かれました。

<figure class="wide-figure ds-table ds-col">
  <div class="scroll"><table><colgroup><col style="width:62%"><col style="width:38%"></colgroup><thead><tr><th>報告のタイプ</th><th>表に出る場所</th></tr></thead><tbody><tr><td>保存できなくても、どの欄が問題かわからない</td><td>注文フォーム、お客様</td></tr><tr><td>国ごとに違う住所の形式を一つの型で受けている</td><td>注文フォーム、お客様</td></tr><tr><td>画面の住所と送り状用の英語住所が違う</td><td>出荷、物流企画チーム</td></tr><tr><td>配送会社のルール(文字数、私書箱、実名認証)が入力段階にない</td><td>出荷、物流企画チーム</td></tr><tr><td>住所変更のポリシーと画面の文言が食い違う</td><td>お客様の問い合わせ、カスタマーサポートチーム</td></tr></tbody></table></div>
  <figcaption>2026年2月から集めた住所の報告21件のタイプ。</figcaption>
</figure>

お客様が直接ぶつかるのは上の二つだけです。残りの三つは、お客様の知らないところで起きていました。

## 出荷前日に発覚するエラー

海外の配送会社は英語の住所を1行35文字までしか受け付けません。超えると送り状の上で単語の途中が切れます。7〜9月のUPS注文10,336件のうち2,777件(26.9%)がこの長さを超えていました。1日平均44件です。

このエラーは注文のときには見えません。出荷前日に送り状を出力するとき、初めてわかります。物流企画チームは箱を保留にし、翌日の集荷までに住所を原文と一件ずつ照らし合わせて35文字に縮めていました。イベントごとに少なくて10件、多いと400件を超えました。6月のマレーシアのイベント2件だけで195件と353件です。名前と住所が英語ではない注文1,636件がそのまま入り、WMSで送り状の発行が止まった日もありました。

住所検証のログも開いてみました。検証を受けた38,285人のうち1,008人(2.6%)が最後まで通過できませんでした。そのうち92%が中国本土のユーザーでした。

## 犯人は注文フォーム

失敗した住所を一件ずつ開いてみました。35文字を超えた住所は、ほとんどが同じ形でした。検索ですでに選んだ省・市・区が、詳細住所にもう一度書かれていました。

最初はお客様の書き間違いだと思いました。注文フォームを開き直すと、そう書くしかないことがわかりました。検索で選んだ地域がどこまで埋まったのか、画面が教えてくれなかったのです。お客様は念のため最初から全部書いていました。中国本土はさらに厳しい状況でした。Googleの住所検索が開かないので、地名を自分で英語に書き直す必要がありました。中国本土の検証失敗の73%は、区・県名が合わないケースでした。

いちばんおかしかったのは役割です。住所をいちばんよく知っているお客様は、送り状に印字される英語住所を見られませんでした。その英語住所を直す物流担当者は原文を知りませんでした。住所が壊れるのは注文フォームなのに、コストは出荷で払っていました。そこで物流での補正はやめて、入力段階を直すことにしました。

## 上海は省から、東京は郵便番号から

住所を書く順番は国ごとに違います。郵便番号だけ見ても、中国は最後に、日本は最初に書き、香港はそもそも書きません。それなのに私たちの注文フォームは、どの国を選んでも同じ道路名の検索窓と州、都市、郵便番号の欄を出していました。

韓国の住所にしか慣れていない私が、よその国の住所の順番を推測で決めるわけにはいきません。注文の多い5地域出身の同僚に一人ずつ聞きました。

「住所を書くとき、何から書きますか?」

それからAmazonやTaobaoのような現地のショッピングサイトの注文フォームを一緒に開いてみました。そうして決めた出発点です。

<figure class="wide-figure ds-table ds-col">
  <div class="scroll"><table><colgroup><col style="width:20%"><col style="width:42%"><col style="width:38%"></colgroup><thead><tr><th>地域</th><th>住所を探す出発点</th><th>お客様が自分で書くもの</th></tr></thead><tbody><tr><td>韓国</td><td>道路名検索</td><td>詳細住所</td></tr><tr><td>中国本土</td><td>省 → 市 → 区を選択</td><td>道路と番地、部屋番号</td></tr><tr><td>香港</td><td>建物名検索</td><td>階と部屋番号</td></tr><tr><td>台湾</td><td>市・県と区を選択、郵便番号は自動入力</td><td>詳細住所(英語併記)</td></tr><tr><td>日本</td><td>郵便番号7桁で検索</td><td>番地と建物名、部屋番号</td></tr></tbody></table></div>
  <figcaption>注文の多い5地域の入力の出発点。</figcaption>
</figure>

原則はひとつです。見つかった情報は自動で埋め、空いたところだけを書いてもらいます。選んだ地域をもう一度書く必要はなくなります。

住所データも国ごとに用意しました。中国本土には公式データがないので、オープンソースの中で最も信頼できるものを選びました。台湾、香港、日本は政府が公開している住所データをMAKESTARのDBに取り込み、APIで提供しました。中国のお客様も、今はVPNなしで住所を検索できます。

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

以前の注文フォームは、決済画面1枚にすべてを並べていました。スクロールが長く、配送先の欄はその途中に埋もれていました。しかも国ごとの入力方式を見せるには、先に国が決まっている必要がありました。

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

自動翻訳で英語住所を作る方法も考えました。でも日本の地名は同じ漢字でも読み方が違うことがあり、翻訳は信用できませんでした。代わりに英語住所を画面に出しました。

地名を選ぶと、すぐ下に英語が表示されます。保存すると、現地語の住所と送り状用の英語住所を並べて見せます。間違いに気づいたお客様は、決済の前にその場で直します。原文を知っている人が英語も見るようになったのです。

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

## 日本は郵便番号7桁で完了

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

## 数字で確かめる

第1次改修のあと、住所を入力し直した日本の新規ユーザーは11.1%から0.5%に減りました。中国本土は6.8%から3.8%になりました。初めて配送先を入力した日に、住所を直して再検証を受けたユーザーの割合です。7〜9月と10月15日〜12月11日を比べ、両地域ともp&lt;0.001です。

<figure class="wide-figure" style="max-width:var(--col);margin-inline:auto"><div class="diagram-scroll">{% include diagrams/address-reentry.ja.svg %}</div><figcaption>注文フォームで住所を保存した新規ユーザーのうち、住所をもう一度入力したユーザーの割合です。住所検証ログ、新規ユーザー基準。</figcaption></figure>

UPS送り状の住所文字数エラーは26.9%から、第1次リリース後に1.2%、第2次リリース後に0.26%まで下がりました。検証方法だけを変えた10月1〜14日は26.2%のままでした。検証を変えても減らなかったエラーが、入力画面を変えると減りました。1日44件だったエラーは0.4件ほどになりました。

<figure class="wide-figure" style="max-width:var(--col);margin-inline:auto"><div class="diagram-scroll">{% include diagrams/address-ups.ja.svg %}</div><figcaption>UPSの送り状リクエスト記録を注文単位で数え、リリース時点で区切って比べました。</figcaption></figure>

物流企画チームにも改めて聞きました。イベントあたり多いと400件だった住所エラーの注文は30件ほどに減り、住所エラーが1件もないイベントも出てきたそうです。リリース前には、各地域出身の同僚にプロトタイプへ自分の家の住所を入れてもらいました。全員つまずかずに入力できました。

## やってみて残ったこと

**エラーが表に出る場所と、生まれる場所は違います。** 送り状で起きたエラーの原因は注文フォームにありました。コストを払っている場所から逆にたどって、ようやく原因が見えました。

**わからないことは、知っている人に聞くのがいちばん早いです。** 同僚5人に聞いた「何から書きますか?」の答えが、そのまま設計になりました。

**隠していた情報を見せると、お客様が直します。** 送り状用の英語住所は、もともと物流だけが見る情報でした。画面に出すと、住所をいちばんよく知っている人が自分で確認するようになりました。
