"""build.py: runs of the all-bosses route as text files (.run), played and checked in the judge.

    build.py play <x.run> [out.txt]       plays it, prints the rooms, the goal flags and the clocks, writes the movie log (default mv/<x>.txt)
    build.py from <movie> <prefix> <out.run>   cuts a movie into rooms (prefix: result of recall.py + tab.py)
    build.py cmp <a.run> <b.run>          room by room, two played runs

A .run file: one block for every room he is in, in order:
    room 6.0 | who made it | note
    load R*3 .*200        buttons while the room loads (held against the clock from the moment the room number changes)
    play R*10 RB*3 ...    buttons from the first frame he can act until he leaves
The game decides how long a load takes, so blocks can be exchanged and what follows moves along by itself.
States of the judge at the room changes are kept in ab/cache, so only what changed is played again (needs the same addresses in every process: it restarts itself with setarch -R)."""
import sys,os,hashlib,zlib,ctypes
sys.path.insert(0,'/tmp/s')
if __name__=='__main__' and os.environ.get('NOASLR')!='1': os.environ['NOASLR']='1'; os.execvp('setarch',['setarch','-R',sys.executable]+sys.argv)
from jsnap import name,mask,load
CD='/tmp/s/cache/'
FL={0x10b:'Witch',0x105:'Scientist',0x103:'Snowman+heart',0x107:'Fire Dragon',0x101:'centipedes+heart',0x100:'Old Tree+heart',0x109:'Goblin',0x10c:'Judge'}
def rle(q):
    o=[]; 
    for x in q:
        if o and o[-1][0]==x: o[-1][1]+=1
        else: o.append([x,1])
    return ' '.join(name(x)+(f'*{n}' if n>1 else '') for x,n in o)
def unrle(t):
    o=[]
    for w in t.split(): a,_,n=w.partition('*'); o+=[mask(a)]*int(n or 1)
    return o
def read(path):
    B=[]; 
    for l in open(path):
        l=l.rstrip('\n')
        if l.startswith('room '): p=[z.strip() for z in l[5:].split('|')]+['','']; B.append(dict(room=p[0],who=p[1],note=p[2],load=[],play=[]))
        elif l.startswith('load '): B[-1]['load']=unrle(l[5:])
        elif l.startswith('play '): B[-1]['play']=unrle(l[5:])
    return B
def write(path,B,head=''):
    with open(path,'w') as f:
        for h in head.splitlines(): f.write('# '+h+'\n')
        for b in B: f.write(f"room {b['room']} | {b['who']} | {b.get('note','')}\nload {rle(b['load'])}\nplay {rle(b['play'])}\n")
def wmv(path,seq):
    C='UDLRsSYBXAlr'; open(path,'w').write('[Input]\n'+'\n'.join('|..|'+''.join(c if m>>i&1 else '.' for i,c in enumerate(C))+'|............|' for m in seq)+'\n[/Input]\n')
