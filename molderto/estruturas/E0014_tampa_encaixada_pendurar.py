# -*- coding: utf-8 -*-
"""E0014 - Caixa de tampa encaixada com aba de pendurar (cabide euro / hang tab). Cartao.
Tampa do topo sai da Frente (passa por baixo da aba); fundo encaixado sai do Verso. A aba de pendurar e o Verso
prolongado, dobrado 180 graus sobre si mesmo (camada dupla colada) com furo euro nas 2 camadas.
Uso: python E0014_tampa_encaixada_pendurar.py C L A [t] [--var furo=euro|redondo] [--var visor=nao|retangular|redondo]"""
from shapely.geometry import Polygon, Point, LineString, box as sbox
from shapely.ops import unary_union
from molderto import Structure, Piece, R, rect, rrect, cli
from molderto_pecas import corpo_tubo, fecho_tampa, visor as add_visor

CODE, SLUG = 'E0014', 'tampa_encaixada_pendurar'
SIZES = [(50, 20, 80), (70, 30, 120), (100, 40, 160)]


def furo_shape(cx, cy, tipo, W):
    if tipo == 'redondo':
        g = Point(cx, cy).buffer(4.0, 24)
    else:   # euro (sombrero): fenda 30 x 6 com bossa central Ø 12 em cima
        w = min(30.0, W - 16)
        g = unary_union([sbox(cx - w / 2 + 3, cy - 3, cx + w / 2 - 3, cy + 3), Point(cx - w / 2 + 3, cy).buffer(3, 16),
                         Point(cx + w / 2 - 3, cy).buffer(3, 16), Point(cx, cy + 3).buffer(6, 24)]).buffer(0.6).buffer(-0.6)
    return [(R(x), R(y)) for x, y in g.exterior.coords[:-1]]


