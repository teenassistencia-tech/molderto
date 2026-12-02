# -*- coding: utf-8 -*-
"""E0089 - Caixa rigida com ombro / pescoco (shoulder box, cartonagem).
3 partes de papelao rigido revestidas de papel:
  - FUNDO (cruz com meio-corte em V, igual ao fundo da E0086) e TAMPA (igual, mesma medida por fora: fecha rente, sem degrau);
  - PESCOCO (tubo de papelao com 3 V + canto de topo, como a luva da E0087, em pe) colado dentro do fundo e saindo
    acima da borda; a TAMPA veste o pescoco e apoia na borda do fundo (o "ombro").
C x L x A = medida INTERNA util (vao do pescoco revestido x altura do forro do piso ao forro da tampa).
Uso: python E0089_caixa_rigida_ombro.py C L A [t] [--var tampa=auto|altura_em_mm] [--var forro=sim|nao]"""
from shapely.geometry import Polygon
from shapely.ops import unary_union
from molderto import Structure, Piece, R, rect, fillet, cli
from E0086_caixa_rigida_tampa_fundo import miolo, revestimento, PAPEL

CODE, SLUG = 'E0089', 'caixa_rigida_ombro'
SIZES = [(80, 80, 60), (150, 100, 80), (250, 180, 110)]
FITA = 0.12          # fita kraft (cantos)
FOLGA = 0.5          # folga por lado: tampa sobre o pescoco revestido (e pescoco no fundo: preenchida pelo colarinho)
TC = 0.5             # colarinho de encaixe: cartao de 0,50 mm (+-0,03, MEDIDO; ~duplex/triplex 350 g) colado em volta do pe do pescoco, abaixo da virada do fundo


def pescoco_miolo(pc, Cs, Ls, D, t, nomes=None):
    """Tira de papelao do pescoco vista pelo lado de FORA: Verso | Lateral E | Frente (raiz) | Lateral D (em pe, y = altura).
    3 meio-cortes em V; canto de topo ATRAS, entre a Lateral D e o Verso (o Verso, inteiro Cs, cobre a ponta da Lateral D = Ls - t).
    Com o lado de fora virado para quem olha a Frente: Lateral E fica a esquerda, Lateral D a direita."""
    n = nomes or {'NV': ('Pescoço verso', 'Neck back'), 'NE': ('Pescoço lateral esquerda', 'Neck left side'),
                  'NF': ('Pescoço frente', 'Neck front'), 'ND': ('Pescoço lateral direita', 'Neck right side')}
    pc.add('NV', n['NV'][0], n['NV'][1], 'face', rect(0, 0, Cs, D), 'NE', [(Cs, 0), (Cs, D)], 90)
    pc.add('NE', n['NE'][0], n['NE'][1], 'face', rect(Cs, 0, Cs + Ls, D), 'NF', [(Cs + Ls, 0), (Cs + Ls, D)], 90)
    x1 = R(Cs + Ls)
    pc.add('NF', n['NF'][0], n['NF'][1], 'face', rect(x1, 0, x1 + Cs, D))
    x2 = R(x1 + Cs)
    pc.add('ND', n['ND'][0], n['ND'][1], 'face', rect(x2, 0, R(x2 + Ls - t), D), 'NF', [(x2, 0), (x2, D)], 90)
    pc.box = {'bbox': (x1, x2, 0, D, -Ls, 0), 'faces': ['z0', 'z1', 'x0', 'x1']}
    pc.cotas_h = [(0, Cs, '%g' % Cs), (Cs, x1, '%g' % Ls), (x1, x2, '%g' % Cs), (x2, R(x2 + Ls - t), '%g' % R(Ls - t))]
    pc.cotas_v = [(0, D, '%g' % D)]
    pc.checks += [('tubo: lateral D = Ls - t (canto de topo atras, sob o verso)', R(Ls - t), R(Ls - t), 0.01),
                  ('tubo: perimetro de pele = 2 (Cs + Ls) - t', R(x2 + Ls - t), R(2 * (Cs + Ls) - t), 0.01)]
    pc.no_art.append({'poly': pc.panels['NF'].pts, 'motivo': 'miolo de papelao: nao e impresso (vai revestido)', 'tipo': 'escondido_aceita_sangria'})
    pc.so_cor = []


