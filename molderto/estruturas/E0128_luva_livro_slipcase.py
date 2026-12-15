# -*- coding: utf-8 -*-
"""E0128 - Luva estojo para livro (slipcase): 5 lados fechados e 1 lado aberto, por onde o livro entra e a lombada fica a vista. Cartao 300 a 400 g.
Peca unica: Frente + Lado fechado + Verso; topo e base com aba externa (Frente) colada sobre a aba interna (Verso), largura inteira,
e aba de canto do Lado fechado colada ENTRE as duas (L >= 20): por dentro so a aba interna lisa, o livro nao enrosca. Meia-lua de dedo opcional nas 2 bordas da abertura.
C x L x A = espaco interno: C = profundidade (largura da capa do livro), L = espessura do livro ou da colecao, A = altura.
Folga sobre o produto: +1 a +2 mm em cada medida.
Uso: python E0128_luva_livro_slipcase.py C L A [t] [--var dedo=sim|nao]"""
import math
from molderto import Structure, Piece, R, rect, fillet, cli

CODE, SLUG = 'E0128', 'luva_livro_slipcase'
SIZES = [(137, 16, 192), (142, 30, 212), (165, 80, 235, 0.6)]


def _com_dedo(x, sx, y0, y1, xo, ym, r, rr=2.0):
    """Painel retangular com meia-lua raio r na borda aberta x (sx = +1: material para a direita). Arcos verdadeiros em passo ~1 mm, quinas R2 tangentes."""
    h = math.sqrt((r + rr) ** 2 - rr ** 2); a = math.atan2(h, rr)          # centro da quina: (rr, h); direcao centro do dedo -> centro da quina
    def arc(cx, cy, q, a0, a1):
        n = max(3, int(round(abs(a1 - a0) * q / 1.0)))
        return [(cx + q * math.cos(a0 + (a1 - a0) * k / n), cy + q * math.sin(a0 + (a1 - a0) * k / n)) for k in range(n + 1)]
    q = arc(rr, h, rr, math.pi, math.pi + a) + arc(0.0, 0.0, r, a, -a)[1:-1] + arc(rr, -h, rr, math.pi - a, math.pi)      # de cima para baixo
    return [(x, y0), (xo, y0), (xo, y1), (x, y1)] + [(R(x + sx * u), R(ym + v)) for u, v in q]


