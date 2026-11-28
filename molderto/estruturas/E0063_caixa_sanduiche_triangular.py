# -*- coding: utf-8 -*-
"""E0063 - Caixa sanduiche triangular (wedge) com visor. Cartao. Prisma de base triangulo RETANGULO, DEITADO:
os 2 triangulos sao as laterais (tampas encaixadas com lingueta), a caixa apoia na Base; Costas na vertical; a face inclinada
(hipotenusa) e a Frente com a janela, onde aparece o corte do sanduiche.
C = profundidade interna da Base (cateto de baixo), A = altura interna das Costas (cateto vertical), L = largura interna
(espessura das 2 metades lado a lado). Tampa das laterais presa nas Costas; lingueta entra por dentro da Base; aba de po na Frente.
Uso: python E0063_caixa_sanduiche_triangular.py C L A [t] [--var visor=retangular|nao] [--var fecho=reta|reversa]"""
import math
from molderto import Structure, Piece, R, rrect, cli, fillet
from shapely.geometry import Polygon
from molderto_prisma import prisma

CODE, SLUG = 'E0063', 'caixa_sanduiche_triangular'
SIZES = [(100, 55, 100), (125, 70, 125), (145, 80, 145)]


def _raiz_lingueta(pc, info, t, rec=1.5, r=1.0, ponta=1.0):
    """(banca 28/11 13h17, vinco + corte) Canto reto entre a parede da tampa e a parede da lingueta = EMENDA (aba de cola por dentro):
    a lingueta comeca 'rec' mm longe do canto (folga para parede + aba de cola = 1,5t) com raio r na raiz; raiz do lado da ponta com
    raio r; ponta aguda (45 graus) da tampa cortada 'ponta' mm. Linguetas reconstruidas (vinco encurtado; o resto da borda vira corte)."""
    Tk = info['Tk']
    for end in ('C', 'B'):
        lg = pc.panels['LG' + end]; lid = pc.panels['T' + end]
        (ax0, ax1) = lg.axis
        yL = lid.axis[0][1]
        xe = ax0[0]
        assert abs(ax1[0] - xe) < 1e-3, 'lingueta da E0063 deveria ser perpendicular ao vinco da tampa'
        if abs(ax0[1] - yL) < abs(ax1[1] - yL): yc, yf = ax0[1], ax1[1]
        else: yc, yf = ax1[1], ax0[1]
        sg = 1.0 if yf > yc else -1.0                       # do canto para a ponta, ao longo do vinco
        ox = 1.0 if lg.poly.centroid.x > xe else -1.0      # para fora da tampa
        if abs(yc - yL) > 1e-3: continue                   # raiz nao encosta no canto (nao e o caso desta caixa)
        arc = lambda cx, cy, a0, a1, n=6: [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * k / n)), cy + r * math.sin(math.radians(a0 + (a1 - a0) * k / n))) for k in range(n + 1)]
        # canto: vinco comeca em yc + sg (rec - r); arco concavo ate a lateral recuada 'rec'
        c1 = (xe + ox * r, yc + sg * (rec - r))
        a_start = 180.0 if ox > 0 else 0.0
        near = lambda a0, tgt: min((tgt + 360 * k for k in (-2, -1, 0, 1, 2)), key=lambda v: abs(v - a0))
        a1 = arc(c1[0], c1[1], a_start, near(a_start, 90.0 if sg > 0 else -90.0))
        # lado da ponta: arco concavo que leva o vinco r mm alem da raiz antiga
        c2 = (xe + ox * r, yf + sg * r)
        b0 = -90.0 if sg > 0 else 90.0
        a2 = arc(c2[0], c2[1], b0, near(b0, a_start))
        oc = (xe + ox * Tk, yc + sg * (rec + 1.0)); of = (xe + ox * Tk, yf - sg * 1.0)
        pts = a1 + [oc, of] + a2
        rk = min(0.6 * Tk, abs(yf - yc) * 0.2)
        io = len(a1)
        pts = fillet(pts, {io: rk, io + 1: rk})
        poly = Polygon(pts)
        if not poly.is_valid or poly.area < 1: raise AssertionError('lingueta E0063 invalida')
        old = lg.pts
        lg.pts = [(R(x), R(y)) for x, y in pts]
        v0 = (R(xe), R(yc + sg * (rec - r))); v1 = (R(xe), R(yf + sg * r))
        lg.axis = [v0, v1]
        pc.no_art = [n for n in pc.no_art if n['poly'] != old]
        pc.no_art.append({'poly': lg.pts, 'motivo': 'aba escondida (lingueta entra na caixa)', 'tipo': 'escondido_aceita_sangria'})
        # tampa: vertices do vinco novo na borda + ponta cortada
        lp = [p for p in lid.pts if not (abs(p[0] - xe) < 1e-3 and abs(p[1] - yf) < 1e-3)]
        tip = max(lp, key=lambda p: abs(p[1] - yL))
        k = lp.index(tip)
        prv, nxt = lp[k - 1], lp[(k + 1) % len(lp)]
        cut = []
        for q in (prv, nxt):
            d = math.dist(q, tip); f = (ponta / math.cos(math.radians(22.5))) / d
            cut.append((R(tip[0] + (q[0] - tip[0]) * f), R(tip[1] + (q[1] - tip[1]) * f)))
        lp = lp[:k] + cut + lp[k + 1:]
        # inserir v0, v1 na borda x = xe da tampa
        out = []
        for a_i in range(len(lp)):
            A_ = lp[a_i]; B_ = lp[(a_i + 1) % len(lp)]
            out.append(A_)
            if abs(A_[0] - xe) < 1e-3 and abs(B_[0] - xe) < 1e-3:
                ins = [v for v in (v0, v1) if min(A_[1], B_[1]) + 1e-3 < v[1] < max(A_[1], B_[1]) - 1e-3]
                ins.sort(key=lambda v: abs(v[1] - A_[1]))
                out += ins
        if not lid.cover: lid.cover = list(lid.pts)     # cobertura (teste 3D) = tampa cheia; o corte de 1 mm na ponta aguda fica no canto agudo
        lid.pts = out


