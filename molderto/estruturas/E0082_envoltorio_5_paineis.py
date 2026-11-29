# -*- coding: utf-8 -*-
"""E0082 - Caixa envoltorio de 5 paineis para itens longos (five panel folder / five panel wrap, familia FEFCO 04 - tipo 0409/0410).
Peca unica de papelao ondulado que ENVOLVE o produto: Costas | Fundo | Frente | Tampa | Aba de fechamento (5 paineis ao longo de C).
Cabeceiras: o Fundo levanta a parede de ponta, as abas de po das laterais entram por dentro e a Tampa desce uma aba por fora.
Uso: produtos longos e estreitos (poster em tubo, ferramenta, perfil, barra, luminaria, varal, tripe, guarda-chuva, kit de pecas).
C x L x A = medidas INTERNAS (C = comprimento, o lado maior). Onda E (1,5) ate A 60; onda B (3) acima.
fecho=fita (envolve o produto e fecha com fita adesiva) | cola (aba de fechamento colada nas Costas na fabrica: vira tubo, carrega pelas pontas)
Uso: python E0082_envoltorio_5_paineis.py C L A [t] [--var fecho=fita|cola]"""
from molderto import Structure, Piece, R, rect, fillet, cli
from molderto_pecas import cola_recuada

CODE, SLUG = 'E0082', 'envoltorio_5_paineis'
SIZES = [(300, 60, 40, 1.5), (600, 100, 60, 1.5), (1000, 150, 100, 3.0)]


