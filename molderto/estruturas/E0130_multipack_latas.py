# -*- coding: utf-8 -*-
"""E0130 - Caixa multipack para latas (embalagem fechada de 6 latas com furos de dedo no topo; 4, 8 ou 12 latas sem furo). Cartao 350 a 450 g.
Peca unica: tubo deitado (Fundo | Frente | Topo | Verso) colado por dentro do Verso; as 2 pontas fecham com abas de po (Topo e Fundo),
aba do Verso e aba da Frente por cima, coladas. Enche pela ponta. Furos de dedo em cima dos vaos entre 4 latas (polegar num, dedos no outro).
C x L x A = espaco interno: C = colunas x diametro, L = fileiras x diametro, A = altura da lata. Folga: +1 a +2 mm em C e L, +1 em A.
Uso: python E0130_multipack_latas.py C L A [t] [--var alca=dedos|nao]"""
import math
from molderto import Structure, Piece, R, rect, circle, fillet, cli
from molderto_pecas import cola_recuada

CODE, SLUG = 'E0130', 'multipack_latas'
SIZES = [(176, 118, 124), (200, 134, 124), (200, 134, 159, 0.6)]      # 6 latas 269 ml, 6 latas 350 ml, 6 latoes 473 ml


def _grade(C, L):
    """colunas x fileiras de latas (todas do mesmo diametro) que preenchem C x L com ate 3 mm de folga por medida"""
    m = None
    for f in range(1, 5):
        for c in range(f, 7):
            D = min(C / c, L / f)
            if D < 48 or D > 90: continue
            s = (C - c * D) + (L - f * D)
            if max(C - c * D, L - f * D) <= 3.0 and (m is None or s < m[3] - 0.01): m = (c, f, D, s)
    return m


