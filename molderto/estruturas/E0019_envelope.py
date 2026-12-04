# -*- coding: utf-8 -*-
"""E0019 - Envelope (convite, cartao, carta) com abas laterais, aba de baixo colada e aba de fechar (reta ou bico).
C x A = medida do CARTAO que vai dentro; L = espessura do conteudo (0 a 5 mm). O envelope ganha 3 mm + L em cada medida.
Uso: python E0019_envelope.py C L A [t] [--var aba=reta|bico] [--var visor=nao|endereco|retangular|redondo]  (bico: cartao >= 120 mm e largura >= 1,3 x altura; quadrado so com aba reta)
(04/12 01h17) visor (janela) na Frente: endereco = janela padrao de envelope comercial (90 x 45 a 20 mm da esquerda e 15 mm de baixo, reduz em envelope pequeno);
retangular/redondo = janela central para mostrar o cartao/convite/foto. Filme (acetato, PET ou papel glassine) colado por DENTRO com 8 mm de sobra."""
import math
from shapely.geometry import Polygon
from shapely.ops import unary_union
from shapely import affinity
from molderto import Structure, Piece, R, rect, rrect, fillet, cli

CODE, SLUG = 'E0019', 'envelope'
SIZES = [(150, 1, 100), (210, 1, 100), (220, 2, 155)]


