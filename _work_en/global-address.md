---
layout: project
title: Improving Address Entry for Global Shipping
company: MAKESTAR
period: 2026.09–12, first and second revamps
role: Policy design, UX design, UI design (80% contribution)
order: 2
card_year: "2026"
cover: /assets/ai-covers/global-address.png
show_card_description: true
cover_alt: "Three cards on a black background — a country list of KR, CN, JP, HK, and TW with CN selected, English place names under 广东省 and 深圳市, and a 35/35 character-count bar"
description: How I replaced the one overseas address form every country shared with a different form for each country, cutting address re-entry among new users in Japan from 11.1% to 0.5% and UPS label address-length errors from 26.9% to 0.26%.
tags: ["Policy design", "Research", "Commerce"]
tldr:
  - "Endless address reports in the internal issue channel. The cause: a checkout that made customers write a region they had already picked, and an English label address customers never saw."
  - "A shipping address popup that starts with the country. A different starting point for each country. The local address and the English label address side by side."
  - "Address re-entry among new users in Japan 11.1% → 0.5%. UPS label address-length errors 26.9% → 0.26%."
lang: en
ref: global-address
permalink: /en/work/global-address/
---
{% include ai-notice.html %}

When an overseas fan buys an album on the MAKESTAR official store, the last step is the shipping address. Because of this one screen, the logistics planning team fixed hundreds of labels by hand after every event. From September to December 2026, I redesigned this address entry from scratch.

I handled policy design, UX design, and UI design, with an 80% contribution. I worked with two designers, frontend and backend developers, the logistics planning team, and the customer care team. The first revamp shipped on October 15 and the second on December 3.

## Nobody asked me to

Two words showed up in our internal issue channel far more than others: “address” and “shipping.” Nobody had assigned this to me. But every thread ended the same way. The logistics planning team reissued the label by hand and the thread closed.

It kept nagging at me. So I gathered about 30 address reports and follow-up threads posted since February. Merging those with the same cause left 21, and they fell into five types.

<figure class="wide-figure ds-table ds-col">
  <div class="scroll"><table><colgroup><col style="width:62%"><col style="width:38%"></colgroup><thead><tr><th>Report type</th><th>Where it shows up</th></tr></thead><tbody><tr><td>Saving fails, but you can't tell which field is wrong</td><td>Checkout, customers</td></tr><tr><td>Every country's address format goes into one template</td><td>Checkout, customers</td></tr><tr><td>The address on screen differs from the English label address</td><td>Shipping, logistics planning team</td></tr><tr><td>Carrier rules (length, PO boxes, ID verification) are missing at entry</td><td>Shipping, logistics planning team</td></tr><tr><td>The address change policy and the screen copy don't match</td><td>Customer inquiries, customer care team</td></tr></tbody></table></div>
  <figcaption>Types of the 21 address reports collected since February 2026.</figcaption>
</figure>

Customers only run into the first two. The other three blew up behind the scenes without customers knowing.

## Errors that surface the day before shipping

Overseas carriers accept English addresses of up to 35 characters per line. Anything longer gets cut mid-word on the label. From July to September, 2,777 of 10,336 UPS orders (26.9%) went over that limit. That's 44 a day on average.

You can't see this error at checkout. It first shows up the day before shipping, when labels are printed. The logistics planning team held the boxes. Before the next day's pickup they checked each address against the original and cut it down to 35 characters. It was at least 10 orders per event and sometimes over 400. Two events in Malaysia in June produced 195 and 353 on their own. One day 1,636 orders came in with names and addresses that weren't in English, and label issuing in the WMS stopped.

I also opened the address validation logs. Of 38,285 users who went through validation, 1,008 (2.6%) never passed. 92% of them were in mainland China.

## The culprit was the checkout

I opened the failed addresses one by one. Most addresses over 35 characters looked the same. The province, city, and district already picked in the search were written again in the detailed address.

At first I thought customers had made mistakes. When I opened the checkout again, I saw they had no choice. The screen didn't show how much of the address the search had already filled in. So customers wrote everything from the top, just in case. Mainland China had it worse. Google address search doesn't open there, so people had to put place names into English themselves. 73% of validation failures in mainland China were district or county names that didn't match.