def pescoco_revest(pc, Cs, Ls, D, t, V, P, Hc, z_vis=0.3):
    """Papel do pescoco visto pelo lado impresso: Verso | Lateral E | Frente (raiz) | Lateral D | aba de cola (por baixo do papel do Verso; emenda na quina tras-direita).
    Borda de baixo (y = 0) rente ao pe do papelao (fica dentro do fundo). Boca de cima (y = D): faixa da borda t (mitra 45) + virada V
    descendo por dentro ate 1 mm do piso. P = altura visivel acima da borda do fundo (caixa aberta)."""
    segs = [('NV', 'Pescoço verso', 'Neck back', Cs), ('NE', 'Pescoço lateral esquerda', 'Neck left side', Ls),
            ('NF', 'Pescoço frente', 'Neck front', Cs), ('ND', 'Pescoço lateral direita', 'Neck right side', Ls)]
    xs = {}; x = 0.0
    for pid, n1, n2, w in segs:
        xs[pid] = (R(x), R(x + w)); x += w
    par = {'NV': ('NE', xs['NV'][1]), 'NE': ('NF', xs['NE'][1]), 'ND': ('NF', xs['ND'][0])}
    ch = 0.5
    for pid, n1, n2, w in segs:
        a, b = xs[pid]
        if pid == 'NF':
            pc.add(pid, n1, n2, 'face', rect(a, 0, b, D))
        else:
            p_, xe = par[pid]
            pc.add(pid, n1, n2, 'face', rect(a, 0, b, D), p_, [(xe, 0), (xe, D)], 90)
        y0 = D; yb = R(D + t)
        bid = 'B' + pid[1]; vid = 'V' + pid[1]
        dl = 0.5 if pid in ('NF', 'NV') else R(PAPEL + 0.5)
        u0, u1 = R(a + t + dl), R(b - t - dl)
        band = [(b, y0), (a, y0), (R(a + t), yb), (R(b - t), yb)][::-1]
        band = [(a, y0), (b, y0), (R(b - t), yb), (R(a + t), yb)]
        pc.add(bid, 'Borda do pescoço', 'Neck rim', 'borda', band, pid, [(b, y0), (a, y0)], 90)
        yv = R(yb + V); yc = R(yv - ch); ya = R(yb + dl)
        vp = [(R(a + t), yb), (R(b - t), yb), (u1, ya), (u1, yc), (R(u1 - ch), yv), (R(u0 + ch), yv), (u0, yc), (u0, ya)]
        pc.add(vid, 'Virada interna', 'Turn-in', 'virada', vp, bid, [(R(b - t), yb), (R(a + t), yb)], 90)
        pc.no_art.append({'poly': band, 'tipo': 'evitar_texto', 'motivo': 'borda do pescoco (aresta do papelao): so cor/arte continua, sem texto'})
    xr = xs['ND'][1]; G = 15.0; cy = 2.0
    gp = [(xr, cy), (R(xr + G), R(cy + G * 0.4)), (R(xr + G), R(D - cy - G * 0.4)), (xr, R(D - cy))]
    pc.add('COLA', 'Aba de cola (sob o verso)', 'Glue flap (under back)', 'glue', gp, 'ND', [(xr, cy), (xr, R(D - cy))], 90)
    pc.glue.append({'panel': 'COLA', 'target': 'NV', 'poly': gp, 'lado': 'frente',
                    'nota': 'papel todo colado; a aba vai direto no papelao do VERSO do pescoco e o papel do Verso cobre por cima (emenda na quina de TRAS-DIREITA)'})
    pc.no_art.append({'poly': gp, 'motivo': 'aba de cola (fica por baixo do papel do verso)', 'tipo': 'escondido_aceita_sangria'})
    x1, x2 = xs['NF']
    pc.box = {'bbox': (x1, x2, 0, D, -Ls, 0), 'faces': ['z0', 'z1', 'x0', 'x1'],
              'planos_extra': {'dentro_F': (2, -t), 'dentro_V': (2, R(-Ls + t)), 'dentro_E': (0, R(x1 + t)), 'dentro_D': (0, R(x2 - t))}}
    # arte: so a faixa de cima (P mm abaixo da borda) aparece com a caixa aberta; o resto fica dentro do fundo
    for pid in ('NF', 'NE', 'NV', 'ND'):
        a, b = xs[pid]
        pg = unary_union([pc.panels[pid].poly, pc.panels['B' + pid[1]].poly]).buffer(0)
        pc.art.append({'panel': pid, 'up3d': (0, 1, 0), 'poligono': [(R(x), R(y)) for x, y in pg.exterior.coords[:-1]],
                       'visivel': rect(a, R(D - P + z_vis), b, D),
                       'nota': 'pescoco: so a faixa de cima (%g mm + borda) aparece com a TAMPA ABERTA; o resto fica dentro do fundo (so cor). Bom para frase curta/padrao; texto de pe, topo = borda de cima do arquivo' % P})
        pc.no_art.append({'poly': rect(a, Hc, b, R(D - P + z_vis)), 'motivo': 'parte do pescoco dentro do fundo (escondida, so cor)', 'tipo': 'escondido_aceita_sangria'})
        pc.no_art.append({'poly': rect(a, 0, b, Hc), 'motivo': 'faixa de COLA do colarinho (%g mm do pe): cor liberada, SEM verniz e SEM laminacao (senao a cola nao pega)' % Hc, 'tipo': 'proibido'})
    vir = [k for k in pc.panels if k.startswith('V')]
    pc.so_cor = vir
    pc.so_cor_info = {k: {'cor_de': 'N' + k[1], 'nota': 'virada interna do pescoco (%g mm, reveste a parede de dentro da caixa ate 1 mm do piso): so cor/padrao, sem texto' % V} for k in vir}
    pc.vinco_leve = 'papel: vinco LEVE ou so marcacao (a dobra real e feita na quina do papelao); vinco forte em papel 115 g marca a arte'
    pc.checks += [('pescoco revest.: perimetro = 2 (Cs + Ls)', R(x), R(2 * (Cs + Ls)), 0.01)]
    pc.cotas_h = [(xs[k][0], xs[k][1], '%g' % R(xs[k][1] - xs[k][0])) for k in ('NV', 'NE', 'NF', 'ND')] + [(xr, R(xr + G), '%g' % G)]
    pc.cotas_v = [(0, D, '%g' % D), (D, R(D + t + V), '%g' % R(t + V))]
    return xs


