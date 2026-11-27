# -*- coding: utf-8 -*-
"""E0017 - Caixa de abas coladas (tipo caixa de cereal / seal end, ECMA A40). Cartao.
Topo e fundo: 2 abas de po (laterais), aba interna (Verso) e aba externa (Frente) colada por cima da interna.
Uso: alimentos secos, cereal, biscoito, sabao em po, kits (envio lacrado). C x L x A = interna.
Uso: python E0017_caixa_abas_coladas.py C L A [t] [--var visor=nao|retangular|redondo]"""
from molderto import Structure, Piece, R, rect, fillet, cli
from molderto_pecas import corpo_tubo, cola_recuada, visor as add_visor

CODE, SLUG = 'E0017', 'caixa_abas_coladas'
SIZES = [(80, 30, 120), (150, 50, 200), (200, 70, 280)]


def _fecho(pc, xs, Wc, Wl, t, yF, dr, suf, up):
    """yF = vinco da aba externa (Frente); aba interna (Verso) vinca 1t para dentro; abas de po 2t para dentro."""
    Y = lambda y0, v: R(y0 + dr * v)
    yV = R(yF - dr * t); yD = R(yF - dr * 2 * t)
    nome = ('topo', 'top') if dr > 0 else ('fundo', 'bottom')
    # aba externa (Frente): largura cheia, comprimento ate a face do Verso (Wl - 0,5)
    Lo = R(Wl - 0.5)
    xa, xb = xs[2], xs[3]
    po = fillet([(xa, Y(yF, 0)), (xb, Y(yF, 0)), (xb, Y(yF, Lo)), (xa, Y(yF, Lo))], {2: 2.0, 3: 2.0})
    pc.add('AE' + suf, 'Aba externa do ' + nome[0], 'Outer ' + nome[1] + ' flap', 'face', po, 'F', [(xa, yF), (xb, yF)], 90,
           cover=rect(xa, Y(yF, 0), xb, Y(yF, Lo)))   # raio de 2 mm nos cantos livres e so acabamento (cobertura conta o retangulo)
    # aba interna (Verso): recuada 1 mm de cada lado, para 2t + 1 mm antes da Frente
    Li = R(Wl - 2 * t - 1.0)
    va, vb = R(xs[0] + 1.0), R(xs[1] - 1.0)
    pi = fillet([(va, Y(yV, 0)), (vb, Y(yV, 0)), (vb, Y(yV, Li)), (va, Y(yV, Li))], {2: 2.0, 3: 2.0})
    pc.add('AI' + suf, 'Aba interna do ' + nome[0], 'Inner ' + nome[1] + ' flap', 'flap', pi, 'V', [(va, yV), (vb, yV)], 90)
    m = 3.0
    gpoly = rect(va + m, min(Y(yV, 2.0 + t), Y(yV, Li - m)), vb - m, max(Y(yV, 2.0 + t), Y(yV, Li - m)))
    pc.glue.append({'panel': 'AI' + suf, 'target': 'AE' + suf, 'poly': gpoly, 'lado': 'frente',
                    'nota': 'cola (hot-melt/PVA) no lado impresso da aba interna, sem verniz; a aba externa da Frente gruda por cima'})
    pc.no_art.append({'poly': gpoly, 'motivo': 'cola', 'tipo': 'proibido'})
    pc.no_art.append({'poly': pi, 'motivo': 'aba interna (escondida sob a aba externa)', 'tipo': 'escondido_aceita_sangria'})
    # abas de po: largura do lateral menos 1 mm de cada lado, chanfro de 45 graus nos 2 cantos livres
    Dd = R(min(Wc / 2 - 2.0, 0.9 * Wl, 60.0))
    for sid, xl, xr in (('LE', xs[1], xs[2]), ('LD', xs[3], xs[4])):
        a, b = R(xl + 1.5), R(xr - 1.5)        # (rodada 4, corte) recuo 1,5 mm: sem lasca de refugo de 1 mm junto das abas maiores
        c = R(min(0.3 * (b - a), Dd - 2.0, 10.0))
        pd = fillet([(a, Y(yD, 0)), (b, Y(yD, 0)), (b - c, Y(yD, Dd)), (a + c, Y(yD, Dd))], {2: 2.0, 3: 2.0})
        pc.add('AP' + suf + sid, 'Aba de po', 'Dust flap', 'dust', pd, sid, [(a, yD), (b, yD)], 90)
        pc.no_art.append({'poly': pd, 'motivo': 'aba escondida (sob as abas maiores)', 'tipo': 'escondido_aceita_sangria'})
    pc.art.append({'panel': 'AE' + suf, 'up3d': up, 'nota': ('face do topo: de pe para quem olha a Frente' if dr > 0 else 'face do fundo: lida tombando a caixa para tras') + '; espaco curto (texto/lote)'})
    return {'Lo': Lo, 'Li': Li, 'Dd': Dd}


