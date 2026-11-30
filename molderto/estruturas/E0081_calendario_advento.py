# -*- coding: utf-8 -*-
"""E0081 - Calendario do advento (caixa tampa e fundo com portinhas picotadas numeradas + grade interna de compartimentos).
Kit: TAMPA (familia ECMA B, cantos colados) com N portinhas (picote em 3 lados + vinco de dobradica + meia-lua de polegar),
FUNDO (bandeja de cantos colados) e GRADE de tiras encaixadas sem cola (mesmo desenho da E0025), com uma celula embaixo de cada porta.
Faixa de cabecalho (logo/titulo) no fundo da tampa (lado de tras), opcional.
C x L x A = medida interna do FUNDO. Cartao.
Uso: python E0081_calendario_advento.py C L A [t] [--var portas=24|25|12|6] [--var cabecalho=sim|nao] [--var tampa=auto|total|mm] [--var formato_porta=retangular|redonda] [--var porta24=normal|grande]
porta24=grande (29/11 23h17, fila do investigador): so com portas=24 e portas retangulares. Grade 5x5 (25 celulas); a porta 24 ocupa 2 celulas
lado a lado no canto frente-direita (celula dupla, sem tira no meio): 23 portas normais + 1 porta dupla. A tira curta que separaria as 2 celulas
fica mais curta (comeca num toco de encaixe logo antes da 1a tira longa, com o topo rebaixado 4 mm para nao empurrar a porta).
formato_porta=redonda (29/11 22h17, fila do investigador): porta circular com picote no arco, dobradica = corda vertical a esquerda (90 graus de arco),
meia-lua de polegar a direita com vinco na corda."""
import math
from molderto import Structure, Piece, R, rect, cli
from molderto_pecas import bandeja
from E0048_display_destacavel import picote
from E0025_divisoria_grade import _tira

CODE, SLUG = 'E0081', 'calendario_advento'


class _TampaPortas(Piece):
    """(banca arte r1) parametros.portas acompanha a faca quando a peca e deslocada no layout (mesmo referencial dos cortes)."""
    portas = None

    def translate(self, dx, dy):
        Piece.translate(self, dx, dy)
        mv = lambda pts: [(R(x + dx), R(y + dy)) for x, y in pts]
        for d in self.portas or []:
            d['poligono'] = mv(d['poligono']); d['dobradica'] = mv(d['dobradica']); d['area_numero'] = mv(d['area_numero'])
            x, y, r = d['polegar']; d['polegar'] = (R(x + dx), R(y + dy), r)
            if 'circulo' in d:
                x, y, r = d['circulo']; d['circulo'] = (R(x + dx), R(y + dy), r)
SIZES = [(220, 170, 30), (280, 210, 35), (360, 270, 40)]
GRADES = {'24': (6, 4), '25': (5, 5), '12': (4, 3), '6': (3, 2)}
# ordem "embaralhada" sugerida dos numeros (padrao de calendario do advento); o site pode trocar
ORDEM = {24: [7, 15, 2, 20, 11, 23, 18, 4, 13, 9, 1, 16, 3, 22, 6, 24, 14, 10, 12, 19, 8, 21, 5, 17],
         25: [7, 15, 2, 20, 11, 18, 4, 25, 9, 1, 16, 3, 13, 22, 6, 14, 10, 24, 19, 8, 21, 5, 17, 12, 23],
         12: [5, 9, 2, 11, 7, 1, 12, 4, 10, 3, 8, 6], 6: [4, 1, 6, 2, 5, 3]}


