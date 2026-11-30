# -*- coding: utf-8 -*-
"""E0075 - Envelope rigido de cartao / papelao (rigid mailer, "nao dobre"): fotos, quadros finos, documentos, prints, discos.
Costas (base) + fundo de fole (vinco duplo, largura = espessura do conteudo) + Frente; 2 paredes laterais que saem das Costas
com aba de cola por dentro da Frente; parede de topo que sai da Frente e aba de fechar com fita autoadesiva por fora das Costas
(fecho=fita) ou lingueta que entra por dentro das Costas (fecho=lingueta, sem cola de fechar).
C x A = medida do CONTEUDO (largura x altura); L = espessura do conteudo (0 a 25 mm). Cartao 350-450 g (t 0,5-0,7) ou micro-ondulado.
Uso: python E0075_envelope_rigido.py C L A [t] [--var fecho=fita|lingueta]"""
from molderto import Structure, Piece, R, rect, fillet, cli
from molderto_pecas import cola_recuada

CODE, SLUG = 'E0075', 'envelope_rigido'
SIZES = [(150, 2, 210), (230, 5, 320), (310, 12, 310)]


def build(C, L, A, t=0.6, fecho='fita'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert fecho in ('fita', 'lingueta'), 'fecho = fita ou lingueta'
    assert 80 <= C <= 420 and 80 <= A <= 450, 'conteudo: C 80 a 420, A 80 a 450 mm'
    assert 0 <= L <= 25, 'espessura do conteudo L: 0 a 25 mm'
    assert 0.3 <= t <= 1.6, 'espessura do material 0,3 a 1,6 mm (cartao 300 g a micro-ondulado onda E)'
    W = R(C + 2 * t + 2.0)                      # folga 1 mm por lado; paredes laterais por fora do conteudo
    H = R(A + 2 * t + 2.0)                      # folga 1 mm em cima e embaixo (fundo e topo)
    g = R(max(L + 3 * t + 1.0, max(3.5, 3 * t) + t))  # (revisao geral 30/11) folga 1 mm + t da lingueta entre Costas e conteudo  # (banca 07h17) fole: vao sob a aba de cola g - 2t >= L; vincos paralelos >= max(3,5; 3t)
    gs = R(g - t)                               # parede lateral: aba de cola pousa por DENTRO da Frente
    gt = R(g + t) if fecho == 'fita' else R(g - t)   # parede de topo: aba de fechar por FORA (fita) ou por DENTRO (lingueta) das Costas
    ws = R(min(max(12.0, 0.08 * W), 18.0))      # aba de cola lateral
    ch = R(min(ws, 0.2 * H) * 0.9)              # pontas da aba de cola a ~45 graus
    ht = R(min(max(0.18 * H, 30.0), 55.0, 0.3 * H))      # aba de fechar
    nome_f = 'fita autoadesiva' if fecho == 'fita' else 'lingueta'
    st = Structure(CODE, SLUG, 'Envelope rígido (fecho com %s)' % nome_f,
                   'Rigid mailer envelope (%s closure)' % ('peel and seal strip' if fecho == 'fita' else 'tuck flap'), 'Envelopes',
                   'envelope rígido / rigid mailer (fundo de fole em vinco duplo, laterais com aba de cola por dentro, aba de fechar com fita ou lingueta)',
                   {'C': C, 'L': L, 'A': A, 'envelope_externo_CxA': '%gx%g' % (W, H)}, t,
                   'Cartão triplex/kraft 350 a 450 g (0,5 a 0,7 mm) ou micro-ondulado onda E/F até 1,6 mm (papelão cinza NÃO: racha no vinco)', {'fecho': fecho},
                   ['Vincar todas as linhas azuis. Os pares de vincos (fundo, laterais e topo) ficam a %g mm um do outro: dobrar cada vinco a 90 graus.' % g,
                    'Dobrar as 2 paredes laterais (saem das Costas) a 90 graus e as abas de cola para dentro.',
                    'Passar cola nas faixas verdes das abas laterais (lado impresso) e dobrar a Frente por cima pelo fundo de fole. Prensar 1 min.',
                    ('Colocar o conteúdo (%g x %g mm, até %g mm de espessura), dobrar a parede de topo e fechar a aba tirando o liner da fita autoadesiva (fica por fora das Costas).' % (C, A, L))
                    if fecho == 'fita' else
                    ('Colocar o conteúdo (%g x %g mm, até %g mm de espessura), dobrar a parede de topo e enfiar a lingueta por dentro das Costas (entre as Costas e o conteúdo).' % (C, A, L))])
    pc = Piece('envelope', 'Envelope', 'Envelope')
    # Costas (base) em (0,0)-(W,H); para baixo: fundo de fole G, Frente F, parede de topo T1, aba de fechar T2
    pc.add('K', 'Costas (remetente)', 'Back (sender)', 'face', rect(0, 0, W, H))
    pc.add('G', 'Fundo (fole)', 'Bottom gusset', 'face', rect(0, -g, W, 0), 'K', [(0, 0), (W, 0)], 90)
    yF = R(-g - H)
    pc.add('F', 'Frente (destinatário)', 'Front (address)', 'face', rect(0, yF, W, -g), 'G', [(0, -g), (W, -g)], 90)
    yT = R(yF - gt)
    pc.add('T1', 'Parede de topo', 'Top wall', 'face', rect(0, yT, W, yF), 'F', [(0, yF), (W, yF)], 90)
    if fecho == 'fita':
        e = 1.5; r = 6.0
        pts = fillet([(e, yT), (W - e, yT), (W - e, R(yT - ht)), (e, R(yT - ht))], {2: r, 3: r})
        pc.add('T2', 'Aba de fechar (fita)', 'Closing flap (peel and seal)', 'flap', pts, 'T1', [(e, yT), (W - e, yT)], 90)
    else:
        e = R(t + 1.5); r = 6.0                  # (banca 07h17) lingueta passa entre as paredes laterais em pe (por dentro)
        pts = fillet([(e, yT), (W - e, yT), (W - e - 3.0, R(yT - ht)), (e + 3.0, R(yT - ht))], {2: r, 3: r})
        pc.add('T2', 'Lingueta de fechar', 'Tuck flap', 'flap', pts, 'T1', [(e, yT), (W - e, yT)], 90)
    # paredes laterais (saem das Costas) + abas de cola
    for k, x0, sg, nm in (('SE', 0.0, -1, ('Parede lateral', 'Side wall')), ('SD', W, 1, ('Parede lateral', 'Side wall'))):
        x1 = R(x0 + sg * gs)
        pw = rect(min(x0, x1), 0, max(x0, x1), H)
        pc.add(k, nm[0], nm[1], 'face', pw, 'K', [(x0, 0), (x0, H)], 90)
        x2 = R(x1 + sg * ws)
        y0 = 1.0; y1 = R(H - 1.0)
        cpts = [(x1, y0), (x2, R(y0 + ch)), (x2, R(y1 - ch)), (x1, y1)]
        cpts = fillet(cpts, {1: 3.0, 2: 3.0})
        if sg > 0: cpts = cpts[::-1]
        ck = 'C' + k[1]
        pc.add(ck, 'Aba de cola lateral', 'Side glue flap', 'cola', cpts, k, [(x1, y0), (x1, y1)], 90)
        gp = cola_recuada(cpts, [(x1, y0), (x1, y1)], 2.0)
        pc.glue.append({'panel': ck, 'target': 'F', 'poly': gp, 'lado': 'frente', 'nota': 'cola no lado impresso da aba lateral; gruda por dentro da Frente'})
        pc.no_art.append({'poly': gp, 'motivo': 'cola', 'tipo': 'proibido'})
    # fecho
    if fecho == 'fita':
        yb0 = R(yT - ht + 5.0); yb1 = R(yb0 + 14.0)
        fita = rect(R(e + 6.0), yb0, R(W - e - 6.0), yb1)
        pc.glue.append({'panel': 'T2', 'target': 'K', 'poly': fita, 'lado': 'verso',
                        'nota': 'fita autoadesiva permanente com liner (14 mm), aplicada no verso da aba depois do corte; gruda por fora das Costas'})
        pc.no_art.append({'poly': rect(0, R(H - ht + 1.0), W, H), 'motivo': 'faixa das Costas coberta pela aba de fechar', 'tipo': 'evitar_texto'})
        pc.art.append({'panel': 'T2', 'up3d': (0, 1, 0), 'principal': False, 'nota': 'aba de fechar (por fora das Costas): faixa decorativa / lacre'})
    else:
        pc.no_art.append({'poly': pc.panels['T2'].pts, 'motivo': 'lingueta escondida (por dentro das Costas)', 'tipo': 'escondido_aceita_sangria'})
    pc.art.append({'panel': 'F', 'up3d': (0, 1, 0), 'principal': True, 'nota': 'Frente (destinatário / logo); texto de pé com a aba de fechar em cima'})
    pc.art.append({'panel': 'K', 'up3d': (0, 1, 0), 'principal': False, 'nota': 'Costas (remetente; "NÃO DOBRE")'})
    pc.so_cor += ['G', 'T1', 'SE', 'SD']
    pc.box = {'bbox': (0, W, 0, H, -g, 0), 'faces': ['x0', 'x1', 'y0', 'y1', 'z0', 'z1']}
    pc.checks += [('largura externa = conteudo + 2t + 2 mm de folga', W, C + 2 * t + 2, 0.01),
                  ('altura externa = conteudo + 2t + 2 mm de folga', H, A + 2 * t + 2, 0.01),
                  ('vao sob a aba de cola (fole - 2t) >= conteudo + t (lingueta) + 1 mm', g - 2 * t >= L + t + 1.0 - 0.001, True, 0),
                  ('vincos paralelos >= max(3,5; 3t) mm', min(g, gs, gt) >= max(3.5, 3 * t) - 0.001, True, 0),
                  ('parede lateral = fole - t (aba de cola por dentro da Frente)', gs, g - t, 0.01),
                  ('parede de topo = fole %s t' % ('+' if fecho == 'fita' else '-'), gt, g + t if fecho == 'fita' else g - t, 0.01),
                  ('aba de fechar <= 0,3 da altura', ht <= 0.3 * H + 0.01, True, 0)]
    if fecho == 'lingueta':
        pc.checks.append(('lingueta passa entre as paredes laterais (folga >= 1,5 mm por lado)', e - t >= 1.49, True, 0))
    pc.cotas_h = [(-gs - ws, -gs, '%g' % ws), (-gs, 0, '%g' % gs), (0, W, '%g' % W), (W, W + gs, '%g' % gs), (W + gs, W + gs + ws, '%g' % ws)]
    pc.cotas_v = [(R(yT - ht), yT, '%g' % ht), (yT, yF, '%g' % gt), (yF, -g, '%g' % H), (-g, 0, '%g' % g), (0, H, '%g' % H)]
    st.params['ficha_faca'] = ('vincos duplos a %g mm (régua 2 pt, canal = régua + 1,5 t ~ %g mm); fita autoadesiva aplicada depois do corte/vinco; '
                               'aba de fechar R 6, abas de cola R 3' % (g, R(0.71 + 1.5 * t)))
    if pc.bounds()[3] - pc.bounds()[1] > 1000 or pc.bounds()[2] - pc.bounds()[0] > 1000:
        st.params['ficha_faca'] += '; planificado > 1000 mm: só plotter ou faca de ondulado (não cabe em faca de cartucho 72x102)'
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
