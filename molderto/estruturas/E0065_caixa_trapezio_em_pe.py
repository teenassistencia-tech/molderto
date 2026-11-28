# -*- coding: utf-8 -*-
"""E0065 - Caixa trapezio EM PE (trapezoid tuck end box, upright), cartao.
Frente e Costas = trapezios isosceles (largos embaixo); Laterais = retangulos inclinados para dentro; corpo em LEQUE (4 paineis + aba de cola).
Topo estreito e fundo largo com tampa encaixada (familia ECMA A20, as duas tampas saem das Costas) e abas de po nas laterais.
C = largura interna da base (frente), L = profundidade interna, A = altura interna, topo = largura interna do topo em % de C (60 | 40 | 80).
Uso: doces, cosmeticos, perfume, lembrancinha, kit presente, cha.
Variacao fundo=123 (28/11 16h17): fundo 1-2-3 (snap lock) no lado largo, sem cola: 2 abas laterais + aba da Frente com boca + aba das Costas
com lingueta que passa pela boca e trava por cima da aba da Frente (ombros por baixo). O corpo em leque NAO achata, por isso nao ha fundo
automatico (crash lock exige colar o fundo com a caixa achatada na coladeira).
Uso: python E0065_caixa_trapezio_em_pe.py C L A [t] [--var topo=60|40|80] [--var visor=nao|retangular] [--var trava=sim|nao] [--var fundo=encaixado|123]"""
import math
import numpy as np
from shapely.geometry import Polygon, box as sbox
from molderto import Structure, Piece, R, rrect, cli
from molderto_pecas import fecho_tampa, cola_recuada

CODE, SLUG = 'E0065', 'caixa_trapezio_em_pe'
SIZES = [(70, 40, 90), (90, 50, 120), (120, 60, 160)]


class _M:
    """transformacao rigida 2D: global = o + Rot(th) * local"""
    def __init__(self, o, th):
        self.o = np.array(o, float); self.th = th
        c, s = math.cos(th), math.sin(th); self.Rm = np.array([[c, -s], [s, c]])

    def __call__(self, pts):
        return [(R(float(q[0])), R(float(q[1]))) for q in (self.o + (self.Rm @ np.array(p, float)) for p in pts)]

    def p(self, pt):
        return self([pt])[0]


def _costura(pc, tol=0.003):
    """Leque girado: o arredondamento (4 casas) tira vertices de cima da borda do vizinho e a uniao separa.
    Insere nos 2 lados os vertices do vizinho que caem sobre a borda (divisas ficam identicas, vertice a vertice)."""
    from shapely.geometry import Point, LineString
    ks = list(pc.panels)
    for _ in range(2):
        for a in ks:
            for b in ks:
                if a == b: continue
                A, B = pc.panels[a], pc.panels[b]
                if A.poly.distance(B.poly) > tol: continue
                pts = list(A.pts)
                for q in B.pts:
                    if any(abs(q[0] - r[0]) < 2e-3 and abs(q[1] - r[1]) < 2e-3 for r in pts): continue
                    n = len(pts)
                    for i in range(n):
                        p0, p1 = pts[i], pts[(i + 1) % n]
                        seg = LineString([p0, p1])
                        if seg.length > 1e-6 and seg.distance(Point(q)) < tol and min(Point(q).distance(Point(p0)), Point(q).distance(Point(p1))) > 1e-4:
                            pts.insert(i + 1, q); break
                A.pts = pts


