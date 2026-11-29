# -*- coding: utf-8 -*-
"""E0077 - Cestinha com alca (caixa cesta de festa / basket box): bandeja de 4 cantos colados com as 2 paredes laterais
subindo numa alca de cartao que se encontra por cima e cola no meio (sobreposicao). Lembrancinha, doces, Pascoa, kit.
C x L x A = medida INTERNA da cesta (C = entre as paredes da alca). Alca: altura livre acima da borda = alca (mm, 'auto').
Cartao duplex/triplex 300 a 400 g.
fecho=cola (pontas da alca coladas) | trava (SEM COLA: a ponta de baixo tem lingueta com orelhas que sobe pela fenda da ponta de cima).
Uso: python E0077_cestinha_alca.py C L A [t] [--var alca=auto|<mm>] [--var fecho=cola|trava]"""
import math
from shapely.geometry import Polygon, box as sbox
from molderto import Structure, Piece, R, rect, rrect, fillet, cli
from molderto_pecas import bandeja, cola_recuada

CODE, SLUG = 'E0077', 'cestinha_alca'
NKANG = -90.0   # pescoco sobe para o lado da AD (cabeca por cima)
SIZES = [(70, 70, 50), (100, 80, 60), (150, 100, 70)]


def build(C, L, A, t=0.4, alca='auto', fecho='cola'):
    assert fecho in ('cola', 'trava'), 'fecho = cola ou trava'
    trava = fecho == 'trava'
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert 50 <= C <= 200 and 50 <= L <= 160 and 30 <= A <= 120, 'C 50 a 200, L 50 a 160, A 30 a 120 mm (cesta maior: planificado não cabe na faca de cartucho e a alça de cartão não aguenta)'
    assert 0.3 <= t <= 0.7, 'espessura 0,3 a 0,7 mm (cartao 250 a 450 g)'
    st = Structure(CODE, SLUG, 'Cestinha com alça' + (' (alça com trava)' if trava else ' (caixa cesta)'), 'Basket box with handle' + (' (handle lock)' if trava else ''), 'Caixa surpresa',
                   'cesta de cartão: bandeja colada de 4 cantos (ECMA B) + alça integrada às 2 laterais, colada por sobreposição no meio',
                   {'C': C, 'L': L, 'A': A}, t, 'Cartão duplex/triplex 300 a 400 g (até C 150: 300 g; acima: 350 a 400 g)', {'alca': alca, 'fecho': fecho},
                   ['Vincar todas as linhas azuis.',
                    'Levantar as 4 paredes e colar as 4 abas de canto (lado impresso) por dentro das laterais.',
                                        'Passar cola na faixa verde da ponta da alça (lado impresso) e encostar a outra ponta por cima, sobrepondo OVmm. Segurar 30 s.',
                    'Encher com os doces/lembrancinhas (pode amarrar fita no meio da alça).'])
    pc = Piece('cesta', 'Cesta', 'Basket')
    st.montagem.insert(2, 'Dobrar as 2 pontas da alça para dentro no vinco de cima.')
    Bx, By, Hw, g = bandeja(pc, C, L, A, t, up_paredes=(0, 0, -1), nome_base=('Fundo (por baixo)', 'Base (underside)'))
    Ha = R(min(max(35.0, 0.5 * Bx), 80.0)) if alca == 'auto' else R(float(alca))
    assert 25 <= Ha <= 200, 'alça: altura livre 25 a 200 mm'
    wa = R(min(max(22.0 if trava else 18.0, 0.3 * By), 30.0))          # largura da alça (trava: >= 22 para as faixas ao lado da fenda)
    ov = R(min(max(25.0, 0.3 * Bx), 45.0))          # sobreposição colada no meio
    st.montagem = [m.replace('OVmm', '%g mm' % ov) for m in st.montagem]
    rr = R(min(10.0, 0.5 * (By - wa) - 1, Hw - 3))  # raio da curva onde a parede vira alça
    assert By - wa >= 8, 'cesta estreita demais para a alça'
    yc = By / 2.0; ya, yb = R(yc - wa / 2), R(yc + wa / 2)
    half = R(Bx / 2.0 + ov / 2.0)
    for wid, sg, extra in (('PE', -1, 0.0), ('PD', 1, t)):
        x0 = 0.0 if wid == 'PE' else Bx
        hv = R(Hw + Ha + extra)                      # a ponta da direita fica por cima (1 espessura acima)
        loc = [(0, 0), (0, By), (Hw, By), (Hw, yb), (hv, yb), (hv, ya), (Hw, ya), (Hw, 0)]   # (altura, y)
        # curvas concavas parede -> alca (R rr) e cantos externos da parede R 2
        pts = fillet(loc, {2: 2.0, 3: rr, 6: rr, 7: 2.0})
        pts = [(R(x0 + sg * a), R(b)) for a, b in pts]
        if sg < 0: pts = pts[::-1]
        pc.panels[wid].pts = pts
        pc.panels[wid].cover = [(R(x0 + sg * a), R(b)) for a, b in ([(0, 0), (Hw, 0), (Hw, By), (0, By)] if sg > 0 else [(0, 0), (0, By), (Hw, By), (Hw, 0)])]
        xh = R(x0 + sg * hv)
        top = fillet([(0, ya), (half, ya), (half, yb), (0, yb)], {1: 4.0, 2: 4.0})
        tp = [(R(xh + sg * a), R(b)) for a, b in top]
        if sg < 0: tp = tp[::-1]
        aid = 'A' + wid[1]
        pc.add(aid, 'Alça (ponta)', 'Handle (top)', 'alca', tp, wid, [(xh, ya), (xh, yb)], 90)
    if not trava:
        # cola: ponta da alca que sai da parede x<0 (PE na faca) recebe cola no lado impresso, a outra pousa por cima
        gE = pc.panels['AE']
        xh = min(x for x, y in gE.pts)
        zona = sbox(xh - 1, ya - 1, R(xh + ov - 1.0), yb + 1)
        gp = Polygon(gE.pts).intersection(zona).buffer(-1.5)
        gpts = [(R(x), R(y)) for x, y in gp.exterior.coords[:-1]]
        pc.glue.append({'panel': 'AE', 'target': 'AD', 'poly': gpts, 'lado': 'frente', 'nota': 'cola no lado impresso da ponta da alça; a outra ponta pousa por cima'})
        pc.no_art.append({'poly': gpts, 'motivo': 'cola', 'tipo': 'proibido'})
    else:
        # trava: AE (ponta de baixo) termina numa lingueta com orelhas que sobe pela fenda da AD (ponta de cima) no meio da alca
        wn = R(max(10.0, 0.45 * wa)); eo = 2.0; hs = 1.0          # (banca corte/vinco) pescoco max(10; 0,45 wa), orelha 2,0 (trava 1,5/lado), fenda 2,0 mm
        assert (wa - wn - 1) / 2 >= 4.0, 'alça estreita demais para a trava'
        a_s = R(half - ov / 2.0)                       # centro da alca (posicao da fenda), medido da dobradica da ponta
        hl = R(half - a_s)                              # cabeca alem da fenda = ov/2
        assert hl >= 11.0, 'sobreposição curta para a lingueta'
        xE0 = R(-(Hw + Ha))
        yc_ = (ya + yb) / 2.0
        sh = 1.6                                        # (banca vinco) ombro reto a hs + t + 0,4 ~ 1,6 mm do centro da fenda
        mp = lambda loc: [(R(xE0 - a), R(yc_ + b)) for a, b in loc][::-1]
        # corpo da ponta AE ate a - t (raiz do pescoco R 1,0)
        body = [(0, -wa / 2), (a_s - 4.0, -wa / 2), (a_s - 2.0, -wn / 2), (a_s - t, -wn / 2), (a_s - t, wn / 2), (a_s - 2.0, wn / 2), (a_s - 4.0, wa / 2), (0, wa / 2)]
        body = fillet(body, {1: 2.0, 2: 1.0, 5: 1.0, 6: 2.0})
        pc.panels['AE'].pts = mp(body)
        # pescoco (atravessa a fenda: sobe 2t) e cabeca (deita por cima da AD) - sem vinco (vincos paralelos a < 3,5 mm nao funcionam): o cartao curva sozinho
        nkl = [(a_s - t, -wn / 2), (a_s + t, -wn / 2), (a_s + t, wn / 2), (a_s - t, wn / 2)]
        hd = [(a_s + t, -wn / 2), (a_s + sh, -wn / 2), (a_s + sh, -wn / 2 - eo), (half - 3.0, -wn / 2 - eo), (half, -wn / 2 + 1.0), (half, wn / 2 - 1.0),
              (half - 3.0, wn / 2 + eo), (a_s + sh, wn / 2 + eo), (a_s + sh, wn / 2), (a_s + t, wn / 2)]
        hd = fillet(hd, {1: 0.3, 2: 0.5, 3: 1.0, 4: 1.0, 5: 1.0, 6: 1.0, 7: 0.5, 8: 0.3})
        ax1 = [(R(xE0 - (a_s - t)), R(yc_ - wn / 2)), (R(xE0 - (a_s - t)), R(yc_ + wn / 2))]
        ax2 = [(R(xE0 - (a_s + t)), R(yc_ - wn / 2)), (R(xE0 - (a_s + t)), R(yc_ + wn / 2))]
        n1 = pc.add('NK', 'Pescoço da lingueta', 'Tongue neck', 'tab', mp(nkl), 'AE', ax1, NKANG)
        n2 = pc.add('HD', 'Cabeça da lingueta', 'Tongue head', 'alca', mp(hd), 'NK', ax2, -NKANG)
        n1.macio = True; n2.macio = True
        # fenda na AD no centro da alca
        xD0 = R(Bx + Hw + Ha + t)
        xs_ = R(xD0 + a_s)
        sl = rrect(R(xs_ - hs), R(yc_ - wn / 2 - 0.5), R(xs_ + hs), R(yc_ + wn / 2 + 0.5), hs)
        pc.extra_cuts.append({'pts': sl, 'closed': True, 'nome': 'fenda da trava da alça'})
        pc.no_art.append({'poly': sl, 'motivo': 'fenda da trava da alça', 'tipo': 'proibido'})
        # arte: parte da AE coberta pela AD; pescoco sem arte; zona da AD coberta pela cabeca
        cob = [(R(xE0 - (half - ov) - 0.0), R(ya)), (R(xE0 - (a_s - t)), R(ya)), (R(xE0 - (a_s - t)), R(yb)), (R(xE0 - (half - ov)), R(yb))]
        cob = [(x, y) for x, y in Polygon(cob).intersection(Polygon(pc.panels['AE'].pts)).exterior.coords[:-1]]
        pc.no_art.append({'poly': cob, 'motivo': 'ponta de baixo da alça coberta pela ponta de cima (só cor)', 'tipo': 'escondido_aceita_sangria'})
        pc.no_art.append({'poly': pc.panels['NK'].pts, 'motivo': 'pescoço da lingueta (passa pela fenda)', 'tipo': 'proibido'})
        zh = rect(R(xs_ - hl), R(yc_ - wn / 2 - eo - 0.5), R(xs_ + hs), R(yc_ + wn / 2 + eo + 0.5))
        pc.no_art.append({'poly': zh, 'motivo': 'coberto pela cabeça da lingueta (só cor, sem logo/texto)', 'tipo': 'evitar_texto'})
        pc.art.append({'panel': 'HD', 'up3d': (0, 1, 0), 'principal': False, 'nota': 'cabeça da lingueta: fica à vista por cima da alça (lado impresso); só cor/padrão'})
        st.montagem = [m for m in st.montagem if 'faixa verde' not in m]
        st.montagem.insert(3, 'Cruzar as 2 pontas no meio: a ponta com a LINGUETA fica por baixo; pré-curvar a lingueta com o dedo e passá-la de baixo para cima pela fenda da outra ponta até as 2 orelhas passarem (clique). A cabeça da lingueta deita por cima. SEM COLA (para abrir: apertar as orelhas e puxar de volta).')
        st.montagem[1] = st.montagem[1]   # abas de canto continuam coladas (corpo da cesta)
        pc.checks += [('orelhas passam da fenda (trava por lado >= 1,5 mm)', eo - 0.5 >= 1.5, True, 0),
                      ('faixas da alça ao lado da fenda >= 4 mm', (wa - wn - 1) / 2 >= 4.0, True, 0),
                      ('fenda no centro da alça (cabeça = sobreposição/2)', hl, ov / 2.0, 0.01)]
        st.params['trava_alca'] = {'lingueta_mm': wn, 'fenda_mm': R(wn + 1), 'orelha_mm': eo}
    zc = -(Hw + Ha)
    pc.box = {'bbox': (0, Bx, 0, By, R(zc - t - 0.5), 0), 'bbox_cobertura': (0, Bx, 0, By, -Hw, 0),
              'faces': ['z1', 'x0', 'x1', 'y0', 'y1'], 'planos_extra': {'z_alca': (2, zc)}}
    if trava: pc.box['planos_extra']['z_cabeca'] = (2, R(zc - 2 * t))
    for a in pc.art:
        if a['panel'] == 'PF': a['principal'] = True; a['nota'] = 'parede da frente (logo / nome do aniversariante)'
        elif a['panel'] in ('PE', 'PD'): a['nota'] = 'lateral + alça (texto na parte de baixo, de pé)'
    pc.art.append({'panel': 'AD', 'up3d': (0, 1, 0), 'principal': False, 'nota': 'topo da alça (ponta de cima): texto ao longo da alça, lido de quem olha a Frente'})
    pc.art.append({'panel': 'AE', 'up3d': (0, 1, 0), 'principal': False, 'nota': ('ponta de baixo da alça: fica a vista fora da sobreposição; a parte sob a AD só cor' if trava else 'ponta de baixo da alça: fica a vista fora da sobreposição (faixa contínua com AD); a área sob AD é cola')})
    pc.checks = [c for c in pc.checks if not c[0].startswith('planificado')]
    pc.checks += [('alça: as 2 pontas se sobrepõem no meio (mm)', 2 * half - Bx, ov, 0.01),
                  ('largura da alça', wa, min(max(22.0 if trava else 18.0, 0.3 * By), 30.0), 0.01),
                  ('ponta de cima 1 espessura acima (pousa sobre a outra)', R(max(x for x, y in pc.panels['PD'].pts) - Bx - (Hw + Ha)), t, 0.01)]
    st.params['alca_mm'] = Ha
    st.params['ficha_faca'] = 'curva parede-alça R %g (não rasga ao carregar); vinco da ponta da alça 2 pt (1,5 pt em cartão <= 300 g), canal = régua + 1,5 t; fibra do cartão no sentido de C; conteúdo leve (doces, lembrancinhas)' % rr
    assert pc.bounds()[2] - pc.bounds()[0] <= 1000.0, 'planificado passa de 1000 mm (não cabe em faca de cartucho 72x102): diminua C ou a alça'
    pc.cotas_h = [(R(-(Hw + Ha + half)), R(-(Hw + Ha)), '%g' % half), (R(-(Hw + Ha)), -Hw, '%g' % Ha), (-Hw, 0, '%g' % Hw), (0, Bx, '%g' % Bx), (Bx, Bx + Hw, '%g' % Hw)]
    pc.cotas_v = [(-Hw, 0, '%g' % Hw), (0, By, '%g' % By), (By, By + Hw, '%g' % Hw)]
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
