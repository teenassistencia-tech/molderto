# -*- coding: utf-8 -*-
"""E0105 - Caixa organizadora com divisorias (colmeia), alcas e tampa (papelao ondulado, SEM COLA).
CORPO e TAMPA = os da E0104 (FEFCO 0422 alta, cabeceiras de parede dupla rolada, alca vazada, tampa rasa que veste por fora).
DIVISORIA = grade de tiras encaixadas da E0025 (fendas com fundo redondo, w = t + 1), no MESMO papelao, medida pelo VAO LIVRE
real do corpo (C + t + 2 folgas entre as cabeceiras internas; L + t + 2 folgas entre Frente e Verso) menos 1 mm por lado.
Com alca: a grade fica 10 mm ABAIXO da alca (a mao entra pela alca sem bater na tira longa). Sem alca: A - 5.
C x L x A = medida interna do CORPO (C = frente, L = cabeceira, A = altura). Onda B (3 mm).
Uso: python E0105_caixa_organizadora_divisorias.py C L A [t] [--var grade=auto|3x2|4x2|4x3...] [--var alca=oval|nao] [--var tampa=auto|mm]"""
from molderto import R
import E0104_caixa_organizadora_alcas as E104
import types
from E0025_divisoria_grade import _fundo
from molderto import Piece, rect, fillet
from molderto import cli

CODE, SLUG = 'E0105', 'caixa_organizadora_divisorias'
SIZES = [(300, 220, 180), (390, 300, 260), (460, 330, 250)]


