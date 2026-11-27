import sys
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor, Color
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
W,D,H=[float(x) for x in (sys.argv[1:4] if len(sys.argv)>3 else (100,50,200))]
out=sys.argv[4] if len(sys.argv)>4 else '/mnt/user-data/outputs/Faca_Sacola_%dx%dx%d.pdf'%(W,D,H)
G=20; T=max(30,min(50,round(H*0.2))); B=D/2+15; S=D/2   # aba cola, reforço topo, aba fundo verso, abas fundo
xb,xs1,xf,xs2,xe=G,G+W,G+W+D,G+2*W+D,G+2*W+2*D
yB,yT,yE=B,B+H,B+H+T
CUT=HexColor('#E3262E'); FOLD=HexColor('#1E88E5'); GLUE=Color(.18,.65,.35,alpha=.18); GLUEL=HexColor('#2E9E5B'); DIM=HexColor('#555555'); TXT=HexColor('#888888')
PW,PH=xe+150,yE+80; ox,oy=25,45
c=canvas.Canvas(out,pagesize=(PW*mm,PH*mm)); c.setTitle('Faca sacola %dx%dx%d mm'%(W,D,H))
P=lambda x,y:((ox+x)*mm,(oy+y)*mm)
def line(x1,y1,x2,y2): c.line(*P(x1,y1),*P(x2,y2))
def poly(pts,stroke=1,fill=0):
    p=c.beginPath(); p.moveTo(*P(*pts[0]))
    for q in pts[1:]: p.lineTo(*P(*q))
    p.close(); c.drawPath(p,stroke=stroke,fill=fill)
# áreas de cola
c.setFillColor(GLUE); c.setStrokeColor(GLUEL); c.setLineWidth(.3)
poly([(xb,yB),(0,yB+8),(0,yE-8),(xb,yE)],stroke=0,fill=1)
poly([(xb,0),(xs1,0),(xs1,B-S),(xb,B-S)],stroke=0,fill=1)
# vincos
c.setStrokeColor(FOLD); c.setLineWidth(.6); c.setDash(4,2.5)
for x in (xb,xs1,xf,xs2): line(x,yB,x,yE)
for x in ((xs1+xf)/2,(xs2+xe)/2): line(x,yB,x,yE)
line(xb,yB,xe,yB); line(xb,yT,xe,yT)
for a,b in ((xs1,xf),(xs2,xe)):
    m=(a+b)/2; line(a,yB,m,yB+D/2); line(b,yB,m,yB+D/2)
line(xb,B-S,xs1,B-S)  # dobra da aba do verso
# corte
c.setStrokeColor(CUT); c.setLineWidth(.8); c.setDash()
ch=4
outline=[(xb,0),(xs1,0),(xs1,B-S),(xs1+ch,B-S),(xf-ch,B-S),(xf,B-S),(xf+0,B-S),(xs2,B-S),(xs2+ch,B-S),(xe-ch,B-S),(xe,B-S+ch),(xe,yE),(xb,yE),(0,yE-8),(0,yB+8),(xb,yB)]
poly(outline)
for x in (xs1,xf,xs2): line(x,B-S,x,yB)   # recortes entre abas do fundo
# furos alça
r=2.5; gap=min(40,W*0.4)
for cx in (xb+W/2,xf+W/2):
    for dx in (-gap/2,gap/2):
        for yy in (yT-T/2,yT+T/2): c.circle(*P(cx+dx,yy),r*mm,stroke=1,fill=0)
# textos dos painéis
c.setFillColor(TXT)
def lab(t,x,y,s=9,rot=0):
    c.saveState(); c.translate(*P(x,y)); c.rotate(rot); c.setFont('Helvetica-Bold',s); c.drawCentredString(0,-s*.35,t); c.restoreState()
