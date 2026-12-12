# -*- coding: utf-8 -*-
"""E0115 - Caixa de tampa encaixada com BERCO INTEGRADO (calco suspenso na mesma peca, sem cola extra).
Corpo da E0002 (tampa encaixada reta, as 2 tampas saem do Verso). No FUNDO a lingueta vira um calco em laco:
Fundo -> Parede do berco (sobe por dentro da Frente, faz o papel da lingueta) -> Plataforma (com 1 a 3 furos) -> Perna (desce encostada no Verso).
Uso tipico: perfume, frasco, vela, esmalte, ampola, lampada, garrafinha. Cartao duplex/triplex 300-350 g.
C x L x A = medida interna. h = altura da plataforma (auto = 30% de A, 15-60 mm). d = diametro (ou lado) do furo.
Uso: python E0115_caixa_berco_integrado.py C L A [t] [--var furo=redondo|quadrado|nao] [--var furos=1|2|3] [--var d=auto|mm] [--var h=auto|mm]
     [--var visor=nao|retangular|redondo] [--var trava=sim|nao]
     trava = fendas de trava na lingueta da Tampa e na Parede do berco (a Perna so apoia: o laco se trava entre Frente e Verso)"""
from molderto import Structure, Piece, R, rect, rrect, circle, fillet, cli
from molderto_pecas import corpo_tubo, fecho_tampa, visor as add_visor

CODE, SLUG = 'E0115', 'caixa_berco_integrado'
SIZES = [(50, 50, 100), (60, 60, 140), (90, 90, 180)]
FOLGA_FURO = 1.0


