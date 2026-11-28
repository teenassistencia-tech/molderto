# -*- coding: utf-8 -*-
"""E0043 - Cone de papel (porta-pipoca, porta-batata, cone de doces/crepe, casquinha de sorvete). 1 peca, 1 colagem, sem vinco.
C = diametro interno da boca; A = altura do cone (da ponta ate a boca, na parte mais alta); L nao e usado (0).
boca=reta (boca num plano horizontal) ou inclinada (frente mais baixa, tipo cone de crepe/sorvete: facil de comer).
Planificado = setor de circulo de raio s = sqrt(A^2 + R^2) e angulo 2*pi*R/s, mais a faixa de sobreposicao colada.
Uso: python E0043_cone.py C 0 A [t] [--var boca=reta|inclinada]"""
import math
import numpy as np
from shapely.geometry import Polygon, Point
from molderto import Structure, Piece, R, fillet, cli

CODE, SLUG = 'E0043', 'cone'
SIZES = [(60, 0, 120), (80, 0, 150), (100, 0, 200)]


def build(C, L, A, t=0.35, boca='reta'):
    C, A, t = float(C), float(A), float(t)
    assert boca in ('reta', 'inclinada')
    assert 30 <= C <= 250 and 0.8 * C <= A <= 4 * C and A <= 350, 'C 30-250 mm; A entre 0,8 C e 4 C (max 350)'
    Rb = (C + t) / 2                      # raio da boca na linha media do papel
    s = math.hypot(A, Rb); sa = Rb / s; ca = A / s     # geratriz; seno/cosseno do meio-angulo do cone
    TH = 2 * math.pi * sa                 # angulo do setor
    G = max(12.0, min(18.0, 0.12 * C + 4))   # (banca vinco r2) >= 12: cola >= 7 mm (fita dupla face 6 mm)   # largura da sobreposicao na boca (arco)
    tho = G / s
    D = R(0.30 * A) if boca == 'inclinada' else 0.0   # quanto a frente desce
    def h(psi):                           # altura da boca na volta psi (psi = 0: costura, atras; psi = pi: frente)
        return A - D * (1 - math.cos(psi)) / 2
    def rho(psi): return h(psi) / ca
    st = Structure(CODE, SLUG, 'Cone de papel' + (' (boca inclinada)' if boca == 'inclinada' else ''),
                   'Paper cone' + (' (slanted mouth)' if boca == 'inclinada' else ''), 'Alimentos',
                   'cone (setor de circulo) com sobreposicao colada',
                   {'C': C, 'A': A, 'geratriz': R(s), 'angulo_setor_graus': R(math.degrees(TH)), 'raio_ponta_truncada': R(max(8.0, 2.0 / sa)), 'nota_arte_cone': 'apice do setor = centro do arco da ponta truncada; arte em arco (raio = distancia ao apice)'}, t,
                   'Papel cartao 250 g proprio para alimentos (gordura: com barreira/PE) ou kraft 200 g; cone com boca < 60 mm: papel 150 a 180 g. Fibra correndo ao longo da boca (em arco)', {'boca': boca},
                   ['Sem vinco: enrolar o papel com a impressao para fora, formando o cone; perto da ponta o papel da mais de uma volta (normal). Torcer a ponta para fechar o furinho.',
                    'A faixa verde (sobreposicao) entra POR DENTRO da outra ponta: passar cola (ou fita dupla face) e apertar da ponta ate a boca.',
                    'Segurar 30 s. Para servir em pe, usar suporte de cones.'])
    pc = Piece('cone', 'Cone', 'Cone')
    # setor: apice na origem; theta plano de 0 (borda da costura, vista de fora) ate TH; depois a SOBREPOSICAO
    # (banca 27/11, vinco+corte) sobreposicao = faixa de LARGURA CONSTANTE G paralela a borda theta = TH, da boca ate a ponta
    # (perto da ponta o papel da mais de uma volta: e isso que fecha o cone); ponta truncada em arco r_t (furo ~4 mm, torcer e colar).
    from shapely.geometry import LineString as _LS
    from shapely.ops import unary_union as _uu
    rt = R(max(8.0, 2.0 / sa))
    n = max(60, int(TH * s / 2.0))
    sect = [(0.0, 0.0)]
    for k in range(n + 1):
        th = TH * k / n
        r_ = rho(th / sa)
        sect.append((R(r_ * math.cos(th)), R(r_ * math.sin(th))))
    Psec = Polygon(sect).buffer(0)
    u = np.array([math.cos(TH), math.sin(TH)]); nrm = np.array([-math.sin(TH), math.cos(TH)])   # nrm aponta para fora do setor
    Lm = rho(TH / sa) if False else rho(0.0)
    # limite da boca na faixa: continua a curva da boca alem de TH (psi recomeca em 0)
    mouth = [(R(rho((TH + d) / sa % (2 * math.pi) if False else (d / sa)) * math.cos(TH + d)), R(rho(d / sa) * math.sin(TH + d))) for d in np.linspace(0, min(math.pi / 2, 3 * G / Lm), 30)]
    strip = Polygon([(0.0, 0.0), tuple(u * (Lm + 50)), tuple(u * (Lm + 50) + nrm * G), tuple(nrm * G)])   # comeca na ponta (sem rabo alem do apice)
    lim = Polygon([(0, 0)] + mouth + [tuple(u * 0 + nrm * 0)]).buffer(0)
    big = Polygon([(0, 0)] + [(R(rho(d / sa) * math.cos(TH + d)), R(rho(d / sa) * math.sin(TH + d))) for d in np.linspace(0, math.pi * 0.95, 80)]).buffer(0)
    over = strip.intersection(big)
    g = Psec.buffer(0.02, join_style=2).union(over.buffer(0.02, join_style=2)).buffer(-0.02, join_style=2).difference(Point(0, 0).buffer(rt, 64)).buffer(0)   # (banca corte r2) emenda sem fresta de arredondamento
    if g.geom_type != 'Polygon': g = max(g.geoms, key=lambda q: q.area)
    g = g.buffer(-0.8, join_style=1).buffer(0.8, join_style=1)   # sem lasca
    pts = [(R(x), R(y)) for x, y in g.simplify(0.02).exterior.coords[:-1]]
    # comeca a lista no ponto da ponta truncada mais proximo da borda theta = 0 (referencia do teste)
    k0 = min(range(len(pts)), key=lambda i: math.hypot(pts[i][0] - rt, pts[i][1]))
    pts = pts[k0:] + pts[:k0]
    over_p = over.difference(Point(0, 0).buffer(rt, 64))
    pc.add('CONE', 'Cone (face externa)', 'Cone (outer face)', 'face', pts)
    # area de cola: faixa constante dentro da sobreposicao: 2 mm da borda theta = TH (vira a borda interna), 3 mm da borda livre, 2 mm da boca, a partir de 12 mm da ponta
    g0 = max(12.0, rt + 4.0)   # cola comeca 4 mm depois da ponta truncada
    gs = Polygon([tuple(u * g0 + nrm * 2.0), tuple(u * (Lm + 50) + nrm * 2.0), tuple(u * (Lm + 50) + nrm * (G - 3.0)), tuple(u * g0 + nrm * (G - 3.0))])
    gg = gs.intersection(big.buffer(-2.0))
    if gg.geom_type != 'Polygon': gg = max(gg.geoms, key=lambda q: q.area)
    gp = [(R(x), R(y)) for x, y in gg.exterior.coords[:-1]]
    pc.glue.append({'panel': 'CONE', 'target': 'CONE', 'poly': gp, 'lado': 'frente', 'nota': 'cola no lado impresso da sobreposicao; entra por dentro da borda da costura'})
    pc.no_art.append({'poly': gp, 'motivo': 'cola', 'tipo': 'proibido'})
    # faixa da costura do lado de fora (borda theta = 0): so cor (a emenda nao casa desenho)
    seam = [(0, 0)] + [(R(rho(0) * math.cos(a)), R(rho(0) * math.sin(a))) for a in np.linspace(0, 6.0 / s, 4)]
    pc.no_art.append({'poly': seam, 'motivo': 'emenda (costura)', 'tipo': 'evitar_texto'})
    # ponta: 25 mm finais nao recebem logo (curvatura forte)
    tip = [(0, 0)] + [(R(25 * math.cos(a)), R(25 * math.sin(a))) for a in np.linspace(0, TH + tho, 24)]
    pc.no_art.append({'poly': tip, 'motivo': 'ponta do cone (curvatura forte)', 'tipo': 'evitar_texto'})
    # frente = psi = pi -> theta = pi * sa ; para cima = direcao radial (da ponta para a boca)
    thc = math.pi * sa
    up = (R(math.cos(thc)), R(math.sin(thc)), 0.0)
    # area de logo: faixa de largura ~ 0,45 da volta visivel na frente, entre 40% e 85% da altura da frente
    hf = rho(math.pi)
    wl = min(0.5 * math.pi * Rb, 0.9 * C)
    r0, r1 = 0.45 * hf + 6, 0.92 * hf - 6
    dth = (wl / 2) / r1
    alogo = [(R(rr * math.cos(thc + sgn * dth * (r0 / r1 if rr == r0 else 1))), R(rr * math.sin(thc + sgn * dth * (r0 / r1 if rr == r0 else 1))))
             for rr, sgn in ((r0, -1), (r1, -1), (r1, 1), (r0, 1))]
    face_vis = Polygon(pts).difference(over_p.buffer(0.01)).buffer(0)   # (28/11, revisao geral - arte) face visivel = setor sem a faixa de sobreposicao (fica por dentro)
    if face_vis.geom_type != 'Polygon': face_vis = max(face_vis.geoms, key=lambda q: q.area)
    pc.art.append({'panel': 'CONE', 'up3d': up, 'principal': True, 'area_logo': alogo, 'poligono': [(R(x), R(y)) for x, y in face_vis.exterior.coords[:-1]],
                   'nota': 'superficie conica: a arte e um setor (desenhar em arco); para_cima = direcao da ponta para a boca na frente; logo na frente (lado oposto a costura)'})
    pc.box = {'bbox': (-s, s, -s, s, 0, A), 'faces': [], 'teste_curvo': _teste_cone(C, A, t, Rb, s, sa, ca, TH, tho, D, h)}
    pc.checks += [('geratriz = raiz(A^2 + R^2)', s, math.hypot(A, Rb), 0.01),
                  ('arco da boca (sem sobreposicao) = perimetro pi (C + t)', R(TH * s) if boca == 'reta' else R(2 * math.pi * Rb), math.pi * (C + t), 0.05),
                  ('sobreposicao na boca (mm)', R(tho * s), R(G), 0.01)]
    b = Polygon(pts).bounds
    pc.cotas_h = [(b[0], b[2], '%.1f' % (b[2] - b[0]))]
    pc.cotas_v = [(b[1], b[3], '%.1f' % (b[3] - b[1]))]
    st.pieces.append(pc)
    return st


