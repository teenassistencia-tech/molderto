# -*- coding: utf-8 -*-
"""E0051 - Caixa milk (caixa de leite / gable top de festa). Cartao.
Corpo colado de 4 paredes com um vinco de ombro reto em volta. Acima do ombro: Frente e Verso viram telhados inclinados;
cada lateral vira o oitao REBAIXADO do caixa de leite: o triangulo central dobra para dentro e os 2 triangulos de canto
deitam por baixo dos telhados (vincos diagonais). No topo, a crista (aleta) de 4 camadas junta Frente + metades das
laterais + Verso; 2 furos alinhados recebem a fita (laco) ou um ilhos/colchete. Sem cola no topo (reabre).
Fundo: encaixado (tampa + lingueta) ou automatico (crash lock), igual a E0038.
C x L x A = medida interna do corpo (A = altura da parede ate o ombro). L <= C (o oitao entra L/2 de cada lado).
Uso: python E0051_caixa_milk.py C L A [t] [--var fundo=encaixado|automatico] [--var telhado=auto|mm]"""
import math
import numpy as np
from molderto import Structure, Piece, R, rect, fillet, circle, cli
from molderto_pecas import cola_recuada, fecho_tampa

CODE, SLUG = 'E0051', 'caixa_milk'
SIZES = [(50, 50, 80), (65, 65, 110), (68, 68, 130)]   # G cabe em A3 (297 x 420) e SRA3 (banca corte)
DFURO = 5.0      # furo da fita (5 mm: fita de cetim ate 10 mm franzida, cordao, ilhos 4-5 mm)


def _solve_angle(pc, pid, flat_pt, target):
    """Acha o angulo de dobra do painel pid que leva o ponto plano flat_pt ate target (3D). Busca grossa + refinamento."""
    p = pc.panels[pid]
    tgt = np.array(target, float)
    P = np.array([flat_pt[0], flat_pt[1], 0.0, 1.0])

    def err(a):
        p.angle = a
        T = pc.fold3d()[pid][0]
        return float(np.linalg.norm((T @ P)[:3] - tgt))
    best = min(((err(a), a) for a in np.arange(-180, 180.01, 2.0)), key=lambda v: v[0])
    lo, hi = best[1] - 2.0, best[1] + 2.0
    for _ in range(40):     # secao aurea
        m1 = lo + (hi - lo) * 0.382; m2 = lo + (hi - lo) * 0.618
        if err(m1) < err(m2): hi = m2
        else: lo = m1
    a = R((lo + hi) / 2)
    e = err(a)
    return a, e