def build(C, L, A, t=0.4, furo='euro', visor='nao', trava='sim'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert C >= 40 and L >= 15 and A >= 50, 'minimos: C 40, L 15, A 50 mm'
    Hh = R(A + 3 * t)
    Hd = R(max(28.0, min(40.0, 0.25 * A + 10)))          # altura da aba de pendurar
    st = Structure(CODE, SLUG, 'Caixa de tampa encaixada com aba de pendurar', 'Tuck end box with hang tab (euro hole)', 'Tampa encaixada',
                   'ECMA A20 com aba de pendurar (hang tab)', {'C': C, 'L': L, 'A': A}, t, 'Cartao duplex/triplex 300 a 350 g',
                   {'furo': furo, 'visor': visor, 'trava': trava},
                   ['Vincar todas as linhas azuis.',
                    'Aba de pendurar: passar cola no verso da 2a camada (tracejado verde, em U, longe do furo) e dobrar 180 graus para tras, sobre o prolongamento do Verso; os furos coincidem. Vincar bem essa dobra (cartao acima de 350 g: vinco duplo 0,8 mm).',
                    'Passar cola na aba de cola e fechar o corpo: a aba gruda por dentro da Lateral direita.',
                    'Fundo: abas de po, tampa do fundo (sai do Verso) e lingueta por dentro da Frente.',
                    'Colocar o produto. Topo: abas de po, tampa (sai da Frente, passa por baixo da aba de pendurar) e lingueta por dentro do Verso.'])
    pc = Piece('caixa', 'Caixa', 'Box')
    lv = {'V': 0.0, 'F': 0.0, 'LE': t, 'LD': t}
    tv = {'V': Hh, 'F': Hh, 'LE': R(Hh - t), 'LD': R(Hh - t)}
    xs, Wc, Wl, G = corpo_tubo(pc, C, L, t, lv, tv)
    tr = trava != 'nao'
    f = fecho_tampa(pc, xs, Wc, Wl, C, L, t, 'F', Hh, +1, '1', tr, ('Tampa', 'Lid'), (0, 0, 1))
    fecho_tampa(pc, xs, Wc, Wl, C, L, t, 'V', 0.0, -1, '2', tr, ('Fundo', 'Bottom'), (0, 0, -1))
    assert f['Tk'] + 4 <= A, 'altura pequena demais para a lingueta'
    # (09/12 revisao, igual E0099 aprovada) aba de po do topo da Lat. esq. encosta no Verso prolongado: canal >= 3 mm
    # (chanfro 45 graus a partir do ombro + vertical) - sem cunha de refugo estreita entre as duas facas
    ap = pc.panels['AP1LE']; a_ = xs[1]
    ys = max(y for x, y in ap.pts if abs(x - a_) < 1e-6)
    cut = Polygon([(a_ - 1, ys - 1), (a_ + 3, ys + 3), (a_ + 3, ys + 400), (a_ - 1, ys + 400)])
    novo = Polygon(ap.pts).difference(cut)
    novo = max(getattr(novo, 'geoms', [novo]), key=lambda g: g.area).simplify(0.01)
    old = ap.pts
    ap.pts = [(R(x), R(y)) for x, y in novo.exterior.coords[:-1]]
    for n in pc.no_art:
        if n['poly'] == old: n['poly'] = ap.pts
    CANAL = (a_, ys)
    # Verso prolongado (1a camada da aba) + 2a camada dobrada 180 graus
    pc.panels['V'].pts = rect(0, 0, Wc, Hh + Hd)
    pc.panels['V'].cover = rect(0, 0, Wc, Hh)
    yF = R(Hh + Hd)
    Hd2 = R(Hd - 2.0)                                    # (rodada 3) 2a camada termina 2 mm acima do topo: a lingueta da tampa passa livre
    pc.add('HD', 'Aba de pendurar (2a camada)', 'Hang tab (2nd layer)', 'reforco', rect(0, yF, Wc, yF + Hd2), 'V', [(0, yF), (Wc, yF)], 180)
    yc = R(min(Hh + Hd * 0.55, yF - 16.0))               # ponte >= 7 mm entre o furo e a dobra (aguenta o peso)
    h1 = furo_shape(Wc / 2, yc, furo, Wc)
    h2 = [(x, R(2 * yF - y)) for x, y in h1]             # espelho no vinco: os furos coincidem depois da dobra
    for h in (h1, h2):
        pc.extra_cuts.append({'pts': h, 'closed': True, 'nome': 'furo de pendurar'})
        pc.no_art.append({'poly': h, 'motivo': 'furo de pendurar', 'tipo': 'proibido'})
    gl = rect(3.0, R(yF + 3.0), R(Wc - 3.0), R(yF + Hd2 - 3.0))
    hb = Polygon(h2).buffer(3.0).bounds                   # cola em U: entalhe do furo ate a borda livre (cola nunca em volta do furo)
    gpoly = Polygon(gl).difference(sbox(hb[0], hb[1], hb[2], yF + Hd2 + 1))
    for gg in getattr(gpoly, 'geoms', [gpoly]):
        if gg.area < 20: continue
        gl = [(R(x), R(y)) for x, y in gg.exterior.coords[:-1]]
        pc.glue.append({'panel': 'HD', 'target': 'V', 'poly': gl, 'lado': 'verso',
                        'nota': 'cola no VERSO (sem impressao) da 2a camada, longe do furo; gruda no verso do prolongamento do Verso (as 2 faces sem impressao)'})
    if visor != 'nao': add_visor(pc, xs, 0.0, Hh, visor)
    for k in ('F', 'V', 'LE', 'LD'):
        pc.art.append({'panel': k, 'up3d': (0, 1, 0), 'principal': k == 'F',
                       'nota': 'Verso inclui a aba de pendurar (lado de tras)' if k == 'V' else ''})
    pc.art.append({'panel': 'HD', 'up3d': (0, 1, 0), 'nota': 'face da aba de pendurar vista pela FRENTE da caixa (acima da tampa): bom lugar para marca/preco'})
    pc.box = {'bbox': (0, Wc, 0, yF, -Wl, 0), 'bbox_cobertura': (0, Wc, 0, Hh, -Wl, 0), 'faces': ['x0', 'x1', 'y0', 'topo', 'z0', 'z1'], 'planos_extra': {'topo': (1, Hh)}}
    pc.checks += [('altura vinco a vinco (Verso/Frente) = A + 3t', Hh, A + 3 * t, 0.01),
                  ('aba de pendurar: 2 camadas, a 2a 2 mm mais curta', Hd - Hd2, 2.0, 0.01),
                  ('ponte entre o furo e a dobra >= 7 mm', min(7.0, yF - max(y for x, y in h1)), 7.0, 0.01),
                  ('canal >= 3 mm entre a aba de po (Lat. esq.) e o Verso prolongado (acima do chanfro de 45 graus)',
                   min(3.0, R(LineString([(CANAL[0], CANAL[1] + 6), (CANAL[0], yF)]).distance(Polygon(pc.panels['AP1LE'].pts)))), 3.0, 0.01),
                  ('furo das 2 camadas coincide (espelho no vinco)', Polygon(h1).symmetric_difference(Polygon([(x, 2 * yF - y) for x, y in h2])).area, 0.0, 0.01)]
    pc.cotas_h = [(-G, 0, '%g' % G), (0, xs[1], '%g' % Wc), (xs[1], xs[2], '%g' % Wl), (xs[2], xs[3], '%g' % Wc), (xs[3], xs[4], '%g' % (xs[4] - xs[3]))]
    pc.cotas_v = [(-f['Dl'] - f['Tk'], -f['Dl'], '%g' % f['Tk']), (-f['Dl'], 0, '%g' % f['Dl']), (0, Hh, '%g' % Hh), (Hh, yF, '%g' % Hd), (yF, yF + Hd2, '%g' % Hd2)]
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
