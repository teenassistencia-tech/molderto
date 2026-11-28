# -*- coding: utf-8 -*-
"""E0005 - Caixa de fundo automatico (crash lock / auto bottom) com tampa encaixada. Familia ECMA A60.
O fundo e colado na producao; a caixa fica achatada e, ao abrir, o fundo arma sozinho. Cartao.
Uso: python E0005_fundo_automatico.py C L A [t] [--var visor=retangular|redondo] [--var trava=nao]"""
from molderto import Structure, Piece, R, fillet, cli
from molderto_pecas import corpo_tubo, fecho_tampa, visor as add_visor

CODE, SLUG = 'E0005', 'fundo_automatico'
SIZES = [(70, 50, 100), (100, 70, 140), (140, 90, 200)]


def build(C, L, A, t=0.4, visor='nao', trava='sim'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert C >= 45 and L >= 35 and A >= L * 0.75 + 10 and L <= C, 'minimos: C 45, L 35; L <= C; A >= 0,75 L + 10 (o fundo dobra para dentro do corpo)'
    Hh = R(A + 3 * t)                       # 1 camada no fundo + aba de po em cima + 1t de folga de altura
    st = Structure(CODE, SLUG, 'Caixa de fundo automatico com tampa encaixada', 'Crash lock (auto bottom) box with tuck top', 'Tampa encaixada', 'ECMA A60.20 (fundo automatico)',
                   {'C': C, 'L': L, 'A': A}, t, 'Cartao duplex/triplex 300 a 350 g', {'visor': visor, 'trava': trava},
                   ['Vincar todas as linhas azuis, inclusive as duas diagonais do fundo (vincar bem: elas dobram 180 graus).',
                    'Dobrar as 4 abas do fundo para dentro, encostadas nas paredes. Voltar as duas abinhas de cola pelas diagonais (ficam viradas para o meio).',
                    'Passar cola no verso das duas abinhas (tracejado verde) e na aba de cola lateral.',
                    'Fechar o corpo achatado dobrando nos vincos Verso/Lateral esquerda e Frente/Lateral direita: cada abinha gruda na aba grande vizinha (area verde "recebe cola") e a aba lateral gruda por dentro da Lateral direita. Deixar secar achatada.',
                    'Para usar: abrir a caixa - o fundo desce e trava sozinho. Colocar o produto e fechar o topo.'])
    pc = Piece('caixa', 'Caixa', 'Box')
    yh = R(t)                               # abas grandes ficam 1 camada por dentro das laterais
    lv = {'V': yh, 'F': yh, 'LE': 0.0, 'LD': 0.0}
    tv = {'V': Hh, 'F': Hh, 'LE': R(Hh - t), 'LD': R(Hh - t)}
    xs, Wc, Wl, G = corpo_tubo(pc, C, L, t, lv, tv, chanfro_base=2.0)
    f = fecho_tampa(pc, xs, Wc, Wl, C, L, t, 'V', Hh, +1, '1', trava != 'nao', ('Tampa', 'Lid'), (0, 0, 1))
    ec = R(max(5, min(15, 0.18 * L))); ov = R(max(6, 0.08 * L))
    dl = R(L / 2 + ec); dsh = R(L / 2 - ec + ov); ds = R(L / 2 - ec)
    # abas grandes (Verso e Frente): metade longa a esquerda (lado livre), metade curta a direita (lado que recebe a abinha).
    # No meio, 0,4 mm de folga para cada lado (as duas metades longas nao raspam ao armar) e raio no canto do gancho.
    for pid, xa, xb in (('FV', xs[0], xs[1]), ('FF', xs[2], xs[3])):
        xm = (xa + xb) / 2
        p = [(xa, yh)] + ([(xa, 0.0)] if pid == 'FF' else []) + [(xa + 0.5, yh - dl), (xm - 0.4, yh - dl), (xm - 0.4, yh - dsh), (xb - 0.5, yh - dsh), (xb, 0.0), (xb, yh)]
        n = len(p)
        pc.add(pid, 'Fundo (aba grande)', 'Bottom main flap', 'flap', fillet(p, {n - 6: 2, n - 5: 2, n - 4: 1.5, n - 3: 2}), 'V' if pid == 'FV' else 'F', [(xa, yh), (xb, yh)], 90)
    # abas laterais: triangulo vincado na parede + abinha de cola pela diagonal de 45 graus.
    # A diagonal parte do canto Verso/Lateral esquerda e do canto Frente/Lateral direita (longe da emenda e da aba de cola).
    # Caixa ARMADA: a abinha fica aberta (0 grau), no mesmo plano do triangulo, colada por baixo da aba grande.
    # Caixa ACHATADA: a diagonal dobra 180 graus.
    for sid, xc, W, tgt in (('LE', xs[1], Wl, 'FV'), ('LD', xs[3], R(xs[4] - xs[3]), 'FF')):
        tri = [(0, 0), (W - 0.5, 0), (W - 0.5 - ds, ds), (ds, ds)]
        tab = [(0, 0), (ds, ds), (0.45 * ds, ds), (max(2.0, 0.18 * ds), 0.45 * ds)]   # (28/11, banca corte) borda da abinha a >= 20 graus da aba grande (antes V de refugo de 6-17 graus na quina)
        M = lambda pts: [(R(xc + u), R(-v)) for u, v in pts]
        pc.add('FT' + sid, 'Fundo (lateral)', 'Bottom side flap', 'flap', M(tri), sid, [(xc, 0.0), (R(xc + W - 0.5), 0.0)], 90)
        tp = M(tab)
        pc.add('FC' + sid, 'Cola', 'Glue tab', 'glue', tp, 'FT' + sid, [(xc, 0.0), (R(xc + ds), R(-ds))], 0)
        rec = [(R(xc - v), R(yh - u)) for u, v in tab]      # pouso real: distancia ao canto <-> profundidade trocadas
        pc.glue.append({'panel': 'FC' + sid, 'target': tgt, 'poly': tp, 'lado': 'verso', 'recebe': rec, 'angulo_achatada': -180,
                        'nota': 'cola no VERSO (lado sem impressao) da abinha; ela gruda no lado impresso da aba grande vizinha, na area "recebe cola" (sem tinta, verniz ou laminacao ali). Dobra da diagonal: 0 grau com a caixa armada, 180 graus achatada.'})
        pc.no_art.append({'poly': tp, 'motivo': 'cola', 'tipo': 'proibido'}); pc.no_art.append({'poly': rec, 'motivo': 'recebe cola (sem tinta/verniz/laminacao)', 'tipo': 'proibido'})
    pc.so_cor += ['FV', 'FF', 'FTLE', 'FTLD']
    if visor != 'nao': add_visor(pc, xs, yh, Hh, visor)
    for kk in ('F', 'V', 'LE', 'LD'):
        pc.art.append({'panel': kk, 'up3d': (0, 1, 0), 'principal': kk == 'F'})
    pc.box = {'bbox': (0, Wc, 0, Hh, -Wl, 0), 'faces': ['x0', 'x1', 'y0', 'y1', 'z0', 'z1']}
    pc.checks.append(('altura vinco a vinco (Verso/Frente) = A + 3t - t', Hh - yh, A + 2 * t, 0.01))
    pc.checks.append(('abas grandes: longa + curta = L + trespasse', dl + dsh, L + ov, 0.01))
    pc.checks.append(('abinha de cola cabe na metade curta: ds + t <= curta', min(ds + t, dsh), ds + t, 0.01))
    pc.checks.append(('fundo cabe dobrado dentro do corpo: longa < A', min(dl, A - 2), dl, 0.01))
    pc.cotas_h = [(-G, 0, '%g' % G), (0, xs[1], '%g' % Wc), (xs[1], xs[2], '%g' % Wl), (xs[2], xs[3], '%g' % Wc), (xs[3], xs[4], '%g' % (xs[4] - xs[3]))]
    pc.cotas_v = [(yh - dl, yh, '%g' % dl), (yh, Hh, '%g' % (Hh - yh)), (Hh, Hh + f['Dl'], '%g' % f['Dl']), (Hh + f['Dl'], Hh + f['Dl'] + f['Tk'], '%g' % f['Tk'])]
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
