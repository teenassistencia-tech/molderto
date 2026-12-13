# -*- coding: utf-8 -*-
"""E0116 - Display de chao com prateleiras (expositor de papelao ondulado, sem cola no corpo e nas prateleiras).
CORPO (1 peca): Costas + 2 Laterais + 2 Colunas de frente (dobram 90 graus para dentro e dao rigidez) e TESTEIRA
integrada: as Costas sobem acima das laterais, passam por uma faixa (vinco duplo) e descem por DENTRO como camada
interna - o lado impresso dessa camada fica virado para o cliente (logo principal). A camada interna desce ate logo
acima da prateleira de cima e e travada pelas linguetas de tras dessa prateleira (atravessam as 2 camadas).
PRATELEIRAS (N iguais): bandeja sem cola - fundo, frente rolada (2 camadas, linguetas nas fendas do fundo), abas
laterais e de tras levantadas; as abas terminam em LINGUETAS DE PENDURAR que dobram 90 graus para fora e entram em
fendas horizontais das laterais e das costas (a prateleira fica pendurada nas fendas).
RODAPE (1 peca, colada): tubo de 4 paineis em pe no chao, sob a prateleira de baixo (apoio + frente impressa).
C x L x A = largura interna (entre as laterais) x profundidade interna (costas -> colunas) x altura das laterais.
Onda B (3 mm) ate A 1200; acima disso recomendado onda C (4) ou BC parede dupla (6,5).
Uso: python E0116_display_chao.py C L A [t] [--var prateleiras=auto|2..6] [--var testeira=auto|mm] [--var rodape=auto|mm] [--var frente=auto|mm]"""
import types
from molderto import Structure, Piece, R, fillet, rect, rrect, cli
from molderto_pecas import cola_recuada
from molderto_ondulado import _tabs_far_edge, _strip

CODE, SLUG = 'E0116', 'display_chao'
SIZES = [(300, 250, 1000), (400, 300, 1400), (500, 350, 1600)]


def _hang_tabs(x0, x1, y_edge, sgn, n, wt, tl):
    """borda livre com n linguetas de pendurar (largura wt, comprimento tl, raio 3 nas pontas, R1 na raiz).
    devolve (pts, raios, centros) e a lista de segmentos de vinco (raiz de cada lingueta)."""
    lo, hi = min(x0, x1), max(x0, x1)
    cs = [R(lo + (hi - lo) * (k + 1) / (n + 1)) for k in range(n)]
    seq = [((lo, y_edge), 0)]
    roots = []
    for c in cs:
        a, b = R(c - wt / 2), R(c + wt / 2)
        seq += [((a, y_edge), 0), ((a, R(y_edge + sgn * tl)), 3.0), ((b, R(y_edge + sgn * tl)), 3.0), ((b, y_edge), 0)]
        roots.append((a, b))
    seq.append(((hi, y_edge), 0))
    if x0 > x1: seq = seq[::-1]
    return [p for p, r in seq], {i: r for i, (p, r) in enumerate(seq) if r}, cs, roots


def _tab_raiz(xo, a, b, sg, Tl, horiz=True, rr=1.0):
    """lingueta de pendurar com raiz alargada em quarto de circulo R rr (canto interno da raiz nunca vivo: banca corte r1)
    e pontas R3. horiz=True: raiz vertical em x = xo, lingueta para sg*x; False: raiz horizontal em y = xo, lingueta para sg*y."""
    import math
    far = R(xo + sg * Tl)
    arc_b = [(R(xo + sg * rr * (1 - math.cos(math.radians(g)))), R(b + rr * (1 - math.sin(math.radians(g))))) for g in range(0, 91, 15)]
    arc_a = [(R(xo + sg * rr * (1 - math.cos(math.radians(g)))), R(a - rr * (1 - math.sin(math.radians(g))))) for g in range(90, -1, -15)]
    loc = [(xo, R(a - rr)), (xo, R(b + rr))] + arc_b[1:] + [(far, b), (far, a)] + arc_a[:-1]
    i_far = 2 + len(arc_b) - 1
    pts = fillet(loc, {i_far: 3.0, i_far + 1: 3.0})
    if not horiz: pts = [(y, x) for x, y in pts]
    ax = [(xo, R(a - rr)), (xo, R(b + rr))]
    if not horiz: ax = [(y, x) for x, y in ax]
    return pts, ax


