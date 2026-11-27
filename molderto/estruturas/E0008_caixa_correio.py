# -*- coding: utf-8 -*-
"""E0008 - Caixa correio / mailer box (FEFCO 0427: frente rolada com tampa e lingueta, laterais de parede dupla).
Sem cola: orelhas presas entre as camadas das laterais e linguetas que travam em fendas no fundo.
Papelao microondulado (onda E, t = 1,5 mm) ou cartao grosso. C x L x A = medida interna.
Uso: python E0008_caixa_correio.py C L A [t] [--var dedo=sim|nao]"""
from molderto import Structure, Piece, R, cli
from molderto_ondulado import caixa_parede_dupla

CODE, SLUG = 'E0008', 'caixa_correio'
SIZES = [(150, 100, 50), (220, 160, 80), (300, 220, 100)]


def build(C, L, A, t=1.5, dedo='sim'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert C >= 80 and L >= 60 and A >= 25, 'minimos: C 80, L 60, A 25 mm'
    assert L >= 2 * A * 0.45, 'caixa muito alta para a largura (as orelhas nao cabem): use L >= 0,9 A'
    st = Structure(CODE, SLUG, 'Caixa correio (mailer, tampa com lingueta)', 'Mailer box (roll end tuck front)', 'Caixas de envio', 'FEFCO 0427',
                   {'C': C, 'L': L, 'A': A}, t, 'Papelao microondulado onda E (1,5 mm) kraft ou branco', {'dedo': dedo},
                   ['Vincar todas as linhas azuis; os vincos duplos (faixa de 2 a 6 mm entre 2 vincos) pedem regua dupla ou contrapartida comum. Onda do papelao paralela aos vincos das laterais (vertical na faca).',
                    'Levantar a Frente e o Verso; dobrar as 4 orelhas para dentro (ficam encostadas nas laterais).',
                    'Levantar cada lateral e ROLAR a lateral interna por cima das orelhas, encaixando as linguetas nas fendas do fundo.',
                    'Rolar a Frente interna para dentro e encaixar as linguetas nas fendas da frente.',
                    'Colocar o produto; fechar a tampa, enfiando as abas laterais da tampa por dentro das laterais e a lingueta por tras da frente.'])
    pc = Piece('caixa', 'Caixa', 'Box')
    i = caixa_parede_dupla(pc, C, L, A, t, rolar=('E', 'D', 'F'), tampa=True, dedo=(dedo != 'nao'), folga=0.5)
    Bx, By, H, Hi, Hv = i['Bx'], i['By'], i['H'], i['Hi'], i['Hv']
    pc.cotas_h = [(-H - i['wE'] - Hi, -H - i['wE'], '%g' % Hi), (-H - i['wE'], -H, '%g' % i['wE']), (-H, 0, '%g' % H), (0, Bx, '%g' % Bx), (Bx, Bx + H, '%g' % H), (Bx + H, Bx + H + i['wE'], '%g' % i['wE']), (Bx + H + i['wE'], Bx + H + i['wE'] + Hi, '%g' % Hi)]
    pc.cotas_v = [(-H - i['wF'] - Hi, -H - i['wF'], '%g' % Hi), (-H, 0, '%g' % H), (0, By, '%g' % By), (By, By + Hv, '%g' % Hv),
                  (By + Hv, By + Hv + i['Ty'], '%g' % i['Ty']), (By + Hv + i['Ty'] + i['wL'], By + Hv + i['Ty'] + i['wL'] + i['Hf'], '%g' % i['Hf'])]
    pc.checks.append(('tampa cobre o fundo (Ty = By + t/2)', i['Ty'], By + 0.5 * t, 0.01))
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
