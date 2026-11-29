# -*- coding: utf-8 -*-
"""E0079 - Topo de bolo (cake topper): placa recortada (oval/redonda, retangular ou arco) com 2 hastes de cartao
ou para colar num palito de madeira. Papelaria de festa: aniversario, cha de bebe, casamento, Dia das Maes.
C x A = largura x altura da placa; L = comprimento livre das hastes abaixo da placa (haste=palito: L = 0).
Cartao 300 a 350 g (couche fosco/brilho, glitter colado depois) ou papel fotografico 230 g colado em cartao.
face=dupla (29/11 09h17, fila do investigador): 2 placas espelhadas unidas por um vinco no topo, dobradas costas com costas e coladas
(frente e verso impressos; com haste=palito o palito fica preso no meio; com haste=cartao as hastes ficam com 2 camadas).
Uso: python E0079_topo_de_bolo.py C L A [t] [--var formato=oval|retangular|arco] [--var haste=cartao|palito] [--var face=simples|dupla]"""
import math
from shapely.geometry import Polygon, LineString, box as sbox
from shapely.ops import unary_union
from molderto import Structure, Piece, R, rect, fillet, cli

CODE, SLUG = 'E0079', 'topo_de_bolo'
SIZES = [(100, 60, 70), (150, 70, 100), (200, 80, 130)]


def _corda(C):
    """(dupla) largura do vinco do topo nas placas curvas"""
    return R(min(max(0.35 * C, 25.0), 0.6 * C))


def _placa(C, A, formato, dupla=False):
    if dupla and formato == 'oval':           # elipse cortada numa corda no topo (vinco): altura total = A, corda = _corda(C)
        wf = _corda(C); k = math.sqrt(1 - (wf / C) ** 2); b = A / (1 + k)
        n = 192
        P = Polygon([(C / 2 + C / 2 * math.cos(2 * math.pi * i / n), b + b * math.sin(2 * math.pi * i / n)) for i in range(n)])
        P = P.intersection(sbox(-1, -1, C + 1, A))
        return [(R(x), R(y)) for x, y in P.exterior.coords[:-1]]
    if dupla and formato == 'arco':           # arco cortado na corda do topo
        wf = _corda(C); k = math.sqrt(1 - (wf / C) ** 2)
        ha = min(C / 2.0, 0.6 * A); y0 = A - ha * k
        pts = [(0, 0), (C, 0)]
        n = 96
        for i in range(n + 1):
            a = math.pi * i / n
            pts.append((C / 2 + C / 2 * math.cos(a), y0 + ha * math.sin(a)))
        P = Polygon(fillet([(R(x), R(y)) for x, y in pts], {0: 3.0, 1: 3.0})).intersection(sbox(-1, -1, C + 1, A))
        return [(R(x), R(y)) for x, y in P.exterior.coords[:-1]]
    if dupla:                                 # retangular: cantos de cima vivos (sao as pontas do vinco)
        rr = R(min(6.0, 0.08 * min(C, A)))
        return fillet(rect(0, 0, C, A), {0: rr, 1: rr})
    if formato == 'oval':                     # C = A da um circulo
        n = 96
        return [(R(C / 2 + C / 2 * math.cos(2 * math.pi * k / n)), R(A / 2 + A / 2 * math.sin(2 * math.pi * k / n))) for k in range(n)]
    if formato == 'arco':                     # retangulo com topo em meia-elipse (altura do arco = C/2, limitada a 0,6 A)
        ha = min(C / 2.0, 0.6 * A)
        pts = [(0, 0), (C, 0)]
        n = 48
        for k in range(n + 1):
            a = math.pi * k / n
            pts.append((R(C / 2 + C / 2 * math.cos(a)), R(A - ha + ha * math.sin(a))))
        return fillet([(R(x), R(y)) for x, y in pts], {0: 3.0, 1: 3.0})
    rr = R(min(6.0, 0.08 * min(C, A)))
    return fillet(rect(0, 0, C, A), {0: rr, 1: rr, 2: rr, 3: rr})


