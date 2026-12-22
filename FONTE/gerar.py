"""Monta todas as páginas do site.  Uso:  python FONTE/gerar.py"""
import json, re, hashlib, html
from datetime import date
from pathlib import Path
import dados as d
from conteudo import RONDA, FASES, COMPARA, GALERIA, DIFERENCIAIS, FAQ, PAGINAS, ETAPAS
from artigos import ARTIGOS

RAIZ = Path(__file__).resolve().parent.parent
T = json.loads((RAIZ / "FONTE/tamanhos.json").read_text(encoding="utf-8"))
V = hashlib.md5(b"".join((RAIZ / p).read_bytes() for p in ("CSS/estilo.css", "JS/site.js"))).hexdigest()[:8]
PUBLICADO = "2026-12-21"
HOJE = date.today().isoformat()
e = lambda s: html.escape(str(s), quote=True)
midia = lambda n: (RAIZ / "MIDIA" / n).exists()
j = lambda o: json.dumps(o, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")


def img(n, alt="", sizes="100vw", lazy=True, extra=""):
    t = T[n]; w, h = t[-1]
    ss = ", ".join(f"/MIDIA/{n}-{a}.webp {a}w" for a, _ in t)
    return f'<img src="/MIDIA/{n}-{t[0][0]}.webp" srcset="{ss}" sizes="{sizes}" width="{w}" height="{h}" alt="{e(alt)}"{" loading=lazy" if lazy else ""} decoding="async" {extra}>'


def ico(p, extra=""):
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" {extra}>{p}</svg>'


I_PIN = ico('<path d="M12 21s7-6.200 7-11.500A7 7 0 0 0 5 9.500C5 14.800 12 21 12 21z"/><circle cx="12" cy="9.500" r="2.500"/>')
I_ESQ, I_DIR = ico('<path d="M15 5l-7 7 7 7"/>'), ico('<path d="M9 5l7 7-7 7"/>')
EST = '<span class="est" role="img" aria-label="5 de 5 estrelas"></span>'
setas = lambda alvo, q: f'<div class="setas" data-setas="{alvo}"><button type="button" aria-label="{q} anterior">{I_ESQ}</button><button type="button" aria-label="Próximo: {q.lower()}">{I_DIR}</button></div>'


def bt(vid=None, txt="Agendar meu horário", cls="", de=""):
    if vid:
        return f'<a class="bt {cls}" href="{e(d.agendar(vid))}" target="_blank" rel="noopener" data-vid="{vid}" data-nome="{e(d.servico(vid)[1])}">{txt}</a>'
    return f'<a class="bt {cls}" href="{e(d.agendar())}" target="_blank" rel="noopener" data-ev="agendar_click" data-de="{de}">{txt}</a>'


def zap(txt, cls="bt bt-v", msg="Olá! Vim pelo site e tenho uma dúvida."):
    from urllib.parse import quote
    return f'<a class="{cls}" href="https://wa.me/{d.WHATS}?text={quote(msg)}" target="_blank" rel="noopener" data-ev="whatsapp">{txt}</a>'


# quanto o combo economiza (só entra quando a conta fecha com a tabela)
PARTES = {2941849: (2941760, 2941761), 3249708: (2941760, 3249712), 3443415: (2941760, 3443261), 3443412: (2941760, 3443260), 3493969: (2941760, 2942492)}
def separado(v):
    s = sum(d.servico(x)[2] for x in PARTES.get(v, ()))
    return s if s > d.servico(v)[2] else 0


def item(v):
    _, n, p, m, t = d.servico(v); s = separado(v)
    poupa = f'<br><span class="poupa">R$ {s - p} a menos que separado</span>' if s else ""
    return f'<div class="item"><h3>{n}</h3><p>{t}{poupa}</p><div class="preco">R$ {p}<small>{d.duracao(m)}</small></div>{bt(v, "Agendar")}</div>'


def placa():
    ks = list(d.SERVICOS)
    topo = "".join(f'<button type="button" role="tab" id="t-{k}" aria-controls="p-{k}" aria-selected="{"true" if i == 0 else "false"}" tabindex="{0 if i == 0 else -1}">{d.SERVICOS[k][0]}</button>' for i, k in enumerate(ks))
    corpo = "".join(f'<div class="placa-corpo" role="tabpanel" id="p-{k}" aria-labelledby="t-{k}"{"" if i == 0 else " hidden"}><p>{d.SERVICOS[k][1]}</p><div class="lista">{"".join(item(s[0]) for s in d.SERVICOS[k][2])}</div></div>' for i, k in enumerate(ks))
    return f'<div class="placa"><div class="placa-topo" role="tablist" aria-label="Tipos de serviço">{topo}</div>{corpo}</div>'


def faq(itens):
    return '<div class="faq">' + "".join(f"<details><summary>{q}</summary><div>{r}</div></details>" for q, r in itens) + "</div>"


def horas():
    o = []
    for i in (1, 2, 3, 4, 5, 6, 0):
        h = d.HORARIOS[i]
        o.append(f'<li data-dia="{i}"><span>{d.DIAS[i]}</span><span>{f"{h[0]}h às {h[1]}h" if h else "Fechado"}</span></li>')
    return '<ul class="hor">' + "".join(o) + "</ul>"


def mapa():
    return f'''<div class="onde"><div class="mapa" data-mapa="{e(d.MAPA)}"><div class="mapa-cartao"><img src="/MIDIA/logo-136.webp" width="136" height="136" alt="" loading="lazy"><div><b>{d.NOME}</b><span>{d.RUA}, {d.BAIRRO}</span><span>{d.GOOGLE_NOTA} no Google, {d.GOOGLE_QTD} avaliações</span></div></div></div>
<div class="ficha"><h3>{d.RUA}</h3><address>{d.BAIRRO}, {d.CIDADE}/SP, {d.CEP}<br>{d.REFERENCIA[0].upper() + d.REFERENCIA[1:]}</address><p class="agora" data-estado></p>{horas()}
<ul class="tem">{"".join(f"<li>{c}</li>" for c in d.COMODIDADES)}</ul>
<div class="acoes ir"><a class="bt" href="{e(d.ROTA_GOOGLE)}" target="_blank" rel="noopener" data-ev="rota">Rota no Google Maps</a><a class="bt bt-v" href="{e(d.UBER)}" target="_blank" rel="noopener" data-ev="uber">Ir de Uber</a><a class="bt bt-v" href="{e(d.APP_99)}" target="_blank" rel="noopener" data-ev="app99" data-99="{d.RUA}, {d.BAIRRO}, {d.CIDADE}">Ir de 99</a></div><p class="aviso" role="status" data-aviso-99></p></div></div>'''


NAV = [("/#digao", "O Digão"), ("/#trabalhos", "Trabalhos"), ("/historia", "História"), ("/servicos", "Serviços"), ("/blog", "Cuidados"), ("/#localizacao", "Como chegar")]
CFG = {"v": V, "gtm": d.GTM, "whats": d.WHATS, "perfil": d.BOOKSY, "booksy": d.BOOKSY_ID, "horarios": [d.HORARIOS[i] for i in range(7)],
       "servicos": {s[0]: [s[1], s[2], d.duracao(s[3])] + ([separado(s[0])] if separado(s[0]) else []) for c in d.SERVICOS.values() for s in c[2]}}

SEM = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]
NEGOCIO = {"@type": "HairSalon", "@id": d.SITE + "/#negocio", "name": d.NOME, "alternateName": "Digão Cortes", "url": d.SITE + "/", "telephone": "+55" + d.WHATS[2:], "image": d.SITE + "/MIDIA/capa-link.jpg", "logo": d.SITE + "/MIDIA/icone-512.png", "priceRange": "R$ 10 a R$ 200", "foundingDate": str(d.DESDE), "currenciesAccepted": "BRL",
           "founder": {"@type": "Person", "name": d.DONO, "alternateName": d.APELIDO, "jobTitle": "Barbeiro e fundador"},
           "address": {"@type": "PostalAddress", "streetAddress": f"{d.RUA}, {d.BAIRRO}", "addressLocality": d.CIDADE, "addressRegion": "SP", "postalCode": d.CEP, "addressCountry": "BR"},
           "geo": {"@type": "GeoCoordinates", "latitude": d.GEO[0], "longitude": d.GEO[1]}, "hasMap": d.GOOGLE_PERFIL, "areaServed": ["Pimentas", "Jardim Normandia", "Guarulhos"], "sameAs": [d.INSTAGRAM, d.BOOKSY, d.GOOGLE_PERFIL],
           "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": SEM[i], "opens": f"{h[0]:02d}:00", "closes": f"{h[1]:02d}:00"} for i, h in d.HORARIOS.items() if h],
           "potentialAction": {"@type": "ReserveAction", "target": d.agendar()}}
