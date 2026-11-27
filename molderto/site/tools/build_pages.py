# -*- coding: utf-8 -*-
"""Gera as páginas HTML estáticas do site Molderto (cabeçalho/rodapé iguais em todas)."""
import json, os, sys, html, urllib.parse
SITE = sys.argv[1]
import re as _re, os as _os
V = _re.search(r"VERSAO: '([^']+)'", open(_os.path.join(sys.argv[1], 'config.js'), encoding='utf-8').read()).group(1)  # versão vem do config.js
cat = json.load(open(os.path.join(SITE, 'catalogo.json'), encoding='utf-8'))
NM, NE = len(cat['modelos']), len(cat['estruturas'])
DOM = 'https://molderto.com'

MENU = [('/', 'Início'), ('/catalogo', 'Catálogo'), ('/sob-medida', 'Sob medida'), ('/precos', 'Preços'), ('/contato', 'Contato')]


import importlib.util as _iu, os as _os
_sp = _iu.spec_from_file_location('i18n_urls', _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), 'i18n_urls.py')); _U = _iu.module_from_spec(_sp); _sp.loader.exec_module(_U)
_IDX = {**{m['id']: m for m in cat['modelos']}, **{e['c']: e for e in cat['estruturas']}}
def page(path, slug, title, desc, body, scripts=(), active=None):
    nav = ''.join('<a href="%s"%s>%s</a>' % (h, ' aria-current="page"' if h == active else '', n) for h, n in MENU)
    sc = ''.join('<script src="%s?v=%s" defer></script>' % (s, V) for s in scripts)
    canon = DOM + ('/' if slug == 'index' else '/' + slug)
    _eq = {'index': ('/en/', '/es/'), 'catalogo': ('/en/catalog', '/es/catalogo'), 'sob-medida': ('/en/custom', '/es/a-medida'), 'precos': ('/en/pricing', '/es/precios'),
           'assinar': ('/en/subscribe', '/es/suscribirse'), 'contato': ('/en/contact', '/es/contacto')}.get(slug)
    if slug.startswith('faca/md-'): _x = _IDX[slug[5:12].upper()]; _eq = (_U.url('en', _x), _U.url('es', _x))
    elif slug.startswith('estrutura/e'): _x = _IDX[slug[10:15].upper()]; _eq = (_U.url('en', _x), _U.url('es', _x))
    sw = '<span class="idiomas"><a href="%s" hreflang="pt-BR" aria-current="true">PT</a><a href="%s" hreflang="en" lang="en">EN</a><a href="%s" hreflang="es" lang="es">ES</a></span>' % ((canon[len(DOM):],) + (_eq or ('/en/', '/es/')))
    alt = ''.join('<link rel="alternate" hreflang="%s" href="%s">' % (h, u if u.startswith('http') else DOM + u) for h, u in (('pt-BR', canon), ('en', _eq[0]), ('es', _eq[1]), ('x-default', canon))) if (_eq and (slug in ('index', 'catalogo', 'sob-medida', 'precos', 'assinar', 'contato') or slug.startswith(('faca/', 'estrutura/')))) else ''
    _og = DOM + ('/mockups/g/%s.webp' % slug[5:12].upper() if slug.startswith('faca/md-') else '/mockups/g/%s.webp' % slug[10:15].upper() if slug.startswith('estrutura/e') else '/img/og.png')
    out = f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
{'' if slug == 'modelo' else '<link rel="canonical" href="' + canon + '">'}{alt}
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:type" content="website">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{_og}">
<meta name="theme-color" content="#F5F2EC">
<link rel="icon" href="/img/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;500;600;700;800;900&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/style.css?v={V}">
<script src="/config.js?v={V}"></script>
</head>
<body>
<a class="skip" href="#conteudo">Pular para o conteúdo</a>
<header class="topo"><div class="wrap">
<a class="logo" href="/" aria-label="Molderto – início"><span>MOLDER<b>TO</b></span><i></i></a>
<button class="burguer" type="button" aria-expanded="false" aria-controls="menu">Menu</button>
<nav class="menu" id="menu" aria-label="Principal">{nav}{sw}<a class="cta" data-assinar href="/assinar">Assinar</a></nav>
</div></header>
<main id="conteudo">
{body}
</main>
<footer class="rodape"><div class="wrap">
<div><a class="logo" href="/" style="font-size:18px"><span>MOLDER<b>TO</b></span><i></i></a>
<p style="margin-top:12px">Facas (dielines) de embalagem com medidas ajustáveis, prontas para a gráfica e para a plotter de recorte.</p>
<p class="pequeno muted">© <span id="ano">2026</span> Molderto · molderto.com</p></div>
<div><strong>Site</strong><ul><li><a href="/catalogo">Catálogo</a></li><li><a href="/facas/tampa-encaixada">Facas de tampa encaixada</a></li><li><a href="/facas/caixas-de-envio">Caixas de envio</a></li><li><a href="/facas/papelao-ondulado">Papelão ondulado</a></li><li><a href="/sob-medida">Sob medida</a></li><li><a href="/precos">Preços</a></li><li><a href="/assinar">Assinar</a></li></ul></div>
<div><strong>Ajuda</strong><ul><li><a href="/contato">Contato</a></li><li><a data-email href="mailto:contato@molderto.com">contato@molderto.com</a></li><li><a href="/termos">Termos de uso</a></li><li><a href="/privacidade">Privacidade</a></li></ul></div>
</div></footer>
<script src="/assets/site.js?v={V}" defer></script>{sc}
</body>
</html>
'''
    open(os.path.join(SITE, path), 'w', encoding='utf-8').write(out)


# ---------------- Início
cnt = {}
for m in cat['modelos']: cnt[m['cat']] = cnt.get(m['cat'], 0) + 1
rep = {}
for e in cat['estruturas']: rep.setdefault(e['cat'], e['c'])
import unicodedata as _ud, re as _r2
_sl = lambda s: _r2.sub(r'[^a-z0-9]+', '-', _ud.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()).strip('-')
# vitrine da home: caixas montadas com arte ilustrativa (mockups/<ID>.webp)
_VIT = ['MD-0617', 'MD-0188', 'MD-0303', 'MD-0143', 'MD-0096', 'MD-0673', 'MD-0653', 'MD-1139', 'MD-0940', 'MD-0836', 'MD-0459', 'MD-0904']
_MI = {m['id']: m for m in cat['modelos']}
vit_html = ''.join('<a class="card" href="/faca/%s-%s"><div class="img"><img loading="lazy" decoding="async" alt="" width="600" height="600" src="/mockups/%s.webp"></div><div class="txt"><strong>%s</strong><div class="med">%s mm</div></div></a>' % (
    m['id'].lower(), m['s'], m['id'], html.escape(m['pt']), ' × '.join(('%g' % m[k]).replace('.', ',') for k in 'CLA' if m[k])) for m in (_MI[i] for i in _VIT if i in _MI))

cats_html = ''.join('<a class="cat" href="/facas/%s"><img src="/mockups/%s.webp" alt="" loading="lazy" width="600" height="600"><strong>%s</strong><span>%d modelos</span></a>'
                    % (_sl(c), rep[c], html.escape(c), cnt.get(c, 0)) for c in cat['categorias'])
page('index.html', 'index', 'Molderto – facas de embalagem prontas para cortar',
     'Escolha o modelo, digite as medidas e baixe a faca da caixa em SVG e PDF, escala 1:1, com corte, vinco e cola separados. %d modelos de embalagem.' % NM,
     f'''
