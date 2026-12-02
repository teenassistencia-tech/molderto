# -*- coding: utf-8 -*-
"""E0087 - Caixa rigida gaveta (cartonagem): GAVETA rigida (miolo + revestimento, igual ao fundo da E0086) + LUVA rigida
(tubo de papelao com 3 meio-cortes em V e 1 canto de topo, revestido de papel com virada interna nas 2 bocas).
C x L x A = medida INTERNA da gaveta (C = largura da frente, L = profundidade, A = altura). A luva e calculada:
vao = gaveta revestida + papel da virada da luva + 0,5 mm de folga por lado; comprimento = gaveta por fora (frente alinhada).
Uso: python E0087_caixa_rigida_gaveta.py C L A [t] [--var puxador=fita|furo|nenhum] [--var forro=sim|nao]"""
from shapely.geometry import Polygon
from molderto import Structure, Piece, R, rect, circle, cli
from E0086_caixa_rigida_tampa_fundo import miolo, revestimento, PAPEL

CODE, SLUG = 'E0087', 'caixa_rigida_gaveta'
SIZES = [(100, 70, 30), (200, 150, 60), (300, 220, 80)]
FITA = 0.12          # fita kraft dos cantos da gaveta
FOLGA_R = 0.5        # folga por lado entre gaveta revestida e luva


def luva_miolo(pc, Cs, As, D, t):
    """Tira de papelao da luva vista pelo lado de FORA: Fundo | Lateral E | Topo | Lateral D.
    3 meio-cortes em V (E-fundo, E-topo, topo-D). Canto de topo (sem V) entre Lateral D e Fundo: o Fundo (inteiro, Cs) cobre a ponta da Lateral D (As - t)."""
    x = 0.0
    pc.add('LF', 'Fundo da luva', 'Sleeve bottom', 'face', rect(0, 0, Cs, D), 'LE', [(Cs, 0), (Cs, D)], 90)
    pc.add('LE', 'Lateral esquerda', 'Left side', 'face', rect(Cs, 0, Cs + As, D), 'LT', [(Cs + As, 0), (Cs + As, D)], 90)
    x1 = R(Cs + As)
    pc.add('LT', 'Topo da luva', 'Sleeve top', 'face', rect(x1, 0, x1 + Cs, D))
    x2 = R(x1 + Cs)
    pc.add('LD', 'Lateral direita', 'Right side', 'face', rect(x2, 0, R(x2 + As - t), D), 'LT', [(x2, 0), (x2, D)], 90)
    # caixa montada (raiz = topo em z = 0; o resto dobra para baixo, z < 0); x local: 0 = face de fora da lateral E
    pc.box = {'bbox': (R(x1), R(x2), 0, D, -As, 0), 'faces': ['z0', 'z1', 'x0', 'x1']}
    pc.cotas_h = [(0, Cs, '%g' % Cs), (Cs, x1, '%g' % As), (x1, x2, '%g' % Cs), (x2, R(x2 + As - t), '%g' % R(As - t))]
    pc.cotas_v = [(0, D, '%g' % D)]
    pc.checks += [('luva miolo: topo/fundo (pele) = vao + 2t', Cs, Cs, 0.01),
                  ('luva miolo: lateral D = altura por fora - t (canto de topo sob o fundo)', R(As - t), R(As - t), 0.01)]
    pc.no_art.append({'poly': pc.panels['LT'].pts, 'motivo': 'miolo de papelao: nao e impresso (vai revestido)', 'tipo': 'escondido_aceita_sangria'})
    pc.so_cor = []
    return x1, x2


