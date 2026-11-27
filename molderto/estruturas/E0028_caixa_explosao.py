# -*- coding: utf-8 -*-
"""E0028 - Caixa explosao (caixa surpresa): base em cruz com 4 paredes que caem abertas ao tirar a tampa.
Sem cola na estrutura. 1 a 3 camadas (cada camada interna menor e mais baixa, com fotos/mensagens) + tampa de cantos colados.
C x L x A = medida interna da camada de fora. Cartao 300-350 g.
Uso: python E0028_caixa_explosao.py C L A [t] [--var camadas=1|2|3] [--var tampa=auto|altura_em_mm]"""
from molderto import Structure, Piece, R, rect, cli
from molderto_pecas import bandeja

CODE, SLUG = 'E0028', 'caixa_explosao'
SIZES = [(80, 80, 80), (100, 100, 100), (150, 150, 120)]


def cruz(pid, pt, en, C, L, A, t, arte_base=True, up=(0, 0, -1)):
    pc = Piece(pid, pt, en)
    Bx = R(C + t); By = R(L + t); Hw = R(A + t / 2)
    # mesmo canto da bandeja aprovada (E0007/E0012): Frente/Verso recuam 1t em cada ponta e as laterais fecham por fora delas
    xa, xb = R(t), R(Bx - t)
    pc.add('B', 'Fundo (por baixo)', 'Base (underside)', 'face', rect(0, 0, Bx, By))
    pc.add('PF', 'Parede frente', 'Front wall', 'face', rect(xa, -Hw, xb, 0), 'B', [(xa, 0), (xb, 0)], 90)
    pc.add('PV', 'Parede verso', 'Back wall', 'face', rect(xa, By, xb, By + Hw), 'B', [(xa, By), (xb, By)], 90)
    pc.add('PE', 'Parede direita', 'Right wall', 'face', rect(-Hw, 0, 0, By), 'B', [(0, 0), (0, By)], 90)
    pc.add('PD', 'Parede esquerda', 'Left wall', 'face', rect(Bx, 0, Bx + Hw, By), 'B', [(Bx, 0), (Bx, By)], 90)
    pc.box = {'bbox': (0, Bx, 0, By, -Hw, 0), 'faces': ['z1', 'x0', 'x1', 'y0', 'y1']}
    if arte_base:
        pc.art.append({'panel': 'B', 'up3d': (0, 1, 0), 'nota': 'face de BAIXO da caixa'})
    else:
        pc.no_art.append({'poly': pc.panels['B'].pts, 'motivo': 'fundo da camada interna fica escondido (assenta no fundo da camada de fora)', 'tipo': 'evitar_texto', 'lado': 'frente'})
    for w in ('PF', 'PV', 'PE', 'PD'):
        pc.art.append({'panel': w, 'up3d': up, 'nota': 'lado de FORA da parede. O lado de dentro (que aparece quando a parede cai aberta: fotos/mensagens) pede impressao frente e verso.'})
    pc.cotas_h = [(-Hw, 0, '%g' % Hw), (0, Bx, '%g' % Bx), (Bx, Bx + Hw, '%g' % Hw)]
    pc.cotas_v = [(-Hw, 0, '%g' % Hw), (0, By, '%g' % By), (By, By + Hw, '%g' % Hw)]
    pc.checks += [('fundo vinco a vinco = C + t', Bx, C + t, 0.01), ('fundo vinco a vinco = L + t', By, L + t, 0.01),
                  ('altura da parede = A + t/2', Hw, A + t / 2, 0.01)]
    return pc, Bx, By, Hw


