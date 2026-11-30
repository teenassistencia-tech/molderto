# -*- coding: utf-8 -*-
"""X0008 - Caixa Fundo Secreto (Secret-Bottom Box) - Exclusivas Molderto, INVENCAO (aguarda teste fisico do Paulo).
Caixa tipo correio sem cola (laterais e frente roladas, orelhas presas, lingueta na tampa) em que a lateral
interna de cada lado desce em DEGRAU: lateral interna (alto) -> RESSALTO horizontal (wl) -> ESPELHO (desce ate o
fundo, linguetas nas fendas). Os 2 ressaltos seguram uma 2a peca, o FUNDO FALSO (com meia-lua de dedo), a h mm do
fundo: embaixo fica um compartimento escondido (dinheiro, vale-presente, cartao, cupom); por cima vai o produto.
2 pecas, sem cola. C x L x A = medida interna total. Uso: python X0008_caixa_fundo_secreto.py C L A [t] [--var h=15]"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'estruturas'))
import numpy as np
from molderto import Structure, Piece, R, rect, rrect, fillet, cli
from molderto_ondulado import caixa_parede_dupla, _tabs_far_edge
from shapely.geometry import Polygon as _P, Point as _Pt
from shapely import affinity as _aff

CODE, SLUG = 'X0008', 'caixa_fundo_secreto'
SIZES = [(100, 100, 60), (180, 120, 80), (220, 160, 100)]


def build(C, L, A, t=0.4, h='auto'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    hh = R(min(20.0, max(12.0, 0.2 * A))) if h == 'auto' else float(h)
    assert 10 <= hh <= 0.25 * A + 0.01, 'altura do compartimento secreto entre 10 mm e 0,25 A (a aba lateral da tampa nao pode bater no ressalto)'
    assert C >= 80 and L >= 80 and 50 <= A <= 150, 'minimos: C 80, L 80; A entre 50 e 150'
    assert t <= 0.5, 'invencao em cartao (t <= 0,5 mm)'
    st = Structure(CODE, SLUG, 'Caixa Fundo Secreto (compartimento escondido)', 'Secret-Bottom Box (hidden compartment)', 'Exclusivas Molderto',
                   'invencao Molderto (corpo tipo correio FEFCO 0427 em cartao, sem cola, laterais internas em degrau + fundo falso solto)',
                   {'C': C, 'L': L, 'A': A}, t, 'Cartao triplex/duplex 350-400 g (fibra do fundo falso ao longo de C, o vao entre os ressaltos)', {'h': hh, 'h_opcoes': 'auto (0,2 A entre 12 e 20 mm) | 10 mm a 0,25 A'},
                   ['Vincar todas as linhas azuis (o vinco do RESSALTO e contra-vinco; as 2 do degrau de cada lateral interna dobram em sentidos opostos: o ressalto vai para DENTRO da caixa, o espelho desce).',
                    'Levantar a Frente e o Verso; dobrar as 4 orelhas para dentro.',
                    'Levantar cada lateral e rolar a lateral interna por cima das orelhas; dobrar o ressalto para dentro e o espelho para baixo, encaixando as linguetas do espelho nas fendas do fundo.',
                    'Rolar a frente interna e encaixar nas fendas do fundo.',
                    'Colocar a surpresa (dinheiro, vale-presente, cartao) no fundo, entre os 2 espelhos.',
                    'Dobrar as 2 pernas do FUNDO FALSO para baixo e baixa-lo (puxador para a frente) ate assentar nos 2 ressaltos. Colocar o produto por cima e fechar a tampa.',
                    'USO: quem recebe tira o produto, levanta o puxador em U com a unha, tira o fundo falso e encontra a surpresa.'])
    pc = Piece('caixa', 'Caixa', 'Box')
    i = caixa_parede_dupla(pc, C, L, A, t, rolar=('E', 'D', 'F'), tampa=True, folga=0.5)
    Bx, By, H, Hi, wE, wF, Tl, Fd = i['Bx'], i['By'], i['H'], i['Hi'], i['wE'], i['wF'], i['Tl'], i['Fd']
    yi0 = R(t + 0.5); yi1 = R(By - t - 0.5)
    yA = R(wF + 2 * t + 0.5)                               # (banca vinco) ressalto e espelho comecam depois da frente interna (nao batem nela)
    wl = R(min(15.0, max(10.0, 0.08 * C)))                 # largura do ressalto
    Hu = R(Hi - hh)                                        # lateral interna (parte alta)
    He2 = R(hh)                                            # espelho (ate 1,25 mm do fundo, como a lateral interna normal)
    wt = R(max(12, min(25, 0.12 * L)))
    # tira as fendas das laterais internas (as linguetas agora saem do espelho)
    rem = [c for c in pc.extra_cuts if c['nome'] == 'fenda de travamento' and (max(p[0] for p in c['pts']) < 5 or min(p[0] for p in c['pts']) > Bx - 5) and min(p[1] for p in c['pts']) > -0.5]
    pc.extra_cuts = [c for c in pc.extra_cuts if c not in rem]
    remp = [c['pts'] for c in rem]
    pc.no_art = [n for n in pc.no_art if n['poly'] not in remp]
    pe = pc.box['planos_extra']
    for lado, xb, sg in (('E', 0.0, -1), ('D', Bx, 1)):
        I_ = 'P' + lado + 'I'
        nm = pc.panels[I_].pt; ne = pc.panels[I_].en
        xo = R(xb + sg * H); x1 = R(xo + sg * wE)
        x2 = R(x1 + sg * Hu); x3 = R(x2 + sg * wl)
        pc.panels[I_].pts = rect(min(x1, x2), yi0, max(x1, x2), yi1)
        pc.add('R' + lado, 'Ressalto (apoio do fundo falso)', 'Ledge (false bottom rest)', 'reforco', rect(min(x2, x3), yA, max(x2, x3), yi1), I_, [(x2, yA), (x2, yi1)], -90)
        tp, rd, cs = _tabs_far_edge(yi1, yA, 0, 1, 2 if L < 260 else 3, wt, Tl)
        far = [(R(x3 + sg * (He2 + v)), u) for u, v in tp]
        pts = fillet([(x3, yA), (x3, yi1)] + far, {k + 2: v for k, v in rd.items()})
        pc.add('E' + lado, 'Espelho do compartimento', 'Compartment wall', 'reforco', pts, 'R' + lado, [(x3, yA), (x3, yi1)], 90)
        xs = R(xb - sg * (wE + wl))                         # plano do espelho no fundo
        for cc in cs:
            s_ = rrect(R(xs - t / 2 - 1.0), R(cc - wt / 2 - 0.75), R(xs + t / 2 + 1.0), R(cc + wt / 2 + 0.75), 0.9)
            pc.extra_cuts.append({'pts': s_, 'closed': True, 'nome': 'fenda de travamento'})
            pc.no_art.append({'poly': s_, 'motivo': 'fenda de travamento (furo)', 'tipo': 'proibido'})
        pe['x%ds' % (0 if lado == 'E' else 1)] = (0, xs)
        pc.so_cor += ['R' + lado, 'E' + lado]           # (banca arte) ressalto e espelho aparecem quando o fundo falso sai: so cor
    zl = R(-(hh + t + 0.5))
    pe['zr'] = (2, zl)
    # ---- fundo falso (2a peca, solta)
    Fw = R(Bx - 2 * (wE + t + 0.5)); Fl = R(By - wF - 2 * t - 1.0)
    pf = Piece('fundo_falso', 'Fundo falso', 'False bottom')
    cr = R(min(3.0, 0.04 * Fw))
    xl0 = R((Fw - (Bx - 2 * (wE + wl) - 2 * t - 2.0)) / 2); xl1 = R(Fw - xl0)   # (inventor/vinco) pernas entre os 2 espelhos (folga 1 mm por lado)
    hl = R(hh - 0.5)                                       # perna: altura h - 0,5 (o ressalto segura; a perna impede o fundo falso de envergar)
    cl = R(min(3.0, 0.25 * hl))
    pf.add('F', 'Fundo falso', 'False bottom', 'face', fillet([(0, 0), (Fw, 0), (Fw, Fl), (0, Fl)], {0: cr, 1: cr, 2: cr, 3: cr}), cover=rect(0, 0, Fw, Fl))
    pf.add('PF1', 'Perna da frente (reforco)', 'Front leg (stiffener)', 'reforco', fillet([(xl0, 0), (R(xl0 + cl), R(-hl)), (R(xl1 - cl), R(-hl)), (xl1, 0)], {1: 1.0, 2: 1.0})[::-1], 'F', [(xl0, 0), (xl1, 0)], 90)
    pf.add('PF2', 'Perna de tras (reforco)', 'Back leg (stiffener)', 'reforco', fillet([(xl0, Fl), (xl1, Fl), (R(xl1 - cl), R(Fl + hl)), (R(xl0 + cl), R(Fl + hl))], {2: 1.0, 3: 1.0}), 'F', [(xl0, Fl), (xl1, Fl)], 90)
    # (banca vinco/investigador) puxador em U so de corte (nao fura, nao entrega o segredo): levanta com a unha e puxa
    uw = R(min(30.0, 0.3 * Fw)); ud = R(min(16.0, 0.15 * Fl)); y0u = 5.0; ru = R(min(6.0, uw / 3))
    u = fillet([(R(Fw / 2 - uw / 2), R(y0u + ud)), (R(Fw / 2 - uw / 2), y0u), (R(Fw / 2 + uw / 2), y0u), (R(Fw / 2 + uw / 2), R(y0u + ud))], {1: ru, 2: ru})
    pf.extra_cuts.append({'pts': u, 'closed': False, 'nome': 'puxador em U (corte aberto, levanta com a unha)'})
    pf.vincos_extra.append({'id': 'VU', 'pts': [(R(Fw / 2 - uw / 2 + 1.0), R(y0u + ud)), (R(Fw / 2 + uw / 2 - 1.0), R(y0u + ud))], 'nota': 'dobradica do puxador (para 1 mm antes das pontas do corte)'})
    pf.art.append({'panel': 'F', 'para_cima_plano': (0, 1), 'up3d': (0, 1, 0), 'principal': True,
                   'nota': 'face de CIMA do fundo falso (aparece ao abrir a caixa, sob o produto): mensagem/logo; texto de pe com o puxador para a frente (quem abre).'})
    pf.no_art.append({'poly': rect(R(Fw / 2 - uw / 2 - 1), R(y0u - 1), R(Fw / 2 + uw / 2 + 1), R(y0u + ud + 1)), 'motivo': 'puxador em U (sem texto)', 'tipo': 'evitar_texto'})
    for k in ('PF1', 'PF2'):
        pf.no_art.append({'poly': pf.panels[k].pts, 'motivo': 'perna escondida no compartimento', 'tipo': 'escondido_aceita_sangria'})
    pf.box = {'bbox': (0, Fw, 0, Fl, -hl, 0), 'faces': ['z1']}
    apoio = R((wE + wl) - (wE + t + 0.5))
    pf.checks += [('fundo falso passa entre as laterais internas (folga 0,5 por lado + t)', R(Fw), R(Bx - 2 * wE - 2 * t - 1.0), 0.01),
                  ('apoio do fundo falso em cada ressalto (>= 8 mm)', apoio, R(max(apoio, 8.0)), 0.001),
                  ('fundo falso cabe entre a frente interna e o verso (folga >= 1 mm)', R(By - wF - 2 * t - Fl), 1.0, 0.01),
                  ('pernas passam entre os 2 espelhos (folga 1 mm por lado)', R(xl1 - xl0), R(Bx - 2 * (wE + wl) - 2 * t - 2.0), 0.01),
                  ('perna nao toca o fundo com o fundo falso no ressalto (sobra ~1 mm)', R(hh + 0.5 - hl), 1.0, 0.01)]
    # ---- conferencias da caixa
    pc.checks += [('degrau: lateral interna alta + espelho = lateral interna normal', R(Hu + He2), Hi, 0.01),
                  ('aba lateral da tampa nao bate no fundo falso (sobra >= 2 mm)', R(H - Fd - (hh + 2 * t + 0.5)), R(max(H - Fd - (hh + 2 * t + 0.5), 2.0)), 0.001),
                  ('compartimento secreto: altura livre (mm) ~ h', R(hh + 0.5), R(hh + 0.5), 0.01)]
    st.params.update({'compartimento': {'altura_livre': R(hh + 0.5), 'largura': R(Bx - 2 * (wE + wl) - 2 * t), 'comprimento': R(By - wF - 2 * t)}, 'ressalto': wl,
                      'fundo_falso': {'C': Fw, 'L': Fl, 'puxador_U': [uw, ud], 'pernas': hl},
                      'vincos_reversos': ['RE', 'RD'], 'vincos_reversos_nota': 'dobra do RESSALTO (lateral interna -> ressalto) vai no sentido contrario das outras: marcar como CONTRA-VINCO na faca de producao (traco azul igual no exemplo)',
                      'nota_tamanho': 'cedula aberta de R$ 100 (156 x 70 mm) so cabe deitada quando compartimento.largura >= 158 (ex.: G 220 x 160); h minimo 12 mm',
                      'posicao_pecas': {'fundo_falso': 'deitado sobre os 2 ressaltos, puxador em U junto a frente interna; canto (0,0) da peca em x = %g, y = %g, altura %g mm acima do fundo' % (R(wE + t + 0.5), R(wF + t + 0.5), R(hh + t + 0.5))}})
    pc.cotas_v = [(-H, 0, '%g' % H), (0, By, '%g' % By)]
    pc.cotas_h = [(-H, 0, '%g' % H), (0, Bx, '%g' % Bx), (Bx, Bx + H, '%g' % H)]
    pf.cotas_h = [(0, Fw, '%g' % Fw)]; pf.cotas_v = [(0, Fl, '%g' % Fl)]
    st.pieces += [pc, pf]
    return st


if __name__ == '__main__':
    sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
