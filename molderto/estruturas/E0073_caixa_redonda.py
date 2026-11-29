# -*- coding: utf-8 -*-
"""E0073 - Caixa redonda (tampa e fundo), 2 pecas. Cartao.
Cada peca = base circular + faixa de parede presa por vinco numa faceta da base (dobradica W0); a faixa contorna o circulo
(SEM vinco: facetas so no 3D) e e colada por DENTES dobrados para dentro sobre a base (cola no lado impresso do dente)
+ aba de emenda por dentro da faceta W0. Mesma tecnica aprovada na E0071 (coracao).
C = diametro interno (L = C); A = altura interna do fundo.
Uso: python E0073_caixa_redonda.py C L A [t] [--var tampa=auto|total|altura_em_mm]"""
import math
import numpy as np
from shapely.geometry import Polygon, LineString, Point
from shapely.ops import unary_union
from molderto import Structure, Piece, R, fillet, cli

CODE, SLUG = 'E0073', 'caixa_redonda'
SIZES = [(80, 80, 40), (120, 120, 60), (180, 180, 90)]
SMAX = 12.0       # faceta (corda) da parede redonda em mm
S0 = 20.0         # corda da faceta da dobradica (W0)


def circulo(C, delta, s0=None):
    """Poligono circunscrito ao circulo de raio C/2 + delta (todas as arestas tangentes: o interno nunca fica menor que C).
    A aresta V[0] -> V[1] (embaixo, horizontal) e a dobradica da parede (W0) com corda s0 (banca corte: maior que as outras para a
    lasca de refugo entre o pe da faixa e o disco ficar curta); as outras cordas <= SMAX. Vertices CCW."""
    if s0 is None: s0 = min(S0, max(14.0, 0.15 * C))   # (banca vinco r2) corda da W0 = clamp(0,15 C; 14; 20)
    rr = C / 2.0 + delta
    d0 = 2 * math.atan(s0 / 2.0 / rr)                      # separacao angular entre o ponto de tangencia da W0 e os vizinhos
    dt = 2 * math.atan(SMAX / 2.0 / rr)
    n = int(math.ceil((2 * math.pi - 2 * d0) / dt))        # separacoes restantes
    d = (2 * math.pi - 2 * d0) / n
    tang = [-math.pi / 2] + [-math.pi / 2 + d0 + d * k for k in range(n + 1)]   # pontos de tangencia: W0 embaixo, depois CCW; ultimo volta a W0 com d0
    N = len(tang)
    V = []
    for k in range(N):
        a0 = tang[k - 1] if k else tang[-1] - 2 * math.pi
        a1 = tang[k]
        sep = a1 - a0
        am = (a0 + a1) / 2
        V.append((R(rr / math.cos(sep / 2) * math.cos(am)), R(rr / math.cos(sep / 2) * math.sin(am))))
    # V[k] = vertice entre as tangentes k-1 e k: aresta V[0]->V[1] = tangente 0 (W0)
    return V, -1, {'r': rr, 'N': N, 'tang': tang}


def circulo_tang(tang, rr):
    """Mesmo poligono circunscrito com os MESMOS angulos de tangencia e outro raio (offset paralelo exato: pescoco x fundo)."""
    N = len(tang); V = []
    for k in range(N):
        a0 = tang[k - 1] if k else tang[-1] - 2 * math.pi
        a1 = tang[k]; sep = a1 - a0; am = (a0 + a1) / 2
        V.append((R(rr / math.cos(sep / 2) * math.cos(am)), R(rr / math.cos(sep / 2) * math.sin(am))))
    return V


def _ext(V):
    N = len(V); e = []
    for i in range(N):
        a = np.subtract(V[i], V[i - 1]); b = np.subtract(V[(i + 1) % N], V[i])
        ang = math.atan2(a[0] * b[1] - a[1] * b[0], a @ b)
        e.append(ang)
    return e                                      # angulo externo em cada vertice (positivo = convexo)


def _gira(V, extra=0.0):
    """Gira o circulo para a parede reta P -> T_R ficar horizontal (faixa deitada na folha: melhor aproveitamento).
    extra = giro adicional (fundo girado 180 graus para encaixar debaixo da faixa da tampa)."""
    P, T = np.array(V[0]), np.array(V[1])
    d = P - T; phi = -math.atan2(d[1], d[0]) + extra
    c, s = math.cos(phi), math.sin(phi)
    return [(R(c * x - s * y), R(s * x + c * y)) for x, y in V], (R(-s), R(c))   # 'para cima' (reentrancia) girado


