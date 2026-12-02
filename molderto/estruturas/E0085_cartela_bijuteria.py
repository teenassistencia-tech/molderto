# -*- coding: utf-8 -*-
"""E0085 - Cartela de bijuteria (brinco, colar, pulseira). Cartao.
Cartela plana (display card) para expor e vender bijuteria: furos ou cruzes para brincos (pino/tarraxa ou gancho),
fendas laterais para corrente de colar ou pulseira, furo de pendurar (euro ou redondo) opcional no topo.
C = largura, A = altura, L nao e usado (0).
Uso: python E0085_cartela_bijuteria.py C 0 A [t] [--var tipo=brinco|colar|pulseira] [--var furo=euro|redondo|nao]
     [--var pares=auto|1|2|3] [--var fixacao=furo|cruz] [--var cantos=arredondados|retos]"""
from shapely.geometry import Polygon, Point, LineString, box as sbox
from shapely.ops import unary_union
import math
from molderto import Structure, Piece, R, rect, fillet, cli, _area_logo_auto

CODE, SLUG = 'E0085', 'cartela_bijuteria'
SIZES = [(50, 0, 60), (70, 0, 90), (90, 0, 130)]


def furo_shape(cx, cy, tipo, W):
    """furo de pendurar (mesmo desenho da E0014/E0083). Devolve (pts, topo acima do centro, base abaixo do centro)."""
    if tipo == 'redondo':
        g = Point(cx, cy).buffer(3.0, 24)      # O 6 mm
        up, dn = 3.0, 3.0
    else:   # euro (sombrero): fenda w x 6 com bossa central O 12 para cima
        w = 30.0 if W >= 100 else 25.0
        g = unary_union([sbox(cx - w / 2 + 3, cy - 3, cx + w / 2 - 3, cy + 3), Point(cx - w / 2 + 3, cy).buffer(3, 16),
                         Point(cx + w / 2 - 3, cy).buffer(3, 16), Point(cx, cy + 3).buffer(6, 24)]).buffer(1.0).buffer(-1.0)
        up, dn = 9.0, 3.0
    g = g.simplify(0.02)
    return [(R(x), R(y)) for x, y in g.exterior.coords[:-1]], up, dn


def _fenda_lateral(C, y, lado, comp, ang=40.0, sobe=False):
    """fenda aberta da borda para dentro, descendo (a corrente assenta no fundo da fenda e o peso puxa para dentro).
    lado 'E' (x=0) ou 'D' (x=C). Sobrepasso 0,5 mm no refugo. Devolve pts (borda -> ponta)."""
    a = math.radians(ang)
    s = 1 if lado == 'E' else -1
    x0 = 0.0 if lado == 'E' else C
    if sobe: a = -a                                                   # (banca corte) fenda de baixo da pulseira SOBE (o fio de baixo e puxado para cima)
    xb, yb = x0 - s * 0.5 * math.cos(a), y + 0.5 * math.sin(a)
    xp, yp = x0 + s * comp * math.cos(a), y - comp * math.sin(a)      # ponta dentro da cartela
    return [(R(xb), R(yb)), (R(xp), R(yp))]


