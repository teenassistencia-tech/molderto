# -*- coding: utf-8 -*-
"""E0132 - Display de balcao com BERCO DE FUROS (batom, protetor labial, gloss, esmalte, roll-on, tubete), 1 ou 2 andares.
DISPLAY = E0030 aprovado (bandeja colada, frente baixa, laterais em rampa, testeira dupla travada) com a faixa da testeira da E0117.
BERCO = bandeja colada de 4 cantos (molderto_pecas.bandeja, ECMA B) montada DE BOCA PARA BAIXO com a grade de furos no piso:
o produto atravessa o furo e apoia no piso de baixo; o berco so guia (nao segura peso).
andares=2: atras vai um DEGRAU (a mesma bandeja, sem furos) e o 2o berco em cima dele. O degrau tem a altura do berco da frente.
C x L x A = medida interna do display (largura entre as laterais, profundidade da frente ate a testeira, altura das laterais atras).
d = diametro (ou lado) do produto; produto = altura do produto (define a altura do berco e a faixa livre da testeira).
Uso: python E0132_display_furos.py C L A [t] [--var andares=1|2] [--var d=20] [--var produto=70] [--var furo=redondo|quadrado]
     [--var grade=auto|6x2 (colunas x fileiras POR andar)] [--var berco=auto|mm] [--var testeira=auto|mm]"""
import math, types
from molderto import R, Piece, cli, rect, rrect, circle
from molderto_pecas import bandeja
import E0030_display_balcao as E030

CODE, SLUG = 'E0132', 'display_furos'
SIZES = [(150, 70, 50, 1.5, {'d': '16.5', 'produto': '69'}), (200, 150, 95, 1.5, {'andares': '2', 'produto': '71'}), (300, 180, 110, 1.5, {'andares': '2', 'd': '28.5', 'produto': '68'})]   # P protetor labial | M batom 2 andares | G esmalte 15 ml redondo 2 andares
FOLGA_LADO = 2.0      # berco/degrau x lateral, cada lado (igual E0117)
FOLGA_PROF = 1.0       # (banca vinco r1) folga para descer com cola
MARGEM_TOPO = 3.0     # piso do berco fica >= 3 mm abaixo da borda da frente e da lateral
FOLGA_FURO = 1.0      # furo = produto + 1 (entra e sai facil; o produto fica em pe pela base)