def _prateleira(pc, Bx, By, t, hs, hf, Tl_s, Tl_b, wt, nb, nome):
    """bandeja da prateleira vista POR BAIXO (lado impresso do fundo para quem olha); paredes dobram para longe (z < 0 = para cima)."""
    pc.add('B', nome + ' - fundo (por baixo)', 'Shelf base (underside)', 'face', rect(0, 0, Bx, By))
    # frente rolada: PF (externa) | faixa SF (t + 0,5) | PFI (interna, com linguetas nas fendas do vinco fundo/frente)
    wV = R(t + 0.5)
    pc.add('PF', 'Frente da prateleira', 'Shelf front lip', 'face', rect(0, -hf, Bx, 0), 'B', [(0, 0), (Bx, 0)], 90)
    xi0, xi1 = R(t + 1.0), R(Bx - t - 1.0)            # entre as abas laterais levantadas
    cs_ = min(1.5, wV - 0.3)
    pc.add('SF', 'Topo da frente', 'Front lip top edge', 'reforco', _strip(xi0, xi1, R(-hf), -1, wV, cs_), 'PF', [(xi0 + cs_, R(-hf)), (xi1 - cs_, R(-hf))], 90)
    y1 = R(-hf - wV)
    Hi = R(hf - t - 0.5)
    Tl = R(t + 4.0)                       # (banca corte r1) lingueta da frente t + 4: atravessa o fundo e sobra
    nt = 2 if Bx < 380 else 3
    wtf = R(max(15, min(30, 0.08 * Bx)))
    tp, rd, cs = _tabs_far_edge(xi1, xi0, R(y1 - Hi), -1, nt, wtf, Tl)
    pts = fillet([(xi0, y1), (xi1, y1)] + tp, {k + 2: v for k, v in rd.items()})
    pc.add('PFI', 'Frente - camada interna', 'Front lip - inner layer', 'reforco', pts, 'SF', [(xi0, y1), (xi1, y1)], 90)
    for cc in cs:
        s_ = rrect(R(cc - wtf / 2 - 1.0), -1.0, R(cc + wtf / 2 + 1.0), R(wV + t + 2.0), 1.0)
        pc.extra_cuts.append({'pts': s_, 'closed': True, 'nome': 'fenda da frente rolada'})
        pc.no_art.append({'poly': s_, 'motivo': 'fenda de travamento da frente (furo)', 'tipo': 'proibido'})
    # abas laterais (x < 0 e x > Bx): de 2t + 1,5 (atras da camada interna da frente) ate By - 1 ; linguetas de pendurar para fora
    ya, yb = R(2 * t + 1.5), R(By - t / 2 - 1.0)     # (banca vinco r2) AE/AD nao cruzam AT ao girar
    out = {'tabs_lat': None, 'tabs_tras': None}
    for lado, xe, sg in (('E', 0.0, -1), ('D', Bx, 1)):
        xo = R(xe + sg * hs)
        pid = 'A' + lado
        nome_ = 'Aba lateral'
        # contorno: raiz (xe, ya)-(xe, yb) ; borda livre em x = xo com 2 linguetas
        cs = [R(ya + (yb - ya) * (k + 1) / 3) for k in range(2)]
        pts = [(xe, ya), (xe, yb), (xo, R(yb - 3)), (xo, R(ya + 3))]
        pc.add(pid, nome_, 'Side flap', 'reforco', pts, 'B', [(xe, ya), (xe, yb)], 90)
        for i, c in enumerate(cs):
            a, b = R(c - wt / 2), R(c + wt / 2)
            tid = 'L' + lado + str(i + 1)
            tq, ax = _tab_raiz(xo, a, b, sg, Tl_s)
            pc.add(tid, 'Lingueta de pendurar', 'Hanging tab', 'reforco', tq, pid, ax, -90)
        out['tabs_lat'] = cs
    # aba de tras: entre as abas laterais (t + 1 de cada lado)
    xa, xb = R(t + 1.0), R(Bx - t - 1.0)
    yo = R(By + hs)
    pc.add('AT', 'Aba de tras', 'Back flap', 'reforco', [(xa, By), (xb, By), (R(xb - 3), yo), (R(xa + 3), yo)], 'B', [(xa, By), (xb, By)], 90)
    csb = [R(xa + (xb - xa) * (k + 1) / (nb + 1)) for k in range(nb)]
    for i, c in enumerate(csb):
        a, b = R(c - wt / 2), R(c + wt / 2)
        tq, ax = _tab_raiz(yo, a, b, 1, Tl_b, horiz=False)
        pc.add('LT' + str(i + 1), 'Lingueta de pendurar', 'Hanging tab', 'reforco', tq, 'AT', ax, -90)
    out['tabs_tras'] = csb
    out.update({'wV': wV, 'Hi': Hi, 'y1': y1, 'xi0': xi0, 'xi1': xi1, 'wtf': wtf, 'Tlf': Tl})
    return out


