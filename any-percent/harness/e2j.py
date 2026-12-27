"""e2j.py <out run> <e2g.pkl,..> <n>: tries the found endings in the judge"""
import sys,pickle,time
from plan import *
jinit(); h,P,r=pickle.load(open(f'out/{sys.argv[1]}.pkl','rb')); G=[]
for fn in sys.argv[2].split(','): G+=[z+(fn,) for z in pickle.load(open(f'out/{fn}.pkl','rb'))]
G.sort(key=lambda z:z[0]); base=r['inputs']; ctrl=r['rows'][-1][2]; w=wram(); t=time.time()
for a in base[:ctrl]: J.j_frame(a)
s=jsave(); print('at',ctrl,f'{w[0x8a]:x}.{w[0x8b]:x}',f'{time.time()-t:.0f}s',flush=True); good=[]
for n,q,fn in G[:int(sys.argv[3])]:
    jload(s); q=list(q)
    while q and q[-1]==0: q.pop()
    e=None
    for i in range(1800):
        J.j_frame(q[i] if i<len(q) else 0)
        if w[0x12d]==5: e=i+1; break
        if w[0x74]==15 or w[0x5e]: break
    print(len(q),'last at',ctrl+len(q),'ending',e and ctrl+e,'stopped',i,'state',w[0x74],'x',w[0x6e],'y',w[0x70],fn,f'{time.time()-t:.0f}s',flush=True)
    if e: good.append((len(q),tuple(q),e)); pickle.dump(good,open(f'out/{sys.argv[1]}_end.pkl','wb'))
sys.stdout.flush(); os._exit(0)
