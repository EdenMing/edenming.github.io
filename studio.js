'use strict';
// Native scrolling stays native. Only the two decorative screen surfaces move.
(() => {
  const section = document.querySelector('.scroll-showcase');
  const woof = document.querySelector('.screen-woof');
  const crate = document.querySelector('.screen-crate');
  const reduced = window.matchMedia('(prefers-reduced-motion: reduce)');
  // Swipe/trackpad scrolling is native. Buttons are only an enhancement.
  const rail = document.querySelector('.dog-rail');
  if (rail) {
    const controls = document.querySelector('.gallery-controls');
    const buttons = [...controls.querySelectorAll('button')];
    controls.hidden = false;
    const update = () => {
      buttons[0].disabled = rail.scrollLeft <= 2;
      buttons[1].disabled = rail.scrollLeft + rail.clientWidth >= rail.scrollWidth - 2;
    };
    buttons.forEach(button => button.addEventListener('click', event => {
      const first = rail.querySelector('.dog-portrait');
      const gap = parseFloat(getComputedStyle(rail).columnGap) || 0;
      rail.scrollBy({left: Number(button.dataset.galleryStep) * (first.getBoundingClientRect().width + gap),
        behavior: reduced.matches || event.detail === 0 ? 'auto' : 'smooth'});
    }));
    rail.addEventListener('scroll', update, {passive:true});
    window.addEventListener('resize', update, {passive:true});
    update();
  }
  let frame = 0;
  const clamp = (n, min, max) => Math.min(max, Math.max(min, n));
  function render() {
    frame = 0;
    if (reduced.matches || !section) return;
    const rect = section.getBoundingClientRect();
    const viewport = window.innerHeight;
    if (rect.bottom < 0 || rect.top > viewport) return;
    const progress = clamp(-rect.top / Math.max(1, rect.height - viewport), 0, 1);
    const mobile = window.innerWidth <= 650;
    const travel = mobile ? 40 : 95;
    woof.style.transform = `translate3d(0,${(1-progress)*travel}px,0) rotate(${-12+progress*9}deg)`;
    crate.style.transform = `translate3d(0,${-25+progress*travel*.7}px,0) rotate(${12-progress*9}deg)`;
  }
  function schedule() {
    if (!frame && !reduced.matches) frame = requestAnimationFrame(render);
  }
  function reset() {
    if (frame) cancelAnimationFrame(frame);
    frame = 0;
    if (woof) woof.style.transform = '';
    if (crate) crate.style.transform = '';
    schedule();
  }
  if (section && woof && crate) {
    window.addEventListener('scroll', schedule, {passive:true});
    window.addEventListener('resize', schedule, {passive:true});
    reduced.addEventListener('change', reset);
    schedule();
  }
  // A single short entrance; reading content is never hidden behind JS.
  const title = document.querySelector('.hero h1');
  if (title && !reduced.matches && title.animate) {
    title.animate([{transform:'translateY(24px)',opacity:.4},{transform:'translateY(0)',opacity:1}],
      {duration:700,easing:'cubic-bezier(.23,1,.32,1)'});
  }
})();
