"""try.py <mv> <control> <next hex> <trig 0/1/2> <pool,...|mv:c:e> [n]: which known inputs work from this entry state, as they are or a frame or two later"""
from legs import *; from ref import load; from st import snap; import pickle
mv,c,tgt,trig=sys.argv[1],int(sys.argv[2]),int(sys.argv[3],16),int(sys.argv[4]); N=int(sys.argv[6]) if len(sys.argv)>6 else 40; Q=[]
for r in sys.argv[5].split(','):
    if ':' in r: a,b,e=r.split(':'); q=load(a)[int(b):int(e)]; Q.append((r,q+[0]*(int(e)-int(b)-len(q))))
    else: Q+=[(f'{r}#{i}',[int(x) for x in z[1]]) for i,z in enumerate(pickle.load(open(f'out/{r}.pkl','rb'))) if i<N]
s=snap(mv,[c])[c]; F.f_load(s); print('start',feat()[[0,1,2,31,32,33,34,11,12]].tolist(),'brake',fram[0x0a]); ok=[]; seen={}
for nm,q in Q:
    for w in range(4):
        F.f_load(s); F.f_dead(); r0=int(fram[0x8a])<<4|int(fram[0x8b]); p=[0]*w+q+[0,0]; res='open'
        for j,x in enumerate(p):
            F.f_frame(x); rm=int(fram[0x8a])<<4|int(fram[0x8b])
            if fram[0x5e] or fram[0x74]==15: res=f'dies at {j}'; break
            if fram[0x89] or rm!=r0:
                if rm==tgt and trig in (0,fram[0x89]): ok.append((j+1,tuple(p[:j+1]),feat().copy(),nm,w)); res='ok'
                else: res=f'door to {rm:x} type {fram[0x89]}'
                break
        else: g=feat(); res=f'stays at ({g[0]},{g[1]})'
        seen[res]=seen.get(res,0)+1
ok.sort(key=lambda z:z[0]); print(len(ok),'work',[(z[0],z[3],z[4]) for z in ok[:4]],sorted(seen.items(),key=lambda z:-z[1])[:4]); pickle.dump([(z[0],z[1],z[2]) for z in ok],open('out/try_ok.pkl','wb')); sys.stdout.flush(); os._exit(0)
