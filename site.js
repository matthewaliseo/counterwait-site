// Back to top: shows once you've scrolled down, on every page.
(function () {
  var btn = document.createElement('button');
  btn.type = 'button';
  btn.className = 'to-top-btn';
  btn.setAttribute('aria-label', 'Back to top');
  btn.innerHTML = '<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path d="M12 19V5M5 12l7-7 7 7" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>';
  document.body.appendChild(btn);
  var still = window.matchMedia('(prefers-reduced-motion: reduce)');
  function update() { btn.classList.toggle('show', window.scrollY > 600); }
  window.addEventListener('scroll', update, { passive: true });
  update();
  btn.addEventListener('click', function () {
    window.scrollTo({ top: 0, behavior: still.matches ? 'auto' : 'smooth' });
    var brand = document.querySelector('header.site .brand');
    if (brand) brand.focus({ preventScroll: true });
  });
})();
