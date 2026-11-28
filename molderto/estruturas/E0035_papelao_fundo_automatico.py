# -*- coding: utf-8 -*-
"""E0035 - Caixa de papelao ondulado com fundo automatico (crash lock).
topo=abas      -> FEFCO 0711 (fundo automatico + abas de topo que se encontram, fecha com fita)
topo=encaixada -> FEFCO 0713 (fundo automatico + tampa encaixada com abas de po)
Fundo colado na producao (abinhas de cola pelas diagonais, mesma logica da E0005 aprovada), caixa vai achatada e arma sozinha.
Papelao micro-ondulado onda E (1,5 mm) ou onda B (3 mm). C x L x A = medida interna.
Uso: python E0035_papelao_fundo_automatico.py C L A [t] [--var topo=abas|encaixada]"""
from molderto import Structure, Piece, R, fillet, cli
from molderto_rsc import corpo_ondulado, abas_rsc
from molderto_pecas import fecho_tampa

CODE, SLUG = 'E0035', 'papelao_fundo_automatico'
SIZES = [(150, 100, 100), (220, 160, 150), (300, 200, 200)]


def build(C, L, A, t=1.5, topo='abas'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert topo in ('abas', 'encaixada')
    assert C >= 80 and L >= 60 and L <= C and A >= 0.75 * L + 10, 'minimos: C 80, L 60, L <= C, A >= 0,75 L + 10 (o fundo dobra para dentro do corpo)'
    enc = topo == 'encaixada'
    norma = 'FEFCO 0713 (fundo automatico + tampa encaixada)' if enc else 'FEFCO 0711 (fundo automatico + abas de topo)'
    st = Structure(CODE, SLUG, 'Caixa de papelao com fundo automatico', 'Corrugated crash lock bottom box', 'Papelao ondulado', norma,
                   {'C': C, 'L': L, 'A': A}, t, 'Papelao micro-ondulado onda E (1,5 mm) ou onda B (3 mm, use t = 3)', {'topo': topo},
                   ['Vincar todas as linhas azuis (vinco de ondulado, largura ~2t); vincar bem as 2 diagonais do fundo (dobram 180 graus com a caixa achatada). Onda VERTICAL na faca.',
                    'Dobrar as 4 abas do fundo para dentro, encostadas nas paredes. Voltar as 2 abinhas de cola pelas diagonais (ficam viradas para o meio).',
                    'Passar cola (PVA ou hot-melt) no verso das 2 abinhas (tracejado verde) e na aba de emenda.',
                    'Fechar o corpo achatado dobrando nos vincos Verso/Lateral esquerda e Frente/Lateral direita: cada abinha gruda na aba grande vizinha (area "recebe cola") e a emenda gruda por dentro da Lateral direita. Secar achatada, com peso.',
                    'Para usar: abrir a caixa - o fundo desce e trava sozinho. Colocar o produto.',
                    ('Topo: dobrar as abas de po para dentro, depois a tampa, e enfiar a lingueta por dentro da Frente.' if enc else
                     'Topo: dobrar as 2 abas menores (laterais) e depois as 2 maiores; fechar com fita no encontro.'),
                    'Corte em mesa plana (faca oscilante + roda de vinco) ou faca de grafica; onda E tambem corta em plotter de mesa com lamina para papelao.'])
    pc = Piece('caixa', 'Caixa', 'Box')
    yh = R(t)                                    # abas grandes do fundo vincam 1 camada acima das laterais
    Hh = R(A + 3 * t)                            # 2 camadas no fundo (aba grande + abinha) + 1 camada de aba no topo
    if enc:
        bot = {'V': yh, 'F': yh, 'LE': 0.0, 'LD': 0.0}; top = {'V': Hh, 'F': Hh, 'LE': R(Hh - t), 'LD': R(Hh - t)}
        xs, Wc, Wl, G = corpo_ondulado(pc, C, L, A, t, bot, top, chanfro_base=2.0)
    else:
        s = R(max(4.0, 2 * t))
        bot = {'V': yh, 'F': yh, 'LE': 0.0, 'LD': 0.0}; top = {k: Hh for k in bot}
        xs, Wc, Wl, G = corpo_ondulado(pc, C, L, A, t, bot, top, chanfro_base=2.0, recuo_t=R(s / 2))
    # ---- fundo automatico (geometria da E0005 com folgas de ondulado) ----
    ec = R(max(5, min(20, 0.18 * L))); ov = R(max(8, 0.08 * L))
    dl = R(L / 2 + ec); dsh = R(L / 2 - ec + ov); ds = R(L / 2 - ec)
    gm = R(max(0.4, t / 2))                      # folga no meio entre as 2 metades longas (ondulado: t/2 de cada lado)
    gi = R(max(0.5, t / 2))                      # recuo das abas nas quinas (2 abas vizinhas nao esmagam a dobra)
    rl = R(t / 2 + 0.5)                          # (banca 27/11, vinco) recuo junto a dobra do lado livre: a lateral ocupa t/2 para dentro do vinco
    rr = R(2 * t)                                # (banca 27/11, corte) lado da abinha: fenda 2t de fundo reto (sem ponta de largura zero)
    for pid, xa, xb in (('FV', xs[0], xs[1]), ('FF', xs[2], xs[3])):
        xm = (xa + xb) / 2
        p = [(xa + rl, yh), (xa + rl, yh - dl), (xm - gm, yh - dl), (xm - gm, yh - dsh), (xb - rr, yh - dsh), (xb - rr, yh)]
        rr_ = 3.0 if t > 1 else 2.0
        pc.add(pid, 'Fundo (aba grande)', 'Bottom main flap', 'flap', fillet(p, {1: rr_, 2: rr_, 3: 2.0, 4: 1.0}), 'V' if pid == 'FV' else 'F', [(xa + rl, yh), (xb - rr, yh)], 90)
    for sid, xc, W, tgt in (('LE', xs[1], Wl, 'FV'), ('LD', xs[3], R(xs[4] - xs[3]), 'FF')):
        tri = [(0, 0), (W - gi, 0), (W - gi - ds, ds), (ds, ds)]
        tab = [(0, 0), (ds, ds), (0.45 * ds, ds), (max(2.0 + t, 0.18 * ds), 0.45 * ds)]   # (28/11, banca corte) V de refugo >= 20 graus
        M = lambda pts: [(R(xc + u), R(-v)) for u, v in pts]
        pc.add('FT' + sid, 'Fundo (lateral)', 'Bottom side flap', 'flap', M(tri), sid, [(xc, 0.0), (R(xc + W - gi), 0.0)], 90)
        tp = M(tab)
        pc.add('FC' + sid, 'Cola', 'Glue tab', 'glue', tp, 'FT' + sid, [(xc, 0.0), (R(xc + ds), R(-ds))], 0)
        rec = [(R(xc - v), R(yh - u)) for u, v in tab]
        pc.glue.append({'panel': 'FC' + sid, 'target': tgt, 'poly': tp, 'lado': 'verso', 'recebe': rec, 'angulo_achatada': -180,
                        'nota': 'cola no VERSO da abinha; gruda no lado impresso da aba grande vizinha, area "recebe cola" (sem verniz ali). Diagonal: 0 grau armada, 180 graus achatada.'})
        pc.no_art.append({'poly': rec, 'motivo': 'recebe cola (sem tinta/verniz)', 'tipo': 'proibido'})
    pc.so_cor += ['FV', 'FF', 'FTLE', 'FTLD', 'FCLE', 'FCLD']   # (banca 27/11, arte) abinhas aparecem por baixo: lado impresso so cor (a cola vai no verso)
    # ---- topo ----
    if enc:
        f = fecho_tampa(pc, xs, Wc, Wl, C, L, t, 'V', Hh, +1, '1', True, ('Tampa', 'Lid'), (0, 0, 1), ondulado=True)
        htop = f['Dl'] + f['Tk']
    else:
        s_, hmin, hmaj = abas_rsc(pc, xs, Hh, t, 'encontro')
        htop = max(hmin, hmaj)
    for k in ('F', 'V', 'LE', 'LD'):
        pc.art.append({'panel': k, 'up3d': (0, 1, 0), 'principal': k == 'F'})
    pc.box = {'bbox': (0, Wc, 0, Hh, -Wl, 0), 'faces': ['x0', 'x1', 'y0', 'y1', 'z0', 'z1']}
    if enc:   # laterais vincam 1t abaixo (a aba de po ocupa essa espessura sob a tampa): cobertura das paredes ate Hh - t
        pc.box['bbox_cobertura'] = (0, Wc, 0, R(Hh - t), -Wl, 0)
    pc.checks.append(('altura vinco a vinco Verso/Frente = A + 2t (fundo 1t acima)', Hh - yh, A + 2 * t, 0.01))
    pc.checks.append(('abas grandes: longa + curta = L + trespasse', dl + dsh, L + ov, 0.01))
    pc.checks.append(('abinha de cola cabe na metade curta: ds + t <= curta', min(ds + t, dsh), ds + t, 0.01))
    pc.checks.append(('fundo cabe dobrado dentro do corpo: longa < A', min(dl, A - 2), dl, 0.01))
    pc.checks.append(('altura planificada = fundo longo + corpo + topo', pc.bounds()[3] - pc.bounds()[1], dl - yh + Hh + htop, 0.01))
    pc.cotas_h = [(-G, 0, '%g' % G), (0, xs[1], '%g' % Wc), (xs[1], xs[2], '%g' % Wl), (xs[2], xs[3], '%g' % Wc), (xs[3], xs[4], '%g' % R(xs[4] - xs[3]))]
    pc.cotas_v = [(yh - dl, yh, '%g' % dl), (yh, Hh, '%g' % R(Hh - yh)), (Hh, Hh + htop, '%g' % R(htop))]
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