The strangest part was who saw what. Customers know their own address best, yet they couldn't see the English address printed on the label. The logistics staff who fixed that English address didn't know the original. The address broke at checkout, but the cost was paid at shipping. So I decided to fix the entry step instead of patching addresses in logistics.

## Shanghai starts with the province, Tokyo with the postal code

Every country writes addresses in its own order. Take the postal code. China puts it last, Japan puts it first, and Hong Kong doesn't use one. Yet our checkout showed the same street search box and the same state, city, and postal code fields whichever country you picked.

I only know Korean addresses well. I couldn't guess the order of someone else's address. So I asked colleagues from our five biggest order regions, one at a time.

“What do you write first in an address?”

Then we opened the checkouts of local stores like Amazon and Taobao together. These are the starting points we settled on.

<figure class="wide-figure ds-table ds-col">
  <div class="scroll"><table><colgroup><col style="width:20%"><col style="width:42%"><col style="width:38%"></colgroup><thead><tr><th>Region</th><th>Where the address search starts</th><th>What the customer types</th></tr></thead><tbody><tr><td>Korea</td><td>Street name search</td><td>Detailed address</td></tr><tr><td>Mainland China</td><td>Pick province → city → district</td><td>Road, number, and unit</td></tr><tr><td>Hong Kong</td><td>Building name search</td><td>Floor and unit</td></tr><tr><td>Taiwan</td><td>Pick city/county and district, postal code fills in</td><td>Detailed address (with English)</td></tr><tr><td>Japan</td><td>7-digit postal code search</td><td>Block number, building name, and unit</td></tr></tbody></table></div>
  <figcaption>Starting points for the five regions with the most orders.</figcaption>
</figure>

There is one rule. Fill in whatever we found and let customers type only the gaps. Nobody has to write a region they already picked.

We also sourced address data separately for each country. Mainland China has no official data, so we chose the most reliable open-source set. For Taiwan, Hong Kong, and Japan, we loaded government address data into the MAKESTAR database and served it through an API. Customers in China now search for their address without a VPN.

<figure class="wide-figure address-compare">
  <iframe src="{{ '/assets/work/address-regions.html' | relative_url }}" title="Prototype of the shipping address entry screen by country" loading="lazy" style="width:100%;height:860px;border:0;display:block"></iframe>
  <figcaption>Switch countries with the buttons above to compare which fields change on the same shipping address screen. Dimmed fields are common to all countries, and the fields under “Only in ○○ addresses” exist only for that country. Press “After saving” to see the local and English addresses that remain on the payment screen. (<a href="{{ '/assets/work/address-regions.html' | relative_url }}">Open in a new window</a>)</figcaption>
</figure>
<script>
addEventListener('message', e => {
  const h = e.data && e.data.addressCompareHeight;
  if (h) document.querySelectorAll('.address-compare iframe').forEach(f => { if (f.contentWindow === e.source) f.style.height = h + 'px'; });
});
</script>

## Taking address entry out of payment

The old checkout laid everything out on one payment screen. The scroll was long and the address fields were buried in the middle. And to show a country-specific form, the country had to be decided first.

So I moved address entry into a popup opened by an “Enter shipping address” button. The popup starts with choosing the country. Each field has an example in the real format, starting with “e.g.” The screen got one level deeper, but the number of fields didn't grow.

