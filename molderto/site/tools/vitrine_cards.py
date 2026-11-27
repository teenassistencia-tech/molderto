# -*- coding: utf-8 -*-
"""MOLDERTO – vitrine: cards com a FOTO DA CAIXA MONTADA (mockups/<ID>.webp) + popularidade.
Usado por build_pages.py e build_i18n.py. Rodar ordena_catalogo(site) ANTES dos builds (ordena catalogo.json por popularidade).
Ordem de popularidade = pedido do Paulo 27/11 (mais procuradas primeiro). Se o CATALOGO.csv ganhar a coluna 'popularidade' (1-5),
build_catalog pode gravar 'popn' em cada estrutura: ela vem antes desta lista."""
import html, json, os, re

# estruturas, da mais procurada para a menos (formas raras/técnicas no fim)
POP = ['E0040', 'E0010', 'E0008', 'E0041', 'E0039', 'E0001', 'E0002', 'E0003', 'E0007', 'E0026', 'E0021', 'E0022', 'E0032', 'E0006',
       'E0042', 'E0051', 'E0028', 'E0043', 'E0047', 'E0050', 'E0020', 'E0030', 'E0048',
       'E0005', 'E0004', 'E0011', 'E0038', 'E0044', 'E0046', 'E0035', 'E0036', 'E0013', 'E0027', 'E0018', 'E0014', 'E0017', 'E0019', 'E0049',
       'E0023', 'E0029', 'E0012', 'E0009', 'E0045', 'E0052', 'E0015', 'E0016', 'E0031', 'E0033', 'E0034', 'E0037', 'E0053', 'E0025', 'E0024']
# faixa "Mais procuradas" (estruturas com medida livre)
TOP = ['E0040', 'E0010', 'E0008', 'E0041', 'E0039', 'E0001', 'E0002', 'E0007', 'E0021', 'E0032']
# palavras de produto muito buscadas: o modelo sobe dentro da sua estrutura
QUENTES = ['hamb', 'burg', 'pizza', 'batata', 'pipoca', 'brigadeiro', 'doce', 'bolo', 'brownie', 'cookie', 'presente', 'e-commerce', 'envio', 'roupa',
           'camiseta', 'cosm', 'perfume', 'sabonete', 'vela', 'caneca', 'kit', 'trufa', 'cupcake', 'natal', 'pascoa', 'páscoa', 'lanche', 'delivery']
ORDEM_CATS = ['Alimentos', 'Caixas de envio', 'Sacolas', 'Tampa encaixada', 'Caixa surpresa', 'Gaveta', 'Travesseiro', 'Display de balcão',
              'Bandejas', 'Papelão ondulado', 'Envelopes', 'Formatos especiais']

SELO = {'pt': 'Arte criada com IA', 'en': 'AI-generated art', 'es': 'Arte creada con IA'}
LIVRE = {'pt': 'Medida livre', 'en': 'Any size', 'es': 'Medida libre'}
MAISP = {'pt': ('Mais procuradas', 'Os formatos que mais saem: toque para ajustar a medida e ver em 3D.'),
         'en': ('Most popular', 'The best-selling styles: tap to set your size and see it in 3D.'),
         'es': ('Más buscadas', 'Los formatos más usados: toque para ajustar la medida y verla en 3D.')}


def ordena_catalogo(site):
    f = os.path.join(site, 'catalogo.json')
    cat = json.load(open(f, encoding='utf-8'))
    rk = {c: i for i, c in enumerate(POP)}
    for e in cat['estruturas']:
        e['pop'] = (e.get('popn') and (6 - int(e['popn'])) * 100 or 0) + rk.get(e['c'], len(POP))
    pe = {e['c']: e['pop'] for e in cat['estruturas']}
    orig = {m['id']: i for i, m in enumerate(cat['modelos'])}
    def qm(m):
        n = m['pt'].lower()
        return 0 if any(w in n for w in QUENTES) else 1
    cat['estruturas'].sort(key=lambda e: e['pop'])
    cat['modelos'].sort(key=lambda m: (pe.get(m['e'], 999), qm(m), orig[m['id']]))
    for i, m in enumerate(cat['modelos']): m['pop'] = i
    cat['categorias'] = [c for c in ORDEM_CATS if c in cat['categorias']] + [c for c in cat['categorias'] if c not in ORDEM_CATS]
    cat['top'] = [c for c in TOP if c in pe]
    json.dump(cat, open(f, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    return cat


def curto(nome):
    """nome curto para o card: tira o que vem entre parênteses"""
    return re.sub(r'\s*\(.*$', '', nome).strip() or nome


def mm(n, lang='pt'):
    s = '%g' % n
    return s if lang == 'en' else s.replace('.', ',')


def medida(x, lang='pt'):
    if 'id' not in x: return LIVRE[lang]
    if not x.get('L'): return '%s × %s mm' % (mm(x['C'], lang), mm(x['A'], lang))
    return '%s × %s × %s mm' % (mm(x['C'], lang), mm(x['L'], lang), mm(x['A'], lang))


def card(lang, x, href, nome, est_code=None):
    i = x.get('id') or x['c']
    e = est_code or x.get('e') or x['c']
    return ('<a class="card" href="%s"><div class="img"><img loading="lazy" decoding="async" width="600" height="600" alt="%s" src="/mockups/%s.webp" '
            'onerror="this.onerror=null;this.src=\'/thumbs/%s.svg\';this.classList.add(\'faca\')"><span class="selo-ia">%s</span></div>'
            '<div class="txt"><strong>%s</strong><div class="med">%s</div></div></a>') % (
        href, html.escape(nome), i, e, SELO[lang], html.escape(curto(nome)), medida(x, lang))


def grade(lang, itens):
    """itens: [(x, href, nome)]"""
    return '<div class="grade-cards">' + ''.join(card(lang, x, h, n) for x, h, n in itens) + '</div>'


def faixa_top(lang, cat, url_est, nome_est):
    E = {e['c']: e for e in cat['estruturas']}
    t, s = MAISP[lang]
    cards = ''.join(card(lang, E[c], url_est(E[c]), nome_est(E[c])) for c in (cat.get('top') or TOP) if c in E)
    return '<section class="mais-procuradas"><div class="wrap"><h2>%s</h2><p class="muted" style="margin:-4px 0 14px">%s</p><div class="grade-cards rolar">%s</div></div></section>' % (t, s, cards)


HERO = ['E0040', 'MD-0024', 'E0001', 'E0028']
HERO_ALT = {'pt': 'Caixas montadas com arte ilustrativa: hambúrguer, caixa com visor, sacola e caixa explosão',
            'en': 'Assembled boxes with sample artwork: burger box, window box, paper bag and explosion box',
            'es': 'Cajas armadas con arte ilustrativo: hamburguesa, caja con visor, bolsa y caja explosión'}


def hero(lang):
    """mosaico de 4 caixas montadas no lugar do desenho da faca (a vitrine mostra a caixa)"""
    return '<div class="hero-caixas" role="img" aria-label="%s">%s<span class="selo-ia">%s</span></div>' % (
        HERO_ALT[lang], ''.join('<img src="/mockups/%s.webp" alt="" width="600" height="600"%s>' % (i, '' if k < 2 else ' loading="lazy"') for k, i in enumerate(HERO)), SELO[lang])


if __name__ == '__main__':
    import sys
    c = ordena_catalogo(sys.argv[1]); print('ordenado:', len(c['estruturas']), 'estruturas,', len(c['modelos']), 'modelos; categorias:', c['categorias'][:4], '…')