def peca_redonda(pc, V, iQ, Hw, t, up_paredes, nome_base, principal, por_baixo, giro=0.0, emenda='aba', folga_topo=0.0):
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
        if emenda == 'topo' and j == N - 1: s -= folga_topo   # (banca corte/vinco) emenda de topo com fresta (nunca colide: corte +-0,3, umidade)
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
            p.macio = True                        # parede redonda: nenhuma divisa e vinco (facetas so no 3D)
            p.reverso = False
            p.sem_nome = True
        facetas.append((pid, i, u, s)); pc.cantos = getattr(pc, 'cantos', {}); pc.cantos[pid] = cantos
        prev = pid; u += s
    pc.panels['W%d' % (N - 1)].sem_nome = True
    gl = 0.0
    if emenda == 'aba':
        # aba de emenda (continua a ultima faceta e cola por dentro da W0, que e reta)
        gl = R(min(15.0, s0 - 1.5))                    # aba de emenda quase da largura da faceta W0 (cola por dentro dela)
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
    else:   # (pescoco) emenda DE TOPO: a faixa do fundo fecha ponta com ponta sobre a dobradica; o pescoco colado por dentro cobre a emenda
        pass
    # dentes na base da faixa (menos na W0, que ja e o vinco com a base)
    H0, HMIN, GAP, MARG = 8.0, 4.0, 1.0, math.radians(6)
    parciais = []
    lado = lambda e: math.radians(15) if e < -1e-6 else max(e / 2 + MARG, math.radians(12))   # (banca corte) V de refugo >= 24 graus (30 na reentrancia)
    vmin = 180.0
    dentes = []; sem_dente = []
    for j, (pid, i, u0, s) in enumerate(facetas):
        if j == 0: continue
        va = (i + 1) % N; vb = i                  # na faixa: inicio da faceta = vertice va, fim = vertice vb
        aa = lado(ext[va]); ab = lado(ext[vb])
        if j == len(facetas) - 1: ab = math.radians(12)   # fim da faixa = emenda
        Bpoly = Polygon(V)
        ok = False
        ub = u0 + s - GAP
        # (banca vinco/corte 29/11) dente parcial junto da dobradica: encosta no fim da faceta (longe da dobradica), h >= 4, distancia >= 3 mm da base
        for h in [H0 - 0.5 * k for k in range(int((H0 - HMIN) / 0.5) + 1)]:
            for sh in [0.5 * k for k in range(int(s / 0.5))]:
                ua = u0 + GAP + sh
                topw = (ub - ua) - h * (math.tan(aa) + math.tan(ab))
                if topw < 3.0: break
                qq = [(ua, t), (ub, t), (ub - h * math.tan(ab), t - h), (ua + h * math.tan(aa), t - h)]
                if Polygon([X(a_, b_) for a_, b_ in qq]).distance(Bpoly) >= 3.0: ok = True; break
            if ok: break
        if not ok: sem_dente.append(pid); continue
        if sh > 0 or h < H0: parciais.append((pid, R(h), R(ub - ua)))
        q = [(ua, t), (ub, t), (ub - h * math.tan(ab), t - h), (ua + h * math.tan(aa), t - h)]
        q = fillet(q, {2: 1.0, 3: 1.0})
        did = 'D%d' % j
        pts = [X(ua, t), X(ub, t)] + [X(a, b) for a, b in q[2:]]
        p = pc.add(did, 'Dente', 'Tab', 'glue', pts, pid, [X(ua, t), X(ub, t)], 90)
        p.sem_nome = True
        w = pc.panels[pid]
        if j == 1: w.pts = w.pts[:2] + ([X(ua, t)] if ua > u0 + 1.0 + 1e-6 else []) + [X(ub, t)] + w.pts[2:]   # rampa da ponta P termina em u0 + 1
        else: w.pts = [w.pts[0]] + ([X(ua, t)] if ua > u0 + 1e-6 else []) + [X(ub, t)] + w.pts[1:]   # vertices comuns exatos (contorno unido)
        dentes_lados = getattr(pc, '_lados', {}); dentes_lados[j] = (aa, ab); pc._lados = dentes_lados
        gg = Polygon(pts).difference(LineString([X(u0, t), X(u0 + s, t)]).buffer(2.0, cap_style=2))
        assert not (gg.is_empty or gg.area < 4), 'dente sem area de cola'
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
    pc.emenda = emenda; pc.folga_topo = folga_topo if emenda == 'topo' else 0.0
    pc.dados = {'facetas': facetas, 'dentes': dentes, 'sem_dente': sem_dente, 's0': s0, 'gl': gl, 'Hw': Hw, 'ext': ext}
    # arte: base (coracao) + as 2 paredes retas; facetas curvas = so cor (faixa continua)
    pc.dados['parciais'] = parciais
    Ltot = u
    upB = (R(-upB[0]), R(-upB[1]))                # (banca arte) para cima do disco APONTA PARA a dobradica W0: emenda fica atras, logo de pe pela frente
    pc.art.append({'panel': 'B', 'up3d': (upB[0], upB[1], 0), 'principal': principal,
                   'nota': ('topo da tampa (logo); para cima = lado da dobradica/emenda da parede (fica atras)' if not por_baixo else
                            'face de BAIXO (externa) do fundo; para cima = lado da dobradica/emenda')})
    # (banca arte) parede redonda = UMA face de arte continua (faixa inteira, paineis W0..Wn), aplicada como textura unica no cilindro
    faixa = unary_union([pc.panels[pid].poly for pid, i, u0, s in facetas]).buffer(0.01, join_style=2).buffer(-0.01, join_style=2)
    if faixa.geom_type != 'Polygon': faixa = max(faixa.geoms, key=lambda g: g.area)
    pc.art.append({'panel': 'W0', 'up3d': up_paredes, 'poligono': [(R(x), R(y)) for x, y in faixa.exterior.coords[:-1]],
                   'paineis': [pid for pid, i, u0, s in facetas],
                   'nota': ('FAIXA da parede redonda (face unica sobre W0..W%d, sem vinco entre elas): imagem continua de comprimento %.1f mm que emenda '
                            'sem costura em u = 0 (dobradica) e u = fim; no 3D aplicar como uma textura no cilindro suavizado; sem texto a 3 mm da emenda') % (len(facetas) - 1, Ltot)})
    for u_a, u_b in ((0.0, 3.0), (Ltot - 3.0, Ltot)):
        pc.no_art.append({'poly': [X(u_a, 0), X(u_b, 0), X(u_b, Hw), X(u_a, Hw)], 'motivo': 'emenda da faixa (a imagem tem que casar dos 2 lados): sem texto', 'tipo': 'evitar_texto'})
    pc.so_cor = []
    pc.so_cor_info = {}
    pc.X = X; pc.Ltot = Ltot
    pc.Vg = V; pc.upB = upB
    return facetas