def _fundo_123(pc, st, C, Bw, Wl, WLD, t, v0, phid, MV, MF, MLE, MLD):
    """Fundo 1-2-3 (snap lock) no lado largo. s = distancia a partir das Costas (0..Wl).
    FA (Costas): corpo ate s = Wl/2 + ov + lingueta central ate s = Wl/2 + ov + Lt (passa pela boca e deita POR CIMA da FB).
    FB (Frente): corpo de s = Wl/2 - ov ate Wl com boca central de profundidade 2 ov (lingueta + 1 mm de cada lado).
    AL1/AL2: abas das laterais (vinco em z = t, dobram primeiro, ficam por dentro)."""
    from molderto import fillet
    e = R(t / 2 + 0.5)
    ov = R(max(6.0, min(16.0, 0.16 * Wl)))
    Lt = R(min(max(8.0, 0.24 * Wl), Wl / 2 - ov - t - 1.5))
    assert Lt >= 7.0, 'fundo 1-2-3: profundidade pequena demais para a lingueta (L >= 40 mm)'
    wt = R(max(14.0, min(0.36 * Bw, Bw - 2 * e - 40.0)))
    wn = R(wt + 2.0)
    sh = (Bw - 2 * e - wn) / 2
    assert sh >= 12.0, 'fundo 1-2-3: base estreita demais para a boca (ombros %.1f mm; minimo 12). Aumente C.' % sh
    sA = R(Wl / 2 + ov); sT = R(sA + Lt); dB = R(Wl - (Wl / 2 - ov))
    H1 = 3.0
    rt = R(min(4.0, 0.35 * Lt, 0.25 * wt))
    xl, xr = R(Bw / 2 - wt / 2), R(Bw / 2 + wt / 2)
    # FA (local Costas: y = -s); raiz da lingueta com R1 (canto interno)
    fa = [(0.0, 0.0), (Bw, 0.0), (R(Bw - e), -H1), (R(Bw - e), -sA), (xr, -sA), (xr, -sT), (xl, -sT), (xl, -sA), (R(e), -sA), (R(e), -H1)]
    fa = [(R(x), R(y)) for x, y in fillet(fa, {3: 1.5, 4: 1.0, 5: rt, 6: rt, 7: 1.0, 8: 1.5})]
    pc.add('FA', 'Fundo (aba das Costas)', 'Bottom (back flap)', 'face', MV(fa), 'V', MV([(0, 0), (Bw, 0)]), 90)
    # FB (local Frente: y = -s', s' a partir da Frente); boca central com cantos R1 no fundo e R1,5 na entrada
    nl, nr = R(Bw / 2 - wn / 2), R(Bw / 2 + wn / 2)
    yb_ = R(-(dB - 2 * ov - 1.0))     # (banca 28/11) boca 2 ov + 1 mm: a lingueta sobe t por cima da borda sem esmagar
    fb = [(0.0, 0.0), (Bw, 0.0), (R(Bw - e), -H1), (R(Bw - e), -dB), (nr, -dB), (nr, yb_), (nl, yb_), (nl, -dB), (R(e), -dB), (R(e), -H1)]
    fb = [(R(x), R(y)) for x, y in fillet(fb, {3: 1.5, 4: 1.5, 5: 1.0, 6: 1.0, 7: 1.5, 8: 1.5})]
    pc.add('FB', 'Aba do fundo com boca (Frente)', 'Bottom flap with slot (front)', 'reforco', MF(fb), 'F', MF([(0, 0), (Bw, 0)]), 90)
    # abas laterais (dobram primeiro; por dentro; nao chegam na lingueta)
    Dm = R(min(0.30 * Bw, (C - wt) / 2 - 4.0, 0.45 * Wl))
    assert Dm >= 8.0, 'fundo 1-2-3: abas laterais pequenas demais'
    for k, M, W in (('AL1', MLE, Wl), ('AL2', MLD, WLD)):
        r0 = R(e + 0.5); cch = R(min(Dm, 0.3 * W))
        al = [(r0, v0), (R(W - r0), v0), (R(W - r0 - cch), R(v0 - Dm)), (R(r0 + cch), R(v0 - Dm))]
        al = [(R(x), R(y)) for x, y in fillet(al, {2: 2.0, 3: 2.0})]
        pc.add(k, 'Aba lateral do fundo', 'Bottom side flap', 'dust', M(al), 'LE' if k == 'AL1' else 'LD', M([(r0, v0), (R(W - r0), v0)]), R(90 + phid))
        pc.no_art.append({'poly': M(al), 'motivo': 'aba escondida (fica por dentro do fundo)', 'tipo': 'escondido_aceita_sangria'})
    # arte: lingueta da FA fica por dentro (escondida); faixa da FB sob os ombros fica escondida (por dentro dos ombros da FA)
    pc.no_art.append({'poly': MV([(xl, -sA), (xr, -sA), (xr, -sT), (xl, -sT)]), 'motivo': 'lingueta do fundo (fica por dentro)', 'tipo': 'escondido_aceita_sangria'})
    pc.no_art.append({'poly': MF([(e, R(-(dB - 2 * ov))), (Bw - e, R(-(dB - 2 * ov))), (Bw - e, -dB), (e, -dB)]), 'motivo': 'faixa da aba da Frente coberta pelos ombros da aba das Costas', 'tipo': 'evitar_texto'})
    st.params['fundo_123_mm'] = {'sobreposicao_ombros': R(2 * ov), 'lingueta': [wt, Lt], 'boca': [wn, R(2 * ov + 1.0)], 'abas_laterais': Dm}
    assert R(Wl - sT) >= t + 1.0 - 1e-6, 'fundo 1-2-3: lingueta encostaria na Frente'
    pc.checks.append(('fundo 1-2-3: folga da ponta da lingueta ate a Frente (>= t + 1)', R(Wl - sT), R(max(Wl - sT, t + 1.0)), 0.001))
    pc.checks.append(('fundo 1-2-3: ombros FA x FB = 2 ov', R((sA) - (Wl - dB)), R(2 * ov), 0.01))
    carga = 300 if Lt < 12.0 else 500          # (banca 28/11) regra pela lingueta
    st.params['carga_max_g'] = carga
    st.montagem[2] = st.montagem[2].replace('Carga recomendada ate ~500 g (cartao 350 g).',
                                            'Carga recomendada ate %d g (cartao 350 g%s).' % (carga, '; lingueta curta < 12 mm' if carga == 300 else ''))
    return {'Tk': Lt, 'slit': 0.0}


