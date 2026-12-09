# -*- coding: utf-8 -*-
"""E0071 - Caixa coracao (tampa e fundo), 2 pecas. Cartao.
Cada peca = base em forma de coracao + faixa de parede presa por vinco no lado reto direito da base;
a faixa contorna o coracao (curvas SEM vinco, so dobradas na mao; vinco de verdade so na ponta de baixo e na reentrancia de cima)
e e colada por DENTES dobrados para dentro sobre a base (cola no lado impresso do dente) + aba de emenda por dentro da parede reta.
C = largura interna do coracao; L = altura interna do coracao (ponta de baixo ate o topo dos lobulos); A = altura interna do fundo.
visor=coracao|redondo (03/12 5h17, Dia das Maes/Namorados): janela no topo da tampa (coracao = coracao menor com cantos R3, na parte
de cima entre os lobulos; redondo = bola), faixa da logo embaixo (acima da ponta), acetato colado por dentro DEPOIS de montar.
Mesma receita aprovada dos visores da E0092/E0093.
berco=sim (08/12 5h17, fila de bombons): 3a peca = berco-guia em forma de coracao (plataforma furada a 10-12 mm do fundo, 4 pernas
dobradas: 2 nos lados retos e 2 em cordas no alto dos lobulos), sem cola; furo d = 30,5 (forminha n. 4) ou d=34 (n. 5, passo 42).
Uso: python E0071_caixa_coracao.py C L A [t] [--var tampa=auto|total|altura_em_mm] [--var visor=nao|coracao|redondo] [--var berco=nao|sim] [--var d=auto|34]"""
import math
import numpy as np
from shapely.geometry import Polygon, LineString, Point, MultiPolygon
from shapely.affinity import translate as shapely_translate
from shapely.ops import unary_union
from molderto import Structure, Piece, R, fillet, cli, circle

CODE, SLUG = 'E0071', 'caixa_coracao'
SIZES = [(80, 74, 35), (120, 110, 45), (180, 165, 60)]
KA = 0.6          # afastamento dos centros dos lobulos = KA x raio (profundidade da reentrancia ~ 0,2 r)
SMAX = 10.0       # faceta maxima da parede curva (corda) em mm


def coracao(C, L, delta):
    """Contorno do coracao interno (largura C, altura L) deslocado 'delta' mm para fora.
    Devolve (vertices CCW a partir da ponta de baixo P, indice da reentrancia Q, info)."""
    r0 = C / 3.2; a = KA * r0
    d0 = L - r0                                   # ponta de baixo em y = -d0 (centros em y = 0)
    O = np.array([a, 0.0]); P0 = np.array([0.0, -d0])
    OP = P0 - O; D = np.linalg.norm(OP)
    assert D > r0 * 1.15, 'coracao baixo demais (L pequeno para C)'
    beta = math.acos(r0 / D)
    u = OP / D
    rot = lambda v, g: np.array([v[0] * math.cos(g) - v[1] * math.sin(g), v[0] * math.sin(g) + v[1] * math.cos(g)])
    cand = [rot(u, beta), rot(u, -beta)]
    nrm = max(cand, key=lambda v: v[0])           # normal (para fora) da reta direita = direcao centro -> ponto de tangencia
    rr = r0 + delta
    T = O + rr * nrm
    tdir = np.array([-nrm[1], nrm[0]])            # tangente da reta (de P para T)
    if tdir[1] < 0: tdir = -tdir
    s_ = -T[0] / tdir[0]                          # reta T + s tdir cruza x = 0
    P = T + s_ * tdir
    yq = math.sqrt(rr * rr - a * a)
    Q = np.array([0.0, yq])
    angT = math.atan2(nrm[1], nrm[0]); angQ = math.atan2(yq, -a)
    arc = angQ - angT
    n = max(4, int(math.ceil(rr * arc / SMAX)))
    hstep = arc / n / 2
    # vertices internos do arco no raio circunscrito (cordas tangentes ao lobulo): o interno nunca fica menor que C x L
    arcR = [O + (rr if k in (0, n) else rr / math.cos(hstep)) * np.array([math.cos(angT + arc * k / n), math.sin(angT + arc * k / n)]) for k in range(n + 1)]   # T ... Q
    arcL = [np.array([-p[0], p[1]]) for p in arcR[::-1]]                                                          # Q ... T_L
    V = [P] + arcR + arcL[1:]
    V = [(R(p[0]), R(p[1])) for p in V]
    return V, n + 1, {'r': rr, 'a': a, 'P': P, 'T': T, 'Q': Q, 'n_arco': n}


def _ext(V):
    N = len(V); e = []
    for i in range(N):
        a = np.subtract(V[i], V[i - 1]); b = np.subtract(V[(i + 1) % N], V[i])
        ang = math.atan2(a[0] * b[1] - a[1] * b[0], a @ b)
        e.append(ang)
    return e                                      # angulo externo em cada vertice (positivo = convexo)


def _gira(V, extra=0.0):
    """Gira o coracao para a parede reta P -> T_R ficar horizontal (faixa deitada na folha: melhor aproveitamento).
    extra = giro adicional (fundo girado 180 graus para encaixar debaixo da faixa da tampa)."""
    P, T = np.array(V[0]), np.array(V[1])
    d = P - T; phi = -math.atan2(d[1], d[0]) + extra
    c, s = math.cos(phi), math.sin(phi)
    return [(R(c * x - s * y), R(s * x + c * y)) for x, y in V], (R(-s), R(c))   # 'para cima' (reentrancia) girado


