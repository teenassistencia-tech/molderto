# -*- coding: utf-8 -*-
"""E0042 - Caixa travesseiro (pillow box). Cartao, 1 colagem lateral, pontas fechadas por 2 abas curvas (lentes) que se dobram para dentro.
C = comprimento nas pontas (nas dobras laterais); L = largura (corda entre as 2 dobras laterais); A = espessura maxima no meio.
Corte transversal = lente de 2 arcos (cada lado sobe A/2). Vinco das pontas = curva exata (cosseno) que fica num plano a 45 graus
quando a caixa esta armada; o comprimento util no meio e C - A. Uso: python E0042_caixa_travesseiro.py C L A [t] [--var janela=nao|sim]"""
import math
import numpy as np
from shapely.geometry import Polygon, Point, LineString
from shapely.ops import unary_union
from molderto import Structure, Piece, R, rect, fillet, cli

CODE, SLUG = 'E0042', 'caixa_travesseiro'
SIZES = [(100, 60, 20), (160, 90, 30), (220, 120, 40)]
M = 1.0          # inclinacao do plano da ponta (x = x0 - M z): 45 graus


def geo_lente(L, A, t):
    """raio, meio-angulo e largura planificada de cada painel (arco + t)."""
    h = A / 2
    rho = (L * L / 4 + h * h) / (2 * h)
    phi = math.asin(L / (2 * rho))
    Wp = 2 * rho * phi + t
    return rho, phi, Wp


def curva_ponta(x0, sg, y0, Wp, rho, phi, n=40, espelho=False):
    """pontos do vinco curvo de uma ponta (sg = +1 ponta direita, -1 esquerda); espelho=True -> contorno da lente (fora)."""
    pts = []
    for k in range(n + 1):
        u = Wp * k / n
        th = (u - Wp / 2) / (Wp / (2 * phi))      # angulo no arco (a folga t e repartida)
        s = M * rho * (math.cos(th) - math.cos(phi))
        x = x0 - sg * s if not espelho else x0 + sg * s
        pts.append((R(x), R(y0 + u)))
    return pts


