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
    list.querySelectorAll('.group').forEach(g => g.hidden = !g.querySelector('[data-cat]:not([hidden])'));
    if (list.querySelector('.count')) { list.querySelector('.count span').textContent = n; list.querySelector('.none').hidden = n > 0; }
  };
  buttons.forEach(b => b.onclick = () => { cat = b.dataset.filter; buttons.forEach(x => x.setAttribute('aria-pressed', x === b)); still || !document.startViewTransition ? apply() : move(); });
  let last; const move = () => { items.forEach((el, i) => el.style.viewTransitionName = `item${i}`); const v = last = document.startViewTransition(apply), end = () => { if (v === last) items.forEach(el => el.style.viewTransitionName = ''); }; v.ready.catch(() => {}); v.finished.then(end, end); };
  if (box) box.oninput = apply;
}

/* Silent loops on cards: play only while on screen, with a pause button. They stay still if the visitor asked for less motion. */
document.querySelectorAll('.clip').forEach(v => {
  const b = document.createElement('button'); let wanted = !still, seen = false;
  b.className = 'hold'; b.type = 'button';
  const apply = () => {
    if (wanted && seen) v.play().catch(() => {}); else v.pause();
    b.innerHTML = wanted ? '<b></b>' : '<i class="ph ph-play" aria-hidden="true"></i>';
    b.setAttribute('aria-label', wanted ? say('Pause the clip', 'Mettre la vidéo en pause') : say('Play the clip', 'Lire la vidéo'));
  };
  b.onclick = () => { wanted = !wanted; apply(); };
  v.muted = true; v.after(b);
  new IntersectionObserver(([x]) => { seen = x.isIntersecting; apply(); }, { threshold: .4 }).observe(v); apply();
});

/* Click a photo or diagram to see it full screen */
const pics = [...document.querySelectorAll('.award-pic img, .fig img')].filter(p => !p.closest('a'));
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
/* Groups enter one item after another, pictures open like a shutter */
document.querySelectorAll('.stats,.grid2,.certs,.skills,.tongues,.arows,.fixes,.latest ol,.nums,.rlist').forEach(g => [...g.children].forEach((el, i) => { el.classList.add('step'); el.style.setProperty('--n', i % 6); }));
document.querySelectorAll('.fig:not(.hero-shot), .award-pic, .prize').forEach(el => el.classList.add('open'));
document.querySelectorAll('.sim, .talk').forEach(el => el.classList.add('reveal'));
document.querySelectorAll('.reveal, .step, .open').forEach(el => seen.observe(el));

/* Inner page titles rise word by word */
const head = $('.title');
if (head && !still) {
  const words = head.textContent.trim().split(/\s+/);
  head.setAttribute('aria-label', words.join(' ')); head.replaceChildren(...words.flatMap((w, i) => { const a = document.createElement('span'), b = document.createElement('span'); a.className = 'word'; a.setAttribute('aria-hidden', 'true'); b.textContent = w; b.style.setProperty('--n', i); a.append(b); return i ? [' ', a] : [a]; }));
}

/* Whole numbers count up the first time they are seen */
if (!still) {
  const count = new IntersectionObserver(es => es.forEach(({ isIntersecting, target: el }) => {
    if (!isIntersecting) return; count.unobserve(el);
    const [, d, rest] = el.dataset.n.match(/^(\d+)(.*)$/), end = +d, t0 = performance.now(), ms = 1100;
    requestAnimationFrame(function tick(now) { const k = Math.min(1, Math.max(0, now - t0) / ms); el.textContent = k < 1 ? Math.round(end * (1 - (1 - k) ** 4)) + rest : el.dataset.n; if (k < 1) requestAnimationFrame(tick); });
  }), { threshold: .6 });
  document.querySelectorAll('.stats strong, .nums strong, .fact strong').forEach(el => { const x = el.textContent.trim(); if (/^\d{2,}([+%]|$)/.test(x)) { el.dataset.n = x; count.observe(el); } });
}

/* Latest: the picture follows the line being read */
const news = [...document.querySelectorAll('.latest li')], peeks = [...document.querySelectorAll('.peek img')];
news.forEach((li, i) => { const show = () => [news, peeks].forEach(x => x.forEach((el, k) => el.classList.toggle('on', k === i))); li.addEventListener('pointerenter', show); li.addEventListener('focusin', show); });

/* Cards: a soft light follows the cursor */
document.querySelectorAll('.card, .skill, .ways a').forEach(c => c.addEventListener('pointermove', e => { const r = c.getBoundingClientRect(); c.style.setProperty('--x', `${e.clientX - r.left}px`); c.style.setProperty('--y', `${e.clientY - r.top}px`); }));

