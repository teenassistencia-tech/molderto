# varre gx/*.pyc e acusa import de outro E00xx que nao esta no DEPS do assets/worker.js
import re,os,sys
base=sys.argv[1] if len(sys.argv)>1 else '.'
src=open(os.path.join(base,'assets/worker.js')).read()
blk=src.split('const DEPS=')[1].split('};')[0]
deps={k:re.findall(r'"(E\d{4}_[a-z0-9_]+)\.py"',v) for k,v in re.findall(r'(E\d{4}_[a-z0-9_]+):\[([^\]]*)\]',blk)}
gx=os.path.join(base,'gx')
for f in sorted(os.listdir(gx)):
    m=f[:-4]; s=open(os.path.join(gx,f),'rb').read().decode('latin1')
    refs={r for r in set(re.findall(r'(E\d{4}_[a-z0-9_]+?)(?=[^a-z0-9_]|$)',s))-{m} if os.path.exists(os.path.join(gx,r+'.pyc'))}
    miss=refs-set(deps.get(m,[]))
    if miss and m!='web': print(m,'FALTA',sorted(miss))
