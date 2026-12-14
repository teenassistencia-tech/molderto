# -*- coding: utf-8 -*-
"""E0126 - Caixa de papelao bliss (3 pecas: corpo envolvente + 2 cabeceiras com abas coladas).
CORPO: Fundo + Frente + Costas numa tira so (U), com abas de topo nas paredes (encontro no meio ou sobrepostas);
as 2 pontas do corpo ficam abertas e recebem as CABECEIRAS: painel L x A com 3 abas (2 laterais + 1 de baixo)
que dobram 90 graus para DENTRO e colam na face interna das paredes e do fundo do corpo (cola PVA / hot-melt).
Cantos com 3 camadas (parede + aba + cabeceira de topo): boa resistencia ao empilhamento (hortifruti, pecas, mudanca).
C x L x A = medidas INTERNAS LIVRES (entre as abas coladas das cabeceiras, do fundo ate a tampa).
Variacao alca=vazada (14/12 05h17): furo de mao 90 x 30 R15 centrado em cada CABECEIRA (topo do furo a 30 mm da borda, 35 em onda C/BC).
Variacao respiro=sim (14/12 05h17): fendas de ventilacao 50 x 12 R6 na Frente e nas Costas (hortifruti), fora da faixa das abas coladas.
Uso: python E0126_papelao_bliss_3pecas.py C L A [t] [--var abas=encontro|sobrepostas] [--var alca=nao|vazada] [--var respiro=nao|sim]"""
import types
from molderto import Structure, Piece, R, rect, rrect, cli, fillet

CODE, SLUG = 'E0126', 'papelao_bliss_3pecas'
SIZES = [(300, 200, 150, 3.0), (400, 300, 200, 3.0), (600, 400, 300, 4.0)]


def _aba_topo(x0, y0, x1, y1, livre, r):
    if livre == 'y0': pts = [(x0, y1), (x0, y0), (x1, y0), (x1, y1)]; k = (1, 2)
    else: pts = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]; k = (2, 3)
    return fillet(pts, {k[0]: r, k[1]: r})