/* Opening a project: its picture grows into the picture of the next page */
document.addEventListener('click', e => {
  const a = e.target.closest('a[href*="project/"]'), pic = a && a.closest('article')?.querySelector('.shot');
  document.querySelectorAll('.shot').forEach(x => x.style.viewTransitionName = ''); document.querySelectorAll('.hero-shot').forEach(x => { if (pic) x.style.viewTransitionName = 'none'; });
  if (pic) pic.style.viewTransitionName = 'cover';
});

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
    g.globalAlpha = .11 * Math.min(1, p.age / 2, (p.life - p.age) / 2);
    g.beginPath(); p.pts.forEach(q => g.lineTo(w / 2 + q[0] * k, h / 2 - q[1] * k)); g.stroke();
  }
}
/* Start with lines already drawn, at staggered ages */
lines.forEach(p => { const until = 2 + Math.random() * (p.life - 4); while (p.age < until) advance(p, .05); });

/* Path tracking: unicycle robot, look-ahead feedback linearisation,
   constant sideways push plus a slow wave, optional disturbance observer. Units: metres. */
const L = .12, K = 2.2, GAIN = 6;
const ref = t => { const a = .5 * t; return { x: 1.5 * Math.sin(a), y: .75 * Math.sin(2 * a), dx: .75 * Math.cos(a), dy: .75 * Math.cos(2 * a) }; };
/* One robot on the track. wind(t, robot) gives the sideways push it receives, in metres per second. */
function makeRobot(wind, keep) {
  const b = { x: 0, y: 0, th: Math.PI / 4, ex: 0, ey: 0, t: 0, on: true, shown: 0, trail: [] };
  b.step = dt => {
    const r = ref(b.t), c = Math.cos(b.th), s = Math.sin(b.th);
    const hx = b.x + L * c, hy = b.y + L * s;
    const ux = r.dx + K * (r.x - hx) - (b.on ? b.ex : 0), uy = r.dy + K * (r.y - hy) - (b.on ? b.ey : 0);
    const v = c * ux + s * uy, w = (c * uy - s * ux) / L, [px, py] = wind(b.t, b);
    b.x += (v * c + px) * dt; b.y += (v * s + py) * dt; b.th += w * dt;
    b.ex += GAIN * (px - b.ex) * dt; b.ey += GAIN * (py - b.ey) * dt; b.t += dt;
    const n = ref(b.t), nx = b.x + L * Math.cos(b.th), ny = b.y + L * Math.sin(b.th);
    b.shown += (Math.hypot(n.x - nx, n.y - ny) - b.shown) * Math.min(1, 4 * dt);
    b.trail.push([nx, ny]); if (b.trail.length > keep) b.trail.shift();
  };
  return b;
}
/* Research demo: the robot on a floor drawn in perspective, seen from above.
   The slider sets a steady sideways wind; the cursor works like the leaf blower of the real experiment. */
