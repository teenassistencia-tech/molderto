# -*- coding: utf-8 -*-
"""E0133 - Caixa de confeitaria de cantos travados, SEM COLA (lock corner bakery box): bandeja em que a aba de cada ponta da frente e de tras
dobra por dentro da parede lateral e a lingueta em flecha sai pela fenda dela; tampa articulada na parede de tras com lingueta na frente.
C x L x A = medida interna. Cartao 300 a 400 g.
Uso: python E0133_caixa_cantos_travados.py C L A [t] [--var tampa=articulada|nao] [--var visor=nao|retangular|redondo] [--var dedo=sim|nao]"""
import math
from molderto import Structure, Piece, R, rect, rrect, circle, fillet, cli, FOLGA
from molderto_pecas import bandeja

CODE, SLUG = 'E0133', 'caixa_cantos_travados'
SIZES = [(80, 80, 35), (160, 120, 40), (200, 200, 90)]


def _dedo(pts_rect, cx, yb, r, q=2.0):
    """Parede da frente (borda livre embaixo, y = yb) com meia-lua de dedo em arco unico e quinas R q tangentes (sem microsegmentos)."""
    (x0, _), (x1, _), (_, y1), _ = pts_rect
    X = math.sqrt((r + q) ** 2 - q * q); a = math.atan2(q, X); n = max(8, int(r * (math.pi - 2 * a) / 1.2)); m = 3
    L_ = [(cx - X + q * math.sin(k / m * (math.pi / 2 - a)), yb + q - q * math.cos(k / m * (math.pi / 2 - a))) for k in range(m + 1)]
    arc = [(cx - r * math.cos(a + (math.pi - 2 * a) * k / n), yb + r * math.sin(a + (math.pi - 2 * a) * k / n)) for k in range(1, n)]
    D_ = [(2 * cx - x, y) for x, y in reversed(L_)]
    return [(R(x), R(y)) for x, y in [(x0, yb)] + L_ + arc + D_ + [(x1, yb), (x1, y1), (x0, y1)]]


def _aberto(p, r):
    """Polilinha aberta com raio r nos 2 vertices do meio (fillet trata a lista como fechada; as pontas ficam com raio 0)."""
    return fillet(p, {1: r, 2: r})


def travas(A, Hw):
    """Altura da fenda S e centros (medidos do vinco da base): 1 trava por canto ate A 60; 2 acima."""
    if A <= 60: return R(max(10.0, min(22.0, 0.4 * A))), [R(Hw / 2)]
    return R(max(14.0, min(22.0, 0.2 * A))), [R(0.27 * Hw), R(0.71 * Hw)]