<section class="hero"><div class="wrap grade">
<div>
<span class="etiqueta">Lançamento · {NM} modelos</span>
<h1>A faca da sua caixa, na medida certa, em segundos.</h1>
<p class="sub">Escolha um modelo, digite comprimento, largura e altura em milímetros e baixe o arquivo de corte em SVG ou PDF, escala 1:1, pronto para a gráfica ou para a plotter.</p>
<div class="btns"><a class="btn btn-pri" href="/catalogo">Ver o catálogo</a><a class="btn btn-sec" href="/faca/md-0001-caixa-para-batom">Testar agora</a></div>
<p class="pequeno muted" style="margin-top:14px">Grátis para ver, ajustar e baixar com marca d'água (para prova e avaliação). Sem cadastro.</p>
</div>
<div class="hero-faca"><img src="/img/hero.svg" alt="Exemplo de faca planificada de caixa com fundo 1-2-3: linhas de corte em vermelho, vincos tracejados em azul e aba de cola em verde" width="600" height="560">
<div class="leg"><span><i class="c"></i>Corte</span><span><i class="v"></i>Vinco (dobra)</span><span><i class="g"></i>Cola</span></div></div>
</div></section>

<section style="padding-top:8px"><div class="wrap">
<h2>Vitrine</h2>
<p class="muted" style="margin:-4px 0 14px">Cada modelo do catálogo vem com a caixa montada. Arte ilustrativa – personalize com a sua marca.</p>
<div class="grade-cards vitrine">{vit_html}</div>
<p style="margin-top:16px"><a class="btn btn-sec" href="/catalogo">Ver os {NM} modelos</a></p>
</div></section>

<section style="padding-top:20px"><div class="wrap">
<h2>Como funciona</h2>
<div class="passos">
<div class="passo"><h3>Escolha o modelo</h3><p class="muted">Caixas de tampa encaixada, correio, papelão ondulado, sacolas, gavetas, bandejas, displays e mais: {NE} estruturas e {NM} modelos prontos.</p></div>
<div class="passo"><h3>Digite as medidas</h3><p class="muted">Comprimento, largura e altura internos em mm, espessura do material e variações (visor, trava, alça…). A faca é redesenhada na hora.</p></div>
<div class="passo"><h3>Baixe e corte</h3><p class="muted">SVG e PDF em escala 1:1 com camadas separadas de corte, vinco e cola, área segura da arte e o formato mínimo de folha.</p></div>
</div></div></section>

<section style="padding-top:10px"><div class="wrap">
<h2>Categorias</h2>
<div class="cats">{cats_html}</div>
</div></section>

<section class="faixa"><div class="wrap">
<h2>Feito para quem produz embalagem</h2>
<p class="sub">Gráficas, ateliês de papelaria personalizada, lojas e designers. Cada faca sai de um gerador testado: o contorno fecha, os vincos ficam na divisa dos painéis e a montagem é conferida virtualmente antes de entrar no catálogo.</p>
<div class="btns" style="margin-top:20px"><a class="btn btn-pri" href="/catalogo">Começar pelo catálogo</a><a class="btn btn-sec" href="/sob-medida">Pedir uma faca sob medida</a></div>
<p class="pequeno" style="margin-top:18px;color:#C9CCD3">Novo: prévia 3D simples – veja a caixa dobrando na página de cada modelo. Em breve: arte aplicada direto na faca.</p>
</div></section>

<section><div class="wrap">
<h2>Preços simples</h2>
<div class="planos">
<div class="plano"><h3>Grátis</h3><div class="preco">R$ 0</div><ul><li>Todos os modelos e medidas</li><li>Faca desenhada na hora</li><li>SVG e PDF com marca d'água</li></ul><a class="btn btn-sec" href="/catalogo">Usar grátis</a></div>
<div class="plano dest"><h3>Assinante</h3><div class="preco">R$ 29,90 <small>/mês</small></div><ul><li>Tudo do grátis</li><li>SVG e PDF sem marca d'água</li><li>Sob medida por R$ 5,00</li></ul><a class="btn btn-pri" data-assinar href="/assinar">Assinar</a></div>
<div class="plano"><h3>Sob medida</h3><div class="preco">R$ 14,99 <small>avulso</small></div><ul><li>Nós desenhamos a faca que você precisa</li><li>Até 3 variações</li><li>Privado (fora do catálogo): R$ 49,90</li></ul><a class="btn btn-sec" href="/sob-medida">Pedir sob medida</a></div>
</div></div></section>
''', active='/')

# ---------------- Catálogo
page('catalogo.html', 'catalogo', 'Catálogo de facas de embalagem – Molderto',
     'Catálogo com %d modelos de facas de caixas e embalagens: tampa encaixada, correio, papelão ondulado, sacolas, gavetas, bandejas, displays. Medidas ajustáveis.' % NM,
     f'''
