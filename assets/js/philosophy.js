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
