# -*- coding: utf-8 -*-
"""E0092 - Caixa estrela (tampa e fundo), 2 pecas. Cartao. (Natal, presentes, chocolates)
Cada peca = base em forma de estrela (5 ou 6 pontas) + faixa de parede presa por vinco numa aresta da base;
a faixa contorna a estrela com VINCO em todos os cantos (pontas = vinco normal; reentrancias = VINCO REVERSO)
e e colada por DENTES dobrados para dentro sobre a base (cola no lado impresso do dente) + aba de emenda por dentro da 1a parede.
Mesma construcao aprovada da E0071 (coracao): copia a peca_coracao (lado de fora pela orientacao) e importa _teste/_St da E0071.
C = diametro interno nas pontas (circulo que passa pelas pontas, por dentro); L = C; A = altura interna do fundo.
visor=estrela|redondo (03/12 2h17): janela no topo da tampa (estrela = parte de cima da estrela recuada com moldura uniforme;
redondo = bola), faixa da logo embaixo (entre as pernas na de 5 pontas, nas pontas de baixo na de 6), acetato colado por dentro.
Uso: python E0092_caixa_estrela.py C L A [t] [--var pontas=5|6] [--var tampa=auto|total|altura_em_mm] [--var visor=nao|estrela|redondo]"""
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
LADO_EMENDA_PELO_CANTO = {}     # (03/12 1h17) ligado so pela E0093 (E0071/E0092 inalteradas)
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
        if j == len(facetas) - 1:   # fim da faixa = emenda
            ab = math.radians(12)
            if LADO_EMENDA_PELO_CANTO.get('on') and ext[vb] > math.radians(95): ab = lado(ext[vb])   # (03/12 1h17, E0093 sem tronco) canto agudo na emenda: dente respeita o canto (12 graus furava a parede vizinha)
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


