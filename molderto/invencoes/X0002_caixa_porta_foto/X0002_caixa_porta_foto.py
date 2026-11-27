# -*- coding: utf-8 -*-
"""X0002 - Caixa Presente Porta-Foto (Exclusivas Molderto, INVENCAO - aguarda teste fisico do Paulo).
Caixa de presente sem cola, laterais de parede dupla (roladas 180 graus) travadas no fundo. Depois de aberta,
a tampa fica EM PE (linguetas das abas laterais entram em fendas no topo das laterais duplas) e vira porta-retrato
(cantoneiras para foto 10x15 na face interna). A base vira organizador de mesa.
C x L x A = medida interna. Uso: python X0002_caixa_porta_foto.py C L A [t] [--var foto=10x15|9x13|nao]"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'estruturas'))
from molderto import Structure, Piece, R, rect, rrect, fillet, cli

CODE, SLUG = 'X0002', 'caixa_porta_foto'
SIZES = [(100, 140, 30), (110, 160, 35), (140, 200, 40)]
FOTOS = {'10x15': (100.0, 150.0), '9x13': (90.0, 130.0)}


def build(C, L, A, t=0.4, foto='auto'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert C >= 80 and L >= 110 and 25 <= A <= 60, 'minimos: C 80, L 110; A entre 25 e 60 mm'
    if foto == 'auto':
        foto = '10x15' if (C >= 106 and L >= 156) else ('9x13' if (C >= 96 and L >= 136) else 'nao')
    st = Structure(CODE, SLUG, 'Caixa Presente Porta-Foto', 'Photo-Stand Gift Box', 'Exclusivas Molderto', 'invencao Molderto (sem cola)',
                   {'C': C, 'L': L, 'A': A}, t, 'Cartao triplex 350 g', {'foto': foto},
                   ['Vincar todas as linhas azuis.',
                    'Levantar a Frente e o Verso e dobrar as 4 orelhas para dentro.',
                    'Levantar cada lateral e ROLAR a lateral interna 180 graus por cima das orelhas; encaixar as 2 linguetas do pe nas fendas do fundo.',
                    'Colocar o presente. Fechar: as faixas das abas laterais dobram por baixo da tampa e as abas descem por dentro das laterais (a linguetinha de tras dobra e encosta no Verso); aba de fecho por dentro da Frente. Vinco da aba de fecho: dobrar para os dois lados (no modo foto ela vai 180 graus para tras).',
                    'VIRA PORTA-RETRATO: prender a foto nas 4 cantoneiras da face interna da tampa.',
                    'Girar a tampa ate ficar em pe (foto virada para a frente). Girar cada aba lateral 90 graus para a frente NO VINCO DA BORDA DA TAMPA, levando a faixa junto e RETA (o vinco entre a faixa e a aba NAO dobra): a aba fica em pe como escora sobre o topo da lateral e a linguetinha entra reta na fenda do topo de cada lateral.',
                    'Dobrar a aba de fecho 180 graus para tras da tampa. A base fica de organizador na frente do porta-retrato.'])
    pc = Piece('caixa', 'Caixa', 'Box')
    Bx = R(C + 6 * t + 1.0); By = R(L + t)              # cada lado: lateral externa + orelha + lateral interna, folga 0,5
    H = R(A + t / 2)
    Hi = R(H - 1.0)                                      # lateral interna: pe 1 mm acima do fundo
    Tl = R(t + 1.0)                                      # lingueta do pe atravessa o fundo
    pc.add('B', 'Fundo (por baixo)', 'Base (underside)', 'face', rect(0, 0, Bx, By))
    pc.add('PF', 'Frente', 'Front', 'face', rect(t, -H, Bx - t, 0), 'B', [(t, 0), (Bx - t, 0)], 90)
    pc.add('PV', 'Verso', 'Back', 'face', rect(t, By, Bx - t, By + H), 'B', [(t, By), (Bx - t, By)], 90)
    wt = R(min(20.0, By / 6)); slots = []
    lock = []
    dlk = 16.0; wlk = 15.0                               # linguetinha da aba da tampa: centro a 16 mm do vinco da aba, 15 mm de largura
    for side, xb, sg in (('E', 0.0, -1), ('D', Bx, 1)):
        nm = ('Lateral direita', 'Right side') if side == 'E' else ('Lateral esquerda', 'Left side')
        xo = R(xb + sg * H)
        pc.add('P' + side, nm[0], nm[1], 'face', rect(min(xb, xo), 0, max(xb, xo), By), 'B', [(xb, 0), (xb, By)], 90)
        yi0 = R(t + 0.5); yi1 = R(By - t - 0.5)          # lateral interna passa por dentro da frente/verso
        cs = [By * 0.25, By * 0.75]
        far = R(xo + sg * Hi)
        seq = [((far, yi0), 0)]
        for cc in cs:
            a, b = cc - wt / 2, cc + wt / 2
            seq += [((far, a - 1.0), 1.0), ((R(far + sg * Tl), a), 0.8), ((R(far + sg * Tl), b), 0.8), ((far, b + 1.0), 1.0)]
        seq.append(((far, yi1), 0))
        pts = [(xo, yi1), (xo, yi0)] + [p for p, r in seq]
        rad = {i + 2: r for i, (p, r) in enumerate(seq) if r}
        pc.add('P' + side + 'I', nm[0] + ' interna', 'Inner ' + nm[1].lower(), 'reforco', fillet(pts, rad), 'P' + side, [(xo, yi0), (xo, yi1)], 180)
        for cc in cs:      # fenda no fundo atravessa o vinco fundo/lateral
            a0 = R(xb + sg * 1.0); a1 = R(xb - sg * (3 * t + 1.5))   # (rodada 3) 1 mm para a parede, 3t + 1,5 para o fundo (onde o pe entra)
            slots.append(rrect(min(a0, a1), cc - wt / 2 - 0.75, max(a0, a1), cc + wt / 2 + 0.75, 0.8))
        # fenda da trava da tampa EM PE: sobre o vinco de rolagem (topo da parede dupla), perto do Verso
        yl = R(By - t - dlk)
        lock.append(rrect(R(xo - (t + 1.2) / 2), R(yl - (wlk + 1.5) / 2), R(xo + (t + 1.2) / 2), R(yl + (wlk + 1.5) / 2), 0.6))
    # orelhas da Frente e do Verso (presas entre as camadas das laterais)
    Ew = R(min(20.0, By / 2 - 4)); He = R(A - 14); rl = 1.5
    for wall, y0, sy in (('PF', 0.0, -1), ('PV', By, 1)):
        for end, xh, sx in (('E', t, -1), ('D', Bx - t, 1)):
            loc = fillet([(0, 0), (Ew, rl), (Ew, He - 3.0), (0, He)], {1: 1.0, 2: 2.0})
            pts = [(R(xh + sx * u), R(y0 + sy * v)) for u, v in loc]
            pid = 'O' + wall[1] + end
            pc.add(pid, 'Orelha', 'Corner flap', 'dust', pts, wall, [(xh, y0), (xh, R(y0 + sy * He))], 90)
            pc.no_art.append({'poly': pts, 'motivo': 'orelha escondida entre as camadas da lateral', 'tipo': 'escondido_aceita_sangria'})
    for s_ in slots:
        pc.extra_cuts.append({'pts': s_, 'closed': True, 'nome': 'fenda de travamento'})
        pc.no_art.append({'poly': s_, 'motivo': 'fenda de travamento', 'tipo': 'proibido'})
    for s_ in lock:
        pc.extra_cuts.append({'pts': s_, 'closed': True, 'nome': 'fenda da tampa em pe'})
        pc.no_art.append({'poly': s_, 'motivo': 'fenda da trava da tampa em pe', 'tipo': 'proibido'})
    # tampa + abas laterais com linguetinha + aba de fecho
    Y0 = R(By + H); Py = R(By)
    pc.add('T', 'Tampa (porta-retrato)', 'Lid (photo frame)', 'face', rect(t, Y0, Bx - t, Y0 + Py), 'PV', [(t, Y0), (Bx - t, Y0)], 90)
    Fd = R(A - 3); fa = Y0; fb = R(Y0 + Py - 5.0)
    wS = R(2 * t + 0.5)                                  # (rodada 3) faixa entre 2 vincos: no modo caixa dobra 180 por baixo da tampa e a aba desce em x = 3t + 0,5 (por dentro da parede tripla)
    pe = {}
    for side, xl_, sx in (('E', t, -1), ('D', Bx - t, 1)):
        stp = [(xl_, fa), (R(xl_ + sx * wS), R(fa + 0.0)), (R(xl_ + sx * wS), fb), (xl_, fb)]
        pc.add('TS' + side, 'Faixa da aba lateral', 'Side flap hinge strip', 'reforco', stp, 'T', [(xl_, fa), (xl_, fb)], 180)
        pc.so_cor.append('TS' + side)
        xe = R(xl_ + sx * wS)
        pe['xa' + side] = (0, R(xl_ - sx * wS))
        loc = fillet([(0, 0), (Fd, 0), (Fd, (fb - fa) - 5), (Fd - 5, fb - fa), (0, fb - fa)], {2: 2.0, 3: 2.0})
        pts = [(R(xe + sx * u), R(fa + v)) for u, v in loc]
        pc.add('TA' + side, 'Aba lateral da tampa', 'Lid side flap', 'dust', pts, 'TS' + side, [(xe, fa), (xe, fb)], -90)
        pc.so_cor.append('TA' + side)        # aparece de lado no modo porta-retrato: so cor (fundo da tampa)
        uc = R(dlk - wS)                                # (rodada 3, volta 2) no modo foto a faixa fica em pe e empurra a aba wS para a frente
        lk = fillet([(R(xe + sx * (uc - wlk / 2)), fa), (R(xe + sx * (uc + wlk / 2)), fa), (R(xe + sx * (uc + wlk / 2 - 1.0)), R(fa - 12)), (R(xe + sx * (uc - wlk / 2 + 1.0)), R(fa - 12))], {2: 3.5, 3: 3.5})
        pc.add('TK' + side, 'Linguetinha da trava', 'Stand lock tab', 'tuck', lk, 'TA' + side, [(R(xe + sx * (uc - wlk / 2)), fa), (R(xe + sx * (uc + wlk / 2)), fa)], 90)
        pc.no_art.append({'poly': lk, 'motivo': 'linguetinha escondida', 'tipo': 'escondido_aceita_sangria'})
    Hf = R(min(25.0, H - 4)); yT = R(Y0 + Py)
    rk = R(min(8.0, 0.35 * Hf))
    tk = fillet([(R(t + 1.0), yT), (R(Bx - t - 1.0), yT), (R(Bx - t - 2.0), R(yT + Hf)), (R(t + 2.0), R(yT + Hf))], {2: rk, 3: rk})
    pc.add('TL', 'Aba de fecho', 'Tuck flap', 'tuck', tk, 'T', [(R(t + 1.0), yT), (R(Bx - t - 1.0), yT)], 90)
    pc.no_art.append({'poly': tk, 'motivo': 'aba de fecho escondida', 'tipo': 'escondido_aceita_sangria'})
    # cantoneiras da foto: 4 cortes a 45 graus nos cantos da foto (centrada na tampa)
    if foto in FOTOS:
        fw, fh = FOTOS[foto]
        cx = Bx / 2; cy = Y0 + Py / 2; a = 15 / math.sqrt(2)
        for sx_, sy_ in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
            x0 = cx + sx_ * fw / 2; y0 = cy + sy_ * fh / 2
            cl = [(R(x0 - sx_ * (a + 1)), R(y0 + sy_ * 1)), (R(x0 + sx_ * 1), R(y0 - sy_ * (a + 1)))]
            pc.extra_cuts.append({'pts': cl, 'closed': False, 'nome': 'cantoneira da foto'})
            from shapely.geometry import LineString as _L
            pc.no_art.append({'poly': [(R(x), R(y)) for x, y in _L(cl).buffer(1.0, 8).exterior.coords[:-1]], 'motivo': 'corte da cantoneira da foto (atravessa a tampa)', 'tipo': 'proibido'})
        pc.panels['T'].pt = 'Tampa (porta-retrato %s)' % foto
    # arte
    pc.art.append({'panel': 'T', 'up3d': (0, 1, 0), 'principal': True, 'nota': 'topo da tampa (modo caixa). No modo foto esta face fica atras; a foto vai na face interna'})
    pc.art.append({'panel': 'B', 'up3d': (0, 1, 0), 'nota': 'face de baixo'})
    for k in ('PF', 'PV', 'PE', 'PD'):
        pc.art.append({'panel': k, 'up3d': (0, 0, -1), 'nota': 'repetir a marca na Frente: e o que aparece no modo organizador'})
    pc.box = {'bbox': (0, Bx, 0, By, -H, 0), 'faces': ['x0', 'x1', 'y0', 'y1', 'z0', 'z1'], 'planos_extra': pe}
    pc.checks += [('fundo = C + 6t + 1 (3 camadas por lado + folga)', Bx, C + 6 * t + 1.0, 0.01), ('fundo = L + t', By, L + t, 0.01),
                  ('parede = A + t/2', H, A + t / 2, 0.01), ('lateral interna = parede - 1', Hi, H - 1.0, 0.01),
                  ('orelha cabe sob a linguetinha da tampa (He + 2 <= H - 12)', min(He + 2, H - 12), He + 2, 0.01)]
    pc.cotas_h = [(-H - Hi, -H, '%g' % Hi), (-H, 0, '%g' % H), (0, Bx, '%g' % Bx), (Bx, Bx + H, '%g' % H), (Bx + H, Bx + H + Hi, '%g' % Hi)]
    pc.cotas_v = [(-H, 0, '%g' % H), (0, By, '%g' % By), (By, Y0, '%g' % H), (Y0, Y0 + Py, '%g' % Py), (yT, yT + Hf, '%g' % Hf)]
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    out = os.path.dirname(os.path.abspath(__file__))
    if '--out' not in sys.argv: sys.argv += ['--out', out]
    sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
