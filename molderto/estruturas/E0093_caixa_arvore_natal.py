# -*- coding: utf-8 -*-
"""E0093 - Caixa arvore de Natal (tampa e fundo), 2 pecas. Cartao. (Natal: chocolates, biscoitos, lembrancinhas)
Cada peca = base em forma de pinheiro (2 ou 3 andares, com ou sem tronco) + faixa de parede presa por vinco na aresta de baixo
(base do tronco, ou base do 1o andar sem tronco); a faixa contorna a arvore com vinco em todos os cantos
(cantos convexos = vinco normal; reentrancias entre andares e junto do tronco = VINCO REVERSO) e e colada por DENTES
dobrados para dentro sobre a base + aba de emenda por dentro da 1a parede.
Mesma construcao aprovada da E0071 (coracao) / E0092 (estrela): usa _peca/_teste da E0092.
C = largura interna do andar de baixo; L = altura interna total (ponta ate o pe do tronco); A = altura interna do fundo.
visor=arvore|redondo (03/12 1h17): janela no topo da tampa (arvore = contorno da arvore recuado, moldura uniforme; redondo = bola);
faixa da logo no 1o andar (junto do pe/tronco), acetato colado por dentro.
Uso: python E0093_caixa_arvore_natal.py C L A [t] [--var andares=2|3] [--var tronco=sim|nao] [--var tampa=auto|total|altura_em_mm] [--var visor=nao|arvore|redondo]"""
import math
import numpy as np
from shapely.geometry import Polygon, Point, box as sbox
import shapely
from molderto import R, cli, Piece as _P
import E0092_caixa_estrela as E92
from E0092_caixa_estrela import _peca, _teste, _StE
from E0071_caixa_coracao import _ext

CODE, SLUG = 'E0093', 'caixa_arvore_natal'
SIZES = [(140, 175, 35), (160, 200, 40), (180, 225, 50)]
OVER_MIN = 27.0          # degrau (beiral) minimo de cada andar: o dente de cola precisa de ~19 mm de parede entre canto agudo e reentrancia


def arvore(C, L, n, tronco):
    """Vertices INTERNOS (CCW) do pinheiro, x simetrico, y = 0 no pe. V[0] -> V[1] = aresta de baixo (pe do tronco ou do 1o andar)."""
    ht = R(max(18.0, 0.11 * L)) if tronco else 0.0
    wt = R(max(26.0, 0.22 * C)) if tronco else 0.0
    k = 0.18 if n == 3 else 0.28                    # cada andar e k x C/2 mais estreito que o de baixo
    w = [C / 2 * (1 - k * i) for i in range(n)]
    # reentrancia de cada andar: largura r_i = w_{i+1} - degrau; degrau >= OVER_MIN (e ~0,42 w_{i+1} nos grandes)
    deg = [max(OVER_MIN, 0.40 * w[i + 1]) for i in range(n - 1)]
    r = [w[i + 1] - deg[i] for i in range(n - 1)]
    assert min(r) >= 15.0, 'arvore estreita demais: a reentrancia entre andares fica com menos de 30 mm (aumente C ou use 2 andares)'
    D = sum(w[i] - r[i] for i in range(n - 1)) + w[-1]
    tb = (L - ht) / D                               # tangente da inclinacao dos galhos (todos os andares iguais)
    beta = math.degrees(math.atan(tb))
    ys = [ht]
    for i in range(n - 1):
        ys.append(ys[-1] + (w[i] - r[i]) * tb)
    # contorno CCW: lado direito subindo, ponta, lado esquerdo descendo
    right = []
    if tronco:
        right += [(wt / 2, 0.0), (wt / 2, ht)]
    for i in range(n):
        right.append((w[i], ys[i]))
        if i < n - 1: right.append((r[i], ys[i + 1]))
    tip = (0.0, L)
    left = [(-x, y) for x, y in reversed(right)]
    if tronco:
        V = [(-wt / 2, 0.0)] + right + [tip] + left[:-1]          # V0 = pe esquerdo do tronco, V1 = pe direito
    else:
        V = [(-w[0], 0.0)] + right + [tip] + left[:-1]            # V0 = canto esquerdo de baixo, V1 = canto direito
    yc = L / 2.0
    V = [(R(x), R(y - yc)) for x, y in V]
    info = {'ht': ht, 'wt': wt, 'w': [R(2 * a) for a in w], 'reentrancias': [R(2 * a) for a in r], 'degrau': [R(a) for a in deg],
            'inclinacao_galho_graus': R(beta), 'y_andares': [R(y) for y in ys], 'yc': yc}
    return V, info


