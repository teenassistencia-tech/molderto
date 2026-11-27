# -*- coding: utf-8 -*-
"""E0026 - Caixa tampa e fundo SEM COLA (2 bandejas de laterais duplas, FEFCO 0422 + tampa 0422 que veste o fundo).
Fundo e tampa: laterais roladas presas por orelhas e linguetas nas fendas (nenhuma gota de cola).
C x L x A = medida interna do FUNDO. Micro-ondulado E (t 1,5) ou cartao 450 g (t 0,6).
Uso: python E0026_tampa_fundo_sem_cola.py C L A [t] [--var tampa=auto|total|altura_em_mm]"""
from molderto import Structure, Piece, R, rect, cli
from molderto_ondulado import caixa_parede_dupla
from molderto_pecas import recorte_meia_lua

CODE, SLUG = 'E0026', 'tampa_fundo_sem_cola'
SIZES = [(150, 150, 60), (250, 180, 80), (350, 250, 100)]


def _cotas(pc, i):
    Bx, By, H, Hi, wE = i['Bx'], i['By'], i['H'], i['Hi'], i['wE']
    pc.cotas_h = [(-H - wE - Hi, -H - wE, '%g' % Hi), (-H - wE, -H, '%g' % wE), (-H, 0, '%g' % H), (0, Bx, '%g' % Bx),
                  (Bx, Bx + H, '%g' % H), (Bx + H, Bx + H + wE, '%g' % wE), (Bx + H + wE, Bx + H + wE + Hi, '%g' % Hi)]
    pc.cotas_v = [(-H, 0, '%g' % H), (0, By, '%g' % By), (By, By + H, '%g' % H)]


