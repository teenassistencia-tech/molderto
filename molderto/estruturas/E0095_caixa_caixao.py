# -*- coding: utf-8 -*-
"""E0095 - Caixa caixao (tampa e fundo), 2 pecas. Cartao. (Halloween, festa tematica, chocolates, lembrancinhas, velas)
Base em hexagono alongado convexo (formato classico de caixao: pes estreitos, ombros largos a ~27% da cabeceira, cabeceira media)
+ faixa de parede presa por vinco na aresta dos pes; a faixa contorna a base com vinco normal nos 6 cantos (todos convexos)
e e colada por DENTES dobrados para dentro sobre a base + aba de emenda por dentro da 1a parede.
Mesma construcao aprovada da E0071 (coracao) / E0092 (estrela) / E0093 (arvore): usa _peca/_teste da E0092 e desloca/_revisa_dentes da E0093.
C = largura interna nos ombros (maior largura); L = comprimento interno (cabeceira aos pes); A = altura interna do fundo.
Uso: python E0095_caixa_caixao.py C L A [t] [--var tampa=auto|total|altura_em_mm] [--var formato=classico|largo]"""
import math, re
import numpy as np
from shapely.geometry import Polygon, Point
from molderto import R, cli, Piece as _P
import E0092_caixa_estrela as E92
from E0092_caixa_estrela import _peca, _teste, _StE
from E0071_caixa_coracao import _ext
from E0093_caixa_arvore_natal import desloca, _revisa_dentes

CODE, SLUG = 'E0095', 'caixa_caixao'
SIZES = [(70, 140, 35), (100, 200, 45), (150, 300, 60)]
# proporcoes (fracao de C) da cabeceira e dos pes; posicao dos ombros (fracao de L a partir da cabeceira)
FORMATOS = {'classico': (0.56, 0.42, 0.27), 'largo': (0.66, 0.54, 0.30)}


def caixao(C, L, formato):
    """Vertices INTERNOS (CCW) do caixao, x simetrico, centrado. V[0] -> V[1] = aresta dos PES (embaixo, -Y); cabeceira em +Y."""
    kh, kf, ks = FORMATOS[formato]
    wh, wf = kh * C, kf * C
    ys = L * (1 - ks)                       # altura dos ombros (a partir dos pes)
    V = [(-wf / 2, 0.0), (wf / 2, 0.0), (C / 2, ys), (wh / 2, L), (-wh / 2, L), (-C / 2, ys)]
    V = [(R(x), R(y - L / 2)) for x, y in V]
    ang = lambda a, b, c: math.degrees(math.acos(np.clip(np.dot(np.subtract(a, b), np.subtract(c, b)) / (math.dist(a, b) * math.dist(c, b)), -1, 1)))
    info = {'cabeceira_mm': R(wh), 'pes_mm': R(wf), 'ombro_da_cabeceira_mm': R(L * ks),
            'angulo_pe_graus': R(ang(V[0], V[1], V[2])), 'angulo_ombro_graus': R(ang(V[1], V[2], V[3])), 'angulo_cabeceira_graus': R(ang(V[2], V[3], V[4]))}
    return V, info


def _rotulo(pid, h):
    """(banca arte r1) posicao da parede na caixa deitada: 12 h = cabeceira, 6 h = pes. So a W0 e a FRENTE."""
    if pid == 'W0' or abs(h - 6) < 0.5: return 'FRENTE (pes, ~6 h)'
    if h < 0.5 or h > 11.5: return 'ATRAS (cabeceira, ~12 h)'
    if h < 3: return 'chanfro da cabeceira, lado direito (~%.0f h)' % h
    if h < 6: return 'lateral direita longa (~%.0f h)' % h
    if h <= 9: return 'lateral esquerda longa (~%.0f h)' % h
    return 'chanfro da cabeceira, lado esquerdo (~%.0f h)' % h