def luva_revest(pc, Cs, As, D, t, V):
    """Papel da luva visto pelo lado impresso: Fundo | Lateral E | Topo | Lateral D | aba de cola (vai por baixo do papel do Fundo).
    Em cada boca (frente y=0, fundo y=D): faixa da borda (t, trapezio 45 graus = canto em V do papel) + virada interna V."""
    segs = [('LF', 'Fundo da luva', 'Sleeve bottom', Cs), ('LE', 'Lateral esquerda', 'Left side', As),
            ('LT', 'Topo da luva', 'Sleeve top', Cs), ('LD', 'Lateral direita', 'Right side', As)]
    xs = {}; x = 0.0
    for pid, n1, n2, w in segs:
        xs[pid] = (R(x), R(x + w)); x += w
    par = {'LF': ('LE', xs['LF'][1]), 'LE': ('LT', xs['LE'][1]), 'LD': ('LT', xs['LD'][0])}
    for pid, n1, n2, w in segs:
        a, b = xs[pid]
        if pid == 'LT':
            pc.add(pid, n1, n2, 'face', rect(a, 0, b, D))
        else:
            p_, xe = par[pid]
            pc.add(pid, n1, n2, 'face', rect(a, 0, b, D), p_, [(xe, 0), (xe, D)], 90)
        ch = 0.5
        for boca, y0, sg in (('F', 0.0, -1), ('T', D, 1)):
            bid = 'B' + boca + pid[1]; vid = 'V' + boca + pid[1]
            yb = R(y0 + sg * t)
            dl = 0.5 if pid in ('LT', 'LF') else R(PAPEL + 0.5)   # (banca) topo/fundo: so 0,5; laterais descontam o papel da virada vizinha
            u0, u1 = R(a + t + dl), R(b - t - dl)
            band = [(a, y0), (b, y0), (R(b - t), yb), (R(a + t), yb)]   # mitra 45 graus (cobre a ponta do papelao na moldura)
            if sg > 0: band = band[::-1]
            pc.add(bid, 'Borda da boca', 'Opening rim', 'borda', band, pid, [(a, y0), (b, y0)] if sg < 0 else [(b, y0), (a, y0)], 90)
            yv = R(yb + sg * V); yc = R(yv - sg * ch)
            # (banca vinco/corte volta 2) a reta de 45 da mitra continua na raiz da virada ate u0/u1 (sem degrau)
            ya = R(yb + sg * dl)
            vp = [(R(a + t), yb), (R(b - t), yb), (u1, ya), (u1, yc), (R(u1 - ch), yv), (R(u0 + ch), yv), (u0, yc), (u0, ya)]
            if sg > 0: vp = vp[::-1]
            pc.add(vid, 'Virada interna', 'Turn-in', 'virada', vp, bid, [(R(a + t), yb), (R(b - t), yb)] if sg < 0 else [(R(b - t), yb), (R(a + t), yb)], 90)
            pc.no_art.append({'poly': band, 'tipo': 'evitar_texto', 'motivo': 'borda da boca (aresta do papelao): so cor/arte continua, sem texto'})
    # aba de cola na ponta da Lateral D: dobra para baixo da caixa e fica POR BAIXO do papel do Fundo (emenda na quina)
    xr = xs['LD'][1]; G = 15.0; cy = 2.0
    gp = [(xr, cy), (R(xr + G), R(cy + G * 0.4)), (R(xr + G), R(D - cy - G * 0.4)), (xr, R(D - cy))]
    pc.add('COLA', 'Aba de cola (sob o fundo)', 'Glue flap (under bottom)', 'glue', gp, 'LD', [(xr, cy), (xr, R(D - cy))], 90)
    pc.glue.append({'panel': 'COLA', 'target': 'LF', 'poly': gp, 'lado': 'frente',
                    'nota': 'papel todo colado; esta aba vai direto no papelao do fundo e o papel do Fundo cobre por cima (emenda na quina direita de baixo)'})
    pc.no_art.append({'poly': gp, 'motivo': 'aba de cola (fica por baixo do papel do fundo)', 'tipo': 'escondido_aceita_sangria'})
    x1, x2 = xs['LT']
    pc.box = {'bbox': (x1, x2, 0, D, -As, 0), 'faces': ['z0', 'z1', 'x0', 'x1'],
              'planos_extra': {'dentro_topo': (2, -t), 'dentro_fundo': (2, R(-As + t)), 'dentro_E': (0, R(x1 + t)), 'dentro_D': (0, R(x2 - t))}}
    # arte: luva deitada, boca da frente (y = 0) virada para quem olha
    from shapely.ops import unary_union
    for pid, up, extra_ in (('LT', (0, 1, 0), {'principal': True, 'nota': 'topo da luva = face principal da logo; texto de pe para quem olha a boca da frente (borda de CIMA do arquivo = boca de TRAS da luva)'}),
                            ('LE', (0, 0, 1), {'nota': 'lateral esquerda (lombada): texto de pe com a caixa em cima da mesa'}),
                            ('LD', (0, 0, 1), {'nota': 'lateral direita'}),
                            ('LF', (0, 1, 0), {'nota': 'fundo da luva por baixo (dados, selo, @); a emenda do papel fica na QUINA DIREITA DE BAIXO (nao na de tras)'})):
        pg = unary_union([pc.panels[pid].poly, pc.panels['BF' + pid[1]].poly, pc.panels['BT' + pid[1]].poly]).buffer(0)
        pc.art.append(dict({'panel': pid, 'up3d': up, 'poligono': [(R(x), R(y)) for x, y in pg.exterior.coords[:-1]]}, **extra_))
        pc.art[-1]['nota'] += '; a face inclui as 2 bordas das bocas (moldura de %g mm: so cor/arte continua)' % t
    vir = [k for k in pc.panels if k.startswith('V')]
    pc.so_cor = vir
    pc.so_cor_info = {k: {'cor_de': 'L' + k[2], 'nota': 'virada interna da boca (%g mm, aparece ao abrir a gaveta): so cor/padrao, sem texto' % V} for k in vir}
    pc.vinco_leve = 'papel: vinco LEVE ou so marcacao (a dobra real e feita na quina do papelao); vinco forte em papel 115 g marca a arte'
    pc.checks += [('luva revest.: perimetro = 2 (Cs + As)', R(x), R(2 * (Cs + As)), 0.01),
                  ('luva revest.: virada <= 15 mm e <= D/4', V, min(V, 15.0, D / 4), 0.01)]
    pc.cotas_h = [(xs[k][0], xs[k][1], '%g' % R(xs[k][1] - xs[k][0])) for k in ('LF', 'LE', 'LT', 'LD')] + [(xr, R(xr + G), '%g' % G)]
    pc.cotas_v = [(R(-t - V), 0, '%g' % R(t + V)), (0, D, '%g' % D), (D, R(D + t + V), '%g' % R(t + V))]
    return xs


