# -*- coding: utf-8 -*-
"""E0050 - Caixa para garrafa com calco de gargalo (vinho, espumante, cerveja long neck, azeite, cachaca, licor).
2 pecas: (1) corpo alto de fundo automatico (ECMA A60, mesma faca aprovada da E0005) com tampa encaixada;
(2) calco de gargalo sem cola: plataforma com furo do gargalo (4 cortes de alivio em estrela) sobre 2 pernas (frente/tras) que vao ate o fundo.
O calco entra pelo gargalo da garrafa e desce ate o ombro: a garrafa fica centrada e nao bate nas paredes.
C x L x A = medida interna da caixa (garrafa: diametro + 3 a 4 mm; altura da garrafa + 3 mm).
Uso: python E0050_caixa_garrafa.py C L A [t] [--var ombro=auto|mm] [--var gargalo=auto|mm] [--var visor=nao|retangular|redondo]"""
import math
from molderto import Structure, Piece, R, rect, circle, fillet, cli
import importlib.util, os

CODE, SLUG = 'E0050', 'caixa_garrafa'
SIZES = [(62, 62, 230), (80, 80, 305), (94, 94, 315)]   # long neck 355 ml | vinho 750 ml | espumante 750 ml


def _corpo(C, L, A, t, visor):
    spec = importlib.util.spec_from_file_location('E0005', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'E0005_fundo_automatico.py'))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m.build(C, L, A, t, visor=visor, trava='sim')