class _StC(_StE):
    def layout(self, gap=34):
        self.params['pontas'] = 1          # sem reentrancias: nenhuma lasca de refugo em V de 30 graus
        super().layout(gap)
        self.params.pop('pontas', None)
        self.montagem = [m for m in self.montagem if not m.startswith('Faca de aco: borracha de expulsao nos V')]
        fol = self.params.get('folha_minima_conjunta', '')
        if '66 x 96' not in fol and '72 x 102' not in fol:     # (banca arte r1) frase da 66 x 96 so vale para essa folha
            fib = 'FIBRA: atravessada na faixa (paralela a altura da parede): a faixa fica deitada no lado MAIOR da folha, entao a fibra corre no lado menor (fibra curta)'
            self.params['fibra_na_folha'] = fib
            self.montagem = [(m.split(' FIBRA:')[0] + ' ' + fib + '.') if m.startswith('Folha minima') else m for m in self.montagem]


def build(C, L, A, t=0.4, tampa='auto', formato='classico'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert formato in FORMATOS, 'formato = classico ou largo'
    assert 60 <= C <= 200 and 25 <= A <= 120, 'limites: C 60 a 200 mm (menor: os pes ficam curtos para o dente de cola; maior: a faixa passa de 87 cm), A 25 a 120 mm'
    assert 1.5 * C <= L <= 2.6 * C, 'proporcao do caixao: L entre 1,5 C e 2,6 C'
    hmin = 18.0
    if tampa == 'auto': At = R(max(hmin, round(0.45 * A)))
    elif tampa == 'total': At = A
    else: At = float(tampa)
    assert hmin <= At <= A + 0.01, 'altura da tampa entre %g mm e A' % hmin
    VI, info = caixao(C, L, formato)
    folga = 1.0                              # (licao E0093) folga fixa 1,0 no contorno poligonal
    dB = R(t / 2)
    dT = R(t + folga + t / 2)
    Hw = R(A + t / 2); Ht = R(At + t / 2)
    eI = _ext(VI)
    assert all(e > 0 for e in eI), 'caixao tem que ser convexo'
    st = _StC(CODE, SLUG, 'Caixa caixão (tampa e fundo)', 'Coffin box (lid and base)', 'Formatos especiais',
              'tampa e fundo de base hexagonal alongada (caixao): faixa de parede facetada presa por vinco na aresta dos pes + dentes colados na base, vinco normal nos 6 cantos (construcao da E0071/E0092/E0093)',
              dict({'C': C, 'L': L, 'A': A, 'altura_tampa': At, 'folga_tampa': folga, 'formato': formato}, **info), t,
              'Cartao duplex/triplex 250 a 350 g; FIBRA paralela a altura da parede (perpendicular ao comprimento da faixa)',
              {'tampa': tampa, 'formato': formato},
              ['Vincar todas as linhas azuis: base x 1a parede (pes), os 5 vincos verticais da faixa + o da aba de emenda e os dentes.',
               'Pre-dobrar a faixa: em todos os cantos a dobra vai para dentro da caixa (lado sem impressao).',
               'FUNDO: dobrar a parede dos pes (presa na base) para cima e dobrar todos os dentes para dentro.',
               'Contornar o caixao com a faixa, canto por canto. Passar cola no lado impresso de cada dente e apertar o dente sobre a base, por dentro (colar de 2 em 2 dentes, conferindo que cada canto da faixa cai exatamente num canto da base).',
               'Por ultimo colar a aba de emenda por dentro da 1a parede (pes).',
               'TAMPA: montar do mesmo jeito (um pouco maior e mais baixa). A tampa so encaixa numa posicao (cabeceira com cabeceira).'])
    E92.EMENDA_EXTRA['mm'] = 0.0             # V1 convexo (canto do pe): emenda como na E0071
    E92.LADO_EMENDA_PELO_CANTO['on'] = True
    tp = _P('tampa', 'Tampa', 'Lid')
    VT = desloca(VI, dT); VB = desloca(VI, dB)
    _peca(tp, VT, Ht, t, (0, 0, 1), ('Tampa (topo)', 'Lid top'), True, False, 0.0)
    VTo, VT = VT, tp.Vg
    tp.box = {'bbox': (min(x for x, y in VT), max(x for x, y in VT), min(y for x, y in VT), max(y for x, y in VT), -Ht, 0), 'faces': [], 'teste_curvo': _teste(VT, -1, Ht, t)}
    f = _P('fundo', 'Fundo', 'Base')
    _peca(f, VB, Hw, t, (0, 0, -1), ('Fundo (por baixo)', 'Base (underside)'), False, True, math.pi)
    VBo, VB = VB, f.Vg
    f.box = {'bbox': (min(x for x, y in VB), max(x for x, y in VB), min(y for x, y in VB), max(y for x, y in VB), -Hw, 0), 'faces': [], 'teste_curvo': _teste(VB, -1, Hw, t)}
    for pc, V, Vo, dd, H, a_ in ((tp, VT, VTo, dT, Ht, At), (f, VB, VBo, dB, Hw, A)):
        perim = sum(math.dist(V[k], V[(k + 1) % len(V)]) for k in range(len(V)))
        faixa = sum(s for pid, i, u0, s in pc.dados['facetas'])
        pc.checks += [('comprimento da faixa = perimetro da base', R(faixa), R(perim), 0.05),
                      ('altura da parede = altura + t/2 (medida na faca)', R(H), a_ + t / 2, 0.01),
                      ('paredes paralelas ao contorno interno: distancia de cada aresta = deslocamento', R(min(Polygon(Vo).exterior.distance(Point(p)) for p in VI)), dd, 0.02)]
        xs = [x for x, y in V]; ys = [y for x, y in V]
        pc.cotas_h = [(min(xs), max(xs), '%.1f' % (max(xs) - min(xs)))]
        pc.cotas_v = [(min(ys), max(ys), '%.1f' % (max(ys) - min(ys)))]
        assert not pc.dados['sem_dente'], 'parede sem dente de cola (%s): aumente C' % pc.dados['sem_dente']
    fx = sum(s for pid, i, u0, s in f.dados['facetas'])
    assert fx <= 875.0, 'faixa de %.0f mm: passa de 87,5 cm (conjunto nao cabe em 72 x 102 cm); diminua C ou L' % fx
    xsI = [x for x, y in VI]; ysI = [y for x, y in VI]
    f.checks.append(('largura interna nos ombros = C', R(max(xsI) - min(xsI)), C, 0.02))
    f.checks.append(('comprimento interno = L', R(max(ysI) - min(ysI)), L, 0.02))
    # fundo: faixa visivel junto da base (a tampa cobre o resto)
    vis0 = R(Hw - (At + t / 2 + t))
    for a in f.art:
        if a['panel'] == 'B': continue
        p = f.panels[a['panel']]
        A0, B0, B1, A1 = [np.array(q) for q in f.cantos[a['panel']]]
        vis = vis0 - (0 if a['panel'] == 'W0' else t)
        e = (A1 - A0) / np.linalg.norm(A1 - A0)
        if vis <= 0.01:
            f.no_art.append({'poly': p.pts, 'motivo': 'parede do fundo coberta pela tampa', 'tipo': 'escondido_aceita_sangria'}); continue
        if vis < 12:      # (banca arte r1) faixa estreita a mostra: nao some da arte -> so cor (fundo continuo), parte coberta aceita sangria
            vpoly = [tuple(map(R, A0)), tuple(map(R, B0)), tuple(map(R, B0 + e * vis)), tuple(map(R, A0 + e * vis))]
            f.no_art.append({'poly': [tuple(map(R, A0 + e * vis)), tuple(map(R, B0 + e * vis)), tuple(map(R, B1)), tuple(map(R, A1))], 'motivo': 'parede do fundo coberta pela tampa', 'tipo': 'escondido_aceita_sangria'})
            f.so_cor.append(a['panel'])
            f.so_cor_info[a['panel']] = {'visivel': vpoly, 'regra_cor': 'faixa de %g mm visivel junto da base (a tampa cobre o resto): so cor/fundo continuo, sem logo nem texto' % R(vis)}
            continue
        if vis < Hw - 0.01:
            f.no_art.append({'poly': [tuple(map(R, A0 + e * vis)), tuple(map(R, B0 + e * vis)), tuple(map(R, B1)), tuple(map(R, A1))], 'motivo': 'coberta pela tampa (so cor)', 'tipo': 'evitar_texto'})
            a['visivel'] = [tuple(map(R, A0)), tuple(map(R, B0)), tuple(map(R, B0 + e * vis)), tuple(map(R, A0 + e * vis))]
            a['nota'] += '; so a faixa de %g mm junto da base fica visivel com a tampa' % vis
    f.art = [a for a in f.art if a['panel'] == 'B' or vis0 >= 12]
    st.params['altura_tampa_regra'] = 'auto = max(18; 0,45 A) arredondada ao mm'
    for pc in (tp, f):
        for a in pc.art:
            if a['panel'] == 'B':
                a['nota'] = ('topo da tampa = desenho do caixao (logo/texto de pe com a CABECEIRA para cima; cruz, nome, "R.I.P." etc.)' if pc is tp else
                             'face de BAIXO do fundo; para cima = cabeceira (dados, selo, @)')
            elif 'nota' in a:
                a['nota'] = a['nota'].replace('12 h = ponta de cima da estrela/atras, 6 h = frente', '12 h = cabeceira (atras), 6 h = pes (frente)').replace('ponta de cima da estrela', 'cabeceira').replace('estrela', 'caixao')
                a['nota'] = re.sub(r'^(parede \d+: )(FRENTE|posicao ~\d+ h)', lambda m_: m_.group(1) + _rotulo(a['panel'], a.get('posicao_relogio_h', 0)), a['nota'])
        t0 = pc.box['teste_curvo']
        def tc(pc_, tol, polys, r, fails, _t0=t0):
            _t0(pc_, tol, polys, r, fails)
            _revisa_dentes(pc_, fails, r)
            r['5_metodo'] = 'faixa facetada contorna o caixao (1 faceta por lado, vinco normal nos 6 cantos convexos), dentes no plano da base, emenda por dentro da 1a parede'
            fails[:] = [x.replace('estrela', 'caixao') for x in fails]
        pc.box['teste_curvo'] = tc
    st.params['faixa_visivel_fundo'] = max(vis0, 0)
    st.params['paredes'] = len(VI)
    st.params['dentes_fundo'] = len(f.dados['dentes'])
    st.params['comprimento_faixa_fundo'] = R(fx)
    pI = Polygon(VI)
    from shapely.geometry import box as sbox
    # produto: maior retangulo centrado (x simetrico) que cabe na base interna com 1 mm de folga (base convexa: faixa vertical em x = hw)
    from shapely.geometry import LineString
    pb = pI.buffer(-1.0, join_style=2)
    best = (0, 0, 0)
    for hw in np.arange(5, C / 2, 0.5):
        g = pb.intersection(LineString([(hw, -L), (hw, L)]))
        if g.is_empty: break
        comp = g.bounds[3] - g.bounds[1]
        if 2 * hw * comp > best[0]: best = (2 * hw * comp, 2 * hw, comp)
    st.params['produto_cabe_ate'] = 'retangulo de %.0f x %.0f mm (com 1 mm de folga); cantos da cabeceira e dos pes: papel de seda/enfeite' % (best[1], best[2])
    for pc in (tp, f):
        ux, uy = pc.upB
        st.params.setdefault('giro_3d_z_graus', {})[pc.id] = R(((90 - math.degrees(math.atan2(uy, ux))) + 180) % 360 - 180)
    st.params['para_cima_3d'] = {'tampa': [0, 0, 1], 'fundo': [0, 0, -1]}
    st.params['nota_3d'] = ('o referencial da montagem e o da faca girada: aplicar giro_3d_z_graus da peca (cabeceira vai para +Y). '
                            'O fundo (paredes para -Z) vira de boca para cima girando 180 graus em torno do eixo Y (eixo de simetria do caixao, depois do giro). '
                            'Caixa DEITADA na mesa (o caixao e visto de cima); 12 h = cabeceira, 6 h = pes.')
    st.montagem.append('Encaixe na folha: tampa e fundo saem juntos (fundo girado 180 graus, debaixo da faixa da tampa).')
    st.params['fibra'] = 'paralela a altura da parede (perpendicular ao comprimento da faixa)'
    tp._t = f._t = t
    st.pieces += [tp, f]
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