def build(C, L, A, t=3.0, prateleiras='auto', testeira='auto', rodape='auto', frente='auto'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert 2.5 <= t <= 7.0, 'papelao ondulado de 2,5 a 7 mm (B, C, BC)'
    assert 250 <= C <= 700 and 200 <= L <= 450 and 700 <= A <= 1700, 'medidas: C 250 a 700, L 200 a 450, A 700 a 1700 mm'
    Wc = R(C + t)                          # costas vinco a vinco
    D = R(L + t)                           # lateral vinco a vinco (costas -> coluna)
    wc = R(max(40, min(70, round(0.12 * C))))      # coluna da frente
    Ht = R(max(150, min(320, round(0.5 * C)))) if testeira == 'auto' else R(float(testeira))
    assert 100 <= Ht <= 400, 'testeira de 100 a 400 mm'
    Hr = R(max(80, min(150, round(0.08 * A)))) if rodape == 'auto' else R(float(rodape))
    assert 60 <= Hr <= 250, 'rodape de 60 a 250 mm'
    n = int(max(2, min(6, round((A - Hr) / 300.0)))) if prateleiras == 'auto' else int(prateleiras)
    assert 2 <= n <= 6
    p = R((A - Hr) / n)                    # passo entre prateleiras (= vao livre acima da de cima)
    assert p >= 180, 'pouco espaco entre prateleiras (< 180 mm): diminua prateleiras'
    hf = R(max(35, min(70, round(0.15 * L)))) if frente == 'auto' else R(float(frente))
    hs = R(max(40, min(60, round(0.12 * L))))       # altura das abas laterais/tras da prateleira
    wt = R(max(30 if t >= 4 else 25, min(40, round(0.08 * L))))       # largura das linguetas de pendurar
    wV = R(t + 0.5)                        # faixa do topo da testeira (vao entre as 2 camadas)
    Tl_s = R(1.5 * t + 13.0)               # (banca vinco r1) do meio da aba ate a face de fora da lateral = 1 + 1,5t; sobram 12 para fora
    gap_b = R(2.5 * t + 1.5)               # = (t + 0,5) + 1,5t + 1          # (banca vinco r1) vinco da aba de tras -> plano das costas (camada interna + folga 1)
    Tl_b = R(gap_b + t + 12.0 - t / 2)     # lingueta de tras: atravessa folga + camada interna + costas e sobra ~12
    nb = 2 if C < 350 else 3              # (banca vinco r1) 3 linguetas de tras a partir de C 350
    # prateleira
    Bx = R(C - 2.0 - t)                    # 1 mm de folga de cada lado
    By = R(L - wV - 2 * t - 2.5)           # cabe entre a camada interna da testeira e as colunas (folga 1,5 na frente / 1 atras)
    zs = [R(Hr + k * p) for k in range(n)]           # altura da face de baixo de cada prateleira (chao = 0)
    ztop = zs[-1]
    wG = R(2 * t + 0.5)                    # (banca vinco r2) faixa do gancho: 2 dobras de 90 graus abracam a costas (t) + folga 0,5
    Hi = R(A + Ht + t / 2 - (ztop + t + 2.0))   # testeira interna: vinco do gancho t/2 acima do topo das costas; pe 2 mm acima do fundo da prateleira de cima
    st = Structure(CODE, SLUG, 'Display de chão com prateleiras (expositor de papelão)', 'Floor display stand with shelves (corrugated)', 'Display de balcão',
                   'floor display unit (FDU) / display de chao: corpo sem cola (costas + laterais + colunas de frente, testeira integrada de 2 camadas) + N prateleiras sem cola penduradas por linguetas em fendas + rodape colado (tubo)',
                   {'C': C, 'L': L, 'A': A, 'prateleiras': n, 'testeira': Ht, 'rodape': Hr, 'frente': hf}, t,
                   'Papelao ondulado onda B (3 mm) ate A 1200 / carga leve; onda C (4 mm) ou BC parede dupla (6,5 mm) acima disso. Onda VERTICAL no corpo.',
                   {'prateleiras': prateleiras if prateleiras == 'auto' else str(n), 'testeira': testeira, 'rodape': rodape, 'frente': frente}, [])
    # ---------------- CORPO
    pc = Piece('corpo', 'Corpo (costas + laterais + testeira) - onda na vertical', 'Body (back + sides + header) - flute vertical')
    HT = R(A + Ht)
    pc.add('PV', 'Costas (por fora) + testeira', 'Back (outside) + header', 'face', rect(0, 0, Wc, HT))
    # vista por fora (por tras): x < 0 = lateral DIREITA de quem olha o display de frente
    cr = 3.0
    import math
    rr = 2.0     # (banca corte r1) canto interno topo da lateral x costas (a costas continua subindo): raio R2 que sobe pela borda das costas
    arcD = [(R(-rr + rr * math.cos(math.radians(g))), R(A + rr - rr * math.sin(math.radians(g)))) for g in range(0, 91, 15)]
    arcE = [(R(Wc + rr - rr * math.cos(math.radians(g))), R(A + rr - rr * math.sin(math.radians(g)))) for g in range(90, -1, -15)]
    pc.add('LD', 'Lateral direita', 'Right side', 'face', [(-D, 0), (0, 0), (0, R(A + rr))] + arcD[1:] + [(-D, A)], 'PV', [(0, 0), (0, A)], 90)
    pc.add('CD', 'Coluna da frente (direita)', 'Front column (right)', 'face', fillet([(-D, 0), (-D, A), (R(-D - wc), A), (R(-D - wc), 0)], {2: cr}), 'LD', [(-D, 0), (-D, A)], 90)
    pc.add('LE', 'Lateral esquerda', 'Left side', 'face', [(Wc, 0), (R(Wc + D), 0), (R(Wc + D), A)] + arcE[:-1] + [(Wc, R(A + rr))], 'PV', [(Wc, 0), (Wc, A)], 90)
    pc.add('CE', 'Coluna da frente (esquerda)', 'Front column (left)', 'face', fillet([(R(Wc + D), 0), (R(Wc + D + wc), 0), (R(Wc + D + wc), A), (R(Wc + D), A)], {2: cr}), 'LE', [(R(Wc + D), 0), (R(Wc + D), A)], 90)
    xi0, xi1 = R(t + 0.5), R(Wc - t - 0.5)
    cs_ = min(1.5, wV - 0.3)
    # (banca corte r1) camada interna da testeira = PECA SEPARADA (folha do corpo menor): painel do cliente + faixa + aba de tras que
    # engancha por cima das costas. Coordenadas da peca: x = 0 em xi0; y = altura - (HT - Hi) (fundo da camada no y = 0)
    Wt = R(xi1 - xi0)
    Ho = 60.0
    ti = Piece('testeira', 'Testeira interna (lado do cliente) - engancha nas costas', 'Header inner panel (customer side) - hooks over the back')
    ti.add('TI', 'Testeira (lado do cliente)', 'Header (customer side)', 'face', fillet([(0, 0), (Wt, 0), (Wt, Hi), (0, Hi)], {0: 5.0, 1: 5.0}))
    ti.add('SV', 'Topo da testeira (gancho)', 'Header top (hook)', 'reforco', _strip(0, Wt, Hi, 1, wG, cs_), 'TI', [(cs_, Hi), (R(Wt - cs_), Hi)], 90)
    ti.add('TO', 'Aba de tras (por fora das costas)', 'Back hook flap (outside the back)', 'reforco',
           fillet([(0, R(Hi + wG)), (Wt, R(Hi + wG)), (Wt, R(Hi + wG + Ho)), (0, R(Hi + wG + Ho))], {2: 5.0, 3: 5.0}), 'SV', [(0, R(Hi + wG)), (Wt, R(Hi + wG))], 90)
    yb_ti = R(HT + t / 2 - Hi)             # altura (do chao) do pe da testeira interna enganchada
    # fendas de pendurar: laterais (2 por prateleira de cada lado) e costas (nb por prateleira; na de cima tambem na camada interna)
    fx0 = R((Wc - Bx) / 2)                 # x da prateleira (vinco) nas costas
    sh = R(t + 2.5)                        # altura da fenda (lingueta t + folga)
    nfend = 0
    fend_lat = []; fend_cos = []
    for k, z in enumerate(zs):
        zc = R(z + t / 2 + hs)             # altura do vinco da lingueta (prateleira apoiada)
        za, zb = R(zc - t / 2 - 0.5), R(zc + t / 2 + 4.5)   # (banca r1) folga em cima: a lingueta entra girando com a aba
        # laterais: profundidade a partir do plano das costas = gap_b - t/2 + (By - y)
        for c in (R(2 * t + 1.5 + (By - t / 2 - 1.0 - 2 * t - 1.5) * (j + 1) / 3) for j in range(2)):
            dz = R(gap_b - t / 2 + (By - c))
            for xc in (R(-dz), R(Wc + dz)):
                s_ = rrect(R(xc - wt / 2 - 2.0), za, R(xc + wt / 2 + 2.0), zb, 1.0)
                pc.extra_cuts.append({'pts': s_, 'closed': True, 'nome': 'fenda de pendurar (prateleira %d)' % (k + 1)}); nfend += 1
                fend_lat.append(s_)
                pc.no_art.append({'poly': s_, 'motivo': 'fenda de pendurar da prateleira (furo)', 'tipo': 'proibido'})
        csb = [R(t + 1.0 + (Bx - 2 * t - 2.0) * (j + 1) / (nb + 1)) for j in range(nb)]
        zbc = R(zc + t / 2 + 5.5)          # (banca vinco r2) costas/testeira: a ponta da LT passa mais alto no giro da aba de tras
        for c in csb:
            xc = R(fx0 + c)
            s_ = rrect(R(xc - wt / 2 - 1.0), za, R(xc + wt / 2 + 1.0), zbc, 1.0)
            pc.extra_cuts.append({'pts': s_, 'closed': True, 'nome': 'fenda de pendurar (prateleira %d)' % (k + 1)}); nfend += 1
            pc.no_art.append({'poly': s_, 'motivo': 'fenda de pendurar da prateleira (furo)', 'tipo': 'proibido'})
            fend_cos.append(s_)
            if k == n - 1:     # camada interna: altura h -> y = y1 + (HT - h)
                s2 = rrect(R(xc - xi0 - wt / 2 - 1.5), R(za - yb_ti - 0.5), R(xc - xi0 + wt / 2 + 1.5), R(zbc - yb_ti + 0.5), 1.0)   # (banca corte r1) +1 de folga (alinha com a costas)
                ti.extra_cuts.append({'pts': s2, 'closed': True, 'nome': 'fenda de pendurar (prateleira de cima)'}); nfend += 1
                ti.no_art.append({'poly': s2, 'motivo': 'fenda de pendurar (furo)', 'tipo': 'proibido'})
                assert R(za - yb_ti - 0.5) >= 8, 'fenda perto da borda de baixo da testeira interna'
    pc.box = {'bbox': (0, Wc, 0, HT, -D, 0), 'bbox_cobertura': (0, Wc, 0, A, -D, 0), 'faces': ['x0', 'x1', 'z1'],
              'planos_extra': {'frente': (2, -D)}}
    # testeira interna: caixa = painel no plano z = 0 (lado do cliente), faixa e aba de tras atras
    ti.box = {'bbox': (0, Wt, 0, Hi, -wG, 0), 'faces': ['z1'], 'planos_extra': {'tras': (2, -wG)}}
    pad = R(max(15, 0.06 * C))
    yA = R(Hi - Ht)                        # altura A (topo das laterais) na peca
    alogo = rect(R(pad), R(yA + 0.12 * Ht), R(Wt - pad), R(Hi - 0.18 * Ht))
    ti.art.append({'panel': 'TI', 'up3d': (0, 1, 0), 'principal': True, 'area_logo': alogo,
                   'nota': 'TESTEIRA (lado do cliente): logo/titulo na faixa de cima (%g mm, acima das laterais); abaixo dela o painel continua ate a prateleira de cima (fundo do vao de cima, visivel atras dos produtos)' % Ht})
    ti.no_art.append({'poly': rect(0, 0, Wt, R(hs + t + 8.0)), 'tipo': 'evitar_texto', 'motivo': 'pe da testeira coberto pela aba de tras da prateleira de cima (%g mm)' % hs})
    ti.so_cor += ['SV', 'TO']
    ti.so_cor_info = {'SV': {'cor_de': 'TI', 'nota': 'topo da testeira (borda): so cor'}, 'TO': {'cor_de': 'PV', 'cor_de_peca': 'corpo', 'nota': 'aba que desce por tras das costas: so cor (a cor das costas)'}}
    ti.cotas_h = [(0, Wt, '%g' % Wt)]
    ti.cotas_v = [(0, Hi, '%g' % Hi), (Hi, R(Hi + wG), '%g' % wG), (R(Hi + wG), R(Hi + wG + Ho), '%g' % Ho)]
    ti.checks += [('testeira interna (enganchada) termina 2 mm acima do fundo da prateleira de cima', yb_ti, R(ztop + t + 2.0), 0.01),
                  ('gancho: faixa = 2t + 0,5 (abraca a costas com 2 dobras de 90)', wG, 2 * t + 0.5, 0.01)]
    pc.no_art.append({'poly': rect(0, R(HT - Ho - 3.0), Wc, HT), 'tipo': 'evitar_texto', 'motivo': 'topo das costas coberto por fora pela aba de tras da testeira interna (%g mm)' % Ho})
    # evitar texto em volta das fendas (pontas das linguetas saem ~12 mm)
    for s_ in fend_lat + fend_cos:
        xs_ = [p[0] for p in s_]; ys_ = [p[1] for p in s_]
        pc.no_art.append({'poly': rect(R(min(xs_) - 15), R(min(ys_) - 15), R(max(xs_) + 15), R(max(ys_) + 15)), 'tipo': 'evitar_texto', 'motivo': 'ponta da lingueta sai pela fenda (~12 mm)'})
    pc.art.append({'panel': 'CD', 'up3d': (0, 1, 0), 'nota': 'coluna da frente direita (estreita, %g mm): faixa vertical de cor / texto em pe girado' % wc})
    pc.art.append({'panel': 'CE', 'up3d': (0, 1, 0), 'nota': 'coluna da frente esquerda (estreita, %g mm)' % wc})
    pc.art.append({'panel': 'LD', 'up3d': (0, 1, 0), 'nota': 'lateral direita (por fora): arte lateral; as fendas e as pontas das linguetas aparecem'})
    pc.art.append({'panel': 'LE', 'up3d': (0, 1, 0), 'nota': 'lateral esquerda (por fora)'})
    pc.art.append({'panel': 'PV', 'up3d': (0, 1, 0), 'nota': 'costas (por fora, lado da parede) + testeira por tras: arte simples / dados'})
    pc.cotas_h = [(R(-D - wc), -D, '%g' % wc), (-D, 0, '%g' % D), (0, Wc, '%g' % Wc), (Wc, R(Wc + D), '%g' % D), (R(Wc + D), R(Wc + D + wc), '%g' % wc)]
    pc.cotas_v = [(0, Hr, 'rodape %g' % Hr), (0, A, '%g' % A), (A, HT, '%g' % Ht)]
    pc.checks += [('costas vinco a vinco = C + t', Wc, C + t, 0.01), ('lateral vinco a vinco = L + t', D, L + t, 0.01),
                  ]
    # ---------------- PRATELEIRA
    pr = Piece('prateleira', 'Prateleira - CORTAR %d' % n, 'Shelf - CUT %d' % n)
    info = _prateleira(pr, Bx, By, t, hs, hf, Tl_s, Tl_b, wt, nb, 'Prateleira')
    Tl = info['Tlf']
    pr.box = {'bbox': (0, Bx, -0.0, By, -max(hf, hs), 0), 'faces': ['z1'], 'fora_ok': [k for k in pr.panels if k.startswith('L')] + ['PFI'],
              'planos_extra': {'frente': (1, 0.0), 'fi': (1, info['wV']), 'ae': (0, 0.0), 'ad': (0, Bx), 'at': (1, By),
                               'topo_f': (2, -hf), 'topo_a': (2, -hs)}}
    pr.box['bbox'] = (-Tl_s - hs, Bx + Tl_s + hs, -hf - 10, By + Tl_b + hs, -max(hf, hs) - 1, 0)
    pr.box['bbox_cobertura'] = (0, Bx, 0, By, -hf, 0)
    pr.art.append({'panel': 'PF', 'up3d': (0, 0, -1), 'nota': 'frente da prateleira (faixa para o cliente: preco, nome do produto)'})
    pr.so_cor += ['SF', 'PFI', 'AE', 'AD', 'AT']
    eh = R(wc - fx0 + 3.0)                 # (banca arte r1) pontas da frente atras das colunas
    for x0_, x1_ in ((0, eh), (R(Bx - eh), Bx)):
        pr.no_art.append({'poly': rect(x0_, -hf, x1_, 0), 'tipo': 'evitar_texto', 'motivo': 'ponta da frente atras da coluna do corpo (%g mm): so cor' % eh})
    pr.no_art.append({'poly': pr.panels['B'].pts, 'motivo': 'fundo da prateleira por baixo (so aparece de baixo); a face de cima e o verso do papelao', 'tipo': 'evitar_texto'})
    pr.cotas_h = [(R(-hs - Tl_s), -hs, '%g' % Tl_s), (-hs, 0, '%g' % hs), (0, Bx, '%g' % Bx), (Bx, R(Bx + hs), '%g' % hs), (R(Bx + hs), R(Bx + hs + Tl_s), '%g' % Tl_s)]
    pr.cotas_v = [(R(info['y1'] - info['Hi'] - Tl), info['y1'], '%g' % R(info['Hi'] + Tl)), (info['y1'], -hf, '%g' % info['wV']), (-hf, 0, '%g' % hf), (0, By, '%g' % By), (By, R(By + hs), '%g' % hs), (R(By + hs), R(By + hs + Tl_b), '%g' % Tl_b)]
    pr.checks += [('largura da prateleira = C - 2 - t (folga 1 mm por lado)', Bx, C - 2 - t, 0.01),
                  ('profundidade = L - (t + 0,5) - 2t - 2,5 (camada interna + folgas)', By, L - wV - 2 * t - 2.5, 0.01),
                  ('lingueta lateral (meio da aba ate fora da lateral 1 + 1,5t) sobra 12', R(Tl_s - (1 + 1.5 * t)), 12.0, 0.01),
                  ('camada interna da frente = frente - t - 0,5', info['Hi'], hf - t - 0.5, 0.01)]
    # ---------------- RODAPE (tubo colado)
    rd = Piece('rodape', 'Rodapé (base) - onda na vertical', 'Plinth (base) - flute vertical')
    Wr = R(Bx); Dr = R(By - 4.0)           # (banca vinco r2) 3 mm atras da frente da prateleira: a ponta da lingueta da frente nao apoia no rodape
    Hh = R(Hr)
    G = 30.0
    xs = [0, Wr, R(Wr + Dr), R(2 * Wr + Dr), R(2 * Wr + 2 * Dr - t)]
    nm = [('F', 'Frente do rodapé', 'Plinth front'), ('LE', 'Lateral do rodapé', 'Plinth side'), ('V', 'Verso do rodapé', 'Plinth back'), ('LD', 'Lateral do rodapé', 'Plinth side')]
    for i, (k, a, b) in enumerate(nm):
        par = None if i == 0 else nm[i - 1][0]
        rd.add(k, a, b, 'face', rect(xs[i], 0, xs[i + 1], Hh), par, [(xs[i], 0), (xs[i], Hh)] if i else None, 90)
    gy0, gy1 = 2.0, R(Hh - 2.0)
    gp = [(0, gy0), (-G, R(gy0 + 8)), (-G, R(gy1 - 8)), (0, gy1)]
    rd.add('COLA', 'Aba de cola', 'Glue flap', 'glue', gp, 'F', [(0, gy0), (0, gy1)], 90)
    gc = cola_recuada(gp, [(0, gy0), (0, gy1)], R(t + 1.0))
    rd.glue.append({'panel': 'COLA', 'target': 'LD', 'poly': gc, 'lado': 'frente', 'nota': 'cola PVA/hot melt no lado impresso da aba; gruda por dentro da lateral do rodape'})
    rd.no_art.append({'poly': gc, 'motivo': 'cola', 'tipo': 'proibido'})
    rd.box = {'bbox': (0, Wr, 0, Hh, -Dr, 0), 'faces': ['x0', 'x1', 'z0', 'z1']}
    for x0_, x1_ in ((0, eh), (R(Wr - eh), Wr)):
        rd.no_art.append({'poly': rect(x0_, 0, x1_, Hh), 'tipo': 'evitar_texto', 'motivo': 'ponta do rodape atras da coluna do corpo: so cor'})
    rd.art.append({'panel': 'F', 'up3d': (0, 1, 0), 'nota': 'frente do rodape (para o cliente, junto do chao): cor / site / @'})
    for k in ('LE', 'LD', 'V'):
        rd.no_art.append({'poly': rd.panels[k].pts, 'motivo': 'fica por dentro do corpo (nao aparece)', 'tipo': 'escondido_aceita_sangria'})
    rd.cotas_h = [(-G, 0, '%g' % G), (0, xs[1], '%g' % Wr), (xs[1], xs[2], '%g' % Dr), (xs[2], xs[3], '%g' % Wr), (xs[3], xs[4], '%g' % R(xs[4] - xs[3]))]
    rd.cotas_v = [(0, Hh, '%g' % Hh)]
    rd.checks += [('rodape = altura da prateleira de baixo', Hh, Hr, 0.01), ('rodape na largura = fundo da prateleira', Wr, Bx, 0.01)]
    st.pieces += [pc, ti, pr, rd]
    # ---------------- dados
    carga = 3 if t < 3.5 else (5 if t < 5 else 8)
    st.params['prateleiras_alturas_mm'] = zs
    st.params['passo_mm'] = p
    st.params['copias'] = {'corpo': 1, 'testeira': 1, 'prateleira': n, 'rodape': 1}
    st.params['faces_verso_visivel'] = [{'peca': 'corpo', 'painel': k, 'lado': 'verso', 'cor': 'kraft'} for k in ('PV', 'LD', 'LE', 'CD', 'CE')] + \
        [{'peca': 'prateleira', 'painel': k, 'lado': 'verso', 'cor': 'kraft'} for k in ('B', 'AE', 'AD', 'AT')]
    st.params['verso_visivel'] = ('verso SEM impressao (kraft/miolo) visivel: face de dentro das costas nos vaos de baixo, face de dentro das laterais e das colunas, '
                                  'face de cima do fundo das prateleiras e lado de dentro das abas AE/AD/AT; o 3D deve mostrar essas faces na cor do papelao, nunca a arte espelhada')
    st.params['fendas_corpo'] = nfend
    st.params['carga_max_kg_por_prateleira'] = carga
    st.params['por_fora_mm'] = [R(Wc + t), R(D + t), HT]
    st.params['onda'] = 'corpo e rodape: onda VERTICAL (canais em pe, aguentam o peso); prateleira: onda paralela a FRENTE (canais da esquerda para a direita, a prateleira nao enverga)'
    st.params['posicao_uso'] = ('display em pe no chao; corpo: costas no plano de tras, laterais para a frente ate as colunas; prateleira k com o fundo a %s mm do chao, '
                                'encostada a %g mm da face de fora das costas (centrada na largura), linguetas horizontais para fora nas fendas; rodape em pe no chao sob a prateleira de baixo, encostado no mesmo ponto'
                                % (', '.join('%g' % z for z in zs), gap_b))
    st.posicao_pecas = {'referencial': 'x = largura (0 = vinco costas/lateral direita, vista por tras), y = altura (0 = chao), z = profundidade (0 = face de fora das costas, negativo para a frente)',
                        'corpo': {'raiz': 'PV no plano z = 0, vista por tras; laterais dobram para a frente'},
                        'prateleira': {'copias_y_mm': zs, 'x_mm': [R(fx0), R(fx0 + Bx)], 'z_tras_mm': R(-gap_b), 'rotacao': 'fundo horizontal, frente rolada para o cliente'},
                        'testeira': {'x_mm': [xi0, xi1], 'y_mm': [yb_ti, R(HT + t / 2)], 'z_mm': R(-(1.5 * t + 0.5)), 'aba_tras_z_mm': R(t / 2), 'nota': 'painel TI em pe por dentro das costas (lado impresso para -z / cliente); faixa SV sobre o topo das costas; aba TO por fora das costas (z = 0)'},
                        'rodape': {'y_mm': [0, Hr], 'x_mm': [R(fx0), R(fx0 + Wr)], 'z_tras_mm': R(-gap_b)}}
    st.params['material_recomendado'] = 'onda B ate A 1000 (ate 3 kg/prateleira); onda C ate A 1200 (display leve); BC parede dupla (6,5) acima de 1200'
    st.params['aviso_site'] = ('Display de chao: carga maxima aprox. %d kg por prateleira com esta espessura (%s). Recomendado: onda B ate 1 m, BC parede dupla acima de 1,2 m. '
                               'Folha minima do corpo %g x %g mm (plotter/mesa de corte de ondulado).') % (
        carga, 'onda B' if t < 3.5 else ('onda C' if t < 5 else 'parede dupla BC'), R(2 * wc + 2 * D + Wc), HT)
    st.params['folha_minima_corpo_mm'] = [R(2 * wc + 2 * D + Wc), HT]
    st.montagem = [
        'Cortar 1 CORPO, 1 TESTEIRA INTERNA, %d PRATELEIRAS e 1 RODAPE. Corpo, testeira e rodape com a ONDA NA VERTICAL; prateleira com a onda paralela a frente. Vincar todas as linhas azuis (vinco duplo no topo da testeira interna e no topo da frente da prateleira).' % n,
        'CORPO: em pe, dobrar as 2 laterais para a frente (90 graus) e as 2 colunas para dentro (90 graus).',
        'TESTEIRA INTERNA: dobrar a faixa do topo e a aba de tras (2 x 90 graus = gancho). Enganchar por cima das costas: o painel impresso fica por DENTRO, virado para o cliente, e a aba de %g mm desce por FORA das costas. Alinhar as fendas da testeira com as fendas mais altas das costas.' % Ho,
        'RODAPE: colar a aba de cola por dentro da lateral (tubo) e colocar em pe no chao, dentro do corpo, encostado nas costas.',
        'PRATELEIRA (de baixo para cima): dobrar a frente para cima, rolar pela faixa e descer a camada interna encaixando as linguetas nas fendas do fundo. Dobrar as linguetas de pendurar 90 graus PARA FORA (para longe do fundo) e depois dobrar as abas laterais e a de tras para DENTRO, deitadas sobre o fundo (a de tras por cima).',
        'Colocar a prateleira dentro do corpo e segurar o fundo na altura das fendas. Girar a ABA DE TRAS ate 90 graus: as linguetas de tras entram nas fendas das costas (na prateleira de cima atravessam antes a testeira interna). Depois girar cada ABA LATERAL ate 90 graus: a lingueta entra na fenda da lateral (as fendas tem folga em cima para o giro). Soltar: a prateleira fica pendurada. A de baixo apoia tambem no rodape.',
        'Conferir que todas as linguetas passaram ~12 mm para fora e que a prateleira esta nivelada. Carga maxima aprox. %d kg por prateleira, distribuida.' % carga]
    st.layout = types.MethodType(_layout, st)
    return st


def _layout(self, gap=40):
    x = 0
    for pc in self.pieces:
        pc.orient_axes()
        b = pc.bounds()
        pc.translate(x - b[0], -b[1])
        b = pc.bounds()
        x = b[2] + gap


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
