"""stg.py <mv> <control> <pool|-> <target> <goal x> <tag> [steps per stage 110] [W 900] [stages 9] [seeds 6]: sched.py in stages; the best two beams of a stage are carried on, with new seeds"""
import subprocess,sys,pickle,os,time
a=sys.argv; mv,c,pool,tgt,gx,tag=a[1:7]; n=int(a[7]) if len(a)>7 else 110; W=int(a[8]) if len(a)>8 else 900; ns=int(a[9]) if len(a)>9 else 9; k=int(a[10]) if len(a)>10 else 6; py='/tmp/s/venv/bin/python'; prev=os.environ['START'].split(',') if 'START' in os.environ else [None]; sd=int(os.environ.get('SD0','0')); t0=time.time(); done=[]
def val(z):
    g=z[2]; return len(z[1])-min(int(g[2]),1)*1.0+sum(float(g[31+j])*(1-j/g[11]) for j in (1,2,3))*0.3
for s in range(ns):
    ps=[]
    for i in range(k):
        while sum(h.poll() is None for _,_,h in ps)>=int(os.environ.get('CC','2')): time.sleep(0.2)
        e=dict(os.environ,SAVE=f'out/g_{tag}{s}',PYTHONUNBUFFERED='1'); p=prev[i%len(prev)]
        if p: e['RESUME']=p
        ps.append((sd,p,subprocess.Popen(['nice','-n','10','timeout','400',py,'sched.py',mv,c,pool,tgt,gx,str(sd),'1',f'{tag}s{s}',f'{n}:1:{W if i%3 else W*3//2}'],env=e,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,text=True))); sd+=1
    r=[]
    for q,p,h in ps:
        o=h.communicate()[0]; f=f'out/g_{tag}{s}_{q}.pkl'; g=f'out/sch_{tag}s{s}_{q}.pkl'
        if os.path.exists(g) and os.path.getmtime(g)>t0: D=pickle.load(open(g,'rb')); D.sort(key=val); done.append((val(D[0]),len(D[0][1]),g[4:-4],D[0][3])); pickle.dump(D,open(g,'wb'))
        elif os.path.exists(f) and 'total' in o: r.append((float(o.split('total')[1].split()[0]),f))
    for p in prev:
        if s and p and os.path.exists(p): os.remove(p)
    r.sort(); print(f'{tag} stage {s} t {(s+1)*n}:',' '.join(f'{x[0]:.1f}' for x in r),'done' if done else '',f'{time.time()-t0:.0f}s',flush=True); prev=[x[1] for x in r[:2]]
    for x in r[2:]: os.remove(x[1])
    if done: break
    if not r: print('died'); break
done.sort(); print(tag,'best',done[:3],flush=True)
if done: D=pickle.load(open(f'out/{done[0][2]}.pkl','rb')); pickle.dump(D,open(f'out/stg_{tag}.pkl','wb'))
