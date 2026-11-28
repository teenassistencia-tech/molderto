# -*- coding: utf-8 -*-
"""E0046 - Caixa de fecho flor (tampa de 4 petalas que se trancam em giro, sem cola na tampa) com fundo de tampa encaixada.
Base QUADRADA (C = L). Corpo colado de 4 paineis; no topo cada parede tem uma petala (triangulo ate o centro + lobo em arco).
Fechando em sequencia, o lobo de cada petala entra por BAIXO da petala seguinte (catavento); a ultima entra sob a primeira.
Cartao 300-350 g. C x L x A = medida interna.
Uso: python E0046_fecho_flor.py C C A [t] [--var fundo=encaixado]"""
import math
import numpy as np
from molderto import Structure, Piece, R, fillet, cli
from molderto_pecas import corpo_tubo, fecho_tampa

CODE, SLUG = 'E0046', 'fecho_flor'
SIZES = [(50, 50, 50), (70, 70, 90), (100, 100, 120)]
SAG = 0.20          # (banca vinco 27/11) flecha do lobo / corda; tangente na ponta da parede ~ 91 graus: nao passa do canto da parede (0,21 ja passaria)


def petala(W, x0, y0, apex=None):
    """Petala na faca plana: hinge (x0,y0)-(x0+W,y0); triangulo ate o centro (W/2, W/2) + lobo em arco do canto direito ate o centro.
    (28/11, revisao geral) apex = ponto do centro da flor em coordenadas locais quando a dobradica nao e a largura toda
    (Lateral direita: dobradica L, mas o centro fica a (L+t)/2 do canto da Frente e a (C+t)/2 da parede)."""
    A = np.array([W, 0.0]); B = np.array([W / 2, W / 2]) if apex is None else np.array(apex, float)
    c = float(np.linalg.norm(B - A)); h = SAG * c
    M = (A + B) / 2; dv = (B - A) / c; nrm = np.array([-dv[1], dv[0]])
    if nrm @ (np.array([0.0, 0.0]) - M) > 0: nrm = -nrm     # flecha para fora do triangulo
    # circulo pela corda AB com flecha h para o lado nrm
    rr = (c * c / 4 + h * h) / (2 * h)
    cen = M + nrm * (h - rr)
    a0 = math.atan2(*(A - cen)[::-1]); a1 = math.atan2(*(B - cen)[::-1])
    if a1 < a0: a1 += 2 * math.pi
    if a1 - a0 > math.pi: a0, a1 = a1, a0 + 2 * math.pi
    n = max(12, int(rr * (a1 - a0) / 1.0))
    arc = [tuple(cen + rr * np.array([math.cos(a0 + (a1 - a0) * k / n), math.sin(a0 + (a1 - a0) * k / n)])) for k in range(n + 1)]
    if np.linalg.norm(np.array(arc[0]) - A) > 1e-6: arc = arc[::-1]
    pts = [(0.0, 0.0)] + arc            # (0,0) -> (W,0) [=arc[0]] -> ... -> centro [=arc[-1]] -> volta a (0,0)
    ic = len(pts) - 1
    pts = fillet(pts, {ic: 2.0})        # R2 na ponta do centro
    return [(R(x0 + x), R(y0 + y)) for x, y in pts], h


