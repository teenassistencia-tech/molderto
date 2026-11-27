# -*- coding: utf-8 -*-
"""E0023 - Pasta com bolso (folder de apresentacao) com lombada, bolso interno colado e encaixe para cartao de visita. Cartao.
C x A = documento guardado (ex.: A4 = 210 x 297 -> pasta 234 x 305); L = lombada (espessura do conteudo, minimo 3 mm).
Uso: python E0023_pasta_bolso.py C L A [t] [--var bolso=um|dois] [--var cartao=sim|nao]"""
from molderto import Structure, Piece, R, rect, fillet, cli
from molderto_pecas import cola_recuada

CODE, SLUG = 'E0023', 'pasta_bolso'
SIZES = [(148, 3, 210), (210, 3, 297), (230, 10, 310)]
CARTAO = (90.0, 50.0)


def _bolso(pc, pid, pai, x0, x1, y_h, P, g, t, nome, faixa=None, larg=None):
    """Bolso preso na borda de baixo do painel pai (y_h), dobra 180 graus para dentro. Abas de cola nos 2 lados (na faca ficam por fora
    do bolso) dobram 180 graus por baixo do bolso e colam no lado de dentro da capa. faixa = {'E'|'D': (frac0, frac1)} encurta uma aba
    (com 2 bolsos, as abas do lado da lombada ficam escalonadas: uma em cima, outra embaixo)."""
    c0 = 3.0      # (rodada 5, corte) aba comeca 3 mm abaixo do vinco do bolso: refugo extraivel entre a aba e a capa
    pts = rect(x0, y_h - P, x1, y_h)
    pc.add(pid, nome[0], nome[1], 'bolso', pts, pai, [(x0, y_h), (x1, y_h)], 180)
    g0 = g
    for sid, xe, sg in (('E', x0, -1), ('D', x1, 1)):
        g = g0
        f0, f1 = (faixa or {}).get(sid, (0.0, 1.0))
        g = (larg or {}).get(sid, g)
        a0 = R(y_h - c0 - f0 * (P - c0 - 4.0)); a1 = R(y_h - c0 - f1 * (P - c0 - 4.0))
        tp = R(min(3.0, g * 0.3))
        loc = [(0, a0), (g, a0 - tp), (g, a1 + tp), (0, a1)]
        tpts = fillet([(R(xe + sg * u), v) for u, v in loc], {1: 1.5, 2: 1.5})
        tid = 'C' + pid + sid
        ax = [(xe, a0), (xe, a1)]
        pc.add(tid, 'Aba de cola do bolso', 'Pocket glue tab', 'glue', tpts, pid, ax, 180)
        gc = cola_recuada(tpts, ax, 2.0)
        pc.glue.append({'panel': tid, 'target': pai, 'poly': gc, 'lado': 'frente',
                        'nota': 'cola no lado impresso da aba (com laminacao: fita dupla face/hot-melt); a aba dobra por baixo do bolso e gruda no lado de dentro do painel'})
        pc.no_art.append({'poly': gc, 'motivo': 'cola', 'tipo': 'proibido'})
        pc.no_art.append({'poly': tpts, 'motivo': 'aba escondida (sob o bolso)', 'tipo': 'escondido_aceita_sangria'})