def peca_coracao(pc, V, iQ, Hw, t, up_paredes, nome_base, principal, por_baixo, giro=0.0):
    V, upB = _gira(V, giro)
    N = len(V)
    ext = _ext(V)
    pc.add('B', nome_base[0], nome_base[1], 'face', V)
    P, TR = np.array(V[0]), np.array(V[1])
    s0 = float(np.linalg.norm(TR - P))
    dr = (P - TR) / s0                            # direcao da faixa na faca (de T_R para P e alem)
    nout = np.array([dr[1], -dr[0]])              # aresta P->T_R (CCW): fora = direita do sentido P->T_R = -(direita de dr)
    nout = -nout if (np.array(V[2]) - P) @ nout > 0 else nout
    nin = -nout
    X = lambda u, v: (R(TR[0] + u * dr[0] + v * nout[0]), R(TR[1] + u * dr[1] + v * nout[1]))
    # sequencia da faixa: W0 = aresta 0 (T_R -> P), depois arestas N-1, N-2, ..., 1 (sentido horario)
    seq = [0] + list(range(N - 1, 0, -1))
    u = 0.0
    prev = None
    facetas = []
    for j, i in enumerate(seq):
        s = math.dist(V[i], V[(i + 1) % N])
        pid = 'W%d' % j
        v0 = 0.0 if j == 0 else t                 # (banca vinco) facetas com dente: vinco do dente t acima da base (o dente pousa SOBRE a base)
        pts = [X(u, v0), X(u + s, v0), X(u + s, Hw), X(u, Hw)]
        if j == 1: pts = [X(u, 0), X(u + 1.0, t), X(u + s, v0), X(u + s, Hw), X(u, Hw)]   # (banca corte) rampa no pe junto da ponta P (sem degrau de t sobre o vinco)
        cantos = [X(u, v0), X(u + s, v0), X(u + s, Hw), X(u, Hw)]
        if j == 0:
            p = pc.add(pid, 'Parede (faixa)', 'Wall (band)', 'face', pts, 'B', [X(0, 0), X(s, 0)], 90)
        else:
            vtx = (i + 1) % N                     # vertice comum entre esta aresta e a anterior da sequencia
            ang = math.degrees(ext[vtx])
            p = pc.add(pid, 'Parede', 'Wall', 'face', pts, prev, [X(u, 0 if j == 1 else t), X(u, Hw)], R(abs(ang)) if ang >= 0 else -R(abs(ang)))
            p.macio = not (vtx == 0 or vtx == iQ)  # vinco de verdade so na ponta de baixo (P) e na reentrancia (Q)
            p.reverso = (vtx == iQ)               # (banca vinco) reentrancia dobra para o lado impresso = VINCO REVERSO
            p.sem_nome = True
        facetas.append((pid, i, u, s)); pc.cantos = getattr(pc, 'cantos', {}); pc.cantos[pid] = cantos
        prev = pid; u += s
    pc.panels['W%d' % (N - 1)].sem_nome = True
    # aba de emenda (continua a ultima faceta e cola por dentro da W0, que e reta)
    gl = R(min(15.0, 0.35 * s0))
    tp = R(max(1.5, gl * math.tan(math.radians(12))))
    e0 = R(t + 1.1)                               # (banca vinco) a aba nao bate na base presa no pe da W0
    t12 = math.tan(math.radians(12))
    loc = [(u, t), (u + 1.1, e0), (u + gl, e0 + (gl - 1.1) * t12), (u + gl, Hw - gl * t12), (u, Hw)]   # (banca corte) rampas, sem degrau na raiz
    loc = fillet(loc, {2: 1.5, 3: 1.5})
    pfl = pc.add('E', 'Aba de emenda', 'Seam tab', 'glue', [X(u, t)] + [X(a, b) for a, b in loc[1:-1]] + [X(u, Hw)], prev, [X(u, t), X(u, Hw)], R(math.degrees(ext[1])))
    pfl.macio = True; pfl.sem_nome = False
    g = Polygon(pfl.pts).difference(LineString([X(u, t), X(u, Hw)]).buffer(2.0, cap_style=2))
    g = max(getattr(g, 'geoms', [g]), key=lambda q: q.area).buffer(-0.3, join_style=2).buffer(0.3, join_style=2)
    gc = [(R(x), R(y)) for x, y in g.exterior.coords[:-1]]
    pc.glue.append({'panel': 'E', 'target': 'W0', 'poly': gc, 'lado': 'frente',
                    'nota': 'cola no lado impresso da aba (sem tinta/verniz); gruda por dentro da parede reta (W0)'})
    pc.no_art.append({'poly': gc, 'motivo': 'cola', 'tipo': 'proibido'})
    # dentes na base da faixa (menos na W0, que ja e o vinco com a base)
    H0, HMIN, GAP, MARG = 8.0, 5.0, 1.0, math.radians(6)
    lado = lambda e: math.radians(15) if e < -1e-6 else max(e / 2 + MARG, math.radians(12))   # (banca corte) V de refugo >= 24 graus (30 na reentrancia)
    vmin = 180.0
    dentes = []; sem_dente = []
    for j, (pid, i, u0, s) in enumerate(facetas):
        if j == 0: continue
        va = (i + 1) % N; vb = i                  # na faixa: inicio da faceta = vertice va, fim = vertice vb
        aa = lado(ext[va]); ab = lado(ext[vb])
        if j == len(facetas) - 1: ab = math.radians(12)   # fim da faixa = emenda
        h = H0; ok = False
        while h >= HMIN - 1e-9:
            topw = s - 2 * GAP - h * (math.tan(aa) + math.tan(ab))
            if topw >= 3.0: ok = True; break
            h -= 0.5
        if not ok: sem_dente.append(pid); continue
        q = [(u0 + GAP, t), (u0 + s - GAP, t), (u0 + s - GAP - h * math.tan(ab), t - h), (u0 + GAP + h * math.tan(aa), t - h)]
        q = fillet(q, {2: 1.0, 3: 1.0})
        did = 'D%d' % j
        pts = [X(u0 + GAP, t), X(u0 + s - GAP, t)] + [X(a, b) for a, b in q[2:]]
        p = pc.add(did, 'Dente', 'Tab', 'glue', pts, pid, [X(u0 + GAP, t), X(u0 + s - GAP, t)], 90)
        p.sem_nome = True
        w = pc.panels[pid]
        if w.pts[1] == X(u0 + GAP, t): w.pts = w.pts[:2] + [X(u0 + s - GAP, t)] + w.pts[2:]   # rampa da ponta P ja termina no inicio do dente
        else: w.pts = [w.pts[0], X(u0 + GAP, t), X(u0 + s - GAP, t)] + w.pts[1:]   # vertices comuns exatos (contorno unido)
        dentes_lados = getattr(pc, '_lados', {}); dentes_lados[j] = (aa, ab); pc._lados = dentes_lados
        gg = Polygon(pts).difference(LineString([X(u0, t), X(u0 + s, t)]).buffer(2.0, cap_style=2))
        if gg.is_empty or gg.area < 4: continue
        gg = max(getattr(gg, 'geoms', [gg]), key=lambda q_: q_.area)
        gcd = [(R(x), R(y)) for x, y in gg.exterior.coords[:-1]]
        pc.glue.append({'panel': did, 'target': 'B', 'poly': gcd, 'lado': 'frente', 'nota': 'cola no lado impresso do dente; gruda por dentro, sobre a base'})
        pc.no_art.append({'poly': gcd, 'motivo': 'cola', 'tipo': 'proibido'})
        pc.no_art.append({'poly': pts, 'motivo': 'dente escondido dentro da caixa', 'tipo': 'escondido_aceita_sangria'})
        dentes.append((did, pid, i, h))
    # V de refugo entre dentes vizinhos (na faca: soma dos 2 chanfros)
    for j in range(2, len(facetas)):
        if j in pc._lados and j - 1 in pc._lados:
            vmin = min(vmin, math.degrees(pc._lados[j][0] + pc._lados[j - 1][1]))
    pc.checks.append(('menor V de refugo entre dentes (graus, minimo 20)', R(vmin), R(max(vmin, 20.0)), 0.01))
    pc.dados = {'facetas': facetas, 'dentes': dentes, 'sem_dente': sem_dente, 's0': s0, 'gl': gl, 'Hw': Hw, 'ext': ext}
    # arte: base (coracao) + as 2 paredes retas; facetas curvas = so cor (faixa continua)
    pc.art.append({'panel': 'B', 'up3d': (upB[0], upB[1], 0), 'principal': principal,
                   'nota': ('topo da tampa (logo); para cima = reentrancia do coracao' if not por_baixo else 'face de BAIXO (externa) do fundo; para cima = reentrancia')})
    iL = next(j for j, (pid, i, u0, s) in enumerate(facetas) if i == N - 1)
    ld = ('esquerdo', 'direito') if por_baixo else ('direito', 'esquerdo')   # (banca arte) fundo virado: lados conforme a caixa MONTADA vista de frente (ponta para o observador)
    nota_f = '; logo/texto so na area segura; o fundo (cor/padrao) da faixa inteira e continuo e da a volta'
    pc.art.append({'panel': 'W0', 'up3d': up_paredes, 'nota': 'parede reta do lado %s (texto curto)' % ld[0] + nota_f})
    pc.art.append({'panel': 'W%d' % iL, 'up3d': up_paredes, 'nota': 'parede reta do lado %s (texto curto)' % ld[1] + nota_f})
    pc.so_cor = [pid for j, (pid, i, u0, s) in enumerate(facetas) if j not in (0, iL)]
    pc.so_cor_info = {pid: {'regra_cor': 'faixa da parede curva: fundo continuo (cor/padrao) que da a volta, sem logo nem texto', 'cor_de': 'W0'} for pid in pc.so_cor}
    pc.Vg = V; pc.upB = upB
    return facetas