def build(C, L, A, t=0.45, fundo='encaixado'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert abs(C - L) < 0.01, 'fecho flor: base quadrada (C = L)'
    assert 30 <= C <= 160 and A >= 30, 'C 30-160 mm; A >= 30 mm'
    Hh = R(A + 3 * t)
    st = Structure(CODE, SLUG, 'Caixa de fecho flor (tampa de petalas)', 'Flower lock box (twist petal top)', 'Formatos especiais',
                   'fecho flor / petal lock (4 petalas em catavento) + fundo de tampa encaixada (ECMA A20)',
                   {'C': C, 'L': L, 'A': A}, t, 'Cartao duplex/triplex 300 g (C >= 90 mm: 350 g)', {'fundo': fundo},
                   ['Vincar todas as linhas azuis. Pre-dobrar as 4 petalas para dentro e voltar.',
                    'Passar cola na aba de cola e fechar o corpo: a aba gruda por dentro da Lateral direita.',
                    'Fundo: dobrar as duas abas de po para dentro, depois o fundo, e encaixar a lingueta por dentro da Frente.',
                    'Colocar o produto. Topo: baixar as petalas UMA DE CADA VEZ no sentido ANTI-HORARIO visto de cima (Verso, Lateral esquerda, Frente, Lateral direita): o lobo curvo de cada petala fica por BAIXO da petala seguinte.',
                    'A ultima petala: levantar de leve a borda da primeira e passar o lobo da ultima por baixo dela. Apertar o centro: a flor fica travada.',
                    'Abrir: puxar a ponta da ultima petala para cima e soltar em sentido contrario.'])
    pc = Piece('caixa', 'Caixa', 'Box')
    lv = {'V': 0.0, 'F': 0.0, 'LE': t, 'LD': t}
    tv = {k: Hh for k in ('V', 'F', 'LE', 'LD')}
    xs, Wc, Wl, G = corpo_tubo(pc, C, L, t, lv, tv)
    f = fecho_tampa(pc, xs, Wc, Wl, C, L, t, 'V', 0.0, -1, '2', True, ('Fundo', 'Bottom'), (0, 0, -1))
    nomes = {'V': 'Verso', 'LE': 'Lateral esquerda', 'F': 'Frente', 'LD': 'Lateral direita'}
    hl = 0
    for i, k in enumerate(('V', 'LE', 'F', 'LD')):
        W = R(xs[i + 1] - xs[i]) if i < 3 else R(xs[4] - xs[3])
        pts, hl = petala(W, xs[i], Hh, None if i < 3 else (Wl / 2, Wc / 2))
        if i == 3: apex_ld = (R(xs[3] + Wl / 2), R(Hh + Wc / 2))
        # (banca corte 27/11) alivio em gota R1 no fundo do V entre petalas vizinhas (canto vivo sobre o cruzamento de vincos)
        from shapely.geometry import Polygon as _P, Point as _Pt
        gp_ = _P(pts)
        for xc in (xs[i], R(xs[i] + W)):
            if 0 < xc < xs[4]: gp_ = gp_.difference(_Pt(xc, Hh + 1.0).buffer(1.0, 32))
        if gp_.geom_type != 'Polygon': gp_ = max(gp_.geoms, key=lambda q: q.area)
        pts = [(R(x), R(y)) for x, y in gp_.exterior.coords[:-1]]
        pc.add('P' + k, 'Petala (' + nomes[k] + ')', 'Petal', 'flap', pts, k, [(xs[i], Hh), (R(xs[i] + W), Hh)], 90)
        # lobo: entra por baixo da petala seguinte -> escondido; triangulo visivel = so cor/padrao (a logo vai na Frente)
        tri = [(xs[i], Hh), (R(xs[i] + W), Hh), (R(xs[i] + W / 2), R(Hh + W / 2)) if i < 3 else apex_ld]
        from shapely.geometry import Polygon as _P
        lobo = _P(pts).difference(_P(tri).buffer(0.01))
        if lobo.geom_type != 'Polygon': lobo = max(lobo.geoms, key=lambda q: q.area)
        pc.no_art.append({'poly': [(R(x), R(y)) for x, y in lobo.exterior.coords[:-1]], 'motivo': 'lobo da petala (entra por baixo da petala seguinte)', 'tipo': 'escondido_aceita_sangria'})
        pc.so_cor.append('P' + k)
        pc.so_cor_info = getattr(pc, 'so_cor_info', {})
        pc.so_cor_info['P' + k] = {'visivel': tri, 'para_cima': [0.0, 1.0], 'nota_para_cima': 'para cima = da parede para o centro da flor (de pe para quem olha aquela parede)', 'regra_cor': 'triangulo visivel com a flor fechada; desenho continuo entre petalas nao casa (cada petala e uma peca)'}
    for k in ('F', 'V', 'LE', 'LD'):
        pc.art.append({'panel': k, 'up3d': (0, 1, 0), 'principal': k == 'F'})
    pc.box = {'bbox': (0, Wc, 0, Hh, -Wl, 0), 'faces': ['x0', 'x1', 'y0', 'y1', 'z0', 'z1']}
    pc.checks += [('altura vinco a vinco = A + 3t', Hh, A + 3 * t, 0.01),
                  ('petala alcanca o centro (W/2)', R(Wc / 2), R((C + t) / 2), 0.01),
                  ('petala da Lateral direita alcanca o centro: altura = (C+t)/2', R(apex_ld[1] - Hh), R((C + t) / 2), 0.01),
                  ('petala da Lateral direita: ponta a (L+t)/2 do canto da Frente', R(apex_ld[0] - xs[3]), R((L + t) / 2), 0.01),
                  ('lobo: flecha = 0,20 x corda', R(hl), R(SAG * math.hypot(xs[4] - apex_ld[0], apex_ld[1] - Hh)), 0.05)]
    hp = R(Wc / 2 + hl * math.sqrt(2) / 2)
    pc.cotas_h = [(-G, 0, '%g' % G), (0, xs[1], '%g' % Wc), (xs[1], xs[2], '%g' % Wl), (xs[2], xs[3], '%g' % Wc), (xs[3], xs[4], '%g' % (xs[4] - xs[3]))]
    pc.cotas_v = [(-f['Dl'] - f['Tk'], -f['Dl'], '%g' % f['Tk']), (-f['Dl'], 0, '%g' % f['Dl']), (0, Hh, '%g' % Hh)]
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
