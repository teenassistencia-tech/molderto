# -*- coding: utf-8 -*-
"""E0064 - Caixa trapezio (perfil trapezoidal), cartao. Prisma de base TRAPEZIO ISOSCELES, DEITADO:
os 2 trapezios sao as laterais (tampas encaixadas com lingueta); a caixa apoia na Base (lado maior do trapezio);
Frente e Costas inclinadas; Topo estreito. Uso: doces, salgados, lembrancinha, cosmeticos, kit presente.
C = profundidade interna da Base, L = largura interna (de lateral a lateral), A = altura interna,
topo = largura interna do Topo em % de C (40 | 60 | 80). Tampa das laterais presa na Base; lingueta entra por dentro do Topo;
abas de po na Frente e nas Costas. Variacoes: visor retangular na Frente; trava de friccao (cortes de ombro) na lingueta.
(banca 28/11 14h17: fecho reverso retirado - sem ganho na caixa deitada e lingueta curta pelas quinas agudas da Base.)
Uso: python E0064_caixa_trapezio.py C L A [t] [--var topo=40|60|80] [--var visor=nao|retangular] [--var trava=sim|nao]"""
import math
from molderto import Structure, Piece, R, rrect, cli
from molderto_prisma import prisma

CODE, SLUG = 'E0064', 'caixa_trapezio'
SIZES = [(100, 80, 60), (140, 100, 80), (180, 120, 100)]