def build(C, L, A, t=0.4, fundo='encaixado', telhado='auto'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert fundo in ('encaixado', 'automatico')
    assert 46 <= C <= 160 and 46 <= L <= 120 and L <= C and A >= 40, 'C 46 a 160; L 46 a 120 (L <= C; L >= 46 para a aba de cola da crista nao chegar ao furo); A >= 40'
    Wc = R(C + t); Wl = R(L + t)
    hr = R(0.5 * Wl if telhado == 'auto' else float(telhado))            # subida do telhado (45 graus no auto)
    assert 0.35 * Wl <= hr <= 0.8 * Wl, 'telhado entre 0,35 L e 0,8 L'
    st = Structure(CODE, SLUG, 'Caixa milk (caixa de leite de festa)', 'Milk carton box (gable top)', 'Formatos especiais',
                   'gable top de caixa de leite (oitao rebaixado + crista), fundo %s' % ('encaixado (ECMA A20)' if fundo == 'encaixado' else 'automatico (ECMA A60)'),
                   {'C': C, 'L': L, 'A': A, 'telhado_mm': hr}, t, 'Cartao duplex/triplex 300 a 350 g', {'fundo': fundo, 'telhado': telhado},
                   ['Fibra do cartao na horizontal. Vincar todas as linhas azuis, inclusive as diagonais do topo.',
                    'Pre-dobrar o topo antes de colar: ombro, diagonais dos oitoes (para dentro) e as dobras da crista (o vinco do meio da crista da lateral dobra para dentro, 180 graus).',
                    'Passar cola nas 3 abas de cola (verde: corpo, telhado e crista) e fechar o corpo: a do corpo gruda por dentro da Lateral direita; as do telhado e da crista dobram para dentro e grudam no canto e na meia crista da Lateral direita.' + (' Fundo automatico: ver passo 4.' if fundo == 'automatico' else ''),
                    ('Fundo: abas de po para dentro, tampa do fundo e lingueta por dentro da Frente.' if fundo == 'encaixado' else
                     'Fundo automatico: antes de fechar o corpo, voltar as abinhas de cola pelas diagonais e colar no verso (tracejado verde); colar o corpo achatado. Ao abrir, o fundo arma sozinho.'),
                    'Colocar o produto.',
                    'Topo: empurrar o meio de cada lateral para dentro (o triangulo do oitao afunda e os 2 triangulos de canto deitam por baixo dos telhados).',
                    'Juntar Frente e Verso em cima: a crista fica com 4 camadas nas pontas. Passar a fita pelos 2 furos e dar o laco (ou colocar ilhos/colchete).'])
    pc = Piece('caixa', 'Caixa', 'Box')
    x = [0, Wc, R(Wc + Wl), R(2 * Wc + Wl), R(2 * Wc + 2 * Wl - t)]
    auto = fundo == 'automatico'
    assert not auto or A >= 0.75 * L + 10, 'fundo automatico: A >= 0,75 L + 10'
    Hh = R(A + 3 * t)                    # ombro (igual nos 4 paineis: vinco reto em volta)
    bot = {'V': R(t), 'F': R(t), 'LE': 0.0, 'LD': 0.0} if auto else {'V': 0.0, 'F': 0.0, 'LE': R(t), 'LD': R(t)}
    nm = {'V': ('Verso', 'Back'), 'LE': ('Lateral esquerda', 'Left side'), 'F': ('Frente', 'Front'), 'LD': ('Lateral direita', 'Right side')}
    ids = ['V', 'LE', 'F', 'LD']
    for i, k in enumerate(ids):
        par = None if i == 0 else ids[i - 1]
        ax = None if not i else [(x[i], max(bot[k], bot[par])), (x[i], Hh)]
        pc.add(k, nm[k][0], nm[k][1], 'face', rect(x[i], bot[k], x[i + 1], Hh), par, ax, 90)
    # aba de cola na borda esquerda do Verso -> por dentro da Lateral direita
    G = R(max(8, min(15, 0.5 * L)))
    yb = R(max(bot['V'], bot['LD']) + 1.0); yt = R(Hh - 1.0)
    ch = R(min(4.0, G * 0.3))
    gp = [(0, yb), (-G, R(yb + (ch if not auto else G + 2.0))), (-G, R(yt - ch)), (0, yt)]
    pc.add('COLA', 'Aba de cola', 'Glue flap', 'glue', gp, 'V', [(0, yb), (0, yt)], 90)
    gc = cola_recuada(gp, [(0, yb), (0, yt)])
    pc.glue.append({'panel': 'COLA', 'target': 'LD', 'poly': gc, 'lado': 'frente', 'nota': 'cola no lado impresso da aba; gruda por dentro da Lateral direita'})
    pc.no_art.append({'poly': gc, 'motivo': 'cola', 'tipo': 'proibido'})
    # ---- telhados (Frente/Verso) e crista
    alpha = math.atan2(hr, Wl / 2)
    s = R(math.hypot(Wl / 2, hr) - t / 2)                                 # telhado vinco a vinco (para t/2 antes da cumeeira)
    h3 = math.sqrt(max(s * s - (Wl / 2) ** 2, 1.0))                       # subida real com o telhado de comprimento s
    fold_r = R(90 - math.degrees(alpha))
    f = R(max(18.0, min(24.0, 0.1 * Wc + 14)))                            # crista: furo O5 com ponte 8 mm ate o vinco e 5 mm ate a borda
    yS = R(Hh + s); yF = R(yS + f)
    for k, xa, xb in (('V', x[0], x[1]), ('F', x[2], x[3])):
        pc.add('TE' + k, 'Telhado ' + ('de tras' if k == 'V' else 'da frente'), 'Roof ' + ('back' if k == 'V' else 'front'), 'face',
               rect(xa, Hh, xb, yS), k, [(xa, Hh), (xb, Hh)], fold_r)
        pc.add('CR' + k, 'Crista', 'Top fin', 'handle', rect(xa, yS, xb, yF), 'TE' + k, [(xa, yS), (xb, yS)], -fold_r)
        pc.panels['CR' + k].label_dy = -6.5
    # ---- oitoes rebaixados (laterais acima do ombro): triangulo central + 2 triangulos de canto + 2 metades da crista
    for k, i in (('LE', 1), ('LD', 3)):
        xl, xr = x[i], x[i + 1]
        xm = R(xl + Wl / 2)
        pc.add('OT' + k, 'Oitao', 'Gable end', 'face', [(xl, Hh), (xr, Hh), (xm, yS)], k, [(xl, Hh), (xr, Hh)], 45)
        pc.add('CA' + k, 'Canto do oitao', 'Gable corner', 'dust', [(xl, Hh), (xm, yS), (xl, yS)], 'OT' + k, [(xl, Hh), (xm, yS)], 90)
        pc.add('CB' + k, 'Canto do oitao', 'Gable corner', 'dust', [(xr, Hh), (xr, yS), (xm, yS)], 'OT' + k, [(xm, yS), (xr, Hh)], 90)
        pc.add('KA' + k, 'Crista (meia lateral)', 'Fin (half side)', 'dust', rect(xl, yS, xm, yF), 'CA' + k, [(xl, yS), (xm, yS)], 90)
        pc.add('KB' + k, 'Crista (meia lateral)', 'Fin (half side)', 'dust', rect(xm, yS, xr, yF), 'CB' + k, [(xm, yS), (xr, yS)], 90)
        pc.panels['KA' + k].label_dy = -6.5; pc.panels['KB' + k].label_dy = -6.5   # nome abaixo do furo
        # vincos que fecham laco: dobra da crista da lateral ao meio e canto do oitao com o telhado vizinho
        pc.vincos_extra.append({'id': 'MK' + k, 'pts': [(xm, yS), (xm, yF)], 'nota': 'crista da lateral dobra ao meio (180 graus, para dentro)'})
        for pid in ('CA' + k, 'CB' + k, 'KA' + k, 'KB' + k):
            pc.no_art.append({'poly': pc.panels[pid].pts, 'motivo': 'fica escondido (por baixo do telhado / dentro da crista)', 'tipo': 'escondido_aceita_sangria'})
    # canto do oitao x telhado vizinho e meia crista x crista vizinha (dobras de 180 graus pelos vincos verticais)
    for xv in (x[1], x[2], x[3]):
        pc.vincos_extra.append({'id': 'VT%g' % xv, 'pts': [(xv, Hh), (xv, yS)], 'nota': 'canto do oitao deita por baixo do telhado (180 graus)'})
        pc.vincos_extra.append({'id': 'VC%g' % xv, 'pts': [(xv, yS), (xv, yF)], 'nota': 'meia crista da lateral encosta na crista (180 graus)'})
    # (banca 27/11 4h17, corte+vinco) costura Verso/Lateral direita colada tambem no telhado e na crista (como a caixa de leite real):
    # aba do telhado (do Telhado de tras, 180 graus) cola no canto CBLD; aba da crista (da Crista de tras, 180 graus) cola na meia crista KBLD.
    wcb = Wl / 2 - t                                   # largura do canto da Lateral direita na cumeeira
    g1 = R(min(G, 0.8 * wcb)); y0r = R(Hh + 2.0); k_ = 1.15 * s / wcb
    rp = [(0, y0r), (-g1, R(y0r + g1 * k_)), (-g1, R(yS - 1.0)), (0, R(yS - 1.0))]
    assert y0r + g1 * k_ < yS - 4, 'telhado curto para a aba de cola'
    pc.add('COLT', 'Aba de cola (telhado)', 'Glue flap (roof)', 'glue', rp, 'TEV', [(0, y0r), (0, R(yS - 1.0))], 180)
    gct = cola_recuada(rp, [(0, y0r), (0, R(yS - 1.0))])
    pc.glue.append({'panel': 'COLT', 'target': 'CBLD', 'poly': gct, 'lado': 'frente', 'nota': 'cola no lado impresso da aba; dobra 180 graus por dentro do Telhado de tras e gruda no canto do oitao da Lateral direita'})
    pc.no_art.append({'poly': gct, 'motivo': 'cola', 'tipo': 'proibido'})
    pc.no_art.append({'poly': rp, 'motivo': 'aba de cola escondida', 'tipo': 'escondido_aceita_sangria'})
    g2 = R(min(G, Wl / 4 - DFURO / 2 - 3.0))           # nao chega no furo da fita
    assert g2 >= 6, 'L pequeno para a aba de cola da crista'
    cp = [(0, R(yS + 1.0)), (-g2, R(yS + 1.0 + 1.5)), (-g2, R(yF - 2.5)), (0, R(yF - 1.0))]
    pc.add('COLK', 'Aba de cola (crista)', 'Glue flap (fin)', 'glue', cp, 'CRV', [(0, R(yS + 1.0)), (0, R(yF - 1.0))], 180)
    gck = cola_recuada(cp, [(0, R(yS + 1.0)), (0, R(yF - 1.0))])
    pc.glue.append({'panel': 'COLK', 'target': 'KBLD', 'poly': gck, 'lado': 'frente', 'nota': 'cola no lado impresso da aba; dobra 180 graus por dentro da Crista de tras e gruda na meia crista da Lateral direita'})
    pc.no_art.append({'poly': gck, 'motivo': 'cola', 'tipo': 'proibido'})
    pc.no_art.append({'poly': cp, 'motivo': 'aba de cola escondida', 'tipo': 'escondido_aceita_sangria'})
    # ---- fundo (igual E0038)
    if auto:
        ec = R(max(5, min(15, 0.18 * L))); ov = R(max(6, 0.08 * L))
        dl = R(L / 2 + ec); dsh = R(L / 2 - ec + ov); ds = R(L / 2 - ec); yh = R(t)
        for pid, xa, xb in (('FV', x[0], x[1]), ('FF', x[2], x[3])):
            xm_ = (xa + xb) / 2
            p = [(xa, yh)] + ([(xa, 0.0)] if pid == 'FF' else []) + [(xa + 0.5, yh - dl), (xm_ - 0.4, yh - dl), (xm_ - 0.4, yh - dsh), (xb - 2.0, yh - dsh), (xb - 2.0, yh)]
            n = len(p)
            pc.add(pid, 'Fundo (aba grande)', 'Bottom main flap', 'flap', fillet(p, {n - 5: 2, n - 4: 2, n - 3: 1.5, n - 2: 1.0}), 'V' if pid == 'FV' else 'F', [(xa, yh), (R(xb - 2.0), yh)], 90)
        for sid, xc, W, tgt in (('LE', x[1], Wl, 'FV'), ('LD', x[3], R(x[4] - x[3]), 'FF')):
            tri = [(0, 0), (W - 0.5, 0), (W - 0.5 - ds, ds), (ds, ds)]
            tab = [(0, 0), (ds, ds), (0.45 * ds, ds), (max(2.0, 0.18 * ds), 0.45 * ds)]   # (28/11, banca corte) borda da abinha a >= 20 graus da aba grande (antes V de refugo de 6-17 graus na quina)
            M = lambda pts: [(R(xc + u_), R(-v_)) for u_, v_ in pts]
            pc.add('FT' + sid, 'Fundo (lateral)', 'Bottom side flap', 'flap', M(tri), sid, [(xc, 0.0), (R(xc + W - 0.5), 0.0)], 90)
            tp = M(tab)
            pc.add('FC' + sid, 'Cola', 'Glue tab', 'glue', tp, 'FT' + sid, [(xc, 0.0), (R(xc + ds), R(-ds))], 0)
            rec = [(R(xc - v_), R(yh - u_)) for u_, v_ in tab]
            pc.glue.append({'panel': 'FC' + sid, 'target': tgt, 'poly': tp, 'lado': 'verso', 'recebe': rec, 'angulo_achatada': -180,
                            'nota': 'cola no VERSO da abinha; gruda na aba grande vizinha (area "recebe cola", sem verniz). Diagonal: 0 grau armada, 180 achatada.'})
            pc.no_art.append({'poly': tp, 'motivo': 'cola', 'tipo': 'proibido'}); pc.no_art.append({'poly': rec, 'motivo': 'recebe cola', 'tipo': 'proibido'})
        pc.so_cor += ['FV', 'FF', 'FTLE', 'FTLD']
        hbot = dl - yh
    else:
        fr = fecho_tampa(pc, x, Wc, Wl, C, L, t, 'V', 0.0, -1, '2', True, ('Fundo', 'Bottom'), (0, 0, -1))
        hbot = fr['Dl'] + fr['Tk']
    # ---- angulos do topo resolvidos pela geometria final (referencial: Verso em z = 0, caixa atras)
    pc.orient_axes()
    for k, i in (('LE', 1), ('LD', 3)):      # (27/11) vertice de 5 vincos no canto do ombro: a diagonal para 2 mm antes
        for pid, cx in (('CA' + k, x[i]), ('CB' + k, x[i + 1])):
            ax = pc.panels[pid].axis
            pc.panels[pid].vinco_recuo = (2.0, 2.0)   # (banca 27/11 4h17) para 2 mm antes do ombro E do apice (5 vincos nos 2 pontos)
    zr = -Wl / 2; yr = Hh + h3
    sides = {'LE': (x[1], Wc, -1.0), 'LD': (x[3], 0.0, 1.0)}     # x plano do canto esquerdo, x 3D da lateral, sentido para dentro
    errs = []
    for k, (xl, xs3, inw) in sides.items():
        xm = R(xl + Wl / 2); xr = x[ids.index(k) + 1]
        a, e = _solve_angle(pc, 'OT' + k, (xm, yS), (xs3 + inw * Wl / 2, yr, zr)); errs.append(e)
        for pid, pt in (('CA' + k, (xl, yS)), ('CB' + k, (xr, yS))):
            a, e = _solve_angle(pc, pid, pt, (xs3, yr, zr)); errs.append(e)
        for pid, pt in (('KA' + k, (xl, yF)), ('KB' + k, (xr, yF))):
            a, e = _solve_angle(pc, pid, pt, (xs3, yr + f, zr)); errs.append(e)
    # furos da fita: 2 furos (centro de cada meia crista: passam pelas 4 camadas), mapeados em todas as cristas
    f3 = pc.fold3d()
    yh3 = yr + 8.0 + DFURO / 2
    fins = ['CRV', 'CRF', 'KALE', 'KBLE', 'KALD', 'KBLD']
    nfuro = 0
    from shapely.geometry import Polygon as _P, Point as _Pt
    for hx in (R(Wl / 4), R(Wc - Wl / 4)):
        for pid in fins:
            T = f3[pid][0]
            q = np.linalg.inv(T) @ np.array([hx, yh3, zr, 1.0])
            if abs(q[2]) > t + 0.3: continue
            if _P(pc.panels[pid].pts).buffer(-(DFURO / 2 + 2.9)).contains(_Pt(q[0], q[1])):
                hole = circle(q[0], q[1], DFURO / 2, 32)
                pc.extra_cuts.append({'pts': hole, 'closed': True, 'nome': 'furo da fita'})
                pc.no_art.append({'poly': hole, 'motivo': 'furo da fita', 'tipo': 'proibido'})
                nfuro += 1
    assert nfuro == 8, 'furos da fita: esperado 8 (2 furos x 4 camadas), achou %d' % nfuro
    # (banca vinco 27/11 4h17) area que RECEBE a cola das abas do telhado/crista (face impressa do canto/meia crista): sem verniz/laminacao
    for g_ in [g for g in pc.glue if g['panel'] in ('COLT', 'COLK')]:
        Ta = f3[g_['panel']][0]; Tb = f3[g_['target']][0]
        q = [np.linalg.inv(Tb) @ Ta @ np.array([u, v, 0, 1.0]) for u, v in g_['poly']]
        rec = _P([(R(a[0]), R(a[1])) for a in q]).buffer(0).intersection(_P(pc.panels[g_['target']].pts))
        pc.no_art.append({'poly': [(R(a), R(b)) for a, b in rec.exterior.coords[:-1]], 'motivo': 'recebe cola (aba do telhado/crista): sem verniz nem laminacao; em cartao laminado usar fita dupla face', 'tipo': 'proibido'})
    # vincos de laco fecham no 3D
    from shapely.geometry import LineString as _L
    vmax = 0.0
    for v in pc.vincos_extra:
        ls = _L(v['pts'])
        donos = [kk for kk, pp in pc.panels.items() if ls.difference(_P(pp.pts).boundary.buffer(0.005)).length < 0.01]
        assert len(donos) == 2, (v['id'], donos)
        E = np.array([[xx, yy, 0, 1] for xx, yy in v['pts']]).T
        vmax = max(vmax, float(np.abs((f3[donos[0]][0] @ E)[:3] - (f3[donos[1]][0] @ E)[:3]).max()))
    # ---- caixa montada
    pl = {'V': ((0, 0, 1.0), 0.0), 'F': ((0, 0, -1.0), Wl), 'LE': ((1.0, 0, 0), Wc), 'LD': ((-1.0, 0, 0), 0.0), 'B': ((0, -1.0, 0), 0.0)}
    a3 = math.atan2(h3, Wl / 2)
    nV = (0.0, math.cos(a3), math.sin(a3)); nF = (0.0, math.cos(a3), -math.sin(a3))
    pl['TV'] = (nV, R(nV[1] * Hh))
    pl['TF'] = (nF, R(nF[1] * Hh + nF[2] * (-Wl)))
    ex = {'CRISTA': ((0, 0, 1.0), R(zr))}
    for k, (xl, xs3, inw) in sides.items():      # plano do oitao rebaixado: passa pelo ombro da lateral e pelo apice recuado L/2
        n = np.array([h3, -inw * Wl / 2, 0.0]); n /= np.linalg.norm(n)
        ex['OIT' + k] = (tuple(round(float(c), 6) for c in n), round(float(n @ np.array([xs3, Hh, 0.0])), 4))
    pc.box = {'bbox': (0, Wc, 0, R(yr + f), -Wl, 0), 'faces': [], 'fora_ok': fins + ['COLK'],
              'planos3d': {kk: (tuple(R(c) for c in n), R(d)) for kk, (n, d) in pl.items()},
              'planos_extra3d': ex,
              'faces3d': {'V': [(0, 0, 0), (Wc, 0, 0), (Wc, Hh, 0), (0, Hh, 0)],
                          'F': [(0, 0, -Wl), (Wc, 0, -Wl), (Wc, Hh, -Wl), (0, Hh, -Wl)],
                          'LE': [(Wc, 0, 0), (Wc, 0, -Wl), (Wc, Hh, -Wl), (Wc, Hh, 0)],
                          'LD': [(0, 0, 0), (0, 0, -Wl), (0, Hh, -Wl), (0, Hh, 0)],
                          'B': [(0, 0, 0), (Wc, 0, 0), (Wc, 0, -Wl), (0, 0, -Wl)],
                          'TV': [(0, Hh, 0), (Wc, Hh, 0), (Wc, yr, zr), (0, yr, zr)],
                          'TF': [(0, Hh, -Wl), (Wc, Hh, -Wl), (Wc, yr, zr), (0, yr, zr)]}}
    # ---- arte
    for k in ('F', 'V', 'LE', 'LD'):
        a_ = {'panel': k, 'up3d': (0, 1, 0), 'principal': k == 'F'}
        if k == 'F':
            m = 3.0
            a_['area_logo'] = rect(x[2] + 0.15 * Wc, R(0.45 * Hh), x[3] - 0.15 * Wc, R(Hh - m - 4.0))
        pc.art.append(a_)
    pc.art.append({'panel': 'TEF', 'up3d': (0, 1, 0), 'nota': 'telhado da frente: para cima = em direcao a cumeeira'})
    pc.art.append({'panel': 'TEV', 'up3d': (0, 1, 0), 'nota': 'telhado de tras'})
    pc.art.append({'panel': 'OTLE', 'up3d': (0, 1, 0), 'nota': 'oitao rebaixado (inclinado para dentro, aparece em triangulo na lateral)'})
    pc.art.append({'panel': 'OTLD', 'up3d': (0, 1, 0), 'nota': 'oitao rebaixado'})
    pc.art.append({'panel': 'CRF', 'up3d': (0, 1, 0), 'nota': 'crista, lado da frente (faixa estreita com 2 furos de fita: so cor ou nome curto entre os furos; o laco cobre o meio, sem texto atras do laco)'})
    pc.art.append({'panel': 'CRV', 'up3d': (0, 1, 0), 'nota': 'crista, lado de tras'})
    pc.checks += [('vinco a vinco C = C + t', Wc, C + t, 0.01), ('vinco a vinco L = L + t', Wl, L + t, 0.01),
                  ('telhado vinco a vinco = raiz((L+t)^2/4 + h^2) - t/2', s, math.hypot(Wl / 2, hr) - t / 2, 0.01),
                  ('oitao: altura do triangulo = telhado (apice na cumeeira)', yS - Hh, s, 0.001),
                  ('oitao rebaixado: apice entra (L+t)/2 em cada lateral (C >= L)', Wc - Wl, 0.0, 1e9),
                  ('angulos do topo resolvidos: erro max (mm) (Lateral direita tem L+t-t: canto 1t mais estreito)', max(errs), 0.0, t + 0.3),
                  ('vincos de laco fecham no 3D (mm) (telhado para t/2 antes da cumeeira)', vmax, 0.0, t + 0.3),
                  ('furos da fita: 2 furos x 4 camadas', nfuro, 8, 0)]
    pc.cotas_h = [(-G, 0, '%g' % G), (0, x[1], '%g' % Wc), (x[1], x[2], '%g' % Wl), (x[2], x[3], '%g' % Wc), (x[3], x[4], '%g' % R(x[4] - x[3]))]
    pc.cotas_v = [(-hbot, 0, '%.1f' % hbot), (0, Hh, '%.1f' % Hh), (Hh, yS, '%.1f' % s), (yS, yF, '%.1f' % f)]
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
