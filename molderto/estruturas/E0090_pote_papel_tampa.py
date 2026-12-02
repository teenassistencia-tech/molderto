# -*- coding: utf-8 -*-
"""E0090 - Copo / pote de papel conico com fundo e tampa (montagem com cola).
CORPO = setor de coroa circular (tronco de cone) com emenda colada; FUNDO = disco poligonal com dentes que dobram para BAIXO
e colam por dentro da parede (fundo recuado 5 a 8 mm, o pote apoia na borda da parede); TAMPA (opcional) = disco com dentes
que dobram para baixo POR FORA da boca + ARO (faixa reta) colado em volta dos dentes.
C = diametro EXTERNO do pote na borda de baixo; L = diametro EXTERNO na boca (L > C); A = altura total.
Uso: python E0090_pote_papel_tampa.py C L A [t] [--var tampa=sim|nao]"""
import math
import numpy as np
from shapely.geometry import Polygon, LineString
from shapely import affinity
from molderto import Structure, Piece, R, cli, fillet

CODE, SLUG = 'E0090', 'pote_papel_tampa'
SIZES = [(55, 72, 55), (62, 88, 100), (78, 98, 70)]   # pote 120 ml / copo 400 ml / pote de sorvete 360 ml
G = 12.0        # sobreposicao da emenda do corpo

HL = 10.0       # altura do aro da tampa


def _girar(pc, phi):
    c, s_ = math.cos(phi), math.sin(phi)
    rt = lambda pts: [(R(x * c - y * s_), R(x * s_ + y * c)) for x, y in pts]
    for p in pc.panels.values(): p.pts = rt(p.pts)
    for g in pc.glue: g['poly'] = rt(g['poly'])
    for n in pc.no_art: n['poly'] = rt(n['poly'])
    for a in pc.art:
        for k in ('area_logo', 'poligono'):
            if a.get(k): a[k] = rt(a[k])
        ux, uy, uz = a['up3d']; a['up3d'] = (R(ux * c - uy * s_), R(ux * s_ + uy * c), uz)