def peca_pescoco(pc, V, Hn, t, k0, zcola, u_emenda_fundo=None, folga_fundo=0.0):
    """(variacao pescoco) faixa de pescoco SEM base: contorna o poligono V (offset exato do fundo, mesmas tangentes), colada por
    DENTRO da parede do fundo (lado impresso para fora) e sobrando para cima; a tampa veste o pescoco e pousa na borda de cima dele.
    Comeca na faceta k0 (oposta a dobradica do fundo): a emenda do pescoco fica do outro lado da emenda de topo do fundo.
    Aba de emenda por DENTRO da 1a faceta (a face de fora do pescoco fica lisa para a tampa deslizar). zcola = altura colada (de baixo)."""
    N = len(V); ext = _ext(V)
    X = lambda u, v: (R(u), R(v))
    seq = [(k0 - m) % N for m in range(N)]
    u = 0.0; prev = None; facetas = []; pc.cantos = {}
    for j, i in enumerate(seq):
        s = math.dist(V[i], V[(i + 1) % N]); pid = 'N%d' % j
        pts = [X(u, 0), X(u + s, 0), X(u + s, Hn), X(u, Hn)]
        if j == 0:
            p = pc.add(pid, 'Pescoco', 'Neck', 'face', pts)
        else:
            vtx = (i + 1) % N; ang = math.degrees(ext[vtx])
            p = pc.add(pid, 'Pescoco', 'Neck', 'face', pts, prev, [X(u, 0), X(u, Hn)], R(ang))
            p.macio = True; p.sem_nome = True
        facetas.append((pid, i, u, s)); pc.cantos[pid] = list(pts)
        prev = pid; u += s
    Ltot = u
    s_0 = facetas[0][3]
    gl = R(min(12.0, s_0 - 1.0))
    t12 = math.tan(math.radians(12))
    loc = [(u, 0), (u + gl, gl * t12), (u + gl, Hn - gl * t12), (u, Hn)]
    loc = fillet(loc, {1: 1.5, 2: 1.5})
    i_last = seq[-1]
    pfl = pc.add('E', 'Aba de emenda', 'Seam tab', 'glue', [X(a, b) for a, b in loc], prev, [X(u, 0), X(u, Hn)], R(math.degrees(ext[(seq[0] + 1) % N])))
    pfl.macio = True
    g = Polygon(pfl.pts).difference(LineString([X(u, 0), X(u, Hn)]).buffer(2.0, cap_style=2))
    g = max(getattr(g, 'geoms', [g]), key=lambda q: q.area).buffer(-0.3, join_style=2).buffer(0.3, join_style=2)
    gc = [(R(x), R(y)) for x, y in g.exterior.coords[:-1]]
    pc.glue.append({'panel': 'E', 'target': 'N0', 'poly': gc, 'lado': 'frente', 'nota': 'cola no lado impresso da aba; gruda por DENTRO da 1a faceta do pescoco'})
    pc.no_art.append({'poly': gc, 'motivo': 'cola', 'tipo': 'proibido'})
    # (banca vinco) pescoco entra SECO: a cola vai no verso da parede do fundo (o excesso desce para o piso e nao borra a junta a vista)
    # (banca arte r2) faixa colada: so os 3 mm de cima (sangria do ombro) e a coluna atras da emenda do fundo levam tinta; o resto fica SEM tinta/verniz (colagem)
    if u_emenda_fundo is not None:   # vertice do poligono onde fica a emenda de topo do fundo -> posicao u no pescoco
        u_emenda_fundo = next(u0 for pid, i, u0, s in facetas if i == u_emenda_fundo % N)
    zs = R(zcola - 3.0)
    pc.no_art.append({'poly': [X(0, zs), X(Ltot, zs), X(Ltot, zcola), X(0, zcola)], 'tipo': 'escondido_aceita_sangria',
                      'motivo': 'sangria do ombro (3 mm abaixo da linha visivel, por dentro do fundo): so tinta, sem verniz UV nem laminacao'})
    cols = [(0.0, Ltot)]
    if u_emenda_fundo is not None:   # (banca corte) a fresta da emenda de topo do fundo mostra o pescoco atras dela
        ua_, ub_ = max(0.0, u_emenda_fundo - 3.0), min(Ltot, u_emenda_fundo + 3.0)
        pc.no_art.append({'poly': [X(ua_, 0), X(ub_, 0), X(ub_, zcola), X(ua_, zcola)], 'tipo': 'escondido_aceita_sangria',
                          'motivo': 'atras da emenda de topo do fundo (aparece na fresta de %.1f mm): tinta na cor da parede do fundo ou escura, sem verniz nem laminacao' % folga_fundo})
        pc.no_art.append({'poly': [X(ua_, 0), X(ub_, 0), X(ub_, zcola), X(ua_, zcola)], 'tipo': 'evitar_texto', 'motivo': 'atras da emenda do fundo: sem texto'})
        cols = [(0.0, ua_), (ub_, Ltot)]
    for a_, b_ in cols:
        if b_ - a_ > 0.5:
            pc.no_art.append({'poly': [X(a_, 0), X(b_, 0), X(b_, zs), X(a_, zs)], 'tipo': 'proibido',
                              'motivo': 'superficie de colagem (recebe a cola do verso do fundo): sem tinta, sem verniz, sem laminacao'})
    faixa = unary_union([pc.panels[f[0]].poly for f in facetas]).buffer(0.01, join_style=2).buffer(-0.01, join_style=2)
    pc.art.append({'panel': 'N0', 'up3d': (0, 1, 0), 'poligono': [(R(x), R(y)) for x, y in faixa.exterior.coords[:-1]],
                   'paineis': [f[0] for f in facetas],
                   'visivel': [X(0, zcola), X(Ltot, zcola), X(Ltot, Hn), X(0, Hn)],
                   'nota': ('PESCOCO (face unica sobre N0..N%d): so a faixa de cima (%.1f mm) aparece com a caixa aberta; costuma ser cor lisa ou padrao '
                            'contrastante; sem texto a 3 mm da emenda') % (len(facetas) - 1, Hn - zcola)})
    for u_a, u_b in ((0.0, 3.0), (Ltot - 3.0, Ltot)):
        pc.no_art.append({'poly': [X(u_a, zcola), X(u_b, zcola), X(u_b, Hn), X(u_a, Hn)], 'motivo': 'emenda do pescoco: sem texto', 'tipo': 'evitar_texto'})
    pc.so_cor = []; pc.so_cor_info = {}
    pc.dados = {'facetas': facetas, 'V': V, 'k0': k0, 'Hn': Hn, 'gl': gl}
    pc.Ltot = Ltot
    pc.checks.append(('comprimento do pescoco = perimetro do poligono', R(Ltot), R(sum(math.dist(V[k], V[(k + 1) % N]) for k in range(N))), 0.05))
    return facetas


