# -*- coding: utf-8 -*-
"""E0086 - Caixa rigida tampa e fundo (cartonagem): miolo de papelao rigido + revestimento de papel.
Caixa rigida classica (rigid set-up box / caixa de cartonagem): FUNDO e TAMPA, cada um com
  - MIOLO: cruz de papelao rigido (paraná / cinza 1,2 a 3 mm = t) com vincos em V (meio-corte) e cantos fechados com fita;
  - REVESTIMENTO: papel impresso (couche/color plus/kraft 115-150 g) que cobre o fundo e as paredes por fora, vira por cima
    da borda e entra 15 mm por dentro; orelhas nas paredes da frente/verso dobram em volta dos cantos;
  - FORRO (opcional): papel do fundo interno (acabamento por dentro).
C x L x A = medida INTERNA do fundo. A tampa veste o fundo revestido com 0,5 mm de folga por lado.
Uso: python E0086_caixa_rigida_tampa_fundo.py C L A [t] [--var tampa=auto|total|altura_em_mm] [--var forro=sim|nao]"""
from shapely.geometry import Polygon
from molderto import Structure, Piece, R, rect, fillet, cli

CODE, SLUG = 'E0086', 'caixa_rigida_tampa_fundo'
SIZES = [(100, 100, 40), (200, 150, 60), (300, 220, 90)]
PAPEL = 0.15          # espessura do papel de revestimento (mm)


def miolo(pc, Ci, Li, H, t, up, nome_base, principal=False):
    """Cruz de papelao rigido vista pelo lado de FORA (pele inteira do vinco em V).
    Ci x Li = vao interno; H = altura interna. Pele de fora: base (Ci+2t) x (Li+2t), paredes de A+t.
    Frente/verso inteiras (cobrem as pontas das laterais); laterais com o comprimento interno Li (encaixam entre frente e verso)."""
    Ce, Le, He = R(Ci + 2 * t), R(Li + 2 * t), R(H + t)
    pc.add('B', nome_base[0], nome_base[1], 'face', rect(0, 0, Ce, Le))
    pc.add('PF', 'Parede frente', 'Front wall', 'face', rect(0, -He, Ce, 0), 'B', [(0, 0), (Ce, 0)], 90)
    pc.add('PV', 'Parede verso', 'Back wall', 'face', rect(0, Le, Ce, Le + He), 'B', [(0, Le), (Ce, Le)], 90)
    pc.add('PE', 'Parede lateral', 'Side wall', 'face', rect(-He, t, 0, Le - t), 'B', [(0, t), (0, Le - t)], 90)
    pc.add('PD', 'Parede lateral', 'Side wall', 'face', rect(Ce, t, Ce + He, Le - t), 'B', [(Ce, t), (Ce, Le - t)], 90)
    pc.box = {'bbox': (0, Ce, 0, Le, -He, 0), 'faces': ['z1', 'x0', 'x1', 'y0', 'y1']}
    pc.cotas_h = [(-He, 0, '%g' % He), (0, Ce, '%g' % Ce), (Ce, Ce + He, '%g' % He)]
    pc.cotas_v = [(-He, 0, '%g' % He), (0, Le, '%g' % Le), (Le, Le + He, '%g' % He)]
    pc.checks += [('miolo: base (pele) = vao + 2t no comprimento', Ce, Ci + 2 * t, 0.01),
                  ('miolo: base (pele) = vao + 2t na largura', Le, Li + 2 * t, 0.01),
                  ('miolo: lateral = vao interno (encaixa entre frente e verso)', R(Le - 2 * t), Li, 0.01),
                  ('miolo: parede (pele) = altura interna + t', He, H + t, 0.01)]
    pc.so_cor = []
    return Ce, Le, He