def build(C, L, A, t=1.5, andares='1', d='20', produto='70', furo='redondo', grade='auto', berco='auto', testeira='auto'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    n = int(andares); d = float(d); hpr = float(produto)
    assert n in (1, 2), 'andares = 1 ou 2'
    assert furo in ('redondo', 'quadrado'), 'furo = redondo ou quadrado'
    assert 100 <= C <= 400, 'C entre 100 e 400 mm (berco mais largo cede no meio)'
    assert 70 <= L <= 300, 'L entre 70 e 300 mm'
    assert 40 <= A <= 200, 'A entre 40 e 200 mm'
    assert 0.5 <= t <= 2.0, 'espessura entre 0,5 (cartao 450 g) e 2,0 mm (micro-ondulado)'
    assert 8 <= d <= 60, 'produto entre 8 e 60 mm de diametro'
    assert 35 <= hpr <= 220, 'altura do produto entre 35 e 220 mm'
    # ---- altura do berco
    hlim = (A - t / 2 - MARGEM_TOPO) if n == 1 else (A - MARGEM_TOPO - t) / 3.0      # 2 andares: piso de cima (2h) sob a rampa em L/2
    if berco == 'auto':
        h = float(int(min(hlim, 50.0, max(20.0, 0.42 * hpr))))
    else:
        h = float(berco)
        assert h <= hlim + 0.01, 'berco alto demais para A (maximo %g mm)' % R(math.floor(hlim))
    assert h >= 18, 'berco menor que 18 mm: aumente A (2 andares: A >= %g)' % R(18 * 3 + MARGEM_TOPO + t)
    assert h >= 0.25 * hpr, 'berco baixo demais para um produto de %g mm (minimo %g mm): aumente A' % (hpr, math.ceil(0.25 * hpr))
    fr = R(h + MARGEM_TOPO)                                      # altura util da frente
    assert fr <= A, 'A menor que a frente'
    zv = R((n - 1) * h + hpr + 5.0)                              # ate aqui o produto cobre a testeira
    if testeira == 'auto':
        Ht = float(math.ceil(max(50, min(150, round(0.45 * C)), zv - A + max(45.0, 0.22 * C))))
    else:
        Ht = float(testeira)
    livre = R(A + Ht - max(A, zv))
    assert livre >= 30, 'testeira baixa demais: o produto cobre a logo (minimo %g mm)' % R(max(A, zv) - A + 30)
    # (banca vinco r1) tombar para tras, vazio: areas das paredes (mesmo papel) e distancia ate a aresta de tras
    H = A + Ht
    pz = [(2 * C * H, 0.0, H / 2), (C * L, L / 2, 0.0), (C * fr, L, fr / 2), (2 * L * (A + fr) / 2, 0.45 * L, (A + fr) / 4),
          (C * L, L / 2, h), (4 * C * h, L / 2, h / 2)] + ([(C * L, L / 4, 2 * h), (4 * C * h, L / 4, 1.2 * h)] if n == 2 else [])
    M = sum(a for a, _, _ in pz); tomba = math.degrees(math.atan2(sum(a * y for a, y, _ in pz) / M, sum(a * z for a, _, z in pz) / M))
    assert tomba >= 15, 'display alto demais para a profundidade (vazio tomba para tras a %.0f graus): aumente L ou diminua A/testeira' % tomba
    if t < 1: assert C <= 220 and L / n <= 100, 'cartao: largura ate 220 e ate 100 mm de fundo por andar; acima disso use micro-ondulado (t 1,5)'
    wV = R(t + 1.0)
    st = E030.build(C, L, A, t, frente=fr, testeira=Ht, _wV=wV, _cs=0, _tl=t + 2.0)      # (banca vinco/corte r1) lingueta atravessa o fundo (faixa t + 1)
    disp = st.pieces[0]
    st.code, st.slug = CODE, SLUG
    st.pt = 'Display de balcão com berço de furos%s' % (', 2 andares' if n == 2 else '')
    st.en = 'Counter display with round-hole insert%s' % (', 2 tiers' if n == 2 else '')
    st.norma = 'display de balcao E0030 (bandeja colada ECMA B + testeira dupla travada) + berco(s) de furos = bandeja colada de 4 cantos (ECMA B) de boca para baixo'
    disp.id = 'display'; disp.pt = 'Display (bandeja + testeira)'; disp.en = 'Display (tray + header)'
    # faixa livre da testeira: acima do produto mais alto
    a0 = [a for a in disp.art if a['panel'] == 'PVI'][0]
    y1 = min(y for _, y in a0['visivel']); x0 = min(x for x, _ in a0['visivel']); x1 = max(x for x, _ in a0['visivel'])
    a0['visivel'] = rect(x0, y1, x1, R(y1 + livre))
    a0['nota'] = 'testeira: lado impresso virado para o cliente; logo/texto so nos %g mm de cima (abaixo disso o produto de %g mm cobre)' % (livre, hpr)
    for z in disp.no_art:
        if z['motivo'].startswith('parte de baixo da testeira'):
            z['poly'] = rect(x0, R(y1 + livre), x1, R(y1 + disp_hi(disp, y1)))
            z['motivo'] = 'parte de baixo da testeira, atras dos produtos (so cor)'
    # ---- bandejas de boca para baixo
    Dn = R(L / n)
    Wout = R(C - 2 * FOLGA_LADO); Dout = R(Dn - FOLGA_PROF)
    Ci = R(Wout - 4 * t); Li = R(Dout - 2 * t); Ai = R(h - t)
    assert Li >= 25, 'andar raso demais'
    dd = R(d + FOLGA_FURO)
    pt_ = 8.0 if t >= 1 else 6.0                                 # ponte minima entre furos
    mg = 9.0 if t >= 1 else 8.0                                  # furo ate o vinco
    Bx, By = R(Ci + 3 * t), R(Li + t)
    mx = int((Bx - 2 * mg + pt_) / (dd + pt_) + 1e-6); my = int((By - 2 * mg + pt_) / (dd + pt_) + 1e-6)
    assert mx >= 1 and my >= 1, 'furo de %g mm nao cabe: profundidade por andar %g, precisa de %g' % (dd, Dn, R(dd + 2 * mg + t + FOLGA_PROF))
    nx, ny = (mx, my) if grade == 'auto' else map(int, grade.lower().split('x'))
    assert 1 <= nx <= mx and 1 <= ny <= my, 'grade %dx%d nao cabe (maximo %dx%d por andar)' % (nx, ny, mx, my)
    # espaco igual entre furos e ate o vinco (nunca menor que a margem minima)
    def eixo(W, k):
        g = (W - k * dd) / (k + 1)
        m = max(g, mg); g = (W - 2 * m - k * dd) / (k - 1) if k > 1 else 0.0
        return [m + dd / 2 + i * (dd + g) for i in range(k)], m, (g if k > 1 else None)
    xs, mxr, gx = eixo(Bx, nx); ys, myr, gy = eixo(By, ny)
    nomes = [('berco1', 'Berço da frente' if n == 2 else 'Berço de furos', 'Front insert' if n == 2 else 'Hole insert', True, 0, 0.0)]
    if n == 2:
        nomes += [('degrau', 'Degrau (sob o berço de trás)', 'Riser (under the back insert)', False, 1, 0.0),
                  ('berco2', 'Berço de trás (no degrau)', 'Back insert (on the riser)', True, 1, h)]
    pcs = [disp]; pos = {}
    for pid, npt, nen, furado, k, z0 in nomes:
        pc = Piece(pid, npt, nen)
        bx, by, Hw, g = bandeja(pc, Ci, Li, Ai, t, up_paredes=(0, 0, 1), nome_base=('Piso (topo)', 'Top'), por_baixo=False)
        pc.art = []
        for w, a, b in (('PF', 'Frente', 'Front'), ('PV', 'Costas (escondida)', 'Back (hidden)'), ('PE', 'Lateral esq.', 'Left side'), ('PD', 'Lateral dir.', 'Right side')):
            pc.panels[w].pt = a; pc.panels[w].en = b
        pc.so_cor_info = {}
        if furado and ny % 2: pc.panels['B'].label_dy = R(-(By - min(mg, myr)) / 2 - 0.5)      # nome fora dos furos
        if furado:
            fs = []
            for j, cy in enumerate(ys):
                for i, cx in enumerate(xs):
                    p = circle(R(cx), R(cy), dd / 2, 64) if furo == 'redondo' else rrect(R(cx - dd / 2), R(cy - dd / 2), R(cx + dd / 2), R(cy + dd / 2), 1.5)
                    pc.extra_cuts.append({'pts': p, 'closed': True, 'nome': 'furo'})
                    pc.no_art.append({'poly': p, 'motivo': 'furo do produto', 'tipo': 'proibido', 'sangria_entra': True})
                    fs.append(p)
            pc.so_cor.append('B'); pc.so_cor_info['B'] = {'furos': fs, 'poligono_sangria': sang_B(bx, by), 'nota': 'piso com furos: cor ou padrao continuo; a tinta pode passar por cima do furo'}
            pc.checks += [('furo = produto + %g' % FOLGA_FURO, dd, d + FOLGA_FURO, 0.01),
                          ('margem furo-vinco >= %g' % mg, bool(min(mxr, myr) >= mg - 0.01), True, 0),
                          ('ponte entre furos >= %g' % pt_, bool(min([v for v in (gx, gy) if v is not None] or [99]) >= pt_ - 0.01), True, 0)]
        else:
            pc.so_cor.append('B'); pc.so_cor_info['B'] = {'poligono_sangria': sang_B(bx, by), 'cor_de': 'berco2:B', 'nota': 'piso do degrau: aparece pelos furos vazios do berco de tras'}
        if pid == 'berco2':
            # (banca arte r1) os produtos da frente tapam esta face: so cor, igual ao piso
            pc.so_cor.append('PF'); pc.so_cor_info['PF'] = {'cor_de': 'B', 'poligono_sangria': rect(R(t - 1.9), R(-Hw - 3.0), R(bx - t + 1.9), 0.0), 'nota': 'frente do 2o andar: so cor/padrao continuo com o piso; com o display cheio so aparece em tiras entre os produtos da frente. Preco e nome vao na Frente do display ou na testeira'}
            pc.no_art.append({'poly': pc.panels['PF'].pts, 'tipo': 'evitar_texto', 'motivo': 'atras dos produtos da frente (so cor)'})
        else:
            pc.no_art.append({'poly': pc.panels['PF'].pts, 'tipo': 'escondido_aceita_sangria', 'motivo': 'escondida atras da Frente do display' if pid == 'berco1' else 'escondida atras do berco da frente'})
        pc.no_art.append({'poly': pc.panels['PV'].pts, 'tipo': 'escondido_aceita_sangria', 'motivo': 'costas: encostada na testeira ou no degrau'})
        for w in ('PE', 'PD'):
            pc.no_art.append({'poly': pc.panels[w].pts, 'tipo': 'escondido_aceita_sangria', 'motivo': 'a %g mm da lateral do display (so cor)' % FOLGA_LADO})
        pc.checks += [('largura por fora = C - %g' % (2 * FOLGA_LADO), R(bx + t), Wout, 0.01),
                      ('profundidade por fora = L/andares - %g' % FOLGA_PROF, R(by + t), Dout, 0.01),
                      ('altura por fora = berco', R(Hw + t / 2), h, 0.01)]
        ytop = R(fr + (A - fr) * (k * Dn) / L)
        pc.checks.append(('topo da peca (%g) %g mm abaixo da rampa da lateral (%g)' % (R(z0 + h), MARGEM_TOPO, ytop), bool(z0 + h <= ytop - (t / 2 if k else 0) - MARGEM_TOPO + 0.02), True, 0))
        pcs.append(pc)
        pos[pid] = {'x': [FOLGA_LADO, R(FOLGA_LADO + Wout)], 'y': [R(k * Dn), R(k * Dn + Dout)], 'z': [z0, R(z0 + h)],
                    'transformacao': ('a faca plana JA e a peca de boca para baixo vista de cima (impressao em +z, paredes dobram para -z): SEM espelhar e SEM girar. '
                                      'Relativo ao canto de baixo-esquerdo do painel B no JSON (xmin_B, ymin_B): x = X - xmin_B + %g; y = Y - ymin_B + %g; z = Z + %g. PF virada para o cliente (-y)')
                    % (R(FOLGA_LADO + t / 2), R(k * Dn + t / 2), R(z0 + h - t / 2))}
    st.pieces = pcs
    tot = nx * ny * n
    st.params.update({'andares': n, 'produto_diametro': d, 'produto_altura': hpr, 'furo_mm': dd, 'grade_por_andar': '%dx%d' % (nx, ny), 'total_produtos': tot,
                      'altura_berco': h, 'faixa_livre_testeira': livre, 'altura_total': R(A + Ht), 'copias': {p.id: 1 for p in pcs}})
    st.variacoes = {'andares': str(n), 'd': '%g' % d, 'produto': '%g' % hpr, 'furo': furo, 'grade': '%dx%d' % (nx, ny), 'berco': berco, 'testeira': testeira}
    st.params['posicao_uso'] = 'display em pe na mesa; x = largura (0 = face interna da lateral esquerda), y = profundidade (0 = face interna da Frente, cresce para a testeira), z = altura sobre o fundo'
    st.posicao_pecas = dict({'referencial': st.params['posicao_uso'],
        'display': {'x': [0, C], 'y': [0, L], 'z': [0, R(A + Ht)],
                    'transformacao': 'a peca e vista POR BAIXO (fundo): para ficar em pe, espelhar em x e z (girar 180 graus em torno do eixo Y); Frente (PF) em y = 0, testeira atras (y = L); x = 0 na face interna da lateral esquerda (painel PD da faca)'}}, **pos)
    for a in disp.art:
        if a['panel'] in ('PE', 'PD'): a['nota'] = 'lateral em rampa (visivel de lado): evitar texto junto da borda inclinada'
    st.params['onda'] = 'display: onda no eixo Y da faca (vertical na testeira e na frente); berco e degrau: onda no eixo Y da faca (vertical na frente e nas costas)'
    st.material = 'Micro-ondulado onda E (1,5 mm), verso branco' if t >= 1 else 'Cartao triplex 450 g (0,6 mm), verso branco'
    st.params['interior'] = 'o verso do papel aparece por dentro das laterais e no fundo, pelos furos vazios: usar papel de verso branco'
    st.params['tomba_vazio_graus'] = R(tomba)
    disp.panels['PE'].label_dy = 8.0; disp.panels['PD'].label_dy = 8.0
    st.params['carga'] = 'o peso do produto vai para o piso de baixo, o berco so guia. Micro-ondulado E: ate ~1,5 kg por andar; cartao 450 g: ate ~0,5 kg no total'
    st.params['ficha_faca'] = 'furos: vazador ou faca circular de %g mm, com borracha para soltar os discos; plotter: 2 a 3 pontes de 0,4 mm por furo. Os bercos%s usam o MESMO contorno.' % (dd, ' e o degrau' if n == 2 else '')
    st.montagem = list(st.montagem) + ['BERCO%s: vincar, levantar as 4 paredes e colar as 4 abas de canto por dentro das laterais. Deixar secar 5 min e virar DE BOCA PARA BAIXO (furos em cima).' % ('S E DEGRAU' if n == 2 else '')]
    if n == 2:
        st.montagem += ['Colocar o DEGRAU (sem furos) no fundo do display, encostado na testeira, com fita dupla-face nas costas dele (descer afastado da testeira e encostar no fim).',
                        'Colocar um berco em cima do degrau, alinhado, com fita dupla-face nas costas (descer afastado e encostar na testeira no fim).',
                        'Colocar o outro berco na frente, com 2 ou 3 pontos de cola branca (PVA) na parede da frente: a cola deixa escorregar ate o fundo; fita agarra antes. Apertar contra a Frente ate secar.']
    else:
        st.montagem += ['Colocar o berco no fundo do display, com 2 ou 3 pontos de cola branca (PVA) na parede da frente (fita agarra antes de descer). Apertar contra a Frente ate secar.']
    st.montagem += ['Encaixar 1 produto em cada furo: ele desce ate o piso de baixo. Carga: ' + ('ate 1,5 kg por andar.' if t >= 1 else 'ate 0,5 kg no total.')]
    if hpr / d > 4.5: st.montagem += ['Produto fino e alto: pode ficar um pouco inclinado no furo; testar com o produto real.']
    st.layout = types.MethodType(_layout, st)
    return st


def sang_B(bx, by):
    """piso + 3 mm sobre as paredes dobradas (sem filete branco no vinco)."""
    return rect(-3.0, -3.0, R(bx + 3.0), R(by + 3.0))


def disp_hi(disp, y1):
    """altura da camada interna da testeira sem as linguetas (borda livre)."""
    ys = [d for d in disp.checks if d[0].startswith('testeira interna')][0][1]
    return R(ys)


def _layout(self, gap=34):
    """display | bercos empilhados ao lado."""
    for pc in self.pieces: pc.orient_axes()
    b = self.pieces[0].bounds(); self.pieces[0].translate(-b[0], -b[1])
    x = self.pieces[0].bounds()[2] + gap; y = 0.0
    for pc in self.pieces[1:]:
        b = pc.bounds(); pc.translate(x - b[0], y - b[1])
        y = pc.bounds()[3] + gap


def exemplos():
    """P, M e G com as variacoes de cada um (o cli comum nao aceita variacao por tamanho)."""
    import os
    from molderto import export_all
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'exemplos')
    ok = True
    for C, L, A, t, v in SIZES:
        tam = '%gx%gx%g' % (C, L, A) + ('_andares-2' if v.get('andares') == '2' else '')
        tests, _ = export_all(build(C, L, A, t, **v), out, tam)
        print(CODE, tam, 'OK' if tests['ok'] else 'FALHOU', [f for r in tests['pecas'].values() for f in r['falhas']])
        ok = ok and tests['ok']
    return ok


if __name__ == '__main__':
    import sys
    if len(sys.argv) > 1: sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
    sys.exit(0 if exemplos() else 1)