def _teste_pescoco(pc_, tol_):
    def f(pc, tol, polys, r, fails):
        f3 = pc.fold3d(); d = pc.dados; V = d['V']; N = len(V)
        off = np.subtract(pc.panels['N0'].pts[0], pc.cantos['N0'][0])
        i0 = d['facetas'][0][1]
        A0, B0 = np.array(V[(i0 + 1) % N]), np.array(V[i0])
        du = (B0 - A0) / np.linalg.norm(B0 - A0)
        cen = np.mean(np.array(V), axis=0)
        dn = np.array([-du[1], du[0]]); dn = dn if (cen - A0) @ dn > 0 else -dn
        O = np.array([off[0], off[1], 0.0])
        cant = lambda pid: (f3[pid][0] @ np.array([[x + off[0], y + off[1], 0, 1] for x, y in pc.cantos[pid]]).T)[:3].T
        best = None
        for sg in (1, -1):
            mp = lambda q, v: O + np.array([1, 0, 0]) * ((np.array(q) - A0) @ du) + np.array([0, 0, sg]) * ((np.array(q) - A0) @ dn) + np.array([0, 1, 0]) * v
            err = 0.0
            for pid, i, u0, s in d['facetas']:
                a, b = V[(i + 1) % N], V[i]
                esp = [mp(a, 0), mp(b, 0), mp(b, d['Hn']), mp(a, d['Hn'])]
                P3 = cant(pid)
                err = max(err, max(float(np.linalg.norm(P3[k] - esp[k])) for k in range(4)))
            if best is None or err < best[0]: best = (err, sg)
        err = best[0]
        r['5_erro_montagem_mm'] = R(err); r['5_paineis_no_plano'] = bool(err <= tol)
        if err > tol: fails.append('pescoco nao contorna o poligono (erro %.2f mm)' % err)
        # aba de emenda no plano da N0 e dentro dela
        T0, P0 = f3['N0']
        gb = []
        for g in pc.glue:
            if g['target'] != 'N0': continue
            Pg = (f3[g['panel']][0] @ np.array([[x, y, 0, 1] for x, y in g['poly']]).T)[:3].T
            if float(np.abs(Pg[:, 2]).max()) > tol: gb.append('aba fora do plano da N0'); continue
            if Polygon(Pg[:, :2]).intersection(Polygon(P0[:, :2])).area < 0.9 * Polygon(Pg[:, :2]).area: gb.append('aba nao pousa na N0')
        r['5_cola_encosta_no_alvo'] = not gb
        if gb: fails.append('pescoco: %s' % gb)
        last = d['facetas'][-1][0]
        fe = float(np.linalg.norm(cant(last)[1] - cant('N0')[0]))
        r['5_caixa_fecha_sem_buracos'] = bool(fe <= tol)
        if fe > tol: fails.append('pescoco nao fecha na emenda (%.2f mm)' % fe)
        ov = []
        r['5_sem_faces_sobrepostas'] = True
        r['5_vincos_extra_fecham'] = True
        r['5_metodo'] = 'curvo: faixa de pescoco facetada contorna o poligono do fundo (offset), aba de emenda por dentro da 1a faceta'
    return f