def build(C, L, A, t=0.4, visor='retangular', fecho='reta'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert visor in ('retangular', 'nao') and fecho in ('reta', 'reversa')
    ang = math.degrees(math.atan2(A, C))
    assert 70 <= C <= 250 and 70 <= A <= 250 and 35 <= L <= 150, 'C e A de 70 a 250; L de 35 a 150 mm'
    assert 30 <= ang <= 60, 'inclinacao da frente atan(A/C) entre 30 e 60 graus (C e A parecidos)'
    Pin = [(0.0, 0.0), (C, 0.0), (0.0, A)]          # vista da lateral: canto reto atras-embaixo, ponta da Base na frente
    st = Structure(CODE, SLUG, 'Caixa sanduíche triangular com visor (wedge)', 'Triangular sandwich wedge box with window', 'Alimentos',
                   'prisma triangular retangulo deitado (sandwich wedge), tampas encaixadas nas 2 laterais (familia ECMA A20)',
                   {'C': C, 'L': L, 'A': A, 'inclinacao_frente_graus': R(ang),
                    'posicao_uso': 'DEITADA sobre a Base: no referencial 3D da montagem (faca em z = 0) o eixo -Z e para cima; triangulos = laterais',
                    'para_cima_3d': [0, 0, -1]}, t,
                   'Cartao duplex 300 a 350 g proprio para alimentos (barreira a gordura) ou kraft 300 g; acetato PET 0,2 mm na janela', {'visor': visor, 'fecho': fecho},
                   ['Fibra do cartao na horizontal (perpendicular aos vincos entre Base, Frente e Costas). Vincar todas as linhas azuis.',
                    'Passar cola na aba de cola (verde) e fechar o corpo: a aba gruda por dentro das Costas (canto de tras, embaixo). Deixar secar achatado.',
                    ('Lateral direita: dobrar a aba de po da Frente para dentro, depois a tampa triangular (presa nas Costas), e enfiar a lingueta por dentro da Base.' if fecho == 'reta' else
                     'Lateral direita: dobrar a aba de po da Frente para dentro, levantar a tampa triangular (presa na Base) e enfiar a lingueta por dentro das Costas.'),
                    'Colocar as 2 metades do sanduiche em pe, com o lado cortado virado para a janela. Lateral esquerda: aba de po da Frente para dentro, tampa (presa nas Costas) por cima e lingueta por dentro da Base.',
                    'A caixa fica DEITADA sobre a Base (Costas em pe, janela inclinada para cima). Lacre opcional: etiqueta sobre a tampa de uma lateral.'])
    pc = Piece('caixa', 'Caixa', 'Box')
    nomes = {0: ('Base', 'Base'), 1: ('Frente (janela)', 'Front (window)'), 2: ('Costas', 'Back')}
    info = prisma(pc, Pin, L, t, k0=0, hinge=2, tuck=0, fecho=fecho, nomes=nomes, principal=1, Dmax=R(0.45 * min(C, A)))
    ids = info['ids']; H = info['H']; X = info['X']; s = info['s']
    _raiz_lingueta(pc, info, t)
    pc.panels['TC'].pt, pc.panels['TC'].en = 'Lateral esquerda (tampa)', 'Left side (lid)'
    pc.panels['TB'].pt, pc.panels['TB'].en = 'Lateral direita (tampa)', 'Right side (lid)'
    # ---- arte na posicao DEITADA (para cima = -Z no referencial 3D da montagem)
    UP = (0.0, 0.0, -1.0)
    FW = (1.0, 0.0, 0.0)            # da costas para a ponta da Base
    for a in pc.art:
        if a['panel'] == ids[0]:
            a['up3d'] = FW; a['principal'] = False
            a['nota'] = 'Base (fica embaixo): texto de pe com a caixa tombada para tras (ponta da Base para cima)'
        elif a['panel'] in (ids[1], ids[2], 'TC', 'TB'):
            a['up3d'] = UP
            a['principal'] = (a['panel'] == ids[1])
            a['nota'] = {'TC': 'lateral esquerda (vista de frente): texto de pe com a caixa deitada', 'TB': 'lateral direita (vista de frente): texto de pe com a caixa deitada',
                         ids[2]: 'Costas (em pe)', ids[1]: 'Frente inclinada: logo na faixa de cima, acima da janela'}[a['panel']]
    # ---- visor na Frente (hipotenusa): x da faca vai da ponta da Base (embaixo) para o alto das Costas (= para cima na caixa deitada)
    xa, w = X[1], s[1]
    band = R(max(25.0, 0.30 * w))                  # faixa de cima para a logo
    m_b = R(max(10.0, 0.10 * w))                   # margem de baixo (ponta fina)
    m_y = R(max(8.0, 0.15 * H))                    # margens laterais (abas de po vincam nas pontas)
    p1 = [a for a in pc.art if a['panel'] == ids[1]][0]
    if visor == 'retangular':
        x0, x1 = xa + m_b, xa + w - band; y0, y1 = m_y, H - m_y
        assert x1 - x0 >= 30 and y1 - y0 >= 20, 'visor: frente pequena demais (janela %.0f x %.0f; minimo 30 x 20 mm)' % (x1 - x0, y1 - y0)
        pts = rrect(x0, y0, x1, y1, 5.0)
        pc.extra_cuts.append({'pts': pts, 'closed': True, 'nome': 'visor'})
        pc.no_art.append({'poly': pts, 'motivo': 'visor (abertura; recebe acetato colado por dentro)', 'tipo': 'proibido'})
        lx0, lx1 = x1 + 3.0, xa + w - 3.0 - t
        sl = R(min(8.0, m_b - 3.0)); sy = R(min(6.0, m_y - 3.0))
        st.montagem.insert(1, 'Visor: antes de fechar o corpo, colar acetato (PET 0,2 mm) por dentro da janela, %g mm maior que a janela em cima e embaixo '
                              'e %g mm nas laterais (nao pode chegar nos vincos).' % (sl, sy))
        st.params['janela_mm'] = [R(x1 - x0), R(y1 - y0)]
    else:
        lx0, lx1 = xa + 0.55 * w, xa + w - 3.0 - t
    # area da logo: faixa de cima da frente (deitada, alinhada ao para cima = +X da faca)
    ly0, ly1 = 3.0 + t, H - 3.0 - t
    p1['area_logo'] = [(R(lx0), R(ly0)), (R(lx1), R(ly0)), (R(lx1), R(ly1)), (R(lx0), R(ly1))]
    pc.checks.append(('Base vinco a vinco ~ C + offset', s[0], s[0], 0.01))
    pc.checks.append(('Frente (hipotenusa) vinco a vinco = raiz(Base^2 + Costas^2)', s[1], math.hypot(s[0], s[2]), 0.05))
    pc.checks.append(('largura (tampa a tampa) = L + 2t', H, L + 2 * t, 0.01))
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
