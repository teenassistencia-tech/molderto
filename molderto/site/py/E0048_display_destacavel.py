# -*- coding: utf-8 -*-
"""E0048 - Caixa display destacavel (tampa encaixada reta que vira expositor de balcao ao destacar o picote).
Fechada = caixa de tampa encaixada reta (ECMA A20, mesma peca da E0002). Picote: reto na Frente (altura hf) e diagonal nas laterais
ate o canto de tras (altura yb); na Lateral direita o picote continua pela aba de cola (mesma diagonal espelhada) e sobe pelo vinco da
aba de cola e pelo vinco Verso/Lateral esquerda. Destacando, sai o topo da Frente + triangulos das laterais + abas de po de cima;
o Verso fica inteiro (testeira) e a tampa dobra para tras. C x L x A = interna. Cartao.
Uso: python E0048_display_destacavel.py C L A [t] [--var frente=auto|mm]"""
import math
from shapely.geometry import Polygon, LineString
from molderto import Structure, Piece, R, rect, cli
from molderto_pecas import corpo_tubo, fecho_tampa, cola_recuada

CODE, SLUG = 'E0048', 'display_destacavel'
SIZES = [(80, 50, 100), (120, 70, 140), (180, 90, 180)]
PIC_C, PIC_P = 3.0, 1.0       # picote: corte 3 mm / ponte 1 mm (rasgo reto sem dobra); ponte das pontas 1,5 mm


def picote(pts, nome, pad=None, forca=(), vaos=()):
    """(banca corte r2) Polilinha -> tracos de corte com: ponte FIXA 1,5 nas pontas do caminho e nas pontas de cada vao sem picote;
    traco FORCADO centrado nos vertices de 'forca' (indices; o traco cruza o vinco do canto); entre ancoras, tracos de comprimento
    igual (a sobra e dividida entre todos, sem traco curto no fim). pad[i] = (corte, ponte) do segmento i. vaos = [(d0, d1)] ao longo do caminho."""
    segs = list(zip(pts[:-1], pts[1:]))
    pad = pad or [(PIC_C, PIC_P)] * len(segs)
    Ls = [math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in segs]
    cum = [0.0]
    for l in Ls: cum.append(cum[-1] + l)
    tot = cum[-1]
    def seg_of(d):
        for i in range(len(segs)):
            if d <= cum[i + 1] + 1e-9: return i
        return len(segs) - 1
    def at(d):
        i = seg_of(d); a, b = segs[i]; f = (d - cum[i]) / Ls[i]
        return (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)
    def corte(d0, d1):
        pl = [at(d0)] + [segs[i][1] for i in range(len(segs)) if d0 < cum[i + 1] < d1 - 1e-9] + [at(d1)]
        return {'pts': [(R(x), R(y)) for x, y in pl], 'closed': False, 'nome': 'picote ' + nome}
    # ancoras: (inicio_ocupado, fim_ocupado, ponte_antes, ponte_depois)
    occ = [(0.0, 0.0, None, 1.5), (tot, tot, 1.5, None)]
    for i in forca:
        d = cum[i]; c = max(pad[i - 1][0], pad[i][0])
        occ.append((d - c / 2, d + c / 2, 'p', 'p'))
    for d0, d1 in vaos:
        occ.append((d0, d1, 1.5, 1.5))
    occ.sort()
    out = [corte(a, b) for a, b, _, _ in occ if b - a > 0.5 and not any(abs(a - v0) < 1e-6 and abs(b - v1) < 1e-6 for v0, v1 in vaos)]
    for (a0, a1, _, pa), (b0, b1, pb, _) in zip(occ[:-1], occ[1:]):
        c, p = pad[seg_of((a1 + b0) / 2)]
        ba = p if pa == 'p' else pa; bb = p if pb == 'p' else pb
        disp = b0 - a1 - ba - bb
        if disp < 0.6 * c: continue
        n = max(1, int(round((disp + p) / (c + p))))
        cc = (disp - (n - 1) * p) / n
        d = a1 + ba
        for k in range(n):
            out.append(corte(d, d + cc)); d += cc + p
    return out


