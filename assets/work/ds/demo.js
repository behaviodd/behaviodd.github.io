// 부모 문서가 iframe 높이를 맞출 수 있도록 높이를 알림
(() => {
  const post = () => parent !== window && parent.postMessage({ dsHeight: Math.ceil(document.body.getBoundingClientRect().height), dsId: document.body.dataset.demo }, '*');
  addEventListener('load', post);
  new ResizeObserver(post).observe(document.body);
})();
// 공통 세그먼트: data-group 단위로 aria-pressed 토글 후 onSeg 콜백
function seg(el, cb) {
  el.addEventListener('click', e => {
    const b = e.target.closest('button'); if (!b) return;
    el.querySelectorAll('button').forEach(x => x.setAttribute('aria-pressed', x === b));
    cb(b.dataset.v);
  });
}
function toast(root, text, ms = 2200) {
  let t = root.querySelector(':scope > .toast');
  if (!t) { t = document.createElement('div'); t.className = 'toast'; t.setAttribute('role', 'status'); root.appendChild(t); }
  t.innerHTML = '<svg width="16" height="16" viewBox="0 0 16 16" aria-hidden="true"><circle cx="8" cy="8" r="7" fill="none" stroke="currentColor" stroke-width="1.5"/><path d="M5 8.2l2 2L11 6" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>' + text;
  requestAnimationFrame(() => t.classList.add('show'));
  clearTimeout(t._h); t._h = setTimeout(() => t.classList.remove('show'), ms);
}
