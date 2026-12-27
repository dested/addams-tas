"""hot.py <frame> <maxf> <tmax> <k> <cap> <seed> [target]: only states whose chain is alive (screen height mod 256 within -16..15)"""
import pickle; from explore import *; from st import snap
fr,maxf,tm,k,cap,seed=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6]); s=snap('/w/lab/new/any.bk2',[fr]); X=Explorer(cap,12,4); A=[mask(a) for a in ('R','L','.','LR','LB','B','D','l','r')]
F.f_load(s[fr]); c0=int(fram[0x84]); out=X.run(s[fr],A,maxf=maxf,k=k,tmax=tm,seed=seed,prune=lambda f:(f[:,11]<c0)|((((f[:,15]+16)&255)>=32)&(f[:,1]<96*16)))
rows={}; [rows.setdefault(q&0xfff,{}).__setitem__(q>>12,X.hotf[q][0]) for q in X.hotf]
for r in sorted(rows):
    if r<4000: print(r,' '.join(f'{c}:{t}' for c,t in sorted(rows[r].items())))
print(sorted({o[1] for o in out}),[(len(o[2]),o[1]) for o in out[:3]]); pickle.dump((out,X.hotf),open(f'out/hot_{fr}_{seed}.pkl','wb')); sys.stdout.flush(); os._exit(0)
