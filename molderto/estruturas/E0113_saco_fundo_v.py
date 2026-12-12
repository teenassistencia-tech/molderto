# -*- coding: utf-8 -*-
"""E0113 - Saco de papel de FUNDO V com fole lateral (saco de pao / padaria / farmacia / pipoca / churros / delivery).
Tubo colado de 6 paineis (Verso, fole esquerdo em 2 metades, Frente, fole direito em 2 metades) achatado com os foles para dentro;
o fundo e uma faixa da largura toda que dobra 180 graus para tras (sobre o Verso) e e colada: fundo em V, sem quadrado (difere da E0054).
Entrega achatado (como o saco de pao da padaria). Variacoes: boca reta/serrilhada, recorte de polegar, visor (acetato por dentro).
C x L x A = largura x fole x altura do saco PRONTO (C e L internos). Papel kraft/offset 50 a 90 g (t = 0,12 mm).
Uso: python E0113_saco_fundo_v.py C L A [t] [--var boca=reta|serrilhada] [--var dedo=sim|nao] [--var visor=nao|retangular]"""
import math
from molderto import Structure, Piece, R, rect, rrect, cli, fillet
from molderto_pecas import cola_recuada, recorte_meia_lua

CODE, SLUG = 'E0113', 'saco_fundo_v'
SIZES = [(100, 50, 180), (150, 70, 260), (200, 90, 350)]   # baguete 90x50x550 tambem passa (A ate 600)


