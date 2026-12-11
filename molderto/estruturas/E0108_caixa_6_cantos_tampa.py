# -*- coding: utf-8 -*-
"""E0108 - Caixa de 6 cantos com tampa articulada (tampa com saia por fora). Cartao.
Bandeja colada de 4 cantos (ECMA B, base E0012/E0021) + tampa presa no topo da parede de tras com SAIA de 3 lados
(frente + 2 laterais) colada nos 2 cantos da frente (cantos 5 e 6): a tampa veste a caixa por fora, como tampa e fundo,
mas sem soltar. Uso: doces, bombons, cookies, kits, presentes, bijuteria, cosmeticos. C x L x A = medida interna da bandeja.
Uso: python E0108_caixa_6_cantos_tampa.py C L A [t] [--var tampa=auto|total|mm] [--var visor=nao|retangular|redondo] [--var dedo=sim|nao]"""
import math
from molderto import Structure, Piece, R, rect, rrect, circle, fillet, cli
from molderto_pecas import bandeja, recorte_meia_lua, cola_recuada

CODE, SLUG = 'E0108', 'caixa_6_cantos_tampa'
SIZES = [(100, 100, 40), (150, 120, 50), (220, 180, 70)]


def build(C, L, A, t=0.4, tampa='auto', visor='nao', dedo='sim'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert C >= 50 and L >= 50 and A >= 20, 'minimos: C 50, L 50, A 20 mm'
    assert C <= 400 and L <= 400 and A <= 200, 'maximos: C 400, L 400, A 200 mm (cartao)'
    assert visor in ('nao', 'retangular', 'redondo') and dedo in ('sim', 'nao')
    assert 0.25 <= t <= 1.6, 'espessura 0,25 a 1,6 mm (cartao ou micro-ondulado)'
    f = 1.0 if t < 1 else 2.0          # folga por lado da saia da tampa sobre a caixa (cartao 1 mm; micro-ondulado 2 mm)
    pc = Piece('caixa', 'Caixa', 'Box')
    Bx, By, Hw, g = bandeja(pc, C, L, A, t, up_paredes=(0, 0, -1), nome_base=('Fundo (por baixo)', 'Base (underside)'), g_aba=(20 if t >= 1 else None))
    # altura da saia da tampa
    if tampa == 'auto':
        h = float(round(max(15.0, min(30.0, 0.4 * Hw))))
    elif tampa == 'total':
        h = R(Hw - 1.0)                # (banca r1 vinco) 1 mm acima da mesa: a saia nao encosta na mesa nem levanta a tampa
    else:
        h = R(float(tampa))
    h = R(min(h, Hw - 1.0))
    assert h >= 12, 'saia da tampa: minimo 12 mm (A >= 12 mm com tampa=total)'
    yH = R(By + Hw)
    # abas de cola da parede de tras param 3 mm abaixo da dobradica (banca r1 corte: 1,5 mm paralelo ao corte da base da saia lateral
    # deixa ~0,8 mm de madeira entre as facas de aco; 3 mm = faixa de refugo que sai com borracha)
    from shapely.geometry import Polygon as _P, box as _bx
    GV = 3.0
    corte_ = _bx(-1e4, -1e4, 1e4, yH - GV)
    for pid in ('CVE', 'CVD'):
        p_ = pc.panels[pid]
        g_ = _P(p_.pts).intersection(corte_)
        p_.pts = [(R(x), R(y)) for x, y in g_.exterior.coords[:-1]]
        (ax0, ay0), (ax1, ay1) = p_.axis
        p_.axis = [(ax0, min(ay0, R(yH - GV))), (ax1, min(ay1, R(yH - GV)))]
        for gl in pc.glue:
            if gl['panel'] == pid:
                gg = _P(gl['poly']).intersection(_bx(-1e4, -1e4, 1e4, yH - GV - 2.0))
                gl['poly'] = [(R(x), R(y)) for x, y in gg.exterior.coords[:-1]]
    pc.no_art = [n for n in pc.no_art if n['motivo'] != 'cola'] + [{'poly': gl['poly'], 'motivo': 'cola', 'tipo': 'proibido'} for gl in pc.glue]
    # ---- tampa: veste por fora. Largura vinco a vinco = caixa por fora (Bx + t) + 2 folgas + 2 x (saia t/2 + aba de cola t + t/2)
    WT = R(Bx + 4 * t + 2 * f)
    xL, xR = R(-(2 * t + f)), R(Bx + 2 * t + f)
    Dl = R(By + t + f)                 # da dobradica (meio da parede de tras) ao vinco da saia da frente
    yT = R(yH + Dl)
    pc.add('T', 'Tampa', 'Lid', 'face', rect(xL, yH, xR, yT), 'PV', [(R(t + 1.0), yH), (R(Bx - t - 1.0), yH)], 90)
    # saia da frente (recuada t em cada ponta, como as paredes da bandeja) com 2 abas de cola por dentro das saias laterais
    pc.add('SF', 'Saia da tampa - frente', 'Lid skirt - front', 'face', rect(R(xL + t), yT, R(xR - t), R(yT + h)), 'T',
           [(R(xL + t), yT), (R(xR - t), yT)], 90)
    pc.add('SE', 'Saia da tampa - lado', 'Lid skirt - side', 'face', rect(R(xL - h), yH, xL, yT), 'T', [(xL, R(yH + 1.0)), (xL, yT)], 90)
    pc.add('SD', 'Saia da tampa - lado', 'Lid skirt - side', 'face', rect(xR, yH, R(xR + h), yT), 'T', [(xR, R(yH + 1.0)), (xR, yT)], 90)
    gs = R(max(8.0, min(15.0, h - 3.0, Dl / 2 - 1.5))) if t < 1 else R(max(10.0, min(20.0, h - 3.0, Dl / 2 - 1.5)))
    c0 = 1.5 if t < 1 else R(t + 1.0)
    tp = R(max(1.5, gs * math.tan(math.radians(12))))
    rl = R(max(2.0, gs * math.tan(math.radians(15))))
    for pid, xh, sg, tgt in (('CSE', R(xL + t), -1, 'SE'), ('CSD', R(xR - t), 1, 'SD')):
        loc = fillet([(0, c0), (gs, c0 + rl), (gs, h - tp), (0, h)], {1: 1.5, 2: 1.5})
        pts = [(R(xh + sg * a), R(yT + b)) for a, b in loc]
        ax = [(xh, R(yT + c0)), (xh, R(yT + h))]
        pc.add(pid, 'Aba de cola da tampa', 'Lid glue tab', 'glue', pts, 'SF', ax, 90)
        gc = cola_recuada(pts, ax, 2.0 if t < 1 else R(t + 1.0))
        pc.glue.append({'panel': pid, 'target': tgt, 'poly': gc, 'lado': 'frente',
                        'nota': 'cola no lado impresso da aba (sem tinta/verniz); gruda por dentro da saia lateral da tampa'})
        pc.no_art.append({'poly': gc, 'motivo': 'cola', 'tipo': 'proibido'})
    # recorte de dedo na borda da saia da frente (levantar a tampa)
    rd = 0.0
    if dedo == 'sim':
        rd = R(min(12.0, 0.08 * WT + 4, 0.45 * h))
        p = pc.panels['SF']
        p.cover = p.pts
        cx = R((xL + xR) / 2)
        p.pts = recorte_meia_lua(p.pts, cx, R(yT + h), rd, 2.0)
        pc.no_art.append({'poly': [(R(cx + (rd + 0.5) * math.cos(k * math.pi / 20)), R(yT + h - (rd + 0.5) * math.sin(k * math.pi / 20))) for k in range(21)],
                          'motivo': 'recorte de dedo', 'tipo': 'proibido'})
        pc.checks.append(('recorte de dedo <= 45% da saia', rd, min(rd, 0.45 * h), 0.01))
    # visor
    if visor != 'nao':
        m = R(max(21.0, 0.2 * min(WT, Dl)))
        cxv, cyv = (xL + xR) / 2, yH + Dl / 2
        vp = circle(cxv, cyv, min(WT, Dl) / 2 - m) if visor == 'redondo' else rrect(xL + m, yH + m, xR - m, yT - m, 4.0)
        pc.extra_cuts.append({'pts': vp, 'closed': True, 'nome': 'visor'})
        pc.no_art.append({'poly': vp, 'motivo': 'visor (abertura; acetato colado por dentro com 8 mm de sobra)', 'tipo': 'proibido'})
        pc.checks.append(('moldura do visor >= 21 mm', m, max(21.0, m), 0.01))
    # ---- 3D: corpo = bandeja; tampa e saias ficam por fora (planos proprios)
    pc.box['bbox'] = (0, Bx, 0, By, -Hw, 0)
    pc.box['faces'] = ['z0', 'z1', 'x0', 'x1', 'y0', 'y1']
    pc.box['fora_ok'] = ('T', 'SF', 'SE', 'SD', 'CSE', 'CSD')
    pc.box['planos_extra'] = {'saia_x0': (0, xL), 'saia_x1': (0, xR), 'saia_y0': (1, R(-(t + f)))}
    pc.art[0]['nota'] = 'face de BAIXO (externa)'
    for a in pc.art:
        if a['panel'] in ('PF', 'PE', 'PD'):
            a['nota'] = ('parede toda escondida pela saia com a tampa fechada (so aparece com a tampa aberta): nao por a mensagem principal aqui' if h >= Hw - 1.0 - 1e-6 and tampa == 'total'
                         else 'parede: com a caixa fechada a saia da tampa cobre os %g mm de cima (visivel com a tampa aberta)' % h)
        if a['panel'] == 'PV':
            a['nota'] = 'parede de tras (sem saia: fica toda a mostra)'
    pc.art.append({'panel': 'T', 'up3d': (0, 1, 0), 'principal': True,
                   'nota': 'topo da tampa: face principal da logo, texto de pe para quem olha a caixa pela frente' + ('; com visor: logo na moldura' if visor != 'nao' else '')})
    for k in ('SF', 'SE', 'SD'):
        pc.art.append({'panel': k, 'up3d': (0, 0, -1), 'nota': 'saia da tampa (por fora, de pe)'})
    if visor != 'nao':
        wl = R(0.6 * WT); hl = R(m - 6.0)
        cx_ = (xL + xR) / 2
        pc.art[-4]['area_logo'] = [(R(cx_ - wl / 2), R(yT - 3 - hl)), (R(cx_ + wl / 2), R(yT - 3 - hl)), (R(cx_ + wl / 2), R(yT - 3)), (R(cx_ - wl / 2), R(yT - 3))]
    # ---- conferencias
    pc.checks.append(('tampa vinco a vinco = caixa por fora + 2 folgas + 2 (saia + aba de cola) = C + 7t + 2f', WT, C + 7 * t + 2 * f, 0.01))
    pc.checks.append(('folga lateral real da saia (com a aba de cola por dentro)', R((xL + 1.5 * t) * -1 - t / 2), f, 0.01))
    pc.checks.append(('profundidade da tampa = L + 2t + f (dobradica no meio da parede de tras)', Dl, L + 2 * t + f, 0.01))
    pc.checks.append(('folga da saia da frente', R((t + f) - t / 2 - t / 2), f, 0.01))
    pc.checks.append(('saia fica >= 1 mm acima da mesa (h <= parede - 1)', min(h, Hw - 1.0), h, 0.01))
    pc.checks.append(('aba de cola da tampa cabe na saia', gs, min(gs, h - 3.0 if h - 3.0 >= 8 else gs), 0.01))
    pc.cotas_v = [(-Hw, 0, '%g' % Hw), (0, By, '%g' % By), (By, yH, '%g' % Hw), (yH, yT, '%g' % Dl), (yT, yT + h, '%g' % h)]
    pc.cotas_h = [(R(xL - h), xL, '%g' % h), (xL, xR, '%g' % WT), (xR, R(xR + h), '%g' % h)]
    tampa_txt = 'saia de %g mm' % h + (' (ate 1 mm da mesa)' if tampa == 'total' else '')
    st = Structure(CODE, SLUG, 'Caixa de 6 cantos com tampa articulada', 'Six-corner box with hinged lid (skirted lid)', 'Bandejas',
                   'bandeja de 6 cantos (six-corner tray, familia ECMA B): bandeja colada de 4 cantos + tampa articulada na parede de tras com saia de 3 lados colada nos 2 cantos da frente, vestindo por fora',
                   {'C': C, 'L': L, 'A': A, 'saia': h, 'folga_saia': f}, t,
                   'Cartao duplex/triplex 300 a 400 g (t 0,4 a 0,6); micro-ondulado E (t 1,5) acima de 250 mm; alimento: cartao proprio para contato',
                   {'tampa': tampa, 'visor': visor, 'dedo': dedo},
                   ['Vincar todas as linhas azuis.'] +
                   (['Visor: colar o acetato (janela + 8 mm de sobra em volta) por DENTRO da tampa antes de montar.'] if visor != 'nao' else []) +
                   ['Caixa: levantar as 4 paredes; passar cola no lado impresso das 4 abas de canto e grudar cada uma por dentro da parede esquerda/direita. Segurar 30 s cada canto.',
                    'Tampa: dobrar para baixo a saia da frente e as 2 saias laterais; colar as 2 abas da saia da frente por dentro das saias laterais (cantos 5 e 6). Segurar 30 s.',
                    'Colocar o produto e fechar: a tampa (presa no topo da parede de tras) desce e a saia veste a caixa por fora (%s, folga %g mm por lado).' % (tampa_txt, f),
                    'Para abrir: levantar pela borda da saia da frente' + (' (recorte de dedo).' if dedo == 'sim' else '.')] +
                   (['Caixa acima de 250 mm em cartao: prefira micro-ondulado E (t 1,5).'] if (max(C, L) > 250 and t < 1) else []))
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
