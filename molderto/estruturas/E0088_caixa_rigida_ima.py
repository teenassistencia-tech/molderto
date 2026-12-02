# -*- coding: utf-8 -*-
"""E0088 - Caixa rigida com fecho magnetico (cartonagem, tipo livro / "caixa ima").
Caixa rigida de presente com tampa articulada: CAPA (4 cartoes de papelao rigido - base, lombada, tampa e aba da frente -
unidos por um papel de revestimento com vaos de dobradica) + BANDEJA rigida (miolo + revestimento, igual ao fundo da E0086)
colada na base e na lombada. A aba da frente fecha sobre a parede da frente da bandeja com IMAS de neodimio embutidos
(furo no cartao da aba e na parede da frente do miolo da bandeja, escondidos sob o papel).
C x L x A = medida INTERNA da bandeja (C = largura da frente, L = profundidade, A = altura).
Tampa + aba formam um L rigido (a aba e fixa a 90 graus na tampa); a unica dobradica que abre e a da lombada.
Uso: python E0088_caixa_rigida_ima.py C L A [t] [--var fecho=ima|nenhum] [--var imas=auto|1|2] [--var forro=sim|nao] [--var puxador=fita|nenhum]"""
from shapely.geometry import Polygon
from molderto import Structure, Piece, R, rect, circle, cli
from E0086_caixa_rigida_tampa_fundo import miolo, revestimento, PAPEL

CODE, SLUG = 'E0088', 'caixa_rigida_ima'
SIZES = [(120, 90, 40), (220, 160, 70), (300, 230, 100)]
FITA = 0.12          # fita kraft dos cantos da bandeja
O = 2.0              # beiral da capa alem da bandeja (laterais)
TURN = 15.0          # virada total do papel da capa (borda t + virada interna)


def _board(pid, nome, en, w, h, t, nota):
    pc = Piece(pid, nome, en); pc.meio_corte_v = False
    pc.add('C', nome, en, 'face', rect(0, 0, w, h))
    pc.box = {'bbox': (0, w, 0, h, 0, 0), 'faces': ['z0']}
    pc.no_art.append({'poly': pc.panels['C'].pts, 'motivo': 'papelao rigido: nao e impresso (vai revestido)', 'tipo': 'escondido_aceita_sangria'})
    pc.cotas_h = [(0, w, '%g' % w)]; pc.cotas_v = [(0, h, '%g' % h)]
    pc.so_cor = []
    pc.nota = nota
    return pc


