# -*- coding: utf-8 -*-
"""E0054 - Saquinho de papel sem alca (fundo quadrado SOS, fole nas laterais, boca reta ou serrilhada).
Mesmo corpo/fundo da sacola E0001 (aprovada pelo Paulo), sem reforco e sem alca: saquinho de pao, pao de queijo,
pastel, cookies, pipoca, bijuteria, lembrancinha. Variacoes: visor na frente (acetato por dentro), boca serrilhada, recorte de polegar.
C x L x A = medida do saquinho montado (largura x fole x altura). Papel kraft/offset 80 a 120 g (t = 0,15 mm).
Uso: python E0054_saquinho_papel.py C L A [t] [--var boca=reta|serrilhada] [--var visor=nao|retangular] [--var dedo=sim|nao]"""
import math
from molderto import Structure, Piece, R, rect, rrect, cli
from molderto_pecas import cola_recuada, recorte_meia_lua

CODE, SLUG = 'E0054', 'saquinho_papel'
SIZES = [(90, 50, 170), (120, 70, 220), (160, 90, 280)]


def _topo_serrilhado(x0, x1, y, passo=6.0, prof=3.0):
    """Pontos do topo (da direita para a esquerda): dentes de 90 graus com PASSO FIXO de 6 mm (lamina zigue-zague de linha);
    a sobra do comprimento vira patamar plano (>= 1 mm) nas 2 pontas do painel -> o vinco do fole termina num patamar, nunca no vertice do V."""
    w = x1 - x0
    n = max(1, int((w - 2.0) // passo))
    pl = (w - n * passo) / 2
    pts = [(R(x1), R(y))]
    for i in range(n, 0, -1):
        xa = x0 + pl + i * passo
        pts.append((R(xa), R(y)))
        pts.append((R(xa - passo / 2), R(y + prof)))
    pts.append((R(x0 + pl), R(y)))
    pts.append((R(x0), R(y)))
    return pts


def build(C, L, A, t=0.15, boca='reta', visor='nao', dedo='sim'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert C >= 60 and L >= 30 and A >= 80 and L <= C, 'minimos: C 60, L 30, A 80 mm; L <= C'
    assert boca in ('reta', 'serrilhada') and visor in ('nao', 'retangular') and dedo in ('sim', 'nao')
    Wc = R(C + t); Wl = R(L + t); h2 = R(Wl / 2)
    Hh = R(A + t)
    G = R(min(18.0, h2 - 3.0))
    S = R(h2)                     # abas do fundo (Frente e foles) = L/2
    B = R(h2 + 15.0)              # aba do fundo do Verso = L/2 + 15 (15 mm de cola sobre a aba da Frente)
    prof = 3.0 if boca == 'serrilhada' else 0.0
    st = Structure(CODE, SLUG, 'Saquinho de papel (fundo quadrado, sem alca)', 'Paper pouch bag (square bottom, no handle)', 'Sacolas',
                   'saco de fundo quadrado (SOS) sem alca',
                   {'C': C, 'L': L, 'A': A}, t, 'Papel kraft ou offset 80 a 120 g (alimento: papel proprio para contato / kraft branco)',
                   {'boca': boca, 'visor': visor, 'dedo': dedo},
                   ['Fibra do papel paralela a altura A. Vincar todas as linhas azuis (inclusive as diagonais do fole, que servem para o saquinho dobrar achatado).'] +
                   (['Visor: colar o acetato/filme (janela + 8 mm de sobra em volta) por DENTRO da Frente antes de fechar o corpo.'] if visor != 'nao' else []) +
                   ['Passar cola na aba de cola e fechar o corpo: a aba gruda por dentro da 2a metade do fole direito.',
                    'Fundo (saquinho de boca para baixo): dobrar as abas dos foles, depois a aba do Verso (a faixa verde fica para fora); passar cola na faixa verde e baixar a aba da Frente por cima (15 mm de sobreposicao). Prensar.' + (' Saquinho grande (L >= 80): 2 pontos de cola em cada aba de fole por baixo da aba do Verso.' if L >= 80 else ''),
                    'Para achatar: empurrar os foles para dentro pelo vinco central; o fundo dobra pelas diagonais sobre o Verso.',
                    'Fechar depois de cheio: dobrar a boca 2 vezes e grampear, ou usar adesivo/etiqueta de lacre' + (' (o recorte de polegar fica a mostra com a boca dobrada; para alimento fechado prefira dedo=nao).' if dedo == 'sim' else '.')])
    pc = Piece('saquinho', 'Saquinho', 'Pouch bag')
    x = [0, Wc, Wc + h2, Wc + Wl, 2 * Wc + Wl, 2 * Wc + Wl + h2, 2 * Wc + 2 * Wl - t]
    nm = [('V', 'Verso', 'Back', 90), ('LE1', 'Fole esquerdo (1a metade)', 'Left gusset (half 1)', 90), ('LE2', 'Fole esquerdo (2a metade)', 'Left gusset (half 2)', 0),
          ('F', 'Frente', 'Front', 90), ('LD1', 'Fole direito (1a metade)', 'Right gusset (half 1)', 90), ('LD2', 'Fole direito (2a metade)', 'Right gusset (half 2)', 0)]
    for i, (k, pt, en, ang) in enumerate(nm):
        par = None if i == 0 else nm[i - 1][0]
        xa, xb = x[i], x[i + 1]
        if boca == 'serrilhada':
            pts = [(xa, 0), (xb, 0)] + _topo_serrilhado(xa, xb, Hh, prof=prof)
            cov = rect(xa, 0, xb, Hh)
        else:
            pts = rect(xa, 0, xb, Hh); cov = None
        pc.add(k, pt, en, 'face', pts, par, ([(xa, 0), (xa, Hh)] if i else None), ang, cover=cov)
    # aba de cola: base em 45 graus (nao cruza a diagonal do fole), topo 1 mm abaixo da boca (nao aparece na boca)
    yg = R(Hh - 1.0)
    ch2 = R(min(4.0, G * 0.3))
    gp = [(0, 2.0), (-G, R(G + 2.0)), (-G, R(yg - ch2)), (0, yg)]
    pc.add('COLA', 'Aba de cola', 'Glue flap', 'glue', gp, 'V', [(0, 2.0), (0, yg)], 90)
    gc = cola_recuada(gp, [(0, 2.0), (0, yg)])
    pc.glue.append({'panel': 'COLA', 'target': 'LD2', 'poly': gc, 'lado': 'frente', 'nota': 'cola no lado impresso da aba; gruda por dentro da 2a metade do fole direito'})
    pc.no_art.append({'poly': gc, 'motivo': 'cola', 'tipo': 'proibido'})
    # fundo (igual a E0001)
    pc.add('BV', 'Fundo (aba do Verso, com cola)', 'Bottom (back flap, glued)', 'flap', rect(0, -B, Wc, 0), 'V', [(0, 0), (Wc, 0)], 90)
    pc.add('BF', 'Fundo (aba da Frente)', 'Bottom (front flap)', 'flap', rect(x[3], -S, x[4], 0), 'F', [(x[3], 0), (x[4], 0)], 90)
    ch = R(min(4.0, S * 0.2))
    for k1, k2, i in (('LE1', 'LE2', 1), ('LD1', 'LD2', 4)):
        xa, xm, xb = x[i], x[i + 1], x[i + 2]
        a1, b1 = R(xa + 2.0), R(xb - 2.0)
        pts = [(a1, 0), (b1, 0)] + ([(b1, -S + ch), (b1 - ch, -S)] if i == 4 else [(b1, -S)]) + [(a1, -S)]
        pc.add('B' + k1[:2], 'Fundo (aba do fole)', 'Bottom (gusset flap)', 'flap', pts, k1, [(a1, 0), (xm, 0)], 90)
        pc.vincos_extra.append({'id': 'v_fundo_' + k2, 'pts': [(xm, 0), (b1, 0)], 'nota': 'aba do fole presa tambem na 2a metade'})
        pc.no_art.append({'poly': [(xa, 0), (xb, 0), (xm, h2)], 'motivo': 'diagonais de achatar no pe do fole (so cor, sem texto)', 'tipo': 'evitar_texto'})
        pc.vincos_extra.append({'id': 'v_diag_' + k1, 'pts': [(xa, 0), (xm, h2)], 'nota': 'vinco de achatar (fica plano com o saquinho aberto)'})
        pc.vincos_extra.append({'id': 'v_diag_' + k2, 'pts': [(xb, 0), (xm, h2)], 'nota': 'vinco de achatar (fica plano com o saquinho aberto)'})
        pc.no_art.append({'poly': pts, 'motivo': 'aba do fundo escondida', 'tipo': 'escondido_aceita_sangria'})
    gb = rect(3.0, -B + 1.0, Wc - 3.0, -S - 1.0)
    pc.glue.append({'panel': 'BV', 'target': 'BF', 'poly': gb, 'lado': 'frente', 'nota': 'cola no lado impresso da aba do Verso (fica para fora); a aba da Frente gruda por cima'})
    pc.no_art.append({'poly': gb, 'motivo': 'cola do fundo', 'tipo': 'proibido'})
    pc.so_cor += ['BF', 'BV']
    # recorte de polegar no topo da Frente
    xf0, xf1 = x[3], x[4]; cxf = (xf0 + xf1) / 2
    rd = 0.0
    if dedo == 'sim':
        rd = R(min(15.0, 0.13 * C + 3))
        p = pc.panels['F']
        if p.cover is None: p.cover = rect(xf0, 0, xf1, Hh)
        p.pts = recorte_meia_lua(p.pts, cxf, Hh, rd, 2.0)
        pc.no_art.append({'poly': [(R(cxf + (rd + 0.5) * math.cos(k * math.pi / 20)), R(Hh - (rd + 0.5) * math.sin(k * math.pi / 20))) for k in range(21)], 'motivo': 'recorte de polegar', 'tipo': 'proibido'})
        pc.checks.append(('recorte de polegar <= 15% da altura', rd, min(rd, 0.15 * Hh), 0.01))
    # visor na Frente: faixa de logo em cima (abaixo do polegar) e base de 25 mm
    if visor == 'retangular':
        m = R(max(12.0, 0.16 * Wc))
        y0 = R(max(25.0, 0.16 * Hh)); y1 = R(min(0.55 * Hh, Hh - 25.0 - 6.0 - 20.0))
        vp = rrect(xf0 + m, y0, xf1 - m, y1, 4.0)
        pc.extra_cuts.append({'pts': vp, 'closed': True, 'nome': 'visor'})
        pc.no_art.append({'poly': vp, 'motivo': 'visor (abertura; acetato colado por dentro com 8 mm de sobra)', 'tipo': 'proibido'})

    # (banca arte) faixa da boca (~25 mm, dobrada/grampeada) = evitar_texto em todas as faces do corpo
    pc.no_art.append({'poly': rect(0, R(Hh - 25.0), x[6], R(Hh + prof)), 'motivo': 'boca dobrada/grampeada (25 mm do topo): so cor, sem logo/texto', 'tipo': 'evitar_texto'})
    al = None
    if visor == 'retangular':     # (banca arte) logo centrada entre o visor e a faixa da boca
        ya_, yb_ = R(y1 + 3.0), R(Hh - 25.0 - 3.0)
        hl = R(yb_ - ya_); wl = R(min(Wc - 2 * m, 3 * hl))
        al = [(R(cxf - wl / 2), ya_), (R(cxf + wl / 2), ya_), (R(cxf + wl / 2), yb_), (R(cxf - wl / 2), yb_)]
        pc.checks.append(('area da logo entre visor e boca >= 12 mm', min(hl, 12.0), 12.0, 0.01))
    for k in ('V', 'F'):
        pc.art.append({'panel': k, 'up3d': (0, 1, 0), 'principal': k == 'F', 'area_logo': al if k == 'F' else None,
                       'nota': ('frente; logo entre o visor e a boca' if (k == 'F' and visor != 'nao') else '') + '; 25 mm do topo = boca dobrada (sem texto)'})
    for k in ('LE1', 'LE2', 'LD1', 'LD2'):
        pc.art.append({'panel': k, 'up3d': (0, 1, 0), 'nota': 'fole: as 2 metades formam a lateral; evitar texto sobre o vinco central e sobre as diagonais do pe'})
    pc.box = {'bbox': (0, Wc, 0, R(Hh + prof), -Wl, 0), 'faces': ['x0', 'x1', 'y0', 'z0', 'z1'], 'bbox_cobertura': (0, Wc, 0, Hh, -Wl, 0)}
    pc.checks += [('vinco a vinco C = C + t', Wc, C + t, 0.01), ('fole vinco a vinco = L + t (2 metades)', 2 * h2, L + t, 0.01),
                  ('aba do Verso cobre a aba da Frente em 15 mm', B - S, 15.0, 0.01),
                  ('largura planificada = G + 2(C+t) + 2(L+t) - t', x[6] + G, G + 2 * Wc + 2 * Wl - t, 0.01),
                  ('altura planificada = B + A + t (+ dente)', pc.bounds()[3] - pc.bounds()[1], B + Hh + prof, 0.01)]
    pc.cotas_h = [(-G, 0, '%g' % G), (0, x[1], '%g' % Wc), (x[1], x[3], '%g' % Wl), (x[3], x[4], '%g' % Wc), (x[4], x[6], '%g' % (x[6] - x[4]))]
    pc.cotas_v = [(-B, -S, '%g' % (B - S)), (-S, 0, '%g' % S), (0, Hh, '%g' % Hh)]
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