def _teste(V, iQ, Hw, t):
    def f(pc, tol, polys, r, fails):
        f3 = pc.fold3d()
        V = [tuple(q) for q in pc.panels['B'].pts]          # base ja transladada pelo layout
        N = len(V)
        d = pc.dados
        Bp = Polygon(V)
        # paredes: cada faceta tem que cair no quadrilatero vertical da aresta do coracao (z de 0 a -Hw)
        err = 0.0
        off = np.subtract(pc.panels['B'].pts[0], pc.Vg[0])
        cant = lambda pid: (f3[pid][0] @ np.array([[x + off[0], y + off[1], 0, 1] for x, y in pc.cantos[pid]]).T)[:3].T
        for j, (pid, i, u0, s) in enumerate(d['facetas']):
            z0 = 0.0 if j == 0 else -t            # facetas com dente: pe t acima da base (dente sobre a base)
            a, b = np.array(V[i] + (z0,)), np.array(V[(i + 1) % N] + (z0,))
            alvo = [a, b, np.array(V[(i + 1) % N] + (-Hw,)), np.array(V[i] + (-Hw,))]
            P3 = cant(pid)
            # correspondencia: faceta da faixa vai de V[i+1] (u0) para V[i] (u0+s)
            esp = [alvo[1], alvo[0], alvo[3], alvo[2]]
            e = max(float(np.linalg.norm(P3[k] - esp[k])) for k in range(4))
            err = max(err, e)
        # base no plano z = 0
        err = max(err, float(np.abs(f3['B'][1][:, 2]).max()))
        r['5_erro_montagem_mm'] = R(err)
        r['5_paineis_no_plano'] = bool(err <= tol)
        if err > tol: fails.append('faixa nao contorna o coracao (erro %.2f mm)' % err)
        # dentes: no plano da base, dentro da base, sem se sobrepor
        db = []; proj = {}
        for did, pid, i, h in d['dentes']:
            P3 = f3[did][1]
            if float(np.abs(P3[:, 2] + t).max()) > 0.05: db.append((did, 'fora do plano (base + t)'))
            pg = Polygon(P3[:, :2]).buffer(0); proj[did] = pg
            if pg.difference(Bp.buffer(-t / 2)).area > 0.05 * pg.area: db.append((did, 'sai da base'))
        ks = list(proj); ov = []
        for x in range(len(ks)):
            for y in range(x + 1, len(ks)):
                ar = proj[ks[x]].intersection(proj[ks[y]]).area
                if ar > 0.3: ov.append((ks[x], ks[y], R(ar)))
        r['5_sem_faces_sobrepostas'] = not ov
        if ov: fails.append('dentes sobrepostos na base: %s' % ov)
        # cola dos dentes encosta na base; aba de emenda dentro da W0
        gb = list(db)
        for g in pc.glue:
            Pg = (f3[g['panel']][0] @ np.array([[x, y, 0, 1] for x, y in g['poly']]).T)[:3].T
            if g['target'] == 'B':
                pg = Polygon(Pg[:, :2]).buffer(0)
                if pg.intersection(Bp).area < 0.9 * pg.area: gb.append((g['panel'], 'cola fora da base'))
            else:
                T0, P30 = f3['W0']
                n = np.cross(P30[1] - P30[0], P30[3] - P30[0]); n /= np.linalg.norm(n)
                dist = float(np.abs((Pg - P30[0]) @ n).max())
                if dist > tol: gb.append((g['panel'], 'aba de emenda fora do plano da W0 (%.2f)' % dist)); continue
                ex = P30[1] - P30[0]; ex /= np.linalg.norm(ex); ez = np.cross(n, ex)
                pw = Polygon([((p - P30[0]) @ ex, (p - P30[0]) @ ez) for p in P30]).buffer(0)
                pg = Polygon([((p - P30[0]) @ ex, (p - P30[0]) @ ez) for p in Pg]).buffer(0)
                if pg.intersection(pw).area < 0.9 * pg.area: gb.append((g['panel'], 'aba de emenda nao pousa na W0'))
        r['5_cola_encosta_no_alvo'] = not gb
        if gb: fails.append('cola/dentes: %s' % gb)
        # faixa fecha: fim da ultima faceta coincide com o inicio da W0 (ponto de tangencia T_R)
        last = d['facetas'][-1][0]
        fe = float(np.linalg.norm(cant(last)[1] - np.array(V[1] + (-t,))))
        r['5_caixa_fecha_sem_buracos'] = bool(fe <= tol)
        if fe > tol: fails.append('faixa nao fecha na emenda (%.2f mm)' % fe)
        r['5_vincos_extra_fecham'] = True
        r['5_metodo'] = 'curvo: faixa facetada contorna o coracao (cordas de <= %g mm), dentes no plano da base, emenda na parede reta' % SMAX
        r['5_dentes'] = len(d['dentes']); r['5_facetas_sem_dente'] = d['sem_dente']
    return f


class _St(Structure):
    def layout(self, gap=34):
        """(banca corte) tampa em cima; fundo girado 180 graus encaixado com o coracao debaixo da faixa da tampa (minimo 8 mm entre pecas)."""
        tp, f = self.pieces[:2]
        for pc in (tp, f): pc.orient_axes()
        b = tp.bounds(); tp.translate(-b[0], -b[1])
        bt = tp.bounds(); bf = f.bounds()
        f.translate(bt[2] - bf[2], bt[1] - bf[3] - 50)   # comeca bem abaixo, alinhado pela direita; o coracao do fundo sobe para baixo dos dentes da tampa
        Ut = tp.union()
        step = 1.0
        while f.union().distance(Ut) > 8.0 + step:
            f.translate(0, step)
        while f.union().distance(Ut) < 8.0:
            f.translate(0, -0.1)
        Uf = f.union(); bb = Ut.union(Uf).bounds
        self.folha_conjunta = (R(bb[2] - bb[0]), R(bb[3] - bb[1]))
        w_, h_ = sorted((bb[2] - bb[0] + 16, bb[3] - bb[1] + 16))
        fol = next((n for n, (a_, c_) in (('A4', (210, 297)), ('A3', (297, 420)), ('SRA3', (320, 450)), ('33 x 48 cm', (330, 480)), ('A2', (420, 594)), ('66 x 96 cm', (660, 960)), ('72 x 102 cm', (720, 1020))) if w_ <= a_ and h_ <= c_), 'maior que 72 x 102 cm')
        self.params['planificado_conjunto_mm'] = list(self.folha_conjunta)
        self.params['folha_minima_conjunta'] = '%.0f x %.0f mm (%s)' % (w_, h_, fol)
        self.montagem = [m for m in self.montagem if not m.startswith('Folha minima')] + ['Folha minima com as 2 pecas encaixadas: %.0f x %.0f mm (%s).' % (w_, h_, fol)]
        if len(self.pieces) > 2:   # (08/12 05h17) berco de bombons: 3a peca a direita (10 mm entre pecas)
            bc = self.pieces[2]; bc.orient_axes()
            bb_ = bc.bounds(); U2 = Ut.union(Uf).bounds
            bc.translate(U2[2] + 12.0 - bb_[0], U2[1] - bb_[1])
            while bc.union().distance(Ut.union(Uf)) > 10.0 + 1.0: bc.translate(-1.0, 0)
            while bc.union().distance(Ut.union(Uf)) < 10.0: bc.translate(0.1, 0)
            bbb = bc.bounds()
            self.params['berco']['planificado_mm'] = [R(bbb[2] - bbb[0]), R(bbb[3] - bbb[1])]
            dx_, dy_ = np.array(bc.panels['P'].pts[0]) - bc._ref
            self.params['berco']['ponta_xy'] = [R(bc._pontos[0][0] + dx_), R(bc._pontos[0][1] + dy_)]
            self.params['berco']['reentrancia_xy'] = [R(bc._pontos[1][0] + dx_), R(bc._pontos[1][1] + dy_)]
            ba = unary_union([Ut, Uf, bc.union()]).bounds
            w3, h3 = sorted((ba[2] - ba[0] + 16, ba[3] - ba[1] + 16))
            fol3 = next((n for n, (a_, c_) in (('A4', (210, 297)), ('A3', (297, 420)), ('SRA3', (320, 450)), ('33 x 48 cm', (330, 480)), ('A2', (420, 594)), ('66 x 96 cm', (660, 960)), ('72 x 102 cm', (720, 1020))) if w3 <= a_ and h3 <= c_), 'maior que 72 x 102 cm')
            self.params['folha_minima_3_pecas'] = '%.0f x %.0f mm (%s)' % (w3, h3, fol3)
            self.montagem.append('Folha minima com as 3 pecas (tampa, fundo e berco): %.0f x %.0f mm (%s). O berco tambem pode sair em folha separada (%.0f x %.0f mm).' % (w3, h3, fol3, bbb[2] - bbb[0], bbb[3] - bbb[1]))


