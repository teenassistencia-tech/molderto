# -*- coding: utf-8 -*-
"""E0021 - Caixa de doces com tampa articulada (bandeja de cantos colados + tampa presa na parede de tras, lingueta na frente). Cartao.
Uso: brigadeiros, docinhos, bombons, cookies, salgados, lembrancinhas. C x L x A = interna.
Uso: python E0021_caixa_doces_tampa_articulada.py C L A [t] [--var visor=nao|retangular|redondo] [--var dedo=sim|nao]"""
import math
from molderto import Structure, Piece, R, rect, rrect, circle, fillet, cli, FOLGA
from molderto_pecas import bandeja, recorte_meia_lua

CODE, SLUG = 'E0021', 'caixa_doces_tampa_articulada'
SIZES = [(80, 80, 35), (120, 120, 35), (200, 150, 45)]


def build(C, L, A, t=0.4, visor='nao', dedo='sim'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert C >= 50 and L >= 50 and A >= 20, 'minimos: C 50, L 50, A 20 mm'
    st = Structure(CODE, SLUG, 'Caixa de doces com tampa articulada', 'Hinged lid treat box (tray + tuck lid)', 'Alimentos',
                   'bandeja colada (ECMA B) + tampa articulada com lingueta',
                   {'C': C, 'L': L, 'A': A}, t, 'Cartao duplex/triplex 300 a 350 g (alimento: cartao proprio para contato ou forminhas)',
                   {'visor': visor, 'dedo': dedo},
                   ['Vincar todas as linhas azuis.', 'Levantar as 4 paredes.',
                    'Passar cola no lado impresso das 4 abas de canto e grudar cada uma por dentro da parede esquerda/direita. Segurar 30 s cada canto.',
                    'Colocar os doces (com o berco E0022, se quiser: berco com altura <= altura da caixa - lingueta - 3 mm, para a lingueta passar).',
                    'Fechar a tampa (presa na parede de tras) e encaixar a lingueta por dentro da parede da frente. Para abrir, puxar pelo recorte de dedo.'] +
                   (['Caixa acima de 150 mm: a tampa so com lingueta pode empenar; prefira cartao 350 g.'] if max(C, L) > 150 else []))
    pc = Piece('caixa', 'Caixa', 'Box')
    Bx, By, Hw, g = bandeja(pc, C, L, A, t, up_paredes=(0, 0, -1), nome_base=('Fundo (por baixo)', 'Base (underside)'))
    # tampa: presa no topo da parede de tras (PV), cobre a boca toda; (rodada 5, vinco/corte) Dl = L, como Dl = Wl - t do fecho_tampa
    yH = R(By + Hw)
    # (28/11, revisao geral - corte) abas de cola da Parede verso param 1,5 mm abaixo da dobradica da tampa (antes: lasca de 12 graus x 0,4 mm
    # entre a ponta da aba e a tampa, que e 0,4 mm mais larga que a parede)
    from shapely.geometry import Polygon as _P, box as _bx
    corte_ = _bx(-1e4, -1e4, 1e4, yH - 1.5)
    for pid in ('CVE', 'CVD'):
        p_ = pc.panels[pid]
        g_ = _P(p_.pts).intersection(corte_)
        p_.pts = [(R(x), R(y)) for x, y in g_.exterior.coords[:-1]]
        (ax0, ay0), (ax1, ay1) = p_.axis
        p_.axis = [(ax0, min(ay0, R(yH - 1.5))), (ax1, min(ay1, R(yH - 1.5)))]
        for gl in pc.glue:
            if gl['panel'] == pid:
                gg = _P(gl['poly']).intersection(_bx(-1e4, -1e4, 1e4, yH - 1.5 - 2.0))
                gl['poly'] = [(R(x), R(y)) for x, y in gg.exterior.coords[:-1]]
    pc.no_art = [n for n in pc.no_art if n['motivo'] != 'cola'] + [{'poly': g['poly'], 'motivo': 'cola', 'tipo': 'proibido'} for g in pc.glue]
    Dl = R(L)
    lid = rect(0, yH, Bx, yH + Dl)
    pc.add('T', 'Tampa', 'Lid', 'face', lid, 'PV', [(R(t + 1.0), yH), (R(Bx - t - 1.0), yH)], 90)   # (rodada 5, corte) vinco para 1 mm antes do corte nas pontas (alivio)
    # lingueta: entra por dentro da parede da frente; largura = vao interno - folga
    Tk = R(max(10.0, min(20.0, 0.6 * Hw)))
    e = R(1.5 * t + FOLGA)
    yT = R(yH + Dl)
    rk = min(0.6 * Tk, Bx * 0.15)
    tk = fillet([(e, yT), (Bx - e, yT), (Bx - e - 1.0, yT + Tk), (e + 1.0, yT + Tk)], {2: rk, 3: rk})
    pc.add('LG', 'Lingueta', 'Tuck flap', 'tuck', tk, 'T', [(e, yT), (Bx - e, yT)], 90)
    pc.no_art.append({'poly': tk, 'motivo': 'aba escondida (lingueta entra na caixa)', 'tipo': 'escondido_aceita_sangria'})
    pc.box['bbox'] = (0, Bx, 0, By, -Hw, 0)
    pc.box['faces'] = ['z0', 'z1', 'x0', 'x1', 'y0', 'y1']
    pc.art[0]['nota'] = 'face de BAIXO (externa)'
    pc.art.append({'panel': 'T', 'up3d': (0, 1, 0), 'principal': visor == 'nao', 'nota': 'topo da tampa: texto de pe para quem olha a caixa pela frente' + ('; com visor: logo nas faixas em volta (principal passa para a parede da frente)' if visor != 'nao' else '')})
    if visor != 'nao':
        for a in pc.art:
            if a['panel'] == 'PF': a['principal'] = True; a['nota'] = 'parede da frente (face principal da logo quando a tampa tem visor)'
    if visor != 'nao':
        m = max(21.0, 0.2 * min(Bx, Dl))     # (rodada 5, arte) moldura >= 21 mm: sobra faixa de logo
        cxv, cyv = Bx / 2, yH + Dl / 2
        if visor == 'redondo':
            vp = circle(cxv, cyv, min(Bx, Dl) / 2 - m)
        else:
            vp = rrect(m, yH + m, Bx - m, yH + Dl - m, 4.0)
        pc.extra_cuts.append({'pts': vp, 'closed': True, 'nome': 'visor'})
        pc.no_art.append({'poly': vp, 'motivo': 'visor (abertura; acetato colado por dentro com 8 mm de sobra)', 'tipo': 'proibido'})
    if dedo == 'sim':
        p = pc.panels['PF']
        r = R(min(12.0, 0.12 * Bx + 4, 0.4 * Hw))
        p.cover = p.pts
        p.pts = recorte_meia_lua(p.pts, Bx / 2, -Hw, r, 2.0)
        pc.no_art.append({'poly': [(R(Bx / 2 + (r + 0.5) * math.cos(k * math.pi / 20)), R(-Hw + (r + 0.5) * math.sin(k * math.pi / 20))) for k in range(21)], 'motivo': 'recorte de dedo', 'tipo': 'proibido'})
        pc.checks.append(('recorte de dedo menor que 40% da parede', r, min(r, 0.4 * Hw), 0.01))
    # a lingueta (Tk) cobre a parte de cima da parede da frente por dentro: so o lado de dentro, a arte externa nao muda
    pc.checks.append(('tampa = L (como as tampas encaixadas)', Dl, L, 0.01))
    pc.checks.append(('lingueta = vao interno - 2 folgas', (Bx - 2 * e), C + 3 * t - 3 * t - 2 * FOLGA, 0.01))
    pc.checks.append(('lingueta menor que a parede', min(Tk, Hw - 3), Tk, 0.01))
    pc.cotas_v = [(-Hw, 0, '%g' % Hw), (0, By, '%g' % By), (By, yH, '%g' % Hw), (yH, yT, '%g' % Dl), (yT, yT + Tk, '%g' % Tk)]
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