def _porta_redonda(tp, num, x0, y0, dwR, dh, rp, lista, cw, ch):
    from shapely.geometry import Point as _Pt, Polygon as _Pn, LineString as _L, box as _bx
    r = R(min(dwR, dh) / 2.0)
    xc = R(x0 + dwR / 2.0); yc = R(y0 + dh / 2.0)   # centrada no espaco da porta
    PHI = 45.0                                         # dobradica: corda de 90 graus de arco (comprimento 1,41 r)
    rp = R(min(rp, 0.42 * r))
    xr = xc + r                                        # ponta direita da porta
    # meia-lua: centro na ponta direita; cruza o circulo da porta em 2 pontos -> vinco na corda entre eles
    d = r; a_int = math.degrees(math.acos((d * d + r * r - rp * rp) / (2 * d * r)))   # angulo (visto do centro da porta) do cruzamento
    pts_arc = lambda a0, a1, n: [(R(xc + r * math.cos(math.radians(a0 + (a1 - a0) * q / n))), R(yc + r * math.sin(math.radians(a0 + (a1 - a0) * q / n)))) for q in range(n + 1)]
    # caminho do picote: do ponto de cima da dobradica (135 graus) no sentido horario ate 225 graus
    n1 = 54
    path = pts_arc(180.0 - PHI, -(180.0 - PHI), n1)
    Ltot = 2 * math.pi * r * (360.0 - 2 * PHI) / 360.0
    dmid = 2 * math.pi * r * (180.0 - PHI) / 360.0     # ponto de 0 grau (ponta direita)
    dv = 2 * math.pi * r * a_int / 360.0
    tp.extra_cuts += picote(path, 'porta %d (redonda)' % num, [(4.0, 1.0)] * n1, forca=(), vaos=[(dmid - dv, dmid + dv)])
    # meia-lua (fora da porta): arco de raio rp centrado na ponta direita, entre os 2 cruzamentos com o circulo
    b_int = math.degrees(math.acos((rp * rp + d * d - r * r) / (2 * rp * d)))          # angulo visto do centro da meia-lua
    g0 = -(180.0 - b_int); g1 = 180.0 - b_int
    # (banca vinco r1) nick de 0,5 mm no apice da meia-lua: a aba nao afunda no transporte; o polegar rompe sem esforco
    gn = math.degrees(0.25 / rp)
    for a0, a1, lado in ((g0, -gn, 'baixo'), (gn, g1, 'cima')):
        arc = [(R(xr + rp * math.cos(math.radians(a0 + (a1 - a0) * q / 12.0))), R(yc + rp * math.sin(math.radians(a0 + (a1 - a0) * q / 12.0)))) for q in range(13)]
        tp.extra_cuts.append({'pts': arc, 'closed': False, 'nome': 'meia-lua de polegar da porta %d (%s; nick 0,5 no apice)' % (num, lado)})
    pa = (R(xc + r * math.cos(math.radians(a_int))), R(yc - r * math.sin(math.radians(a_int))))
    pb = (R(xc + r * math.cos(math.radians(a_int))), R(yc + r * math.sin(math.radians(a_int))))
    tp.vincos_extra.append({'id': 'DM%02d' % num, 'pts': [(pa[0], R(pa[1] + 0.5)), (pb[0], R(pb[1] - 0.5))],
                            'nota': 'vinco na corda da meia-lua da porta %d (a aba afunda na celula ao apertar)' % num})
    hx = R(xc - r * math.cos(math.radians(PHI))); hy = R(r * math.sin(math.radians(PHI)))
    hinge = [(hx, R(yc - hy)), (hx, R(yc + hy))]
    tp.vincos_extra.append({'id': 'DP%02d' % num, 'pts': hinge, 'reverso': True,
                            'nota': 'dobradica da porta redonda %d: CONTRA-VINCO na corda da esquerda (dobra para o lado impresso), de ponta a ponta; a porta abre para a esquerda' % num})
    circ = _Pt(xc, yc).buffer(r, 64)
    porta = circ.intersection(_bx(hx, yc - r - 1, xc + r + 1, yc + r + 1))
    ppts = [(R(x), R(y)) for x, y in porta.simplify(0.02).exterior.coords[:-1]]
    anel = _L(list(path)).buffer(3.0, cap_style=2)
    tp.no_art.append({'poly': [(R(x), R(y)) for x, y in anel.simplify(0.05).exterior.coords[:-1]], 'motivo': 'picote da porta %d (texto/logo nao atravessa)' % num, 'tipo': 'evitar_texto', 'subtipo': 'picote'})
    fx = [(R(a_), R(b_)) for a_, b_ in _L(hinge).buffer(3.0, cap_style=3).exterior.coords[:-1]]
    tp.no_art.append({'poly': fx, 'motivo': 'dobradica da porta %d (texto/logo nao atravessa)' % num, 'tipo': 'evitar_texto', 'subtipo': 'dobradica'})
    disc = [(R(x), R(y)) for x, y in _Pt(xr, yc).buffer(rp + 3, 32).exterior.coords[:-1]]
    tp.no_art.append({'poly': disc, 'motivo': 'meia-lua de polegar da porta %d' % num, 'tipo': 'evitar_texto'})
    # area do numero: maior retangulo dentro da porta fora das faixas sem arte
    livre = porta.buffer(-3.5)
    for g in (anel, _L(hinge).buffer(3.5, cap_style=3), _Pt(xr, yc).buffer(rp + 3.5, 32)):
        livre = livre.difference(g)
    if livre.geom_type != 'Polygon': livre = max(livre.geoms, key=lambda g: g.area)
    best = None
    bx0, by0, bx1, by1 = livre.bounds
    for k in range(41):
        xa = bx0 + (bx1 - bx0) * k / 40.0
        for w in [q * 0.25 for q in range(int((bx1 - bx0) * 2), 3, -1)]:
            lo, hi = 0.0, (by1 - by0) / 2
            if not livre.contains(_bx(xa - w, yc - 0.01, xa + w, yc + 0.01)): continue
            for _ in range(20):
                m = (lo + hi) / 2
                if livre.contains(_bx(xa - w, yc - m, xa + w, yc + m)): lo = m
                else: hi = m
            sc = min(w, lo) * 4 + w * lo
            if best is None or sc > best[0]: best = (sc, xa, w, lo)
            break
    _, xa, w, hh_ = best
    an = rect(R(xa - w + 0.01), R(yc - hh_ + 0.01), R(xa + w - 0.01), R(yc + hh_ - 0.01))
    lista.append({'numero': num, 'formato': 'redonda', 'poligono': ppts, 'circulo': (xc, yc, r), 'dobradica': hinge,
                  'area_numero': an, 'area_numero_zona_segura': True, 'polegar': (R(xr), yc, rp), 'celula_mm': (R(cw), R(ch)),
                  'nota': 'arte: contorno da porta = circulo TRUNCADO na corda da dobradica (x = xc - 0,707 r), formato D; area_numero e zona segura propria do numero (3,5 mm do picote/dobradica/meia-lua)'})
    return r, rp