<figure class="wide-figure flow-slider">
  <div class="fs-tabs" role="tablist"><button type="button" role="tab" aria-selected="true" data-step="0"><span>1</span>Enter address</button><button type="button" role="tab" aria-selected="false" data-step="1"><span>2</span>Choose country</button><button type="button" role="tab" aria-selected="false" data-step="2"><span>3</span>Enter details</button><button type="button" role="tab" aria-selected="false" data-step="3"><span>4</span>Save and check</button></div>
  <div class="fs-panel" data-step="0">
    <div class="fs-text fs-asis"><span class="fs-tag">AS-IS</span><strong>Little guidance on how to enter or what was required</strong><p>Every field on the shipping address screen was laid out at once, so it wasn't clear what to fill in first.</p></div>
    <div class="fs-stage">
      <img src="{{ '/assets/work/address-flow/tobe-1.png' | relative_url }}" alt="Address entry step after the revamp" loading="lazy" width="402" height="874">
      <img class="fs-top" src="{{ '/assets/work/address-flow/asis-1.png' | relative_url }}" alt="Address entry step before the revamp" loading="lazy" width="402" height="874">
      <span class="fs-label fs-l">AS-IS</span><span class="fs-label fs-r">TO-BE</span>
      <span class="fs-handle" aria-hidden="true"></span>
      <input type="range" min="0" max="100" value="50" aria-label="Before and after comparison position for the address entry step">
    </div>
    <div class="fs-text fs-tobe"><span class="fs-tag">TO-BE</span><strong>A clear entry point</strong><p>It starts with a single “Enter shipping address” button in the shipping information on the payment screen.</p></div>
  </div>
  <div class="fs-panel" data-step="1" hidden>
    <div class="fs-text fs-asis"><span class="fs-tag">AS-IS</span><strong>Changing the country didn't change the address fields</strong><p>Whichever country was chosen, the same street search box and state, city, and postal code fields appeared.</p></div>
    <div class="fs-stage">
      <img src="{{ '/assets/work/address-flow/tobe-2.png' | relative_url }}" alt="Country selection step after the revamp" loading="lazy" width="402" height="874">
      <img class="fs-top" src="{{ '/assets/work/address-flow/asis-2.png' | relative_url }}" alt="Country selection step before the revamp" loading="lazy" width="402" height="874">
      <span class="fs-label fs-l">AS-IS</span><span class="fs-label fs-r">TO-BE</span>
      <span class="fs-handle" aria-hidden="true"></span>
      <input type="range" min="0" max="100" value="50" aria-label="Before and after comparison position for the country selection step">
    </div>
    <div class="fs-text fs-tobe"><span class="fs-tag">TO-BE</span><strong>An entry structure that starts with the country</strong><p>Choosing the country first brings up the fields and guidance for that country.</p></div>
  </div>
  <div class="fs-panel" data-step="2" hidden>
    <div class="fs-text fs-asis"><span class="fs-tag">AS-IS</span><strong>It wasn't clear how much the search result had filled in</strong><p>With no guidance on where to start the detailed address, people retyped the region name.</p></div>
    <div class="fs-stage">
      <img src="{{ '/assets/work/address-flow/tobe-3.png' | relative_url }}" alt="Address details step after the revamp" loading="lazy" width="402" height="874">
      <img class="fs-top" src="{{ '/assets/work/address-flow/asis-3.png' | relative_url }}" alt="Address details step before the revamp" loading="lazy" width="402" height="874">
      <span class="fs-label fs-l">AS-IS</span><span class="fs-label fs-r">TO-BE</span>
      <span class="fs-handle" aria-hidden="true"></span>
      <input type="range" min="0" max="100" value="50" aria-label="Before and after comparison position for the address details step">
    </div>
    <div class="fs-text fs-tobe"><span class="fs-tag">TO-BE</span><strong>Separating auto-filled and typed parts</strong><p>The selected region isn't retyped; the detailed address holds only the street, number, building, and unit.</p></div>
  </div>
  <div class="fs-panel" data-step="3" hidden>
    <div class="fs-text fs-asis"><span class="fs-tag">AS-IS</span><strong>No way to check the English label address</strong><p>Pressing “Save” ended the process, and the English address used on the label was never shown.</p></div>
    <div class="fs-stage">
      <img src="{{ '/assets/work/address-flow/tobe-4.png' | relative_url }}" alt="Save and check step after the revamp" loading="lazy" width="402" height="874">
      <img class="fs-top" src="{{ '/assets/work/address-flow/asis-4.png' | relative_url }}" alt="Save and check step before the revamp" loading="lazy" width="402" height="874">
      <span class="fs-label fs-l">AS-IS</span><span class="fs-label fs-r">TO-BE</span>
      <span class="fs-handle" aria-hidden="true"></span>
      <input type="range" min="0" max="100" value="50" aria-label="Before and after comparison position for the save and check step">
    </div>
    <div class="fs-text fs-tobe"><span class="fs-tag">TO-BE</span><strong>Checking and editing the saved result</strong><p>The local address and its English form are shown together and can be fixed right away with “Change.”</p></div>
  </div>
  <figcaption>For each of the four steps of shipping address entry, the before (AS-IS) and after (TO-BE) screens are layered. Drag the handle in the middle left and right to compare.</figcaption>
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

