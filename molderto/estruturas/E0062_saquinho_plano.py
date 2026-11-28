# -*- coding: utf-8 -*-
"""E0062 - Saquinho de papel PLANO (sem fole, tipo envelope): saquinho de pao/pao de queijo, cookie, pipoca, churros,
bijuteria, semente, lembrancinha. Frente + Verso (dobra na lateral esquerda), aba de cola lateral e aba de fundo dobradas para tras.
Variacoes: boca reta ou serrilhada, recorte de polegar, visor (acetato por dentro).
C x A = medida do saquinho pronto (largura x altura). L = 0 (plano). Papel kraft/offset 60 a 120 g (t = 0,12 mm).
Uso: python E0062_saquinho_plano.py C 0 A [t] [--var boca=reta|serrilhada] [--var dedo=sim|nao] [--var visor=nao|retangular] [--var aba=nao|fita]"""
import math
from molderto import fillet, Structure, Piece, R, rect, rrect, cli
from molderto_pecas import cola_recuada, recorte_meia_lua

CODE, SLUG = 'E0062', 'saquinho_plano'
SIZES = [(90, 0, 140), (120, 0, 200), (160, 0, 260)]


def _topo_serrilhado(x0, x1, y, passo=6.0, prof=3.0, pl_min=2.0):
    """Topo serrilhado (direita -> esquerda), dentes de passo fixo 6 mm, patamar >= pl_min nas 2 pontas (Frente: 2 mm, para o Verso, 1 mm
    mais estreito e espelhado, ainda ficar com patamar >= 1 mm). Fundo do dente em V de 90 graus = lamina zigue-zague de linha (igual E0054)."""
    w = x1 - x0
    n = max(1, int((w - 2 * pl_min) // passo))
    pl = (w - n * passo) / 2
    pts = [(R(x1), R(y))]
    for i in range(n, 0, -1):
        xa = x0 + pl + i * passo
        pts.append((R(xa), R(y)))
        pts.append((R(xa - passo / 2), R(y + prof)))
    pts.append((R(x0 + pl), R(y)))
    pts.append((R(x0), R(y)))
    return pts


def _limpa(pts, eps=0.02):
    """Tira vertices quase duplicados (segmentos < eps mm)."""
    out = []
    for p in pts:
        if not out or abs(p[0] - out[-1][0]) + abs(p[1] - out[-1][1]) > eps: out.append(p)
    if len(out) > 2 and abs(out[0][0] - out[-1][0]) + abs(out[0][1] - out[-1][1]) <= eps: out.pop()
    return out


def build(C, L, A, t=0.12, boca='reta', dedo='sim', visor='nao', aba='nao'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert boca in ('reta', 'serrilhada') and dedo in ('sim', 'nao') and visor in ('nao', 'retangular')
    assert aba in ('nao', 'fita')
    if aba == 'fita':
        assert boca == 'reta', 'aba de fechar com fita: so com boca reta'
        dedo = 'nao'      # o recorte de polegar cairia na faixa onde a fita cola (a fita grudaria no produto)
    Fh = R(max(20.0, min(35.0, 0.12 * A + 8))) if aba == 'fita' else 0.0
    topo = R(max(25.0, Fh - 2.0 + 1.0))       # faixa de cima da Frente sem texto: boca dobrada (25) ou coberta pela aba de fechar
    assert L == 0, 'saquinho plano: L = 0 (para fole use a E0054)'
    assert C >= 50 and A >= 70 and A <= 4 * C, 'minimos: C 50, A 70 mm; A <= 4 C'
    G = R(max(10.0, min(15.0, 0.12 * C)))      # aba de cola lateral
    B = R(max(15.0, min(25.0, 0.12 * A)))      # aba do fundo (dobra 1 vez para tras)
    e = 1.0                                    # o Verso termina 1 mm antes das dobras da aba de cola e do fundo (as abas dobram em volta dele)
    Wv = R(C - e)
    prof = 3.0 if boca == 'serrilhada' else 0.0
    st = Structure(CODE, SLUG, 'Saquinho de papel plano (sem fole, tipo envelope)', 'Flat paper bag (no gusset, envelope style)', 'Sacolas',
                   'saco plano de papel (flat bag) com costura colada lateral e fundo dobrado colado',
                   {'C': C, 'L': 0.0, 'A': A}, t, 'Papel kraft ou offset 60 a 120 g (alimento: papel proprio para contato / kraft branco; gordura: papel antigordura)',
                   {'boca': boca, 'dedo': dedo, 'visor': visor, 'aba': aba},
                   ['Fibra do papel paralela a altura A. Vincar as 3 linhas azuis (lateral esquerda, aba de cola e fundo).'] +
                   (['Visor: colar o acetato/filme (janela + 8 mm de sobra em volta) por DENTRO da Frente antes de fechar.'] if visor != 'nao' else []) +
                   ['Dobrar o Verso para tras da Frente pela lateral esquerda (lado impresso para fora).',
                    'Passar cola no verso (lado sem impressao) da aba lateral e dobra-la para tras: ela gruda nas costas do Verso.',
                    'Passar cola no verso da aba do fundo (ate 1 mm das bordas) e dobra-la para tras por cima: gruda no Verso e na ponta da aba lateral, fechando as 2 quinas. Prensar.',
                    ('Encher pela boca, tirar o liner (papel protetor) da fita adesiva e dobrar a aba de fechar para a frente, pelo vinco de cima do Verso: a fita gruda na Frente. Fita permanente = lacre; fita removivel = abre e fecha.'
                     if aba == 'fita' else
                     'Encher pela boca e fechar dobrando a boca 2 vezes, com grampo, adesivo ou etiqueta de lacre' +
                     (' (o recorte de polegar ajuda a abrir; para alimento lacrado prefira dedo=nao).' if dedo == 'sim' else '.'))])
    pc = Piece('saquinho', 'Saquinho', 'Flat bag')
    Hh = R(A)
    # Verso: pe 1 mm acima (a aba do fundo dobra em volta dele) com chanfro de 1 mm junto da lateral -> o vinco lateral vai ate y = 0 (quina fechada)
    if boca == 'serrilhada':
        fp = [(0, 0), (C, 0)] + _topo_serrilhado(0, C, Hh, prof=prof)
        topo_v = [(R(-x), y) for x, y in _topo_serrilhado(0, C, Hh, prof=prof)]   # espelho do topo da Frente (x de -C ate 0): dentes alinhados depois de dobrado
        topo_v = [p for p in topo_v if p[0] >= -Wv - 1e-6]            # corta 1 mm na ponta livre (patamar da Frente >= 2 -> Verso >= 1)
        if topo_v[0][0] > -Wv + 1e-6: topo_v = [(-Wv, Hh)] + topo_v
        vp = [(-Wv, e), (-e, e), (0, 0)] + list(reversed(topo_v))
        pc.add('F', 'Frente', 'Front', 'face', _limpa(fp), cover=rect(0, 0, C, Hh))
        pc.add('V', 'Verso', 'Back', 'flap', _limpa(vp), 'F', [(0, 0), (0, Hh)], 180, cover=rect(-Wv, e, 0, Hh))
    else:
        pc.add('F', 'Frente', 'Front', 'face', rect(0, 0, C, Hh))
        Hv = R(Hh + 2.0) if aba == 'fita' else Hh          # (aba) Verso 2 mm mais alto: a aba dobra por cima da boca com o saco cheio
        pc.add('V', 'Verso', 'Back', 'flap', [(-Wv, e), (-e, e), (0, 0), (0, Hh), (-e, Hv), (-Wv, Hv)] if aba == 'fita' else
               [(-Wv, e), (-e, e), (0, 0), (0, Hh), (-Wv, Hh)], 'F', [(0, 0), (0, Hh)], 180, cover=rect(-Wv, e, 0, Hh))
    # aba de cola lateral (na Frente, lado direito): pontas a 45 graus; desce ate 0,5 mm do pe (a aba do fundo cobre a ponta), topo 1 mm abaixo da boca
    yg = R(Hh - 1.0); y0g = 0.5
    gp = [(C, y0g), (R(C + G), R(y0g + G)), (R(C + G), R(yg - G)), (C, yg)]
    pc.add('COLA', 'Aba de cola', 'Glue flap', 'glue', gp, 'F', [(C, y0g), (C, yg)], 180)
    gc = cola_recuada(gp, [(C, y0g), (C, yg)])
    rec_c = [(R(x - 2 * C), y) for x, y in gp]          # pouso real da aba nas costas do Verso (x espelhado em torno da lateral direita)
    pc.glue.append({'panel': 'COLA', 'target': 'V', 'poly': gc, 'lado': 'verso', 'recebe': rec_c,
                    'nota': 'cola no VERSO da aba; ela dobra para tras e gruda no lado impresso (costas) do Verso, na area "recebe cola" (sem tinta/verniz)'})
    # (banca arte r1) cola no VERSO: o lado impresso da aba fica para fora (so cor) -> a aba NAO e proibida; so o pouso no Verso
    pc.no_art.append({'poly': rec_c, 'motivo': 'recebe cola (sem tinta/verniz/laminacao)', 'tipo': 'proibido'})
    # aba do fundo (na Frente, embaixo), LARGURA TODA (quinas fechadas): dobra 180 para tras por cima do Verso e da ponta da aba de cola
    c2 = R(min(4.0, B * 0.25))
    bp = [(0, 0), (C, 0), (C, R(-B + c2)), (R(C - c2), -B), (R(c2), -B), (0, R(-B + c2))]
    pc.add('BF', 'Aba do fundo (colada)', 'Bottom flap (glued)', 'flap', bp, 'F', [(0, 0), (C, 0)], 180)
    gb = [(1.0, -2.0), (R(C - 1.0), -2.0), (R(C - 1.0), R(-B + c2)), (R(C - c2), R(-B + 1.0)), (R(c2), R(-B + 1.0)), (1.0, R(-B + c2))]   # cola ate 1 mm das bordas
    rec_b = [(R(-x), R(-y)) for x, y in bp]             # pouso real: espelho em torno do vinco do fundo e da lateral esquerda
    pc.glue.append({'panel': 'BF', 'target': 'V', 'poly': gb, 'lado': 'verso', 'recebe': rec_b,
                    'nota': 'cola no VERSO da aba do fundo; gruda nas costas do Verso e na ponta da aba lateral'})
    pc.no_art.append({'poly': [(R(-Wv), e), (-e, e), (-e, R(B + 1.0)), (R(-Wv), R(B + 1.0))], 'motivo': 'coberto pela aba do fundo / recebe cola', 'tipo': 'proibido'})
    pc.no_art.append({'poly': [(C, y0g), (R(C + G), R(y0g + G)), (R(C + G), R(B + 1.0)), (C, R(B + 1.0))], 'motivo': 'ponta da aba de cola coberta pela aba do fundo / recebe cola (sem verniz)', 'tipo': 'proibido'})
    pc.so_cor += ['BF', 'COLA']
    # recorte de polegar no topo da Frente
    cxf = C / 2
    if dedo == 'sim':
        rd = R(min(15.0, 0.13 * C + 3))
        p = pc.panels['F']
        if p.cover is None: p.cover = rect(0, 0, C, Hh)
        p.pts = _limpa(recorte_meia_lua(p.pts, cxf, Hh, rd, 2.0))
        pc.no_art.append({'poly': [(R(cxf + (rd + 0.5) * math.cos(k * math.pi / 20)), R(Hh - (rd + 0.5) * math.sin(k * math.pi / 20))) for k in range(21)], 'motivo': 'recorte de polegar', 'tipo': 'proibido'})
        pc.checks.append(('recorte de polegar <= 15% da altura', rd, min(rd, 0.15 * Hh), 0.01))
    al = None
    if visor == 'retangular':
        m = R(max(12.0, 0.16 * C))
        y0 = R(max(B + 8.0, 0.16 * Hh)); y1 = R(min(0.55 * Hh, Hh - topo - 6.0 - 20.0))
        assert y1 - y0 >= 25, 'saquinho baixo demais para visor (A pequeno)'
        vp_ = rrect(m, y0, C - m, y1, 4.0)
        pc.extra_cuts.append({'pts': vp_, 'closed': True, 'nome': 'visor'})
        pc.no_art.append({'poly': vp_, 'motivo': 'visor (abertura; acetato colado por dentro com 8 mm de sobra)', 'tipo': 'proibido'})
        ya_, yb_ = R(y1 + 3.0), R(Hh - topo - 3.0)
        hl = R(yb_ - ya_); wl = R(min(C - 2 * m, 3 * hl))
        al = [(R(cxf - wl / 2), ya_), (R(cxf + wl / 2), ya_), (R(cxf + wl / 2), yb_), (R(cxf - wl / 2), yb_)]
        pc.checks.append(('area da logo entre visor e boca >= 12 mm', min(hl, 12.0), 12.0, 0.01))
    pc.no_art.append({'poly': rect(0 if aba == 'fita' else R(-Wv), R(Hh - topo), R(C + G), R(Hh + prof)), 'motivo': ('coberto pela aba de fechar (%g mm do topo): so cor, sem logo/texto' % topo) if aba == 'fita' else 'boca dobrada/grampeada (25 mm do topo): so cor, sem logo/texto', 'tipo': 'evitar_texto'})
    pc.art.append({'panel': 'F', 'up3d': (0, 1, 0), 'principal': True, 'area_logo': al, 'nota': ('frente; %g mm do topo = coberto pela aba de fechar (sem texto)' % topo) if aba == 'fita' else 'frente; 25 mm do topo = boca dobrada (sem texto)'})
    pc.art.append({'panel': 'V', 'up3d': (0, 1, 0), 'nota': 'costas; faixa de baixo coberta pela aba do fundo e faixa direita pela aba de cola'})
    pc.box = {'bbox': (0, C, 0, R(Hh + prof), 0, 0), 'faces': ['z0'], 'bbox_cobertura': (0, C, 0, Hh, 0, 0)}
    if aba == 'fita':
        # aba de fechar no topo do Verso (dobra 180 para a FRENTE, por cima da boca): lado impresso fica para fora; fita no verso da aba
        # (banca corte/vinco r1) lado livre: a aba continua a borda do Verso (sem degrau); lado do vinco lateral: ombro a 45 graus de 2 mm
        # a partir de 2 mm do vinco (sem canto vivo de 90 graus na raiz, onde o papel rasgaria ao abrir e fechar)
        xa0, xa1 = R(-Wv), -2.0
        rr = R(min(5.0, Fh / 4))
        ap = fillet([(xa0, Hv), (xa1, Hv), (R(xa1 - 2.0), R(Hv + 2.0)), (R(xa1 - 2.0), R(Hv + Fh)), (xa0, R(Hv + Fh))], {3: rr, 4: rr})
        pc.add('AF', 'Aba de fechar', 'Closing flap', 'flap', ap, 'V', [(xa0, Hv), (xa1, Hv)], 180)
        fy1 = R(Hv + Fh - 4.0); fy0 = R(fy1 - 8.0)
        fita = [(R(xa0 + 5), fy0), (R(xa1 - 6), fy0), (R(xa1 - 6), fy1), (R(xa0 + 5), fy1)]
        rec_f = [(R(-x), R(2 * Hv - y)) for x, y in fita]   # pouso da fita na Frente (espelho na lateral e no vinco de cima do Verso)
        # (banca arte r1) sem 'recebe' (o pouso da aba inteira NAO e area sem tinta): o pouso da fita fica no sem_arte (evitar_texto, sem verniz)
        pc.glue.append({'panel': 'AF', 'target': 'F', 'poly': fita, 'lado': 'verso', 'tipo_cola': 'fita adesiva (liner)',
                        'nota': 'FITA ADESIVA com liner (hot melt/PSA) aplicada na grafica no VERSO da aba, 8 mm; cola na Frente quando o cliente fecha (nao e cola de montagem)'})
        pc.no_art.append({'poly': rec_f, 'motivo': 'POUSO DA FITA na Frente (8 mm): pode ter cor; sem texto/logo (fita removivel arranca tinta) e SEM verniz UV/laminacao/antigordura (a fita nao pega)', 'tipo': 'evitar_texto'})
        pc.art.append({'panel': 'AF', 'up3d': (0, 1, 0), 'nota': 'aba de fechar (fica na frente, por cima da boca): texto curto/lacre; lado impresso para fora'})
        pc.box['bbox'] = (0, C, 0, Hv, 0, 0)
        pc.checks.append(('aba de fechar cobre a fita e a boca: 20 a 35 mm', min(max(Fh, 20), 35), Fh, 0.01))
        cota_aba = (Hv, R(Hv + Fh), '%g' % Fh)
    pc.checks += [('Verso = C - 1 (abas dobram em volta)', Wv, C - 1.0, 0.01),
                  ('aba do fundo na largura toda (quinas fechadas)', pc.panels['BF'].poly.bounds[2] - pc.panels['BF'].poly.bounds[0], C, 0.01),
                  ('aba de cola desce ate 0,5 mm do pe (coberta pela aba do fundo)', y0g, 0.5, 0.01),
                  ('aba de cola 10 a 15 mm', min(max(G, 10), 15), G, 0.01),
                  ('aba do fundo 15 a 25 mm', min(max(B, 15), 25), B, 0.01)]
    pc.cotas_h = [(-Wv, 0, '%g' % Wv), (0, C, '%g' % C), (C, C + G, '%g' % G)]
    pc.cotas_v = [(-B, 0, '%g' % B), (0, Hh, '%g' % Hh)] + ([cota_aba] if aba == 'fita' else [])
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
