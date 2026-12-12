# -*- coding: utf-8 -*-
"""E0025 - Divisoria em grade (colmeia) de tiras encaixadas, sem cola. Cartao grosso ou micro-ondulado.
Vai dentro de uma caixa (E0011, E0015, E0021, E0002...) para separar garrafas, potes, velas, doces, frascos, enfeites.
C x L x A = medida INTERNA da caixa (A = altura da divisoria). grade = colunas x linhas (celulas).
Revisao 12/12/2026: cada fenda H/2 + 0,5 (cartao) ou H/2 + 1 (ondulado t >= 1), regra da E0105 (fundos redondos nao travam o cruzamento); "CORTAR N" no nome + parametros.copias.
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


def _folga_fenda(t, w):
    """(revisao 12/12/2026, licao E0105) folga e de CADA fenda alem de H/2 e a interferencia dos 2 fundos redondos.
    O fundo redondo (R = w/2) desce d = R - sqrt(R^2 - t^2/4) na borda da outra tira: com as 2 fendas somando H, os fundos se
    batem 2d (0,09 mm em cartao 0,5; 0,5 mm em micro-ondulado 1,5; 1,35 mm em onda B 3,0) e uma tira sobe do fundo da caixa.
    e = 0,5 (cartao, t < 1) ou 1,0 (ondulado): soma H + 1 / H + 2; as bordas de cima nivelam pelo FUNDO da caixa (as 2 tiras tem altura H)."""
    import math
    r = w / 2.0
    d = r - math.sqrt(max(0.0, r * r - t * t / 4.0))
    e = 0.5 if t < 1.0 else 1.0
    return e, d


def _tira(pid, pt, en, comp, H, posicoes, w, de_cima, e=0.5):
    """Tira com fendas (largura w, ate H/2 + e) abrindo por cima (de_cima) ou por baixo; entrada com chanfro de 1 mm."""
    pc = Piece(pid, pt, en)
    hs = R(H / 2 + e)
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
    # (12/12 3h17, banca arte/corte) nome no maior vao entre fendas, na ponte sem corte (nao sai da faca nem cai na fenda)
    p_ = pc.panels['T']; pg = p_.poly
    bordas = [3.0] + sorted(v for x in posicoes for v in (x - w / 2 - 2.5, x + w / 2 + 2.5)) + [comp - 3.0]
    vaos = [(bordas[k], bordas[k + 1]) for k in range(0, len(bordas), 2)]
    va = max(vaos, key=lambda v: v[1] - v[0])
    hs_ = R(H / 2 + e)
    ty = (H - hs_) / 2 if de_cima else (hs_ + (H - hs_) / 2) if posicoes else H / 2
    p_.label_rel = (R((va[0] + va[1]) / 2), R(ty)); p_.label_w = R(va[1] - va[0] - 4.0); p_.label_norot = True
    # nome curto se o completo nao cabe no vao (fonte 3 mm no SVG ~ 1,65 mm por letra; 8 pt no PDF ~ 1,6)
    curto = pt.replace('Tira longa', 'Longa').replace('Tira curta', 'Curta').replace(' - CORTAR ', ' x').replace('onda na vertical', 'onda vertical')
    base = curto.split(' - ')[0]
    cands = (pt, curto, base + ' - onda vert.', base.split(' ')[-1] + ' - onda vert.', base) if 'onda' in pt else (pt, curto, base)
    for cand in cands:      # (r2, banca arte/vinco) no ondulado o aviso da onda fica no rotulo da faca antes do "CORTAR"
        if len(cand) * 1.5 <= p_.label_w + 2.0: p_.pt = cand; break
    else: p_.pt = curto.split(' - ')[0]
    pc.label_vao = (va, ty)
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
    fl = 1.0 if t >= 1.0 else 0.5                         # (12/12 3h17, banca vinco) folga por lado: 0,5 cartao / 1,0 ondulado (padrao E0105)
    lx = R(C - 2 * fl); ly = R(L - 2 * fl); H = R(A - 1.0)  # 1 mm abaixo da borda da caixa
    w = R(max(1.5, t + 1.0))                              # (rodada 5, corte) fenda = max(1,5; t + 1,0) com fundo redondo: viavel em faca de aco e plotter
    px = [R(lx * i / nx) for i in range(1, nx)]          # onde as tiras transversais cruzam a tira longa
    py = [R(ly * j / ny) for j in range(1, ny)]
    cel = (R((C - (nx - 1) * t) / nx), R((L - (ny - 1) * t) / ny))
    assert min(cel) >= 20, 'celula menor que 20 mm'
    st = Structure(CODE, SLUG, 'Divisória em grade (colmeia) sem cola', 'Interlocking grid partition (glueless)', 'Formatos especiais',
                   'divisoria de tiras encaixadas (partition / grade)',
                   {'C': C, 'L': L, 'A': A}, t, ('Micro-ondulado onda E' if t >= 1.0 else 'Cartao 400 g / duplex grosso (ou micro-ondulado E: gerar com t 1,5)'),
                   {'grade': '%dx%d' % (nx, ny)},
                   ['Cortar %d tira(s) longa(s) (fendas por cima) e %d tira(s) curta(s) (fendas por baixo).' % (ny - 1, nx - 1),
                    'Segurar a tira longa com as fendas para cima e descer cada tira curta (fendas para baixo) na fenda dela, ate as bordas de baixo de todas as tiras ficarem no mesmo plano (apoiar na mesa). Sobra uma pequena folga no cruzamento: e proposital.',
                    'Colocar a grade pronta dentro da caixa. Celula util aprox. %g x %g mm.' % cel] +
                   (['Divisoria alta ou comprida (A > 80 ou C > 250): usar micro-ondulado (t = 1,5), onda na vertical, para nao envergar.'] if (A > 80 or C > 250) and t < 1 else []) +
                   (['Ondulado: cortar as tiras com a ONDA NA VERTICAL (canais em pe, paralelos as fendas).'] if t >= 1 else []))
    e, d = _folga_fenda(t, w)
    ond = t >= 1.0
    sx = ' - onda na vertical' if ond else ''
    sxe = ' - flute vertical' if ond else ''
    pieces = []
    if ny > 1:
        pa, hsa = _tira('tira_longa', 'Tira longa - CORTAR %d%s' % (ny - 1, sx), 'Long strip - CUT %d%s' % (ny - 1, sxe), lx, H, px, w, True, e)
        pieces.append(pa)
    if nx > 1:
        pb, hsb = _tira('tira_curta', 'Tira curta - CORTAR %d%s' % (nx - 1, sx), 'Short strip - CUT %d%s' % (nx - 1, sxe), ly, H, py, w, False, e)
        pieces.append(pb)
    st.params['copias'] = {'tira_longa': ny - 1, 'tira_curta': nx - 1}
    if nx == 1 or ny == 1:   # (r2, banca corte) grade de 1 linha: tiras retas sem cruzamento
        st.montagem = ['Cortar %d tira(s) reta(s), sem fendas.' % (max(nx, ny) - 1),
                       'Colocar as tiras em pe dentro da caixa, apoiadas no fundo (separam %d nichos; o produto segura as tiras no lugar).' % (nx * ny)] + \
                      (['Ondulado: cortar as tiras com a ONDA NA VERTICAL (canais em pe).'] if t >= 1 else [])
    st.params['fenda'] = 'sem fendas (grade de 1 linha: tiras retas, sem cruzamento)' if (nx == 1 or ny == 1) else ('largura %g mm (max(1,5; t + 1)), fundo redondo R %g; profundidade H/2 + %g = %g mm em cada tira (soma H + %g: '
                          'folga %.2f mm sobre a interferencia dos fundos redondos %.2f mm)' % (w, w / 2, e, R(H / 2 + e), 2 * e, 2 * e - 2 * d, 2 * d)
                          + ('; faca de aco: fenda de 1,5 mm feita com 2 laminas retas + fundo de fechamento (ou cortar no plotter)' if w < 2 else ''))
    st.params['folga_comprimento'] = 'tira = medida interna - %g mm (%g por lado)' % (2 * fl, fl)
    if ond:
        st.params['onda_divisoria'] = 'vertical (canais paralelos a altura da tira): aguenta o peso e a fenda corre ao longo da onda'

    for pc in pieces:
        pc.checks.append(('tira = medida interna - 2 x folga (0,5 cartao / 1,0 ondulado)', pc.bounds()[2] - pc.bounds()[0], (lx if pc.id == 'tira_longa' else ly), 0.01))
        pc.checks.append(('altura = A - 1', pc.bounds()[3] - pc.bounds()[1], H, 0.01))
        va, ty = pc.label_vao; lab = pc.panels['T']
        pc.checks.append(('nome da peca dentro de um vao sem fenda (>= 2 mm das fendas e da borda)', bool(va[1] - va[0] - 4.0 > 8.0), True, 0))
    if ny > 1 and nx > 1:
        pieces[0].checks.append(('fenda de cima + fenda de baixo = altura + 2e (folga do fundo redondo)', R(hsa + hsb), R(H + 2 * e), 0.01))
        pieces[0].checks.append(('folga no cruzamento >= 0,5 mm (2e - interferencia dos fundos redondos)', bool(2 * e - 2 * d >= 0.5 - 1e-9), True, 0))
        pieces[0].checks.append(('ponte sem corte no cruzamento >= 40% da altura', bool(H - hsa >= 0.4 * H - 1e-9 and H - hsb >= 0.4 * H - 1e-9), True, 0))
        pieces[0].checks.append(('fenda = max(1,5; t + 1,0)', w, max(1.5, t + 1.0), 0.01))
    st.pieces.extend(pieces)
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
