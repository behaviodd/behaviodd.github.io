---
layout: project
title: グローバル配送の住所入力改善
company: MAKESTAR
period: 2026.09–12、第1次・第2次改修
role: ポリシー設計・デザイン
order: 2
card_year: "2026"
cover: /assets/ai-covers/global-address.png
show_card_description: true
cover_alt: 黒い背景に置かれた3枚のカード — KR・CN・JP・HK・TWのうちCNが選択された国リスト、广东省・深圳市の下の英語地名、35/35の文字数バー
description: 海外向け注文フォームを、国を先に選び送り状用の英語住所を自分で確認する構造に変え、UPS送り状の住所文字数エラー率を26.9%から0.26%に下げました。
tags: ["ポリシー設計", "リサーチ", "コマース"]
tldr:
  - "すべての国のお客様が同じ入力欄に住所を書いており、長くなった住所が海外の送り状で途切れ、物流チームが出荷前に手で直していました。"
  - "送り状の段階で切る代わりに、住所が最初に作られる注文フォームで止めることにし、国ごとの出発点、英語住所の確認、入力段階での35文字制限をポリシーから画面まで設計しました。"
  - "UPS送り状の住所文字数エラー率 26.9% → 0.26%、日本の新規ユーザーの住所再入力率 11.1% → 0.5%。"
lang: ja
ref: global-address
permalink: /ja/work/global-address/
---
{% include ai-notice.html %}

<figure class="wide-figure ds-stats ds-stats--plain ds-col" aria-label="改修後の主要指標">
  <div><strong>0.26%</strong><span>UPS送り状の住所文字数エラー率</span><small>改修前26.9%。1日約44件が0.4件に</small></div>
  <div><strong>0.5%</strong><span>日本の新規ユーザーの住所再入力率</span><small>改修前11.1%</small></div>
  <div><strong>約30件</strong><span>イベントあたり最大住所エラー</span><small>改修前約400件</small></div>
</figure>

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

## プロジェクト概要

MAKESTAR公式ストアで海外の配送先を入力する注文フォームの構造とポリシーを再設計したプロジェクトです。住所入力は2025年から何度も手を入れてきた課題でしたが、2026年に入り、Googleの住所APIに頼る構造の限界が見えてきました。送り状用の英語住所を求めても漢字で返ってくることがあり、中国本土ではGoogleの住所検索そのものが開きませんでした。そこで住所入力をゼロから設計し直すことにしました。

第1次改修(10月15日リリース)では入力フローと国別の入力構造を新しく作り、第2次改修(12月3日リリース)では国ごとにばらばらだった検索画面と入力ルールを一つに整理しました。どちらも要件の収集、事例リサーチ、ポリシー設定、ユーザーシナリオ、デザインを担当しました。PM、フロントエンド開発者、物流企画チーム、カスタマーサポートチームと協力し、ポリシーとシナリオはほとんど私が先に決めてからPMの承認を得る形で進めました。

## 課題定義

### 誰かに頼まれた仕事ではありませんでした

社内の報告・提案チャンネルに「住所」「配送先」という言葉がよく出てきて、2026年6月からは途切れることがありませんでした。キーワードで報告を集めて1件ずつ読みました。後続のスレッドまで含めて約30件、同じ原因のものをまとめると21件が残りました。

