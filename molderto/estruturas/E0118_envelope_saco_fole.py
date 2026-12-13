# -*- coding: utf-8 -*-
"""E0118 - Envelope saco com fole lateral e aba (envelope sanfonado / kraft de documentos e e-commerce).
Base = E0113 (tubo de 6 paineis Verso | fole em 2 metades | Frente | fole em 2 metades, costura colada ate o pe,
fundo em faixa dobrada 180 graus para tras com a ponta da Frente B + 8 vedando) SEM recorte de polegar, + ABA de fechar
presa no topo do Verso em 2 trechos: Tampo (L + t, cobre a boca quando o envelope esta cheio, ombros chanfrados 45 graus)
e Aba (com faixa de fita adesiva com liner ou sem adesivo). Vinco duplo: fecha reto cheio (fole aberto) ou vazio (plano).
C x L x A = largura x fole x altura internos do envelope (C e A = documento + folga). Papel kraft 80 a 125 g.
Uso: python E0118_envelope_saco_fole.py C L A [t] [--var fecho=adesivo|sem] [--var aba=reta|bico]"""
import math
from molderto import Structure, Piece, R, rect, rrect, cli, fillet
from shapely.geometry import Polygon as _Pg
import numpy as np
import E0113_saco_fundo_v as base

CODE, SLUG = 'E0118', 'envelope_saco_fole'
SIZES = [(165, 30, 235), (240, 40, 340), (270, 50, 370)]   # A5, A4 e oficio/pasta (documento + folga)


