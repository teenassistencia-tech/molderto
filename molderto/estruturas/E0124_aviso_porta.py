# -*- coding: utf-8 -*-
"""E0124 - Aviso de porta / maçaneta (door hanger). Cartao, peca unica sem dobra.
Cartao alto com furo perto do topo para o pescoco da macaneta (redonda ou alavanca), com fenda lateral que abre para
encaixar de lado (padrao de mercado) ou furo liso; impressao frente e verso ("Nao perturbe" / "Favor arrumar", promocao,
cardapio de hotel, aviso de condominio, panfleto porta a porta). Opcional cartao destacavel picotado embaixo (cupom /
cartao de visita 90 x 50).
C = largura, A = altura total, L = diametro do furo (30 a 75 mm; pescoco da macaneta + folga; alavanca: 32 a 38 mm).
Uso: python E0124_aviso_porta.py C L A [t] [--var furo=fenda|liso] [--var topo=reto|arco] [--var cupom=nao|sim]
Base: geometria propria na linha da E0084 (colar de garrafa); sem DEPS de outra estrutura."""
import math
from shapely.geometry import Polygon, Point, LineString, box as sbox
from molderto import Structure, Piece, R, rect, fillet, cli

CODE, SLUG = 'E0124', 'aviso_porta'
SIZES = [(90, 38, 220), (100, 38, 230), (110, 45, 280)]


def _contorno(C, A, topo, rc):
    if topo == 'arco':
        r = C / 2.0
        n = 72
        yc = A - r
        arc = [(r + r * math.cos(math.pi * k / n), yc + r * math.sin(math.pi * k / n)) for k in range(n + 1)]
        pts = fillet([(0, 0), (C, 0)] + arc, {0: rc, 1: rc})
    else:
        pts = fillet(rect(0, 0, C, A), {0: rc, 1: rc, 2: rc, 3: rc})
    return [(R(x), R(y)) for x, y in pts]