<details>
<summary>根拠:集めた報告21件を見る(新しい順)</summary>
<figure class="wide-figure ds-table">
  <div class="scroll"><table><colgroup><col style="width:13%"><col style="width:17%"><col style="width:12%"><col style="width:38%"><col style="width:20%"></colgroup><thead><tr><th>日付</th><th>報告したチーム</th><th>国・対象</th><th>現象</th><th>対応結果</th></tr></thead><tbody><tr><td>12/03</td><td>中国事業チーム</td><td>中国</td><td>受取人の身分証情報の欠落により、通関の異常が682件</td><td>確認中</td></tr><tr><td>12/02</td><td>カスタマーサポートチーム</td><td>バーレーンなど</td><td>配送先を追加すると保存ボタンが無効になるが、何を直せばよいかの案内がない</td><td>定期リリースで解決</td></tr><tr><td>12/02</td><td>B2B事業チーム</td><td>共通</td><td>入金待ちの注文で配送先を変更できるかの問い合わせ</td><td>問い合わせ</td></tr><tr><td>11/13〜11/23</td><td>物流企画チーム</td><td>中国</td><td>外国人永住権の番号を別の身分証タイプとして送り、送り状の発行が拒否された</td><td>コード値の変更が必要</td></tr><tr><td>11/19〜11/24</td><td>カスタマーサポートチーム・物流企画チーム</td><td>台湾など</td><td>受取人の英語名(パスポート名)の基準と、EZ WAY実名認証の案内が必要</td><td>EZ WAYの案内を実装</td></tr><tr><td>11/19</td><td>B2B事業チーム</td><td>共通</td><td>国・郵便番号が変わっていないのに送料が再計算される</td><td>定期リリースで解決</td></tr><tr><td>11/13</td><td>物流企画チーム</td><td>海外</td><td>私書箱(PO Box)の住所を配送会社が受け付けず、箱が保留に</td><td>カスタマーサポートチームが顧客に再依頼</td></tr><tr><td>10/15</td><td>物流企画チーム</td><td>海外</td><td>英語以外の受取人名・住所による送り状エラー</td><td>英語のみ入力できるよう制限</td></tr><tr><td>10/13</td><td>カスタマーサポートチーム</td><td>海外(管理画面)</td><td>管理画面の住所変更で州・都道府県・都市を選択できない</td><td>定期リリースで解決</td></tr><tr><td>10/12</td><td>カスタマーサポートチーム</td><td>日本</td><td>住所が統廃合された地域のローマ字データが古く登録に失敗し、イベントの応募締め切りまで購入できなかった</td><td>データを整備し、週1回点検</td></tr><tr><td>10/12</td><td>物流チーム</td><td>海外(UPS)</td><td>以前に保存された長い住所がUPSの文字数制限にかかり、送り状の発行に失敗</td><td>送り状段階の自動分割をリリース(10/15)、一部は手作業で対応</td></tr><tr><td>10/12</td><td>物流企画チーム</td><td>中国</td><td>以前の台湾の住所値が残り、州・都道府県が誤って送信された</td><td>再発防止をリリース</td></tr><tr><td>10/01〜10/06</td><td>カスタマーサポートチーム</td><td>シンガポール</td><td>住所を入力しても決済段階に進めず、配送先の保存も失敗</td><td>解決</td></tr><tr><td>9月〜12/03</td><td>カスタマーサポートチーム</td><td>共通</td><td>住所変更時の国変更に関する案内文が、実際の動作と異なる</td><td>ポリシーを議論中</td></tr><tr><td>8/28</td><td>IXチーム</td><td>中国</td><td>住所と郵便番号の組み合わせが、配送会社の配送不可エリアに該当</td><td>配送会社への確認が必要</td></tr><tr><td>8/13</td><td>カスタマーサポートチーム</td><td>韓国</td><td>郵便番号欄に直接入力して値が変わってしまう</td><td>検索窓を使うよう案内</td></tr><tr><td>8/11</td><td>カスタマーサポートチーム</td><td>海外→韓国</td><td>出荷指示の前なのに、顧客が自分で配送先を変更できない</td><td>確認</td></tr><tr><td>7/22〜7/23</td><td>カスタマーサポートチーム</td><td>米国</td><td>「保存失敗」が繰り返され、「任意」と表示された詳細住所が実際には必須</td><td>入力方法を案内</td></tr><tr><td>7/8〜7/16</td><td>FXチーム・物流企画チーム</td><td>フランス</td><td>画面上の住所と送り状用の英語住所が異なる(自動変換が別の候補を選んだ)</td><td>変換ロジックを補強</td></tr><tr><td>6/26</td><td>カスタマーサポートチーム</td><td>共通</td><td>改修前に保存した配送先で必須項目が空になっている</td><td>再入力を案内</td></tr><tr><td>2/5〜2/9</td><td>カスタマーサポートチーム</td><td>韓国・管理画面</td><td>郵便番号の誤入力、郵便番号モジュールの表示の問題、管理画面で修正したあと再読み込みしないと反映されない</td><td>修正</td></tr></tbody></table></div>
  <figcaption>2026年に社内の報告・提案チャンネルから集めた住所関連の報告です。同じ原因の後続コメントは1行にまとめ、チケット番号・顧客情報・注文番号は削除しました。</figcaption>