def build(C, L, A, t=None, tampa='articulada', visor='nao', dedo='sim'):
    C, L, A = float(C), float(L), float(A)
    if t is None or t in ('auto', ''): t = 0.6 if max(C, L) >= 250 else 0.5 if (max(C, L) > 200 or A > 80) else 0.4      # espessura automatica
    t = float(t)
    assert tampa in ('articulada', 'nao') and visor in ('nao', 'retangular', 'redondo') and dedo in ('sim', 'nao')
    assert 70 <= C <= 320 and 70 <= L <= 300, 'C de 70 a 320 e L de 70 a 300 mm'
    assert 25 <= A <= 120, 'altura A de 25 a 120 mm'
    assert 0.35 <= t <= 0.6, 'cartao de 0,35 a 0,6 mm (300 a 400 g)'
    assert t >= 0.5 or (max(C, L) <= 200 and A <= 80), 'C ou L acima de 200, ou A acima de 80 mm: usar cartao de 0,5 a 0,6 mm (350 a 400 g)'
    assert not (tampa == 'nao' and visor != 'nao'), 'visor so com tampa articulada'
    if tampa == 'nao': dedo = 'nao'
    grande = tampa == 'articulada' and (max(C, L) > 150 or A > 60)        # abas de po nas laterais (batente da tampa, igual E0056)
    if visor != 'nao': assert min(C, L) >= 80, 'visor: C e L a partir de 80 mm'
    st = Structure(CODE, SLUG, 'Caixa de confeitaria de cantos travados (sem cola)' if tampa != 'nao' else 'Bandeja de cantos travados (sem cola)',
                   'Lock corner bakery box (glueless, hinged lid)' if tampa != 'nao' else 'Lock corner tray (glueless)', 'Alimentos',
                   'lock corner bakery box: bandeja de 4 cantos com aba interna e lingueta em flecha na fenda da lateral, sem cola' + ('; tampa articulada com lingueta' if tampa != 'nao' else ''),
                   {'C': C, 'L': L, 'A': A}, t, 'Cartao triplex/duplex ' + ('300 a 350 g' if t < 0.5 else '350 a 400 g' if t < 0.6 else '400 g') + ', fibra paralela ao C (alimento: cartao proprio para contato ou forminhas)',
                   {'tampa': tampa, 'visor': visor, 'dedo': dedo},
                   ['Vincar todas as linhas azuis e abrir as fendas das laterais com a unha.'] +
                   (['Visor: colar o acetato (janela + 8 mm de sobra em volta) por dentro da tampa antes de montar.'] if visor != 'nao' else []) +
                   ['Levantar a parede da frente e a de tras; dobrar as abas de canto para dentro e deixar meio abertas (uns 45 graus).',
                    'Levantar a lateral por FORA das abas, ainda inclinada, e passar a ponta em flecha pela fenda, de dentro para fora: um gancho e depois o outro.' + (' Primeiro a flecha de BAIXO, depois a de cima.' if A > 60 else ''),
                    'Endireitar a lateral e a parede ate 90 graus, conferir que os 2 ganchos abriram por fora e deitar a ponta rente a lateral. Repetir nos 4 cantos. Nao usa cola.'] +
                   (['Dobrar as 2 abas de po (topo das laterais) para dentro, na horizontal.'] if grande else []) +
                   (['Fechar a tampa e encaixar a lingueta dela por dentro da parede da frente.' + (' Para abrir, puxar pelo recorte de dedo.' if dedo == 'sim' else '')] if tampa != 'nao' else []) +
                   (['Caixa grande: usar 400 g (t 0,6) e disco/base rigida; carregar por baixo. Peso maximo: confirmar em prototipo.'] if max(C, L) >= 250 else []))
    pc = Piece('caixa', 'Caixa' if tampa != 'nao' else 'Bandeja', 'Box' if tampa != 'nao' else 'Tray')
    Bx, By, Hw, _g = bandeja(pc, C, L, A, t, up_paredes=(0, 0, -1), nome_base=('Fundo (por baixo)', 'Base (underside)'))
    pc.glue = []; pc.no_art = []
    # ---------- cantos travados ----------
    S, cs = travas(A, Hw)
    ys = 14.0                                      # fenda a 14 mm da quina
    nk = R(S - 1.0); hd = R(S + 5.0)               # pescoco e cabeca da flecha (cabeca 2,5 mm maior que a fenda em cada ponta)
    ub = R(ys - 1.2); us = R(ys + t + 0.8)         # ombro do corpo (fica dentro) / ombro dos ganchos (fica fora)
    hl = 9.0                                       # comprimento da cabeca
    c0 = 3.0; ct = R(Hw - (t + 2.0))               # aba comeca 3 acima do vinco da base e para abaixo do topo
    rl = R(ub * math.tan(math.radians(10)))
    al = 2.1                                       # alivio de 45 graus da fenda (3 mm)
    heads = []; sangs = {}
    for wall, ysg, y_h in (('PF', -1, 0.0), ('PV', 1, By)):
        for end, xsg, x_h, tgt in (('E', -1, t, 'PE'), ('D', 1, Bx - t, 'PD')):
            loc = [(0, c0), (ub, c0 + rl)]; rad = {}
            loc[1] = (ub, c0 + rl); rad[1] = 1.5
            for c in cs:
                i = len(loc)
                loc += [(ub, c - nk / 2), (us, c - nk / 2), (us, c - hd / 2), (R(us + 2.0), c - hd / 2), (R(us + hl), c - hd / 2 + 4.5),
                        (R(us + hl), c + hd / 2 - 4.5), (R(us + 2.0), c + hd / 2), (us, c + hd / 2), (us, c + nk / 2), (ub, c + nk / 2)]
                for k in (0, 1, 8, 9): rad[i + k] = 1.0
                rad[i + 2] = rad[i + 7] = 0.6; rad[i + 3] = rad[i + 6] = 1.5; rad[i + 4] = rad[i + 5] = 2.0
            loc += [(ub, R(ct - 2.0)), (0, ct)]; rad[len(loc) - 2] = 1.5
            loc = fillet(loc, rad)
            T = lambda q: [(R(x_h + xsg * a), R(y_h + ysg * b)) for a, b in q]
            pid = 'C' + wall[1] + end
            p = pc.panels[pid]
            p.pt, p.en, p.role = 'Aba de canto (por dentro)', 'Corner flap (inside)', 'lock'
            p.pts = T(loc); p.axis = [(x_h, R(y_h + ysg * c0)), (x_h, R(y_h + ysg * ct))]
            p.label_rel = None; p.label_w = ub
            pc.no_art.append({'poly': p.pts, 'motivo': 'aba de canto escondida por dentro da lateral (so a ponta em flecha aparece por fora)', 'tipo': 'escondido_aceita_sangria'})
            for j, c in enumerate(cs):
                vis = T([(ys, c - hd / 2), (us + hl, c - hd / 2), (us + hl, c + hd / 2), (ys, c + hd / 2)])
                heads.append((pid, tgt, vis))
                if j == 0: sangs[pid] = T([(ys - 3, cs[0] - hd / 2 - 3), (us + hl + 3, cs[0] - hd / 2 - 3), (us + hl + 3, cs[-1] + hd / 2 + 3), (ys - 3, cs[-1] + hd / 2 + 3)])
                # fenda na lateral (corte simples vertical + alivios 45 graus para o lado do meio da parede)
                sg = 1 if wall == 'PF' else -1
                y0 = R((0.0 if wall == 'PF' else By) + sg * ys)
                X = lambda h: R(-h) if tgt == 'PE' else R(Bx + h)
                fend = [(X(c - S / 2 - al), R(y0 + sg * al)), (X(c - S / 2), y0), (X(c + S / 2), y0), (X(c + S / 2 + al), R(y0 + sg * al))]
                fend = _aberto(fend, 1.0)
                pc.extra_cuts.append({'pts': fend, 'closed': False, 'nome': 'fenda da trava'})
                fx = sorted((X(c - hd / 2 - 1.0), X(c + hd / 2 + 1.0)))
                fy = sorted((R(y0 - sg * 1.0), R(y0 + sg * (us - ys + hl + 1.0))))
                pc.no_art.append({'poly': rect(fx[0], fy[0], fx[1], fy[1]), 'motivo': 'fenda da trava e ponta da flecha deitada por fora (so cor)', 'tipo': 'evitar_texto'})
    pc.so_cor += ['CFE', 'CFD', 'CVE', 'CVD']
    pc.so_cor_info = {}
    for pid, tgt, vis in heads:
        inf = pc.so_cor_info.setdefault(pid, {'cor_de': tgt, 'regra_cor': 'so a ponta em flecha aparece, por FORA da lateral, na cor dela; o resto da aba fica escondido por dentro', 'visivel': vis, 'poligono_sangria': sangs[pid]})
        if inf['visivel'] is not vis:             # 2 travas: retangulo que junta as 2 pontas
            xs = [q[0] for q in inf['visivel'] + vis]; yy = [q[1] for q in inf['visivel'] + vis]
            inf['visivel'] = rect(min(xs), min(yy), max(xs), max(yy))
    # ---------- tampa ----------
    yH = R(By + Hw); Tk = 0.0; dd = 0.0
    if tampa == 'articulada':
        Dl = R(L); yT = R(yH + Dl)
        pc.add('T', 'Tampa', 'Lid', 'face', rect(0, yH, Bx, yT), 'PV', [(R(t + 1.0), yH), (R(Bx - t - 1.0), yH)], 90)
        Tk = R(max(10.0, min(20.0, 0.6 * Hw)) if A <= 60 else max(15.0, min(30.0, 0.3 * Hw)))
        e = R(1.5 * t + FOLGA); rk = min(0.6 * Tk, Bx * 0.15)
        tk = fillet([(e, yT), (Bx - e, yT), (Bx - e - 1.0, yT + Tk), (e + 1.0, yT + Tk)], {2: rk, 3: rk})
        pc.add('LG', 'Lingueta', 'Tuck flap', 'tuck', tk, 'T', [(e, yT), (Bx - e, yT)], 90)
        pc.no_art.append({'poly': tk, 'motivo': 'aba escondida (lingueta entra na caixa)', 'tipo': 'escondido_aceita_sangria'})
        mv = R(max(21.0, 0.2 * min(Bx, Dl)))
        if grande:
            dd = R(max(15.0, min(35.0, mv - 3.0, 0.25 * C))); sb = R(t + 2.0); sf = R(2 * t + 2.5); c = R(min(8.0, 0.4 * dd)); Hl = R(Hw - t)
            pc.panels['PE'].pts = rect(-Hl, 0, 0, By); pc.panels['PD'].pts = rect(Bx, 0, R(Bx + Hl), By)
            for k, par, xw, sg in (('APE', 'PE', -Hl, -1), ('APD', 'PD', R(Bx + Hl), 1)):
                pts = fillet([(xw, sf), (xw, R(By - sb)), (R(xw + sg * dd), R(By - sb - c)), (R(xw + sg * dd), R(sf + c))], {2: 2.0, 3: 2.0})
                pc.add(k, 'Aba de po (batente da tampa)', 'Dust flap (lid stop)', 'flap', pts, par, [(xw, sf), (xw, R(By - sb))], 90)
                pc.no_art.append({'poly': pts, 'motivo': 'aba de po escondida sob a tampa', 'tipo': 'escondido_aceita_sangria'})
        if visor != 'nao':
            vp = circle(Bx / 2, yH + Dl / 2, min(Bx, Dl) / 2 - mv) if visor == 'redondo' else rrect(mv, yH + mv, Bx - mv, yT - mv, 4.0)
            pc.extra_cuts.append({'pts': vp, 'closed': True, 'nome': 'visor'})
            pc.no_art.append({'poly': vp, 'motivo': 'visor (abertura; acetato colado por dentro com 8 mm de sobra)', 'tipo': 'proibido', 'sangria_entra': True})
        pc.art.append({'panel': 'T', 'up3d': (0, 1, 0), 'principal': visor == 'nao', 'nota': 'TAMPA: texto de pe para quem olha a caixa pela frente' + ('; com visor: so nas faixas em volta da janela' if visor != 'nao' else '')})
        pc.checks += [('tampa = L', Dl, L, 0.01), ('lingueta da tampa = vao interno - 2 folgas', R(Bx - 2 * e), C - 2 * FOLGA, 0.01)]
    if dedo == 'sim':
        p = pc.panels['PF']; r = R(min(12.0, 0.12 * Bx + 4, 0.4 * Hw, Tk - 4.0))
        p.cover = p.pts; p.pts = _dedo(rect(t, -Hw, Bx - t, 0), Bx / 2, -Hw, r)
        pc.no_art.append({'poly': [(R(Bx / 2 + (r + 0.5) * math.cos(k * math.pi / 20)), R(-Hw + (r + 0.5) * math.sin(k * math.pi / 20))) for k in range(21)], 'motivo': 'recorte de dedo', 'tipo': 'proibido', 'sangria_entra': True})
        for n in pc.no_art:
            if 'lingueta entra na caixa' in n['motivo']: n['motivo'] = 'lingueta escondida, menos a meia-lua atras do recorte de dedo'
        pc.so_cor.append('LG')
        pc.so_cor_info['LG'] = {'cor_de': 'T', 'visivel': rect(Bx / 2 - r - 2, yT, Bx / 2 + r + 2, yT + r), 'poligono_sangria': rect(Bx / 2 - r - 5, yT, Bx / 2 + r + 5, yT + r + 3),
                                'regra_cor': 'aparece pelo recorte de dedo da frente: so cor, sem texto'}
        if visor != 'nao':            # logo principal centrada entre o dedo e o vinco da base
            w = min(Bx - 2 * t - 8, 4 * (Hw - r - 6.7))
            pc.art[1]['area_logo'] = rect(Bx / 2 - w / 2, -Hw + r + 3.6, Bx / 2 + w / 2, -3.1)
    fr = pc.art[1]; fr['principal'] = tampa == 'nao' or visor != 'nao'
    fr['nota'] = 'PAREDE DA FRENTE' + (' (face principal da logo)' if fr['principal'] else '')
    pc.art[0]['nota'] = 'face de BAIXO (externa)'
    wl = R(By - 2 * (us + hl + 5.0))                  # lateral: logo so entre as pontas das flechas
    if wl >= 15:
        for a in pc.art:
            if a['panel'] in ('PE', 'PD'):
                h2 = min(Hw - 8.0, wl); xm = -Hw / 2 if a['panel'] == 'PE' else Bx + Hw / 2
                a['area_logo'] = rect(xm - h2 / 2, By / 2 - wl / 2, xm + h2 / 2, By / 2 + wl / 2)
                a['nota'] = 'LATERAL: logo/texto entre as 2 pontas de trava (area_logo); nas pontas e atras delas, so cor'
    if tampa == 'articulada': pc.panels['T'].label_dy = 12.0 if visor == 'nao' else -(Dl / 2 - 8.0)
    else: pc.panels['PF'].label_dy = 8.0
    for k in ('PE', 'PD'): pc.panels[k].label_dy = 9.0
    st.params['nota_arte'] = 'a arte nao registra nas 4 quinas verticais nem entre a ponta da flecha e a lateral: usar cor chapada ou padrao sem registro'
    if tampa == 'articulada': pc.box['faces'] = ['z0', 'z1', 'x0', 'x1', 'y0', 'y1']
    f_top = R(min(abs(R(Hw - (t if grande else 0) - (cs[-1] + S / 2 + al))), 99)); f_bot = R(cs[0] - S / 2 - al)
    pc.checks += [('ganchos passam da fenda em 2,5 mm por ponta', R((hd - S) / 2), 2.5, 0.01),
                  ('folga do pescoco na fenda = 0,5 mm por ponta', R((S - nk) / 2), 0.5, 0.01),
                  ('fenda a pelo menos 5 mm do vinco da base', min(f_bot, 5.0), 5.0, 0.01), ('fenda a pelo menos 4,9 mm do topo da lateral (vinco da aba de po)', min(f_top, 4.9), 4.9, 0.01)]
    if len(cs) == 2: pc.checks.append(('ponte entre as 2 cabecas >= 6 mm', min(R(cs[1] - cs[0] - hd), 6.0), 6.0, 0.01))
    b = pc.bounds()
    top = [(By, yH, '%g' % Hw)] + ([(yH, yT, '%g' % Dl), (yT, R(yT + Tk), '%g' % Tk)] if tampa != 'nao' else [])
    pc.cotas_v = [(-Hw, 0, '%g' % Hw), (0, By, '%g' % By)] + top
    st.params.update({'sem_cola': True, 'travas_por_canto': len(cs), 'fenda_mm': S, 'cabeca_da_flecha_mm': hd, 'fenda_distancia_da_quina_mm': ys, 'abas_de_po': 'sim' if grande else 'nao',
                      'medida_externa_mm': '%g x %g x %g' % (R(C + 6 * t), R(L + 2 * t), R(A + t * (2 if tampa != 'nao' else 1))),
                      'ordem_dobra': ['PF', 'PV', 'CFE', 'CFD', 'CVE', 'CVD', 'PE', 'PD'] + (['APE', 'APD'] if grande else []) + (['T', 'LG'] if tampa != 'nao' else []),
                      'nota_3d': 'abas C**: corpo por dentro da lateral; ponta em flecha (visivel_so_cor.visivel) por FORA da lateral, 1 espessura para fora'})
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
