for (const link of document.querySelectorAll('a[href]')) {
  if (link.protocol !== 'https:' && link.protocol !== 'http:') continue;

  const isExternal = link.origin !== window.location.origin;
  const isImage = /\.(?:avif|bmp|gif|ico|jpe?g|png|svg|webp)$/i.test(link.pathname);
  if (isExternal || isImage) {
    link.target = '_blank';
    link.relList.add('noopener');
  }
}

if ('IntersectionObserver' in window && matchMedia('(prefers-reduced-motion: no-preference)').matches) {
  const observer = new IntersectionObserver(entries => {
    for (const entry of entries) {
      if (entry.isIntersecting) {
        entry.target.classList.add('revealed');
        observer.unobserve(entry.target);
      }
    }
  }, { threshold: 0.12 });

  for (const block of document.querySelectorAll('[data-reveal]')) {
    observer.observe(block);
  }
}

// 카드의 두 번째 화면은 첫 호버(또는 포커스) 때만 내려받습니다.
// 목록에 들어가자마자 받으면 쓰지도 않을 이미지가 수백 KB가 됩니다.
for (const frame of document.querySelectorAll('.card-frame[data-src]')) {
  const card = frame.closest('.card');
  if (!card) continue;
  const load = () => {
    frame.src = frame.dataset.src;
    frame.removeAttribute('data-src');
    card.removeEventListener('pointerenter', load);
    card.removeEventListener('focusin', load);
  };
  card.addEventListener('pointerenter', load, { once: true });
  card.addEventListener('focusin', load, { once: true });
}