</figure>
</details>

最も多かったのは、同じ住所を二度入力して配送会社が受け付ける文字数を超えてしまう問題でした。しかしまとめてみると、問題は入力欄一つにあるのではありませんでした。報告は5つの類型に分かれ、そのうち二つはお客様が直接ぶつかり、三つはお客様が知らないうちに裏側で起きていました。

<figure class="wide-figure ds-table">
  <div class="scroll"><table><colgroup><col style="width:28%"><col style="width:50%"><col style="width:22%"></colgroup><thead><tr><th>類型</th><th>何が問題か</th><th>表に出る場所</th></tr></thead><tbody><tr><td><b>1. 止まったのに理由がわからない</b></td><td>保存や決済が止まっても、どの欄が問題なのか教えてくれない</td><td>顧客の入力</td></tr><tr><td><b>2. 国別の形式が画面と合わない</b></td><td>州・都市・郵便番号の体系やローマ字表記が国ごとに違うのに、一つの型で受け付ける</td><td>顧客の入力</td></tr><tr><td><b>3. 入力値と送り状の値が違う</b></td><td>画面用の住所と送り状用の英語住所を別々に保存し、その間に変換エラーや以前の値が入り込む</td><td>送り状の発行</td></tr><tr><td><b>4. 配送会社のルールが入力段階にない</b></td><td>配送会社ごとに受け付ける住所・名前・身分証の条件が違うのに、入力時に確認しない</td><td>送り状の発行・通関</td></tr><tr><td><b>5. 変更ポリシーと文言が食い違う</b></td><td>住所を変更できるタイミング、国の変更、送料差額のルールが画面の文言と違う</td><td>注文後</td></tr></tbody></table></div>
  <figcaption>報告21件を5つの類型にまとめました。第1次改修は主に2・3を、第2次改修は主に1・3・4・5を扱いました。</figcaption>
</figure>

同じエラーでも、誰がいつ見つけるかによってコストが違いました。お客様はどの欄を直せばよいかわからず、イベントの応募締め切りがある購入ではそのまま機会を逃しました。カスタマーサポートチームは原因がわからず、毎回チャンネルで質問し、お客様にもう一度連絡して住所を代わりに直していました。最も大きなコストを払っていたのは物流チームでした。エラーは出荷前日の送り状発行で初めて表に出るため、箱を保留にし、翌日に配送会社が集荷に来るまでに解決しなければなりませんでした。

住所検証のログも同じところを指していました。検証を受けた38,285人のうち1,008人(2.6%)は最後まで通過できず、その92%が中国本土のユーザーでした。中国本土の失敗の73%は、区や県の名前が検証データと合わないことで起きていました。出荷直前には、名前と住所が英語ではない海外注文1,636件が、WMSで送り状を発行できずに止まったこともありました。

### 送り状で途切れる住所

海外の配送会社は住所を英語で、1行35文字までしか受け付けません。WMSと送り状もこのルールに合わせて住所を35文字ずつ区切るため、重複表記で長くなった住所は単語の途中で途切れた状態で渡されました。原因をたどると、文字数制限だけではありませんでした。UPSは35文字の住所欄を3つ受け付けますが、自社の送り状連携はそのうち2つしか使っておらず、70文字を超える部分はまったく渡っていませんでした。

