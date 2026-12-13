# -*- coding: utf-8 -*-
"""E0107 - Caixa de pipoca (paredes retas, fundo automatico, boca decorada). Popcorn box (straight walls, crash lock bottom).
Corpo colado de 4 paineis + fundo automatico (ECMA A60, identico a E0029/E0005 aprovadas), topo aberto com a borda
das 4 paredes recortada em PONTAS (coroa), ONDAS (escalope) ou RETA. Diferente da E0041 (copo de paredes inclinadas)
e da E0029 (cachepo de borda reta/dobrada): caixa alta de pipoca de festa/cinema com a boca decorada.
C x L x A = medida interna; A = altura util do fundo armado ate o VALE da borda (as pontas/ondas somam hp por cima).
alca=sim (13/12): as 2 laterais sobem numa alca de cartao (pernas + topo dobrado 90 graus para dentro, pontas sobrepostas e coladas no meio,
construcao da E0077); laterais com borda reta, Frente/Verso mantem a boca escolhida.
Uso: python E0107_caixa_pipoca.py C L A [t] [--var boca=pontas|ondas|reta] [--var alca=nao|sim]"""
import math
from molderto import Structure, R, fillet
from shapely.geometry import Polygon, box as sbox
from molderto import cli
import E0029_cachepo_fundo_automatico as base

CODE, SLUG = 'E0107', 'caixa_pipoca'
SIZES = [(70, 45, 120), (90, 60, 150), (110, 75, 190)]
PF = 1.5      # patamar reto de cada lado do vinco (vinco nunca no vertice de um V / no pe de uma ponta)
RV = 1.5      # raio dos vales (minimo de faca de aco)
RP = 2.0      # raio das pontas (banca corte: R2 deixa lamina na ponta)
MG = PF + 1.2
ANG_ALCA = 90.0   # topo da alca dobra para dentro da boca  # inicio do desenho: o arredondamento R1,5 come ~1,1 mm do patamar (patamar real >= 1,4 mm)


def _arco(cx, cy, r, a0, a1, passo=0.8):
    da = a1 - a0
    n = max(2, int(abs(da) * r / passo))
    return [(cx + r * math.cos(a0 + da * k / n), cy + r * math.sin(a0 + da * k / n)) for k in range(n + 1)]


GMIN = 3.0    # vale reto minimo entre 2 pontas/ondas (os arredondamentos dos pes nao se encontram)
ANG = 68.0    # angulo das pontas (igual em todas as paredes)
SO = 0.38     # flecha/corda das ondas (saida a ~74 graus; vale/pe com R1,5)


