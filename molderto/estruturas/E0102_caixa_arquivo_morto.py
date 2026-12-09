# -*- coding: utf-8 -*-
"""E0102 - Caixa arquivo morto (papelao ondulado, sem cola, tampa articulada com lingueta).
Construcao da FEFCO 0427 (molderto_ondulado.caixa_parede_dupla) em pe e alta: laterais (lombadas) e frente de parede dupla
rolada com linguetas nas fendas do fundo, orelhas presas entre as camadas, tampa presa no Verso com abas laterais e lingueta.
Diferencas do mailer: aba lateral da tampa e lingueta CURTAS (caixa alta: Fd <= 45, Hf <= 55), furo de dedo nas 2 lombadas
atravessando as 2 camadas (camada interna 1 mm maior) e as orelhas (entalhe na borda livre), campo de etiqueta na lombada.
C x L x A = medida interna (C = comprimento da frente, L = largura da lombada, A = altura). Papelao onda B (3 mm).
Uso: python E0102_caixa_arquivo_morto.py C L A [t] [--var furo=redondo|oval|nao] [--var dedo=sim|nao]"""
import math
from shapely.geometry import Polygon
from molderto import Structure, Piece, R, rect, rrect, fillet, cli
import molderto_ondulado as MO
from molderto_ondulado import caixa_parede_dupla, _swap

CODE, SLUG = 'E0102', 'caixa_arquivo_morto'
SIZES = [(310, 120, 230), (350, 135, 245), (390, 170, 290)]


