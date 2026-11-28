# -*- coding: utf-8 -*-
"""E0055 - Porta-copos para delivery (2 ou 4 copos): bandeja de cantos colados + tampa-plataforma com furos (presa na
parede de tras, lingueta na frente). Os copos passam pelos furos e apoiam no fundo; as 8 linguetas radiais de cada furo
seguram copos de diametros um pouco diferentes. Micro-ondulado E (t 1,5) ou cartao 400 g (t 0,6).
C x L x A = medida interna (A = altura da plataforma; recomendado 40-50% da altura do copo).
Uso: python E0055_porta_copos.py C L A [t] [--var copos=auto|2|4] [--var diametro=auto|mm] """
import math
from molderto import Structure, Piece, R, rect, rrect, circle, fillet, cli, FOLGA
from molderto_pecas import bandeja

CODE, SLUG = 'E0055', 'porta_copos'
SIZES = [(190, 95, 55), (190, 190, 55), (220, 220, 65)]


def build(C, L, A, t=1.5, copos='auto', diametro='auto'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert C >= 140 and L >= 70 and A >= 35, 'minimos: C 140, L 70, A 35 mm'
    if copos == 'auto': copos = '2' if L < 0.75 * C else '4'
    assert copos in ('2', '4')
    nx, ny = (2, 1) if copos == '2' else (2, 2)
    cw, chh = C / nx, L / ny
    Dmax = R(min(cw, chh) - 10.0)          # >= 5 mm de papel entre furos e ate a parede
    D = R(min(80.0, Dmax)) if diametro == 'auto' else R(float(diametro))   # (banca) auto = 80 mm (copo 300-500 ml na meia altura)
    assert 50 <= D <= Dmax, 'diametro do copo na altura da plataforma entre 50 e %g mm (aumente C/L)' % Dmax
    st = Structure(CODE, SLUG, 'Porta-copos para delivery (%s copos)' % copos, 'Cup carrier for delivery (%s cups)' % copos, 'Alimentos',
                   'bandeja colada (ECMA B) + plataforma articulada com furos (cup carrier)',
                   {'C': C, 'L': L, 'A': A}, t, 'Micro-ondulado onda E (1,5 mm) ou cartao 400 g (t 0,6); copos ate 500 ml',
                   {'copos': copos, 'diametro': '%g' % D},
                   ['Vincar todas as linhas azuis (onda do micro-ondulado paralela aos vincos das paredes da frente e de tras).',
                    'Levantar as 4 paredes e colar as 4 abas de canto por dentro das paredes esquerda/direita (cola PVA ou hot-melt). Segurar 30 s cada canto.',
                    'Fechar a plataforma (presa na parede de tras) e encaixar a lingueta por dentro da parede da frente.',
                    'Encaixar os copos pelos furos ate apoiarem no fundo: as linguetas radiais dobram para baixo e abracam o copo.',
                    'Furo = diametro do copo NA ALTURA da plataforma (%g mm); as linguetas radiais seguram copos de %g a %g mm. Fora disso, ajuste o diametro.' % (D, D - 2 * min(15.0, 0.18 * D) + 6, D)])
    pc = Piece('porta_copos', 'Porta-copos', 'Cup carrier')
    Bx, By, Hw, g = bandeja(pc, C, L, A, t, up_paredes=(0, 0, -1), nome_base=('Fundo (por baixo)', 'Base (underside)'), g_aba=(20 if t >= 1 else None))
    # abas de cola da parede de tras param 1,5 mm abaixo da dobradica da plataforma (igual E0021)
    yH = R(By + Hw)
    from shapely.geometry import Polygon as _P, box as _bx
    corte_ = _bx(-1e4, -1e4, 1e4, yH - 1.5)
    for pid in ('CVE', 'CVD'):
        p_ = pc.panels[pid]
        g_ = _P(p_.pts).intersection(corte_)
        p_.pts = [(R(x), R(y)) for x, y in g_.exterior.coords[:-1]]
        (ax0, ay0), (ax1, ay1) = p_.axis
        p_.axis = [(ax0, min(ay0, R(yH - 1.5))), (ax1, min(ay1, R(yH - 1.5)))]
        for gl in pc.glue:
            if gl['panel'] == pid:
                gg = _P(gl['poly']).intersection(_bx(-1e4, -1e4, 1e4, yH - 1.5 - 2.0))
                gl['poly'] = [(R(x), R(y)) for x, y in gg.exterior.coords[:-1]]
    pc.no_art = [n for n in pc.no_art if n['motivo'] != 'cola'] + [{'poly': gl['poly'], 'motivo': 'cola', 'tipo': 'proibido'} for gl in pc.glue]
    # plataforma
    Dl = R(L + (min(t / 2, 1.0) if t >= 1 else 0.0))     # como a tampa encaixada em ondulado (L + min(t/2; 1))
    rb = 1.5 if t < 1 else R(t + 1.0)
    pc.add('T', 'Plataforma (furos dos copos)', 'Deck (cup holes)', 'face', rect(0, yH, Bx, yH + Dl), 'PV', [(R(t + rb), yH), (R(Bx - t - rb), yH)], 90)
    Tk = R(max(20.0, min(30.0, 0.6 * Hw)))   # (banca) lingueta longa = atrito: copo tirado nao arranca a plataforma
    e = R(1.5 * t + (1.0 if t >= 1 else FOLGA))     # (banca vinco/corte) ondulado: folga 1 mm por lado
    yT = R(yH + Dl)
    rk = min(0.6 * Tk, Bx * 0.15)
    tk = fillet([(e, yT), (Bx - e, yT), (Bx - e - 1.0, yT + Tk), (e + 1.0, yT + Tk)], {2: rk, 3: rk})
    pc.add('LG', 'Lingueta', 'Tuck flap', 'tuck', tk, 'T', [(e, yT), (Bx - e, yT)], 90)
    pc.no_art.append({'poly': tk, 'motivo': 'aba escondida (lingueta entra na caixa)', 'tipo': 'escondido_aceita_sangria'})
    # furos: centros no meio de cada celula do vao interno (x de 1,5t ate Bx - 1,5t; y de 0 a L a partir da frente da tampa)
    xi0 = 1.5 * t; yi0 = yH + (Dl - L) / 2
    nf = 12                                  # (banca corte/vinco) 12 linguetas de ~15 mm: dobram, nao esmagam
    fl = R(min(15.0, 0.18 * D))
    for i in range(nx):
        for j in range(ny):
            cx = R(xi0 + (i + 0.5) * cw); cy = R(yi0 + (j + 0.5) * chh)
            r0 = R(D / 2 - fl)                   # furo central; as linguetas completam ate o diametro do copo
            pc.extra_cuts.append({'pts': circle(cx, cy, r0, 64), 'closed': True, 'nome': 'furo do copo'})
            for k in range(nf):
                a = 2 * math.pi * (k + 0.5) / nf
                rf = D / 2 - 0.8              # (banca r2 corte) fenda entra 0,2 mm no furo de alivio; termina num furo de alivio O2 (nao rasga ao enfiar o copo)
                pc.extra_cuts.append({'pts': [(R(cx + (r0 - 0.3) * math.cos(a)), R(cy + (r0 - 0.3) * math.sin(a))), (R(cx + rf * math.cos(a)), R(cy + rf * math.sin(a)))],
                                      'closed': False, 'nome': 'fenda radial (lingueta do copo)'})
                pc.extra_cuts.append({'pts': circle(R(cx + D / 2 * math.cos(a)), R(cy + D / 2 * math.sin(a)), 1.0, 16), 'closed': True, 'nome': 'furo de alivio O2 da fenda'})
            pc.no_art.append({'poly': circle(cx, cy, D / 2 + 1.5, 48), 'motivo': 'furo do copo + linguetas radiais', 'tipo': 'proibido'})
    pc.checks.append(('papel entre furos e ate a parede >= 5 mm', min(cw - D, chh - D) / 2 + 2.5, max(5.0, min(cw - D, chh - D) / 2 + 2.5), 0.01))
    pc.checks.append(('furo + linguetas = diametro do copo', 2 * (D / 2 - fl) + 2 * fl, D, 0.01))
    pc.box['bbox'] = (0, Bx, 0, By, -Hw, 0)
    pc.box['faces'] = ['z0', 'z1', 'x0', 'x1', 'y0', 'y1']
    pc.art[0]['nota'] = 'face de BAIXO (externa)'
    for a in pc.art:
        if a['panel'] == 'PF': a['principal'] = True; a['nota'] = 'parede da frente (face principal da logo; a plataforma fica coberta pelos copos)'
    pc.so_cor.append('T')     # (banca arte) plataforma: area segura picada pelos furos -> so cor/padrao continuo
    pc.checks.append(('plataforma = L (+ min(t/2; 1) em ondulado)', Dl, L + (min(t / 2, 1.0) if t >= 1 else 0.0), 0.01))
    pc.checks.append(('lingueta = vao interno - 2 folgas', (Bx - 2 * e), C - 2 * (1.0 if t >= 1 else FOLGA), 0.01))
    pc.cotas_v = [(-Hw, 0, '%g' % Hw), (0, By, '%g' % By), (By, yH, '%g' % Hw), (yH, yT, '%g' % Dl), (yT, yT + Tk, '%g' % Tk)]
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
