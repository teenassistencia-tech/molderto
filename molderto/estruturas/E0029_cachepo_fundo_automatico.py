# -*- coding: utf-8 -*-
"""E0029 - Cachepo / caixa aberta de fundo automatico (crash lock, sem tampa). Familia ECMA A60 (topo aberto).
Corpo colado de 4 paineis; o fundo e colado na producao e arma sozinho. Topo reto ou com borda dobrada para dentro
(acabamento e rigidez). Para vaso/muda, kit presente, porta-talheres, porta-lapis, cesta de doces. Cartao.
C x L x A = medida interna (A do fundo armado ate a borda).
Uso: python E0029_cachepo_fundo_automatico.py C L A [t] [--var borda=nao|dobrada]"""
from molderto import Structure, Piece, R, fillet, rect, cli
from molderto_pecas import corpo_tubo, cola_recuada

CODE, SLUG = 'E0029', 'cachepo_fundo_automatico'
SIZES = [(70, 70, 70), (100, 100, 100), (140, 120, 130)]


def build(C, L, A, t=0.4, borda='nao'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert C >= 45 and L >= 35 and A >= L * 0.75 + 10 and L <= C, 'minimos: C 45, L 35; L <= C; A >= 0,75 L + 10 (o fundo dobra para dentro do corpo)'
    Hh = R(A + 2 * t)                       # 1 camada no fundo + 1t de folga de altura (sem tampa)
    hb = R(max(12, min(25, 0.15 * A))) if borda == 'dobrada' else 0
    st = Structure(CODE, SLUG, 'Cachepo / caixa aberta de fundo automatico', 'Open top crash lock box (planter sleeve / gift basket)', 'Formatos especiais',
                   'ECMA A60 (fundo automatico), topo aberto',
                   {'C': C, 'L': L, 'A': A}, t, 'Cartao duplex/triplex 300 a 350 g' + (' (para vaso: plastificado ou com saquinho por dentro)'), {'borda': borda},
                   ['Vincar todas as linhas azuis, inclusive as duas diagonais do fundo (vincar bem: elas dobram 180 graus).'] +
                   (['Dobrar a borda de cima 180 graus para dentro em todas as 4 paredes e colar (cola no verso da borda, tracejado verde), antes de fechar o corpo.'] if hb else []) +
                   ['Dobrar as 4 abas do fundo para dentro, encostadas nas paredes. Voltar as duas abinhas de cola pelas diagonais (ficam viradas para o meio).',
                    'Passar cola no verso das duas abinhas (tracejado verde) e na aba de cola lateral.',
                    'Fechar o corpo achatado dobrando nos vincos Verso/Lateral esquerda e Frente/Lateral direita: cada abinha gruda na aba grande vizinha (area "recebe cola") e a aba lateral gruda por dentro da Lateral direita. Deixar secar achatada.',
                    'Para usar: abrir - o fundo desce e trava sozinho.'])
    pc = Piece('caixa', 'Caixa', 'Box')
    yh = R(t)
    lv = {'V': yh, 'F': yh, 'LE': 0.0, 'LD': 0.0}
    tv = {'V': Hh, 'F': Hh, 'LE': Hh, 'LD': Hh}
    xs, Wc, Wl, G = corpo_tubo(pc, C, L, t, lv, tv, chanfro_base=2.0)
    # ---- fundo automatico (identico a E0005 aprovada)
    ec = R(max(5, min(15, 0.18 * L))); ov = R(max(6, 0.08 * L))
    dl = R(L / 2 + ec); dsh = R(L / 2 - ec + ov); ds = R(L / 2 - ec)
    for pid, xa, xb in (('FV', xs[0], xs[1]), ('FF', xs[2], xs[3])):
        xm = (xa + xb) / 2
        p = [(xa, yh)] + ([(xa, 0.0)] if pid == 'FF' else []) + [(xa + 0.5, yh - dl), (xm - 0.4, yh - dl), (xm - 0.4, yh - dsh), (xb - 0.5, yh - dsh), (xb, 0.0), (xb, yh)]
        n = len(p)
        pc.add(pid, 'Fundo (aba grande)', 'Bottom main flap', 'flap', fillet(p, {n - 6: 2, n - 5: 2, n - 4: 1.5, n - 3: 2}), 'V' if pid == 'FV' else 'F', [(xa, yh), (xb, yh)], 90)
    for sid, xc, W, tgt in (('LE', xs[1], Wl, 'FV'), ('LD', xs[3], R(xs[4] - xs[3]), 'FF')):
        tri = [(0, 0), (W - 0.5, 0), (W - 0.5 - ds, ds), (ds, ds)]
        tab = [(0, 0), (ds, ds), (0.45 * ds, ds), (max(2.0, 0.18 * ds), 0.45 * ds)]   # (28/11, banca corte) borda da abinha a >= 20 graus da aba grande (antes V de refugo de 6-17 graus na quina)
        M = lambda pts: [(R(xc + u), R(-v)) for u, v in pts]
        pc.add('FT' + sid, 'Fundo (lateral)', 'Bottom side flap', 'flap', M(tri), sid, [(xc, 0.0), (R(xc + W - 0.5), 0.0)], 90)
        tp = M(tab)
        pc.add('FC' + sid, 'Cola', 'Glue tab', 'glue', tp, 'FT' + sid, [(xc, 0.0), (R(xc + ds), R(-ds))], 0)
        rec = [(R(xc - v), R(yh - u)) for u, v in tab]
        pc.glue.append({'panel': 'FC' + sid, 'target': tgt, 'poly': tp, 'lado': 'verso', 'recebe': rec, 'angulo_achatada': -180,
                        'nota': 'cola no VERSO (lado sem impressao) da abinha; gruda no lado impresso da aba grande vizinha, na area "recebe cola" (sem tinta, verniz ou laminacao). Diagonal: 0 grau armada, 180 graus achatada.'})
        pc.no_art.append({'poly': tp, 'motivo': 'cola', 'tipo': 'proibido'}); pc.no_art.append({'poly': rec, 'motivo': 'recebe cola (sem tinta/verniz/laminacao)', 'tipo': 'proibido'})
    pc.so_cor += ['FV', 'FF', 'FTLE', 'FTLD']
    # ---- borda dobrada 180 graus para dentro (cada parede tem a sua; pontas recuadas t + 0,5 e chanfro de 45 graus junto ao vinco)
    if hb:
        r0 = R(t + 0.5); c = 1.5
        segs = {'V': (xs[0], xs[1]), 'LE': (xs[1], xs[2]), 'F': (xs[2], xs[3]), 'LD': (xs[3], xs[4])}
        nm = {'V': 'verso', 'LE': 'lateral esquerda', 'F': 'frente', 'LD': 'lateral direita'}
        for k, (xa, xb) in segs.items():
            a, b = R(xa + r0), R(xb - r0)
            pts = [(a + c, Hh), (b - c, Hh), (b, Hh + c), (b, Hh + hb), (a, Hh + hb), (a, Hh + c)]
            pc.add('BD' + k, 'Borda (' + nm[k] + ')', 'Fold-in rim', 'reforco', pts, k, [(a + c, Hh), (b - c, Hh)], 180)
            pc.so_cor.append('BD' + k)
            gb = cola_recuada(pts, [(a + c, Hh), (b - c, Hh)], 2.0)    # (banca r6: vinco) borda solta volta a abrir: cola no verso, recuada 2 mm do vinco
            pc.glue.append({'panel': 'BD' + k, 'target': k, 'poly': gb, 'lado': 'verso',
                            'nota': 'cola no VERSO da borda; gruda no lado de dentro (sem impressao) da parede. Dobrar e colar a borda ANTES de fechar o corpo achatado.'})
        # (banca r6: corte) aba de cola lateral termina abaixo da borda dobrada (nao empilha parede + aba + borda no canto da emenda)
        cp = pc.panels['COLA']; ys = [y for _, y in cp.pts]; yb_, yt_ = min(ys), max(ys)
        ytn = R(Hh - hb - 1.0); G_ = -min(x for x, _ in cp.pts); ch = R(min(4.0, G_ * 0.3))
        y2 = [y for x, y in cp.pts if x < -0.01]
        gp = [(0, yb_), (-G_, min(y2)), (-G_, R(ytn - ch)), (0, ytn)]
        cp.pts = [(R(x), R(y)) for x, y in gp]; cp.axis = [(0, yb_), (0, ytn)]
        g0 = [g for g in pc.glue if g['panel'] == 'COLA'][0]
        old_poly = g0['poly']; g0['poly'] = cola_recuada(gp, [(0, yb_), (0, ytn)])
        for na in pc.no_art:
            if na['poly'] == old_poly: na['poly'] = g0['poly']
    for kk in ('F', 'V', 'LE', 'LD'):
        a_ = {'panel': kk, 'up3d': (0, 1, 0), 'principal': kk == 'F'}
        if hb:   # a borda dobrada cobre a faixa de cima por dentro, nao por fora: arte externa inteira vale
            a_['nota'] = 'a borda dobrada fica por DENTRO; a faixa de %g mm da borda aparece olhando de cima (so cor)' % hb
        pc.art.append(a_)
    pc.box = {'bbox': (0, Wc, 0, Hh, -Wl, 0), 'faces': ['x0', 'x1', 'y0', 'z0', 'z1']}
    pc.checks.append(('altura vinco a vinco (Verso/Frente) = A + t', Hh - yh, A + t, 0.01))
    pc.checks.append(('abas grandes: longa + curta = L + trespasse', dl + dsh, L + ov, 0.01))
    pc.checks.append(('abinha de cola cabe na metade curta: ds + t <= curta', min(ds + t, dsh), ds + t, 0.01))
    pc.checks.append(('fundo cabe dobrado dentro do corpo: longa < A', min(dl, A - 2), dl, 0.01))
    pc.cotas_h = [(-G, 0, '%g' % G), (0, xs[1], '%g' % Wc), (xs[1], xs[2], '%g' % Wl), (xs[2], xs[3], '%g' % Wc), (xs[3], xs[4], '%g' % (xs[4] - xs[3]))]
    pc.cotas_v = [(yh - dl, yh, '%g' % dl), (yh, Hh, '%g' % (Hh - yh))] + ([(Hh, Hh + hb, '%g' % hb)] if hb else [])
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
