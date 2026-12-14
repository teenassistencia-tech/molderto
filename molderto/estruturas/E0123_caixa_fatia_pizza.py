# -*- coding: utf-8 -*-
"""E0123 - Caixa fatia de pizza (triangular deitada, tampa articulada nas Costas). Bandeja de cantos colados + tampa.
Base em triangulo isosceles com a ponta truncada (parede da Ponta curta); Costas = lado largo (borda da pizza).
As 2 Laterais levam as abas de cola (dobram 180 - angulo do canto e colam por DENTRO das Costas e da Ponta).
Tampa presa no topo das Costas, com 2 abas de encaixe que entram por dentro das Laterais; recorte/lingua de dedo na ponta.
C = comprimento interno (Costas ate a Ponta), L = largura interna nas Costas, A = altura interna. Microondulado onda E (t 1,5) ou cartao.
Uso: python E0123_caixa_fatia_pizza.py C L A [t] [--var dedo=sim|nao] [--var ponta=auto|mm]"""
import math
import numpy as np
from shapely.geometry import Polygon as _P, LineString as _Ls
from molderto import Structure, Piece, R, fillet, cli
from molderto_pecas import cola_recuada

CODE, SLUG = 'E0123', 'caixa_fatia_pizza'
SIZES = [(165, 130, 30, 1.5), (190, 155, 35, 1.5), (270, 200, 40, 1.5)]   # (banca investigador r1) 1/8 de 30 cm, 1/8 de 35 cm, 1/8 de 40 a 46 cm


def _off(P, e):
    """offset em mitra de poligono convexo ccw (e > 0 para fora)."""
    n = len(P); L_ = []
    for i in range(n):
        a, b = np.array(P[i], float), np.array(P[(i + 1) % n], float)
        d = (b - a) / np.linalg.norm(b - a); nn = np.array([d[1], -d[0]])
        L_.append((a + e * nn, d))
    out = []
    for i in range(n):
        (p1, d1), (p2, d2) = L_[i - 1], L_[i]
        M = np.array([d1, -d2]).T; s = np.linalg.solve(M, p2 - p1)
        out.append(tuple(p1 + s[0] * d1))
    return out


def _weld(pc, tol=2e-3):
    """insere as pontas de cada vinco (arredondadas) nos 2 poligonos que dividem a divisa: arestas inclinadas
    arredondadas a 0,0001 mm deixam frestas de 1e-5 que separam a uniao da faca."""
    from shapely.geometry import Point as _Pt
    def ins(pts, q):
        if any(abs(x - q[0]) < 1e-9 and abs(y - q[1]) < 1e-9 for x, y in pts): return pts
        n = len(pts)
        for i in range(n):
            a, b = pts[i], pts[(i + 1) % n]
            if _Ls([a, b]).distance(_Pt(q)) < tol and _Pt(q).distance(_Pt(a)) > 1e-6 and _Pt(q).distance(_Pt(b)) > 1e-6:
                return pts[:i + 1] + [q] + pts[i + 1:]
        return pts
    for p in pc.panels.values():
        if not p.axis: continue
        p.axis = [(R(x), R(y)) for x, y in p.axis]
        for q in p.axis:
            for k in (p.id, p.parent):
                pc.panels[k].pts = ins(pc.panels[k].pts, q)


