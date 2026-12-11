# -*- coding: utf-8 -*-
"""E0111 - Caixa bolsinha (trapezio em pe com alca) - handbag / purse box, cartao.
Corpo da E0065 (aprovada): Frente e Costas trapezio isosceles (largas embaixo), laterais inclinadas, corpo em leque colado.
Topo da E0069 (aprovada) no lado estreito: Frente e Costas continuam em meia-tampa horizontal (cada uma cobre metade da
profundidade) e em alca vertical com furo e cantos de cima arredondados (silhueta de bolsinha). As 2 alcas encostam
costas com costas e travam com a lingueta das Costas enfiada na fenda da Frente (sem cola, reabre). Abas de po das laterais
deitam por baixo das meias-tampas (dobra 90 - inclinacao).
Fundo (lado largo): encaixado (tampa + lingueta, ECMA A20) ou 1-2-3 (snap lock sem cola). Nao ha fundo automatico (corpo em leque nao achata).
C = largura interna da base, L = profundidade interna, A = altura interna ate as meias-tampas, topo = largura do topo em % de C (60 | 70 | 80).
Uso: lembrancinha, doces, kit presente, cosmetico, Dia das Maes.
Uso: python E0111_caixa_bolsinha.py C L A [t] [--var topo=60|70|80] [--var fundo=encaixado|123] [--var visor=nao|retangular]"""
import math
from shapely.geometry import Polygon, box as sbox
from molderto import Structure, Piece, R, rrect, fillet, cli
from molderto_pecas import fecho_tampa, cola_recuada, _dust_canon
from E0065_caixa_trapezio_em_pe import _M, _costura, _fundo_123

CODE, SLUG = 'E0111', 'caixa_bolsinha'
SIZES = [(90, 45, 80), (130, 60, 110), (180, 80, 150)]


