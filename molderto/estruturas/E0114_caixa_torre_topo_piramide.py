# -*- coding: utf-8 -*-
"""E0114 - Caixa torre com topo em piramide (cone-top / pyramid top box). Cartao.
Corpo de 4 paineis colado (tubo, igual E0002/E0005) com um TRIANGULO no topo de cada parede: os 4 triangulos fecham
em piramide e sao presos por uma FITA passada pelos 4 furos perto do vertice (laco). Fundo automatico (ECMA A60, padrao)
ou encaixado (ECMA A20). C x L = medida interna da base; A = altura interna do corpo (do piso ate a base do telhado);
topo = altura do telhado (da base ao vertice; auto = 0,6 x maior lado).
Uso: python E0114_caixa_torre_topo_piramide.py C L A [t] [--var fundo=automatico|encaixado] [--var topo=auto|mm]
     [--var visor=nao|retangular|redondo] [--var trava=sim|nao]"""
import math
import numpy as np
from molderto import Structure, Piece, R, fillet, cli, circle
from molderto_pecas import corpo_tubo, fecho_tampa, visor as add_visor

CODE, SLUG = 'E0114', 'caixa_torre_topo_piramide'
SIZES = [(50, 50, 50), (70, 70, 80), (100, 100, 110)]


def _nrm(v):
    v = np.array(v, float); return v / np.linalg.norm(v)


def _fundo_auto(pc, xs, Wc, Wl, L, t, yh):
    """Fundo automatico (crash lock) identico ao da E0005 aprovada."""
    ec = R(max(5, min(15, 0.18 * L))); ov = R(max(6, 0.08 * L))
    dl = R(L / 2 + ec); dsh = R(L / 2 - ec + ov); ds = R(L / 2 - ec)
    for pid, xa, xb in (('FV', xs[0], xs[1]), ('FF', xs[2], xs[3])):
        xm = (xa + xb) / 2
        p = [(xa, yh)] + ([(xa, 0.0)] if pid == 'FF' else []) + [(xa + 0.5, yh - dl), (xm - 0.4, yh - dl), (xm - 0.4, yh - dsh), (xb - 0.5, yh - dsh), (xb, 0.0), (xb, yh)]
        n = len(p)
        pc.add(pid, 'Fundo (aba grande)', 'Bottom main flap', 'flap', fillet(p, {n - 6: 2, n - 5: 2, n - 4: 1.5, n - 3: 2}), 'V' if pid == 'FV' else 'F', [(xa, yh), (xb, yh)], 90)
    for sid, xc, W, tgt in (('LE', xs[1], Wl, 'FV'), ('LD', xs[3], R(xs[4] - xs[3]), 'FF')):
        tri = [(0, 0), (W - 0.5, 0), (W - 0.5 - ds, ds), (ds, ds)]
        tab = [(0, 0), (ds, ds), (0.45 * ds, ds), (max(2.0, 0.18 * ds), 0.45 * ds)]
        M = lambda pts: [(R(xc + u), R(-v)) for u, v in pts]
        pc.add('FT' + sid, 'Fundo (lateral)', 'Bottom side flap', 'flap', M(tri), sid, [(xc, 0.0), (R(xc + W - 0.5), 0.0)], 90)
        tp = M(tab)
        pc.add('FC' + sid, 'Cola', 'Glue tab', 'glue', tp, 'FT' + sid, [(xc, 0.0), (R(xc + ds), R(-ds))], 0)
        rec = [(R(xc - v), R(yh - u)) for u, v in tab]
        pc.glue.append({'panel': 'FC' + sid, 'target': tgt, 'poly': tp, 'lado': 'verso', 'recebe': rec, 'angulo_achatada': -180,
                        'nota': 'cola no VERSO (lado sem impressao) da abinha; ela gruda no lado impresso da aba grande vizinha, na area "recebe cola" (sem tinta, verniz ou laminacao ali). Dobra da diagonal: 0 grau com a caixa armada, 180 graus achatada.'})
        pc.no_art.append({'poly': tp, 'motivo': 'cola', 'tipo': 'proibido'}); pc.no_art.append({'poly': rec, 'motivo': 'recebe cola (sem tinta/verniz/laminacao)', 'tipo': 'proibido'})
    pc.so_cor += ['FV', 'FF', 'FTLE', 'FTLD']
    pc.checks.append(('fundo auto: abas grandes longa + curta = L + trespasse', dl + dsh, L + ov, 0.01))
    return {'dl': dl, 'dsh': dsh}


