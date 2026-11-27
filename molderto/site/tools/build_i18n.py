# -*- coding: utf-8 -*-
"""Páginas em inglês (/en/) e espanhol (/es/) + nomes 'es' e 'catn' no catalogo.json.
Rodar DEPOIS de build_catalog.py e build_pages.py:  python tools/build_i18n.py site"""
import json, os, sys, html, re
SITE = sys.argv[1]
TOOLS = os.path.dirname(os.path.abspath(__file__))
V = re.search(r"VERSAO: '([^']+)'", open(os.path.join(sys.argv[1], 'config.js'), encoding='utf-8').read()).group(1)  # versão vem do config.js
DOM = 'https://molderto.com'
cp = os.path.join(SITE, 'catalogo.json')
cat = json.load(open(cp, encoding='utf-8'))
N = json.load(open(os.path.join(TOOLS, 'i18n_nomes.json'), encoding='utf-8'))
for e in cat['estruturas']:
    if e['c'] in N['estruturas']: e['es'] = N['estruturas'][e['c']]
for m in cat['modelos']:
    if m['id'] in N['modelos']: m['es'] = N['modelos'][m['id']]
import importlib.util as _iu
_sp = _iu.spec_from_file_location('i18n_urls', os.path.join(TOOLS, 'i18n_urls.py')); U = _iu.module_from_spec(_sp); _sp.loader.exec_module(U)
for x in cat['estruturas'] + cat['modelos']:
    x['sen'] = U.url('en', x).rsplit('/', 1)[1]; x['ses'] = U.url('es', x).rsplit('/', 1)[1]