## Showing customers the label address

I considered generating English addresses with machine translation. But the same kanji in a Japanese place name can be read in different ways, so I couldn't trust translation. Instead, I brought the English address onto the screen.

Pick a place name and its English form appears right below. After saving, the local address and the English label address appear side by side. Customers who spot a mistake fix it right there, before paying. The person who knows the original now sees the English too.

<div class="design-pair">
<figure class="design-detail">
  <a href="{{ '/assets/work/address-pinyin.png' | relative_url }}" aria-label="View full size: screen showing Guangdong under the selected 广东省 and Shenzhen under 深圳市"><img src="{{ '/assets/work/address-pinyin.png' | relative_url }}" alt="Screen showing Guangdong under the selected 广东省 and Shenzhen under 深圳市" loading="lazy"></a>
  <figcaption>English place names checked directly under the field</figcaption>
</figure>
<figure class="design-detail">
  <a href="{{ '/assets/work/address-saved.png' | relative_url }}" aria-label="View full size: shipping information showing the saved local address together with the English label address"><img src="{{ '/assets/work/address-saved.png' | relative_url }}" alt="Shipping information showing the saved local address together with the English label address" loading="lazy"></a>
  <figcaption>The final shipping address, which can be compared and edited before ordering</figcaption>
</figure>
</div>

In the second revamp, I moved the 35-character limit into the entry step. The error message sits right under the field that caused it. This is also when we made the checkout and the admin build the label address the same way.

## Japan: seven digits and done

Japanese customers are used to entering the postal code first. Choosing Japan switches the form to the Japanese address format, with “Find address by postal code” inside the postal code field. Pick an address from the results, and everything from the prefecture down to the town (町) fills in, with romaji.

<figure class="wide-figure">
<ol style="list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:20px 16px">
  <li style="margin:0"><img src="{{ '/assets/work/address-jp-flow-1.png' | relative_url }}" alt="Japanese address entry, step 1: Checkout before entry" loading="lazy" width="804" height="1748" style="width:100%;height:auto;display:block;border-radius:12px;box-shadow:0 0 0 1px var(--rule)"><p style="margin:.6rem 0 0;font-size:14px;line-height:1.45"><b>1. Checkout before entry</b><br><span style="color:var(--muted)">One entry button in the empty shipping info</span></p></li>
  <li style="margin:0"><img src="{{ '/assets/work/address-jp-flow-2.png' | relative_url }}" alt="Japanese address entry, step 2: Choose country or region" loading="lazy" width="804" height="1748" style="width:100%;height:auto;display:block;border-radius:12px;box-shadow:0 0 0 1px var(--rule)"><p style="margin:.6rem 0 0;font-size:14px;line-height:1.45"><b>2. Choose country or region</b><br><span style="color:var(--muted)">Picking Japan switches to the Japanese address form</span></p></li>
  <li style="margin:0"><img src="{{ '/assets/work/address-jp-flow-3.png' | relative_url }}" alt="Japanese address entry, step 3: Enter the 7-digit postal code" loading="lazy" width="804" height="1748" style="width:100%;height:auto;display:block;border-radius:12px;box-shadow:0 0 0 1px var(--rule)"><p style="margin:.6rem 0 0;font-size:14px;line-height:1.45"><b>3. Enter the 7-digit postal code</b><br><span style="color:var(--muted)">The rest of the address fills in</span></p></li>
  <li style="margin:0"><img src="{{ '/assets/work/address-jp-flow-4.png' | relative_url }}" alt="Japanese address entry, step 4: Pick an address from the results" loading="lazy" width="804" height="1748" style="width:100%;height:auto;display:block;border-radius:12px;box-shadow:0 0 0 1px var(--rule)"><p style="margin:.6rem 0 0;font-size:14px;line-height:1.45"><b>4. Pick an address from the results</b><br><span style="color:var(--muted)">Japanese address shown with its postal code</span></p></li>
  <li style="margin:0"><img src="{{ '/assets/work/address-jp-flow-5.png' | relative_url }}" alt="Japanese address entry, step 5: Address filled in" loading="lazy" width="804" height="1748" style="width:100%;height:auto;display:block;border-radius:12px;box-shadow:0 0 0 1px var(--rule)"><p style="margin:.6rem 0 0;font-size:14px;line-height:1.45"><b>5. Address filled in</b><br><span style="color:var(--muted)">Prefecture down to town, with romaji</span></p></li>
  <li style="margin:0"><img src="{{ '/assets/work/address-jp-flow-6.png' | relative_url }}" alt="Japanese address entry, step 6: Checkout after entry" loading="lazy" width="804" height="1748" style="width:100%;height:auto;display:block;border-radius:12px;box-shadow:0 0 0 1px var(--rule)"><p style="margin:.6rem 0 0;font-size:14px;line-height:1.45"><b>6. Checkout after entry</b><br><span style="color:var(--muted)">Recipient, phone, and address at a glance</span></p></li>
