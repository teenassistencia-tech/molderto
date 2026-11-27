# -*- coding: utf-8 -*-
"""E0024 - Tag (etiqueta de pendurar) simples ou dobrada, com furo para cordao/ilhos. Cartao.
Uso: roupa, presente, lembrancinha, preco, bijuteria, "feito a mao". C x A = tag pronta (largura x altura); L nao e usado (0).
Uso: python E0024_tag.py C 0 A [t] [--var formato=chanfrado|arredondado|reto] [--var dobra=nao|sim] [--var furo=5|ilhos]"""
import math
from molderto import Structure, Piece, R, rect, circle, fillet, cli

CODE, SLUG = 'E0024', 'tag'
SIZES = [(40, 0, 70), (50, 0, 90), (70, 0, 110)]


def _contorno(x0, y0, x1, y1, formato, topo=True):
    """Contorno da tag; 'topo' = lado do furo (y1) recebe o chanfro/arredondado."""
    w = x1 - x0
    if formato == 'chanfrado':
        c = R(min(0.22 * w, 14.0))
        pts = [(x0, y0), (x1, y0), (x1, y1 - c), (x1 - c, y1), (x0 + c, y1), (x0, y1 - c)] if topo else \
              [(x0, y0 + c), (x0 + c, y0), (x1 - c, y0), (x1, y0 + c), (x1, y1), (x0, y1)]
        r = {i: 1.0 for i in range(6)}
        if topo: r[0] = 2.0; r[1] = 2.0
        else: r[4] = 2.0; r[5] = 2.0
        return fillet(pts, r)
    if formato == 'arredondado':
        rr = R(min(0.18 * w, 10.0))
        return fillet(rect(x0, y0, x1, y1), {0: rr, 1: rr, 2: rr, 3: rr})
    return fillet(rect(x0, y0, x1, y1), {0: 2.0, 1: 2.0, 2: 2.0, 3: 2.0})


