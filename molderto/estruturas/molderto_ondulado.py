# -*- coding: utf-8 -*-
"""MOLDERTO - pecas de papelao ondulado / caixas sem cola de paredes duplas (paredes "roladas" com abas de canto/orelhas
presas entre as duas camadas e linguetas que travam em fendas no fundo). Base comum de:
E0008 caixa correio (FEFCO 0427), E0009 bandeja sem cola de paredes duplas (FEFCO 0422 / 0423), E0010 caixa de pizza.

Convencoes (iguais a molderto.py): vista pelo lado EXTERNO (impresso); +90 = dobra para longe de quem olha.
Faca vista por BAIXO (lado de fora do fundo): o lado x<0 da faca e a lateral DIREITA da caixa montada (vista de frente).
"""
import math
from shapely.geometry import Polygon, Point, box as sbox
from molderto import R, fillet, rect, rrect, circle


def _tabs_far_edge(x0, x1, y_edge, sgn, n, wt, tl):
    """Borda livre de uma parede interna, de x0 a x1 (em qualquer sentido) no nivel y_edge, com n linguetas de
    travamento (largura wt, comprimento tl, para o lado sgn). Devolve (pontos, raios por indice, centros)."""
    lo, hi = min(x0, x1), max(x0, x1)
    cs = [lo + (hi - lo) * (k + 1) / (n + 1) for k in range(n)]
    seq = [((lo, y_edge), 0)]
    for c in cs:
        a, b = c - wt / 2, c + wt / 2
        seq += [((a - 1.0, y_edge), 1.0), ((a, y_edge + sgn * tl), 0.8), ((b, y_edge + sgn * tl), 0.8), ((b + 1.0, y_edge), 1.0)]
    seq.append(((hi, y_edge), 0))
    if x0 > x1: seq = seq[::-1]
    pts = [p for p, r in seq]; rad = {i: r for i, (p, r) in enumerate(seq) if r}
    return pts, rad, cs


def _strip(x0, x1, y0, sg, w, c):
    """Faixa (entre 2 vincos) que nasce na borda y0 (de x0 a x1) e vai para o lado sg com largura w.
    Pontas chanfradas c mm junto ao vinco de origem: o canto interno do contorno fica a 135 graus (nao rasga)."""
    return [(x0 + c, y0), (x1 - c, y0), (x1, y0 + sg * c), (x1, y0 + sg * w), (x0, y0 + sg * w), (x0, y0 + sg * c)] if sg * (x1 - x0) > 0 else \
           [(x0 - c, y0), (x1 + c, y0), (x1, y0 + sg * c), (x1, y0 + sg * w), (x0, y0 + sg * w), (x0, y0 + sg * c)]


def _swap(pts):
    return [(y, x) for x, y in pts]


