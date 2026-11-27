# -*- coding: utf-8 -*-
"""E0001 - Sacola de papel de fundo quadrado (fole nas laterais, reforco no topo, furos de alca).
Versao 2 (rodada 4, 26/11/2026): mesma sacola aprovada pelo Paulo em 25/11 (v1 = E0001_sacola_papel_v1_original.py),
convertida para a biblioteca (JSON com dobras para o 3D, dados para arte, teste automatico).
Medidas da v1 mantidas: aba de cola 20 mm, reforco T = 0,2 A (30 a 50 mm), aba do fundo do Verso = L/2 + 15 (cola),
abas do fundo = L/2, furos de alca Ø5 mm, 4 por face (cordao), distancia entre furos min(40, 0,4 C).
C x L x A = medida da sacola montada (largura x fole x altura). Papel kraft/offset 120 a 180 g (t = 0,2 mm).
Uso: python E0001_sacola_papel.py C L A [t] [--var alca=furos|vazada|sem]"""
import math
from molderto import Structure, Piece, R, rect, rrect, circle, cli
from molderto_pecas import cola_recuada

CODE, SLUG = 'E0001', 'sacola_papel'
SIZES = [(100, 50, 200), (200, 80, 250), (320, 110, 400)]


def build(C, L, A, t=0.2, alca='furos'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert C >= 60 and L >= 30 and A >= 80 and L <= C, 'minimos: C 60, L 30, A 80 mm; L <= C'
    Wc = R(C + t); Wl = R(L + t); h2 = R(Wl / 2)
    Hh = R(A + t)
    T = R(max(30, min(50, round(0.2 * A))))
    G = R(min(20.0, h2 - 3.0))
    S = R(h2)                     # abas do fundo (Frente e foles) = L/2
    B = R(h2 + 15.0)              # aba do fundo do Verso = L/2 + 15 (15 mm de cola sobre a aba da Frente)
    st = Structure(CODE, SLUG, 'Sacola de papel (fundo quadrado)', 'Paper bag (square bottom, gusseted)', 'Sacolas', 'sacola de fundo quadrado (SOS) com reforco',
                   {'C': C, 'L': L, 'A': A}, t, 'Papel kraft ou offset 120 a 180 g (cartao 250 g em sacola de luxo pequena)', {'alca': alca},
                   ['Vincar todas as linhas azuis (inclusive as diagonais do fole, que servem para a sacola dobrar achatada).',
                    'Passar cola na aba de cola e fechar o corpo: a aba gruda por dentro da 2a metade do fole direito.',
                    'Com a sacola ja fechada, dobrar o REFORCO do topo 180 graus para DENTRO; a parte de cima da aba de cola dobra junto, por cima da aba de cola. Colar a faixa verde dela e, se quiser, o reforco todo.',
                    'Fundo (sacola de boca para baixo): dobrar as abas dos foles, depois a aba do Verso (a faixa verde fica para fora); passar cola na faixa verde e baixar a aba da Frente por cima (15 mm de sobreposicao). Prensar.',
                    ('Alca: passar o cordao pelos furos (2 por lado, atravessando parede e reforco) e dar no por dentro. Peso acima de 1 kg: colar dentro do reforco uma tira de cartao 250-300 g de (C - 10) x (T - 5) mm e furar junto.' if alca == 'furos' else
                     'Alca vazada: COLAR o reforco (obrigatorio) e, acima de 1 kg, uma tira de cartao 250-300 g por dentro; o recorte atravessa parede e reforco.' if alca == 'vazada' else 'Alca: colar alca de papel torcido ou fita por dentro do reforco.'),
                    'Para achatar: empurrar os foles para dentro pelo vinco central; o fundo dobra pelas diagonais sobre o Verso.'])
    pc = Piece('sacola', 'Sacola', 'Bag')
    x = [0, Wc, Wc + h2, Wc + Wl, 2 * Wc + Wl, 2 * Wc + Wl + h2, 2 * Wc + 2 * Wl - t]
    nm = [('V', 'Verso', 'Back', 90), ('LE1', 'Fole esquerdo (1a metade)', 'Left gusset (half 1)', 90), ('LE2', 'Fole esquerdo (2a metade)', 'Left gusset (half 2)', 0),
          ('F', 'Frente', 'Front', 90), ('LD1', 'Fole direito (1a metade)', 'Right gusset (half 1)', 90), ('LD2', 'Fole direito (2a metade)', 'Right gusset (half 2)', 0)]
    for i, (k, pt, en, ang) in enumerate(nm):
        par = None if i == 0 else nm[i - 1][0]
        pc.add(k, pt, en, 'face', rect(x[i], 0, x[i + 1], Hh), par, ([(x[i], 0), (x[i], Hh)] if i else None), ang)
    # aba de cola (gruda por dentro da 2a metade do fole direito); (rodada 4) base em 45 graus (nao cruza a diagonal do fole)
    # e sobe ate o reforco (como na v1): a parte de cima dobra 180 graus junto com o reforco e fecha a emenda na boca
    gp = [(0, 2.0), (-G, R(G + 2.0)), (-G, Hh), (0, Hh)]
    pc.add('COLA', 'Aba de cola', 'Glue flap', 'glue', gp, 'V', [(0, 2.0), (0, Hh)], 90)
    gc = cola_recuada(gp, [(0, 2.0), (0, Hh)])
    pc.glue.append({'panel': 'COLA', 'target': 'LD2', 'poly': gc, 'lado': 'frente', 'nota': 'cola no lado impresso da aba; gruda por dentro da 2a metade do fole direito'})
    pc.no_art.append({'poly': gc, 'motivo': 'cola', 'tipo': 'proibido'})
    ch2 = R(min(6.0, G * 0.3))
    gr = [(-G, Hh), (0, Hh), (0, R(Hh + T - 2.0)), (-G, R(Hh + T - 2.0 - ch2))]
    pc.add('COLAR', 'Aba de cola (reforco)', 'Glue flap (reinforcement)', 'glue', gr, 'COLA', [(-G, Hh), (0, Hh)], 180)
    pc.vincos_extra.append({'id': 'v_cola_reforco', 'pts': [(0, Hh), (0, R(Hh + T - 2.0))], 'nota': 'aba de cola continua no reforco'})
    gcr = [(R(-G + 2.0), R(Hh + 2.0)), (-2.0, R(Hh + 2.0)), (-2.0, R(Hh + T - 4.0)), (R(-G + 2.0), R(Hh + T - 4.0 - ch2))]
    pc.glue.append({'panel': 'COLAR', 'target': 'RLD2', 'poly': gcr, 'lado': 'frente', 'nota': 'cola; fecha a emenda dentro do reforco'})
    pc.no_art.append({'poly': gcr, 'motivo': 'cola', 'tipo': 'proibido'})
    # reforco do topo: 1 faixa por painel, dobra 180 graus para dentro; divisas entre faixas = vinco (laco)
    for i, (k, pt, en, ang) in enumerate(nm):
        pid = 'R' + k
        pc.add(pid, 'Reforco (dobra para dentro)', 'Top reinforcement (folds inside)', 'flap', rect(x[i], Hh, x[i + 1], Hh + T), k, [(x[i], Hh), (x[i + 1], Hh)], 180)
        pc.so_cor.append(pid)       # (rodada 4, arte) lado impresso do reforco fica para dentro e aparece na boca: so cor
        if i:
            pc.vincos_extra.append({'id': 'v_reforco_%d' % i, 'pts': [(x[i], Hh), (x[i], Hh + T)], 'nota': 'continua o vinco vertical no reforco'})
    # fundo: aba do Verso (B, com cola), aba da Frente (S), abas dos foles (S, uma peca por fole, presa nas 2 metades)
    pc.add('BV', 'Fundo (aba do Verso, com cola)', 'Bottom (back flap, glued)', 'flap', rect(0, -B, Wc, 0), 'V', [(0, 0), (Wc, 0)], 90)
    pc.add('BF', 'Fundo (aba da Frente)', 'Bottom (front flap)', 'flap', rect(x[3], -S, x[4], 0), 'F', [(x[3], 0), (x[4], 0)], 90)
    ch = R(min(4.0, S * 0.2))
    for k1, k2, i in (('LE1', 'LE2', 1), ('LD1', 'LD2', 4)):
        xa, xm, xb = x[i], x[i + 1], x[i + 2]
        a1, b1 = R(xa + 2.0), R(xb - 2.0)      # (rodada 4) recuo de 2 mm: nao rasga no canto do fundo e a fenda (2 mm) nao vira tira de 1 mm
        pts = [(a1, 0), (b1, 0)] + ([(b1, -S + ch), (b1 - ch, -S)] if i == 4 else [(b1, -S)]) + [(a1, -S)]
        pc.add('B' + k1[:2], 'Fundo (aba do fole)', 'Bottom (gusset flap)', 'flap', pts, k1, [(a1, 0), (xm, 0)], 90)
        pc.vincos_extra.append({'id': 'v_fundo_' + k2, 'pts': [(xm, 0), (b1, 0)], 'nota': 'aba do fole presa tambem na 2a metade'})
        pc.no_art.append({'poly': [(xa, 0), (xb, 0), (xm, h2)], 'motivo': 'diagonais de achatar no pe do fole (so cor, sem texto)', 'tipo': 'evitar_texto'})
        # diagonais de achatamento no fole (do canto do fundo ao vinco central, a 45 graus)
        pc.vincos_extra.append({'id': 'v_diag_' + k1, 'pts': [(xa, 0), (xm, h2)], 'nota': 'vinco de achatar (fica plano com a sacola aberta)'})
        pc.vincos_extra.append({'id': 'v_diag_' + k2, 'pts': [(xb, 0), (xm, h2)], 'nota': 'vinco de achatar (fica plano com a sacola aberta)'})
        pc.no_art.append({'poly': pts, 'motivo': 'aba do fundo escondida', 'tipo': 'escondido_aceita_sangria'})
    gb = rect(3.0, -B + 1.0, Wc - 3.0, -S - 1.0)     # cola nos 15 mm de sobreposicao da aba do Verso (1 mm livre de cada lado), lado impresso
    pc.glue.append({'panel': 'BV', 'target': 'BF', 'poly': gb, 'lado': 'frente', 'nota': 'cola no lado impresso da aba do Verso (fica para fora); a aba da Frente gruda por cima'})
    pc.no_art.append({'poly': gb, 'motivo': 'cola do fundo', 'tipo': 'proibido'})
    pc.so_cor += ['BF', 'BV']     # (rodada 4) fundo visivel por baixo: aba da Frente (por fora) + parte da aba do Verso
    # alca
    for xa, xb in ((x[0], x[1]), (x[3], x[4])):
        cx = (xa + xb) / 2
        if alca == 'furos':
            gap = R(min(40.0, 0.4 * C)); r = 2.5
            for dx in (-gap / 2, gap / 2):
                for yy in (Hh - T / 2, Hh + T / 2):        # furo na parede e o espelho no reforco (atravessa as 2 camadas)
                    pc.extra_cuts.append({'pts': circle(cx + dx, yy, r, 32), 'closed': True, 'nome': 'furo de alca'})
                    pc.no_art.append({'poly': circle(cx + dx, yy, r + 0.5, 32), 'motivo': 'furo de alca', 'tipo': 'proibido'})
        elif alca == 'vazada':
            w = R(min(90.0, 0.6 * C)); hh = 22.0
            assert T >= 50 and w >= 80, 'alca vazada so com A >= 250 e C >= 134 mm (reforco 50 mm, mao de 80 mm)'
            for yc in (R(Hh - 20.0 - hh / 2), R(Hh + 20.0 + hh / 2)):    # (rodada 4, corte) topo do recorte a 20 mm do vinco da boca
                pc.extra_cuts.append({'pts': rrect(cx - w / 2, yc - hh / 2, cx + w / 2, yc + hh / 2, hh / 2 - 0.01), 'closed': True, 'nome': 'alca vazada'})
                pc.no_art.append({'poly': rrect(cx - w / 2 - 1, yc - hh / 2 - 1, cx + w / 2 + 1, yc + hh / 2 + 1, hh / 2), 'motivo': 'alca vazada', 'tipo': 'proibido'})
    for k in ('V', 'F'):
        pc.art.append({'panel': k, 'up3d': (0, 1, 0), 'principal': k == 'F'})
    for k in ('LE1', 'LE2', 'LD1', 'LD2'):
        pc.art.append({'panel': k, 'up3d': (0, 1, 0), 'nota': 'fole: as 2 metades formam a lateral; evitar texto sobre o vinco central e sobre as diagonais do pe'})
    pc.box = {'bbox': (0, Wc, 0, Hh, -Wl, 0), 'faces': ['x0', 'x1', 'y0', 'z0', 'z1']}
    pc.checks += [('vinco a vinco C = C + t', Wc, C + t, 0.01), ('fole vinco a vinco = L + t (2 metades)', 2 * h2, L + t, 0.01),
                  ('aba do Verso cobre a aba da Frente em 15 mm', B - S, 15.0, 0.01),
                  ('largura planificada = G + 2(C+t) + 2(L+t) - t', x[6] + G, G + 2 * Wc + 2 * Wl - t, 0.01),
                  ('altura planificada = B + A + t + T', pc.bounds()[3] - pc.bounds()[1], B + Hh + T, 0.01)]
    pc.cotas_h = [(-G, 0, '%g' % G), (0, x[1], '%g' % Wc), (x[1], x[3], '%g' % Wl), (x[3], x[4], '%g' % Wc), (x[4], x[6], '%g' % (x[6] - x[4]))]
    pc.cotas_v = [(-B, -S, '%g' % (B - S)), (-S, 0, '%g' % S), (0, Hh, '%g' % Hh), (Hh, Hh + T, '%g' % T)]
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
