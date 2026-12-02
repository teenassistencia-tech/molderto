# -*- coding: utf-8 -*-
"""E0091 - Caixa de portas duplas (tampa de 2 portas que se encontram no meio). Cartao.
Bandeja de 4 cantos colados (ECMA B) + 2 portas articuladas no topo da parede da frente e da parede de tras, cada uma
com 2 abas de ponta que descem por dentro das laterais. Fecho: lingueta da porta da frente que entra na fenda da porta
de tras (sem cola, abre e fecha) ou fita passada por 1 furo em cada porta (laço por cima).
C x L x A = medida INTERNA (C = comprimento das portas / dobradicas; L = profundidade dividida pelas 2 portas).
Presente, panetone, kit, doces, cosmetico, roupa de bebe.
Visor (variacao 02/12 05h17): janela na porta da frente com acetato colado por dentro; a logo principal passa para a porta de tras.
Uso: python E0091_caixa_portas_duplas.py C L A [t] [--var fecho=lingueta|fita] [--var visor=nao|retangular|redondo]"""
import math
from shapely.geometry import Polygon
from molderto import Structure, Piece, R, rect, rrect, fillet, circle, cli
from molderto_pecas import bandeja

CODE, SLUG = 'E0091', 'caixa_portas_duplas'
SIZES = [(100, 100, 50), (200, 140, 70), (300, 220, 100)]
GAP = 0.8     # folga total entre as 2 portas no meio (0,4 cada)


