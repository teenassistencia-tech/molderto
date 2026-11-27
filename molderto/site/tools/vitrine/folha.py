import sys; from PIL import Image, ImageDraw
fs=sys.argv[2:]; out=sys.argv[1]; n=len(fs); cols=4 if n>4 else n; rows=(n+cols-1)//cols; T=400
im=Image.new('RGB',(cols*T,rows*(T+20)),'white'); d=ImageDraw.Draw(im)
for i,f in enumerate(fs):
  a=Image.open(f).convert('RGB').resize((T,T)); x,y=(i%cols)*T,(i//cols)*(T+20); im.paste(a,(x,y)); d.text((x+5,y+T+3),f.split('/')[-1],fill='black')
im.save(out)
