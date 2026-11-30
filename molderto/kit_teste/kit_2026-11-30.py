# -*- coding: utf-8 -*-
"""Kit de teste fisico Molderto - 1 faca de cada tipo da noite + invencoes (desenhado a partir dos JSON)."""
import json, glob, re, os, sys
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4, A3, landscape
from reportlab.lib.units import mm
from reportlab.pdfbase.pdfmetrics import stringWidth

OUT = sys.argv[1]
W = '/home/claude/w'

def pick():
    best = {}
    for f in glob.glob('/home/claude/kit/ex/E*.json'):
        m = re.search(r'/(E\d{4})_.+_(\d+)x(\d+)x(\d+)(_.*)?\.json$', f)
        if not m: continue
        c = m.group(1); a, b, h = map(int, m.group(2, 3, 4))
        v = a * h + b * h
        pri = 0 if '/kit/ex/' in f else 1
        
        if c not in best or (pri, v) < (best[c][0], best[c][1]): best[c] = (pri, v, f)
    return [best[c][2] for c in sorted(best)]

CUT = (0, 1, 1, 0); CREASE = (1, 0, 0, 0)

def bounds(d):
    xs, ys = [], []
    for p in d['pecas']:
        for x, y in p['corte']['contorno']: xs.append(x); ys.append(y)
    return min(xs), min(ys), max(xs), max(ys)

def draw_faca(c, d, ox, oy, s):
    T = lambda x, y: (ox + x * s * mm, oy + y * s * mm)
    for p in d['pecas']:
        for g in p.get('cola', []):
            pts = [T(*q) for q in g['poly']]
            c.setFillColorRGB(0.78, 0.95, 0.78); c.setStrokeColorRGB(0.78, 0.95, 0.78)
            pa = c.beginPath(); pa.moveTo(*pts[0]); [pa.lineTo(*q) for q in pts[1:]]; pa.close(); c.drawPath(pa, fill=1, stroke=0)
        c.setLineWidth(0.2 * mm); c.setDash(3, 2); c.setStrokeColorCMYK(*CREASE)
        for v in p.get('vincos_tracado', []):
            sg = v.get('segmento') or v.get('pts') or []
            for a, b in zip(sg[:-1], sg[1:]): c.line(*T(*a), *T(*b))
        c.setDash(); c.setStrokeColorCMYK(*CUT)
        cr = p['corte']
        polys = [cr['contorno']] + list(cr.get('internos', [])) + list(cr.get('extras', []))
        for poly in polys:
            closed = poly is cr['contorno']
            if isinstance(poly, dict): closed = poly.get('closed', False); poly = poly.get('pts')
            if not poly or len(poly) < 2: continue
            pa = c.beginPath(); pa.moveTo(*T(*poly[0])); [pa.lineTo(*T(*q)) for q in poly[1:]]
            if closed: pa.close()
            c.drawPath(pa, fill=0, stroke=1)
        c.setFillColorRGB(0.55, 0.55, 0.55); c.setFont('Helvetica', max(4, 6 * s))
        for pn in p['paineis']:
            if pn['papel'] not in ('face',): continue
            xs = [q[0] for q in pn['poligono']]; ys = [q[1] for q in pn['poligono']]
            cx, cy = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
            if (max(xs) - min(xs)) * s > 18 and (max(ys) - min(ys)) * s > 8:
                c.drawCentredString(*T(cx, cy), pn['nome_pt'][:22])

def wrap(txt, font, size, width):
    out, line = [], ''
    for w in txt.split():
        t = (line + ' ' + w).strip()
        if stringWidth(t, font, size) > width: out.append(line); line = w
        else: line = t
    if line: out.append(line)
    return out

