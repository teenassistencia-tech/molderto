# -*- coding: utf-8 -*-
"""E0008 - Caixa correio / mailer box (FEFCO 0427: frente rolada com tampa e lingueta, laterais de parede dupla).
Sem cola: orelhas presas entre as camadas das laterais e linguetas que travam em fendas no fundo.
Papelao microondulado (onda E, t = 1,5 mm) ou cartao grosso. C x L x A = medida interna.
Variacao fecho=lingueta|fita (29/11 11h17): fita = e-commerce, lingueta com fita autoadesiva (gruda na frente interna)
+ fita de abrir (tear strip, picote duplo) atravessando a tampa perto da frente; abas laterais da tampa terminam antes da fita.
(04/12 23h17) visor=nao|retangular|redondo: janela no topo da Tampa; filme (acetato/PET) colado por DENTRO da Tampa antes de montar,
longe das faixas dobradas por baixo (laterais e frente) e da fita de abrir; faixa da logo na FRENTE da tampa, janela atras dela.
Uso: python E0008_caixa_correio.py C L A [t] [--var dedo=sim|nao] [--var fecho=lingueta|fita] [--var visor=nao|retangular|redondo]"""
import math
from molderto import Structure, Piece, R, rect, rrect, fillet, cli
from molderto_ondulado import caixa_parede_dupla, _strip, _swap

CODE, SLUG = 'E0008', 'caixa_correio'
SIZES = [(150, 100, 50), (220, 160, 80), (300, 220, 100)]


