"""hand.py <mv> <control> <pool pkls,> <room2 ref mv:c:e | pkl:name:idx,...> <next hex> <trig>: every end of this room x every known input of the next; entry of next room by running the load in the fast engine"""
from legs import *; from ref import load; from st import snap; import pickle,ctypes
mv,c,pools,refs,tgt,trig=sys.argv[1],int(sys.argv[2]),sys.argv[3].split(','),sys.argv[4].split(','),int(sys.argv[5],16),int(sys.argv[6])
Q=[]
for r in refs:
    a,b,e=r.split(':')
    if a=='pkl': Q+= [(f'{b}#{i}',[int(x) for x in z[1]]) for i,z in enumerate(pickle.load(open(f'out/{b}.pkl','rb'))) if i<int(e)]
    else: q=load(a)[int(b):int(e)]; Q.append((r,q+[0]*(int(e)-int(b)-len(q))))
s=snap(mv,[c])[c]; seen={}; res=[]; ok=[]; buf=np.zeros(F.f_size(),np.uint8); vp=buf.ctypes.data_as(ctypes.c_void_p); F.f_save.argtypes=[ctypes.c_void_p]
for p in pools:
    for i,z in enumerate(pickle.load(open(f'out/{p}.pkl','rb'))):
        F.f_load(s); F.f_dead()
        for x in z[1]: F.f_frame(int(x))
        n=len(z[1]); k=0
        while (fram[0x89] or k<30) and k<130: F.f_frame(0); k+=1
        key=bytes(fram[:0xd0]); 
        if key in seen: continue
        seen[key]=1; s2=np.zeros(F.f_size(),np.uint8) if hasattr(F,'f_size') else None
        res.append((n,k,p,i,int(fram[0x0a]),[int(fram[j]) for j in (4,6,8)])); F.f_save(vp); room=int(fram[0x8a])<<4|int(fram[0x8b])
        for nm,q in Q:
            for w in (0,1,2):
                F.f_load(vp); F.f_dead()
                for j,x in enumerate([0]*w+q+[0,0]):
                    F.f_frame(x); rm=int(fram[0x8a])<<4|int(fram[0x8b])
                    if fram[0x5e] or fram[0x74]==15: break
                    if fram[0x89]:
                        if rm==tgt and fram[0x89]==trig: ok.append((n+k+j+1,n,k,j+1,w,p,i,nm))
                        break
ok.sort(); print(len(res),'ends;',len(ok),'work',*ok[:12],sep='\n'); pickle.dump(ok,open('out/hand_ok.pk','wb'))
from collections import Counter
print(Counter((r[0],r[1],r[4],tuple(r[5])) for r in res).most_common(3))
sys.stdout.flush(); os._exit(0)
