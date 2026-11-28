# -*- coding: utf-8 -*-
"""MOLDERTO - pecas comuns reutilizadas pelos geradores: corpo de 4 paineis colado (tubo),
fecho de tampa encaixada (tampa + lingueta + abas de po), bandeja de cantos colados e luva."""
import math
from molderto import Piece, R, fillet, rect, rrect, circle, FOLGA

from shapely.geometry import Polygon as _Pg, LineString as _Ls


def cola_recuada(pts, axis, rec=2.0):
    """Area de cola recuada 'rec' mm do vinco (a sangria da face vizinha pode entrar ate ali)."""
    g = _Pg(pts).difference(_Ls(axis).buffer(rec, cap_style=2))
    return [(R(x), R(y)) for x, y in g.exterior.coords[:-1]]


H1 = 3.0     # altura do chanfro de entrada da tampa (mm)
SH = 6.0     # ombro reto da aba de po junto da tampa (mm)


def medidas_tubo(C, L, t):
    Wc = R(C + t); Wl = R(L + t)
    G = R(max(8, min(15, 0.5 * L)))
    return Wc, Wl, G


def corpo_tubo(pc, C, L, t, bot, top, nomes=None, chanfro_base=None):
    """glue | V (verso) | LE | F (frente) | LD. bot/top = dict com o nivel y do vinco de cada painel."""
    Wc, Wl, G = medidas_tubo(C, L, t)
    x = [0, Wc, Wc + Wl, 2 * Wc + Wl, 2 * Wc + 2 * Wl - t]
    nm = {'V': ('Verso', 'Back'), 'LE': ('Lateral esquerda', 'Left side'), 'F': ('Frente', 'Front'), 'LD': ('Lateral direita', 'Right side')}
    if nomes: nm.update(nomes)
    ids = ['V', 'LE', 'F', 'LD']
    for i, k in enumerate(ids):
        par = None if i == 0 else ids[i - 1]
        ax = None
        if i:
            ya = max(bot[k], bot[par]); yb = min(top[k], top[par])
            ax = [(x[i], ya), (x[i], yb)]
        pc.add(k, nm[k][0], nm[k][1], 'face', rect(x[i], bot[k], x[i + 1], top[k]), par, ax, 90)
    yb = max(bot['V'], bot['LD']) + 1.0; yt = min(top['V'], top['LD']) - 1.0
    ch = R(min(4.0, G * 0.3))
    # chanfro_base: no fundo automatico a base da aba de cola sobe a 45 graus para nao colar na aba do fundo dobrada para dentro
    gp = [(0, yb), (-G, yb + (ch if chanfro_base is None else G + chanfro_base)), (-G, yt - ch), (0, yt)]
    pc.add('COLA', 'Aba de cola', 'Glue flap', 'glue', gp, 'V', [(0, yb), (0, yt)], 90)
    gc = cola_recuada(gp, [(0, yb), (0, yt)])
    pc.glue.append({'panel': 'COLA', 'target': 'LD', 'poly': gc, 'lado': 'frente',
                    'nota': 'cola no lado impresso da aba (sem tinta, verniz ou laminacao); gruda por dentro da Lateral direita'})
    pc.no_art.append({'poly': gc, 'motivo': 'cola', 'tipo': 'proibido'})
    # faixa da Lateral direita que recebe a aba de cola fica por dentro: nao afeta a arte externa
    pc.checks.append(('largura planificada do corpo = G + 2(C+t) + 2(L+t) - t', x[4] + G, G + 2 * (C + t) + 2 * (L + t) - t, 0.01))
    pc.checks.append(('vinco a vinco C = C + t', Wc, C + t, 0.01))
    pc.checks.append(('vinco a vinco L = L + t', Wl, L + t, 0.01))
    return x, Wc, Wl, G