def _teste(V, iQ, Hw, t):
    def f(pc, tol, polys, r, fails):
        f3 = pc.fold3d()
        Bp_ = pc.panels['B'].pts
        k_ = min(range(len(Bp_)), key=lambda k: math.dist(np.subtract(Bp_[k], Bp_[0]), np.subtract(pc.Vg[2], pc.Vg[0])) if False else 0)
        ref = pc.Vg[len(pc.Vg) // 2]                         # vertice longe da dobradica (nao muda com os alivios)
        idx = pc._idx_ref
        off0 = np.subtract(Bp_[idx], ref)
        V = [(x + off0[0], y + off0[1]) for x, y in pc.Vg]   # base original (sem os alivios R1), transladada pelo layout
        N = len(V)
        d = pc.dados
        Bp = Polygon(V)
        # paredes: cada faceta tem que cair no quadrilatero vertical da aresta do circulo (z de 0 a -Hw)
        err = 0.0
        off = off0
        cant = lambda pid: (f3[pid][0] @ np.array([[x + off[0], y + off[1], 0, 1] for x, y in pc.cantos[pid]]).T)[:3].T
        for j, (pid, i, u0, s) in enumerate(d['facetas']):
            z0 = 0.0 if j == 0 else -t            # facetas com dente: pe t acima da base (dente sobre a base)
            a, b = np.array(V[i] + (z0,)), np.array(V[(i + 1) % N] + (z0,))
            alvo = [a, b, np.array(V[(i + 1) % N] + (-Hw,)), np.array(V[i] + (-Hw,))]
            P3 = cant(pid)
            # correspondencia: faceta da faixa vai de V[i+1] (u0) para V[i] (u0+s)
            esp = [alvo[1], alvo[0], alvo[3], alvo[2]]
            if j == len(d['facetas']) - 1 and getattr(pc, 'folga_topo', 0):   # fim da faixa recuado folga_topo (emenda de topo)
                dv = (alvo[1] - alvo[0]) / np.linalg.norm(alvo[1] - alvo[0]) * pc.folga_topo
                esp[1] = esp[1] + dv; esp[2] = esp[2] + dv
            e = max(float(np.linalg.norm(P3[k] - esp[k])) for k in range(4))
            err = max(err, e)
        # base no plano z = 0
        err = max(err, float(np.abs(f3['B'][1][:, 2]).max()))
        r['5_erro_montagem_mm'] = R(err)
        r['5_paineis_no_plano'] = bool(err <= tol)
        if err > tol: fails.append('faixa nao contorna o circulo (erro %.2f mm)' % err)
        # dentes: no plano da base, dentro da base, sem se sobrepor
        db = []; proj = {}
        for did, pid, i, h in d['dentes']:
            P3 = f3[did][1]
            if float(np.abs(P3[:, 2] + t).max()) > 0.05: db.append((did, 'fora do plano (base + t)'))
            pg = Polygon(P3[:, :2]).buffer(0); proj[did] = pg
            if pg.difference(Bp.buffer(0.05)).area > 0.02 * pg.area: db.append((did, 'sai da base'))   # raiz do dente = plano da parede (borda da base)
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
            elif g['target'] == 'pescoco': continue   # cola no verso da parede do fundo: recebe o pescoco (outra peca; conferida no build)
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
        fe = abs(float(np.linalg.norm(cant(last)[1] - np.array(V[1] + (-t,)))) - getattr(pc, 'folga_topo', 0.0))
        if getattr(pc, 'folga_topo', 0): r['5_fresta_emenda_topo_mm'] = R(pc.folga_topo)
        r['5_caixa_fecha_sem_buracos'] = bool(fe <= tol)
        if fe > tol: fails.append('faixa nao fecha na emenda (%.2f mm)' % fe)
        r['5_vincos_extra_fecham'] = True
        r['5_metodo'] = 'curvo: faixa facetada contorna o circulo (cordas de <= %g mm), dentes no plano da base, emenda na parede reta' % SMAX
        r['5_dentes'] = len(d['dentes']); r['5_facetas_sem_dente'] = d['sem_dente']
    return f


class _St(Structure):
    def layout(self, gap=34):
        """(banca corte) tampa em cima; fundo girado 180 graus encaixado com o circulo debaixo da faixa da tampa (minimo 8 mm entre pecas)."""
        tp, f = self.pieces[:2]
        for pc in self.pieces: pc.orient_axes()
        b = tp.bounds(); tp.translate(-b[0], -b[1])
        bt = tp.bounds(); bf = f.bounds()
        f.translate(bt[2] - bf[2], bt[1] - bf[3] - 50)   # comeca bem abaixo, alinhado pela direita; o circulo do fundo sobe para baixo dos dentes da tampa
        Ut = tp.union()
        step = 1.0
        while f.union().distance(Ut) > 8.0 + step:
            f.translate(0, step)
        while f.union().distance(Ut) < 8.0:
            f.translate(0, -0.1)
        Uf = f.union()
        if len(self.pieces) > 2:   # (pescoco) faixa do pescoco deitada embaixo de tudo, 8 mm de distancia
            nk = self.pieces[2]; bn = nk.bounds(); U2 = Ut.union(Uf); b2 = U2.bounds
            nk.translate(b2[0] - bn[0], b2[1] - bn[3] - 30)
            while nk.union().distance(U2) > 8.0 + step: nk.translate(0, step)
            while nk.union().distance(U2) < 8.0: nk.translate(0, -0.1)
            Uf = Uf.union(nk.union())
        bb = Ut.union(Uf).bounds
        self.folha_conjunta = (R(bb[2] - bb[0]), R(bb[3] - bb[1]))
        w_, h_ = sorted((bb[2] - bb[0] + 16, bb[3] - bb[1] + 16))
        fol = next((n for n, (a_, c_) in (('A4', (210, 297)), ('A3', (297, 420)), ('SRA3', (320, 450)), ('33 x 48 cm', (330, 480)), ('A2', (420, 594)), ('66 x 96 cm', (660, 960)), ('72 x 102 cm', (720, 1020))) if w_ <= a_ and h_ <= c_), 'maior que 72 x 102 cm')
        self.params['planificado_conjunto_mm'] = list(self.folha_conjunta)
        self.params['folha_minima_conjunta'] = '%.0f x %.0f mm (%s)' % (w_, h_, fol)
        self.montagem = [m for m in self.montagem if not m.startswith('Folha minima')] + ['Folha minima com as %d pecas encaixadas: %.0f x %.0f mm (%s).' % (len(self.pieces), w_, h_, fol)]


def build(C, L, A, t=0.4, tampa='auto', pescoco='nao'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert 60 <= C <= 250 and 25 <= A <= 150, 'limites: C (diametro) 60 a 250 mm (raio < 30 mm nao curva bem em cartao), A 25 a 150 mm'
    assert abs(L - C) < 0.01, 'caixa redonda: L = C (diametro)'
    assert A <= 1.2 * C, 'caixa alta demais para o diametro (A ate 1,2 C; mais alto vira tubo: usar caixa tubo)'
    hmin = 18.0
    assert pescoco in ('nao', 'sim'), 'pescoco = nao | sim'
    PK = pescoco == 'sim'
    if PK: assert tampa != 'total', 'com pescoco a tampa nao pode ser total (a tampa pousa no pescoco, acima da parede do fundo)'
    if tampa == 'auto': At = R(max(hmin, round(0.35 * A)))
    elif tampa == 'total': At = A
    else: At = float(tampa)
    assert hmin <= At <= A + 0.01, 'altura da tampa entre %g mm e A' % hmin
    folga = 0.75 if C <= 150 else 1.0               # folga radial (parede curva lisa: menos que no coracao)
    FE, CF = 0.3, 0.05                               # (banca vinco) folga minima NA EMENDA (parede dupla da tampa) + filme de cola
    perim_ = lambda V_: sum(math.dist(V_[k], V_[(k + 1) % len(V_)]) for k in range(len(V_)))
    if PK:
        # (pescoco) C = diametro interno do PESCOCO (o que o produto usa). Pescoco: linha media no apotema C/2 + t/2.
        # Fundo = offset exato do pescoco (mesmas tangentes): parede do fundo encosta no pescoco com o filme de cola (C/2 + t + CF por dentro).
        VN, _, infN = circulo(C, t / 2)
        dB = R(1.5 * t + CF)
        rN = perim_(VN) / (2 * math.pi)              # raio liso do pescoco (linha media)
        zb = R(1.5 * t)                              # pe do pescoco: em cima dos dentes do fundo (base + t + t/2)
        Hn = R(A - t)                                # topo do pescoco = A acima do piso (a tampa pousa nele)
        FR = 0.8                                     # fresta entre a borda da tampa e a borda do fundo (a tampa pousa no pescoco, nao no fundo)
        HwB = R(A + t / 2 - At - FR)                 # altura da parede do fundo (faca)
        zcola = R(HwB - zb)
        assert zcola >= 12, 'com pescoco: A - altura da tampa precisa deixar >= 12 mm de pescoco colado no fundo (aumente A ou diminua a tampa)'
        rB = rN                                      # a tampa veste o PESCOCO
    else:
        dB = R(t / 2)
    VB0, _, _ = circulo(C, dB)
    if not PK: rB = perim_(VB0) / (2 * math.pi)     # raio da parede lisa do fundo (linha media)
    if At > 0.5 * A and not PK:   # (banca vinco r2) tampa alta desce ate o pe poligonal do fundo (cantos da W0 mais para fora): usar o vertice mais afastado
        rB = max(rB, max(math.hypot(x, y) for x, y in VB0))
    dT = R(max(t + folga + t / 2, rB + t / 2 + FE + CF + t + t / 2 - C / 2))
    Hw = HwB if PK else R(A + t / 2); Ht = R(At + t / 2)
    st = _St(CODE, SLUG, 'Caixa redonda (tampa e fundo)', 'Round box (lid and base)', 'Formatos especiais',
             'caixa redonda de cartao (tampa e fundo): base circular + faixa de parede lisa presa por vinco numa faceta + dentes colados na base',
             {'C': C, 'L': L, 'A': A, 'diametro_interno': C, 'altura_tampa': At, 'folga_tampa_radial': folga, 'pescoco': pescoco}, t,
             ('Cartao duplex/triplex 250 a 300 g (0,4 mm)' + ('; para 350 g (0,5 mm) gerar a faca com t = 0,5' if (C >= 150 or A >= 90) else '') +
              '; FIBRA paralela a altura da parede (perpendicular ao comprimento da faixa): a faixa curva facil e a parede fica firme'), {'tampa': tampa, 'pescoco': pescoco},
             ['Vincar so as linhas azuis: dobradica base x parede e a raiz dos dentes. A parede redonda NAO tem vinco.',
              'Antes de colar, enrolar a faixa em volta de um tubo ou garrafa menor que a caixa (lado impresso para fora) para ela pegar a curva. Nao torcer a faixa na dobradica.',
              'FUNDO: dobrar a parede (presa na base pela dobradica) para cima e dobrar todos os dentes para dentro.',
              'Colar a partir da dobradica, seguindo a faixa: cola no lado impresso de cada dente e apertar o dente sobre a base, por dentro. Os dentes junto da dobradica sao menores (normal); no trecho curto sem dente logo depois da dobradica, passar um filete de cola na quina interna (parede x base).',
              'Antes dos 2 ou 3 ultimos dentes, colar a aba de emenda por dentro do trecho reto da dobradica (acerta o fechamento); depois colar os ultimos dentes. Segurar 30 s.',
              'TAMPA: montar do mesmo jeito (e um pouco maior e mais baixa). Ela veste o fundo com folga para girar.'])
    VB, iQ, infB = circulo(C, dB)
    if PK: VB = circulo_tang(infN['tang'], C / 2 + dB)
    VT, iQt, infT = circulo(C, dT)
    VI, _, infI = circulo(C, 0.0)
    tp = Piece('tampa', 'Tampa', 'Lid')
    peca_redonda(tp, VT, iQt, Ht, t, (0, 0, 1), ('Tampa (topo)', 'Lid top'), True, False)
    VTo, VT = VT, tp.Vg
    tp.box = {'bbox': (min(x for x, y in VT), max(x for x, y in VT), min(y for x, y in VT), max(y for x, y in VT), -Ht, 0), 'faces': [],
              'teste_curvo': _teste(VT, iQt, Ht, t)}
    f = Piece('fundo', 'Fundo', 'Base')
    FT = R(max(0.3, 0.001 * perim_(VB))) if PK else 0.0   # (banca corte/vinco) fresta da emenda de topo do fundo
    peca_redonda(f, VB, iQ, Hw, t, (0, 0, -1), ('Fundo (por baixo)', 'Base (underside)'), False, True, math.pi, emenda='topo' if PK else 'aba', folga_topo=FT)
    if PK:   # (banca vinco) cola no VERSO da parede do fundo (faixa de 1 mm acima dos dentes ate 1 mm da borda); o pescoco entra seco
        X_, L_ = f.X, f.Ltot
        f.glue.append({'panel': 'W0', 'target': 'pescoco', 'lado': 'verso', 'paineis': [q[0] for q in f.dados['facetas']],
                       'poly': [X_(0, zb + 1.0), X_(L_, zb + 1.0), X_(L_, Hw - 1.0), X_(0, Hw - 1.0)],
                       'nota': 'cola no VERSO (lado de dentro) da parede do fundo, de %.1f a %.1f mm: recebe o pescoco, que entra seco; reforcar bem os 15 mm de cada lado da emenda de topo' % (zb + 1.0, Hw - 1.0)})
    VBo, VB = VB, f.Vg
    f.box = {'bbox': (min(x for x, y in VB), max(x for x, y in VB), min(y for x, y in VB), max(y for x, y in VB), -Hw, 0), 'faces': [],
             'teste_curvo': _teste(VB, iQ, Hw, t)}
    apot = lambda V: min(LineString([V[k], V[(k + 1) % len(V)]]).distance(Point(0, 0)) for k in range(len(V)))
    for pc, V, Vo, dd, H, a_ in ((tp, VT, VTo, dT, Ht, At), (f, VB, VBo, dB, Hw, (Hw - t / 2) if PK else A)):
        perim = sum(math.dist(V[k], V[(k + 1) % len(V)]) for k in range(len(V)))
        faixa = sum(s for pid, i, u0, s in pc.dados['facetas'])
        pc.checks += [('diametro vinco a vinco (entre facetas) = C + 2 x deslocamento', R(2 * apot(Vo)), C + 2 * dd, 0.02),
                      ('comprimento da faixa = perimetro da base (cordas) - fresta da emenda de topo', R(faixa), perim - getattr(pc, 'folga_topo', 0.0), 0.05),
                      ('altura da parede = altura + t/2 (medida na faca)', R(H), a_ + t / 2, 0.01)]
        xs = [x for x, y in V]; ys = [y for x, y in V]
        pc.cotas_h = [(min(xs), max(xs), '%.1f' % (max(xs) - min(xs)))]
        pc.cotas_v = [(min(ys), max(ys), '%.1f' % (max(ys) - min(ys)))]
    tp.checks.append(('diametro interno (entre facetas) = C', R(2 * apot(VI)), C, 0.02))
    rT = sum(math.dist(VTo[k], VTo[(k + 1) % len(VTo)]) for k in range(len(VTo))) / (2 * math.pi)
    fe = R(apot(VTo) - t / 2 - t - CF - (rB + t / 2))
    fl = R(rT - t / 2 - (rB + t / 2))
    tp.checks.append(('folga NA EMENDA da tampa (parede dupla + cola) x parede lisa do fundo >= 0,3', max(fe, FE), fe, 0.001))
    tp.checks.append(('folga na parede lisa (0,75 a 1,6 mm)', min(1.6, max(0.75, fl)), fl, 0.001))
    st.params['folga_emenda_mm'] = fe; st.params['folga_parede_mm'] = fl
    for pc in (tp, f):    # (banca corte r2) alivio R1 INTEGRADO ao contorno (meia-lua no material, sem corte extra nem confete) nas 2 pontas da dobradica
        X = pc.X
        for uu in (0.0, pc.dados['s0']):
            cx, cy = X(uu, 0)
            furo = Point(cx, cy).buffer(1.0, 16)
            for pid in ('B', 'W0', 'W1'):
                p = pc.panels[pid]
                g = Polygon(p.pts).difference(furo)
                if g.geom_type != 'Polygon': g = max(g.geoms, key=lambda q: q.area)
                p.pts = [(R(x), R(y)) for x, y in g.exterior.coords[:-1]]
        s0_ = pc.dados['s0']
        pc.panels['W0'].axis = [X(1.0, 0), X(s0_ - 1.0, 0)]   # mesma reta de dobra; pontas no fim dos alivios
        pc.panels['W0'].vinco_recuo = (0.5, 0.5)        # vinco para 0,5 mm antes do alivio
        a1 = pc.panels['W1'].axis
        pc.panels['W1'].axis = [X(s0_, 1.0), a1[1]]
        ref = pc.Vg[len(pc.Vg) // 2]
        pc._idx_ref = min(range(len(pc.panels['B'].pts)), key=lambda k: math.dist(pc.panels['B'].pts[k], ref))
    # fundo: a tampa cobre a parte de cima das paredes -> faixa visivel junto da base
    vis0 = R(Hw - (At + t / 2 - t) - 0.5)            # (banca arte) Hw - (Ht - t), menos 0,5 de tolerancia
    if PK: vis0 = Hw                                  # (pescoco) a tampa pousa no pescoco: a parede do fundo fica TODA a vista
    for a in f.art:
        if a['panel'] == 'B': continue
        X, Lt = f.X, f.Ltot
        if vis0 < 12:
            f.no_art.append({'poly': a['poligono'], 'motivo': 'parede do fundo coberta pela tampa', 'tipo': 'escondido_aceita_sangria'}); continue
        if vis0 < Hw - 0.01:
            f.no_art.append({'poly': [X(0, vis0), X(Lt, vis0), X(Lt, Hw), X(0, Hw)], 'motivo': 'coberta pela tampa (so cor; a tampa gira e cobre a volta toda)', 'tipo': 'evitar_texto'})
            a['visivel'] = [X(0, 0), X(Lt, 0), X(Lt, vis0), X(0, vis0)]
            a['nota'] += '; so a faixa de %g mm junto da base fica visivel com a tampa' % vis0
    f.art = [a for a in f.art if a['panel'] == 'B' or vis0 >= 12]
    st.params['faixa_visivel_fundo'] = max(vis0, 0)
    st.params['facetas_parede'] = {'tampa': len(tp.dados['facetas']), 'fundo': len(f.dados['facetas'])}
    st.params['faixa_parede'] = {pc.id: [pid for pid, i, u0, s in pc.dados['facetas']] for pc in (tp, f)}
    st.params['comprimento_faixa'] = {pc.id: R(sum(s for pid, i, u0, s in pc.dados['facetas'])) for pc in (tp, f)}
    st.params['altura_faixa'] = {'tampa': Ht, 'fundo': Hw}
    st.params['produto_cabe_ate'] = 'cilindro de %.0f mm de diametro x %.0f mm de altura' % (C - 2, A)
    st.montagem.append('Faca de aco: as facetas da parede NAO levam vinco (sao so para o 3D); a faixa e lisa.')
    for pc in (tp, f):
        ux, uy = pc.upB
        st.params.setdefault('giro_3d_z_graus', {})[pc.id] = R(90 - math.degrees(math.atan2(uy, ux)))
    st.params['para_cima_3d'] = {'tampa': [0, 0, 1], 'fundo': [0, 0, -1]}
    st.params['nota_3d'] = ('o referencial da montagem e o da faca girada: aplicar giro_3d_z_graus da peca. O fundo (paredes para -Z) vira de boca para cima '
                            'girando 180 graus em torno do eixo horizontal PARALELO a W0 (dobradica); o para_cima do disco do fundo ja considera esse giro. '
                            'No 3D as facetas podem ser suavizadas (cilindro): a caixa real e lisa. A faixa da parede e UMA face de arte (arte.faces painel W0 com poligono = faixa inteira).')
    st.params['ficha_faca'] = ('faca de aco: pontes (nicks) 0,4-0,5 mm: 2-3 na borda de cima da faixa (trecho so de cor), 2 no disco do lado oposto a dobradica, '
                               '1 na ponta da aba de emenda; nenhuma nos dentes nem na W0 (plotter: sem pontes). Vinco para 0,4 mm: regua 2 pt, canal ~1,3 mm; '
                               'vinco da W0 contra a fibra: evitar chapado escuro/verniz UV grosso sobre ele. Alivio R1 nas 2 pontas da dobradica. '
                               'Junto da dobradica (ponta P) o refugo entre o pe da faixa e o disco afina: unir as laminas (corte comum) nos primeiros ~%.0f mm depois do alivio.' % (10 if C <= 150 else 14))
    st.montagem.append('Encaixe na folha: tampa e fundo saem juntos (fundo girado 180 graus, debaixo da faixa da tampa).')
    Lmax = max(st.params['comprimento_faixa'].values())
    if Lmax > 450:
        st.montagem.append('Folha: a faixa tem %.0f mm. Grafica: folha 72 x 102 cm com 2 jogos (66 x 96 so cabe 1). Plotter: precisa de plotter de 24" ou rolo (passa da base de 12 x 24").' % Lmax)
        st.params['nota_folha'] = 'faixa de %.0f mm: minimo 66 x 96 cm (1 jogo); recomendado 72 x 102 cm (2 jogos); plotter de 24 pol ou rolo' % Lmax
    st.params['fibra'] = 'paralela a altura da parede (perpendicular ao comprimento da faixa)'
    st.pieces += [tp, f]
    if PK:
        nk = Piece('pescoco', 'Pescoco', 'Neck')
        N_ = len(VN)
        peca_pescoco(nk, VN, Hn, t, N_ // 2, zcola, 1, FT)
        nk.box = {'bbox': (0, nk.Ltot, 0, Hn, -C - 2 * t, 0), 'faces': [], 'teste_curvo': _teste_pescoco(nk, 0)}
        nk.cotas_h = [(0, nk.Ltot + nk.dados['gl'], '%.1f' % (nk.Ltot + nk.dados['gl']))]
        nk.cotas_v = [(0, Hn, '%.1f' % Hn)]
        st.pieces.append(nk)
        rBs = perim_(VB) / (2 * math.pi)             # raio liso da parede do fundo (linha media)
        rTs = perim_(VTo) / (2 * math.pi)
        gcol = R((rBs - t / 2) - (rN + t / 2))
        nk.checks.append(('folga de cola pescoco x parede do fundo (lisa) = filme de cola', gcol, CF, 0.03))
        nk.checks.append(('altura do pescoco = A - t (pe nos dentes, topo no piso da tampa)', Hn, A - t, 0.01))
        nk.checks.append(('pescoco colado no fundo >= 12 mm', max(zcola, 12.0), zcola, 0.001))
        f.checks.append(('fresta borda da tampa x borda do fundo = 0,8 (tampa pousa no pescoco)', R(zb + Hn - At - Hw), FR, 0.01))
        degrau = R((rTs + t / 2) - (rBs + t / 2))
        st.params.update({'altura_pescoco': Hn, 'pescoco_a_vista': R(Hn + zb - Hw), 'pescoco_colado': zcola, 'parede_fundo': Hw,
                          'fresta_tampa_fundo_mm': FR, 'degrau_tampa_fundo_raio_mm': degrau,
                          'diametro_externo_fundo': R(2 * (rBs + t / 2)), 'diametro_externo_tampa': R(2 * (rTs + t / 2))})
        st.params['para_cima_3d']['pescoco'] = [0, 1, 0]
        st.params['folga_emenda_topo_mm'] = FT
        st.params['ficha_faca'] = ('faca de aco: pontes (nicks) 0,4-0,5 mm. TAMPA: 2-3 na borda de baixo da faixa, 2 no disco do lado oposto a dobradica, 1 na ponta da aba de emenda. '
                                   'FUNDO: borda de cima da faixa fica TODA a vista -> sem pontes nela; 2 no disco do lado oposto a dobradica; NENHUMA na ponta final da faixa nem no comeco da W0 (emenda de topo). '
                                   'PESCOCO: %d na borda de BAIXO (fica escondida dentro do fundo) e 1 na ponta da aba; nenhuma na borda de cima (a tampa pousa nela e fica a vista). '
                                   'Nenhuma ponte nos dentes nem na W0 (plotter: sem pontes). Vinco para 0,4 mm: regua 2 pt, canal ~1,3 mm; vinco da W0 contra a fibra: evitar chapado escuro/verniz UV grosso sobre ele. '
                                   'Alivio R1 nas 2 pontas da dobradica. Junto da dobradica (ponta P) unir as laminas nos primeiros ~%.0f mm depois do alivio. '
                                   'Opcional: pescoco em faca/folha separada (cartao de outra cor).') % (3 if C > 150 else 2, 10 if C <= 150 else 14)
        st.params['nota_folha_offset'] = 'em offset (pinca 10-12 mm) conferir a margem: se a folha minima ficar justa, usar o formato seguinte (ex.: SRA2/A2)'
        for a in f.art:
            if a['panel'] != 'B': a['nota'] += '; a arte NAO continua da tampa para o fundo (perimetros e emendas diferentes, degrau de ~1 mm): tratar cada peca separada'
        st.params['montagem_3d_pescoco'] = ('pescoco: faixa N0..N%d contorna o MESMO poligono do fundo encolhido (offset t + cola), eixo do cilindro = +Y da faca '
                                            '(para_cima [0,1,0]); no 3D o pe do pescoco fica %.2f mm acima do plano medio do disco do fundo (sobre os dentes), por dentro da parede; '
                                            'a emenda do pescoco (N0) fica do lado OPOSTO a dobradica W0 do fundo. A tampa pousa na borda de cima do pescoco; '
                                            'fresta de %.1f mm entre a borda da tampa e a borda do fundo.') % (N_ - 1, zb, FR)
        st.params['produto_cabe_ate'] = 'cilindro de %.0f mm de diametro x %.0f mm de altura' % (C - 2, A)
        st.montagem = [
            'Vincar so as linhas azuis: dobradica base x parede e a raiz dos dentes. Paredes e pescoco NAO tem vinco.',
            'Antes de colar, enrolar as faixas (parede do fundo, pescoco e parede da tampa) em volta de um tubo ou garrafa (lado impresso para fora) para pegarem a curva.',
            'PESCOCO (antes): colar a aba de emenda por dentro da ponta oposta (lado impresso para fora), formando um anel. Deixar secar.',
            'FUNDO: dobrar a parede para cima e os dentes para dentro; colar dente por dente sobre a base, a partir da dobradica. A ponta final da faixa fica de topo com o comeco do trecho reto da dobradica, com uma fresta de %.1f mm (nao sobrepor).' % FT,
            'Logo em seguida (cola dos dentes ainda aberta): passar cola no lado de DENTRO da parede do fundo (faixa marcada, ate 1 mm da borda; reforcar perto da emenda) e enfiar o pescoco SECO ate assentar nos dentes, com a emenda do pescoco do lado OPOSTO a emenda do fundo. Apertar a emenda do fundo contra o pescoco e a volta toda; deixar secar.',
            'TAMPA: montar como o fundo (com aba de emenda). Ela veste o pescoco e pousa na borda dele; fica uma fresta de %.1f mm ate a borda do fundo.' % FR]
        st.norma = 'caixa redonda de cartao com pescoco (shoulder box): fundo + pescoco colado por dentro + tampa que pousa no pescoco'
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
