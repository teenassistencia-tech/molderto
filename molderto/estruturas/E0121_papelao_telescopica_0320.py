# -*- coding: utf-8 -*-
"""E0121 - Caixa de papelao telescopica de 2 meias-maletas (FEFCO 0320, full telescope half slotted - FTHS).
2 pecas FEFCO 0200 (molderto_rsc.rsc, geometria aprovada da E0011/E0015): FUNDO com abas so embaixo (interna C x L x A)
e TAMPA com abas so em cima, maior, que veste o fundo por fora ate a mesa (tampa=total) ou em parte (tampa=altura em mm).
Uso: frutas/legumes, calcados, eletro, arquivo, mudanca. Onda B t = 3 mm (C 4 mm nas grandes). Onda E (t < 2,5) fica para quando rsc() dividir a fenda de canto (fila da biblioteca, como na E0120).
C x L x A = interna do FUNDO. Vao da tampa: C + 3t + folga (fundo por fora C + 2t + emenda colada por dentro da tampa t) e L + 2t + folga.
Uso: python E0121_papelao_telescopica_0320.py C L A [t] [--var tampa=total|altura_em_mm] [--var abas=encontro|sobrepostas]"""
import types
from molderto import Structure, R, rect, cli
from molderto_rsc import rsc

CODE, SLUG = 'E0121', 'papelao_telescopica_0320'
SIZES = [(250, 160, 100), (330, 200, 120), (400, 300, 250)]


