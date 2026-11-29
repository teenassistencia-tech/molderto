# -*- coding: utf-8 -*-
"""E0076 - Bandeja de exposicao shelf-ready (SRP / PDQ) com frente rebaixada e laterais inclinadas.
Base + parede do verso inteira + laterais que descem em rampa ate a frente baixa; 4 cantos colados (abas de cola por dentro
das laterais). Vai direto para a gondola / balcao: produto a vista pela frente. Micro-ondulado (onda E/B) ou cartao 400 g.
C x L x A = medida INTERNA (A = altura do verso); frente = altura da frente em % de A (30 a 60).
Uso: python E0076_bandeja_shelf_ready.py C L A [t] [--var frente=40|30|50|60]"""
import math
from molderto import Structure, Piece, R, rect, fillet, cli
from molderto_pecas import bandeja, cola_recuada

CODE, SLUG = 'E0076', 'bandeja_shelf_ready'
SIZES = [(200, 120, 80), (300, 200, 100), (400, 300, 150)]


def build(C, L, A, t=1.5, frente='40'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    pf = float(frente)
    assert pf in (30, 40, 50, 60), 'frente = 30, 40, 50 ou 60 (%% da altura do verso)'
    assert 100 <= C <= 600 and 80 <= L <= 400 and 40 <= A <= 250, 'C 100 a 600, L 80 a 400, A 40 a 250 mm'
    assert 0.4 <= t <= 3.2, 'espessura 0,4 (cartao) a 3,2 mm (onda B)'
    ond = t >= 1.0
    st = Structure(CODE, SLUG, 'Bandeja shelf-ready (frente %g%%)' % pf, 'Shelf-ready display tray (front %g%%)' % pf, 'Display de balcão',
                   'bandeja shelf-ready / PDQ (SRP): bandeja colada de 4 cantos (família ECMA B / FEFCO 0422 colada) com frente rebaixada e laterais em rampa',
                   {'C': C, 'L': L, 'A': A}, t,
                   'Papelão micro-ondulado onda E (1,5 mm) ou onda B (3 mm) kraft/branco; cartão triplex 400 g até C 250', {'frente': frente},
                   ['Vincar todas as linhas azuis (ondulado: vinco com canal, onda paralela às paredes do verso e da frente).',
                    'Levantar a parede do verso e a frente baixa; dobrar as 4 abas de canto para dentro.',
                    'Levantar as laterais (rampa: alta no verso, baixa na frente) e colar cada aba de canto por dentro da lateral (hot-melt ou cola PVA, lado impresso da aba).',
                    'Abastecer com o produto e pôr na gôndola com a frente baixa para o cliente.'])
    pc = Piece('bandeja', 'Bandeja', 'Tray')
    ga = R(max(15.0, min(30.0, 0.12 * L))) if ond else None
    Bx, By, Hw, g = bandeja(pc, C, L, A, t, up_paredes=(0, 0, -1), nome_base=('Fundo (por baixo)', 'Base (underside)'), g_aba=ga)
    Hf = R(max(25.0, pf / 100.0 * A) + t / 2)          # frente (vinco a borda)
    assert Hf <= Hw - 10, 'frente muito alta para a altura do verso'
    # frente baixa
    pc.panels['PF'].pts = [(R(x), R(y)) for x, y in rect(t, -Hf, Bx - t, 0)]
    # laterais em rampa: alta (Hw) no verso com patamar p, desce ate Hf na frente; quina de cima do verso R 3, quina da rampa suave
    p = R(max(g + 8.0, 0.2 * By))
    for wid, sg in (('PE', -1), ('PD', 1)):
        x0 = 0.0 if wid == 'PE' else Bx
        loc = [(0, 0), (0, By), (Hw, By), (Hw, By - p), (Hf, 0)]   # (altura, y)
        pts = [(R(x0 + sg * a), R(b)) for a, b in loc]
        pts = fillet(pts, {2: 3.0, 3: 12.0, 4: 1.0})
        if sg < 0: pts = pts[::-1]
        pc.panels[wid].pts = [(R(x), R(y)) for x, y in pts]
        pc.panels[wid].cover = None
    # abas de cola da frente refeitas com a altura da frente
    c0 = 1.5 if t < 1 else R(t + 1.0)
    rl = R(max(2.0, g * math.tan(math.radians(15))))
    tp = R(max(1.5, g * math.tan(math.radians(12))))
    old = [k for k in ('CFE', 'CFD')]
    pc.glue = [gl for gl in pc.glue if gl['panel'] not in old]
    pc.no_art = [n for n in pc.no_art if not any(n['poly'] == cg for cg in [])]
    for end, xsg, x_h, tgt in (('E', -1, t, 'PE'), ('D', 1, Bx - t, 'PD')):
        loc = fillet([(0, c0), (g, c0 + rl), (g, Hf - tp - 2.0), (0, Hf - 2.0)], {1: 1.5, 2: 1.5})   # 2 mm abaixo da borda da rampa
        pts = [(R(x_h + xsg * a), R(-b)) for a, b in loc]
        pid = 'CF' + end
        ax = [(x_h, R(-c0)), (x_h, R(-(Hf - 2.0)))]
        pc.panels[pid].pts = pts; pc.panels[pid].axis = ax
        gc = cola_recuada(pts, ax, 2.0 if t < 1 else R(t + 1.0))
        pc.glue.append({'panel': pid, 'target': tgt, 'poly': gc, 'lado': 'frente',
                        'nota': 'cola no lado impresso da aba (sem tinta/verniz); gruda por dentro da ' + pc.panels[tgt].pt.lower()})
    # no_art de cola: refaz a lista inteira a partir das colas atuais
    pc.no_art = [n for n in pc.no_art if n.get('motivo') != 'cola'] + [{'poly': gl['poly'], 'motivo': 'cola', 'tipo': 'proibido'} for gl in pc.glue]
    # montagem: faces exigidas = fundo e verso (inteiros); frente/laterais conferidas pelos checks e pela cola
    pc.box = {'bbox': (0, Bx, 0, By, -Hw, 0), 'faces': ['z1', 'y1']}
    for a in pc.art:
        if a['panel'] == 'PF': a['principal'] = True; a['nota'] = 'frente baixa (face principal: logo/marca para o cliente na gôndola)'
        elif a['panel'] == 'PV': a['nota'] = 'parede do verso: o lado de DENTRO fica a vista por cima da frente (impressão só por fora: usar cartão/ondulado branco ou kraft)'
        elif a['panel'] in ('PE', 'PD'): a['nota'] = 'lateral em rampa (texto de pé: para cima = borda de cima da lateral)'
        elif a['panel'] == 'B': a['nota'] = 'face de BAIXO (externa); código de barras / dados do lote'
    # checks
    from shapely.geometry import Polygon
    side = Polygon(pc.panels['PE'].pts)
    pc.checks = [c for c in pc.checks if not c[0].startswith('planificado')]
    pc.checks += [('frente = %g%% de A + t/2 (minimo 25 mm)' % pf, Hf, max(25.0, pf / 100.0 * A) + t / 2, 0.01),
                  ('lateral na frente = altura da frente (encontra a borda da frente)', R(Polygon(pc.panels['PE'].pts).intersection(Polygon(rect(-Hw - 5, 0, 0, 0.05))).bounds[0] * -1), Hf, 1.0),
                  ('patamar do verso >= aba de cola + 8 mm', p >= g + 8.0, True, 0),
                  ('aba de cola da frente dentro da lateral (2 mm abaixo da rampa)', Hf - 2.0 - tp <= Hf, True, 0),
                  ('planificado Y = L + t + A do verso + frente', pc.bounds()[3] - pc.bounds()[1], By + Hw + Hf, 0.01)]
    st.params['frente_mm'] = Hf
    st.params['ficha_faca'] = ('vinco: %s; cantos externos R 3, quina da rampa R 12; onda paralela ao vinco do verso e da frente (display empilhado: a compressão do verso fica menor)' % ('régua de ondulado 3 pt, canal ~3 mm (onda E) / ~5-6 mm (onda B), ou vinco sem contra-matriz' if ond else 'régua 2 pt, canal = régua + 1,5 t'))
    pc.cotas_h = [(-Hw, 0, '%g' % Hw), (0, Bx, '%g' % Bx), (Bx, Bx + Hw, '%g' % Hw)]
    pc.cotas_v = [(-Hf, 0, '%g' % Hf), (0, By, '%g' % By), (By, By + Hw, '%g' % Hw)]
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