def hsh(seq): return hashlib.md5(b''.join(int(x).to_bytes(2,'little') for x in seq)).hexdigest()[:16]
def cpath(seq): return f'{CD}{len(seq)}.{hsh(seq)}.z'
def play(B,upto=None,quiet=False,keep=True):
    """-> dict(ok, rows [(room, enter, control, leave)], inputs, flags {addr: frame}, last, ending)"""
    from jsnap import jinit,jsave,jload,J,wram
    jinit(); w=wram(); seq=[]; rows=[]; flags={}; ok=True; msg=''; start=0; rm=lambda:f'{w[0x8a]:x}.{w[0x8b]:x}'
    KEY=[]; h=hashlib.md5()
    for b in B: h.update(repr((b['room'],b['load'],b['play'])).encode()); KEY.append(h.hexdigest()[:16])
    import pickle
    for i in range(min(len(B),upto or len(B))-1,0,-1):   # deepest known beginning
        f=f'{CD}b{KEY[i-1]}.pkl'
        if os.path.exists(f):
            d=pickle.load(open(f,'rb')); c=cpath(d['seq'])
            if os.path.exists(c): jload(ctypes.create_string_buffer(zlib.decompress(open(c,'rb').read()))); seq=d['seq']; rows=d['rows']; flags=d['flags']; start=i; break
    def fr(a):
        J.j_frame(a); seq.append(a)
        for k in FL:
            if k not in flags and w[k]==1: flags[k]=(len(seq),rm())
    for i in range(start,min(len(B),upto or len(B))):
        b=B[i]; ent=len(seq); n=0; last=i==len(B)-1
        if i and rm()!=b['room']: ok=False; msg=f'block {i}: expected {b["room"]}, is in {rm()} at {ent}'; break
        ld=b['load']; ctl=lambda:w[0x89]==0 and w[0x74]!=0xff and n>0
        if i==0: 
            for a in ld: fr(a)
        else:
            while not ctl() and n<600: fr(ld[n] if n<len(ld) else 0); n+=1
        c=len(seq); left=None
        for z,a in enumerate(b['play']+([0]*6 if not last else [])):
            fr(a)
            if rm()!=b['room'] and not last and (i or z>=len(b['play'])-1): left=len(seq); break
        rows.append((b['room'],ent,c,left))
        if last: break
        if left is None: ok=False; msg=f'block {i}: did not leave {b["room"]} by {len(seq)}: x {int(w[0x6e])|int(w[0x6f])<<8}+{int(w[0x9b])|int(w[0x9c])<<8} y {int(w[0x70])|int(w[0x71])<<8}+{int(w[0x9d])|int(w[0x9e])<<8} hearts {w[0xc3]} state {w[0x74]}'; break
        if keep and not os.path.exists(cpath(seq)): open(cpath(seq),'wb').write(zlib.compress(jsave().raw,1))
        if keep: pickle.dump(dict(seq=list(seq),rows=list(rows),flags=dict(flags)),open(f'{CD}b{KEY[i]}.pkl','wb'))
    la=max((j for j,a in enumerate(seq) if a),default=-1)+1; end=None; full=list(seq)
    if ok and len(rows)==len(B) and B[-1]['room']=='e.2':
        for j in range(3000):
            if w[0x12d]==5: end=len(full); break
            fr(0); full.append(0)
        ok=end is not None and len(flags)==len(FL) and w[0xc4]==5; msg='' if ok else f'ending {end}, flags {len(flags)}/8, most hearts {w[0xc4]}'
        seq=seq[:la]
    return dict(ok=ok,msg=msg,rows=rows,inputs=seq[:la] if end else seq,flags=flags,last=la,ending=end,hearts=int(w[0xc4]))
if __name__=='__main__':
    a=sys.argv; import pickle
    if a[1]=='from':
        M=load(a[2]); R=pickle.load(open(a[3]+'_rooms.pkl','rb')); B=[]; k=next(i for i,r in enumerate(R) if r[0]=='0.8')-1; B.append(dict(room='0.0',who=a[5] if len(a)>5 else 'theirs',note='title screen and first room',load=[],play=M[:R[k][3]]))
        for r,e,c,b,*_ in R[k+1:]:
            if r=='10.0': break
            B.append(dict(room=r,who=a[5] if len(a)>5 else 'theirs',note='',load=M[e:c],play=M[c:b]))
        write(a[4],B,f'cut from {a[2]}'); print(len(B),'blocks')
    if a[1]=='play':
        B=read(a[2]); r=play(B); n=os.path.basename(a[2])[:-4]; out=a[3] if len(a)>3 else f'/tmp/s/mv/{n}.txt'; wmv(out,r['inputs']); pickle.dump(r,open(f'/tmp/s/{n}.res','wb'))
        print(('OK' if r['ok'] else 'NOT COMPLETE: '+r['msg']),'| last button',r['last'],'| ending',r['ending'],'| rooms',len(r['rows']),'of',len(B)); print('flags',' '.join(f'${k:04x} {FL[k]} {v[0]} in {v[1]}' for k,v in sorted(r['flags'].items(),key=lambda z:z[1])))
    if a[1]=='cmp':
        x,y=[pickle.load(open(f'/tmp/s/{os.path.basename(q)[:-4]}.res','rb'))['rows'] for q in a[2:4]]; import difflib
        for t,i1,i2,j1,j2 in difflib.SequenceMatcher(None,[r[0] for r in x],[r[0] for r in y],autojunk=False).get_opcodes():
            if t!='equal': print(t,[r[0] for r in x[i1:i2]],[r[0] for r in y[j1:j2]]); continue
            for p,q in zip(x[i1:i2],y[j1:j2]):
                d=((p[3] or 0)-p[2])-((q[3] or 0)-q[2]); l=(p[2]-p[1])-(q[2]-q[1])
                if d or l: print(f'{p[0]}: {(p[3] or 0)-p[2]} / {(q[3] or 0)-q[2]} frames, load {p[2]-p[1]} / {q[2]-q[1]}, second leaves {(p[3] or 0)-(q[3] or 0)} earlier')
    sys.stdout.flush(); os._exit(0)