def caixa_parede_dupla(pc, C, L, A, t, rolar=('E', 'D', 'F'), tampa=True, dedo=False, respiro=False, folga=0.5,
                       nomes_tampa=('Tampa', 'Lid'), food=False):
    """Monta na Piece pc o fundo + paredes (+ tampa) de uma caixa sem cola (FEFCO 0427 / 0422).
    rolar: paredes de camada dupla ('E' = lado x<0 da faca, 'D' = lado x>Bx, 'F' = frente y<0). Verso sempre simples.
    Rolagem com VINCO DUPLO: parede externa | faixa do topo (largura = vao entre as camadas) | parede interna.
    Orelhas nascem da Frente e do Verso (vinco 1t para dentro) e ficam presas entre as camadas das laterais roladas.
    Tampa: frente e laterais com faixa dobrada 180 graus por baixo da tampa (vinco duplo) e aba/lingueta descendo por dentro."""
    rolE = 'E' in rolar; rolD = 'D' in rolar; rolF = 'F' in rolar
    nE = 3 if rolE else 1; nD = 3 if rolD else 1            # camadas na lateral (externa + orelha + interna)
    nF = (2 if rolF else 1) + (1 if tampa else 0)          # frente: externa (+interna) (+lingueta da tampa)
    Bx = R(C + (nE + nD) * t + 2 * folga + (2 * t if tampa else 0))   # + abas laterais da tampa por dentro
    By = R(L + (nF + 1) * t + 2 * folga)
    H = R(A + t + 0.5)                                     # parede externa (vinco a vinco)
    Hi = R(H - t - 0.5)                                    # parede interna: borda livre 1,25 mm acima do fundo (t 1,5)
    Hv = R(H + 1.5 * t) if tampa else H                    # a tampa assenta sobre as faixas dobradas (1 camada a mais)
    wE = R(2 * t + 0.5)                                    # faixa do topo da lateral rolada (orelha entre as camadas)
    wF = R(t + 0.5)                                        # faixa do topo da frente rolada
    Tl = R(t + 1.5) if t >= 1.0 else R(t + 1.2)            # lingueta atravessa o fundo inteiro (sobra 0,25 mm por baixo); (27/11 0h17) cartao: sobra <= 0,7 mm (nao manca)
    wt = R(max(12, min(25, 0.12 * C)))
    c = 1.5                                                # chanfro das pontas das faixas/orelhas junto ao vinco
    xl = R(t) if rolE else 0.0; xr = R(Bx - t) if rolD else Bx   # Frente/Verso entram entre as laterais externas
    info = {'Bx': Bx, 'By': By, 'H': H, 'Hi': Hi, 'Hv': Hv, 'Tl': Tl, 'wE': wE, 'wF': wF}
    pe = {}
    pc.add('B', 'Fundo (por baixo)', 'Bottom (underside)', 'face', rect(0, 0, Bx, By))
    # ---------------- Frente
    pc.add('PF', 'Frente', 'Front', 'face', rect(xl, -H, xr, 0), 'B', [(xl, 0), (xr, 0)], 90)
    slots = []
    if rolF:
        xi0 = R(nE * t + folga + (t if tampa else 0)); xi1 = R(Bx - nD * t - folga - (t if tampa else 0))
        xi0 = R(nE * t + folga); xi1 = R(Bx - nD * t - folga)
        pc.add('SF', 'Topo da frente', 'Front top edge', 'reforco', _strip(xi0, xi1, -H, -1, wF, min(c, wF - 0.3)), 'PF',
               [(xi0 + min(c, wF - 0.3), -H), (xi1 - min(c, wF - 0.3), -H)], 90)
        y1 = R(-H - wF)
        nt = 2 if C < 260 else 3
        tp, rd, cs = _tabs_far_edge(xi1, xi0, y1 - Hi, -1, nt, wt, Tl)
        pts = fillet([(xi0, y1), (xi1, y1)] + tp, {k + 2: v for k, v in rd.items()})
        pc.add('PFI', 'Frente interna', 'Inner front', 'reforco', pts, 'SF', [(xi0, y1), (xi1, y1)], 90)
        for cc in cs:     # fenda atravessa o vinco Fundo/Frente (sem ponte fina): de -1,0 ate a face da frente interna + 1,0
            slots.append(rrect(cc - wt / 2 - 0.75, -1.0, cc + wt / 2 + 0.75, R(wF + t / 2 + 1.0), 1.0))
        pe['y0i'] = (1, wF)
    # ---------------- Verso
    if tampa and (xl > 0 or xr < Bx):   # topo do Verso chanfrado 1t x 45: canto interno da dobradica da tampa a 135 graus
        cv = R(t)
        pc.add('PV', 'Verso', 'Back', 'face', [(xl, By), (xr, By), (xr, By + Hv - cv), (R(xr - cv), By + Hv), (R(xl + cv), By + Hv), (xl, By + Hv - cv)],
               'B', [(xl, By), (xr, By)], 90)
        xhl, xhr = R(xl + cv), R(xr - cv)
    else:
        pc.add('PV', 'Verso', 'Back', 'face', rect(xl, By, xr, By + Hv), 'B', [(xl, By), (xr, By)], 90)
        xhl, xhr = xl, xr
    # ---------------- Laterais
    yi0 = R(t + folga); yi1 = R(By - t - folga)
    for lado, rol in (('E', rolE), ('D', rolD)):
        sg = -1 if lado == 'E' else 1
        xb = 0.0 if lado == 'E' else Bx
        nm = ('Lateral direita', 'Right side') if lado == 'E' else ('Lateral esquerda', 'Left side')
        pid = 'P' + lado
        xo = R(xb + sg * H)
        pc.add(pid, nm[0], nm[1], 'face', rect(min(xb, xo), 0, max(xb, xo), By), 'B', [(xb, 0), (xb, By)], 90)
        if not rol: continue
        cE = min(c, wE - 0.3)                              # (27/11 0h17) cartao fino: faixa < 1,5 mm -> chanfro menor (poligono valido)
        st_ = _swap(_strip(yi0, yi1, xo, sg, wE, cE))
        pc.add('S' + lado, 'Topo da ' + nm[0].lower(), nm[1] + ' top edge', 'reforco', st_, pid, [(xo, yi0 + cE), (xo, yi1 - cE)], 90)
        x1 = R(xo + sg * wE)
        tp, rd, cs = _tabs_far_edge(yi1, yi0, 0, 1, 2 if L < 260 else 3, wt, Tl)
        far = [(R(x1 + sg * (Hi + v)), u) for u, v in tp]
        pts = fillet([(x1, yi0), (x1, yi1)] + far, {k + 2: v for k, v in rd.items()})
        pc.add(pid + 'I', nm[0] + ' interna', 'Inner ' + nm[1].lower(), 'reforco', pts, 'S' + lado, [(x1, yi0), (x1, yi1)], 90)
        for cc in cs:     # fenda atravessa o vinco Fundo/Lateral
            a0 = R(xb + sg * 1.0); a1 = R(xb - sg * (wE + t / 2 + 1.0))   # (05/12 03h17, banca E0097) fenda 1 mm na parede e wE + t/2 + 1 no FUNDO (antes estava espelhada: a lingueta em x = wE nao entrava)
            slots.append(rrect(min(a0, a1), cc - wt / 2 - 0.75, max(a0, a1), cc + wt / 2 + 0.75, 1.0))
        pe['x%di' % (0 if lado == 'E' else 1)] = (0, R(xb - sg * wE))
        pe['x%de' % (0 if lado == 'E' else 1)] = (0, R(xb - sg * t))
        if respiro:
            for frac in (0.3, 0.7):
                yy = By * frac; hh = 0.55 * Hi
                for xx in (xb + sg * hh, xo + sg * (wE + H - hh)):   # furo alinhado nas 2 camadas
                    cp = circle(R(xx), R(yy), 4.0, 32)
                    pc.extra_cuts.append({'pts': cp, 'closed': True, 'nome': 'respiro'})
                    pc.no_art.append({'poly': cp, 'motivo': 'furo de respiro', 'tipo': 'proibido'})
    # ---------------- Orelhas (abas de canto) da Frente e do Verso
    He = R(Hi - 1.5); v0 = R(max(3.0, 2 * t))
    for wall, y_base, ys in (('PF', 0.0, -1), ('PV', By, 1)):
        for lado, rol, xh, sg in (('E', rolE, xl, -1), ('D', rolD, xr, 1)):
            if not rol: continue
            Ew = R(min(By / 2 - 2.0, max(20.0, 0.9 * H)))
            ch = R(min(6.0, 0.25 * Ew)); cht = R(min(8.0, 0.3 * He))
            loc = fillet([(0, v0 + c), (c, v0), (Ew - ch, v0), (Ew, v0 + ch), (Ew, He - cht), (Ew - cht, He), (c, He), (0, He - c)],
                         {3: 1.0, 4: 2.0, 5: 2.0})
            pts = [(R(xh + sg * u), R(y_base + ys * v)) for u, v in loc]
            pid = 'O' + wall[1] + lado
            ax = [(xh, R(y_base + ys * (v0 + c))), (xh, R(y_base + ys * (He - c)))]
            pc.add(pid, 'Orelha', 'Corner flap', 'dust', pts, wall, ax, 90)
            pc.no_art.append({'poly': pts, 'motivo': 'orelha escondida entre as camadas da lateral', 'tipo': 'escondido_aceita_sangria'})
    for s_ in slots:
        pc.extra_cuts.append({'pts': s_, 'closed': True, 'nome': 'fenda de travamento'})
        pc.no_art.append({'poly': s_, 'motivo': 'fenda de travamento (furo)', 'tipo': 'proibido'})
    # ---------------- Recorte de dedo (atravessa frente externa, faixa e frente interna)
    if dedo and rolF:
        r = R(min(14, 0.08 * Bx + 4)); hh = R(min(10, 0.35 * Hi))
        yc = -H - wF / 2
        e = [(R(Bx / 2 + r * math.cos(a)), R(yc + hh * math.sin(a))) for a in [2 * math.pi * k / 40 for k in range(40)]]
        pc.extra_cuts.append({'pts': e, 'closed': True, 'nome': 'recorte de dedo'})
        pc.no_art.append({'poly': e, 'motivo': 'recorte de dedo', 'tipo': 'proibido'})
        pc.panels['PF'].cover = rect(xl, -H, xr, 0)
        info['dedo'] = (2 * r, hh)
    # ---------------- Tampa
    if tampa:
        Y0 = R(By + Hv); Ty = R(By + 0.5 * t)
        pc.add('T', nomes_tampa[0], nomes_tampa[1], 'face', rect(0, Y0, Bx, Y0 + Ty), 'PV', [(xhl, Y0), (xhr, Y0)], 90)
        # frente da tampa: faixa (vinco duplo) dobra 180 por baixo da tampa e a lingueta desce por tras da frente dupla
        wL = R(nF * t - t + 0.5 + 0.5 * t) if rolF else R(t + 0.5)    # = 2,5t + 0,5 com frente rolada
        xa = R(nE * t + folga + 0.5); xb2 = R(Bx - nD * t - folga - 0.5)
        yT = R(Y0 + Ty)
        pc.add('TSF', 'Faixa da lingueta', 'Tuck hinge strip', 'reforco', _strip(xa, xb2, yT, 1, wL, c), 'T', [(xa + c, yT), (xb2 - c, yT)], 180)
        Hf = R(min(H - 2 * t - 2.0, max(15.0, 0.8 * H)))
        rk = R(min(10.0, 0.3 * Hf))
        y2 = R(yT + wL)
        tk = fillet([(xa, y2), (xb2, y2), (xb2 - 1.5, y2 + Hf), (xa + 1.5, y2 + Hf)], {2: rk, 3: rk})
        pc.add('TL', 'Lingueta da tampa', 'Lid tuck flap', 'tuck', tk, 'TSF', [(xa, y2), (xb2, y2)], -90)
        pc.no_art.append({'poly': tk, 'motivo': 'lingueta escondida (entra por tras da frente)', 'tipo': 'escondido_aceita_sangria'})
        pe['y0t'] = (1, R(-0.5 * t + wL))
        # laterais da tampa: faixa 180 por baixo da tampa (sobre o topo da lateral rolada) + aba descendo por dentro
        wS = R(nE * t + 0.5 * t + 0.5) if rolE else R(t + 0.5)   # aba no plano 3t + t/2 + 0,5: vao entre as abas = C
        fa = R(Y0 + t + 1.0); fb = R(Y0 + By - wL - 0.5)
        Fd = R(min(Hi - 3.0, max(12.0, 0.7 * H)))
        cf = R(min(0.6 * Fd, 15.0, (fb - fa) * 0.3))
        for lado, xe, sg in (('E', 0.0, -1), ('D', Bx, 1)):
            st_ = _swap(_strip(fa, fb, xe, sg, wS, c))
            pc.add('TS' + lado, 'Faixa da aba lateral', 'Side flap hinge strip', 'reforco', st_, 'T', [(xe, fa + c), (xe, fb - c)], 180)
            x2 = R(xe + sg * wS)
            loc = fillet([(0, 0), (Fd, cf), (Fd, (fb - fa) - cf), (0, fb - fa)], {1: 3.0, 2: 3.0})
            pts = [(R(x2 + sg * u), R(fa + v)) for u, v in loc]
            pc.add('TA' + lado, 'Aba lateral da tampa', 'Lid side flap', 'dust', pts, 'TS' + lado, [(x2, fa), (x2, fb)], -90)
            pc.no_art.append({'poly': pts, 'motivo': 'aba escondida (desce por dentro da lateral)', 'tipo': 'escondido_aceita_sangria'})
            pe['x%da' % (0 if lado == 'E' else 1)] = (0, R(xe - sg * wS))
        for k in ('TSF', 'TSE', 'TSD'):
            pc.no_art.append({'poly': pc.panels[k].pts, 'motivo': 'faixa escondida por baixo da tampa', 'tipo': 'escondido_aceita_sangria'})
        info.update({'Y0': Y0, 'Ty': Ty, 'Hf': Hf, 'Fd': Fd, 'wL': wL, 'wS': wS})
    # ---------------- Arte
    pc.art.append({'panel': 'B', 'up3d': (0, 1, 0), 'nota': 'face de BAIXO da caixa (lado de fora do fundo)'})
    for k in ('PF', 'PV', 'PE', 'PD'):
        pc.art.append({'panel': k, 'up3d': (0, 0, -1), 'principal': (k == 'PF' and not tampa)})
    if tampa:
        pc.art.append({'panel': 'T', 'up3d': (0, 1, 0), 'principal': True, 'nota': 'topo da tampa; texto de pe para quem olha a caixa de frente'})
    for k in ('PFI', 'PEI', 'PDI'):
        if k not in pc.panels: continue
        if food:
            pc.no_art.append({'poly': pc.panels[k].pts, 'motivo': 'face interna em contato com o alimento (sem tinta)', 'tipo': 'proibido'})
        else:
            pc.art.append({'panel': k, 'up3d': (0, 0, -1), 'nota': 'face INTERNA (aparece com a caixa aberta): a impressao da parede rolada fica para dentro'})
    for k in ('SF', 'SE', 'SD'):
        if k in pc.panels: pc.so_cor.append(k)
    pc.box = {'bbox': (0, Bx, 0, By, -(H + t) if tampa else -H, 0),   # com tampa: topo = tampa sobre as faixas (modelo de espessura zero)
               'faces': ['x0', 'x1', 'y0', 'y1', 'z1'] + (['z0'] if tampa else []), 'planos_extra': pe}
    pc.checks += [('fundo vinco a vinco no comprimento = C + camadas das laterais x t + 2 folgas (+2t das abas da tampa)', Bx, C + (nE + nD) * t + 2 * folga + (2 * t if tampa else 0), 0.01),
                  ('fundo vinco a vinco na largura = L + camadas frente/verso x t + 2 folgas', By, L + (nF + 1) * t + 2 * folga, 0.01),
                  ('parede externa = A + t + 0,5', H, A + t + 0.5, 0.01),
                  ('parede interna = parede externa - t - 0,5 (medida do 2o vinco)', Hi, H - t - 0.5, 0.01)]
    pc.checks.append(confere_linguetas(pc))
    return info


def confere_linguetas(pc, ids=('PEI', 'PDI', 'PFI')):
    """(05/12 03h17, banca E0097) Montagem virtual: cada ponta de lingueta que passa por baixo do fundo (z > 0,1) tem que cair
    DENTRO de uma fenda (com 0,3 mm de margem). Devolve a check (descricao, medido, esperado, tol) para pc.checks."""
    from shapely.geometry import Point as _Pt
    pc.orient_axes()
    f3 = pc.fold3d()
    fendas = [Polygon(c['pts']) for c in pc.extra_cuts if 'fenda' in c.get('nome', '')]
    fora = 0; tot = 0
    for k in ids:
        if k not in f3: continue
        P = f3[k][1]
        for x, y, z in P:
            if z > 0.1:
                tot += 1
                if not any(g.buffer(-0.3).contains(_Pt(x, y)) for g in fendas): fora += 1
    return ('linguetas das paredes internas entram nas fendas do fundo (montagem 3D; pontas fora = %d de %d)' % (fora, tot), fora, 0, 0)