cat['catn'] = {c: N['categorias'].get(c, [c, c]) for c in cat['categorias']}
json.dump(cat, open(cp, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
sem_es = [m['id'] for m in cat['modelos'] if 'es' not in m] + [e['c'] for e in cat['estruturas'] if 'es' not in e]
NM, NE = len(cat['modelos']), len(cat['estruturas'])

# rotas equivalentes (pt, en, es)
ROTAS = [('/', '/en/', '/es/'), ('/catalogo', '/en/catalog', '/es/catalogo'), ('/sob-medida', '/en/custom', '/es/a-medida'),
         ('/precos', '/en/pricing', '/es/precios'), ('/assinar', '/en/subscribe', '/es/suscribirse'), ('/contato', '/en/contact', '/es/contacto'),
         ('/modelo', '/en/model', '/es/modelo')]
LI = {'en': 1, 'es': 2}
def rota(lang, pt): return next(r[LI[lang]] for r in ROTAS if r[0] == pt)

TX = {
 'en': dict(lang='en', skip='Skip to content', menu='Menu', home='Molderto – home',
            nav=[('/', 'Home'), ('/catalogo', 'Catalog'), ('/sob-medida', 'Custom'), ('/precos', 'Pricing'), ('/contato', 'Contact')], sub='Subscribe',
            foot='Packaging dielines with adjustable dimensions, ready for the print shop and the cutting plotter.', site='Site', help='Help',
            terms='Terms of use (Portuguese)', priv='Privacy (Portuguese)'),
 'es': dict(lang='es', skip='Saltar al contenido', menu='Menú', home='Molderto – inicio',
            nav=[('/', 'Inicio'), ('/catalogo', 'Catálogo'), ('/sob-medida', 'A medida'), ('/precos', 'Precios'), ('/contato', 'Contacto')], sub='Suscribirse',
            foot='Troqueles (dielines) de embalaje con medidas ajustables, listos para la imprenta y el plotter de corte.', site='Sitio', help='Ayuda',
            terms='Términos de uso (en portugués)', priv='Privacidad (en portugués)'),
}

def page(lang, ptpath, title, desc, body, scripts=(), active=None, canonical=True, trio=None):
    t = TX[lang]
    if trio: me = trio[LI[lang]]
    else: me = rota(lang, ptpath); trio = next(r for r in ROTAS if r[0] == ptpath)
    nav = ''.join('<a href="%s"%s>%s</a>' % (rota(lang, h), ' aria-current="page"' if h == active else '', n) for h, n in t['nav'])
    sw = '<span class="idiomas"><a href="%s" hreflang="pt-BR" lang="pt-BR">PT</a><a href="%s" hreflang="en"%s>EN</a><a href="%s" hreflang="es"%s>ES</a></span>' % (
        trio[0], trio[1], ' aria-current="true"' if lang == 'en' else '', trio[2], ' aria-current="true"' if lang == 'es' else '')
    alt = '' if not canonical else ''.join('<link rel="alternate" hreflang="%s" href="%s%s">' % (h, DOM, u) for h, u in (('pt-BR', trio[0]), ('en', trio[1]), ('es', trio[2]), ('x-default', trio[0])))
    sc = ''.join('<script src="%s?v=%s" defer></script>' % (s, V) for s in scripts)
    canon = ('<link rel="canonical" href="%s%s">' % (DOM, me)) if canonical else ''
    out = f'''<!doctype html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
{canon}{alt}
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:type" content="website">
<meta property="og:url" content="{DOM}{me}">
<meta property="og:image" content="{DOM}/img/og.png">
<meta name="theme-color" content="#F5F2EC">
<link rel="icon" href="/img/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;500;600;700;800;900&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/style.css?v={V}">
<script src="/config.js?v={V}"></script>
<script src="/assets/i18n.js?v={V}"></script>
</head>
<body>
<a class="skip" href="#conteudo">{t['skip']}</a>
<header class="topo"><div class="wrap">
<a class="logo" href="{rota(lang, '/')}" aria-label="{t['home']}"><span>MOLDER<b>TO</b></span><i></i></a>
<button class="burguer" type="button" aria-expanded="false" aria-controls="menu">{t['menu']}</button>
<nav class="menu" id="menu" aria-label="Main">{nav}{sw}<a class="cta" data-assinar href="{rota(lang, '/assinar')}">{t['sub']}</a></nav>
</div></header>
<main id="conteudo">
{body}
</main>
<footer class="rodape"><div class="wrap">
<div><a class="logo" href="{rota(lang, '/')}" style="font-size:18px"><span>MOLDER<b>TO</b></span><i></i></a>
<p style="margin-top:12px">{t['foot']}</p>
<p class="pequeno muted">© <span id="ano">2026</span> Molderto · molderto.com</p></div>
<div><strong>{t['site']}</strong><ul>{''.join('<li><a href="%s">%s</a></li>' % (rota(lang, h), n) for h, n in t['nav'][1:4])}<li><a href="{rota(lang, '/assinar')}">{t['sub']}</a></li><li><a href="/" lang="pt-BR">Português</a> · <a href="{'/es/' if lang == 'en' else '/en/'}">{'Español' if lang == 'en' else 'English'}</a></li></ul></div>
<div><strong>{t['help']}</strong><ul><li><a href="{rota(lang, '/contato')}">{t['nav'][4][1]}</a></li><li><a data-email href="mailto:contato@molderto.com">contato@molderto.com</a></li><li><a href="/termos">{t['terms']}</a></li><li><a href="/privacidade">{t['priv']}</a></li></ul></div>
</div></footer>
<script src="/assets/site.js?v={V}" defer></script>{sc}
</body>
</html>
'''
    path = os.path.join(SITE, me.strip('/') + ('/index.html' if me.endswith('/') else '.html'))
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, 'w', encoding='utf-8').write(out)

rep = {}
for e in cat['estruturas']: rep.setdefault(e['c'] if False else e['cat'], e['c'])
cnt = {}
for m in cat['modelos']: cnt[m['cat']] = cnt.get(m['cat'], 0) + 1
def cats_html(lang):
    i = 0 if lang == 'en' else 1
    return ''.join('<a class="cat" href="%s?cat=%s"><img src="/mockups/%s.webp" alt="" loading="lazy" width="600" height="600"><strong>%s</strong><span>%d %s</span></a>'
                   % (rota(lang, '/catalogo'), html.escape(c), rep[c], html.escape(cat['catn'][c][i]), cnt.get(c, 0), 'models' if lang == 'en' else 'modelos') for c in cat['categorias'])

C = {
'en': dict(
 home_t='Molderto – packaging dielines ready to cut',
 home_d='Pick a box style, type your dimensions and download the dieline in SVG and PDF, 1:1 scale, with cut, crease and glue on separate layers. %d packaging models.' % NM,
 etq='Launch · %d models' % NM, h1='Your box dieline, at the right size, in seconds.',
 hsub='Pick a model, type length, width and height in millimetres and download the cutting file in SVG or PDF, 1:1 scale, ready for the print shop or the cutting plotter.',
 ver='See the catalog', testar='Try it now', gratis="Free to view, adjust and download with a watermark (for proofs and evaluation). No sign-up.",
 hero_alt='Example of a flat box dieline with a 1-2-3 bottom: cut lines in red, dashed crease lines in blue and glue flap in green',
 corte='Cut', vinco='Crease (fold)', cola='Glue',
 como='How it works', p1='Pick a model', p1t='Tuck end boxes, mailers, corrugated cartons, paper bags, drawers, trays, displays and more: %d structures and %d ready-made models.' % (NE, NM),
 p2='Type the dimensions', p2t='Inside length, width and height in mm, material thickness and options (window, lock, handle…). The dieline is redrawn instantly.',
 p3='Download and cut', p3t='SVG and PDF at 1:1 scale with separate cut, crease and glue layers, the safe area for artwork and the minimum sheet size.',
 cats='Categories', feito='Made for people who make packaging',
 feitot='Print shops, custom stationery studios, shops and designers. Every dieline comes from a tested generator: the outline closes, creases sit on the panel edges and the assembly is checked virtually before it enters the catalog.',
 comecar='Start with the catalog', pedir='Request a custom dieline',
 novo='New: simple 3D preview – watch the box fold on each model page. Coming soon: artwork applied on the dieline. Panel labels inside the files are in Portuguese for now.',
 precos='Simple pricing', moeda='Prices in Brazilian reais (BRL).',
 cat_t='Packaging dieline catalog – Molderto', cat_d='Catalog with %d box and packaging dielines: tuck end, mailer, corrugated, bags, drawers, trays, displays. Adjustable dimensions.' % NM,
 cat_h='Catalog', cat_sub='%d ready-made models with real product sizes, or %d structures to use with any size.' % (NM, NE),
 aba1='Ready-made models', aba2='Structures (any size)', busca='Search: lipstick, pizza, mailer, bag, 200x150…', buscal='Search the catalog', mais='Show more',
 naoachou='Can\'t find it? <a href="/en/custom">Request a custom dieline</a>.'),
'es': dict(
 home_t='Molderto – troqueles de embalaje listos para cortar',
 home_d='Elija el modelo, escriba las medidas y descargue el troquel de la caja en SVG y PDF, escala 1:1, con corte, hendido y pegado separados. %d modelos de embalaje.' % NM,
 etq='Lanzamiento · %d modelos' % NM, h1='El troquel de su caja, a la medida justa, en segundos.',
 hsub='Elija un modelo, escriba largo, ancho y alto en milímetros y descargue el archivo de corte en SVG o PDF, escala 1:1, listo para la imprenta o el plotter.',
 ver='Ver el catálogo', testar='Probar ahora', gratis='Gratis para ver, ajustar y descargar con marca de agua (para pruebas y evaluación). Sin registro.',
 hero_alt='Ejemplo de troquel desplegado de caja con fondo 1-2-3: líneas de corte en rojo, hendidos punteados en azul y solapa de pegado en verde',
 corte='Corte', vinco='Hendido (doblez)', cola='Pegado',
 como='Cómo funciona', p1='Elija el modelo', p1t='Cajas de tapa a presión, cajas mailer, cartón corrugado, bolsas, cajones, bandejas, exhibidores y más: %d estructuras y %d modelos listos.' % (NE, NM),
 p2='Escriba las medidas', p2t='Largo, ancho y alto internos en mm, espesor del material y variantes (ventana, traba, asa…). El troquel se redibuja al instante.',
 p3='Descargue y corte', p3t='SVG y PDF en escala 1:1 con capas separadas de corte, hendido y pegado, área segura para el arte y el tamaño mínimo de hoja.',
 cats='Categorías', feito='Hecho para quien produce embalajes',
 feitot='Imprentas, talleres de papelería personalizada, tiendas y diseñadores. Cada troquel sale de un generador probado: el contorno cierra, los hendidos quedan en el borde de los paneles y el armado se verifica virtualmente antes de entrar al catálogo.',
 comecar='Empezar por el catálogo', pedir='Pedir un troquel a medida',
 novo='Nuevo: vista previa 3D simple – vea la caja doblándose en la página de cada modelo. Próximamente: arte aplicado en el troquel. Por ahora, los nombres de los paneles dentro del archivo están en portugués.',
 precos='Precios simples', moeda='Precios en reales brasileños (BRL).',
 cat_t='Catálogo de troqueles de embalaje – Molderto', cat_d='Catálogo con %d troqueles de cajas y embalajes: tapa a presión, mailer, cartón corrugado, bolsas, cajones, bandejas, exhibidores. Medidas ajustables.' % NM,
 cat_h='Catálogo', cat_sub='%d modelos listos con medidas de productos reales, o %d estructuras para usar con cualquier medida.' % (NM, NE),
 aba1='Modelos listos', aba2='Estructuras (medida libre)', busca='Buscar: labial, pizza, mailer, bolsa, 200x150…', buscal='Buscar en el catálogo', mais='Mostrar más',
 naoachou='¿No lo encontró? <a href="/es/a-medida">Pida un troquel a medida</a>.'),
}
PL = {
 'en': [('Free', 'R$ 0', 'To try it out.', ['All catalog models', 'Any size and option', 'Dieline drawn instantly in your browser', 'SVG and PDF with watermark', 'No sign-up'], 'Use for free', '/catalogo', 'btn-sec'),
        ('Subscriber', 'R$ 29.90 <small>/month</small>', 'For production.', ['Everything in Free', 'SVG and PDF without watermark', 'Commercial use of the files', 'Custom dieline for R$ 5.00', 'Cancel anytime'], 'Subscribe', '/assinar', 'btn-pri'),
        ('Custom', 'R$ 14.99 <small>one-off</small>', "When the catalog doesn't have it.", ['We draw your dieline', 'Up to 3 size variations', 'Subscribers pay R$ 5.00', 'Private model (not in the catalog): R$ 49.90'], 'Request custom', '/sob-medida', 'btn-sec')],
 'es': [('Gratis', 'R$ 0', 'Para conocer y probar.', ['Todos los modelos del catálogo', 'Cualquier medida y variante', 'Troquel dibujado al instante en el navegador', 'SVG y PDF con marca de agua', 'Sin registro'], 'Usar gratis', '/catalogo', 'btn-sec'),
        ('Suscriptor', 'R$ 29,90 <small>/mes</small>', 'Para producir.', ['Todo lo del plan gratis', 'SVG y PDF sin marca de agua', 'Uso comercial de los archivos', 'Troquel a medida por R$ 5,00', 'Cancele cuando quiera'], 'Suscribirse', '/assinar', 'btn-pri'),
        ('A medida', 'R$ 14,99 <small>suelto</small>', 'Cuando el catálogo no lo tiene.', ['Dibujamos su troquel', 'Hasta 3 variantes de medida', 'Suscriptores pagan R$ 5,00', 'Modelo privado (fuera del catálogo): R$ 49,90'], 'Pedir a medida', '/sob-medida', 'btn-sec')],
}
def planos(lang):
    return '<div class="planos">' + ''.join('<div class="plano%s"><h3>%s</h3><div class="preco">%s</div><p class="muted">%s</p><ul>%s</ul><a class="btn %s"%s href="%s">%s</a></div>' % (
        ' dest' if cls == 'btn-pri' else '', n, p, s, ''.join('<li>%s</li>' % i for i in it), cls, ' data-assinar' if r == '/assinar' else '', rota(lang, r), b) for n, p, s, it, b, r, cls in PL[lang]) + '</div>'

for lang in ('en', 'es'):
    c = C[lang]
    page(lang, '/', c['home_t'], c['home_d'], f'''
<section class="hero"><div class="wrap grade">
<div>
<span class="etiqueta">{c['etq']}</span>
<h1>{c['h1']}</h1>
<p class="sub">{c['hsub']}</p>
<div class="btns"><a class="btn btn-pri" href="{rota(lang, '/catalogo')}">{c['ver']}</a><a class="btn btn-sec" href="{rota(lang, '/modelo')}?id=MD-0001">{c['testar']}</a></div>
<p class="pequeno muted" style="margin-top:14px">{c['gratis']}</p>
</div>
<div class="hero-faca"><img src="/img/hero.svg" alt="{c['hero_alt']}" width="600" height="560">
<div class="leg"><span><i class="c"></i>{c['corte']}</span><span><i class="v"></i>{c['vinco']}</span><span><i class="g"></i>{c['cola']}</span></div></div>
</div></section>
<section style="padding-top:20px"><div class="wrap">
<h2>{c['como']}</h2>
<div class="passos">
<div class="passo"><h3>{c['p1']}</h3><p class="muted">{c['p1t']}</p></div>
<div class="passo"><h3>{c['p2']}</h3><p class="muted">{c['p2t']}</p></div>
<div class="passo"><h3>{c['p3']}</h3><p class="muted">{c['p3t']}</p></div>
</div></div></section>
<section style="padding-top:10px"><div class="wrap">
<h2>{c['cats']}</h2>
<div class="cats">{cats_html(lang)}</div>
</div></section>
<section class="faixa"><div class="wrap">
<h2>{c['feito']}</h2>
<p class="sub">{c['feitot']}</p>
<div class="btns" style="margin-top:20px"><a class="btn btn-pri" href="{rota(lang, '/catalogo')}">{c['comecar']}</a><a class="btn btn-sec" href="{rota(lang, '/sob-medida')}">{c['pedir']}</a></div>
<p class="pequeno" style="margin-top:18px;color:#C9CCD3">{c['novo']}</p>
</div></section>
<section><div class="wrap">
<h2>{c['precos']}</h2>
{planos(lang)}
<p class="muted pequeno" style="margin-top:12px">{c['moeda']}</p>
</div></section>
''', active='/')
    page(lang, '/catalogo', c['cat_t'], c['cat_d'], f'''
<section style="padding-top:28px"><div class="wrap">
<h1>{c['cat_h']}</h1>
<p class="sub">{c['cat_sub']}</p>
<div class="busca" style="margin-top:18px">
<div class="abas" role="tablist"><button role="tab" data-aba="modelos" aria-selected="true">{c['aba1']}</button><button role="tab" data-aba="estruturas" aria-selected="false">{c['aba2']}</button></div>
<input id="busca" type="search" placeholder="{c['busca']}" aria-label="{c['buscal']}">
</div>
<div class="filtros" id="filtros" aria-label="{c['cats']}"></div>
<div class="contagem" id="contagem" aria-live="polite"></div>
<div class="grade-cards" id="grade"></div>
<div style="text-align:center;margin-top:22px"><button class="btn btn-sec" id="mais" hidden>{c['mais']}</button></div>
<p class="muted pequeno" style="margin-top:28px">{c['naoachou']}</p>
</div></section>
''', scripts=('/assets/catalogo.js',), active='/catalogo')

# ---------- página do modelo: mesmo corpo do português, textos trocados
src = open(os.path.join(TOOLS, 'build_pages.py'), encoding='utf-8').read()
MB = src.split("MODELO_BODY = '''")[1].split("'''")[0]
MT = {
 'en': [('href="/catalogo">Catálogo</a>', 'href="/en/catalog">Catalog</a>'), ('<a id="m-cat" href="/catalogo">', '<a id="m-cat" href="/en/catalog">'), ('Carregando…', 'Loading…'),
        ('<i class="c"></i>Corte', '<i class="c"></i>Cut'), ('<i class="v"></i>Vinco', '<i class="v"></i>Crease'), ('<i class="g"></i>Cola', '<i class="g"></i>Glue'),
        ('aria-label="Tipo de vista"', 'aria-label="View"'), ('>Faca</button>', '>Dieline</button>'), ('Prévia 3D da caixa dobrada', '3D preview of the folded box'),
        ('>Dobrar</label>', '>Fold</label>'), ('Arraste para girar</span>', 'Drag to rotate</span>'), ('Prévia simplificada, sem espessura', 'Simplified preview, no thickness'),
        ('aria-label="Aproximar"', 'aria-label="Zoom in"'), ('aria-label="Afastar"', 'aria-label="Zoom out"'), ('aria-label="Ver tudo"', 'aria-label="Fit"'),
        ('Medida inválida – veja o aviso', 'Invalid size – see the message'), ('Preparando o gerador…', 'Preparing the generator…'), ('>Medidas internas</h3>', '>Inside dimensions</h3>'),
        ('Espessura do material (mm)', 'Material thickness (mm)'), ('>Desenhar faca</button>', '>Draw dieline</button>'), ('>Baixar PDF</button>', '>Download PDF</button>'),
        ('>Baixar SVG</button>', '>Download SVG</button>'), ("Grátis, com marca d\'água “molderto.com – versão gratuita”, para prova e avaliação. A marca fica numa camada própria (“Marca”), separada do corte e do vinco.", 'Free, with the watermark “molderto.com – versão gratuita” (free version), for proofs and evaluation. The watermark sits on its own layer (“Marca”), separate from cut and crease.'),
        ('href="/assinar"', 'href="/en/subscribe"'), ("Assinar R$ 29,90/mês – baixar sem marca d'água", 'Subscribe R$ 29.90/month – download without watermark'), ('<h3>Detalhes</h3>', '<h3>Details</h3>'),
        ('<dt>Material sugerido</dt>', '<dt>Suggested material</dt>'), ('Escala 1:1 (1 unidade = 1 mm). Imprima ou corte em 100%. Confira a medida com uma prova antes da produção.', 'Scale 1:1 (1 unit = 1 mm). Print or cut at 100%. Check the size with a proof before production. Panel labels inside the file are in Portuguese.'),
        ('<h3>Montagem</h3>', '<h3>Assembly</h3>'), ('Precisa de outra estrutura? <a href="/sob-medida">Peça sob medida</a>.', 'Need another structure? <a href="/en/custom">Request a custom dieline</a>.'),
        ('href="#form-medidas" id="bc-med">Medidas</a>', 'href="#form-medidas" id="bc-med">Size</a>')],
 'es': [('href="/catalogo">Catálogo</a>', 'href="/es/catalogo">Catálogo</a>'), ('<a id="m-cat" href="/catalogo">', '<a id="m-cat" href="/es/catalogo">'), ('Carregando…', 'Cargando…'),
        ('<i class="c"></i>Corte', '<i class="c"></i>Corte'), ('<i class="v"></i>Vinco', '<i class="v"></i>Hendido'), ('<i class="g"></i>Cola', '<i class="g"></i>Pegado'),
        ('aria-label="Tipo de vista"', 'aria-label="Vista"'), ('>Faca</button>', '>Troquel</button>'), ('Prévia 3D da caixa dobrada', 'Vista previa 3D de la caja doblada'),
        ('>Dobrar</label>', '>Doblar</label>'), ('Arraste para girar</span>', 'Arrastre para girar</span>'), ('Prévia simplificada, sem espessura', 'Vista previa simplificada, sin espesor'),
        ('aria-label="Aproximar"', 'aria-label="Acercar"'), ('aria-label="Afastar"', 'aria-label="Alejar"'), ('aria-label="Ver tudo"', 'aria-label="Ver todo"'),
        ('Medida inválida – veja o aviso', 'Medida inválida – vea el aviso'), ('Preparando o gerador…', 'Preparando el generador…'), ('>Medidas internas</h3>', '>Medidas internas</h3>'),
        ('Espessura do material (mm)', 'Espesor del material (mm)'), ('>Desenhar faca</button>', '>Dibujar troquel</button>'), ('>Baixar PDF</button>', '>Descargar PDF</button>'),
        ('>Baixar SVG</button>', '>Descargar SVG</button>'), ("Grátis, com marca d\'água “molderto.com – versão gratuita”, para prova e avaliação. A marca fica numa camada própria (“Marca”), separada do corte e do vinco.", 'Gratis, con la marca de agua “molderto.com – versão gratuita” (versión gratuita), para pruebas y evaluación. La marca está en una capa propia (“Marca”), separada del corte y del hendido.'),
        ('href="/assinar"', 'href="/es/suscribirse"'), ("Assinar R$ 29,90/mês – baixar sem marca d'água", 'Suscribirse R$ 29,90/mes – descargar sin marca de agua'), ('<h3>Detalhes</h3>', '<h3>Detalles</h3>'),
        ('<dt>Material sugerido</dt>', '<dt>Material sugerido</dt>'), ('Escala 1:1 (1 unidade = 1 mm). Imprima ou corte em 100%. Confira a medida com uma prova antes da produção.', 'Escala 1:1 (1 unidad = 1 mm). Imprima o corte al 100%. Verifique la medida con una prueba antes de producir. Los nombres de los paneles en el archivo están en portugués.'),
        ('<h3>Montagem</h3>', '<h3>Armado</h3>'), ('Precisa de outra estrutura? <a href="/sob-medida">Peça sob medida</a>.', '¿Necesita otra estructura? <a href="/es/a-medida">Pida un troquel a medida</a>.'),
        ('href="#form-medidas" id="bc-med">Medidas</a>', 'href="#form-medidas" id="bc-med">Medidas</a>')],
}
for lang in ('en', 'es'):
    b = MB
    for a, z in MT[lang]:
        assert a in b, (lang, a); b = b.replace(a, z)
    page(lang, '/modelo', 'Packaging dieline – Molderto' if lang == 'en' else 'Troquel de embalaje – Molderto',
         'Packaging dieline with adjustable dimensions. Download SVG and PDF, 1:1 scale.' if lang == 'en' else 'Troquel de embalaje con medidas ajustables. Descargue SVG y PDF, escala 1:1.',
         b, scripts=('/assets/previa3d.js', '/assets/modelo.js'), active='/catalogo', canonical=False)

# ---------- preços, assinar, sob medida, contato
FAQ = {
 'en': [('Are the dimensions inside or outside?', 'Inside: the usable space in the box. The generator adds the material thickness at the creases.'),
        ('Do the files work with any print shop or plotter?', 'Yes. SVG and PDF come out at 1:1 scale with cut (solid red) and crease (dashed blue) on separate layers. Always make a proof before producing in quantity.'),
        ('Is there a 3D preview and an artwork editor?', 'A simple 3D preview already exists: on the model page, tap “3D” to watch the box fold (no material thickness, just to check the shape). The artwork editor is still in development.'),
        ('Which languages?', 'The site is in Portuguese, English and Spanish. Panel names and assembly steps inside the files are still in Portuguese.')],
 'es': [('¿Las medidas son internas o externas?', 'Internas: el espacio útil dentro de la caja. El generador suma el espesor del material en los hendidos.'),
        ('¿Los archivos sirven para cualquier imprenta o plotter?', 'Sí. El SVG y el PDF salen en escala 1:1 con corte (rojo continuo) y hendido (azul punteado) en capas separadas. Haga siempre una prueba antes de producir en cantidad.'),
        ('¿Hay vista previa 3D y editor de arte?', 'La vista previa 3D simple ya existe: en la página del modelo, toque “3D” para ver la caja doblándose (sin espesor, solo para verificar la forma). El editor de arte todavía está en desarrollo.'),
        ('¿En qué idiomas?', 'El sitio está en portugués, inglés y español. Los nombres de los paneles y los pasos de armado dentro de los archivos siguen en portugués.')],
}
P = {
 'en': dict(pt='Pricing – Molderto', pd='Molderto free with watermark, R$ 29.90/month subscription without watermark, custom dielines from R$ 5.00.', ph='Pricing',
            ps='Use it for free to view and adjust any model. Subscribe to download clean files for production. Prices in Brazilian reais (BRL).',
            aviso='<strong>Launch:</strong> online payment is being activated. Until then, anyone who wants to subscribe can join the <a href="/en/subscribe">founding subscribers list</a> and gets the payment link by e-mail as soon as it is ready.', faq='Frequently asked questions',
            st='Subscribe – Molderto', sd='Molderto subscription R$ 29.90/month: download dielines without watermark. Join the founding subscribers list.', se='Launch', sh='Molderto subscription',
            ss="R$ 29.90 per month to download every dieline without watermark, in SVG and PDF, and request custom dielines for R$ 5.00.",
            sa='Online payment is being activated in the coming days. Join the founding subscribers list: you get the payment link by e-mail as soon as it is ready, before everyone else.',
            nome='Your name', email='Your e-mail', uso='What will you use it for? (optional)', usoph='print shop, custom stationery, shop, design…', sbtn='Join the list by e-mail',
            snota='Opens your e-mail app with the message ready for', sok='Done! If your e-mail app did not open, send a message to <a data-email href="mailto:contato@molderto.com">contato@molderto.com</a> with the subject “Founding subscribers list”.',
            assunto='Founding subscribers list – Molderto (EN)', corpo="Hi! I want to join the Molderto founding subscribers list (R$ 29.90/month).\\n\\nName: ' + n + '\\nE-mail: ' + m + (u ? '\\nUse: ' + u : '') + '\\n",
            ct='Contact – Molderto', cd='Contact Molderto: contato@molderto.com.', ch='Contact', cs='Questions, model suggestions, problems with a file or print-shop partnerships: write to us (English, Spanish or Portuguese).',
            cp='If it is about a specific model, send the code (e.g. MD-0001) and the dimensions you used. To request a new structure, use the <a href="/en/custom">Custom</a> page.', cr='We answer on business days (Brazil time).'),
 'es': dict(pt='Precios – Molderto', pd='Molderto gratis con marca de agua, suscripción de R$ 29,90/mes sin marca de agua y troqueles a medida desde R$ 5,00.', ph='Precios',
            ps='Úselo gratis para ver y ajustar cualquier modelo. Suscríbase para descargar los archivos limpios y usarlos en producción. Precios en reales brasileños (BRL).',
            aviso='<strong>Lanzamiento:</strong> el pago en línea se está activando. Mientras tanto, quien quiera suscribirse entra en la <a href="/es/suscribirse">lista de suscriptores fundadores</a> y recibe el enlace de pago por e-mail en cuanto esté listo.', faq='Preguntas frecuentes',
            st='Suscribirse – Molderto', sd='Suscripción Molderto R$ 29,90/mes: descargue los troqueles sin marca de agua. Entre en la lista de suscriptores fundadores.', se='Lanzamiento', sh='Suscripción Molderto',
            ss='R$ 29,90 por mes para descargar todos los troqueles sin marca de agua, en SVG y PDF, y pedir troqueles a medida por R$ 5,00.',
            sa='El pago en línea se está activando en estos días. Entre en la lista de suscriptores fundadores: recibe el enlace de pago por e-mail en cuanto esté listo, antes que nadie.',
            nome='Su nombre', email='Su e-mail', uso='¿Para qué lo usará? (opcional)', usoph='imprenta, papelería personalizada, tienda, diseño…', sbtn='Entrar en la lista por e-mail',
            snota='Abre su aplicación de e-mail con el mensaje listo para', sok='¡Listo! Si su e-mail no se abrió, envíe un mensaje a <a data-email href="mailto:contato@molderto.com">contato@molderto.com</a> con el asunto “Lista de suscriptores fundadores”.',
            assunto='Lista de suscriptores fundadores – Molderto (ES)', corpo="¡Hola! Quiero entrar en la lista de suscriptores fundadores de Molderto (R$ 29,90/mes).\\n\\nNombre: ' + n + '\\nE-mail: ' + m + (u ? '\\nUso: ' + u : '') + '\\n",
            ct='Contacto – Molderto', cd='Contacto Molderto: contato@molderto.com.', ch='Contacto', cs='Dudas, sugerencias de modelos, problemas con algún archivo o alianzas con imprentas: escríbanos (español, inglés o portugués).',
            cp='Si es sobre un modelo específico, envíe el código (ej.: MD-0001) y las medidas que usó. Para pedir una estructura nueva, use la página <a href="/es/a-medida">A medida</a>.', cr='Respondemos en días hábiles (hora de Brasil).'),
}
for lang in ('en', 'es'):
    p = P[lang]
    faq = ''.join('<h3>%s</h3><p>%s</p>' % (q, a) for q, a in FAQ[lang])
    page(lang, '/precos', p['pt'], p['pd'], f'''
<section style="padding-top:32px"><div class="wrap">
<h1>{p['ph']}</h1>
<p class="sub">{p['ps']}</p>
<div class="aviso" style="margin-top:20px;max-width:760px">{p['aviso']}</div>
<div style="margin-top:22px">{planos(lang)}</div>
<div class="texto" style="margin-top:30px"><h2>{p['faq']}</h2>{faq}</div>
</div></section>
''', active='/precos')
    page(lang, '/assinar', p['st'], p['sd'], f'''
<section style="padding-top:32px"><div class="wrap" style="max-width:720px">
<span class="etiqueta">{p['se']}</span>
<h1>{p['sh']}</h1>
<p class="sub">{p['ss']}</p>
<div class="aviso" style="margin:18px 0">{p['sa']}</div>
<form class="caixa" id="f-fund">
<div class="campo"><label for="fn">{p['nome']}</label><input id="fn" required autocomplete="name"></div>
<div class="campo"><label for="fe">{p['email']}</label><input id="fe" type="email" required autocomplete="email"></div>
<div class="campo"><label for="fu">{p['uso']}</label><input id="fu" placeholder="{p['usoph']}"></div>
<button class="btn btn-pri" type="submit" style="width:100%">{p['sbtn']}</button>
<p class="muted pequeno" style="margin:10px 0 0">{p['snota']} <span data-email></span>.</p>
</form>
<div class="ok" id="fund-ok" hidden style="margin-top:14px">{p['sok']}</div>
</div></section>
<script>
document.getElementById('f-fund').addEventListener('submit', function (e) {{
  e.preventDefault();
  if (!this.reportValidity()) return;
  var n = document.getElementById('fn').value.trim(), m = document.getElementById('fe').value.trim(), u = document.getElementById('fu').value.trim();
  location.href = mtMailto('{p['assunto']}', '{p['corpo']}');
  document.getElementById('fund-ok').hidden = false;
}});
</script>
''')
    page(lang, '/contato', p['ct'], p['cd'], f'''
<section style="padding-top:32px"><div class="wrap texto">
<h1>{p['ch']}</h1>
<p class="sub">{p['cs']}</p>
<p style="font-size:22px;font-weight:700;margin:20px 0"><a data-email href="mailto:contato@molderto.com">contato@molderto.com</a></p>
<p>{p['cp']}</p>
<p class="muted">{p['cr']}</p>
</div></section>
''', active='/contato')

# ---------- sob medida (formulário reduzido; o e-mail vai com rótulos no idioma da pessoa)
S = {
 'en': dict(t='Custom dieline – Molderto', d='Request a custom packaging dieline: R$ 5.00 for subscribers, R$ 14.99 one-off or R$ 49.90 private. Up to 3 size variations.',
   h='Custom dieline', s="Can't find the structure in the catalog? Tell us what you need and we draw the dieline. Up to 3 size variations in the same request. Prices in BRL.",
   pl=[('Subscriber', 'R$ 5.00', 'Goes into the catalog (without your data or artwork).'), ('One-off', 'R$ 14.99', 'Goes into the catalog (without your data or artwork).'), ('Private', 'R$ 49.90', 'Stays with you only. Not added to the catalog.')],
   f=[('s-nome', 'Name', True, ''), ('s-email', 'E-mail', True, ''), ('s-prod', 'What goes inside the package?', True, 'e.g. 200 ml glass jar, kit with 2 soaps…'),
      ('s-medprod', 'Product dimensions (mm)', False, 'e.g. 70 diameter × 95 height'), ('s-medint', 'Desired inside box size – L × W × H (mm)', True, 'e.g. 75 × 75 × 100'),
      ('s-var', 'Size variations (up to 3, optional)', False, 'e.g. 75×75×100 · 90×90×120'), ('s-mat', 'Material / board', False, 'e.g. 300 gsm board, B-flute corrugated, kraft'),
      ('s-qtd', 'Quantity you will produce', False, 'e.g. 200 units'), ('s-prazo', 'Deadline', False, 'e.g. by Dec 5')],
   tipo='Request type', tops=[('avulso', 'One-off – R$ 14.99'), ('assinante', "I'm a subscriber – R$ 5.00"), ('privado', 'Private – R$ 49.90 (not in the catalog)')],
   obs='More details (closure, window, handle, insert, how it will be used…)', aut='I authorize Molderto to publish the structure in its catalog, without my data and without my artwork. (Required for R$ 5.00 and R$ 14.99 requests.)',
   anexo='When sending, attach to the e-mail: <strong>photos of the product next to a ruler or tape measure</strong> and photos of a similar package, if you have one. If something is unclear, we ask before drawing. Payment is arranged only after we confirm the request.',
   btn='Build the request e-mail', nota='Opens your e-mail app with everything filled in for', ok='E-mail ready! Attach the photos and send it. If your e-mail app did not open, write to <a data-email href="mailto:contato@molderto.com">contato@molderto.com</a>.',
   falta='Please fill in: ', fl=['name', 'e-mail', 'what goes inside', 'inside size', 'authorization to publish in the catalog (or choose “Private”)'], cab='CUSTOM DIELINE REQUEST – MOLDERTO (EN)', simnao=['YES', 'no', 'not applicable (private)'], assunto='Custom request – '),
 'es': dict(t='Troquel a medida – Molderto', d='Pida un troquel de embalaje a medida: R$ 5,00 para suscriptores, R$ 14,99 suelto o R$ 49,90 privado. Hasta 3 variantes.',
   h='Troquel a medida', s='¿No encontró la estructura en el catálogo? Cuéntenos lo que necesita y dibujamos el troquel. Hasta 3 variantes de medida en el mismo pedido. Precios en BRL.',
   pl=[('Suscriptor', 'R$ 5,00', 'Entra al catálogo (sin sus datos ni su arte).'), ('Suelto', 'R$ 14,99', 'Entra al catálogo (sin sus datos ni su arte).'), ('Privado', 'R$ 49,90', 'Queda solo con usted. No entra al catálogo.')],
   f=[('s-nome', 'Nombre', True, ''), ('s-email', 'E-mail', True, ''), ('s-prod', '¿Qué va dentro del embalaje?', True, 'ej.: frasco de vidrio de 200 ml, kit con 2 jabones…'),
      ('s-medprod', 'Medidas del producto (mm)', False, 'ej.: 70 de diámetro × 95 de alto'), ('s-medint', 'Medidas internas deseadas – L × A × H (mm)', True, 'ej.: 75 × 75 × 100'),
      ('s-var', 'Variantes de medida (hasta 3, opcional)', False, 'ej.: 75×75×100 · 90×90×120'), ('s-mat', 'Material / gramaje', False, 'ej.: cartulina 300 g, corrugado onda B, kraft'),
      ('s-qtd', 'Cantidad que va a producir', False, 'ej.: 200 unidades'), ('s-prazo', 'Plazo', False, 'ej.: hasta el 05/12')],
   tipo='Tipo de pedido', tops=[('avulso', 'Suelto – R$ 14,99'), ('assinante', 'Soy suscriptor – R$ 5,00'), ('privado', 'Privado – R$ 49,90 (fuera del catálogo)')],
   obs='Más detalles (cierre, ventana, asa, inserto, cómo se usará…)', aut='Autorizo publicar la estructura en el catálogo de Molderto, sin mis datos y sin mi arte. (Obligatorio para pedidos de R$ 5,00 y R$ 14,99.)',
   anexo='Al enviar, adjunte en el e-mail: <strong>fotos del producto junto a una regla o cinta métrica</strong> y fotos de un embalaje parecido, si tiene. Si algo no queda claro, preguntamos antes de dibujar. El pago se acuerda solo después de confirmar el pedido.',
   btn='Armar e-mail del pedido', nota='Abre su aplicación de e-mail con todo completado para', ok='¡E-mail listo! Adjunte las fotos y envíelo. Si su aplicación de e-mail no se abrió, escriba a <a data-email href="mailto:contato@molderto.com">contato@molderto.com</a>.',
   falta='Falta completar: ', fl=['nombre', 'e-mail', 'qué va dentro', 'medidas internas', 'autorización para publicar en el catálogo (o elija “Privado”)'], cab='PEDIDO DE TROQUEL A MEDIDA – MOLDERTO (ES)', simnao=['SÍ', 'no', 'no aplica (privado)'], assunto='Pedido a medida – '),
}
for lang in ('en', 'es'):
    s = S[lang]
    pl = ''.join('<div class="plano"><h3>%s</h3><div class="preco">%s</div><p class="muted pequeno">%s</p></div>' % x for x in s['pl'])
    fs = ''.join('<div class="campo"><label for="%s">%s</label><input id="%s"%s%s placeholder="%s"></div>' % (i, l, i, ' required' if r else '', ' type="email" autocomplete="email"' if i == 's-email' else (' autocomplete="name"' if i == 's-nome' else ''), ph) for i, l, r, ph in s['f'])
    ops = ''.join('<option value="%s">%s</option>' % o for o in s['tops'])
    labels = json.dumps({i: l for i, l, r, ph in s['f']}, ensure_ascii=False)
    page(lang, '/sob-medida', s['t'], s['d'], f'''
<section style="padding-top:32px"><div class="wrap" style="max-width:820px">
<h1>{s['h']}</h1>
<p class="sub">{s['s']}</p>
<div class="planos" style="margin:22px 0">{pl}</div>
<form class="caixa" id="f-sm" novalidate>
{fs}
<div class="campo"><label for="s-tipo">{s['tipo']}</label><select id="s-tipo">{ops}</select></div>
<div class="campo"><label for="s-obs">{s['obs']}</label><textarea id="s-obs"></textarea></div>
<div class="campo" id="campo-aut"><label class="check"><input type="checkbox" id="s-aut">{s['aut']}</label></div>
<div class="aviso pequeno" style="margin-bottom:14px">{s['anexo']}</div>
<div class="erro" id="sm-erro" hidden></div>
<button class="btn btn-pri" type="submit" style="width:100%;margin-top:6px">{s['btn']}</button>
<p class="muted pequeno" style="margin:10px 0 0">{s['nota']} <span data-email></span>.</p>
</form>
<div class="ok" id="sm-ok" hidden style="margin-top:14px">{s['ok']}</div>
</div></section>
<script>
(function(){{
  var f = document.getElementById('f-sm'), tipo = document.getElementById('s-tipo'), aut = document.getElementById('s-aut'), LB = {labels}, FL = {json.dumps(s['fl'], ensure_ascii=False)}, SN = {json.dumps(s['simnao'], ensure_ascii=False)};
  var g = function(id){{ return document.getElementById(id).value.trim(); }};
  tipo.addEventListener('change', function(){{ document.getElementById('campo-aut').style.opacity = tipo.value === 'privado' ? .5 : 1; }});
  f.addEventListener('submit', function(e){{
    e.preventDefault();
    var er = document.getElementById('sm-erro'), falta = [];
    if (!g('s-nome')) falta.push(FL[0]); if (!/.+@.+\\..+/.test(g('s-email'))) falta.push(FL[1]);
    if (!g('s-prod')) falta.push(FL[2]); if (!g('s-medint')) falta.push(FL[3]);
    if (tipo.value !== 'privado' && !aut.checked) falta.push(FL[4]);
    if (falta.length) {{ er.hidden = false; er.textContent = {json.dumps(s['falta'], ensure_ascii=False)} + falta.join(', ') + '.'; return; }}
    er.hidden = true;
    var txt = {json.dumps(s['cab'], ensure_ascii=False)} + '\\n\\n';
    Object.keys(LB).forEach(function(k){{ txt += LB[k] + ': ' + (g(k) || '-') + '\\n'; }});
    txt += '\\n' + {json.dumps(s['tipo'], ensure_ascii=False)} + ': ' + tipo.options[tipo.selectedIndex].text + '\\nCatalog/catálogo: ' + (tipo.value === 'privado' ? SN[2] : (aut.checked ? SN[0] : SN[1])) + '\\n\\n' + g('s-obs') + '\\n';
    location.href = mtMailto({json.dumps(s['assunto'], ensure_ascii=False)} + g('s-prod').slice(0, 60), txt);
    document.getElementById('sm-ok').hidden = false;
  }});
}})();
</script>
''', active='/sob-medida')


# ---------- páginas estáticas por modelo e estrutura (SEO) em en/es
import re as _re
def _mm(v): return ('%g' % v).replace('.', ',') if False else '%g' % v
E_ = {e['c']: e for e in cat['estruturas']}
POR_E = {}
for m in cat['modelos']: POR_E.setdefault(m['e'], []).append(m)
def _pt_url(x): return ('/faca/%s-%s' % (x['id'].lower(), x['s'])) if 'id' in x else ('/estrutura/%s-%s' % (x['c'].lower(), x['s']))
def _nm(lang, x): return x['en'] if lang == 'en' else x.get('es', x['en'])
def _cn(lang, c): return cat['catn'][c][0 if lang == 'en' else 1]
ST = {
 'en': dict(cat='Catalog', about_m='About this dieline', about_e='About this structure', other='Other models with this structure', ready='Ready-made models with this structure (%d)',
            free='Free size', more='More %s dielines', see_e='Open the %s with free size', var='Option',
            pm='Dieline (die-cut template) for a <strong>%s</strong> with inside dimensions of %s (length × width × height), built on structure %s – %s%s. Suggested material: %s.%s',
            p2='Change the dimensions and the thickness above: the dieline is redrawn instantly, with cut, crease and glue on separate layers, and downloaded as SVG or PDF at 1:1 scale, ready for the print shop, the cutting plotter or the cutting table. Panel names inside the file are in Portuguese.',
            pe='<strong>%s</strong>%s with free size: enter inside length, width and height in millimeters and the material thickness, and the dieline is drawn instantly. Download SVG or PDF at 1:1 scale, with cut, crease and glue separated.',
            tm='%s – %s dieline, SVG and PDF | Molderto', dm='%s dieline (%s), structure %s. Adjust the size and download the dieline as SVG and PDF, 1:1 scale, cut and crease separated.',
            te='%s dieline with free size – SVG and PDF | Molderto', de='%s dieline generator%s: choose the size, see the drawing instantly and download SVG and PDF, 1:1 scale.'),
 'es': dict(cat='Catálogo', about_m='Sobre este troquel', about_e='Sobre esta estructura', other='Otros modelos de esta estructura', ready='Modelos listos en esta estructura (%d)',
            free='Medida libre', more='Más troqueles de %s', see_e='Ver la %s con medida libre', var='Variación',
            pm='Troquel (dieline) de <strong>%s</strong> con medidas internas de %s (largo × ancho × alto), hecho en la estructura %s – %s%s. Material sugerido: %s.%s',
            p2='Cambie las medidas y el espesor arriba: el troquel se redibuja al instante, con corte, hendido y pegado en capas separadas, y se descarga en SVG o PDF a escala 1:1, listo para la imprenta, el plotter de corte o la mesa de corte. Los nombres de los paneles en el archivo están en portugués.',
            pe='<strong>%s</strong>%s con medida libre: indique largo, ancho y alto internos en milímetros y el espesor del material, y el troquel se dibuja al instante. Descargue SVG o PDF a escala 1:1, con corte, hendido y pegado separados.',
            tm='%s – troquel %s en SVG y PDF | Molderto', dm='Troquel de %s (%s), estructura %s. Ajuste las medidas y descargue el troquel en SVG y PDF, escala 1:1, corte y hendido separados.',
            te='Troquel de %s con medida libre – SVG y PDF | Molderto', de='Generador de troquel de %s%s: elija las medidas, vea el dibujo al instante y descargue SVG y PDF, escala 1:1.'),
}
def _body(lang, x, nome, sub, sel, extra):
    b = MB
    for a, z in MT[lang]: b = b.replace(a, z)
    e = E_[x['e']] if 'id' in x else x
    b = b.replace('<a id="m-cat" href="%s">…</a>' % rota(lang, '/catalogo'), '<a id="m-cat" href="%s?cat=%s">%s</a>' % (rota(lang, '/catalogo'), html.escape(e['cat']), html.escape(_cn(lang, e['cat']))))
    b = b.replace('<span id="m-nome">…</span>', '<span id="m-nome">%s</span>' % html.escape(nome))
    b = b.replace('<h1 id="t-nome">%s</h1>' % ('Loading…' if lang == 'en' else 'Cargando…'), '<h1 id="t-nome">%s</h1>' % html.escape(nome))
    b = b.replace('<p class="muted" id="t-sub" style="margin:0"></p>', '<p class="muted" id="t-sub" style="margin:0">%s</p>' % html.escape(sub))
    b = b.replace('<div class="barra-cel"', extra + '\n<div class="barra-cel"', 1)
    return '<script>window.MOLDERTO_SEL=%s;</script>\n' % json.dumps(sel) + b
def _lista(lang, ms):
    return '<ul class="lista-modelos">' + ''.join('<li><a href="%s">%s</a> <span class="muted">– %s × %s × %s mm</span></li>' % (U.url(lang, y), html.escape(_nm(lang, y)), _mm(y['C']), _mm(y['L']), _mm(y['A'])) for y in ms) + '</ul>'
SCR = ('/assets/previa3d.js', '/assets/modelo.js')
n_st = 0; urls_st = []
for lang in ('en', 'es'):
    t = ST[lang]
    for m in cat['modelos']:
        e = E_[m['e']]; dims = '%s × %s × %s mm' % (_mm(m['C']), _mm(m['L']), _mm(m['A']))
        norma = (' (' + html.escape(e['norma']) + ')') if e['norma'] else ''
        viz = [y for y in POR_E.get(m['e'], []) if y['id'] != m['id']][:12]
        vtxt = (' ' + t['var'] + ': ' + ', '.join('%s = %s' % (k, v) for k, v in m['v'].items()) + '.') if m['v'] else ''
        sobre = '<section class="seo-modelo"><div class="wrap texto" style="margin-top:40px"><h2>%s</h2><p>%s</p><p>%s</p><p><a href="%s">%s</a> · <a href="%s?cat=%s">%s</a></p>%s</div></section>' % (
            t['about_m'], t['pm'] % (html.escape(_nm(lang, m).lower()), dims, e['c'], html.escape(_nm(lang, e)), norma, html.escape(m['mat']), html.escape(vtxt)), t['p2'],
            U.url(lang, e), t['see_e'] % html.escape(_nm(lang, e).lower()), rota(lang, '/catalogo'), html.escape(m['cat']), t['more'] % html.escape(_cn(lang, m['cat']).lower()),
            ('<h2>' + t['other'] + '</h2>' + _lista(lang, viz)) if viz else '')
        trio = (_pt_url(m), U.url('en', m), U.url('es', m)); urls_st.append(trio[LI[lang]])
        ld = json.dumps({'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': t['cat'], 'item': DOM + rota(lang, '/catalogo')},
            {'@type': 'ListItem', 'position': 2, 'name': _nm(lang, m), 'item': DOM + trio[LI[lang]]}]}, ensure_ascii=False)
        page(lang, None, t['tm'] % (_nm(lang, m), dims.replace(' × ', '×')), t['dm'] % (_nm(lang, m).lower() if lang == 'es' else _nm(lang, m), dims, _nm(lang, e).lower()),
             _body(lang, m, _nm(lang, m), '%s · %s – %s%s' % (m['id'], e['c'], _nm(lang, e), (' (' + e['norma'] + ')') if e['norma'] else ''), {'id': m['id']}, sobre + '<script type="application/ld+json">' + ld + '</script>'),
             scripts=SCR, active='/catalogo', trio=trio); n_st += 1
    for e in cat['estruturas']:
        ms = POR_E.get(e['c'], []); norma = (' (' + html.escape(e['norma']) + ')') if e['norma'] else ''
        sobre = '<section class="seo-modelo"><div class="wrap texto" style="margin-top:40px"><h2>%s</h2><p>%s</p><p><a href="%s?cat=%s">%s</a></p>%s</div></section>' % (
            t['about_e'], t['pe'] % (html.escape(_nm(lang, e)), norma), rota(lang, '/catalogo'), html.escape(e['cat']), t['more'] % html.escape(_cn(lang, e['cat']).lower()),
            ('<h2>' + t['ready'] % len(ms) + '</h2>' + _lista(lang, ms)) if ms else '')
        trio = (_pt_url(e), U.url('en', e), U.url('es', e)); urls_st.append(trio[LI[lang]])
        page(lang, None, t['te'] % _nm(lang, e), t['de'] % (_nm(lang, e).lower() if lang == 'es' else _nm(lang, e), norma),
             _body(lang, e, _nm(lang, e), '%s – %s%s' % (e['c'], _nm(lang, e), (' (' + e['norma'] + ')') if e['norma'] else ''), {'e': e['c']}, sobre),
             scripts=SCR, active='/catalogo', trio=trio); n_st += 1
print('estaticas en/es', n_st)

# sitemap: acrescenta as páginas en/es
sm = os.path.join(SITE, 'sitemap.xml'); x = open(sm, encoding='utf-8').read()
extra = ''.join('<url><loc>%s%s</loc></url>\n' % (DOM, r[i]) for r in ROTAS if r[0] != '/modelo' for i in (1, 2)) + ''.join('<url><loc>%s%s</loc></url>\n' % (DOM, u) for u in urls_st)
if '/en/' not in x: x = x.replace('</urlset>', extra + '</urlset>'); open(sm, 'w', encoding='utf-8').write(x)
print('i18n ok; sem nome es:', sem_es)