def _distribui(Wf, b0):
    """n dentes de corda b0 com vales retos iguais (>= GMIN) entre eles; o resto vai para os vales (dentes iguais em todas as paredes)."""
    n = max(1, int((Wf - GMIN) // (b0 + GMIN)))
    g = (Wf - n * b0) / (n + 1)          # vales: n - 1 entre dentes + 2 nas pontas (somam ao patamar MG)
    return n, g


def topo_pontas(xa, xb, y, hp):
    """Pontas iguais (68 graus) com vales retos no nivel y. Pontos da direita para a esquerda (sem os cantos do vinco)."""
    Wf = xb - xa - 2 * MG
    ha = hp + RP * (1 / math.sin(math.radians(ANG / 2)) - 1)   # vertice acima: depois do R2 a ponta fica exatamente em hp
    b0 = 2 * ha * math.tan(math.radians(ANG / 2))
    n, g = _distribui(Wf, b0)
    assert g >= GMIN - 1e-6, 'parede estreita demais para 1 ponta'
    pts = []
    x = xb - MG - g
    pts.append((x + g, y)) if g > 0.05 else None
    for k in range(n):
        pts += [(x, y), (x - b0 / 2, y + ha), (x - b0, y)]
        x -= b0 + g
    out = []
    for p in pts:
        if not out or abs(p[0] - out[-1][0]) > 1e-3 or abs(p[1] - out[-1][1]) > 1e-3: out.append(p)
    if g > 0.05: out.append((xa + MG, y))
    return out, {'n': n, 'base': R(b0), 'angulo_ponta': R(ANG), 'vale_reto': R(g)}


def topo_ondas(xa, xb, y, s):
    """Ondas iguais (arcos de flecha s, corda s/0,38) com vales retos no nivel y; pes arredondados R1,5."""
    Wf = xb - xa - 2 * MG
    b0 = s / SO
    n, g = _distribui(Wf, b0)
    Rr = (b0 * b0 / 4 + s * s) / (2 * s)
    cy = y + s - Rr
    r = RV
    yc = y + r
    dx = math.sqrt((Rr + r) ** 2 - (yc - cy) ** 2)
    out = []
    x = xb - MG - g
    for k in range(n):
        cx = x - b0 / 2
        xr, xl = cx + dx, cx - dx                      # centros dos arredondamentos do pe (direito/esquerdo)
        ar = math.atan2(cy - yc, cx - xr)              # tangencia arco x pe direito
        al = math.atan2(cy - yc, cx - xl)
        out += _arco(xr, yc, r, -math.pi / 2, ar, 0.4)
        out += _arco(cx, cy, Rr, math.atan2(yc - cy, xr - cx), math.atan2(yc - cy, xl - cx))[1:]
        out += _arco(xl, yc, r, al, -math.pi / 2, 0.4)[1:]
        x -= b0 + g
    abert = 180 - 2 * math.degrees(2 * math.atan(2 * s / b0))
    return out, {'n': n, 'base': R(b0), 'flecha': R(s), 'raio_onda': R(Rr), 'saida_graus': R(math.degrees(2 * math.atan(2 * s / b0))), 'vale_reto': R(g)}


def build(C, L, A, t=0.4, boca='pontas', alca='nao'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert alca in ('nao', 'sim'), 'alca = nao | sim'
    com_alca = alca == 'sim'
    assert boca in ('pontas', 'ondas', 'reta'), 'boca = pontas | ondas | reta'
    assert C >= 50 and L >= 35 and L <= C and A >= max(L * 0.75 + 10, 1.1 * L, 80) and A <= 4 * C, \
        'caixa de pipoca: C >= 50, L >= 35, L <= C, A >= 80 e >= 1,1 L (caixa alta), A <= 4 C'
    st = base.build(C, L, A, t, 'nao')
    pc = st.pieces[0]
    Hh = R(A + 2 * t)
    hp0 = R(max(10.0, min(22.0, 0.12 * A)))
    hp = {'pontas': hp0, 'ondas': R(0.75 * hp0), 'reta': 0.0}[boca]   # ondas: flecha = 0,75 da altura das pontas (altura REAL declarada)
    st.code, st.slug = CODE, SLUG
    st.pt = 'Caixa de pipoca - boca ' + {'pontas': 'em pontas', 'ondas': 'em ondas', 'reta': 'reta'}[boca]
    st.en = 'Popcorn box (crash lock bottom, ' + {'pontas': 'pointed', 'ondas': 'scalloped', 'reta': 'straight'}[boca] + ' rim)'
    st.categoria = 'Alimentos'
    st.norma = 'ECMA A60 (fundo automatico), topo aberto com borda decorada (popcorn box)'
    st.material = 'Cartao duplex/triplex 300 a 350 g proprio para alimentos (contato direto: com barreira de gordura PE/PLA para pipoca com manteiga)'
    st.variacoes = {'boca': boca}
    st.params = {'C': C, 'L': L, 'A': A, 'altura_pontas': hp, 'altura_total': R(A + hp), 'A_ate': 'vale da borda'}
    m = [x for x in st.montagem if 'cachepo' not in x.lower()]
    m[-1] = 'Para usar: abrir - o fundo desce e trava sozinho. Encher ate uns 15 mm abaixo do vale da borda.'
    m.append('Fundo automatico com cola: pipoca e graos pequenos nao escapam pelos cantos. Produto leve (ate ~0,5 kg).')
    if boca != 'reta':
        m.insert(1, 'Nao vincar, dobrar nem colar a borda decorada (%s): ela fica de pe, continuando as paredes. Altura total da caixa = A + %g mm.' % ('pontas' if boca == 'pontas' else 'ondas', hp))
    m[-2] = m[-2] + ' Ao abrir, reforcar com os dedos os 4 vincos dos cantos.'
    st.montagem = m
    xs = [0.0, R(C + t), R(C + L + 2 * t), R(2 * C + L + 3 * t), R(2 * C + 2 * L + 3 * t)]
    info = {}
    if boca != 'reta':
        for k, (xa, xb) in zip(('V', 'LE', 'F', 'LD'), zip(xs[:-1], xs[1:])):
            if com_alca and k in ('LE', 'LD'): continue      # laterais com alca: borda reta (raiz limpa das pernas)
            p = pc.panels[k]
            yb = min(y for _, y in p.pts)
            if boca == 'pontas':
                top, inf = topo_pontas(xa, xb, Hh, hp)
                poly = [(xa, yb), (xb, yb), (xb, Hh)] + top + [(xa, Hh)]
                rad = {i: (RP if poly[i][1] > Hh + 1 else RV) for i in range(3, len(poly) - 1)}
                poly = fillet(poly, rad)
            else:
                top, inf = topo_ondas(xa, xb, Hh, hp)
                poly = [(xa, yb), (xb, yb), (xb, Hh)] + top + [(xa, Hh)]
                # remove pontos duplicados consecutivos
                q = []
                for pt in poly:
                    pt = (R(pt[0]), R(pt[1]))
                    if not q or abs(pt[0] - q[-1][0]) > 1e-3 or abs(pt[1] - q[-1][1]) > 1e-3: q.append(pt)
                poly = q
            p.pts = [(R(x), R(y)) for x, y in poly]
            p.cover = [(xa, yb), (xb, yb), (xb, Hh), (xa, Hh)]
            info[k] = inf
            # faixa decorada: so cor / desenho (sem texto pequeno: as pontas/ondas cortam letras)
            pc.no_art.append({'poly': [(xa, R(Hh - 3)), (xb, R(Hh - 3)), (xb, R(Hh + hp + 4)), (xa, R(Hh + hp + 4))],
                              'motivo': 'faixa da borda decorada (pontas/ondas): cor ou desenho, sem texto', 'tipo': 'evitar_texto'})
        if boca == 'pontas':
            pc.checks.append(('pontas iguais de 68 graus em todas as paredes', max(v['angulo_ponta'] for v in info.values()), ANG, 0.01))
            pc.checks.append(('vale reto entre pontas >= 3 mm', max(min(v['vale_reto'] for v in info.values()), GMIN), min(v['vale_reto'] for v in info.values()), 0.01))
        else:
            pc.checks.append(('vale reto entre ondas >= 3 mm', max(min(v['vale_reto'] for v in info.values()), GMIN), min(v['vale_reto'] for v in info.values()), 0.01))
            pc.checks.append(('saida das ondas <= 76 graus (vale/pe com R1,5 abre >= 28 graus)', min(max(v['saida_graus'] for v in info.values()), 76), max(v['saida_graus'] for v in info.values()), 0.01))
        pc.checks.append(('altura real da borda (ponta/crista acima do vale) = declarada', R(max(y for k in (('V', 'F') if com_alca else ('V', 'LE', 'F', 'LD')) for _, y in pc.panels[k].pts) - Hh), hp, 0.05))
    # area da logo na Frente: abaixo da faixa decorada e acima do fundo (0,25 a altura)
    yl0 = R(max(t + 8, 0.25 * Hh)); yl1 = R(Hh - (12 if boca != 'reta' else 8))
    al = [(R(xs[2] + 8), yl0), (R(xs[3] - 8), yl0), (R(xs[3] - 8), yl1), (R(xs[2] + 8), yl1)]
    for a in pc.art:
        if a['panel'] == 'F': a['area_logo'] = al
        a['nota'] = 'texto de pe (caixa em pe); a faixa da borda decorada aceita cor/desenho, sem texto'
    pc.box['bbox'] = (0, xs[1], 0, R(Hh + hp), -R(L + t), 0)
    pc.box['bbox_cobertura'] = (0, xs[1], 0, Hh, -R(L + t), 0)
    pc.box['posicao_uso'] = 'em pe, boca para cima'
    pc.cotas_v = [cv for cv in pc.cotas_v] + ([(Hh, R(Hh + hp), '%g' % hp)] if hp else [])
    st.info_boca = info
    if com_alca:
        _alca(st, pc, C, L, A, t, xs, Hh, hp, boca)
    return st


def _alca(st, pc, C, L, A, t, xs, Hh, hp, boca):
    """Alca de cartao nas 2 laterais (construcao E0077): perna vertical no meio da lateral + topo que dobra 90 graus para dentro;
    as 2 pontas se sobrepoem ov no meio da boca e colam (cola no lado impresso da ponta de baixo, a outra pousa por cima)."""
    wa = R(min(max(18.0, 0.35 * L), 26.0))
    assert L >= wa + 16, 'alca: L >= %g (largura da alca + 2 x 8 mm de borda)' % (wa + 16)
    Hf = R(min(max(0.4 * C + 10, 40.0), 70.0))       # vao livre para a mao acima das pontas/ondas
    Ha = R(hp + Hf)                                  # perna acima da borda reta da lateral
    span = R(C + t)                                  # distancia entre os planos das laterais (eixo das paredes)
    ov = R(min(max(27.0, 0.3 * C), 40.0))          # (banca vinco) minimo 27: faixa de cola >= 23 mm
    half = R(span / 2.0 + ov / 2.0)
    rr = R(min(12.0 if wa >= 26 else 10.0, (L - wa) / 2.0 - 3.0))   # (banca corte) R12 na perna de 26 mm
    st.pt += ' com alça'; st.en = st.en[:-1] + ', with handle)'
    st.variacoes['alca'] = 'sim'
    st.params.update({'alca_vao_livre_mm': Hf, 'alca_altura_sobre_lateral_mm': Ha, 'alca_largura_mm': wa, 'alca_sobreposicao_mm': ov,
                      'altura_total_com_alca': R(A + Ha + t)})
    ids = {}
    for k, (xa, xb), sobe in (('LE', (xs[1], xs[2]), 0.0), ('LD', (xs[3], xs[4]), t)):
        p = pc.panels[k]
        yb = min(y for _, y in p.pts)
        xm = (xa + xb) / 2.0
        a, b = R(xm - wa / 2), R(xm + wa / 2)
        hv = R(Hh + Ha + sobe)                       # a ponta da LD fica por cima (1 espessura acima)
        poly = [(xa, yb), (xb, yb), (xb, Hh), (b, Hh), (b, hv), (a, hv), (a, Hh), (xa, Hh)]
        poly = fillet(poly, {3: rr, 6: rr})
        p.pts = [(R(x), R(y)) for x, y in poly]
        p.cover = [(xa, yb), (xb, yb), (xb, Hh), (xa, Hh)]
        top = fillet([(a, hv), (b, hv), (b, R(hv + half)), (a, R(hv + half))], {2: 4.0, 3: 4.0})
        aid = 'A' + k[1]
        pc.add(aid, 'Alça (topo)', 'Handle (top)', 'alca', [(R(x), R(y)) for x, y in top], k, [(b, hv), (a, hv)], ANG_ALCA)
        ids[k] = (a, b, hv)
    # cola: ponta da LE (por baixo) recebe cola no lado impresso na faixa da sobreposicao; a da LD pousa por cima
    a, b, hv = ids['LE']
    zona = sbox(a - 1, R(hv + half - ov + 1.0), b + 1, R(hv + half + 1))
    gp = Polygon(pc.panels['AE'].pts).intersection(zona).buffer(-1.5)
    gpts = [(R(x), R(y)) for x, y in gp.exterior.coords[:-1]]
    pc.glue.append({'panel': 'AE', 'target': 'AD', 'poly': gpts, 'lado': 'frente', 'nota': 'cola no lado impresso da ponta da alça (sem tinta/verniz nessa faixa); a outra ponta pousa por cima'})
    pc.no_art.append({'poly': gpts, 'motivo': 'cola da alça', 'tipo': 'proibido'})
    for a_ in pc.art:
        if a_['panel'] in ('LE', 'LD'): a_['nota'] = 'lateral + perna da alça (texto na parte de baixo, de pé)'
    pc.art.append({'panel': 'AD', 'up3d': (0, 0, 1), 'principal': False, 'nota': 'topo da alça (ponta de cima): cor/texto curto ao longo da alça'})
    pc.art.append({'panel': 'AE', 'up3d': (0, 0, 1), 'principal': False, 'nota': 'ponta de baixo da alça: à vista fora da sobreposição; a faixa sob a AD é cola'})
    yt = R(Hh + Ha)
    x0, x1, y0, y1, z0, z1 = pc.box['bbox']
    pc.box['bbox'] = (x0, x1, y0, R(max(y1, yt + t + 0.5)), z0, z1)
    pc.box.setdefault('planos_extra', {}).update({'y_alca': (1, yt), 'y_alca_cima': (1, R(yt + t))})
    pc.checks += [('alça: as 2 pontas se sobrepõem no meio (mm)', 2 * half - span, ov, 0.01),
                  ('ponta da LD 1 espessura acima (pousa sobre a outra)', R(ids['LD'][2] - ids['LE'][2]), t, 0.01),
                  ('vão livre da mão acima das pontas/ondas >= 40 mm', min(Hf, 40.0), 40.0, 0.01),
                  ('borda reta da lateral ao lado da perna >= 8 mm', min((L - wa) / 2.0, 8.0), 8.0, 0.01)]
    m = st.montagem
    m.insert(len(m) - 2, 'Alça: dobrar as 2 pontas de cima da alça 90 graus para dentro no vinco; passar cola na faixa verde da ponta da lateral esquerda (lado impresso) e encostar a ponta da lateral direita por cima, sobrepondo %g mm. Segurar 30 s. Carregar só pela alça com conteúdo leve (pipoca, doces).' % ov)
    st.params['ficha_alca'] = 'curva perna-lateral R %g; vinco do topo da alça 1,5 pt; fibra do cartão no sentido da altura (alça) recomendado; carga leve (até ~0,3 kg); com fibra vertical usar canal um pouco mais largo e vinco mais raso nos 4 vincos dos cantos; produção: montar 2 por folha cabeça-com-pé (180 graus, perna/alça de uma no vão sobre a Frente/Verso da outra, >= 3 mm entre contornos)' % rr


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
