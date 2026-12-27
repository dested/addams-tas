"""loop.py <mv> <control> <next hex> <tag> <pkl name> <idx> <max rounds> <W> [seeds per round, default 4] [procs each, 2]: polishing rounds; each starts from the best input so far, stops after 2 rounds without gain"""
import subprocess,sys,pickle,os,time
sys.path.insert(0,'/tmp/s'); import numpy as np
a=sys.argv; mv,c,nx,tag,nm,ix,mr,W=a[1],a[2],a[3],a[4],a[5],int(a[6]),int(a[7]),a[8]; ns=int(a[9]) if len(a)>9 else 4; pp=a[10] if len(a)>10 else '2'; py='/tmp/s/venv/bin/python'
def val(z):
    g=z[2]; return len(z[1])+sum(float(g[31+k])*(1-k/g[11]) for k in (1,2,3) if abs(g[2])<=k<g[11])
d=pickle.load(open(f'out/{nm}.pkl','rb')); best=(val(d[ix]),nm,ix); sd=0; dry=0
for r in range(mr):
    ss=list(range(sd,sd+ns)); sd+=ns; t=time.time()
    ps=[subprocess.Popen(f'timeout 200 {py} rb.py {mv} {c} {nx} {s} {W} {pp} {tag}r{r} pkl:{best[1]}:{best[2]} 1',shell=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL) for s in ss]; [p.wait() for p in ps]; new=best
    for s in ss:
        f=f'out/rb_{tag}r{r}_{s}.pkl'
        if os.path.exists(f) and os.path.getmtime(f)>t:
            D=pickle.load(open(f,'rb')); i=min(range(len(D)),key=lambda i:val(D[i])); new=min(new,(val(D[i]),f[4:-4],i))
    dry=0 if new[0]<best[0]-0.2 else dry+1; best=new; D=pickle.load(open(f'out/{best[1]}.pkl','rb')); z=D[best[2]]; pickle.dump([z],open(f'out/best_{tag}.pkl','wb'))
    print(f'{tag} round {r}: value {best[0]:.1f}, {len(z[1])} frames ({best[1]}#{best[2]}) {time.time()-t:.0f}s',flush=True)
    if dry>=2: break
