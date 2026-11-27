import sys; from PIL import Image, ImageDraw
out=sys.argv[1]; fs=sys.argv[2:]; n=len(fs); cols=6; rows=(n+cols-1)//cols; T=300
im=Image.new('RGB',(cols*T,rows*(T+18)),'white'); d=ImageDraw.Draw(im)
for i,f in enumerate(fs):
  a=Image.open(f).convert('RGB').resize((T,T)); x,y=(i%cols)*T,(i//cols)*(T+18); im.paste(a,(x,y)); d.text((x+5,y+T+2),f.split('/')[-1],fill='black')
im.save(out,quality=85)
