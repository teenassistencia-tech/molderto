# -*- coding: utf-8 -*-
"""E0117 - Display de balcao em DEGRAUS (expositor em escada, 2 ou 3 niveis).
DISPLAY = o da E0030 aprovado (bandeja colada de 4 cantos com frente baixa, laterais em rampa e testeira dupla travada
por linguetas em fendas do fundo) + 1 ou 2 DEGRAUS soltos: cada degrau e uma bandeja colada de 4 cantos (molderto_pecas.bandeja,
ECMA B) montada DE BOCA PARA BAIXO (o fundo vira o piso impresso do degrau, a parede da frente vira o espelho do degrau).
Os degraus ficam em pe no fundo do display, lado a lado do mais alto (encostado na testeira) para o mais baixo; o nivel 1 e o
proprio fundo do display, na frente. Degrau = bloco fechado de 5 faces com 4 cantos colados: nao desmonta com o peso (uma faixa
em zigue-zague sem laterais vira mecanismo e abaixa).
C x L x A = medida interna do display (C = largura entre as laterais, L = profundidade da frente ate a testeira, A = altura das
laterais atras). niveis = 2 | 3 (contando o fundo). degrau = altura de cada nivel (auto: o degrau fica escondido atras das laterais).
Uso: python E0117_display_degraus.py C L A [t] [--var niveis=3|2] [--var degrau=auto|mm] [--var frente=auto|mm] [--var testeira=auto|mm]"""
import types
from molderto import R, Piece, cli, rect
from molderto_pecas import bandeja
import E0030_display_balcao as E030

CODE, SLUG = 'E0117', 'display_degraus'
SIZES = [(180, 150, 80), (250, 210, 110), (380, 300, 150)]
FOLGA_LADO = 2.0      # degrau x lateral (cada lado) - (banca vinco r1) ondulado: 2 mm por lado
MARGEM_TOPO = 3.0     # (banca vinco r1) piso do degrau fica >= 3 mm abaixo da borda da lateral
FOLGA_PROF = 0.5      # entre degraus / degrau x testeira


def alturas(C, L, A, t, niveis, frente='auto'):
    """altura util da frente (igual E0030) e degrau auto: cada degrau k (altura k.h) cabe sob a lateral na face da frente dele."""
    Hf = R(max(20, round(0.35 * A)) + t / 2) if frente == 'auto' else R(float(frente) + t / 2)
    Hs = R(A + t / 2)
    Hf = min(Hf, Hs)
    fr = R(Hf - t / 2)                                   # altura util da lateral na frente
    n = niveis
    lat = lambda y: fr + (A - fr) * y / L                 # altura util da lateral (sobre o fundo) a y da frente
    h = min((lat(k * L / n) - t / 2 - MARGEM_TOPO) / k for k in range(1, n))   # (banca vinco r1) desconta a espessura do fundo + 3 mm
    return fr, float(int(h)), lat


