# -*- coding: utf-8 -*-
"""E0010 - Caixa de pizza / delivery (tampa articulada com lingueta, frente e laterais de parede dupla, sem cola).
Mesma familia da FEFCO 0427, com proporcao baixa, furos de respiro opcionais (alinhados nas 2 camadas) e recorte de dedo.
Papelao microondulado onda E (1,5 mm). C x L x A = medida interna.
(05/12 00h17) visor=nao|retangular|redondo: janela no topo da Tampa (caixa de torta, doces, biscoitos, pizza fria/brotinho); filme PET proprio
para alimento colado por DENTRO da Tampa, longe das faixas dobradas por baixo; faixa da logo na FRENTE da tampa (construcao do visor da E0008).
Uso: python E0010_caixa_pizza.py C L A [t] [--var respiro=sim|nao] [--var dedo=sim|nao] [--var visor=nao|retangular|redondo]"""
import math
from molderto import Structure, Piece, R, rect, cli
from molderto_ondulado import caixa_parede_dupla

CODE, SLUG = 'E0010', 'caixa_pizza'
SIZES = [(250, 250, 40), (300, 300, 45), (350, 350, 45)]


def build(C, L, A, t=None, respiro='sim', dedo='sim', visor='nao'):
    C, L, A = float(C), float(L), float(A)
    t = 1.5 if t is None else float(t)
    assert visor in ('nao', 'retangular', 'redondo'), 'visor = nao, retangular ou redondo'   # onda E; onda B (dobra 180 na tampa pede outro fecho) fica para variacao futura
    assert C >= 120 and L >= 120 and 25 <= A <= 0.4 * min(C, L), 'pizza: C e L >= 120 mm; A entre 25 mm e 40% do menor lado'
    st = Structure(CODE, SLUG, 'Caixa de pizza (tampa articulada, sem cola)', 'Pizza box (hinged lid, glueless)', 'Alimentos', 'FEFCO 0427 (pizza)',
                   {'C': C, 'L': L, 'A': A}, t, ('Papelao microondulado onda E (1,5 mm)' if t < 2 else 'Papelao ondulado onda B (3 mm)') + ' kraft, proprio para alimento (face interna sem tinta)',
                   dict({'respiro': respiro, 'dedo': dedo}, **({'visor': visor} if visor != 'nao' else {})),
                   ['Vincar todas as linhas azuis; os vincos duplos (faixa de 2 a 6 mm entre 2 vincos) pedem regua dupla ou contrapartida comum. Onda do papelao paralela aos vincos das laterais (vertical na faca).',
                    'Levantar a Frente e o Verso; dobrar as 4 orelhas para dentro.',
                    'Levantar cada lateral e ROLAR a lateral interna por cima das orelhas, encaixando as linguetas nas fendas do fundo (os furos de respiro ficam alinhados).',
                    'Rolar a Frente interna e encaixar as linguetas.',
                    'Colocar a pizza; fechar a tampa com as abas laterais por dentro das laterais e a lingueta por tras da frente.'])
    pc = Piece('caixa', 'Caixa', 'Box')
    i = caixa_parede_dupla(pc, C, L, A, t, rolar=('E', 'D', 'F'), tampa=True, dedo=(dedo != 'nao'), respiro=(respiro != 'nao'), folga=1.0, food=True)
    Bx, By, H, Hi, Hv = i['Bx'], i['By'], i['H'], i['Hi'], i['Hv']
    _ts = [pc.panels[k].pts for k in ('TSF', 'TSE', 'TSD')]   # (05/12 04h17, igual a E0097) faixa dobrada 180 por baixo da tampa:
    for d in pc.no_art:                                        # o lado impresso fica para DENTRO (alimento) -> proibido, sem tinta
        if any(d['poly'] is q for q in _ts):
            d['tipo'] = 'proibido'
            d['motivo'] = 'faixa dobrada por baixo da tampa: lado impresso para dentro da caixa (contato com alimento, sem tinta)'
    pc.cotas_h = [(-H - i['wE'] - Hi, -H - i['wE'], '%g' % Hi), (-H - i['wE'], -H, '%g' % i['wE']), (-H, 0, '%g' % H), (0, Bx, '%g' % Bx), (Bx, Bx + H, '%g' % H), (Bx + H, Bx + H + i['wE'], '%g' % i['wE']), (Bx + H + i['wE'], Bx + H + i['wE'] + Hi, '%g' % Hi)]
    pc.cotas_v = [(-H - i['wF'] - Hi, -H - i['wF'], '%g' % Hi), (-H, 0, '%g' % H), (0, By, '%g' % By), (By, By + Hv, '%g' % Hv),
                  (By + Hv, By + Hv + i['Ty'], '%g' % i['Ty']), (By + Hv + i['Ty'] + i['wL'], By + Hv + i['Ty'] + i['wL'] + i['Hf'], '%g' % i['Hf'])]
    if visor != 'nao':
        _visor(pc, i, t, st, visor)
        st.params['aviso_visor'] = ('Caixa com janela: filme PET proprio para contato com alimento (0,2 a 0,25 mm). Comida quente embaça o filme: '
                                    'para pizza quente use respiro=sim; a janela e ideal para torta, doces, biscoitos, salgados frios e brotinhos.')
        st.montagem[2] = (st.montagem[2].replace('acetato/PET', 'PET proprio para alimento')
                          .replace('(fita dupla face ou hot-melt em filete; no ondulado a cola PVA demora a pegar)',
                                   '(fita dupla face acrilica resistente a calor >= 90 graus C ou hot-melt de alta temperatura, so em filete na sobra; hot-melt comum amolece com a pizza quente)'))
        if respiro != 'nao':
            st.montagem.append('Com visor e comida quente, mantenha os furos de respiro das laterais abertos (o vapor sai por eles e o filme embaça menos).')
        else:
            st.params.setdefault('avisos', []).append('Visor sem respiro: so para comida fria (torta, doces, biscoitos). Para pizza quente use respiro=sim.')
    st.pieces.append(pc)
    return st