def _dust_canon(W, Dd, t, e, slit, shared=False, nt=None):
    """Aba de po em coordenadas locais: u = 0 no lado da tampa ate W no lado da lingueta; v para fora.
    Lado da tampa: a aba nunca passa do proprio vinco; entra 0,8 mm em 2 mm e segue a 45 graus
    (entre a aba e a tampa fica uma cunha em V de refugo, 2 facas que se encontram no canto)."""
    nt = R(t + 1.0) if nt is None else R(nt)   # recuo para a lingueta passar entre a aba e a parede (27/11: ondulado usa 1,5t + 1)
    hs2 = R(e + slit - 0.5) if slit > 0 else 0
    # (28/11, revisao geral 27/11 - corte) do lado da tampa com painel vizinho (shared): a aba comeca 1,5 mm depois da quina
    # (como a E0044). Antes saia uma lasca de 21,8 graus x 0,4 mm entre a borda do painel da tampa e o chanfro da aba.
    u0 = 1.5 if shared else 0.0
    cm = R(min(Dd - 2.0 - 1.0, 0.4 * W - u0))
    pts = [(u0, 0), (u0 + 0.8, 2.0)]; rad = {}
    if Dd - (2.0 + cm) < 3.0:
        pts.append((u0 + 0.8 + (Dd - 2.0), Dd))
    else:
        pts.append((u0 + 0.8 + cm, 2.0 + cm)); pts.append((u0 + 0.8 + cm, Dd)); rad[len(pts) - 1] = 2.0
    top_i = len(pts)
    if slit > 0:
        tp = (Dd - hs2 - nt) * math.tan(math.radians(8))
        pts += [(W - nt - tp, Dd), (W - nt, hs2 + nt), (W, hs2), (W, 0)]
    else:
        tp = (Dd - 2.0) * math.tan(math.radians(8))
        pts += [(W - nt - tp, Dd), (W - nt, 2.0), (W, 0)]
    rad[top_i] = 3.0
    return fillet(pts, rad), u0


def fecho_tampa(pc, xs, Wc, Wl, C, L, t, lid_on, yL, dr, suf, trava=True, nome_tampa=('Tampa', 'Lid'), up=(0, 0, 1), art=True, ondulado=False):
    """(27/11) ondulado=True: folga lateral e = t/2 + 1, lingueta Tk = max(15; min(30; 0,2L + 6)), passagem da aba de po nt = 1,5t + 1 (banca de vinco). Cartao: igual ao aprovado."""
    """Tampa encaixada (tampa + lingueta + 2 abas de po). lid_on = 'V' ou 'F'. dr = +1 (em cima) ou -1 (embaixo).
    yL = nivel do vinco da tampa; as abas de po vincam 1 espessura abaixo (a tampa assenta por cima delas)."""
    e = R(t / 2 + (1.0 if ondulado else FOLGA))
    xa, xb = (xs[0], xs[1]) if lid_on == 'V' else (xs[2], xs[3])
    Dl = R(Wl - t + min(t / 2, 1.0)) if ondulado else R(Wl - t)   # (28/11, revisao geral) ondulado: L + min(t/2; 1 mm) (encaixe firme; onda B nao estufa a Frente). Cartao: L, aprovado
    Tk = R(max(15, min(30, 0.2 * L + 6))) if ondulado else R(max(10, min(20, 0.35 * L + 5)))
    slit = R(min(6.0, max(3.0, 0.07 * C))) if trava else 0.0
    yD = yL - dr * t
    Y = lambda v: R(yL + dr * v)
    lid = [(xa, Y(0)), (xb, Y(0)), (xb - e, Y(H1)), (xb - e, Y(Dl)), (xa + e, Y(Dl)), (xa + e, Y(H1))]
    pc.add('T' + suf, nome_tampa[0], nome_tampa[1], 'face', lid, lid_on, [(xa, Y(0)), (xb, Y(0))], 90)
    y0 = Dl
    rk = min(0.6 * Tk, (xb - xa) * 0.2)
    tk = fillet([(xa + e, Y(y0)), (xb - e, Y(y0)), (xb - e - 1.0, Y(y0 + Tk)), (xa + e + 1.0, Y(y0 + Tk))], {2: rk, 3: rk})
    pc.add('LG' + suf, 'Lingueta', 'Tuck flap', 'tuck', tk, 'T' + suf, [(xa + e + slit, Y(y0)), (xb - e - slit, Y(y0))], 90)
    pc.no_art.append({'poly': tk, 'motivo': 'aba escondida (lingueta entra na caixa)', 'tipo': 'escondido_aceita_sangria'})
    Dd = R(min(C / 2 - 1.0, 0.75 * Wl))
    for sid in ('LE', 'LD'):
        if sid == 'LE':
            x_ls, su, W, shared = (xs[1], 1, Wl, True) if lid_on == 'V' else (xs[2], -1, Wl, True)
        else:
            x_ls, su, W, shared = (xs[4], -1, R(xs[4] - xs[3]), False) if lid_on == 'V' else (xs[3], 1, R(xs[4] - xs[3]), True)
        can, u0 = _dust_canon(W, Dd, t, e, slit, shared, nt=(1.5 * t + 1.0) if ondulado else None)
        pts = [(R(x_ls + su * u), R(yD + dr * v)) for u, v in can]
        pc.add('AP' + suf + sid, 'Aba de po', 'Dust flap', 'dust', pts, sid, [(R(x_ls + su * u0), yD), (R(x_ls + su * W), yD)], 90)
        pc.no_art.append({'poly': pts, 'motivo': 'aba escondida (fica sob a tampa)', 'tipo': 'escondido_aceita_sangria'})
    if art:
        pc.art.append({'panel': 'T' + suf, 'up3d': up, 'nota': 'texto de pe para quem olha a caixa de frente'})
    return {'e': e, 'Dl': Dl, 'Tk': Tk, 'slit': slit, 'Dd': Dd}