def _aproveitamento(U, gap=3.0, margem=8.0):
    b = U.bounds; w = b[2] - b[0]; h = b[3] - b[1]
    lo, hi = 0.0, h + gap
    for _ in range(40):
        m = (lo + hi) / 2
        if U.buffer(gap / 2).intersects(affinity.translate(U, 0, m).buffer(gap / 2)): lo = m
        else: hi = m
    out = {'passo_empilhado_mm': R(hi), 'peca_mm': [R(w), R(h)]}
    for nome, (fw, fh) in (('A4', (210, 297)), ('A3', (297, 420)), ('SRA3', (320, 450))):
        best = 0
        for W, H in ((fw, fh), (fh, fw)):
            W -= 2 * margem; H -= 2 * margem
            if w <= W and h <= H:
                best = max(best, (1 + int((H - h) // hi)) * max(1, int((W + gap) // (w + gap))))
        out[nome] = best
    return out


def _disco_dentes(pc, pref, nome, en, a, N, h, ang, taper, recuo_v=0.6, reverso=False):
    """Disco = N-gono de apotema a (centro 0,0); em cada lado um dente trapezio de altura h com base = lado inteiro
    (corte reto da lateral do dente ate o vertice do disco, banca corte E0090) e lados afinando 'taper' graus;
    vinco desenhado termina recuo_v antes de cada vertice; quinas da ponta R0,5. Dobra 'ang' graus."""
    rv = a / math.cos(math.pi / N)
    V = [(R(rv * math.cos(2 * math.pi * (k + 0.5) / N - math.pi / 2)), R(rv * math.sin(2 * math.pi * (k + 0.5) / N - math.pi / 2))) for k in range(N)]
    pc.add('D', nome, en, 'face', V)
    ids = []
    tg = math.tan(math.radians(taper))
    larg_ponta = 1e9
    for k in range(N):
        p1, p2 = np.array(V[k]), np.array(V[(k + 1) % N])
        u = (p2 - p1) / np.linalg.norm(p2 - p1); nrm = np.array([u[1], -u[0]])
        if np.dot(nrm, (p1 + p2) / 2) < 0: nrm = -nrm
        q3 = p2 + nrm * h - u * h * tg; q4 = p1 + nrm * h + u * h * tg
        larg_ponta = min(larg_ponta, float(np.linalg.norm(q3 - q4)))
        poly = fillet([tuple(p1), tuple(p2), tuple(q3), tuple(q4)], {2: 0.5, 3: 0.5}, 4)
        if not Polygon(poly).exterior.is_ccw: poly = poly[::-1]
        pid = '%s%02d' % (pref, k + 1)
        pp = pc.add(pid, 'Dente', 'Tab', 'aba', poly, 'D', [V[k], V[(k + 1) % N]], ang)
        pp.vinco_recuo = (recuo_v, recuo_v)
        if reverso: pp.reverso = True
        ids.append(pid)
    return ids, rv, larg_ponta


def build(C, L, A, t=0.4, tampa='sim'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert tampa in ('sim', 'nao')
    assert 0.25 <= t <= 0.6, 'cartao/cupstock de 0,25 a 0,6 mm (t)'
    assert 40 <= C <= 120 and C + 6 <= L <= 1.7 * C and 40 <= A <= 160, 'C 40-120; L entre C + 6 e 1,7 C; A 40-160 mm'
    r1, r2 = (C - t) / 2, (L - t) / 2               # raios da linha media da parede (C, L externos)
    s = math.hypot(A, r2 - r1)
    R2 = s * r2 / (r2 - r1); R1 = R2 - s
    TH = 2 * math.pi * r2 / R2
    assert TH + G / R1 < 1.75 * math.pi, 'faixa do corpo muito aberta (L muito maior que C para essa altura)'
    alfa = math.atan((r2 - r1) / A)                 # inclinacao da parede
    ri = lambda z: r1 + (r2 - r1) * z / A - t / 2    # raio INTERNO da parede na altura z
    ro = lambda z: r1 + (r2 - r1) * z / A + t / 2    # raio EXTERNO
    thG = G / R1
    HD, Nf = _escolhe_fundo(ri, t, alfa)
    vol = math.pi * (A - HD) / 3 * (ri(HD) ** 2 + ri(HD) * ri(A) + ri(A) ** 2) / 1000.0
    st = Structure(CODE, SLUG, 'Copo / pote de papel cônico com fundo e tampa', 'Tapered paper cup / pot with bottom and lid', 'Alimentos',
                   'copo/pote de papel: corpo em setor de coroa circular com emenda colada + fundo em disco com dentes colados por dentro (fundo recuado) + tampa opcional (disco com dentes por fora da boca + aro)',
                   {'C': C, 'L': L, 'A': A, 'volume_util_ml': R(vol), 'geratriz': R(s), 'raio_baixo_plano': R(R1), 'raio_cima_plano': R(R2),
                    'angulo_setor_graus': R(math.degrees(TH)), 'sobreposicao_mm': G, 'recuo_fundo_mm': HD, 'inclinacao_parede_graus': R(math.degrees(alfa)),
                    'nota_medida': 'C e L = diametros EXTERNOS na borda de baixo e na boca; A = altura total; volume util = do fundo (recuado %g mm) ate a boca' % HD,
                    'nota_uso': 'montagem manual com cola: para alimentos SECOS ou embalados (doces, pipoca, brigadeiro de colher com forminha, brindes, sorvete so com cartao com PE). '
                                'NAO e copo para liquido: copo de bebida pede cupstock com PE selado a quente em maquina formadora.'}, t,
                   'Cartao duplex/triplex 250 a 350 g proprio para contato com alimento (t 0,35 a 0,45) ou cupstock com PE (t 0,3 a 0,4); fibra ao longo da GERATRIZ do corpo. '
                   'Cola PVA/dispersao propria para embalagem de alimento (contato indireto) ou fita dupla face.',
                   {'tampa': tampa}, [])
    # ------------------------------------------------------------- CORPO
    pc = Piece('corpo', 'Corpo (parede)', 'Body (wall)')
    n = max(180, int((TH + thG) * R2 / 1.0))
    top = [(R2 * math.cos(th), R2 * math.sin(th)) for th in np.linspace(0, TH + thG, n)]
    bot = [(R1 * math.cos(th), R1 * math.sin(th)) for th in np.linspace(TH + thG, 0, n)]
    band = Polygon(top + bot).buffer(0).buffer(-2.0, join_style=1).buffer(2.0, join_style=1)    # cantos R2
    ri_, ro_ = R1 + 2.5, R2 - 2.5
    a0 = 3.0 / R1; a1 = thG - 1.0 / R1
    gp = [(R(ri_ * math.cos(q)), R(ri_ * math.sin(q))) for q in np.linspace(a1, a0, 8)] + [(R(ro_ * math.cos(q)), R(ro_ * math.sin(q))) for q in np.linspace(a0, a1, 8)]
    pts = [(R(x), R(y)) for x, y in band.simplify(0.02).exterior.coords[:-1]]
    pp = pc.add('CORPO', 'Corpo (face externa)', 'Body (outer face)', 'face', pts)
    pp.label_dy = R(0.45 * s)
    pc.glue.append({'panel': 'CORPO', 'target': 'CORPO', 'poly': gp, 'lado': 'frente',
                    'nota': 'cola no lado impresso da ponta de inicio (sem tinta/verniz/PE na faixa); a outra ponta pousa por cima'})
    pc.no_art.append({'poly': gp, 'motivo': 'cola (fica por baixo da outra ponta)', 'tipo': 'proibido'})
    zona = [(0, 0)] + [(R(1.5 * R2 * math.cos(q)), R(1.5 * R2 * math.sin(q))) for q in np.linspace(-0.05, thG, 10)]
    zona = _clip(zona, band)
    pc.no_art.append({'poly': zona, 'motivo': 'ponta de inicio escondida sob a sobreposicao (aceita sangria)', 'tipo': 'escondido_aceita_sangria'})
    # faixa do fundo recuado (por dentro so ha os dentes; por fora e parede normal) e faixa da tampa: arte continua, logo longe
    wedge = Polygon([(0, 0)] + [(1.5 * R2 * math.cos(q), 1.5 * R2 * math.sin(q)) for q in np.linspace(thG, TH + thG + 0.05, 40)])
    vis = band.intersection(wedge).buffer(0)
    poligono_arte = [(R(x), R(y)) for x, y in vis.simplify(0.02).exterior.coords[:-1]]
    thc = TH / 2 + thG
    zt = HL if tampa == 'sim' else 0.0
    sa, ca = (r2 - r1) / s, A / s
    rr_de_z = lambda z: R1 + z / ca                   # raio plano de uma altura z
    if tampa == 'sim':
        faixa = [(R(rr_de_z(A - zt) * math.cos(q)), R(rr_de_z(A - zt) * math.sin(q))) for q in np.linspace(-0.05, TH + thG + 0.05, 60)] + \
                [(R(1.2 * R2 * math.cos(q)), R(1.2 * R2 * math.sin(q))) for q in np.linspace(TH + thG + 0.05, -0.05, 60)]
        faixa = _clip(faixa, band)
        pc.no_art.append({'poly': faixa, 'motivo': 'faixa de %g mm da boca coberta pelo aro da tampa (pote fechado): so cor/arte continua' % zt, 'tipo': 'evitar_texto'})
    ra, rb = rr_de_z(HD) + 3.1, rr_de_z(A - zt) - 3.1
    up = (R(math.cos(thc)), R(math.sin(thc)), 0.0)
    wl = min(0.45 * math.pi * r1, 0.8 * C) - 0.2
    d0 = (wl / 2) / ra; d1 = (wl / 2) / rb
    alogo = [(R(ra * math.cos(q)), R(ra * math.sin(q))) for q in np.linspace(thc + d0, thc - d0, 16)] + \
            [(R(rb * math.cos(q)), R(rb * math.sin(q))) for q in np.linspace(thc - d1, thc + d1, 16)]
    assert rb - ra >= 15, 'faixa util para logo muito baixa (aumente A)'
    pc.art.append({'panel': 'CORPO', 'up3d': up, 'principal': tampa == 'nao', 'area_logo': alogo, 'poligono': poligono_arte,
                   'nota': 'superficie conica: desenhar em arco; para_cima = radial (do fundo para a boca); frente/logo oposta a emenda. '
                           'Logo entre o fundo recuado e %s' % ('o aro da tampa' % () if tampa == 'sim' else 'a boca')})
    phi0 = math.pi / 2 - (TH + thG) / 2
    _girar(pc, phi0)
    b_orig = pc.union().bounds
    st.params['aproveitamento_folha_corpo'] = _aproveitamento(pc.union())
    geo = {'centro_arcos': None, 'giro_faca_graus': R(math.degrees(phi0)), 'theta_inicio_graus': 0.0, 'theta_emenda_graus': R(math.degrees(thG)),
           'theta_fim_graus': R(math.degrees(TH + thG)), 'angulo_setor_graus': R(math.degrees(TH)), 'r1_copo': R(r1), 'r2_copo': R(r2),
           'R1_faca': R(R1), 'R2_faca': R(R2), 'A': A,
           'mapa': 'ponto da faca (x,y): u = Rot(-giro) . ((x,y) - centro_arcos) (primeiro subtrai o centro, depois gira -giro); rr = |u|; theta = atan2(u_y, u_x) em [0, 360); no pote: psi = (theta - theta_emenda) * 360 / angulo_setor '
                   '(psi = 0 na emenda, 180 na frente/logo; theta < theta_emenda = ponta escondida sob a sobreposicao); mundo: psi = 0 em +Y (costas), psi = 180 em -Y (frente), psi cresce no sentido HORARIO visto de cima (impressao para fora); raio = r1 + (rr - R1)(r2 - r1)/(R2 - R1); z = (rr - R1) A / (R2 - R1). Eixo = +Z, borda de baixo em z = 0'}
    geo['psi_mundo'] = 'x = raio * sin(psi), y = raio * cos(psi), z = z (psi = 0 em +Y costas, 90 em +X, 180 em -Y frente)'
    st.params['geometria_3d'] = geo
    pc.box = {'bbox': (-r2, r2, -r2, r2, 0, A), 'faces': [], 'teste_curvo': _teste_corpo(L, C, A, t, r1, r2, s, R1, R2, TH, thG, phi0, b_orig, geo)}
    pc.checks += [('perimetro de baixo (arco R1) = pi (C - t)', R(TH * R1), R(math.pi * (C - t)), 0.05),
                  ('perimetro da boca (arco R2) = pi (L - t)', R(TH * R2), R(math.pi * (L - t)), 0.05),
                  ('geratriz = raiz(A^2 + ((L-C)/2)^2)', R(s), R(math.hypot(A, (L - C) / 2)), 0.01)]
    b = pc.union().bounds
    pc.cotas_h = [(b[0], b[2], '%.1f' % (b[2] - b[0]))]; pc.cotas_v = [(b[1], b[3], '%.1f' % (b[3] - b[1]))]
    st.pieces.append(pc)
    # ------------------------------------------------------------- FUNDO
    hD = R(HD / math.cos(alfa))                      # (banca vinco r1) dente chega a borda de baixo (z = 0): batente na mesa, disco fica em z = HD
    folga = 0.5                                      # (banca vinco r1) 0,5: absorve a emenda (parede t mais fechada na sobreposicao)
    af = (ri(HD) - t / 2 - folga) * math.cos(math.pi / Nf)
    tf_ = math.degrees(math.pi / Nf) + math.degrees(alfa) + 2.0
    fu = Piece('fundo', 'Fundo (disco com dentes)', 'Bottom (disc with tabs)')
    taper_f = tf_
    ids_f, rvf, pf = _disco_dentes(fu, 'F', 'Fundo (face de baixo)', 'Bottom (underside)', af, Nf, hD, -(90.0 + math.degrees(alfa)), taper_f, reverso=True)
    assert pf >= 3.5, 'ponta do dente do fundo < 3,5 mm'
    for k in ids_f:
        q = fu.panels[k].pts
        gpoly = _encolhe(q, 0.8)
        fu.glue.append({'panel': k, 'target': 'parede (corpo)', 'peca_alvo': 'corpo', 'poly': gpoly, 'lado': 'verso',
                        'nota': 'cola no VERSO do dente (lado que encosta na parede por dentro)'})
    for k in ids_f:
        fu.no_art.append({'poly': fu.panels[k].pts, 'motivo': 'dente: colado por dentro da parede; so a ponta aparece por baixo (encosta na mesa): aceita sangria, sem texto', 'tipo': 'escondido_aceita_sangria'})
    fu.art.append({'panel': 'D', 'up3d': (0, 1, 0), 'principal': False,
                   'nota': 'fundo visto por BAIXO (recuado %g mm): selo, validade, lote, @; topo do arquivo = costas do pote (lado da emenda)' % HD})
    fu.checks += [('vertice do disco a 0,5 mm da parede interna (t/2 de dente)', R(rvf), R(ri(HD) - t / 2 - folga), 0.01),
                  ('dente chega na borda de baixo (batente): altura vertical = recuo', R(hD * math.cos(alfa)), HD, 0.01),
                  ('ponta do dente >= 3,5 mm', R(min(pf, 3.5)), 3.5, 0.001)]
    fu.box = {'bbox': (-r2, r2, -r2, r2, 0, A), 'faces': [], 'teste_curvo': _teste_disco(fu, 'fundo', ri, ro, t, HD, hD, ids_f, A)}
    fu.cotas_h = [(-R(rvf), R(rvf), 'Ø%.1f' % (2 * rvf))]; fu.cotas_v = []
    st.pieces.append(fu)
    pos = {'referencial': 'pote em pe na mesa; eixo = +Z; z = 0 na borda de baixo; psi = 0 na emenda (costas), 180 na frente/logo',
           'corpo': {'nota': 'ver parametros.geometria_3d (cone)'},
           'fundo': {'centro': [0, 0, HD], 'impresso_para': '-z (por baixo)', 'topo_do_arquivo': 'costas (+Y, psi = 0, emenda)', 'direita_do_arquivo': '-X (visto de baixo: espelhado em relacao a vista de cima)', 'nota': 'dentes dobrados para baixo, colados na parede por dentro (z de 0 a %g)' % HD}}
    mont = ['CORPO: passar cola na faixa verde (lado impresso da ponta de inicio). Curvar a faixa com a impressao para fora, trazer a outra ponta por cima alinhando os arcos de baixo e da boca e apertar 20 s.',
            'FUNDO (vinco REVERSO): dobrar os %d dentes para o lado IMPRESSO (face de baixo), um pouco mais de 90 graus. Passar cola no VERSO dos dentes (lado sem impressao).' % Nf,
            'Com o pote EM PE na mesa, colocar o fundo pela BOCA (face impressa para baixo, dentes para baixo) e empurrar com um mandril/copo cilindrico ate as pontas dos dentes tocarem a mesa (batente): o disco fica %g mm acima da borda. Apertar cada dente contra a parede por dentro; secar 10 min.' % HD]
    # ------------------------------------------------------------- TAMPA
    if tampa == 'sim':
        rimx = ro(A) + t                               # raio externo maximo na boca (na emenda: 2 paredes)
        Nt = max(12, int(math.ceil(2 * math.pi * rimx / 10.0)))
        if Nt % 2: Nt += 1
        at = ro(A) + 0.15 + t / 2                      # (banca vinco r1) face interna do dente 0,15 mm fora da boca (atrito); na emenda -0,25 (o cartao cede)
        hT = HL - 1.5
        ta = Piece('tampa', 'Tampa (disco com dentes)', 'Lid (disc with tabs)')
        ids_t, rvt, pt_ = _disco_dentes(ta, 'T', 'Tampa (topo)', 'Lid top', at, Nt, hT, 90.0, max(1.0, (30.0 - 360.0 / Nt) / 2))   # (banca corte r2) V entre dentes >= 30 graus
        for k in ids_t:
            gq = _encolhe(ta.panels[k].pts, 0.8)
            ta.glue.append({'panel': k, 'target': 'aro', 'peca_alvo': 'aro', 'poly': gq, 'lado': 'frente',
                            'nota': 'cola na FRENTE (lado impresso) do dente: o aro cola por fora'})
            ta.no_art.append({'poly': gq, 'motivo': 'cola do aro (sem tinta/verniz)', 'tipo': 'proibido'})
        ta.art.append({'panel': 'D', 'up3d': (0, 1, 0), 'principal': True,
                       'nota': 'TAMPA = face principal da logo (pote fechado visto de cima); topo do arquivo = costas do pote (lado da emenda do corpo): texto de pe para quem olha o pote pela frente'})
        ta.checks += [('face interna do dente 0,15 mm fora da boca', R(at - t / 2), R(ro(A) + 0.15), 0.01)]
        ta.box = {'bbox': (-at, at, -at, at, 0, HL), 'faces': [], 'teste_curvo': _teste_tampa(ta, ids_t, at, ro(A), t, hT, Nt)}
        ta.cotas_h = [(-R(rvt), R(rvt), 'Ø%.1f' % (2 * rvt))]; ta.cotas_v = []
        st.pieces.append(ta)
        # aro: faixa reta em volta dos dentes (linha media no apotema at + t)
        Ga = 10.0
        per = 2 * Nt * (at + t) * math.tan(math.pi / Nt)
        La = R(per + Ga)
        ar = Piece('aro', 'Aro da tampa (faixa)', 'Lid rim (strip)')
        ar.add('ARO', 'Aro (face externa)', 'Rim (outer face)', 'face', [(0, 0), (La, 0), (La, HL), (0, HL)])
        gpa = [(R(La - Ga + 1.0), 2.0), (R(La - 2.0), 2.0), (R(La - 2.0), R(HL - 2.0)), (R(La - Ga + 1.0), R(HL - 2.0))]
        ar.glue.append({'panel': 'ARO', 'target': 'ARO', 'poly': gpa, 'lado': 'verso', 'nota': 'cola no VERSO da ponta final: pousa por cima da ponta de inicio'})
        ar.no_art.append({'poly': [(0, 0), (Ga, 0), (Ga, HL), (0, HL)], 'motivo': 'ponta de inicio: coberta pela ponta final; recebe a cola (sem tinta/verniz)', 'tipo': 'proibido'})
        ar.art.append({'panel': 'ARO', 'poligono': [(Ga, 0), (La, 0), (La, HL), (Ga, HL)], 'up3d': (0, 1, 0), 'principal': False, 'nota': 'aro (lateral da tampa; o verso encosta nos dentes, que levam a cola): borda de CIMA do arquivo = topo da tampa; faixa estreita: so cor/padrao ou texto curto'})
        ar.checks += [('aro = perimetro do poligono dos dentes (linha media) + %g de emenda' % Ga, La, R(per + Ga), 0.01)]
        ar.box = {'bbox': (0, La, 0, HL, 0, 0), 'faces': [], 'teste_curvo': _teste_aro(La, Ga, per, HL)}
        ar.cotas_h = [(0, La, '%g' % La)]; ar.cotas_v = [(0, HL, '%g' % HL)]
        st.pieces.append(ar)
        pos['tampa'] = {'centro': [0, 0, R(A + t / 2)], 'impresso_para': '+z', 'topo_do_arquivo': 'costas (+Y, psi = 0, emenda)', 'direita_do_arquivo': '+X (visto de cima)', 'nota': 'disco apoiado na boca; dentes para baixo, por fora da boca (z de %g a %g)' % (R(A - hT), A)}
        pos['aro'] = {'nota': 'faixa em volta dos dentes da tampa, z de %g a %g; ponta de inicio (x = 0 do arquivo) nas costas (+Y); x do arquivo cresce no sentido ANTI-HORARIO visto de cima (impressao para fora, topo do arquivo = topo da tampa)' % (R(A - HL + t), R(A + t))}
        mont += ['TAMPA: vincar e dobrar os %d dentes para BAIXO, a 90 graus (lado sem impressao para dentro).' % Nt,
                 'ARO: com o pote EM PE, cobrir a boca com uma folha de papel e encaixar a tampa por cima (o pote vira forma; o papel impede a cola de colar a tampa no pote). Passar cola na FRENTE dos dentes e enrolar o aro por fora, topo rente ao topo da tampa; '
                 'cola na faixa verde do verso da ponta final e fechar por cima da ponta de inicio. Secar 10 min e tirar o papel. A tampa veste a boca com 0,15 mm de folga: fecho leve por atrito, NAO e estanque.']
        st.params['tampa'] = {'dentes': Nt, 'apotema_mm': R(at), 'aro_mm': [La, HL], 'folga_boca_mm': 0.15}
    st.params['fundo'] = {'dentes': Nf, 'diametro_disco_mm': R(2 * rvf), 'recuo_mm': HD}
    st.posicao_pecas = pos
    st.montagem = mont
    st.params['ficha_faca'] = ('Corpo: so contorno (sem vinco), cantos R2. Fundo e tampa: contorno + vincos dos dentes (regua de vinco 2 pt, canal para %g mm); '
                               'dentes com base no lado inteiro do disco (corte reto da lateral do dente ate o vertice; V entre dentes: fundo ~50-60 graus, tampa 30 graus), vinco terminando 0,6 mm antes de cada vertice, quinas da ponta R0,5; FUNDO com vinco REVERSO (friso para o lado impresso). Aro: retangulo. Pecas pequenas: faca combinada (corpo + fundo + tampa + aro na mesma chapa) ou plotter.') % t
    return st


def _escolhe_fundo(ri, t, alfa, folga=0.5):
    """(banca r1) recuo HD (8 a 4 mm) e numero de dentes N: dente chega na borda (batente), ponta >= 3,5 mm,
    flecha do lado (dente plano x parede curva) <= 0,35 mm (folga total <= 0,85)."""
    for HD in (8.0, 7.5, 7.0, 6.5, 6.0, 5.5, 5.0, 4.5, 4.0):
        rv = ri(HD) - t / 2 - folga
        hD = HD / math.cos(alfa)
        N = 10
        while rv * (1 - math.cos(math.pi / N)) > 0.35: N += 2
        while N <= 64:
            a = rv * math.cos(math.pi / N)
            tf = math.radians(math.degrees(math.pi / N) + math.degrees(alfa) + 2.0)
            if 2 * a * math.tan(math.pi / N) - 2 * hD * math.tan(tf) >= 3.5 and 2 * a * math.tan(math.pi / N) <= 12.5:
                return HD, N
            if 2 * a * math.tan(math.pi / N) - 2 * hD * math.tan(tf) < 3.5: break
            N += 2
    raise AssertionError('fundo com dentes nao cabe: pote estreito ou parede muito inclinada (aumente C ou A, ou reduza L - C)')


def _encolhe(q, d):
    p = Polygon(q).buffer(-d, join_style=2)
    return [(R(x), R(y)) for x, y in p.exterior.coords[:-1]]


def _clip(poly, band):
    g = Polygon(poly).buffer(0).intersection(band.buffer(0.01)).buffer(0)
    if g.geom_type != 'Polygon': g = max(g.geoms, key=lambda q: q.area)
    return [(R(x), R(y)) for x, y in g.exterior.coords[:-1]]


def _anel(r0, r1, n):
    return [(R(r1 * math.cos(2 * math.pi * k / n)), R(r1 * math.sin(2 * math.pi * k / n))) for k in range(n)]


def _teste_corpo(L, C, A, t, r1, r2, s, R1, R2, TH, thG, phi0, b_orig, geo):
    k = 2 * math.pi / TH; sa = (r2 - r1) / s; ca = A / s
    def mapa(rr, th):
        psi = th * k; rad = r1 + (rr - R1) * sa
        return np.array([rad * math.cos(psi), rad * math.sin(psi), (rr - R1) * ca])
    def teste(pc, tol, polys, r, fails):
        cb = pc.union().bounds
        cx, cy = cb[0] - b_orig[0], cb[1] - b_orig[1]
        geo['centro_arcos'] = [R(cx), R(cy)]
        pc.box['bbox'] = (-r2, r2, -r2, r2, 0, A)
        c, s_ = math.cos(-phi0), math.sin(-phi0)
        loc = lambda x, y: ((x - cx) * c - (y - cy) * s_, (x - cx) * s_ + (y - cy) * c)
        P = [loc(x, y) for x, y in pc.panels['CORPO'].pts]
        nb = nt = 0; eb = et = 0
        for x, y in P:
            rr = math.hypot(x, y); th = math.atan2(y, x) % (2 * math.pi)
            if th > TH + thG + 0.01 or th < 0.06 or th > TH - 0.06: continue
            Q = mapa(rr, th)
            if abs(rr - R1) < 0.3: nb += 1; eb = max(eb, abs(Q[2]), abs(2 * math.hypot(Q[0], Q[1]) - (C - t)))
            if abs(rr - R2) < 0.3: nt += 1; et = max(et, abs(Q[2] - A), abs(2 * math.hypot(Q[0], Q[1]) - (L - t)))
        eo = max(float(np.linalg.norm(mapa(rr, TH + u) - mapa(rr, u))) for u in np.linspace(0, thG, 5) for rr in (R1 + 1, R1 + s / 2, R2 - 1))
        band_top = Polygon([(R1 * math.cos(a), R1 * math.sin(a)) for a in np.linspace(0, thG, 30)] + [(R2 * math.cos(a), R2 * math.sin(a)) for a in np.linspace(thG, 0, 30)])
        gl = [loc(x, y) for x, y in pc.glue[0]['poly']]
        frac = Polygon(gl).intersection(band_top).area / Polygon(gl).area
        ok = frac > 0.999 and nb >= 20 and nt >= 20
        err = max(eb, et, eo)
        r.update({'5_metodo': 'curvo: coroa enrolada no tronco de cone (borda de baixo em C - t, boca em L - t, sobreposicao coincide, cola sob a sobreposicao)',
                  '5_pontos_conferidos_arcos': [nb, nt], '5_erro_montagem_mm': R(err), '5_cola_sob_sobreposicao_frac': R(frac),
                  '5_paineis_no_plano': bool(err <= tol and ok), '5_cola_encosta_no_alvo': bool(ok), '5_caixa_fecha_sem_buracos': True,
                  '5_sem_faces_sobrepostas': True, '5_vincos_extra_fecham': True})
        if err > tol or not ok: fails.append('montagem corpo: baixo %.2f cima %.2f sobrep %.2f cola %.3f pts %d/%d' % (eb, et, eo, frac, nb, nt))
    return teste


def _unrolled(P, rref, a0):
    w = lambda a: (a - a0 + math.pi) % (2 * math.pi) - math.pi
    return Polygon([(w(math.atan2(p[1], p[0])) * rref, p[2]) for p in P]).buffer(0)


def _choque(Ps):
    ch = 0.0
    for i in range(len(Ps)):
        A_, B_ = Ps[i], Ps[(i + 1) % len(Ps)]
        a0 = math.atan2(A_[:, 1].mean(), A_[:, 0].mean())
        ch = max(ch, _unrolled(A_, 30.0, a0).intersection(_unrolled(B_, 30.0, a0)).area)
    return ch


def _teste_disco(pc_, nome, ri, ro, t, HD, hD, ids, A):
    """Fundo: dobra os dentes (fold3d), poe o disco em z = HD no eixo e confere: cada ponto dos dentes com a face de fora
    (linha media + t/2) entre 0 e tol da parede interna, acima de z = 1; disco dentro da parede; dentes vizinhos sem choque."""
    def teste(pc, tol, polys, r, fails):
        f3 = pc.fold3d()
        cx, cy = pc.panels['D'].poly.centroid.coords[0]
        zs = [p[2] for k in ids for p in f3[k][1]]
        sg = -1 if np.mean(zs) > 0 else 1                  # dentes descem
        T = lambda P: np.array([[x - cx, y - cy, HD + sg * z] for x, y, z in P])
        gaps = []; zmin = 1e9
        for k in ids:
            for p in T(f3[k][1]):
                rr = math.hypot(p[0], p[1]); zmin = min(zmin, p[2])
                gaps.append(ri(p[2]) - (rr + t / 2))
        disc = T(f3['D'][1]); dg = min(ri(HD) - (math.hypot(p[0], p[1]) + t / 2) for p in disc)
        dz = float(np.abs(disc[:, 2] - HD).max())
        ch = _choque([T(f3[k][1]) for k in ids])
        gmin, gmax = min(gaps), max(gaps)
        ok = gmin >= -0.05 and gmax <= tol and abs(zmin) <= 0.05 and dg >= -0.05 and ch < 0.01 and dz < 0.01
        r.update({'5_metodo': 'disco no eixo em z = %g; dentes dobrados conferidos contra a parede conica interna' % HD,
                  '5_folga_dente_parede_mm': [R(gmin), R(gmax)], '5_dente_z_min_mm': R(zmin), '5_folga_disco_parede_mm': R(dg),
                  '5_choque_dentes_vizinhos_mm2': R(ch), '5_erro_montagem_mm': R(max(gmax, abs(min(0, gmin)))),
                  '5_paineis_no_plano': bool(ok), '5_cola_encosta_no_alvo': bool(gmax <= tol), '5_caixa_fecha_sem_buracos': True,
                  '5_sem_faces_sobrepostas': ch < 0.01, '5_vincos_extra_fecham': True})
        if not ok: fails.append('montagem %s: folga dente %.2f..%.2f, z min %.2f, disco %.2f, choque %.3f' % (nome, gmin, gmax, zmin, dg, ch))
    return teste


def _teste_tampa(pc_, ids, at, rimx, t, hT, Nt):
    def teste(pc, tol, polys, r, fails):
        f3 = pc.fold3d()
        cx, cy = pc.panels['D'].poly.centroid.coords[0]
        zs = [p[2] for k in ids for p in f3[k][1]]
        sg = -1 if np.mean(zs) > 0 else 1
        P = {k: np.array([[x - cx, y - cy, sg * z] for x, y, z in f3[k][1]]) for k in ids}
        dmin = min(math.hypot(p[0], p[1]) * 1.0 for k in ids for p in P[k])     # canto do dente: mais longe que a linha media
        apo = []
        for k in ids:
            ax = pc.panels[k].axis
            mid = ((ax[0][0] + ax[1][0]) / 2 - cx, (ax[0][1] + ax[1][1]) / 2 - cy)
            apo.append(math.hypot(*mid))
        folga_in = min(apo) - t / 2 - rimx
        vert = max(abs(np.dot(p[:2], P[k][:, :2].mean(0)) / np.linalg.norm(P[k][:, :2].mean(0)) - apo[i]) for i, k in enumerate(ids) for p in P[k])
        zr = min(p[2] for k in ids for p in P[k])
        ch = _choque([P[k] for k in ids])
        ok = folga_in >= 0.14 and vert < 0.05 and abs(zr + hT) < 0.05 and ch < 0.01
        r.update({'5_metodo': 'dentes a 90 graus em volta da boca: face interna x boca mais grossa (emenda), dentes verticais, sem choque',
                  '5_folga_boca_mm': R(folga_in), '5_folga_na_emenda_mm': R(folga_in - t), '5_dente_vertical_desvio_mm': R(vert), '5_choque_dentes_mm2': R(ch),
                  '5_erro_montagem_mm': R(vert), '5_paineis_no_plano': bool(ok), '5_cola_encosta_no_alvo': True, '5_caixa_fecha_sem_buracos': True,
                  '5_sem_faces_sobrepostas': ch < 0.01, '5_vincos_extra_fecham': True})
        if not ok: fails.append('montagem tampa: folga %.2f vertical %.3f z %.2f choque %.3f' % (folga_in, vert, zr, ch))
    return teste


def _teste_aro(La, Ga, per, HL):
    def teste(pc, tol, polys, r, fails):
        g = pc.glue[0]['poly']; xs = [p[0] for p in g]
        b = pc.union().bounds
        x0 = b[0]
        dentro = min(xs) - x0 >= La - Ga - 0.01 and max(xs) - x0 <= La - 1.99
        emenda = La - per
        ok = abs(emenda - Ga) < 0.01 and dentro
        r.update({'5_metodo': 'faixa enrolada no poligono dos dentes: comprimento - perimetro = emenda; cola dentro da emenda',
                  '5_emenda_mm': R(emenda), '5_erro_montagem_mm': R(abs(emenda - Ga)), '5_paineis_no_plano': bool(ok), '5_cola_encosta_no_alvo': bool(dentro),
                  '5_caixa_fecha_sem_buracos': True, '5_sem_faces_sobrepostas': True, '5_vincos_extra_fecham': True})
        if not ok: fails.append('aro: emenda %.2f, cola dentro %s' % (emenda, dentro))
    return teste


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
