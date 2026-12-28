const still = matchMedia('(prefers-reduced-motion: reduce)').matches;
const $ = s => document.querySelector(s);
const french = document.documentElement.lang === 'fr', say = (en, fr) => french ? fr : en;

/* Mobile menu */
const menu = $('.menu'), links = $('#links');
const setMenu = open => { links.classList.toggle('open', open); menu.setAttribute('aria-expanded', open); };
menu.onclick = () => setMenu(!links.classList.contains('open'));
links.onclick = e => { if (e.target.closest('a')) setMenu(false); };
addEventListener('keydown', e => { if (e.key === 'Escape') setMenu(false); });

/* Search and filters (projects, honors and awards) */
const list = $('.filterable');
if (list) {
  const items = [...list.querySelectorAll('[data-cat]')], box = list.querySelector('.search input');
  const buttons = [...list.querySelectorAll('[data-filter]')]; let cat = 'All';
  const apply = () => {
    const words = (box ? box.value : '').toLowerCase().split(/\s+/).filter(Boolean); let n = 0;
    items.forEach(el => {
      const show = (cat === 'All' || el.dataset.cat.split(' ').includes(cat)) && words.every(w => el.dataset.text.includes(w));
      el.hidden = !show; n += show;
    });
    if (list.querySelector('.count')) { list.querySelector('.count span').textContent = n; list.querySelector('.none').hidden = n > 0; }
  };
  buttons.forEach(b => b.onclick = () => { cat = b.dataset.filter; buttons.forEach(x => x.setAttribute('aria-pressed', x === b)); apply(); });
  if (box) box.oninput = apply;
}

/* Featured projects carousel */
const slides = $('.slides');
if (slides) {
  const all = [...slides.children], bars = [...document.querySelectorAll('.bars button')], arrows = [...document.querySelectorAll('[data-go]')]; let at = 0;
  const go = i => slides.scrollTo({ left: all[Math.max(0, Math.min(all.length - 1, i))].offsetLeft - all[0].offsetLeft, behavior: still ? 'auto' : 'smooth' });
  const mark = i => { at = i; bars.forEach((b, k) => k === i ? b.setAttribute('aria-current', 'true') : b.removeAttribute('aria-current')); arrows[0].disabled = i === 0; arrows[1].disabled = i === all.length - 1; };
  arrows.forEach(b => b.onclick = () => go(at + +b.dataset.go));
  bars.forEach((b, i) => b.onclick = () => go(i));
  const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) mark(all.indexOf(e.target)); }), { root: slides, threshold: .6 });
  all.forEach(s => io.observe(s)); mark(0);
}

/* Project gallery */
const views = [...document.querySelectorAll('.view')], thumbs = [...document.querySelectorAll('.thumbs button')];
thumbs.forEach((b, i) => b.onclick = () => {
  views.forEach((v, k) => { v.hidden = k !== i; if (v.pause && k !== i) v.pause(); });
  thumbs.forEach(t => t === b ? t.setAttribute('aria-current', 'true') : t.removeAttribute('aria-current'));
});

/* Click a photo or diagram to see it full screen */
const pics = [...document.querySelectorAll('.view img, .award-pic img, .fig img')];
if (pics.length) {
  const box = document.createElement('dialog');
  box.setAttribute('aria-label', say('Full-size picture', 'Image en plein écran'));
  box.innerHTML = '<img alt=""><button><i class="ph ph-x" aria-hidden="true"></i></button>';
  box.lastChild.setAttribute('aria-label', say('Close', 'Fermer'));
  document.body.append(box); box.onclick = () => box.close();
  pics.forEach(p => {
    const open = () => { box.firstChild.src = p.src; box.firstChild.alt = p.alt; box.showModal(); };
    p.classList.add('zoom'); p.tabIndex = 0; p.setAttribute('role', 'button'); p.setAttribute('aria-label', `${say('Enlarge:', 'Agrandir\u00a0:')} ${p.alt}`);
    p.onclick = open; p.onkeydown = e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); open(); } };
  });
}

/* Contact form: composes an email, nothing is sent to a server */
const form = $('#form');
if (form) form.onsubmit = e => {
  e.preventDefault();
  const d = new FormData(form), q = encodeURIComponent;
  location.href = `mailto:${form.dataset.to}?subject=${q(d.get('subject'))}&body=${q(`${d.get('message')}\n\n${d.get('name')}\n${d.get('email')}`)}`;
};