def build(C, L, A, t=2.0, tampa='auto', forro='sim'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert 1.2 <= t <= 3.0, 'papelao rigido de 1,2 a 3 mm (t)'
    assert C >= 50 and L >= 40 and A >= 45, 'minimos: C 50, L 40, A 45 mm'
    assert C <= 400 and L <= 400 and A <= 350, 'maximos: C e L 400, A 350 mm (garrafa)'
    assert C + L <= 450, 'C + L ate 450 mm (a tira do pescoco = 2 (C + L) + ~35 mm cabe na folha de papel 66x96 / 72x102 e no paraná de 100 cm)'
    assert forro in ('sim', 'nao')
    # alturas (caixa fechada na mesa). Hb + At = A (ver nota_alturas)
    if tampa == 'auto':
        At = R(max(18.0, min(round(0.35 * A), A - 25.0)))
    else:
        At = R(float(tampa)); assert 15 <= At <= A - 20, 'altura da tampa de 15 a %g mm' % R(A - 20)
    Hb = R(A - At)
    P = R(At - 1.0)                                 # pescoco sobe acima da borda do fundo (1 mm abaixo do forro da tampa)
    D = R(A - 1.0 - PAPEL)                          # altura do tubo do pescoco (papelao)
    # pescoco: vao do papelao = util + virada (papel) dos 2 lados + fita do canto de dentro
    Cni, Lni = R(C + 2 * PAPEL + FITA), R(L + 2 * PAPEL + FITA)
    Cs, Ls = R(Cni + 2 * t), R(Lni + 2 * t)         # pele de fora do tubo
    Wn, Dn = R(Cs + 2 * PAPEL), R(Ls + 3 * PAPEL)   # pescoco revestido por fora (papel; no verso + aba de cola sob o papel)
    # fundo e tampa: mesmo vao (fecham rentes) = pescoco revestido + virada do fundo/tampa (papel) + folga
    Ci, Li = R(Wn + 2 * PAPEL + 2 * FOLGA), R(Dn + 2 * PAPEL + 2 * FOLGA)
    Vb = R(min(12.0, Hb - 1.0))                     # virada do fundo: 12 mm (escondida atras do pescoco); (banca corte v2) ate o piso estourava a folha nas caixas altas
    Hc = R(Hb - Vb - 2.0)                           # colarinho: do piso ate 2 mm abaixo do pe da virada do fundo (vao sem virada = 0,5 + 0,15 por lado)
    Vt = R(At - 1.0)
    Vn = R(D - 1.0)
    st = Structure(CODE, SLUG, 'Caixa rígida com ombro (pescoço)', 'Rigid shoulder box (neck box)', 'Tampa encaixada',
                   'rigid shoulder / neck box: fundo e tampa de papelao rigido (cruz com meio-corte em V) revestidos, de mesma medida por fora, + pescoco tubular (3 V + canto de topo) revestido, colado dentro do fundo; a tampa veste o pescoco e apoia na borda do fundo',
                   {'C': C, 'L': L, 'A': A, 'altura_tampa': At, 'altura_fundo': Hb, 'pescoco_visivel': P}, t,
                   'Miolo: papelao rigido (paraná / cinza) %g mm; revestimento: papel couche 115 a 150 g, color plus 120 g ou kraft 120 g (fibra paralela ao comprimento C); forro: o mesmo papel ou papel liso 90 a 120 g' % t,
                   {'tampa': tampa, 'forro': forro}, [])
    pcs = []
    # ---- TAMPA
    tm = Piece('tampa_miolo', 'Tampa - miolo (PAPELAO %g mm - mesa/V)' % t, 'Lid - board'); tm.meio_corte_v = True
    Cte, Lte, Hte = miolo(tm, Ci, Li, At, t, (0, 0, 1), ('Tampa (topo)', 'Lid top'))
    tm.no_art.append({'poly': tm.panels['B'].pts, 'motivo': 'miolo de papelao: nao e impresso (vai revestido)', 'tipo': 'escondido_aceita_sangria'})
    tr = Piece('tampa_revest', 'Tampa - revestimento (PAPEL - faca de contorno)', 'Lid - wrap')
    Et = revestimento(tr, Cte, Lte, Hte, t, Vt, (0, 0, 1), ('Tampa (topo)', 'Lid top'), True)
    # ---- FUNDO
    fm = Piece('fundo_miolo', 'Fundo - miolo (PAPELAO %g mm - mesa/V)' % t, 'Base - board'); fm.meio_corte_v = True
    Ce, Le, He = miolo(fm, Ci, Li, Hb, t, (0, 0, -1), ('Fundo (por baixo)', 'Base (underside)'))
    fm.no_art.append({'poly': fm.panels['B'].pts, 'motivo': 'miolo de papelao: nao e impresso (vai revestido)', 'tipo': 'escondido_aceita_sangria'})
    fr = Piece('fundo_revest', 'Fundo - revestimento (PAPEL - faca de contorno)', 'Base - wrap')
    Ef = revestimento(fr, Ce, Le, He, t, Vb, (0, 0, -1), ('Fundo (por baixo)', 'Base (underside)'), False)
    LADO_T = {'PF': 'frente', 'PV': 'verso', 'PE': 'esquerda', 'PD': 'direita'}      # tampa nao gira
    LADO_F = {'PF': 'frente', 'PV': 'verso', 'PE': 'direita', 'PD': 'esquerda'}      # fundo gira 180 graus em Y: PE do fundo = lado DIREITO
    CONT = {'PF': 'PF', 'PV': 'PV', 'PE': 'PD', 'PD': 'PE'}
    for a in fr.art:
        if a['panel'] in LADO_F:
            a['nota'] = ('parede do fundo = lado %s da caixa: aparece INTEIRA com a caixa fechada (a tampa apoia em cima, rente). A arte CONTINUA da parede %s da TAMPA (junta ~0,3 mm a %g mm da mesa)'
                         % (LADO_F[a['panel']].upper(), CONT[a['panel']], R(He + 2 * PAPEL)))
    for a in tr.art:
        if a['panel'] in LADO_T:
            a['nota'] = 'parede da tampa = lado %s da caixa; continua embaixo na parede %s do FUNDO' % (LADO_T[a['panel']].upper(), CONT[a['panel']])
    fr.so_cor_info = {k: dict(v, nota='virada interna do fundo (%g mm, fica escondida atras do pescoco): so cor' % Vb) for k, v in fr.so_cor_info.items()}
    # ---- PESCOCO
    nm = Piece('pescoco_miolo', 'Pescoço - miolo (PAPELAO %g mm - guilhotina + V; espelhar para usinar)' % t, 'Neck - board'); nm.meio_corte_v = True
    pescoco_miolo(nm, Cs, Ls, D, t)
    nr = Piece('pescoco_revest', 'Pescoço - revestimento (PAPEL - faca de contorno)', 'Neck - wrap')
    pescoco_revest(nr, Cs, Ls, D, t, Vn, P, Hc)
    # ---- COLARINHO de encaixe (cartao TC): preenche a folga entre o pescoco revestido e o fundo; cola em toda a volta
    cp = Piece('colarinho', 'Colarinho de encaixe (CARTAO %g mm - faca com vinco)' % TC, 'Fit collar (board %g mm)' % TC)
    pescoco_miolo(cp, R(Wn + TC), R(Dn + TC), Hc, TC,
                  {'NV': ('Colarinho verso', 'Collar back'), 'NE': ('Colarinho lateral', 'Collar side'), 'NF': ('Colarinho frente', 'Collar front'), 'ND': ('Colarinho lateral', 'Collar side')})
    cp.no_art = [{'poly': cp.panels[k].pts, 'motivo': 'colarinho: escondido entre o pescoco e o fundo (nao imprime)', 'tipo': 'escondido_aceita_sangria'} for k in cp.panels]
    cp.checks += [('colarinho: folga de cola por lado (abaixo da virada) = 0,5 + 0,15 - %g = 0,15 mm' % TC, R(FOLGA + PAPEL - TC), 0.15, 0.01),
                  ('colarinho: altura = vao do fundo - virada - 2 mm', Hc, R(Hb - Vb - 2.0), 0.01)]
    # conferencias de encaixe
    vao_t = R(Ci - 2 * PAPEL)                       # vao livre da tampa (descontada a virada)
    nr.checks += [('pescoco: vao util = C (comprimento)', R(Cni - 2 * PAPEL - FITA), C, 0.01),
                  ('pescoco: vao util = L (largura)', R(Lni - 2 * PAPEL - FITA), L, 0.01),
                  ('folga por lado tampa x pescoco revestido >= 0,5 (C)', R((vao_t - Wn) / 2), 0.5, 0.01),
                  ('folga por lado tampa x pescoco revestido >= 0,5 (L)', R((R(Li - 2 * PAPEL) - Dn) / 2), 0.5, 0.01),
                  ('pescoco cabe na tampa: topo 1 mm abaixo do forro da tampa', R((Hb + At) - (D + PAPEL)), 1.0, 0.01),
                  ('pescoco visivel acima do fundo >= 14 mm', P, max(14.0, P), 0.01)]
    tr.checks += [('tampa e fundo com a MESMA medida por fora (fecham rentes)', Cte, Ce, 0.001),
                  ('tampa e fundo: largura igual', Lte, Le, 0.001),
                  ('altura util: fundo + tampa = A', R(Hb + At), A, 0.01)]
    pcs += [tm, tr, fm, fr, nm, nr, cp]
    if forro == 'sim':
        for nome, en, ci, li, pid, nota in (
                ('Forro do piso (papel)', 'Floor liner', R(Cni - 2 * PAPEL - 1.0), R(Lni - 2 * PAPEL - 1.0), 'forro_piso',
                 'forro do piso (dentro do pescoco, encosta no pe das viradas): borda de CIMA do arquivo = lado do VERSO da caixa; lido com a caixa aberta e a frente para quem olha'),
                ('Forro da tampa (papel)', 'Lid liner', R(Ci - 2 * PAPEL - 1.0), R(Li - 2 * PAPEL - 1.0), 'forro_tampa',
                 'forro da tampa (lado de dentro do topo): lido com a tampa virada para cima na mao, borda de CIMA do arquivo = lado do VERSO')):
            fo = Piece(pid, nome, en)
            fo.add('F', nome, en, 'face', rect(0, 0, ci, li))
            fo.box = {'bbox': (0, ci, 0, li, 0, 0), 'faces': ['z0']}
            fo.art.append({'panel': 'F', 'up3d': (0, 1, 0), 'nota': nota})
            fo.cotas_h = [(0, ci, '%g' % ci)]; fo.cotas_v = [(0, li, '%g' % li)]
            pcs.append(fo)
    st.pieces += pcs
    for pc in pcs:   # (banca corte) toda peca cabe na folha 72x102 / chapa de parana 70x100 com 8 mm de margem por lado
        x0, y0, x1, y1 = pc.union().bounds
        a_, b_ = sorted((x1 - x0, y1 - y0))
        assert a_ + 16 <= 704 and b_ + 16 <= 1004, '%s planificado %gx%g mm passa da folha 72x102: reduza A ou use tampa mais alta' % (pc.id, R(a_), R(b_))
    st.montagem = [
        'MIOLOS (fundo e tampa): meio-corte em V 90 graus nas 4 linhas LARANJA (camada Meio-corte V) pelo lado de DENTRO, sem romper a pele de fora. Levantar as paredes (frente e verso por fora das laterais), colar as pontas com PVA e fechar os 4 cantos por fora com fita kraft gomada.',
        'PESCOCO - MIOLO: meio-corte em V nas 3 linhas laranja (lado de dentro; espelhar o arquivo para usinar). Dobrar em tubo: o VERSO cobre a ponta da Lateral direita (canto de topo ATRAS). Colar com PVA e passar fita kraft de no maximo 20 mm so por DENTRO do canto. Conferir no esquadro.',
        'FUNDO e TAMPA - REVESTIMENTO: cola em todo o verso do papel; assentar o miolo no centro; subir frente e verso, dobrar as 4 orelhas em volta dos cantos; virar borda e virada para dentro; subir as laterais e virar. Esfregar os cantos.',
        'PESCOCO - REVESTIMENTO: cola em todo o verso. Assentar a FRENTE do tubo sobre o painel Frente do papel (borda de baixo do papel rente ao pe do tubo); enrolar as 2 laterais, colar a aba de cola no papelao do Verso e por ultimo o papel do Verso por cima (emenda na quina de TRAS-direita). Virar a borda de cima e a virada para dentro (desce ate 1 mm do pe). Na faixa de cola de baixo NAO usar verniz/laminacao.',
        'COLARINHO (cartao %g mm): dobrar nos 3 vincos e colar em volta do pe do pescoco (de 0 a %g mm), pontas de topo no canto de tras-direito; PVA em toda a face.' % (TC, Hc),
        'MONTAR: passar cola PVA no colarinho por fora e no piso do fundo; descer o pescoco dentro do fundo ate encostar no piso, com o painel Pescoco FRENTE do lado da FRENTE do fundo (emenda do papel atras). O colarinho preenche a folga abaixo da virada do fundo (sobra 0,15 mm por lado para a cola): o pescoco fica centrado sem calco.',
        'Colar o forro no piso (dentro do pescoco) e o forro da tampa. Secar 2 h sob peso leve. Fechar: a tampa veste o pescoco e apoia na borda do fundo, rente por fora.']
    st.params['continuidade_arte'] = {'tampa.%s' % k: 'fundo.%s (%s)' % (CONT[k], LADO_T[k]) for k in CONT}
    st.params['alturas'] = {'parede_fundo_por_fora_mm': R(He + 2 * PAPEL), 'parede_tampa_por_fora_mm': R(Hte + 2 * PAPEL),
                            'pescoco_tubo_mm': D, 'pescoco_visivel_mm': P,
                            'nota': 'A = do forro do piso ao forro da tampa. Fundo (vao Hb) + tampa (vao At) = A; o pescoco vai do piso ate 1 mm abaixo do forro da tampa'}
    st.params['pescoco'] = {'vao_util_mm': [C, L], 'pele_mm': [Cs, Ls], 'revestido_por_fora_mm': [Wn, Dn], 'virada_mm': Vn}
    st.params['ficha_faca'] = ('MIOLOS (papelao %g mm): linhas laranja (camada "Meio-corte V") = meio-corte em V 90 graus pelo lado de DENTRO, deixando a pele de fora inteira '
                               '(mesa de corte com ferramenta V 90 ou vincadeira de V com parada; fio de vinco NAO dobra papelao rigido). '
                               'MIOLO DO PESCOCO: retangulo (guilhotina) + 3 V; a tira NAO e simetrica (lateral D = Ls - t): usinar com o lado de DENTRO para cima, entao ESPELHAR o arquivo. '
                               'REVESTIMENTOS/FORROS (papel): faca so de contorno; dobras com vinco LEVE ou so marcacao; cola em toda a area do verso. '
                               'Fundo: orelhas %g mm, virada %g mm. Tampa: orelhas %g mm, virada %g mm (ate 1 mm do topo). Pescoco: virada %g mm (ate 1 mm do pe), cantos do papel em V 90 graus.') % (t, Ef, Vb, Et, Vt, Vn)
    st.params['pecas_material'] = {'tampa_miolo': 'papelao rigido', 'fundo_miolo': 'papelao rigido', 'pescoco_miolo': 'papelao rigido',
                                   'tampa_revest': 'papel', 'fundo_revest': 'papel', 'pescoco_revest': 'papel', 'colarinho': 'cartao 0,50 mm +-0,03 (espessura medida; ~duplex/triplex 350 g)', 'forro_piso': 'papel', 'forro_tampa': 'papel'}
    st.params['nota_3d'] = ('mostrar so os REVESTIMENTOS montados (miolo = mesma forma por dentro, invisivel). Fundo embaixo, pescoco em pe dentro dele (saindo %g mm acima da borda), '
                            'tampa em cima apoiada na borda do fundo (rente). Barra abrir/fechar: LEVANTAR a tampa em +z (0 a At + 20 mm) mostrando o pescoco.') % P
    z0 = R(PAPEL + t)                               # piso do fundo (sobre o papelao)
    zr = R(He + 2 * PAPEL)                          # borda do fundo (com papel) = apoio da tampa
    off = R(t + PAPEL + FOLGA + PAPEL)               # do lado de fora do fundo ate a face de fora do pescoco revestido
    st.posicao_pecas = {
        'referencial': 'caixa fechada na mesa; x = comprimento C (0 = face de fora da parede esquerda do fundo revestido), y = largura (0 = face de fora da FRENTE), z = altura (0 = mesa)',
        'fundo_revest': {'x': [0, R(Ce + 2 * PAPEL)], 'y': [0, R(Le + 2 * PAPEL)], 'z': [0, zr],
                         'rotacao': '180 graus em torno do Y local (base B em z = 0 do referencial proprio, paredes descendo): depois de girar, base embaixo e paredes para cima, PF em y = 0'},
        'pescoco_revest': {'x': [off, R(off + Wn)], 'y': [off, R(off + Dn)], 'z': [z0, R(z0 + D + PAPEL)],
                           'rotacao': 'peca em pe: y local (altura do papel, 0 = pe) -> z; painel NF (raiz) no plano y = off com o lado impresso para -y (quem olha a frente); NV = verso (y = off + Dn); NE (lateral esquerda) em x = off; ND (lateral direita) em x = off + Wn; emenda do papel na quina de tras-direita',
                           'nota': 'centrado no fundo, pe no piso; sobe %g mm acima da borda do fundo' % P},
        'tampa_revest': {'x': [0, R(Cte + 2 * PAPEL)], 'y': [0, R(Lte + 2 * PAPEL)], 'z': [zr, R(zr + Hte + 2 * PAPEL)],
                         'nota': 'apoiada na borda do fundo; base B (topo da tampa) em cima, paredes descendo ate z = borda do fundo. Abrir = subir em +z'}}
    st.posicao_pecas['colarinho'] = {'x': [R(off - TC), R(off + Wn + TC)], 'y': [R(off - TC), R(off + Dn + TC)], 'z': [z0, R(z0 + Hc)], 'nota': 'escondido (entre pescoco e fundo): nao precisa aparecer no 3D'}
    if forro == 'sim':
        st.posicao_pecas['forro_piso'] = {'z': R(z0), 'nota': 'no piso dentro do pescoco, centrado; borda de CIMA do arquivo = verso (y+)'}
        st.posicao_pecas['forro_tampa'] = {'z': R(zr + Hte + 2 * PAPEL - PAPEL - t), 'nota': 'no lado de dentro do topo da tampa, centrado'}
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