def _furo(cx, cy, tipo, r, deitado=False, n=48):
    """furo de dedo: redondo (raio r) ou oval 2r x (2r + 30). Na faca o oval tem o eixo longo em x;
    deitado=True gira para o eixo longo em y (na lombada da faca, y = largura L da lombada: pega DEITADA na caixa em pe)."""
    if tipo == 'redondo':
        n = max(n, int(math.ceil(math.pi / math.acos(1 - 0.015 / r)))); n += (-n) % 4
        return [(R(cx + r * math.cos(2 * math.pi * k / n)), R(cy + r * math.sin(2 * math.pi * k / n))) for k in range(n)]
    h = 15.0
    m = max(24, int(math.ceil(math.pi / math.acos(1 - 0.015 / r)) // 2)); m += m % 2
    pts = [(h + r * math.cos(-math.pi / 2 + math.pi * k / m), r * math.sin(-math.pi / 2 + math.pi * k / m)) for k in range(m + 1)]
    pts += [(-h + r * math.cos(math.pi / 2 + math.pi * k / m), r * math.sin(math.pi / 2 + math.pi * k / m)) for k in range(m + 1)]
    if deitado: pts = [(y, x) for x, y in pts]
    return [(R(cx + x), R(cy + y)) for x, y in pts]


def _strip_alivio(x0, x1, y0, sg, w, c):
    """Faixa (entre 2 vincos) com a forma do lado 'E' da biblioteca nos 2 lados: a borda do vinco de origem passa c mm alem
    das pontas do vinco (corte de alivio sobre a linha) e o chanfro entra para DENTRO da faixa (sem V de 45 graus na ponta do vinco)."""
    s = 1 if x1 > x0 else -1
    return [(x0 - s * c, y0), (x1 + s * c, y0), (x1, y0 + sg * c), (x1, y0 + sg * w), (x0, y0 + sg * w), (x0, y0 + sg * c)]


def _tira(pc, ids):
    for k in ids:
        p = pc.panels.pop(k)
        key = [(R(a), R(b)) for a, b in p.pts]
        pc.no_art = [dd for dd in pc.no_art if [(R(a), R(b)) for a, b in dd['poly']] != key]
    pc.so_cor = [k for k in pc.so_cor if k not in ids]


class PieceE(Piece):
    pass


def build(C, L, A, t=3.0, furo='redondo', dedo='sim'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert furo in ('redondo', 'oval', 'nao'), 'furo = redondo, oval ou nao'
    assert dedo in ('sim', 'nao'), 'dedo = sim ou nao'
    assert 1.5 <= t <= 4.0, 'espessura do papelao entre 1,5 (onda E) e 4 mm (onda C)'
    assert 200 <= C <= 450 and 90 <= L <= 200 and 150 <= A <= 330, 'arquivo morto: C 200-450, L 90-200, A 150-330 mm'
    assert C >= 1.5 * L and A >= L, 'proporcao de arquivo: C >= 1,5 L e A >= L'
    st = Structure(CODE, SLUG, 'Caixa arquivo morto (tampa articulada, sem cola)', 'Archive / file storage box (hinged lid, glueless)',
                   'Papelão ondulado', 'FEFCO 0427 em pe (arquivo morto: paredes duplas roladas, tampa com lingueta)',
                   {'C': C, 'L': L, 'A': A}, t, 'Papelao ondulado onda B (3 mm) kraft ou branco' if t >= 2.5 else 'Papelao microondulado onda E (1,5-2 mm)',
                   {'furo': furo, 'dedo': dedo},
                   ['Vincar todas as linhas azuis; os vincos duplos (faixa entre 2 vincos) pedem regua dupla ou contrapartida comum. Onda do papelao paralela aos vincos das lombadas (vertical na faca).',
                    'Levantar a Frente e o Verso; dobrar as 4 orelhas para dentro (ficam encostadas nas lombadas).',
                    'Levantar cada lombada e ROLAR a lombada interna por cima das orelhas, encaixando as linguetas nas fendas do fundo (os furos de dedo ficam alinhados).',
                    'Rolar a Frente interna e encaixar as linguetas nas fendas do fundo.',
                    'Guardar os documentos; fechar a tampa enfiando as abas laterais por dentro das lombadas e a lingueta por tras da frente.',
                    'Na estante: a lombada fica para fora; preencher a etiqueta (conteudo, ano, numero) e puxar pelo furo de dedo.'])
    pc = PieceE('caixa', 'Caixa', 'Box')
    _orig = MO._strip
    MO._strip = _strip_alivio        # (banca corte r1) todas as faixas com a ponta do vinco do lado "E" (chanfro para dentro + alivio no vinco)
    try:
        i = caixa_parede_dupla(pc, C, L, A, t, rolar=('E', 'D', 'F'), tampa=True, dedo=(dedo == 'sim'), folga=1.0)
    finally:
        MO._strip = _orig
    Bx, By, H, Hi, Hv, wE = i['Bx'], i['By'], i['H'], i['Hi'], i['Hv'], i['wE']
    c = 1.5
    # nomes: laterais = lombadas
    for k, nm, en in (('PE', 'Lombada direita', 'Right spine'), ('PD', 'Lombada esquerda', 'Left spine'),
                      ('PEI', 'Lombada direita interna', 'Inner right spine'), ('PDI', 'Lombada esquerda interna', 'Inner left spine'),
                      ('SE', 'Topo da lombada direita', 'Right spine top edge'), ('SD', 'Topo da lombada esquerda', 'Left spine top edge')):
        pc.panels[k].pt = nm; pc.panels[k].en = en
    # (banca corte r1) topo do Verso reto ate a dobradica: o vinco da tampa para 1t antes da quina (corte de alivio sobre a linha), sem V de 45 graus
    pv = pc.panels['PV']; xl_, xr_ = R(t), R(Bx - t)
    pv.pts = rect(xl_, By, xr_, R(By + Hv))
    pc.panels['T'].axis = [(R(xl_ + t), R(By + Hv)), (R(xr_ - t), R(By + Hv))]
    _tira(pc, [k for k in ('TSE', 'TSD', 'TSF', 'TAE', 'TAD', 'TL', 'OFE', 'OFD', 'OVE', 'OVD')])
    # ---- orelhas refeitas: ponta do vinco com alivio (banca corte r1) e refugo de 8 mm junto ao fundo (v0 = 8)
    He = R(Hi - 1.5); v0 = 8.0
    Ew = R(min(By / 2 - 2.0, max(20.0, 0.9 * H)))
    ch = R(min(6.0, 0.25 * Ew)); cht = R(min(8.0, 0.3 * He))
    xl, xr = R(t), R(Bx - t)
    for wall, y_base, ys in (('PF', 0.0, -1), ('PV', By, 1)):
        for lado, xh, sg in (('E', xl, -1), ('D', xr, 1)):
            loc = fillet([(0, v0 - c), (c, v0), (Ew - ch, v0), (Ew, v0 + ch), (Ew, He - cht), (Ew - cht, He), (c, He), (0, He + c)], {3: 1.0, 4: 2.0, 5: 2.0})
            pts = [(R(xh + sg * u), R(y_base + ys * v)) for u, v in loc]
            pid = 'O' + wall[1] + lado
            pc.add(pid, 'Orelha', 'Corner flap', 'dust', pts, wall, [(xh, R(y_base + ys * (v0 + c))), (xh, R(y_base + ys * (He - c)))], 90)
            pc.no_art.append({'poly': pts, 'motivo': 'orelha escondida entre as camadas da lombada', 'tipo': 'escondido_aceita_sangria'})
    # ---- fendas: +1 mm para dentro do fundo (folga da camada interna, banca vinco r1)
    for cu in pc.extra_cuts:
        if cu['nome'] != 'fenda de travamento': continue
        x0, y0, x1, y1 = Polygon(cu['pts']).bounds
        if y0 < -0.5 and y1 < By / 2: y1 += 1.0          # frente
        elif x0 < 0: x1 += 1.0                            # lombada direita (x < 0 na faca)
        elif x1 > Bx: x0 -= 1.0                           # lombada esquerda
        old = cu['pts']
        cu['pts'] = rrect(R(x0), R(y0), R(x1), R(y1), 1.0)
        for d in pc.no_art:
            if d['poly'] is old: d['poly'] = cu['pts']
    # ---- tampa: dobras de 180 graus com VINCO DUPLO (2 x 90, faixa d = t + 0,5; banca vinco r1); aba lateral e lingueta CURTAS
    d = R(t + 0.5)
    # (banca vinco r2) Verso mais alto: a tampa fica d acima das faixas, que assentam sobre o topo das paredes (meio plano: H + t)
    Hv_n = R(H + 2 * t + 0.5); dy = R(Hv_n - Hv)
    pc.panels['T'].pts = [(x, R(y + dy)) for x, y in pc.panels['T'].pts]
    Hv = Hv_n
    pv.pts = rect(xl_, By, xr_, R(By + Hv))
    pc.panels['T'].axis = [(R(xl_ + t), R(By + Hv)), (R(xr_ - t), R(By + Hv))]
    bb = list(pc.box['bbox']); bb[4] = -Hv; pc.box['bbox'] = tuple(bb)   # topo = tampa (modelo de espessura zero, meio plano)
    i['Y0'] = R(i['Y0'] + dy); i['Hv'] = Hv
    Y0, Ty = i['Y0'], i['Ty']
    wL = R(2 * t + 1.0 + 0.5 * t)       # lingueta: face externa 1 mm antes da frente interna
    wS = R(3 * t + 1.0 + 0.5 * t)       # aba lateral: face externa 1 mm antes da lombada interna
    Fd = R(min(Hi - 3.0, 45.0)); Hf = R(min(H - 2 * t - 2.0, 55.0))
    yT = R(Y0 + Ty)
    xa = R(3 * t + 1.0 + 0.5); xb2 = R(Bx - 3 * t - 1.0 - 0.5)
    pc.add('TDF', 'Borda da tampa (frente)', 'Lid front edge', 'reforco', _strip_alivio(xa, xb2, yT, 1, d, c), 'T', [(xa + c, yT), (xb2 - c, yT)], 90)
    pc.panels['TDF'].cover = _strip_alivio(xa, xb2, yT, 1, R(d + t), c)   # cobertura: + t = borda da faixa de baixo (espessura que o modelo 3D zera)
    y1_ = R(yT + d)
    pc.add('TSF', 'Faixa da lingueta', 'Tuck hinge strip', 'reforco', rect(xa, y1_, xb2, y1_ + wL), 'TDF', [(xa, y1_), (xb2, y1_)], 90)
    y2 = R(y1_ + wL)
    rk = R(min(10.0, 0.3 * Hf))
    tk = fillet([(xa, y2), (xb2, y2), (xb2 - 1.5, y2 + Hf), (xa + 1.5, y2 + Hf)], {2: rk, 3: rk})
    pc.add('TL', 'Lingueta da tampa', 'Lid tuck flap', 'tuck', tk, 'TSF', [(xa, y2), (xb2, y2)], -90)
    pc.no_art.append({'poly': tk, 'motivo': 'lingueta escondida (entra por tras da frente)', 'tipo': 'escondido_aceita_sangria'})
    fa = R(Y0 + t + 1.0); fb = R(Y0 + By - wL - 0.5)
    cf = R(min(0.6 * Fd, 15.0, (fb - fa) * 0.3))
    for lado, xe, sg in (('E', 0.0, -1), ('D', Bx, 1)):
        sd = _swap(_strip_alivio(fa, fb, xe, sg, d, c))
        pc.add('TD' + lado, 'Borda da tampa (lateral)', 'Lid side edge', 'reforco', sd, 'T', [(xe, fa + c), (xe, fb - c)], 90)
        pc.panels['TD' + lado].cover = _swap(_strip_alivio(fa, fb, xe, sg, R(d + t), c))
        x1_ = R(xe + sg * d)
        pc.add('TS' + lado, 'Faixa da aba lateral', 'Side flap hinge strip', 'reforco', rect(min(x1_, x1_ + sg * wS), fa, max(x1_, x1_ + sg * wS), fb), 'TD' + lado, [(x1_, fa), (x1_, fb)], 90)
        x2 = R(x1_ + sg * wS)
        loc = fillet([(0, 0), (Fd, cf), (Fd, (fb - fa) - cf), (0, fb - fa)], {1: 3.0, 2: 3.0})
        pts = [(R(x2 + sg * u), R(fa + v)) for u, v in loc]
        pc.add('TA' + lado, 'Aba lateral da tampa', 'Lid side flap', 'dust', pts, 'TS' + lado, [(x2, fa), (x2, fb)], -90)
        pc.no_art.append({'poly': pts, 'motivo': 'aba escondida (desce por dentro da lombada)', 'tipo': 'escondido_aceita_sangria'})
        pc.box['planos_extra']['x%da' % (0 if lado == 'E' else 1)] = (0, R(xe - sg * wS))
    for k in ('TSF', 'TSE', 'TSD'):
        pc.no_art.append({'poly': pc.panels[k].pts, 'motivo': 'faixa escondida por baixo da tampa', 'tipo': 'escondido_aceita_sangria'})
    for k in ('TDF', 'TDE', 'TDD'):
        pc.so_cor.append(k)
    z_top = pc.box['bbox'][4]
    pc.box['planos_extra']['zts'] = (2, R(z_top + d))          # faixas sob a tampa (sobre o topo das paredes)
    pc.box['planos_extra']['zpar'] = (2, R(-H))                # topo das paredes roladas
    pc.box['planos_extra']['y0t'] = (1, R(-0.5 * t + wL))
    i.update({'Fd': Fd, 'Hf': Hf, 'wL': wL, 'wS': wS})
    # ---- furo de dedo nas 2 lombadas (externa, interna +1 mm, entalhe nas orelhas); oval DEITADO (60 x 30)
    zc = None
    r = 15.0
    if furo != 'nao':
        zc = R(min(0.62 * H, H - Fd - d - 12.0 - r))          # abaixo da aba lateral da tampa (>= 12 mm de folga)
        assert zc - r >= 40.0, 'lombada baixa demais para o furo de dedo (use furo=nao)'
        yc = R(By / 2)
        for lado, xb, sg in (('E', 0.0, -1), ('D', Bx, 1)):
            xo = xb + sg * H
            for xx, rr, nm in ((xb + sg * zc, r, 'furo de dedo'), (xo + sg * (wE + H - zc), r + 1.0, 'furo de dedo (camada interna)')):
                fp = _furo(R(xx), yc, furo, rr, deitado=True)
                pc.extra_cuts.append({'pts': fp, 'closed': True, 'nome': nm})
                pc.no_art.append({'poly': fp, 'motivo': 'furo de dedo da lombada (abertura)', 'tipo': 'proibido', 'sangria_entra': True})
        for wall, y_base, ys in (('F', 0.0, -1), ('V', By, 1)):
            for lado, sg in (('E', -1), ('D', 1)):
                p = pc.panels['O' + wall + lado]
                xh = xl if lado == 'E' else xr
                g = Polygon(_furo(R(xh + sg * (By / 2)), R(y_base + ys * zc), furo, r + 2.0, deitado=False))
                old = p.pts
                ng = Polygon(old).difference(g)
                assert ng.geom_type == 'Polygon', 'entalhe da orelha partiu a orelha'
                p.pts = [(R(x), R(y)) for x, y in list(ng.simplify(0.01).exterior.coords)[:-1]]
                for dd in pc.no_art:
                    if dd['poly'] is old or [(R(a), R(b)) for a, b in dd['poly']] == old: dd['poly'] = p.pts
        for k in ('PE', 'PD'):
            pc.panels[k].cover = list(pc.panels[k].pts)
        i['zc'] = zc
    # ---- arte: Frente = principal (caixa em pe); lombadas com campo de etiqueta
    for a_ in pc.art:
        if a_['panel'] == 'T':
            a_['principal'] = False
            a_['nota'] = 'topo da tampa (fica para cima na estante)'
        if a_['panel'] == 'PF':
            a_['principal'] = True
            a_['nota'] = 'frente da caixa em pe: face principal da logo'
        if a_['panel'] in ('PE', 'PD'):
            a_['nota'] = ('LOMBADA (fica para fora na estante): reserve o campo de ETIQUETA (conteudo / ano / numero) abaixo do furo de dedo; '
                          'texto de pe, lido com a caixa em pe')
    z_hi = R((zc - r - 10.0) if zc is not None else H - 25.0); z_lo = 15.0
    for a_ in pc.art:
        if a_['panel'] == 'PV':
            a_['nota'] = 'verso (encosta na caixa vizinha ou no fundo da estante)'
        if a_['panel'] in ('PE', 'PD'):
            if a_['panel'] == 'PE': et = rect(-z_hi, 10.0, -z_lo, By - 10.0)
            else: et = rect(Bx + z_lo, 10.0, Bx + z_hi, By - 10.0)
            a_['area_etiqueta'] = et
    st.params['etiqueta_lombada_mm'] = '%.0f x %.0f (largura x altura), de 15 mm acima do pe ate %.0f mm' % (By - 20, z_hi - z_lo, z_hi)
    st.params['furo_centro_mm'] = zc
    st.params['aba_tampa_mm'] = Fd
    st.params['lingueta_tampa_mm'] = Hf
    st.params['aviso'] = 'Arquivo morto: papelao onda B (3 mm) aguenta ~8 kg de papel; para mais peso use onda C ou BC e nao empilhe mais de 5 caixas cheias.'
    pc.cotas_h = [(-H - wE - Hi, -H - wE, '%g' % Hi), (-H - wE, -H, '%g' % wE), (-H, 0, '%g' % H), (0, Bx, '%g' % Bx), (Bx, Bx + H, '%g' % H), (Bx + H, Bx + H + wE, '%g' % wE), (Bx + H + wE, Bx + H + wE + Hi, '%g' % Hi)]
    pc.cotas_v = [(-H - i['wF'] - Hi, -H - i['wF'], '%g' % Hi), (-H, 0, '%g' % H), (0, By, '%g' % By), (By, By + Hv, '%g' % Hv),
                  (By + Hv, By + Hv + Ty, '%g' % Ty), (By + Hv + Ty + wL, By + Hv + Ty + wL + Hf, '%g' % Hf)]
    bx0, bx1, by0, by1, bz0, bz1 = pc.box['bbox']   # Frente/Verso ficam ENTRE as lombadas externas: a quina de 1t mostra o topo da lombada
    pc.box['bbox_cobertura'] = (bx0 + t, bx1 - t, by0, by1, R(-H - t), bz1)   # (r2) faces laterais exigidas ate o topo das paredes + faixa; o vao da quina da tampa (como em toda FEFCO 0427) fica fora; o topo (z0) e exigido inteiro   # (onda B: o canto em L de 1t x 1t passava 0,01 mm do limite tol/2)
    pc.checks.append(('tampa cobre o fundo (Ty = By + t/2)', Ty, By + 0.5 * t, 0.01))
    pc.checks.append(('aba lateral da tampa curta (<= 45 mm) e lingueta <= 55 mm', bool(Fd <= 45.01 and Hf <= 55.01), True, 0))
    if zc is not None:
        pc.checks.append(_confere_furo(pc, zc, By, furo, Bx, H, t))
    b_ = pc.bounds(); fw, fh = b_[2] - b_[0], b_[3] - b_[1]
    st.params['faca_plana_mm'] = '%.0f x %.0f' % (fw, fh)
    if max(fw, fh) > 1550:   # (banca corte r1) maquina plana 1600 x 1200 com pinca
        st.params.setdefault('avisos', []).append('Faca plana de %.0f x %.0f mm: passa de 1550 mm; precisa de mesa/maquina de corte grande (acima de 1600 mm) ou dividir em 2 pecas.' % (fw, fh))
    st.pieces.append(pc)
    return st


def _confere_furo(pc, zc, By, furo, Bx, H, t):
    """Montagem 3D: o furo de dedo fica LIVRE (nenhuma camada - lombada externa, orelhas, lombada interna, aba da tampa -
    tapa o miolo do furo externo, encolhido 1,5 mm)."""
    import numpy as np
    from shapely.ops import unary_union
    pc.orient_axes()
    f3 = pc.fold3d()
    tapados = 0
    for lado in ('E', 'D'):
        T = f3['P' + lado][0]
        cuts = [c for c in pc.extra_cuts if c['nome'] == 'furo de dedo' and Polygon(c['pts']).intersects(pc.panels['P' + lado].poly)]
        assert len(cuts) == 1
        P = np.array([[x, y, 0, 1] for x, y in cuts[0]['pts']]).T
        Q = (T @ P)[:3].T
        n = np.cross(Q[1] - Q[0], Q[2] - Q[0]); n /= np.linalg.norm(n)
        ax = int(np.argmax(np.abs(n)))
        keep = [k for k in range(3) if k != ax]
        hole = Polygon(Q[:, keep]).buffer(-1.5)
        planos = []
        for pid, (M, pts) in f3.items():
            if pid == 'P' + lado: continue
            if np.ptp(pts[:, ax]) > 0.5: continue
            if abs(pts[0, ax] - Q[0, ax]) > 4 * t + 2: continue    # camadas da lombada (externa, orelha, interna, aba da tampa)
            g = Polygon(pts[:, keep]).buffer(0)
            for c in pc.extra_cuts:
                if c.get('closed') and Polygon(c['pts']).intersects(pc.panels[pid].poly) and Polygon(c['pts']).within(pc.panels[pid].poly.buffer(0.01)):
                    Pc = np.array([[x, y, 0, 1] for x, y in c['pts']]).T
                    g = g.difference(Polygon((M @ Pc)[:3].T[:, keep]).buffer(0))
            if g.intersection(hole).area > 1.0:
                tapados += 1
                planos.append(pid)
    return ('furo de dedo livre nas 2 lombadas (montagem 3D; camadas que tapam = %d)' % tapados, tapados, 0, 0)


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