def build(C, L, A, t=0.15, fecho='adesivo', aba='reta'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert fecho in ('adesivo', 'sem') and aba in ('reta', 'bico')
    assert 100 <= C <= 320 and 30 <= L <= min(100.0, C - 10) and 150 <= A <= 480 and A >= 1.2 * C, 'limites: C 100 a 320, L (fole) 30 a 100 (<= C - 10), A 150 a 480 e A >= 1,2 C'
    b = base.build(C, L, A, t, boca='reta', dedo='nao', visor='nao')
    pc = b.pieces[0]
    pc.id, pc.pt, pc.en = 'envelope', 'Envelope saco com fole', 'Gusseted envelope'
    Wc = R(C + t); Wl = R(L + t); Hh = R(A)
    s = 1.5                                     # (banca vinco r1) ombro chanfrado 45 graus de 1,5 (sem canto vivo de 90 graus na raiz; fresta minima nos cantos da boca)
    Fa = R(max(35.0, min(60.0, 0.15 * C + 20)))  # aba que deita sobre a Frente
    Wt = R(L + 2 * t)                           # (banca vinco r1) tampo = L + 2t: cobre o fole aberto medido por fora
    y1 = R(Hh + Wt); y2 = R(Hh + Wt + Fa)
    assert Hh - Wt - Fa >= 0.45 * Hh, 'aba grande demais para a altura (fole largo / envelope baixo)'
    st = Structure(CODE, SLUG, 'Envelope saco com fole e aba (sanfonado)', 'Gusseted envelope with flap (expansion envelope)', 'Envelopes',
                   'envelope saco com fole lateral (side gusset / expansion envelope): tubo colado achatado com fundo em faixa dobrada e colada (base E0113) + aba de fechar no Verso com vinco duplo (tampo L + 2t e aba)',
                   {'C': C, 'L': L, 'A': A}, t, ('Papel kraft 125 g (fole >= 60 mm: o fundo em faixa carrega o peso)' if L >= 60 else 'Papel kraft 80 a 125 g (documentos/e-commerce); offset 120 g para impressao em cor') + '. Fibra paralela a altura A.',
                   {'fecho': fecho, 'aba': aba},
                   ['Fibra do papel paralela a altura A. Vincar todas as linhas azuis: meio dos foles, linha do fundo e os 2 vincos da aba (topo do Verso e fim do tampo). O 2o vinco da aba (fim do tampo) deve ser MAIS RASO que o 1o (regua ~0,1 mm mais baixa ou canal mais largo): usado vazio, a aba deita plana sem levantar.',
                    'Dobrar os 2 foles para dentro pelo vinco do meio (as 2 metades ficam escondidas entre a Frente e o Verso).',
                    'Passar cola no lado impresso da aba de cola (as 2 partes, ate o pe) e fechar o tubo: a aba entra por dentro e gruda na 2a metade do fole direito. Prensar achatado.',
                    'Fundo: cola na faixa verde da faixa do Verso (lado impresso) e no verso da ponta de 8 mm da faixa da Frente; dobrar a faixa do fundo inteira (todas as camadas) para tras e prensar: a ponta da Frente veda o fundo.',
                    ('Aplicar a fita adesiva com liner (hot-melt com papel siliconado, 12 a 15 mm) no VERSO da aba, sobre a faixa verde. ' if fecho == 'adesivo' else '') +
                    'Entregar achatado com a aba aberta.',
                    'Para usar: colocar o conteudo (ate %g mm de espessura na boca; o fundo e dobrado, entao conteudo uniforme ate cerca de 0,6 L), dobrar a aba no topo do Verso e, se o envelope estiver cheio, no 2o vinco (tampo cobre a boca); %s' %
                    (L, 'tirar o liner e apertar a aba sobre a Frente.' if fecho == 'adesivo' else 'colar, lacrar com etiqueta ou grampear a aba sobre a Frente.')])
    # aba: tampo (presa no topo do Verso) + aba de fechar
    tp = [(0, Hh), (Wc, Hh), (R(Wc - s), R(Hh + s)), (R(Wc - s), y1), (s, y1), (s, R(Hh + s))]
    AT = pc.add('AT', 'Tampo da aba', 'Flap top', 'flap', tp, 'V', [(0, Hh), (Wc, Hh)], 180)
    AT.vinco_recuo = (1.0, 1.0)   # (banca corte r1) ponta do vinco 1 mm antes da lamina nos ombros
    xa, xb = s, R(Wc - s)
    if aba == 'reta':
        rr = 6.0
        ap = fillet([(xa, y1), (xb, y1), (xb, y2), (xa, y2)], {2: rr, 3: rr})
    else:   # bico: chanfros laterais ate uma ponta reta central (envelope de convite), sem ponta viva
        c_ = R(min(Fa - 12.0, 0.3 * (xb - xa)))
        ap = fillet([(xa, y1), (xb, y1), (xb, R(y2 - c_)), (R(xb - c_), y2), (R(xa + c_), y2), (xa, R(y2 - c_))], {2: 3.0, 3: 3.0, 4: 3.0, 5: 3.0})
    AF = pc.add('AF', 'Aba de fechar', 'Closing flap', 'flap', ap, 'AT', [(xa, y1), (xb, y1)], 0)
    AF.vinco_recuo = (1.0, 1.0)   # (banca corte r2) 2o vinco tambem 1 mm antes da lamina
    # pouso da aba sobre a Frente (aba fechada no envelope plano): calculado pela dobra 3D
    f3 = pc.fold3d()
    def pousa(pid, pts):
        T = f3[pid][0]
        P = (T @ np.array([[x, y, 0, 1] for x, y in pts]).T)[:3].T
        return [(R(u), R(v)) for u, v in P[:, :2]]
    xf0 = pc.panels['F'].poly.bounds[0]; xf1 = pc.panels['F'].poly.bounds[2]
    cob = _Pg(pousa('AT', tp)).union(_Pg(pousa('AF', ap))).buffer(0)
    if fecho == 'adesivo':
        if aba == 'reta':
            gx0, gx1, ylo = R(xa + 8.0), R(xb - 8.0), R(y2 - 5.0 - 14.0)
        else:   # bico: faixa perto da ponta, dentro dos chanfros
            c_ = R(min(Fa - 12.0, 0.3 * (xb - xa)))
            gx0, gx1, ylo = R(xa + c_ + 4.0), R(xb - c_ - 4.0), R(y2 - 4.0 - 14.0)
        gpoly = rect(gx0, ylo, gx1, R(ylo + 14.0))
        pc.glue.append({'panel': 'AF', 'target': 'F', 'poly': gpoly, 'lado': 'verso',
                        'nota': 'fita adesiva com liner (hot-melt + papel siliconado) no VERSO da aba; gruda na Frente ao fechar'})
        land = pousa('AF', gpoly)
        pc.no_art.append({'poly': land, 'motivo': 'pouso do adesivo da aba na Frente (sem verniz/laminacao)', 'tipo': 'proibido'})
        # (banca arte r1) fita fica no VERSO da aba: nao tira arte do lado impresso. Pouso com o envelope CHEIO (tampo e aba a 90 graus)
        lx0 = min(u for u, v in land); lx1 = max(u for u, v in land)
        pc.no_art.append({'poly': rect(lx0, R(Hh - (ylo + 14.0 - y1)), lx1, R(Hh - (ylo - y1))), 'motivo': 'pouso do adesivo com o envelope cheio (sem verniz/laminacao)', 'tipo': 'proibido'})
        pc.checks.append(('fita adesiva 14 mm de largura', 14.0, 14.0, 0.01))
    cobp = [(R(u), R(v)) for u, v in cob.exterior.coords[:-1]]
    pc.no_art = [n for n in pc.no_art if not n['motivo'].startswith('boca dobrada')]   # (banca arte r1) a boca agora fecha com a aba
    pc.no_art.append({'poly': cobp, 'motivo': 'Frente coberta pela aba fechada (aceita cor de fundo; sem logo/texto)', 'tipo': 'evitar_texto'})
    # arte: logo da Frente abaixo da aba fechada
    yb_logo = R(Hh - Wt - Fa - 6.0)
    ya_logo = R(max(15.0, 0.12 * Hh))
    mx = 12.0
    al = [(R(xf0 + mx), ya_logo), (R(xf1 - mx), ya_logo), (R(xf1 - mx), yb_logo), (R(xf0 + mx), yb_logo)]
    for a in pc.art:
        if a['panel'] == 'V':
            a['nota'] = 'costas; faixa de baixo coberta pela dobra do fundo'
        if a['panel'] == 'F':
            a['area_logo'] = al
            a['nota'] = 'frente: logo/endereco abaixo da aba fechada (faixa de cima coberta pela aba)'
    pc.art.append({'panel': 'AT', 'up3d': (0, 1, 0), 'nota': 'tampo da aba: fica por fora no topo da Frente (de cabeca para baixo na faca); so cor/logo pequeno girado 180 graus'})
    pc.art.append({'panel': 'AF', 'up3d': (0, 1, 0), 'nota': 'aba de fechar: por fora sobre a Frente (girada 180 graus na faca); so cor ou logo secundario girado 180 graus' + ('; verso com fita adesiva' if fecho == 'adesivo' else '')})
    pc.box['bbox'] = (xf0, xf1, 0, Hh, 0, 0)
    pc.checks += [('tampo da aba = L + 2t (cobre o fole aberto por fora)', y1 - Hh, L + 2 * t, 0.01),
                  ('aba de fechar 35 a 60 mm', min(max(Fa, 35), 60), Fa, 0.01),
                  ('ombro da aba chanfrado 45 graus (s = 1,5)', s, 1.5, 0.01),
                  ('area da logo na Frente abaixo da aba >= 40 mm', min(yb_logo - ya_logo, 40.0), 40.0, 0.01),
                  ('altura planificada = B + 8 + A + L + 2t + aba', pc.bounds()[3] - pc.bounds()[1],
                   (pc.panels['BF'].poly.bounds[3] - pc.panels['BF'].poly.bounds[1]) + Hh + Wt + Fa, 0.01)]
    pc.cotas_v += [(Hh, y1, '%g' % Wt), (y1, y2, '%g' % Fa)]
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