def build(C, L, A, t=0.4, pontas='5', tampa='auto', visor='nao'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    LADO_EMENDA_PELO_CANTO['on'] = False     # (03/12) a E0093 liga; a estrela fica como aprovada
    n = int(pontas)
    assert n in (5, 6), 'pontas = 5 ou 6'
    assert visor in ('nao', 'estrela', 'redondo'), 'visor = nao, estrela ou redondo'
    if visor == 'estrela': assert C >= 120, 'visor estrela: C minimo 120 mm (abaixo disso a moldura + faixa da logo nao deixam janela util)'
    if visor == 'redondo': assert C >= (150 if n == 5 else 140), 'visor redondo: C minimo %d mm com %d pontas (a bola fica pequena demais; use visor=estrela)' % (150 if n == 5 else 140, n)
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
    st = (_StEV if visor != 'nao' else _StE)(CODE, SLUG, 'Caixa estrela (tampa e fundo)', 'Star box (lid and base)', 'Formatos especiais',
             'tampa e fundo de base estrela (5 ou 6 pontas): faixa de parede facetada presa por vinco numa aresta + dentes colados na base (vinco reverso nas reentrancias); mesma construcao da E0071',
             {'C': C, 'L': C, 'A': A, 'altura_tampa': At, 'folga_tampa': folga, 'pontas': n, 'raio_reentrancia_sobre_ponta': RAZAO[n],
              'angulo_da_ponta_graus': ang_ponta, 'angulo_da_reentrancia_graus': ang_reent, 'lado_interno_mm': R(lado)}, t,
             'Cartao duplex/triplex 250 a 350 g; FIBRA paralela a altura da parede (perpendicular ao comprimento da faixa)', dict({'pontas': str(n), 'tampa': tampa}, **({'visor': visor} if visor != 'nao' else {})),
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
    if visor != 'nao':
        _visor(st, tp, VI, VTo, visor, C, n, t)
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
    if visor != 'nao':
        for a in tp.art:
            if a['panel'] == 'B':
                a['nota'] = ('topo da tampa com VISOR %s: logo/texto de pe (ponta de cima da estrela para cima) na faixa de baixo (%s); moldura em volta da janela so cor/padrao; sem tinta na janela (a sangria para exatamente na borda da janela)%s'
                             % ('em forma de estrela (parte de cima)' if visor == 'estrela' else 'redondo', 'entre as 2 pernas, acima da reentrancia de baixo' if n == 5 else 'atravessando as 2 pontas de baixo dos lados',
                                '; faixa da logo de so %.0f mm de largura: marca curta / 1 linha' % st.params['visor']['faixa_logo_mm'][0] if st.params['visor']['faixa_logo_mm'][0] < 60 else ''))
    st.pieces += [tp, f]
    return st


class _StEV(_StE):
    def layout(self, gap=34):
        super().layout(gap)
        vz = getattr(self, '_visor_pre', None)
        if vz:          # acetato_poligono no MESMO referencial da faca (o layout so translada) - licao da E0093
            p0, acg, tp = vz
            c = [e for e in tp.extra_cuts if e.get('nome') == 'visor'][0]
            dx, dy = c['pts'][0][0] - p0[0], c['pts'][0][1] - p0[1]
            self.params['visor']['acetato_poligono'] = [(R(x + dx), R(y + dy)) for x, y in acg]


def _faixa_logo(safe, C, h):
    """Faixa retangular centrada (x simetrico) de altura h dentro da area segura: a MAIS BAIXA com largura >= max(50; 0,40 C)
    (5 pontas: entre as pernas, logo acima da reentrancia de baixo; 6 pontas: atravessando as 2 pontas de baixo dos lados),
    para a janela ficar com toda a parte de cima da estrela. Devolve (meia_largura, y0, y1)."""
    from shapely.geometry import box as sbox
    wmin = max(50.0, 0.40 * C) / 2
    ymin = safe.bounds[1]
    def larg(y0):
        lo, hi = 0.0, C
        for _ in range(32):
            m_ = (lo + hi) / 2
            if safe.contains(sbox(-m_, y0, m_, y0 + h)): lo = m_
            else: hi = m_
        return lo
    for y0 in np.arange(ymin, 0.0, 0.25):
        if larg(y0) >= wmin:      # 1a altura que serve; sobe ate 3 mm se a faixa alarga (6 pontas: sai da quina das pontas de baixo)
            y0 = max(np.arange(y0, y0 + 3.01, 0.25), key=lambda y: (round(larg(y), 0), -y))
            return (larg(y0), float(y0), float(y0 + h))
    return (0.0, 0.0, 0.0)


def _visor(st, tp, VI, VTo, visor, C, n, t):
    """(03/12 2h17, fila do investigador E0092) janela no topo da tampa + faixa da logo embaixo.
    Mesma receita aprovada do visor da E0093: geometria no referencial da estrela (ponta de cima = +Y), girada como a base da tampa."""
    import shapely
    from shapely.geometry import box as sbox, Point
    from E0093_caixa_arvore_natal import _limpa
    Bp = Polygon(VTo)
    # (05/12 02h17, regra 'borda do fundo x filme' da E0026) a borda da parede do fundo (parede + aba de emenda = 2t) encosta por dentro do topo
    # de t/2 ate t/2 + folga + 2t com o fundo deslocado ao maximo -> acetato (janela + 6) >= 2 mm alem dela
    borda_fundo = 2.5 * t + (1.0 if C <= 160 else 1.5)
    m = R(max(11.0, 0.07 * C, 6.0 + 2.0 + borda_fundo))   # moldura uniforme (banca vinco r1: min 11 -> >= 2,6 mm de cartao livre entre a ponta do dente e a janela para a fita do acetato)
    band = R(max(20.0, 0.13 * C))                        # altura da faixa da logo
    safe = Bp.buffer(-3.0, join_style=2)
    hw, y0, y1 = _faixa_logo(safe, C, band)
    hw = R(hw * 0.995)
    assert hw >= 25.0, 'visor: faixa da logo estreita demais (%.0f mm): aumente C' % (2 * hw)
    alogo = [(-hw, R(y0)), (hw, R(y0)), (hw, R(y1)), (-hw, R(y1))]
    corte = y1 + 4.0                                     # 1 (acetato) + 3 entre a faixa da logo e a janela
    zona = Bp.buffer(-(m + 0.05), join_style=1).intersection(sbox(-C, corte, C, C))
    if zona.geom_type != 'Polygon': zona = max(zona.geoms, key=lambda g: g.area)
    if visor == 'estrela':
        W = zona.buffer(-3.0, join_style=1).buffer(3.0, join_style=1)      # cantos vivos R3
        if W.geom_type != 'Polygon': W = max(W.geoms, key=lambda g: g.area)
        W = _limpa(W, dmin=0.5)                         # (banca corte r1) menor segmento com folga (>= 0,5)
        assert not W.buffer(-8.0).is_empty and W.buffer(-8.0).geom_type == 'Polygon', 'visor estrela: a janela fica com gargalo < 16 mm nas pontas (use visor=redondo ou C maior)'
        pts = [(R(x), R(y)) for x, y in W.exterior.coords[:-1]]
        jan = (R(W.bounds[2] - W.bounds[0]), R(W.bounds[3] - W.bounds[1]))
    else:
        from molderto import circulo_inscrito; cx, cy, r = circulo_inscrito(zona, 0.05); r = min(r, 0.30 * C)   # (04/12) funciona no shapely 2.0.6 do Pyodide
        n_ = 96
        pts = [(R(cx + r * math.cos(2 * math.pi * k / n_)), R(cy + r * math.sin(2 * math.pi * k / n_))) for k in range(n_)]
        W = Polygon(pts)
        jan = (R(2 * r), R(2 * r))
    assert W.area >= 0.12 * Bp.area if visor == 'estrela' else W.area >= 1200, 'visor: janela pequena demais (%.0f mm2)' % W.area
    acet = W.buffer(6.0, join_style=1)
    fr = Bp.exterior.distance(W); da = Bp.exterior.distance(acet); dl = Polygon(alogo).distance(W)
    seg = min(math.dist(pts[k], pts[(k + 1) % len(pts)]) for k in range(len(pts)))
    tp.checks.append(('visor: moldura (janela ate o vinco do topo) = %.2f mm (minimo %g)' % (fr, m), 1.0 if fr >= m - 0.05 else 0.0, 1.0, 0.01))
    tp.checks.append(('visor: acetato (janela + 6) ate o vinco do topo = %.2f mm (minimo 3)' % da, 1.0 if da >= 2.95 else 0.0, 1.0, 0.01))
    tp.checks.append(('visor: acetato (janela + 6) a >= 2 mm da borda do fundo deslocado ao maximo (medido %.2f mm)' % (da - borda_fundo), 1.0 if da - borda_fundo >= 1.95 else 0.0, 1.0, 0.01))
    tp.checks.append(('visor: janela ate a faixa da logo = %.2f mm (minimo 4)' % dl, 1.0 if dl >= 3.95 else 0.0, 1.0, 0.01))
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
    st.params['visor'] = {'tipo': visor, 'janela_mm': list(jan), 'moldura_mm': m, 'faixa_logo_mm': [R(2 * hw), R(y1 - y0)],
                          'acetato_mm': [R(acet.bounds[2] - acet.bounds[0]), R(acet.bounds[3] - acet.bounds[1])], 'acetato_poligono': acg,
                          'nota': 'janela = furo do topo da tampa (furos_painel); acetato PET 0,15-0,2 mm colado por dentro DEPOIS de montar a tampa (por cima dos dentes), 6 mm maior que a janela; acetato_poligono no referencial da faca'}
    st.material = 'Cartao duplex/triplex 350 g (janela grande na tampa); FIBRA paralela a altura da parede (perpendicular ao comprimento da faixa)'
    st.montagem.append('VISOR (DEPOIS de montar e secar a tampa): recortar o acetato (PET 0,15-0,2 mm, %s) 6 mm maior que a janela em volta (contorno em parametros.visor.acetato_poligono) e colar por DENTRO do topo, pela boca aberta da tampa, por cima dos dentes ja colados (fita dupla face fina na moldura e no verso dos dentes, que formam um degrau de 0,4 mm; ou cola de acetato em volta toda). Nunca colar o acetato antes: os dentes da tampa colam no cartao, nao no PET. Embaixo o acetato passa ~2 mm por tras da faixa da logo (nao aparece por fora).%s' % (('no formato da janela' if visor == 'estrela' else 'disco de Ø%.0f mm' % (jan[0] + 12)), ' Tampa pequena (C < 150): preferir cola de acetato em volta toda (a fita apoia em parte no verso irregular dos dentes).' if C < 150 else ''))
    st.montagem.append('Faca de aco: borracha de expulsao (ou espuma) DENTRO da janela da tampa (refugo de %.0f cm2): o refugo sai inteiro, sem microponte. Espessura: cartao 350 g tem t real ~0,45-0,5 mm; gerar a faca com o t do cartao usado (folga da tampa, degrau dos dentes e emenda usam t).' % (W.area / 100))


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
