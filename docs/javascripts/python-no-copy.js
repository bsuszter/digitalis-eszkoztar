(() => {
  const selector = '.md-content pre:not(.py-copyable)';
  const active = () => /\/tananyagok\/szakkorok\/python(?:\/|\.html|$)/.test(location.pathname);
  function refresh() {
    document.documentElement.classList.toggle('python-no-copy', active());
  }
  refresh();
  if (typeof document$ !== 'undefined') document$.subscribe(refresh);
  document.addEventListener('copy', event => {
    if (!active()) return;
    const selection = window.getSelection();
    if (selection && Array.from(document.querySelectorAll(selector)).some(block => selection.rangeCount && selection.getRangeAt(0).intersectsNode(block))) event.preventDefault();
  }, true);
})();