def build(C, L, A, t=0.4, formato='chanfrado', dobra='nao', furo='5'):
    C, A, t = float(C), float(A), float(t)
    assert C >= 25 and A >= 35, 'minimos: C 25, A 35 mm'
    st = Structure(CODE, SLUG, 'Tag de pendurar (simples ou dobrada)', 'Hang tag (single or folded)', 'Formatos especiais', 'tag / etiqueta de pendurar',
                   {'C': C, 'L': 0, 'A': A}, t, 'Cartao 300 a 350 g (kraft, supremo ou couche fosco)', {'formato': formato, 'dobra': dobra, 'furo': furo},
                   ['Cortar (fibra do cartao no sentido da altura A).', 'Tag dobrada: vincar a linha azul e dobrar ao meio (a frente fica por fora).',
                    'Passar o cordao/fita pelo furo (ou aplicar o ilhos).'])
    pc = Piece('tag', 'Tag', 'Tag')
    dfuro = 5.0 if furo == '5' else 4.5       # ilhos 4,5 mm: o ilhos aplicado cobre a borda
    dtop = max(8.0 if furo == 'ilhos' else 7.5, 0.11 * A)     # (rodada 5) ilhos: centro >= 8 mm do topo
    yfur = R(A - dtop)
    if dobra == 'sim':
        # dobra vertical (como um livrinho): Frente | Verso; o verso dobra 180 graus para tras; furo atravessa as 2 folhas
        # (rodada 5, arte) Verso | Frente: o livrinho abre como livro (vinco a esquerda da capa)
        V = _folha(0, C, A, formato, 'D')
        F = _folha(C, 2 * C, A, formato, 'E')
        yt = _topo_reto(C, A, formato)
        if formato == 'chanfrado': yt = R(yt - 1.0)    # (rodada 5, corte) vinco para 1 mm antes do vertice do V
        pc.add('F', 'Frente', 'Front', 'face', F, cover=rect(C, 0, 2 * C, A))   # cobertura = retangulo (chanfro/raio e o formato)
        pc.add('V', 'Verso (atras)', 'Back', 'verso', V, 'F', [(C, 0), (C, yt)], 180)
        for xx in (C / 2, 1.5 * C):
            pc.extra_cuts.append({'pts': circle(xx, yfur, dfuro / 2, 32), 'closed': True, 'nome': 'furo'})
            pc.no_art.append({'poly': circle(xx, yfur, dfuro / 2 + 2.5, 32), 'motivo': 'em volta do furo do cordao (+2,5 mm): sem logo/texto, cor pode passar', 'tipo': 'evitar_texto'})
        pc.art.append({'panel': 'F', 'up3d': (0, 1, 0), 'principal': True, 'nota': 'frente (capa do livrinho), furo em cima'})
        pc.art.append({'panel': 'V', 'up3d': (0, 1, 0), 'nota': 'parte de tras; o miolo (lado de dentro) so e impresso se a grafica imprimir frente e verso'})
        pc.box = {'bbox': (C, 2 * C, 0, A, 0, 0), 'faces': ['z0']}
        pc.checks.append(('furos das 2 folhas coincidem dobrados (simetricos ao vinco)', R(1.5 * C - C), R(C - C / 2), 0.01))
        pc.cotas_h = [(0, C, '%g' % C), (C, 2 * C, '%g' % C)]
        pc.cotas_v = [(0, A, '%g' % A)]
    else:
        pc.add('F', 'Frente', 'Front', 'face', _contorno(0, 0, C, A, formato, True), cover=rect(0, 0, C, A))
        pc.extra_cuts.append({'pts': circle(C / 2, yfur, dfuro / 2, 32), 'closed': True, 'nome': 'furo'})
        pc.no_art.append({'poly': circle(C / 2, yfur, dfuro / 2 + 2.5, 32), 'motivo': 'em volta do furo do cordao (+2,5 mm): sem logo/texto, cor pode passar', 'tipo': 'evitar_texto'})
        pc.art.append({'panel': 'F', 'up3d': (0, 1, 0), 'principal': True, 'nota': 'frente (o verso pode ser impresso a parte: preco, cuidados)'})
        pc.box = {'bbox': (0, C, 0, A, 0, 0), 'faces': ['z0']}
        pc.cotas_v = [(0, A, '%g' % A)]
    pc.checks.append(('furo a >= 5 mm da borda de cima', min(dtop - dfuro / 2, 5.0), 5.0, 0.01))
    if not pc.cotas_h: pc.cotas_h = [(0, C, '%g' % C)]
    st.pieces.append(pc)
    return st


def _topo_reto(C, A, formato):
    """altura ate onde o lado da dobra e reto (o vinco vai de 0 ate aqui)"""
    return R(A - min(0.22 * C, 14.0)) if formato == 'chanfrado' else A


def _folha(x0, x1, A, formato, lado_dobra):
    """Folha da tag dobrada: o lado da dobra (E ou D) tem cantos vivos (e vinco), exceto o chanfro de cima, espelhado nas 2 folhas."""
    w = x1 - x0
    if formato == 'chanfrado':
        c = R(min(0.22 * w, 14.0))
        pts = [(x0, 0), (x1, 0), (x1, A - c), (x1 - c, A), (x0 + c, A), (x0, A - c)]
        r = {2: 1.0, 3: 1.0, 4: 1.0, 5: 1.0}
        if lado_dobra == 'D': r[0] = 2.0; r.pop(2)
        else: r[1] = 2.0; r.pop(5)
        return fillet(pts, r)
    rr = R(min(0.18 * w, 10.0)) if formato == 'arredondado' else 2.0
    pts = rect(x0, 0, x1, A)
    r = {0: rr, 3: rr} if lado_dobra == 'D' else {1: rr, 2: rr}
    return fillet(pts, r)


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
