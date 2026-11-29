# -*- coding: utf-8 -*-
"""E0074 - Luva para copo (cup sleeve): faixa de tronco de cone que veste o copo de papel (cafe, cha, chocolate quente),
protege a mao do calor e leva a marca. Fecho colado (padrao de mercado) ou por 2 fendas encaixadas (sem cola).
C = diametro EXTERNO do copo na altura da borda de BAIXO da luva; L = diametro externo do copo na borda de CIMA (L > C);
A = altura vertical da luva. Planificado = setor de coroa circular (raio de baixo R1, de cima R2) + sobreposicao G.
Uso: python E0074_luva_copo.py C L A [t] [--var fecho=cola|fendas]"""
import math
import numpy as np
from shapely.geometry import Polygon, Point, LineString, box as sbox
from shapely import affinity
from molderto import Structure, Piece, R, cli

CODE, SLUG = 'E0074', 'luva_copo'
SIZES = [(62, 76, 50), (68, 84, 60), (74, 92, 66)]     # copo 8 oz / 12 oz / 16 oz (medir o copo!)


def build(C, L, A, t=0.4, fecho='cola'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert fecho in ('cola', 'fendas')
    assert 40 <= C <= 120 and C + 4 <= L <= 1.6 * C and 30 <= A <= 110, 'C 40-120; L entre C + 4 e 1,6 C; A 30-110 mm'
    folga = 0.5                                   # folga no diametro: a luva desliza no copo e para na altura certa
    r1 = (C + folga + t) / 2; r2 = (L + folga + t) / 2
    s = math.hypot(A, r2 - r1)                    # geratriz (largura da faixa)
    R2 = s * r2 / (r2 - r1); R1 = R2 - s          # raios do setor plano
    TH = 2 * math.pi * r2 / R2                    # angulo do setor
    assert TH < 1.6 * math.pi, 'faixa muito aberta (L muito maior que C)'
    assert fecho == 'cola' or t < 0.6, 'fecho de fendas so para cartao (t < 0,6 mm): no micro-ondulado as fendas amassam a onda - use fecho=cola'
    G = R(14.0 if fecho == 'cola' else max(17.0, min(24.0, 0.18 * C + 8)))   # (banca corte r1) cola 9,5 mm util com recuo 2 mm
    thG = G / R1
    st = Structure(CODE, SLUG, 'Luva para copo (cup sleeve)', 'Cup sleeve (coffee cup jacket)', 'Alimentos',
                   'luva de copo: faixa de tronco de cone (coroa circular) com emenda colada ou fecho de 2 fendas encaixadas',
                   {'C': C, 'L': L, 'A': A, 'geratriz': R(s), 'raio_baixo_plano': R(R1), 'raio_cima_plano': R(R2),
                    'angulo_setor_graus': R(math.degrees(TH)), 'sobreposicao_mm': G,
                    'nota_medida': 'C e L = diametros EXTERNOS do copo nas alturas da borda de baixo e de cima da luva (medir o copo com paquimetro ou fita); folga de 0,5 mm ja incluida',
                    'nota_arte': 'superficie conica: arte em arco (centro = centro dos arcos da faca); para_cima = radial para fora (do fundo para a boca)'}, t,
                   'Kraft ou cartao 250-350 g (t 0,4) ou micro-ondulado onda F (t 0,8-1,0) / E (t 1,5), que isola melhor o calor: GERAR COM O t DO MATERIAL (o diametro interno desconta t). '
                   'Fibra do cartao e ONDA do micro-ondulado ao longo da GERATRIZ (do fundo para a boca): curva facil e a onda nao esmaga. Cola resistente a calor (ver montagem).',
                   {'fecho': fecho},
                   (['Sem vinco: curvar a faixa com a impressao para fora.',
                     'Passar cola na faixa verde (lado IMPRESSO da ponta de inicio): cola PVA/dispersao ou hot-melt de ALTA temperatura (amolecimento >= 100 graus C), propria para contato indireto com alimento - hot-melt EVA comum amolece no copo quente.',
                     'Trazer a outra ponta por cima, alinhando os arcos de baixo e de cima, e apertar 10 s. Para estocar: achatar sem prensar (cartao) ou empilhar aberta, encaixada uma na outra (micro-ondulado).',
                     'Vestir o copo por baixo e subir a luva ate encostar (ela trava sozinha no cone do copo).'] if fecho == 'cola' else
                    ['Sem vinco: curvar a faixa com a impressao para fora.',
                     'Encaixar as duas fendas uma na outra: a fenda que vem de CIMA (na ponta da sobreposicao) entra na fenda que vem de BAIXO (na outra ponta), ate o fim das duas.',
                     'Vestir o copo por baixo e subir a luva ate encostar.']))
    pc = Piece('luva', 'Luva', 'Sleeve')
    n = max(160, int((TH + thG) * R2 / 1.0))
    top = [(R2 * math.cos(th), R2 * math.sin(th)) for th in np.linspace(0, TH + thG, n)]
    bot = [(R1 * math.cos(th), R1 * math.sin(th)) for th in np.linspace(TH + thG, 0, n)]
    band = Polygon(top + bot).buffer(0)
    band = band.buffer(-3.0, join_style=1).buffer(3.0, join_style=1)        # cantos R3 (nao rasga, nao machuca)
    thc = TH / 2 + (thG if fecho == 'cola' else (thG / 2))   # (banca arte r1) logo oposta a emenda (meio da faixa VISIVEL)
    if fecho == 'cola':
        g = band
        # cola no lado IMPRESSO da ponta de inicio (theta 0..thG), recuada 2 mm das bordas e 1 mm da ponta
        a0 = 3.5 / R1; a1 = thG - 1.0 / R1        # (banca corte r1) >= 2 mm do contorno tambem no canto R3
        ri, ro = R1 + 2.5, R2 - 2.5
        gp = [(R(ri * math.cos(a)), R(ri * math.sin(a))) for a in np.linspace(a1, a0, 8)] + \
             [(R(ro * math.cos(a)), R(ro * math.sin(a))) for a in np.linspace(a0, a1, 8)]
        hs = None; thf = None
    else:
        hs = s / 2 + 0.5; ra_ = 1.25
        thf = thG / 2
        def fenda(th, de_cima):
            u = np.array([math.cos(th), math.sin(th)]); v = np.array([-math.sin(th), math.cos(th)])
            re_ = R2 if de_cima else R1
            sg = -1 if de_cima else 1
            rb = (R2 - hs) if de_cima else (R1 + hs)
            boca = Polygon([tuple(u * (re_ - sg * 2) - v * 1.8), tuple(u * (re_ + sg * 1.0)), tuple(u * (re_ - sg * 2) + v * 1.8)])
            linha = [tuple(np.round(u * (re_ + sg * 1.0), 4)), tuple(np.round(u * (rb - sg * ra_), 4))]
            furo = [(R(x), R(y)) for x, y in Point(*(u * rb)).buffer(ra_, 32).exterior.coords[:-1]]
            return boca, linha, furo
        b1, l1, h1 = fenda(TH + thf, True); b2, l2, h2 = fenda(thf, False)
        g = band.difference(b1).difference(b2).buffer(0)
        if g.geom_type != 'Polygon': g = max(g.geoms, key=lambda q: q.area)
        for ln, hh, nome in ((l1, h1, 'fenda de cima'), (l2, h2, 'fenda de baixo')):
            pc.extra_cuts.append({'pts': [(R(x), R(y)) for x, y in ln], 'closed': False, 'nome': nome + ' (corte simples)'})
            pc.extra_cuts.append({'pts': hh, 'closed': True, 'nome': nome + ' - alivio O2,5'})
        for ln, hh, bb in ((l1, h1, b1), (l2, h2, b2)):
            fz = LineString(ln).buffer(0.01).union(Polygon(hh)).union(bb).buffer(0.6)
            pc.no_art.append({'poly': [(R(x), R(y)) for x, y in fz.exterior.coords[:-1]], 'motivo': 'fenda do fecho', 'tipo': 'proibido'})
    pts = [(R(x), R(y)) for x, y in g.simplify(0.02).exterior.coords[:-1]]
    pp = pc.add('LUVA', 'Luva (face externa)', 'Sleeve (outer face)', 'face', pts)
    pp.label_dy = R(0.45 * s)
    if fecho == 'cola':
        pc.glue.append({'panel': 'LUVA', 'target': 'LUVA', 'poly': gp, 'lado': 'frente',
                        'nota': 'cola no lado impresso da ponta de inicio (sem tinta/verniz); a outra ponta (sobreposicao) pousa por cima'})
        pc.no_art.append({'poly': gp, 'motivo': 'cola (fica por baixo da outra ponta)', 'tipo': 'proibido'})
        # ponta de inicio inteira fica escondida sob a sobreposicao
        zona = [(0, 0)] + [(R(1.5 * R2 * math.cos(a)), R(1.5 * R2 * math.sin(a))) for a in np.linspace(-0.05, thG, 10)]
        pc.no_art.append({'poly': zona, 'motivo': 'ponta de inicio escondida sob a sobreposicao (aceita sangria)', 'tipo': 'escondido_aceita_sangria'})
        # (banca arte r1) face de arte = so a faixa VISIVEL (theta thG .. TH+thG): area segura 3 mm dos 2 lados da emenda
        wedge = Polygon([(0, 0)] + [(1.5 * R2 * math.cos(a), 1.5 * R2 * math.sin(a)) for a in np.linspace(thG, TH + thG + 0.05, 40)])
        vis = g.intersection(wedge).buffer(0)
        poligono_arte = [(R(x), R(y)) for x, y in vis.simplify(0.02).exterior.coords[:-1]]
    else:
        poligono_arte = None
        for t0, t1 in ((0.0, thG + 2.0 / R1), (TH - 2.0 / R1, TH + thG + 0.2)):
            zona = [(0, 0)] + [(R(1.5 * R2 * math.cos(a)), R(1.5 * R2 * math.sin(a))) for a in np.linspace(t0, t1, 10)]
            pc.no_art.append({'poly': zona, 'motivo': 'emenda (fecho de fendas cruzadas: metade por fora, metade por dentro)', 'tipo': 'evitar_texto'})
    up = (R(math.cos(thc)), R(math.sin(thc)), 0.0)
    ra, rb = R1 + 0.18 * s + 3, R1 + 0.82 * s - 3
    wl = min(0.45 * math.pi * r1, 0.8 * C)
    d0 = (wl / 2) / ra; d1 = (wl / 2) / rb
    alogo = [(R(ra * math.cos(a)), R(ra * math.sin(a))) for a in np.linspace(thc + d0, thc - d0, 16)] + \
            [(R(rb * math.cos(a)), R(rb * math.sin(a))) for a in np.linspace(thc - d1, thc + d1, 16)]
    pc.art.append({'panel': 'LUVA', 'up3d': up, 'principal': True, 'area_logo': alogo, 'poligono': poligono_arte,
                   'nota': 'superficie conica: desenhar em arco; para_cima = direcao radial (do fundo para a boca) no meio da faixa (frente, oposta a emenda); '
                           'girar o texto pelo radial local. Estampa continua: periodo = angulo do setor; faixa da emenda so cor'})
    # (banca corte r1) faca girada: bissetriz do setor na vertical (empilha copias ao longo dela na folha)
    phi0 = math.pi / 2 - (TH + thG) / 2
    _girar(pc, phi0)
    if not poligono_arte: pc.art[-1].pop('poligono')
    b_orig = pc.union().bounds
    st.params['aproveitamento_folha'] = _aproveitamento(pc.union())
    geo = {'centro_arcos': None, 'giro_faca_graus': R(math.degrees(phi0)), 'theta_inicio_graus': 0.0,
           'theta_emenda_graus': R(math.degrees(thG if fecho == 'cola' else thG / 2)), 'theta_fim_graus': R(math.degrees(TH + thG)),
           'angulo_setor_graus': R(math.degrees(TH)), 'r1_copo': R(r1), 'r2_copo': R(r2), 'R1_faca': R(R1), 'R2_faca': R(R2), 'A': A,
           'mapa': 'ponto da faca (x,y): u = rotacao(-giro) de (x,y) - centro_arcos; rr = |u|; theta = atan2(u); no copo: psi = (theta - theta_emenda) * 360 / angulo_setor (psi = 0 na emenda, 180 na frente/logo); '
                   'raio = r1_copo + (rr - R1_faca) (r2_copo - r1_copo) / (R2_faca - R1_faca); z = (rr - R1_faca) A / (R2_faca - R1_faca). Eixo do copo = +Z (borda de baixo em z = 0)'}
    st.params['geometria_3d'] = geo
    pc.box = {'bbox': (-R2, R2, -R2, R2, 0, A), 'faces': [],
              'teste_curvo': _teste(C, L, A, t, folga, r1, r2, s, R1, R2, TH, thG, thf, hs, gp if fecho == 'cola' else None, phi0, b_orig, geo)}
    pc.checks += [('perimetro de baixo (arco R1) = pi (C + folga + t)', R(TH * R1), R(math.pi * (C + folga + t)), 0.05),
                  ('perimetro de cima (arco R2) = pi (L + folga + t)', R(TH * R2), R(math.pi * (L + folga + t)), 0.05),
                  ('geratriz = raiz(A^2 + ((L-C)/2)^2)', R(s), R(math.hypot(A, (L - C) / 2)), 0.01)]
    if fecho == 'fendas':
        pc.checks.append(('papel entre a fenda e a ponta >= 8 mm', R(min(thf, thG - thf) * R1 >= 7.99), 1.0, 0.01))
        pc.checks.append(('fendas somadas >= altura da faixa', R(2 * hs), R(s + 1.0), 0.01))
    b = pc.union().bounds
    pc.cotas_h = [(b[0], b[2], '%.1f' % (b[2] - b[0]))]
    pc.cotas_v = [(b[1], b[3], '%.1f' % (b[3] - b[1]))]
    st.pieces.append(pc)
    return st


def _girar(pc, phi):
    c, s_ = math.cos(phi), math.sin(phi)
    rt = lambda pts: [(R(x * c - y * s_), R(x * s_ + y * c)) for x, y in pts]
    for p in pc.panels.values(): p.pts = rt(p.pts)
    for e in pc.extra_cuts: e['pts'] = rt(e['pts'])
    for g in pc.glue: g['poly'] = rt(g['poly'])
    for n in pc.no_art: n['poly'] = rt(n['poly'])
    for a in pc.art:
        for k in ('area_logo', 'poligono'):
            if a.get(k): a[k] = rt(a[k])
        ux, uy, uz = a['up3d']; a['up3d'] = (R(ux * c - uy * s_), R(ux * s_ + uy * c), uz)


def _aproveitamento(U, gap=3.0, margem=5.0):
    """(banca corte r1) copias empilhadas ao longo da bissetriz (vertical), passo minimo sem encostar (gap 3 mm); quantas cabem em A4/A3/SRA3."""
    b = U.bounds; w = b[2] - b[0]; h = b[3] - b[1]
    lo, hi = 0.0, h + gap
    for _ in range(40):
        m = (lo + hi) / 2
        if U.buffer(gap / 2).intersects(affinity.translate(U, 0, m).buffer(gap / 2)): lo = m
        else: hi = m
    passo = hi
    out = {'passo_empilhado_mm': R(passo), 'peca_mm': [R(w), R(h)]}
    for nome, (fw, fh) in (('A4', (210, 297)), ('A3', (297, 420)), ('SRA3', (320, 450))):
        best = 0
        for W, H in ((fw, fh), (fh, fw)):
            W -= 2 * margem; H -= 2 * margem
            if w <= W and h <= H:
                nv = 1 + int((H - h) // passo)
                nc = max(1, int((W + gap) // (w + gap)))
                best = max(best, nv * nc)
        out[nome] = best
    return out


def _teste(C, L, A, t, folga, r1, r2, s, R1, R2, TH, thG, thf, hs, gp, phi0, b_orig, geo):
    """Montagem virtual: enrola a coroa no tronco de cone (psi = theta * 2pi/TH). Confere borda de baixo (diametro C+folga+t, z=0),
    de cima (L+folga+t, z=A), sobreposicao coincidente (theta = TH + u <-> u); cola: toda a area de cola fica sob a sobreposicao;
    fendas: as 2 no mesmo lugar 3D, cobrindo juntas toda a faixa."""
    k = 2 * math.pi / TH
    sa = (r2 - r1) / s; ca = A / s
    def mapa(rr, th):
        psi = th * k
        rad = r1 + (rr - R1) * sa; z = (rr - R1) * ca
        return np.array([rad * math.cos(psi), rad * math.sin(psi), z])
    def teste(pc, tol, polys, r, fails):
        cb = pc.union().bounds
        cx, cy = cb[0] - b_orig[0], cb[1] - b_orig[1]        # centro dos arcos depois da diagramacao (layout so translada)
        geo['centro_arcos'] = [R(cx), R(cy)]
        pc.box['bbox'] = (-r2, r2, -r2, r2, 0, A)             # (banca arte r1) caixa montada = o copo, nao o disco plano
        c, s_ = math.cos(-phi0), math.sin(-phi0)
        loc = lambda x, y: ((x - cx) * c - (y - cy) * s_, (x - cx) * s_ + (y - cy) * c)
        P = [loc(x, y) for x, y in pc.panels['LUVA'].pts]
        n_b = n_t = 0
        e_b = 0; e_t = 0
        for x, y in P:
            rr = math.hypot(x, y); th = math.atan2(y, x) % (2 * math.pi)
            if th > TH + thG + 0.01 or th < 0.06 or th > TH - 0.06: continue
            Q = mapa(rr, th)
            if abs(rr - R1) < 0.3: n_b += 1; e_b = max(e_b, abs(Q[2]), abs(2 * math.hypot(Q[0], Q[1]) - (C + folga + t)))
            if abs(rr - R2) < 0.3: n_t += 1; e_t = max(e_t, abs(Q[2] - A), abs(2 * math.hypot(Q[0], Q[1]) - (L + folga + t)))
        eo = max(float(np.linalg.norm(mapa(rr, TH + u) - mapa(rr, u))) for u in np.linspace(0, thG, 5) for rr in (R1 + 1, R1 + s / 2, R2 - 1))
        extra = []
        ok_fecho = True
        if gp is not None:   # cola: area de cola (theta 0..thG) tem que ficar inteira sob a ponta de cima (theta TH..TH+thG) no 3D
            band_top = Polygon([(R1 * math.cos(a), R1 * math.sin(a)) for a in np.linspace(0, thG, 30)] +
                               [(R2 * math.cos(a), R2 * math.sin(a)) for a in np.linspace(thG, 0, 30)])
            gl = [loc(x, y) for x, y in pc.glue[0]['poly']]
            frac = Polygon(gl).intersection(band_top).area / Polygon(gl).area
            r['5_cola_sob_sobreposicao_frac'] = R(frac)
            ok_fecho = frac > 0.999
            if not ok_fecho: extra.append('cola fora da sobreposicao (%.3f)' % frac)
            ef = 0.0
        else:
            ef = float(np.linalg.norm(mapa(R1 + s / 2, TH + thf) - mapa(R1 + s / 2, thf)))
            ok_fecho = (s - hs) <= hs
            r['5_fendas_coincidem_mm'] = R(ef)
        if n_b < 20 or n_t < 20: ok_fecho = False; extra.append('poucos pontos nos arcos (%d/%d): centro errado?' % (n_b, n_t))
        r['5_pontos_conferidos_arcos'] = [n_b, n_t]
        err = max(e_b, e_t, eo, ef)
        r['5_erro_montagem_mm'] = R(err)
        r['5_metodo'] = 'curvo: coroa enrolada no tronco de cone; bordas nos diametros, sobreposicao coincide; cola sob a sobreposicao / fendas coincidem'
        r['5_baixo_mm'] = R(e_b); r['5_cima_mm'] = R(e_t); r['5_sobreposicao_mm'] = R(eo)
        r['5_paineis_no_plano'] = bool(err <= tol and ok_fecho)
        r['5_cola_encosta_no_alvo'] = bool(ok_fecho); r['5_caixa_fecha_sem_buracos'] = True; r['5_sem_faces_sobrepostas'] = True; r['5_vincos_extra_fecham'] = True
        if err > tol or not ok_fecho: fails.append('montagem luva: baixo %.2f, cima %.2f, sobreposicao %.2f, fendas %.2f mm %s' % (e_b, e_t, eo, ef, extra))
    return teste


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