def build(C, L, A, t=1.5, dedo='sim', fecho='lingueta', visor='nao'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert C >= 80 and L >= 60 and A >= 25, 'minimos: C 80, L 60, A 25 mm'
    assert L >= 2 * A * 0.45, 'caixa muito alta para a largura (as orelhas nao cabem): use L >= 0,9 A'
    assert fecho in ('lingueta', 'fita'), 'fecho = lingueta ou fita'
    assert visor in ('nao', 'retangular', 'redondo'), 'visor = nao, retangular ou redondo'
    fita = fecho == 'fita'
    aviso_dedo = False
    if fita:
        assert L >= 90, 'fecho=fita pede L >= 90 mm (fita de abrir + abas laterais da tampa)'
        aviso_dedo = (dedo != 'nao')
        dedo = 'nao'      # a fita de abrir substitui o recorte de dedo (lingueta colada, nao se puxa pela frente)
    nm_pt = 'Caixa correio e-commerce (fita adesiva + fita de abrir)' if fita else 'Caixa correio (mailer, tampa com lingueta)'
    nm_en = 'E-commerce mailer box (peel-and-seal + tear strip)' if fita else 'Mailer box (roll end tuck front)'
    st = Structure(CODE, SLUG, nm_pt, nm_en, 'Caixas de envio', 'FEFCO 0427' + (' + fita de abrir (tear strip) e fita autoadesiva' if fita else ''),
                   {'C': C, 'L': L, 'A': A}, t, 'Papelao microondulado onda E (1,5 mm) kraft ou branco', dict({'dedo': dedo, 'fecho': fecho}, **({'visor': visor} if visor != 'nao' else {})),
                   ['Vincar todas as linhas azuis; os vincos duplos (faixa de 2 a 6 mm entre 2 vincos) pedem regua dupla ou contrapartida comum. Onda do papelao paralela aos vincos das laterais (vertical na faca).',
                    'Levantar a Frente e o Verso; dobrar as 4 orelhas para dentro (ficam encostadas nas laterais).',
                    'Levantar cada lateral e ROLAR a lateral interna por cima das orelhas, encaixando as linguetas nas fendas do fundo.',
                    'Rolar a Frente interna para dentro e encaixar as linguetas nas fendas da frente.',
                    ('Colocar o produto; tirar o liner da fita autoadesiva da lingueta e fechar a tampa, enfiando as abas laterais por dentro das laterais e a lingueta por tras da frente; apertar a frente para colar.' if fita else
                     'Colocar o produto; fechar a tampa, enfiando as abas laterais da tampa por dentro das laterais e a lingueta por tras da frente.')] +
                   (['Para abrir (cliente): levantar a lingua da fita de abrir no canto da tampa do lado ESQUERDO (caixa vista de frente, seta PUXE) e puxar ate o outro lado; a tampa abre e a faixa da frente fica colada na caixa.'] if fita else []))
    pc = Piece('caixa', 'Caixa', 'Box')
    i = caixa_parede_dupla(pc, C, L, A, t, rolar=('E', 'D', 'F'), tampa=True, dedo=(dedo != 'nao'), folga=0.5)
    Bx, By, H, Hi, Hv = i['Bx'], i['By'], i['H'], i['Hi'], i['Hv']
    pc.cotas_h = [(-H - i['wE'] - Hi, -H - i['wE'], '%g' % Hi), (-H - i['wE'], -H, '%g' % i['wE']), (-H, 0, '%g' % H), (0, Bx, '%g' % Bx), (Bx, Bx + H, '%g' % H), (Bx + H, Bx + H + i['wE'], '%g' % i['wE']), (Bx + H + i['wE'], Bx + H + i['wE'] + Hi, '%g' % Hi)]
    pc.cotas_v = [(-H - i['wF'] - Hi, -H - i['wF'], '%g' % Hi), (-H, 0, '%g' % H), (0, By, '%g' % By), (By, By + Hv, '%g' % Hv),
                  (By + Hv, By + Hv + i['Ty'], '%g' % i['Ty']), (By + Hv + i['Ty'] + i['wL'], By + Hv + i['Ty'] + i['wL'] + i['Hf'], '%g' % i['Hf'])]
    pc.checks.append(('tampa cobre o fundo (Ty = By + t/2)', i['Ty'], By + 0.5 * t, 0.01))
    if fita: _fita(pc, i, t, st)
    if visor != 'nao': _visor(pc, i, t, st, visor, fita)
    if aviso_dedo:   # (29/11 15h17, pedido do site) nao ignorar em silencio: avisar que o furo de dedo foi desligado
        st.params['avisos'] = ['Furo de dedo desligado: com fecho = fita a lingueta fica colada e a caixa abre pela fita de abrir (dedo so com fecho = lingueta).']
    st.pieces.append(pc)
    return st


def _fita(pc, i, t, st):
    """Fita de abrir (tear strip) na tampa + fita autoadesiva na lingueta."""
    from E0048_display_destacavel import picote
    Bx, Y0, Ty, wL, wS, Fd = i['Bx'], i['Y0'], i['Ty'], i['wL'], i['wS'], i['Fd']
    yT = R(Y0 + Ty)                      # borda da frente da tampa (vinco com a faixa TSF)
    dz = 15.0                            # faixa da frente que fica colada (vinco da tampa -> linha da frente da fita)
    wz = 12.0                            # largura da fita de abrir
    yz1 = R(yT - dz); yz0 = R(yz1 - wz)
    fa = R(Y0 + t + 1.0); fb = R(yz0 - 6.0)   # (banca vinco r1) abas laterais da tampa terminam 6 mm antes da fita
    c = 1.5
    assert fb - fa >= 40, 'tampa curta demais para fita de abrir'
    # refaz faixas + abas laterais da tampa com o novo fim fb
    cf = R(min(0.6 * Fd, 15.0, (fb - fa) * 0.3))
    old = {k: pc.panels[k].pts for k in ('TSE', 'TSD', 'TAE', 'TAD')}
    for lado, xe, sg in (('E', 0.0, -1), ('D', Bx, 1)):
        pc.panels['TS' + lado].pts = [(R(x), R(y)) for x, y in _swap(_strip(fa, fb, xe, sg, wS, c))]
        pc.panels['TS' + lado].axis = [(xe, R(fa + c)), (xe, R(fb - c))]
        x2 = R(xe + sg * wS)
        loc = fillet([(0, 0), (Fd, cf), (Fd, (fb - fa) - cf), (0, fb - fa)], {1: 3.0, 2: 3.0})
        pc.panels['TA' + lado].pts = [(R(x2 + sg * u), R(fa + v)) for u, v in loc]
        pc.panels['TA' + lado].axis = [(x2, fa), (x2, fb)]
    for n in pc.no_art:
        for k, op in old.items():
            if n['poly'] == op: n['poly'] = pc.panels[k].pts
    # lingua de puxar (banca r2): 18 mm de corte inteiro para dentro da tampa (nick 1 mm a 9 mm) + 4 mm alem da borda (x = Bx + 4),
    # ponta R3, cantos internos na borda R1. Fica na ponta x = Bx (= lateral ESQUERDA da caixa vista de frente).
    lp, ext = 18.0, 4.0
    from shapely.geometry import Polygon as _P
    T = pc.panels['T']
    Trect = _P(T.pts)
    tong = _P(fillet([(Bx - 1.0, yz0), (R(Bx + ext), yz0), (R(Bx + ext), yz1), (Bx - 1.0, yz1)], {1: 3.0, 2: 3.0}))
    U = Trect.union(tong).buffer(1.0, join_style=1).buffer(-1.0, join_style=1).intersection(Trect.union(tong).buffer(1.2, join_style=2))
    U = U.union(Trect).buffer(0)
    lpg = U.difference(Trect).buffer(0)
    lpg = max(getattr(lpg, 'geoms', [lpg]), key=lambda g: g.area)
    lpts = [(R(x), R(y)) for x, y in lpg.exterior.coords[:-1]]
    yl0 = min(y for x, y in lpts if abs(x - Bx) < 0.01); yl1 = max(y for x, y in lpts if abs(x - Bx) < 0.01)
    lpn = pc.add('LP', 'Lingua de puxar', 'Pull tab', 'macio', lpts, 'T', [(Bx, yl0), (Bx, yl1)], 0.0)
    lpn.macio = True
    pc.box.setdefault('fora_ok', []).append('LP')
    upts = [(R(x), R(y)) for x, y in U.exterior.coords[:-1]]
    for y in (yz0, yz1):
        pc.extra_cuts.append({'pts': [(R(Bx - lp), y), (R(Bx - lp / 2 - 0.5), y)], 'closed': False, 'nome': 'fita de abrir: corte da lingua de puxar'})
        pc.extra_cuts.append({'pts': [(R(Bx - lp / 2 + 0.5), y), (R(Bx + 0.6), y)], 'closed': False, 'nome': 'fita de abrir: corte da lingua de puxar (nick 1 mm no meio)'})
        # picote 3/1,5; caminho termina 0,5 mm alem da raiz da lingua -> a 1a ponte depois da lingua fica com 1,0 mm
        pc.extra_cuts += picote([(0.0, y), (R(Bx - lp + 0.5), y)], 'fita de abrir', [(3.0, 1.5)])
    faixa = rect(0, R(yz0 - 2.0), R(Bx - lp - 1.0), R(yz1 + 2.0))
    pc.no_art.append({'poly': faixa, 'motivo': 'fita de abrir (rasga): sem texto/logo atravessando', 'tipo': 'evitar_texto', 'subtipo': 'fita_abrir'})
    pc.no_art.append({'poly': rect(0, R(yz1 + 2.0), Bx, yT), 'motivo': 'faixa da frente da tampa: fica colada na caixa depois de aberta (so cor)', 'tipo': 'evitar_texto', 'subtipo': 'visivel_so_cor'})
    seta = rect(R(Bx - lp), yz0, R(Bx + ext), yz1)
    st.params['seta_puxe'] = {'painel': 'T', 'poligono': seta, 'direcao_rasgo': (-1, 0), 'para_cima': (0, -1), 'texto': 'PUXE', 'altura_max_texto_mm': 4,
                              'area_segura_mm': 1.5, 'nota': 'seta + PUXE na lingua (aponta para a direita de quem olha a caixa de frente); unica arte permitida na fita'}
    # fita autoadesiva na lingueta TL (lado impresso, encosta na frente interna)
    tl = pc.panels['TL'].pts
    xs = [p[0] for p in tl]; ys = [p[1] for p in tl]
    y2 = min(ys); Hf = i['Hf']
    yf0 = R(y2 + 0.35 * Hf - 7.0); yf1 = R(yf0 + 14.0)
    fx0, fx1 = R(min(xs) + 10.0), R(max(xs) - 10.0)
    fpoly = rect(fx0, yf0, fx1, yf1)
    pc.glue.append({'panel': 'TL', 'target': 'PFI', 'poly': fpoly, 'lado': 'frente',
                    'nota': 'fita autoadesiva permanente com liner (14 mm), aplicada depois do corte no lado impresso da lingueta; gruda na frente interna ao fechar'})
    pc.no_art.append({'poly': rect(R(fx0 - 2), R(yf0 - 2), R(fx1 + 2), R(yf1 + 2)), 'motivo': 'fita autoadesiva (+2 mm de tolerancia)', 'tipo': 'proibido'})
    # espelho da fita na frente interna (lado impresso, para dentro): sem verniz/chapado, 20 mm de altura, largura + 5 mm por lado
    pfi = pc.panels['PFI'].pts
    ytop = max(p[1] for p in pfi)
    dc = (yf0 + yf1) / 2 - y2
    esp = rect(R(fx0 - 5), R(ytop - dc - 10), R(fx1 + 5), R(ytop - dc + 10))
    pc.no_art.append({'poly': esp, 'motivo': 'onde a fita adesiva gruda: sem verniz, laminacao ou chapado', 'tipo': 'proibido'})
    for a_ in pc.art:
        if a_['panel'] == 'T':
            a_['poligono'] = upts; a_['paineis'] = ['T', 'LP']
            a_['nota'] = ('topo da tampa; texto de pe para quem olha a caixa de frente. Fita de abrir a %g mm da borda da frente (%g mm de largura): '
                          'logo ATRAS da fita; seta "PUXE" na lingua da ponta (ver parametros.seta_puxe)' % (dz, wz))
    pc.checks += [('fita de abrir: 2 linhas paralelas a %g mm (largura)' % wz, R(yz1 - yz0), wz, 0.01),
                  ('abas laterais da tampa terminam >= 6 mm antes da fita', yz0 - fb >= 6.0 - 1e-6, True, 0),
                  ('faixa colada da frente (vinco da tampa -> fita) = %g mm' % dz, R(yT - yz1), dz, 0.01),
                  ('lingua alem da borda nao toca a faixa lateral da tampa (>= 5 mm)', yz0 - (fb) >= 5.0, True, 0),
                  ('fita adesiva dentro da lingueta (10 mm das pontas)', yf1 <= max(ys) - 3 and yf0 >= y2 + 3, True, 0),
                  ('espelho da fita dentro da frente interna', esp[0][1] >= min(p[1] for p in pfi) - 0.01, True, 0)]
    st.params['fita_abrir'] = {'distancia_borda_frente_mm': dz, 'largura_mm': wz, 'lingua_puxar_mm': lp, 'lingua_alem_borda_mm': ext,
                               'picote': 'corte 3 / ponte 1,5 (1a ponte depois da lingua 1,0)'}
    st.params['ficha_faca'] = ('fita de abrir: 2 linhas de picote 3/1,5 ou regua de ziper "tear strip" de ondulado com os V apontando para o sentido do puxe '
                               '(longe da lingua), trecho da lingua com corte inteiro e 1o dente 1 mm depois; lingua 18 mm + 4 mm alem da borda (R3) com 1 nick de 1 mm em cada corte; '
                               'fita autoadesiva 14 mm com liner aplicada depois do corte; vincos duplos com regua dupla')


def _visor(pc, i, t, st, visor, fita):
    """(04/12 23h17) Janela no topo da Tampa (T). Para cima na leitura = dobradica (y menor); a FRENTE da tampa e a borda y = yT.
    Por baixo da Tampa ficam: faixas laterais TSE/TSD (largura wS, abas TA descem em x = wS), faixa da lingueta TSF (wL) na frente.
    Filme = janela + 8 mm por lado, colado por DENTRO da Tampa: >= 4 + t das linhas onde algo dobra por baixo, >= 6 mm da fita de abrir."""
    from shapely.geometry import Polygon
    Bx, Y0, Ty, wS, wL = i['Bx'], i['Y0'], i['Ty'], i['wS'], i['wL']
    yT = R(Y0 + Ty)
    tt = t if t >= 1 else 0.0
    grande = Bx > 200
    # (banca r1) filme a >= 5 + t da aba que desce (x = wS), tolerancia de colagem +-1; tampa > 200: pontes >= 25 nas laterais e
    # >= 20 + t na dobradica (transversal a onda, a mais mole)
    Mx = R(max(15.0 + tt, wS + 13.0 + t, 25.0 if grande else 0.0))
    Mb = R(20.0 + tt) if grande else R(15.0 + tt)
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
    if grande and visor == 'retangular':   # (banca vinco r1) janela <= 45% da tampa: alarga as pontes laterais por igual
        lim = 0.45 * Bx * Ty
        while (Bx - 2 * Mx) * (y1w - y0w) > lim: Mx = R(Mx + 0.5)
    xw0, xw1 = Mx, R(Bx - Mx)
    assert xw1 - xw0 >= 30 and y1w - y0w >= 20, 'tampa pequena demais para janela + faixa da logo (use visor=nao)'
    if visor == 'redondo':
        rr = R(min(xw1 - xw0, y1w - y0w) / 2); cx = R(Bx / 2); cy = R((y0w + y1w) / 2)
        nseg = max(72, int(math.ceil(math.pi / math.acos(1 - 0.01 / rr)))); nseg += (-nseg) % 4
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
                  ('ponte da dobradica >= %g mm (medido %.2f)' % (20 + tt if grande else 15 + tt, pd), bool(pd >= (20.0 + tt if grande else 15.0 + tt) - 0.01), True, 0),
                  ('janela <= 45%% da tampa em tampa > 200 (%.0f%%)' % (100 * gw.area / (Bx * Ty)), bool((not grande) or gw.area <= 0.45 * Bx * Ty + 1), True, 0),
                  ('filme a >= 4 mm (+t no ondulado) da dobradica (medido %.2f mm)' % ddob, bool(ddob >= 4.0 + tt - 0.01), True, 0),
                  ('filme a >= 4 + t da faixa da lingueta (medido %.2f mm)' % dfr, bool(dfr >= 4.0 + t - 0.01), True, 0),
                  ('faixa da logo >= 20 mm (medido %.1f mm)' % (ya1 - ya0), bool(ya1 - ya0 >= 20.0 - 0.01), True, 0),
                  ('janela nao encosta na faixa da logo', bool(gy1 <= ya0 - 4.0 + 0.01), True, 0)]
    if fita:
        dfi = (Y0 + Ty - 27.0) - fy1
        pc.checks.append(('filme a >= 6 mm da fita de abrir (medido %.2f mm)' % dfi, bool(dfi >= 6.0 - 0.01), True, 0))
    al = rect(R(Mx - 8.0), ya0, R(Bx - Mx + 8.0), ya1)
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
