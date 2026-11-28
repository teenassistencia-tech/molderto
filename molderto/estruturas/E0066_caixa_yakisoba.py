# -*- coding: utf-8 -*-
"""E0066 - Caixa yakisoba / comida chinesa (oyster pail, Chinese take-out box). Cartao proprio para alimentos.
Fundo retangular, 4 paredes inclinadas para fora (boca maior que o fundo), cantos em FOLE sem corte (estanque):
cada canto vira uma aleta dupla que deita POR DENTRO da parede da frente/costas e cola ali (verso com verso).
Topo: 2 abas laterais pequenas (dobram primeiro) + 2 tampas grandes (costas por baixo, frente por cima) que travam
com lingueta (2 orelhas de trava) na fenda da tampa das costas.
C x L = fundo interno, A = altura interna, inclinacao das paredes 8 a 15 graus (padrao 10).
Uso: python E0066_caixa_yakisoba.py C L A [t] [--var inclinacao=10]"""
import math
from shapely.geometry import Polygon
from molderto import Structure, Piece, R, rect, rrect, circle, fillet, cli

CODE, SLUG = 'E0066', 'caixa_yakisoba'
SIZES = [(75, 60, 75), (90, 70, 95), (105, 85, 115)]


def _mirror(pts, a, b):
    ax, ay = a; dx, dy = b[0] - a[0], b[1] - a[1]; L2 = dx * dx + dy * dy
    out = []
    for x, y in pts:
        k = ((x - ax) * dx + (y - ay) * dy) / L2
        px, py = ax + k * dx, ay + k * dy
        out.append((R(2 * px - x), R(2 * py - y)))
    return out


