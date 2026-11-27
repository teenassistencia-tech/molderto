from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import ImageReader
from PIL import Image, ImageOps
import os, random

A = "/mnt/user-data/attachments/3c890a80-a763-5503-ace7-1540220898a4/"
FOTOS = [("Newborn", "bc732bdf"), ("1 mês", "8fa1b3e4"), ("2 meses", "b3192653"), ("3 meses", "65df41b7"),
         ("4 meses", "f3364065"), ("5 meses", "5584fa1f"), ("6 meses", "f02acafe"), ("7 meses", "3325f384"),
         ("8 meses", "533427b5"), ("9 meses", "8b090b97"), ("10 meses", "2a6b47b8"), ("11 meses", "c09be0f9")]
FR = {"f3364065": 0.55, "2a6b47b8": 0.45, "c09be0f9": 0.3, "bc732bdf": 0.4}
pdfmetrics.registerFont(TTFont("Script", "fonts/GreatVibes-Regular.ttf"))
pdfmetrics.registerFont(TTFont("Serif", "fonts/Playfair-Medium.ttf"))
pdfmetrics.registerFont(TTFont("SerifI", "fonts/Playfair-Italic.ttf"))
os.makedirs("crop", exist_ok=True)

W, H = 600 * mm, 900 * mm
FUNDO = (0.984, 0.961, 0.945); ROSA = (0.79, 0.55, 0.55); TXT = (0.42, 0.29, 0.29)

def recorte(cod):
    im = ImageOps.exif_transpose(Image.open(A + cod + "-image.jpg")).convert("RGB")
    w, h = im.size
    if h / w > 4 / 3:
        nh = int(w * 4 / 3); y = int((h - nh) * FR.get(cod, 0.4)); im = im.crop((0, y, w, y + nh))
    else:
        nw = int(h * 3 / 4); x = (w - nw) // 2; im = im.crop((x, 0, x + nw, h))
    p = f"crop/{cod}.jpg"; im.save(p, quality=95); return p

c = canvas.Canvas("Painel_Mesversario_Aurora_60x90.pdf", pagesize=(W, H))
c.setTitle("Painel Mesversário Aurora Mariah 60x90 cm")
c.setFillColorRGB(*FUNDO); c.rect(0, 0, W, H, fill=1, stroke=0)
c.setStrokeColorRGB(*ROSA); c.setLineWidth(2.2); c.roundRect(12 * mm, 12 * mm, W - 24 * mm, H - 24 * mm, 14 * mm, fill=0, stroke=1)
c.setLineWidth(0.8); c.roundRect(16 * mm, 16 * mm, W - 32 * mm, H - 32 * mm, 11 * mm, fill=0, stroke=1)

def estrela(x, y, r):
    p = c.beginPath(); import math
    for i in range(8):
        a = math.pi / 2 + i * math.pi / 4; rr = r if i % 2 == 0 else r * 0.32
        (p.moveTo if i == 0 else p.lineTo)(x + rr * math.cos(a), y + rr * math.sin(a))
    p.close(); c.drawPath(p, fill=1, stroke=0)
c.setFillColorRGB(0.89, 0.77, 0.62)
for x, y, r in [(70, 830, 5), (95, 852, 3), (530, 835, 5), (505, 858, 3), (300, 742, 3.2), (52, 772, 2.4), (548, 772, 2.4)]:
    estrela(x * mm, y * mm, r * mm)

# título
c.setFillColorRGB(*TXT); c.setFont("Script", 250); c.drawCentredString(W / 2, H - 105 * mm, "Meu 1º aninho")
c.setFillColorRGB(*ROSA); c.setFont("SerifI", 64); c.drawCentredString(W / 2, H - 138 * mm, "Aurora Mariah")

def slot(x, ytop, w, h, cod, rotulo, fs=40):
    y = H - ytop - h
    c.setFillColorRGB(0.88, 0.84, 0.82); c.roundRect(x + 1.2 * mm, y - 1.6 * mm, w, h, 5 * mm, fill=1, stroke=0)
    c.setFillColorRGB(1, 1, 1); c.roundRect(x, y, w, h, 5 * mm, fill=1, stroke=0)
    b = 3.5 * mm
    c.saveState(); p = c.beginPath(); p.roundRect(x + b, y + b, w - 2 * b, h - 2 * b, 3.5 * mm); c.clipPath(p, stroke=0, fill=0)
    c.drawImage(ImageReader(recorte(cod)), x + b, y + b, w - 2 * b, h - 2 * b); c.restoreState()
    c.setFillColorRGB(*TXT); c.setFont("Serif", fs); c.drawCentredString(x + w / 2, y - 13 * mm, rotulo)

m = 34 * mm; cw, ch = 80 * mm, 106.7 * mm; top0 = 158 * mm; step = 136 * mm
for i in range(4):
    slot(m, top0 + i * step, cw, ch, FOTOS[i][1], FOTOS[i][0])
    slot(W - m - cw, top0 + i * step, cw, ch, FOTOS[11 - i][1], FOTOS[11 - i][0])
# arco central entre as colunas
xs0 = m + cw + 16 * mm; xs1 = W - m - cw - 16 * mm
ax0 = xs0; aw = xs1 - xs0; atop = 160 * mm; ah = 512 * mm
ay = H - atop - ah
def arco(x, y, w, h):
    p = c.beginPath(); r = w / 2
    p.moveTo(x, y); p.lineTo(x, y + h - r); p.arcTo(x, y + h - 2 * r, x + w, y + h, 180, -180); p.lineTo(x + w, y); p.close(); return p
c.setFillColorRGB(0.88, 0.84, 0.82); c.drawPath(arco(ax0 + 1.5 * mm, ay - 2 * mm, aw, ah), fill=1, stroke=0)
c.setFillColorRGB(1, 1, 1); c.drawPath(arco(ax0, ay, aw, ah), fill=1, stroke=0)
from PIL import ImageFilter
im = ImageOps.exif_transpose(Image.open(A + "0fc7bf08-image.jpg")).convert("RGB")
iw, ih = im.size; cwid = int(ih * aw / ah); cx = 650; x0 = max(0, min(iw - cwid, cx - cwid // 2))
im = im.crop((x0, 0, x0 + cwid, ih)).resize((cwid * 3, ih * 3), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2.2, 70, 2))
im.save("crop/1ano.jpg", quality=94)
b = 5 * mm
c.saveState(); c.clipPath(arco(ax0 + b, ay + b, aw - 2 * b, ah - 2 * b), stroke=0, fill=0)
c.drawImage(ImageReader("crop/1ano.jpg"), ax0 + b, ay + b, aw - 2 * b, ah - 2 * b); c.restoreState()
c.setFillColorRGB(*TXT); c.setFont("Script", 110); c.drawCentredString(W / 2, ay - 24 * mm, "1 ano")
# linha de baixo: 8 a 11 meses
bw, bh = 110 * mm, 146.7 * mm; gap = (W - 2 * m - 4 * bw) / 3
for k in range(4):
    slot(m + k * (bw + gap), 708 * mm, bw, bh, FOTOS[4 + k][1], FOTOS[4 + k][0], 42)
c.save()