def desloca(V, delta):
    """Paredes paralelas ao contorno interno, a 'delta' para fora (cantos em mitra), como na estrela."""
    P = [np.array(p, float) for p in V]
    N = len(P); out = []
    for i in range(N):
        a, b, c = P[i - 1], P[i], P[(i + 1) % N]
        e1 = (b - a) / np.linalg.norm(b - a); e2 = (c - b) / np.linalg.norm(c - b)
        n1 = np.array([e1[1], -e1[0]]); n2 = np.array([e2[1], -e2[0]])
        m = (n1 + n2) / (1 + n1 @ n2)
        q = b + delta * m
        out.append((R(q[0]), R(q[1])))
    return out


class _StA(_StE):
    def layout(self, gap=34):
        self.params['pontas'] = 1 + self.params['reentrancias_por_peca']     # (msg da borracha de expulsao da E0092: n - 1 lascas)
        super().layout(gap)
        self.params.pop('pontas', None)
        self.montagem = [m.replace('reentrancias', 'reentrancias (entre andares e junto do tronco)') if m.startswith('Faca de aco') else m for m in self.montagem]
        vz = getattr(self, '_visor_pre', None)
        if vz:          # (banca vinco r1) acetato_poligono no MESMO referencial da faca (layout so translada)
            p0, acg, tp = vz
            c = [e for e in tp.extra_cuts if e.get('nome') == 'visor'][0]
            dx, dy = c['pts'][0][0] - p0[0], c['pts'][0][1] - p0[1]
            self.params['visor']['acetato_poligono'] = [(R(x + dx), R(y + dy)) for x, y in acg]