if (form) $('#copy-msg').onclick = async e => {
  if (!form.reportValidity()) return;
  const d = new FormData(form), b = e.currentTarget;
  try { await navigator.clipboard.writeText(`${d.get('subject')}\n\n${d.get('message')}\n\n${d.get('name')}\n${d.get('email')}`); b.textContent = say('Copied', 'Copié'); }
  catch { b.textContent = say('Copy failed', 'Échec de la copie'); }
  $('#status').textContent = b.textContent;
  setTimeout(() => { b.textContent = say('Copy message', 'Copier le message'); $('#status').textContent = ''; }, 1800);
};

/* Back to top appears after a short scroll, on every page */
const mark = document.createElement('div');
mark.style.cssText = 'position:absolute;top:0;left:0;width:1px;height:300px;pointer-events:none';
document.body.append(mark);
new IntersectionObserver(([e]) => $('.totop').classList.toggle('on', !e.isIntersecting)).observe(mark);

/* Reveal on scroll */
const seen = new IntersectionObserver(es => es.forEach(e => {
  if (e.isIntersecting) { e.target.classList.add('in'); seen.unobserve(e.target); }
}), { threshold: 0.08 });
document.querySelectorAll('.reveal').forEach(el => seen.observe(el));

/* Copy buttons */
document.querySelectorAll('[data-copy]').forEach(b => b.onclick = async () => {
  const icon = b.firstElementChild;
  try {
    await navigator.clipboard.writeText(b.dataset.copy);
    icon.className = 'ph ph-check'; $('#status').textContent = say('Copied', 'Copié');
  } catch { $('#status').textContent = say('Copy failed', 'Échec de la copie'); icon.className = 'ph ph-x'; }
  setTimeout(() => { icon.className = 'ph ph-copy'; $('#status').textContent = ''; }, 1600);
});

/* Canvas sized to its box, crisp on high-density screens */
function fit(cv) {
  const r = Math.min(devicePixelRatio || 1, 2), w = cv.clientWidth, h = cv.clientHeight;
  cv.width = w * r; cv.height = h * r;
  const g = cv.getContext('2d'); g.setTransform(r, 0, 0, r, 0, 0);
  return { g, w, h };
}

/* Background: phase portrait of the Van der Pol oscillator.
   x' = y, y' = mu (1 - x^2) y - x. Lines follow the flow toward its limit cycle. */
const flowCv = $('#flow'); let sky;
const MU = .7, TAIL = 70;
const seed = p => { p.x = Math.random() * 9 - 4.5; p.y = Math.random() * 9 - 4.5; p.age = 0; p.life = 9 + Math.random() * 9; p.pts = []; return p; };
const lines = Array.from({ length: 70 }, () => seed({}));
function advance(p, dt) {
  const dx = p.y, dy = MU * (1 - p.x * p.x) * p.y - p.x, n = Math.hypot(dx, dy) + .4;
  p.x += dx / n * dt * .45; p.y += dy / n * dt * .45; p.age += dt;
  const q = p.pts[p.pts.length - 1];
  if (!q || Math.hypot(p.x - q[0], p.y - q[1]) > .03) { p.pts.push([p.x, p.y]); if (p.pts.length > TAIL) p.pts.shift(); }
  if (p.age > p.life) seed(p);
}
function drawFlow(dt) {
  const { g, w, h } = sky, k = Math.max(w, h) / 8, n = w < 768 ? 34 : lines.length;
  g.clearRect(0, 0, w, h); g.strokeStyle = '#8fd0b0'; g.lineWidth = 1.2; g.lineJoin = g.lineCap = 'round';
  for (let i = 0; i < n; i++) {
    const p = lines[i]; if (dt) advance(p, dt);
    g.globalAlpha = .16 * Math.min(1, p.age / 2, (p.life - p.age) / 2);
    g.beginPath(); p.pts.forEach(q => g.lineTo(w / 2 + q[0] * k, h / 2 - q[1] * k)); g.stroke();
  }
}
/* Start with lines already drawn, at staggered ages */
lines.forEach(p => { const until = 2 + Math.random() * (p.life - 4); while (p.age < until) advance(p, .05); });

/* Path tracking demo: unicycle robot, look-ahead feedback linearisation,
   constant sideways push plus a slow wave, optional disturbance observer. Units: metres. */