def _porta_dupla(tp, num, x0, x1, y0, y1, lista, cw, ch, t, mdR, folga_):
    """(banca vinco r1, opcao b) porta 24 dupla = porta larga com a DOBRADICA NO LADO LONGO DE TRAS (abre para tras, como uma tampinha):
    picote na esquerda, na frente e na direita (cantos da frente R1); meia-lua de polegar no MEIO da borda da frente (o espaco da frente
    da celula usa a margem mdR, entao o arco nao cai em cima da parede do fundo); picote 3/1 na borda longa da frente (mais pontes)."""
    from shapely.geometry import LineString as _L
    dhd = R(y1 - y0); wd = R(x1 - x0); xm = R((x0 + x1) / 2)
    rp = R(min(6.0, dhd / 5))
    rc = 1.0; c45 = rc * (1 - math.sqrt(0.5))
    path = [(x0, y1), (x0, R(y0 + rc)), (R(x0 + c45), R(y0 + c45)), (R(x0 + rc), y0), (R(x1 - rc), y0), (R(x1 - c45), R(y0 + c45)), (x1, R(y0 + rc)), (x1, y1)]
    Lc = (dhd - rc) + rc * math.pi / 2
    vao = (Lc + (wd - 2 * rc) / 2 - rp, Lc + (wd - 2 * rc) / 2 + rp)
    pad = [(4.0, 1.0)] * 7; pad[3] = (3.0, 1.0)
    tp.extra_cuts += picote(path, 'porta %d (dupla)' % num, pad, forca=(2, 5), vaos=[vao])
    arc = [(R(xm - rp * math.cos(math.pi * q / 24)), R(y0 - rp * math.sin(math.pi * q / 24))) for q in range(25)]
    tp.extra_cuts.append({'pts': arc, 'closed': False, 'nome': 'meia-lua de polegar da porta %d (dupla, meio da frente)' % num})
    tp.vincos_extra.append({'id': 'DP%02d' % num, 'pts': [(x0, y1), (x1, y1)], 'reverso': True,
                            'nota': 'dobradica da porta %d (dupla): CONTRA-VINCO no lado LONGO de tras, de ponta a ponta; a porta abre para tras' % num})
    tp.vincos_extra.append({'id': 'DM%02d' % num, 'pts': [(R(xm - rp + 0.5), y0), (R(xm + rp - 0.5), y0)],
                            'nota': 'vinco no diametro da meia-lua da porta %d (a aba afunda na celula ao apertar)' % num})
    lados = [((x0, y1), (x0, y0), 'picote'), ((x0, y0), (x1, y0), 'picote'), ((x1, y0), (x1, y1), 'picote'), ((x1, y1), (x0, y1), 'dobradica')]
    for pa_, pb_, sub in lados:
        fx = [(R(a_), R(b_)) for a_, b_ in _L([pa_, pb_]).buffer(3.0, cap_style=3).exterior.coords[:-1]]
        tp.no_art.append({'poly': fx, 'motivo': '%s da porta %d (texto/logo nao atravessa)' % (sub, num), 'tipo': 'evitar_texto', 'subtipo': sub})
    disc = [(R(xm - (rp + 3) * math.cos(math.pi * q / 24)), R(y0 - (rp + 3) * math.sin(math.pi * q / 24))) for q in range(25)]
    disc += [(R(xm + (rp + 3) * math.cos(math.pi * q / 24)), R(y0 + (rp + 3) * math.sin(math.pi * q / 24))) for q in range(1, 24)]
    tp.no_art.append({'poly': disc, 'motivo': 'meia-lua de polegar da porta %d' % num, 'tipo': 'evitar_texto'})
    # (banca arte r1) area do numero maior: 3,5 mm das faixas; candidatos ao lado da meia-lua (esquerda) ou acima dela -> o mais alto
    e = 3.5; dr = rp + 3.0 + 0.5
    cands = [rect(R(x0 + e), R(y0 + e), R(xm - dr), R(y1 - e)), rect(R(x0 + e), R(y0 + dr), R(x1 - e), R(y1 - e))]
    dim = lambda r_: (r_[2][0] - r_[0][0], r_[2][1] - r_[0][1])
    an = max(cands, key=lambda r_: (round(min(dim(r_)), 1), dim(r_)[0] * dim(r_)[1]))
    lista.append({'numero': num, 'poligono': rect(x0, y0, x1, y1), 'dobradica': [(x1, y1), (x0, y1)],
                  'area_numero': an, 'polegar': (xm, y0, rp), 'celula_mm': (R(2 * cw + t), R(ch)), 'grande': True, 'abre_para': 'tras',
                  'nota': 'porta dupla (2 celulas lado a lado, sem tira no meio): compartimento %g x %g mm para o presente maior do dia 24; dobradica no lado longo de tras (abre para tras), meia-lua no meio da frente' % (R(2 * cw + t), R(ch))})
    tp.checks.append(('porta 24: meia-lua >= 1,25 mm da parede da frente (+ jogo da tampa)', mdR - rp - folga_ / 2 >= 1.25 - 1e-6, True, 0))
    tp.checks.append(('porta 24: altura >= 20 mm', dhd >= 20, True, 0))
    return rp


