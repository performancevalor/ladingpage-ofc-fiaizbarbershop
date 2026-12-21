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
if (!calmo && !poupa) $$('video[data-src]:not([data-clique])').forEach((v) => tocar.observe(v));
$$('.filme').forEach((b) => b.addEventListener('click', () => {
  const v = $('video', b);
  if (!v.src) { v.src = v.dataset.src; v.addEventListener('ended', () => b.classList.remove('toca')); }
  v.hidden = false;
  if (v.paused) { if (v.ended) v.currentTime = 0; v.play(); b.classList.add('toca'); evento('ver_transformacao'); } else { v.pause(); b.classList.remove('toca'); }
}));

/* ---------- antes e depois ---------- */
$$('.ba').forEach((ba) => {
  const faixa = $('input', ba), a1 = $('.a1', ba), a2 = $('.a2', ba);
  const por = (n) => { n = Math.max(0, Math.min(100, n)); ba.style.setProperty('--p', n + '%'); a1.style.opacity = n < 28 ? 0 : 1; a2.style.opacity = n > 72 ? 0 : 1; faixa.value = n; };
  let pega = false, mexeu = false;
  const de = (e) => { const r = ba.getBoundingClientRect(); por((e.clientX - r.left) / r.width * 100); };
  ba.addEventListener('pointerdown', (e) => { pega = mexeu = true; ba.setPointerCapture(e.pointerId); de(e); });
  ba.addEventListener('pointermove', (e) => { if (pega) de(e); });
  ['pointerup', 'pointercancel'].forEach((t) => ba.addEventListener(t, () => { if (pega) evento('antes_depois'); pega = false; }));
  faixa.addEventListener('input', () => { mexeu = true; por(+faixa.value); });
  por(50);
  if (calmo) return;
  new IntersectionObserver((es, io) => es.forEach((e) => {
    if (!e.isIntersecting) return; io.disconnect();
    const t0 = performance.now(), D1 = 2800;
    const q = (t) => { if (mexeu) return; const k = Math.min(1, (t - t0) / D1), s = k * k * (3 - 2 * k); por(50 + Math.sin(s * Math.PI * 2) * 40); if (k < 1) requestAnimationFrame(q); };
    requestAnimationFrame(q);
  }), { threshold: .55 }).observe(ba);
});

/* ---------- a porta que sobe ---------- */
const sobe = $('.sobe');
if (sobe && !calmo) {
  const chapa = $('.chapa', sobe); let na = false, ped = 0;
  const q = () => { ped = 0; const r = sobe.getBoundingClientRect(), k = Math.max(0, Math.min(1, (-r.top / (r.height - innerHeight) - .14) / .62)); chapa.style.setProperty('--s', (k * k * (3 - 2 * k)).toFixed(4)); sobe.classList.toggle('abriu', k > .42); };
  new IntersectionObserver(([e]) => { na = e.isIntersecting; }).observe(sobe);
  addEventListener('scroll', () => { if (na && !ped) ped = requestAnimationFrame(q); }, { passive: true }); q();
} else sobe?.classList.add('abriu');

/* ---------- trilhos com setas ---------- */
$$('[data-setas]').forEach((s) => {
  const t = $(s.dataset.setas), [a, b] = $$('button', s);
  const anda = (d) => t.scrollBy({ left: d * (t.firstElementChild.offsetWidth + 18), behavior: calmo ? 'auto' : 'smooth' });
  a.onclick = () => anda(-1); b.onclick = () => anda(1);
  const est = () => { a.disabled = t.scrollLeft < 8; b.disabled = t.scrollLeft > t.scrollWidth - t.clientWidth - 8; };
  t.addEventListener('scroll', est, { passive: true }); est();
});

