from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import ImageReader
from PIL import Image, ImageOps, ImageFilter
import os, math, sys

# Quadro Mesversario - tema Borboletas. Fotos em fotos/01.jpg ... 12.jpg (12 = foto de 1 ano, no centro)
NOME = "Aurora"
ROT = ["1 mês"] + [f"{i} meses" for i in range(2, 12)]
# area util de cada foto (x0, y0, x1, y1) em pixels, None = foto inteira; e posicao vertical do corte
CAIXA = {2: (0, 150, 740, 1450), 5: (250, 100, 1190, 1340), 12: (0, 310, 740, 1290)}
FY = {1: 0.35, 2: 0.25, 3: 0.4, 4: 0.3, 6: 0.4, 7: 0.3, 9: 0.35, 10: 0.3, 11: 0.4}
FX = {}

pdfmetrics.registerFont(TTFont("Script", "fonts/GreatVibes-Regular.ttf"))
pdfmetrics.registerFont(TTFont("Serif", "fonts/Playfair-Medium.ttf"))
pdfmetrics.registerFont(TTFont("SerifI", "fonts/Playfair-Italic.ttf"))
os.makedirs("crop", exist_ok=True)

W, H = 600 * mm, 900 * mm
FUNDO = (0.985, 0.965, 0.975); LILAS = (0.68, 0.58, 0.80); ROSA = (0.88, 0.60, 0.70)
TXT = (0.36, 0.26, 0.42); OURO = (0.87, 0.74, 0.52); SOMBRA = (0.88, 0.85, 0.90)

def abre(n):
    im = ImageOps.exif_transpose(Image.open(f"fotos/{n:02d}.jpg")).convert("RGB")
    if n in CAIXA: im = im.crop(CAIXA[n])
    return im

def corta(im, ratio, fy=0.4, fx=0.5):  # ratio = largura/altura
    w, h = im.size
    if w / h > ratio:
        nw = int(h * ratio); x = int((w - nw) * fx); return im.crop((x, 0, x + nw, h))
    nh = int(w / ratio); y = int((h - nh) * fy); return im.crop((0, y, w, y + nh))

def recorte(n, ratio=0.75):
    im = corta(abre(n), ratio, FY.get(n, 0.4), FX.get(n, 0.5))
    if im.width < 1400:
        f = 1400 / im.width; im = im.resize((int(im.width * f), int(im.height * f)), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.6, 50, 2))
    p = f"crop/{n:02d}.jpg"; im.save(p, quality=95); return p

c = canvas.Canvas(f"Painel_Mesversario_{NOME}_Borboletas_60x90.pdf", pagesize=(W, H))
c.setTitle(f"Painel Mesversário {NOME} - Borboletas 60x90 cm")
c.setFillColorRGB(*FUNDO); c.rect(0, 0, W, H, fill=1, stroke=0)
c.setStrokeColorRGB(*LILAS); c.setLineWidth(2.2); c.roundRect(12 * mm, 12 * mm, W - 24 * mm, H - 24 * mm, 14 * mm, fill=0, stroke=1)
c.setLineWidth(0.8); c.roundRect(16 * mm, 16 * mm, W - 32 * mm, H - 32 * mm, 11 * mm, fill=0, stroke=1)

def borboleta(x, y, s, ang, cor1, cor2, alpha=1):
    """borboleta vetorial: s = meia-envergadura em mm"""
    c.saveState(); c.translate(x * mm, y * mm); c.rotate(ang); k = s * mm / 10
    c.setFillAlpha(alpha)
    for lado in (1, -1):
        # asa de cima
        p = c.beginPath(); p.moveTo(0, 0.5 * k)
        p.curveTo(lado * 3 * k, 9 * k, lado * 11 * k, 10 * k, lado * 10 * k, 3.5 * k)
        p.curveTo(lado * 9.5 * k, 0.5 * k, lado * 4 * k, -0.5 * k, 0, 0.5 * k); p.close()
        c.setFillColorRGB(*cor1); c.drawPath(p, fill=1, stroke=0)
        # asa de baixo
        p = c.beginPath(); p.moveTo(0, -0.3 * k)
        p.curveTo(lado * 5 * k, -1 * k, lado * 8 * k, -4 * k, lado * 6 * k, -7.5 * k)
        p.curveTo(lado * 4 * k, -9.5 * k, lado * 1 * k, -5 * k, 0, -0.3 * k); p.close()
        c.setFillColorRGB(*cor2); c.drawPath(p, fill=1, stroke=0)
        # detalhe claro na asa
        c.setFillColorRGB(1, 1, 1); c.setFillAlpha(alpha * 0.55)
        c.circle(lado * 6.6 * k, 4.6 * k, 1.3 * k, fill=1, stroke=0)
        c.circle(lado * 4.6 * k, -4.6 * k, 0.9 * k, fill=1, stroke=0)
        c.setFillAlpha(alpha)
        # antena
        c.setStrokeColorRGB(*TXT); c.setLineWidth(0.25 * k)
        p = c.beginPath(); p.moveTo(0, 2.5 * k); p.curveTo(lado * 0.6 * k, 5 * k, lado * 1.8 * k, 6.5 * k, lado * 2.6 * k, 7 * k)
        c.drawPath(p, fill=0, stroke=1)
        c.setFillColorRGB(*TXT); c.circle(lado * 2.6 * k, 7 * k, 0.35 * k, fill=1, stroke=0)
    c.setFillColorRGB(*TXT); c.ellipse(-0.45 * k, -5 * k, 0.45 * k, 2.8 * k, fill=1, stroke=0)
    c.restoreState()