def build(C, L, A, t=0.4, fundo='automatico', topo='auto', visor='nao', trava='sim'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert fundo in ('automatico', 'encaixado') and visor in ('nao', 'retangular', 'redondo') and trava in ('sim', 'nao')
    assert 40 <= min(C, L) and max(C, L) <= 200 and max(C, L) <= 2 * min(C, L), 'C e L de 40 a 200 mm (proporcao ate 2:1)'
    if fundo == 'automatico':
        assert L <= C and A >= 0.75 * L + 10, 'fundo automatico: L <= C e A >= 0,75 L + 10 (o fundo dobra para dentro do corpo); para L > C use fundo=encaixado'
    else:
        assert A >= max(40, 0.35 * L + 5 + 10), 'fundo encaixado: A >= 40 mm e maior que a lingueta + 10'
    P = R(min(max(0.6 * max(C, L), 25.0), 150.0)) if topo == 'auto' else R(float(topo))
    Hh = R(A + 2 * t)                      # piso (1 camada + 1 de aba de po/trespasse) + corpo ate a base do telhado
    st = Structure(CODE, SLUG, 'Caixa torre com topo em pirâmide (fecho de fita)', 'Pyramid top box (ribbon closure)', 'Formatos especiais',
                   'cone-top / pyramid top: corpo colado de 4 paineis + telhado de 4 triangulos (um no topo de cada parede) preso por fita nos 4 furos do vertice; fundo ' +
                   ('automatico ECMA A60' if fundo == 'automatico' else 'encaixado ECMA A20'),
                   {'C': C, 'L': L, 'A': A, 'topo': P}, t, 'Cartao duplex/triplex 300 a 350 g; fita de cetim de 6 a 10 mm (cerca de 4 x C + 30 cm)',
                   {'fundo': fundo, 'topo': topo, 'visor': visor, 'trava': trava}, [])
    pc = Piece('caixa', 'Caixa', 'Box')
    if fundo == 'automatico':
        yh = R(t); lv = {'V': yh, 'F': yh, 'LE': 0.0, 'LD': 0.0}
    else:
        yh = 0.0; lv = {'V': 0.0, 'F': 0.0, 'LE': t, 'LD': t}
    tv = {k: Hh for k in ('V', 'LE', 'F', 'LD')}
    xs, Wc, Wl, G = corpo_tubo(pc, C, L, t, lv, tv, chanfro_base=2.0 if fundo == 'automatico' else None)
    fb = None
    if fundo == 'automatico':
        fb = _fundo_auto(pc, xs, Wc, Wl, L, t, yh)
    else:
        fb = fecho_tampa(pc, xs, Wc, Wl, C, L, t, 'V', 0.0, -1, '2', trava != 'nao', ('Fundo', 'Bottom'), (0, 0, -1))
    # ---------------- telhado: geometria 3D no referencial da dobra (Verso em z = 0, caixa para -z)
    Ap = np.array([Wc / 2, Hh + P, -Wl / 2])
    c00 = np.array([0, Hh, 0.0]); c10 = np.array([Wc, Hh, 0.0]); c11 = np.array([Wc, Hh, -Wl]); c01 = np.array([0, Hh, -Wl])
    cen = np.array([Wc / 2, Hh / 2, -Wl / 2])
    roof = {'V': (c00, c10), 'LE': (c10, c11), 'F': (c11, c01), 'LD': (c01, c00)}
    wall_n = {'V': np.array([0, 0, 1.0]), 'LE': np.array([1.0, 0, 0]), 'F': np.array([0, 0, -1.0]), 'LD': np.array([-1.0, 0, 0])}
    planos = {}; faces3 = {}; rn = {}
    for k, (a, b) in roof.items():
        n = _nrm(np.cross(b - a, Ap - a))
        if n @ ((a + b + Ap) / 3 - cen) < 0: n = -n
        rn[k] = n
        planos['T' + k] = (tuple(R(c) for c in n), R(float(n @ a)))
        faces3['T' + k] = [tuple(R(c) for c in p) for p in (a, b, Ap)]
    for k, n in wall_n.items():
        a, b = roof[k]
        planos[k] = (tuple(n), R(float(n @ a)))
        faces3[k] = [tuple(R(c) for c in p) for p in (np.array([a[0], 0, a[2]]), np.array([b[0], 0, b[2]]), b, a)]
    planos['B'] = ((0.0, -1.0, 0.0), 0.0)
    faces3['B'] = [(0, 0, 0), (R(Wc), 0, 0), (R(Wc), 0, R(-Wl)), (0, 0, R(-Wl))]
    # ---------------- triangulos na faca (base no vinco do topo, vertice sobre o meio da parede verdadeira)
    sl = {'V': math.hypot(P, Wl / 2), 'F': math.hypot(P, Wl / 2), 'LE': math.hypot(P, Wc / 2), 'LD': math.hypot(P, Wc / 2)}
    half = {'V': Wc / 2, 'F': Wc / 2, 'LE': Wl / 2, 'LD': Wl / 2}
    hv = R(max(0.22 * P, (3.0 + 6.0) * P / min(half.values())))   # queda vertical do vertice ate o centro dos furos (mesma altura nas 4 faces)
    assert hv <= 0.45 * P, 'telhado estreito/alto demais para os furos da fita (aumente C/L ou diminua o topo)'
    rf = 2.5 if min(C, L) < 60 else 3.0                             # furo Ø5 (fita 6 mm) ou Ø6 (fita 6 a 10 mm)
    up3 = {}; tri_pts = {}
    for i, k in enumerate(('V', 'LE', 'F', 'LD')):
        xa, xb = xs[i], xs[i + 1]
        xm = R(xa + half[k])                                        # LD: so Wl - t de largura; o vertice fica no meio da parede verdadeira
        s = R(sl[k])
        tri = fillet([(xa, Hh), (xb, Hh), (xm, R(Hh + s))], {2: 1.0})
        pc.add('T' + k, 'Telhado (%s)' % {'V': 'verso', 'LE': 'lateral esquerda', 'F': 'frente', 'LD': 'lateral direita'}[k],
               'Roof (%s)' % {'V': 'back', 'LE': 'left', 'F': 'front', 'LD': 'right'}[k], 'face', tri, k, [(xa, Hh), (xb, Hh)],
               R(math.degrees(math.acos(float(np.clip(wall_n[k] @ rn[k], -1, 1))))),
               cover=[(xa, Hh), (R(xa + 2 * half[k]), Hh), (xm, R(Hh + s))])   # cobertura: ponta cheia (a ponta arredondada R1 fica sob o laco) e LD com a largura da parede verdadeira (t a menos e a emenda do tubo)
        dk = R(hv * s / P)                                          # distancia do vertice ao centro do furo, na face
        cy = R(Hh + s - dk)
        pc.extra_cuts.append({'pts': circle(xm, cy, rf, 32), 'closed': True, 'nome': 'furo da fita Ø%g' % (2 * rf)})
        pc.no_art.append({'poly': circle(xm, cy, rf, 32), 'motivo': 'furo da fita', 'tipo': 'proibido'})
        yl = R(cy - rf - 5.0)                                       # (banca arte r1) zona do laco: do vertice ate 5 mm abaixo do furo, nas 4 faces
        wl_ = half[k] * (Hh + s - yl) / s
        pc.no_art.append({'poly': [(R(xm - wl_ - 0.5), yl), (R(xm + wl_ + 0.5), yl), (xm, R(Hh + s + 0.5))], 'tipo': 'evitar_texto',
                          'motivo': 'laco e fita (furo + ponta do telhado): so cor/padrao, sem texto nem logo'})
        larg = (xb - xa) * dk / s if k != 'LD' else 2 * half[k] * dk / s
        pc.checks.append(('furo da fita (%s): ponte ate a borda >= 3 mm' % k, R(min(larg / 2 - rf, 3.0)), 3.0, 0.01))
        up3[k] = _nrm(Ap - (roof[k][0] + roof[k][1]) / 2)
        tri_pts[k] = (xa, xb, xm, s)
    # ---------------- visor
    alogo_F = None
    if visor != 'nao':
        add_visor(pc, xs, yh, Hh, visor)
        vb = min(y for _, y in pc.extra_cuts[-1]['pts'])          # (banca arte r1) logo na faixa larga ABAIXO do visor
        y0l, y1l = R(yh + 3.0), R(vb - 3.0)
        if y1l - y0l >= 8:
            alogo_F = [(R(xs[2] + 3), y0l), (R(xs[3] - 3), y0l), (R(xs[3] - 3), y1l), (R(xs[2] + 3), y1l)]
        else:
            st.params.setdefault('avisos', []).append('Com visor a faixa da logo abaixo da janela fica baixa (< 8 mm): use a logo no telhado da Frente ou numa lateral.')
    # ---------------- arte
    for k in ('F', 'V', 'LE', 'LD'):
        pc.art.append({'panel': k, 'up3d': (0, 1, 0), 'principal': k == 'F', **({'area_logo': alogo_F} if (k == 'F' and alogo_F) else {}),
                       **({'nota': 'FRENTE = face principal da logo; texto de pe'} if k == 'F' else {})})
    for k in ('F', 'V', 'LE', 'LD'):
        pc.art.append({'panel': 'T' + k, 'up3d': tuple(float(c) for c in up3[k]),
                       'nota': 'telhado triangular: topo da arte no vertice; furo da fita perto da ponta (sem texto ali); a fita e o laco cobrem a ponta'})
    if fundo == 'automatico':
        pass
    # ---------------- montagem virtual (planos) e bounding
    pts3 = np.array([p for f in faces3.values() for p in f])
    pc.box = {'bbox': tuple(R(v) for v in (pts3[:, 0].min(), pts3[:, 0].max(), pts3[:, 1].min(), pts3[:, 1].max(), pts3[:, 2].min(), pts3[:, 2].max())),
              'faces': [], 'planos3d': planos, 'faces3d': faces3}
    # ---------------- conferencias
    gap = []
    for i in range(4):
        ka, kb = ('V', 'LE', 'F', 'LD')[i], ('V', 'LE', 'F', 'LD')[(i + 1) % 4]
        if i == 3: continue
        _, xb, xm, s = tri_pts[ka]; xa2, _, xm2, s2 = tri_pts[kb]
        ba = math.degrees(math.atan2(s, xb - xm)); bb = math.degrees(math.atan2(s2, xm2 - xa2))
        gap.append(R(180 - ba - bb))
    pc.checks.append(('V entre triangulos vizinhos >= 25 graus (refugo sai em faca de aco)', R(min(min(gap), 25.0)), 25.0, 0.01))
    pc.checks.append(('aresta do telhado igual nas 2 faces vizinhas (V x LE)', R(math.hypot(sl['V'], Wc / 2)), R(math.hypot(sl['LE'], Wl / 2)), 0.02))
    pc.checks.append(('altura vinco a vinco do corpo = A + 2t (+ t do fundo automatico)', R(Hh - yh), R(A + 2 * t - yh), 0.01))
    pc.checks.append(('vertice do telhado na altura do topo: raiz(s^2 - (L+t)^2/4) = topo', R(math.sqrt(sl['V'] ** 2 - (Wl / 2) ** 2)), P, 0.02))
    pc.cotas_h = [(-G, 0, '%g' % G), (0, xs[1], '%g' % Wc), (xs[1], xs[2], '%g' % Wl), (xs[2], xs[3], '%g' % Wc), (xs[3], xs[4], '%g' % R(xs[4] - xs[3]))]
    yb0 = -(fb['dl'] - yh) if fundo == 'automatico' else -(fb['Dl'] + fb['Tk'])
    pc.cotas_v = [(R(yb0), 0, '%g' % R(-yb0)), (0, Hh, '%g' % Hh), (Hh, R(Hh + sl['V']), '%g' % R(sl['V'])), ]
    # (banca corte/vinco r1) o vinco vertical de canto para 1 mm antes da raiz do V entre os triangulos (nao inicia rasgo ao dobrar o telhado)
    pc.orient_axes()
    for k in ('LE', 'F', 'LD'):
        ax = pc.panels[k].axis
        pc.panels[k].vinco_recuo = (0.0, 1.0) if ax[1][1] > ax[0][1] else (1.0, 0.0)
    st.pieces.append(pc)
    fit = R(4 * max(C, L) + 300)
    st.params['fita'] = {'furo_mm': 2 * rf, 'largura_fita_mm': '6' if rf < 3 else '6 a 10', 'comprimento_sugerido_mm': fit,
                         'queda_do_vertice_mm': hv, 'nota': 'os 4 furos ficam na MESMA altura (%g mm abaixo do vertice) com a caixa fechada' % hv}
    st.params['altura_total_mm'] = R(Hh + P + t)
    st.params['dimensoes_externas_mm'] = [R(C + 2 * t), R(L + 2 * t), R(Hh + P + t)]
    passos = ['Fibra do cartao na horizontal. Vincar todas as linhas azuis (as 4 bases dos triangulos inclusive).']
    if fundo == 'automatico':
        passos += ['Fundo automatico: dobrar as 4 abas do fundo para dentro, voltar as 2 abinhas pelas diagonais, passar cola no verso delas (verde) e na aba de cola lateral; fechar o corpo achatado (a aba lateral gruda por dentro da Lateral direita). Secar achatada.',
                   'Abrir o corpo: o fundo arma sozinho.']
    else:
        passos += ['Passar cola na aba de cola e fechar o corpo: a aba gruda por dentro da Lateral direita. Secar.',
                   'Fundo: dobrar as 2 abas de po para dentro, depois o fundo, e encaixar a lingueta por dentro da Frente.']
    passos += ['Colocar o produto.',
               'Telhado: dobrar os 4 triangulos para dentro ate as pontas se encontrarem no alto (primeiro as laterais, depois frente e verso).',
               'Passar a fita pelos 4 furos em sequencia (entra por fora num furo, sai por dentro pelo furo seguinte, e assim por diante); as 2 pontas saem por fora, lado a lado; puxar ate fechar a piramide e dar o laco em cima. Para abrir, e so desfazer o laco.']
    st.montagem = passos
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