def build(C, L, A, t=3.0, tampa='total', abas='encontro'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert abas in ('encontro', 'sobrepostas'), 'abas = encontro ou sobrepostas'
    assert 2.5 <= t <= 7.0, 'espessura 2,5 a 7 mm (onda B, C ou BC); onda E ainda nao (fenda de canto do rsc)'
    assert 100 <= C <= 700 and 80 <= L <= C and 60 <= A <= 500, 'limites: C 100 a 700, L 80 a C, A 60 a 500 mm'
    # (banca vinco r1) tampa total encosta na mesa: o fundo por fora mede A + t (encontro) / A + 1,5t (sobrepostas) + a dobra das abas;
    # altura interna da tampa = essa altura - 1 mm (a tampa fica 0 a 1,5 mm acima da mesa e as 2 paredes trabalham no empilhamento)
    Atot = R(A + (1.5 if abas == 'sobrepostas' else 1.0) * t - 1.0)
    At = Atot if tampa == 'total' else R(float(tampa))
    assert 40 <= At <= Atot, 'altura da tampa entre 40 mm e %g mm (tampa=total)' % Atot
    folga = R(round(max(2.0, 1.3 * t) * 2) / 2)        # mesma folga da E0018 (bojo de canto + tolerancia do vinco de ondulado)
    Ct = R(C + 3 * t + folga); Lt = R(L + 2 * t + folga)
    norma = 'FEFCO 0320 (full telescope half slotted)' + ('' if tampa == 'total' else ' com tampa parcial')
    st = Structure(CODE, SLUG, 'Caixa de papelao telescopica (tampa e fundo de abas, FEFCO 0320)',
                   'Full telescope half slotted box (FEFCO 0320)', 'Papelao ondulado', norma,
                   {'C': C, 'L': L, 'A': A, 'altura_tampa': At, 'tampa_C_interna': Ct, 'tampa_L_interna': Lt, 'folga_total': folga}, t,
                   'Papelao ondulado onda B (3 mm); acima de 15 kg ou A > 300: onda C (4 mm) ou BC (7 mm)',
                   {'tampa': tampa, 'abas': abas},
                   ['Vincar todas as linhas azuis das DUAS pecas (vinco de ondulado). Onda VERTICAL na faca (paralela aos vincos dos paineis = em pe nas paredes).',
                    'FUNDO: fechar o corpo colando (PVA/hot-melt) ou grampeando a aba de emenda por DENTRO da Lateral direita. Dobrar as 2 abas menores do fundo, '
                    'depois as 2 maiores por cima' + (' (a da Frente por fora)' if abas == 'sobrepostas' else '') + '; fechar com fita adesiva (ou cola nas maiores).',
                    'TAMPA: montar igual (emenda por dentro da Lateral direita) e fechar as abas do TOPO: menores primeiro, maiores por cima'
                    + (' (a da Frente por fora = lado da logo)' if abas == 'sobrepostas' else '') + '; fita ou cola. A tampa e a peca MAIOR.',
                    'Encher o fundo e vestir a tampa de boca para baixo (Frente da tampa sobre a Frente do fundo).'
                    + (' Com tampa total ela encosta (0 a 1,5 mm) na mesa: tampa e fundo trabalham juntos no empilhamento.' if tampa == 'total' else
                       ' Tampa parcial: cobre %g mm do alto do fundo.' % At),
                    'Fechamento: por gravidade (empilhar) ou 2 tiras de fita na vertical prendendo tampa e fundo; para frutas, recortar respiros so com pedido (fora desta faca).',
                    'Formato: so corta em mesa plana (faca oscilante + roda de vinco) ou faca de grafica; nao em plotter de vinil.'])
    # ---------- FUNDO (0200, abas embaixo) ----------
    f, mf = rsc(C, L, A, t, topo='nenhuma', fundo=abas)
    f.id, f.pt, f.en = 'fundo', 'Fundo', 'Base'
    for k in ('V', 'LE', 'F', 'LD'):
        p = f.panels[k]; p.pt = p.pt + ' (fundo)'; p.en = p.en + ' (base)'
    Hh = mf['Hh']; Wc = mf['Wc']; Wl = mf['Wl']
    x = [0, Wc, Wc + Wl, 2 * Wc + Wl, 2 * Wc + 2 * Wl - t]
    vis = R(Hh - At)                                    # faixa das paredes do fundo que fica de fora (junto da mesa)
    novas = []
    for i, k in enumerate(('V', 'LE', 'F', 'LD')):
        a = next(a for a in f.art if a['panel'] == k)
        a['principal'] = False
        if vis < 12:
            f.no_art.append({'poly': f.panels[k].pts, 'motivo': 'parede do fundo coberta pela tampa (aparece so com a tampa aberta)', 'tipo': 'escondido_aceita_sangria'})
            continue
        x0 = x[i] + (t if k == 'LD' else 0); x1 = x[i + 1]
        f.no_art.append({'poly': rect(x[i], vis, x1, Hh), 'motivo': 'coberta pela tampa (so cor)', 'tipo': 'evitar_texto'})
        a['visivel'] = rect(x[i], 0, x1, vis)
        a['nota'] = 'so a faixa de %g mm junto da base fica visivel com a tampa' % vis
        novas.append(a)
    f.art = novas
    # ---------- TAMPA (0200 invertida, abas em cima) ----------
    tp, mt = rsc(Ct, Lt, At, t, topo=abas, fundo='nenhuma')
    tp.id, tp.pt, tp.en = 'tampa', 'Tampa', 'Lid'
    for k in tp.panels.values():
        if k.role == 'face': k.pt = k.pt + ' (tampa)'; k.en = k.en + ' (lid)'
    for a in tp.art:
        a['principal'] = (a['panel'] == 'F')
    if abas == 'sobrepostas':                            # aba maior da Frente fecha por fora e cobre o topo inteiro: face do topo da tampa
        for a in tp.art: a['principal'] = False          # (banca arte r1) numa telescopica o topo e a face mais vista
        tp.art.append({'panel': 'TF', 'up3d': (0, 0, 1), 'principal': True,
                       'nota': 'topo da tampa (aba maior da Frente, fecha por FORA): logo/nome aqui; a borda da aba do Verso por baixo pode marcar no ondulado: evite texto fino junto do vinco do Verso'})
        tp.no_art.append({'poly': tp.panels['TV'].pts, 'motivo': 'aba maior do Verso fica por baixo da aba da Frente', 'tipo': 'escondido_aceita_sangria'})
        tp.so_cor = [k for k in tp.so_cor if k not in ('TF', 'TV')]
        q = tp.panels['TF'].pts; ys = [p[1] for p in q]; xs = [p[0] for p in q]
        tp.no_art.append({'poly': rect(min(xs), R(max(ys) - 10.0), max(xs), max(ys)), 'motivo': 'ponta da aba da Frente sobre o vinco do Verso: a borda da aba de baixo marca no ondulado (evite texto fino)', 'tipo': 'evitar_texto'})
        # (banca arte r1) fundo sobreposto: a aba maior do Verso fica por baixo da da Frente
        f.so_cor = [k for k in f.so_cor if k != 'BV']
        f.no_art.append({'poly': f.panels['BV'].pts, 'motivo': 'aba maior do Verso fica por baixo da aba da Frente', 'tipo': 'escondido_aceita_sangria'})
    tp.checks += [('vao da tampa no comprimento = fundo por fora (C + 2t) + emenda da tampa (t) + folga', Ct, C + 3 * t + folga, 0.01),
                  ('vao da tampa na largura = fundo por fora (L + 2t) + folga', Lt, L + 2 * t + folga, 0.01),
                  ('altura interna da tampa <= altura do fundo por fora - 1 mm', At <= Atot, True, 0)]
    f.checks.append(('fundo sem abas no topo (FEFCO 0200)', all(not k.startswith('T') for k in f.panels), True, 0))
    st.params['folha_tampa_mm'] = '%.0f x %.0f' % (tp.bounds()[2] - tp.bounds()[0], tp.bounds()[3] - tp.bounds()[1])
    st.params['folha_fundo_mm'] = '%.0f x %.0f' % (f.bounds()[2] - f.bounds()[0], f.bounds()[3] - f.bounds()[1])
    st.pieces += [tp, f]
    st.layout = types.MethodType(_layout, st)
    return st


def _layout(self, gap=34):
    """(banca corte r1) tampa EMPILHADA sobre o fundo (eixo Y; 34 mm entre as pecas = espaco das cotas, que ficam FORA da faca; na chapa de producao o faquista aproxima para 8-10 mm): faca com a largura da maior peca."""
    y = 0.0
    for pc in self.pieces:
        pc.orient_axes()
        b = pc.bounds(); pc.translate(-b[0], y - b[1])
        y = pc.bounds()[3] + gap
    bb = [pc.bounds() for pc in self.pieces]
    self.params['folha_total_mm'] = '%.0f x %.0f' % (max(b[2] for b in bb) - min(b[0] for b in bb), max(b[3] for b in bb) - min(b[1] for b in bb))


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
