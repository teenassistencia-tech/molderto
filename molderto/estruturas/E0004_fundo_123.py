# -*- coding: utf-8 -*-
"""E0004 - Caixa de fundo 1-2-3 (fundo de engate / snap lock bottom) com tampa encaixada. Familia ECMA A60.
Fundo sem cola que trava em 3 movimentos: (1) aba grande do Verso, (2) as duas abas laterais, (3) aba da Frente,
cuja lingua passa pela boca da aba 1 e prende com as orelhas por dentro. Cartao.
Uso: python E0004_fundo_123.py C L A [t] [--var visor=retangular|redondo] [--var trava=nao]"""
from molderto import Structure, Piece, R, fillet, cli
from molderto_pecas import corpo_tubo, fecho_tampa, visor as add_visor, H1, SH

CODE, SLUG = 'E0004', 'fundo_123'
SIZES = [(80, 60, 100), (100, 80, 150), (150, 100, 200)]


def build(C, L, A, t=0.4, visor='nao', trava='sim'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert C >= 50 and L >= 35 and A >= 40 and L <= 1.6 * C, 'minimos: C 50, L 35, A 40 mm; L ate 1,6 x C'
    Hh = R(A + 4 * t)                       # 2 camadas de aba no fundo + aba de po em cima + 1t de folga de altura
    st = Structure(CODE, SLUG, 'Caixa de fundo 1-2-3 com tampa encaixada', 'Snap lock (1-2-3) bottom box with tuck top', 'Tampa encaixada', 'fundo 1-2-3 / snap lock (padrao de mercado, familia ECMA A60)',
                   {'C': C, 'L': L, 'A': A}, t, 'Cartao duplex/triplex 300 a 350 g', {'visor': visor, 'trava': trava},
                   ['Vincar todas as linhas azuis.', 'Passar cola na aba de cola e fechar o corpo.',
                    'Fundo, passo 1: dobrar para dentro a aba grande do Verso (a que tem a boca no meio).',
                    'Passo 2: dobrar as duas abas laterais por cima dela.',
                    'Passo 3: dobrar a aba da Frente e empurrar a lingua pela boca ate as orelhas passarem e travarem por dentro.',
                    'Colocar o produto e fechar o topo: abas de po, tampa e lingueta.',
                    'Aviso: fundo sem cola, para produto leve (ate cerca de 0,5 a 1 kg em cartao 350 g). Produto pesado: usar o fundo automatico (E0005).'])
    pc = Piece('caixa', 'Caixa', 'Box')
    yh, ys = R(2 * t), R(t)
    lv = {'V': yh, 'F': 0.0, 'LE': ys, 'LD': ys}
    tv = {'V': Hh, 'F': Hh, 'LE': R(Hh - t), 'LD': R(Hh - t)}
    xs, Wc, Wl, G = corpo_tubo(pc, C, L, t, lv, tv)
    f = fecho_tampa(pc, xs, Wc, Wl, C, L, t, 'V', Hh, +1, '1', trava != 'nao', ('Tampa', 'Lid'), (0, 0, 1))
    e = f['e']
    dA = R(0.70 * L); dR = R(0.45 * L); wr = R(0.40 * C); k = R(max(8, 0.2 * L)); ch = 3.0
    orelha = 3.0 if C < 120 else 4.5       # quanto cada orelha passa da boca
    we = R(wr + 2 * orelha); wn = R(wr - 3)  # pescoco 1,5 mm mais estreito de cada lado (nao monta no raio da boca)
    dB = R(dR - 1.5)                       # boca 1,5 mm mais funda que o ombro do fundo 3: espaco para o pescoco subir as camadas
    # 1 - aba grande do Verso (fica por dentro)
    xc = Wc / 2
    p1 = [(0, yh), (Wc, yh), (Wc, ys), (Wc - e, ys - H1), (Wc - e, yh - dA), (xc + wr / 2, yh - dA), (xc + wr / 2, yh - dB),
          (xc - wr / 2, yh - dB), (xc - wr / 2, yh - dA), (e, yh - dA), (e, yh - H1)]
    pc.add('F1', 'Fundo 1', 'Bottom flap 1', 'flap', fillet(p1, {4: 3, 5: 1.5, 6: 1.0, 7: 1.0, 8: 1.5, 9: 3}), 'V', [(0, yh), (Wc, yh)], 90)
    # 2 - abas laterais
    ds = R(min(0.28 * C, 0.6 * L, (Wc - wr) / 2 - 1 - e)); cm = R(ds - SH)
    for sid in ('LE', 'LD'):
        if sid == 'LE': x_r, su, W, shared = xs[1], 1, Wl, True
        else: x_r, su, W, shared = xs[4], -1, R(xs[4] - xs[3]), False
        um = R(0.55 * W)
        cm = R(ds - 2.0)
        assert 0.8 + cm < um - 2, 'aba lateral do fundo nao cabe (caixa estreita demais)'
        wf = R(W - 1.5)   # (28/11, revisao geral - corte) termina 1,5 mm antes da quina da Frente: sem lasca de 0,4 mm entre a aba e o chanfro do Fundo 3
        can = [(0, 0), (0.8, 2.0), (0.8 + cm, ds), (um, ds), (wf, 0)]
        can = fillet(can, {len(can) - 2: 2.0})
        pts = [(R(x_r + su * u), R(ys - v)) for u, v in can]
        pc.add('F2' + sid, 'Fundo 2', 'Bottom flap 2', 'flap', pts, sid, [(x_r, ys), (R(x_r + su * wf), ys)], 90)
    # 3 - aba da Frente com lingua e orelhas (fica por fora)
    Rf = R(Wl - dR); xa, xb = xs[2], xs[3]; xm = (xa + xb) / 2
    p3 = [(xa, 0), (xb, 0), (xb - e, -H1), (xb - e, -Rf), (xm + we / 2, -Rf), (xm + we / 2, -(Rf + k - ch)), (xm + we / 2 - ch, -(Rf + k)),
          (xm - we / 2 + ch, -(Rf + k)), (xm - we / 2, -(Rf + k - ch)), (xm - we / 2, -Rf), (xa + e, -Rf), (xa + e, -H1)]
    pc.add('F3', 'Fundo 3', 'Bottom flap 3', 'flap', fillet(p3, {3: 3, 10: 3, 6: 1.5, 7: 1.5}), 'F', [(xa, 0), (xb, 0)], 90)
    for sg in (1, -1):
        pc.extra_cuts.append({'pts': [(R(xm + sg * we / 2), -Rf), (R(xm + sg * wn / 2), -Rf)], 'closed': False, 'nome': 'fenda da trava'})
    pc.so_cor += ['F1', 'F2LE', 'F2LD', 'F3']
    if visor != 'nao': add_visor(pc, xs, 0.0, Hh, visor)
    for kk in ('F', 'V', 'LE', 'LD'):
        pc.art.append({'panel': kk, 'up3d': (0, 1, 0), 'principal': kk == 'F'})
    pc.box = {'bbox': (0, Wc, 0, Hh, -Wl, 0), 'faces': ['x0', 'x1', 'y0', 'y1', 'z0', 'z1']}
    pc.checks.append(('altura vinco a vinco (Frente) = A + 4t', Hh, A + 4 * t, 0.01))
    pc.checks.append(('lingua do fundo 3 nao passa do fundo: Rf + k < L', Rf + k, min(Rf + k, L - 2), 0.01))
    pc.checks.append(('orelhas passam da boca (3 mm por lado; 4,5 se C >= 120)', (we - wr) / 2, orelha, 0.01))
    pc.checks.append(('pescoco folga 1,5 mm por lado na boca', (wr - wn) / 2, 1.5, 0.01))
    pc.checks.append(('fundo 1 + corpo do fundo 3 cobrem a profundidade: dA + Rf >= L + t', max(dA + Rf, Wl), dA + Rf, 0.01))
    pc.cotas_h = [(-G, 0, '%g' % G), (0, xs[1], '%g' % Wc), (xs[1], xs[2], '%g' % Wl), (xs[2], xs[3], '%g' % Wc), (xs[3], xs[4], '%g' % (xs[4] - xs[3]))]
    pc.cotas_v = [(-(Rf + k), 0, '%g' % (Rf + k)), (0, Hh, '%g' % Hh), (Hh, Hh + f['Dl'], '%g' % f['Dl']), (Hh + f['Dl'], Hh + f['Dl'] + f['Tk'], '%g' % f['Tk'])]
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
