# -*- coding: utf-8 -*-
"""E0061 - Caixa de bombom / trufa / brigadeiro gourmet com berco: tampa e fundo de cantos colados (E0007) + berco-guia furado sem cola (E0022).
3 pecas: tampa, fundo e berco. C x L x A = medida interna do FUNDO. O berco e GUIA (baixo): a forminha desce ate o fundo e o berco
so segura de lado (nao e pedestal; o doce nao sobe e a tampa nao amassa).
Uso: python E0061_caixa_bombom_berco.py C L A [t] [--var tampa=auto|total|mm] [--var furo=redondo|quadrado] [--var grade=auto|3x3...] [--var visor=nao|retangular|redondo]"""
from molderto import R, cli, rrect, circle
import E0007_tampa_e_fundo as caixa
import E0022_berco_doces as berco

CODE, SLUG = 'E0061', 'caixa_bombom_berco'
SIZES = [(80, 80, 35), (115, 115, 35), (150, 115, 35)]     # 4, 9 e 12 bombons (forminha n. 4/5)


def build(C, L, A, t=0.4, tampa='auto', furo='redondo', grade='auto', d='auto', visor='nao'):
    C, L, A, t = float(C), float(L), float(A), float(t)
    assert furo in ('redondo', 'quadrado') and visor in ('nao', 'retangular', 'redondo')
    assert C >= 75 and L >= 75 and A >= 30, 'minimos: C 75, L 75 (2x2), A 30 mm'
    Hb = R(min(12.0, A - 20.0))          # berco GUIA: abaixo da altura da forminha (18-22 mm); doce + 20 mm de vao ate a tampa
    assert Hb >= 10.0
    st = caixa.build(C, L, A, t, tampa=tampa)
    sb = berco.build(C, L, Hb, t, grade=grade, furo=furo, d=d)
    pb = sb.pieces[0]
    pb.checks.append(('berco guia: altura <= 12 mm (forminha apoia no fundo)', min(Hb, 12.0), Hb, 0.01))
    hmax = R(A - 3.0)
    pb.checks.append(('doce mais alto = A - 3 (tampa nao amassa): >= 20 mm', min(hmax, 20.0), 20.0, 0.01))
    # (banca arte r1) furos do berco no JSON do painel so-cor -> o 3D mostra os furos sem deduzir pelo corte
    pb.so_cor_info = getattr(pb, 'so_cor_info', {})
    pb.so_cor_info.setdefault('P', {})['furos'] = [e['pts'] for e in pb.extra_cuts if e.get('closed')]
    st.code, st.slug = CODE, SLUG
    st.pt, st.en = 'Caixa de bombom / trufa com berço (tampa e fundo)', 'Chocolate / truffle box with insert (lid and base)'
    st.categoria = 'Alimentos'
    st.norma = 'tampa e fundo ECMA B (cantos colados) + berco-guia furado sem cola'
    st.material = 'Cartao duplex/triplex 300 a 350 g (berco: cartao proprio para contato com alimento ou forminhas)'
    st.params['altura_berco'] = Hb
    st.params['altura_max_doce'] = hmax
    st.variacoes = {'tampa': tampa, 'furo': furo, 'grade': sb.variacoes['grade'], 'd': sb.variacoes['d'], 'visor': visor}
    passo_visor = []
    if visor != 'nao':
        # (28/11 13h17, fila do investigador) janela no TOPO da tampa; faixa da logo junto da frente (licao: visor nunca come a face da logo)
        tp = st.pieces[0]
        b = tp.panels['B'].poly.bounds
        Bx, By = b[2] - b[0], b[3] - b[1]
        # (05/12 02h17, regra 'borda do fundo x filme' da E0026; mesma conta da E0007) filme (janela + 6) >= 2 mm alem da borda do fundo deslocado ao maximo
        folga = 1.0 if C <= 200 else 1.5
        borda = 3.5 * t + folga
        m = R(max(10.0, 0.12 * min(Bx, By), 6.0 + 2.0 + borda))
        band = R(max(20.0, 0.30 * By))
        x0, x1, y0, y1 = b[0] + m, b[2] - m, b[1] + band + 3.0, b[3] - m
        assert x1 - x0 >= 30 and y1 - y0 >= 25, 'visor: tampa pequena demais (janela %.0f x %.0f; minimo 30 x 25 mm)' % (x1 - x0, y1 - y0)
        if visor == 'redondo':
            r = min(x1 - x0, y1 - y0) / 2
            pts = circle((x0 + x1) / 2, (y0 + y1) / 2, r, 72)
            jan = (R(2 * r), R(2 * r))
        else:
            pts = rrect(x0, y0, x1, y1, 4.0)
            jan = (R(x1 - x0), R(y1 - y0))
        tp.extra_cuts.append({'pts': pts, 'closed': True, 'nome': 'visor'})
        dbf = R(m - 6.0 - borda)
        tp.checks.append(('visor: filme (janela + 6) a >= 2 mm da borda do fundo deslocado ao maximo (medido %.2f mm)' % dbf, 1.0 if dbf >= 1.99 else 0.0, 1.0, 0.01))
        tp.no_art.append({'poly': pts, 'motivo': 'visor (abertura; recebe acetato colado por dentro)', 'tipo': 'proibido'})
        for a in tp.art:
            if a['panel'] == 'B':
                a['area_logo'] = [(R(b[0] + 6), R(b[1] + 3)), (R(b[2] - 6), R(b[1] + 3)), (R(b[2] - 6), R(b[1] + band)), (R(b[0] + 6), R(b[1] + band))]
                a['nota'] = 'topo da tampa: logo na faixa da frente (abaixo da janela)'
        st.params['janela_mm'] = list(jan)
        if max(C, L) >= 140:   # (banca vinco r1) janela grande: moldura de ~14 mm cede ao pegar pelo meio
            st.material = 'Cartao duplex/triplex 350 g (janela grande na tampa) (berco: cartao proprio para contato com alimento ou forminhas)'
        passo_visor = ['VISOR: antes de montar a tampa, colar acetato (PET 0,2 mm) por dentro da janela, 6 mm maior que a janela em volta (fita dupla face fina ou cola de acetato; nao pode chegar nos vincos).']
    st.montagem = passo_visor + st.montagem[:3] + [
        'BERCO: dobrar as 4 pernas para baixo e assentar no fundo (sem cola).',
        'Colocar cada bombom/trufa (na forminha n. 4) num furo: a forminha desce ate o fundo e o berco nao deixa escorregar. Forminha n. 5: usar d = 34 (furo maior) e grade com passo >= 42 mm (aberta ela encosta na vizinha).',
        'Doce mais alto que cabe: %g mm (A - 3), para a tampa nao amassar.' % hmax,
        'Vestir a tampa. Arte do berco: so cor/padrao sem direcao; tinta e verniz proprios para alimento.']
    st.pieces.append(pb)
    return st


if __name__ == '__main__':
    import sys; sys.exit(0 if cli(build, None, (CODE, SLUG), SIZES) else 1)
