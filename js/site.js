/* Small helpers: phone menu, search palette (Ctrl/⌘ K), current-section highlight, reading bar fallback.
   The page works without this file; delete its <script> line to turn these off. */
(() => {
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];

  // phone menu
  const nav = $('#nav'), menuBtn = $('#menuBtn');
  if (menuBtn) {
    menuBtn.addEventListener('click', () => {
      const open = nav.classList.toggle('open');
      menuBtn.setAttribute('aria-expanded', open);
    });
    nav.addEventListener('click', (ev) => { if (ev.target.closest('a')) { nav.classList.remove('open'); menuBtn.setAttribute('aria-expanded', 'false'); } });
  }

  // highlight the section being read
  const links = $$('#nav a'), byId = Object.fromEntries(links.map(a => [a.hash.slice(1), a]));
  if ('IntersectionObserver' in window) {
    // watch whole sections, so the link stays lit while any part of its section is in the middle of the screen
    const owner = new Map();
    const io = new IntersectionObserver((entries) => {
      entries.forEach(en => { const a = owner.get(en.target); if (en.isIntersecting && a) { links.forEach(l => l.removeAttribute('aria-current')); a.setAttribute('aria-current', 'true'); } });
    }, { rootMargin: '-45% 0px -50% 0px' });
    Object.keys(byId).forEach(id => { const el = document.getElementById(id); if (!el) return; const sec = el.closest('section') || el; owner.set(sec, byId[id]); io.observe(sec); });
  }

  // reading bar for browsers without scroll-driven animations
  if (!CSS.supports('animation-timeline: scroll()')) {
    const bar = $('.prog');
    const upd = () => { const h = document.documentElement; bar.style.transform = `scaleX(${h.scrollTop / Math.max(1, h.scrollHeight - h.clientHeight)})`; };
    addEventListener('scroll', upd, { passive: true }); upd();
  }

  // search palette
  const pal = $('#pal'), input = $('#palInput'), list = $('#palList'), L = window.PAL || { sec: 'Section', proj: 'Project' };
  if (!pal || !pal.showModal) return;
  const items = [
    ...links.map(a => ({ label: a.textContent.trim(), kind: L.sec, href: a.hash })),
    ...$$('.drawer .file:not([data-nosearch]) b').map(b => ({ label: b.textContent.trim(), kind: L.proj, href: '#projects' })),
  ];
  let sel = 0, shown = [];
  const render = () => {
    const q = input.value.trim().toLowerCase();
    shown = items.filter(i => !q || i.label.toLowerCase().includes(q)).slice(0, 40);
    sel = Math.min(sel, Math.max(0, shown.length - 1));
    list.innerHTML = '';
    shown.forEach((i, k) => {
      const li = document.createElement('li'), a = document.createElement('a'), s = document.createElement('span');
      a.href = i.href; a.textContent = i.label; s.textContent = i.kind; a.append(s);
      a.setAttribute('role', 'option'); a.setAttribute('aria-selected', k === sel);
      a.addEventListener('click', () => pal.close());
      li.append(a); list.append(li);
    });
  };
  const open = () => { input.value = ''; sel = 0; render(); pal.showModal(); input.focus(); };
  $('#palBtn').addEventListener('click', open);
  addEventListener('keydown', (ev) => {
    if ((ev.ctrlKey || ev.metaKey) && ev.key.toLowerCase() === 'k') { ev.preventDefault(); pal.open ? pal.close() : open(); }
  });
  input.addEventListener('input', () => { sel = 0; render(); });
  input.addEventListener('keydown', (ev) => {
    if (ev.key === 'ArrowDown') { sel = Math.min(sel + 1, shown.length - 1); render(); ev.preventDefault(); }
    else if (ev.key === 'ArrowUp') { sel = Math.max(sel - 1, 0); render(); ev.preventDefault(); }
    else if (ev.key === 'Enter' && shown[sel]) { pal.close(); location.hash = shown[sel].href; }
  });
  pal.addEventListener('click', (ev) => { if (ev.target === pal) pal.close(); });
})();

/* contact form: show the fields for the chosen reason, then send */
(() => {
  const form = document.getElementById('contactForm');
  if (!form) return;
  const status = form.querySelector('.status'), go = form.querySelector('.go');
  const sync = () => {
    const topic = form.querySelector('[name="topic"]:checked').value;
    form.elements.subject.value = `Website: ${topic}`;
    form.querySelectorAll('[data-topic]').forEach(g => { g.hidden = g.disabled = g.dataset.topic !== topic; });
  };
  form.addEventListener('change', (ev) => { if (ev.target.name === 'topic') sync(); });
  sync(); go.disabled = false;
  form.addEventListener('submit', async (ev) => {
    ev.preventDefault();
    const url = form.dataset.endpoint;
    if (!url) { status.textContent = form.dataset.off; return; }
    go.disabled = true; status.textContent = form.dataset.sending;
    try {
      const res = await fetch(url, { method: 'POST', body: new URLSearchParams(new FormData(form)) });
      if (!(await res.json()).success) throw new Error('not sent');
      form.reset(); sync(); status.textContent = form.dataset.ok;
    } catch (e) { status.textContent = form.dataset.fail; }
    go.disabled = false;
  });
})();

/* night mode: bright is the default; the choice is remembered on this device */
(() => {
  const btn = document.getElementById('themeBtn'), root = document.documentElement;
  if (!btn) return;
  const sync = () => btn.setAttribute('aria-pressed', root.dataset.theme === 'dark');
  sync();
  btn.addEventListener('click', () => {
    const dark = root.dataset.theme !== 'dark';
    if (dark) root.dataset.theme = 'dark'; else delete root.dataset.theme;
    try { localStorage.setItem('theme', dark ? 'dark' : 'light'); } catch (e) {}
    sync();
  });
})();