def build(C, L, A, t=0.4, tampa='auto', visor='nao', berco='nao', d='auto'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert berco in ('nao', 'sim'), 'berco = nao ou sim'
    assert visor in ('nao', 'coracao', 'redondo'), 'visor = nao, coracao ou redondo'
    if visor == 'coracao': assert C >= 120, 'visor coracao: C minimo 120 mm (abaixo disso a moldura + faixa da logo nao deixam janela util; use visor=redondo)'
    if visor == 'redondo': assert C >= 120, 'visor redondo: C minimo 120 mm (abaixo disso a bola fica pequena demais)'
    assert 80 <= C <= 250 and 25 <= A <= 120, 'limites: C 80 a 250 mm (coracao menor: lobulo de raio < 25 mm nao contorna em cartao), A 25 a 120 mm'
    assert 0.8 * C <= L <= 1.1 * C, 'proporcao do coracao: L entre 0,8 C e 1,1 C'
    hmin = 18.0
    if tampa == 'auto': At = R(max(hmin, round(0.45 * A)))
    elif tampa == 'total': At = A
    else: At = float(tampa)
    assert hmin <= At <= A + 0.01, 'altura da tampa entre %g mm e A' % hmin
    folga = 1.0 if C <= 150 else 1.5               # parede curva: folga maior que caixa reta
    dB = R(t / 2)                                  # vinco no meio da parede do fundo
    dT = R(t + folga + t / 2)                      # tampa: parede do fundo (t) + folga + meia parede da tampa
    Hw = R(A + t / 2); Ht = R(At + t / 2)
    st = (_StV if visor != 'nao' else _St)(CODE, SLUG, 'Caixa coração (tampa e fundo)', 'Heart box (lid and base)', 'Formatos especiais',
                   'tampa e fundo de base coracao: faixa de parede curva presa por vinco no lado reto + dentes colados na base',
                   {'C': C, 'L': L, 'A': A, 'altura_tampa': At, 'folga_tampa': folga}, t,
                   ('Cartao duplex/triplex 250 a 300 g' + (' (ou triplex 350 g: lobulo largo/parede alta)' if (C >= 150 or A >= 80) else '') + '; FIBRA paralela a altura da parede (perpendicular ao comprimento da faixa): a faixa curva facil e a parede fica firme'), dict({'tampa': tampa}, **({'visor': visor} if visor != 'nao' else {})),
                   ['Vincar so as linhas azuis: base x parede reta, dentes, ponta de baixo e reentrancia de cima. As curvas NAO tem vinco.',
                    'Antes de colar, passar a faixa por cima da quina da mesa (lado sem impressao para dentro) para ela pegar a curva dos lobulos.',
                    'FUNDO: dobrar a parede reta (presa na base) para cima e dobrar todos os dentes para dentro.',
                    'Contornar o coracao com a faixa: dobrar na ponta de baixo, subir pelo lado esquerdo, fazer a curva do lobulo, dobrar para dentro na reentrancia de cima e fazer o lobulo direito.',
                    'Passar cola no lado impresso de cada dente e apertar o dente sobre a base, por dentro (ir colando de pouco em pouco, seguindo a faixa).',
                    'Por ultimo colar a aba de emenda por dentro da parede reta.',
                    'Reentrancia de cima = VINCO REVERSO: dobra para o lado impresso (para dentro da caixa).',
                    'TAMPA: montar do mesmo jeito (e um pouco maior e mais baixa). A tampa so encaixa com as reentrancias alinhadas.'])
    VB, iQ, infB = coracao(C, L, dB)
    VT, iQt, infT = coracao(C, L, dT)
    VI, _, _ = coracao(C, L, 0.0)
    tp = Piece('tampa', 'Tampa', 'Lid')
    peca_coracao(tp, VT, iQt, Ht, t, (0, 0, 1), ('Tampa (topo)', 'Lid top'), True, False)
    VTo, VT = VT, tp.Vg
    tp.box = {'bbox': (min(x for x, y in VT), max(x for x, y in VT), min(y for x, y in VT), max(y for x, y in VT), -Ht, 0), 'faces': [],
              'teste_curvo': _teste(VT, iQt, Ht, t)}
    if visor != 'nao':
        _visor(st, tp, VI, VTo, visor, C, L, t)
    f = Piece('fundo', 'Fundo', 'Base')
    peca_coracao(f, VB, iQ, Hw, t, (0, 0, -1), ('Fundo (por baixo)', 'Base (underside)'), False, True, math.pi)
    VBo, VB = VB, f.Vg
    f.box = {'bbox': (min(x for x, y in VB), max(x for x, y in VB), min(y for x, y in VB), max(y for x, y in VB), -Hw, 0), 'faces': [],
             'teste_curvo': _teste(VB, iQ, Hw, t)}
    pI = Polygon(VI)
    for pc, V, Vo, dd, H, a_ in ((tp, VT, VTo, dT, Ht, At), (f, VB, VBo, dB, Hw, A)):
        pg = Polygon(Vo)
        perim = sum(math.dist(V[k], V[(k + 1) % len(V)]) for k in range(len(V)))
        faixa = sum(s for pid, i, u0, s in pc.dados['facetas'])
        pc.checks += [('largura do coracao vinco a vinco = C + 2 x deslocamento', R(pg.bounds[2] - pg.bounds[0]), C + 2 * dd + 0.4, 0.45),
                      ('comprimento da faixa = perimetro da base (cordas)', R(faixa), perim, 0.05),
                      ('altura da parede = altura + t/2 (medida na faca)', R(H), a_ + t / 2, 0.01),
                      ('largura interna (coracao interno, cordas tangentes: >= C, ate +0,8)', R(pI.bounds[2] - pI.bounds[0]), C + 0.4, 0.45),
                      ('altura interna do coracao (ponta ate o topo dos lobulos)', R(pI.bounds[3] - pI.bounds[1]), L + 0.2, 0.25)]
        xs = [x for x, y in V]; ys = [y for x, y in V]
        pc.cotas_h = [(min(xs), max(xs), '%.1f' % (max(xs) - min(xs)))]
        pc.cotas_v = [(min(ys), max(ys), '%.1f' % (max(ys) - min(ys)))]
    # fundo: a tampa cobre a parte de cima das paredes -> faixa visivel junto da base
    vis0 = vis = R(Hw - (At + t / 2 + t))
    for a in f.art:
        if a['panel'] == 'B': continue
        p = f.panels[a['panel']]
        xs = [q for q in p.pts]
        # faixa visivel = de v=0 (base) ate vis, no referencial da faixa (pts: X(u,0), X(u+s,0), X(u+s,Hw), X(u,Hw))
        A0, B0, B1, A1 = [np.array(q) for q in f.cantos[a['panel']]]
        vis = vis0 - (0 if a['panel'] == 'W0' else t)   # (banca arte) parede com pe levantado t
        e = (A1 - A0) / np.linalg.norm(A1 - A0)
        if vis < 12:
            f.no_art.append({'poly': p.pts, 'motivo': 'parede do fundo coberta pela tampa', 'tipo': 'escondido_aceita_sangria'}); continue
        if vis < Hw - 0.01:
            f.no_art.append({'poly': [tuple(map(R, A0 + e * vis)), tuple(map(R, B0 + e * vis)), tuple(map(R, B1)), tuple(map(R, A1))], 'motivo': 'coberta pela tampa (so cor)', 'tipo': 'evitar_texto'})
            a['visivel'] = [tuple(map(R, A0)), tuple(map(R, B0)), tuple(map(R, B0 + e * vis)), tuple(map(R, A0 + e * vis))]
            a['nota'] += '; so a faixa de %g mm junto da base fica visivel com a tampa' % vis
    if vis0 < Hw - 0.01:
        for k, inf in f.so_cor_info.items():
            inf['regra_cor'] += '; so a faixa de %g mm junto da base aparece com a tampa' % max(vis0, 0)
    f.art = [a for a in f.art if a['panel'] == 'B' or vis0 >= 12]
    st.params['faixa_visivel_fundo'] = max(vis0, 0)
    st.params['facetas_parede'] = len(f.dados['facetas'])
    st.params['dentes_fundo'] = len(f.dados['dentes'])
    st.params['comprimento_faixa_fundo'] = R(sum(s for pid, i, u0, s in f.dados['facetas']))
    st.params['produto_cabe_ate'] = 'retangulo de %.0f x %.0f mm no centro (aprox.)' % (0.55 * C, 0.5 * L)
    st.montagem.append('Faca de aco: as facetas da curva NAO levam vinco (sao so para o 3D); a faixa e lisa entre a ponta e a reentrancia.')
    for pc in (tp, f):    # (banca arte) para o 3D: girar em torno de Z para a reentrancia ficar em +Y (a faca e girada so para aproveitar a folha)
        ux, uy = pc.upB
        st.params.setdefault('giro_3d_z_graus', {})[pc.id] = R(90 - math.degrees(math.atan2(uy, ux)))
    st.params['para_cima_3d'] = {'tampa': [0, 0, 1], 'fundo': [0, 0, -1]}
    st.params['nota_3d'] = ('o referencial da montagem e o da faca girada: aplicar giro_3d_z_graus da peca (reentrancia vai para +Y). '
                            'O fundo (paredes para -Z) vira de boca para cima girando 180 graus em torno do eixo de simetria do coracao (ponta -> reentrancia, +Y depois do giro); '
                            'virar em torno de outro eixo espelha o contorno e ele nao bate com a tampa.')
    st.montagem.append('Encaixe na folha: tampa e fundo saem juntos (fundo girado 180 graus, coracao debaixo da faixa da tampa).')
    st.params['fibra'] = 'paralela a altura da parede (perpendicular ao comprimento da faixa)'
    if visor != 'nao':
        for a in tp.art:
            if a['panel'] == 'B':
                a['nota'] = ('topo da tampa com VISOR %s: logo/texto de pe (reentrancia do coracao para cima) na faixa de baixo, acima da ponta; moldura em volta da janela so cor/padrao; sem tinta na janela (a sangria para exatamente na borda da janela)%s'
                             % ('em forma de coracao' if visor == 'coracao' else 'redondo',
                                '; faixa da logo de so %.0f mm de largura: marca curta / 1 linha' % st.params['visor']['faixa_logo_mm'][0] if st.params['visor']['faixa_logo_mm'][0] < 60 else ''))
    st.pieces += [tp, f]
    if berco == 'sim':
        _berco(st, C, L, A, t, d)
    return st


class _StV(_St):
    def layout(self, gap=34):
        super().layout(gap)
        vz = getattr(self, '_visor_pre', None)
        if vz:          # acetato_poligono no MESMO referencial da faca (o layout so translada) - licao da E0093
            p0, acg, tp = vz
            c = [e for e in tp.extra_cuts if e.get('nome') == 'visor'][0]
            dx, dy = c['pts'][0][0] - p0[0], c['pts'][0][1] - p0[1]
            self.params['visor']['acetato_poligono'] = [(R(x + dx), R(y + dy)) for x, y in acg]


def _visor(st, tp, VI, VTo, visor, C, L, t):
    """(03/12 5h17) janela no topo da tampa + faixa da logo embaixo (acima da ponta do coracao).
    Receita aprovada da E0092/E0093: geometria no referencial do coracao (reentrancia = +Y), girada como a base da tampa (_gira)."""
    import shapely, shapely.affinity
    from shapely.geometry import box as sbox
    from E0093_caixa_arvore_natal import _limpa
    from E0092_caixa_estrela import _faixa_logo
    Bp = Polygon(VTo)
    # (05/12 02h17, regra 'borda do fundo x filme' da E0026) a borda da parede do fundo (parede + aba de emenda = 2t) encosta por dentro do topo
    # de t/2 ate t/2 + folga + 2t com o fundo deslocado ao maximo -> acetato (janela + 6) >= 2 mm alem dela
    borda_fundo = 2.5 * t + (1.0 if C <= 150 else 1.5)
    m = R(max(11.0, 0.07 * C, 6.0 + 2.0 + borda_fundo))   # moldura uniforme: dente (8,4) + 2,6 de cartao livre para a fita do acetato
    band = R(max(20.0, 0.13 * C))                        # altura da faixa da logo
    safe = Bp.buffer(-3.0, join_style=2)
    hw, y0, y1 = _faixa_logo(safe, C, band)
    hw = R(hw * 0.995)
    assert hw >= 25.0, 'visor: faixa da logo estreita demais (%.0f mm): aumente C' % (2 * hw)
    alogo = [(-hw, R(y0)), (hw, R(y0)), (hw, R(y1)), (-hw, R(y1))]
    corte = y1 + 4.25                                    # (banca vinco r1) 4 mm + 0,25 de folga entre a faixa da logo e a janela
    zona = Bp.buffer(-(m + 0.05), join_style=1).intersection(sbox(-C, corte, C, 2 * C))
    if zona.geom_type != 'Polygon': zona = max(zona.geoms, key=lambda g: g.area)
    if visor == 'coracao':
        global SMAX
        _s0 = SMAX; SMAX = 1.5                            # (banca corte r1) lobulos da janela em arco fino (corda <= 1,5 mm), nao as cordas de 10 mm da parede
        try: H0 = Polygon(coracao(C, L, 0.0)[0])
        finally: SMAX = _s0
        def jan_(sc, cy):
            g = shapely.affinity.scale(H0, sc, sc, origin=(0, 0)); g = shapely.affinity.translate(g, 0, cy)
            g = g.buffer(-3.0, join_style=1).buffer(3.0, join_style=1)            # ponta de baixo R3
            g = g.buffer(2.0, join_style=1).buffer(-2.0, join_style=1)            # reentrancia R2 (sem bico de cartao para dentro da janela)
            return g if g.geom_type == 'Polygon' else max(g.geoms, key=lambda q: q.area)
        best = None
        zb = zona.bounds
        for cy in np.arange(zb[1], zb[3], 0.5):
            lo, hi = 0.22, 1.0
            if not zona.contains(jan_(lo, cy)): continue
            for _ in range(24):
                mid = (lo + hi) / 2
                if zona.contains(jan_(mid, cy)): lo = mid
                else: hi = mid
            if best is None or lo > best[0]: best = (lo, cy)
        assert best, 'visor coracao: nao coube janela'
        W = _limpa(jan_(*best), dmin=0.5)
        assert zona.buffer(0.02).contains(W), 'visor coracao: janela saiu da zona'
        assert not W.buffer(-8.0).is_empty and W.buffer(-8.0).geom_type == 'Polygon', 'visor coracao: gargalo < 16 mm (use visor=redondo ou C maior)'
        pts = [(R(x), R(y)) for x, y in W.exterior.coords[:-1]]
        jan = (R(W.bounds[2] - W.bounds[0]), R(W.bounds[3] - W.bounds[1]))
        st_esc = R(best[0])
    else:
        # bola NO EIXO de simetria (x = 0): a maior que cabe na zona (o circulo inscrito livre cai dentro de um lobulo e fica torto)
        zb = zona.bounds; cx = 0.0; best = (0.0, 0.0)
        for cy_ in np.arange(zb[1], zb[3], 0.25):
            if not zona.contains(Point(0.0, cy_)): continue
            r_ = zona.exterior.distance(Point(0.0, cy_))
            if r_ > best[0]: best = (r_, cy_)
        r, cy = min(best[0] - 0.02, 0.30 * C), best[1]
        n_ = 96
        pts = [(R(cx + r * math.cos(2 * math.pi * k / n_)), R(cy + r * math.sin(2 * math.pi * k / n_))) for k in range(n_)]
        W = Polygon(pts)
        jan = (R(2 * r), R(2 * r))
        st_esc = None
    assert W.area >= 1200, 'visor: janela pequena demais (%.0f mm2)' % W.area
    acet = W.buffer(6.0, join_style=1)
    fr = Bp.exterior.distance(W); da = Bp.exterior.distance(acet); dl = Polygon(alogo).distance(W)
    seg = min(math.dist(pts[k], pts[(k + 1) % len(pts)]) for k in range(len(pts)))
    tp.checks.append(('visor: moldura (janela ate o vinco do topo) = %.2f mm (minimo %g)' % (fr, m), 1.0 if fr >= m - 0.05 else 0.0, 1.0, 0.01))
    tp.checks.append(('visor: acetato (janela + 6) ate o vinco do topo = %.2f mm (minimo 3)' % da, 1.0 if da >= 2.95 else 0.0, 1.0, 0.01))
    tp.checks.append(('visor: acetato (janela + 6) a >= 2 mm da borda do fundo deslocado ao maximo (medido %.2f mm)' % (da - borda_fundo), 1.0 if da - borda_fundo >= 1.95 else 0.0, 1.0, 0.01))
    tp.checks.append(('visor: janela ate o vinco >= dente (8) + t + 2 = %.2f mm (medido %.2f)' % (10.0 + t, fr), 1.0 if fr >= 10.0 + t - 0.01 else 0.0, 1.0, 0.01))
    tp.checks.append(('visor: janela ate a faixa da logo = %.2f mm (minimo 4)' % dl, 1.0 if dl >= 4.0 else 0.0, 1.0, 0.01))
    ang_max = max(abs(math.degrees(math.atan2(*(lambda a, b: (a[0] * b[1] - a[1] * b[0], a[0] * b[0] + a[1] * b[1]))(np.subtract(pts[k], pts[k - 1]), np.subtract(pts[(k + 1) % len(pts)], pts[k]))))) for k in range(len(pts)))
    tp.checks.append(('visor: maior quebra de angulo no corte da janela = %.1f graus (fora da ponta R3/reentrancia R2; informativo)' % ang_max, 1.0, 1.0, 0.01))
    tp.checks.append(('visor: menor segmento do corte da janela = %.2f mm (minimo 0,5)' % seg, 1.0 if seg >= 0.5 else 0.0, 1.0, 0.01))
    tp.checks.append(('visor: faixa da logo dentro da area segura (3 mm)', 1.0 if safe.contains(Polygon(alogo)) else 0.0, 1.0, 0.01))
    P_, T_ = np.array(VTo[0]), np.array(VTo[1])
    d = P_ - T_; phi = -math.atan2(d[1], d[0])
    cph, sph = math.cos(phi), math.sin(phi)
    gr = lambda L_: [(R(cph * x - sph * y), R(sph * x + cph * y)) for x, y in L_]
    Bg = Polygon(tp.panels['B'].pts)
    assert Polygon(gr(VTo)).symmetric_difference(Bg).area < 1.0, 'visor: referencial da tampa nao bate'
    ptsg = gr(pts)
    tp.extra_cuts.append({'pts': ptsg, 'closed': True, 'nome': 'visor'})
    tp.no_art.append({'poly': ptsg, 'motivo': 'visor (abertura; recebe acetato colado por dentro)', 'tipo': 'proibido'})
    acg = gr([(x, y) for x, y in _limpa(acet).exterior.coords[:-1]])
    st._visor_pre = (ptsg[0], acg, tp)
    for a in tp.art:
        if a['panel'] == 'B':
            a['area_logo'] = gr(alogo)
    st.params['visor'] = dict({'tipo': visor, 'janela_mm': list(jan), 'moldura_mm': m, 'faixa_logo_mm': [R(2 * hw), R(y1 - y0)],
                          'acetato_mm': [R(acet.bounds[2] - acet.bounds[0]), R(acet.bounds[3] - acet.bounds[1])], 'acetato_poligono': acg,
                          'nota': 'janela = furo do topo da tampa (furos_painel); acetato PET 0,15-0,2 mm colado por dentro DEPOIS de montar a tampa (por cima dos dentes), 6 mm maior que a janela; acetato_poligono no referencial da faca'},
                          **({'escala_do_coracao': st_esc} if st_esc else {}))
    st.material = 'Cartao duplex/triplex 350 g (janela grande na tampa); FIBRA paralela a altura da parede (perpendicular ao comprimento da faixa)'
    st.montagem.append('VISOR (DEPOIS de montar e secar a tampa): recortar o acetato (PET 0,15-0,2 mm, %s) 6 mm maior que a janela em volta (contorno em parametros.visor.acetato_poligono) e colar por DENTRO do topo, pela boca aberta da tampa, por cima dos dentes ja colados (fita dupla face fina na moldura e no verso dos dentes, que formam um degrau de 0,4 mm; ou cola de acetato em volta toda). Nunca colar o acetato antes: os dentes da tampa colam no cartao, nao no PET. Embaixo o acetato passa ~2 mm por tras da faixa da logo (nao aparece por fora).%s' % (('no formato de coracao' if visor == 'coracao' else 'disco de Ø%.0f mm' % (jan[0] + 12)), ' Tampa com C < 180: sobram so ~2,5 mm de cartao livre entre o dente e a janela -> usar cola de acetato em filete em volta toda ou fita dupla face de 2 mm (fita de 3 mm nao cabe).' if C < 180 else ''))
    st.montagem.append('Faca de aco: borracha de expulsao (ou espuma) DENTRO da janela da tampa (refugo de %.0f cm2): o refugo sai inteiro, sem microponte.%s Espessura: cartao 350 g tem t real ~0,45-0,5 mm; gerar a faca com o t do cartao usado (folga da tampa, degrau dos dentes e emenda usam t).' % (W.area / 100, ' Reentrancia da janela coracao R2: dobrar o fio com ferramenta de raio pequeno ou fazer em 2 fios (ponte).' if visor == 'coracao' else ''))
    if 2 * hw < 60: st.montagem.append('ARTE: faixa da logo de so %.0f x %.0f mm nesta medida - logo curta / 1 linha.' % (2 * hw, y1 - y0))


def _berco(st, C, L, A, t, d='auto'):
    """(08/12 05h17, fila item 1) berco-guia de bombons em forma de coracao: 3a peca, sem cola (receita da E0061/E0022).
    Plataforma = coracao recuado 1 + t da parede (curvas em arco fino), cortada por uma corda horizontal no alto dos 2 lobulos;
    4 pernas dobradas para baixo: nos 2 lados retos e nas 2 cordas do alto. Furos (forminha n. 4) em fileiras simetricas.
    O berco e GUIA baixo (licao da E0057/E0061): a forminha desce ate o fundo; o doce nao sobe e a tampa nao amassa."""
    global SMAX
    assert A >= 30, 'berco: A minimo 30 mm (berco 10-12 mm + doce de ate A - 3)'
    Hb = R(min(12.0, A - 20.0))
    assert Hb >= 10.0
    Hl = R(Hb - t / 2)                              # perna: plataforma fica a Hb do fundo (mesma conta da E0022)
    dd = 30.5 if d == 'auto' else float(d)          # forminha n. 4 (licao E0061); n. 5 pede d >= 34 e passo >= 42
    assert 24.0 <= dd <= 40.0, 'berco: furo d entre 24 e 40 mm'
    passo = dd + 6.0 if dd < 34.0 else max(dd + 6.0, 42.0)
    folga = R(1.0 + t)                              # plataforma ate a parede: folga 1 + espessura da perna
    Wi = Polygon(coracao(C, L, 0.0)[0])              # face interna da parede do fundo (cordas tangentes, como a faixa montada)
    _s0 = SMAX; SMAX = 1.5                          # contorno curvo cortado (sem vinco): arco fino, nao as cordas de 10 mm da parede
    try:
        extra = 0.0                                 # as cordas da parede junto de T e Q entram ate ~0,3 mm no circulo: recuo extra ate a folga real >= 1 + t
        while True:
            V, iQ, inf = coracao(C, L, -(folga + extra))
            if Wi.exterior.distance(Polygon(V).exterior) >= folga - 0.005 and Wi.contains(Polygon(V)): break
            extra = R(extra + 0.05); assert extra < 1.5
    finally: SMAX = _s0
    rr, a_ = inf['r'], inf['a']
    sag = 2.0                                       # corda no alto do lobulo: no maximo 2 mm de flecha (vao extra ate a parede)
    yc = rr * (1.0 - sag / rr)                      # centros dos lobulos em y = 0 -> corda horizontal y = rr - sag nos 2 lobulos
    assert yc > inf['Q'][1] + 3.0, 'berco: corda do alto bate na reentrancia'
    H = Polygon(V)
    from shapely.geometry import box as sbox
    plat = H.intersection(sbox(-2 * C, -2 * L, 2 * C, yc))
    plat = Polygon([(R(x), R(y)) for x, y in plat.exterior.coords[:-1]]).simplify(0.002, preserve_topology=True)   # sem vertices colineares na corda
    if not plat.exterior.is_ccw: plat = Polygon(list(plat.exterior.coords)[::-1])
    pts = [tuple(p) for p in plat.exterior.coords[:-1]]
    P_ = (R(inf['P'][0]), R(inf['P'][1])); TR = (R(inf['T'][0]), R(inf['T'][1])); TL = (-TR[0], TR[1])
    def acha(q):
        k = min(range(len(pts)), key=lambda i: math.dist(pts[i], q)); assert math.dist(pts[k], q) < 0.05, 'berco: vertice %s' % (q,); return pts[k]
    P_, TR, TL = acha(P_), acha(TR), acha(TL)
    # (banca corte r1) sem segmento < 1 mm no contorno: tira o vertice de arco colado na ponta da corda / tangencia
    chave = {P_, TR, TL} | {p for p in pts if abs(p[1] - yc) < 0.02}
    mudou = True
    while mudou:
        mudou = False
        for i in range(len(pts)):
            a, b = pts[i], pts[(i + 1) % len(pts)]
            if math.dist(a, b) < 1.0:
                tira = b if a in chave else a
                if tira in chave: continue
                pts.remove(tira); mudou = True; break
    topo = [(pts[i], pts[(i + 1) % len(pts)]) for i in range(len(pts)) if abs(pts[i][1] - yc) < 0.02 and abs(pts[(i + 1) % len(pts)][1] - yc) < 0.02]
    if len(topo) != 2:
        # (09/12 23h17, pedido do site) vertice de arco a < 0,02 mm da corda (ponto flutuante) deixava um pedacinho de 0,04 mm 'na corda'
        # -> 'cordas do alto (3/4)' em 100x85, 190x162, 190x175. Conserto so quando falha (medidas que ja passavam ficam byte a byte iguais):
        # encosta na corda os vertices a < 0,02 mm dela e junta os colineares (cada corda fica so com as 2 pontas).
        ycR = R(yc)
        pts = [(x, ycR) if abs(y - ycR) < 0.02 else (x, y) for x, y in pts]
        pts = [q for i, q in enumerate(pts) if q != pts[i - 1]]
        k = 0
        while k < len(pts) and len(pts) > 3:
            a, b, c = pts[k - 1], pts[k], pts[(k + 1) % len(pts)]
            if a[1] == ycR and b[1] == ycR and c[1] == ycR and (a[0] - b[0]) * (b[0] - c[0]) > 0: pts.pop(k)
            else: k += 1
        P_, TR, TL = acha(P_), acha(TR), acha(TL)
        topo = [(pts[i], pts[(i + 1) % len(pts)]) for i in range(len(pts)) if pts[i][1] == ycR and pts[(i + 1) % len(pts)][1] == ycR]
    assert len(topo) == 2, 'berco: cordas do alto (%d)' % len(topo)
    cordas = [min(topo, key=lambda s: s[0][0] + s[1][0]), max(topo, key=lambda s: s[0][0] + s[1][0])]
    cw = min(math.dist(*s) for s in cordas)
    assert cw >= 15.0, 'berco: corda do lobulo curta (%.1f mm)' % cw
    # pernas: (id, nome, A, B, recuo em A, recuo em B); recuo na ponta P: pernas nao se cruzam no V (t / tan(meio angulo) + folga)
    ang = lambda a, b, c: math.acos(max(-1, min(1, np.dot(np.subtract(a, b), np.subtract(c, b)) / (math.dist(a, b) * math.dist(c, b)))))
    thP = ang(TR, P_, TL)
    eP = R(max(3.0, t / math.tan(thP / 2) + 1.0))
    def orient(A_, B_):                              # aresta no sentido CCW da plataforma
        ia, ib = pts.index(A_), pts.index(B_)
        return (A_, B_) if (ib - ia) % len(pts) == 1 or (ia == len(pts) - 1 and ib == 0) else (B_, A_)
    # (banca corte, pre) na faca plana as 2 pernas dos lados retos abrem em V a partir da ponta: afastar ate o refugo entre elas ter >= 6 mm
    uR = np.subtract(TR, P_) / math.dist(TR, P_); uL = np.subtract(TL, P_) / math.dist(TL, P_)
    while True:
        a1 = np.array(P_) + uR * eP; a2 = np.array(P_) + uL * eP
        nR = np.array([uR[1], -uR[0]]); nL = np.array([-uL[1], uL[0]])
        gR = Polygon([tuple(a1), tuple(a1 + uR * 20), tuple(a1 + uR * 20 + nR * Hl), tuple(a1 + nR * Hl)])
        gL = Polygon([tuple(a2), tuple(a2 + uL * 20), tuple(a2 + uL * 20 + nL * Hl), tuple(a2 + nL * Hl)])
        if gR.distance(gL) >= 6.0: break
        eP = R(eP + 0.5); assert eP < 40
    pernas = [('PD', 'Perna lado reto direito', 'Right straight-side leg', P_, TR, eP, 1.5),
              ('PE', 'Perna lado reto esquerdo', 'Left straight-side leg', TL, P_, 1.5, eP),
              ('PLD', 'Perna lobulo direito', 'Right lobe leg', cordas[1][0], cordas[1][1], 1.0, 1.0),
              ('PLE', 'Perna lobulo esquerdo', 'Left lobe leg', cordas[0][0], cordas[0][1], 1.0, 1.0)]
    novos = []
    legs = []
    for pid, npt, nen, A_, B_, ra, rb in pernas:
        if pid in ('PD', 'PE'):
            a0, b0 = orient(A_, B_)
            if (a0, b0) != (A_, B_): ra, rb = rb, ra
            A_, B_ = a0, b0
        else:
            A_, B_ = orient(A_, B_)
        A_, B_ = np.array(A_), np.array(B_)
        s = float(np.linalg.norm(B_ - A_)); u = (B_ - A_) / s
        n = np.array([u[1], -u[0]])                  # CCW: fora = direita do sentido
        a1 = A_ + u * ra; b1 = B_ - u * rb
        A1, B1 = (R(a1[0]), R(a1[1])), (R(b1[0]), R(b1[1]))
        novos.append((tuple(A_), tuple(B_), A1, B1))
        rc = [A1, B1, (R(b1[0] + n[0] * Hl), R(b1[1] + n[1] * Hl)), (R(a1[0] + n[0] * Hl), R(a1[1] + n[1] * Hl))]
        legs.append((pid, npt, nen, rc, A1, B1, u, s - ra - rb))
    # vertices das pernas na plataforma (contorno unido exato)
    for A_, B_, A1, B1 in novos:
        i = pts.index((R(A_[0]), R(A_[1])))
        pts = pts[:i + 1] + [A1, B1] + pts[i + 1:]
    pc = Piece('berco', 'Berco', 'Insert')
    pc.add('P', 'Plataforma (coracao)', 'Platform (heart)', 'face', pts)
    for pid, npt, nen, rc, A1, B1, u, w in legs:
        ax = [(R(A1[0] + u[0]), R(A1[1] + u[1])), (R(B1[0] - u[0]), R(B1[1] - u[1]))]   # vinco para 1 mm antes das pontas (alivio)
        p = pc.add(pid, npt, nen, 'leg', fillet(rc, {2: 2.0, 3: 2.0}), 'P', ax, 90)
        p.cover = rc
        pc.no_art.append({'poly': p.pts, 'motivo': 'perna (fica escondida dentro da caixa)', 'tipo': 'escondido_aceita_sangria'})
    # furos: centros dentro da plataforma recuada (raio + 5 mm de ponte ate o corte/vinco); fileiras simetricas no eixo x = 0
    Zp = Polygon(pts).buffer(-(dd / 2 + 5.0))
    if Zp.is_empty: raise AssertionError('berco: coracao pequeno demais para 1 furo de %.1f mm' % dd)
    zb = Zp.bounds
    dentro = lambda x, y: Zp.buffer(1e-6).contains(Point(x, y))
    def fileira(y, par):
        K = int(C / passo) + 2
        xs = [(k + 0.5 * par) * passo for k in range(-K, K + 1)]
        return [(R(x), R(y)) for x in xs if dentro(x, y)]
    best = None
    for dy, alterna in ((passo, False), (passo * math.sqrt(3) / 2, True)):
        for y0 in np.arange(zb[1], zb[1] + dy, 0.25):
            for p0 in (0, 1):
                cs = []; y = y0; k = 0
                while y <= zb[3] + 1e-9:
                    if alterna: cs += fileira(y, (p0 + k) % 2)
                    else: cs += max((fileira(y, 0), fileira(y, 1)), key=len)
                    y += dy; k += 1
                if not cs: continue
                dm = min([math.dist(a, b) for i, a in enumerate(cs) for b in cs[i + 1:]] or [99])
                if dm < passo - 0.01: continue
                sc = (len(cs), -abs(np.mean([c[1] for c in cs]) - Polygon(pts).centroid.y))
                if best is None or sc > best[0]: best = (sc, cs)
    assert best, 'berco: nao coube furo'
    cs = best[1]
    holes = []
    for cx, cy in cs:
        hp = circle(cx, cy, dd / 2, 64)
        pc.extra_cuts.append({'pts': hp, 'closed': True, 'nome': 'furo'})
        pc.no_art.append({'poly': hp, 'motivo': 'furo do doce', 'tipo': 'proibido'})
        holes.append(hp)
    pc.so_cor.append('P')
    pc.so_cor_info = {'P': {'regra_cor': 'berco: pontes de 5-6 mm entre furos, so cor/padrao sem direcao (sem logo/texto); tinta e verniz proprios para alimento; sangria = poligono + 3 mm', 'sangria_mm': 3.0, 'furos': [h for h in holes]}}
    # checagens
    Pp = Polygon(pts)
    dpar = Wi.exterior.distance(Pp.exterior) if Wi.contains(Pp) else -1.0
    hb = MultiPolygon([Polygon(h) for h in holes])
    pfb = Pp.exterior.distance(hb)
    pff = min([Polygon(a).distance(Polygon(b)) for i, a in enumerate(holes) for b in holes[i + 1:]] or [99.0])
    dbase = min(Wi.exterior.distance(Point(c)) for c in cs) - 10.0   # forminha n. 4: base ~ 20 mm
    pc.checks += [('berco guia: altura <= 12 mm (forminha apoia no fundo)', min(Hb, 12.0), Hb, 0.01),
                  ('doce mais alto = A - 3 (tampa nao amassa): >= 20 mm', min(A - 3.0, 20.0), 20.0, 0.01),
                  ('perna = altura do berco - t/2', Hl, Hb - t / 2, 0.01),
                  ('plataforma ate a parede interna >= 1 + t (medido %.2f mm)' % dpar, 1.0 if dpar >= folga - 0.05 else 0.0, 1.0, 0.01),
                  ('folga maxima plataforma-parede nos lados retos = 1 + t + recuo extra %.2f <= 2 mm' % extra, 1.0 if folga + extra <= 2.0 + 1e-6 else 0.0, 1.0, 0.01),
                  ('ponte furo-borda/vinco >= 5 mm (medido %.2f)' % pfb, 1.0 if pfb >= 4.99 else 0.0, 1.0, 0.01),
                  ('ponte furo-furo >= 5,5 mm (medido %.2f)' % pff, 1.0 if pff >= 5.49 else 0.0, 1.0, 0.01),
                  ('base da forminha (Ø20) a >= 9 mm da parede: fora dos dentes de 8 mm do fundo (medido %.1f)' % dbase, 1.0 if dbase >= 9.0 else 0.0, 1.0, 0.01),
                  ('corda do lobulo (perna) >= 15 mm (medido %.1f)' % cw, 1.0, 1.0, 0.01),
                  ('recuo das pernas retas na ponta = %.1f mm (refugo entre elas >= 6 mm)' % eP, 1.0, 1.0, 0.01),
                  ('menor segmento do contorno da plataforma >= 1 mm (medido %.2f)' % min(math.dist(pts[k], pts[(k + 1) % len(pts)]) for k in range(len(pts))), 1.0 if min(math.dist(pts[k], pts[(k + 1) % len(pts)]) for k in range(len(pts))) >= 0.99 else 0.0, 1.0, 0.01),
                  ('pelo menos 1 furo', min(len(cs), 1), 1, 0.01)]
    Vw = [tuple(q) for q in coracao(C, L, 0.0)[0]]
    pc.box = {'bbox': (Pp.bounds[0], Pp.bounds[2], Pp.bounds[1], Pp.bounds[3], -Hl, 0), 'faces': [], 'teste_curvo': _teste_berco(Wi, Hl, t)}
    pc.cotas_h = [(Pp.bounds[0], Pp.bounds[2], '%.1f' % (Pp.bounds[2] - Pp.bounds[0]))]
    pc.cotas_v = [(Pp.bounds[1], Pp.bounds[3], '%.1f' % (Pp.bounds[3] - Pp.bounds[1]))]
    pc._ref = np.array(pts[0])                       # referencial original (o layout so translada)
    st.pieces.append(pc)
    st.variacoes['berco'] = 'sim'
    if d != 'auto': st.variacoes['d'] = '%g' % dd
    st.params['berco'] = {'altura_mm': Hb, 'perna_mm': Hl, 'furo_mm': dd, 'passo_min_mm': R(passo), 'n_furos': len(cs), 'folga_parede_mm': folga, 'recuo_extra_curvas_mm': extra,
                          'altura_max_doce': R(A - 3.0),
                          'posicao_3d': 'dentro do fundo: plataforma Hb acima do piso interno, pernas para baixo, ponta do coracao com a ponta do fundo; no referencial da peca a reentrancia ja esta em +Y (giro 0)',
                          'nota': 'berco-guia sem cola; furos = furos do painel P (so cor); sangria = poligono da plataforma + 3 mm (so cor, sem area segura de texto)',
                          'z_plataforma_sobre_piso_interno_mm': R(Hb), 'z_pe_pernas_mm': 0.0, 'giro_z_graus': 0.0,
                          'alinhamento': 'eixo de simetria do berco (ponta -> reentrancia, +Y) sobre o do fundo; ponta com ponta; centro do coracao do berco = centro do coracao do fundo (mesmo referencial coracao(), centros dos lobulos em y = 0)',
                          'referencial': 'o berco esta em outro lugar da folha: use os pontos ponta_xy e reentrancia_xy abaixo (coordenadas da faca) para posicionar'}
    st.params.setdefault('giro_3d_z_graus', {})['berco'] = 0.0
    pc._pontos = (P_, (0.0, R(inf['Q'][1])))
    st.pt = st.pt + ' com berço'
    st.material += '. Berco: cartao 300-350 g proprio para contato com alimento (ou usar forminhas)'
    st.montagem += ['BERCO: vincar as 4 linhas azuis e dobrar as 4 pernas para baixo (lado sem impressao para dentro). Assentar dentro do fundo ja montado, ponta com ponta (entra solto, sem cola: sobra 1 mm de folga ate a parede).',
                    'Colocar cada bombom/trufa (na forminha n. 4) num furo de %.1f mm: a forminha desce ate o fundo e o berco so segura de lado. Forminha n. 5: gerar com d = 34 (passo 42).' % dd,
                    'Doce mais alto que cabe: %g mm (A - 3), para a tampa nao amassar. Berco com %d furos nesta medida.' % (R(A - 3.0), len(cs)),
                    'Arte do berco: so cor/padrao sem direcao (pontes estreitas entre furos); tinta e verniz proprios para alimento.']
    return pc


def _teste_berco(Wi, Hl, t):
    def f(pc, tol, polys, r, fails):
        f3 = pc.fold3d()
        off = np.array(pc.panels['P'].pts[0]) - pc._ref
        W = shapely_translate(Wi, off[0], off[1])
        err = float(np.abs(f3['P'][1][:, 2]).max())
        pes = {}; prob = []
        for pid in ('PD', 'PE', 'PLD', 'PLE'):
            T, P3 = f3[pid]
            p = pc.panels[pid]
            a, b = np.array(p.axis[0]), np.array(p.axis[1])
            uu = (b - a) / np.linalg.norm(b - a)
            dl = max(abs((q[0] - a[0]) * uu[1] - (q[1] - a[1]) * uu[0]) for q in P3)    # perna vertical: projecao cai na linha do vinco
            err = max(err, dl)
            zmin = float(P3[:, 2].min())
            if abs(zmin + Hl) > 0.05: prob.append((pid, 'pe em z=%.2f (esperado %.2f)' % (zmin, -Hl)))
            if float(P3[:, 2].max()) > 0.01: prob.append((pid, 'perna sobe acima da plataforma'))
            fp = LineString([tuple(q[:2]) for q in P3]).buffer(t / 2 + 0.01)
            if not W.contains(fp): prob.append((pid, 'perna fora da parede interna'))
            pes[pid] = fp
        ks = list(pes); ov = []
        for i in range(len(ks)):
            for j in range(i + 1, len(ks)):
                if pes[ks[i]].intersects(pes[ks[j]]): ov.append((ks[i], ks[j]))
        Pp = Polygon(pc.panels['P'].pts)
        r['5_erro_montagem_mm'] = R(err)
        r['5_paineis_no_plano'] = bool(err <= tol) and not prob
        if not r['5_paineis_no_plano']: fails.append('berco: %s (erro %.2f)' % (prob, err))
        r['5_sem_faces_sobrepostas'] = not ov
        if ov: fails.append('pernas se cruzam: %s' % ov)
        r['5_caixa_fecha_sem_buracos'] = bool(W.contains(Pp))
        if not W.contains(Pp): fails.append('plataforma nao cabe dentro da parede do fundo')
        r['5_cola_encosta_no_alvo'] = True
        r['5_vincos_extra_fecham'] = True
        r['5_metodo'] = 'berco: plataforma no plano z=0, 4 pernas verticais ate -Hl, pegadas das pernas dentro da parede interna do fundo e sem se cruzar'
    return f


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
