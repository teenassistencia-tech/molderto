# -*- coding: utf-8 -*-
"""E0112 - Caixa para caneca com berco: caixa de tampa encaixada reta (corpo da E0002, ECMA A20.20.03.01) + berco (calco)
sem cola com furo da caneca e FENDA DA ALCA (a alca desce pela fenda; a caneca fica centrada e nao gira nem bate na parede).
2 pecas na mesma faca: caixa e berco. canecas=1 (caixa individual) ou 2 (kit casal: 2 canecas lado a lado, alcas para fora).
C x L x A = medida INTERNA da caixa (caneca 325 ml sublimacao: d 82, altura 95, alca ~32 mm -> 124 x 96 x 100).
d = diametro da caneca (furo = d + 2). alca = largura da fenda (espessura da alca + folga). proj = quanto a alca sai do corpo.
Uso: python E0112_caixa_caneca_berco.py C L A [t] [--var canecas=1|2] [--var d=auto|mm] [--var alca=14] [--var proj=auto|mm]
     [--var berco=auto|mm] [--var visor=nao|retangular|redondo] [--var trava=sim|nao] [--var fundo=automatico|encaixado]"""
import math
from molderto import R, cli, rect, rrect, circle, fillet, Piece
from shapely.geometry import Polygon as _P, Point as _Pt, box as _bx
from shapely.ops import unary_union
import E0002_tampa_encaixada_reta as caixa
import E0005_fundo_automatico as caixa_auto

CODE, SLUG = 'E0112', 'caixa_caneca_berco'
SIZES = [(104, 82, 88), (130, 98, 102), (256, 98, 102)]     # xicara/caneca pequena (d 63); 325 ml sublimacao (d 82); kit casal 2 x 325 ml (use --var canecas=2)
PONTE = 6.0        # ponte minima furo/fenda ate a borda da plataforma (vinco das pernas)
GAP2 = 10.0        # ponte minima entre os 2 furos (canecas=2)


def _abertura(cx, cy, rf, ws, xend, sg):
    """furo redondo (raio rf) + fenda da alca (largura ws) ate xend, ponta arredondada; juncao furo/fenda com R2."""
    c = _Pt(cx, cy).buffer(rf, 64)
    x0 = cx; x1 = xend - sg * ws / 2
    sl = _bx(min(x0, x1), cy - ws / 2, max(x0, x1), cy + ws / 2).union(_Pt(x1, cy).buffer(ws / 2, 32))
    g = c.union(sl)
    g = g.buffer(2.0, join_style=1, quad_segs=16).buffer(-2.0, join_style=1, quad_segs=16).buffer(0)   # (banca corte r1) fechamento: juncao furo/fenda (canto concavo do papel) com R2
    if g.geom_type != 'Polygon': g = max(g.geoms, key=lambda q: q.area)
    g = g.simplify(0.02)
    return [(R(x), R(y)) for x, y in g.exterior.coords[:-1]]


def _raio_min(holes):
    """menor raio dos cantos concavos do papel em volta das aberturas (= vertices convexos para fora do furo): o furo e
    erodido 1,9 mm e reaberto; se algum canto do papel tiver raio < 1,9 o reaberto sai MAIOR que o original"""
    out = 99.0
    for h in holes:
        g = _P(h)
        cl = g.buffer(1.9, join_style=1).buffer(-1.9, join_style=1)
        if cl.difference(g).area > 0.05: out = 0.0
        else: out = min(out, 1.9)
    return out