def build(C, L, A, t=0.4, frente='auto'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert C >= 50 and L >= 30 and A >= 70, 'minimos: C 50, L 30, A 70 mm'
    Hh = R(A + 3 * t)
    hf = R(max(25.0, 0.35 * A)) if frente == 'auto' else R(float(frente))
    assert 20 <= hf <= 0.6 * A, 'frente (altura que fica depois de destacar) entre 20 mm e 0,6 A'
    yb = R(Hh - t - max(8.0, 0.12 * A))           # altura do picote no canto de tras (abaixo das abas de po de cima)
    assert yb - hf >= 10, 'altura pequena para a diagonal'
    st = Structure(CODE, SLUG, 'Caixa display destacavel (vira expositor)', 'Tear-away display box (shelf-ready)', 'Display de balcão',
                   'ECMA A20 (tampa encaixada reta) + picote de destacar (display pronto para gondola)',
                   {'C': C, 'L': L, 'A': A, 'frente_apos_destacar': hf}, t, 'Cartao duplex/triplex 300-350 g (impressao frente e verso se quiser arte na testeira interna)',
                   {'frente': frente},
                   ['Vincar todas as linhas azuis. O picote (tracejado vermelho curto) NAO se dobra antes da hora.',
                    'Passar cola na aba de cola SO nas areas verdes (sem cola 3 mm de cada lado do picote da aba) e fechar o corpo: a aba gruda por dentro da Lateral direita, com o picote da aba em cima do picote da lateral.',
                    'Fundo: abas de po, fundo e lingueta por dentro da Frente. Encher. Topo: abas de po, tampa e lingueta (caixa fechada para transporte).',
                    'No ponto de venda: abrir a tampa, empurrar a meia-lua do meio da Frente com o polegar e puxar para cima, seguindo o picote pelas diagonais das laterais; a peca de cima sai inteira.',
                    'Deixar a tampa em pe (testeira mais alta, com a face interna para a frente) ou dobrar para tras. O Verso inteiro fica de testeira atras dos produtos.'])
    pc = Piece('caixa', 'Caixa', 'Box')
    lv = {'V': 0.0, 'F': 0.0, 'LE': t, 'LD': t}
    tv = {'V': Hh, 'F': Hh, 'LE': R(Hh - t), 'LD': R(Hh - t)}
    xs, Wc, Wl, G = corpo_tubo(pc, C, L, t, lv, tv)
    f = fecho_tampa(pc, xs, Wc, Wl, C, L, t, 'V', Hh, +1, '1', True, ('Tampa', 'Lid'), (0, 0, 1))
    fecho_tampa(pc, xs, Wc, Wl, C, L, t, 'V', 0.0, -1, '2', True, ('Fundo', 'Bottom'), (0, 0, -1))
    # ---- picote (rodada 1 da banca: caminho continuo; trechos sobre vinco = vinco interrompido + picote 4/1,5; cola com reserva de 3 mm)
    yt_le = R(Hh - t)
    cola = pc.panels['COLA']
    y_cola_top = max(y for x, y in cola.pts)
    drop = R(G * (yb - hf) / (xs[4] - xs[3]))
    # vinco Verso/Lateral esq. e vinco da aba de cola param em yb; acima = ponte (sem corte, sem vinco) + picote
    le = pc.panels['LE']; le.axis = [(xs[1], le.axis[0][1]), (xs[1], yb)] if le.axis[0][1] < le.axis[1][1] else [(xs[1], yb), (xs[1], le.axis[1][1])]
    pc.vincos_extra.append({'id': 'PIC_VLE', 'pts': [(xs[1], yb), (xs[1], yt_le)], 'ponte': True, 'nota': 'trecho so com picote (vinco interrompido)'})
    yc0 = min(p[1] for p in cola.axis)
    cola.axis = [(0.0, yc0), (0.0, yb)]
    pc.vincos_extra.append({'id': 'PIC_COLA', 'pts': [(0.0, yb), (0.0, R(y_cola_top))], 'ponte': True, 'nota': 'trecho so com picote (vinco interrompido)'})
    caminho = [(xs[1], yt_le), (xs[1], yb), (xs[2], hf), (xs[3], hf), (xs[4], yb)]
    rp = R(min(9.0, hf / 4)); cx = R((xs[2] + xs[3]) / 2)
    dF = (yt_le - yb) + math.hypot(xs[2] - xs[1], yb - hf)          # inicio da Frente ao longo do caminho
    vao = (dF + (cx - rp - xs[2]), dF + (cx + rp - xs[2]))          # diametro da meia-lua SEM picote (lingua presa a peca que sai)
    pc.extra_cuts += picote(caminho, 'principal', [(4.0, 1.5), (3.0, 1.0), (3.0, 1.0), (3.0, 1.0)], forca=(1, 2, 3), vaos=[vao])
    pc.extra_cuts += picote([(0.0, R(y_cola_top)), (0.0, yb), (R(-G), R(yb - drop))], 'aba de cola (diagonal espelhada)', [(4.0, 1.5), (3.0, 1.0)], forca=(1,))
    # meia-lua de polegar no meio do picote da Frente (a lingua fica presa a parte que sai)
    arc = [(R(cx + rp * math.cos(a)), R(hf - rp * math.sin(a))) for a in [math.pi * k / 24 for k in range(25)]]
    pc.extra_cuts.append({'pts': arc, 'closed': False, 'nome': 'meia-lua de polegar (comeco do rasgo)'})
    # cola: reserva sem cola de 3 mm de cada lado do picote da aba
    from shapely.geometry import Polygon as _P, LineString as _L
    g0 = pc.glue[0]
    gp = _P(g0['poly']).difference(_L([(0.0, yb), (R(-G - 5), R(yb - drop * (G + 5) / G))]).buffer(3.0, cap_style=2))
    parts = [q for q in getattr(gp, 'geoms', [gp]) if q.area > 20]
    pc.glue.remove(g0); pc.no_art = [n for n in pc.no_art if n['poly'] != g0['poly']]
    for q in parts:
        pq = [(R(x), R(y)) for x, y in q.exterior.coords[:-1]]
        pc.glue.append(dict(g0, poly=pq, nota=g0['nota'] + '; SEM cola 3 mm de cada lado do picote (a peca de cima destaca limpa)'))
        pc.no_art.append({'poly': pq, 'motivo': 'cola', 'tipo': 'proibido'})
    # ---- arte
    faixa = lambda pts: [(R(x), R(y)) for x, y in _L(pts).buffer(2.5, cap_style=2).exterior.coords[:-1]]
    for pts in (caminho[:3], caminho[2:4], caminho[3:]):
        pc.no_art.append({'poly': faixa(pts), 'motivo': 'linha de picote (texto/logo nao atravessa: rasga no display)', 'tipo': 'evitar_texto'})
    pc.no_art.append({'poly': [(R(cx + (rp + 3) * math.cos(a)), R(hf - (rp + 3) * math.sin(a))) for a in [math.pi * k / 24 for k in range(25)]], 'motivo': 'meia-lua de polegar', 'tipo': 'evitar_texto'})
    for k in ('V', 'LE', 'LD'):
        pc.art.append({'panel': k, 'up3d': (0, 1, 0), 'nota': 'caixa fechada; nas laterais a parte acima da diagonal sai no display (so arte de transporte ali)'})
    alogo = rect(xs[2] + 6, 6, xs[3] - 6, hf - rp - 7)   # (banca arte r2) abaixo da meia-lua + 3 (evitar) + 3 (seguranca) + 1
    pc.art.append({'panel': 'F', 'up3d': (0, 1, 0), 'principal': True, 'area_logo': alogo, 'visivel': rect(xs[2], 0, xs[3], hf),
                   'nota': 'FRENTE DO DISPLAY (abaixo do picote): logo principal; fica na prateleira e no balcao'})
    pc.art.append({'panel': 'F', 'up3d': (0, 1, 0), 'visivel': rect(xs[2], hf, xs[3], Hh),
                   'nota': 'ARTE DE TRANSPORTE (acima do picote): some ao destacar; repetir a marca aqui e na tampa'})
    pc.art.append({'panel': 'V', 'lado': 'verso', 'para_cima_plano': (0.0, 1.0), 'visivel': rect(xs[0], hf, xs[1], Hh),
                   'nota': 'TESTEIRA (modo display): face interna do Verso; pede impressao frente e verso em cartao de verso branco (imagem espelhada esquerda-direita na faca)'})
    pc.art.append({'panel': 'T1', 'lado': 'verso', 'para_cima_plano': (0.0, 1.0),
                   'nota': 'OPCIONAL: tampa em pe atras do Verso (testeira mais alta) mostra a face interna; verso impresso'})
    pc.box = {'bbox': (0, Wc, 0, Hh, -Wl, 0), 'faces': ['x0', 'x1', 'y0', 'y1', 'z0', 'z1']}
    pc.checks += [('altura vinco a vinco = A + 3t', Hh, A + 3 * t, 0.01),
                  ('picote da aba de cola = diagonal da lateral direita espelhada (queda em G mm)', drop, R(G * (yb - hf) / (xs[4] - xs[3])), 0.01),
                  ('frente que fica no display (mm)', hf, hf, 0.01)]
    from shapely.geometry import Polygon as _PP
    pc.checks.append(('area da logo abaixo da meia-lua (folga >= 6 mm)', R(min(6.0, (hf - rp) - max(y for x, y in alogo))), 6.0, 0.01))
    pc.cotas_h = [(-G, 0, '%g' % G), (0, xs[1], '%g' % Wc), (xs[1], xs[2], '%g' % Wl), (xs[2], xs[3], '%g' % Wc), (xs[3], xs[4], '%g' % (xs[4] - xs[3]))]
    pc.cotas_v = [(0, hf, 'frente %g' % hf), (hf, yb, '%g' % R(yb - hf)), (yb, Hh, '%g' % R(Hh - yb)), (Hh, Hh + f['Dl'], '%g' % f['Dl'])]
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
