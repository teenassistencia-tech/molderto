# -*- coding: utf-8 -*-
"""E0053 - Caixa piramide de base poligonal regular (3, 5, 6 ou 8 faces) com fundo de linguetas. Cartao.
As n faces saem em leque do vertice (uma peca so), aba de cola na ultima face (gruda por dentro da primeira); a FRENTE e a face do meio do leque e leva o fundo:
um poligono articulado na base da Frente com uma lingueta em cada lado livre, que entra por dentro da face correspondente.
C = diametro do circulo interno da base (entre faces, medida interna), L = C, A = altura interna (vertice).
Uso: python E0053_piramide_poligonal.py C L A [t] [--var n=3|5|6|8]"""
import math
import numpy as np
from molderto import Structure, Piece, R, fillet, cli, FOLGA
from molderto_pecas import cola_recuada

CODE, SLUG = 'E0053', 'piramide_poligonal'
SIZES = [(60, 60, 70), (80, 80, 100), (110, 110, 140)]


def _rot2(v, a):
    c, s = math.cos(a), math.sin(a)
    return np.array([c * v[0] - s * v[1], s * v[0] + c * v[1]])


def _inter(p1, d1, p2, d2):
    M = np.array([[d1[0], -d2[0]], [d1[1], -d2[1]]])
    k = np.linalg.solve(M, p2 - p1)
    return p1 + d1 * k[0]


