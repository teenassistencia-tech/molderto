# -*- coding: utf-8 -*-
"""E0096 - Caixa caixao com tampa articulada (peca unica). Cartao. (Halloween, festa tematica, chocolates, lembrancinhas)
Base em hexagono alongado (mesmo caixao da E0095: classico/largo) + faixa de parede presa por vinco na aresta dos pes,
contornando a base com vinco normal nos 6 cantos e colada por DENTES sobre a base + aba de emenda por dentro da parede dos pes
(construcao aprovada da E0071/E0092/E0093/E0095). A TAMPA sai presa (vinco/dobradica) no topo da parede LONGA DIREITA (caixa de boca para cima, cabeceira para cima),
deita sobre as bordas das paredes e fecha com LINGUETA por dentro da parede longa esquerda (recorte de dedo opcional nessa parede).
C = largura interna nos ombros; L = comprimento interno (cabeceira aos pes); A = altura interna.
Uso: python E0096_caixa_caixao_tampa_articulada.py C L A [t] [--var formato=classico|largo] [--var dedo=sim|nao]"""
import math
import numpy as np
from shapely.geometry import Polygon, Point, LineString
from molderto import R, cli, fillet, Structure, Piece as _P, FOLGA
import E0092_caixa_estrela as E92
from E0092_caixa_estrela import _peca, _teste
from E0071_caixa_coracao import _ext
from E0093_caixa_arvore_natal import desloca, _revisa_dentes
from E0095_caixa_caixao import caixao, FORMATOS, _rotulo

CODE, SLUG = 'E0096', 'caixa_caixao_tampa_articulada'
SIZES = [(70, 140, 35), (100, 200, 45), (150, 300, 60)]


def _off_poly(V, offs):
    """Poligono convexo CCW com a aresta j (V[j]->V[j+1]) recuada offs[j] para dentro (intersecao das retas recuadas)."""
    N = len(V); P = [np.array(p, float) for p in V]
    L_ = []
    for j in range(N):
        a, b = P[j], P[(j + 1) % N]
        e = (b - a) / np.linalg.norm(b - a); nin = np.array([-e[1], e[0]])     # CCW: dentro = esquerda
        L_.append((a + nin * offs[j], e))
    out = []
    for j in range(N):
        (p1, d1), (p2, d2) = L_[j - 1], L_[j]
        M = np.array([d1, -d2]).T
        s_ = np.linalg.solve(M, p2 - p1)
        out.append(p1 + d1 * s_[0])
    return out


class _StU(Structure):
    def layout(self, gap=34):
        super().layout(gap)
        pc = self.pieces[0]
        b = pc.bounds(); w, h = sorted((b[2] - b[0] + 26, b[3] - b[1] + 26))
        fol = next((n for n, (a_, c_) in (('A4', (210, 297)), ('A3', (297, 420)), ('SRA3', (320, 450)), ('33 x 48 cm', (330, 480)), ('A2', (420, 594)), ('50 x 70 cm', (500, 700)), ('66 x 96 cm', (660, 960)), ('72 x 102 cm', (720, 1020))) if w <= a_ and h <= c_), 'maior que 72 x 102 cm')
        self.params['folha_minima'] = '%.0f x %.0f mm (%s, com 10 mm para marcas de registro/pinca)' % (w, h, fol)
        self.params['fibra_na_folha'] = 'FIBRA: atravessada na faixa (paralela a altura da parede, perpendicular ao comprimento da faixa)'
        self.montagem = [m for m in self.montagem if not m.startswith('Folha minima')] + ['Folha minima: %s. %s.' % (self.params['folha_minima'], self.params['fibra_na_folha'])]


