# -*- coding: utf-8 -*-
"""E0122 - Caixa de papelao em cruz (one piece folder, FEFCO 0401). Peca unica, sem cola de montagem, fecha com fita.
Base C x L; Frente e Costas (lados C) sobem e continuam em abas de topo EXTERNAS; Laterais (lados L) sobem por dentro
da Frente/Costas e continuam em abas de topo INTERNAS. abas=encontro: as 4 abas se encontram no meio (fenda g = max(2; t)),
fecha com 1 fita no comprimento. abas=sobrepostas (0401 com abas externas sobrepostas): a aba das Costas cobre o topo todo.
C x L x A = medidas INTERNAS (produto + folga); a base soma +1 mm em C e L (folga de vinco, mesma regra da E0072).
Uso: python E0122_papelao_cruz_0401.py C L A [t] [--var abas=encontro|sobrepostas]"""
from molderto import Structure, Piece, R, rect, cli, fillet

CODE, SLUG = 'E0122', 'papelao_cruz_0401'
SIZES = [(200, 150, 60, 3.0), (300, 220, 100, 3.0), (400, 300, 160, 4.0)]


def _aba(x0, y0, x1, y1, livre, r=4.0, ch=0.0):
    """retangulo com os 2 cantos do lado 'livre' arredondados (R r) ou chanfrados a 45 graus (ch)."""
    if ch > 0:
        if livre == 'x0': return [(x1, y0), (x1, y1), (x0 + ch, y1), (x0, y1 - ch), (x0, y0 + ch), (x0 + ch, y0)]
        if livre == 'x1': return [(x0, y0), (x1 - ch, y0), (x1, y0 + ch), (x1, y1 - ch), (x1 - ch, y1), (x0, y1)]
    if livre == 'y0': pts = [(x0, y1), (x0, y0), (x1, y0), (x1, y1)]; k = (1, 2)
    else: pts = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]; k = (2, 3)
    return fillet(pts, {k[0]: r, k[1]: r})


