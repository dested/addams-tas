"""resync.py <in.run> <out.run> <reference.run> [seconds per try 45] [procs 2] [who]: plays; where a room no longer works, repairs it (fix.py) from the reference run's own path through that room, and goes on"""
import sys,os,subprocess,pickle,time
sys.path[:0]=['/tmp/s','/tmp/s']; import build as Bd
a=sys.argv; cur=a[1]; out=a[2]; ref=a[3]; sec=a[4] if len(a)>4 else '45'; pr=a[5] if len(a)>5 else '2'; who=a[6] if len(a)>6 else 'opus'; py=sys.executable
def play(p): 
    o=subprocess.run([py,'build.py','play',p],capture_output=True,text=True).stdout.strip().splitlines(); n=os.path.basename(p)[:-4]; return pickle.load(open(f'{n}.res','rb')),o
rr,_=play(ref); RB=Bd.read(ref); B=Bd.read(cur); Bd.write(out,B); tried={}; t0=time.time(); rn=os.path.basename(ref)[:-4]; on=os.path.basename(out)[:-4]
idx={}; cnt={}
for i,b in enumerate(RB): cnt[b['room']]=cnt.get(b['room'],0)+1; idx[(b['room'],cnt[b['room']])]=i
while True:
    r,o=play(out)
    if r['ok']: print('COMPLETE',o,flush=True); break
    k=len(r['rows'])-1; B=Bd.read(out); room=B[k]['room']; nth=sum(b['room']==room for b in B[:k+1]); j=idx.get((room,nth)); ctl=r['rows'][k][2]; nx=B[k+1]['room'] if k+1<len(B) else None
    print(f'{time.time()-t0:.0f}s block {k} {room}: {r["msg"][:110]}',flush=True)
    if j is None or nx is None or tried.get(k,0)>2: print('stuck'); break
    tried[k]=tried.get(k,0)+1; _,_,c,l=rr['rows'][j]; tr=0
    e=dict(os.environ); 
    if tried[k]==2: e['YW']='0.5'
    p=subprocess.run([py,'fix.py',f'mv/{on}.txt',str(ctl),f'mv/{rn}.txt:{c}:{l}',nx.replace('.',''),'0',str(int(sec)*tried[k]),pr,f'rs{k}','60'],capture_output=True,text=True,env=e); print('  ',p.stdout.strip()[:240],flush=True)
    f=f'out/fix_rs{k}.pkl'
    if os.path.exists(f) and os.path.getmtime(f)>t0:
        d=pickle.load(open(f,'rb'))
        if tried[k]<=len(d)+3: B[k].update(play=list(d[min(tried[k]-1,len(d)-1)][1]),who=B[k]['who'].split(' +')[0]+f' + {who}',note=(B[k].get('note') or '')+' re-timed'); Bd.write(out,B)
sys.stdout.flush(); os._exit(0)