/* ---------- abas (serviços) e filtro (galeria) ---------- */
$$('[role=tablist]').forEach((l) => {
  const bs = $$('[role=tab]', l);
  const abre = (b, foco) => { bs.forEach((x) => { const on = x === b; x.setAttribute('aria-selected', on); x.tabIndex = on ? 0 : -1; const pa = D.getElementById(x.getAttribute('aria-controls')); if (pa && !l.dataset.unico) pa.hidden = !on; }); b.scrollIntoView({ inline: 'center', block: 'nearest', behavior: 'auto' }); if (foco) b.focus(); l.dispatchEvent(new CustomEvent('aba', { detail: b })); };
  bs.forEach((b) => b.addEventListener('click', () => abre(b)));
  l.addEventListener('keydown', (e) => { const i = bs.indexOf(D.activeElement), n = e.key === 'ArrowRight' ? i + 1 : e.key === 'ArrowLeft' ? i - 1 : null; if (n !== null && i >= 0) { e.preventDefault(); abre(bs[(n + bs.length) % bs.length], true); } });
});
$$('.filtros').forEach((f) => f.addEventListener('click', (e) => {
  const b = e.target.closest('button'); if (!b) return;
  $$('button', f).forEach((x) => x.setAttribute('aria-pressed', x === b));
  const m = $(f.dataset.alvo); $$('figure', m).forEach((x) => { x.hidden = b.dataset.f !== '*' && x.dataset.t !== b.dataset.f; }); m.scrollTo({ left: 0 });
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

/* ---------- monte seu atendimento ---------- */
const cx = $('#monte-cx');
if (cx) {
  const S = cfg.servicos, wa = (t) => `https://wa.me/${cfg.whats}?text=${encodeURIComponent(t)}`;
  const A = {
    'Cabelo': ['Como você quer o corte?', [2941760, 'Corte completo'], [2941846, 'Corte com sobrancelha'], [3557882, 'Só as laterais', 'Para segurar o corte até a próxima visita'], [2941763, 'Só o pezinho', 'Nuca e costeletas'], [3353334, 'Finalizar os cachos']],
    'Barba': ['Que cuidado a sua barba pede?', [2941761, 'Barboterapia', 'Toalha quente, navalha e massagem'], [3249712, 'Barba básica', 'Aparo e contorno'], [3443260, 'Cavanhaque'], [3443261, 'Bigode']],
    'Cabelo e barba': ['E a barba, como fica?', [2941849, 'Com barboterapia', 'Toalha quente, navalha e massagem'], [3249708, 'Com barba básica', 'Aparo e contorno'], [3443412, 'Com cavanhaque'], [3443415, 'Com bigode']],
    'Cor': ['Qual resultado você quer?', [2941855, 'Luzes com corte'], [2941796, 'Só as luzes'], [2941794, 'Platinado, cabelo curto'], [3583042, 'Platinado, cabelo longo'], [2941787, 'Pigmentação', 'Preenche falhas e contorno']],
    'Alisar o fio': ['Qual tratamento?', [2941851, 'Alisamento com corte'], [3228216, 'Só o alisamento'], [3331376, 'Progressiva'], [3411564, 'Selagem, cabelo curto'], [3583053, 'Selagem, cabelo longo']],
    'Pele e acabamento': ['O que falta para fechar o visual?', [3493969, 'Higienização facial com corte'], [2942492, 'Só a higienização facial'], [3228219, 'Hidratação do cabelo'], [3411556, 'Cera no nariz e na orelha'], [2941762, 'Sobrancelha']],
  };
  const barras = (n) => `<div class="trilha" aria-hidden="true">${[1, 2, 3].map((i) => `<i class="${i <= n ? 'on' : ''}"></i>`).join('')}</div>`;
  const desenha = (h, foco = true) => { cx.innerHTML = `<div class="anima">${h}</div>`; if (foco) { const t = $('h3', cx); t.tabIndex = -1; t.focus({ preventScroll: true }); t.style.outline = 'none'; } };
  const p1 = (foco) => { desenha(barras(1) + '<h3>O que vamos cuidar hoje?</h3><div class="ops">' + Object.keys(A).map((k) => `<button type="button" data-g="${k}">${k}</button>`).join('') + `<button type="button" data-duvida>Ainda não sei<small>Mande sua dúvida para a barbearia</small></button></div>`, foco); };
  const p2 = (g) => { const [t, ...o] = A[g]; desenha(barras(2) + `<h3>${t}</h3><div class="ops">${o.map(([id, n, d]) => `<button type="button" data-id="${id}" data-g="${g}">${n}${d ? `<small>${d}</small>` : ''}</button>`).join('')}</div><button type="button" class="volta" data-p1>Voltar</button>`); };
  const p3 = (id, g) => { const [n, pr, du, sep] = S[id]; const href = `${cfg.perfil}?do=open-widget&variantId=${id}#ba_s=website`;
    desenha(barras(3) + `<h3>Seu atendimento</h3><p class="fim-n">${n}</p><p class="fim-d"><span>R$ ${pr}</span><span>${du}</span></p>${sep ? `<p>Separados, os dois sairiam por R$ ${sep}.</p>` : ''}<div class="acoes"><a class="bt" href="${href}" target="_blank" rel="noopener" data-vid="${id}" data-nome="${n}">Escolher dia e hora</a><a class="bt bt-v" style="color:#151515" target="_blank" rel="noopener" data-ev="whatsapp" href="${wa(`Olá! Montei meu atendimento pelo site: ${n}. Tenho uma dúvida antes de agendar.`)}">Tirar uma dúvida</a></div><button type="button" class="volta" data-g="${g}">Trocar a escolha</button>`); evento('montou_atendimento', { servico: n }); };
  cx.addEventListener('click', (e) => { const b = e.target.closest('button'); if (!b) return;
    if ('duvida' in b.dataset) { desenha('<h3>Conte o que você quer mudar</h3><p>Escreva para a barbearia com uma foto do corte que você gosta. Fica mais fácil indicar o serviço certo e o tempo de cadeira.</p><div class="acoes"><a class="bt" target="_blank" rel="noopener" data-ev="whatsapp" href="' + wa('Olá! Vim pelo site e quero ajuda para escolher o serviço. Posso mandar uma foto?') + '">Mandar foto no WhatsApp</a></div><button type="button" class="volta" data-p1>Voltar</button>'); return; }
    if ('p1' in b.dataset) return p1(); if (b.dataset.id) return p3(b.dataset.id, b.dataset.g); if (b.dataset.g) p2(b.dataset.g); });
  p1(false);
}

/* ---------- mapa e explicadores: só quando chegam perto ---------- */
const perto = (e, f, m = '500px') => e && new IntersectionObserver((es, io) => { if (es.some((x) => x.isIntersecting)) { io.disconnect(); f(); } }, { rootMargin: m }).observe(e);
const mp = $('[data-mapa]'); perto(mp, () => { const i = D.createElement('iframe'); i.src = mp.dataset.mapa; i.title = 'Mapa com a localização da Fiaiz Barbershop'; i.loading = 'lazy'; i.referrerPolicy = 'no-referrer-when-downgrade'; mp.prepend(i); });
perto($('[data-exp]'), () => { const s = D.createElement('script'); s.src = '/JS/explicadores.js?v=' + cfg.v; D.head.append(s); }, '700px');

/* ---------- Google Tag Manager depois da página pronta ---------- */
let gtm = false; const tag = () => { if (gtm || !cfg.gtm) return; gtm = true; evento('gtm.js', { 'gtm.start': Date.now() }); const s = D.createElement('script'); s.async = true; s.src = 'https://www.googletagmanager.com/gtm.js?id=' + cfg.gtm; D.head.append(s); };
if (!/^(localhost|127\.)/.test(location.hostname)) { ['pointerdown', 'keydown', 'scroll'].forEach((t) => addEventListener(t, tag, { once: true, passive: true })); addEventListener('load', () => setTimeout(tag, 5000)); }
})();
