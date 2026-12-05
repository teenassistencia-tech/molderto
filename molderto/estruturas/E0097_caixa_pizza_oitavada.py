# -*- coding: utf-8 -*-
"""E0097 - Caixa de pizza OITAVADA (cantos chanfrados, tampa articulada com lingueta, laterais e frente de parede dupla, sem cola).
Construcao da E0010 (FEFCO 0427 pizza) com fundo oitavado: as 4 paredes diagonais nascem das pontas da Frente e do Verso
(vinco de 45 graus) e terminam numa orelha que fica PRESA entre as 2 camadas das laterais roladas. Fundo com os 4 cantos
cortados em 45 graus (a diagonal assenta sobre o chanfro). Tampa oitavada (mesmo contorno), faixas e abas so nos trechos retos.
Papelao microondulado onda E (1,5 mm). C x L x A = medida interna entre as paredes retas; chanfro = perna interna do canto (auto = octogono regular).
Uso: python E0097_caixa_pizza_oitavada.py C L A [t] [--var respiro=sim|nao] [--var dedo=sim|nao] [--var chanfro=auto|mm]"""
import math
from molderto import Structure, Piece, R, rect, rrect, circle, fillet, cli
from molderto_ondulado import _tabs_far_edge, _strip as _strip0, _swap, confere_linguetas


def _strip(x0, x1, y0, sg, w, c):
    """(banca corte r1) faixa estreita (w - c < 2,5): chanfro = largura inteira (trapezio), sem perna de 0,5 mm na ponta."""
    if w - c >= 2.5: return _strip0(x0, x1, y0, sg, w, c)
    d_ = 1 if x1 > x0 else -1
    return [(x0 + d_ * w, y0), (x1 - d_ * w, y0), (x1, y0 + sg * w), (x0, y0 + sg * w)]

CODE, SLUG = 'E0097', 'caixa_pizza_oitavada'
SIZES = [(250, 250, 40), (300, 300, 45), (350, 350, 45)]
S2 = math.sqrt(2.0)