def build(C, L, A, t=0.4, bolso='um', cartao='sim'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert C >= 100 and A >= 140 and L >= 3, 'minimos: C 100, A 140, lombada 3 mm'
    g = 8.0                                       # (rodada 5, vinco/corte) aba de cola 8 mm: vao livre do bolso = C + 4 (folga para o documento)
    sc = 3.0 if bolso != 'dois' else R(max(3.0, (2 * g + 4.0 - (L + t)) / 2))   # 2 bolsos: abas inteiras dos 2 lados da lombada, canal de 4 mm entre elas
    Wc = R(C + 2 * g + 8.0 + (sc - 3.0)); Hc = R(A + 8.0)      # A4 -> pasta 234 x 305
    Ws = R(L + t)                                 # lombada vinco a vinco
    P = R(min(110.0, max(60.0, 0.30 * Hc)))       # altura do bolso
    if cartao == 'sim': P = R(max(P, CARTAO[1] + 16.0))   # (rodada 5) bolso baixo nao perde os cortes do cartao
    st = Structure(CODE, SLUG, 'Pasta com bolso (folder)', 'Presentation folder with pocket', 'Envelopes', 'pasta / folder com bolso colado',
                   {'C': C, 'L': L, 'A': A}, t, 'Cartao duplex/triplex 300 a 350 g (laminacao fosca opcional)',
                   {'bolso': bolso, 'cartao': cartao},
                   ['Vincar todas as linhas azuis (as 2 da lombada e a do bolso).',
                    'Dobrar as abas de cola do bolso 180 graus para tras (ficam por baixo do bolso).',
                    'Passar cola no lado impresso das abas e dobrar o bolso para dentro, apertando as abas no lado de dentro da contracapa (com laminacao: fita dupla face ou hot-melt).',
                    'Encaixar o cartao de visita nos 4 cortes do bolso (se tiver).', 'Fechar a pasta pelas 2 dobras da lombada. (Bolso plano: com lombada de 6 mm ou mais, o bolso so recebe folhas soltas; conteudo grosso fica na lombada.)'])
    pc = Piece('pasta', 'Pasta', 'Folder')
    # vista de fora: Verso (contracapa) | Lombada | Frente (capa)
    xV0, xV1 = 0.0, Wc
    xS1 = R(Wc + Ws)
    xF1 = R(xS1 + Wc)
    pc.add('V', 'Contracapa (verso)', 'Back cover', 'face', rect(xV0, 0, xV1, Hc))
    pc.add('S', 'Lombada', 'Spine', 'spine', rect(xV1, 0, xS1, Hc), 'V', [(xV1, 0), (xV1, Hc)], 90)
    pc.add('F', 'Capa (frente)', 'Front cover', 'face', rect(xS1, 0, xF1, Hc), 'S', [(xS1, 0), (xS1, Hc)], 90)
    # bolso da contracapa: 1 mm para dentro da borda de fora, sc mm antes do vinco da lombada
    bx0, bx1 = R(xV0 + 1.0), R(xV1 - sc)
    _bolso(pc, 'BV', 'V', bx0, bx1, 0.0, P, g, t, ('Bolso', 'Pocket'))
    bolsos = [('BV', bx0, bx1)]
    if bolso == 'dois':
        fx0, fx1 = R(xS1 + sc), R(xF1 - 1.0)
        _bolso(pc, 'BF', 'F', fx0, fx1, 0.0, P, g, t, ('Bolso da capa', 'Front pocket'))
        bolsos.append(('BF', fx0, fx1))
    if cartao == 'sim' and P >= CARTAO[1] + 16:
        cw, chh = CARTAO
        pid, a, b = bolsos[0]
        cx = (a + b) / 2; cy = -P / 2 + 2.0
        k7, ext = 7.0, 2.0     # (rodada 5, vinco/corte) corte a 45 graus atravessando o canto do cartao: catetos de 7 mm + 2 mm de cada lado
        import math as _m
        for sx in (-1, 1):
            for sy in (-1, 1):
                kx, ky = cx + sx * cw / 2, cy + sy * chh / 2
                p1 = (kx - sx * k7, ky); p2 = (kx, ky - sy * k7)
                dx, dy = p2[0] - p1[0], p2[1] - p1[1]; n = _m.hypot(dx, dy)
                ux, uy = dx / n * ext, dy / n * ext
                pc.extra_cuts.append({'pts': [(R(p1[0] - ux), R(p1[1] - uy)), (R(p2[0] + ux), R(p2[1] + uy))], 'closed': False, 'nome': 'corte do cartao'})
        pc.no_art.append({'poly': rect(cx - cw / 2 - 4, cy - chh / 2 - 4, cx + cw / 2 + 4, cy + chh / 2 + 4), 'motivo': 'area do cartao de visita (coberta pelo cartao)', 'tipo': 'evitar_texto'})
    pc.art.append({'panel': 'F', 'up3d': (0, 1, 0), 'principal': True, 'nota': 'capa: face principal'})
    pc.art.append({'panel': 'V', 'up3d': (0, 1, 0), 'nota': 'contracapa (endereco, site, redes)'})
    if Ws >= 10:
        pc.art.append({'panel': 'S', 'up3d': (0, 1, 0), 'nota': 'lombada: texto deitado, lido de baixo para cima'})
    else:
        pc.so_cor.append('S')   # (rodada 5, arte) lombada fina: cor continua da CAPA (a sangria da capa cobre a lombada; a contracapa para no vinco)
    for pid, a, b in bolsos:
        pc.art.append({'panel': pid, 'up3d': (0, 1, 0), 'nota': 'bolso (aparece com a pasta aberta)'})
    pc.box = {'bbox': (0, Wc, 0, Hc, -Ws, 0), 'faces': ['z0', 'z1']}
    pc.checks += [('capa = documento + 2 abas + 8 mm (+ recuo extra com 2 bolsos)', Wc, C + 2 * g + 8 + (sc - 3), 0.01), ('altura = documento + 8 mm', Hc, A + 8, 0.01),
                  ('lombada vinco a vinco = L + t', Ws, L + t, 0.01),
                  ('bolso para sc mm antes do vinco da lombada', R(xV1 - bolsos[0][2]), sc, 0.01),
                  ('vao livre do bolso entre as abas coladas = C + 4', R(bolsos[0][2] - bolsos[0][1] - 2 * g), C + 4, 0.01)]
    pc.cotas_h = [(0, Wc, '%g' % Wc), (Wc, xS1, '%g' % Ws), (xS1, xF1, '%g' % Wc)]
    pc.cotas_v = [(-P, 0, '%g' % P), (0, Hc, '%g' % Hc)]
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
