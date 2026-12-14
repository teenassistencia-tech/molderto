# -*- coding: utf-8 -*-
"""E0125 - Cinta para meias com cabecalho de pendurar (sock wrap / sock band with hang header). Cartao.
Tubo aberto colado (luva) que abraca o maco de meias dobradas no ALTO do maco; a Frente sobe acima do tubo
como cabecalho com furo de pendurar (euro ou redondo) para gancho de gondola. Cabecalho duplo: a 2a camada
dobra 180 graus para tras e e colada (furo nas 2 camadas, espelhado no vinco); simples: 1 camada.
Uso tambem para: cuecas/calcinhas dobradas, faixas de cabelo, luvas, gravatas, panos de prato, meia-calca.
C = largura do maco de meias dobradas, L = espessura do maco, A = altura da cinta (faixa do tubo).
Uso: python E0125_cinta_meias_pendurar.py C L A [t] [--var furo=euro|redondo] [--var cabecalho=duplo|simples]
Base: tubo e aba de cola da E0013 (luva) + furo da E0083/E0014; geometria propria (sem DEPS de outra estrutura)."""
import math
from shapely.geometry import Polygon, Point, box as sbox
from shapely.ops import unary_union
from molderto import Structure, Piece, R, rect, fillet, cli
from molderto_pecas import cola_recuada

CODE, SLUG = 'E0125', 'cinta_meias_pendurar'
SIZES = [(70, 12, 40), (95, 15, 50), (110, 30, 60)]


def furo_shape(cx, cy, tipo, W):
    if tipo == 'redondo':
        g = Point(cx, cy).buffer(4.0, 32)      # O 8 mm (banca vinco: gancho de gondola 4-6 mm)
    else:   # euro (sombrero): fenda 6 com bossa central O 12 para cima (mesmo desenho da E0083/E0014)
        w = 30.0 if W >= 100 else 25.0
        g = unary_union([sbox(cx - w / 2 + 3, cy - 3, cx + w / 2 - 3, cy + 3), Point(cx - w / 2 + 3, cy).buffer(3, 16),
                         Point(cx + w / 2 - 3, cy).buffer(3, 16), Point(cx, cy + 3).buffer(6, 24)]).buffer(1.0).buffer(-1.0)
    g = g.simplify(0.02)
    return [(R(x), R(y)) for x, y in g.exterior.coords[:-1]]