def build(C, L, A, t=1.5, niveis='3', degrau='auto', frente='auto', testeira='auto'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    n = int(niveis)
    assert n in (2, 3, 4), 'niveis = 2, 3 ou 4 (contando o fundo do display)'
    assert 140 <= C <= 450, 'C entre 140 e 450 mm (degrau mais largo cede no meio)'
    assert L >= 50 * n and L <= 450, 'L entre %d (50 mm por nivel) e 450 mm' % (50 * n)
    assert 60 <= A <= 250, 'A entre 60 e 250 mm'
    wV = R(t + 1.0)                                      # (banca corte r1) faixa do topo da testeira mais larga p/ ondulado (canais de vinco nao se sobrepoem)
    st = E030.build(C, L, A, t, frente=frente, testeira=testeira, _wV=wV, _cs=0)   # (banca corte r1) faixa sem chanfro: degrau reto a 90 graus, vinco recua 1 mm (sem V agudo de refugo)
    disp = st.pieces[0]
    fr, h_auto, lat = alturas(C, L, A, t, n, frente)
    h = h_auto if degrau == 'auto' else float(degrau)
    assert h >= 20, 'degrau menor que 20 mm (aumente A ou use niveis=2)'
    assert (n - 1) * h <= A - t / 2 - MARGEM_TOPO + 0.01, 'degrau mais alto que as laterais (maximo %g mm)' % R((A - t / 2 - MARGEM_TOPO) / (n - 1))
    d = R(L / n)                                         # profundidade de cada nivel
    st.code, st.slug = CODE, SLUG
    st.pt = 'Display de balcão em degraus (escada, %d níveis)' % n
    st.en = 'Stepped counter display (%d tiers)' % n
    st.norma = ('display de balcao E0030 (bandeja colada ECMA B + testeira dupla travada) + %d degrau(s) soltos = bandeja colada de 4 cantos (ECMA B) '
                'de boca para baixo' % (n - 1))
    st.params.update({'niveis': n, 'degrau': h, 'profundidade_nivel': d})
    st.variacoes = {'niveis': str(n), 'degrau': degrau, 'frente': frente, 'testeira': testeira}
    disp.id = 'display'; disp.pt = 'Display (bandeja + testeira)'; disp.en = 'Display (tray + header)'
    pcs = [disp]
    pos = {}
    Wout = R(C - 2 * FOLGA_LADO)
    for k in range(1, n):
        Hk = R(k * h)
        Dout = R(d - FOLGA_PROF)
        Ci = R(Wout - 4 * t)                             # bandeja(): vinco a vinco C + 3t; por fora = vinco + t
        Li = R(Dout - 2 * t)                             # vinco a vinco L + t; por fora + t
        Ai = R(Hk - t)                                   # parede A + t/2; por fora + t/2 do fundo
        assert Li >= 30 and Ai >= 15, 'degrau %d pequeno demais' % k
        pc = Piece('degrau%d' % k, 'Degrau %d (altura %g) - montar de boca para baixo' % (k, Hk), 'Step %d (height %g) - assemble upside down' % (k, Hk))
        Bx, By, Hw, g = bandeja(pc, Ci, Li, Ai, t, up_paredes=(0, 0, 1), nome_base=('Piso do degrau %d (topo)' % k, 'Step %d top' % k), por_baixo=False)
        pc.panels['PF'].pt = 'Espelho do degrau %d (frente)' % k; pc.panels['PF'].en = 'Step %d riser (front)' % k
        pc.panels['PV'].pt = 'Costas (escondida)'; pc.panels['PV'].en = 'Back (hidden)'
        pc.art = []
        pc.art.append({'panel': 'B', 'up3d': (0, 1, 0), 'principal': False,
                       'nota': 'PISO do degrau (face de cima com o degrau de boca para baixo): onde o produto apoia; borda de CIMA do arquivo = lado da testeira (fundo do display)'})
        a_pf = {'panel': 'PF', 'up3d': (0, 0, 1), 'nota': 'ESPELHO do degrau (frente, virada para o cliente): preco / nome da linha; texto de pe com a DOBRA (lado do piso, que fica ACIMA no arquivo) em cima; a borda solta de baixo apoia no fundo do display'}
        if k >= 2:      # (banca arte r1) a parte de baixo do espelho fica atras do degrau anterior
            Hprev = R((k - 1) * h)
            yv = R(Hprev + 1.0 - Hw)
            a_pf['visivel'] = rect(t, yv, R(Bx - t), 0)
            a_pf['nota'] += '; so a faixa de cima (%g mm) aparece: os %g mm de baixo ficam atras do degrau %d' % (R(Hk - Hprev - 1.0), R(Hprev + 1.0), k - 1)
            pc.no_art.append({'poly': rect(t, -Hw, R(Bx - t), yv), 'tipo': 'evitar_texto', 'motivo': 'atras do degrau %d (so cor)' % (k - 1)})
        pc.art.append(a_pf)
        pc.no_art.append({'poly': pc.panels['PV'].pts, 'tipo': 'escondido_aceita_sangria', 'motivo': 'costas do degrau: encostada no degrau mais alto ou na testeira'})
        for w in ('PE', 'PD'):
            pc.no_art.append({'poly': pc.panels[w].pts, 'tipo': 'evitar_texto', 'motivo': 'lateral do degrau: a %g mm da lateral do display (so cor; aparece pouco de cima)' % FOLGA_LADO})
        pc.checks += [('degrau %d: largura por fora = C - 2 x %g' % (k, FOLGA_LADO), R(Bx + t), Wout, 0.01),
                      ('degrau %d: profundidade por fora = L/n - %g' % (k, FOLGA_PROF), R(By + t), Dout, 0.01),
                      ('degrau %d: altura por fora = k x degrau' % k, R(Hw + t / 2), Hk, 0.01),
                      ('degrau %d: cabe sob a lateral na face da frente (%g <= %g)' % (k, Hk, R(lat(k * d))), bool(Hk <= lat(k * d) + 0.01 or degrau != 'auto'), True, 0)]
        pc.cotas_h = [(-Hw, 0, '%g' % Hw), (0, Bx, '%g' % Bx), (Bx, Bx + Hw, '%g' % Hw)]
        pcs.append(pc)
        pos['degrau%d' % k] = {'x': [FOLGA_LADO, R(FOLGA_LADO + Wout)], 'y': [R(k * d), R(k * d + Dout)], 'z': [0, Hk],
                               'transformacao': ('a faca plana JA e o degrau de boca para baixo visto de cima (impressao em +z, paredes dobram para -z): SEM espelhar e SEM girar. '
                                                 'Relativo ao canto de baixo-esquerdo do painel B no JSON (xmin_B, ymin_B): x = X - xmin_B + %g; y = Y - ymin_B + %g; z = Z + %g. '
                                                 'PF (espelho) fica em y = %g, virado para o cliente (-y); PV contra o degrau seguinte/testeira') % (R(FOLGA_LADO + t / 2), R(k * d + t / 2), R(Hk - t / 2), R(k * d)),
                               'nota': 'apoiado no fundo do display; colar com fita dupla-face'}
    st.pieces = pcs
    st.params['copias'] = {p.id: 1 for p in pcs}
    st.params['posicao_uso'] = ('display em pe na mesa; x = largura (0 = face interna da lateral esquerda), y = profundidade (0 = face interna da Frente, cresce para a testeira), '
                                'z = altura sobre o fundo. Nivel 1 = fundo do display (y 0 a %g). ' % d +
                                '; '.join('degrau %d: y %g a %g, topo z = %g' % (k, R(k * d), R(k * d + d - FOLGA_PROF), R(k * h)) for k in range(1, n)))
    pos0 = {'display': {'x': [0, C], 'y': [0, L], 'z': [0, R(A + st.params['testeira'])],
                       'transformacao': 'a peca e vista POR BAIXO (fundo): para ficar em pe, espelhar em x e z (girar 180 graus em torno do eixo Y); Frente (PF) em y = 0, testeira atras (y = L); x = 0 na face interna da lateral esquerda (painel PD da faca)'}}
    st.posicao_pecas = dict({'referencial': st.params['posicao_uso']}, **pos0, **pos)
    for a in disp.art:
        if a['panel'] in ('PE', 'PD'):
            a['nota'] = 'lateral em rampa (visivel de lado): evitar texto junto da borda inclinada e da emenda das abas de cola'
    st.params['nivel_1'] = 'o nivel 1 (fundo interno do display) e o verso do papel: nao recebe impressao'
    st.params['onda'] = 'display: onda no eixo Y da faca (vertical na testeira e na frente, horizontal nas laterais); degraus: onda no eixo Y da faca do degrau (vertical no espelho e nas costas, que carregam o peso)'
    st.params['carga'] = 'leve (cosmeticos, bijuteria, doces embalados): ate ~1 kg por degrau em micro-ondulado E (t 1,5); cartao 450 g so para itens de ate 200 g' + ('; C >= 320 ou degrau > 90 mm: preferir onda B (3 mm) para mais de 0,5 kg por degrau' if (C >= 320 or (n - 1) * h > 90) else '')
    st.params['ficha_faca'] = 'plotter/mesa: arquivo pronto. Faca de aco: o faquista adiciona 2 a 4 pontes de 0,5 mm por peca (bordas escondidas) e converte os raios em arcos; regua dupla na faixa de 2,5 mm do topo da testeira.'
    st.montagem = list(st.montagem) + [
        'DEGRAUS: vincar, levantar as 4 paredes e colar as 4 abas de canto por dentro das paredes laterais (igual a uma bandeja). Deixar secar 5 min.',
        'Virar cada degrau DE BOCA PARA BAIXO (o piso impresso fica em cima, o espelho para a frente).',
        'Colocar no fundo do display primeiro o degrau mais alto, encostado na testeira; depois o mais baixo encostado nele. O nivel da frente e o proprio fundo.',
        'FIXAR cada degrau no fundo com 2 tiras de fita dupla-face (obrigatorio: trava a borda solta e o esquadro). Onda dos degraus: no eixo Y da faca do degrau (vertical no espelho e nas costas).']
    st.layout = types.MethodType(_layout, st)
    return st


def _layout(self, gap=34):
    """display | degraus empilhados ao lado."""
    for pc in self.pieces: pc.orient_axes()
    b = self.pieces[0].bounds(); self.pieces[0].translate(-b[0], -b[1])
    x = self.pieces[0].bounds()[2] + gap; y = 0.0
    for pc in self.pieces[1:]:
        b = pc.bounds(); pc.translate(x - b[0], y - b[1])
        y = pc.bounds()[3] + gap


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
