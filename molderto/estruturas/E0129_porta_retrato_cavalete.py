# -*- coding: utf-8 -*-
"""E0129 - Porta-retrato de cartao com cavalete (photo easel frame / cardboard picture frame). Peca unica.
Frente (moldura com janela) + Costas unidas por 1 vinco de 180 graus no lado direito, coladas em U (2 lados e pe); a foto entra por cima.
Cavalete recortado nas Costas (asa de dobradica vertical) + trava (lingueta com fenda, dobra 90 graus e prende a asa aberta).
C x A = tamanho da FOTO (C largura, A altura: em pe ou deitada), L = largura da moldura em volta da janela.
Janela = foto - 6 mm de cada lado. Tamanho da moldura: W = C - 12 + 2L ; H = A - 12 + L + base (base = L, ou L + 14 com base=larga).
O quadro deita para tras: o canto da asa fica na altura y0, a d mm das Costas -> inclinacao = atan(y0/d).
Uso: python E0129_porta_retrato_cavalete.py C L A [t] [--var janela=retangular|oval] [--var base=igual|larga] [--var cavalete=sim|nao]"""
import math
from shapely.geometry import Polygon, LineString, Point, box as sbox
from shapely import affinity
from molderto import Structure, Piece, R, rect, fillet, cli, _area_logo_auto

CODE, SLUG = 'E0129', 'porta_retrato_cavalete'
SIZES = [(100, 20, 150), (150, 20, 100), (210, 28, 297)]
OV = 6.0          # a moldura cobre 6 mm da foto de cada lado
FG = 1.0          # folga da foto na altura (pe do bolso)
FL = 2.5          # folga da foto na largura, por lado (revelacao 10x15 sai 102x152; 20x25 sai 203x254)


def _ring(g):
    return [(R(x), R(y)) for x, y in g.exterior.coords[:-1]]


