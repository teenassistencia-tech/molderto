# -*- coding: utf-8 -*-
"""E0015 - Caixa de papelao aberta / meia maleta (FEFCO 0200): so abas no fundo, topo aberto.
Uso: caixa de feira, organizador, base que recebe tampa (FEFCO 0200 + tampa). Onda B t = 3 mm. C x L x A = interna.
Uso: python E0015_caixa_papelao_aberta_0200.py C L A [t] [--var fundo=encontro|sobrepostas|centro]"""
from molderto import Structure, cli
from molderto_rsc import rsc

CODE, SLUG = 'E0015', 'caixa_papelao_aberta_0200'
SIZES = [(200, 150, 100), (300, 200, 150), (400, 300, 200)]


def build(C, L, A, t=3.0, fundo='encontro'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert C >= 80 and L >= 60 and A >= 40 and L <= C, 'minimos: C 80, L 60, A 40 mm; L <= C'
    st = Structure(CODE, SLUG, 'Caixa de papelao aberta (meia maleta)', 'Half slotted container (HSC, open top)', 'Papelao ondulado', 'FEFCO 0200',
                   {'C': C, 'L': L, 'A': A}, t, 'Papelao ondulado onda B (3 mm) ou C (4 mm), kraft ou branco', {'fundo': fundo},
                   ['Vincar todas as linhas azuis (vinco de ondulado). Onda VERTICAL na faca (paralela aos vincos dos paineis).',
                    'Fechar o corpo: colar ou grampear a aba de emenda por DENTRO da Lateral direita.',
                    'Fundo: dobrar as 2 abas menores, depois as 2 maiores por cima; fechar com fita adesiva (ou cola nas maiores).',
                    'O topo fica aberto (caixa de feira/organizador) ou recebe uma tampa (ex.: E0018 tampa em papelao).',
                    'Formato: so corta em mesa plana (faca oscilante + roda de vinco) ou faca de grafica; nao em plotter de vinil.',
                    'Topo aberto nao trava as paredes: acima de C = 350 mm ou com peso, use onda C ou BC.'])
    pc, m = rsc(C, L, A, t, topo='nenhuma', fundo=fundo)
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
