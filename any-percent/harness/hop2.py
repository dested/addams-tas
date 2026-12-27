"""hop2.py <mv> <control> <pkl:idx> <t0 from> <t0 to> <tag> <procs>: c.5: every plain way to jump off the enemy in the shaft; keeps those that start the second fall (y > 1400)"""
import pickle,multiprocessing as mp; from legs import *; from st import snap
mv,c=sys.argv[1],int(sys.argv[2]); nm,ix=sys.argv[3].split(':'); a,b=int(sys.argv[4]),int(sys.argv[5]); tag=sys.argv[6]; pr=int(sys.argv[7])
q=[int(x) for x in pickle.load(open(f'out/{nm}.pkl','rb'))[int(ix)][1]]; F.f_load(snap(mv,[c])[c]); F.f_dead(); S={}
for i,x in enumerate(q):
    if a<=i<=b: S[i]=csave()
    F.f_frame(x)
L,R,N,B=mask('L'),mask('R'),0,mask('B')
def work(w):
    out=[]; mn={}
    for t0 in range(a,b+1):
        if t0%pr!=w: continue
        for d1 in (L,N,R):
          for n1a in (0,2,4,7):
            for d1b in (L,N,R):
              if n1a==0 and d1b!=d1: continue
              cload(S[t0]); F.f_dead(); p1=[d1]*n1a
              for x in p1: F.f_frame(x)
              for n1 in range(0,20):
                s1=csave()
                for d2 in (L,N,R):
                    cload(s1); F.f_dead(); F.f_frame(d2|B); g=feat()
                    if g[3]>-3: continue   # no jump: nothing under him
                    p2=p1+[d2|B]
                    for h in range(1,11):
                        s2=csave()
                        if h>=3:
                          for d3 in (L,N,R):
                            cload(s2); F.f_dead(); m=9999
                            for k in range(34):
                                F.f_frame(d3); g=feat(); m=min(m,int(g[15]))
                                if g[1]>1400: out.append((t0+len(p2)+k+1,t0,tuple(p2)+(d3,)*(k+1),int(g[1]),int(g[2]))); break
                                if fram[0x5e] or g[15]>1090: break
                            mn[m]=mn.get(m,0)+1
                          cload(s2); F.f_dead()
                        F.f_frame(d2|B); p2=p2+[d2|B]
                cload(s1); F.f_dead(); F.f_frame(d1b); p1=p1+[d1b]
    return out,mn
with mp.get_context('fork').Pool(pr) as P: o=P.map(work,range(pr),chunksize=1)
r=sorted(z for x,_ in o for z in x); M={}
for _,m in o:
    for k,v in m.items(): M[k]=M.get(k,0)+v
print(len(r),'ways; earliest',[(z[0],z[1],z[3],z[4]) for z in r[:6]],'lowest heights',sorted(M.items())[:12]); pickle.dump(r,open(f'out/hop2_{tag}.pkl','wb')); sys.stdout.flush(); os._exit(0)