def brilho(x, y, r):
    p = c.beginPath()
    for i in range(8):
        a = math.pi / 2 + i * math.pi / 4; rr = r if i % 2 == 0 else r * 0.32
        (p.moveTo if i == 0 else p.lineTo)(x * mm + rr * mm * math.cos(a), y * mm + rr * mm * math.sin(a))
    p.close(); c.setFillColorRGB(*OURO); c.drawPath(p, fill=1, stroke=0)

# borboletas do topo e cantos
for x, y, s, a, c1, c2 in [(62, 838, 22, 18, LILAS, ROSA), (106, 862, 10, -12, ROSA, LILAS),
                           (538, 840, 22, -20, ROSA, LILAS), (494, 864, 10, 14, LILAS, ROSA),
                           (300, 748, 7, 0, ROSA, LILAS), (40, 40, 9, 30, ROSA, LILAS), (560, 40, 9, -30, LILAS, ROSA)]:
    borboleta(x, y, s, a, c1, c2)
for x, y, r in [(140, 845, 3.5), (460, 845, 3.5), (52, 790, 2.4), (548, 790, 2.4), (262, 752, 2), (338, 752, 2)]:
    brilho(x, y, r)

c.setFillColorRGB(*TXT); c.setFont("Script", 250); c.drawCentredString(W / 2, H - 105 * mm, "Meu 1º aninho")
c.setFillColorRGB(*ROSA); c.setFont("SerifI", 70); c.drawCentredString(W / 2, H - 140 * mm, NOME)

def slot(x, ytop, w, h, n, rotulo, fs=40):
    y = H - ytop - h
    c.setFillColorRGB(*SOMBRA); c.roundRect(x + 1.2 * mm, y - 1.6 * mm, w, h, 5 * mm, fill=1, stroke=0)
    c.setFillColorRGB(1, 1, 1); c.roundRect(x, y, w, h, 5 * mm, fill=1, stroke=0)
    b = 3.5 * mm
    c.saveState(); p = c.beginPath(); p.roundRect(x + b, y + b, w - 2 * b, h - 2 * b, 3.5 * mm); c.clipPath(p, stroke=0, fill=0)
    c.drawImage(ImageReader(recorte(n, (w - 2 * b) / (h - 2 * b))), x + b, y + b, w - 2 * b, h - 2 * b); c.restoreState()
    c.setFillColorRGB(*TXT); c.setFont("Serif", fs); c.drawCentredString(x + w / 2, y - 13 * mm, rotulo)
    return x, y

m = 34 * mm; cw, ch = 80 * mm, 106.7 * mm; top0 = 160 * mm; step = 136 * mm
pos = {}
for i in range(4):  # esquerda: 1 a 4 meses (de cima para baixo); direita: 11 a 8 meses
    pos[i + 1] = slot(m, top0 + i * step, cw, ch, i + 1, ROT[i])
    pos[11 - i] = slot(W - m - cw, top0 + i * step, cw, ch, 11 - i, ROT[10 - i])

# arco central com a foto de 1 ano
xs0 = m + cw + 16 * mm; xs1 = W - m - cw - 16 * mm
ax0 = xs0; aw = xs1 - xs0; atop = 162 * mm; ah = 510 * mm; ay = H - atop - ah
def arco(x, y, w, h):
    p = c.beginPath(); r = w / 2
    p.moveTo(x, y); p.lineTo(x, y + h - r); p.arcTo(x, y + h - 2 * r, x + w, y + h, 180, -180); p.lineTo(x + w, y); p.close(); return p
c.setFillColorRGB(*SOMBRA); c.drawPath(arco(ax0 + 1.5 * mm, ay - 2 * mm, aw, ah), fill=1, stroke=0)
c.setFillColorRGB(1, 1, 1); c.drawPath(arco(ax0, ay, aw, ah), fill=1, stroke=0)
b = 5 * mm
im = corta(abre(12), (aw - 2 * b) / (ah - 2 * b), 0.0, 0.42)
im = im.resize((im.width * 3, im.height * 3), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2.2, 70, 2))
im.save("crop/1ano.jpg", quality=94)
c.saveState(); c.clipPath(arco(ax0 + b, ay + b, aw - 2 * b, ah - 2 * b), stroke=0, fill=0)
c.drawImage(ImageReader("crop/1ano.jpg"), ax0 + b, ay + b, aw - 2 * b, ah - 2 * b); c.restoreState()
# borboletas pousadas no arco
c.setStrokeColorRGB(*LILAS); c.setLineWidth(2); c.drawPath(arco(ax0 + b, ay + b, aw - 2 * b, ah - 2 * b), fill=0, stroke=1)
cx = W / 2 / mm; topo = (ay + ah) / mm
borboleta(cx + aw / 2 / mm - 14, topo - 105, 24, -22, LILAS, ROSA)
borboleta(cx + aw / 2 / mm + 4, topo - 150, 11, -8, ROSA, LILAS)
borboleta(cx - aw / 2 / mm + 6, topo - 60, 14, 24, ROSA, LILAS)
borboleta(cx - aw / 2 / mm + 2, ay / mm + 70, 16, 15, LILAS, ROSA)
for x, y, r in [(cx + aw / 2 / mm - 34, topo - 80, 2.6), (cx - aw / 2 / mm + 20, topo - 40, 2.2), (cx - aw / 2 / mm + 18, ay / mm + 92, 2.2)]:
    brilho(x, y, r)
c.setFillColorRGB(*TXT); c.setFont("Script", 110); c.drawCentredString(W / 2, ay - 24 * mm, "1 ano")

# linha de baixo: 5, 6 e 7 meses
bw, bh = 140 * mm, 150 * mm; gap = (W - 2 * m - 3 * bw) / 2
for k in range(3):
    slot(m + k * (bw + gap), 704 * mm, bw, bh, 5 + k, ROT[4 + k], 44)
c.save()
print("ok")