<figure class="report-quotes">
  <div class="rq">
    <p class="rq-meta"><span class="rq-av rq-av3">物</span><b>物流センターからの問い合わせ</b><span>2026年9月 · WMS開発の問い合わせチャンネル</span></p>
    <p class="rq-title">送り状の出力時に、ユーザーが入力した住所がそのまま反映されない問題</p>
    <blockquote>配送会社ごとに住所フィールドの文字数制限が異なります。UPSは住所フィールドを3つ提供しており、それぞれ35文字の制限があります。現在の実装では、UPSの場合は最大70文字までしか入力できず、70文字を超えるユーザーの住所は後ろの部分が送信されません。</blockquote>
    <blockquote>解決方法:① 3つ目の住所フィールドを追加して送り状の出力に使う — WMSの実装が必要 ② 配送会社ごとのポリシーを共通して反映したUI/UXを構成する — コマースサイトの改善が必要</blockquote>
    <div class="rq-reply"><p class="rq-meta"><span class="rq-av rq-av2">W</span><b>WMS開発会社の回答</b></p>
    <blockquote>新しい住所カラムが追加されると、WMS側で修正すべき点が多く出てくると思われます。高度化を進める際に詳しくお話しできればと思います。</blockquote></div>
  </div>
  <figcaption>送り状の住所が途切れる原因について、物流センターがWMS開発会社に問い合わせた社内チャンネルから抜粋しました。この問い合わせにある二つの解決策のうち、②が今回の注文フォーム改修で、①は物流システム高度化の課題として残りました。</figcaption>
</figure>

物流企画チームに確認すると、35文字以内に縮められない注文はすべてのイベントで出ており、少ないときで10件未満、多いときで400件以上ありました。海外配送だけで1,000件を超えるイベントでは、多いときで40%近くが住所の再確認を必要とし、その大半は中華圏と日本のユーザーでした。2026年6月には、マレーシアのイベント2件だけで送り状の発行エラーがそれぞれ195件、353件、一度に発生したこともありました。

<figure class="report-quotes">
  <div class="rq">
    <p class="rq-meta"><span class="rq-av rq-av3">物</span><b>物流企画チームの回答</b><span>2026年9月 · 住所入力の高度化に関する議論</span></p>
    <blockquote>ご指摘の住所を縮められないケースは、すべてのイベントで継続的に発生しています。イベントごとに少ないときで10件未満、多いときで400件以上発生します。</blockquote>
    <blockquote>この作業にはかなりの時間がかかり、現場の出荷も一緒に遅れているため、改善の緊急度は高いほうです。</blockquote>
    <p class="rq-ex"><span>送り状1行目</span><code>Flat ○○ ○/F Tsim Sha Tsui Distr</code><span>送り状2行目</span><code>ict ○○○○</code></p>
  </div>
  <figcaption>住所入力の高度化を議論した社内チャンネルから抜粋しました。35文字単位で区切られた送り状の住所は、単語の途中で途切れます(住所は構造だけを残しています)。</figcaption>
</figure>

> 海外配送のお客様は自分の国のやり方で住所を入力するが、注文フォームは国ごとの住所形式や配送会社の条件を知らないまま一つの型で受け付ける。そのためお客様は止まっても理由がわからず、通った住所も送り状の段階でまた引っかかり、出荷が遅れる。

## 判断が必要だった場面

### 1. 送り状ではなく、注文フォームで直すことにした

解決策は三か所にありました。物流センターがWMS開発会社に出した問い合わせにも二つが書かれていました。3つ目の住所欄を追加してWMSまで住所を分けて渡す方法(①)と、配送会社のルールを反映して注文フォームを変える方法(②)です。さらに、送り状を送る段階で長い住所を自動で分ける方法もありました。

根本的には①が正解でした。しかしWMS側の修正範囲が大きく、物流システムの高度化の際に合わせて扱うことになりました。送り状の段階で分ける方法は、実際に試す機会がありました。第1次リリースの3日前、10月12日に、改修前に保存された長い住所278件がUPSの文字数制限に引っかかり、イベント2件の海外出荷が止まりました。開発チームが送り状の段階で住所をUPSの規格に合わせて分ける防御ロジックをリリースし、ほとんどは解決しましたが、日本と台湾の住所11件はパターンが不規則で、結局手作業で処理しました。