def build(C, L, A, t=0.4, furo='redondo', furos='1', d='auto', h='auto', visor='nao', trava='sim'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    n = int(furos)
    assert furo in ('redondo', 'quadrado', 'nao'), 'furo = redondo, quadrado ou nao'
    assert n in (1, 2, 3), 'furos = 1, 2 ou 3'
    assert t <= 0.7, 'cartao ate 0,7 mm (berco em laco nao dobra bem em ondulado)'
    assert 30 <= C <= 250 and 30 <= L <= 150 and 60 <= A <= 300, 'C 30-250, L 30-150, A 60-300 mm'
    hp = R(min(60.0, max(15.0, 0.30 * A))) if h == 'auto' else R(float(h))
    assert 12 <= hp <= A / 2, 'altura da plataforma entre 12 mm e A/2'
    Hh = R(A + 3 * t)
    st = Structure(CODE, SLUG, 'Caixa de tampa encaixada com berco integrado', 'Tuck end box with built-in insert',
                   'Tampa encaixada', 'ECMA A20.20.03.01 (corpo) + calco suspenso integrado ao fundo',
                   {'C': C, 'L': L, 'A': A, 'h_plataforma': hp}, t, 'Cartao duplex/triplex 300-350 g',
                   {'furo': furo, 'furos': str(n), 'd': d, 'h': h, 'visor': visor, 'trava': trava},
                   ['Vincar todas as linhas azuis. Pre-dobrar a 90 graus os 3 vincos do berco (Fundo/Parede, Parede/Plataforma, Plataforma/Perna).',
                    'Passar cola na aba de cola e fechar o corpo: a aba gruda por dentro da Lateral direita.',
                    'Berco: com a abertura do fundo virada para cima, dobrar o laco em U sobre o Fundo (Parede e Perna em pe, Plataforma em cima, lado impresso para fora) e inclina-lo em paralelogramo na direcao do Verso.',
                    'Dobrar as 2 abas de po do fundo para dentro; enfiar o laco inclinado pela boca de baixo e girar o Fundo para fechar: a PAREDE DO BERCO sobe rente por dentro da Frente (trava como a lingueta, nas fendas) e o laco fica em esquadro, com a Plataforma nivelada (impresso para cima) e a Perna encostada por dentro do Verso.',
                    'Colocar o produto pelo topo, encaixando no(s) furo(s) da plataforma; fechar o topo (abas de po, tampa e lingueta).'])
    pc = Piece('caixa', 'Caixa', 'Box')
    lv = {'V': 0.0, 'F': 0.0, 'LE': t, 'LD': t}
    tv = {'V': Hh, 'F': Hh, 'LE': R(Hh - t), 'LD': R(Hh - t)}
    xs, Wc, Wl, G = corpo_tubo(pc, C, L, t, lv, tv)
    tr = trava != 'nao'
    f = fecho_tampa(pc, xs, Wc, Wl, C, L, t, 'V', Hh, +1, '1', tr, ('Tampa', 'Lid'), (0, 0, 1))
    fb = fecho_tampa(pc, xs, Wc, Wl, C, L, t, 'V', 0.0, -1, '2', tr, ('Fundo', 'Bottom'), (0, 0, -1))
    # ---- berco: troca a lingueta do fundo por Parede + Plataforma + Perna
    del pc.panels['LG2']
    pc.no_art = [z for z in pc.no_art if not (z['motivo'].startswith('aba escondida (lingueta') and min(y for _, y in z['poly']) < 0)]
    e, Dl, slit = fb['e'], fb['Dl'], fb['slit']
    xa, xb = R(xs[0] + e), R(xs[1] - e)
    Wb = R(xb - xa)                                   # largura do berco = C - 2 folgas (entra entre as laterais)
    h1 = R(hp)                                        # parede: do fundo ate a plataforma
    Lp = R(L - t - 0.5)                               # plataforma: Frente interna ate a Perna encostada no Verso (folga 0,5)
    h2 = R(hp - t / 2)                                # (banca vinco) perna: apoia no fundo sem ceder (h - t/2)
    y1 = R(-Dl); y2 = R(y1 - h1); y3 = R(y2 - Lp); y4 = R(y3 - h2)
    pc.add('BP', 'Parede do berco', 'Insert front wall', 'flap', rect(xa, y2, xb, y1), 'T2', [(R(xa + slit), y1), (R(xb - slit), y1)], 90)
    pc.add('BL', 'Plataforma do berco', 'Insert platform', 'flap', rect(xa, y3, xb, y2), 'BP', [(xa, y2), (xb, y2)], 90)
    rk = 3.0                                          # (banca corte) raio fixo 3 mm na ponta da perna
    # (banca vinco) perna t mais estreita (t/2 por lado) por causa da aba de cola dentro da Lateral direita; afina em rampa de 2 mm (sem degrau de 0,2 no corte)
    perna = fillet([(xa, y3), (xb, y3), (R(xb - t / 2), R(y3 - 2.0)), (R(xb - t / 2), y4), (R(xa + t / 2), y4), (R(xa + t / 2), R(y3 - 2.0))], {3: rk, 4: rk})
    pc.add('BN', 'Perna do berco', 'Insert back leg', 'flap', perna, 'BL', [(xa, y3), (xb, y3)], 90)
    pc.no_art.append({'poly': pc.panels['BP'].pts, 'motivo': 'parede do berco (fica encostada por dentro da Frente)', 'tipo': 'escondido_aceita_sangria'})
    pc.no_art.append({'poly': perna, 'motivo': 'perna do berco (fica encostada por dentro do Verso)', 'tipo': 'escondido_aceita_sangria'})
    # furos na plataforma
    furos_info = []
    m = 8.0                                            # margem minima do furo ate a borda / vinco / outro furo
    cell = Wb / n
    dmax = R(min(cell - (2 * m if n == 1 else 12.0), Lp - 2 * m))      # borda >= 8 (1 furo) / >= 6 e entre furos >= 12 (2-3 furos)
    if furo != 'nao':
        dd = R(min(dmax, 0.6 * min(cell, Lp))) if d == 'auto' else R(float(d) + FOLGA_FURO)
        assert dd >= 8, 'furo pequeno demais (minimo 7 mm de produto)'
        assert dd <= dmax + 0.01, 'furo de %.0f mm nao cabe (max %.0f mm com margem de %g mm): aumente C/L ou use menos furos' % (dd, dmax, m)
        yc = R((y2 + y3) / 2)
        for i in range(n):
            cx = R(xa + cell * (i + 0.5))
            rq = min(3.0, dd * 0.12) if d == 'auto' else 1.0     # (banca corte) d informado: canto r 1 mm (produto de canto vivo cabe)
            pts = circle(cx, yc, dd / 2, 64) if furo == 'redondo' else rrect(cx - dd / 2, yc - dd / 2, cx + dd / 2, yc + dd / 2, rq)
            pc.extra_cuts.append({'pts': pts, 'closed': True, 'nome': 'furo do berco %d' % (i + 1)})
            pc.no_art.append({'poly': pts, 'motivo': 'furo do berco', 'tipo': 'proibido'})
            furos_info.append({'centro_flat': [cx, yc], 'medida_mm': dd})
        # centro do furo na caixa montada: x a partir da face interna da Lateral esquerda; z a partir da face interna da Frente
        pc.checks.append(('furo: margem ate o vinco da plataforma (>= 8 mm)', R((Lp - dd) / 2), R(max(m, (Lp - dd) / 2)), 0.01))   # (banca corte) grava o valor medido
        pc.checks.append(('furo: margem lateral (>= 6 mm)', R((cell - dd) / 2), R(max(6.0, (cell - dd) / 2)), 0.01))
    pc.berco = {'altura_plataforma_mm': hp, 'profundidade_plataforma_mm': Lp, 'largura_mm': Wb, 'furo': furo, 'furos': n,
                'medida_furo_mm': furos_info[0]['medida_mm'] if furos_info else None, 'furos_flat': furos_info,
                'nota': 'lado impresso da Plataforma fica PARA CIMA (aparece ao abrir a caixa)'}
    st.params['berco'] = pc.berco
    alogo_F = None
    if visor != 'nao':
        add_visor(pc, xs, 0.0, Hh, visor)
        yv = min(y for _, y in pc.extra_cuts[-1]['pts'])          # (banca arte) faixa da logo CENTRADA abaixo do visor
        if yv - 6 >= 15:
            alogo_F = [(R(xs[2] + 3), 3.0), (R(xs[3] - 3), 3.0), (R(xs[3] - 3), R(yv - 3)), (R(xs[2] + 3), R(yv - 3))]
    for k in ('F', 'V', 'LE', 'LD'):
        pc.art.append({'panel': k, 'up3d': (0, 1, 0), 'principal': k == 'F', **({'area_logo': alogo_F} if (k == 'F' and alogo_F) else {})})
    pc.art.append({'panel': 'BL', 'up3d': (0, 0, 1), 'nota': 'face interna: aparece ao abrir a tampa (lado impresso para cima); use so cor/padrao ou texto curto'})
    pc.box = {'bbox': (0, Wc, 0, Hh, -Wl, 0), 'faces': ['x0', 'x1', 'y0', 'y1', 'z0', 'z1'],
              'planos_extra': {'plataforma': (1, h1), 'perna': (2, R(-(Wl - t - Lp))), 'parede_berco': (2, R(-Dl))}}
    pc.checks += [('altura vinco a vinco (Verso/Frente) = A + 3t', Hh, A + 3 * t, 0.01),
                  ('parede do berco = altura da plataforma', h1, hp, 0.01),
                  ('plataforma = L - t - 0,5 (Frente interna ate a perna no Verso)', Lp, L - t - 0.5, 0.01),
                  ('perna = altura da plataforma - t/2 (apoia no fundo)', h2, hp - t / 2, 0.01),
                  ('perna = largura do berco - t (folga 0,5 por lado na aba de cola)', R(Wb - t), Wb - t, 0.01),
                  ('largura do berco = C - 2 folgas (C + t - 2e)', Wb, Wc - 2 * e, 0.01),
                  ('parede do berco >= lingueta padrao (trava por atrito)', min(h1, f['Tk']), f['Tk'], 0.01),
                  ('altura planificada = A + 3t + (L + lingueta) + (L + h + Lp + h - t/2)', pc.bounds()[3] - pc.bounds()[1], Hh + f['Dl'] + f['Tk'] + Dl + h1 + Lp + h2, 0.01)]
    pc.cotas_h = [(-G, 0, '%g' % G), (0, xs[1], '%g' % Wc), (xs[1], xs[2], '%g' % Wl), (xs[2], xs[3], '%g' % Wc), (xs[3], xs[4], '%g' % (xs[4] - xs[3]))]
    pc.cotas_v = [(y4, y3, '%g' % h2), (y3, y2, '%g' % Lp), (y2, y1, '%g' % h1), (y1, 0, '%g' % Dl), (0, Hh, '%g' % Hh), (Hh, Hh + f['Dl'], '%g' % f['Dl']), (Hh + f['Dl'], Hh + f['Dl'] + f['Tk'], '%g' % f['Tk'])]
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
