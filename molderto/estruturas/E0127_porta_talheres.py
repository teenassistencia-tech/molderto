# -*- coding: utf-8 -*-
"""E0127 - Porta-talheres de papel (bolso para talheres e guardanapo; cutlery sleeve / cutlery pocket). Papel ou cartao fino.
Peca unica plana: Frente (bolso, mais baixa) + Costas (altura inteira) unidas por 1 vinco de 180 graus no lado direito;
aba lateral e aba de baixo da Frente dobram para dentro e colam no verso (sem impressao) das Costas: a cola fica 2 mm para dentro das Costas; por tras aparecem so 2 mm da aba lateral
e 1 mm da aba de baixo, na cor da Frente (a sangria da Frente cobre).
C = largura do conjunto (talheres lado a lado ou guardanapo dobrado), L = espessura do conjunto, A = altura total da peca (Costas).
Largura do bolso fechado W = C + L + 3 (papel mole, ate 0,2 mm) ou C + 2L + 3 (cartao, nao contorna o conjunto). Boca da Frente: diagonal (classica), reta ou curva (concava).
Uso: python E0127_porta_talheres.py C L A [t] [--var boca=diagonal|reta|curva] [--var frente=auto|mm]"""
import math
from shapely.geometry import Polygon, box as sbox
from shapely import affinity
from molderto import Structure, Piece, R, rect, fillet, cli

CODE, SLUG = 'E0127', 'porta_talheres'
SIZES = [(57, 5, 200), (60, 7, 230), (75, 10, 250)]


def _boca(W, Fl, Fr, boca, r=4.0):
    """Borda de cima da Frente, da direita (W, Fr) para a esquerda (0, Fl); chega na horizontal nas 2 pontas."""
    if boca == 'reta': return [(W, Fr), (0.0, Fr)]
    if boca == 'diagonal':
        q = fillet([(W, 0.0), (W, Fr), (W - 6.0, Fr), (6.0, Fl), (0.0, Fl), (0.0, 0.0)], {2: 10.0, 3: 10.0}, n=12)
        return q[1:-1]
    s = R(0.25 * W); a = W / 2 - 7.0                        # arco concavo: flecha 0,25 W, meia corda a
    Rb = (a * a + s * s) / (2 * s); h = Rb - s             # centro do arco (W/2, Fr + h)
    dx = math.sqrt((Rb + r) ** 2 - (h + r) ** 2)           # concordancia R4 entre a borda reta e o arco
    cx, cy = W / 2, Fr + h
    th = math.atan2(-(h + r), dx)                          # direcao centro do arco -> centro da concordancia (direita)
    def arc(x, y, rr, a0, a1):
        n = max(6, int(abs(a1 - a0) * rr / 0.8))
        return [(x + rr * math.cos(a0 + (a1 - a0) * k / n), y + rr * math.sin(a0 + (a1 - a0) * k / n)) for k in range(n + 1)]
    right = arc(cx + dx, Fr - r, r, math.pi / 2, th + math.pi)
    mid = arc(cx, cy, Rb, th, -math.pi - th)
    left = [(W - x, y) for x, y in right[::-1]]
    return [(W, Fr)] + right + mid[1:-1] + left + [(0.0, Fr)]


