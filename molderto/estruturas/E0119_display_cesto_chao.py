# -*- coding: utf-8 -*-
"""E0119 - Display cesto de chao (dump bin) de papelao ondulado com testeira dupla.
Corpo colado de 4 paredes (base FEFCO 0200 / E0015: abas so no fundo, topo aberto) com:
- Verso alto que continua acima da borda como TESTEIRA; a testeira dobra 180 graus para DENTRO por cima e desce colada
  na face interna do Verso: fica dupla (mais rigida) e a face impressa da dobra fica virada PARA O CLIENTE (frente).
- Frente rebaixada (produto a vista e a mao) e laterais em rampa (altas atras, baixas na frente).
C x L x A = medida INTERNA (A = altura das laterais junto ao Verso). Onda C 4 mm (padrao) ou BC 7 mm acima de 60 kg.
Uso: python E0119_display_cesto_chao.py C L A [t] [--var frente=50|40|60|70] [--var testeira=dupla|nao] [--var alt_testeira=auto|mm]
     [--var fundo=encontro|sobrepostas]"""
import math
from molderto import Structure, R, rect, fillet, cli
from molderto_rsc import rsc, CAMADAS
from molderto_pecas import cola_recuada

CODE, SLUG = 'E0119', 'display_cesto_chao'
SIZES = [(300, 300, 350), (400, 400, 500), (560, 400, 600)]


