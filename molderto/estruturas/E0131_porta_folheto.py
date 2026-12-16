# -*- coding: utf-8 -*-
"""E0131 - Porta-folheto de balcao ou parede ("pegue o seu" / take-one box / brochure holder). Cartao 350 a 450 g.
Corpo colado de 4 paineis com fundo automatico (ECMA A60, identico a E0029/E0005 aprovadas); Frente baixa com recorte de dedo, laterais em rampa,
Costas altas com testeira dobrada 180 graus para a frente e colada (a face impressa fica virada para o cliente).
C x L x A = espaco do folheto: C = largura livre, L = profundidade livre (altura da pilha), A = altura do folheto + 2 mm.
testeira=sim|nao; furo=parede|nao (2 furos de 6 mm na testeira); dedo=sim|nao; frente=auto|mm (altura da Frente; auto = 0,42 A, ou 0,5 A para folheto de 260 mm ou mais).
Uso: python E0131_porta_folheto.py C L A [t] [--var testeira=sim|nao] [--var furo=parede|nao] [--var dedo=sim|nao]"""
import math
from molderto import R, fillet, rect, circle, cli
from molderto_pecas import cola_recuada
import E0029_cachepo_fundo_automatico as base

CODE, SLUG = 'E0131', 'porta_folheto'
SIZES = [(104, 42, 212), (153, 42, 212, 0.5), (216, 47, 299, 0.6)]
INS = 2.0        # testeira recuada dos 2 lados (canto concavo R2 tangente ao topo da lateral)
DESCE = 25.0     # quanto a testeira dobrada desce abaixo do topo do folheto (o folheto sai sem enroscar na borda dela)
PAT = 4.0        # patamar reto junto de cada vinco antes da rampa
DENS = 1.1e-6    # kg/mm3, papel couche empilhado


def _arc(cx, cy, r, a0, a1, passo=0.8):
    n = max(4, int(round(abs(a1 - a0) * r / passo)))
    return [(cx + r * math.cos(a0 + (a1 - a0) * k / n), cy + r * math.sin(a0 + (a1 - a0) * k / n)) for k in range(n + 1)]


def _dedo(xm, y, r, rr=3.0):
    """Meia-lua (raio r, centro na borda y) com as 2 quinas R rr tangentes; pontos da direita para a esquerda."""
    h = math.sqrt((r + rr) ** 2 - rr ** 2); a = math.atan2(rr, h)
    p = _arc(xm + h, y - rr, rr, math.pi / 2, math.pi - a) + _arc(xm, y, r, -a, -math.pi + a)[1:-1] + _arc(xm - h, y - rr, rr, a, math.pi / 2)
    return p, h


