# -*- coding: utf-8 -*-
"""E0070 - Caixa tampa e fundo poligonal (sextavada n=6 ou oitavada n=8), 2 pecas de cantos colados. Cartao.
C = medida interna do FUNDO entre faces opostas (n=6/8) ou diametro do circulo interno (n=3: lado = C x 1,732) (L = C); A = altura interna do fundo.
Cada parede tem 1 aba de cola na ponta que gruda por DENTRO da parede vizinha (dobra de 360/n graus).
A tampa veste o fundo por fora (apotema + 2t + folga). Faca: fundo/tampa no centro, paredes em volta (em estrela).
Uso: python E0070_tampa_fundo_poligonal.py C L A [t] [--var n=6|8] [--var tampa=auto|total|altura_em_mm]"""
import math
from molderto import Structure, Piece, R, fillet, cli
from molderto_pecas import cola_recuada

CODE, SLUG = 'E0070', 'tampa_fundo_poligonal'
SIZES = [(80, 80, 40), (120, 120, 50), (180, 180, 70)]

NOMES = {3: [('Frente', 'Front'), ('Lateral direita', 'Right side'), ('Lateral esquerda', 'Left side')],
         6: [('Frente', 'Front'), ('Lateral direita da frente', 'Front right side'), ('Lateral direita de tras', 'Back right side'),
             ('Tras', 'Back'), ('Lateral esquerda de tras', 'Back left side'), ('Lateral esquerda da frente', 'Front left side')],
         8: [('Frente', 'Front'), ('Diagonal direita da frente', 'Front right diagonal'), ('Lateral direita', 'Right side'),
             ('Diagonal direita de tras', 'Back right diagonal'), ('Tras', 'Back'), ('Diagonal esquerda de tras', 'Back left diagonal'),
             ('Lateral esquerda', 'Left side'), ('Diagonal esquerda da frente', 'Front left diagonal')]}
TROCA = {'direita': 'esquerda', 'esquerda': 'direita', 'right': 'left', 'left': 'right'}


def _troca(s):
    return ' '.join(TROCA.get(w, w) for w in s.split(' '))