機械が後ろから切ると、どこで区切るべきかがわかりません。出荷直前の物流企画チームでさえ、どこが重複しているかは元の住所と1件ずつ照合しなければわかりませんでした。住所を正確に知っているのはユーザーで、住所が長くなり順序が乱れるのも、ユーザーが最初に住所を書く注文フォームでした。そこで送り状段階での分割はすでに保存された住所のための安全装置として残し、新しい住所は最初から規格の中で作られるよう注文フォームを変えることにしました。

### 2. 検索窓一つではなく、国ごとに違う出発点

住所入力は海外に物を送るすべてのサービスが抱える問題なので、報告を自社製品だけの症状として絞り込む前に、同じ問題に先に向き合ったサービスを調べました。グローバルコマースプラットフォームや決済サービスの住所コンポーネント、海外チェックアウトのユーザビリティ研究、配送会社の送り状ルール、そして中国と日本のコマースの注文フォームです。多くは国別の住所形式をデータとして持ち、国を選ぶと欄の順序と名前を変えていました。そこで国を一番前に移し、決済画面には「配送先を入力」ボタンだけを残して入力と決済を分けました。

事例で最も広く使われていたのは、住所を検索して選ぶと残りを埋めてくれる方法でした。ただ、その検索がどこでも開くという前提は私たちには当てはまりませんでした。代わりに、国ごとにユーザーが住所を書くとき最初に思い浮かべるものを出発点にすることにしましたが、韓国の住所にしか慣れていない私が推測で決めるわけにはいきませんでした。各地域出身の同僚に「住所を入力するとき何から入力するか」を一人ずつ聞き、AmazonやTaobaoのようにその地域でよく使われるショッピングサイトの注文フォームを一緒に開いて、どの形が慣れているかを確かめました。

<figure class="wide-figure ds-table">
  <div class="scroll"><table><colgroup><col style="width:16%"><col style="width:32%"><col style="width:52%"></colgroup><thead><tr><th>国</th><th>住所を探す出発点</th><th>こう決めた理由</th></tr></thead><tbody><tr><td>韓国</td><td>道路名検索</td><td>ユーザーに最もなじみのある検索方法</td></tr><tr><td>中国本土</td><td>省、市、区の順に選択</td><td>Googleの住所検索が開かないため、検索の代わりに行政区画のリストが必要</td></tr><tr><td>香港</td><td>建物名で検索し、階と部屋番号を入力</td><td>住所が建物単位で書かれるため、建物が見つかれば地区と道路も決まる</td></tr><tr><td>台湾</td><td>市・県と区を選ぶと郵便番号が自動入力</td><td>現地の住所データで行政区画と郵便番号を合わせられる</td></tr><tr><td>日本</td><td>7桁の郵便番号検索</td><td>日本郵便のデータで都道府県から町までを埋められる</td></tr></tbody></table></div>
  <figcaption>注文の多い5か所を対象にし、そのうちGoogle検索が開かない中国本土を最初に変えるべきところとしました。</figcaption>
</figure>

出発点を決めたあとは、それを埋めるデータが必要でした。日本、台湾、香港には政府が公開する住所データがありましたが、中国本土には公式のデータがなく量も膨大だったため、オープンソースのデータの中で最も信頼できるものを選びました。公共データのAPIは利用許可に時間がかかったため、データをDBにダウンロードしてMAKESTARのAPIで提供する方法を選びました。

出発点は違っても、流れは同じに保ちました。見つけた情報は自動で埋め、ユーザーは足りない部分だけを書きます。中国本土なら、省・市・区を選んだあと、詳細住所には道路と番地、建物と部屋番号だけを書くよう案内し、すでに選んだ地域名をもう一度書く理由をなくしました。欄ごとに「例:」で始まる実際の形式の例と、その欄に何まで書くかを伝える入力ガイドも付けました。