def build(C, L, A, t=0.4, topo='60', visor='nao', trava='sim', fecho='reta', fundo='encaixado'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    topo = str(topo)
    assert topo in ('40', '60', '80') and visor in ('nao', 'retangular') and trava in ('sim', 'nao') and fecho in ('reta', 'reversa')
    assert fundo in ('encaixado', '123'), 'fundo = encaixado | 123'
    assert not (fundo == '123' and fecho == 'reversa'), 'fecho reverso so existe com fundo encaixado (no fundo 1-2-3 a tampa de cima ja fica nas Costas)'
    assert 40 <= C <= 250 and 25 <= L <= 200 and 50 <= A <= 300, 'C de 40 a 250; L de 25 a 200; A de 50 a 300 mm'
    Ct = R(C * int(topo) / 100.0)
    d = (C - Ct) / 2.0
    phi = math.atan2(d, A)
    phid = math.degrees(phi)
    assert Ct >= 25, 'Topo estreito demais (%.0f mm; minimo 25). Aumente C ou o topo.' % Ct
    assert 3 <= phid <= 22, 'inclinacao das laterais %.1f graus (precisa 3 a 22): aumente A ou o topo' % phid
    cphi, tphi = math.cos(phi), math.tan(phi)
    Hv = R(A + 3 * t)                                     # igual E0002: abas de po 1t abaixo das tampas + 1t de folga
    xv = lambda z: C / 2 - (z - 1.5 * t) * tphi + (t / 2) / cphi   # meia largura vinco a vinco na altura z (interna + t/2 na normal)
    wb, wt = xv(0.0), xv(Hv)
    Bw, Tw, dv = R(2 * wb), R(2 * wt), (wb - wt)
    Wl = R(L + t)
    st = Structure(CODE, SLUG, 'Caixa trapézio em pé', 'Upright trapezoid box (tuck end)', 'Formatos especiais',
                   'trapezoid tuck end box em pe: Frente e Costas trapezio, laterais inclinadas, corpo em leque, tampas encaixadas (familia ECMA A20)',
                   {'C': C, 'L': L, 'A': A, 'topo_mm': Ct, 'inclinacao_laterais_graus': R(phid),
                    'posicao_uso': 'EM PE sobre o fundo largo (eixo +Y para cima)', 'para_cima_3d': [0, 1, 0]}, t,
                   'Cartao duplex/triplex 300 a 350 g (kraft 300 g ou cartao proprio para alimentos quando for comida); acetato PET 0,2 mm no visor',
                   dict({'topo': topo, 'visor': visor, 'trava': trava, 'fecho': fecho}, **({'fundo': fundo} if fundo != 'encaixado' else {})),
                   ['Fibra do cartao paralela ao eixo vertical das COSTAS na faca (perpendicular aos vincos das tampas). Vincar todas as linhas azuis (no duplex 300-350 g: fio de vinco 2 pt, canal ~1,3 mm) e pre-quebrar os vincos do corpo antes de colar.',
                    'Passar cola na aba de cola (verde) e fechar o corpo: a aba gruda por dentro da Lateral direita. '
                    'Este corpo em leque NAO fica achatado depois de colado (as laterais sao inclinadas): colar com a caixa armada e apertar a emenda por dentro ate secar.',
                    'Fundo (largo): dobrar as duas abas de po para dentro, depois a tampa do fundo (presa ' + ('na Frente), e encaixar a lingueta por dentro das Costas' if fecho == 'reversa' else 'nas Costas), e encaixar a lingueta por dentro da Frente')
                    + (' ate os ombros passarem das abas de po (trava de friccao).' if trava == 'sim' else '.'),
                    'Colocar o produto.', 'Topo (estreito): abas de po, tampa e lingueta, do mesmo jeito. A caixa fica EM PE sobre o fundo largo.'])
    if fundo == '123':
        st.montagem[2] = ('Fundo 1-2-3 (largo), com a caixa de boca para baixo: (1) dobrar as 2 abas das laterais para dentro; (2) dobrar a aba da Frente (a da boca); '
                          '(3) dobrar a aba das Costas e empurrar a lingueta dela pela boca da aba da Frente: a lingueta fica POR CIMA (por dentro) da aba da Frente '
                          'e os ombros ficam POR BAIXO dela. Apertar o centro ate assentar. Sem cola. Carga recomendada ate ~500 g (cartao 350 g).')
        st.montagem[1] += ' (Fundo 1-2-3: nao e fundo automatico; este corpo nao achata, entao o fundo e armado a mao em 3 dobras.)'
    pc = Piece('caixa', 'Caixa', 'Box')
    trap = [(0, 0), (Bw, 0), (R(Bw - dv), Hv), (R(dv), Hv)]
    v0, v1 = R((2 * t if fundo == '123' else t) / cphi), R((Hv - t) / cphi)   # (banca 28/11) fundo 1-2-3: abas laterais vincam em z = 2t (por dentro das 2 abas grandes)               # vincos das abas de po (z = t e z = Hv - t) medidos na inclinada
    MV = _M((0, 0), 0.0)
    MLE = _M((Bw, 0), phi)
    MF = _M(MLE.p((Wl, 0)), 2 * phi)
    MLD = _M(MF.p((Bw, 0)), 3 * phi)
    MG = _M((0, 0), -phi)
    WLD = R(Wl - t)
    pc.add('V', 'Costas', 'Back', 'face', MV(trap))
    pc.add('LE', 'Lateral esquerda', 'Left side', 'face', MLE([(0, v0), (Wl, v0), (Wl, v1), (0, v1)]), 'V', MLE([(0, v0), (0, v1)]), 90)
    pc.add('F', 'Frente', 'Front', 'face', MF(trap), 'LE', MF([(0, 0), (dv, Hv)]) if False else None, 90)
    # vinco F/LE = trecho comum (v0..v1) na borda esquerda da Frente
    pc.panels['F'].axis = MLE([(Wl, v0), (Wl, v1)])
    pc.add('LD', 'Lateral direita', 'Right side', 'face', MLD([(0, v0), (WLD, v0), (WLD, v1), (0, v1)]), 'F', MLD([(0, v0), (0, v1)]), 90)
    # ---- aba de cola (borda esquerda das Costas), gruda por dentro da Lateral direita
    G = R(max(8, min(15, 0.45 * min(Wl, Tw))))
    yb, yt = v0 + 2.0, v1 - 2.0
    ch = R(min(G * math.tan(math.radians(35)), (yt - yb) / 4))
    gpl = [(0, yb), (-G, R(yb + ch)), (-G, R(yt - ch)), (0, yt)]
    gp = MG(gpl)
    pc.add('COLA', 'Aba de cola', 'Glue flap', 'glue', gp, 'V', MG([(0, yb), (0, yt)]), 90)
    gc = MG(cola_recuada(gpl, [(0, yb), (0, yt)]))
    pc.glue.append({'panel': 'COLA', 'target': 'LD', 'poly': gc, 'lado': 'frente',
                    'nota': 'cola no lado impresso da aba (sem tinta, verniz ou laminacao); gruda por dentro da Lateral direita'})
    pc.no_art.append({'poly': gc, 'motivo': 'cola', 'tipo': 'proibido'})
    # ---- tampas (gera numa tira reta e leva cada peca para o painel certo do leque)
    tr = trava == 'sim'
    res = {}
    for suf, Wc, Cint, yL, dr, nome, up in (('1', Tw, Ct, Hv, +1, ('Tampa', 'Lid'), None), ('2', Bw, C, 0.0, -1, ('Fundo', 'Bottom'), None)):
        if suf == '2' and fundo == '123':
            continue
        tmp = Piece('tmp', '', '')
        xs = [0, Wc, R(Wc + Wl), R(2 * Wc + Wl), R(2 * Wc + 2 * Wl - t)]
        lid_on = 'F' if (dr < 0 and fecho == 'reversa') else 'V'
        f = fecho_tampa(tmp, xs, Wc, Wl, Cint, L, t, lid_on, yL, dr, suf, tr, nome, (0, 0, 1), art=False)
        xa_ = xs[2] if lid_on == 'F' else 0.0
        res[suf] = f
        yd = yL - dr * t                 # nivel do vinco das abas de po na tira
        if dr < 0:
            # lingueta do FUNDO sobe por dentro da Frente, que estreita para cima: lados acompanham a inclinacao (+1 mm de folga)
            from molderto import fillet
            e_, Dl_, Tk_ = f['e'], f['Dl'], f['Tk']
            ins = R(1.5 + Tk_ * tphi)   # (banca vinco) 1,5 + inclinacao: nao raspa na lateral com o cartao inchado
            rk = min(0.6 * Tk_, Wc * 0.2)
            er = e_
            if lid_on == 'F':
                # fecho reverso: a lingueta do fundo sobe por dentro das COSTAS junto da EMENDA (aba de cola, t, por dentro da Lateral direita):
                # o lado da tampa que encosta na emenda (lado da Lateral direita = xb) recua + t (licao rodada 7)
                er = R(e_ + t)
                old_t = tmp.panels['T2'].pts
                tmp.panels['T2'].pts = [(R(x - t), y) if abs(x - (xa_ + Wc - e_)) < 1e-6 else (x, y) for x, y in old_t]
                tmp.panels['T2'].cover = old_t     # cobertura do teste: o recuo extra (t) e ocupado pela aba de cola da emenda
                for n in tmp.no_art:
                    if n['poly'] == old_t: n['poly'] = tmp.panels['T2'].pts
                ax_ = tmp.panels['LG2'].axis
                sl_ = f['slit']
                tmp.panels['LG2'].axis = [ax_[0], (R(xa_ + Wc - er - sl_), ax_[1][1])] if ax_[1][0] > ax_[0][0] else [(R(xa_ + Wc - er - sl_), ax_[0][1]), ax_[1]]
            old = tmp.panels['LG2'].pts
            tmp.panels['LG2'].pts = [(R(x), R(y)) for x, y in fillet([(xa_ + e_, -Dl_), (xa_ + Wc - er, -Dl_), (xa_ + Wc - er - ins, -Dl_ - Tk_), (xa_ + e_ + ins, -Dl_ - Tk_)], {2: rk, 3: rk})]
            for n in tmp.no_art:
                if n['poly'] == old: n['poly'] = tmp.panels['LG2'].pts
        # (banca corte) abas de po da Lateral direita: alivio de 1,5 mm na ponta livre (lado da emenda), igual a Lateral esquerda
        from molderto_pecas import _dust_canon
        W_ = R(xs[4] - xs[3]); yD_ = yL - dr * t
        if lid_on == 'V':      # (com a tampa no Frente a ponta livre ja e o lado da lingueta, recuada t + 1)
            can, u0_ = _dust_canon(W_, f['Dd'], t, f['e'], f['slit'], True)
            k_ = 'AP' + suf + 'LD'; old = tmp.panels[k_].pts
            tmp.panels[k_].pts = [(R(xs[4] - u), R(yD_ + dr * v)) for u, v in can]
            tmp.panels[k_].axis = [(R(xs[4] - u0_), R(yD_)), (R(xs[3]), R(yD_))]
            for n in tmp.no_art:
                if n['poly'] == old: n['poly'] = tmp.panels[k_].pts
        vd = v1 if dr > 0 else v0
        ox = dv if dr > 0 else 0.0
        conv = {'V': lambda P: MV([(x + ox, y) for x, y in P]),
                'F': lambda P: MF([(x - xs[2] + ox, y) for x, y in P]),
                'LE': lambda P: MLE([(x - xs[1], y - yd + vd) for x, y in P]),
                'LD': lambda P: MLD([(x - xs[3], y - yd + vd) for x, y in P])}
        raiz = lambda k: lid_on if k.startswith('T') or k.startswith('LG') else k[-2:]
        for k, p in tmp.panels.items():
            fn = conv[raiz(k)]
            ang = p.angle
            if k.startswith('AP'): ang = R(90 - phid) if dr > 0 else R(90 + phid)
            pc.add(k, p.pt, p.en, p.role, fn(p.pts), p.parent, fn(p.axis), ang, cover=fn(p.cover) if p.cover else None)
        for n in tmp.no_art:
            k = [kk for kk, p in tmp.panels.items() if p.pts == n['poly']]
            fn = conv[raiz(k[0])] if k else conv[lid_on]
            pc.no_art.append(dict(n, poly=fn(n['poly'])))
    if fundo == '123':
        res['2'] = _fundo_123(pc, st, C, Bw, Wl, WLD, t, v0, phid, MV, MF, MLE, MLD)
        assert res['1']['Tk'] + 4 <= A, 'altura pequena demais para a lingueta da tampa'
    else:
        assert 2 * res['1']['Tk'] + 4 <= A, 'altura pequena demais para as duas linguetas'
    # ---- visor na Frente (variacao)
    Fpoly = Polygon(trap)
    m_s = R(max(8.0, 0.12 * Bw))
    if visor == 'retangular':
        # (banca corte) a janela fica longe das linguetas que entram por dentro da Frente: lingueta + 6 mm de acetato + 2 mm
        band = R(max(25.0, 0.28 * Hv, res['1']['Tk'] + 8.0))     # faixa de cima (logo) >= lingueta da tampa + 8
        m_b = R(max(12.0, 0.10 * Hv, res['2']['Tk'] + 8.0))      # margem de baixo >= lingueta do fundo + 8
        y0, y1 = m_b, Hv - band
        xl = dv * y1 / Hv + m_s; xr = Bw - dv * y1 / Hv - m_s
        assert xr - xl >= 25 and y1 - y0 >= 25, 'visor: frente pequena demais (janela %.0f x %.0f; minimo 25 x 25 mm). Aumente C ou A.' % (xr - xl, y1 - y0)
        w_loc = rrect(xl, y0, xr, y1, 5.0)
        pts = MF(w_loc)
        pc.extra_cuts.append({'pts': pts, 'closed': True, 'nome': 'visor'})
        pc.no_art.append({'poly': pts, 'motivo': 'visor (abertura; recebe acetato colado por dentro)', 'tipo': 'proibido'})
        st.montagem.insert(1, 'Visor: antes de fechar o corpo, colar acetato (PET 0,2 mm) por dentro da janela, 6 mm maior que a janela de cada lado '
                              '(nao pode chegar nos vincos).')
        st.params['janela_mm'] = [R(xr - xl), R(y1 - y0)]
        zb0, zb1 = y1 + 3.0, Hv - 3.0 - t
    else:
        zb0, zb1 = 3.0 + t, Hv - 3.0 - t
    # logo: retangulo deitado centrado na faixa util, dentro da area segura da Frente
    safe = Fpoly.buffer(-(3.0 + t), join_style=2)
    hmax = zb1 - zb0
    hh = min(hmax, 0.45 * Hv) if visor == 'nao' else hmax
    zc = (zb0 + zb1) / 2 if visor == 'retangular' else Hv * 0.5
    for _ in range(60):
        za, zz = zc - hh / 2, zc + hh / 2
        wmax = Bw - 2 * dv * zz / Hv - 2 * (3.0 + t) / cphi - 1.0
        ww = min(wmax, 3.0 * hh)
        lg = sbox(Bw / 2 - ww / 2, za, Bw / 2 + ww / 2, zz)
        if ww >= hh and lg.within(safe): break
        hh *= 0.93
    assert hh >= 18 * 0.6, 'faixa da logo pequena demais'
    la = MF([(R(Bw / 2 - ww / 2), R(za)), (R(Bw / 2 + ww / 2), R(za)), (R(Bw / 2 + ww / 2), R(zz)), (R(Bw / 2 - ww / 2), R(zz))])
    # ---- arte
    back = (0.0, 0.0, 1.0)            # Frente em z = -Wl, Costas em z = 0 (lado de quem olha a faca): para tras = +z
    for k in ('F', 'V', 'LE', 'LD'):
        a = {'panel': k, 'up3d': (0, 1, 0), 'principal': k == 'F'}
        if k == 'F': a['area_logo'] = la; a['nota'] = 'Frente trapezio (face principal da logo)'
        if k in ('LE', 'LD'): a['nota'] = 'lateral inclinada: texto de pe com a caixa em pe'
        pc.art.append(a)
    pc.art.append({'panel': 'T1', 'up3d': back, 'nota': 'topo (estreito): texto de pe para quem olha a caixa pela Frente'})
    if fundo == '123':
        pc.art.append({'panel': 'FA', 'up3d': tuple(-c for c in back), 'nota': 'fundo 1-2-3 (aba das Costas, por fora): so cor/textos pequenos; a aba da Frente aparece na metade da frente'})
        pc.art.append({'panel': 'FB', 'up3d': tuple(-c for c in back), 'nota': 'fundo 1-2-3 (aba da Frente): visivel por fora so depois dos ombros da aba das Costas; mesma cor da aba das Costas'})
    else:
        pc.art.append({'panel': 'T2', 'up3d': tuple(-c for c in back), 'nota': 'fundo: texto de pe com a caixa tombada para tras (frente para cima)'})
    # ---- caixa montada (planos 3D; Costas em z = 0, caixa para tras, z < 0)
    n_le = (R(cphi), R(math.sin(phi)), 0.0); n_ld = (R(-cphi), R(math.sin(phi)), 0.0)
    planos = {'costas': ((0.0, 0.0, 1.0), 0.0), 'frente': ((0.0, 0.0, -1.0), Wl),
              'lat_esq': (n_le, R(Bw * cphi)), 'lat_dir': (n_ld, 0.0),
              'topo': ((0.0, 1.0, 0.0), Hv), 'fundo': ((0.0, -1.0, 0.0), 0.0)}
    f3 = lambda P, z: [(x, y, z) for x, y in P]
    faces = {'costas': f3(trap, 0.0), 'frente': f3(trap, -Wl),
             'lat_esq': [(Bw, 0, 0), (R(Bw - dv), Hv, 0), (R(Bw - dv), Hv, -Wl), (Bw, 0, -Wl)],
             'lat_dir': [(0, 0, 0), (R(dv), Hv, 0), (R(dv), Hv, -Wl), (0, 0, -Wl)],
             'topo': [(R(dv), Hv, 0), (R(Bw - dv), Hv, 0), (R(Bw - dv), Hv, -Wl), (R(dv), Hv, -Wl)],
             'fundo': [(0, 0, 0), (Bw, 0, 0), (Bw, 0, -Wl), (0, 0, -Wl)]}
    pc.box = {'bbox': (0, Bw, 0, Hv, -Wl, 0), 'faces': [], 'planos3d': planos, 'faces3d': faces,
              'planos_extra3d': {'abas_po_topo': ((0.0, 1.0, 0.0), R(Hv - t)), 'abas_po_fundo': ((0.0, -1.0, 0.0), R(-t))}}
    if tr:
        st.params['trava_ombro_mm'] = res['1']['slit']
    pc.checks.append(('Frente = Costas (trapezio isosceles)', Polygon(pc.panels['F'].pts).area, Polygon(pc.panels['V'].pts).area, 0.5))
    pc.checks.append(('topo vinco a vinco = topo interno + t/cos', Tw, Ct - 3 * t * tphi + t / cphi, 0.05))
    pc.checks.append(('base vinco a vinco = C + t/cos (inclinacao)', Bw, C + 3 * t * tphi + t / cphi, 0.05))
    pc.checks.append(('altura vinco a vinco (Costas/Frente) = A + 3t', Hv, A + 3 * t, 0.01))
    pc.checks.append(('profundidade vinco a vinco = L + t', Wl, L + t, 0.01))
    if fundo == '123':
        pc.box['planos_extra3d']['fundo_lingueta'] = ((0.0, -1.0, 0.0), R(-t))
        pc.box['planos_extra3d']['abas_po_fundo'] = ((0.0, -1.0, 0.0), R(-2 * t))
    _costura(pc)
    pc.cotas_h = [(0, Bw, '%.1f' % Bw)]
    pc.cotas_v = [(0, Hv, '%.1f' % Hv)]
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