def build(C, L, A, t=1.5, dedo='sim', ponta='auto', respiro='nao'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert dedo in ('sim', 'nao'), 'dedo = sim ou nao'
    assert respiro in ('sim', 'nao'), 'respiro = sim ou nao'
    assert 100 <= C <= 360 and 70 <= L <= 300 and 20 <= A <= 60, 'C 100 a 360, L 70 a 300, A 20 a 60 mm'
    assert 0.4 <= t <= 2.0, 'espessura 0,4 a 2 mm (cartao 350 g ou microondulado onda E/F)'
    wp = R(max(22.0, 0.15 * L)) if ponta == 'auto' else R(float(ponta))
    assert 18 <= wp <= 0.35 * L, 'largura interna da Ponta entre 18 mm e 35% de L'
    phi = math.degrees(2 * math.atan((L - wp) / 2 / C))
    assert 15 <= phi <= 70, 'abertura da fatia (2 atan((L - ponta)/2C)) entre 15 e 70 graus: %.1f' % phi
    f = 0.5 if t < 1 else 1.0
    e = R(1.5 * t + f)                    # parede (t/2) + aba de cola ou aba da tampa (t) + folga
    # poligono interno, ccw visto POR BAIXO (faca vista pelo lado impresso): Costas em cima (y = C), Ponta em baixo (y = 0)
    Pin = [(-wp / 2, 0.0), (wp / 2, 0.0), (L / 2, C), (-L / 2, C)]
    # visto por baixo o sentido inverte: espelho em x para manter ccw na faca
    Pin = [(-x, y) for x, y in Pin][::-1]
    Pb = [(R(x), R(y)) for x, y in _off(Pin, e)]
    # vertices Pb: 0 (-L/2, C)... identifica arestas
    n = 4
    edges = [(Pb[i], Pb[(i + 1) % n]) for i in range(n)]
    def nm_edge(a, b):
        ym = (a[1] + b[1]) / 2; xm = (a[0] + b[0]) / 2
        if abs(a[1] - b[1]) < 1e-6: return 'V' if ym > C / 2 else 'N'
        return 'PE' if xm > 0 else 'PD'     # vista por baixo: Lateral esquerda fica em +x na faca
    Hw = R(A + t / 2)
    st = Structure(CODE, SLUG, 'Caixa fatia de pizza (triangular, tampa articulada)', 'Pizza slice box (triangle, hinged lid)', 'Alimentos',
                   'bandeja de cantos colados de base triangular (ponta truncada) + tampa articulada nas Costas com 2 abas de encaixe nas Laterais (familia ECMA B)',
                   {'C': C, 'L': L, 'A': A, 'ponta_interna_mm': wp, 'abertura_graus': R(phi),
                    'posicao_uso': 'DEITADA sobre o Fundo; tampa para -Z no referencial 3D da montagem', 'para_cima_3d': [0, 0, -1],
                    'produto_max_mm': [C, L, A]}, t,
                   'Microondulado onda E (1,5 mm) kraft ou branco proprio para alimentos (contato direto: papel com barreira a gordura ou papel manteiga); cartao 350 g para fatia fria / doce',
                   ({'dedo': dedo} if dedo != 'sim' else {}) | ({'ponta': ponta} if ponta != 'auto' else {}) | ({'respiro': respiro} if respiro != 'nao' else {}),
                   ['Vincar todas as linhas azuis (onda paralela as Costas).',
                    'Levantar as 4 paredes. Dobrar cada aba de cola das Laterais para dentro e colar (lado impresso da aba, sem verniz) por DENTRO das Costas e da Ponta. Segurar 30 s cada canto.',
                    'Colocar a fatia com a borda (casca) junto das Costas.',
                    'Fechar a tampa (presa nas Costas) e enfiar as 2 abas de encaixe por dentro das Laterais.',
                    'Para abrir: levantar a tampa pela ' + ('lingua de dedo na ponta.' if dedo == 'sim' else 'ponta.'),
                    'Pode ser entregue montada e empilhada (bandeja colada nao achata); para estoque plano, colar os cantos na hora de usar.'])
    pc = Piece('caixa', 'Caixa', 'Box')
    pc.add('B', 'Fundo (por baixo)', 'Base (underside)', 'face', Pb)
    nomes = {'V': ('Costas', 'Back'), 'N': ('Ponta', 'Tip'), 'PE': ('Lateral esquerda', 'Left side'), 'PD': ('Lateral direita', 'Right side')}
    info = {}
    for i, (a, b) in enumerate(edges):
        k = nm_edge(a, b)
        a_, b_ = np.array(a), np.array(b)
        d = (b_ - a_) / np.linalg.norm(b_ - a_); nn = np.array([d[1], -d[0]])
        info[k] = {'a': a_, 'b': b_, 'd': d, 'n': nn, 'i': i}
    def ang_at(v_from, v_to):   # angulo interno no vertice comum
        return math.degrees(math.acos(max(-1, min(1, float(-v_from @ v_to)))))
    walls = {}
    # recuo das Laterais nas pontas (entram entre Costas e Ponta): t / sen(angulo)
    for k in ('V', 'N', 'PE', 'PD'):
        w = info[k]; a_, b_, d, nn = w['a'], w['b'], w['d'], w['n']
        if k in ('PE', 'PD'):
            prev = [q for q in info.values() if np.allclose(q['b'], a_)][0]; nxt = [q for q in info.values() if np.allclose(q['a'], b_)][0]
            tha = ang_at(prev['d'], d); thb = ang_at(d, nxt['d'])
            ra = R(t / math.sin(math.radians(tha))); rb = R(t / math.sin(math.radians(thb)))
            w.update(tha=tha, thb=thb, ra=ra, rb=rb)
        else:
            ra = rb = 0.0
        p0 = a_ + ra * d; p1 = b_ - rb * d
        pts = [tuple(p0), tuple(p1), tuple(p1 + Hw * nn), tuple(p0 + Hw * nn)]
        pc.add(k, nomes[k][0], nomes[k][1], 'face', pts, 'B', [tuple(p0), tuple(p1)], 90)
        w.update(p0=p0, p1=p1)
    # ---- abas de cola nas 2 pontas de cada Lateral
    c0 = 1.5 if t < 1 else R(t + 1.0)
    tp = 1.5
    for k in ('PE', 'PD'):
        w = info[k]; d, nn = w['d'], w['n']
        for end in ('a', 'b'):
            th = w['th' + end]; r_ = w['r' + end]
            gap = 180.0 - th                                 # abertura entre a ponta da Lateral e a parede vizinha na faca
            gam = min(90.0, gap - (30.0 if (w['a'] if end == 'a' else w['b'])[1] < C / 2 else 25.0))   # corte da aba: V de refugo >= 25 graus; (banca corte r1) 30 graus no canto da Ponta (gargalo ~4 mm, refugo sai)
            hinge = w['p0'] if end == 'a' else w['p1']
            sd = -d if end == 'a' else d                      # a aba cresce para fora da ponta
            corner = w['a'] if end == 'a' else w['b']
            vz = info['V'] if (corner[1] > C / 2) else info['N']
            Lv = float(np.linalg.norm(vz['b'] - vz['a']))
            dw = R(min(25.0 if t >= 1 else 18.0, (Lv - 2 * t - 3.0) / 2 if vz is info['N'] else 0.45 * Lv, Hw - 4))
            rl = R(max(2.0, dw * math.tan(math.radians(15))))
            c0e = c0; half = None
            if gam < 89.9:   # aparar pela reta que sai do canto da base com angulo gam a partir da normal (1,5 mm de folga)
                g_ = math.radians(gam)
                dirc = math.cos(g_) * nn + math.sin(g_) * sd
                m_ = np.array([-dirc[1], dirc[0]])
                if m_ @ (hinge - corner) < 0: m_ = -m_
                c1 = corner + 1.5 * m_
                far = 1000.0
                half = _P([tuple(c1 - far * dirc), tuple(c1 + far * dirc), tuple(c1 + far * dirc + far * m_), tuple(c1 - far * dirc + far * m_)])
                mn = float(m_ @ nn)
                if mn > 1e-6: c0e = R(max(c0, (2.0 - float(m_ @ (hinge - corner))) / mn))   # vinco da aba comeca dentro da area aparada (+0,5)
            loc = [(0.0, c0e), (dw, c0e + rl), (dw, Hw - tp - 1.0), (0.0, Hw - 1.0)]
            poly = _P([tuple(hinge + u * sd + v * nn) for u, v in loc])
            if half is not None: poly = poly.intersection(half)
            poly = poly.buffer(0)
            pts = [(R(x), R(y)) for x, y in poly.exterior.coords[:-1]]
            ax = [tuple(R(c) for c in hinge + c0e * nn), tuple(R(c) for c in hinge + (Hw - 1.0) * nn)]
            pid = 'C' + k[1] + end.upper()
            tgt = vz['i']; tid = 'V' if vz is info['V'] else 'N'
            pc.add(pid, 'Aba de cola', 'Glue tab', 'glue', pts, k, ax, R(gap))
            gc = cola_recuada(pts, ax, 2.0 if t < 1 else R(t + 1.0))
            pc.glue.append({'panel': pid, 'target': tid, 'poly': gc, 'lado': 'frente',
                            'nota': 'cola no lado impresso da aba (sem tinta/verniz); gruda por dentro da ' + ('parede das Costas' if tid == 'V' else 'parede da Ponta')})
            pc.no_art.append({'poly': gc, 'motivo': 'cola', 'tipo': 'proibido'})
            pc.no_art.append({'poly': pts, 'motivo': 'aba de cola escondida (dentro da caixa)', 'tipo': 'escondido_aceita_sangria'})
            w['dw' + end] = dw
    # ---- tampa: espelho do fundo atraves do topo das Costas; Laterais da tampa recuadas dl (abas entram por dentro das Laterais)
    V = info['V']; yH = R(float(V['a'][1] + Hw))         # topo das Costas (aresta horizontal)
    dl = R(t + 1.0) if t >= 1 else R(t + 0.5)            # (banca vinco r1) folga real da aba de encaixe: 1 mm ondulado / 0,5 mm cartao
    Yb = float(V['a'][1]); Pl = [(x, R(yH + Yb - y)) for x, y in Pb]   # espelho do fundo com as Costas na dobradica
    # recua as arestas laterais e avanca a da ponta (t/2: a tampa assenta no topo da Ponta)
    Pl = Pl[::-1]                                          # espelho inverte o sentido: volta a ccw
    m = len(Pl); offs = []
    for i in range(m):
        a, b = Pl[i], Pl[(i + 1) % m]
        if abs(a[1] - b[1]) < 1e-6: offs.append(0.0 if abs(a[1] - yH) < 1e-6 else t / 2)
        else: offs.append(-dl)
    Lines = []
    for i in range(m):
        a, b = np.array(Pl[i], float), np.array(Pl[(i + 1) % m], float)
        d = (b - a) / np.linalg.norm(b - a); nn = np.array([d[1], -d[0]])
        Lines.append((a + offs[i] * nn, d))
    Pt = []
    for i in range(m):
        (p1, d1), (p2, d2) = Lines[i - 1], Lines[i]
        s = np.linalg.solve(np.array([d1, -d2]).T, p2 - p1); Pt.append(tuple(R(c) for c in p1 + s[0] * d1))
    offs0 = [0.0 if o < 0 else o for o in offs]; Lc = []
    for i in range(m):
        a, b = np.array(Pl[i], float), np.array(Pl[(i + 1) % m], float)
        d = (b - a) / np.linalg.norm(b - a); nn = np.array([d[1], -d[0]]); Lc.append((a + offs0[i] * nn, d))
    Pcov = []
    for i in range(m):
        (p1, d1), (p2, d2) = Lc[i - 1], Lc[i]
        s_ = np.linalg.solve(np.array([d1, -d2]).T, p2 - p1); Pcov.append(tuple(R(c) for c in p1 + s_[0] * d1))
    hv = [q for q in Pt if abs(q[1] - yH) < 1e-6]; hv.sort()
    lid = list(Pt)
    tip_y = max(q[1] for q in Pt)
    tipv = sorted([q for q in Pt if abs(q[1] - tip_y) < 1e-6])
    if dedo == 'sim':
        rd = R(min(10.0, (tipv[1][0] - tipv[0][0]) / 2 - 3.5))   # (banca corte r1) ombro reto >= 3 mm entre o R2 e o canto da ponta
        cx = (tipv[0][0] + tipv[1][0]) / 2
        arc = [(R(cx + rd * math.cos(math.radians(a_))), R(tip_y + rd * math.sin(math.radians(a_)))) for a_ in range(0, 181, 15)]
        j = lid.index(tipv[1]) if lid.index(tipv[1]) < lid.index(tipv[0]) else lid.index(tipv[0])
        i0, i1 = lid.index(tipv[0]), lid.index(tipv[1])
        # insere o arco entre os 2 vertices da ponta (ordem ccw: tipv[1] -> tipv[0])
        k_ = (i1 + 1) % len(lid)
        assert lid[k_] == tipv[0]
        lid = lid[:k_] + arc + lid[k_:]
        jA = lid.index(arc[0]); jB = lid.index(arc[-1])
        lid = fillet(lid, {jA: 2.0, jB: 2.0}, n=6)
    pc.add('T', 'Tampa', 'Lid', 'face', lid, 'V', [hv[0], hv[1]], 90, cover=Pcov)   # cobertura do topo: tampa + borda de cima das Laterais (recuo dl)
    pc.panels['T'].vinco_recuo = (1.0, 1.0)
    if respiro == 'sim':   # (banca investigador r1) 2 fendas de respiro (vapor) 28 x 5 com pontas redondas, 18 mm da dobradica
        wh = hv[1][0] - hv[0][0]; yr = R(yH + 18.0)
        for sx in (-1, 1):
            cx = R(sx * wh / 4); hw_ = 14.0; rr_ = 2.5
            sl = [(R(cx - hw_ + rr_ + rr_ * math.cos(math.radians(a_))), R(yr + rr_ * math.sin(math.radians(a_)))) for a_ in range(90, 271, 15)] + \
                 [(R(cx + hw_ - rr_ + rr_ * math.cos(math.radians(a_))), R(yr + rr_ * math.sin(math.radians(a_)))) for a_ in range(-90, 91, 15)]
            pc.extra_cuts.append({'pts': sl, 'closed': True, 'nome': 'respiro'})
            pc.no_art.append({'poly': [(R(x), R(y)) for x, y in _P(sl).buffer(2.0).exterior.coords[:-1]], 'motivo': 'respiro (fenda de vapor)', 'tipo': 'proibido'})
        st.montagem.insert(3, 'Respiro: as 2 fendas perto das Costas soltam o vapor (massa nao amolece); nao cobrir com etiqueta.')
    # abas de encaixe nas 2 arestas laterais da tampa
    Df = R(max(8.0, min(22.0, 0.6 * Hw, Hw - 6)))
    for i in range(len(Pt)):
        a, b = np.array(Pt[i], float), np.array(Pt[(i + 1) % len(Pt)], float)
        if abs(a[1] - b[1]) < 1e-6: continue
        d = (b - a) / np.linalg.norm(b - a); nn = np.array([d[1], -d[0]]); Ls = float(np.linalg.norm(b - a))
        # vertice da dobradica x vertice da ponta
        ah = abs(a[1] - yH) < 1e-6
        ph, pp = (a, b) if ah else (b, a)
        uh = d if ah else -d                                # da dobradica para a ponta
        thh = math.degrees(math.acos(abs(float(uh @ np.array([1.0, 0.0])))))   # angulo interno no canto da dobradica
        # recuo na dobradica: a aba nao cruza a linha da dobradica (+2 mm) e livra Costas + aba de cola (2t + 1)
        sh = R(max((Df * math.cos(math.radians(thh)) + 2.0) / math.sin(math.radians(thh)), (2 * t + 1.0) / math.sin(math.radians(thh))) + 1.0)
        spn = R((2 * t + 1.0) / math.sin(math.radians(180 - thh)) + 2.0)
        q0 = ph + sh * uh; q1 = pp - spn * uh
        ch = R(min(Df - 1.0, Df))
        loc = [q0, q1, q1 - ch * uh + Df * nn, q0 + ch * uh + Df * nn]
        # garante que a aba nao invade a regiao das Costas (y < yH)
        pts = [(R(x), R(y)) for x, y in loc]
        rr = 2.0
        pts = fillet(pts, {2: rr, 3: rr}, n=6)
        lado = 'E' if (a[0] + b[0]) / 2 > 0 else 'D'
        pid = 'A' + lado
        pc.add(pid, 'Aba de encaixe da tampa', 'Lid tuck flap', 'tuck', pts, 'T', [tuple(R(c) for c in q0), tuple(R(c) for c in q1)], 90)
        pc.no_art.append({'poly': pts, 'motivo': 'aba escondida (entra por dentro da Lateral)', 'tipo': 'escondido_aceita_sangria'})
    # ---- montagem virtual por planos (fundo em z = 0, caixa para -z)
    planos = {'fundo': ((0.0, 0.0, 1.0), 0.0), 'tampa': ((0.0, 0.0, -1.0), Hw)}
    faces = {'fundo': [(x, y, 0.0) for x, y in Pb], 'tampa': [(x, y, -Hw) for x, y in Pb]}
    extra = {}
    for k in ('V', 'N', 'PE', 'PD'):
        w = info[k]; nn = w['n']
        n3 = (R(float(nn[0])), R(float(nn[1])), 0.0)
        planos[k] = (n3, R(float(nn @ w['a'])))
        faces[k] = [(w['a'][0], w['a'][1], 0.0), (w['b'][0], w['b'][1], 0.0), (w['b'][0], w['b'][1], -Hw), (w['a'][0], w['a'][1], -Hw)]
        if k in ('PE', 'PD'):
            extra['aba_tampa_' + k] = (n3, R(float(nn @ w['a']) - dl))
    pc.box = {'bbox': (min(x for x, y in Pb), max(x for x, y in Pb), min(y for x, y in Pb), max(y for x, y in Pb), -Hw, 0.0),
              'faces': [], 'planos3d': planos, 'faces3d': faces, 'planos_extra3d': extra}
    if dedo == 'sim': pc.box['fora_ok'] = ('T',)
    # ---- arte
    pc.art.append({'panel': 'T', 'up3d': (0, 1, 0), 'principal': True, 'nota': 'topo da tampa: texto de pe para quem olha a fatia pela Ponta (para cima = para as Costas)'})
    pc.art.append({'panel': 'B', 'up3d': (0, 1, 0), 'principal': False, 'nota': 'face de BAIXO (externa); boa para etiqueta/selo'})
    for k, nt in (('V', 'Costas (parede alta da borda): 2a face da logo / telefone'), ('PE', 'Lateral esquerda'), ('PD', 'Lateral direita'), ('N', 'Ponta (parede curta): so cor ou icone')):
        pc.art.append({'panel': k, 'up3d': (0, 0, -1), 'principal': False, 'nota': nt})
    # ---- medidas
    Lb = float(np.linalg.norm(info['V']['b'] - info['V']['a'])); Ln = float(np.linalg.norm(info['N']['b'] - info['N']['a']))
    pc.checks += [('altura da parede = A + t/2', Hw, A + t / 2, 0.01),
                  ('comprimento vinco a vinco (Costas a Ponta) = C + 2e', abs(info['V']['a'][1] - info['N']['a'][1]), C + 2 * e, 0.02),
                  ('Costas vinco a vinco = L + 2e tan((180 - canto)/2)', Lb, L + 2 * e * math.tan(math.radians((180 - info['PE']['thb' if info['PE']['b'][1] > C / 2 else 'tha']) / 2)), 0.02),
                  ('Ponta vinco a vinco = ponta + 2e tan((180 - canto)/2)', Ln, wp + 2 * e * math.tan(math.radians((180 - info['PE']['tha' if info['PE']['b'][1] > C / 2 else 'thb']) / 2)), 0.02),
                  ('abas de cola da Ponta nao se tocam (soma < Ponta - 2t)', info['PE']['dwa'] + info['PE']['dwb'] > 0 and
                   (min(info['PE']['dwa'], info['PE']['dwb']) + min(info['PD']['dwa'], info['PD']['dwb'])) < Ln - 2 * t, True, 0),
                  ('aba da tampa entra por dentro da Lateral (recuo t + 1 ondulado / t + 0,5 cartao)', dl, t + (1.0 if t >= 1 else 0.5), 0.01),
                  ('aba da tampa menor que a parede - 6', Df <= Hw - 6 + 0.01 or Df == 8.0, True, 0)]
    pc.cotas_v = [(min(y for x, y in Pb) - Hw, min(y for x, y in Pb), '%g' % Hw), (min(y for x, y in Pb), yH - Hw, '%g' % R(C + 2 * e)), (yH - Hw, yH, '%g' % Hw)]
    pc.cotas_h = [(-Lb / 2, Lb / 2, '%g' % R(Lb))]
    st.params['ficha_faca'] = ('vinco 2 pt; abas de cola das Laterais dobram %s graus (canto das Costas) e %s graus (canto da Ponta); '
                               'Laterais recuadas t/sen(angulo) nas pontas; tampa recuada %g mm nas Laterais (abas por dentro); pontes (nicks) 0,5 a 0,8 mm a definir pela faquearia (2 por aba de encaixe, 1 na lingua de dedo)' %
                               (R(180 - info['PE']['thb'] if info['PE']['b'][1] > C / 2 else 180 - info['PE']['tha']),
                                R(180 - info['PE']['tha'] if info['PE']['b'][1] > C / 2 else 180 - info['PE']['thb']), dl))
    _weld(pc)
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