日本は郵便番号ひとつで入力が終わるようにしました。日本を選ぶと郵便番号の欄が「郵便番号から住所を探す」検索に変わり、7桁を入れて結果を選ぶと都道府県から町まで埋まります。埋まる欄は薄い例と一緒にあらかじめロックし、地域名をもう一度書くことを防ぎました。欄ごとのすぐ下には送り状に印字されるローマ字を表示し、保存前に確認できるようにしました。自分で書く欄は番地と建物名、部屋番号を書く1つだけで、例も日本で住所を書く順番どおりに入れました。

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

リリース前には、国別の入力画面をプロトタイプにして、同じ同僚たちに自分の家の住所を入力してもらいました。入力と決済を分けたことで画面は1段階深くなりましたが、入力する欄の数は増えておらず、何をどこまで入力したかがよくわかるという反応が多くありました。

### 3. 翻訳する代わりに、英語住所を見せることにした

入力方法を分けても、ユーザーは自分の住所が送り状でどんな英語住所に変わるのかを知ることができませんでした。英語住所を自動で翻訳したり短縮したりする方法も検討しましたが、採用しませんでした。思った以上に英語住所に慣れていないユーザーが多く、日本の住所は同じ漢字でも地名によって読み方が違うため、機械で変換した結果をそのまま信頼できませんでした。何より自動翻訳にはGoogle APIが必要で、最も助けを必要とする中国本土のユーザーには使えない機能でした。

事例の決済サービスも現地語とローマ字の住所を扱っていますが、ローマ字の値は裏側で保存するだけで、お客様にはあまり見せていませんでした。私たちの場合は、その値が送り状にそのまま使われ、間違っていたときに正せるのはお客様しかいないという点が違いました。そこで、システムの中にしかなかった英語住所を2回画面に出しました。入力中は地名を選ぶとすぐ入力欄の下に英語表記を表示し、保存後は現地語の住所と送り状用の英語住所を並べて表示します。現地語の住所の最後にある「A座1201室」が英語住所の先頭の「Room 1201, Block A」に入っているかを、ユーザーが自分で照らし合わせられます。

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

### 4. 保存時に整え、35文字は入力時に止めた

第1次では、保存する瞬間に住所を整えました。同じ住所でも全角と半角の数字、形の違う引用符やダッシュ、重なった空白が混ざると文字数が変わり、送り状に使えない文字が入り込みます。案内を読み飛ばしたり、別の場所からコピーした住所を貼り付けたりするお客様は必ずいるので、保存時に全角を半角に変え、引用符とダッシュをそろえ、使えない文字を検査し、空白を詰める順序を決めました。そのうえで送り状の1行が35文字を超えないか、元の住所の番地と部屋番号の数字が英語住所に漏れなく入っているかを確かめ、一つでも引っかかれば直すべき欄のすぐ下で知らせました。お客様が確認した英語住所は保存時に翻訳し直さないので、お客様が見た住所がそのまま送り状まで届きます。

第1次リリース後、UPSの住所文字数エラー率は26.9%から1.2%に下がりました。しかし報告チャンネルを見続けていると、今度は注文フォームの外で問題が出てきました。運用担当者が管理画面で住所を直すと以前の英語住所がそのまま残る問題で、お客様の代わりに管理画面で住所を直した件数も10月に22件、11月に56件ありました。注文フォームには英語住所を見せる仕組みを作りましたが、管理画面にはまだなかったのです。