def build(C, L, A, t=0.4, furo='fenda', topo='reto', cupom='nao'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert furo in ('fenda', 'liso') and topo in ('reto', 'arco') and cupom in ('nao', 'sim')
    assert 30 <= L <= 75, 'diametro do furo L de 30 a 75 mm'
    assert 0.25 <= t <= 0.6, 'cartao 0,25 a 0,6 mm (250 a 350 g)'
    assert 70 <= C <= 160 and 150 <= A <= 400, 'C 70 a 160 mm, A 150 a 400 mm'
    ponte = R(max(18.0, 0.4 * L))                     # (banca vinco) cartao acima do furo: aviso de hotel tira-e-poe muitas vezes
    lado = R(max(15.0, 0.35 * L))                     # cartao dos lados do furo
    assert C >= L + 2 * lado, 'C pequeno para o furo: minimo %g mm (furo %g + 2 x %g)' % (L + 2 * lado, L, lado)
    yc = R(A - ponte - L / 2.0)
    if topo == 'arco' and C / 2.0 >= L / 2.0 + ponte:
        yc = R(min(yc, A - C / 2.0))                   # furo concentrico a meia-lua (ponte igual em volta)
    Hc = 0.0
    if cupom == 'sim':
        Hc = 55.0 if C >= 96 else 50.0                 # cartao de visita 90 x 50 cabe com margem (C >= 96); senao cupom 50
    rno = L / 2.0 + 3.0
    area_logo_h = (yc - rno - 3.5) - ((Hc + 5.5) if cupom == 'sim' else 3.5)
    assert area_logo_h >= 60.0, 'A pequeno: area de arte abaixo do furo%s ficaria com %g mm (minimo 60; aumente A)' % (' e acima do cupom' if cupom == 'sim' else '', R(area_logo_h))
    mat = 'Cartao 300 a 350 g (couche fosco ou brilho, supremo, kraft); impressao frente e verso; laminacao fosca opcional (aviso reutilizavel de hotel)'
    st = Structure(CODE, SLUG, 'Aviso de porta (door hanger, macaneta)', 'Door hanger', 'Formatos especiais',
                   'door hanger (cartao de macaneta com furo e fenda lateral; opcional cupom picotado)',
                   {'C': C, 'L': L, 'A': A}, t, mat, {'furo': furo, 'topo': topo, 'cupom': cupom},
                   ['Cortar (fibra do cartao no sentido da altura A: o aviso nao enrola na porta).'] +
                   (['Fenda lateral: abrir levemente a fenda (torcer as bordas, sem vincar a ponte de cima) e encaixar DE LADO no pescoco da macaneta, logo atras da bola ou da alavanca.'] if furo == 'fenda' else
                    ['Furo liso: na ALAVANCA, passar pela ponta da alavanca ate o pescoco (L 32 a 45 basta); na BOLA, L >= diametro da bola + 5 mm (bola 50-60 -> L 55-65); bola com L < 55: use furo=fenda.']) +
                   ['Largura x porta: com o furo no meio, metade do aviso (C/2) fica do lado da borda da porta; para nao bater no batente: C <= 2 x (distancia da broca da fechadura - 5): broca 40 (porta interna) -> C <= 70; broca 55 -> C <= 100; hotel 60/70 -> C <= 110/130.',
                    'O aviso pende de pe com o furo em cima; a face virada para o corredor e a Frente (no hotel, virar para trocar a mensagem).'] +
                   (['Cupom: o cliente destaca o cartao de baixo pelo picote (dobrar para frente e para tras e puxar, comecando pelo entalhe de um dos lados). Nao dobrar o picote antes da entrega.'] if cupom == 'sim' else []))
    pc = Piece('aviso', 'Aviso de porta', 'Door hanger')
    rc = 4.0
    F = _contorno(C, A, topo, rc)
    pc.add('F', 'Aviso (frente e verso)', 'Door hanger (front and back)', 'face', F, cover=rect(0, 0, C, A))
    hole = Point(C / 2.0, yc).buffer(L / 2.0, 72).simplify(0.02)
    pc.extra_cuts.append({'pts': [(R(x), R(y)) for x, y in hole.exterior.coords[:-1]], 'closed': True, 'nome': 'furo da macaneta O %g' % L})
    if furo == 'fenda':
        if topo == 'reto':
            # (banca corte/vinco) angulo calculado: a fenda chega na borda direita 12 mm abaixo do topo (orelha firme, nunca sai pelo topo)
            a = min(math.atan2(A - 12.0 - yc, C - 3.0 - C / 2.0), math.radians(35.0))
            assert a >= math.radians(15.0) - 1e-9, 'fenda abaixo de 15 graus: aumente L ou reduza C (ou use furo=liso)'
        else:
            a = math.radians(30.0)
        bF = Polygon(F).exterior
        far = (C / 2 + 2 * C * math.cos(a), yc + 2 * C * math.sin(a))
        xp = LineString([(C / 2, yc), far]).intersection(bF)
        pts_x = [xp] if xp.geom_type == 'Point' else list(getattr(xp, 'geoms', []))
        pe = min(pts_x, key=lambda q: Point(C / 2, yc).distance(q))
        comp = R(math.hypot(pe.x - C / 2, pe.y - yc) - L / 2)
        assert comp >= 10.0, 'fenda lateral curta demais'
        p1 = (R(C / 2 + (L / 2 - 0.3) * math.cos(a)), R(yc + (L / 2 - 0.3) * math.sin(a)))   # entra 0,3 mm no refugo do furo
        if topo == 'reto':
            xk = C - 3.0                                   # ultimos 3 mm perpendiculares a borda (sem ponta de 60 graus)
            pk = (R(xk), R(yc + (xk - C / 2) * math.tan(a)))
            fpts = [p1, pk, (R(C + 0.5), pk[1])]           # sobrepasso 0,5 mm no refugo
            pc.checks.append(('orelha acima da fenda (topo reto) >= 10 mm', R(A - pk[1]), max(10.0, R(A - pk[1])), 0.01))
            pc.checks.append(('angulo da fenda 15 a 35 graus', R(math.degrees(a)), min(35.0, max(15.0, R(math.degrees(a)))), 0.01))
            st.params['fenda_graus'] = R(math.degrees(a))
        else:
            fpts = [p1, (R(pe.x + 0.5 * math.cos(a)), R(pe.y + 0.5 * math.sin(a)))]   # radial: 90 graus na meia-lua
        pc.extra_cuts.append({'pts': fpts, 'closed': False, 'nome': 'fenda lateral (do furo ate a borda, sobrepasso 0,5 mm)'})
        pc.checks.append(('fenda lateral passa da borda (sobrepasso 0,3 a 0,7 mm)', R(bF.distance(Point(fpts[-1]))), 0.5, 0.2))
        pc.checks.append(('fenda acima do centro do furo (nao corta a area de arte)', R(min(q[1] for q in fpts) - yc), max(0.0, R(min(q[1] for q in fpts) - yc)), 0.01))
        zf = LineString(fpts).buffer(0.05, 2).intersection(Polygon(F))
        if zf.geom_type != 'Polygon': zf = max(zf.geoms, key=lambda g: g.area)
        # (tipo proibido + sangria_entra: vale para FRENTE e VERSO; a area segura fica a 3 mm; a cor/fundo passam pela fenda)
        pc.no_art.append({'poly': [(R(x), R(y)) for x, y in zf.exterior.coords[:-1]], 'motivo': 'fenda lateral: sem logo/texto a menos de 3 mm (o cartao abre ai); cor/fundo podem passar', 'tipo': 'proibido', 'sangria_entra': True})
    pc.no_art.append({'poly': [(R(x), R(y)) for x, y in Point(C / 2.0, yc).buffer(L / 2.0, 72).simplify(0.02).exterior.coords[:-1]],
                      'motivo': 'furo da macaneta (recorte): sem logo/texto a menos de 3 mm; a cor/fundo entra 3 mm no refugo do furo (sem filete branco)', 'tipo': 'proibido', 'sangria_entra': True})
    if cupom == 'sim':
        yk, ent = Hc, 2.5
        # (banca corte) entalhe em MEIA-LUA R2,5 centrado na borda (o duplo R3 tangente fazia ponta de 0 graus que o fio nao dobra)
        cut_l = Point(0.0, yk).buffer(ent, 64)
        cut_r = Point(C, yk).buffer(ent, 64)
        Fp = Polygon(pc.panels['F'].pts).difference(cut_l).difference(cut_r)
        assert Fp.geom_type == 'Polygon'
        pc.panels['F'].pts = [(R(x), R(y)) for x, y in Fp.simplify(0.01).exterior.coords[:-1]]
        x0, x1 = ent + 1.0, C - ent - 1.0
        tot = x1 - x0
        n = max(3, int(round((tot + 1.0) / 5.0)))
        ccf = (tot - (n - 1) * 1.0) / n
        for k in range(n):
            a_ = x0 + k * (ccf + 1.0)
            pc.extra_cuts.append({'pts': [(R(a_), yk), (R(a_ + ccf), yk)], 'closed': False, 'tipo': 'picote', 'nome': 'picote do cupom %d/%d' % (k + 1, n)})
        pc.no_art.append({'poly': rect(-1.0, yk - 0.05, C + 1.0, yk + 0.05), 'motivo': 'picote do cupom: sem texto/logo a menos de 3 mm (frente e verso); cor/fundo podem passar', 'tipo': 'proibido', 'sangria_entra': True})
        pc.checks.append(('picote do cupom: traco 3,5 a 4,5 mm, ponte 1 mm', min(4.5, max(3.5, ccf)), R(ccf), 0.01))
        pc.checks.append(('ponta do entalhe ate o 1o traco = 1 mm (ponte)', R(pc.extra_cuts[-n]['pts'][0][0] - ent), 1.0, 0.01))
        pc.checks.append(('ultimo traco ate a ponta do entalhe direito = 1 mm (ponte)', R(C - ent - pc.extra_cuts[-1]['pts'][1][0]), 1.0, 0.01))
        st.params['cupom'] = {'y_picote': yk, 'altura': Hc, 'linha': [(ent, yk), (R(C - ent), yk)],
                              'cabe_cartao_90x50': C >= 96,
                              'entalhes': 'meia-lua R2,5 centrada nas 2 bordas laterais na altura do picote (fundo em x=2,5 e x=C-2,5)',
                              'picote_mm': {'corte': R(ccf), 'ponte': 1.0, 'n_tracos': n},
                              'ilha': {'nome': 'cupom', 'poligono': rect(6.5, 3.5, R(C - 6.5), R(Hc - 5.5)), 'uso': ('cartao de visita 90x50 / desconto / QR (de pe)' if C >= 96 else 'cupom de desconto / QR (de pe; cartao de visita 90x50 nao cabe com C < 96)'), 'qr_max_mm': R(min(Hc - 13.0, C - 17.0)), 'margem_branca_mm': 2.0},
                              'nota_3d': 'picote NAO e furo: desenhar a linha tracejada 4/1 na textura; entalhes ja estao no contorno'}
    y_logo0 = R(Hc + 5.5) if cupom == 'sim' else 3.5
    alogo = rect(3.5, y_logo0, R(C - 3.5), R(yc - rno - 3.5))
    nota_c = ('; CUPOM embaixo (abaixo do picote, %g mm): cartao de visita / desconto / QR (minimo 18-20 mm com margem branca) de pe nos 2 lados' % Hc) if cupom == 'sim' else ''
    pc.art.append({'panel': 'F', 'up3d': (0, 1, 0), 'principal': True, 'area_logo': alogo, 'ilhas_seguras': cupom == 'sim',
                   'nota': 'FRENTE (virada para o corredor): mensagem principal / logo ABAIXO do furo, de pe com o furo em cima; a faixa acima e dos lados do furo e estreita: so cor ou texto pequeno' + nota_c})
    pc.art.append({'panel': 'F', 'up3d': (0, 1, 0), 'lado': 'verso', 'area_logo': alogo, 'ilhas_seguras': cupom == 'sim',
                   'nota': 'VERSO (2a mensagem, ex.: "Favor arrumar" / cardapio / mapa): mesmo para cima (furo em cima); na faca a imagem do verso sai ESPELHADA esquerda-direita (a fenda fica do lado esquerdo olhando o verso); sem logo/texto a 3 mm do furo, da fenda e do picote' + nota_c})
    pc.box = {'bbox': (0, C, 0, A, 0, 0), 'faces': ['z0']}
    hF = pc.panels['F'].poly.bounds
    pc.checks.append(('altura real = A', R(hF[3] - hF[1]), A, 0.01))
    pc.checks.append(('largura real = C', R(hF[2] - hF[0]), C, 0.01))
    pc.checks.append(('cartao dos lados do furo >= %g mm' % lado, R((C - L) / 2), max(lado, R((C - L) / 2)), 0.01))
    pc.checks.append(('ponte acima do furo >= 15 mm', R(A - yc - L / 2), max(15.0, R(A - yc - L / 2)), 0.01))
    pc.checks.append(('area de arte (logo) abaixo do furo >= 60 mm', R(area_logo_h), max(60.0, R(area_logo_h)), 0.01))
    st.params['furo_mm'] = L
    st.params['centro_furo_y'] = yc
    st.params['impressao'] = 'frente e verso (2 faces de arte no mesmo painel: lado frente e lado verso)'
    st.params['ficha_faca'] = ('furo O %g mm a %g mm do topo (centro); cantos R%g; %s; peca unica sem vinco' % (L, R(A - yc), rc,
                               'fenda lateral a %g graus ate a borda direita (corte aberto, sobrepasso 0,5 mm; %s); na folha deixar >= 1 mm livre do lado da fenda' % (R(math.degrees(a)), 'ultimos 3 mm perpendiculares a borda, 12 mm abaixo do topo' if topo == 'reto' else 'radial, 90 graus na meia-lua') if furo == 'fenda' else 'furo liso')) + \
                              (('; cupom %g mm: entalhe meia-lua R2,5 nas laterais; fio de picote 2 pt (traco ~%.1f / ponte 1) de x=3,5 a C-3,5, ponte de 1 mm nas pontas; borracha dos 2 lados; aviso laminado: sem laminacao na faixa do picote ou picote 3x1' % (Hc, ccf)) if cupom == 'sim' else '')
    pc.cotas_h = [(0, C, '%g' % C)]
    pc.cotas_v = ([(0, Hc, '%g' % Hc)] if cupom == 'sim' else []) + [(0, A, '%g' % A)]
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