def build(C, L, A, t=0.4, formato='classico', dedo='sim'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert formato in FORMATOS, 'formato = classico ou largo'
    assert dedo in ('sim', 'nao'), 'dedo = sim ou nao'
    assert 60 <= C <= 200 and 25 <= A <= 120, 'limites: C 60 a 200 mm, A 25 a 120 mm'
    assert 1.5 * C <= L <= 2.6 * C, 'proporcao do caixao: L entre 1,5 C e 2,6 C'
    VI, info = caixao(C, L, formato)
    dB = R(t / 2)
    Hw = R(A + t)                            # vinco da base ao vinco da tampa: interna + t (t/2 em cada dobra)
    eI = _ext(VI)
    assert all(e > 0 for e in eI), 'caixao tem que ser convexo'
    st = _StU(CODE, SLUG, 'Caixa caixão com tampa articulada (peça única)', 'Coffin box with hinged lid (one piece)', 'Formatos especiais',
              'peca unica: base hexagonal alongada (caixao) + faixa de parede facetada presa por vinco na aresta dos pes, dentes colados na base, '
              'vinco normal nos 6 cantos (construcao da E0071/E0092/E0093/E0095) + tampa articulada no topo da parede longa direita com lingueta por dentro da parede longa esquerda',
              dict({'C': C, 'L': L, 'A': A, 'formato': formato}, **info), t,
              'Cartao duplex/triplex 300 a 350 g; FIBRA paralela a altura da parede (perpendicular ao comprimento da faixa)',
              {'formato': formato, 'dedo': dedo},
              ['Vincar todas as linhas azuis: base x parede dos pes, os vincos verticais da faixa, a aba de emenda, os dentes, a DOBRADICA da tampa e a lingueta.',
               'Pre-dobrar: cantos da faixa para dentro da caixa (lado sem impressao); tampa e lingueta tambem para o lado sem impressao.',
               'Dobrar a parede dos pes (presa na base) para cima e dobrar todos os dentes para dentro.',
               'Contornar o caixao com a faixa, canto por canto. Passar cola no lado impresso de cada dente e apertar sobre a base, por dentro (de 2 em 2 dentes, conferindo que cada canto da faixa cai num canto da base).',
               'Por ultimo colar a aba de emenda por dentro da parede dos pes. Esperar secar (a tampa fica livre, presa so pela dobradica na parede longa direita).',
               'Encher, deitar a tampa sobre as bordas e enfiar a lingueta por dentro da parede longa esquerda' + (' (para abrir, puxar a tampa pelo recorte de dedo).' if dedo == 'sim' else '.'),
               'Fecho sem cola: para ate cerca de 300 g; para enviar/empilhar, um adesivo ou selo sobre a lingueta.'])
    E92.EMENDA_EXTRA['mm'] = 0.0
    E92.LADO_EMENDA_PELO_CANTO['on'] = True
    f = _P('caixa', 'Caixa', 'Box')
    VB = desloca(VI, dB)
    _peca(f, VB, Hw, t, (0, 0, -1), ('Fundo (por baixo)', 'Base (underside)'), False, True, math.pi)
    VBo, V = VB, f.Vg
    N = len(V)
    fac = {i: (pid, u0, s) for pid, i, u0, s in f.dados['facetas']}
    ih = N - 1                       # parede longa (aresta 5): dobradica da tampa (W1 = lateral DIREITA da caixa montada, ~4 h)
    ik = 1                           # parede longa oposta (aresta 1): recebe a lingueta
    pid_h = fac[ih][0]; pid_k = fac[ik][0]
    # referencial da faceta da dobradica na faca
    c0, c1, c2, c3 = [np.array(q, float) for q in f.cantos[pid_h]]
    s_h = fac[ih][2]
    dr = (c1 - c0) / np.linalg.norm(c1 - c0); nout = (c3 - c0) / np.linalg.norm(c3 - c0)
    a = np.array(V[(ih + 1) % N], float); b = np.array(V[ih], float)          # a -> canto c3 (u0), b -> canto c2 (u0 + s)
    e_ = (b - a) / np.linalg.norm(b - a)
    cen = np.mean(np.array(V, float), axis=0)
    nin = np.array([-e_[1], e_[0]]); nin = nin if (cen - a) @ nin > 0 else -nin
    K = lambda Q: (R(c3[0] + ((Q - a) @ e_) * dr[0] + ((Q - a) @ nin) * nout[0]), R(c3[1] + ((Q - a) @ e_) * dr[1] + ((Q - a) @ nin) * nout[1]))
    Kd = lambda d: ((d @ e_) * dr + (d @ nin) * nout)
    # (banca r1) tampa APOIA no topo das paredes: arestas livres ate a face EXTERNA (linha media + t/2);
    # aresta da lingueta recuada t + 0,3 (folga); perto da dobradica a tampa sai em 45 graus a partir do canto da faceta (V >= 45 graus)
    offs = [-R(t / 2)] * N; offs[ih] = 0.0; offs[ik] = R(t + 0.3)
    TLo = _off_poly(V, offs)
    loc = lambda Q: (float((Q - a) @ e_), float((Q - a) @ nin))
    from shapely.geometry import Polygon as _Pg
    gl = _Pg([loc(Q) for Q in TLo])
    big = 1e4
    from shapely.geometry import box as _bx
    H0 = 2.5      # (banca corte r1) a tampa sai PERPENDICULAR ao topo da faixa por 2,5 mm nos 2 cantos da dobradica (sem V agudo)
    gl = gl.difference(_bx(s_h, -1, big, H0)).difference(_bx(-big, -1, 0.0, H0))
    gl = max(getattr(gl, 'geoms', [gl]), key=lambda q: q.area).simplify(1e-4)
    lp = [tuple(c) for c in gl.exterior.coords[:-1]]
    if not _Pg(lp).exterior.is_ccw: lp = lp[::-1]
    lp = [(0.0 if abs(x) < 1e-6 else x, 0.0 if abs(y) < 1e-6 else y) for x, y in lp]
    lp = [(s_h if abs(x - s_h) < 1e-6 and y == 0.0 else x, y) for x, y in lp]
    G = lambda uv: a + e_ * uv[0] + nin * uv[1]
    TL = [G(q) for q in lp]
    # vertices da aresta da lingueta
    ka, kb = np.array(V[ik], float), np.array(V[(ik + 1) % N], float)
    dkk = (kb - ka) / np.linalg.norm(kb - ka); nk = np.array([-dkk[1], dkk[0]]); nk = nk if (cen - ka) @ nk > 0 else -nk
    on_k = [q for q in TL if abs(float((q - ka) @ nk) - (t + 0.3)) < 1e-4]
    assert len(on_k) == 2, 'tampa: aresta da lingueta nao encontrada'
    q0, q1 = sorted(on_k, key=lambda q: float((q - ka) @ dkk))
    tl = [K(Q) for Q in TL]
    iA = next(j for j, q in enumerate(lp) if q == (0.0, 0.0)); iB = next(j for j, q in enumerate(lp) if q == (s_h, 0.0))
    hA, hB = tl[iA], tl[iB]
    assert math.dist(hA, tuple(c3)) < 2e-3 and math.dist(hB, tuple(c2)) < 2e-3, 'tampa nao comeca nos cantos da faceta'
    tl[iA], tl[iB] = (R(c3[0]), R(c3[1])), (R(c2[0]), R(c2[1]))
    hA, hB = tl[iA], tl[iB]
    ax0 = K(a + e_ * 1.0); ax1 = K(a + e_ * (s_h - 1.0))        # (banca corte) dobradica para 1 mm antes do corte nas pontas
    # lingueta: raiz recuada t/sen(canto) + 1 mm de cada ponta (folga lateral >= 1 mm da face interna das paredes vizinhas)
    def _angk(v):
        a1, b1 = np.array(V[v - 1], float) - np.array(V[v], float), np.array(V[(v + 1) % N], float) - np.array(V[v], float)
        return math.acos(float(np.clip(a1 @ b1 / (np.linalg.norm(a1) * np.linalg.norm(b1)), -1, 1)))
    vq0 = ik if float((ka - ka) @ dkk) <= float((kb - ka) @ dkk) else (ik + 1) % N
    d0 = t / math.sin(_angk(ik)) + 1.0; d1 = t / math.sin(_angk((ik + 1) % N)) + 1.0
    dk = (q1 - q0) / np.linalg.norm(q1 - q0)
    r0, r1 = q0 + dk * d0, q1 - dk * d1
    # inserir r0/r1 como vertices da tampa (contorno unido)
    j0 = next(j for j, Q in enumerate(TL) if np.linalg.norm(Q - q0) < 1e-6); j1 = next(j for j, Q in enumerate(TL) if np.linalg.norm(Q - q1) < 1e-6)
    seq = list(range(len(TL)))
    TLx = []
    for j in seq:
        TLx.append(TL[j])
        nx = (j + 1) % len(TL)
        if {j, nx} == {j0, j1}:
            TLx += [r0, r1] if j == j0 else [r1, r0]
    tl = []
    for Q in TLx:
        kq = K(Q)
        if math.dist(kq, tuple(c3)) < 2e-3: kq = hA
        if math.dist(kq, tuple(c2)) < 2e-3: kq = hB
        tl.append(kq)
    for pid_, nm_ in ((pid_h, ('Lateral direita (dobradica)', 'Right side (hinge)')), (pid_k, ('Lateral esquerda (fecho)', 'Left side (tuck)'))):
        f.panels[pid_].pt, f.panels[pid_].en = nm_; f.panels[pid_].sem_nome = False
    f.add('T', 'Tampa', 'Lid', 'face', tl, pid_h, [ax1, ax0] if True else None, 90)
    out_k = -nk
    Lk = float(np.linalg.norm(r1 - r0))
    Tk = R(max(10.0, min(20.0, 0.45 * A)))
    rk = min(0.6 * Tk, Lk * 0.2)
    tkV = [r0, r1, r1 - dk * 1.0 + out_k * Tk, r0 + dk * 1.0 + out_k * Tk]
    tk = fillet([tuple(map(float, q)) for q in tkV], {2: rk, 3: rk})
    tk = [K(np.array(q)) for q in tk]
    R0, R1 = K(r0), K(r1)
    tk = [next((c for c in (R0, R1) if math.dist(c, q) < 2e-3), q) for q in tk]
    f.add('LG', 'Lingueta', 'Tuck flap', 'tuck', tk, 'T', [R0, R1], 90)
    f.no_art.append({'poly': tk, 'motivo': 'aba escondida (lingueta entra na caixa)', 'tipo': 'escondido_aceita_sangria'})
    # recorte de dedo no topo da parede da lingueta (meia-lua centrada)
    rdedo = 0.0
    if dedo == 'sim':
        k0, k1, k2, k3 = [np.array(q, float) for q in f.cantos[pid_k]]
        s_k = fac[ik][2]
        dk_ = (k1 - k0) / np.linalg.norm(k1 - k0); nk_ = (k3 - k0) / np.linalg.norm(k3 - k0)
        rdedo = R(min(12.0, 0.12 * s_k + 4, 0.35 * Hw, 0.6 * Tk))
        p = f.panels[pid_k]
        p.cover = list(p.pts)
        mid = (k2 + k3) / 2
        arc = []
        n = 16
        for q in range(n + 1):
            th = math.pi * q / n          # de k2 (lado +u) para k3 (lado -u), descendo na parede
            arc.append(mid + dk_ * (rdedo * math.cos(th)) - nk_ * (rdedo * math.sin(th)))
        arc = [(R(x), R(y)) for x, y in arc]
        pts = p.pts
        iK2 = next(q for q, c in enumerate(pts) if math.dist(c, tuple(k2)) < 1e-3)
        iK3 = next(q for q, c in enumerate(pts) if math.dist(c, tuple(k3)) < 1e-3)
        assert (iK2 + 1) % len(pts) == iK3, 'topo da parede da lingueta nao e uma aresta simples'
        # arredonda as quinas da meia-lua com a borda (r 2): troca pelas versoes fillet
        loc = [tuple(k2)] + arc + [tuple(k3)]
        newp = pts[:iK2 + 1] + arc + pts[iK2 + 1:]
        g = Polygon(newp)
        if not g.is_valid: raise AssertionError('recorte de dedo invalido')
        rr = {iK2 + 1: 2.0, iK2 + 1 + n: 2.0}
        p.pts = [(R(x), R(y)) for x, y in fillet(newp, rr)]
        f.no_art.append({'poly': [(R(x), R(y)) for x, y in [mid + dk_ * ((rdedo + 1) * math.cos(math.pi * q / 20)) - nk_ * ((rdedo + 1) * math.sin(math.pi * q / 20)) for q in range(21)]],
                         'motivo': 'recorte de dedo', 'tipo': 'proibido'})
        f.checks.append(('recorte de dedo <= 35% da parede e menor que a lingueta', rdedo, min(rdedo, 0.35 * Hw, 0.6 * Tk), 0.01))
    # checks
    perim = sum(math.dist(V[k], V[(k + 1) % N]) for k in range(N))
    faixa = sum(s for pid, i, u0, s in f.dados['facetas'])
    f.checks += [('comprimento da faixa = perimetro da base', R(faixa), R(perim), 0.05),
                 ('altura da parede = A + t (vinco da base ao vinco da tampa)', R(Hw), A + t, 0.01),
                 ('paredes paralelas ao contorno interno: distancia = t/2', R(min(Polygon(VBo).exterior.distance(Point(p)) for p in VI)), dB, 0.02),
                 ('dobradica da tampa = parede longa (canto a canto da faceta)', R(math.dist(hA, hB)), R(s_h), 0.02),
                 ('lingueta: folga lateral >= 1 mm da face interna das vizinhas', R(min(d0 - t / math.sin(_angk(ik)), d1 - t / math.sin(_angk((ik + 1) % N)))), 1.0, 0.01),
                 ('lingueta menor que a parede - 5 mm', min(Tk, Hw - 5), Tk, 0.01)]
    xsI = [x for x, y in VI]; ysI = [y for x, y in VI]
    f.checks.append(('largura interna nos ombros = C', R(max(xsI) - min(xsI)), C, 0.02))
    f.checks.append(('comprimento interno = L', R(max(ysI) - min(ysI)), L, 0.02))
    assert not f.dados['sem_dente'], 'parede sem dente de cola (%s): aumente C' % f.dados['sem_dente']
    assert faixa <= 875.0, 'faixa de %.0f mm passa de 87,5 cm' % faixa
    xs = [x for x, y in V]; ys = [y for x, y in V]
    f.cotas_h = [(min(xs), max(xs), '%.1f' % (max(xs) - min(xs)))]
    f.cotas_v = [(min(ys), max(ys), '%.1f' % (max(ys) - min(ys)))]
    f.box = {'bbox': (min(xs), max(xs), min(ys), max(ys), -Hw, 0), 'faces': []}
    # arte
    ux, uy = f.upB
    for a_ in f.art:
        if a_['panel'] == 'B':
            a_['nota'] = 'face de BAIXO da base; para cima = cabeceira (dados, selo, @)'
        elif 'nota' in a_:
            a_['nota'] = a_['nota'].replace('12 h = ponta de cima da estrela/atras, 6 h = frente', '12 h = cabeceira (atras), 6 h = pes (frente)').replace('ponta de cima da estrela', 'cabeceira').replace('estrela', 'caixao')
            import re
            a_['nota'] = re.sub(r'^(parede \d+: )(FRENTE|posicao ~\d+ h)', lambda m_: m_.group(1) + _rotulo(a_['panel'], a_.get('posicao_relogio_h', 0)), a_['nota'])
            if a_['panel'] == pid_h: a_['nota'] += '; parede da DOBRADICA (a tampa sai do topo dela)'
            if a_['panel'] == pid_k: a_['nota'] += '; parede do fecho (lingueta por dentro)' + ('; recorte de dedo no meio do topo' if dedo == 'sim' else '')
    f.art.append({'panel': 'T', 'up3d': (ux, uy, 0), 'principal': True,
                  'nota': 'topo da tampa = desenho do caixao (logo/texto de pe com a CABECEIRA para cima; cruz, nome, "R.I.P." etc.). A tampa e o mesmo papel da parede da dobradica: impressao continua na dobra'})
    tv = f.box
    base_test = _teste(V, -1, Hw, t)

    def tc(pc_, tol, polys, r, fails):
        base_test(pc_, tol, polys, r, fails)
        _revisa_dentes(pc_, fails, r)
        f3 = pc_.fold3d()
        Bq = [tuple(q) for q in pc_.panels['B'].pts]
        Bp = Polygon(Bq)
        off = np.subtract(pc_.panels['B'].pts[0], pc_.Vg[0])
        P3 = f3['T'][1]
        ez = float(np.abs(P3[:, 2] + Hw).max())
        lidp = Polygon(P3[:, :2]).buffer(0)
        sai = lidp.difference(Bp.buffer(t / 2 + 0.01, join_style=2)).area
        # (banca vinco r1) tampa APOIA: cobre o topo das paredes (face externa) em todas as arestas livres
        apoio = Bp.buffer(t / 2 - 0.05, join_style=2).exterior
        falta = []
        for jj in range(N):
            if jj in (ih, ik): continue
            m_ = (np.array(Bq[jj]) + np.array(Bq[(jj + 1) % N])) / 2
            dm = Point(m_).distance(lidp.exterior) if lidp.contains(Point(m_)) else -1
            # meio da aresta da base (linha media) tem que ficar dentro da tampa, com a borda da tampa a ~t/2 para fora
            if not lidp.buffer(0.01).contains(Point(m_)) or abs(dm - t / 2) > 0.05: falta.append((jj, R(dm)))
        r['5_tampa_apoia_no_topo_das_paredes'] = not falta
        if falta: fails.append('tampa nao apoia no topo das paredes (arestas %s)' % falta)
        TLm = Polygon([(x + off[0], y + off[1]) for x, y in TLx])
        err_t = max(float(Point(p[:2]).distance(TLm.exterior)) for p in P3)
        G3 = f3['LG'][1]
        # lingueta: vertical (x,y na reta da aresta k recuada t), descendo de -Hw ate -Hw + Tk
        qa = np.array(V[ik], float) + off; qb = np.array(V[(ik + 1) % N], float) + off
        dd = (qb - qa) / np.linalg.norm(qb - qa); nn = np.array([-dd[1], dd[0]])
        dist = [float((p[:2] - qa) @ nn) for p in G3]
        if np.mean(dist) < 0: dist = [-x for x in dist]
        ez_lg = float(G3[:, 2].max() - (-Hw + Tk))
        lg_ok = (max(abs(x - (t + 0.3)) for x in dist) <= tol) and abs(ez_lg) <= tol and float(G3[:, 2].min()) >= -Hw - tol
        lgp = LineString([tuple(G3[q, :2]) for q in range(len(G3))])
        dentro = Bp.buffer(-t / 2 + 0.01).contains(lgp.envelope.buffer(0)) or Polygon(Bq).buffer(-t / 2 + 0.05).covers(lgp)
        r['5_tampa_no_plano_do_topo_mm'] = R(ez)
        r['5_tampa_dentro_do_contorno'] = bool(sai < 0.5)
        r['5_erro_tampa_x_poligono_mm'] = R(err_t)
        r['5_lingueta_vertical_por_dentro'] = bool(lg_ok and dentro)
        r['5_erro_montagem_mm'] = R(max(r.get('5_erro_montagem_mm', 0), ez, err_t))
        if ez > tol: fails.append('tampa fora do plano do topo (%.2f mm)' % ez)
        if sai >= 0.5: fails.append('tampa passa do contorno externo (%.2f mm2)' % sai)
        if err_t > tol: fails.append('tampa dobrada nao cai no poligono previsto (%.2f mm)' % err_t)
        if not lg_ok: fails.append('lingueta nao fica vertical a t + 0,3 por dentro da parede longa esquerda (dist %s, topo %.2f)' % ([R(x) for x in dist], ez_lg))
        if not dentro: fails.append('lingueta sai do contorno interno')
        r['5_metodo'] = 'faixa facetada contorna o caixao (vinco nos 6 cantos), dentes no plano da base, emenda por dentro da parede dos pes; tampa articulada dobrada 90 graus sobre o topo e lingueta vertical por dentro da parede oposta'
        fails[:] = [x.replace('estrela', 'caixao') for x in fails]
    f.box['teste_curvo'] = tc
    pI = Polygon(VI)
    pb = pI.buffer(-1.0, join_style=2)
    best = (0, 0, 0)
    for hw in np.arange(5, C / 2, 0.5):
        g = pb.intersection(LineString([(hw, -L), (hw, L)]))
        if g.is_empty: break
        comp = g.bounds[3] - g.bounds[1]
        if 2 * hw * comp > best[0]: best = (2 * hw * comp, 2 * hw, comp)
    st.params['produto_cabe_ate'] = 'retangulo de %.0f x %.0f x %.0f mm (1 mm de folga; descontar a lingueta de %g mm na lateral esquerda se o produto for alto)' % (best[1], best[2], A, Tk)
    st.params['lingueta_mm'] = Tk
    st.params['recorte_dedo_raio_mm'] = rdedo
    st.params['dobradica'] = 'topo da parede longa DIREITA (caixa de boca para cima vista de cima, cabeceira para cima = 12 h; dobradica ~4 h, lingueta/dedo ~8 h)'
    st.params['paredes'] = N
    st.params['dentes'] = len(f.dados['dentes'])
    st.params['comprimento_faixa'] = R(faixa)
    st.params['giro_3d_z_graus'] = {'caixa': R(((90 - math.degrees(math.atan2(uy, ux))) + 180) % 360 - 180)}
    st.params['para_cima_3d'] = {'caixa': [0, 0, -1]}
    st.params['nota_3d'] = ('referencial da faca girada: aplicar giro_3d_z_graus (cabeceira vai para +Y). Paredes saem para -Z com a base em z = 0: '
                            'virar 180 graus em torno do eixo Y para ficar de boca para cima. Tampa: painel T preso no topo da parede da dobradica (eixo/angulo no JSON); '
                            'animacao "abrir" = angulo da tampa de 90 (fechada) ate 0 ou -90 (aberta). Caixa DEITADA na mesa (caixao visto de cima).')
    f._t = t
    st.pieces.append(f)
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