const simCv = $('#sim');
let drawSim, sizeSim, stepSim;
if (simCv) {
  const D = 4.2, CAM = 3, air = { x: 0, y: 0, power: 0, target: 0 }, comp = $('#comp'), err = $('#err');
  let g, w, h, cx, unit, base, push = 1;
  const at = (x, z, up = 0) => { const p = D / (D + z); return [cx + x * unit * p, base + (CAM * p - CAM - up * 1.45 * p) * unit, p]; };
  const under = (sx, sy) => { const p = (sy - base) / (CAM * unit) + 1, z = D / Math.max(p, .3) - D; return [(sx - cx) / unit / Math.max(p, .3), z]; };
  const gust = t => [push * (.42 + .12 * Math.sin(.9 * t)), push * (.38 - .12 * Math.cos(.7 * t))];
  const bot = makeRobot((t, b) => {
    const [gx, gy] = gust(t), dx = b.x - air.x, dy = b.y - air.y, d = Math.hypot(dx, dy) + .001, f = air.power * 1.9 * Math.exp(-d * d / .55);
    return [gx + dx / d * f, gy + dy / d * f];
  }, 330);
  sizeSim = () => { ({ g, w, h } = fit(simCv)); unit = Math.min(w / 4.1, h / 1.75); cx = w / 2; base = h / 2 + unit * .02; };
  const line = (pts, from, to) => {
    for (let i = from; i < to; i++) {
      const p = at(...pts[i]), q = at(...pts[i + 1]);
      g.lineWidth = (pts.w || 1.4) * p[2]; g.globalAlpha = pts.fade ? pts.fade * (i / pts.length) ** 1.4 : pts.alpha;
      g.beginPath(); g.moveTo(p[0], p[1]); g.lineTo(q[0], q[1]); g.stroke();
    }
  };
  const track = Array.from({ length: 241 }, (_, i) => { const p = ref(i / 240 * 4 * Math.PI); return [p.x, p.y]; });
  drawSim = () => {
    g.clearRect(0, 0, w, h); g.lineCap = 'round';
    /* Floor marks lean the way the wind blows */
    g.strokeStyle = '#8fd0b0'; const [gx, gy] = gust(bot.t);
    for (let z = -1.5; z <= 2.1; z += .3) for (let x = -3; x <= 3; x += .3) {
      const p = at(x, z); if (p[0] < -20 || p[0] > w + 20 || p[1] > h + 10 || p[1] < -10) continue;
      const dx = x - air.x, dz = z - air.y, d = Math.hypot(dx, dz) + .001, f = air.power * Math.exp(-d * d / .8) * .17;
      const mx = .01 + gx * .11 + dx / d * f, mz = gy * .11 + dz / d * f, q = at(x + mx, z + mz);
      g.globalAlpha = Math.min(.85, .28 + Math.hypot(mx, mz) * 2.4) * Math.max(0, Math.min(1, p[1] / 40, (h - p[1]) / 40, p[0] / 40, (w - p[0]) / 40));
      g.lineWidth = 1.5 * p[2]; g.beginPath(); g.moveTo(p[0], p[1]); g.lineTo(q[0], q[1]); g.stroke();
    }
    g.strokeStyle = '#d5ddd8';
    for (let i = 0; i < 240; i += 3) { track.alpha = .34; line(track, i, i + 1); }
    g.strokeStyle = '#f2b452';
    bot.trail.w = 4; bot.trail.fade = .95; line(bot.trail, 0, bot.trail.length - 1);
    /* The robot: stacked plates, two wheels and a turning laser scanner, like the TurtleBot3 of the thesis */
    const c = g, r = .21, cs = Math.cos(bot.th), sn = Math.sin(bot.th);
    const disc = (up, rad, fill, edge) => { const p = at(bot.x, bot.y, up), a = rad * unit * p[2], t = CAM / D * p[2]; c.beginPath(); c.ellipse(p[0], p[1], a, a * t, 0, 0, 7); c.fillStyle = fill; c.fill(); if (edge) { c.strokeStyle = edge; c.lineWidth = 1.4; c.stroke(); } };
    c.globalAlpha = .45; disc(0, r * 1.35, '#050a08'); c.globalAlpha = 1;
    const wheels = [-1, 1].map(k => [bot.x - sn * r * .92 * k, bot.y + cs * r * .92 * k]).sort((a, b) => b[1] - a[1]);
    const wheel = q => { c.strokeStyle = '#d5ddd8'; const a = at(q[0] - cs * .05, q[1] - sn * .05, .04), b = at(q[0] + cs * .05, q[1] + sn * .05, .04); c.lineWidth = .075 * unit * a[2]; c.beginPath(); c.moveTo(a[0], a[1]); c.lineTo(b[0], b[1]); c.stroke(); };
    wheel(wheels[0]);
    for (const up of [.05, .11, .17]) { disc(up, r * .86, '#1e3a2f', '#7fc4a4'); if (up < .17) for (const k of [0, 1.57, 3.14, 4.71]) { const x = bot.x + Math.cos(bot.th + k + .78) * r * .62, z = bot.y + Math.sin(bot.th + k + .78) * r * .62, a = at(x, z, up), b = at(x, z, up + .06); c.strokeStyle = '#7fc4a4'; c.lineWidth = 1.4; c.beginPath(); c.moveTo(a[0], a[1]); c.lineTo(b[0], b[1]); c.stroke(); } }
    wheel(wheels[1]);
    for (let up = .18; up < .235; up += .012) disc(up, r * .42, '#f2b452'); disc(.236, r * .3, '#17120a');
    err.textContent = say(`Error ${(bot.shown * 100).toFixed(1)} cm`, `Erreur ${(bot.shown * 100).toFixed(1).replace('.', ',')} cm`);
  };
  stepSim = dt => { air.power += (air.target - air.power) * Math.min(1, dt * 6); air.target *= Math.exp(-dt * .55); const k = Math.max(1, Math.round(dt * 120)); for (let i = 0; i < k; i++) bot.step(dt / k); };
  const run = secs => { for (let i = 0; i < secs * 60; i++) bot.step(1 / 60); };
  run(6);
  comp.onclick = () => {
    const on = bot.on = !bot.on; comp.setAttribute('aria-pressed', on); comp.textContent = say(`Compensation: ${on ? 'on' : 'off'}`, `Compensation\u00a0: ${on ? 'activée' : 'désactivée'}`);
    if (still) { run(8); drawSim(); }
  };
  $('#push').oninput = e => { push = +e.target.value; if (still) { run(8); drawSim(); } };
  const blow = (e, f) => { const r = simCv.getBoundingClientRect(); [air.x, air.y] = under(e.clientX - r.left, e.clientY - r.top); air.target = f; };
  if (!still) {
    simCv.addEventListener('pointermove', e => { if (e.pointerType === 'mouse') blow(e, 1); });
    simCv.addEventListener('pointerdown', e => { if (e.pointerType !== 'mouse') blow(e, 1.5); });
    simCv.addEventListener('pointerleave', () => air.target = 0);
  }
}

function resize() { if (simCv) { sizeSim(); drawSim(); } sky = fit(flowCv); drawFlow(0); }
resize(); new ResizeObserver(resize).observe(document.documentElement);

if (!still) {
  let open = false, last = performance.now(), wait = 0;
  if (simCv) new IntersectionObserver(([e]) => open = e.isIntersecting).observe(simCv);
  requestAnimationFrame(function loop(now) {
    const dt = Math.min((now - last) / 1000, .05); last = now;
    wait += dt; if (wait > .03) { drawFlow(wait); wait = 0; }  /* the slow background needs only 30 frames a second */
    if (open) { stepSim(dt); drawSim(); }
    requestAnimationFrame(loop);
  });
}
