# -*- coding: utf-8 -*-
"""Molderto - escritor de PDF minimo (sem reportlab) para rodar no navegador (Pyodide).
Imita so a parte da API do reportlab que molderto.export_pdf usa, entao o PDF do site sai
com as MESMAS linhas, cores CMYK e escala 1:1 do PDF gerado no computador.
Camadas (OCG) Arte/Cola/Vinco/Corte/Textos (+ Marca) sao escritas direto, sem pypdf."""
import math, zlib

mm = 72.0 / 25.4
_W = {"Helvetica": [278, 278, 355, 556, 556, 889, 667, 191, 333, 333, 389, 584, 278, 333, 278, 278, 556, 556, 556, 556, 556, 556, 556, 556, 556, 556, 278, 278, 584, 584, 584, 556, 1015, 667, 667, 722, 722, 667, 611, 778, 722, 278, 500, 667, 556, 833, 722, 778, 667, 778, 722, 667, 611, 722, 667, 944, 667, 667, 611, 278, 278, 278, 469, 556, 333, 556, 556, 500, 556, 556, 278, 556, 556, 222, 222, 500, 222, 833, 556, 556, 556, 556, 333, 500, 278, 556, 500, 722, 500, 500, 500, 334, 260, 334, 584, 350, 556, 350, 222, 556, 333, 1000, 556, 556, 333, 1000, 667, 333, 1000, 350, 611, 350, 350, 222, 222, 333, 333, 350, 556, 1000, 333, 1000, 500, 333, 944, 350, 500, 667, 278, 333, 556, 556, 556, 556, 260, 556, 333, 737, 370, 556, 584, 333, 737, 333, 400, 584, 333, 333, 333, 556, 537, 278, 333, 333, 365, 556, 834, 834, 834, 611, 667, 667, 667, 667, 667, 667, 1000, 722, 667, 667, 667, 667, 278, 278, 278, 278, 722, 722, 778, 778, 778, 778, 778, 584, 778, 722, 722, 722, 722, 667, 667, 611, 556, 556, 556, 556, 556, 556, 889, 500, 556, 556, 556, 556, 278, 278, 278, 278, 556, 556, 556, 556, 556, 556, 556, 584, 611, 556, 556, 556, 556, 500, 556, 500], "Helvetica-Bold": [278, 333, 474, 556, 556, 889, 722, 238, 333, 333, 389, 584, 278, 333, 278, 278, 556, 556, 556, 556, 556, 556, 556, 556, 556, 556, 333, 333, 584, 584, 584, 611, 975, 722, 722, 722, 722, 667, 611, 778, 722, 278, 556, 722, 611, 833, 722, 778, 667, 778, 722, 667, 611, 722, 667, 944, 667, 667, 611, 333, 278, 333, 584, 556, 333, 556, 611, 556, 611, 556, 333, 611, 611, 278, 278, 556, 278, 889, 611, 611, 611, 611, 389, 556, 333, 611, 556, 778, 556, 556, 500, 389, 280, 389, 584, 350, 556, 350, 278, 556, 500, 1000, 556, 556, 333, 1000, 667, 333, 1000, 350, 611, 350, 350, 278, 278, 500, 500, 350, 556, 1000, 333, 1000, 556, 333, 944, 350, 500, 667, 278, 333, 556, 556, 556, 556, 280, 556, 333, 737, 370, 556, 584, 333, 737, 333, 400, 584, 333, 333, 333, 611, 556, 278, 333, 333, 365, 556, 834, 834, 834, 611, 722, 722, 722, 722, 722, 722, 1000, 722, 667, 667, 667, 667, 278, 278, 278, 278, 722, 722, 778, 778, 778, 778, 778, 584, 778, 722, 722, 722, 722, 667, 667, 611, 556, 556, 556, 556, 556, 556, 889, 556, 556, 556, 556, 556, 278, 278, 278, 278, 611, 611, 611, 611, 611, 611, 611, 584, 611, 611, 611, 611, 611, 556, 611, 556]}


class CMYKColor:
    def __init__(self, c, m, y, k):
        self.c, self.m, self.y, self.k = c, m, y, k


def _n(v):
    s = ('%.4f' % v).rstrip('0').rstrip('.')
    return s if s not in ('-0', '') else '0'


def stringWidth(s, font, size):
    tb = _W.get(font, _W['Helvetica'])
    tot = 0
    for ch in s.encode('cp1252', 'replace'):
        tot += tb[ch - 32] if 32 <= ch < 256 else 500
    return tot * size / 1000.0


class _Path:
    def __init__(self):
        self.ops = []

    def moveTo(self, x, y): self.ops.append('%s %s m' % (_n(x), _n(y)))

    def lineTo(self, x, y): self.ops.append('%s %s l' % (_n(x), _n(y)))

    def close(self): self.ops.append('h')


def _esc(s):
    b = s.encode('cp1252', 'replace')
    return b.replace(b'\\', b'\\\\').replace(b'(', b'\\(').replace(b')', b'\\)').decode('latin-1')