def build(C, L, A, t=1.5, fecho='fita'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert fecho in ('fita', 'cola'), 'fecho = fita ou cola'
    assert 150 <= C <= 1500 and 30 <= L <= 400 and 20 <= A <= 300, 'C 150 a 1500, L 30 a 400, A 20 a 300 mm'
    assert 1.0 <= t <= 5.0, 'espessura 1 a 5 mm (papelao ondulado onda E, B ou C)'
    assert C >= 1.5 * max(L, A), 'envoltorio e para item LONGO: C >= 1,5 x o maior entre L e A (para caixa curta use E0011 / E0036)'
    assert not (A > 60 and t < 2.5), 'A > 60 mm pede onda B (t >= 3)'
    assert not (C > 800 and t < 2.5), 'C > 800 mm pede onda B (t >= 3): onda E nao segura o comprimento'
    Fy = R(L + 2 * t + 1.0)          # Fundo vinco a vinco: L + 2t (as laterais dobram para dentro) + 1 mm de folga
    Cb = R(C + 4 * t + 1.0)          # comprimento: parede de ponta (t) + aba de po (t) em cada ponta + 1 mm de folga
    HF = R(A + 2 * t + 1.0)          # (banca vinco) Frente vinco a vinco: dobra nas 2 pontas (Fundo e Tampa) -> A + 2t + 1 mm de folga
    HV = R(HF - t)                   # (banca vinco) Costas: borda livre rente a face interna da Tampa
    Hl = HF
    Hf = R(A + t / 2 + 1.0)          # parede de ponta (aba do Fundo): para t/2 abaixo da face interna da Tampa
    Ty = R(Fy + t)                   # Tampa: do vinco da Frente ate a face externa das Costas
    Ha = R(HF - 3.0)                 # aba de fechamento: borda livre 3 mm acima da quina do Fundo (nao engancha no transporte)
    Ht = R(min(Hf - 3.0, max(20.0, 0.5 * A)))   # aba da Tampa na cabeceira (por fora da parede de ponta)
    g = R(2 * t)                     # fenda de fundo reto entre aba de po e Fundo/Tampa
    Dw = R((Fy - 2 * t) / 2.0 - 1.5) # aba de po: as 2 de cada ponta param 3 mm uma da outra
    Hd = R(HV - 2 * g)               # altura da aba de po (igual nas Costas e na Frente)
    assert Hd >= 12, 'A pequena demais para a espessura (aba de po < 12 mm)'
    assert Dw >= 10, 'L pequena demais (aba de po < 10 mm)'
    c = R(t + 1.0)                   # recuo/chanfro das abas de cabeceira junto das quinas
    rr = 4.0
    st = Structure(CODE, SLUG, 'Caixa envoltório 5 painéis (itens longos)', 'Five panel folder (long items wrap)', 'Papelão ondulado',
                   'five panel folder / five panel wrap (familia FEFCO 04, tipo 0409/0410): Costas, Fundo, Frente, Tampa e aba de fechamento sobre as Costas; cabeceiras com parede de ponta do Fundo, abas de po das laterais por dentro e aba da Tampa por fora',
                   {'C': C, 'L': L, 'A': A, 'posicao_uso': 'DEITADA sobre o Fundo; Tampa para -Z no referencial 3D da montagem', 'para_cima_3d': [0, 0, -1],
                    'produto_max_mm': [C, L, A]}, t,
                   (('Micro-ondulado onda F/N (~1 mm) kraft ou branco (itens leves);' if t < 1.3 else 'Micro-ondulado onda E (1,5 mm) kraft ou branco;') + '  onda B (3 mm) para A > 60 mm, C > 800 mm ou produto acima de 2 kg' if t < 2.5 else
                    'Papelao ondulado onda B (3 mm) ou C (4 mm), kraft; C > 1200 mm ou produto acima de 5 kg: onda C ou BC (parede dupla)'),
                   {'fecho': fecho},
                   ['Canal da onda PARALELO a C (os 4 vincos longos correm a favor da onda; os vincos das cabeceiras cruzam a onda: pre-dobrar). Vincar todas as linhas azuis.',
                    'Deitar o produto sobre o Fundo (centralizado no comprimento).',
                    'Levantar as Costas e a Frente e dobrar as 4 abas de po para dentro, nas pontas.',
                    'Levantar as 2 paredes de ponta (abas do Fundo) por fora das abas de po.',
                    'Fechar a Tampa (desce da Frente) e dobrar as 2 abas da Tampa por fora das paredes de ponta.',
                    'Descer a Aba de fechamento por fora das Costas e fechar com fita adesiva ao longo da borda dela e uma faixa em cada cabeceira (sobre a aba da Tampa). A caixa NAO tem trava propria: sem fita ela nao fica fechada.'])
    if fecho == 'cola':
        st.montagem = [st.montagem[0],
                       'Na fabrica: dobrar a Tampa e colar a Aba de fechamento por fora das Costas (faixa verde no verso da aba). A caixa sai como um tubo achatado.',
                       'Abrir o tubo, fechar UMA cabeceira: abas de po para dentro, parede de ponta do Fundo para cima e aba da Tampa por fora (fita).',
                       'Colocar o produto pela outra ponta e fechar a segunda cabeceira do mesmo jeito; uma faixa de fita em cada cabeceira.']
    pc = Piece('envoltorio', 'Envoltório', 'Wrap')
    # Fundo (raiz, visto por baixo) x 0..Cb, y 0..Fy
    pc.add('B', 'Fundo (por baixo)', 'Bottom (underside)', 'face', rect(0, 0, Cb, Fy))
    # Costas (y < 0) e Frente (y > Fy): x de t a Cb - t (as abas de po dobram na ponta delas, por dentro da parede de ponta)
    pc.add('V', 'Costas', 'Back', 'face', fillet([(t, 0), (t, -HV), (Cb - t, -HV), (Cb - t, 0)], {1: 2.0, 2: 2.0}), 'B', [(t, 0), (Cb - t, 0)], 90)   # (banca corte) R2 nos cantos livres
    pc.add('F', 'Frente', 'Front', 'face', rect(t, Fy, Cb - t, Fy + Hl), 'B', [(t, Fy), (Cb - t, Fy)], 90)
    yT0 = R(Fy + Hl); yT1 = R(yT0 + Ty)
    # Tampa: x de -t a Cb + t (as abas dela descem por fora das paredes de ponta); vertices do vinco no contorno
    pc.add('T', 'Tampa', 'Lid', 'face', [(-t, yT0), (t, yT0), (Cb - t, yT0), (Cb + t, yT0), (Cb + t, yT1), (Cb - t, yT1), (t, yT1), (-t, yT1)],
           'F', [(t, yT0), (Cb - t, yT0)], 90)
    # Aba de fechamento (sobre as Costas, por fora)
    af = fillet([(t, yT1), (Cb - t, yT1), (Cb - t, R(yT1 + Ha)), (t, R(yT1 + Ha))], {2: rr, 3: rr})
    pc.add('AF', 'Aba de fechamento', 'Closing flap', 'aba', af, 'T', [(t, yT1), (Cb - t, yT1)], 90)
    # paredes de ponta (abas do Fundo) com chanfro 45 graus na quina e vinco recuado (licao E0072)
    vr = R(t + 1.0)
    CEp = [(0, 0), (0, Fy), (-t, R(Fy - t)), (-Hf, R(Fy - t)), (-Hf, t), (-t, t)]
    CDp = [(Cb, 0), (Cb + t, t), (Cb + Hf, t), (Cb + Hf, R(Fy - t)), (Cb + t, R(Fy - t)), (Cb, Fy)]
    ce = pc.add('CE', 'Cabeceira esquerda', 'Left end wall', 'face', fillet(CEp, {3: rr, 4: rr}), 'B', [(0, 0), (0, Fy)], 90,
                cover=[(0, 0), (0, Fy), (-Hf, Fy), (-Hf, 0)])   # cobertura p/ teste 3D: quinas chanfradas (t) e R4 ficam atras das laterais / sob a aba da Tampa
    cd = pc.add('CD', 'Cabeceira direita', 'Right end wall', 'face', fillet(CDp, {2: rr, 3: rr}), 'B', [(Cb, 0), (Cb, Fy)], 90,
                cover=[(Cb, 0), (Cb + Hf, 0), (Cb + Hf, Fy), (Cb, Fy)])
    ce.vinco_recuo = (vr, vr); cd.vinco_recuo = (vr, vr)
    # abas de po (Costas e Frente, nas 2 pontas): fenda de fundo reto 2t junto do Fundo e da Tampa
    po = {}
    for lat, y0, y1 in (('V', -g - Hd, -g), ('F', Fy + g, Fy + g + Hd)):
        y0, y1 = R(y0), R(y1)
        for lado, xs, sg in (('E', t, -1), ('D', Cb - t, 1)):
            xf = R(xs + sg * Dw)
            pts = [(xs, y0), (xs, y1), (xf, y1), (xf, y0)] if sg < 0 else [(xs, y1), (xs, y0), (xf, y0), (xf, y1)]
            pts = fillet(pts, {2: rr, 3: rr})
            pid = 'P' + lat + lado
            nm = 'Aba de pó (%s, %s)' % ('Costas' if lat == 'V' else 'Frente', 'esq.' if lado == 'E' else 'dir.')
            pc.add(pid, nm, 'Dust flap', 'aba', pts, lat, [(xs, y0), (xs, y1)], 90)
            po[pid] = pts
            pc.no_art.append({'poly': pts, 'motivo': 'aba de pó (por dentro da cabeceira)', 'tipo': 'escondido_aceita_sangria'})
    # abas da Tampa nas cabeceiras (por fora da parede de ponta)
    for lado, xs, sg in (('E', -t, -1), ('D', Cb + t, 1)):
        xf = R(xs + sg * Ht)
        a0, a1 = R(yT0 + c), R(yT1 - c)
        if sg < 0: pts = [(xs, a1), (xs, a0), (R(xs - c), R(a0 + c)), (xf, R(a0 + c)), (xf, R(a1 - c)), (R(xs - c), R(a1 - c))]; fr = {3: rr, 4: rr}
        else: pts = [(xs, a0), (xs, a1), (R(xs + c), R(a1 - c)), (xf, R(a1 - c)), (xf, R(a0 + c)), (R(xs + c), R(a0 + c))]; fr = {3: rr, 4: rr}
        pts = fillet(pts, fr)
        pc.add('T' + lado, 'Aba da tampa (%s)' % ('esq.' if lado == 'E' else 'dir.'), 'Lid end flap', 'aba', pts, 'T', [(xs, a1), (xs, a0)] if sg < 0 else [(xs, a0), (xs, a1)], 90,
               cover=[(xs, yT0), (xs, yT1), (xf, yT1), (xf, yT0)])   # cobertura p/ teste 3D: recuos/chanfros (t + 1) ficam sobre as quinas das laterais
    # cola (fecho=cola): verso da aba de fechamento sobre o lado impresso das Costas
    if fecho == 'cola':
        gp = cola_recuada(af, [(t, yT1), (Cb - t, yT1)], R(t + 1.0))
        pc.glue.append({'panel': 'AF', 'target': 'V', 'poly': gp, 'lado': 'verso',
                        'nota': 'cola no VERSO da aba de fechamento; gruda por fora das Costas (lado impresso das Costas fica escondido)'})
    # Costas ficam escondidas sob a aba de fechamento (so a faixa de 3 mm junto do Fundo aparece): so cor
    pc.so_cor = ['V']
    pc.so_cor_info = {'V': {'cor_de': 'AF', 'visivel': rect(t, -3.0, Cb - t, 0), 'barra_sangria': True, 'nota': 'Costas cobertas pela Aba de fechamento; so a faixa de 3 mm junto do Fundo fica a vista (mesma cor da aba)' + ('; SEM impressao sob a cola' if fecho == 'cola' else '')}}
    if fecho == 'cola':   # (banca arte) area que recebe cola nas Costas: sem tinta/verniz/laminacao
        pc.no_art.append({'poly': rect(t, -HV, Cb - t, -3.0), 'motivo': 'recebe a cola da aba de fechamento (sem tinta, verniz ou laminacao)', 'tipo': 'proibido'})
    pc.no_art.append({'poly': rect(t, -HV, Cb - t, -3.0), 'motivo': 'Costas cobertas pela aba de fechamento' + (' (recebe cola)' if fecho == 'cola' else ''), 'tipo': 'evitar_texto'})
    # parte de cima das paredes de ponta fica coberta pela aba da Tampa
    pc.no_art.append({'poly': rect(-Hf, t, -(Hl - Ht), R(Fy - t)), 'motivo': 'coberto pela aba da Tampa (cabeceira)', 'tipo': 'evitar_texto'})
    pc.no_art.append({'poly': rect(Cb + (Hl - Ht), t, Cb + Hf, R(Fy - t)), 'motivo': 'coberto pela aba da Tampa (cabeceira)', 'tipo': 'evitar_texto'})
    # caixa montada: Fundo em z = 0, caixa para -z
    pc.box = {'bbox': (0, Cb, 0, Fy, -HF, 0), 'faces': ['x0', 'x1', 'y0', 'y1', 'z0', 'z1']}
    # arte
    pc.art.append({'panel': 'T', 'up3d': (0, -1, 0), 'principal': True, 'nota': 'Tampa (face principal, logo): topo do texto para as Costas (lido pela Frente)'})
    pc.art.append({'panel': 'F', 'up3d': (0, 0, -1), 'nota': 'Frente (lateral comprida, limpa): para cima = Tampa'})
    pc.art.append({'panel': 'AF', 'up3d': (0, 0, -1), 'nota': 'Aba de fechamento = lateral de tras vista por fora: para cima = Tampa' + ('; evitar texto pequeno nos 25 mm junto da borda livre (fita)' if fecho == 'fita' else '')})
    pc.art.append({'panel': 'B', 'up3d': (0, 1, 0), 'nota': 'Fundo (por baixo): dados/etiqueta; topo do texto para a Frente'})
    cab = ('CE', 'CD', 'TE', 'TD') if Hl - Ht >= 12 else ('TE', 'TD')   # parede de ponta com menos de 12 mm a vista: so cor
    if Hl - Ht < 12:
        pc.so_cor += ['CE', 'CD']
        vv = R(Hl - Ht)
        pc.so_cor_info['CE'] = {'cor_de': 'TE', 'barra_sangria': True, 'visivel': rect(-vv, t, 0, R(Fy - t)), 'nota': 'parede de ponta quase toda coberta pela aba da Tampa: so cor (faixa a vista junto do Fundo)'}
        pc.so_cor_info['CD'] = {'cor_de': 'TD', 'barra_sangria': True, 'visivel': rect(Cb, t, R(Cb + vv), R(Fy - t)), 'nota': 'parede de ponta quase toda coberta pela aba da Tampa: so cor (faixa a vista junto do Fundo)'}
    for k in cab:
        pc.art.append({'panel': k, 'up3d': (0, 0, -1), 'nota': 'cabeceira (ponta): ícone, código ou seta; para cima = Tampa' + ('; evitar texto pequeno no centro (faixa de fita)' if k in ('TE', 'TD') else '')})
    # medidas
    pc.checks += [('Fundo (vinco a vinco) = L + 2t + 1', Fy, L + 2 * t + 1, 0.01),
                  ('comprimento = C + 4t + 1', Cb, C + 4 * t + 1, 0.01),
                  ('Tampa = Fundo + t (chega na face externa das Costas)', Ty, Fy + t, 0.01),
                  ('abas de pó de cada ponta param >= 2 mm uma da outra', (Fy - 2 * t) - 2 * Dw >= 2.0, True, 0),
                  ('aba da Tampa menor que a parede de ponta', Ht < Hf, True, 0),
                  ('aba de fechamento para 3 mm acima do Fundo', Hl - Ha, 3.0, 0.01),
                  ('fendas das abas de pó = 2t (fundo reto)', g, 2 * t, 0.01)]
    st.params['ficha_faca'] = ('regua de vinco: onda E 2 pt / onda B 3 pt; canal = regua + 1,5 t; pre-dobrar os vincos das cabeceiras (cruzam a onda); '
                               'fendas das abas de po 2t de fundo reto; pontes (nicks) 0,4 mm em onda E e 0,6 a 0,8 mm em onda B/C: uma a cada 150-200 mm nas bordas longas '
                               '(borda livre da aba de fechamento, Costas, lados) + uma por aba de cabeceira; nunca no fundo das fendas nem nos chanfros; faca de aço: opcional R1 (onda E) / R1,5 (onda B) nos 2 cantos do fundo de cada fenda; peça longa: conferir largura da chapa')
    st.params['largura_chapa_mm'] = R(Cb + 2 * max(Hf, Dw, Ht + t))
    st.params['comprimento_chapa_mm'] = R(HV + Fy + HF + Ty + Ha)
    W_, H_ = st.params['largura_chapa_mm'], st.params['comprimento_chapa_mm']
    if max(W_, H_) > 1600 or min(W_, H_) > 1200:
        st.params['avisos'] = ['peça de %g x %g mm: conferir formato da máquina; considerar faca rotativa ou mesa de 2,2 m ou mais' % (W_, H_)]
    pc.cotas_h = [(0, Cb, '%g' % Cb)]
    pc.cotas_v = [(-HV, 0, '%g' % HV), (0, Fy, '%g' % Fy), (Fy, yT0, '%g' % HF), (yT0, yT1, '%g' % Ty), (yT1, R(yT1 + Ha), '%g' % Ha)]
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