def bandeja_poligonal(pc, n, ab, Hw, t, up_paredes, nome_base, principal, por_baixo):
    """Bandeja de base poligonal regular (apotema ab vinco a vinco), n paredes de altura Hw, 1 aba de cola por parede.
    Retorna (vertices, s, g, dados das abas)."""
    th = 2 * math.pi / n
    Rc = ab / math.cos(math.pi / n)
    phi = [-math.pi / 2 + k * th for k in range(n)]
    V = [(Rc * math.cos(p - math.pi / n), Rc * math.sin(p - math.pi / n)) for p in phi]
    V = [(R(x), R(y)) for x, y in V]
    s = 2 * ab * math.tan(math.pi / n)
    nk = [(math.cos(p), math.sin(p)) for p in phi]
    d = R(t / math.sin(th))
    BB = [(R(V[(k + 1) % n][0] + d * nk[k][1]), R(V[(k + 1) % n][1] - d * nk[k][0])) for k in range(n)]   # fim do vinco da parede k (recuo d)
    pc.add('B', nome_base[0], nome_base[1], 'face', [q for k in range(n) for q in (V[k], BB[k])])
    delta = 3.0                                   # canal entre a aba e a parede vizinha na faca (licao: canal 0 ou >= 3 mm)
    sn, cs = math.sin(th), math.cos(th)
    d = R(t / sn)                                 # (banca vinco r1) recuo da dobra da aba: a aba fica a t por dentro da parede vizinha
    v0 = R(max(1.5, (delta - d * cs) / sn))
    # largura da aba: 8 a 15 mm, cabe na parede vizinha e a ponta da aba fica com >= 6 mm de altura
    g = min(15.0, s / 2 - 2.0)
    while g > 8.0:
        tp = max(1.5, g * math.tan(math.radians(12)))
        if Hw - tp - max(1.5, ((g - d) * cs + delta) / sn) >= 6.0: break
        g -= 0.5
    g = R(g)
    tp = R(max(1.5, g * math.tan(math.radians(12))))
    v1 = R(max(1.5, ((g - d) * cs + delta) / sn))   # n=3 (cunha de 120 graus): a borda de baixo desce ate 1,5 mm do vinco da base
    ponta = R(Hw - tp - v1)
    assert ponta >= 6.0 - 1e-6, 'parede baixa demais para a aba de cola (ponta da aba com %.1f mm; minimo 6). Aumente a altura.' % ponta
    nomes = NOMES[n]
    for k in range(n):
        a, b = V[k], V[(k + 1) % n]
        nx, ny = nk[k]
        pt, en = nomes[k]
        if por_baixo: pt, en = _troca(pt), _troca(en)
        wid = 'P%d' % k
        tx, ty = -ny, nx
        bb = BB[k]     # parede recua d na ponta da aba (a vizinha fica inteira)
        hv = (R(bb[0] + v0 * nx), R(bb[1] + v0 * ny))   # ponto da dobra da aba de cola: vertice comum (contorno exato)
        pw = pc.add(wid, 'Parede ' + pt.lower(), en + ' wall', 'face',
               [a, bb, hv, (R(bb[0] + Hw * nx), R(bb[1] + Hw * ny)), (R(a[0] + Hw * nx), R(a[1] + Hw * ny))], 'B', [a, bb], 90)
        pw.vinco_recuo = (0.5, 0.5)                   # (banca corte r1) vinco da base para 0,5 mm antes do vertice (cruzamento de 2 vincos e 2 cortes)
    abas = []
    for k in range(n):
        tx, ty = -nk[k][1], nk[k][0]              # tangente da aresta k (sentido anti-horario)
        Vk1 = BB[k]
        nx, ny = nk[k]
        P = lambda u, v: (R(Vk1[0] + v * nx), R(Vk1[1] + v * ny)) if u == 0 else (R(Vk1[0] + u * tx + v * nx), R(Vk1[1] + u * ty + v * ny))
        loc = fillet([(0, v0), (g, v1), (g, Hw - tp), (0, Hw)], {1: 1.5, 2: 1.5})
        pts = [P(u, v) for u, v in loc]
        ax = [P(0, v0), P(0, Hw)]
        pid = 'C%d' % k
        tgt = 'P%d' % ((k + 1) % n)
        pc.add(pid, 'Aba de cola', 'Glue tab', 'glue', pts, 'P%d' % k, ax, R(math.degrees(th)))
        from shapely.geometry import Polygon as _P, LineString as _L
        gg = _P(pts).difference(_L(ax).buffer(2.0, cap_style=2))
        gg = max(getattr(gg, 'geoms', [gg]), key=lambda q: q.area).buffer(-0.3, join_style=2).buffer(0.3, join_style=2)   # sem lasca
        gc = [(R(x), R(y)) for x, y in gg.exterior.coords[:-1]]
        pc.glue.append({'panel': pid, 'target': tgt, 'poly': gc, 'lado': 'frente',
                        'nota': 'cola no lado impresso da aba (sem tinta/verniz); gruda por dentro da ' + pc.panels[tgt].pt.lower()})
        pc.no_art.append({'poly': gc, 'motivo': 'cola', 'tipo': 'proibido'})
        abas.append(pid)
    # montagem virtual por planos (faces em planos quaisquer)
    planos = {'fundo': ((0.0, 0.0, 1.0), 0.0), 'topo': ((0.0, 0.0, -1.0), R(Hw))}
    faces3d = {'fundo': [(x, y, 0.0) for x, y in V]}
    for k in range(n):
        a, b = V[k], V[(k + 1) % n]
        planos['p%d' % k] = ((R(nk[k][0]), R(nk[k][1]), 0.0), R(ab))
        faces3d['p%d' % k] = [(a[0], a[1], 0.0), (b[0], b[1], 0.0), (b[0], b[1], -Hw), (a[0], a[1], -Hw)]
    xs = [x for x, y in V]; ys = [y for x, y in V]
    pc.box = {'bbox': (min(xs), max(xs), min(ys), max(ys), -Hw, 0), 'faces': [], 'planos3d': planos, 'faces3d': faces3d}
    pc.art.append({'panel': 'B', 'up3d': (0, 1, 0), 'principal': principal,
                   'nota': ('face externa do topo da tampa (logo)' if not por_baixo else 'face de BAIXO (externa) do fundo; o interior nao e impresso')})
    for k in range(n):
        pc.art.append({'panel': 'P%d' % k, 'up3d': up_paredes})
    b = pc.bounds()
    pc.cotas_h = [(min(xs), max(xs), '%.1f' % (max(xs) - min(xs)))]
    pc.cotas_v = [(min(ys), max(ys), '%.1f' % (max(ys) - min(ys))), (max(ys), R(max(ys) + Hw), '%g' % R(Hw))]
    pc.checks += [('apotema da base vinco a vinco (centro ao vinco, medido)', R(-V[0][1]), ab, 0.01),
                  ('largura de cada parede = 2 apotema tan(180/n)', R(math.dist(V[0], V[1])), s, 0.02),
                  ('recuo da dobra da aba = t / sen(360/n) (aba a t por dentro da vizinha)', R(math.dist(V[1], pc.panels['P0'].pts[1])), t / sn, 0.01),
                  ('ponta da aba de cola >= 6 mm de altura', min(ponta, 6.0), 6.0, 0.01)]
    return V, s, g, ponta


