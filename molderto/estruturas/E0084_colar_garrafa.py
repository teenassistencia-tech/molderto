# -*- coding: utf-8 -*-
"""E0084 - Colar de garrafa (bottle neck hanger / gargantilha). Cartao.
Cartao com furo para o gargalo perto do topo: entra pela tampa e fica pendurado no pescoco da garrafa (vinho, azeite,
cerveja, cachaca, suco, kombucha, perfume). Furo com fendas em estrela (passa pela tampa/rolha e segura no gargalo) ou liso.
C = largura, A = altura total, L = diametro do furo (= diametro do gargalo logo abaixo da tampa, 16 a 45 mm).
face=dobrado: folheto atras (dobra na borda de baixo) para receita / mensagem / dados, mais curto que a frente (nao cobre o furo).
Uso: python E0084_colar_garrafa.py C L A [t] [--var furo=estrela|liso|fenda_lateral] [--var formato=retangular|arco] [--var face=simples|dobrado] [--var cupom=nao|sim]"""
from shapely.geometry import Polygon, Point, box as sbox
import math
from molderto import Structure, Piece, R, rect, fillet, cli

CODE, SLUG = 'E0084', 'colar_garrafa'
SIZES = [(50, 26, 100), (60, 30, 130), (80, 36, 170)]


def _contorno(x0, y0, C, H, formato, rc, topo_em_cima=True):
    """retangulo C x H com cantos R rc; formato arco: lado do furo em meia-lua (raio C/2)."""
    if formato == 'arco':
        r = C / 2.0
        n = 64
        if topo_em_cima:
            yc = y0 + H - r
            arc = [(x0 + r + r * math.cos(math.pi * k / n), yc + r * math.sin(math.pi * k / n)) for k in range(n + 1)]
            pts = [(x0, y0), (x0 + C, y0)] + arc
            pts = fillet(pts, {0: rc, 1: rc}) if rc > 0 else pts
        else:
            yc = y0 + r
            arc = [(x0 + r - r * math.cos(math.pi * k / n), yc - r * math.sin(math.pi * k / n)) for k in range(n + 1)]
            pts = arc + [(x0 + C, y0 + H), (x0, y0 + H)]
            pts = fillet(pts, {n + 1: rc, n + 2: rc}) if rc > 0 else pts
        return [(R(x), R(y)) for x, y in pts]
    pts = rect(x0, y0, x0 + C, y0 + H)
    return [(R(x), R(y)) for x, y in (fillet(pts, {0: rc, 1: rc, 2: rc, 3: rc}) if rc > 0 else pts)]