def _tira_toco(pid, pt, en, comp, H, posicoes, w, toco, rebaixo=4.0):
    """Tira curta (fendas por baixo) com o TOCO de encaixe no inicio (x = 0 .. toco) rebaixado no topo: fica embaixo da porta dupla
    sem encostar nela (a porta nao e empurrada para cima nem o picote estoura)."""
    from E0025_divisoria_grade import _fundo
    from molderto import fillet
    pc = Piece(pid, pt, en)
    hs = R(H / 2 - 0.5)
    pts = [(0, 0)]
    for x in posicoes:
        a, b = R(x - w / 2), R(x + w / 2)
        pts += [(R(a - 1.0), 0), (a, 1.0)] + _fundo(a, b, hs, +1) + [(b, 1.0), (R(b + 1.0), 0)]
    pts += [(comp, 0), (comp, H), (toco, H), (toco, R(H - rebaixo)), (0, R(H - rebaixo))]
    n = len(pts)
    rad = {0: 1.5, n - 1: 1.5, n - 2: 1.0, n - 3: 1.0}
    rad[pts.index((comp, 0))] = 1.5; rad[pts.index((comp, H))] = 1.5
    pc.add('T', pt, en, 'face', fillet(pts, rad), cover=rect(0, 0, comp, H))
    pc.box = {'bbox': (0, comp, 0, H, 0, 0), 'faces': ['z0']}
    pc.so_cor.append('T')
    for x in posicoes:
        pc.no_art.append({'poly': rect(x - w / 2 - 1.5, 0, x + w / 2 + 1.5, hs), 'motivo': 'fenda de encaixe (cor pode passar, sem texto)', 'tipo': 'evitar_texto'})
    pc.cotas_h = [(0, comp, '%g' % comp)]
    pc.cotas_v = [(0, H, '%g' % H)]
    return pc, hs


