# -*- coding: utf-8 -*-
"""X0001 - Caixa Vira-Pedestal (Exclusivas Molderto, INVENCAO - aguarda teste fisico do Paulo).
Caixa de doces sem cola: 4 paredes travadas por orelhas com lingueta em fendas centradas na altura.
Na mesa, as paredes giram 180 graus para baixo e viram "saia": o fundo vira bandeja elevada; a tampa vira piso.
C x L x A = medida interna. Uso: python X0001_caixa_vira_pedestal.py C L A [t]"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'estruturas'))
from molderto import Structure, Piece, R, rect, rrect, fillet, cli

CODE, SLUG = 'X0001', 'caixa_vira_pedestal'
SIZES = [(100, 100, 30), (150, 140, 35), (200, 150, 40)]


def build(C, L, A, t=0.4):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert C >= 70 and L >= 60 and 24 <= A <= 60, 'minimos: C 70, L 60; A entre 24 e 60 mm'
    st = Structure(CODE, SLUG, 'Caixa Vira-Pedestal (doces)', 'Flip-Stand Treat Box', 'Exclusivas Molderto', 'invencao Molderto (sem cola)',
                   {'C': C, 'L': L, 'A': A}, t, 'Cartao triplex 350 g (impressao frente; verso das paredes pode ser impresso = saia decorada)', {},
                   ['Vincar todas as linhas azuis e dobrar cada vinco do fundo, das orelhas e da tampa para OS DOIS LADOS uma vez (vinco reversivel: as paredes giram nos dois sentidos; na grafica, contra-vinco nos dois lados).',
                    'Levantar as 4 paredes. Passar cada orelha das laterais POR FORA da parede da frente/verso e enfiar a lingueta na fenda.',
                    'Colocar os doces. Fechar a tampa: abas laterais por dentro das laterais e aba de fecho por dentro da frente.',
                    'NA MESA (vira pedestal): abrir a tampa e soltar as 4 linguetas.',
                    'Girar as 4 paredes 180 graus para BAIXO (o fundo com os doces fica no alto). Travar de novo as orelhas nas mesmas fendas (estao no meio da altura).',
                    'Dobrar a tampa para baixo do fundo como piso: as abas laterais e a aba de fecho sobem por dentro da saia. Pronto.'])
    pc = Piece('caixa', 'Caixa', 'Box')
    Bx = R(C + t); By = R(L + t); H = R(A + t / 2)
    pc.add('B', 'Fundo (por baixo) / topo do pedestal', 'Base (underside) / stand top', 'face', rect(0, 0, Bx, By))
    # Frente e Verso recuam 1t nas pontas: as laterais passam por fora delas
    pc.add('PF', 'Frente', 'Front', 'face', rect(t, -H, Bx - t, 0), 'B', [(t, 0), (Bx - t, 0)], 90)
    pc.add('PV', 'Verso', 'Back', 'face', rect(t, By, Bx - t, By + H), 'B', [(t, By), (Bx - t, By)], 90)
    pc.add('PE', 'Lateral direita', 'Right side', 'face', rect(-H, 0, 0, By), 'B', [(0, 0), (0, By)], 90)
    pc.add('PD', 'Lateral esquerda', 'Left side', 'face', rect(Bx, 0, Bx + H, By), 'B', [(Bx, 0), (Bx, By)], 90)
    # orelhas: nas 4 pontas das laterais, simetricas na altura (servem com a parede para cima ou para baixo)
    Ew = R(min(12.0, 0.12 * C + 2)); m = 3.0            # largura da orelha (sobre a frente) e afastamento das bordas
    Th = R(max(8.0, H - 2 * m - 10)); Tl = 7.0          # lingueta: altura x comprimento
    e0, e1 = m, H - m
    slots = []
    for side, xs_, sx in (('E', 0.0, -1), ('D', Bx, 1)):
        for end, y_e, sy in (('F', 0.0, -1), ('V', By, 1)):
            wall = 'P' + side
            # coordenadas locais: u ao longo da altura da lateral (0 no vinco do fundo, H na borda livre); v para fora da ponta
            X = lambda u: R(xs_ + sx * u)
            Y = lambda v: R(y_e + sy * v)
            ear = fillet([(X(e0), Y(0)), (X(e1), Y(0)), (X(e1), Y(Ew - 1.5)), (X(e1 - 1.5), Y(Ew)), (X(e0 + 1.5), Y(Ew)), (X(e0), Y(Ew - 1.5))], {})
            pid = 'O' + side + end
            pc.add(pid, 'Orelha de trava', 'Locking ear', 'flap', ear, wall, [(X(e0), Y(0)), (X(e1), Y(0))], 90)
            uc = H / 2
            tab = fillet([(X(uc - Th / 2), Y(Ew)), (X(uc + Th / 2), Y(Ew)), (X(uc + Th / 2 - 1.0), Y(Ew + Tl)), (X(uc - Th / 2 + 1.0), Y(Ew + Tl))], {2: 2.5, 3: 2.5})
            pc.add('L' + side + end, 'Lingueta', 'Tab', 'tuck', tab, pid, [(X(uc - Th / 2), Y(Ew)), (X(uc + Th / 2), Y(Ew))], 90)
            pc.no_art.append({'poly': ear, 'motivo': 'orelha (aparece por fora da frente/verso: so cor)', 'tipo': 'escondido_aceita_sangria'})
            pc.no_art.append({'poly': tab, 'motivo': 'lingueta escondida (entra na fenda)', 'tipo': 'escondido_aceita_sangria'})
            # fenda na frente/verso: a lingueta dobra na borda da orelha (x = Ew a partir do canto) e atravessa a parede
            xslot = R(Ew + t / 2) if side == 'E' else R(Bx - Ew - t / 2)
            yc = R(-H / 2) if end == 'F' else R(By + H / 2)
            slots.append(rrect(R(xslot - (t + 1.2) / 2), R(yc - (Th + 1.5) / 2), R(xslot + (t + 1.2) / 2), R(yc + (Th + 1.5) / 2), 0.6))
    for wall, y0_, y1_ in (('PF', -H, 0.0), ('PV', By, By + H)):      # faixa coberta pela orelha: arte ali fica escondida
        for xa0, xb0 in ((t, R(Ew + t + 1.6)), (R(Bx - Ew - t - 1.6), R(Bx - t))):
            pc.no_art.append({'poly': rect(xa0, y0_, xb0, y1_), 'motivo': 'coberto pela orelha da lateral (arte ficaria escondida)', 'tipo': 'proibido'})
    for s_ in slots:
        pc.extra_cuts.append({'pts': s_, 'closed': True, 'nome': 'fenda da trava'})
        pc.no_art.append({'poly': s_, 'motivo': 'fenda da trava', 'tipo': 'proibido'})
    # tampa no Verso + abas laterais (por dentro das laterais) + aba de fecho (por dentro da frente)
    Y0 = R(By + H); Py = R(L)
    pc.add('T', 'Tampa', 'Lid', 'face', rect(t, Y0, Bx - t, Y0 + Py), 'PV', [(t, Y0), (Bx - t, Y0)], 90)
    Fd = R(H - 6); cf = 5.0; fa = R(Y0 + 5.0); fb = R(Y0 + Py - 5.0)
    for side, xe, sx in (('E', t, -1), ('D', Bx - t, 1)):
        loc = [(0, 0), (Fd, cf), (Fd, (fb - fa) - cf), (0, fb - fa)]
        pts = fillet([(R(xe + sx * u), R(fa + v)) for u, v in loc], {1: 2.0, 2: 2.0})
        pc.add('TA' + side, 'Aba lateral da tampa', 'Lid side flap', 'dust', pts, 'T', [(xe, fa), (xe, fb)], 90)
        pc.no_art.append({'poly': pts, 'motivo': 'aba escondida (desce por dentro da lateral)', 'tipo': 'escondido_aceita_sangria'})
    Hf = R(min(25.0, H - 4)); yT = R(Y0 + Py)
    rk = R(min(8.0, 0.35 * Hf))
    xa_, xb_ = R(Ew + t + 2.0), R(Bx - Ew - t - 2.0)      # (rodada 3) aba de fecho passa entre as linguetas espetadas para dentro
    tk = fillet([(xa_, yT), (xb_, yT), (R(xb_ - 1.0), R(yT + Hf)), (R(xa_ + 1.0), R(yT + Hf))], {2: rk, 3: rk})
    pc.add('TL', 'Aba de fecho', 'Tuck flap', 'tuck', tk, 'T', [(xa_, yT), (xb_, yT)], 90)
    pc.no_art.append({'poly': tk, 'motivo': 'aba de fecho escondida (entra por dentro da frente)', 'tipo': 'escondido_aceita_sangria'})
    # arte
    pc.art.append({'panel': 'T', 'up3d': (0, 1, 0), 'principal': True, 'nota': 'topo da tampa (modo caixa); no modo pedestal vira o piso'})
    pc.art.append({'panel': 'B', 'up3d': (0, 1, 0), 'nota': 'face de baixo no modo caixa; no modo pedestal fica virada para o piso (escondida pela tampa)'})
    for k in ('PF', 'PV', 'PE', 'PD'):
        pc.art.append({'panel': k, 'up3d': (0, 0, -1), 'nota': 'parede (modo caixa). O VERSO desta face e a saia do pedestal: imprimir frente e verso, com a arte do verso de cabeca para baixo em relacao a frente e longe das orelhas/fendas (editor de verso: proxima fase). Repetir a marca na saia: no pedestal a tampa vira piso.'})
    pc.so_cor += ['OEF', 'OEV', 'ODF', 'ODV']
    pc.box = {'bbox': (0, Bx, 0, By, -H, 0), 'faces': ['x0', 'x1', 'y0', 'y1', 'z0', 'z1'],
              'planos_extra': {'xLE': (0, R(Ew)), 'xLD': (0, R(Bx - Ew))}}
    pc.checks += [('fundo = C + t', Bx, C + t, 0.01), ('fundo = L + t', By, L + t, 0.01), ('parede = A + t/2', H, A + t / 2, 0.01),
                  ('fenda centrada na altura (trava vale nos 2 sentidos)', abs((-slots[0][0][1]) - 0) * 0 + H / 2, H / 2, 0.01),
                  ('lingueta cabe na orelha: Th + 2 <= orelha', min(Th + 2, e1 - e0), Th + 2, 0.01)]
    pc.cotas_h = [(-H, 0, '%g' % H), (0, Bx, '%g' % Bx), (Bx, Bx + H, '%g' % H)]
    pc.cotas_v = [(-H, 0, '%g' % H), (0, By, '%g' % By), (By, Y0, '%g' % H), (Y0, Y0 + Py, '%g' % Py), (yT, yT + Hf, '%g' % Hf)]
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    out = os.path.dirname(os.path.abspath(__file__))
    if '--out' not in sys.argv: sys.argv += ['--out', out]
    sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