def build(C, L, A, t=0.4, furo='estrela', formato='retangular', face='simples', cupom='nao'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert furo in ('estrela', 'liso', 'fenda_lateral') and formato in ('retangular', 'arco') and face in ('simples', 'dobrado')
    assert cupom in ('nao', 'sim')
    assert not (cupom == 'sim' and face == 'dobrado'), 'cupom destacavel so com face=simples (o folheto dobra na borda de baixo, onde fica o cupom)'
    assert 16 <= L <= 45, 'diametro do furo (gargalo) L de 16 a 45 mm'
    sl0 = R(min(6.0, max(4.0, 0.15 * L))) if furo == 'estrela' else 0.0
    ponte = R(max(12.0, 0.3 * L, sl0 + 8.5 if furo == 'estrela' else 0))   # (banca corte) cartao acima do furo; estrela: ponta da fenda + 8,5
    lado = R(max(10.0, 0.25 * L, sl0 + 8.0 if furo == 'estrela' else 0))   # cartao dos lados do furo (estrela: fenda + 8)
    assert C >= L + 2 * lado, 'C pequeno para o furo: minimo %g mm (furo %g + 2 x %g)' % (L + 2 * lado, L, lado)
    yc = R(A - ponte - L / 2.0)                       # centro do furo
    if formato == 'arco':                              # meia-lua concentrica ao furo quando cabe (ponte igual em volta)
        yc = R(min(yc, A - C / 2.0)) if C / 2.0 >= L / 2.0 + ponte else yc
    area_baixo = yc - L / 2.0 - 5.0                    # area de arte abaixo do furo (5 mm de respiro)
    Hc = R(max(25.0, min(40.0, round(0.25 * A)))) if cupom == 'sim' else 0.0   # (fila do investigador) cupom destacavel embaixo
    assert area_baixo - (Hc + 3.0 if cupom == 'sim' else 0.0) >= 30.0, 'A pequeno: precisa de pelo menos 30 mm de cartao abaixo do furo%s (A minimo %g)' % (' e acima do cupom' if cupom == 'sim' else '', R(A - area_baixo + 30 + (Hc + 3.0 if cupom == 'sim' else 0.0)))
    assert 0.25 <= t <= 0.7, 'cartao 0,25 a 0,7 mm'
    st = Structure(CODE, SLUG, 'Colar de garrafa (gargantilha)', 'Bottle neck hanger', 'Formatos especiais',
                   'bottle neck hanger / neck tag (cartao com furo de gargalo, opcional folheto dobrado)',
                   {'C': C, 'L': L, 'A': A}, t, ('Cartao 250 a 300 g (supremo, kraft ou couche fosco); 350 g so no formato arco (fenda lateral: a faixa acima do furo torce para abrir)' if furo == 'fenda_lateral' else 'Cartao 300 a 350 g (supremo, kraft, couche fosco ou cartao texturizado); acima de 350 g so com furo estrela'),
                   {'furo': furo, 'formato': formato, 'face': face, 'cupom': cupom},
                   (['Cortar (fibra do cartao no sentido da altura: o colar nao enrola).'] +
                    (['Vincar a linha azul de baixo, pre-quebrar o vinco e dobrar o folheto para tras (para cima); a Frente fica por fora.',
                      'Prender o folheto com 1 ponto de cola ou fita dupla face no meio da borda de cima do folheto (sem isso o cartao tende a abrir). Evitar cor chapada escura sobre o vinco (cartao 350 g pode trincar) ou laminar.'] if face == 'dobrado' else []) +
                    ['Passar o furo pela tampa / rolha da garrafa e descer ate o pescoco (%s).' % ('as pontas da estrela abrem e depois seguram no gargalo' if furo == 'estrela' else ('fenda lateral: torcer levemente as bordas da fenda (sem dobrar a parte acima do furo) e encaixar DE LADO no gargalo, logo abaixo da tampa; L = diametro do gargalo + 1 mm; serve para tampa larga, bomba ou valvula que nao passam pelo furo' if furo == 'fenda_lateral' else 'furo liso: L = diametro da TAMPA/rolha + 1 mm (nao o do gargalo)')),
                     'A frente fica virada para fora (rotulo da garrafa); o colar pende de pe com o furo em cima.'] +
                    (['Cupom: o cliente destaca a faixa de baixo pelo picote (dobrar para frente e para tras no picote e puxar, comecando pelo entalhe de um dos lados). Nao dobrar o picote antes da entrega.'] if cupom == 'sim' else [])))
    pc = Piece('colar', 'Colar', 'Neck hanger')
    rc = 3.0
    duplo = False   # (banca vinco 29/11 20h17) vinco duplo 2t (0,8 mm) nao cabe no fio 2 pt: vinco SIMPLES com canal da matriz = fio + 1,5 t
    Lt = R(2 * t) if duplo else 0.0
    F = _contorno(0, 0, C, A, formato, rc)
    # Frente: borda de baixo reta quando ha folheto (e o vinco)
    if face == 'dobrado':
        F = _contorno(0, 0, C, A, formato, rc)
        if formato == 'arco':
            F = [(R(x), R(y)) for x, y in ([(0, 0), (C, 0)] + [(R(C / 2 + C / 2 * math.cos(math.pi * k / 64)), R(A - C / 2 + C / 2 * math.sin(math.pi * k / 64))) for k in range(65)])]
        else:
            F = [(R(x), R(y)) for x, y in fillet(rect(0, 0, C, A), {2: rc, 3: rc})]
    pc.add('F', 'Frente', 'Front', 'face', F, cover=rect(0, 0, C, A))   # cantos R3 / meia-lua: cobertura = retangulo (teste 3D)
    # furo do gargalo
    hole = Point(C / 2.0, yc).buffer(L / 2.0, 64).simplify(0.02)
    hpts = [(R(x), R(y)) for x, y in hole.exterior.coords[:-1]]
    pc.extra_cuts.append({'pts': hpts, 'closed': True, 'nome': 'furo do gargalo O %g' % L})
    nf = 0
    if furo == 'estrela':
        nf = 8 if L >= 24 else 6
        sl = sl0                                        # fenda radial
        off = 0.0 if nf == 6 else math.pi / nf          # (banca vinco/corte) nenhuma fenda reto para cima (ponte) nem para baixo
        bF0 = Polygon(F).exterior
        def _dmin(s_):
            return min(bF0.distance(Point(C / 2 + (L / 2 + s_) * math.cos(2 * math.pi * k / nf + off),
                                          yc + (L / 2 + s_) * math.sin(2 * math.pi * k / nf + off))) for k in range(nf))
        while sl > 3.0 and _dmin(sl) < 8.0: sl = R(sl - 0.25)   # meia-lua estreita: encurta a fenda (ponta >= 8 mm da borda)
        assert _dmin(sl) >= 8.0 and sl >= 4.0, 'C pequeno para o furo estrela (fenda minima 4 mm a 8 mm da borda): aumente C ou use furo=liso'
        for k in range(nf):
            a = 2 * math.pi * k / nf + off
            p1 = (R(C / 2 + (L / 2 - 0.3) * math.cos(a)), R(yc + (L / 2 - 0.3) * math.sin(a)))
            p2 = (R(C / 2 + (L / 2 + sl) * math.cos(a)), R(yc + (L / 2 + sl) * math.sin(a)))
            pc.extra_cuts.append({'pts': [p1, p2], 'closed': False, 'nome': 'fenda da estrela %d' % (k + 1)})
        rno = L / 2 + sl + 3.0
        bF = Polygon(pc.panels['F'].pts).exterior
        dmin = min(bF.distance(Point(c['pts'][1])) for c in pc.extra_cuts if not c['closed'])
        pc.checks.append(('ponta das fendas ate a borda do colar >= 8 mm', R(dmin), max(8.0, R(dmin)), 0.01))
    elif furo == 'fenda_lateral':
        # (fila do investigador 29/11) slit to hole: fenda reta do furo ate a borda direita, 30 graus acima da horizontal;
        # o cartao abre na fenda e entra de lado no gargalo (tampa larga, bomba, valvula, rolha com cabeca)
        sl = 0.0
        a = math.radians(30.0)
        bF = Polygon(pc.panels['F'].pts).exterior
        far = (C / 2 + 2 * C * math.cos(a), yc + 2 * C * math.sin(a))
        from shapely.geometry import LineString
        xp = LineString([(C / 2, yc), far]).intersection(bF)
        pts_x = [xp] if xp.geom_type == 'Point' else list(getattr(xp, 'geoms', []))
        pe = min(pts_x, key=lambda q: Point(C / 2, yc).distance(q))
        p1 = (R(C / 2 + (L / 2 - 0.3) * math.cos(a)), R(yc + (L / 2 - 0.3) * math.sin(a)))
        comp = R(math.hypot(pe.x - C / 2, pe.y - yc) - L / 2)
        assert comp >= 8.0, 'fenda lateral curta demais'
        if formato == 'retangular':
            # (banca vinco/corte 29/11 21h17) borda vertical: os ultimos 3 mm entram PERPENDICULARES a borda (sem ponta de 60 graus que orelha)
            xk = C - 3.0
            pk = (R(xk), R(yc + (xk - C / 2) * math.tan(a)))
            p2 = (R(C + 0.5), pk[1])                       # (banca) sobrepasso 0,5 mm no refugo: a fenda abre limpa
            fpts = [p1, pk, p2]
        else:
            # arco: a fenda e radial e chega a 90 graus na meia-lua; so o sobrepasso de 0,5 mm
            p2 = (R(pe.x + 0.5 * math.cos(a)), R(pe.y + 0.5 * math.sin(a)))
            fpts = [p1, p2]
        pc.extra_cuts.append({'pts': fpts, 'closed': False, 'nome': 'fenda lateral (do furo ate a borda, sobrepasso 0,5 mm)'})
        pc.checks.append(('fenda lateral passa da borda (sobrepasso 0,3 a 0,7 mm)', R(bF.distance(Point(p2))), 0.5, 0.2))
        pc.checks.append(('fenda lateral acima do centro do furo (nao corta a area de arte)', R(min(q[1] for q in fpts) - yc), max(0.0, R(min(q[1] for q in fpts) - yc)), 0.01))
        rno = L / 2 + 3.0
        from shapely.geometry import LineString as _LS
        zf = _LS(fpts).buffer(3.0, 8).intersection(Polygon(pc.panels['F'].pts))   # (banca arte) zona recortada pelo contorno
        if zf.geom_type != 'Polygon': zf = max(zf.geoms, key=lambda g: g.area)
        pc.no_art.append({'poly': [(R(x), R(y)) for x, y in zf.exterior.coords[:-1]],
                          'motivo': 'fenda lateral (+3 mm): sem logo/texto (o cartao abre ai); cor/fundo podem passar', 'tipo': 'evitar_texto'})
    else:
        sl = 0.0
        rno = L / 2 + 3.0
    pc.no_art.append({'poly': [(R(x), R(y)) for x, y in Point(C / 2.0, yc).buffer(rno, 48).exterior.coords[:-1]],
                      'motivo': 'furo do gargalo%s (+3 mm): sem logo/texto; cor/fundo podem passar' % (' e fendas' if nf else ''), 'tipo': 'evitar_texto'})
    # folheto (dobra na borda de baixo; sobe por tras e para 5 mm abaixo do furo/fendas)
    Av = 0.0
    if face == 'dobrado':
        Av = R(math.floor(yc - rno - 5.0))
        assert Av >= 30.0, 'folheto ficaria com menos de 30 mm: aumente A'
        if duplo:
            pc.add('T', 'Lombada (vinco duplo)', 'Spine (double score)', 'lombada', rect(0, -Lt, C, 0), 'F', [(C, 0), (0, 0)], 90)
            y0v = -Lt
            par, ax, ang = 'T', [(C, -Lt), (0, -Lt)], 90
        else:
            y0v = 0.0
            par, ax, ang = 'F', [(C, 0), (0, 0)], 180
        V = [(R(x), R(y)) for x, y in fillet(rect(0, y0v - Av, C, y0v), {0: rc, 1: rc})]
        pc.add('V', 'Folheto (atras)', 'Back leaflet', 'verso', V, par, ax, ang, cover=None)
        pc.checks.append(('folheto nao cobre o furo nem as fendas (folga >= 5 mm)', R(yc - rno - Av), 5.0, 1.0))
    # cupom destacavel (banca 30/11 0h17): entalhe duplo R3 nas 2 laterais na altura do picote (ponta em x=3 / C-3, os cantos
    # do colar e do cupom ficam R3 depois de destacar) + fio de picote 4x1 de x=3 a C-3, comecando e terminando em PONTE de 1 mm na ponta
    if cupom == 'sim':
        yk = Hc
        ent = 3.0
        cut_l = sbox(-1.0, yk - ent, ent, yk + ent).difference(Point(ent, yk + ent).buffer(ent, 64)).difference(Point(ent, yk - ent).buffer(ent, 64))
        cut_r = sbox(C - ent, yk - ent, C + 1.0, yk + ent).difference(Point(C - ent, yk + ent).buffer(ent, 64)).difference(Point(C - ent, yk - ent).buffer(ent, 64))
        Fp = Polygon(pc.panels['F'].pts).difference(cut_l).difference(cut_r)
        assert Fp.geom_type == 'Polygon'
        Fp = Fp.simplify(0.01)
        pc.panels['F'].pts = [(R(x), R(y)) for x, y in Fp.exterior.coords[:-1]]
        x0, x1 = ent + 1.0, C - ent - 1.0          # ponte de 1 mm encostada em cada ponta de entalhe
        tot = x1 - x0
        n = max(3, int(round((tot + 1.0) / 5.0)))
        ccf = (tot - (n - 1) * 1.0) / n
        cc = R(ccf)
        for k in range(n):
            a_ = x0 + k * (ccf + 1.0)
            pc.extra_cuts.append({'pts': [(R(a_), yk), (R(a_ + ccf), yk)], 'closed': False, 'tipo': 'picote', 'nome': 'picote do cupom %d/%d' % (k + 1, n)})
        pc.no_art.append({'poly': rect(0, yk - 2.0, C, yk + 2.0), 'motivo': 'picote do cupom (+/-2 mm): sem texto/logo; cor/fundo podem passar', 'tipo': 'evitar_texto'})
        pc.checks.append(('picote do cupom: traco 3,5 a 4,5 mm, ponte 1 mm', min(4.5, max(3.5, cc)), cc, 0.01))
        pc.checks.append(('ponta do entalhe ate o 1o traco = 1 mm (ponte)', R(pc.extra_cuts[-n]['pts'][0][0] - ent), 1.0, 0.01))
        pc.checks.append(('ultimo traco ate a ponta do entalhe direito = 1 mm (ponte)', R(C - ent - pc.extra_cuts[-1]['pts'][1][0]), 1.0, 0.01))
        pc.checks.append(('area de arte entre cupom e furo >= 30 mm', R(yc - L / 2.0 - 5.0 - Hc - 3.0), max(30.0, R(yc - L / 2.0 - 5.0 - Hc - 3.0)), 0.01))
        ilha = rect(6.5, 3.5, R(C - 6.5), R(Hc - 5.5))
        st.params['cupom'] = {'y_picote': yk, 'altura': Hc, 'linha': [(ent, yk), (R(C - ent), yk)],
                              'entalhes': 'R3 duplo nas 2 laterais, ponta em x=3 e x=C-3 na altura do picote',
                              'picote_mm': {'corte': cc, 'ponte': 1.0, 'n_tracos': n, 'pontas': 'ponte de 1 mm na ponta de cada entalhe'},
                              'ilha': {'nome': 'cupom', 'poligono': ilha, 'uso': 'QR / desconto / validade (texto de pe)', 'qr_max_mm': R(min(Hc - 13.0, C - 17.0)), 'margem_branca_mm': 2.0},
                              'nota_3d': 'picote NAO e furo: desenhar a linha (linha) tracejada 4/1 na textura; entalhes ja estao no contorno'}
    # arte
    seg = sbox(3, max(3.0, 0), C - 3, yc - rno - 3.0)
    pc.art.append({'panel': 'F', 'up3d': (0, 1, 0), 'principal': True,
                   'nota': 'frente: logo / nome do produto ABAIXO do furo (de pe com o furo em cima); a faixa acima e dos lados do furo (ponte) e estreita: so cor/ilustracao ou texto pequeno'})
    if cupom == 'sim':
        assert (yc - rno - 3.5) - (Hc + 5.5) >= 25.0, 'A pequeno para cupom: a area da logo entre o picote e o furo ficaria com menos de 25 mm (aumente A em %g mm)' % R(25.0 - ((yc - rno - 3.5) - (Hc + 5.5)))
        pc.art[-1]['ilhas_seguras'] = True   # o cupom vira ilha segura (QR, desconto)
        pc.art[-1]['area_logo'] = rect(3.5, R(Hc + 5.5), R(C - 3.5), R(yc - rno - 3.5))   # (cupom) logo centrada entre o picote e o furo
        pc.art[-1]['nota'] += '; CUPOM embaixo (abaixo do picote, %g mm): desconto, QR (minimo 18-20 mm com margem branca), validade - texto de pe; a logo vai entre o picote e o furo; verso do cupom sem impressao (face simples)' % Hc
    if face == 'dobrado':
        pc.art.append({'panel': 'V', 'up3d': (0, 1, 0), 'nota': 'folheto (lado de fora = costas do colar): receita, harmonizacao, mensagem, contato; de pe com a frente. O lado de dentro do folheto e o verso da Frente nao recebem arte (impressao 1 lado)'})
        if duplo:
            pc.so_cor = ['T']
            pc.so_cor_info = {'T': {'cor_de': 'F', 'nota': 'lombada estreita (%g mm): so cor' % Lt}}
        pc.box = {'bbox': (0, C, 0, A, -Lt, 0), 'faces': ['z1']} if duplo else {'bbox': (0, C, 0, A, 0, 0), 'faces': ['z0']}
    else:
        pc.box = {'bbox': (0, C, 0, A, 0, 0), 'faces': ['z0']}
    hF = pc.panels['F'].poly.bounds
    pc.checks.append(('altura real da Frente = A', R(hF[3] - hF[1]), A, 0.01))
    pc.checks.append(('largura real = C', R(hF[2] - hF[0]), C, 0.01))
    pc.checks.append(('cartao dos lados do furo >= %g mm' % lado, R((C - L) / 2), max(lado, (C - L) / 2), 0.01))
    pc.checks.append(('ponte acima do furo >= 12 mm', R(A - yc - L / 2), max(12.0, A - yc - L / 2), 0.01))
    pc.checks.append(('area de arte abaixo do furo >= 30 mm', R(area_baixo), max(30.0, area_baixo), 0.01))
    st.params['furo_mm'] = L
    st.params['centro_furo_y'] = yc
    st.params['ficha_faca'] = 'furo O %g mm%s; cantos R3; %s' % (L, (' com %d fendas radiais de %g mm (corte, sem tirar papel)' % (nf, sl)) if nf else ((' com fenda lateral a 30 graus (corte aberto, sobrepasso 0,5 mm; %s); na folha deixar >= 1 mm livre do lado da fenda' % ('ultimos 3 mm perpendiculares a borda: fenda em 2 pecas de fio ou trecho final feito pelo faquista' if formato == 'retangular' else 'radial, 90 graus na meia-lua')) if furo == 'fenda_lateral' else ''),
                                                                 ('folheto %g mm dobrado atras; vinco simples 180 graus: fio 2 pt, canal da matriz = fio + 1,5 t' % Av) if face == 'dobrado' else 'peca unica sem dobra') + ((('; cupom %g mm: entalhe duplo R3 nas laterais a %g mm da base; fio de picote de 2 pt (traco ~3,8 / ponte 1, passo ~4,8; com fio 4x1 comercial: centralizar e aceitar ponte de 1 a 1,5 mm nas pontas), mesma altura do fio de corte, borracha dos 2 lados, de x=3 a C-3 terminando em ponte nos entalhes (camada Picote; plotter: tracos de trajetos_faca); couche 350 g ou laminado: opcional ponte 0,8 mm (4,2/0,8), nunca menos') % (Hc, Hc)) if cupom == 'sim' else '')
    pc.cotas_h = [(0, C, '%g' % C)]
    pc.cotas_v = ([(-(Lt + Av), -Lt, '%g' % Av)] if face == 'dobrado' else []) + ([(0, Hc, '%g' % Hc)] if cupom == 'sim' else []) + [(0, A, '%g' % A)]
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
