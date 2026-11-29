# -*- coding: utf-8 -*-
"""E0080 - Porta-garrafas / porta-latas com alca central (basket carrier) para 4 ou 6 long necks, latas ou garrafinhas.
3 tipos de peca: (1) bandeja de 4 cantos colados (ECMA B) com paredes baixas; (2) ALCA CENTRAL de parede dupla
(2 laminas unidas por vinco duplo no topo, coladas entre si, furo de mao nas 2 laminas, abas coladas por dentro das
paredes esquerda/direita da bandeja); (3) divisorias transversais encaixadas na alca por fendas (sem cola).
C x L x A = medida interna da bandeja (A = altura das paredes). alca = altura do vinco de cima da alca acima do fundo.
Micro-ondulado onda E (t 1,5) recomendado; cartao 400 g (t 0,6) so para 4 unidades leves.
Uso: python E0080_porta_garrafas_alca.py C L A [t] [--var n=auto|6|4] [--var alca=auto|mm]"""
from shapely.geometry import Polygon, box as sbox
from molderto import Structure, Piece, R, rect, rrect, fillet, cli
from molderto_pecas import bandeja, cola_recuada

CODE, SLUG = 'E0080', 'porta_garrafas_alca'
SIZES = [(128, 128, 90), (192, 128, 90), (210, 140, 70)]   # 4 long neck, 6 long neck, 6 latas 350 ml


def _fenda(xc, y_borda, prof, w, sentido):
    """fenda aberta numa borda: largura w, fundo redondo (R w/2), boca com chanfro 1 mm (entrada facil). sentido +1 sobe, -1 desce."""
    import math
    pts = [(xc - w / 2 - 2.0, y_borda), (xc - w / 2, y_borda + sentido * 2.5)]   # (banca corte) chanfro de boca 2 mm
    yb = y_borda + sentido * (prof - w / 2)
    for k in range(9):
        a = math.pi - math.pi * k / 8
        pts.append((xc + w / 2 * math.cos(a), yb + sentido * w / 2 * math.sin(a)))
    pts += [(xc + w / 2, y_borda + sentido * 2.5), (xc + w / 2 + 2.0, y_borda), (xc + w / 2 + 2.0, y_borda - sentido * 1), (xc - w / 2 - 2.0, y_borda - sentido * 1)]
    return Polygon(pts).buffer(0)


def _sub(pts, cuts):
    g = Polygon(pts)
    for c in cuts: g = g.difference(c)
    g = g.buffer(0)
    assert g.geom_type == 'Polygon'
    return [(R(x), R(y)) for x, y in g.exterior.coords[:-1]]