def build(C, L, A, t=0.4, furo='euro', cabecalho='duplo'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert furo in ('euro', 'redondo') and cabecalho in ('duplo', 'simples')
    assert 50 <= C <= 200, 'largura do maco C de 50 a 200 mm'
    assert 5 <= L <= 60, 'espessura do maco L de 5 a 60 mm'
    assert 30 <= A <= 120, 'altura da cinta A de 30 a 120 mm'
    assert 0.25 <= t <= 0.6, 'cartao 0,25 a 0,6 mm (250 a 350 g)'
    if furo == 'euro': assert C >= 60, 'furo euro pede C >= 60 mm (fenda 25 + cartao dos lados)'
    folga, folgaL = -1.0, 0.0             # (banca vinco) meia comprime: vao C-1 x L (justo; segura o maco pendurado)
    Wf = R(C + folga + t)                 # Frente / Verso (largura do vao + t da aba de cola)
    Hs = R(L + folgaL + t)                # Lados
    G = R(max(8.0, min(15.0, Hs - t - 2.0)))
    duplo = cabecalho == 'duplo'
    top_ext = 9.0 if furo == 'euro' else 4.0      # quanto o furo sobe acima do centro
    bot_ext = 4.0 if furo == 'euro' else 4.0      # quanto desce (fenda 3 + R1)
    ponte = 10.0                                  # cartao entre o furo e a dobra/borda de cima (aguenta o peso)
    Hh = 45.0 if furo == 'euro' else 38.0         # altura do cabecalho acima do tubo
    if not duplo: Hh -= 3.0
    yT = R(A)                                     # topo do tubo (topo do maco)
    yF = R(A + Hh)                                # dobra (duplo) ou borda de cima (simples)
    ins = 2.0                                     # cabecalho recuado 2 mm dos 2 lados (canto concavo R2, sem trinca no fim do vinco; furo no centro da Frente)
    xh0, xh1 = ins, R(Wf - ins)
    st = Structure(CODE, SLUG, 'Cinta para meias com cabeçalho de pendurar', 'Sock wrap with hang header', 'Formatos especiais',
                   'sock wrap / sock band (luva aberta colada + cabecalho com furo de pendurar)',
                   {'C': C, 'L': L, 'A': A}, t,
                   'Cartao 250 a 350 g (supremo, duplex, kraft ou couche fosco); kit de 3 pares ou mais (L >= 25): 350 g com cabecalho duplo',
                   {'furo': furo, 'cabecalho': cabecalho},
                   ['Cortar (fibra do cartao no sentido da altura: o cabecalho nao enverga com o peso).',
                    'Vincar as linhas azuis (4 do tubo%s).' % (' + 1 do cabecalho' if duplo else '')] +
                   (['Cabecalho duplo: pre-dobrar o vinco de 180 graus com a regua, dobrar a 2a camada para TRAS e colar em U (dos lados e abaixo do furo, no verso sem impressao); conferir que os 2 furos coincidem.'] if duplo else []) +
                   ['Passar cola no lado impresso da aba de cola e fechar o tubo: a aba gruda por dentro do Lado (emenda).',
                    'Dobrar as meias no tamanho final (C x L medido com o maco levemente apertado) e vestir a cinta por baixo ate o TOPO do maco encostar no alto do tubo (o cabecalho fica todo acima das meias).',
                    'O vao e justo (C-1 x L): a meia comprime e fica presa. Kit de 3 pares ou mais (L >= 25) ou meia lisa/escorregadia: OBRIGATORIO 1 ponto de cola quente ou fita dupla face pequena entre o Verso do tubo e o maco.',
                    'Pendurar no gancho de gondola pelo furo; a Frente da cinta fica virada para o cliente.'])
    pc = Piece('cinta', 'Cinta para meias', 'Sock wrap')
    x = [0.0, Wf, R(Wf + Hs), R(2 * Wf + Hs), R(2 * Wf + 2 * Hs - t)]
    # Frente = faixa do tubo + cabecalho (mesmo plano, sem vinco); canto concavo R2 no encontro com o topo do Lado
    rc = 3.0
    band = sbox(0, 0, Wf, yT)
    if duplo:
        hd = Polygon(rect(xh0, yT, xh1, yF))
    else:
        hd = Polygon(fillet(rect(xh0, yT, xh1, yF), {2: rc, 3: rc}))
    Fp = unary_union([band, hd])
    # arco concavo R2 em (xh1, yT): preenche o canto (centro (Wf, yT + ins))
    canto = sbox(xh1, yT, Wf, yT + ins).difference(Point(Wf, yT + ins).buffer(ins, 64))
    canto0 = sbox(0, yT, xh0, yT + ins).difference(Point(0, yT + ins).buffer(ins, 64))
    Fp = unary_union([Fp, canto, canto0]).buffer(0.001, join_style=2).buffer(-0.001, join_style=2).simplify(0.01)
    F = [(R(a), R(b)) for a, b in Fp.exterior.coords[:-1]]
    pc.add('F', 'Frente + cabeçalho', 'Front + header', 'face', F, cover=rect(0, 0, Wf, yT))
    pc.add('S1', 'Lado', 'Side', 'face', rect(x[1], 0, x[2], yT), 'F', [(x[1], 0), (x[1], yT)], 90)
    pc.add('V', 'Verso', 'Back', 'face', rect(x[2], 0, x[3], yT), 'S1', [(x[2], 0), (x[2], yT)], 90)
    pc.add('S2', 'Lado (emenda)', 'Side (seam)', 'face', rect(x[3], 0, x[4], yT), 'V', [(x[3], 0), (x[3], yT)], 90)
    ch = R(min(4.0, G * 0.3, yT * 0.1))
    gp = [(0, 1.0), (-G, 1.0 + ch), (-G, yT - 1.0 - ch), (0, yT - 1.0)]
    pc.add('COLA', 'Aba de cola', 'Glue flap', 'glue', gp, 'F', [(0, 1.0), (0, yT - 1.0)], 90)
    gc = cola_recuada(gp, [(0, 1.0), (0, yT - 1.0)])
    pc.glue.append({'panel': 'COLA', 'target': 'S2', 'poly': gc, 'lado': 'frente', 'nota': 'cola no lado impresso da aba (sem tinta/verniz na aba); gruda por dentro do Lado (emenda)'})
    pc.no_art.append({'poly': gc, 'motivo': 'cola', 'tipo': 'proibido'})
    # furo de pendurar
    cx = R(Wf / 2.0)
    yc = R(yF - ponte - top_ext)
    h1 = furo_shape(cx, yc, furo, xh1)
    holes = [(h1, 'furo de pendurar (frente)')]
    Hb = 0.0
    if duplo:
        Hb = R(Hh - 1.0)                          # 2a camada termina 1 mm acima do topo do tubo (nao encosta nas meias / no topo do Lado)
        HBp = fillet(rect(xh0, yF, xh1, R(yF + Hb)), {2: rc, 3: rc})
        pc.add('HB', 'Cabeçalho (2ª camada, atrás)', 'Header (2nd layer, back)', 'reforco', HBp, 'F', [(xh0, yF), (xh1, yF)], 180)
        esp = 0.25                                # (banca vinco) furo da 2a camada +0,5 mm longe da dobra (o raio da dobra de 180 graus consome ~t)
        h2 = [(a, R(2 * (yF + esp) - b)) for a, b in h1]
        holes.append((h2, 'furo de pendurar (2a camada)'))
        yb2 = max(b for a, b in h2)               # borda do furo espelhado mais longe da dobra
        g0, g1 = R(yb2 + 3.0), R(yF + Hb - 3.0)
        assert g1 - g0 >= 8.0, 'faixa de cola do cabecalho curta'
        hb_ = Polygon(h2).buffer(3.0).bounds      # (banca vinco) cola em U: dos lados e abaixo do furo (o gancho nao entra entre as camadas)
        gU = sbox(xh0 + 3.0, yF + 3.0, xh1 - 3.0, g1).difference(sbox(hb_[0], yF - 1.0, hb_[2], hb_[3]))
        gl = [(R(a), R(b)) for a, b in gU.simplify(0.01).exterior.coords[:-1]]
        pc.glue.append({'panel': 'HB', 'target': 'F', 'poly': gl, 'lado': 'verso',
                        'nota': 'cola em U no VERSO (sem impressao) da 2a camada: dos lados e abaixo do furo, 3 mm de folga do furo e das bordas; gruda no verso do cabecalho da Frente'})
        pc.checks.append(('cola dos lados do furo >= 5 mm', R(min(hb_[0] - xh0 - 3.0, xh1 - 3.0 - hb_[2])), max(5.0, R(min(hb_[0] - xh0 - 3.0, xh1 - 3.0 - hb_[2]))), 0.01))
        pc.checks.append(('faixa de cola do cabecalho >= 8 mm', R(g1 - g0), max(8.0, R(g1 - g0)), 0.01))
        pc.checks.append(('furo das 2 camadas coincide (espelho no vinco)', Polygon(h1).symmetric_difference(Polygon([(a, 2 * (yF + esp) - b) for a, b in h2])).area, 0.0, 0.01))
        pc.checks.append(('2a camada 1 mm mais curta que o cabecalho', R(Hh - Hb), 1.0, 0.01))
    for h, nm in holes:
        pc.extra_cuts.append({'pts': h, 'closed': True, 'nome': nm})
        pc.no_art.append({'poly': [(R(a), R(b)) for a, b in Polygon(h).buffer(3.0).exterior.coords[:-1]], 'motivo': 'furo de pendurar (+3 mm): sem logo/texto', 'tipo': 'proibido'})
    # arte
    yhb = min(b for a, b in h1)                   # base do furo
    alogo = rect(3.5, 3.5, R(Wf - 3.5), R(yT - 3.5))
    pc.art.append({'panel': 'F', 'up3d': (0, 1, 0), 'principal': True, 'area_logo': alogo,
                   'nota': 'FRENTE: faixa do tubo (area_logo) e cabecalho: logo secundaria/marca ACIMA ou ao lado do furo, preco abaixo; ' + 'faixa do tubo (logo / nome / tamanho do calcado, de pe) + CABECALHO acima (marca, preco; furo no meio, %g mm de cartao abaixo do furo); a arte da faixa e do cabecalho e continua (mesmo plano, sem vinco)' % R(yhb - yT)})
    pc.art.append({'panel': 'S1', 'up3d': (0, 1, 0), 'nota': 'lado estreito: cor/texto curto de pe'})
    ean = rect(R(Wf - 3.5 - 40.0), 3.5, R(Wf - 3.5), 27.0)   # (banca arte) EAN-13 80% com zona de silencio, canto inferior do Verso longe da emenda
    pc.art.append({'panel': 'V', 'up3d': (0, 1, 0), 'area_etiqueta': [(R(a + x[2]), R(b)) for a, b in ean],
                   'nota': 'VERSO do tubo: composicao (% algodao), tamanho, fabricante; EAN-13 na area_etiqueta (campo do codigo de barras, 40 x 23,5 mm; EAN-13 a 80%, canto de baixo); de pe com a Frente'})
    pc.art.append({'panel': 'S2', 'up3d': (0, 1, 0), 'nota': 'lado da emenda (a aba de cola fica por dentro): cor/texto curto de pe'})
    if not duplo:
        st.params['costas_cabecalho'] = 'cabecalho simples: as costas do cabecalho sao o verso do cartao (sem impressao em impressao so de frente); vistas por tras na gondola. Para arte nas costas: impressao frente e verso ou cabecalho=duplo'
    if duplo:
        pc.art.append({'panel': 'HB', 'up3d': (0, 1, 0), 'nota': 'COSTAS do cabecalho (2a camada, vista por tras na gondola): preco, QR, site; de pe (furo em cima); sem texto a 3 mm do furo'})
    # montagem 3D: tubo em pe (eixo y), cabecalho acima; faces exigidas so no tubo
    pc.box = {'bbox': (0, Wf, 0, yF, -Hs, 0), 'bbox_cobertura': (0, Wf, 0, yT, -Hs, 0), 'faces': ['x0', 'x1', 'z0', 'z1']}
    hF = pc.panels['F'].poly.bounds
    pc.checks += [('vao na largura = C - 1 (meia comprime; +t da aba de cola)', Wf - t, C + folga, 0.01),
                  ('area EAN 40x24 cabe no Verso', R(Wf - 7.0), max(40.0, R(Wf - 7.0)), 0.01),
                  ('vao na espessura = L', Hs - t, L + folgaL, 0.01),
                  ('altura do tubo = A', yT, A, 0.01),
                  ('altura total (tubo + cabecalho) = A + %g' % Hh, R(hF[3] - hF[1]), R(A + Hh), 0.01),
                  ('ponte entre o furo e a %s >= 10 mm' % ('dobra' if duplo else 'borda'), R(yF - max(b for a, b in h1)), max(10.0, R(yF - max(b for a, b in h1))), 0.05),
                  ('cartao abaixo do furo (ate o topo do tubo) >= 15 mm', R(yhb - yT), max(15.0, R(yhb - yT)), 0.01),
                  ('cartao dos lados do furo >= 15 mm', R(min(a for a, b in h1) - xh0), max(15.0, R(min(a for a, b in h1) - xh0)), 0.01),
                  ('furo no centro da Frente', cx, R(Wf / 2.0), 0.01),
                  ('planificado = G + 2Wf + 2Hs - t', x[4] + G, G + 2 * Wf + 2 * Hs - t, 0.01)]
    st.params['cabecalho_mm'] = Hh
    st.params['furo'] = {'tipo': furo, 'centro': (cx, yc), 'ponte_mm': ponte}
    st.params['ficha_faca'] = ('tubo %g x %g (vao %g x %g) altura %g; cabecalho %g mm %s, recuado 2 mm dos 2 lados com canto concavo R2 (arco tangente ao topo do tubo)%s; furo %s centrado no cabecalho; aba de cola %g mm recuada 1 mm' %
                               (Wf, Hs, C + folga, L + folgaL, A, Hh, 'duplo (2a camada %g mm, vinco 180 graus)' % Hb if duplo else 'simples (cantos R3)', '; vinco de 180 graus do cabecalho: canal largo ou vinco duplo 0,6 mm, pre-dobrar' if duplo else '', 'euro (vazador euro pronto ou R1,5 na juncao fenda/bossa)' if furo == 'euro' else 'redondo O 8', G))
    pc.cotas_h = [(-G, 0, '%g' % G), (0, x[1], '%g' % Wf), (x[1], x[2], '%g' % Hs), (x[2], x[3], '%g' % Wf), (x[3], x[4], '%g' % (Hs - t))]
    pc.cotas_v = [(0, yT, '%g' % A), (yT, yF, '%g' % Hh)] + ([(yF, R(yF + Hb), '%g' % Hb)] if duplo else [])
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
