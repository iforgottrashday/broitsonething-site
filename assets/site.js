// Mobile menu
const menuBtn = document.querySelector('.menu-btn');
const menu = document.getElementById('menu');
if (menuBtn && menu) {
  menuBtn.addEventListener('click', () => {
    const open = menu.classList.toggle('open');
    menuBtn.setAttribute('aria-expanded', open);
    menuBtn.textContent = open ? 'Close' : 'Menu';
  });
}

// Animated "wub" bars
const wub = document.getElementById('wub');
if (wub) {
  const n = window.innerWidth < 600 ? 32 : 64;
  for (let i = 0; i < n; i++) {
    const bar = document.createElement('i');
    bar.style.animationDelay = (Math.sin(i * 0.45) * 0.55 + (i % 5) * 0.07).toFixed(2) + 's';
    bar.style.animationDuration = (0.8 + (i % 7) * 0.09).toFixed(2) + 's';
    wub.appendChild(bar);
  }
}

// Release countdown: any element with data-drop="ISO date"
document.querySelectorAll('[data-drop]').forEach(box => {
  const drop = new Date(box.dataset.drop).getTime();
  const pad = v => String(v).padStart(2, '0');
  const cell = k => box.querySelector('[data-k="' + k + '"]');
  const timer = setInterval(tick, 1000);
  function tick() {
    let t = Math.max(0, drop - Date.now());
    if (t === 0) {
      box.innerHTML = '<div style="flex:1"><b>OUT NOW</b><span>Go stream it</span></div>';
      const cta = document.querySelector('[data-drop-cta]');
      if (cta) { cta.textContent = 'Listen now'; if (cta.dataset.dropCta) cta.href = cta.dataset.dropCta; }
      return clearInterval(timer);
    }
    const d = Math.floor(t / 864e5); t -= d * 864e5;
    const h = Math.floor(t / 36e5);  t -= h * 36e5;
    const m = Math.floor(t / 6e4);   t -= m * 6e4;
    cell('d').textContent = d;
    cell('h').textContent = pad(h);
    cell('m').textContent = pad(m);
    cell('s').textContent = pad(Math.floor(t / 1e3));
  }
  tick();
});

// Reveal sections as they scroll into view
(() => {
  if (!('IntersectionObserver' in window)) return;
  document.documentElement.classList.add('js');
  const els = document.querySelectorAll('main > section:not(:first-child) .wrap');
  const io = new IntersectionObserver(entries => {
    entries.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
  }, { rootMargin: '0px 0px -8% 0px' });
  els.forEach(el => { el.classList.add('reveal'); io.observe(el); });
})();

// Content that should only appear after a release date
document.querySelectorAll('template[data-after]').forEach(t => {
  if (Date.now() >= new Date(t.dataset.after).getTime()) t.replaceWith(t.content.cloneNode(true));
});

// Content that should disappear on a release date
document.querySelectorAll('[data-until]').forEach(el => {
  if (Date.now() >= new Date(el.dataset.until).getTime()) el.remove();
});