def build(C, L, A, t=0.4, andares='3', tronco='sim', tampa='auto', visor='nao'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    n = int(andares)
    assert n in (2, 3), 'andares = 2 ou 3'
    assert tronco in ('sim', 'nao')
    assert visor in ('nao', 'arvore', 'redondo'), 'visor = nao, arvore ou redondo'
    tr = tronco == 'sim'
    cmin = 140.0 if n == 3 else 120.0
    assert cmin <= C <= 185 and 25 <= A <= 120, 'limites: C %g a 185 mm (menor: o degrau de cada andar fica curto para o dente de cola; maior: a faixa passa de 87 cm e o conjunto nao cabe em 72 x 102 cm), A 25 a 120 mm' % cmin
    assert 1.0 * C <= L <= 1.6 * C, 'proporcao da arvore: L entre 1,0 C e 1,6 C'
    hmin = 18.0
    if tampa == 'auto': At = R(max(hmin, round(0.45 * A)))
    elif tampa == 'total': At = A
    else: At = float(tampa)
    assert hmin <= At <= A + 0.01, 'altura da tampa entre %g mm e A' % hmin
    VI, info = arvore(C, L, n, tr)
    beta = info['inclinacao_galho_graus']
    assert 45.0 <= beta <= 70.0, 'galhos com inclinacao %.0f graus (aceito 45 a 70): ajuste L (mais alta) ou C' % beta
    folga = 1.0                                     # (banca vinco r1) folga fixa 1,0 (1,5 soltava a tampa nos cantos agudos dos galhos)
    dB = R(t / 2)
    dT = R(t + folga + t / 2)
    Hw = R(A + t / 2); Ht = R(At + t / 2)
    eI = _ext(VI)
    nre = sum(1 for e in eI if e < 0)
    ang_ponta = R(180 - 2 * beta)
    st = _StA(CODE, SLUG, 'Caixa árvore de Natal (tampa e fundo)', 'Christmas tree box (lid and base)', 'Formatos especiais',
              'tampa e fundo de base pinheiro (2 ou 3 andares, com ou sem tronco): faixa de parede facetada presa por vinco na aresta de baixo + dentes colados na base, vinco reverso nas reentrancias (construcao da E0071/E0092)',
              {'C': C, 'L': L, 'A': A, 'altura_tampa': At, 'folga_tampa': folga, 'andares': n, 'tronco': tronco,
               'inclinacao_galho_graus': beta, 'angulo_da_ponta_graus': ang_ponta, 'angulo_canto_do_galho_graus': R(beta),
               'larguras_andares_mm': info['w'], 'larguras_reentrancias_mm': info['reentrancias'], 'degrau_mm': info['degrau'],
               'tronco_mm': [info['wt'], info['ht']] if tr else None, 'reentrancias_por_peca': nre}, t,
              'Cartao duplex/triplex 250 a 350 g; FIBRA paralela a altura da parede (perpendicular ao comprimento da faixa)',
              dict({'andares': str(n), 'tronco': tronco, 'tampa': tampa}, **({'visor': visor} if visor != 'nao' else {})),
              ['Vincar todas as linhas azuis: base x 1a parede, os vincos verticais da faixa (%d cantos convexos = vinco normal; %d reentrancias = VINCO REVERSO, tracejado 2-1-0,5-1) e os dentes. Vinco reverso: contra-faca com canal invertido (~1,5 t + regua) ou, no plotter, vincar pelo verso (folha virada/espelhada); nunca dobrar contra o friso.' % (len(VI) - nre, nre),
               'Pre-dobrar a faixa: nos cantos CONVEXOS (ponta, pontas dos galhos, pe do tronco) a dobra vai para dentro da caixa (lado sem impressao); nas REENTRANCIAS (entre andares e junto do tronco) o vinco e REVERSO (dobra para o lado impresso).',
               'FUNDO: dobrar a parede presa na base para cima e dobrar todos os dentes para dentro.',
               'Contornar a arvore com a faixa, canto por canto. Passar cola no lado impresso de cada dente e apertar o dente sobre a base, por dentro (colar de 2 em 2 dentes, conferindo que cada canto da faixa cai exatamente num canto da base). Nos cantos agudos dos galhos (%.0f graus) apertar bem a dobra antes de colar.' % beta,
               'Por ultimo colar a aba de emenda por dentro da 1a parede (presa na base).',
               'TAMPA: montar do mesmo jeito (um pouco maior e mais baixa). A tampa so encaixa numa posicao (ponta com ponta).'])
    E92.EMENDA_EXTRA['mm'] = R(t / math.sin(abs(eI[1]))) if eI[1] < 0 else 0.0     # V1 e convexo (pe do tronco / canto do galho): emenda como na E0071
    st.camada_vinco_reverso = True
    E92.LADO_EMENDA_PELO_CANTO['on'] = True
    tp = _P('tampa', 'Tampa', 'Lid')
    VT = desloca(VI, dT); VB = desloca(VI, dB)
    _peca(tp, VT, Ht, t, (0, 0, 1), ('Tampa (topo)', 'Lid top'), True, False, 0.0)
    VTo, VT = VT, tp.Vg
    tp.box = {'bbox': (min(x for x, y in VT), max(x for x, y in VT), min(y for x, y in VT), max(y for x, y in VT), -Ht, 0), 'faces': [], 'teste_curvo': _teste(VT, -1, Ht, t)}
    if visor != 'nao':
        _visor(st, tp, VI, VTo, info, visor, C, L, t)
    f = _P('fundo', 'Fundo', 'Base')
    _peca(f, VB, Hw, t, (0, 0, -1), ('Fundo (por baixo)', 'Base (underside)'), False, True, math.pi)
    VBo, VB = VB, f.Vg
    f.box = {'bbox': (min(x for x, y in VB), max(x for x, y in VB), min(y for x, y in VB), max(y for x, y in VB), -Hw, 0), 'faces': [], 'teste_curvo': _teste(VB, -1, Hw, t)}
    for pc, V, Vo, dd, H, a_ in ((tp, VT, VTo, dT, Ht, At), (f, VB, VBo, dB, Hw, A)):
        perim = sum(math.dist(V[k], V[(k + 1) % len(V)]) for k in range(len(V)))
        faixa = sum(s for pid, i, u0, s in pc.dados['facetas'])
        pc.checks += [('comprimento da faixa = perimetro da base (+ t/sen na emenda se reentrancia)', R(faixa), R(perim + E92.EMENDA_EXTRA['mm']), 0.05),
                      ('altura da parede = altura + t/2 (medida na faca)', R(H), a_ + t / 2, 0.01),
                      ('paredes paralelas ao contorno interno: distancia de cada aresta = deslocamento', R(min(Polygon(Vo).exterior.distance(Point(p)) for p in VI)), dd, 0.02)]
        xs = [x for x, y in V]; ys = [y for x, y in V]
        pc.cotas_h = [(min(xs), max(xs), '%.1f' % (max(xs) - min(xs)))]
        pc.cotas_v = [(min(ys), max(ys), '%.1f' % (max(ys) - min(ys)))]
        assert not pc.dados['sem_dente'], 'parede sem dente de cola (%s): aumente C' % pc.dados['sem_dente']
    fx = sum(s for pid, i, u0, s in f.dados['facetas'])
    assert fx <= 875.0, 'faixa de %.0f mm: passa de 87,5 cm (conjunto nao cabe em 72 x 102 cm); diminua C ou L' % fx
    xsI = [x for x, y in VI]; ysI = [y for x, y in VI]
    f.checks.append(('largura interna do andar de baixo = C', R(max(xsI) - min(xsI)), C, 0.02))
    f.checks.append(('altura interna da arvore = L', R(max(ysI) - min(ysI)), L, 0.02))
    # fundo: faixa visivel junto da base (a tampa cobre o resto)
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
    # notas de arte: na arvore a parede de baixo (pe) e a FRENTE natural? nao: caixa deitada, topo da tampa = arvore desenhada
    for pc in (tp, f):
        for a in pc.art:
            if a['panel'] == 'B':
                a['nota'] = ('topo da tampa = desenho da arvore (logo/texto de pe com a PONTA para cima)' if pc is tp else
                             'face de BAIXO do fundo; para cima = ponta da arvore (dados, selo, @)')
    for pc in (tp, f):        # (banca arte r1) notas herdadas da estrela -> arvore
        for a in pc.art:
            if 'nota' in a:
                a['nota'] = a['nota'].replace('12 h = ponta de cima da estrela/atras, 6 h = frente', '12 h = ponta da arvore (atras), 6 h = pe/tronco (frente)').replace('ponta de cima da estrela', 'ponta da arvore').replace('estrela', 'arvore')
        t0 = pc.box['teste_curvo']
        def tc(pc_, tol, polys, r, fails, _t0=t0):
            _t0(pc_, tol, polys, r, fails)
            _revisa_dentes(pc_, fails, r)
            r['5_metodo'] = 'faixa facetada contorna a arvore (1 faceta por lado, vinco em todo canto, reverso nas reentrancias), dentes no plano da base, emenda por dentro da 1a parede'
            fails[:] = [x.replace('estrela', 'arvore') for x in fails]
        pc.box['teste_curvo'] = tc
    st.params['faixa_visivel_fundo'] = max(vis0, 0)
    st.params['paredes'] = len(VI)
    st.params['dentes_fundo'] = len(f.dados['dentes'])
    st.params['comprimento_faixa_fundo'] = R(sum(s for pid, i, u0, s in f.dados['facetas']))
    # produto: maior retangulo simples no andar de baixo + circulo central
    pI = Polygon(VI)
    rmax = 0.0
    for y in np.linspace(min(ysI), max(ysI), 200):
        d = pI.exterior.distance(Point(0, y)) if pI.contains(Point(0, y)) else 0
        rmax = max(rmax, d)
    st.params['produto_cabe_ate'] = 'circulo de Ø%.0f mm no andar de baixo; bombons/biscoitos soltos ocupam tambem os galhos' % (2 * rmax - 2)
    for pc in (tp, f):
        ux, uy = pc.upB
        st.params.setdefault('giro_3d_z_graus', {})[pc.id] = R(((90 - math.degrees(math.atan2(uy, ux))) + 180) % 360 - 180)
    st.params['para_cima_3d'] = {'tampa': [0, 0, 1], 'fundo': [0, 0, -1]}
    st.params['nota_3d'] = ('o referencial da montagem e o da faca girada: aplicar giro_3d_z_graus da peca (ponta da arvore vai para +Y). '
                            'O fundo (paredes para -Z) vira de boca para cima girando 180 graus em torno do eixo Y (eixo de simetria da arvore, depois do giro). '
                            'Caixa DEITADA na mesa (a arvore e vista de cima); 12 h = ponta, 6 h = pe.')
    st.montagem.append('Encaixe na folha: tampa e fundo saem juntos (fundo girado 180 graus, debaixo da faixa da tampa).')
    st.params['fibra'] = 'paralela a altura da parede (perpendicular ao comprimento da faixa)'
    if visor != 'nao':
        for a in tp.art:
            if a['panel'] == 'B':
                a['nota'] = ('topo da tampa com VISOR em forma de arvore: logo/texto de pe (PONTA para cima) na faixa do 1o andar, junto do pe; moldura em volta da janela so cor/padrao; sem tinta na janela (a cor pode passar ate 1 mm para dentro do refugo, evita fio branco)' if visor == 'arvore' else
                             'topo da tampa com VISOR redondo (bola): logo/texto de pe (PONTA para cima) na faixa do 1o andar, junto do pe; resto do topo: enfeites/cor; sem tinta na janela (a cor pode passar ate 1 mm para dentro do refugo, evita fio branco)')
    tp._t = f._t = t
    st.pieces += [tp, f]
    return st


def _revisa_dentes(pc, fails, r=None):
    """(03/12 1h17) falso positivo do teste herdado (E0071): 'sai da base' compara o dente com a base recuada t/2; nos dentes
    curtos dos degraus (h 7 mm, ~100 mm2) a faixa de t/2 junto da raiz passa de 5%% quando t >= 0,42 (cartao 350 g).
    Refaz a conta: o dente nao pode ter area fora da base REAL e a area fora da base recuada tem que caber na faixa t/2 da raiz.
    Os outros itens de 'cola/dentes' (cola fora da base, emenda, fora do plano) ficam como estao."""
    import ast
    if not any('sai da base' in x for x in fails): return
    f3 = pc.fold3d(); t = pc._t
    Bp = Polygon(pc.panels['B'].pts)
    ruins = set()
    for did, pid, i, h in pc.dados['dentes']:
        pg = Polygon(f3[did][1][:, :2]).buffer(0)
        raiz = math.dist(*[tuple(q) for q in pc.panels[did].axis])
        fora_real = pg.difference(Bp).area
        fora_rec = pg.difference(Bp.buffer(-t / 2)).area
        if fora_real > 0.05 or fora_rec > (t / 2 + 0.05) * raiz * 1.15: ruins.add(did)
    novo = []
    for x in fails:
        if x.startswith('cola/dentes: ') and 'sai da base' in x:
            itens = [it for it in ast.literal_eval(x[len('cola/dentes: '):]) if not (it[1] == 'sai da base' and it[0] not in ruins)]
            if itens: novo.append('cola/dentes: %s' % itens)
        else:
            novo.append(x)
    fails[:] = novo
    if r is not None and not any(x.startswith('cola/dentes: ') for x in novo):
        r['5_cola_encosta_no_alvo'] = True


def _limpa(g, tol=0.02, dmin=0.3):
    """(banca corte r1) simplifica (0,02 mm) e tira vertices a menos de dmin do anterior (arcos do duplo buffer saem em pares 0,15/1,1)."""
    g = g.simplify(tol, preserve_topology=True)
    pts = list(g.exterior.coords)[:-1]
    out = []
    for q in pts:
        if not out or math.dist(out[-1], q) >= dmin: out.append(q)
    while len(out) > 3 and math.dist(out[-1], out[0]) < dmin: out.pop()
    return Polygon(out)


def _visor(st, tp, VI, VTo, info, visor, C, L, t):
    """(03/12 1h17, fila do investigador E0093) janela no topo da tampa + faixa de logo no 1o andar.
    Geometria no referencial da arvore (ponta = +Y) e depois girada como a base da tampa (_gira da E0071)."""
    Bp = Polygon(VTo)
    yc = info['yc']
    tb = math.tan(math.radians(info['inclinacao_galho_graus']))
    yb = info['ht'] - yc                                  # pe do 1o andar (em cima do tronco / pe da arvore)
    # (05/12 02h17, regra 'borda do fundo x filme' da E0026) a borda da parede do fundo (parede + aba de emenda = 2t) encosta por dentro do topo
    # de t/2 ate t/2 + folga + 2t com o fundo deslocado ao maximo -> acetato (janela + 6) >= 2 mm alem dela
    borda_fundo = 2.5 * t + 1.0
    m = R(max(10.0, 0.07 * C, 6.0 + 2.0 + borda_fundo))   # moldura uniforme (recuo redondo: nas reentrancias a moldura fica exatamente m, gargalo maior) (acetato 6 + 3 de folga ate o vinco + 1)
    band = R(max(24.0, 0.15 * L))                         # faixa da logo (altura)
    safe = Bp.buffer(-3.0, join_style=2)
    # faixa de logo: retangulo de pe centrado, do pe do 1o andar + 3 ate yb + band (largura limitada pela area segura)
    y0, y1 = yb + 3.0, yb + band
    if not info['ht']: y0 = max(y0, min(y for x, y in VTo) + 3.0)
    lo, hi = 0.0, C
    for _ in range(40):
        h = (lo + hi) / 2
        if safe.contains(sbox(-h, y0, h, y1)): lo = h
        else: hi = h
    hw = R(lo * 0.995)
    assert hw >= 30.0, 'visor: faixa da logo estreita demais (%.0f mm)' % (2 * hw)
    alogo = [(-hw, R(y0)), (hw, R(y0)), (hw, R(y1)), (-hw, R(y1))]
    corte = yb + band + 4.0                               # 1 (acetato) + 3 entre a faixa da logo e a janela
    zona = Bp.buffer(-m, join_style=1).intersection(sbox(-C, corte, C, L))
    if visor == 'arvore':
        W = zona.buffer(-3.0, join_style=1).buffer(3.0, join_style=1)      # cantos vivos da janela arredondados R3
        if W.geom_type != 'Polygon': W = max(W.geoms, key=lambda g: g.area)
        W = _limpa(W)                                   # (banca corte r1) sem micro-segmentos / pontos quase duplicados
        assert not W.buffer(-8.0).is_empty and W.buffer(-8.0).geom_type == 'Polygon', 'visor arvore: a janela fica com gargalo < 16 mm entre os andares (use visor=redondo ou C maior)'
        pts = [(R(x), R(y)) for x, y in W.exterior.coords[:-1]]
        jan = (R(W.bounds[2] - W.bounds[0]), R(W.bounds[3] - W.bounds[1]))
    else:
        from molderto import circulo_inscrito; cx, cy, r = circulo_inscrito(zona, 0.05); r = min(r, 0.30 * C)   # (04/12) funciona no shapely 2.0.6 do Pyodide
        n_ = 96
        pts = [(R(cx + r * math.cos(2 * math.pi * k / n_)), R(cy + r * math.sin(2 * math.pi * k / n_))) for k in range(n_)]
        W = Polygon(pts)
        jan = (R(2 * r), R(2 * r))
    assert W.area >= 0.15 * Bp.area if visor == 'arvore' else W.area >= 1200, 'visor: janela pequena demais'
    acet = W.buffer(6.0, join_style=1)
    # checagens (no referencial da arvore)
    fr = Bp.exterior.distance(W); da = Bp.exterior.distance(acet); dl = Polygon(alogo).distance(W)
    seg = min(math.dist(pts[k], pts[(k + 1) % len(pts)]) for k in range(len(pts)))
    tp.checks.append(('visor: moldura (janela ate o vinco do topo) = %.2f mm (minimo %g)' % (fr, m), 1.0 if fr >= m - 0.05 else 0.0, 1.0, 0.01))
    tp.checks.append(('visor: acetato (janela + 6) ate o vinco do topo = %.2f mm (minimo 3)' % da, 1.0 if da >= 2.95 else 0.0, 1.0, 0.01))
    tp.checks.append(('visor: acetato (janela + 6) a >= 2 mm da borda do fundo deslocado ao maximo (medido %.2f mm)' % (da - borda_fundo), 1.0 if da - borda_fundo >= 1.95 else 0.0, 1.0, 0.01))
    tp.checks.append(('visor: janela ate a faixa da logo = %.2f mm (minimo 4)' % dl, 1.0 if dl >= 3.95 else 0.0, 1.0, 0.01))
    tp.checks.append(('visor: menor segmento do corte da janela = %.2f mm (minimo 0,3)' % seg, 1.0 if seg >= 0.3 else 0.0, 1.0, 0.01))
    tp.checks.append(('visor: faixa da logo dentro da area segura (3 mm)', 1.0 if safe.contains(Polygon(alogo)) else 0.0, 1.0, 0.01))
    # gira para o referencial da faca (igual _gira da E0071, sem giro extra na tampa)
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
    st.montagem.append('VISOR (DEPOIS de montar e secar a tampa): recortar o acetato (PET 0,15-0,2 mm, %s) 6 mm maior que a janela em volta (contorno em parametros.visor.acetato_poligono) e colar por DENTRO do topo, pela boca aberta da tampa, por cima dos dentes ja colados (fita dupla face fina na moldura e no verso dos dentes, que formam um degrau de 0,4 mm; ou cola de acetato em volta toda). Nunca colar o acetato antes: os dentes da tampa colam no cartao, nao no PET.' % ('no formato da arvore' if visor == 'arvore' else 'disco de Ø%.0f mm' % (jan[0] + 12)))


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
