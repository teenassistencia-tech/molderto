# -*- coding: utf-8 -*-
"""E0078 - Display de mesa triangular (table tent / prisma de mesa / porta-cardapio de mesa).
Base + Verso + Frente (prisma triangular deitado, aresta em cima) + aba de cola que deita SOBRE a base por dentro.
Pontas abertas ou fechadas (2 triangulos presos no Verso com abinha colada por dentro da Frente).
Uso: cardapio de mesa, promocao no balcao, QR code / Pix, plaquinha de mesa reservada, evento, casamento.
C = largura, L = profundidade da base, A = altura (da mesa ate a aresta de cima). Medidas externas.
Cartao 300 a 400 g.
fecho=cola (aba colada sobre a base) | trava (SEM COLA: a aba deita sobre a base e a lingueta com orelhas passa pela fenda do vinco de tras e sai rente a mesa).
Uso: python E0078_display_mesa_triangular.py C L A [t] [--var pontas=abertas|fechadas] [--var fecho=cola|trava]"""
import math
from shapely.geometry import Polygon, LineString
from molderto import Structure, Piece, R, rect, rrect, fillet, cli
from molderto_pecas import cola_recuada

CODE, SLUG = 'E0078', 'display_mesa_triangular'
SIZES = [(100, 50, 100), (150, 70, 150), (210, 100, 200)]