def build(C, L, A, t=0.15, aba='reta', visor='nao'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert visor in ('nao', 'endereco', 'retangular', 'redondo'), 'visor = nao, endereco, retangular ou redondo'
    assert C >= 80 and A >= 50 and 0 <= L <= 5, 'minimos: cartao 80 x 50 mm; espessura 0 a 5 mm'
    W = R(C + 3 + L); H = R(A + 3 + L)
    # (rodada 4) abas laterais menores (cabe melhor na folha) e abas somam a espessura L (cada dobra de 180 graus em volta do conteudo gasta ~L)
    ws = R((min(0.18 * W, 0.40 * H, 40.0) if aba == 'reta' else min(0.22 * W, 0.40 * H)) + L)   # abas laterais (bordas a 45 graus); + L: a lateral tambem da a volta no conteudo
    hb = R((0.62 if aba == 'reta' else 0.70) * H + L); dxb = R(0.85 * ws)   # aba de baixo (bordas mais em pe que 45 graus: cobre as laterais)
    ht = R(0.48 * H + L); dxt = R(0.85 * ws)        # aba de fechar: passa ~10% da altura sobre a aba de baixo
    e = 1.0                                          # (rodada 4, vinco) alivio: abas comecam 1 mm para fora do canto da Frente
    st = Structure(CODE, SLUG, 'Envelope (aba ' + ('reta' if aba == 'reta' else 'bico') + ')', 'Envelope (' + ('straight' if aba == 'reta' else 'pointed') + ' flap)',
                   'Envelopes', 'envelope de bolso (abas laterais + aba de baixo colada)', {'C': C, 'L': L, 'A': A, 'envelope_LxA': '%gx%g' % (W, H)}, t,
                   'Papel offset/colorplus 120 a 180 g (vegetal 90 g sem cola: usar lacre ou adesivo)', dict({'aba': aba}, **({'visor': visor} if visor != 'nao' else {})),
                   ['Vincar as 4 linhas azuis (papel acima de 120 g: vincar com regua e espatula).',
                    'Dobrar as 2 abas laterais para tras.',
                    'Passar cola nas faixas verdes das abas laterais e dobrar a aba de baixo por cima. Prensar 1 min.',
                    'Colocar o cartao (%g x %g mm)%s e fechar com a aba de cima (cola, fita dupla face, adesivo ou lacre).' % (C, A, ' encostado na Frente, na frente das abas laterais (o que deve aparecer virado para a janela)' if visor != 'nao' else '')])
    pc = Piece('envelope', 'Envelope', 'Envelope')
    pc.add('F', 'Frente (endereco)' if visor == 'nao' else 'Frente', 'Front (address)' if visor == 'nao' else 'Front', 'face', rect(0, 0, W, H))
    # abas laterais: trapezio 45 graus, ponta arredondada
    for k, x0, sg in (('LE', 0.0, -1), ('LD', W, 1)):
        pts = fillet([(x0, e), (R(x0 + sg * ws), ws), (R(x0 + sg * ws), R(H - ws)), (x0, H - e)], {1: 4.0, 2: 4.0})
        if sg > 0: pts = pts[::-1]
        pc.add(k, 'Aba lateral', 'Side flap', 'flap', pts, 'F', [(x0, e), (x0, H - e)], 180)
    bot = fillet([(e, 0), (dxb, -hb), (W - dxb, -hb), (W - e, 0)], {1: 8.0, 2: 8.0})
    pc.add('AB', 'Aba de baixo (colada)', 'Bottom flap (glued)', 'flap', bot, 'F', [(e, 0), (W - e, 0)], 180)
    if aba == 'bico':
        top = fillet([(e, H), (W - e, H), (W - dxt, R(H + 1.25 * dxt)), (R(W / 2 + 6), R(H + ht + 8)), (R(W / 2 - 6), R(H + ht + 8)), (dxt, R(H + 1.25 * dxt))],
                     {2: R(min(6.0, 0.15 * dxt)), 3: 4.0, 4: 4.0, 5: R(min(6.0, 0.15 * dxt))})   # ombros mais em pe que 45 graus: cobrem os cantos de cima
    else:
        top = fillet([(e, H), (W - e, H), (W - dxt, H + ht), (dxt, H + ht)], {2: R(min(8.0, 0.25 * dxt)), 3: R(min(8.0, 0.25 * dxt))})
    pc.add('AT', 'Aba de fechar', 'Closing flap', 'flap', top, 'F', [(e, H), (W - e, H)], 180)
    # posicao das abas fechadas (espelhadas sobre a Frente) para o teste de fechamento e para a cola
    fold = {'LE': lambda g: affinity.scale(g, -1, 1, origin=(0, 0)), 'LD': lambda g: affinity.scale(g, -1, 1, origin=(W, 0)),
            'AB': lambda g: affinity.scale(g, 1, -1, origin=(0, 0)), 'AT': lambda g: affinity.scale(g, 1, -1, origin=(0, H))}
    fechado = {k: fold[k](pc.panels[k].poly) for k in fold}
    costas = unary_union(list(fechado.values()))
    # alivio de 1 mm nos 4 cantos deixa um furinho de ~2 x 3 mm (normal em envelope); o resto das costas tem que fechar 100%
    cantos = unary_union([Polygon(rect(cx - 3.5, cy - 3.5, cx + 3.5, cy + 3.5)) for cx in (0, W) for cy in (0, H)])
    alvo = Polygon(rect(0, 0, W, H)).difference(cantos)
    cob = costas.intersection(alvo).area / alvo.area
    sem_tampa = unary_union([fechado[k] for k in ('LE', 'LD', 'AB')])
    # cola: faixa onde a aba de baixo pousa sobre a aba lateral, recuada 2 mm das bordas (no lado impresso da aba lateral)
    for k in ('LE', 'LD'):
        g = fechado[k].buffer(-3.0).intersection(fechado['AB'].buffer(-2.0)).buffer(-0.5)   # (rodada 4) 3 mm da borda livre: cola nao escorre no bolso
        g = g.difference(Polygon(rect(-1, -1, W + 1, 2.5)))           # longe do vinco de baixo
        if g.geom_type != 'Polygon': g = max(g.geoms, key=lambda q: q.area)
        gp = fold[k](g)
        pts = [(R(x), R(y)) for x, y in gp.exterior.coords[:-1]]
        pc.glue.append({'panel': k, 'target': 'AB', 'poly': pts, 'lado': 'frente', 'nota': 'cola no lado impresso da aba lateral; a aba de baixo gruda por cima'})
        pc.no_art.append({'poly': pts, 'motivo': 'cola', 'tipo': 'proibido'})
    # (rodada 4, arte) parte da aba de baixo coberta pela aba de fechar: so cor (fecho/cola cai ali)
    sob = fold['AB'](fechado['AT'].intersection(fechado['AB']))
    if not sob.is_empty:
        for gg in getattr(sob, 'geoms', [sob]):
            if gg.area > 1:
                pc.no_art.append({'poly': [(R(x), R(y)) for x, y in gg.exterior.coords[:-1]], 'motivo': 'sob a aba de fechar (so cor, sem verniz)', 'tipo': 'evitar_texto'})
    al = None; nota_f = 'frente do envelope (nome/endereco/logo)'
    if visor != 'nao':
        M = 12.0                                     # janela a >= 12 mm das bordas (8 mm de sobra do filme + 4 mm)
        if visor == 'endereco':
            # (banca r1, vinco/investigador) recuo de baixo fixo 15 mm (padrao comercial; filme a >= 7 mm do vinco da aba de baixo)
            # e janela padrao 90 x 45 a 20 mm da esquerda sempre que couber; so encolhe em envelope pequeno
            y0 = 15.0; x0 = R(min(20.0, max(M, 0.10 * W)))
            wv = R(min(90.0, 0.45 * W)); hv = R(min(45.0, H - y0 - M - 12.0 - 6.0))
            vp_ = rrect(x0, y0, x0 + wv, y0 + hv, 3.0)
            xa0, xa1, ya0, ya1 = M, R(min(W - M, max(x0 + wv, 0.55 * W))), R(y0 + hv + 6.0), R(H - M)
            nota_f = 'frente: o nome/endereco impresso no cartao aparece pela janela; logo/remetente na faixa de cima'
        else:
            mx = R(max(M + 6, 0.18 * W)); yb = R(max(M + 6, 0.16 * H)); yt = R(H - max(M + 6, 0.30 * H))
            if visor == 'retangular':
                vp_ = rrect(mx, yb, R(W - mx), yt, 3.0); top_ = yt
            else:
                rr = R(min((W - 2 * mx) / 2, (yt - yb) / 2)); cy = R((yb + yt) / 2)
                nseg = max(72, int(math.ceil(math.pi / math.acos(1 - 0.01 / rr))))      # (banca corte r1) flecha <= 0,01 mm em qualquer raio
                nseg += (-nseg) % 4                                                     # pontos em 0/90/180/270 graus (emenda da lamina)
                vp_ = [(R(W / 2 + rr * math.cos(2 * math.pi * k / nseg)), R(cy + rr * math.sin(2 * math.pi * k / nseg))) for k in range(nseg)]
                top_ = R(cy + rr)
            xa0, xa1, ya0, ya1 = mx, R(W - mx), R(top_ + 4.0), R(H - M)
            nota_f = 'frente: o cartao/convite/foto aparece pela janela (alinhar o desenho do cartao com a janela); logo/nome na faixa de cima'
        g = Polygon(vp_)
        assert g.bounds[3] - g.bounds[1] >= 25 and g.bounds[2] - g.bounds[0] >= 30, 'envelope pequeno demais para janela (minimo 30 x 25 mm de janela)'
        pc.extra_cuts.append({'pts': vp_, 'closed': True, 'nome': 'visor'})
        pc.no_art.append({'poly': vp_, 'motivo': 'visor (abertura; filme colado por dentro com 8 mm de sobra)', 'tipo': 'proibido'})
        inn = Polygon(rect(0, 0, W, H))
        pc.checks.append(('visor a >= 12 mm das bordas da Frente', min(R(inn.exterior.distance(g)), 12.0), 12.0, 0.01))
        pc.checks.append(('visor dentro da Frente', inn.contains(g), True, 0))
        if ya1 - ya0 >= 12:
            al = rect(xa0, ya0, xa1, ya1)
            pc.checks.append(('faixa da logo (acima do visor) >= 12 mm', min(R(ya1 - ya0), 12.0), 12.0, 0.01))
        pc.panels['F'].label_dy = R(min((ya0 + ya1) / 2 - 6.0, ya1 - 3.0) - H / 2) if ya1 - ya0 >= 12 else 0   # nome da Frente fora da janela (so conferencia)
        gx0, gy0, gx1, gy1 = g.bounds; dc = (3 + L) / 2
        nota_f += ('; no cartao (%g x %g, encostado no fundo do bolso) a janela fica de x = %g a %g mm e y = %g a %g mm (da esquerda e de baixo): '
                   'deixar o que tem que aparecer 5 mm para dentro da janela (o cartao tem folga de %g mm)' % (C, A, R(gx0 - dc), R(gx1 - dc), R(gy0), R(gy1), R(3 + L)))
        st.montagem.insert(0, 'Faca de aco: borracha de expulsao (ou pino extrator) dentro do visor; emenda da lamina do visor num trecho reto (no redondo, num dos pontos 0/90/180/270 graus).')
        st.montagem.insert(2, 'Visor: antes de dobrar, colar o filme (acetato/PET 0,1 a 0,2 mm ou papel glassine; janela + 8 mm de sobra em cada lado) por DENTRO da Frente, cola so na sobra (fita dupla face fina ou cola de envelope de janela).')
        st.params['visor_mm'] = '%g x %g' % (R(g.bounds[2] - g.bounds[0]), R(g.bounds[3] - g.bounds[1]))
        st.params['filme_visor_mm'] = '%g x %g' % (R(g.bounds[2] - g.bounds[0] + 16), R(g.bounds[3] - g.bounds[1] + 16))
    pc.art.append({'panel': 'F', 'up3d': (0, 1, 0), 'principal': True, 'area_logo': al, 'nota': nota_f})
    pc.art.append({'panel': 'AT', 'up3d': (0, 1, 0), 'nota': 'aba de fechar (costas; texto de pe quando o envelope e virado de lado, como uma pagina)'})
    pc.art.append({'panel': 'AB', 'up3d': (0, 1, 0), 'nota': 'costas do envelope (remetente)'})
    pc.so_cor += ['LE', 'LD']
    pc.box = {'bbox': (0, W, 0, H, 0, 0), 'faces': ['z0']}
    pc.checks += [('envelope = cartao + 3 mm + espessura (largura)', W, C + 3 + L, 0.01), ('envelope = cartao + 3 + espessura (altura)', H, A + 3 + L, 0.01),
                  ('costas fechadas cobrem 100% fora dos alivios de canto (abas laterais + baixo + fechar)', R(cob), 1.0, 0.0005),
                  ('bolso (laterais + baixo) cobre a parte de baixo ate 60% da altura', R(sem_tampa.intersection(Polygon(rect(0, 0, W, 0.6 * H))).area / (0.6 * W * H)), 1.0, 0.002),
                  ('aba de fechar passa sobre a aba de baixo (mm)', min(hb + (ht if aba == 'reta' else ht + 8) - H, 20.0), min(hb + (ht if aba == 'reta' else ht + 8) - H, 20.0), 0.01)]
    assert hb + ht - H - 2 * L >= 4.0, 'aba de fechar curta'
    if aba == 'bico':
        assert W >= 1.3 * H and C >= 120, 'aba bico so em envelope retangular (largura >= 1,3 x altura, cartao >= 120 mm); quadrado: aba reta'
    pc.cotas_h = [(-ws, 0, '%g' % ws), (0, W, '%g' % W), (W, W + ws, '%g' % ws)]
    pc.cotas_v = [(-hb, 0, '%g' % hb), (0, H, '%g' % H), (H, pc.bounds()[3], '%g' % R(pc.bounds()[3] - H))]
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