<section style="padding-top:28px"><div class="wrap">
<h1>Catálogo</h1>
<p class="sub">{NM} modelos prontos com medidas de produtos reais, ou {NE} estruturas para usar com qualquer medida.</p>
<div class="busca" style="margin-top:18px">
<div class="abas" role="tablist"><button role="tab" data-aba="modelos" aria-selected="true">Modelos prontos</button><button role="tab" data-aba="estruturas" aria-selected="false">Estruturas (medida livre)</button></div>
<input id="busca" type="search" placeholder="Buscar: batom, pizza, correio, sacola, 200x150…" aria-label="Buscar no catálogo">
</div>
<div class="filtros" id="filtros" aria-label="Categorias"></div>
<div class="contagem" id="contagem" aria-live="polite"></div>
<div class="grade-cards" id="grade"></div>
<div style="text-align:center;margin-top:22px"><button class="btn btn-sec" id="mais" hidden>Mostrar mais</button></div>
<p class="muted pequeno" style="margin-top:28px">Não achou? <a href="/sob-medida">Peça uma faca sob medida</a>.</p>
</div></section>
''', scripts=('/assets/catalogo.js',), active='/catalogo')

# ---------------- Modelo
MODELO_BODY = '''
<div class="wrap">
<div class="migalha"><a href="/catalogo">Catálogo</a> › <a id="m-cat" href="/catalogo">…</a> › <span id="m-nome">…</span></div>
<div class="titulo-modelo" style="margin-top:10px"><h1 id="t-nome">Carregando…</h1><p class="muted" id="t-sub" style="margin:0"></p></div>
<div class="modelo">
<div class="palco">
<div class="palco-topo"><span class="leg"><span><i class="c"></i>Corte</span> &nbsp; <span><i class="v"></i>Vinco</span> &nbsp; <span><i class="g"></i>Cola</span></span><div class="vistas" role="group" aria-label="Tipo de vista"><button type="button" id="v-faca" aria-pressed="true">Faca</button><button type="button" id="v-3d" aria-pressed="false">3D</button></div><button class="btn btn-esc bt-pdf" type="button" id="bt-pdf" disabled>Baixar PDF</button></div>
<div class="desenho" id="desenho"><div class="svgbox" id="svgbox"></div>
<canvas class="c3d" id="c3d" hidden role="img" aria-label="Prévia 3D da caixa dobrada"></canvas>
<div class="ctl3d" id="ctl3d" hidden><label for="r3d">Dobrar</label><input type="range" id="r3d" min="0" max="100" value="100"><span class="muted" title="Prévia simplificada, sem espessura">Arraste para girar</span></div>
<div class="zoom"><button type="button" id="z-mais" aria-label="Aproximar">+</button><button type="button" id="z-menos" aria-label="Afastar">−</button><button type="button" id="z-0" aria-label="Ver tudo" style="font-size:15px">⤢</button></div>
<div class="selo-erro" id="selo-erro" hidden>Medida inválida – veja o aviso</div>
<div class="carregando" id="carregando"><div><div class="giro"></div><span id="carr-msg">Preparando o gerador…</span></div></div>
</div></div>
<div class="painel">
<form class="caixa" id="form-medidas" novalidate>
<h3 style="margin-bottom:12px">Medidas internas</h3>
<div class="linha3">
<div class="campo"><label for="f-C">C (mm)</label><input id="f-C" inputmode="decimal" type="text" autocomplete="off"></div>
<div class="campo" id="campo-L"><label for="f-L">L (mm)</label><input id="f-L" inputmode="decimal" type="text" autocomplete="off"></div>
<div class="campo"><label for="f-A">A (mm)</label><input id="f-A" inputmode="decimal" type="text" autocomplete="off"></div>
</div>
<p class="muted pequeno" id="rot-dica" style="margin:-6px 0 12px"></p>
<div class="campo"><label for="f-t">Espessura do material (mm)</label><input id="f-t" inputmode="decimal" type="text" autocomplete="off"><p class="muted pequeno" id="t-dica" style="margin:6px 0 0"></p></div>
<div id="variacoes"></div>
<button class="btn btn-esc" type="submit" style="width:100%">Desenhar faca</button>
</form>
<div class="erro" id="erro" role="alert" hidden></div>
<div class="caixa">
<div class="baixar2"><button class="btn btn-sec" id="b-pdf" type="button" disabled>Baixar PDF</button><button class="btn btn-sec" id="b-svg" type="button" disabled>Baixar SVG</button></div>
<p class="selo-gratis" style="margin:8px 0 12px">Grátis, com marca d'água “molderto.com – versão gratuita”, para prova e avaliação. A marca fica numa camada própria (“Marca”), separada do corte e do vinco.</p>
<a class="btn btn-pri" data-assinar data-assinar-longo href="/assinar" style="width:100%">Assinar R$ 29,90/mês – baixar sem marca d'água</a>
</div>
<div class="caixa info"><h3>Detalhes</h3><dl id="info"><dt>Material sugerido</dt><dd id="m-mat"></dd></dl><p class="muted pequeno" style="margin:10px 0 0">Escala 1:1 (1 unidade = 1 mm). Imprima ou corte em 100%. Confira a medida com uma prova antes da produção.</p></div>
<div class="caixa montagem"><h3>Montagem</h3><ol id="montagem"></ol></div>
<p class="muted pequeno">Precisa de outra estrutura? <a href="/sob-medida">Peça sob medida</a>.</p>
</div>
</div>
</div>
<div class="barra-cel" id="barra-cel"><a class="btn btn-sec" href="#form-medidas" id="bc-med">Medidas</a><button class="btn btn-esc" type="button" id="bc-pdf" disabled>Baixar PDF</button></div>
'''
page('modelo.html', 'modelo', 'Faca de embalagem – Molderto',
     'Faca (dieline) de embalagem com medidas ajustáveis. Baixe em SVG e PDF, escala 1:1.',
     MODELO_BODY, scripts=('/assets/previa3d.js', '/assets/modelo.js'), active='/catalogo')

# ---------------- Preços
page('precos.html', 'precos', 'Preços – Molderto', 'Molderto grátis com marca d\'água, assinatura de R$ 29,90/mês sem marca d\'água e facas sob medida a partir de R$ 5,00.',
     '''
