"""hopen.py: all simple hops (left a frames, then right; jump pressed at frame j for h frames) from every arrival on the floor of row 73"""
import pickle, multiprocessing as mp; from legs import *
fr=5564; s=snap('/w/lab/new/any.bk2',[fr])[fr]; mk=pickle.load(open('out/entryb_5564_0.pkl','rb')); mk=[z for z in mk if z[2][0]<=200]; mk.sort(key=lambda z:z[0]+max(0,z[2][0]-170)/8); print(len(mk)) if __name__=='__main__' else None
def val(f,T): return T+max(0,210-f[0])/4+float(lost(f[None])[0])
def work(w):
    F.f_load(s); res=[]; t=time.time(); L_,R_,B_=mask('L'),mask('R'),mask('B')
    for i in range(w,len(mk),7):
        T,q,f=mk[i]
        if T>47: continue
        F.f_load(s); F.f_dead(); [F.f_frame(a) for a in q]; st=csave(); F.f_dead()
        for a in range(0,34,1):
            for j in range(0,30,1):
                for h in (6,):
                    if time.time()-t>75: return res
                    cload(st); F.f_dead(); seq=[]; ok=None
                    for n in range(62):
                        b=(L_ if n<a else R_)|(B_ if j<=n<j+h else 0); F.f_frame(b); seq.append(b); g=feat(); y=g[1]
                        if g[4]==15 or y>1910 or g[21]: break
                        if y<1130 and g[4]==2 and g[3]>=0 and 8<(g[15]&255)<250: break
                        if 1840<=y<=1904 and g[4]==0 and g[28]!=2: ok=g.copy(); break
                    if ok is not None: res.append((val(ok,T+len(seq)),T+len(seq),tuple(q)+tuple(seq),ok))
    return res
if __name__=='__main__':
    with mp.Pool(7) as p: r=sum(p.map(work,range(7)),[])
    r.sort(key=lambda z:z[0]); print(len(r)); [print(round(v,1),T,f[[0,1,2,31,15]].tolist()) for v,T,q,f in r[:8]]; pickle.dump(r[:2000],open('out/hopen.pkl','wb')); sys.stdout.flush(); os._exit(0)