def build(C, L, A, t=0.4, visor='nao'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert C >= 30 and L >= 15 and A >= 40, 'minimos: C 30, L 15, A 40 mm'
    Hh = R(A + 5 * t)          # (rodada 4, vinco) Lateral vinco a vinco = A + t, como nas tampas encaixadas; Frente +2t em cada ponta
    st = Structure(CODE, SLUG, 'Caixa de abas coladas (tipo cereal)', 'Seal end carton (cereal box)', 'Tampa encaixada', 'ECMA A40 (seal end)',
                   {'C': C, 'L': L, 'A': A}, t, 'Cartao duplex/triplex 300 a 350 g (alimento: cartao com barreira ou saco interno)',
                   {'visor': visor},
                   ['Vincar todas as linhas azuis.', 'Passar cola na aba de cola e fechar o corpo: a aba gruda por dentro da Lateral direita.',
                    'Fundo: dobrar as 2 abas de po, depois a aba interna (do Verso); passar cola na area verde e baixar a aba externa (da Frente) por cima. Segurar 30 s.',
                    'Encher a caixa.', 'Topo: fechar do mesmo jeito (caixa lacrada; abre rasgando/descolando a aba externa do topo).'])
    pc = Piece('caixa', 'Caixa', 'Box')
    lv = {'V': t, 'F': 0.0, 'LE': 2 * t, 'LD': 2 * t}
    tv = {'V': R(Hh - t), 'F': Hh, 'LE': R(Hh - 2 * t), 'LD': R(Hh - 2 * t)}
    xs, Wc, Wl, G = corpo_tubo(pc, C, L, t, lv, tv)
    f = _fecho(pc, xs, Wc, Wl, t, Hh, +1, '1', (0, 0, 1))
    _fecho(pc, xs, Wc, Wl, t, 0.0, -1, '2', (0, 0, -1))
    if visor != 'nao': add_visor(pc, xs, 0.0, Hh, visor)
    for k in ('F', 'V', 'LE', 'LD'):
        pc.art.append({'panel': k, 'up3d': (0, 1, 0), 'principal': k == 'F'})
    pc.box = {'bbox': (0, Wc, 0, Hh, -Wl, 0), 'faces': ['x0', 'x1', 'y0', 'y1', 'z0', 'z1']}
    pc.checks.append(('altura vinco a vinco da Frente = A + 5t (Lateral = A + t)', Hh, A + 5 * t, 0.01))
    pc.checks.append(('Lateral vinco a vinco = A + t', pc.panels['LE'].poly.bounds[3] - pc.panels['LE'].poly.bounds[1], A + t, 0.01))
    pc.checks.append(('aba externa = L + t - 0,5 (ate a face do Verso)', f['Lo'], Wl - 0.5, 0.01))
    pc.checks.append(('aba interna = L - t - 1 (folga antes da Frente)', f['Li'], Wl - 2 * t - 1.0, 0.01))
    pc.checks.append(('altura planificada = A + 5t + 2 x aba externa', pc.bounds()[3] - pc.bounds()[1], Hh + 2 * f['Lo'], 0.01))
    pc.cotas_h = [(-G, 0, '%g' % G), (0, xs[1], '%g' % Wc), (xs[1], xs[2], '%g' % Wl), (xs[2], xs[3], '%g' % Wc), (xs[3], xs[4], '%g' % (xs[4] - xs[3]))]
    pc.cotas_v = [(-f['Lo'], 0, '%g' % f['Lo']), (0, Hh, '%g' % Hh), (Hh, Hh + f['Lo'], '%g' % f['Lo'])]
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
