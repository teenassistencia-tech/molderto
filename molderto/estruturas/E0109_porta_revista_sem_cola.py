# -*- coding: utf-8 -*-
"""E0109 - Porta-revista / porta-arquivo SEM COLA (lombada e frente de parede dupla rolada).
Bandeja sem cola FEFCO 0422 em pe (molderto_ondulado.caixa_parede_dupla, sem tampa) girada: a LOMBADA (alta) e a FRENTE (baixa)
sao as paredes roladas (vinco duplo no topo, linguetas nas fendas do fundo); as 2 LATERAIS (simples) sao rampas retas
(altas na lombada, descem ate a frente) e levam as 4 orelhas, presas entre as camadas da lombada e da frente.
Furo de dedo na lombada atravessando as 2 camadas (camada interna 2 mm maior por lado; as orelhas da lombada terminam 4 mm abaixo dele); campo de etiqueta abaixo.
Mesma medida e uso da E0103 (cantos colados); aqui monta sem cola e a lombada fica com 2 camadas (mais rigida).
C x L x A = medida INTERNA (C = largura da lombada, L = profundidade, A = altura da lombada).
Uso: python E0109_porta_revista_sem_cola.py C L A [t] [--var frente=35|25|50] [--var furo=oval|redondo|nao]"""
import math
import numpy as np
from shapely.geometry import Polygon, box as sbox
from shapely.ops import unary_union
from molderto import Structure, Piece, R, rect, rrect, fillet, cli
import molderto_ondulado as MO
from molderto_ondulado import caixa_parede_dupla, confere_linguetas
from E0102_caixa_arquivo_morto import _strip_alivio, _tira
from E0103_porta_revista import _furo

CODE, SLUG = 'E0109', 'porta_revista_sem_cola'
SIZES = [(80, 230, 260), (95, 250, 310), (120, 300, 340)]


def _tabs_adapt(orig):
    """Lombada/frente estreitas: 1 lingueta central quando o vao nao comporta 2 com 12 mm entre as fendas."""
    def f(x0, x1, y_edge, sgn, n, wt, tl):
        if n >= 2 and abs(x1 - x0) / (n + 1) - wt - 1.5 < 12.0:
            n = 1
        return orig(x0, x1, y_edge, sgn, n, wt, tl)
    return f


def _orelha(xh, sg, y_base, ys, Ew, He, v0=8.0, c=1.5):
    ch = R(min(6.0, 0.25 * Ew)); cht = R(min(8.0, 0.3 * (He - v0)))
    loc = fillet([(0, v0 - c), (c, v0), (Ew - ch, v0), (Ew, v0 + ch), (Ew, He - cht), (Ew - cht, He), (c, He), (0, He + c)], {3: 1.0, 4: 2.0, 5: 2.0})
    return [(R(xh + sg * u), R(y_base + ys * v)) for u, v in loc], [(xh, R(y_base + ys * (v0 + c))), (xh, R(y_base + ys * (He - c)))]