def build(C, L, A, t=0.5, alca='dedos'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert alca in ('dedos', 'nao'), 'alca = dedos ou nao'
    assert 98 <= C <= 420, 'comprimento C de 98 a 420 mm'
    assert 50 <= L <= 280 and L <= C + 0.01, 'largura L de 50 a 280 mm e nunca maior que C'
    assert 80 <= A <= 260, 'altura A de 80 a 260 mm'
    assert 0.4 <= t <= 0.8, 'cartao de 0,4 a 0,8 mm (350 a 500 g)'
    g = _grade(C, L)
    assert g, 'C e L nao fecham uma grade de latas: C = colunas x diametro, L = fileiras x diametro (+1 a 2 mm)'
    nc, nf, D = g[0], g[1], R(g[2])
    n = nc * nf
    peso = round(n * math.pi / 4 * D * D * A * 0.9e-6, 1)
    if alca == 'dedos':
        assert nc == 3 and nf == 2, 'furos de dedo so para 6 latas (3 x 2): os furos ficam nos 2 vaos entre 4 latas; para %d use alca=nao' % n
        assert peso <= 3.2, 'peso estimado %.1f kg: furos de dedo so ate 3,2 kg; use alca=nao' % peso
        assert peso <= 2.5 or t >= 0.6, 'acima de 2,5 kg os furos de dedo pedem cartao de 0,6 mm (450 g) ou mais'
    assert peso <= 6.5, 'peso estimado %.1f kg: usar papelao ondulado' % peso
    assert peso <= 4.0 or t >= 0.6, 'acima de 4 kg usar cartao de 0,6 mm (450 g) ou mais'
    Hy = R(A + t); Wz = R(L + t)
    XF0, XF1 = 0.0, R(C + 5 * t)                      # Frente (aba de fora)
    XV0, XV1 = R(t), R(C + 4 * t)                     # Verso (aba do meio)
    XT0, XT1 = R(2 * t), R(C + 3 * t)                 # Topo e Fundo (abas de po, camada de dentro)
    G = 20.0 if L >= 70 else 16.0
    yB = R(-Wz); yT = Hy; yV = R(Hy + Wz); yE = R(yV + A)        # Verso 1 t mais curto (borda livre por fora da aba de cola)
    st = Structure(CODE, SLUG, 'Caixa multipack para latas' + (' (6 latas, furos de dedo)' if alca == 'dedos' else ''),
                   'Can multipack carton' + (' (6-pack, finger holes)' if alca == 'dedos' else ''), 'Alimentos',
                   'multipack de bebida fechado, carga pela ponta (end-load beverage carton): tubo colado + pontas coladas (seal end)',
                   {'C': C, 'L': L, 'A': A}, t, 'Cartao kraft ou triplex para bebida %s (gelada: cartao resistente a umidade)' % ('400 g' if t < 0.6 else '450 g ou mais'), {'alca': alca},
                   ['Cortar e vincar (fibra do cartao no sentido da altura A, que e o sentido da carga).',
                    'Pre-dobrar os 4 vincos do tubo e abrir. Dobrar o Fundo a 180 graus sobre a Frente, passar cola na aba comprida, dobrar o Verso a 180 graus por cima e prensar plano 1 minuto.',
                    'Abrir o tubo com o Topo para cima e fechar a ponta esquerda: dobrar as 2 abas de po (Topo e Fundo), passar cola nas faixas verdes, dobrar a aba do Verso, passar cola nela e fechar com a aba da Frente. Apertar 30 s com a mao apoiada por dentro, pela ponta aberta.',
                    'Entrar com as %d latas em pe pela ponta direita (%d colunas x %d fileiras).' % (n, nc, nf),
                    'Fechar a ponta direita do mesmo jeito (as latas servem de apoio para apertar).'] +
                   (['Carregar com o polegar num furo e 1 ou 2 dedos no outro, segurando a faixa entre eles. Nao carregar pelos furos se o cartao estiver molhado.'] if alca == 'dedos' else ['Carregar com as 2 maos por baixo.']))
    pc = Piece('caixa', 'Multipack', 'Multipack')
    pc.add('F', 'Frente', 'Front', 'face', rect(XF0, 0, XF1, Hy))
    pc.add('B', 'Fundo', 'Bottom', 'face', rect(XT0, yB, XT1, 0), 'F', [(XT0, 0), (XT1, 0)], 90)
    pc.add('T', 'Topo', 'Top', 'face', rect(XT0, yT, XT1, yV), 'F', [(XT0, yT), (XT1, yT)], 90)
    pc.add('V', 'Verso', 'Back', 'face', rect(XV0, yV, XV1, yE), 'T', [(XT0, yV), (XT1, yV)], 90)
    ga, gb = R(XT0 + 2.0), R(XT1 - 2.0)
    pg = [(ga, yB), (ga + 6.0, R(yB - G)), (gb - 6.0, R(yB - G)), (gb, yB)]
    pc.add('COLA', 'Aba de cola', 'Glue flap', 'glue', pg, 'B', [(ga, yB), (gb, yB)], 90)
    gc = cola_recuada(pg, [(ga, yB), (gb, yB)], 2.0)
    pc.glue.append({'panel': 'COLA', 'target': 'V', 'poly': gc, 'lado': 'frente', 'nota': 'cola no lado impresso da aba (sem tinta/verniz); gruda por dentro do pe do Verso'})
    pc.no_art.append({'poly': gc, 'motivo': 'cola', 'tipo': 'proibido'})
    # ---- pontas
    ov = R(min(12.0, 0.18 * L))
    Lo = R(Wz / 2 + ov); Li = R(Wz / 2 + ov)          # as 2 abas passam do meio: sobreposicao 2 x ov
    Dd = R(min(A / 2 - 3.0, 45.0))
    pc.so_cor_info = {}
    for s, xf, xv, xt, sf, nm, en in ((-1, XF0, XV0, XT0, 'E', 'esquerda', 'left'), (1, XF1, XV1, XT1, 'D', 'direita', 'right')):
        X = lambda x, d: R(x + s * d)
        pf = fillet([(xf, 0), (X(xf, Lo), 0), (X(xf, Lo), Hy), (xf, Hy)], {1: 2.0, 2: 2.0})
        pc.add('AF' + sf, 'Ponta %s (aba de fora)' % nm, 'Outer %s end flap' % en, 'face', pf, 'F', [(xf, 0), (xf, Hy)], 90, cover=rect(min(xf, X(xf, Lo)), 0, max(xf, X(xf, Lo)), Hy))
        v0, v1 = R(yV + 1.0), R(yE - 1.0)
        pv = fillet([(xv, v0), (X(xv, Li), v0), (X(xv, Li), v1), (xv, v1)], {1: 2.0, 2: 2.0})
        pc.add('AV' + sf, 'Aba do meio %s' % ('esq.' if s < 0 else 'dir.'), 'Inner %s end flap' % en, 'flap', pv, 'V', [(xv, v0), (xv, v1)], 90, cover=rect(min(xv, X(xv, Li)), yV, max(xv, X(xv, Li)), yE))
        vis = R(Wz - Lo)                              # parte da aba do meio que fica a vista
        gv = rect(min(X(xv, vis + 4.0), X(xv, Li - 3.0)), v0 + 4.0, max(X(xv, vis + 4.0), X(xv, Li - 3.0)), v1 - 4.0)
        pc.glue.append({'panel': 'AV' + sf, 'target': 'AF' + sf, 'poly': gv, 'lado': 'frente', 'nota': 'cola no lado impresso da aba do Verso (faixa coberta); a aba da Frente gruda por cima'})
        pc.no_art.append({'poly': gv, 'motivo': 'cola', 'tipo': 'proibido'})
        for k, y0, y1, pt, e2, frente_em in (('T', yT, yV, 'de cima', 'top', yT), ('B', yB, 0.0, 'de baixo', 'bottom', 0.0)):
            a, b = R(y0 + 3.0), R(y1 - 3.0); c = 8.0
            pd = fillet([(xt, a), (X(xt, Dd - c), a), (X(xt, Dd), a + c), (X(xt, Dd), b - c), (X(xt, Dd - c), b), (xt, b)], {1: 2.0, 2: 2.0, 3: 2.0, 4: 2.0})
            pid = 'P' + k + sf
            pc.add(pid, 'Aba de po %s' % pt, 'Dust flap (%s)' % e2, 'dust', pd, k, [(xt, a), (xt, b)], 90)
            pc.no_art.append({'poly': pd, 'motivo': 'aba escondida (por dentro da ponta)', 'tipo': 'escondido_aceita_sangria'})
            # cola: metade do lado do Verso gruda na aba do meio; faixa do lado da Frente gruda na aba de fora
            sy = 1 if k == 'T' else -1                # sentido que se afasta da Frente
            u = lambda d: R(frente_em + sy * d)
            for al, d0, d1, qn in (('AF', 5.0, Wz - Li - 3.0, 'aba da Frente'), ('AV', Wz - Li + 3.0, Wz - 5.0, 'aba do Verso')):
                lo_, hi_ = min(u(d0), u(d1)), max(u(d0), u(d1))
                gp = rect(min(X(xt, 4.0), X(xt, Dd - c - 1.0)), lo_, max(X(xt, 4.0), X(xt, Dd - c - 1.0)), hi_)
                pc.glue.append({'panel': pid, 'target': al + sf, 'poly': gp, 'lado': 'frente', 'nota': 'cola no lado impresso da aba de po; gruda por dentro da %s' % qn})
                pc.no_art.append({'poly': gp, 'motivo': 'cola', 'tipo': 'proibido'})
    # ---- furos de dedo
    d = 0.0; xc = R((XT0 + XT1) / 2); ycT = R((yT + yV) / 2)
    if alca == 'dedos':
        d = float(round(min(30.0, D - 31.0)))
        assert d >= 25, 'lata fina demais para os furos de dedo (furo %g < 25 mm)' % d
        for sx, nome in ((-1, 'esquerdo'), (1, 'direito')):
            h = circle(xc + sx * D / 2, ycT, d / 2, 72)
            pc.extra_cuts.append({'pts': h, 'closed': True, 'nome': 'furo de dedo ' + nome})
            pc.no_art.append({'poly': h, 'motivo': 'furo de dedo', 'tipo': 'proibido', 'sangria_entra': True})
    # ---- arte
    pc.panels['F'].label_dy = R(0.25 * A)            # nome longe do LOGO AQUI
    al = rect(R(XF1 / 2 - 0.36 * C), R(0.2 * Hy), R(XF1 / 2 + 0.36 * C), R(0.8 * Hy))
    pc.art.append({'panel': 'F', 'up3d': (0, 1, 0), 'principal': True, 'area_logo': al, 'nota': 'FRENTE: marca, produto e quantidade'})
    pc.art.append({'panel': 'V', 'up3d': (0, 1, 0), 'nota': 'VERSO: repete a marca ou traz informacoes e codigo de barras (sai de cabeca para baixo na faca: montada fica de pe)'})
    pc.art.append({'panel': 'T', 'up3d': (0, 0, -1), 'nota': 'TOPO: de pe para quem olha a Frente' + ('; logo fora dos 2 furos de dedo' if alca == 'dedos' else '')})
    pc.art.append({'panel': 'B', 'up3d': (0, 0, 1), 'nota': 'FUNDO: so cor, lote ou informacoes legais'})
    for sf, nm, xv, s in (('E', 'ESQUERDA', XV0, -1), ('D', 'DIREITA', XV1, 1)):
        pc.art.append({'panel': 'AF' + sf, 'up3d': (0, 1, 0), 'nota': 'PONTA %s, metade da Frente (aba de fora, inteira a vista)' % nm})
        xx = R(xv + s * (Wz - Lo))
        pc.art.append({'panel': 'AV' + sf, 'up3d': (0, 1, 0), 'visivel': rect(min(xv, xx), yV + 1.0, max(xv, xx), yE - 1.0),
                       'nota': 'PONTA %s, metade do Verso (so a faixa a vista); texto inteiro numa metade so, sem atravessar a emenda' % nm})
    # plano das pontas = camada do meio (1 t): as 3 camadas ficam a no maximo 1 t dele
    pc.box = {'bbox': (XV0, XV1, 0, Hy, -Wz, 0), 'faces': ['x0', 'x1', 'y0', 'y1', 'z0', 'z1']}
    pc.checks += [('comprimento interno entre as abas de po = C', R(XT1 - XT0 - t), C, 0.01), ('largura interna = L', R(Wz - t), L, 0.01), ('altura interna = A', R(Hy - t), A, 0.01),
                  ('abas das pontas se sobrepoem 2 x %g' % ov, R(Lo + Li - Wz), R(2 * ov), 0.01),
                  ('abas de po nao se encontram (vao >= 6)', min(R(Hy - 2 * Dd), 6.0), 6.0, 0.01)]
    if alca == 'dedos':
        pc.checks += [('faixa de pegar entre os furos >= 30', min(R(D - d), 30.0), 30.0, 0.01), ('furo ate o vinco do Topo >= 25', min(R(Wz / 2 - d / 2), 25.0), 25.0, 0.01)]
    st.params.update({'latas': '%d (%d x %d)' % (n, nc, nf), 'lata_maxima_mm': 'diametro %.1f x altura %g' % (D - 0.4 - max(0.0, t - 0.6) / 2, A - 1), 'peso_estimado_kg': peso,
                      'medida_externa_mm': '%g x %g x %g' % (R(C + 6 * t), R(L + 2 * t), R(A + 2 * t)),
                      'ordem_dobra': ['T', 'V', 'B', 'COLA'] + ['PTE', 'PBE', 'PTD', 'PBD', 'AVE', 'AVD', 'AFE', 'AFD'], 'furo_dedo_mm': d})
    pc.cotas_h = [(R(-Lo), 0, '%.2f' % Lo), (0, XF1, '%.1f' % XF1), (XF1, R(XF1 + Lo), '%.2f' % Lo)]
    pc.cotas_v = [(R(yB - G), yB, '%g' % G), (yB, 0, '%.1f' % Wz), (0, yT, '%.1f' % Hy), (yT, yV, '%.1f' % Wz), (yV, yE, '%.1f' % A)]
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
