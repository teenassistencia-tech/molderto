# -*- coding: utf-8 -*-
"""E0052 - Forminha de doces 4 petalas (forminha para doces finos / brigadeiro gourmet). Papel/cartao fino, SEM cola.
Fundo retangular + 4 paredes abertas para fora (inclinacao phi); os lados das paredes sao cortados na linha do canto 3D,
entao as paredes se encostam quando abertas. Borda: petala (arco) ou reta. O doce segura as paredes.
Canto do fundo com alivio em arco (R0,75 = O1,5): sem V vivo no pe da dobra.
C x L = fundo interno (medida da base do doce); A = altura vertical da parede (sem a petala).
Uso: python E0052_forminha_petalas.py C L A [t] [--var borda=petala|reta] [--var inclinacao=20]"""
import math
import numpy as np
from molderto import Structure, Piece, R, fillet, cli

CODE, SLUG = 'E0052', 'forminha_petalas'
SIZES = [(25, 25, 16), (32, 32, 20), (45, 45, 24)]
RAL = 0.75     # alivio do canto do fundo (O1,5)


def build(C, L, A, t=0.25, borda='petala', inclinacao='20'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    phi_g = float(inclinacao); phi = math.radians(phi_g)
    assert borda in ('petala', 'reta')
    assert 15 <= C <= 80 and 15 <= L <= 80 and 8 <= A <= 40, 'C e L 15 a 80; A 8 a 40'
    assert 5 <= phi_g <= 30, 'inclinacao 5 a 30 graus'
    Bx = R(C + t); By = R(L + t)
    Hs = R(A / math.cos(phi))                 # altura da parede medida na faca (inclinada)
    dx = R(A * math.tan(phi))                 # quanto a parede abre para cada lado no topo
    st = Structure(CODE, SLUG, 'Forminha de doces 4 pétalas', '4-petal candy cup (sweet liner)', 'Alimentos',
                   'forminha de doce (fundo + 4 paredes abertas, cantos cortados na linha do canto), sem cola',
                   {'C': C, 'L': L, 'A': A, 'inclinacao_graus': phi_g}, t, 'Papel offset/couche 150 a 180 g ou cartao 240 a 250 g (t ~0,25 mm); contato com alimento: papel proprio para alimento ou doce em papel-manteiga',
                   {'borda': borda, 'inclinacao': phi_g},
                   ['Vincar as 4 linhas azuis do fundo (dobrar para o lado sem impressao: a impressao fica por fora).',
                    'Levantar as 4 paredes (sem cola). Com o doce dentro, os lados das paredes se encostam nos cantos; vazia, a forminha abre um pouco mais (memoria do vinco, normal).',
                    'Colocar o doce: ele segura as paredes abertas. Para guardar, empilhar as forminhas abertas uma dentro da outra.'])
    pc = Piece('forminha', 'Forminha', 'Candy cup')
    # fundo com alivio em arco nos 4 cantos
    def arc(cx, cy, a0, a1, n=6):
        return [(R(cx + RAL * math.cos(math.radians(a0 + (a1 - a0) * k / n))), R(cy + RAL * math.sin(math.radians(a0 + (a1 - a0) * k / n)))) for k in range(n + 1)]
    base = arc(0, 0, 90, 0) + arc(Bx, 0, 180, 90) + arc(Bx, By, 270, 180) + arc(0, By, 0, -90)
    pc.add('B', 'Fundo', 'Base', 'face', base)
    walls = {}
    # parede: local (u ao longo do pe, v para fora); pe de RAL a W - RAL; lados do pe ate o canto do topo (-dx, Hs) e (W + dx, Hs)
    def wall_local(W):
        top_l = (-dx, Hs); top_r = (W + dx, Hs)
        pts = [(RAL, 0.0), (W - RAL, 0.0), top_r]
        if borda == 'petala':
            Wt = W + 2 * dx; sag = min(0.22 * Wt, 0.45 * A)   # (banca vinco 27/11) petala nao fica mole no tamanho G
            rr = (Wt * Wt / 4 + sag * sag) / (2 * sag)
            cxu = W / 2; cyv = Hs + sag - rr
            a0 = math.atan2(Hs - cyv, top_r[0] - cxu); a1 = math.atan2(Hs - cyv, top_l[0] - cxu)
            n = 24
            pts += [(cxu + rr * math.cos(a0 + (a1 - a0) * k / n), cyv + rr * math.sin(a0 + (a1 - a0) * k / n)) for k in range(1, n)]
        pts.append(top_l)
        rad = {2: 1.0, len(pts) - 1: 1.0}       # pontas das petalas R1
        return fillet(pts, rad, n=4)
    defs = {'PF': ('Parede da frente', 'Front wall', Bx, lambda u, v: (u, -v), [(RAL, 0.0), (Bx - RAL, 0.0)]),
            'PD': ('Parede direita', 'Right wall', By, lambda u, v: (Bx + v, u), [(Bx, RAL), (Bx, By - RAL)]),
            'PV': ('Parede de tras', 'Back wall', Bx, lambda u, v: (Bx - u, By + v), [(Bx - RAL, By), (RAL, By)]),
            'PE': ('Parede esquerda', 'Left wall', By, lambda u, v: (-v, By - u), [(0.0, By - RAL), (0.0, RAL)])}
    for pid, (pt, en, W, M, ax) in defs.items():
        loc = wall_local(W)
        pts = [M(u, v) for u, v in loc]
        pc.add(pid, pt, en, 'face', pts, 'B', ax, 90 - phi_g)
        walls[pid] = (W, M)
    pc.orient_axes()
    # ---- caixa montada: fundo em z = 0, paredes descem (z < 0) abrindo para fora; boca em z = -A
    c, s = math.cos(phi), math.sin(phi)
    pl = {'B': ((0, 0, 1.0), 0.0), 'PF': ((0, -c, s), 0.0), 'PV': ((0, c, s), R(c * By)), 'PE': ((-c, 0, s), 0.0), 'PD': ((c, 0, s), R(c * Bx))}
    zt = -A
    f3 = {'B': [(RAL, RAL, 0), (Bx - RAL, RAL, 0), (Bx - RAL, By - RAL, 0), (RAL, By - RAL, 0)],
          'PF': [(RAL, 0, 0), (Bx - RAL, 0, 0), (Bx + dx - 1.5, -dx, zt), (-dx + 1.5, -dx, zt)],
          'PV': [(RAL, By, 0), (Bx - RAL, By, 0), (Bx + dx - 1.5, By + dx, zt), (-dx + 1.5, By + dx, zt)],
          'PE': [(0, RAL, 0), (0, By - RAL, 0), (-dx, By + dx - 1.5, zt), (-dx, -dx + 1.5, zt)],
          'PD': [(Bx, RAL, 0), (Bx, By - RAL, 0), (Bx + dx, By + dx - 1.5, zt), (Bx + dx, -dx + 1.5, zt)]}
    pc.box = {'bbox': (-dx, Bx + dx, -dx, By + dx, -A - Hs, 0), 'faces': [], 'planos3d': pl, 'faces3d': f3}
    # canto: os lados de 2 paredes vizinhas caem na mesma linha 3D (encostam)
    F = pc.fold3d()
    def side3d(pid, which):
        W, M = walls[pid]
        a = M(RAL, 0.0) if which == 'l' else M(W - RAL, 0.0)
        b = M(-dx, Hs) if which == 'l' else M(W + dx, Hs)
        T = F[pid][0]
        return [(T @ np.array([p[0], p[1], 0, 1.0]))[:3] for p in (a, b)]
    cmax = 0.0
    for p1, p2 in (('PF', 'PD'), ('PD', 'PV'), ('PV', 'PE'), ('PE', 'PF')):
        a = side3d(p1, 'r'); b = side3d(p2, 'l')
        cmax = max(cmax, float(np.linalg.norm(a[1] - b[1])))       # cantos do topo coincidem
    gap0 = 0.0
    a = side3d('PF', 'r'); b = side3d('PD', 'l'); gap0 = float(np.linalg.norm(a[0] - b[0]))
    # ---- arte (por fora; para cima = boca da forminha)
    from shapely.geometry import Polygon as _P, box as _bx
    for pid in defs:
        a_ = {'panel': pid, 'up3d': (0, 0, -1), 'principal': pid == 'PF', 'nota': 'parede/petala (por fora). Arte pequena: inicial, selo ou padrao continuo. Impressao so por fora, longe do alimento.'}
        if pid == 'PF':     # (banca arte 27/11) area_logo = maior quadrado centrado dentro da area segura (3 mm)
            sp = _P(pc.panels['PF'].pts).buffer(-3.0, join_style=2)
            xc = Bx / 2; best = None
            y_top = max(yv for _, yv in pc.panels['PF'].pts); y_bot = min(yv for _, yv in pc.panels['PF'].pts)
            for k in range(1, 400):
                a = k * 0.1
                ok = None
                for j in range(0, 200):
                    yc = y_bot + (y_top - y_bot) * j / 199
                    if sp.contains(_bx(xc - a / 2, yc - a / 2, xc + a / 2, yc + a / 2)): ok = yc; break
                if ok is None: break
                best = (a, ok)
            assert best and best[0] >= 10, 'area de logo pequena demais'
            a, yc = best
            a_['area_logo'] = [(R(xc - a / 2), R(yc - a / 2)), (R(xc + a / 2), R(yc - a / 2)), (R(xc + a / 2), R(yc + a / 2)), (R(xc - a / 2), R(yc + a / 2))]
            area_logo_lado = a
        pc.art.append(a_)
    pc.so_cor = ['B']      # (banca arte 27/11) fundo aparece por baixo e recebe a sangria das paredes: so cor
    pc.so_cor_info = {'B': {'regra_cor': 'mesma cor de fundo das paredes (recebe 3 mm de sangria de cada parede)'}}
    pc.checks.append(('area_logo da parede da frente (lado do quadrado, mm, >= 10)', area_logo_lado, max(area_logo_lado, 10), 1e9))
    pc.checks += [('fundo vinco a vinco C = C + t', Bx, C + t, 0.01), ('fundo vinco a vinco L = L + t', By, L + t, 0.01),
                  ('parede na faca = A / cos(inclinacao)', Hs, A / math.cos(phi), 0.01),
                  ('cantos do topo de paredes vizinhas encostam no 3D (mm)', cmax, 0.0, 0.05),
                  ('fresta no pe do canto = alivio R0,75 x raiz 2 (some no topo)', gap0, RAL * math.sqrt(2), 0.02)]
    pc.cotas_h = [(-Hs, 0, '%.1f' % Hs), (0, Bx, '%g' % Bx), (Bx, Bx + Hs, '%.1f' % Hs)]
    pc.cotas_v = [(-Hs, 0, '%.1f' % Hs), (0, By, '%g' % By), (By, By + Hs, '%.1f' % Hs)]
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