def build(C, L, A, t=0.45, janela='retangular', base='igual', cavalete='sim'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert janela in ('retangular', 'oval'), 'janela = retangular ou oval'
    assert base in ('igual', 'larga'), 'base = igual ou larga'
    assert cavalete in ('sim', 'nao'), 'cavalete = sim ou nao'
    assert 70 <= C <= 305 and 80 <= A <= 305, 'foto: largura C de 70 a 305 e altura A de 80 a 305 mm'
    assert 17 <= L <= 40, 'moldura L de 17 a 40 mm'
    assert 0.3 <= t <= 0.7, 'cartao de 0,3 a 0,7 mm (250 a 500 g)'
    assert max(C, A) <= 215 or t >= 0.45, 'foto maior que 215 mm pede cartao de 0,45 mm ou mais'
    Lb = L + (14.0 if base == 'larga' else 0.0)
    W, H = R(C - 2 * OV + 2 * L), R(A - 2 * OV + L + Lb)
    cav = cavalete == 'sim'
    pb = R(Lb - OV - FG)                      # pe do bolso (a foto apoia na cola de baixo)
    ps = R(L - OV - FL)                       # lados do bolso
    st = Structure(CODE, SLUG, 'Porta-retrato de cartão' + (' com cavalete' if cav else ' (moldura para foto)'), 'Cardboard photo frame' + (' with easel back' if cav else ' (photo mount)'), 'Formatos especiais',
                   'photo easel frame: moldura com janela + costas em peca unica (vinco de 180 graus), bolso aberto em cima' + ('; cavalete de asa unica recortado nas costas com trava' if cav else ''),
                   {'C': C, 'L': L, 'A': A, 'moldura_LxA': '%gx%g' % (W, H), 'janela_LxA': '%gx%g' % (C - 2 * OV, A - 2 * OV)}, t,
                   'Cartao triplex / duplex / kraft 300 a 450 g, fibra no sentido da altura; acima de 15x21 usar 400 g ou mais',
                   {'janela': janela, 'base': base, 'cavalete': cavalete}, [])
    st.camada_vinco_reverso = True
    pc = Piece('porta_retrato', 'Porta-retrato', 'Photo frame')
    rc = 3.0
    F = fillet(rect(0, 0, W, H), {0: rc, 3: rc})
    pc.add('F', 'Frente (moldura)', 'Front (frame)', 'face', F)
    # ---------- janela
    jx0, jy0, jx1, jy1 = L, Lb, R(W - L), R(H - L)
    if janela == 'oval':
        a, b = (jx1 - jx0) / 2, (jy1 - jy0) / 2; n = int(math.pi * (a + b) / 2.0)
        J = [(R((jx0 + jx1) / 2 + a * math.cos(2 * math.pi * k / n)), R((jy0 + jy1) / 2 + b * math.sin(2 * math.pi * k / n))) for k in range(n)]
    else:
        J = []                                             # cantos R2 em arco de 8 segmentos (face nobre)
        for cx, cy, a0 in ((jx0 + 2, jy0 + 2, 180), (jx1 - 2, jy0 + 2, 270), (jx1 - 2, jy1 - 2, 0), (jx0 + 2, jy1 - 2, 90)):
            J += [(R(cx + 2 * math.cos(math.radians(a0 + 11.25 * k))), R(cy + 2 * math.sin(math.radians(a0 + 11.25 * k)))) for k in range(9)]
    pc.extra_cuts.append({'pts': J, 'closed': True, 'nome': 'janela da foto'})
    pc.no_art.append({'poly': J, 'motivo': 'janela da foto', 'tipo': 'proibido', 'sangria_entra': True})
    # ---------- contorno das Costas (1 mm menor em cima, embaixo e no lado livre; nao aparece atras da Frente)
    xL, xR = W, R(2 * W - 1.0)
    nw = R(min(40.0, 0.4 * C)); nd = R((L - OV - FG) + FG + 11.0)        # recorte para pegar a foto: desce 11 mm abaixo do topo da foto
    xc = R(W + W / 2); yT = R(H - 1.0)
    corte = fillet([(R(xc + nw / 2), yT), (R(xc + nw / 2 - 5.0), R(yT - nd + 1.0)), (R(xc - nw / 2 + 5.0), R(yT - nd + 1.0)), (R(xc - nw / 2), yT), (xc, H + 60)],
                   {1: 5.0, 2: 5.0}, n=10)[:-1]
    cb = [(W, 0.0), (R(W + 8.0), 1.0)]; ct = [(R(W + 8.0), yT), (W, H)]
    canto_i = fillet([(R(W + 8.0), 1.0), (xR, 1.0), (xR, yT), (R(xc + nw / 2), yT)], {1: rc, 2: rc})
    Vfull = cb + canto_i[1:-1] + fillet([(xR, yT), corte[0], corte[1]], {1: 0})[1:2] + corte[1:] + ct
    info = {}
    if cav:
        y0 = R(Lb + 1.0)                                                   # pe da asa: o labio das Costas cobre OV + FG + 1 = 8 mm da foto
        lw, rw = 10.0, 14.0                                                # trava: 10 mm para um lado da dobradica, 14 para o outro
        y1 = R(y0 + 5.0)
        u = 26.0 if H >= 125 else 21.0                                     # comprimento da trava (fenda de rw - 1 ate u)
        dlim = C - 20.0
        alvo = min(math.radians(17.0), math.asin(math.sqrt(1.2 * y0 / H)))     # 17 graus, menos se o quadro for alto (centro de peso <= 0,6 do apoio)
        d = R(min(y0 / math.tan(alvo), dlim, 130.0)); ang = math.degrees(math.atan2(y0, d))
        assert ang <= 25.0, 'base/moldura larga demais para esta foto (o quadro deitaria %.0f graus; maximo 25): diminua L ou use base=igual' % ang
        assert H / 2 * math.sin(math.radians(ang)) <= 0.65 * math.hypot(d, y0), 'foto estreita e alta demais: o quadro tombaria para tras; aumente L ou use cavalete=nao'
        # a asa nasce na dobradica xh e vai para a direita (lado livre); centrada quando ha folga
        xmin = W + ps + 2.0 + lw; xmax = xR + 1.0 - ps - 6.0 - d
        assert xmax >= xmin - 0.01, 'foto estreita demais para o cavalete'
        xh = R(min(max(W + W / 2 - d / 2, xmin), xmax))
        yt = R(min(y0 + 0.62 * H, yT - nd - 12.0))
        assert yt - (y1 + u) >= 24.0, 'altura da foto pequena demais para o cavalete (dobradica < 24 mm): aumente A'
        xo = R(xh + d); yo = R(min(y0 + 34.0, yt - 12.0))                  # borda de fora reta ate yo, depois inclina ate o topo
        tp = fillet([(R(xh + rw), y0), (xo, y0), (xo, yo), (R(xh + rw), yt), (xh, yt)], {1: 2.5, 2: 8.0, 3: 5.0}, n=12)
        asa = tp + [(xh, R(y1 + u)), (R(xh + rw), R(y1 + u))]
        trava = [(R(xh - lw), y1), (R(xh + rw), y1), (R(xh + rw), R(y1 + u)), (xh, R(y1 + u)), (R(xh - lw), R(y1 + u))]
        furo = Polygon(asa).union(Polygon(trava))
        # Costas em 2 paineis no mesmo plano (V + V2, sem vinco nem corte entre eles) para o furo do cavalete ficar entre poligonos simples
        yc = R(y0 + 8.0); xa = R((xh + rw + xo) / 2)
        BV = Polygon(Vfull)
        lado = sbox(xa, -5, xR + 5, yc).difference(furo)
        # V2 = canto de baixo do lado livre, a direita da asa
        ins = [(xa, y0), (xo, yc)]
        V2 = BV.intersection(lado)
        V2 = max(getattr(V2, 'geoms', [V2]), key=lambda g: g.area)
        V1 = BV.difference(furo).difference(V2)
        V1 = max(getattr(V1, 'geoms', [V1]), key=lambda g: g.area)
        assert len(V1.interiors) == 0 and len(V2.interiors) == 0
        v1, v2 = _ring(V1), _ring(V2)
    else:
        v1, v2 = Vfull, None
    pc.add('V', 'Costas', 'Back', 'verso', v1, 'F', [(W, 0.0), (W, H)], 180, cover=rect(W, 0, 2 * W, H)).vinco_recuo = (0.7, 0.7)
    pc.panels['V'].label_w = 60.0
    if cav:
        p2 = pc.add('V2', 'Costas (canto)', 'Back (corner)', 'verso', v2, 'V', [(xa, 1.0), (xa, y0)], 0); p2.macio = True; p2.sem_nome = True
        pc.vincos_extra.append({'id': 'V2b', 'pts': [(xo, yc), (xR, yc)], 'ponte': True, 'nota': 'divisa so do 3D entre 2 partes das Costas (mesmo plano): sem corte e sem vinco'})
        pa = pc.add('CV', 'Cavalete', 'Easel wing', 'cavalete', asa, 'V', [(xh, R(y1 + u)), (xh, yt)], -90); pa.reverso = True
        pt = pc.add('TR', 'Trava', 'Lock tab', 'trava', trava, 'V', [(R(xh - lw), y1), (R(xh + rw), y1)], -90); pt.reverso = True; pt.label_rel = (7.0, 4.0) if u > 22 else (7.0, 3.5); pt.label_norot = True; pt.label_w = 10.0
        pa.vinco_recuo = (0.7, 0.7); pt.vinco_recuo = (0.7, 0.7)
        # fenda da trava: boca em V 3 x 4 (41 graus) + corte simples + alivio em T de 2 mm no fundo
        ys0 = R(y1 + rw - 1.0); ytop = R(y1 + u)
        hv = 4.0 if u > 22 else 2.0                                        # trava curta: boca em V mais rasa (sobram >= 5 mm de fenda justa)
        bocaV = [(R(xh - 1.5), ytop), (xh, R(ytop - hv)), (R(xh + 1.5), ytop)]
        pc.extra_cuts.append({'pts': bocaV, 'closed': True, 'nome': 'boca em V da fenda da trava'})
        pc.extra_cuts.append({'pts': [(xh, R(ytop - hv)), (xh, ys0)], 'closed': False, 'nome': 'fenda da trava (corte simples; a asa do cavalete entra aqui)'})
        pc.extra_cuts.append({'pts': [(R(xh - 1.0), ys0), (R(xh + 1.0), ys0)], 'closed': False, 'nome': 'alivio em T no fundo da fenda'})
        # meia-lua de dedo nas Costas, encostada na borda de fora da asa
        rm = 6.0; ym = R(yc + 2.0 + rm + 2.0)
        n_ = 12
        ml = [(R(xo + rm * math.cos(a_)), R(ym + rm * math.sin(a_))) for a_ in [-math.pi / 2 + math.pi * k / n_ for k in range(n_ + 1)]]
        assert ym + rm <= yo - 3.0, 'meia-lua fora da borda reta do cavalete'
        pc.extra_cuts.append({'pts': ml, 'closed': True, 'nome': 'meia-lua de dedo (abre o cavalete)'})
        pc.no_art.append({'poly': ml, 'motivo': 'meia-lua de dedo do cavalete', 'tipo': 'proibido', 'sangria_entra': True})
        # caminhos de corte da asa e da trava escritos de ponta a ponta (linhas continuas; sem repetir a corda da meia-lua nem a da boca em V)
        sob = tp[::-1]                                                     # (xh, yt) ... (xo, yo) ... (xo, y0) ... (xh + rw, y0)
        k_ = next(i for i in range(len(sob) - 1) if sob[i][1] >= ym + rm and sob[i + 1][1] <= ym - rm and abs(sob[i][0] - xo) < 0.01 and abs(sob[i + 1][0] - xo) < 0.01)
        gancho = [(R(xh - 1.5 * math.cos(a_)), R(yt + 1.5 - 1.5 * math.sin(a_))) for a_ in [math.pi / 2 * q / 5 for q in range(5)]]   # gancho R1,5: o corte nao rasga alem da dobradica
        caminhos = [gancho + sob[:k_ + 1] + [ml[-1]], [ml[0]] + sob[k_ + 1:] + [(R(xh + rw), ytop), bocaV[2]], [bocaV[0], (R(xh - lw), ytop), (R(xh - lw), y1)]]
        ref = pc.panels['V'].pts[0]
        pc.internal_cuts = lambda: [[(R(x + pc.panels['V'].pts[0][0] - ref[0]), R(y + pc.panels['V'].pts[0][1] - ref[1])) for x, y in c] for c in caminhos]
        info = {'y0': y0, 'd': d, 'ang': ang, 'xh': xh, 'y1': y1, 'yt': yt, 'u': u}
    # ---------- cola em U no verso da Frente (so onde nao ha foto)
    g0 = 2.5
    esq = sbox(g0, g0, ps, H - 4.0); dirr = sbox(W - ps, g0, W - g0, H - 4.0); pe = sbox(ps, g0, W - ps, pb)
    util = affinity.scale(Polygon(Vfull), -1, 1, origin=(W, 0)).buffer(-1.5).simplify(0.02)      # 1,5 mm para dentro das Costas (canto R3 incluido)
    esq, dirr, pe = esq.intersection(util), dirr.intersection(util), pe.intersection(util)
    nota = 'cola no VERSO da Frente (faixa fora do bolso da foto); gruda no verso das Costas'
    if cav:
        mx = lambda x: R(2 * W - x)                                        # posicao nas Costas -> na Frente
        for tgt, q in (('V', dirr), ('V', pe.intersection(sbox(mx(xa), 0, W, H))), ('V2', pe.intersection(sbox(0, 0, mx(xa), H))), ('V2', esq.intersection(sbox(0, 0, W, yc))), ('V', esq.intersection(sbox(0, yc, W, H)))):
            pc.glue.append({'panel': 'F', 'target': tgt, 'poly': _ring(q), 'lado': 'verso', 'nota': nota})
    else:
        for q in (dirr, pe, esq): pc.glue.append({'panel': 'F', 'target': 'V', 'poly': _ring(q), 'lado': 'verso', 'nota': nota})
    # ---------- arte
    al = rect(R(W * 0.12), 3.0, R(W * 0.88), R(Lb - 3.0))
    pc.art.append({'panel': 'F', 'up3d': (0, 1, 0), 'principal': True, 'area_logo': al,
                   'nota': 'MOLDURA: estampa em volta da janela; logo, nome ou data na faixa de baixo (%g mm uteis). No vinco de 180 graus usar a mesma cor de fundo na Frente e nas Costas (registro pode variar 1 mm)' % (Lb - 6.0)})
    if cav:
        pc.no_art.append({'poly': _ring(furo), 'motivo': 'cavalete e trava (recortados nas Costas): so cor/fundo, sem logo nem texto', 'tipo': 'evitar_texto'})
    pc.art.append({'panel': 'V', 'up3d': (0, 1, 0), **({'area_logo': _area_logo_auto(Polygon(Vfull).buffer(-3.0, join_style=2).difference(furo.buffer(3.0)), (0.0, 1.0)), 'poligono': [(R(x), R(y)) for x, y in Vfull], 'paineis': ['V', 'V2', 'CV', 'TR']} if cav else {}), 'nota': 'COSTAS: marca, QR ou dedicatoria; a arte/cor das Costas continua sem degrau no canto, no cavalete e na trava (mesma folha)'})
    if cav:
        pc.so_cor += ['CV', 'TR']
        pc.so_cor_info = {k: {'cor_de': 'V', 'regra_cor': 'a arte/fundo das Costas passa direto por aqui (mesma folha, sem emenda); sem logo nem texto'} for k in ('CV', 'TR')}
    pc.box = {'bbox': (0, W, 0, H, 0, 0), 'faces': ['z0'], 'fora_ok': ('CV', 'TR')}
    if cav: pc.box['planos_extra'] = {'cavalete': (0, R(2 * W - xh)), 'trava': (1, y1)}
    # ---------- conferencias
    Fp = Polygon(F); Vm = affinity.scale(Polygon(Vfull), -1, 1, origin=(W, 0))
    foto = sbox(ps + FL, pb, W - ps - FL, pb + A)
    ck = pc.checks
    ck += [('Costas escondidas atras da Frente', R(Vm.difference(Fp).area), 0.0, 0.01),
           ('bolso = largura da foto + 5', W - 2 * ps, C + 5.0, 0.01),
           ('janela coberta pela foto (sobra por lado >= 5)', min(R(foto.exterior.distance(Polygon(J))), 5.0), 5.0, 0.01),
           ('topo da foto abaixo do topo das Costas', yT - (pb + A) >= 5.0, True, 0),
           ('recorte do topo alcanca a foto (>= 9 mm)', min(R((pb + A) - (yT - nd + 1.0)), 9.0), 9.0, 0.01),
           ('cola fora do bolso da foto', R(sum(Polygon(g['poly']).intersection(foto).area for g in pc.glue)), 0.0, 0.01),
           ('cola a >= 1,4 mm da borda das Costas', min(R(min(Vm.exterior.distance(Polygon(g['poly'])) for g in pc.glue)), 1.4), 1.4, 0.01)]
    if cav:
        asm = affinity.scale(Polygon(asa).union(Polygon(trava)), -1, 1, origin=(W, 0))
        D = math.hypot(d, y0); cg = H / 2 * math.sin(math.radians(ang))
        ck += [('cavalete e trava longe da cola >= 1,5 mm', min(R(min(asm.distance(Polygon(g['poly'])) for g in pc.glue)), 1.5), 1.5, 0.01),
               ('centro de peso dentro do apoio (<= 0,65 do pe)', cg / D <= 0.65, True, 0),
               ('asa entra na parte justa da fenda da trava (sem a boca em V) >= 5 mm', u - rw - hv >= 5.0 - 1e-6, True, 0),
               ('asa nao passa da base dentro do apoio (pe livre junto das Costas)', y0 - rw * y0 / d > 0, True, 0),
               ('asa cobre a partir de 7 mm da foto (labio do pe)', min(R(y0 - pb), 7.0), 7.0, 0.01)]
        st.params.update({'inclinacao_graus': round(ang, 1), 'profundidade_apoio_mm': round(D, 1), 'posicao_uso': 'girar o quadro montado %.1f graus para tras em torno da borda de baixo da Frente (eixo X); ele apoia nessa borda e no canto de baixo da asa do cavalete' % ang,
                          'posicao_uso_3d': {'eixo': [1, 0, 0], 'ponto': [0, 0, 0], 'angulo_graus': -round(ang, 2), 'bbox_sem_inclinar': [0, W, 0, H, R(-d), 0]},
                          'divisa_V_V2': 'V e V2 sao a mesma face plana (Costas): nao desenhar emenda, vinco nem corte entre elas',
                          'estado_fechado': 'CV e TR com angulo 0 = cavalete guardado (peca plana para envio)'})
    st.montagem = ['Cortar e vincar (fibra do cartao no sentido da altura). Retirar os miolos da janela' + (' e da meia-lua' if cav else '') + '.',
                   'No verso, passar cola branca ou fita dupla face de 6 mm (encostada na borda de dentro) nas 3 faixas pontilhadas. Em cima NAO leva cola: ali entra a foto.',
                   'Dobrar as Costas 180 graus sobre a Frente e prensar ate secar. Elas ficam 1 mm para dentro em 3 lados: e assim mesmo.',
                   ('Com o cavalete fechado, colocar' if cav else 'Colocar') + ' a foto %gx%g mm por cima, ate encostar no pe.' % (C, A)]
    if cav:
        st.montagem += ['Puxar o cavalete pela meia-lua e abrir a 90 graus.',
                        'Baixar a trava ate 90 graus com as Costas: a asa entra na fenda e fica presa. Apoiar na mesa (inclina %.0f graus).' % ang]
    st.params.update({'foto_mm': '%g x %g' % (C, A), 'tamanho_fechado_mm': '%g x %g' % (W, H), 'ordem_dobra': ['V', 'CV', 'TR'] if cav else ['V'],
                      'ficha_faca': 'vinco de 180 graus com canal largo (cartao 0,45: pre-dobrar)' + ('; dobradica do cavalete e da trava em VINCO REVERSO (dobram para o lado impresso); fenda da trava = corte simples com boca em V 3x4 e alivio em T; pontes (nicks) de 0,4 mm: 2 na borda de fora da asa, 1 no pe da asa, 1 no lado da trava; pino extrator na meia-lua e na boca em V' if cav else '') + '; janela: 1 ponte de 0,4 mm por lado, longe dos cantos'})
    pc.cotas_h = [(0, L, '%g' % L), (L, R(W - L), '%g' % R(W - 2 * L)), (R(W - L), W, '%g' % L), (W, xR, '%g' % R(xR - W))]
    pc.cotas_v = [(0, Lb, '%g' % Lb), (Lb, R(H - L), '%g' % R(H - L - Lb)), (R(H - L), H, '%g' % L)]
    st._info = info
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
