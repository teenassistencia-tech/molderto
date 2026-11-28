# -*- coding: utf-8 -*-
"""E0057 - Caixa para ovo de Pascoa com visor e berco: caixa de tampa encaixada reta (ECMA A20) com visor OVAL na frente
+ berco (calco sem cola) com furo que segura o ovo EM PE (furo redondo) ou DEITADO (furo oval). Cartao.
C x L x A = medida interna da caixa. Ovo em pe: C e L >= diametro do ovo + 8 mm; A >= altura do ovo + 10 mm (o berco e guia: o ovo afunda no furo ate ~o fundo).
Ovo deitado: C >= comprimento do ovo + 10; L e A >= diametro do ovo + 8.
Uso: python E0057_caixa_ovo_pascoa.py C L A [t] [--var posicao=em_pe|deitado] [--var visor=oval|redondo|nao] [--var trava=sim|nao]"""
import math
from molderto import Structure, Piece, R, rect, circle, fillet, cli
from molderto_pecas import corpo_tubo, fecho_tampa

CODE, SLUG = 'E0057', 'caixa_ovo_pascoa'
SIZES = [(110, 110, 160), (140, 140, 200)]   # P/M em pe (ovo 250 g / 500 g); G deitado (210x140x140) gerado a parte


def elipse(cx, cy, a, b, n=64):
    return [(R(cx + a * math.cos(2 * math.pi * k / n)), R(cy + b * math.sin(2 * math.pi * k / n))) for k in range(n)]