def capa_revest(pc, W, Dl, Hs, Db, Hf, J0, J1, J2, t, V, rJ1=1.0):
    """Papel da capa visto pelo lado IMPRESSO (de fora), aberto: AB (aba, embaixo) | TA (tampa) | LO (lombada) | BA (base, em cima).
    Raiz = tampa (z = 0 = topo da tampa); aba, lombada e base dobram para longe de quem olha."""
    yS = R(Dl + J1 + Hs)                 # dobra lombada -> base (quina de baixo da lombada)
    yE = R(yS + J0 + Db)                 # ponta da base (frente da base)
    yF = R(-(J2 + Hf))                   # ponta da aba (borda de baixo da aba)
    pc.add('TA', 'Tampa (topo)', 'Lid top', 'face', rect(0, 0, W, Dl))
    pc.add('AB', 'Aba da frente (fecho)', 'Front flap', 'face', rect(0, yF, W, 0), 'TA', [(0, 0), (W, 0)], 90)
    pc.add('LO', 'Lombada (costas)', 'Spine (back)', 'face', rect(0, Dl, W, yS), 'TA', [(0, Dl), (W, Dl)], 90)
    pc.add('BA', 'Base (por baixo)', 'Base (underside)', 'face', rect(0, yS, W, yE), 'LO', [(0, yS), (W, yS)], 90)
    # cartoes (faixa onde cada cartao fica colado) - borda lateral so no trecho do cartao; nos vaos da dobradica o papel termina rente
    boards = {'TA': (0.0, Dl, None, None), 'LO': (R(Dl + J1), yS, None, None), 'BA': (R(yS + J0), yE, None, 'fim'),
              'AB': (yF, R(-J2), 'fim', None)}
    for pid, (a, b, ea, eb) in boards.items():
        L = b - a
        for lado in ('E', 'D'):
            sx = -1 if lado == 'E' else 1
            xe = 0.0 if lado == 'E' else W
            xb = R(xe + sx * t); xv = R(xe + sx * (t + V))
            bid = 'S' + lado + pid
            pc.add(bid, 'Borda lateral', 'Side edge', 'borda', rect(min(xe, xb), a, max(xe, xb), b), pid, [(xe, a), (xe, b)], 90)
            # virada: 45 graus nas pontas de canto externo (encontra a virada da ponta em meia-esquadria); nas pontas de dobradica recua 1 mm + 45 graus
            ia = 0.0 if ea else 1.0
            ib = 0.0 if eb else (rJ1 if pid == 'TA' else 1.0)   # (banca vinco r1) tampa: virada recua t + 0,5 do lado da lombada (nao apoia no topo da lombada)
            ca = V if ea else min(V, max(0.0, (L - ia - ib - 10) / 2))
            cb = V if eb else min(V, max(0.0, (L - ia - ib - 10) / 2))
            va, vb = R(a + ia), R(b - ib)
            vp = [(xb, va), (xb, vb), (xv, R(vb - cb)), (xv, R(va + ca))]
            if not Polygon(vp).exterior.is_ccw: vp = vp[::-1]
            vid = 'V' + lado + pid
            pc.add(vid, 'Virada interna', 'Turn-in', 'virada', vp, bid, [(xb, va), (xb, vb)], 90)
    # pontas (frente da base e borda de baixo da aba): borda com t a mais de cada lado (envolve a quina do cartao) + virada em meia-esquadria
    for pid, y0, sg in (('BA', yE, 1), ('AB', yF, -1)):
        yb = R(y0 + sg * t); yv = R(yb + sg * V)
        eid = 'E' + pid
        pc.add(eid, 'Borda da ponta', 'End edge', 'borda', rect(-t, min(y0, yb), W + t, max(y0, yb)), pid, [(0, y0), (W, y0)], 90)
        vp = [(0, yb), (W, yb), (R(W - V), yv), (V, yv)]
        if not Polygon(vp).exterior.is_ccw: vp = vp[::-1]
        pc.add('V' + pid, 'Virada interna', 'Turn-in', 'virada', vp, eid, [(0, yb), (W, yb)], 90)
    # marcas de posicao dos cartoes nos vaos da dobradica (vinco LEVE: o papel flexiona ali ao abrir)
    pc.vincos_extra += [{'id': 'M_LO', 'pts': [(0, R(Dl + J1)), (W, R(Dl + J1))], 'nota': 'dobradica da tampa: inicio do cartao da lombada (vinco leve / marca)'},
                        {'id': 'M_AB', 'pts': [(0, R(-J2)), (W, R(-J2))], 'nota': 'quina tampa-aba (fixa a 90 graus): inicio do cartao da aba (vinco leve / marca)'}]
    # caixa montada no referencial da faca: topo da tampa em z = 0, frente da capa (face da aba) em y = 0
    Zb = R(-(J1 + Hs)); Yb = R(Dl - J0 - Db); Zf = R(-(J2 + Hf))
    pc.box = {'bbox': (0, W, 0, Dl, Zb, 0), 'faces': ['z1', 'z0', 'y1'], 'bbox_cobertura': (0, W, Yb, Dl, Zb, 0),
              'planos_extra': {'dentro_tampa': (2, -t), 'dentro_lombada': (1, R(Dl - t)), 'dentro_base': (2, R(Zb + t)),
                               'frente_base': (1, Yb), 'dentro_aba': (1, t), 'pe_aba': (2, Zf)}}
    from shapely.ops import unary_union
    faces = (('TA', (0, 1, 0), {'principal': True, 'nota': 'TAMPA = face principal da logo; texto de pe para quem olha a caixa pela frente (borda de CIMA do arquivo = lado da lombada/dobradica)'}),
             ('AB', (0, 0, 1), {'nota': 'ABA DA FRENTE (fecho com ima): face da frente com a caixa fechada; texto de pe (borda de CIMA da aba no arquivo = topo da aba, junto da tampa); o ima fica atras do centro da aba'}),
             ('LO', (0, 0, 1), {'nota': 'LOMBADA (costas): texto de pe; o trecho junto da tampa (%g mm) e a dobradica: sem texto' % J1}),
             ('BA', (0, 1, 0), {'nota': 'BASE por baixo (dados, selo, @)'}))
    for pid, up, ex in faces:
        parts = [pc.panels[pid].poly, pc.panels['SE' + pid].poly, pc.panels['SD' + pid].poly]
        if 'E' + pid in pc.panels: parts.append(pc.panels['E' + pid].poly)
        pg = unary_union(parts).buffer(0)
        pg = pg.simplify(0.001)
        pc.art.append(dict({'panel': pid, 'up3d': up, 'poligono': [(R(x), R(y)) for x, y in pg.exterior.coords[:-1]]}, **ex))
    for k, p in list(pc.panels.items()):
        if p.role == 'borda':
            pc.no_art.append({'poly': p.pts, 'tipo': 'evitar_texto', 'motivo': 'borda do cartao (espessura %g mm): so cor/arte continua, sem texto' % t})
    pc.no_art += [{'poly': rect(0, Dl, W, R(Dl + J1)), 'tipo': 'evitar_texto', 'motivo': 'dobradica da tampa (papel flexiona): sem texto'},
                  {'poly': rect(0, R(-J2), W, 0), 'tipo': 'evitar_texto', 'motivo': 'quina tampa-aba (aresta): sem texto'},
                  {'poly': rect(0, yS, W, R(yS + J0)), 'tipo': 'evitar_texto', 'motivo': 'quina de baixo da lombada: sem texto'}]
    vir = [k for k in pc.panels if k.startswith('V')]
    pc.so_cor = vir
    cor = lambda k: k[-2:] if k[1] in 'ED' and len(k) == 4 else k[1:]
    pc.so_cor_info = {k: {'cor_de': cor(k), 'nota': 'virada interna (%g mm, aparece ~3 mm na borda do forro com a caixa aberta): so cor/padrao, sem texto' % V} for k in vir}
    pc.vinco_leve = 'papel: vinco LEVE ou so marcacao (a dobra real e feita na quina do papelao; nas dobradicas o papel flexiona entre os cartoes)'
    pc.cotas_h = [(-t - V, 0, '%g' % R(t + V)), (0, W, '%g' % W), (W, R(W + t + V), '%g' % R(t + V))]
    pc.cotas_v = [(R(yF - t - V), yF, '%g' % R(t + V)), (yF, R(-J2), '%g' % Hf), (R(-J2), 0, '%g' % J2), (0, Dl, '%g' % Dl), (Dl, R(Dl + J1), '%g' % J1),
                  (R(Dl + J1), yS, '%g' % Hs), (yS, R(yS + J0), '%g' % J0), (R(yS + J0), yE, '%g' % Db), (yE, R(yE + t + V), '%g' % R(t + V))]
    return {'yS': yS, 'yE': yE, 'yF': yF}


