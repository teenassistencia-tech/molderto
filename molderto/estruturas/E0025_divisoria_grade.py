# -*- coding: utf-8 -*-
"""E0025 - Divisoria em grade (colmeia) de tiras encaixadas, sem cola. Cartao grosso ou micro-ondulado.
Vai dentro de uma caixa (E0011, E0015, E0021, E0002...) para separar garrafas, potes, velas, doces, frascos, enfeites.
C x L x A = medida INTERNA da caixa (A = altura da divisoria). grade = colunas x linhas (celulas).
Uso: python E0025_divisoria_grade.py C L A [t] [--var grade=auto|3x2|4x3]"""
from molderto import Structure, Piece, R, rect, fillet, cli

CODE, SLUG = 'E0025', 'divisoria_grade'
SIZES = [(120, 80, 50), (200, 150, 80), (300, 200, 120)]


def _fundo(xa, xb, y, sg, n=8):
    """Fundo semicircular da fenda (R = w/2): de (xa, y - sg*r) contornando ate (xb, y - sg*r). sg=+1 fenda aberta por baixo (fundo em cima)."""
    import math
    r = abs(xb - xa) / 2; cx = (xa + xb) / 2; cy = y - sg * r
    a0 = math.pi if xa < xb else 0.0
    out = []
    for k in range(n + 1):
        a = a0 - (math.pi * k / n) * (1 if xa < xb else -1) * (1 if sg > 0 else -1) * (1 if xa < xb else 1)
        out.append((R(cx + r * math.cos(a)), R(cy + sg * r * abs(math.sin(a)))))
    return out


def _tira(pid, pt, en, comp, H, posicoes, w, de_cima):
    """Tira com fendas (largura w, ate a metade da altura + 0,5) abrindo por cima (de_cima) ou por baixo; entrada com chanfro de 1 mm."""
    pc = Piece(pid, pt, en)
    hs = R(H / 2 + 0.5) if de_cima else R(H / 2 - 0.5)
    pts = [(0, 0)]
    if not de_cima:
        for x in posicoes:
            a, b = R(x - w / 2), R(x + w / 2)
            pts += [(R(a - 1.0), 0), (a, 1.0)] + _fundo(a, b, hs, +1) + [(b, 1.0), (R(b + 1.0), 0)]
    pts += [(comp, 0), (comp, H)]
    if de_cima:
        for x in sorted(posicoes, reverse=True):
            a, b = R(x - w / 2), R(x + w / 2)
            pts += [(R(b + 1.0), H), (b, R(H - 1.0))] + _fundo(b, a, R(H - hs), -1) + [(a, R(H - 1.0)), (R(a - 1.0), H)]
    pts += [(0, H)]
    n = len(pts)
    rad = {0: 1.5, n - 1: 1.5}
    rad[pts.index((comp, 0))] = 1.5; rad[pts.index((comp, H))] = 1.5
    pc.add('T', pt, en, 'face', fillet(pts, rad), cover=rect(0, 0, comp, H))
    pc.box = {'bbox': (0, comp, 0, H, 0, 0), 'faces': ['z0']}
    pc.so_cor.append('T')     # (rodada 5, arte) tira interna: so cor/padrao, impressa de um lado so (metade das celulas mostra o verso cru)
    for x in posicoes:
        y0, y1 = (H - hs, H) if de_cima else (0, hs)
        pc.no_art.append({'poly': rect(x - w / 2 - 1.5, y0, x + w / 2 + 1.5, y1), 'motivo': 'fenda de encaixe (cor pode passar, sem texto)', 'tipo': 'evitar_texto'})
    pc.cotas_h = [(0, comp, '%g' % comp)]
    pc.cotas_v = [(0, H, '%g' % H)]
    return pc, hs


def build(C, L, A, t=0.5, grade='auto'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert C >= 60 and L >= 50 and A >= 25, 'minimos: C 60, L 50, A 25 mm'
    if grade == 'auto':
        nx, ny = max(2, round(C / 55)), max(2, round(L / 55))
    else:
        nx, ny = map(int, grade.lower().split('x'))
    assert nx >= 1 and ny >= 1 and nx * ny >= 2, 'grade minima 2 celulas'
    lx = R(C - 1.0); ly = R(L - 1.0); H = R(A - 1.0)      # 0,5 mm de folga de cada lado; 1 mm abaixo da borda da caixa
    w = R(max(1.5, t + 1.0))                              # (rodada 5, corte) fenda = max(1,5; t + 1,0) com fundo redondo: viavel em faca de aco e plotter
    px = [R(lx * i / nx) for i in range(1, nx)]          # onde as tiras transversais cruzam a tira longa
    py = [R(ly * j / ny) for j in range(1, ny)]
    cel = (R((C - (nx - 1) * t) / nx), R((L - (ny - 1) * t) / ny))
    assert min(cel) >= 20, 'celula menor que 20 mm'
    st = Structure(CODE, SLUG, 'Divisória em grade (colmeia) sem cola', 'Interlocking grid partition (glueless)', 'Formatos especiais',
                   'divisoria de tiras encaixadas (partition / grade)',
                   {'C': C, 'L': L, 'A': A}, t, 'Cartao 400 g / duplex grosso (t 0,5) ou micro-ondulado E (passar t = 1,5)',
                   {'grade': '%dx%d' % (nx, ny)},
                   ['Cortar %d tira(s) longa(s) (fendas por cima) e %d tira(s) curta(s) (fendas por baixo).' % (ny - 1, nx - 1),
                    'Encaixar fenda com fenda, em cruz, ate as bordas de cima ficarem no mesmo nivel.',
                    'Colocar a grade pronta dentro da caixa. Celula util aprox. %g x %g mm.' % cel] +
                   (['Divisoria alta ou comprida (A > 80 ou C > 250): usar micro-ondulado (t = 1,5), onda na vertical, para nao envergar.'] if (A > 80 or C > 250) and t < 1 else []))
    pieces = []
    if ny > 1:
        pa, hsa = _tira('tira_longa', 'Tira longa (x%d)' % (ny - 1), 'Long strip (x%d)' % (ny - 1), lx, H, px, w, True)
        pieces.append(pa)
    if nx > 1:
        pb, hsb = _tira('tira_curta', 'Tira curta (x%d)' % (nx - 1), 'Short strip (x%d)' % (nx - 1), ly, H, py, w, False)
        pieces.append(pb)
    for pc in pieces:
        pc.checks.append(('tira = medida interna - 1 mm', pc.bounds()[2] - pc.bounds()[0], (lx if pc.id == 'tira_longa' else ly), 0.01))
        pc.checks.append(('altura = A - 1', pc.bounds()[3] - pc.bounds()[1], H, 0.01))
    if ny > 1 and nx > 1:
        pieces[0].checks.append(('fenda de cima + fenda de baixo = altura (bordas niveladas)', hsa + hsb, H, 0.01))
        pieces[0].checks.append(('fenda = max(1,5; t + 1,0)', w, max(1.5, t + 1.0), 0.01))
    st.pieces.extend(pieces)
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