def page_faca(c, d, idx, extra_note=''):
    x0, y0, x1, y1 = bounds(d)
    w, h = x1 - x0, y1 - y0
    head, foot, mg = 18, 34, 8
    choice = None
    for ps, nm in ((A4, 'A4'), (landscape(A4), 'A4 deitada'), (A3, 'A3'), (landscape(A3), 'A3 deitada')):
        aw = ps[0] / mm - 2 * mg; ah = ps[1] / mm - head - foot - mg
        if w <= aw and h <= ah: choice = (ps, nm, 1.0); break
    if not choice:
        best = None
        for ps, nm in ((A3, 'A3'), (landscape(A3), 'A3 deitada')):
            aw = ps[0] / mm - 2 * mg; ah = ps[1] / mm - head - foot - mg
            s = min(aw / w, ah / h)
            if not best or s > best[2]: best = (ps, nm, s)
        choice = best
    ps, nm, s = choice
    c.setPageSize(ps); PW, PH = ps[0] / mm, ps[1] / mm
    c.setFillColorRGB(0, 0, 0); c.setFont('Helvetica-Bold', 13)
    c.drawString(mg * mm, (PH - 12) * mm, '%s  %s  -  %s mm (interno)' % (idx, d['nome_pt'], d['tamanho'].split('_')[0]))
    c.setFont('Helvetica', 8.5)
    var = ', '.join('%s=%s' % kv for kv in d.get('variacoes', {}).items())
    esc = 'ESCALA 1:1 (imprimir em 100%, sem ajustar a pagina)' if s == 1.0 else 'ESCALA REDUZIDA %d%% (so para testar a montagem)' % round(s * 100)
    c.drawString(mg * mm, (PH - 18) * mm, '%s | folha %s | %s | material: %s | t=%s mm%s' % (d['codigo'], nm, esc, d['material_sugerido'], d['espessura_mm'], (' | ' + var) if var else ''))
    if s != 1.0:
        c.setFillColorRGB(0.85, 0, 0); c.setFont('Helvetica-Bold', 11)
        c.drawRightString((PW - mg) * mm, (PH - 12) * mm, 'ESCALA %d%%' % round(s * 100)); c.setFillColorRGB(0, 0, 0)
    aw = PW - 2 * mg; ah = PH - head - foot - mg
    ox = (mg + (aw - w * s) / 2 - x0 * s) * mm; oy = (foot + (ah - h * s) / 2 - y0 * s) * mm
    draw_faca(c, d, ox, oy, s)
    # regua de 50 mm para conferir a impressao
    c.setStrokeColorRGB(0, 0, 0); c.setLineWidth(0.3); L = 50 * s
    c.line(mg * mm, (foot - 4) * mm, (mg + L) * mm, (foot - 4) * mm)
    for k in (0, L): c.line((mg + k) * mm, (foot - 5.5) * mm, (mg + k) * mm, (foot - 2.5) * mm)
    c.setFont('Helvetica', 6.5); c.drawString((mg + L + 2) * mm, (foot - 5) * mm, 'conferir: %.1f mm na regua' % L)
    c.setFont('Helvetica-Bold', 7.5); c.drawString(mg * mm, (foot - 10) * mm, 'Montagem:' + ('  ' + extra_note if extra_note else ''))
    c.setFont('Helvetica', 7); y = foot - 14
    for i, st in enumerate(d.get('montagem', [])[:7]):
        for ln in wrap('%d. %s' % (i + 1, st), 'Helvetica', 7, (PW - 2 * mg) * mm):
            if y < 4: break
            c.drawString(mg * mm, y * mm, ln); y -= 3.3
    c.setFont('Helvetica', 6); c.setFillColorRGB(0.4, 0.4, 0.4)
    c.drawRightString((PW - mg) * mm, 4 * mm, 'Corte = vermelho continuo | Vinco = azul tracejado | Cola = verde | Molderto - kit de teste 30/11/2026')
    c.showPage()

def page_text(c, title, lines):
    c.setPageSize(A4); PW, PH = A4[0] / mm, A4[1] / mm
    c.setFont('Helvetica-Bold', 15); c.drawString(15 * mm, (PH - 20) * mm, title)
    y = PH - 30
    for ln in lines:
        bold = ln.isupper() and len(ln) > 3
        f = 'Helvetica-Bold' if bold else 'Helvetica'
        for w in (wrap(ln, f, 10, (PW - 30) * mm) or ['']):
            c.setFont(f, 10); c.drawString(15 * mm, y * mm, w); y -= 5
        if y < 15: c.showPage(); c.setPageSize(A4); y = PH - 20
    c.showPage()