def build(C, L, A, t=3.0, grade='auto', alca='oval', tampa='auto'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    st = E104.build(C, L, A, t, alca=alca, tampa=tampa)
    st.code, st.slug = CODE, SLUG
    st.pt = 'Caixa organizadora com divisórias e tampa (sem cola)'
    st.en = 'Storage box with dividers, handles and lid (glueless)'
    st.norma = 'FEFCO 0422 alta (corpo) + tampa FEFCO 0422 rasa + divisoria em grade de tiras encaixadas (partition), tudo sem cola'
    folga = 1.0
    vx = R(C + t + 2 * folga); vy = R(L + t + 2 * folga)          # vao livre do corpo (licao E0104)
    lx = R(vx - 2.0); ly = R(vy - 2.0)                            # 1 mm de folga de cada lado (ondulado)
    if grade == 'auto':
        nx, ny = max(2, int(round(C / 110))), max(2, int(round(L / 110)))
    else:
        nx, ny = map(int, grade.lower().split('x'))
    assert nx >= 2 and ny >= 2, 'grade minima 2x2 (a tira longa trava as transversais)'
    w = R(max(1.5, t + 1.0))
    cel = (R((vx - (nx - 1) * t) / nx), R((vy - (ny - 1) * t) / ny))
    assert min(cel) >= 50, 'celula menor que 50 mm (grade fina demais para ondulado)'
    if alca == 'oval':
        zc = _zc(st, A, t)
        Hd = R(zc - 17.0 - 10.0 - t)        # (banca vinco r1) tira apoia no fundo (z = t); 10 mm abaixo do furo da camada INTERNA (34 mm)
    else:
        zc = None
        Hd = R(A - 5.0)
    assert Hd >= 70, 'divisoria baixa demais (< 70 mm): use alca=nao'
    px = [R(lx * k / nx) for k in range(1, nx)]
    py = [R(ly * k / ny) for k in range(1, ny)]
    hs = R(Hd / 2 + 1.0)
    pa, hsa = _tira('div_longa', 'Divisória longa - CORTAR %d - onda na vertical' % (ny - 1), 'Long divider - CUT %d - flute vertical' % (ny - 1), lx, Hd, px, w, True, hs)
    pb, hsb = _tira('div_curta', 'Divisória curta - CORTAR %d - onda na vertical' % (nx - 1), 'Short divider - CUT %d - flute vertical' % (nx - 1), ly, Hd, py, w, False, hs)
    for p_ in (pa, pb):
        for a_ in p_.art: a_['principal'] = False
    pa.checks += [('tira longa = vao livre entre cabeceiras internas - 2 mm', lx, R(C + t + 2 * folga - 2), 0.01),
                  ('fenda de cima + fenda de baixo = altura + 2 (folga do fundo redondo)', R(hsa + hsb), R(Hd + 2.0), 0.01),
                  ('fenda = max(1,5; t + 1)', w, max(1.5, t + 1.0), 0.01)]
    pb.checks += [('tira curta = vao livre Frente/Verso - 2 mm', ly, R(L + t + 2 * folga - 2), 0.01)]
    if zc is not None:
        pa.checks.append(('topo da divisoria (sobre o fundo, z = t) 10 mm abaixo do furo interno da alca', bool(zc - 17.0 - (Hd + t) >= 10.0 - 0.01), True, 0))
    st.pieces += [pa, pb]
    st.layout = types.MethodType(_layout, st)
    st.params['copias'] = {'corpo': 1, 'tampa': 1, 'div_longa': ny - 1, 'div_curta': nx - 1}
    st.params['onda_divisoria'] = 'vertical (canais paralelos a altura da tira): aguenta o peso e a fenda corre ao longo da onda'
    st.variacoes = dict(st.variacoes); st.variacoes['grade'] = '%dx%d' % (nx, ny)
    st.params['divisoria'] = ('grade %dx%d = %d nichos de aprox. %.0f x %.0f mm; tiras de %g mm de altura (%s); %d longa(s) de %g mm + %d curta(s) de %g mm'
                              % (nx, ny, nx * ny, cel[0], cel[1], Hd, '10 mm abaixo do furo interno da alca' if zc else 'A - 5', ny - 1, lx, nx - 1, ly))
    st.params['posicao_uso'] += ('; divisoria: tiras em pe sobre o fundo (z de 0 ate %g dentro do corpo), tira(s) longa(s) paralela(s) a Frente em y = %s '
                                 'e curta(s) paralela(s) as cabeceiras em x = %s (medidos a partir da face interna da cabeceira esquerda/Frente, +1 mm)'
                                 % (Hd, ', '.join('%g' % v for v in py), ', '.join('%g' % v for v in px)))
    st.montagem = list(st.montagem[:-1]) + [
        ('DIVISORIA: cortar %d tira(s) longa(s) e %d curta(s) com a ONDA NA VERTICAL (canais em pe); ' % (ny - 1, nx - 1)) + 'encaixar fenda com fenda (longas com fendas para cima, curtas com fendas para baixo) ate as bordas de cima nivelarem.',
        'Colocar a grade pronta no fundo do corpo, ja montado (a grade fica abaixo das alcas; a tira longa nao atrapalha a mao).',
        st.montagem[-1]]
    return st


def _tira(pid, pt, en, comp, H, posicoes, w, de_cima, hs):
    """tira da E0025 com profundidade de fenda hs (banca corte r1: cada fenda H/2 + 1, soma H + 2: o fundo redondo nao trava o cruzamento)."""
    pc = Piece(pid, pt, en)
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
    pc.so_cor.append('T')
    for x in posicoes:
        y0, y1 = (H - hs, H) if de_cima else (0, hs)
        pc.no_art.append({'poly': rect(x - w / 2 - 1.5, y0, x + w / 2 + 1.5, y1), 'motivo': 'fenda de encaixe (cor pode passar, sem texto)', 'tipo': 'evitar_texto'})
    pc.cotas_h = [(0, comp, '%g' % comp)]
    pc.cotas_v = [(0, H, '%g' % H)]
    return pc, hs


def _layout(self, gap=34):
    """corpo | tampa com as tiras empilhadas embaixo (banca corte r1: faca menos larga)."""
    for pc in self.pieces: pc.orient_axes()
    b = self.pieces[0].bounds(); self.pieces[0].translate(-b[0], -b[1])
    x = self.pieces[0].bounds()[2] + gap; y = 0.0
    for pc in self.pieces[1:]:
        b = pc.bounds(); pc.translate(x - b[0], y - b[1])
        y = pc.bounds()[3] + gap


def _zc(st, A, t):
    """centro da alca da E0104 (mesma formula): H - At - 25 - 15."""
    H = R(A + t + 0.5)
    At = st.params['altura_tampa']
    return R(H - At - 25.0 - 15.0)


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
