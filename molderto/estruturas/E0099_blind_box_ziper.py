# -*- coding: utf-8 -*-
"""E0099 - Caixa blind box com fita de rasgar (ziper) - caixa surpresa colecionavel.
Corpo de 4 paineis colado (como E0002/E0017) + FITA DE RASGAR horizontal em volta do corpo (2 linhas de picote paralelas,
faixa de 5 mm) perto do topo. A fita comeca numa LINGUETA DE PUXAR na borda livre da Lateral direita (12 mm de corte continuo
nas 2 linhas; a aba de cola por baixo fica SEM cola nessa faixa), corre Lateral direita -> Frente -> Lateral esquerda -> Verso
e sai pela aba de cola (picote continua nela). Rasgada a fita, o topo (tampa) sai inteiro e a caixa vira um potinho aberto.
Nos 4 cantos (e no vinco da aba de cola) um corte do picote fica CENTRADO no vinco e o vinco e interrompido na faixa da fita.
fecho=colado (padrao, lacrado, ECMA A40 nas 2 pontas: so abre rasgando) | encaixado (ECMA A20 reta, tampa encaixada nas 2 pontas).
ziper=auto|mm = distancia do vinco do topo da Frente ao CENTRO da fita (auto = max(14; 0,25 A); 12 a 0,6 A).
pendurar=nao|euro|redondo (09/12): ABA DE PENDURAR (como E0014) = Verso prolongado + 2a camada dobrada 180 graus e colada em U,
furo euro/redondo nas 2 camadas. A tampa do topo passa a sair da FRENTE (lingueta por dentro do Verso). Com fecho=colado o topo vira
tampa encaixada COM COLA na lingueta (lacre: so abre pela fita); o fundo continua ECMA A40 colado. A aba de pendurar sai junto com o topo
quando a fita e rasgada.
C x L x A = medidas internas. Cartao 300-350 g.
Uso: python E0099_blind_box_ziper.py C L A [t] [--var fecho=colado|encaixado] [--var ziper=auto|mm] [--var pendurar=nao|euro|redondo]"""
import math
from shapely.geometry import Polygon as _P, LineString as _L, box as _box
from molderto import Structure, Piece, R, rect, cli
from molderto_pecas import corpo_tubo, fecho_tampa
import importlib
_e17 = importlib.import_module('E0017_caixa_abas_coladas')
_e14 = importlib.import_module('E0014_tampa_encaixada_pendurar')

CODE, SLUG = 'E0099', 'blind_box_ziper'
SIZES = [(50, 50, 70), (60, 40, 90), (80, 60, 120)]
W_FITA = 5.0          # largura da fita (entre as 2 linhas de picote)
L_PUX = 12.0          # lingueta de puxar: 12 mm a partir da borda livre (micro-ponte MP na borda + corte continuo)
MP = 0.5              # (banca corte r1) micro-ponte na borda: a lingueta nao levanta na dobradeira-coladeira
PIC = (3.0, 1.0)      # picote corte / ponte (mesmo padrao aprovado na E0048)
RES_COLA = 3.0        # sem cola 3 mm alem de cada linha


def _picote(pts, nome, forca=(), ponta_ini=1.5, ponta_fim=1.5, c=PIC[0], p=PIC[1]):
    """Picote sobre polilinha: tracos de comprimento igual; traco FORCADO centrado nos vertices 'forca' (cruza o vinco do canto);
    ponte ponta_ini / ponta_fim nas pontas do caminho."""
    segs = list(zip(pts[:-1], pts[1:]))
    Ls = [math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in segs]
    cum = [0.0]
    for l in Ls: cum.append(cum[-1] + l)
    tot = cum[-1]
    def at(d):
        for i in range(len(segs)):
            if d <= cum[i + 1] + 1e-9:
                a, b = segs[i]; f = (d - cum[i]) / Ls[i]
                return (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)
        return pts[-1]
    def corte(d0, d1):
        pl = [at(d0)] + [segs[i][1] for i in range(len(segs)) if d0 < cum[i + 1] < d1 - 1e-9] + [at(d1)]
        return {'pts': [(R(x), R(y)) for x, y in pl], 'closed': False, 'nome': 'picote ' + nome}
    occ = [(0.0, 0.0, ponta_ini)]
    for i in forca:
        occ.append((cum[i] - c / 2, cum[i] + c / 2, p))
    occ.append((tot, tot, ponta_fim))
    occ.sort()
    out = [corte(a, b) for a, b, _ in occ if b - a > 0.5]
    for (a0, a1, pa), (b0, b1, pb) in zip(occ[:-1], occ[1:]):
        ba = pa if a1 - a0 < 1e-9 else p
        bb = pb if b1 - b0 < 1e-9 else p
        disp = b0 - a1 - ba - bb
        if disp < 0.6 * c: continue
        n = max(1, int(round((disp + p) / (c + p))))
        cc = (disp - (n - 1) * p) / n
        d = a1 + ba
        for k in range(n):
            out.append(corte(d, d + cc)); d += cc + p
    return out


