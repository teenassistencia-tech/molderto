# -*- coding: utf-8 -*-
"""E0011 - Caixa de papelao ondulado normal (maleta, RSC) - FEFCO 0201; variacao abas=sobrepostas = FEFCO 0203.
4 paineis + aba de emenda (colada ou grampeada); abas de fechamento em cima e embaixo.
Papelao ondulado onda B (t = 3 mm) ou C (4 mm). C x L x A = medida interna.
Uso: python E0011_caixa_papelao_0201.py C L A [t] [--var abas=encontro|sobrepostas]"""
from molderto import Structure, Piece, R, rect, cli
from molderto_pecas import cola_recuada

CODE, SLUG = 'E0011', 'caixa_papelao_0201'
SIZES = [(200, 150, 100), (300, 200, 200), (400, 300, 250)]


def build(C, L, A, t=3.0, abas='encontro'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert C >= 80 and L >= 60 and A >= 40 and L <= C, 'minimos: C 80, L 60, A 40 mm; L <= C'
    sob = abas == 'sobrepostas'
    norma = 'FEFCO 0203 (abas externas sobrepostas)' if sob else 'FEFCO 0201'
    st = Structure(CODE, SLUG, 'Caixa de papelao (maleta, abas que se encontram)' if not sob else 'Caixa de papelao (maleta, abas sobrepostas)',
                   'Regular slotted carton (RSC)' if not sob else 'Full overlap slotted carton (FOL)', 'Papelao ondulado', norma,
                   {'C': C, 'L': L, 'A': A}, t, 'Papelao ondulado onda B (3 mm) ou C (4 mm), kraft ou branco', {'abas': abas},
                   ['Vincar todas as linhas azuis (vinco de ondulado: largura de vinco 2t). Onda VERTICAL na faca (paralela aos vincos dos paineis).',
                    'Fechar o corpo: colar (cola PVA/hot-melt) ou grampear a aba de emenda por DENTRO da Lateral direita.',
                    'Fundo: dobrar as 2 abas menores (laterais), depois as 2 abas maiores por cima; fechar com fita adesiva ' + ('na borda da aba externa (as abas maiores se sobrepoem).' if sob else 'no encontro das abas maiores.'),
                    'Colocar o produto e fechar o topo do mesmo jeito.',
                    'Formato: so corta em mesa plana (faca oscilante + roda de vinco) ou faca de grafica; nao em plotter de vinil. Acima de 400 x 300 x 250 prefira onda C ou BC.'])
    pc = Piece('caixa', 'Caixa', 'Box')
    Wc = R(C + t); Wl = R(L + t); Hh = R(A + (3 if sob else 2) * t)# 1 camada de aba menor + aba maior por cima em cada ponta
    G = R(max(30, min(40, 0.12 * A + 20)))                   # aba de emenda (30-40 mm em ondulado)
    x = [0, Wc, Wc + Wl, 2 * Wc + Wl, 2 * Wc + 2 * Wl - t]
    ids = ['V', 'LE', 'F', 'LD']
    nm = {'V': ('Verso', 'Back'), 'LE': ('Lateral esquerda', 'Left side'), 'F': ('Frente', 'Front'), 'LD': ('Lateral direita', 'Right side')}
    for i, k in enumerate(ids):
        par = None if i == 0 else ids[i - 1]
        pc.add(k, nm[k][0], nm[k][1], 'face', rect(x[i], 0, x[i + 1], Hh), par, ([(x[i], 0), (x[i], Hh)] if i else None), 90)
    ch = R(min(8.0, G * 0.3))
    gp = [(0, 2.0), (-G, 2.0 + ch), (-G, Hh - 2.0 - ch), (0, Hh - 2.0)]
    pc.add('COLA', 'Aba de emenda', 'Manufacturer joint', 'glue', gp, 'V', [(0, 2.0), (0, Hh - 2.0)], 90)
    gc = cola_recuada(gp, [(0, 2.0), (0, Hh - 2.0)], R(t + 1.0))   # cola comeca depois da espessura do painel que encosta
    pc.glue.append({'panel': 'COLA', 'target': 'LD', 'poly': gc, 'lado': 'frente', 'nota': 'cola ou grampo; gruda por dentro da Lateral direita (lado impresso da aba sem verniz)'})
    pc.no_art.append({'poly': gc, 'motivo': 'emenda (cola/grampo)', 'tipo': 'proibido'})
    # abas: fenda entre abas vizinhas = s (largura) com fundo em V a 135 graus (nao rasga); abas menores L/2, maiores L/2 ou L
    s = R(max(4.0, 2 * t)); c = 0.0            # (rodada 3) fenda 2t (6 mm na onda B), fundo reto no vinco
    hmin = R(Wl / 2)                                           # abas menores (laterais) se encontram no meio (ficam por baixo)
    hmaj = R(Wl - t) if sob else R(Wl / 2 - 1.0)              # 0203: abas maiores cobrem toda a largura; 0201: vao de 2 mm no encontro
    for k, i in zip(ids, range(4)):
        xa, xb = x[i], x[i + 1]
        h = hmaj if k in ('V', 'F') else hmin
        a0 = R(xa + s / 2)
        b0 = R(xb - s / 2)
        for suf, y0, sg, nome in (('T', Hh, 1, ('Aba do topo', 'Top flap')), ('B', 0.0, -1, ('Aba do fundo', 'Bottom flap'))):
            pts = [(a0, y0), (b0, y0), (b0, R(y0 + sg * h)), (a0, R(y0 + sg * h))]
            role = 'flap'
            pc.add(suf + k, nome[0] + (' maior' if k in ('V', 'F') else ' menor'), nome[1] + (' (major)' if k in ('V', 'F') else ' (minor)'), role,
                   [(R(px), R(py)) for px, py in pts], k, [(a0, y0), (b0, y0)], 90)
    pc.so_cor += ['TF', 'TV', 'BF', 'BV']
    pc.no_art += [{'poly': pc.panels[k].pts, 'motivo': 'aba interna (menor) fica escondida sob as maiores', 'tipo': 'escondido_aceita_sangria'} for k in ('TLE', 'TLD', 'BLE', 'BLD')]
    for k in ids:
        pc.art.append({'panel': k, 'up3d': (0, 1, 0), 'principal': k == 'F'})
    pc.box = {'bbox': (0, Wc, 0, Hh, -Wl, 0), 'faces': ['x0', 'x1', 'y0', 'y1', 'z0', 'z1']}
    pc.checks += [('vinco a vinco C = C + t', Wc, C + t, 0.01), ('vinco a vinco L = L + t', Wl, L + t, 0.01),
                  ('altura vinco a vinco = A + 2t (0203: A + 3t, 3 camadas de aba)', Hh, A + (3 if sob else 2) * t, 0.01),
                  ('abas menores = (L + t)/2', hmin, (L + t) / 2, 0.01),
                  ('largura planificada = G + 2(C+t) + 2(L+t) - t', x[4] + G, G + 2 * Wc + 2 * Wl - t, 0.01),
                  ('altura planificada = altura + 2 x maior aba', pc.bounds()[3] - pc.bounds()[1], Hh + 2 * max(hmaj, hmin), 0.01)]
    pc.cotas_h = [(-G, 0, '%g' % G), (0, x[1], '%g' % Wc), (x[1], x[2], '%g' % Wl), (x[2], x[3], '%g' % Wc), (x[3], x[4], '%g' % (x[4] - x[3]))]
    pc.cotas_v = [(-hmin, 0, '%g' % hmin), (0, Hh, '%g' % Hh), (Hh, Hh + hmaj, '%g' % hmaj)]
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
