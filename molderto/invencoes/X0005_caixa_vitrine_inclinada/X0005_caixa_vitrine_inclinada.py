# -*- coding: utf-8 -*-
"""X0005 - Caixa Vitrine Inclinada (Tilt-Up Showcase Box) - Exclusivas Molderto, INVENCAO (aguarda teste fisico do Paulo).
Caixa tipo correio sem cola (laterais e frente roladas, orelhas presas, lingueta da tampa por tras da frente dupla).
A frente interna NAO trava no fundo: na borda de baixo dela nasce uma PLATAFORMA que fica deitada no fundo, com a ESCORA
dobrada 180 graus por baixo. Abrindo a tampa e puxando a plataforma pelo furo de dedo, ela gira na dobra da frente,
a escora cai e o pe assenta no canto fundo/verso: vitrine inclinada (biscoito decorado, chocolate, sabonete, bijuteria).
C x L x A = medida interna. Uso: python X0005_caixa_vitrine_inclinada.py C L A [t] [--var inclinacao=20]"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'estruturas'))
from molderto import Structure, Piece, R, rect, rrect, fillet, cli
from molderto_ondulado import caixa_parede_dupla

CODE, SLUG = 'X0005', 'caixa_vitrine_inclinada'
SIZES = [(150, 100, 35), (210, 150, 40), (280, 200, 50)]


def build(C, L, A, t=0.4, inclinacao='20'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    phi = float(inclinacao)
    assert 12 <= phi <= 30, 'inclinacao da vitrine entre 12 e 30 graus (acima de ~22 os produtos escorregam: usar com batente/saquinho)'
    assert C >= 100 and L >= 80 and 25 <= A <= 80, 'minimos: C 100, L 80; A entre 25 e 80 mm'
    assert t <= 0.5, 'invencao em cartao (t <= 0,5 mm)'
    st = Structure(CODE, SLUG, 'Caixa Vitrine Inclinada (fundo vira expositor)', 'Tilt-Up Showcase Box (base becomes a display)', 'Exclusivas Molderto',
                   'invencao Molderto (corpo tipo correio FEFCO 0427 sem cola + plataforma basculante com escora presa na frente interna)',
                   {'C': C, 'L': L, 'A': A}, t, 'Cartao triplex 350 g (fibra PARALELA a dobra da plataforma: horizontal na faca)', {'inclinacao': phi},
                   ['Vincar todas as linhas azuis.',
                    'Levantar Frente e Verso; dobrar as 4 orelhas para dentro. Levantar as laterais e ROLAR as laterais internas por cima das orelhas, encaixando as linguetas nas fendas do fundo.',
                    'ROLAR a frente interna para dentro (ela desce por tras da frente) e deitar a PLATAFORMA no fundo, com a ESCORA dobrada 180 graus por baixo dela (o pe da escora aponta para a frente).',
                    'Colocar os produtos sobre a plataforma e fechar a tampa: abas laterais por dentro das laterais, lingueta por tras da frente dupla.',
                    'VIRAR VITRINE: abrir a tampa (deixar cair para tras), enfiar o dedo no furo junto ao verso, enganchar a escora e levantar a plataforma; puxar a escora para baixo com o dedo: ela gira na dobra junto a frente, a escora cai e o pe assenta no canto entre o fundo e o verso. Os produtos encostam na frente interna (batente).',
                    'Para guardar: levantar um pouco a plataforma, dobrar a escora para baixo dela e deitar de novo.'])
    pc = Piece('caixa', 'Caixa', 'Box')
    i = caixa_parede_dupla(pc, C, L, A, t, rolar=('E', 'D', 'F'), tampa=True, folga=0.5)
    Bx, By, H, Hi, wF, wS = i['Bx'], i['By'], i['H'], i['Hi'], i['wF'], i['wS']
    nE = nD = 3
    xi0 = R(nE * t + 0.5); xi1 = R(Bx - nD * t - 0.5)
    y1 = R(-H - wF); yb = R(y1 - Hi)
    # frente interna sem linguetas (a plataforma prende) e sem as fendas da frente no fundo
    pc.panels['PFI'].pts = rect(xi0, yb, xi1, y1)
    pc.extra_cuts = [c for c in pc.extra_cuts if not (c['nome'] == 'fenda de travamento' and min(p[1] for p in c['pts']) < 0.0 and xi0 < sum(p[0] for p in c['pts']) / len(c['pts']) < xi1)]
    pc.no_art = [n for n in pc.no_art if not (n['motivo'].startswith('fenda de travamento') and min(p[1] for p in n['poly']) < 0.0 and xi0 < sum(p[0] for p in n['poly']) / len(n['poly']) < xi1)]
    # (banca corte) plataforma na MESMA largura da frente interna (sem degrau na ponta do vinco que trabalha);
    # as abas laterais da tampa terminam acima da plataforma deitada (check abaixo)
    xp0, xp1 = xi0, xi1
    D = R(By - t - wF)                     # da dobra da plataforma (pe da frente interna) ate o canto fundo/verso
    Lp = R(D - 1.5)                        # deitada: 1,5 mm de folga no verso
    ph = math.radians(phi)
    s = R(math.hypot(D - Lp * math.cos(ph), Lp * math.sin(ph)) - 0.5 * t)
    assert s >= 8 + 4 + 16 + 5, 'escora curta demais para o furo de dedo: aumentar L ou a inclinacao'
    assert s <= Lp - 15, 'escora maior que a plataforma: diminuir a inclinacao'
    c = 2.0
    PL = rect(xp0, R(yb - Lp), xp1, yb)
    pc.add('PL', 'Plataforma (vitrine)', 'Display platform', 'reforco', PL, 'PFI', [(xp0, yb), (xp1, yb)], -90)
    ye = R(yb - Lp)
    ex0, ex1 = R(xp0 + 3.0), R(xp1 - 3.0)
    ES = fillet([(ex0 + c, ye), (ex1 - c, ye), (ex1, R(ye - c)), (ex1, R(ye - s)), (ex0, R(ye - s)), (ex0, R(ye - c))], {3: 3.0, 4: 3.0})
    pc.add('ES', 'Escora', 'Prop', 'reforco', ES, 'PL', [(ex0 + c, ye), (ex1 - c, ye)], 180)
    # furo de dedo na plataforma junto a borda de tras + furo espelhado na escora (o dedo passa pelas 2 camadas)
    # (banca corte) furo 30 x 16 R8 a 8 mm da dobra; (banca vinco) furo da escora 4 mm mais para o pe: o dedo engancha na escora
    cx = Bx / 2; wf = R(min(30.0, 0.3 * (xp1 - xp0))); hf = 16.0; o = 8.0
    for y0_, y1_ in ((ye + o, ye + o + hf), (ye - o - hf - 4.0, ye - o - 4.0)):
        f = rrect(R(cx - wf / 2), R(y0_), R(cx + wf / 2), R(y1_), 7.9)
        pc.extra_cuts.append({'pts': f, 'closed': True, 'nome': 'furo de dedo'})
        pc.no_art.append({'poly': f, 'motivo': 'furo de dedo (levantar a plataforma)', 'tipo': 'proibido'})
    pc.panels['PL'].cover = PL
    pc.panels['ES'].cover = ES
    pc.box['planos_extra']['zpl'] = (2, R(Hi - H))   # plataforma deitada: dobra t + 0,5 acima do fundo (escora por baixo)
    pc.art.append({'panel': 'PL', 'up3d': (0, 1, 0), 'nota': 'PLATAFORMA = fundo da vitrine (face de cima): fica a vista na vitrine; texto de pe para quem olha de frente (topo junto ao verso).'})
    pc.no_art.append({'poly': ES, 'motivo': 'escora: fechada fica por baixo da plataforma; na vitrine a face que aparece (por tras) e o VERSO do cartao (sem impressao)', 'tipo': 'escondido_aceita_sangria'})
    for a_ in pc.art:
        if a_['panel'] == 'PF': a_['nota'] = 'FRENTE: 2a area de logo sugerida (na vitrine a tampa cai para tras e a logo da tampa nao aparece). Com a tampa aberta tambem aparecem o verso do cartao da tampa e do Verso (impressao 4x1 opcional).'
    pc.checks += [('escora: comprimento = distancia borda de tras -> canto fundo/verso (vitrine a %g graus) - t/2' % phi, s, math.hypot(D - Lp * math.cos(ph), Lp * math.sin(ph)) - 0.5 * t, 0.02),
                  ('plataforma deitada cabe entre a frente interna e o verso (folga 1,5 mm)', Lp, D - 1.5, 0.01),
                  ('abas laterais da tampa terminam >= 2 mm acima da plataforma deitada (mm)', R(Hi - i['Fd']), max(2.0, R(Hi - i['Fd'])), 0.01),
                  ('borda de tras na vitrine <= 1,6 A (mm)', R(Lp * math.sin(ph)), min(R(Lp * math.sin(ph)), 1.6 * A), 0.01)]
    pc.cotas_v += [(R(ye - s), ye, '%.1f' % s), (ye, yb, '%.1f' % Lp)]
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
