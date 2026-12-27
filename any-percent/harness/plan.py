"""plan.py: a run as a list of rooms (inputs from the first frame in control to the door), played in the judge. Loads are filled with nothing pressed.
theirs() cuts their movie into that form. play(P) -> report, full input list, low memory per frame."""
from jsnap import *; from table import NM; import pickle, time
LO=np.load('/tmp/s/out/any.lo.npy',mmap_mode='r'); M=load('/w/lab/new/any.bk2')
def theirs():
    from table import splits
    sp=splits(LO,len(M)); out=[]
    for k,a,c,b in sp[1:]:                       # the first entry is the title's leftovers
        c=c or a; out.append(dict(room=k,inp=tuple(M[c:(b if b else len(M))]),src='theirs',pre=tuple(M[a:c]),enter=a,control=c,leave=b))
    out=out[1:]; return M[:out[0]['enter']],out                      # everything up to entering the first room, then rooms
def play(head,P,start=None,stop=None,verbose=True,full=None,extra=0):
    """plays; returns dict(frames, rows=[(room, enter, control, leave)], ok, ending)"""
    w=wram(); rows=[]; seq=[]; 
    def fr(a): J.j_frame(a); seq.append(a)
    rm=lambda:f'{w[0x8a]:x}.{w[0x8b]:x}'
    ctl=lambda:w[0x89]==0 and w[0xb4]==1 and w[0x5e]==0
    for a in head: fr(a)
    ok=True
    for i,p in enumerate(P):
        ent=len(seq); n=0
        if rm()!=p['room']: print(f'expected {p["room"]}, is in {rm()} at {ent}'); ok=False; break
        pre=p.get('pre',())
        while not ctl() and n<400: fr(pre[n] if n<len(pre) else 0); n+=1
        if n>=400: print('no control in',p['room']); ok=False; break
        c=len(seq); last=i==len(P)-1; left=None
        for a in p['inp']:
            if w[0x5e] or w[0x74]==15 and not last: print(f'died in {p["room"]} at {len(seq)}'); ok=False; break
            fr(a)
            if rm()!=p['room'] and not last: left=len(seq); break
        rows.append((p['room'],ent,c,left))
        if last: break
        if left is None and ok:
            for _ in range(3):
                fr(0)
                if rm()!=p['room']: left=len(seq); rows[-1]=(p['room'],ent,c,left); break
        if left is None: print(f'did not leave {p["room"]}: x {int(w[0x6e])|int(w[0x6f])<<8}+{w[0x9b]} y {int(w[0x70])|int(w[0x71])<<8} at {len(seq)}'); ok=False; break
    last=max(j for j,a in enumerate(seq) if a)+1 if P[-1]['room']=='e.2' else len(seq); end=None
    if ok and P[-1]['room']=='e.2' and len(P[-1]['inp'])>20:
        for j in range(3000):
            if w[0x12d]==5: end=len(seq); break
            J.j_frame(0); seq.append(0)
        ok=end is not None
    else: ok=ok
    return dict(ok=ok,rows=rows,inputs=seq[:last],a=last,b=end)
def report(r,ref=None):
    for q,(k,e,c,l) in enumerate(r['rows']): print(f'{k} {NM.get(k,"?"):17s} enter {e:6d} control {c:6d} leave {l}',end=''); print('' if ref is None else f'   {(l or 0)-(ref[q].get("leave") or 0):+d}')
    print('ok' if r['ok'] else 'NOT OK','last button',r['a'],'ending',r['b'],flush=True)
if __name__=='__main__':
    jinit(); h,P=theirs(); t=time.time(); r=play(h,P); report(r,P); print(f'{time.time()-t:.0f}s'); sys.stdout.flush() if 'sys' in globals() else None; os._exit(0)