def build(C, L, A, t=0.4, fecho='colado', ziper='auto', pendurar='nao'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert fecho in ('colado', 'encaixado'), 'fecho = colado | encaixado'
    assert pendurar in ('nao', 'euro', 'redondo'), 'pendurar = nao | euro | redondo'
    pend = pendurar != 'nao'
    if pend:
        assert C >= 40, 'aba de pendurar: C minimo 40 mm (furo euro + 8 mm de cada lado)'
    assert C >= 35 and L >= 25 and A >= 50, 'minimos: C 35, L 25, A 50 mm'
    assert C <= 200 and L <= 150 and A <= 250, 'maximos (blind box / caixa surpresa): C 200, L 150, A 250 mm'
    st = Structure(CODE, SLUG, 'Caixa blind box com fita de rasgar (zíper)', 'Blind box with tear strip (zipper)', 'Caixa surpresa',
                   'blind box: corpo colado de 4 paineis (ECMA A40 seal end ou A20 tampa encaixada) + fita de rasgar (tear strip) horizontal com lingueta de puxar. '
                   'FACA: picote 3x1 mm (corte 2,8-3,3 / ponte 1,0), regua cortada por painel, traco centrado em cada vinco cruzado; borracha macia continua entre as 2 linhas (inclusive sob a lingueta); '
                   'fibra do cartao na horizontal (sentido do rasgo). ARTE: a fita (5 mm) e destruida ao abrir: cor pode atravessar a fita e a emenda, texto/logo nao; imprimir PUXE + seta na lingueta',
                   {'C': C, 'L': L, 'A': A}, t, 'Cartao duplex/triplex 300 a 350 g (fibra da fita no sentido do rasgo = horizontal)',
                   {'fecho': fecho, 'ziper': ziper, 'pendurar': pendurar}, [])
    pc = Piece('caixa', 'Caixa', 'Box')
    if fecho == 'colado' and pend:
        Hh = R(A + 4 * t)        # fundo ECMA A40 (Lateral a partir de 2t) + topo tampa encaixada (Lateral ate Hh - t): Lateral = A + t
        lv = {'V': t, 'F': 0.0, 'LE': 2 * t, 'LD': 2 * t}
        tv = {'V': Hh, 'F': Hh, 'LE': R(Hh - t), 'LD': R(Hh - t)}
    elif fecho == 'colado':
        Hh = R(A + 5 * t)
        lv = {'V': t, 'F': 0.0, 'LE': 2 * t, 'LD': 2 * t}
        tv = {'V': R(Hh - t), 'F': Hh, 'LE': R(Hh - 2 * t), 'LD': R(Hh - 2 * t)}
    else:
        Hh = R(A + 3 * t)
        lv = {'V': 0.0, 'F': 0.0, 'LE': t, 'LD': t}
        tv = {'V': Hh, 'F': Hh, 'LE': R(Hh - t), 'LD': R(Hh - t)}
    xs, Wc, Wl, G = corpo_tubo(pc, C, L, t, lv, tv)
    if pend:
        # topo: tampa sai da FRENTE (passa por baixo da aba de pendurar), lingueta por dentro do Verso
        f = fecho_tampa(pc, xs, Wc, Wl, C, L, t, 'F', Hh, +1, '1', True, ('Tampa', 'Lid'), (0, 0, 1))
        if fecho == 'colado':
            _e17._fecho(pc, xs, Wc, Wl, t, 0.0, -1, '2', (0, 0, -1))
            lg = pc.panels['LG1']
            lx0, lx1 = min(x for x, y in lg.pts), max(x for x, y in lg.pts)
            ly0, ly1 = min(y for x, y in lg.pts), max(y for x, y in lg.pts)
            gl = rect(R(lx0 + 4.0), R(ly0 + 2.0), R(lx1 - 4.0), R(ly1 - 3.0))
            pc.glue.append({'panel': 'LG1', 'target': 'V', 'poly': gl, 'lado': 'frente',
                            'nota': 'LACRE: cola (PVA/hot-melt) no lado impresso da lingueta do topo, sem verniz; gruda por dentro do Verso ao fechar (so abre pela fita)'})
            pc.no_art.append({'poly': gl, 'motivo': 'cola do lacre', 'tipo': 'proibido'})
        else:
            fecho_tampa(pc, xs, Wc, Wl, C, L, t, 'V', 0.0, -1, '2', True, ('Fundo', 'Bottom'), (0, 0, -1))
        aba = f['Dl'] + f['Tk']
        assert f['Tk'] + 4 <= A, 'altura pequena demais para a lingueta'
        # (banca corte r1) aba de po da Lateral esquerda encosta no Verso prolongado: canal >= 3 mm (45 graus a partir do ombro)
        ap = pc.panels['AP1LE']; a_ = xs[1]
        ys = max(y for x, y in ap.pts if abs(x - a_) < 1e-6)
        cut = _P([(a_ - 1, ys - 1), (a_ + 3, ys + 3), (a_ + 3, ys + 400), (a_ - 1, ys + 400)])
        novo = _P(ap.pts).difference(cut)
        novo = max(getattr(novo, 'geoms', [novo]), key=lambda g: g.area).simplify(0.01)
        old = ap.pts
        ap.pts = [(R(x), R(y)) for x, y in novo.exterior.coords[:-1]]
        for n in pc.no_art:
            if n['poly'] == old: n['poly'] = ap.pts
        CANAL_V = (a_, ys)
        # aba de pendurar (igual E0014): Verso prolongado + 2a camada 180 graus colada em U, furo nas 2 camadas
        Hd = R(max(28.0, min(40.0, 0.25 * A + 10)))
        pc.panels['V'].pts = rect(0, lv['V'], Wc, Hh + Hd)
        pc.panels['V'].cover = rect(0, lv['V'], Wc, Hh)
        yF = R(Hh + Hd)
        Hd2 = R(Hd - 2.0)
        pc.add('HD', 'Aba de pendurar (2a camada)', 'Hang tab (2nd layer)', 'reforco', rect(0, yF, Wc, yF + Hd2), 'V', [(0, yF), (Wc, yF)], 180)
        yc = R(min(Hh + Hd * 0.55, yF - 16.0))
        h1 = _e14.furo_shape(Wc / 2, yc, pendurar, Wc)
        h2 = [(x, R(2 * yF - y)) for x, y in h1]
        for h in (h1, h2):
            pc.extra_cuts.insert(0, {'pts': h, 'closed': True, 'nome': 'furo de pendurar'})
            pc.no_art.append({'poly': h, 'motivo': 'furo de pendurar', 'tipo': 'proibido'})
        glh = rect(3.0, R(yF + 3.0), R(Wc - 3.0), R(yF + Hd2 - 3.0))
        # (banca arte r2) moldura fechada quando cabe (barra rente a borda livre >= 3 mm do furo); senao vira U
        gpoly = _P(glh).difference(_P(h2).buffer(3.0, 24)).buffer(-1.25).buffer(1.25)
        # (banca arte r2) moldura com buraco -> 2 metades sem buraco (esquerda/direita do furo), sem perder o recorte no JSON/SVG
        xm = Wc / 2
        pedacos = []
        for gg in getattr(gpoly, 'geoms', [gpoly]):
            if len(gg.interiors):
                for bx in (_box(-1, yF - 1, xm, yF + Hd2 + 1), _box(xm, yF - 1, Wc + 1, yF + Hd2 + 1)):
                    q = gg.intersection(bx)
                    pedacos += list(getattr(q, 'geoms', [q]))
            else:
                pedacos.append(gg)
        hz = _P(h2).buffer(2.9, 24)
        n_hd = 0
        for gg in pedacos:
            if gg.geom_type != 'Polygon' or gg.area < 20: continue
            assert not gg.interiors and gg.intersection(hz).area < 0.01, 'cola da 2a camada encosta no furo'
            n_hd += 1
            pc.glue.append({'panel': 'HD', 'target': 'V', 'poly': [(R(x), R(y)) for x, y in gg.exterior.coords[:-1]], 'lado': 'verso',
                            'nota': 'cola no VERSO (sem impressao) da 2a camada, em volta do furo (>= 3 mm dele); gruda no verso do prolongamento do Verso'})
    elif fecho == 'colado':
        f = _e17._fecho(pc, xs, Wc, Wl, t, Hh, +1, '1', (0, 0, 1))
        _e17._fecho(pc, xs, Wc, Wl, t, 0.0, -1, '2', (0, 0, -1))
        aba = f['Lo']
    else:
        f = fecho_tampa(pc, xs, Wc, Wl, C, L, t, 'V', Hh, +1, '1', True, ('Tampa', 'Lid'), (0, 0, 1))
        fecho_tampa(pc, xs, Wc, Wl, C, L, t, 'V', 0.0, -1, '2', True, ('Fundo', 'Bottom'), (0, 0, -1))
        aba = f['Dl'] + f['Tk']
    # ---- fita de rasgar
    dz = R(max(14.0, 0.25 * A)) if ziper == 'auto' else R(float(ziper))
    if pend:
        # (banca vinco r1) a lingueta do topo (e a cola do lacre) para >= 3 mm antes da linha de cima da fita
        dmin = R(f['Tk'] + 3.0 + W_FITA / 2)
        if ziper == 'auto': dz = max(dz, dmin)
        assert dz >= dmin, 'com aba de pendurar a fita precisa ficar a >= %g mm do topo (lingueta %g + 3 + meia fita)' % (dmin, f['Tk'])
    assert 12.0 <= dz <= 0.6 * A, 'ziper: distancia do topo ao centro da fita entre 12 mm e 0,6 A'
    yz = R(Hh - dz)                         # centro da fita (referencia: vinco do topo da Frente)
    y_lo, y_hi = R(yz - W_FITA / 2), R(yz + W_FITA / 2)
    ytop_lat = min(tv['LE'], tv['LD'], tv['V'])
    assert y_hi + 8.0 <= ytop_lat, 'fita perto demais do topo (minimo 8 mm ate o vinco das abas)'
    assert y_lo - 25.0 >= max(lv.values()), 'fita baixa demais (parte de baixo da caixa < 25 mm)'
    xe = xs[4]                              # borda livre da Lateral direita
    cola = pc.panels['COLA']
    ycs = [y for x, y in cola.pts]
    assert min(ycs) + 6 < y_lo and y_hi < max(ycs) - 6, 'fita fora da parte reta da aba de cola'
    # vincos cruzados: eixo fica so ABAIXO da fita; trecho da fita = ponte (sem vinco); acima = vinco extra
    # (banca vinco r1) vinco para a 1,0 mm de cada linha de picote + vinco curto de 3 mm DENTRO da fita (2 lacunas de 2 mm por canto)
    a1, a2, a3, a4 = R(y_lo - 1.0), R(y_lo + 1.0), R(y_hi - 1.0), R(y_hi + 1.0)
    for pid in ('LE', 'F', 'LD', 'COLA'):
        p = pc.panels[pid]
        (xa_, ya_), (xb_, yb_) = p.axis
        y0, y1 = min(ya_, yb_), max(ya_, yb_)
        p.axis = [(xa_, y0), (xa_, a1)]
        pc.vincos_extra.append({'id': 'PZB_' + pid, 'pts': [(xa_, a1), (xa_, a2)], 'ponte': True, 'nota': 'linha de baixo da fita: vinco interrompido 1 mm de cada lado (traco do picote cruza o canto)'})
        pc.vincos_extra.append({'id': 'VZF_' + pid, 'pts': [(xa_, a2), (xa_, a3)], 'nota': 'vinco curto dentro da fita (guia a dobra da fita no canto)'})
        pc.vincos_extra.append({'id': 'PZT_' + pid, 'pts': [(xa_, a3), (xa_, a4)], 'ponte': True, 'nota': 'linha de cima da fita: vinco interrompido 1 mm de cada lado'})
        pc.vincos_extra.append({'id': 'VZ_' + pid, 'pts': [(xa_, a4), (xa_, y1)], 'nota': 'vinco do canto acima da fita'})
    for y, nm in ((y_lo, 'linha de baixo'), (y_hi, 'linha de cima')):
        # lingueta de puxar: corte continuo L_PUX a partir da borda livre da Lateral direita
        pc.extra_cuts.append({'pts': [(R(xe - MP), y), (R(xe - L_PUX), y)], 'closed': False, 'nome': 'lingueta de puxar da fita (' + nm + '): micro-ponte 0,5 na borda + 11,5 de corte'})
        caminho = [(R(xe - L_PUX), y), (xs[3], y), (xs[2], y), (xs[1], y), (0.0, y), (R(-G), y)]
        pc.extra_cuts += _picote(caminho, 'fita de rasgar (' + nm + ')', forca=(1, 2, 3, 4), ponta_ini=1.0, ponta_fim=1.0)
    # (banca r2) sem orelha e sem entalhe: a unha entra pelo canto rompendo a micro-ponte; arte imprime PUXE + seta (aviso_obrigatorio)
    # ---- cola: sem cola na faixa da fita + 3 mm de cada lado
    g0 = [g for g in pc.glue if g['panel'] == 'COLA'][0]
    faixa_res = _box(-G - 5, y_lo - RES_COLA, 5, y_hi + RES_COLA)
    gp = _P(g0['poly']).difference(faixa_res)
    parts = [q for q in getattr(gp, 'geoms', [gp]) if q.area > 20]
    pc.glue.remove(g0); pc.no_art = [n for n in pc.no_art if n['poly'] != g0['poly']]
    for q in parts:
        pq = [(R(x), R(y)) for x, y in q.exterior.coords[:-1]]
        pc.glue.append(dict(g0, poly=pq, nota=g0['nota'] + '; SEM cola na faixa da fita de rasgar + 3 mm (a lingueta levanta e a fita sai limpa)'))
        pc.no_art.append({'poly': pq, 'motivo': 'cola', 'tipo': 'proibido'})
    assert len(parts) == 2, 'aba de cola precisa ficar com cola acima e abaixo da fita'
    # ---- arte
    bx0, bx1 = R(-G), R(xe)
    pc.no_art.append({'poly': rect(bx0, y_lo - 2.5, bx1, y_hi + 2.5), 'motivo': 'fita de rasgar (texto/logo nao atravessa: rasga junto)', 'tipo': 'evitar_texto'})
    pc.no_art.append({'poly': rect(R(xe - L_PUX), y_lo, bx1, y_hi), 'motivo': 'lingueta de puxar: IMPRIMIR "PUXE" + seta apontando para a Frente (cor lisa, contraste)',
                      'tipo': 'aviso_obrigatorio', 'texto': 'PUXE', 'altura_max_texto_mm': 3, 'seta': [-1, 0], 'para_cima': [0, 1]})
    yb_area = max(lv.values())
    util = lambda y0_, y1_: R(max(0.0, (y1_ - 3.0) - (y0_ + 2.5 + 3.0)))   # altura util da faixa de cima (faixa evitar 2,5 + seguranca 3; margem 3 do topo)
    for k in ('V', 'LE', 'LD'):
        x0_, x1_ = min(x for x, y in pc.panels[k].pts), max(x for x, y in pc.panels[k].pts)
        pc.art.append({'panel': k, 'up3d': (0, 1, 0), 'visivel': rect(x0_, 0, x1_, y_lo), 'sai_ao_abrir': False,
                       'nota': 'parte de baixo (fica no potinho)' + ('; lote, validade, fabricante e selos legais aqui ou no fundo' if k == 'V' else '')})
        pc.art.append({'panel': k, 'up3d': (0, 1, 0), 'visivel': rect(x0_, y_hi, x1_, Hh), 'sai_ao_abrir': True, 'altura_util_mm': util(y_hi, tv[k]),
                       'nota': 'faixa de cima (acima da fita): nome da serie/colecao pode dar a volta; SAI com a tampa ao abrir (sem codigo de barras, lote, validade ou selos)'})
    for a_ in pc.art:   # (banca arte r1) topo sai ao abrir; fundo fica (lote e dados legais no fundo)
        if a_['panel'] in ('AE1', 'T1'):
            a_['sai_ao_abrir'] = True; a_['nota'] = 'face do topo: SAI com a tampa ao abrir (nome da serie/colecao; sem lote, validade ou selos)'
        elif a_['panel'] in ('AE2', 'T2'):
            a_['sai_ao_abrir'] = False; a_['nota'] = 'face do fundo (lida tombando a caixa para tras): lote, validade, fabricante, selos legais/idade'
    if pend:
        pc.art.append({'panel': 'V', 'up3d': (0, 1, 0), 'visivel': rect(0, Hh, Wc, yF), 'sai_ao_abrir': True,
                       'nota': 'aba de pendurar, lado de TRAS (1a camada): SAI com o topo ao abrir'})
        pc.art.append({'panel': 'HD', 'up3d': (0, 1, 0), 'sai_ao_abrir': True,
                       'nota': 'aba de pendurar vista pela FRENTE (acima da tampa): nome da serie/marca/preco; SAI com o topo ao abrir'})
    alogo = rect(xs[2] + 6, yb_area + 6, xs[3] - 6, y_lo - 6)
    pc.art.append({'panel': 'F', 'up3d': (0, 1, 0), 'principal': True, 'area_logo': alogo, 'visivel': rect(xs[2], 0, xs[3], y_lo), 'sai_ao_abrir': False,
                   'nota': 'FRENTE (abaixo da fita): logo/personagem principal; fica no potinho depois de aberta'})
    pc.art.append({'panel': 'F', 'up3d': (0, 1, 0), 'visivel': rect(xs[2], y_hi, xs[3], Hh), 'sai_ao_abrir': True, 'altura_util_mm': util(y_hi, Hh),
                   'nota': 'faixa de cima da Frente (acima da fita): nome da serie/colecao (altura util %g mm: so nome curto se < 10); SAI com a tampa' % util(y_hi, Hh)})
    if pend:
        pc.checks += [('cola da 2a camada: nenhuma area encosta no furo + 3 mm (pecas sem buraco)', min(1, sum(1 for g in pc.glue if g['panel'] == 'HD' and _P(g['poly']).intersection(_P(h2).buffer(2.9, 24)).area < 0.01 and len(g['poly']) > 2)), 1, 0),
                      ('fita: linha de cima >= 3 mm alem da ponta da lingueta do topo', min(3.0, R(Hh - y_hi - f['Tk'])), 3.0, 0.01),
                      ('canal >= 3 mm entre a aba de po (Lat. esq.) e o Verso prolongado (acima do chanfro de 45 graus)',
                       min(3.0, R(_L([(CANAL_V[0], CANAL_V[1] + 6), (CANAL_V[0], yF)]).distance(_P(pc.panels['AP1LE'].pts)))), 3.0, 0.01)]
        pc.box = {'bbox': (0, Wc, 0, yF, -Wl, 0), 'bbox_cobertura': (0, Wc, 0, Hh, -Wl, 0), 'faces': ['x0', 'x1', 'y0', 'topo', 'z0', 'z1'], 'planos_extra': {'topo': (1, Hh)}}
        pc.checks += [('aba de pendurar: 2 camadas, a 2a 2 mm mais curta', R(Hd - Hd2), 2.0, 0.01),
                      ('ponte entre o furo e a dobra >= 7 mm', min(7.0, R(yF - max(y for x, y in h1))), 7.0, 0.01),
                      ('furo das 2 camadas coincide (espelho no vinco)', _P(h1).symmetric_difference(_P([(x, 2 * yF - y) for x, y in h2])).area, 0.0, 0.01),
                      ('Lateral vinco a vinco = A + t', R(tv['LE'] - lv['LE']), R(A + t), 0.01)]
    else:
        pc.box = {'bbox': (0, Wc, 0, Hh, -Wl, 0), 'faces': ['x0', 'x1', 'y0', 'y1', 'z0', 'z1']}
    pc.checks += [('fita: largura entre as linhas = 5 mm', R(y_hi - y_lo), W_FITA, 0.01),
                  ('fita: centro a dz do vinco do topo da Frente', R(Hh - yz), dz, 0.01),
                  ('lingueta de puxar = 0,5 de micro-ponte na borda + 11,5 de corte continuo', R(L_PUX - MP), 11.5, 0.01),
                  ('aba de cola: 2 areas de cola (acima e abaixo da fita)', len(parts), 2, 0)]
    if fecho == 'colado' and pend:
        pc.checks.append(('altura vinco a vinco da Frente = A + 4t (fundo A40 + topo encaixado)', Hh, A + 4 * t, 0.01))
    elif fecho == 'colado':
        pc.checks.append(('altura vinco a vinco da Frente = A + 5t', Hh, A + 5 * t, 0.01))
    else:
        pc.checks.append(('altura vinco a vinco (Verso/Frente) = A + 3t', Hh, A + 3 * t, 0.01))
    pc.cotas_h = [(-G, 0, '%g' % G), (0, xs[1], '%g' % Wc), (xs[1], xs[2], '%g' % Wl), (xs[2], xs[3], '%g' % Wc), (xs[3], xs[4], '%g' % R(xs[4] - xs[3]))]
    pc.cotas_v = [(0, y_lo, '%g' % y_lo), (y_lo, y_hi, 'fita %g' % W_FITA), (y_hi, Hh, '%g' % R(Hh - y_hi))]
    pc.cotas_v += [(Hh, yF, 'aba pendurar %g' % Hd), (yF, R(yF + Hd2), '%g' % Hd2)] if pend else [(Hh, Hh + aba, '%g' % R(aba))]
    if fecho == 'colado':
        mont = ['Vincar todas as linhas azuis. NAO dobrar nem forcar a fita de rasgar (picote vermelho curto).',
                'Pre-dobrar os 4 cantos a 90 graus e voltar, apertando a faixa da fita com o polegar (nao vincar a fita com unha/espatula).',
                'Passar cola na aba de cola SO nas 2 areas verdes (a faixa da fita fica sem cola) e fechar o corpo: a aba gruda por dentro da Lateral direita.',
                'Fundo: dobrar as 2 abas de po, a aba interna (do Verso), passar cola na area verde e baixar a aba externa (da Frente). Segurar 30 s.',
                'Colocar o brinde/figura (de preferencia dentro de saquinho), fechar o topo do mesmo jeito: caixa lacrada.',
                'Para abrir: com a unha no canto da Lateral direita, romper a micro-ponte e levantar a lingueta "PUXE" e puxar a fita em volta da caixa; a tampa sai inteira.']
    else:
        mont = ['Vincar todas as linhas azuis. NAO dobrar nem forcar a fita de rasgar (picote vermelho curto).',
                'Pre-dobrar os 4 cantos a 90 graus e voltar, apertando a faixa da fita com o polegar (nao vincar a fita com unha/espatula).',
                'Passar cola na aba de cola SO nas 2 areas verdes (a faixa da fita fica sem cola) e fechar o corpo: a aba gruda por dentro da Lateral direita.',
                'Fundo: abas de po, fundo e lingueta por dentro da Frente. Colocar o brinde. Topo: abas de po, tampa e lingueta.',
                'Lacre recomendado: selo adesivo sobre a tampa (a tampa encaixada abre sem rasgar a fita).',
                'Para abrir: com a unha no canto da Lateral direita, romper a micro-ponte e levantar a lingueta "PUXE" e puxar a fita em volta da caixa; o topo sai inteiro.']
    if pend:
        mont.insert(1, 'Aba de pendurar: passar cola no verso da 2a camada (verde, longe do furo) e dobrar 180 graus para o lado SEM impressao (verso com verso) sobre o prolongamento do Verso; os furos coincidem. Cartao de 350 g ou mais: vinco duplo 0,8 mm nessa dobra.')
        k = [i for i, m in enumerate(mont) if m.startswith('Colocar o brinde') or m.startswith('Fundo: abas de po')][0]
        if fecho == 'colado':
            mont[k] = ('Colocar o brinde/figura (de preferencia dentro de saquinho). Topo: dobrar as abas de po, passar cola na area verde da lingueta '
                       '(lado impresso) e fechar a tampa (sai da Frente, passa por baixo da aba de pendurar) com a lingueta por dentro do Verso. Apertar 30 s: caixa lacrada.')
        else:
            mont[k] = ('Fundo: abas de po, fundo (sai do Verso) e lingueta por dentro da Frente. Colocar o brinde. '
                       'Topo: abas de po, tampa (sai da Frente, passa por baixo da aba de pendurar) e lingueta por dentro do Verso.')
    st.montagem = mont
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
