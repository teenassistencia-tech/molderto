# -*- coding: utf-8 -*-
"""E0071 - Caixa coracao (tampa e fundo), 2 pecas. Cartao.
Cada peca = base em forma de coracao + faixa de parede presa por vinco no lado reto direito da base;
a faixa contorna o coracao (curvas SEM vinco, so dobradas na mao; vinco de verdade so na ponta de baixo e na reentrancia de cima)
e e colada por DENTES dobrados para dentro sobre a base (cola no lado impresso do dente) + aba de emenda por dentro da parede reta.
C = largura interna do coracao; L = altura interna do coracao (ponta de baixo ate o topo dos lobulos); A = altura interna do fundo.
Uso: python E0071_caixa_coracao.py C L A [t] [--var tampa=auto|total|altura_em_mm]"""
import math
import numpy as np
from shapely.geometry import Polygon, LineString, Point
from shapely.ops import unary_union
from molderto import Structure, Piece, R, fillet, cli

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
        tp, f = self.pieces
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


def build(C, L, A, t=0.4, tampa='auto'):
    C, L, A, t = float(C), float(L), float(A), float(t)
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
    st = _St(CODE, SLUG, 'Caixa coração (tampa e fundo)', 'Heart box (lid and base)', 'Formatos especiais',
                   'tampa e fundo de base coracao: faixa de parede curva presa por vinco no lado reto + dentes colados na base',
                   {'C': C, 'L': L, 'A': A, 'altura_tampa': At, 'folga_tampa': folga}, t,
                   ('Cartao duplex/triplex 250 a 300 g' + (' (ou triplex 350 g: lobulo largo/parede alta)' if (C >= 150 or A >= 80) else '') + '; FIBRA paralela a altura da parede (perpendicular ao comprimento da faixa): a faixa curva facil e a parede fica firme'), {'tampa': tampa},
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
    st.pieces += [tp, f]
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
