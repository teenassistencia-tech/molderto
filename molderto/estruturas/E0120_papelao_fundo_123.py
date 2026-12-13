# -*- coding: utf-8 -*-
"""E0120 - Caixa de papelao ondulado com fundo 1-2-3 (snap lock / fundo de engate) e abas no topo.
Corpo colado de 4 paineis (corpo_ondulado, emenda 30-40 mm) + fundo sem cola e sem fita que trava em 3 movimentos
(geometria aprovada da E0004 com folgas de ondulado: fendas 2t de fundo reto entre abas, boca e orelhas maiores)
+ topo de abas FEFCO 0201 (encontro) ou 0203 (sobrepostas), fecha com fita.
Mercado: FEFCO 0216 ("regular slotted top, snap lock bottom"; boxshot / tabelas de estilos publicas). C x L x A = medida interna.
Uso: python E0120_papelao_fundo_123.py C L A [t] [--var topo=encontro|sobrepostas]"""
import math
from molderto import Structure, Piece, R, fillet, cli
from molderto_rsc import corpo_ondulado, abas_rsc, CAMADAS

CODE, SLUG = 'E0120', 'papelao_fundo_123'
SIZES = [(150, 100, 100), (250, 180, 150), (350, 250, 250)]


def build(C, L, A, t=1.5, topo='encontro'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert topo in ('encontro', 'sobrepostas')
    assert 80 <= C <= 450 and 60 <= L <= C and 50 <= A <= 450, 'limites: C 80-450, L 60 a C, A 50-450'
    norma = 'FEFCO 0216 (fundo 1-2-3 / snap lock + topo de abas)' if topo == 'encontro' else 'FEFCO 0216, variante com abas de topo sobrepostas (tipo 0203)'
    st = Structure(CODE, SLUG, 'Caixa de papelao com fundo 1-2-3 (engate)', 'Corrugated snap lock (1-2-3) bottom box', 'Papelao ondulado', norma,
                   {'C': C, 'L': L, 'A': A}, t, 'Papelao micro-ondulado onda E (1,5 mm) ou onda B (3 mm, use t = 3)', {'topo': topo},
                   ['Vincar todas as linhas azuis (vinco de ondulado: onda E regua 2 pt / canal ~4 mm; onda B regua 3 pt / canal ~7 mm; vincos que cruzam a onda - abas do fundo e do topo - com regua ~0,2 mm mais baixa). Onda VERTICAL na faca (paralela a altura).',
                    'Passar cola (PVA ou hot-melt) ou grampear a aba de emenda por dentro da Lateral direita. Secar achatada.',
                    'Abrir o tubo. Fundo, passo 1: dobrar para dentro a aba grande do Verso (a que tem a boca no meio).',
                    'Passo 2: dobrar as duas abas laterais por cima dela.',
                    'Passo 3: dobrar a aba da Frente, dobrar a lingua no vinco curto do pescoco e empurrar pela boca da aba 1 ate as orelhas passarem e travarem por dentro. Apertar o fundo para assentar.',
                    ('Colocar o produto. Topo: dobrar as 2 abas menores e depois as 2 maiores; fechar com fita no encontro.' if topo == 'encontro' else 'Colocar o produto. Topo: dobrar as 2 abas menores, depois a maior do Verso e por ultimo a maior da Frente (fica por fora); fechar com fita na borda.'),
                    'Aviso: fundo sem cola e sem fita, para ate ~3 kg em onda E e ~6 kg em onda B. Mais pesado: fundo automatico (E0035) ou passar fita no fundo tambem. O fundo nao e vedado (po e pecas miudas podem escapar pelas frestas) e a caixa nao deve ser levantada pelas abas do topo abertas.'])
    pc = Piece('caixa', 'Caixa', 'Box')
    s = R(max(4.0, 2 * t)); h2 = R(s / 2)          # fenda 2t de fundo reto entre abas vizinhas (padrao E0011)
    yh, ys = R(2 * t), R(t)                       # aba 1 (Verso) por dentro: vinco 2t acima; abas 2 (laterais) 1t; aba 3 (Frente) por fora em 0
    Hh = R(A + 2 * t + CAMADAS[topo] * t)         # 2 camadas no fundo + abas do topo
    bot = {'V': yh, 'F': 0.0, 'LE': ys, 'LD': ys}; top = {k: Hh for k in bot}
    xs, Wc, Wl, G = corpo_ondulado(pc, C, L, A, t, bot, top, chanfro_base=2.0, recuo_b=h2, recuo_t=h2)
    # ---- fundo 1-2-3 (proporcoes da E0004; folgas de ondulado) ----
    dA = R(0.70 * L); dR = R(0.45 * L); wr = R(0.40 * C); k = R(max(10, 0.15 * L)); ch = R(max(3.0, t + 1.5))
    orelha = R(max(4.5 if C >= 120 else 3.5, 2 * t))   # quanto cada orelha passa da boca (ondulado cede mais que cartao)
    gn = R(max(1.5, t / 2 + 0.5))                         # folga do pescoco por lado na boca
    we = R(wr + 2 * orelha); wn = R(wr - 2 * gn)
    dB = R(dR - max(3.0, 2 * t))                          # (banca vinco) boca 2t mais funda que o ombro da aba 3: o pescoco sobe 2 camadas
    xc = Wc / 2
    # 1 - aba grande do Verso (por dentro), com boca no meio
    a0, b0 = h2, R(Wc - 1.0)                     # (teste dos modelos) canto Verso/LE: fenda s = 1 (aba 1) + s - 1 (aba 2)
    p1 = [(a0, yh), (b0, yh), (b0, yh - dA), (xc + wr / 2, yh - dA), (xc + wr / 2, yh - dB),
          (xc - wr / 2, yh - dB), (xc - wr / 2, yh - dA), (a0, yh - dA)]
    p1 = [(R(x), R(y)) for x, y in p1]
    rr = 4.0 if t > 2 else 3.0
    pc.add('F1', 'Fundo 1', 'Bottom flap 1', 'flap', fillet(p1, {2: rr, 3: 1.5, 4: 1.5, 5: 1.5, 6: 1.5, 7: rr}), 'V', [(a0, yh), (b0, yh)], 90)
    # 2 - abas laterais (trapezio; nao invadem a faixa da boca)
    ds = R(min(0.28 * C, 0.42 * Wl - 1, (Wc - wr) / 2 - 2 - t))   # (teste dos modelos) 0,42 W: lado inclinado >= 45 graus em caixa larga e rasa
    for sid in ('LE', 'LD'):
        if sid == 'LE': x_r, su, W = xs[1], 1, Wl
        else: x_r, su, W = xs[4], -1, R(xs[4] - xs[3])
        # LD: a borda livre (lado da emenda) fica em xs[4]; a fenda h2 do lado do vinco Frente/LD fica em xs[3] + h2
        # (teste dos modelos) canto da Frente: fenda s dividida 1 (aba 3) + s - 1 (aba 2) -> furinho de canto <= 1 mm; borda livre da LD sem recuo
        u0 = R(s - 1.0) if sid == 'LE' else 0.0; u1 = R(W - (s - 1.0))
        um = R(0.55 * W)
        cm = R(ds - 2.5)
        assert u0 + 1 + cm < um - 2, 'aba lateral do fundo nao cabe (caixa estreita demais)'
        can = [(u0, 0), (u0 + 1.0, 2.5), (u0 + 1.0 + cm, ds), (um, ds), (u1, 0)]
        can = fillet(can, {3: 2.5})
        pts = [(R(x_r + su * u), R(ys - v)) for u, v in can]
        hinge = [(R(x_r + su * u0), ys), (R(x_r + su * u1), ys)]
        pc.add('F2' + sid, 'Fundo 2', 'Bottom flap 2', 'flap', pts, sid, hinge, 90)
    # 3 - aba da Frente com lingua e orelhas (por fora)
    Rf = R(Wl - dR); xa, xb = R(xs[2] + 1.0), R(xs[3] - 1.0); xm = (xs[2] + xs[3]) / 2
    p3 = [(xa, 0), (xb, 0), (xb, -Rf), (xm + we / 2, -Rf), (xm + we / 2, -(Rf + k - ch)), (xm + we / 2 - ch, -(Rf + k)),
          (xm - we / 2 + ch, -(Rf + k)), (xm - we / 2, -(Rf + k - ch)), (xm - we / 2, -Rf), (xa, -Rf)]
    p3 = [(R(x), R(y)) for x, y in p3]
    pc.add('F3', 'Fundo 3', 'Bottom flap 3', 'flap', fillet(p3, {2: rr, 5: 2.0, 6: 2.0, 9: rr}), 'F', [(xa, 0), (xb, 0)], 90)
    for sg in (1, -1):
        ra = 1.25 if t <= 2 else 1.5                    # (banca corte) furo de alivio na ponta da fenda (nao abre com montagens repetidas)
        xe_ = R(xm + sg * wn / 2)
        pc.extra_cuts.append({'pts': [(R(xm + sg * we / 2), -Rf), (R(xe_ + sg * ra), -Rf)], 'closed': False, 'nome': 'fenda da trava'})
        pc.extra_cuts.append({'pts': [(R(xe_ + ra * math.cos(2 * math.pi * i / 16)), R(-Rf + ra * math.sin(2 * math.pi * i / 16))) for i in range(16)],
                              'closed': True, 'nome': 'alivio da fenda da trava'})
    pc.vincos_extra.append({'id': 'pescoco', 'pts': [(R(xm - wn / 2), -Rf), (R(xm + wn / 2), -Rf)],
                            'nota': 'vinco curto na base da lingua (so na largura do pescoco): a lingua dobra para subir pela boca'})
    lingua = [(R(xm - we / 2), -Rf), (R(xm + we / 2), -Rf), (R(xm + we / 2), R(-(Rf + k))), (R(xm - we / 2), R(-(Rf + k)))]
    pc.no_art.append({'poly': lingua, 'motivo': 'lingua da aba 3 entra pela boca e fica por dentro', 'tipo': 'escondido_aceita_sangria'})
    pc.so_cor += ['F1', 'F2LE', 'F2LD', 'F3']
    # ---- topo ----
    _, hmin, hmaj = abas_rsc(pc, xs, Hh, t, topo)
    htop = max(hmin, hmaj)
    # aba menor da Lateral direita: na borda livre (canto da emenda) nao ha aba vizinha na faca -> sem recuo (borda reta continua)
    # (fecha o furinho de canto 2 x 3,5 mm que a emenda deixava no topo com abas sobrepostas em onda E)
    # (teste dos modelos) cantos do topo: fenda s dividida 1 (aba maior) + s - 1 (aba menor) -> furinho de canto <= 1 mm em onda E
    novo = {'TV': (1.0, 1.0), 'TF': (1.0, 1.0), 'TLE': (s - 1.0, s - 1.0), 'TLD': (s - 1.0, 0.0)}
    for pid, (ra_, rb_) in novo.items():
        p = pc.panels[pid]; xa_, xb_ = p.axis[0][0] - h2, p.axis[1][0] + h2
        mp = {R(xa_ + h2): R(xa_ + ra_), R(xb_ - h2): R(xb_ - rb_)}
        p.pts = [(mp.get(R(x), x), y) for x, y in p.pts]
        p.axis = [(mp[R(xa_ + h2)], p.axis[0][1]), (mp[R(xb_ - h2)], p.axis[1][1])]     # (banca corte) vinco vai ate a nova borda: sem pedaco de corte solto de 1-2 mm
    if topo == 'sobrepostas':   # (banca arte) TF por fora (fecha por ultimo, so cor); TV fica toda coberta
        pc.so_cor = [k_ for k_ in pc.so_cor if k_ != 'TV']
        pc.no_art.append({'poly': pc.panels['TV'].pts, 'motivo': 'aba maior do Verso fica por dentro (sob a da Frente)', 'tipo': 'escondido_aceita_sangria'})
    for kk in ('F', 'V', 'LE', 'LD'):
        pc.art.append({'panel': kk, 'up3d': (0, 1, 0), 'principal': kk == 'F'})
    # fundo em 3 camadas (aba 1 em 2t, abas 2 em t, aba 3 em 0): plano do fundo no meio (y = t), desvio t de cada camada (tol t + 0,5)
    pc.box = {'bbox': (0, Wc, ys, Hh, -Wl, 0), 'faces': ['x0', 'x1', 'y0', 'y1', 'z0', 'z1']}
    pc.checks.append(('altura vinco a vinco Frente = A + 2t + camadas do topo', Hh, A + 2 * t + CAMADAS[topo] * t, 0.01))
    pc.checks.append(('lingua da aba 3 nao passa do fundo: Rf + k <= L - 2', Rf + k, min(Rf + k, L - 2), 0.01))
    pc.checks.append(('orelhas passam da boca', (we - wr) / 2, orelha, 0.01))
    pc.checks.append(('pescoco com folga na boca', (wr - wn) / 2, gn, 0.01))
    pc.checks.append(('aba 1 + corpo da aba 3 cobrem a profundidade: dA + Rf >= L + t', max(dA + Rf, Wl), dA + Rf, 0.01))
    pc.checks.append(('abas laterais fora da faixa da boca: 2 ds + wr <= Wc - 2', min(2 * ds + wr, Wc - 2), 2 * ds + wr, 0.01))
    pc.cotas_h = [(-G, 0, '%g' % G), (0, xs[1], '%g' % Wc), (xs[1], xs[2], '%g' % Wl), (xs[2], xs[3], '%g' % Wc), (xs[3], xs[4], '%g' % R(xs[4] - xs[3]))]
    pc.cotas_v = [(-(Rf + k), 0, '%g' % R(Rf + k)), (0, Hh, '%g' % Hh), (Hh, Hh + htop, '%g' % R(htop))]
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