def build(C, L, A, t=0.5, canecas='1', d='auto', alca='14', proj='auto', berco='auto', visor='nao', trava='sim', fundo='automatico'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    n = int(canecas)
    assert n in (1, 2) and visor in ('nao', 'retangular', 'redondo') and trava in ('sim', 'nao')
    assert C >= 80 and L >= 60 and A >= 60, 'minimos: C 80, L 60, A 60 mm'
    assert fundo in ('automatico', 'encaixado')
    # (peso da caneca 300-450 g) padrao = fundo automatico (E0005, cola de fabrica, trava sozinho); encaixado = E0002 (cola so lateral)
    st = (caixa_auto if fundo == 'automatico' else caixa).build(C, L, A, t, visor=visor, trava=trava)
    passos = st.montagem[:4] + ['Para usar: abrir a caixa - o fundo desce e trava sozinho.'] if fundo == 'automatico' else st.montagem[:3]
    body = st.pieces[0]
    # ---------------- berco ----------------
    # (banca vinco r1) folga total 1 mm DEPOIS das pernas (2t) e da camada extra: aba de cola na Lateral direita (C) e,
    # no fundo encaixado, a lingueta do fundo por dentro da Frente (L)
    Wx = R(C - 1.0 - 3 * t); Wy = R(L - 1.0 - (2 * t if fundo == 'automatico' else 3 * t))
    ws = R(float(alca))
    assert 8.0 <= ws <= 25.0, 'fenda da alca entre 8 e 25 mm'
    dmax = R(Wy - 2 * PONTE - 2.0)                    # furo = d + 2 com ponte de 6 mm ate o vinco das pernas da frente/tras
    _pj = lambda dd: R(min(max(0.38 * dd, 22.0), 36.0)) if proj == 'auto' else R(float(proj))
    _cabe = lambda dd: Wx - n * (dd + 2 + _pj(dd)) - (n - 1) * GAP2 >= 2 * PONTE - 1e-6
    if d == 'auto':     # maior caneca que cabe em L e em C (furo + alca)
        dc = dmax
        while dc > 40 and not _cabe(dc): dc = R(dc - 0.5)
    else:
        dc = R(float(d))
    assert dc >= 40, 'caneca com d < 40 mm: use o berco de doces (E0022)'
    assert dc <= dmax + 1e-6, 'caneca d %g nao cabe: L minimo = %g mm' % (dc, R(dc + 2 + 2 * PONTE + 1 + (2 * t if fundo == 'automatico' else 3 * t)))
    rf = R((dc + 2.0) / 2)
    pj = _pj(dc)
    sobra = Wx - n * (2 * rf + pj) - (n - 1) * GAP2      # o que sobra para as 2 pontes externas
    assert sobra >= 2 * PONTE - 1e-6, 'C pequeno: C minimo = %g mm para %d caneca(s) d %g com alca de %g mm' % (
        R(n * (2 * rf + pj) + (n - 1) * GAP2 + 2 * PONTE + 1 + 3 * t), n, dc, pj)
    xl = R(PONTE + (sobra - 2 * PONTE) / 2) if n == 1 else R(PONTE)
    cy = R(Wy / 2)
    if n == 1:
        cxs = [(R(xl + rf), +1)]                      # 1 caneca: grupo furo+fenda centrado, alca para a direita (girar o berco troca o lado)
    else:
        cxs = [(R(xl + pj + rf), -1), (R(Wx - xl - pj - rf), +1)]   # kit: alcas para FORA; o espaco que sobra fica entre os furos
    Hb_max = R(min(A - 25.0, 0.55 * A))
    Hb = R(min(max(0.35 * A, 25.0), 40.0, Hb_max)) if berco == 'auto' else R(float(berco))
    assert 20.0 <= Hb <= Hb_max + 1e-6, 'altura do berco entre 20 e %g mm' % Hb_max
    Hl = R(Hb - t / 2)
    pb = Piece('berco', 'Berco da caneca', 'Mug insert')
    pb.add('P', 'Plataforma', 'Platform', 'face', rect(0, 0, Wx, Wy))
    # (banca corte r1) as 4 pernas recuam 1 mm nas pontas e o vinco vai de ponta a ponta da perna: o alivio vira degrau do
    # contorno (sem traco de corte solto de 1 mm, que nao se fabrica em faca de aco)
    rf_ = 1.0; rc = R(t + 0.5 + 1.0)
    pb.add('PF', 'Perna frente', 'Front leg', 'leg', rect(rf_, -Hl, R(Wx - rf_), 0), 'P', [(rf_, 0), (R(Wx - rf_), 0)], 90)
    pb.add('PV', 'Perna tras', 'Back leg', 'leg', rect(rf_, Wy, R(Wx - rf_), Wy + Hl), 'P', [(rf_, Wy), (R(Wx - rf_), Wy)], 90)
    pb.add('PE', 'Perna esquerda', 'Left leg', 'leg', rect(-Hl, rc, 0, Wy - rc), 'P', [(0, rc), (0, R(Wy - rc))], 90)
    pb.add('PD', 'Perna direita', 'Right leg', 'leg', rect(Wx, rc, Wx + Hl, Wy - rc), 'P', [(Wx, rc), (Wx, R(Wy - rc))], 90)
    for k in ('PF', 'PV', 'PE', 'PD'):
        p = pb.panels[k]
        x0, y0, x1, y1 = p.poly.bounds
        pts = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
        idx = {'PF': {0: 2.0, 1: 2.0}, 'PV': {2: 2.0, 3: 2.0}, 'PE': {0: 2.0, 3: 2.0}, 'PD': {1: 2.0, 2: 2.0}}[k]
        p.cover = {'PF': rect(0, -Hl, Wx, 0), 'PV': rect(0, Wy, Wx, Wy + Hl), 'PE': rect(-Hl, 0, 0, Wy), 'PD': rect(Wx, 0, Wx + Hl, Wy)}[k]   # recuos de canto intencionais
        p.pts = fillet(pts, idx)
        pb.no_art.append({'poly': p.pts, 'motivo': 'perna (fica escondida dentro da caixa)', 'tipo': 'escondido_aceita_sangria'})
    holes = []
    for cx, sg in cxs:
        xend = R(cx + sg * (rf + pj))
        hp = _abertura(cx, cy, rf, ws, xend, sg)
        pb.extra_cuts.append({'pts': hp, 'closed': True, 'nome': 'furo da caneca + fenda da alca'})
        pb.no_art.append({'poly': hp, 'motivo': 'furo da caneca e fenda da alca', 'tipo': 'proibido'})
        holes.append(hp)
    pb.so_cor.append('P')
    pb.so_cor_info = {'P': {'furos': holes}}
    pb.box = {'bbox': (0, Wx, 0, Wy, -Hl, 0), 'faces': ['z1', 'x0', 'x1', 'y0', 'y1']}
    plat = _P(rect(0, 0, Wx, Wy))
    pmin = min(plat.exterior.distance(_P(h)) for h in holes)
    entre = _P(holes[0]).distance(_P(holes[1])) if n == 2 else GAP2
    pb.checks += [('plataforma = C - 1 - 3t (pernas + aba de cola: folga 1 mm)', Wx, C - 1 - 3 * t, 0.01),
                  ('plataforma = L - 1 - 2t (3t no fundo encaixado)', Wy, L - 1 - (2 * t if fundo == 'automatico' else 3 * t), 0.01),
                  ('juncao furo/fenda: raio do canto concavo >= 1,9 mm', min(_raio_min(holes), 1.9), 1.9, 0.01),
                  ('perna = berco - t/2', Hl, Hb - t / 2, 0.01),
                  ('furo = d + 2', 2 * rf, dc + 2, 0.01),
                  ('ponte furo/fenda ate o vinco das pernas >= 6 mm (medido %.2f)' % pmin, min(R(pmin), PONTE), PONTE, 0.02),
                  ('ponte entre os 2 furos >= 10 mm', min(R(entre), GAP2), GAP2, 0.02),
                  ('caneca acima do berco >= 25 mm (pega para tirar)', min(A - Hb, 25.0), 25.0, 0.01)]
    pb.cotas_h = [(-Hl, 0, '%g' % Hl), (0, Wx, '%g' % Wx), (Wx, Wx + Hl, '%g' % Hl)]
    pb.cotas_v = [(-Hl, 0, '%g' % Hl), (0, Wy, '%g' % Wy), (Wy, Wy + Hl, '%g' % Hl)]
    st.pieces.append(pb)
    st.code, st.slug = CODE, SLUG
    st.pt = 'Caixa para caneca com berço' if n == 1 else 'Caixa para 2 canecas com berço (kit casal)'
    st.en = 'Mug box with insert' if n == 1 else 'Two-mug box with insert (couple kit)'
    st.categoria = 'Tampa encaixada'
    st.norma = ('ECMA A60.20 (fundo automatico) + tampa encaixada' if fundo == 'automatico' else 'ECMA A20.20.03.01 (tampa encaixada reta)') + ' + berço sem cola com furo da caneca e fenda da alça'
    st.material = 'Cartao triplex 350 g (t 0,5); caneca de porcelana ate 450 ml. Acima de 450 ml ou kit em loja: micro-ondulado E (t 1,5)'
    st.params.update({'diametro_caneca': dc, 'furo': R(2 * rf), 'fenda_alca': ws, 'alca_proj': pj, 'altura_berco': Hb})
    st.variacoes = {'canecas': str(n), 'd': '%g' % dc, 'alca': '%g' % ws, 'proj': '%g' % pj, 'berco': '%g' % Hb, 'visor': visor, 'trava': trava, 'fundo': fundo}
    # (banca arte r1) ancora completa para o 3D
    st.posicao_pecas = {'berco': {'dentro_de': 'caixa', 'apoia_em': 'face interna do fundo',
                                  'origem': 'canto interno Frente x Lateral esquerda, na face interna do fundo (z = 0)',
                                  'eixo_x_faca': 'C (ao longo da Frente, para a Lateral direita)', 'eixo_y_faca': 'L (da Frente para o Verso)',
                                  'borda_para_frente': 'ymin (Perna frente)', 'rotacao_graus': 0,
                                  'x_mm': R((C - Wx) / 2), 'y_mm': R((L - Wy) / 2), 'plataforma_z_mm': Hb,
                                  'z_referencia': 'altura da face de cima da plataforma medida da face interna do fundo (no fundo automatico, de cima das 2 camadas)',
                                  'lado_alca': 'LD' if n == 1 else 'LE e LD (alcas para fora)', 'canecas': [{'x_mm': R((C - Wx) / 2 + cx), 'y_mm': R((L - Wy) / 2 + cy), 'diametro_furo': R(2 * rf), 'alca_para': 'LD' if sg > 0 else 'LE'} for cx, sg in cxs],
                                  'nota': 'plataforma impressa para cima; pernas para baixo encostadas nas 4 paredes; girar 180 graus troca o lado da alca'}}
    # (banca arte r1) com visor: logo na faixa ABAIXO do visor (retangulo deitado); faixa < 18 mm -> logo principal na tampa
    if visor != 'nao':
        F = body.panels['F']; fx0, fy0, fx1, fy1 = F.poly.bounds
        vy = min(y for c in body.extra_cuts if c.get('nome') == 'visor' for _, y in c['pts'])
        ylo, yhi = R(fy0 + 3.5), R(vy - 3.5)
        if fundo == 'encaixado': ylo = R(fy0 + 3.5)
        for a in body.art:
            if a['panel'] == 'F':
                if yhi - ylo >= 18.0:
                    a['area_logo'] = [(R(fx0 + 6), ylo), (R(fx1 - 6), ylo), (R(fx1 - 6), yhi), (R(fx0 + 6), yhi)]
                    a['nota'] = 'Frente: logo na faixa abaixo do visor'
                else:
                    a['principal'] = False
                    for b in body.art:
                        if b['panel'] == 'T1': b['principal'] = True; b['nota'] = 'tampa: face principal da logo (faixa da Frente sob o visor baixa demais)'
    st.montagem = passos + [
        'BERCO: vincar e dobrar as 4 pernas para baixo (lado impresso da plataforma para cima). Descer o berco pelo topo aberto ate apoiar no fundo.',
        'Descer a caneca pelo furo com a ALCA alinhada na fenda: a caneca apoia no fundo e o berco segura no meio. Para a alca do outro lado, girar o berco.' if n == 1 else
        'Descer cada caneca pelo seu furo com a ALCA na fenda (alcas para fora, cada uma do seu lado).',
        'Fechar o topo: abas de po, tampa e lingueta.',
        'Folgas: furo = caneca + 2 mm; fenda %g mm (alca ate %g mm de espessura); alca sai ate %g mm do corpo; berco a %g mm do fundo.' % (ws, ws - 2, pj, Hb)]
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