def visor(pc, xs, y0, y1, tipo):
    """Janela na Frente (variacao). tipo: 'retangular' | 'redondo'."""
    xa, xb = xs[2], xs[3]
    w = xb - xa; h = y1 - y0
    m = max(10.0, 0.18 * min(w, h))
    if tipo == 'redondo':
        r = min(w, h) / 2 - m
        pts = circle((xa + xb) / 2, (y0 + y1) / 2 + h * 0.08, r)
    else:
        pts = rrect(xa + m, y0 + h * 0.30, xb - m, y1 - m, 4.0)
    pc.extra_cuts.append({'pts': pts, 'closed': True, 'nome': 'visor'})
    pc.no_art.append({'poly': pts, 'motivo': 'visor (abertura; recebe acetato colado por dentro com 8 mm de sobra)', 'tipo': 'proibido'})


def bandeja(pc, C, L, A, t, up_paredes=(0, 0, -1), nome_base=('Fundo', 'Base'), principal=False, por_baixo=True, g_aba=None):
    """Bandeja de 4 cantos colados. Base na origem; paredes dobram para longe de quem olha.
    por_baixo=True: a peca e vista por baixo (fundo/gaveta), entao esquerda/direita da caixa montada ficam trocadas na faca."""
    Bx = R(C + 3 * t); By = R(L + t); Hw = R(A + t / 2)
    g = R(max(8, min(15, L / 2 - 1.5, Hw - 2))) if g_aba is None else R(min(g_aba, L / 2 - 1.5, Hw - 2))   # (rodada 4) g_aba: ondulado usa abas maiores
    nE, nD = (('Parede direita', 'Right wall'), ('Parede esquerda', 'Left wall')) if por_baixo else (('Parede esquerda', 'Left wall'), ('Parede direita', 'Right wall'))
    pc.add('B', nome_base[0], nome_base[1], 'face', rect(0, 0, Bx, By))
    # paredes frente/verso recuam 1 espessura em cada ponta: a aba de cola dobra por dentro da parede esquerda/direita
    pc.add('PF', 'Parede frente', 'Front wall', 'face', rect(t, -Hw, Bx - t, 0), 'B', [(t, 0), (Bx - t, 0)], 90)
    pc.add('PV', 'Parede verso', 'Back wall', 'face', rect(t, By, Bx - t, By + Hw), 'B', [(t, By), (Bx - t, By)], 90)
    pc.add('PE', nE[0], nE[1], 'face', rect(-Hw, 0, 0, By), 'B', [(0, 0), (0, By)], 90)
    pc.add('PD', nD[0], nD[1], 'face', rect(Bx, 0, Bx + Hw, By), 'B', [(Bx, 0), (Bx, By)], 90)
    tp = R(max(1.5, g * math.tan(math.radians(12))))
    c0 = 1.5 if t < 1 else R(t + 1.0)     # (rodada 3) cartao: 1,5 mm acima do vinco; (rodada 4) ondulado: t + 1 (bojo da dobra da base)
    rl = R(max(2.0, g * math.tan(math.radians(15))))   # alivio em cunha de 15 graus
    for wall, ysg, y_h in (('PF', -1, 0.0), ('PV', 1, By)):
        for end, xsg, x_h, tgt in (('E', -1, t, 'PE'), ('D', 1, Bx - t, 'PD')):
            loc = fillet([(0, c0), (g, c0 + rl), (g, Hw - tp), (0, Hw)], {1: 1.5, 2: 1.5})
            pts = [(R(x_h + xsg * a), R(y_h + ysg * b)) for a, b in loc]
            pid = 'C' + wall[1] + end
            ax = [(x_h, R(y_h + ysg * c0)), (x_h, R(y_h + ysg * Hw))]
            pc.add(pid, 'Aba de cola', 'Glue tab', 'glue', pts, wall, ax, 90)
            gc = cola_recuada(pts, ax, 2.0 if t < 1 else R(t + 1.0))   # (rodada 4) ondulado: cola recua t + 1 da dobra
            pc.glue.append({'panel': pid, 'target': tgt, 'poly': gc, 'lado': 'frente',
                            'nota': 'cola no lado impresso da aba (sem tinta/verniz); gruda por dentro da ' + pc.panels[tgt].pt.lower()})
            pc.no_art.append({'poly': gc, 'motivo': 'cola', 'tipo': 'proibido'})
    pc.box = {'bbox': (0, Bx, 0, By, -Hw, 0), 'faces': ['z1', 'x0', 'x1', 'y0', 'y1']}
    pc.art.append({'panel': 'B', 'up3d': (0, 1, 0), 'principal': principal,
                   'nota': 'face externa do topo da tampa' if not por_baixo else 'face de BAIXO (externa) da peca; o interior nao e impresso'})
    for w in ('PF', 'PV', 'PE', 'PD'):
        pc.art.append({'panel': w, 'up3d': up_paredes})
    pc.cotas_h = [(-Hw, 0, '%g' % Hw), (0, Bx, '%g' % Bx), (Bx, Bx + Hw, '%g' % Hw)]
    pc.cotas_v = [(-Hw, 0, '%g' % Hw), (0, By, '%g' % By), (By, By + Hw, '%g' % Hw)]
    pc.checks += [('base vinco a vinco no comprimento = C + 3t (2 abas de cola + parede)', Bx, C + 3 * t, 0.01),
                  ('base vinco a vinco na largura = L + t', By, L + t, 0.01),
                  ('altura da parede = A + t/2', Hw, A + t / 2, 0.01),
                  ('planificado X = C + 3t + 2(A + t/2)', pc.bounds()[2] - pc.bounds()[0], C + 3 * t + 2 * (A + t / 2), 0.01),
                  ('planificado Y = L + t + 2(A + t/2)', pc.bounds()[3] - pc.bounds()[1], L + t + 2 * (A + t / 2), 0.01)]
    return Bx, By, Hw, g


def recorte_meia_lua(pts, cx, cy, r, rr=2.0):
    """(rodada 3) Recorte de dedo em meia-lua numa borda livre, com as 2 quinas (onde o arco encontra a borda) arredondadas rr mm.
    So a regiao do recorte e alterada; o resto do painel (vincos/cantos) fica igual."""
    from shapely.geometry import Polygon as _P, Point as _Pt, box as _bx
    P = _P(pts)
    cut = P.difference(_Pt(cx, cy).buffer(r, 32))
    rounded = cut.buffer(-rr, join_style=1).buffer(rr, join_style=1)
    zone = _bx(cx - r - 3 * rr, cy - r - 3 * rr, cx + r + 3 * rr, cy + r + 3 * rr)
    g = cut.difference(zone).union(rounded.intersection(zone)).buffer(0)
    if g.geom_type != 'Polygon': g = max(g.geoms, key=lambda q: q.area)
    return [(R(x), R(y)) for x, y in g.exterior.coords[:-1]]
