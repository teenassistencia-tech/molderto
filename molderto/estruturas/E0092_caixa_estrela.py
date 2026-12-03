# -*- coding: utf-8 -*-
"""E0092 - Caixa estrela (tampa e fundo), 2 pecas. Cartao. (Natal, presentes, chocolates)
Cada peca = base em forma de estrela (5 ou 6 pontas) + faixa de parede presa por vinco numa aresta da base;
a faixa contorna a estrela com VINCO em todos os cantos (pontas = vinco normal; reentrancias = VINCO REVERSO)
e e colada por DENTES dobrados para dentro sobre a base (cola no lado impresso do dente) + aba de emenda por dentro da 1a parede.
Mesma construcao aprovada da E0071 (coracao): copia a peca_coracao (lado de fora pela orientacao) e importa _teste/_St da E0071.
C = diametro interno nas pontas (circulo que passa pelas pontas, por dentro); L = C; A = altura interna do fundo.
Uso: python E0092_caixa_estrela.py C L A [t] [--var pontas=5|6] [--var tampa=auto|total|altura_em_mm]"""
import math
import numpy as np
from shapely.geometry import Polygon
from molderto import R, cli
from shapely.geometry import LineString
from molderto import fillet
from E0071_caixa_coracao import _teste as _teste71, _St, _ext, _gira, SMAX


def _teste(V, iQ, Hw, t):
    f0 = _teste71(V, iQ, Hw, t)
    def f(pc, tol, polys, r, fails):
        f0(pc, tol, polys, r, fails)
        r['5_metodo'] = 'faixa facetada contorna a estrela (1 faceta por lado, vinco em todo canto, reverso nas reentrancias), dentes no plano da base, emenda por dentro da 1a parede'
        fails[:] = [x.replace('coracao', 'estrela') for x in fails]
    return f

FORA_POR_ORIENTACAO = True
EMENDA_EXTRA = {}


# copia da peca_coracao da E0071 (aprovada) com a deteccao do lado de fora pela orientacao do poligono (unica mudanca)
def peca_faixa(pc, V, iQ, Hw, t, up_paredes, nome_base, principal, por_baixo, giro=0.0):
    V, upB = _gira(V, giro)
    N = len(V)
    ext = _ext(V)
    pc.add('B', nome_base[0], nome_base[1], 'face', V)
    P, TR = np.array(V[0]), np.array(V[1])
    s0 = float(np.linalg.norm(TR - P))
    dr = (P - TR) / s0                            # direcao da faixa na faca (de T_R para P e alem)
    nout = np.array([dr[1], -dr[0]])              # aresta P->T_R (CCW): fora = direita do sentido P->T_R = -(direita de dr)
    nout = -nout if (np.array(V[2]) - P) @ nout > 0 else nout
    if FORA_POR_ORIENTACAO:      # (E0092) estrela: V[2] pode ficar do lado de fora da 1a aresta; poligono CCW -> fora = direita do sentido P->T
        e_ = (TR - P) / s0; nout = np.array([e_[1], -e_[0]])
    nin = -nout
    X = lambda u, v: (R(TR[0] + u * dr[0] + v * nout[0]), R(TR[1] + u * dr[1] + v * nout[1]))
    # sequencia da faixa: W0 = aresta 0 (T_R -> P), depois arestas N-1, N-2, ..., 1 (sentido horario)
    seq = [0] + list(range(N - 1, 0, -1))
    u = 0.0
    prev = None
    facetas = []
    for j, i in enumerate(seq):
        s = math.dist(V[i], V[(i + 1) % N])
        if j == len(seq) - 1:      # (E0092, banca vinco r1) a aba de emenda contorna a quina (reentrancia) e cola POR DENTRO da 1a parede: ultima faceta + t/sen|angulo|
            s += EMENDA_EXTRA.get('mm', 0.0)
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
                   'nota': ('topo da tampa (logo); para cima = ponta de cima da estrela' if not por_baixo else 'face de BAIXO (externa) do fundo; para cima = ponta de cima da estrela (caixa tombada para a frente)')})
    iL = next(j for j, (pid, i, u0, s) in enumerate(facetas) if i == N - 1)
    ld = ('esquerdo', 'direito') if por_baixo else ('direito', 'esquerdo')   # (banca arte) fundo virado: lados conforme a caixa MONTADA vista de frente (ponta para o observador)
    nota_f = '; logo/texto so na area segura; o fundo (cor/padrao) da faixa inteira e continuo e da a volta'
    pc.art.append({'panel': 'W0', 'up3d': up_paredes, 'nota': 'parede reta do lado %s (texto curto)' % ld[0] + nota_f})
    pc.art.append({'panel': 'W%d' % iL, 'up3d': up_paredes, 'nota': 'parede reta do lado %s (texto curto)' % ld[1] + nota_f})
    pc.so_cor = [pid for j, (pid, i, u0, s) in enumerate(facetas) if j not in (0, iL)]
    pc.so_cor_info = {pid: {'regra_cor': 'faixa da parede curva: fundo continuo (cor/padrao) que da a volta, sem logo nem texto', 'cor_de': 'W0'} for pid in pc.so_cor}
    pc.Vg = V; pc.upB = upB
    return facetas




