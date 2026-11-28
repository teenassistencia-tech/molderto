# -*- coding: utf-8 -*-
"""E0067 - Caixa livro (bandeja colada + lombada + capa articulada + aba frontal), peca unica de cartao.
Abre como um livro: a parede de tras e a LOMBADA, a tampa e a CAPA e a aba frontal desce POR FORA da frente.
Fecho: lingueta (a ponta da aba dobra para dentro e entra numa fenda da parede da frente) ou ima (aba quase da altura
toda, ima de disco colado por dentro da aba e outro por dentro da frente; so marcacao na montagem).
Uso: chocolate, bombom, cosmeticos, kits, presentes. C x L x A = interna.
Uso: python E0067_caixa_livro.py C L A [t] [--var fecho=lingueta|ima] [--var visor=nao|retangular]"""
import math
from molderto import Structure, Piece, R, rect, rrect, fillet, cli
from molderto_pecas import bandeja

CODE, SLUG = 'E0067', 'caixa_livro'
SIZES = [(100, 70, 30), (160, 110, 40), (220, 160, 60)]


def build(C, L, A, t=0.4, fecho='lingueta', visor='nao'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert fecho in ('lingueta', 'ima'), 'fecho = lingueta | ima'
    assert visor in ('nao', 'retangular'), 'visor = nao | retangular'
    assert C >= 60 and L >= 50 and A >= 20, 'minimos: C 60, L 50, A 20 mm'
    assert A <= 0.8 * L, 'caixa muito alta para a profundidade (capa vira tampa de caixa alta): use A <= 0,8 L'
    if fecho == 'ima': assert A >= 22, 'fecho=ima pede A >= 22 (ima de 10 mm + meia-lua de dedo na aba)'
    mont = ['Vincar todas as linhas azuis. Fibra do cartao perpendicular a dobradica da capa (vertical na faca)' + ('; C > 150: cartao 350 g obrigatorio.' if C > 150 else '.'), 'Levantar as 4 paredes da bandeja.',
            'Passar cola no lado impresso das 4 abas de canto e grudar cada uma por dentro da parede esquerda/direita. Segurar 30 s cada canto.',
            'Colocar o produto. A parede de tras e a LOMBADA; dobrar a CAPA sobre a boca da caixa e descer a ABA FRONTAL por fora da parede da frente.']
    if fecho == 'lingueta':
        mont.append('Fechar: dobrar a lingueta da ponta da aba para dentro (90 graus) e enfia-la na fenda da parede da frente. Para abrir, puxar a aba pela ponta.')
        mont.append('ATENCAO: a lingueta entra ate 10 mm na caixa, logo abaixo da borda da frente (12 a 15 mm): deixe essa folga entre o produto e a frente/topo (>= comprimento da lingueta).')
    else:
        mont.append('Ima (opcional, nao vem na faca): colar um ima de disco 10 x 2 mm por dentro da aba frontal (no meio da largura, centro a 13 mm da borda livre da aba) '
                    'e outro por dentro da parede da frente, na mesma altura (centro a 14 mm do fundo da caixa); a capa ja tem 2 mm a mais para a espessura do ima; abrir pela meia-lua da aba; usar cartao 350 g para a aba nao marcar o ima. Sem ima a aba fica so encostada.')
    mat = ('Cartao triplex 350 g (obrigatorio: C > 150)' if C > 150 else 'Cartao duplex/triplex 300 a 350 g') + \
          '; fibra PERPENDICULAR a dobradica da capa (vertical na faca); alimento: cartao proprio para contato'
    st = Structure(CODE, SLUG, 'Caixa livro (capa articulada que abre como livro)', 'Book style box (hinged cover with front flap)', 'Formatos especiais',
                   'bandeja colada (ECMA B) + lombada + capa articulada + aba frontal por fora (book style / book box em peca unica)',
                   {'C': C, 'L': L, 'A': A}, t, mat,
                   {'fecho': fecho, 'visor': visor}, mont)
    pc = Piece('caixa', 'Caixa', 'Box')
    Bx, By, Hw, g = bandeja(pc, C, L, A, t, up_paredes=(0, 0, -1), nome_base=('Fundo (por baixo)', 'Base (underside)'))
    pc.panels['PV'].pt = 'Lombada (parede de tras)'; pc.panels['PV'].en = 'Spine (back wall)'
    yH = R(By + Hw)
    # abas de cola da lombada param 1,5 mm abaixo da dobradica da capa (licao E0021)
    from shapely.geometry import Polygon as _P, box as _bx
    corte_ = _bx(-1e4, -1e4, 1e4, yH - 1.5)
    for pid in ('CVE', 'CVD'):
        p_ = pc.panels[pid]
        g_ = _P(p_.pts).intersection(corte_)
        p_.pts = [(R(x), R(y)) for x, y in g_.exterior.coords[:-1]]
        (ax0, ay0), (ax1, ay1) = p_.axis
        p_.axis = [(ax0, min(ay0, R(yH - 1.5))), (ax1, min(ay1, R(yH - 1.5)))]
        for gl in pc.glue:
            if gl['panel'] == pid:
                gg = _P(gl['poly']).intersection(_bx(-1e4, -1e4, 1e4, yH - 1.5 - 2.0))
                gl['poly'] = [(R(x), R(y)) for x, y in gg.exterior.coords[:-1]]
    pc.no_art = [n for n in pc.no_art if n['motivo'] != 'cola'] + [{'poly': gl['poly'], 'motivo': 'cola', 'tipo': 'proibido'} for gl in pc.glue]
    # ---- CAPA: da dobradica (topo da lombada) ate a borda da frente + 1 camada (aba desce por FORA da frente) + folga
    fo = R(t + 0.5 + (2.0 if fecho == 'ima' else 0.0))   # afastamento da aba frontal (face interna da aba x face externa da frente); ima: + 2 mm
    Dl = R(By + fo)
    yT = R(yH + Dl)
    # (banca r1 vinco/corte) dobradica capa/lombada: alivio R1 nas pontas (circulo centrado no canto da lombada) -> sem degrau de t e sem corte sobre o vinco
    ra = 1.0; xa = R(t + ra); h_ = math.sqrt(ra * ra - t * t); th1 = math.acos(-t / ra)
    n_ = 10
    arcT_E = [(R(t + ra * math.cos(th1 * (1 - k / n_))), R(yH + ra * math.sin(th1 * (1 - k / n_)))) for k in range(n_ + 1)]     # (0, yH+h) -> (xa, yH)
    arcT_D = [(R(Bx - x), y) for x, y in arcT_E[::-1]]                                                                        # (Bx-xa, yH) -> (Bx, yH+h)
    capa = arcT_E + arcT_D + [(Bx, yT), (0, yT)]
    pc.add('T', 'Capa (tampa)', 'Cover (lid)', 'face', capa, 'PV', [(xa, yH), (R(Bx - xa), yH)], 90)
    pc.panels['T'].vinco_recuo = (1.0, 1.0)
    pc.panels['T'].cover = rect(0, yH, Bx, yT)          # alivio e proposital: cobertura usa o painel cheio
    pv = pc.panels['PV']
    arcV_E = [(R(t + ra * math.cos(-math.pi / 2 * (1 - k / n_))), R(yH + ra * math.sin(-math.pi / 2 * (1 - k / n_)))) for k in range(n_ + 1)]   # (t, yH-1) -> (xa, yH)
    arcV_D = [(R(Bx - x), y) for x, y in arcV_E]                                                                              # (Bx-t, yH-1) -> (Bx-xa, yH)
    pv.cover = rect(t, By, R(Bx - t), yH)
    pv.pts = [(t, By), (R(Bx - t), By)] + arcV_D + arcV_E[::-1]   # canto de cima da lombada com o quarto de circulo do alivio
    for c_ in ((t, yH), (R(Bx - t), yH)):
        pc.no_art.append({'poly': [(R(c_[0] + (ra + 0.3) * math.cos(k * math.pi / 8)), R(c_[1] + (ra + 0.3) * math.sin(k * math.pi / 8))) for k in range(16)], 'motivo': 'alivio R1 da dobradica', 'tipo': 'proibido'})
    # ---- ABA FRONTAL (por fora da frente)
    if fecho == 'lingueta':
        Hf = R(max(12.0, min(15.0, 0.4 * Hw)))     # (banca r1) aba curta: fenda perto do topo, lingueta longe do produto
    else:
        Hf = R(Hw - 1.0)            # quase a altura toda (nao arrasta na mesa)
    yF = R(yT + Hf)
    af = rect(0, yT, Bx, yF)
    rc = 3.0                         # cantos livres da aba arredondados R3 (nao rasga/descasca no uso)
    af = fillet(af, {2: rc, 3: rc})
    pc.add('AF', 'Aba frontal', 'Front flap', 'face', af, 'T', [(0, yT), (Bx, yT)], 90)
    if fecho == 'ima':   # (banca r1) meia-lua de dedo R10 x 6 mm na borda livre da aba
        from molderto_pecas import recorte_meia_lua
        p_ = pc.panels['AF']; p_.cover = p_.pts
        p_.pts = recorte_meia_lua(p_.pts, R(Bx / 2), R(yF + 4.0), 10.0, 2.0)
        pc.no_art.append({'poly': [(R(Bx / 2 + 10.5 * math.cos(k * math.pi / 24)), R(yF + 4.0 + 10.5 * math.sin(k * math.pi / 24))) for k in range(24, 49)], 'motivo': 'meia-lua de dedo', 'tipo': 'proibido'})
    pc.box = {'bbox': (0, Bx, -fo, By, -Hw, 0), 'bbox_cobertura': (0, Bx, 0, By, -Hw, 0),
              'faces': ['z0', 'z1', 'x0', 'x1', 'y0', 'y1'], 'planos_extra': {'y0': (1, 0.0), 'yAF': (1, -fo)}}   # bbox vai ate a aba (-fo); a face y0 continua na parede da frente (y = 0)
    # parte da frente coberta pela aba: so cor (sem logo/texto)
    sf = R(Hw - Hf)                  # altura (a partir do fundo) onde a aba termina
    cob = rect(t, -Hw, Bx - t, R(-sf + 1.0))
    pc.no_art.append({'poly': cob, 'motivo': 'coberto pela aba frontal da capa', 'tipo': 'evitar_texto'})
    if fecho == 'lingueta':
        wl = R(max(25.0, min(50.0, 0.35 * Bx)))
        Lt = R(max(8.0, min(10.0, 0.25 * L)))      # (banca r1) 8 a 10 mm: fica fora do espaco do produto
        x0 = R(Bx / 2 - wl / 2); x1 = R(Bx / 2 + wl / 2)
        rk = R(min(0.4 * Lt, 5.0))
        tk = fillet([(x0, R(yF + 1.0)), (R(x1 - 1.0 / Lt), R(yF + 1.0)), (R(x1 - 1.0), R(yF + Lt)), (R(x0 + 1.0), R(yF + Lt))], {2: rk, 3: rk})
        # (banca r1) raiz da lingueta com R1 (concavo, centro em (x1 + 1, yF + 1)) e vinco recuado 1 mm
        rr_ = [(R(x1 + 1.0 - math.cos(k * math.pi / 16)), R(yF + 1.0 - math.sin(k * math.pi / 16))) for k in range(9)]   # (x1, yF+1) -> (x1+1, yF)
        rrD = rr_[::-1]                                     # (x1+1, yF) -> (x1, yF+1)
        rrE = [(R(Bx - x), y) for x, y in rr_]              # (x0, yF+1) -> (x0-1, yF)   (simetrico: x0 = Bx - x1)
        corpo = fillet([(x1, R(yF + 1.0)), (R(x1 - 1.0), R(yF + Lt)), (R(x0 + 1.0), R(yF + Lt)), (x0, R(yF + 1.0))], {1: rk, 2: rk})
        tk = rrD + corpo[1:-1] + rrE
        lg = pc.add('LG', 'Lingueta', 'Tuck tab', 'tuck', tk, 'AF', [(R(x0 - 1.0), yF), (R(x1 + 1.0), yF)], 90)
        lg.vinco_recuo = (1.0, 1.0)
        pc.box['planos_extra']['zLG'] = (2, R(-Hw + Hf))
        pc.no_art.append({'poly': tk, 'motivo': 'lingueta (entra na caixa pela fenda)', 'tipo': 'escondido_aceita_sangria'})
        # fenda na parede da frente: centro na altura sf a partir do fundo; largura = lingueta + 1; altura 3 mm R1,5
        ys = R(-sf)
        fd = rrect(R(x0 - 0.5), R(ys - 1.5), R(x1 + 0.5), R(ys + 1.5), 1.5)
        pc.extra_cuts.append({'pts': fd, 'closed': True, 'nome': 'fenda da lingueta'})
        pc.no_art.append({'poly': fd, 'motivo': 'fenda da lingueta', 'tipo': 'proibido'})
        pc.checks.append(('fenda >= 2 mm do vinco do fundo', R(sf - 1.5), max(2.0, R(sf - 1.5)), 0.01))
        pc.checks.append(('ponte fenda-borda da frente >= 8 mm', R(Hw - sf - 1.5), max(8.0, R(Hw - sf - 1.5)), 0.01))
        pc.checks.append(('lingueta cabe dentro da caixa (Lt <= L/2)', Lt, min(Lt, L / 2), 0.01))
        pc.checks.append(('fenda = lingueta + 2 x 0,5', R(x1 - x0 + 1.0), R(wl + 1.0), 0.01))
        cot_lg = [(yF, R(yF + Lt), '%g' % Lt)]
    else:
        cot_lg = []
        zi = R(Hf - 13.0)            # centro do ima a 13 mm da borda livre da aba (meia-lua vai ate 6 mm)
        assert zi >= 6.0, 'ima nao cabe na aba'
        pc.box['ima'] = {'diametro_mm': 10, 'centro_aba': (R(Bx / 2), R(yT + zi)), 'centro_frente': (R(Bx / 2), R(-(Hw - zi)))}
        pc.checks.append(('ima: centro da aba e da frente na mesma altura', R(Hw - zi), R(Hw - zi), 0.01))
    # ---- ARTE
    if fecho == 'ima':   # frente quase toda coberta pela aba (so 1 mm aparece embaixo): sai da lista de faces de arte, fica so cor
        pc.art = [a for a in pc.art if a['panel'] != 'PF']
        pc.so_cor.append('PF')
    pc.art[0]['nota'] = 'face de BAIXO (externa)'
    for a in pc.art:
        if a['panel'] == 'PV': a['nota'] = 'LOMBADA: titulo/nome do produto (como lombada de livro, texto na horizontal)'
        if a['panel'] == 'PF': a['nota'] = 'parede da frente: so a faixa de baixo aparece (resto coberto pela aba frontal)'
    pc.art.append({'panel': 'T', 'up3d': (0, 1, 0), 'principal': True,
                   'nota': 'CAPA (topo): texto de pe para quem olha a caixa de frente (topo do texto para o lado da lombada)'})
    pc.art.append({'panel': 'AF', 'up3d': (0, 0, -1), 'principal': False,
                   'nota': 'aba frontal (vista de frente): face secundaria (nome/sabor)'})
    if visor != 'nao':
        m = R(max(21.0, 0.2 * min(Bx, Dl)))
        assert min(Bx, Dl) - 2 * m >= 25, 'visor: caixa pequena demais (janela < 25 mm com moldura de 21 mm)'
        vp = rrect(m, R(yH + m), R(Bx - m), R(yT - m), 4.0)
        pc.extra_cuts.append({'pts': vp, 'closed': True, 'nome': 'visor'})
        pc.no_art.append({'poly': vp, 'motivo': 'visor (abertura; acetato colado por dentro com 8 mm de sobra)', 'tipo': 'proibido'})
        for a in pc.art:   # (banca r1 arte) logo na faixa da moldura entre a lombada e o visor
            if a['panel'] == 'T':
                a['area_logo'] = [(6.0, R(yH + 3.5)), (R(Bx - 6.0), R(yH + 3.5)), (R(Bx - 6.0), R(yH + m - 3.5)), (6.0, R(yH + m - 3.5))]
                a['nota'] += '; com visor: logo na faixa entre a lombada e o visor'
    pc.panels['T'].label_dy = R(-0.18 * Dl) if visor == 'nao' else R(-(Dl / 2 - m / 2))   # nome da capa fora do LOGO AQUI / do visor
    if visor != 'nao': pc.panels['AF'].label_dy = R(-0.3 * Hf)
    if fecho == 'lingueta': pc.panels['PF'].label_dy = R(-6.0)   # nome da frente longe da fenda
    pc.checks.append(('capa = boca + afastamento da aba (By + t + 0,5 [+ 2 ima])', Dl, By + t + 0.5 + (2.0 if fecho == 'ima' else 0.0), 0.01))
    pc.checks.append(('aba frontal menor que a parede', Hf, min(Hf, Hw - 1.0), 0.01))
    pc.cotas_v = [(-Hw, 0, '%g' % Hw), (0, By, '%g' % By), (By, yH, '%g' % Hw), (yH, yT, '%g' % Dl), (yT, yF, '%g' % Hf)] + cot_lg
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