def build(C, L, A, t=0.45, fecho='lingueta', visor='nao'):
    assert fecho in ('lingueta', 'fita'), 'fecho = lingueta ou fita'
    assert visor in ('nao', 'retangular', 'redondo'), 'visor = nao, retangular ou redondo'
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert 60 <= C <= 350 and 65 <= L <= 300 and 25 <= A <= 150, 'C 60 a 350, L 65 a 300, A 25 a 150 mm'
    assert 0.3 <= t <= 0.7, 'espessura 0,3 a 0,7 mm (cartao 250 a 450 g)'
    st = Structure(CODE, SLUG, 'Caixa de portas duplas (tampa de 2 portas)', 'Double door box (two-flap lid)', 'Formatos especiais',
                   'bandeja colada de 4 cantos (ECMA B) + 2 portas articuladas nas paredes da frente e de tras, abas de ponta por dentro das laterais',
                   {'C': C, 'L': L, 'A': A}, t, 'Cartao duplex/triplex 300 a 400 g (C ate 200: 300 g; acima: 350 a 400 g)', ({'fecho': fecho} if visor == 'nao' else {'fecho': fecho, 'visor': visor}),
                   ['Vincar todas as linhas azuis (fibra do cartao no sentido de C, paralela as dobradicas das portas).',
                    'Levantar as 4 paredes e colar as 4 abas de canto (lado impresso) por dentro das laterais. Segurar 30 s cada canto.',
                    'Encher a caixa.',
                    'Fechar primeiro a porta de TRAS: dobrar as 2 abas de ponta para baixo e baixar a porta, as abas entram por dentro das laterais.',
                    'Fechar a porta da FRENTE do mesmo jeito.'])
    pc = Piece('caixa', 'Caixa', 'Box')
    Bx, By, Hw, g = bandeja(pc, C, L, A, t, up_paredes=(0, 0, -1), nome_base=('Fundo (por baixo)', 'Base (underside)'))
    D = R(By / 2.0 - GAP / 2.0)                       # profundidade de cada porta (dobradica ao meio)
    hf = R(min(max(0.4 * A, 12.0), 25.0, A - 6.0))   # altura das abas de ponta
    e1 = R(g + 2.0)                                   # aba de ponta comeca depois da aba de cola do canto (+2 mm)
    e2 = 2.0                                          # e termina 2 mm antes da borda livre da porta (diagonal de 1,5 ate a borda: sobra 0,5 reta)
    ch = R(max(2.0, min(0.6 * hf, 10.0, (D - e1 - e2 - 8.0) / 2.0)))   # chanfro de entrada das abas (caixa pequena: chanfro menor, min 2)
    assert D - e1 - e2 - 2 * ch >= 7.99, 'caixa rasa/estreita demais para as abas de ponta das portas'
    x0, x1 = t, R(Bx - t)
    xi = R(1.5 * t + 0.5)                             # (banca vinco) vinco da aba de ponta recuado: folga ~0,5 mm contra a lateral
    # portas: DF no topo da parede da frente (faca: y < -Hw), DV no topo da parede de tras (y > By + Hw)
    yF0 = -Hw; yF1 = R(-Hw - D)
    yV0 = R(By + Hw); yV1 = R(By + Hw + D)
    # (banca vinco) a porta passa por cima da borda das laterais (ate x = 0 / Bx) fora das abas de ponta: apoio da porta
    # (banca corte) passagem porta -> vinco da aba em diagonal (1,5 mm), nao degrau reto: refugo ~83 graus com o chanfro da aba
    door_loc = [(x0, 0), (0, 2.0), (0, e1 - 1.5), (xi, e1), (xi, D - e2), (0, D - e2 + 1.5), (0, D),
                (Bx, D), (Bx, D - e2 + 1.5), (Bx - xi, D - e2), (Bx - xi, e1), (Bx, e1 - 1.5), (Bx, 2.0), (x1, 0)]
    for door, wall, ysg, yh, nm in (('DF', 'PF', -1, yF0, ('Porta da frente', 'Front door')), ('DV', 'PV', 1, yV0, ('Porta de trás', 'Back door'))):
        pts = [(R(x), R(yh + ysg * u)) for x, u in door_loc]
        if ysg < 0: pts = pts[::-1]
        dp = pc.add(door, nm[0], nm[1], 'face', pts, wall, [(x0, yh), (x1, yh)], 90)
        dp.cover = rect(0, min(yh, yh + ysg * D), Bx, max(yh, yh + ysg * D))   # vao de xi sobre as abas de ponta = folga da aba (a lateral fecha por baixo)
    # abas de ponta (trapezio com chanfro de entrada, cantos R 1,5), vinco em x = xi
    for door, ysg, yh in (('DF', -1, yF0), ('DV', 1, yV0)):
        for end, xsg, xh in (('E', -1, xi), ('D', 1, R(Bx - xi))):
            ya, yb = yh + ysg * e1, yh + ysg * (D - e2)
            loc = [(0, ya), (hf, ya + ysg * ch), (hf, yb - ysg * ch), (0, yb)]
            loc = fillet(loc, {1: 1.5, 2: 1.5})
            pts = [(R(xh + xsg * a), R(b)) for a, b in loc]
            pid = 'A' + door[1] + end
            pc.add(pid, 'Aba de ponta', 'End flap', 'tab', pts, door, [(xh, R(ya)), (xh, R(yb))], 90)
            pc.no_art.append({'poly': pts, 'motivo': 'aba de ponta escondida (por dentro da lateral)', 'tipo': 'escondido_aceita_sangria'})
    xc = R(Bx / 2.0)
    if fecho == 'lingueta':
        w = R(min(max(0.25 * C, 22.0), 45.0))         # largura da lingueta
        s = 12.0                                      # fenda a 12 mm da borda livre da porta de tras
        tip = 6.0                                     # (banca vinco) ponta que entra na fenda, dobra num meio vinco
        P1 = R(GAP + s)                               # meio vinco da lingueta = sobre a fenda
        P = R(P1 + tip)
        rt = 2.5
        # base da lingueta com raio interno R1 contra a borda da porta (banca corte)
        arcE = [(-w / 2 - 1 + math.cos(a_), 1 + math.sin(a_)) for a_ in [math.radians(-90 + 90 * k / 6) for k in range(7)]]
        arcD = [(-x_, y_) for x_, y_ in arcE[::-1]]
        loc1 = arcE + [(-w / 2, P1), (w / 2, P1)] + arcD
        lg = [(R(xc + a_), R(yF1 - b_)) for a_, b_ in loc1][::-1]
        n = pc.add('LG', 'Lingueta', 'Tongue', 'tab', lg, 'DF', [(R(xc - w / 2 - 1), yF1), (R(xc + w / 2 + 1), yF1)], 0)
        n.macio = True                                # sem vinco na raiz: deita sobre a porta de tras
        loc2 = fillet([(-w / 2, P1), (-w / 2, P), (w / 2, P), (w / 2, P1)], {1: rt, 2: rt})
        lp = [(R(xc + a_), R(yF1 - b_)) for a_, b_ in loc2][::-1]
        lpp = pc.add('LP', 'Ponta da lingueta', 'Tongue tip', 'tab', lp, 'LG', [(R(xc - w / 2), R(yF1 - P1)), (R(xc + w / 2), R(yF1 - P1))], 90)
        lpp.meio_vinco = True                         # (banca vinco) meio vinco: tracejado proprio + rotulo na faca, flag no JSON
        pc.no_art.append({'poly': lp, 'motivo': 'ponta da lingueta (entra na fenda, fica dentro da caixa)', 'tipo': 'escondido_aceita_sangria'})
        hs = 1.0                                      # (banca corte) fenda 2 mm, pontas R 1
        ys = R(yV1 - s)
        sl = rrect(R(xc - w / 2 - 1.0), R(ys - hs), R(xc + w / 2 + 1.0), R(ys + hs), hs)
        pc.extra_cuts.append({'pts': sl, 'closed': True, 'nome': 'fenda da lingueta'})
        pc.no_art.append({'poly': sl, 'motivo': 'fenda da lingueta', 'tipo': 'proibido'})
        cob = rect(R(xc - w / 2 - 2.5), R(yV1 - s - hs - 0.5), R(xc + w / 2 + 2.5), yV1)
        pc.no_art.append({'poly': cob, 'motivo': 'coberto pela lingueta da porta da frente (só cor, sem logo/texto)', 'tipo': 'evitar_texto'})
        pc.so_cor.append('LG')
        sg = Polygon(lg).buffer(3.0, join_style=2).difference(Polygon(pc.panels['DF'].pts).buffer(0)).union(Polygon(lg)).buffer(0)
        pc.so_cor_info = {'LG': {'cor_de': 'DF', 'para_cima': [0.0, -1.0],
                                 'poligono_sangria': [(R(x), R(y)) for x, y in sg.exterior.coords[:-1]],
                                 'nota': 'lingueta: continua a cor/fundo da porta da frente no mesmo plano (deita sobre a porta de trás); sem logo/texto'}}
        pc.checks += [('meio vinco da lingueta sobre a fenda (mm da borda da porta da frente)', P1, GAP + s, 0.01),
                      ('fenda = lingueta + 1 mm de cada lado', 2 * (xc + w / 2 + 1.0 - xc), w + 2.0, 0.01)]
        st.montagem[-1] = 'Fechar a porta da FRENTE do mesmo jeito, por cima: a LINGUETA deita sobre a porta de trás e a ponta dobra no meio vinco e entra na fenda. Deixar ~8 mm livres entre o conteúdo e a porta de trás sob a fenda. Sem cola: para abrir, puxar a lingueta.'
        st.params['fecho_lingueta'] = {'largura_mm': w, 'comprimento_mm': P, 'fenda_da_borda_mm': s, 'fenda_largura_mm': R(2 * hs), 'meio_vinco_mm': P1, 'ponta_mm': tip, 'nota': 'meio vinco (vinco leve) na lingueta sobre a fenda; raiz da lingueta sem vinco (raio interno R1)'}
    else:
        rf = 2.5
        yh_ = 12.0
        for door, yc in (('DF', R(yF1 + yh_)), ('DV', R(yV1 - yh_))):
            f = circle(xc, yc, rf, 32)
            pc.extra_cuts.append({'pts': f, 'closed': True, 'nome': 'furo da fita'})
            pc.no_art.append({'poly': f, 'motivo': 'furo da fita', 'tipo': 'proibido'})
        # (banca arte) faixa da fita/laço por cima (fita ate 10 mm + 3)
        for yA, yB in ((yF1, R(yF1 + yh_ + rf + 1)), (R(yV1 - yh_ - rf - 1), yV1)):
            pc.no_art.append({'poly': rect(R(xc - 6.5), yA, R(xc + 6.5), yB), 'motivo': 'fita e laço passam por cima (só cor)', 'tipo': 'evitar_texto'})
        st.montagem[-1] = 'Fechar a porta da FRENTE do mesmo jeito. Passar a fita (6 a 10 mm) de cima para baixo pelo furo de uma porta, por baixo das portas até o outro furo, subir e dar o laço por cima.'
        st.params['fecho_fita'] = {'furo_mm': 2 * rf, 'furo_da_borda_mm': yh_, 'fita_mm': '6 a 10'}
    if visor != 'nao':   # (02/12 05h17) janela na porta da frente; u = distancia da dobradica da porta (0) ate a borda livre (D)
        ACET = 8.0                                     # sobra do acetato colado por dentro
        mh = R(ACET + 3.0)                            # (banca vinco) acetato a 3 mm do vinco da dobradica (pre-dobra 180)
        mf = R(ACET + 2.0) if fecho == 'lingueta' else R(12.0 + 2.5 + 2.0 + ACET)   # fita: acetato livre do furo (+2 mm)
        ml = R(max(ACET + 4.0, 0.15 * Bx))            # (banca corte/vinco) acetato >= 4 mm do vinco das abas; janela larga limitada (rigidez da porta)
        xa, xb = R(xi + ml), R(Bx - xi - ml)
        ya, yb = R(yF0 - (D - mf)), R(yF0 - mh)       # y < 0: porta da frente
        wv, hv = R(xb - xa), R(yb - ya)
        assert wv >= 25.0 and hv >= 20.0, 'visor: porta pequena demais (janela minima 25 x 20 mm; L >= ~83 com lingueta, ~112 com fita); use visor=nao ou aumente C/L'
        assert visor != 'redondo' or min(wv, hv) >= 25.0, 'visor redondo: janela minima Ø25 (L >= ~93 com lingueta, ~122 com fita; aumente L ou use visor retangular)'
        if visor == 'redondo':
            rv = R(min(wv, hv) / 2.0)
            vp = circle(R((xa + xb) / 2.0), R((ya + yb) / 2.0), rv, 64)
            vb = (R((xa + xb) / 2.0 - rv), R((ya + yb) / 2.0 - rv), R((xa + xb) / 2.0 + rv), R((ya + yb) / 2.0 + rv))
        else:
            vp = rrect(xa, ya, xb, yb, 4.0)
            vb = (xa, ya, xb, yb)
        pc.extra_cuts.append({'pts': vp, 'closed': True, 'nome': 'visor'})
        pc.no_art.append({'poly': vp, 'motivo': 'visor (abertura; recebe acetato colado por dentro com 8 mm de sobra)', 'tipo': 'proibido'})
        ac = rect(R(vb[0] - ACET), R(vb[1] - ACET), R(vb[2] + ACET), R(vb[3] + ACET))
        st.params['visor'] = {'tipo': visor, 'painel': 'DF', 'janela_mm': [R(vb[2] - vb[0]), R(vb[3] - vb[1])],
                              'acetato_mm': [R(vb[2] - vb[0] + 2 * ACET), R(vb[3] - vb[1] + 2 * ACET)], 'acetato_poligono': ac,
                              'nota': 'acetato (PET 0,15-0,2 mm) colado por DENTRO da porta da frente com fita dupla face fina ou cola; 8 mm de sobra em volta; livre dos vincos (dobradiça 3 mm, abas de ponta >= 4 mm)' + ('' if fecho == 'lingueta' else ' e do furo da fita (2 mm)') + '; colar DEPOIS de pré-dobrar as dobradiças e as abas'}
        d_dob = R(yF0 - (vb[3] + ACET)); d_aba = R(min(vb[0] - ACET - xi, Bx - xi - (vb[2] + ACET)))
        d_bl = R((vb[1] - ACET) - yF1)                # acetato ate a borda livre da porta
        pc.checks += [('visor: acetato a >= 3 mm do vinco da dobradica', min(d_dob, 3.0), 3.0, 0.01),
                      ('visor: acetato a >= 4 mm do vinco das abas de ponta', min(d_aba, 4.0), 4.0, 0.01),
                      ('visor: acetato a >= 2 mm da borda livre' + ('' if fecho == 'lingueta' else ' e do furo da fita'),
                       min(d_bl - (0.0 if fecho == 'lingueta' else 14.5), 2.0), 2.0, 0.01)]
        st.montagem.insert(1, 'Visor: vincar e pré-dobrar as dobradiças das portas e as abas de ponta, desdobrar e só então colar o acetato (PET 0,15 a 0,2 mm; 0,2 mm com fecho de fita; %g x %g mm) por DENTRO da porta da frente, centrado na janela, com fita dupla face fina.' % tuple(st.params['visor']['acetato_mm']))
    # caixa montada: fundo z = 0, boca/portas em z = -Hw
    pc.box = {'bbox': (0, Bx, 0, By, -Hw, 0), 'faces': ['z0', 'z1', 'x0', 'x1', 'y0', 'y1'],
              'planos_extra': {'x_abas_E': (0, xi), 'x_abas_D': (0, R(Bx - xi))}}
    if fecho == 'lingueta': pc.box['planos_extra']['y_ponta_lingueta'] = (1, R(D + P1))
    for a in pc.art:
        if a['panel'] == 'PF':
            a['nota'] = 'parede da frente (2a área de logo sugerida, para a caixa vista na prateleira)'
            if visor != 'nao': a['nota'] = 'parede da frente: logo secundária RECOMENDADA (com visor, é a face vista na prateleira)'
            a['area_logo'] = rect(R(t + 3 + 3), R(-Hw + 3 + 3), R(Bx - t - 6), -6.0)   # (banca arte) area segura da PF
    if visor != 'nao':   # (02/12 05h17) com visor a porta da frente vira moldura da janela; logo principal na porta de tras
        pc.art.append({'panel': 'DF', 'up3d': (0, 1, 0), 'principal': False,
                       'nota': 'porta da frente com VISOR: moldura da janela só cor/padrão (texto só onde a faixa tiver >= 10 mm); a logo principal vai na porta de trás; o acetato fica por dentro e não afeta a arte'})
        pc.art.append({'panel': 'DV', 'up3d': (0, 1, 0), 'principal': True, 'nota': 'porta de trás (topo, metade de trás): face principal da logo quando há visor na porta da frente; '
                       + ('a lingueta da porta da frente deita sobre o meio da borda livre (só cor ali)' if fecho == 'lingueta' else 'o laço da fita cobre o meio da borda livre: sem texto nos ~20 mm junto ao meio do topo')})
        if fecho == 'fita':   # (banca arte) espelho da regra da DF sem visor: largura toda, 19 mm da borda livre, 3 mm da dobradica
            pc.art[-1]['area_logo'] = rect(R(xi + 3), R(yV0 + 3), R(Bx - xi - 3), R(yV1 - (12.0 + 2.5 + 1.0 + 3.0 + 0.5)))
    else:
        pc.art.append({'panel': 'DF', 'up3d': (0, 1, 0), 'principal': True,
                   'nota': 'porta da frente (topo, metade da frente): face principal da logo; a arte do topo pode continuar na porta de trás (fenda de 0,8 mm no meio)'})
    if fecho == 'fita' and visor == 'nao':   # (banca arte) area de logo da porta da frente: largura toda, entre o furo da fita e a dobradica
        pc.art[-1]['area_logo'] = rect(R(xi + 3), R(yF1 + 12.0 + 2.5 + 1.0 + 3.0 + 0.5), R(Bx - xi - 3), R(yF0 - 3))
    if visor == 'nao':
        pc.art.append({'panel': 'DV', 'up3d': (0, 1, 0), 'principal': False, 'nota': 'porta de trás (topo, metade de trás)'})
    st.params['continuidade_arte'] = {'topo': ['DF', 'DV'], 'nota': 'as 2 portas formam o topo; arte contínua atravessa a divisa no meio (folga 0,8 mm): evitar texto miúdo sobre a divisa'}
    st.params['composicao_topo'] = {'paineis': ['DF', 'DV'], 'borda_que_encosta': 'borda livre de cada porta (lado oposto ao eixo da dobradiça)',
                                    'na_caixa_montada_mm': {'DF_y': [0, D], 'DV_y': [R(D + GAP), By], 'z': -Hw, 'folga_mm': GAP},
                                    'nota': 'o editor monta uma prancha única do topo: DF (frente) + folga 0,8 + DV (trás), ambas com para_cima apontando para trás da caixa'}
    st.params['portas'] = {'profundidade_mm': D, 'folga_meio_mm': GAP, 'aba_ponta_mm': hf}
    st.params['ficha_faca'] = ('vinco 2 pt (canal = régua + 1,5 t); fibra no sentido de C (paralela às dobradiças); portas abrem e fecham: pré-dobrar as dobradiças 180 graus; '
                               'degrau de t entre lateral e raiz da aba de cola (padrão da bandeja ECMA B) pode ser absorvido na linha da parede; '
                               + ('LP (ponta da lingueta): MEIO VINCO (régua 0,1-0,2 mm mais baixa ou vinco de 1 pt), %g mm, tracejado curto na faca; fenda 2 mm com pontas R1' % w if fecho == 'lingueta' else 'furos da fita Ø5 com furador tubular'))
    pc.checks += [('aba de ponta: vinco recuado 1,5t + 0,5 da ponta da parede', xi, 1.5 * t + 0.5, 0.01),
                  ('2 portas + folga = L + t (vinco a vinco)', 2 * D + GAP, L + t, 0.01),
                  ('aba de ponta livre da aba de cola do canto (mm)', e1 - g, 2.0, 0.01)]
    pc.checks = [c for c in pc.checks if not c[0].startswith('planificado Y')]
    Py = pc.bounds()[3] - pc.bounds()[1]
    assert Py <= 1000.0, 'planificado passa de 1000 mm: diminua L ou A'
    pc.cotas_h = [(-Hw, 0, '%g' % Hw), (0, Bx, '%g' % Bx), (Bx, Bx + Hw, '%g' % Hw)]
    pc.cotas_v = [(yF1, yF0, '%g' % D), (-Hw, 0, '%g' % Hw), (0, By, '%g' % By), (By, By + Hw, '%g' % Hw), (yV0, yV1, '%g' % D)]
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