def build(C, L, A, t=2.0, fecho='ima', imas='auto', forro='sim', puxador='nenhum'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert 1.2 <= t <= 3.0, 'papelao rigido de 1,2 a 3 mm (t)'
    assert C >= 60 and L >= 50 and A >= 20, 'minimos: C 60, L 50, A 20 mm'
    assert C <= 450 and L <= 400 and A <= 200, 'maximos: C 450, L 400, A 200 mm'
    assert fecho in ('ima', 'nenhum') and forro in ('sim', 'nao') and imas in ('auto', '1', '2') and puxador in ('fita', 'nenhum')
    # ---- bandeja (= fundo da E0086)
    He = R(A + t)
    Vb = R(A - 1.0)
    st = Structure(CODE, SLUG, 'Caixa rígida com fecho magnético (tipo livro)', 'Rigid magnetic closure box (book style)', 'Tampa encaixada',
                   'rigid magnetic closure box / caixa ima: capa de 4 cartoes rigidos (base, lombada, tampa, aba) unidos por papel com vaos de dobradica + bandeja rigida (cruz com meio-corte V) revestida, colada na base e na lombada; imas embutidos na aba e na frente da bandeja',
                   {'C': C, 'L': L, 'A': A}, t,
                   'Cartoes: papelao rigido (paraná / cinza) %g mm; revestimento: papel couche 115 a 150 g, color plus 120 g ou kraft 120 g; forro: o mesmo papel ou papel liso 90 a 120 g; imas de neodimio' % t,
                   {'fecho': fecho, 'imas': imas, 'forro': forro, 'puxador': puxador}, [])
    bm = Piece('bandeja_miolo', 'Bandeja - miolo (PAPELAO %g mm - mesa/V)' % t, 'Tray - board'); bm.meio_corte_v = True
    Ce, Le, He2 = miolo(bm, C, L, A, t, (0, 0, -1), ('Fundo da bandeja (por baixo)', 'Tray base (underside)'))
    bm.no_art.append({'poly': bm.panels['B'].pts, 'motivo': 'miolo de papelao: nao e impresso (vai revestido)', 'tipo': 'escondido_aceita_sangria'})
    br = Piece('bandeja_revest', 'Bandeja - revestimento (PAPEL - faca de contorno)', 'Tray - wrap')
    Eb = revestimento(br, Ce, Le, He, t, Vb, (0, 0, -1), ('Fundo da bandeja (por baixo)', 'Tray base (underside)'), False)
    br.art = [a for a in br.art if a['panel'] in ('PE', 'PD')]
    for a in br.art:
        a['nota'] = 'lateral da bandeja: aparece com a caixa fechada entre a base e a tampa (recuada %g mm); texto de pe' % O
    for w, mot in (('B', 'fundo da bandeja: colado na base da capa (nao aparece)'), ('PF', 'frente da bandeja: coberta pela aba com a caixa fechada; aparece so com a caixa aberta (so cor)'),
                   ('PV', 'parede de tras: colada na lombada (nao aparece)')):
        br.no_art.append({'poly': br.panels[w].pts, 'motivo': mot, 'tipo': 'evitar_texto' if w == 'PF' else 'escondido_aceita_sangria'})
    # ---- capa
    Wg = R(Ce + 2 * (2 * PAPEL + FITA))                # bandeja revestida por fora: largura
    Dg = R(Le + 2 * PAPEL + 2 * FITA)                  # profundidade
    Hg = R(He + 2 * PAPEL)                             # altura
    W = R(Wg + 2 * O)
    f = R(0.5 + 2 * PAPEL)                             # folga aba x frente da bandeja (+ virada e forro da aba)
    Db = R(Dg + 2 * PAPEL)                             # base: bandeja + reforco da dobradica (desce pela lombada) + virada
    Hs = R(t + Hg + 2 * PAPEL + 0.3)                   # lombada: base + papel + bandeja + forro da tampa + 0,3
    s = R(2 * PAPEL + 0.3)                             # sobra de papel na dobradica (abre 180 graus sem forcar)
    J1 = R(t + s)                                      # vao da dobradica tampa-lombada (cobre a espessura da tampa + sobra; abre 180 graus)
    J2 = R(t + 0.2)                                    # quina FIXA tampa-aba (L rigido, nao flexiona): so a espessura da tampa + 0,2
    J0 = R(t + 0.2)                                    # vao lombada -> base (o papel passa por baixo da ponta da lombada)
    Dl = R(Db + f + 2 * t)                             # tampa cobre a aba (frente) e a lombada (tras)
    Hf = R(Hs - 1.0 - 0.2)                             # aba: topo encosta sob a tampa, pe ~1 mm acima da mesa
    V = R(TURN - t)
    assert Hf >= V + 6, 'aba baixa demais para a virada'
    cr = Piece('capa_revest', 'Capa - revestimento (PAPEL - faca de contorno)', 'Case - wrap')
    info = capa_revest(cr, W, Dl, Hs, Db, Hf, J0, J1, J2, t, V, rJ1=R(t + 0.5))
    cr.checks += [('capa: tampa = base + folga da aba + aba (t) + lombada (t)', Dl, R(Db + f + 2 * t), 0.01),
                  ('capa: base = bandeja revestida (prof.) + reforco + virada', Db, R(Dg + 2 * PAPEL), 0.01),
                  ('capa: lombada = base (t) + bandeja revestida + 2 papeis + 0,3', Hs, R(t + Hg + 2 * PAPEL + 0.3), 0.01),
                  ('capa: largura = bandeja revestida + 2 x %g de beiral' % O, W, R(Wg + 2 * O), 0.01),
                  ('dobradica da lombada: vao = t + sobra (>= t + 2 papeis)', J1, R(t + s), 0.01),
                  ('quina fixa tampa-aba: vao = t + 0,2', J2, R(t + 0.2), 0.01),
                  ('folga aba x bandeja >= 0,5 mm (descontados virada e forro)', R(f - 2 * PAPEL), 0.5, 0.01)]
    ct = _board('capa_tampa', 'Capa - cartao da TAMPA (PAPELAO %g mm - guilhotina)' % t, 'Case - lid board', W, Dl, t, 'tampa')
    cl = _board('capa_lombada', 'Capa - cartao da LOMBADA (PAPELAO %g mm - guilhotina)' % t, 'Case - spine board', W, Hs, t, 'lombada')
    cb = _board('capa_base', 'Capa - cartao da BASE (PAPELAO %g mm - guilhotina)' % t, 'Case - base board', W, Db, t, 'base')
    ca = _board('capa_aba', 'Capa - cartao da ABA (PAPELAO %g mm - guilhotina + furo)' % t, 'Case - flap board', W, Hf, t, 'aba')
    # ---- imas
    d = 0.0; xs_g = []
    if fecho == 'ima':
        d = 12.0 if (Hf >= 40 and A >= 40) else 10.0
        n = (1 if W < 140 else 2) if imas == 'auto' else int(imas)
        xs_g = [R(W / 2)] if n == 1 else [R(W / 2 - Wg / 4), R(W / 2 + Wg / 4)]
        rh = R((d + 0.4) / 2)
        zc = R(1.0 + Hf / 2)                       # centro do ima: meio da aba (cartao simetrico, nao tem lado errado)
        zm0 = R(t + 2 * PAPEL)                     # pele de fora do miolo da bandeja (sobre a base + virada + papel da bandeja)
        v = R(zc - zm0)
        assert v - rh >= t + 1.5 and He - v - rh >= 3, 'ima nao cabe na parede da frente da bandeja (aumente A)'
        for xg in xs_g:
            assert rh + 8 <= xg <= W - rh - 8
            ca.extra_cuts.append({'pts': circle(xg, R(Hf / 2), rh, 40), 'closed': True, 'nome': 'furo do ima Ø%g (ima Ø%g)' % (d + 0.4, d)})
            xm = R(xg - O - (Wg - Ce) / 2)
            bm.extra_cuts.append({'pts': circle(xm, R(-v), rh, 40), 'closed': True, 'nome': 'furo do ima Ø%g (ima Ø%g)' % (d + 0.4, d)})
        ca.checks.append(('ima: centro na metade da aba', R(Hf / 2), R(zc - 1.0), 0.01))
        bm.checks.append(('ima: furo da bandeja na mesma altura do furo da aba (mesa = 0)', R(zm0 + v), zc, 0.01))
    pcs = [cr, ct, cl, cb, ca, bm, br]
    # ---- forro inteirico tampa + aba (L fixo: colado com a aba ja a 90 graus) e reforco da dobradica da lombada
    Wf = R(W - 6)
    Ha = R(Hf - 3.0 + 0.2)                             # aba: do pe + 3 ate o topo do cartao + 0,2 da quina
    Ht = R(Db + f - (t + 0.5))                         # tampa: da face de dentro da aba ate t + 0,5 antes da lombada
    fo = Piece('forro_tampa_aba', 'Forro da tampa + aba (papel, inteirico)', 'Lid + flap liner')
    fo.add('FA', 'Forro da aba', 'Flap liner', 'face', rect(0, 0, Wf, Ha))
    fo.add('FT', 'Forro da tampa', 'Lid liner', 'face', rect(0, Ha, Wf, R(Ha + Ht)), 'FA', [(0, Ha), (Wf, Ha)], -90)
    fo.box = {'bbox': (0, Wf, 0, Ha, 0, Ht), 'faces': ['z0', 'y1']}
    fo.art.append({'panel': 'FA', 'up3d': (0, 1, 0), 'nota': 'forro da aba (lado de dentro): borda de CIMA = topo da aba (quina com a tampa); lido com a caixa aberta, de frente para a aba'})
    fo.art.append({'panel': 'FT', 'up3d': (0, 0, -1), 'principal': False, 'nota': 'forro da tampa (lado de dentro): com a caixa aberta a tampa fica em pe atras e o TOPO da arte fica na quina com a aba (borda de BAIXO desta faixa no arquivo): girar a arte 180 graus no arquivo'})
    fo.vinco_leve = 'papel: vinco LEVE na quina tampa-aba (dobrar a 90 graus antes de colar)'
    fo.cotas_h = [(0, Wf, '%g' % Wf)]; fo.cotas_v = [(0, Ha, '%g' % Ha), (Ha, R(Ha + Ht), '%g' % Ht)]
    fo.checks.append(('forro: 3 mm da borda nas laterais', Wf, R(W - 6), 0.01))
    fo.checks.append(('forro da tampa termina t + 0,5 antes da lombada', R(Ht), R(Db + f - t - 0.5), 0.01))
    pcs.append(fo)
    rf = Piece('reforco_lombada', 'Reforco da dobradica da lombada (papel do forro ou tecido de encadernacao)', 'Spine hinge reinforcement')
    Wr = R(W - 2)                                      # (banca corte r2) 1 mm da borda: apoia os cantos do entalhe de J1
    Rt, Rl = R(2 * t + J1 + 12.0), R(Hs - 1.0)         # (banca vinco r2) topo da lombada + vao + ponta da tampa + 12 mm
    rf.add('RL', 'Reforco - parte da lombada', 'Reinforcement - spine', 'face', rect(0, 0, Wr, Rl))
    rf.add('RT', 'Reforco - parte da tampa', 'Reinforcement - lid', 'face', rect(0, Rl, Wr, R(Rl + Rt)), 'RL', [(0, Rl), (Wr, Rl)], -90)
    rf.box = {'bbox': (0, Wr, 0, Rl, 0, Rt), 'faces': ['z0']}
    rf.no_art.append({'poly': rf.panels['RL'].pts, 'tipo': 'escondido_aceita_sangria', 'motivo': 'fica atras da parede de tras da bandeja'})
    rf.so_cor = ['RT']; rf.so_cor_info = {'RT': {'cor_de': 'FT', 'cor_de_peca': 'forro_tampa_aba', 'nota': 'faixa da dobradica vista por dentro (topo da lombada + vao %g + ponta da tampa; 12 mm ficam sob o forro): so cor, a mesma do forro da tampa' % J1}}
    rf.vinco_leve = 'papel/tecido: sem vinco (a tira e afundada na dobradica com a espatula)'
    rf.cotas_h = [(0, Wr, '%g' % Wr)]; rf.cotas_v = [(0, Rl, '%g' % Rl), (Rl, R(Rl + Rt), '%g' % Rt)]
    pcs.append(rf)
    if forro == 'sim':
        fo = Piece('forro_bandeja', 'Forro da bandeja (papel)', 'Tray liner')
        cf, lf = R(C - 2 * PAPEL - 1.0), R(L - 2 * PAPEL - 1.0)
        fo.add('F', 'Forro da bandeja', 'Tray liner', 'face', rect(0, 0, cf, lf))
        fo.box = {'bbox': (0, cf, 0, lf, 0, 0), 'faces': ['z0']}
        fo.art.append({'panel': 'F', 'up3d': (0, 1, 0), 'nota': 'forro do piso da bandeja: borda de CIMA do arquivo = lado da lombada (tras)'})
        fo.cotas_h = [(0, cf, '%g' % cf)]; fo.cotas_v = [(0, lf, '%g' % lf)]
        fo.checks.append(('forro = vao interno - papel das viradas - 1 mm', cf, R(C - 2 * PAPEL - 1.0), 0.01))
        pcs.append(fo)
    if puxador == 'fita':
        zf = rect(R(W / 2 - 10), R(info['yF'] - t - V), R(W / 2 + 10), R(info['yF'] + 12))
        cr.no_art.append({'poly': zf, 'tipo': 'evitar_texto', 'motivo': 'fita de puxar (sai pelo pe da aba): sem texto'})
    st.pieces += pcs
    esp = {1.2: '1', 1.5: '1,5', 2.0: '2', 2.5: '2', 3.0: '3'}.get(t, '%g' % (int(t * 2) / 2))
    st.montagem = [
        'CARTOES DA CAPA: cortar na guilhotina os 4 retangulos (tampa %g x %g, lombada %g x %g, base %g x %g, aba %g x %g mm) com a fibra paralela a largura (%g).' % (W, Dl, W, Hs, W, Db, W, Hf, W),
        ('IMAS: vazar os furos Ø%g na aba e na parede da FRENTE do miolo da bandeja. Encostar dois imas, marcar as faces que se ATRAEM, e colar (cola de contato/epoxi) o ima da aba e o da bandeja com essas faces viradas uma para a outra (aba: face de dentro; bandeja: face de fora). Imas Ø%g x %s mm (rentes ao papelao).' % (d + 0.4, d, esp)) if fecho == 'ima'
        else 'SEM IMA: a aba fecha so por encosto (para fecho com fita, colar uma fita de cetim sob o papel da aba e outra sob a base antes de revestir).',
        'BANDEJA - MIOLO: meio-corte em V 90 graus nas 4 linhas LARANJA pelo lado de DENTRO; levantar as paredes (frente e verso por fora das laterais), colar as pontas com PVA e fechar os cantos com fita kraft gomada.',
        'BANDEJA - REVESTIMENTO: cola em todo o verso do papel; assentar o miolo no centro; subir frente e verso, dobrar as 4 orelhas; virar borda e virada; subir as laterais e virar. Forro no piso (se tiver).',
        'CAPA - REVESTIMENTO: cola em todo o verso do papel. Assentar os 4 cartoes nas faixas marcadas: TAMPA no meio; LOMBADA a %g mm da tampa (marca de vinco leve) e BASE logo depois da lombada (vao de %g mm); ABA a %g mm do outro lado da tampa. Esfregar.' % (J1, J0, J2),
        'Virar as pontas primeiro (frente da base e pe da aba): a borda da ponta tem %g mm a mais de cada lado: dobrar essa sobra em volta da quina do cartao. Depois virar as laterais de cada cartao (nos vaos da dobradica o papel termina rente, sem virada).' % t,
        'QUINA TAMPA-ABA: dobrar a aba a 90 graus para baixo (ela fica FIXA, formando um L com a tampa) e colar o FORRO INTEIRICO da tampa + aba com a quina ja a 90 graus (vinco leve na quina): parte da aba do pe + 3 mm ate a quina, parte da tampa ate %g mm antes da lombada.' % R(t + 0.5),
        ('PUXADOR DE FITA: antes de colar o forro, colar uma fita de cetim de 10 a 15 mm no meio do pe da aba, por dentro (sobre a virada), saindo ~25 mm para baixo; o forro prende a ponta. ' if puxador == 'fita' else '') +
        'DOBRADICA DA LOMBADA: com a tampa ABERTA a 90 graus (em pe atras da lombada), colar o REFORCO: a parte comprida na face de dentro da lombada (de 1 mm da base ate o topo), depois afundar com a espatula colando no topo da lombada, no vao e na ponta da tampa, e assentar os 12 mm restantes na face de dentro da tampa (o forro da tampa termina por cima). NAO colar com a caixa fechada nem com a tampa deitada a 180 graus. Secar 30 min.',
        'MONTAR: com a lombada a 90 graus, passar PVA no fundo e na parede de tras da bandeja e encaixa-la na base, encostada no reforco da lombada e centrada (%g mm de beiral de cada lado). Fechar a tampa (a aba desce junto e o ima puxa) e secar 2 h sob peso leve com a caixa fechada.' % O]
    st.params['capa'] = {'largura_mm': W, 'tampa_mm': Dl, 'lombada_mm': Hs, 'base_mm': Db, 'aba_mm': Hf, 'vao_dobradica_mm': J1, 'vao_base_mm': J0, 'virada_mm': V}
    st.params['bandeja_por_fora_mm'] = [Wg, Dg, Hg]
    st.params['caixa_fechada_por_fora_mm'] = [W, R(Dl), R(Hs + t)]
    if fecho == 'ima':
        st.params['imas'] = {'quantidade': len(xs_g), 'diametro_mm': d, 'espessura_mm': esp, 'furo_mm': R(d + 0.4), 'x_mm': xs_g, 'altura_centro_mm': R(1.0 + Hf / 2)}
    st.params['ficha_faca'] = ('CARTOES DA CAPA (papelao %g mm): 4 retangulos de guilhotina (sem dobra); furo Ø%s do ima na aba (vazador/broca/mesa). '
                               'MIOLO DA BANDEJA: mesa (faca oscilante + V 90 nas linhas laranja, lado de dentro) ou faca de aco 3 pt ate 2 mm + V; furo do ima na parede da frente. '
                               'PAPEIS (capa, bandeja, forros, reforco): faca so de contorno (entalhes das dobradicas e trechos de 1 mm entre chanfro e entalhe: em faca de aco saem com raio ~0,5, aceito; plotter/mesa corta exato); dobras com vinco LEVE ou so marcacao; cola em toda a area do verso. '
                               'Capa: virada %g mm; vao da dobradica %g mm (tampa-lombada e tampa-aba); vao lombada-base %g mm. Bandeja: orelhas %g mm, virada %g mm.') % (
                                   t, ('%g' % R(d + 0.4)) if d else '-', V, J1, J0, Eb, Vb)
    st.params['pecas_material'] = {'capa_revest': 'papel', 'capa_tampa': 'papelao rigido', 'capa_lombada': 'papelao rigido', 'capa_base': 'papelao rigido', 'capa_aba': 'papelao rigido',
                                   'bandeja_miolo': 'papelao rigido', 'bandeja_revest': 'papel', 'forro_tampa_aba': 'papel', 'reforco_lombada': 'papel do forro ou tecido de encadernacao (percalux)', 'forro_bandeja': 'papel'}
    st.params['nota_3d'] = ('mostrar so a CAPA (revestimento dobrado; os cartoes sao a mesma forma por dentro) + a BANDEJA revestida. Barra abrir/fechar = girar o L TAMPA+ABA (rigido) '
                            'em torno da quina de cima-de-tras da lombada (0 a 110 graus); a aba NAO gira em relacao a tampa. Viradas: cor da face vizinha; dobradicas: arte continua.')
    yo = R(f + t)
    st.posicao_pecas = {
        'referencial': 'caixa fechada em cima da mesa; x = largura (0 = lateral esquerda da capa), y = profundidade (0 = face de fora da aba, cresce para tras), z = altura (0 = mesa)',
        'capa_revest': {'x': [0, W], 'y': [0, Dl], 'z': [0, R(Hs + t)], 'transformacao': 'relativo ao canto de baixo-esquerdo do painel TA no JSON (xmin, ymin de TA): x = X - xmin_TA; y = Y - ymin_TA (Y do 3D da peca dobrada); z = Z + %g (raiz = tampa em Z = 0)' % R(Hs + t)},
        'capa_tampa': {'x': [0, W], 'y': [0, Dl], 'z': [Hs, R(Hs + t)]},
        'capa_lombada': {'x': [0, W], 'y': [R(Dl - t), Dl], 'z': [0, Hs], 'nota': 'em pe'},
        'capa_base': {'x': [0, W], 'y': [yo, R(yo + Db)], 'z': [0, t]},
        'capa_aba': {'x': [0, W], 'y': [0, t], 'z': [1.0, R(1.0 + Hf)], 'nota': 'em pe; furos do ima no meio da altura'},
        'bandeja_revest': {'x': [O, R(O + Wg)], 'y': [yo, R(yo + Dg)], 'z': [R(t + PAPEL), R(t + PAPEL + Hg)],
                           'rotacao': '180 graus em torno do Y local da peca (base embaixo, paredes para cima, PF continua na frente)',
                           'cola': 'fundo B na base da capa e parede PV na lombada (sobre o reforco)'},
        'forro_tampa_aba': {'x': [3, R(W - 3)], 'aba': {'y': R(t + 2 * PAPEL), 'z': [4.0, R(1.0 + Hf + 0.2)], 'impresso_para': '+y (para dentro)', 'topo_do_arquivo': 'z maior (quina com a tampa)', 'direita_do_arquivo': '-x'},
                            'tampa': {'z': R(Hs - PAPEL), 'y': [R(t + 2 * PAPEL), R(t + 2 * PAPEL + Ht)], 'impresso_para': '-z (para baixo)', 'topo_do_arquivo': 'y maior (lombada)', 'direita_do_arquivo': '-x'},
                            'nota': 'peca em L: painel FA na face de dentro da aba, FT por baixo da tampa'},
        'reforco_lombada': {'x': [1, R(W - 1)], 'y': R(Dl - t - PAPEL), 'z': [1.0, Hs], 'nota': 'face de dentro da lombada (atras da bandeja), sobe pelo topo da lombada, vao e ponta da tampa e entra 12 mm sob a tampa (por baixo do forro)'}}
    if forro == 'sim':
        cf, lf = R(C - 2 * PAPEL - 1.0), R(L - 2 * PAPEL - 1.0)
        st.posicao_pecas['forro_bandeja'] = {'x': [R(O + (Wg - cf) / 2), R(O + (Wg + cf) / 2)], 'y': [R(yo + (Dg - lf) / 2), R(yo + (Dg + lf) / 2)],
                                             'z': R(t + PAPEL + PAPEL + t), 'impresso_para': '+z', 'topo_do_arquivo': '+y (lombada)'}
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