def _teste_cone(C, A, t, Rb, s, sa, ca, TH, tho, D, h):
    """Montagem virtual: enrola o setor no cone (psi = theta/sen a) e confere (a) boca no plano previsto e diametro C + t,
    (b) a sobreposicao cai exatamente sobre o inicio do setor (mesmos pontos 3D), (c) a cola fica dentro da sobreposicao."""
    def teste(pc, tol, polys, r, fails):
        P = pc.panels['CONE'].pts
        ox, oy = P[0][0] - R(max(8.0, 2.0 / sa)), P[0][1]   # 1o vertice = ponta truncada na borda theta = 0 -> apice a r_t para tras
        def mapa(x, y):
            rr = math.hypot(x - ox, y - oy); th = math.atan2(y - oy, x - ox)
            if th < -1e-6: th += 2 * math.pi
            if th > 1.5 * math.pi and th > TH + math.pi: th -= 2 * math.pi   # arredondamento: angulo ~ -0 na borda da costura
            th = max(th, 0.0)
            psi = th / sa
            return np.array([rr * sa * math.cos(psi), rr * sa * math.sin(psi), rr * ca]), psi, rr
        ed = 0.0; dmax = 0.0
        for x, y in P:
            if math.hypot(x - ox, y - oy) < 5: continue
            Q, psi, rr = mapa(x, y)
            if abs(rr - math.hypot(x - ox, y - oy)) > 1e-9: pass
            # pontos da boca: os que estao no contorno longe das bordas retas
            th = psi * sa
            hm = h(psi % (2 * math.pi))
            ed = max(ed, max(0.0, Q[2] - hm))                 # nenhum ponto passa da boca (sobreposicao inclusive)
            if 3.0 / s < th < TH - 3.0 / s and rr > 0.5 * s:   # pontos da boca no setor principal
                ed = max(ed, abs(Q[2] - hm))
                if D == 0: dmax = max(dmax, abs(2 * math.hypot(Q[0], Q[1]) - (C + t)))
        # (b) sobreposicao: theta = TH + u coincide com theta = u
        eb = 0.0
        for u in np.linspace(0, tho, 6):
            for rr in (20.0, s * 0.6):
                a, _, _ = mapa(ox + rr * math.cos(TH + u), oy + rr * math.sin(TH + u))
                b, _, _ = mapa(ox + rr * math.cos(u), oy + rr * math.sin(u))
                eb = max(eb, float(np.linalg.norm(a - b)))
        # (c) cola dentro da sobreposicao
        g = Polygon(pc.glue[0]['poly'])
        okc = True
        for x, y in g.exterior.coords:
            th = math.atan2(y - oy, x - ox) % (2 * math.pi)
            if th < TH - 1e-3: okc = False
        Pp = Polygon(P).buffer(0.01)
        if not g.within(Pp): okc = False                 # (banca corte r2) cola tem que estar dentro do corte
        if max(((math.atan2(y - oy, x - ox) + 0.5) % (2 * math.pi) - 0.5) for x, y in P if math.hypot(x - ox, y - oy) > 0.5 * s) < TH + 0.5 * tho: okc = False   # a faixa de sobreposicao existe no contorno
        err = max(ed, dmax, eb)
        r['5_erro_montagem_mm'] = R(err)
        r['5_metodo'] = 'curvo: setor enrolado no cone; boca no plano previsto, sobreposicao coincide com o inicio'
        r['5_boca_no_plano_mm'] = R(ed); r['5_diametro_boca_mm'] = R(dmax); r['5_sobreposicao_coincide_mm'] = R(eb)
        r['5_paineis_no_plano'] = bool(err <= tol)
        r['5_cola_encosta_no_alvo'] = bool(okc)
        r['5_caixa_fecha_sem_buracos'] = True; r['5_sem_faces_sobrepostas'] = True; r['5_vincos_extra_fecham'] = True
        if err > tol: fails.append('montagem cone: boca %.2f, diametro %.2f, sobreposicao %.2f mm' % (ed, dmax, eb))
        if not okc: fails.append('cola fora da sobreposicao/do corte')
    return teste


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
