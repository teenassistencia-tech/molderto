# -*- coding: utf-8 -*-
"""E0072 - Envelope de papelao para livro (book wrap / envoltorio de e-commerce). Sem cola de montagem.
Base C x L (o livro deitado), 4 paredes que levantam em volta do livro (altura A = espessura do livro), abas de ponta que deitam
sobre o livro e 2 abas de topo de largura inteira que se sobrepoem (a de baixo sai da Frente, a de cima sai das Costas e fecha
com fita autoadesiva no verso). Micro-ondulado onda E (t 1,5) ou cartao/kraft 400 g (t 0,6).
C x L x A = medidas INTERNAS (livro + folga do usuario); a base soma mais 1 mm em C e em L (folga de vinco do ondulado, 29/11 09h17).
Uso: python E0072_envelope_livro.py C L A [t]"""
from molderto import Structure, Piece, R, rect, cli, fillet
from molderto_pecas import cola_recuada

CODE, SLUG = 'E0072', 'envelope_livro'
SIZES = [(160, 110, 20, 1.5), (230, 160, 30, 1.5), (300, 220, 50, 1.5)]


def _aba(x0, y0, x1, y1, livre, r=3.0, ch=0.0):
    """retangulo com os 2 cantos do lado 'livre' arredondados (R r) ou chanfrados a 45 graus (ch). livre in 'x0','x1','y0','y1'."""
    if ch > 0:
        if livre == 'x0': return [(x1, y0), (x1, y1), (x0 + ch, y1), (x0, y1 - ch), (x0, y0 + ch), (x0 + ch, y0)]
        if livre == 'x1': return [(x0, y0), (x1 - ch, y0), (x1, y0 + ch), (x1, y1 - ch), (x1 - ch, y1), (x0, y1)]
    if livre == 'y0': pts = [(x0, y1), (x0, y0), (x1, y0), (x1, y1)]; k = (1, 2)
    elif livre == 'y1': pts = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]; k = (2, 3)
    elif livre == 'x0': pts = [(x1, y0), (x1, y1), (x0, y1), (x0, y0)]; k = (2, 3)
    else: pts = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]; k = (1, 2)
    return fillet(pts, {k[0]: r, k[1]: r})


