# -*- coding: utf-8 -*-
"""E0104 - Caixa organizadora com alcas e tampa (banker box, papelao ondulado, SEM COLA).
CORPO: bandeja sem cola FEFCO 0422 alta (molderto_ondulado.caixa_parede_dupla, sem tampa) com as 2 cabeceiras (lados curtos)
de PAREDE DUPLA rolada (vinco duplo no topo), orelhas da Frente/Verso presas entre as camadas e linguetas nas fendas do fundo;
ALCA vazada nas 2 cabeceiras atravessando as 2 camadas (camada interna 1 mm maior) e as orelhas (entalhe).
TAMPA: peca separada, bandeja rasa sem cola da mesma construcao (cabeceiras duplas), vestindo o corpo por fora.
Faixas e orelhas com a forma de alivio da E0102 (_strip_alivio; sem V de 45 graus na ponta do vinco), fendas +1 mm.
C x L x A = medida interna do CORPO (C = comprimento da frente, L = largura da cabeceira, A = altura). Onda B (3 mm).
Uso: python E0104_caixa_organizadora_alcas.py C L A [t] [--var alca=oval|nao] [--var tampa=auto|mm]"""
import math
from shapely.geometry import Polygon
from molderto import Structure, Piece, R, rect, rrect, fillet, cli
import molderto_ondulado as MO
from molderto_ondulado import caixa_parede_dupla
from E0102_caixa_arquivo_morto import _strip_alivio, _tira, _confere_furo

CODE, SLUG = 'E0104', 'caixa_organizadora_alcas'
SIZES = [(300, 220, 180), (390, 300, 260), (460, 330, 250)]