def build(C, L, A, t=0.4, topo='60', visor='nao', trava='sim'):
    fecho = 'reta'
    C, L, A, t = float(C), float(L), float(A), float(t)
    topo = str(topo)
    assert topo in ('40', '60', '80') and visor in ('nao', 'retangular') and trava in ('sim', 'nao')
    assert 70 <= C <= 300 and 40 <= L <= 250 and 40 <= A <= 250, 'C de 70 a 300; L de 40 a 250; A de 40 a 250 mm'
    Ct = R(C * int(topo) / 100.0)
    d = (C - Ct) / 2.0
    ang = math.degrees(math.atan2(A, d))           # angulo da Frente com a Base (90 = parede reta)
    assert Ct >= 30, 'Topo estreito demais (%.0f mm; minimo 30). Aumente C ou o topo.' % Ct
    assert 55 <= ang <= 85, 'inclinacao da Frente %.0f graus (precisa 55 a 85): mude A ou o topo' % ang
    Pin = [(0.0, 0.0), (C, 0.0), (C - d, A), (d, A)]      # vista da lateral: x = de tras para a frente, y = para cima
    st = Structure(CODE, SLUG, 'Caixa trapézio', 'Trapezoid box', 'Formatos especiais',
                   'prisma de base trapezio isosceles deitado (trapezoid tuck end box), tampas encaixadas nas 2 laterais (familia ECMA A20)',
                   {'C': C, 'L': L, 'A': A, 'topo_mm': Ct, 'inclinacao_frente_graus': R(ang),
                    'posicao_uso': 'DEITADA sobre a Base: no referencial 3D da montagem (faca em z = 0) o eixo -Z e para cima; trapezios = laterais',
                    'para_cima_3d': [0, 0, -1]}, t,
                   'Cartao duplex/triplex 300 a 350 g (kraft 300 g ou cartao proprio para alimentos quando for comida); acetato PET 0,2 mm no visor',
                   {'topo': topo, 'visor': visor, 'trava': trava},
                   ['Fibra do cartao na horizontal (perpendicular aos vincos entre Base, Frente, Topo e Costas). Vincar todas as linhas azuis.',
                    'Passar cola na aba de cola (verde) e fechar o corpo COM A CAIXA ARMADA (em forma): a aba gruda por dentro das Costas (canto de tras, embaixo). '
                    'Apertar a emenda por dentro ate secar. Este corpo trapezio NAO fica achatado depois de colado (os paineis nao se dividem em 2 metades iguais): guardar planificado e colar na hora de usar.',
                    'Lateral direita: dobrar para dentro as abas de po da Frente e das Costas, levantar a tampa trapezio (presa na Base) e enfiar a lingueta por dentro do Topo'
                    + (' ate os ombros da tampa passarem das abas de po (trava de friccao).' if trava == 'sim' else '.'),
                    'Colocar o produto. Lateral esquerda: abas de po da Frente e das Costas para dentro, levantar a tampa (presa na Base) e enfiar a lingueta por dentro do Topo.',
                    'A caixa fica DEITADA sobre a Base (a parte larga embaixo). Lacre opcional: etiqueta sobre a tampa de uma lateral.'])
    pc = Piece('caixa', 'Caixa', 'Box')
    nomes = {0: ('Base', 'Base'), 1: ('Frente', 'Front'), 2: ('Topo', 'Top'), 3: ('Costas', 'Back')}
    info = prisma(pc, Pin, L, t, k0=0, hinge=0, tuck=2, fecho=fecho, nomes=nomes, principal=1, Dmax=R(0.45 * min(Ct + 2 * d, A)))
    ids = info['ids']; H = info['H']; X = info['X']; s = info['s']
    # (banca 28/11 14h17, corte) aba de cola: 2 mm longe das pontas (vinco da aba de po das Costas) e chanfro de ~35 graus
    from molderto_pecas import cola_recuada
    G = info['G']; yb, yt = 2.0, H - 2.0
    ch = R(min(G * math.tan(math.radians(35)), (yt - yb) / 4))
    gp = [(0, yb), (-G, R(yb + ch)), (-G, R(yt - ch)), (0, yt)]
    old = pc.panels['COLA'].pts
    pc.panels['COLA'].pts = gp; pc.panels['COLA'].axis = [(0, yb), (0, yt)]
    gc = cola_recuada(gp, [(0, yb), (0, yt)])
    pc.glue[0]['poly'] = gc
    for n in pc.no_art:
        if n['motivo'] == 'cola': n['poly'] = gc
    # (banca 28/11 14h17, vinco) trava de friccao: vinco da lingueta mais curto 'slit' mm em cada ponta (o resto da divisa vira corte = ombro)
    if trava == 'sim':
        for k in ('LGC', 'LGB'):
            lg = pc.panels[k]; (a0, a1) = lg.axis
            Lk = math.dist(a0, a1); sl = R(min(6.0, max(3.0, 0.07 * Lk)))
            ux, uy = (a1[0] - a0[0]) / Lk, (a1[1] - a0[1]) / Lk
            lg.axis = [(R(a0[0] + ux * sl), R(a0[1] + uy * sl)), (R(a1[0] - ux * sl), R(a1[1] - uy * sl))]
        st.params['trava_ombro_mm'] = sl
    pc.panels['TC'].pt, pc.panels['TC'].en = 'Lateral esquerda (tampa)', 'Left side (lid)'
    pc.panels['TB'].pt, pc.panels['TB'].en = 'Lateral direita (tampa)', 'Right side (lid)'
    # ---- arte na posicao DEITADA (para cima = -Z no referencial 3D da montagem)
    UP = (0.0, 0.0, -1.0)
    FW = (1.0, 0.0, 0.0)            # de tras para a frente
    notas = {ids[1]: 'Frente inclinada (face principal da logo)', ids[2]: 'Topo (estreito, visto de cima): texto de pe para quem olha pela Frente',
             ids[3]: 'Costas inclinadas', 'TC': 'lateral esquerda (vista de frente): texto de pe com a caixa deitada',
             'TB': 'lateral direita (vista de frente): texto de pe com a caixa deitada'}
    for a in pc.art:
        p = a['panel']
        if p == ids[0]:
            a['up3d'] = FW; a['principal'] = False
            a['nota'] = 'Base (fica embaixo): texto de pe com a caixa tombada para tras'
        elif p == ids[2]:
            a['up3d'] = (-1.0, 0.0, 0.0); a['principal'] = False; a['nota'] = notas[p]      # no Topo, "para cima" do texto = para tras
        elif p in notas:
            a['up3d'] = UP; a['principal'] = (p == ids[1]); a['nota'] = notas[p]
    # ---- Frente: x da faca vai do pe (Base) para o alto (Topo) = para cima na caixa deitada
    xa, w = X[1], s[1]
    p1 = [a for a in pc.art if a['panel'] == ids[1]][0]
    m_y = R(max(8.0, 0.15 * H))                   # margens laterais (abas de po vincam nas pontas)
    if visor == 'retangular':
        band = R(max(25.0, 0.30 * w))             # faixa de cima para a logo (>= 25: logo >= 18,6 mm)
        m_b = R(max(10.0, 0.12 * w))              # margem de baixo
        x0, x1 = xa + m_b, xa + w - band; y0, y1 = m_y, H - m_y
        assert x1 - x0 >= 25 and y1 - y0 >= 25, 'visor: frente pequena demais (janela %.0f x %.0f; minimo 25 x 25 mm). Aumente A ou L.' % (x1 - x0, y1 - y0)
        pts = rrect(x0, y0, x1, y1, 5.0)
        pc.extra_cuts.append({'pts': pts, 'closed': True, 'nome': 'visor'})
        pc.no_art.append({'poly': pts, 'motivo': 'visor (abertura; recebe acetato colado por dentro)', 'tipo': 'proibido'})
        lx0, lx1 = x1 + 3.0, xa + w - 3.0 - t
        assert lx1 - lx0 >= 18, 'visor: sobra menos de 18 mm para a logo acima da janela (Frente %.0f mm). Aumente A.' % w
        sl = math.floor(min(8.0, m_b - 3.0)); sy = math.floor(min(6.0, m_y - 3.0))
        st.montagem.insert(1, 'Visor: antes de fechar o corpo, colar acetato (PET 0,2 mm) por dentro da janela, %g mm maior que a janela em cima e embaixo '
                              'e %g mm nas laterais (nao pode chegar nos vincos nem nas abas de po).' % (sl, sy))
        st.params['janela_mm'] = [R(x1 - x0), R(y1 - y0)]
        ly0, ly1 = 3.0 + t, H - 3.0 - t
    else:
        # logo centrada, retangulo deitado (largura ao longo de L, altura ao longo da inclinada)
        hh = min(w - 2 * (3.0 + t), 0.6 * w)
        ww = min(H - 2 * (3.0 + t), 3.0 * hh)
        lx0, lx1 = xa + (w - hh) / 2, xa + (w + hh) / 2
        ly0, ly1 = (H - ww) / 2, (H + ww) / 2
    p1['area_logo'] = [(R(lx0), R(ly0)), (R(lx1), R(ly0)), (R(lx1), R(ly1)), (R(lx0), R(ly1))]
    pc.checks.append(('Topo vinco a vinco ~ topo interno + offset', s[2], Ct + t * math.tan(math.radians(ang / 2)), 0.05))
    pc.checks.append(('Frente = Costas (trapezio isosceles)', s[1], s[3], 0.01))
    pc.checks.append(('largura (tampa a tampa) = L + 2t', H, L + 2 * t, 0.01))
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