files = pick()
c = canvas.Canvas(OUT, pagesize=A4)
c.setTitle('Molderto - kit de teste fisico 30/11/2026')
ond = [json.load(open(f))['codigo'] for f in files if json.load(open(f))['espessura_mm'] > 1]
cover = ['Para imprimir e montar: 1 faca de cada TIPO novo aprovado desde o kit de 29/11 de manha (E0075 a E0084) + as 2 invencoes novas da linha Exclusivas Molderto (X0007 e X0008).',
         '',
         'COMO IMPRIMIR',
         'Imprimir em 100% / tamanho real (nao "ajustar a pagina"). Conferir a regua de 50 mm no rodape de cada pagina.',
         'A folha (A4 ou A3, em pe ou deitada) esta escrita no topo de cada pagina. As que nao cabem em A3 vao em escala reduzida (marcado em vermelho): servem para testar a montagem, nao a medida.',
         'Papelao ondulado/micro-ondulado (%s): no kit podem ir em cartao 300 g; o teste e de montagem/encaixe, a folga real e do ondulado.' % ', '.join(ond),
         'Cortar no vermelho, vincar no azul tracejado (ponta seca ou regua de vinco), cola no verde.',
         '',
         'O QUE ANOTAR EM CADA CAIXA',
         'Fechou sem forcar? Travou? Rasgou em algum canto? Ficou folgada? O vinco rachou? Anotar o codigo (E00NN) e mandar para mim.',
         '',
         'INVENCOES (ultimas paginas)',
         'X0007 Caixa Empilha-Trava e X0008 Caixa Fundo Secreto: faca + passo a passo de cada. Depois de montar, responder "aprovo" ou "nao aprovo" para cada uma (so entram no catalogo com o seu aprovo). X0001 a X0006 (kits anteriores) seguem aguardando o seu teste.',
         'X0007: montar 2 ou 3 caixas de alturas diferentes e testar a torre inclinada. X0008: testar com 500 g em cima do fundo falso.',
         '',
         'PONTOS A OBSERVAR',
         'E0080 porta-garrafas: puxar a alca com peso e olhar o canto onde a aba da alca encontra a lamina (a banca quer um furo de alivio ali; me diga se rasgou).',
         'E0081 calendario do advento: a tampa veste o fundo sem forcar? As portinhas destacam limpo no picote?',
         'E0084 colar de garrafa: o cupom destaca reto no picote? O furo estrela segura no gargalo?',
         'E0083 cabecalho: agora com vinco simples (antes eram 2 vincos colados): dobra bem?',
         'E0077/E0078: as orelhas da lingueta passam na fenda sem rasgar?',
         '',
         'INDICE']
cover += ['%d. %s %s' % (i + 1, json.load(open(f))['codigo'], json.load(open(f))['nome_pt']) for i, f in enumerate(files)] + ['Invencoes: X0007 Caixa Empilha-Trava; X0008 Caixa Fundo Secreto']
page_text(c, 'MOLDERTO - Kit de teste fisico (fechamento 30/11/2026)', cover)
def fits(d):
    x0, y0, x1, y1 = bounds(d); w, h = x1 - x0, y1 - y0
    return any(w <= aw and h <= ah for aw, ah in ((281, 368), (404, 237)))
for i, f in enumerate(files):
    d = json.load(open(f))
    nota = 'teste em cartao (estrutura de papelao ondulado)' if d['espessura_mm'] > 1 else ''
    if fits(d) or len(d['pecas']) == 1:
        page_faca(c, d, '%d/%d' % (i + 1, len(files)), nota)
    else:
        for k, p in enumerate(d['pecas']):
            dd = dict(d); dd['pecas'] = [p]
            if k: dd['montagem'] = []
            page_faca(c, dd, '%d/%d peca %d de %d' % (i + 1, len(files), k + 1, len(d['pecas'])), nota)
for code, slug, tam in (('X0007', 'caixa_empilha_trava', '160x160x60'), ('X0008', 'caixa_fundo_secreto', '100x100x60')):
    d = json.load(open('/home/claude/kit/inv/%s_%s_%s.json' % (code, slug, tam)))
    page_faca(c, d, 'INVENCAO', 'passo a passo completo na proxima pagina')
    txt = open('%s/invencoes/%s_%s/IDEIA.txt' % (W, code, slug), encoding='utf-8').read().splitlines()
    page_text(c, '%s - passo a passo de montagem' % code, txt[1:])
c.save()
print('ok', OUT, len(files))