<section style="padding-top:32px"><div class="wrap">
<h1>Preços</h1>
<p class="sub">Use de graça para ver e ajustar qualquer modelo. Assine para baixar os arquivos limpos e usar na produção.</p>
<div class="aviso" style="margin-top:20px;max-width:760px"><strong>Lançamento:</strong> o pagamento online está sendo ativado. Até lá, quem quiser assinar entra na <a href="/assinar">lista de assinantes fundadores</a> e recebe o link de pagamento por e-mail assim que estiver pronto.</div>
<div class="planos" style="margin-top:22px">
<div class="plano"><h3>Grátis</h3><div class="preco">R$ 0</div><p class="muted">Para conhecer e testar.</p><ul><li>Todos os modelos do catálogo</li><li>Qualquer medida e variação</li><li>Faca desenhada na hora no navegador</li><li>SVG e PDF com marca d'água</li><li>Sem cadastro</li></ul><a class="btn btn-sec" href="/catalogo">Usar grátis</a></div>
<div class="plano dest"><h3>Assinante</h3><div class="preco">R$ 29,90 <small>/mês</small></div><p class="muted">Para quem produz.</p><ul><li>Tudo do grátis</li><li>SVG e PDF sem marca d'água</li><li>Uso comercial dos arquivos</li><li>Faca sob medida por R$ 5,00</li><li>Cancele quando quiser</li></ul><a class="btn btn-pri" data-assinar href="/assinar">Assinar</a></div>
<div class="plano"><h3>Sob medida</h3><div class="preco">R$ 14,99 <small>avulso</small></div><p class="muted">Quando o catálogo não tem.</p><ul><li>Nós desenhamos a sua faca</li><li>Até 3 variações de medida</li><li>Assinante paga R$ 5,00</li><li>Modelo privado (não entra no catálogo): R$ 49,90</li></ul><a class="btn btn-sec" href="/sob-medida">Pedir sob medida</a></div>
</div>
<div class="texto" style="margin-top:30px">
<h2>Perguntas frequentes</h2>
<h3>As medidas são internas ou externas?</h3><p>Internas: o espaço útil dentro da caixa. O gerador soma a espessura do material nos vincos.</p>
<h3>Os arquivos servem para qualquer gráfica ou plotter?</h3><p>Sim. O SVG e o PDF saem em escala 1:1 com corte (vermelho contínuo) e vinco (azul tracejado) em camadas separadas. Sempre faça uma prova antes de produzir em quantidade.</p>
<h3>Tem prévia 3D e editor de arte?</h3><p>A prévia 3D simples já existe: na página do modelo, toque em “3D” para ver a caixa dobrando (sem espessura do material, só para conferir a forma). O editor de arte ainda está em desenvolvimento; hoje o site entrega a faca técnica com a área segura para a arte marcada.</p>
</div>
</div></section>
''', active='/precos')

# ---------------- Assinar (lista de fundadores)
page('assinar.html', 'assinar', 'Assinar – Molderto', 'Assinatura Molderto R$ 29,90/mês: baixe as facas sem marca d\'água. Entre na lista de assinantes fundadores.',
     '''
<section style="padding-top:32px"><div class="wrap" style="max-width:720px">
<span class="etiqueta">Lançamento</span>
<h1>Assinatura Molderto</h1>
<p class="sub">R$ 29,90 por mês para baixar todas as facas sem marca d'água, em SVG e PDF, e pedir facas sob medida por R$ 5,00.</p>
<div class="aviso" style="margin:18px 0">O pagamento online está sendo ativado nestes dias. Entre na lista de assinantes fundadores: você recebe o link de pagamento por e-mail assim que estiver pronto, antes de todo mundo.</div>
<form class="caixa" id="f-fund">
<div class="campo"><label for="fn">Seu nome</label><input id="fn" required autocomplete="name"></div>
<div class="campo"><label for="fe">Seu e-mail</label><input id="fe" type="email" required autocomplete="email"></div>
<div class="campo"><label for="fu">Para que vai usar? (opcional)</label><input id="fu" placeholder="gráfica, papelaria personalizada, loja, design…"></div>
<button class="btn btn-pri" type="submit" style="width:100%">Entrar na lista pelo e-mail</button>
<p class="muted pequeno" style="margin:10px 0 0">Abre o seu aplicativo de e-mail com a mensagem pronta para <span data-email></span>. É só enviar.</p>
</form>
<div class="ok" id="fund-ok" hidden style="margin-top:14px">Pronto! Se o seu e-mail não abriu, envie uma mensagem para <a data-email href="mailto:contato@molderto.com">contato@molderto.com</a> com o assunto “Lista de assinantes fundadores”.</div>
</div></section>
<script>
document.getElementById('f-fund').addEventListener('submit', function (e) {
  e.preventDefault();
  if (!this.reportValidity()) return;
  var n = document.getElementById('fn').value.trim(), m = document.getElementById('fe').value.trim(), u = document.getElementById('fu').value.trim();
  location.href = mtMailto('Lista de assinantes fundadores – Molderto', 'Olá! Quero entrar na lista de assinantes fundadores do Molderto (R$ 29,90/mês).\\n\\nNome: ' + n + '\\nE-mail: ' + m + (u ? '\\nUso: ' + u : '') + '\\n');
  document.getElementById('fund-ok').hidden = false;
});
</script>
''', active=None)

# ---------------- Sob medida
page('sob-medida.html', 'sob-medida', 'Faca sob medida – Molderto',
     'Peça uma faca de embalagem sob medida: R$ 5,00 para assinantes, R$ 14,99 avulso ou R$ 49,90 privada. Até 3 variações.',
     '''