def build(C, L, A, t=0.15, boca='diagonal', frente='auto'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert boca in ('diagonal', 'reta', 'curva'), 'boca = diagonal, reta ou curva'
    assert 35 <= C <= 150, 'largura do conjunto C de 35 a 150 mm'
    assert 1 <= L <= 20, 'espessura do conjunto L de 1 a 20 mm'
    assert 120 <= A <= 320, 'altura A de 120 a 320 mm'
    assert 0.1 <= t <= 0.4, 'papel/cartao de 0,1 a 0,4 mm (90 a 300 g)'
    W = R(C + (L if t <= 0.2 else 2 * L) + 3.0)                                     # bolso plano: o conjunto de espessura L gasta ~L na largura
    assert A >= 1.6 * W, 'altura A >= 1,6 x largura do bolso (%g mm)' % R(1.6 * W)
    Fr = R(0.75 * A) if str(frente) == 'auto' else R(float(frente))
    assert 0.5 * A <= Fr <= A - 10.0, 'altura da frente de %g a %g mm' % (R(0.5 * A), R(A - 10))
    Fl = R(Fr - min(0.5 * W, 0.22 * A)) if boca == 'diagonal' else Fr   # lado baixo da diagonal (esquerda)
    top = [(R(x), R(y)) for x, y in _boca(W, Fl, Fr, boca)]
    ylow = min(y for x, y in top)
    assert ylow >= 64.0, 'boca baixa demais (ponto mais baixo %g mm; minimo 64): aumente a altura A ou a altura da frente' % R(ylow)
    G = R(max(12.0, min(15.0, 0.2 * W))); B = 15.0
    rec = 2.0                                              # Costas 2 mm mais estreitas de cada lado que a Frente (nao aparecem atras dela)
    st = Structure(CODE, SLUG, 'Porta-talheres de papel (bolso)', 'Paper cutlery sleeve (pocket)', 'Envelopes',
                   'cutlery sleeve / cutlery pocket: bolso plano de 1 vinco lateral com aba lateral e aba de baixo coladas por dentro',
                   {'C': C, 'L': L, 'A': A, 'bolso_LxA': '%gx%g' % (W, A)}, t,
                   ('Papel kraft ou offset 90 a 150 g' if t <= 0.2 else 'Cartao 200 a 300 g') + ' proprio para contato com alimento; impressao por fora (por dentro so na faixa acima da boca)',
                   {'boca': boca, 'frente': ('%g' % Fr if str(frente) != 'auto' else 'auto')},
                   ['Cortar e vincar as 3 linhas azuis (fibra do papel no sentido da altura).',
                    'Virar com a impressao para baixo; dobrar a aba lateral e a aba de baixo para dentro (sobre o verso da Frente).',
                    'Passar cola (atoxica, base agua) nas faixas verdes: o lado impresso das 2 abas, que agora esta para cima.',
                    'Dobrar as Costas por cima das abas seguindo o vinco comprido. O pe das Costas fica 1 mm acima da dobra de baixo e a lateral 2 mm para dentro: e assim mesmo, nao puxar para alinhar. Prensar 1 minuto.',
                    'Tamanho fechado: %g x %g mm. Guardanapo dobrado (ate %g mm de largura) atras, talheres na frente; o conjunto todo com ate %g mm de espessura, contando a curvatura do garfo.' % (W, A, C, L)])
    pc = Piece('porta_talheres', 'Porta-talheres', 'Cutlery sleeve')
    F = [(1.0, 0.0), (W, 0.0)] + top + [(0.0, 1.0)]        # canto chanfrado 1 mm: as 2 abas e o canto saem numa lamina reta a 45 graus
    pc.add('F', 'Frente (bolso)', 'Front (pocket)', 'face', F).label_dy = R(-min(0.18 * A, 0.28 * ylow))
    # Costas: presas no lado direito da Frente; pe sobe 1 mm (nao passa da dobra de baixo); acima da boca recuam 2 mm com concavo R2 tangente
    x1 = R(2 * W - rec); xr = R(W + rec)
    arco = [(R(W + rec * math.cos(a)), R(Fr + rec + rec * math.sin(a))) for a in [-math.pi / 2 * k / 6 for k in range(1, 6)]]
    tp = fillet([(R(W + 8.0), 1.0), (x1, 1.0), (x1, A), (xr, A), (xr, R(Fr + rec))], {1: 3.0, 2: 5.0, 3: 5.0}, n=12)
    V = [(W, 0.0)] + tp + arco + [(W, Fr)]
    V_ = (('V', 'Costas', 'Back', 'flap', V, 'F', [(W, 0.0), (W, Fr)], 180), {'cover': rect(W, 0, 2 * W, A)})
    # abas (dobram 180 graus para dentro; o canto entre elas e a 45 graus, sem uma sobre a outra)
    ya, yb = 1.0, R(Fl - 2.0)
    raiz = [(R(-1.0 + math.cos(a)), R(yb + 1.0 + math.sin(a))) for a in [-math.pi / 2 * k / 5 for k in range(6)]]   # raiz concava R1 (nao rasga)
    pl = 5.0; dq = R((G - pl) * (1.5 if boca == 'curva' else 0.7))      # topo quase reto nos primeiros 5 mm (cola perto da boca), depois chanfro
    if boca == 'curva': pl = 4.0
    AL = raiz + fillet([(-1.0, yb), (-pl, R(yb - (1.5 if boca == 'curva' else 0.5))), (-G, R(yb - dq)), (-G, R(ya + G)), (0.0, ya), (0.0, yb)], {2: 2.0, 3: 2.0})[1:-1]
    pc.add('AL', 'Aba lateral', 'Side flap', 'glue', AL, 'F', [(0.0, ya), (0.0, R(yb + 1.0))], 180).vinco_recuo = (1.2, 1.2)
    pc.panels['AL'].label_w = 8.0
    xa, xb = 1.0, R(W - 2.0)
    AB = fillet([(xa, 0.0), (R(xa + B), -B), (R(xb - 5.0), -B), (xb, 0.0)], {1: 2.0, 2: 2.0})
    pc.add('AB', 'Aba de baixo', 'Bottom flap', 'glue', AB, 'F', [(xa, 0.0), (xb, 0.0)], 180).vinco_recuo = (0.7, 0.7)
    pc.add(*V_[0], **V_[1]).vinco_recuo = (0.7, 0.7)       # Costas por ultimo: a lista de paineis segue a ordem de dobra
    # cola: lateral a 4 mm do vinco e de baixo a 3 mm = 2 mm para dentro da borda das Costas (nao vaza; sangria da Frente com 3 mm cheios)
    gAL = Polygon(AL).buffer(-2.0, join_style=2).intersection(sbox(-G, 0, -4.0, A))
    gAB = Polygon(AB).buffer(-1.0, join_style=2).intersection(sbox(0, -B, W, -3.0))
    for k, nome, g in (('AL', 'lateral', gAL), ('AB', 'de baixo', gAB)):
        gp = [(R(x), R(y)) for x, y in g.exterior.coords[:-1]]
        pc.glue.append({'panel': k, 'target': 'V', 'poly': gp, 'lado': 'frente', 'nota': 'cola no lado impresso da aba %s (sem tinta/verniz); gruda no verso das Costas, por dentro' % nome})
        pc.no_art.append({'poly': gp, 'motivo': 'cola', 'tipo': 'proibido'})
    pc.so_cor += ['AL', 'AB']
    faixa = lambda q: [(R(x), R(y)) for x, y in q.exterior.coords[:-1]]
    pc.so_cor_info = {'AL': {'cor_de': 'F', 'visivel': faixa(Polygon(AL).intersection(sbox(-rec, 0, 0, A))), 'regra_cor': 'so a faixa de 2 mm junto ao vinco aparece por tras, na cor da Frente'},
                      'AB': {'cor_de': 'F', 'visivel': faixa(Polygon(AB).intersection(sbox(0, -1.0, W, 0))), 'regra_cor': 'so a faixa de 1 mm junto ao vinco aparece por tras, na cor da Frente'}}
    # arte
    Fp = Polygon(F)
    sg = Fp.buffer(-3.0, join_style=2); ln = max(4.0, min(12.0, 0.18 * (W - 6.0)))
    y0 = R(min(max(8.0, 2 * (sg.centroid.y - 9.0 + 6.0) - (ylow - 6.0)), ylow - 6.0 - 45.0))   # centro da logo acima da seta da faca
    alogo = rect(6.0, y0, R(W - 6.0), R(ylow - 6.0))
    pc.art.append({'panel': 'F', 'up3d': (0, 1, 0), 'principal': True, 'area_logo': alogo,
                   'nota': 'FRENTE do bolso: logo da casa, de pe com a boca em cima. Usar a mesma cor de fundo na Frente e nas Costas (o vinco de 180 graus pode variar 0,5 mm)'})
    pc.art.append({'panel': 'V', 'up3d': (0, 1, 0), 'nota': 'COSTAS: cardapio, QR, redes sociais ou "bom apetite"; de pe com a boca em cima'})
    esp = affinity.scale(Polygon([(0, 0), (W, 0)] + top), -1, 1, origin=(W, 0))          # Frente rebatida sobre as Costas na faca plana
    vis = Polygon(V).difference(esp.buffer(0.001)).intersection(sbox(xr, 0, 2 * W, A))
    if vis.geom_type != 'Polygon': vis = max(vis.geoms, key=lambda q: q.area)
    visp = [(R(x), R(y)) for x, y in vis.simplify(0.01).exterior.coords[:-1]]
    pc.art.append({'panel': 'V', 'up3d': (0, 1, 0), 'lado': 'verso', 'poligono': visp, 'visivel': visp,
                   'nota': 'DENTRO (verso das Costas, faixa que aparece acima da boca): so com impressao frente e verso, com tinta propria para alimento e sem tinta abaixo da faixa (ali gruda a cola); sem impressao fica a cor do papel. Na faca a imagem sai ESPELHADA esquerda-direita'})
    pc.box = {'bbox': (0, W, 0, A, 0, 0), 'faces': ['z0']}
    # conferencias
    rAL = affinity.scale(Polygon(AL), -1, 1, origin=(0, 0)); rAB = affinity.scale(Polygon(AB), 1, -1, origin=(0, 0))
    rV = affinity.scale(Polygon(V), -1, 1, origin=(W, 0))
    bV = rV.bounds
    pc.checks += [('largura do bolso = C + L + 3 (cartao: C + 2L + 3)', W, C + (L if t <= 0.2 else 2 * L) + 3.0, 0.01), ('altura das Costas = A', Polygon(V).bounds[3], A, 0.01),
                  ('altura da Frente (lado alto)', Fp.bounds[3], Fr, 0.01),
                  ('aba lateral escondida atras da Frente', rAL.difference(Fp).area, 0.0, 0.01),
                  ('aba de baixo escondida atras da Frente', rAB.difference(Fp).area, 0.0, 0.01),
                  ('abas dobradas nao ficam uma sobre a outra', rAL.intersection(rAB).area, 0.0, 0.01),
                  ('Costas 2 mm para dentro da Frente no lado da emenda', bV[0], rec, 0.01),
                  ('vao entre as 2 abas no canto <= 1,5 mm', min(R(rAL.distance(rAB)), 1.5), R(rAL.distance(rAB)), 0.01),
                  ('area da logo >= 45 mm de altura', min(R(ylow - 6.0 - y0), 45.0), 45.0, 0.01),
                  ('cola lateral a >= 1,5 mm da borda das Costas', min(R(rV.exterior.distance(affinity.scale(gAL, -1, 1, origin=(0, 0)))), 1.5), 1.5, 0.01),
                  ('cola de baixo a >= 1,5 mm da borda das Costas', min(R(rV.exterior.distance(affinity.scale(gAB, 1, -1, origin=(0, 0)))), 1.5), 1.5, 0.01),
                  ('cola dentro do verso das Costas', rV.contains(affinity.scale(gAL, -1, 1, origin=(0, 0))), True, 0)]
    st.params.update({'tamanho_fechado_mm': '%g x %g' % (W, A), 'ordem_dobra': ['AL', 'AB', 'V'], 'camadas_de_frente_para_tras': ['F', 'AL+AB', 'V'],
                      'frente_mm': {'lado_alto': Fr, 'lado_baixo': Fl, 'ponto_mais_baixo': R(ylow)},
                      'cabe': 'conjunto ate %g mm de largura x %g mm de espessura; talher mais comprido que %g mm aparece acima das Costas' % (C, L, A),
                      'ficha_faca': 'peca plana; vinco de 180 graus nas 3 dobras; cantos das Costas R5 em cima e R3 embaixo; raiz da aba lateral R1; vincos param 0,7 a 1,2 mm antes do corte; concavo R2 no fim do vinco comprido; aba lateral %g mm, aba de baixo %g mm' % (G, B)})
    pc.cotas_h = [(-G, 0, '%g' % G), (0, W, '%g' % W), (W, x1, '%g' % R(x1 - W))]
    pc.cotas_v = [(-B, 0, '%g' % B), (0, Fr, '%g' % Fr), (Fr, A, '%g' % R(A - Fr))]
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