def _visor(pc, i, t, st, visor, fita=False):
    """(05/12 00h17) Copia do visor da E0008 com regras de PIZZA (banca vinco r1): tampa >= 300 -> ponte da dobradica >= max(30, 8% Ty)
    e janela <= 40% (empilhamento de 5-10 caixas); redondo com flecha 0,009 (banca corte r1); area_logo ate a area segura (banca arte r1).
    (E0008) Janela no topo da Tampa (T). Para cima na leitura = dobradica (y menor); a FRENTE da tampa e a borda y = yT.
    Por baixo da Tampa ficam: faixas laterais TSE/TSD (largura wS, abas TA descem em x = wS), faixa da lingueta TSF (wL) na frente.
    Filme = janela + 8 mm por lado, colado por DENTRO da Tampa: >= 4 + t das linhas onde algo dobra por baixo, >= 6 mm da fita de abrir."""
    from shapely.geometry import Polygon
    Bx, Y0, Ty, wS, wL = i['Bx'], i['Y0'], i['Ty'], i['wS'], i['wL']
    yT = R(Y0 + Ty)
    tt = t if t >= 1 else 0.0
    grande = Bx > 200
    pizza_g = Bx >= 300
    # (banca r1) filme a >= 5 + t da aba que desce (x = wS), tolerancia de colagem +-1; tampa > 200: pontes >= 25 nas laterais e
    # >= 20 + t na dobradica (transversal a onda, a mais mole)
    Mx = R(max(15.0 + tt, wS + 13.0 + t, 25.0 if grande else 0.0))
    Mb = R(max(30.0, 0.08 * Ty)) if pizza_g else (R(20.0 + tt) if grande else R(15.0 + tt))
    if fita:
        yfr = R(Y0 + Ty - 15.0 - 12.0 - 2.0)         # borda de tras da zona "evitar texto" da fita de abrir
        ya1 = R(yfr - 4.0)
        lim_f = R(Y0 + Ty - 15.0 - 12.0 - 6.0 - 8.0)  # janela: filme >= 6 mm antes da fita
    else:
        ya1 = R(yT - 6.0 - tt)                        # faixa da logo comeca 6 mm (+t) da borda da frente
        lim_f = R(yT - wL - 12.0 - t)                 # filme >= 4 + t da faixa da lingueta dobrada por baixo
    fl = R(max(20.0, 0.22 * Ty))
    ya0 = R(ya1 - fl)                                 # faixa da logo (y menor = mais para tras)
    y1w = R(min(ya0 - 4.0, lim_f)); y0w = R(Y0 + Mb)
    if grande and visor == 'retangular':   # (banca vinco r1) janela <= 45% (pizza >= 300: 40%) da tampa: alarga as pontes laterais por igual
        lim = (0.40 if pizza_g else 0.45) * Bx * Ty
        while (Bx - 2 * Mx) * (y1w - y0w) > lim: Mx = R(Mx + 0.5)
    xw0, xw1 = Mx, R(Bx - Mx)
    assert xw1 - xw0 >= 30 and y1w - y0w >= 20, 'tampa pequena demais para janela + faixa da logo (use visor=nao)'
    if visor == 'redondo':
        rr = R(min(xw1 - xw0, y1w - y0w) / 2); cx = R(Bx / 2); cy = R((y0w + y1w) / 2)
        nseg = max(72, int(math.ceil(math.pi / math.acos(1 - 0.009 / rr)))); nseg += (-nseg) % 4
        win = [(R(cx + rr * math.cos(2 * math.pi * k / nseg)), R(cy + rr * math.sin(2 * math.pi * k / nseg))) for k in range(nseg)]
    else:
        rc = 4.0 if t >= 1 else 3.0                   # ondulado: canto R4 (a onda nao rasga no canto)
        win = []
        for cx_, cy_, a0 in ((xw0 + rc, y0w + rc, 180), (xw1 - rc, y0w + rc, 270), (xw1 - rc, y1w - rc, 0), (xw0 + rc, y1w - rc, 90)):
            win += [(R(cx_ + rc * math.cos(math.radians(a0 + 7.5 * k))), R(cy_ + rc * math.sin(math.radians(a0 + 7.5 * k)))) for k in range(13)]
    gw = Polygon(win)
    pc.extra_cuts.append({'pts': win, 'closed': True, 'nome': 'visor'})
    pc.no_art.append({'poly': win, 'motivo': 'visor (abertura; filme colado por dentro com 8 mm de sobra)', 'tipo': 'proibido', 'sangria_entra': True})
    pc.panels['T'].label_dy = R((ya0 + ya1) / 2 + 6.0 - (Y0 + Ty / 2))   # nome da Tampa na faixa da logo, 6 mm afastado do texto da logo (banca r2)
    filme = gw.envelope.buffer(8.0, join_style=2)
    gx0, gy0, gx1, gy1 = gw.bounds
    fx0, fy0, fx1, fy1 = filme.bounds
    tampa = Polygon(pc.panels['T'].pts)
    dlat = min(fx0 - wS, (Bx - wS) - fx1)            # ate o vinco onde a aba lateral desce
    ddob = fy0 - Y0
    dfr = (yT - wL) - fy1
    pl = min(gx0, Bx - gx1); pd = gy0 - Y0
    pc.checks += [('filme do visor dentro da Tampa', tampa.contains(filme), True, 0),
                  ('filme a >= 5 + t das abas laterais da tampa (medido %.2f mm)' % dlat, bool(dlat >= 5.0 + t - 0.01), True, 0),
                  ('ponte lateral da janela >= %g mm (medido %.2f)' % (25 if grande else 15, pl), bool(pl >= (25.0 if grande else 15.0) - 0.01), True, 0),
                  ('ponte da dobradica >= %g mm (medido %.2f)' % (Mb, pd), bool(pd >= Mb - 0.01), True, 0),
                  ('janela <= %d%% da tampa (%.0f%%)' % (40 if pizza_g else 45, 100 * gw.area / (Bx * Ty)), bool((not grande) or gw.area <= (0.40 if pizza_g else 0.45) * Bx * Ty + 1), True, 0),
                  ('filme a >= 4 mm (+t no ondulado) da dobradica (medido %.2f mm)' % ddob, bool(ddob >= 4.0 + tt - 0.01), True, 0),
                  ('filme a >= 4 + t da faixa da lingueta (medido %.2f mm)' % dfr, bool(dfr >= 4.0 + t - 0.01), True, 0),
                  ('faixa da logo >= 20 mm (medido %.1f mm)' % (ya1 - ya0), bool(ya1 - ya0 >= 20.0 - 0.01), True, 0),
                  ('janela nao encosta na faixa da logo', bool(gy1 <= ya0 - 4.0 + 0.01), True, 0)]
    if fita:
        dfi = (Y0 + Ty - 27.0) - fy1
        pc.checks.append(('filme a >= 6 mm da fita de abrir (medido %.2f mm)' % dfi, bool(dfi >= 6.0 - 0.01), True, 0))
    al = rect(R(min(Mx - 8.0, 3.0 + wS)), ya0, R(max(Bx - Mx + 8.0, Bx - 3.0 - wS)), ya1)   # ate a area segura (faixas laterais dobradas por baixo nao contam)
    for a_ in pc.art:
        if a_['panel'] == 'T':
            a_['area_logo'] = al
            a_['nota'] = (a_.get('nota', 'topo da tampa; texto de pe para quem olha a caixa de frente') +
                          '; com visor: logo/nome na faixa da FRENTE da tampa (area_logo), o produto aparece pela janela atras dela. '
                          'Centralize a logo na faixa e deixe respiro: a janela comeca 4 mm acima da faixa. Por dentro o filme cobre ~4 mm da faixa (sem efeito na arte externa). '
                          'A cor de fundo entra 3 mm no recorte da janela (sangria, sem fio branco).')
    st.montagem.insert(0, 'Faca de aco: borracha de expulsao (ou pino extrator) dentro do visor; emenda da lamina do visor num trecho reto (no redondo, num dos pontos 0/90/180/270 graus).')
    st.montagem.insert(2, 'Visor: ANTES de armar, colar o filme (acetato/PET 0,2 a 0,25 mm, %.1f x %.1f mm = janela + 8 mm de cada lado, cantos chanfrados 2 mm) '
                          'por DENTRO da Tampa (lado sem impressao), centrado na janela (tolerancia +-1 mm), cola so na sobra (fita dupla face ou hot-melt em filete; no ondulado a cola PVA demora a pegar). '
                          'O filme fica longe das faixas que dobram por baixo da tampa.' % (gx1 - gx0 + 16, gy1 - gy0 + 16))
    st.params['visor_mm'] = '%.1f x %.1f' % (gx1 - gx0, gy1 - gy0)
    st.params['filme_visor_mm'] = '%.1f x %.1f' % (gx1 - gx0 + 16, gy1 - gy0 + 16)
    st.params['aviso_visor'] = 'Caixa com janela: para envio pelo correio, use papelao onda E/B e filme PET 0,25 mm; para itens pesados ou pontiagudos, prefira visor=nao ou embalagem externa.'



if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