def build(C, L, A, t=0.4, formato='oval', haste='cartao', face='simples'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert formato in ('oval', 'retangular', 'arco'), 'formato = oval, retangular ou arco'
    assert haste in ('cartao', 'palito'), 'haste = cartao ou palito'
    assert face in ('simples', 'dupla'), 'face = simples ou dupla'
    dupla = face == 'dupla'
    assert 50 <= C <= 300 and 30 <= A <= 220, 'placa: C 50 a 300, A 30 a 220 mm'
    assert 0.25 <= t <= 0.6, 'espessura 0,25 a 0,6 mm (cartao 250 a 350 g)'
    if haste == 'cartao':
        assert 40 <= L <= 120, 'haste de cartão: L 40 a 120 mm (palito de madeira: use haste=palito e L = 0)'
        assert C >= 70, 'haste de cartão pede C >= 70 (2 hastes); placa menor: haste=palito'
    else:
        assert L == 0, 'haste=palito: L = 0 (o palito de madeira é colado no verso)'
    st = Structure(CODE, SLUG, 'Topo de bolo (%s, haste de %s%s)' % (formato, 'cartão' if haste == 'cartao' else 'palito', ', dupla face' if dupla else ''),
                   'Cake topper (%s, %s stick%s)' % ({'oval': 'oval', 'retangular': 'rectangular', 'arco': 'arch'}[formato], 'card' if haste == 'cartao' else 'wooden', ', double-sided' if dupla else ''),
                   'Formatos especiais', 'topo de bolo / cake topper: placa recortada com 2 hastes de cartão integradas ou palito colado no verso',
                   {'C': C, 'L': L, 'A': A}, t, (('Cartão 250 a 300 g (couché fosco/brilho); FIBRA PARALELA AO VINCO do topo (dobra 180 graus sem trincar a tinta); 2 camadas coladas = firmeza de 500-600 g' if haste == 'palito' else
                    'Cartão 250 a 300 g (couché fosco/brilho); fibra no sentido da altura (haste firme): o vinco do topo fica contra a fibra – vinco bem formado, impressão por fora; tinta escura no topo pode trincar levemente (verniz ou laminação BOPP fosca reduz); 2 camadas coladas = firmeza de 500-600 g') if dupla else
                   'Cartão 300 a 350 g (couché) ou papel fotográfico colado em cartão; fibra no sentido da altura'), {'formato': formato, 'haste': haste, 'face': face},
                   ['Cortar (plotter ou faca). Fibra do cartão no sentido da altura (a haste fica mais firme).'])
    pc = Piece('topo', 'Topo de bolo', 'Cake topper')
    P = Polygon(_placa(C, A, formato, dupla)).buffer(0)
    wl = 0.0
    pc_noart = []; art_poly = P
    if P.geom_type != 'Polygon': P = max(P.geoms, key=lambda g: g.area)
    placa = [(R(x), R(y)) for x, y in P.simplify(0.02).exterior.coords[:-1]]
    livres = []
    if haste == 'cartao':
        wl = R(min(12.0, max(8.0, 0.07 * C)))          # largura da haste
        if L > 80: wl = max(wl, 10.0)                  # (banca corte/vinco) haste longa: mínimo 10 mm (não flamba ao fincar)
        xs = (R(C / 4), R(3 * C / 4))
        legs = []; caixas = []
        for xc in xs:
            # raiz real da haste = borda de baixo da placa na largura da haste (oval: acima de y = 0)
            yr = max(min(y for x, y in P.intersection(LineString([(xx, -1), (xx, A + 1)])).coords) for xx in (xc - wl / 2, xc + wl / 2))
            yr = R(yr)
            ponta = R(wl / 2 / math.tan(math.radians(30)))   # ponta de 60 graus (entra no bolo sem esmagar)
            ytop = R(yr + 0.3 * A)                             # sobe por dentro da placa (emenda firme)
            yp = R(yr - L - 1.0)                               # R 1 na ponta de 60 graus come 1 mm (1/sen30 - 1): desenha 1 mm a mais
            q = fillet([(xc - wl / 2, ytop), (xc - wl / 2, yp + ponta), (xc, yp), (xc + wl / 2, yp + ponta), (xc + wl / 2, ytop)], {2: 1.0})
            legs.append(Polygon(q))
            caixas.append((xc, yr, sbox(xc - wl / 2 - 3.5, yp - 1, xc + wl / 2 + 3.5, yr)))
        U = unary_union([P] + legs)
        U = U.buffer(3.0, join_style=1).buffer(-3.0, join_style=1)   # raio 3 nos cantos concavos (haste-placa): nao rasga
        U = U.simplify(0.02)
        pts = [(R(x), R(y)) for x, y in U.exterior.coords[:-1]]
        Ug = Polygon(pts)
        for xc, yr, cx in caixas:
            hp = Ug.intersection(cx).buffer(0)
            if hp.geom_type != 'Polygon': hp = max(hp.geoms, key=lambda g: g.area)
            pc.no_art.append({'poly': [(R(x), R(y)) for x, y in hp.exterior.coords[:-1]],
                              'motivo': 'haste (entra no bolo): sem tinta, verniz ou glitter', 'tipo': 'proibido'})
            livres.append(R(yr - min(y for x, y in hp.exterior.coords)))
        ap = Ug.difference(unary_union([c for _, _, c in caixas])).buffer(0)
        if ap.geom_type != 'Polygon': ap = max(ap.geoms, key=lambda g: g.area)
        placa = [(R(x), R(y)) for x, y in ap.exterior.coords[:-1]]
        st.montagem += ['Fincar as 2 hastes no bolo até a placa ficar uns 5 mm acima da cobertura. Pasta americana, ganache gelado ou cobertura firme: furar antes com um palito (a haste de cartão dobra se forçar).',
                        'A parte da haste que entra no bolo é sem tinta: proteger com plástico filme/fita se a cobertura for úmida. Não comestível: retirar antes de servir.']
    else:
        pts = [(R(x), R(y)) for x, y in P.simplify(0.02).exterior.coords[:-1]]
        st.montagem += ['Colar no verso um palito de madeira (churrasco/pirulito) com cola quente ou fita dupla face, do meio da placa até 10 mm abaixo dela.',
                        'Opcional: colar 2 placas iguais costas com costas com o palito no meio (frente e verso impressos). Não comestível: retirar antes de servir.']
    if dupla:   # a suavizacao (buffer) desloca centesimos as pontas do vinco: encaixa em y = A
        def _snap(q):
            o = []
            for x, y in q:
                pt = (x, A) if abs(y - A) < 0.06 else (x, y)
                if not o or abs(pt[0] - o[-1][0]) + abs(pt[1] - o[-1][1]) > 1e-6: o.append(pt)
            return o
        pts = _snap(pts); placa = _snap(placa)
        if formato != 'retangular':
            # (banca 29/11 09h17, corte/vinco) o encontro das 2 placas na ponta do vinco formava um V agudo (30-38 graus): arredondar R 1
            # (fechamento morfologico da uniao F + espelho) e o vinco vai ate o apice do arco
            esp = lambda q: [(x, 2 * A - y) for x, y in q][::-1]
            def _fecha(q):
                U = unary_union([Polygon(q), Polygon(esp(q))]).buffer(1.0, join_style=1, quad_segs=16).buffer(-1.0, join_style=1, quad_segs=16)
                H = U.intersection(sbox(-50, -1000, C + 50, A)).buffer(0)
                if H.geom_type != 'Polygon': H = max(H.geoms, key=lambda g: g.area)
                return _snap([(R(x), R(y)) for x, y in H.simplify(0.01).exterior.coords[:-1]])
            pts = _fecha(pts); placa = _fecha(placa)
    pc.add('F', 'Topo de bolo', 'Cake topper', 'face', pts, cover=[(R(x), R(y)) for x, y in Polygon(placa).envelope.exterior.coords[:-1]])
    pc.art.append({'panel': 'F', 'up3d': (0, 1, 0), 'principal': True, 'poligono': placa,
                   'nota': 'placa do topo (nome, idade, tema): o formato da arte pode seguir o contorno; nada nas hastes'})
    wv = 0.0
    if dupla:
        # vinco = trecho reto do contorno em y = A (corda); Verso = espelho da Frente nesse eixo, dobra 180 para tras
        topo = [p for p in pts if abs(p[1] - A) < 0.011]
        assert len(topo) >= 2, 'dupla: vinco do topo nao encontrado'
        xa, xb = min(p[0] for p in topo), max(p[0] for p in topo)
        wv = R(xb - xa)
        assert wv >= 20.0, 'dupla: vinco do topo curto demais (< 20 mm): aumente C'
        espelho = lambda q: [(x, R(2 * A - y)) for x, y in q][::-1]
        cov = None if formato != 'retangular' else espelho(pc.panels['F'].cover)
        pc.add('V', 'Verso (atrás)', 'Back', 'verso', espelho(pts), 'F', [(xa, A), (xb, A)], 180, cover=cov)
        pc.panels['V'].vinco_recuo = (0.8, 0.8)   # (banca vinco) vinco para 0,8 mm antes do corte nas 2 pontas
        pc.art.append({'panel': 'V', 'up3d': (0, 1, 0), 'principal': False, 'poligono': espelho(placa),
                       'nota': 'verso da placa (visto por trás do bolo): pode repetir a frente ou ter outra mensagem; nada nas hastes'})
        for na in list(pc.no_art):
            pc.no_art.append(dict(na, poly=espelho(na['poly'])))
        gV = Polygon(espelho(placa)).buffer(-3.0, join_style=2)
        if gV.geom_type != 'Polygon': gV = max(gV.geoms, key=lambda g: g.area)
        gV = gV.difference(sbox(-1, A, C + 1, A + 3.0))          # cola recua 3 mm do vinco (a dobra de 180 assenta sem enrugar)
        if gV.geom_type != 'Polygon': gV = max(gV.geoms, key=lambda g: g.area)
        if haste == 'cartao':
            # (banca 29/11 09h17, vinco/corte/arte) as 2 camadas da haste tambem sao coladas (recuo 1,5 mm das bordas, para 8 mm antes da ponta)
            hz = []
            for xc, yr, cx in caixas:
                yp_ = Polygon(pts).intersection(sbox(xc - wl / 2, -1000, xc + wl / 2, yr)).bounds[1]
                hz.append(sbox(xc - wl / 2 + 1.5, yr - 0.01, xc + wl / 2 - 1.5, yr + 0.3 * A))
                hz.append(sbox(xc - wl / 2 + 1.5, yp_ + 8.0, xc + wl / 2 - 1.5, yr + 0.01))
            hzV = unary_union([Polygon([(x, 2 * A - y) for x, y in h.exterior.coords]) for h in hz])
            gV = unary_union([gV, hzV.intersection(Polygon(espelho(pts)).buffer(-1.5, join_style=2))]).buffer(0)
            if gV.geom_type != 'Polygon': gV = max(gV.geoms, key=lambda g: g.area)
        pc.glue.append({'panel': 'V', 'target': 'F', 'poly': [(R(x), R(y)) for x, y in gV.simplify(0.05).exterior.coords[:-1]], 'lado': 'verso',
                        'nota': 'cola atóxica (bastão ou PVA em filme fino) ou fita dupla face no lado SEM impressão (miolo), placa e hastes; as 2 placas ficam costas com costas'})
        st.montagem = [m for m in st.montagem if not m.startswith('Colar no verso um palito') and not m.startswith('Opcional: colar 2 placas')]
        if haste == 'palito':
            st.montagem[0] = 'Cortar (plotter ou faca). Fibra do cartão PARALELA ao vinco do topo (a dobra de 180 graus não trinca a tinta).'
        st.montagem.insert(1, 'Vincar a linha azul do topo e dobrar ao meio para trás (180 graus): a frente e o verso ficam por fora, o lado sem impressão por dentro.')
        if haste == 'palito':
            st.montagem.insert(2, 'Passar cola (bastão, PVA em filme fino ou fita dupla face) no miolo, deitar o palito (até 3 mm de diâmetro) no meio do lado de dentro, do meio da placa até 10 mm abaixo dela, com um fio de cola quente ao longo dele, e fechar as 2 placas apertando por 1 min. Não comestível: retirar antes de servir.')
        else:
            st.montagem.insert(2, 'Passar cola atóxica (bastão ou PVA em filme fino) ou fita dupla face no miolo, na placa E nas hastes até 8 mm da ponta, e fechar as 2 placas alinhando as hastes (coladas, as 2 camadas ficam firmes). Apertar 1 min e deixar secar antes de fincar.')
    pb = Polygon(pts).bounds
    pc.box = {'bbox': (0, C, R(pb[1]), A, 0, 0), 'bbox_cobertura': (0, C, 0, A, 0, 0), 'faces': ['z0']}
    if formato != 'retangular':   # placa curva: cobertura = a propria placa (nao o retangulo)
        pc.panels['F'].cover = None
        pc.box['faces'] = []
    Pp = Polygon(_placa(C, A, formato, dupla)).buffer(0)
    pc.checks += [('placa C', R(Pp.bounds[2] - Pp.bounds[0]), C, 0.3),
                  ('placa altura', R(Pp.bounds[3] - Pp.bounds[1]), A, 0.3)]
    for i, lv in enumerate(livres):
        pc.checks.append(('haste %d: comprimento livre da raiz real até a ponta' % (i + 1), lv, L, 0.3))
    if dupla:
        pc.checks.append(('dupla: vinco do topo >= 20 mm', wv >= 20.0, True, 0))
        pc.checks.append(('dupla: verso = espelho exato da frente (hastes e furos coincidem dobrados)', R(Polygon(pc.panels['V'].pts).area - Polygon(pts).area), 0.0, 0.05))
    if haste == 'palito':
        pc.checks.append(('palito: contorno = placa', R(Polygon(pts).bounds[1]), 0.0, 0.3))
    st.params['haste_largura_mm'] = wl
    if dupla: st.params['vinco_topo_mm'] = wv
    st.params['ficha_faca'] = ('sem vinco; cantos côncavos haste-placa R 3; ponta da haste 60 graus com R 1; plotter: lâmina 45 graus, cartão até 350 g'
                               if haste == 'cartao' else 'sem vinco; recorte simples (plotter ou faca); palito colado no verso')
    if dupla:
        st.params['ficha_faca'] = st.params['ficha_faca'].replace('sem vinco', 'vinco de %.1f mm no topo (régua 2 pt, canal = régua + 1,5 t, dobra 180 graus, para 0,8 mm antes do corte; oval/arco: encontro das placas R 1); plotter: pré-vincar com riscador' % wv)
        st.params['ficha_faca'] += '; impressão de um lado só da folha (frente e verso ficam por fora)'
        st.params['ficha_faca'] = st.params['ficha_faca'].replace('palito colado no verso', 'palito colado no miolo, entre as 2 placas')
    pc.cotas_h = [(0, C, '%g' % C)]
    pc.cotas_v = ([(R(pb[1]), R(pb[1] + L), 'haste %g' % L)] if L else []) + [(0, A, '%g' % A)] + ([(A, R(2 * A), '%g' % A)] if dupla else [])
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