<section style="padding-top:32px"><div class="wrap" style="max-width:820px">
<h1>Faca sob medida</h1>
<p class="sub">Não achou a estrutura no catálogo? Conte o que precisa e nós desenhamos a faca. Até 3 variações de medida no mesmo pedido.</p>
<div class="planos" style="margin:22px 0">
<div class="plano"><h3>Assinante</h3><div class="preco">R$ 5,00</div><p class="muted pequeno">Entra no catálogo (sem os seus dados nem a sua arte).</p></div>
<div class="plano"><h3>Avulso</h3><div class="preco">R$ 14,99</div><p class="muted pequeno">Entra no catálogo (sem os seus dados nem a sua arte).</p></div>
<div class="plano"><h3>Privado</h3><div class="preco">R$ 49,90</div><p class="muted pequeno">Fica só com você. Não entra no catálogo.</p></div>
</div>
<form class="caixa" id="f-sm" novalidate>
<h3>1. Seus dados</h3>
<div class="linha2"><div class="campo"><label for="s-nome">Nome</label><input id="s-nome" required autocomplete="name"></div>
<div class="campo"><label for="s-email">E-mail</label><input id="s-email" type="email" required autocomplete="email"></div></div>
<div class="campo"><label for="s-tel">WhatsApp / telefone (opcional)</label><input id="s-tel" type="tel" autocomplete="tel"></div>
<h3 style="margin-top:10px">2. O produto</h3>
<div class="campo"><label for="s-prod">O que vai dentro da embalagem?</label><input id="s-prod" required placeholder="ex.: pote de vidro de 200 ml, kit com 2 sabonetes…"></div>
<div class="campo"><label for="s-medprod">Medidas do produto (mm)</label><input id="s-medprod" placeholder="ex.: 70 de diâmetro × 95 de altura"></div>
<div class="campo"><label for="s-medint">Medidas internas desejadas da caixa – C × L × A (mm)</label><input id="s-medint" required placeholder="ex.: 75 × 75 × 100"></div>
<div class="campo"><label for="s-var">Variações de medida (até 3, opcional)</label><input id="s-var" placeholder="ex.: 75×75×100 · 90×90×120"></div>
<h3 style="margin-top:10px">3. A embalagem</h3>
<div class="linha2"><div class="campo"><label for="s-mat">Material / gramatura</label><input id="s-mat" placeholder="ex.: cartão 300 g, papelão onda B, kraft"></div>
<div class="campo"><label for="s-qtd">Quantidade que vai produzir</label><input id="s-qtd" placeholder="ex.: 200 unidades"></div></div>
<div class="linha2"><div class="campo"><label for="s-imp">Terá impressão?</label><select id="s-imp"><option>Sim</option><option>Não</option><option>Ainda não sei</option></select></div>
<div class="campo"><label for="s-fecha">Como fecha?</label><select id="s-fecha"><option>Tampa encaixada</option><option>Tampa solta (tampa e fundo)</option><option>Aba</option><option>Ímã</option><option>Fita / laço</option><option>Não sei, me ajudem</option></select></div></div>
<fieldset class="campo" style="border:0;padding:0;margin:0 0 14px"><legend style="font-weight:600;font-size:14px;margin-bottom:6px">Precisa de</legend>
<div class="linha2"><label class="check"><input type="checkbox" value="visor (janela)">Visor (janela)</label><label class="check"><input type="checkbox" value="alça">Alça</label>
<label class="check"><input type="checkbox" value="divisória">Divisória</label><label class="check"><input type="checkbox" value="berço (encaixe do produto)">Berço</label>
<label class="check"><input type="checkbox" value="furo para pendurar">Furo para pendurar</label><label class="check"><input type="checkbox" value="outro (descrevo abaixo)">Outro</label></div></fieldset>
<div class="campo"><label for="s-ref">Link de uma embalagem parecida (opcional)</label><input id="s-ref" type="url" placeholder="https://"></div>
<div class="linha2"><div class="campo"><label for="s-prazo">Prazo</label><input id="s-prazo" placeholder="ex.: até 05/12"></div>
<div class="campo"><label for="s-tipo">Tipo de pedido</label><select id="s-tipo"><option value="avulso">Avulso – R$ 14,99</option><option value="assinante">Sou assinante – R$ 5,00</option><option value="privado">Privado – R$ 49,90 (fora do catálogo)</option></select></div></div>
<div class="campo"><label for="s-obs">Mais detalhes</label><textarea id="s-obs" placeholder="Conte tudo o que puder: onde vai ser usada, como vai ser montada, cuidados…"></textarea></div>
<div class="campo" id="campo-aut"><label class="check"><input type="checkbox" id="s-aut">Autorizo publicar a estrutura no catálogo do Molderto, sem os meus dados e sem a minha arte. (Obrigatório para os pedidos de R$ 5,00 e R$ 14,99.)</label></div>
<div class="aviso pequeno" style="margin-bottom:14px">Ao enviar, anexe no e-mail: <strong>fotos do produto ao lado de uma régua ou fita métrica</strong> e fotos de uma embalagem parecida, se tiver. Se algo ficar confuso, perguntamos antes de desenhar: nunca adivinhamos medida. O pagamento só é combinado depois que confirmarmos o pedido.</div>
<div class="erro" id="sm-erro" hidden></div>
<button class="btn btn-pri" type="submit" style="width:100%;margin-top:6px">Montar e-mail do pedido</button>
<p class="muted pequeno" style="margin:10px 0 0">Abre o seu aplicativo de e-mail com tudo preenchido para <span data-email></span>.</p>
</form>
<div class="ok" id="sm-ok" hidden style="margin-top:14px">E-mail montado! Anexe as fotos e envie. Se o aplicativo de e-mail não abriu, <button class="btn btn-sec" id="sm-copiar" type="button" style="min-height:36px;padding:4px 12px">copie o texto do pedido</button> e envie para <a data-email href="mailto:contato@molderto.com">contato@molderto.com</a>.</div>
</div></section>
<script>
(function(){
  var f = document.getElementById('f-sm'), tipo = document.getElementById('s-tipo'), aut = document.getElementById('s-aut'), txt = '';
  var g = function(id){ return document.getElementById(id).value.trim(); };
  tipo.addEventListener('change', function(){ document.getElementById('campo-aut').style.opacity = tipo.value === 'privado' ? .5 : 1; });
  f.addEventListener('submit', function(e){
    e.preventDefault();
    var er = document.getElementById('sm-erro'), falta = [];
    if (!g('s-nome')) falta.push('nome'); if (!/.+@.+\\..+/.test(g('s-email'))) falta.push('e-mail');
    if (!g('s-prod')) falta.push('o que vai dentro'); if (!g('s-medint')) falta.push('medidas internas');
    if (tipo.value !== 'privado' && !aut.checked) falta.push('autorização para publicar no catálogo (ou escolha “Privado”)');
    if (falta.length) { er.hidden = false; er.textContent = 'Falta preencher: ' + falta.join(', ') + '.'; return; }
    er.hidden = true;
    var extras = Array.prototype.map.call(f.querySelectorAll('fieldset input:checked'), function(c){ return c.value; }).join(', ') || 'nada além da caixa';
    var tp = tipo.options[tipo.selectedIndex].text;
    txt = 'PEDIDO DE FACA SOB MEDIDA – MOLDERTO\\n\\n' +
      'Nome: ' + g('s-nome') + '\\nE-mail: ' + g('s-email') + '\\nTelefone: ' + (g('s-tel') || '-') + '\\n\\n' +
      'Produto (o que vai dentro): ' + g('s-prod') + '\\nMedidas do produto: ' + (g('s-medprod') || '-') + '\\n' +
      'Medidas internas desejadas (C x L x A mm): ' + g('s-medint') + '\\nVariações: ' + (g('s-var') || '-') + '\\n\\n' +
      'Material/gramatura: ' + (g('s-mat') || '-') + '\\nQuantidade: ' + (g('s-qtd') || '-') + '\\nImpressão: ' + g('s-imp') + '\\nFechamento: ' + g('s-fecha') + '\\n' +
      'Precisa de: ' + extras + '\\nReferência: ' + (g('s-ref') || '-') + '\\nPrazo: ' + (g('s-prazo') || '-') + '\\n\\n' +
      'Tipo de pedido: ' + tp + '\\nAutorizo publicar a estrutura no catálogo (sem meus dados nem arte): ' + (tipo.value === 'privado' ? 'não se aplica (privado)' : (aut.checked ? 'SIM' : 'não')) + '\\n\\n' +
      'Mais detalhes: ' + (g('s-obs') || '-') + '\\n\\n[Anexe fotos do produto com uma régua/fita métrica e de uma embalagem parecida]\\n';
    location.href = mtMailto('Pedido sob medida – ' + g('s-prod').slice(0, 60), txt);
    document.getElementById('sm-ok').hidden = false;
  });
  document.getElementById('sm-copiar').addEventListener('click', function(){ navigator.clipboard && navigator.clipboard.writeText(txt).then(function(){ document.getElementById('sm-copiar').textContent = 'Copiado!'; }); });
})();
</script>
''', active='/sob-medida')

# ---------------- Contato
page('contato.html', 'contato', 'Contato – Molderto', 'Fale com o Molderto: contato@molderto.com.',
     '''
