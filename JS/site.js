(() => {
const D = document, R = D.documentElement, $ = (s, c = D) => c.querySelector(s), $$ = (s, c = D) => [...c.querySelectorAll(s)];
const calmo = matchMedia('(prefers-reduced-motion:reduce)').matches;
const poupa = !!navigator.connection?.saveData;
const evento = (event, dados = {}) => (window.dataLayer = window.dataLayer || []).push({ event, ...dados });
const cfg = window.FIAIZ;

/* ---------- topo, menu e barra fixa ---------- */
const topo = $('.topo'), barra = $('.barra');
let ult = scrollY, base = scrollY, desce = true, esconde = 0;
const aoRolar = () => {
  const y = scrollY;
  if (topo) {
    topo.classList.toggle('solido', y > 40);
    const d = y > ult;
    if (y !== ult && d !== desce) { desce = d; base = ult; }
    if (y < 80) topo.classList.remove('some');
    else if (desce && y - base > 12) topo.classList.add('some');
    else if (!desce && base - y > 50) topo.classList.remove('some');
  }
  ult = y;
};
addEventListener('scroll', aoRolar, { passive: true }); aoRolar();
if (barra) {
  const io = new IntersectionObserver((es) => { es.forEach((e) => { e.isIntersecting ? e.target.dataset.v = 1 : delete e.target.dataset.v; }); barra.classList.toggle('some', $$('[data-sem-barra]').some((x) => x.dataset.v)); }, { threshold: .15 });
  $$('[data-sem-barra]').forEach((x) => io.observe(x));
}
const lat = $('.lateral');
const menu = (abre) => { R.classList.toggle('menu-aberto', abre); $('.hamb').setAttribute('aria-expanded', abre); abre ? setTimeout(() => $('.fecha', lat).focus(), 60) : $('.hamb').focus({ preventScroll: true }); };
$('.hamb')?.addEventListener('click', () => menu(true));
$('.fecha')?.addEventListener('click', () => menu(false));
$('.veu')?.addEventListener('click', () => menu(false));
lat?.addEventListener('click', (e) => { if (e.target.closest('a')) menu(false); });
addEventListener('keydown', (e) => { if (e.key === 'Escape' && R.classList.contains('menu-aberto')) menu(false); });
lat?.addEventListener('keydown', (e) => {
  if (e.key !== 'Tab') return;
  const f = $$('a,button', lat), a = D.activeElement;
  if (e.shiftKey && a === f[0]) { e.preventDefault(); f.at(-1).focus(); } else if (!e.shiftKey && a === f.at(-1)) { e.preventDefault(); f[0].focus(); }
});

/* ---------- aberto agora (sempre no horário de São Paulo) ---------- */
const p = Object.fromEntries(new Intl.DateTimeFormat('en-US', { timeZone: 'America/Sao_Paulo', weekday: 'short', hour: 'numeric', minute: 'numeric', hourCycle: 'h23' }).formatToParts(new Date()).map((x) => [x.type, x.value]));
const dia = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'].indexOf(p.weekday), hora = +p.hour + p.minute / 60;
const H = cfg.horarios, hj = H[dia];
let frase, aberto = false;
if (hj && hora >= hj[0] && hora < hj[1]) { aberto = true; frase = `Aberto até ${hj[1]}h`; }
else if (hj && hora < hj[0]) frase = `Abre hoje às ${hj[0]}h`;
else { let k = 1; while (!H[(dia + k) % 7]) k++; const n = (dia + k) % 7; frase = `Fechado, abre ${k === 1 ? 'amanhã' : ['domingo', 'segunda', 'terça', 'quarta', 'quinta', 'sexta', 'sábado'][n]} às ${H[n][0]}h`; }
$$('[data-estado]').forEach((e) => { e.classList.toggle('aberto', aberto); e.innerHTML = `<i></i>${frase}`; });
$(`[data-dia="${dia}"]`)?.classList.add('hoje');

/* ---------- entradas ---------- */
const ver = new IntersectionObserver((es) => es.forEach((e) => { if (e.isIntersecting) { e.target.classList.add('v'); ver.unobserve(e.target); } }), { rootMargin: '0px 0px -8% 0px' });
$$('.r').forEach((e) => ver.observe(e));

/* ---------- vídeos: só carregam perto da tela e só tocam quando aparecem ---------- */
const tocar = new IntersectionObserver((es) => es.forEach(({ target: v, isIntersecting: i }) => {
  if (!i) return v.pause();
  if (!v.src) v.src = v.dataset.src;
  v.play().catch(() => {});
}), { rootMargin: '120px' });
if (!calmo && !poupa) $$('video[data-src]').forEach((v) => tocar.observe(v));

/* ---------- a porta que sobe ---------- */
const sobe = $('.sobe');
if (sobe && !calmo) {
  // primeiro a porta sobe, depois a janela cresce até mostrar a fachada inteira
  const chapa = $('.chapa', sobe), janela = $('.janela', sobe), filme = $('video', janela); let na = false, ped = 0;
  const suave = (k) => { k = Math.max(0, Math.min(1, k)); return (k * k * (3 - 2 * k)).toFixed(4); };
  const q = () => {
    ped = 0; const r = sobe.getBoundingClientRect(), k = -r.top / (r.height - innerHeight), abriu = k > .3;
    chapa.style.setProperty('--s', suave((k - .08) / .36)); janela.style.setProperty('--e', suave((k - .42) / .24));
    if (abriu && !sobe.classList.contains('abriu') && filme.readyState) filme.currentTime = 0;
    sobe.classList.toggle('abriu', abriu);
  };
  new IntersectionObserver(([e]) => { na = e.isIntersecting; }).observe(sobe);
  addEventListener('scroll', () => { if (na && !ped) ped = requestAnimationFrame(q); }, { passive: true }); q();
} else sobe?.classList.add('abriu');

/* ---------- fotos passando abaixo da capa: andam sozinhas, dá para puxar e seguem ao soltar ---------- */
const ronda = $('.ronda');
if (ronda) {
  const jan = $('.ronda-janela', ronda), fita = $('.ronda-fita', ronda), ul = $('ul', fita);
  // as fotos só baixam depois da capa pronta
  const baixa = () => $$('img', ronda).forEach((i) => { i.srcset = i.dataset.srcset; i.src = i.dataset.src; });
  D.readyState === 'complete' ? baixa() : addEventListener('load', baixa, { once: true });
  if (!calmo) {
    let W = 1, x = 0, v = 0, ult = 0, ped = 0, vista = false, dedo = null;
    const auto = () => (innerWidth < 900 ? -34 : -46); // px por segundo
    const mede = () => { W = ul.offsetWidth || 1; while (fita.children.length * W < W + innerWidth) { const c = ul.cloneNode(true); c.setAttribute('aria-hidden', 'true'); $$('img', c).forEach((i) => { i.alt = ''; }); fita.append(c); } };
    const poe = () => { x = ((x % W) - W) % W; fita.style.transform = `translate3d(${x.toFixed(2)}px,0,0)`; };
    const passo = (t) => {
      const s = Math.min(.05, (t - ult) / 1000); ult = t;
      if (!dedo) { v += (auto() - v) * (1 - Math.exp(-s * 2.4)); x += v * s; poe(); }
      ped = vista ? requestAnimationFrame(passo) : 0;
    };
    v = auto(); mede(); addEventListener('resize', mede);
    new IntersectionObserver(([e]) => { vista = e.isIntersecting; if (vista && !ped) { ult = performance.now(); ped = requestAnimationFrame(passo); } }).observe(ronda);
    jan.addEventListener('pointerdown', (e) => { if (e.button || !e.isPrimary) return; dedo = { id: e.pointerId, x: e.clientX, t: e.timeStamp }; v = 0; if (e.pointerType === 'mouse') jan.setPointerCapture(e.pointerId); jan.classList.add('puxa'); });
    jan.addEventListener('pointermove', (e) => {
      if (!dedo || e.pointerId !== dedo.id) return;
      const dx = e.clientX - dedo.x, dt = Math.max(1, e.timeStamp - dedo.t); if (!dx) return;
      x += dx; v = v * .4 + (dx / dt) * 600; dedo.x = e.clientX; dedo.t = e.timeStamp; poe();
    });
    const solta = (e) => { if (!dedo || e.pointerId !== dedo.id) return; v = e.type === 'pointerup' && e.timeStamp - dedo.t < 90 ? Math.max(-2600, Math.min(2600, v)) : 0; dedo = null; jan.classList.remove('puxa'); };
    ['pointerup', 'pointercancel', 'lostpointercapture'].forEach((n) => jan.addEventListener(n, solta));
    jan.addEventListener('wheel', (e) => { if (Math.abs(e.deltaX) <= Math.abs(e.deltaY)) return; e.preventDefault(); x -= e.deltaX; v = 0; poe(); }, { passive: false });
    jan.addEventListener('keydown', (e) => { const k = { ArrowLeft: 900, ArrowRight: -900 }[e.key]; if (k) { e.preventDefault(); v = k; } });
  }
}

/* ---------- trilhos com setas ---------- */
$$('[data-setas]').forEach((s) => {
  const t = $(s.dataset.setas), [a, b] = $$('button', s);
  const anda = (d) => t.scrollBy({ left: d * (t.firstElementChild.offsetWidth + 18), behavior: calmo ? 'auto' : 'smooth' });
  a.onclick = () => anda(-1); b.onclick = () => anda(1);
  const est = () => { a.disabled = t.scrollLeft < 8; b.disabled = t.scrollLeft > t.scrollWidth - t.clientWidth - 8; };
  t.addEventListener('scroll', est, { passive: true }); est();
});

/* ---------- abas (serviços) ---------- */
$$('[role=tablist]').forEach((l) => {
  const bs = $$('[role=tab]', l);
  const abre = (b, foco) => { bs.forEach((x) => { const on = x === b; x.setAttribute('aria-selected', on); x.tabIndex = on ? 0 : -1; const pa = D.getElementById(x.getAttribute('aria-controls')); if (pa && !l.dataset.unico) pa.hidden = !on; }); b.scrollIntoView({ inline: 'center', block: 'nearest', behavior: 'auto' }); if (foco) b.focus(); l.dispatchEvent(new CustomEvent('aba', { detail: b })); };
  bs.forEach((b) => b.addEventListener('click', () => abre(b)));
  l.addEventListener('keydown', (e) => { const i = bs.indexOf(D.activeElement), n = e.key === 'ArrowRight' ? i + 1 : e.key === 'ArrowLeft' ? i - 1 : null; if (n !== null && i >= 0) { e.preventDefault(); abre(bs[(n + bs.length) % bs.length], true); } });
});

/* ---------- galeria: toque amplia a foto ---------- */
const gal = $$('[data-foto]');
if (gal.length && window.HTMLDialogElement) {
  let v, f, n = 0;
  const poe = (k) => { n = (k + gal.length) % gal.length; const o = $('img', gal[n]); f.src = o.srcset.split(', ').at(-1).split(' ')[0]; f.alt = o.alt; $('.visor-n', v).textContent = `${n + 1} de ${gal.length}`; };
  const abre = (k) => {
    if (!v) {
      v = D.createElement('dialog'); v.className = 'visor'; v.setAttribute('aria-label', 'Fotos da barbearia');
      v.innerHTML = '<img width="760" height="950" alt=""><div class="visor-pe"><button type="button" data-v="-1">Anterior</button><span class="visor-n" aria-live="polite"></span><button type="button" data-v="1">Próxima</button></div><button type="button" class="visor-x" aria-label="Fechar">×</button>';
      D.body.append(v); f = $('img', v);
      v.addEventListener('click', (e) => { const b = e.target.closest('button'); if (b?.dataset.v) poe(n + +b.dataset.v); else if (b || e.target === v) v.close(); });
      v.addEventListener('keydown', (e) => { if (e.key === 'ArrowRight') poe(n + 1); if (e.key === 'ArrowLeft') poe(n - 1); });
      v.addEventListener('close', () => { R.style.overflow = ''; gal[n].focus({ preventScroll: true }); });
      let x0 = 0; f.addEventListener('touchstart', (e) => { x0 = e.touches[0].clientX; }, { passive: true });
      f.addEventListener('touchend', (e) => { const d = e.changedTouches[0].clientX - x0; if (Math.abs(d) > 45) poe(n + (d < 0 ? 1 : -1)); });
    }
    poe(k); R.style.overflow = 'hidden'; v.showModal();
  };
  gal.forEach((b, k) => b.addEventListener('click', () => abre(k)));
}

/* ---------- 99: copia o endereço e abre o aplicativo ---------- */
$$('[data-99]').forEach((a) => a.addEventListener('click', () => {
  const av = $('[data-aviso-99]');
  navigator.clipboard?.writeText(a.dataset['99']).then(() => { if (av) av.textContent = 'Endereço copiado. No 99, cole no campo de destino.'; }).catch(() => {});
  const loja = encodeURIComponent('https://play.google.com/store/apps/details?id=com.taxis99');
  if (/Android/i.test(navigator.userAgent)) a.href = `intent://#Intent;scheme=taxis99;package=com.taxis99;S.browser_fallback_url=${loja};end`;
}));

/* ---------- agenda do Booksy dentro do site ---------- */
const W = 'https://booksy.com/widget-2024/index.html', OW = new URL(W).origin;
const uid = () => crypto.randomUUID ? crypto.randomUUID() : 'xxxxxxxx-xxxx-4xxx-8xxx-xxxxxxxxxxxx'.replace(/x/g, () => (Math.random() * 16 | 0).toString(16));
let ag, quadro, canal, prazo;
const montar = () => {
  ag = D.createElement('dialog'); ag.className = 'agenda'; ag.setAttribute('aria-label', 'Agenda online');
  ag.innerHTML = '<div class="agenda-in"><div class="agenda-cab"><b></b><button type="button" aria-label="Fechar agenda">×</button></div><div class="agenda-meio"><div class="agenda-esp"></div><iframe title="Agenda online da Fiaiz no Booksy" allow="payment"></iframe></div><div class="agenda-pe"><a target="_blank" rel="noopener">Abrir a agenda em outra aba</a></div></div>';
  D.body.append(ag); quadro = $('iframe', ag);
  $('button', ag).onclick = () => ag.close();
  ag.addEventListener('click', (e) => { if (e.target === ag) ag.close(); });
  ag.addEventListener('close', () => { quadro.src = 'about:blank'; canal = null; clearTimeout(prazo); R.style.overflow = ''; });
  addEventListener('message', (e) => {
    const m = e.data; if (e.origin !== OW || e.source !== quadro.contentWindow || m?.channel !== canal) return;
    const manda = (x) => quadro.contentWindow.postMessage({ ...x, channel: canal }, OW);
    if (m.type === 'handshake') manda({ id: '$1$', type: 'handshake-response' });
    else if (m.type === 'get' && m.name === 'identity') manda({ id: m.id, type: 'response', data: undefined });
    else if (m.type === 'emit') {
      if (m.name === 'ready') { $('.agenda-esp', ag).hidden = true; clearTimeout(prazo); }
      else if (m.name === 'close') ag.close();
      else if (m.name === 'goToUrl' && m.data?.url) { const u = new URL(m.data.url, OW); if (u.protocol === 'https:') open(u, '_blank', 'noopener'); }
    }
  });
};
const agendar = (id, nome, href) => {
  if (!ag) montar();
  canal = uid();
  $('.agenda-cab b', ag).textContent = nome || 'Agendar horário';
  $('.agenda-pe a', ag).href = href;
  const esp = $('.agenda-esp', ag); esp.hidden = false; esp.textContent = 'Abrindo a agenda';
  prazo = setTimeout(() => { esp.innerHTML = 'A agenda está demorando para abrir aqui.<br>Use o link logo abaixo.'; }, 12000);
  quadro.src = W + '?' + new URLSearchParams({ realm: 'marketplace', country: 'br', language: 'pt', fingerprint: uid(), channel: canal, id: cfg.booksy, variantId: id, ba_s: 'website' });
  R.style.overflow = 'hidden'; ag.showModal(); evento('agendar_servico', { servico: nome });
};
D.addEventListener('click', (e) => {
  const a = e.target.closest('a'); if (!a) return;
  if (a.dataset.vid && window.HTMLDialogElement && !e.ctrlKey && !e.metaKey) { e.preventDefault(); agendar(a.dataset.vid, a.dataset.nome, a.href); }
  else if (a.dataset.ev) evento(a.dataset.ev, { origem: a.dataset.de || location.pathname });
});

/* ---------- mapa: só quando chega perto ---------- */
const perto = (e, f, m = '500px') => e && new IntersectionObserver((es, io) => { if (es.some((x) => x.isIntersecting)) { io.disconnect(); f(); } }, { rootMargin: m }).observe(e);
const mp = $('[data-mapa]'); perto(mp, () => { const i = D.createElement('iframe'); i.src = mp.dataset.mapa; i.title = 'Mapa com a localização da Fiaiz Barbershop'; i.loading = 'lazy'; i.referrerPolicy = 'no-referrer-when-downgrade'; mp.prepend(i); });

/* ---------- Google Tag Manager depois da página pronta ---------- */
let gtm = false; const tag = () => { if (gtm || !cfg.gtm) return; gtm = true; evento('gtm.js', { 'gtm.start': Date.now() }); const s = D.createElement('script'); s.async = true; s.src = 'https://www.googletagmanager.com/gtm.js?id=' + cfg.gtm; D.head.append(s); };
if (!/^(localhost|127\.)/.test(location.hostname)) { ['pointerdown', 'keydown', 'scroll'].forEach((t) => addEventListener(t, tag, { once: true, passive: true })); addEventListener('load', () => setTimeout(tag, 5000)); }
})();