<figure class="report-quotes">
  <div class="rq">
    <p class="rq-meta"><span class="rq-av">カ</span><b>カスタマーサポートチームからの報告</b><span>2026年8月 · 第1次改修前 · 配送関連</span></p>
    <p class="rq-title">住所変更時、英語住所の表記欄に詳細住所が表示される</p>
    <blockquote>もともと中国を配送先として入力していたお客様が韓国の住所に変更し、その後もう一度中国の住所への変更をご依頼いただいた状況です。ご依頼の住所に変更しましたが、道路名住所の括弧内の内容が詳細住所の内容として表示されているため、正しく変更されているかご確認いただけますと幸いです。</blockquote>
  </div>
  <div class="rq">
    <p class="rq-meta"><span class="rq-av">カ</span><b>カスタマーサポートチームからの報告</b><span>2026年10月 · 第1次改修直後 · 配送関連</span></p>
    <p class="rq-title">住所変更時の英語住所への変更内容の反映</p>
    <blockquote>お客様が住所入力時に順序を誤って記入していたため修正しましたが、注文後に改めて確認すると、以前の誤った順序に戻っていたとのお問い合わせです。(…)管理画面で住所変更を行いましたが、英語住所欄には既存の入力内容を英語に変換した「(…)」の順序のまま表示されていることを確認しました。</blockquote>
    <p class="rq-ex"><span>誤った表記</span><code>(番地) 地名 4丁目、(号)</code><span>正しい表記</span><code>地名 4-(番地)-(号)</code></p>
    <div class="rq-reply"><p class="rq-meta"><span class="rq-av rq-av2">I</span><b>IXチームの回答</b></p>
    <blockquote>日本の注文では、管理画面で住所を変更すると、既存の英語住所が消えずに新しい英語住所の前にそのまま残って保存されるバグがありました。</blockquote></div>
  </div>
  <figcaption>社内の課題報告チャンネルから抜粋しました。注文番号、顧客情報、実際の住所は削除し、住所の構造だけを残しました。</figcaption>
</figure>

バグは定期リリースで直りましたが、より大きな問題は、同じ住所を注文フォームと管理画面が別々に計算していることでした。そのままでは、バグを一つ直しても同じ問題がまた起こりえました。第1次で国ごとに作った検索画面やエラーの案内もまちまちで、35文字を超える住所はまだ保存ボタンを押したあとにしか引っかかりませんでした。第2次改修では、送り状の住所を2行に分ける計算を注文フォームと管理画面で一つにそろえ、日本と香港の検索を同じ「住所を探す」ウィンドウに統一し、35文字制限を入力する瞬間へ前倒ししました。

35文字を超えて入力できないよう止めることには迷いもありました。入力を止めると注文をあきらめる人が出るおそれがあったからです。しかし35文字は配送会社が定めたルールで、守らなければ結局出荷が止まります。MAKESTARのお客様は欲しいアルバムやイベントがはっきりしている人たちなので離脱は大きくないと判断し、縮めても収まらない住所はカスタマーセンターへの問い合わせに案内しました。実際、9月30日から11月25日までに注文後に配送先の国を変えた注文の80%は、元の国から韓国への変更で、転送サービスを使うお客様が増えたと見ています。

検索結果がない場合のようにデザイン案だけでは確かめにくい状況は、日本と香港の入力をHTMLプロトタイプにし、開発者と一つずつ突き合わせました。「住所を直接入力する」は検索結果がないときだけ表示し、地域リストを読み込めなければ再試行を求める代わりに直接入力できるようにし、エラーの文言は常に該当する入力欄のすぐ下に置くというポリシーは、このとき決めました。

### 5. 採用しなかった解決策

事例で見た解決策をすべて取り入れたわけではありません。

- **貼り付けた住所の自動分割:** 入力の負担は大きく減りますが、中華圏と日本の住所は単位の間に空白がないため、分割結果を信頼しにくくなります。間違って分かれた住所を確認する負担が、またお客様に戻ります。
- **住所を1欄で入力:** 国別の形式の問題は避けられますが、送り状は住所を35文字の行単位で受け付けるため、結局出荷直前に誰かがもう一度分けなければなりません。
- **自動翻訳・自動短縮、WMSまで3つのフィールドで渡す方法:** 上で説明した理由から、採用しなかったか、物流システムの高度化の日程に回しました。

## 結果

国を先に選び、その国に合った方法で住所を探し、送り状に使われる英語住所を確認してから保存する流れに変わりました。効果は送り状、入力、物流の現場の3か所で確かめました。

<figure class="wide-figure" style="max-width:var(--col);margin-inline:auto"><div class="diagram-scroll">{% include diagrams/address-ups.ja.svg %}</div><figcaption>UPS送り状の住所文字数エラー率をリリース時点で区切って比べました。改修前の移行期間(10月1〜14日)はそれまでとほぼ同じでした。</figcaption></figure>