<section style="padding-top:32px"><div class="wrap texto">
<h1>Contato</h1>
<p class="sub">Dúvidas, sugestões de modelos, problemas com algum arquivo ou parcerias com gráficas: escreva para nós.</p>
<p style="font-size:22px;font-weight:700;margin:20px 0"><a data-email href="mailto:contato@molderto.com">contato@molderto.com</a></p>
<p>Se for sobre um modelo específico, mande o código (ex.: MD-0001) e as medidas que você usou. Para pedir uma estrutura nova, use a página <a href="/sob-medida">Sob medida</a>.</p>
<p class="muted">Respondemos em dias úteis.</p>
</div></section>
''', active='/contato')

# ---------------- Termos
page('termos.html', 'termos', 'Termos de uso – Molderto', 'Termos de uso do site Molderto.',
     '''
<section style="padding-top:32px"><div class="wrap texto">
<h1>Termos de uso</h1>
<p class="muted">Versão de lançamento – 26 de novembro de 2026.</p>
<h2>1. O que é o Molderto</h2>
<p>O Molderto (molderto.com) oferece facas (dielines) de embalagem geradas por computador a partir das medidas informadas por você. As facas são desenhadas no seu próprio navegador.</p>
<h2>2. Uso gratuito</h2>
<p>Você pode ver, ajustar e baixar qualquer modelo com a marca d'água “molderto.com – versão gratuita”. Os arquivos gratuitos servem para avaliação, estudo e provas. Não é permitido remover a marca d'água.</p>
<h2>3. Assinatura</h2>
<p>A assinatura (R$ 29,90 por mês) libera o download sem marca d'água e o uso comercial das facas na produção das suas embalagens e das embalagens dos seus clientes. A assinatura é pessoal e pode ser cancelada a qualquer momento; o acesso continua até o fim do período pago. Durante o lançamento, o pagamento online está sendo ativado e as condições finais serão informadas antes da cobrança.</p>
<h2>4. O que não pode</h2>
<p>Não é permitido revender, redistribuir ou publicar os arquivos do Molderto como biblioteca ou banco de facas, nem copiar o site ou os geradores de forma automatizada.</p>
<h2>5. Sob medida</h2>
<p>Nos pedidos sob medida de R$ 5,00 (assinante) e R$ 14,99 (avulso), você autoriza, antes do pagamento, que a estrutura desenhada entre no catálogo do Molderto, sem os seus dados e sem a sua arte. No pedido privado (R$ 49,90) a estrutura não é publicada. O prazo e os detalhes são combinados por e-mail antes do pagamento.</p>
<h2>6. Responsabilidade</h2>
<p>As facas são testadas por regras automáticas, mas cada material, gráfica e máquina tem as suas tolerâncias. Antes de produzir em quantidade, faça sempre uma prova (impressão em 100% ou corte de teste) e confira as medidas com o seu produto. O Molderto não se responsabiliza por perdas de produção que uma prova teria evitado.</p>
<h2>7. Contato</h2>
<p>Dúvidas sobre estes termos: <a data-email href="mailto:contato@molderto.com">contato@molderto.com</a>. Estes termos seguem as leis do Brasil.</p>
</div></section>
''')

# ---------------- Privacidade
page('privacidade.html', 'privacidade', 'Privacidade – Molderto', 'Política de privacidade do Molderto (LGPD).',
     '''