def revestimento(pc, Ce, Le, He, t, V, up, nome_base, principal, vis=None):
    """Papel de revestimento visto pelo lado impresso. Base Ce x Le (sob o fundo do miolo), paredes He, faixa da borda t,
    virada interna V (largura = vao interno - 1 mm). Orelhas (E mm) nas paredes da frente e do verso dobram em volta dos cantos."""
    E = R(max(10.0, min(15.0, 0.25 * (Le - 2 * t))))
    c = R(0.4 * E)                        # chanfro da orelha: cunha de 21,8 graus contra a lateral na faca
    ch = 0.5                              # (banca vinco r2) pontas da virada quase retas: a virada desce ate o piso e o chanfro deixava cinza no canto
    pc.add('B', nome_base[0], nome_base[1], 'face', rect(0, 0, Ce, Le))
    # frente / verso
    pc.add('PF', 'Parede frente', 'Front wall', 'face', rect(0, -He, Ce, 0), 'B', [(0, 0), (Ce, 0)], 90)
    pc.add('PV', 'Parede verso', 'Back wall', 'face', rect(0, Le, Ce, Le + He), 'B', [(0, Le), (Ce, Le)], 90)
    pc.add('TF', 'Borda (topo da parede)', 'Rim', 'borda', rect(0, -He - t, Ce, -He), 'PF', [(Ce, -He), (0, -He)], 90)
    pc.add('TV', 'Borda (topo da parede)', 'Rim', 'borda', rect(0, Le + He, Ce, Le + He + t), 'PV', [(0, Le + He), (Ce, Le + He)], 90)
    x0, x1 = R(t + 0.5), R(Ce - t - 0.5)
    pc.add('VF', 'Virada interna', 'Turn-in', 'virada', fillet([(x0, -He - t), (x1, -He - t), (x1, -He - t - V + ch), (R(x1 - ch), -He - t - V), (R(x0 + ch), -He - t - V), (x0, -He - t - V + ch)], {}),
           'TF', [(x1, -He - t), (x0, -He - t)], 90)
    pc.add('VV', 'Virada interna', 'Turn-in', 'virada', [(x0, Le + He + t), (x1, Le + He + t), (x1, Le + He + t + V - ch), (R(x1 - ch), Le + He + t + V), (R(x0 + ch), Le + He + t + V), (x0, Le + He + t + V - ch)],
           'TV', [(x0, Le + He + t), (x1, Le + He + t)], 90)
    # laterais
    pc.add('PE', 'Parede lateral', 'Side wall', 'face', rect(-He, 0, 0, Le), 'B', [(0, 0), (0, Le)], 90)
    pc.add('PD', 'Parede lateral', 'Side wall', 'face', rect(Ce, 0, Ce + He, Le), 'B', [(Ce, 0), (Ce, Le)], 90)
    pc.add('TE', 'Borda (topo da parede)', 'Rim', 'borda', rect(-He - t, t, -He, Le - t), 'PE', [(-He, t), (-He, Le - t)], 90)
    pc.add('TD', 'Borda (topo da parede)', 'Rim', 'borda', rect(Ce + He, t, Ce + He + t, Le - t), 'PD', [(Ce + He, Le - t), (Ce + He, t)], 90)
    y0, y1 = R(t + PAPEL + 0.5), R(Le - t - PAPEL - 0.5)   # (banca vinco/corte) vao da lateral = Le - 2t (entre as faces internas da frente/verso), menos o papel da virada da frente e 0,5
    pc.add('VE', 'Virada interna', 'Turn-in', 'virada', [(-He - t, y0), (-He - t, y1), (R(-He - t - V + ch), y1), (-He - t - V, R(y1 - ch)), (-He - t - V, R(y0 + ch)), (R(-He - t - V + ch), y0)],
           'TE', [(-He - t, y0), (-He - t, y1)], 90)
    pc.add('VD', 'Virada interna', 'Turn-in', 'virada', [(Ce + He + t, y0), (R(Ce + He + t + V - ch), y0), (Ce + He + t + V, R(y0 + ch)), (Ce + He + t + V, R(y1 - ch)), (R(Ce + He + t + V - ch), y1), (Ce + He + t, y1)],
           'TD', [(Ce + He + t, y1), (Ce + He + t, y0)], 90)
    # orelhas (dobram em volta dos cantos, por baixo do papel da lateral)
    for wall, ys in (('PF', -1), ('PV', 1)):
        yb = 0.0 if wall == 'PF' else Le
        for lado, xs, xa in (('E', -1, 0.0), ('D', 1, Ce)):
            p0 = (xa, R(yb + ys * 2.0)); p1 = (R(xa + xs * E), R(yb + ys * (2.0 + c)))   # (banca corte) raiz a 2 mm da base
            p2 = (R(xa + xs * E), R(yb + ys * (He - c))); p3 = (xa, R(yb + ys * He))
            pid = 'O' + wall[1] + lado
            pts = [p0, p1, p2, p3]
            if Polygon(pts).exterior.is_ccw is False: pts = pts[::-1]
            pc.add(pid, 'Orelha de canto', 'Corner ear', 'aba', pts, wall, [p0, p3], 90)
            pc.no_art.append({'poly': pts, 'motivo': 'orelha de canto (fica por baixo do papel da lateral)', 'tipo': 'escondido_aceita_sangria'})
    pc.box = {'bbox': (0, Ce, 0, Le, -He, 0), 'faces': ['z1', 'x0', 'x1', 'y0', 'y1'],
              'planos_extra': {'topo_borda': (2, -He), 'dentro_F': (1, t), 'dentro_V': (1, Le - t), 'dentro_E': (0, t), 'dentro_D': (0, Ce - t)}}
    # arte
    pc.art.append({'panel': 'B', 'up3d': (0, 1, 0), 'principal': principal,
                   'nota': 'topo da tampa (face principal da logo)' if principal else 'fundo por baixo (dados, selo, @)'})
    from shapely.ops import unary_union
    for w in ('PF', 'PV', 'PE', 'PD'):
        pgw = unary_union([pc.panels[w].poly, pc.panels['T' + w[1]].poly]).buffer(0)
        a = {'panel': w, 'up3d': up, 'poligono': [(R(x), R(y)) for x, y in pgw.exterior.coords[:-1]],
             'nota': 'parede + borda do topo (t): arte continua pela borda; a sangria entra 3 mm na virada (papel escorrega ~1 mm na cartonagem)'}
        if vis is not None:
            a['visivel'] = vis[w]
            a['nota'] = 'so a faixa junto da base fica visivel com a tampa no lugar; o resto (ate a borda) so cor'
        pc.art.append(a)
    for w in ('PF', 'PV', 'PE', 'PD'):   # (banca arte r2) borda do topo = aresta: arte continua, sem texto (area segura comeca na aresta + 3)
        pc.no_art.append({'poly': pc.panels['T' + w[1]].pts, 'tipo': 'evitar_texto', 'motivo': 'borda do topo (aresta): so cor/arte continua, sem texto'})
    pc.so_cor = ['VF', 'VV', 'VE', 'VD']
    pc.so_cor_info = {k: {'cor_de': 'P' + k[1], 'nota': 'virada interna (%g mm, desce ate o piso e reveste a parede por dentro): so cor/padrao, sem texto' % V} for k in pc.so_cor}
    pc.vinco_leve = 'papel: vinco LEVE ou so marcacao (a dobra real e feita na quina do papelao); vinco forte em papel 115 g marca a arte'
    pc.checks += [('revestimento: virada interna da frente = vao - 1 mm', R(x1 - x0), R(Ce - 2 * t - 1.0), 0.01),
                  ('revestimento: virada interna da lateral = vao (Le - 2t) - 2 x papel - 1 mm', R(y1 - y0), R(Le - 2 * t - 2 * PAPEL - 1.0), 0.01),
                  ('revestimento: orelha >= 10 mm', E, max(10.0, E), 0.01)]
    pc.cotas_h = [(-He - t - V, -He - t, '%g' % V), (-He, 0, '%g' % He), (0, Ce, '%g' % Ce), (Ce, Ce + He, '%g' % He)]
    pc.cotas_v = [(-He - t - V, -He - t, '%g' % V), (-He, 0, '%g' % He), (0, Le, '%g' % Le), (Le, Le + He, '%g' % He)]
    return E


