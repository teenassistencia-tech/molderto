# -*- coding: utf-8 -*-
"""E0009 - Bandeja sem cola de laterais duplas (FEFCO 0422: laterais roladas presas por orelhas e linguetas no fundo).
Aberta em cima. Papelao microondulado (t = 1,5 mm) ou cartao grosso (t = 0,6 mm). C x L x A = medida interna.
Uso: python E0009_bandeja_parede_dupla.py C L A [t] [--var frente=simples|dupla]"""
from molderto import Structure, Piece, R, cli
from molderto_ondulado import caixa_parede_dupla

CODE, SLUG = 'E0009', 'bandeja_parede_dupla'
SIZES = [(200, 150, 50), (300, 200, 60), (400, 300, 80)]


def build(C, L, A, t=1.5, frente='simples'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert C >= 60 and L >= 50 and A >= 20, 'minimos: C 60, L 50, A 20 mm'
    assert L >= 0.9 * A, 'bandeja muito alta para a largura (as orelhas nao cabem): use L >= 0,9 A'
    rol = ('E', 'D', 'F') if frente == 'dupla' else ('E', 'D')
    st = Structure(CODE, SLUG, 'Bandeja sem cola de laterais duplas', 'Glueless tray with double side walls', 'Bandejas', 'FEFCO 0422',
                   {'C': C, 'L': L, 'A': A}, t, 'Papelao microondulado onda E (1,5 mm) ou cartao 450 g (t 0,6)', {'frente': frente},
                   ['Vincar todas as linhas azuis; os vincos duplos (faixa de 2 a 6 mm entre 2 vincos) pedem regua dupla ou contrapartida comum. Onda do papelao paralela aos vincos das laterais (vertical na faca).',
                    'Levantar a Frente e o Verso; dobrar as 4 orelhas para dentro (ficam encostadas nas laterais).',
                    'Levantar cada lateral e ROLAR a lateral interna por cima das orelhas, encaixando as linguetas nas fendas do fundo.'] +
                   (['Rolar a Frente interna para dentro e encaixar as linguetas.'] if frente == 'dupla' else []))
    pc = Piece('bandeja', 'Bandeja', 'Tray')
    i = caixa_parede_dupla(pc, C, L, A, t, rolar=rol, tampa=False, folga=0.5)
    Bx, By, H, Hi = i['Bx'], i['By'], i['H'], i['Hi']
    pc.cotas_h = [(-H - i['wE'] - Hi, -H - i['wE'], '%g' % Hi), (-H - i['wE'], -H, '%g' % i['wE']), (-H, 0, '%g' % H), (0, Bx, '%g' % Bx), (Bx, Bx + H, '%g' % H), (Bx + H, Bx + H + i['wE'], '%g' % i['wE']), (Bx + H + i['wE'], Bx + H + i['wE'] + Hi, '%g' % Hi)]
    cv = [(-H, 0, '%g' % H), (0, By, '%g' % By), (By, By + H, '%g' % H)]
    if frente == 'dupla': cv.insert(0, (-H - i['wF'] - Hi, -H - i['wF'], '%g' % Hi))
    pc.cotas_v = cv
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