<section style="padding-top:32px"><div class="wrap texto">
<h1>Privacidade</h1>
<p class="muted">Versão de lançamento – 26 de novembro de 2026. Em conformidade com a Lei Geral de Proteção de Dados (Lei 13.709/2018).</p>
<h2>O que coletamos</h2>
<ul>
<li><strong>Medidas e escolhas no gerador:</strong> ficam no seu navegador. A faca é desenhada no seu aparelho e não enviamos essas informações para nenhum servidor.</li>
<li><strong>Mensagens por e-mail:</strong> quando você entra na lista de assinantes ou pede uma faca sob medida, o site apenas monta a mensagem no seu aplicativo de e-mail. Recebemos o que você decidir enviar (nome, e-mail, telefone, detalhes e fotos do pedido).</li>
<li><strong>Sem cadastro, sem cookies de rastreamento e sem anúncios.</strong> O site é servido pela Cloudflare, que registra dados técnicos de acesso (como endereço IP) para segurança e funcionamento.</li>
</ul>
<h2>Para que usamos</h2>
<p>Usamos os dados enviados por e-mail só para responder, fazer o seu pedido e avisar sobre a assinatura que você pediu. Não vendemos nem compartilhamos os seus dados para marketing.</p>
<h2>Serviços de terceiros</h2>
<p>O site carrega fontes do Google Fonts e o motor do gerador (Pyodide) da rede jsDelivr. Quando o pagamento online for ativado, ele será feito por uma empresa de pagamentos, que tratará os dados de pagamento conforme a política dela; o Molderto não recebe números de cartão.</p>
<h2>Seus direitos</h2>
<p>Você pode pedir a qualquer momento acesso, correção ou exclusão dos seus dados e saber com quem foram compartilhados, escrevendo para <a data-email href="mailto:contato@molderto.com">contato@molderto.com</a>.</p>
<h2>Arte e arquivos dos clientes</h2>
<p>Fotos e artes enviadas em pedidos sob medida são usadas só para desenhar a sua faca e nunca são publicadas.</p>
</div></section>
''')

# ---------------- 404
page('404.html', '404', 'Página não encontrada – Molderto', 'Página não encontrada.',
     '<section><div class="wrap" style="text-align:center"><h1>Página não encontrada</h1><p class="sub" style="margin:0 auto 20px">O endereço pode ter mudado.</p><a class="btn btn-pri" href="/catalogo">Ver o catálogo</a></div></section>')

# sitemap e robots
urls = ['/', '/catalogo', '/sob-medida', '/precos', '/assinar', '/contato', '/termos', '/privacidade']
open(os.path.join(SITE, 'sitemap.xml'), 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
    ''.join('<url><loc>%s%s</loc></url>\n' % (DOM, u) for u in urls) + ''.join('<url><loc>%s/faca/%s-%s</loc></url>\n' % (DOM, m['id'].lower(), m['s']) for m in cat['modelos']) + ''.join('<url><loc>%s/estrutura/%s-%s</loc></url>\n' % (DOM, e['c'].lower(), e['s']) for e in cat['estruturas']) + '</urlset>\n')
open(os.path.join(SITE, 'robots.txt'), 'w').write('User-agent: *\nAllow: /\nSitemap: %s/sitemap.xml\n' % DOM)
open(os.path.join(SITE, '_headers'), 'w').write('/py/*\n  Cache-Control: public, max-age=3600\n/thumbs/*\n  Cache-Control: public, max-age=86400\n/mockups/*\n  Cache-Control: public, max-age=86400\n/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n')
print('ok')

# ---------------- páginas por categoria (SEO): /facas/<slug>
import unicodedata, re as _re
def _slug(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()
    return _re.sub(r'[^a-z0-9]+', '-', s).strip('-')
INTRO = {
 'Sacolas': 'Facas de sacola de papel com fundo quadrado, fole lateral e reforço no topo, com furos para cordão, alça vazada ou sem alça.',
 'Tampa encaixada': 'Caixas de cartão com tampa encaixada (reta ou reversa), fundo 1-2-3, fundo automático, tampa e fundo e modelos para pendurar. As mais usadas em cosméticos, farmácia e presentes.',
 'Gaveta': 'Caixas tipo gaveta com luva, gaveta de parede dupla em papelão e luvas/cintas com meia-lua ou visor.',
 'Caixas de envio': 'Caixas de correio (mailer) em papelão ondulado, sem cola, com tampa articulada e travas: ideais para e-commerce e kits.',
 'Bandejas': 'Bandejas de parede dupla sem cola e bandejas de cantos colados, para kits, doces e expositores.',
 'Alimentos': 'Caixas de pizza, caixas de hambúrguer, copos de batata frita e pipoca, cones de papel, caixas de doces com tampa articulada, berços para doces e caixa fatia de bolo.',
 'Papelão ondulado': 'Caixas de papelão ondulado padrão FEFCO: 0201 (a caixa de mudança/expedição), 0200 aberta, 0204 abas centrais e 0301 tampa e fundo.',
 'Envelopes': 'Envelopes para cartões e convites e pastas com bolso para documentos, cardápios e certificados.',
 'Formatos especiais': 'Tags, divisórias em grade, cofrinho, cachepô e caixas poligonais (hexagonal, octogonal, pentagonal).',
 'Caixa surpresa': 'Caixa explosão (caixa surpresa) de 1 a 3 camadas, com tampa, para presentes e fotos.',
 'Display de balcão': 'Displays de balcão em papelão com frente rebaixada e testeira para expor produtos no caixa.',
 'Travesseiro': 'Caixas travesseiro (pillow box) com vinco curvo e uma só colagem, para bijuterias, brindes, lembrancinhas e cartões-presente.',
}
E_ = {e['c']: e for e in cat['estruturas']}
os.makedirs(os.path.join(SITE, 'facas'), exist_ok=True)
cat_urls = []
for c in cat['categorias']:
    sl = _slug(c); cat_urls.append('/facas/' + sl)
    ests = [e for e in cat['estruturas'] if e['cat'] == c]
    mods = [m for m in cat['modelos'] if m['cat'] == c]
    el = ''.join('<a class="card" href="/estrutura/%s"><div class="img"><img loading="lazy" alt="" width="600" height="600" src="/mockups/%s.webp"></div><div class="txt"><strong>%s</strong><div class="med">Medida livre</div><div class="cod">%s%s</div></div></a>'
                 % (e['c'].lower() + '-' + e['s'], e['c'], html.escape(e['pt']), e['c'], (' · ' + html.escape(e['norma'])) if e['norma'] else '') for e in ests)
    ml = ''.join('<li><a href="/faca/%s">%s</a> <span class="muted">– %s × %s × %s mm</span></li>'
                 % (m['id'].lower() + '-' + m['s'], html.escape(m['pt']), *(('%g' % m[k]).replace('.', ',') for k in ('C', 'L', 'A'))) for m in mods)
    faq = [('As medidas são internas?', 'Sim. Você informa comprimento, largura e altura internos em milímetros e o gerador soma a espessura do material nos vincos.'),
           ('Quais arquivos eu recebo?', 'SVG e PDF em escala 1:1, com corte, vinco e cola em camadas separadas, área segura da arte e formato mínimo de folha.'),
           ('Posso usar de graça?', "Sim, para ver, ajustar e baixar com marca d'água (prova e avaliação). Para baixar sem marca d'água e usar na produção, assine."),
           ('Não achei a medida ou o formato que preciso.', 'Use qualquer estrutura com medida livre ou peça uma faca sob medida.')]
    faq_html = ''.join('<h3>%s</h3><p>%s</p>' % (html.escape(q), html.escape(a)) for q, a in faq)
    ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in faq]}, ensure_ascii=False)
    page('facas/%s.html' % sl, 'facas/' + sl, 'Facas de %s – modelos em SVG e PDF | Molderto' % c.lower(),
         '%s %d modelos prontos e %d estruturas com medida livre. Baixe a faca em SVG e PDF, escala 1:1.' % (INTRO.get(c, ''), len(mods), len(ests)),
         f'''