def build(C, L, A, t=0.4, pontas='abertas', fecho='cola'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert pontas in ('abertas', 'fechadas'), 'pontas = abertas ou fechadas'
    assert fecho in ('cola', 'trava'), 'fecho = cola ou trava'
    trava = fecho == 'trava'
    assert 60 <= C <= 320 and 35 <= L <= 160 and 50 <= A <= 320, 'C 60 a 320, L 35 a 160, A 50 a 320 mm'
    assert 0.3 <= t <= 0.7, 'espessura 0,3 a 0,7 mm (cartao 250 a 450 g)'
    assert A >= 0.6 * L, 'display muito baixo: A >= 0,6 L (senao as faces ficam deitadas demais para ler)'
    assert A <= 2.2 * L, 'display alto demais para a base: A <= 2,2 L (aresta de cima abaixo de 25 graus racha o vinco e o display tomba)'
    beta = math.atan2(A, L / 2.0)                    # angulo base-face
    s = math.hypot(L / 2.0, A)                       # face inclinada (vinco a vinco)
    sf = R(s - t)                                     # Frente 1 t mais curta: a aba de cola pousa SOBRE a base (por dentro)
    s = R(s)
    T = R(min(max(15.0, 0.35 * L), L - 8.0))          # aba de cola sobre a base
    if trava:   # aba deita sobre a base inteira e para antes da face interna do Verso (folga 0,5 mm)
        T = R(L - t * math.cos(beta) - t / math.sin(beta) - t / math.tan(beta) - 0.5)
    e1 = R(2 * t + 1.0) if pontas == 'fechadas' else 0.0   # aba de cola recua das pontas (a ponta triangular desce ate a base)
    st = Structure(CODE, SLUG, ('Display de mesa (pontas %s, trava)' % pontas if trava else 'Display de mesa triangular (pontas %s)' % pontas), 'Table tent display (%s ends%s)' % ('open' if pontas == 'abertas' else 'closed', ', glue-free lock' if trava else ''),
                   'Display de balcão', 'display de mesa / table tent: prisma triangular deitado (base + 2 faces inclinadas) com aba de cola sobre a base; pontas abertas ou fechadas por triângulos com abinha colada por dentro da Frente',
                   {'C': C, 'L': L, 'A': A}, t, 'Cartão triplex/duplex 300 a 400 g (couché ou supremo); até C 150: 300 g; FIBRA paralela a C (ao longo da aresta de cima); sem verniz UV 1,5 mm de cada lado da aresta', {'pontas': pontas, 'fecho': fecho},
                   ['Vincar todas as linhas azuis (o vinco da aresta de cima dobra quase ao meio: vincar bem).',
                    'Dobrar o Verso para cima na borda de trás da base e a Frente para baixo na aresta de cima.',
                    'Passar cola na faixa verde da aba (lado impresso) e assentar a aba sobre a base, por dentro, encostando a Frente na borda da base. Segurar 30 s.'])
    if pontas == 'fechadas':
        st.montagem = st.montagem[:2] + ['Dobrar os 2 triângulos das pontas para dentro e as abinhas da borda inclinada deles para dentro (90 graus).',
                                         'Passar fita dupla face (recomendado) ou cola nas abinhas das pontas e na faixa verde da aba da base; fechar a Frente de uma vez: ela assenta sobre as abinhas e a aba pousa sobre a base, por dentro. Pressionar a Frente e a base por fora 30 s.']
    else:
        st.montagem[2] += ' Com C acima de 200: usar fita dupla face ou cola de pega rápida e pressionar com uma régua pelas pontas abertas.'
    if trava:
        st.montagem = ['Vincar todas as linhas azuis (o vinco da aresta de cima dobra quase ao meio: vincar bem). Pré-dobrar a base e o Verso 90 graus para abrir a fenda do vinco de trás.',
                       'Dobrar o Verso para cima na borda de trás da base e a Frente para baixo na aresta de cima.'
                       + (' Dobrar os 2 triângulos das pontas para dentro e as abinhas deles para dentro (90 graus): elas ficam presas por dentro da Frente, SEM cola.' if pontas == 'fechadas' else ''),
                       'Deitar a aba da Frente sobre a base, por dentro, e empurrar a lingueta pela fenda do vinco de trás até as 2 orelhas passarem (clique): a lingueta sai uns 7 mm atrás, rente à mesa. SEM COLA: para desmontar, apertar as orelhas e puxar a lingueta de volta.']
    pc = Piece('display', 'Display', 'Tent')
    # base (raiz) y 0..L ; Verso y L..L+s ; Frente y L+s..L+s+sf ; aba y ..+T
    pc.add('B', 'Base (por baixo)', 'Base (underside)', 'face', rect(0, 0, C, L))
    y1 = R(L + s); y2 = R(y1 + sf)
    pc.add('V', 'Verso', 'Back', 'face', rect(0, L, C, y1), 'B', [(0, L), (C, L)], R(180 - math.degrees(beta)))
    pc.add('F', 'Frente', 'Front', 'face', rect(0, y1, C, y2), 'V', [(0, y1), (C, y1)], R(2 * math.degrees(beta)))
    ch = R(min(4.0, T * 0.3))
    ap = fillet([(e1, y2), (C - e1, y2), (C - e1 - ch, R(y2 + T)), (e1 + ch, R(y2 + T))], {2: 2.0, 3: 2.0})
    pc.add('CL', 'Aba de cola', 'Glue flap', 'glue', ap, 'F', [(e1, y2), (C - e1, y2)], R(180 - math.degrees(beta)))
    if not trava:
        gc = cola_recuada(ap, [(e1, y2), (C - e1, y2)], 2.0)
        pc.glue.append({'panel': 'CL', 'target': 'B', 'poly': gc, 'lado': 'frente',
                        'nota': 'cola no lado impresso da aba (sem tinta/verniz na faixa); gruda por dentro da base'})
        pc.no_art.append({'poly': gc, 'motivo': 'cola', 'tipo': 'proibido'})
    pc.no_art.append({'poly': ap, 'motivo': 'aba escondida (sobre a base, por dentro)', 'tipo': 'escondido_aceita_sangria'})
    if trava:
        pc.panels['CL'].pt = 'Aba da trava'; pc.panels['CL'].en = 'Lock flap'; pc.panels['CL'].role = 'tab'
        # lingueta com orelhas: passa pela fenda do vinco Base/Verso e sai rente a mesa
        w = R(min(40.0, max(14.0, 0.25 * C)))          # pescoco
        eo = 1.5                                        # (banca corte) orelha 1,5 mm por lado (fenda = w + 1: trava 1,0 mm por lado)
        rr_ = 1.5                                       # (banca corte) raiz da lingueta R 1,5 (concava, nao rasga)
        yF = R(y2 + T)                                  # borda da aba (antes do Verso)
        far_y = t * math.cos(beta) + T                  # na montagem: distancia da borda da aba ate a frente da base
        nk = R(L - far_y + 1.0)                         # (banca vinco/corte) ombro RETO a 1,0 mm alem do vinco de tras
        hl = 7.0                                        # cabeca (sai atras, rente a mesa)
        xc = C / 2.0
        import numpy as _np
        arcE = [(-w / 2 - rr_ + rr_ * math.sin(th), rr_ - rr_ * math.cos(th)) for th in _np.linspace(0, math.pi / 2, 7)]   # raiz esquerda: de (-w/2-r,0) a (-w/2,r)
        body = [(w / 2, nk), (w / 2 + eo, nk), (w / 2 + eo, nk + hl - 3), (w / 2 - 2, nk + hl), (-w / 2 + 2, nk + hl), (-w / 2 - eo, nk + hl - 3), (-w / 2 - eo, nk), (-w / 2, nk)]
        body = fillet(body, {1: 0.5, 2: 1.0, 3: 1.5, 4: 1.5, 5: 1.0, 6: 0.5})
        left_root = arcE                                   # (-w/2-r,0) ... (-w/2,r)
        right_root = [(-x, y) for x, y in arcE][::-1]      # (w/2,r) ... (w/2+r,0)
        poly_loc = [(-w / 2 - rr_, 0.0), (w / 2 + rr_, 0.0)] + right_root[::-1][1:] + body + left_root[::-1][:-1]
        i0 = poly_loc.index((w / 2, nk)); i1 = poly_loc.index((-w / 2, nk))
        poly_loc = fillet(poly_loc, {i0: 0.3, i1: 0.3})   # (banca corte r2) pe da orelha R 0,3 (canto concavo onde a orelha flexiona)
        lt = [(R(xc + x), R(yF + y)) for x, y in poly_loc]
        axl = [(R(xc - w / 2 - rr_), yF), (R(xc + w / 2 + rr_), yF)]
        pl_ = pc.add('LT', 'Lingueta', 'Locking tongue', 'tab', lt, 'CL', axl, 0.0)
        pl_.macio = True    # sem vinco: a lingueta segue reta pela fenda (so divisa no 3D)
        pc.no_art.append({'poly': lt, 'motivo': 'lingueta: a cabeca fica a vista atras, rente a mesa, pelo lado SEM impressao (cor do cartao)', 'tipo': 'proibido'})
        # (banca vinco/corte) fenda assimetrica: 0,8 mm para o lado da base e 2t + 1,0 subindo no Verso; vinco interrompido 1,5 mm antes
        hb_ = 0.8; hv_ = R(2 * t + 1.0); rs = R((hb_ + hv_) / 2.0)
        sl = rrect(R(xc - w / 2 - 0.5), R(L - hb_), R(xc + w / 2 + 0.5), R(L + hv_), rs)
        pc.extra_cuts.append({'pts': sl, 'closed': True, 'nome': 'fenda da trava (no vinco Base/Verso)', 'recuo_vinco': 1.5})
        pc.no_art.append({'poly': sl, 'motivo': 'fenda da trava', 'tipo': 'proibido'})
        pc.checks += [('aba da trava para antes da face interna do Verso (folga 0,5 mm)', R(far_y + t / math.sin(beta) + t / math.tan(beta) + 0.5), L, 0.01),
                      ('orelhas passam da fenda (trava por lado >= 1,0 mm)', eo - 0.5 >= 1.0, True, 0),
                      ('fenda >= 2,0 mm de altura (faca de grafica)', hb_ + hv_ >= 2.0, True, 0),
                      ('lingueta cabe na aba (pescoço + raízes <= largura da borda da aba - 10 mm)', w + 2 * rr_ <= C - 2 * e1 - 2 * ch - 10, True, 0)]
    # pontas fechadas: triangulos presos nas bordas laterais do Verso
    if pontas == 'fechadas':
        hb = R(t + 1.0)      # borda de baixo sobe t + 1 (assenta sobre a aba/base)
        di = R(t + 0.3)      # (banca corte/vinco) borda inclinada recua t + 0,3 da Frente: e o vinco da abinha de cola que vai por dentro da Frente
        for sid, xs, sg in (('D', 0.0, -1), ('E', C, 1)):   # vista de frente (para cima = -z), x = 0 fica a DIREITA
            H0 = (xs, L); H1 = (xs, y1)
            # vertice P: |P-H0| = L (base) ; |P-H1| = s (Frente)
            yp = (L * L) / (2 * s)                        # distancia ao longo de H0->H1 (lei dos cossenos, triangulo isosceles s, s, L)
            xp = math.sqrt(max(L * L - yp * yp, 0.0))
            P = (R(xs + sg * xp), R(L + yp))
            tri = Polygon([H0, H1, P])
            tri = tri.difference(LineString([H0, P]).buffer(hb, cap_style=2, join_style=2))
            tri = tri.difference(LineString([P, H1]).buffer(di, cap_style=2, join_style=2))
            tri = tri.intersection(Polygon(rect(xs if sg > 0 else xs - 500, L, xs + 500 if sg > 0 else xs, y1)))
            pts = [(R(x), R(y)) for x, y in tri.exterior.coords[:-1]]
            # arredonda a ponta (vertice mais longe do eixo) R 3 e quina de baixo R 1
            far = max(range(len(pts)), key=lambda i: abs(pts[i][0] - xs))
            pts = fillet(pts, {far: 3.0})
            on = sorted([p for p in pts if abs(p[0] - xs) < 1e-6], key=lambda p: p[1])
            ax = [on[0], on[-1]]
            pid = 'P' + sid
            pc.add(pid, 'Ponta ' + ('direita' if sid == 'D' else 'esquerda'), ('Right' if sid == 'D' else 'Left') + ' end', 'face', pts, 'V', ax, 90,
                   cover=[H0, H1, P] if sg > 0 else [H0, P, H1])
            # abinha de cola na borda inclinada (vai por dentro da Frente, cola no lado impresso)
            import numpy as _np
            u = _np.subtract(H1, P); u = u / _np.linalg.norm(u)
            nin = _np.array([-u[1], u[0]])
            if _np.dot(nin, _np.subtract(H0, P)) < 0: nin = -nin      # normal para dentro do triangulo
            Q0 = _np.array(P) + nin * di
            onl = [p for p in pts if abs(_np.dot(_np.subtract(p, Q0), nin)) < 0.01]
            onl.sort(key=lambda p: _np.dot(_np.subtract(p, Q0), u))
            Ea, Eb = _np.array(onl[0]), _np.array(onl[-1])
            wtab = R(min(10.0, max(8.0, 0.1 * s)))
            a = Ea + u * 3.0; b = Eb - u * 4.0
            assert _np.dot(b - a, u) > 2 * wtab + 10, 'ponta pequena demais para a abinha de cola'
            no = -nin
            tab = [tuple(a), tuple(b), tuple(b + no * wtab - u * wtab), tuple(a + no * wtab + u * wtab)]
            tab = fillet([(R(x), R(y)) for x, y in tab], {2: 2.0, 3: 2.0})
            tid = 'AC' + sid
            ax2 = [(R(a[0]), R(a[1])), (R(b[0]), R(b[1]))]
            tab[0], tab[1] = ax2[0], ax2[1]
            # vertices da dobradica tambem no contorno da ponta (divisa identica: sem lasca de arredondamento na uniao)
            qq = pc.panels[pid].pts
            ia = qq.index(tuple(onl[0])); ib = qq.index(tuple(onl[-1]))
            if (ia + 1) % len(qq) == ib: qq = qq[:ia + 1] + [ax2[0], ax2[1]] + qq[ia + 1:]
            elif (ib + 1) % len(qq) == ia: qq = qq[:ib + 1] + [ax2[1], ax2[0]] + qq[ib + 1:]
            else: raise AssertionError('borda inclinada da ponta nao encontrada')
            pc.panels[pid].pts = qq
            pc.add(tid, 'Abinha de cola', 'Glue tab', 'glue', tab, pid, ax2, 90)
            if not trava:
                g2 = cola_recuada(tab, ax2, 1.5)
                pc.glue.append({'panel': tid, 'target': 'F', 'poly': g2, 'lado': 'frente', 'nota': 'cola no lado impresso da abinha; gruda por dentro da Frente'})
                pc.no_art.append({'poly': g2, 'motivo': 'cola', 'tipo': 'proibido'})
            else:
                pc.panels[tid].pt = 'Abinha de encaixe'; pc.panels[tid].en = 'Tuck tab'; pc.panels[tid].role = 'tab'
            pc.no_art.append({'poly': tab, 'motivo': 'abinha escondida (por dentro da Frente)', 'tipo': 'escondido_aceita_sangria'})
    # caixa montada (referencial da faca: base em z = 0, display para -z)
    nn = math.hypot(A, L / 2.0)
    nV = (0.0, A / nn, -(L / 2.0) / nn); nF = (0.0, -A / nn, -(L / 2.0) / nn)
    apex_y, apex_z = L / 2.0, -A
    pl = {'B': ((0, 0, 1.0), 0.0), 'V': (nV, R(nV[1] * L)), 'F': (nF, 0.0), 'x0': ((-1.0, 0, 0), 0.0), 'x1': ((1.0, 0, 0), C)}
    f3 = {'B': [(0, 0, 0), (C, 0, 0), (C, L, 0), (0, L, 0)],
          'V': [(0, L, 0), (C, L, 0), (C, apex_y, apex_z), (0, apex_y, apex_z)],
          'F': [(0, 0, 0), (C, 0, 0), (C, apex_y, apex_z), (0, apex_y, apex_z)]}
    if pontas == 'fechadas':
        f3['x0'] = [(0, 0, 0), (0, L, 0), (0, apex_y, apex_z)]
        f3['x1'] = [(C, 0, 0), (C, L, 0), (C, apex_y, apex_z)]
    pc.box = {'bbox': (0, C, 0, L, -A, 0), 'faces': [],
              'planos3d': {k: (tuple(R(c, ) for c in n), R(d)) for k, (n, d) in pl.items()},
              'faces3d': f3}
    if trava: pc.box['fora_ok'] = ('LT',)
    # arte
    pc.art.append({'panel': 'F', 'up3d': (0, 0, -1), 'principal': True, 'nota': 'frente (cardápio / promoção / QR code): para cima = aresta de cima'})
    pc.art.append({'panel': 'V', 'up3d': (0, 0, -1), 'nota': 'verso (lido por quem está do outro lado da mesa): para cima = aresta de cima'})
    pc.art.append({'panel': 'B', 'up3d': (0, -1, 0), 'nota': 'face de BAIXO (fica na mesa): só dados/contato; topo do texto para a Frente'})
    if pontas == 'fechadas':
        for k in ('PE', 'PD'):
            pc.art.append({'panel': k, 'up3d': (0, 0, -1), 'nota': 'ponta triangular (lateral): ícone/cor; topo para a aresta'})
    # checks
    pc.checks += [('Verso vinco a vinco = raiz((L/2)^2 + A^2)', s, math.hypot(L / 2, A), 0.01),
                  ('Frente = Verso - t (aba de cola sobre a base)', sf, s - t, 0.01),
                  ('aba de cola cabe na base com folga >= 8 mm', L - T >= 8.0 or trava, True, 0),
                  ('ângulo da aresta de cima >= 25 graus', 180 - 2 * math.degrees(beta) >= 25, True, 0)]
    st.params['face_inclinada_mm'] = s
    st.params['angulo_aresta_graus'] = R(180 - 2 * math.degrees(beta))
    st.params['ficha_faca'] = ('vinco 2 pt (1,5 pt em cartão <= 300 g), canal = régua + 1,5 t; aresta de cima dobra %g graus: vinco no sentido da fibra; '
                               'cantos do contorno vivos só onde vinco encontra corte; aba de cola chanfrada (sem canto vivo)' % R(2 * math.degrees(beta)))
    pc.cotas_h = [(0, C, '%g' % C)]
    pc.cotas_v = [(0, L, '%g' % L), (L, y1, '%.1f' % s), (y1, y2, '%.1f' % sf), (y2, R(y2 + T), '%g' % T)]
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