def build(C, L, A, t=4.0, frente='50', testeira='dupla', alt_testeira='auto', fundo='encontro'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    pf = float(frente)
    assert pf in (40, 50, 60, 70), 'frente = 40, 50, 60 ou 70 (% da altura A)'
    assert testeira in ('dupla', 'nao'), 'testeira = dupla ou nao'
    assert fundo in ('encontro', 'sobrepostas'), 'fundo = encontro ou sobrepostas'
    assert 250 <= C <= 700 and 200 <= L <= 500 and 250 <= A <= 800 and L <= C, 'C 250 a 700, L 200 a 500 (L <= C), A 250 a 800 mm'
    assert 2.5 <= t <= 8.0, 'espessura 2,5 (onda B) a 8 mm (onda BC)'
    pc, m = rsc(C, L, A, t, topo='nenhuma', fundo=fundo)
    assert m['G'] + 2 * m['Wc'] + 2 * m['Wl'] - t <= 2050, 'peça planificada passa de 2,05 m (mesa plana usual): reduza C + L (C + L <= ~1000 mm)'
    Wc, Wl, Hh, G, s = m['Wc'], m['Wl'], m['Hh'], m['G'], m['s']
    x = [0, Wc, Wc + Wl, 2 * Wc + Wl, 2 * Wc + 2 * Wl - t]
    Hf = R(max(120.0, pf / 100.0 * A) + t / 2)          # frente: vinco do fundo a borda
    assert Hf <= Hh - 60, 'frente muito alta para a altura A'
    if alt_testeira == 'auto':
        Hc = R(max(100.0, min(300.0, 0.4 * A)))
    else:
        Hc = R(float(alt_testeira))
        assert 80 <= Hc <= 0.6 * A, 'altura da testeira 80 mm a 60% de A'
    tem_t = testeira == 'dupla'
    p = R(max(G + 10.0, 0.15 * Wl))                      # (banca corte) patamar reto junto ao Verso >= emenda + 10
    fr = 17.0                                            # (banca vinco/corte) trecho reto na altura da frente: canto da ponta do vinco a 180 graus
    ra = 4.0                                             # (banca corte) alivio 45 graus no canto Verso/topo da lateral (vinco para 4 mm antes)
    Rt = 8.0                                             # raio dos cantos de cima da testeira
    st = Structure(CODE, SLUG, 'Display cesto de chão (dump bin, frente %g%%)' % pf, 'Floor dump bin display (front %g%%)' % pf, 'Display de balcão',
                   'dump bin / display cesto de chão (POP): corpo colado de 4 paredes de papelão ondulado com fundo de abas (FEFCO 0200 invertida, E0015), frente rebaixada, laterais em rampa e testeira dupla dobrada para dentro',
                   {'C': C, 'L': L, 'A': A}, t,
                   'Papelão ondulado onda C (4 mm) kraft ou branco; onda BC (7 mm) para carga acima de 25 kg ou A acima de 600 mm', {'frente': frente, 'testeira': testeira, 'alt_testeira': alt_testeira, 'fundo': fundo},
                   ['Vincar todas as linhas azuis (vinco de ondulado com canal). Onda VERTICAL na faca (paralela aos vincos das paredes): a parede aguenta mais peso empilhado.',
                    ] + (['FÁBRICA (1º): dobrar a testeira 180° para DENTRO no vinco duplo (régua dupla, canal único) e colar o lado sem impressão na face interna do Verso. A arte da testeira fica virada para o cliente.'] if tem_t else []) +
                   ['FÁBRICA (%s): dobrar o corpo achatado nos vincos Lateral esq.|Frente e Verso|emenda e colar (PVA/hot-melt) ou grampear a aba de emenda por DENTRO da Lateral direita. A testeira fica achatada sem cruzar nenhuma dobra.' % ('2º' if tem_t else '1º')] +
                   ['Armar: abrir o corpo, dobrar as 2 abas menores do fundo e depois as 2 maiores; fechar com fita adesiva larga em H (ou cola nas maiores).',
                    'Pôr no chão com a frente baixa para o corredor; abastecer com o produto solto (promoção, pelúcia, bola, salgadinho).',
                    'Carga: até ~10 kg em onda C só com fita; ACIMA de 10 kg é OBRIGATÓRIO o fundo falso (chapa solta de ondulado C x L) por dentro; acima de 25 kg use onda BC + fundo falso.'] +
                   ([] if tem_t else ['ATENÇÃO testeira simples: quem olha de frente vê o lado de DENTRO (sem impressão, papelão cru) da testeira; a arte dela fica nas costas. Para a testeira mostrar arte ao cliente, use testeira=dupla.']))
    # ---------- verso alto com testeira ----------
    w = R(max(1.25 * t, 5.0))                    # (banca corte/vinco) faixa da dobra 180: vinco duplo com régua dupla em CANAL ÚNICO
    yd1 = R(Hh + Hc)                             # vinco de cima do Verso
    yd2 = R(yd1 + w)                             # vinco da dobra interna
    Lt = R(Hc - (t + 2.0))                       # (banca vinco) dobra interna termina t + 2 acima da borda das laterais
    yV = R(yd2 + Lt) if tem_t else yd1           # topo do Verso planificado
    if tem_t:
        pc.panels['V'].pts = [(R(a), R(b)) for a, b in rect(0, 0, Wc, yd1)]
        pc.add('TD', 'Topo da testeira (dobra)', 'Header top (fold)', 'flap', rect(0, yd1, Wc, yd2), 'V', [(0, yd1), (Wc, yd1)], 90)
        pts = fillet([(0, yd2), (Wc, yd2), (Wc, yV), (0, yV)], {2: Rt, 3: Rt})
        pc.add('TI', 'Testeira (dobra interna) – ARTE DE CABEÇA PARA BAIXO', 'Header (inner fold) – ART UPSIDE DOWN', 'face', pts, 'TD', [(0, yd2), (Wc, yd2)], 90)
        gc = cola_recuada([(R(5.0), yd2), (R(Wc - 5.0), yd2), (R(Wc - 5.0), R(yV - 15)), (R(5.0), R(yV - 15))], [(R(5.0), yd2), (R(Wc - 5.0), yd2)], R(t + 4.0))
        pc.glue.append({'panel': 'TI', 'target': 'V', 'poly': gc, 'lado': 'verso',
                        'nota': 'cola (PVA/hot-melt) no lado SEM impressão da testeira; gruda na face interna do Verso (dobrada e colada na fábrica)',
                        'peca_alvo': 'caixa', 'conferido_por': 'checks da E0119 (faixa w = t + ate 1,5 mm: o miolo da onda assenta na colagem)'})
        pc.so_cor.append('TD')
    else:
        pts = fillet([(0, 0), (Wc, 0), (Wc, yd1), (0, yd1)], {2: Rt, 3: Rt})
        pc.panels['V'].pts = [(R(a), R(b)) for a, b in pts]
    # ---------- emenda (banca corte/vinco): comeca a t + 2 do vinco do fundo, chanfro ~15 graus ----------
    ya = R(t + 2.0); yb = R(Hh - 2.0); ch = R(G * math.tan(math.radians(15)))
    gp = [(0, ya), (-G, R(ya + ch)), (-G, R(yb - ch)), (0, yb)]
    pc.panels['COLA'].pts = [(R(a), R(b)) for a, b in gp]; pc.panels['COLA'].axis = [(0, ya), (0, yb)]
    gce = cola_recuada(gp, [(0, ya), (0, yb)], R(t + 1.0))
    old = [g for g in pc.glue if g['panel'] == 'COLA'][0]['poly']
    for g in pc.glue:
        if g['panel'] == 'COLA': g['poly'] = gce
    for n in pc.no_art:
        if n['poly'] == old: n['poly'] = gce
    # ---------- frente rebaixada ----------
    pc.panels['F'].pts = [(R(a), R(b)) for a, b in rect(x[2], 0, x[3], Hf)]
    pc.panels['F'].axis = [(x[2], 0), (x[2], Hf)]
    pc.panels['LD'].axis = [(x[3], 0), (x[3], Hf)]
    # ---------- laterais em rampa ----------
    # LE: lado do Verso em x[1] (alto), lado da Frente em x[2] (baixo). LD: Frente em x[3] (baixo), emenda/Verso em x[4] (alto)
    pc.panels['LE'].pts = [(R(a), R(b)) for a, b in fillet([(x[1], 0), (x[2], 0), (x[2], Hf), (x[2] - fr, Hf), (x[1] + p, Hh), (x[1] + ra, Hh), (x[1], Hh - ra)], {3: 15.0, 4: 15.0})]
    pc.panels['LE'].axis = [(x[1], 0), (x[1], R(Hh - ra))]
    pc.panels['LD'].pts = [(R(a), R(b)) for a, b in fillet([(x[3], 0), (x[4], 0), (x[4], Hh), (x[4] - p, Hh), (x[3] + fr, Hf), (x[3], Hf)], {3: 15.0, 4: 15.0})]
    # ---------- arte ----------
    pc.art = []
    pc.art.append({'panel': 'F', 'up3d': (0, 1, 0), 'principal': not tem_t, 'nota': 'frente baixa: preço/oferta e marca (de pé, para o corredor)'})
    pc.art.append({'panel': 'LE', 'up3d': (0, 1, 0), 'principal': False, 'nota': 'lateral em rampa (texto de pé; a borda de cima é inclinada: usar a área segura)'})
    pc.art.append({'panel': 'LD', 'up3d': (0, 1, 0), 'principal': False, 'nota': 'lateral em rampa (texto de pé; a borda de cima é inclinada: usar a área segura)'})
    pc.art.append({'panel': 'V', 'up3d': (0, 1, 0), 'principal': False,
                   'nota': 'costas do display (por fora, viradas para trás); a linha guia_arte_verso_mm marca a borda das laterais: acima dela é o verso da testeira' if tem_t else 'Verso + testeira simples: a arte da testeira fica nas COSTAS (por fora); para a testeira olhar para o cliente use testeira=dupla'})
    if tem_t:
        pc.art.append({'panel': 'TI', 'up3d': (0, 1, 0), 'principal': True,
                       'nota': 'TESTEIRA (face principal): fica virada para o cliente, acima da boca do cesto. Na faca plana a arte sai de CABEÇA PARA BAIXO (dobra 180°); o 3D/editor gira sozinho'})
    # ---------- caixa / teste ----------
    yT = yd1
    pc.box = {'bbox': (0, Wc, 0, yT, -Wl, 0), 'faces': ['z1', 'y0']}
    if tem_t: pc.box['planos_extra'] = {'z_testeira': (2, -w)}   # dobra interna: 2a camada do Verso (por dentro)
    pc.checks = [c for c in pc.checks if not c[0].startswith('altura planificada')]
    hB = max(m['alt']['B'])
    pc.checks += [('frente = %g%% de A + t/2 (mínimo 120 mm)' % pf, Hf, max(120.0, pf / 100.0 * A) + t / 2, 0.01),
                  ('lateral junto ao Verso = altura do corpo (A + camadas do fundo x t)', Hh, A + CAMADAS[fundo] * t, 0.01),
                  ('lateral junto à Frente = altura da frente', max(y for xx, y in pc.panels['LE'].pts if abs(xx - x[2]) < 0.01), Hf, 0.01),
                  ('patamar das laterais >= emenda + 10', p >= G + 10.0, True, 0), ('emenda comeca a t + 2 do vinco do fundo', ya, t + 2.0, 0.01),
                  ('testeira acima da borda das laterais', yT - Hh, Hc, 0.01),
                  ('altura planificada = abas do fundo + corpo + testeira', pc.bounds()[3] - pc.bounds()[1], hB + (Hh + Hc + w + Hc - t - 2.0 if tem_t else Hh + Hc), 0.01)]
    if tem_t:
        f3 = pc.fold3d(); P = f3['TI'][1]
        pc.checks += [('cola da testeira: TI fica sobre o Verso (x dentro de 0..C+t)', bool(P[:, 0].min() >= -0.01 and P[:, 0].max() <= Wc + 0.01), True, 0),
                      ('cola da testeira: TI entre a borda das laterais e o topo', bool(P[:, 1].min() >= Hh and P[:, 1].max() <= yd1 + 0.01), True, 0),
                      ('cola da testeira: distancia TI-Verso - t <= 1,5 mm (miolo assenta)', R(abs(P[:, 2].mean()) - t), 1.5, 1.5),
                      ('testeira dupla: faixa da dobra 180 = max(1,25t; 5)', w, max(1.25 * t, 5.0), 0.01), ('dobra interna termina t + 2 acima das laterais', R(yd1 - Lt - Hh), t + 2.0, 0.01)]
    st.params.update({'frente_mm': Hf, 'testeira_mm': Hc, 'patamar_mm': p, 'para_cima_3d': [0, 1, 0],
                      'onda': 'C 4 mm (padrão); BC 7 mm acima de 25 kg ou A > 600',
                      'carga': 'onda C: até ~10 kg só com fita; acima de 10 kg fundo falso obrigatório; onda BC + fundo falso: até ~30 kg',
                      'interno_visivel': {'paineis': ['V', 'LE', 'LD', 'F'], 'nota': 'o lado de DENTRO do Verso (abaixo da testeira) e das laterais fica à vista do cliente por cima da frente baixa: sai sem impressão (kraft/branco do papelão); imprimir ali exige impressão frente e verso'},
                      'faixa_testeira': {'painel': 'TD', 'nota': 'faixa da dobra 180 (topo da testeira): cor única de fundo, sem imagem nem texto; as sangrias do Verso e da testeira terminam nela'},
                      'guia_arte_verso_mm': Hh,
                      'pontes': 'micro-pontes 0,5–0,8 mm, 2 a 3 por lado longo: pé das abas do fundo, emenda e lado reto das laterais; NUNCA na testeira, na rampa nem na borda da frente (ficam à vista)',
                      'chapa': 'peça planificada até 2,05 m de largura (mesa plana usual); 2-up girado 180° aproveita o vão acima da frente/rampas',
                      'ficha_faca': 'vinco de ondulado com canal (~6-7 mm onda C); testeira: VINCO DUPLO 180° com régua dupla em CANAL ÚNICO (largura ≈ faixa + canal, ~11-12 mm em onda C); alívio 45° de 4 mm no canto Verso/topo da lateral; trecho reto de ~12 mm (antes da quina R15) na ponta dos vincos da frente; A = altura interna medida sobre as abas maiores do fundo; cantos de cima da testeira R %g, quina da rampa R 15; onda vertical' % Rt})
    pc.cotas_h = [(-G, 0, '%g' % G), (0, x[1], '%g' % Wc), (x[1], x[2], '%g' % Wl), (x[2], x[3], '%g' % Wc), (x[3], x[4], '%g' % (x[4] - x[3]))]
    pc.cotas_v = [(-hB, 0, '%g' % hB), (0, Hf, '%g' % Hf), (0, Hh, '%g' % Hh), (Hh, yV, '%g' % R(yV - Hh))]
    if tem_t: pc.cotas_v += [(Hh, yd1, '%g' % Hc), (yd2, yV, '%g' % Lt)]
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