lab('VERSO',xb+W/2,yB+H*0.45,12); lab('FRENTE',xf+W/2,yB+H*0.45,12)
lab('LATERAL (fole)',(xs1+xf)/2-D/4,yB+H*0.5,8,90); lab('LATERAL (fole)',(xs2+xe)/2-D/4,yB+H*0.5,8,90)
lab('REFORÇO (dobra p/ dentro)',xb+W/2,yT+T*0.2,6.5); lab('REFORÇO (dobra p/ dentro)',xf+W/2,yT+T*0.2,6.5)
lab('ABA DE COLA',G/2,yB+H*0.5,7.5,90)
lab('FUNDO – COLA',xb+W/2,(B-S)/2,7); lab('FUNDO',xf+W/2,B-S/2,7); lab('FUNDO',(xs1+xf)/2,B-S/2+3,6); lab('FUNDO',(xs2+xe)/2,B-S/2+3,6)
# cotas
c.setStrokeColor(DIM); c.setFillColor(DIM); c.setLineWidth(.3)
def cota_h(x1,x2,y,t):
    line(x1,y,x2,y); line(x1,y-2,x1,y+2); line(x2,y-2,x2,y+2)
    c.setFont('Helvetica',7); c.drawCentredString(*P((x1+x2)/2,y+1.5),t)
def cota_v(y1,y2,x,t):
    line(x,y1,x,y2); line(x-2,y1,x+2,y1); line(x-2,y2,x+2,y2)
    c.saveState(); c.translate(*P(x-1.5,(y1+y2)/2)); c.rotate(90); c.setFont('Helvetica',7); c.drawCentredString(0,0,t); c.restoreState()
yy=yE+8
cota_h(0,xb,yy,'%g'%G); cota_h(xb,xs1,yy,'%g'%W); cota_h(xs1,xf,yy,'%g'%D); cota_h(xf,xs2,yy,'%g'%W); cota_h(xs2,xe,yy,'%g'%D)
cota_h(0,xe,yE+18,'Total %g mm'%xe)
xx=xe+8
cota_v(0,B-S,xx,'%g'%(B-S)); cota_v(B-S,yB,xx,'%g'%S); cota_v(yB,yT,xx,'%g'%H); cota_v(yT,yE,xx,'%g'%T)
cota_v(0,yE,xe+18,'Total %g mm'%yE)
# legenda
lx=xe+32; ly=yE-5
c.setFillColor(HexColor('#151517')); c.setFont('Helvetica-Bold',13); c.drawString(*P(lx,ly),'Sacola de papel')
c.setFont('Helvetica',9); c.setFillColor(HexColor('#444444'))
info=['Medida montada (C × L × A):','%g × %g × %g mm'%(W,D,H),'','Planificado: %g × %g mm'%(xe,yE),'Escala 1:1 – imprimir em 100%','','Reforço superior: %g mm'%T,'Aba de cola: %g mm'%G,'Furos da alça: Ø %g mm,'%(2*r),'  %g mm entre furos'%gap]
for i,t in enumerate(info): c.drawString(*P(lx,ly-9-i*5.2),t)
ly2=ly-9-len(info)*5.2-8
items=[('Corte',CUT,None),('Vinco (dobra)',FOLD,(4,2.5)),('Área de cola',GLUEL,'fill')]
for i,(t,col,st) in enumerate(items):
    y=ly2-i*8
    if st=='fill':
        c.setFillColor(GLUE); c.setStrokeColor(GLUEL); c.rect(*P(lx,y-2),12*mm,4*mm,stroke=0,fill=1)
    else:
        c.setStrokeColor(col); c.setLineWidth(1.2); (c.setDash(*st) if st else c.setDash()); line(lx,y,lx+12,y); c.setDash()
    c.setFillColor(HexColor('#333333')); c.setFont('Helvetica',9); c.drawString(*P(lx+16,y-1.2),t)
ly3=ly2-len(items)*8-6
c.setFont('Helvetica-Bold',9); c.drawString(*P(lx,ly3),'Montagem')
c.setFont('Helvetica',8)
steps=['1. Vincar todas as linhas azuis.','2. Dobrar o reforço superior','   para dentro e colar.','3. Passar cola na aba lateral','   e fechar o tubo.','4. Dobrar o fole das laterais','   para dentro.','5. Fechar o fundo: laterais,','   frente e por último o verso','   (com cola).','6. Passar a alça pelos furos','   e dar nó por dentro.']
for i,t in enumerate(steps): c.drawString(*P(lx,ly3-6-i*4.6),t)
c.setFont('Helvetica',7); c.setFillColor(TXT); c.drawString(*P(0,-12),'Vista externa do papel. Linhas de cota não são impressas na produção.')
c.save(); print(out, PW, PH)