def build(C, L, A, t=0.45, testeira='sim', furo='nao', dedo='sim', frente='auto'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert testeira in ('sim', 'nao') and furo in ('parede', 'nao') and dedo in ('sim', 'nao'), 'testeira = sim|nao; furo = parede|nao; dedo = sim|nao'
    assert furo == 'nao' or testeira == 'sim', 'furo de parede so com testeira (2 camadas)'
    assert 70 <= C <= 320, 'largura livre C de 70 a 320 mm'
    assert 35 <= L <= 80 and L + 1 <= C, 'profundidade livre L de 35 a 80 mm (e menor que C)'
    assert 120 <= A <= 330, 'altura do folheto A de 120 a 330 mm'
    assert 0.4 <= t <= 0.7, 'cartao de 0,4 a 0,7 mm (300 a 450 g)'
    kg = DENS * (C - 4) * (L - 2) * A
    assert kg <= 3.2, 'pilha pesada demais para cartao (%.1f kg): diminuir a profundidade L ou usar porta-revista de micro-ondulado (E0103)' % kg
    assert kg <= 1.5 or t >= 0.55, 'pilha de %.1f kg: usar cartao de 0,55 mm ou mais (400 a 450 g)' % kg
    assert furo == 'nao' or kg <= 1.5, 'na parede: ate 1,5 kg de folhetos (aqui %.1f kg); diminuir L' % kg
    tt = testeira == 'sim'
    fr = R((0.42 if A < 260 else 0.50) * A) if str(frente) == 'auto' else R(float(frente))
    assert 0.33 * A <= fr <= 0.65 * A, 'frente de %.0f a %.0f mm para esse folheto' % (math.ceil(0.33 * A), math.floor(0.65 * A))
    assert (L + t) / 2 + max(5.0, min(15.0, 0.18 * (L + t))) <= fr - 5.0, 'Frente baixa para essa profundidade (o fundo nao dobra atras dela): diminuir L ou aumentar a frente'
    Lb = R(L + (t if tt else 0.0))               # a testeira dobrada ocupa 1 espessura no fundo do bolso
    st = base.build(C, Lb, A, t, 'nao')
    pc = st.pieces[0]
    Wc, Wl = R(C + t), R(Lb + t)
    x0, x1, x2, x3, x4 = 0.0, Wc, R(Wc + Wl), R(2 * Wc + Wl), R(2 * Wc + 2 * Wl - t)
    yh = R(t); yA = R(A + 2 * t)                 # vinco do fundo (Frente/Verso); nivel do topo do folheto
    hF = R(yh + fr); hS = R(yh + fr + 0.20 * A)  # Frente; laterais junto das Costas
    T = R(min(52.0, max(45.0, 0.22 * A))) if tt else 0.0
    yV = R(yA + T)
    st.code, st.slug = CODE, SLUG
    st.pt = 'Porta-folheto de balcão' + (' ou parede' if furo == 'parede' else '') + (' com testeira' if tt else '')
    st.en = 'Brochure holder (take-one box)' + (' with header' if tt else '') + (', wall holes' if furo == 'parede' else '')
    st.categoria = 'Display de balcão'
    st.norma = 'ECMA A60 (fundo automatico), topo aberto, frente baixa e costas altas (brochure holder / take-one box)'
    st.material = 'Cartao triplex (verso branco: o lado de dentro aparece) %s' % ('350 a 400 g' if t < 0.55 else '450 g (0,6 mm)')
    st.variacoes = {'testeira': testeira, 'furo': furo, 'dedo': dedo, 'frente': frente}
    # ---- Costas
    xi0, xi1 = INS, R(Wc - INS)
    V = [(x0, yh), (x1, yh), (x1, hS)] + _arc(x1, hS + INS, INS, -math.pi / 2, -math.pi, 0.4)[1:] + \
        [(xi1, yV), (xi0, yV)] + _arc(x0, hS + INS, INS, 0.0, -math.pi / 2, 0.4)
    if not tt:
        i1 = next(i for i, p in enumerate(V) if p[1] == yV)
        V = fillet(V, {i1: 6.0, i1 + 1: 6.0})
    # ---- laterais em rampa
    def lateral(xa, xb, alto_esq):
        ya, yb = (hS, hF) if alto_esq else (hF, hS)
        return fillet([(xa, 0.0), (xb, 0.0), (xb, yb), (xb - PAT, yb), (xa + PAT, ya), (xa, ya)], {3: 4.0, 4: 4.0})
    # ---- Frente
    xm = R((x2 + x3) / 2); rd = R(min(24.0, max(14.0, 0.14 * C), 0.25 * fr)) if dedo == 'sim' else 0.0
    F = [(x2, yh), (x3, yh), (x3, hF)] + (_dedo(xm, hF, rd)[0] if rd else []) + [(x2, hF)]
    pts = {'V': V, 'LE': lateral(x1, x2, True), 'F': F, 'LD': lateral(x3, x4, False)}
    ax = {'LE': [(x1, yh), (x1, hS)], 'F': [(x2, yh), (x2, hF)], 'LD': [(x3, yh), (x3, hF)]}
    for k, q in pts.items():
        p = pc.panels[k]; p.pts = [(R(a), R(b)) for a, b in q]
        if k in ax: p.axis = ax[k]
    pc.panels['F'].cover = rect(x2, yh, x3, hF)
    pc.panels['V'].pt, pc.panels['V'].en = 'Costas', 'Back'
    # ---- aba de cola lateral: topo acompanha a rampa da Lateral direita, sempre 2 mm abaixo dela
    cp = pc.panels['COLA']; G = -min(a for a, _ in cp.pts); kr = (hS - hF) / (x4 - x3 - 2 * PAT)
    yb_ = R(yh + 1.0); yt = R(hS - 2.0)
    gp = [(0, yb_), (-G, R(yb_ + G + 2.0)), (-G, R(yt - kr * G)), (0, yt)]
    assert gp[2][1] - gp[1][1] >= 15, 'aba de cola curta: aumentar A ou L'
    cp.pts = gp; cp.axis = [(0, yb_), (0, yt)]
    g0 = [g for g in pc.glue if g['panel'] == 'COLA'][0]; velho = g0['poly']
    g0['poly'] = cola_recuada(gp, cp.axis)
    for na in pc.no_art:
        if na['poly'] == velho: na['poly'] = g0['poly']
    # ---- testeira dobrada 180 graus para a frente
    hT = R(T + DESCE)
    furos = []
    if tt:
        a, b, c = R(xi0 + 0.5), R(xi1 - 0.5), 1.5
        tp = fillet([(a + c, yV), (b - c, yV), (b, yV + c), (b, R(yV + hT)), (a, R(yV + hT)), (a, yV + c)], {3: 2.0, 4: 2.0})
        pc.add('TT', 'Testeira (arte de cabeça para baixo)', 'Header (artwork upside down)', 'reforco', tp, 'V', [(a + c, yV), (b - c, yV)], 180).label_dy = R(hT / 2 - 10.0)
        yg = R(yV + 2.5)
        if furo == 'parede':
            dx = R(min(60.0, max(22.0, 0.3 * C))); yc = 14.0
            for s in (-1, 1):
                xf = R(Wc / 2 + s * dx)
                furos += [(circle(xf, R(yV - yc), 3.0), 'furo de parede (Costas)'), (circle(xf, R(yV + yc + 0.25), 3.5), 'furo de parede (testeira)')]
            for h, nm in furos:
                pc.extra_cuts.append({'pts': h, 'closed': True, 'nome': nm})
                pc.no_art.append({'poly': h, 'motivo': 'furo de parede', 'tipo': 'proibido'})
            yg = R(yV + yc + 0.25 + 3.5 + 3.0)
        gt = rect(R(a + 3), yg, R(b - 3), R(yV + hT - 2.0))
        if furos:      # (banca vinco) faixa de cola entre os furos, ate 2,5 mm do vinco
            d_ = R(dx - 3.5 - 3.0); xc = R(Wc / 2)
            gt = [(R(a + 3), yg), (R(xc - d_), yg), (R(xc - d_), R(yV + 2.5)), (R(xc + d_), R(yV + 2.5)), (R(xc + d_), yg), (R(b - 3), yg), (R(b - 3), R(yV + hT - 2.0)), (R(a + 3), R(yV + hT - 2.0))]
        pc.glue.append({'panel': 'TT', 'target': 'V', 'poly': gt, 'lado': 'verso',
                        'nota': 'cola no VERSO (sem impressao) da testeira, ate 2 mm da borda de baixo; gruda no lado de dentro (sem impressao) das Costas. Colar ANTES de fechar o corpo'})
    # ---- montagem
    m = ['Cortar (fibra do cartao no sentido da altura) e vincar todas as linhas azuis, inclusive as 2 diagonais do fundo (elas dobram 180 graus).']
    if tt: m.append('Virar com a impressao para baixo. Passar cola no verso da testeira (tracejado verde), dobrar 180 graus para dentro sobre as Costas e prensar ate secar (o vinco de 180 graus tende a voltar)' + (', conferindo que os furos coincidem' if furos else '') + '. A face impressa dela fica virada para a frente.')
    m += ['Dobrar as 4 abas do fundo para dentro, encostadas nas paredes. Voltar as 2 abinhas de cola pelas diagonais (ficam viradas para o meio).',
          'Passar cola no verso das 2 abinhas (tracejado verde) e no lado impresso da aba de cola lateral.',
          'Fechar o corpo achatado dobrando nos vincos Costas/Lateral esquerda e Frente/Lateral direita: cada abinha gruda na aba grande vizinha e a aba lateral gruda por dentro da Lateral direita. Deixar secar achatada.',
          'Para usar: abrir - o fundo desce e trava sozinho. Colocar os folhetos em pe, encostados nas Costas.']
    m.append('Na parede: 2 parafusos ou pregos de cabeca larga (com arruela de ate 15 mm) nos furos, ate %.1f kg de folhetos.' % max(kg, 0.1) if furo == 'parede' else
             'No balcao: prender o fundo com fita dupla face ou encostar as Costas numa parede (com poucos folhetos ele fica leve e pode tombar para tras).')
    m.append('Cheio: nao levantar ' + ('pela testeira' if tt else 'pelas Costas') + ', apoiar por baixo. O lado de dentro fica sem impressao e aparece quando a pilha baixa: usar triplex (verso branco).')
    st.montagem = m
    # ---- arte
    pc.panels['F'].label_dy = 8.0            # nome longe do LOGO AQUI e da seta
    pc.art = []
    yl1 = R(hF - (rd + 5.0 if rd else 5.0))
    pc.art.append({'panel': 'F', 'up3d': (0, 1, 0), 'principal': True, 'area_logo': rect(R(x2 + 8), R(yh + (max(8.0, min(rd + 3.0, fr - rd - 25.0)) if rd else 8.0)), R(x3 - 8), yl1),
                   'nota': 'FRENTE do bolso: logo e chamada, de pe' + ('; abaixo do recorte de dedo' if rd else '')})
    if tt:
        al0 = R(yV + (22.0 if furos else 5.0)); al1 = R(yV + T - 4.0)
        pc.no_art.append({'poly': rect(a, R(yV + T), b, R(yV + hT)), 'motivo': 'faixa da testeira atras dos folhetos: so cor', 'tipo': 'evitar_texto'})
        pc.art.append({'panel': 'TT', 'up3d': (0, 1, 0), 'area_logo': rect(R(a + 5), al0, R(b - 5), al1),
                       'nota': 'TESTEIRA: "PEGUE O SEU", marca ou QR; virada para o cliente, acima dos folhetos. Na faca plana fica de CABECA PARA BAIXO em relacao a Frente'})
    pc.art.append({'panel': 'LE', 'up3d': (0, 1, 0), 'nota': 'lateral em rampa: cor ou texto curto na parte de baixo'})
    pc.art.append({'panel': 'LD', 'up3d': (0, 1, 0), 'nota': 'lateral em rampa (emenda nas costas): cor ou texto curto na parte de baixo'})
    pc.art.append({'panel': 'V', 'up3d': (0, 1, 0), 'nota': 'COSTAS (lado de tras, virado para a parede): so cor, ou arte se o display for visto por tras'})
    cru = '. O lado de DENTRO fica sem impressao e aparece quando a pilha baixa: verso branco (triplex) ou imprimir o verso, sem tinta nas areas de cola'
    for a_ in pc.art:
        if a_['panel'] in ('V', 'LE', 'LD'): a_['nota'] += cru
    # ---- equilibrio (cartao vazio): angulo ate tombar para tras e para a frente; cheio: para a frente
    z = {'V': Wl, 'TT': Wl, 'COLA': Wl / 2, 'F': 0.0, 'LE': Wl / 2, 'LD': Wl / 2}
    S = Sz = Sy = 0.0
    for k, p in pc.panels.items():
        g = p.poly; ar = g.area; cy = g.centroid.y
        if k == 'TT': cy = 2 * yV - cy
        zz = z.get(k, Wl / 2); cy = cy if k in z else 0.0
        if k in ('LE', 'LD'): zz = (g.centroid.x - x1 if k == 'LE' else x4 - g.centroid.x); zz = Wl - zz
        S += ar; Sz += ar * zz; Sy += ar * cy
    zc, yc_ = Sz / S, Sy / S
    a_tras = math.degrees(math.atan2(Wl - zc, yc_)); a_frente = math.degrees(math.atan2(Wl / 2, A / 2))
    # pior caso (banca vinco): 4 mm de folhetos encostados nas Costas
    e4 = 4.0; mf = DENS * 1e3 * (C - 4) * e4 * A                  # gramas
    mc = S * 780.0 * t * 1e-6                                      # gramas (cartao ~780 kg/m3)
    a_pouco = math.degrees(math.atan2((mc * (Wl - zc) + mf * (2 * t + e4 / 2)) / (mc + mf), (mc * yc_ + mf * A / 2) / (mc + mf)))
    assert furo == 'parede' or a_tras >= 5.0, 'vazio tomba para tras facil (%.1f graus): aumentar a profundidade L' % a_tras
    assert furo == 'parede' or a_frente >= 8.0, 'cheio tomba facil (%.1f graus): aumentar a profundidade L' % a_frente
    st.params = {'C': C, 'L': L, 'A': A, 'folheto_ate': '%g x %g mm, pilha de %g mm (cerca de %d folhas de 150 g)' % (R(C - 3), R(A - 2), R(L - 2), int((L - 2) / 0.13 // 10 * 10)),
                 'altura_frente_mm': R(hF - yh), 'altura_lateral_mm': R(hS - yh), 'altura_total_mm': R(yV + t), 'testeira_mm': T,
                 'medida_externa_base_mm': '%g x %g' % (R(C + 2 * t), R(Lb + 2 * t)), 'peso_folhetos_kg': R(kg),
                 'tomba_vazio_para_tras_graus': round(a_tras, 1), 'tomba_com_4mm_de_folhetos_graus': round(a_pouco, 1), 'tomba_cheio_graus': round(a_frente, 1),
                 'aproveitamento': 'montar em par invertido (2 pecas encaixadas pe com cabeca)', 'ordem_dobra': (['TT'] if tt else []) + ['LE', 'F', 'LD', 'COLA', 'FTLE', 'FTLD', 'FV', 'FF']}
    # ---- testes
    pc.box = {'bbox': (0, Wc, 0, yV, -Wl, 0), 'bbox_cobertura': (0, Wc, 0, hF, -Wl, 0), 'faces': ['x0', 'x1', 'y0', 'z0', 'z1'], 'posicao_uso': 'em pe, Frente para o cliente'}
    pc.checks = [c_ for c_ in pc.checks if 'altura vinco a vinco' not in c_[0] and 'longa < A' not in c_[0]]
    dl = R(Lb / 2 + R(max(5, min(15, 0.18 * Lb))))
    pc.checks += [('largura livre = C', R(Wc - t), C, 0.01), ('profundidade livre (descontada a testeira dobrada) = L', R(Wl - t - (t if tt else 0)), L, 0.01),
                  ('Costas/testeira acima do folheto = T', R(yV - yA), T, 0.01),
                  ('fundo cabe dobrado atras da Frente', min(dl, hF - yh - 5), dl, 0.01),
                  ('aba de cola abaixo da rampa >= 2 mm', min(R(hS - gp[3][1]), 2.0), 2.0, 0.01)]
    if tt:
        pc.checks += [('testeira nao bate na aba de cola/laterais: folga lateral >= 1,5t + 0,5', max(a, R(1.5 * t + 0.5)), a, 0.01),
                      ('testeira desce abaixo do topo do folheto', R(yA - (yV - hT)), DESCE, 0.01)]
    if furos:
        pc.checks.append(('cartao dos lados dos furos >= 8 mm', min(8.0, R(Wc / 2 - dx - INS - 3)), 8.0, 0.01))
    pc.cotas_h = [(-G, 0, '%g' % G), (0, x1, '%g' % Wc), (x1, x2, '%g' % Wl), (x2, x3, '%g' % Wc), (x3, x4, '%g' % R(x4 - x3))]
    pc.cotas_v = [(yh, hF, '%g' % R(hF - yh)), (hF, hS, '%g' % R(hS - hF)), (hS, yV, '%g' % R(yV - hS))] + ([(yV, R(yV + hT), '%g' % hT)] if tt else [])
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