def build(C, L, A, t=1.5, tampa='auto'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert C >= 60 and L >= 50 and A >= 25, 'minimos: C 60, L 50, A 25 mm'
    assert L >= 0.9 * A, 'caixa muito alta para a largura (as orelhas nao cabem): use L >= 0,9 A'
    folga = 1.0 if t < 1 else 2.0                  # folga total entre fundo (por fora) e tampa (por dentro)
    Hf = R(A + t + 0.5)                            # parede externa do fundo
    if tampa == 'auto':
        At = R(max(20, round(0.45 * A)))
    elif tampa == 'total':
        At = R(Hf + t)                             # tampa total: a parede da tampa chega na mesa
    else:
        At = float(tampa)
    At = min(At, R(Hf + t)); At = max(At, 20.0)
    st = Structure(CODE, SLUG, 'Caixa tampa e fundo sem cola (laterais duplas)', 'Glueless lid and base box (double side walls)', 'Tampa encaixada',
                   'FEFCO 0422 (fundo) + tampa 0422 telescopica, sem cola',
                   {'C': C, 'L': L, 'A': A, 'altura_tampa': At}, t, 'Micro-ondulado onda E (1,5 mm) ou cartao 450 g (t 0,6)', {'tampa': tampa},
                   ['Vincar todas as linhas azuis das duas pecas; os vincos duplos (faixa de 2 a 6 mm entre 2 vincos) pedem regua dupla. Onda paralela aos vincos das laterais.',
                    'FUNDO: levantar Frente e Verso, dobrar as 4 orelhas para dentro (encostam nas laterais).',
                    'Levantar cada lateral e ROLAR a lateral interna por cima das orelhas, encaixando as linguetas nas fendas do fundo.',
                    'TAMPA: montar do mesmo jeito (ela e maior e mais baixa). Nenhuma cola.',
                    'Colocar o produto no fundo e vestir a tampa (a borda dobrada da tampa fica para baixo; frente com frente).'])
    # ---------------- Fundo
    f = Piece('fundo', 'Fundo', 'Base')
    i = caixa_parede_dupla(f, C, L, A, t, rolar=('E', 'D'), tampa=False, folga=0.5)
    _cotas(f, i)
    Bx, By, H = i['Bx'], i['By'], i['H']
    f.panels['B'].pt = 'Fundo (por baixo)'
    for a in f.art: a['principal'] = False      # a logo principal fica no topo da tampa
    # ---------------- Tampa (vista de cima: esquerda/direita da faca = da caixa)
    Ct = R(Bx + t + folga); Lt = R(By + t + folga)   # fundo por fora (vinco a vinco + t) + folga
    tp = Piece('tampa', 'Tampa', 'Lid')
    j = caixa_parede_dupla(tp, Ct, Lt, At, t, rolar=('E', 'D'), tampa=False, folga=0.5)
    _cotas(tp, j)
    ren = {'B': ('Tampa (topo)', 'Lid top'), 'PE': ('Lateral esquerda', 'Left side'), 'PD': ('Lateral direita', 'Right side'),
           'PEI': ('Lateral esquerda interna', 'Inner left side'), 'PDI': ('Lateral direita interna', 'Inner right side'),
           'SE': ('Borda da lateral esquerda', 'Left side rim'), 'SD': ('Borda da lateral direita', 'Right side rim')}
    for k, (a, b) in ren.items():
        tp.panels[k].pt, tp.panels[k].en = a, b
    tp.art = [{'panel': 'B', 'up3d': (0, 1, 0), 'principal': True, 'nota': 'topo da tampa; texto de pe para quem olha a caixa de frente. ATENCAO: 4 fendas de trava cortam a borda esquerda/direita do topo (a ponta das linguetas aparece ali); a area segura ja desconta.'}]
    if tampa == 'total':    # (banca r6: vinco + corte) tampa total vira pistao e chega na mesa: meia-lua de dedo na Frente e no Verso da tampa
        Hl = j['H']; r = R(min(15, max(12, 0.12 * j['Bx']), 0.45 * Hl))
        for k, yb in (('PF', -Hl), ('PV', j['By'] + Hl)):
            p_ = tp.panels[k]; p_.cover = p_.pts
            p_.pts = recorte_meia_lua(p_.pts, j['Bx'] / 2, yb, r, 2.0)
            tp.no_art.append({'poly': [(round(j['Bx'] / 2 + (r + 1) * __import__('math').cos(a / 20 * 3.14159), 4), round(yb + (r + 1) * __import__('math').sin(a / 20 * 3.14159) * (1 if k == 'PF' else -1), 4)) for a in range(21)], 'motivo': 'recorte de dedo', 'tipo': 'proibido'})
    for k in ('PF', 'PV', 'PE', 'PD'):
        tp.art.append({'panel': k, 'up3d': (0, 0, 1), 'nota': 'parede da tampa; o topo da tampa fica para cima'})
    tp.so_cor += ['PEI', 'PDI']   # (banca r6: arte) interior da tampa: so cor (frente/verso/topo internos sao o verso do papel)
    tp.checks += [('vao interno da tampa no comprimento = fundo por fora (Bx + t) + folga', j['Bx'] - 6 * t - 1.0, Bx + t + folga, 0.01),
                  ('vao interno da tampa na largura = fundo por fora (By + t) + folga', j['By'] - 2 * t - 1.0, By + t + folga, 0.01)]
    # ---------------- arte do fundo: a tampa cobre a parte de cima das paredes
    cob = R(j['H'] + t)                    # parede externa da tampa + espessura do topo
    vis = R(H - cob)
    xl, xr = R(t), R(Bx - t)
    paredes = {'PF': (lambda a, b: rect(xl, -b, xr, -a)), 'PV': (lambda a, b: rect(xl, By + a, xr, By + b)),
               'PE': (lambda a, b: rect(-b, 0, -a, By)), 'PD': (lambda a, b: rect(Bx + a, 0, Bx + b, By))}
    novas = []
    for a in f.art:
        k = a['panel']
        if k not in paredes:
            novas.append(a); continue
        if vis < 12:
            f.no_art.append({'poly': f.panels[k].pts, 'motivo': 'parede externa do fundo coberta pela tampa', 'tipo': 'escondido_aceita_sangria'})
            continue
        f.no_art.append({'poly': paredes[k](max(vis, 0), H), 'motivo': 'coberta pela tampa (so cor)', 'tipo': 'evitar_texto'})
        a['visivel'] = paredes[k](0, vis)
        a['nota'] = 'so a faixa de %g mm junto da base fica visivel com a tampa' % vis
        novas.append(a)
    f.art = novas
    st.pieces += [tp, f]
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
