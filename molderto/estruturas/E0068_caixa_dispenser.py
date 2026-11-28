# -*- coding: utf-8 -*-
"""E0068 - Caixa dispenser (lenco de papel, luvas, saches, guardanapos) com abertura destacavel no topo.
Caixa DEITADA: corpo em tubo ao longo do comprimento C; a Frente do tubo e o TOPO da caixa (abertura picotada oval ou
retangular com meia-lua de polegar); as pontas fecham com abas coladas (ECMA A40, base E0017) ou tampa encaixada (ECMA A20, base E0002).
C = comprimento, L = profundidade (largura do topo), A = altura. Medidas internas. Cartao.
Uso: python E0068_caixa_dispenser.py C L A [t] [--var abertura=oval|retangular] [--var fecho=colado|encaixado]"""
import math
from shapely.geometry import Polygon, LineString
from molderto import Structure, Piece, R, rect, rrect, cli
from molderto_pecas import corpo_tubo, fecho_tampa
from E0017_caixa_abas_coladas import _fecho as fecho_colado

CODE, SLUG = 'E0068', 'caixa_dispenser'
SIZES = [(160, 80, 60), (230, 115, 85), (260, 130, 100)]
PIC_C, PIC_P, PIC_PONTA = 3.0, 1.0, 1.5      # picote: corte 3 / ponte 1 (como a E0048, aprovada); ponte 1,5 nas pontas da meia-lua


def _picote_aberto(path, nome):
    """Polilinha aberta -> tracos de corte iguais (corte ~3, ponte 1), ponte de 1,5 mm nas 2 pontas."""
    segs = list(zip(path[:-1], path[1:]))
    Ls = [math.dist(a, b) for a, b in segs]
    cum = [0.0]
    for l in Ls: cum.append(cum[-1] + l)
    tot = cum[-1]

    def at(d):
        for i in range(len(segs)):
            if d <= cum[i + 1] + 1e-9:
                a, b = segs[i]; f = (d - cum[i]) / Ls[i] if Ls[i] else 0
                return (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)
        return path[-1]

    def corte(d0, d1):
        pl = [at(d0)] + [path[i + 1] for i in range(len(segs)) if d0 < cum[i + 1] < d1 - 1e-9] + [at(d1)]
        return {'pts': [(R(x), R(y)) for x, y in pl], 'closed': False, 'nome': nome}
    disp = tot - 2 * PIC_PONTA
    n = max(1, int(round((disp + PIC_P) / (PIC_C + PIC_P))))
    cc = (disp - (n - 1) * PIC_P) / n
    out, d = [], PIC_PONTA
    for k in range(n):
        out.append(corte(d, d + cc)); d += cc + PIC_P
    return out, R(cc)


def _contorno_abertura(tipo, cx, cy, wx, ly):
    """Contorno fechado da abertura (wx = largura no sentido L, ly = comprimento no sentido C), sentido anti-horario."""
    if tipo == 'oval':
        # (banca corte r1) superelipse expoente 2,5: pontas sem raio apertado (elipse dava raio de ponta 4 a 7 mm; o rasgo escapava)
        n, e = 200, 2.5
        sg = lambda v: math.copysign(abs(v) ** (2.0 / e), v)
        return [(cx + wx / 2 * sg(math.cos(2 * math.pi * k / n)), cy + ly / 2 * sg(math.sin(2 * math.pi * k / n))) for k in range(n)]
    r = min(10.0, wx / 3)
    return [(x, y) for x, y in rrect(cx - wx / 2, cy - ly / 2, cx + wx / 2, cy + ly / 2, r)]