def build(C, L, A, t=0.5, tipo='brinco', furo='euro', pares='auto', fixacao='furo', cantos='arredondados'):
    C, A, t = float(C), float(A), float(t)
    assert tipo in ('brinco', 'colar', 'pulseira') and furo in ('euro', 'redondo', 'nao')
    assert fixacao in ('furo', 'cruz') and cantos in ('arredondados', 'retos')
    assert 0.3 <= t <= 0.7, 'cartao 0,3 a 0,7 mm (300 a 450 g)'
    assert C >= 35 and A >= 40, 'minimos: C 35, A 40 mm'
    if furo == 'euro': assert C >= 45, 'furo euro pede C >= 45 mm (fenda de 25 mm + 10 de cada lado)'
    # ---- faixa de cima (furo de pendurar) ----
    ponte = 7.0                                        # cartao acima do furo de pendurar (gancho de gondola)
    if furo != 'nao':
        _, up, dn = furo_shape(0, 0, furo, C)
        yh = R(A - ponte - up)
        y_top_util = yh - dn - 4.0                    # 4 mm abaixo do furo
    else:
        yh = None
        y_top_util = A - 6.0
    st = Structure(CODE, SLUG, 'Cartela de bijuteria (brinco, colar, pulseira)', 'Jewelry display card (earrings, necklace, bracelet)',
                   'Formatos especiais', 'display card / cartela de bijuteria (peca unica plana, sem cola)',
                   {'C': C, 'L': 0, 'A': A}, t,
                   ('Cartao 350 a 400 g (supremo, kraft, couche fosco ou cartao texturizado): colar/pulseira puxam a cartela pelas fendas' if tipo != 'brinco' else 'Cartao 300 a 400 g (supremo, kraft, couche fosco ou cartao texturizado); brinco de pino pesado: 350 g ou mais'),
                   {'tipo': tipo, 'furo': furo, 'pares': pares, 'fixacao': fixacao, 'cantos': cantos}, [])
    pc = Piece('cartela', 'Cartela', 'Display card')
    rc = 3.0 if cantos == 'arredondados' else 1.0
    F = [(R(x), R(y)) for x, y in fillet(rect(0, 0, C, A), {0: rc, 1: rc, 2: rc, 3: rc})]
    pc.add('F', 'Frente', 'Front', 'face', F, cover=rect(0, 0, C, A))
    if furo != 'nao':
        hp, up, dn = furo_shape(C / 2.0, yh, furo, C)
        pc.extra_cuts.append({'pts': hp, 'closed': True, 'nome': 'furo de pendurar (%s)' % furo})
        hz = Polygon(hp).buffer(3.0, 16)
        pc.no_art.append({'poly': [(R(x), R(y)) for x, y in hz.exterior.coords[:-1]],
                          'motivo': 'furo de pendurar (+3 mm): sem logo/texto; cor/fundo podem passar', 'tipo': 'evitar_texto'})
        pc.checks.append(('ponte acima do furo de pendurar >= 7 mm', R(A - (yh + up)), 7.0, 0.01))
    pontos = []          # (x, y) dos furos/cruzes de brinco
    fendas = []
    texto_baixo = 10.0   # faixa de texto embaixo (preco, marca, "prata 925")
    montagem = ['Cortar (fibra do cartao no sentido da altura A: a cartela nao enverga com o peso).']
    if tipo == 'brinco':
        dx = R(max(16.0, min(30.0, 0.4 * C)))             # distancia entre os 2 brincos do par
        dy = 20.0                                          # passo minimo entre fileiras de pares
        y_lim = (yh - dn - 6.0) if furo != 'nao' else (A - 3.0)   # topo da faixa da logo (6 mm abaixo do furo de pendurar)
        y1max = y_lim - 10.0 - 8.0                                   # 1a fileira: logo de 10 mm + 7 mm (furo O 2 + 3 + 3)
        y_min = 16.0                                                 # fileira de baixo >= 18 mm da base (texto/preco)
        cab = int((y1max - y_min) // dy) + 1 if y1max >= y_min else 0
        n = min(cab, 3) if pares == 'auto' else int(pares)
        assert n >= 1, 'A pequeno para 1 par de brincos: aumente A em %g mm' % R(y_min - y1max)
        assert n <= cab, 'A pequeno para %d pares: aumente A em %g mm' % (n, R((n - 1) * dy - (y1max - y_min)))
        assert C >= dx + 2 * 10.0, 'C pequeno'
        folga_v = (y1max - y_min) - (n - 1) * dy
        y1 = y1max - min(folga_v / 2.0, 12.0)                        # sobra: metade (ate 12 mm) para a logo, o resto para o texto embaixo
        for k in range(n):
            y = R(y1 - k * dy)
            for x in (C / 2.0 - dx / 2.0, C / 2.0 + dx / 2.0):
                pontos.append((R(x), y))
        for (x, y) in pontos:
            if fixacao == 'furo':
                pc.extra_cuts.append({'pts': [(R(px), R(py)) for px, py in Point(x, y).buffer(1.0, 12).exterior.coords[:-1]],
                                      'closed': True, 'nome': 'furo de brinco O 2'})
            else:
                pc.extra_cuts.append({'pts': [(R(x - 1.5), y), (R(x + 1.5), y)], 'closed': False, 'nome': 'cruz de brinco (horizontal 3 mm)'})
                pc.extra_cuts.append({'pts': [(x, R(y - 1.5)), (x, R(y + 1.5))], 'closed': False, 'nome': 'cruz de brinco (vertical 3 mm)'})
            pc.no_art.append({'poly': [(R(px), R(py)) for px, py in Point(x, y).buffer(4.0, 16).exterior.coords[:-1]],
                              'motivo': 'furo/cruz do brinco (+3 mm): sem logo/texto; cor/fundo podem passar', 'tipo': 'evitar_texto'})
        montagem += ['Brinco de pino: passar o pino pelo %s de fora para tras e prender a tarraxa atras. Brinco de gancho/argola: passar o gancho pelo %s e fechar atras.' % (('furo O 2' if fixacao == 'furo' else 'centro da cruz'), ('furo' if fixacao == 'furo' else 'centro da cruz')),
                     'Distancia entre os brincos do par: %g mm; %d par(es).' % (dx, n)]
        st.params['brincos'] = {'pontos': pontos, 'distancia_par_mm': dx, 'pares': n, 'fixacao': fixacao,
                                'nota_3d': ('furos O 2 sao furos de verdade' if fixacao == 'furo' else 'cruz NAO tira papel: nao vira furo no 3D (desenhar um x de 3 mm na textura)')}
        # area da logo: faixa entre o furo de pendurar e a 1a fileira
        y_logo_top = R(y_lim + 3.0)
        y_logo_bot = R(pontos[0][1] + 4.0)
        area_logo = rect(4.0, y_logo_bot, R(C - 4.0), R(y_logo_top))
        pc.checks.append(('faixa da logo acima dos brincos >= 10 mm', R(y_logo_top - y_logo_bot), max(10.0, R(y_logo_top - y_logo_bot)), 0.01))
        pc.checks.append(('brinco ate a borda lateral >= 10 mm', R(C / 2.0 - dx / 2.0), max(10.0, R(C / 2.0 - dx / 2.0)), 0.01))
        pc.checks.append(('brinco de baixo ate a borda >= 16 mm (texto embaixo)', R(pontos[-1][1]), max(16.0, R(pontos[-1][1])), 0.01))
    else:
        comp = 6.0                                         # fenda da borda para dentro (descendo 40 graus)
        if tipo == 'colar':
            # fendas laterais no alto (a corrente passa por tras e entra nas 2 fendas); pingente pendura num furo no meio
            yf = R(y_top_util - 3.0)
            assert C >= 45, 'colar pede C >= 45 mm'
            for lado in ('E', 'D'):
                fendas.append(_fenda_lateral(C, yf, lado, comp))
            # pingente: furo O 2 no centro, abaixo das fendas (o fecho fica atras; o pingente pende na frente)
            ypg = R(yf - 14.0)                                       # (banca arte) pingente logo abaixo do V da corrente
            PEND = 30.0                                              # sombra do pingente (comprimento tipico ate 30 mm)
            assert ypg - PEND - 3.0 - 3.0 >= 13.0, 'A pequeno para colar com pingente: aumente A em %g mm' % R(13.0 - (ypg - PEND - 6.0))
            pontos.append((R(C / 2.0), ypg))
            pc.extra_cuts.append({'pts': [(R(px), R(py)) for px, py in Point(C / 2.0, ypg).buffer(1.0, 12).exterior.coords[:-1]],
                                  'closed': True, 'nome': 'furo do pingente O 2'})
            pc.no_art.append({'poly': [(R(px), R(py)) for px, py in Point(C / 2.0, ypg).buffer(4.0, 16).exterior.coords[:-1]],
                              'motivo': 'furo do pingente (+3 mm): sem logo/texto', 'tipo': 'evitar_texto'})
            montagem += ['Colar: abrir o fecho, passar a corrente por tras da cartela, encaixar a corrente nas 2 fendas laterais de cima (ela escorrega ate o fundo da fenda) e fechar o fecho atras.',
                         'Pingente: fica na frente, pendurado na corrente; se precisar firmar, passar um fio de nylon pelo furo do meio e amarrar atras.']
            # (banca arte) sombra da corrente (V das pontas das fendas ate o furo) e do pingente: evitar_texto
            tips = [f[1] for f in fendas]
            vz = LineString([tips[0], (C / 2.0, ypg), tips[1]]).buffer(4.0, 8).intersection(Polygon(F))
            pc.no_art.append({'poly': [(R(x), R(y)) for x, y in vz.exterior.coords[:-1]], 'motivo': 'corrente do colar (V ate o pingente, +4 mm): sem logo/texto', 'tipo': 'evitar_texto'})
            pc.no_art.append({'poly': rect(R(C / 2.0 - 12.0), R(ypg - PEND), R(C / 2.0 + 12.0), R(ypg + 4.0)), 'motivo': 'sombra do pingente (ate 30 mm abaixo do furo, +/-12 mm): sem logo/texto', 'tipo': 'evitar_texto'})
            area_logo = rect(3.0, 3.0, R(C - 3.0), R(ypg - PEND))
            st.params['colar'] = {'fendas_y': yf, 'pingente': (R(C / 2.0), ypg), 'sombra_pingente_mm': PEND}
        else:
            # pulseira: 2 pares de fendas laterais (em cima e embaixo da faixa central) -> a pulseira abraca a cartela
            yf1 = R(y_top_util - 3.0)
            yf2 = R(texto_baixo + 14.0)
            assert yf1 - yf2 >= 25.0, 'A pequeno para pulseira: aumente A em %g mm' % R(25.0 - (yf1 - yf2))
            for y, sobe in ((yf1, False), (yf2, True)):
                for lado in ('E', 'D'):
                    fendas.append(_fenda_lateral(C, y, lado, comp, sobe=sobe))
            for yt in (R(yf1 - comp * math.sin(math.radians(40))), R(yf2 + comp * math.sin(math.radians(40)))):   # (banca arte) fio da pulseira na frente
                pc.no_art.append({'poly': rect(0, R(yt - 5.0), C, R(yt + 5.0)), 'motivo': 'fio da pulseira na frente (+/-5 mm): sem logo/texto', 'tipo': 'evitar_texto'})
            montagem += ['Pulseira elastica ou de corrente: passar por tras e encaixar nas fendas laterais (cima e/ou baixo); a parte da frente da pulseira cruza a cartela na frente. Fecho atras.']
            area_logo = rect(3.0, R(yf2), R(C - 3.0), R(yf1))
            st.params['pulseira'] = {'fendas_y': [yf1, yf2]}
        for fp in fendas:
            pc.extra_cuts.append({'pts': fp, 'closed': False, 'nome': 'fenda lateral (corrente), 6 mm a 40 graus, sobrepasso 0,5 mm'})
            zf = LineString(fp).buffer(3.0, 8).intersection(Polygon(F))
            pc.no_art.append({'poly': [(R(x), R(y)) for x, y in zf.exterior.coords[:-1]],
                              'motivo': 'fenda lateral (+3 mm): sem logo/texto; cor/fundo podem passar', 'tipo': 'evitar_texto'})
        bF = Polygon(F).exterior
        pc.checks.append(('fenda passa da borda (sobrepasso 0,3 a 0,7 mm)', R(min(bF.distance(Point(fp[0])) for fp in fendas)), 0.5, 0.2))
        pc.checks.append(('ponta da fenda a >= 4 mm da borda', R(min(bF.distance(Point(fp[1])) for fp in fendas)), max(3.8, R(min(bF.distance(Point(fp[1])) for fp in fendas))), 0.01))
        st.params['fendas'] = fendas
    montagem += ['Embalar em saquinho (opcional) ou expor pendurada no gancho pelo furo de cima.' if furo != 'nao' else 'Expor em pe no balcao/caixa ou deitada.']
    st.montagem = montagem
    # area da logo = maior retangulo dentro da faixa desejada, descontando a area segura (3 mm da borda e 3 mm das zonas sem texto)
    _safe = Polygon(F).buffer(-3.0, join_style=2).difference(unary_union([Polygon(n['poly']).buffer(0) for n in pc.no_art]).buffer(3.0))
    _band = _safe.intersection(Polygon(area_logo))
    if _band.geom_type != 'Polygon': _band = max(_band.geoms, key=lambda g: g.area)
    area_logo = _area_logo_auto(_band, (0.0, 1.0))
    assert area_logo, 'sem espaco para a logo'
    _bl = Polygon(area_logo).bounds
    pc.checks.append(('area da logo >= 10 mm de altura', R(_bl[3] - _bl[1]), max(10.0, R(_bl[3] - _bl[1])), 0.01))
    if tipo == 'brinco':   # (banca arte) faixa de texto embaixo (preco, material, @); brinco pendente pode cobrir
        st.params['area_texto'] = rect(3.0, 3.0, R(C - 3.0), R(pontos[-1][1] - 7.0))
    if tipo == 'colar' or (tipo == 'brinco' and len(pontos) == 2):
        pc.panels['F'].label_dy = -12.0   # nome do painel fora do furo (so na previa)
    pc.art.append({'panel': 'F', 'up3d': (0, 1, 0), 'principal': True, 'area_logo': area_logo, 'ilhas_seguras': True,
                   'nota': ('frente: logo / marca entre o furo de pendurar e a 1a fileira de brincos; preco, material ("prata 925", "aco inox") e @ na faixa de baixo; ' if tipo == 'brinco' else
                            ('frente: logo / marca na faixa de BAIXO (o pingente e a corrente cobrem o meio e o alto); ' if tipo == 'colar' else 'frente: logo / marca entre os 2 fios da pulseira; preco e @ fora das faixas dos fios; ')) +
                           'verso: so texto pequeno (cuidados, contato) - impressao frente e verso so se a grafica fizer'})
    pc.box = {'bbox': (0, C, 0, A, 0, 0), 'faces': ['z0']}
    hF = pc.panels['F'].poly.bounds
    pc.checks.append(('altura = A', R(hF[3] - hF[1]), A, 0.01))
    pc.checks.append(('largura = C', R(hF[2] - hF[0]), C, 0.01))
    # nenhum corte interno a menos de 3 mm de outro (cartao nao rasga entre furos)
    cortes = [LineString(c['pts'] + ([c['pts'][0]] if c['closed'] else [])) for c in pc.extra_cuts]
    dm = min([cortes[i].distance(cortes[j]) for i in range(len(cortes)) for j in range(i + 1, len(cortes))
              if not (pc.extra_cuts[i]['nome'].startswith('cruz') and pc.extra_cuts[j]['nome'].startswith('cruz') and cortes[i].distance(cortes[j]) < 0.01)] or [99])
    pc.checks.append(('cortes internos afastados >= 3 mm entre si', R(min(dm, 99)), max(3.0, R(min(dm, 99))), 0.01))
    st.params['ficha_faca'] = ('cantos R%g; ' % rc) + ('furo de pendurar %s; ' % furo if furo != 'nao' else 'sem furo de pendurar; ') + \
        ({'brinco': ('furos O 2 mm (faca de aco: vazador tubular O 2 COM mola/extrator; plotter de faca arrastada: usar fixacao=cruz)' if fixacao == 'furo' else 'cruzes 3 x 3 mm (cruzeta ou 2 fios com encaixe; recomendada para plotter)'),
          'colar': '2 fendas laterais 6 mm a 40 graus descendo (sobrepasso 0,5 mm) + furo O 2 do pingente (vazador com mola)',
          'pulseira': '4 fendas laterais 6 mm a 40 graus (sobrepasso 0,5 mm): as 2 de cima DESCEM, as 2 de baixo SOBEM'}[tipo]) + '; peca unica sem dobra'
    pc.cotas_h = [(0, C, '%g' % C)]
    pc.cotas_v = [(0, A, '%g' % A)]
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