def build(C, L, A, t=1.5, abas='sim', alturas='1', passo=None):
    # (banca 28/11 22h17, vinco) abas=nao REMOVIDA: sem abas de ponta nada segura as paredes de ponta e o livro escapa
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert abas == 'sim', 'variacao abas=nao removida pela banca (paredes de ponta sem trava)'
    assert 80 <= C <= 450 and 60 <= L <= 350 and 10 <= A <= 100, 'C 80 a 450, L 60 a 350, A 10 a 100 mm'
    assert L <= C, 'C e o lado maior do livro (C >= L)'
    assert 0.3 <= t <= 3.0, 'espessura 0,3 a 3 mm'
    ond = t >= 1.0
    # (28/11 23h17) variacao 'alturas' = vincos multiplos de altura: 1 (fixa) | 2 | 3 posicoes; passo entre posicoes (mm)
    na = int(float(alturas)); p = float(passo) if passo is not None else R(max(10.0, 6 * t))   # (banca 23h17) padrao 10 mm; onda B (t 3) sobe para 6t = 18
    assert na in (1, 2, 3), 'alturas = 1, 2 ou 3'
    assert 5.0 <= p <= 25.0, 'passo entre alturas 5 a 25 mm'
    assert na == 1 or p >= 6 * t, 'passo entre alturas >= 6 x espessura (vinco das pontas cruza a onda: mais junto racha o liner)'
    k_max = na - 1; dz = R(k_max * p)
    assert A - dz >= 10, 'altura minima (A - (alturas-1) x passo) tem que ser >= 10 mm'
    assert not (A > 50 and t < 2.5), 'livro com A > 50 mm pede onda B (t >= 3): use t = 3'
    Cb = R(C + t + 1.0); Lb = R(L + t + 1.0)     # vinco a vinco = livro + t + 1 mm de folga (0,5 por lado; 29/11 09h17)
    He = R(A + t / 2)                            # paredes de ponta: abas de ponta deitam sobre o livro
    Hf = R(A + 1.5 * t)                          # Frente: aba de topo de baixo passa por cima das abas de ponta
    Hb = R(A + 2.5 * t)                          # Costas: aba de topo de cima passa por cima da de baixo
    ins = t                                      # paredes de ponta entram entre Frente e Costas (folga t/2 por lado)
    Wt1 = R(Lb - t - 1.0 - dz)                   # aba de baixo para 1 mm antes da face interna das Costas (na posicao mais baixa, com alturas > 1)
    Wt2 = R(Lb - 3.0 - dz)                            # (banca vinco) borda livre da tampa recua 3 mm da quina da Frente (nao engancha no transporte)
    De = R(min(0.35 * C, 80.0) - dz) if abas == 'sim' else 0.0   # (alturas > 1) a faixa da parede acima do vinco baixo vira parte da aba
    assert De >= 15, 'C pequeno para %d alturas: aba de ponta < 15 mm (use menos alturas ou passo menor)' % na
    rr = 3.0 if not ond else 4.0
    st = Structure(CODE, SLUG, 'Envelope de papelão para livro (book wrap)', 'Book wrap mailer', 'Caixas de envio',
                   'envoltorio para livro (book wrap, familia FEFCO 04): base + 4 paredes dobradas, abas de topo sobrepostas, sem cola de montagem, fecho por fita autoadesiva',
                   {'C': C, 'L': L, 'A': A, 'posicao_uso': 'DEITADO sobre a Base; abertura (topo) para -Z no referencial 3D da montagem', 'para_cima_3d': [0, 0, -1],
                    'livro_max_mm': [C, L, A]}, t,
                   ('Micro-ondulado onda E (1,5 mm) kraft ou branco; para livro acima de 1 kg ou A > 50 mm, onda B (3 mm)' if ond else
                    'Cartao kraft/duplex 400 g (livros finos ate ~300 g; para Correios prefira a versao em micro-ondulado, t 1,5)'),
                   ({'alturas': '%d' % na, 'passo': '%g' % p} if na > 1 else {}),
                   [('Canal da onda PARALELO a C (os 4 vincos longos - Frente, Costas e abas de topo - correm a favor da onda; os vincos das pontas cruzam a onda: pre-dobrar). ' if ond else 'Fibra do cartao paralela a C (a favor dos vincos longos). ') + 'Vincar todas as linhas azuis (no ondulado, pre-dobrar cada vinco).',
                    'Colocar o livro deitado sobre a Base.',
                    'Levantar as 2 paredes de ponta (Lateral esquerda e direita)' + (' e deitar as abas de ponta sobre o livro.' if abas == 'sim' else '.'),
                    'Levantar a Frente e deitar a aba de topo de baixo sobre o livro.',
                    'Levantar as Costas, tirar o papel protetor das 2 faixas de fita autoadesiva e fechar a tampa, apertando as faixas sobre a aba de baixo.',
                    'Para abrir: puxar a aba de cima pela borda (ou cortar a fita). Opcional: fita de arquear/etiqueta nas pontas.'])
    pc = Piece('envelope', 'Envelope', 'Wrap')
    pc.add('B', 'Base (por baixo)', 'Base (underside)', 'face', rect(0, 0, Cb, Lb))
    # Frente (y < 0) e aba de topo de baixo
    pc.add('F', 'Frente', 'Front', 'face', rect(0, -Hf, Cb, 0), 'B', [(0, 0), (Cb, 0)], 90)
    pc.add('T1', 'Aba de topo (de baixo)', 'Top flap (under)', 'aba', _aba(0, -Hf - Wt1, Cb, -Hf, 'y0', rr), 'F', [(0, -Hf), (Cb, -Hf)], 90)
    # Costas (y > Lb) e aba de topo de cima (fecha)
    pc.add('V', 'Costas', 'Back', 'face', rect(0, Lb, Cb, Lb + Hb), 'B', [(0, Lb), (Cb, Lb)], 90)
    pc.add('T2', 'Tampa (aba de topo de cima)', 'Lid (top flap, over)', 'face', _aba(0, Lb + Hb, Cb, Lb + Hb + Wt2, 'y1', rr), 'V', [(0, Lb + Hb), (Cb, Lb + Hb)], 90,
           cover=rect(0, Lb + Hb, Cb, Lb + Hb + Lb))   # cobertura: a faixa de 3 mm junto da Frente e fechada pela aba de baixo + topo da Frente
    # paredes de ponta (peca vista por baixo: x < 0 = Lateral DIREITA da caixa montada vista de frente)
    y0, y1 = R(ins), R(Lb - ins)
    # (banca 28/11 22h17, corte) quina da base: chanfro 45 graus (0,0) -> (-t, t) no lugar do degrau de t (canto concavo vivo rasgava no onda E);
    # vinco da parede de ponta recuado t + 1 mm de cada ponta (0,5 + t/2 no cartao)
    PDp = [(0, 0), (0, Lb), (-ins, y1), (-He, y1), (-He, y0), (-ins, y0)]
    PEp = [(Cb, 0), (Cb + ins, y0), (Cb + He, y0), (Cb + He, y1), (Cb + ins, y1), (Cb, Lb)]
    pd = pc.add('PD', 'Lateral direita', 'Right side', 'face', PDp, 'B', [(0, 0), (0, Lb)], 90, cover=rect(-Hb, 0, 0, Lb))
    pe = pc.add('PE', 'Lateral esquerda', 'Left side', 'face', PEp, 'B', [(Cb, 0), (Cb, Lb)], 90, cover=rect(Cb, 0, Cb + Hb, Lb))
    vr = R(t + 1.0) if ond else R(t + 0.5)
    pd.vinco_recuo = (vr, vr); pe.vinco_recuo = (vr, vr)
    ch = R(min(10.0, De / 3)) if De else 0
    if De:
        ad = _aba(-He - De, y0, -He, y1, 'x0', ch=ch); ae = _aba(Cb + He, y0, Cb + He + De, y1, 'x1', ch=ch)
        ad = fillet(ad, {2: 2.0, 3: 2.0, 4: 2.0, 5: 2.0}); ae = fillet(ae, {1: 2.0, 2: 2.0, 3: 2.0, 4: 2.0})   # (banca corte) R2 nos cantos de 135 graus
        pc.add('AD', 'Aba de ponta', 'End flap', 'dust', ad, 'PD', [(-He, y0), (-He, y1)], 90)
        pc.add('AE', 'Aba de ponta', 'End flap', 'dust', ae, 'PE', [(Cb + He, y0), (Cb + He, y1)], 90)
        for k in ('AD', 'AE'):
            pc.no_art.append({'poly': pc.panels[k].pts, 'motivo': 'aba escondida (deita sobre o livro, sob as abas de topo)', 'tipo': 'escondido_aceita_sangria'})
    if na == 1:
        pc.no_art.append({'poly': pc.panels['T1'].pts, 'motivo': 'aba escondida (fica sob a tampa)', 'tipo': 'escondido_aceita_sangria'})
    else:   # (banca 23h17) tampa encurtada dz: na altura cheia uma faixa de dz + 3 mm da aba de baixo fica a vista junto da Frente
        yv = R(-Hf - (dz + 3.0))
        pc.no_art.append({'poly': rect(0, -Hf - Wt1, Cb, R(yv - 3.0)), 'motivo': 'aba escondida (fica sob a tampa)', 'tipo': 'escondido_aceita_sangria'})
        pc.no_art.append({'poly': rect(0, R(yv - 3.0), Cb, -Hf), 'motivo': 'faixa da aba de baixo a vista na altura cheia (junto da Frente): so cor continua com a tampa', 'tipo': 'evitar_texto'})
        pc.so_cor.append('T1')
        pc.so_cor_info = {'T1': {'cor_de': 'T2', 'visivel': rect(0, yv, Cb, -Hf), 'nota': 'so a faixa de dz + 3 mm junto da Frente fica a vista (altura cheia); mesma cor/fundo da tampa'}}
    # fita autoadesiva no VERSO da tampa, junto da borda livre; pousa na aba de baixo
    fw = 15.0 if ond else 12.0
    fy1 = Lb + Hb + Wt2 - 6.0; fy0 = fy1 - fw
    # (banca 23h17) alturas > 1: tampa encurtada dz (nunca passa da Frente); as 2 faixas de fita tem que pousar na aba de baixo tambem na altura CHEIA
    assert (dz + 3.0 + 6.0 + fw + 34.0) + 5.0 <= Wt1, 'L pequeno para %d alturas (a fita nao pousa na aba de baixo): use menos alturas ou passo menor' % na
    fx0, fx1 = 20.0, Cb - 20.0
    for k_, dy in enumerate((0.0, 34.0)):   # (banca vinco) 2 faixas: junto da borda e a 40 mm dela
        fita = rect(fx0, fy0 - dy, fx1, fy1 - dy)
        pc.glue.append({'panel': 'T2', 'target': 'T1', 'poly': fita, 'lado': 'verso',
                        'nota': 'faixa %d de fita autoadesiva com papel protetor (ou hot-melt pressure-sensitive) no VERSO da tampa; pousa na aba de topo de baixo. '
                                'A face impressa da tampa nao recebe cola (arte livre).' % (k_ + 1)})
    # ---- teste 3D: abertura para -z; planos internos das abas empilhadas
    if na > 1:
        assert He - dz >= ins + 4, 'altura minima pequena demais para as paredes de ponta'
        from shapely.geometry import Polygon as _P, box as _b
        for k in range(1, na):
            d = R(k * p); tag = '%d' % k
            pc.vincos_extra.append({'id': 'hF' + tag, 'pts': [(0, R(-(Hf - d))), (Cb, R(-(Hf - d)))], 'nota': 'Frente: vinco de altura -%g mm' % d})
            pc.vincos_extra.append({'id': 'hV' + tag, 'pts': [(0, R(Lb + Hb - d)), (Cb, R(Lb + Hb - d))], 'nota': 'Costas: vinco de altura -%g mm' % d})
            pc.vincos_extra.append({'id': 'hD' + tag, 'pts': [(R(-(He - d)), y0), (R(-(He - d)), y1)], 'nota': 'Lateral direita: vinco de altura -%g mm' % d})
            pc.vincos_extra.append({'id': 'hE' + tag, 'pts': [(R(Cb + He - d), y0), (R(Cb + He - d), y1)], 'nota': 'Lateral esquerda: vinco de altura -%g mm' % d})
        # (banca 23h17) faixa das Costas acima do vinco mais baixo deita no topo (junto da dobradica) nas alturas baixas: so cor
        pc.no_art.append({'poly': rect(0, R(Lb + Hb - dz), Cb, Lb + Hb), 'motivo': 'faixa das Costas que deita no topo nas alturas baixas (usar cor continua com a tampa)', 'tipo': 'evitar_texto'})
        vis = {'F': rect(0, R(-(Hf - dz)), Cb, 0), 'V': rect(0, Lb, Cb, R(Lb + Hb - dz)),
               'PD': [(R(x), R(yy)) for x, yy in _P(PDp).intersection(_b(-(He - dz), -1, 1, Lb + 1)).exterior.coords[:-1]],
               'PE': [(R(x), R(yy)) for x, yy in _P(PEp).intersection(_b(Cb - 1, -1, Cb + He - dz, Lb + 1)).exterior.coords[:-1]]}
        st.params['alturas_mm'] = [R(A - k * p) for k in range(na)]
        st.montagem.insert(1, 'Alturas reguladas: medir o livro e escolher o vinco de altura (%s mm). Nas posicoes baixas, dobrar as 4 paredes no vinco escolhido (a faixa de cima deita junto com as abas) e feche normalmente (a tampa e a aba de baixo ja cabem em todas as alturas; na altura cheia aparece uma faixa da aba de baixo junto da Frente).' % ' / '.join('%g' % v for v in st.params['alturas_mm']))
    else:
        vis = {}
    pc.box = {'bbox': (0, Cb, 0, Lb, -Hb, 0), 'faces': ['x0', 'x1', 'y0', 'y1', 'z0', 'z1'],
              'planos_extra': {'z_abas_ponta': (2, -He), 'z_aba_baixo': (2, -Hf)}}
    UP = (0, 0, -1)
    st.params['ficha_faca'] = ('pontes (nicks) 0,4 mm, 2 por lado nas abas; vinco 2 pt com canal = regua + 1,5 t (onda E 1,5: ~3 mm; cartao 0,6: ~1,6 mm); base com +1 mm de folga em C e L; altura justa: as abas de ponta apertam o livro ~t/2 na altura (A ja inclui a folga do usuario); '
                               'alturas > 1: pre-dobrar os vincos de altura das pontas (cruzam a onda), regua 2 pt, mesmo canal; fita autoadesiva aplicada depois do corte/vinco; nesting: colunas alternadas deslocadas ~L + Hb (paredes/abas de ponta no vao ao lado da tampa da vizinha) ~ 85 por cento de aproveitamento')
    pc.art.append({'panel': 'T2', 'up3d': (0, 1, 0), 'principal': True, 'nota': 'tampa (topo): logo lida de frente, para cima = para as Costas'})
    pc.art.append({'panel': 'B', 'up3d': (0, 1, 0), 'principal': False, 'nota': 'face de BAIXO (externa); boa para etiqueta de envio/remetente. Vista com a caixa virada pelo eixo C: topo do texto = Costas'})
    for k, nota in (('F', 'Frente (borda da tampa fica aqui)'), ('V', 'Costas (dobradica da tampa)'), ('PD', 'lateral direita'), ('PE', 'lateral esquerda')):
        if k in ('PD', 'PE') and He - 6 < 18: nota += ' (faixa segura baixa: so texto curto ou cor)'
        if k in vis: nota += ' (alturas reguladas: so a faixa ate o vinco mais baixo fica sempre visivel)'
        pc.art.append({'panel': k, 'up3d': UP, 'principal': False, 'nota': nota, **({'visivel': vis[k]} if k in vis else {})})
    # area da logo na tampa: retangulo central, longe da borda da fita
    lx0, lx1 = R(0.2 * Cb), R(0.8 * Cb)
    ly0, ly1 = R(Lb + Hb + 0.25 * Wt2), R(Lb + Hb + 0.70 * Wt2)
    pc.art[0]['area_logo'] = [(lx0, ly0), (lx1, ly0), (lx1, ly1), (lx0, ly1)]
    pc.checks += [('base vinco a vinco = C + t + 1 (folga)', Cb, C + t + 1.0, 0.01),
                  ('aba de baixo cabe na posicao mais baixa', Wt1 + dz, Lb - t - 1.0, 0.01), ('base vinco a vinco = L + t + 1 (folga)', Lb, L + t + 1.0, 0.01),
                  ('Costas = Frente + t (tampa por cima da aba de baixo)', Hb - Hf, t, 0.01),
                  ('abas de ponta nao se encontram (folga >= 10 mm) na posicao mais baixa', C - 2 * (De + dz) >= 10, True, 0)]
    for k in range(na):   # (banca 23h17, vinco) conferencia de cada posicao de altura (o 3D monta so a cheia)
        d = k * p
        pc.checks += [('altura %g: aba de baixo nao bate nas Costas' % (A - d), d + Wt1 <= Lb - t - 1.0 + 0.01, True, 0),
                      ('altura %g: tampa nao passa da Frente' % (A - d), d + Wt2 <= Lb - 3.0 + 0.01, True, 0),
                      ('altura %g: as 2 faixas de fita pousam na aba de baixo' % (A - d), (3.0 + dz - d) + 6.0 + fw + 34.0 + 5.0 <= d + Wt1, True, 0),
                      ('altura %g: abas de ponta com folga >= 10 mm' % (A - d), C - 2 * (De + d) >= 10, True, 0)]
    pc.cotas_h = ([(-He - De, -He, '%g' % De)] if De else []) + [(-He, 0, '%g' % He), (0, Cb, '%g' % Cb), (Cb, Cb + He, '%g' % He)] + ([(Cb + He, Cb + He + De, '%g' % De)] if De else [])
    pc.cotas_v = [(-Hf - Wt1, -Hf, '%g' % Wt1), (-Hf, 0, '%g' % Hf), (0, Lb, '%g' % Lb), (Lb, Lb + Hb, '%g' % Hb), (Lb + Hb, Lb + Hb + Wt2, '%g' % Wt2)]
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
