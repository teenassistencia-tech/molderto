# -*- coding: utf-8 -*-
"""E0058 - Marmita / caixa delivery estanque com tampa articulada: bandeja de cantos em fole (sem corte no canto = nao vaza,
mesma base da E0045) + tampa presa na parede de tras com lingueta que entra por dentro da parede da frente.
Respiro opcional na tampa (vapor sai, comida nao "sua") e recorte de dedo na parede da frente.
Cartao de fibra virgem com barreira PE/PLA (comida quente/umida). C x L x A = medida interna.
Uso: python E0058_marmita_tampa_articulada.py C L A [t] [--var respiro=sim|nao] [--var dedo=sim|nao]"""
import math
from molderto import Structure, R, rect, rrect, fillet, cli, FOLGA
from molderto_pecas import recorte_meia_lua
import E0045_bandeja_cantos_fole as base

CODE, SLUG = 'E0058', 'marmita_tampa_articulada'
SIZES = [(140, 110, 45), (180, 130, 50), (220, 160, 55)]


def build(C, L, A, t=0.45, respiro='sim', dedo='sim'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert respiro in ('sim', 'nao') and dedo in ('sim', 'nao')
    assert 90 <= C <= 300 and 80 <= L <= 250 and 25 <= A <= 80, 'C 90 a 300, L 80 a 250, A 25 a 80 mm'
    b = base.build(C, L, A, t, recorte='nao')
    pc = b.pieces[0]
    pc.id, pc.pt, pc.en = 'marmita', 'Marmita', 'Take-out box'
    st = Structure(CODE, SLUG, 'Marmita / caixa delivery estanque com tampa articulada', 'Leak-proof take-out box with hinged lid (lunch box)', 'Alimentos',
                   'bandeja de cantos em fole (gusset, sem corte no canto) + tampa articulada com lingueta (lunch box / take-out)',
                   {'C': C, 'L': L, 'A': A}, t,
                   'Cartao de fibra virgem (SBS/GC1/kraft virgem) 280 a 320 g COM barreira PE ou PLA propria para alimento e dobra; comida seca: sem barreira',
                   {'respiro': respiro, 'dedo': dedo},
                   ['Vincar todas as linhas azuis, inclusive as 4 diagonais dos cantos (pre-dobrar cada diagonal 180 graus e abrir de novo).',
                    'Levantar as 4 paredes. Em cada canto o quadrado dobra pela diagonal e forma uma orelha dupla apontando para fora.',
                    'Hot-melt no verso da camada de fora da orelha (tracejado verde) e fechar a orelha sobre si mesma (cartao com PE no verso: hot-melt para poliolefina/PE ou selagem a quente).',
                    'Hot-melt no lado impresso da camada de baixo (verde) e deitar a orelha por FORA da parede lateral; apertar 10 s.',
                    'Encher ate no maximo %g mm de altura (A - 25: a lingueta entra 22 mm e o recorte de dedo baixa a frente). Caldo: use dedo=nao.' % (A - 25),
                    'Fechar a tampa (presa na parede de tras) e encaixar a lingueta por dentro da parede da frente.' +
                    (' O respiro deixa o vapor sair.' if respiro == 'sim' else ''),
                    'Para lacrar no delivery: etiqueta/selo colando a tampa na parede da frente.' + (' Para abrir: puxar pelo recorte de dedo.' if dedo == 'sim' else '')])
    Bx = pc.panels['B'].poly.bounds[2]; By = pc.panels['B'].poly.bounds[3]
    Hw = R(A + t / 2)
    yH = R(By + Hw)
    Dl = R(L)                                   # tampa = L (como as tampas articuladas aprovadas E0021/E0056)
    pc.add('T', 'Tampa', 'Lid', 'face', rect(0, yH, Bx, R(yH + Dl)), 'PV', [(1.5, yH), (R(Bx - 1.5), yH)], 90)
    # (banca r1 vinco) alivio O3 (R1,5: minimo de faca de aco) no encontro tampa / orelha / parede de tras (canto vivo onde a dobradica abre e fecha muitas vezes)
    from shapely.geometry import Polygon as _P
    from molderto import circle
    for xc, oid in ((0.0, 'OAV'), (Bx, 'OAV')):
        hole = _P(circle(xc, yH, 1.5, 64))
        for pid in [k for k in pc.panels if k in ('T', 'PV') or (k.startswith('OAV'))]:
            pp = pc.panels[pid]
            g = pp.poly.difference(hole)
            if abs(g.area - pp.poly.area) > 1e-6:
                if pp.cover is None: pp.cover = pp.pts      # alivio e proposital: cobertura usa o painel cheio
                pp.pts = [(R(x), R(y)) for x, y in g.exterior.coords[:-1]]
                if pid.startswith('OAV'):
                    (a0, b0), (a1, b1) = pp.axis
                    pp.axis = [(a0, b0), (a1, R(yH - 1.5))] if b1 > b0 else [(a0, R(yH - 1.5)), (a1, b1)]
    yT = R(yH + Dl)
    e = R(t / 2 + FOLGA)                        # vao entre as paredes laterais = Bx - t = C
    Tk = R(max(12.0, min(22.0, 0.5 * Hw)))
    rk = min(0.6 * Tk, Bx * 0.15)
    # (banca r1 corte) raiz da lingueta sem degrau de 0,7 mm: chanfro de 45 graus ate o recuo e
    tk = fillet([(0, yT), (Bx, yT), (Bx - e, R(yT + e)), (Bx - e - 1.0, yT + Tk), (e + 1.0, yT + Tk), (e, R(yT + e))], {3: rk, 4: rk})
    lg = pc.add('LG', 'Lingueta', 'Tuck flap', 'tuck', tk, 'T', [(0, yT), (Bx, yT)], 90)
    lg.vinco_recuo = (1.0, 1.0)
    pc.no_art.append({'poly': tk, 'motivo': 'aba escondida (lingueta entra na caixa)', 'tipo': 'escondido_aceita_sangria'})
    # respiro: 3 fendas oblongas 5 x 22 mm (R2,5: refugo sai na gravata) na faixa de tras da tampa (longe da logo e da lingueta)
    resp = []
    if respiro == 'sim':
        n = 3 if Bx >= 150 else 2
        ln, w = 22.0, 5.0
        yc = R(yH + max(14.0, 0.18 * Dl))
        passo = Bx / (n + 1)
        for i in range(n):
            xc = passo * (i + 1)
            sp = rrect(R(xc - ln / 2), R(yc - w / 2), R(xc + ln / 2), R(yc + w / 2), 2.5)
            pc.extra_cuts.append({'pts': sp, 'closed': True, 'nome': 'respiro'})
            pc.no_art.append({'poly': sp, 'motivo': 'respiro (abertura)', 'tipo': 'proibido'})
            resp.append(sp)
        pc.checks.append(('respiro a >= 8 mm da dobradica', min(yc - w / 2 - yH, 8.0), 8.0, 0.01))
    if dedo == 'sim':
        r = R(min(14.0, 0.1 * Bx + 4, 0.4 * Hw, Tk - 6.0))   # (banca r1 corte) lingueta cobre o recorte com >= 6 mm
        p = pc.panels['PF']
        p.cover = p.pts
        p.pts = recorte_meia_lua(p.pts, Bx / 2, -Hw, r, 2.0)
        pc.no_art.append({'poly': [(R(Bx / 2 + (r + 0.5) * math.cos(k * math.pi / 20)), R(-Hw + (r + 0.5) * math.sin(k * math.pi / 20))) for k in range(21)],
                          'motivo': 'recorte de dedo', 'tipo': 'proibido'})
        pc.checks.append(('recorte de dedo <= 40% da parede', min(r, 0.4 * Hw), r, 0.01))
    pc.box['bbox'] = (0, Bx, 0, By, -Hw, 0)
    pc.box['faces'] = ['z0', 'z1', 'x0', 'x1', 'y0', 'y1']
    for a in pc.art:
        if a['panel'] == 'PF':
            a['principal'] = False
            a['nota'] = 'parede da frente (a lingueta fica por dentro; arte externa livre)'
    yl0 = R(yH + (max(14.0, 0.18 * Dl) + 2.0 + 3.0 + 3.0 if respiro == 'sim' else 8.0))
    al = [(R(0.15 * Bx), yl0), (R(0.85 * Bx), yl0), (R(0.85 * Bx), R(yT - 8.0)), (R(0.15 * Bx), R(yT - 8.0))]
    pc.art.append({'panel': 'T', 'up3d': (0, 1, 0), 'principal': True, 'area_logo': al,
                   'nota': 'topo da tampa: texto de pe para quem olha pela frente (respiro na faixa de tras)'})
    pc.checks.append(('tampa = L', Dl, L, 0.01))
    pc.checks.append(('lingueta = vao interno - 2 folgas', Bx - 2 * e, C - 2 * FOLGA, 0.01))
    pc.cotas_v = [(-Hw, 0, '%g' % Hw), (0, By, '%g' % By), (By, yH, '%g' % Hw), (yH, yT, '%g' % Dl), (yT, yT + Tk, '%g' % Tk)]
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