def build(C, L, A, t=2.0, tampa='auto', forro='sim'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert 1.2 <= t <= 3.0, 'papelao rigido de 1,2 a 3 mm (t)'
    assert C >= 50 and L >= 40 and A >= 20, 'minimos: C 50, L 40, A 20 mm'
    assert forro in ('sim', 'nao')
    He = R(A + t)
    if tampa == 'auto':
        At = R(min(He - 1.0, max(18.0, round(0.4 * A))))
    elif tampa == 'total':
        At = R(He - 1.0)                       # (banca vinco) tampa total: saia termina 1 mm acima da mesa (apoia na borda do fundo)
    else:
        At = R(float(tampa)); assert 15 <= At <= He - 1.0, 'altura da tampa de 15 a %g mm' % R(He - 1.0)
    folga = 0.5                                   # por lado
    FITA = 0.12                                   # fita kraft dos cantos
    extra = R(2 * (2 * PAPEL + PAPEL + FITA))     # (banca vinco) por lado: papel+orelha do fundo (0,30) + virada da tampa (0,15) + fita (0,12)
    Cti = R(C + 2 * t + extra + 2 * folga)
    Lti = R(L + 2 * t + extra + 2 * folga)
    V = R(A - 1.0)                                # (banca vinco/arte) virada desce ate 1 mm do piso: parede interna toda revestida
    Vt = R(At - 1.0)
    st = Structure(CODE, SLUG, 'Caixa rígida tampa e fundo (cartonagem)', 'Rigid lid and base box (set-up box)', 'Tampa encaixada',
                   'rigid set-up box (tampa e fundo): miolo de papelao rigido com vinco em V + revestimento de papel com virada interna e orelhas de canto',
                   {'C': C, 'L': L, 'A': A, 'altura_tampa': At}, t,
                   'Miolo: papelao rigido (paraná / cinza) %g mm; revestimento: papel couche 115 a 150 g, color plus 120 g ou kraft 120 g (fibra paralela ao comprimento C); forro: o mesmo papel ou papel liso 90 a 120 g' % t,
                   {'tampa': tampa, 'forro': forro},
                   ['MIOLO (fundo e tampa): fazer o meio-corte em V 90 graus nas 4 linhas LARANJA (camada Meio-corte V) pelo lado de DENTRO, tirando a cunha e sem romper a pele de fora (riscador de V ou mesa de corte; nao usar fio de vinco).',
                    'Levantar as 4 paredes: frente e verso ficam POR FORA, cobrindo as pontas das laterais. Colar as pontas com cola PVA e fechar cada canto por fora com fita gomada/kraft de 20 mm (de cima a baixo).',
                    'REVESTIMENTO: passar cola PVA ou cola de cartonagem (rolo fino) em todo o verso do papel. Assentar o miolo no centro (base sobre a base) e esfregar com espatula.',
                    'Subir a parede da FRENTE e a do VERSO do papel; dobrar as 4 orelhas em volta dos cantos sobre as laterais (orelha por baixo, lateral por cima); esfregar a quina com a espatula antes de subir a lateral.',
                    'Virar a borda e a virada da frente e do verso para dentro (por cima do topo da parede) e assentar por dentro.',
                    'Subir as 2 laterais do papel (cobrem as orelhas), virar a borda e a virada para dentro. Esfregar bem os cantos e o topo.',
                    'FORRO: colar o forro no piso interno (encosta no pe das viradas). Montar a tampa do mesmo jeito (forro da tampa no lado de dentro do topo). Secar 2 h sob peso leve antes de fechar.'])
    # ---- TAMPA ----
    tm = Piece('tampa_miolo', 'Tampa - miolo (papelao rigido)', 'Lid - board'); tm.meio_corte_v = True
    Cte, Lte, Hte = miolo(tm, Cti, Lti, At, t, (0, 0, 1), ('Tampa (topo)', 'Lid top'))
    tm.no_art.append({'poly': tm.panels['B'].pts, 'motivo': 'miolo de papelao: nao e impresso (vai revestido)', 'tipo': 'escondido_aceita_sangria'})
    tr = Piece('tampa_revest', 'Tampa - revestimento (papel)', 'Lid - wrap')
    Et = revestimento(tr, Cte, Lte, Hte, t, Vt, (0, 0, 1), ('Tampa (topo)', 'Lid top'), True)
    # tampa: viradas ficam por dentro, sobre o fundo (nao aparecem com a caixa fechada)
    # ---- FUNDO ----
    fm = Piece('fundo_miolo', 'Fundo - miolo (papelao rigido)', 'Base - board'); fm.meio_corte_v = True
    Ce, Le, He2 = miolo(fm, C, L, A, t, (0, 0, -1), ('Fundo (por baixo)', 'Base (underside)'))
    fm.no_art.append({'poly': fm.panels['B'].pts, 'motivo': 'miolo de papelao: nao e impresso (vai revestido)', 'tipo': 'escondido_aceita_sangria'})
    vis_b = R(He - At)                    # faixa da parede do fundo visivel com a tampa
    fr = Piece('fundo_revest', 'Fundo - revestimento (papel)', 'Base - wrap')
    vis = None
    if vis_b >= 12:
        vis = {'PF': rect(0, -vis_b, Ce, 0), 'PV': rect(0, Le, Ce, Le + vis_b), 'PE': rect(-vis_b, 0, 0, Le), 'PD': rect(Ce, 0, Ce + vis_b, Le)}
    Ef = revestimento(fr, Ce, Le, He, t, V, (0, 0, -1), ('Fundo (por baixo)', 'Base (underside)'), False, vis)
    if vis is None:
        # tampa cobre quase tudo: paredes do fundo so cor
        fr.art = [a for a in fr.art if a['panel'] == 'B']
        for w in ('PF', 'PV', 'PE', 'PD'):
            fr.no_art.append({'poly': fr.panels[w].pts, 'motivo': 'parede do fundo coberta pela tampa (so cor)', 'tipo': 'escondido_aceita_sangria'})
    else:
        for w, cov in (('PF', rect(0, -He, Ce, -vis_b)), ('PV', rect(0, Le + vis_b, Ce, Le + He)), ('PE', rect(-He, 0, -vis_b, Le)), ('PD', rect(Ce + vis_b, 0, Ce + He, Le))):
            fr.no_art.append({'poly': cov, 'motivo': 'coberta pela tampa (so cor)', 'tipo': 'evitar_texto'})
    tr.checks += [('vao da tampa = fundo por fora + 2 x (papel 0,30 + virada 0,15 + fita 0,12) + 2 x 0,5 (comprimento)', Cti, R(Ce + extra + 1.0), 0.01),
                  ('vao da tampa = idem (largura)', Lti, R(Le + extra + 1.0), 0.01),
                  ('folga real por lado >= 0,5 mm', R((Cti - Ce - extra) / 2), 0.5, 0.01)]
    tr.checks.append(('tampa nao encosta na mesa (altura interna <= parede do fundo - 1)', min(At, He - 1.0), At, 0.01))
    pcs = [tm, tr, fm, fr]
    if forro == 'sim':
        for nome, ci, li, pid in (('Forro do fundo (papel)', C, L, 'forro_fundo'), ('Forro da tampa (papel)', Cti, Lti, 'forro_tampa')):
            fo = Piece(pid, nome, 'Liner')
            cf, lf = R(ci - 2 * PAPEL - 1.0), R(li - 2 * PAPEL - 1.0)   # vao menos a virada (papel) dos 2 lados e 0,5 de folga por lado
            fo.add('F', nome, 'Liner', 'face', rect(0, 0, cf, lf))
            fo.box = {'bbox': (0, cf, 0, lf, 0, 0), 'faces': ['z0']}
            fo.art.append({'panel': 'F', 'up3d': (0, 1, 0), 'nota': ('forro do fundo (cobre o piso e o pe das viradas): borda de CIMA do arquivo = lado do VERSO da caixa; arte lida com a caixa aberta e a frente virada para quem olha' if pid == 'forro_fundo' else
                                                               'forro da tampa (lado de dentro do topo): lido com a tampa virada para cima na mao, borda de CIMA do arquivo = lado do VERSO')})
            fo.cotas_h = [(0, cf, '%g' % cf)]; fo.cotas_v = [(0, lf, '%g' % lf)]
            fo.checks.append(('forro = vao interno - papel das viradas - 1 mm', cf, R(ci - 2 * PAPEL - 1.0), 0.01))
            pcs.append(fo)
    st.pieces += pcs
    st.params['ficha_faca'] = ('MIOLO (papelao %g mm): linhas laranja (camada "Meio-corte V") = meio-corte em V 90 graus pelo lado de DENTRO, tirando uma cunha de ~%g mm de boca e deixando a pele de fora inteira; '
                               'fazer em mesa de corte digital (faca oscilante + ferramenta V 90) ou vincadeira de V COM PARADA (nunca V corrido: o V das laterais e colinear com a ponta da frente/verso). '
                               'Faca plana de aco corta so o contorno do miolo (fio de vinco NAO dobra papelao rigido). Artesanal: riscar com estilete de V / riscador. '
                               'A cruz e simetrica: cortar com o lado de dentro para cima da a mesma geometria. '
                               'REVESTIMENTO/FORRO (papel): faca so de contorno; dobras com vinco LEVE ou so marcacao. Cola em toda a area do verso. '
                               'Orelhas %g mm (tampa) / %g mm (fundo). Virada interna %g mm (tampa) / %g mm (fundo), ate 1 mm do piso.') % (t, R(2 * t * 0.85), Et, Ef, Vt, V)
    st.params['pecas_material'] = {'tampa_miolo': 'papelao rigido', 'fundo_miolo': 'papelao rigido', 'tampa_revest': 'papel', 'fundo_revest': 'papel',
                                   'forro_fundo': 'papel', 'forro_tampa': 'papel'}
    st.params['nota_3d'] = ('mostrar so MIOLO + REVESTIMENTO montados (o revestimento por fora do miolo, mesmas medidas); a textura da arte vai no revestimento; '
                            'o miolo fica invisivel (virada interna desce ate 1 mm do piso + forro no piso). Viradas: cor da parede vizinha; borda do topo: continuacao da arte da parede.')
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
