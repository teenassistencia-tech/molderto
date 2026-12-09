# -*- coding: utf-8 -*-
"""E0103 - Porta-revista / porta-arquivo (magazine file) de cantos colados.
Bandeja colada de 4 cantos (molderto_pecas.bandeja, familia ECMA B / FEFCO 0422 colada) EM PE e alta: lombada (verso) inteira,
frente baixa e laterais em rampa (altas na lombada, descem ate a frente). Furo de dedo na lombada (puxar da estante) e campo
de etiqueta abaixo dele. Papelao micro-ondulado onda E (1,5 mm) ou cartao 450 g ate A 250.
C x L x A = medida INTERNA (C = largura da lombada, L = profundidade, A = altura da lombada).
Uso: python E0103_porta_revista.py C L A [t] [--var frente=35|25|50] [--var furo=oval|redondo|nao]"""
import math
from shapely.geometry import Polygon
from molderto import Structure, Piece, R, rect, fillet, cli
from molderto_pecas import bandeja, cola_recuada

CODE, SLUG = 'E0103', 'porta_revista'
SIZES = [(75, 230, 260), (95, 250, 310), (120, 300, 330)]


def _furo(cx, cy, tipo, r):
    """furo de dedo: redondo (raio r) ou oval deitado 2r x (2r + 30) (eixo longo em x = largura da lombada)."""
    if tipo == 'redondo':
        n = max(48, int(math.ceil(math.pi / math.acos(1 - 0.015 / r)))); n += (-n) % 4
        return [(R(cx + r * math.cos(2 * math.pi * k / n)), R(cy + r * math.sin(2 * math.pi * k / n))) for k in range(n)]
    h = 15.0
    m = max(24, int(math.ceil(math.pi / math.acos(1 - 0.015 / r)) // 2)); m += m % 2
    pts = [(h + r * math.cos(-math.pi / 2 + math.pi * k / m), r * math.sin(-math.pi / 2 + math.pi * k / m)) for k in range(m + 1)]
    pts += [(-h + r * math.cos(math.pi / 2 + math.pi * k / m), r * math.sin(math.pi / 2 + math.pi * k / m)) for k in range(m + 1)]
    return [(R(cx + x), R(cy + y)) for x, y in pts]


def build(C, L, A, t=None, frente='35', furo='oval'):
    C, L, A = float(C), float(L), float(A)
    t = (1.5 if A <= 320 else 3.0) if t is None else float(t)   # (banca r1) onda B automatica acima de 320
    pf = float(frente)
    assert pf in (25, 35, 50), 'frente = 25, 35 ou 50 (% da altura da lombada)'
    assert furo in ('oval', 'redondo', 'nao'), 'furo = oval, redondo ou nao'
    assert 60 <= C <= 160 and 150 <= L <= 340 and 150 <= A <= 360, 'porta-revista: C 60-160, L 150-340, A 150-360 mm'
    assert 0.5 <= t <= 3.2, 'espessura 0,5 (cartao) a 3,2 mm (onda B)'
    assert A >= 0.6 * L, 'proporcao: A >= 0,6 L (mais baixo que isso e a bandeja shelf-ready E0076)'
    assert t >= 2.5 or A <= 320, 'A > 320: papelao onda B (t >= 2,5) obrigatorio'
    assert t >= 1.0 or A <= 250, 'cartao (t < 1) so ate A 250; mais alto use micro-ondulado onda E (1,5)'
    ond = t >= 1.0
    st = Structure(CODE, SLUG, 'Porta-revista / porta-arquivo (frente %g%%)' % pf, 'Magazine file holder (front %g%%)' % pf, 'Papelão ondulado',
                   'porta-revista (magazine file): bandeja colada de 4 cantos em pe (familia ECMA B / FEFCO 0422 colada) com lombada inteira, frente baixa e laterais em rampa',
                   {'C': C, 'L': L, 'A': A}, t,
                   'Papelão micro-ondulado onda E (1,5 mm) branco ou kraft; onda B (3 mm) para A > 320; cartão triplex 450 g até A 250', {'frente': frente, 'furo': furo},
                   ['Vincar todas as linhas azuis (ondulado: régua de ondulado com canal; onda paralela aos vincos da lombada e da frente = vertical nas laterais).',
                    'Levantar a lombada (parede alta com o furo) e a frente baixa; dobrar as 4 abas de canto para dentro.',
                    'Levantar as laterais (altas na lombada, rampa até a frente) e colar cada aba de canto por dentro da lateral (hot-melt ou PVA, lado impresso da aba). Segurar 30 s cada canto.',
                    'Escrever a etiqueta na lombada; na estante a lombada fica para fora e puxa-se pelo furo de dedo.'])
    pc = Piece('porta', 'Porta-revista', 'Magazine file')
    ga = R(max(15.0, min(25.0, 0.1 * L))) if ond else None
    Bx, By, Hw, g = bandeja(pc, C, L, A, t, up_paredes=(0, 0, -1), nome_base=('Fundo (por baixo)', 'Base (underside)'), g_aba=ga)
    Hf = R(max(60.0, pf / 100.0 * A) + t / 2)          # frente (vinco a borda)
    assert Hf <= Hw - 40, 'frente muito alta para a altura da lombada'
    pc.panels['PF'].pts = [(R(x), R(y)) for x, y in rect(t, -Hf, Bx - t, 0)]
    pc.panels['PF'].pt = 'Frente baixa'; pc.panels['PF'].en = 'Low front'
    pc.panels['PV'].pt = 'Lombada'; pc.panels['PV'].en = 'Spine'
    for k, nm in (('PE', ('Lateral direita', 'Right side')), ('PD', ('Lateral esquerda', 'Left side'))):
        pc.panels[k].pt, pc.panels[k].en = nm
    # laterais: altas (Hw) na lombada num patamar p, rampa reta ate Hf na frente
    p = R(max(g + 10.0, 0.22 * By))
    for wid, sg in (('PE', -1), ('PD', 1)):
        x0 = 0.0 if wid == 'PE' else Bx
        loc = [(0, 0), (0, By), (Hw, By), (Hw, By - p), (Hf, 0)]   # (altura, y)
        pts = [(R(x0 + sg * a), R(b)) for a, b in loc]
        pts = fillet(pts, {2: 3.0, 3: 15.0, 4: 1.0})
        if sg < 0: pts = pts[::-1]
        pc.panels[wid].pts = [(R(x), R(y)) for x, y in pts]
        pc.panels[wid].cover = None
    # abas de cola da frente refeitas com a altura da frente (2 mm abaixo da borda da rampa)
    c0 = 1.5 if t < 1 else R(t + 1.0)
    rl = R(max(2.0, g * math.tan(math.radians(15))))
    tp = R(max(1.5, g * math.tan(math.radians(12))))
    pc.glue = [gl for gl in pc.glue if gl['panel'] not in ('CFE', 'CFD', 'CVE', 'CVD')]
    # (banca vinco r1) abas da lombada param 2 mm abaixo do topo (quina R3 da lateral; vinco nao termina na borda livre)
    for end, xsg, x_h, tgt in (('E', -1, t, 'PE'), ('D', 1, Bx - t, 'PD')):
        loc = fillet([(0, c0), (g, c0 + rl), (g, Hw - tp - 2.0), (0, Hw - 2.0)], {1: 1.5, 2: 1.5})
        pts = [(R(x_h + xsg * a), R(By + b)) for a, b in loc]
        pid = 'CV' + end
        ax = [(x_h, R(By + c0)), (x_h, R(By + Hw - 2.0))]
        pc.panels[pid].pts = pts; pc.panels[pid].axis = ax
        gc = cola_recuada(pts, ax, 2.0 if t < 1 else R(t + 1.0))
        pc.glue.append({'panel': pid, 'target': tgt, 'poly': gc, 'lado': 'frente',
                        'nota': 'cola no lado impresso da aba (sem tinta/verniz); gruda por dentro da ' + pc.panels[tgt].pt.lower()})
    for end, xsg, x_h, tgt in (('E', -1, t, 'PE'), ('D', 1, Bx - t, 'PD')):
        loc = fillet([(0, c0), (g, c0 + rl), (g, Hf - tp - 2.0), (0, Hf - 2.0)], {1: 1.5, 2: 1.5})
        pts = [(R(x_h + xsg * a), R(-b)) for a, b in loc]
        pid = 'CF' + end
        ax = [(x_h, R(-c0)), (x_h, R(-(Hf - 2.0)))]
        pc.panels[pid].pts = pts; pc.panels[pid].axis = ax
        gc = cola_recuada(pts, ax, 2.0 if t < 1 else R(t + 1.0))
        pc.glue.append({'panel': pid, 'target': tgt, 'poly': gc, 'lado': 'frente',
                        'nota': 'cola no lado impresso da aba (sem tinta/verniz); gruda por dentro da ' + pc.panels[tgt].pt.lower()})
    pc.no_art = [n for n in pc.no_art if n.get('motivo') != 'cola'] + [{'poly': gl['poly'], 'motivo': 'cola', 'tipo': 'proibido'} for gl in pc.glue]
    # ---- furo de dedo na lombada (perto do topo) + campo de etiqueta abaixo
    yt = By + Hw                      # borda de cima da lombada
    r = 12.0 if furo == 'oval' else 14.0
    meio = R(Bx / 2)
    yc = None
    if furo != 'nao':
        larg = (2 * r + 30.0) if furo == 'oval' else 2 * r
        assert Bx - 2 * t - larg >= 16.0, 'lombada estreita para o furo de dedo %s (use furo=redondo ou nao)' % furo
        yc = R(yt - 15.0 - r)         # ponte de 15 mm ate a borda de cima
        fp = _furo(meio, yc, furo, r)
        pc.extra_cuts.append({'pts': fp, 'closed': True, 'nome': 'furo de dedo'})
        pc.no_art.append({'poly': fp, 'motivo': 'furo de dedo da lombada (abertura)', 'tipo': 'proibido', 'sangria_entra': True})
        pc.checks.append(('furo de dedo: ponte >= 15 mm ate a borda de cima da lombada', R(yt - (yc + r)), 15.0, 0.01))
        pc.checks.append(('furo de dedo: >= 8 mm das bordas laterais da lombada', R((Bx - 2 * t - larg) / 2) >= 8.0, True, 0))
    pc.panels['PV'].cover = list(pc.panels['PV'].pts)
    y_et_hi = R((yc - r - 10.0) if yc is not None else yt - 25.0)
    y_et_lo = R(max(By + 15.0, y_et_hi - min(90.0, 0.4 * Hw)))
    etq = rect(R(t + 6.0), y_et_lo, R(Bx - t - 6.0), y_et_hi)
    # montagem: faces exigidas = fundo e lombada (inteiros); frente/laterais conferidas pelos checks e pela cola
    pc.box = {'bbox': (0, Bx, 0, By, -Hw, 0), 'faces': ['z1', 'y1']}
    for a in pc.art:
        if a['panel'] == 'PE':
            a['principal'] = True
            a['nota'] = 'lateral (face grande, principal da logo; texto de pé: para cima = borda de cima da caixa em pé)'
        elif a['panel'] == 'PD':
            a['nota'] = 'lateral (texto de pé: para cima = borda de cima da caixa em pé)'
        elif a['panel'] == 'PV':
            a['nota'] = 'LOMBADA (fica para fora na estante): campo de ETIQUETA (conteúdo / ano / número) abaixo do furo de dedo; texto de pé'
            a['area_etiqueta'] = etq
        elif a['panel'] == 'PF':
            a['nota'] = 'frente baixa (o lado de dentro da lombada fica à vista por cima dela: impressão só por fora, usar ondulado branco ou kraft)'
        elif a['panel'] == 'B':
            a['nota'] = 'face de BAIXO (externa); dados do lote'
    side = Polygon(pc.panels['PE'].pts)
    pc.checks = [c for c in pc.checks if not c[0].startswith('planificado')]
    pc.checks += [('frente = max(60; %g%% de A) + t/2' % pf, Hf, max(60.0, pf / 100.0 * A) + t / 2, 0.01),
                  ('lateral na frente = altura da frente (encontra a borda da frente)', R(side.intersection(Polygon(rect(-Hw - 5, 0, 0, 0.05))).bounds[0] * -1), Hf, 1.0),
                  ('patamar da lombada >= aba de cola + 10 mm', p >= g + 10.0, True, 0),
                  ('lateral na lombada = altura da lombada (a aba de cola da lombada cola inteira)', R(-side.intersection(Polygon(rect(-Hw - 5, By - g - 0.05, 0, By))).bounds[0]), Hw, 0.01),
                  ('planificado Y = L + t + lombada + frente', pc.bounds()[3] - pc.bounds()[1], By + Hw + Hf, 0.01)]
    ang = math.degrees(math.atan2(Hw - Hf, By - p))
    st.params['frente_mm'] = Hf
    st.params['rampa_graus'] = R(ang)
    st.params['etiqueta_lombada_mm'] = '%.0f x %.0f (largura x altura)' % (Bx - 2 * t - 12.0, y_et_hi - y_et_lo)
    st.params['furo_centro_mm'] = R(yc - By) if yc is not None else None
    st.params['aviso'] = 'Porta-revista: onda E (1,5 mm) segura revistas e pastas A4 em pé; para catálogos pesados ou A > 320 use onda B (obrigatória) (3 mm).'
    st.params['ficha_faca'] = ('vinco: %s; quina de cima da lombada R 3, quina da rampa R 15; onda PARALELA aos vincos da lombada e da frente (fica na vertical nas 2 laterais, as paredes grandes)'
                               % ('régua de ondulado 3 pt, canal ~3 mm (onda E) / ~5-6 mm (onda B)' if ond else 'régua 2 pt, canal = régua + 1,5 t'))
    pc.cotas_h = [(-Hw, 0, '%g' % Hw), (0, Bx, '%g' % Bx), (Bx, Bx + Hw, '%g' % Hw)]
    pc.cotas_v = [(-Hf, 0, '%g' % Hf), (0, By, '%g' % By), (By, By + Hw, '%g' % Hw)]
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