def _topo_serrilhado(x0, x1, y, passo=6.0, prof=3.0, excl=None):
    """Topo serrilhado (direita -> esquerda), dentes de 90 graus de passo fixo 6 mm, patamar >= 1 mm nas pontas (igual E0054).
    Padrao simetrico no painel -> Frente e Verso (mesma largura) ficam com os dentes alinhados depois de achatado."""
    w = x1 - x0
    n = max(1, int((w - 2.0) // passo))
    pl = (w - n * passo) / 2
    pts = [(R(x1), R(y))]
    for i in range(n, 0, -1):
        xa = x0 + pl + i * passo
        if excl and xa > excl[0] and xa - passo < excl[1]:   # (banca corte r1/r2) sem dentes na faixa do polegar: patamar reto NA LINHA DA BOCA, de vale a vale
            pts.append((R(xa), R(y))); continue
        pts.append((R(xa), R(y)))
        pts.append((R(xa - passo / 2), R(y + prof)))
    pts.append((R(x0 + pl), R(y)))
    pts.append((R(x0), R(y)))
    return pts


def build(C, L, A, t=0.12, boca='reta', dedo='sim', visor='nao'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert boca in ('reta', 'serrilhada') and dedo in ('sim', 'nao') and visor in ('nao', 'retangular')
    assert 60 <= C <= 320 and 30 <= L <= C - 10 and 100 <= A <= 600 and A >= 1.2 * C, \
        'limites: C 60 a 320, L 30 a C - 10 (os 2 foles cabem achatados), A 100 a 600 e A >= 1,2 C'
    Wc = R(C + t); Wl = R(L + t); h2 = R(Wl / 2)
    Hh = R(A)
    G = R(min(15.0, h2 - 3.0))                   # aba de cola: cabe dentro da 2a metade do fole direito
    B = R(max(15.0, min(25.0, 0.08 * A + 4)))    # faixa do fundo (dobra 1 vez para tras)
    prof = 3.0 if boca == 'serrilhada' else 0.0
    E = 8.0                                      # (banca vinco r1) faixa da Frente B + 8: a camada de fora passa 8 mm e cola direto nas costas (veda o fundo)
    rd = R(min(15.0, 0.13 * C + 3)) if dedo == 'sim' else 0.0
    st = Structure(CODE, SLUG, 'Saco de papel fundo V com fole (saco de pao)', 'V-bottom paper bag with side gussets (bakery bag)', 'Sacolas',
                   'saco de fundo V (pinch / V-bottom) com fole lateral: tubo colado achatado + faixa do fundo em degrau (Frente B + 8) dobrada 180 graus e colada; costura lateral colada ate o pe',
                   {'C': C, 'L': L, 'A': A}, t, 'Papel kraft ou offset 50 a 90 g (alimento: papel proprio para contato / kraft branco; gordura: antigordura)',
                   {'boca': boca, 'dedo': dedo, 'visor': visor},
                   ['Fibra do papel paralela a altura A. Vincar todas as linhas azuis (inclusive o meio dos foles e a linha do fundo, que atravessa a faca toda).'] +
                   (['Visor: colar o acetato/filme (janela + 8 mm de sobra em volta) por DENTRO da Frente antes de fechar o tubo.'] if visor != 'nao' else []) +
                   ['Dobrar os 2 foles para dentro pelo vinco do meio (as 2 metades ficam escondidas entre a Frente e o Verso).',
                    'Passar cola no lado impresso da aba de cola (as 2 partes, ate o pe da faixa do fundo) e fechar o tubo: a aba entra por dentro e gruda na 2a metade do fole direito. Prensar achatado.',
                    'Fundo: com o saco achatado, passar cola na faixa verde da faixa do Verso (lado impresso) e no verso (lado sem impressao) da ponta de 8 mm da faixa da Frente; dobrar a faixa do fundo inteira (todas as camadas juntas) para tras, pela linha do fundo: a faixa do Verso gruda nas costas e a ponta da faixa da Frente, que fica por fora, gruda direto nas costas do Verso e veda o fundo. Prensar.',
                    'Para usar: abrir a boca e empurrar o fundo; ele abre em V. Fechar dobrando a boca 2 vezes e grampear, ou com fecho de arame (tin tie), adesivo ou etiqueta de lacre' +
                    (' (o recorte de polegar ajuda a abrir; para alimento lacrado prefira dedo=nao).' if dedo == 'sim' else '.')])
    pc = Piece('saco', 'Saco fundo V', 'V-bottom bag')
    # x: Verso | fole esq. 1 | fole esq. 2 | Frente | fole dir. 1 | fole dir. 2 (t mais curta: fecha no canto sem sobrar)
    x = [0, Wc, R(Wc + h2), R(Wc + Wl), R(2 * Wc + Wl), R(2 * Wc + Wl + h2), R(2 * Wc + 2 * Wl - t)]
    nm = {'V': (0, 'Verso', 'Back'), 'LE1': (1, 'Fole esquerdo (1a metade)', 'Left gusset (half 1)'),
          'LE2': (2, 'Fole esquerdo (2a metade)', 'Left gusset (half 2)'), 'F': (3, 'Frente', 'Front'),
          'LD1': (4, 'Fole direito (1a metade)', 'Right gusset (half 1)'), 'LD2': (5, 'Fole direito (2a metade)', 'Right gusset (half 2)')}
    # achatado: Frente fixa; foles dobram 180 para dentro e o meio do fole -180 (lados impressos das 2 metades se encostam)
    pais = {'F': (None, None), 'LE2': ('F', 3, 180), 'LE1': ('LE2', 2, -180), 'V': ('LE1', 1, 180), 'LD1': ('F', 4, 180), 'LD2': ('LD1', 5, -180)}
    for k in ('F', 'LE2', 'LE1', 'V', 'LD1', 'LD2'):
        i, pt, en = nm[k]
        xa, xb = x[i], x[i + 1]
        if boca == 'serrilhada':
            ex = ((xa + xb) / 2 - rd - 11.0, (xa + xb) / 2 + rd + 11.0) if (k == 'F' and rd) else None   # (banca corte r2) R + 2 rr + passo + 1: patamar reto antes do R2
            pts = [(xa, 0), (xb, 0)] + _topo_serrilhado(xa, xb, Hh, prof=prof, excl=ex); cov = rect(xa, 0, xb, Hh)
        else:
            pts = rect(xa, 0, xb, Hh); cov = None
        role = 'face' if k == 'F' else 'flap'     # achatado: Verso e foles ficam no mesmo plano da Frente (atras dela)
        if k == 'F':
            pc.add(k, pt, en, role, pts, None, None, 0, cover=cov)
        else:
            par, ix, ang = pais[k]
            pc.add(k, pt, en, role, pts, par, [(x[ix], 0), (x[ix], Hh)], ang, cover=cov)
    # aba de cola na borda livre do Verso, RETA ate o pe da faixa do fundo (banca vinco r1: costura colada ate a dobra, sem fresta no canto)
    # parte de cima (COLA, presa no Verso) + parte de baixo (COLAB, presa na faixa do Verso), separadas pela linha do fundo
    # (banca corte r1) topo em chanfro que termina na boca (0, A): sem canto interno vivo na raiz
    ch2 = R(min(4.0, G * 0.3))
    gp = [(0, 0), (0, Hh), (-G, R(Hh - 1.0 - ch2)), (-G, 0)]
    pc.add('COLA', 'Aba de cola', 'Glue flap', 'glue', gp, 'V', [(0, 0), (0, Hh)], 180)
    gc = cola_recuada([(0, 0), (0, R(Hh - 2.0)), (-G, R(Hh - 2.0)), (-G, 0)], [(0, 0), (0, Hh)])
    gc = [(x_, y_) for x_, y_ in gc]
    pc.glue.append({'panel': 'COLA', 'target': 'LD2', 'poly': gc, 'lado': 'frente',
                    'nota': 'cola no lado impresso da aba; ela entra por dentro e gruda no lado de dentro da 2a metade do fole direito (ate 2 mm da boca)'})
    pc.no_art.append({'poly': gp, 'motivo': 'aba de cola (escondida dentro do saco)', 'tipo': 'proibido'})
    chb = R(min(3.0, 0.2 * B))
    gpb = [(0, 0), (-G, 0), (-G, R(-B + chb)), (R(-G + chb), -B), (0, -B)]
    pc.add('COLAB', 'Aba de cola (pe)', 'Glue flap (foot)', 'glue', gpb, 'BV', [(0, -B), (0, 0)], 180)
    pc.vincos_extra.append({'id': 'v_fundo_cola', 'pts': [(-G, 0), (0, 0)], 'nota': 'linha do fundo continua na aba de cola'})
    gcb = cola_recuada([(0, 0), (-G, 0), (-G, R(-B + 1.0)), (0, R(-B + 1.0))], [(0, -B), (0, 0)])
    pc.glue.append({'panel': 'COLAB', 'target': 'BLD2', 'poly': gcb, 'lado': 'frente',
                    'nota': 'pe da aba de cola: gruda na faixa do fundo do fole direito (a costura fica colada ate a dobra do fundo)'})
    pc.no_art.append({'poly': gpb, 'motivo': 'aba de cola (escondida)', 'tipo': 'proibido'})
    # faixa do fundo: largura toda, presa em cada painel; dobra 180 para tras (lado do Verso) com todas as camadas juntas
    fundo = {'V': ('BV', 'Fundo (faixa do Verso, com cola)', 'Bottom (back strip, glued)', -180),
             'LE1': ('BLE1', 'Fundo (faixa do fole)', 'Bottom (gusset strip)', 180),
             'LE2': ('BLE2', 'Fundo (faixa do fole)', 'Bottom (gusset strip)', -180),
             'F': ('BF', 'Fundo (faixa da Frente)', 'Bottom (front strip)', 180),
             'LD1': ('BLD1', 'Fundo (faixa do fole)', 'Bottom (gusset strip)', -180),
             'LD2': ('BLD2', 'Fundo (faixa do fole)', 'Bottom (gusset strip)', 180)}
    ch = R(min(4.0, 0.2 * B))
    BE = R(B + E)
    for k, (bid, pt, en, ang) in fundo.items():
        i = nm[k][0]; xa, xb = x[i], x[i + 1]
        if k == 'F':      # (banca vinco r2) ponta de 8 mm na LARGURA TODA da Frente (veda as quinas)
            pts = [(xa, 0), (xb, 0), (xb, -BE), (xa, -BE)]
        elif k == 'LE2':  # (banca vinco/corte r2) rampa de 45 graus do degrau dentro da faixa do fole vizinho, raiz com R1, longe do vinco
            pts = fillet([(xa, 0), (xb, 0), (xb, -BE), (R(xb - E), -B), (xa, -B)], {3: 1.0})
        elif k == 'LD1':
            pts = fillet([(xa, 0), (xb, 0), (xb, -B), (R(xa + E), -B), (xa, -BE)], {3: 1.0})
        elif k == 'LD2':
            pts = [(xa, 0), (xb, 0), (xb, R(-B + ch)), (R(xb - ch), -B), (xa, -B)]
        else:
            pts = rect(xa, -B, xb, 0)
        pc.add(bid, pt, en, 'flap', pts, k, [(xa, 0), (xb, 0)], ang)
    for i in range(1, 6):     # vincos dos foles continuam pela faixa do fundo (camadas dobram juntas)
        pc.vincos_extra.append({'id': 'v_fundo_%d' % i, 'pts': [(x[i], -BE if i in (3, 4) else -B), (x[i], 0)], 'nota': 'vinco do fole continua na faixa do fundo'})
    gb = rect(3.0, R(-B + 1.5), R(Wc - 3.0), -2.0)
    pc.glue.append({'panel': 'BV', 'target': 'V', 'poly': gb, 'lado': 'frente', 'recebe': rect(0, 0, Wc, B),
                    'nota': 'cola no lado impresso da faixa do Verso; a faixa do fundo dobra para tras e gruda nas costas do Verso'})
    gf = rect(R(x[3] + 1.5), R(-BE + 1.5), R(x[4] - 1.5), R(-B - 1.0))
    rec_f = [(R(x[4] - x_), R(-y_)) for x_, y_ in pc.panels['BF'].pts]     # pouso real: espelho (achatado) da faixa da Frente nas costas
    pc.glue.append({'panel': 'BF', 'target': 'V', 'poly': gf, 'lado': 'verso', 'recebe': rec_f,
                    'nota': 'cola no VERSO da ponta de 8 mm da faixa da Frente (camada de fora depois da dobra): gruda direto nas costas do Verso e veda o fundo'})
    pc.no_art.append({'poly': gb, 'motivo': 'cola do fundo (faixa do Verso, escondida)', 'tipo': 'proibido'})
    pc.no_art.append({'poly': pc.panels['BV'].pts, 'motivo': 'faixa do Verso no fundo (escondida, colada)', 'tipo': 'proibido'})
    # (banca arte r1) costas: a tinta do Verso continua por baixo da dobra (sem filete cru); so sem texto/verniz ate B + 8 (pouso das colas)
    pc.no_art.append({'poly': rect(0, 0, Wc, R(BE + 1.0)), 'motivo': 'costas: coberto pela dobra do fundo e pouso das colas (pode ter cor de fundo; sem texto e SEM verniz/laminacao)', 'tipo': 'evitar_texto'})
    for k in ('BLE1', 'BLE2', 'BLD1', 'BLD2'):
        pc.no_art.append({'poly': pc.panels[k].pts, 'motivo': 'faixa do fole no fundo (escondida)', 'tipo': 'escondido_aceita_sangria'})
    pc.so_cor += ['BF']
    # recorte de polegar no topo da Frente
    xf0, xf1 = x[3], x[4]; cxf = (xf0 + xf1) / 2
    if dedo == 'sim':
        p = pc.panels['F']
        if p.cover is None: p.cover = rect(xf0, 0, xf1, Hh)
        p.pts = recorte_meia_lua(p.pts, cxf, Hh, rd, 2.0)
        pc.no_art.append({'poly': [(R(cxf + (rd + 0.5) * math.cos(k * math.pi / 20)), R(Hh - (rd + 0.5) * math.sin(k * math.pi / 20))) for k in range(21)], 'motivo': 'recorte de polegar', 'tipo': 'proibido'})
        pc.checks.append(('recorte de polegar <= 15% da altura', rd, min(rd, 0.15 * Hh), 0.01))
    al = None
    if visor == 'retangular':
        m = R(max(12.0, 0.16 * Wc, h2 + 4.0))     # janela fora da faixa dos foles achatados (fole atras do visor apareceria)
        y0 = R(max(B + 10.0, 0.16 * Hh)); y1 = R(min(0.55 * Hh, Hh - 25.0 - 6.0 - 20.0))
        assert y1 - y0 >= 25 and Wc - 2 * m >= 25, 'saco baixo ou fole largo demais para visor (janela minima 25 x 25)'
        vp = rrect(xf0 + m, y0, xf1 - m, y1, 4.0)
        pc.extra_cuts.append({'pts': vp, 'closed': True, 'nome': 'visor'})
        pc.no_art.append({'poly': vp, 'motivo': 'visor (abertura; acetato colado por dentro com 8 mm de sobra)', 'tipo': 'proibido'})
        ya_, yb_ = R(y1 + 3.0), R(Hh - 25.0 - 3.0)
        hl = R(yb_ - ya_); wl = R(min(Wc - 2 * 12.0, 3 * hl))
        al = [(R(cxf - wl / 2), ya_), (R(cxf + wl / 2), ya_), (R(cxf + wl / 2), yb_), (R(cxf - wl / 2), yb_)]
        pc.checks.append(('area da logo entre visor e boca >= 12 mm', min(hl, 12.0), 12.0, 0.01))
    pc.no_art.append({'poly': rect(R(-G), R(Hh - 25.0), x[6], R(Hh + prof)), 'motivo': 'boca dobrada/grampeada (25 mm do topo): so cor, sem logo/texto', 'tipo': 'evitar_texto'})
    pc.art.append({'panel': 'F', 'up3d': (0, 1, 0), 'principal': True, 'area_logo': al,
                   'nota': 'frente' + ('; logo entre o visor e a boca' if visor != 'nao' else '') + '; 25 mm do topo = boca dobrada (sem texto)'})
    pc.art.append({'panel': 'V', 'up3d': (0, 1, 0), 'nota': 'costas; faixa de baixo coberta pela dobra do fundo; 25 mm do topo = boca'})
    pc.art.append({'panel': 'BF', 'up3d': (0, 1, 0), 'nota': 'faixa do fundo da Frente: depois de dobrada fica nas costas, de cabeca para baixo: SO COR (continuar a cor de fundo da Frente)'})
    for k in ('LE1', 'LE2', 'LD1', 'LD2'):
        pc.art.append({'panel': k, 'up3d': (0, 1, 0), 'nota': 'fole (aparece com o saco aberto): evitar texto sobre o vinco do meio'})
    pc.box = {'bbox': (xf0, xf1, 0, R(Hh + prof), 0, 0), 'faces': ['z0'], 'bbox_cobertura': (xf0, xf1, 0, Hh, 0, 0)}
    pc.checks += [('vinco a vinco C = C + t', Wc, C + t, 0.01), ('fole vinco a vinco = L + t (2 metades)', 2 * h2, L + t, 0.01),
                  ('2a metade do fole direito t mais curta', x[6] - x[5], h2 - t, 0.01),
                  ('foles achatados nao se cruzam (2 h2 <= C + t - 9)', min(2 * h2, Wc - 9), 2 * h2, 0.01),
                  ('aba de cola cabe na 2a metade do fole (G <= h2 - 3)', min(G, h2 - 3), G, 0.01),
                  ('faixa do fundo 15 a 25 mm', min(max(B, 15), 25), B, 0.01), ('faixa da Frente = B + 8 (veda o fundo)', pc.panels['BF'].poly.bounds[3] - pc.panels['BF'].poly.bounds[1], B + E, 0.01),
                  ('largura planificada = G + 2(C+t) + 2(L+t) - t', x[6] + G, G + 2 * Wc + 2 * Wl - t, 0.01),
                  ('altura planificada = B + 8 + A (+ dente)', pc.bounds()[3] - pc.bounds()[1], BE + Hh + prof, 0.01)]
    pc.cotas_h = [(-G, 0, '%g' % G), (0, x[1], '%g' % Wc), (x[1], x[2], '%g' % h2), (x[2], x[3], '%g' % h2), (x[3], x[4], '%g' % Wc),
                  (x[4], x[5], '%g' % h2), (x[5], x[6], '%g' % R(x[6] - x[5]))]
    pc.cotas_v = [(-BE, -B, '%g' % E), (-B, 0, '%g' % B), (0, Hh, '%g' % Hh)]
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
