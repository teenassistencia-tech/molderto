# -*- coding: utf-8 -*-
"""X0006 - Caixa Tampa-Painel (Stay-Open Box) - Exclusivas Molderto, INVENCAO (aguarda teste fisico do Paulo).
Caixa tipo correio sem cola de montagem (laterais roladas, orelhas presas, lingueta na frente) com 2 FOLES em losango
na dobradica da tampa: ao abrir, os foles ficam planos e seguram a tampa parada a ~100 graus (painel de mensagem:
face interna da tampa = De/Para, cardapio, QR do Pix). Fechada, cada fole dobra pela diagonal e fica rente a lateral.
Fole = T1 (triangulo preso na faixa da tampa) + T2 (triangulo, vinco na diagonal) + aba de cola colada na lateral interna.
C x L x A = medida interna. Uso: python X0006_caixa_tampa_painel.py C L A [t] [--var abertura=100]"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'estruturas'))
from molderto import Structure, Piece, R, rect, fillet, cli
from molderto_ondulado import caixa_parede_dupla, _strip, _swap
from shapely.geometry import Polygon as _P

CODE, SLUG = 'X0006', 'caixa_tampa_painel'
SIZES = [(120, 120, 50), (200, 150, 70), (280, 210, 90)]


def build(C, L, A, t=0.4, abertura='105'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    th = float(abertura)
    assert 100 <= th <= 110, 'abertura da tampa entre 100 e 110 graus'
    assert C >= 80 and L >= 80 and 50 <= A <= 110, 'minimos: C 80, L 80; A entre 50 e 110 mm (abaixo de ~48 mm a cola do fole cai fora do pouso da aba - teste automatico 29/11)'
    assert t <= 0.5, 'invencao em cartao (t <= 0,5 mm); ondulado nao testado'
    h = math.radians(th / 2)
    st = Structure(CODE, SLUG, 'Caixa Tampa-Painel (tampa fica aberta sozinha)', 'Stay-Open Box (self-standing lid panel)', 'Exclusivas Molderto',
                   'invencao Molderto (corpo tipo correio FEFCO 0427 em cartao + foles de losango na dobradica; 2 pontos de cola)',
                   {'C': C, 'L': L, 'A': A}, t, 'Cartao triplex/duplex 350 g (fibra PARALELA a dobradica da tampa); face interna da tampa pede impressao no verso (4x1) ou adesivo', {'abertura': th, 'abertura_opcoes': '105 (padrao) | 100 a 110 graus'},
                   ['Vincar todas as linhas azuis. QUEBRAR a diagonal de cada fole para os DOIS lados (dobrar e desdobrar 2 vezes) e pre-dobrar as abas de cola dos foles.',
                    'Levantar a Frente e o Verso; dobrar as 4 orelhas para dentro.',
                    'Levantar cada lateral e ROLAR a lateral interna por cima das orelhas, encaixando as linguetas nas fendas do fundo.',
                    'Abrir a tampa ate ~%g graus e abrir cada fole PLANO (losango entre a borda da tampa e o topo da lateral).' % th,
                    'Passar cola na aba de cola de cada fole (area verde) e colar na face de dentro da lateral interna, com a dobra da aba RENTE ao topo da lateral (2 pontos de cola). Esperar secar com a tampa aberta.',
                    'Colocar o produto. Fechar: empurrar o meio de cada fole para dentro (ele dobra pela diagonal e fica deitado na lateral); abas laterais da tampa por dentro das laterais; lingueta da tampa por tras da frente.',
                    'USO: ao abrir, os foles esticam e a tampa para sozinha a ~%g graus, de pe atras da caixa: a face interna da tampa vira painel (De/Para, mensagem, cardapio, QR do Pix).' % th])
    pc = Piece('caixa', 'Caixa', 'Box')
    # (banca vinco) o fole deixa 3 camadas na lateral (aba de cola + F2 + F1) contra 1 da aba da tampa: +2t por lado na largura
    i = caixa_parede_dupla(pc, C + 4 * t, L, A, t, rolar=('E', 'D'), tampa=True, folga=0.5)
    Bx, By, H, Hi, Y0, Ty, wE, wS, Fd = i['Bx'], i['By'], i['H'], i['Hi'], i['Y0'], i['Ty'], i['wE'], i['wS'], i['Fd']
    c = 1.5
    # faixa da lingueta (frente simples em cartao: wL = t + 0,5 < chanfro 1,5) -> chanfro menor (poligono valido)
    wL = i['wL']; cL = R(min(c, wL - 0.3))
    xa = R(3 * t + 0.5 + 0.5); xb2 = R(Bx - 3 * t - 0.5 - 0.5)
    pc.panels['TSF'].pts = _strip(xa, xb2, R(Y0 + Ty), 1, wL, cL)
    pc.panels['TSF'].axis = [(R(xa + cL), R(Y0 + Ty)), (R(xb2 - cL), R(Y0 + Ty))]
    for n_ in pc.no_art:
        if n_['motivo'].startswith('faixa escondida') and n_['poly'] and min(p_[1] for p_ in n_['poly']) >= R(Y0 + Ty) - 0.01: n_['poly'] = pc.panels['TSF'].pts
    a = R(min(0.55 * A, 0.4 * L, 60.0))                  # lado do fole (HQ = HP)
    fa = R(Y0)                                            # (banca vinco) H EXATAMENTE na linha da dobradica da tampa (vertice de 4 vincos dobra rigido)
    fa2 = R(fa + a + 3.0)                                 # abas laterais da tampa comecam 3 mm depois do fole
    wG = R(wE + 2 * t)                                    # faixa do fole: T1 fica por fora de aba de cola + T2 (2 camadas) na lateral interna
    g = R(min(12.0, a / 3.0))                             # (banca corte) aba de cola do fole: faixa util de cola >= 6 mm
    yT = R(Y0 + Ty)
    # refaz as abas laterais da tampa a partir de fa2
    fb = R(Y0 + By - i['wL'] - 0.5)
    for k in ('TSE', 'TSD', 'TAE', 'TAD'):
        del pc.panels[k]
    pc.no_art = [n for n in pc.no_art if not (n['motivo'].startswith('aba escondida (desce') or (n['motivo'].startswith('faixa escondida') and n['poly'] and abs(min(p[0] for p in n['poly']) - 0) > 0 and (max(p[0] for p in n['poly']) <= 0.01 or min(p[0] for p in n['poly']) >= Bx - 0.01)))]
    cf = R(min(0.6 * Fd, 15.0, (fb - fa2) * 0.3))
    pe = pc.box['planos_extra']
    for lado, xe, sg in (('E', 0.0, -1), ('D', Bx, 1)):
        st_ = _swap(_strip(fa2, fb, xe, sg, wS, c))
        pc.add('TS' + lado, 'Faixa da aba lateral', 'Side flap hinge strip', 'reforco', st_, 'T', [(xe, fa2 + c), (xe, fb - c)], 180)
        pc.no_art.append({'poly': st_, 'motivo': 'faixa escondida por baixo da tampa', 'tipo': 'escondido_aceita_sangria'})
        x2 = R(xe + sg * wS)
        loc = fillet([(0, 0), (Fd, cf), (Fd, (fb - fa2) - cf), (0, fb - fa2)], {1: 3.0, 2: 3.0})
        pts = [(R(x2 + sg * u), R(fa2 + v)) for u, v in loc]
        pc.add('TA' + lado, 'Aba lateral da tampa', 'Lid side flap', 'dust', pts, 'TS' + lado, [(x2, fa2), (x2, fb)], -90)
        pc.no_art.append({'poly': pts, 'motivo': 'aba escondida (desce por dentro da lateral)', 'tipo': 'escondido_aceita_sangria'})
        # ---- FOLE: faixa 180 graus (sobre o topo da lateral) + T1 (desce) + T2 (diagonal, 180) + aba de cola (180)
        # faixa do fole: comeca NA dobradica; alivio 1,5 x 45 no canto com a tampa; chanfro c na ponta Q
        cv_ = 1.5
        sf = [(xe, R(fa + cv_)), (xe, R(fa + a - c)), (R(xe + sg * wG), R(fa + a)), (R(xe + sg * wG), fa), (R(xe + sg * cv_), fa)]
        pc.add('FS' + lado, 'Faixa do fole', 'Gusset hinge strip', 'reforco', sf, 'T', [(xe, R(fa + cv_)), (xe, R(fa + a - c))], 180)
        pc.no_art.append({'poly': sf, 'motivo': 'faixa escondida por baixo da tampa', 'tipo': 'escondido_aceita_sangria'})
        xh = R(xe + sg * wG)
        Hh = (xh, fa); Q = (xh, R(fa + a))
        Rr = (xh + sg * a * math.tan(h), fa + a)
        P = (xh + sg * a * math.sin(2 * h), fa + a * math.cos(2 * h))
        def _pt(A_, B_, dist):   # ponto a 'dist' de A_ na direcao de B_
            L_ = math.hypot(B_[0] - A_[0], B_[1] - A_[1]); return (A_[0] + (B_[0] - A_[0]) * dist / L_, A_[1] + (B_[1] - A_[1]) * dist / L_)
        # (banca corte) ponta R sem canto vivo: chanfro de 2 mm (vinco HR termina 2 mm antes do corte); furo de alivio O3 em H
        Rq = _pt(Rr, Q, 2.0); Rh = _pt(Rr, Hh, 2.0); Rp = _pt(Rr, P, 2.0)
        rH = 1.5
        from shapely.geometry import Point as _Pt
        hole = _Pt(Hh).buffer(rH, 32)
        def _cut(pts):
            q = _P(pts).difference(hole)
            if q.geom_type != 'Polygon': q = max(q.geoms, key=lambda z: z.area)
            return [(R(x), R(y)) for x, y in q.simplify(0.01).exterior.coords[:-1]]
        Rr = (R(Rr[0]), R(Rr[1])); P = (R(P[0]), R(P[1]))
        F1 = _cut([Hh, Q, Rq, Rh]); F2 = _cut([Hh, Rh, Rp, P])
        hq = _pt(Hh, Q, rH); hr = _pt(Hh, Rh, rH); hp = _pt(Hh, P, rH)
        hq = (R(hq[0]), R(hq[1])); hr = (R(hr[0]), R(hr[1])); hp = (R(hp[0]), R(hp[1]))
        pc.panels['FS' + lado].pts = _cut(sf)
        pc.add('F1' + lado, 'Fole (lado da tampa)', 'Gusset (lid half)', 'dust', F1, 'FS' + lado, [hq, Q], -90)
        pc.add('F2' + lado, 'Fole (lado da caixa)', 'Gusset (box half)', 'dust', F2, 'F1' + lado, [hr, (R(Rh[0]), R(Rh[1]))], 180)
        d = ((P[0] - Hh[0]) / a, (P[1] - Hh[1]) / a)
        n = (d[1], -d[0])
        if n[0] * (Rr[0] - Hh[0]) + n[1] * (Rr[1] - Hh[1]) > 0: n = (-n[0], -n[1])
        e = R(g)
        G = _cut([Hh, P, (R(P[0] + n[0] * g - d[0] * e), R(P[1] + n[1] * g - d[1] * e)), (R(Hh[0] + n[0] * g + d[0] * e), R(Hh[1] + n[1] * g + d[1] * e))])
        pc.add('FG' + lado, 'Aba de cola do fole', 'Gusset glue tab', 'glue', G, 'F2' + lado, [hp, P], 180)
        from shapely.geometry import LineString
        gp = _P(G).buffer(-1.0, join_style=2).difference(LineString([Hh, P]).buffer(1.0))   # (banca corte) recuo 1 mm
        if gp.geom_type != 'Polygon': gp = max(gp.geoms, key=lambda z: z.area)
        pc.glue.append({'panel': 'FG' + lado, 'target': 'P' + lado + 'I', 'poly': [(R(x), R(y)) for x, y in gp.exterior.coords[:-1]], 'lado': 'frente'})
        for k in ('F1', 'F2', 'FG'):
            pc.no_art.append({'poly': pc.panels[k + lado].pts, 'motivo': 'fole (aparece com a tampa aberta): so cor, sem logo/texto' if k != 'FG' else 'aba de cola do fole (sem tinta/verniz)', 'tipo': 'evitar_texto' if k != 'FG' else 'proibido'})
        # orelha do Verso deste lado: recorta o canto que cairia sob o fole/aba de cola (banca corte: canal de 4 mm com pontas redondas: abre o bolso entre a orelha e a aba de cola)
        oid = 'OV' + lado
        ob = _P(pc.panels[oid].pts).difference(_P(G).union(_P([Hh, Rr, P])).buffer(4.0, join_style=1))
        if ob.geom_type != 'Polygon': ob = max(ob.geoms, key=lambda q: q.area)
        ob = ob.simplify(0.05)
        pc.panels[oid].pts = [(R(x), R(y)) for x, y in ob.exterior.coords[:-1]]
        for n_ in pc.no_art:
            if n_['motivo'].startswith('orelha escondida') and abs(_P(n_['poly']).centroid.x - _P(pc.panels[oid].pts).centroid.x) < 30 and _P(n_['poly']).centroid.y > By: n_['poly'] = pc.panels[oid].pts
        pe['x%dg' % (0 if lado == 'E' else 1)] = (0, R(xe - sg * wG))
    # (X0004) area que RECEBE a cola na lateral interna (lado impresso da face interna): sem tinta/verniz
    import numpy as np
    pc.orient_axes(); f3 = pc.fold3d()
    for gl in pc.glue:
        Ta = f3[gl['panel']][0]; Tb = f3[gl['target']][0]
        M = np.linalg.inv(Tb) @ Ta; Mi = np.linalg.inv(M)
        tf = lambda pts, MM: [(float(v[0]), float(v[1])) for v in (MM @ np.array([[x, y, 0, 1] for x, y in pts]).T)[:2].T]
        alvo = pc.panels[gl['target']].poly
        # (banca arte) area de cola cortada no vinco do topo da lateral interna (nao invade a faixa de topo nem a parede externa)
        gq = _P(tf(gl['poly'], M)).intersection(alvo.buffer(-1.0, join_style=2))
        if gq.geom_type != 'Polygon': gq = max(gq.geoms, key=lambda z: z.area)
        gl['poly'] = [(R(x), R(y)) for x, y in tf(list(gq.exterior.coords[:-1]), Mi)]
        rq = _P(tf(pc.panels[gl['panel']].pts, M)).intersection(alvo)
        if rq.geom_type != 'Polygon': rq = max(rq.geoms, key=lambda z: z.area)
        rp = [(R(x), R(y)) for x, y in rq.exterior.coords[:-1]]
        gl['recebe'] = rp
        rb = _P(rp).buffer(1.0, join_style=2).intersection(alvo)
        pc.no_art.insert(0, {'poly': [(R(x), R(y)) for x, y in rb.exterior.coords[:-1]], 'motivo': 'recebe a cola do fole (sem tinta/verniz na face interna da lateral)', 'tipo': 'proibido'})
    # (banca vinco) H (vertice do fole) sobre o eixo da dobradica da tampa no 3D
    ax_ = pc.panels['T'].axis; At = f3['T'][0]
    p1 = (At @ np.array([ax_[0][0], ax_[0][1], 0, 1]))[:3]; p2 = (At @ np.array([ax_[1][0], ax_[1][1], 0, 1]))[:3]
    dmax = 0.0
    for lado in 'ED':
        Hf = [q for q in pc.panels['FS' + lado].pts]
        hx = R(0 - wG) if lado == 'E' else R(Bx + wG)
        Hw = (f3['FS' + lado][0] @ np.array([hx, fa, 0, 1]))[:3]
        dd = np.linalg.norm(np.cross(p2 - p1, Hw - p1)) / np.linalg.norm(p2 - p1)
        dmax = max(dmax, float(dd))
    pc.checks.append(('vertice H do fole no eixo da dobradica da tampa (3D, mm)', R(dmax), 0.0, 0.05))
    # (banca arte) com a tampa ABERTA as abas laterais e a lingueta da tampa ficam a vista: so cor (fundo continuo)
    vis = [pc.panels[k].pts for k in ('TAE', 'TAD', 'TL')]
    pc.no_art = [n_ for n_ in pc.no_art if n_['poly'] not in vis]
    pc.so_cor += ['TAE', 'TAD', 'TL']
    # arte: face interna da tampa (verso) = painel de mensagem com a tampa aberta
    for x_ in pc.art:
        if x_['panel'] == 'T': x_['principal'] = True
    pc.art.append({'panel': 'T', 'lado': 'verso', 'para_cima_plano': (0, 1),
                   'nota': 'FACE INTERNA DA TAMPA (verso do cartao) = painel de mensagem com a tampa aberta a ~%g graus: De/Para, mensagem, cardapio, QR do Pix. Pede impressao no verso (4x1) ou adesivo; texto de pe com a borda livre da tampa para cima.' % th})
    for lado in 'ED':
        pc.so_cor += ['F1' + lado, 'F2' + lado]
    pc.checks += [('fole: T1 desce 1,19a e cabe na parede (fica >= 5 mm acima do fundo)', R(a * math.tan(h)), min(R(a * math.tan(h)), Hi - 5.0), 0.01),
                  ('fole nao bate na lingueta da tampa (sobra >= 3 mm ate a faixa da frente)', fa2, min(fa2, fb - 10.0), 0.01),
                  ('aba de cola do fole cabe no topo da lateral interna (g <= Hi - 5)', g, min(g, Hi - 5.0), 0.01),
                  ('angulo de abertura = 2 x angulo da diagonal', th, 2 * math.degrees(h), 0.01)]
    pc.cotas_v = [(-H, 0, '%g' % H), (0, By, '%g' % By), (By, Y0, '%g' % (Y0 - By)), (Y0, yT, '%g' % Ty)]
    pc.cotas_h = [(-H, 0, '%g' % H), (0, Bx, '%g' % Bx), (Bx, Bx + H, '%g' % H)]
    st.pieces.append(pc)
    return st


if __name__ == '__main__':
    sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
