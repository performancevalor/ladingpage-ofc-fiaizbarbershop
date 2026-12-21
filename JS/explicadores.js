(() => {
const D = document, cfg = window.FIAIZ, calmo = matchMedia('(prefers-reduced-motion:reduce)').matches;
const rnd = (s) => () => ((s = Math.imul(s ^ s >>> 15, 1 | s) + 0x6D2B79F5 | 0, ((s ^ s >>> 14) >>> 0) / 4294967296));
const bt = (id, t) => { const s = cfg.servicos[id]; return `<a class="bt" target="_blank" rel="noopener" data-vid="${id}" data-nome="${s[0]}" href="${cfg.perfil}?do=open-widget&variantId=${id}#ba_s=website">${t}</a>`; };
const legenda = (x, y, x2, y2, t, fim) => `<path class="fig-lin" d="M${x} ${y}L${x2} ${y2}"/><circle cx="${x}" cy="${y}" r="4" fill="#fff"/><text class="fig-txt" x="${x2 + (fim ? -8 : 8)}" y="${y2 + 5}" ${fim ? 'text-anchor="end"' : ''}>${t}</text>`;

/* molde comum: figura à esquerda, etapas e ficha à direita */
const molde = (cx, etapas, figura, rot, extra = '') => {
  cx.innerHTML = `<div class="exp-g"><div class="exp-fig"></div><div class="exp-ficha"><div class="passos" role="group" aria-label="${rot}">${etapas.map((e, i) => `<button type="button" aria-pressed="${!i}">${e.b || i + 1}</button>`).join('')}</div><div aria-live="polite" class="exp-tx"></div>${extra}</div></div>`;
  const fig = cx.querySelector('.exp-fig'), tx = cx.querySelector('.exp-tx'), bs = [...cx.querySelectorAll('.passos button')];
  const vai = (i) => { bs.forEach((b, k) => b.setAttribute('aria-pressed', k === i)); const e = etapas[i]; tx.innerHTML = `<div class="anima"><h3>${e.t}</h3><p>${e.p}</p>${e.id ? bt(e.id, e.c) : ''}</div>`; figura(fig, i, e); };
  bs.forEach((b, i) => b.onclick = () => vai(i)); vai(0);
};

/* ---------- 1. altura do fade, fio a fio ---------- */
const fade = (cx) => {
  const E = [
    { b: 'Social', t: 'Social', p: 'Sem degradê até a pele. As laterais ficam curtas por igual e o cabelo acompanha a linha natural. Cresce bem e pede menos retoque.', v: [630, 575, 0, 11] },
    { b: 'Taper', t: 'Taper fade', p: 'O degradê aparece só na costeleta e na nuca. É o mais discreto: limpa o contorno e mantém volume nas laterais.', v: [520, 450, 1, 13] },
    { b: 'Low', t: 'Low fade', p: 'Começa baixo, logo acima da orelha. Dá acabamento marcado sem tirar muito cabelo da lateral.', v: [462, 352, 0, 13] },
    { b: 'Mid', t: 'Mid fade', p: 'A transição passa no meio da lateral, perto da têmpora. É o meio-termo entre o discreto e o marcado.', v: [392, 268, 0, 13] },
    { b: 'High', t: 'High fade', p: 'Sobe até perto do topo e deixa a lateral quase toda na pele. O contraste é o maior de todos e o retoque vem mais cedo.', v: [306, 196, 0, 13] },
  ];
  const cv = D.createElement('canvas'); cv.width = 800; cv.height = 760; cv.setAttribute('role', 'img');
  const g = cv.getContext('2d'), R = rnd(77);
  const cabeca = new Path2D('M96 330C96 170 220 66 400 62C566 58 676 156 684 306C689 398 654 452 622 508C600 548 604 640 628 770L300 770C304 712 300 676 268 654C196 646 120 620 104 520Z');
  const couro = new Path2D('M150 236C168 130 268 66 400 62C566 58 676 156 684 306C689 398 654 452 626 500C612 536 610 566 612 592L520 590C512 540 470 520 452 470C446 400 420 352 372 352C346 352 334 380 332 452L296 456C294 410 284 372 262 344C236 318 176 296 150 236Z');
  const fios = [];
  while (fios.length < 15500) {
    const x = 148 + R() * 542, y = 58 + R() * 536; if (!g.isPointInPath(couro, x, y)) continue;
    const topo = Math.max(0, Math.min(1, (330 - y) / 210)), tras = (x - 200) / 480;
    const a = 1.62 - topo * (1.25 - tras * .75) + (R() - .5) * .42 + (tras > .8 ? -.1 : 0);
    fios.push([x, y, Math.cos(a), Math.sin(a), .55 + R() * .7, topo, R() * 4 | 0, R()]);
  }
  const COR = ['#0b0807', '#1a1210', '#2a1d18', '#46332a'];
  const des = ([y0, y1, taper, comp]) => {
    g.fillStyle = '#17110f'; g.fillRect(0, 0, 800, 760);
    const br = g.createRadialGradient(520, 260, 40, 520, 300, 520); br.addColorStop(0, '#4a1512'); br.addColorStop(1, '#17110f'); g.fillStyle = br; g.fillRect(0, 0, 800, 760);
    const pele = g.createLinearGradient(120, 0, 680, 0); pele.addColorStop(0, '#9a6243'); pele.addColorStop(.35, '#c58a63'); pele.addColorStop(.68, '#b87a55'); pele.addColorStop(1, '#6f4029');
    g.fillStyle = pele; g.fill(cabeca);
    g.save(); g.clip(cabeca);
    const sm = g.createRadialGradient(350, 640, 20, 420, 700, 260); sm.addColorStop(0, '#3a1c1099'); sm.addColorStop(1, '#3a1c1000'); g.fillStyle = sm; g.fillRect(0, 380, 800, 400);
    const tp = g.createLinearGradient(0, 60, 0, 330); tp.addColorStop(0, '#00000066'); tp.addColorStop(1, '#0000'); g.fillStyle = tp; g.fillRect(0, 0, 800, 330);
    g.restore();
    // cabelo: comprimento e densidade mudam com a altura
    const cam = Array.from({ length: 24 }, () => new Path2D());
    for (const [x, y, dx, dy, k, topo, c, z] of fios) {
      const corr = (x - 330) * .16; let t;
      if (taper) { const nuca = (x > 470 ? (y - 470) / 100 : 0), cost = (x < 345 ? (y - 372) / 70 : 0); t = 1 - Math.max(0, Math.min(1, Math.max(nuca, cost))); t = .55 * t + .45 * t * t; if (nuca <= 0 && cost <= 0) t = 1; }
      else t = Math.max(0, Math.min(1, (y0 + corr - y) / (y0 - y1)));
      if (t <= 0 || z > .15 + t * 1.1) continue;
      const L = (1.6 + t * t * comp * (1 + topo * 2.300)) * k, n = Math.min(5, t * 5.99 | 0), P = cam[n * 4 + c];
      P.moveTo(x, y); P.quadraticCurveTo(x + dx * L * .5 + dy * L * .12, y + dy * L * .5, x + dx * L, y + dy * L);
    }
    g.save(); g.lineCap = 'round';
    cam.forEach((P, i) => { const n = i / 4 | 0; g.globalAlpha = .28 + n * .14; g.lineWidth = .9 + n * .17; g.strokeStyle = COR[i % 4]; g.stroke(P); });
    g.restore();
    // brilho do topo
    g.save(); g.globalCompositeOperation = 'soft-light'; const bl = g.createRadialGradient(400, 120, 10, 400, 150, 210); bl.addColorStop(0, '#ffffff80'); bl.addColorStop(1, '#fff0'); g.fillStyle = bl; g.fillRect(180, 50, 460, 300); g.restore();
    // orelha
    g.save(); g.translate(394, 432); g.rotate(.1);
    const o = new Path2D('M-34 -46C-34 -92 6 -104 34 -84C62 -62 54 -14 38 18C28 40 22 66 0 72C-22 76 -30 50 -28 24C-26 2 -36 -16 -34 -46Z');
    g.shadowColor = '#2a120a'; g.shadowBlur = 16; g.shadowOffsetX = 8; const og = g.createLinearGradient(-34, -90, 50, 70); og.addColorStop(0, '#d49a72'); og.addColorStop(.6, '#bd7c57'); og.addColorStop(1, '#a5654a'); g.fillStyle = og; g.fill(o); g.shadowColor = 'transparent';
    g.lineCap = 'round'; g.strokeStyle = '#7d4830'; g.lineWidth = 6; g.globalAlpha = .75; g.stroke(new Path2D('M-20 -44C-18 -78 10 -86 28 -70C46 -50 38 -14 24 12')); g.lineWidth = 5; g.stroke(new Path2D('M-10 -30C0 -52 22 -42 16 -14C12 4 2 10 0 26'));
    g.globalAlpha = 1; g.fillStyle = '#5d3222'; g.beginPath(); g.ellipse(-9, 6, 9, 14, .2, 0, 7); g.fill(); g.strokeStyle = '#e9b893'; g.globalAlpha = .5; g.lineWidth = 2.500; g.stroke(new Path2D('M-28 -50C-26 -84 6 -96 30 -78')); g.restore();
    // o rosto some no escuro: o assunto é a lateral
    const so = g.createLinearGradient(90, 0, 300, 0); so.addColorStop(0, '#17110f'); so.addColorStop(.35, '#17110ff2'); so.addColorStop(1, '#17110f00'); g.fillStyle = so; g.fillRect(0, 0, 330, 760);
    const ba = g.createLinearGradient(0, 640, 0, 760); ba.addColorStop(0, '#17110f00'); ba.addColorStop(1, '#17110f'); g.fillStyle = ba; g.fillRect(0, 640, 800, 120);
    // linha de onde começa
    if (!taper && y0 < 600) { g.save(); g.strokeStyle = '#ff3b3b'; g.lineWidth = 3; g.setLineDash([10, 9]); g.beginPath(); g.moveTo(452, y0 + 20); g.lineTo(712, y0 + (712 - 330) * .16); g.stroke(); g.setLineDash([]); g.fillStyle = '#fff'; g.font = '700 23px "Barlow Condensed",sans-serif'; g.textAlign = 'right'; g.fillText('começa aqui', 786, y0 + (712 - 330) * .16 + 34); g.restore(); }
  };
  let atual = E[2].v.slice(), id = 0;
  molde(cx, E, (fig, i, e) => {
    if (!cv.isConnected) fig.append(cv); cv.setAttribute('aria-label', `Lateral da cabeça com ${e.t}`);
    const de = atual.slice(), t0 = performance.now(), eu = ++id;
    if (calmo || e.v[2] !== de[2]) { atual = e.v.slice(); return des(atual); }
    const q = (t) => { if (eu !== id) return; const k = Math.min(1, (t - t0) / 450), s = 1 - (1 - k) ** 3; atual = de.map((a, n) => a + (e.v[n] - a) * s); des(atual); if (k < 1) requestAnimationFrame(q); }; requestAnimationFrame(q);
  }, 'Altura do degradê', bt(2941760, 'Agendar meu corte'));
  cx.querySelectorAll('.passos button')[2].click();
};

/* ---------- pele em corte (barba e higienização) ---------- */
const X = [96, 208, 318, 432, 544];
const pele = ({ corte = 0, mole = 0, aberto = 0, sebo = 0, cima = '', brilho = 0 }) => {
  const R = rnd(9), sup = 236;
  let s = `<svg viewBox="0 0 640 560" role="img" aria-label="Corte ampliado da pele"><defs>
<linearGradient id="ar" x2="0" y2="1"><stop stop-color="#17110f"/><stop offset="1" stop-color="#3a1a15"/></linearGradient>
<linearGradient id="ep" x2="0" y2="1"><stop stop-color="#e9b08a"/><stop offset="1" stop-color="#cf8763"/></linearGradient>
<linearGradient id="de" x2="0" y2="1"><stop stop-color="#c26a55"/><stop offset="1" stop-color="#8f3f38"/></linearGradient>
<linearGradient id="fi"><stop stop-color="#0c0807"/><stop offset=".45" stop-color="#5a4034"/><stop offset="1" stop-color="#140d0a"/></linearGradient>
<linearGradient id="la" x2="0" y2="1"><stop stop-color="#f7f9fb"/><stop offset=".5" stop-color="#a9b2ba"/><stop offset="1" stop-color="#5c656d"/></linearGradient>
<radialGradient id="se"><stop stop-color="#fff0b8"/><stop offset="1" stop-color="#d9a441"/></radialGradient><radialGradient id="go" cx=".35" cy=".3"><stop stop-color="#fdf0cf"/><stop offset="1" stop-color="#e0a95f"/></radialGradient>
<filter id="bo"><feGaussianBlur stdDeviation="7"/></filter></defs><rect width="640" height="560" fill="url(#ar)"/>`;
  s += `<path d="M0 ${sup + 34}H640V470H0Z" fill="url(#de)"/>`;
  for (let i = 0; i < 46; i++) { const x = R() * 640, y = 300 + R() * 150; s += `<path d="M${x} ${y}q${14 + R() * 26} ${R() * 14 - 7} ${36 + R() * 34} ${R() * 10 - 5}" stroke="#f0a08a" stroke-opacity="${.1 + R() * .14}" stroke-width="${1 + R() * 2}" fill="none"/>`; }
  for (let i = 0; i < 26; i++) { const x = i * 26 - 8 + R() * 8, y = 486 + (i % 2) * 24, r = 19 + R() * 9; s += `<ellipse cx="${x}" cy="${y}" rx="${r}" ry="${r * .82}" fill="url(#go)" stroke="#b97a3c" stroke-opacity=".5"/>`; }
  s += `<rect y="520" width="640" height="40" fill="#e0a95f"/>`; for (let i = 0; i < 24; i++) s += `<ellipse cx="${i * 28}" cy="${530 + (i % 2) * 14}" rx="19" ry="16" fill="url(#go)" stroke="#b97a3c" stroke-opacity=".5"/>`;
  s += `<path d="M-10 452C90 436 130 462 236 446S420 440 650 456" stroke="#a81e24" stroke-width="7" fill="none" opacity=".8"/><path d="M-10 466C120 452 190 474 300 460S500 456 650 470" stroke="#3b4f8f" stroke-width="5" fill="none" opacity=".7"/>`;
  // epiderme ondulada com a abertura dos poros
  const w = 9 + aberto * 7; let d = `M0 ${sup + 6}`; X.forEach((x) => { d += `Q${x - 58} ${sup - 9} ${x - w - 5} ${sup + 2}Q${x - w} ${sup + 5} ${x - w + 2} ${sup + 32}L${x - 4} ${sup + 60}H${x + 4}L${x + w - 2} ${sup + 32}Q${x + w} ${sup + 5} ${x + w + 5} ${sup + 2}`; }); d += `Q610 ${sup - 9} 640 ${sup + 6}V${sup + 44}Q600 ${sup + 58} 560 ${sup + 46}T470 ${sup + 48}T380 ${sup + 46}T270 ${sup + 50}T160 ${sup + 46}T60 ${sup + 50}T0 ${sup + 44}Z`;
  X.forEach((x) => { s += `<path d="M${x - w} ${sup + 10}Q${x - 10} ${sup + 90} ${x - 15} ${sup + 176}Q${x} ${sup + 206} ${x + 15} ${sup + 176}Q${x + 10} ${sup + 90} ${x + w} ${sup + 10}Z" fill="#6d2a28"/><path d="M${x + 12} ${sup + 96}q30 -20 44 4q16 26 -10 34q-28 6 -36 -20Z" fill="url(#se)" opacity=".9"/>`; });
  s += `<path d="${d}" fill="url(#ep)"/><path d="${d}" fill="none" stroke="#ffdcc0" stroke-opacity=".5" stroke-width="1.5"/>`;
  if (sebo) X.forEach((x) => { s += `<path d="M${x - w + 1} ${sup + 1}Q${x} ${sup - 13} ${x + w - 1} ${sup + 1}L${x + 5} ${sup + 74}H${x - 5}Z" fill="url(#se)"/><ellipse cx="${x}" cy="${sup - 2}" rx="${w - 1}" ry="5" fill="#59432a"/>`; });
  X.forEach((x, i) => { const t = [-16, 13, -9, 17, -13][i], topo = corte && x < corte ? sup - 3 : 84 + (i * 37) % 48, inc = (topo < 200 ? t * (mole ? 2.600 : 1) : 0);
    s += `<path d="M${x - 5} ${sup + 176}Q${x - 6} ${sup + 60} ${x - 4.5} ${sup}Q${x - 4 + inc * .2} ${(sup + topo) / 2} ${x - 3 + inc} ${topo}${topo < 200 ? `L${x + 3.500 + inc} ${topo + 7}` : `L${x + 4} ${topo}`}Q${x + 5 + inc * .2} ${(sup + topo) / 2} ${x + 4.5} ${sup}Q${x + 6} ${sup + 60} ${x + 5} ${sup + 176}Z" fill="url(#fi)"/><ellipse cx="${x}" cy="${sup + 180}" rx="11" ry="13" fill="#3d1a17"/><ellipse cx="${x}" cy="${sup + 186}" rx="5" ry="6" fill="#d2604f"/>`; });
  if (brilho) s += `<path d="M0 ${sup - 3}Q80 ${sup - 13} 160 ${sup - 5}T320 ${sup - 5}T480 ${sup - 6}T640 ${sup - 4}" stroke="#fff" stroke-opacity=".75" stroke-width="5" fill="none"/>`;
  return s + cima + '</svg>';
};
const toalha = () => { let s = '<g><path d="M-10 -10H650V104Q600 132 548 110T440 116T330 110T216 118T104 108T-10 118Z" fill="#f4f1ec"/>'; const R = rnd(5); for (let i = 0; i < 230; i++) { const x = R() * 640, y = R() * 104; s += `<path d="M${x} ${y}q4 -6 8 0" stroke="${R() > .5 ? '#d5cfc5' : '#fff'}" stroke-width="2.500" fill="none"/>`; } s += '</g>'; for (let i = 0; i < 7; i++) s += `<path d="M${50 + i * 90} 216q-16 -18 0 -36t0 -36" stroke="#fff" stroke-width="7" stroke-linecap="round" fill="none" opacity=".5" filter="url(#bo)">${calmo ? '' : `<animateTransform attributeName="transform" type="translate" values="0 34;0 -8" dur="${2.200 + i % 3 * .4}s" repeatCount="indefinite"/><animate attributeName="opacity" values="0;.75;0" dur="${2.200 + i % 3 * .4}s" repeatCount="indefinite"/>`}</path>`; return s; };
const espuma = (y, h, n, cor = '#fff') => { const R = rnd(21); let s = `<path d="M-10 ${y + h}V${y}Q60 ${y - 16} 120 ${y}T260 ${y - 2}T400 ${y}T530 ${y - 3}T650 ${y}V${y + h}Z" fill="${cor}" opacity=".5"/>`; for (let i = 0; i < n; i++) { const r = 4 + R() * 13; s += `<circle cx="${R() * 640}" cy="${y + R() * h}" r="${r}" fill="#fff" fill-opacity=".5" stroke="#fff" stroke-opacity=".9"/>`; } return s; };
const barba = (cx) => molde(cx, [
  { t: 'Fio seco', p: 'Antes do cuidado, o fio da barba está rígido e a pele, fechada. Passar a lâmina assim é o que costuma puxar e irritar.' },
  { t: 'Toalha quente', p: 'O calor úmido amolece o fio e relaxa a pele. É a etapa que muda a sensação da navalha.' },
  { t: 'Aparo e navalha', p: 'Primeiro o volume e o desenho. Depois a navalha limpa o contorno rente, com a pele já preparada.' },
  { t: 'Massagem e balm', p: 'Massagem, balm e hidratante fecham o atendimento. A pele descansa e o fio fica macio.', id: 2941761, c: 'Agendar a barboterapia' },
], (f, i) => { f.innerHTML = [
  () => pele({ cima: legenda(94, 150, 150, 70, 'fio rígido') + legenda(432, 416, 500, 520, 'raiz do fio') + legenda(320, 250, 372, 190, 'pele fechada') }),
  () => pele({ mole: 1, aberto: 1, cima: toalha() + legenda(560, 80, 520, 160, 'toalha quente', 1) + legenda(318, 262, 374, 330, 'pele relaxada') }),
  () => pele({ mole: 1, aberto: 1, corte: 330, cima: `<g>${calmo ? '' : '<animateTransform attributeName="transform" type="translate" values="-26 0;10 0;-26 0" dur="4.5s" repeatCount="indefinite" calcMode="spline" keySplines=".4 0 .2 1;.4 0 .2 1" keyTimes="0;.6;1"/>'}<path d="M342 234L196 150L178 176L328 240Z" fill="url(#la)"/><path d="M342 234L328 240L178 176" stroke="#fff" stroke-width="2" fill="none"/><path d="M196 150L178 176L-60 58L-60 20Z" fill="#1c1412" stroke="#4b3831"/></g>` + legenda(262, 200, 330, 100, 'navalha rente à pele') + legenda(208, 234, 250, 330, 'fio cortado na base') }),
  () => pele({ corte: 700, brilho: 1, cima: `<path d="M-10 230Q80 206 160 222T330 218T500 220T650 222V238Q560 226 480 234T320 232T150 234T-10 240Z" fill="#fff6e2" opacity=".85"/>` + [140, 264, 376, 490].map((x, i) => `<circle cx="${x}" cy="270" r="6" fill="#fff6e2" opacity=".9">${calmo ? '' : `<animate attributeName="cy" values="236;330" dur="2.600s" begin="${i * .5}s" repeatCount="indefinite"/><animate attributeName="opacity" values="0;.9;0" dur="2.600s" begin="${i * .5}s" repeatCount="indefinite"/>`}</circle>`).join('') + legenda(300, 222, 350, 130, 'camada de balm') }),
][i](); }, 'Etapas da barboterapia');
const limpa = (cx) => molde(cx, [
  { t: 'Poro com oleosidade', p: 'A oleosidade se junta com pele morta e poeira na saída do poro. É daí que vêm o brilho e os pontos escuros.' },
  { t: 'Limpeza', p: 'O produto dissolve a gordura da superfície e solta a sujeira do dia.' },
  { t: 'Máscara', p: 'A máscara seca em contato com a pele e, ao sair, carrega o que ficou preso na superfície.' },
  { t: 'Pele limpa', p: 'Com o poro livre, a pele respira melhor e recebe o hidratante por igual. Protetor solar no dia seguinte ajuda a manter.', id: 2942492, c: 'Agendar a higienização' },
], (f, i) => { f.innerHTML = [
  () => pele({ sebo: 1, cima: legenda(318, 234, 372, 130, 'poro obstruído') + legenda(146, 352, 200, 430, 'glândula que produz óleo') }),
  () => pele({ sebo: 1, aberto: .5, cima: espuma(196, 46, 80) + legenda(420, 206, 470, 110, 'limpeza') }),
  () => pele({ sebo: 0, aberto: .7, cima: `<path d="M-10 214Q60 200 130 212T290 208T440 212T650 206V242Q600 236 552 250L544 268L534 246Q480 236 440 250L432 270L422 246Q370 236 326 250L318 270L308 246Q260 236 216 250L208 270L198 246Q150 236 104 250L96 268L86 246Q40 238 -10 244Z" fill="#141212"/><path d="M-10 215Q60 201 130 213T290 209T440 213T650 207" stroke="#6b6460" stroke-width="3" fill="none"/>` + legenda(500, 222, 540, 130, 'máscara', 1) + legenda(318, 262, 380, 340, 'entra no poro') }),
  () => pele({ brilho: 1, aberto: .2, cima: legenda(208, 244, 262, 330, 'poro livre') + legenda(420, 230, 460, 140, 'pele hidratada') }),
][i](); }, 'Etapas da higienização facial');

/* ---------- fio por dentro ---------- */
const fio = (cx) => {
  const desenho = ({ escama = 0, pig = 1, cor = '#2b1a12', cor2 = '#6b4530', filme = 0, agua = 0, onda = 0 }) => {
    const R = rnd(31); let s = `<svg viewBox="0 0 640 560" role="img" aria-label="Fio de cabelo ampliado, com um corte mostrando o interior"><defs><linearGradient id="cu" x2="0" y2="1"><stop stop-color="${cor}"/><stop offset=".32" stop-color="${cor2}"/><stop offset=".62" stop-color="${cor}"/><stop offset="1" stop-color="#0d0807"/></linearGradient><linearGradient id="co" x2="0" y2="1"><stop stop-color="#a8653c"/><stop offset=".5" stop-color="#e2a26c"/><stop offset="1" stop-color="#8a4c2b"/></linearGradient><linearGradient id="fl" x2="0" y2="1"><stop stop-color="#ffffff"/><stop offset=".5" stop-color="#cfe4f2"/><stop offset="1" stop-color="#7fa3ba"/></linearGradient><radialGradient id="ag" cx=".35" cy=".3"><stop stop-color="#fff"/><stop offset="1" stop-color="#5fa8dc"/></radialGradient><clipPath id="cc"><path d="M300 150H650V410H300Q340 346 306 286T300 150Z"/></clipPath></defs><rect width="640" height="560" fill="#17110f"/><g transform="rotate(${onda ? 0 : 0} 320 280)">`;
    if (filme) s += `<rect x="-20" y="136" width="680" height="288" rx="10" fill="url(#fl)" opacity=".38"/><path d="M-20 146H660" stroke="#fff" stroke-width="5" opacity=".75"/>`;
    s += `<rect x="-20" y="150" width="680" height="260" fill="url(#cu)"/>`;
    for (let c = 0; c < 9; c++) for (let l = 0; l < 6; l++) { const x = c * 40 - 24 + (l % 2) * 18, y = 150 + l * 44; if (x > 316) continue; const e = escama * 13; s += `<path d="M${x} ${y - 4}Q${x + 30} ${y - 6 - e} ${x + 46 + e * .4} ${y + 20 - e}Q${x + 34} ${y + 46} ${x} ${y + 48}Z" fill="url(#cu)" stroke="#ffffff" stroke-opacity="${.16 + escama * .2}" stroke-width="1.500"/><path d="M${x + 45 + e * .4} ${y + 20 - e}Q${x + 34} ${y + 46} ${x} ${y + 48}" stroke="#000" stroke-opacity=".55" stroke-width="3" fill="none"/>`; }
    s += `<g clip-path="url(#cc)"><rect x="290" y="150" width="380" height="260" fill="url(#co)"/>`;
    for (let i = 0; i < 17; i++) { const y = 158 + i * 15.500; s += `<path d="M280 ${y}C${360} ${y + (onda ? 13 : 2)} ${440} ${y - (onda ? 13 : 2)} ${520} ${y}S640 ${y + (onda ? 10 : 0)} 670 ${y}" stroke="#7b4023" stroke-opacity=".55" stroke-width="2.500" fill="none"/>`; }
    for (let i = 0; i < 120 * pig; i++) s += `<ellipse cx="${306 + R() * 336}" cy="${160 + R() * 240}" rx="${3 + R() * 3.500}" ry="${2 + R() * 2.500}" fill="#2a120a" opacity=".85"/>`;
    if (agua) for (let i = 0; i < 34; i++) { const x = 320 + R() * 310, y = 165 + R() * 230; s += `<circle cx="${x}" cy="${y}" r="${5 + R() * 7}" fill="url(#ag)" opacity=".9"/>`; }
    s += `<rect x="290" y="262" width="380" height="34" fill="#6d3a20" opacity=".55"/></g><path d="M300 150Q306 218 306 286T300 410" stroke="#ffd9b0" stroke-width="3" fill="none" opacity=".8"/></g>`;
    return s;
  };
  molde(cx, [
    { b: 'Natural', t: 'O fio natural', p: 'Por fora, escamas sobrepostas protegem o fio. Por dentro ficam as fibras e os grãos de pigmento que dão a cor.' },
    { b: 'Luzes', t: 'Luzes e platinado', p: 'O descolorante abre as escamas e clareia o pigmento de dentro. Quanto mais claro o resultado, mais tempo de processo e mais cuidado depois.', id: 2941796, c: 'Agendar as luzes' },
    { b: 'Progressiva', t: 'Alisamento e progressiva', p: 'O produto e o calor realinham as fibras, e o fio perde volume. O cabelo novo nasce com a textura de sempre, por isso existe retoque.', id: 3331376, c: 'Agendar a progressiva' },
    { b: 'Selagem', t: 'Selagem', p: 'Forma uma película por fora e assenta as escamas. Reduz o arrepiado e devolve brilho, sem prometer liso total.', id: 3411564, c: 'Agendar a selagem' },
    { b: 'Hidratação', t: 'Hidratação', p: 'Repõe a água que o fio perde com sol, banho quente e química. Rápida, cabe no mesmo horário do corte.', id: 3228219, c: 'Agendar a hidratação' },
  ], (f, i) => { f.innerHTML = [
    () => desenho({ onda: 1 }) + legenda(130, 190, 180, 90, 'escamas') + legenda(470, 200, 520, 90, 'pigmento') + legenda(480, 372, 430, 480, 'fibras', 1),
    () => desenho({ escama: 1, pig: .1, cor: '#a98350', cor2: '#f3dfae', onda: 1 }) + legenda(172, 170, 220, 80, 'escamas abertas') + legenda(500, 230, 540, 92, 'pouco pigmento', 1),
    () => desenho({ escama: .25 }) + legenda(480, 330, 430, 480, 'fibras alinhadas', 1),
    () => desenho({ filme: 1, onda: 1 }) + legenda(210, 146, 260, 70, 'película protetora'),
    () => desenho({ agua: 1, onda: 1 }) + legenda(470, 190, 500, 88, 'água dentro do fio', 1),
  ][i]() + '</svg>'; }, 'Tratamentos do fio');
};

/* ---------- quando voltar ---------- */
const volta = (cx) => {
  const T = [['Degradê na pele', 14, 21, 2941760], ['Taper ou low fade', 18, 25, 2941760], ['Corte social', 25, 35, 2941760], ['Barba desenhada', 10, 16, 3249712], ['Cabelo e barba', 15, 22, 3249708]];
  const hoje = new Date(); hoje.setHours(12, 0, 0, 0); const iso = (d) => `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`;
  let k = 0;
  cx.innerHTML = `<div class="exp-g"><div class="exp-fig"></div><div class="exp-ficha"><h3>Quando o corte pede retoque</h3><p>O cabelo cresce perto de 1 cm por mês. Num degradê rente, poucos milímetros já aparecem.</p><span class="campo">O que você usa?</span><div class="passos">${T.map((t, i) => `<button type="button" aria-pressed="${!i}">${t[0]}</button>`).join('')}</div><label class="campo" for="ultimo">Data do último corte</label><input type="date" id="ultimo" value="${iso(hoje)}" max="${iso(hoje)}"><div class="ret" aria-live="polite"></div><div class="lig"></div></div></div>`;
  const f = cx.querySelector('.exp-fig'), r = cx.querySelector('.ret'), i = cx.querySelector('input'), bs = [...cx.querySelectorAll('.passos button')];
  const dm = (d) => d.toLocaleDateString('pt-BR', { day: 'numeric', month: 'long' });
  const faz = () => {
    const [n, a, b, id] = T[k], [y, m, d] = (i.value || iso(hoje)).split('-').map(Number), de = new Date(y, m - 1, d + a, 12), ate = new Date(y, m - 1, d + b, 12), dias = Math.max(0, Math.round((hoje - new Date(y, m - 1, d, 12)) / 864e5));
    r.innerHTML = ate < hoje ? `Já passou do ponto<b>${dias} dias sem retoque</b>O melhor horário é o próximo livre.` : `Marque a volta entre<b>${dm(de)} e ${dm(ate)}</b>De ${a} a ${b} dias depois do último corte.`;
    cx.querySelector('.lig').innerHTML = bt(id, 'Garantir o próximo horário');
    const X0 = 60, W = 520, px = (z) => X0 + z / 40 * W, h = (z) => 400 - z / 40 * 230, R = rnd(4); let s = `<svg viewBox="0 0 640 560" role="img" aria-label="Linha do crescimento do cabelo em 40 dias"><rect width="640" height="560" fill="#17110f"/>`;
    for (let q = 0; q <= 40; q += 5) s += `<path d="M${px(q)} 120V430" stroke="#fff" stroke-opacity=".09"/><text x="${px(q)}" y="462" text-anchor="middle" class="fig-txt" style="opacity:.7">${q}</text>`;
    s += `<text x="320" y="498" text-anchor="middle" class="fig-txt" style="opacity:.7">dias depois do corte</text><rect x="${px(a)}" y="120" width="${px(b) - px(a)}" height="310" fill="#e60000" opacity=".34"/><text x="${(px(a) + px(b)) / 2}" y="104" text-anchor="middle" class="fig-txt" style="font-size:21px">hora de voltar</text>`;
    for (let q = 0; q < 40; q += .5) { const x = px(q) + R() * 4, al = 400 - h(q) + 8; s += `<path d="M${x} 430q${R() * 6 - 1} ${-al * .5} ${R() * 10 - 2} ${-al * (0.86 + R() * .2)}" stroke="${['#5a3d30', '#3a261d', '#7a5644'][R() * 3 | 0]}" stroke-width="3.400" stroke-linecap="round" fill="none"/>`; }
    s += `<path d="M40 430H600" stroke="#c58a63" stroke-width="7"/>`; const hj = Math.min(40, dias); s += `<path d="M${px(hj)} 140V430" stroke="#fff" stroke-width="3"/><circle cx="${px(hj)}" cy="140" r="8" fill="#fff"/><text class="fig-txt" x="${px(hj) + (hj > 30 ? -14 : 14)}" y="146" ${hj > 30 ? 'text-anchor="end"' : ''}>hoje</text></svg>`; f.innerHTML = s;
  };
  bs.forEach((b, n) => b.onclick = () => { k = n; bs.forEach((x) => x.setAttribute('aria-pressed', x === b)); faz(); }); i.oninput = faz; faz();
};

const M = { fade, barba, pele: limpa, fio, volta };
const monta = (c) => { M[c.dataset.exp](c); };
(D.fonts?.ready || Promise.resolve()).then(() => D.querySelectorAll('[data-exp]').forEach(monta));
D.querySelectorAll('[data-abas-exp]').forEach((l) => l.addEventListener('aba', (e) => { const c = D.getElementById('exp-casa'); c.dataset.exp = e.detail.dataset.k; monta(c); }));
})();
