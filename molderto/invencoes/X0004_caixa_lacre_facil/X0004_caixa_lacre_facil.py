# -*- coding: utf-8 -*-
"""X0004 - Caixa Lacre-Facil (Exclusivas Molderto, INVENCAO - aguarda teste fisico do Paulo).
Caixa sem cola com LACRE EMBUTIDO: a aba da frente da tampa desce POR FORA da frente e uma flecha com farpas trava numa fenda.
So abre puxando o ZIPER (2 picotes); a parte de baixo da aba fica presa na frente = prova de violacao, sem etiqueta-lacre.
Corpo: fundo + laterais de parede dupla roladas (orelhas presas entre as camadas, linguetas no fundo), tampa com abas laterais.
C x L x A = medida interna. Uso: python X0004_caixa_lacre_facil.py C L A [t]"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'estruturas'))
from molderto import Structure, Piece, R, rect, rrect, fillet, cli
from molderto_ondulado import caixa_parede_dupla

CODE, SLUG = 'X0004', 'caixa_lacre_facil'
SIZES = [(100, 70, 40), (130, 95, 45), (180, 130, 60)]


def picote(x0, x1, y, corte=3.0, ponte=1.0):
    """Linha de picote horizontal de x0 a x1 (cortes de 'corte' mm, pontes de 'ponte' mm). Comeca e termina com ponte."""
    segs = []
    n = max(1, int((x1 - x0 - ponte) // (corte + ponte)))
    sobra = (x1 - x0) - n * corte - (n + 1) * ponte
    x = x0 + ponte + sobra
    for _ in range(n):
        segs.append([(R(x), R(y)), (R(x + corte), R(y))]); x += corte + ponte
    return segs


def build(C, L, A, t=0.4):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert C >= 80 and L >= 60 and 35 <= A <= 90, 'minimos: C 80, L 60; A entre 35 e 90 mm'
    assert L >= 0.9 * A, 'caixa muito alta para a largura (as orelhas nao cabem): use L >= 0,9 A'
    st = Structure(CODE, SLUG, 'Caixa Lacre-Facil (lacre de violacao embutido)', 'Tamper-Lock Box (built-in tamper evidence)', 'Exclusivas Molderto',
                   'invencao Molderto (4 pontos de cola nas orelhas; corpo de laterais roladas tipo FEFCO 0422)',
                   {'C': C, 'L': L, 'A': A}, t, 'Cartao triplex 350 g (fibra do cartao PARALELA ao ziper: horizontal na faca)', {},
                   ['Vincar todas as linhas azuis. Nao dobrar nem forcar a faixa do ziper (entre os 2 picotes).',
                    'Levantar a Frente e o Verso; dobrar as 4 orelhas para dentro e passar cola (ou dupla-face) no lado impresso delas (area verde).',
                    'Levantar cada lateral e apertar contra as 2 orelhas coladas (sem essa cola daria para abrir a caixa pela lateral sem rasgar o lacre).',
                    'ROLAR a lateral interna por cima das orelhas, encaixando as linguetas nas fendas do fundo.',
                    'Colocar o produto (deixar ~20 mm livres atras da frente, na altura da fenda: a flecha entra ali).',
                    'Fechar a tampa: abas laterais da tampa por DENTRO das laterais; a aba da frente desce POR FORA da frente.',
                    'Dobrar a flecha 90 graus para dentro e empurrar na fenda da frente ate as farpas passarem (estalo). Pronto: caixa lacrada.',
                    'CLIENTE: levantar a lingueta do ziper (canto esquerdo da aba) e puxar para a direita. A tampa abre; a tira de baixo com a flecha fica presa na frente (prova de que a caixa foi aberta). A caixa ainda fecha pelas abas laterais da tampa.'])
    pc = Piece('caixa', 'Caixa', 'Box')
    i = caixa_parede_dupla(pc, C, L, A, t, rolar=('E', 'D'), tampa=True, folga=0.5)
    Bx, By, H, Hi, Y0, Ty = i['Bx'], i['By'], i['H'], i['Hi'], i['Y0'], i['Ty']
    # tira a faixa + lingueta da frente (fecho por dentro) e poe a ABA DO LACRE por fora
    for k in ('TL', 'TSF'):
        del pc.panels[k]
    pc.no_art = [n for n in pc.no_art if 'lingueta escondida' not in n['motivo'] and not (n['motivo'].startswith('faixa escondida') and n['poly'] == pc.no_art and False)]
    pc.no_art = [n for n in pc.no_art if not (n['motivo'].startswith('faixa escondida') and n['poly'] and min(p[1] for p in n['poly']) >= R(Y0 + Ty) - 0.01)]
    # (banca volta 1, vinco) tampa mais longa t + 0,3: a aba desce por FORA da frente (sem apertar a quina)
    Ty2 = R(Ty + t + 0.3)
    pc.panels['T'].pts = rect(0, Y0, Bx, Y0 + Ty2)
    yT = R(Y0 + Ty2)
    F = R(min(H - 12.0, max(28.0, 0.5 * A)))       # altura da aba do lacre (a fenda fica F abaixo do topo da frente)
    cA = 1.5                                        # chanfro nas pontas junto ao vinco (canto 135 graus)
    xa, xb = R(t), R(Bx - t)                        # aba cobre a frente toda (frente vai de t a Bx - t)
    # ZIPER (banca: arte) faixa de 8 mm a 5 mm da borda de baixo -> sobra faixa de cima para logo/texto
    wz = 8.0
    y2z = R(yT + F - 5.0); y1z = R(y2z - wz)
    Lp = 16.0                                       # lingueta de puxar: 16 mm na esquerda, saliente 4 mm (borda da aba recuada R1 fora dela)
    rec = 4.0
    aba = fillet([(xa + rec + cA, yT), (xb - cA, yT), (xb, yT + cA), (xb, yT + F), (xa + rec, yT + F), (xa + rec, y2z), (xa, y2z), (xa, y1z), (xa + rec, y1z), (xa + rec, yT + cA)],
                 {3: 2.0, 4: 2.0, 5: 1.0, 6: 1.0, 7: 1.0, 8: 1.0})
    # flecha (banca: vinco + corte) pescoco 2t + 1,5 (so atravessa frente + aba), cabeca = pescoco + 8 (farpa >= 2 mm alem da fenda por lado, medida)
    cx = Bx / 2
    wn = R(min(20.0, 0.25 * C)); Ln = R(2 * t + 1.5)
    wh = R(wn + 8.0); Lh = R(12.0)       # (banca volta 2) cabeca medida >= fenda + 4 e maior que o vao dos alivios (ponta da farpa R0,3)
    ys = R(yT + F)
    seta = fillet([(cx - wn / 2, ys), (cx + wn / 2, ys), (cx + wn / 2, ys + Ln), (cx + wh / 2, ys + Ln), (cx + 2.0, ys + Ln + Lh), (cx - 2.0, ys + Ln + Lh),
                   (cx - wh / 2, ys + Ln), (cx - wn / 2, ys + Ln)], {3: 0.3, 4: 2.0, 5: 2.0, 6: 0.3})
    pc.add('TF', 'Aba do lacre (frente da tampa)', 'Tamper flap (lid front)', 'aba_visivel', aba, 'T', [(xa + rec + cA, yT), (xb - cA, yT)], 90)
    pc.add('FS', 'Flecha do lacre', 'Lock arrow', 'tuck', seta, 'TF', [(cx - wn / 2, ys), (cx + wn / 2, ys)], 90)
    pc.no_art.append({'poly': seta, 'motivo': 'flecha (entra na caixa pela fenda)', 'tipo': 'escondido_aceita_sangria'})
    # fenda (banca: vinco + corte) = corte simples ("sorriso") de pescoco + 2 mm, com alivios de 2 mm a 45 graus nas pontas: sem vao para calco
    yf = R(-H + F)
    wf = R(wn + 2.0)
    a45 = R(2.0 / math.sqrt(2))
    pc.extra_cuts.append({'pts': [(R(cx - wf / 2 - a45), R(yf - a45)), (R(cx - wf / 2), yf), (R(cx + wf / 2), yf), (R(cx + wf / 2 + a45), R(yf - a45))], 'closed': False, 'nome': 'fenda do lacre (corte simples com alivios)'})
    pc.no_art.append({'poly': rrect(cx - wf / 2 - 3, yf - 3, cx + wf / 2 + 3, yf + 2, 2.0), 'motivo': 'fenda do lacre', 'tipo': 'proibido'})
    pc.panels['PF'].label_dy = R(-0.22 * H)
    # picotes do zíper (cortes 3 / pontes 1) de x = xa + Lp ate 1 mm da borda direita; na lingueta, corte continuo
    xz0 = R(xa + Lp)
    for y in (y1z, y2z):
        for sg in picote(xz0, R(xb + 0.0), y):
            pc.extra_cuts.append({'pts': sg, 'closed': False, 'nome': 'picote do ziper'})
        pc.extra_cuts.append({'pts': [(xa, y), (xz0, y)], 'closed': False, 'nome': 'corte da lingueta do ziper'})
    pc.no_art.append({'poly': rect(xz0, y1z - 1.0, xb, y2z + 1.0), 'motivo': 'faixa do ziper (rasga ao abrir): so cor, sem logo/texto', 'tipo': 'evitar_texto'})
    # (banca volta 1, vinco) corpo sem cola deixava abrir pela lateral (soltar a lingueta e girar a lateral para fora) sem marca:
    # 1 ponto de cola por canto: lado impresso da orelha na face de dentro da lateral externa (lateral nao gira mais)
    from shapely.geometry import Polygon as _P
    for o_, alvo in (('OFE', 'PE'), ('OVE', 'PE'), ('OFD', 'PD'), ('OVD', 'PD')):
        gp = _P(pc.panels[o_].pts).buffer(-3.0, join_style=2)
        pc.glue.append({'panel': o_, 'target': alvo, 'poly': [(R(x), R(y)) for x, y in gp.exterior.coords[:-1]], 'lado': 'frente'})
        pc.no_art.insert(0, {'poly': [(R(x), R(y)) for x, y in gp.buffer(1.0, join_style=2).exterior.coords[:-1]], 'motivo': 'cola da orelha (sem tinta/verniz/laminacao: a cola tem que pegar, senao a lateral gira e abre sem violar o lacre)', 'tipo': 'proibido'})
    # 3D: a aba fica no plano da frente (y = -0,5t, por fora); a flecha entra horizontal na altura da fenda
    pe = pc.box['planos_extra']; pe.pop('y0t', None)
    zf = R(-(H + t) + F)
    pe['zseta'] = (2, zf)
    pc.box['faces'] = ['x0', 'x1', 'y0', 'y1', 'z0', 'z1']
    b_ = pc.box['bbox']; yab = R(By - Ty2)   # a aba do lacre fica 1,5t + 0,3 por fora da frente: face y0 no meio entre frente e aba
    pc.box['bbox'] = (b_[0], b_[1], R(yab / 2), b_[3], b_[4], b_[5]); pe['y0aba'] = (1, yab)
    # arte da aba do lacre: visivel (texto "LACRADO / puxe aqui" na faixa de baixo; logo em cima)
    pc.art.append({'panel': 'TF', 'up3d': (0, 0, -1), 'nota': 'aba do lacre (por fora da frente). Faixa do ziper so cor; impressao sugerida: "PUXE AQUI" junto a lingueta, a esquerda.'})
    for a in pc.art:
        if a['panel'] == 'T': a['principal'] = True
    # a aba cobre a parte de cima da frente: arte da frente so abaixo da aba
    pc.no_art.append({'poly': rect(R(t), R(-H), R(Bx - t), R(-H + F + 1.0)), 'motivo': 'parte da frente coberta pela aba do lacre', 'tipo': 'evitar_texto'})
    pc.checks += [('aba do lacre: fenda a >= 8 mm do vinco do fundo', min(H - F, 999), max(H - F, 8.0), 0.01),
                  ('flecha: pescoco = 2t + 1,5 (atravessa frente + aba)', Ln, 2 * t + 1.5, 0.01),
                  ('fenda = pescoco + 2 mm', wf, wn + 2.0, 0.01),
                  ('cabeca da flecha medida >= fenda + 4 e > vao dos alivios', _P(seta).bounds[2] - _P(seta).bounds[0], max(_P(seta).bounds[2] - _P(seta).bounds[0], wf + 4.0, wf + 2 * a45 + 0.5), 0.01),
                  ('faixa do ziper inteira dentro da aba (folga >= 4 mm)', min(y1z - yT, yT + F - y2z), max(4.0, min(y1z - yT, yT + F - y2z)), 0.01), ('tampa = By + 1,5t + 0,3 (aba por fora)', Ty2, By + 1.5 * t + 0.3, 0.01)]
    pc.cotas_v = [(-H, 0, '%g' % H), (0, By, '%g' % By), (By, Y0, '%g' % (Y0 - By)), (Y0, yT, '%g' % Ty2), (yT, ys, '%g' % F), (ys, ys + Ln + Lh, '%g' % (Ln + Lh))]
    pc.cotas_h = [(-H - i['wE'] - Hi, -H - i['wE'], '%g' % Hi), (-H, 0, '%g' % H), (0, Bx, '%g' % Bx), (Bx, Bx + H, '%g' % H)]
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
