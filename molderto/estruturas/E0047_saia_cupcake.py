# -*- coding: utf-8 -*-
"""E0047 - Saia para cupcake / forminha decorativa (wrapper): faixa de tronco de cone, fecho de 2 fendas encaixadas (sem cola).
C = diametro do FUNDO (encaixa na forminha do cupcake); L = diametro da BOCA (em cima, L > C); A = altura vertical.
Planificado = setor de coroa circular (raio de baixo R1, de cima R2) + sobreposicao G com fenda de cima; fenda de baixo no inicio.
Uso: python E0047_saia_cupcake.py C L A [t] [--var borda=reta|ondulada|escalope]"""
import math
import numpy as np
from shapely.geometry import Polygon, Point, LineString
from molderto import Structure, Piece, R, fillet, cli

CODE, SLUG = 'E0047', 'saia_cupcake'
SIZES = [(45, 60, 35), (50, 68, 40), (60, 80, 48)]


def build(C, L, A, t=0.3, borda='reta'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert borda in ('reta', 'ondulada', 'escalope')
    assert 25 <= C <= 120 and C + 8 <= L <= 2 * C and 20 <= A <= 90, 'C 25-120; L entre C + 8 e 2C; A 20-90 mm'
    r1 = (C + t) / 2; r2 = (L + t) / 2
    s = math.hypot(A, r2 - r1)                 # geratriz (largura da faixa)
    R2 = s * r2 / (r2 - r1); R1 = R2 - s       # raios do setor plano
    TH = 2 * math.pi * r2 / R2                 # angulo do setor
    assert TH < 1.75 * math.pi, 'faixa muito "aberta" (L muito maior que C): angulo do setor > 315 graus'
    G = R(max(17.0, min(24.0, 0.18 * C + 8)))  # (banca vinco 27/11) sobreposicao: >= 8 mm de papel entre a fenda e a ponta
    thG = G / R1
    amp = {'ondulada': 3.5, 'escalope': 4.5}.get(borda, 0.0)   # (investigador r2) escalope = borda mais vendida
    lam = max(12.0, min(18.0, math.pi * L / round(math.pi * L / 15.0)))   # onda casa com o perimetro da boca (numero inteiro de ondas)
    nW = round(math.pi * (L + t) / lam)
    fase = 0.5 - (thG / 2) * nW / TH     # crista (u = 0,5) cai no meio da sobreposicao, onde ficam as 2 fendas
    st = Structure(CODE, SLUG, 'Saia para cupcake (forminha decorativa)',
                   'Cupcake wrapper', 'Alimentos',
                   'faixa de tronco de cone (coroa circular) com fecho de 2 fendas encaixadas, sem cola',
                   {'C': C, 'L': L, 'A': A, 'geratriz': R(s), 'raio_baixo_plano': R(R1), 'raio_cima_plano': R(R2), 'angulo_setor_graus': R(math.degrees(TH)),
                    'nota_arte': 'superficie conica: arte em arco (centro = centro dos arcos da faca); para_cima = radial para fora'}, t,
                   'Papel cartao 240-300 g (offset/couche) ou kraft 250 g; fibra correndo ao longo da GERATRIZ (do fundo para a boca, paralela ao eixo de curvatura: curva mais facil e nao abre). Nao vai ao forno (por fora da forminha de papel).', {'borda': borda},
                   ['Sem vinco: curvar a faixa com a impressao para fora.',
                    'Encaixar as duas fendas uma na outra: a fenda que vem de CIMA (na ponta mais comprida) entra na fenda que vem de BAIXO (na outra ponta), ate o fim das duas. As pontas se cruzam: cada uma fica por fora numa metade da altura.',
                    'Ajustar o cone e colocar o cupcake (ja na forminha de papel) por cima: o fundo da saia abraca a forminha.'])
    pc = Piece('saia', 'Saia', 'Wrapper')
    n = max(120, int((TH + thG) * R2 / (0.4 if borda == 'escalope' else 1.0)))
    def rtop(th):
        if not amp: return R2
        u = (th if th <= TH else th - TH) * nW / TH + fase   # (banca vinco/corte r1 escalope) fase: crista exatamente na fenda (theta = thG/2)
        if borda == 'escalope':   # arcos (|sen|) com vale suavizado (eps) + fechamento R1 abaixo
            e_ = 0.2; return R2 + amp * (math.sqrt(math.sin(math.pi * u) ** 2 + e_ * e_) - e_) / (math.sqrt(1 + e_ * e_) - e_)
        return R2 + amp * (1 - math.cos(2 * math.pi * u)) / 2
    top = [(rtop(th) * math.cos(th), rtop(th) * math.sin(th)) for th in np.linspace(0, TH + thG, n)]
    bot = [(R1 * math.cos(th), R1 * math.sin(th)) for th in np.linspace(TH + thG, 0, n)]
    band = Polygon(top + bot).buffer(0)
    # cantos da sobreposicao arredondados R4 (na ponta de fora); ponta do inicio (theta 0) R2
    band = band.buffer(-3.0, join_style=1).buffer(3.0, join_style=1)   # (banca corte) cantos R3
    if borda == 'escalope': band = band.buffer(1.5, join_style=1).buffer(-1.5, join_style=1)   # vales do escalope com R1,5 (sem canto vivo)
    # (banca corte/vinco 27/11) fendas = CORTE SIMPLES (largura zero) + boca em V de 1,2 mm na entrada + alivio O2,5 no fim (vazador padrao);
    # cada uma vai ate 50% + 0,5 mm da faixa (encaixe completo). Na borda ondulada a fenda de cima cai no vale ou na crista da onda.
    hs = s / 2 + 0.5; ra_ = 1.25
    per = TH / nW if amp else None
    thf = thG / 2
    def fenda(th, de_cima):
        u = np.array([math.cos(th), math.sin(th)]); v = np.array([-math.sin(th), math.cos(th)])
        re_ = rtop(th) if de_cima else R1
        sg = -1 if de_cima else 1
        rb = (R2 - hs) if de_cima else (R1 + hs)
        boca = Polygon([tuple(u * (re_ - sg * 2) - v * 1.8), tuple(u * (re_ + sg * 1.0)), tuple(u * (re_ - sg * 2) + v * 1.8)])   # (banca corte r2) boca 1,2 mm na borda, fundo 1 mm: cunha 62 graus
        linha = [tuple(np.round(u * (re_ + sg * 1.0), 4)), tuple(np.round(u * (rb - sg * ra_), 4))]
        furo = [(R(x), R(y)) for x, y in Point(*(u * rb)).buffer(ra_, 32).exterior.coords[:-1]]
        return boca, linha, furo
    thc_f = (TH + thf, thf)
    b1, l1, h1 = fenda(TH + thf, True); b2, l2, h2 = fenda(thf, False)
    g = band.difference(b1).difference(b2).buffer(0)
    if g.geom_type != 'Polygon': g = max(g.geoms, key=lambda q: q.area)
    for ln, hh, nome in ((l1, h1, 'fenda de cima'), (l2, h2, 'fenda de baixo')):
        pc.extra_cuts.append({'pts': [(R(x), R(y)) for x, y in ln], 'closed': False, 'nome': nome + ' (corte simples)'})
        pc.extra_cuts.append({'pts': hh, 'closed': True, 'nome': nome + ' - alivio O2,5'})
    f1 = LineString(l1).buffer(0.01).union(Polygon(h1)).union(b1); f2 = LineString(l2).buffer(0.01).union(Polygon(h2)).union(b2)
    pts = [(R(x), R(y)) for x, y in g.simplify(0.02).exterior.coords[:-1]]
    pp = pc.add('SAIA', 'Saia (face externa)', 'Wrapper (outer face)', 'face', pts)
    pp.label_dy = R(0.45 * s)
    # (banca vinco/arte 27/11) fendas cruzadas: cada ponta fica por fora numa metade da altura e por dentro na outra -> as 2 pontas = so cor (evitar_texto)
    for t0, t1 in ((0.0, thG + 2.0 / R1), (TH - 2.0 / R1, TH + thG + 0.2)):
        zona = [(0, 0)] + [(R(1.5 * R2 * math.cos(a)), R(1.5 * R2 * math.sin(a))) for a in np.linspace(t0, t1, 10)]
        pc.no_art.append({'poly': zona, 'motivo': 'emenda (fecho de fendas cruzadas: metade por fora, metade por dentro)', 'tipo': 'evitar_texto'})
    for ff in (f1, f2):
        fz = ff.buffer(0.6)
        pc.no_art.append({'poly': [(R(x), R(y)) for x, y in fz.exterior.coords[:-1]], 'motivo': 'fenda do fecho', 'tipo': 'proibido'})
    thc = TH / 2
    up = (R(math.cos(thc)), R(math.sin(thc)), 0.0)
    ra, rb = R1 + 0.2 * s + 3, R1 + 0.8 * s - 3
    wl = min(0.45 * math.pi * r1, 0.8 * C)
    d0 = (wl / 2) / ra; d1 = (wl / 2) / ra
    alogo = [(R(ra * math.cos(a)), R(ra * math.sin(a))) for a in np.linspace(thc + d0, thc - d0, 16)] + \
            [(R(rb * math.cos(a)), R(rb * math.sin(a))) for a in np.linspace(thc - d1, thc + d1, 16)]   # (banca arte) bordas em ARCO
    pc.art.append({'panel': 'SAIA', 'up3d': up, 'principal': True, 'area_logo': alogo,
                   'nota': 'superficie conica: desenhar em arco; para_cima = direcao radial (do fundo para a boca) no meio da faixa (frente, oposta ao fecho); girar texto pelo radial local. Estampa continua: repetir com periodo = angulo do setor (theta e theta + angulo caem no mesmo lugar); as 2 pontas (emenda) so cor'})
    pc.box = {'bbox': (-R2, R2, -R2, R2, 0, A), 'faces': [], 'teste_curvo': _teste(C, L, A, t, r1, r2, s, R1, R2, TH, thG, thf, hs, amp)}
    pc.checks.append(('papel entre a fenda e a ponta >= 8 mm', R(min(thf, thG - thf) * R1 >= 7.99), 1.0, 0.01))
    pc.checks += [('perimetro do fundo (arco R1) = pi (C + t)', R(TH * R1), R(math.pi * (C + t)), 0.05),
                  ('perimetro da boca (arco R2) = pi (L + t)', R(TH * R2), R(math.pi * (L + t)), 0.05),
                  ('geratriz = raiz(A^2 + ((L-C)/2)^2)', R(s), R(math.hypot(A, (L - C) / 2)), 0.01),
                  ('fendas somadas >= altura da faixa', R(2 * hs), R(s + 1.0), 0.01)]
    b = Polygon(pts).bounds
    pc.cotas_h = [(b[0], b[2], '%.1f' % (b[2] - b[0]))]
    pc.cotas_v = [(b[1], b[3], '%.1f' % (b[3] - b[1]))]
    st.pieces.append(pc)
    return st


def _teste(C, L, A, t, r1, r2, s, R1, R2, TH, thG, thf, hs, amp):
    """Montagem virtual: enrola a coroa no tronco de cone (psi = theta * 2pi/TH). Confere fundo (diametro C+t, z=0), boca (L+t, z=A),
    sobreposicao coincidente (theta = TH + u <-> u) e as 2 fendas no MESMO lugar 3D, cobrindo juntas toda a faixa."""
    k = 2 * math.pi / TH
    sa = (r2 - r1) / s; ca = A / s
    def mapa(rr, th):
        psi = th * k
        rad = r1 + (rr - R1) * sa; z = (rr - R1) * ca
        return np.array([rad * math.cos(psi), rad * math.sin(psi), z])
    def teste(pc, tol, polys, r, fails):
        P = pc.panels['SAIA'].pts
        e_b = 0; e_t = 0
        for x, y in P:
            rr = math.hypot(x, y); th = math.atan2(y, x) % (2 * math.pi)
            if th > TH + thG + 0.01 or th < 0.02 or th > TH - 0.02: continue
            Q = mapa(rr, th)
            if abs(rr - R1) < 0.3: e_b = max(e_b, abs(Q[2]), abs(2 * math.hypot(Q[0], Q[1]) - (C + t)))
            if abs(rr - R2) < 0.3 and not amp: e_t = max(e_t, abs(Q[2] - A), abs(2 * math.hypot(Q[0], Q[1]) - (L + t)))
        eo = max(float(np.linalg.norm(mapa(rr, TH + u) - mapa(rr, u))) for u in np.linspace(0, thG, 5) for rr in (R1 + 1, R1 + s / 2, R2 - 1))
        ef = float(np.linalg.norm(mapa(R1 + s / 2, TH + thf) - mapa(R1 + s / 2, thf)))
        cobre = (s - hs) <= hs          # fenda de cima desce ate R2-hs; a de baixo sobe ate R1+hs: juntas >= s
        err = max(e_b, e_t, eo, ef)
        r['5_erro_montagem_mm'] = R(err)
        r['5_metodo'] = 'curvo: coroa enrolada no tronco de cone; fundo e boca nos diametros, sobreposicao e fendas coincidem'
        r['5_fundo_mm'] = R(e_b); r['5_boca_mm'] = R(e_t); r['5_sobreposicao_mm'] = R(eo); r['5_fendas_coincidem_mm'] = R(ef)
        r['5_paineis_no_plano'] = bool(err <= tol and cobre)
        r['5_cola_encosta_no_alvo'] = True; r['5_caixa_fecha_sem_buracos'] = True; r['5_sem_faces_sobrepostas'] = True; r['5_vincos_extra_fecham'] = True
        if err > tol or not cobre: fails.append('montagem saia: fundo %.2f, boca %.2f, sobreposicao %.2f, fendas %.2f mm, cobre=%s' % (e_b, e_t, eo, ef, cobre))
    return teste


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