<section style="padding-top:28px"><div class="wrap">
<div class="migalha"><a href="/catalogo">Catálogo</a> › {html.escape(c)}</div>
<h1 style="margin-top:10px">Facas de {html.escape(c.lower())}</h1>
<p class="sub">{html.escape(INTRO.get(c, ''))}</p>
<div class="btns" style="margin:18px 0 8px"><a class="btn btn-pri" href="/catalogo?cat={urllib.parse.quote(c)}">Ver no catálogo com busca</a><a class="btn btn-sec" href="/sob-medida">Pedir sob medida</a></div>
<h2 style="margin-top:34px">Estruturas com medida livre ({len(ests)})</h2>
<div class="grade-cards">{el}</div>
<h2 style="margin-top:34px">Modelos prontos ({len(mods)})</h2>
<ul class="lista-modelos">{ml}</ul>
<div class="texto" style="margin-top:34px"><h2>Perguntas frequentes</h2>{faq_html}</div>
</div></section>
<script type="application/ld+json">{ld}</script>
''', active='/catalogo')
open(os.path.join(SITE, 'sitemap.xml'), 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
    ''.join('<url><loc>%s%s</loc></url>\n' % (DOM, u) for u in urls + cat_urls) + ''.join('<url><loc>%s/faca/%s-%s</loc></url>\n' % (DOM, m['id'].lower(), m['s']) for m in cat['modelos']) +
    ''.join('<url><loc>%s/estrutura/%s-%s</loc></url>\n' % (DOM, e['c'].lower(), e['s']) for e in cat['estruturas']) + '</urlset>\n')
print('categorias ok')

# ---------------- páginas estáticas por modelo e estrutura (SEO): /faca/<id>-<slug>, /estrutura/<E>-<slug>
def _mm(n): return ('%g' % n).replace('.', ',')
for d_ in ('faca', 'estrutura'): os.makedirs(os.path.join(SITE, d_), exist_ok=True)
POR_E = {}
for m in cat['modelos']: POR_E.setdefault(m['e'], []).append(m)
def _corpo(nome, sub, catg, sel, extra):
    b = MODELO_BODY.replace('<a id="m-cat" href="/catalogo">…</a>', '<a id="m-cat" href="/facas/%s">%s</a>' % (_slug(catg), html.escape(catg)))
    b = b.replace('<span id="m-nome">…</span>', '<span id="m-nome">%s</span>' % html.escape(nome))
    b = b.replace('<h1 id="t-nome">Carregando…</h1>', '<h1 id="t-nome">%s</h1>' % html.escape(nome))
    b = b.replace('<p class="muted" id="t-sub" style="margin:0"></p>', '<p class="muted" id="t-sub" style="margin:0">%s</p>' % html.escape(sub))
    b = b.replace('<div class="barra-cel"', extra + '\n<div class="barra-cel"', 1)
    return '<script>window.MOLDERTO_SEL=%s;</script>\n' % json.dumps(sel) + b
def _lista(ms):
    return '<ul class="lista-modelos">' + ''.join('<li><a href="/faca/%s-%s">%s</a> <span class="muted">– %s × %s × %s mm</span></li>' % (x['id'].lower(), x['s'], html.escape(x['pt']), _mm(x['C']), _mm(x['L']), _mm(x['A'])) for x in ms) + '</ul>'
n_f = 0
for m in cat['modelos']:
    e = E_[m['e']]; dims = '%s × %s × %s mm' % (_mm(m['C']), _mm(m['L']), _mm(m['A']))
    url = 'faca/%s-%s' % (m['id'].lower(), m['s'])
    viz = [x for x in POR_E.get(m['e'], []) if x['id'] != m['id']][:12]
    vtxt = (' Variação: ' + ', '.join('%s = %s' % (k, v) for k, v in m['v'].items()) + '.') if m['v'] else ''
    sobre = f"""<section class="seo-modelo"><div class="wrap texto" style="margin-top:40px">
<h2>Sobre esta faca</h2>
<p>Faca (dieline) de <strong>{html.escape(m['pt'].lower())}</strong> com medidas internas de {dims} (comprimento × largura × altura), feita na estrutura {e['c']} – {html.escape(e['pt'])}{(' (' + html.escape(e['norma']) + ')') if e['norma'] else ''}. Material sugerido: {html.escape(m['mat'])}.{html.escape(vtxt)}</p>
<p>Você pode mudar as medidas e a espessura acima: a faca é redesenhada na hora, com corte, vinco e aba de cola em camadas separadas, e baixada em SVG ou PDF em escala 1:1, pronta para a gráfica, a plotter de recorte ou a mesa de corte. Em inglês: <em>{html.escape(m['en'])} dieline</em>.</p>
<p><a href="/estrutura/{e['c'].lower()}-{e['s']}">Ver a estrutura {html.escape(e['pt'].lower())} com medida livre</a> · <a href="/facas/{_slug(m['cat'])}">Mais facas de {html.escape(m['cat'].lower())}</a></p>
{('<h2>Outros modelos desta estrutura</h2>' + _lista(viz)) if viz else ''}
</div></section>"""
    ld = json.dumps({'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': 1, 'name': 'Catálogo', 'item': DOM + '/catalogo'},
        {'@type': 'ListItem', 'position': 2, 'name': m['cat'], 'item': DOM + '/facas/' + _slug(m['cat'])},
        {'@type': 'ListItem', 'position': 3, 'name': m['pt'], 'item': DOM + '/' + url}]}, ensure_ascii=False)
    page(url + '.html', url, '%s – faca %s em SVG e PDF | Molderto' % (m['pt'], dims.replace(' × ', '×')),
         'Faca de %s (%s), estrutura %s. Ajuste as medidas e baixe a faca em SVG e PDF, escala 1:1, corte e vinco separados.' % (m['pt'].lower(), dims, e['pt'].lower()),
         _corpo(m['pt'], '%s · %s – %s%s' % (m['id'], e['c'], e['pt'], (' (' + e['norma'] + ')') if e['norma'] else ''), m['cat'], {'id': m['id']}, sobre + '<script type="application/ld+json">' + ld + '</script>'),
         scripts=('/assets/previa3d.js', '/assets/modelo.js'), active='/catalogo'); n_f += 1
for e in cat['estruturas']:
    url = 'estrutura/%s-%s' % (e['c'].lower(), e['s'])
    ms = POR_E.get(e['c'], [])
    sobre = f"""<section class="seo-modelo"><div class="wrap texto" style="margin-top:40px">
<h2>Sobre esta estrutura</h2>
<p><strong>{html.escape(e['pt'])}</strong>{(' (' + html.escape(e['norma']) + ')') if e['norma'] else ''} com medida livre: informe comprimento, largura e altura internos em milímetros e a espessura do material, e a faca é desenhada na hora. Baixe em SVG ou PDF em escala 1:1, com corte, vinco e cola separados. Em inglês: <em>{html.escape(e['en'])}</em>.</p>
<p><a href="/facas/{_slug(e['cat'])}">Mais facas de {html.escape(e['cat'].lower())}</a></p>
{('<h2>Modelos prontos nesta estrutura (%d)</h2>' % len(ms) + _lista(ms)) if ms else ''}
</div></section>"""
    page(url + '.html', url, 'Faca de %s com medida livre – SVG e PDF | Molderto' % e['pt'].lower(),
         'Gerador de faca de %s%s: escolha as medidas, veja o desenho na hora e baixe em SVG e PDF, escala 1:1.' % (e['pt'].lower(), (' (' + e['norma'] + ')') if e['norma'] else ''),
         _corpo(e['pt'], '%s – %s%s' % (e['c'], e['pt'], (' (' + e['norma'] + ')') if e['norma'] else ''), e['cat'], {'e': e['c']}, sobre),
         scripts=('/assets/previa3d.js', '/assets/modelo.js'), active='/catalogo'); n_f += 1
print('paginas estaticas', n_f)