const simCv = $('#sim'), comp = $('#comp'), err = $('#err');
const L = .12, K = 2.2, GAIN = 6;
let view, push = 1, on = true, t = 0, shown = 0, trail = [];
const ref = t => { const a = .5 * t; return { x: 1.5 * Math.sin(a), y: .75 * Math.sin(2 * a), dx: .75 * Math.cos(a), dy: .75 * Math.cos(2 * a) }; };
const bot = { x: 0, y: 0, th: Math.PI / 4, ex: 0, ey: 0 };
function step(dt) {
  const r = ref(t), c = Math.cos(bot.th), s = Math.sin(bot.th);
  const hx = bot.x + L * c, hy = bot.y + L * s;
  const ux = r.dx + K * (r.x - hx) - (on ? bot.ex : 0), uy = r.dy + K * (r.y - hy) - (on ? bot.ey : 0);
  const v = c * ux + s * uy, w = (c * uy - s * ux) / L;
  const px = push * (.42 + .12 * Math.sin(.9 * t)), py = push * (-.38 + .12 * Math.cos(.7 * t));
  bot.x += (v * c + px) * dt; bot.y += (v * s + py) * dt; bot.th += w * dt;
  bot.ex += GAIN * (px - bot.ex) * dt; bot.ey += GAIN * (py - bot.ey) * dt;
  t += dt;
  const n = ref(t), nx = bot.x + L * Math.cos(bot.th), ny = bot.y + L * Math.sin(bot.th);
  shown += (Math.hypot(n.x - nx, n.y - ny) - shown) * Math.min(1, 4 * dt);
  trail.push([nx, ny]); if (trail.length > 420) trail.shift();
}
function drawSim() {
  const { g, w, h } = view, k = Math.min(w / 3.9, h / 2.3);
  const X = x => w / 2 + x * k, Y = y => h / 2 - y * k;
  g.clearRect(0, 0, w, h); g.lineJoin = g.lineCap = 'round';
  g.strokeStyle = '#9bada4'; g.lineWidth = 1.5; g.setLineDash([2, 7]); g.beginPath();
  for (let i = 0; i <= 160; i++) { const p = ref(i / 160 * 4 * Math.PI); g.lineTo(X(p.x), Y(p.y)); }
  g.stroke(); g.setLineDash([]);
  g.strokeStyle = '#f2b452'; g.lineWidth = 3; g.beginPath(); trail.forEach(p => g.lineTo(X(p[0]), Y(p[1]))); g.stroke();
  const p = ref(t); g.strokeStyle = '#f4f6f1'; g.lineWidth = 2; g.beginPath(); g.arc(X(p.x), Y(p.y), 6, 0, 7); g.stroke();
  g.save(); g.translate(X(bot.x), Y(bot.y)); g.rotate(-bot.th);
  const b = .1 * k; g.fillStyle = '#d5ddd8'; g.fillRect(-b * .5, -b * 1.25, b, b * .4); g.fillRect(-b * .5, b * .85, b, b * .4);
  g.fillStyle = '#7fc4a4'; g.beginPath(); g.arc(0, 0, b, 0, 7); g.fill();
  g.fillStyle = '#0a1411'; g.beginPath(); g.arc(b * .5, 0, b * .25, 0, 7); g.fill(); g.restore();
  err.textContent = say(`Error ${(shown * 100).toFixed(1)} cm`, `Erreur ${(shown * 100).toFixed(1).replace('.', ',')} cm`);
}
const run = secs => { for (let i = 0; i < secs * 60; i++) step(1 / 60); };
if (simCv) comp.onclick = () => {
  on = !on; comp.setAttribute('aria-pressed', on); comp.textContent = say(`Compensation: ${on ? 'on' : 'off'}`, `Compensation\u00a0: ${on ? 'activée' : 'désactivée'}`);
  if (still) { run(8); drawSim(); }
};
if (simCv) $('#push').oninput = e => { push = +e.target.value; if (still) { run(8); drawSim(); } };

function resize() { sky = fit(flowCv); drawFlow(0); if (simCv) { view = fit(simCv); drawSim(); } }
if (simCv) run(6);
resize(); new ResizeObserver(resize).observe(document.documentElement);

if (!still) {
  let visible = false, last = performance.now(), wait = 0;
  if (simCv) new IntersectionObserver(([e]) => visible = e.isIntersecting).observe(simCv);
  requestAnimationFrame(function loop(now) {
    const dt = Math.min((now - last) / 1000, .05); last = now;
    wait += dt; if (wait > .03) { drawFlow(wait); wait = 0; }  /* the slow background needs only 30 frames a second */
    if (visible) { const n = Math.max(1, Math.round(dt * 120)); for (let i = 0; i < n; i++) step(dt / n); drawSim(); }
    requestAnimationFrame(loop);
  });
}
