# -*- coding: utf-8 -*-
"""X0007 - Caixa Empilha-Trava (Stack-Lock Box) - Exclusivas Molderto, INVENCAO (aguarda teste fisico do Paulo).
Caixa tipo correio sem cola (laterais e frente roladas, orelhas presas, lingueta na tampa) em que cada LATERAL
externa sobe numa lingueta de empilhar no meio do topo: ela passa por um entalhe na borda da tampa e fica S mm
acima da tampa. Na borda de baixo da mesma lateral ha um entalhe igual (parede externa + 1t do fundo): ao empilhar
2 caixas de mesma base C x L, a lingueta da caixa de baixo entra no entalhe da caixa de cima e a pilha trava nos
2 sentidos (delivery de confeitaria: torre de caixas de alturas diferentes que nao desliza na bag/carro).
A lingueta sai do mesmo papel da faixa do topo e da lateral interna (corte unico, sem refugo).
C x L x A = medida interna. Uso: python X0007_caixa_empilha_trava.py C L A [t] [--var saliencia=8]"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'estruturas'))
import numpy as np
from molderto import Structure, Piece, R, rect, fillet, cli
from molderto_ondulado import caixa_parede_dupla
from molderto import rrect
from shapely.geometry import Polygon as _P, box as _box

CODE, SLUG = 'X0007', 'caixa_empilha_trava'
SIZES = [(160, 160, 60), (160, 160, 90), (220, 220, 100)]


def _poly(g):
    if g.geom_type != 'Polygon': g = max(g.geoms, key=lambda z: z.area)
    g = g.simplify(0.005)
    return [(R(x), R(y)) for x, y in g.exterior.coords[:-1]]


def build(C, L, A, t=0.4, saliencia='auto'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    s = (8.0 if A <= 80 else 10.0) if saliencia == 'auto' else float(saliencia)
    assert 6 <= s <= 14, 'saliencia da lingueta entre 6 e 14 mm'
    assert C >= 100 and L >= 130 and 40 <= A <= 160, 'minimos: C 100, L 130 (lingueta entre as fendas das laterais); A entre 40 e 160'
    assert t <= 0.5, 'invencao em cartao (t <= 0,5 mm)'
    st = Structure(CODE, SLUG, 'Caixa Empilha-Trava (torre que nao desliza)', 'Stack-Lock Box (sliding-proof stacking)', 'Exclusivas Molderto',
                   'invencao Molderto (corpo tipo correio FEFCO 0427 em cartao, sem cola + lingueta/entalhe de empilhar nas laterais)',
                   {'C': C, 'L': L, 'A': A}, t, 'Cartao triplex/duplex 350-400 g (fibra paralela ao comprimento C)', {'saliencia': s, 'saliencia_opcoes': 'auto (8 mm ate A 80; 10 mm acima) | 6 a 14 mm'},
                   ['Vincar todas as linhas azuis. Destacar a lingueta de cada lateral (ela sai do meio da faixa do topo).',
                    'Levantar a Frente e o Verso; dobrar as 4 orelhas para dentro.',
                    'Levantar cada lateral e ROLAR a lateral interna por cima das orelhas, encaixando as linguetas de baixo nas fendas do fundo. A lingueta de empilhar continua RETA, em pe, no meio do topo da lateral.',
                    'Rolar a frente interna e encaixar nas fendas do fundo.',
                    'Encher a caixa. Fechar a tampa: os 2 entalhes da borda da tampa abracam as 2 linguetas de empilhar; abas laterais por dentro, lingueta da tampa por tras da frente.',
                    'EMPILHAR: caixas de MESMA base C x L (alturas podem ser diferentes). Baixar a caixa de cima reto, com os entalhes de baixo das laterais sobre as linguetas da caixa de baixo, ate assentar na tampa.',
                    'DESEMPILHAR: levantar a caixa de cima na vertical.'])
    pc = Piece('caixa', 'Caixa', 'Box')
    i = caixa_parede_dupla(pc, C, L, A, t, rolar=('E', 'D', 'F'), tampa=True, folga=0.5)
    Bx, By, H, Hi, Hv, wE, Y0, Ty, wS = i['Bx'], i['By'], i['H'], i['Hi'], i['Hv'], i['wE'], i['Y0'], i['Ty'], i['wS']
    yi0 = R(t + 0.5); yi1 = R(By - t - 0.5)
    # (banca corte 29/11) linguetas das laterais internas a 1/4 e 3/4 (no lugar de 1/3 e 2/3): ponte >= 6 mm entre o entalhe de empilhar e as fendas
    wt = R(max(12, min(25, 0.12 * C))); Tl = i['Tl']
    rem = [c for c in pc.extra_cuts if c['nome'] == 'fenda de travamento' and (max(p[0] for p in c['pts']) < 5 or min(p[0] for p in c['pts']) > Bx - 5) and min(p[1] for p in c['pts']) > -0.5]
    pc.extra_cuts = [c for c in pc.extra_cuts if c not in rem]
    remp = [c['pts'] for c in rem]
    pc.no_art = [n for n in pc.no_art if n['poly'] not in remp]
    css = [R(yi0 + (yi1 - yi0) * 0.25), R(yi0 + (yi1 - yi0) * 0.75)]
    for lado, xb, sg in (('E', 0.0, -1), ('D', Bx, 1)):
        xo = R(xb + sg * H); x1 = R(xo + sg * wE)
        seq = [((yi0, 0.0), 0)]
        for c_ in css:
            a_, b_ = c_ - wt / 2, c_ + wt / 2
            seq += [((a_ - 1.0, 0.0), 1.0), ((a_, Tl), 0.8), ((b_, Tl), 0.8), ((b_ + 1.0, 0.0), 1.0)]
        seq.append(((yi1, 0.0), 0)); seq = seq[::-1]
        far = [(R(x1 + sg * (Hi + v)), R(u)) for (u, v), r_ in seq]
        rd = {k + 2: r_ for k, (p_, r_) in enumerate(seq) if r_}
        pc.panels['P' + lado + 'I'].pts = fillet([(x1, yi0), (x1, yi1)] + far, rd)
        for c_ in css:
            a0 = R(xb - sg * 1.0); a1 = R(xb + sg * (wE + t / 2 + 1.0))
            sl = rrect(min(a0, a1), R(c_ - wt / 2 - 0.75), max(a0, a1), R(c_ + wt / 2 + 0.75), 1.0)
            pc.extra_cuts.append({'pts': sl, 'closed': True, 'nome': 'fenda de travamento'})
            pc.no_art.append({'poly': sl, 'motivo': 'fenda de travamento (furo)', 'tipo': 'proibido'})
    ylim = R(css[0] + wt / 2 + 0.75)
    fol = 1.0                                              # (inventor) folga lateral dos entalhes = 1 mm por lado
    w = R(min(40.0, 0.2 * L, 2 * (By / 2 - ylim - 6.0) - 2 * fol))   # largura da lingueta (ponte >= 6 mm ate as fendas)
    assert w >= 25, 'lingueta < 25 mm: aumente L'
    st_ = R((Hv - H) + t + s)                              # altura da lingueta acima do vinco do topo (tampa + saliencia)
    cc = R(min(3.0, 0.3 * s))                              # chanfro da ponta (entra facil no entalhe)
    yc = R(By / 2); ya = R(yc - w / 2); yb = R(yc + w / 2)
    wn = R(w + 2 * fol); hn = R(s + 1.5)                   # entalhe de baixo: folga vertical 1,5 (a caixa assenta na tampa, nao na lingueta)
    dn = 1.8                                               # (banca vinco) entalhe no fundo 1,8 mm (parede inclinada 1 grau nao raspa)
    din = R(st_ + 8.0)                                     # (banca vinco) lingueta DUPLA: metade de dentro dobra 180 na ponta e desce 8 mm abaixo do topo da lateral
    na0 = R(yc - wn / 2); na1 = R(yc + wn / 2)
    pe = pc.box['planos_extra']
    for lado, xb, sg in (('E', 0.0, -1), ('D', Bx, 1)):
        P_ = 'P' + lado; S_ = 'S' + lado; I_ = P_ + 'I'
        xo = R(xb + sg * H)
        # lingueta: continua a parede externa alem do vinco do topo
        fx = R(xo + sg * st_)
        tl = [(xo, ya), (fx, ya), (fx, yb), (xo, yb)]
        ti = [(fx, ya), (R(fx + sg * 1.0), R(ya + 1.0)), (R(fx + sg * (din - cc)), R(ya + 1.0)), (R(fx + sg * din), R(ya + 1.0 + cc)), (R(fx + sg * din), R(yb - 1.0 - cc)), (R(fx + sg * (din - cc)), R(yb - 1.0)), (R(fx + sg * 1.0), R(yb - 1.0)), (fx, yb)]
        tab = _P(tl).union(_P(ti))
        # faixa do topo: dividida em 2 (o meio vira lingueta)
        Sp = pc.panels[S_]; Ip = pc.panels[I_]
        sp = _P(Sp.pts).difference(tab.buffer(0.0))
        parts = sorted([g for g in getattr(sp, 'geoms', [sp])], key=lambda g: g.centroid.y)
        assert len(parts) == 2
        ax0 = Sp.axis
        lo_ax = sorted([ax0[0], ax0[1]], key=lambda p: p[1])
        del pc.panels[S_]
        pc.add(S_ + '1', Sp.pt, Sp.en, 'reforco', _poly(parts[0]), P_, [lo_ax[0], (xo, ya)], 90)
        pc.add(S_ + '2', Sp.pt, Sp.en, 'reforco', _poly(parts[1]), P_, [(xo, yb), lo_ax[1]], 90)
        for k_ in ('1', '2'): pc.panels[S_ + k_].vinco_recuo = (1.0, 1.0)   # (banca vinco) vinco para 1 mm antes do corte da lingueta (nao racha)
        # lateral interna: entalhe no topo (o papel da lingueta)
        Ip.pts = _poly(_P(Ip.pts).difference(tab))
        x1 = R(xo + sg * wE)
        Ip.parent = S_ + '1'; Ip.axis = [(x1, yi0), (x1, ya)]; Ip.vinco_recuo = (1.0, 1.0)   # (banca corte r2) vinco faixa/lateral interna tambem para 1 mm antes do corte
        pc.vincos_extra.append({'id': 'V' + I_ + '2', 'pts': [(x1, yb), (x1, yi1)], 'nota': 'segundo trecho do vinco faixa do topo / lateral interna (a lingueta interrompe a faixa)'})
        # parede externa: + lingueta no topo; - entalhe na borda de baixo
        full = _P(pc.panels[P_].pts)
        pc.panels[P_].pts = _poly(full.union(_P(tl)))
        pc.add('L' + lado, 'Lingueta de empilhar (metade de dentro)', 'Stacking tab (inner half)', 'reforco', ti, P_, [(fx, ya), (fx, yb)], 180)
        pc.panels[P_].cover = [(R(x), R(y)) for x, y in full.exterior.coords[:-1]]
        win = fillet([(R(xb - sg * dn), na0), (R(xb + sg * hn), na0), (R(xb + sg * hn), na1), (R(xb - sg * dn), na1)], {0: 0.5, 1: 1.5, 2: 1.5, 3: 0.5})
        if sg > 0: win = win[::-1]
        pc.extra_cuts.append({'pts': win, 'closed': True, 'nome': 'entalhe de empilhar (recebe a lingueta da caixa de baixo)'})
        pc.no_art.append({'poly': win, 'motivo': 'entalhe de empilhar (furo)', 'tipo': 'proibido'})
        pc.so_cor.append('L' + lado)                    # (banca arte r2) os 9 mm de cima aparecem por dentro da lingueta: so cor
        pc.no_art.append({'poly': tl, 'motivo': 'lingueta de empilhar (entra no entalhe da caixa de cima): so cor', 'tipo': 'evitar_texto'})
        pc.no_art.append({'poly': [(R(xb - sg * 0.01), na0), (R(xb + sg * (hn + 3)), na0), (R(xb + sg * (hn + 3)), na1), (R(xb - sg * 0.01), na1)], 'motivo': 'borda do entalhe de empilhar: sem texto', 'tipo': 'evitar_texto'})
    # fundo: entalhe de 1 espessura nas 2 bordas laterais
    # entalhe x fendas de travamento das laterais internas (sobra minima de 3 mm)
    fend = [c for c in pc.extra_cuts if c['nome'] == 'fenda de travamento']
    gap = min(_P(c['pts']).distance(_box(-hn, na0, Bx + hn, na1)) for c in fend)
    pc.checks.append(('janela de empilhar longe das fendas do fundo (>= 6 mm, medido na faca)', R(gap), R(max(gap, 6.0)), 0.001))
    # ---- tampa: entalhe na borda (x = 0 e x = Bx) onde a lingueta atravessa; faixas laterais da tampa divididas
    pc.orient_axes(); f3 = pc.fold3d()
    TT = f3['T'][0]; Ti = np.linalg.inv(TT)
    PEt = f3['PE'][0]
    q = PEt @ np.array([R(-H), yc, 0, 1])            # centro da base da lingueta no 3D
    loc = Ti @ q                                    # mesmo ponto na faca plana da tampa
    yct = R(loc[1])
    nt0 = R(yct - wn / 2); nt1 = R(yct + wn / 2)
    dT = 1.8
    for lado, xe, sg in (('E', 0.0, -1), ('D', Bx, 1)):
        win = fillet([(R(xe + sg * (wS + 1.0)), nt0), (R(xe - sg * dT), nt0), (R(xe - sg * dT), nt1), (R(xe + sg * (wS + 1.0)), nt1)], {0: 1.0, 1: 1.0, 2: 1.0, 3: 1.0})   # (banca corte) janela passa 1 mm do vinco da aba, 4 cantos R1
        if sg < 0: win = win[::-1]
        pc.extra_cuts.append({'pts': win, 'closed': True, 'nome': 'entalhe da tampa (a lingueta de empilhar atravessa)'})
        pc.no_art.append({'poly': win, 'motivo': 'entalhe da tampa (furo)', 'tipo': 'proibido'})
        pc.no_art.append({'poly': [(R(xe + sg * 0.01), nt0), (R(xe - sg * (dT + 3)), nt0), (R(xe - sg * (dT + 3)), nt1), (R(xe + sg * 0.01), nt1)], 'motivo': 'borda do entalhe da tampa: sem texto', 'tipo': 'evitar_texto'})
    for k in list(pc.panels):
        if k.startswith('SE') or k.startswith('SD'):
            if k not in pc.so_cor: pc.so_cor.append(k)
    pc.so_cor = [k for k in pc.so_cor if k in pc.panels]
    pc.box['fora_ok'] = ('PE', 'PD', 'LE', 'LD')
    # (banca arte) na pilha a tampa fica coberta: logo principal na FRENTE; tampa secundaria (atrito: sugerir verniz)
    for x_ in pc.art:
        if x_['panel'] == 'T': x_['principal'] = False; x_['nota'] = 'topo da tampa: na pilha fica coberto pela caixa de cima e sofre atrito (sugerir verniz); arte secundaria'
        if x_['panel'] == 'PF': x_['principal'] = True; x_['nota'] = 'FRENTE = face principal (e o que aparece com as caixas empilhadas)'
    # ---- conferencias 3D da trava
    pc.orient_axes(); f3 = pc.fold3d()
    z_tampa = float(np.mean(f3['T'][1][:, 2]))
    zs = []
    for P_ in ('PE', 'PD'):
        Pw = f3[P_][1]
        zs.append(float(np.max(np.abs(Pw[:, 2]))))
    sal = min(zs) - abs(z_tampa) - t                    # quanto a lingueta passa da face de cima da tampa (modelo + espessura da tampa)
    folga_topo = R(hn - sal)                          # pilha virtual: caixa de cima assentada na tampa (+ t) -> sobra entre a ponta da lingueta e o topo do entalhe
    pc.checks += [('lingueta passa da face de cima da tampa = saliencia (3D, mm)', R(sal), R(s), 0.3),
                  ('pilha virtual: ponta da lingueta abaixo do topo do entalhe de cima (folga ~1,5 mm)', folga_topo, 1.5, 0.3),
                  ('entalhe da tampa alinhado com a lingueta (3D, mm)', R(abs(float((TT @ np.array([0.0, yct, 0, 1]))[1]) - yc)), 0.0, 0.05),
                  ('entalhe de baixo mais alto que a saliencia (folga vertical 1,5)', hn, s + 1.5, 0.01),
                  ('entalhe de baixo mais largo que a lingueta (folga 1 mm por lado)', wn, w + 2.0, 0.01),
                  ('ponte entre o entalhe de empilhar e a fenda do fundo (>= 6 mm)', R(na0 - ylim), R(max(na0 - ylim, 6.0)), 0.001),
                  ('lingueta dupla: metade de dentro desce 8 mm abaixo do topo da lateral', R(din - st_), 8.0, 0.01)]
    st.params['nota_producao'] = 'dobra de 180 graus na ponta da lingueta (LE/LD): na faca de producao usar VINCO DUPLO (2 linhas a ~0,8 mm) em cartao 400 g (no exemplo: traco unico)'
    st.params.update({'lingueta': {'largura': w, 'altura_total': st_, 'saliencia': s, 'centro_y': yc}, 'entalhe': {'largura': wn, 'altura': hn, 'fundo': dn}})
    pc.cotas_v = [(-H, 0, '%g' % H), (0, By, '%g' % By), (By, Y0, '%g' % (Y0 - By)), (Y0, R(Y0 + Ty), '%g' % Ty)]
    pc.cotas_h = [(R(-H - st_), -H, '%g' % st_), (-H, 0, '%g' % H), (0, Bx, '%g' % Bx), (Bx, Bx + H, '%g' % H)]
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
