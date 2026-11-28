# -*- coding: utf-8 -*-
"""E0056 - Caixa de bolo / torta com visor: bandeja alta de cantos colados + tampa articulada com lingueta na frente e
abas de po nas paredes laterais (batente: a tampa apoia nas paredes e nas abas e nao afunda no bolo).\nFace principal da logo: tampa (sem visor ou com visor na tampa e na frente); parede da frente quando so a tampa tem visor.
Visor na tampa (e opcional na frente) com acetato por dentro. Cartao triplex 400 g (t 0,6) ou micro-ondulado E (t 1,5).
C x L x A = medida interna (bolo + 10 a 20 mm de folga; A >= altura do bolo + topo/decoracao).
Uso: python E0056_caixa_bolo.py C L A [t] [--var visor=nao|tampa|tampa_frente] [--var formato=retangular|redondo] [--var dedo=sim|nao]"""
import math
from molderto import Structure, Piece, R, rect, rrect, circle, fillet, cli, FOLGA
from molderto_pecas import bandeja, recorte_meia_lua

CODE, SLUG = 'E0056', 'caixa_bolo'
SIZES = [(180, 180, 100), (220, 220, 120), (300, 300, 120, 1.5)]   # (banca vinco) G em micro-ondulado


def build(C, L, A, t=0.6, visor='tampa', formato='retangular', dedo='sim'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert C >= 120 and L >= 120 and A >= 50, 'minimos: C 120, L 120, A 50 mm'
    assert visor in ('nao', 'tampa', 'tampa_frente') and formato in ('retangular', 'redondo') and dedo in ('sim', 'nao')
    st = Structure(CODE, SLUG, 'Caixa de bolo / torta com visor', 'Cake box with window (hinged lid, dust flaps)', 'Alimentos',
                   'bandeja colada (ECMA B) + tampa articulada com lingueta + abas de po nas laterais (bakery / cake box)',
                   {'C': C, 'L': L, 'A': A}, t, 'Cartao triplex 400 g (t 0,6) ou micro-ondulado E (t 1,5); alimento: cartao proprio p/ contato ou bolo sobre base/disco',
                   {'visor': visor, 'formato': formato, 'dedo': dedo},
                   ['Vincar todas as linhas azuis.'] +
                   (['Visor: colar o acetato (janela + 8 mm de sobra em volta) por DENTRO da tampa' + (' e da parede da frente' if visor == 'tampa_frente' else '') + ' antes de montar.'] if visor != 'nao' else []) +
                   ['Levantar as 4 paredes; passar cola no lado impresso das 4 abas de canto e grudar cada uma por dentro da parede esquerda/direita. Segurar 30 s cada canto.',
                    'Colocar o bolo (de preferencia sobre um disco/base de papelao com 5 mm a menos que C x L, para tirar sem estragar).',
                    'Dobrar as 2 abas de po (topo das paredes esquerda/direita) para dentro, na horizontal.',
                    'Fechar a tampa (presa na parede de tras) por cima das abas de po e encaixar a lingueta por dentro da parede da frente.',
                    'Para abrir: puxar pelo recorte de dedo da parede da frente.'] +
                   (['Bolo acima de 1,5 kg ou caixa com C >= 250 mm: use micro-ondulado E (t 1,5).'] if (C >= 250 and t < 1) else []))
    pc = Piece('caixa', 'Caixa', 'Box')
    Bx, By, Hw, g = bandeja(pc, C, L, A, t, up_paredes=(0, 0, -1), nome_base=('Fundo (por baixo)', 'Base (underside)'), g_aba=(20 if t >= 1 else None))
    yH = R(By + Hw)
    from shapely.geometry import Polygon as _P, box as _bx
    corte_ = _bx(-1e4, -1e4, 1e4, yH - 1.5)
    for pid in ('CVE', 'CVD'):          # abas de cola da parede de tras param 1,5 mm abaixo da dobradica (igual E0021)
        p_ = pc.panels[pid]
        g_ = _P(p_.pts).intersection(corte_)
        p_.pts = [(R(x), R(y)) for x, y in g_.exterior.coords[:-1]]
        (ax0, ay0), (ax1, ay1) = p_.axis
        p_.axis = [(ax0, min(ay0, R(yH - 1.5))), (ax1, min(ay1, R(yH - 1.5)))]
        for gl in pc.glue:
            if gl['panel'] == pid:
                gg = _P(gl['poly']).intersection(_bx(-1e4, -1e4, 1e4, yH - 1.5 - 2.0))
                gl['poly'] = [(R(x), R(y)) for x, y in gg.exterior.coords[:-1]]
    pc.no_art = [n for n in pc.no_art if n['motivo'] != 'cola'] + [{'poly': gl['poly'], 'motivo': 'cola', 'tipo': 'proibido'} for gl in pc.glue]
    # (banca r1 vinco/corte) tampa com a largura toda (Bx), APOIADA no topo das paredes; as paredes laterais ganham ABAS DE PO
    # que dobram para dentro por baixo da tampa (batente dos 2 lados, como a tampa encaixada) -> tampa nao afunda no bolo
    Dl = R(L + (min(t / 2, 1.0) if t >= 1 else 0.0))
    xa, xb = 0.0, Bx
    pc.add('T', 'Tampa', 'Lid', 'face', rect(0, yH, Bx, yH + Dl), 'PV', [(R(t + 1.0), yH), (R(Bx - t - 1.0), yH)], 90)
    yT = R(yH + Dl)
    fg = 1.0 if t >= 1 else FOLGA
    e = R(1.5 * t + fg)
    Tk = R(max(15.0, min(30.0, 0.3 * Hw)))
    rk = min(0.6 * Tk, Bx * 0.15)
    tk = fillet([(e, yT), (Bx - e, yT), (Bx - e - 1.0, yT + Tk), (e + 1.0, yT + Tk)], {2: rk, 3: rk})
    pc.add('LG', 'Lingueta', 'Tuck flap', 'tuck', tk, 'T', [(e, yT), (Bx - e, yT)], 90)
    pc.no_art.append({'poly': tk, 'motivo': 'aba escondida (lingueta entra na caixa)', 'tipo': 'escondido_aceita_sangria'})
    m = R(max(22.0, 0.2 * min(Bx, Dl)))          # moldura do visor
    dd = R(max(15.0, min(35.0, m - 3.0, 0.25 * C)))   # aba de po fica escondida sob a moldura (nao aparece no visor)
    sb = R(t + 2.0)                 # folga para a parede de tras (+ aba de cola)
    sf = R(2 * t + 2.5)             # folga para a lingueta (que desce por dentro da frente)
    c = R(min(8.0, 0.4 * dd))
    # (banca r2 vinco) aba de po vinca 1 espessura abaixo do topo: a tampa apoia sobre a aba e fica no nivel da dobradica
    Hl = R(Hw - t)
    for kk, x0_, x1_ in (('PE', -Hl, 0), ('PD', Bx, R(Bx + Hl))):
        pc.panels[kk].pts = rect(x0_, 0, x1_, By)
    for k, xw, sg in (('APE', -Hl, -1), ('APD', R(Bx + Hl), 1)):
        y0, y1 = sf, R(By - sb)     # frente (y=0): folga da lingueta; tras (y=By): parede de tras
        pts = [(xw, y0), (xw, y1), (R(xw + sg * dd), R(y1 - c)), (R(xw + sg * dd), R(y0 + c))]
        pts = fillet(pts, {2: 2.0, 3: 2.0})
        par = 'PE' if k == 'APE' else 'PD'
        pc.add(k, 'Aba de po (batente da tampa)', 'Dust flap (lid stop)', 'flap', pts, par, [(xw, y0), (xw, y1)], 90)
        pc.no_art.append({'poly': pts, 'motivo': 'aba de po escondida sob a tampa', 'tipo': 'escondido_aceita_sangria'})
    pc.checks.append(('aba de po escondida sob a moldura do visor', min(dd, m - 3.0), dd, 0.01))
    # visor
    if visor != 'nao':
        cxv, cyv = (xa + xb) / 2, yH + Dl / 2
        vp = circle(cxv, cyv, min(xb - xa, Dl) / 2 - m) if formato == 'redondo' else rrect(xa + m, yH + m, xb - m, yT - m, 5.0)
        pc.extra_cuts.append({'pts': vp, 'closed': True, 'nome': 'visor da tampa'})
        pc.no_art.append({'poly': vp, 'motivo': 'visor (abertura; acetato colado por dentro com 8 mm de sobra)', 'tipo': 'proibido'})
    rd = R(min(14.0, 0.08 * Bx + 4, 0.25 * Hw)) if dedo == 'sim' else 0.0
    if visor == 'tampa_frente':
        mf = R(max(18.0, 0.12 * Bx))
        ya, yb = R(-Hw + max(Tk, rd) + 12.0), R(-15.0)   # (banca vinco) acetato (8 mm) nao engancha na ponta da lingueta
        assert yb - ya >= 25, 'visor da frente: parede baixa demais (A >= %g mm)' % (25 + 23 + max(Tk, rd) - t / 2)
        vf = rrect(mf, ya, Bx - mf, yb, 5.0)
        pc.extra_cuts.append({'pts': vf, 'closed': True, 'nome': 'visor da frente'})
        pc.no_art.append({'poly': vf, 'motivo': 'visor da frente (abaixo da lingueta)', 'tipo': 'proibido'})
    if dedo == 'sim':
        p = pc.panels['PF']
        p.cover = p.pts
        p.pts = recorte_meia_lua(p.pts, Bx / 2, -Hw, rd, 2.0)
        pc.no_art.append({'poly': [(R(Bx / 2 + (rd + 0.5) * math.cos(k * math.pi / 20)), R(-Hw + (rd + 0.5) * math.sin(k * math.pi / 20))) for k in range(21)], 'motivo': 'recorte de dedo', 'tipo': 'proibido'})
    pc.box['bbox'] = (0, Bx, 0, By, -Hw, 0)
    pc.box['faces'] = ['z0', 'z1', 'x0', 'x1', 'y0', 'y1']
    pc.art[0]['nota'] = 'face de BAIXO (externa)'
    princ_tampa = visor != 'tampa'
    al = None
    if princ_tampa and visor != 'nao':     # logo centrada na faixa da moldura do lado da FRENTE (perto da lingueta), de pe para quem olha pela frente
        wl = R(0.6 * (xb - xa)); hl = R(m - 6.0)
        cx_ = (xa + xb) / 2
        al = [(R(cx_ - wl / 2), R(yT - 3 - hl)), (R(cx_ + wl / 2), R(yT - 3 - hl)), (R(cx_ + wl / 2), R(yT - 3)), (R(cx_ - wl / 2), R(yT - 3))]
    pc.art.append({'panel': 'T', 'up3d': (0, 1, 0), 'principal': princ_tampa, 'area_logo': al,
                   'nota': 'topo da tampa: texto de pe para quem olha pela frente' + ('; logo na moldura em volta do visor' if visor != 'nao' else '')})
    for a in pc.art:
        if a['panel'] == 'PF' and not princ_tampa:
            a['principal'] = True; a['nota'] = 'parede da frente (face principal da logo quando so a tampa tem visor)'
        elif a['panel'] == 'PF':
            a['nota'] = 'parede da frente: a lingueta cobre %g mm do topo so por dentro' % Tk
    pc.checks.append(('tampa = L (+ min(t/2; 1) em ondulado)', Dl, L + (min(t / 2, 1.0) if t >= 1 else 0.0), 0.01))
    pc.checks.append(('largura da tampa = base (apoia nas paredes)', Bx, C + 3 * t, 0.01))
    pc.checks.append(('lingueta = vao interno - 2 folgas', Bx - 2 * e, C - 2 * fg, 0.01))
    pc.cotas_v = [(-Hw, 0, '%g' % Hw), (0, By, '%g' % By), (By, yH, '%g' % Hw), (yH, yT, '%g' % Dl), (yT, yT + Tk, '%g' % Tk)]
    pc.cotas_h = [(-Hl - dd, -Hl, '%g' % dd), (-Hl, 0, '%g' % Hl), (0, Bx, '%g' % Bx), (Bx, Bx + Hl, '%g' % Hl), (Bx + Hl, Bx + Hl + dd, '%g' % dd)]
    pc.checks.append(('parede lateral = parede - t (aba de po sob a tampa)', Hl, A + t / 2 - t, 0.01))
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