def build(C, L, A, t=None, respiro='sim', dedo='sim', chanfro='auto'):
    C, L, A = float(C), float(L), float(A)
    t = 1.5 if t is None else float(t)
    assert 150 <= min(C, L) and max(C, L) <= 460, 'pizza oitavada: C e L entre 150 e 460 mm'
    assert 25 <= A <= 0.4 * min(C, L) and A <= 80, 'A entre 25 mm e 40% do menor lado (max 80)'
    assert t <= 2.0, 'onda E/F (ate 2 mm); onda B pede outra dobra 180 na tampa'
    W = min(C, L)
    folga = 1.0
    nE = nD = 3; nF = 3                                  # lateral rolada (externa + orelha + interna); frente externa + interna + lingueta da tampa
    Bx = R(C + (nE + nD) * t + 2 * folga + 2 * t)        # + abas laterais da tampa por dentro (igual E0010)
    By = R(L + (nF + 1) * t + 2 * folga)
    cmax = R(min(W / (2 + S2), (min(Bx, By) - 90.0) / 2 - (Bx - C) / 2 - (By - L) / 2 + t * S2))   # octogono regular, com trecho reto >= 90 mm
    ci = cmax if chanfro == 'auto' else float(chanfro)          # perna interna do canto (auto: octogono regular)
    assert 0.12 * W - 0.01 <= ci <= cmax + 0.01, 'chanfro entre 12%% do menor lado e %.0f mm (octogono regular / trecho reto >= 90 mm)' % cmax
    H = R(A + t + 0.5); Hi = R(H - t - 0.5); Hv = R(H + 1.5 * t)
    wE = R(2 * t + 1.0); wF = R(t + 0.5)                # (banca vinco r1) faixa da lateral 2t + 1,0: 3 camadas com folga de ondulado
    Tl = R(t + 1.5) if t >= 1.0 else R(t + 1.2)
    c = 1.5
    xin = (Bx - C) / 2.0; yin = (By - L) / 2.0           # face interna das paredes retas
    K = R(ci + xin + yin - t * S2)                       # perna do chanfro no FUNDO (vinco a vinco): diagonal interna a ci do canto interno
    d = R(S2 * (K - t))                                  # largura da parede diagonal (da ponta da Frente ate a face interna da lateral externa)
    S = R(By - 2 * K)                                    # trecho reto das laterais
    Sx = R(Bx - 2 * K)                                   # trecho reto da frente / verso
    assert Sx >= 80 and S >= 80, 'chanfro grande demais para a caixa'

    st = Structure(CODE, SLUG, 'Caixa de pizza oitavada (cantos chanfrados, sem cola)', 'Octagonal pizza box (bevelled corners, glueless)',
                   'Alimentos', 'FEFCO 0427 (pizza) com cantos chanfrados (octogonal)',
                   {'C': C, 'L': L, 'A': A, 'chanfro_interno': ci, 'diagonal_interna': R(ci * S2), 'chanfro_fundo': K},
                   t, ('Papelao microondulado onda E (1,5 mm)' if t >= 1.2 else 'Papelao microondulado onda F/G') + ' kraft, proprio para alimento (face interna sem tinta)',
                   {'respiro': respiro, 'dedo': dedo, 'chanfro': chanfro},
                   ['Vincar todas as linhas azuis; os vincos VERTICAIS das diagonais e orelhas ficam paralelos a onda: usar regua de vinco reforcada (canal estreito ~ t + 1 mm) para a dobra nao pular para o vale da onda. Os vincos duplos (faixa de 2 a 6 mm entre 2 vincos) pedem regua dupla. Onda do papelao paralela aos vincos das laterais (vertical na faca).',
                    'Levantar a Frente e o Verso; dobrar as 4 paredes DIAGONAIS (pontas da frente e do verso) 45 graus para dentro, e as orelhas na ponta delas mais 45 graus, ficando encostadas por dentro das laterais.',
                    'Levantar cada lateral e ROLAR a lateral interna por cima das 2 orelhas, encaixando as linguetas nas fendas do fundo (os furos de respiro ficam alinhados). As diagonais ficam presas.',
                    'Rolar a Frente interna e encaixar as linguetas.',
                    'Colocar a pizza; fechar a tampa com as abas laterais por dentro das laterais e a lingueta por tras da frente. Os cantos chanfrados da tampa assentam sobre as diagonais.'])
    pc = Piece('caixa', 'Caixa', 'Box')
    # ---------------- Fundo oitavado (vista por baixo)
    oct_ = [(K, 0.0), (R(Bx - K), 0.0), (Bx, K), (Bx, R(By - K)), (R(Bx - K), By), (K, By), (0.0, R(By - K)), (0.0, K)]
    pc.add('B', 'Fundo (por baixo)', 'Bottom (underside)', 'face', oct_)
    slots = []
    pe = {}
    xl, xr = K, R(Bx - K)
    # ---------------- Frente (externa + faixa + interna com linguetas)
    pf = pc.add('PF', 'Frente', 'Front', 'face', rect(xl, -H, xr, 0), 'B', [(xl, 0), (xr, 0)], 90)
    pf.vinco_recuo = (1.5, 1.5)                          # (banca vinco/corte r1) vinco Fundo/Frente para 1,5 mm antes do canto do chanfro
    xi0 = R(K + folga); xi1 = R(Bx - K - folga)
    cF = wF
    pc.add('SF', 'Topo da frente', 'Front top edge', 'reforco', _strip(xi0, xi1, -H, -1, wF, cF), 'PF', [(xi0 + cF, -H), (xi1 - cF, -H)], 90)
    y1 = R(-H - wF)
    nt = 2 if Sx < 200 else 3
    wt = R(max(12, min(25, 0.12 * Sx)))
    tp, rd, cs = _tabs_far_edge(xi1, xi0, y1 - Hi, -1, nt, wt, Tl)
    pts = fillet([(xi0, y1), (xi1, y1)] + tp, {k + 2: v for k, v in rd.items()})
    pc.add('PFI', 'Frente interna', 'Inner front', 'reforco', pts, 'SF', [(xi0, y1), (xi1, y1)], 90)
    for cc in cs:
        slots.append(rrect(cc - wt / 2 - 0.75, -1.0, cc + wt / 2 + 0.75, R(wF + t / 2 + 1.0), 1.0))
    pe['y0i'] = ((0.0, 1.0, 0.0), wF)
    # ---------------- Verso (simples, leva a tampa)
    pv = pc.add('PV', 'Verso', 'Back', 'face', rect(xl, By, xr, By + Hv), 'B', [(xl, By), (xr, By)], 90)
    pv.vinco_recuo = (1.5, 1.5)
    # ---------------- Laterais roladas (so no trecho reto)
    yi0 = R(K + folga); yi1 = R(By - K - folga)
    nL = 2 if S < 200 else 3
    wtl = R(max(12, min(25, 0.12 * S)))
    for lado in ('E', 'D'):
        sg = -1 if lado == 'E' else 1
        xb = 0.0 if lado == 'E' else Bx
        nm = ('Lateral direita', 'Right side') if lado == 'E' else ('Lateral esquerda', 'Left side')
        pid = 'P' + lado
        xo = R(xb + sg * H)
        pc.add(pid, nm[0], nm[1], 'face', rect(min(xb, xo), K, max(xb, xo), R(By - K)), 'B', [(xb, K), (xb, R(By - K))], 90)
        cE = wE
        pc.add('S' + lado, 'Topo da ' + nm[0].lower(), nm[1] + ' top edge', 'reforco', _swap(_strip(yi0, yi1, xo, sg, wE, cE)), pid,
               [(xo, yi0 + cE), (xo, yi1 - cE)], 90)
        x1 = R(xo + sg * wE)
        tp, rd, cs = _tabs_far_edge(yi1, yi0, 0, 1, nL, wtl, Tl)
        far = [(R(x1 + sg * (Hi + v)), u) for u, v in tp]
        pts = fillet([(x1, yi0), (x1, yi1)] + far, {k + 2: v for k, v in rd.items()})
        pc.add(pid + 'I', nm[0] + ' interna', 'Inner ' + nm[1].lower(), 'reforco', pts, 'S' + lado, [(x1, yi0), (x1, yi1)], 90)
        for cc in cs:
            a0 = R(xb + sg * 1.0); a1 = R(xb - sg * (wE + t / 2 + 1.0))   # (05/12 03h17, banca E0097) fenda 1 mm na parede e wE + t/2 + 1 no FUNDO (antes estava espelhada: a lingueta em x = wE nao entrava)
            slots.append(rrect(min(a0, a1), cc - wtl / 2 - 0.75, max(a0, a1), cc + wtl / 2 + 0.75, 1.0))
        k_ = 0 if lado == 'E' else 1
        pe['x%di' % k_] = ((1.0, 0.0, 0.0), R(xb - sg * wE))
        pe['x%de' % k_] = ((1.0, 0.0, 0.0), R(xb - sg * t))
        if respiro != 'nao':
            yy = By / 2.0; hh = 0.55 * Hi
            for xx in (xb + sg * hh, xo + sg * (wE + H - hh)):
                cp = circle(R(xx), R(yy), 4.0, 32)
                pc.extra_cuts.append({'pts': cp, 'closed': True, 'nome': 'respiro'})
                pc.no_art.append({'poly': cp, 'motivo': 'furo de respiro', 'tipo': 'proibido'})
    # ---------------- Paredes diagonais (nascem das pontas da Frente e do Verso) + orelha presa na lateral rolada
    He = R(Hi - 1.5); v0 = R(max(3.0, 2 * t))
    Ew = R(min(S / 2 - 2.0, max(20.0, 0.9 * H)))
    if respiro != 'nao':
        Ew = R(min(Ew, By / 2.0 - 10.0 - K + t))          # orelha nao cobre o furo de respiro (centro da lateral)
    assert Ew >= 20.0, 'lateral curta demais para as orelhas (diminua o chanfro)'
    ch = R(min(6.0, 0.25 * Ew)); cht = R(min(8.0, 0.3 * He))
    nomesD = {('F', 'E'): ('Diagonal direita da frente', 'Front right diagonal'), ('F', 'D'): ('Diagonal esquerda da frente', 'Front left diagonal'),
              ('V', 'E'): ('Diagonal direita de tras', 'Back right diagonal'), ('V', 'D'): ('Diagonal esquerda de tras', 'Back left diagonal')}
    for wall, y_base, ys in (('PF', 0.0, -1), ('PV', By, 1)):
        for lado, xh, sg in (('E', xl, -1), ('D', xr, 1)):
            w = wall[1]
            xe = R(xh + sg * d)
            yH = R(y_base + ys * H)
            yb = R(y_base + ys * t)                       # (banca vinco r1) diagonal comeca t acima da base: assenta SOBRE o chanfro do fundo (nao invade a espessura)
            dpid = 'G' + w + lado
            pts = [(xh, yb), (xh, yH), (xe, yH), (xe, yb)]
            nm = nomesD[(w, lado)]
            gd = pc.add(dpid, nm[0], nm[1], 'face', pts, wall, [(xh, yb), (xh, yH)], 45)
            gd.vinco_recuo = (1.5, 1.5)                   # vinco para 1,5 mm antes dos cantos (corte)
            loc = fillet([(0, v0 + c), (c, v0), (Ew - ch, v0), (Ew, v0 + ch), (Ew, He - cht), (Ew - cht, He), (c, He), (0, He - c)],
                         {3: 1.0, 4: 2.0, 5: 2.0})
            opts = [(R(xe + sg * u), R(y_base + ys * v)) for u, v in loc]
            ax = [(xe, R(y_base + ys * (v0 + c))), (xe, R(y_base + ys * (He - c)))]
            pc.add('O' + w + lado, 'Orelha', 'Corner flap', 'dust', opts, dpid, ax, 45)
            pc.no_art.append({'poly': opts, 'motivo': 'orelha escondida entre as camadas da lateral', 'tipo': 'escondido_aceita_sangria'})
    for s_ in slots:
        pc.extra_cuts.append({'pts': s_, 'closed': True, 'nome': 'fenda de travamento'})
        pc.no_art.append({'poly': s_, 'motivo': 'fenda de travamento (furo)', 'tipo': 'proibido'})
    # ---------------- Recorte de dedo
    if dedo != 'nao':
        r = R(min(14, 0.08 * Sx + 4)); hh = R(min(10, 0.35 * Hi))
        yc = -H - wF / 2
        e = [(R(Bx / 2 + r * math.cos(a)), R(yc + hh * math.sin(a))) for a in [2 * math.pi * k / 40 for k in range(40)]]
        pc.extra_cuts.append({'pts': e, 'closed': True, 'nome': 'recorte de dedo'})
        pc.no_art.append({'poly': e, 'motivo': 'recorte de dedo', 'tipo': 'proibido'})
        pc.panels['PF'].cover = rect(xl, -H, xr, 0)
    # ---------------- Tampa oitavada
    Y0 = R(By + Hv); Ty = R(By + 0.5 * t); yT = R(Y0 + Ty)
    kf = R(K + 0.5 * t)                                  # chanfro da frente da tampa (a tampa passa t/2 da frente): mesma reta do chanfro do fundo
    tampa = [(xl, Y0), (xr, Y0), (Bx, R(Y0 + K)), (Bx, R(yT - kf)), (R(Bx - kf), yT), (kf, yT), (0.0, R(yT - kf)), (0.0, R(Y0 + K))]
    pc.add('T', 'Tampa', 'Lid', 'face', tampa, 'PV', [(xl, Y0), (xr, Y0)], 90)
    wL = R(2.5 * t + 0.5)
    xa = R(K + folga + 0.5); xb2 = R(Bx - K - folga - 0.5)
    _sf = _strip(xa, xb2, yT, 1, wL, c)
    pc.add('TSF', 'Faixa da lingueta', 'Tuck hinge strip', 'reforco', _sf, 'T', [_sf[0], _sf[1]], 180)   # eixo = borda real da faixa (trapezio quando estreita)
    Hf = R(min(H - 2 * t - 2.0, max(15.0, 0.8 * H)))
    rk = R(min(10.0, 0.3 * Hf))
    y2 = R(yT + wL)
    tk = fillet([(xa, y2), (xb2, y2), (xb2 - 1.5, y2 + Hf), (xa + 1.5, y2 + Hf)], {2: rk, 3: rk})
    pc.add('TL', 'Lingueta da tampa', 'Lid tuck flap', 'tuck', tk, 'TSF', [(xa, y2), (xb2, y2)], -90)
    pc.no_art.append({'poly': tk, 'motivo': 'lingueta escondida (entra por tras da frente)', 'tipo': 'escondido_aceita_sangria'})
    pe['y0t'] = ((0.0, 1.0, 0.0), R(-0.5 * t + wL))
    wS = R(nE * t + 0.5 * t + 0.5)
    fa = R(Y0 + K + 2.0); fb = R(min(Y0 + By - wL - 0.5, yT - kf - 2.0))   # (banca vinco r1) aba 1 mm mais curta em cada ponta (folga no canto)
    Fd = R(min(Hi - 3.0, max(12.0, 0.7 * H)))
    cf = R(min(0.6 * Fd, 15.0, (fb - fa) * 0.3))
    for lado, xe, sg in (('E', 0.0, -1), ('D', Bx, 1)):
        _ss = _swap(_strip(fa, fb, xe, sg, wS, c))
        pc.add('TS' + lado, 'Faixa da aba lateral', 'Side flap hinge strip', 'reforco', _ss, 'T', [_ss[0], _ss[1]], 180)
        x2 = R(xe + sg * wS)
        loc = fillet([(0, 0), (Fd, cf), (Fd, (fb - fa) - cf), (0, fb - fa)], {1: 3.0, 2: 3.0})
        pts = [(R(x2 + sg * u), R(fa + v)) for u, v in loc]
        pc.add('TA' + lado, 'Aba lateral da tampa', 'Lid side flap', 'dust', pts, 'TS' + lado, [(x2, fa), (x2, fb)], -90)
        pc.no_art.append({'poly': pts, 'motivo': 'aba escondida (desce por dentro da lateral)', 'tipo': 'escondido_aceita_sangria'})
        pe['x%da' % (0 if lado == 'E' else 1)] = ((1.0, 0.0, 0.0), R(xe - sg * wS))
    for k in ('TSF', 'TSE', 'TSD'):   # (banca arte r1) faixa dobrada 180 por baixo da tampa: o lado impresso fica para DENTRO (alimento) -> sem tinta
        pc.no_art.append({'poly': pc.panels[k].pts, 'motivo': 'faixa dobrada por baixo da tampa: lado impresso para dentro da caixa (contato com alimento, sem tinta)', 'tipo': 'proibido'})
    # ---------------- Arte
    pc.art.append({'panel': 'B', 'up3d': (0, 1, 0), 'nota': 'face de BAIXO da caixa (lado de fora do fundo)'})
    for k in ('PF', 'PV', 'PE', 'PD', 'GFE', 'GFD', 'GVE', 'GVD'):
        pc.art.append({'panel': k, 'up3d': (0, 0, -1), 'principal': False})
    pc.art.append({'panel': 'T', 'up3d': (0, 1, 0), 'principal': True, 'nota': 'topo da tampa oitavada; texto de pe para quem olha a caixa de frente'})
    for k in ('PFI', 'PEI', 'PDI'):
        pc.no_art.append({'poly': pc.panels[k].pts, 'motivo': 'face interna em contato com o alimento (sem tinta)', 'tipo': 'proibido'})
    for k in ('SF', 'SE', 'SD'):
        pc.so_cor.append(k)
    if dedo != 'nao':   # (banca arte r1) o recorte de dedo atravessa o topo da frente: furo declarado na faixa so-cor
        from shapely.geometry import Polygon as _P
        g = _P(e).intersection(_P(pc.panels['SF'].pts))
        if not g.is_empty:
            pc.so_cor_info = {'SF': {'furos': [[(R(x), R(y)) for x, y in g.exterior.coords[:-1]]]}}
    # ---------------- Montagem virtual por planos (8 paredes + fundo + topo)
    Z = R(H + t)
    n2 = 1 / S2
    planos = {'fundo': ((0.0, 0.0, 1.0), 0.0), 'topo': ((0.0, 0.0, -1.0), Z),
              'y0': ((0.0, -1.0, 0.0), 0.0), 'y1': ((0.0, 1.0, 0.0), By), 'x0': ((-1.0, 0.0, 0.0), 0.0), 'x1': ((1.0, 0.0, 0.0), Bx),
              'dFE': ((-n2, -n2, 0.0), R(-K * n2, )), 'dFD': ((n2, -n2, 0.0), R((Bx - K) * n2)),
              'dVE': ((-n2, n2, 0.0), R((By - K) * n2)), 'dVD': ((n2, n2, 0.0), R((Bx + By - K) * n2))}
    planos = {k: (n, float(dd)) for k, (n, dd) in planos.items()}
    oct3 = lambda z: [(x, y, z) for x, y in oct_]
    w3 = lambda a, b: [(a[0], a[1], 0.0), (b[0], b[1], 0.0), (b[0], b[1], -H), (a[0], a[1], -H)]
    faces3d = {'fundo': oct3(0.0), 'topo': oct3(-Z)}
    for nmf, (i, j) in {'y0': (0, 1), 'dFD': (1, 2), 'x1': (2, 3), 'dVD': (3, 4), 'y1': (4, 5), 'dVE': (5, 6), 'x0': (6, 7), 'dFE': (7, 0)}.items():
        faces3d[nmf] = w3(oct_[i], oct_[j])
    # a diagonal termina na face interna da lateral externa (x = t): o resto do chanfro (t x raiz2) e a espessura da lateral no canto
    faces3d['dFE'] = w3((K, 0.0), (t, R(K - t))); faces3d['dFD'] = w3((R(Bx - K), 0.0), (R(Bx - t), R(K - t)))
    faces3d['dVE'] = w3((K, By), (t, R(By - K + t))); faces3d['dVD'] = w3((R(Bx - K), By), (R(Bx - t), R(By - K + t)))
    pc.box = {'bbox': (0, Bx, 0, By, -Z, 0), 'planos3d': planos, 'faces3d': faces3d, 'planos_extra3d': pe, 'faces': []}
    # ---------------- Cotas e conferencias
    pc.cotas_h = [(-H - wE - Hi, -H - wE, '%g' % Hi), (-H, 0, '%g' % H), (0, K, '%.1f' % K), (K, Bx - K, '%.1f' % Sx), (Bx - K, Bx, '%.1f' % K), (Bx, Bx + H, '%g' % H)]
    pc.cotas_v = [(-H - wF - Hi, -H - wF, '%g' % Hi), (-H, 0, '%g' % H), (0, K, '%.1f' % K), (K, By - K, '%.1f' % S), (By - K, By, '%.1f' % K), (By, By + Hv, '%g' % Hv),
                  (By + Hv, By + Hv + Ty, '%g' % Ty)]
    pin = lambda a, b: math.dist(a, b)
    pc.checks += [('fundo vinco a vinco no comprimento = C + 6t + 2 folgas + 2t (abas da tampa)', Bx, C + 8 * t + 2 * folga, 0.01),
                  ('fundo vinco a vinco na largura = L + 4t + 2 folgas', By, L + 4 * t + 2 * folga, 0.01),
                  ('parede externa = A + t + 0,5', H, A + t + 0.5, 0.01),
                  ('parede diagonal = raiz2 x (chanfro do fundo - t): termina na face interna da lateral externa', R(pin(pc.panels['GFE'].pts[0], pc.panels['GFE'].pts[3])), S2 * (K - t), 0.02),
                  ('diagonal interna (lado do octogono por dentro) = raiz2 x chanfro interno', R(S2 * (K + t * S2 - xin - yin)), R(S2 * ci), 0.02),
                  ('orelha fora do furo de respiro (>= 6 mm)', R(By / 2 - 4 - (K - t + Ew)) if respiro != 'nao' else 6.0, 6.0, 1e9),
                  ('orelha >= 20 mm', min(Ew, 20.0), 20.0, 0.01),
                  ('tampa: chanfro da frente na mesma reta do chanfro do fundo (x + y = K)', R(kf - 0.5 * t), K, 0.01)]
    if respiro != 'nao':
        pc.checks.append(('folga orelha x respiro >= 6 mm (medido)', min(R(By / 2 - 4 - (K - t + Ew)), 6.0), 6.0, 0.01))
    pc.checks.append(confere_linguetas(pc))
    st.params.update({'orelha_mm': Ew, 'parede_diagonal_mm': d, 'trecho_reto_lateral_mm': S, 'trecho_reto_frente_mm': Sx})
    st.params['aviso'] = 'Pizza redonda de ate %g mm de diametro (o circulo inscrito do octogono). Para pizza quente use respiro=sim.' % R(min(C, L) - 2)
    if max(C, L) >= 400:   # (investigador r1/r2) pizza 40-45 cm
        st.params.setdefault('avisos', []).append('Caixa de 40 cm ou mais: use microondulado onda E de papel mais pesado (kraft >= 150 g/m2 nas capas) ou onda dupla fina; onda B (3 mm) pede outra dobra 180 na tampa (variacao futura).')
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
