# -*- coding: utf-8 -*-
"""E0016 - Caixa de papelao de abas centrais (FEFCO 0204): abas menores E maiores se encontram no meio
(fundo e topo com 2 camadas inteiras: mais resistente para produto pesado/pontudo). Onda B t = 3 mm. C x L x A = interna.
Uso: python E0016_caixa_papelao_abas_centrais_0204.py C L A [t]"""
from molderto import Structure, cli
from molderto_rsc import rsc

CODE, SLUG = 'E0016', 'caixa_papelao_abas_centrais_0204'
SIZES = [(200, 150, 100), (300, 200, 200), (400, 300, 250)]


def build(C, L, A, t=3.0):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert C >= 80 and L >= 60 and A >= 40 and L <= C, 'minimos: C 80, L 60, A 40 mm; L <= C'
    st = Structure(CODE, SLUG, 'Caixa de papelao de abas centrais', 'Center special slotted container (CSSC)', 'Papelao ondulado', 'FEFCO 0204',
                   {'C': C, 'L': L, 'A': A}, t, 'Papelao ondulado onda B (3 mm) ou C (4 mm), kraft ou branco', {},
                   ['Vincar todas as linhas azuis (vinco de ondulado). Onda VERTICAL na faca.',
                    'Fechar o corpo: colar ou grampear a aba de emenda por DENTRO da Lateral direita.',
                    'Fundo: dobrar as 2 abas menores (elas se encontram no meio), depois as 2 maiores por cima (tambem se encontram); fita no encontro.',
                    'Colocar o produto e fechar o topo do mesmo jeito. Fundo e topo ficam com 2 camadas inteiras (mais resistente).',
                    'Formato: so corta em mesa plana ou faca de grafica; nao em plotter de vinil.'])
    pc, m = rsc(C, L, A, t, topo='centro', fundo='centro')
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