def build(C, L, A, t=0.4, topo='70', fundo='encaixado', visor='nao'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    topo = str(topo)
    assert topo in ('60', '70', '80') and visor in ('nao', 'retangular'), 'topo = 60|70|80; visor = nao|retangular'
    assert fundo in ('encaixado', '123'), 'fundo = encaixado | 123'
    assert 70 <= C <= 260 and 30 <= L <= 140 and 50 <= A <= 260 and L <= C, 'C de 70 a 260; L de 30 a 140 (L <= C); A de 50 a 260 mm'
    Ct = R(C * int(topo) / 100.0)
    d = (C - Ct) / 2.0
    phi = math.atan2(d, A)
    phid = math.degrees(phi)
    assert 3 <= phid <= 20, 'inclinacao das laterais %.1f graus (precisa 3 a 20): aumente A ou o topo' % phid
    cphi, tphi = math.cos(phi), math.tan(phi)
    Hv = R(A + 3 * t)                                     # meias-tampas vincam em A + 3t (abas de po 1t abaixo + 1t de folga, igual E0065/E0069)
    xv = lambda z: C / 2 - (z - 1.5 * t) * tphi + (t / 2) / cphi
    wb, wt_ = xv(0.0), xv(Hv)
    Bw, Tw = R(2 * wb), R(2 * wt_)
    dv = (Bw - Tw) / 2.0                                 # (teste) dv pelo arredondado: borda de cima da Frente = largura da meia-tampa
    Wl = R(L + t)
    WLD = R(Wl - t)
    Hc = R(max(42, min(62, 0.3 * Tw + 14)))               # altura da alca acima do topo
    wh = R(min(80, 0.58 * Tw))                            # furo da alca
    assert Tw - wh >= 22, 'Topo estreito demais para a alca (topo %.0f mm). Aumente C ou o topo.' % Tw
    st = Structure(CODE, SLUG, 'Caixa bolsinha (trapézio com alça)', 'Handbag box (trapezoid with handle)', 'Formatos especiais',
                   'handbag / purse box: corpo trapezio em pe em leque (base E0065) + meias-tampas e alca travada no topo (base E0069), fundo %s'
                   % {'encaixado': 'encaixado (ECMA A20)', '123': '1-2-3 / snap lock'}[fundo],
                   {'C': C, 'L': L, 'A': A, 'topo_mm': Ct, 'inclinacao_laterais_graus': R(phid), 'altura_alca_mm': Hc,
                    'altura_total_mm': R(Hv + Hc), 'posicao_uso': 'EM PE sobre o fundo largo (eixo +Y para cima)', 'para_cima_3d': [0, 1, 0]}, t,
                   'Cartao duplex/triplex 300 a 350 g (kraft 300 g; cartao proprio para alimentos quando for comida); acetato PET 0,2 mm no visor',
                   dict({'topo': topo, 'fundo': fundo, 'visor': visor}),
                   ['Fibra do cartao paralela ao eixo vertical das COSTAS na faca. Vincar todas as linhas azuis e pre-quebrar os vincos do corpo antes de colar.',
                    'Passar cola na aba de cola (verde) e fechar o corpo: a aba gruda por dentro da Lateral direita. '
                    'O corpo em leque NAO fica achatado depois de colado (laterais inclinadas): colar com a caixa armada e apertar a emenda por dentro ate secar.',
                    'Fundo (largo): dobrar as duas abas de po para dentro, depois a tampa do fundo (presa nas Costas) e encaixar a lingueta por dentro da Frente ate os ombros passarem das abas de po.',
                    'Colocar o produto.',
                    'Topo: pre-dobrar as 2 alcas para tras (vinco reverso). Dobrar para dentro as 2 abas de po das laterais. Baixar as 2 meias-tampas (Frente e Costas) por cima delas: as alcas sobem juntas no meio.',
                    'Encostar as 2 alcas costas com costas, dobrar a lingueta das Costas por cima da alca da Frente e enfiar a ponta na fenda. Os furos ficam alinhados para segurar.',
                    'Carga: ate ~0,5 kg em cartao 350 g (alca de cartao; produto mais pesado: use cartao 400 g e teste uma amostra).'])
    if fundo == '123':
        st.montagem[2] = ('Fundo 1-2-3 (largo), com a caixa de boca para baixo: (1) dobrar as 2 abas das laterais para dentro; (2) dobrar a aba da Frente (a da boca); '
                          '(3) dobrar a aba das Costas e empurrar a lingueta dela pela boca da aba da Frente: a lingueta fica POR CIMA (por dentro) da aba da Frente '
                          'e os ombros ficam POR BAIXO dela. Apertar o centro ate assentar. Sem cola.')
    pc = Piece('caixa', 'Caixa', 'Box')
    trap = [(0, 0), (Bw, 0), (R(Bw - dv), Hv), (R(dv), Hv)]
    v0, v1 = R((2 * t if fundo == '123' else t) / cphi), R((Hv - t) / cphi)
    MV = _M((0, 0), 0.0)
    MLE = _M((Bw, 0), phi)
    MF = _M(MLE.p((Wl, 0)), 2 * phi)
    MLD = _M(MF.p((Bw, 0)), 3 * phi)
    MG = _M((0, 0), -phi)
    pc.add('V', 'Costas', 'Back', 'face', MV(trap))
    pc.add('LE', 'Lateral esquerda', 'Left side', 'face', MLE([(0, v0), (Wl, v0), (Wl, v1), (0, v1)]), 'V', MLE([(0, v0), (0, v1)]), 90)
    pc.add('F', 'Frente', 'Front', 'face', MF(trap), 'LE', None, 90)
    pc.panels['F'].axis = MLE([(Wl, v0), (Wl, v1)])
    pc.add('LD', 'Lateral direita', 'Right side', 'face', MLD([(0, v0), (WLD, v0), (WLD, v1), (0, v1)]), 'F', MLD([(0, v0), (0, v1)]), 90)
    # ---- aba de cola (borda esquerda das Costas), gruda por dentro da Lateral direita
    G = R(max(8, min(15, 0.45 * min(Wl, Tw))))
    yb, yt = v0 + 2.0, v1 - 2.0
    ch = R(min(G * math.tan(math.radians(35)), (yt - yb) / 4))
    gpl = [(0, yb), (-G, R(yb + ch)), (-G, R(yt - ch)), (0, yt)]
    pc.add('COLA', 'Aba de cola', 'Glue flap', 'glue', MG(gpl), 'V', MG([(0, yb), (0, yt)]), 90)
    gc = MG(cola_recuada(gpl, [(0, yb), (0, yt)]))
    pc.glue.append({'panel': 'COLA', 'target': 'LD', 'poly': gc, 'lado': 'frente',
                    'nota': 'cola no lado impresso da aba (sem tinta, verniz ou laminacao); gruda por dentro da Lateral direita'})
    pc.no_art.append({'poly': gc, 'motivo': 'cola', 'tipo': 'proibido'})

    # ---- TOPO (geometria da E0069 numa tira reta, levada para cada painel do leque)
    xs = [0, Tw, R(Tw + Wl), R(2 * Tw + Wl), R(2 * Tw + 2 * Wl - t)]
    tmp = Piece('tmp', '', '')
    yH = Hv                                    # vinco das meias-tampas na tira
    yS = R(Hv - t)                             # vinco das abas de po na tira (1t abaixo)
    rl = R(Wl / 2 - t / 2)
    Tt = R(min(18.0, 6.0 + 1.5 + 2 * t + 1.0 + 8.0))
    wt = R(min(30, 0.32 * Tw))
    rr = R(max(4.0, min(0.30 * Tw, 0.42 * Hc, (Tw - wt) / 2 - 3.0)))      # cantos de cima da alca bem redondos (bolsinha)
    hole_info = {}
    for k, xa, xb in (('V', xs[0], xs[1]), ('F', xs[2], xs[3])):
        tp = [(xa, yH), (xb, yH), (xb, R(yH + rl)), (xa, R(yH + rl))]
        tmp.add('TE' + k, 'Meia-tampa ' + ('de tras' if k == 'V' else 'da frente'), 'Half lid ' + ('back' if k == 'V' else 'front'), 'face', tp, k, [(xa, yH), (xb, yH)], 90)
        y0 = R(yH + rl); y1 = R(y0 + Hc); y1f = R(y1 - 1.0)
        ytop = y1 if k == 'V' else y1f
        xm = (xa + xb) / 2
        if k == 'V':
            hpts = [(xa, y0), (xb, y0), (xb, y1), (R(xm + wt / 2 + 1.0), y1), (R(xm - wt / 2 - 1.0), y1), (xa, y1)]
        else:
            hpts = [(xa, y0), (xb, y0), (xb, ytop), (xa, ytop)]
        hp = fillet(hpts, {2: rr, len(hpts) - 1: rr})
        tmp.add('AL' + k, 'Alca', 'Handle', 'handle', hp, 'TE' + k, [(xa, y0), (xb, y0)], -90)
        ys = R(y1 - 1.0 - 6.0 - 1.5)               # centro da fenda: ponte fixa de 6 mm ate o topo da alca da Frente
        hb = R(y0 + 8.0); ht = R(min(ys - 1.5 - 6.5, y1 - Tt - 1.5))   # (banca r1 corte/vinco) ponte fenda-furo >= 6,5 e ponta da lingueta dobrada acima do furo
        hh = R(min(24.0, ht - hb))
        assert hh >= 14, 'alca baixa demais para o furo'
        cy = R((hb + ht) / 2); cx = xm
        hole = rrect(cx - wh / 2, cy - hh / 2, cx + wh / 2, cy + hh / 2, hh / 2 - 0.01)
        assert Polygon(hole).buffer(5.0).within(Polygon(hp).buffer(0.01)), 'furo da alca a menos de 5 mm da borda (cantos redondos)'
        hole_info[k] = (hole, cx, ys, y1f)
        hole_top = R(cy + hh / 2)
        if k == 'V':
            # (banca vinco r1) dobra de 180 graus em VINCO DUPLO (2 vincos a 1 mm, abraca a alca da Frente); ombros R1 concavos (igual E0110)
            arcL = [(R(xm - wt / 2 - 1.0 + math.sin(a_) * 1.0), R(y1 + 1.0 - math.cos(a_) * 1.0)) for a_ in [i_ * math.pi / 12 for i_ in range(7)]]
            arcR = [(R(2 * xm - px), py) for px, py in arcL]
            strip = [arcL[0]] + arcR + list(reversed(arcL[1:]))
            tmp.add('TR0', 'Lingueta da alca (vinco duplo)', 'Handle lock tab (double score)', 'tuck', strip, 'ALV', [(R(xm - wt / 2 - 1.0), y1), (R(xm + wt / 2 + 1.0), y1)], 90)
            tab = fillet([(R(xm - wt / 2), R(y1 + 1.0)), (R(xm + wt / 2), R(y1 + 1.0)), (R(xm + wt / 2 - 2), R(y1 + Tt)), (R(xm - wt / 2 + 2), R(y1 + Tt))], {2: 4.0, 3: 4.0})
            tmp.add('TR', 'Lingueta da alca', 'Handle lock tab', 'tuck', tab, 'TR0', [(R(xm - wt / 2), R(y1 + 1.0)), (R(xm + wt / 2), R(y1 + 1.0))], 90)
            ponta = R(y1 - (Tt - 1.0))           # ponta da lingueta dobrada (desce Tt - 1 pela frente da alca da Frente)
    D = R(min(Tw / 2 - 2.0, max(12.0, 0.5 * Wl)))
    for k, i in (('LE', 1), ('LD', 3)):
        xl, xr = xs[i], xs[i + 1]
        W = R(xr - xl)
        c = (D - 2.0) * math.tan(math.radians(30))
        can = [(1.5, 0), (2.3, 2.0), (R(2.3 + c), D), (R(W - 2.3 - c), D), (W - 2.3, 2.0), (W - 1.5, 0)]
        pts = fillet([(R(xl + u), R(yS + v)) for u, v in can], {2: 3.0, 3: 3.0})
        tmp.add('AP' + k, 'Aba de po', 'Dust flap', 'dust', pts, k, [(R(xl + 1.5), yS), (R(xr - 1.5), yS)], R(90 - phid))
    conv = {'V': lambda P: MV([(x + dv, y) for x, y in P]),
            'F': lambda P: MF([(x - xs[2] + dv, y) for x, y in P]),
            'LE': lambda P: MLE([(x - xs[1], y - yS + v1) for x, y in P]),
            'LD': lambda P: MLD([(x - xs[3], y - yS + v1) for x, y in P])}
    raiz = {'TEV': 'V', 'ALV': 'V', 'TR0': 'V', 'TR': 'V', 'TEF': 'F', 'ALF': 'F', 'APLE': 'LE', 'APLD': 'LD'}
    for k, p in tmp.panels.items():
        fn = conv[raiz[k]]
        pc.add(k, p.pt, p.en, p.role, fn(p.pts), p.parent, fn(p.axis), p.angle)
    for k, par in (('TEV', 'V'), ('TEF', 'F'), ('APLE', 'LE'), ('APLD', 'LD')):     # (teste) costura exata com o painel pai (leque girado)
        P = pc.panels[par].pts
        snap = lambda q: next((r for r in P if abs(q[0] - r[0]) < 0.01 and abs(q[1] - r[1]) < 0.01), q)
        pc.panels[k].pts = [snap(q) for q in pc.panels[k].pts]
        pc.panels[k].axis = [snap(q) for q in pc.panels[k].axis]
        if k.startswith('TE'):
            ch_ = 'AL' + par
            a0, a1 = pc.panels[k].pts[2], pc.panels[k].pts[3]
            sn2 = lambda q: next((r for r in (a0, a1) if abs(q[0] - r[0]) < 0.01 and abs(q[1] - r[1]) < 0.01), q)
            pc.panels[ch_].pts = [sn2(q) for q in pc.panels[ch_].pts]
            pc.panels[ch_].axis = [sn2(q) for q in pc.panels[ch_].axis]
    pc.panels['ALV'].reverso = True
    pc.panels['ALF'].reverso = True
    for k in ('APLE', 'APLD'):
        pc.no_art.append({'poly': pc.panels[k].pts, 'motivo': 'aba escondida (fica sob as meias-tampas)', 'tipo': 'escondido_aceita_sangria'})
    pc.no_art.append({'poly': pc.panels['TR'].pts, 'motivo': 'lingueta de trava (dobra sobre a alca da Frente; aparece de cabeca para baixo: so cor)', 'tipo': 'evitar_texto'})
    pc.no_art.append({'poly': pc.panels['TR0'].pts, 'motivo': 'vinco duplo da lingueta (so cor)', 'tipo': 'evitar_texto'})
    pc.so_cor += ['TR0', 'TR']
    pc.so_cor_info = dict(getattr(pc, 'so_cor_info', {}), TR0={'cor_de': 'ALV'}, TR={'cor_de': 'ALV', 'regra_cor': 'mesma cor de fundo da alca de tras'})
    for k in ('V', 'F'):
        hole, cx, ys, y1f = hole_info[k]
        hp = conv[k](hole)
        pc.extra_cuts.append({'pts': hp, 'closed': True, 'nome': 'furo da alca'})
        pc.no_art.append({'poly': hp, 'motivo': 'furo da alca', 'tipo': 'proibido'})
        if k == 'F':
            sl = conv['F'](rrect(cx - wt / 2 - 1.0, ys - 1.5, cx + wt / 2 + 1.0, ys + 1.5, 1.49))
            pc.extra_cuts.append({'pts': sl, 'closed': True, 'nome': 'fenda da trava'})
            pc.no_art.append({'poly': sl, 'motivo': 'fenda da trava', 'tipo': 'proibido'})
            cov = conv['F']([(R(cx - wt / 2 - 1), R(y1f - Tt - 1)), (R(cx + wt / 2 + 1), R(y1f - Tt - 1)), (R(cx + wt / 2 + 1), y1f), (R(cx - wt / 2 - 1), y1f)])
            pc.no_art.append({'poly': cov, 'motivo': 'coberto pela lingueta das Costas com a caixa fechada', 'tipo': 'evitar_texto'})
            pc.checks.append(('ponte acima da fenda >= 5 mm', y1f - (ys + 1.5), max(5.0, y1f - (ys + 1.5)), 0.001))

    # ---- FUNDO (geometria da E0065 aprovada)
    res = {}
    if fundo == '123':
        res['2'] = _fundo_123(pc, st, C, Bw, Wl, WLD, t, v0, phid, MV, MF, MLE, MLD)
    else:
        tmp = Piece('tmp', '', '')
        Wc = Bw; yL = 0.0; dr = -1; suf = '2'
        xb_ = [0, Wc, R(Wc + Wl), R(2 * Wc + Wl), R(2 * Wc + 2 * Wl - t)]
        f = fecho_tampa(tmp, xb_, Wc, Wl, C, L, t, 'V', yL, dr, suf, True, ('Fundo', 'Bottom'), (0, 0, 1), art=False)
        res['2'] = f
        yd = yL - dr * t
        e_, Dl_, Tk_ = f['e'], f['Dl'], f['Tk']
        ins = R(1.5 + Tk_ * tphi)
        rk = min(0.6 * Tk_, Wc * 0.2)
        old = tmp.panels['LG2'].pts
        tmp.panels['LG2'].pts = [(R(x), R(y)) for x, y in fillet([(e_, -Dl_), (Wc - e_, -Dl_), (Wc - e_ - ins, -Dl_ - Tk_), (e_ + ins, -Dl_ - Tk_)], {2: rk, 3: rk})]
        for n in tmp.no_art:
            if n['poly'] == old: n['poly'] = tmp.panels['LG2'].pts
        W_ = R(xb_[4] - xb_[3]); yD_ = yL - dr * t
        can, u0_ = _dust_canon(W_, f['Dd'], t, f['e'], f['slit'], True)
        k_ = 'AP2LD'; old = tmp.panels[k_].pts
        tmp.panels[k_].pts = [(R(xb_[4] - u), R(yD_ + dr * v)) for u, v in can]
        tmp.panels[k_].axis = [(R(xb_[4] - u0_), R(yD_)), (R(xb_[3]), R(yD_))]
        for n in tmp.no_art:
            if n['poly'] == old: n['poly'] = tmp.panels[k_].pts
        cb = {'V': lambda P: MV([(x, y) for x, y in P]),
              'F': lambda P: MF([(x - xb_[2], y) for x, y in P]),
              'LE': lambda P: MLE([(x - xb_[1], y - yd + v0) for x, y in P]),
              'LD': lambda P: MLD([(x - xb_[3], y - yd + v0) for x, y in P])}
        rz = lambda k: 'V' if k.startswith('T') or k.startswith('LG') else k[-2:]
        for k, p in tmp.panels.items():
            fn = cb[rz(k)]
            ang = R(90 + phid) if k.startswith('AP') else p.angle
            pc.add(k, p.pt, p.en, p.role, fn(p.pts), p.parent, fn(p.axis), ang, cover=fn(p.cover) if p.cover else None)
        for n in tmp.no_art:
            kk = [q for q, p in tmp.panels.items() if p.pts == n['poly']]
            fn = cb[rz(kk[0])] if kk else cb['V']
            pc.no_art.append(dict(n, poly=fn(n['poly'])))
        assert Tk_ + 4 <= A, 'altura pequena demais para a lingueta do fundo'

    # ---- visor na Frente (variacao)
    Fpoly = Polygon(trap)
    m_s = R(max(8.0, 0.12 * Bw))
    if visor == 'retangular':
        band = R(max(22.0, 0.25 * Hv))                       # faixa de cima (logo)
        m_b = R(max(12.0, 0.10 * Hv, (res['2']['Tk'] + 8.0) if fundo == 'encaixado' else 0.0))
        y0, y1 = m_b, Hv - band
        xl = dv * y1 / Hv + m_s; xr = Bw - dv * y1 / Hv - m_s
        assert xr - xl >= 25 and y1 - y0 >= 25, 'visor: frente pequena demais (janela %.0f x %.0f; minimo 25 x 25 mm). Aumente C ou A.' % (xr - xl, y1 - y0)
        pts = MF(rrect(xl, y0, xr, y1, 5.0))
        pc.extra_cuts.append({'pts': pts, 'closed': True, 'nome': 'visor'})
        pc.no_art.append({'poly': pts, 'motivo': 'visor (abertura; recebe acetato colado por dentro)', 'tipo': 'proibido'})
        st.montagem.insert(1, 'Visor: antes de fechar o corpo, colar acetato (PET 0,2 mm) por dentro da janela, 6 mm maior que a janela de cada lado (nao pode chegar nos vincos).')
        st.params['janela_mm'] = [R(xr - xl), R(y1 - y0)]
        zb0, zb1 = y1 + 3.0, Hv - 3.0 - t
    else:
        zb0, zb1 = 3.0 + t, Hv - 3.0 - t
    safe = Fpoly.buffer(-(3.0 + t), join_style=2)
    hmax = zb1 - zb0
    hh = min(hmax, 0.45 * Hv) if visor == 'nao' else hmax
    zc = (zb0 + zb1) / 2 if visor == 'retangular' else Hv * 0.40   # (banca arte r1) logo um pouco abaixo do centro: rotulo nao cobre o nome FRENTE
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
    back = (0.0, 0.0, 1.0)
    for k in ('F', 'V', 'LE', 'LD'):
        a = {'panel': k, 'up3d': (0, 1, 0), 'principal': k == 'F'}
        if k == 'F': a['area_logo'] = la; a['nota'] = 'Frente trapezio (face principal da logo)'
        if k in ('LE', 'LD'): a['nota'] = 'lateral inclinada: texto de pe com a caixa em pe'
        pc.art.append(a)
    pc.art.append({'panel': 'TEF', 'up3d': (0, 0, 1), 'nota': 'meia-tampa da frente: para cima = em direcao a alca (le-se de frente)'})
    pc.art.append({'panel': 'TEV', 'up3d': (0, 0, -1), 'nota': 'meia-tampa de tras: para cima = em direcao a alca (le-se por tras)'})
    pc.art.append({'panel': 'ALF', 'up3d': (0, 1, 0), 'nota': 'alca da frente (faixa acima e abaixo do furo; a lingueta das Costas cobre o topo)'})
    pc.art.append({'panel': 'ALV', 'up3d': (0, 1, 0), 'nota': 'alca de tras'})
    if fundo == '123':
        pc.art.append({'panel': 'FA', 'up3d': tuple(-c for c in back), 'nota': 'fundo 1-2-3: so cor/textos pequenos'})
        pc.art.append({'panel': 'FB', 'up3d': tuple(-c for c in back), 'nota': 'fundo 1-2-3 (aba da Frente): mesma cor da aba das Costas'})
    else:
        pc.art.append({'panel': 'T2', 'up3d': tuple(-c for c in back), 'nota': 'fundo: texto de pe com a caixa tombada para tras (frente para cima)'})
    # ---- caixa montada (Costas em z = 0, caixa para tras, z < 0)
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
    pc.box = {'bbox': (0, Bw, 0, R(Hv + Hc), -Wl, 0), 'faces': [], 'planos3d': planos, 'faces3d': faces, 'fora_ok': ['ALV', 'ALF', 'TR0', 'TR'],
              'planos_extra3d': {'ALCA': ((0.0, 0.0, 1.0), R(-Wl / 2)), 'lingueta': ((0.0, 0.0, 1.0), R(-Wl / 2 - 1.0)), 'topo_alca': ((0.0, 1.0, 0.0), R(Hv + Hc)), 'abas_po_topo': ((0.0, 1.0, 0.0), R(Hv - t)),
                                 'abas_po_fundo': ((0.0, -1.0, 0.0), R(-t))}}
    if fundo == '123':
        pc.box['planos_extra3d']['fundo_lingueta'] = ((0.0, -1.0, 0.0), R(-t))
        pc.box['planos_extra3d']['abas_po_fundo'] = ((0.0, -1.0, 0.0), R(-2 * t))
    pc.checks.append(('Frente = Costas (trapezio isosceles)', Polygon(pc.panels['F'].pts).area, Polygon(pc.panels['V'].pts).area, 0.5))
    pc.checks.append(('topo vinco a vinco = topo interno + t/cos', Tw, Ct - 3 * t * tphi + t / cphi, 0.05))
    pc.checks.append(('base vinco a vinco = C + t/cos (inclinacao)', Bw, C + 3 * t * tphi + t / cphi, 0.05))
    pc.checks.append(('altura vinco a vinco (Costas/Frente) = A + 3t', Hv, A + 3 * t, 0.01))
    pc.checks.append(('profundidade vinco a vinco = L + t', Wl, L + t, 0.01))
    pc.checks.append(('meia-tampa = (L + t)/2 - t/2', rl, Wl / 2 - t / 2, 0.01))
    pc.checks.append(('abas de po do topo: folga entre as pontas (>= 4 mm)', R(Tw - 2 * D), R(max(4.0, Tw - 2 * D)), 0.001))
    pc.checks.append(('ponte fenda-furo da alca (>= 6,5 mm)', R(hole_info['F'][2] - 1.5 - hole_top), R(max(6.5, hole_info['F'][2] - 1.5 - hole_top)), 0.001))
    pc.checks.append(('ponta da lingueta dobrada acima do furo (>= 1,5 mm)', R(ponta - hole_top), R(max(1.5, ponta - hole_top)), 0.001))
    st.camada_vinco_reverso = True        # (banca vinco r1) alcas: vinco reverso em camada propria no SVG/PDF
    _costura(pc)
    pc.cotas_h = [(0, Bw, '%.1f' % Bw)]
    pc.cotas_v = [(0, Hv, '%.1f' % Hv), (Hv, R(Hv + rl), '%.1f' % rl), (R(Hv + rl), R(Hv + rl + Hc), '%.1f' % Hc)]
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