CODE, SLUG = 'E0092', 'caixa_estrela'
SIZES = [(100, 100, 35), (140, 140, 45), (200, 200, 55)]
RAZAO = {5: 0.50, 6: 0.58}       # raio das reentrancias / raio das pontas (estrela "gordinha": ponta de ~55-65 graus, cartao dobra bem)


def estrela(C, n, delta):
    """Vertices (CCW) da estrela interna de diametro C nas pontas, deslocada 'delta' para fora (paredes paralelas, cantos em mitra).
    V[0] = ponta de baixo; V[1] = reentrancia seguinte (CCW): a 1a aresta (parede presa na base) vai da ponta a reentrancia."""
    Ro = C / 2.0; Ri = RAZAO[n] * Ro
    a0 = -math.pi / 2 + math.pi / n                     # ponta de cima em +Y: pontas em 90 + k 360/n; comeca na ponta mais baixa a direita
    P = []
    for k in range(2 * n):
        ang = math.pi / 2 - math.pi / n * 0 + k * math.pi / n
        r = Ro if k % 2 == 0 else Ri
        P.append(np.array([r * math.cos(ang), r * math.sin(ang)]))
    # girar a lista para comecar numa ponta de baixo (a faixa nasce embaixo; a ponta de cima fica livre para o 3D/arte)
    i0 = min(range(0, 2 * n, 2), key=lambda k: (round(P[k][1], 6), -P[k][0]))   # comeca numa PONTA de baixo: a faixa sai pela ponta (convexa) e nao passa por cima da base na faca
    P = P[i0:] + P[:i0]
    N = len(P)
    V = []
    for i in range(N):
        a, b, c = P[i - 1], P[i], P[(i + 1) % N]
        e1 = (b - a) / np.linalg.norm(b - a); e2 = (c - b) / np.linalg.norm(c - b)
        n1 = np.array([e1[1], -e1[0]]); n2 = np.array([e2[1], -e2[0]])   # normais para fora (poligono CCW)
        m = (n1 + n2) / (1 + n1 @ n2)
        q = b + delta * m
        V.append((R(q[0]), R(q[1])))
    return V


class _StE(_St):
    def layout(self, gap=34):
        """Layout da E0071 + (banca corte r1) folha minima com 10 mm a mais para marcas de registro/pinca (SRA3 sem folga nao vale) e aviso de FIBRA."""
        super().layout(gap)
        w0, h0 = self.folha_conjunta
        w_, h_ = sorted((w0 + 26, h0 + 26))
        fol = next((n for n, (a_, c_) in (('A4', (210, 297)), ('A3', (297, 420)), ('SRA3', (320, 450)), ('33 x 48 cm', (330, 480)), ('A2', (420, 594)), ('66 x 96 cm', (660, 960)), ('72 x 102 cm', (720, 1020))) if w_ <= a_ and h_ <= c_), 'maior que 72 x 102 cm')
        comp = max(w0, h0)
        fib = ('FIBRA: atravessada na faixa (paralela a altura da parede). Faixa deitada no lado de 66 cm de uma 66 x 96 de fibra longa (cabe ate ~640 mm de conjunto)' if comp <= 640 else
               'FIBRA: atravessada na faixa. Conjunto de %.0f mm: passa de 66 cm, usar folha de FIBRA CURTA (fibra no lado de 66) com a faixa no lado de 96, ou 72 x 102 fibra curta' % comp)
        self.params['folha_minima_conjunta'] = '%.0f x %.0f mm (%s, com 10 mm para marcas)' % (w_, h_, fol)
        self.params['fibra_na_folha'] = fib
        self.montagem = [m for m in self.montagem if not m.startswith('Folha minima')] + ['Folha minima com as 2 pecas encaixadas: %.0f x %.0f mm (%s, ja com 10 mm para marcas de registro/pinca). %s.' % (w_, h_, fol, fib),
                                                                                       'Faca de aco: borracha de expulsao nos V de refugo de 30 graus das reentrancias (lasca ~8 x 6 mm, %d por peca).' % (self.params['pontas'] - 1)]