def build(C, L, A, t=1.5, n='auto', alca='auto'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    n = str(n)
    if n == 'auto': n = '6' if C >= 1.3 * L else '4'
    assert n in ('4', '6'), 'n = 4 ou 6 unidades'
    nc = 2 if n == '4' else 3                         # celulas ao longo de C (2 fileiras ao longo de L)
    assert 0.5 <= t <= 3.0
    if t < 1.0: assert n == '4', 'cartao (t < 1) so para 4 unidades; 6 unidades: micro-ondulado E (t 1,5)'
    assert 50 <= A <= 130, 'parede A entre 50 e 130 mm (~40% da altura da garrafa/lata)'
    # (banca vinco/corte r1) no MEIO das paredes E/D (sem aba de canto) o vao interno e C + 2t: alca vinco a vinco = C - 1 (aba t + 0,5 de folga por lado)
    cwC = (C - 1.0 - (nc - 1) * t) / nc                # celula ao longo de C entre os vincos das abas da alca
    cwL = (L - 2 * t) / 2.0                            # celula ao longo de L (alca de parede dupla = 2t no meio)
    import math as _m
    g_ = (min(20.0, L / 2 - 1.5, A + t / 2 - 2) if t >= 1 else max(8, min(15, L / 2 - 1.5, A + t / 2 - 2)))   # aba de canto da bandeja (= bandeja())
    r_ = (min(cwC, cwL) - 1.0) / 2.0
    livre = g_ <= cwL / 2.0 - _m.sqrt(max(0.0, r_ ** 2 - (r_ - t) ** 2))   # (banca vinco r2) garrafa nao toca a aba de canto: sem o desconto -t
    D = _m.floor(2 * (min(cwC if livre else cwC - t, cwL) - 1.0)) / 2.0                      # diametro maximo (folga 1 mm; -t: aba de canto da bandeja nas celulas das pontas)
    assert D >= 50, 'celula pequena: diametro util %g < 50 mm (aumente C/L)' % D
    if t < 1.0: assert D <= 58, 'cartao (t < 1) so para latinhas/garrafinhas (diametro <= 58); long neck: micro-ondulado E (t 1,5)'
    H = R(min(max(2.35 * A, A + (85.0 if t >= 1 else 80.0)), A + 160)) if alca == 'auto' else R(float(alca))   # auto: garante faixa da logo >= 25 mm entre a parede e o furo   # (banca vinco) long neck: furo acima do gargalo
    assert A + 50 <= H <= A + 160, 'alca entre A + 50 e A + 160 mm'
    st = Structure(CODE, SLUG, 'Porta-garrafas com alça central (%s unidades)' % n, 'Basket carrier with center handle (%s pack)' % n, 'Alimentos',
                   'basket carrier: bandeja colada de 4 cantos (ECMA B) + alca central de parede dupla colada nas paredes + divisorias encaixadas',
                   {'C': C, 'L': L, 'A': A}, t,
                   ('Papelão micro-ondulado onda E (1,5 mm) kraft ou branco, até ~4 kg (6 long necks de 355 ml); onda VERTICAL na alça (perpendicular ao vinco do topo)' if t >= 1 else
                    'Cartão duplex/triplex 400 g (t 0,6): só 4 unidades até ~1,5 kg (latinhas 269 ml, garrafinhas); fibra VERTICAL na alça'),
                   {'n': n, 'alca': '%g' % H, 'garrafa_max_D': '%g' % D},
                   [])
    # ================= peca 1: bandeja =================
    pb = Piece('bandeja', 'Bandeja (corpo)', 'Tray (body)')
    Bx, By, Hw, g = bandeja(pb, C, L, A, t, up_paredes=(0, 0, -1), nome_base=('Fundo (por baixo)', 'Base (underside)'), g_aba=(20 if t >= 1 else None))
    pb.art[0]['nota'] = 'face de BAIXO (externa)'
    for a in pb.art:
        if a['panel'] == 'PF': a['nota'] = 'parede da frente (comprida): nome do produto / sabor'
    pb.checks.append(('celula ao longo de C cabe a garrafa (D + 1)', min(cwC, D + 1), D + 1, 0.01))
    pb.checks.append(('celula ao longo de L cabe a garrafa (D + 1)', min(cwL, D + 1), D + 1, 0.01))
    # ================= peca 2: alca central de parede dupla =================
    pa = Piece('alca', 'Alça central (parede dupla)', 'Center handle (double wall)')
    Wc = R(C - 1.0)                    # (banca r1) vinco a vinco: vao C + 2t no meio das paredes - 2 abas (t) - 2 x 0,5 de folga
    Fw = R(min(30.0, (L - 2 * g - 2 * t - 6.0) / 2.0))   # aba que cola na parede E/D, livre das abas de canto da bandeja (g)
    assert Fw >= 15, 'L pequeno para as abas da alca (Fw %g < 15)' % Fw
    hf = R(A - 3.0)                     # aba para 3 mm abaixo da borda da parede
    Hp = R(A - 2.0)                     # divisoria 2 mm abaixo da borda
    sc = R(Hp / 2.0 + 1.0)              # fenda da alca (de baixo para cima)
    sp = R(Hp - sc + 1.0)               # fenda da divisoria (de cima para baixo): sc + sp = Hp + 1 (assenta no fundo)
    wn_a = R(max(1.6, t + 1.0))         # (banca corte) fenda da alca: refugo sai na extracao (cartao >= 1,6)
    wn_d = R(2 * t + 1.0)               # fenda da divisoria: abraca a parede dupla (2t; abaixo da parede as laminas nao sao coladas)
    # x das divisorias no referencial da alca (x = 0 no vinco da aba esquerda = face interna da parede + t + 0,5)
    xs = [R((k + 1) * cwC + k * t + t / 2.0) for k in range(nc - 1)]
    ws = 0.0                            # (banca vinco r1) dobra 180 graus: UM vinco LARGO (canal ~4 mm em onda E / 2 mm em cartao), pre-dobrado antes de colar
    y2 = R(2 * H)
    cuts1 = [_fenda(x, 0.0, sc, wn_a, +1) for x in xs]
    cuts2 = [_fenda(x, y2, sc, wn_a, -1) for x in xs]
    pa.add('P1', 'Alça - lâmina da frente', 'Handle - front ply', 'face', _sub(rect(0, 0, Wc, H), cuts1), cover=rect(0, 0, Wc, H))
    pa.add('P2', 'Alça - lâmina de trás', 'Handle - back ply', 'verso', _sub(rect(0, H, Wc, y2), cuts2), 'P1', [(0, H), (Wc, H)], 180, cover=rect(0, H, Wc, y2))
    pa.panels['P2'].vinco_largo = True
    rf = 3.0
    ch = 3.0                            # (banca corte r1) chanfro 45 graus no encontro aba/corpo (canto interno vira 135 graus) e vinco para 2 mm antes
    yb0 = R(t + 1.0) if t >= 1 else 1.5   # (banca corte r1) pe da aba sobe t + 1: livra o bojo da dobra parede/fundo
    for pid, par, sx, axx, ylo, yhi, top in (('E1', 'P1', -1, 0.0, 0.0, hf, True), ('D1', 'P1', 1, Wc, 0.0, hf, True),
                                            ('E2', 'P2', -1, 0.0, y2 - hf, y2, False), ('D2', 'P2', 1, Wc, y2 - hf, y2, False)):
        if top:   # aba da lamina 1: pe em y = 0, topo em hf
            loc = [(0, 0), (yb0, yb0), (Fw, yb0), (Fw, hf), (ch, hf), (0, hf - ch)]
            fy = lambda v: v
        else:     # lamina 2 (espelhada no vinco do topo): pe em y2
            loc = [(0, 0), (yb0, yb0), (Fw, yb0), (Fw, hf), (ch, hf), (0, hf - ch)]
            fy = lambda v: y2 - v
        pts = [(R(axx + sx * a), R(fy(b))) for a, b in loc]
        if (sx < 0) == top: pts = pts[::-1]
        i_out = next(i for i, p in enumerate(pts) if abs(p[0] - (axx + sx * Fw)) < 1e-6 and abs(p[1] - fy(hf)) < 1e-6)
        pts = fillet(pts, {i_out: rf})
        ax = [(axx, R(fy(0.0))), (axx, R(fy(hf - ch)))]
        nome = ('Aba (cola na parede esquerda)', 'Flap (glued to left wall)') if sx < 0 else ('Aba (cola na parede direita)', 'Flap (glued to right wall)')
        pa.add(pid, nome[0], nome[1], 'glue', pts, par, ax, -90)
        pa.panels[pid].vinco_recuo = (2.0, 2.0)   # (banca corte r2) vinco para 2 mm antes das 2 pontas (o eixo pode ser invertido pelo orient_axes)
        gc = cola_recuada(pts, ax, R(t + 1.0) if t >= 1 else 2.0)
        alvo = 'PD' if sx < 0 else 'PE'   # (banca arte r1) bandeja vista por baixo: o painel PD e a parede ESQUERDA da caixa de pe
        pa.glue.append({'panel': pid, 'target': alvo, 'peca_alvo': 'bandeja', 'poly': gc, 'lado': 'verso',
                        'nota': 'cola no lado SEM impressao da aba; gruda no meio da %s da bandeja, por dentro, encostada no fundo' % pb.panels[alvo].pt.lower()})
        pa.no_art.append({'poly': gc, 'motivo': 'cola', 'tipo': 'proibido'})
        pa.no_art.append({'poly': pts, 'motivo': 'aba escondida (colada na parede)', 'tipo': 'escondido_aceita_sangria'})
    # furo de mao nas 2 laminas (espelhados no vinco duplo), 15 mm abaixo do vinco
    wh = R(min(100.0, Wc - 40.0)); hh = 30.0; d_top = 22.0 if t >= 1 else 18.0   # (banca vinco/corte r1) ponte de 22 mm sobre o furo (fator ~2 com tranco de 2,5x)
    assert wh >= 70, 'alca curta para a mao (furo %g < 70 mm): aumente C' % wh
    xc = Wc / 2.0
    f1 = rrect(xc - wh / 2, H - d_top - hh, xc + wh / 2, H - d_top, hh / 2)
    f2 = rrect(xc - wh / 2, H + d_top, xc + wh / 2, H + d_top + hh, hh / 2)
    pa.extra_cuts.append({'pts': f1, 'closed': True, 'nome': 'furo de mao (lamina da frente)'})
    pa.extra_cuts.append({'pts': f2, 'closed': True, 'nome': 'furo de mao (lamina de tras)'})
    pa.no_art.append({'poly': f1, 'motivo': 'furo de mão', 'tipo': 'proibido', 'sangria_entra': True})   # (banca arte r1) logo/area segura fogem do furo; (r2) a tinta entra 3 mm no refugo do furo
    pa.no_art.append({'poly': f2, 'motivo': 'furo de mão', 'tipo': 'proibido', 'sangria_entra': True})
    # cola entre as laminas: faixa acima da parede, fora do furo (3 mm) e das bordas (3 mm)
    zona = sbox(3.0, H + 3.0, Wc - 3.0, y2 - hf - 3.0).difference(Polygon(f2).buffer(3.0))
    zona = zona.buffer(0)
    if zona.geom_type != 'Polygon': zona = max(zona.geoms, key=lambda q: q.area)
    gl2 = [(R(x), R(y)) for x, y in zona.exterior.coords[:-1]]
    pa.glue.append({'panel': 'P2', 'target': 'P1', 'poly': gl2, 'lado': 'verso',
                    'nota': 'cola no verso da lamina de tras (fora do furo); une as 2 laminas da alca (parede dupla)'})
    # (cola no VERSO das 2 laminas: lado sem impressao; nao restringe a arte do lado impresso)
    # arte: as 2 laminas acima das paredes (a parte de baixo fica entre as garrafas)
    yl0, yl1 = A + 3.0, H - d_top - hh - 3.0      # (banca arte r2) faixa da logo centrada entre a parte baixa e o furo
    assert yl1 - yl0 >= 25, 'faixa da logo < 25 mm: aumente a alca'
    pa.art.append({'panel': 'P1', 'up3d': (0, 1, 0), 'principal': True, 'area_logo': rect(3.0, yl0, Wc - 3.0, yl1), 'nota': 'alça, lado da frente: área nobre da logo (acima das paredes, em volta do furo de mão)'})
    pa.art.append({'panel': 'P2', 'up3d': (0, 1, 0), 'nota': 'alça, lado de trás: repete a arte da frente (na faca sai girada 180 graus, NÃO espelhada)'})
    pa.no_art.append({'poly': rect(0, 0, Wc, A), 'motivo': 'parte baixa da alça: entre as garrafas, atrás das paredes (só cor)', 'tipo': 'evitar_texto'})
    pa.no_art.append({'poly': rect(0, y2 - A, Wc, y2), 'motivo': 'parte baixa da alça: entre as garrafas, atrás das paredes (só cor)', 'tipo': 'evitar_texto'})
    pa.no_art.append({'poly': rect(0, H - 2.0, Wc, H + 2.0), 'motivo': 'vinco largo do topo, dobra 180 graus (sem verniz UV)', 'tipo': 'evitar_texto'})
    pa.box = {'bbox': (0, Wc, 0, H, -Fw, Fw), 'faces': [],
              'planos_extra': {'m1': (2, 0.0)}}
    pa.checks += [('alca vinco a vinco = C - 1 (vao C + 2t no meio das paredes - 2 abas t - 2 x 0,5)', Wc, C - 1.0, 0.01),
                  ('folga aba-parede no meio da parede = 0,5 mm', ((C + 2 * t) - (Wc + 2 * t)) / 2, 0.5, 0.01),
                  ('fendas alca + divisoria = Hp + 1 (divisoria assenta no fundo)', sc + sp, Hp + 1.0, 0.01),
                  ('abas da alca livres das abas de canto: 2 Fw + 2t + 6 <= L - 2g', min(2 * Fw + 2 * t + 6, L - 2 * g), 2 * Fw + 2 * t + 6, 0.01),
                  ('papel acima do furo de mao >= 20 mm em ondulado / 18 em cartao', min(d_top, 20.0 if t >= 1 else 18.0), 20.0 if t >= 1 else 18.0, 0.01)]
    pa.cotas_h = [(-Fw, 0, '%g' % Fw), (0, Wc, '%g' % Wc), (Wc, Wc + Fw, '%g' % Fw)]
    pa.cotas_v = [(0, H, '%g' % H), (H, y2, '%g' % H)]
    # ================= peca 3: divisorias =================
    Lp = R(L - 1.5)
    pieces_d = []
    for k, x in enumerate(xs):
        pd = Piece('divisoria%d' % (k + 1), 'Divisória %d' % (k + 1), 'Divider %d' % (k + 1))
        cut = _fenda(Lp / 2.0, Hp, sp, wn_d, -1)
        base = fillet([(0, 0), (Lp, 0), (Lp, Hp), (0, Hp)], {2: 2.0, 3: 2.0})
        pd.add('V', 'Divisória (encaixa na alça)', 'Divider (slots onto handle)', 'face', _sub(base, [cut]), cover=base)
        pd.so_cor.append('V')
        pd.box = {'bbox': (0, Lp, 0, Hp, 0, 0), 'faces': ['z0']}
        pd.checks += [('divisoria = L - 1,5 (solta entre as paredes)', Lp, L - 1.5, 0.01),
                      ('fenda da divisoria abraca a parede dupla: 2t + 1,0', wn_d, 2 * t + 1.0, 0.01)]
        pd.cotas_h = [(0, Lp, '%g' % Lp)]
        pd.cotas_v = [(0, Hp, '%g' % Hp)]
        pieces_d.append(pd)
    st.pieces += [pb, pa] + pieces_d
    st.posicao_pecas = {
        'referencia': 'caixa montada: origem no canto interno frente-esquerda do fundo (face das abas de canto), x ao longo de C, y ao longo de L, z para cima; no meio das paredes E/D o vao vai de x = -t a C + t',
        'alca': 'lamina da frente (P1) no plano y = L/2 - t/2 (lado impresso para a frente), lamina de tras (P2) em y = L/2 + t/2; x = 0 do JSON (vinco da aba esquerda) em x = 0,5; base da alca em z = 0; abas E1/E2 coladas na parede esquerda (painel PD da bandeja), D1/D2 na direita (PE)',
        'divisorias': [{'id': 'divisoria%d' % (k + 1), 'x_centro': R(x + 0.5), 'nota': 'plano x = constante, de pé no fundo, de y = 0,75 a L - 0,75'} for k, x in enumerate(xs)]}
    st.montagem = [
        'Vincar todas as linhas azuis (onda do micro-ondulado vertical na alça). Vinco do topo da alça = VINCO LARGO de 180 graus (canal ~4 mm em onda E): pré-dobrar ao meio, as 2 lâminas ficam costas com costas.',
        'Bandeja: levantar as 4 paredes e colar as 4 abas de canto por dentro das paredes esquerda/direita (cola PVA ou hot-melt). Segurar 30 s cada canto.',
        'Alça: passar cola na faixa verde do verso da lâmina de trás, fechar as 2 lâminas (furos de mão alinhados) e prensar 1 min.',
        'Dobrar as abas da alça para fora (cada lâmina para o seu lado), passar cola no lado sem impressão e descer a alça no meio da bandeja, encostada no fundo: as abas colam no meio das paredes esquerda e direita. Segurar 30 s.',
        'No plotter (sem régua de vinco larga): passar a roda de vinco 2 vezes no topo da alça, lado a lado, e pré-dobrar antes de colar.',
        'Encaixar %s pelas fendas de cima na alça (fenda da divisória abraça a parede dupla) até assentar no fundo. Sem cola.' % ('a divisória' if nc == 2 else 'as 2 divisórias'),
        'Cabe garrafa/lata até %g mm de diâmetro (folga 1 mm). Peso máximo: ~4 kg em micro-ondulado E; carregar sempre pela alça com a mão inteira. Modelo de montagem manual (kit de 4 peças).' % D]
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
