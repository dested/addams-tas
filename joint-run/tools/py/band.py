"""band.py: in every room of the route: solid two-row bands (>=10 columns) with a wall below/at them that he can enter from the left: how much could a 12 px slide win?"""
import numpy as np,pickle,sys
from legs import *; from st import snap
R=pickle.load(open('/tmp/s/prows.pkl','rb')); out=[]; seen=set(); CAM={}
for i,r in enumerate(R):
    if r[0] in seen or not r[2]: continue
    seen.add(r[0]); s=snap('mv/a6.txt',[r[2]])[r[2]]; F.f_load(s); m=np.array(fram[:0x10000]).astype(int); w=int(m[0x93]); CAM[r[0]]=int(m[0x9d])|int(m[0x9e])<<8
    if w<16: continue
    H=min(250,0x1fff//w+1) if w<250 else 16
    k=lambda rr,c:int(m[0x400+m[0x3000+rr*w+c]])==2 if 0x3000+rr*w+c<len(m) else False
    G=np.array([[k(rr,c) for c in range(w)] for rr in range(H)]); 
    for b in range(0,H-2):
        band=G[b]&G[b+1]; c=0
        while c<w:
            if not band[c]: c+=1; continue
            e=c
            while e<w and band[e]: e+=1
            if e-c>=10:
                # entry columns: the first column of the run or a wall below: rows from b down to a place where the left neighbour is open two rows
                ent=[]
                for x in range(max(1,c),e):
                    for d in range(b,min(H-3,b+9)):
                        if not all(G[q][x] for q in range(b,d+3)): break
                        if not G[d][x-1] and not G[d+1][x-1]: ent.append((x,d)); break
                if ent: x0=ent[0][0]; 
                if ent and e-x0>=10: out.append((round((e-x0)*16*(1/4-1/12)),r[0],'rows',b,'-',b+1,'cols',c,'-',e-1,'entry col,row',ent[:4],'w',w))
            c=e
best={}
for o in sorted(out,key=lambda z:-z[0]):
    best.setdefault(o[1],[]).append(o)
for rm,l in sorted(best.items(),key=lambda z:-z[1][0][0])[:26]:
    print(rm,'cam',CAM[rm],'theirs',next(q[3]-q[2] for q in R if q[0]==rm and q[3]),[(o[0],f'r{o[3]}-{o[5]} c{o[7]}-{o[9]} in {o[11][:2]}') for o in l[:3]])

sys.stdout.flush(); os._exit(0)