UPSで送った送り状のうち住所の文字数でエラーになった割合は、7〜9月に26.9%で、改修直前の10月1〜14日も26.2%とほぼ変わりませんでした。10月15日の第1次リリース後は1.2%、35文字制限を入力段階に移した12月3日の第2次リリース後は0.26%になり、1日約44件あったエラーが0.4件に減りました。

<figure class="wide-figure" style="max-width:var(--col);margin-inline:auto"><div class="diagram-scroll">{% include diagrams/address-reentry.ja.svg %}</div><figcaption>注文フォームで住所を保存した新規ユーザーのうち、住所をもう一度入力したユーザーの割合です。</figcaption></figure>

新規ユーザーが保存した住所をもう一度入力した割合は、日本が11.1%(5,180人中576人)から0.5%(4,591人中25人)に、中国本土が6.8%から3.8%に下がり、どちらも統計的に有意な差でした(p&lt;0.001)。7〜9月と第1次リリース後(10月15日〜12月11日)を分けて比べました。

<figure class="bar-chart" aria-label="物流企画チームが確認したイベントあたりの最大住所エラー件数。以前は約400件、最近は約30件。">
  <figcaption><strong>イベントあたりの最大住所エラー件数</strong></figcaption>
  <div class="bc-rows">
    <span>以前</span><span class="bc-track" aria-hidden="true"><span class="bc-bar bc-before" style="--v:100%"></span></span><strong>約400件</strong>
    <span>最近</span><span class="bc-track" aria-hidden="true"><span class="bc-bar bc-after" style="--v:7.5%"></span></span><strong>約30件</strong>
  </div>
</figure>

<figure class="report-quotes">
  <div class="rq">
    <p class="rq-meta"><span class="rq-av rq-av3">物</span><b>物流企画チームの回答</b><span>改修後 · 改善率の確認依頼への回答</span></p>
    <blockquote>以前は多いと一つのイベントで400件ほど発生していましたが、最近は一つのイベントで多くても30件、あるいは住所エラーがまったく発生しないイベントも出てきています。</blockquote>
    <blockquote>最近は住所エラーよりも、SFの身分証エラーやFedEx欧州のM-PIDエラーが発生する傾向にあります。</blockquote>
  </div>
  <figcaption>改修後のエラー件数についての質問に、物流企画チームが答えた内容を社内チャンネルから抜粋しました。</figcaption>
</figure>

物流企画チームが実感したイベントあたりの最大住所エラーも約400件から約30件に減り、住所エラーが1件もないイベントも出てきました。残ったエラーの性質も変わりました。今は住所の形式ではなく、SFの受取人の身分証やFedEx欧州配送のM-PIDのように、配送会社ごとに求められる通関情報でエラーが起きています。

## 限界と次のステップ

- **期間を分けた比較です。** A/Bテストは行っておらず、第2次リリース後の期間はまだ短いため、同じ基準で引き続き確認しています。
- **中国本土はまだ日本ほど下がっていません。** 再入力率はほぼ半分になりましたが、3.8%と日本より高く、次に見るべきところです。
- **通関情報はまだ入力段階にありません。** 中国の受取人の身分証や欧州のM-PIDのように配送会社が求める情報も、住所と同じく入力時に確かめられるべきです。
- **注文後の住所変更ポリシーと、WMSまで3つのフィールドで渡す構造**は、それぞれポリシーの議論と物流システムの高度化として続きます。

## 振り返り

この仕事で一番心に残ったのは、エラーを直す人とエラーを防げる人は違うということでした。出荷直前の物流企画チームは、すでに長くなった住所を縮めるしかなく、送り状段階の自動分割でも11件は最後まで手作業で処理しなければなりませんでした。住所を正確に知っている人に確認を任せ、配送会社のルールをその人が見る画面に移すことが、結局の解決策でした。

第1次リリースが終わりではないことも学びました。注文フォームを直すと、管理画面という別の入り口から同じ問題が出てきました。報告チャンネルを見続けていなければ、第2次改修の範囲は決められなかったと思います。
