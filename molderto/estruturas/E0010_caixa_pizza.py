# -*- coding: utf-8 -*-
"""E0010 - Caixa de pizza / delivery (tampa articulada com lingueta, frente e laterais de parede dupla, sem cola).
Mesma familia da FEFCO 0427, com proporcao baixa, furos de respiro opcionais (alinhados nas 2 camadas) e recorte de dedo.
Papelao microondulado onda E (1,5 mm). C x L x A = medida interna. Uso: python E0010_caixa_pizza.py C L A [t] [--var respiro=sim|nao]"""
from molderto import Structure, Piece, R, cli
from molderto_ondulado import caixa_parede_dupla

CODE, SLUG = 'E0010', 'caixa_pizza'
SIZES = [(250, 250, 40), (300, 300, 45), (350, 350, 45)]


def build(C, L, A, t=None, respiro='sim', dedo='sim'):
    C, L, A = float(C), float(L), float(A)
    t = 1.5 if t is None else float(t)   # onda E; onda B (dobra 180 na tampa pede outro fecho) fica para variacao futura
    assert C >= 120 and L >= 120 and 25 <= A <= 0.4 * min(C, L), 'pizza: C e L >= 120 mm; A entre 25 mm e 40% do menor lado'
    st = Structure(CODE, SLUG, 'Caixa de pizza (tampa articulada, sem cola)', 'Pizza box (hinged lid, glueless)', 'Alimentos', 'FEFCO 0427 (pizza)',
                   {'C': C, 'L': L, 'A': A}, t, ('Papelao microondulado onda E (1,5 mm)' if t < 2 else 'Papelao ondulado onda B (3 mm)') + ' kraft, proprio para alimento (face interna sem tinta)',
                   {'respiro': respiro, 'dedo': dedo},
                   ['Vincar todas as linhas azuis; os vincos duplos (faixa de 2 a 6 mm entre 2 vincos) pedem regua dupla ou contrapartida comum. Onda do papelao paralela aos vincos das laterais (vertical na faca).',
                    'Levantar a Frente e o Verso; dobrar as 4 orelhas para dentro.',
                    'Levantar cada lateral e ROLAR a lateral interna por cima das orelhas, encaixando as linguetas nas fendas do fundo (os furos de respiro ficam alinhados).',
                    'Rolar a Frente interna e encaixar as linguetas.',
                    'Colocar a pizza; fechar a tampa com as abas laterais por dentro das laterais e a lingueta por tras da frente.'])
    pc = Piece('caixa', 'Caixa', 'Box')
    i = caixa_parede_dupla(pc, C, L, A, t, rolar=('E', 'D', 'F'), tampa=True, dedo=(dedo != 'nao'), respiro=(respiro != 'nao'), folga=1.0, food=True)
    Bx, By, H, Hi, Hv = i['Bx'], i['By'], i['H'], i['Hi'], i['Hv']
    pc.cotas_h = [(-H - i['wE'] - Hi, -H - i['wE'], '%g' % Hi), (-H - i['wE'], -H, '%g' % i['wE']), (-H, 0, '%g' % H), (0, Bx, '%g' % Bx), (Bx, Bx + H, '%g' % H), (Bx + H, Bx + H + i['wE'], '%g' % i['wE']), (Bx + H + i['wE'], Bx + H + i['wE'] + Hi, '%g' % Hi)]
    pc.cotas_v = [(-H - i['wF'] - Hi, -H - i['wF'], '%g' % Hi), (-H, 0, '%g' % H), (0, By, '%g' % By), (By, By + Hv, '%g' % Hv),
                  (By + Hv, By + Hv + i['Ty'], '%g' % i['Ty']), (By + Hv + i['Ty'] + i['wL'], By + Hv + i['Ty'] + i['wL'] + i['Hf'], '%g' % i['Hf'])]
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