def build(C, L, A, t=0.4, ombro='auto', gargalo='auto', visor='nao'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert C >= 50 and L >= 50 and A >= 150 and L <= C, 'minimos: C 50, L 50, A 150 mm; L <= C'
    assert A <= 4.5 * C, 'caixa muito esbelta (A > 4,5 C): tomba e o corpo torce; aumente C/L'
    # ombro = altura do calco (onde o gargalo comeca); auto ~ 65% da altura (vinho 750: 200 de 305)
    # (banca vinco/corte) ombro auto = 0,74 A: a plataforma assenta onde o vidro tem o diametro do furo (vinho 750: ~225 de 305)
    H = R(float(ombro)) if ombro != 'auto' else R(0.74 * A)
    # (banca) furo auto >= 33 mm: tampinha coroa (32), capsula de vinho (30-31) e rosca passam sem forcar
    d = R(float(gargalo)) if gargalo != 'auto' else R(max(33.0, min(38.0, 0.42 * C)))
    assert 60 <= H <= A - 40, 'ombro entre 60 mm e A - 40 (o gargalo precisa de 40 mm acima do calco)'
    Wx = R(C - 1.0 - t); Wy = R(L - 1.0 - t)          # entra solto (folga 1 mm + espessura das pernas)
    assert d <= min(Wx, Wy) - 16, 'furo grande demais para a plataforma (borda < 8 mm)'
    st0 = _corpo(C, L, A, t, visor)
    st = Structure(CODE, SLUG, 'Caixa para garrafa com calço de gargalo', 'Bottle box with neck insert', 'Formatos especiais',
                   'ECMA A60 (fundo automatico) + calco de gargalo sem cola',
                   {'C': C, 'L': L, 'A': A}, t, ('Cartao duplex/triplex 350 g (garrafa ate 1,2 kg)' if A < 300 else 'Cartao triplex 400-450 g ou micro-ondulado onda E (garrafa de vinho/espumante cheia 1,3-1,8 kg)'),
                   {'ombro': '%g' % H, 'gargalo': '%g' % d, 'visor': visor},
                   st0.montagem[:4] + ['Calco: vincar as 2 pernas e dobrar para baixo (lado sem impressao para dentro).',
                                       'Passar o calco pelo gargalo da garrafa (os 4 cortes de alivio abrem para passar a boca/rolha) e descer ate o ombro.',
                                       'Descer a garrafa com o calco dentro da caixa: as 2 pernas encostam na Frente e no Verso e ficam no fundo (ou alguns mm acima, se o vidro segurar o calco antes; o calco centraliza do mesmo jeito).',
                                       'Ombro sob medida: meca na garrafa a altura onde o gargalo tem o diametro do furo (%g mm) e use --var ombro=essa altura.' % d,
                                       'Fechar o topo (abas de po, tampa e lingueta). Cartao 350 g: ate 1,2 kg; vinho/espumante cheio: 400-450 g ou micro-ondulado.',
                                       'Folha: caixa de vinho/espumante (planificado ~340 x 460 / 390 x 490 mm) pede SRA2 ou plotter de 24 pol; o calco aninha ao lado do corpo.'])
    pc = st0.pieces[0]
    pc.id, pc.pt, pc.en = 'caixa', 'Caixa', 'Box'
    st.pieces.append(pc)
    # ---------- calco de gargalo ----------
    ci = Piece('calco', 'Calco de gargalo', 'Neck insert')
    Hl = R(H - t / 2)
    ci.add('P', 'Plataforma', 'Platform', 'face', rect(0, 0, Wx, Wy))
    ci.add('PF', 'Perna frente', 'Front leg', 'leg', rect(0, -Hl, Wx, 0), 'P', [(1.0, 0), (R(Wx - 1.0), 0)], 90)
    ci.add('PV', 'Perna tras', 'Back leg', 'leg', rect(0, Wy, Wx, Wy + Hl), 'P', [(1.0, Wy), (R(Wx - 1.0), Wy)], 90)
    # so 2 pernas (frente e tras): tira estreita = aproveitamento de folha (4 pernas de ~200 mm em cruz gastariam 3x mais cartao);
    # as pernas encostam nas paredes Frente/Verso e a plataforma encosta nas laterais: nao tomba nem escorrega.
    for k in ('PF', 'PV'):
        p = ci.panels[k]
        x0, y0, x1, y1 = p.poly.bounds
        pts = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
        idx = {'PF': {0: 2.0, 1: 2.0}, 'PV': {2: 2.0, 3: 2.0}}[k]
        p.cover = p.pts
        p.pts = fillet(pts, idx)
        ci.no_art.append({'poly': p.pts, 'motivo': 'perna (escondida dentro da caixa)', 'tipo': 'escondido_aceita_sangria'})
    cx, cy = Wx / 2, Wy / 2
    hole = circle(cx, cy, d / 2, 64)
    ci.extra_cuts.append({'pts': hole, 'closed': True, 'nome': 'furo do gargalo'})
    sl = R(min(5.0, (min(Wx, Wy) - d) / 2 - 6.0))       # 8 alivios radiais (a cada 45 graus): abrem (d/2 + sl) cos 22,5 de raio
    assert sl >= 2.0, 'plataforma estreita demais para os alivios do furo'
    d_abre = R(2 * (d / 2 + sl) * math.cos(math.radians(22.5)))
    for ang in range(0, 360, 45):
        a = math.radians(ang)
        p1 = (R(cx + d / 2 * math.cos(a)), R(cy + d / 2 * math.sin(a)))
        p2 = (R(cx + (d / 2 + sl) * math.cos(a)), R(cy + (d / 2 + sl) * math.sin(a)))
        ci.extra_cuts.append({'pts': [p1, p2], 'closed': False, 'nome': 'alivio do furo'})
    ci.no_art.append({'poly': hole, 'motivo': 'furo do gargalo', 'tipo': 'proibido'})
    ci.so_cor.append('P')      # plataforma estreita em volta do furo: so cor/padrao (entra em qualquer giro)
    ci.box = {'bbox': (0, Wx, 0, Wy, -Hl, 0), 'faces': ['z1', 'y0', 'y1']}
    ci.checks += [('plataforma = C - 1 - t (entra solta)', Wx, C - 1 - t, 0.01), ('plataforma = L - 1 - t', Wy, L - 1 - t, 0.01),
                  ('perna = ombro - t/2', Hl, H - t / 2, 0.01),
                  ('borda furo-vinco >= 8 mm', min((min(Wx, Wy) - d) / 2, 8.0), 8.0, 0.01),
                  ('alivio termina >= 6 mm antes do vinco', min((min(Wx, Wy) - d) / 2 - sl, 6.0), 6.0, 0.01),
                  ('gargalo livre acima do calco >= 40 mm', min(A - H, 40.0), 40.0, 0.01),
                  ('furo abre (8 alivios: 2(d/2 + sl) cos 22,5 = %.1f mm) >= tampinha coroa 32 + 1' % d_abre, min(d_abre, 33.0), 33.0, 0.01)]
    ci.cotas_h = [(0, Wx, '%g' % Wx)]
    ci.cotas_v = [(-Hl, 0, '%g' % Hl), (0, Wy, '%g' % Wy), (Wy, Wy + Hl, '%g' % Hl)]
    st.pieces.append(ci)
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
