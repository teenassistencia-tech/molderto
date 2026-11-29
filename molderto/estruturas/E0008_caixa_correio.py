# -*- coding: utf-8 -*-
"""E0008 - Caixa correio / mailer box (FEFCO 0427: frente rolada com tampa e lingueta, laterais de parede dupla).
Sem cola: orelhas presas entre as camadas das laterais e linguetas que travam em fendas no fundo.
Papelao microondulado (onda E, t = 1,5 mm) ou cartao grosso. C x L x A = medida interna.
Variacao fecho=lingueta|fita (29/11 11h17): fita = e-commerce, lingueta com fita autoadesiva (gruda na frente interna)
+ fita de abrir (tear strip, picote duplo) atravessando a tampa perto da frente; abas laterais da tampa terminam antes da fita.
Uso: python E0008_caixa_correio.py C L A [t] [--var dedo=sim|nao] [--var fecho=lingueta|fita]"""
from molderto import Structure, Piece, R, rect, rrect, fillet, cli
from molderto_ondulado import caixa_parede_dupla, _strip, _swap

CODE, SLUG = 'E0008', 'caixa_correio'
SIZES = [(150, 100, 50), (220, 160, 80), (300, 220, 100)]


def build(C, L, A, t=1.5, dedo='sim', fecho='lingueta'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert C >= 80 and L >= 60 and A >= 25, 'minimos: C 80, L 60, A 25 mm'
    assert L >= 2 * A * 0.45, 'caixa muito alta para a largura (as orelhas nao cabem): use L >= 0,9 A'
    assert fecho in ('lingueta', 'fita'), 'fecho = lingueta ou fita'
    fita = fecho == 'fita'
    aviso_dedo = False
    if fita:
        assert L >= 90, 'fecho=fita pede L >= 90 mm (fita de abrir + abas laterais da tampa)'
        aviso_dedo = (dedo != 'nao')
        dedo = 'nao'      # a fita de abrir substitui o recorte de dedo (lingueta colada, nao se puxa pela frente)
    nm_pt = 'Caixa correio e-commerce (fita adesiva + fita de abrir)' if fita else 'Caixa correio (mailer, tampa com lingueta)'
    nm_en = 'E-commerce mailer box (peel-and-seal + tear strip)' if fita else 'Mailer box (roll end tuck front)'
    st = Structure(CODE, SLUG, nm_pt, nm_en, 'Caixas de envio', 'FEFCO 0427' + (' + fita de abrir (tear strip) e fita autoadesiva' if fita else ''),
                   {'C': C, 'L': L, 'A': A}, t, 'Papelao microondulado onda E (1,5 mm) kraft ou branco', {'dedo': dedo, 'fecho': fecho},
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


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