def build(C, L, A, t=0.4, abertura='oval', fecho='colado', local='topo'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert abertura in ('oval', 'retangular') and fecho in ('colado', 'encaixado') and local in ('topo', 'frente')
    assert 100 <= C <= 320 and 60 <= L <= 160 and 40 <= A <= 160, 'C de 100 a 320; L de 60 a 160; A de 40 a 160 mm'
    assert C >= L, 'caixa deitada: C (comprimento) >= L (profundidade)'
    colado = fecho == 'colado'
    Hh = R(C + 5 * t) if colado else R(C + 3 * t)
    # abertura (no topo = Frente do tubo); oval ~ caixa de lenco, retangular ~ luvas/saches
    W_ab = L if local == 'topo' else A               # largura do painel que recebe a abertura (Topo = L; Lateral da frente = A)
    if abertura == 'oval':
        ly = R(min(170.0, 0.62 * C)); wx = R(max(24.0, min(48.0, 0.36 * W_ab)))
    else:
        ly = R(min(180.0, 0.60 * C)); wx = R(max(25.0, min(70.0, 0.48 * W_ab)))
    if local == 'frente':
        ly = R(min(ly, 150.0, 0.55 * C))
    rp = R(min(9.0, wx / 3.2))                      # meia-lua de polegar
    st = Structure(CODE, SLUG, 'Caixa dispenser com abertura destacável (lenço, luvas, sachês)',
                   'Dispenser box with tear-off opening (tissue, gloves, sachets)', 'Tampa encaixada',
                   ('ECMA A40 (abas coladas, base E0017)' if colado else 'ECMA A20 (tampa encaixada reta, base E0002)') +
                   ' deitada + abertura destacavel em picote no topo (dispenser)',
                   {'C': C, 'L': L, 'A': A, 'abertura_mm': [ly, wx],
                    'posicao_uso': 'DEITADA sobre o Fundo: no referencial 3D da montagem (faca em z = 0) o eixo -Z e para cima; a Frente do tubo e o Topo; LE = Lateral da frente',
                    'para_cima_3d': [0, 0, -1]}, t,
                   'Cartao duplex/triplex 300 a 350 g (lenco/guardanapo: duplex comum; alimento seco em sache: duplex proprio para alimentos)',
                   {'abertura': abertura, 'fecho': fecho, 'local': local},
                   ['Fibra do cartao na horizontal da faca, PERPENDICULAR aos vincos do corpo (contorna o tubo; atravessa C). Vincar todas as linhas azuis. NAO dobrar nem forcar o picote da abertura.',
                    'Opcional (lenco): colar por dentro do painel da abertura um filme plastico com fenda central, 10 mm maior que a abertura em volta, antes de fechar o corpo.',
                    'Passar cola na aba de cola e fechar o corpo: a aba gruda por dentro da Lateral de tras.',
                    ('Ponta 1: dobrar as 2 abas de po, depois a aba interna (do Fundo); passar cola na area verde e baixar a aba externa (do Topo) por cima. Segurar 30 s.'
                     if colado else 'Ponta 1: dobrar as 2 abas de po para dentro, depois a tampa (presa no Fundo) e encaixar a lingueta por dentro do Topo.'),
                    'Encher pela outra ponta (lencos dobrados intercalados / luvas / saches em pe) e fechar do mesmo jeito.',
                    ('Caixa deitada; a abertura fica no TOPO. ' if local == 'topo' else 'Caixa deitada; a abertura fica na LATERAL DA FRENTE (saches/envelopes tirados pela frente, a caixa pode ficar empilhada na prateleira; no transporte, mandar dentro de caixa de papelao ondulado, porque o picote enfraquece a parede da frente). ') + 'Uso: apertar a meia-lua com o polegar e puxar a peca da abertura pelo picote; ela sai inteira e o produto e puxado um a um.'])
    pc = Piece('caixa', 'Caixa', 'Box')
    if colado:
        lv = {'V': t, 'F': 0.0, 'LE': 2 * t, 'LD': 2 * t}
        tv = {'V': R(Hh - t), 'F': Hh, 'LE': R(Hh - 2 * t), 'LD': R(Hh - 2 * t)}
    else:
        lv = {'V': 0.0, 'F': 0.0, 'LE': t, 'LD': t}
        tv = {'V': Hh, 'F': Hh, 'LE': R(Hh - t), 'LD': R(Hh - t)}
    nomes = {'V': ('Fundo', 'Bottom'), 'LE': ('Lateral da frente', 'Front side'), 'F': ('Topo (abertura)', 'Top (opening)'), 'LD': ('Lateral de tras', 'Back side')}
    if local == 'frente':
        nomes.update({'LE': ('Lateral da frente (abertura)', 'Front side (opening)'), 'F': ('Topo', 'Top')})
    xs, Wc, Wl, G = corpo_tubo(pc, L, A, t, lv, tv, nomes=nomes)
    pc.glue[0]['nota'] = 'cola no lado impresso da aba (sem tinta, verniz ou laminacao); gruda por dentro da Lateral de tras'
    UP = (0.0, 0.0, -1.0)
    if colado:
        f = fecho_colado(pc, xs, Wc, Wl, t, Hh, +1, '1', UP)
        fecho_colado(pc, xs, Wc, Wl, t, 0.0, -1, '2', UP)
        Dl = f['Lo']; ext = Dl
        ends = ('AE1', 'AE2')
    else:
        f = fecho_tampa(pc, xs, Wc, Wl, L, A, t, 'V', Hh, +1, '1', True, ('Ponta direita (tampa)', 'Right end (lid)'), UP)
        fecho_tampa(pc, xs, Wc, Wl, L, A, t, 'V', 0.0, -1, '2', True, ('Ponta esquerda (tampa)', 'Left end (lid)'), UP)
        assert 2 * f['Tk'] + 4 <= Hh, 'comprimento pequeno demais para as duas linguetas'
        Dl = f['Dl']; ext = f['Dl'] + f['Tk']
        ends = ('T1', 'T2')
    if colado:
        pc.panels['AE1'].pt, pc.panels['AE1'].en = 'Ponta direita (aba externa)', 'Right end (outer flap)'
        pc.panels['AE2'].pt, pc.panels['AE2'].en = 'Ponta esquerda (aba externa)', 'Left end (outer flap)'
    # ---------------- abertura destacavel no Topo (painel F: x de xs[2] a xs[3] = profundidade, y de 0 a Hh = comprimento)
    # (banca vinco/corte r1) meia-lua longe da ponta: >= 15 mm (colado) ou lingueta + 8 mm (encaixado) do vinco da ponta -> encurta a abertura
    d_pt = 15.0 if colado else R(max(15.0, f['Tk'] + 8.0))
    ly = R(min(ly, Hh - 2 * (d_pt + rp)))
    assert ly >= 50, 'comprimento C pequeno demais para a abertura (minimo 50 mm de abertura)'
    pa, pb = (xs[2], xs[3]) if local == 'topo' else (xs[1], xs[2])
    cx = R((pa + pb) / 2); cy = R(Hh / 2)
    m_lat = (pb - pa - wx) / 2; m_pt = (Hh - ly) / 2
    m_min = 20.0 if (local == 'frente' and A >= 100) else 12.0   # (banca vinco r2) Lateral da frente carrega o empilhamento: faixas >= 20 mm com A >= 100
    assert m_lat >= m_min and m_pt >= 20, 'abertura nao cabe no painel (margens %.0f / %.0f mm; minimo %g / 20)' % (m_lat, m_pt, m_min)
    st.params['abertura_mm'] = [ly, wx]
    loop = _contorno_abertura(abertura, cx, cy, wx, ly)
    # meia-lua na ponta do lado da Ponta direita: centro descido s mm para o arco ficar uma MEIA-lua (~180 graus)
    Lr = LineString(loop + [loop[0]])
    from shapely.ops import linemerge

    def _corta(sd):
        tp = (cx, cy + ly / 2 - sd)
        cir = Polygon([(tp[0] + rp * math.cos(2 * math.pi * k / 96), tp[1] + rp * math.sin(2 * math.pi * k / 96)) for k in range(96)])
        dif = Lr.difference(cir)
        parts = list(getattr(dif, 'geoms', [dif]))
        m = linemerge(parts) if len(parts) > 1 else parts[0]
        m = max(getattr(m, 'geoms', [m]), key=lambda g: g.length)
        return tp, cir, m
    sd = 2.5                       # (banca corte r1/r2) retangular: centro 2,5 mm para dentro -> arco ~148 graus, o rasgo vira ~74 (nao 90) para entrar no picote
    if abertura == 'oval':
        lo_, hi_ = 0.0, rp
        for _ in range(30):            # pontas do picote na altura do centro do circulo
            sd = (lo_ + hi_) / 2
            tp, cir, m = _corta(sd)
            if m.coords[0][1] > tp[1]: hi_ = sd
            else: lo_ = sd
    tip, circ, resto = _corta(sd)
    path = [(R(x), R(y)) for x, y in resto.coords]
    cuts, cc = _picote_aberto(path, 'picote da abertura')
    pc.extra_cuts += cuts
    e0, e1 = path[0], path[-1]
    a0 = math.atan2(e0[1] - tip[1], e0[0] - tip[0]); a1 = math.atan2(e1[1] - tip[1], e1[0] - tip[0])
    # meia-lua: arco PARA FORA da abertura (lado da Ponta direita), entre as 2 pontas do picote
    if a0 < 0: a0 += 2 * math.pi
    if a1 < 0: a1 += 2 * math.pi
    lo, hi = sorted((a0, a1))
    if not (lo < math.pi / 2 < hi): lo, hi = hi, lo + 2 * math.pi
    nA = 24
    arc = [(R(tip[0] + rp * math.cos(lo + (hi - lo) * k / nA)), R(tip[1] + rp * math.sin(lo + (hi - lo) * k / nA))) for k in range(nA + 1)]
    assert max(y for x, y in arc) > tip[1] + rp * 0.9, 'meia-lua para o lado errado'
    pc.extra_cuts.append({'pts': arc, 'closed': False, 'nome': 'meia-lua de polegar (comeco do rasgo)'})
    st.params['meia_lua_graus'] = R(math.degrees(hi - lo))
    loop_r = [(R(x), R(y)) for x, y in loop]
    # ---------------- arte
    pc.no_art.append({'poly': [(R(x), R(y)) for x, y in Polygon(loop_r).buffer(2.5).exterior.coords[:-1]],
                      'motivo': 'abertura destacavel (picote): a peca sai no uso; so cor/fundo, texto e logo fora', 'tipo': 'evitar_texto'})
    pc.no_art.append({'poly': [(R(x), R(y)) for x, y in circ.buffer(3.0).exterior.coords[:-1]], 'motivo': 'meia-lua de polegar', 'tipo': 'evitar_texto'})
    pc.art = [a for a in pc.art if a['panel'] not in ends]
    FW = (-1.0, 0.0, 0.0)          # no Topo: da Lateral da frente para a de tras (texto de pe para quem olha a caixa pela frente)
    if local == 'topo':
        pc.art.append({'panel': 'F', 'up3d': FW, 'nota': 'TOPO com a abertura: texto/logo nas faixas dos lados da abertura (a peca do meio sai no uso)'})
        pc.art.append({'panel': 'LE', 'up3d': UP, 'principal': True, 'nota': 'Lateral da frente (comprida, em pe): face principal da logo'})
    else:
        pc.art.append({'panel': 'F', 'up3d': FW, 'principal': True, 'nota': 'TOPO (inteiro): face principal da logo (a abertura fica na Lateral da frente)'})
        pc.art.append({'panel': 'LE', 'up3d': UP, 'nota': 'Lateral da frente com a abertura: texto nas faixas em volta (a peca do meio sai no uso)'})
    pc.art.append({'panel': 'LD', 'up3d': UP, 'nota': 'Lateral de tras (comprida, em pe)'})
    pc.art.append({'panel': 'V', 'up3d': (1.0, 0.0, 0.0), 'nota': 'Fundo (fica embaixo): codigo de barras, lote, informacoes; lido tombando a caixa para tras'})
    for k in ends:
        pc.art.append({'panel': k, 'up3d': UP, 'nota': 'ponta da caixa deitada: texto de pe'})
    pc.box = {'bbox': (0, Wc, 0, Hh, -Wl, 0), 'faces': ['x0', 'x1', 'y0', 'y1', 'z0', 'z1']}
    # ---------------- checagens
    pc.checks.append(('comprimento vinco a vinco do Topo = C + %dt' % (5 if colado else 3), Hh, C + (5 if colado else 3) * t, 0.01))
    pc.checks.append(('largura do Topo vinco a vinco = L + t', Wc, L + t, 0.01))
    pc.checks.append(('Lateral vinco a vinco = A + t', Wl, A + t, 0.01))
    pc.checks.append(('ponte do picote 1 mm / traco ~3 mm (entre 2,5 e 3,5)', min(3.5, max(2.5, cc)), cc, 0.01))
    pc.checks.append(('abertura afastada >= 12 mm dos vincos laterais do painel', R(min(12.0, m_lat)), 12.0, 0.01))
    top_ml = max(y for x, y in arc)
    pc.checks.append(('meia-lua a >= %g mm do vinco/borda da ponta' % d_pt, R(min(d_pt, Hh - top_ml)), d_pt, 0.01))
    st.params['picote_mm'] = {'corte': cc, 'ponte': PIC_P, 'ponte_pontas': PIC_PONTA}
    pc.cotas_h = [(-G, 0, '%g' % G), (0, xs[1], '%g' % Wc), (xs[1], xs[2], '%g' % Wl), (xs[2], xs[3], '%g' % Wc), (xs[3], xs[4], '%g' % (xs[4] - xs[3]))]
    if colado:
        pc.cotas_v = [(-Dl, 0, '%g' % Dl), (0, Hh, '%g' % Hh), (Hh, Hh + Dl, '%g' % Dl)]
    else:
        pc.cotas_v = [(-f['Dl'] - f['Tk'], -f['Dl'], '%g' % f['Tk']), (-f['Dl'], 0, '%g' % f['Dl']), (0, Hh, '%g' % Hh), (Hh, Hh + f['Dl'], '%g' % f['Dl']), (Hh + f['Dl'], Hh + f['Dl'] + f['Tk'], '%g' % f['Tk'])]
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