def build(C, L, A, t=0.45, inclinacao='10'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    th_d = float(inclinacao)
    assert 8 <= th_d <= 15, 'inclinacao das paredes de 8 a 15 graus'
    assert 50 <= C <= 200 and 40 <= L <= 160 and 50 <= A <= 200, 'C de 50 a 200; L de 40 a 160; A de 50 a 200 mm'
    assert L <= C, 'L (fundo, lado das abas pequenas) nao pode passar de C (os foles deitam nas paredes de comprimento C)'
    th = math.radians(th_d)
    Bx, By = R(C + t), R(L + t)                     # fundo vinco a vinco
    Hz = R(A + t)                                   # altura vertical vinco a vinco (fundo -> vinco das tampas)
    h = R(Hz / math.cos(th))                        # altura da parede medida na inclinada
    e = R(Hz * math.tan(th))                        # quanto a boca cresce de cada lado
    Tx, Ty = R(Bx + 2 * e), R(By + 2 * e)           # boca vinco a vinco
    st = Structure(CODE, SLUG, 'Caixa yakisoba / comida chinesa (oyster pail)', 'Chinese take-out box (oyster pail)', 'Alimentos',
                   'oyster pail / Chinese take-out: paredes inclinadas, cantos em fole sem corte colados por dentro, topo de 4 abas com lingueta',
                   {'C': C, 'L': L, 'A': A, 'inclinacao_graus': th_d, 'boca_interna_mm': [R(C + 2 * e), R(L + 2 * e)],
                    'posicao_uso': 'em pe sobre o fundo', 'para_cima_3d': [0, 0, -1]}, t,
                   'Cartao de fibra virgem proprio para alimentos (SBS/FBB) 300 a 350 g com barreira PE ou PLA (comida quente/oleosa); evitar reciclado (racha no fole)',
                   {'inclinacao': inclinacao},
                   ['Fibra do cartao paralela aos vincos das tampas (horizontal na faca). Vincar todas as linhas azuis e pre-dobrar as 3 linhas de cada canto (fole) antes de armar; a linha do meio do fole e VINCO REVERSO (dobra para o lado impresso).',
                    'Levantar as 4 paredes. Em cada canto o fole forma uma aleta dupla que vai para DENTRO da caixa.',
                    'Colar com hot-melt ou selagem a quente (barreira PE/PLA com PE/PLA; cola PVA nao pega no PE) o verso da camada colada do fole (verde) por dentro da parede da Frente/Costas; apertar 10 s. O canto fica sem corte: nao vaza.',
                    'Colocar a comida. Dobrar as 2 abas laterais pequenas para dentro, depois a tampa das Costas e por ultimo a tampa da Frente: dobrar a lingueta no vinco da raiz e enfia-la inclinada na fenda da tampa das Costas ate as 2 orelhas passarem (trava).',
                    'Caixa em pe sobre o fundo; abrir apertando as orelhas e puxando a tampa da Frente.'])
    pc = Piece('caixa', 'Caixa', 'Box')
    # vista por baixo (lado de fora do fundo), caixa montada para z < 0
    wall = R(90 - th_d)
    pc.add('B', 'Fundo (por baixo)', 'Bottom (underside)', 'face', rect(0, 0, Bx, By))
    pc.add('PF', 'Frente', 'Front', 'face', [(0, 0), (Bx, 0), (R(Bx + e), -h), (-e, -h)], 'B', [(0, 0), (Bx, 0)], wall)
    pc.add('PV', 'Costas', 'Back', 'face', [(0, By), (-e, R(By + h)), (R(Bx + e), R(By + h)), (Bx, By)], 'B', [(0, By), (Bx, By)], wall)
    pc.add('PE', 'Lateral direita', 'Right side', 'face', [(0, 0), (-h, -e), (-h, R(By + e)), (0, By)], 'B', [(0, 0), (0, By)], wall)
    pc.add('PD', 'Lateral esquerda', 'Left side', 'face', [(Bx, 0), (Bx, By), (R(Bx + h), R(By + e)), (R(Bx + h), -e)], 'B', [(Bx, 0), (Bx, By)], wall)
    # ---------- foles dos cantos (sem corte): camada colada (OB, filha da parede Frente/Costas) + camada de dentro (OA)
    gus_on_wall = {}
    rec = 2.5
    for wid, yb, ys in (('PF', 0.0, -1), ('PV', By, 1)):
        for sid, xb, xs in (('PE', 0.0, -1), ('PD', Bx, 1)):
            O = (xb, yb)
            Pf = (R(xb + xs * e), R(yb + ys * h))          # canto de cima da parede Frente/Costas
            Pl = (R(xb + xs * h), R(yb + ys * e))          # canto de cima da lateral
            M = (R((Pf[0] + Pl[0]) / 2), R((Pf[1] + Pl[1]) / 2))
            sfx = wid[1] + sid[1]
            rr = 1.2
            cx_, cy_ = Pf[0] + xs * rr, Pf[1]
            arc = [(R(cx_ - xs * rr * math.cos(k * math.pi / 16)), R(cy_ - ys * rr * math.sin(k * math.pi / 16))) for k in range(1, 9)]
            ob = [O, Pf] + arc + [M]; oa = [O, M, Pl]
            pc.add('OB' + sfx, 'Fole (camada colada)', 'Gusset (glued layer)', 'flap', ob, wid, [O, Pf], 180)
            pc.add('OA' + sfx, 'Fole (camada de dentro)', 'Gusset (inner layer)', 'flap', oa, 'OB' + sfx, [O, M], 180)
            pc.panels['OA' + sfx].reverso = True     # (banca vinco) bissetriz do fole dobra para o lado impresso: contra-vinco
            pc.vincos_extra.append({'id': 'V' + sfx, 'pts': [O, Pl], 'nota': 'vinco entre o fole e a lateral (fecha o canto)'})
            tri = Polygon(ob).buffer(-rec, join_style=2)
            g = [(R(a), R(b)) for a, b in tri.exterior.coords[:-1]]
            pc.glue.append({'panel': 'OB' + sfx, 'target': wid, 'poly': g, 'lado': 'verso',
                            'nota': 'hot-melt ou selagem a quente no VERSO da camada colada do fole (PE/PLA com PE/PLA, sem PVA); gruda por dentro da %s (verso com verso, sem impressao)' % pc.panels[wid].pt})
            pc.no_art.append({'poly': ob, 'motivo': 'fole: fica escondido dentro da aleta (aceita sangria, sem texto)', 'tipo': 'escondido_aceita_sangria'})
            pc.no_art.append({'poly': oa, 'motivo': 'fole: fica escondido dentro da aleta (aceita sangria, sem texto)', 'tipo': 'escondido_aceita_sangria'})
            gus_on_wall.setdefault(wid, []).append(Polygon(_mirror([O, Pf, M], O, Pf)))
    gap = min(a.distance(b) for a, b in [tuple(v) for v in gus_on_wall.values()])
    assert gap >= 6.0, 'os 2 foles da mesma parede se encontram por dentro (vao %.1f mm; minimo 6): aumente C ou diminua A/inclinacao' % gap
    # ---------- abas laterais pequenas (dobram primeiro)
    flap = R(90 + th_d)
    Ds = R(min(0.30 * Tx, 0.42 * Ty))
    c0 = R(2 * t + 0.5)                              # (banca corte/vinco) raiz da aba recuada 2t + 0,5 de cada canto
    for sid, xe, xs in (('PE', -h, -1), ('PD', R(Bx + h), 1)):
        y0, y1 = -e, R(By + e)
        X = lambda u: R(xe + xs * u)
        ya, yb_ = R(y0 + c0), R(y1 - c0)
        pts = [(xe, ya), (X(Ds), R(ya + Ds)), (X(Ds), R(yb_ - Ds)), (xe, yb_)]
        pts = fillet(pts, {1: 3.0, 2: 3.0})
        pc.add('AL' + sid[1], 'Aba lateral', 'Side flap', 'flap', pts, sid, [(xe, ya), (xe, yb_)], flap)
        pc.no_art.append({'poly': pts, 'motivo': 'aba escondida sob as tampas', 'tipo': 'escondido_aceita_sangria'})
    # ---------- tampas grandes: Costas (por baixo, com fenda) e Frente (por cima, com lingueta)
    Dv = R(0.5 * Ty)
    Df = R(0.5 * Ty + 10.0)
    Tk = 12.0
    wk = R(max(20.0, min(35.0, 0.35 * Tx)))
    assert Df + Tk <= Ty - 4, 'boca curta demais para a lingueta (L pequeno)'
    yF = R(-h)
    xc = Bx / 2
    y0 = R(yF - Df)                                  # raiz da lingueta (borda livre da tampa da frente)
    hw = wk / 2.0
    half = [(R(xc + hw), y0), (R(xc + hw + 1.5), R(y0 - 3.0)), (R(xc + hw + 1.5), R(y0 - 4.5)), (R(xc + hw - 1.0), R(y0 - 6.5)), (R(xc + hw - 2.0), R(y0 - Tk))]
    tongue = half + [(R(2 * xc - x), y) for x, y in reversed(half)]     # orelhas 0,5 mm mais largas que a fenda de cada lado
    tf = [(-e, yF), (R(Bx + e), yF), (R(Bx + e), y0)] + tongue + [(-e, y0)]
    tf = fillet(tf, {2: 3.0, 3: 2.0, 4: 1.0, 5: 1.0, 6: 1.0, 7: 3.0, 8: 3.0, 9: 1.0, 10: 1.0, 11: 1.0, 12: 2.0, 13: 3.0})
    tf_art = fillet([(-e, yF), (R(Bx + e), yF), (R(Bx + e), y0), (-e, y0)], {2: 3.0, 3: 3.0})
    pc.add('TF', 'Tampa (frente)', 'Lid (front)', 'face', tf, 'PF', [(-e, yF), (R(Bx + e), yF)], flap)
    pc.vincos_extra.append({'id': 'VLG', 'pts': [(R(xc - hw + 3.0), y0), (R(xc + hw - 3.0), y0)],
                            'nota': 'vinco parcial na raiz da lingueta (para 1 mm antes dos R2)'})
    tpoly = Polygon(tf).difference(Polygon(tf_art).buffer(0.01))
    tpoly = max(tpoly.geoms, key=lambda g: g.area) if tpoly.geom_type != 'Polygon' else tpoly
    pc.no_art.append({'poly': [(R(a), R(b)) for a, b in tpoly.exterior.coords[:-1]], 'motivo': 'lingueta com orelhas (entra na fenda, escondida)', 'tipo': 'escondido_aceita_sangria'})
    yV = R(By + h)
    tv = fillet([(-e, yV), (-e, R(yV + Dv)), (R(Bx + e), R(yV + Dv)), (R(Bx + e), yV)], {1: 3.0, 2: 3.0})
    pc.add('TV', 'Tampa (costas)', 'Lid (back)', 'flap', tv, 'PV', [(-e, yV), (R(Bx + e), yV)], flap)
    ys_ = R(yV + Ty - Df)                            # onde a borda da tampa da frente pousa na tampa das costas
    sl = rrect(R(xc - wk / 2 - 1.0), R(ys_ - 1.5), R(xc + wk / 2 + 1.0), R(ys_ + 1.5), 1.5)
    pc.extra_cuts.append({'pts': sl, 'closed': True, 'nome': 'fenda da lingueta'})
    pc.no_art.append({'poly': sl, 'motivo': 'fenda da lingueta', 'tipo': 'proibido'})
    # parte da tampa das costas coberta pela tampa da frente (+1 mm) = so cor
    pc.no_art.append({'poly': rect(-e, R(ys_ - 1.0), R(Bx + e), R(yV + Dv)), 'motivo': 'coberto pela tampa da frente (so cor, sem texto)', 'tipo': 'evitar_texto'})
    pc.checks.append(('ponte da fenda ate a borda da tampa das costas >= 7 mm', R(yV + Dv - ys_ - 1.5), 7.0, 99))
    if yV + Dv - ys_ - 1.5 < 7.0: raise AssertionError('ponte da fenda < 7 mm')
    # ---------- arte
    pc.art.append({'panel': 'PF', 'up3d': (0, 0, -1), 'principal': True, 'nota': 'Frente (face principal da logo); os foles ficam por dentro, a face inteira e imprimivel'})
    pc.art.append({'panel': 'PV', 'up3d': (0, 0, -1), 'nota': 'Costas'})
    pc.art.append({'panel': 'PE', 'up3d': (0, 0, -1), 'nota': 'lateral'})
    pc.art.append({'panel': 'PD', 'up3d': (0, 0, -1), 'nota': 'lateral'})
    pc.art.append({'panel': 'TF', 'up3d': (0, 1, 0), 'poligono': tf_art, 'nota': 'tampa da frente (topo): texto de pe para quem olha a caixa pela Frente'})
    pc.art.append({'panel': 'TV', 'up3d': (0, 1, 0), 'visivel': rect(-e, yV, R(Bx + e), R(ys_ - 1.0)),
                   'nota': 'tampa das costas: so a faixa junto as Costas aparece (o resto fica sob a tampa da frente)'})
    pc.art.append({'panel': 'B', 'up3d': (0, 1, 0), 'nota': 'fundo (por baixo)'})
    # ---------- montagem virtual por planos (fundo em z = 0, caixa para z < 0)
    s, c = math.sin(th), math.cos(th)
    planos = {'fundo': ((0.0, 0.0, 1.0), 0.0), 'topo': ((0.0, 0.0, -1.0), Hz),
              'frente': ((0.0, R(-c), R(s)), 0.0), 'costas': ((0.0, R(c), R(s)), R(By * c)),
              'lat_esq': ((R(-c), 0.0, R(s)), 0.0), 'lat_dir': ((R(c), 0.0, R(s)), R(Bx * c))}
    zt = -Hz
    faces = {'fundo': [(0, 0, 0), (Bx, 0, 0), (Bx, By, 0), (0, By, 0)],
             'topo': [(-e, -e, zt), (R(Bx + e), -e, zt), (R(Bx + e), R(By + e), zt), (-e, R(By + e), zt)],
             'frente': [(0, 0, 0), (Bx, 0, 0), (R(Bx + e), -e, zt), (-e, -e, zt)],
             'costas': [(0, By, 0), (Bx, By, 0), (R(Bx + e), R(By + e), zt), (-e, R(By + e), zt)],
             'lat_esq': [(0, 0, 0), (0, By, 0), (-e, R(By + e), zt), (-e, -e, zt)],
             'lat_dir': [(Bx, 0, 0), (Bx, By, 0), (R(Bx + e), R(By + e), zt), (R(Bx + e), -e, zt)]}
    pc.box = {'bbox': (-e, Bx + e, -e, By + e, zt, 0), 'faces': [], 'planos3d': planos, 'faces3d': faces}
    pc.checks += [('fundo vinco a vinco = C + t', Bx, C + t, 0.01), ('fundo vinco a vinco = L + t', By, L + t, 0.01),
                  ('altura vertical vinco a vinco = A + t', Hz, A + t, 0.01),
                  ('parede na inclinada = (A + t)/cos(inclinacao)', h, Hz / c, 0.02),
                  ('boca vinco a vinco = C + t + 2(A + t)tg', Tx, Bx + 2 * Hz * math.tan(th), 0.05),
                  ('tampas cobrem a boca (Dv + Df >= Ty + 10)', Dv + Df, Ty + 10, 0.05)]
    st.params['vao_entre_foles_mm'] = R(gap)
    # vinco da camada de dentro do fole (bissetriz): para 2 mm antes do vertice de 5 vincos e 1 mm antes da borda
    pc.panels['PF'].label_dy = R(0.3 * h)            # nome da Frente perto do fundo (nao cai em cima do 'LOGO AQUI')
    pc.orient_axes()
    for k, p in pc.panels.items():
        if k.startswith('OA'):
            a0 = p.axis[0]
            O_ = p.pts[0]
            p.vinco_recuo = (2.0, 1.0) if abs(a0[0] - O_[0]) + abs(a0[1] - O_[1]) < 1e-6 else (1.0, 2.0)
    pc.cotas_h = [(-h, 0, '%.1f' % h), (0, Bx, '%g' % Bx), (Bx, Bx + h, '%.1f' % h)]
    pc.cotas_v = [(R(yF - Df - Tk), yF, '%.1f' % (Df + Tk)), (-h, 0, '%.1f' % h), (0, By, '%g' % By), (By, By + h, '%.1f' % h), (yV, R(yV + Dv), '%.1f' % Dv)]
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
