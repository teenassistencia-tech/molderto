# -*- coding: utf-8 -*-
"""X0003 - Caixa Gemea Destacavel (Exclusivas Molderto, INVENCAO - aguarda teste fisico do Paulo).
Kit de 2 caixas numa folha so: as divisorias das 2 metades ficam costas com costas, unidas no topo por um VINCO-PICOTE.
Entrega como 1 kit; puxando as metades para lados opostos o picote rompe e saem 2 caixas fechadas e independentes
(cada uma com tampa e lingueta). Lateral de fora de cada metade: parede dupla rolada sem cola (orelhas presas + linguetas no fundo);
lado da divisoria: 2 orelhas coladas por dentro da divisoria (4 pontos de cola no total, ou fita dupla-face).
C x L x A = medida interna DE CADA compartimento. Uso: python X0003_caixa_gemea_destacavel.py C L A [t]"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'estruturas'))
from molderto import Structure, Piece, Panel, R, rect, fillet, cli, FOLGA
from molderto_ondulado import caixa_parede_dupla

CODE, SLUG = 'X0003', 'caixa_gemea_destacavel'
SIZES = [(45, 75, 35), (75, 75, 35), (100, 100, 45)]


def _metade(C, L, A, t):
    """Uma metade (compartimento) numa Piece temporaria: lado x<0 rolado, lado x>Bx = divisoria simples ('PD')."""
    h = Piece('tmp', 'tmp', 'tmp')
    i = caixa_parede_dupla(h, C, L, A, t, rolar=('E',), tampa=False, folga=0.5)
    Bx, By, H = i['Bx'], i['By'], i['H']
    # PD = divisoria. Orelhas do lado da divisoria (Frente e Verso) coladas por dentro dela
    He = R(i['Hi'] - 1.5); v0 = R(max(3.0, 2 * t)); c = 1.5
    Ew = R(min(By / 2 - 2.0, 0.85 * H, H - 3.0))
    for wall, yb, ys in (('PF', 0.0, -1), ('PV', By, 1)):
        ch = R(min(6.0, 0.25 * Ew)); cht = R(min(8.0, 0.3 * He))
        loc = fillet([(0, v0 + c), (c, v0), (Ew - ch, v0), (Ew, v0 + ch), (Ew, He - cht), (Ew - cht, He), (c, He), (0, He - c)], {3: 1.0, 4: 2.0, 5: 2.0})
        pts = [(R(Bx + u), R(yb + ys * v)) for u, v in loc]
        pid = 'O' + wall[1] + 'D'
        h.add(pid, 'Orelha colada', 'Glued corner flap', 'dust', pts, wall, [(Bx, R(yb + ys * (v0 + c))), (Bx, R(yb + ys * (He - c)))], 90)
        g = [(R(Bx + u), R(yb + ys * v)) for u, v in [(2.0, v0 + 3), (Ew - 3, v0 + 3), (Ew - 3, He - 3), (2.0, He - 3)]]
        h.glue.append({'panel': pid, 'target': 'PD', 'poly': g, 'lado': 'frente'})
        h.no_art.append({'poly': pts, 'motivo': 'orelha colada por dentro da divisoria', 'tipo': 'proibido'})
    # (banca volta 1, vinco) divisoria H - t: a dobra de 180 com 2 camadas sobe ~t e levantaria a tampa no meio
    Hd = R(H - t)
    h.panels['PD'].pts = rect(Bx, 0, R(Bx + Hd), By)
    i['Hd'] = Hd
    # tampa presa no topo do Verso, cobre a boca; lingueta entra por dentro da Frente
    yH = R(By + H)
    Dl = R(By - t)
    xl = R(t)                     # Verso comeca em t (lado rolado)
    h.add('T', 'Tampa', 'Lid', 'face', rect(0, yH, Bx, yH + Dl), 'PV', [(R(xl + 1.0), yH), (R(Bx - 1.0), yH)], 90)
    Tk = R(max(10.0, min(20.0, 0.6 * H)))
    xa, xb = R(3 * t + FOLGA), R(Bx - 2 * t - FOLGA)
    yT = R(yH + Dl)
    rk = min(0.6 * Tk, (xb - xa) * 0.15)
    tk = fillet([(xa, yT), (xb, yT), (xb - 1.0, yT + Tk), (xa + 1.0, yT + Tk)], {2: rk, 3: rk})
    h.add('LG', 'Lingueta da tampa', 'Lid tuck flap', 'tuck', tk, 'T', [(xa, yT), (xb, yT)], 90)
    h.no_art.append({'poly': tk, 'motivo': 'lingueta escondida (entra por dentro da frente)', 'tipo': 'escondido_aceita_sangria'})
    h.art = [a for a in h.art if a['panel'] not in ('PEI',)]
    h.art.append({'panel': 'T', 'up3d': (0, 1, 0), 'nota': 'topo da tampa; texto de pe para quem olha a caixa de frente'})
    for a in h.art:
        if a['panel'] == 'PD':
            a['nota'] = 'divisoria: escondida no kit (costas com costas); vira a lateral de fora da caixa depois de destacada'
    i.update({'yH': yH, 'Dl': Dl, 'Tk': Tk, 'Ew': Ew})
    return h, i


def build(C, L, A, t=0.4):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert C >= 40 and L >= 60 and 25 <= A <= 70, 'minimos: C 40, L 60; A entre 25 e 70 mm'
    assert L >= 0.9 * A, 'compartimento muito alto para a largura (as orelhas nao cabem): use L >= 0,9 A'
    st = Structure(CODE, SLUG, 'Caixa Gemea Destacavel (kit 2 em 1)', 'Twin Split Box (2-in-1 kit)', 'Exclusivas Molderto',
                   'invencao Molderto (2 bandejas unidas por vinco-picote na divisoria)',
                   {'C': C, 'L': L, 'A': A}, t, 'Cartao triplex 300 a 350 g (picote ~4 / 1,5 mm)', {},
                   ['Vincar todas as linhas azuis. NAO dobrar o vinco-picote do meio com forca (so 1 vez, devagar).',
                    'Levantar as 2 divisorias juntas: elas dobram 180 graus no vinco-picote (dobra para o LADO IMPRESSO, ao contrario dos outros vincos) e ficam costas com costas, em pe no meio.',
                    'Em cada metade: levantar Frente e Verso; passar cola (ou dupla-face) nas 2 orelhas do lado do meio e grudar por dentro da divisoria (4 pontos no total).',
                    'Em cada metade, lado de fora: dobrar as 2 orelhas para dentro, levantar a lateral e ROLAR a lateral interna por cima delas, encaixando as linguetas nas fendas do fundo.',
                    'Encher e fechar as 2 tampas (lingueta por dentro da frente). Kit pronto (ate ~250 g por lado; acima disso, amarrar com fita).',
                    'PARA DESTACAR: segurar uma metade em cada mao e puxar para lados opostos. O picote rompe a partir dos entalhes em V e saem 2 caixas completas.'])
    pc = Piece('caixa', 'Caixa', 'Box')
    h1, i = _metade(C, L, A, t)
    Bx, By, H = i['Bx'], i['By'], i['H']
    Hd = i['Hd']
    X2 = R(2 * Bx + 2 * Hd)
    h2, _ = _metade(C, L, A, t)
    # metade A (lado x<0 da faca = compartimento da DIREITA visto de frente); metade B espelhada (compartimento da ESQUERDA)
    for k, p in h1.panels.items():
        p.id = 'A' + k; p.pt = 'A: ' + p.pt
        p.parent = ('A' + p.parent) if p.parent else None
        pc.panels[p.id] = p
    mir = lambda pts: [(R(X2 - x), y) for x, y in pts]
    for k, p in h2.panels.items():
        p.id = 'B' + k; p.pt = 'B: ' + p.pt.replace('direita', 'esquerda'); p.en = p.en.replace('Right', 'Left').replace('right', 'left')
        p.parent = ('B' + p.parent) if p.parent else None
        p.pts = mir(p.pts)[::-1]
        if p.axis: p.axis = mir(p.axis)
        if p.cover: p.cover = mir(p.cover)[::-1]
        pc.panels[p.id] = p
    # re-enraizar a metade B na divisoria: BPD filho de APD (vinco-picote 180), BB filho de BPD
    bb, bpd = pc.panels['BB'], pc.panels['BPD']
    bb.parent, bb.axis, bb.angle = 'BPD', bpd.axis, 90
    xp = R(Bx + Hd)
    # (banca: corte + inventor + investigador) entalhe em V de 1,5 mm nas 2 pontas do picote: o rasgo comeca limpo
    vn = 1.5
    pc.panels['APD'].pts = [(Bx, 0.0), (R(xp - vn), 0.0), (xp, vn), (xp, R(By - vn)), (R(xp - vn), By), (Bx, By)]
    pc.panels['BPD'].pts = [(xp, vn), (R(xp + vn), 0.0), (R(X2 - Bx), 0.0), (R(X2 - Bx), By), (R(xp + vn), By), (xp, R(By - vn))]
    bpd.parent, bpd.axis, bpd.angle = 'APD', [(xp, vn), (xp, R(By - vn))], -180
    for nm, P in (('A', h1), ('B', h2)):
        for c_ in P.extra_cuts:
            pc.extra_cuts.append({**c_, 'pts': c_['pts'] if nm == 'A' else mir(c_['pts'])})
        for g in P.glue:
            pc.glue.append({**g, 'panel': nm + g['panel'], 'target': nm + g['target'], 'poly': g['poly'] if nm == 'A' else mir(g['poly'])})
        for n in P.no_art:
            pc.no_art.append({**n, 'poly': n['poly'] if nm == 'A' else mir(n['poly'])})
        for a in P.art:
            pc.art.append({**a, 'panel': nm + a['panel'], 'principal': (nm == 'A' and a['panel'] == 'T')})
        pc.so_cor += [nm + k for k in P.so_cor]
    for a in pc.art:
        if a['panel'] == 'BT': a['nota'] += ' (repetir a logo da tampa A: depois de destacar e outra caixa)'
    for k in ('APD', 'BPD'):
        pc.panels[k].role = 'divisoria'
        pc.panels[k].pt = pc.panels[k].pt.split(':')[0] + ': Divisoria (vira lateral)'
        pc.panels[k].en = 'Divider (becomes side wall)'
    # (banca: vinco) 350 g: picote ~4 / 1,5 (3/1 trinca na montagem: a dobra e para o lado impresso); pontes das pontas = 1,5 mm fixas
    corte, ponte = 4.0, 1.5
    Lp = By - 2 * vn
    n = int((Lp - ponte) // (corte + ponte)); corte = (Lp - (n + 1) * ponte) / n; y = vn + ponte
    for _ in range(n):
        pc.extra_cuts.append({'pts': [(xp, R(y)), (xp, R(y + corte))], 'closed': False, 'nome': 'vinco-picote (destacar)'}); y += corte + ponte
    pc.no_art.append({'poly': rect(xp - 2.0, 0, xp + 2.0, By), 'motivo': 'vinco-picote (borda rasgada fica no topo de cada lateral depois de destacar)', 'tipo': 'evitar_texto'})
    # 3D: metade A em x 0..Bx, divisorias em x = Bx (costas com costas), metade B em x Bx..2Bx
    pe = {'xdiv': (0, Bx), 'y0t': (1, R(t))}
    pe['x0i'] = h1.box['planos_extra']['x0i']; pe['x0e'] = h1.box['planos_extra']['x0e']
    pe['x1i'] = (0, R(2 * Bx - pe['x0i'][1])); pe['x1e'] = (0, R(2 * Bx - pe['x0e'][1]))
    pc.box = {'bbox': (0, R(2 * Bx), 0, By, -H, 0), 'faces': ['x0', 'x1', 'y0', 'y1', 'z0', 'z1'], 'planos_extra': pe}
    pc.checks += [('compartimento vinco a vinco = C + 3t (lado rolado) + t (divisoria) + 2 folgas', Bx, C + 4 * t + 1.0, 0.01),
                  ('tampa cobre a boca (Dl = By - t)', i['Dl'], By - t, 0.01),
                  ('divisoria = H - t', Hd, H - t, 0.01),
                  ('orelha da divisoria nao encosta na orelha da outra metade (vao >= 3 mm)', 2 * Hd - 2 * i['Ew'], max(3.0, 2 * Hd - 2 * i['Ew']), 0.01),
                  ('picote: pontes de 1,5 mm', ponte, 1.5, 0.01)]
    pc.cotas_h = [(-H - i['wE'] - i['Hi'], -H - i['wE'], '%g' % i['Hi']), (-H, 0, '%g' % H), (0, Bx, '%g' % Bx), (Bx, xp, '%g' % Hd), (xp, R(Bx + 2 * Hd), '%g' % Hd), (R(Bx + 2 * Hd), X2, '%g' % Bx)]
    pc.cotas_v = [(-H, 0, '%g' % H), (0, By, '%g' % By), (By, i['yH'], '%g' % H), (i['yH'], i['yH'] + i['Dl'], '%g' % i['Dl']), (i['yH'] + i['Dl'], i['yH'] + i['Dl'] + i['Tk'], '%g' % i['Tk'])]
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
