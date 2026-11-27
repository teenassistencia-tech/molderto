import json,glob,numpy as np,collections
AJ_N={'E0006','E0027','E0008','E0010','E0021','E0040'}
E={}
for f in glob.glob('dados/E*.json'):
    d=json.load(open(f)); 
    for pc in d['pecas']:
        if any(a['principal'] for a in pc['arte']): E[d['e']]=(pc['id'],pc['up3d']); break
cnt=collections.Counter(); ex=collections.defaultdict(list)
for f in sorted(glob.glob('dados/MD*.json')):
    d=json.load(open(f)); e=d['e']
    if e not in E or e in AJ_N or E[e][1] is None: continue
    U=np.array(E[e][1])
    for pc in d['pecas']:
        pr=[a for a in pc['arte'] if a['principal']]
        if not pr: continue
        a=pr[0]; p=[q for q in pc['paineis'] if q['id']==a['painel']][0]
        M=np.array(p['M']).reshape(4,4); n=M[:3,:3]@[0,0,1]; u=M[:3,:3]@[a['para_cima'][0],a['para_cima'][1],0]
        k=('top' if abs(n@U)>.8 else 'vert')+('' if abs(n@U)>.8 else ('_ok' if u@U>.5 else '_INV' if u@U<-.5 else '_side'))
        if pc['id']!=E[e][0]: k+='_otherpiece'
        cnt[(e,k)]+=1; ex[(e,k)].append(d['id'])
        break
for k,v in sorted(cnt.items()):
    if k[1]!='vert_ok': print(k,v,ex[k][:4])
