# -*- coding: utf-8 -*-
"""E0059 - Caixa para cupcake com berco (1 a 12 cupcakes): caixa alta de tampa articulada com abas de po e visor (base E0056)
+ berco (calco sem cola) com 1 furo por cupcake, que segura a forminha e o cupcake nao tomba nem amassa a cobertura.
C x L x A = medida interna da caixa. A >= altura do cupcake com cobertura + 10 mm. Furo padrao 58 mm: a forminha n. 0 (base 50 mm) passa e o cupcake apoia no fundo; o berco so segura (guia).
Uso: python E0059_caixa_cupcake_berco.py C L A [t] [--var visor=tampa|nao|tampa_frente] [--var grade=auto|2x2|3x2...] [--var d=auto|45]"""
from molderto import Structure, Piece, R, rect, circle, fillet, cli
import E0056_caixa_bolo as base

CODE, SLUG = 'E0059', 'caixa_cupcake_berco'
SIZES = [(80, 80, 90), (150, 150, 90), (225, 150, 90)]     # 1, 4 e 6 cupcakes
PASSO = 70.0          # celula >= 70 mm: forminha 52 mm + cobertura de ate ~68 mm sem encostar no vizinho


def build(C, L, A, t=0.5, visor='tampa', grade='auto', d='auto', dedo='sim'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert visor in ('nao', 'tampa', 'tampa_frente')
    assert C >= 75 and L >= 75 and A >= 70, 'minimos: C 75, L 75, A 70 mm'
    # (E0056 pede C, L >= 120; aqui a caixa de 1 cupcake e menor: lingueta e abas de po continuam validas a partir de 75)
    b = _caixa(C, L, A, t, visor, dedo)
    pc = b.pieces[0]
    Tk = [p for p in pc.panels.values() if p.id == 'LG'][0].poly.bounds
    Tk = R(Tk[3] - Tk[1])
    st = Structure(CODE, SLUG, 'Caixa para cupcake com berço (1 a 12)', 'Cupcake box with insert (1 to 12)', 'Alimentos',
                   'bandeja colada (ECMA B) + tampa articulada com lingueta e abas de po (base E0056) + berco furado sem cola (base E0022)',
                   {'C': C, 'L': L, 'A': A}, t, 'Cartao triplex 350 g (t 0,5) proprio para alimento; berco no mesmo cartao',
                   {k: v for k, v in b.variacoes.items() if k != 'formato'}, [])
    # ---------- berco ----------
    Wx = R(C - 1.5 - 2 * t); Wy = R(L - 1.5 - 2 * t)        # folga + pernas + abas de cola por dentro das paredes
    Hb = 15.0     # (banca r1 vinco/corte) berco GUIA: a forminha (base 50 mm) passa pelo furo e o cupcake apoia no fundo; antes subia ~23 mm e a tampa amassava a cobertura
    assert Hb <= A - Tk - 3.0, 'berco alto demais para a lingueta (A pequeno)'
    Hl = R(Hb - t / 2)
    if grade == 'auto':
        nx, ny = max(1, int(Wx // PASSO)), max(1, int(Wy // PASSO))
    else:
        nx, ny = map(int, grade.lower().split('x'))
    cw, ch = Wx / nx, Wy / ny
    dd = R(min(58.0, min(cw, ch) - 12.0)) if d == 'auto' else R(float(d))
    assert dd >= 54.0, 'furo < 54 mm (forminha n. 0 nao passa): caixa pequena para a grade %dx%d' % (nx, ny)
    assert dd <= min(cw, ch) - 10.0 + 1e-6, 'furo grande demais para a grade (ponte < 10 mm)'
    st.variacoes.update({'grade': '%dx%d' % (nx, ny), 'd': '%g' % dd})
    st.montagem = [m for m in b.montagem if 'bolo' not in m.lower() and not m.startswith('Fechar a tampa') and not m.startswith('Dobrar as 2 abas') and not m.startswith('Para abrir')] + [
        'Berco: dobrar as 4 pernas para baixo e assentar o berco no fundo da caixa (sem cola).',
        'Colocar cada cupcake (na forminha) num furo: a forminha desce ate o fundo e o berco nao deixa tombar.',
        'Fechar: dobrar as 2 abas de po para dentro, fechar a tampa por cima e encaixar a lingueta por dentro da frente.',
        'Para abrir: puxar pelo recorte de dedo da parede da frente.']
    pb = Piece('berco', 'Berco', 'Insert')
    pb.add('P', 'Plataforma do berco', 'Insert platform', 'face', rect(0, 0, Wx, Wy))
    pb.add('PF', 'Perna frente', 'Front leg', 'leg', rect(0, -Hl, Wx, 0), 'P', [(1.0, 0), (R(Wx - 1.0), 0)], 90)
    pb.add('PV', 'Perna tras', 'Back leg', 'leg', rect(0, Wy, Wx, Wy + Hl), 'P', [(1.0, Wy), (R(Wx - 1.0), Wy)], 90)
    rc = R(t + 0.5)
    pb.add('PE', 'Perna esquerda', 'Left leg', 'leg', rect(-Hl, rc, 0, Wy - rc), 'P', [(0, R(rc + 1.0)), (0, R(Wy - rc - 1.0))], 90)
    pb.add('PD', 'Perna direita', 'Right leg', 'leg', rect(Wx, rc, Wx + Hl, Wy - rc), 'P', [(Wx, R(rc + 1.0)), (Wx, R(Wy - rc - 1.0))], 90)
    for k in ('PF', 'PV', 'PE', 'PD'):
        p = pb.panels[k]
        x0, y0, x1, y1 = p.poly.bounds
        pts = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
        idx = {'PF': {0: 2.0, 1: 2.0}, 'PV': {2: 2.0, 3: 2.0}, 'PE': {0: 2.0, 3: 2.0}, 'PD': {1: 2.0, 2: 2.0}}[k]
        p.cover = p.pts if k in ('PF', 'PV') else (rect(-Hl, 0, 0, Wy) if k == 'PE' else rect(Wx, 0, Wx + Hl, Wy))
        p.pts = fillet(pts, idx)
        pb.no_art.append({'poly': p.pts, 'motivo': 'perna (escondida dentro da caixa)', 'tipo': 'escondido_aceita_sangria'})
    from shapely.geometry import Polygon as _P
    holes = []
    for i in range(nx):
        for j in range(ny):
            hp = circle(R(cw * (i + 0.5)), R(ch * (j + 0.5)), dd / 2, 64)
            pb.extra_cuts.append({'pts': hp, 'closed': True, 'nome': 'furo do cupcake'})
            pb.no_art.append({'poly': hp, 'motivo': 'furo do cupcake', 'tipo': 'proibido'})
            holes.append(hp)
    ponte = min(_P(rect(0, 0, Wx, Wy)).exterior.distance(_P(h)) for h in holes)
    pb.so_cor.append('P')
    pb.so_cor_info = {'P': {'furos': [e['pts'] for e in pb.extra_cuts if e.get('closed')]}}   # (28/11 12h17, banca arte E0061) furos do berco no JSON (3D)
    pb.box = {'bbox': (0, Wx, 0, Wy, -Hl, 0), 'faces': ['z1', 'x0', 'x1', 'y0', 'y1']}
    pb.checks += [('berco = C - 1,5 - 2t', Wx, C - 1.5 - 2 * t, 0.01), ('berco = L - 1,5 - 2t', Wy, L - 1.5 - 2 * t, 0.01),
                  ('perna = altura do berco - t/2', Hl, Hb - t / 2, 0.01),
                  ('ponte furo-vinco >= 5 mm', min(ponte, 5.0), 5.0, 0.01),
                  ('berco abaixo da lingueta (A - Tk - 3)', min(Hb, A - Tk - 3.0), Hb, 0.01)]
    pb.cotas_h = [(-Hl, 0, '%g' % Hl), (0, Wx, '%g' % Wx), (Wx, Wx + Hl, '%g' % Hl)]
    pb.cotas_v = [(-Hl, 0, '%g' % Hl), (0, Wy, '%g' % Wy), (Wy, Wy + Hl, '%g' % Hl)]
    st.pieces = [pc, pb]
    return st


def _caixa(C, L, A, t, visor, dedo):
    """Caixa da E0056 liberada para C, L >= 75 (1 cupcake)."""
    if C >= 120 and L >= 120:
        return base.build(C, L, A, t, visor=visor, formato='retangular', dedo=dedo)
    import inspect
    code = inspect.getsource(base.build).replace("assert C >= 120 and L >= 120 and A >= 50, 'minimos: C 120, L 120, A 50 mm'",
                                                  "assert C >= 75 and L >= 75 and A >= 50")
    ns = dict(base.__dict__)
    exec(code, ns)
    return ns['build'](C, L, A, t, visor=visor, formato='retangular', dedo=dedo)


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