def build(C, L, A, t=0.45, dedo='sim'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert dedo in ('sim', 'nao'), 'dedo = sim ou nao'
    assert 60 <= C <= 330, 'profundidade C de 60 a 330 mm'
    assert 10 <= L <= 100, 'espessura L de 10 a 100 mm (acima disso usar cartonagem ou micro-ondulado)'
    assert 80 <= A <= 360, 'altura A de 80 a 360 mm'
    assert 0.3 <= t <= 0.7, 'cartao de 0,3 a 0,7 mm (250 a 450 g)'
    po = L >= 20.0                                   # aba de canto so quando ha largura para ela
    Lp = R(L + t); Cp = R(C + t / 2)                 # vinco a vinco do lado fechado; vinco ate a borda aberta
    # alturas (camadas no topo/base, de dentro para fora: aba interna do Verso, aba de canto, aba externa da Frente)
    e = t if po else 0.0
    yV0, yV1 = 0.0, R(A + t)                         # Verso = vinco da aba interna
    yF0, yF1 = R(-e - t), R(A + t + e + t)           # Frente = vinco da aba externa
    yD0, yD1 = (R(-t), R(A + 2 * t)) if po else (yV0, yV1)   # sem aba de canto: passa ao lado da aba interna e chega a 0,5 t da aba externa (sem fresta)
    Li = R(L - 0.5); Lo = R(L + t - 1.0)             # aba interna para 0,5 mm antes da Frente; externa para ~1 mm antes da face do Verso
    x1, x2, x3 = Cp, R(Cp + Lp), R(2 * Cp + Lp)
    ym = R((yV0 + yV1) / 2)
    st = Structure(CODE, SLUG, 'Luva estojo para livro (slipcase)', 'Book slipcase (one side open)', 'Formatos especiais',
                   'slipcase / estojo: 3 paredes em tira (Frente, Lado fechado, Verso), 1 lado aberto; topo e base colados (aba externa da Frente sobre aba interna do Verso; com L >= 20, aba de canto do Lado fechado entre as duas)',
                   {'C': C, 'L': L, 'A': A}, t, ('Cartao triplex ou duplex 350 g (300 a 400 g)' if L <= 50 else 'Cartao triplex 400 a 450 g (colecao pesada: t de 0,6 a 0,7 mm)'), {'dedo': dedo},
                   ['Cortar e vincar (fibra do cartao no sentido da altura A). Virar com a impressao para baixo e marcar todas as dobras para dentro.',
                    'Levantar o Lado fechado e o Verso ate formar um U em volta de um calco de %g x %g x %g mm (ou do proprio livro embrulhado em plastico).' % (C - 0.5, L - 0.5, A - 0.5),
                    'Dobrar as abas internas do Verso (topo e base) sobre o calco e passar cola no lado de fora delas (faixa verde).'] +
                   (['Dobrar as 2 abas de canto do Lado fechado POR CIMA das abas internas, apertar e passar cola no lado de fora delas.'] if po else []) +
                   ['Dobrar por cima as abas externas da Frente, alinhar a borda da abertura e prensar 1 minuto.',
                    'Esperar a cola secar com o calco dentro. O livro entra pelo lado aberto com a lombada a vista.'])
    pc = Piece('luva', 'Luva estojo', 'Slipcase')
    rd = float(round(max(9.0, min(16.0, 0.07 * A))))  # meia-lua de dedo
    cF, cV = rect(0, yF0, x1, yF1), rect(x2, yV0, x3, yV1)
    pF = _com_dedo(0.0, 1, yF0, yF1, x1, ym, rd) if dedo == 'sim' else cF
    pV = _com_dedo(x3, -1, yV0, yV1, x2, ym, rd) if dedo == 'sim' else cV
    pc.add('F', 'Frente', 'Front', 'face', pF, cover=cF)
    pc.add('D', 'Lado fechado', 'Closed side', 'face', rect(x1, yD0, x2, yD1), 'F', [(x1, yD0), (x1, yD1)], 90)
    pc.add('V', 'Verso', 'Back', 'face', pV, 'D', [(x2, yV0), (x2, yV1)], 90, cover=cV)
    pc.panels['D'].label_dy = pc.panels['F'].label_dy = R(0.22 * A)            # nome longe da seta
    Dd = R(min(0.4 * C, max(14.0, min(0.6 * L, 35.0)))) if po else 0.0
    for s, y_f, y_v, y_d, n_pt, n_en, kf, kv, kd in ((1, yF1, yV1, yD1, 'do topo', 'top', 'TF', 'TV', 'TD'), (-1, yF0, yV0, yD0, 'da base', 'bottom', 'BF', 'BV', 'BD')):
        P = lambda pts, y: [(R(x), R(y + s * d)) for x, d in pts]
        # aba externa: rente a borda aberta (linha reta com a Frente); do lado fechado afasta 0,5 mm
        pc.add(kf, 'Topo' if s > 0 else 'Base', 'Top' if s > 0 else 'Bottom', 'face',
               P(fillet([(0, 0), (x1, 0), (x1 - 0.5, 3.0), (x1 - 0.5, Lo), (0, Lo)], {3: 2.0, 4: 2.0}), y_f), 'F', [(0, y_f), (x1, y_f)], 90,
               cover=rect(0, min(y_f, y_f + s * Lp), x1, max(y_f, y_f + s * Lp)))
        # aba interna: recua 1,5 mm da abertura (nao aparece a borda dupla) e 1,5 mm do lado fechado
        q = 3.0
        pc.add(kv, 'Aba interna %s' % n_pt, 'Inner %s flap' % n_en, 'glue',
               P(fillet([(x2, 0), (x3, 0), (x3 - 1.5, q), (x3 - 1.5, Li), (x2 + 1.5, Li), (x2 + 1.5, q)], {3: 2.0, 4: 2.0}), y_v), 'V', [(x2, y_v), (x3, y_v)], 90)
        gp = P([(x2 + 4.5, 3.0), (x3 - 3.0, 3.0), (x3 - 3.0, Li - 2.0), (x2 + 4.5, Li - 2.0)], y_v)
        pc.glue.append({'panel': kv, 'target': kf, 'poly': gp, 'lado': 'frente', 'nota': 'cola no lado impresso da aba interna (sem tinta/verniz); gruda no verso da aba externa' + (' e, perto do lado fechado, no verso da aba de canto' if po else '')})
        pc.no_art.append({'poly': gp, 'motivo': 'cola', 'tipo': 'proibido'})
        if po:
            b0 = 0.0; ch = 4.0; tp = R(0.12 * (Dd - ch))
            D_ = [(x1 + b0, 0), (x2 - b0, 0), (x2 - b0 - 3.7, ch), (x2 - b0 - 3.7 - tp, Dd), (x1 + b0 + 3.7 + tp, Dd), (x1 + b0 + 3.7, ch)]
            pc.add(kd, 'Aba de canto %s' % n_pt, 'Corner %s flap' % n_en, 'glue', P(fillet(D_, {3: 2.0, 4: 2.0}), y_d), 'D', [(R(x1 + b0), y_d), (R(x2 - b0), y_d)], 90)
            w = b0 + 3.7 + tp + 2.0
            gd = P([(x1 + w, 4.0), (x2 - w, 4.0), (x2 - w, Dd - 3.0), (x1 + w, Dd - 3.0)], y_d)
            pc.glue.append({'panel': kd, 'target': kf, 'poly': gd, 'lado': 'frente', 'nota': 'cola no lado impresso da aba de canto; gruda no verso da aba externa (por baixo ela gruda na cola da aba interna)'})
            pc.no_art.append({'poly': gd, 'motivo': 'cola', 'tipo': 'proibido'})
    pc.so_cor += ['TV', 'BV']
    pc.so_cor_info = {k: {'cor_de': 'V', 'visivel': rect(x2, min(y, y + s * 1.5), x3, max(y, y + s * 1.5)),
                          'regra_cor': 'so a faixa de ate 1,5 mm junto ao vinco aparece (a aba externa termina ~1 mm antes), na cor do Verso'} for k, y, s in (('TV', yV1, 1), ('BV', yV0, -1))}
    if po:
        pc.so_cor += ['TD', 'BD']
        pc.so_cor_info.update({k: {'cor_de': 'D', 'visivel': rect(x1, min(y, y + s * 1.0), x2, max(y, y + s * 1.0)),
                                   'regra_cor': 'so a faixa de ate 1 mm junto ao vinco aparece, na cor do Lado fechado'} for k, y, s in (('TD', yD1, 1), ('BD', yD0, -1))})
    wl = x1 - 2 * (rd + 4.0 if dedo == 'sim' else 6.0); hl = min(wl, yF1 - yF0 - 12.0)           # logo no centro da Frente, fora da meia-lua
    alogo = rect(R(x1 / 2 - wl / 2), R(ym - hl / 2), R(x1 / 2 + wl / 2), R(ym + hl / 2))
    pc.art.append({'panel': 'F', 'up3d': (0, 1, 0), 'principal': True, 'area_logo': alogo, 'nota': 'FRENTE: capa da colecao/logo. Abertura na borda ESQUERDA (a lombada do livro fica a vista a esquerda)'})
    pc.art.append({'panel': 'D', 'up3d': (0, 1, 0), 'nota': 'LADO FECHADO (oposto a lombada do livro): titulo, volume ou cor' + (' (estreito: so cor)' if L < 15 else ' (titulo girado 90 graus)' if L < 40 else '')})
    pc.art.append({'panel': 'V', 'up3d': (0, 1, 0), 'nota': 'VERSO: sinopse, codigo de barras, ISBN'})
    pc.art.append({'panel': 'TF', 'up3d': (0, 0, -1), 'nota': 'TOPO: cor ou titulo curto; de pe para quem olha de frente' + ('' if L >= 25 else ' (faixa estreita: preferir so cor)') + '. Evitar desenho continuo no encontro com o Verso e o Lado fechado'})
    pc.art.append({'panel': 'BF', 'up3d': (0, 0, 1), 'nota': 'BASE: so cor, codigo ou creditos'})
    pc.box = {'bbox': (0, x1, yD0, yD1, -Lp, 0), 'faces': ['x1', 'y0', 'y1', 'z0', 'z1']}
    pc.checks += [('profundidade interna = C', R(x1 - t / 2), C, 0.01), ('espessura interna = L', R(x2 - x1 - t), L, 0.01),
                  ('altura interna (entre as abas internas) = A', R(yV1 - yV0 - t), A, 0.01),
                  ('Frente %d t mais alta que o Verso em cada ponta' % (2 if po else 1), R(yF1 - yV1), R((2 if po else 1) * t), 0.01),
                  ('aba interna nao bate na Frente (folga 0,5 a 1 mm)', R(L + t / 2 - Li), R(0.5 + t / 2), 0.01),
                  ('faixa do Verso a vista no topo <= 1,5 mm', min(R(L + 1.5 * t - Lo), 1.5), R(L + 1.5 * t - Lo), 0.01)]
    st.params.update({'produto_cabe_ate': '%g x %g x %g mm (largura da capa x espessura x altura), com 1 mm de folga em cada medida' % (C - 1, L - 1, A - 1),
                      'medida_externa_mm': '%g x %g x %g' % (R(C + t), R(L + 2 * t), R(A + (6 if po else 4) * t)),
                      'abertura': 'lado esquerdo da Frente', 'ordem_dobra': ['D', 'V'] + ['TV', 'BV'] + (['TD', 'BD'] if po else []) + ['TF', 'BF'],
                      'meia_lua_raio_mm': rd if dedo == 'sim' else 0})
    if L > 50 and t < 0.6: st.params['avisos'] = ['Espessura acima de 50 mm: usar cartao de 0,6 a 0,7 mm (400 a 450 g) por causa do peso']
    pc.cotas_h = [(0, x1, '%.1f' % x1), (x1, x2, '%.1f' % Lp), (x2, x3, '%.1f' % Cp)]
    pc.cotas_v = [(R(yF0 - Lo), yF0, '%.1f' % Lo), (yF0, yF1, '%.1f' % R(yF1 - yF0)), (yF1, R(yF1 + Lo), '%.1f' % Lo)]
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