class Canvas:
    def __init__(self, path, pagesize):
        self.path = path; self.W, self.H = pagesize
        self._code = []; self._title = ''; self._author = ''
        self._font = ('Helvetica', 10); self._fonts = set(); self._gs = set()
        self.layers = ['Arte', 'Cola', 'Vinco', 'Corte', 'Textos']

    def setTitle(self, s): self._title = s

    def setAuthor(self, s): self._author = s

    def beginPath(self): return _Path()

    def drawPath(self, p, stroke=1, fill=0):
        self._code.append(' '.join(p.ops) + (' B' if stroke and fill else ' S' if stroke else ' f' if fill else ' n'))

    def setStrokeColor(self, c): self._code.append('%s %s %s %s K' % (_n(c.c), _n(c.m), _n(c.y), _n(c.k)))

    def setFillColor(self, c): self._code.append('%s %s %s %s k' % (_n(c.c), _n(c.m), _n(c.y), _n(c.k)))

    def setLineWidth(self, w): self._code.append('%s w' % _n(w))

    def setDash(self, a=None, b=None):
        if a is None: self._code.append('[] 0 d')
        else: self._code.append('[%s %s] 0 d' % (_n(a), _n(b if b is not None else a)))

    def setLineJoin(self, j): self._code.append('%d j' % j)

    def setLineCap(self, c): self._code.append('%d J' % c)

    def saveState(self): self._code.append('q')

    def restoreState(self): self._code.append('Q')

    def translate(self, x, y): self._code.append('1 0 0 1 %s %s cm' % (_n(x), _n(y)))

    def rotate(self, a):
        r = math.radians(a); c, s = math.cos(r), math.sin(r)
        self._code.append('%s %s %s %s 0 0 cm' % (_n(c), _n(s), _n(-s), _n(c)))

    def setFont(self, name, size): self._font = (name, size); self._fonts.add(name)

    def setAlpha(self, a):
        key = 'GA%d' % int(round(a * 100)); self._gs.add(key); self._code.append('/%s gs' % key)

    def drawString(self, x, y, s):
        f, sz = self._font
        fid = 'F1' if f == 'Helvetica' else 'F2'
        self._code.append('BT /%s %s Tf %s %s Td (%s) Tj ET' % (fid, _n(sz), _n(x), _n(y), _esc(s)))

    def drawCentredString(self, x, y, s):
        f, sz = self._font
        self.drawString(x - stringWidth(s, f, sz) / 2.0, y, s)

    def line(self, x1, y1, x2, y2):
        self._code.append('%s %s m %s %s l S' % (_n(x1), _n(y1), _n(x2), _n(y2)))

    def rect(self, x, y, w, h, stroke=1, fill=0):
        self._code.append('%s %s %s %s re' % (_n(x), _n(y), _n(w), _n(h)) + (' B' if stroke and fill else ' S' if stroke else ' f' if fill else ' n'))

    def getpdfdata(self):
        objs = []

        def add(b):
            objs.append(b if isinstance(b, bytes) else b.encode('latin-1')); return len(objs)
        content = zlib.compress('\n'.join(self._code).encode('latin-1'))
        ocg = [add('<< /Type /OCG /Name (%s) >>' % n) for n in self.layers]
        f1 = add('<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >>')
        f2 = add('<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold /Encoding /WinAnsiEncoding >>')
        gs = ' '.join('/%s << /Type /ExtGState /CA %s /ca %s >>' % (k, _n(int(k[2:]) / 100.0), _n(int(k[2:]) / 100.0)) for k in sorted(self._gs))
        cs = add(b'<< /Length %d /Filter /FlateDecode >>\nstream\n' % len(content) + content + b'\nendstream')
        props = ' '.join('/%s %d 0 R' % (n, r) for n, r in zip(self.layers, ocg))
        pages_id = len(objs) + 2
        page = add('<< /Type /Page /Parent %d 0 R /MediaBox [0 0 %s %s] /Contents %d 0 R /Resources << /Font << /F1 %d 0 R /F2 %d 0 R >> /ExtGState << %s >> /Properties << %s >> >> >>'
                   % (pages_id, _n(self.W), _n(self.H), cs, f1, f2, gs, props))
        add('<< /Type /Pages /Kids [%d 0 R] /Count 1 >>' % page)
        refs = ' '.join('%d 0 R' % r for r in ocg)
        info = add('<< /Title (%s) /Author (%s) /Producer (molderto.com) >>' % (_esc(self._title), _esc(self._author)))
        cat = add('<< /Type /Catalog /Pages %d 0 R /OCProperties << /OCGs [%s] /D << /Order [%s] /ON [%s] >> >> >>' % (pages_id, refs, refs, refs))
        out = bytearray(b'%PDF-1.5\n%\xe2\xe3\xcf\xd3\n'); offs = []
        for i, b in enumerate(objs):
            offs.append(len(out)); out += b'%d 0 obj\n' % (i + 1) + b + b'\nendobj\n'
        x = len(out)
        out += b'xref\n0 %d\n0000000000 65535 f \n' % (len(objs) + 1)
        for o in offs: out += b'%010d 00000 n \n' % o
        out += b'trailer\n<< /Size %d /Root %d 0 R /Info %d 0 R >>\nstartxref\n%d\n%%%%EOF\n' % (len(objs) + 1, cat, info, x)
        return bytes(out)

    def save(self):
        with open(self.path, 'wb') as f: f.write(self.getpdfdata())