def _oval(cx, cy, comp, alt, ao_longo_y):
    """alca: oval (estadio) comp x alt; ao_longo_y=True -> eixo longo em y na faca."""
    r = alt / 2.0; h = comp / 2.0 - r
    m = max(24, int(math.ceil(math.pi / math.acos(1 - 0.015 / r)) // 2)); m += m % 2
    pts = [(h + r * math.cos(-math.pi / 2 + math.pi * k / m), r * math.sin(-math.pi / 2 + math.pi * k / m)) for k in range(m + 1)]
    pts += [(-h + r * math.cos(math.pi / 2 + math.pi * k / m), r * math.sin(math.pi / 2 + math.pi * k / m)) for k in range(m + 1)]
    if ao_longo_y: pts = [(y, x) for x, y in pts]
    return [(R(cx + x), R(cy + y)) for x, y in pts]


def _ajustes(pc, i, t, nomes_lat):
    """Orelhas com alivio (E0102: refugo de 8 mm junto ao fundo) + fendas +1 mm para dentro do fundo + nomes."""
    Bx, By, Hi = i['Bx'], i['By'], i['Hi']
    H = i['H']; c = 1.5
    for k, nm, en in nomes_lat:
        pc.panels[k].pt = nm; pc.panels[k].en = en
    _tira(pc, [k for k in ('OFE', 'OFD', 'OVE', 'OVD')])
    He = R(Hi - 1.5); v0 = 8.0
    Ew = R(min(By / 2 - 2.0, max(20.0, 0.9 * H)))
    ch = R(min(6.0, 0.25 * Ew)); cht = R(min(8.0, 0.3 * (He - v0)))
    xl, xr = R(t), R(Bx - t)
    for wall, y_base, ys in (('PF', 0.0, -1), ('PV', By, 1)):
        for lado, xh, sg in (('E', xl, -1), ('D', xr, 1)):
            loc = fillet([(0, v0 - c), (c, v0), (Ew - ch, v0), (Ew, v0 + ch), (Ew, He - cht), (Ew - cht, He), (c, He), (0, He + c)], {3: 1.0, 4: 2.0, 5: 2.0})
            pts = [(R(xh + sg * u), R(y_base + ys * v)) for u, v in loc]
            pid = 'O' + wall[1] + lado
            pc.add(pid, 'Orelha', 'Corner flap', 'dust', pts, wall, [(xh, R(y_base + ys * (v0 + c))), (xh, R(y_base + ys * (He - c)))], 90)
            pc.no_art.append({'poly': pts, 'motivo': 'orelha escondida entre as camadas da cabeceira', 'tipo': 'escondido_aceita_sangria'})
    for cu in pc.extra_cuts:
        if cu['nome'] != 'fenda de travamento': continue
        x0, y0, x1, y1 = Polygon(cu['pts']).bounds
        if x0 < 0: x1 += 1.0
        elif x1 > Bx: x0 -= 1.0
        old = cu['pts']
        cu['pts'] = rrect(R(x0), R(y0), R(x1), R(y1), 1.0)
        for d in pc.no_art:
            if d['poly'] is old: d['poly'] = cu['pts']
    return Ew


def build(C, L, A, t=3.0, alca='oval', tampa='auto'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert alca in ('oval', 'nao'), 'alca = oval ou nao'
    assert 2.5 <= t <= 4.0, 'caixa organizadora: papelao onda B (3 mm) ou C (4 mm)'
    assert 250 <= C <= 500 and 180 <= L <= 380 and 150 <= A <= 330, 'caixa organizadora: C 250-500, L 180-380, A 150-330 mm'
    assert C >= L, 'C (frente) >= L (cabeceira)'
    At = R(max(40.0, min(60.0, 0.2 * A))) if tampa == 'auto' else R(float(tampa))
    assert 35 <= At <= 0.4 * A, 'altura da tampa entre 35 mm e 40% de A'
    st = Structure(CODE, SLUG, 'Caixa organizadora com alças e tampa (sem cola)', 'Storage box with handles and lid (banker box, glueless)',
                   'Papelão ondulado', 'FEFCO 0422 alta (corpo) + tampa FEFCO 0422 rasa: cabeceiras de parede dupla rolada, alca vazada, sem cola',
                   {'C': C, 'L': L, 'A': A, 'altura_tampa': At}, t, 'Papelao ondulado onda B (3 mm) kraft ou branco; peso alto: onda C (4 mm)',
                   {'alca': alca, 'tampa': tampa},
                   ['Vincar todas as linhas azuis; os vincos duplos (faixa entre 2 vincos no topo das cabeceiras) pedem regua dupla. Onda do papelao na VERTICAL da Frente e do Verso (paralela aos vincos de rolar das cabeceiras: dobram limpo e as paredes simples empilham melhor; as cabeceiras ja tem 2 camadas). Seta da onda na faca.',
                    'CORPO: levantar a Frente e o Verso; dobrar as 4 orelhas para dentro (encostam nas cabeceiras).',
                    'Levantar cada cabeceira e ROLAR a camada interna por cima das orelhas, encaixando as linguetas nas fendas do fundo (as alcas ficam alinhadas).',
                    'TAMPA: montar do mesmo jeito (cabeceiras roladas por cima das orelhas, linguetas nas fendas).',
                    'Guardar os objetos e vestir a tampa por fora; carregar pelas alcas (mao por dentro das 2 camadas).'])
    folga = 1.0
    nomes_c = (('PE', 'Cabeceira direita', 'Right end'), ('PD', 'Cabeceira esquerda', 'Left end'),
               ('PEI', 'Cabeceira direita interna', 'Inner right end'), ('PDI', 'Cabeceira esquerda interna', 'Inner left end'),
               ('SE', 'Topo da cabeceira direita', 'Right end top edge'), ('SD', 'Topo da cabeceira esquerda', 'Left end top edge'))
    # ------------------------------------------------ CORPO
    pc = Piece('corpo', 'Corpo', 'Body')
    _orig = MO._strip
    MO._strip = _strip_alivio
    try:
        i = caixa_parede_dupla(pc, C, L, A, t, rolar=('E', 'D'), tampa=False, folga=folga)
    finally:
        MO._strip = _orig
    Bx, By, H, Hi, wE = i['Bx'], i['By'], i['H'], i['Hi'], i['wE']
    _ajustes(pc, i, t, nomes_c)
    # ------------------------------------------------ TAMPA (veste o corpo por fora)
    fl = R(round(max(2.0, 1.3 * t) * 2) / 2)          # folga total da tampa sobre o corpo (regra da E0018: ~4 mm na onda B, bojo das quinas)
    # vao livre da caixa_parede_dupla = parametro + t + 2 folgas (camada externa + orelha + interna); corpo por fora = vinco + t
    Cl = R(Bx + t + fl - t - 2 * folga); Ll = R(By + t + fl - t - 2 * folga)
    tp = Piece('tampa', 'Tampa', 'Lid')
    MO._strip = _strip_alivio
    try:
        it = caixa_parede_dupla(tp, Cl, Ll, At, t, rolar=('E', 'D'), tampa=False, folga=folga)
    finally:
        MO._strip = _orig
    # na tampa a face externa do fundo e o TOPO visto de cima: esquerda/direita NAO trocam
    nomes_t = (('B', 'Tampa (topo)', 'Lid top'), ('PF', 'Saia da tampa (frente)', 'Lid skirt (front)'), ('PV', 'Saia da tampa (verso)', 'Lid skirt (back)'),
               ('PE', 'Saia esquerda (dupla)', 'Lid left skirt'), ('PD', 'Saia direita (dupla)', 'Lid right skirt'),
               ('PEI', 'Saia esquerda interna', 'Inner left skirt'), ('PDI', 'Saia direita interna', 'Inner right skirt'),
               ('SE', 'Topo da saia esquerda', 'Left skirt edge'), ('SD', 'Topo da saia direita', 'Right skirt edge'))
    _ajustes(tp, it, t, nomes_t)
    Ht = it['H']
    tp.checks += [('vao livre da tampa no comprimento (entre as saias internas) = corpo por fora (Bx + t) + folga %g' % fl, R(Cl + t + 2 * folga), R(Bx + t + fl), 0.01),
                  ('vao livre da tampa na largura (entre as saias frente/verso) = corpo por fora (By + t) + folga %g' % fl, R(Ll + t + 2 * folga), R(By + t + fl), 0.01)]
    st.params['folga_tampa_mm'] = fl
    # ------------------------------------------------ ALCAS (cabeceiras do corpo, 2 camadas + entalhe nas orelhas)
    comp, alt = R(min(90.0, By - 2 * 50.0)), 30.0
    zc = None
    if alca == 'oval':
        assert comp >= 80.0, 'cabeceira estreita demais para a alca (use alca=nao)'
        zc = R(H - At - 25.0 - alt / 2)                   # (banca vinco r1) topo da alca 25 mm abaixo da borda da saia: os dedos nao levantam a tampa
        assert zc - alt / 2 >= 50.0, 'caixa baixa demais para a alca abaixo da tampa (use alca=nao)'
        yc = R(By / 2)
        for lado, xb, sg in (('E', 0.0, -1), ('D', Bx, 1)):
            xo = xb + sg * H
            for xx, a_, b_, nm in ((xb + sg * zc, comp, alt, 'furo de dedo'), (xo + sg * (wE + H - zc), comp + 4.0, alt + 4.0, 'furo de dedo (camada interna)')):
                fp = _oval(R(xx), yc, a_, b_, True)
                pc.extra_cuts.append({'pts': fp, 'closed': True, 'nome': nm})
                pc.no_art.append({'poly': fp, 'motivo': 'alca vazada da cabeceira (abertura)', 'tipo': 'proibido', 'sangria_entra': True})
        xl, xr = R(t), R(Bx - t)
        for wall, y_base, ys in (('F', 0.0, -1), ('V', By, 1)):
            for lado, sg in (('E', -1), ('D', 1)):
                p = pc.panels['O' + wall + lado]
                xh = xl if lado == 'E' else xr
                g = Polygon(_oval(R(xh + sg * (By / 2)), R(y_base + ys * zc), comp + 4.0, alt + 4.0, False))
                old = p.pts
                ng = Polygon(old).difference(g)
                assert ng.geom_type == 'Polygon', 'entalhe da alca partiu a orelha'
                # (banca corte r1) quinas do entalhe com a borda livre arredondadas R2 (so na zona do entalhe)
                from shapely.geometry import box as _bx
                gx0, gy0, gx1, gy1 = g.bounds
                zone = _bx(gx0 - 6, gy0 - 6, gx1 + 6, gy1 + 6)
                rd_ = ng.buffer(-2.0, join_style=1).buffer(2.0, join_style=1)
                ng = ng.difference(zone).union(rd_.intersection(zone)).buffer(0)
                if ng.geom_type != 'Polygon': ng = max(ng.geoms, key=lambda q: q.area)
                p.pts = [(R(x), R(y)) for x, y in list(ng.simplify(0.01).exterior.coords)[:-1]]
                for dd in pc.no_art:
                    if dd['poly'] is old or [(R(a), R(b)) for a, b in dd['poly']] == old: dd['poly'] = p.pts
        for k in ('PE', 'PD'):
            pc.panels[k].cover = list(pc.panels[k].pts)
        pc.checks.append(_confere_furo(pc, zc, By, 'oval', Bx, H, t))
        pc.checks.append(('alca abaixo da saia da tampa (folga >= 25 mm)', bool(H - (zc + alt / 2) - At >= 25.0 - 0.01), True, 0))
        st.params['alca_mm'] = '%.0f x %.0f (camada interna %.0f x %.0f), centro a %.0f mm do fundo' % (comp, alt, comp + 4, alt + 4, zc)
    # ------------------------------------------------ ARTE
    vis = R(H - At - t)                                  # faixa visivel das paredes do corpo com a tampa
    for a_ in pc.art:
        k = a_['panel']
        if k == 'PF':
            a_['principal'] = True
            a_['nota'] = 'FRENTE do corpo (face principal da logo); a faixa de cima fica coberta pela saia da tampa'
        if k in ('PF', 'PV', 'PE', 'PD'):
            if k == 'PF': cob = rect(t, -H, Bx - t, -vis); vv = rect(t, -vis, Bx - t, 0)
            elif k == 'PV': cob = rect(t, By + vis, Bx - t, By + H); vv = rect(t, By, Bx - t, By + vis)
            elif k == 'PE': cob = rect(-H, 0, -vis, By); vv = rect(-vis, 0, 0, By)
            else: cob = rect(Bx + vis, 0, Bx + H, By); vv = rect(Bx, 0, Bx + vis, By)
            pc.no_art.append({'poly': cob, 'motivo': 'coberta pela saia da tampa (so cor)', 'tipo': 'evitar_texto'})
            a_['visivel'] = vv
        if k in ('PE', 'PD'):
            a_['nota'] = 'CABECEIRA (lado da alca): campo de etiqueta abaixo da alca; texto de pe com a caixa em pe'
            z_hi = R((zc - alt / 2 - 10.0) if zc is not None else vis - 10.0); z_lo = 15.0
            a_['area_etiqueta'] = rect(-z_hi, 20.0, -z_lo, By - 20.0) if k == 'PE' else rect(Bx + z_lo, 20.0, Bx + z_hi, By - 20.0)
            st.params['etiqueta_cabeceira_mm'] = '%.0f x %.0f, de 15 mm acima do pe ate %.0f mm' % (By - 40, z_hi - z_lo, z_hi)
    for a_ in tp.art:
        k = a_['panel']
        if k == 'B':
            a_['principal'] = False; a_['up3d'] = (0, 1, 0)
            a_['nota'] = 'TOPO da tampa (visto de cima; o lado da frente da tampa = borda y 0 da faca)'
        elif k in ('PF', 'PV', 'PE', 'PD', 'PEI', 'PDI'):
            a_['up3d'] = (0, 0, 1)                        # tampa usada de boca para baixo: o "alto" da saia e o topo da tampa
            a_['principal'] = False
            if k in ('PEI', 'PDI'): a_['nota'] = 'face interna da saia (aparece com a tampa virada)'
            else: a_['nota'] = 'saia da tampa (faixa de %g mm): texto curto de pe' % At
    # (banca arte r1) faixa das linguetas das camadas internas: escondida (aceita sangria), fora da area segura
    for p_, ii in ((pc, i), (tp, it)):
        Bx_, By_, H_, wE_, Hi_ = ii['Bx'], ii['By'], ii['H'], ii['wE'], ii['Hi']
        for xb_, sg in ((0.0, -1), (Bx_, 1)):
            xe_ = xb_ + sg * (H_ + wE_ + Hi_)
            fx = rect(min(xe_ - sg * 7.5, xe_ + sg * 6.0), 0, max(xe_ - sg * 7.5, xe_ + sg * 6.0), By_)
            p_.no_art.append({'poly': fx, 'motivo': 'linguetas da camada interna (entram nas fendas do fundo): so cor, fora da area segura', 'tipo': 'evitar_texto'})
    # (banca arte r1) topo da tampa: area de logo secundaria (sem a faixa das fendas, 16 mm de cada cabeceira)
    Bxt, Byt = it['Bx'], it['By']
    for a_ in tp.art:
        if a_['panel'] == 'B':
            a_['area_logo'] = rect(16.0 + 3.0, 6.0, Bxt - 16.0 - 3.0, Byt - 6.0)
    st.params['posicao_uso'] = ('corpo: peca dobrada (fundo em z 0, paredes ate z -H) girada 180 graus em torno do eixo Y (nao em X: Frente continua Frente); '
                                'tampa: sem giro, topo em z = A + t sobre o corpo, centrada, saia PF sobre a Frente do corpo e saia PE sobre a cabeceira ESQUERDA (PD) do corpo')
    st.params['aviso'] = 'Onda B (3 mm) aguenta ~12 kg pelas alcas; mais peso: onda C (4 mm) ou BC. Empilhar no maximo 4 caixas cheias.'
    st.pieces += [pc, tp]
    tot = []
    for p_ in st.pieces:
        b_ = p_.bounds(); tot.append((b_[2] - b_[0], b_[3] - b_[1]))
    st.params['faca_corpo_mm'] = '%.0f x %.0f' % tot[0]
    st.params['faca_tampa_mm'] = '%.0f x %.0f' % tot[1]
    if max(tot[0]) > 1550:
        st.params.setdefault('avisos', []).append('Faca do corpo de %.0f x %.0f mm: passa de 1550 mm; precisa de mesa/maquina de corte grande (acima de 1600 mm).' % tot[0])
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