</ol>
  <figcaption>The six steps of entering a Japanese shipping address.</figcaption>
</figure>

Filled fields are locked. Under each field is the romaji that will print on the label, so customers can check it as they type. The only field they fill in themselves is one for the block number, building name, and unit.

<div class="design-pair">
<figure class="design-detail">
  <a href="{{ '/assets/work/address-jp-detail-before.png' | relative_url }}" aria-label="Before entry"><img src="{{ '/assets/work/address-jp-detail-before.png' | relative_url }}" alt="Before entry: Entry starts with a postal code search, and the fields to be filled are locked with dimmed examples." loading="lazy" width="1206" height="1066"></a>
  <figcaption><b>Before entry</b> Entry starts with a postal code search, and the fields to be filled are locked with dimmed examples.</figcaption>
</figure>
<figure class="design-detail">
  <a href="{{ '/assets/work/address-jp-detail-after.png' | relative_url }}" aria-label="After the postal code search"><img src="{{ '/assets/work/address-jp-detail-after.png' | relative_url }}" alt="After the postal code search: Prefecture down to town are filled in, with romaji under each field." loading="lazy" width="1206" height="1308"></a>
  <figcaption><b>After the postal code search</b> Prefecture down to town are filled in, with romaji under each field.</figcaption>
</figure>
</div>

## Checking the numbers

After the first revamp, the share of new users in Japan who re-entered their address dropped from 11.1% to 0.5%. Mainland China went from 6.8% to 3.8%. This is the share of users who corrected their address and validated it again on the day they first entered a shipping address. I compared July to September with October 15 to December 11, and both regions came in at p&lt;0.001.

<figure class="wide-figure" style="max-width:var(--col);margin-inline:auto"><div class="diagram-scroll">{% include diagrams/address-reentry.en.svg %}</div><figcaption>Share of new users who saved an address at checkout and then entered it again. Based on address validation logs, new users only.</figcaption></figure>

UPS label address-length errors fell from 26.9% to 1.2% after the first release and to 0.26% after the second. From October 1 to 14, when only the validation had changed, the rate stayed at 26.2%. Changing the validation didn't reduce the errors. Changing the entry screen did. About 44 errors a day became about 0.4.

<figure class="wide-figure" style="max-width:var(--col);margin-inline:auto"><div class="diagram-scroll">{% include diagrams/address-ups.en.svg %}</div><figcaption>UPS label request records counted per order, split by release.</figcaption></figure>

I went back to the logistics planning team too. Address-error orders, once as many as 400 per event, dropped to around 30. Some events now have none at all. Before release, I asked colleagues from each region to enter their own home address in the prototype. Everyone got through without getting stuck.

## What I took away

**Where an error shows up isn't where it starts.** The errors that blew up on labels started at checkout. I found the cause only by tracing back from where the cost was paid.

**The fastest way to learn what you don't know is to ask someone who does.** Five colleagues answered “What do you write first?” and their answers became the design.

**Show the hidden information and customers fix it themselves.** The English label address used to be for logistics only. Once it was on the screen, the people who know the address best started checking it.