perguntas = lambda it: {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub("<.*?>", "", r)}} for q, r in it]}
migas = lambda *p: {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": d.SITE + u} for i, (n, u) in enumerate(p)]}
migalha = lambda *p: '<nav class="migalha" aria-label="Você está em">' + " / ".join(f'<a href="{u}">{n}</a>' if u else f"<span>{n}</span>" for n, u in p) + "</nav>"

PAGS = []


def pagina(arq, titulo, desc, corpo, ld=(), interna=True, pre="", barra=(None, "Agendar meu horário"), capa="/MIDIA/capa-link.jpg", tipo="website", indexa=True):
    url = "/" if arq == "index" else "/" + arq
    assert len(titulo) <= 66 and 70 <= len(desc) <= 165, (arq, len(titulo), len(desc))
    if indexa: PAGS.append(url)
    atual = lambda u: ' aria-current="page"' if u == url else ""
    nav = "".join(f'<a href="{u}"{atual(u)}>{n}</a>' for u, n in NAV)
    grafo = f'<script type="application/ld+json">{j({"@context": "https://schema.org", "@graph": [*ld]})}</script>' if ld else ""
    robos = f'<link rel="canonical" href="{d.SITE}{url}">' if indexa else '<meta name="robots" content="noindex">'
    h = f'''<!doctype html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{e(titulo)}</title><meta name="description" content="{e(desc)}">{robos}
<meta property="og:type" content="{tipo}"><meta property="og:site_name" content="{d.NOME}"><meta property="og:locale" content="pt_BR"><meta property="og:title" content="{e(titulo)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{d.SITE}{url}"><meta property="og:image" content="{d.SITE}{capa}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#080808"><link rel="icon" href="/favicon.ico" sizes="32x32"><link rel="icon" href="/MIDIA/icone-192.png" type="image/png" sizes="192x192"><link rel="apple-touch-icon" href="/MIDIA/apple-touch-icon.png"><link rel="manifest" href="/site.webmanifest">
<link rel="preload" href="/FONTES/alfa-slab-one.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="/FONTES/barlow-400.woff2" as="font" type="font/woff2" crossorigin>{pre}
<script>document.documentElement.classList.add("js")</script><link rel="stylesheet" href="/CSS/estilo.css?v={V}">{grafo}</head>
<body class="{"interna" if interna else "casa"}"><a class="pula" href="#conteudo">Pular para o conteúdo</a>
<header class="topo"><div class="dentro"><button class="hamb" type="button" aria-label="Abrir menu" aria-expanded="false" aria-controls="menu"><i></i></button><a class="marca" href="/" aria-label="{d.NOME}, página inicial"><img src="/MIDIA/logo-136.webp" width="136" height="136" alt="{d.NOME}"></a><nav class="nav" aria-label="Principal">{nav}</nav><span class="estado" data-estado></span>{bt(None, "Agendar", de="topo")}<a class="rota-topo" href="{e(d.ROTA_GOOGLE)}" target="_blank" rel="noopener" aria-label="Rota até a barbearia" data-ev="rota">{I_PIN}</a></div></header>
<div class="veu"></div><div class="lateral" id="menu" role="dialog" aria-modal="true" aria-label="Menu"><button class="fecha" type="button" aria-label="Fechar menu">×</button><nav>{"".join(f'<a href="{u}">{n}</a>' for u, n in [("/", "Início"), *NAV])}</nav>{bt(None, de="menu")}<p>{d.RUA}<br>{d.BAIRRO}, {d.CIDADE}</p><p class="agora" data-estado></p></div>
<main id="conteudo">{corpo}</main>
<footer class="rodape"><div class="dentro"><div class="rod-g"><div><img src="/MIDIA/logo-272.webp" width="272" height="272" alt="{d.NOME}" loading="lazy" style="width:136px"></div>
<div><h2>{d.NOME}</h2><address>{d.RUA}<br>{d.BAIRRO}, {d.CIDADE}/SP, {d.CEP}<br><a href="tel:+{d.WHATS}">{d.TELEFONE}</a><br><a href="{d.INSTAGRAM}" target="_blank" rel="noopener">@fiaiz.barbershop</a></address></div>
<div><h2>Serviços</h2><ul>{"".join(f'<li><a href="/{p["slug"]}">{p["nome"]}</a></li>' for p in PAGINAS)}</ul></div>
<div><h2>Barbearia</h2><ul><li><a href="/historia">Nossa história</a></li><li><a href="/servicos">Tabela de serviços</a></li><li><a href="/blog">Cuidados masculinos</a></li><li><a href="{e(d.GOOGLE_PERFIL)}" target="_blank" rel="noopener">Perfil no Google</a></li><li><a href="/privacidade">Privacidade</a></li></ul></div></div>
<div class="rod-fim"><span>{d.NOME}, desde {d.DESDE}</span><span>© {d.ANO}</span></div></div></footer>
<div class="barra">{bt(barra[0], barra[1], de="barra")}</div>
<script>window.FIAIZ={j(CFG)}</script><script src="/JS/site.js?v={V}" defer></script></body></html>'''
    (RAIZ / f"{arq}.html").write_text(re.sub(r">\n<", "><", re.sub(r"<!-- .*? -->\n", "", h)) + "\n", encoding="utf-8", newline="\n")


# ---------------------------------------------------------------- pedaços compartilhados
def antes_depois():
    lado = lambda n, ano, alt, txt: f'<figure>{img(n, alt, "(min-width:1240px) 600px, 50vw")}<figcaption><b>{ano}</b><span>{txt}</span></figcaption></figure>'
    return f'''<div class="dupla r">{lado("antes", d.DESDE, "Garagem da barbearia Digão Cortes em 2017, com toldo azul e porta de aço", "Digão Cortes: uma garagem, uma cadeira")}{lado("depois", d.ANO, "Fachada preta da Fiaiz Barbershop com placa e porta de vidro", "Fiaiz Barbershop: a mesma calçada")}</div>'''


def card(a, sizes="(min-width:1000px) 380px, 78vw"):
    return f'<a class="post r" href="/{a["slug"]}">{img(a["img"], a["alt"], sizes)}<small>{a["cat"]}, {tempo(a)} min de leitura</small><h3>{a["t"]}</h3><p>{a["res"]}</p></a>'


tempo = lambda a: max(2, round(len(re.sub("<.*?>", " ", a["corpo"]).split()) / 130))
art = lambda s: next(a for a in ARTIGOS if a["slug"] == s)
fecho = f'''<section class="fecho" data-sem-barra><picture><source media="(max-width:700px)" srcset="/MIDIA/rua-v-{T["rua-v"][0][0]}.webp"><img src="/MIDIA/rua-h-{T["rua-h"][-1][0]}.webp" width="{T["rua-h"][-1][0]}" height="{T["rua-h"][-1][1]}" alt="Fachada da Fiaiz Barbershop na Avenida do Contorno" loading="lazy" decoding="async"></picture><div class="dentro r"><h2>A próxima cadeira pode ser a sua</h2><p class="lead" style="color:#e6e6e6">Escolha o serviço, o dia e a hora. O preço aparece antes de confirmar.</p><div class="acoes">{bt(None, de="fecho")}{zap("Falar no WhatsApp")}</div></div></section>'''

def ronda(copia=False):
    larg = lambda n: "(min-width:900px) 620px, 440px" if n == "v1" else "(min-width:900px) 340px, 240px"
    return f'<ul{" aria-hidden=true" if copia else ""}>' + "".join(f'<li{" class=larga" if n == "v1" else ""}>{img(n, "" if copia else a, larg(n)).replace(" src=", " data-src=").replace(" srcset=", " data-srcset=")}</li>' for n, a in RONDA) + "</ul>"


video = lambda n, extra="": f'<video data-src="/MIDIA/{n}.mp4" poster="/MIDIA/{n}-poster.webp" muted loop playsinline preload="none" aria-hidden="true" tabindex="-1" {extra}></video>'

# ---------------------------------------------------------------- início
vozes = "".join(f'<article class="voz">{EST}<p>{e(t)}</p><footer><b>{e(n)}</b>Avaliação no Google</footer></article>' for n, t in d.AVALIACOES)
total = d.GOOGLE_QTD + d.BOOKSY_QTD
dgt = T["digao"]
NUMEROS = [(d.DESDE, "ano em que o Digão abriu a porta"), (d.GOOGLE_NOTA, "de nota no Google e no Booksy"), (total, "avaliações públicas de clientes"), (sum(len(c[2]) for c in d.SERVICOS.values()), "serviços com preço na agenda")]
inicio = f'''
<section class="hero"><div class="hero-fundo"><picture><source media="(max-width:899px)" srcset="/MIDIA/interior-m-{T["interior-m"][0][0]}.webp"><img src="/MIDIA/interior-h-{T["interior-h"][-1][0]}.webp" width="{T["interior-h"][-1][0]}" height="{T["interior-h"][-1][1]}" alt="" decoding="async"></picture></div>
<div class="hero-digao">{img("digao", "Rodrigo Fiaiz, o Digão, fundador da Fiaiz Barbershop", "(min-width:900px) 560px, 480px", False, "fetchpriority=high")}</div>
<div class="dentro hero-txt"><h1><span><i style="--n:0">A barbearia</i></span> <span><i style="--n:1"><b>de confiança</b></i></span> <span><i style="--n:2">dos Pimentas</i></span></h1>
<p class="lead">Corte, barba e cuidado masculino com o Digão e a equipe da Fiaiz. Hora marcada, preço na tela e nota {d.GOOGLE_NOTA} de quem já sentou na cadeira.</p>
<div class="acoes">{bt(None, de="hero")}<a class="bt bt-v bt-hist" href="#servicos">Ver serviços e preços</a></div>
<div class="notas"><a href="{e(d.GOOGLE_PERFIL)}" target="_blank" rel="noopener">{EST}{d.GOOGLE_NOTA} no Google, {d.GOOGLE_QTD} avaliações</a><a href="{e(d.BOOKSY)}" target="_blank" rel="noopener">{d.BOOKSY_NOTA} no Booksy, {d.BOOKSY_QTD} avaliações</a></div></div></section>
<div class="faixa" aria-hidden="true"></div>

<!-- 1. a barbearia -->
<section class="ronda" id="barbearia"><div class="dentro ronda-topo"><div><h2>Conheça a Fiaiz</h2><p class="lead">Barbearia de bairro no Jardim Normandia, na região dos Pimentas. Desde {d.DESDE} cuidando de cabelo, barba e pele.</p></div><button class="ronda-bt" type="button" aria-label="Pausar as fotos"><svg viewBox="0 0 24 24" aria-hidden="true"><path class="pa" d="M8 5v14M16 5v14"/><path class="to" d="M8 5l11 7-11 7z"/></svg></button></div><div class="ronda-janela"><div class="ronda-fita">{ronda()}{ronda(True)}</div></div><div class="dentro"><dl class="numeros r">{"".join(f"<div><dt>{t}</dt><dd>{n}</dd></div>" for n, t in NUMEROS)}</dl></div></section>
<!-- 2. quem é o dono -->
<section class="sec cal" id="digao"><div class="dentro"><div class="dono"><figure class="r dono-foto">{img("digao-frente", "Digão de preto, com as mãos no bolso, na frente da Fiaiz Barbershop", "(min-width:900px) 560px, 92vw")}</figure><div class="r"><h2>Quem é o Digão</h2><p class="lead">{d.DONO} abriu a barbearia em {d.DESDE} e continua atendendo na cadeira, do mesmo jeito: antes da máquina, vem a conversa.</p><p class="lead">Como você usa o cabelo, quanto tempo tem de manhã, o que não gostou no último corte. O resultado começa nessas respostas.</p><blockquote>Ouvir primeiro <em>cortar depois</em></blockquote><div class="acoes">{bt(2941760, "Agendar meu corte")}</div></div></div>
<div class="dono-fotos r">{"".join(f'<figure>{img(n, a, "(min-width:900px) 290px, 45vw")}</figure>' for n, a in (("digao-corte", "Digão cortando o cabelo de um cliente"), ("digao-maquina", "Digão fazendo a barba de um cliente"), ("digao-pente", "Digão conferindo o corte de um cliente"), ("digao-barba", "Digão alinhando a barba de um cliente deitado")))}</div></div></section>
<!-- 3. o trabalho -->
<section class="sec" id="trabalhos"><div class="dentro"><div class="cab r"><h2>Feito na nossa cadeira</h2><p class="lead">É aqui que a conversa vira corte. Clientes de verdade, fotografados no salão.</p></div><div class="galeria">{"".join(f'<button type="button" data-foto="{i}" aria-label="Ampliar foto: {a.lower()}">{img(n, a, "(min-width:900px) 300px, 46vw")}</button>' for i, (n, a) in enumerate(GALERIA))}</div></div></section>
<!-- 4. por que confiar -->
<section class="sec cal" id="diferenciais"><div class="dentro"><div class="cab r"><h2>Por que quem vem uma vez volta</h2></div><div class="dif">{"".join(f'<article class="r"><figure>{img(n, a, "(min-width:1000px) 280px, 44vw")}</figure><h3>{t}</h3><p>{x}</p></article>' for n, a, t, x in DIFERENCIAIS)}</div></div></section>
<!-- 5. quem já é cliente -->
<section class="sec graf" id="avaliacoes"><div class="dentro"><div class="nota r"><div class="nota-g">{d.GOOGLE_NOTA}</div><div class="nota-lado">{EST}<h2 style="font-size:clamp(28px,4.500vw,50px)">{total} avaliações públicas</h2><p>Quem volta também escreve. São {d.GOOGLE_QTD} no Google e {d.BOOKSY_QTD} no Booksy, as duas com nota 5,0. Conferido em dezembro de 2026.</p><div class="acoes" style="margin-top:4px"><a class="bt bt-b" href="{e(d.GOOGLE_PERFIL)}" target="_blank" rel="noopener" data-ev="google_perfil">Ler no Google</a><a class="bt bt-v" href="{e(d.GOOGLE_AVALIAR)}" target="_blank" rel="noopener" data-ev="google_avaliar">Deixar a minha</a></div></div></div></div>
<div class="vozes" id="vozes" tabindex="0" role="region" aria-label="O que os clientes escreveram">{vozes}</div><div class="dentro">{setas("#vozes", "Avaliação")}</div></section>
<!-- 6. antes e depois -->
<div class="faixa" aria-hidden="true"></div>
<section class="sobe" id="historia" aria-label="As fachadas da barbearia"><div class="sobe-palco"><div class="sobe-txt"><div class="t1"><h2>Esta foi a porta por anos</h2><p>A caveira pintada no aço avisava o bairro que aqui tem barbeiro.</p></div><div class="t2"><h2>A fachada mudou e a mão é a mesma</h2><p>Da garagem de 2017 à vitrine de hoje.</p></div></div><div class="predio">{img("porta-foto", "Antiga porta de aço da barbearia, com uma caveira de barbeiro grafitada", "(min-width:900px) 60vh, 100vw")}<div class="janela">{video("porta")}</div><div class="vao"><div class="chapa">{img("porta-foto", "", "(min-width:900px) 60vh, 120vw")}</div></div></div></div></section>
<div class="faixa" aria-hidden="true"></div>
<section class="sec cal"><div class="dentro"><div class="cab r"><h2>Antes e depois da barbearia</h2><p class="lead">De {d.DESDE} a {d.ANO}, o endereço é o mesmo. O resto mudou.</p></div>{antes_depois()}<p style="margin-top:30px"><a class="liga" href="/historia">Conhecer a história completa</a></p></div></section>
<!-- 7. agenda, serviços e preços -->
<section class="sec monte" id="agendar" data-sem-barra><div class="dentro"><div class="cab r"><h2>Monte seu atendimento</h2><p class="lead">Agora é a sua vez. Dois toques e você sabe o preço, o tempo e já cai na agenda certa.</p></div><div class="monte-cx" id="monte-cx" aria-live="polite"><noscript><p>{bt()}</p></noscript></div></div></section>
<section class="sec" id="servicos"><div class="dentro"><div class="cab r"><h2>Serviços e preços</h2><p class="lead">Prefere ver a tabela inteira? Escolha o serviço e a agenda abre direto nele, com os horários livres.</p></div>{placa()}<p style="margin-top:24px"><a class="liga" href="/servicos">Entender cada serviço</a></p></div></section>
<section class="sec cal"><div class="dentro"><div class="cab r"><h2>Antes de marcar</h2></div>{faq(FAQ)}</div></section>
<!-- 8. depois do corte -->
<section class="sec graf"><div class="dentro"><div class="cab r"><h2>Cuidados entre um corte e outro</h2><p class="lead">Cabelo, barba e pele: o que fazer em casa para o resultado durar.</p></div><div class="posts casa quatro">{"".join(card(art(s)) for s in ("como-lavar-o-cabelo-masculino", "como-cuidar-da-barba-em-casa", "rotina-de-pele-masculina", "cuidados-depois-das-luzes-e-da-tinta"))}</div><p style="margin-top:26px"><a class="liga" href="/blog">Ver todos os cuidados</a></p></div></section>
<!-- 9. bairro e endereço -->
<section class="sec cal bairro"><div class="dentro bairro-g"><div class="r"><h2>O bairro já sabe o caminho</h2><p class="lead">Nas avaliações, tem cliente contando que já vem há anos. Se você mora no Jardim Normandia, no Nova Cidade ou em qualquer canto dos Pimentas, está perto.</p><p><a class="liga" style="margin-top:14px" href="/barbearia-nos-pimentas">Barbearia nos Pimentas: como escolher</a></p></div><div class="bairro-v r">{video("bairro")}</div></div></section>
<section class="sec" id="localizacao"><div class="dentro"><div class="cab r"><h2>Como chegar</h2></div>{mapa()}</div></section>
{fecho}'''
pre = f'<link rel="preload" as="image" href="/MIDIA/digao-{dgt[0][0]}.webp" imagesrcset="{", ".join(f"/MIDIA/digao-{a}.webp {a}w" for a, _ in dgt)}" imagesizes="(min-width:900px) 560px, 480px" fetchpriority="high">'
pagina("index", "Barbearia nos Pimentas, Guarulhos | Fiaiz Barbershop", "Barbearia do Digão na região dos Pimentas, em Guarulhos. Corte, barba, pele e química com hora marcada e nota 5,0 no Google. Veja preços e agende online.",
       inicio, [NEGOCIO, {"@type": "WebSite", "@id": d.SITE + "/#site", "url": d.SITE + "/", "name": d.NOME, "inLanguage": "pt-BR"}, perguntas(FAQ)], interna=False, pre=pre)

# ---------------------------------------------------------------- história
marcos = "".join(f'<article class="marco r"><figure>{img(f[4], f[5], "(min-width:800px) 560px, 92vw")}</figure><div><span class="quando">{f[0]}</span><h2>{f[1]}</h2><p>{f[3]}</p></div></article>' for f in FASES)
pagina("historia", "Nossa história: de Digão Cortes a Fiaiz Barbershop", "De uma garagem com uma cadeira, em 2017, à Fiaiz Barbershop de 2027. Veja o antes e depois e a linha do tempo da barbearia do Digão, em Guarulhos.",
       f'''<section class="cap"><div class="dentro">{migalha(("Início", "/"), ("História", ""))}<h1>De Digão Cortes a Fiaiz Barbershop</h1><p class="lead">O nome na placa mudou. O endereço, o telefone e quem abriu a porta em {d.DESDE} são os mesmos.</p></div></section><div class="faixa" aria-hidden="true"></div>
<section class="sec"><div class="dentro">{antes_depois()}<dl class="compara r">{"".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in COMPARA[:4])}</dl></div></section>
<section class="sec cal"><div class="dentro vert">{marcos}</div></section>
<section class="sec"><div class="dentro dono"><div class="r"><blockquote>Ouvir primeiro <em>cortar depois</em></blockquote><p class="lead">A frase resume o atendimento do Digão. Hoje são {total} avaliações públicas somando Google e Booksy, com nota 5,0 nos dois.</p><div class="acoes">{bt(2941760, "Sentar na cadeira do Digão")}<a class="bt bt-v" href="/#avaliacoes">Ler as avaliações</a></div></div><div class="r">{img("digao-pente", "Digão conferindo o corte de um cliente", "(min-width:900px) 560px, 92vw", extra='style="border-radius:6px"')}</div></div></section>{fecho}''',
       [NEGOCIO, migas(("Início", "/"), ("História", "/historia"))])

# ---------------------------------------------------------------- serviços
cards = "".join(f'<a class="post r" href="/{p["slug"]}">{img(p["img"], p["alt"], "(min-width:1000px) 380px, 92vw")}<h3 style="margin-top:16px">{p["nome"]}</h3><p>{p["lead"]}</p></a>' for p in PAGINAS)
pagina("servicos", "Serviços e preços | Fiaiz Barbershop, Guarulhos", "Tabela completa da Fiaiz Barbershop: corte R$ 45, barboterapia R$ 45, corte com barboterapia R$ 75, luzes, progressiva e mais. Veja duração e agende.",
       f'''<section class="cap"><div class="dentro">{migalha(("Início", "/"), ("Serviços", ""))}<h1>Serviços e preços</h1><p class="lead">O que está aqui é o que está na agenda. Conferido em dezembro de 2026.</p></div></section><div class="faixa" aria-hidden="true"></div><section class="sec"><div class="dentro">{placa()}</div></section><section class="sec cal"><div class="dentro"><div class="cab"><h2>Entenda cada um</h2></div><div class="posts pares">{cards}</div></div></section>{fecho}''',
       [NEGOCIO, {"@type": "OfferCatalog", "name": "Serviços", "itemListElement": [{"@type": "Offer", "price": s[2], "priceCurrency": "BRL", "url": d.agendar(s[0]), "itemOffered": {"@type": "Service", "name": s[1], "description": s[4]}} for c in d.SERVICOS.values() for s in c[2]]}, migas(("Início", "/"), ("Serviços", "/servicos"))])

for p in PAGINAS:
    v0 = p["ids"][0]; s0 = d.servico(v0)
    passos, depois = ETAPAS[p["slug"]]
    como = f'<section class="sec cal"><div class="dentro"><div class="cab"><h2>Como costuma ser</h2></div><ol class="etapas">{"".join(f"<li><h3>{t}</h3><p>{x}</p></li>" for t, x in passos)}</ol></div></section>'
    pagina(p["slug"], p["titulo"], p["desc"], f'''<section class="cap"><div class="dentro cap-g"><div>{migalha(("Início", "/"), ("Serviços", "/servicos"), (p["nome"], ""))}<h1>{p["h1"]}</h1><p class="lead">{p["lead"]}</p><div class="acoes">{bt(v0, f"Agendar por R$ {s0[2]}")}</div></div>{img(p["img"], p["alt"], "(min-width:900px) 460px, 92vw", False, "fetchpriority=high")}</div></section><div class="faixa" aria-hidden="true"></div>
<section class="sec"><div class="dentro"><div class="cab"><h2>Preços</h2></div><div class="placa"><div class="placa-corpo"><div class="lista">{"".join(item(x) for x in p["ids"])}</div></div></div></div></section>
{como}
<section class="sec cal" style="padding-top:1px"><div class="dentro"><div class="texto">{"".join(f"<h2>{a}</h2><p>{b}</p>" for a, b in p["corpo"])}<h2>Depois de sair da cadeira</h2><ul>{"".join(f"<li>{x}</li>" for x in depois)}</ul></div><div class="cab" style="margin:64px 0 24px"><h2 style="font-size:clamp(28px,4vw,46px)">Dúvidas comuns</h2></div>{faq(p["faq"])}</div></section>
<section class="sec graf"><div class="dentro"><div class="cab"><h2>Leia também</h2></div><div class="posts casa quatro">{"".join(card(art(s)) for s in (p["posts"] + [x["slug"] for x in ARTIGOS if x["cat"] == art(p["posts"][0])["cat"] and x["slug"] not in p["posts"]])[:4])}</div></div></section>{fecho}''',
           [NEGOCIO, {"@type": "Service", "name": p["nome"], "description": p["desc"], "provider": {"@id": d.SITE + "/#negocio"}, "areaServed": "Guarulhos", "offers": [{"@type": "Offer", "name": d.servico(x)[1], "price": d.servico(x)[2], "priceCurrency": "BRL"} for x in p["ids"]]}, perguntas(p["faq"]), migas(("Início", "/"), ("Serviços", "/servicos"), (p["nome"], "/" + p["slug"]))], barra=(v0, "Agendar " + p["nome"].split(",")[0].lower() if len(p["nome"]) < 26 else "Agendar meu horário"))

# ---------------------------------------------------------------- blog
ORDEM = ["Cabelo", "Barba", "Pele", "Cor e química", "Corte", "Barbearia e bairro"]
cats = sorted(dict.fromkeys(a["cat"] for a in ARTIGOS), key=ORDEM.index)
grupos = "".join(f'<section class="sec {"cal" if i % 2 == 0 else "graf"}" id="{re.sub("[^a-z]+", "-", c.lower().replace("ç", "c").replace("í", "i"))}"><div class="dentro"><div class="cab"><h2>{c}</h2></div><div class="posts pares">{"".join(card(a) for a in ARTIGOS if a["cat"] == c)}</div></div></section>' for i, c in enumerate(cats))
pagina("blog", "Cuidados masculinos: cabelo, barba e pele | Blog Fiaiz", "Como lavar o cabelo, cuidar da barba, da pele e do cabelo com luzes ou química. Guias da Fiaiz Barbershop, na região dos Pimentas, em Guarulhos.",
       f'<section class="cap"><div class="dentro">{migalha(("Início", "/"), ("Blog", ""))}<h1>Cuidados masculinos</h1><p class="lead">Cabelo, barba, pele e química: o que fazer em casa para o trabalho da cadeira durar mais.</p></div></section><div class="faixa" aria-hidden="true"></div>{grupos}{fecho}',
       [NEGOCIO, {"@type": "Blog", "name": "Blog da Fiaiz Barbershop", "url": d.SITE + "/blog", "blogPost": [{"@type": "BlogPosting", "headline": a["t"], "url": f'{d.SITE}/{a["slug"]}'} for a in ARTIGOS]}, migas(("Início", "/"), ("Blog", "/blog"))])


def tabela(m):
    ls = "".join(f"<tr><td>{s[1]}</td><td>R$ {s[2]}</td><td>{d.duracao(s[3])}</td></tr>" for s in (d.servico(int(v)) for v in m[1].split(",")))
    return f'<table class="tab"><tr><th>Serviço</th><th>Preço</th><th>Tempo</th></tr>{ls}</table>'


for i, a in enumerate(ARTIGOS):
    corpo = re.sub(r"\{TABELA:([\d,]+)\}", tabela, a["corpo"]); s = d.servico(a["serv"])
    ids = []
    def com_id(m):
        k = f"p{len(ids) + 1}"; ids.append((k, m[1])); return f'<h2 id="{k}">{m[1]}</h2>'
    corpo = re.sub(r"<h2>(.*?)</h2>", com_id, corpo)
    rel = [x for x in ARTIGOS if x["cat"] == a["cat"] and x is not a] + [ARTIGOS[(i + k) % len(ARTIGOS)] for k in range(1, 9)]
    rel = list({x["slug"]: x for x in rel if x is not a}.values())[:4]
    pagina(a["slug"], a["tb"], a["d"], f'''<section class="cap"><div class="dentro">{migalha(("Início", "/"), ("Blog", "/blog"), (a["cat"], ""))}<h1 style="font-size:clamp(32px,5.600vw,64px);max-width:20ch">{a["t"]}</h1><p class="lead">{a["res"]}</p></div></section><div class="faixa" aria-hidden="true"></div>
<section class="sec cal" style="padding-top:clamp(36px,5vw,64px)"><div class="dentro art-g"><article>{img(a["img"], a["alt"], "(min-width:1000px) 780px, 92vw", False, 'class="artigo-capa"')}<p style="color:var(--tinta2);margin-bottom:24px">Equipe Fiaiz Barbershop, <time datetime="{PUBLICADO}">21 de dezembro de 2026</time>, {tempo(a)} min de leitura</p><div class="texto">{corpo}</div><div class="cab" style="margin:56px 0 20px"><h2 style="font-size:clamp(27px,3.500vw,40px)">Perguntas rápidas</h2></div>{faq(a["faq"])}</article>
<aside class="art-lado"><nav aria-label="Neste artigo" style="margin-bottom:26px"><h3>Neste artigo</h3><ul style="margin-top:8px">{"".join(f'<li><a href="#{k}" style="display:inline-block;padding:7px 0;text-decoration-color:#0003;text-underline-offset:4px">{t}</a></li>' for k, t in ids)}</ul></nav><div class="chamada"><h3>{s[1]}</h3><p>R$ {s[2]}, cerca de {d.duracao(s[3])}.</p>{bt(a["serv"], a["cta"])}</div></aside></div></section>
<section class="sec graf"><div class="dentro"><div class="cab"><h2>Continue lendo</h2></div><div class="posts casa quatro">{"".join(card(x) for x in rel)}</div></div></section>''',
           [NEGOCIO, {"@type": "BlogPosting", "headline": a["t"], "description": a["d"], "image": f'{d.SITE}/MIDIA/{a["img"]}-{T[a["img"]][-1][0]}.webp', "datePublished": PUBLICADO, "dateModified": PUBLICADO, "inLanguage": "pt-BR", "mainEntityOfPage": f'{d.SITE}/{a["slug"]}', "author": {"@type": "Organization", "name": d.NOME, "url": d.SITE + "/"}, "publisher": {"@id": d.SITE + "/#negocio"}}, perguntas(a["faq"]), migas(("Início", "/"), ("Blog", "/blog"), (a["t"], "/" + a["slug"]))], barra=(a["serv"], a["cta"]), tipo="article")

# ---------------------------------------------------------------- privacidade e 404
pagina("privacidade", "Privacidade | Fiaiz Barbershop", "Como o site da Fiaiz Barbershop trata seus dados: medição de acesso, agenda online pelo Booksy, WhatsApp e mapa do Google.",
       f'''<section class="cap"><div class="dentro">{migalha(("Início", "/"), ("Privacidade", ""))}<h1>Privacidade</h1></div></section><section class="sec cal"><div class="dentro texto"><p>Este site não tem cadastro e não guarda dados em banco próprio. Alguns serviços de fora entram em ação conforme o que você usa.</p><h2>Medição de acesso</h2><p>Usamos o Google Tag Manager para entender quantas pessoas visitam o site e quais botões usam. As ferramentas ligadas a ele podem gravar cookies no seu navegador. Você pode bloquear ou apagar cookies nas configurações.</p><h2>Agenda online</h2><p>O agendamento acontece no Booksy. Nome, telefone e demais dados que você informa ali seguem a política de privacidade do Booksy.</p><h2>WhatsApp e mapa</h2><p>Ao abrir o WhatsApp, a conversa segue as regras do aplicativo. O mapa é carregado do Google quando você chega à seção de localização.</p><h2>O que fica só no seu aparelho</h2><p>As respostas de "Monte seu atendimento" não são enviadas para a barbearia. O nome do serviço escolhido entra na medição de acesso, sem identificar você.</p><h2>Seus direitos</h2><p>Para perguntar sobre seus dados, fale com a barbearia pelo telefone {d.TELEFONE}.</p><p>Atualizado em 21 de dezembro de 2026.</p></div></section>''')
pagina("404", "Página não encontrada | Fiaiz Barbershop", "Esta página não existe mais. Volte ao início, veja os serviços ou agende seu horário na Fiaiz Barbershop.",
       f'<section class="cap" style="min-height:72svh;display:flex;align-items:center"><div class="dentro"><h1>Esse corte ficou torto</h1><p class="lead">A página que você procurou não existe ou mudou de endereço.</p><div class="acoes"><a class="bt" href="/">Voltar ao início</a><a class="bt bt-v" href="/servicos">Ver serviços</a></div></div></section>', indexa=False)

(RAIZ / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{d.SITE}{u}</loc><lastmod>{HOJE}</lastmod></url>\n" for u in PAGS) + "</urlset>\n", encoding="utf-8")
(RAIZ / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {d.SITE}/sitemap.xml\n", encoding="utf-8")
(RAIZ / "site.webmanifest").write_text(j({"name": d.NOME, "short_name": "Fiaiz", "start_url": "/", "display": "browser", "background_color": "#080808", "theme_color": "#080808", "icons": [{"src": f"/MIDIA/icone-{n}.png", "sizes": f"{n}x{n}", "type": "image/png"} for n in (192, 512)]}), encoding="utf-8")
print(len(PAGS), "páginas indexáveis, versão", V)