def build(C, L, A, t=None, frente='35', furo='oval'):
    C, L, A = float(C), float(L), float(A)
    t = (1.5 if A <= 320 else 3.0) if t is None else float(t)
    pf = float(frente)
    assert pf in (25, 35, 50), 'frente = 25, 35 ou 50 (% da altura da lombada)'
    assert furo in ('oval', 'redondo', 'nao'), 'furo = oval, redondo ou nao'
    assert 75 <= C <= 160 and 150 <= L <= 340 and 150 <= A <= 360, 'porta-revista sem cola: C 75-160, L 150-340, A 150-360 mm'
    assert 1.0 <= t <= 3.2, 'parede rolada: micro-ondulado onda E (1,5) a onda B (3,2 mm)'
    assert A >= 0.6 * L, 'proporcao: A >= 0,6 L'
    assert t >= 2.5 or A <= 320, 'A > 320: papelao onda B (t >= 2,5) obrigatorio'
    st = Structure(CODE, SLUG, 'Porta-revista sem cola (frente %g%%)' % pf, 'Glueless magazine file holder (front %g%%)' % pf, 'Papelão ondulado',
                   'porta-revista (magazine file) sem cola: FEFCO 0422 em pe com lombada e frente de parede dupla rolada (linguetas nas fendas do fundo) e laterais simples em rampa com orelhas presas entre as camadas',
                   {'C': C, 'L': L, 'A': A}, t,
                   'Papelão micro-ondulado onda E (1,5 mm) branco ou kraft; onda B (3 mm) obrigatória para A > 320', {'frente': frente, 'furo': furo},
                   ['Vincar todas as linhas azuis; os vincos duplos (faixa estreita entre 2 vincos no topo da lombada e da frente) pedem régua dupla. Onda do papelão paralela aos vincos da lombada e da frente.',
                    'Levantar as 2 laterais (rampas) e dobrar as 4 orelhas para dentro (as 2 grandes encostam na lombada, as 2 pequenas na frente).',
                    'Levantar a LOMBADA e ROLAR a camada interna por cima das orelhas, encaixando a(s) lingueta(s) nas fendas do fundo (os furos de dedo ficam alinhados).',
                    'Levantar a FRENTE baixa e rolar a camada interna do mesmo jeito, linguetas nas fendas da frente.',
                    'Escrever a etiqueta na lombada; na estante a lombada fica para fora e puxa-se pelo furo de dedo.'])
    pc = Piece('porta', 'Porta-revista', 'Magazine file')
    folga = 1.0 if t < 2.0 else 1.5          # (banca vinco r1) camada interna desce 1 mm (E) / 1,5 mm (B) por lado mais folgada
    yi0 = R(t + folga)
    o_strip, o_tabs = MO._strip, MO._tabs_far_edge
    # (banca corte r1) faixa do vinco duplo comeca rente a borda da parede externa (sem microdegrau de 0,5 mm): alivio = t + folga
    MO._strip = lambda x0, x1, y0, sg, w, c: _strip_alivio(x0, x1, y0, sg, w, min(yi0, w - 1.0)); MO._tabs_far_edge = _tabs_adapt(o_tabs)
    try:
        # eixo x da faca = profundidade (L); eixo y = largura da lombada (C). 'E' (x<0) = LOMBADA, 'D' (x>Bx) = FRENTE
        i = caixa_parede_dupla(pc, L, C, A, t, rolar=('E', 'D'), tampa=False, folga=folga)
    finally:
        MO._strip, MO._tabs_far_edge = o_strip, o_tabs
    Bx, By, H, Hi, wE = i['Bx'], i['By'], i['H'], i['Hi'], i['wE']
    Af = max(60.0, pf / 100.0 * A)
    Hfo = R(Af + t + 0.5)                # frente externa (vinco a vinco), mesma regra da lombada
    d = R(H - Hfo)
    assert d >= 40.0, 'frente muito alta para a altura da lombada'
    Hif = R(Hi - d)
    # ---- FRENTE (lado D) mais baixa: parede externa, faixa e parede interna descem d
    pc.panels['PD'].pts = rect(Bx, 0, Bx + Hfo, By)
    xo = Bx + H; x1 = xo + wE
    pc.panels['SD'].pts = [(R(x - d), y) for x, y in pc.panels['SD'].pts]
    pc.panels['SD'].axis = [(R(x - d), y) for x, y in pc.panels['SD'].axis]
    pc.panels['PDI'].pts = [(R(x - d) if x < x1 + Hi / 2 else R(x - 2 * d), y) for x, y in pc.panels['PDI'].pts]
    pc.panels['PDI'].axis = [(R(x - d), y) for x, y in pc.panels['PDI'].axis]
    # ---- nomes
    for k, nm, en in (('PE', 'Lombada', 'Spine'), ('PEI', 'Lombada interna', 'Inner spine'), ('SE', 'Topo da lombada', 'Spine top edge'),
                      ('PD', 'Frente baixa', 'Low front'), ('PDI', 'Frente interna', 'Inner front'), ('SD', 'Topo da frente', 'Front top edge'),
                      ('PF', 'Lateral A (logo)', 'Side A (logo)'), ('PV', 'Lateral B', 'Side B')):
        pc.panels[k].pt = nm; pc.panels[k].en = en
    # ---- LATERAIS em rampa: altas (H) num patamar p junto a lombada, rampa reta ate a frente (Hfo)
    xl, xr = R(t), R(Bx - t)
    p = R(max(30.0, 0.22 * Bx))
    for wid, yb, ys in (('PF', 0.0, -1), ('PV', By, 1)):
        loc = [(xl, 0), (xr, 0), (xr, Hfo), (xl + p, H), (xl, H)]
        pts = fillet([(x, yb + ys * h) for x, h in loc], {2: 1.0, 3: 15.0})
        if ys > 0: pts = pts[::-1]
        g = Polygon(pts)
        ref = Polygon(rect(xl, -H, xr, 0) if ys < 0 else rect(xl, By, xr, By + H))
        if (g.exterior.is_ccw) != (ref.exterior.is_ccw): pts = pts[::-1]
        pc.panels[wid].pts = [(R(x), R(y)) for x, y in pts]
    # ---- ORELHAS: refeitas com alivio (E0102/E0104) e altura de cada parede rolada
    _tira(pc, ['OFE', 'OFD', 'OVE', 'OVD'])
    EwE = R(min(By / 2 - 2.0, max(20.0, 0.9 * H)))
    EwD = R(min(By / 2 - 2.0, max(20.0, 0.9 * Hfo)))
    HeE, HeD = R(Hi - 1.5), R(Hif - 1.5)
    r = 12.0 if furo == 'oval' else 14.0
    if furo != 'nao':                          # (banca corte r1) orelha da lombada termina 4 mm abaixo do furo da camada interna (sem entalhe/ponta fina)
        HeE = R((H - 15.0 - 2 * r) - 2.0 - 4.0)
    for wall, yb, ys in (('PF', 0.0, -1), ('PV', By, 1)):
        for lado, xh, sg, Ew, He in (('E', xl, -1, EwE, HeE), ('D', xr, 1, EwD, HeD)):
            pts, ax = _orelha(xh, sg, yb, ys, Ew, He)
            pid = 'O' + wall[1] + lado
            pc.add(pid, 'Orelha', 'Corner flap', 'dust', pts, wall, ax, 90)
            pc.no_art.append({'poly': pts, 'motivo': 'orelha escondida entre as camadas da ' + ('lombada' if lado == 'E' else 'frente'), 'tipo': 'escondido_aceita_sangria'})
    # ---- fendas +1 mm para dentro do fundo (E0104)
    for cu in pc.extra_cuts:
        if cu['nome'] != 'fenda de travamento': continue
        a0, b0, a1, b1 = Polygon(cu['pts']).bounds
        if a0 < 0: a1 += 1.0
        elif a1 > Bx: a0 -= 1.0
        old = cu['pts']
        cu['pts'] = rrect(R(a0), R(b0), R(a1), R(b1), 1.0)
        for dd in pc.no_art:
            if dd['poly'] is old: dd['poly'] = cu['pts']
    # ---- FURO DE DEDO na lombada (2 camadas)
    zc = None
    if furo != 'nao':
        larg = (2 * r + 30.0) if furo == 'oval' else 2 * r
        assert By - larg >= 2 * 10.0, 'lombada estreita para o furo de dedo %s (use furo=redondo ou nao)' % furo
        zc = R(H - 15.0 - r)                       # ponte de 15 mm ate o vinco do topo
        yc = R(By / 2)
        xo_e = -H
        for xx, rr, nm in ((-zc, r, 'furo de dedo'), (xo_e - wE - (H - zc), r + 2.0, 'furo de dedo (camada interna)')):
            fp = [(y, x) for x, y in _furo(yc, R(xx), furo, rr)]     # eixo longo do oval ao longo da largura da lombada (y)
            fp = [(R(a), R(b)) for a, b in fp]
            pc.extra_cuts.append({'pts': fp, 'closed': True, 'nome': nm})
            pc.no_art.append({'poly': fp, 'motivo': 'furo de dedo da lombada (abertura)', 'tipo': 'proibido', 'sangria_entra': True})
        pc.panels['PE'].cover = rect(-H, 0, 0, By)
        pc.panels['PEI'].cover = None
    # ---- caixa para a montagem virtual: faces exigidas = fundo e lombada; frente/laterais conferidas por checks
    pe = dict(pc.box['planos_extra'])
    pe['zf'] = (2, -Hfo)                       # topo rolado da frente baixa (faixa SD) fica no plano z = -frente
    pc.box = {'bbox': (0, Bx, 0, By, -H, 0), 'faces': ['x0', 'z1'], 'planos_extra': pe}
    # ---- checks
    pc.checks = [c for c in pc.checks if not c[0].startswith('linguetas das paredes internas')]
    pc.checks += [('frente externa = max(60; %g%% de A) + t + 0,5' % pf, Hfo, Af + t + 0.5, 0.01),
                  ('frente interna = frente externa - t - 0,5', Hif, Hfo - t - 0.5, 0.01),
                  ('lateral na frente = altura da frente (encontra o topo rolado)', R(-Polygon(pc.panels['PF'].pts).intersection(Polygon(rect(xr - 0.05, -H - 5, xr + 0.05, 0))).bounds[1]), Hfo, 1.2),
                  ('lateral na lombada = altura da lombada', R(-Polygon(pc.panels['PF'].pts).intersection(Polygon(rect(xl + 4, -H - 5, xl + 4.05, 0))).bounds[1]), H, 0.01),
                  ('orelha da frente abaixo do topo rolado (folga >= 1,5)', HeD <= Hif - 1.5 + 0.01, True, 0),
                  confere_linguetas(pc, ids=('PEI', 'PDI'))]
    if zc is not None:
        pc.checks.append(_furo_livre(pc, t))
        pc.checks.append(('furo de dedo: ponte >= 15 mm ate o vinco do topo da lombada', R(H - zc - r), 15.0, 0.01))
    # ---- ARTE
    y_et_hi = R((zc - r - 10.0) if zc is not None else H - 25.0)
    z_lo = 15.0
    y_et_lo_h = R(max(z_lo, y_et_hi - min(90.0, 0.4 * H)))
    etq = rect(-y_et_hi, R(t + 6.0), -y_et_lo_h, R(By - t - 6.0))
    for a in pc.art:
        k = a['panel']
        if k == 'PE':
            a['nota'] = 'LOMBADA (fica para fora na estante): campo de ETIQUETA abaixo do furo de dedo; texto de pé'
            a['area_etiqueta'] = etq; a['principal'] = False
        elif k == 'PF':
            a['principal'] = True
            a['nota'] = 'lateral (face grande, principal da logo; texto de pé: para cima = borda de cima da caixa em pé)'
        elif k == 'PV':
            a['nota'] = 'lateral (texto de pé: para cima = borda de cima da caixa em pé)'
        elif k == 'PD':
            a['nota'] = 'frente baixa (face externa)'
        elif k in ('PEI', 'PDI'):
            a['nota'] = 'face INTERNA da parede rolada (aparece por dentro e por cima da frente)'
    # faixa das linguetas das camadas internas: so cor
    for xb_, sg, Hx, Hix in ((0.0, -1, H, Hi), (Bx, 1, Hfo, Hif)):
        xe_ = xb_ + sg * (Hx + wE + Hix)
        fx = rect(min(xe_ - sg * 7.5, xe_ + sg * 6.0), 0, max(xe_ - sg * 7.5, xe_ + sg * 6.0), By)
        pc.no_art.append({'poly': fx, 'motivo': 'linguetas da camada interna (entram nas fendas do fundo): so cor, fora da area segura', 'tipo': 'evitar_texto'})
    side = Polygon(pc.panels['PF'].pts)
    ang = math.degrees(math.atan2(H - Hfo, (xr - xl) - p))
    st.params['frente_mm'] = Hfo
    st.params['rampa_graus'] = R(ang)
    st.params['etiqueta_lombada_mm'] = '%.0f x %.0f (largura x altura)' % (By - 2 * t - 12.0, y_et_hi - y_et_lo_h)
    st.params['furo_centro_mm'] = zc
    st.params['posicao_uso'] = 'peca dobrada (fundo em z 0, paredes ate z -H) girada 180 graus em torno do eixo Y: lombada (x 0) e frente baixa (x Bx) em pe'
    st.params['aviso'] = 'Porta-revista sem cola: onda E (1,5 mm) segura revistas e pastas A4 em pé; para A > 320 ou catálogos pesados use onda B (3 mm, obrigatória acima de 320).'
    st.params['ficha_faca'] = ('vinco: %s; vinco duplo no topo da lombada e da frente (faixa %.1f mm): canal UNICO largo com as 2 réguas (~7 mm onda E / ~11 mm onda B); quina da rampa R 15, onda PARALELA aos vincos da lombada e da frente'
                               % ('régua de ondulado 3 pt, canal ~3 mm (onda E) / ~5-6 mm (onda B)', wE))
    b = pc.bounds()
    st.params['faca_mm'] = '%.0f x %.0f' % (b[2] - b[0], b[3] - b[1])
    if (b[2] - b[0]) > 1250 or (b[3] - b[1]) > 800:
        st.params.setdefault('avisos', []).append('Faca de %.0f x %.0f mm: passa da chapa/máquina plana padrão (1300 x 850 com margem); precisa de mesa/máquina maior ou corte em mesa plotter.' % (b[2] - b[0], b[3] - b[1]))
    pc.checks.append(('orelha da lombada abaixo do furo de dedo (>= 4 mm do furo interno)', bool(zc is None or HeE <= zc - r - 2.0 - 4.0 + 0.01), True, 0))
    st.pieces.append(pc)
    return st


