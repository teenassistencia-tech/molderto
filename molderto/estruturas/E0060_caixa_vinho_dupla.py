# -*- coding: utf-8 -*-
"""E0060 - Caixa para 2 garrafas (vinho, espumante, cerveja long neck) com divisoria central sem cola.
Corpo = E0035 (papelao micro-ondulado com fundo automatico, FEFCO 0713 tampa encaixada ou 0711 abas) + divisoria em U
(parede central + 2 abas que encostam na Frente e no Verso), so encaixada: as garrafas nao batem uma na outra.
C x L x A = medida interna. Garrafa cabe ate D = min((C - t - 2) / 2; L - 2t - 1): as 2 abas da divisoria ficam no MESMO compartimento (ocupam 2t da largura).
Uso: python E0060_caixa_vinho_dupla.py C L A [t] [--var topo=encaixada|abas] [--var divisoria=auto|altura_mm]"""
from molderto import Piece, R, rect, fillet, cli
import E0035_papelao_fundo_automatico as base

CODE, SLUG = 'E0060', 'caixa_vinho_dupla'
SIZES = [(130, 68, 240), (170, 88, 330), (190, 98, 320)]     # 2 long neck 355 ml, 2 vinhos 750 ml, 2 espumantes 750 ml


def build(C, L, A, t=1.5, topo='encaixada', divisoria='auto'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert topo in ('encaixada', 'abas')
    D = R(min((C - t - 2.0) / 2.0, L - 2 * t - 1.0))      # (banca vinco/corte r1) as 2 abas do U ficam no mesmo compartimento: L - 2t
    assert D >= 55 and A >= 180, 'minimos: garrafa D >= 55 mm (C >= 113) e A >= 180 mm'
    st = base.build(C, L, A, t, topo=topo)
    st.code, st.slug = CODE, SLUG
    st.pt, st.en = 'Caixa para 2 garrafas (vinho dupla) com divisória', '2-bottle wine box with divider'
    st.categoria = 'Formatos especiais'
    st.norma = st.norma + ' + divisoria central em U sem cola'
    st.material = ('Papelao ondulado onda B (3 mm) para envio / garrafas pesadas' if t >= 2.5 else
                   'Papelao micro-ondulado onda E (1,5 mm) para 2 garrafas de ate ~1,6 kg cada; onda B (t = 3) para presente pesado/envio')
    st.variacoes = {'topo': topo, 'divisoria': divisoria, 'garrafa_max_D': '%g' % D}
    # ---------- divisoria em U ----------
    Hd = R(0.72 * A) if divisoria == 'auto' else R(float(divisoria))    # ate o ombro da garrafa (vinho: ombro ~0,72 A)
    assert 60 <= Hd <= A - 25, 'divisoria entre 60 mm e A - 25 (nao pode bater na tampa/abas de po)'
    Wd = R(L - t - 2.0)              # vinco a vinco: interna - 2 x t/2 (abas encostadas) - 2 mm de folga (ondulado; banca vinco r1)
    F = R(max(20.0, min(35.0, 0.22 * C)))     # aba que encosta na Frente/Verso, dentro do compartimento (canto vazio da garrafa redonda)
    assert F <= (C - t) / 2 - 0.29 * D, 'aba da divisoria nao cabe no canto do compartimento'
    pd = Piece('divisoria', 'Divisoria', 'Divider')
    pd.add('P', 'Divisoria (parede central)', 'Divider wall', 'face', rect(0, 0, Wd, Hd))
    pd.add('AF', 'Aba (encosta na Frente)', 'Flap (against front)', 'flap', rect(-F, 0, 0, Hd), 'P', [(0, 0), (0, Hd)], 90)
    pd.add('AV', 'Aba (encosta no Verso)', 'Flap (against back)', 'flap', rect(Wd, 0, Wd + F, Hd), 'P', [(Wd, 0), (Wd, Hd)], 90)
    for k, idx in (('AF', {0: 3.0, 3: 3.0}), ('AV', {1: 3.0, 2: 3.0})):
        p = pd.panels[k]
        x0, y0, x1, y1 = p.poly.bounds
        p.cover = p.pts
        p.pts = fillet([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], idx)
        pd.no_art.append({'poly': p.pts, 'motivo': 'aba da divisoria (escondida, encosta na parede)', 'tipo': 'escondido_aceita_sangria'})
    pd.so_cor.append('P')
    pd.box = {'bbox': (-0.0, Wd, 0, Hd, -F, 0), 'faces': ['z1', 'x0', 'x1']}
    pd.checks += [('divisoria = L - t - 2 (entra solta entre Frente e Verso)', Wd, L - t - 2.0, 0.01),
                  ('divisoria <= A - 25 (livre das abas de po e da tampa)', min(Hd, A - 25), Hd, 0.01),
                  ('compartimento cabe a garrafa: (C - t)/2 >= D + 1', min((C - t) / 2, D + 1), D + 1, 0.01),
                  ('compartimento com as 2 abas: L - 2t >= D + 1', min(L - 2 * t, D + 1), D + 1, 0.01)]
    pd.cotas_h = [(-F, 0, '%g' % F), (0, Wd, '%g' % Wd), (Wd, Wd + F, '%g' % F)]
    pd.cotas_v = [(0, Hd, '%g' % Hd)]
    st.pieces.append(pd)
    st.montagem = st.montagem[:5] + [
        'Divisoria (onda vertical, paralela aos vincos): dobrar as 2 abas para o MESMO lado (formato de U) e descer a divisoria no meio da caixa, com as abas encostadas na Frente e no Verso (sem cola).',
        'Colocar uma garrafa de cada lado (as 2 abas ficam nos cantos vazios do MESMO compartimento).',
        st.montagem[5],
        ('Garrafa cabe ate %g mm de diametro (folga 1 mm).' % D) + (' Para envio pelo correio, usar calco de papel no topo.' if t >= 2.5 else ' Para envio pelo correio, usar onda B (t = 3) e calco de papel no topo.'),
        st.montagem[6]]
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
