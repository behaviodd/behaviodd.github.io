// 글 안의 iframe 높이를 내용에 맞춥니다 (부모 페이지가 dsHeight를 받아 적용)
(() => {
  const post = () => parent !== window && parent.postMessage({ dsHeight: Math.ceil(document.documentElement.getBoundingClientRect().height) }, '*');
  addEventListener('load', post);
  new ResizeObserver(post).observe(document.body);
})();
