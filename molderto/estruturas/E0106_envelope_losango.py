# -*- coding: utf-8 -*-
"""E0106 - Envelope losango (diamante / tipo convite): 4 abas TRIANGULARES (laterais, de baixo colada e de fechar).
C x A = medida do CARTAO que vai dentro; L = espessura do conteudo (0 a 5 mm). O envelope ganha 4 mm + L em cada medida.
A faca aberta tem forma de losango (envelope classico de convite de casamento/aniversario).
Uso: python E0106_envelope_losango.py C L A [t] [--var ponta=bico|redonda]
Regra de cobertura (sem buraco nos cantos das costas): aba lateral (ws) x aba de cima/baixo (h) >= W x H / 4 com folga."""
import math
from shapely.geometry import Polygon
from shapely.ops import unary_union
from shapely import affinity
from molderto import Structure, Piece, R, rect, fillet, cli

CODE, SLUG = 'E0106', 'envelope_losango'
SIZES = [(100, 1, 70), (150, 1, 150), (210, 2, 148)]


def build(C, L, A, t=0.18, ponta='bico'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert ponta in ('bico', 'redonda'), 'ponta = bico ou redonda'
    assert min(C, A) >= 60 and C * A >= 5400 and 0 <= L <= 5, 'minimos: cartao 90 x 60 mm (ou 60 x 90); espessura 0 a 5 mm'
    W = R(C + 4 + L); H = R(A + 4 + L)          # (banca r1) folga 4 mm: quina do cartao fora do furinho de canto
    assert 0.6 <= W / H <= 2.2, 'proporcao do envelope entre 0,6 e 2,2 (largura / altura)'
    e = 1.0                                           # alivio: abas comecam 1 mm para fora do canto da Frente
    ws = R(0.49 * W + L)                              # abas laterais: ponta em H/2 (quase se encontram no meio)
    # cobertura dos cantos: ws * h >= W*H/4 (+ 25%: angulo entre as bordas fecha o furinho de canto em <= 6 mm)
    hmin = 1.25 * W * H / (4 * (ws - L))
    # aba de baixo (colada nas laterais): cresce de 0,78 H ate 0,92 H ate a faixa de cola ter >= max(80; 1,2% W x H) mm2
    rp_s0 = R(min(6.0, 0.08 * H)); rp_b0 = R(min(8.0, 0.08 * W)); amin = R(max(80.0, 0.012 * W * H))
    Ls = Polygon(fillet([(0.0, e), (-ws, R(H / 2)), (0.0, H - e)], {1: rp_s0})); Ls = affinity.scale(Ls, -1, 1, origin=(0, 0))
    for fb in [0.78 + 0.02 * i for i in range(8)]:
        hb = R(max(fb * H, hmin) + L)
        Bt = affinity.scale(Polygon(fillet([(e, 0), (R(W / 2), -hb), (W - e, 0)], {1: rp_b0})), 1, -1, origin=(0, 0))
        ga = Ls.buffer(-2.0, join_style=2).intersection(Bt.buffer(-2.0, join_style=2)).area
        if ga >= amin: break
    assert ga >= amin, 'envelope pequeno/largo demais: sem faixa de cola suficiente (aumente o cartao)'
    ht = R(max(0.62 * H if ponta == 'bico' else 0.68 * H, hmin) + L)                   # aba de fechar (passa sobre a de baixo)
    rp_s = R(min(6.0, 0.08 * H)); rp_b = R(min(8.0, 0.08 * W))
    rp_t = rp_b if ponta == 'bico' else R(min(0.22 * W, 0.45 * ht))
    st = Structure(CODE, SLUG, 'Envelope losango (ponta ' + ('bico' if ponta == 'bico' else 'redonda') + ')',
                   'Diamond envelope (' + ('pointed' if ponta == 'bico' else 'rounded') + ' flap)',
                   'Envelopes', 'envelope losango / diamond (4 abas triangulares; aba de baixo colada nas laterais)',
                   {'C': C, 'L': L, 'A': A, 'envelope_LxA': '%gx%g' % (W, H)}, t,
                   'Papel offset/colorplus/perolado 120 a 250 g (vegetal 90 g: fechar com lacre ou adesivo)', {'ponta': ponta},
                   ['Vincar as 4 linhas azuis (papel acima de 120 g: vincar com regua e espatula).',
                    'Dobrar as 2 abas laterais (triangulos da esquerda e da direita) para tras.',
                    'Passar cola nas faixas verdes das abas laterais e dobrar a aba de baixo (triangulo) por cima. Prensar 1 min.',
                    'Colocar o cartao (%g x %g mm) e fechar com a aba de cima: cola, fita dupla face, adesivo, lacre de cera ou fita/barbante.' % (C, A)])
    pc = Piece('envelope', 'Envelope', 'Envelope')
    # (banca r1, corte) cantos da Frente em CHANFRO 45 graus de e x e (degrau de 1 x 1 mm nao sai em faca de aco)
    pc.add('F', 'Frente (endereco)', 'Front (address)', 'face', [(e, 0), (W - e, 0), (W, e), (W, H - e), (W - e, H), (e, H), (0, H - e), (0, e)])
    pc.panels['F'].label_dy = R(-0.32 * H)
    for k, x0, sg in (('LE', 0.0, -1), ('LD', W, 1)):
        pts = fillet([(x0, e), (R(x0 + sg * ws), R(H / 2)), (x0, H - e)], {1: rp_s})
        if sg > 0: pts = pts[::-1]
        pc.add(k, 'Aba lateral', 'Side flap', 'flap', pts, 'F', [(x0, e), (x0, H - e)], 180)
    bot = fillet([(e, 0), (R(W / 2), -hb), (W - e, 0)], {1: rp_b})
    pc.add('AB', 'Aba de baixo (colada)', 'Bottom flap (glued)', 'flap', bot, 'F', [(e, 0), (W - e, 0)], 180)
    top = fillet([(e, H), (W - e, H), (R(W / 2), R(H + ht))], {2: rp_t}, n=24)
    pc.add('AT', 'Aba de fechar', 'Closing flap', 'flap', top, 'F', [(e, H), (W - e, H)], 180)
    fold = {'LE': lambda g: affinity.scale(g, -1, 1, origin=(0, 0)), 'LD': lambda g: affinity.scale(g, -1, 1, origin=(W, 0)),
            'AB': lambda g: affinity.scale(g, 1, -1, origin=(0, 0)), 'AT': lambda g: affinity.scale(g, 1, -1, origin=(0, H))}
    fechado = {k: fold[k](pc.panels[k].poly) for k in fold}
    costas = unary_union(list(fechado.values()))
    cantos = unary_union([Polygon(rect(cx - 6, cy - 6, cx + 6, cy + 6)) for cx in (0, W) for cy in (0, H)])   # furinho de canto (alivio 1 mm) normal em envelope losango
    alvo = Polygon(rect(0, 0, W, H)).difference(cantos)
    cob = costas.intersection(alvo).area / alvo.area
    sem_tampa = unary_union([fechado[k] for k in ('LE', 'LD', 'AB')])
    # o bolso (laterais + baixo) tem que fechar a parte de baixo: a linha de cobertura mais baixa fica acima de 0,45 H
    alvo_b = Polygon(rect(0, 0, W, 0.45 * H)).difference(cantos)
    bolso = sem_tampa.intersection(alvo_b).area / alvo_b.area
    for k in ('LE', 'LD'):
        # (banca r1, vinco) cola chega perto do canto: 2 mm da borda da lateral e 2 mm da borda/vinco da aba de baixo
        g = fechado[k].buffer(-2.0, join_style=2).intersection(fechado['AB'].buffer(-2.0, join_style=2))
        assert not g.is_empty, 'sem area de cola entre aba lateral e aba de baixo'
        if g.geom_type != 'Polygon': g = max(g.geoms, key=lambda q: q.area)
        gp = fold[k](g)
        pts = [(R(x), R(y)) for x, y in gp.exterior.coords[:-1]]
        pc.glue.append({'panel': k, 'target': 'AB', 'poly': pts, 'lado': 'frente', 'nota': 'cola no lado impresso da aba lateral; a aba de baixo gruda por cima'})
        pc.no_art.append({'poly': pts, 'motivo': 'cola', 'tipo': 'proibido'})
        pc.checks.append(('area de cola %s >= max(80; 1,2%% de W x H) mm2' % k, min(R(g.area), amin), amin, 0.01))
    sob = fold['AB'](fechado['AT'].intersection(fechado['AB']))
    for gg in getattr(sob, 'geoms', [sob]):
        if not gg.is_empty and gg.area > 1:
            pc.no_art.append({'poly': [(R(x), R(y)) for x, y in gg.exterior.coords[:-1]], 'motivo': 'sob a aba de fechar (so cor, sem verniz)', 'tipo': 'evitar_texto'})
    pc.art.append({'panel': 'F', 'up3d': (0, 1, 0), 'principal': True, 'nota': 'frente do envelope (nome/endereco/logo); a cor de fundo da frente da a volta 3 mm nas dobras laterais (sangria sobre as abas laterais)'})
    pc.art.append({'panel': 'AT', 'up3d': (0, 1, 0), 'nota': 'aba de fechar (costas): monograma/selo perto da ponta; lacre na ponta. Costas vistas virando o envelope pelo eixo vertical: arte girada 180 graus na faca, sem espelhar'})
    pc.art.append({'panel': 'AB', 'up3d': (0, 1, 0), 'nota': 'costas do envelope (remetente, no V visivel). Arte girada 180 graus na faca, sem espelhar'})
    pc.so_cor += ['LE', 'LD']
    pc.box = {'bbox': (0, W, 0, H, 0, 0), 'faces': ['z0']}
    # (banca r1, vinco) sobreposicao REAL no eixo do envelope (pontas arredondadas descontadas)
    eixo = Polygon(rect(W / 2 - 0.5, -1, W / 2 + 0.5, H + 1))
    topo_ab = fechado['AB'].intersection(eixo).bounds[3]; pe_at = fechado['AT'].intersection(eixo).bounds[1]
    sobre = R(topo_ab - pe_at)
    # (banca r1, arte) faixa de contato da ponta da aba de fechar (cola/fita/lacre): proibido (sem verniz)
    ponta_at = fechado['AT'].intersection(Polygon(rect(-1, pe_at - 1, W + 1, pe_at + 18))).intersection(fechado['AB'])
    if not ponta_at.is_empty and ponta_at.area > 1:
        gg = fold['AB'](ponta_at)
        if gg.geom_type != 'Polygon': gg = max(gg.geoms, key=lambda q: q.area)
        # (banca r2, arte) o pouso sai da zona evitar_texto (proibido prevalece; zonas sem sobreposicao)
        for z in pc.no_art:
            if z.get('motivo', '').startswith('sob a aba de fechar'):
                dz = Polygon(z['poly']).difference(gg.buffer(0.01))
                if dz.geom_type != 'Polygon': dz = max(dz.geoms, key=lambda q: q.area)
                z['poly'] = [(R(x), R(y)) for x, y in dz.exterior.coords[:-1]]
        pc.no_art.append({'poly': [(R(x), R(y)) for x, y in gg.exterior.coords[:-1]], 'motivo': 'pouso da ponta da aba de fechar (cola/fita/lacre): sem verniz/laminacao', 'tipo': 'proibido'})
    # quina do cartao (encostado no fundo do bolso) atras das abas
    qx = R((4 + L) / 2 + 0.3); quinas = [(qx, 0.6), (W - qx, 0.6)]
    from shapely.geometry import Point
    pc.checks.append(('quinas de baixo do cartao cobertas pelas abas (fora do furinho)', all(costas.contains(Point(p)) for p in quinas), True, 0))
    pc.checks += [('envelope = cartao + 4 mm + espessura (largura)', W, C + 4 + L, 0.01), ('envelope = cartao + 4 + espessura (altura)', H, A + 4 + L, 0.01),
                  ('costas fechadas cobrem 100% fora dos furinhos de canto (6 x 6 mm)', R(cob), 1.0, 0.0005),
                  ('bolso (laterais + baixo) fecha a parte de baixo ate 45% da altura (fora dos furinhos de canto)', R(bolso), 1.0, 0.002),
                  ('cobertura dos cantos: ws x hb >= W x H / 4', (ws - L) * (hb - L) >= W * H / 4, True, 0),
                  ('cobertura dos cantos: ws x ht >= W x H / 4', (ws - L) * (ht - L) >= W * H / 4, True, 0),
                  ('abas laterais nao se cruzam no meio (vao >= 1 mm)', W - 2 * ws + 2 * L >= 1, True, 0)]
    assert sobre - 2 * L >= 0.15 * H, 'aba de fechar curta'
    pc.checks.append(('aba de fechar passa >= 15% de H sobre a de baixo (real, mm)', sobre - 2 * L >= 0.15 * H, True, 0))
    st.params['sobreposicao_fecho_mm'] = sobre
    # (banca r1, vinco) cotas pelo contorno REAL (pontas arredondadas)
    bx0, by0, bx1, by1 = pc.bounds()
    pc.cotas_h = [(bx0, 0, '%.1f' % -bx0), (0, W, '%g' % W), (W, bx1, '%.1f' % (bx1 - W))]
    pc.cotas_v = [(by0, 0, '%.1f' % -by0), (0, H, '%g' % H), (H, by1, '%.1f' % (by1 - H))]
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