def build(C, L, A, t=0.4, camadas='1', tampa='auto'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    n = int(camadas)
    assert 1 <= n <= 3, 'camadas = 1, 2 ou 3'
    assert C >= 50 and L >= 50 and A >= 40, 'minimos: C 50, L 50, A 40 mm'
    passo = R(2 * t + 3.0)             # cada camada interna: 1,5 mm de folga por lado + parede
    dA = R(max(10.0, 0.15 * A))        # (banca r6) cada camada interna mais baixa: o verso da camada de fora aparece numa faixa de dA + passo ao abrir
    assert C - (n - 1) * 2 * passo >= 30 and A - (n - 1) * dA >= 25, 'caixa pequena demais para %d camadas' % n
    At = R(max(15, round(0.3 * A))) if tampa == 'auto' else float(tampa)
    At = min(At, A)
    folga = 1.0
    nomes = ['Camada de fora', 'Camada do meio', 'Camada de dentro'] if n == 3 else (['Camada de fora', 'Camada de dentro'] if n == 2 else ['Caixa'])
    nomes_en = ['Outer layer', 'Middle layer', 'Inner layer'] if n == 3 else (['Outer layer', 'Inner layer'] if n == 2 else ['Box'])
    st = Structure(CODE, SLUG, 'Caixa explosao (caixa surpresa)', 'Explosion box (surprise box)', 'Caixa surpresa',
                   'caixa explosao (cruz de 5 paineis + tampa ECMA B)',
                   {'C': C, 'L': L, 'A': A, 'altura_tampa': At}, t, 'Cartao duplex/triplex 300 a 350 g (impressao frente e verso para fotos internas)',
                   {'camadas': str(n), 'tampa': tampa},
                   ['Vincar todas as linhas azuis. Nas cruzes, QUEBRAR cada vinco nos dois sentidos (dobrar para cima e para baixo) para as paredes cairem abertas sozinhas.'] +
                   (['Colar o fundo de cada camada interna no centro do fundo da camada anterior (fita dupla face no meio do fundo).'] if n > 1 else []) +
                   ['TAMPA: levantar as 4 paredes; passar cola nas 4 abas e grudar cada uma por dentro da parede esquerda/direita.',
                    'Colocar o presente/doces no centro, levantar as paredes (de dentro para fora) e vestir a tampa: ela segura tudo de pe.',
                    'Ao tirar a tampa, as paredes caem e a caixa "explode" mostrando o lado de dentro.'])
    tp = Piece('tampa', 'Tampa', 'Lid')
    Ct = R(C + 2 * t + folga); Lt = R(L + 2 * t + folga)    # cruz por fora (C + 2t) + folga
    bandeja(tp, Ct, Lt, At, t, up_paredes=(0, 0, 1), nome_base=('Tampa (topo)', 'Lid top'), principal=True, por_baixo=False)
    tp.checks += [('vao da tampa = caixa por fora (C + 2t) + folga', Ct, C + 2 * t + folga, 0.01),
                  ('vao da tampa = caixa por fora (L + 2t) + folga', Lt, L + 2 * t + folga, 0.01)]
    st.pieces.append(tp)
    for k in range(n):
        Ck = R(C - k * 2 * passo); Lk = R(L - k * 2 * passo); Ak = R(A - k * dA)
        pc, Bx, By, Hw = cruz('camada%d' % (k + 1), nomes[k], nomes_en[k], Ck, Lk, Ak, t, arte_base=(k == 0))
        if k > 0:
            pc.checks.append(('camada cabe na anterior: por fora (C + 2t) <= interna anterior - 2 x 1,5', min(Ck + 2 * t, C - (k - 1) * 2 * passo - 3.0), Ck + 2 * t, 0.01))
        if k == 0:   # tampa cobre o topo das paredes da camada de fora: arte so na faixa visivel
            cob = R(At + t / 2 + t); vis = R(Hw - cob)
            xa, xb = R(t), R(Bx - t)
            fx = {'PF': (lambda a, b: rect(xa, -b, xb, -a)), 'PV': (lambda a, b: rect(xa, By + a, xb, By + b)),
                  'PE': (lambda a, b: rect(-b, 0, -a, By)), 'PD': (lambda a, b: rect(Bx + a, 0, Bx + b, By))}
            for a in pc.art:
                if a['panel'] in fx:
                    pc.no_art.append({'poly': fx[a['panel']](vis, Hw), 'motivo': 'coberta pela tampa (so cor)', 'tipo': 'evitar_texto'})
                    a['visivel'] = fx[a['panel']](0, vis)
                    a['nota'] = 'so a faixa de %g mm junto da base aparece com a tampa. ' % vis + a['nota']
        # (banca r6: arte BLOQUEIA) faces do lado de DENTRO (verso do papel), vistas com a caixa ABERTA (paredes deitadas na mesa)
        ult = (k == n - 1)
        Hin = R(A - (k + 1) * dA + t / 2) if not ult else 0
        cobre = R(Hin - passo) if not ult else 0      # parede aberta da camada seguinte cobre o verso desta ate essa distancia do vinco
        xa, xb = R(t), R(Bx - t)
        dirs = {'PF': (0, 1), 'PV': (0, -1), 'PE': (1, 0), 'PD': (-1, 0)}
        band = {'PF': rect(xa, -Hw, xb, -cobre), 'PV': rect(xa, By + cobre, xb, By + Hw), 'PE': rect(-Hw, 0, -cobre, By), 'PD': rect(Bx + cobre, 0, Bx + Hw, By)}
        for w, d in dirs.items():
            a_ = {'panel': w, 'lado': 'verso', 'para_cima_plano': d, 'up3d': (0, 0, -1),
                  'nota': 'LADO DE DENTRO (verso do papel, impressao frente e verso com registro; no verso a imagem e espelhada esquerda-direita em torno do eixo do para_cima). '
                          'Lido de pe por quem esta daquele lado com a caixa aberta (topo da imagem virado para o fundo).'}
            if not ult:
                a_['visivel'] = band[w]
                a_['nota'] += ' So a faixa de %g mm junto da borda aparece: o resto fica sob a parede da camada de dentro.' % R(Hw - cobre)
            pc.art.append(a_)
        if ult:
            pc.art.append({'panel': 'B', 'lado': 'verso', 'para_cima_plano': (0, 1), 'up3d': (0, 1, 0),
                           'nota': 'fundo por DENTRO (centro da caixa aberta, onde fica o presente); verso do papel; imagem espelhada esquerda-direita em torno do eixo do para_cima'})
        if k > 0:
            for a_ in pc.art:
                if a_.get('lado', 'frente') == 'frente' and a_['panel'] != 'B':
                    a_['nota'] = 'lado de fora da camada interna: so aparece em pe, durante a abertura (depois que a camada de fora cai)'
        st.pieces.append(pc)
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