def build(C, L, A, t=0.4, n='6', tampa='auto'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    n = int(n)
    assert n in (3, 6, 8), 'n = 3 (triangular), 6 (sextavada) ou 8 (oitavada)'
    assert abs(L - C) < 0.01 or L == 0, 'caixa poligonal regular: L = C (medida entre faces opostas)'
    assert C >= {3: 40, 6: 60, 8: 80}[n] and A >= 20, 'minimos: C 40 (n=3) / 60 (n=6) / 80 (n=8), A 20 mm'
    cmax = 150 if n == 3 else 300                # (banca corte n=3) lado = 1,732 C: acima de 150 a parede embarriga e a faca passa da mesa do plotter
    assert C <= cmax and A <= 200, 'maximos: C %d (n=%d), A 200 mm (acima disso use papelao/caixa rigida)' % (cmax, n)
    hmin = {3: 20.0, 6: 20.0, 8: 26.0}[n]             # (banca vinco r1) tampa mais alta = aba de cola maior
    if tampa == 'auto': At = R(max(hmin, round(0.5 * A)))
    elif tampa == 'total': At = A
    else: At = float(tampa)
    assert hmin <= At <= A + 0.01, 'altura da tampa entre %g mm e A' % hmin
    folga = 1.5 if (C > 200 or n == 3) else 1.0   # (banca vinco n=3) canto de 60 graus: folga maior para a tampa nao raspar na ponta
    ab = R(C / 2 + 1.5 * t)                      # aba de cola (t) por dentro de cada parede + meia espessura da parede
    abt = R(ab + 2 * t + folga / 2)               # tampa: fundo por fora (ab + t/2) + aba de cola da tampa (t) + meia espessura + folga
    Hw = R(A + t / 2); Ht = R(At + t / 2)
    nome = {3: 'triangular', 6: 'sextavada', 8: 'oitavada'}[n]
    st = Structure(CODE, SLUG, 'Caixa tampa e fundo poligonal (triangular / sextavada / oitavada)', 'Polygonal lid and base box (triangular / hexagonal / octagonal)',
                   'Tampa encaixada', 'tampa e fundo de base poligonal regular, cantos colados (familia ECMA B)',
                   {'C': C, 'L': C, 'A': A, 'altura_tampa': At, 'n_lados': n, 'apotema_fundo': ab, 'apotema_tampa': abt}, t,
                   'Cartao duplex/triplex 300 a 350 g (vincos em 3-4 direcoes: acima de 350 g usar contra-vinco)', {'n': str(n), 'tampa': tampa},
                   ['Vincar todas as linhas azuis das duas pecas (paredes e abas de cola).',
                    'FUNDO: dobrar as %d paredes para cima. Passar cola no lado impresso de cada aba de canto e grudar a aba POR DENTRO da parede vizinha (sempre no mesmo sentido, uma depois da outra).' % n,
                    'Segurar cada canto uns 20 s. A ultima aba entra por dentro da primeira parede.',
                    'TAMPA: montar do mesmo jeito (ela e um pouco maior para vestir o fundo).',
                    'Colocar o produto no fundo e vestir a tampa encaixando os cantos (a tampa so entra numa posicao a cada %d graus).' % (360 // n)])
    tp = Piece('tampa', 'Tampa', 'Lid')
    bandeja_poligonal(tp, n, abt, Ht, t, (0, 0, 1), ('Tampa (topo)', 'Lid top'), True, False)
    tp.checks.append(('altura da parede da tampa = altura da tampa + t/2 (medida na faca)', R(tp.panels['P0'].pts[0][1] - tp.panels['P0'].pts[4][1]), At + t / 2, 0.01))
    tp.checks.append(('apotema da tampa = fundo por fora (ab + t/2) + aba de cola + t/2 + folga/2', abt, ab + 2 * t + folga / 2, 0.01))
    f = Piece('fundo', 'Fundo', 'Base')
    bandeja_poligonal(f, n, ab, Hw, t, (0, 0, -1), ('Fundo (por baixo)', 'Base (underside)'), False, True)
    f.checks.append(('altura da parede do fundo = A + t/2 (medida na faca)', R(f.panels['P0'].pts[0][1] - f.panels['P0'].pts[4][1]), A + t / 2, 0.01))
    f.checks.append(('apotema do fundo = C/2 + 1,5t (aba de cola por dentro + meia parede)', ab, C / 2 + 1.5 * t, 0.01))
    # a tampa cobre a parte de cima das paredes do fundo: arte so na faixa visivel junto da base (igual E0007)
    vis = R(Hw - (At + t / 2 + t))
    th = 2 * math.pi / n
    V = f.panels['B'].pts
    novas = []
    for a in f.art:
        k = a['panel']
        if not k.startswith('P'):
            novas.append(a); continue
        i = int(k[1:])
        p0, p1 = f.panels[k].pts[0], f.panels[k].pts[1]   # vinco da base da parede (com o recuo d)
        nx, ny = math.cos(-math.pi / 2 + i * th), math.sin(-math.pi / 2 + i * th)
        faixa = lambda h0, h1: [(R(p0[0] + h0 * nx), R(p0[1] + h0 * ny)), (R(p1[0] + h0 * nx), R(p1[1] + h0 * ny)),
                                (R(p1[0] + h1 * nx), R(p1[1] + h1 * ny)), (R(p0[0] + h1 * nx), R(p0[1] + h1 * ny))]
        if vis < 12:
            f.no_art.append({'poly': f.panels[k].pts, 'motivo': 'parede do fundo coberta pela tampa', 'tipo': 'escondido_aceita_sangria'})
            continue
        if vis < Hw - 0.01:
            f.no_art.append({'poly': faixa(max(vis, 0), Hw), 'motivo': 'coberta pela tampa (so cor)', 'tipo': 'evitar_texto'})
            a['visivel'] = faixa(0, vis)
            a['nota'] = 'so a faixa de %g mm junto da base fica visivel com a tampa' % vis
        novas.append(a)
    f.art = novas
    for a in tp.art:
        if a['panel'] == 'P0': a['nota'] = 'parede da frente da tampa (2a opcao de logo/nome)'
    if n == 3:
        st.montagem.insert(1, 'Triangular: pre-dobrar cada aba de cola (120 graus) antes de passar cola; ela tende a voltar.')
        st.montagem.append('Triangular: C e o diametro do circulo interno (lado interno = %g mm); os cantos de 60 graus tem espaco morto e amassam facil.' % R(C * math.sqrt(3)))
    st.montagem.append('Faca de aco: o degrau de %.1f mm no fim do vinco de cada parede (recuo da aba de cola) pode ser feito como curva fechada; no plotter sai exato.' % round(t / math.sin(th), 1))
    st.params['recuo_aba_mm'] = R(t / math.sin(th))
    st.params['faixa_visivel_fundo'] = max(vis, 0)
    st.params['folga_total'] = folga
    st.pieces += [tp, f]
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