def build(C, L, A, t=3.0, abas='encontro'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert abas in ('encontro', 'sobrepostas'), 'abas = encontro ou sobrepostas'
    assert 100 <= C <= 700 and 80 <= L <= 500 and 20 <= A <= 400, 'C 100 a 700, L 80 a 500, A 20 a 400 mm'
    assert L <= C, 'C e o lado maior (C >= L)'
    assert 1.5 <= t <= 7.0, 'espessura 1,5 a 7 mm (papelao ondulado E, B, C ou BC)'
    sob = abas == 'sobrepostas'
    Cb = R(C + t + 1.0); Lb = R(L + t + 1.0)       # vinco a vinco = interna + t + 1 mm de folga
    g = R(max(2.0, t))                              # fenda entre abas que se encontram (fita cobre)
    He = R(A + t + 1.0)                             # (banca vinco r1) Laterais: altura util A + 1 mm sob as abas internas (regra interna + t da base)
    Hf = R(He + t)                                  # Frente: aba externa por cima das abas internas
    Hb = R(He + 2 * t) if sob else Hf              # Costas: na sobreposta a aba das Costas passa por cima da aba da Frente
    ins = t                                         # Laterais entram entre Frente e Costas (folga t/2 por lado)
    De = R((Cb - g) / 2)                            # abas internas se encontram no meio do comprimento
    if sob:
        Wt1 = R(Lb - t - 1.0)                       # aba de baixo (Frente) para 1 mm antes da face interna das Costas
        Wt2 = R(Lb - 3.0)                           # tampa (Costas) recua 3 mm da quina da Frente
    else:
        Wt1 = Wt2 = R((Lb - g) / 2)                 # abas externas se encontram no meio da largura
    Wt = R(Cb + 2 * He + 2 * De); Ht = R(Lb + Hf + Hb + Wt1 + Wt2)
    assert max(Wt, Ht) <= 2050 and min(Wt, Ht) <= 1600, 'peca planificada %g x %g mm passa da folha maxima (2050 x 1600)' % (Wt, Ht)
    rr = 4.0 if t < 4 else 6.0
    st = Structure(CODE, SLUG, 'Caixa de papelão em cruz (peça única, FEFCO 0401)', 'One piece folder (FEFCO 0401, cross-wrap)', 'Papelão ondulado',
                   'FEFCO 0401 (one piece folder / caixa em cruz): Base + Frente e Costas com abas de topo externas + Laterais por dentro com abas de topo internas; '
                   + ('abas externas sobrepostas (a das Costas por fora)' if sob else '4 abas que se encontram no meio') + '; sem cola, fecha com fita',
                   {'C': C, 'L': L, 'A': A, 'posicao_uso': 'DEITADA sobre a Base; abertura (topo) para -Z no referencial 3D da montagem', 'para_cima_3d': [0, 0, -1],
                    'produto_max_mm': [C, L, A], 'folha_minima_mm': [Wt, Ht]}, t,
                   ('Papelão ondulado onda B (3 mm) ou C (4 mm); onda BC (7 mm) para produto pesado; onda E (1,5 mm) para itens leves e finos'),
                   ({'abas': 'sobrepostas'} if sob else {}),
                   ['Canal da onda PARALELO a C (vincos da Frente/Costas e das abas externas a favor da onda; os das Laterais cruzam a onda: pre-dobrar). Vincar todas as linhas azuis.',
                    'Colocar o produto deitado no centro da Base.',
                    'Levantar as 2 Laterais (ficam por dentro) e deitar as abas internas sobre o produto (as pontas se encontram no meio).',
                    'Levantar a Frente e as Costas por fora das Laterais e deitar as abas externas por cima das internas.',
                    ('Fechar com a aba das Costas por cima da aba da Frente e passar 1 fita ao longo da borda livre da tampa, descendo ~50 mm na Frente.' if sob else
                     'Fechar com 1 fita no comprimento sobre o encontro das abas externas, descendo ~50 mm em cada Lateral (ou fita em H para produto pesado).'),
                    ('Para abrir: cortar a fita na borda da tampa.' if sob else 'Para abrir: cortar a fita no encontro das abas.')])
    pc = Piece('caixa', 'Caixa', 'Box')
    pc.add('B', 'Base (por baixo)', 'Base (underside)', 'face', rect(0, 0, Cb, Lb))
    pc.add('F', 'Frente', 'Front', 'face', rect(0, -Hf, Cb, 0), 'B', [(0, 0), (Cb, 0)], 90)
    pc.add('T1', 'Aba externa da Frente' if not sob else 'Aba externa da Frente (de baixo)', 'Front outer flap', 'face' if not sob else 'aba',
           _aba(0, -Hf - Wt1, Cb, -Hf, 'y0', rr), 'F', [(0, -Hf), (Cb, -Hf)], 90,
           cover=(rect(0, -Hf - Lb / 2, Cb, -Hf) if not sob else None))
    pc.add('V', 'Costas', 'Back', 'face', rect(0, Lb, Cb, Lb + Hb), 'B', [(0, Lb), (Cb, Lb)], 90)
    pc.add('T2', 'Aba externa das Costas' if not sob else 'Tampa (aba externa das Costas, por cima)', 'Back outer flap' if not sob else 'Lid (back outer flap, over)', 'face',
           _aba(0, Lb + Hb, Cb, Lb + Hb + Wt2, 'y1', rr), 'V', [(0, Lb + Hb), (Cb, Lb + Hb)], 90,
           cover=rect(0, Lb + Hb, Cb, Lb + Hb + (Lb / 2 if not sob else Lb)))
    y0, y1 = R(ins), R(Lb - ins)
    PDp = [(0, 0), (0, Lb), (-ins, y1), (-He, y1), (-He, y0), (-ins, y0)]      # quina da base em chanfro 45 graus (E0072)
    PEp = [(Cb, 0), (Cb + ins, y0), (Cb + He, y0), (Cb + He, y1), (Cb + ins, y1), (Cb, Lb)]
    rc = 3.0 if t >= 4 else 2.0                     # (banca corte r1) R nos cantos de 135 graus do chanfro
    # (banca corte r2) canto concavo de 135 graus na quina da base (borda da Frente/Costas x chanfro): arco R1,5 (R2 se t >= 4) preenchendo o vao
    import math
    rq = 2.0 if t >= 4 else 1.5; dq = rq * math.tan(math.radians(22.5))
    def _arco(sx, sy, y0_):   # sx = lado (-1 PD / +1 PE), sy = +1 (quina de baixo, y=0) / -1 (quina de cima, y=Lb)
        x0_ = 0.0 if sx < 0 else Cb; cx, cy = x0_ + sx * rq, y0_ - sy * dq
        return [(R(cx - sx * rq * math.cos(math.radians(a_))), R(cy + sy * rq * math.sin(math.radians(a_)))) for a_ in (45, 33.75, 22.5, 11.25, 0)]
    aD0 = _arco(-1, 1, 0.0); aD1 = _arco(-1, -1, Lb); aE0 = _arco(1, 1, 0.0); aE1 = _arco(1, -1, Lb)
    PDp = [(0, 0), (0, Lb)] + aD1[::-1] + PDp[2:6] + aD0
    PEp = [(Cb, 0)] + aE0[::-1] + PEp[1:5] + aE1 + [(Cb, Lb)]
    iD = [PDp.index(q) for q in ((-ins, y1), (-ins, y0))]; iE = [PEp.index(q) for q in ((Cb + ins, y0), (Cb + ins, y1))]
    PDp = fillet(PDp, {iD[0]: rc, iD[1]: rc}); PEp = fillet(PEp, {iE[0]: rc, iE[1]: rc})
    pd = pc.add('PD', 'Lateral direita', 'Right side', 'face', PDp, 'B', [(0, 0), (0, Lb)], 90, cover=rect(-Hb, 0, 0, Lb))
    pe = pc.add('PE', 'Lateral esquerda', 'Left side', 'face', PEp, 'B', [(Cb, 0), (Cb, Lb)], 90, cover=rect(Cb, 0, Cb + Hb, Lb))
    vr = R(t + 1.0)
    pd.vinco_recuo = (vr, vr); pe.vinco_recuo = (vr, vr)
    pc.panels['F'].vinco_recuo = (1.0, 1.0); pc.panels['V'].vinco_recuo = (1.0, 1.0)   # (banca corte r1) vinco F/V para 1 mm antes da quina do chanfro
    ch = R(min(10.0, De / 4))
    ad = _aba(-He - De, y0, -He, y1, 'x0', ch=ch); ae = _aba(Cb + He, y0, Cb + He + De, y1, 'x1', ch=ch)
    ad = fillet(ad, {2: 2.0, 3: 2.0, 4: 2.0, 5: 2.0}); ae = fillet(ae, {1: 2.0, 2: 2.0, 3: 2.0, 4: 2.0})
    pc.add('AD', 'Aba interna', 'Inner flap', 'dust', ad, 'PD', [(-He, y0), (-He, y1)], 90)
    pc.add('AE', 'Aba interna', 'Inner flap', 'dust', ae, 'PE', [(Cb + He, y0), (Cb + He, y1)], 90)
    for k in ('AD', 'AE'):
        pc.no_art.append({'poly': pc.panels[k].pts, 'motivo': 'aba interna escondida (deita sobre o produto, sob as abas externas)', 'tipo': 'escondido_aceita_sangria'})
    if sob:
        pc.no_art.append({'poly': pc.panels['T1'].pts, 'motivo': 'aba de baixo escondida (fica sob a tampa)', 'tipo': 'escondido_aceita_sangria'})
        pc.no_art.append({'poly': rect(0, R(Lb + Hb + Wt2 - 25.0), Cb, Lb + Hb + Wt2), 'motivo': 'faixa da fita de fechamento (borda livre da tampa)', 'tipo': 'evitar_texto'})
        pc.no_art.append({'poly': rect(0, -Hf, Cb, R(-Hf + min(50.0, Hf / 2))), 'motivo': 'faixa da fita (desce ~50 mm no topo da Frente)', 'tipo': 'evitar_texto'})
    else:   # faixa da fita no encontro: sem texto (25 mm de cada borda livre)
        fz = 25.0
        pc.no_art.append({'poly': rect(0, -Hf - Wt1, Cb, R(-Hf - Wt1 + fz)), 'motivo': 'faixa da fita de fechamento (encontro das abas)', 'tipo': 'evitar_texto'})
        pc.no_art.append({'poly': rect(0, R(Lb + Hb + Wt2 - fz), Cb, Lb + Hb + Wt2), 'motivo': 'faixa da fita de fechamento (encontro das abas)', 'tipo': 'evitar_texto'})
        fd = R(min(50.0, He - 6)); ym0, ym1 = R(Lb / 2 - 30.0), R(Lb / 2 + 30.0)   # (banca arte r1) fita desce ~50 mm no meio das Laterais
        pc.no_art.append({'poly': rect(-He, ym0, R(-He + fd), ym1), 'motivo': 'faixa da fita (desce no meio da Lateral)', 'tipo': 'evitar_texto'})
        pc.no_art.append({'poly': rect(R(Cb + He - fd), ym0, Cb + He, ym1), 'motivo': 'faixa da fita (desce no meio da Lateral)', 'tipo': 'evitar_texto'})
    planos = {'z_abas_internas': (2, -He)}
    if sob: planos['z_aba_baixo'] = (2, -Hf)
    pc.box = {'bbox': (0, Cb, 0, Lb, -Hb, 0), 'faces': ['x0', 'x1', 'y0', 'y1', 'z0', 'z1'], 'planos_extra': planos}
    UP = (0, 0, -1)
    st.params['ficha_faca'] = ('pontes (nicks) 0,4 mm, 2 por lado nas abas; vinco 2 pt com canal = regua + 1,5 t; base com +1 mm de folga em C e L; '
                               'Laterais recuadas t de cada lado (entram entre Frente e Costas) com chanfro 45 graus na quina da base e vinco recuado t + 1; '
                               'fenda de encontro das abas %g mm; nesting em cruz: peças vizinhas giradas 180 graus encaixam os cantos vazios (aproveitamento ~55 a 65 por cento (peca em cruz); nesting intercalado ganha +5 a 8 por cento)' % g)
    if sob:
        pc.art.append({'panel': 'T2', 'up3d': (0, 1, 0), 'principal': True, 'nota': 'tampa (topo inteiro): logo lida de frente, para cima = para as Costas'})
    else:
        pc.art.append({'panel': 'T2', 'up3d': (0, 1, 0), 'principal': True, 'nota': 'metade de tras do topo (encontro das abas no meio, com fita): logo nesta metade, longe da faixa da fita; aviso ao cliente: a fita cruza o topo no meio - logo centrada na caixa = usar a Frente ou a variacao sobrepostas'})
        pc.art.append({'panel': 'T1', 'up3d': (0, 1, 0), 'principal': False, 'nota': 'metade da frente do topo (encontro no meio): texto curto/cor; faixa da fita sem texto'})
    pc.art.append({'panel': 'B', 'up3d': (0, 1, 0), 'principal': False, 'nota': 'face de BAIXO (externa); boa para etiqueta de envio'})
    for k, nota in (('F', 'Frente (logo alternativa; topo com faixa da fita na sobreposta)' if sob else 'Frente (logo alternativa, sem fita)'), ('V', 'Costas'),
                    ('PD', 'lateral direita' + ('' if sob else ' (fita desce ~50 mm no meio)')), ('PE', 'lateral esquerda' + ('' if sob else ' (fita desce ~50 mm no meio)'))):
        pc.art.append({'panel': k, 'up3d': UP, 'principal': False, 'nota': nota})
    if sob:
        lx0, lx1 = R(0.2 * Cb), R(0.8 * Cb); ly0, ly1 = R(Lb + Hb + 0.25 * Wt2), R(Lb + Hb + 0.70 * Wt2)
    else:
        lx0, lx1 = R(0.2 * Cb), R(0.8 * Cb); ly0, ly1 = R(Lb + Hb + 6.0), R(Lb + Hb + Wt2 - 25.0 - 3.0)
    pc.art[0]['area_logo'] = [(lx0, ly0), (lx1, ly0), (lx1, ly1), (lx0, ly1)]
    pc.checks += [('altura util sob as abas internas = A + 1', He - t, A + 1.0, 0.01), ('base vinco a vinco = C + t + 1', Cb, C + t + 1.0, 0.01), ('base vinco a vinco = L + t + 1', Lb, L + t + 1.0, 0.01),
                  ('abas internas: soma + fenda = comprimento da base', 2 * De + g, Cb, 0.02),
                  ('Frente = Lateral + t (aba externa por cima da interna)', Hf - He, t, 0.01),
                  ('aba interna >= 30 mm', De >= 30, True, 0), ('faixa da logo >= 20 mm', ly1 - ly0 >= 20, True, 0)]
    if sob:
        pc.checks += [('Costas = Frente + t (tampa por cima da aba de baixo)', Hb - Hf, t, 0.01),
                      ('aba de baixo nao bate nas Costas', Wt1, Lb - t - 1.0, 0.01)]
    else:
        pc.checks += [('abas externas: soma + fenda = largura da base', Wt1 + Wt2 + g, Lb, 0.02)]
    pc.cotas_h = [(-He - De, -He, '%g' % De), (-He, 0, '%g' % He), (0, Cb, '%g' % Cb), (Cb, Cb + He, '%g' % He), (Cb + He, Cb + He + De, '%g' % De)]
    pc.cotas_v = [(-Hf - Wt1, -Hf, '%g' % Wt1), (-Hf, 0, '%g' % Hf), (0, Lb, '%g' % Lb), (Lb, Lb + Hb, '%g' % Hb), (Lb + Hb, Lb + Hb + Wt2, '%g' % Wt2)]
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
