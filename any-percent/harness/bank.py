"""bank.py <mv> <control> <room> <next hex> <tag>: tries every input known for this room (theirs, all earlier runs and searches) from this entry state"""
from plan import theirs; import pickle,glob; from ref import *; from st import snap
mv,c,room,tgt,tag=sys.argv[1],int(sys.argv[2]),sys.argv[3],int(sys.argv[4],16),sys.argv[5]
B={}; import os; TRIG=int(os.environ.get('TRIG','0'))
for p in theirs()[1]:
    if p['room']==room: B[tuple(p['inp'])]='theirs'
for f in glob.glob('out/*.pkl'):
    try: d=pickle.load(open(f,'rb'))
    except Exception: continue
    if isinstance(d,tuple) and len(d)==3 and isinstance(d[1],list):
        for p in d[1]:
            if isinstance(p,dict) and p.get('room')==room and len(p.get('inp') or ())>20: B.setdefault(tuple(p['inp']),f)
    elif isinstance(d,list) and (f'_{room[0]}{room[2]}_' in f or f'{room[0]}{room[2]}_' in f):
        for z in d[:40]:
            try: B.setdefault(tuple(int(q) for q in z[1]),f)
            except Exception: pass
s=snap(mv,[c])[c]; out=[]; F.f_load(s); cap=int(fram[0x84])
for q,f in B.items():
    F.f_load(s); F.f_dead(); r0=int(fram[0x8a])<<4|int(fram[0x8b])
    for j,x in enumerate(q+(0,)*3):
        F.f_frame(x); rm=int(fram[0x8a])<<4|int(fram[0x8b])
        if fram[0x89] or rm!=r0:
            g=feat()
            if rm==tgt and g[11]>=cap and (not TRIG or fram[0x89]==TRIG): out.append((j+1,(q+(0,)*3)[:j+1],g.copy(),f))
            break
        if fram[0x74]==15 or fram[0x5e]: break
out.sort(key=lambda z:z[0]); print(f'{tag} bank: {len(B)} inputs, {len(out)} work',[(z[0],z[2][[32,33,34]].tolist(),z[3]) for z in out[:3]]); pickle.dump([z[:3] for z in out],open(f'out/bank_{tag}.pkl','wb')); sys.stdout.flush(); os._exit(0)