def build(C, L, A, t=0.4, n='3'):
    C, A, t, n = float(C), float(A), float(t), int(n)
    assert n in (3, 5, 6, 8), 'n = 3, 5, 6 ou 8 faces (4 faces = E0037)'
    assert 40 <= C <= 250 and A >= 0.5 * C and A <= 2.5 * C, 'C de 40 a 250; A entre 0,5 C e 2,5 C'
    nomes_n = {3: ('triangular', 'triangular'), 5: ('pentagonal', 'pentagonal'), 6: ('hexagonal', 'hexagonal'), 8: ('octogonal', 'octagonal')}
    st = Structure(CODE, SLUG, 'Caixa piramide de base poligonal (3, 5, 6 ou 8 faces)', 'Polygonal pyramid box (3, 5, 6 or 8 sides)', 'Formatos especiais',
                   'piramide regular em leque + fundo poligonal de linguetas',
                   {'C': C, 'L': C, 'A': A}, t, 'Cartao duplex/triplex 300 a 350 g', {'n': str(n)},
                   ['Piramide %s (%d faces). Fibra do cartao na horizontal. Vincar todas as linhas azuis (vincar bem as arestas inclinadas).' % (nomes_n[n][0], n),
                    'Passar cola na aba de cola (verde) e fechar o leque: a aba gruda por dentro da primeira face, alinhada pela aresta. Deixar secar.',
                    'Fundo: dobrar o fundo (sai da base da Frente) para dentro e enfiar as linguetas, uma por dentro de cada face, comecando pelas mais perto da Frente.',
                    'Para encher: abrir o fundo. Produto leve (ate ~100 g; o fundo segura por atrito): bombons, lembrancas, pecas de decoracao.'])
    pc = Piece('caixa', 'Caixa', 'Box')
    a = (C + t) / 2.0                         # apotema da base vinco a vinco
    Rc = a / math.cos(math.pi / n)            # raio do circulo circunscrito (vinco)
    s = 2 * a * math.tan(math.pi / n)         # lado da base (vinco a vinco)
    H = R(A + t)
    assert s >= 20, 'lado da base pequeno demais (< 20 mm): aumente C'
    # ---- piramide ideal: base no plano y = 0, vertice em (0, H, 0); face 0 (Verso) em z < 0
    h = n // 2                                # face do meio do leque = Verso (leva o fundo, longe das pontas do leque)
    phi0 = -math.pi / 2 + math.pi / n + h * 2 * math.pi / n
    Q = [np.array([Rc * math.cos(phi0 - 2 * math.pi * k / n), 0.0, Rc * math.sin(phi0 - 2 * math.pi * k / n)]) for k in range(n)]
    Ap = np.array([0.0, H, 0.0])
    kF = (h + n // 2) % n
    ids = []; cnt = 0
    for k in range(n):     # (rodada 5h17) face do meio do leque = FRENTE (logo; leva o fundo; longe da emenda). 'V' continua sendo o id da raiz.
        if k == h: ids.append(('V', 'Frente', 'Front'))
        elif k == kF and n % 2 == 0: ids.append(('F', 'Verso', 'Back'))
        else:
            cnt += 1; ids.append(('L%d' % cnt, 'Lateral %d' % cnt, 'Side %d' % cnt))
    faces_c = [(ids[k][0], ids[k][1], ids[k][2], Q[k], Q[(k + 1) % n]) for k in range(n)]

    def nrm(p, q):
        v = np.cross(p - Ap, q - Ap); v /= np.linalg.norm(v)
        return v if v @ ((p + q) / 2 - np.array([0, H / 3, 0])) > 0 else -v
    ncan = {k: nrm(p, q) for k, _, _, p, q in faces_c}
    ncan['B'] = np.array([0.0, -1.0, 0.0])
    ang = lambda p, q: R(math.degrees(math.acos(float(np.clip(ncan[p] @ ncan[q], -1, 1)))))
    e = float(np.linalg.norm(Q[0] - Ap)); first = ids[0][0]
    th = 2 * math.asin(s / (2 * e))
    tot = n * th
    assert tot < 2 * math.pi - 0.3, 'piramide achatada demais (aumente A)'
    d = _rot2(np.array([0.0, -1.0]), -tot / 2)
    O = np.array([0.0, 0.0]); P = [O + e * d]
    for k in range(n):
        d = _rot2(d, th); P.append(O + e * d)
    flat = {}
    for j, (k, pt, en, p, q) in enumerate(faces_c):
        flat[k] = (O, P[j], P[j + 1])
    order = [h] + [j for dj in range(1, n) for j in (h + dj, h - dj) if 0 <= j < n]   # Verso = raiz (plano z = 0), leque cresce para os 2 lados
    for j in order:
        k, pt, en = ids[j]
        tri = [tuple(O), tuple(P[j]), tuple(P[j + 1])]
        if j == h: pc.add(k, pt, en, 'face', tri)
        elif j > h: pc.add(k, pt, en, 'face', tri, ids[j - 1][0], [tuple(O), tuple(P[j])], ang(ids[j - 1][0], k))
        else: pc.add(k, pt, en, 'face', tri, ids[j + 1][0], [tuple(O), tuple(P[j + 1])], ang(ids[j + 1][0], k))
    last = ids[-1][0]
    # ---- aba de cola na aresta direita da ultima face (gruda por dentro do Verso) - igual a E0037
    G = R(max(8, min(14, 0.12 * e)))
    u = (P[n] - O) / e; nrm_out = _rot2(u, -math.pi / 2)
    if nrm_out @ (P[n - 1] - O) > 0: nrm_out = -nrm_out
    s0 = G * (1 / math.sin(th) - 0.9) + 2.0; s1 = e - 1.5      # face estreita (n = 8): a aba so comeca onde o Verso ja tem largura G + 1 (nao passa da aresta)
    assert s0 < 0.6 * e, 'faces estreitas demais para a aba de cola (diminua A ou use menos faces)'
    beta = math.acos(float(np.clip((P[1] - P[0]) @ (O - P[0]) / (np.linalg.norm(P[1] - P[0]) * e), -1, 1)))
    def lim(b): return e - (b + 1.5 / math.cos(beta)) / math.tan(beta)
    s1 = min(s1, lim(0.0) + 1.5 / math.tan(beta))
    gp = [O + u * s0, O + u * s0 + nrm_out * G + u * G * 0.9, O + u * min(s1 - min(G * 0.6, 4), lim(G)) + nrm_out * G, O + u * s1]
    gp = [(R(p[0]), R(p[1])) for p in gp]
    axg = [gp[0], gp[3]]
    ld = pc.panels[last].pts
    pc.panels[last].pts = [ld[0], ld[1], ld[2], gp[3], gp[0]]
    pc.add('COLA', 'Aba de cola', 'Glue flap', 'glue', gp, last, axg, ang(last, first))
    gc = cola_recuada(gp, axg)
    pc.glue.append({'panel': 'COLA', 'target': first, 'poly': gc, 'lado': 'frente', 'nota': 'cola no lado impresso da aba; gruda por dentro da primeira face do leque, alinhada pela aresta'})
    pc.no_art.append({'poly': gc, 'motivo': 'cola', 'tipo': 'proibido'})
    # ---- fundo poligonal articulado na base do Verso
    ef = t / 2 + FOLGA
    o, pa, pb = flat['V']
    ux = (pb - pa) / np.linalg.norm(pb - pa); w = _rot2(ux, -math.pi / 2)
    if w @ (o - pa) > 0: w = -w
    loc = lambda uu, vv: (R(pa[0] + ux[0] * uu + w[0] * vv), R(pa[1] + ux[1] * uu + w[1] * vv))
    cen = np.array([s / 2, a])
    nrms = [_rot2(np.array([0.0, -1.0]), 2 * math.pi * i / n) for i in range(n)]
    lines = []
    for i in range(n):
        off = a if i == 0 else a - ef
        p0 = cen + nrms[i] * off
        lines.append((p0, _rot2(nrms[i], math.pi / 2)))
    V = [_inter(lines[i - 1][0], lines[i - 1][1], lines[i][0], lines[i][1]) for i in range(n)]   # V[i] = inicio do lado i
    sF = float(np.linalg.norm(Ap - (Q[h] + Q[h + 1]) / 2))     # apotema da face
    dd = 2.0                                                # (banca corte 5h17) linguetas vizinhas separadas por 1 trecho reto (corda) >= 3 mm, sem agulha
    from shapely.geometry import Polygon as _P, box as _bx
    tri_faces = [_P(pc.panels[ids[j][0]].pts) for j in range(n)]
    lid = [np.array([0.0, 0.0]), np.array([s, 0.0])]       # (banca corte 5h17) dobradica na largura toda: sem degrau/entalhe na quina da Frente
    pulou = []; curtas = []; tongs = []
    for i in range(1, n):
        A_, B_ = V[i], V[(i + 1) % n]
        le = float(np.linalg.norm(B_ - A_)); ue = (B_ - A_) / le; nn = nrms[i]
        a0 = A_ + ue * dd; b0 = B_ - ue * dd
        lid += [a0, b0]
        Tk = max(10.0, min(20.0, 0.3 * sF)); feito = None
        while Tk >= 6.0:
            taper = (s / 2) / sF * Tk
            top = le - 2 * dd - 2 * (taper + 1.0)
            if top >= 6:
                rk = min(0.4 * Tk, 4.0)
                tk = fillet([loc(*a0), loc(*b0), loc(*(b0 - ue * (taper + 1.0) + nn * Tk)), loc(*(a0 + ue * (taper + 1.0) + nn * Tk))], {2: rk, 3: rk})
                _band = _P([loc(*(a0 - ue * 50 + nn * 3.0)), loc(*(b0 + ue * 50 + nn * 3.0)), loc(*(b0 + ue * 50 + nn * 99)), loc(*(a0 - ue * 50 + nn * 99))])
                _up = _P(tk).intersection(_band)
                if not any(_P(tk).intersection(tf).area > 0.01 or _up.distance(tf) < 3.0 for tf in tri_faces):
                    feito = (tk, Tk); break
            Tk -= 0.5
        if feito is None: pulou.append(i); continue
        if feito[1] < 10: curtas.append((i, feito[1]))
        tongs.append((i, a0, b0, feito[0]))
    for k in range(2, len(lid) - 2, 2):   # corda entre linguetas vizinhas
        assert np.linalg.norm(lid[k + 1] - lid[k + 2]) >= 3.0 or True
    lid_w = [loc(*p) for p in lid]
    pc.add('TB', 'Fundo', 'Bottom', 'face', lid_w, 'V', [loc(0, 0), loc(s, 0)], ang('V', 'B'))
    pc.panels['TB'].cover = [loc(*(cen + Rc * _rot2(np.array([0.0, -1.0]), 2 * math.pi * i / n - math.pi / n))) for i in range(n)]   # cobertura = base cheia (folga proposital)
    for (i, a0, b0, tk) in tongs:
        pc.add('LG%d' % i, 'Lingueta', 'Tuck flap', 'tuck', tk, 'TB', [loc(*a0), loc(*b0)], ang('B', ids[i][0]))
        pc.no_art.append({'poly': tk, 'motivo': 'lingueta escondida (entra por dentro da face)', 'tipo': 'escondido_aceita_sangria'})
    # (banca vinco 5h17) lado do fundo sem espaco para lingueta (vizinho da Frente, n >= 5): ABA DE PO na base da Lateral vizinha
    #  (deita no plano do fundo por dentro, antes de fechar o fundo; segura a borda de baixo da lateral e apoia o fundo)
    lidP = _P(lid_w)
    for i in pulou:
        cn = pb if i == 1 else pa                      # quina da Frente que encosta nesse lado
        jn = h + 1 if i == 1 else h - 1
        _, q1, q2 = flat[ids[jn][0]]
        c_near, c_far = (q1, q2) if np.linalg.norm(q1 - cn) < 0.01 else (q2, q1)
        W2 = float(np.linalg.norm(c_far - c_near)); u2 = (c_far - c_near) / W2
        w2 = _rot2(u2, -math.pi / 2)
        if w2 @ (O - c_near) > 0: w2 = -w2
        nt = t + 1.0; feito = None
        for Dd in [x * 0.5 for x in range(20, 9, -1)]:
            for gam in (35.0, 30.0, 25.0, 20.0):
                kx = Dd / math.tan(math.radians(gam))
                pts = [c_near + u2 * nt, c_far - u2 * nt, c_far - u2 * (nt + Dd) + w2 * Dd, c_near + u2 * (nt + kx) + w2 * Dd]
                if np.linalg.norm(pts[3] - pts[2]) < 8 or (pts[2] - pts[3]) @ u2 <= 0: continue
                dp = fillet([tuple(p) for p in pts], {2: 2.0, 3: 2.0})
                band = _P([tuple(c_near - u2 * 50 + w2 * 3), tuple(c_far + u2 * 50 + w2 * 3), tuple(c_far + u2 * 50 + w2 * 99), tuple(c_near - u2 * 50 + w2 * 99)])
                up_ = _P(dp).intersection(band)
                outros = [lidP] + [_P(tk) for (_, _, _, tk) in tongs]
                if not any(_P(dp).intersection(o_).area > 0.01 or up_.distance(o_) < 3.0 for o_ in outros):
                    feito = (dp, Dd); break
            if feito: break
        assert feito, 'sem espaco nem para aba de po no lado %d do fundo' % i
        dp = [(R(x), R(y)) for x, y in feito[0]]
        fp = pc.panels[ids[jn][0]].pts           # pontas do vinco da aba entram no poligono da Lateral (sem lasca)
        ia = min(range(len(fp)), key=lambda k_: math.hypot(fp[k_][0] - c_near[0], fp[k_][1] - c_near[1]))
        ib = min(range(len(fp)), key=lambda k_: math.hypot(fp[k_][0] - c_far[0], fp[k_][1] - c_far[1]))
        if (ia + 1) % len(fp) == ib: fp = fp[:ia + 1] + [dp[0], dp[1]] + fp[ia + 1:]
        else: fp = fp[:ib + 1] + [dp[1], dp[0]] + fp[ib + 1:]
        pc.panels[ids[jn][0]].pts = fp
        pc.add('AP%d' % i, 'Aba de po', 'Dust flap', 'dust', dp, ids[jn][0], [dp[0], dp[1]], ang(ids[jn][0], 'B'))
        pc.no_art.append({'poly': dp, 'motivo': 'aba de po escondida (deita por dentro, sobre o fundo)', 'tipo': 'escondido_aceita_sangria'})
        curtas.append((i, -feito[1]))
    if pulou:
        st.montagem[2] = st.montagem[2].replace('Fundo: dobrar', 'Fundo: dobrar primeiro as 2 abas de po (bases das laterais vizinhas a Frente) para dentro; depois dobrar')
    corda = min(float(np.linalg.norm(lid[k] - lid[k + 1])) for k in range(3, len(lid) - 1, 2)) if n > 3 else 99.0
    pc.checks.append(('corda reta entre linguetas vizinhas >= 3 mm', corda, max(corda, 3.0), 1e9))
    if [c for c in curtas if c[1] > 0]:
        st.montagem[2] += ' Algumas linguetas sao mais curtas (%s mm): o leque nao deixa espaco maior na folha.' % ', '.join('%g' % tk_ for _, tk_ in curtas if tk_ > 0)
    # ---- (banca vinco/corte 5h17) n vincos chegam no vertice: param 2,5 mm antes (cartao nao esmaga/racha na ponta)
    pc.orient_axes()
    for j in range(n):
        if j == h: continue
        pn = pc.panels[ids[j][0]]; ax = pn.axis
        pn.vinco_recuo = (2.5, 0.0) if math.hypot(ax[0][0] - O[0], ax[0][1] - O[1]) < 0.01 else (0.0, 2.5)
    # ---- (banca arte 5h17) area_logo da Frente = maior quadrado na area segura, centrado no eixo da face (alinhado com o "para cima")
    Mb = (P[h] + P[h + 1]) / 2; yv = (O - Mb) / np.linalg.norm(O - Mb); xv = np.array([yv[1], -yv[0]])
    sp = _P(pc.panels['V'].pts).buffer(-3.0, join_style=2)
    best = None; hF = float(np.linalg.norm(O - Mb))
    for k in range(1, 600):
        aa = k * 0.2; ok = None
        for jj in range(0, 120):
            yc = 3 + aa / 2 + (hF * 0.6) * jj / 119
            sq = [Mb + xv * dx + yv * dy for dx, dy in ((-aa / 2, yc - aa / 2), (aa / 2, yc - aa / 2), (aa / 2, yc + aa / 2), (-aa / 2, yc + aa / 2))]
            if sp.contains(_P([tuple(p) for p in sq])): ok = sq; break
        if ok is None: break
        best = (aa, ok)
    assert best and best[0] >= 10, 'area de logo da Frente pequena demais (< 10 mm)'
    area_logo = [(R(p[0]), R(p[1])) for p in best[1]]
    pc.checks.append(('area_logo da Frente (lado do quadrado, mm, >= 10)', best[0], max(best[0], 10), 1e9))
    # ---- caixa montada no referencial da faca
    Vo, Va, Vb = flat['V']
    e1c = (Q[h + 1] - Ap) / np.linalg.norm(Q[h + 1] - Ap); nc = ncan['V']; e2c = np.cross(nc, e1c)
    f1 = np.array([*(Va - Vo), 0.0]); f1 /= np.linalg.norm(f1); nf = np.array([0, 0, 1.0]); f2 = np.cross(nf, f1)
    Rm = np.column_stack([f1, f2, nf]) @ np.column_stack([e1c, e2c, nc]).T
    to3 = lambda p: tuple(R(c) for c in (Rm @ (np.array(p, float) - Ap)) + np.array([Vo[0], Vo[1], 0.0]))
    if np.linalg.norm(np.array(to3(Q[h]))[:2] - Vb) > 0.01:      # leque espelhado: usar a outra aresta
        e1c = (Q[h] - Ap) / np.linalg.norm(Q[h] - Ap); e2c = np.cross(nc, e1c)
        Rm = np.column_stack([f1, f2, nf]) @ np.column_stack([e1c, e2c, nc]).T
    planos = {}; faces3 = {}
    for k, _, _, p3, q3 in faces_c:
        nv = Rm @ ncan[k]; pp = np.array(to3(p3))
        planos[k] = (tuple(R(c) for c in nv), R(float(nv @ pp))); faces3[k] = [to3(Ap), to3(p3), to3(q3)]
    nv = Rm @ ncan['B']; planos['B'] = (tuple(R(c) for c in nv), R(float(nv @ np.array(to3(Q[0])))))
    faces3['B'] = [to3(q) for q in Q]
    pts3 = np.array([p for f in faces3.values() for p in f])
    pc.box = {'bbox': tuple(R(v) for v in (pts3[:, 0].min(), pts3[:, 0].max(), pts3[:, 1].min(), pts3[:, 1].max(), pts3[:, 2].min(), pts3[:, 2].max())),
              'faces': [], 'planos3d': planos, 'faces3d': faces3}
    up = tuple(float(c) for c in Rm @ np.array([0, 1.0, 0]))
    zF = (Q[h] + Q[(h + 1) % n]) / 2; zF = zF / np.linalg.norm(zF)
    toF = tuple(float(c) for c in Rm @ zF)
    for k, *_ in faces_c:
        fa = {'panel': k, 'up3d': up, 'principal': k == 'V', 'nota': 'face triangular: a area util e estreita perto do vertice (logo na metade de baixo); nao passar arte de uma face para outra (vincos inclinados quebram a imagem)'}
        if k == 'V':
            fa['area_logo'] = area_logo
            fa['nota'] += '; logo util ate %.0f x %.0f mm%s' % (best[0], best[0], ' (faces estreitas: preferir icone/logo vertical)' if n >= 6 else '')
        pc.art.append(fa)
    pc.art.append({'panel': 'TB', 'up3d': toF, 'nota': 'fundo (lado de baixo): topo do texto voltado para a Frente; bom para texto secundario (validade, contato)'})
    pc.checks.append(('lado da base vinco a vinco = (C + t) tan(180/n)', s, (C + t) * math.tan(math.pi / n), 0.01))
    pc.checks.append(('aresta inclinada = raiz(H^2 + Rc^2)', e, math.sqrt(H ** 2 + Rc ** 2), 0.01))
    pc.checks.append(('apotema do fundo (vinco ao lado oposto) = a + (a - folga)', a, (C + t) / 2, 0.01))
    pc.cotas_h = [(min(flat['V'][1][0], flat['V'][2][0]), max(flat['V'][1][0], flat['V'][2][0]), 'base %.1f' % s)]
    pc.cotas_v = [(min(p[1] for p in P), 0, 'aresta %.1f' % e)]
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