def build(C, L, A, t=0.5, posicao='em_pe', visor='oval', trava='sim'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert posicao in ('em_pe', 'deitado') and visor in ('oval', 'redondo', 'nao') and trava in ('sim', 'nao')
    assert not (trava == 'nao' and A >= 180), 'ovo grande (A >= 180, ~500 g): fundo encaixado precisa da trava (trava=sim)'
    assert C >= 70 and L >= 60 and A >= 80, 'minimos: C 70, L 60, A 80 mm'
    if posicao == 'em_pe':
        assert A >= 1.15 * min(C, L), 'ovo em pe: A >= 1,15 x min(C, L) (senao use posicao=deitado)'
    else:
        assert C >= 1.2 * L - 1e-6, 'ovo deitado: C >= 1,2 L'
    Hh = R(A + 3 * t)
    st = Structure(CODE, SLUG, 'Caixa para ovo de Páscoa com visor e berço', 'Easter egg box with window and insert', 'Alimentos',
                   'ECMA A20 (tampa encaixada reta) + visor oval + berco (calco) furado sem cola',
                   {'C': C, 'L': L, 'A': A}, t, 'Cartao triplex 350 a 400 g (t 0,5); ovo de 500 g ou mais: 400 g com trava=sim; chocolate: ovo sempre embalado no celofane/papel chumbo',
                   {'posicao': posicao, 'visor': visor, 'trava': trava},
                   ['Vincar todas as linhas azuis (caixa e berco).'] +
                   (['Visor: colar o acetato (janela + 8 mm de sobra em volta) por DENTRO da Frente antes de fechar o corpo.'] if visor != 'nao' else []) +
                   ['Passar cola na aba de cola e fechar o corpo: a aba gruda por dentro da Lateral direita.',
                    'Fundo: dobrar as duas abas de po para dentro, depois a tampa do fundo, e encaixar a lingueta por dentro da Frente.',
                    'Berco: dobrar as 4 pernas para baixo e descer o berco pela boca da caixa ate assentar no fundo (sem cola).',
                    'Colocar o ovo (ja embalado) no furo do berco: ' + ('em pe, com a ponta fina para cima.' if posicao == 'em_pe' else 'deitado, com o comprimento ao longo da Frente.'),
                    'Topo: abas de po, tampa e lingueta. Para fita/laco: passar por fora, em volta da caixa.'])
    # ---------- caixa ----------
    pc = Piece('caixa', 'Caixa', 'Box')
    lv = {'V': 0.0, 'F': 0.0, 'LE': t, 'LD': t}
    tv = {'V': Hh, 'F': Hh, 'LE': R(Hh - t), 'LD': R(Hh - t)}
    xs, Wc, Wl, G = corpo_tubo(pc, C, L, t, lv, tv)
    tr = trava != 'nao'
    f = fecho_tampa(pc, xs, Wc, Wl, C, L, t, 'V', Hh, +1, '1', tr, ('Tampa', 'Lid'), (0, 0, 1))
    fecho_tampa(pc, xs, Wc, Wl, C, L, t, 'V', 0.0, -1, '2', tr, ('Fundo', 'Bottom'), (0, 0, -1))
    Tk = f['Tk']
    # ---------- berco ----------
    # berco entra solto: folga 1,5 mm + pernas (t) + aba de cola na Lateral direita (t) / lingueta do fundo por dentro da Frente (t)
    Wx = R(C - 1.5 - 2 * t); Wy = R(L - 1.5 - 2 * t)
    # (banca r1 vinco/corte) berco = GUIA, nao pedestal: o ovo afunda no furo ate quase o fundo (antes a tampa esmagava a ponta 9 a 14 mm)
    Hb = 15.0
    if posicao == 'em_pe':
        d = R(0.65 * min(C, L))
        ha, hb = d / 2, d / 2
    else:
        ha, hb = R(0.325 * C), R(0.35 * L)               # oval: 0,65 C x 0,70 L
    D = min(C, L) - 8.0                                  # maior ovo que cabe (diametro)
    rmin = min(ha, hb)
    afunda = D / 2 - math.sqrt(max(0.0, (D / 2) ** 2 - rmin ** 2))
    Hb = R(max(10.0, min(15.0, afunda + 2.0)))           # (banca corte) regra geral Hb <= afundamento + 2 (caixas pequenas)
    base_ovo = max(0.0, Hb - afunda)                     # altura da base do ovo acima do fundo
    Hl = R(Hb - t / 2)
    # ---------- visor (frente), acima do berco e longe das 2 linguetas ----------
    xa, xb = xs[2], xs[3]
    hl = R(max(22.0, 0.14 * Hh))                         # faixa da logo embaixo do visor
    m = R(max(12.0, 0.12 * Wc))                          # moldura lateral
    y0v = R(max(hl + 3.0, Tk + 8.0, Hb + 3.0))           # visor comeca acima da faixa da logo, da lingueta do fundo e do berco
    y1v = R(Hh - max(Tk + 8.0, m))                       # e termina abaixo da lingueta da tampa (acetato nao engancha)
    cxv = (xa + xb) / 2
    if visor != 'nao':
        assert y1v - y0v >= 30.0, 'altura pequena para o visor (sobram %.0f mm): use visor=nao ou aumente A' % (y1v - y0v)
        av = R((xb - xa) / 2 - m); bv = R((y1v - y0v) / 2)
        if visor == 'redondo':
            av = bv = R(min(av, bv))
        elif posicao == 'em_pe':
            av = R(min(av, 0.78 * bv))                   # oval em pe (forma de ovo: mais alto que largo)
        else:
            bv = R(min(bv, 0.8 * av))                    # oval deitado
        cyv = R((y0v + y1v) / 2)
        vp = elipse(cxv, cyv, av, bv)
        pc.extra_cuts.append({'pts': vp, 'closed': True, 'nome': 'visor'})
        pc.no_art.append({'poly': vp, 'motivo': 'visor (abertura; acetato colado por dentro com 8 mm de sobra)', 'tipo': 'proibido'})
        pc.checks.append(('visor acima do berco e da lingueta do fundo', min(cyv - bv, y0v), y0v, 0.6))
        pc.checks.append(('visor abaixo da lingueta da tampa (folga >= 8 mm)', max(cyv + bv, Hh - Tk - 8.0), Hh - Tk - 8.0, 0.6))
    al = [(R(xa + 8.0), 3.0), (R(xb - 8.0), 3.0), (R(xb - 8.0), R(hl)), (R(xa + 8.0), R(hl))] if visor != 'nao' else None
    for k in ('F', 'V', 'LE', 'LD'):
        a = {'panel': k, 'up3d': (0, 1, 0), 'principal': k == 'F'}
        if k == 'F' and al: a['area_logo'] = al; a['nota'] = 'frente: logo na faixa de baixo; texto curto (nome/sabor) pode ir em volta do visor'
        pc.art.append(a)
    pc.box = {'bbox': (0, Wc, 0, Hh, -Wl, 0), 'faces': ['x0', 'x1', 'y0', 'y1', 'z0', 'z1']}
    pc.checks.append(('altura vinco a vinco (Verso/Frente) = A + 3t', Hh, A + 3 * t, 0.01))
    pc.cotas_h = [(-G, 0, '%g' % G), (0, xs[1], '%g' % Wc), (xs[1], xs[2], '%g' % Wl), (xs[2], xs[3], '%g' % Wc), (xs[3], xs[4], '%g' % (xs[4] - xs[3]))]
    pc.cotas_v = [(-f['Dl'] - f['Tk'], -f['Dl'], '%g' % f['Tk']), (-f['Dl'], 0, '%g' % f['Dl']), (0, Hh, '%g' % Hh), (Hh, Hh + f['Dl'], '%g' % f['Dl']), (Hh + f['Dl'], Hh + f['Dl'] + f['Tk'], '%g' % f['Tk'])]
    st.pieces.append(pc)
    # ---------- peca 2: berco ----------
    pb = Piece('berco', 'Berco', 'Insert')
    pb.add('P', 'Plataforma do berco', 'Insert platform', 'face', rect(0, 0, Wx, Wy))
    pb.add('PF', 'Perna frente', 'Front leg', 'leg', rect(0, -Hl, Wx, 0), 'P', [(1.0, 0), (R(Wx - 1.0), 0)], 90)
    pb.add('PV', 'Perna tras', 'Back leg', 'leg', rect(0, Wy, Wx, Wy + Hl), 'P', [(1.0, Wy), (R(Wx - 1.0), Wy)], 90)
    rc = R(t + 0.5)
    pb.add('PE', 'Perna esquerda', 'Left leg', 'leg', rect(-Hl, rc, 0, Wy - rc), 'P', [(0, R(rc + 1.0)), (0, R(Wy - rc - 1.0))], 90)
    pb.add('PD', 'Perna direita', 'Right leg', 'leg', rect(Wx, rc, Wx + Hl, Wy - rc), 'P', [(Wx, R(rc + 1.0)), (Wx, R(Wy - rc - 1.0))], 90)
    for k in ('PF', 'PV', 'PE', 'PD'):
        p = pb.panels[k]
        x0, y0, x1, y1 = p.poly.bounds
        pts = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
        idx = {'PF': {0: 2.0, 1: 2.0}, 'PV': {2: 2.0, 3: 2.0}, 'PE': {0: 2.0, 3: 2.0}, 'PD': {1: 2.0, 2: 2.0}}[k]
        p.cover = p.pts if k in ('PF', 'PV') else (rect(-Hl, 0, 0, Wy) if k == 'PE' else rect(Wx, 0, Wx + Hl, Wy))
        p.pts = fillet(pts, idx)
        pb.no_art.append({'poly': p.pts, 'motivo': 'perna (escondida dentro da caixa)', 'tipo': 'escondido_aceita_sangria'})
    hp = elipse(Wx / 2, Wy / 2, ha, hb)
    pb.extra_cuts.append({'pts': hp, 'closed': True, 'nome': 'furo do ovo'})
    pb.no_art.append({'poly': hp, 'motivo': 'furo do ovo', 'tipo': 'proibido'})
    from shapely.geometry import Polygon as _P
    ponte = _P(rect(0, 0, Wx, Wy)).exterior.distance(_P(hp))
    pb.so_cor.append('P')
    pb.box = {'bbox': (0, Wx, 0, Wy, -Hl, 0), 'faces': ['z1', 'x0', 'x1', 'y0', 'y1']}
    pb.checks += [('berco = C - 1,5 - 2t (pernas + aba de cola)', Wx, C - 1.5 - 2 * t, 0.01), ('berco = L - 1,5 - 2t (pernas + lingueta do fundo)', Wy, L - 1.5 - 2 * t, 0.01),
                  ('perna = altura do berco - t/2', Hl, Hb - t / 2, 0.01),
                  ('ponte furo-vinco >= 10 mm', min(ponte, 10.0), 10.0, 0.01),
                  ('berco abaixo do visor', min(Hb, y0v), Hb, 0.01),
                  ('ovo maior (diam. min(C,L) - 8) apoia a <= 2 mm do fundo: altura util = A - 10', min(base_ovo, 2.0), base_ovo, 0.01)]
    pb.cotas_h = [(-Hl, 0, '%g' % Hl), (0, Wx, '%g' % Wx), (Wx, Wx + Hl, '%g' % Hl)]
    pb.cotas_v = [(-Hl, 0, '%g' % Hl), (0, Wy, '%g' % Wy), (Wy, Wy + Hl, '%g' % Hl)]
    st.pieces.append(pb)
    return st


if __name__ == '__main__':
    import sys
    if len(sys.argv) == 1:
        ok = cli(build, None, (CODE, SLUG), SIZES)
        sys.argv += ['210', '140', '140', '--var', 'posicao=deitado']
        ok = cli(build, None, (CODE, SLUG), SIZES) and ok
    else:
        ok = cli(build, None, (CODE, SLUG), SIZES)
    sys.exit(0 if ok else 1)
