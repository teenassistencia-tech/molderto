# -*- coding: utf-8 -*-
"""E0093 - Caixa arvore de Natal (tampa e fundo), 2 pecas. Cartao. (Natal: chocolates, biscoitos, lembrancinhas)
Cada peca = base em forma de pinheiro (2 ou 3 andares, com ou sem tronco) + faixa de parede presa por vinco na aresta de baixo
(base do tronco, ou base do 1o andar sem tronco); a faixa contorna a arvore com vinco em todos os cantos
(cantos convexos = vinco normal; reentrancias entre andares e junto do tronco = VINCO REVERSO) e e colada por DENTES
dobrados para dentro sobre a base + aba de emenda por dentro da 1a parede.
Mesma construcao aprovada da E0071 (coracao) / E0092 (estrela): usa _peca/_teste da E0092.
C = largura interna do andar de baixo; L = altura interna total (ponta ate o pe do tronco); A = altura interna do fundo.
Uso: python E0093_caixa_arvore_natal.py C L A [t] [--var andares=2|3] [--var tronco=sim|nao] [--var tampa=auto|total|altura_em_mm]"""
import math
import numpy as np
from shapely.geometry import Polygon, Point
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


def build(C, L, A, t=0.4, andares='3', tronco='sim', tampa='auto'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    n = int(andares)
    assert n in (2, 3), 'andares = 2 ou 3'
    assert tronco in ('sim', 'nao')
    tr = tronco == 'sim'
    cmin = 140.0 if n == 3 else 120.0
    assert cmin <= C <= 185 and 25 <= A <= 120, 'limites: C %g a 240 mm (menor: o degrau de cada andar fica curto para o dente de cola; maior: a faixa passa de 87 cm e o conjunto nao cabe em 72 x 102 cm), A 25 a 120 mm' % cmin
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
              {'andares': str(n), 'tronco': tronco, 'tampa': tampa},
              ['Vincar todas as linhas azuis: base x 1a parede, os vincos verticais da faixa (%d cantos convexos = vinco normal; %d reentrancias = VINCO REVERSO, tracejado 2-1-0,5-1) e os dentes. Vinco reverso: contra-faca com canal invertido (~1,5 t + regua) ou, no plotter, vincar pelo verso (folha virada/espelhada); nunca dobrar contra o friso.' % (len(VI) - nre, nre),
               'Pre-dobrar a faixa: nos cantos CONVEXOS (ponta, pontas dos galhos, pe do tronco) a dobra vai para dentro da caixa (lado sem impressao); nas REENTRANCIAS (entre andares e junto do tronco) o vinco e REVERSO (dobra para o lado impresso).',
               'FUNDO: dobrar a parede presa na base para cima e dobrar todos os dentes para dentro.',
               'Contornar a arvore com a faixa, canto por canto. Passar cola no lado impresso de cada dente e apertar o dente sobre a base, por dentro (colar de 2 em 2 dentes, conferindo que cada canto da faixa cai exatamente num canto da base). Nos cantos agudos dos galhos (%.0f graus) apertar bem a dobra antes de colar.' % beta,
               'Por ultimo colar a aba de emenda por dentro da 1a parede (presa na base).',
               'TAMPA: montar do mesmo jeito (um pouco maior e mais baixa). A tampa so encaixa numa posicao (ponta com ponta).'])
    E92.EMENDA_EXTRA['mm'] = R(t / math.sin(abs(eI[1]))) if eI[1] < 0 else 0.0     # V1 e convexo (pe do tronco / canto do galho): emenda como na E0071
    st.camada_vinco_reverso = True
    tp = _P('tampa', 'Tampa', 'Lid')
    VT = desloca(VI, dT); VB = desloca(VI, dB)
    _peca(tp, VT, Ht, t, (0, 0, 1), ('Tampa (topo)', 'Lid top'), True, False, 0.0)
    VTo, VT = VT, tp.Vg
    tp.box = {'bbox': (min(x for x, y in VT), max(x for x, y in VT), min(y for x, y in VT), max(y for x, y in VT), -Ht, 0), 'faces': [], 'teste_curvo': _teste(VT, -1, Ht, t)}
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
    st.pieces += [tp, f]
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