def build(C, L, A, t=0.4, portas='24', cabecalho='sim', tampa='auto', formato_porta='retangular', porta24='normal'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert formato_porta in ('retangular', 'redonda'), 'formato_porta = retangular ou redonda'
    portas = str(portas)
    assert portas in GRADES, 'portas = 24, 25, 12 ou 6'
    assert porta24 in ('normal', 'grande'), 'porta24 = normal ou grande'
    grande = porta24 == 'grande'
    assert not grande or (portas == '24' and formato_porta == 'retangular'), 'porta 24 grande: so com portas = 24 e portas retangulares'
    assert cabecalho in ('sim', 'nao'), 'cabecalho = sim ou nao'
    assert A >= 25 and A <= 80, 'A (altura do compartimento) entre 25 e 80 mm'
    nx, ny = GRADES['25'] if grande else GRADES[portas]
    if L > C and nx != ny: nx, ny = ny, nx            # caixa "em pe" (retrato): mais linhas que colunas
    hh = R(max(25.0, 0.16 * L)) if cabecalho == 'sim' else 0.0
    cw = (C - (nx - 1) * t) / nx                       # celula util (entre as tiras)
    ch = (L - hh - (ny - 1 + (1 if hh else 0)) * t) / ny
    assert min(cw, ch) >= 30, 'compartimento menor que 30 mm (%.0f x %.0f): aumente C/L ou use menos portas' % (cw, ch)
    md = R(max(6.0 if C > 250 else 5.0, 0.12 * min(cw, ch)))   # (banca vinco r1) C > 250: >= 12 mm entre portas (tampa nao fica fraca)               # margem da porta dentro da celula (a porta nunca fica em cima de uma tira)
    dw, dh = R(cw - 2 * md), R(ch - 2 * md)
    rp0 = min(6.0, dh / 5)
    folga_ = 1.0 if C <= 200 else 1.5
    mdR = R(max(md, rp0 + 1.25 + folga_ / 2))   # (banca corte r2) margem do lado da meia-lua: o arco nao cai em cima da tira da grade
    dwR = R(cw - md - mdR)
    assert min(dwR, dh) >= 22, 'porta menor que 22 mm'
    At = R(max(15, round(0.5 * A))) if tampa == 'auto' else (A if tampa == 'total' else float(tampa))
    assert 15 <= At <= A, 'altura da tampa entre 15 mm e A'
    folga = 1.0 if C <= 200 else 1.5
    n = nx * ny - (1 if grande else 0)
    st = Structure(CODE, SLUG, 'Calendário do advento (tampa com %d portinhas)' % n, 'Advent calendar box (%d tear-open doors)' % n, 'Formatos especiais',
                   'tampa e fundo (ECMA B, cantos colados) + portinhas picotadas com vinco de dobradica + grade interna de tiras encaixadas (E0025)',
                   {'C': C, 'L': L, 'A': A, 'altura_tampa': At}, t,
                   'Cartao triplex 350 g (tampa e fundo); grade em cartao 400 g ou o mesmo 350 g', {'portas': portas, 'cabecalho': cabecalho, 'tampa': tampa, 'formato_porta': formato_porta, 'porta24': porta24}, [])
    # ---------------- FUNDO
    f = Piece('fundo', 'Fundo', 'Base')
    bandeja(f, C, L, A, t, up_paredes=(0, 0, -1), nome_base=('Fundo (por baixo)', 'Base (underside)'))
    Hw = R(A + t / 2); Bx = R(C + 3 * t); By = R(L + t)
    vis = R(Hw - R(At + t / 2 + t))
    paredes = {'PF': (lambda h: rect(t, -h, Bx - t, 0)), 'PV': (lambda h: rect(t, By, Bx - t, By + h)),
               'PE': (lambda h: rect(-h, 0, 0, By)), 'PD': (lambda h: rect(Bx, 0, Bx + h, By))}
    novas = []
    for a in f.art:                                    # igual a E0007: a tampa cobre a parte de cima das paredes do fundo
        k = a['panel']
        if k not in paredes:
            novas.append(a); continue
        if vis < 12:
            f.no_art.append({'poly': f.panels[k].pts, 'motivo': 'parede do fundo coberta pela tampa', 'tipo': 'escondido_aceita_sangria'})
            continue
        coberta = {'PF': rect(t, -Hw, Bx - t, -vis), 'PV': rect(t, By + vis, Bx - t, By + Hw), 'PE': rect(-Hw, 0, -vis, By), 'PD': rect(Bx + vis, 0, Bx + Hw, By)}[k]
        f.no_art.append({'poly': coberta, 'motivo': 'coberta pela tampa (so cor)', 'tipo': 'evitar_texto'})
        a['visivel'] = paredes[k](vis); a['nota'] = 'so a faixa de %g mm junto da base fica visivel com a tampa' % vis
        novas.append(a)
    f.art = novas
    # ---------------- TAMPA
    tp = _TampaPortas('tampa', 'Tampa', 'Lid')
    Ct = C + 4 * t + folga; Lt = L + 2 * t + folga
    bandeja(tp, Ct, Lt, At, t, up_paredes=(0, 0, 1), nome_base=('Tampa (topo, com portinhas)', 'Lid top (with doors)'), principal=True, por_baixo=False)
    tp.checks += [('vao da tampa no comprimento = fundo por fora (C + 4t) + folga', Ct, C + 4 * t + folga, 0.01),
                  ('vao da tampa na largura = fundo por fora (L + 2t) + folga', Lt, L + 2 * t + folga, 0.01)]
    BxT = R(Ct + 3 * t); ByT = R(Lt + t)
    ox = (BxT - C) / 2.0; oy = (ByT - L) / 2.0        # canto interno frente-esquerda do fundo, visto no topo da tampa (vista de cima, frente em y = 0)
    xb = [0.0]
    for i in range(nx): xb.append(xb[-1] + cw + (t if i < nx - 1 else 0))
    yb_ = [0.0]
    for j in range(ny): yb_.append(yb_[-1] + ch + t)  # ultima soma inclui a tira do cabecalho (se houver)
    lista = []
    ordem = ORDEM.get(n, list(range(1, n + 1)))
    if grande:   # a porta dupla (ultima da varredura: canto frente-direita) e a 24; as outras seguem a ordem embaralhada
        ordem = [q for q in ORDEM[24] if q != 24] + [24]
    k = 0
    for j in range(ny - 1, -1, -1):                    # numeracao da linha de tras para a da frente (leitura de cima para baixo)
        for i in range(nx):
            dupla = grande and j == 0 and i == nx - 2
            if grande and j == 0 and i == nx - 1: continue   # 2a celula da porta dupla
            x0 = R(ox + xb[i] + md); x1 = R(x0 + dwR)
            y0 = R(oy + yb_[j] + md); y1 = R(y0 + dh)
            num = ordem[k]; k += 1
            ym = R((y0 + y1) / 2); rp = R(min(6.0, dh / 5))   # (banca vinco r1) meia-lua maior para o dedo
            if dupla:
                _porta_dupla(tp, num, R(ox + xb[i] + md), R(ox + xb[i] + 2 * cw + t - md), R(oy + yb_[j] + mdR), R(oy + yb_[j] + ch - md),
                             lista, cw, ch, t, mdR, folga_)
                continue
            if formato_porta == 'redonda':
                _porta_redonda(tp, num, x0, y0, dwR, dh, rp, lista, cw, ch)
                continue
            # picote em 3 lados (baixo, direita, cima); dobradica (vinco) no lado esquerdo; meia-lua de polegar no meio do lado direito
            rc = 1.0   # (banca corte r1) raio 1 mm nos 2 cantos picotados (sem canto vivo no buraco depois de aberta)
            c45 = rc * (1 - math.sqrt(0.5))
            path = [(x0, y0), (R(x1 - rc), y0), (R(x1 - c45), R(y0 + c45)), (x1, R(y0 + rc)), (x1, R(y1 - rc)), (R(x1 - c45), R(y1 - c45)), (R(x1 - rc), y1), (x0, y1)]
            Lc = (dwR - rc) + rc * math.pi / 2          # comprimento do caminho ate o fim do 1o arco
            vao = (Lc + (dh - 2 * rc) / 2 - rp, Lc + (dh - 2 * rc) / 2 + rp)
            tp.extra_cuts += picote(path, 'porta %d' % num, [(4.0, 1.0)] * 7, forca=(2, 5), vaos=[vao])
            arc = [(R(x1 + rp * math.sin(math.pi * q / 24)), R(ym - rp * math.cos(math.pi * q / 24))) for q in range(25)]
            tp.extra_cuts.append({'pts': arc, 'closed': False, 'nome': 'meia-lua de polegar da porta %d' % num})
            tp.vincos_extra.append({'id': 'DP%02d' % num, 'pts': [(x0, y0), (x0, y1)], 'reverso': True,
                                    'nota': 'dobradica da porta %d: CONTRA-VINCO (dobra para o lado impresso), de ponta a ponta (trava o rasgo); a porta abre para a esquerda' % num})
            tp.vincos_extra.append({'id': 'DM%02d' % num, 'pts': [(x1, R(ym - rp + 0.5)), (x1, R(ym + rp - 0.5))],
                                    'nota': 'vinco no diametro da meia-lua da porta %d (a aba afunda na celula ao apertar)' % num})
            from shapely.geometry import LineString as _L
            ladosp = [((x0, y0), (x1, y0), 'picote'), ((x1, y0), (x1, y1), 'picote'), ((x1, y1), (x0, y1), 'picote'), ((x0, y1), (x0, y0), 'dobradica')]
            for pa_, pb_, sub in ladosp:   # (banca arte r1/r2) faixa de 3 mm em cada lado, inclusive na dobradica; o miolo da porta fica livre
                fx = [(R(a_), R(b_)) for a_, b_ in _L([pa_, pb_]).buffer(3.0, cap_style=3).exterior.coords[:-1]]
                tp.no_art.append({'poly': fx, 'motivo': '%s da porta %d (texto/logo nao atravessa)' % (sub, num), 'tipo': 'evitar_texto', 'subtipo': sub})
            disc = [(R(x1 + (rp + 3) * math.sin(math.pi * q / 24)), R(ym - (rp + 3) * math.cos(math.pi * q / 24))) for q in range(25)]
            tp.no_art.append({'poly': disc, 'motivo': 'meia-lua de polegar da porta %d' % num, 'tipo': 'evitar_texto'})
            lista.append({'numero': num, 'poligono': rect(x0, y0, x1, y1), 'dobradica': [(x0, y0), (x0, y1)],
                          'area_numero': rect(R(x0 + 6), R(y0 + 6), R(x1 - 6), R(y1 - 6)), 'polegar': (x1, ym, rp),
                          'celula_mm': (R(cw), R(ch))})
    for a in tp.art:
        if a['panel'] == 'B':
            a['ilhas_seguras'] = True   # area segura do miolo de cada porta sai em area_segura_ilhas
            a['nota'] = ('topo da tampa: arte inteira por cima das portas; numero de cada porta dentro de parametros.portas[].area_numero; '
                         'nada de texto atravessando o picote')
            if not hh:   # (banca arte r1) sem cabecalho: logo NAO vai para o topo (cairia em cima de uma porta) -> parede frente da tampa
                a['principal'] = False
            if hh:
                y_c0 = R(oy + yb_[ny] + 3); y_c1 = R(oy + L - 3)
                a['area_logo'] = rect(R(ox + 6), y_c0, R(ox + C - 6), y_c1)
                a['nota'] += '; logo/titulo na faixa do cabecalho (atras das portas)'
    tp.portas = lista
    from shapely.geometry import Polygon as _Pn
    _na = [_Pn(n['poly']) for n in tp.no_art if len(n['poly']) > 2]
    tp.checks.append(('area_numero nao toca nenhuma area sem_arte (picote, dobradica, meia-lua)',
                      all(_Pn(d['area_numero']).intersection(g).area < 0.01 for d in lista for g in _na), True, 0))
    st.params['vincos_reversos'] = {'ids': ['DP%02d' % d['numero'] for d in lista], 'nota': 'dobradicas das portas = contra-vinco (dobram para o lado impresso); no PDF/SVG o tracado e o mesmo azul, a ficha diz o sentido'}
    tp.checks.append(('area_numero dentro da porta', all(_Pn(d['poligono']).buffer(-1.0).contains(_Pn(d['area_numero'])) for d in lista), True, 0))
    st.params['portas'] = lista
    if not hh:
        for a in tp.art:
            if a['panel'] == 'PF':
                pf = tp.panels['PF'].pts; xs_ = [p[0] for p in pf]; ys_ = [p[1] for p in pf]
                a['principal'] = True
                a['area_logo'] = rect(R(min(xs_) + 6), R(min(ys_) + 3), R(max(xs_) - 6), R(max(ys_) - 3))
                a['nota'] = 'sem cabecalho: logo na parede frente da tampa (faixa baixa: logo horizontal); o topo fica so com a arte de fundo e os numeros'
        st.params['avisos'] = ['Sem cabecalho a logo vai na parede da frente da tampa (faixa de %g mm). Para logo grande no topo use cabecalho = sim.' % R(At - 6)]
    st.params['grade'] = '%dx%d' % (nx, ny)
    st.params['cabecalho_mm'] = hh
    st.params['nota_portas'] = ('Portas fechadas = cortes abertos (picote) + vinco: NAO furam o 3D. Numero de cada porta em area_numero (de pe para quem le '
                                'a caixa de frente); a ordem em "numero" e uma sugestao embaralhada (o cliente pode trocar).')
    tp.checks.append(('portas dentro do topo da tampa', all(0 < _Pn(d['poligono']).bounds[0] and _Pn(d['poligono']).bounds[2] + d['polegar'][2] < BxT and
                                                                0 < _Pn(d['poligono']).bounds[1] and _Pn(d['poligono']).bounds[3] < ByT for d in lista), True, 0))
    tp.checks.append(('numero de portas', len(lista), n, 0))
    tp.checks.append(('meia-lua >= 1,25 mm da tira da grade (+ jogo da tampa)', mdR - rp0 - folga_ / 2 >= 1.25 - 1e-6, True, 0))
    tp.checks.append(('meia-lua >= 6 mm da dobradica da porta vizinha', mdR - rp0 + t + md >= 6.0, True, 0))
    # ---------------- GRADE (tiras encaixadas, desenho E0025)
    H = R(A - 0.5)   # (banca vinco r1) grade encosta sob a tampa: o aperto nao estoura o picote
    w = R(max(1.5, t + 1.0))
    lx = R(C - 1.0); ly = R(L - 1.0)
    px = [R(xb[i + 1] - t / 2 - 0.5) for i in range(nx - 1)]                       # cruzamentos ao longo da tira longa (origem da tira em x = 0,5)
    py = [R(yb_[j + 1] - t / 2 - 0.5) for j in range(ny - 1 + (1 if hh else 0))]   # tiras longas (inclui a que fecha o cabecalho)
    pieces = []
    if py:
        pa, hsa = _tira('tira_longa', 'Tira longa (x%d)' % len(py), 'Long strip (x%d)' % len(py), lx, H, px, w, True)
        pieces.append(pa)
    ys_toco = None
    if grande:   # a tira curta entre as 2 celulas da porta dupla comeca num toco logo antes da 1a tira longa
        toco = R(w / 2 + 1.0 + 6.0)                  # do inicio da tira ao centro da fenda (fenda + chanfro + 6 mm de cartao; banca corte r1)
        ys_toco = R(py[0] + 0.5 - toco)              # y (caixa) onde a tira curta curta comeca
        lc = R(L - 0.5 - ys_toco)
        pcs, hsc = _tira_toco('tira_curta_24', 'Tira curta da porta 24 (x1)', 'Short strip at door 24 (x1)', lc, H,
                              [R(v + 0.5 - ys_toco) for v in py], w, R(toco - w / 2 - 1.0))
    npx = len(px) - (1 if grande else 0)
    if npx:
        pb, hsb = _tira('tira_curta', 'Tira curta (x%d)' % npx, 'Short strip (x%d)' % npx, ly, H, py, w, False)
        pieces.append(pb)
    if grande:
        y_tras24 = [d for d in lista if d.get('grande')][0]['poligono'][2][1] - oy   # borda de tras da porta dupla (referencial da caixa)
        pieces.append(pcs)
        pcs.checks.append(('tira da porta 24: fenda de cima + fenda de baixo = altura', hsa + hsc, H, 0.01))
        pcs.checks.append(('parte de altura cheia da tira 24 fica >= 1 mm atras da borda de tras da porta dupla (so o toco rebaixado fica embaixo dela)',
                           (ys_toco + toco - w / 2 - 1.0) - y_tras24 >= 1.0, True, 0))
    if py and px:
        pieces[0].checks.append(('fenda de cima + fenda de baixo = altura (bordas niveladas)', hsa + hsb, H, 0.01))
    st.posicao_pecas = {
        'referencia': 'caixa montada: origem no canto interno frente-esquerda do fundo, x ao longo de C, y ao longo de L (de frente para tras), z para cima',
        'tira_longa': [{'y_centro': R(v + 0.5), 'nota': 'plano y = constante, de pe no fundo, de x = 0,5 a C - 0,5; fendas por cima'} for v in py],
        'tira_curta': [{'x_centro': R(u + 0.5), 'nota': 'plano x = constante, de pe no fundo, de y = 0,5 a L - 0,5; fendas por baixo'} for ii, u in enumerate(px) if not (grande and ii == nx - 2)],
        **({'tira_curta_24': [{'x_centro': R(px[nx - 2] + 0.5), 'y_de': ys_toco, 'y_ate': R(L - 0.5),
                               'nota': 'plano x = constante, de pe no fundo, de y = %g a L - 0,5 (toco rebaixado 4 mm junto da 1a tira longa); fendas por baixo; '
                                       'a celula dupla da porta 24 fica na frente dela (y < %g)' % (ys_toco, ys_toco)}]} if grande else {}),
        'tampa': 'veste o fundo por fora (centrada); topo da tampa em z = A + t; parametros.portas no MESMO referencial da faca da tampa no JSON (como os cortes), vista de cima, frente para baixo na faca',
        'cabecalho': ('compartimento(s) atras da ultima tira longa, sem porta (fica embaixo da faixa do logo)' if hh else 'sem cabecalho')}
    st.montagem = [
        'Vincar todas as linhas azuis das tres pecas. NAO destacar as portas: o picote (corte 4 / ponte 1) segura a porta fechada no transporte.',
        'FUNDO: levantar as 4 paredes; passar cola nas 4 abas e grudar cada uma por dentro da parede esquerda/direita.',
        'TAMPA: montar do mesmo jeito (ela e um pouco maior para vestir o fundo). Pre-dobrar a dobradica de cada porta para fora com cuidado (sem destacar).',
        'GRADE: cortar %d tira(s) longa(s) (fendas por cima) e %d tira(s) curta(s) (fendas por baixo); encaixar em cruz ate as bordas ficarem no mesmo nivel e colocar no fundo.' % (len(py), npx)
        + (' Porta 24 grande: a tira curta mais curta (com o toco rebaixado) entra na 4a posicao, com o toco virado para a FRENTE; na frente dela fica a celula dupla da porta 24.' if grande else ''),
        'Colocar 1 surpresa em cada compartimento (util aprox. %g x %g x %g mm) e vestir a tampa: cada porta fica em cima de um compartimento.' % (R(cw), R(ch), H),
        'Para abrir (cada dia): apertar a meia-lua do lado direito da porta (a abinha afunda), puxar a borda e abrir a porta para a esquerda pela dobradica.'
        + (' A porta 24 (dupla) abre para TRAS: apertar a meia-lua no meio da borda da frente e levantar. Nao empilhar peso sobre a tampa (a porta 24 cobre 2 celulas sem tira no meio).' if grande else '')]
    if max(C, L) > 260:   # (banca vinco r1)
        st.material = 'Cartao triplex 400 g na tampa (muitas portas num vao grande) e no fundo; grade em cartao 400 g'
        st.montagem.append('Caixa grande (> 260 mm): cartao 400 g na tampa para o topo picotado nao envergar.')
    if formato_porta == 'redonda':
        d0 = lista[0]; r0 = d0['circulo'][2]; rp_ = d0['polegar'][2]
        tr = [c for c in tp.extra_cuts if 'redonda' in c['nome']]
        ctr = R(sum(math.hypot(c['pts'][-1][0] - c['pts'][0][0], c['pts'][-1][1] - c['pts'][0][1]) for c in tr) / max(1, len(tr)))
        ai = math.acos((2 * r0 * r0 - rp_ * rp_) / (2 * r0 * r0)); corda = 2 * r0 * math.sin(ai)
        st.params['ficha_faca'] = ('portas redondas: fio de corte CURVO R%g (dobradeira; NAO usar fio picotador comercial) com nicks retificados de 1,0 mm apos curvar, conforme desenho (traco ~%g mm), '
                                   '1,5 mm nas pontas junto a dobradica e em cada ponta do vao da meia-lua; meia-lua R%g = fio separado, topando no circulo, com 1,5 mm entre as pontas dos fios e nick de 0,5 mm no apice; '
                                   'vinco curto na CORDA da meia-lua (%g mm); dobradica = CONTRA-VINCO RETO na corda da esquerda (%g mm), altura 0,2 mm menor que a dos vincos das paredes, de ponta a ponta. '
                                   'Borracha de extracao ao longo de todo o arco. Fibra do cartao paralela a C na tampa. '
                                   'Plotter: cortar os tracos como desenhados (sem perfil automatico), faca tangencial/oscilante; na de arrasto, 2 passadas e velocidade reduzida nos arcos R < 8.'
                                   % (round(r0, 1), round(ctr, 1), round(rp_, 1), round(corda - 1.0, 1), round(1.4142 * r0, 1)))
    else:
      st.params['ficha_faca'] = ('portas: fio de corte com entalhes (nicks) retificados de 1,0 mm conforme desenho (passo variavel; NAO usar fio picotador 4x1 comercial), '
                               '1,5 mm nas pontas; corte cruza os 2 cantos de raio 1 mm; arco da meia-lua R%g + trechos vizinhos do lado direito = um fio so com nick de 1,5 mm; '
                               'vinco curto no diametro da meia-lua; dobradica = CONTRA-VINCO (dobra para o lado impresso), altura 0,2 mm menor que a dos vincos das paredes, de ponta a ponta. '
                               'Borracha de extracao ao longo de todo o picote. Fibra do cartao paralela a C na tampa. '
                               'Plotter: perfil de picote 4/1,5 (pontas 2,0), sobrecorte 0, faca tangencial/oscilante ou 2 passadas na de arrasto.' % min(6.0, dh / 5))
    st.pieces += [tp, f] + pieces
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
