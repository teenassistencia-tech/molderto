# -*- coding: utf-8 -*-
"""E0027 - Caixa gaveta de laterais duplas: gaveta SEM COLA (bandeja FEFCO 0422 com frente dupla e recorte de dedo)
+ luva colada (tubo aberto nas 2 pontas). Micro-ondulado E (t 1,5) ou cartao 450 g (t 0,6). Mais firme que a E0006.
C x L x A = medida interna da gaveta (C = largura da frente, L = profundidade, A = altura).
Uso: python E0027_gaveta_parede_dupla.py C L A [t] [--var recorte=frente|ambas|nao] [--var dedo=sim|nao]"""
from molderto import Structure, Piece, R, rect, cli
from molderto_ondulado import caixa_parede_dupla
from molderto_pecas import cola_recuada, recorte_meia_lua

CODE, SLUG = 'E0027', 'gaveta_parede_dupla'
SIZES = [(120, 120, 40), (200, 150, 60), (300, 220, 80)]


def luva(Wgav, Dgav, Hgav, t, recorte):
    """Tubo ao longo da profundidade (eixo Y da faca). Wgav/Hgav/Dgav = gaveta por fora."""
    folga = 1.0 if t < 1 else 2.0
    pc = Piece('luva', 'Luva', 'Sleeve')
    Ws = R(Wgav + folga + 2 * t)       # vao = gaveta + folga; +t vinco a vinco; +t da aba de cola por dentro do Lado
    Hs = R(Hgav + folga + t)
    Len = R(Dgav)
    G = R(max(8, min(18, Hs - t - 2)))
    # (banca r6: vinco) ondulado: a aba de cola (t) fica entre a Base e o Lado da emenda -> Base + t e Lado da emenda com altura cheia
    eb = R(t) if t >= 1 else 0.0
    Ws2 = R(Ws + eb); Hs2 = R(Hs if t >= 1 else Hs - t)
    x = [0, Ws, Ws + Hs, Ws + Hs + Ws2, Ws + Hs + Ws2 + Hs2]
    top = rect(0, 0, Ws, Len); cover = None
    if recorte != 'nao':     # meia-lua na ponta da frente do Topo (puxar); recorte=ambas tambem atras (empurrar)
        r = R(min(14, 0.18 * Ws, 0.3 * Len))
        cover = top
        top = recorte_meia_lua(top, Ws / 2, 0, r, 2.0)
        if recorte == 'ambas': top = recorte_meia_lua(top, Ws / 2, Len, r, 2.0)
    pc.add('TP', 'Topo', 'Top', 'face', top, cover=cover)
    pc.add('S1', 'Lado direito', 'Right side', 'face', rect(x[1], 0, x[2], Len), 'TP', [(x[1], 0), (x[1], Len)], 90)
    pc.add('BS', 'Base', 'Bottom', 'face', rect(x[2], 0, x[3], Len), 'S1', [(x[2], 0), (x[2], Len)], 90)
    pc.add('S2', 'Lado esquerdo (emenda)', 'Left side (seam)', 'face', rect(x[3], 0, x[4], Len), 'BS', [(x[3], 0), (x[3], Len)], 90)
    m = 1.0 if t < 1 else R(t + 1.0)
    ch = R(min(4, G * 0.3, Len * 0.1))
    gp = [(0, m), (-G, m + ch), (-G, Len - m - ch), (0, Len - m)]
    pc.add('COLA', 'Aba de cola', 'Glue flap', 'glue', gp, 'TP', [(0, m), (0, Len - m)], 90)
    gc = cola_recuada(gp, [(0, m), (0, Len - m)], 2.0 if t < 1 else R(t + 1.0))
    pc.glue.append({'panel': 'COLA', 'target': 'S2', 'poly': gc, 'lado': 'frente', 'nota': 'cola no lado impresso da aba (sem tinta/verniz); gruda por dentro do Lado esquerdo (emenda). Ondulado: cola PVA ou hot-melt.'})
    pc.no_art.append({'poly': gc, 'motivo': 'cola', 'tipo': 'proibido'})
    pc.box = {'bbox': (0, Ws, 0, Len, -Hs, 0), 'faces': ['x0', 'x1', 'z0', 'z1']}
    pc.art += [{'panel': 'TP', 'up3d': (0, 1, 0), 'principal': True, 'nota': 'topo da luva; texto de pe para quem olha a gaveta de frente (a frente da gaveta sai pela borda de baixo da faca)'},
               {'panel': 'S1', 'up3d': (0, 0, 1)}, {'panel': 'S2', 'up3d': (0, 0, 1)}, {'panel': 'BS', 'up3d': (0, -1, 0), 'nota': 'base (por baixo)'}]
    pc.cotas_h = [(-G, 0, '%g' % G), (0, x[1], '%g' % Ws), (x[1], x[2], '%g' % Hs), (x[2], x[3], '%g' % Ws2), (x[3], x[4], '%g' % Hs2)]
    pc.cotas_v = [(0, Len, '%g' % Len)]
    pc.checks += [('vao da luva na largura = gaveta por fora + folga (+t da aba de cola)', Ws - 2 * t, Wgav + folga, 0.01),
                  ('vao da luva na altura = gaveta por fora + folga', Hs - t, Hgav + folga, 0.01),
                  ('planificado da luva = G + 2Ws + 2Hs - t (+2t em ondulado)', x[4] + G, G + 2 * Ws + 2 * Hs - t + (2 * t if t >= 1 else 0), 0.01)]
    return pc


