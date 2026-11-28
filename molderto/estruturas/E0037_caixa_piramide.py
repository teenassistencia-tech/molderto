# -*- coding: utf-8 -*-
"""E0037 - Caixa piramide (base retangular ou quadrada, 4 faces triangulares) com fundo de tampa encaixada. Cartao.
As 4 faces saem em leque do vertice (uma peca so), aba de cola na ultima face; o fundo e uma tampa articulada no Verso
com lingueta que entra por dentro da Frente, e 2 abas de po nas laterais. C x L = base interna, A = altura interna (vertice).
Uso: python E0037_caixa_piramide.py C L A [t]"""
import math
import numpy as np
from molderto import Structure, Piece, R, fillet, cli, FOLGA
from molderto_pecas import cola_recuada

CODE, SLUG = 'E0037', 'caixa_piramide'
SIZES = [(60, 60, 60), (80, 80, 90), (110, 110, 120)]


def _rot2(v, a):
    c, s = math.cos(a), math.sin(a)
    return np.array([c * v[0] - s * v[1], s * v[0] + c * v[1]])


def build(C, L, A, t=0.4):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert 40 <= C <= 250 and 40 <= L <= 250 and 0.5 <= C / L <= 2 and A >= 0.45 * max(C, L) and A <= 2.5 * max(C, L), \
        'C e L de 40 a 250 (proporcao ate 2:1); A entre 0,45 x maior lado e 2,5 x maior lado'
    st = Structure(CODE, SLUG, 'Caixa piramide (4 faces)', 'Pyramid box', 'Formatos especiais',
                   'piramide de base retangular, faces em leque + fundo de tampa encaixada',
                   {'C': C, 'L': L, 'A': A}, t, 'Cartao duplex/triplex 300 a 350 g', {},
                   ['Fibra do cartao na horizontal. Vincar todas as linhas azuis (vincar bem as arestas inclinadas).',
                    'Passar cola na aba de cola (verde) e fechar o leque: a aba gruda por dentro do Verso, alinhada pela aresta. Deixar secar.',
                    'Fundo: dobrar as 2 abas de po das laterais para dentro, depois a tampa do fundo (sai do Verso), e enfiar a lingueta por dentro da Frente.',
                    'Para encher: abrir o fundo. Produto leve (ate ~200 g): bombons, lembrancas, joias.'])
    pc = Piece('caixa', 'Caixa', 'Box')
    Bc = R(C + t); Bl = R(L + t); H = R(A + t)
    # ---- piramide ideal (referencial canonico: base no plano y = 0, frente em z = +Bl/2)
    Q = {'VE': np.array([-Bc / 2, 0, -Bl / 2]), 'VD': np.array([Bc / 2, 0, -Bl / 2]),
         'FE': np.array([-Bc / 2, 0, Bl / 2]), 'FD': np.array([Bc / 2, 0, Bl / 2])}
    Ap = np.array([0.0, H, 0.0])
    # faces na ordem do leque (vistas por fora, da esquerda para a direita): Verso, Lateral esquerda, Frente, Lateral direita
    faces_c = [('V', 'Verso', 'Back', Q['VD'], Q['VE']), ('LE', 'Lateral esquerda', 'Left side', Q['VE'], Q['FE']),
               ('F', 'Frente', 'Front', Q['FE'], Q['FD']), ('LD', 'Lateral direita', 'Right side', Q['FD'], Q['VD'])]

    def nrm(a, b):
        n = np.cross(a - Ap, b - Ap); n /= np.linalg.norm(n)
        return n if n @ ((a + b) / 2 - np.array([0, H / 3, 0])) > 0 else -n
    ncan = {k: nrm(a, b) for k, _, _, a, b in faces_c}
    ncan['B'] = np.array([0.0, -1.0, 0.0])
    ang = lambda a, b: R(math.degrees(math.acos(float(np.clip(ncan[a] @ ncan[b], -1, 1)))))
    e = float(np.linalg.norm(Q['VE'] - Ap))           # aresta inclinada
    # ---- leque plano: vertice na origem, faces descendo
    th = {k: 2 * math.asin(float(np.linalg.norm(b - a)) / (2 * e)) for k, _, _, a, b in faces_c}
    tot = sum(th.values())
    assert tot < 2 * math.pi - 0.3, 'piramide achatada demais'
    d = _rot2(np.array([0.0, -1.0]), -tot / 2)          # primeira aresta (esquerda do Verso)
    O = np.array([0.0, 0.0]); P = [O + e * d]
    for k, *_ in faces_c:
        d = _rot2(d, th[k]); P.append(O + e * d)
    prev = None
    flat = {}
    for j, (k, pt, en, a, b) in enumerate(faces_c):
        tri = [tuple(O), tuple(P[j]), tuple(P[j + 1])]
        flat[k] = (O, P[j], P[j + 1])
        pc.add(k, pt, en, 'face', tri, prev, ([tuple(O), tuple(P[j])] if prev else None), ang(prev, k) if prev else 90)
        prev = k
    # ---- aba de cola na aresta direita da Lateral direita (vertice -> P4), gruda por dentro do Verso
    G = R(max(8, min(14, 0.12 * e)))
    u = (P[4] - O) / e; nrm_out = _rot2(u, -math.pi / 2)    # para fora do leque (lado direito da aresta)
    if nrm_out @ (P[3] - O) > 0: nrm_out = -nrm_out
    s0 = min(0.22 * e, G * (1 / math.sin(th['V']) - 0.9) + 2.0); s1 = e - 1.5   # (banca 27/11, vinco/corte) cola comeca o mais perto do vertice que cabe no Verso
    gp = [O + u * s0, O + u * s0 + nrm_out * G + u * G * 0.9, O + u * s1 + nrm_out * G - u * min(G * 0.6, 4), O + u * s1]
    # a aba pousa no Verso: a ponta de baixo nao pode passar da base do Verso (1,5 mm antes) -> corta paralelo a base rebatida
    u0 = (P[1] - P[0]) / np.linalg.norm(P[1] - P[0])             # base do Verso no leque
    beta = math.acos(float(np.clip((P[1] - P[0]) @ (O - P[0]) / (np.linalg.norm(P[1] - P[0]) * e), -1, 1)))   # angulo da base do Verso
    # no referencial da aresta: ponto a distancia b da aresta, para ficar 1,5 mm acima da base: along <= e - (b + 1.5)/tan(beta)... (aresta sai do canto da base)
    def lim(b): return e - (b + 1.5 / math.cos(beta)) / math.tan(beta) if beta < math.pi / 2 - 1e-6 else e - 1.5
    s1 = min(s1, lim(0.0) + 1.5 / math.tan(beta) if beta < math.pi / 2 - 1e-6 else s1)
    gp = [O + u * s0, O + u * s0 + nrm_out * G + u * G * 0.9, O + u * min(s1 - min(G * 0.6, 4), lim(G)) + nrm_out * G, O + u * s1]
    gp = [(R(p[0]), R(p[1])) for p in gp]
    axg = [gp[0], gp[3]]
    ld = pc.panels['LD'].pts                     # vertices da aba entram no poligono da Lateral direita (sem lasca de arredondamento)
    pc.panels['LD'].pts = [ld[0], ld[1], ld[2], gp[3], gp[0]]
    pc.add('COLA', 'Aba de cola', 'Glue flap', 'glue', gp, 'LD', axg, ang('LD', 'V'))
    gc = cola_recuada(gp, axg)
    pc.glue.append({'panel': 'COLA', 'target': 'V', 'poly': gc, 'lado': 'frente', 'nota': 'cola no lado impresso da aba; gruda por dentro do Verso, alinhada pela aresta'})
    pc.no_art.append({'poly': gc, 'motivo': 'cola', 'tipo': 'proibido'})
    # ---- fundo: tampa articulada na base do Verso, lingueta por dentro da Frente
    ef = R(t / 2 + FOLGA)

    def base_frame(k):
        o, a, b = flat[k]
        ux = (b - a) / np.linalg.norm(b - a); w = _rot2(ux, -math.pi / 2)
        if w @ (o - a) > 0: w = -w
        return a, b, ux, w                                   # w = para fora (longe do vertice)
    a, b, ux, w = base_frame('V')
    Wb = float(np.linalg.norm(b - a))                        # = Bc
    Dl = R(Bl - t)
    loc = lambda uu, vv: (R(a[0] + ux[0] * uu + w[0] * vv), R(a[1] + ux[1] * uu + w[1] * vv))
    lid = [loc(0, 0), loc(Wb, 0), loc(Wb - ef, 3.0), loc(Wb - ef, Dl), loc(ef, Dl), loc(ef, 3.0)]
    pc.add('TB', 'Fundo', 'Bottom', 'face', lid, 'V', [loc(0, 0), loc(Wb, 0)], ang('V', 'B'))
    # lingueta: encosta por dentro da Frente inclinada -> lados seguem as arestas da Frente (estreita para cima)
    sF = float(np.linalg.norm(Ap - (Q['FE'] + Q['FD']) / 2))     # apotema da Frente
    Tk = R(max(10, min(20, 0.3 * sF)))
    taper = (Bc / 2) / sF * Tk                                     # quanto a Frente estreita na altura Tk
    rk = min(0.5 * Tk, Wb * 0.15)
    tk = fillet([loc(ef, Dl), loc(Wb - ef, Dl), loc(Wb - ef - taper - 1.0, Dl + Tk), loc(ef + taper + 1.0, Dl + Tk)], {2: rk, 3: rk})
    pc.add('LG', 'Lingueta', 'Tuck flap', 'tuck', tk, 'TB', [loc(ef, Dl), loc(Wb - ef, Dl)], ang('B', 'F'))
    pc.no_art.append({'poly': tk, 'motivo': 'aba escondida (lingueta entra na caixa)', 'tipo': 'escondido_aceita_sangria'})
    # abas de po nas bases das laterais (deitam no plano da base, por dentro)
    for k in ('LE', 'LD'):
        a2, b2, ux2, w2 = base_frame(k)
        W2 = float(np.linalg.norm(b2 - a2))
        Dd = R(min(Bc / 2 - 2.0, (W2 - 8.0) / 2))   # topo da aba >= 8 mm (lados a 45 graus)
        nt = R(t + 1.0)
        l2 = lambda uu, vv: (R(a2[0] + ux2[0] * uu + w2[0] * vv), R(a2[1] + ux2[1] * uu + w2[1] * vv))
        dp = fillet([l2(0, 0), l2(W2, 0), l2(W2 - nt, nt), l2(W2 - nt - (Dd - nt), Dd), l2(nt + (Dd - nt), Dd), l2(nt, nt)], {3: 3.0, 4: 3.0})
        assert nt + (Dd - nt) < W2 - nt - (Dd - nt) - 3, 'aba de po sem topo'
        pc.add('AP' + k, 'Aba de po', 'Dust flap', 'dust', dp, k, [l2(0, 0), l2(W2, 0)], ang(k, 'B'))
        pc.no_art.append({'poly': dp, 'motivo': 'aba escondida (fica sob o fundo)', 'tipo': 'escondido_aceita_sangria'})
    # ---- caixa montada no referencial da faca (Verso plano em z = 0, caixa atras)
    Vo, Va, Vb = flat['V']
    e1c = (Q['VD'] - Ap) / np.linalg.norm(Q['VD'] - Ap); nc = ncan['V']; e2c = np.cross(nc, e1c)
    f1 = np.array([*(Va - Vo), 0.0]); f1 /= np.linalg.norm(f1); nf = np.array([0, 0, 1.0]); f2 = np.cross(nf, f1)
    Rm = np.column_stack([f1, f2, nf]) @ np.column_stack([e1c, e2c, nc]).T
    to3 = lambda p: tuple(R(c) for c in (Rm @ (np.array(p, float) - Ap)) + np.array([Vo[0], Vo[1], 0.0]))
    chk = np.array(to3(Q['VE']))[:2] - Vb
    assert np.linalg.norm(chk) < 0.01, 'leque espelhado (erro interno)'
    planos = {}; faces3 = {}
    for k, _, _, a3, b3 in faces_c:
        n = Rm @ ncan[k]; p = np.array(to3(a3))
        planos[k] = (tuple(R(c) for c in n), R(float(n @ p))); faces3[k] = [to3(Ap), to3(a3), to3(b3)]
    n = Rm @ ncan['B']; planos['B'] = (tuple(R(c) for c in n), R(float(n @ np.array(to3(Q['VE'])))))
    faces3['B'] = [to3(Q[q]) for q in ('VE', 'VD', 'FD', 'FE')]
    pts3 = np.array([p for f in faces3.values() for p in f])
    pc.box = {'bbox': tuple(R(v) for v in (pts3[:, 0].min(), pts3[:, 0].max(), pts3[:, 1].min(), pts3[:, 1].max(), pts3[:, 2].min(), pts3[:, 2].max())),
              'faces': [], 'planos3d': planos, 'faces3d': faces3}
    # ---- arte: 'para cima' = vertice
    up = tuple(float(c) for c in Rm @ np.array([0, 1.0, 0]))
    back = tuple(float(c) for c in Rm @ np.array([0, 0, -1.0]))
    for k in ('V', 'LE', 'F', 'LD'):
        pc.art.append({'panel': k, 'up3d': up, 'principal': k == 'F', 'nota': 'face triangular: a area util e estreita perto do vertice (logo na metade de baixo)'})
    pc.art.append({'panel': 'TB', 'up3d': tuple(-c for c in back), 'nota': 'fundo (lado de baixo): topo do texto voltado para a Frente (igual ao fundo da E0036)'})   # (banca 27/11, arte) sinal corrigido
    pc.checks.append(('base vinco a vinco = C + t', Wb, C + t, 0.01))
    pc.checks.append(('aresta inclinada = raiz(H^2 + (Bc^2 + Bl^2)/4)', e, math.sqrt(H ** 2 + (Bc ** 2 + Bl ** 2) / 4), 0.01))
    pc.checks.append(('fundo vinco a vinco ate a borda = L (folga t)', Dl, L, 0.01))
    pc.cotas_h = [(P[0][0], P[1][0], '%.1f' % Bc)]
    pc.cotas_v = [(min(p[1] for p in P), 0, 'aresta %.1f' % e)]
    # (28/11, revisao geral 27/11 - vinco) os vincos do leque chegam no vertice: param 2 mm antes (cartao racha na ponta), como a E0053
    pc.orient_axes()
    for k_ in [k for k, *_ in faces_c][1:]:
        ax_ = pc.panels[k_].axis
        pc.panels[k_].vinco_recuo = (2.0, 0.0) if math.hypot(ax_[0][0] - O[0], ax_[0][1] - O[1]) < 0.01 else (0.0, 2.0)
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
