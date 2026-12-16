# -*- coding: utf-8 -*-
"""E0030 - Display de balcao (expositor de mesa): bandeja de cantos colados com frente baixa, laterais inclinadas
e testeira alta atras. A testeira e DUPLA: o painel de tras sobe, passa por uma faixa (vinco duplo) e desce por dentro,
travando com linguetas em fendas no fundo - assim o lado IMPRESSO da camada interna fica virado para o cliente.
Micro-ondulado E (t 1,5) ou cartao 450 g (t 0,6). C x L x A = largura x profundidade x altura das laterais atras.
Uso: python E0030_display_balcao.py C L A [t] [--var frente=auto|mm] [--var testeira=auto|mm]"""
import math
from molderto import Structure, Piece, R, fillet, rect, rrect, cli
from molderto_pecas import cola_recuada
from molderto_ondulado import _tabs_far_edge, _strip

CODE, SLUG = 'E0030', 'display_balcao'
SIZES = [(150, 100, 60), (220, 150, 80), (300, 200, 100)]


def build(C, L, A, t=1.5, frente='auto', testeira='auto', _wV=None, _cs=None, _tl=None):
    """_wV/_cs (13/12, E0117): faixa do topo da testeira e chanfro da faixa; None = padrao aprovado (t + 0,5 / 1,5). _tl (15/12, E0132): comprimento da lingueta da testeira; None = t + 1,5."""
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert C >= 100 and L >= 70 and A >= 40, 'minimos: C 100, L 70, A 40 mm'
    wV = R(t + 0.5) if _wV is None else R(float(_wV))
    Bx = R(C + 3 * t); By = R(L + t + wV)          # +t das abas de cola nas laterais; +t+0,5 da testeira interna atras
    Hs = R(A + t / 2)                                    # lateral atras (vinco a vinco)
    Hf = R(max(20, round(0.35 * A)) + t / 2) if frente == 'auto' else R(float(frente) + t / 2)   # mesma regra nos 2 modos (altura util + t/2)
    Hf = min(Hf, Hs)
    Ht = R(max(50, min(150, round(0.45 * C)))) if testeira == 'auto' else float(testeira)
    Hb = R(Hs + Ht)                                      # painel de tras (vinco a vinco ate a faixa)
    Hi = R(Hb - wV)                                 # camada interna (borda livre ~1 mm acima do fundo)
    Tl = R(t + 1.5) if _tl is None else R(float(_tl))
    wt = R(max(12, min(25, 0.12 * C)))
    c0 = 1.5 if t < 1 else R(t + 1.0)
    st = Structure(CODE, SLUG, 'Display de balcao (expositor com testeira)', 'Counter display box with header', 'Display de balcão',
                   'display de balcao (bandeja colada ECMA B + testeira dupla travada)',
                   {'C': C, 'L': L, 'A': A, 'frente': Hf, 'testeira': Ht}, t, 'Micro-ondulado onda E (1,5 mm) ou cartao 450 g (t 0,6)',
                   {'frente': frente, 'testeira': testeira},
                   ['Vincar todas as linhas azuis; o vinco duplo do topo da testeira (faixa de %g mm) pede regua dupla. Onda do ondulado VERTICAL na testeira (paralela aos vincos das laterais).' % wV,
                    'Levantar a Frente e o painel de Tras e dobrar as 4 abas de cola para dentro; passar cola nas abas.',
                    'Levantar cada lateral por fora das abas e pressionar ate colar.',
                    'Dobrar a testeira interna para a frente pela faixa do topo e descer por dentro do painel de Tras, encaixando as linguetas nas fendas do fundo.',
                    'O lado impresso da testeira interna fica virado para o cliente (logo/arte principal).'])
    pc = Piece('display', 'Display', 'Display')
    pc.add('B', 'Fundo (por baixo)', 'Base (underside)', 'face', rect(0, 0, Bx, By))
    pc.add('PF', 'Frente', 'Front', 'face', rect(t, -Hf, Bx - t, 0), 'B', [(t, 0), (Bx - t, 0)], 90)
    pc.add('PV', 'Tras (testeira)', 'Back (header)', 'face', rect(t, By, Bx - t, By + Hb), 'B', [(t, By), (Bx - t, By)], 90)
    # laterais (vista por baixo: x<0 = lateral DIREITA da caixa montada): altura Hf na frente, Hs atras
    # (banca r6: corte) canto agudo de cima/tras com R3 e canto de cima/frente com R2 (ondulado esfiapa em ponta)
    pc.add('PE', 'Lateral direita', 'Right side', 'face', fillet([(0, 0), (0, By), (-Hs, By), (-Hf, 0)], {2: 3.0, 3: 2.0}), 'B', [(0, 0), (0, By)], 90)
    pc.add('PD', 'Lateral esquerda', 'Left side', 'face', fillet([(Bx, 0), (Bx + Hf, 0), (Bx + Hs, By), (Bx, By)], {1: 2.0, 2: 3.0}), 'B', [(Bx, 0), (Bx, By)], 90)
    slope = (Hs - Hf) / By
    # abas de cola (como bandeja() aprovada): 1,5 mm (cartao) / t+1 (ondulado) acima do vinco, cunha de 15 graus; topo da aba segue a inclinacao da lateral
    for wall, ysg, y_h, Hw in (('PF', -1, 0.0, Hf), ('PV', 1, By, Hs)):
        g = R(max(8, min(15, L / 2 - 1.5, Hw - 2)))
        rl = R(max(2.0, g * math.tan(math.radians(15))))
        # altura da lateral no ponto mais desfavoravel da aba (lateral cai para a frente)
        drop = (g * slope if wall == 'PV' else 0.0)
        top_far = R(Hw - drop - 1.5); top_near = R(Hw - (4.5 if wall == 'PV' else 1.5))   # abaixo do raio R3/R2 do canto da lateral
        assert top_far - (c0 + rl) > 4, 'frente baixa demais para a aba de cola (aumente frente)'
        for end, xsg, x_h, tgt in (('E', -1, t, 'PE'), ('D', 1, Bx - t, 'PD')):
            loc = fillet([(0, c0), (g, c0 + rl), (g, top_far), (0, top_near)], {1: 1.5, 2: 1.5})
            pts = [(R(x_h + xsg * a), R(y_h + ysg * b)) for a, b in loc]
            pid = 'C' + wall[1] + end
            ax = [(x_h, R(y_h + ysg * c0)), (x_h, R(y_h + ysg * top_near))]
            pc.add(pid, 'Aba de cola', 'Glue tab', 'glue', pts, wall, ax, 90)
            gc = cola_recuada(pts, ax, 2.0 if t < 1 else R(t + 1.0))
            pc.glue.append({'panel': pid, 'target': tgt, 'poly': gc, 'lado': 'frente',
                            'nota': 'cola no lado impresso da aba (sem tinta/verniz); gruda por dentro da ' + pc.panels[tgt].pt.lower()})
            pc.no_art.append({'poly': gc, 'motivo': 'cola', 'tipo': 'proibido'})
    # testeira dupla: faixa (vinco duplo) + camada interna que desce por dentro e trava no fundo
    xi0 = R(2 * t + 0.5); xi1 = R(Bx - 2 * t - 0.5)     # entre as abas de cola de tras
    yT = R(By + Hb)
    cs_ = min(1.5, wV - 0.3) if _cs is None else float(_cs)
    sv = pc.add('SV', 'Topo da testeira', 'Header top edge', 'reforco', _strip(xi0, xi1, yT, 1, wV, cs_) if cs_ > 0 else rect(xi0, yT, xi1, R(yT + wV)), 'PV', [(xi0 + cs_, yT), (xi1 - cs_, yT)], 90)
    if cs_ == 0: sv.vinco_recuo = (1.0, 1.0)
    y1 = R(yT + wV)
    nt = 2 if C < 260 else 3
    tp, rd, cs = _tabs_far_edge(xi1, xi0, R(y1 + Hi), 1, nt, wt, Tl)
    pts = fillet([(xi0, y1), (xi1, y1)] + tp, {k + 2: v for k, v in rd.items()})
    pc.add('PVI', 'Testeira (lado do cliente)', 'Header (customer side)', 'reforco', pts, 'SV', [(xi0, y1), (xi1, y1)], 90)
    for cc in cs:      # fenda atravessa o vinco Fundo/Tras (sem ponte fina)
        s_ = rrect(cc - wt / 2 - 0.75, R(By - wV - t / 2 - 1.0), cc + wt / 2 + 0.75, R(By + 1.0), 1.0)
        pc.extra_cuts.append({'pts': s_, 'closed': True, 'nome': 'fenda de travamento'})
        pc.no_art.append({'poly': s_, 'motivo': 'fenda de travamento (furo)', 'tipo': 'proibido'})
    pc.box = {'bbox': (0, Bx, 0, By, -Hb, 0), 'faces': ['z1', 'y1'], 'planos_extra': {'y1i': (1, R(By - wV))}}
    # arte
    pc.art.append({'panel': 'PVI', 'up3d': (0, 0, -1), 'principal': True, 'visivel': rect(xi0, y1, xi1, R(y1 + Ht + wV)),
                   'nota': 'testeira: lado impresso virado para o cliente; logo/texto na faixa de cima (acima das laterais), a parte de baixo fica atras dos produtos (so cor)'})
    pc.no_art.append({'poly': rect(xi0, R(y1 + Ht + wV), xi1, R(y1 + Hi)), 'motivo': 'parte de baixo da testeira, atras dos produtos e das laterais (so cor)', 'tipo': 'evitar_texto'})
    pc.art.append({'panel': 'PF', 'up3d': (0, 0, -1), 'nota': 'frente baixa (para o cliente)'})
    pc.art.append({'panel': 'PE', 'up3d': (0, 0, -1)}); pc.art.append({'panel': 'PD', 'up3d': (0, 0, -1)})
    pc.art.append({'panel': 'PV', 'up3d': (0, 0, -1), 'nota': 'costas do display (lado do vendedor)'})
    pc.so_cor.append('SV')
    pc.no_art.append({'poly': pc.panels['B'].pts, 'motivo': 'fundo por baixo (nao aparece); a face de cima do fundo e o verso do papel', 'tipo': 'evitar_texto'})
    pc.cotas_h = [(-Hs, 0, '%g' % Hs), (0, Bx, '%g' % Bx), (Bx, Bx + Hs, '%g' % Hs)]
    pc.cotas_v = [(-Hf, 0, '%g' % Hf), (0, By, '%g' % By), (By, yT, '%g' % Hb), (yT, y1, '%g' % wV), (y1, R(y1 + Hi), '%g' % Hi)]
    pc.checks += [('fundo vinco a vinco na largura = C + 3t', Bx, C + 3 * t, 0.01),
                  ('fundo vinco a vinco na profundidade = L + t + faixa (testeira interna)', By, L + t + wV, 0.01),
                  ('lateral atras = A + t/2', Hs, A + t / 2, 0.01),
                  ('testeira interna = tras - faixa', Hi, Hb - wV, 0.01),
                  ('vao entre as abas de cola de tras >= largura da testeira interna', min(xi1 - xi0, Bx - 4 * t), xi1 - xi0, 0.01)]
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