def build(C, L, A, t=1.5, recorte='frente', dedo='sim'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert C >= 70 and L >= 60 and A >= 25, 'minimos: C 70, L 60, A 25 mm'
    assert L >= 0.9 * A, 'gaveta muito alta para a profundidade (as orelhas nao cabem): use L >= 0,9 A'
    st = Structure(CODE, SLUG, 'Caixa gaveta de laterais duplas (gaveta sem cola + luva)', 'Drawer box with double-wall glueless tray and sleeve', 'Gaveta',
                   'gaveta FEFCO 0422 (frente dupla) + luva colada',
                   {'C': C, 'L': L, 'A': A}, t, 'Micro-ondulado onda E (1,5 mm) ou cartao 450 g (t 0,6)', {'recorte': recorte, 'dedo': dedo},
                   ['Vincar todas as linhas azuis das duas pecas; vincos duplos (faixa entre 2 vincos) com regua dupla. Onda paralela aos vincos das laterais.',
                    'GAVETA: levantar Frente e Verso, dobrar as 4 orelhas para dentro; levantar cada lateral e ROLAR a lateral interna por cima das orelhas, encaixando as linguetas nas fendas.',
                    'Rolar a Frente interna para dentro e encaixar as linguetas (o recorte de dedo das 3 camadas fica alinhado). Nenhuma cola na gaveta.',
                    'LUVA: passar cola na aba de cola e fechar o tubo (a aba gruda por dentro do Lado esquerdo).',
                    'Deslizar a gaveta na luva com a Frente do lado da meia-lua (borda de baixo da faca da luva); assim a logo do topo fica de pe.'] +
                   (['Sem recorte de dedo: a gaveta sai empurrando pelo fundo aberto da luva (ou cole uma fita de puxar de 10 mm sob a gaveta).'] if dedo == 'nao' and recorte == 'nao' else []))
    g = Piece('gaveta', 'Gaveta', 'Drawer')
    i = caixa_parede_dupla(g, C, L, A, t, rolar=('E', 'D', 'F'), tampa=False, dedo=(dedo != 'nao'), folga=0.5)
    Bx, By, H, Hi, wE, wF = i['Bx'], i['By'], i['H'], i['Hi'], i['wE'], i['wF']
    g.panels['B'].pt = 'Fundo da gaveta (por baixo)'
    # arte: com a gaveta fechada so a Frente aparece; o resto fica dentro da luva
    novas = []
    for a in g.art:
        k = a['panel']
        if k == 'PF':
            a['principal'] = False; a['nota'] = 'frente da gaveta (aparece com a caixa fechada)'; novas.append(a)
        elif k in ('PFI', 'PEI', 'PDI'):
            novas.append(a)
        elif k in ('PE', 'PD', 'PV'):
            g.so_cor.append(k)
        else:   # fundo: escondido na luva
            g.no_art.append({'poly': g.panels[k].pts, 'motivo': 'fundo da gaveta fica dentro da luva (so cor)', 'tipo': 'evitar_texto'})
    g.art = novas
    g.cotas_h = [(-H - wE - Hi, -H - wE, '%g' % Hi), (-H - wE, -H, '%g' % wE), (-H, 0, '%g' % H), (0, Bx, '%g' % Bx), (Bx, Bx + H, '%g' % H), (Bx + H, Bx + H + wE, '%g' % wE), (Bx + H + wE, Bx + H + wE + Hi, '%g' % Hi)]
    g.cotas_v = [(-H - wF - Hi, -H - wF, '%g' % Hi), (-H - wF, -H, '%g' % wF), (-H, 0, '%g' % H), (0, By, '%g' % By), (By, By + H, '%g' % H)]
    lv = luva(R(Bx + t), R(By + t), R(H + t), t, recorte)
    st.pieces += [lv, g]
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