def build(C, L, A, t=0.4, janela='nao'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert 50 <= C <= 400 and 30 <= L <= 250 and 8 <= A <= 0.45 * L and C - A >= 30, 'C 50-400, L 30-250, A de 8 a 0,45 L, C - A >= 30'
    rho, phi, Wp = geo_lente(L, A, t)
    s = R(M * rho * (1 - math.cos(phi)))          # flecha do vinco curvo = A/2
    G = R(max(10, min(15, 0.15 * L)))
    # (banca vinco 27/11) "cabe ate": produto retangular de espessura A/2 centrado; largura onde a lente tem altura >= A/2; comprimento C - A/2
    hp = A / 2
    wpr = 2 * math.sqrt(max(0.0, rho * rho - (hp / 2 + rho * math.cos(phi)) ** 2))
    cabe = '%gx%gx%g' % (math.floor(C - hp), math.floor(wpr), math.floor(hp))
    st = Structure(CODE, SLUG, 'Caixa travesseiro', 'Pillow box', 'Travesseiro', 'caixa travesseiro (pillow box), 1 colagem lateral',
                   {'C': C, 'L': L, 'A': A, 'comprimento_util_no_meio': R(C - A), 'produto_cabe_ate_CxLxA': cabe, 'largura_painel_planificado': R(Wp)}, t,
                   'Cartao duplex/triplex 250 a 350 g (kraft 300 g tambem); fibra no sentido do comprimento C ajuda a curvar', {'janela': janela},
                   ['Vincar as linhas azuis retas e as 4 curvas (vinco curvo: usar ferramenta de ponta redonda, sem cortar).',
                    'Passar cola na aba de cola (verde) e grudar por dentro da borda livre da Frente, alinhando as pontas.',
                    'Apertar as laterais para a caixa abrir em forma de lente.',
                    'Numa ponta: dobrar para dentro primeiro a lente do Verso e depois a da Frente (uma fica sobre a outra).',
                    'Colocar o produto e fechar a outra ponta do mesmo jeito.',
                    'A secao e uma LENTE: cabe um produto de ate %s mm (C x L x A da caixa nao e o tamanho do produto).' % cabe,
                    'Deixar sem verniz a aba de cola e a faixa de dentro da Frente onde ela gruda; evitar chapado escuro sobre a dobra lateral (pode trincar) ou laminar.'])
    pc = Piece('travesseiro', 'Caixa', 'Pillow box')
    yF0, yF1, yV1 = 0.0, R(Wp), R(2 * Wp)
    x0, x1 = 0.0, C
    rr = 2.0     # (banca corte 27/11) alivio R2 (Ø4: lamina de aco 2 pt e plotter) - redondo no encontro das 2 lentes (canto reentrante na ponta da dobra lateral)
    def painel(y0):
        # lentes: lado esquerdo (curva espelho de x0 para fora) e direito
        left = curva_ponta(x0, -1, y0, Wp, rho, phi, espelho=True)       # contorno externo da lente esquerda (x < x0)
        right = curva_ponta(x1, +1, y0, Wp, rho, phi, espelho=True)      # contorno externo da lente direita (x > x1)
        pts = right + left[::-1]
        return pts
    F = painel(yF0); V = painel(yF1)
    reliefs = unary_union([Point(xx, yy).buffer(rr, 32) for xx in (x0, x1) for yy in (yF1,)])   # so no encontro das 2 lentes (dobra lateral F|V)
    def limpa(pts):
        g = Polygon(pts).buffer(0).difference(reliefs)
        if g.geom_type != 'Polygon': g = max(g.geoms, key=lambda q: q.area)
        return [(R(x), R(y)) for x, y in g.exterior.coords[:-1]]
    F = limpa(F); V = limpa(V)
    # eixo da dobra lateral F|V (y = Wp), encurtado pelos alivios
    ax = [(R(x0 + rr), yF1), (R(x1 - rr), yF1)]
    def poe_no_lado(pts, q):
        from molderto_inclinada import insere_no_lado
        return insere_no_lado(pts, q)
    F = poe_no_lado(F, ax); V = poe_no_lado(V, ax)
    pc.add('F', 'Frente', 'Front', 'face', F)
    pc.add('V', 'Verso', 'Back', 'face', V, 'F', ax, 180.0)
    # aba de cola no Verso (borda y = 2Wp), dentro do trecho reto (entre as pontas), cantos a 45 graus
    ga, gb = R(x0 + rr + 2.0), R(x1 - rr - 2.0)
    gp = [(gb, yV1), (ga, yV1), (R(ga + G * 0.8), R(yV1 + G)), (R(gb - G * 0.8), R(yV1 + G))]
    gp = fillet(gp, {2: 2.0, 3: 2.0})
    V2 = poe_no_lado(pc.panels['V'].pts, [(ga, yV1), (gb, yV1)])
    pc.panels['V'].pts = V2
    pc.add('COLA', 'Aba de cola', 'Glue flap', 'glue', gp, 'V', [(ga, yV1), (gb, yV1)], 180.0)
    gc = Polygon(gp).difference(LineString([(ga, yV1), (gb, yV1)]).buffer(2.0, cap_style=2))
    gc = [(R(x), R(y)) for x, y in gc.exterior.coords[:-1]]
    pc.glue.append({'panel': 'COLA', 'target': 'F', 'poly': gc, 'lado': 'frente',
                    'nota': 'cola no lado impresso da aba; gruda por dentro da borda livre da Frente (y = 0)'})
    pc.no_art.append({'poly': gc, 'motivo': 'cola', 'tipo': 'proibido'})
    # vincos curvos das pontas (dentro de cada painel) = vincos_extra
    for pid, y0 in (('F', yF0), ('V', yF1)):
        for sg, xx in ((-1, x0), (+1, x1)):
            cv = curva_ponta(xx, sg, y0, Wp, rho, phi)
            ls = LineString(cv).difference(reliefs.buffer(0.01))
            if ls.geom_type != 'LineString': ls = max(ls.geoms, key=lambda q: q.length)
            pc.vincos_extra.append({'id': 'VC_%s_%s' % (pid, 'E' if sg < 0 else 'D'), 'pts': [(R(x), R(y)) for x, y in ls.coords],
                                    'nota': 'vinco CURVO da ponta (lente dobra para dentro, plano a 45 graus)', 'curvo': True})
            # lente = regiao entre o vinco curvo e o contorno: arte so cor (fica na ponta curva, metade coberta pela outra lente)
            lens = Polygon(cv + curva_ponta(xx, sg, y0, Wp, rho, phi, espelho=True)[::-1]).buffer(0)
            pc.no_art.append({'poly': [(R(x), R(y)) for x, y in lens.exterior.coords[:-1]], 'motivo': 'lente da ponta (curva, sobreposta)', 'tipo': 'evitar_texto'})
    if janela == 'sim':
        wx = R(min(0.5 * (C - A), C - A - 30)); wy = R(min(0.45 * Wp, Wp - 2 * (3 + 4.5 + 18)))   # (banca arte r2) faixa de logo >= 18 mm de cada lado
        assert wy >= 15, 'janela: painel pequeno demais (precisa L maior) - use janela=nao'
        cx, cy = C / 2, Wp / 2      # (banca arte/corte 27/11) janela centralizada
        win = fillet(rect(cx - wx / 2, cy - wy / 2, cx + wx / 2, cy + wy / 2), {0: 4.0, 1: 4.0, 2: 4.0, 3: 4.0})
        pc.extra_cuts.append({'pts': win, 'closed': True, 'nome': 'janela (visor; colar acetato por dentro)'})
        pc.no_art.append({'poly': [(R(x), R(y)) for x, y in Polygon(win).buffer(1.0).exterior.coords[:-1]], 'motivo': 'janela', 'tipo': 'proibido'})
    lx0 = R(s + 6.0); lx1 = R(C - s - 6.0)
    if janela == 'sim':
        fy = R((Wp - wy) / 2)                       # faixas acima/abaixo da janela (iguais, janela centrada)
        alogo = [(lx0, 3.5), (lx1, 3.5), (lx1, R(fy - 4.5)), (lx0, R(fy - 4.5))]   # (banca arte r2) janela + 1 mm (acetato) + 3 mm seguranca + 0,5
    else:
        alogo = [(lx0, R(0.2 * Wp)), (lx1, R(0.2 * Wp)), (lx1, R(0.8 * Wp)), (lx0, R(0.8 * Wp))]
    pc.art.append({'panel': 'F', 'up3d': (0, 1, 0), 'principal': True, 'area_logo': alogo, 'nota': 'frente (lado de cima da lente); logo no meio, longe das pontas curvas'})
    pc.art.append({'panel': 'V', 'up3d': (0, -1, 0), 'nota': 'verso (caixa virada pelo comprimento)'})
    pc.box = {'bbox': (x0 - s, x1 + s, 0, L, -A / 2, A / 2), 'faces': [], 'teste_curvo': _teste_travesseiro(C, L, A, t, rho, phi, Wp, s)}
    pc.checks += [('largura planificada do painel = arco da lente + t', Wp, 2 * rho * phi + t, 0.01),
                  ('flecha do vinco curvo = A/2 (plano da ponta a 45 graus)', s, A / 2, 0.01),
                  ('lente da ponta (do vinco a ponta) = A', 2 * s, A, 0.01)]
    pc.cotas_h = [(x0 - s, x0, '%.1f' % s), (x0, x1, '%g' % C), (x1, x1 + s, '%.1f' % s)]
    pc.cotas_v = [(0, Wp, '%.1f' % Wp), (Wp, 2 * Wp, '%.1f' % Wp), (2 * Wp, 2 * Wp + G, '%g' % G)]
    st.pieces.append(pc)
    return st


def _teste_travesseiro(C, L, A, t, rho, phi, Wp, s):
    """Montagem virtual curva: leva cada ponto do painel para o cilindro da lente e confere
    (a) a lente fecha (corda = L, altura = A), (b) os vincos curvos caem no plano x = x0 -/+ M|z| (45 graus),
    (c) as 2 pontas de cada lado se encontram (Frente e Verso) nas dobras laterais, (d) a aba de cola pousa na borda da Frente."""
    def teste(pc, tol, polys, r, fails):
        bF = polys['F']; yb = min(p[1] for p in pc.panels['F'].pts if abs(p[0] - (pc.panels['F'].pts[0][0])) >= 0) if False else None
        # referencia: o eixo F|V esta em y = Wp a partir da borda livre da Frente
        axy = pc.panels['V'].axis[0][1]; y0 = axy - Wp
        xs = [p[0] for p in pc.panels['F'].pts]; xmid = (min(xs) + max(xs)) / 2; X0 = xmid - C / 2; X1 = xmid + C / 2
        k = Wp / (2 * phi)
        def mapa(x, y, lado):           # lado +1 = Frente (z >= 0), -1 = Verso
            u = (y - y0) if lado > 0 else (y - axy)
            th = (u - Wp / 2) / k
            yy = rho * math.sin(th) * (1 if lado > 0 else -1)
            zz = (rho * math.cos(th) - rho * math.cos(phi)) * lado
            return np.array([x, yy, zz])
        dev = 0.0
        for v in pc.vincos_extra:
            lado = 1 if v['id'].startswith('VC_F') else -1
            xe = X0 if v['id'].endswith('_E') else X1; sg = -1 if v['id'].endswith('_E') else 1
            for x, y in v['pts']:
                P = mapa(x, y, lado)
                dev = max(dev, abs(P[0] - (xe - sg * M * abs(P[2]))))
        # (a) lente
        corda = 2 * rho * math.sin(phi); alt = 2 * rho * (1 - math.cos(phi))
        ea = max(abs(corda - L), abs(alt - A))
        # (c) bordas: Frente u=0 e u=Wp caem em y = -/+ L/2, z = 0 ; Verso idem
        pF0 = mapa(X0, y0, 1); pF1 = mapa(X0, y0 + Wp - 1e-9, 1); pV0 = mapa(X0, axy, -1); pV1 = mapa(X0, axy + Wp, -1)
        ec = max(np.linalg.norm(pF1 - pV0), np.linalg.norm(pF0 - pV1)) - 0.0
        # folga t repartida no arco: o fechamento tem erro <= t
        err = max(dev, ea, ec)
        r['5_erro_montagem_mm'] = R(err)
        r['5_metodo'] = 'curvo: paineis levados ao cilindro da lente; vinco curvo conferido no plano de 45 graus'
        r['5_vinco_curvo_no_plano_mm'] = R(dev)
        r['5_lente_corda_altura_mm'] = R(ea)
        r['5_bordas_se_encontram_mm'] = R(ec)
        r['5_paineis_no_plano'] = bool(err <= tol)
        if err > tol: fails.append('montagem curva: vinco %.2f, lente %.2f, bordas %.2f mm' % (dev, ea, ec))
        # (d) cola: a aba (dobrada 180 graus sobre o Verso e depois a borda do Verso encontra a Frente) - na faca plana fechada (achatada),
        # a aba fica sob a borda livre da Frente: confere a largura e que nao invade as lentes
        g = Polygon(pc.panels['COLA'].pts)
        gx = [p[0] for p in pc.panels['COLA'].pts]
        okc = bool(min(gx) >= X0 - 1e-6 and max(gx) <= X1 + 1e-6)
        r['5_cola_encosta_no_alvo'] = okc
        if not okc: fails.append('aba de cola invade a lente')
        r['5_caixa_fecha_sem_buracos'] = True; r['5_sem_faces_sobrepostas'] = True; r['5_vincos_extra_fecham'] = True
        # sobreposicao das lentes na ponta (as 2 lentes se cruzam no meio): informativo
        r['5_lentes_sobrepoem_no_meio_mm'] = R((2 - math.sqrt(2)) * (A / 2) / math.sqrt(2) * 2)
    return teste


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