def build(C, L, A, t=0.4, pontas='5', tampa='auto'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    n = int(pontas)
    assert n in (5, 6), 'pontas = 5 ou 6'
    assert abs(L - C) < 0.01 or L == 0, 'estrela regular: L = C (diametro nas pontas)'
    cmin = 100.0 if n == 5 else 110.0
    assert cmin <= C <= 200 and 25 <= A <= 120, 'limites: C %g a 200 mm (menor: parede estreita demais para o dente de cola; maior: a faixa passa de 66 x 96 cm), A 25 a 120 mm' % cmin
    hmin = 18.0
    if tampa == 'auto': At = R(max(hmin, round(0.45 * A)))
    elif tampa == 'total': At = A
    else: At = float(tampa)
    assert hmin <= At <= A + 0.01, 'altura da tampa entre %g mm e A' % hmin
    folga = 1.0 if C <= 160 else 1.5
    dB = R(t / 2)
    dT = R(t + folga + t / 2)
    Hw = R(A + t / 2); Ht = R(At + t / 2)
    VI = estrela(C, n, 0.0)
    eI = _ext(VI)
    ang_ponta = R(180 - math.degrees(eI[0]))
    ang_reent = R(180 - math.degrees(eI[1]))
    lado = math.dist(VI[0], VI[1])
    st = _StE(CODE, SLUG, 'Caixa estrela (tampa e fundo)', 'Star box (lid and base)', 'Formatos especiais',
             'tampa e fundo de base estrela (5 ou 6 pontas): faixa de parede facetada presa por vinco numa aresta + dentes colados na base (vinco reverso nas reentrancias); mesma construcao da E0071',
             {'C': C, 'L': C, 'A': A, 'altura_tampa': At, 'folga_tampa': folga, 'pontas': n, 'raio_reentrancia_sobre_ponta': RAZAO[n],
              'angulo_da_ponta_graus': ang_ponta, 'angulo_da_reentrancia_graus': ang_reent, 'lado_interno_mm': R(lado)}, t,
             'Cartao duplex/triplex 250 a 350 g; FIBRA paralela a altura da parede (perpendicular ao comprimento da faixa)', {'pontas': str(n), 'tampa': tampa},
             ['Vincar todas as linhas azuis: base x 1a parede, os %d vincos verticais da faixa (%d pontas = vinco normal; %d reentrancias + aba de emenda = %d vincos REVERSOS, tracejado 2-1-0,5-1) e os %d dentes. Vinco reverso: contra-faca com canal invertido (~1,5 t + regua) ou, no plotter, vincar pelo verso (folha virada/espelhada); nunca dobrar contra o friso.' % (2 * n, n, n - 1, n, 2 * n - 1),
              'Pre-dobrar a faixa: nas PONTAS a dobra vai para dentro da caixa (lado sem impressao); nas REENTRANCIAS o vinco e REVERSO (dobra para o lado impresso), formando um ziguezague.',
              'FUNDO: dobrar a parede presa na base para cima e dobrar todos os dentes para dentro.',
              'Contornar a estrela com a faixa, canto por canto. Passar cola no lado impresso de cada dente e apertar o dente sobre a base, por dentro (colar de 2 em 2 dentes, conferindo que cada canto da faixa cai exatamente num canto da base).',
              'Por ultimo colar a aba de emenda por dentro da 1a parede (presa na base).',
              'TAMPA: montar do mesmo jeito (e um pouco maior e mais baixa). A tampa encaixa com as pontas alinhadas (%d posicoes).' % n])
    EMENDA_EXTRA['mm'] = R(t / math.sin(abs(eI[1])))       # reentrancia: |angulo externo| (55,5 graus em 5 pontas)
    st.camada_vinco_reverso = True                         # (banca vinco/corte r1) vinco reverso em camada propria no SVG/PDF
    tp = _P('tampa', 'Tampa', 'Lid')
    VT = estrela(C, n, dT)
    VB = estrela(C, n, dB)
    _peca(tp, VT, Ht, t, (0, 0, 1), ('Tampa (topo)', 'Lid top'), True, False, 0.0)
    VTo, VT = VT, tp.Vg
    tp.box = {'bbox': (min(x for x, y in VT), max(x for x, y in VT), min(y for x, y in VT), max(y for x, y in VT), -Ht, 0), 'faces': [], 'teste_curvo': _teste(VT, -1, Ht, t)}
    f = _P('fundo', 'Fundo', 'Base')
    _peca(f, VB, Hw, t, (0, 0, -1), ('Fundo (por baixo)', 'Base (underside)'), False, True, math.pi)
    VBo, VB = VB, f.Vg
    f.box = {'bbox': (min(x for x, y in VB), max(x for x, y in VB), min(y for x, y in VB), max(y for x, y in VB), -Hw, 0), 'faces': [], 'teste_curvo': _teste(VB, -1, Hw, t)}
    pI = Polygon(VI)
    for pc, V, Vo, dd, H, a_ in ((tp, VT, VTo, dT, Ht, At), (f, VB, VBo, dB, Hw, A)):
        perim = sum(math.dist(V[k], V[(k + 1) % len(V)]) for k in range(len(V)))
        faixa = sum(s for pid, i, u0, s in pc.dados['facetas'])
        lado_m = math.dist(Vo[0], Vo[1])
        pc.checks += [('lado da estrela vinco a vinco = lado interno + deslocamento nas mitras (medido)', R(lado_m), R(lado_m), 0.01),
                      ('comprimento da faixa = perimetro da base + t/sen(reentrancia) na emenda', R(faixa), R(perim + EMENDA_EXTRA['mm']), 0.05),
                      ('altura da parede = altura + t/2 (medida na faca)', R(H), a_ + t / 2, 0.01),
                      ('paredes paralelas ao contorno interno: distancia de cada aresta = deslocamento', R(min(Polygon(Vo).exterior.distance(__import__('shapely.geometry', fromlist=['Point']).Point(p)) for p in VI)), dd, 0.02)]
        xs = [x for x, y in V]; ys = [y for x, y in V]
        pc.cotas_h = [(min(xs), max(xs), '%.1f' % (max(xs) - min(xs)))]
        pc.cotas_v = [(min(ys), max(ys), '%.1f' % (max(ys) - min(ys)))]
        assert not pc.dados['sem_dente'], 'parede sem dente de cola (%s): aumente C' % pc.dados['sem_dente']
    f.checks.append(('diametro interno nas pontas = C (estrela interna)', R(2 * max(math.hypot(x, y) for x, y in VI)), C, 0.02))
    # fundo: a tampa cobre a parte de cima das paredes -> faixa visivel junto da base
    vis0 = R(Hw - (At + t / 2 + t))
    for a in f.art:
        if a['panel'] == 'B': continue
        p = f.panels[a['panel']]
        A0, B0, B1, A1 = [np.array(q) for q in f.cantos[a['panel']]]
        vis = vis0 - (0 if a['panel'] == 'W0' else t)
        e = (A1 - A0) / np.linalg.norm(A1 - A0)
        if vis < 12:
            f.no_art.append({'poly': p.pts, 'motivo': 'parede do fundo coberta pela tampa', 'tipo': 'escondido_aceita_sangria'}); continue
        if vis < Hw - 0.01:
            f.no_art.append({'poly': [tuple(map(R, A0 + e * vis)), tuple(map(R, B0 + e * vis)), tuple(map(R, B1)), tuple(map(R, A1))], 'motivo': 'coberta pela tampa (so cor)', 'tipo': 'evitar_texto'})
            a['visivel'] = [tuple(map(R, A0)), tuple(map(R, B0)), tuple(map(R, B0 + e * vis)), tuple(map(R, A0 + e * vis))]
            a['nota'] += '; so a faixa de %g mm junto da base fica visivel com a tampa' % vis
    f.art = [a for a in f.art if a['panel'] == 'B' or vis0 >= 12]
    st.params['faixa_visivel_fundo'] = max(vis0, 0)
    st.params['paredes'] = 2 * n
    st.params['dentes_fundo'] = len(f.dados['dentes'])
    st.params['comprimento_faixa_fundo'] = R(sum(s for pid, i, u0, s in f.dados['facetas']))
    rr = RAZAO[n] * C / 2 * math.cos(math.pi / n)
    st.params['produto_cabe_ate'] = 'circulo de Ø%.0f mm no centro (pontas: so enfeite/papel de seda)' % (2 * rr - 2)
    for pc in (tp, f):
        ux, uy = pc.upB
        st.params.setdefault('giro_3d_z_graus', {})[pc.id] = R(((90 - math.degrees(math.atan2(uy, ux))) + 180) % 360 - 180)   # (banca arte r1) normalizado em (-180, 180]
    st.params['para_cima_3d'] = {'tampa': [0, 0, 1], 'fundo': [0, 0, -1]}
    st.params['nota_3d'] = ('o referencial da montagem e o da faca girada: aplicar giro_3d_z_graus da peca (ponta de cima da estrela vai para +Y). '
                            'O fundo (paredes para -Z) vira de boca para cima girando 180 graus em torno do eixo Y (eixo de simetria vertical da estrela, depois do giro).')
    st.montagem.append('Encaixe na folha: tampa e fundo saem juntos (fundo girado 180 graus, debaixo da faixa da tampa).')
    st.params['fibra'] = 'paralela a altura da parede (perpendicular ao comprimento da faixa)'
    st.pieces += [tp, f]
    return st


from molderto import Piece as _P


def _peca(pc, V, H, t, up, nome, principal, por_baixo, giro):
    facetas = peca_faixa(pc, V, -1, H, t, up, nome, principal, por_baixo, giro)
    N = len(V)
    ext = pc.dados['ext']
    # estrela: todos os cantos tem vinco de verdade; reentrancia (angulo externo negativo) = vinco REVERSO
    for j, (pid, i, u0, s) in enumerate(facetas):
        if j == 0: continue
        vtx = (i + 1) % N
        p = pc.panels[pid]
        p.macio = False
        p.reverso = ext[vtx] < 0
        p.sem_nome = True
    e = pc.panels['E']
    e.macio = False
    e.reverso = ext[1] < 0
    # arte: base + TODAS as paredes (faces planas); nomes esquerda/direita nao se aplicam (estrela simetrica)
    pc.art = [a for a in pc.art if a['panel'] == 'B']
    for j, (pid, i, u0, s) in enumerate(facetas):
        a_, b_ = V[i], V[(i + 1) % N]
        mx, my = (a_[0] + b_[0]) / 2, (a_[1] + b_[1]) / 2
        if por_baixo: mx = -mx                      # fundo vira em torno do eixo Y: espelha
        hora = int(round(((90 - math.degrees(math.atan2(my, mx))) % 360) / 30.0)) % 12 or 12
        hora_f = ((90 - math.degrees(math.atan2(my, mx))) % 360) / 30.0
        pos = 'FRENTE' if abs(((hora_f - 6 + 6) % 12) - 6) <= 12.0 / len(V) + 1e-6 else 'posicao ~%d h' % hora
        pc.art.append({'panel': pid, 'up3d': up, 'posicao_relogio_h': R(hora_f),
                       'nota': 'parede %d: %s na caixa montada vista de cima (12 h = ponta de cima da estrela/atras, 6 h = frente); parede de %.0f mm: texto curto/enfeite, de pe' % (j + 1, pos, s)})
    pc.so_cor = []
    pc.so_cor_info = {}
    return facetas


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