def build(C, L, A, t=3.0, abas='encontro', alca='nao', respiro='nao'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert abas in ('encontro', 'sobrepostas'), 'abas = encontro ou sobrepostas'
    assert 150 <= C <= 700 and 100 <= L <= 500 and 60 <= A <= 400, 'C 150 a 700, L 100 a 500, A 60 a 400 mm'
    assert L <= C, 'C e o lado maior (C >= L)'
    assert 2.5 <= t <= 7.0, 'espessura 2,5 a 7 mm (onda B, C ou BC)'
    assert alca in ('nao', 'vazada'), 'alca = nao ou vazada'
    assert respiro in ('nao', 'sim'), 'respiro = nao ou sim'
    if alca == 'vazada':
        assert L >= 150 and A >= 120, 'alca vazada pede L >= 150 (mao de 90 mm + 30 mm de cada lado) e A >= 120 mm'
    if respiro == 'sim':
        assert A >= 140, 'respiro pede A >= 140 mm (fenda de pe de 50 mm abaixo da faixa da fita)'
    sob = abas == 'sobrepostas'
    # ---------- medidas ----------
    Cb = R(C + 2 * t + 1.0)            # corpo: comprimento (pontas abertas, cortadas) = livre + 2 cabeceiras + 1 mm
    Lb = R(L + 3 * t + 1.0)            # fundo vinco a vinco = vao interno (L + 1 livre + 2t das abas laterais) + t
    Hf = R(A + 2 * t + 1.0)            # parede vinco a vinco = altura interna (A + t da aba de baixo + 1) + t
    Hv = R(Hf + t) if sob else Hf      # sobrepostas: tampa (Costas) por cima da aba da Frente
    g = R(max(2.0, t))
    if sob:
        Wt1 = R(Lb - t - 1.0); Wt2 = R(Lb - 3.0)
    else:
        Wt1 = Wt2 = R((Lb - g) / 2)
    Wi = R(Lb - t)                     # vao interno entre as paredes
    Hi = R(Hf - t)                     # altura interna do fundo ate a face de baixo das abas de topo
    We = R(Wi - t - 1.0)               # (banca vinco r1) cabeceira: a dobra das abas laterais cresce ~t/2 por lado; largura externa real We + t = vao - 1 (0,5 por lado)
    He = R(Hi - t / 2 - 0.5)           # (banca vinco r1) a dobra da aba de baixo levanta a cabeceira ~t/2: fica 0,5 mm abaixo das abas de topo
    Fw = R(min(60.0, max(35.0, round(0.2 * min(L, A)))))   # largura das abas de cola da cabeceira
    Fw = R(min(Fw, (C - 40.0) / 2))
    ys = R(t + 1.0)                    # aba lateral comeca t + 1 acima do pe (passa por cima da aba de baixo)
    ch = R(min(8.0, Fw / 4))
    Htot = R(Lb + Hf + Hv + Wt1 + Wt2)
    assert Htot <= 2050 and Cb <= 1600, 'corpo planificado %g x %g mm passa da folha maxima (2050 x 1600)' % (Cb, Htot)
    rr = 4.0 if t < 4 else 6.0
    st = Structure(CODE, SLUG, 'Caixa de papelão bliss (3 peças, cabeceiras coladas)', 'Bliss box (3 pieces: wrap body + 2 glued end panels)',
                   'Papelão ondulado',
                   'tipo FEFCO 0601 (bliss de 3 pecas, abas nas cabeceiras / cabeceira recuada): corpo envolvente Fundo + Frente + Costas com abas de topo; 2 cabeceiras com 3 abas coladas por dentro do corpo; '
                   + ('topo de abas sobrepostas (a das Costas por fora)' if sob else 'topo de 2 abas que se encontram no meio'),
                   {'C': C, 'L': L, 'A': A, 'posicao_uso': 'DE PE sobre o Fundo do corpo; no referencial 3D do corpo a boca (topo) fica para -Z',
                    'para_cima_3d': [0, 0, -1], 'produto_max_mm': [C, L, A],
                    'corpo_mm': {'comprimento': Cb, 'fundo_vinco_a_vinco': Lb, 'parede_vinco_a_vinco': Hf, 'vao_interno': Wi, 'altura_interna': Hi},
                    'cabeceira_mm': {'largura': We, 'altura': He, 'aba_de_cola': Fw}}, t,
                   'Papelão ondulado onda B (3 mm) ou C (4 mm); BC (7 mm) para carga pesada ou empilhamento alto (hortifruti, peças)',
                   dict([('abas', abas)] * sob + [('alca', alca)] * (alca != 'nao') + [('respiro', respiro)] * (respiro != 'nao')),
                   ['3 peças: 1 CORPO + 2 CABECEIRAS iguais. Vincar todas as linhas azuis. Onda: no CORPO o canal corre na direção da tira (cruza os vincos do fundo; fica EM PÉ nas paredes, melhor para empilhar); nas CABECEIRAS o canal fica em pé (paralelo às abas laterais).',
                    'Dobrar as 3 abas de cada cabeceira a 90 graus para o lado SEM impressão (formam um U raso).',
                    'Passar cola (PVA ou hot-melt) na faixa verde das 3 abas, do lado impresso (o lado que encosta no corpo).',
                    'Levantar Frente e Costas do corpo. Encaixar cada cabeceira numa ponta do corpo com as abas para DENTRO: a face da cabeceira fica rente à borda cortada do corpo, a aba de baixo deita no Fundo e as abas laterais encostam na Frente e nas Costas. Prensar 30 s (hot-melt) ou 2 min (PVA).',
                    'Encher a caixa (livre: %g x %g x %g mm).' % (C + 1, L + 1, A + 1),
                    ('Fechar o topo: aba da Frente primeiro, tampa das Costas por cima; 1 fita na borda livre da tampa descendo ~50 mm na Frente.' if sob else
                     ('Fechar o topo: as 2 abas se encontram no meio; 1 fita no comprimento descendo 20 a 25 mm em cada cabeceira (pressionar bem; nao cobrir a alca).' if alca == 'vazada' else
                      'Fechar o topo: as 2 abas se encontram no meio; 1 fita no comprimento descendo ~50 mm no meio de cada cabeceira.')),
                    'Formato: mesa de corte plana (faca oscilante + roda de vinco) ou faca de gráfica; não em plotter de vinil.'])
    # ================= CORPO =================
    pc = Piece('corpo', 'Corpo (fundo + frente + costas)', 'Body (bottom + front + back)')
    pc.add('B', 'Fundo (por baixo)', 'Bottom (underside)', 'face', rect(0, 0, Cb, Lb))
    pc.add('F', 'Frente', 'Front', 'face', rect(0, -Hf, Cb, 0), 'B', [(0, 0), (Cb, 0)], 90)
    pc.add('T1', 'Aba de topo da Frente' if not sob else 'Aba de topo da Frente (de baixo)', 'Front top flap', 'face' if not sob else 'aba',
           _aba_topo(0, -Hf - Wt1, Cb, -Hf, 'y0', rr), 'F', [(0, -Hf), (Cb, -Hf)], 90,
           cover=(rect(0, -Hf - Lb / 2, Cb, -Hf) if not sob else None))
    pc.add('V', 'Costas', 'Back', 'face', rect(0, Lb, Cb, Lb + Hv), 'B', [(0, Lb), (Cb, Lb)], 90)
    pc.add('T2', 'Aba de topo das Costas' if not sob else 'Tampa (aba das Costas, por cima)', 'Back top flap' if not sob else 'Lid (back flap, over)', 'face',
           _aba_topo(0, Lb + Hv, Cb, Lb + Hv + Wt2, 'y1', rr), 'V', [(0, Lb + Hv), (Cb, Lb + Hv)], 90,
           cover=rect(0, Lb + Hv, Cb, Lb + Hv + (Lb / 2 if not sob else Lb)))
    if sob:
        pc.no_art.append({'poly': pc.panels['T1'].pts, 'motivo': 'aba de baixo escondida (fica sob a tampa)', 'tipo': 'escondido_aceita_sangria'})
        pc.no_art.append({'poly': rect(0, R(Lb + Hv + Wt2 - 25.0), Cb, Lb + Hv + Wt2), 'motivo': 'faixa da fita de fechamento (borda livre da tampa)', 'tipo': 'evitar_texto'})
        pc.no_art.append({'poly': rect(0, -Hf, Cb, R(-Hf + min(50.0, Hf / 2))), 'motivo': 'faixa da fita (desce ~50 mm no topo da Frente)', 'tipo': 'evitar_texto'})
    else:
        pc.no_art.append({'poly': rect(0, -Hf - Wt1, Cb, R(-Hf - Wt1 + 25.0)), 'motivo': 'faixa da fita de fechamento (encontro das abas)', 'tipo': 'evitar_texto'})
        pc.no_art.append({'poly': rect(0, R(Lb + Hv + Wt2 - 25.0), Cb, Lb + Hv + Wt2), 'motivo': 'faixa da fita de fechamento (encontro das abas)', 'tipo': 'evitar_texto'})
    # faixas das pontas do corpo: a borda cortada encosta na cabeceira e a aba colada fica por tras (sem texto fino a menos de 6 mm da ponta)
    for x0_, x1_ in ((0, 6.0), (Cb - 6.0, Cb)):   # (banca arte r1) faixa tambem nas abas de topo
        pc.no_art.append({'poly': rect(x0_, R(-Hf - Wt1), x1_, R(Lb + Hv + Wt2)), 'motivo': 'borda da ponta do corpo (encosta na cabeceira; corte pode variar 1 mm)', 'tipo': 'evitar_texto'})
    planos = {}
    if sob: planos['z_aba_baixo'] = (2, -Hf)
    pc.box = {'bbox': (0, Cb, 0, Lb, -Hv, 0), 'faces': ['y0', 'y1', 'z0', 'z1'], 'planos_extra': planos}
    if sob:
        pc.art.append({'panel': 'T2', 'up3d': (0, 1, 0), 'principal': True, 'nota': 'tampa (topo inteiro): logo lida de frente, para cima = para as Costas'})
    else:
        pc.art.append({'panel': 'T2', 'up3d': (0, 1, 0), 'principal': True, 'nota': 'metade de tras do topo (encontro com fita no meio): logo nesta metade; logo centrada na caixa = usar a Frente ou a variacao sobrepostas'})
        pc.art.append({'panel': 'T1', 'up3d': (0, 1, 0), 'principal': False, 'nota': 'metade da frente do topo: texto curto/cor; faixa da fita sem texto'})
    pc.art.append({'panel': 'F', 'up3d': (0, 0, -1), 'principal': False, 'nota': 'Frente (logo alternativa)'})
    pc.art.append({'panel': 'V', 'up3d': (0, 0, -1), 'principal': False, 'nota': 'Costas'})
    pc.art.append({'panel': 'B', 'up3d': (0, 1, 0), 'principal': False, 'nota': 'face de BAIXO (externa): etiqueta de envio'})
    if sob:
        ly0, ly1 = R(Lb + Hv + 0.25 * Wt2), R(Lb + Hv + 0.70 * Wt2)
    else:
        ly0, ly1 = R(Lb + Hv + (6.0 if Wt2 - 34.0 >= 20 else 3.0)), R(Lb + Hv + Wt2 - 28.0)   # (14/12 05h17) L ~100 em onda E/B: margem 3 mm (faixa >= 20)
    lx0, lx1 = R(0.2 * Cb), R(0.8 * Cb)
    pc.art[0]['area_logo'] = [(lx0, ly0), (lx1, ly0), (lx1, ly1), (lx0, ly1)]
    pc.checks += [('comprimento livre entre cabeceiras = C + 1', Cb - 2 * t, C + 1.0, 0.01),
                  ('largura livre entre abas laterais coladas = L + 1', Wi - 2 * t, L + 1.0, 0.01),
                  ('altura livre (sobre a aba de baixo, sob o topo) = A + 1', Hi - t, A + 1.0, 0.01),
                  ('faixa da logo >= 20 mm', ly1 - ly0 >= 20, True, 0)]
    if sob:
        pc.checks += [('Costas = Frente + t (tampa por cima)', Hv - Hf, t, 0.01), ('aba de baixo nao bate nas Costas', Wt1, Lb - t - 1.0, 0.01)]
    else:
        pc.checks += [('abas de topo: soma + fenda = largura do fundo', Wt1 + Wt2 + g, Lb, 0.02)]
    pc.cotas_h = [(0, Cb, '%g' % Cb)]
    pc.cotas_v = [(-Hf - Wt1, -Hf, '%g' % Wt1), (-Hf, 0, '%g' % Hf), (0, Lb, '%g' % Lb), (Lb, Lb + Hv, '%g' % Hv), (Lb + Hv, Lb + Hv + Wt2, '%g' % Wt2)]
    if respiro == 'sim':
        # (14/12 05h17, banca vinco r1) fendas de ventilacao DE PE 12 x 50 (14 x 50 em BC, banca corte r1) com ponta toda redonda,
        # no sentido da onda (nao cortam as colunas da onda), na Frente e nas Costas; centro a max(45; 0,4 da parede) acima do vinco do fundo
        # (abaixo da faixa da fita), fora das abas coladas das cabeceiras (t + Fw + 20); passo >= 80 mm, ate 8 por parede
        wr_, hr_ = (14.0 if t >= 6 else 12.0), 50.0
        xz0, xz1 = R(t + Fw + 20.0), R(Cb - t - Fw - 20.0)
        n_ = int((xz1 - xz0 - wr_) // 80.0) + 1
        assert xz1 - xz0 >= wr_, 'respiro: comprimento livre entre as abas coladas pequeno demais (aumente C)'
        n_ = min(n_, 8)
        passo = (xz1 - xz0 - wr_) / (n_ - 1) if n_ > 1 else 0.0
        xc0 = R(xz0 + wr_ / 2) if n_ > 1 else R(Cb / 2)
        for kk, yb, sg, Hp in (('F', 0.0, -1, Hf), ('V', Lb, 1, Hv)):
            yc = R(yb + sg * max(45.0, 0.4 * Hp))
            for i_ in range(n_):
                xc = R(xc0 + i_ * passo)
                pc.extra_cuts.append({'pts': rrect(R(xc - wr_ / 2), R(yc - hr_ / 2), R(xc + wr_ / 2), R(yc + hr_ / 2), wr_ / 2 - 0.01), 'closed': True, 'nome': 'respiro (%s)' % ('Frente' if kk == 'F' else 'Costas')})
                pc.no_art.append({'poly': rrect(R(xc - wr_ / 2 - 1), R(yc - hr_ / 2 - 1), R(xc + wr_ / 2 + 1), R(yc + hr_ / 2 + 1), wr_ / 2 + 1), 'motivo': 'respiro (fenda de ventilacao)', 'tipo': 'proibido'})
            pc.checks.append(('respiro %s: fenda abaixo da faixa da fita (topo da fenda >= 8 mm abaixo dos 50 mm do topo)' % kk, min(Hp - max(45.0, 0.4 * Hp) - hr_ / 2 - 50.0, 8.0), 8.0, 0.01))
            pc.checks.append(('respiro %s: fenda fora das abas coladas (>= 20 mm)' % kk, min(R(xc0 - wr_ / 2 - t - Fw), 20.0), 20.0, 0.01))
        pc.respiro = {'fenda_mm': [wr_, hr_], 'por_parede': n_, 'altura_centro_mm': {'Frente': R(max(45.0, 0.4 * Hf)), 'Costas': R(max(45.0, 0.4 * Hv))}, 'de_pe': True, 'area_aberta_pct_parede': R(100.0 * n_ * wr_ * hr_ / (Cb * Hf))}
        st.params['respiro'] = '%d fendas de pe %g x 50 (ponta redonda) por parede (Frente e Costas), centro a %g mm do fundo, area aberta %.1f por cento da parede; perde ~10 a 15 por cento de compressao (BCT) - empilhar menos' % (n_, wr_, R(max(45.0, 0.4 * Hf)), 100.0 * n_ * wr_ * hr_ / (Cb * Hf))
    st.pieces.append(pc)
    # ================= CABECEIRAS (2 iguais) =================
    for n in (1, 2):
        cb = Piece('cabeceira%d' % n, 'Cabeceira %d' % n, 'End panel %d' % n)
        cb.add('P', 'Cabeceira', 'End panel', 'face', rect(0, 0, We, He))
        ae = [(0, ys), (0, He), (-Fw + ch, He), (-Fw, He - ch), (-Fw, ys + ch), (-Fw + ch, ys)]
        ae = fillet(ae, {2: 2.0, 3: 2.0, 4: 2.0, 5: 2.0})
        ad = [(We, ys), (We + Fw - ch, ys), (We + Fw, ys + ch), (We + Fw, He - ch), (We + Fw - ch, He), (We, He)]
        ad = fillet(ad, {1: 2.0, 2: 2.0, 3: 2.0, 4: 2.0})
        ab = fillet([(0, 0), (0, -Fw), (We, -Fw), (We, 0)], {1: 3.0, 2: 3.0})
        cb.add('AE', 'Aba de cola esquerda', 'Left glue flap', 'dust', ae, 'P', [(0, ys), (0, He)], 90)
        cb.add('AD', 'Aba de cola direita', 'Right glue flap', 'dust', ad, 'P', [(We, ys), (We, He)], 90)
        cb.add('AB', 'Aba de cola de baixo', 'Bottom glue flap', 'dust', ab, 'P', [(0, 0), (We, 0)], 90)
        cb.panels['AE'].vinco_recuo = (1.0, 1.0); cb.panels['AD'].vinco_recuo = (1.0, 1.0)   # (banca corte r1) vinco lateral para 1 mm antes do topo E do canto do entalhe
        m = 3.0
        gl = [('AE', [(R(-Fw + m + 2), R(ys + m)), (-m, R(ys + m)), (-m, R(He - m)), (R(-Fw + m + 2), R(He - m))]),
              ('AD', [(R(We + m), R(ys + m)), (R(We + Fw - m - 2), R(ys + m)), (R(We + Fw - m - 2), R(He - m)), (R(We + m), R(He - m))]),
              ('AB', [(R(m + 2), R(-Fw + m)), (R(We - m - 2), R(-Fw + m)), (R(We - m - 2), -m), (R(m + 2), -m)])]
        alvo = {'AE': 'F' if n == 1 else 'V', 'AD': 'V' if n == 1 else 'F', 'AB': 'B'}   # (banca arte r1) cabeceira1 (x = 0): AD vai para +y = Costas
        for k, poly in gl:
            cb.glue.append({'panel': k, 'target': alvo[k], 'peca_alvo': 'corpo', 'poly': poly, 'lado': 'frente',
                            'nota': 'cola no lado impresso da aba, que encosta na face INTERNA de %s do corpo' % {'V': 'Costas', 'F': 'Frente', 'B': 'Fundo'}[alvo[k]]})
            cb.no_art.append({'poly': cb.panels[k].pts, 'motivo': 'aba de cola escondida por dentro do corpo', 'tipo': 'escondido_aceita_sangria'})
            from shapely.geometry import Polygon as _Pg
            rz = [(R(x), R(y)) for x, y in _Pg(poly).buffer(2.0, join_style=2).intersection(cb.panels[k].poly).exterior.coords[:-1]]
            cb.no_art.append({'poly': rz, 'motivo': 'RESERVA DE COLA (faixa de cola + 2 mm): sem tinta chapada e sem verniz (PVA/hot-melt nao pega)', 'tipo': 'proibido'})   # (banca vinco/arte r1)
        cb.box = {'bbox': (0, We, 0, He, -Fw, 0), 'faces': ['z1']}
        cb.art.append({'panel': 'P', 'up3d': (0, 1, 0), 'principal': False,
                       'nota': 'cabeceira %d (ponta da caixa, de pe): face boa para codigo do produto / tabela de lote; topo = fita na variacao encontro' % n})
        if not sob:
            ft_ = 20.0 if alca == 'vazada' else min(50.0, He / 3)
            cb.no_art.append({'poly': rect(R(We / 2 - 30), R(He - ft_), R(We / 2 + 30), He), 'motivo': 'faixa da fita (desce ~%g mm no meio da cabeceira)' % ft_, 'tipo': 'evitar_texto'})
        if alca == 'vazada':
            # (14/12 05h17) furo de mao 90 x 30 R15 (construcao aprovada E0011/E0120), centrado na cabeceira, topo a dt da borda de cima
            wa, ha = 90.0, 30.0
            dt = 35.0   # (banca vinco r1) ponte de 35 mm em qualquer onda
            y1 = R(He - dt); y0 = R(y1 - ha); cx = R(We / 2)
            cb.extra_cuts.append({'pts': rrect(R(cx - wa / 2), y0, R(cx + wa / 2), y1, ha / 2 - 0.01), 'closed': True, 'nome': 'alca vazada (cabeceira)'})
            cb.no_art.append({'poly': rrect(R(cx - wa / 2 - 1), R(y0 - 1), R(cx + wa / 2 + 1), R(y1 + 1), ha / 2 + 1), 'motivo': 'alca vazada', 'tipo': 'proibido'})
            cb.checks += [('alca: furo com >= 30 mm de margem para as abas laterais', min((We - wa) / 2, 30.0), 30.0, 0.01),
                          ('alca: furo >= 40 mm acima do pe da cabeceira', min(y0, 40.0), 40.0, 0.01),
                          ('alca: fita (ate 25 mm do topo) nao chega ao furo (>= 8 mm)', min(R(dt + t / 2 + 0.5 + t - 25.0), 8.0), 8.0, 0.01)]
            cb.alca = {'tipo': 'vazada', 'furo_mm': [wa, ha], 'topo_da_borda_mm': dt, 'camadas': 1}
        cb.checks += [('cabeceira: folga por lado no vao do corpo = 0,5 (largura real dobrada We + t)', (Wi - (We + t)) / 2, 0.5, 0.01),
                      ('cabeceira: 0,5 mm abaixo das abas de topo (pe levantado t/2 pela dobra)', Hi - (He + t / 2), 0.5, 0.01),
                      ('aba lateral passa por cima da aba de baixo (t + 1)', ys, t + 1.0, 0.01),
                      ('aba de cola >= 35 mm', Fw >= 35, True, 0),
                      ('aba de baixo nao encosta na da outra cabeceira (folga >= 30 mm)', C + 1 - 2 * Fw >= 30, True, 0)]
        cb.cotas_h = [(-Fw, 0, '%g' % Fw), (0, We, '%g' % We), (We, We + Fw, '%g' % Fw)]
        cb.cotas_v = [(-Fw, 0, '%g' % Fw), (0, He, '%g' % He)]
        st.pieces.append(cb)
    st.posicao_pecas = {
        'referencia': 'referencial do CORPO montado (JSON da peca corpo, antes do layout): Fundo no plano z = 0, Frente em y = 0, Costas em y = %g, boca para -Z, comprimento em x de 0 a %g' % (Lb, Cb),
        'cabeceira1': 'face da cabeceira no plano x = 0 (rente a ponta do corpo), abas para +x (para dentro); pe da cabeceira no Fundo, centrada no vao: aba de baixo no Fundo, AE na Frente, AD nas Costas (lado impresso para -x)',
        'cabeceira2': 'face no plano x = %g, abas para -x; aba de baixo no Fundo, AE nas Costas, AD na Frente (lado impresso para +x)' % Cb,
        'matrizes': {'nota': '(banca arte r1) p_corpo = M . [x, y, z, 1] com (x, y, z) no referencial PLANO da cabeceira ANTES do layout (painel P de (0,0) a (We,He), z = 0, abas dobram para -z); referencial do corpo plano antes do layout (Fundo em z = 0, boca para -z)',
                     'cabeceira1': [[0, 0, -1, 0], [1, 0, 0, R((Lb - We) / 2)], [0, -1, 0, 0], [0, 0, 0, 1]],
                     'cabeceira2': [[0, 0, 1, Cb], [-1, 0, 0, R((Lb + We) / 2)], [0, -1, 0, 0], [0, 0, 0, 1]]},
        'espessura_nota': 'modelo 3D de espessura zero: abas da cabeceira ficam t por dentro das paredes; na caixa real a face da cabeceira fica rente a borda do corpo'}
    st.params['ficha_faca'] = ('3 pecas na mesma faca (corpo + 2 cabeceiras, mesma direcao da onda: NAO girar 90 graus); faca de aco: pontes (nicks) a cargo do faqueiro, 0,4 mm onda B / 0,5 C / 0,8 BC, '
                               '2 por lado longo do corpo, 1 em cada aba lateral e 1 na aba de baixo (nunca no degrau do entalhe nem nos chanfros); mesa digital: sem pontes; vinco de ondulado (canal = regua + 1,5 t); '
                               'vinco lateral da cabeceira corre paralelo a onda: em onda C/BC usar regua 0,5 mm mais alta ou vinco duplo com 3 mm entre linhas; '
                               'espaco entre pecas no desenho = 34 mm (cotas); na chapa de producao aproximar para ~10 mm; aproveitamento ~85 a 93 por cento com as cabeceiras embaixo do corpo (quando cabe em 2050), ~72 a 75 por cento lado a lado')
    if alca == 'vazada':
        st.params['produto_max_mm'] = [R(C - 60.0), L, A]   # (banca vinco r1) ~30 mm livres atras de cada furo para os dedos
        st.params['aviso'] = 'Alca vazada na cabeceira (1 camada, carga passa pela cola das abas): ate ~8 kg em onda B, ~12 kg em onda C, ~18 kg em BC; topo sempre fechado com fita; deixar ~30 mm livres atras do furo para os dedos.'
    if alca == 'vazada' or respiro == 'sim':   # (banca corte r1)
        st.params['ficha_faca'] += ('; furos/fendas internos SEM pontes, borracha de expulsao dentro de cada furo (alca: 80 x 20, ~40 Shore; fenda: largura da fenda - 3 mm, ~1 mm afastada da lamina); '
                                    'mesa digital: cortar furos antes do contorno; cantos arredondados reais R14,7 (alca) e R5,9/R6,9 (fenda) por facetamento')
    st.layout = types.MethodType(_layout, st)
    return st


def _layout(self, gap=34):
    """corpo a esquerda; as 2 cabeceiras empilhadas a direita."""
    corpo, c1, c2 = self.pieces
    for pc in self.pieces: pc.orient_axes()
    _p0 = {pc.id: (pc.panels['B' if pc.id == 'corpo' else 'P'].pts[0]) for pc in self.pieces}
    b = corpo.bounds(); hc = c1.bounds()[3] - c1.bounds()[1]
    coluna = (b[3] - b[1]) + 2 * hc + 2 * 10.0 <= 2050 and (c1.bounds()[2] - c1.bounds()[0]) <= (b[2] - b[0])   # (banca corte r1) cabeceiras embaixo do corpo quando cabe na folha
    if coluna:
        y = 0.0
        for pc in (c2, c1):
            b = pc.bounds(); pc.translate(-b[0], y - b[1]); y = pc.bounds()[3] + gap
        b = corpo.bounds(); corpo.translate(-b[0], y - b[1])
    else:
        corpo.translate(-b[0], -b[1])
        xb = corpo.bounds()[2] + gap
        y = 0.0
        for pc in (c1, c2):
            b = pc.bounds(); pc.translate(xb - b[0], y - b[1])
            y = pc.bounds()[3] + gap
    # (banca arte r2) deslocamento do layout: coordenada no JSON = coordenada plana antes do layout + [dx, dy] (sem giro)
    self.posicao_pecas['deslocamento_layout'] = {pc.id: [R(pc.panels['B' if pc.id == 'corpo' else 'P'].pts[0][0] - _p0[pc.id][0]), R(pc.panels['B' if pc.id == 'corpo' else 'P'].pts[0][1] - _p0[pc.id][1])] for pc in self.pieces}
    self.posicao_pecas['matrizes']['nota'] += '; para usar as coordenadas do JSON, subtrair deslocamento_layout da peca antes de aplicar M (e do corpo depois, se usar o corpo do JSON)'
    self.params['layout_faca'] = 'cabeceiras embaixo do corpo (mesma coluna)' if coluna else 'cabeceiras ao lado do corpo'
    bb = [pc.bounds() for pc in self.pieces]
    self.params['folha_total_mm'] = '%.0f x %.0f' % (max(b[2] for b in bb) - min(b[0] for b in bb), max(b[3] for b in bb) - min(b[1] for b in bb))


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