def _furo_livre(pc, t):
    """Montagem 3D: o furo de dedo da lombada fica livre (orelhas e lombada interna nao tapam o miolo do furo externo, encolhido 1,5 mm)."""
    pc.orient_axes()
    f3 = pc.fold3d()
    T = f3['PE'][0]
    cut = [c for c in pc.extra_cuts if c['nome'] == 'furo de dedo'][0]
    Q = (T @ np.array([[x, y, 0, 1] for x, y in cut['pts']]).T)[:3].T
    n = np.cross(Q[1] - Q[0], Q[2] - Q[0]); n /= np.linalg.norm(n)
    ax = int(np.argmax(np.abs(n))); keep = [k for k in range(3) if k != ax]
    hole = Polygon(Q[:, keep]).buffer(-1.5)
    tap = 0.0
    for pid, (M, pts) in f3.items():
        if pid == 'PE' or np.ptp(pts[:, ax]) > 0.5 or abs(pts[0, ax] - Q[0, ax]) > 4 * t + 2: continue
        g = Polygon(pts[:, keep]).buffer(0)
        for c in pc.extra_cuts:
            if c.get('closed') and Polygon(c['pts']).within(pc.panels[pid].poly.buffer(0.01)):
                Pc = (M @ np.array([[x, y, 0, 1] for x, y in c['pts']]).T)[:3].T
                g = g.difference(Polygon(Pc[:, keep]).buffer(0))
        tap += g.intersection(hole).area
    return ('furo de dedo livre na montagem (area tapada por orelhas/lombada interna, mm2)', R(tap), 0.0, 0.5)


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