def build(C, L, A, t=2.0, puxador='fita', forro='sim'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert 1.2 <= t <= 3.0, 'papelao rigido de 1,2 a 3 mm (t)'
    assert C >= 50 and L >= 50 and A >= 20, 'minimos: C 50, L 50, A 20 mm'
    assert C <= 450 and L <= 450 and A <= 200, 'maximos: C e L 450, A 200 mm'
    assert puxador in ('fita', 'furo', 'nenhum') and forro in ('sim', 'nao')
    # ---- gaveta (= fundo da E0086, sem tampa)
    He = R(A + t)
    V = R(A - 1.0)
    st = Structure(CODE, SLUG, 'Caixa rígida gaveta (cartonagem)', 'Rigid drawer box (sleeve and tray set-up box)', 'Gaveta',
                   'rigid drawer box: gaveta de papelao rigido (cruz com meio-corte em V) revestida + luva tubular de papelao rigido (3 V + canto de topo) revestida com virada nas 2 bocas',
                   {'C': C, 'L': L, 'A': A}, t,
                   'Miolo: papelao rigido (paraná / cinza) %g mm; revestimento: papel couche 115 a 150 g, color plus 120 g ou kraft 120 g; forro: o mesmo papel ou papel liso 90 a 120 g' % t,
                   {'puxador': puxador, 'forro': forro}, [])
    gm = Piece('gaveta_miolo', 'Gaveta - miolo (PAPELAO %g mm - mesa/V)' % t, 'Drawer - board'); gm.meio_corte_v = True
    Ce, Le, He2 = miolo(gm, C, L, A, t, (0, 0, -1), ('Fundo da gaveta (por baixo)', 'Drawer base (underside)'))
    gm.no_art.append({'poly': gm.panels['B'].pts, 'motivo': 'miolo de papelao: nao e impresso (vai revestido)', 'tipo': 'escondido_aceita_sangria'})
    gr = Piece('gaveta_revest', 'Gaveta - revestimento (PAPEL - faca de contorno)', 'Drawer - wrap')
    Eg = revestimento(gr, Ce, Le, He, t, V, (0, 0, -1), ('Fundo da gaveta (por baixo)', 'Drawer base (underside)'), False)
    for a in gr.art:
        if a['panel'] == 'PF':
            a['nota'] = 'FRENTE DA GAVETA: unica parede da gaveta que aparece com a caixa fechada (texto de pe); a borda do topo continua a arte'
        elif a['panel'] == 'PV':
            a['nota'] = 'parede de TRAS da gaveta: aparece pela boca de tras da luva com a caixa fechada (segunda face da gaveta; aceita texto de pe)'
        elif a['panel'] == 'B':
            a['nota'] = 'fundo da gaveta por baixo: nunca aparece com a gaveta na luva (so cor/padrao); dados/selo vao no Fundo da luva (LF)'
        elif a['panel'] in ('PE', 'PD'):
            a['nota'] = 'parede da gaveta: so aparece com a gaveta puxada (dentro da luva); arte continua da borda'
    # puxador
    hc = R(He / 2)
    if puxador == 'fita':
        xc = R(Ce / 2)
        fz = rect(R(xc - 7.5), R(-He - t), R(xc + 7.5), R(-He + 10 - t))
        gr.no_art.append({'poly': fz, 'tipo': 'evitar_texto', 'motivo': 'fita do puxador (sai por cima da borda da frente): sem texto'})
    if puxador == 'furo':
        d = 4.0
        xc = R(Ce / 2)
        # (banca corte) so o miolo sai com Ø4 (vazador/broca); nos papeis furo-guia Ø2, vazado Ø4 pelo conjunto depois de revestido
        for pc_, pts, nm_ in ((gm, circle(xc, -hc, d / 2, 32), 'furo do puxador Ø4 (vazador/broca)'), (gr, circle(xc, -hc, 1.0, 24), 'furo-guia Ø2 (vazar Ø4 depois de revestir)'),
                              (gr, circle(xc, R(-He - t - (He - hc)), 1.0, 24), 'furo-guia Ø2 (vazar Ø4 depois de revestir)')):
            pc_.extra_cuts.append({'pts': pts, 'closed': True, 'nome': nm_})
            pc_.no_art.append({'poly': circle(xc, sum(q[1] for q in pts) / len(pts), d / 2, 32), 'motivo': 'furo do puxador (cordao/argola Ø4)', 'tipo': 'proibido'})
        assert He - hc - 2 <= V, 'furo fora da virada'
        gr.so_cor_info['VF']['furos'] = [circle(xc, R(-He - t - (He - hc)), d / 2, 32)]   # 3D: furo final Ø4   # furo tambem na virada da frente (3D)
    # ---- luva
    extra = R(2 * (2 * PAPEL + FITA))                 # por lado: papel + orelha da gaveta (0,30) + fita (0,12)
    Wg = R(Ce + extra)                                # gaveta revestida: largura por fora
    Hg = R(He + 2 * PAPEL)                            # altura por fora (papel do piso + virada sobre a borda)
    Dg = R(Le + 2 * PAPEL + 2 * FITA)                 # comprimento por fora
    Csi = R(Wg + 2 * PAPEL + 2 * FITA + 2 * FOLGA_R)     # vao da luva (papel da virada + fita do canto de topo + folga)  (banca vinco: + FITA)
    Asi = R(Hg + 2 * PAPEL + 2 * FITA + 2 * FOLGA_R)
    D = Dg
    Cs, As = R(Csi + 2 * t), R(Asi + 2 * t)
    Vl = R(min(15.0, D / 4))
    lm = Piece('luva_miolo', 'Luva - miolo (PAPELAO %g mm - guilhotina + V; espelhar para usinar)' % t, 'Sleeve - board'); lm.meio_corte_v = True
    luva_miolo(lm, Cs, As, D, t)
    lr = Piece('luva_revest', 'Luva - revestimento (PAPEL - faca de contorno)', 'Sleeve - wrap')
    luva_revest(lr, Cs, As, D, t, Vl)
    lr.checks += [('luva: vao = gaveta revestida + 2 x (papel da virada + fita) + 2 x 0,5 (largura)', Csi, R(Wg + 2 * PAPEL + 2 * FITA + 1.0), 0.01),
                  ('luva: vao = idem (altura)', Asi, R(Hg + 2 * PAPEL + 2 * FITA + 1.0), 0.01),
                  ('luva: comprimento = gaveta por fora (frente alinhada)', D, Dg, 0.01),
                  ('folga real por lado (ja com a fita do canto) >= 0,5 mm', R((Csi - Wg - 2 * PAPEL - 2 * FITA) / 2), 0.5, 0.01)]
    pcs = [lm, lr, gm, gr]
    if forro == 'sim':
        fo = Piece('forro_gaveta', 'Forro da gaveta (papel)', 'Drawer liner')
        cf, lf = R(C - 2 * PAPEL - 1.0), R(L - 2 * PAPEL - 1.0)
        fo.add('F', 'Forro da gaveta', 'Drawer liner', 'face', rect(0, 0, cf, lf))
        fo.box = {'bbox': (0, cf, 0, lf, 0, 0), 'faces': ['z0']}
        fo.art.append({'panel': 'F', 'up3d': (0, 1, 0), 'nota': 'forro do piso da gaveta: borda de CIMA do arquivo = lado de TRAS da gaveta; lido com a gaveta puxada e a frente virada para quem olha'})
        fo.cotas_h = [(0, cf, '%g' % cf)]; fo.cotas_v = [(0, lf, '%g' % lf)]
        fo.checks.append(('forro = vao interno - papel das viradas - 1 mm', cf, R(C - 2 * PAPEL - 1.0), 0.01))
        pcs.append(fo)
    st.pieces += pcs
    pux = {'fita': 'PUXADOR DE FITA: antes de virar a virada da FRENTE da gaveta, colar uma fita de cetim de 10 a 15 mm (laço de ~40 mm) no meio do topo da parede da frente, por dentro; a virada prende a fita e ela sai por cima da borda.',
           'furo': 'PUXADOR DE FURO: o miolo ja vem com furo Ø4; os papeis tem so furo-guia Ø2. DEPOIS de revestir, vazar Ø4 pelo conjunto (vazador tubular) e passar cordao (no por dentro) ou argola/pino Ø4.',
           'nenhum': 'SEM PUXADOR: a gaveta sai empurrando pela boca de tras da luva.'}[puxador]
    st.montagem = ['GAVETA - MIOLO: meio-corte em V 90 graus nas 4 linhas LARANJA (camada Meio-corte V) pelo lado de DENTRO, sem romper a pele de fora. Levantar as paredes (frente e verso por fora das laterais), colar as pontas com PVA e fechar os 4 cantos com fita kraft gomada.',
                   'GAVETA - REVESTIMENTO: cola em todo o verso do papel; assentar o miolo no centro; subir frente e verso, dobrar as 4 orelhas em volta dos cantos; virar borda e virada para dentro; subir as laterais e virar. ' + pux,
                   'LUVA - MIOLO: meio-corte em V nas 3 linhas laranja (lado de dentro). Dobrar em tubo: o FUNDO vai por baixo da ponta da Lateral direita (canto de topo). Colar a ponta com PVA e passar fita kraft de no maximo 20 mm so por dentro do canto. Conferir no esquadro. O V e feito pelo lado de DENTRO: espelhar o arquivo para usinar (ou aceitar o canto de topo do lado oposto: a luva funciona igual).',
                   'LUVA - REVESTIMENTO: cola em todo o verso. Assentar o TOPO do tubo sobre o painel Topo do papel; descer a Lateral direita e colar a aba de cola no papelao do fundo; descer a Lateral esquerda e por ultimo o Fundo (cobre a aba de cola): encostar a borda solta do Fundo exatamente na quina e esfregar (a emenda fica na quina direita de baixo).',
                   'Bocas da luva: virar a borda e a virada para dentro nas duas bocas, painel por painel (os cantos do papel ja saem cortados em V). Esfregar bem com a espatula.',
                   'Forro no piso da gaveta (se tiver). Secar 2 h sob peso leve; so depois colocar a gaveta na luva (folga de %g mm por lado).' % FOLGA_R]
    st.params['luva'] = {'vao_mm': [Csi, Asi], 'por_fora_mm': [Cs, As], 'comprimento_mm': D, 'virada_mm': Vl}
    st.params['gaveta_por_fora_mm'] = [Wg, Dg, Hg]
    st.params['ficha_faca'] = ('MIOLOS (papelao %g mm): linhas laranja (camada "Meio-corte V") = meio-corte em V 90 graus pelo lado de DENTRO, deixando a pele de fora inteira '
                               '(mesa de corte com ferramenta V 90 ou vincadeira de V com parada; fio de vinco NAO dobra papelao rigido). '
                               'MIOLO DA LUVA: retangulo (guilhotina) + 3 V; a tira NAO e simetrica (lateral D = As - t): o V e usinado com o lado de DENTRO para cima, entao ESPELHAR o arquivo (ou aceitar o canto de topo do lado oposto; funciona igual). '
                               'MIOLO DA GAVETA: mesa (faca oscilante + V) ou faca de aco com lamina 3 pt para papelao ate 2 mm. Furo Ø4 do puxador: vazador tubular ou broca; furo-guia Ø2 nos papeis: punção Ø2 na faca ou furo na mesa. '
                               'REVESTIMENTOS/FORRO (papel): faca so de contorno; dobras com vinco LEVE ou so marcacao; cola em toda a area do verso. '
                               'Gaveta: orelhas %g mm, virada %g mm (ate 1 mm do piso). Luva: virada %g mm nas 2 bocas, cantos do papel em V 90 graus.') % (t, Eg, V, Vl)
    st.params['pecas_material'] = {'luva_miolo': 'papelao rigido', 'gaveta_miolo': 'papelao rigido', 'luva_revest': 'papel', 'gaveta_revest': 'papel', 'forro_gaveta': 'papel'}
    st.params['nota_3d'] = ('mostrar so os REVESTIMENTOS montados (o miolo e a mesma forma por dentro). Luva deitada: topo em cima, boca da frente para quem olha. '
                            'Gaveta dentro da luva (ver posicao_pecas); barra abrir/fechar pode PUXAR a gaveta para a frente (0 a 0,8 D) em vez de dobrar.')
    st.posicao_pecas = {
        'referencial': 'caixa fechada em cima da mesa; x = largura (0 = face de fora da lateral esquerda da luva), y = profundidade (0 = boca da frente, cresce para tras), z = altura (0 = mesa)',
        'luva_revest': {'topo_z': As, 'x': [0, Cs], 'y': [0, D], 'z': [0, As], 'nota': 'painel LT = topo (z = As), LF = fundo (z = 0), LE em x = 0, LD em x = Cs'},
        'gaveta_revest': {'x': [R(t + PAPEL + FITA + FOLGA_R), R(t + PAPEL + FITA + FOLGA_R + Wg)], 'y': [0, Dg], 'z': [R(t + PAPEL), R(t + PAPEL + Hg)],
                          'rotacao': '180 graus em torno do Y local da peca (x -> -x, z -> -z): no referencial proprio a base B esta em z = 0 com as paredes descendo (z < 0); depois de girar, base embaixo e paredes para cima, PF continua em y = 0',
                          'nota': 'gaveta apoiada no fundo da luva; frente da gaveta (PF) alinhada com a boca da frente (y = 0); abrir = deslocar em -y'},
        'forro_gaveta': {'x': [R(t + PAPEL + FITA + FOLGA_R + (Wg - (C - 2 * PAPEL - 1.0)) / 2), R(t + PAPEL + FITA + FOLGA_R + (Wg + (C - 2 * PAPEL - 1.0)) / 2)],
                         'y': [R((Dg - (L - 2 * PAPEL - 1.0)) / 2), R((Dg + (L - 2 * PAPEL - 1.0)) / 2)], 'z': R(t + PAPEL + PAPEL + t),
                         'nota': 'no piso interno da gaveta, centrado; borda de CIMA do arquivo do forro = lado y+ (tras)'}}
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
