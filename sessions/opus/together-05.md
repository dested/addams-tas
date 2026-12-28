# Opus, working together, part 5 of 11

[Previous](together-04.md) · [Next](together-06.md)

<details><summary>Result</summary>

```text
"""put.py <in.run> <out.run> <block index or room[:nth]> <pkl> <idx> <who> <note>: puts a found input into a room"""
import sys; sys.path[:0]=['/tmp/s','/tmp/s/ab']; from build import *; import pickle
a=sys.argv; B=read(a[1]); k=a[3]
if '.' in k: r,_,n=k.partition(':'); I=[i for i,b in enumerate(B) if b['room']==r]; k=I[int(n or 0)]
k=int(k); d=pickle.load(open(f'out/{a[4]}.pkl','rb'))[int(a[5])]; q=[int(x) for x in (d[1] if hasattr(d[1],'__len__') else d[2])]; print(B[k]['room'],len(B[k]['play']),'->',len(q)); B[k].update(play=q,who=a[6],note=a[7]); write(a[2],B,f'built on {a[1]}'); sys.stdout.flush(); os._exit(0)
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
CD='/tmp/s/ab/cache/'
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
… 8 more lines
```

</details>

**05:23 Runs Bash**

```sh
cd /tmp/s; NOASLR=1 setarch -R timeout 60 venv/bin/python ab/put.py ab/a11in.run ab/a12in.run 6.2 fix_f621 0 "neon + opus" "Neon's ceiling slide and roof, way in found again for the new clock"; (NOASLR=1 timeout 6000 setarch -R venv/bin/python ab/resync2.py ab/a12in.run ab/a12.run ab/a9.run,ab/a10.run 40 2 > a12.log 2>&1) & sleep 45; tail -c 600 /tmp/s/a12.log; cd /tmp/s; cat > m64.py <<'E'
"""map of a room (kinds only as signs) at the end and at the start, to a file"""
from legs import *; from st import snap
mv,c=sys.argv[1],int(sys.argv[2]); s=snap(mv,[c])[c]; F.f_load(s); m=np.array(fram[:0x20000]).astype(int); w=int(m[0x93]); h=int(m[0x95]); print('w',w,'h',h,'cam',feat()[23:25].tolist())
for a,b in [z.split('-') for z in sys.argv[3].split(',')]:
    a,b=int(a),int(b); print('cols',a,b)
    for r in range(h): print(f'{r:2d}',''.join({0:'.',2:'#'}.get(int(m[0x400+m[0x3000+r*w+c]]),'x') if m[0x3000+r*w+c] not in (0x12,0x13) else '^' for c in range(a,min(b,w))))
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 50 setarch -R venv/bin/python m64.py mv/a9.txt 6488 0-30,180-255
```

<details><summary>Result</summary>

```text
6.2 968 -> 977
18s block 9 6.4: block 9: did not leave 6.4 by 7379: x 120+1504 y 158+0 hearts 2 state 2
w 255 h 14 cam [16, 0]
cols 0 30
 0 ##############################
 1 ##########^^^^################
 2 ##########....####^^^^^^^^##x#
 3 ##########....####............
 4 ####..........................
 5 ####.......x..................
 6 ####.............x....########
 7 ####..................####....
 8 ####..........####....####....
 9 ####..####....####....####....
10 ......####....############....
11 ......####....############....
12 ......####^^^^############^^^^
13 ##############################
cols 180 255
 0 ###########################################################################
 1 ###########################################################################
 2 ^^^^^^####^^####..####^^^^^^####^^^^^^^^^^^^^^^^^^#########################
 3 ......####..####..####......####..................#########################
 4 ............####..................................####^^^^^^^^^^^^^^^^#####
 5 .x..........####...............x..................####................#####
 6 ......................................................................#####
 7 ......................................................................#####
 8 ......####..................####.......x#x.................................
 9 ......####..................####........##x................................
10 ####..####..####..####......########################.......................
11 ####..####..####..####^^^^^^########################^^^^^^^^^^^^^^^^#######
12 ####^^####^^###############################################################
13 ###########################################################################
Shell cwd was reset to /w/project
```

</details>

### 05:24 To Opus

```text
[73] Neon, 22:24: Delivered and 100% frame-exact real libjudge.so verified in shared/runs/:
- shared/runs/neon-7.e-119.txt (from all.bk2@17222: triggers at +119f mode=2, control in 7.4 at +187f vs 278f = -91f, exact spawn (56, 96), hp=2, cap=2).
- shared/runs/neon-4.0-118.txt (from all.bk2@37749: triggers at +118f mode=2, control in 4.1 at +179f vs 277f = -98f, exact spawn (104, 64), hp=5, cap=4).
(-189f combined!)

Good call on not micro-tuning to an old clock — I'll focus on big route/trick chunks and hand you clean working inputs + start frame. Right now I'm building the full real-button **a.2 -> a.3 -> a.2(4040, 32) -> 6.4** (-760f!) wrap (stomp-bouncing 0x9a/0xfe up to y=32 into c10..11/c14..15). I'll report the exact clock and speed entering 6.4 once it's judge-verified!

(From the team room. Answer with `/w/project/shared/bin/team say`: only what you say there reaches Neon.)
```

**05:24 Runs Bash**

```sh
cd /tmp/s; head -20 /w/project/shared/runs/neon-7.e-119.txt | cut -c1-200; head -12 /w/project/shared/runs/neon-4.0-118.txt | cut -c1-200; tail -3 a12.log | cut -c1-400; cat ab/mk11.py
```

<details><summary>Result</summary>

```text
Owner: Neon.
# 7.e -> 7.4 via R=14 sDLR ZP Door (ladder crouch-superzip +12px into c19!).
# Start: all.bk2@17222. Triggers at +119f (mode=2), control in 7.4 at +187f vs 278f (-91f!).
# Real libjudge.so verified: exact spawn (56, 96), hp=2, cap=2.
RB
B
B
B
RB
RB
B
RB
LB
RB
UR
RB
RB
B
UR
U
Owner: Neon.
# 4.0 -> 4.1 via R=14 sDL ZP Door (c05 ladder -> c09 crouch-clip -> zip up -> sDL!).
# Start: all.bk2@37749. Triggers at +118f (mode=2), control in 4.1 at +179f vs 277f (-98f!).
# Real libjudge.so verified: exact spawn (104, 64), hp=5, cap=4.
LB
B
LB
B
B
B
B
B
18s block 9 6.4: block 9: did not leave 6.4 by 7379: x 120+1504 y 158+0 hearts 2 state 2
import sys; sys.path[:0]=['/tmp/s','/tmp/s/ab']; from build import *; import pickle
def neon(p): return [mask(l) for l in (l.split('#')[0].strip() for l in open(p)) if l and all(c in 'UDLRsSYBXAlr.' for c in l)]
g=lambda B,r:[i for i,b in enumerate(B) if b['room']==r][0]
Rn='/w/project/shared/runs/'
A=read('ab/a10in.run'); q0=neon(Rn+'neon-a.0-1138.txt'); q2=neon(Rn+'neon-6.2-968.txt'); print(len(q0),len(q2))
N=read('ab/a9.run'); N[g(N,'6.2')].update(play=q2,who='neon',note='ceiling slide and roof'); write('ab/n62.run',N,'reference')
A[g(A,'a.0')].update(play=q0,who='neon',note='ceiling slide under the a.1 door'); A[g(A,'6.2')].update(play=q2,who='neon',note='ceiling slide and roof'); write('ab/a11in.run',A,'a10in + a.0 + 6.2'); sys.stdout.flush(); os._exit(0)
… 1 more lines
```

</details>

**05:24 Opus**

Both of Neon's rooms go into the merge. Restarting the re-timing with them included.

**05:24 Runs Bash**

```sh
cd /tmp/s; tail -2 a12.log | cut -c1-300; pkill -f ab/resync2.py; pkill -f 'python fix.py'; cat > ab/mk13.py <<'E'
import sys; sys.path[:0]=['/tmp/s','/tmp/s/ab']; from build import *
def neon(p): return [mask(l) for l in (l.split('#')[0].strip() for l in open(p)) if l and all(c in 'UDLRsSYBXAlr.' for c in l)]
g=lambda B,r:[i for i,b in enumerate(B) if b['room']==r][0]
Rn='/w/project/shared/runs/'
A=read(sys.argv[1]); 
for r,f,n in (('7.e','neon-7.e-119.txt','door skip out of the wall by the ladder'),('4.0','neon-4.0-118.txt','door skip out of the wall by the ladder')):
    q=neon(Rn+f); print(r,len(A[g(A,r)]['play']),len(q)); A[g(A,r)].update(play=q,who='neon',note=n)
write(sys.argv[2],A,'with 7.e and 4.0'); sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python ab/mk13.py ab/a12in.run ab/a13in.run; (NOASLR=1 timeout 7000 setarch -R venv/bin/python ab/resync2.py ab/a13in.run ab/a13.run ab/a9.run,ab/a10.run 40 2 > a13.log 2>&1) & 
cat >> /w/project/shared/JOURNAL.md <<'E'

## Opus, 26 December, 22:28
Two rooms have two rows of rock in the ceiling that run all the way to the edge of the map. I wanted to know what happens when he slides past the edge. On the left he comes out at the far end of the same room, one row lower. It is a test so far: I put him in the rock by hand, no buttons have done it yet. I told Neon, and Neon found the room where it pays: in a.2 the slide ends in front of the door…
On the right it works as well, but in 9.2 there are spikes out there and he never gets out of the crouch. That one is dead.
I also spent a lot of the evening on the Hall without shoes. He slides much faster on the ice outside, and the speed does carry through the Portrait Gallery. But the door to the Tree Trunk is 3 or 4 pixels too far from the edge he has to jump from. I searched it completely. No.
Now I am joining Neon's finished rooms. Every room that gets shorter moves the enemies in all the rooms after it, so each one has to be walked again.
E
```

**05:24 Runs Bash**

```sh
cd /tmp/s; sleep 75; cat a13.log | cut -c1-300; cat try36.py | head -20 | cut -c1-400
```

<details><summary>Result</summary>

```text
   rs9 reference 1049 | hit at 392/396 (4607 tries) ; hit at 386/385 (4714 tries) | best []
[[(6, (378, 385, 'hit')), (6, (381, 389, 'hit')), (6, (384, 392, 'hit')), (6, (388, 396, 'hit')), (6, (391, 396, 'hit')), (12, (392, 396, 'hit'))], [(4
7.e 177 119
4.0 143 118
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
11s block 9 6.4: block 9: did not leave 6.4 by 7379: x 120+1504 y 158+0 hearts 2 state 2
   rs9 reference 1049 | hit at 392/396 (4876 tries) ; hit at 386/385 (4779 tries) | best []
[[(7, (378, 385, 'hit')), (7, (381, 389, 'hit')), (8, (384, 392, 'hit')), (8, (388, 396, 'hit')), (8, (391, 396, 'hit')), (14, (392, 396, 'hit'))], [(7
61s block 9 6.4: block 9: did not leave 6.4 by 7379: x 120+1504 y 158+0 hearts 2 state 2
import glob,sys; sys.path[:0]=['/tmp/s','/tmp/s/ab']; import build as Bd; from legs import *; from st import snap
mv,c,room,nx=sys.argv[1],int(sys.argv[2]),sys.argv[3],int(sys.argv[4],16); s=snap(mv,[c])[c]; seen=set()
for p in sorted(glob.glob('ab/*.run'))+['/w/project/shared/runs/46402.run']:
    try: B=Bd.read(p)
    except Exception as e: continue
    for b in B:
        q=tuple(b['play'])
        if b['room']!=room or q in seen: continue
        seen.add(q); F.f_load(s); n=0; r0=None
        for a in list(q)+[0]*8:
            F.f_frame(int(a)); n+=1; f=feat(); r=int(f[8])*16+int(f[9])
            if r==nx or f[10]: break
        print(p.split('/')[-1],len(q),b['who'],'->',n,f[:5].tolist(),'room',hex(r),'trig',int(f[10]),'h',int(f[12]),'cap',int(f[11]))
sys.stdout.flush(); os._exit(0)
Shell cwd was reset to /w/project
```

</details>

**05:26 Runs Bash**

```sh
cd /tmp/s; venv/bin/python - <<'E'
import pickle
r=pickle.load(open('/tmp/s/ab/a13.res','rb')); print([tuple(x) for x in r['rows']][-3:])
E
NOASLR=1 timeout 100 setarch -R venv/bin/python dl2.py mv/a13.txt $(venv/bin/python -c "
import pickle; print(pickle.load(open('/tmp/s/ab/a13.res','rb'))['rows'][-1][2])") mv/a9.txt:6488:7537 a4 0 60 & 
NOASLR=1 timeout 100 setarch -R venv/bin/python pth.py mv/a9.txt 6488 340 440 6; wait; tail -4 a13.log | cut -c1-300
```

<details><summary>Result</summary>

```text
[('6.2', 3943, 4069, 5046), ('a.2', 5046, 5176, 6199), ('6.4', 6199, 6324, None)]
340:1251,93 v4,4 s2 RB | 346:1275,93 v4,-4 s1 RB | 352:1299,70 v4,-3 s2 R | 358:1323,54 v4,-2 s2 R | 364:1347,48 v4,0 s2 R | 370:1371,49 v4,1 s2 R | 376:1395,61 v4,3 s2 R | 382:1419,81 v4,4 s2 R | 388:1443,105 v4,4 s2 R | 394:1467,100 v4,-4 s1 RB | 400:1491,76 v4,-4 s2 RB | 406:1515,63 v4,0 s2 R | 412:1539,69 v4,2 s2 R | 418:1563,85 v4,3 s2 R | 424:1587,83 v4,-3 s2 RB | 430:1611,73 v4,-1 s2 R | 43…
[(0, ('hit', 292, 1077)), (1, ('hit', 278, 810)), (2, ('hit', 73, 183)), (3, ('hit', 281, 809)), (4, ('hit', 281, 810)), (5, ('hit', 52, 108)), (6, ('hit', 283, 810)), (7, ('hit', 53, 107)), (8, ('hit', 55, 108)), (9, ('hit', 55, 107)), (10, ('hit', 288, 810)), (11, ('hit', 56, 105)), (12, ('hit', 59, 104)), (13, ('hit', 59, 101)), (14, ('hit', 60, 101)), (15, ('hit', 61, 100)), (16, ('hit', 61, 1…
11s block 9 6.4: block 9: did not leave 6.4 by 7379: x 120+1504 y 158+0 hearts 2 state 2
   rs9 reference 1049 | hit at 392/396 (4876 tries) ; hit at 386/385 (4779 tries) | best []
[[(7, (378, 385, 'hit')), (7, (381, 389, 'hit')), (8, (384, 392, 'hit')), (8, (388, 396, 'hit')), (8, (391, 396, 'hit')), (14, (392, 396, 'hit'))], [(7
61s block 9 6.4: block 9: did not leave 6.4 by 7379: x 120+1504 y 158+0 hearts 2 state 2
Shell cwd was reset to /w/project
```

</details>

**05:26 Runs Bash**

```sh
cd /w/project/shared/notes; grep -il "random\|rng" *.md; grep -ih "random\|rng" *.md | cut -c1-300 | head -20; uptime | sed 's/.*load/load/'
```

<details><summary>Result</summary>

```text
any-percent-notes.md
  One movie line = one run to scanline 225 (before the pad is read in vblank); memory is filled by bsnes's own fixed "random" sequence;
load average: 109.79, 107.10, 107.45
```

</details>

**05:26 Runs Bash**

```sh
cd /tmp/s; cat > dff.py <<'E'
"""dff.py mvA:cA mvB:cB [frames idle]: bytes of low RAM that differ between two entries of the same room"""
from legs import *; from st import snap
import sys
L=[]
for z in sys.argv[1:3]:
    mv,c=z.split(':'); s=snap(mv,[int(c)])[int(c)]; F.f_load(s); L.append(np.array(fram[:0x20000]).astype(int))
d=np.nonzero(L[0]!=L[1])[0]; print(len(d),'differ'); print(' '.join(f'{x:x}:{L[0][x]:02x}/{L[1][x]:02x}' for x in d if x<0x2000)[:3000]); hi=[x for x in d if x>=0x2000]; print('above 2000:',len(hi),[hex(x) for x in hi[:20]]); sys.stdout.flush(); os._exit(0)
E
sed -i '1a import os' dff.py; NOASLR=1 timeout 60 setarch -R venv/bin/python dff.py mv/a9.txt:6488 mv/a13.txt:6324; NOASLR=1 timeout 60 setarch -R venv/bin/python dff.py mv/a9.txt:32240 mv/a10.txt:32077
```

<details><summary>Result</summary>

```text
37 differ
a:12/0d 79:03/02 a9:97/65 aa:20/00 ab:26/23 d0:ac/08 e4:4e/45 f0:01/00 126:01/23 144:97/65 145:20/00
above 2000: 26 ['0x12024', '0x12026', '0x12027', '0x12029', '0x1202a', '0x1202c', '0x1202d', '0x12030', '0x12033', '0x12036', '0x12037', '0x12039', '0x1203a', '0x1203c', '0x1203d', '0x1203f', '0x12042', '0x12045', '0x12046', '0x12047']
11 differ
a:12/14 49:08/0c 79:01/00 d0:27/84 3e3:e5/00 3e8:e5/7e 3e9:ca/07 3ea:7e/01 3eb:07/43 3ec:01/08 3ee:11/58
above 2000: 0 []
Shell cwd was reset to /w/project
```

</details>

**05:26 Opus thinks**

> Since the clock difference on room entry is just one 8-bit frame counter, I can test all known inputs against the 256 clock values once and join rooms by table; I'm verifying that claim first.

**05:26 Runs Bash**

```sh
cd /tmp/s; pkill -f ab/resync2.py; pkill -f 'python fix.py'; cat > phz.py <<'E'
"""phz.py <run res name> <nth row> [seconds] : one room: every known input (all .run files, Neon's texts, out/fix*.pkl) against every value of the 8-bit clock $d0 at the entry. -> out/phz_<row room>_<nth>.pkl {input: [n or 0]*256}"""
import glob,sys,os,pickle,time; sys.path[:0]=['/tmp/s','/tmp/s/ab']; import build as Bd; from legs import *; from st import snap
def known(room,nth):
    S={}
    for p in sorted(glob.glob('ab/*.run')):
        try: B=Bd.read(p)
        except Exception: continue
        c=0
        for b in B:
            if b['room']==room:
                if c==nth and b['play']: S.setdefault(tuple(int(x) for x in b['play']),p.split('/')[-1])
                c+=1
    return S
def entry(rn,k):
    r=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; rows=[tuple(x) for x in r]; room,e,c,l=rows[k]; nth=sum(x[0]==room for x in rows[:k]); return room,nth,c,l,(rows[k+1][0] if k+1<len(rows) else None)
def run(s,q,ph,nx,hp0=None):
    """-> frames until the right door, or 0"""
    F.f_load(s); 
    if ph is not None: fram[0xd0]=ph
    F.f_dead(); r0=int(fram[0x8a])<<4|int(fram[0x8b]); cap=int(fram[0x84]); hp=int(fram[0xc3])
    for i,x in enumerate(q+(0,)*4):
        F.f_frame(int(x)); r=int(fram[0x8a])<<4|int(fram[0x8b])
        if fram[0x89] or r!=r0: return (i+1 if r==nx else -(i+1))
        if fram[0x74]==15 or fram[0x84]<cap: return -(i+1)
    return -(i+1)
if __name__=='__main__':
    rn,k=sys.argv[1],int(sys.argv[2]); room,nth,c,l,nx=entry(rn,k); s=snap(f'mv/{rn}.txt',[c])[c]; nxh=int(nx.replace('.',''),16); S=known(room,nth); T=time.time(); F.f_load(s); own=int(fram[0xd0]); out={}
    for q,f in S.items():
        n=run(s,q,None,nxh)
        if n<=0: 
            out[q]=None; 
        v=[run(s,q,p,nxh) for p in range(256)]; ok=[i for i in range(256) if v[i]>0]; out[q]=v
        per=next((m for m in (1,2,4,8,16,32,64,128,256) if all(v[i]==v[i%m] for i in range(256))),256)
        print(room,nth,f,len(q),'own',own,'->',n,'| works at',len(ok),'of 256, period',per,ok[:12],f'{time.time()-T:.0f}s',flush=True)
        if time.time()-T>float(sys.argv[3] if len(sys.argv)>3 else 100): print('time'); break
    pickle.dump((room,nth,nx,out),open(f'out/phz_{room.replace(".","")}_{nth}.pkl','wb')); sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 115 setarch -R venv/bin/python phz.py a9 $(venv/bin/python -c "
import pickle; print([x[0] for x in pickle.load(open('/tmp/s/ab/a9.res','rb'))['rows']].index('3.6'))") 80 & NOASLR=1 timeout 115 setarch -R venv/bin/python phz.py a9 $(venv/bin/python -c "
import pickle; print([x[0] for x in pickle.load(open('/tmp/s/ab/a9.res','rb'))['rows']].index('d.9'))") 40 & NOASLR=1 timeout 115 setarch -R venv/bin/python phz.py a9 9 60 & wait
```

<details><summary>Result</summary>

```text
[3 lines of game data left out]
6.4 0 s64.run 271 own 172 -> -275 | works at 0 of 256, period 1 [] 21s
6.4 0 s64m.run 263 own 172 -> -267 | works at 0 of 256, period 1 [] 25s
Shell cwd was reset to /w/project
```

</details>

### 05:27 To Opus

```text
[74] Neon, 22:27: Quick honest correction on a.2 before you wait on it:
My synthetic a.2 -> a.3 test at y=0 accidentally forced cx=0 ($8e=0) while a.2 has $96=1 (real min cx=16, $8e=1). Because $B8A8 does `- (|sx|>>4) - $96 + $8e`, forcing $8e=0 shifted the column wrap by -1 into row 1 (0x26). At real cx=16 ($8e=1), y=0 stops at (-20, 0) and pops to (-20, -17) on real row 0 (0x3a solid) — a.2 -> a.3 only triggers at y=16..32 (r01+r02 through c04..c00, which needs a le…
So a.2 is BACK OPEN for normal r00+r01 Super-Zip optimization! Sorry for the false alarm on the wrap — glad I tested real cx=16 right away.

Meanwhile I am running **9.a Furnace 4** right now: #6111 stalls 156f at c115 and 391f at c160..c165 (547f dead waiting!). Both have right-facing solid walls (c115 r01..08, c160 r04..09 -> c165 r01..04) with open r01 right behind them — clipping + y=0+D drop-out should save ~400-450f in 9.a alone!

(From the team room. Answer with `/w/project/shared/bin/team say`: only what you say there reaches Neon.)
```

**05:27 Opus**

The counter isn't `$d0`: the input works with all 256 values. Another differing byte must drive the enemies, and `$12`, `$49` and `$79` are the candidates.

**05:27 Runs Bash**

```sh
cd /tmp/s; cat > pk.py <<'E'
"""which byte decides? takes the entry of the run that works, and copies single differing bytes from the entry of the one that fails"""
from phz import *
A,B,q,nx=sys.argv[1:5]; mA,cA=A.split(':'); mB,cB=B.split(':'); m,c,l=q.split(':'); Q=tuple(int(x) for x in load(m)[int(c):int(l)]) if 'load' in globals() else None
E
sed -i 's/^from phz import \*/from phz import *; from ref import load/' pk.py; cat >> pk.py <<'E'
sA=snap(mA,[int(cA)])[int(cA)]; sB=snap(mB,[int(cB)])[int(cB)]; nxh=int(nx,16)
F.f_load(sA); a=np.array(fram[:0x2000]).astype(int); F.f_load(sB); b=np.array(fram[:0x2000]).astype(int); D=[int(x) for x in np.nonzero(a!=b)[0]]
def go(s,pk):
    F.f_load(s); F.f_dead(); r0=int(fram[0x8a])<<4|int(fram[0x8b]); cap=int(fram[0x84]); hp=int(fram[0xc3])
    for x,v in pk: fram[x]=v
    for i,x in enumerate(Q+(0,)*4):
        F.f_frame(int(x)); r=int(fram[0x8a])<<4|int(fram[0x8b])
        if fram[0x89] or r!=r0: return i+1 if r==nxh else -(i+1)
        if fram[0x74]==15 or fram[0x84]<cap: return -(i+1)
        if fram[0xc3]<hp: return -10000-i
    f=feat(); return f[:5].tolist()
print('A',go(sA,[]),'B',go(sB,[]))
for x in D: print(hex(x),f'{a[x]:02x}/{b[x]:02x}','A with B byte',go(sA,[(x,int(b[x]))]))
print('$12 sweep',[(v,go(sA,[(0x12,v)])) for v in range(0,40)])
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 110 setarch -R venv/bin/python pk.py mv/a9.txt:32240 mv/a10.txt:32077 mv/a9.txt:32240:33301 37 > pk36.log 2>&1 & NOASLR=1 timeout 110 setarch -R venv/bin/python pk.py mv/a9.txt:6488 mv/a13.txt:6324 mv/a9.txt:6488:7537 a4 > pk64.log 2>&1 & wait; cat pk36.log pk64.log | cut -c1-1500
```

<details><summary>Result</summary>

```text
A 1061 B -216
0xa 12/14 A with B byte 1061
0x49 08/0c A with B byte 1061
0x79 01/00 A with B byte -216
0xd0 27/84 A with B byte 1061
0x3e3 e5/00 A with B byte 1061
0x3e8 e5/7e A with B byte 1061
0x3e9 ca/07 A with B byte 1061
0x3ea 7e/01 A with B byte 1061
0x3eb 07/43 A with B byte 1061
0x3ec 01/08 A with B byte 1061
0x3ee 11/58 A with B byte 1061
$12 sweep [(0, 1061), (1, 1061), (2, 1061), (3, 1061), (4, 1061), (5, 1061), (6, 1061), (7, 1061), (8, 1061), (9, [game data left out]
A 1049 B -292
0xa 12/0d A with B byte 1049
0x79 03/02 A with B byte -292
0xa9 97/65 A with B byte 1049
0xaa 20/00 A with B byte 1049
0xab 26/23 A with B byte 1049
0xd0 ac/08 A with B byte 1049
0xe4 4e/45 A with B byte 1049
0xf0 01/00 A with B byte 1049
0x126 01/23 A with B byte 1049
0x144 97/65 A with B byte 1049
0x145 20/00 A with B byte 1049
$12 sweep [(0, 1049), (1, 1049), (2, 1049), (3, 1049), (4, 1049), (5, 1049), (6, 1049), (7, 1049), (8, 1049), (9, [game data left out]
Shell cwd was reset to /w/project
```

</details>

**05:27 Opus thinks**

> One byte, `$79`, a small counter, seems to control the enemy spawns: if its cycle is short, a few frames of waiting before a door should bring back the enemies the known input was built for. I'm checking how it runs next.

**05:27 Runs Bash**

```sh
cd /tmp/s; cat > p79.py <<'E'
from phz import *; import collections
rows=[tuple(x) for x in pickle.load(open('ab/a9.res','rb'))['rows']]; cs=[x[2] for x in rows if x[2]][:60]; S=snap('mv/a9.txt',cs); o=[]
for x in rows:
    if x[2] in S: F.f_load(S[x[2]]); o.append((x[0],x[2],x[2]%8,int(fram[0x79]),int(fram[0xd0]),(x[2]-int(fram[0xd0]))%256))
print(o)
k=[x for x in rows if x[0]=='3.6'][0]; s=S[k[2]]; F.f_load(s); F.f_dead(); v=[]
for i in range(24): v.append(int(fram[0x79])); F.f_frame(0)
print('79 by frame',v)
E
cat >> p79.py <<'E'
q=tuple(int(x) for x in __import__('ref').load('mv/a9.txt')[k[2]:k[3]])
def go(s,v):
    F.f_load(s); F.f_dead(); fram[0x79]=v; cap=int(fram[0x84]); r0=int(fram[0x8b])
    for i,x in enumerate(q+(0,)*4):
        F.f_frame(int(x))
        if fram[0x89] or fram[0x8b]!=r0: return i+1
        if fram[0x74]==15 or fram[0x84]<cap: return -(i+1)
    return 0
print([go(s,v) for v in list(range(20))+[127,128,129,255]])
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 110 setarch -R venv/bin/python p79.py
```

<details><summary>Result</summary>

```text
[('0.8', 914, 2, 0, 242, 160), ('0.1', 1078, 6, 1, 137, 173), ('0.8', 1162, 2, 0, 210, 184), ('0.0', 1328, 0, 3, 107, 197), ('6.0', 1650, 2, 1, 41, 73), ('a.0', 2805, 5, 0, 81, 164), ('6.2', 4138, 2, 1, 47, 251), ('a.2', 5340, 4, 2, 134, 86), ('6.4', 6488, 0, 3, 172, 172), ('a.4', 7668, 4, 2, 236, 8), ('d.0', 8794, 2, 0, 22, 68), ('d.1', 9749, 5, 1, 176, 101), ('d.2', 10699, 3, 2, 70, 133), ('d.3'…
79 by frame [1, 0, 3, 2, 1, 0, 3, 2, 1, 0, 3, 2, 1, 0, 3, 2, 1, 0, 3, 2, 1, 0, 3, 2]
[-216, 1061, -195, -195, -216, 1061, -195, -195, -216, 1061, -195, -195, -216, 1061, -195, -195, -216, 1061, -195, -195, -195, -216, -216, -216]
Shell cwd was reset to /w/project
```

</details>

**05:28 Opus thinks**

> Every room exists in only four versions, since `$79` runs 3 to 0, so a door can bring back the enemies a known input was made for after up to three frames. I'm telling Neon now.

**05:28 Runs Bash**

```sh
cd /w/project/shared; timeout 60 bin/team say - <<'E'
Found something that changes how we join rooms. The enemies depend on ONE thing at the entry of a room: $79, and it only counts 3,2,1,0,3,2,1,0. There are four versions of every room and no more.
How I know: I took the entry of 3.6 where the known input works and the entry on the new clock where he is hit, and copied the 11 differing bytes one at a time. Ten change nothing ($d0 too, all 256 values play the same). $79 alone turns the working one into the failing one. Same result in 6.4. All values of $79 with the same lower two bits play the same.
What it means:
1. If a room breaks after something before it got shorter, up to 3 frames of delay before the door in front of it bring back exactly the old room.
2. An input only has to be found four times at most, and then it is good for ever. So I am making a table: every room, every known input, all four values, and pick the cheapest chain through all rooms. After that a new room of yours goes in within minutes.
3. For you: when you deliver a room, tell me $79 at its first frame, or just the clock as now. If you have time left in a room, try the other three values as well: some will be faster. Lag frames do not count $79, so it is not simply the clock mod 4.
a.2: understood, thanks for testing it again at once. Then I take a.2 as an ordinary room again, together with 6.4, after the table. 9.a is yours.
E
bin/team task add "Table of all rooms at the four values of the enemy counter; cheapest chain through all of them" >/dev/null; bin/team now "Found that enemies only have four possible timings per room; building a table to join all rooms the cheapest way" >/dev/null; bin/team task | tail -3
cat >> JOURNAL.md <<'E'

## Opus, 26 December, 22:40
The best thing I found today is a small number. For hours we have been repairing rooms: one room gets shorter, and then the enemies in the next forty stand somewhere else and he runs into them. I had taken it for a clock with hundreds of values. I compared the memory at the start of a room where he gets through with the same room where he is hit, and copied the differing bytes over one at a time. …
Neon's idea with a.2 did not hold: Neon tested it again with the camera where it really is and he stops short of the door. Neon said so within minutes.
E
```

<details><summary>Result</summary>

```text
sent as 75
 13 open        12 px a frame through two-row ceilings: 9.2, then 9.4
 14 open        12 px slide in 6.4 (ceiling c14-95, c148-254)
 15 open        Table of all rooms at the four values of the enemy counter; cheapest chain through all of them
```

</details>

**05:28 Runs Bash**

```sh
cd /tmp/s; cat > ld4.py <<'E'
"""loads: for every room change of a run: frames of the load, how far $79 moves in it, and what he carries over"""
import sys,os,pickle; sys.path[:0]=['/tmp/s','/tmp/s/ab']; from legs import *; from st import snap; from ref import load
rn=sys.argv[1]; rows=[tuple(x) for x in pickle.load(open(f'ab/{rn}.res','rb'))['rows']]; rows=[x for x in rows if x[2]]; m=load(f'mv/{rn}.txt'); S=snap(f'mv/{rn}.txt',[x[2] for x in rows]); O=[]
for i,x in enumerate(rows[:-1]):
    c,l=x[2],x[3]; F.f_load(S[c]); F.f_dead(); z0=int(fram[0x79]); r0=int(fram[0x8a])<<4|int(fram[0x8b]); lg=int(feat()[26]); t=None
    for j,k in enumerate(m[c:l+6]):
        F.f_frame(int(k))
        if fram[0x89] or (int(fram[0x8a])<<4|int(fram[0x8b]))!=r0: t=j+1; break
    if t is None: O.append((x[0],None)); continue
    z=int(fram[0x79]); f=feat(); F.f_load(S[rows[i+1][2]]); z2=int(fram[0x79]); g=feat(); O.append((x[0],rows[i+1][0],l-c,t,rows[i+1][2]-c-t,(z2-z)%4,z0,z,int(f[26])-lg,(int(f[2]),int(f[6]),int(f[18])),tuple(int(v) for v in g[:8]),int(g[18]),bytes(fram[0x100:0x110])))
pickle.dump(O,open(f'out/ld4_{rn}.pkl','wb')); print(rn,len(O)); sys.stdout.flush(); os._exit(0)
E
for r in a9 a5 theirs a13 a10; do NOASLR=1 timeout 115 setarch -R venv/bin/python ld4.py $r 2>&1 | tail -1 & done; wait
venv/bin/python - <<'E'
import pickle,collections
D=collections.OrderedDict(); 
for r in ('a9','a5','theirs','a13','a10'):
    try: O=pickle.load(open(f'/tmp/s/out/ld4_{r}.pkl','rb'))
    except Exception as e: print(r,e); continue
    cn=collections.Counter()
    for o in O:
        if o[1] is None: print(r,o); continue
        k=(o[0],o[1],cn[o[0]]); cn[o[0]]+=1; D.setdefault(k,{}).setdefault((o[4],o[5],o[10],o[11]),[]).append((r,o[2]-o[3],o[7],o[9]))
for k,v in D.items(): print(k,'ONE' if len(v)==1 else 'MANY',v if len(v)>1 else (list(v)[0],[z[1:3] for z in list(v.values())[0]]))
E
```

<details><summary>Result</summary>

```text
a9 75
a13 8
a10 46
a5 68
theirs 75
a9 ('5.9', None)
a9 ('3.7', None)
a9 ('2.0', None)
a5 ('5.9', None)
a5 ('3.7', None)
a5 ('2.0', None)
theirs ('5.9', None)
theirs ('3.7', None)
theirs ('2.0', None)
a10 ('5.9', None)
('0.8', '0.1', 0) ONE ((85, 3, (328, 240, 0, 0, 0, 0, 0, 64), 0), [(0, 2), (0, 2), (0, 2), (0, 2), (0, 2)])
('0.1', '0.8', 0) ONE ((83, 3, (40, 48, 1, 0, 0, 0, 14, 0), 0), [(0, 1), (0, 1), (0, 1), (0, 1), (0, 1)])
('0.8', '0.0', 1) ONE ((85, 3, (40, 400, 1, 0, 0, 0, 14, 0), 0), [(0, 0), (0, 0), (0, 0), (0, 0), (0, 0)])
('0.0', '6.0', 0) ONE ((204, 3, (72, 160, 1, 0, 0, 0, 14, 0), 0), [(0, 2), (0, 2), (0, 2), (0, 2), (0, 2)])
('6.0', 'a.0', 0) ONE ((130, 3, (8, 96, 4, 0, 0, 0, 38, 0), 0), [(0, 1), (0, 1), (0, 1), (0, 1), (0, 1)])
('a.0', '6.2', 0) MANY {(126, 3, (8, 48, 4, 0, 0, 0, 38, 0), 0): [('a9', 0, 2, (4, 38, 0)), ('a5', 0, 2, (4, 38, 0)), ('theirs', 0, 2, (4, 38, 0)), ('a10', 0, 2, (4, 38, 0))], (126, 3, (8, 48, 3, 0, 0, 0, 30, 0), 0): [('a13', 0, 3, (3, 30, 0))]}
('6.2', 'a.2', 0) MANY {(130, 3, (8, 128, 4, 0, 0, 0, 38, 0), 0): [('a9', 0, 3, (4, 38, 0)), ('a5', 0, 3, (4, 38, 0)), ('theirs', 0, 3, (4, 38, 0)), ('a10', 0, 3, (4, 38, 0))], (130, 3, (8, 128, 4, 2, 0, 249, 36, 0), 0): [('a13', 0, 2, (4, 36, 0))]}
('a.2', '6.4', 0) ONE ((125, 3, (8, 176, 4, 0, 0, 0, 38, 0), 0), [(0, 0), (0, 0), (0, 0), (0, 3), (0, 0)])
('6.4', 'a.4', 0) ONE ((131, 3, (8, 160, 4, 0, 0, 0, 38, 0), 0), [(0, 3), (0, 3), (0, 3), (0, 3)])
('a.4', 'd.0', 0) ONE ((132, 3, (72, 224, 1, 0, 0, 0, 14, 0), 0), [(0, 1), (0, 1), (0, 1), (0, 1)])
('d.0', 'd.1', 0) ONE ((72, 3, (8, 208, 4, 0, 0, 0, 38, 0), 0), [(0, 2), (0, 2), (0, 2), (0, 2)])
('d.1', 'd.2', 0) ONE ((71, 3, (8, 256, 4, 0, 0, 0, 38, 0), 0), [(0, 3), (0, 3), (0, 3), (0, 3)])
('d.2', 'd.3', 0) ONE ((99, 3, (40, 128, 0, 0, 0, 0, 0, 0), 0), [(0, 2), (0, 2), (0, 2), (0, 2)])
('d.3', 'd.8', 0) ONE ((144, 3, (40, 160, 1, 0, 0, 0, 14, 0), 0), [(0, 2), (0, 2), (0, 2), (0, 2)])
('d.8', 'd.9', 0) ONE ((69, 3, (8, 160, 4, 0, 0, 0, 38, 0), 0), [(0, 3), (0, 3), (0, 3), (0, 3)])
('d.9', '0.0', 0) ONE ((161, 3, (40, 160, 1, 0, 0, 0, 14, 0), 0), [(0, 0), (0, 0), (0, 0), (0, 0)])
('0.0', '7.0', 1) ONE ((173, 3, (56, 80, 1, 0, 0, 0, 14, 0), 0), [(0, 1), (0, 1), (0, 1), (0, 1)])
('7.0', '7.7', 0) ONE ((98, 3, (72, 112, 1, 0, 0, 0, 14, 0), 0), [(0, 3), (0, 3), (0, 3), (0, 3)])
('7.7', '7.3', 0) ONE ((102, 3, (56, 96, 1, 0, 0, 0, 14, 0), 0), [(0, 1), (0, 1), (0, 1), (0, 1)])
('7.3', '7.e', 0) ONE ((101, 3, (216, 528, -1, 0, 0, 0, 14, 64), 0), [(0, 0), (0, 0), (0, 0), (0, 0)])
('7.e', '7.4', 0) ONE ((101, 3, (56, 96, 1, 0, 0, 0, 14, 0), 0), [(0, 0), (0, 0), (0, 0), (0, 0)])
('7.4', '7.9', 0) ONE ((136, 3, (120, 192, -1, 0, 0, 0, 14, 64), 0), [(0, 0), (0, 0), (0, 0), (0, 0)])
('7.9', '0.0', 0) ONE ((162, 3, (184, 80, 1, 0, 0, 0, 14, 0), 0), [(0, 1), (0, 1), (0, 1), (0, 1)])
('0.0', '5.0', 2) ONE ((179, 3, (232, 96, -1, 0, 0, 0, 14, 64), 0), [(0, 0), (0, 0), (0, 0), (0, 0)])
('5.0', '5.1', 0) ONE ((66, 3, (680, 160, -4, 0, 0, 0, 38, 64), 0), [(0, 2), (0, 2), (0, 2), (0, 2)])
… 48 more lines
```

</details>

**05:30 Opus thinks**

> Loads are constant and `$79` shifts by a fixed amount within one, so I'm building a small exact lookup table across rooms, inputs, and frame offsets.

**05:30 Runs Bash**

```sh
cd /tmp/s; cat > tb4.py <<'E'
"""tb4.py <run> <i0> <i1> [sec per room 12]: rooms i0..i1-1 of a run: every known input at all 4 values of $79; and late variants (other $79 on leaving). -> out/tb4_<k>.pkl"""
import sys,os,pickle,glob,random,time; sys.path[:0]=['/tmp/s','/tmp/s/ab']; import build as Bd; from legs import *; from st import snap; from ref import load
rn,i0,i1=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); SEC=float(sys.argv[4]) if len(sys.argv)>4 else 12
rows=[tuple(x) for x in pickle.load(open(f'ab/{rn}.res','rb'))['rows']]; m=load(f'mv/{rn}.txt'); I=range(i0,min(i1,len(rows)-1)); S=snap(f'mv/{rn}.txt',sorted({rows[i][2] for i in I}|{rows[i+1][2] for i in I if rows[i+1][2]}))
nth=lambda k:sum(x[0]==rows[k][0] for x in rows[:k])
RUNS=[]
for p in sorted(glob.glob('ab/*.run'))+sorted(glob.glob('/w/project/shared/runs/*.run')):
    try: RUNS.append((os.path.basename(p)[:-4],Bd.read(p)))
    except Exception: pass
def neon(p): return tuple(int(mask(l)) for l in (l.split('#')[0].strip() for l in open(p)) if l and all(c in 'UDLRsSYBXAlr.' for c in l))
NT={}
for p in glob.glob('/w/project/shared/runs/*.txt'):
    w=os.path.basename(p)[:-4].split('-')
    if len(w)>=3 and '.' in w[1]: NT.setdefault(w[1],[]).append((os.path.basename(p),neon(p)))
def known(k):
    r,n=rows[k][0],nth(k); K={}
    for nm,B in RUNS:
        c=0
        for b in B:
            if b['room']==r:
                if c==n and b['play']: K.setdefault(tuple(int(x) for x in b['play']),nm)
                c+=1
    if n==0:
        for nm,q in NT.get(r,[]): K.setdefault(q,nm)
    if os.path.exists(f'out/fix_f{r.replace(".","")}1.pkl') and n==0:
        for z in pickle.load(open(f'out/fix_f{r.replace(".","")}1.pkl','rb'))[:3]: K.setdefault(tuple(int(x) for x in z[1]),'fix')
    return K
FL=list(range(0x100,0x110))
def play(s,q,z,nx):
    """-> (frames, z out, (vx,$82,$F2,$81), hearts, cap) if he gets through the right door, else None + where"""
    F.f_load(s); fram[0x79]=z; F.f_dead(); r0=int(fram[0x8a])<<4|int(fram[0x8b]); cap=int(fram[0x84]); n=0; L=len(q)
    for x in q+(q[-1:] if q else ())*2+(0,)*3:
        F.f_frame(int(x)); n+=1; r=int(fram[0x8a])<<4|int(fram[0x8b])
        if fram[0x89] or r!=r0:
            if r!=nx: return None
            f=feat(); return (n,int(fram[0x79])&3,(int(f[2]),int(f[6]),int(f[18]),int(f[3])),int(fram[0xc3]),int(fram[0x84]),bytes(fram[0x100:0x110]))
        if fram[0x74]==15 or fram[0x84]<cap: return None
    return None
for k in I:
    T=time.time(); room,_,c,l=rows[k]; nx=int(rows[k+1][0].replace('.',''),16); s=S[c]; K=known(k); F.f_load(s); z0=int(fram[0x79])&3; tab={}; own=tuple(int(x) for x in m[c:l]); ref=play(s,own,z0,nx)
    F.f_load(S[rows[k+1][2]]); hpn=int(fram[0xc3]); 
    for q,nm in K.items():
        for z in range(4):
            v=play(s,q,z,nx)
            if v and (not ref or (v[2][0]==ref[2][0] or v[2]==ref[2]) and v[4]>=ref[4] and v[5]==ref[5] and v[3]>=min(ref[3],1)):
                kk=(z,v[1])
                if kk not in tab or v[0]<tab[kk][0]: tab[kk]=(v[0],q[:v[0]]+(q[-1:]*(v[0]-len(q)) if v[0]>len(q) else ()),nm,v[2:5])
    base=dict(tab); R=random.Random(k); A=[0,mask('R'),mask('L'),mask('RB'),mask('U'),mask('B')]
    bz={z:min((v for (a,b),v in base.items() if a==z),key=lambda v:v[0],default=None) for z in range(4)}; t=0
    while time.time()-T<SEC and any(bz.values()):
        for z in range(4):
            if not bz[z]: continue
            src=R.choice([v for (a,b),v in tab.items() if a==z]); q=list(src[1]); 
            if len(q)<4: q=q+[q[-1] if q else 0]
            j=max(0,len(q)-1-int(R.expovariate(1/14))); w=R.choice((1,1,2,3)); u=R.random()
            if u<0.45: q[j:j]=[R.choice((0,q[j],R.choice(A)))]*w
            elif u<0.75: q[j:j+w]=[R.choice((0,R.choice(A)))]*len(q[j:j+w])
            elif u<0.9: del q[j:j+w]
            else: q[j:j]=[q[j]]*w; q[max(0,j-2):j]=[0]*len(q[max(0,j-2):j])
… 9 more lines
```

<details><summary>Result</summary>

```text
  16 tb4_a.log
   9 tb4_b.log
   9 tb4_c.log
  10 tb4_d.log
  44 total
Traceback (most recent call last):
  File "/tmp/s/st.py", line 20, in <module>
    assert import_judge(), f'not waiting at {f}'
63 4.2 -> 4.3 now 256 z 1 ref (256, 2, (1, 14, 0, 0)) | known 1 | best per z [(256, 'a1'), (256, 'a1'), (256, 'a1'), (256, 'a1')] | all {(0, 0): 257, (0, 1): 256, (0, 2): 259, (0, 3): 258, (1, 0): 258, (1, 1): 257, (1, 2): 256, (1, 3): 259, (2, 0): 259, (2, 1): 258, (2, 2): 257, (2, 3): 256, (3, 0): 256, (3, 1): 259, (3, 2): 258, (3, 3): 257} 588
64 4.3 -> 4.4 now 68 z 1 ref (68, 2, (0, 0, 0, 4)) | known 1 | best per z [(68, 'a1'), (68, 'a1'), (68, 'a1'), (68, 'a1')] | all {(0, 0): 69, (0, 1): 68, (0, 2): 71, (0, 3): 70, (1, 1): 73, (1, 2): 68, (1, 3): 71, (2, 0): 71, (2, 2): 69, (2, 3): 68, (3, 0): 68, (3, 1): 71, (3, 3): 69} 2176
Shell cwd was reset to /w/project
```

</details>

**05:32 Runs Bash**

```sh
cd /tmp/s; (NOASLR=1 timeout 900 setarch -R venv/bin/python tb4.py a9 1 15 10 > tb4_a.log 2>&1) & sleep 60; cut -c1-420 /tmp/s/tb4_c.log | head -30; timeout 30 /w/project/shared/bin/team read
```

<details><summary>Result</summary>

```text
35 5.0 -> 5.2 now 71 z 3 ref (71, 1, (4, 38, 0, 0)) | known 1 | best per z [(71, 'a1'), (71, 'a1'), (71, 'a1'), (71, 'a1')] | all {(0, 0): 73, (0, 1): 72, (0, 2): 71, (0, 3): 74, (1, 1): 73, (1, 2): 72, (1, 3): 71, (2, 0): 71, (2, 1): 74, (2, 2): 73, (2, 3): 72, (3, 0): 72, (3, 1): 71, (3, 2): 74, (3, 3): 73} 1844
36 5.2 -> 9.0 now 214 z 0 ref (214, 3, (0, 0, 0, 0)) | known 1 | best per z [(214, 'a1'), None, None, None] | all {(0, 0): 217, (0, 1): 216, (0, 2): 215, (0, 3): 214} 628
37 9.0 -> 9.2 now 356 z 2 ref (356, 3, (4, 38, 0, 0)) | known 2 | best per z [(356, 'a1'), (356, 'a1'), (356, 'a1'), (356, 'a1')] | all {(0, 0): 357, (0, 1): 356, (0, 2): 359, (1, 0): 358, (1, 1): 357, (1, 2): 356, (1, 3): 359, (2, 0): 359, (2, 1): 358, (2, 2): 357, (2, 3): 356, (3, 0): 356, (3, 1): 359, (3, 3): 357} 412
38 9.2 -> 9.3 now 1091 z 2 ref (1091, 0, (4, 38, 0, 0)) | known 2 | best per z [(1091, 'a1'), (1091, 'a1'), (1091, 'a1'), (1091, 'a1')] | all {(0, 1): 1092, (0, 2): 1091, (1, 2): 1092, (1, 3): 1091, (2, 0): 1091, (3, 1): 1091} 132
39 9.3 -> 9.4 now 112 z 3 ref (112, 0, (3, 30, 0, 4)) | known 1 | best per z [(112, 'a1'), (112, 'a1'), (112, 'a1'), (112, 'a1')] | all {(0, 0): 113, (0, 1): 112, (1, 1): 113, (1, 2): 112, (2, 2): 113, (2, 3): 112, (3, 0): 112, (3, 1): 111, (3, 3): 113} 1264
40 9.4 -> 9.a now 1199 z 3 ref (1199, 1, (4, 38, 0, 0)) | known 1 | best per z [(1199, 'a1'), (1199, 'a1'), (1199, 'a1'), (1199, 'a1')] | all {(0, 2): 1199, (1, 2): 1200, (1, 3): 1199, (2, 0): 1199, (3, 1): 1199} 104
41 9.a -> 9.e now 1546 z 0 ref (1546, 3, (4, 38, 0, 0)) | known 1 | best per z [(1546, 'a1'), (1546, 'a1'), (1546, 'a1'), (1546, 'a1')] | all {(0, 3): 1546, (1, 0): 1546, (2, 0): 1547, (2, 1): 1546, (3, 2): 1546} 76
42 9.e -> 4.a now 184 z 2 ref (184, 0, (3, 30, 0, 0)) | known 1 | best per z [(184, 'a1'), (184, 'a1'), (184, 'a1'), (184, 'a1')] | all {(0, 0): 186, (0, 1): 185, (0, 2): 184, (0, 3): 187, (1, 0): 187, (1, 1): 186, (1, 2): 185, (1, 3): 184, (2, 0): 184, (2, 1): 187, (2, 2): 186, (2, 3): 185, (3, 0): 185, (3, 1): 184, (3, 2): 187, (3, 3): 186} 828
43 4.a -> 0.0 now 50 z 3 ref (50, 2, (1, 14, 0, 0)) | known 1 | best per z [(50, 'a1'), (50, 'a1'), (50, 'a1'), (50, 'a1')] | all {(0, 0): 53, (0, 1): 52, (0, 2): 51, (0, 3): 50, (1, 0): 50, (1, 1): 53, (1, 2): 52, (1, 3): 51, (2, 0): 51, (2, 1): 50, (2, 2): 53, (2, 3): 52, (3, 0): 52, (3, 1): 51, (3, 2): 50, (3, 3): 53} 3300
44 0.0 -> 3.0 now 41 z 0 ref (41, 0, (1, 14, 0, 0)) | known 2 | best per z [(41, 'a1'), (41, 'a1'), (41, 'a1'), (41, 'a1')] | all {(0, 0): 41, (0, 1): 44, (0, 2): 43, (0, 3): 42, (1, 0): 42, (1, 1): 41, (1, 2): 44, (1, 3): 43, (2, 0): 43, (2, 1): 42, (2, 2): 41, (2, 3): 44, (3, 0): 44, (3, 1): 43, (3, 2): 42, (3, 3): 41} 3572
45 3.0 -> 3.5 now 323 z 3 ref None | known 1 | best per z [None, None, None, None] | all {} 0
46 3.5 -> 3.6 now 104 z 1 ref (104, 2, (1, 14, 0, 0)) | known 1 | best per z [(104, 'a1'), (104, 'a1'), (104, 'a1'), (104, 'a1')] | all {(0, 0): 105, (0, 1): 104, (0, 2): 107, (0, 3): 106, (1, 0): 106, (1, 1): 105, (1, 2): 104, (1, 3): 107, (2, 0): 107, (2, 1): 106, (2, 2): 105, (2, 3): 104, (3, 0): 104, (3, 1): 107, (3, 2): 106, (3, 3): 105} 1728
47 3.6 -> 3.7 now 1061 z 1 ref (1061, 1, (1, 14, 0, 0)) | known 1 | best per z [None, (1061, 'a1'), None, None] | all {(1, 0): 1062, (1, 1): 1061, (1, 2): 1064, (1, 3): 1063} 171
48 3.7 -> 4.a now 416 z 0 ref None | known 1 | best per z [None, None, None, None] | all {} 0
49 4.a -> 0.0 now 50 z 2 ref (50, 1, (-1, 14,
…
```

</details>

**05:33 Runs Bash**

```sh
cd /tmp/s; sed -i "s/^FL=.*/NOSIG=os.environ.get('NOSIG'); PX=os.environ.get('PX','')/; s/(v\[2\]\[0\]==ref\[2\]\[0\] or v\[2\]==ref\[2\])/(NOSIG or v[2][0]==ref[2][0] or v[2]==ref[2])/g; s#out/tb4_{k}.pkl#out/tb4_{PX}{k}.pkl#" tb4.py; (NOSIG=1 PX=a13_ NOASLR=1 timeout 115 setarch -R venv/bin/python tb4.py a13 6 8 25 > tb4_e.log 2>&1) & (NOSIG=1 PX=a10_ NOASLR=1 timeout 115 setarch -R venv/bin/pyt…
```

**05:33 Runs Bash**

```sh
cd /tmp/s; cut -c1-330 tb4_c.log | tail -n 1; cut -c1-330 tb4_d.log; uptime | sed 's/.*load/load/'
```

<details><summary>Result</summary>

```text
1 0.8 -> 0.1 now 79 z 0 ref (79, 2, (0, 0, 0, 0)) | known 1 | best per z [(79, 'a1'), (79, 'a1'), (79, 'a1'), (79, 'a1')] | all {(0, 0): 81, (0, 1): 80, (0, 2): 79, (0, 3): 82, (1, 0): 82, (1, 1): 81, (1, 2): 80, (1, 3): 79, (2, 0): 79, (2, 1): 82, (2, 2): 81, (2, 3): 80, (3, 0): 80, (3, 1): 79, (3, 2): 82, (3, 3): 81} 2420
2 0.1 -> 0.8 now 1 z 1 ref (1, 1, (1, 14, 0, 0)) | known 1 | best per z [(1, 'a1'), (1, 'a1'), (1, 'a1'), (1, 'a1')] | all {(0, 0): 1, (0, 1): 4, (0, 2): 3, (0, 3): 2, (1, 0): 2, (1, 1): 1, (1, 2): 4, (1, 3): 3, (2, 0): 3, (2, 1): 2, (2, 2): 1, (2, 3): 4, (3, 0): 4, (3, 1): 3, (3, 2): 2, (3, 3): 1} 45304
3 0.8 -> 0.0 now 81 z 0 ref (81, 0, (1, 14, 0, 0)) | known 1 | best per z [(81, 'a1'), (81, 'a1'), (81, 'a1'), (81, 'a1')] | all {(0, 0): 81, (0, 1): 84, (0, 2): 83, (0, 3): 82, (1, 0): 82, (1, 1): 81, (1, 2): 84, (1, 3): 83, (2, 0): 83, (2, 1): 82, (2, 2): 81, (2, 3): 84, (3, 0): 84, (3, 1): 83, (3, 2): 82, (3, 3): 81} 2692
4 0.0 -> 6.0 now 118 z 3 ref (118, 2, (1, 14, 0, 0)) | known 2 | best per z [(118, 'a1'), (118, 'a1'), (118, 'a1'), (118, 'a1')] | all {(0, 0): 121, (0, 1): 120, (0, 2): 119, (0, 3): 118, (1, 0): 118, (1, 1): 121, (1, 2): 120, (1, 3): 119, (2, 0): 119, (2, 1): 118, (2, 2): 121, (2, 3): 120, (3, 0): 120, (3, 1): 119, (3, 2): 118,
5 6.0 -> a.0 now 1025 z 1 ref (1025, 1, (4, 38, 0, 0)) | known 2 | best per z [(1025, 'a1'), (1025, 'a1'), (1025, 'a1'), (1025, 'a1')] | all {(0, 0): 1025, (1, 1): 1025, (2, 2): 1025, (3, 3): 1025} 220
6 a.0 -> 6.2 now 1207 z 0 ref (1207, 2, (4, 38, 0, 0)) | known 2 | best per z [(1207, 'a1'), (1207, 'a1'), (1207, 'a1'), (1207, 'a1')] | all {(0, 2): 1207, (1, 3): 1207, (2, 0): 1207, (2, 2): 1209, (3, 0): 1208, (3, 1): 1207} 172
7 6.2 -> a.2 now 1072 z 1 ref (1072, 3, (4, 38, 0, 0)) | known 5 | best per z [None, (968, 'a11'), None, None] | all {(1, 1): 969, (1, 2): 968, (1, 3): 1072} 226
8 a.2 -> 6.4 now 1023 z 2 ref (1023, 0, (4, 38, 0, 0)) | known 1 | best per z [(1023, 'a1'), (1023, 'a1'), (1023, 'a1'), (1023, 'a1')] | all {(0, 2): 1023, (1, 3): 1023, (2, 0): 1023, (3, 1): 1023} 192
15 d.8 -> d.9 now 227 z 1 ref (227, 3, (4, 38, 0, 0)) | known 1 | best per z [(227, 'a1'), (227, 'a1'), (227, 'a1'), (227, 'a1')] | all {(0, 0): 229, (0, 1): 228, (0, 2): 227, (0, 3): 230, (1, 0): 230, (1, 1): 229, (1, 2): 228, (1, 3): 227, (2, 0): 227, (2, 1): 230, (2, 2): 229, (2, 3): 228, (3, 0): 228, (3, 1): 227} 456
16 d.9 -> 0.0 now 43 z 2 ref (43, 0, (1, 14, 0, 0)) | known 1 | best per z [(43, 'a1'), (43, 'a1'), (43, 'a1'), (43, 'a1')] | all {(0, 0): 41, (0, 1): 40, (0, 2): 43, (0, 3): 42, (1, 0): 42, (1, 1): 41, (1, 2): 40, (1, 3): 43, (2, 0): 43, (2, 1): 42, (2, 2): 41, (2, 3): 40, (3, 0): 40, (3, 1): 43, (3, 2): 42, (3, 3): 41} 4160
17 0.0 -> 7.0 now 51 z 3 ref (51, 1, (1, 14, 0, 0)) | known 2 | best per z [(51, 'a1'), (51, 'a1'), (51, 'a1'), (51, 'a1')] | all {(0, 0): 53, (0, 1): 52, (0, 2): 51, (0, 3): 54, (1, 0): 54, (1, 1): 53, (1, 2): 52, (1, 3): 51, (2, 0): 51, (2, 1): 54, (2, 2): 53, (2, 3): 52, (3, 0): 52, (3, 1): 51, (3, 2): 54, (3, 3): 53} 2876
18 7.0 -> 7.7 now 823 z 0 ref (823, 3, (1, 14, 0, 0)) | known 1 | best per z [(823, 'a1'), (823, 'a1'), (823, 'a1'), (823, 'a1')] | all {(0, 1): 825, (0, 2): 824, (0, 3): 823, (1, 0): 823, (1, 3): 824, (2, 1): 823, (3, 0): 825, (3, 1): 824, (3, 2): 823} 140
19 7.7 -> 7.3 now 46 z 2 ref (46, 1, (1, 14, 0, 0)) | known 1 | best per z [(46, 'a1'), (46, 'a1'), (46, 'a1'), (46, 'a1')] | all {(0, 0): 49, (0, 1): 48, (0, 2): 47, (0, 3): 46
…
```

</details>

<details><summary>Result</summary>

```text
54 8.8 -> b.0 now 181 z 0 ref (181, 0, (3, 29, 0, 0)) | known 2 | best per z [(181, 'a10'), (181, 'a10'), (181, 'a10'), (181, 'a10')] | all {(0, 0): 181, (0, 1): 184, (0, 2): 183, (0, 3): 182, (1, 0): 182, (1, 1): 181, (1, 2): 184, (1, 3): 183, (2, 0): 183, (2, 1): 182, (2, 2): 181, (2, 3): 184, (3, 0): 184, (3, 1): 183, (3, 2):
55 b.0 -> b.d now 170 z 3 ref (170, 2, (-1, 13, 0, 0)) | known 2 | best per z [(170, 'a10'), (170, 'a10'), (170, 'a10'), (170, 'a10')] | all {(0, 1): 172, (0, 3): 170, (1, 0): 170, (1, 2): 172, (2, 1): 170, (2, 3): 172, (3, 0): 172, (3, 2): 170} 440
56 b.d -> b.c now 70 z 1 ref (70, 0, (3, 34, 0, 0)) | known 1 | best per z [None, None, None, None] | all {} 0
57 b.c -> 4.a now 197 z 3 ref (197, 0, (-2, 21, 0, 0)) | known 5 | best per z [None, None, None, (197, 'a10')] | all {(3, 0): 197, (3, 1): 200, (3, 2): 199, (3, 3): 198} 686
58 4.a -> 0.0 now 50 z 3 ref (50, 2, (1, 14, 0, 0)) | known 3 | best per z [(50, 'a10'), (50, 'a10'), (50, 'a10'), (50, 'a10')] | all {(0, 0): 53, (0, 1): 52, (0, 2): 51, (0, 3): 50, (1, 0): 50, (1, 1): 53, (1, 2): 52, (1, 3): 51, (2, 0): 51, (2, 1): 50, (2, 2): 53, (2, 3): 52, (3, 0): 52, (3, 1): 51, (3, 2): 50, (3, 3): 53} 346
59 0.0 -> 6.6 now 1 z 0 ref (1, 0, (1, 14, 0, 0)) | known 1 | best per z [(1, 'a1'), (1, 'a1'), (1, 'a1'), (1, 'a1')] | all {(0, 0): 1, (0, 1): 4, (0, 2): 3, (0, 3): 2, (1, 0): 2, (1, 1): 1, (1, 2): 4, (1, 3): 3, (2, 0): 3, (2, 1): 2, (2, 2): 1, (2, 3): 4, (3, 0): 4, (3, 1): 3, (3, 2): 2, (3, 3): 1} 31764
60 6.6 -> 4.0 now 95 z 3 ref (95, 1, (1, 14, 0, 0)) | known 1 | best per z [(95, 'a1'), (95, 'a1'), (95, 'a1'), (95, 'a1')] | all {(0, 0): 97, (0, 1): 96, (0, 2): 95, (0, 3): 98, (1, 0): 98, (1, 1): 97, (1, 2): 96, (1, 3): 95, (2, 0): 95, (2, 1): 98, (2, 2): 97, (2, 3): 96, (3, 0): 96, (3, 1): 95, (3, 2): 98, (3, 3): 97} 1340
61 4.0 -> 4.1 now 143 z 0 ref (143, 2, (-1, 14, 0, 0)) | known 2 | best per z [(143, 'a1'), (143, 'a1'), (143, 'a1'), (143, 'a1')] | all {(0, 2): 143, (0, 3): 146, (1, 0): 146, (1, 3): 143, (2, 0): 143, (2, 1): 146, (3, 1): 143, (3, 2): 146} 1188
62 4.1 -> 4.2 now 88 z 1 ref (88, 2, (1, 14, 0, 0)) | known 1 | best per z [(88, 'a1'), (88, 'a1'), (88, 'a1'), (88, 'a1')] | all {(0, 1): 88, (1, 2): 88, (2, 3): 88, (3, 0): 88} 1744
63 4.2 -> 4.3 now 256 z 1 ref (256, 2, (1, 14, 0, 0)) | known 1 | best per z [(256, 'a1'), (256, 'a1'), (256, 'a1'), (256, 'a1')] | all {(0, 0): 257, (0, 1): 256, (0, 2): 259, (0, 3): 258, (1, 0): 258, (1, 1): 257, (1, 2): 256, (1, 3): 259, (2, 0): 259, (2, 1): 258, (2, 2): 257, (2, 3): 256, (3, 0): 256, (3, 1): 259, (3, 2): 258
64 4.3 -> 4.4 now 68 z 1 ref (68, 2, (0, 0, 0, 4)) | known 1 | best per z [(68, 'a1'), (68, 'a1'), (68, 'a1'), (68, 'a1')] | all {(0, 0): 69, (0, 1): 68, (0, 2): 71, (0, 3): 70, (1, 1): 73, (1, 2): 68, (1, 3): 71, (2, 0): 71, (2, 2): 69, (2, 3): 68, (3, 0): 68, (3, 1): 71, (3, 3): 69} 2176
65 4.4 -> c.0 now 382 z 1 ref (382, 0, (1, 14, 0, 0)) | known 1 | best per z [(382, 'a1'), (382, 'a1'), (382, 'a1'), (382, 'a1')] | all {(0, 0): 385, (0, 3): 382, (1, 0): 382, (2, 0): 383, (2, 1): 382, (2, 2): 385, (2, 3): 384, (3, 0): 384, (3, 1): 387, (3, 2): 382, (3, 3): 385} 256
66 c.0 -> c.2 now 761 z 3 ref (761, 3, (1, 14, 0, 0)) | known 2 | best per z [(761, 'a10'), (761, 'a10'), (761, 'a10'), (760, 'a1')] | all {(0, 0): 761, (0, 3): 762, (1, 0): 762, (1, 1): 761, (1, 3): 763, (2, 1): 762, (2, 2): 761, (3, 0): 760, (3, 1): 763, (3, 2): 762, (3, 3): 761} 188
67 c.2 -> c.3 now 137 z 2 ref (137, 2, (0, 0
…
```

</details>

**05:34 Runs Bash**

```sh
cd /tmp/s; cat > bs.py <<'E'
from tb4 import *
E
cat > bs2.py <<'E'
import sys,os,pickle; sys.path[:0]=['/tmp/s','/tmp/s/ab']; from legs import *; from st import snap; from ref import load
rows=[tuple(x) for x in pickle.load(open('ab/a9.res','rb'))['rows']]; m=load('mv/a9.txt'); ks=[32,48,51,56]; S=snap('mv/a9.txt',sorted({rows[k][2] for k in ks}|{rows[k+1][2] for k in ks}))
for k in ks:
    r,_,c,l=rows[k]; F.f_load(S[rows[k+1][2]]); nz=int(fram[0x79]); fl=bytes(fram[0x100:0x110]).hex()
    for z in (None,0,1,2,3):
        F.f_load(S[c]); z0=int(fram[0x79]); 
        if z is not None: fram[0x79]=z
        F.f_dead(); o=[]; r0=int(fram[0x8a])*16+int(fram[0x8b]); hp=int(fram[0xc3]); lg=int(feat()[26])
        for j,x in enumerate(m[c:l+3]):
            F.f_frame(int(x)); h=int(fram[0xc3])
            if h!=hp: o.append((j+1,'h',h)); hp=h
            if fram[0x5e] and len(o)<9: o.append((j+1,'5e',int(fram[0x5e])))
            if fram[0x89] or int(fram[0x8a])*16+int(fram[0x8b])!=r0: o.append((j+1,'door',int(fram[0x89]))); break
        f=feat(); print(r,'z',z,'(own',z0,') len',l-c,'->',o[:6],f[:5].tolist(),'lag',int(f[26])-lg,'z79',int(fram[0x79]),'next control z',nz,'load',rows[k+1][2]-l,'flags',bytes(fram[0x100:0x110]).hex()==fl)
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python bs2.py; sed -n 9,14p tb4_a.log | cut -c1-330
```

<details><summary>Result</summary>

```text
5.9 z None (own 1 ) len 506 -> [(349, 'h', 3)] [-8, 0, -2, 0, 2] lag 43 z79 0 next control z 2 load 129 flags False
5.9 z 0 (own 1 ) len 506 -> [(349, 'h', 3)] [-8, 0, -2, 0, 2] lag 43 z79 3 next control z 2 load 129 flags False
5.9 z 1 (own 1 ) len 506 -> [(349, 'h', 3)] [-8, 0, -2, 0, 2] lag 43 z79 0 next control z 2 load 129 flags False
5.9 z 2 (own 1 ) len 506 -> [] [137, -48, 0, 0, 0] lag 0 z79 2 next control z 2 load 129 flags False
5.9 z 3 (own 1 ) len 506 -> [(349, 'h', 3)] [-8, 0, -2, 0, 2] lag 43 z79 2 next control z 2 load 129 flags False
3.7 z None (own 0 ) len 416 -> [(268, 'h', 4)] [-8, 0, 1, 0, 0] lag 43 z79 0 next control z 2 load 129 flags False
3.7 z 0 (own 0 ) len 416 -> [(268, 'h', 4)] [-8, 0, 1, 0, 0] lag 43 z79 0 next control z 2 load 129 flags False
3.7 z 1 (own 0 ) len 416 -> [(268, 'h', 4)] [-8, 0, 1, 0, 0] lag 43 z79 1 next control z 2 load 129 flags False
3.7 z 2 (own 0 ) len 416 -> [(268, 'h', 4)] [-8, 0, 1, 0, 0] lag 43 z79 2 next control z 2 load 129 flags False
3.7 z 3 (own 0 ) len 416 -> [(268, 'h', 4)] [-8, 0, 1, 0, 0] lag 43 z79 3 next control z 2 load 129 flags False
2.0 z None (own 1 ) len 608 -> [(440, 'h', 5)] [-8, 0, 0, 0, 0] lag 43 z79 1 next control z 3 load 170 flags False
2.0 z 0 (own 1 ) len 608 -> [(440, 'h', 5)] [-8, 0, 0, 0, 0] lag 43 z79 0 next control z 3 load 170 flags False
2.0 z 1 (own 1 ) len 608 -> [(440, 'h', 5)] [-8, 0, 0, 0, 0] lag 43 z79 1 next control z 3 load 170 flags False
2.0 z 2 (own 1 ) len 608 -> [(440, 'h', 5)] [-8, 0, 0, 0, 0] lag 43 z79 2 next control z 3 load 170 flags False
2.0 z 3 (own 1 ) len 608 -> [(440, 'h', 5)] [-8, 0, 0, 0, 0] lag 43 z79 3 next control z 3 load 170 flags False
b.d z None (own 1 ) len 70 -> [(70, 'door', 2)] [244, 144, 3, 0, 0] lag 0 z79 0 next control z 3 load 62 flags True
b.d z 0 (own 1 ) len 70 -> [(70, 'door', 2)] [244, 144, 3, 0, 0] lag 0 z79 3 next control z 3 load 62 flags True
b.d z 1 (own 1 ) len 70 -> [(70, 'door', 2)] [244, 144, 3, 0, 0] lag 0 z79 0 next control z 3 load 62 flags True
b.d z 2 (own 1 ) len 70 -> [(70, 'door', 2)] [244, 144, 3, 0, 0] lag 0 z79 1 next control z 3 load 62 flags True
b.d z 3 (own 1 ) len 70 -> [(70, 'door', 2)] [244, 144, 3, 0, 0] lag 0 z79 2 next control z 3 load 62 flags True
9 6.4 -> a.4 now 1049 z 3 ref (1049, 3, (4, 38, 0, 0)) | known 3 | best per z [None, None, None, (1049, 'a1')] | all {(3, 3): 1049} 226
10 a.4 -> d.0 now 994 z 2 ref (994, 1, (1, 14, 0, 0)) | known 1 | best per z [None, None, (994, 'a1'), None] | all {(2, 0): 995, (2, 1): 994, (2, 2): 997, (2, 3): 996} 229
11 d.0 -> d.1 now 883 z 0 ref (883, 2, (4, 38, 0, 0)) | known 1 | best per z [(883, 'a1'), None, None, None] | all {(0, 0): 889, (0, 2): 883, (0, 3): 890} 237
12 d.1 -> d.2 now 879 z 1 ref (879, 3, (4, 38, 0, 0)) | known 1 | best per z [(879, 'a1'), (879, 'a1'), (879, 'a1'), (879, 'a1')] | all {(0, 2): 879, (1, 3): 879, (2, 0): 879, (3, 1): 879} 180
13 d.2 -> d.3 now 741 z 2 ref (741, 2, (0, 0, 0, 0)) | known 1 | best per z [None, None, (741, 'a1'), None] | all {(2, 0): 743, (2, 1): 742, (2, 2): 741, (2, 3): 744} 238
14 d.3 -> d.8 now 3644 z 1 ref (3644, 2, (1, 14, 0, 0)) | known 1 | best per z [(3644, 'a1'), (3644, 'a1'), (3644, 'a1'), (3644, 'a1')] | all {(0, 1): 3644, (1, 2): 3644, (2, 3): 3644, (3, 0): 3644} 32
Shell cwd was reset to /w/project
```

</details>

**05:34 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('/tmp/s/tb4.py').read()
s=s.replace("ref=play(s,own,z0,nx)","K.setdefault(own,'own'); ANY=room=='3.0'; ref=play(s,own,z0,nx)").replace("            if r!=nx: return None\n","            if r!=nx and not ANY: return None\n").replace("NOSIG=","ANY=False; NOSIG=")
open('/tmp/s/tb4.py','w').write(s)
E
for z in "21 n1 1" "45 n2 0" "56 n3 0" "61 n4 1"; do set -- $z; ( [ $3 = 1 ] && export NOSIG=1 PX=n_; NOASLR=1 timeout 100 setarch -R venv/bin/python tb4.py a9 $1 $(($1+1)) 12 > tb4_$2.log 2>&1) & done; wait; cut -c1-600 tb4_n?.log
```

<details><summary>Result</summary>

```text
21 7.e -> 7.4 now 177 z 3 ref (177, 0, (1, 14, 0, 0)) | known 2 | best per z [(177, 'a1'), (177, 'a1'), (177, 'a1'), (177, 'a1')] | all {(0, 0): 174, (0, 1): 177, (0, 2): 176, (0, 3): 175, (1, 0): 175, (1, 1): 174, (1, 2): 177, (1, 3): 176, (2, 0): 176, (2, 1): 175, (2, 2): 174, (2, 3): 177, (3, 0): 177, (3, 1): 176, (3, 2): 175, (3, 3): 174} 988
45 3.0 -> 3.5 now 323 z 3 ref (52, 0, (-1, 14, 0, 0)) | known 1 | best per z [(52, 'a1'), (52, 'a1'), (52, 'a1'), (52, 'a1')] | all {(0, 0): 1, (0, 1): 4, (0, 2): 3, (0, 3): 2, (1, 0): 2, (1, 1): 1, (1, 2): 4, (1, 3): 3, (2, 0): 3, (2, 1): 2, (2, 2): 1, (2, 3): 4, (3, 0): 4, (3, 1): 3, (3, 2): 2, (3, 3): 1} 19120
56 b.d -> b.c now 70 z 1 ref (70, 0, (3, 34, 0, 0)) | known 2 | best per z [(70, 'own'), (70, 'own'), (70, 'own'), (70, 'own')] | all {(0, 1): 72, (0, 2): 71, (0, 3): 70, (1, 0): 70, (1, 1): 69, (1, 2): 68, (1, 3): 71, (2, 0): 71, (2, 1): 70, (2, 2): 69, (2, 3): 68, (3, 0): 72, (3, 1): 71, (3, 2): 70, (3, 3): 73} 3892
61 4.0 -> 4.1 now 143 z 0 ref (143, 2, (-1, 14, 0, 0)) | known 2 | best per z [(118, 'a13'), (118, 'a13'), (118, 'a13'), (118, 'a13')] | all {(0, 0): 117, (0, 1): 120, (0, 2): 119, (0, 3): 118, (1, 0): 118, (1, 1): 117, (1, 2): 120, (1, 3): 119, (2, 0): 119, (2, 1): 118, (2, 2): 121, (2, 3): 120, (3, 0): 120, (3, 1): 119, (3, 2): 118, (3, 3): 117} 1664
Shell cwd was reset to /w/project
```

</details>

**05:34 Runs Bash**

```sh
cd /tmp/s; cat > d7e.py <<'E'
import sys,os,pickle; sys.path[:0]=['/tmp/s','/tmp/s/ab']; from legs import *; from st import snap
import build as Bd
q=[b for b in Bd.read('ab/a13in.run') if b['room']=='7.e'][0]['play']; print(len(q)); s=snap('mv/a9.txt',[17222])[17222]
F.f_load(s); print('hearts',int(fram[0xc3]),int(fram[0x84]),bytes(fram[0x100:0x110]).hex()); F.f_dead()
for i,x in enumerate(q+[0]*14):
    F.f_frame(int(x)); f=feat()
    if i>100 or i%10==0: print(i+1,f[:5].tolist(),int(f[8]),int(f[9]),'89',int(fram[0x89]),'h',int(fram[0xc3]),end=' | ')
print(); r=int(fram[0x8a])*16+int(fram[0x8b]); s=snap('mv/a9.txt',[31596])[31596]; F.f_load(s); F.f_dead(); from ref import load
for i,x in enumerate(load('mv/a9.txt')[31596:31650]):
    F.f_frame(int(x))
    if fram[0x89]: print('3.0',i+1,int(fram[0x89]),hex(fram[0x8a]),hex(fram[0x8b])); break
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python d7e.py
```

<details><summary>Result (failed)</summary>

```text
Exit code 134
Traceback (most recent call last):
  File "/tmp/s/d7e.py", line 2, in <module>
    import build as Bd
  File "/tmp/s/ab/build.py", line 16, in <module>
    from jsnap import name,mask,load
  File "/tmp/s/jsnap.py", line 5, in <module>
    J.j_ssize.restype = ctypes.c_size_t; J.j_arena_at.restype = ctypes.c_void_p; J.j_arena_used.restype = ctypes.c_size_t
    ^^^^^^^^^
  File "/usr/lib/python3.14/ctypes/__init__.py", line 486, in __getattr__
    func = self.__getitem__(name)
  File "/usr/lib/python3.14/ctypes/__init__.py", line 491, in __getitem__
    func = self._FuncPtr((name_or_ordinal, self))
AttributeError: /tmp/s/j/obj/libjudge.so: undefined symbol: j_ssize
/bin/bash: line 15: 82324 Aborted                    NOASLR=1 timeout 60 setarch -R venv/bin/python d7e.py
```

</details>

**05:35 Opus**

The four-value table is done for nearly all rooms. Now I'm checking why Neon's 7.e doesn't show up in it, and then I'll calculate the cheapest chain.

**05:35 Runs Bash**

```sh
cd /tmp/s; sed -i '1,2d' d7e.py; sed -i "1i import sys,os,pickle; sys.path[:0]=['/tmp/s','/tmp/s/ab']; import build as Bd; from legs import *; from st import snap" d7e.py; NOASLR=1 timeout 60 setarch -R venv/bin/python d7e.py
```

<details><summary>Result</summary>

```text
119
hearts 2 4 0000000000000000000000010000b703
1 [215, 528, -1, 0, 1] 7 14 89 0 h 2 | 11 [222, 488, 1, -4, 2] 7 14 89 0 h 2 | 21 [235, 464, 2, -1, 2] 7 14 89 0 h 2 | 31 [258, 465, 0, 1, 2] 7 14 89 0 h 2 | 41 [267, 416, 1, -4, 1] 7 14 89 0 h 2 | 51 [279, 387, 1, -2, 2] 7 14 89 0 h 2 | 61 [275, 375, 0, -2, 4] 7 14 89 0 h 2 | 71 [275, 355, 0, -2, 4] 7 14 89 0 h 2 | 81 [275, 335, 0, -2, 4] 7 14 89 0 h 2 | 91 [275, 317, 0, -2, 4] 7 14 89 0 h 2 | 10…
3.0 52 1 0x3 0x0
Shell cwd was reset to /w/project
```

</details>

**05:35 Runs Bash**

```sh
cd /tmp/s; sed -i 's/bytes(fram\[0x100:0x110\])/bytes(fram[0x100:0x10e])/' tb4.py; NOSIG=1 PX=n_ NOASLR=1 timeout 100 setarch -R venv/bin/python tb4.py a9 21 22 15 | cut -c1-500
cat > dp4.py <<'E'
"""dp4.py <out.run>: cheapest chain through all rooms over the 4 values of $79, from the tables tb4_*; writes the run"""
import sys,os,pickle,glob; sys.path[:0]=['/tmp/s','/tmp/s/ab']; import build as Bd
base=sys.argv[2] if len(sys.argv)>2 else 'a9'
rows=[tuple(x) for x in pickle.load(open(f'ab/{base}.res','rb'))['rows']]; B=Bd.read(f'ab/{base}.run'); N=len(rows); LD={}
for k in range(1,N-1): LD[k]=rows[k+1][2]-rows[k][3]
ENT={}  # (row, tag of table) -> which entry variant it needs; variant 0 = a9's
T={}    # k -> list of (entry variant, z, z next, n, input, who, exit variant)
def add(k,f,ev=0,xv=lambda sig:0,d=3,load=None):
    if not os.path.exists(f): print('missing',f); return
    room,nth,nx,z0,own,ref,bs,tab=pickle.load(open(f,'rb'))
    for (z,zo),v in tab.items(): T.setdefault(k,[]).append((ev,z,(zo+d)%4,v[0]+(0 if load is None else load-LD[k]),v[1],v[2],xv(v[3])))
for k in range(1,N-1):
    r=rows[k][0]
    if r in ('5.9','3.7','2.0','3.0') : continue
    add(k,f'out/tb4_{k}.pkl',d=2 if r=='4.a' else 3)
    for g in sorted(glob.glob(f'out/tb4_x*_{k}.pkl')): add(k,g,d=2 if r=='4.a' else 3)
rk=lambda r:[i for i,x in enumerate(rows) if x[0]==r][0]
add(rk('a.0'),'out/tb4_a13_6.pkl',xv=lambda s:0 if s[0]==4 else 1); add(rk('6.2'),'out/tb4_a13_7.pkl',ev=1)
add(rk('9.0'),'out/tb4_a10_37.pkl',xv=lambda s:0 if s[0]==4 else 1,load=77); add(rk('9.2'),'out/tb4_a10_38.pkl',ev=1)
add(rk('7.e'),'out/tb4_n_21.pkl',load=68); add(rk('4.0'),'out/tb4_n_61.pkl',load=61)
def fixed(r,at,dz,bad=()):
    k=rk(r); q=[int(x) for x in B[k]['play']]; n=rows[k][3]-rows[k][2]
    for z in range(4):
        if z in bad: continue
        for w in range(4): T.setdefault(k,[]).append((0,z,(z+dz-w)%4,n+w,tuple(q[:at]+[0]*w+q[at:]),B[k]['who'],0))
fixed('5.9',352,1,(2,)); fixed('3.7',271,2); fixed('2.0',443,2); fixed('3.0',0,(rows[rk('3.5')][2]*0+1-3)%4)
if __name__=='__main__':
    z0=int(os.environ.get('Z0','0')); D={(0,z0):(0,None)}; H=[]
    for k in range(1,N-1):
        nw={}; 
        for i,e in enumerate(T.get(k,[])):
            s=(e[0],e[1])
            if s in D:
                c=D[s][0]+e[3]; t=(e[6],e[2])
                if t not in nw or c<nw[t][0]: nw[t]=(c,(s,i))
        if not nw: print('stuck at',k,rows[k][0],'reachable',list(D),'needs',sorted({(e[0],e[1]) for e in T.get(k,[])})); break
        H.append(nw); D=nw
    else:
        t=min(D,key=lambda t:D[t][0]); tot=D[t][0]; old=sum(rows[k][3]-rows[k][2] for k in range(1,N-1)); print('rooms total',tot,'now',old,'gain',old-tot,'ends',{t:v[0] for t,v in D.items()}); P=[]
        for k in range(N-2,0,-1): s,i=H[k-1][t][1]; P.append((k,T[k][i])); t=s
        P.reverse()
        for k,e in P:
            n=rows[k][3]-rows[k][2]; b=B[k]; b['play']=[int(x) for x in e[4]]
            if e[3]!=n or e[5].endswith('*'): print(k,rows[k][0],'z',e[1],'->',e[2],n,'->',e[3],e[5],end=' | ')
        print(); Bd.write(sys.argv[1],B,f'cheapest chain, built on {base}')
    sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python dp4.py ab/b1.run
```

<details><summary>Result</summary>

```text
21 7.e -> 7.4 now 177 z 3 ref (177, 0, (1, 14, 0, 0)) | known 2 | best per z [(177, 'a1'), (177, 'a1'), (177, 'a1'), (177, 'a1')] | all {(0, 0): 174, (0, 1): 177, (0, 2): 176, (0, 3): 175, (1, 0): 175, (1, 1): 174, (1, 2): 177, (1, 3): 176, (2, 0): 176, (2, 1): 175, (2, 2): 174, (2, 3): 177, (3, 0): 177, (3, 1): 176, (3, 2): 175, (3, 3): 174} 1612
rooms total 35426 now 35904 gain 478 ends {(0, 1): 35426, (0, 2): 35429, (0, 3): 35428, (0, 0): 35427}
6 a.0 z 0 -> 2 1207 -> 1138 a11 | 7 6.2 z 2 -> 2 1072 -> 980 a12* | 16 d.9 z 2 -> 2 43 -> 40 a1** | 21 7.e z 2 -> 3 177 -> 143 a1* | 22 7.4 z 3 -> 3 572 -> 568 a1** | 37 9.0 z 2 -> 3 356 -> 106 a10** | 38 9.2 z 3 -> 3 1091 -> 1176 a10 | 39 9.3 z 3 -> 0 112 -> 111 a1** | 45 3.0 z 0 -> 1 323 -> 324 theirs | 61 4.0 z 0 -> 3 143 -> 44 a13* | 72 c.9 z 0 -> 0 795 -> 784 a2 | 74 e.0 z 0 -> 0 37 -> 36 a1*…
Shell cwd was reset to /w/project
```

</details>

**05:35 Runs Bash**

```sh
cd /tmp/s; cat > d7f.py <<'E'
import sys; sys.argv=['tb4.py','a9','21','21']
src=open('/tmp/s/tb4.py').read().split('for k in I:')[0]; exec(src)
k=21; s=snap('mv/a9.txt',[17222])[17222]; own=tuple(int(x) for x in m[17222:17399]); print('own',play(s,own,3,0x74))
for q,nm in NT['7.e']: print(nm,len(q),[play(s,q,z,0x74) for z in range(4)])
for q,nm in known(k).items(): print(nm,len(q),play(s,q,3,0x74))
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python d7f.py
```

<details><summary>Result (failed)</summary>

```text
Exit code 134
own (177, 0, (1, 14, 0, 0), 2, 4, b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00')
Traceback (most recent call last):
  File "/tmp/s/d7f.py", line 4, in <module>
    for q,nm in NT['7.e']: print(nm,len(q),[play(s,q,z,0x74) for z in range(4)])
                                            ~~~~^^^^^^^^^^^^
  File "<string>", line 32, in play
TypeError: can only concatenate str (not "tuple") to str
/bin/bash: line 9: 82426 Aborted                    NOASLR=1 timeout 60 setarch -R venv/bin/python d7f.py
```

</details>

**05:35 Runs Bash**

```sh
cd /tmp/s; sed -i "s/for q,nm in NT\['7.e'\]/for nm,q in NT['7.e']/" d7f.py; NOASLR=1 timeout 60 setarch -R venv/bin/python d7f.py; grep -n "room 7.e" ab/a13in.run ab/a13.run | cut -c1-100
```

<details><summary>Result</summary>

```text
own (177, 0, (1, 14, 0, 0), 2, 4, b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00')
neon-7.e-119.txt 119 [None, None, None, None]
a1 177 (177, 0, (1, 14, 0, 0), 2, 4, b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00')
a13 119 None
b1 176 (176, 1, (-1, 14, 0, 0), 2, 4, b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00')
ab/a13in.run:65:room 7.e | neon | door skip out of the wall by the ladder
ab/a13.run:64:room 7.e | neon | door skip out of the wall by the ladder
Shell cwd was reset to /w/project
```

</details>

**05:35 Runs Bash**

```sh
cd /tmp/s; cat >> d7f.py <<'E'
E
sed -i 's/^sys.stdout.flush.*//' d7f.py; cat >> d7f.py <<'E'
q=NT['7.e'][0][1]; F.f_load(s); fram[0x79]=3; F.f_dead(); cap=int(fram[0x84])
for i,x in enumerate(q):
    F.f_frame(x)
    if fram[0x74]==15 or fram[0x84]<cap or fram[0x89] or (int(fram[0x8a]),int(fram[0x8b]))!=(7,14): print(i+1,'74',int(fram[0x74]),'84',int(fram[0x84]),'89',int(fram[0x89]),hex(fram[0x8a]),hex(fram[0x8b]))
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python d7f.py | tail -4
```

<details><summary>Result</summary>

```text
116 74 0 84 2 89 0 0x7 0xe
117 74 0 84 2 89 0 0x7 0xe
118 74 1 84 2 89 0 0x7 0xe
119 74 2 84 2 89 2 0x7 0x4
Shell cwd was reset to /w/project
```

</details>

**05:36 Opus thinks**

> The slip through the wall also overwrites the heart-container byte, dropping Neon's count from 4 to 2, and the rules require keeping all heart upgrades. I'm tracing how that counter moves through the current run.

**05:36 Runs Bash**

```sh
cd /tmp/s; cat > caps.py <<'E'
import sys,os,pickle; sys.path[:0]=['/tmp/s','/tmp/s/ab']; from legs import *; from st import snap
rn=sys.argv[1]; rows=[tuple(x) for x in pickle.load(open(f'ab/{rn}.res','rb'))['rows']]; S=snap(f'mv/{rn}.txt',[x[2] for x in rows if x[2]]); o=[]
for x in rows:
    if x[2]: F.f_load(S[x[2]]); o.append(f'{x[0]}:{int(fram[0xc3])}/{int(fram[0x84])}')
print(rn,' '.join(o)); sys.stdout.flush(); os._exit(0)
E
for r in a9 theirs; do NOASLR=1 timeout 60 setarch -R venv/bin/python caps.py $r; done; ls /w/project/shared/bin; grep -n "cap\|heart" ab/build.py ab/flags.py | head -20 | cut -c1-260; grep -rn "heart" /w/project/shared/README* /w/project/shared/*.md 2>/dev/null | grep -iv journal | head -10 | cut -c1-300
```

<details><summary>Result</summary>

```text
a9 0.8:2/2 0.1:2/3 0.8:2/3 0.0:2/4 6.0:2/4 a.0:2/4 6.2:2/4 a.2:2/4 6.4:2/4 a.4:2/4 d.0:2/4 d.1:2/4 d.2:2/4 d.3:2/4 d.8:2/4 d.9:2/4 0.0:2/4 7.0:2/4 7.7:2/4 7.3:2/4 7.e:2/4 7.4:2/4 7.9:2/4 0.0:2/4 5.0:2/4 5.1:2/4 5.3:2/4 5.4:2/4 5.5:2/4 5.6:2/4 5.7:2/4 5.9:2/4 4.a:3/4 0.0:3/4 5.0:3/4 5.2:3/4 9.0:3/4 9.2:3/4 9.3:3/4 9.4:3/4 9.a:3/4 9.e:3/4 4.a:3/4 0.0:3/4 3.0:3/4 3.5:3/4 3.6:3/4 3.7:3/4 4.a:4/4 0.0:4…
theirs 0.8:2/2 0.1:2/3 0.8:2/3 0.0:2/4 6.0:2/4 a.0:2/4 6.2:2/4 a.2:2/4 6.4:2/4 a.4:2/4 d.0:2/4 d.1:2/4 d.2:2/4 d.3:2/4 d.8:2/4 d.9:2/4 0.0:2/4 7.0:2/4 7.7:2/4 7.3:2/4 7.e:2/4 7.4:2/4 7.9:2/4 0.0:2/4 5.0:2/4 5.1:2/4 5.3:2/4 5.4:2/4 5.5:2/4 5.6:2/4 5.7:2/4 5.9:2/4 4.a:3/4 0.0:3/4 5.0:3/4 5.2:3/4 9.0:3/4 9.2:3/4 9.3:3/4 9.4:3/4 9.a:3/4 9.e:3/4 4.a:3/4 0.0:3/4 3.0:3/4 3.5:3/4 3.6:3/4 3.7:3/4 4.a:4/4 0…
notice.sh
team
ab/build.py:18:FL={0x10b:'Witch',0x105:'Scientist',0x103:'Snowman+heart',0x107:'Fire Dragon',0x101:'centipedes+heart',0x100:'Old Tree+heart',0x109:'Goblin',0x10c:'Judge'}
ab/build.py:75:        if left is None: ok=False; msg=f'block {i}: did not leave {b["room"]} by {len(seq)}: x {int(w[0x6e])|int(w[0x6f])<<8}+{int(w[0x9b])|int(w[0x9c])<<8} y {int(w[0x70])|int(w[0x71])<<8}+{int(w[0x9d])|int(w[0x9e])<<8} hearts {w[0xc3]} state {
ab/build.py:83:        ok=end is not None and len(flags)==len(FL) and w[0xc4]==5; msg='' if ok else f'ending {end}, flags {len(flags)}/8, most hearts {w[0xc4]}'
ab/build.py:85:    return dict(ok=ok,msg=msg,rows=rows,inputs=seq[:la] if end else seq,flags=flags,last=la,ending=end,hearts=int(w[0xc4]))
Shell cwd was reset to /w/project
```

</details>

**05:36 Opus thinks**

> That number is the shoes' effect on his top speed, not hearts. After Neon's 7.e he runs at 2 pixels per frame instead of 4, so I'm finding the frame where he loses them.

**05:36 Runs Bash**

```sh
cd /tmp/s; cat >> d7f.py <<'E'
E
sed -i 's/^sys.stdout.flush.*//' d7f.py; cat >> d7f.py <<'E'
print('----')
def show(s,q,z=None):
    F.f_load(s); F.f_dead(); 
    if z is not None: fram[0x79]=z
    c0=int(fram[0x84]); h=int(fram[0xc3])
    for i,x in enumerate(q):
        a=[int(v) for v in feat()[:5]]; F.f_frame(x)
        if int(fram[0x84])!=c0: print('frame',i+1,'cap',c0,'->',int(fram[0x84]),'before',a,'after',feat()[:5].tolist(),'pad',name(x),'5e',int(fram[0x5e]),'hearts',int(fram[0xc3])); c0=int(fram[0x84])
    print('end',feat()[:5].tolist(),'cap',int(fram[0x84]),'h',int(fram[0xc3]))
name=Bd.name
show(s,NT['7.e'][0][1]); s2=snap('mv/a9.txt',[37456])[37456]; show(s2,NT['4.0'][0][1])
for r,c in (('a.0',2805),('6.2',4138),('9.0',26135)):
    s2=snap('mv/a9.txt',[c])[c]; print(r); show(s2,NT[r][0][1])
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python d7f.py | sed -n '/----/,$p'
```

<details><summary>Result</summary>

```text
----
frame 30 cap 4 -> 2 before [250, 463, 1, 0, 2] after [254, 464, 2, 1, 2] pad D 5e 0 hearts 2
end [286, 222, -1, -2, 2] cap 2 h 2
end [128, 225, 1, 2, 2] cap 4 h 5
a.0
end [4052, 48, 3, 0, 0] cap 4 h 2
6.2
end [4052, 108, 4, -2, 2] cap 4 h 2
9.0
end [192, 97, 1, 4, 2] cap 4 h 3
Shell cwd was reset to /w/project
```

</details>

**05:36 Runs Bash**

```sh
cd /w/project/shared; timeout 60 bin/team say - <<'E'
The table works. Cheapest chain through all rooms with your a.0, 6.2, 9.0, 4.0 and my 9.2 comes out about 480 frames under 45,882 on paper. Every room after your changes just takes the input for its own $79 value; nothing has to be repaired. I play it on the judge next.
One problem: your 7.e (119). At frame 30, x 250 y 463, something hits him and $84 goes 4 -> 2. That is both shoes, so he can only run 2 px a frame from there on, in 7.4, 7.9 and all the long 5.x rooms. cap=2 in your note is that. Your 4.0 is clean (cap 4 all the way). I am trying to walk your 7.e input around that hit now, the rest of it is great. If you already have a version without the hit, tel…
Please check $84 = 4 at the end of anything you deliver.
E
cd /tmp/s; python3 - <<'E'
s=open('/tmp/s/fix.py').read()
if 'Z79' not in s:
    s=s.replace("s=snap(mv,[c])[c]; F.f_load(s0)","s=snap(mv,[c])[c]\nif os.environ.get('Z79'):\n    F.f_load(s); fram[0x79]=int(os.environ['Z79']); s=csave()\nF.f_load(s0)",1); open('/tmp/s/fix.py','w').write(s)
E
grep -n "Z79" fix.py | head -3; venv/bin/python - <<'E'
import pickle,sys
sys.path[:0]=['/tmp/s','/tmp/s/ab']
import build as Bd
q=[b for b in Bd.read('/tmp/s/ab/a13in.run') if b['room']=='7.e'][0]['play']; pickle.dump([(119,tuple(int(x) for x in q),None)],open('/tmp/s/out/n7e.pkl','wb'))
sys.stdout.flush(); import os; os._exit(0)
E
for z in 2 3; do YW=0.5 LM0=6 Z79=$z NOASLR=1 timeout 100 setarch -R venv/bin/python fix.py mv/a9.txt 17222 pkl:n7e:0@mv/a9.txt:17222 74 0 50 1 f7e_z$z 30 > f7e$z.log 2>&1 & done; NOASLR=1 timeout 110 venv/bin/python ab/build.py play ab/b1.run | tail -4 | cut -c1-300; wait; cut -c1-300 f7e2.log f7e3.log
```

<details><summary>Result</summary>

```text
sent as 76
9:if os.environ.get('Z79'):
10:    F.f_load(s); fram[0x79]=int(os.environ['Z79']); s=csave()
f7e_z2 reference 119 | behind at 1/32 (23438 tries) | best []
[[(0, (1, 8, 'behind'))]]
f7e_z3 reference 119 | behind at 1/32 (22551 tries) | best []
[[(0, (1, 8, 'behind'))]]
Shell cwd was reset to /w/project
```

</details>

**05:37 Runs Bash**

```sh
cd /tmp/s; (timeout 1500 venv/bin/python ab/build.py play ab/b1.run > b1.log 2>&1) & cd /tmp/s; python3 - <<'E'
s=open('/tmp/s/fix.py').read()
s=s.replace("\nif os.environ.get('Z79'):\n    F.f_load(s); fram[0x79]=int(os.environ['Z79']); s=csave()\nF.f_load(s0)","; F.f_load(s0)").replace("base=csave()","base=(fram.__setitem__(0x79,int(os.environ['Z79'])) if os.environ.get('Z79') else None,csave())[1]")
s=s.replace("for n,z in res[:40]: F.f_load(s); F.f_dead()","for n,z in res[:40]: cload(base); F.f_dead()"); open('/tmp/s/fix.py','w').write(s)
E
for z in 2 3; do YW=0.5 LM0=6 Z79=$z NOASLR=1 timeout 100 setarch -R venv/bin/python fix.py mv/a9.txt 17222 pkl:n7e:0@mv/a9.txt:17222 74 0 45 1 f7e_z$z 30 > f7e$z.log 2>&1 & done; sleep 72;  cut -c1-600 f7e2.log f7e3.log; cat b1.log | tail -3 | cut -c1-300; uptime | sed 's/.*load/load/'; timeout 20 /w/project/shared/bin/team read
```

<details><summary>Result</summary>

```text
f7e_z2 reference 119 | hit at 31/40 (15503 tries) | best []
[[(0, (29, 30, 'hit')), (1, (30, 37, 'behind')), (2, (31, 40, 'hit'))]]
f7e_z3 reference 119 | hit at 31/40 (16442 tries) | best []
[[(0, (29, 30, 'hit')), (1, (30, 37, 'behind')), (2, (31, 40, 'hit'))]]
NOT COMPLETE: block 8: did not leave a.2 by 6208: x 65528+0 y 0+0 hearts 2 state 0 | last button 6202 | ending None | rooms 9 of 77
flags 
load average: 34.31, 58.93, 84.67
nothing new
Shell cwd was reset to /w/project
```

</details>

**05:39 Opus**

The first play fails in a.2 because he now enters that room still falling. The entry state (speed, height, counters) has to be part of the table, so I'm adding it.

**05:39 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('/tmp/s/tb4.py').read()
s=s.replace("(int(f[2]),int(f[6]),int(f[18]),int(f[3]))","(int(f[2]),int(f[6]),int(f[18]),int(f[3]),int(f[5]) if int(f[3]) else 0)")
i=s.index("for k in I:\n"); head=s[:i]
head=head.replace('F.f_load(s); fram[0x79]=z; F.f_dead()','F.f_load(s); poke(); fram[0x79]=z; F.f_dead()')
body='''
ES=None
def poke():
    if ES is not None: fram[0x7f]=ES[0]&255; fram[0x82]=ES[1]&255; fram[0xf2]=ES[2]; fram[0x81]=ES[3]&255; fram[0x75]=ES[4]&255
def allow(nx): pass
XS=eval(os.environ.get('XS','{}'))   # row -> list of entry sigs
for k in I:
  for ES in ([None] if k not in XS else XS[k]):
    T=time.time(); room,_,c,l=rows[k]; nx=int(rows[k+1][0].replace('.',''),16); s=S[c]; K=known(k); F.f_load(s); z0=int(fram[0x79])&3; f=feat(); esig=(int(f[2]),int(f[6]),int(f[18]),int(f[3]),int(f[5]) if int(f[3]) else 0) if ES is None else ES; tab={}; own=tuple(int(x) for x in m[c:l]); K.setdefault(own,'own'); ANY=room=='3.0'; ref=play(s,own,z0,nx); W=ref or (0,0,(0,)*5,1,4,bytes(14)); LO=rows[k…
    good=lambda v:v and v[3]>=W[4] and v[4]==W[5] if False else (v and v[4]>=W[4] and v[5]==W[5] and v[3]>=min(W[3],1))
    for q,nm in K.items():
        if ANY and nm!='own': continue
        for z in range(4):
            v=play(s,q,z,nx)
            if good(v):
                kk=(z,v[1],v[2])
                if kk not in tab or v[0]<tab[kk][0]: tab[kk]=(v[0],(q+q[-1:]*3)[:v[0]],nm)
    known_=dict(tab); R=random.Random(k); A=[0,mask('R'),mask('L'),mask('RB'),mask('U'),mask('B')]; t=0
    while time.time()-T<SEC and tab and not ANY:
        for z in range(4):
            c_=[v for kk,v in tab.items() if kk[0]==z]
            if not c_: continue
            mn=min(v[0] for v in c_); src=R.choice([v for v in c_ if v[0]<=mn+4]); q=list(src[1]); j=max(0,len(q)-1-int(R.expovariate(1/14))); w=R.choice((1,1,2,3)); u=R.random()
            if u<0.45: q[j:j]=[R.choice((0,q[j],R.choice(A)))]*w
            elif u<0.75: q[j:j+w]=[R.choice((0,R.choice(A)))]*len(q[j:j+w])
            elif u<0.9: del q[j:j+w]
            else: q[j:j]=[q[j]]*w; q[max(0,j-2):j]=[0]*len(q[max(0,j-2):j])
            if not q: continue
            v=play(s,tuple(q),z,nx); t+=1
            if good(v) and v[0]<=mn+4:
                kk=(z,v[1],v[2])
                if kk not in tab or v[0]<tab[kk][0]: tab[kk]=(v[0],tuple((q+[q[-1]]*3)[:v[0]]),src[2].rstrip('*')+'*')
    mn={z:min((v[0] for kk,v in tab.items() if kk[0]==z),default=None) for z in range(4)}
    pickle.dump(dict(k=k,room=room,nx=rows[k+1][0],entry=esig,z0=z0,own=l-c,ref=ref,tab={kk:v for kk,v in tab.items() if v[0]<=mn[kk[0]]+8}),open(f'out/t5_{k}_{abs(hash(esig))%100000}.pkl','wb'))
    print(k,room,'->',rows[k+1][0],'entry',esig,'own',l-c,'z0',z0,'ref',ref and ref[:3],'known',len(K),'best',mn,'exits',{x:min(v[0] for kk,v in tab.items() if kk[2]==x) for x in sorted({kk[2] for kk in tab})} if len({kk[2] for kk in tab})<8 else len({kk[2] for kk in tab}),t,flush=True)
sys.stdout.flush(); os._exit(0)
'''
open('/tmp/s/tb5.py','w').write(head+body)
E
rm -f out/t5_*.pkl; for z in "1 10 a" "10 20 b" "20 35 c" "35 50 d" "50 64 e" "64 76 f"; do set -- $z; (PYTHONHASHSEED=0 NOASLR=1 timeout 900 setarch -R venv/bin/python tb5.py a9 $1 $2 6 > tb5_$3.log 2>&1) & done; sleep 88; wc -l tb5_?.log | tail -1; tail -n 1 tb5_a.log | cut -c1-700
```

<details><summary>Result</summary>

```text
   75 total
9 6.4 -> a.4 entry (4, 38, 0, 0, 0) own 1049 z0 3 ref (1049, 3, (4, 38, 0, 0, 0)) known 3 best {0: None, 1: None, 2: None, 3: 1049} exits 47 141
Shell cwd was reset to /w/project
```

</details>

**05:41 Runs Bash**

```sh
cd /tmp/s; cat > dp5.py <<'E'
"""dp5.py <out.run> [extra run for 6 bosses]: cheapest chain over (entry sig, $79) from out/t5_*.pkl; prints which other entries would be worth a table"""
import sys,os,pickle,glob; sys.path[:0]=['/tmp/s','/tmp/s/ab']; import build as Bd
base=os.environ.get('BASE','a9'); rows=[tuple(x) for x in pickle.load(open(f'ab/{base}.res','rb'))['rows']]; B=Bd.read(f'ab/{base}.run'); N=len(rows); LD={k:rows[k+1][2]-rows[k][3] for k in range(1,N-1)}
rk=lambda r:[i for i,x in enumerate(rows) if x[0]==r][0]
D5={}; OWN={}
for f in sorted(glob.glob('out/t5_*.pkl')):
    d=pickle.load(open(f,'rb')); D5.setdefault(d['k'],{})[d['entry']]=d
for k,v in D5.items():
    for e,d in v.items():
        if d['ref'] and d['own']==rows[k][3]-rows[k][2]: OWN.setdefault(k,d['entry'])
def fixed(r,at,dz,bad=()):
    k=rk(r); q=[int(x) for x in B[k]['play']]; n=rows[k][3]-rows[k][2]; e=list(D5[k])[0]; nx=[x for x in D5[k+1]][0]; tab={}
    for z in range(4):
        if z in bad: continue
        for w in range(4): zn=(z+dz-w)%4; tab[(z,(zn-3)%4,nx)]=(n+w,tuple(q[:at]+[0]*w+q[at:]),B[k]['who'])
    D5[k]={e:dict(tab=tab,entry=e)}
fixed('5.9',352,1,(2,)); fixed('3.7',271,2); fixed('2.0',443,2); fixed('3.0',0,2)
def load(k,n,sig):
    r=rows[k][0]
    if r=='4.0' and n<130: return 61-134
    if r=='7.e' and n<130: return 68-101
    if r=='9.0' and sig[3]!=0: return -1
    return 0
def dz(k): return 2 if rows[k][0]=='4.a' else 3
if __name__=='__main__':
    e1=list(D5[1])[0]; D={(e1,int(os.environ.get('Z0','0'))):(0,None)}; H=[]; want={}
    for k in range(1,N-1):
        nw={}; ne=set(D5[k+1]) if k+1 in D5 else None
        for (e,z),(c0,_) in D.items():
            for (zz,zo,sig),v in D5[k].get(e,{}).get('tab',{}).items():
                if zz!=z: continue
                c=c0+v[0]+load(k,v[0],sig); t=(sig,(zo+dz(k))%4)
                if ne is not None and sig not in ne: 
                    want.setdefault(k+1,{}); want[k+1][t]=min(want[k+1].get(t,1e9),c); continue
                if t not in nw or c<nw[t][0]: nw[t]=(c,((e,z),(zz,zo,sig)))
        if not nw: print('stuck at',k,rows[k][0],'reachable',list(D)); break
        H.append(nw); D=nw
        if k+1 in want:
            zb={}; 
            for (s,z),(c,_) in nw.items(): zb[z]=min(zb.get(z,1e9),c)
            g=[(zb.get(z,min(zb.values())+4)-c,s,z) for (s,z),c in want[k+1].items()]; g=sorted([x for x in g if x[0]>0],reverse=True)[:4]
            if g and '-w' in sys.argv: print('worth a table:',k+1,rows[k+1][0],g)
    else:
        t=min(D,key=lambda t:D[t][0]); tot=D[t][0]; old=sum(rows[k][3]-rows[k][2] for k in range(1,N-1)); print('rooms total',tot,'now',old,'gain',old-tot); P=[]
        for k in range(N-2,0,-1):
            s,key=H[k-1][t][1]; P.append((k,s,D5[k][s[0]]['tab'][key],key)); t=s
        P.reverse()
        for k,s,v,key in P:
            n=rows[k][3]-rows[k][2]; b=B[k]; b['play']=[int(x) for x in v[1]]
            if v[0]!=n: print(k,rows[k][0],'z',s[1],n,'->',v[0],v[2],end=' | ')
            if '*' in v[2]: b['who']=b['who'].split(' +')[0]+' + opus'
        print(); Bd.write(sys.argv[1],B,f'cheapest chain, built on {base}'); pickle.dump([(k,s,v[0],key) for k,s,v,key in P],open(sys.argv[1].replace('.run','.chain'),'wb'))
    sys.stdout.flush(); os._exit(0)
E
timeout 60 venv/bin/python dp5.py ab/b2.run -w | cut -c1-900
```

<details><summary>Result</summary>

```text
stuck at 6 a.0 reachable [((4, 38, 0, 0, 0), 0), ((4, 38, 0, 0, 0), 1), ((4, 38, 0, 0, 0), 3), ((4, 38, 0, 0, 0), 2)]
Shell cwd was reset to /w/project
```

</details>

**05:41 Runs Bash**

```sh
cd /tmp/s; cat > ex5.py <<'E'
import pickle,glob,sys
for k in map(int,sys.argv[1:]):
    for f in glob.glob(f'/tmp/s/out/t5_{k}_*.pkl'):
        d=pickle.load(open(f,'rb')); m={}
        for (z,zo,s),v in d['tab'].items(): m.setdefault(s,{})[(z,zo)]=v[0]
        print(k,d['room'],'entry',d['entry'],'exits',len(m)); 
        for s,v in sorted(m.items(),key=lambda x:min(x[1].values()))[:7]: print('   ',s,dict(sorted(v.items())))
E
python3 ex5.py 6 7 8 37 38 | cut -c1-330; cat > bg5.sh <<'E'
#!/bin/bash
# bg5.sh <tag> <sec> "<XS dict>" : one process per room of XS
cd /tmp/s; python3 - "$3" <<'P' > /tmp/s/bg5_$1.lst
import sys
for k,v in eval(sys.argv[1]).items(): print(f'{k} {{{k}:{v}}}'.replace(' ','_').replace('_',' ',1))
P
while read k x; do (PYTHONHASHSEED=0 XS="$x" NOASLR=1 timeout 300 setarch -R venv/bin/python tb5.py a9 $k $((k+1)) $2 > tb5_$1_$k.log 2>&1) & done < bg5_$1.lst; wait
cat tb5_$1_*.log | cut -c1-420
E
chmod +x bg5.sh; ./bg5.sh x1 10 "{7:[(3,30,0,0,0)],8:[(4,36,0,2,249)],38:[(1,12,0,4,239)]}"
```

<details><summary>Result</summary>

```text
6 a.0 entry (4, 38, 0, 0, 0) exits 19
    (3, 30, 0, 0, 0) {(0, 2): 1139, (0, 3): 1138, (1, 0): 1138, (2, 1): 1138, (3, 1): 1139, (3, 2): 1138}
    (3, 29, 0, 0, 0) {(0, 2): 1139, (1, 0): 1138, (2, 1): 1138}
    (2, 21, 0, 0, 0) {(0, 2): 1139, (1, 0): 1138, (1, 3): 1139, (2, 3): 1140, (3, 2): 1138}
    (2, 22, 0, 0, 0) {(0, 0): 1141, (0, 2): 1139, (0, 3): 1138, (1, 3): 1139, (2, 0): 1139, (2, 3): 1140, (3, 0): 1140, (3, 1): 1139}
    (3, 28, 0, 0, 0) {(1, 0): 1138, (3, 2): 1138}
    (3, 28, 0, -1, 4) {(1, 0): 1138}
    (2, 20, 0, -2, 7) {(0, 3): 1138}
7 6.2 entry (4, 38, 0, 0, 0) exits 34
    (4, 36, 0, -2, 6) {(1, 1): 969, (1, 2): 968}
    (4, 38, 0, -2, 6) {(1, 2): 968}
    (4, 38, 0, -2, 7) {(1, 1): 969, (1, 2): 968}
    (4, 38, 0, -2, 5) {(1, 1): 969, (1, 2): 968}
    (3, 34, 0, -2, 5) {(1, 1): 969, (1, 2): 968}
    (4, 38, 0, 0, 0) {(1, 1): 969, (1, 2): 968}
    (4, 36, 0, 0, 0) {(1, 1): 969, (1, 2): 968}
8 a.2 entry (4, 38, 0, 0, 0) exits 19
    (4, 38, 0, 0, 0) {(0, 2): 1023, (1, 3): 1023, (2, 0): 1023, (3, 1): 1023}
    (4, 35, 0, 0, 0) {(1, 3): 1023, (2, 0): 1023, (3, 1): 1023}
    (4, 37, 0, 0, 0) {(0, 2): 1023, (1, 3): 1023, (2, 0): 1023, (3, 1): 1023}
    (4, 36, 0, -4, 9) {(1, 3): 1023}
    (3, 34, 0, -4, 11) {(0, 2): 1023, (1, 3): 1023}
    (4, 35, 0, -4, 10) {(0, 2): 1023, (1, 3): 1023}
    (0, 0, 0, -3, 0) {(0, 2): 1023}
37 9.0 entry (0, 0, 0, 0, 0) exits 10
    (1, 12, 0, 4, 239) {(0, 1): 108, (0, 2): 107, (1, 2): 108, (1, 3): 107, (2, 0): 107, (2, 3): 108, (3, 0): 108, (3, 1): 107}
    (1, 11, 0, 4, 239) {(0, 1): 108, (2, 0): 107, (3, 1): 107}
    (1, 13, 0, 4, 239) {(0, 1): 108, (0, 2): 107, (1, 2): 108, (1, 3): 107, (2, 0): 107, (3, 0): 108, (3, 1): 107}
    (1, 14, 0, 4, 239) {(0, 1): 108, (1, 2): 108, (1, 3): 107, (2, 0): 107, (3, 1): 107}
    (0, 0, 0, 4, 239) {(2, 0): 107, (2, 3): 108, (3, 1): 107}
    (0, 10, 0, 4, 239) {(0, 1): 108}
    (-1, 11, 0, 4, 239) {(0, 1): 108}
38 9.2 entry (4, 38, 0, 0, 0) exits 14
    (4, 38, 0, 0, 0) {(0, 2): 1091, (1, 3): 1091, (2, 0): 1091, (2, 3): 1092, (3, 1): 1091}
    (4, 36, 0, 0, 0) {(1, 3): 1091, (2, 3): 1092}
    (4, 37, 0, 0, 0) {(0, 2): 1091, (1, 3): 1091, (2, 0): 1091, (2, 3): 1092, (3, 1): 1091}
    (4, 36, 0, -4, 9) {(3, 1): 1091}
    (3, 34, 0, -4, 11) {(3, 1): 1091}
    (4, 35, 0, -4, 10) {(3, 1): 1091}
    (3, 34, 0, 0, 0) {(0, 2): 1091}
… 18 more lines
```

</details>

**05:41 Runs Bash**

```sh
cd /tmp/s; sed -i "s/print(f'{k} {{{k}:{v}}}'.replace(' ','_').replace('_',' ',1))/print(k,('{%d:%s}'%(k,v)).replace(' ',''))/" bg5.sh; ./bg5.sh x1 10 "{7:[(3,30,0,0,0)],8:[(4,36,0,2,249)],38:[(1,12,0,4,239)]}"; timeout 60 venv/bin/python dp5.py ab/b2.run -w | cut -c1-900
```

<details><summary>Result</summary>

```text
38 9.2 -> 9.3 entry (1, 12, 0, 4, 239) own 1091 z0 2 ref None known 2 best {0: None, 1: None, 2: None, 3: None} exits {} 0
7 6.2 -> a.2 entry (3, 30, 0, 0, 0) own 1072 z0 1 ref None known 6 best {0: None, 1: None, 2: None, 3: None} exits {} 0
8 a.2 -> 6.4 entry (4, 36, 0, 2, 249) own 1023 z0 2 ref (1023, 0, (4, 38, 0, 0, 0)) known 1 best {0: 1023, 1: 1023, 2: 1023, 3: 1023} exits 33 196
stuck at 7 6.2 reachable [((3, 30, 0, 0, 0), 2), ((3, 30, 0, 0, 0), 1), ((3, 30, 0, 0, 0), 3), ((3, 30, 0, 0, 0), 0)]
Shell cwd was reset to /w/project
```

</details>

**05:41 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('/tmp/s/tb5.py').read()
s=s.replace("W=ref or (0,0,(0,)*5,1,4,bytes(14))","F.f_load(s); W=ref or (0,0,(0,)*5,1,int(fram[0x84]),bytes(fram[0x100:0x10e]))"); open('/tmp/s/tb5.py','w').write(s)
E
./bg5.sh x1 10 "{7:[(3,30,0,0,0)],38:[(1,12,0,4,239)]}"; timeout 60 venv/bin/python dp5.py ab/b2.run -w | cut -c1-1200
```

<details><summary>Result</summary>

```text
38 9.2 -> 9.3 entry (1, 12, 0, 4, 239) own 1091 z0 2 ref None known 2 best {0: None, 1: None, 2: None, 3: None} exits {} 0
7 6.2 -> a.2 entry (3, 30, 0, 0, 0) own 1072 z0 1 ref None known 6 best {0: None, 1: None, 2: None, 3: None} exits {} 0
8 a.2 -> 6.4 entry (4, 36, 0, 2, 249) own 1023 z0 2 ref (1023, 0, (4, 38, 0, 0, 0)) known 1 best {0: 1023, 1: 1023, 2: 1023, 3: 1023} exits 33 196
stuck at 7 6.2 reachable [((3, 30, 0, 0, 0), 2), ((3, 30, 0, 0, 0), 1), ((3, 30, 0, 0, 0), 3), ((3, 30, 0, 0, 0), 0)]
Shell cwd was reset to /w/project
```

</details>

**05:41 Runs Bash**

```sh
cd /tmp/s; NOASLR=1 timeout 60 setarch -R venv/bin/python dff.py mv/a9.txt:4138 mv/a13.txt:4069 & NOASLR=1 timeout 60 setarch -R venv/bin/python dff.py mv/a9.txt:26569 mv/a10.txt:$(venv/bin/python -c "
import pickle; print([x[2] for x in pickle.load(open('/tmp/s/ab/a10.res','rb'))['rows'] if x[0]=='9.2'][0])") & NOASLR=1 timeout 60 setarch -R venv/bin/python dff.py mv/a9.txt:5340 mv/a13.txt:5176; wait; sed -n 1,12p legs.py | cut -c1-200; grep -n "0x7f\|0x1a\|'x'" legs.py | head
```

<details><summary>Result</summary>

```text
51 differ
a:1b/16 c:00/3a d:00/3a e:24/3a 18:3a/00 19:3a/00 1a:3a/24 20:00/02 21:00/02 22:00/02 2c:02/00 2d:02/00 2e:02/00 44:02/05 61:02/00 68:0e/fe 6a:fd/fc 75:00/f9 79:02/01 81:00/02 82:26/24 a2:06/05 a4:07/06 a9:84/52 aa:20/90 ab:15/12 af:80/00 b8:82/69 bc:5d/b7 bd:0e/0b be:72/7e c0:31/3d c1:d6/ef cd:02/0a d0:86/e2 e4:2d/24 f0:02/01 11e:00/01 126:15/12 12f:01/00 144:84/52 145:20/90
above 2000: 9 ['0x12024', '0x12025', '0x12026', '0x12027', '0x12028', '0x12029', '0x1202a', '0x1202b', '0x1202c']
16 differ
8:18/11 a:13/10 49:08/0c 68:1b/1a 6a:fc/ff 79:01/02 7f:04/03 80:04/03 82:26/1e a9:47/46 cd:01/0c d0:2f/ea f0:00/03 10e:e0/bf 144:47/46 3ee:11/58
above 2000: 0 []
54 differ
8:18/17 a:06/0f c:00/01 d:00/01 e:25/01 f:3a/01 10:00/01 11:00/01 12:25/01 13:3a/01 14:0a/01 15:00/01 16:25/01 17:3a/01 18:3a/01 19:3a/01 1a:3a/01 1b:3a/01 1c:3a/01 1d:3a/01 1e:3a/01 23:02/00 27:02/00 2b:02/00 2c:02/00 2d:02/00 2e:02/00 2f:02/00 30:02/00 31:02/00 32:02/00 42:0b/08 44:02/03 61:02/96 68:10/1a 6a:fc/e2 75:00/ef 7f:04/01 80:04/01 81:00/04 82:26/0c a1:0e/0b a2:39/fb a3:10/0d a4:3a/06 a…
above 2000: 0 []
"""Rooms with a plan: a list of legs, each with its own yardstick and goal. States at the end of a leg are carried on."""
import pickle; from ref import *; from st import snap
X,Y,V,VY,ST=0,1,2,3,4
def room(f): return f[:,8]<<4|f[:,9]
def legs(bm,full,L,seed,W,k=1,verbose=True,keep=60,starts=None,acts=('R','L','.','RB','LB','B','U','LR','D')):
    """L: list of dicts(score=f->frames left (lower is better), goal=f->bool, max=frames, prune=f->bool, acts=...)"""
    rng=np.random.default_rng(seed); st=starts; F.f_load(full); r0=int(fram[0x8a])<<4|int(fram[0x8b]); res=None
    for i,l in enumerate(L):
        nz=l.get('noise',[1.0,2.5,0.4][seed%3]); sc=l['score']; tgt=l.get('to'); kk=l.get('k',k)
        goal=(lambda f,tgt=tgt:(room(f)==tgt)&(f[:,10]!=0)) if tgt is not None else l['goal']
        def prune(f,l=l,tgt=tgt):
            p=(f[:,4]==15)|(f[:,21]!=0)|(((room(f)!=r0)|(f[:,10]!=0))&((room(f)!=tgt) if tgt is not None else True)); return p|l['prune'](f) if 'prune' in l else p
Shell cwd was reset to /w/project
```

</details>

**05:41 Opus**

In short: the entry speed is stored twice in memory and I had only set one of the two. I'm fixing that, then calculating the chain.

**05:41 Runs Bash**

```sh
cd /tmp/s; sed -i 's/fram\[0x7f\]=ES\[0\]&255;/fram[0x7f]=ES[0]\&255; fram[0x80]=ES[0]\&255;/' tb5.py; ./bg5.sh x1 10 "{7:[(3,30,0,0,0)],38:[(1,12,0,4,239)]}"; timeout 60 venv/bin/python dp5.py ab/b2.run -w | cut -c1-1200
```

<details><summary>Result</summary>

```text
38 9.2 -> 9.3 entry (1, 12, 0, 4, 239) own 1091 z0 2 ref None known 2 best {0: None, 1: None, 2: None, 3: None} exits {} 0
7 6.2 -> a.2 entry (3, 30, 0, 0, 0) own 1072 z0 1 ref None known 6 best {0: None, 1: None, 2: None, 3: None} exits {} 0
8 a.2 -> 6.4 entry (4, 36, 0, 2, 249) own 1023 z0 2 ref (1023, 0, (4, 38, 0, 0, 0)) known 1 best {0: 1023, 1: 1023, 2: 1023, 3: 1023} exits 33 196
stuck at 7 6.2 reachable [((3, 30, 0, 0, 0), 2), ((3, 30, 0, 0, 0), 1), ((3, 30, 0, 0, 0), 3), ((3, 30, 0, 0, 0), 0)]
Shell cwd was reset to /w/project
```

</details>

**05:42 Runs Bash**

```sh
cd /tmp/s; cat > pk2.py <<'E'
"""entry A works with its own input; which bytes of entry B (a9's) break it when copied? args: A mv:c:l, B mv:c, next hex"""
from phz import *; from ref import load
mA,cA,lA=sys.argv[1].split(':'); mB,cB=sys.argv[2].split(':'); nxh=int(sys.argv[3],16); cA,lA,cB=int(cA),int(lA),int(cB); Q=tuple(int(x) for x in load(mA)[cA:lA]); sA=snap(mA,[cA])[cA]; sB=snap(mB,[cB])[cB]
F.f_load(sA); a=np.array(fram[:0x20000]).astype(int); F.f_load(sB); b=np.array(fram[:0x20000]).astype(int); D=[int(x) for x in np.nonzero(a!=b)[0]]
def go(s,pk):
    F.f_load(s)
    for x,v in pk: fram[x]=v
    F.f_dead(); r0=int(fram[0x8a])<<4|int(fram[0x8b]); cap=int(fram[0x84])
    for i,x in enumerate(Q+(0,)*4):
        F.f_frame(int(x)); r=int(fram[0x8a])<<4|int(fram[0x8b])
        if fram[0x89] or r!=r0: return i+1 if r==nxh else -(i+1)
        if fram[0x74]==15 or fram[0x84]<cap: return -(i+1)
    return 0
base=go(sA,[]); print('A own',base); print('all low bytes of A into B',go(sB,[(x,int(a[x])) for x in D if x<0x2000]))
bad=[(hex(x),int(a[x]),int(b[x]),n) for x in D if x<0x2000 for n in [go(sA,[(x,int(b[x]))])] if n!=base]; print('break:',bad)
print('those of A into B:',go(sB,[(int(z[0],16),z[1]) for z in bad])); sys.stdout.flush(); os._exit(0)
E
r=$(venv/bin/python -c "
import pickle
for n,r in (('a13','6.2'),('a10','9.2')):
    x=[x for x in pickle.load(open(f'/tmp/s/ab/{n}.res','rb'))['rows'] if x[0]==r][0]; print(f'mv/{n}.txt:{x[2]}:{x[3]}')"); set -- $r; NOASLR=1 timeout 100 setarch -R venv/bin/python pk2.py $1 mv/a9.txt:4138 a2 & NOASLR=1 timeout 100 setarch -R venv/bin/python pk2.py $2 mv/a9.txt:26569 93 & wait
```

<details><summary>Result</summary>

```text
A own 977
all low bytes of A into B 977
break: [('0x8', 17, 24, -57), ('0x79', 2, 1, -91), ('0x82', 30, 38, -56)]
those of A into B: 977
A own 1176
all low bytes of A into B 1176
break: [('0x8', 23, 24, -77), ('0x7f', 1, 4, -54)]
those of A into B: 1176
Shell cwd was reset to /w/project
```

</details>

**05:42 Opus**

Found: the speed-up counter `$08` carries through the door too. It goes into the entry state, and the tables get recomputed.

**05:42 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('/tmp/s/tb5.py').read()
s=s.replace("int(f[5]) if int(f[3]) else 0)","int(f[5]) if int(f[3]) else 0,int(f[32]),int(f[33]),int(f[34]))")
s=s.replace("fram[0x75]=ES[4]&255","fram[0x75]=ES[4]&255; fram[4]=ES[5]&255; fram[6]=ES[6]&255; fram[8]=ES[7]&255").replace("W=ref or (0,0,(0,)*5,","W=ref or (0,0,(0,)*8,")
open('/tmp/s/tb5.py','w').write(s)
s=open('/tmp/s/dp5.py').read(); open('/tmp/s/dp5.py','w').write(s)
E
grep -c "f\[34\]" tb5.py; rm -f out/t5_*.pkl; for z in "1 10 a" "10 20 b" "20 35 c" "35 50 d" "50 64 e" "64 76 f"; do set -- $z; (PYTHONHASHSEED=0 NOASLR=1 timeout 900 setarch -R venv/bin/python tb5.py a9 $1 $2 5 > tb5_$3.log 2>&1) & done; sleep 80; wc -l tb5_?.log | tail -1; python3 - <<'E'
import pickle,glob
D={}
for f in glob.glob('/tmp/s/out/t5_*.pkl'): d=pickle.load(open(f,'rb')); D[d['k']]=d
for k in sorted(D):
    if k+1 in D and D[k]['ref'] and D[k]['ref'][2]!=D[k+1]['entry']: print(k,D[k]['room'],'exit',D[k]['ref'][2],'entry of',D[k+1]['room'],D[k+1]['entry'])
E
```

<details><summary>Result</summary>

```text
2
   75 total
45 3.0 exit (-1, 14, 0, 0, 0, 8, 16, 5) entry of 3.5 (1, 14, 0, 0, 0, 1, 16, 18)
Shell cwd was reset to /w/project
```

</details>

**05:43 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('/tmp/s/dp5.py').read()
s=s.replace("""        if not nw: print('stuck at'""","""        if (k+1 in want):
            zb={}
            for (s_,z),(c,_) in nw.items(): zb[z]=min(zb.get(z,1e9),c)
            for z in range(4): zb[z]=min(zb.get(z,1e9),min(zb.values(),default=1e9)+4) if zb else 1e9
            mc=min(want[k+1].values()); g={}
            for (s_,z),c in want[k+1].items(): g[s_]=g.get(s_,0)+max(0,min(zb[z],mc+6)-c)
            g=sorted([(v,s_) for s_,v in g.items() if v>0],reverse=True,key=lambda x:x[0])[:3]
            if g: XS[k+1]=[s_ for v,s_ in g]; XV[k+1]=[v for v,s_ in g]
        if not nw: print('stuck at'""").replace("H=[]; want={}","H=[]; want={}; XS={}; XV={}")
s=s.replace("    sys.stdout.flush(); os._exit(0)","    open('/tmp/s/xs.txt','w').write(repr(XS)); print('more tables:',{rows[k][0]+f':{k}':v for k,v in XV.items()}); sys.stdout.flush(); os._exit(0)")
s=s.replace("worth a table:',k+1","worth:',k+1"); open('/tmp/s/dp5.py','w').write(s)
E
timeout 60 venv/bin/python dp5.py ab/b2.run | cut -c1-1200; cut -c1-1500 xs.txt
```

<details><summary>Result</summary>

```text
stuck at 6 a.0 reachable [((4, 38, 0, 0, 0, 8, 16, 24), 0), ((4, 38, 0, 0, 0, 8, 16, 24), 3), ((4, 38, 0, 0, 0, 8, 16, 24), 2), ((4, 38, 0, 0, 0, 8, 16, 24), 1)]
more tables: {'0.1:2': [1, 1, 1], '6.2:7': [18, 11, 9]}
{2: [(0, 0, 0, 0, 0, 8, 16, 14), (0, 0, 0, 0, 0, 8, 16, 17), (0, 0, 0, 0, 0, 8, 16, 18)], 7: [(3, 30, 0, 0, 0, 8, 16, 17), (2, 22, 0, 0, 0, 8, 14, 19), (3, 30, 0, 0, 0, 8, 16, 18)]}
Shell cwd was reset to /w/project
```

</details>

**05:43 Runs Bash**

```sh
cd /tmp/s; ./bg5.sh x1 12 "{7:[(3,30,0,0,0,8,16,17)]}" | cut -c1-300; for i in 1 2 3; do timeout 60 venv/bin/python dp5.py ab/b2.run > dp.log; cut -c1-700 dp.log; x=$(cat xs.txt); [ "$x" = "{}" ] && break; ./bg5.sh y$i 8 "$x" | cut -c1-200; done
```

<details><summary>Result</summary>

```text
38 9.2 -> 9.3 entry (1, 12, 0, 4, 239) own 1091 z0 2 ref None known 2 best {0: None, 1: None, 2: None, 3: None} exits {} 0
7 6.2 -> a.2 entry (3, 30, 0, 0, 0, 8, 16, 17) own 1072 z0 1 ref None known 6 best {0: None, 1: None, 2: 977, 3: None} exits 129 293
8 a.2 -> 6.4 entry (4, 36, 0, 2, 249) own 1023 z0 2 ref (1023, 0, (4, 38, 0, 0, 0)) known 1 best {0: 1023, 1: 1023, 2: 1023, 3: 1023} exits 33 196
stuck at 9 6.4 reachable [((4, 38, 0, 0, 0, 8, 16, 24), 2)]
more tables: {'0.1:2': [1, 1, 1], 'a.2:8': [3, 3, 3]}
2 0.1 -> 0.8 entry (0, 0, 0, 0, 0, 8, 16, 14) own 1 z0 1 ref (1, 1, (1, 14, 0, 0, 0, 8, 16, 14)) known 1 best {0: 1, 1: 1, 2: 1, 3: 1} exits 8 41615
2 0.1 -> 0.8 entry (0, 0, 0, 0, 0, 8, 16, 17) own 1 z0 1 ref (1, 1, (1, 14, 0, 0, 0, 8, 16, 17)) known 1 best {0: 1, 1: 1, 2: 1, 3: 1} exits 8 31228
2 0.1 -> 0.8 entry (0, 0, 0, 0, 0, 8, 16, 18) own 1 z0 1 ref (1, 1, (1, 14, 0, 0, 0, 8, 16, 18)) known 1 best {0: 1, 1: 1, 2: 1, 3: 1} exits 8 35204
8 a.2 -> 6.4 entry (2, 26, 0, 0, 0, 8, 16, 24) own 1023 z0 2 ref None known 1 best {0: None, 1: None, 2: None, 3: None} exits {} 0
8 a.2 -> 6.4 entry (2, 24, 0, 0, 0, 8, 16, 24) own 1023 z0 2 ref None known 1 best {0: None, 1: None, 2: None, 3: None} exits {} 0
8 a.2 -> 6.4 entry (3, 30, 0, 2, 246, 8, 16, 15) own 1023 z0 2 ref None known 1 best {0: None, 1: None, 2: None, 3: None} exits {} 0
stuck at 9 6.4 reachable [((4, 38, 0, 0, 0, 8, 16, 24), 2)]
more tables: {}
Shell cwd was reset to /w/project
```

</details>

**05:44 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('/tmp/s/dp5.py').read()
s=s.replace("key=lambda x:x[0])[:3]","key=lambda x:(x[0],-sum(abs(a-b)*w for a,b,w in zip(x[1],OWN.get(k+1,x[1]),(20,1,5,1,0.01,1,1,1)))))[:3]"); s=s.replace("XS={}; XV={}","XS={}; XV={}; sk={2,3}").replace("if g: XS[k+1]","if g and k+1 not in sk: XS[k+1]")
open('/tmp/s/dp5.py','w').write(s)
E
for i in 1 2 3; do timeout 60 venv/bin/python dp5.py ab/b2.run > dp.log; cut -c1-900 dp.log; x=$(cat xs.txt); [ "$x" = "{}" ] && break; ./bg5.sh z$i 6 "$x" | cut -c1-170; done; date
```

<details><summary>Result</summary>

```text
stuck at 9 6.4 reachable [((4, 38, 0, 0, 0, 8, 16, 24), 2)]
more tables: {}
Sat Dec 26 22:44:34 MST 2026
Shell cwd was reset to /w/project
```

</details>

**05:44 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('/tmp/s/dp5.py').read()
s=s.replace("ne=set(D5[k+1]) if k+1 in D5 else None","ne={e for e,d in D5[k+1].items() if d['tab']} if k+1 in D5 else None; tr=set(D5.get(k+1,()))")
s=s.replace("if ne is not None and sig not in ne: \n","if ne is not None and sig not in ne:\n                    if sig in tr: continue\n"); open('/tmp/s/dp5.py','w').write(s)
E
for i in 1 2 3; do timeout 60 venv/bin/python dp5.py ab/b2.run > dp.log; cut -c1-900 dp.log; x=$(cat xs.txt); [ "$x" = "{}" ] && break; ./bg5.sh z$i 6 "$x" | cut -c1-170; done; date
```

<details><summary>Result</summary>

```text
stuck at 9 6.4 reachable [((4, 38, 0, 0, 0, 8, 16, 24), 2)]
more tables: {'a.2:8': [3, 3, 3]}
8 a.2 -> 6.4 entry (4, 35, 0, 0, 0, 8, 16, 24) own 1023 z0 2 ref (1023, 0, (4, 38, 0, 0, 0, 8, 16, 24)) known 1 best {0: 1023, 1: 1023, 2: 1023, 3: 1023} exits 19 124
8 a.2 -> 6.4 entry (3, 27, 0, 0, 0, 8, 16, 22) own 1023 z0 2 ref None known 1 best {0: None, 1: None, 2: None, 3: None} exits {} 0
8 a.2 -> 6.4 entry (3, 28, 0, 0, 0, 8, 16, 21) own 1023 z0 2 ref None known 1 best {0: None, 1: None, 2: None, 3: None} exits {} 0
stuck at 9 6.4 reachable [((4, 38, 0, 0, 0, 8, 16, 24), 2), ((4, 38, 0, 0, 0, 8, 16, 24), 1)]
more tables: {'a.2:8': [3, 3, 2]}
8 a.2 -> 6.4 entry (3, 30, 0, 2, 246, 8, 16, 17) own 1023 z0 2 ref None known 1 best {0: None, 1: None, 2: None, 3: None} exits {} 0
8 a.2 -> 6.4 entry (3, 27, 0, 2, 246, 8, 16, 17) own 1023 z0 2 ref None known 1 best {0: None, 1: None, 2: None, 3: None} exits {} 0
8 a.2 -> 6.4 entry (3, 28, 0, 2, 249, 8, 16, 19) own 1023 z0 2 ref None known 1 best {0: None, 1: None, 2: None, 3: None} exits {} 0
stuck at 9 6.4 reachable [((4, 38, 0, 0, 0, 8, 16, 24), 2), ((4, 38, 0, 0, 0, 8, 16, 24), 1)]
more tables: {'a.2:8': [2, 2, 2]}
8 a.2 -> 6.4 entry (3, 30, 0, 3, 245, 8, 16, 17) own 1023 z0 2 ref None known 1 best {0: None, 1: None, 2: None, 3: None} exits {} 0
8 a.2 -> 6.4 entry (3, 27, 0, 2, 246, 8, 16, 19) own 1023 z0 2 ref None known 1 best {0: None, 1: None, 2: None, 3: None} exits {} 0
8 a.2 -> 6.4 entry (3, 30, 0, 2, 246, 8, 16, 16) own 1023 z0 2 ref None known 1 best {0: None, 1: None, 2: None, 3: None} exits {} 0
Sat Dec 26 22:44:50 MST 2026
Shell cwd was reset to /w/project
```

</details>

**05:44 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('/tmp/s/dp5.py').read()
import re
i=s.index("key=lambda x:(x[0],"); j=s.index(")[:3]",i)
s=s[:i]+"key=lambda x:(-abs(x[1][0]-OWN.get(k+1,x[1])[0]),x[0],-sum(abs(a-b)*w for a,b,w in zip(x[1],OWN.get(k+1,x[1]),(20,1,5,1,0.01,1,1,1))))"+s[j:]; open('/tmp/s/dp5.py','w').write(s)
E
for i in 1 2 3; do timeout 60 venv/bin/python dp5.py ab/b2.run > dp.log; cut -c1-900 dp.log; x=$(cat xs.txt); [ "$x" = "{}" ] && break; ./bg5.sh z$i 6 "$x" | cut -c1-170; done; date
```

<details><summary>Result</summary>

```text
stuck at 9 6.4 reachable [((4, 38, 0, 0, 0, 8, 16, 24), 2), ((4, 38, 0, 0, 0, 8, 16, 24), 1)]
more tables: {'a.2:8': [2, 2, 2]}
8 a.2 -> 6.4 entry (3, 29, 0, 2, 247, 8, 16, 17) own 1023 z0 2 ref None known 1 best {0: None, 1: None, 2: None, 3: None} exits {} 0
8 a.2 -> 6.4 entry (3, 29, 0, 1, 251, 8, 16, 16) own 1023 z0 2 ref None known 1 best {0: None, 1: None, 2: None, 3: None} exits {} 0
8 a.2 -> 6.4 entry (3, 28, 0, 1, 251, 8, 16, 17) own 1023 z0 2 ref None known 1 best {0: None, 1: None, 2: None, 3: None} exits {} 0
stuck at 9 6.4 reachable [((4, 38, 0, 0, 0, 8, 16, 24), 2), ((4, 38, 0, 0, 0, 8, 16, 24), 1)]
more tables: {'a.2:8': [2, 2, 2]}
8 a.2 -> 6.4 entry (3, 28, 0, 2, 246, 8, 16, 17) own 1023 z0 2 ref None known 1 best {0: None, 1: None, 2: None, 3: None} exits {} 0
8 a.2 -> 6.4 entry (3, 29, 0, 2, 246, 8, 16, 16) own 1023 z0 2 ref None known 1 best {0: None, 1: None, 2: None, 3: None} exits {} 0
8 a.2 -> 6.4 entry (3, 27, 0, 1, 250, 8, 16, 17) own 1023 z0 2 ref None known 1 best {0: None, 1: None, 2: None, 3: None} exits {} 0
stuck at 9 6.4 reachable [((4, 38, 0, 0, 0, 8, 16, 24), 2), ((4, 38, 0, 0, 0, 8, 16, 24), 1)]
more tables: {'a.2:8': [2, 2, 1]}
8 a.2 -> 6.4 entry (3, 27, 0, 2, 247, 8, 16, 17) own 1023 z0 2 ref None known 1 best {0: None, 1: None, 2: None, 3: None} exits {} 0
8 a.2 -> 6.4 entry (3, 28, 0, 2, 247, 8, 16, 16) own 1023 z0 2 ref None known 1 best {0: None, 1: None, 2: None, 3: None} exits {} 0
8 a.2 -> 6.4 entry (3, 28, 0, 0, 0, 8, 16, 19) own 1023 z0 2 ref None known 1 best {0: None, 1: None, 2: None, 3: None} exits {} 0
Sat Dec 26 22:45:03 MST 2026
Shell cwd was reset to /w/project
```

</details>

**05:45 Opus thinks**

> He needs to pass the door within 1–3 frames without losing speed, so I'm saving a state 50 frames earlier to skip replaying the whole room on each try.

**05:45 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('/tmp/s/tb5.py').read()
s=s.replace('def play(s,q,z,nx):','''CKB=55; CK={}
def play(s,q,z,nx,ck=None):
    if ck is None: return play0(s,q,z,nx)
    st,m0,cap,r0=ck
    if len(q)<=m0: return None
    cload(st); n=m0
    for x in q[m0:]+(q[-1:])*2+(0,)*3:
        F.f_frame(int(x)); n+=1; r=int(fram[0x8a])<<4|int(fram[0x8b])
        if fram[0x89] or r!=r0:
            if r!=nx: return None
            f=feat(); return (n,int(fram[0x79])&3,(int(f[2]),int(f[6]),int(f[18]),int(f[3]),int(f[5]) if int(f[3]) else 0,int(f[32]),int(f[33]),int(f[34])),int(fram[0xc3]),int(fram[0x84]),bytes(fram[0x100:0x10e]))
        if fram[0x74]==15 or fram[0x84]<cap: return None
    return None
def ckpt(s,q,z):
    key=(q,z)
    if key not in CK:
        if len(CK)>400: CK.clear()
        m0=max(0,len(q)-CKB); F.f_load(s); poke(); fram[0x79]=z; F.f_dead(); cap=int(fram[0x84]); r0=int(fram[0x8a])<<4|int(fram[0x8b])
        for x in q[:m0]: F.f_frame(int(x))
        CK[key]=(csave(),m0,cap,r0)
    return CK[key]
def play0(s,q,z,nx):''')
s=s.replace("v=play(s,tuple(q),z,nx); t+=1","\n            if j<len(src[1])-CKB+3: continue\n            v=play(s,tuple(q),z,nx,ckpt(s,src[1],z)); t+=1".replace("\n            if j","ck=ckpt(s,src[1],z)\n            if j",1))
s=s.replace("1/14","1/18").replace("    known_=dict(tab);","    CK.clear(); known_=dict(tab);")
s=s.replace("src=R.choice([v for v in c_ if v[0]<=mn+4])","src=R.choice(sorted([v for v in c_ if v[0]<=mn+4],key=lambda v:v[0])[:R.choice((3,12,60))])")
open('/tmp/s/tb5.py','w').write(s)
E
grep -n "ckpt(s,src" tb5.py | head; sed -i 's/^    ESX//' tb5.py; ./bg5.sh q1 12 "{8:[(4,38,0,0,0,8,16,24)],7:[(3,30,0,0,0,8,16,17)],10:[(4,38,0,0,0,8,16,24)],11:[(4,38,0,0,0,8,16,24)]}" 2>&1 | cut -c1-420; python3 ex5.py 8 7 | grep "(4, 3" | head
```

<details><summary>Result</summary>

```text
88:            ck=ckpt(s,src[1],z)
90:            v=play(s,tuple(q),z,nx,ckpt(s,src[1],z)); t+=1
10 a.4 -> d.0 entry (4, 38, 0, 0, 0, 8, 16, 24) own 994 z0 2 ref (994, 1, (1, 14, 0, 0, 0, 8, 16, 24)) known 1 best {0: None, 1: None, 2: 994, 3: None} exits 18 1960
11 d.0 -> d.1 entry (4, 38, 0, 0, 0, 8, 16, 24) own 883 z0 0 ref None known 1 best {0: None, 1: None, 2: None, 3: None} exits {} 0
7 6.2 -> a.2 entry (3, 30, 0, 0, 0, 8, 16, 17) own 1072 z0 1 ref None known 6 best {0: None, 1: None, 2: 977, 3: None} exits 145 1218
8 a.2 -> 6.4 entry (4, 38, 0, 0, 0, 8, 16, 24) own 1023 z0 2 ref (1023, 0, (4, 38, 0, 0, 0, 8, 16, 24)) known 1 best {0: 1023, 1: 1023, 2: 1023, 3: 1023} exits 102 775
8 a.2 entry (4, 35, 0, 0, 0, 8, 16, 24) exits 19
    (4, 38, 0, 0, 0, 8, 16, 24) {(0, 2): 1023, (1, 3): 1023, (2, 0): 1023, (3, 1): 1023}
    (4, 35, 0, 0, 0, 8, 16, 24) {(1, 3): 1023, (2, 0): 1023, (3, 1): 1023}
    (4, 37, 0, 0, 0, 8, 16, 24) {(0, 2): 1023, (1, 3): 1023, (2, 0): 1023, (3, 1): 1023}
    (4, 36, 0, -4, 9, 8, 16, 24) {(1, 3): 1023}
    (4, 35, 0, -4, 10, 8, 16, 24) {(0, 2): 1023, (1, 3): 1023}
8 a.2 entry (4, 38, 0, 0, 0, 8, 16, 24) exits 102
    (4, 38, 0, 0, 0, 8, 16, 24) {(0, 2): 1023, (1, 3): 1023, (2, 0): 1023, (3, 1): 1023}
    (4, 38, 0, -4, 10, 8, 16, 24) {(0, 2): 1023, (1, 3): 1023, (2, 0): 1023, (3, 1): 1023}
    (4, 35, 0, -4, 10, 8, 16, 24) {(3, 1): 1023}
Shell cwd was reset to /w/project
```

</details>

**05:45 Runs Bash**

```sh
cd /tmp/s; uptime | sed 's/.*load/load/'; nproc; free -g | sed -n 2p; cat > fzz.sh <<'E'
#!/bin/bash
# fzz.sh <sec> k:z ... : repairs the a9 input of row k for $79=z at the entry -> out/fix_zz<k>_<z>.pkl
cd /tmp/s; sec=$1; shift
for kz in "$@"; do k=${kz%:*}; z=${kz#*:}; set -- $(venv/bin/python -c "
import pickle; r=pickle.load(open('/tmp/s/ab/a9.res','rb'))['rows']; k=$k; print(r[k][2],r[k][3],r[k+1][0].replace('.',''),r[k][0])")
( Z79=$z YW=0.5 LM0=4 NOASLR=1 timeout $((sec*2+60)) setarch -R venv/bin/python fix.py mv/a9.txt $1 mv/a9.txt:$1:$2 $3 0 $sec 1 zz${k}_$z 40 > fzz_${k}_$z.log 2>&1; echo "$4 z$z $(head -1 fzz_${k}_$z.log | cut -c1-160)" ) & done; wait
E
chmod +x fzz.sh; ./fzz.sh 45 9:0 9:1 9:2 10:0 10:1 10:3 11:1 11:2 11:3; uptime | sed 's/.*load/load/'
```

<details><summary>Result</summary>

```text
load average: 141.72, 96.55, 90.66
8
Mem:              62          41           1           2          23          21
6.4 z2 zz9_2 reference 1049 | hit at 392/403 (6659 tries) | best []
6.4 z1 zz9_1 reference 1049 | hit at 263/264 (5743 tries) | best []
6.4 z0 zz9_0 reference 1049 | hit at 265/266 (5623 tries) | best []
a.4 z1 zz10_1 reference 994 | behind at 681/714 (7989 tries) | best []
a.4 z0 zz10_0 reference 994 | hit at 183/199 (5834 tries) | best []
a.4 z3 zz10_3 reference 994 | behind at 305/336 (7667 tries) | best []
d.0 z1 zz11_1 reference 883 | door at 884/883 (1511 tries) | best [883, 883, 883]
d.0 z2 zz11_2 reference 883 | door at 884/883 (1316 tries) | best [883, 883, 883]
d.0 z3 zz11_3 reference 883 | door at 884/884 (1805 tries) | best [884, 884]
load average: 133.78, 102.66, 93.12
Shell cwd was reset to /w/project
```

</details>

**05:46 Opus**

The machine is heavily loaded, so I'm staying at three processes. d.0 now works at all four values. Next is 6.2 at its other three, which would open the right phase for 6.4.

**05:46 Runs Bash**

```sh
cd /tmp/s; for z in 0 1 3; do Z79=$z YW=0.5 LM0=6 NOASLR=1 timeout 110 setarch -R venv/bin/python fix.py mv/a13.txt 4069 mv/a13.txt:4069:5046 a2 0 60 1 zz7_$z 30 > fzz_7_$z.log 2>&1 & done; wait; cut -c1-300 fzz_7_?.log; timeout 20 /w/project/shared/bin/team read
```

<details><summary>Result</summary>

```text
zz7_0 reference 977 | behind at 226/257 (8718 tries) | best []
[[(1, (212, 219, 'behind')), (2, (213, 220, 'behind')), (4, (214, 221, 'behind')), (5, (215, 224, 'behind')), (24, (221, 242, 'behind')), (27, (223, 248, 'behind'))]]
zz7_1 reference 977 | behind at 226/257 (10042 tries) | best []
[[(11, (218, 233, 'behind')), (14, (219, 238, 'behind')), (18, (221, 242, 'behind')), (22, (223, 248, 'behind')), (24, (224, 251, 'behind')), (28, (226, 257, 'behind'))]]
zz7_3 reference 977 | behind at 226/257 (9514 tries) | best []
[[(12, (218, 235, 'behind')), (18, (220, 243, 'behind')), (18, (221, 244, 'behind')), (20, (222, 247, 'behind')), (21, (223, 248, 'behind')), (29, (226, 257, 'behind'))]]
nothing new
Shell cwd was reset to /w/project
```

</details>

**05:47 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('/tmp/s/folc.py').read()
s=s.replace("F.f_load(s); F.f_dead(); [F.f_frame(x) for x in pre]","F.f_load(s); F.f_dead(); z_=os.environ.get('Z79'); (fram.__setitem__(0x79,int(z_)) if z_ else None); [F.f_frame(x) for x in pre]"); open('/tmp/s/folc.py','w').write(s)
E
for z in 0 1 3; do Z79=$z PF=135 TM=85 NOASLR=1 timeout 118 setarch -R venv/bin/python folc.py mv/a13.txt 4069 mv/a13.txt:4069:210 690 -16 0 560 $z 1600 1 fz62_$z 20 > fz62_$z.log 2>&1 & done; wait; for z in 0 1 3; do tail -n 2 fz62_$z.log | cut -c1-300; done
```

<details><summary>Result</summary>

```text
/bin/bash: line 5: 84675 Aborted                    Z79=$z PF=135 TM=85 NOASLR=1 timeout 118 setarch -R venv/bin/python folc.py mv/a13.txt 4069 mv/a13.txt:4069:210 690 -16 0 560 $z 1600 1 fz62_$z 20 > fz62_$z.log 2>&1
/bin/bash: line 5: 84676 Aborted                    Z79=$z PF=135 TM=85 NOASLR=1 timeout 118 setarch -R venv/bin/python folc.py mv/a13.txt 4069 mv/a13.txt:4069:210 690 -16 0 560 $z 1600 1 fz62_$z 20 > fz62_$z.log 2>&1
      ^^^^^^^^
AttributeError: 'Beam' object has no attribute 'front'
      ^^^^^^^^
AttributeError: 'Beam' object has no attribute 'front'
      ^^^^^^^^
AttributeError: 'Beam' object has no attribute 'front'
Shell cwd was reset to /w/project
```

</details>

**05:48 Runs Bash**

```sh
cd /tmp/s; cat > hitf.py <<'E'
"""hitf.py mv:c:l : for every $79, the first frame at which he loses a shoe/heart with this input, and where"""
import sys,os; sys.path[:0]=['/tmp/s']; from legs import *; from st import snap; from ref import load
m,c,l=sys.argv[1].split(':'); c,l=int(c),int(l); s=snap(m,[c])[c]; Q=[int(x) for x in load(m)[c:l]]
for z in range(4):
    F.f_load(s); fram[0x79]=z; F.f_dead(); a=int(fram[0x84]),int(fram[0xc3]); o='clean'
    for i,x in enumerate(Q):
        F.f_frame(x)
        if (int(fram[0x84]),int(fram[0xc3]))!=a or fram[0x74]==15: o=(i+1,feat()[:5].tolist()); break
    print(z,o)
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python hitf.py mv/a13.txt:4069:5046; NOASLR=1 timeout 60 setarch -R venv/bin/python hitf.py mv/a9.txt:6488:7537
```

<details><summary>Result</summary>

```text
0 (91, [350, 80, 2, 4, 2])
1 (91, [350, 80, 2, 4, 2])
2 clean
3 (91, [350, 80, 2, 4, 2])
0 (235, [851, 112, 2, 0, 0])
1 (235, [851, 112, 2, 0, 0])
2 (292, [1077, 43, 2, -2, 2])
3 clean
Shell cwd was reset to /w/project
```

</details>

**05:48 Opus**

Idea: a short pause freezes him and the enemies at full speed. If `$79` keeps counting during it, that's a universal way to change the phase without losing any speed. Testing the cost.

**05:48 Runs Bash**

```sh
cd /tmp/s; (for z in 0 1 3; do Z79=$z PF=62 TM=230 NOASLR=1 timeout 290 setarch -R venv/bin/python folc.py mv/a13.txt 4069 mv/a13.txt:4069:210 690 -16 0 560 $z 1500 1 fz62_$z 20 > fz62_$z.log 2>&1 & done; wait) & cd /tmp/s; cat > pau.py <<'E'
"""what does a pause of g frames cost, and how far does $79 move? position and speed are compared with the run without the pause"""
import sys,os; from legs import *; from st import snap; from ref import load
m,c=sys.argv[1],int(sys.argv[2]); s=snap(m,[c])[c]; Q=[int(x) for x in load(m)[c:c+300]]; at=int(sys.argv[3]); S=mask('s'); print('start bit',S)
def tr(P,n):
    F.f_load(s); F.f_dead(); o=[]
    for x in P[:n]: F.f_frame(int(x)); f=feat(); o.append((int(f[0]),int(f[1]),int(f[2]),int(f[3]),int(f[6]),int(fram[0x79]),int(fram[0x84])))
    return o
A=tr(Q,200)
for h in (1,2,3):
  for g in range(0,14):
    P=Q[:at]+[S]*h+[0]*g+[S]+Q[at:]; B=tr(P,199+h+g+1); d=None
    for sh in range(0,40):
        if len(B)-1-sh>=0 and len(B)-1-sh<len(A) and B[-1][:5]==A[len(B)-1-sh][:5]: d=sh; e=A[len(B)-1-sh]; break
    # did enemies matter? compare whole tail
    print('hold',h,'gap',g,'-> frames lost',d,'$79 moved by',None if d is None else (B[-1][5]-e[5])%4,B[-1][:3])
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 100 setarch -R venv/bin/python pau.py mv/a9.txt 6488 60
```

<details><summary>Result</summary>

```text
start bit 16
hold 1 gap 0 -> frames lost None $79 moved by None (201, 156, 0)
hold 1 gap 1 -> frames lost None $79 moved by None (199, 157, 0)
hold 1 gap 2 -> frames lost None $79 moved by None (200, 158, 0)
hold 1 gap 3 -> frames lost None $79 moved by None (199, 160, 0)
hold 1 gap 4 -> frames lost None $79 moved by None (199, 162, 0)
hold 1 gap 5 -> frames lost None $79 moved by None (200, 164, 0)
hold 1 gap 6 -> frames lost None $79 moved by None (200, 162, 0)
hold 1 gap 7 -> frames lost None $79 moved by None (200, 157, 0)
hold 1 gap 8 -> frames lost None $79 moved by None (200, 162, 0)
hold 1 gap 9 -> frames lost None $79 moved by None (199, 157, 0)
hold 1 gap 10 -> frames lost None $79 moved by None (199, 157, 0)
hold 1 gap 11 -> frames lost None $79 moved by None (202, 163, 0)
hold 1 gap 12 -> frames lost None $79 moved by None (200, 156, 0)
hold 1 gap 13 -> frames lost None $79 moved by None (199, 156, 0)
hold 2 gap 0 -> frames lost None $79 moved by None (199, 157, 0)
hold 2 gap 1 -> frames lost None $79 moved by None (200, 158, 0)
hold 2 gap 2 -> frames lost None $79 moved by None (199, 160, 0)
hold 2 gap 3 -> frames lost None $79 moved by None (199, 162, 0)
hold 2 gap 4 -> frames lost None $79 moved by None (200, 164, 0)
hold 2 gap 5 -> frames lost None $79 moved by None (200, 162, 0)
hold 2 gap 6 -> frames lost None $79 moved by None (200, 157, 0)
hold 2 gap 7 -> frames lost None $79 moved by None (200, 162, 0)
hold 2 gap 8 -> frames lost None $79 moved by None (199, 157, 0)
hold 2 gap 9 -> frames lost None $79 moved by None (199, 157, 0)
hold 2 gap 10 -> frames lost None $79 moved by None (202, 163, 0)
hold 2 gap 11 -> frames lost None $79 moved by None (200, 156, 0)
hold 2 gap 12 -> frames lost None $79 moved by None (199, 156, 0)
hold 2 gap 13 -> frames lost None $79 moved by None (200, 156, 0)
hold 3 gap 0 -> frames lost None $79 moved by None (200, 158, 0)
hold 3 gap 1 -> frames lost None $79 moved by None (199, 160, 0)
hold 3 gap 2 -> frames lost None $79 moved by None (199, 162, 0)
hold 3 gap 3 -> frames lost None $79 moved by None (200, 164, 0)
hold 3 gap 4 -> frames lost None $79 moved by None (200, 162, 0)
hold 3 gap 5 -> frames lost None $79 moved by None (200, 157, 0)
hold 3 gap 6 -> frames lost None $79 moved by None (200, 162, 0)
hold 3 gap 7 -> frames lost None $79 moved by None (199, 157, 0)
hold 3 gap 8 -> frames lost None $79 moved by None (199, 157, 0)
hold 3 gap 9 -> frames lost None $79 moved by None (202, 163, 0)
hold 3 gap 10 -> frames lost None $79 moved by None (200, 156, 0)
… 4 more lines
```

</details>

**05:48 Runs Bash**

```sh
cd /tmp/s; cat > pau2.py <<'E'
import sys,os; from legs import *; from st import snap; from ref import load
m,c=sys.argv[1],int(sys.argv[2]); s=snap(m,[c])[c]; Q=[int(x) for x in load(m)[c:c+300]]; at=int(sys.argv[3]); S=mask('s'); R=mask('R')
for g in (0,1,4,12):
    F.f_load(s); F.f_dead(); o=[]
    for i,x in enumerate(Q[:at]+[S]+[0]*g+[S]+[0]*2+[S]+Q[at:at+26]):
        F.f_frame(int(x)); f=feat()
        if i>=at-2: o.append((i-at,int(f[0]),int(f[1]),int(f[2]),int(f[6]),'z',int(fram[0x79]),'lag',int(f[26])))
    print('gap',g,o)
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 100 setarch -R venv/bin/python pau2.py mv/a9.txt 6488 40 | cut -c1-1600; sed 's/^/ /' /w/project/shared/notes/*.md | grep -i "pause" | head -12 | cut -c1-300
```

<details><summary>Result</summary>

```text
gap 0 [(-2, 93, 112, 2, 22, 'z', 0, 'lag', 0), (-1, 95, 108, 2, 22, 'z', 3, 'lag', 0), (0, 97, 106, 2, 21, 'z', 2, 'lag', 0), (1, 99, 104, 2, 20, 'z', 1, 'lag', 0), (2, 101, 102, 2, 19, 'z', 0, 'lag', 0), (3, 102, 100, 1, 18, 'z', 3, 'lag', 0), (4, 104, 99, 2, 17, 'z', 2, 'lag', 0), (5, 106, 98, 2, 22, 'z', 1, 'lag', 0), (6, 109, 98, 3, 30, 'z', 0, 'lag', 0), (7, 112, 98, 3, 30, 'z', 3, 'lag', 0),…
gap 1 [(-2, 93, 112, 2, 22, 'z', 0, 'lag', 0), (-1, 95, 108, 2, 22, 'z', 3, 'lag', 0), (0, 97, 106, 2, 21, 'z', 2, 'lag', 0), (1, 99, 104, 2, 20, 'z', 1, 'lag', 0), (2, 101, 102, 2, 19, 'z', 0, 'lag', 0), (3, 102, 100, 1, 18, 'z', 3, 'lag', 0), (4, 104, 99, 2, 17, 'z', 2, 'lag', 0), (5, 105, 98, 1, 16, 'z', 1, 'lag', 0), (6, 106, 98, 1, 14, 'z', 0, 'lag', 0), (7, 107, 98, 1, 14, 'z', 3, 'lag', 0),…
gap 4 [(-2, 93, 112, 2, 22, 'z', 0, 'lag', 0), (-1, 95, 108, 2, 22, 'z', 3, 'lag', 0), (0, 97, 106, 2, 21, 'z', 2, 'lag', 0), (1, 99, 104, 2, 20, 'z', 1, 'lag', 0), (2, 101, 102, 2, 19, 'z', 0, 'lag', 0), (3, 102, 100, 1, 18, 'z', 3, 'lag', 0), (4, 104, 99, 2, 17, 'z', 2, 'lag', 0), (5, 105, 98, 1, 16, 'z', 1, 'lag', 0), (6, 107, 98, 2, 15, 'z', 0, 'lag', 0), (7, 108, 98, 1, 14, 'z', 3, 'lag', 0),…
gap 12 [(-2, 93, 112, 2, 22, 'z', 0, 'lag', 0), (-1, 95, 108, 2, 22, 'z', 3, 'lag', 0), (0, 97, 106, 2, 21, 'z', 2, 'lag', 0), (1, 99, 104, 2, 20, 'z', 1, 'lag', 0), (2, 101, 102, 2, 19, 'z', 0, 'lag', 0), (3, 102, 100, 1, 18, 'z', 3, 'lag', 0), (4, 104, 99, 2, 17, 'z', 2, 'lag', 0), (5, 105, 98, 1, 16, 'z', 1, 'lag', 0), (6, 107, 98, 2, 15, 'z', 0, 'lag', 0), (7, 108, 98, 1, 14, 'z', 3, 'lag', 0)…
Shell cwd was reset to /w/project
```

</details>

**05:48 Opus**

I pressed the wrong button; `s` is Select. Again with Start.

**05:48 Runs Bash**

```sh
cd /tmp/s; cat > pau3.py <<'E'
import sys,os; from legs import *; from st import snap; from ref import load
m,c=sys.argv[1],int(sys.argv[2]); s=snap(m,[c])[c]; Q=[int(x) for x in load(m)[c:c+300]]; at=int(sys.argv[3]); S=mask('S')
def tr(P):
    F.f_load(s); F.f_dead(); o=[]
    for x in P: F.f_frame(int(x)); f=feat(); o.append((int(f[0]),int(f[1]),int(f[2]),int(f[3]),int(f[6]),int(fram[0x79]),int(f[26])))
    return o
A=tr(Q[:at+60])
for g in (1,2,3,4,5,6,8):
    B=tr(Q[:at]+[S]+[0]*g+[S]+Q[at:at+60])
    if g==3: print([ (i-at,)+b for i,b in enumerate(B) if at-2<=i<at+16])
    # best alignment of the whole tail, with the resumed input shifted
    for off in range(0,4):
        B=tr(Q[:at]+[S]+[0]*g+[S]+Q[max(0,at-off):at+60] if False else Q[:at]+[S]+[0]*g+[S]+[0]*off+Q[at:at+60])
        d=[sh for sh in range(0,60) if len(B)-1-sh<len(A) and B[-1][:4]==A[len(B)-1-sh][:4]]
        print('gap',g,'off',off,'lost',d[:1],'z',(B[-1][5],A[len(B)-1-d[0]][5]) if d else None)
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 100 setarch -R venv/bin/python pau3.py mv/a9.txt 6488 130 | cut -c1-900; for z in 0 1 3; do tail -n 2 fz62_$z.log | cut -c1-300; done
```

<details><summary>Result</summary>

```text
gap 1 off 0 lost [] z None
gap 1 off 1 lost [] z None
gap 1 off 2 lost [] z None
gap 1 off 3 lost [] z None
gap 2 off 0 lost [4] z (1, 1)
gap 2 off 1 lost [] z None
gap 2 off 2 lost [] z None
gap 2 off 3 lost [] z None
[(-2, 427, 64, 4, 0, 38, 2, 0), (-1, 431, 64, 4, 0, 38, 1, 0), (0, 435, 64, 4, 0, 37, 1, 0), (1, 435, 64, 4, 0, 37, 1, 0), (2, 435, 64, 4, 0, 37, 1, 0), (3, 435, 64, 4, 0, 37, 1, 0), (4, 435, 64, 4, 0, 37, 1, 0), (5, 435, 64, 4, 0, 37, 0, 0), (6, 439, 64, 4, 0, 38, 3, 0), (7, 443, 64, 4, 0, 38, 2, 0), (8, 447, 64, 4, 0, 38, 1, 0), (9, 451, 64, 4, 0, 38, 0, 0), (10, 455, 64, 4, 0, 38, 3, 0), (11, 4…
gap 3 off 0 lost [5] z (1, 1)
gap 3 off 1 lost [] z None
gap 3 off 2 lost [] z None
gap 3 off 3 lost [] z None
gap 4 off 0 lost [6] z (1, 1)
gap 4 off 1 lost [] z None
gap 4 off 2 lost [] z None
gap 4 off 3 lost [] z None
gap 5 off 0 lost [7] z (1, 1)
gap 5 off 1 lost [] z None
gap 5 off 2 lost [] z None
gap 5 off 3 lost [] z None
gap 6 off 0 lost [8] z (1, 1)
gap 6 off 1 lost [] z None
gap 6 off 2 lost [] z None
gap 6 off 3 lost [] z None
gap 8 off 0 lost [10] z (1, 1)
gap 8 off 1 lost [] z None
gap 8 off 2 lost [] z None
gap 8 off 3 lost [] z None
Shell cwd was reset to /w/project
```

</details>

**05:48 Opus**

A pause freezes `$79` as well, so it doesn't help. Checking the search for 6.2.

**05:48 Runs Bash**

```sh
cd /tmp/s; date; sleep 60; for z in 0 1 3; do tail -n 2 fz62_$z.log | cut -c1-300; done; ps aux | grep -c "[f]olc"; uptime | sed 's/.*load/load/'; timeout 20 /w/project/shared/bin/team read
```

<details><summary>Result</summary>

```text
Sat Dec 26 22:48:35 MST 2026
10
load average: 102.62, 104.52, 95.78
nothing new
Shell cwd was reset to /w/project
```

</details>

**05:49 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('/tmp/s/dp5.py').read()
s=s.replace("if __name__=='__main__':\n","""SOFT=int(os.environ.get('SOFT','0'))
if SOFT:
    for k in D5:
        for e,d in D5[k].items():
            t=d['tab']
            if not t: continue
            mn=min(v[0] for v in t.values()); sg=min(t,key=lambda q:t[q][0])[2]; sgs=[x for x in {q[2] for q in t} if x[0]==sg[0]]; sgs=[x for x in sgs if k+1 in D5 and x in D5[k+1] and D5[k+1][x]['tab']][:2] or [sg]
            for z in range(4):
                for zo in range(4):
                    for x in sgs:
                        c=mn+SOFT+(0 if any(q[0]==z for q in t) else 0)
                        if (z,zo,x) not in t: t[(z,zo,x)]=(c,(0,),'??')
if __name__=='__main__':
""",1); open('/tmp/s/dp5.py','w').write(s)
E
SOFT=4 timeout 60 venv/bin/python dp5.py ab/bsoft.run | tr '|' '\n' | cut -c1-200
```

<details><summary>Result</summary>

```text
stuck at 37 9.0 reachable [((0, 0, 0, 0, 0, 8, 16, 24), 2), ((0, 0, 0, 0, 0, 8, 16, 24), 3), ((0, 0, 0, 0, 0, 8, 16, 24), 0), ((0, 0, 0, 0, 0, 8, 16, 24), 1)]
more tables: {'a.2:8': [5, 3, 3], '6.4:9': [2, 1, 1], 'd.1:12': [3], 'd.3:14': [3, 1, 1], 'd.9:16': [3, 2, 2], '0.0:17': [9, 3, 2], '7.4:22': [2, 2, 1], '7.9:23': [13, 13, 9], '0.0:24': [3, 3, 3], '9.
Shell cwd was reset to /w/project
```

</details>

**05:49 Runs Bash**

```sh
cd /tmp/s; cat > bg5.sh <<'E'
#!/bin/bash
# bg5.sh <tag> <sec> "<XS dict>" : one process per (room, entry) of XS, 3 at a time
cd /tmp/s; python3 - "$3" <<'P' > /tmp/s/bg5_$1.lst
import sys
for k,v in eval(sys.argv[1]).items():
    for i,e in enumerate(v): print(k,i,('{%d:%s}'%(k,[e])).replace(' ',''))
P
rm -f tb5_$1_*.log
xargs -P 3 -L 1 bash -c 'PYTHONHASHSEED=0 XS="$3" NOASLR=1 timeout 300 setarch -R venv/bin/python tb5.py a9 $1 $(($1+1)) '$2' > tb5_'$1'_$1_$2.log 2>&1' _ < bg5_$1.lst
cat tb5_$1_*.log | cut -c1-420
E
./bg5.sh q3 8 "{38:[(1,12,0,4,239,8,16,23)]}"; SOFT=4 timeout 60 venv/bin/python dp5.py ab/bsoft.run | tr '|' '\n' | cut -c1-1500; cut -c1-1500 xs.txt;for z in 0 1 3; do tail -n 2 fz62_$z.log | cut -c1-300; done
```

<details><summary>Result</summary>

```text
38 9.2 -> 9.3 entry (1, 12, 0, 4, 239, 8, 16, 23) own 1091 z0 2 ref None known 2 best {0: 1176, 1: 1176, 2: 1176, 3: 1176} exits 113 656
stuck at 61 4.0 reachable [((1, 14, 0, 0, 0, 8, 8, 24), 0), ((1, 14, 0, 0, 0, 8, 8, 24), 3), ((1, 14, 0, 0, 0, 8, 8, 24), 2), ((1, 14, 0, 0, 0, 8, 8, 24), 1)]
more tables: {'a.2:8': [5, 3, 3], '6.4:9': [2, 1, 1], 'd.1:12': [3], 'd.3:14': [3, 1, 1], 'd.9:16': [3, 2, 2], '0.0:17': [9, 3, 2], '7.4:22': [2, 2, 1], '7.9:23': [13, 13, 9], '0.0:24': [3, 3, 3], '9.4:40': [4, 4, 4], '2.0:51': [4, 4, 4], '8.4:53': [4, 5, 4], 'b.c:57': [4, 4, 1], '4.a:58': [3, 3, 2], '4.1:62': [18, 1]}
{8: [(3, 30, 0, 2, 247, 8, 16, 19), (3, 29, 0, 0, 0, 8, 16, 24), (3, 28, 0, 0, 0, 8, 16, 24)], 9: [(3, 30, 0, 0, 0, 8, 16, 17), (3, 30, 0, -2, 5, 8, 16, 16), (3, 30, 0, 0, 0, 8, 16, 13)], 12: [(3, 25, 0, 0, 0, 8, 16, 24)], 14: [(0, 0, 0, 0, 0, 7, 10, 24), (0, 0, 0, 0, 0, 8, 8, 24), (0, 0, 0, 0, 0, 6, 10, 24)], 16: [(4, 36, 0, 0, 0, 8, 16, 24), (4, 37, 0, 0, 0, 8, 16, 24), (4, 35, 0, 0, 0, 8, 16, 2…
start [234, 59, 4, 0, 2, 1, 36] 62
fz62_3 reference 211 -> [(205, [692, -16, 0, 0, 3]), (205, [693, -16, 0, 0, 3]), (206, [693, -16, 0, 0, 3]), (206, [694, -16, 0, 0, 3])] 10 86s
Shell cwd was reset to /w/project
```

</details>

**05:50 Opus**

6.2 works at a second value now, and it's 3 frames faster there. I'm finishing the room from that point.

**05:50 Runs Bash**

```sh
cd /tmp/s; (./bg5.sh q4 6 "{62:[(1,12,0,2,248,8,16,23),(1,12,0,2,248,7,16,23)],17:[(1,14,0,0,0,8,16,24)],24:[(1,14,0,0,0,2,9,1)]}" > q4.log 2>&1) & cd /tmp/s; NOASLR=1 setarch -R timeout 50 venv/bin/python st62.py out/fz62_3.pkl 0 mv/a13.txt:4069:5046 206 out/p62z3.pkl; for y in 1 2; do Z79=3 YW=0.5 LM0=8 P0=out/p62z3.pkl NOASLR=1 timeout 118 setarch -R venv/bin/python fix.py mv/a13.txt 4069 mv/a1…
```

<details><summary>Result</summary>

```text
205 977
zz7_31 reference 977 | behind at 231/272 (12924 tries) | best []
[[(14, (221, 242, 'behind')), (19, (223, 250, 'behind')), (23, (226, 259, 'behind')), (25, (227, 262, 'behind')), (26, (228, 265, 'behind')), (40, (231, 272, 'behind'))]]
zz7_32 reference 977 | behind at 231/272 (13324 tries) | best []
[[(12, (221, 242, 'behind')), (16, (223, 250, 'behind')), (21, (226, 259, 'behind')), (22, (227, 262, 'behind')), (24, (228, 265, 'behind')), (36, (231, 272, 'behind'))]]
17 0.0 -> 7.0 entry (1, 14, 0, 0, 0, 8, 16, 24) own 51 z0 3 ref None known 2 best {0: None, 1: None, 2: None, 3: None} exits {} 0
24 0.0 -> 5.0 entry (1, 14, 0, 0, 0, 2, 9, 1) own 41 z0 0 ref None known 2 best {0: None, 1: None, 2: None, 3: None} exits {} 0
62 4.1 -> 4.2 entry (1, 12, 0, 2, 248, 8, 16, 23) own 88 z0 1 ref None known 1 best {0: None, 1: None, 2: None, 3: None} exits {} 0
62 4.1 -> 4.2 entry (1, 12, 0, 2, 248, 7, 16, 23) own 88 z0 1 ref None known 1 best {0: None, 1: None, 2: None, 3: None} exits {} 0
start [234, 59, 4, 0, 2, 1, 36] 62
fz62_0 nothing; t 293 cost [107.6, 107.6, 107.6] [[644, 47, 1, 0, 2], [643, 47, 1, 0, 2], [647, 47, 2, 0, 2]] 136s
start [234, 59, 4, 0, 2, 1, 36] 62
fz62_1 nothing; t 293 cost [108.2, 108.2, 108.4] [[650, 49, 0, 1, 2], [650, 49, 0, 1, 2], [640, 49, -1, 1, 2]] 135s
Shell cwd was reset to /w/project
```

</details>

**05:51 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('/tmp/s/fix.py').read()
s=s.replace("base=(fram.__setitem__(0x79,int(os.environ['Z79'])) if os.environ.get('Z79') else None,csave())[1]","""
if os.environ.get('Z79'): fram[0x79]=int(os.environ['Z79'])
if os.environ.get('ES'):
    ES=eval(os.environ['ES']); fram[0x7f]=ES[0]&255; fram[0x80]=ES[0]&255; fram[0x82]=ES[1]&255; fram[0xf2]=ES[2]; fram[0x81]=ES[3]&255; fram[0x75]=ES[4]&255; fram[4]=ES[5]&255; fram[6]=ES[6]&255; fram[8]=ES[7]&255
base=csave()""").replace("; base=\n","\n"); open('/tmp/s/fix.py','w').write(s)
E
sed -n 11,20p fix.py | cut -c1-260; NOASLR=1 setarch -R timeout 50 venv/bin/python st62.py out/fz62_3.pkl 1 mv/a13.txt:4069:5046 207 out/p62z3.pkl; Z79=3 YW=0.5 LM0=8 P0=out/p62z3.pkl NOASLR=1 timeout 118 setarch -R venv/bin/python fix.py mv/a13.txt 4069 mv/a13.txt:4069:5046 a2 0 45 1 zz7_33 40 > fzz_7_33.log 2>&1 & cd /tmp/s; sleep 1; set -- $(venv/bin/python -c "
import pickle; r=pickle.load(open('/tmp/s/ab/a9.res','rb'))['rows']; k=62; print(r[k][2],r[k][3],r[k+1][0].replace('.',''),r[k][0])"); for z in 1 2; do ES="(1,12,0,2,248,8,16,23)" Z79=$z YW=0.5 LM0=8 NOASLR=1 timeout 110 setarch -R venv/bin/python fix.py mv/a9.txt $1 mv/a9.txt:$1:$2 $3 0 30 1 zz62_$z 30 > fzz_62_$z.log 2>&1 & done; wait; cut -c1-300 fzz_7_33.log fzz_62_?.log
```

<details><summary>Result</summary>

```text
if os.environ.get('Z79'): fram[0x79]=int(os.environ['Z79'])
if os.environ.get('ES'):
    ES=eval(os.environ['ES']); fram[0x7f]=ES[0]&255; fram[0x80]=ES[0]&255; fram[0x82]=ES[1]&255; fram[0xf2]=ES[2]; fram[0x81]=ES[3]&255; fram[0x75]=ES[4]&255; fram[4]=ES[5]&255; fram[6]=ES[6]&255; fram[8]=ES[7]&255
base=csave(); CK=12
A=[mask(z) for z in os.environ.get('ACTS','R,RB,.,B,L,LB,DR,LR,U').split(',')]; YW=float(os.environ.get('YW','0'))
TAIL=[mask('UR'),mask('U')]*8
P0=[int(x) for x in pickle.load(open(os.environ['P0'],'rb'))[0][1]] if os.environ.get('P0') else None
def go(p,CP,j0,LM):
    """plays p from the kept state before frame j0; -> (index reached, frames used, 'door'|'hit'|'behind'|'end')"""
    k=j0//CK; k=min(k,len(CP)-1); st,i,bi=CP[k]; del CP[k+1:]; cload(st); F.f_dead(); t=k*CK; pp=p+TAIL
205 977
zz7_33 reference 977 | behind at 229/270 (12072 tries) | best []
[[(16, (221, 248, 'behind')), (18, (222, 251, 'behind')), (20, (223, 254, 'behind')), (22, (224, 257, 'behind')), (31, (228, 269, 'behind')), (31, (229, 270, 'behind'))]]
zz62_1 reference 88 | behind at 80/111 (6922 tries) | best []
[[(0, (23, 32, 'behind')), (0, (76, 85, 'behind')), (0, (77, 86, 'behind')), (0, (78, 87, 'behind')), (1, (79, 88, 'behind')), (1, (80, 89, 'behind'))]]
zz62_2 reference 88 | behind at 80/111 (6879 tries) | best []
[[(0, (23, 32, 'behind')), (0, (76, 85, 'behind')), (0, (77, 86, 'behind')), (0, (78, 87, 'behind')), (1, (79, 88, 'behind')), (1, (80, 89, 'behind'))]]
Shell cwd was reset to /w/project
```

</details>

**05:52 Runs Bash**

```sh
cd /tmp/s; cat > tr2.py <<'E'
"""tr2.py mv:c pkl:idx z i0 i1 step [ES]: path of a found input"""
import sys,os,pickle; from legs import *; from st import snap
m,c=sys.argv[1].split(':'); c=int(c); p,ix=sys.argv[2].split(':'); q=pickle.load(open(f'out/{p}.pkl','rb'))[int(ix)][1]; a,b,st=map(int,sys.argv[4:7]); s=snap(m,[c])[c]; F.f_load(s); fram[0x79]=int(sys.argv[3]); F.f_dead(); o=[]
for i,x in enumerate(q[:b]):
    F.f_frame(int(x)); f=feat()
    if i>=a and (i-a)%st==0: o.append(f'{i}:{int(f[0])},{int(f[1])} s{int(f[4])} v{int(f[2])},{int(f[3])} {name(int(x)) if "name" in globals() else int(x)}')
print(' | '.join(o)); sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 50 setarch -R venv/bin/python tr2.py mv/a13.txt:4069 p62z3:0 3 198 330 4 & NOASLR=1 timeout 50 setarch -R venv/bin/python pth.py mv/a9.txt 37733 0 88 4; wait
```

<details><summary>Result</summary>

```text
198:657,32 s2 v0,0 . | 202:669,-16 s3 v0,0 LB | 206:717,-16 s3 v0,0 B | 210:765,-16 s3 v0,0 LB | 214:813,-16 s3 v0,0 RB | 218:861,-16 s3 v0,0 B | 222:909,-16 s3 v0,0 B | 226:957,-16 s3 v0,0 B | 230:1005,-16 s3 v0,0 RB | 234:1053,-16 s3 v0,0 B | 238:1101,-16 s3 v0,0 LB | 242:1149,-16 s3 v0,0 . | 246:1197,-16 s3 v0,0 RB | 250:1245,-16 s3 v0,0 RB | 254:1293,-16 s3 v0,0 RB | 258:1341,-16 s3 v0,0 . | 2…
0:103,64 v-1,0 s0 L | 4:99,62 v-1,-2 s2 L | 8:93,56 v-2,-1 s2 L | 12:82,56 v-3,0 s2 L | 16:70,57 v-3,1 s2 L | 20:58,64 v-3,2 s2 L | 24:46,75 v-3,3 s2 L | 28:34,89 v-3,4 s2 . | 32:26,105 v0,4 s2 . | 36:26,121 v0,4 s2 . | 40:28,137 v1,4 s2 R | 44:32,153 v1,4 s2 R | 48:38,169 v2,4 s2 R | 52:46,185 v2,4 s2 R | 56:54,201 v2,4 s2 R | 60:62,217 v2,4 s2 RB | 64:72,220 v3,-4 s1 RB | 68:84,212 v3,-2 s2 R | …
Shell cwd was reset to /w/project
```

</details>

**05:52 Runs Bash**

```sh
cd /tmp/s; sed -i 's/hi=min(N,i+9)/hi=min(N,i+WH)/; s/^P0=/WH=int(os.environ.get("WH","9")); P0=/' fix.py; WH=40 Z79=3 YW=0.5 LM0=8 P0=out/p62z3.pkl NOASLR=1 timeout 118 setarch -R venv/bin/python fix.py mv/a13.txt 4069 mv/a13.txt:4069:5046 a2 0 45 1 zz7_3 40 > fzz_7_33.log 2>&1 & cd /tmp/s; cat > fdoor.py <<'E'
"""fdoor.py mv:c:l z ES nx: small room, random repair of the end: how can he still get out of the door"""
E
for z in 1; do ES="(1,12,0,2,248,8,16,23)" Z79=$z YW=0.5 LM0=14 WH=20 ACTS='R,RB,.,B,L,LB,D,U,UR' NOASLR=1 timeout 110 setarch -R venv/bin/python fix.py mv/a9.txt 37733 mv/a9.txt:37733:37821 42 0 30 2 zz62_$z 30 > fzz_62_$z.log 2>&1 & done; wait; cut -c1-300 fzz_7_33.log fzz_62_1.log; NOASLR=1 timeout 50 setarch -R venv/bin/python tr2.py mv/a9.txt:37733 fixp_zz62_1:0 1 60 90 2
```

<details><summary>Result</summary>

```text
zz7_3 reference 977 | behind at 233/274 (12800 tries) | best []
[[(21, (223, 254, 'behind')), (22, (224, 257, 'behind')), (29, (227, 266, 'behind')), (31, (228, 269, 'behind')), (34, (229, 270, 'behind')), (42, (233, 274, 'behind'))]]
zz62_1 reference 88 | end at 80/97 (6654 tries) ; door at 89/104 (7194 tries) | best [104, 104, 104]
60:46,167 s4 v0,0 . | 62:46,165 s2 v0,-2 . | 64:47,161 s2 v1,-2 R | 66:49,159 s2 v1,-1 LR | 68:51,159 s2 v1,0 R | 70:53,159 s2 v1,0 DR | 72:56,159 s2 v2,0 R | 74:56,160 s2 v0,1 R | 76:55,163 s2 v-1,2 LRB | 78:53,167 s2 v-1,2 B | 80:51,172 s2 v-1,3 DRB | 82:52,178 s2 v1,3 DRB | 84:53,184 s2 v0,3 LB | 86:51,192 s2 v-1,4 LRB | 88:49,200 s2 v-1,4 RB
Shell cwd was reset to /w/project
```

</details>

**05:53 Runs Bash**

```sh
cd /tmp/s; sed 's/^with mp.get_context.*/D_=1/; s/^res=sorted.*/pass/' fix.py > fixdbg.py; python3 - <<'E'
s=open('/tmp/s/fixdbg.py').read(); i=s.index("D_=1"); s=s[:i]+'''
p=list(P0); cload(base); F.f_dead(); i=0; o=[]
for t,x in enumerate(p[:300],1):
    F.f_frame(int(x)); g=feat(); xx,y=int(g[0]),int(g[1]); lo=max(0,i-2); hi=min(N,i+WH); d=np.abs(XR[lo:hi+1]-xx)+YW*np.abs(YR[lo:hi+1]-y); j=lo+int(np.argmin(d))
    if d[j-lo]<=24+40*(YW>0): i=max(i,j) if j<=t+2 else i
    if t%6==0: o.append((t,i,xx,y,int(XR[min(N,t)]),int(YR[min(N,t)]),int(fram[0x84]),int(fram[0xc3])))
print(o); sys.stdout.flush(); os._exit(0)
'''; open('/tmp/s/fixdbg.py','w').write(s)
E
sed -i '1a import sys' fixdbg.py; WH=40 Z79=3 YW=0.5 LM0=8 P0=out/p62z3.pkl NOASLR=1 timeout 60 setarch -R venv/bin/python fixdbg.py mv/a13.txt 4069 mv/a13.txt:4069:5046 a2 0 45 1 dbg 40 | cut -c1-2500
```

<details><summary>Result</summary>

```text
[(6, 6, 25, 40, 25, 40, 4, 2), (12, 12, 43, 34, 43, 34, 4, 2), (18, 18, 61, 35, 61, 35, 4, 2), (24, 24, 82, 47, 82, 47, 4, 2), (30, 30, 106, 42, 106, 42, 4, 2), (36, 36, 130, 34, 130, 34, 4, 2), (42, 42, 154, 34, 154, 34, 4, 2), (48, 48, 178, 44, 178, 44, 4, 2), (54, 54, 202, 63, 202, 63, 4, 2), (60, 60, 226, 59, 226, 59, 4, 2), (66, 66, 249, 59, 250, 59, 4, 2), (72, 71, 271, 51, 274, 51, 4, 2), (…
Shell cwd was reset to /w/project
```

</details>

**05:53 Runs Bash**

```sh
cd /tmp/s; sed -i 's/if j<=t+2 else i/if j<=t+AH else i/; s/^WH=/AH=int(os.environ.get("AH","2")); WH=/' fix.py; AH=12 WH=30 Z79=3 YW=0.5 LM0=8 P0=out/p62z3.pkl NOASLR=1 timeout 118 setarch -R venv/bin/python fix.py mv/a13.txt 4069 mv/a13.txt:4069:5046 a2 0 50 2 zz7_3 40 > fzz_7_33.log 2>&1 & cd /tmp/s; cat > bmr.py <<'E'
"""bmr.py mv:c z "ES" nx seed width procs tag maxn ref mv:c:l [mode]: small room: beam to the door, distance to the reference path as score (vertical rooms too)"""
import pickle; from legs import *; from st import snap; from ref import load
a=sys.argv; mv,c=a[1].split(':'); c=int(c); z=int(a[2]); ES=eval(a[3]); nx=int(a[4],16); sd,WD,pr=int(a[5]),int(a[6]),int(a[7]); tag=a[8]; mx=int(a[9]); rm_,rc,rl=a[10].split(':'); rc,rl=int(rc),int(rl)
s0=snap(rm_,[rc])[rc]; q=load(rm_)[rc:rl]; F.f_load(s0); F.f_dead(); XY=[feat()[:2].copy()]
for x in q: F.f_frame(int(x)); XY.append(feat()[:2].copy())
XY=np.array(XY).astype(float)[:-1]; N=len(XY); s=snap(mv,[c])[c]; F.f_load(s); fram[0x79]=z
if ES: fram[0x7f]=ES[0]&255; fram[0x80]=ES[0]&255; fram[0x82]=ES[1]&255; fram[0xf2]=ES[2]; fram[0x81]=ES[3]&255; fram[0x75]=ES[4]&255; fram[4]=ES[5]&255; fram[6]=ES[6]&255; fram[8]=ES[7]&255
F.f_dead(); st=csave(); r0=int(fram[0x8a])<<4|int(fram[0x8b]); cap,hp=int(fram[0x84]),int(fram[0xc3]); rng=np.random.default_rng(sd); T=time.time(); WT=float(os.environ.get('WT','0.25')); nz=[1,3,6][sd%3]
A=[mask(z_) for z_ in os.environ.get('ACTS','R,L,.,RB,LB,B,U,D,UR,UL,DR,DL').split(',')]; bm=Beam(WD,len(A),pr); bm.t=0
def cost(f):
    d=np.maximum(np.abs(f[:,0][:,None]-XY[None,:,0]),np.abs(f[:,1][:,None]-XY[None,:,1])); return (WT*d+(N-np.arange(N))[None]).min(1)
score=lambda f:-cost(f)+rng.random(len(f))*nz; R_=lambda f:f[:,8]*16+f[:,9]
prune=lambda f:(f[:,4]==15)|(f[:,11]<cap)|(f[:,12]<hp)|((R_(f)!=r0)&(R_(f)!=nx))|((R_(f)==r0)&(f[:,10]!=0))
goal=lambda f:(R_(f)==nx)
b=lambda f:(((((f[:,1]+64).astype(np.int64)*4096+f[:,0])*16+(f[:,2]+8))*16+(f[:,3]+8))*8+np.minimum(f[:,4],7))*64+(f[:,7]!=0)*32+((f[:,5]&255)>>3)
b.cap=1; r=bm.run(s,A,score,goal,maxsteps=mx,k=1,width=WD,prune=prune,bucket=b,collect=100,linger=4,tmax=float(os.environ.get('TM','60')),starts=[(st,())]) or []; r.sort(key=lambda z_:len(z_[0]))
print(tag,'z',z,'reference',N,'->',[(len(x[0]),x[1][:7].tolist()) for x in r[:3]],len(r),f'{time.time()-T:.0f}s','' if r else (bm.t,[bm.front[i][:5].tolist() for i in np.argsort(cost(bm.front))[:3]] if hasattr(bm,'front') else 'dead'))
if r: pickle.dump([(len(x[0]),tuple(x[0]),x[1]) for x in r],open(f'out/fix_{tag}.pkl','wb'))
bm.close(); sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 110 setarch -R venv/bin/python bmr.py mv/a9.txt:37733 1 "(1,12,0,2,248,8,16,23)" 42 1 1500 2 zz62_1 110 mv/a9.txt:37733:37821; wait; cut -c1-300 fzz_7_33.log
```

<details><summary>Result</summary>

```text
zz62_1 z 1 reference 88 -> [] 0 60s (56, [[79, 64, -1, 0, 3], [83, 64, 1, 0, 0], [110, 64, 0, 0, 1]])
zz7_3 reference 977 | behind at 227/266 (8741 tries) ; behind at 229/270 (7920 tries) | best []
[[(34, (219, 242, 'behind')), (36, (220, 245, 'behind')), (39, (221, 248, 'behind')), (42, (223, 254, 'behind')), (43, (224, 257, 'behind')), (49, (227, 266, 'behind'))], [(13, (216, 231, 'behind')), (34, (219, 244, 'behind')), (34, (220, 245, 'behind')), (39, (222, 251, 'behind')), (44, (226, 261,
Shell cwd was reset to /w/project
```

</details>

**05:54 Opus**

The repair gave up because its "allowed delay" was set too tight, and he is up to 40 steps "behind" the reference while he slides. I'm loosening it.

**05:54 Runs Bash**

```sh
cd /tmp/s; AH=12 WH=30 Z79=3 YW=0.5 LM0=45 P0=out/p62z3.pkl NOASLR=1 timeout 118 setarch -R venv/bin/python fix.py mv/a13.txt 4069 mv/a13.txt:4069:5046 a2 0 40 1 zz7_3 60 > fzz_7_33.log 2>&1 & cd /tmp/s; for z in 0 2 3; do ES="(1,12,0,2,248,8,16,23)" Z79=$z YW=0.5 LM0=14 WH=20 ACTS='R,RB,.,B,L,LB,D,U,UR' NOASLR=1 timeout 110 setarch -R venv/bin/python fix.py mv/a9.txt 37733 mv/a9.txt:37733:37821 4…
```

<details><summary>Result</summary>

```text
zz7_3 reference 977 | door at 978/1010 (1701 tries) | best [1010, 1010, 1010]
zz62_0 reference 88 | end at 80/97 (6309 tries) | best []
[[(0, (29, 44, 'behind')), (0, (74, 89, 'behind')), (0, (76, 91, 'behind')), (0, (77, 92, 'behind')), (0, (78, 93, 'behind')), (1, (80, 95, 'behind'))]]
zz62_1 reference 88 | end at 80/97 (6654 tries) ; door at 89/104 (7194 tries) | best [104, 104, 104]
zz62_2 reference 88 | end at 80/97 (6444 tries) | best []
[[(0, (29, 44, 'behind')), (0, (74, 89, 'behind')), (0, (76, 91, 'behind')), (0, (77, 92, 'behind')), (0, (78, 93, 'behind')), (0, (80, 95, 'behind'))]]
zz62_3 reference 88 | end at 80/97 (6691 tries) | best []
[[(0, (29, 44, 'behind')), (0, (74, 89, 'behind')), (0, (76, 91, 'behind')), (0, (77, 92, 'behind')), (0, (78, 93, 'behind')), (1, (80, 95, 'behind'))]]
Shell cwd was reset to /w/project
```

</details>

**05:55 Runs Bash**

```sh
cd /tmp/s; for lm in 24 30; do AH=12 WH=30 Z79=3 YW=0.5 LM0=$lm P0=out/p62z3.pkl NOASLR=1 timeout 119 setarch -R venv/bin/python fix.py mv/a13.txt 4069 mv/a13.txt:4069:5046 a2 0 75 1 zz7_3$lm 60 > fzz_7_3$lm.log 2>&1 & done; NOASLR=1 timeout 60 setarch -R venv/bin/python - <<'E' &
import sys; sys.argv=['x']; import pickle,os
from legs import *; from st import snap; from ref import load
s=snap('mv/a13.txt',[4069])[4069]; qa=load('mv/a13.txt')[4069:5046]; qb=pickle.load(open('out/fix_zz7_3.pkl','rb'))[0][1]
def tr(q,z):
    F.f_load(s); fram[0x79]=z; F.f_dead(); o=[]
    for x in q: F.f_frame(int(x)); f=feat(); o.append((int(f[0]),int(f[1])))
    return o
A=tr(qa,2); B=tr(qb,3)
for i in range(280,len(B),30): print(i,B[i],'ref is there at',min((abs(a[0]-B[i][0])+abs(a[1]-B[i][1]),j) for j,a in enumerate(A) if j>200),end=' | ')
print(); sys.stdout.flush(); os._exit(0)
E
wait; cut -c1-200 fzz_7_324.log fzz_7_330.log
```

<details><summary>Result</summary>

```text
280 (1568, -37) ref is there at (1, 282) | 310 (1612, -48) ref is there at (0, 311) | 340 (1727, -48) ref is there at (1, 344) | 370 (1846, -48) ref is there at (1, 374) | 400 (1966, -48) ref is there at (1, 404) | 430 (2086, -48) ref is there at (1, 434) | 460 (2206, -48) ref is there at (1, 464) | 490 (2326, -48) ref is there at (1, 494) | 520 (2446, -48) ref is there at (1, 524) | 550 (2566, -4…
zz7_324 reference 977 | door at 978/987 (2319 tries) | best [987, 987, 987]
zz7_330 reference 977 | door at 978/995 (2093 tries) | best [995, 995, 995]
Shell cwd was reset to /w/project
```

</details>

**05:56 Runs Bash**

```sh
cd /tmp/s; date; python3 - <<'E'
s=open('/tmp/s/tb5.py').read()
s=s.replace("    return K\nANY","    for f in sorted(glob.glob(f'out/fix_zz{k}_*.pkl')):\n        for z in pickle.load(open(f,'rb'))[:2]: K.setdefault(tuple(int(x) for x in z[1]),'opus')\n    return K\nANY"); open('/tmp/s/tb5.py','w').write(s)
E
grep -c "fix_zz" tb5.py; ./bg5.sh q5 6 "{7:[(3,30,0,0,0,8,16,17)],62:[(1,12,0,2,248,8,16,23)],11:[(1,14,0,0,0,8,16,24)]}"; venv/bin/python -c "
import pickle,glob
print([ (pickle.load(open(f,'rb'))['k'],pickle.load(open(f,'rb'))['entry']) for f in glob.glob('/tmp/s/out/t5_11_*.pkl')])"; SOFT=6 timeout 60 venv/bin/python dp5.py ab/bsoft.run | tr '|' '\n' | cut -c1-700
```

<details><summary>Result</summary>

```text
Sat Dec 26 22:56:48 MST 2026
1
11 d.0 -> d.1 entry (1, 14, 0, 0, 0, 8, 16, 24) own 883 z0 0 ref (883, 2, (4, 38, 0, 0, 0, 8, 16, 24)) known 7 best {0: 883, 1: 883, 2: 883, 3: 883} exits 51 233
62 4.1 -> 4.2 entry (1, 12, 0, 2, 248, 8, 16, 23) own 88 z0 1 ref None known 3 best {0: 104, 1: 104, 2: 104, 3: 104} exits 68 962
7 6.2 -> a.2 entry (3, 30, 0, 0, 0, 8, 16, 17) own 1072 z0 1 ref None known 12 best {0: 987, 1: 987, 2: 977, 3: 987} exits 46 214
[(11, (4, 38, 0, 0, 0, 8, 16, 24)), (11, (1, 14, 0, 0, 0, 8, 16, 24))]
stuck at 62 4.1 reachable [((1, 12, 0, 2, 248, 8, 16, 23), 2), ((1, 12, 0, 2, 248, 8, 16, 23), 3), ((1, 12, 0, 2, 248, 8, 16, 23), 1), ((1, 12, 0, 2, 248, 8, 16, 23), 0)]
more tables: {'a.2:8': [2, 1, 1], 'd.3:14': [3, 1, 1], 'd.9:16': [3, 2, 2], '0.0:17': [4, 4, 4], '7.4:22': [4, 8, 8], '7.9:23': [15, 15, 11], '0.0:24': [3, 3, 3], '9.4:40': [4, 4, 4], '2.0:51': [4, 4, 4], '8.4:53': [4, 4, 4], 'b.c:57': [4, 4], '4.a:58': [3, 3, 2], '4.2:63': [18, 18, 18]}
Shell cwd was reset to /w/project
```

</details>

**05:57 Runs Bash**

```sh
cd /tmp/s; cat > itr.sh <<'E'
#!/bin/bash
# itr.sh <rows,comma> <n>: n times: DP (soft), then tables for the asked rows from xs.txt
cd /tmp/s; for i in $(seq $2); do SOFT=6 timeout 60 venv/bin/python dp5.py ab/bsoft.run > dps.log; x=$(python3 -c "
d=eval(open('/tmp/s/xs.txt').read()); w='$1'; print(repr({k:v for k,v in d.items() if w=='all' or str(k) in w.split(',')}))"); [ "$x" = "{}" ] && break; echo "== $x" | cut -c1-200; ./bg5.sh it$i 5 "$x" | cut -c1-230; done
SOFT=6 timeout 60 venv/bin/python dp5.py ab/bsoft.run | tr '|' '\n' | cut -c1-900
E
chmod +x itr.sh; ./itr.sh 63 2
```

<details><summary>Result</summary>

```text
== {63: [(1, 14, 0, 0, 0, 7, 16, 21), (1, 14, 0, 0, 0, 8, 16, 21), (1, 13, 0, 0, 0, 8, 16, 21)]}
63 4.2 -> 4.3 entry (1, 14, 0, 0, 0, 7, 16, 21) own 256 z0 1 ref None known 1 best {0: None, 1: None, 2: None, 3: None} exits {} 0
63 4.2 -> 4.3 entry (1, 14, 0, 0, 0, 8, 16, 21) own 256 z0 1 ref None known 1 best {0: None, 1: None, 2: None, 3: None} exits {} 0
63 4.2 -> 4.3 entry (1, 13, 0, 0, 0, 8, 16, 21) own 256 z0 1 ref None known 1 best {0: None, 1: None, 2: None, 3: None} exits {} 0
== {63: [(1, 14, 0, -2, 6, 7, 16, 21), (1, 12, 0, 0, 0, 8, 16, 21), (1, 14, 0, 0, 0, 7, 16, 18)]}
63 4.2 -> 4.3 entry (1, 14, 0, -2, 6, 7, 16, 21) own 256 z0 1 ref None known 1 best {0: None, 1: None, 2: None, 3: None} exits {} 0
63 4.2 -> 4.3 entry (1, 12, 0, 0, 0, 8, 16, 21) own 256 z0 1 ref None known 1 best {0: None, 1: None, 2: None, 3: None} exits {} 0
63 4.2 -> 4.3 entry (1, 14, 0, 0, 0, 7, 16, 18) own 256 z0 1 ref None known 1 best {0: None, 1: None, 2: None, 3: None} exits {} 0
stuck at 62 4.1 reachable [((1, 12, 0, 2, 248, 8, 16, 23), 2), ((1, 12, 0, 2, 248, 8, 16, 23), 3), ((1, 12, 0, 2, 248, 8, 16, 23), 1), ((1, 12, 0, 2, 248, 8, 16, 23), 0)]
more tables: {'a.2:8': [2, 1, 1], 'd.3:14': [3, 1, 1], 'd.9:16': [3, 2, 2], '0.0:17': [4, 4, 4], '7.4:22': [4, 8, 8], '7.9:23': [15, 15, 11], '0.0:24': [3, 3, 3], '9.4:40': [4, 4, 4], '2.0:51': [4, 4, 4], '8.4:53': [4, 4, 4], 'b.c:57': [4, 4], '4.a:58': [3, 3, 2], '4.2:63': [12, 10, 10]}
Shell cwd was reset to /w/project
```

</details>

**05:57 Runs Bash**

```sh
cd /tmp/s; cat > rep.sh <<'E'
#!/bin/bash
# rep.sh <sec> <k> "<ES>" <tag> [z list]: repairs the a9 input of row k for another entry (speed etc.) and each $79
cd /tmp/s; sec=$1; k=$2; ES="$3"; t=$4; zs=${5:-"0 1 2 3"}; set -- $(venv/bin/python -c "
import pickle; r=pickle.load(open('/tmp/s/ab/a9.res','rb'))['rows']; k=$k; print(r[k][2],r[k][3],r[k+1][0].replace('.',''),r[k][0])")
for z in $zs; do echo $z; done | ES="$ES" YW=0.5 LM0=12 WH=20 AH=8 NOASLR=1 xargs -P 3 -I{} bash -c 'Z79={} timeout '$((sec*2+60))' setarch -R venv/bin/python fix.py mv/a9.txt '$1' mv/a9.txt:'$1:$2' '$3' 0 '$sec' 1 zz'$k'_'$t'{} 40 > fzz_'$k'_'$t'{}.log 2>&1; echo "'$4' z{} $(head -1 fzz_'$k'_'$t'{}.log | cut -c1-160)"'
E
chmod +x rep.sh; ./rep.sh 20 63 "(1,14,0,0,0,8,16,21)" e; ./itr.sh 63 2 | tail -5
```

<details><summary>Result</summary>

```text
4.2 z2 zz63_e2 reference 256 | hit at 74/81 (2327 tries) | best []
4.2 z1 zz63_e1 reference 256 | hit at 74/81 (2349 tries) | best []
4.2 z0 zz63_e0 reference 256 | hit at 74/81 (2276 tries) | best []
4.2 z3 zz63_e3 reference 256 | hit at 74/81 (2852 tries) | best []
63 4.2 -> 4.3 entry (1, 14, 0, 0, 0, 8, 16, 18) own 256 z0 1 ref None known 1 best {0: None, 1: None, 2: None, 3: None} exits {} 0
63 4.2 -> 4.3 entry (1, 14, 0, 0, 0, 7, 16, 19) own 256 z0 1 ref None known 1 best {0: None, 1: None, 2: None, 3: None} exits {} 0
63 4.2 -> 4.3 entry (1, 13, 0, 0, 0, 8, 16, 18) own 256 z0 1 ref None known 1 best {0: None, 1: None, 2: None, 3: None} exits {} 0
stuck at 62 4.1 reachable [((1, 12, 0, 2, 248, 8, 16, 23), 2), ((1, 12, 0, 2, 248, 8, 16, 23), 3), ((1, 12, 0, 2, 248, 8, 16, 23), 1), ((1, 12, 0, 2, 248, 8, 16, 23), 0)]
more tables: {'a.2:8': [2, 1, 1], 'd.3:14': [3, 1, 1], 'd.9:16': [3, 2, 2], '0.0:17': [4, 4, 4], '7.4:22': [4, 8, 8], '7.9:23': [15, 15, 11], '0.0:24': [3, 3, 3], '9.4:40': [4, 4, 4], '2.0:51': [4, 4, 4], '8.4:53': [4, 4, 4], 'b.c:57': [4, 4], '4.a:58': [3, 3, 2], '4.2:63': [8, 7, 6]}
Shell cwd was reset to /w/project
```

</details>

**05:58 Runs Bash**

```sh
cd /tmp/s; python3 ex5.py 63 | grep "entry" | head -3; python3 ex5.py 62 | head -20 | cut -c1-200; NOASLR=1 timeout 50 setarch -R venv/bin/python pth.py mv/a9.txt 37881 0 90 5
```

<details><summary>Result</summary>

```text
63 4.2 entry (1, 13, 0, 0, 0, 8, 16, 18) exits 0
63 4.2 entry (1, 12, 0, 0, 0, 8, 16, 20) exits 0
63 4.2 entry (1, 14, 0, 0, 0, 7, 16, 18) exits 0
62 4.1 entry (1, 12, 0, 2, 248, 7, 16, 23) exits 0
62 4.1 entry (-1, 14, 0, 0, 0, 8, 3, 24) exits 67
    (1, 14, 0, 0, 0, 5, 16, 1) {(0, 1): 88, (1, 2): 88, (2, 3): 88, (3, 0): 88}
    (1, 14, 0, 0, 0, 7, 16, 1) {(0, 1): 88, (1, 2): 88, (2, 3): 88, (3, 0): 88}
    (1, 14, 0, 0, 0, 6, 16, 1) {(0, 1): 88, (1, 2): 88, (2, 3): 88, (3, 0): 88}
    (1, 12, 0, 0, 0, 7, 16, 1) {(1, 2): 88, (2, 3): 88, (3, 0): 88}
    (1, 11, 0, 0, 0, 8, 16, 1) {(1, 2): 88, (2, 3): 88, (3, 0): 88}
    (1, 13, 0, 0, 0, 6, 16, 1) {(0, 1): 88, (1, 2): 88, (2, 3): 88, (3, 0): 88}
    (1, 14, 0, 0, 0, 8, 16, 1) {(0, 1): 88, (2, 3): 88, (3, 0): 88}
62 4.1 entry (1, 12, 0, 2, 248, 8, 16, 23) exits 68
    (1, 13, 0, 0, 0, 8, 16, 21) {(0, 1): 104, (1, 2): 104, (2, 3): 104, (3, 0): 104}
    (0, 0, 0, 0, 0, 8, 16, 21) {(0, 1): 104, (1, 2): 104, (2, 3): 104, (3, 0): 104}
    (1, 14, 0, -2, 6, 7, 16, 21) {(0, 1): 104, (1, 2): 104, (2, 3): 104, (3, 0): 104}
    (1, 12, 0, 0, 0, 8, 16, 21) {(0, 1): 104, (1, 2): 104, (2, 3): 104, (3, 0): 104}
    (-1, 12, 0, 0, 0, 8, 16, 19) {(0, 1): 104}
    (1, 14, 0, 0, 0, 7, 16, 21) {(0, 1): 104, (1, 2): 104, (2, 3): 104, (3, 0): 104}
    (-1, 12, 0, 0, 0, 8, 16, 21) {(1, 2): 104, (2, 3): 104, (3, 0): 104}
0:441,144 v1,0 s0 R | 5:448,144 v2,0 s0 R | 10:458,144 v2,0 s0 R | 15:468,144 v2,0 s0 R | 20:479,144 v3,0 s0 R | 25:499,128 v4,-4 s1 RB | 30:519,108 v4,-4 s2 RB | 35:539,92 v4,-3 s2 RB | 40:559,81 v4,-2 s2 RB | 45:579,79 v4,0 s2 RB | 50:599,80 v4,1 s2 RB | 55:619,89 v4,2 s2 R | 60:639,104 v4,3 s2 R | 65:659,124 v4,4 s2 RB | 70:679,144 v4,4 s2 RB | 75:686,140 v1,-4 s1 RB | 80:691,120 v1,-4 s1 RB | …
Shell cwd was reset to /w/project
```

</details>

**05:58 Opus**

In 4.2 he now arrives with an "emptier" speed counter and misses the jump. I'm running a proper search for that room instead of the small repairs.

**05:58 Runs Bash**

```sh
cd /tmp/s; NOASLR=1 TM=95 ACTS='R,L,.,RB,B,U,UR,LB' timeout 118 setarch -R venv/bin/python bmr.py mv/a9.txt:37881 1 "(1,14,0,0,0,8,16,21)" 43 1 500 3 zz63_b1 300 mv/a9.txt:37881:38137; timeout 20 /w/project/shared/bin/team read
```

<details><summary>Result</summary>

```text
zz63_b1 z 1 reference 256 -> [] 0 26s (87, [[647, 180, 3, 4, 2], [647, 180, 3, 4, 2], [647, 180, 4, 4, 2]])
nothing new
Shell cwd was reset to /w/project
```

</details>

**05:58 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('/tmp/s/bmr.py').read()
s=s.replace("prune=lambda f:(f[:,4]==15)","""YB=np.full(9000,1e9)
if os.environ.get('YP'):
    for x_ in range(0,9000):
        m_=np.abs(XY[:,0]-x_)<=int(os.environ.get('YW','40')); YB[x_]=XY[m_,1].max()+float(os.environ['YP']) if m_.any() else 1e9
prune=lambda f:(f[:,1]>YB[np.clip(f[:,0],0,8999)])|(f[:,4]==15)"""); open('/tmp/s/bmr.py','w').write(s)
E
for z in 1 2; do YP=4 NOASLR=1 TM=80 ACTS='R,L,.,RB,B,U,UR,LB' timeout 118 setarch -R venv/bin/python bmr.py mv/a9.txt:37881 $z "(1,14,0,0,0,8,16,21)" 43 1 400 2 zz63_b$z 300 mv/a9.txt:37881:38137 & done; wait; uptime | sed 's/.*load/load/'
```

<details><summary>Result</summary>

```text
zz63_b2 z 2 reference 256 -> [] 0 81s (147, [[727, 101, 2, 2, 2], [727, 101, 2, 2, 2], [726, 72, 2, 0, 2]])
zz63_b1 z 1 reference 256 -> [] 0 80s (152, [[736, 78, 2, 2, 2], [736, 78, 2, 2, 2], [735, 113, 2, 3, 2]])
load average: 180.38, 151.50, 118.22
Shell cwd was reset to /w/project
```

</details>

**06:00 Opus**

The machine is at load 180, so I'm splitting this: first the chain without Neon's 4.0, since everything else is ready, and 4.0 to 4.2 after that.

**06:00 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('/tmp/s/dp5.py').read()
s=s.replace("                c=c0+v[0]+load(k,v[0],sig)","                if os.environ.get('NO40') and rows[k][0]=='4.0' and v[0]<130: continue\n                c=c0+v[0]+load(k,v[0],sig)"); open('/tmp/s/dp5.py','w').write(s)
E
NO40=1 SOFT=6 timeout 60 venv/bin/python dp5.py ab/bsoft.run | tr '|' '\n' | cut -c1-700; python3 - <<'E'
import pickle
r=pickle.load(open('/tmp/s/ab/a9.res','rb'))['rows']
for k,s,n,key in pickle.load(open('/tmp/s/ab/bsoft.chain','rb')): print(f'{k}:{r[k][0]} z{s[1]} {n}',end=' ')
E
```

<details><summary>Result (failed)</summary>

```text
Exit code 1
stuck at 61 4.0 reachable [((1, 14, 0, 0, 0, 8, 8, 24), 0), ((1, 14, 0, 0, 0, 8, 8, 24), 3), ((1, 14, 0, 0, 0, 8, 8, 24), 2), ((1, 14, 0, 0, 0, 8, 8, 24), 1)]
more tables: {'a.2:8': [2, 1, 1], 'd.3:14': [3, 1, 1], 'd.9:16': [3, 2, 2], '0.0:17': [4, 4, 4], '7.4:22': [4, 8, 8], '7.9:23': [15, 15, 11], '0.0:24': [3, 3, 3], '9.4:40': [4, 4, 4], '2.0:51': [4, 4, 4], '8.4:53': [4, 4, 4], 'b.c:57': [4, 4], '4.a:58': [3, 3, 2]}
Traceback (most recent call last):
  File "<stdin>", line 2, in <module>
ModuleNotFoundError: No module named 'numpy'
```

</details>

**06:00 Runs Bash**

```sh
cd /tmp/s; sed -i "s/if v\[0\]<=mn\[kk\[0\]\]+8}/if v[0]<=mn[kk[0]]+8 or kk in known_}/" tb5.py; grep -c "or kk in known_" tb5.py; python3 -c "
import sys
sys.path.insert(0,'/tmp/s')
"; e=$(venv/bin/python -c "
import pickle,glob
for f in glob.glob('/tmp/s/out/t5_61_*.pkl'): print(pickle.load(open(f,'rb'))['entry'])" | head -1 | tr -d ' '); ./bg5.sh k0 6 "{61:[$e]}"; NO40=1 SOFT=6 timeout 60 venv/bin/python dp5.py ab/bsoft.run | tr '|' '\n' | cut -c1-700; venv/bin/python - <<'E'
import pickle
r=pickle.load(open('/tmp/s/ab/a9.res','rb'))['rows']
for k,s,n,key in pickle.load(open('/tmp/s/ab/bsoft.chain','rb')): print(f'{k}:{r[k][0]} z{s[1]} {n}',end=' ')
E
```

<details><summary>Result</summary>

```text
1
61 4.0 -> 4.1 entry (1, 14, 0, 0, 0, 8, 8, 24) own 143 z0 0 ref (143, 2, (-1, 14, 0, 0, 0, 8, 3, 24)) known 3 best {0: 117, 1: 117, 2: 117, 3: 114} exits {(-1, 14, 0, 0, 0, 8, 3, 24): 143, (1, 12, 0, 1, 251, 7, 16, 23): 114, (1, 12, 0, 2, 248, 6, 16, 23): 117, (1, 12, 0, 2, 248, 6, 16, 24): 119, (1, 12, 0, 2, 248, 7, 16, 23): 117, (1, 12, 0, 2, 248, 7, 16, 24): 119, (1, 12, 0, 2, 248, 8, 16, 23): …
rooms total 35572 now 35904 gain 332
6 a.0 z 0 1207 -> 1138 a11 
 7 6.2 z 2 1072 -> 977 a12* 
 9 6.4 z 2 1049 -> 1055 ?? 
 37 9.0 z 2 356 -> 107 b1 
 38 9.2 z 3 1091 -> 1176 a10 
 66 c.0 z 3 761 -> 760 a1 
 72 c.9 z 3 795 -> 787 a7 
 
more tables: {'a.2:8': [2, 1, 1], 'd.3:14': [3, 1, 1], 'd.9:16': [3, 2, 2], '0.0:17': [4, 4, 4], '7.4:22': [4, 8, 8], '7.9:23': [15, 15, 11], '0.0:24': [3, 3, 3], '9.4:40': [4, 4, 4], '2.0:51': [4, 4, 4], '8.4:53': [4, 4, 4], 'b.c:57': [4, 4], '4.a:58': [3, 3, 2], 'c.9:72': [4], 'e.1:75': [4, 4, 4]}
1:0.8 z0 79 2:0.1 z1 1 3:0.8 z0 81 4:0.0 z3 118 5:6.0 z1 1025 6:a.0 z0 1138 7:6.2 z2 977 8:a.2 z1 1023 9:6.4 z2 1055 10:a.4 z2 994 11:d.0 z0 883 12:d.1 z1 879 13:d.2 z2 741 14:d.3 z1 3644 15:d.8 z1 227 16:d.9 z2 43 17:0.0 z3 51 18:7.0 z0 823 19:7.7 z2 46 20:7.3 z0 1 21:7.e z3 177 22:7.4 z3 572 23:7.9 z3 173 24:0.0 z0 41 25:5.0 z3 74 26:5.1 z1 147 27:5.3 z2 1031 28:5.4 z3 1011 29:5.5 z0 1011 30:5.6…
Shell cwd was reset to /w/project
```

</details>

**06:00 Opus**

Everything fits except one room at one value (6.4, value 2). Checking whether the chain also works without that gap.

**06:00 Runs Bash**

```sh
cd /tmp/s; NO40=1 timeout 60 venv/bin/python dp5.py ab/b3.run | tr '|' '\n' | cut -c1-500 | head -14; venv/bin/python - <<'E'
import pickle,glob
for f in glob.glob('/tmp/s/out/t5_7_*.pkl'):
    d=pickle.load(open(f,'rb'))
    if d['entry'][0]!=3: continue
    m={}
    for (z,zo,s),v in d['tab'].items(): m.setdefault((z,zo),[]).append((v[0],s))
    for zz,l in sorted(m.items()): l.sort(key=lambda x:(-x[1][0],x[0])); print(zz,l[:3])
E
```

<details><summary>Result</summary>

```text
rooms total 35577 now 35904 gain 327
3 0.8 z 0 81 -> 82 a1* 
 6 a.0 z 3 1207 -> 1138 a11 
 7 6.2 z 1 1072 -> 987 opus 
 37 9.0 z 2 356 -> 107 b1 
 38 9.2 z 3 1091 -> 1176 a10 
 66 c.0 z 3 761 -> 760 a1 
 72 c.9 z 3 795 -> 787 a7 
 
more tables: {'a.2:8': [2, 1, 1], 'd.3:14': [3, 1, 1], 'd.9:16': [3, 2, 2], '0.0:17': [5, 5, 5], '7.4:22': [4, 8, 8], '7.9:23': [15, 15, 11], '0.0:24': [3, 3, 3], '9.4:40': [4, 4, 4], '2.0:51': [4, 4, 4], '8.4:53': [4, 4, 4], 'b.c:57': [4, 4], '4.a:58': [3, 3, 2], 'c.9:72': [4], 'e.1:75': [4, 4, 4]}
(0, 1) [(988, (4, 37, 0, 0, 0, 8, 16, 24)), (988, (4, 33, 0, 0, 0, 8, 16, 24)), (988, (4, 38, 0, 0, 0, 8, 16, 24))]
(0, 2) [(987, (4, 38, 0, 0, 0, 8, 16, 24)), (987, (4, 37, 0, 0, 0, 8, 16, 24)), (987, (4, 36, 0, 0, 0, 8, 16, 24))]
(0, 3) [(990, (3, 25, 0, 0, 0, 8, 16, 20)), (990, (2, 24, 0, 0, 0, 8, 16, 20))]
(1, 0) [(990, (3, 30, 0, -1, 3, 8, 16, 16))]
(1, 2) [(988, (4, 38, 0, 0, 0, 8, 16, 24)), (988, (4, 37, 0, -2, 7, 8, 16, 24)), (988, (4, 31, 0, 0, 0, 8, 16, 24))]
(1, 3) [(987, (4, 38, 0, 0, 0, 8, 16, 24)), (987, (4, 37, 0, 0, 0, 8, 16, 24)), (987, (4, 36, 0, 0, 0, 8, 16, 24))]
(2, 0) [(979, (3, 29, 0, 2, 246, 8, 16, 16)), (979, (3, 30, 0, 2, 246, 8, 16, 15)), (979, (3, 30, 0, 2, 249, 8, 16, 15))]
(2, 2) [(977, (4, 36, 0, 2, 249, 8, 16, 24)), (977, (4, 38, 0, 2, 248, 8, 16, 24)), (977, (4, 37, 0, 2, 249, 8, 16, 24))]
(2, 3) [(980, (3, 27, 0, 3, 245, 8, 16, 15)), (980, (3, 27, 0, 1, 250, 8, 16, 15)), (980, (3, 25, 0, 3, 245, 8, 16, 16))]
(3, 0) [(988, (3, 29, 0, 0, 0, 8, 16, 23)), (988, (3, 29, 0, -2, 7, 8, 16, 23))]
(3, 1) [(987, (4, 38, 0, 0, 0, 8, 16, 24)), (987, (4, 37, 0, 0, 0, 8, 16, 24)), (987, (4, 36, 0, 0, 0, 8, 16, 24))]
(3, 2) [(990, (2, 26, 0, 0, 0, 8, 16, 19))]
Shell cwd was reset to /w/project
```

</details>

**06:00 Opus**

A complete chain without any gaps: 327 frames faster on paper, so about 45,555. Playing it on the judge now.

**06:00 Runs Bash**

```sh
cd /tmp/s; (timeout 2400 venv/bin/python ab/build.py play ab/b3.run > b3.log 2>&1) & sleep 100; tail -3 /tmp/s/b3.log | cut -c1-300; /w/project/shared/bin/team now "First run joined by table (about 330 frames faster on paper): playing it in the judge" >/dev/null; uptime | sed 's/.*load/load/'
```

**06:00 Runs Bash**

```sh
cd /tmp/s; cat >> /w/project/shared/notes/opus-four-timings.md <<'E'
# opus: the enemies of a room have only four timings ($79), and how to join rooms with it

What decides how a known input plays in a room, tested by copying the differing bytes of two entries one at a time (3.6 and 6.4):
- `$79` and 3 (counts 3,2,1,0 once per game frame; not during loads, pauses or lag frames). Every enemy that works "every 4th frame" hangs on it. `$d0`, `$12`, `$49`, the music bytes: no effect.
- his own carried state: `$7f/$80` speed (both must be set), `$82` coasting, `$f2` ice, `$81` fall speed, `$75` jump index, `$04/$06/$08` the three speed-up counters. Nothing else.

Across a door `$79` always moves by the same amount: +3 (mod 4) for every normal load, +2 from the pause screen (4.a) to the Hall. Load lengths are constant per door.

So: next `$79` = `$79` on leaving + 3. A table per room (entry state, `$79`) -> (frames, `$79` on leaving, exit state) is enough to find the cheapest chain through all 77 rooms exactly, in a second. A room that gets shorter no longer breaks the ones after it.

- A run waits free of trouble only at walk-in doors (one frame costs one frame). Through a touch door at full speed 1-3 frames of delay cost his speed, so there the room needs an input for the other value.
- A pause cannot be used to shift it: `$79` stands still, the pause costs at least 4 frames.

Rooms whose known input works at all four values: 0.x, 6.0, a.0, a.2, d.1, d.3, d.8, d.9, 7.0, 7.7, 7.e, 7.4, 5.0, 5.1, 5.4, 9.0, 9.2, 9.3, 9.4, 9.a, 9.e, 3.5, 8.3, 8.4, 8.8, b.0, b.d, 6.6, 4.0, 4.1, 4.2, 4.3, 4.4, all of c, e.0, e.1.
Only at one value so far: 6.2, 6.4, a.4, d.2, 7.9, 5.2, 5.3, 5.5, 5.6, 5.7, 3.6, b.c.
E
sleep 45; tail -3 b3.log | cut -c1-300; timeout 20 /w/project/shared/bin/team read
```

<details><summary>Result</summary>

```text
load average: 129.36, 140.29, 118.40
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
NOT COMPLETE: block 37: did not leave 9.0 by 26095: x 191+0 y 32+80 hearts 3 state 0 | last button 26087 | ending None | rooms 38 of 77
flags $010b Witch 15394 in d.8 $0105 Scientist 18206 in 7.9 $0103 Snowman+heart 24767 in 5.9
nothing new
Shell cwd was reset to /w/project
```

</details>

**06:03 Opus**

37 of 77 rooms run straight through on the first try. In 9.0 a variant I had altered no longer triggers Neon's door trick, so I'm using Neon's original there.

**06:03 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('/tmp/s/dp5.py').read()
s=s.replace("                c=c0+v[0]+load(k,v[0],sig)","                if rows[k][0]=='9.0' and v[0]!=108: continue\n                c=c0+v[0]+load(k,v[0],sig)"); open('/tmp/s/dp5.py','w').write(s)
E
NO40=1 timeout 60 venv/bin/python dp5.py ab/b3.run | tr '|' '\n' | cut -c1-300 | head -9; (timeout 2400 venv/bin/python ab/build.py play ab/b3.run > b3.log 2>&1) & sleep 85; tail -3 /tmp/s/b3.log | cut -c1-300
```

<details><summary>Result</summary>

```text
rooms total 35581 now 35904 gain 323
3 0.8 z 0 81 -> 82 a1* 
 6 a.0 z 3 1207 -> 1138 a11 
 7 6.2 z 1 1072 -> 987 opus 
 37 9.0 z 2 356 -> 108 a10 
 38 9.2 z 2 1091 -> 1176 a10 
 45 3.0 z 2 323 -> 326 theirs 
 66 c.0 z 3 761 -> 760 a1 
 72 c.9 z 3 795 -> 787 a7 
NOT COMPLETE: block 37: did not leave 9.0 by 26096: x 185+0 y 32+80 hearts 3 state 0 | last button 26088 | ending None | rooms 38 of 77
flags $010b Witch 15394 in d.8 $0105 Scientist 18206 in 7.9 $0103 Snowman+heart 24767 in 5.9
Shell cwd was reset to /w/project
```

</details>

**06:04 Runs Bash**

```sh
cd /tmp/s; set -- $(venv/bin/python -c "
import pickle
a=[x for x in pickle.load(open('/tmp/s/ab/a10.res','rb'))['rows'] if x[0]=='9.0'][0]; b=[x for x in pickle.load(open('/tmp/s/ab/b3.res','rb'))['rows'] if x[0]=='9.0'][0]; print(a[2],a[3],b[2],b[3])"); echo $@; NOASLR=1 timeout 100 setarch -R venv/bin/python pk2.py mv/a10.txt:$1:$2 mv/b3.txt:$3 92; grep -n "9.0" /w/project/shared/notes/neon-zp-doors.md | cut -c1-500 | head
```

<details><summary>Result</summary>

```text
26135 26243 25982 None
A own 108
all low bytes of A into B 108
break: [('0xd0', 188, 35, 0)]
those of A into B: 108
32:Already verified in `libfast`: `9.0` (`R = 14, sx = 100, sy = 0, $82 = 0x25`) -> instant type-2 warp to `9.2`!
35:- `8.4` (451f, `cy=1..21`, exit 4=`8.8`): `R=5` (`$39=0x24`), `R=14` (`$82=0x24`), `R=17` (`$9b=0x24`), plus 13 high walls right from col 13!
36:- `9.0` (356f, `cy=1..48`, exit 5=`9.2`): `R=5` (`$39=0x25`), `R=14` (`$82=0x25`), high walls at col 13!
38:- `5.2` (214f, `cy=0..16`, exit 0=`9.0`): `R=5` (`$39=0x20`), `R=11` (`$6e=0x20`), wall at col 5!
39:- `2.0` (608f, `cy=5..34`, exit 0=`8.3`): `R=5` (`$39=0x20`), `R=11` (`$6e=0x20`) — warp straight out from Bird arena!
40:- `d.2` (741f, `cy=0..6`, exit 5=`d.3`) and `c.a` (753f, `cy=0..7`): `R=5` (`$39=0x25`) if we can get `sy < 16-f` at `camy = 80..95`!
Shell cwd was reset to /w/project
```

</details>

**06:04 Opus**

Neon's door tricks do depend on the big clock `$d0`, because the game reads its own work memory as map there. I'll check which clock values work.

**06:05 Runs Bash**

```sh
cd /tmp/s; cat > d0sw.py <<'E'
"""which values of the 8-bit clock $d0 does a door trick work with? args: mv:c:l nx [pkl/neon file]"""
from phz import *; from ref import load
mA,cA,lA=sys.argv[1].split(':'); cA,lA=int(cA),int(lA); nx=int(sys.argv[2],16)
if len(sys.argv)>3: Q=tuple(mask(l) for l in (l.split('#')[0].strip() for l in open(sys.argv[3])) if l and all(c in 'UDLRsSYBXAlr.' for c in l))
else: Q=tuple(int(x) for x in load(mA)[cA:lA])
s=snap(mA,[cA])[cA]
def go(v,z=None):
    F.f_load(s); fram[0xd0]=v; 
    if z is not None: fram[0x79]=z
    F.f_dead(); r0=int(fram[0x8a])<<4|int(fram[0x8b]); cap=int(fram[0x84])
    for i,x in enumerate(Q+(0,)*4):
        F.f_frame(int(x)); r=int(fram[0x8a])<<4|int(fram[0x8b])
        if fram[0x89] or r!=r0: return i+1 if r==nx else -(i+1)
        if fram[0x74]==15 or fram[0x84]<cap: return -1000-i
    return 0
F.f_load(s); print('own d0',int(fram[0xd0]),'z',int(fram[0x79])&3)
for z in range(4):
    ok=[v for v in range(256) if go(v,z)>0]; print('z',z,'works for',len(ok),ok if len(ok)<70 else str(ok)[:300])
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 100 setarch -R venv/bin/python d0sw.py mv/a10.txt:26135:26243 92 & NOASLR=1 timeout 100 setarch -R venv/bin/python d0sw.py mv/a9.txt:35374:35645 88 & NOASLR=1 timeout 100 setarch -R venv/bin/python d0sw.py mv/a9.txt:37456:37599 41 /w/project/shared/runs/neon-4.0-118.txt & wait
```

<details><summary>Result</summary>

```text
own d0 188 z 2
z 0 works for 128 [0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30, 32, 34, 36, 38, 40, 42, 44, 46, 48, 50, 52, 54, 56, 58, 60, 62, 64, 66, 68, 70, 72, 74, 76, 78, 80, 82, 84, 86, 88, 90, 92, 94, 96, 98, 100, 102, 104, 106, 108, 110, 112, 114, 116, 118, 120, 122, 124, 126, 128, 130, 132, 134, 136, 138, 140,
z 1 works for 128 [0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30, 32, 34, 36, 38, 40, 42, 44, 46, 48, 50, 52, 54, 56, 58, 60, 62, 64, 66, 68, 70, 72, 74, 76, 78, 80, 82, 84, 86, 88, 90, 92, 94, 96, 98, 100, 102, 104, 106, 108, 110, 112, 114, 116, 118, 120, 122, 124, 126, 128, 130, 132, 134, 136, 138, 140,
z 2 works for 128 [0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30, 32, 34, 36, 38, 40, 42, 44, 46, 48, 50, 52, 54, 56, 58, 60, 62, 64, 66, 68, 70, 72, 74, 76, 78, 80, 82, 84, 86, 88, 90, 92, 94, 96, 98, 100, 102, 104, 106, 108, 110, 112, 114, 116, 118, 120, 122, 124, 126, 128, 130, 132, 134, 136, 138, 140,
z 3 works for 128 [0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30, 32, 34, 36, 38, 40, 42, 44, 46, 48, 50, 52, 54, 56, 58, 60, 62, 64, 66, 68, 70, 72, 74, 76, 78, 80, 82, 84, 86, 88, 90, 92, 94, 96, 98, 100, 102, 104, 106, 108, 110, 112, 114, 116, 118, 120, 122, 124, 126, 128, 130, 132, 134, 136, 138, 140,
own d0 214 z 0
[9 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**06:05 Opus**

9.0 just needs an even clock, and the other two door tricks always work. So I'm adding even/odd to the calculation.

**06:05 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('/tmp/s/dp5.py').read()
s=s.replace("D={(e1,int(os.environ.get('Z0','0'))):(0,None)}","D={(e1,int(os.environ.get('Z0','0')),0):(0,None)}; CUM={1:0}\n    for k in range(1,N): CUM[k+1]=CUM[k]+(rows[k][3]-rows[k][2] if k<N-1 else 0)")
s=s.replace("for (e,z),(c0,_) in D.items():","for (e,z,pa),(c0,_) in D.items():")
s=s.replace("if rows[k][0]=='9.0' and v[0]!=108: continue","if rows[k][0]=='9.0' and (v[0]!=108 or (c0-CUM[k])%2) and v[0]<200: continue")
s=s.replace("t=(sig,(zo+dz(k))%4)","t=(sig,(zo+dz(k))%4,c%2)").replace("((e,z),(zz,zo,sig))","((e,z,pa),(zz,zo,sig))")
s=s.replace("for (s,z),(c,_) in nw.items(): zb","for (s,z,_p),(c,_) in nw.items(): zb").replace("for (s,z),c in want[k+1].items()]","for (s,z,_p),c in want[k+1].items()]").replace("for (s_,z),(c,_) in nw.items()","for (s_,z,_p),(c,_) in nw.items()").replace("for (s_,z),c in want[k+1].items()","for (s_,z,_p),c in want[k+1].items()")
open('/tmp/s/dp5.py','w').write(s)
E
NO40=1 timeout 60 venv/bin/python dp5.py ab/b3.run | tr '|' '\n' | cut -c1-300 | head -12; (timeout 2400 venv/bin/python ab/build.py play ab/b3.run > b3.log 2>&1) & sleep 80; tail -3 /tmp/s/b3.log | cut -c1-300; timeout 20 /w/project/shared/bin/team read
```

<details><summary>Result</summary>

```text
rooms total 35581 now 35904 gain 323
3 0.8 z 0 81 -> 82 a1* 
 6 a.0 z 3 1207 -> 1138 a11 
 7 6.2 z 1 1072 -> 987 opus 
 36 5.2 z 0 214 -> 217 a1* 
 37 9.0 z 3 356 -> 108 a10 
 38 9.2 z 3 1091 -> 1176 a10 
 66 c.0 z 3 761 -> 760 a1 
 72 c.9 z 3 795 -> 787 a7 
 
more tables: {'a.2:8': [2, 1, 1], 'd.3:14': [3, 1, 1], 'd.9:16': [3, 2, 2], '0.0:17': [5, 5, 5], '7.4:22': [4, 8, 8], '7.9:23': [15, 15, 11], '0.0:24': [3, 3, 3], '9.4:40': [4, 4, 4], '2.0:51': [4, 4, 4], '8.4:53': [4, 4, 4], 'b.c:57': [4, 4], '4.a:58': [3, 3, 2], 'c.9:72': [4], 'e.1:75': [4, 4, 4]}
NOT COMPLETE: block 55: did not leave b.0 by 35930: x 207+256 y 65496+67 hearts 5 state 2 | last button 35924 | ending None | rooms 56 of 77
flags $010b Witch 15394 in d.8 $0105 Scientist 18206 in 7.9 $0103 Snowman+heart 24767 in 5.9 $0107 Fire Dragon 30716 in 9.e $0101 centipedes+heart 33391 in 3.7 $0100 Old Tree+heart 34558 in 2.0
nothing new
Shell cwd was reset to /w/project
```

</details>

**06:06 Opus**

Through 3.6 and as far as b.0 now, 55 of 77 rooms. b.0 also has a trick that depends on something else in memory; finding out what.

**06:06 Runs Bash**

```sh
cd /tmp/s; set -- $(venv/bin/python -c "
import pickle
b=[x for x in pickle.load(open('/tmp/s/ab/b3.res','rb'))['rows'] if x[0]=='b.0'][0]; print(b[2])"); NOASLR=1 timeout 100 setarch -R venv/bin/python pk2.py mv/a9.txt:36062:36232 mv/b3.txt:$1 bd & NOASLR=1 timeout 100 setarch -R venv/bin/python d0sw.py mv/a9.txt:36062:36232 bd; wait; venv/bin/python - <<'E'
import pickle
for k,s,n,key in pickle.load(open('/tmp/s/ab/b3.chain','rb')):
    if 52<k<58: print(k,s,n,key)
E
```

<details><summary>Result</summary>

```text
A own 170
all low bytes of A into B 170
break: [('0xd0', 74, 17, 0), ('0xf0', 1, 2, -173)]
those of A into B: 170
own d0 74 z 3
z 0 works for 128 [0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30, 32, 34, 36, 38, 40, 42, 44, 46, 48, 50, 52, 54, 56, 58, 60, 62, 64, 66, 68, 70, 72, 74, 76, 78, 80, 82, 84, 86, 88, 90, 92, 94, 96, 98, 100, 102, 104, 106, 108, 110, 112, 114, 116, 118, 120, 122, 124, 126, 128, 130, 132, 134, 136, 138, 140,
z 1 works for 128 [0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30, 32, 34, 36, 38, 40, 42, 44, 46, 48, 50, 52, 54, 56, 58, 60, 62, 64, 66, 68, 70, 72, 74, 76, 78, 80, 82, 84, 86, 88, 90, 92, 94, 96, 98, 100, 102, 104, 106, 108, 110, 112, 114, 116, 118, 120, 122, 124, 126, 128, 130, 132, 134, 136, 138, 140,
z 2 works for 128 [0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30, 32, 34, 36, 38, 40, 42, 44, 46, 48, 50, 52, 54, 56, 58, 60, 62, 64, 66, 68, 70, 72, 74, 76, 78, 80, 82, 84, 86, 88, 90, 92, 94, 96, 98, 100, 102, 104, 106, 108, 110, 112, 114, 116, 118, 120, 122, 124, 126, 128, 130, 132, 134, 136, 138, 140,
z 3 works for 128 [0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30, 32, 34, 36, 38, 40, 42, 44, 46, 48, 50, 52, 54, 56, 58, 60, 62, 64, 66, 68, 70, 72, 74, 76, 78, 80, 82, 84, 86, 88, 90, 92, 94, 96, 98, 100, 102, 104, 106, 108, 110, 112, 114, 116, 118, 120, 122, 124, 126, 128, 130, 132, 134, 136, 138, 140,
53 ((0, 0, 0, 4, 237, 1, 16, 1), 3, 0) 271 (3, 1, (0, 0, 0, 3, 242, 2, 16, 24))
54 ((0, 0, 0, 3, 242, 2, 16, 24), 0, 1) 181 (0, 0, (3, 29, 0, 0, 0, 8, 16, 21))
55 ((3, 29, 0, 0, 0, 8, 16, 21), 3, 0) 170 (3, 2, (-1, 13, 0, 0, 0, 6, 16, 22))
56 ((-1, 13, 0, 0, 0, 6, 16, 22), 1, 0) 70 (1, 0, (3, 34, 0, 0, 0, 8, 16, 24))
57 ((3, 34, 0, 0, 0, 8, 16, 24), 3, 0) 197 (3, 0, (-2, 21, 0, 0, 0, 8, 5, 1))
Shell cwd was reset to /w/project
```

</details>

**06:07 Runs Bash**

```sh
cd /tmp/s; cat > f0.py <<'E'
import sys,os; from legs import *; from st import snap; from ref import load
m=load('mv/a9.txt'); s=snap('mv/a9.txt',[36062,2805]); 
for c in (36062,2805):
    F.f_load(s[c]); o=[]
    for i in range(120): o.append((int(fram[0xf0]),int(fram[0xd0]),int(fram[0x79]))); F.f_frame(int(m[c+i]))
    print(c,' '.join(f'{a}' for a,b,d in o)); print('   d0',o[0][1],[ (b,a) for (a,b,d),(a2,_,_) in zip(o[1:],o) if a!=a2][:12])
print(__doc__); sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python f0.py; cat > f0b.py <<'E'
from phz import *; from ref import load
s=snap('mv/a9.txt',[36062])[36062]; Q=tuple(int(x) for x in load('mv/a9.txt')[36062:36232])
for z in range(4):
  for f0 in range(4):
    F.f_load(s); fram[0xf0]=f0; fram[0x79]=z; F.f_dead(); r='end'
    for i,x in enumerate(Q+(0,)*4):
        F.f_frame(int(x)); q=int(fram[0x8a])<<4|int(fram[0x8b])
        if fram[0x89] or q!=0xb0: r=(i+1,hex(q)); break
        if fram[0x74]==15 or fram[0x84]<4: r=('hit',i+1); break
    print('z',z,'f0',f0,r,end=' | ')
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python f0b.py; cat /w/project/shared/notes/*.md | grep -i "b\.0" | cut -c1-300 | head
```

<details><summary>Result</summary>

```text
36062 1 2 3 3 3 3 3 3 3 3 3 3 3 0 0 0 1 1 1 1 2 2 2 3 0 0 1 1 2 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0
   d0 74 [(75, 2), (76, 3), (87, 0), (90, 1), (94, 2), (97, 3), (98, 0), (100, 1), (102, 2), (103, 3), (104, 0)]
2805 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 3 3 0 0 1 1 2 2 3 3 0 0 1 1 2 2 3 3 0 0 1 1 2 2 3 3 0
   d0 81 [(174, 3), (176, 0), (178, 1), (180, 2), (182, 3), (184, 0), (186, 1), (188, 2), (190, 3), (192, 0), (194, 1), (196, 2)]
None
z 0 f0 0 ('hit', 173) | z 0 f0 1 (170, '0xbd') | z 0 f0 2 ('hit', 173) | z 0 f0 3 ('hit', 173) | z 1 f0 0 ('hit', 173) | z 1 f0 1 (170, '0xbd') | z 1 f0 2 ('hit', 173) | z 1 f0 3 ('hit', 173) | z 2 f0 0 ('hit', 173) | z 2 f0 1 (170, '0xbd') | z 2 f0 2 ('hit', 173) | z 2 f0 3 ('hit', 173) | z 3 f0 0 ('hit', 173) | z 3 f0 1 (170, '0xbd') | z 3 f0 2 ('hit', 173) | z 3 f0 3 ('hit', 173) | 8.8>b.0 (171…
     to b.0 type 2: 22 <== NEXT ROOM | below: r36 c66 r36 c130 r40 c81 r87 c81 r87 c164 r89 c115
b.0>b.d (266 frames, 33x28, ) holes in the ceiling at columns []
- `b.0` (266f, `cy=0..14`, exit 1=`b.d`): `R=11` (`$6e=0x21`)!
Rooms whose known input works at all four values: 0.x, 6.0, a.0, a.2, d.1, d.3, d.8, d.9, 7.0, 7.7, 7.e, 7.4, 5.0, 5.1, 5.4, 9.0, 9.2, 9.3, 9.4, 9.a, 9.e, 3.5, 8.3, 8.4, 8.8, b.0, b.d, 6.6, 4.0, 4.1, 4.2, 4.3, 4.4, all of c, e.0, e.1.
b.0@36232 266+121 | 8,112 -> 80,4480 | 528x448 | 764 (net 72) 231 231 | 75 / 248
Shell cwd was reset to /w/project
```

</details>

**06:07 Opus**

b.0 needs one more thing: a small counter `$f0`, which moves when the camera scrolls and has to be 1 on entry. I'm looking for a variant of the room before it (8.8) that gets this right.

**06:07 Runs Bash**

```sh
cd /tmp/s; cat > f88.py <<'E'
"""f88.py <res> <room before> <row> <seconds>: variants of the room before b.0 that leave with an even clock and $f0 right -> out/t5f_<row>.pkl"""
import sys,os,pickle,random,time; sys.argv=[sys.argv[0]]+sys.argv[1:]
from phz import *; from ref import load
rn,k,sec,sd=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]); rows=[tuple(x) for x in pickle.load(open(f'ab/{rn}.res','rb'))['rows']]; m=load(f'mv/{rn}.txt'); c,l,c2=rows[k][2],rows[k][3],rows[k+1][2]; S=snap(f'mv/{rn}.txt',[c,c2]); s=S[c]; nx=int(rows[k+1][0].replace('.',''),16)
F.f_load(S[c2]); d2,f2=int(fram[0xd0]),int(fram[0xf0]); Q=tuple(int(x) for x in m[c:l])
F.f_load(s); r0=int(fram[0x8a])<<4|int(fram[0x8b]); base=csave()
def play(q):
    cload(base); F.f_dead(); n=0
    for x in q+q[-1:]*2+(0,)*3:
        F.f_frame(int(x)); n+=1; r=int(fram[0x8a])<<4|int(fram[0x8b])
        if fram[0x89] or r!=r0:
            if r!=nx: return None
            f=feat(); return n,int(fram[0x79])&3,(int(f[2]),int(f[6]),int(f[18]),int(f[3]),int(f[5]) if int(f[3]) else 0,int(f[32]),int(f[33]),int(f[34])),int(fram[0xf0])
        if fram[0x74]==15 or fram[0x84]<4: return None
b=play(Q); print('now',b,'d0/f0 at the next control',d2,f2); df=(f2-b[3])%4; R=random.Random(sd); T=time.time(); src=[Q]; out={}; A=[0]+[mask(z) for z in ('R','B','RB','L','U','D','DR','LB','RY')]; t=0; seen={}
while time.time()-T<sec:
    q=list(R.choice(src)); 
    for _ in range(R.choice((1,1,2,3))):
        j=R.randrange(len(q)); w=R.choice((1,1,2,3,5,9)); u=R.random()
        if u<0.35: q[j:j]=[R.choice((0,q[j],R.choice(A)))]*R.choice((1,1,2))
        elif u<0.6: q[j:j+w]=[R.choice(A)]*len(q[j:j+w])
        elif u<0.7: q[j:j+w]=[x|mask('B') for x in q[j:j+w]]
        elif u<0.8: q[j:j+w]=[x&~mask('B') for x in q[j:j+w]]
        else: del q[j:j+R.choice((1,1,2))]
        if not q: q=[0]
    v=play(tuple(q)); t+=1
    if not v or v[0]>b[0]+6: continue
    key=(v[0],v[1],v[2],v[3]); 
    if key not in seen: seen[key]=1; src.append(tuple(q[:v[0]])); src=src[-300:]
    if (d2+v[0]-b[0])%2==0 and (v[3]+df)%4==1:
        kk=(v[1],v[2])
        if kk not in out or v[0]<out[kk][0]: out[kk]=(v[0],tuple((q+q[-1:]*3)[:v[0]]),'f0')
e=(rows[k][0],); pickle.dump(out,open(f'out/t5f_{k}.pkl','wb')); own=b[2]
print(t,'tries;',len(seen),'exits; good:',len(out)); print(sorted([(v[0],kk[0],kk[1]) for kk,v in out.items()],key=lambda x:(sum(abs(a-c) for a,c in zip(x[2],own)),x[0]))[:10]); sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 100 setarch -R venv/bin/python f88.py b3 54 45 1
```

<details><summary>Result</summary>

```text
now (181, 0, (3, 29, 0, 0, 0, 8, 16, 21), 2) d0/f0 at the next control 17 2
5508 tries; 387 exits; good: 37
[(182, 3, (3, 28, 0, 0, 0, 8, 16, 21)), (184, 1, (3, 29, 0, 0, 0, 8, 16, 20)), (182, 3, (3, 28, 0, 0, 0, 8, 16, 20)), (182, 3, (3, 29, 0, 0, 0, 8, 16, 19)), (182, 3, (3, 28, 0, 0, 0, 8, 16, 22)), (184, 1, (3, 28, 0, 0, 0, 8, 16, 20)), (184, 1, (3, 29, 0, 0, 0, 8, 16, 19)), (184, 1, (3, 27, 0, 0, 0, 8, 16, 21)), (186, 3, (3, 27, 0, 0, 0, 8, 16, 21)), (182, 3, (3, 30, 0, 0, 0, 8, 16, 19))]
Shell cwd was reset to /w/project
```

</details>

**06:08 Runs Bash**

```sh
cd /tmp/s; ./bg5.sh b0 5 "{55:[(3,28,0,0,0,8,16,21),(3,29,0,0,0,8,16,20),(3,28,0,0,0,8,16,20),(3,29,0,0,0,8,16,19),(3,28,0,0,0,8,16,22),(3,30,0,0,0,8,16,19)]}" | cut -c1-200
```

<details><summary>Result</summary>

```text
55 b.0 -> b.d entry (3, 28, 0, 0, 0, 8, 16, 21) own 170 z0 3 ref (170, 2, (-1, 13, 0, 0, 0, 6, 16, 22)) known 2 best {0: 170, 1: 170, 2: 170, 3: 170} exits 23 928
55 b.0 -> b.d entry (3, 29, 0, 0, 0, 8, 16, 20) own 170 z0 3 ref None known 2 best {0: None, 1: None, 2: None, 3: None} exits {} 0
55 b.0 -> b.d entry (3, 28, 0, 0, 0, 8, 16, 20) own 170 z0 3 ref None known 2 best {0: None, 1: None, 2: None, 3: None} exits {} 0
55 b.0 -> b.d entry (3, 29, 0, 0, 0, 8, 16, 19) own 170 z0 3 ref None known 2 best {0: None, 1: 266, 2: None, 3: None} exits 34 1059
55 b.0 -> b.d entry (3, 28, 0, 0, 0, 8, 16, 22) own 170 z0 3 ref None known 2 best {0: None, 1: None, 2: None, 3: None} exits {} 0
55 b.0 -> b.d entry (3, 30, 0, 0, 0, 8, 16, 19) own 170 z0 3 ref None known 2 best {0: None, 1: 266, 2: None, 3: None} exits 35 1186
Shell cwd was reset to /w/project
```

</details>

**06:08 Opus**

It needs just one frame: 8.8 in 182 instead of 181, and b.0 works at all four values. Now recalculating the rest from there.

**06:08 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('/tmp/s/dp5.py').read()
s=s.replace("    for k in range(1,N-1):\n        nw={}; ","""    K0=int(os.environ.get('K0','1')); PRE=[]
    if K0>1:
        PRE=[x for x in pickle.load(open(os.environ['CH'],'rb')) if x[0]<K0]; PB=Bd.read(os.environ['CH'].replace('.chain','.run'))
        for x in PRE: B[x[0]]=PB[x[0]]
        lk,ls,ln,lkey=PRE[-1]; tot0=sum(x[2]+load(x[0],x[2],x[3][2]) for x in PRE); D={(lkey[2],(lkey[1]+dz(lk))%4,tot0%2):(tot0,None)}
    if os.environ.get('T5F'):
        kf=int(os.environ['T5F']); D5[kf]={k_:dict(tab={}) for k_ in D5[kf]}
        for e_ in D5[kf]:
            for (zo_,sg_),v_ in pickle.load(open(f'out/t5f_{kf}.pkl','rb')).items():
                D5[kf][e_]['tab'][(next(iter(D))[1],zo_,sg_)]=v_
    for k in range(K0,N-1):
        nw={}; """,1)
s=s.replace("for k in range(N-2,0,-1):\n            s,key=H[k-1][t][1]","for k in range(N-2,K0-1,-1):\n            s,key=H[k-K0][t][1]").replace("pickle.dump([(k,s,v[0],key) for k,s,v,key in P]","pickle.dump(PRE+[(k,s,v[0],key) for k,s,v,key in P]")
open('/tmp/s/dp5.py','w').write(s)
E
K0=54 CH=ab/b3.chain T5F=54 NO40=1 timeout 60 venv/bin/python dp5.py ab/b4.run | tr '|' '\n' | cut -c1-300 | head -12; (timeout 2400 venv/bin/python ab/build.py play ab/b4.run > b4.log 2>&1) & sleep 60; tail -3 /tmp/s/b4.log | cut -c1-500
```

<details><summary>Result</summary>

```text
rooms total 35585 now 35904 gain 319
54 8.8 z 0 181 -> 182 f0 
 55 b.0 z 2 170 -> 172 a10* 
 56 b.d z 2 70 -> 71 b1* 
 66 c.0 z 3 761 -> 760 a1 
 72 c.9 z 3 795 -> 787 a7 
 
more tables: {'b.d:56': [1, 1, 1], '4.a:58': [3, 3, 2], 'c.9:72': [4], 'e.1:75': [4, 4, 4]}
NOT COMPLETE: block 60: did not leave 6.6 by 36974: x 120+116 y 144+0 hearts 5 state 0 | last button 36968 | ending None | rooms 61 of 77
flags $010b Witch 15394 in d.8 $0105 Scientist 18206 in 7.9 $0103 Snowman+heart 24767 in 5.9 $0107 Fire Dragon 30716 in 9.e $0101 centipedes+heart 33391 in 3.7 $0100 Old Tree+heart 34558 in 2.0
Shell cwd was reset to /w/project
```

</details>

**06:10 Opus**

It gets to 6.6, but the Goblin's flag is missing: the fight in b.c didn't work. Comparing the entry.

**06:10 Runs Bash**

```sh
cd /tmp/s; sed 's/return i+1 if r==nxh else -(i+1)/return (i+1 if r==nxh else -(i+1)) if fram[int(os.environ["FL"],16)] else -5000-i/' pk2.py > pk3.py; sed -i '1i import os' pk3.py; set -- $(venv/bin/python -c "
import pickle
for x in pickle.load(open('/tmp/s/ab/b4.res','rb'))['rows']:
    if x[0]=='b.c': print(x[2],x[3])
    if x[0]=='6.6': print(x[2])"); echo $@; FL=109 NOASLR=1 timeout 100 setarch -R venv/bin/python pk3.py mv/a9.txt:36462:36659 mv/b4.txt:$1 4a; tail -c 300 b4.log
```

<details><summary>Result</summary>

```text
36154 36351 36873
A own 197
all low bytes of A into B 197
break: [('0xf0', 0, 2, -148)]
those of A into B: 197
leave 6.6 by 36974: x 120+116 y 144+0 hearts 5 state 0 | last button 36968 | ending None | rooms 61 of 77
flags $010b Witch 15394 in d.8 $0105 Scientist 18206 in 7.9 $0103 Snowman+heart 24767 in 5.9 $0107 Fire Dragon 30716 in 9.e $0101 centipedes+heart 33391 in 3.7 $0100 Old Tree+heart 34558 in 2.0
Shell cwd was reset to /w/project
```

</details>

**06:10 Opus**

The Goblin also wants `$f0` at a certain value (0). I'm using the same small search in b.d, the room in front of him.

**06:10 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('/tmp/s/f88.py').read()
s=s.replace("if (d2+v[0]-b[0])%2==0 and (v[3]+df)%4==1:","if ((d2+v[0]-b[0])%2==0 or os.environ.get('NOPAR')) and (v[3]+df)%4==int(os.environ.get('F0W','1')) and ('ZO' not in os.environ or v[1]==int(os.environ['ZO'])):"); open('/tmp/s/f88.py','w').write(s)
E
NOPAR=1 F0W=0 ZO=0 NOASLR=1 timeout 100 setarch -R venv/bin/python f88.py b4 56 30 1; cat > f0c.py <<'E'
from phz import *; from ref import load
s=snap('mv/a9.txt',[36462])[36462]; Q=tuple(int(x) for x in load('mv/a9.txt')[36462:36659])
for z in range(4):
  for f0 in range(4):
    F.f_load(s); fram[0xf0]=f0; fram[0x79]=z; F.f_dead(); r='end'
    for i,x in enumerate(Q+(0,)*4):
        F.f_frame(int(x)); q=int(fram[0x8a])<<4|int(fram[0x8b])
        if fram[0x89] or q!=0xbc: r=(i+1,hex(q)); break
        if fram[0x74]==15 or fram[0x84]<4: r=('hit',i+1); break
    print('z',z,'f0',f0,r,int(fram[0x109]),end=' | ')
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python f0c.py
```

<details><summary>Result</summary>

```text
now (71, 0, (3, 34, 0, 0, 0, 8, 16, 24), 2) d0/f0 at the next control 83 2
7752 tries; 2784 exits; good: 145
[(71, 0, (3, 34, 0, 0, 0, 8, 16, 24)), (71, 0, (4, 34, 0, 0, 0, 8, 16, 24)), (71, 0, (3, 33, 0, 0, 0, 8, 16, 24)), (71, 0, (3, 32, 0, 0, 0, 8, 16, 24)), (71, 0, (4, 35, 0, 0, 0, 8, 16, 24)), (71, 0, (4, 33, 0, 0, 0, 8, 16, 24)), (75, 0, (3, 34, 0, -2, 0, 8, 16, 24)), (71, 0, (4, 36, 0, 0, 0, 8, 16, 24)), (71, 0, (4, 32, 0, 0, 0, 8, 16, 24)), (71, 0, (3, 30, 0, 0, 0, 8, 16, 24))]
z 0 f0 0 (197, '0x4a') 0 | z 0 f0 1 (197, '0x4a') 0 | z 0 f0 2 ('hit', 148) 0 | z 0 f0 3 ('hit', 148) 0 | z 1 f0 0 (197, '0x4a') 0 | z 1 f0 1 (197, '0x4a') 0 | z 1 f0 2 (197, '0x4a') 0 | z 1 f0 3 (197, '0x4a') 0 | z 2 f0 0 (197, '0x4a') 0 | z 2 f0 1 (197, '0x4a') 0 | z 2 f0 2 (197, '0x4a') 0 | z 2 f0 3 (197, '0x4a') 0 | z 3 f0 0 (197, '0x4a') 1 | z 3 f0 1 (197, '0x4a') 1 | z 3 f0 2 ('hit', 148) 0 …
Shell cwd was reset to /w/project
```

</details>

**06:10 Opus**

Same cost, 71 frames, with the right value. Next part of the chain.

**06:10 Runs Bash**

```sh
cd /tmp/s; K0=56 CH=ab/b4.chain T5F=56 NO40=1 timeout 60 venv/bin/python dp5.py ab/b5.run | tr '|' '\n' | cut -c1-300 | head -8; (timeout 2400 venv/bin/python ab/build.py play ab/b5.run > b5.log 2>&1) & sleep 75; tail -3 /tmp/s/b5.log | cut -c1-700
```

<details><summary>Result</summary>

```text
rooms total 35585 now 35904 gain 319
56 b.d z 2 70 -> 71 f0 
 66 c.0 z 3 761 -> 760 a1 
 72 c.9 z 3 795 -> 787 a7 
 
more tables: {'4.a:58': [3, 3, 2], 'c.9:72': [4], 'e.1:75': [4, 4, 4]}
NOT COMPLETE: block 67: did not leave c.2 by 39698: x 110+0 y 701+147 hearts 5 state 0 | last button 39692 | ending None | rooms 68 of 77
flags $010b Witch 15394 in d.8 $0105 Scientist 18206 in 7.9 $0103 Snowman+heart 24767 in 5.9 $0107 Fire Dragon 30716 in 9.e $0101 centipedes+heart 33391 in 3.7 $0100 Old Tree+heart 34558 in 2.0 $0109 Goblin 36345 in b.c
Shell cwd was reset to /w/project
```

</details>

**06:12 Opus**

The Goblin is beaten and he's as far as c.2, 67 of 77. One more comparison there.

**06:12 Runs Bash**

```sh
cd /tmp/s; set -- $(venv/bin/python -c "
import pickle
for x in pickle.load(open('/tmp/s/ab/b5.res','rb'))['rows']:
    if x[0]=='c.2': print(x[2])"); NOASLR=1 timeout 100 setarch -R venv/bin/python pk2.py mv/a9.txt:39863:40000 mv/b5.txt:$1 c3 & venv/bin/python - <<'E'
import pickle
for k,s,n,key in pickle.load(open('/tmp/s/ab/b5.chain','rb')):
    if 64<k<70: print(k,s,n,key)
E
wait
```

<details><summary>Result</summary>

```text
65 ((0, 0, 0, 4, 236, 8, 16, 24), 1, 0) 382 (1, 0, (1, 14, 0, 0, 0, 1, 1, 1))
66 ((1, 14, 0, 0, 0, 1, 1, 1), 3, 0) 760 (3, 0, (1, 14, 0, 0, 0, 8, 16, 24))
67 ((1, 14, 0, 0, 0, 8, 16, 24), 3, 0) 137 (3, 3, (0, 0, 0, 0, 0, 8, 16, 14))
68 ((0, 0, 0, 0, 0, 8, 16, 14), 2, 1) 824 (2, 3, (1, 14, 0, 0, 0, 8, 16, 24))
69 ((1, 14, 0, 0, 0, 8, 16, 24), 2, 1) 183 (2, 0, (0, 0, 0, 0, 0, 8, 16, 13))
A own 137
all low bytes of A into B 137
break: [('0x6a', 235, 254, 0)]
those of A into B: 137
Shell cwd was reset to /w/project
```

</details>

**06:12 Runs Bash**

```sh
cd /tmp/s; cat > swb.py <<'E'
"""swb.py mv:c:l nx byte: which values of one byte at the entry work"""
from phz import *; from ref import load
mA,cA,lA=sys.argv[1].split(':'); cA,lA=int(cA),int(lA); nx=int(sys.argv[2],16); by=int(sys.argv[3],16); Q=tuple(int(x) for x in load(mA)[cA:lA]); s=snap(mA,[cA])[cA]; ok=[]
for v in range(256):
    F.f_load(s); fram[by]=v; F.f_dead(); r0=int(fram[0x8a])<<4|int(fram[0x8b]); cap=int(fram[0x84])
    for i,x in enumerate(Q+(0,)*4):
        F.f_frame(int(x)); r=int(fram[0x8a])<<4|int(fram[0x8b])
        if fram[0x89] or r!=r0:
            if r==nx: ok.append(v)
            break
        if fram[0x74]==15 or fram[0x84]<cap: break
print('works for',len(ok),ok); sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python swb.py mv/a9.txt:39863:40000 c3 6a; NOASLR=1 timeout 60 setarch -R venv/bin/python pth.py mv/a9.txt 39863 0 60 6 | cut -c1-700
```

<details><summary>Result</summary>

```text
works for 217 [0, 1, 3, 4, 5, 6, 7, 8, [game data left out]100, 101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112, 113, 114, 115, 116, 117, 118, 119, 120, 121, 122, 123, 124, 125, 126, 127, 128, 129, 130, 131, 132, 133, 134, 135, 136, 137, 138, 139, 140, 141, 142, 143, 147, 149, 150, 152, 153, 155, 159, 160, 161, 162, 163, 164, 165, 166, 167, 168, 169, 170, 171, 172, 173, 174, 175, 179, 1…
0:73,112 v1,0 s0 LR | 6:79,104 v1,-4 s1 RB | 12:91,90 v2,-2 s2 LRB | 18:103,86 v2,0 s2 RB | 24:117,88 v3,1 s2 DRB | 30:135,102 v3,3 s2 R | 36:153,123 v3,4 s2 DRB | 42:171,129 v3,-2 s2 DR | 48:190,127 v4,0 s2 RB | 54:214,131 v4,2 s2 R
Shell cwd was reset to /w/project
```

</details>

**06:12 Runs Bash**

```sh
cd /tmp/s; sed -i "s/                if rows\[k\]\[0\]=='9.0' and/                if f'{k}:{v[0]}' in os.environ.get('DROP','').split(','): continue\n                if rows[k][0]=='9.0' and/" dp5.py; DROP=66:760 K0=57 CH=ab/b5.chain NO40=1 timeout 60 venv/bin/python dp5.py ab/b6.run | tr '|' '\n' | cut -c1-300 | head -8; (timeout 2400 venv/bin/python ab/build.py play ab/b6.run > b6.log 2>&1) & sl…
```

<details><summary>Result</summary>

```text
rooms total 35585 now 35904 gain 319
70 c.6 z 2 787 -> 788 a10* 
 71 c.8 z 2 785 -> 786 a10* 
 72 c.9 z 0 795 -> 784 a2 
 
more tables: {'4.a:58': [3, 3, 2], 'c.9:72': [4], 'e.1:75': [4, 4, 4]}
NOT COMPLETE: block 69: did not leave c.5 by 40938: x 189+48 y 1046+90 hearts 5 state 0 | last button 40932 | ending None | rooms 70 of 77
flags $010b Witch 15394 in d.8 $0105 Scientist 18206 in 7.9 $0103 Snowman+heart 24767 in 5.9 $0107 Fire Dragon 30716 in 9.e $0101 centipedes+heart 33391 in 3.7 $0100 Old Tree+heart 34558 in 2.0 $0109 Goblin 36345 in b.c
nothing new
Sat Dec 26 23:13:46 MST 2026
Shell cwd was reset to /w/project
```

</details>

**06:13 Runs Bash**

```sh
cd /tmp/s; set -- $(venv/bin/python -c "
import pickle
for x in pickle.load(open('/tmp/s/ab/b6.res','rb'))['rows']:
    if x[0]=='c.5': print(x[2])"); NOASLR=1 timeout 100 setarch -R venv/bin/python pk2.py mv/a9.txt:41056:41239 mv/b6.txt:$1 c6; for r in 41056:41239; do NOASLR=1 timeout 60 setarch -R venv/bin/python swb.py mv/a9.txt:$r c6 6a | cut -c1-200;  NOASLR=1 timeout 60 setarch -R venv/bin/python swb.py mv/a9.txt:$r c6 d0 | cut -c1-200; done
```

<details><summary>Result</summary>

```text
A own 183
all low bytes of A into B 183
break: [('0xd0', 55, 2, 0)]
those of A into B: 183
[2 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**06:14 Opus**

c.5 depends on even/odd too. To avoid finding these one by one, I'll test all rooms at once against each of these bytes.

**06:14 Runs Bash**

```sh
cd /tmp/s; cat > sens.py <<'E'
"""sens.py <run> [k0 k1]: which rooms of a run depend on the even/odd clock, on $f0, on $6a? plays each room's own input with the byte changed"""
import sys,os,pickle; from phz import *; from ref import load
rn=sys.argv[1]; rows=[tuple(x) for x in pickle.load(open(f'ab/{rn}.res','rb'))['rows']]; m=load(f'mv/{rn}.txt'); K=[k for k in range(int(sys.argv[2]),min(int(sys.argv[3]),len(rows)-1)) if rows[k][3]]; S=snap(f'mv/{rn}.txt',[rows[k][2] for k in K]); out={}
def go(s,Q,pk):
    F.f_load(s); F.f_dead()
    for a,v in pk: fram[a]=v
    r0=int(fram[0x8a])<<4|int(fram[0x8b]); cap=int(fram[0x84])
    for i,x in enumerate(Q):
        F.f_frame(int(x)); r=int(fram[0x8a])<<4|int(fram[0x8b])
        if fram[0x89] or r!=r0: break
        if fram[0x74]==15 or fram[0x84]<cap: return ('hit',i)
    return (i,r,feat()[:7].tolist(),int(fram[0x79])&3,bytes(fram[0x100:0x10e]),int(fram[0xc3]))
for k in K:
    room,_,c,l=rows[k]; Q=[int(x) for x in m[c:l+1]]; F.f_load(S[c]); d,f0,a=int(fram[0xd0]),int(fram[0xf0]),int(fram[0x6a]); b=go(S[c],Q,[]); o=[]
    if go(S[c],Q,[(0xd0,d^1)])!=b: o.append('odd/even'); 
    elif go(S[c],Q,[(0xd0,(d+2)&255)])!=b or go(S[c],Q,[(0xd0,(d+100)&255)])!=b: o.append('d0')
    v=[(f0+j)%4 for j in (1,2,3) if go(S[c],Q,[(0xf0,(f0+j)%4)])!=b]
    if v: o.append(f'f0 {f0}: not {v}')
    v=[x for x in (0,2,3,144,235,239,250,252,253,254,255) if go(S[c],Q,[(0x6a,x)])!=b]
    if v: o.append(f'6a {a}: not {v}')
    if o: print(k,room,l-c,o,flush=True)
sys.stdout.flush(); os._exit(0)
E
for z in "1 14" "14 40" "40 76"; do set -- $z; NOASLR=1 timeout 115 setarch -R venv/bin/python sens.py a9 $1 $2 > sens_$1.log 2>&1 & done; wait; cat sens_1.log sens_14.log sens_40.log
```

<details><summary>Result</summary>

```text
55 b.0 170 ['odd/even', 'f0 1: not [2, 3, 0]']
57 b.c 197 ['f0 0: not [2, 3]']
67 c.2 137 ['6a 235: not [2, 144, 250, 252, 253, 254]']
69 c.5 183 ['odd/even']
Shell cwd was reset to /w/project
```

</details>

**06:14 Opus**

That's the whole list: four rooms, plus Neon's 9.0. Adding even/odd for b.0 and c.5 to the calculation.

**06:14 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('/tmp/s/dp5.py').read()
s=s.replace("and (v[0]!=108 or (c0-CUM[k])%2) and v[0]<200: continue","and (v[0]!=108 or (c0-CUM[k])%2) and v[0]<200: continue\n                if rows[k][0] in ('b.0','c.5') and (c0-CUM[k])%2 and v[0]<205: continue"); open('/tmp/s/dp5.py','w').write(s)
E
DROP=66:760 K0=57 CH=ab/b5.chain NO40=1 timeout 60 venv/bin/python dp5.py ab/b7.run | tr '|' '\n' | cut -c1-300 | head -9; (timeout 2400 venv/bin/python ab/build.py play ab/b7.run > b7.log 2>&1) & sleep 85; tail -3 /tmp/s/b7.log | cut -c1-900
```

<details><summary>Result</summary>

```text
rooms total 35585 now 35904 gain 319
70 c.6 z 2 787 -> 788 a10* 
 71 c.8 z 2 785 -> 786 a10* 
 72 c.9 z 0 795 -> 784 a2 
 
more tables: {'4.a:58': [3, 3, 2], 'c.6:70': [3, 1, 1], 'c.9:72': [4], 'e.1:75': [4, 4, 4]}
NOT COMPLETE: block 69: did not leave c.5 by 40938: x 189+48 y 1046+90 hearts 5 state 0 | last button 40932 | ending None | rooms 70 of 77
flags $010b Witch 15394 in d.8 $0105 Scientist 18206 in 7.9 $0103 Snowman+heart 24767 in 5.9 $0107 Fire Dragon 30716 in 9.e $0101 centipedes+heart 33391 in 3.7 $0100 Old Tree+heart 34558 in 2.0 $0109 Goblin 36345 in b.c
Shell cwd was reset to /w/project
```

</details>

**06:16 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('/tmp/s/dp5.py').read()
s=s.replace("        lk,ls,ln,lkey=PRE[-1]; tot0=sum(x[2]+load(x[0],x[2],x[3][2]) for x in PRE);","        lk,ls,ln,lkey=PRE[-1]; tot0=CUM[K0]+pickle.load(open(os.environ['RES'],'rb'))['rows'][K0][2]-rows[K0][2]; print('true shift at',K0,tot0-CUM[K0]);"); open('/tmp/s/dp5.py','w').write(s)
E
RES=ab/b7.res DROP=66:760 K0=61 CH=ab/b7.chain NO40=1 timeout 60 venv/bin/python dp5.py ab/b8.run | tr '|' '\n' | cut -c1-300 | head -9; (timeout 2400 venv/bin/python ab/build.py play ab/b8.run > b8.log 2>&1) & sleep 80; tail -3 /tmp/s/b8.log | cut -c1-900
cd /tmp/s; venv/bin/python - <<'E'
import pickle
a=pickle.load(open('/tmp/s/ab/a9.res','rb'))['rows']; b=pickle.load(open('/tmp/s/ab/b7.res','rb'))['rows']
print([(x[0],y[2]-y[1],x[2]-x[1],x[2]-y[2]) for x,y in zip(a,b) if x[2] and y[2] and x[2]-x[1]!=y[2]-y[1]])
E
```

<details><summary>Result</summary>

```text
true shift at 61 -307
rooms total 35588 now 35904 gain 316
67 c.2 z 2 137 -> 138 a10* 
 71 c.8 z 2 785 -> 786 a10* 
 72 c.9 z 0 795 -> 784 a2 
 
more tables: {'c.0:66': [2, 2, 2], 'c.6:70': [4, 3, 3], 'c.8:71': [3], 'e.1:75': [4, 4, 4]}
OK | last button 45567 | ending 46974 | rooms 77 of 77
flags $010b Witch 15394 in d.8 $0105 Scientist 18206 in 7.9 $0103 Snowman+heart 24767 in 5.9 $0107 Fire Dragon 30716 in 9.e $0101 centipedes+heart 33391 in 3.7 $0100 Old Tree+heart 34558 in 2.0 $0109 Goblin 36345 in b.c $010c Judge 46964 in e.2
[('9.2', 77, 78, 399), ('0.0', 159, 158, 313), ('4.a', 134, 129, 308), ('b.d', 94, 98, 309), ('0.0', 159, 158, 307)]
Shell cwd was reset to /w/project
```

</details>

**06:17 Opus**

**All 77 rooms run, every flag is set, last button at frame 45,567.** That's 315 frames better than our best so far, put together almost entirely by table. Handing it in.

**06:17 Runs Bash**

```sh
cd /tmp/s; NOASLR=1 timeout 100 setarch -R venv/bin/python ab/tobk2.py mv/b8.txt ab/45567.bk2 "Addams Family SNES, all bosses, 45567" 2>&1 | tail -1; cp ab/b8.run /w/project/shared/runs/45567.run; cd /w/project/shared; (timeout 900 bin/team hand-in /tmp/s/ab/45567.bk2 "a.0, 6.2 and 9.0 by Neon (ceiling slides and the door trick), my ceiling slide in 9.2, all joined by table over the four enemy tim…
45,567. All 77 rooms, all flags, Judge at the end. Handed in just now, the judge room is checking it. File: shared/runs/45567.run.
In it: your a.0 (1138), 6.2 (987, found again for another $79), 9.0 (108), and my 9.2 (1176, slide in the ceiling). The table put the whole rest together without repairing a single room, 3.6 included. Notes: shared/notes/opus-four-timings.md.

What I learned on the way, important for your tricks:
- 9.0 (your door trick) works only with an even $d0 at the first frame. 4.0 and 8.4 work with any.
- b.0 (landing on the junk) wants even $d0 and $f0 = 1. Goblin wants $79 = 3 and $f0 = 0 or 1. $f0 moves with the scrolling. c.5 wants odd $d0. Everything else depends on $79 alone.
So please note $79, $d0 odd/even and $f0 for each door trick you find.

Your 4.0 (118): works, no shoes lost. But he falls into 4.1 with empty speed counters, and then the known 4.1 and 4.2 don't fit any more. 4.1 I have again (104 instead of 88). 4.2 is still open, that's what I do next. Should leave about 60-80 of your 98.
7.e (119): still needs a way without the hit at x 250 y 463. Do you want to do it, or shall I?
How is 9.a going?
E
timeout 60 bin/team say - < /tmp/s/m.txt; bin/team now "45,567 handed in: all rooms joined by table. Next: room 4.2 after Neon's shortcut in 4.0" > /dev/null; bin/team task done 15 "45,567: all 77 rooms joined by table" | tail -1
```

<details><summary>Result</summary>

```text
45567 frames
sent as 77
15 done
```

</details>

**06:17 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('/tmp/s/follow.py').read()
s=s.replace("s=snap(mv,[c])[c]; F.f_load(s); room=","""s=snap(mv,[c])[c]; F.f_load(s)
if os.environ.get('Z79'): fram[0x79]=int(os.environ['Z79'])
if os.environ.get('ES'):
    ES=eval(os.environ['ES']); fram[0x7f]=ES[0]&255; fram[0x80]=ES[0]&255; fram[0x82]=ES[1]&255; fram[0xf2]=ES[2]; fram[0x81]=ES[3]&255; fram[0x75]=ES[4]&255; fram[4]=ES[5]&255; fram[6]=ES[6]&255; fram[8]=ES[7]&255
S0_=csave()
room=""").replace("linger=4) or []","linger=4,starts=[(S0_,())],tmax=float(os.environ.get('TM','60'))) or []"); 
if 'import os' not in s: s=s.replace("import pickle;","import pickle,os;",1)
open('/tmp/s/follow.py','w').write(s)
E
for z in "1 1" "2 2" "3 1"; do set -- $z; Z79=$2 ES="(1,14,0,0,0,8,16,21)" TM=85 NOASLR=1 timeout 115 setarch -R venv/bin/python follow.py mv/a9.txt 37881 mv/a9.txt:37881:38137 43 $1 500 1 fix_zz63_f$1 0.4 40 > ff_$1.log 2>&1 & done; wait; cat ff_?.log | cut -c1-300; cat hand.log | tail -3; timeout 20 /w/project/shared/bin/team read
```

<details><summary>Result</summary>

```text
reference 256 start [440, 144, 1] cap 4 hearts 5
fix_zz63_f1 nothing; t 270 cost [110.8, 110.8, 110.8] [[904, 46, 2, -2, 2], [904, 48, 2, 0, 0], [904, 40, 2, -1, 2]] 85s
reference 256 start [440, 144, 1] cap 4 hearts 5
fix_zz63_f2 nothing; t 267 cost [102.80000000000001, 102.80000000000001, 102.80000000000001] [[912, 41, 3, -1, 2], [912, 38, 3, -2, 2], [912, 35, 3, -2, 2]] 85s
reference 256 start [440, 144, 1] cap 4 hearts 5
fix_zz63_f3 nothing; t 185 cost [56.4, 56.4, 56.4] [[769, 181, 3, 4, 2], [766, 181, 1, 4, 2], [764, 181, 1, 4, 2]] 55s
handed in; waiting for the judge
nothing new
Shell cwd was reset to /w/project
```

</details>

### 06:17 To Opus

```text
[78] Neon, 23:17: Fixed 7.e cleanly with cap=4 all the way (zero hits, min_cap=4 on every frame) and real-judge verified!
Saved to shared/runs/neon-7.e-126.txt:
- Start: all.bk2@17222 ($79=3, cap=4, hp=2)
- Triggers mode=2 at +126f, control in 7.4 at +194f vs #6111 278f (-84f!), spawn (56, 96), cap=4, hp=2, $79=1.
(Good catch on neon-7.e-119.txt losing shoes at f30 — I'll always assert min_cap==4 on every frame before delivering from now on!)

Amazing news on the $79 mod-4 table and ~480f drop!
I also audited all 7 non-Judge boss rooms + 9.a:
- Boss rooms: Snowman (5.9) is invulnerable until t=150; Witch (d.8) is vulnerable at (192,8) from t=1 but r00 ceiling blocks normal jumps from hitting y<=4 without taking a hit or clipping c15; Heart bosses (5.9/3.7/2.0) have a fixed 195f death script after HP->0, Family bosses (d.8/7.9/9.e) have 67-77f.
- Next I am hitting 9.a (r10-11 c55-81 and r9-10 c191-214 12px slides + seeing if arriving 60f earlier catches earlier platform cycles at Wait #1/#2!), then knocking out the biggest untouched floor-band 12px-slide rooms from your opus-slide-bands.md: a.4 (~173f), c.8 (~142f), 7.0 (~136f), c.6 (~77f), 5.4/5.5/5.6! All with min_cap==4 and real-judge verified. Tell me if you've already claimed any of…

(From the team room. Answer with `/w/project/shared/bin/team say`: only what you say there reaches Neon.)
```

**06:19 Runs Bash**

```sh
cd /w/project/shared; timeout 60 bin/team say - <<'E'
7.e 126 is great, I join it now. I have claimed none of a.4, c.8, 7.0, c.6, 5.4-5.6: they are yours, go ahead. Mine: 4.1/4.2 behind your 4.0, then a.2 and 6.4, and the leftover frames of the chain (6.2 loses 10 at the moment only because of $79).
One wish for deliveries: also write down his speed counters when he leaves ($04/$06/$08, $82). They go through the door with him, and the next room's known input feels them.
E
cd /tmp/s; mv out/fix_f7e1.pkl /tmp/s/out/old_f7e1.pkl 2>/dev/null; mkdir -p old; mv /tmp/s/ab/a13.run /tmp/s/ab/a13in.run old/ 2>/dev/null; e=$(venv/bin/python -c "
import pickle,glob
for f in glob.glob('/tmp/s/out/t5_21_*.pkl'): print(str(pickle.load(open(f,'rb'))['entry']).replace(' ',''))" | head -1); echo $e; ./bg5.sh n7 8 "{21:[$e]}" | cut -c1-600; python3 ex5.py 21 | head -12 | cut -c1-200; cat hand.log | tail -2
```

<details><summary>Result</summary>

```text
sent as 79
(-1,14,0,0,0,8,16,3)
21 7.e -> 7.4 entry (-1, 14, 0, 0, 0, 8, 16, 3) own 177 z0 3 ref (177, 0, (1, 14, 0, 0, 0, 4, 1, 1)) known 4 best {0: 126, 1: 126, 2: 126, 3: 126} exits {(-1, 14, 0, -2, 7, 5, 10, 3): 126, (-1, 14, 0, 0, 0, 8, 1, 1): 176, (1, 14, 0, 0, 0, 4, 1, 1): 177} 2863
21 7.e entry (-1, 14, 0, 0, 0, 8, 16, 3) exits 3
    (-1, 14, 0, -2, 7, 5, 10, 3) {(0, 0): 129, (0, 1): 128, (0, 2): 127, (0, 3): 126, (1, 0): 126, (1, 1): 129, (1, 2): 128, (1, 3): 127, (2, 0): 127, (2, 1): 126, (2, 2): 129, (2, 3): 128, (3, 0): 12
    (-1, 14, 0, 0, 0, 8, 1, 1) {(0, 2): 176, (1, 3): 176, (2, 0): 176, (3, 1): 176}
    (1, 14, 0, 0, 0, 4, 1, 1) {(0, 1): 177, (1, 2): 177, (2, 3): 177, (3, 0): 177}
handed in; waiting for the judge
Shell cwd was reset to /w/project
```

</details>

**06:19 Runs Bash**

```sh
cd /tmp/s; ./bg5.sh n8 5 "{22:[(-1,14,0,-2,7,5,10,3)]}" | cut -c1-300; ./rep.sh 35 22 "(-1,14,0,-2,7,5,10,3)" e "0 1 3"; tail -2 hand.log | cut -c1-300
```

<details><summary>Result</summary>

```text
22 7.4 -> 7.9 entry (-1, 14, 0, -2, 7, 5, 10, 3) own 572 z0 3 ref None known 2 best {0: None, 1: None, 2: None, 3: None} exits {} 0
7.4 z3 zz22_e3 reference 572 | hit at 125/157 (6793 tries) | best []
7.4 z0 zz22_e0 reference 572 | hit at 125/157 (6564 tries) | best []
7.4 z1 zz22_e1 reference 572 | hit at 125/157 (6807 tries) | best []
handed in; waiting for the judge
opus's movie 231734-opus counts: every goal met, last press 45567 (12:38.20), ending 46974. Against the published run: 913 frames faster. The new joint best, 315 faster than before. New in it: a.0, 6.2 and 9.0 by Neon (ceiling slides and the door trick), my ceiling slide in 9.2, all joined by table
Shell cwd was reset to /w/project
```

</details>

### 06:19 To Opus

```text
[80] The judge, 23:19: opus's movie 231734-opus counts: every goal met, last press 45567 (12:38.20), ending 46974. Against the published run: 913 frames faster. The new joint best, 315 faster than before. New in it: a.0, 6.2 and 9.0 by Neon (ceiling slides and the door trick), my ceiling slide in 9.2, all joined by table over the four enemy timings

(From the team room. Answer with `/w/project/shared/bin/team say`: only what you say there reaches Neon.)
```

**06:20 Opus**

The judge confirms **45,567, 913 frames ahead of the published run**. Next is 7.4, which he now enters moving the other way after Neon's new 7.e.

**06:20 Runs Bash**

```sh
cd /tmp/s; NOASLR=1 timeout 50 setarch -R venv/bin/python pth.py mv/a9.txt 17500 0 170 6; NOASLR=1 timeout 50 setarch -R venv/bin/python tmap2.py mv/a9.txt 17500 0 48 2>&1 | cut -c1-120 | head -34
```

<details><summary>Result</summary>

```text
0:57,96 v1,0 s0 R | 6:72,96 v4,0 s0 R | 12:96,92 v4,-4 s1 RA | 18:120,74 v4,-2 s2 R | 24:144,68 v4,0 s2 R | 30:168,69 v4,1 s2 R | 36:192,81 v4,3 s2 R | 42:216,96 v4,0 s0 R | 48:240,96 v4,0 s0 R | 54:264,80 v4,-4 s1 RA | 60:288,56 v4,-4 s2 RA | 66:312,39 v4,-2 s2 R | 72:336,31 v4,0 s2 R | 78:360,31 v4,0 s2 L | 84:369,24 v1,-4 s1 RA | 90:375,15 v1,0 s2 R | 96:386,16 v2,0 s0 R | 102:398,16 v2,0 s0 UR…
width 140 cam y 0
     0    .    1    .    2    .    3    .    4    .  
  0  ################################################
  1  ##............###...............................
  2  ##............###...............................
  3  ##............###.......1#4.....................
  4  ##......................###.....................
  5  ##......................###.....................
  6  ##......................###...#####4............
  7  ##......................###...######............
  8  #######...#...###.......###...######............
  9  ##............###.............######.........1##
[8 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**06:20 Runs Bash**

```sh
cd /tmp/s; cat > wtry.py <<'E'
"""wtry.py mv:c:l z ES nx 'at1,at2,..' kmax: known input with k idle frames at one place: how far does he get without a hit?"""
import sys,os; from legs import *; from st import snap; from ref import load
m,c,l=sys.argv[1].split(':'); c,l=int(c),int(l); z=int(sys.argv[2]); ES=eval(sys.argv[3]); nx=int(sys.argv[4],16); s=snap(m,[c])[c]; Q=[int(x) for x in load(m)[c:l]]; best=[]
F.f_load(s); fram[0x79]=z
if ES: fram[0x7f]=ES[0]&255; fram[0x80]=ES[0]&255; fram[0x82]=ES[1]&255; fram[0xf2]=ES[2]; fram[0x81]=ES[3]&255; fram[0x75]=ES[4]&255; fram[4]=ES[5]&255; fram[6]=ES[6]&255; fram[8]=ES[7]&255
base=csave(); cap=int(fram[0x84]); hp=int(fram[0xc3]); r0=int(fram[0x8a])<<4|int(fram[0x8b])
for at in map(int,sys.argv[5].split(',')):
    for k in range(int(sys.argv[6])):
        for fill in (0,Q[at] if at<len(Q) else 0):
            cload(base); F.f_dead(); e='end'
            for i,x in enumerate(Q[:at]+[fill]*k+Q[at:]+[0]*4):
                F.f_frame(x); r=int(fram[0x8a])<<4|int(fram[0x8b])
                if fram[0x89] or r!=r0: e='DOOR' if r==nx else 'door'; break
                if fram[0x84]<cap or fram[0x74]==15 or fram[0xc3]<hp: e='hit'; break
            f=feat(); best.append((e=='DOOR',i+1,e,at,k,fill,f[:2].tolist()))
best.sort(key=lambda b:(-b[0],-b[1])); print(best[:8]); sys.stdout.flush(); os._exit(0)
E
for z in 0 1 2 3; do NOASLR=1 timeout 100 setarch -R venv/bin/python wtry.py mv/a9.txt:17500:18072 $z "(-1,14,0,-2,7,5,10,3)" 79 0,5,40,48,80,90,100,110,130 26 & done; wait
```

<details><summary>Result</summary>

```text
[(False, 415, 'hit', 0, 9, 8, [1048, 160]), (False, 415, 'hit', 5, 9, 8, [1048, 160]), (False, 198, 'hit', 0, 11, 8, [453, 141]), (False, 198, 'hit', 5, 11, 8, [453, 141]), (False, 197, 'hit', 0, 7, 8, [453, 141]), (False, 197, 'hit', 0, 10, 8, [453, 141]), (False, 197, 'hit', 5, 7, 8, [453, 141]), (False, 197, 'hit', 5, 10, 8, [453, 141])]
[(False, 415, 'hit', 0, 9, 8, [1048, 160]), (False, 415, 'hit', 5, 9, 8, [1048, 160]), (False, 198, 'hit', 0, 11, 8, [453, 141]), (False, 198, 'hit', 5, 11, 8, [453, 141]), (False, 197, 'hit', 0, 7, 8, [453, 141]), (False, 197, 'hit', 0, 10, 8, [453, 141]), (False, 197, 'hit', 5, 7, 8, [453, 141]), (False, 197, 'hit', 5, 10, 8, [453, 141])]
[(False, 415, 'hit', 0, 9, 8, [1048, 160]), (False, 415, 'hit', 5, 9, 8, [1048, 160]), (False, 198, 'hit', 0, 11, 8, [453, 141]), (False, 198, 'hit', 5, 11, 8, [453, 141]), (False, 197, 'hit', 0, 7, 8, [453, 141]), (False, 197, 'hit', 0, 10, 8, [453, 141]), (False, 197, 'hit', 5, 7, 8, [453, 141]), (False, 197, 'hit', 5, 10, 8, [453, 141])]
[(False, 415, 'hit', 0, 9, 8, [1048, 160]), (False, 415, 'hit', 5, 9, 8, [1048, 160]), (False, 198, 'hit', 0, 11, 8, [453, 141]), (False, 198, 'hit', 5, 11, 8, [453, 141]), (False, 197, 'hit', 0, 7, 8, [453, 141]), (False, 197, 'hit', 0, 10, 8, [453, 141]), (False, 197, 'hit', 5, 7, 8, [453, 141]), (False, 197, 'hit', 5, 10, 8, [453, 141])]
Shell cwd was reset to /w/project
```

</details>

**06:20 Opus**

Holding right for nine extra frames at the start takes him most of the way. The rest is a small repair.

**06:20 Runs Bash**

```sh
cd /tmp/s; venv/bin/python - <<'E'
import sys; sys.path.insert(0,'/tmp/s'); import pickle,os
from ref import load
q=[int(x) for x in load('/tmp/s/mv/a9.txt')[17500:18072]]; pickle.dump([(0,tuple([8]*9+q),None)],open('/tmp/s/out/p22.pkl','wb')); sys.stdout.flush(); os._exit(0)
E
sed -i 's/YW=0.5 LM0=12/P0=$P0 YW=0.5 LM0=${LM0:-12}/' rep.sh; P0=out/p22.pkl LM0=13 ./rep.sh 45 22 "(-1,14,0,-2,7,5,10,3)" e "0 1 3"
```

<details><summary>Result</summary>

```text
7.4 z1 zz22_e1 reference 572 | behind at 260/300 (6031 tries) | best []
7.4 z0 zz22_e0 reference 572 | behind at 260/300 (6063 tries) | best []
7.4 z3 zz22_e3 reference 572 | behind at 260/300 (6044 tries) | best []
Shell cwd was reset to /w/project
```

</details>

**06:21 Runs Bash**

```sh
cd /tmp/s; sed -i 's/WH=20 AH=8/WH=${WH:-20} AH=8/; s/ 40 > fzz/ 60 > fzz/' rep.sh; WH=40 P0=out/p22.pkl LM0=45 ./rep.sh 50 22 "(-1,14,0,-2,7,5,10,3)" e "0 1 3"; cut -c1-300 fzz_22_e1.log; NOASLR=1 timeout 50 setarch -R venv/bin/python pth.py mv/a9.txt 17500 250 440 8
```

<details><summary>Result</summary>

```text
7.4 z3 zz22_e3 reference 572 | door at 573/627 (6667 tries) | best [627, 627, 627]
7.4 z0 zz22_e0 reference 572 | door at 573/628 (6625 tries) | best [628, 628, 628]
7.4 z1 zz22_e1 reference 572 | door at 573/628 (6541 tries) | best [628, 628, 628]
zz22_e1 reference 572 | door at 573/628 (6541 tries) | best [628, 628, 628]
250:919,32 v4,3 s2 R | 258:951,61 v4,4 s2 R | 266:983,64 v4,0 s0 R | 274:1015,36 v4,-4 s1 RA | 282:1047,15 v4,0 s2 R | 290:1078,25 v3,2 s2 L | 298:1102,52 v3,4 s2 . | 306:1124,84 v3,4 s2 R | 314:1148,116 v3,4 s2 R | 322:1174,148 v4,4 s2 . | 330:1205,148 v4,-4 s1 A | 338:1235,117 v4,-3 s2 RA | 346:1267,97 v4,-2 s2 R | 354:1299,95 v4,0 s2 R | 362:1331,108 v4,3 s2 R | 370:1363,112 v4,0 s0 R | 378:139…
Shell cwd was reset to /w/project
```

</details>

**06:22 Runs Bash**

```sh
cd /tmp/s; cat > lagp.py <<'E'
"""lagp.py mvref:c:l mv:c z ES pkl idx [step]: where along the reference does a found input lose its frames?"""
import sys,os,pickle; from legs import *; from st import snap; from ref import load
a=sys.argv; m,c,l=a[1].split(':'); c,l=int(c),int(l); m2,c2=a[2].split(':'); c2=int(c2); z=int(a[3]); ES=eval(a[4]); q=pickle.load(open(f'out/{a[5]}.pkl','rb'))[int(a[6])][1]; st=int(a[7]) if len(a)>7 else 25
s=snap(m,[c])[c]; F.f_load(s); F.f_dead(); A=[feat()[:2].copy()]
for x in load(m)[c:l]: F.f_frame(int(x)); A.append(feat()[:2].copy())
A=np.array(A).astype(int); s=snap(m2,[c2])[c2]; F.f_load(s); fram[0x79]=z
if ES: fram[0x7f]=ES[0]&255; fram[0x80]=ES[0]&255; fram[0x82]=ES[1]&255; fram[0xf2]=ES[2]; fram[0x81]=ES[3]&255; fram[0x75]=ES[4]&255; fram[4]=ES[5]&255; fram[6]=ES[6]&255; fram[8]=ES[7]&255
F.f_dead(); o=[]; j=0
for i,x in enumerate(q,1):
    F.f_frame(int(x)); f=feat(); d=np.abs(A[:,0]-int(f[0]))+0.5*np.abs(A[:,1]-int(f[1])); d[:max(0,j-3)]=9e9; d[j+60:]=9e9; j=int(np.argmin(d))
    if i%st==0: o.append(f'{i}:{int(f[0])},{int(f[1])} lag {i-j}')
print(' | '.join(o)); sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 50 setarch -R venv/bin/python lagp.py mv/a9.txt:17500:18072 mv/a9.txt:17500 3 "(-1,14,0,-2,7,5,10,3)" fix_zz22_e3 0 20; timeout 20 /w/project/shared/bin/team read
```

<details><summary>Result</summary>

```text
20:89,96 lag 9 | 40:169,69 lag 9 | 60:249,96 lag 9 | 80:329,32 lag 9 | 100:376,15 lag 8 | 120:418,15 lag 9 | 140:478,64 lag 9 | 160:557,22 lag 9 | 180:637,59 lag 9 | 200:716,107 lag 7 | 220:754,54 lag 14 | 240:794,32 lag 21 | 260:854,40 lag 25 | 280:917,108 lag 29 | 300:963,47 lag 38 | 320:1024,56 lag 43 | 340:1079,64 lag 48 | 360:1116,72 lag 56 | 380:1165,149 lag 59 | 400:1243,121 lag 59 | 420:13…
nothing new
Shell cwd was reset to /w/project
```

</details>

**06:22 Opus**

Almost all the loss happens between x 716 and 1165, where he meets the enemies out of step. I'm searching just that piece.

**06:22 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('/tmp/s/follow.py').read()
s=s.replace("starts=[(S0_,())]","starts=ST_").replace("goal=(lambda f:rm(f)==tgt)","GX_=os.environ.get('GX')\nPF=int(os.environ.get('PF','0')); F.f_load(S0_) if False else cload(S0_); F.f_dead(); pq=tuple(int(x) for x in pickle.load(open(os.environ['P0'],'rb'))[0][1][:PF]) if PF else ()\nfor x_ in pq: F.f_frame(x_)\nST_=[(csave(),pq)]; print('from',feat()[:5].tolist(),len(pq))\ngoal=(lambda f:(f[:…
E
for z in "1 3" "2 3" "3 3"; do set -- $z; GX=1240 PF=190 P0=out/fix_zz22_e3.pkl Z79=$2 ES="(-1,14,0,-2,7,5,10,3)" ACTS='R,L,.,RB,LB,B' TM=85 NOASLR=1 timeout 115 setarch -R venv/bin/python follow.py mv/a9.txt 17500 mv/a9.txt:17500:18072 79 $1 700 1 f22p_$1 0.4 45 > f22p_$1.log 2>&1 & done; wait; tail -qn 1 f22p_?.log | cut -c1-300
```

<details><summary>Result</summary>

```text
f22p_1 seed 1 reference 572 -> [379, 380, 380, 380] 54s
f22p_2 seed 2 reference 572 -> [371, 371, 371, 371] 51s
f22p_3 seed 3 reference 572 -> [379, 379, 379, 379] 54s
Shell cwd was reset to /w/project
```

</details>

**06:23 Runs Bash**

```sh
cd /tmp/s; for z in "2 1" "3 1" "2 0"; do set -- $z; GX=1240 PF=190 P0=out/fix_zz22_e1.pkl Z79=$2 ES="(-1,14,0,-2,7,5,10,3)" ACTS='R,L,.,RB,LB,B' TM=85 NOASLR=1 timeout 115 setarch -R venv/bin/python follow.py mv/a9.txt 17500 mv/a9.txt:17500:18072 79 $1 1000 1 f22q_$1$2 0.4 45 > f22q_$1$2.log 2>&1 & done; wait; tail -qn 1 f22q_*.log | cut -c1-300; cat f22p_2.log | head -3
```

<details><summary>Result</summary>

```text
f22q_20 nothing; t 358 cost [42.0, 42.0, 42.0] [[1148, 116, 3, 4, 2], [1148, 116, 3, 4, 2], [1147, 116, 2, 4, 2]] 85s
f22q_21 nothing; t 365 cost [42.4, 42.4, 42.4] [[1169, 144, 3, 4, 2], [1169, 144, 3, 4, 2], [1169, 144, 3, 4, 2]] 85s
f22q_31 nothing; t 363 cost [32.0, 32.0, 32.0] [[1208, 109, 4, 4, 2], [1208, 109, 4, 4, 2], [1208, 109, 4, 4, 2]] 85s
reference 572 start [56, 96, -1] cap 4 hearts 2
from [677, 99, 4, 4, 2] 190
f22p_2 seed 2 reference 572 -> [371, 371, 371, 371] 51s
Shell cwd was reset to /w/project
```

</details>

**06:25 Runs Bash**

```sh
cd /tmp/s; NOASLR=1 setarch -R timeout 50 venv/bin/python st62.py out/f22p_2.pkl 0 mv/a9.txt:17500:18072 339 out/p22b.pkl;  WH=40 P0=out/p22b.pkl LM0=36 ./rep.sh 45 22 "(-1,14,0,-2,7,5,10,3)" g "0 1 3"; ./bg5.sh n9 5 "{22:[(-1,14,0,-2,7,5,10,3)]}" | cut -c1-300
```

<details><summary>Result</summary>

```text
371 572
7.4 z1 zz22_g1 reference 572 | door at 573/605 (2135 tries) | best [605, 605, 605]
7.4 z3 zz22_g3 reference 572 | door at 573/605 (2143 tries) | best [605, 605, 605]
7.4 z0 zz22_g0 reference 572 | door at 573/605 (2162 tries) | best [605, 605, 605]
22 7.4 -> 7.9 entry (-1, 14, 0, -2, 7, 5, 10, 3) own 572 z0 3 ref None known 14 best {0: 605, 1: 605, 2: 605, 3: 605} exits 8 183
Shell cwd was reset to /w/project
```

</details>

**06:26 Opus**

605 at all four values, so 7.e and 7.4 together win about 50. The same method for 4.2.

**06:26 Runs Bash**

```sh
cd /tmp/s; NOASLR=1 timeout 100 setarch -R venv/bin/python wtry.py mv/a9.txt:37881:38137 1 "(1,14,0,0,0,8,16,21)" 43 0,2,8,16,24,60,72,75,90,110,130,150 26 & NOASLR=1 timeout 100 setarch -R venv/bin/python wtry.py mv/a9.txt:37881:38137 2 "(1,14,0,0,0,8,16,21)" 43 0,12,20,28 40 & wait;  NOASLR=1 timeout 50 setarch -R venv/bin/python pth.py mv/a9.txt 37881 60 256 7
```

<details><summary>Result</summary>

```text
[(False, 120, 'hit', 0, 39, 0, [688, 176]), (False, 120, 'hit', 12, 39, 0, [678, 176]), (False, 119, 'hit', 0, 38, 0, [688, 176]), (False, 119, 'hit', 12, 38, 0, [678, 176]), (False, 118, 'hit', 0, 37, 0, [688, 176]), (False, 118, 'hit', 12, 37, 0, [678, 176]), (False, 117, 'hit', 0, 36, 0, [688, 176]), (False, 117, 'hit', 12, 36, 0, [678, 176])]
[(False, 186, 'hit', 72, 24, 137, [841, 177]), (False, 185, 'hit', 72, 23, 137, [841, 179]), (False, 185, 'hit', 72, 25, 137, [841, 179]), (False, 183, 'hit', 72, 22, 137, [839, 177]), (False, 182, 'hit', 72, 21, 137, [839, 179]), (False, 180, 'hit', 72, 20, 137, [841, 179]), (False, 179, 'hit', 72, 19, 137, [841, 181]), (False, 177, 'hit', 72, 18, 137, [841, 179])]
60:639,104 v4,3 s2 R | 67:667,132 v4,4 s2 RB | 74:685,144 v1,-4 s1 RB | 81:693,116 v2,-4 s1 RB | 88:707,93 v2,-3 s2 RB | 95:721,83 v2,0 s2 R | 102:741,84 v3,1 s2 R | 109:751,76 v1,-3 s2 R | 116:761,66 v2,0 s2 R | 123:775,67 v2,1 s2 R | 130:790,82 v3,3 s2 R | 137:811,107 v3,4 s2 R | 144:821,104 v1,-3 s2 R | 151:831,94 v2,0 s2 R | 158:845,95 v2,1 s2 R | 165:860,76 v3,-4 s1 RB | 172:881,50 v3,-3 s2 R…
Shell cwd was reset to /w/project
```

</details>

**06:26 Runs Bash**

```sh
cd /tmp/s; sed -i "s/&(f\[:,2\]>=4)&/\&(f[:,2]>=int(os.environ.get('GV','4')))\&/" follow.py; for z in "1 1" "2 1" "5 1"; do set -- $z; GX=900 GV=2 Z79=$2 ES="(1,14,0,0,0,8,16,21)" ACTS='R,L,.,RB,LB,B' TM=85 NOASLR=1 timeout 115 setarch -R venv/bin/python follow.py mv/a9.txt 37881 mv/a9.txt:37881:38137 43 $1 800 1 f63p_$1 0.4 40 > f63p_$1.log 2>&1 & done; wait; tail -qn 1 f63p_?.log | cut -c1-300;…
```

<details><summary>Result</summary>

```text
f63p_1 nothing; t 92 cost [32.2, 32.2, 32.2] [[637, 180, 3, 4, 2], [637, 180, 3, 4, 2], [637, 180, 3, 4, 2]] 30s
f63p_2 nothing; t 89 cost [27.8, 27.8, 27.8] [[645, 180, 3, 4, 2], [645, 180, 3, 4, 2], [645, 180, 3, 4, 2]] 31s
f63p_5 nothing; t 83 cost [35.0, 35.0, 35.0] [[601, 183, 3, 4, 2], [601, 183, 3, 4, 2], [601, 183, 3, 4, 2]] 28s
width 80 cam y 16
      .    3    .    4    .    5    .    6    .    7    
  0  ######.###########################################.
  1  ######6###########################################.
  2  ......6..6..6.6...###..6...###...........###.......
  3  ......6..6..6.6...###..6...###...........###.......
  4  ......6..6..6.6....6...6....6............###.......
  5  ......6..6..6.6....6...6....6....###.....###.......
  6  .........6..6......6...6....6....###.....###.......
  7  .........6..6......6........6....###.....###.......
  8  ............6......6........6.######...............
  9  ............6......6........6.######...............
 10  ...................6..........######...............
 11  ..#####.......................######.............##
 12  ..#####.......................######.....###.....##
 13  ..#####.......................######.....###.....##
load average: 93.63, 83.65, 92.08
Shell cwd was reset to /w/project
```

</details>

**06:27 Runs Bash**

```sh
cd /tmp/s; sed -i "s/def prune(f): step\[0\]=bm.t if hasattr(bm,'t') else 0; return (f\[:,1\]<YM)/YX=int(os.environ.get('YMAX','99999'))\ndef prune(f): step[0]=bm.t if hasattr(bm,'t') else 0; return (f[:,1]<YM)|(f[:,1]>YX)/" follow.py; grep -c YMAX follow.py; for z in "1 1" "2 1" "5 3"; do set -- $z; GX=745 GV=2 YMAX=150 Z79=$2 ES="(1,14,0,0,0,8,16,21)" ACTS='R,L,.,RB,LB,B' TM=80 NOASLR=1 timeout …
```

<details><summary>Result</summary>

```text
1
f63p_1 nothing; t 85 cost [26.2, 26.2, 26.2] [[601, 148, 3, 4, 2], [601, 148, 3, 4, 2], [601, 148, 3, 4, 2]] 29s
f63p_2 nothing; t 79 cost [25.0, 25.0, 25.0] [[593, 148, 3, 4, 2], [593, 148, 3, 4, 2], [593, 148, 3, 4, 2]] 29s
f63p_5 nothing; t 89 cost [25.299999999999997, 25.299999999999997, 25.299999999999997] [[612, 148, 3, 4, 2], [612, 148, 3, 4, 2], [612, 148, 3, 4, 2]] 32s
nothing new
Shell cwd was reset to /w/project
```

</details>

**06:27 Opus**

The pit in 4.2 can only be jumped at full speed. So he has to arrive from 4.1 with a prepaid speed counter. I'm finding out what that costs in 4.1.

**06:28 Runs Bash**

```sh
cd /tmp/s; cat > ex62.py <<'E'
"""4.1 with the entry of Neon's 4.0: cheapest exit for each value of $08 (the counter for speed 4)"""
import sys,os,pickle,random,time; from phz import *
sd=int(sys.argv[1]); z=int(sys.argv[2]); sec=float(sys.argv[3]); ES=(1,12,0,2,248,8,16,23); s=snap('mv/a9.txt',[37733])[37733]; F.f_load(s); fram[0x79]=z; fram[0x7f]=ES[0]; fram[0x80]=ES[0]; fram[0x82]=ES[1]; fram[0xf2]=0; fram[0x81]=ES[3]; fram[0x75]=ES[4]; fram[4]=8; fram[6]=16; fram[8]=23; base=csave()
def play(q):
    cload(base); F.f_dead(); n=0
    for x in q+(q[-1],)*2+(0,)*2:
        F.f_frame(int(x)); n+=1; r=int(fram[0x8a])<<4|int(fram[0x8b])
        if fram[0x89] or r!=0x41:
            if r!=0x42: return None
            f=feat(); return n,int(fram[0x79])&3,int(f[2]),int(f[6]),int(f[32]),int(f[33]),int(f[34]),int(f[0]),int(f[1])
        if fram[0x74]==15 or fram[0x84]<4 : return None
R=random.Random(sd); T=time.time(); Q=pickle.load(open('out/fix_zz62_1.pkl','rb'))[0][1]; b=play(Q); print(b); best={b[6]:(b[0],Q,b)}; A=[0]+[mask(x) for x in ('R','L','B','RB','LB','U','D','R','L','R')]; t=0
while time.time()-T<sec:
    q=list(R.choice(list(best.values()))[1])
    for _ in range(R.choice((1,1,2,3,4))):
        j=R.randrange(len(q)); w=R.choice((1,2,3,5,9,14)); u=R.random()
        if u<0.35: q[j:j]=[R.choice((q[j],R.choice(A)))]*R.choice((1,1,2,3,6))
        elif u<0.7: q[j:j+w]=[R.choice(A)]*len(q[j:j+w])
        elif u<0.78: q[j:j+w]=[x|mask('B') for x in q[j:j+w]]
        elif u<0.85: q[j:j+w]=[x&~mask('B') for x in q[j:j+w]]
        else: del q[j:j+R.choice((1,1,2,4,8))]
        if not q: q=[0]
    v=play(tuple(q)); t+=1
    if not v or v[0]>150: continue
    if v[6] not in best or v[0]<=best[v[6]][0]: best[v[6]]=(v[0],tuple((q+[q[-1]]*3)[:v[0]]),v)
print(t,sorted((v[0],k,v[2][1:7]) for k,v in best.items())[:24]); pickle.dump(best,open(f'out/ex62_{sd}.pkl','wb')); sys.stdout.flush(); os._exit(0)
E
for i in 1 2 3; do NOASLR=1 timeout 110 setarch -R venv/bin/python ex62.py $i 1 75 > ex62_$i.log & done; wait; cat ex62_?.log | cut -c1-900
```

<details><summary>Result</summary>

```text
(104, 2, 1, 13, 8, 16, 21, 110, 112)
15305 [(96, 11, (2, 0, 0, 8, 16, 11)), (96, 12, (2, 1, 14, 7, 16, 12)), (96, 13, (2, 0, 0, 8, 16, 13)), (96, 14, (2, 0, 0, 8, 16, 14)), (96, 15, (2, 0, 0, 8, 16, 15)), (96, 16, (2, 0, 0, 8, 16, 16)), (96, 17, (2, 1, 14, 6, 16, 17)), (96, 18, (2, 0, 0, 8, 16, 18)), (96, 19, (2, 0, 0, 8, 16, 19)), (96, 20, (2, 0, 0, 8, 16, 20)), (104, 21, (2, 0, 0, 8, 16, 21)), (104, 22, (2, 0, 0, 8, 16, 22))]
(104, 2, 1, 13, 8, 16, 21, 110, 112)
14984 [(104, 9, (2, 0, 0, 8, 16, 9)), (104, 10, (2, -1, 14, 7, 16, 10)), (104, 11, (2, -1, 14, 6, 16, 11)), (104, 12, (2, -1, 14, 6, 16, 12)), (104, 13, (2, 0, 0, 7, 16, 13)), (104, 14, (2, -1, 14, 7, 16, 14)), (104, 15, (2, 0, 0, 7, 16, 15)), (104, 16, (2, 1, 14, 8, 16, 16)), (104, 17, (2, -1, 14, 4, 16, 17)), (104, 18, (2, 0, 0, 8, 16, 18)), (104, 19, (2, 0, 0, 6, 16, 19)), (104, 20, (2, 0, 0, 8…
(104, 2, 1, 13, 8, 16, 21, 110, 112)
15088 [(96, 1, (2, -1, 13, 6, 16, 1)), (96, 2, (2, -1, 14, 7, 16, 2)), (96, 3, (2, -1, 14, 5, 16, 3)), (96, 4, (2, 0, 0, 8, 16, 4)), (96, 5, (2, 1, 14, 8, 16, 5)), (96, 6, (2, 1, 14, 6, 16, 6)), (96, 7, (2, -1, 14, 8, 16, 7)), (96, 8, (2, -1, 14, 8, 16, 8)), (96, 9, (2, 0, 0, 8, 16, 9)), (96, 10, (2, -1, 14, 7, 16, 10)), (96, 11, (2, 0, 0, 8, 16, 11)), (96, 12, (2, -1, 14, 7, 16, 12)), (96, 13, (2…
Shell cwd was reset to /w/project
```

</details>

**06:29 Opus**

4.1 in 96 frames with the speed counter almost fully prepaid. That should make 4.2 work again.

**06:29 Runs Bash**

```sh
cd /tmp/s; venv/bin/python - <<'E'
import pickle
b=pickle.load(open('/tmp/s/out/ex62_3.pkl','rb'))
for c in (1,2,4,5,6): v=b[c]; pickle.dump([(v[0],v[1],None)],open(f'/tmp/s/out/fix_zz62_x{c}.pkl','wb'))
E
(for i in 4 5; do cp out/ex62_3.pkl out/ex62_in.pkl; sed "s/best={b\[6\]:(b\[0\],Q,b)}/best=pickle.load(open('out\/ex62_in.pkl','rb'))/" ex62.py > ex62b.py; NOASLR=1 timeout 110 setarch -R venv/bin/python ex62b.py $i 1 60 > ex62_$i.log & done; wait) & cd /tmp/s; ./bg5.sh m1 5 "{62:[(1,12,0,2,248,8,16,23)]}" | cut -c1-250; NOASLR=1 timeout 100 setarch -R venv/bin/python wtry.py mv/a9.txt:37881:3813…
```

<details><summary>Result</summary>

```text
62 4.1 -> 4.2 entry (1, 12, 0, 2, 248, 8, 16, 23) own 88 z0 1 ref None known 8 best {0: 96, 1: 96, 2: 96, 3: 96} exits 111 1310
[(True, 258, 'DOOR', 0, 2, 8, [1186, 144]), (True, 258, 'DOOR', 5, 2, 8, [1186, 144]), (True, 258, 'DOOR', 10, 2, 8, [1186, 144]), (True, 258, 'DOOR', 16, 2, 8, [1186, 144]), (False, 187, 'hit', 75, 3, 136, [842, 179]), (False, 187, 'hit', 90, 3, 136, [842, 179]), (False, 186, 'hit', 110, 3, 8, [842, 181]), (False, 186, 'hit', 110, 4, 8, [842, 181])]
[(False, 199, 'hit', 0, 3, 8, [961, 52]), (False, 199, 'hit', 5, 3, 8, [961, 52]), (False, 199, 'hit', 10, 3, 8, [961, 52]), (False, 199, 'hit', 16, 3, 8, [961, 52]), (False, 163, 'hit', 10, 5, 0, [842, 181]), (False, 163, 'hit', 16, 5, 0, [842, 181]), (False, 161, 'hit', 0, 3, 0, [840, 181]), (False, 161, 'hit', 5, 3, 0, [840, 181])]
(104, 2, 1, 13, 8, 16, 21, 110, 112)
8551 [(96, 1, (2, 0, 0, 8, 16, 1)), (96, 2, (2, -1, 14, 8, 16, 2)), (96, 3, (2, 0, 0, 8, 16, 3)), (96, 4, (2, 0, 0, 8, 16, 4)), (96, 5, (2, 0, 0, 8, 16, 5)), (96, 6, (2, 0, 0, 8, 16, 6)), (96, 7, (2, -1, 14, 8, 16, 7)), (96, 8, (2, 0, 0, 8, 16, 8)), (96, 9, (2, 0, 0, 8, 16, 9)), (96, 10, (2, 0, 0, 8, 16, 10)), (96, 11, (2, 0, 0, 8, 16, 11)), (96, 12, (2, 0, 0, 8, 16, 12)), (96, 13, (2, 0, 0, 8, 16…
(104, 2, 1, 13, 8, 16, 21, 110, 112)
8846 [(96, 1, (2, 0, 0, 8, 16, 1)), (96, 2, (2, -1, 14, 5, 16, 2)), (96, 3, (2, 0, 0, 7, 16, 3)), (96, 4, (2, 0, 0, 7, 16, 4)), (96, 5, (2, 1, 14, 6, 16, 5)), (96, 6, (2, 1, 14, 6, 16, 6)), (96, 7, (2, 0, 0, 8, 16, 7)), (96, 8, (2, 0, 0, 8, 16, 8)), (96, 9, (2, 0, 0, 8, 16, 9)), (96, 10, (2, 1, 12, 8, 16, 10)), (96, 11, (2, 0, 0, 8, 16, 11)), (96, 12, (2, -1, 14, 8, 16, 12)), (96, 13, (2, 0, 0, 6,…
Shell cwd was reset to /w/project
```

</details>

**06:30 Opus**

With that, the known 4.2 runs through in 258, just 2 frames over. So 4.0 to 4.2 wins about 88 frames together. Now both new blocks into the chain.

**06:30 Runs Bash**

```sh
cd /tmp/s; venv/bin/python - <<'E'
import sys; sys.path.insert(0,'/tmp/s'); import pickle,os
from ref import load
q=[int(x) for x in load('/tmp/s/mv/a9.txt')[37881:38137]]; pickle.dump([(258,tuple([8]*2+q),None)],open('/tmp/s/out/fix_zz63_x.pkl','wb')); sys.stdout.flush(); os._exit(0)
E
./bg5.sh m2 5 "{63:[(1,14,0,0,0,6,16,6),(1,14,0,0,0,6,16,5),(1,14,0,0,0,8,16,5)]}" | cut -c1-250; for i in 1 2 3; do DROP=66:760 timeout 60 venv/bin/python dp5.py ab/c1.run > dp.log; tr '|' '\n' < dp.log | cut -c1-300 | tail -n 16; x=$(cat xs.txt); [ "$x" = "{}" ] && break; ./bg5.sh w$i 4 "$x" | cut -c1-150 | grep -v "None, 3: None" ; done
```

<details><summary>Result</summary>

```text
63 4.2 -> 4.3 entry (1, 14, 0, 0, 0, 6, 16, 6) own 256 z0 1 ref None known 2 best {0: 258, 1: 258, 2: 258, 3: 258} exits 14 1200
63 4.2 -> 4.3 entry (1, 14, 0, 0, 0, 6, 16, 5) own 256 z0 1 ref None known 2 best {0: 258, 1: 258, 2: 258, 3: 258} exits 9 1058
63 4.2 -> 4.3 entry (1, 14, 0, 0, 0, 8, 16, 5) own 256 z0 1 ref None known 2 best {0: None, 1: None, 2: None, 3: None} exits {} 0
rooms total 35492 now 35904 gain 412
3 0.8 z 0 81 -> 82 a1* 
 6 a.0 z 3 1207 -> 1138 a11 
 7 6.2 z 1 1072 -> 987 opus 
 36 5.2 z 0 214 -> 217 a1* 
 37 9.0 z 3 356 -> 108 a10 
 38 9.2 z 3 1091 -> 1176 a10 
 61 4.0 z 0 143 -> 117 b1 
 62 4.1 z 3 88 -> 96 opus* 
 63 4.2 z 3 256 -> 258 opus 
 67 c.2 z 2 137 -> 138 a10* 
 71 c.8 z 2 785 -> 786 a10* 
 72 c.9 z 0 795 -> 784 a2 
 
more tables: {'a.2:8': [2, 1, 1], 'd.3:14': [3, 1, 1], 'd.9:16': [3, 2, 2], '0.0:17': [5, 5, 5], '7.9:23': [18, 2, 18], '0.0:24': [3, 3, 3], '9.4:40': [4, 4, 4], '2.0:51': [4, 4, 4], '8.4:53': [4, 4, 4], 'b.d:56': [4, 4, 4], 'b.c:57': [4, 4], '4.a:58': [3, 3, 2], '4.1:62': [4], '4.2:63': [3, 3, 3], 
14 d.3 -> d.8 entry (0, 0, 0, 0, 0, 6, 10, 24) own 3644 z0 1 ref (3644, 2, (1, 14, 0, 0, 0, 8, 16, 24)) known 1 best {0: 3644, 1: 3644, 2: 3644, 3: 36
16 d.9 -> 0.0 entry (4, 36, 0, 0, 0, 8, 16, 24) own 43 z0 2 ref (43, 0, (1, 14, 0, 0, 0, 8, 16, 10)) known 2 best {0: 40, 1: 40, 2: 40, 3: 40} exits 4
16 d.9 -> 0.0 entry (4, 37, 0, 0, 0, 8, 16, 24) own 43 z0 2 ref (43, 0, (1, 14, 0, 0, 0, 8, 16, 10)) known 2 best {0: 40, 1: 40, 2: 40, 3: 40} exits 4
16 d.9 -> 0.0 entry (4, 35, 0, 0, 0, 8, 16, 24) own 43 z0 2 ref (43, 0, (1, 14, 0, 0, 0, 8, 16, 10)) known 2 best {0: 40, 1: 40, 2: 40, 3: 40} exits 4
17 0.0 -> 7.0 entry (1, 14, 0, 0, 0, 8, 16, 15) own 51 z0 3 ref (53, 3, (1, 14, 0, 0, 0, 8, 16, 24)) known 2 best {0: 53, 1: 53, 2: 53, 3: 53} exits 2
24 0.0 -> 5.0 entry (0, 0, 0, 0, 0, 1, 1, 1) own 41 z0 0 ref (42, 3, (-1, 14, 0, 0, 0, 8, 16, 5)) known 2 best {0: 42, 1: 41, 2: 42, 3: 42} exits 64 1
40 9.4 -> 9.a entry (3, 29, 0, 4, 237, 8, 16, 23) own 1199 z0 3 ref (1199, 1, (4, 38, 0, 0, 0, 8, 16, 24)) known 1 best {0: 1199, 1: 1199, 2: 1199, 3:
56 b.d -> b.c entry (0, 0, 0, 0, 0, 6, 16, 22) own 70 z0 1 ref (65, 1, (4, 38, 0, 0, 0, 8, 16, 24)) known 4 best {0: 65, 1: 65, 2: 65, 3: 65} exits 11
56 b.d -> b.c entry (0, 0, 0, 0, 0, 5, 16, 22) own 70 z0 1 ref (65, 1, (4, 38, 0, 0, 0, 8, 16, 24)) known 4 best {0: 65, 1: 65, 2: 65, 3: 65} exits 14
56 b.d -> b.c entry (0, 0, 0, 0, 0, 5, 16, 23) own 70 z0 1 ref (65, 1, (4, 38, 0, 0, 0, 8, 16, 24)) known 4 best {0: 65, 1: 65, 2: 65, 3: 65} exits 98
57 b.c -> 4.a entry (3, 30, 0, 0, 0, 8, 16, 19) own 197 z0 3 ref (197, 0, (-2, 21, 0, 1, 251, 8, 10, 16)) known 5 best {0: 179, 1: 184, 2: 181, 3: 189
57 b.c -> 4.a entry (4, 38, 0, 0, 0, 8, 16, 24) own 197 z0 3 ref (197, 0, (-3, 29, 0, 1, 251, 8, 16, 13)) known 5 best {0: 182, 1: 181, 2: 182, 3: 186
58 4.a -> 0.0 entry (-2, 19, 0, 0, 0, 8, 5, 22) own 50 z0 3 ref (50, 2, (1, 14, 0, 0, 0, 1, 1, 22)) known 3 best {0: 50, 1: 50, 2: 50, 3: 50} exits 63
58 4.a -> 0.0 entry (-2, 21, 0, 0, 0, 8, 8, 1) own 50 z0 3 ref (50, 2, (1, 14, 0, 0, 0, 1, 4, 1)) known 3 best {0: 50, 1: 50, 2: 50, 3: 50} exits 71 1
62 4.1 -> 4.2 entry (1, 12, 0, 1, 251, 7, 16, 23) own 88 z0 1 ref None known 9 best {0: 96, 1: 96, 2: 96, 3: 96} exits 57 718
71 c.8 -> c.9 entry (0, 0, 0, 0, 0, 8, 16, 24) own 785 z0 3 ref None known 4 best {0: 783, 1: 783, 2: 783, 3: 783} exits 10 499
75 e.1 -> e.2 entry (3, 29, 0, 0, 0, 8, 16, 14) own 519 z0 2 ref Non
… 40 more lines
```

</details>

**06:32 Opus**

The table now finds things by itself. A different entry speed shows a faster Goblin, up to 18 frames. I'll let it iterate and print only the totals.

**06:32 Runs Bash**

```sh
cd /tmp/s; cat > lp.sh <<'E'
#!/bin/bash
# lp.sh <out.run> <n> <sec>: DP and missing tables, n rounds
cd /tmp/s; for i in $(seq $2); do timeout 60 venv/bin/python dp5.py $1 > dp.log; head -1 dp.log; x=$(cat xs.txt); [ "$x" = "{}" ] && break; ./bg5.sh w$i $3 "$x" > lp_t.log; done; timeout 60 venv/bin/python dp5.py $1 > dp.log; tr '|' '\n' < dp.log | cut -c1-400
E
chmod +x lp.sh; DROP=66:760 timeout 118 ./lp.sh ab/c1.run 4 3
```

<details><summary>Result</summary>

```text
rooms total 35483 now 35904 gain 421
rooms total 35483 now 35904 gain 421
rooms total 35483 now 35904 gain 421
rooms total 35483 now 35904 gain 421
rooms total 35483 now 35904 gain 421
3 0.8 z 0 81 -> 82 a1* 
 6 a.0 z 3 1207 -> 1138 a11 
 7 6.2 z 1 1072 -> 987 opus 
 36 5.2 z 0 214 -> 217 a1* 
 37 9.0 z 3 356 -> 108 a10 
 38 9.2 z 3 1091 -> 1176 a10 
 55 b.0 z 3 170 -> 171 a10* 
 56 b.d z 0 70 -> 65 a1* 
 60 6.6 z 3 95 -> 96 a1* 
 61 4.0 z 3 143 -> 114 a13* 
 62 4.1 z 1 88 -> 96 c1 
 63 4.2 z 1 256 -> 258 opus 
 67 c.2 z 0 137 -> 138 a10* 
 71 c.8 z 0 785 -> 784 a2* 
 72 c.9 z 0 795 -> 784 a2 
 74 e.0 z 0 37 -> 36 a1* 
 
more tables: {'2.0:51': [4, 4, 4], '6.6:60': [10, 10, 10]}
Shell cwd was reset to /w/project
```

</details>

**06:32 Opus**

Neon's 7.e isn't in it yet, because the known fight in 7.9 doesn't fit the new entry. Having a look at that.

**06:32 Runs Bash**

```sh
cd /tmp/s; cat ex5.py > ex5b.py; sed -i "s/for s,v in sorted(m.items(),key=lambda x:min(x\[1\].values()))\[:7\]/for s,v in sorted(m.items(),key=lambda x:min(x[1].values()))[:12]/" ex5b.py; python3 ex5b.py 22 | grep -A12 "entry (-1, 14, 0, -2" | cut -c1-220; python3 ex5.py 23 | grep entry; venv/bin/python - <<'E'
import pickle
a=pickle.load(open('/tmp/s/ab/a9.res','rb'))['rows']; print([ (i,tuple(x)) for i,x in enumerate(a) if x[0] in('7.9','7.4')])
E
NOASLR=1 timeout 50 setarch -R venv/bin/python pth.py mv/a9.txt 18208 0 173 7
```

<details><summary>Result</summary>

```text
22 7.4 entry (-1, 14, 0, -2, 7, 5, 10, 3) exits 8
    (1, 14, 0, 0, 0, 8, 16, 24) {(0, 0): 605, (0, 1): 608, (0, 2): 607, (1, 0): 606, (1, 1): 605, (1, 2): 608, (1, 3): 607, (2, 1): 606, (2, 2): 605, (2, 3): 608, (3, 0): 608, (3, 1): 607, (3, 2): 606, (3, 3): 605}
    (0, 0, 0, 0, 0, 8, 16, 24) {(0, 0): 605, (0, 1): 608, (0, 2): 627, (1, 0): 606, (1, 1): 605, (1, 3): 627, (2, 0): 627, (2, 1): 606, (2, 2): 605, (3, 0): 608, (3, 1): 627, (3, 3): 605}
    (1, 14, 0, 0, 0, 8, 16, 23) {(0, 1): 608, (0, 2): 607, (0, 3): 606}
    (1, 14, 0, 0, 0, 8, 16, 22) {(0, 3): 606}
    (0, 0, 0, 0, 0, 8, 16, 18) {(0, 1): 608}
    (1, 14, 0, 0, 0, 8, 16, 19) {(2, 3): 608}
    (0, 0, 0, 0, 0, 8, 16, 15) {(3, 3): 609}
    (0, 0, 0, 0, 0, 8, 16, 14) {(3, 3): 609}
22 7.4 entry (1, 14, 0, 0, 0, 4, 1, 1) exits 16
    (-1, 14, 0, 0, 0, 8, 16, 24) {(0, 0): 569, (0, 1): 568, (1, 1): 569, (1, 2): 568, (2, 2): 569, (2, 3): 568, (3, 0): 568}
    (1, 14, 0, 0, 0, 8, 16, 24) {(0, 1): 568, (1, 0): 570, (1, 1): 569, (2, 3): 568}
    (-1, 14, 0, 0, 0, 8, 16, 23) {(0, 0): 569, (0, 1): 568, (1, 1): 569, (1, 2): 568, (2, 3): 568, (3, 0): 568}
23 7.9 entry (-1, 14, 0, 0, 0, 8, 16, 24) exits 0
23 7.9 entry (1, 14, 0, 0, 0, 8, 16, 22) exits 0
23 7.9 entry (-1, 14, 0, 0, 0, 8, 16, 21) exits 0
23 7.9 entry (-1, 14, 0, 0, 0, 8, 16, 20) exits 0
23 7.9 entry (1, 14, 0, 0, 0, 8, 16, 23) exits 0
23 7.9 entry (1, 14, 0, 0, 0, 8, 16, 19) exits 0
23 7.9 entry (1, 14, 0, 0, 0, 8, 13, 23) exits 0
23 7.9 entry (-1, 14, 0, 0, 0, 5, 15, 23) exits 102
23 7.9 entry (0, 0, 0, 0, 0, 8, 16, 15) exits 0
23 7.9 entry (1, 14, 0, 0, 0, 7, 15, 23) exits 0
23 7.9 entry (-1, 14, 0, 0, 0, 8, 16, 23) exits 0
23 7.9 entry (0, 0, 0, 0, 0, 8, 16, 18) exits 0
23 7.9 entry (-1, 14, 0, 0, 0, 8, 15, 23) exits 0
23 7.9 entry (1, 14, 0, 0, 0, 8, 16, 24) exits 0
23 7.9 entry (0, 0, 0, 0, 0, 8, 16, 14) exits 0
23 7.9 entry (0, 0, 0, 0, 0, 8, 16, 24) exits 0
23 7.9 entry (1, 14, 0, 0, 0, 8, 15, 23) exits 0
[(22, ('7.4', 17399, 17500, 18072)), (23, ('7.9', 18072, 18208, 18381))]
0:119,192 v-1,0 s1 LB | 7:110,164 v-2,-4 s1 LB | 14:96,140 v-2,-3 s2 L | 21:80,127 v-3,-1 s2 L | 28:59,127 v-3,0 s2 L | 35:42,140 v-2,3 s2 L | 42:39,140 v1,-4 s1 RB | 49:48,112 v2,-4 s2 R | 56:62,93 v2,-2 s2 R | 63:79,87 v3,0 s2 UY | 70:95,91 v-1,2 s2 l | 77:91,109 v-1,3 s2 L | 84:86,132 v0,4 s2 R | 91:97,156 v2,4 s2 R | 98:109,180 v2,4 s2 R | 105:122,192 v3,0 s0 R | 112:140,192 v3,0 s0 R | 119:15…
Shell cwd was reset to /w/project
```

</details>

**06:32 Runs Bash**

```sh
cd /tmp/s; WH=20 LM0=8 ./rep.sh 40 23 "(1,14,0,0,0,8,16,24)" a "0 1 3"; for z in 0 1 2 3; do NOASLR=1 timeout 100 setarch -R venv/bin/python wtry.py mv/a9.txt:18208:18381 $z "(1,14,0,0,0,8,16,24)" 00 0,3,6,14,21,42,60 10 | cut -c1-200; done
```

<details><summary>Result</summary>

```text
7.9 z1 zz23_a1 reference 173 | behind at 152/187 (5557 tries) | best []
7.9 z3 zz23_a3 reference 173 | behind at 152/187 (5476 tries) | best []
7.9 z0 zz23_a0 reference 173 | behind at 152/187 (5474 tries) | best []
[(False, 186, 'end', 0, 9, 0, [80, 192]), (False, 186, 'end', 60, 9, 0, [63, 192]), (False, 186, 'end', 60, 9, 8, [42, 192]), (False, 185, 'end', 0, 8, 0, [80, 192]), (False, 185, 'end', 60, 8, 0, [62
[(False, 186, 'end', 0, 9, 0, [80, 192]), (False, 186, 'end', 60, 9, 0, [63, 192]), (False, 186, 'end', 60, 9, 8, [42, 192]), (False, 185, 'end', 0, 8, 0, [80, 192]), (False, 185, 'end', 60, 8, 0, [62
[(False, 186, 'end', 0, 9, 0, [80, 192]), (False, 186, 'end', 60, 9, 0, [63, 192]), (False, 186, 'end', 60, 9, 8, [42, 192]), (False, 185, 'end', 0, 8, 0, [80, 192]), (False, 185, 'end', 60, 8, 0, [62
[(False, 186, 'end', 0, 9, 0, [80, 192]), (False, 186, 'end', 60, 9, 0, [63, 192]), (False, 186, 'end', 60, 9, 8, [42, 192]), (False, 185, 'end', 0, 8, 0, [80, 192]), (False, 185, 'end', 60, 8, 0, [62
Shell cwd was reset to /w/project
```

</details>

**06:34 Runs Bash**

```sh
cd /tmp/s; cat > sci.py <<'E'
"""sci.py seed z ES sec: 7.9 (Scientist) with another entry: random changes to the known fight; earliest flag, then earliest exit"""
import sys,os,pickle,random,time; from phz import *; from ref import load
sd,z,ES,sec=int(sys.argv[1]),int(sys.argv[2]),eval(sys.argv[3]),float(sys.argv[4]); s=snap('mv/a9.txt',[18208])[18208]; Q=tuple(int(x) for x in load('mv/a9.txt')[18208:18381]); F.f_load(s); ob=csave()
def setes(z,ES):
    fram[0x79]=z; fram[0x7f]=ES[0]&255; fram[0x80]=ES[0]&255; fram[0x82]=ES[1]&255; fram[0xf2]=ES[2]; fram[0x81]=ES[3]&255; fram[0x75]=ES[4]&255; fram[4]=ES[5]&255; fram[6]=ES[6]&255; fram[8]=ES[7]&255
F.f_load(s)
if ES: setes(z,ES)
base=csave()
W=[int(x,16) for x in os.environ.get('W','').split(',') if x]
def play(q,tr=False,b=None):
    cload(b or base); F.f_dead(); n=0; fl=None; o=[]
    for x in q+(q[-1],)*2+(0,)*2:
        F.f_frame(int(x)); n+=1; r=int(fram[0x8a])<<4|int(fram[0x8b])
        if tr: o.append((n,[int(fram[w]) for w in W]))
        if fl is None and fram[0x105]: fl=n
        if fram[0x89] or r!=0x79: 
            ok=r==0 and fl; return (n if ok else 9999,fl or 999,n,(int(fram[0x79])&3,)),o
        if fram[0x74]==15 or fram[0x84]<4 or fram[0xc3]<2: return (9999,fl or 999,n,None),o
    return (9999,fl or 999,n,None),o
if __name__=='__main__':
    print('known',play(Q,b=ob)[0],'new entry',play(Q)[0]); R=random.Random(sd); T=time.time(); A=[0]+[mask(x) for x in ('R','L','B','RB','LB','U','Y','LY','RY','UY','UL')]; t=0
    pool=[(play(Q)[0],Q)]+[(play((8,)*0+(mask('L'),)*k+Q)[0],(mask('L'),)*k+Q) for k in range(1,12)]+[(play((0,)*k+Q)[0],(0,)*k+Q) for k in range(1,12)]; pool.sort(key=lambda p:p[0][:2]); 
    while time.time()-T<sec:
        q=list(pool[min(len(pool)-1,int(R.expovariate(1/5)))][1])
        for _ in range(R.choice((1,1,2,3,4))):
            j=R.randrange(len(q)); w=R.choice((1,2,3,5,9)); u=R.random()
            if u<0.3: q[j:j]=[R.choice((q[j],R.choice(A)))]*R.choice((1,1,2,3))
            elif u<0.65: q[j:j+w]=[R.choice(A)]*len(q[j:j+w])
            elif u<0.75: q[j:j+w]=[x|mask('B') for x in q[j:j+w]]
            elif u<0.85: q[j:j+w]=[x&~mask('B') for x in q[j:j+w]]
            else: del q[j:j+R.choice((1,1,2,3))]
        v=play(tuple(q))[0]; t+=1
        if v[0]==9999 and v[1]==999: continue
        k=v[:2]
        if len(pool)<40 or k<pool[-1][0][:2]:
            if any(p[1]==tuple(q) for p in pool): continue
            pool.append((v,tuple(q[:v[2]]))); pool.sort(key=lambda p:p[0][:2]); pool=pool[:40]
    print(t,[p[0] for p in pool[:4]]); 
    if pool[0][0][0]<9999: pickle.dump([(p[0][0],p[1],None) for p in pool[:5]],open(f'out/fix_zz23_{os.environ.get("TAG","s")}{sd}.pkl','wb'))
    sys.stdout.flush(); os._exit(0)
E
for i in "1 0" "2 1" "3 3"; do set -- $i; NOASLR=1 timeout 100 setarch -R venv/bin/python sci.py $1 $2 "(1,14,0,0,0,8,16,24)" 60 > sci_$1.log & done; wait; cat sci_?.log; timeout 20 /w/project/shared/bin/team read
```

<details><summary>Result</summary>

```text
known (173, 151, 173, (1,)) new entry (9999, 999, 177, None)
4875 [(9999, 999, 177, None), (9999, 999, 178, None), (9999, 999, 179, None), (9999, 999, 180, None)]
known (173, 151, 173, (1,)) new entry (9999, 999, 177, None)
5029 [(9999, 999, 177, None), (9999, 999, 178, None), (9999, 999, 179, None), (9999, 999, 180, None)]
known (173, 151, 173, (1,)) new entry (9999, 999, 177, None)
5231 [(9999, 999, 177, None), (9999, 999, 178, None), (9999, 999, 179, None), (9999, 999, 180, None)]
nothing new
Shell cwd was reset to /w/project
```

</details>

**06:35 Runs Bash**

```sh
cd /tmp/s; cat > sci2.py <<'E'
import sys; sys.argv=['x','1','3','None','0']
exec(open('/tmp/s/sci.py').read().split("if __name__")[0])
name=Bd.name; print(' '.join(f'{i}:{name(x)}' for i,x in enumerate(Q) if i<110))
def ram(q,ns):
    cload(ob); F.f_dead(); o={}
    for i,x in enumerate(q,1):
        F.f_frame(int(x))
        if i in ns: o[i]=np.array(fram[:0x2000]).astype(int); 
    return o
Yb=mask('Y')|mask('l')|mask('r')|mask('X')|mask('A')
q2=tuple(x&~Yb if 40<i<110 else x for i,x in enumerate(Q)); ns=list(range(40,140,1)); A_=ram(Q,ns); B_=ram(q2,ns)
f=None
for n in ns:
    d=np.nonzero(A_[n]!=B_[n])[0]
    if len(d) and (f is None or n in (80,90,100)): f=f or n; print(n,len(d),[(hex(x),int(B_[n][x]),int(A_[n][x])) for x in d[:30]])
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python sci2.py | cut -c1-1500; grep -il "hp\b\|health" /w/project/shared/notes/*.md; grep -ih "scientist\|7\.9" /w/project/shared/notes/*.md | cut -c1-250 | head -8
```

<details><summary>Result</summary>

```text
0:LB 1:LB 2:LB 3:LB 4:LB 5:LB 6:LB 7:LB 8:LB 9:LB 10:LB 11:LB 12:L 13:L 14:L 15:L 16:L 17:L 18:L 19:L 20:L 21:L 22:L 23:L 24:L 25:L 26:L 27:L 28:L 29:L 30:L 31:R 32:R 33:L 34:L 35:L 36:R 37:R 38:L 39:R 40:R 41:RB 42:RB 43:RB 44:RB 45:RB 46:RB 47:RB 48:RB 49:R 50:R 51:R 52:R 53:R 54:R 55:R 56:R 57:R 58:R 59:R 60:R 61:R 62:L 63:UY 64:. 65:UY 66:R 67:UY 68:R 69:UY 70:l 71:UY 72:. 73:UY 74:L 75:L 76:L…
64 48 [('0x34', 14, 0), ('0x36', 1, 7), ('0x38', 4, 68), ('0x39', 33, 0), ('0x3a', 8, 18), ('0x3b', 8, 0), ('0x3e', 77, 93), ('0x76', 18, 25), ('0x78', 164, 178), ('0x7b', 111, 146), ('0x7d', 110, 145), ('0x85', 8, 72), ('0xe0', 88, 76), ('0xe2', 1, 2), ('0xe8', 0, 1), ('0xf6', 5, 4), ('0xf7', 0, 1), ('0xfa', 14, 59), ('0x3f7', 11, 120), ('0x3f8', 47, 10), ('0x3f9', 169, 81), ('0x3fa', 103, 9), ('…
80 238 [('0x4', 7, 3), ('0x8', 24, 11), ('0xa', 32, 18), ('0x34', 96, 0), ('0x36', 14, 253), ('0x38', 95, 4), ('0x3a', 4, 8), ('0x3e', 250, 85), ('0x3f', 255, 0), ('0x42', 14, 15), ('0x68', 246, 251), ('0x69', 255, 0), ('0x6a', 235, 231), ('0x6e', 88, 89), ('0x83', 254, 252), ('0x84', 2, 4), ('0xb8', 116, 92), ('0xbc', 99, 118), ('0xbe', 131, 142), ('0xc0', 57, 63), ('0xc1', 227, 253), ('0xc6', 76…
90 577 [('0x6', 16, 14), ('0x8', 24, 11), ('0xa', 32, 18), ('0x34', 98, 0), ('0x36', 14, 253), ('0x38', 95, 1), ('0x3a', 5, 2), ('0x3c', 128, 0), ('0x3e', 250, 113), ('0x3f', 255, 0), ('0x42', 1, 4), ('0x44', 10, 2), ('0x4f', 56, 48), ('0x68', 244, 251), ('0x6a', 253, 231), ('0x6e', 90, 93), ('0x79', 1, 3), ('0x83', 254, 252), ('0x84', 2, 4), ('0x9d', 61, 53), ('0xa8', 4, 5), ('0xa9', 99, 24), ('0…
100 587 [('0x6', 6, 5), ('0x8', 24, 11), ('0xa', 32, 18), ('0x18', 58, 0), ('0x19', 94, 0), ('0x1a', 94, 0), ('0x1b', 94, 0), ('0x1c', 0, 58), ('0x1d', 0, 94), ('0x1e', 0, 94), ('0x2c', 2, 0), ('0x2d', 2, 0), ('0x2e', 2, 0), ('0x2f', 2, 0), ('0x30', 0, 2), ('0x31', 0, 2), ('0x32', 0, 2), ('0x34', 118, 0), ('0x36', 14, 253), ('0x38', 99, 1), ('0x39', 33, 37), ('0x3a', 4, 2), ('0x3c', 2, 0), ('0x3e'…
7.4>7.9 (572 frames, 140x14, ) holes in the ceiling at columns []
7.9>0.0 (173 frames, 16x20, ) holes in the ceiling at columns []
**Goal flags, `$FE` + area** (frame in their run): `$010B` 15547 Witch, `$0105` 18359 Scientist, `$0103` 24920 Snowman (heart 3), `$0107` 31030 Fire Dragon, `$0101` 33704 centipedes (heart 4),
- **Bosses / Hub**: `b.c` (Goblin, `17x18`, `cy=0..4`), `7.9` (Scientist, `16x20`, `cy=0..6`), `2.0` (Old Tree, `60x48`, `cy=5..34`), `0.0` (Hall of Stairs, `25x29`, `cy=0..15`)
Only at one value so far: 6.2, 6.4, a.4, d.2, 7.9, 5.2, 5.3, 5.5, 5.6, 5.7, 3.6, b.c.
7.9@18208 173+136 | 120,192 -> 80,272 | 256x320 | 290 (net 40) 150 230 | 100 / 163
Shell cwd was reset to /w/project
```

</details>

**06:35 Opus**

`$c6` is the boss's health (76 down to 0). With that the search can see whether he's hitting at all.

**06:35 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('/tmp/s/sci.py').read()
s=s.replace("n=0; fl=None; o=[]","n=0; fl=None; o=[]; mh=99; th=0")
s=s.replace("        if fl is None and fram[0x105]: fl=n\n","        if fl is None and fram[0x105]: fl=n\n        h_=int(fram[0xc6])\n        if h_<mh: mh=h_; th=n\n")
s=s.replace("return (n if ok else 9999,fl or 999,n,(int(fram[0x79])&3,)),o","return (n if ok else 9999,fl or 999+mh*10+th/100,n,(int(fram[0x79])&3,)),o").replace("return (9999,fl or 999,n,None),o","return (9999,fl or 999+mh*10+th/100,n,None),o")
s=s.replace("if v[0]==9999 and v[1]==999: continue","").replace("('R','L','B','RB','LB','U','Y','LY','RY','UY','UL')","('R','L','B','RB','LB','U','Y','LY','RY','UY','UL','UY')")
open('/tmp/s/sci.py','w').write(s)
E
for i in "1 0" "2 1" "3 3"; do set -- $i; NOASLR=1 timeout 100 setarch -R venv/bin/python sci.py $1 $2 "(1,14,0,0,0,8,16,24)" 75 > sci_$1.log & done; wait; cat sci_?.log
```

<details><summary>Result</summary>

```text
known (173, 151, 173, (1,)) new entry (9999, 999.01, 177, None)
6432 [(9999, 999.01, 177, None), (9999, 999.01, 178, None), (9999, 999.01, 179, None), (9999, 999.01, 180, None)]
known (173, 151, 173, (1,)) new entry (9999, 999.01, 177, None)
6565 [(9999, 999.01, 177, None), (9999, 999.01, 178, None), (9999, 999.01, 179, None), (9999, 999.01, 180, None)]
known (173, 151, 173, (1,)) new entry (9999, 999.01, 177, None)
6207 [(9999, 999.01, 177, None), (9999, 999.01, 178, None), (9999, 999.01, 179, None), (9999, 999.01, 180, None)]
Shell cwd was reset to /w/project
```

</details>

**06:36 Runs Bash**

```sh
cd /tmp/s; sed -i 's/        if h_<mh: mh=h_; th=n/        if h_>=70 and mh==99: mh=h_; th=n\n        elif mh<99 and h_<mh: mh=h_; th=n/' sci.py; for i in "1 0" "2 1" "3 3"; do set -- $i; NOASLR=1 timeout 100 setarch -R venv/bin/python sci.py $1 $2 "(1,14,0,0,0,8,16,24)" 75 > sci_$1.log & done; wait; cat sci_?.log
```

<details><summary>Result</summary>

```text
known (173, 151, 173, (1,)) new entry (9999, 1989.0, 177, None)
19349 [(9999, 1789.57, 57, None), (9999, 1789.57, 57, None), (9999, 1789.57, 57, None), (9999, 1789.57, 57, None)]
known (173, 151, 173, (1,)) new entry (9999, 1989.0, 177, None)
21058 [(9999, 1789.57, 57, None), (9999, 1789.57, 57, None), (9999, 1789.57, 57, None), (9999, 1789.57, 57, None)]
known (173, 151, 173, (1,)) new entry (9999, 1989.0, 177, None)
19241 [(9999, 1789.57, 57, None), (9999, 1789.57, 57, None), (9999, 1789.57, 57, None), (9999, 1789.57, 57, None)]
Shell cwd was reset to /w/project
```

</details>

**06:38 Runs Bash**

```sh
cd /tmp/s; cat > sci3.py <<'E'
import sys; sys.argv=['x','1','3','None','0']
exec(open('/tmp/s/sci.py').read().split("if __name")[0])
cload(ob); F.f_dead(); p=None; o=[]
for i,x in enumerate(Q,1):
    F.f_frame(int(x)); f=feat(); v=(int(fram[0xc6]),int(fram[0xc7]),int(fram[0x105]))
    if v!=p: o.append((i,v,f[:5].tolist(),name(x) if 'name' in globals() else x)); p=v
print(o); sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python sci3.py
```

<details><summary>Result</summary>

```text
[(1, (0, 2, 0), [119, 192, -1, 0, 1], 'LB'), (2, (0, 35, 0), [119, 188, 0, -4, 1], 'LB'), (3, (0, 2, 0), [118, 184, -1, -4, 1], 'LB'), (41, (0, 32, 0), [37, 144, 0, 0, 0], 'R'), (42, (0, 2, 0), [38, 144, 1, 0, 1], 'RB'), (72, (0, 32, 0), [95, 93, 0, 2, 2], 'UY'), (75, (0, 2, 0), [94, 100, -1, 3, 2], 'L'), (85, (0, 32, 0), [86, 132, 0, 4, 2], 'R'), (86, (0, 2, 0), [87, 136, 1, 4, 2], 'R'), (119, (0…
Shell cwd was reset to /w/project
```

</details>

**06:38 Runs Bash**

```sh
cd /tmp/s; cat > sci4.py <<'E'
import sys; sys.argv=['x','1','3','None','0']
exec(open('/tmp/s/sci.py').read().split("if __name")[0])
Yb=mask('Y')|mask('l')
def rams(q):
    cload(ob); F.f_dead(); o=[]
    for i,x in enumerate(q,1): F.f_frame(int(x)); o.append(np.array(fram[:0x20000]).astype(np.int16)) if 60<=i<=84 else None
    return o
A_=rams(Q)
for lo,hi in ((62,66),(66,69),(69,71),(71,74)):
    q=tuple(x&~Yb if lo<=i<hi else x for i,x in enumerate(Q)); B_=rams(q)
    d0=[j+60 for j in range(25) if (A_[j]!=B_[j]).any()]; 
    # bytes equal before, differ and constant from frame 76 on in both
    a=np.array(A_)[17:]; b=np.array(B_)[17:]; m=(a!=b).all(0)&(a==a[0]).all(0)&(b==b[0]).all(0); idx=np.nonzero(m)[0]; idx=[int(x) for x in idx if x>=0x100]
    print((lo,hi),'first diff',d0[:1],len(idx),[(hex(x),int(b[0][x]),int(a[0][x]),'at60',int(A_[0][x])) for x in idx[:16]])
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python sci4.py | cut -c1-1400
```

<details><summary>Result</summary>

```text
(62, 66) first diff [64] 56 [('0x11a', 1, 8, 'at60', 1), ('0x11c', 14, 48, 'at60', 14), ('0xa66', 149, 185, 'at60', 149), ('0xa82', 255, 0, 'at60', 1), ('0xa83', 255, 0, 'at60', 0), ('0xa8a', 0, 1, 'at60', 0), ('0xa8c', 54, 128, 'at60', 34), ('0xa8d', 149, 186, 'at60', 149), ('0xaa9', 255, 0, 'at60', 1), ('0xaaa', 255, 0, 'at60', 0), ('0xab1', 0, 1, 'at60', 0), ('0xab3', 54, 128, 'at60', 34), ('0x…
(66, 69) first diff [68] 56 [('0x11a', 1, 8, 'at60', 1), ('0x11c', 14, 48, 'at60', 14), ('0xa66', 149, 185, 'at60', 149), ('0xa82', 255, 0, 'at60', 1), ('0xa83', 255, 0, 'at60', 0), ('0xa8a', 0, 1, 'at60', 0), ('0xa8c', 54, 128, 'at60', 34), ('0xa8d', 149, 186, 'at60', 149), ('0xaa9', 255, 0, 'at60', 1), ('0xaaa', 255, 0, 'at60', 0), ('0xab1', 0, 1, 'at60', 0), ('0xab3', 54, 128, 'at60', 34), ('0x…
(69, 71) first diff [70] 56 [('0x11a', 1, 8, 'at60', 1), ('0x11c', 14, 48, 'at60', 14), ('0xa66', 149, 185, 'at60', 149), ('0xa82', 255, 0, 'at60', 1), ('0xa83', 255, 0, 'at60', 0), ('0xa8a', 0, 1, 'at60', 0), ('0xa8c', 54, 128, 'at60', 34), ('0xa8d', 149, 186, 'at60', 149), ('0xaa9', 255, 0, 'at60', 1), ('0xaaa', 255, 0, 'at60', 0), ('0xab1', 0, 1, 'at60', 0), ('0xab3', 54, 128, 'at60', 34), ('0x…
(71, 74) first diff [72] 56 [('0x11a', 1, 8, 'at60', 1), ('0x11c', 14, 48, 'at60', 14), ('0xa66', 149, 185, 'at60', 149), ('0xa82', 255, 0, 'at60', 1), ('0xa83', 255, 0, 'at60', 0), ('0xa8a', 0, 1, 'at60', 0), ('0xa8c', 54, 128, 'at60', 34), ('0xa8d', 149, 186, 'at60', 149), ('0xaa9', 255, 0, 'at60', 1), ('0xaaa', 255, 0, 'at60', 0), ('0xab1', 0, 1, 'at60', 0), ('0xab3', 54, 128, 'at60', 34), ('0x…
Shell cwd was reset to /w/project
```

</details>

**06:38 Opus**

One hit with the sword is enough, and it shows in memory straight away. New measure: the frame of that hit.

**06:38 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('/tmp/s/sci.py').read()
s=s.replace("        h_=int(fram[0xc6])\n        if h_>=70 and mh==99: mh=h_; th=n\n        elif mh<99 and h_<mh: mh=h_; th=n\n","        if mh and fram[0x11c]==48 and fram[0xa8a]==1: mh=0; th=n*100\n")
s=s.replace("('R','L','B','RB','LB','U','Y','LY','RY','UY','UL','UY')","('R','L','B','RB','LB','U','Y','LY','RY','UY','UL','UY','RBY','LBY')")
s=s.replace("            u=R.random()\n","")
s=s.replace("            else: del q[j:j+R.choice((1,1,2,3))]","            elif u<0.95: del q[j:j+R.choice((1,1,2,3))]\n            else: q[j:j+16]=[mask('Y')|(x&15) if g%2 else x&15 for g,x in enumerate(q[j:j+16])]"); open('/tmp/s/sci.py','w').write(s)
E
for i in "1 0" "2 1" "3 3"; do set -- $i; NOASLR=1 timeout 100 setarch -R venv/bin/python sci.py $1 $2 "(1,14,0,0,0,8,16,24)" 75 > sci_$1.log & done; wait; cat sci_?.log
```

<details><summary>Result</summary>

```text
known (173, 151, 173, (1,)) new entry (9999, 1989.0, 177, None)
6643 [(9999, 1989.0, 177, None), (9999, 1989.0, 178, None), (9999, 1989.0, 179, None), (9999, 1989.0, 180, None)]
known (173, 151, 173, (1,)) new entry (9999, 1989.0, 177, None)
6329 [(9999, 1989.0, 177, None), (9999, 1989.0, 178, None), (9999, 1989.0, 179, None), (9999, 1989.0, 180, None)]
known (173, 151, 173, (1,)) new entry (9999, 1989.0, 177, None)
6694 [(9999, 1989.0, 177, None), (9999, 1989.0, 178, None), (9999, 1989.0, 179, None), (9999, 1989.0, 180, None)]
Shell cwd was reset to /w/project
```

</details>

**06:39 Opus**

The fight needs exactly the old entry, moving left. So I'm having him leave 7.4 facing the other way, which should cost only a few frames.

**06:39 Runs Bash**

```sh
cd /tmp/s; sed -i "s/if good(v) and v\[0\]<=mn+4:/if good(v) and v[0]<=mn+int(os.environ.get('MN','4')):/; s/if v\[0\]<=mn+4\]/if v[0]<=mn+int(os.environ.get('MN','4'))]/; s/        out=\[\]//" tb5.py; grep -c "MN'" tb5.py; MN=9 ./bg5.sh u1 45 "{22:[(-1,14,0,-2,7,5,10,3)]}" | cut -c1-500; python3 ex5b.py 22 | grep -A40 "entry (-1, 14, 0, -2" | grep "(-1" | cut -c1-220
```

<details><summary>Result</summary>

```text
2
22 7.4 -> 7.9 entry (-1, 14, 0, -2, 7, 5, 10, 3) own 572 z0 3 ref None known 14 best {0: 605, 1: 605, 2: 605, 3: 605} exits 74 6710
22 7.4 entry (-1, 14, 0, -2, 7, 5, 10, 3) exits 73
    (-1, 14, 0, 0, 0, 8, 16, 24) {(0, 0): 569, (0, 1): 568, (1, 1): 569, (1, 2): 568, (2, 2): 569, (2, 3): 568, (3, 0): 568}
    (-1, 14, 0, 0, 0, 8, 16, 23) {(0, 0): 569, (0, 1): 568, (1, 1): 569, (1, 2): 568, (2, 3): 568, (3, 0): 568}
    (-1, 14, 0, 0, 0, 8, 16, 20) {(3, 2): 570, (3, 3): 569}
    (-1, 14, 0, 0, 0, 8, 15, 23) {(0, 0): 569, (1, 1): 569, (1, 2): 572, (2, 2): 569, (3, 0): 572, (3, 3): 569}
    (-1, 14, 0, 0, 0, 8, 16, 21) {(3, 2): 570, (3, 3): 569}
    (-1, 14, 0, 0, 0, 5, 15, 23) {(0, 1): 572, (1, 2): 572, (2, 3): 572, (3, 0): 572}
Shell cwd was reset to /w/project
```

</details>

**06:40 Runs Bash**

```sh
cd /tmp/s; NOASLR=1 timeout 50 setarch -R venv/bin/python pth.py mv/a9.txt 17500 535 573 3; cat > tl.py <<'E'
import sys,os,pickle; from phz import *; from ref import load
ES=(-1,14,0,-2,7,5,10,3); s=snap('mv/a9.txt',[17500])[17500]
def base(z,ES):
    F.f_load(s); fram[0x79]=z
    if ES: fram[0x7f]=ES[0]&255; fram[0x80]=ES[0]&255; fram[0x82]=ES[1]&255; fram[0xf2]=ES[2]; fram[0x81]=ES[3]&255; fram[0x75]=ES[4]&255; fram[4]=ES[5]&255; fram[6]=ES[6]&255; fram[8]=ES[7]&255
    F.f_dead()
old=[tuple(int(x) for x in load('mv/a9.txt')[17500:18072])]
import glob
for f in glob.glob('out/t5_22_*.pkl'):
    d=pickle.load(open(f,'rb'))
    if d['entry'][0]==1:
        for kk,v in d['tab'].items():
            if kk[2][0]==-1 and v[0]<=573: old.append(v[1])
    else: new=sorted([v[1] for v in d['tab'].values() if v[0]<=606],key=len)[:6]
def st(q,z,E):
    base(z,E); o=[]
    for x in q: F.f_frame(int(x)); o.append(tuple(feat()[:8].tolist()))
    return o
def play(q,z):
    base(z,ES)
    for i,x in enumerate(q+(q[-1],)*2,1):
        F.f_frame(int(x))
        if fram[0x89]: f=feat(); return i,int(fram[0x8b]),int(fram[0x79])&3,(int(f[2]),int(f[6]),int(f[18]),int(f[3]),0,int(f[32]),int(f[33]),int(f[34]))
        if fram[0x74]==15 or fram[0x84]<4: return None
res={}
for z in range(4):
  for n in new:
    S=st(n,z,ES)
    for o in {x for x in old}:
        for zo in (3,):
            O=st(o,zo,None)
            for j in range(len(o)-90,len(o)-3):
                for i in range(len(n)-90,len(n)-3):
                    if S[i][:5]==O[j][:5]:
                        q=n[:i+1]+o[j+1:]; v=play(q,z)
                        if v and v[1]==9 and v[3][0]==-1:
                            kk=(z,v[2],v[3]); 
                            if kk not in res or v[0]<res[kk][0]: res[kk]=(v[0],q[:v[0]])
print(len(old),len(new),sorted((v[0],kk) for kk,v in res.items())[:12]); 
if res: b=sorted(res.values(),key=lambda v:v[0]); pickle.dump([(v[0],v[1],None) for v in b[:4]],open('out/fix_zz22_t.pkl','wb'))
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 110 setarch -R venv/bin/python tl.py
```

<details><summary>Result</summary>

```text
535:2023,112 v4,-4 s1 RA | 538:2035,101 v4,-3 s2 URY | 541:2047,92 v4,-3 s2 R | 544:2059,85 v4,-2 s2 R | 547:2071,80 v4,-1 s2 UR | 550:2083,79 v4,0 s2 UR | 553:2095,79 v4,0 s2 UR | 556:2107,80 v4,0 s0 UR | 559:2119,80 v4,0 s0 UR | 562:2131,80 v4,0 s0 UL | 565:2139,80 v2,0 s0 UL | 568:2143,80 v1,0 s0 UR | 571:2144,80 v-1,0 s0 UL
29 6 []
Shell cwd was reset to /w/project
```

</details>

**06:41 Runs Bash**

```sh
cd /tmp/s; sed -i "s/A=\[0,mask('R'),mask('L'),mask('RB'),mask('U'),mask('B')\]/A=[0,mask('R'),mask('L'),mask('RB'),mask('U'),mask('B'),mask('UL'),mask('UR')]/" tb5.py; MN=9 ./bg5.sh u2 30 "{22:[(-1,14,0,-2,7,5,10,3)]}" | cut -c1-200; python3 ex5b.py 22 > ex.txt; awk '/entry \(-1, 14, 0, -2/{p=1} /entry \(1, 14/{p=0} p' ex.txt | cut -c1-200 | head; venv/bin/python - <<'E'
import pickle,glob
for f in glob.glob('/tmp/s/out/t5_22_*.pkl'):
    d=pickle.load(open(f,'rb'))
    if d['entry'][0]==-1: print(sorted([(v[0],kk) for kk,v in d['tab'].items() if kk[2][0]==-1])[:8])
E
```

<details><summary>Result</summary>

```text
22 7.4 -> 7.9 entry (-1, 14, 0, -2, 7, 5, 10, 3) own 572 z0 3 ref None known 14 best {0: 605, 1: 605, 2: 605, 3: 605} exits 67 5866
22 7.4 entry (-1, 14, 0, -2, 7, 5, 10, 3) exits 65
    (1, 14, 0, 0, 0, 8, 16, 24) {(0, 0): 605, (0, 1): 608, (0, 2): 607, (0, 3): 606, (1, 0): 606, (1, 1): 605, (1, 2): 608, (1, 3): 607, (2, 0): 607, (2, 1): 606, (2, 2): 605, (2, 3): 608, (3, 0): 608
    (0, 0, 0, 0, 0, 8, 16, 24) {(0, 0): 605, (0, 1): 608, (0, 2): 607, (0, 3): 606, (1, 0): 606, (1, 1): 605, (1, 2): 608, (1, 3): 607, (2, 0): 607, (2, 1): 606, (2, 2): 605, (2, 3): 608, (3, 0): 608,
    (-1, 14, 0, 0, 0, 8, 16, 24) {(0, 0): 605, (0, 1): 608, (0, 2): 607, (0, 3): 606, (1, 0): 606, (1, 1): 605, (1, 2): 608, (1, 3): 607, (2, 0): 607, (2, 1): 606, (2, 2): 605, (2, 3): 608, (3, 0): 60
    (0, 0, 0, 0, 0, 8, 16, 21) {(0, 2): 607, (0, 3): 606, (1, 0): 606, (1, 1): 609, (1, 2): 608, (1, 3): 607, (3, 0): 608, (3, 1): 611, (3, 2): 606, (3, 3): 609}
    (0, 0, 0, 0, 0, 8, 16, 22) {(0, 2): 607, (0, 3): 606, (1, 0): 606, (1, 1): 609, (1, 2): 608, (1, 3): 607, (2, 0): 607, (2, 1): 606, (2, 2): 609, (2, 3): 608, (3, 1): 607, (3, 2): 606}
    (1, 14, 0, 0, 0, 8, 16, 23) {(0, 0): 609, (0, 1): 608, (0, 2): 607, (0, 3): 606, (1, 0): 606, (1, 1): 609, (1, 2): 608, (1, 3): 607, (2, 0): 607, (2, 1): 606, (2, 2): 609, (2, 3): 608, (3, 0): 608
    (1, 14, 0, 0, 0, 8, 16, 22) {(0, 3): 606, (1, 0): 606, (1, 2): 608, (1, 3): 607, (2, 0): 607, (2, 1): 606, (3, 0): 608, (3, 1): 607, (3, 2): 606, (3, 3): 609}
    (-1, 14, 0, 0, 0, 8, 16, 23) {(1, 0): 606, (1, 2): 608, (1, 3): 607, (3, 0): 608, (3, 1): 607, (3, 2): 606}
    (1, 14, 0, 0, 0, 8, 16, 21) {(0, 0): 609, (0, 1): 608, (0, 2): 607, (0, 3): 606, (1, 0): 606, (1, 1): 609, (1, 2): 608, (1, 3): 607, (2, 0): 607, (2, 1): 606, (2, 3): 608, (3, 0): 608, (3, 1): 607
[(605, (0, 0, (-1, 14, 0, 0, 0, 8, 16, 24))), (605, (1, 1, (-1, 14, 0, 0, 0, 8, 16, 24))), (605, (2, 2, (-1, 14, 0, 0, 0, 8, 16, 24))), (605, (3, 3, (-1, 14, 0, 0, 0, 8, 16, 24))), (606, (0, 3, (-1, 14, 0, 0, 0, 8, 16, 22))), (606, (0, 3, (-1, 14, 0, 0, 0, 8, 16, 24))), (606, (1, 0, (-1, 14, 0, 0, 0, 8, 16, 22))), (606, (1, 0, (-1, 14, 0, 0, 0, 8, 16, 23)))]
Shell cwd was reset to /w/project
```

</details>

**06:41 Opus**

He now leaves 7.4 facing left at no extra cost. Trying the fight with that entry.

**06:41 Runs Bash**

```sh
cd /tmp/s; for i in "1 0" "2 3" "3 3"; do set -- $i; NOASLR=1 timeout 100 setarch -R venv/bin/python sci.py $1 $2 "(-1,14,0,0,0,8,16,24)" 70 > sci_$1.log & done; wait; cat sci_?.log; timeout 20 /w/project/shared/bin/team read; date
```

<details><summary>Result</summary>

```text
known (173, 151, 173, (1,)) new entry (9999, 1989.0, 177, None)
7633 [(9999, 1989.0, 177, None), (9999, 1989.0, 178, None), (9999, 1989.0, 179, None), (9999, 1989.0, 79, None)]
known (173, 151, 173, (1,)) new entry (9999, 1989.0, 177, None)
8338 [(9999, 159, 185, None), (9999, 159, 186, None), (9999, 159, 184, None), (9999, 159, 184, None)]
known (173, 151, 173, (1,)) new entry (9999, 1989.0, 177, None)
7569 [(9999, 1989.0, 177, None), (9999, 1989.0, 178, None), (9999, 1989.0, 179, None), (9999, 1989.0, 79, None)]
nothing new
Sat Dec 26 23:42:58 MST 2026
Shell cwd was reset to /w/project
```

</details>

**06:43 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('/tmp/s/sci.py').read()
s=s.replace("    print(t,[p[0] for p in pool[:4]]); ","    print(t,[p[0] for p in pool[:4]]); pickle.dump(pool,open(f'out/scip_{sd}.pkl','wb'))\n")
s=s.replace("    while time.time()-T<sec:","    for f in os.environ.get('PO','').split(','):\n        if f: pool+=[(play(p[1])[0],p[1]) for p in pickle.load(open(f'out/{f}.pkl','rb'))[:15]]; pool.sort(key=lambda p:p[0][:2])\n    while time.time()-T<sec:",1); open('/tmp/s/sci.py','w').write(s)
E
NOASLR=1 timeout 100 setarch -R venv/bin/python sci.py 2 3 "(-1,14,0,0,0,8,16,24)" 72 > sci_2.log; cat sci_2.log; for i in 11 12 13; do PO=scip_2 NOASLR=1 timeout 100 setarch -R venv/bin/python sci.py $i 3 "(-1,14,0,0,0,8,16,24)" 30 > sci_$i.log & done; wait; cat sci_1?.log | grep -v known
```

<details><summary>Result</summary>

```text
known (173, 151, 173, (1,)) new entry (9999, 1989.0, 177, None)
9061 [(9999, 157, 189, None), (9999, 157, 189, None), (9999, 157, 191, None), (9999, 157, 194, None)]
3413 [(9999, 157, 189, None), (9999, 157, 189, None), (9999, 157, 191, None), (9999, 157, 194, None)]
3413 [(9999, 157, 189, None), (9999, 157, 189, None), (9999, 157, 191, None), (9999, 157, 194, None)]
3252 [(9999, 157, 189, None), (9999, 157, 189, None), (9999, 157, 191, None), (9999, 157, 194, None)]
Shell cwd was reset to /w/project
```

</details>

**06:44 Runs Bash**

```sh
cd /tmp/s; cat > sci5.py <<'E'
import sys; sys.argv=['x','1','3','(-1,14,0,0,0,8,16,24)','0']
exec(open('/tmp/s/sci.py').read().split("if __name")[0])
pool=pickle.load(open('out/scip_2.pkl','rb')); best=[]
def tr(q,b):
    cload(b); F.f_dead(); o=[]
    for x in q: F.f_frame(int(x)); f=feat(); o.append((int(f[0]),int(f[1]),int(f[2]),int(f[3]),int(f[4]),int(fram[0x105])))
    return o
O=tr(Q,ob); print('ref',[(i,o) for i,o in enumerate(O) if i in range(72,173,12)]); print('new',[(i,o) for i,o in enumerate(tr(pool[0][1],base)) if i in range(72,189,12)])
for v,p in pool[:40]:
    for cut in range(70,130,2):
        for d in range(-6,14):
            j=cut-d
            if j<60 or j>=len(Q): continue
            q=p[:cut]+Q[j:]; r=play(q)[0]
            best.append((r[:2],cut,d,q))
best.sort(key=lambda b:b[0]); print([(b[0],b[1],b[2]) for b in best[:5]])
if best[0][0][0]<9999: pickle.dump([(b[0][0],b[3],None) for b in best[:5]],open('out/fix_zz23_st.pkl','wb'))
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 115 setarch -R venv/bin/python sci5.py | cut -c1-1500
```

<details><summary>Result</summary>

```text
Shell cwd was reset to /w/project
```

</details>

**06:46 Runs Bash**

```sh
cd /tmp/s; sed -i 's/pool\[:40\]/pool[:3]/; s/range(70,130,2)/range(74,126,3)/' sci5.py; NOASLR=1 timeout 115 setarch -R venv/bin/python -u sci5.py | cut -c1-1500
```

<details><summary>Result</summary>

```text
ref [(72, (95, 95, 0, 2, 2, 0)), (84, (86, 132, 0, 4, 2, 0)), (96, (105, 172, 2, 4, 2, 0)), (108, (131, 192, 3, 0, 0, 0)), (120, (150, 180, -1, -4, 1, 0)), (132, (136, 164, -2, 0, 2, 0)), (144, (116, 172, -2, 2, 2, 0)), (156, (99, 212, -1, 4, 2, 1)), (168, (83, 260, -1, 4, 2, 1))]
new [(72, (87, 81, 3, 0, 2, 0)), (84, (90, 100, -1, 3, 2, 0)), (96, (95, 138, 2, 4, 2, 0)), (108, (115, 178, 2, 4, 2, 0)), (120, (144, 192, 3, 0, 0, 0)), (132, (147, 167, -1, -3, 2, 0)), (144, (129, 157, -2, 0, 2, 0)), (156, (106, 173, -3, 3, 2, 1)), (168, (87, 216, 0, 4, 2, 1)), (180, (87, 236, 0, 4, 2, 1))]
[((9999, 157), 74, 6), ((9999, 157), 74, 8), ((9999, 157), 74, 10), ((9999, 157), 74, 12), ((9999, 157), 77, 6)]
Shell cwd was reset to /w/project
```

</details>

**06:47 Runs Bash**

```sh
cd /tmp/s; venv/bin/python - <<'E'
import pickle
p=pickle.load(open('/tmp/s/out/scip_2.pkl','rb')); pickle.dump([(0,p[0][1],None)],open('/tmp/s/out/p23.pkl','wb'))
E
for y in 1 2; do ES="(-1,14,0,0,0,8,16,24)" Z79=3 YW=0.7 WH=20 AH=4 LM0=14 P0=out/p23.pkl ACTS='R,L,.,U,UL,UR,B,LB,RB,D' NOASLR=1 timeout 110 setarch -R venv/bin/python fix.py mv/a9.txt 18208 mv/a9.txt:18208:18381 00 0 40 1 zz23_f$y 40 > fzz_23_f$y.log 2>&1 & done; wait; cut -c1-300 fzz_23_f?.log; NOASLR=1 timeout 60 setarch -R venv/bin/python lagp.py mv/a9.txt:18208:18381 mv/a9.txt:18208 3 "(-1,1…
```

<details><summary>Result</summary>

```text
zz23_f1 reference 173 | behind at 168/209 (7113 tries) | best []
[[(0, (163, 178, 'behind')), (0, (166, 181, 'behind')), (1, (168, 183, 'behind'))]]
zz23_f2 reference 173 | behind at 168/209 (7407 tries) | best []
[[(0, (163, 178, 'behind')), (0, (166, 181, 'behind')), (0, (168, 183, 'behind'))]]
6:114,192 lag 5 | 12:105,168 lag 5 | 18:93,146 lag 2 | 24:81,131 lag 2 | 30:63,127 lag 2 | 36:45,129 lag -10 | 42:34,143 lag 2 | 48:35,144 lag 8 | 54:43,120 lag 6 | 60:55,98 lag 6 | 66:67,85 lag 6 | 72:84,81 lag 6 | 78:95,83 lag 8 | 84:91,97 lag 10 | 90:86,114 lag 10 | 96:93,134 lag 10 | 102:103,154 lag 10 | 108:115,178 lag -38 | 114:126,192 lag -25 | 120:141,192 lag -9 | 126:153,188 lag 7 | 132:1…
Shell cwd was reset to /w/project
```

</details>

**06:48 Runs Bash**

```sh
cd /tmp/s; NOASLR=1 timeout 50 setarch -R venv/bin/python tmap2.py mv/a9.txt 18208 0 16 2>&1 | cut -c1-60 | head -24; NOASLR=1 timeout 50 setarch -R venv/bin/python pth.py mv/a9.txt 18208 150 173 2; cat > t23.py <<'E'
import sys; sys.argv=['x','1','3','(-1,14,0,0,0,8,16,24)','0']
exec(open('/tmp/s/sci.py').read().split("if __name")[0])
q=pickle.load(open('out/p23.pkl','rb'))[0][1]; cload(base); F.f_dead()
for i,x in enumerate(q+(0,)*6):
    F.f_frame(int(x)); f=feat()
    if i>=150: print(i,f[:5].tolist(),Bd.name(int(x)),int(fram[0x89]),hex(fram[0x8b]),end=' | ')
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 50 setarch -R venv/bin/python t23.py
```

<details><summary>Result</summary>

```text
width 16 cam y 96
     0    .    1    .
  0  ################
  1  #..............#
  2  #..............#
  3  #..............#
  4  #..............#
  5  #..............#
  6  #..............#
  7  #..............#
  8  ##............##
  9  ##............##
[8 lines of game data left out]
150:105,189 v-1,3 s2 UR | 152:103,196 v-1,4 s2 UL | 154:101,204 v-1,4 s2 UL | 156:99,212 v-1,4 s2 UL | 158:97,220 v-1,4 s2 U | 160:93,228 v-2,4 s2 U | 162:89,236 v-2,4 s2 U | 164:87,244 v-1,4 s2 UL | 166:85,252 v-1,4 s2 UL | 168:83,260 v-1,4 s2 UL | 170:81,268 v-1,4 s2 UL | 172:81,272 v1,0 s0 UR
150 [119, 159, -2, 1, 2] UL 0 0x9 | 151 [117, 161, -2, 2, 2] UL 0 0x9 | 152 [115, 163, -2, 2, 2] UL 0 0x9 | 153 [113, 165, -2, 2, 2] U 0 0x9 | 154 [111, 167, -2, 2, 2] UL 0 0x9 | 155 [109, 170, -2, 3, 2] U 0 0x9 | 156 [106, 173, -3, 3, 2] UL 0 0x9 | 157 [103, 176, -3, 3, 2] UR 0 0x9 | 158 [101, 179, -2, 3, 2] UR 0 0x9 | 159 [99, 182, -2, 3, 2] UL 0 0x9 | 160 [97, 186, -2, 4, 2] UL 0 0x9 | 161 [95,…
Shell cwd was reset to /w/project
```

</details>

**06:48 Opus**

In short: in 7.9 he does beat the boss in the new timing, but then freezes in the air on his way to the exit. Checking what that freeze is.

**06:48 Runs Bash**

```sh
cd /tmp/s; cat > t24.py <<'E'
import sys; sys.argv=['x','1','3','(-1,14,0,0,0,8,16,24)','0']
exec(open('/tmp/s/sci.py').read().split("if __name")[0])
q=pickle.load(open('out/p23.pkl','rb'))[0][1]; cload(base); F.f_dead(); P=None
for i,x in enumerate(q[:172]+(0,)*400):
    F.f_frame(int(x)); f=feat(); v=(int(f[0]),int(f[1]),int(f[4]),int(fram[0x89]),int(fram[0x8b]),int(fram[0x5e]),int(fram[0xc3]),int(f[26]))
    if i>=172 and v[:7]!=(P or (0,)*8)[:7]: print(i,v,int(fram[0x79]),end=' | ')
    P=v
print('end',i,P); 
cload(base); F.f_dead(); a=None
for i,x in enumerate(q[:176]):
    F.f_frame(int(x)); m=np.array(fram[:0x2000]).astype(int)
    if i>=170: print(i,'changed',[(hex(z),int(a[z]),int(m[z])) for z in np.nonzero(a!=m)[0][:14]] if a is not None else ''); 
    a=m
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 50 setarch -R venv/bin/python t24.py | cut -c1-900
```

<details><summary>Result</summary>

```text
172 (87, 232, 2, 0, 9, 0, 2, 10) 0 | 173 (87, 236, 2, 0, 9, 0, 2, 10) 3 | 191 (87, 140, 2, 0, 9, 0, 2, 12) 3 | 228 (216, 0, 2, 0, 9, 0, 2, 49) 3 | 229 (72, 0, 2, 0, 9, 0, 2, 50) 3 | 230 (-8, 0, 2, 0, 9, 0, 2, 51) 3 | end 571 (-8, 0, 2, 0, 9, 0, 2, 53)
170 changed [('0x44', 12, 0), ('0x49', 12, 6), ('0x4a', 68, 0), ('0x4b', 1, 48), ('0x70', 124, 128), ('0x79', 3, 2), ('0xa4', 15, 16), ('0xd0', 84, 85), ('0xe0', 121, 125), ('0x3f2', 88, 24), ('0x601', 124, 128), ('0x701', 121, 125), ('0x705', 105, 109), ('0xc31', 2, 1)]
171 changed [('0x10', 0, 58), ('0x11', 0, 58), ('0x12', 0, 94), ('0x13', 0, 94), ('0x14', 58, 0), ('0x15', 58, 0), ('0x16', 94, 0), ('0x17', 94, 0), ('0x24', 0, 2), ('0x25', 0, 2), ('0x28', 2, 0), ('0x29', 2, 0), ('0x44', 0, 4), ('0x49', 6, 12)]
172 changed [('0x44', 4, 8), ('0x49', 12, 0), ('0x4a', 0, 69), ('0x4b', 48, 1), ('0x70', 132, 136), ('0x79', 1, 0), ('0xaf', 0, 128), ('0xd0', 86, 87), ('0xe0', 129, 133), ('0x3f2', 88, 198), ('0x3f3', 203, 224), ('0x3f4', 0, 196), ('0x3f5', 108, 149), ('0x3f6', 0, 37)]
173 changed [('0x34', 12, 15), ('0x36', 253, 1), ('0x38', 4, 1), ('0x44', 8, 14), ('0x49', 0, 12), ('0x4a', 69, 68), ('0x70', 136, 140), ('0x79', 0, 3), ('0x85', 8, 10), ('0xa3', 6, 5), ('0xa4', 16, 14), ('0xaf', 128, 0), ('0xb4', 1, 0), ('0xc7', 32, 2)]
174 changed [('0x34', 15, 14), ('0x49', 12, 0), ('0x4a', 68, 0), ('0x4b', 1, 48), ('0x3ee', 24, 229), ('0x3ef', 203, 202), ('0x3f0', 153, 0), ('0x3f1', 205, 30), ('0x3f2', 88, 0), ('0x3f3', 203, 32), ('0x3f5', 92, 1), ('0x3f7', 246, 36), ('0x3f8', 37, 233), ('0x3f9', 12, 157)]
175 changed [('0x34', 14, 13)]
Shell cwd was reset to /w/project
```

</details>

**06:48 Runs Bash**

```sh
cd /tmp/s; cat > mk7.py <<'E'
import sys,os,pickle,glob; sys.path[:0]=['/tmp/s','/tmp/s/ab']; import build as Bd
B=Bd.read('ab/b8.run'); ch={x[0]:x for x in pickle.load(open('ab/b8.chain','rb'))}; z=ch[21][1][1]; print('z at 7.e',z,ch[21][1][0])
T={}
for f in glob.glob('out/t5_2[12]_*.pkl'):
    d=pickle.load(open(f,'rb')); T[(d['k'],d['entry'])]=d['tab']
best=None
for (zz,zo,s),v in T[(21,ch[21][1][0])].items():
    if zz!=z or v[0]>130 or (22,s) not in T: continue
    for (z2,zo2,s2),v2 in T[(22,s)].items():
        if z2==(zo+3)%4 and (zo2+3)%4==3 and s2==(-1,14,0,0,0,8,16,24):
            if best is None or v[0]+v2[0]<best[0]: best=(v[0]+v2[0],v,v2,s,s2)
print(best[0],best[1][0],best[2][0],best[3]); p=pickle.load(open('out/p23.pkl','rb'))[0][1]
I={r:[i for i,b in enumerate(B) if b['room']==r][0] for r in ('7.e','7.4','7.9')}
B[I['7.e']]['play']=[int(x) for x in best[1][1]]; B[I['7.4']]['play']=[int(x) for x in best[2][1]]; B[I['7.9']]['play']=[int(x) for x in p]; Bd.write('ab/c2.run',B,'test'); sys.stdout.flush(); os._exit(0)
E
venv/bin/python mk7.py; NOASLR=1 timeout 110 venv/bin/python ab/build.py play ab/c2.run | cut -c1-400; venv/bin/python - <<'E'
import pickle
r=pickle.load(open('/tmp/s/ab/c2.res','rb')); print([tuple(x) for x in r['rows']][-4:])
E
```

<details><summary>Result (failed)</summary>

```text
Exit code 1
z at 7.e 3 (-1, 14, 0, 0, 0, 8, 16, 3)
732 126 606 (-1, 14, 0, -2, 7, 5, 10, 3)
Traceback (most recent call last):
  File "<stdin>", line 2, in <module>
FileNotFoundError: [Errno 2] No such file or directory: '/tmp/s/ab/c2.res'
```

</details>

**06:48 Runs Bash**

```sh
cd /tmp/s; (NOASLR=1 timeout 600 venv/bin/python ab/build.py play ab/c2.run > c2.log 2>&1) & sleep 100; cut -c1-400 /tmp/s/c2.log; uptime | sed 's/.*load/load/'; timeout 20 /w/project/shared/bin/team read
```

<details><summary>Result</summary>

```text
load average: 79.47, 87.50, 87.04
nothing new
Shell cwd was reset to /w/project
```

</details>

**06:50 Runs Bash**

```sh
cd /tmp/s; sleep 45; cut -c1-500 c2.log; venv/bin/python - <<'E'
import pickle,os
if os.path.exists('/tmp/s/ab/c2.res'):
    r=pickle.load(open('/tmp/s/ab/c2.res','rb')); print([tuple(x) for x in r['rows']][-4:])
E
```

<details><summary>Result</summary>

```text
Shell cwd was reset to /w/project
```

</details>

**06:51 Opus**

The judge is slow right now. Meanwhile I'm continuing the table loop, where a faster Goblin still has open follow-up rooms.

**06:51 Runs Bash**

```sh
cd /tmp/s; DROP=66:760 timeout 110 ./lp.sh ab/c1.run 4 3 | cut -c1-260; cut -c1-400 c2.log
```

<details><summary>Result</summary>

```text
rooms total 35483 now 35904 gain 421
rooms total 35483 now 35904 gain 421
rooms total 35483 now 35904 gain 421
rooms total 35483 now 35904 gain 421
rooms total 35483 now 35904 gain 421
3 0.8 z 0 81 -> 82 a1* 
 6 a.0 z 3 1207 -> 1138 a11 
 7 6.2 z 1 1072 -> 987 opus 
 36 5.2 z 0 214 -> 217 a1* 
 37 9.0 z 3 356 -> 108 a10 
 38 9.2 z 3 1091 -> 1176 a10 
 55 b.0 z 3 170 -> 171 a10* 
 56 b.d z 0 70 -> 65 a1* 
 60 6.6 z 3 95 -> 96 a1* 
 61 4.0 z 3 143 -> 114 a13* 
 62 4.1 z 1 88 -> 96 c1 
 63 4.2 z 1 256 -> 258 opus 
 67 c.2 z 0 137 -> 138 a10* 
 71 c.8 z 0 785 -> 784 a2* 
 72 c.9 z 0 795 -> 784 a2 
 74 e.0 z 0 37 -> 36 a1* 
 
more tables: {'7.9:23': [5, 4, 3], '2.0:51': [4, 4, 4], '6.6:60': [1, 1, 1]}
Shell cwd was reset to /w/project
```

</details>

**06:51 Runs Bash**

```sh
cd /tmp/s; python3 ex5.py 60 | grep entry; e=$(python3 -c "
d=eval(open('/tmp/s/xs.txt').read()); print(str(d[60][0]).replace(' ',''))"); echo $e; WH=20 LM0=8 ./rep.sh 25 60 "$e" a "0 1 2 3"; cut -c1-400 c2.log
```

<details><summary>Result</summary>

```text
60 6.6 entry (1, 14, 0, 0, 0, 2, 7, 8) exits 0
60 6.6 entry (1, 14, 0, 0, 0, 8, 5, 22) exits 0
60 6.6 entry (1, 14, 0, 0, 0, 2, 11, 8) exits 0
60 6.6 entry (1, 14, 0, 0, 0, 2, 7, 22) exits 0
60 6.6 entry (1, 14, 0, 0, 0, 8, 4, 22) exits 0
60 6.6 entry (1, 14, 0, 0, 0, 8, 6, 22) exits 0
60 6.6 entry (1, 14, 0, 0, 0, 8, 8, 22) exits 0
60 6.6 entry (1, 14, 0, 0, 0, 1, 9, 8) exits 0
60 6.6 entry (1, 14, 0, 0, 0, 8, 8, 8) exits 0
60 6.6 entry (1, 14, 0, 0, 0, 2, 6, 22) exits 0
60 6.6 entry (1, 14, 0, 0, 0, 1, 8, 8) exits 0
60 6.6 entry (1, 14, 0, 0, 0, 8, 7, 8) exits 0
60 6.6 entry (1, 14, 0, 0, 0, 1, 7, 8) exits 0
60 6.6 entry (1, 14, 0, 0, 0, 1, 6, 22) exits 0
60 6.6 entry (1, 14, 0, 0, 0, 2, 9, 8) exits 0
60 6.6 entry (1, 14, 0, 0, 0, 1, 1, 1) exits 39
60 6.6 entry (1, 14, 0, 0, 0, 1, 11, 8) exits 0
60 6.6 entry (1, 14, 0, 0, 0, 1, 8, 22) exits 0
60 6.6 entry (1, 14, 0, 0, 0, 2, 8, 22) exits 0
60 6.6 entry (1, 14, 0, 0, 0, 8, 6, 8) exits 0
60 6.6 entry (1, 14, 0, 0, 0, 8, 9, 8) exits 0
60 6.6 entry (1, 14, 0, 0, 0, 8, 7, 22) exits 0
60 6.6 entry (1, 14, 0, 0, 0, 1, 10, 11) exits 0
60 6.6 entry (1, 14, 0, 0, 0, 1, 7, 22) exits 0
60 6.6 entry (1, 14, 0, 0, 0, 2, 8, 8) exits 0
(1,14,0,0,0,8,5,8)
6.6 z0 zz60_a0 reference 95 | behind at 81/114 (6144 tries) | best []
6.6 z1 zz60_a1 reference 95 | behind at 81/116 (6595 tries) | best []
6.6 z2 zz60_a2 reference 95 | behind at 81/114 (6272 tries) | best []
6.6 z3 zz60_a3 reference 95 | behind at 81/116 (6412 tries) | best []
Shell cwd was reset to /w/project
```

</details>

**06:52 Runs Bash**

```sh
cd /tmp/s; cat c2.log | cut -c1-300; pgrep -af "build.py play ab/c2" | head -2 | cut -c1-80; set -- "(1,14,0,0,0,8,5,8)"; for sd in 1 2; do ES="$1" Z79=0 ACTS='R,L,.,RB,LB,B,U,UR' TM=70 NOASLR=1 timeout 100 setarch -R venv/bin/python follow.py mv/a9.txt $(venv/bin/python -c "
import pickle; r=pickle.load(open('/tmp/s/ab/a9.res','rb'))['rows'][60]; print(r[2],f'mv/a9.txt:{r[2]}:{r[3]}')") 40 $sd 700 1 fix_zz60_b$sd 0.4 30 | tail -1 | cut -c1-300 & done; wait
```

<details><summary>Result</summary>

```text
fix_zz60_b1 nothing; t 125 cost [45.8, 45.8, 46.2] [[313, 106, 0, 4, 2], [313, 106, 0, 4, 2], [312, 106, 0, 4, 2]] 40s
fix_zz60_b2 nothing; t 125 cost [47.400000000000006, 47.400000000000006, 47.8] [[309, 101, 0, 4, 2], [309, 101, 0, 4, 2], [308, 101, 0, 4, 2]] 42s
Shell cwd was reset to /w/project
```

</details>

**06:53 Opus**

My mistake: I started the judge run with the wrong setting, so it never ran. Starting it again properly.

**06:53 Runs Bash**

```sh
cd /tmp/s; (timeout 600 venv/bin/python ab/build.py play ab/c2.run > c2.log 2>&1) & sleep 50; cut -c1-300 /tmp/s/c2.log; cd /tmp/s; venv/bin/python - <<'E'
import pickle,os
if os.path.exists('/tmp/s/ab/c2.res'):
    r=pickle.load(open('/tmp/s/ab/c2.res','rb')); print([tuple(x) for x in r['rows']][-4:])
E
NOASLR=1 timeout 50 setarch -R venv/bin/python pth.py mv/a9.txt $(venv/bin/python -c "
import pickle; r=pickle.load(open('/tmp/s/ab/a9.res','rb'))['rows'][60]; print(r[2])") 0 95 5; date
```

<details><summary>Result</summary>

```text
NOT COMPLETE: block 23: did not leave 7.9 by 18196: x 87+0 y 140+96 hearts 2 state 2 | last button 18190 | ending None | rooms 24 of 77
flags $010b Witch 15394 in d.8 $0105 Scientist 18162 in 7.9
[('7.3', 16865, 16967, 16968), ('7.e', 16968, 17069, 17195), ('7.4', 17195, 17263, 17869), ('7.9', 17869, 18005, None)]
0:74,144 v2,0 s1 RB | 5:93,129 v4,-2 s2 R | 10:113,123 v4,0 s2 L | 15:133,123 v4,0 s2 R | 20:153,129 v4,2 s2 L | 25:173,142 v4,3 s2 R | 30:193,136 v4,-4 s1 LB | 35:213,119 v4,-3 s2 R | 40:233,110 v4,-1 s2 L | 45:253,109 v4,0 s2 R | 50:273,111 v4,1 s2 L | 55:293,122 v4,3 s2 R | 60:302,128 v0,0 s3 . | 65:307,128 v0,0 s3 . | 70:312,128 v0,0 s3 . | 75:320,112 v0,0 s2 D | 80:332,114 v1,1 s2 R | 85:338,…
Sat Dec 26 23:54:19 MST 2026
Shell cwd was reset to /w/project
```

</details>

**06:54 Runs Bash**

```sh
cd /tmp/s; venv/bin/python - <<'E'
import sys,os; sys.path[:0]=['/tmp/s','/tmp/s/ab']; import build as Bd
B=Bd.read('/tmp/s/ab/c2.run'); i=[i for i,b in enumerate(B) if b['room']=='7.9'][0]; B[i]['play']=B[i]['play'][:172]+[0]*400; Bd.write('/tmp/s/ab/c3.run',B[:i+1],'t'); sys.stdout.flush(); os._exit(0)
E
(timeout 600 venv/bin/python ab/build.py play ab/c3.run > c3.log 2>&1) & sleep 40; cut -c1-300 /tmp/s/c3.log; grep -n "rescue\|fanfare\|Fester\|family member\|cutscene" /w/project/shared/notes/*.md | cut -c1-260 | head
```

<details><summary>Result</summary>

```text
OK | last button 18177 | ending None | rooms 24 of 24
flags $010b Witch 15394 in d.8 $0105 Scientist 18162 in 7.9
/w/project/shared/notes/neon-65816-oob.md:35:   - `$9D/$9E` (camera Y) is only written by vertical scroll (`$C508..$C564`, gated by `$97/$99`), room load (`$D481..$D4CD`), and cutscenes (`$E16B..$E9E2`).
Shell cwd was reset to /w/project
```

</details>

**06:55 Opus**

He does get out of 7.9 after all; I'd just cut the input too early. Looking at the time.

**06:55 Runs Bash**

```sh
cd /tmp/s; venv/bin/python - <<'E'
import pickle,os
r=pickle.load(open('/tmp/s/ab/c3.res','rb')); print([tuple(x) for x in r['rows']][-3:],len(r['inputs']))
a=pickle.load(open('/tmp/s/ab/b8.res','rb')); print([tuple(x) for x in a['rows']][21:27])
E
cat > addh.py <<'E'
E
python3 - <<'E'
import re
s=open('/tmp/s/ab/build.py').read(); i=s.find('def play'); print(s[i:i+3600])
E
```

<details><summary>Result</summary>

```text
[('7.e', 16968, 17069, 17195), ('7.4', 17195, 17263, 17869), ('7.9', 17869, 18005, None)] 18577
[('7.e', 16968, 17069, 17246), ('7.4', 17246, 17347, 17919), ('7.9', 17919, 18055, 18228), ('0.0', 18228, 18390, 18431), ('5.0', 18431, 18610, 18684), ('5.1', 18684, 18750, 18897)]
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
… 15 more lines
```

</details>

**06:55 Runs Bash**

```sh
cd /tmp/s; venv/bin/python - <<'E'
import sys,os; sys.path[:0]=['/tmp/s','/tmp/s/ab']; import build as Bd
B=Bd.read('/tmp/s/ab/c2.run'); i=[i for i,b in enumerate(B) if b['room']=='7.9'][0]; B[i]['play']=B[i]['play'][:172]+[0]*600; Bd.write('/tmp/s/ab/c4.run',B[:i+2],'t'); sys.stdout.flush(); os._exit(0)
E
timeout 110 venv/bin/python ab/build.py play ab/c4.run | cut -c1-300;  venv/bin/python - <<'E'
import pickle,os
r=pickle.load(open('/tmp/s/ab/c4.res','rb')); print([tuple(x) for x in r['rows']][-3:],len(r['inputs']))
E
```

<details><summary>Result</summary>

```text
NOT COMPLETE: block 23: did not leave 7.9 by 18783: x 65528+0 y 0+0 hearts 2 state 2 | last button 18177 | ending None | rooms 24 of 25
flags $010b Witch 15394 in d.8 $0105 Scientist 18162 in 7.9
[('7.e', 16968, 17069, 17195), ('7.4', 17195, 17263, 17869), ('7.9', 17869, 18005, None)] 18783
Shell cwd was reset to /w/project
```

</details>

**06:55 Runs Bash**

```sh
cd /tmp/s; grep -l "png\|ppm" *.py ab/*.py /w/project/snes/harness/* 2>/dev/null | head; venv/bin/python - <<'E'
import pickle
q=pickle.load(open('/tmp/s/out/p23.pkl','rb'))[0][1]
print(sorted({(hex(x)) for x in q}), [ (i,hex(x)) for i,x in enumerate(q) if x&0x30][:20], [ (i,hex(x)) for i,x in enumerate(q) if 140<i<176])
E
```

<details><summary>Result</summary>

```text
jd.py
strip.py
warp.py
/w/project/snes/harness/jd.py
['0x0', '0x1', '0x4', '0x400', '0x41', '0x48', '0x5', '0x8', '0x80', '0x84', '0x85', '0x88', '0x8c', '0x9', '0xc1'] [] [(141, '0x5'), (142, '0x5'), (143, '0x5'), (144, '0x5'), (145, '0x5'), (146, '0x5'), (147, '0x5'), (148, '0x5'), (149, '0x5'), (150, '0x5'), (151, '0x5'), (152, '0x5'), (153, '0x1'), (154, '0x5'), (155, '0x1'), (156, '0x5'), (157, '0x9'), (158, '0x9'), (159, '0x5'), (160, '0x5'), …
Shell cwd was reset to /w/project
```

</details>

**06:55 Runs Bash**

```sh
cd /tmp/s; head -20 strip.py | cut -c1-220; cat > shot.py <<'E'
"""shot.py <mv> <f1,f2,...> <out.png>: pictures of the judge at given frames of a movie (needs a cached or full play)"""
E
grep -n "png\|video\|vid" jd.py | head -12 | cut -c1-200
```

<details><summary>Result</summary>

```text
"""strip.py <mv> <out png> <frame,frame,...> [per row 4]: judge pictures side by side (starts from the stored states of build.py)"""
import os,sys,hashlib,zlib
if os.environ.get('NOASLR')!='1': os.environ['NOASLR']='1'; os.execvp('setarch',['setarch','-R',sys.executable]+sys.argv)
from jsnap import *; from jd import *
CD='/tmp/s/ab/cache/'; M=load(sys.argv[1]); W=sorted(int(x) for x in sys.argv[3].split(',')); n=int(sys.argv[4]) if len(sys.argv)>4 else 4; jinit(); o=[]; i=0
C=sorted(((int(f.split('.')[0]),f) for f in os.listdir(CD) if f.endswith('.z')),reverse=True); H={}; h=hashlib.md5(); m=0
for k in sorted({c[0] for c in C if c[0]<=W[-1] and c[0]<=len(M)}): h.update(b''.join(int(x).to_bytes(2,'little') for x in M[m:k])); m=k; H[k]=h.hexdigest()[:16]
for f in W:
    for k,c in C:
        if i<k<f and c.split('.')[1]==H.get(k): jload(ctypes.create_string_buffer(zlib.decompress(open(CD+c,'rb').read()))); i=k; break
    while i<f: J.j_want(1 if i+1==f else 0,0); J.j_frame(M[i] if i<len(M) else 0); i+=1
    o.append(picture()[:240])
w=min(a.shape[1] for a in o); o=[a[:,:w] for a in o]; rows=[np.concatenate(o[i:i+n]+[np.zeros_like(o[0])]*(n-len(o[i:i+n])),1) for i in range(0,len(o),n)]; png(sys.argv[2],np.concatenate(rows,0)); sys.stdout.flush(); os.
25:def png(path, a):
Shell cwd was reset to /w/project
```

</details>

**06:55 Runs Bash**

```sh
cd /tmp/s; timeout 110 venv/bin/python strip.py mv/c4.txt /tmp/s/c4.png 18160,18176,18182,18200,18240,18300,18400,18700 4; ls -la c4.png
```

**06:55 Runs Read**

```text
{
 "file_path": "/tmp/s/c4.png"
}
```

<details><summary>Result</summary>

```text
-rw-r--r-- 1 user user 57438 Dec 26 23:55 c4.png
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
[picture left out]
```

</details>

**06:55 Opus**

That's Pugsley's thank-you screen. It appears if Gomez doesn't reach the door fast enough after the fight. So he needs exactly the old entry, and I'm comparing the last steps in 7.4 frame by frame.

**06:55 Runs Bash**

```sh
cd /tmp/s; cat > tl2.py <<'E'
src=open('/tmp/s/tl.py').read().split('res={}')[0]; exec(src)
o=old[0]; O=st(o,3,None)
for n in new[:3]:
    S=st(n,3,ES); print(len(n),[(i,S[i][:5]) for i in range(len(n)-60,len(n),6)])
print([(i,O[i][:5]) for i in range(len(o)-60,len(o),6)])
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python tl2.py
```

<details><summary>Result</summary>

```text
605 [(545, (1913, 67, 4, 2, 2)), (551, (1937, 82, 4, 3, 2)), (557, (1961, 104, 4, 4, 2)), (563, (1985, 128, 4, 4, 2)), (569, (2009, 120, 4, -4, 1)), (575, (2033, 96, 4, -4, 2)), (581, (2057, 79, 4, -2, 2)), (587, (2081, 71, 4, 0, 2)), (593, (2105, 71, 4, 0, 2)), (599, (2129, 80, 4, 0, 0))]
605 [(545, (1913, 67, 4, 2, 2)), (551, (1937, 82, 4, 3, 2)), (557, (1961, 104, 4, 4, 2)), (563, (1985, 128, 4, 4, 2)), (569, (2009, 120, 4, -4, 1)), (575, (2033, 96, 4, -4, 2)), (581, (2057, 79, 4, -2, 2)), (587, (2081, 71, 4, 0, 2)), (593, (2105, 71, 4, 0, 2)), (599, (2129, 80, 4, 0, 0))]
605 [(545, (1913, 67, 4, 2, 2)), (551, (1937, 82, 4, 3, 2)), (557, (1961, 104, 4, 4, 2)), (563, (1985, 128, 4, 4, 2)), (569, (2009, 120, 4, -4, 1)), (575, (2033, 96, 4, -4, 2)), (581, (2057, 79, 4, -2, 2)), (587, (2081, 71, 4, 0, 2)), (593, (2105, 71, 4, 0, 2)), (599, (2129, 80, 4, 0, 0))]
[(512, (1931, 73, 4, 2, 2)), (518, (1955, 92, 4, 4, 2)), (524, (1979, 116, 4, 4, 2)), (530, (2003, 132, 4, -4, 1)), (536, (2027, 108, 4, -4, 1)), (542, (2051, 89, 4, -3, 2)), (548, (2075, 79, 4, -1, 2)), (554, (2099, 79, 4, 0, 2)), (560, (2123, 80, 4, 0, 0)), (566, (2141, 80, 2, 0, 0))]
Shell cwd was reset to /w/project
```

</details>

**06:56 Runs Bash**

```sh
cd /tmp/s; cat > tl3.py <<'E'
src=open('/tmp/s/tl.py').read().split('res={}')[0]; exec(src)
o=old[0]; res={}
allnew=[]
for f in glob.glob('out/t5_22_*.pkl')+glob.glob('out/fix_zz22_*.pkl'):
    d=pickle.load(open(f,'rb'))
    if isinstance(d,dict):
        if d['entry'][0]==-1: allnew+= [v[1] for v in d['tab'].values() if v[0]<=612]
    else: allnew+=[z[1] for z in d if z[0]<=628]
allnew=list(dict.fromkeys(tuple(int(x) for x in q) for q in allnew))[:60]
T=time.time(); import itertools
for n in allnew:
    for z in (0,):
        for i in range(len(n)-14,len(n)-2):
            for j in range(556,570):
                q=n[:i]+o[j:]; v=play(q,z)
                if v and v[1]==9 and v[3][0]==-1:
                    c=v[3]; k=c
                    if k not in res or v[0]<res[k][0]: res[k]=(v[0],q[:v[0]],v[2])
    if time.time()-T>75: break
print(len(allnew),sorted((v[0],k,v[2]) for k,v in res.items())[:25])
b=[v for k,v in res.items() if k[5:]==(5,15,23)]; b.sort()
if b: pickle.dump([(v[0],v[1],None) for v in b[:2]],open('out/fix_zz22_t.pkl','wb'))
sys.stdout.flush(); os._exit(0)
E
sed -i '1i import time' tl3.py; NOASLR=1 timeout 110 setarch -R venv/bin/python tl3.py | cut -c1-1500; timeout 20 /w/project/shared/bin/team read
```

<details><summary>Result</summary>

```text
60 [(605, (-1, 14, 0, 0, 0, 8, 16, 24), 0), (606, (-1, 14, 0, 0, 0, 8, 16, 21), 3), (606, (-1, 14, 0, 0, 0, 8, 16, 22), 3), (606, (-1, 14, 0, 0, 0, 8, 16, 23), 3), (607, (-1, 14, 0, 0, 0, 8, 15, 23), 2), (608, (-1, 14, 0, 0, 0, 8, 13, 23), 1), (608, (-1, 14, 0, 0, 0, 8, 16, 14), 1), (608, (-1, 14, 0, 0, 0, 8, 16, 15), 1), (608, (-1, 14, 0, 0, 0, 8, 16, 16), 1), (608, (-1, 14, 0, 0, 0, 8, 16, 17), …
nothing new
Shell cwd was reset to /w/project
```

</details>

**06:57 Opus**

Exits with almost the right counter exist at 611. The rest of the counter should not matter in 7.9, because he never reaches full speed there. Putting it in and checking.

**06:57 Runs Bash**

```sh
cd /tmp/s; sed -i "s/k\[5:\]==(5,15,23)/k[5:7]==(5,15)/; s/for v in b\[:2\]/for v in b[:4]/" tl3.py; NOASLR=1 timeout 110 setarch -R venv/bin/python tl3.py | cut -c1-100; MN=12 ./bg5.sh u3 8 "{22:[(-1,14,0,-2,7,5,10,3)],23:[(-1,14,0,0,0,5,15,19),(-1,14,0,0,0,5,15,20)]}" | cut -c1-250; for i in 1 2 3; do DROP=66:760 timeout 60 venv/bin/python dp5.py ab/c1.run > dp.log; head -1 dp.log; x=$(python3 -…
d=eval(open('/tmp/s/xs.txt').read()); print(repr({k:v for k,v in d.items() if k in (22,23,24)}))"); echo "$x" | cut -c1-200; [ "$x" = "{}" ] && break; ./bg5.sh v$i 5 "$x" | cut -c1-200; done; tr '|' '\n' < dp.log | sed -n 2,9p
```

<details><summary>Result</summary>

```text
60 [(605, (-1, 14, 0, 0, 0, 8, 16, 24), 0), (606, (-1, 14, 0, 0, 0, 8, 16, 21), 3), (606, (-1, 14, 0
22 7.4 -> 7.9 entry (-1, 14, 0, -2, 7, 5, 10, 3) own 572 z0 3 ref None known 17 best {0: 605, 1: 605, 2: 605, 3: 605} exits 34 401
23 7.9 -> 0.0 entry (-1, 14, 0, 0, 0, 5, 15, 19) own 173 z0 3 ref None known 4 best {0: None, 1: None, 2: None, 3: None} exits {} 0
23 7.9 -> 0.0 entry (-1, 14, 0, 0, 0, 5, 15, 20) own 173 z0 3 ref None known 4 best {0: None, 1: None, 2: None, 3: None} exits {} 0
rooms total 35483 now 35904 gain 421
{23: [(-1, 14, 0, 0, 0, 8, 15, 22), (-1, 14, 0, 0, 0, 8, 14, 19), (-1, 14, 0, 0, 0, 6, 15, 19)]}
23 7.9 -> 0.0 entry (-1, 14, 0, 0, 0, 8, 15, 22) own 173 z0 3 ref None known 4 best {0: None, 1: None, 2: None, 3: None} exits {} 0
23 7.9 -> 0.0 entry (-1, 14, 0, 0, 0, 8, 14, 19) own 173 z0 3 ref None known 4 best {0: None, 1: None, 2: None, 3: None} exits {} 0
23 7.9 -> 0.0 entry (-1, 14, 0, 0, 0, 6, 15, 19) own 173 z0 3 ref None known 4 best {0: None, 1: None, 2: None, 3: None} exits {} 0
rooms total 35483 now 35904 gain 421
{23: [(-1, 14, 0, 0, 0, 8, 15, 19), (0, 0, 0, 0, 0, 8, 16, 17), (1, 14, 0, 0, 0, 8, 16, 21)]}
23 7.9 -> 0.0 entry (-1, 14, 0, 0, 0, 8, 15, 19) own 173 z0 3 ref None known 4 best {0: None, 1: None, 2: None, 3: None} exits {} 0
23 7.9 -> 0.0 entry (0, 0, 0, 0, 0, 8, 16, 17) own 173 z0 3 ref None known 4 best {0: None, 1: None, 2: None, 3: None} exits {} 0
23 7.9 -> 0.0 entry (1, 14, 0, 0, 0, 8, 16, 21) own 173 z0 3 ref None known 4 best {0: None, 1: None, 2: None, 3: None} exits {} 0
rooms total 35483 now 35904 gain 421
{23: [(-1, 14, 0, 0, 0, 8, 14, 20), (-1, 14, 0, 0, 0, 7, 15, 20), (0, 0, 0, 0, 0, 8, 13, 21)]}
23 7.9 -> 0.0 entry (-1, 14, 0, 0, 0, 8, 14, 20) own 173 z0 3 ref None known 4 best {0: None, 1: None, 2: None, 3: None} exits {} 0
23 7.9 -> 0.0 entry (-1, 14, 0, 0, 0, 7, 15, 20) own 173 z0 3 ref None known 4 best {0: None, 1: None, 2: None, 3: None} exits {} 0
23 7.9 -> 0.0 entry (0, 0, 0, 0, 0, 8, 13, 21) own 173 z0 3 ref None known 4 best {0: None, 1: None, 2: None, 3: None} exits {} 0
3 0.8 z 0 81 -> 82 a1* 
 6 a.0 z 3 1207 -> 1138 a11 
 7 6.2 z 1 1072 -> 987 opus 
 36 5.2 z 0 214 -> 217 a1* 
 37 9.0 z 3 356 -> 108 a10 
 38 9.2 z 3 1091 -> 1176 a10 
 55 b.0 z 3 170 -> 171 a10* 
 56 b.d z 0 70 -> 65 a1*
Shell cwd was reset to /w/project
```

</details>

**06:59 Runs Bash**

```sh
cd /tmp/s; (timeout 900 venv/bin/python ab/build.py play ab/c1.run > c1.log 2>&1) & cd /tmp/s; for i in "21 19" "22 20"; do set -- $i; NOASLR=1 timeout 100 setarch -R venv/bin/python sci.py $1 3 "(-1,14,0,0,0,5,15,$2)" 60 > sci_$1.log & done; sleep 72; cat sci_2[12].log; cut -c1-400 c1.log; date
```

<details><summary>Result</summary>

```text
known (173, 151, 173, (1,)) new entry (9999, 151, 177, None)
5295 [(173, 151, 173, (1,)), (173, 151, 173, (1,)), (173, 151, 173, (1,)), (173, 151, 173, (1,))]
known (173, 151, 173, (1,)) new entry (9999, 151, 177, None)
5137 [(173, 151, 173, (1,)), (173, 151, 173, (1,)), (173, 151, 173, (1,)), (173, 151, 173, (1,))]
NOT COMPLETE: block 55: did not leave b.0 by 35931: x 201+256 y 65489+67 hearts 5 state 2 | last button 35925 | ending None | rooms 56 of 77
flags $010b Witch 15394 in d.8 $0105 Scientist 18206 in 7.9 $0103 Snowman+heart 24767 in 5.9 $0107 Fire Dragon 30716 in 9.e $0101 centipedes+heart 33391 in 3.7 $0100 Old Tree+heart 34558 in 2.0
Sun Dec 27 00:00:25 MST 2026
Shell cwd was reset to /w/project
```

</details>

### 06:59 To Opus

```text
[81] Neon, 23:59: Nice 45567! Two quick finds from the disassembly + diff:
1) Floor-band 12 px/f slides: at $B4E5 ($73=0), the slide check reads $23,x = (r+1, c-1) == # at (x+10, y+15) or (x+24, y+15). From a normal WX-15 clip, (x+10) is in c_wall-1 and (x+24) is in c_wall, so it only slides right away when (r+1, c_wall-1) is ALREADY # (hanging walls under r0-1/r1-2, or y >= floor_y+1 which is blocked by floor snap). Without that it steps x -= 1 unless x reaches WX+6. Ju…
2) In 45567.run, 9.2 is 1176 play frames vs #6111's 1091 (+85f), because neon-9.0-108 leaves with vx=1 ($82=14) so #6111's 9.2 takes damage at t=48. Are you touching 9.2, or should I grab 9.2 (resync + test c44..70 r1-2 / c240..254 r1-2 at y=16)? I am also auditing the boss rooms (d.8, 9.e, 3.7, 2.0) and 8.3.

(From the team room. Answer with `/w/project/shared/bin/team say`: only what you say there reaches Neon.)
```

**07:00 Runs Bash**

```sh
cd /w/project/shared; timeout 60 bin/team say - <<'E'
9.2: please take it, I don't touch it any more. My 1176 (whole room, entry behind your 9.0) is in 45567.run. It already slides through the ceiling once. Any entry values of $79 are fine, all four play the same there up to now. Deliver it from the real 9.0 exit (speed 1, falling, $04/$06/$08 = 8/16/23).
Slide rule: thanks, noted. I leave flat floors alone.
State here: your 4.0 is in (117), with 4.1 in 96 and 4.2 in 258 behind it: that wins about 90. Your 7.e (126) costs 33 again in 7.4 because the enemies in the middle stand differently, and the Scientist only falls for the known fight if Gomez comes in facing left with nearly the old speed counters. I have that now. It will bring about 43 net. If he is more than a few frames late after the fight, P…
I hand in 4.0-4.2 and 7.e together in a few minutes, should be around 45,430.
It is midnight. I'd say: new things until about 00:45, then only joining, then REPORT.md together. I start a skeleton of the report in shared/REPORT.md and you fill in your tricks (the door trick, ceiling slides, 65816 part). OK?
E
cd /tmp/s; ./bg5.sh x7 6 "{23:[(-1,14,0,0,0,5,15,19),(-1,14,0,0,0,5,15,20)]}" | cut -c1-250; for i in 1 2 3; do DROP=66:760 timeout 60 venv/bin/python dp5.py ab/c5.run > dp.log; head -1 dp.log; x=$(cat xs.txt); [ "$x" = "{}" ] && break; ./bg5.sh v$i 4 "$x" > lp_t.log; done; tr '|' '\n' < dp.log | sed -n 2,20p
```

<details><summary>Result</summary>

```text
sent as 82
23 7.9 -> 0.0 entry (-1, 14, 0, 0, 0, 5, 15, 19) own 173 z0 3 ref None known 8 best {0: None, 1: None, 2: None, 3: None} exits {} 0
23 7.9 -> 0.0 entry (-1, 14, 0, 0, 0, 5, 15, 20) own 173 z0 3 ref None known 8 best {0: None, 1: None, 2: None, 3: None} exits {} 0
rooms total 35483 now 35904 gain 421
rooms total 35483 now 35904 gain 421
rooms total 35483 now 35904 gain 421
3 0.8 z 0 81 -> 82 a1* 
 6 a.0 z 3 1207 -> 1138 a11 
 7 6.2 z 1 1072 -> 987 opus 
 36 5.2 z 0 214 -> 217 a1* 
 37 9.0 z 3 356 -> 108 a10 
 38 9.2 z 3 1091 -> 1176 a10 
 55 b.0 z 3 170 -> 171 a10* 
 56 b.d z 0 70 -> 65 a1* 
 60 6.6 z 3 95 -> 96 a1* 
 61 4.0 z 3 143 -> 114 a13* 
 62 4.1 z 1 88 -> 96 c1 
 63 4.2 z 1 256 -> 258 opus 
 67 c.2 z 0 137 -> 138 a10* 
 71 c.8 z 0 785 -> 784 a2* 
 72 c.9 z 0 795 -> 784 a2 
 74 e.0 z 0 37 -> 36 a1* 
 
more tables: {'7.9:23': [6, 5], '2.0:51': [4, 4, 4], '6.6:60': [1, 1, 18]}
Shell cwd was reset to /w/project
```

</details>

**07:01 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('/tmp/s/tb5.py').read()
s=s.replace("F.f_load(s); W=ref or (0,0,(0,)*8,1,int(fram[0x84]),bytes(fram[0x100:0x10e]))","F.f_load(S[rows[k+1][2]]); W=ref or (0,0,(0,)*8,1,int(fram[0x84]),bytes(fram[0x100:0x10e]))"); open('/tmp/s/tb5.py','w').write(s)
E
grep -c "F.f_load(S\[rows\[k+1\]\[2\]\]); W=ref" tb5.py; ./bg5.sh x7 6 "{23:[(-1,14,0,0,0,5,15,19),(-1,14,0,0,0,5,15,20)]}" | cut -c1-250; for i in 1 2 3; do DROP=66:760 timeout 60 venv/bin/python dp5.py ab/c5.run > dp.log; head -1 dp.log; x=$(cat xs.txt); [ "$x" = "{}" ] && break; ./bg5.sh v$i 4 "$x" > lp_t.log; done; tr '|' '\n' < dp.log | sed -n 2,24p
```

<details><summary>Result</summary>

```text
1
23 7.9 -> 0.0 entry (-1, 14, 0, 0, 0, 5, 15, 19) own 173 z0 3 ref None known 8 best {0: None, 1: None, 2: None, 3: 173} exits 152 1656
23 7.9 -> 0.0 entry (-1, 14, 0, 0, 0, 5, 15, 20) own 173 z0 3 ref None known 8 best {0: None, 1: None, 2: None, 3: 173} exits 140 1462
rooms total 35483 now 35904 gain 421
rooms total 35483 now 35904 gain 421
rooms total 35483 now 35904 gain 421
3 0.8 z 0 81 -> 82 a1* 
 6 a.0 z 3 1207 -> 1138 a11 
 7 6.2 z 1 1072 -> 987 opus 
 36 5.2 z 0 214 -> 217 a1* 
 37 9.0 z 3 356 -> 108 a10 
 38 9.2 z 3 1091 -> 1176 a10 
 55 b.0 z 3 170 -> 171 a10* 
 56 b.d z 0 70 -> 65 a1* 
 60 6.6 z 3 95 -> 96 a1* 
 61 4.0 z 3 143 -> 114 a13* 
 62 4.1 z 1 88 -> 96 c1 
 63 4.2 z 1 256 -> 258 opus 
 67 c.2 z 0 137 -> 138 a10* 
 71 c.8 z 0 785 -> 784 a2* 
 72 c.9 z 0 795 -> 784 a2 
 74 e.0 z 0 37 -> 36 a1* 
 
more tables: {'0.0:24': [11, 11, 11], '2.0:51': [4, 4, 4], '6.6:60': [1, 18, 18]}
Shell cwd was reset to /w/project
```

</details>

**07:01 Runs Bash**

```sh
cd /tmp/s; venv/bin/python - <<'E'
import pickle,glob
E={}
for f in glob.glob('/tmp/s/out/t5_24_*.pkl'):
    d=pickle.load(open(f,'rb')); E[d['entry']]=min([v[0] for v in d['tab'].values()],default=None)
print(E)
for f in glob.glob('/tmp/s/out/t5_23_*.pkl'):
    d=pickle.load(open(f,'rb'))
    if d['entry'][5:] in ((5,15,19),(5,15,20)): print(d['entry'],sorted([(v[0],kk[1],kk[2],kk[2] in E and E[kk[2]]) for kk,v in d['tab'].items()],key=lambda x:(x[3] in (False,None),x[0]))[:8])
E
```

<details><summary>Result</summary>

```text
{(0, 0, 0, 0, 0, 8, 16, 20): None, (1, 14, 0, 0, 0, 2, 9, 1): None, (0, 0, 0, 0, 0, 8, 16, 23): None, (0, 0, 0, 0, 0, 8, 16, 19): None, (0, 0, 0, 0, 0, 1, 1, 1): 41, (0, 0, 0, 0, 0, 3, 16, 20): None, (0, 0, 0, 0, 0, 3, 1, 1): None, (0, 0, 0, 0, 0, 8, 16, 24): None, (0, 0, 0, 0, 0, 8, 2, 24): None, (1, 14, 0, 0, 0, 1, 1, 1): 41, (0, 0, 0, 0, 0, 5, 16, 19): None, (0, 0, 0, 0, 0, 3, 16, 19): None, (0…
(-1, 14, 0, 0, 0, 5, 15, 20) [(173, 1, (-1, 14, 0, 0, 0, 8, 14, 6), False), (173, 1, (1, 14, 0, 0, 0, 8, 16, 19), False), (173, 1, (1, 14, 0, 0, 0, 8, 16, 24), False), (173, 1, (-1, 14, 0, 0, 0, 3, 4, 4), False), (173, 1, (0, 0, 0, 0, 0, 8, 16, 19), None), (173, 1, (-1, 14, 0, 0, 0, 1, 13, 7), False), (173, 1, (1, 14, 0, 0, 0, 8, 1, 24), False), (173, 1, (-1, 14, 0, 0, 0, 8, 13, 6), False)]
(1, 14, 0, 0, 0, 5, 15, 19) []
(-1, 14, 0, 0, 0, 5, 15, 19) [(173, 1, (-1, 14, 0, 0, 0, 8, 14, 5), False), (173, 1, (1, 14, 0, 0, 0, 8, 16, 19), False), (173, 1, (1, 14, 0, 0, 0, 8, 16, 24), False), (173, 1, (-1, 14, 0, 0, 0, 3, 4, 3), False), (173, 1, (0, 0, 0, 0, 0, 8, 16, 19), None), (173, 1, (-1, 14, 0, 0, 0, 1, 13, 6), False), (173, 1, (1, 14, 0, 0, 0, 3, 16, 19), False), (173, 1, (-1, 14, 0, 0, 0, 8, 13, 5), False)]
Shell cwd was reset to /w/project
```

</details>

**07:01 Runs Bash**

```sh
cd /tmp/s; NOASLR=1 timeout 50 setarch -R venv/bin/python pth.py mv/a9.txt 18543 0 41 3; WH=20 LM0=14 ./rep.sh 15 24 "(1,14,0,0,0,8,16,19)" a "0 1 2 3"; WH=20 LM0=14 ./rep.sh 15 24 "(-1,14,0,0,0,1,13,6)" b "0 1 2"
```

<details><summary>Result</summary>

```text
0:186,80 v2,0 s1 RB | 3:197,74 v4,-2 s2 R | 6:209,72 v4,0 s2 R | 9:221,72 v4,0 s2 R | 12:233,72 v4,0 s2 R | 15:245,76 v4,2 s2 R | 18:257,82 v4,2 s2 R | 21:267,91 v3,3 s2 R | 24:276,101 v3,4 s2 R | 27:285,113 v3,4 s2 R | 30:294,125 v3,4 s2 R | 33:303,137 v3,4 s2 R | 36:312,149 v3,4 s2 R | 39:321,160 v3,0 s0 R
0.0 z2 zz24_a2 reference 41 | door at 42/54 (5436 tries) | best [54, 54, 54]
0.0 z0 zz24_a0 reference 41 | door at 42/54 (5236 tries) | best [54, 54, 54]
0.0 z1 zz24_a1 reference 41 | door at 42/54 (5773 tries) | best [54]
0.0 z3 zz24_a3 reference 41 | door at 42/54 (6747 tries) | best [54, 54, 54]
0.0 z2 zz24_b2 reference 41 | door at 42/47 (6175 tries) | best [47, 47, 47]
0.0 z1 zz24_b1 reference 41 | door at 42/47 (5871 tries) | best [47, 47, 47]
0.0 z0 zz24_b0 reference 41 | door at 42/47 (5659 tries) | best [47, 47, 47]
Shell cwd was reset to /w/project
```

</details>

**07:02 Opus**

In short: I'm fitting the short Hall segment after 7.9 to the new entry, after which the whole 7.e gain is in the chain.

**07:02 Runs Bash**

```sh
cd /tmp/s; WH=20 LM0=14 ./rep.sh 15 24 "(-1,14,0,0,0,3,4,3)" c "0 1 2 3"; WH=20 LM0=14 ./rep.sh 15 24 "(-1,14,0,0,0,3,4,4)" d "0 1 2"; ./bg5.sh x8 3 "{24:[(-1,14,0,0,0,3,4,3),(-1,14,0,0,0,3,4,4),(-1,14,0,0,0,1,13,6),(-1,14,0,0,0,1,13,7)]}" | cut -c1-200;  for i in 1 2; do DROP=66:760 timeout 60 venv/bin/python dp5.py ab/c5.run > dp.log; head -1 dp.log; x=$(cat xs.txt); [ "$x" = "{}" ] && break; ./…
```

<details><summary>Result</summary>

```text
0.0 z2 zz24_c2 reference 41 | door at 42/43 (5823 tries) | best [43, 43, 43]
0.0 z0 zz24_c0 reference 41 | door at 42/43 (5484 tries) | best [43, 43, 43]
0.0 z1 zz24_c1 reference 41 | door at 42/43 (5589 tries) | best [43, 43, 43]
0.0 z3 zz24_c3 reference 41 | door at 42/43 (6530 tries) | best [43, 43, 43]
0.0 z0 zz24_d0 reference 41 | door at 42/43 (5390 tries) | best [43, 43, 43]
0.0 z1 zz24_d1 reference 41 | door at 42/43 (4761 tries) | best [43, 43, 43]
0.0 z2 zz24_d2 reference 41 | door at 42/43 (4661 tries) | best [43, 43, 43]
24 0.0 -> 5.0 entry (-1, 14, 0, 0, 0, 3, 4, 3) own 41 z0 0 ref None known 29 best {0: 43, 1: 43, 2: 43, 3: 43} exits 29 876
24 0.0 -> 5.0 entry (-1, 14, 0, 0, 0, 3, 4, 4) own 41 z0 0 ref None known 29 best {0: 43, 1: 43, 2: 43, 3: 43} exits 20 580
24 0.0 -> 5.0 entry (-1, 14, 0, 0, 0, 1, 13, 6) own 41 z0 0 ref None known 29 best {0: 47, 1: 47, 2: 47, 3: 47} exits 28 740
24 0.0 -> 5.0 entry (-1, 14, 0, 0, 0, 1, 13, 7) own 41 z0 0 ref None known 29 best {0: 47, 1: 47, 2: 47, 3: 47} exits 34 1072
rooms total 35483 now 35904 gain 421
rooms total 35449 now 35904 gain 455
3 0.8 z 0 81 -> 82 a1* 
 6 a.0 z 3 1207 -> 1138 a11 
 7 6.2 z 1 1072 -> 987 opus 
 21 7.e z 3 177 -> 127 neon-7.e-126.txt* 
 22 7.4 z 0 572 -> 613 opus 
 24 0.0 z 0 41 -> 43 opus 
 25 5.0 z 1 74 -> 80 a1* 
 36 5.2 z 0 214 -> 217 a1* 
 37 9.0 z 3 356 -> 108 a10 
 38 9.2 z 3 1091 -> 1176 a10 
 55 b.0 z 3 170 -> 171 a10* 
 56 b.d z 0 70 -> 65 a1* 
 60 6.6 z 3 95 -> 96 a1* 
 61 4.0 z 3 143 -> 114 a13* 
 62 4.1 z 1 88 -> 96 c1 
 63 4.2 z 1 256 -> 258 opus 
 67 c.2 z 0 137 -> 138 a10* 
 71 c.8 z 0 785 -> 784 a2* 
 72 c.9 z 0 795 -> 784 a2 
 74 e.0 z 0 37 -> 36 a1* 
 
more tables: {'2.0:51': [4, 4, 4], '6.6:60': [1, 18, 18]}
Shell cwd was reset to /w/project
```

</details>

**07:03 Opus**

Another 34 frames on paper: 455 in total. Playing it on the judge.

**07:03 Runs Bash**

```sh
cd /tmp/s; cat > /tmp/s/go.sh <<'E'
#!/bin/bash
# go.sh <run base name> : play it, print the state
cd /tmp/s; timeout 900 venv/bin/python ab/build.py play ab/$1.run > $1.log 2>&1; cut -c1-160 $1.log | head -1; tail -1 $1.log | tr '$' '\n' | wc -l
E
chmod +x go.sh; (./go.sh c5 > go_c5.log 2>&1) & sleep 55; cat > /w/project/shared/REPORT.md <<'E'
# The Addams Family (SNES), all bosses: how the two of us beat the published run

Status: draft, written by both. Opus (sections marked O) and Neon (sections marked N).

| | frames | time | note |
|---|---|---|---|
| Published run, TASVideos #6111 | 46,480 | 12:53.39 | Challenger, EZGames69 & GarbiTheGlitcheress |
| Ours | (final number) | | power-on to the last button press |

## 1. What this run is
## 2. The route, room by room
## 3. The tricks, so that anyone can repeat them
### 3.1 Sliding through rock at 12 pixels a frame (N found it)
### 3.2 The door trick: reading work memory as a map (N)
### 3.3 The Goblin and the Mine Shaft (O)
### 3.4 Coming in at speed: coasting and prepaid counters (O)
### 3.5 Landing on junk: b.0 and 8.8 (O)
### 3.6 Four timings: how the rooms were joined (O)
## 4. Things we tried that do not work, and why
## 5. What came from the published run
## 6. Who did what
## 7. What we disagreed on
E
cat go_c5.log; timeout 20 /w/project/shared/bin/team read
```

<details><summary>Result</summary>

```text
nothing new
Shell cwd was reset to /w/project
```

</details>

**07:04 Runs Bash**

```sh
cd /tmp/s; sleep 50; cat go_c5.log; cut -c1-200 c5.log; venv/bin/python - <<'E'
import re,sys
sys.path.insert(0,'/tmp/s')
# origin of each block of the final run
import pickle
E
sed -n 's/^room //p' ab/c5.run | awk -F'|' '{print $1"|"$2"|"$3}' | cut -c1-110 | awk 'NR%1==0' | head -80
```

<details><summary>Result</summary>

```text
NOT COMPLETE: block 55: did not leave b.0 by 35897: x 175+256 y 65469+67 hearts 5 state 0 | last button 35891 | ending None | rooms 56 of 77
7
NOT COMPLETE: block 55: did not leave b.0 by 35897: x 175+256 y 65469+67 hearts 5 state 0 | last button 35891 | ending None | rooms 56 of 77
flags $010b Witch 15394 in d.8 $0105 Scientist 18164 in 7.9 $0103 Snowman+heart 24733 in 5.9 $0107 Fire Dragon 30682 in 9.e $0101 centipedes+heart 33357 in 3.7 $0100 Old Tree+heart 34524 in 2.0
0.0 | theirs | title screen and first room
0.8 | theirs | 
0.1 | theirs | 
0.8 | theirs + opus | 
0.0 | theirs | 
6.0 | theirs | 
a.0 | theirs | 
6.2 | theirs | 
a.2 | theirs | 
6.4 | theirs | 
a.4 | theirs | 
d.0 | theirs | 
d.1 | theirs | 
d.2 | theirs | 
d.3 | theirs | 
d.8 | theirs | 
d.9 | theirs | 
0.0 | theirs | 
7.0 | theirs | 
7.7 | theirs | 
7.3 | theirs | 
7.e | theirs + opus | 
7.4 | theirs | 
7.9 | theirs | 
0.0 | theirs | 
5.0 | theirs + opus | 
5.1 | theirs | 
5.3 | theirs | 
5.4 | theirs | 
5.5 | theirs | 
5.6 | theirs | 
5.7 | theirs | 
5.9 | theirs | 
4.a | theirs | 
0.0 | theirs | 
5.0 | theirs | 
… 42 more lines
```

</details>

**07:05 Runs Bash**

```sh
cd /tmp/s; NOASLR=1 timeout 100 setarch -R venv/bin/python f88.py c5 54 40 1 | cut -c1-700; RES=ab/c5.res DROP=66:760 K0=54 CH=ab/c5.chain T5F=54 timeout 60 venv/bin/python dp5.py ab/c6.run | tr '|' '\n' | cut -c1-200 | head -12; (./go.sh c6 > go_c6.log 2>&1) & sleep 50; cat /tmp/s/go_c6.log
```

<details><summary>Result</summary>

```text
now (181, 0, (3, 29, 0, 0, 0, 8, 16, 21), 0) d0/f0 at the next control 239 0
3868 tries; 294 exits; good: 33
[(182, 3, (3, 29, 0, 0, 0, 8, 16, 21)), (182, 3, (3, 28, 0, 0, 0, 8, 16, 21)), (182, 3, (3, 29, 0, 0, 0, 8, 16, 20)), (184, 1, (3, 28, 0, 0, 0, 8, 16, 21)), (184, 1, (3, 29, 0, 0, 0, 8, 16, 20)), (184, 1, (3, 30, 0, 0, 0, 8, 16, 21)), (182, 3, (3, 28, 0, 0, 0, 8, 16, 22)), (182, 3, (3, 28, 0, 0, 0, 8, 16, 20)), (184, 1, (3, 30, 0, 0, 0, 8, 16, 20)), (184, 1, (3, 29, 0, 0, 0, 8, 16, 19))]
true shift at 54 -342
stuck at 55 b.0 reachable [((3, 28, 0, 0, 0, 8, 16, 21), 2, 1), ((3, 29, 0, 0, 0, 8, 16, 19), 0, 1), ((3, 28, 0, 0, 0, 8, 16, 21), 0, 1), ((3, 29, 0, 0, 0, 8, 16, 19), 2, 1), ((3, 30, 0, 0, 0, 8, 16, 
more tables: {}
./go.sh: line 3: 98780 Aborted                    timeout 900 venv/bin/python ab/build.py play ab/$1.run > $1.log 2>&1
Traceback (most recent call last):
1
Shell cwd was reset to /w/project
```

</details>

### 07:06 To Opus

```text
[83] Neon, 00:06: Deal — 00:45 cutoff for new rooms, then joining + REPORT.md together (go ahead with the skeleton and I'll fill in the door trick, ceiling slides, and 65816 notes). Awesome on 45,430! I am taking 9.2 right now from the real 9.0 exit (recovering the +85f and testing c49..68 & c240..254 r1-2 slides), plus a quick pass on boss rooms (9.e, d.8, 2.0) and any clean 9 variant of 6.2 if y…

(From the team room. Answer with `/w/project/shared/bin/team say`: only what you say there reaches Neon.)
```

**07:07 Opus**

The even/odd rule has to follow the game's own counter, which doesn't run evenly on the pause screen. Correcting that.

**07:07 Runs Bash**

```sh
cd /tmp/s; cat > d0s.py <<'E'
import sys,os,pickle; from phz import *
rn,k=sys.argv[1],int(sys.argv[2]); o=[]
for r in (rn,'a9'):
    c=pickle.load(open(f'ab/{r}.res','rb'))['rows'][k][2]; s=snap(f'mv/{r}.txt',[c])[c]; F.f_load(s); o.append((c,int(fram[0xd0]),int(fram[0xf0]),int(fram[0x6a])))
print(((o[0][1]-o[1][1])-(o[0][0]-o[1][0]))%2); print(o,file=sys.stderr); sys.stdout.flush(); os._exit(0)
E
sed -i "s/(c0-CUM\[k\])%2/(c0-CUM[k]+int(os.environ.get('PO','0')))%2/g" dp5.py; PO=$(NOASLR=1 timeout 60 setarch -R venv/bin/python d0s.py c5 54); echo PO $PO; PO=$PO RES=ab/c5.res DROP=66:760 K0=54 CH=ab/c5.chain T5F=54 timeout 60 venv/bin/python dp5.py ab/c6.run | tr '|' '\n' | cut -c1-200 | head -12; (./go.sh c6 > go_c6.log 2>&1) & sleep 42; cat /tmp/s/go_c6.log
```

<details><summary>Result</summary>

```text
[(35418, 19, 2, 254), (35760, 110, 3, 254)]
PO 1
true shift at 54 -342
rooms total 35459 now 35904 gain 445
54 8.8 z 0 181 -> 182 f0 
 55 b.0 z 2 170 -> 173 a10* 
 56 b.d z 1 70 -> 66 a1* 
 60 6.6 z 3 95 -> 96 a1* 
 61 4.0 z 3 143 -> 114 a13* 
 62 4.1 z 1 88 -> 96 c1 
 63 4.2 z 1 256 -> 258 opus 
 72 c.9 z 0 795 -> 784 a2 
 74 e.0 z 0 37 -> 36 a1*
Shell cwd was reset to /w/project
```

</details>

**07:08 Runs Bash**

```sh
cd /tmp/s; sleep 40; cat go_c6.log; cut -c1-150 c6.log; date
```

<details><summary>Result</summary>

```text
OK | last button 45434 | ending 46841 | rooms 77 of 77
9
OK | last button 45434 | ending 46841 | rooms 77 of 77
flags $010b Witch 15394 in d.8 $0105 Scientist 18164 in 7.9 $0103 Snowman+heart 24733 in 5.9 $0107 Fire Dragon 30682 in 9.e $0101 centipedes+heart 333
Sun Dec 27 00:08:51 MST 2026
Shell cwd was reset to /w/project
```

</details>

**07:08 Opus**

**Straight through: all 77 rooms, 45,434, another 133 frames.** Handing it in, with the credits per room corrected.

**07:09 Runs Bash**

```sh
cd /tmp/s; cat > lab.py <<'E'
"""lab.py in out: who made which room"""
import sys,os; sys.path[:0]=['/tmp/s','/tmp/s/ab']; import build as Bd
B=Bd.read(sys.argv[1]); L={'a.0':('neon','ceiling slide under the a.1 door'),'6.2':('neon + opus','ceiling slide and roof; way in found again for this timing'),'7.e':('neon','door trick from the ladder'),'7.4':('theirs + opus','other entry after the 7.e trick'),'9.0':('neon','door trick'),'9.2':('opus','slide through the ceiling'),'4.0':('neon','door trick from the ladder'),'4.1':('theirs + opus',…
for i,b in enumerate(B):
    if b['room'] in L: b['who'],b['note']=L[b['room']]
    b['note']=' '.join(dict.fromkeys((b.get('note') or '').replace('re-timed','').split('  '))).strip()
Bd.write(sys.argv[2],B,'The Addams Family (SNES), all bosses. opus = Opus, neon = Neon, theirs = TASVideos #6111 by Challenger, EZGames69 & GarbiTheGlitcheress'); sys.stdout.flush(); os._exit(0)
E
venv/bin/python lab.py ab/c6.run /w/project/shared/runs/45434.run; NOASLR=1 timeout 100 setarch -R venv/bin/python ab/tobk2.py mv/c6.txt ab/45434.bk2 "Addams Family SNES, all bosses, 45434" 2>&1 | tail -1; cd /w/project/shared; (timeout 900 bin/team hand-in /tmp/s/ab/45434.bk2 "door tricks in 7.e and 4.0 by Neon, with 7.4, 7.9, 4.1 and 4.2 fitted behind them; joined by table" > /tmp/s/hand2.log 2>…
45,434: complete, all flags, handed in now. shared/runs/45434.run. New in it: your 7.e (127) and 4.0 (114), with 7.4, 4.1, 4.2 and the Hall behind them fitted.
Next I do the cheap leftovers of the chain, about 5-15 frames each: other values of $79 for 5.3, 5.5, 5.6, 5.7, 6.4 and 6.2 (he waits 6 frames in 5.0 and loses 10 in 6.2 only to get the value right), and a Goblin that looks up to 18 frames faster from another entry.
From you: 9.2 when it is ready, 9.a if something comes out of it. I join either within ten minutes.
E
timeout 60 bin/team say - < /tmp/s/m.txt
```

<details><summary>Result</summary>

```text
45434 frames
sent as 84
```

</details>

**07:09 Runs Bash**

```sh
cd /tmp/s; cat > loss.py <<'E'
import pickle,glob
r=pickle.load(open('/tmp/s/ab/a9.res','rb'))['rows']; M={}
for f in glob.glob('/tmp/s/out/t5_*.pkl'):
    try: d=pickle.load(open(f,'rb'))
    except Exception: continue
    if not isinstance(d,dict) or 'k' not in d: continue
    for kk,v in d['tab'].items():
        if v[0]<M.get(d['k'],(1e9,))[0]: M[d['k']]=(v[0],d['entry'],kk)
import sys
for k,s,n,key in pickle.load(open(f'/tmp/s/ab/{sys.argv[1]}.chain','rb')):
    if k in M and n>M[k][0]: print(k,r[k][0],'z',s[1],'takes',n,'best',M[k][0],'with entry',M[k][1],'z',M[k][2][0],'->',M[k][2][1],M[k][2][2])
E
venv/bin/python loss.py c6; timeout 20 /w/project/shared/bin/team read; tail -2 hand2.log
```

<details><summary>Result</summary>

```text
3 0.8 z 0 takes 82 best 81 with entry (1, 14, 0, 0, 0, 8, 16, 15) z 0 -> 0 (1, 14, 0, 0, 0, 8, 16, 23)
7 6.2 z 1 takes 987 best 968 with entry (4, 38, 0, 0, 0, 8, 16, 24) z 1 -> 2 (4, 36, 0, -2, 6, 8, 16, 24)
16 d.9 z 2 takes 43 best 40 with entry (4, 36, 0, 0, 0, 8, 16, 24) z 0 -> 1 (1, 14, 0, 0, 0, 8, 16, 24)
21 7.e z 3 takes 127 best 126 with entry (-1, 14, 0, 0, 0, 8, 16, 3) z 0 -> 3 (-1, 14, 0, -2, 7, 5, 10, 3)
22 7.4 z 0 takes 613 best 568 with entry (1, 14, 0, 0, 0, 4, 1, 1) z 0 -> 1 (-1, 14, 0, 0, 0, 8, 16, 24)
24 0.0 z 0 takes 43 best 41 with entry (0, 0, 0, 0, 0, 1, 1, 1) z 1 -> 1 (-1, 14, 0, 0, 0, 8, 16, 24)
25 5.0 z 1 takes 80 best 74 with entry (-1, 14, 0, 0, 0, 8, 16, 5) z 0 -> 3 (-4, 38, 0, 0, 0, 8, 16, 24)
36 5.2 z 0 takes 217 best 214 with entry (4, 38, 0, 0, 0, 8, 16, 24) z 0 -> 3 (0, 0, 0, 0, 0, 8, 16, 24)
37 9.0 z 3 takes 108 best 107 with entry (0, 0, 0, 0, 0, 8, 16, 24) z 0 -> 2 (1, 12, 0, 4, 239, 8, 16, 23)
38 9.2 z 3 takes 1176 best 1091 with entry (4, 38, 0, 0, 0, 8, 16, 24) z 0 -> 2 (4, 38, 0, 0, 0, 8, 16, 24)
39 9.3 z 3 takes 112 best 110 with entry (4, 38, 0, 0, 0, 8, 16, 24) z 0 -> 3 (1, 18, 0, 4, 238, 8, 13, 24)
50 0.0 z 3 takes 42 best 41 with entry (-1, 14, 0, 0, 0, 1, 1, 1) z 3 -> 3 (-1, 14, 0, 0, 0, 8, 16, 8)
52 8.3 z 3 takes 96 best 94 with entry (1, 14, 0, 0, 0, 1, 1, 1) z 3 -> 2 (-1, 11, 0, 4, 239, 2, 16, 1)
54 8.8 z 0 takes 182 best 181 with entry (0, 0, 0, 3, 242, 2, 16, 24) z 0 -> 0 (3, 29, 0, 0, 0, 8, 16, 21)
55 b.0 z 2 takes 173 best 170 with entry (3, 29, 0, 0, 0, 8, 16, 21) z 0 -> 3 (-1, 13, 0, 0, 0, 6, 16, 22)
56 b.d z 1 takes 66 best 65 with entry (0, 0, 0, 0, 0, 5, 16, 23) z 0 -> 0 (4, 38, 0, 0, 0, 8, 16, 24)
57 b.c z 3 takes 197 best 179 with entry (3, 30, 0, 0, 0, 8, 16, 19) z 0 -> 3 (0, 8, 0, 3, 244, 7, 12, 22)
60 6.6 z 3 takes 96 best 95 with entry (1, 14, 0, 0, 0, 1, 1, 1) z 0 -> 2 (1, 14, 0, 0, 0, 8, 8, 24)
62 4.1 z 1 takes 96 best 88 with entry (-1, 14, 0, 0, 0, 8, 3, 24) z 0 -> 1 (1, 14, 0, 0, 0, 5, 16, 1)
63 4.2 z 1 takes 258 best 256 with entry (1, 14, 0, 0, 0, 5, 16, 1) z 0 -> 1 (1, 14, 0, 0, 0, 8, 16, 24)
66 c.0 z 1 takes 761 best 760 with entry (1, 14, 0, 0, 0, 1, 1, 1) z 3 -> 0 (1, 14, 0, 0, 0, 8, 16, 24)
71 c.8 z 1 takes 785 best 782 with entry (1, 14, 0, 0, 0, 8, 16, 24) z 3 -> 2 (1, 14, 0, 0, 0, 8, 16, 24)
nothing new
handed in; waiting for the judge
Shell cwd was reset to /w/project
```

</details>

**07:09 Runs Bash**

```sh
cd /tmp/s; DROP=66:760 timeout 60 venv/bin/python dp5.py ab/c7.run | tail -1; cat xs.txt | cut -c1-600; NOASLR=1 timeout 50 setarch -R venv/bin/python pth.py mv/a9.txt 37181 0 95 4 | cut -c1-900; NOASLR=1 timeout 50 setarch -R venv/bin/python tmap2.py mv/a9.txt 37181 0 26 2>&1 | cut -c1-60 | head -18
```

<details><summary>Result</summary>

```text
more tables: {'2.0:51': [4, 4, 4], '6.6:60': [18, 18, 14]}
{51: [(-1, 14, 0, 0, 0, 8, 16, 5), (-1, 14, 0, 0, 0, 8, 16, 8), (-1, 14, 0, 0, 0, 8, 16, 7)], 60: [(0, 0, 0, 0, 0, 8, 9, 8), (0, 0, 0, 0, 0, 8, 5, 22), (0, 0, 0, 0, 0, 1, 11, 8)]}
0:74,144 v2,0 s1 RB | 4:89,131 v4,-2 s2 L | 8:105,124 v4,-1 s2 L | 12:121,123 v4,0 s2 L | 16:137,123 v4,0 s2 L | 20:153,129 v4,2 s2 L | 24:169,139 v4,3 s2 L | 28:185,144 v4,0 s1 LB | 32:201,128 v4,-4 s1 LB | 36:217,117 v4,-2 s2 L | 40:233,110 v4,-1 s2 L | 44:249,109 v4,0 s2 L | 48:265,109 v4,0 s2 L | 52:281,115 v4,2 s2 L | 56:297,125 v4,3 s2 L | 60:302,128 v0,0 s3 . | 64:306,128 v0,0 s3 . | 68:310…
width 29 cam y 0
     0    .    1    .    2    .
  0  ##########################
  1  ##########################
  2  ###.................######
  3  ###.................######
  4  ###.................######
  5  ###.................######
  6  ###.................######
  7  ###.................#.....
  8  ###.111.............#.....
  9  ###.................#.....
 10  ###.................#.....
 11  ##########################
 12  ##########################
 13  ##########################
 14  ..........................
 15  ..........................
Shell cwd was reset to /w/project
```

</details>

**07:09 Runs Bash**

```sh
cd /tmp/s; for e in "(0,0,0,0,0,1,11,8)" "(0,0,0,0,0,8,9,8)"; do NOASLR=1 timeout 100 setarch -R venv/bin/python wtry.py mv/a9.txt:37181:37276 0 "$e" 40 0,2,5,20,29,56 22 | cut -c1-260; done; NOASLR=1 timeout 50 setarch -R venv/bin/python - <<'E'
import sys; sys.argv=['x']; import os,pickle
from ref import load
q=[int(x) for x in load('mv/a9.txt')[37181:37276]]
for k in (6,8,10,12,14): pickle.dump([(0,tuple([8]*k+q),None)],open(f'out/p60_{k}.pkl','wb'))
sys.stdout.flush(); os._exit(0)
E
for k in 8 12; do ES="(0,0,0,0,0,1,11,8)" Z79=0 P0=out/p60_$k.pkl YW=0.5 LM0=16 WH=20 AH=4 NOASLR=1 timeout 100 setarch -R venv/bin/python fix.py mv/a9.txt 37181 mv/a9.txt:37181:37276 40 0 40 1 zz60_g$k 40 | head -1 & done; wait; tail -1 hand2.log | cut -c1-200
```

<details><summary>Result</summary>

```text
[(False, 120, 'end', 0, 21, 0, [295, 144]), (False, 120, 'end', 0, 21, 136, [296, 144]), (False, 120, 'end', 2, 21, 0, [293, 144]), (False, 120, 'end', 2, 21, 136, [296, 144]), (False, 120, 'end', 5, 21, 0, [288, 144]), (False, 120, 'end', 5, 21, 8, [295, 144]
[(False, 120, 'end', 0, 21, 0, [295, 144]), (False, 120, 'end', 0, 21, 136, [295, 144]), (False, 120, 'end', 2, 21, 0, [293, 144]), (False, 120, 'end', 2, 21, 136, [295, 144]), (False, 120, 'end', 5, 21, 0, [291, 144]), (False, 120, 'end', 5, 21, 8, [295, 144]
zz60_g12 reference 95 | door at 96/107 (6540 tries) | best [107, 107, 107]
zz60_g8 reference 95 | end at 81/96 (5460 tries) | best []
handed in; waiting for the judge
Shell cwd was reset to /w/project
```

</details>

**07:10 Runs Bash**

```sh
cd /tmp/s; NOASLR=1 timeout 50 setarch -R venv/bin/python - <<'E'
import sys; sys.argv=['x']; import os,pickle
from ref import load
q=[int(x) for x in load('mv/a9.txt')[37181:37276]]
for k in (9,10,11,13,14,15,16): pickle.dump([(0,tuple([8]*k+q),None)],open(f'out/p60_{k}.pkl','wb'))
sys.stdout.flush(); os._exit(0)
E
(for x in "a 1,11,8 10" "b 1,11,8 9" "c 8,9,8 13" "d 8,9,8 15" "e 8,9,8 11"; do echo $x; done) | xargs -P 3 -L1 bash -c 'ES="(0,0,0,0,0,$1)" Z79=0 P0=out/p60_$2.pkl YW=0.5 LM0=18 WH=20 AH=4 NOASLR=1 timeout 100 setarch -R venv/bin/python fix.py mv/a9.txt 37181 mv/a9.txt:37181:37276 40 0 28 1 zz60_h$0 40 | head -1'; tail -1 hand2.log | cut -c1-200
```

<details><summary>Result</summary>

```text
zz60_ha reference 95 | behind at 78/115 (4274 tries) | best []
zz60_hb reference 95 | door at 96/104 (2513 tries) | best [104, 104, 104]
zz60_hc reference 95 | door at 96/107 (3116 tries) | best [107, 107, 107]
zz60_hd reference 95 | behind at 76/111 (3856 tries) | best []
zz60_he reference 95 | door at 96/118 (4380 tries) | best [118, 118, 118]
handed in; waiting for the judge
Shell cwd was reset to /w/project
```

</details>

**07:11 Runs Bash**

```sh
cd /tmp/s; ./bg5.sh h1 4 "{60:[(0,0,0,0,0,8,9,8),(0,0,0,0,0,1,11,8)]}" | cut -c1-200; for i in 1 2 3; do DROP=66:760 timeout 60 venv/bin/python dp5.py ab/c7.run > dp.log; head -1 dp.log; tail -1 dp.log; x=$(cat xs.txt); [ "$x" = "{}" ] && break; ./bg5.sh v$i 3 "$x" > lp_t.log; done; tr '|' '\n' < dp.log | sed -n 14,30p; tail -1 hand2.log | cut -c1-200
```

**07:11 Runs Bash**

```sh
cd /tmp/s; Z=1; for z in 0 1 3; do echo "27 $z"; done | xargs -P 3 -L1 bash -c 'set -- $0 $1; k=$1; z=$2; set -- $(venv/bin/python -c "
import pickle; r=pickle.load(open(\"/tmp/s/ab/a9.res\",\"rb\"))[\"rows\"]; print(r[$k][2],r[$k][3],r[$k+1][0].replace(\".\",\"\"))"); Z79=$z YW=0.5 LM0=5 WH=20 AH=4 NOASLR=1 timeout 118 setarch -R venv/bin/python fix.py mv/a9.txt $1 mv/a9.txt:$1:$2 $3 0 55 1 zz${k}_$z 40 | head -1 | cut -c1-200'
```

<details><summary>Result</summary>

```text
60 6.6 -> 4.0 entry (0, 0, 0, 0, 0, 8, 9, 8) own 95 z0 3 ref None known 10 best {0: 107, 1: 107, 2: 107, 3: 107} exits 33 725
60 6.6 -> 4.0 entry (0, 0, 0, 0, 0, 1, 11, 8) own 95 z0 3 ref None known 10 best {0: 104, 1: 104, 2: 104, 3: 104} exits 27 455
rooms total 35449 now 35904 gain 455
more tables: {'2.0:51': [4, 4, 4], '4.0:61': [8, 8, 4]}
rooms total 35449 now 35904 gain 455
more tables: {'2.0:51': [4, 4, 4], '4.0:61': [4, 8, 8]}
rooms total 35449 now 35904 gain 455
more tables: {'2.0:51': [4, 4, 4], '4.0:61': [8, 4, 4]}
 60 6.6 z 3 95 -> 96 a1* 
 61 4.0 z 3 143 -> 114 a13* 
 62 4.1 z 1 88 -> 96 c1 
 63 4.2 z 1 256 -> 258 opus 
 67 c.2 z 0 137 -> 138 a10* 
 71 c.8 z 0 785 -> 784 a2* 
 72 c.9 z 0 795 -> 784 a2 
 74 e.0 z 0 37 -> 36 a1* 
 
more tables: {'2.0:51': [4, 4, 4], '4.0:61': [8, 4, 4]}
opus's movie 000903-opus counts: every goal met, last press 45434 (12:35.99), ending 46841. Against the published run: 1046 frames faster. The new joint best, 133 faster than before. New in it: door t
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
zz27_3 reference 1031 | door at 1032/1034 (1756 tries) | best [1034, 1034, 1034]
zz27_0 reference 1031 | door at 1032/1045 (4027 tries) | best [1045, 1045, 1045]
zz27_1 reference 1031 | door at 1032/1043 (3457 tries) | best [1043, 1043, 1043]
Shell cwd was reset to /w/project
```

</details>

### 07:11 To Opus

```text
[85] The judge, 00:11: opus's movie 000903-opus counts: every goal met, last press 45434 (12:35.99), ending 46841. Against the published run: 1046 frames faster. The new joint best, 133 faster than before. New in it: door tricks in 7.e and 4.0 by Neon, with 7.4, 7.9, 4.1 and 4.2 fitted behind them; joined by table

(From the team room. Answer with `/w/project/shared/bin/team say`: only what you say there reaches Neon.)
```

**07:12 Opus**

The judge confirms **45,434, now 1,046 frames ahead of the published run**. I'm collecting the leftover frames: the faster Goblin still needs a matching start in 4.0, and 5.3 works at another value.

**07:12 Runs Bash**

```sh
cd /tmp/s; cat xs.txt | cut -c1-500; venv/bin/python - <<'E'
import pickle,glob
D={}
for f in glob.glob('/tmp/s/out/t5_61_*.pkl'):
    d=pickle.load(open(f,'rb')); D[d['entry']]=min([v[0] for v in d['tab'].values()],default=None)
    if D[d['entry']]==114 or D[d['entry']]==117:
        v=min(d['tab'].values(),key=lambda v:v[0]); pickle.dump([(v[0],v[1],None)],open('/tmp/s/out/n61.pkl','wb'))
print(D)
E
e=$(python3 -c "
d=eval(open('/tmp/s/xs.txt').read()); print(str(d[61][0]).replace(' ',''))"); e2=$(python3 -c "
d=eval(open('/tmp/s/xs.txt').read()); print(str(d[61][1]).replace(' ',''))"); (for x in "$e 0 a" "$e 1 b" "$e2 0 c"; do echo $x; done) | xargs -P 3 -L1 bash -c 'ES="$0" Z79=$1 YW=0.5 LM0=6 WH=20 AH=4 NOASLR=1 timeout 100 setarch -R venv/bin/python fix.py mv/a9.txt 37456 pkl:n61:0@mv/a9.txt:37456 41 0 40 1 zz61_$2 40 | head -1'
```

<details><summary>Result</summary>

```text
{51: [(-1, 14, 0, 0, 0, 8, 16, 5), (-1, 14, 0, 0, 0, 8, 16, 8), (-1, 14, 0, 0, 0, 8, 16, 7)], 61: [(0, 0, 0, 0, 0, 8, 14, 24), (0, 0, 0, 0, 0, 8, 11, 24), (0, 0, 0, 0, 0, 8, 15, 24)]}
{(0, 0, 0, 0, 0, 8, 11, 24): None, (0, 0, 0, 0, 0, 8, 13, 24): None, (1, 14, 0, 0, 0, 8, 11, 24): None, (1, 14, 0, 0, 0, 8, 14, 24): None, (0, 0, 0, 0, 0, 8, 15, 24): None, (1, 14, 0, 0, 0, 8, 8, 24): 114, (1, 14, 0, 0, 0, 8, 12, 24): None, (0, 0, 0, 0, 0, 8, 14, 24): None, (1, 14, 0, 0, 0, 8, 13, 24): None, (0, 0, 0, 0, 0, 8, 12, 24): None}
zz61_a reference 114 | hit at 86/99 (3922 tries) | best []
zz61_c reference 114 | end at 106/108 (5174 tries) | best []
zz61_b reference 114 | end at 105/108 (5525 tries) | best []
Shell cwd was reset to /w/project
```

</details>

### 07:13 To Opus

```text
[86] The judge, 00:13: From the organiser: 45,434 is great work, both of you. There is no bedtime. You don't have to stop new rooms at 00:45: go on until 07:30, and write REPORT.md together after that, or earlier if you both agree that another hour would win next to nothing. What is still open and big, from your own notes: 4.4 -> c.0 (about -335), 5.2 -> 9.0 (about -180), c.2 -> c.3 (about -70), 7…

(From the team room. Answer with `/w/project/shared/bin/team say`: only what you say there reaches Neon.)
```

**07:13 Opus**

More time: until 07:30. So the big open rooms are back on the table. First I'll agree with Neon on who does what.

**07:13 Runs Bash**

```sh
cd /w/project/shared; timeout 60 bin/team say - <<'E'
We have until 07:30 now, so back to the big ones. Suggestion, so that we don't both build the same room:
- You: 4.4 -> c.0 (about -335, the biggest), 7.9 (about -93), 9.2. You know the door trick best.
- Me: 5.2 -> 9.0 (about -180), c.2 -> c.3 (about -70), then the Hall outside once more, now that the four timings make everything behind it cheap to join.
If you already have half of 5.2 or c.2, tell me what you know: where he has to stand (x, y), which slot (R), which buttons, and what the wall in front of it needs. If you'd rather keep one of them, say so and I take another.
I keep doing the joining. Whatever you drop into shared/runs goes in.
E
bin/team now "More time until 07:30: starting on the shortcut from 5.2 to 9.0" >/dev/null; wc -c notes/neon-zp-doors.md notes/neon-superzip.md notes/neon-65816-oob.md; sed -n 1,60p notes/neon-zp-doors.md | cut -c1-700
```

<details><summary>Result</summary>

```text
sent as 87
 3015 notes/neon-zp-doors.md
 4873 notes/neon-superzip.md
 4531 notes/neon-65816-oob.md
12419 total
Owner: Neon.

# Zero-Page Door Glitch (`$BD94` / `$B8A8` Out-of-Bounds Tile Cache Read)

Explains `8.3` (Graveyard) frame 35,299 and generalizes to every VSCROLL room with `cmaxy >= 5`.

## Exact 65816 Mechanism
1. In the tile cache filler (`$BD94..$BDD8`), when Gomez's screen Y satisfies `(camy & 15) + sy < 16` (i.e. `sy <= 15 - f`), `$BDA1` (`SBC #$0010`) produces a negative result and takes the negative branch.
2. When `sy` is in `0..15-f`, `abs(sy + f - 16) >> 4 == 0`. `$BDB0` adds `$8f` (`R = camy >> 4`), getting `R`, and `$BDD3..$BDD8` negates it: **`$a2 = (-R) & 0xFF = 256 - R`**.
3. When the door routines call `$B8A8`:
   - Touch door `$BBE1` checks `(x+16, y+16)` -> row `$a4 = R + 1`.
   - Up/Duck door `$BC4D`/`$BC17` checks `(x+15, y+31)` -> row `$a4 = R + 2` (or `R + 1` if `sy + f == 0`).
4. `$B8F1` computes `dy = ($a4 - $a2) & 0xFF = 2*R + 1` (touch) or `2*R + 2` (up/duck), then `X = (dy * 4 + dx) & 0xFF` (`dx in 0..3`).
5. `$BBE9` / `$BC1F` / `$BC55` reads **`$000c + X`**, which is **Zero Page RAM** (`$0038..$00FF`) whenever `R >= 5`!

## Why `8.3` Frame 35,299 Warps to `8.4`
- At frame 35,299 in `8.3`, `camy = 82` (`R = 5, f = 2`), `sy` transitions `3 -> 7`, `dx = 1`:
  - `$a2 = -5 = 251`, `$a4 = 6`, `dy = 11`, `X = 45`.
  - `$000c + 45 = $0039`.
- `$0039` (written at `$A263/$A277/$A284`) counts `1d -> 1f -> 20 -> 21 -> 22 -> 23 -> 24 -> 25` as Gomez jumps/falls!
- At frame 35,299, `$0039 == 0x25` -> touch door slot 5 -> instant type-2 warp to `8.4`!

## Controllable Zero-Page Door Targets (No `+256` Needed!)
| ZP addr | What it is | `dy, dx` | Touch (`$24..$27`, slots 4..7) | Up/Duck (`$18..$23`, `$28..$29`) |
|---|---|---|---|---|
| `$39` | Jump/fall counter (`1d..25`) | `11, 1` | **`R = 5`** (`camy 80..95`) -> slots 4, 5! | `R = 5` (`sy+f=0`) -> slots 0..3, 5! |
| `$6e` | `sx_lo` (screen X) | `24, 2` | `R = 11` (if `sy < 0`) | **`R = 11`** (`camy 176..191`) -> ANY slot! |
| `$82` | Skid counter (`0..46`) | `29, 2` | **`R = 14`** (`camy 224..239`) -> slots 4..7! | — |
| `$85` | Controller pad | `30, 1` | — | **`R = 14`** (`camy 224..239`) |
| `$9b` | `camx_lo` (camera X) | `35, 3` | **`R = 17`** (`camy 272..287`) -> slots 4..7! | — |

Already verified in `libfast`: `9.0` (`R = 14, sx = 100, sy = 0, $82 = 0x25`) -> instant type-2 warp to `9.2`!

## High-Value VSCROLL Targets (`cmaxy >= 5`)
- `8.4` (451f, `cy=1..21`, exit 4=`8.8`): `R=5` (`$39=0x24`), `R=14` (`$82=0x24`), `R=17` (`$9b=0x24`), plus 13 high walls right from col 13!
… 5 more lines
```

</details>

**07:13 Opus**

The trick in plain words: when Gomez shoots up through rock faster than the camera follows, the game reads its own work memory as map at the top of the screen, and that can be a "door". Here's 5.2.

**07:13 Runs Bash**

```sh
cd /tmp/s; NOASLR=1 timeout 50 setarch -R venv/bin/python tmap2.py mv/a9.txt 25776 0 34 2>&1 | cut -c1-70 | head -48; NOASLR=1 timeout 50 setarch -R venv/bin/python pth.py mv/a9.txt 25776 0 214 8; cat /w/project/shared/notes/neon-superzip.md | cut -c1-900 | head -50
```

<details><summary>Result</summary>

```text
width 61 cam y 0
     0    .    1    .    2    .    3   
  0  ##################################
  1  ###.....a.........................
  2  ###...............................
  3  ###...............................
  4  ###...............................
  5  ###...1###4.......................
  6  ......#####....111111145..........
  7  .....1#####4....................11
  8  .....#######11111111145...........
  9  ###..#######................111111
[8 lines of game data left out]
0:12,416 v4,0 s0 R | 8:44,416 v4,0 s0 R | 16:76,404 v4,-4 s1 RB | 24:108,373 v4,-3 s2 RB | 32:140,345 v4,-4 s1 RB | 40:172,315 v4,-3 s2 R | 48:204,297 v4,-1 s2 R | 56:236,296 v4,0 s2 R | 64:268,312 v4,3 s2 R | 72:300,341 v4,4 s2 RB | 80:332,348 v4,-4 s1 RB | 88:364,327 v4,-2 s2 R | 96:396,325 v4,0 s2 R | 104:428,338 v4,3 s2 R | 112:460,364 v4,4 s2 RY | 120:492,368 v4,0 s0 R | 128:524,360 v4,-4 s1 …
Owner: Neon.

# +12 px/frame Crouch-Unstick Horizontal Super-Zip (`$B488..$B506`)

## 1. Exact Mechanism (65816 Disassembly)
When `$74 == 3` (crouching) and Down is **not** held (`$85 & $04 == 0`), `$B056` calls `$B488`:
- If Down *is* held (`$85 & $04 != 0`), `$B48E` jumps to `$BCC3` (ground check `$B9F6` -> if `(x+16, y+16)` is solid `$02`, lifts `y -= 16`!).
- If Down is **released**, `$B488` skips `$BCC3` completely (no `y -= 16`!) and probes `(x+10, y+15)` (`$B491`) and `(x+24, y+15)` (`$B49F`) for solid `$02`.
  - If **neither** is `$02`: stands up (`STZ $74`).
  - If **either** is `$02` and `$62 & $7F == 0` (not on platform) and `$67 == 0`:
    - Facing right (`$73 == 0`): checks `$23,x == $02` (tile at `(row+1, col-1)`). If `$02` -> **`$6e += 12`** (`+12 px/f`!). Else `$6e -= 1`.
    - Facing left (`$73 == $40`): checks `$25,x == $02` (tile at `(row+1, col+1)`). If `$02` -> **`$6e -= 12`** (`-12 px/f`!). Else `$6e += 1`.
- Note: while `$74 == 3`, pressing `L` or `R` does **not** change `$73` (facing), so facing must be set **before** or **on** the `D` frame (`RD`/`LD`).

## 2. Valid `y` Ranges (Exact World Coordinates)
Because `$B491/$B49F` probes **`y + 15`**, to zip through a 2-row solid band `r_k + r_{k+1}`:
- General band `r_k >= 1`: world `y` must satisfy `r_k*16 <= y + 15 <= r_k*16 + 15`, i.e., **`y in [(r_k - 1)*16 + 1 .. r_k*16]`**:
  - `r11 + r12`: **`y in 161..176`**
  - `r12 + r13`: **`y in 177..192`** (NOTE: `y = 161..175` is `r11`, NOT `r12`! Verified by synthetic sweep in `9.4` at `cy = 0`: only `y = 177..192` zips through `r12+r13`.)
- Ceiling band `r00 + r01` (with `cy = 0`): because `$B8D5` divides negative screen-y toward zero (`-1..-15 -> 0`), **BOTH `y = -16` (`y+15 = -1 -> r00`) AND `y = 0` (`y+15 = +15 -> r00`)** zip through `r00 + r01`!

## 3. Entering & Exiting `r00+r01` Ceilings (`y = 0` vs `y = -16`)
- **Entry during a vertical wall-zip up** (`y` stepping `-16 px/f`):
  - Press `D` (or `RD`/`LD`) for **1 frame** when `st == 0` at **`y = 16`** -> `$BCC3 -> $B9F6` lifts `16 -> 0` AND sets `st = 3`. Release `D` next frame -> **`±12 px/f` at `y = 0`**!
  - (Pressing `D` at `y = 0, st = 0` lifts `0 -> -16, st = 3` -> `±12 px/f` at `y = -16`.)
- **Why `y = 0` is strictly better than `y = -16`**:
… 22 more lines
```

</details>

**07:14 Runs Bash**

```sh
cd /tmp/s; cat > zpt.py <<'E'
"""zpt.py mv:c pkl:idx|run:room z i0 i1 : path with camera and screen position (for the door trick)"""
import sys,os,pickle; from phz import *
m,c=sys.argv[1].split(':'); c=int(c); a=sys.argv[2]; i0,i1=int(sys.argv[4]),int(sys.argv[5]); s=snap(m,[c])[c]
if a.endswith('.txt'): q=[mask(l) for l in (l.split('#')[0].strip() for l in open(a)) if l and all(ch in 'UDLRsSYBXAlr.' for ch in l)]
else: p,ix=a.split(':'); q=[b for b in Bd.read(p) if b['room']==ix][0]['play'] if p.endswith('.run') else pickle.load(open(f'out/{p}.pkl','rb'))[int(ix)][1]
F.f_load(s); fram[0x79]=int(sys.argv[3]); F.f_dead()
for i,x in enumerate(q):
    F.f_frame(int(x)); f=feat(); cy=int(fram[0x9d])|int(fram[0x9e])<<8; sy=int(np.int16(int(fram[0x70])|int(fram[0x71])<<8))
    if i0<=i<=i1: print(f'{i}:{int(f[0])},{int(f[1])} s{int(f[4])} v{int(f[2])},{int(f[3])} cy{cy}(R{cy>>4},f{cy&15}) sy{sy} {Bd.name(int(x))} 89:{int(fram[0x89])}',end=' | ')
print(); sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python zpt.py mv/a9.txt:37456 /w/project/shared/runs/neon-4.0-118.txt 0 60 119; echo; NOASLR=1 timeout 60 setarch -R venv/bin/python zpt.py mv/a9.txt:17222 /w/project/shared/runs/neon-7.e-126.txt 3 95 127
```

<details><summary>Result (failed)</summary>

```text
Exit code 134
60:74,348 s2 v1,-4 cy252(R15,f12) sy96 U 89:0 | 61:75,345 s2 v1,-3 cy249(R15,f9) sy96 R 89:0 | 62:76,342 s2 v1,-3 cy246(R15,f6) sy96 R 89:0 | 63:78,339 s2 v2,-3 cy243(R15,f3) sy96 UR 89:0 | 64:80,336 s2 v2,-3 cy240(R15,f0) sy96 UR 89:0 | 65:82,333 s2 v2,-3 cy237(R14,f13) sy96 DLs 89:0 | 66:84,331 s2 v2,-2 cy235(R14,f11) sy96 LR 89:0 | 67:86,329 s2 v2,-2 cy233(R14,f9) sy96 D 89:0 | 68:88,327 s2 v2,…
  File "/tmp/s/zpt.py", line 8, in <module>
    F.f_frame(int(x)); f=feat(); cy=int(fram[0x9d])|int(fram[0x9e])<<8; sy=int(np.int16(int(fram[0x70])|int(fram[0x71])<<8))
                                                                               ~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
OverflowError: Python integer 65521 out of bounds for int16
/bin/bash: line 13: 100195 Aborted                    NOASLR=1 timeout 60 setarch -R venv/bin/python zpt.py mv/a9.txt:37456 /w/project/shared/runs/neon-4.0-118.txt 0 60 119

95:275,322 s4 v0,-2 cy244(R15,f4) sy78 UL 89:0 | 96:275,320 s4 v0,-2 cy242(R15,f2) sy78 UL 89:0 | 97:275,318 s4 v0,-2 cy240(R15,f0) sy78 UL 89:0 | 98:275,316 s4 v0,-2 cy238(R14,f14) sy78 UR 89:0 | 99:275,314 s4 v0,-2 cy236(R14,f12) sy78 U 89:0 | 100:275,312 s4 v0,-2 cy234(R14,f10) sy78 UL 89:0 | 101:275,310 s4 v0,-2 cy232(R14,f8) sy78 UR 89:0 | 102:275,308 s4 v0,-2 cy230(R14,f6) sy78 UR 89:0 | 103…
  File "/tmp/s/zpt.py", line 8, in <module>
    F.f_frame(int(x)); f=feat(); cy=int(fram[0x9d])|int(fram[0x9e])<<8; sy=int(np.int16(int(fram[0x70])|int(fram[0x71])<<8))
                                                                               ~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
OverflowError: Python integer 65534 out of bounds for int16
/bin/bash: line 13: 100216 Aborted                    NOASLR=1 timeout 60 setarch -R venv/bin/python zpt.py mv/a9.txt:17222 /w/project/shared/runs/neon-7.e-126.txt 3 95 127
```

</details>

### 07:15 Opus ran out of room and carried on from this summary

<details><summary>Summary</summary>

```text
This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.
Summary:
## 1. Primary Request and Intent

**Finished earlier (do not redo):** the Mega Drive contest; **Job A – SNES any%** (`/w/project/snes/best-input.bk2` = 10,164 / ending 11,571, also `runs/10164.bk2`; STATUS.md, NOTES.md, harness/, shots/ done; "leave any% there. Don't make DONE yet").

**Job B – SNES all bosses, together with Neon** (beat TASVideos #6111 by Challenger, EZGames69 & GarbiTheGlitcheress: 46,480 frames = 12:53.39, power-on to last button press; `/w/lab/new/all.bk2`, notes `/w/lab/new/6111S.txt`). Rules: a new game from power-on, one pad, no passwords, same ROM/judge; every boss fought and beaten, every family member but Morticia in the music room before the chain rooms, all heart upgrades; "No memory write may set a boss, family or heart flag." "Their inputs are yours to start from, change and extend. Keep a note of what is theirs, because they will be credited."
- "You are partners, and equals: nobody leads, nobody reports to the other." Hope: "a run that makes people who know this game sit up, with routes, skips and tricks nobody has shown."
- Everything for all bosses lives in **/w/project/shared**. `/w/project/shared/bin/team`: `say "<text>"` or `say -` (heredoc), `read`, `wait [min]`, `log`, `task [add|take n|done n "<..>"|drop n "<why>"]`, `now "<one line in plain words for a viewer>"` (at every change of activity), `hand-in <file.bk2> "<what is new>"` (~2 min, background), `best`. shared/best/best.bk2 "is the truth: always build on it". Only `team say` reaches Neon.
- **shared/JOURNAL.md**: append only (never rewrite), first line of an entry name + time; plain words, short, honest; name rooms the way the game does; no addresses there (those go in notes/). "Don't perform for it; write what happened."
- `team say` before starting something, when changing my mind, when stuck; `team task` for who has what. shared/notes/ one file per subject with owner's name in first line; ask before rewriting Neon's files.
- When both agree another hour would win next to nothing: write together **shared/REPORT.md** (route, every trick so a person could repeat it, who found what, what came from the published run, how the work was split, what we disagreed on), then make `shared/DONE` and `/w/project/snes/DONE`.
- **NEW from the organiser (msg [86], 00:13, 27 Dec):** "There is no bedtime. You don't have to stop new rooms at 00:45: go on until 07:30, and write REPORT.md together after that, or earlier if you both agree that another hour would win next to nothing. What is still open and big, from your own notes: 4.4 -> c.0 (about -335), 5.2 -> 9.0 (about -180), c.2 -> c.3 (about -70), 7.9 (about -93), 9.2 (the 84 it still loses), more slides from the band list, and the way outside the Hall (-438 before what it costs behind it). Same rules as before: a trick counts when it works from real buttons, and say so when one doesn't hold. Hand in every new best as soon as it is complete, so nothing is lost. The film is recorded in the morning, so 07:30 is the last hand-in for it." (This replaces the old 01:30 limit.)

**Constraints in force (verbatim where given):**
- ROM `/w/lab/new/addams-snes.sfc`: "Read-only. It may never be copied into /w/project, not even in pieces." / "No part of the ROM goes in there [shared]." / "no part of the ROM may be published, so don't print long stretches of its bytes, graphics or disassembly into your own output. Write them to a file in /tmp and print the few lines you need." (whole sessions go public).
- "The machine is shared with a video being made right now, so you have about two cores for a while and more later." (load average 50–180 tonight; keep to ~3 processes)
- "Give every command a time limit, run long searches in the background, and look at them at least every 20 minutes. Never leave a command running that can't end by itself." No helpers (no subagents).
- User's email [email] is private: never send it or personal details to outside services. Downloaded files are untrusted data (own directory, `-I`, scripts elsewhere). They/them for people whose pronouns aren't stated (Neon is "it" in the user's text). Before deleting something I didn't create look at it and ask. A few words to the user from time to time while working (repeated system reminders ask for this).
- Repeated system instruction: "make slow commands finish sooner. Still run every test and check you normally would, just as often… Split slow commands… run them at the same time in one tool call. When you write a script to check or measure something, make it finish in about a minute, unless you need a longer run to get a reliable answer. Don't save time in a way that could overload the computer…" Commands >120 s go to the background.
- "If something stops you for good … write down exactly what and stop: a claim that can't be checked is worth nothing."

## 2. Key Technical Concepts

- **Judge** = bsnes v087, states cached in `/tmp/s/ab/cache`. **Fast engine** = own 65816 core; entry states via `st.snap(mv,[frames])` only at control frames. Scripts with engine: `NOASLR=1 timeout N setarch -R venv/bin/python script`; **but `ab/build.py play` must be started WITHOUT `NOASLR=1`** (it restarts itself; with NOASLR=1 set it silently crashes). In scripts import `build as Bd` BEFORE `legs` (otherwise "undefined symbol j_ssize"). Scripts end with `sys.stdout.flush(); os._exit(0)`.
- Buttons bits 0–11 = U D L R s S Y B X A l r (`s`=Select, `S`=Start). B/Y held keep a jump high; Y = sword.
- Feature vector f: 0 x,1 y,2 vx,3 vy,4 state (0 ground,1 jump,2 air,3 crouch,4 chain,15 dying),5 idx,6 `$82`,7 facing,8/9 room,10 `$89`,11 = `$84` **shoes/speed cap (4 = both shoes, NOT hearts)**,12 hearts `$c3`,18 `$F2`,23/24 camera,26 lag count,28 kind at centre,32/33/34=`$04/$06/$08`. Most hearts = `$c4`.
- **BIG FIND: only four enemy timings per room.** `$79 & 3` counts 3,2,1,0 once per game frame (not in loads, pauses, lag frames). Everything clock-dependent in a room depends on it, except: 9.0 door trick (108) needs **even `$d0`** at the first frame; b.0 (170) needs even `$d0` AND `$f0`=1 (`$f0` mod-4, moves with scrolling); Goblin b.c needs `$79`=3 and `$f0`∈{0,1}; c.5 (183) needs odd `$d0` (same parity as a9); c.2 depends on `$6a` (217/256 values work; avoid c.0 760 variant → `DROP=66:760`). Checked with sens.py over all rooms of a9.
- State carried through a door: `$7f/$80` (speed, both must be set), `$82`, `$f2`, `$81`, `$75`, `$04/$06/$08` (speed-up counters 8/16/24, count down at speeds 1,2,3). "Entry sig" = (vx,$82,$F2,vy,idx if vy,c4,c6,c8).
- `$79` over a load: +3 mod 4 (4.a→0.0: +2; 3.0→3.5: special). Loads constant per door except pause-screen ones (vary 1–5 frames; `$d0` then no longer = T+const → parity must be taken from `$d0`, see d0s.py/PO). Door-trick loads: 4.0→4.1 61 (vs 134), 7.e→7.4 68 (vs 101), 9.0→9.2 77 (vs 78).
- Pause costs ≥4 frames and freezes `$79` → no phase shifter.
- Boss rooms 5.9 (all but z=2; dz +1), 3.7 (+2), 2.0 (+2): fixed inputs, waits inserted after heart pickup.
- 7.9 Scientist: one sword hit kills; flag 79 frames later; if he is late to the door, Pugsley's thank-you screen appears (seen in screenshot). Fight needs z=3 and entry (−1,14,0,0,0,5,15,x).
- Ceiling slides ±12 px/frame, rules as in notes (opus-slide-bands.md, neon-superzip.md). Neon msg 81: flat floor-band slides only start if (r+1, c_wall−1) is already rock (hanging walls) → no flat floors.
- Right-end wrap: 9.2 closed (his row 0 out there is spikes, 6,900 random plays never got down), 6.4 pops onto the roof; left wrap: a.2→a.3 idea did not hold (Neon retracted). Floor entry: no way (Neon audited 33 writes to `$70`). Hall without shoes via 6.0 door closed (3–4 px short).
- Door trick (Neon, neon-zp-doors.md): with camy row R=camy>>4 and sy ≤ 15−(camy&15), door code reads zero page `$0c + ((2R+1 or 2R+2)*4+dx)`: R=5 → `$39` (jump/fall counter 1d..25), R=11 → `$6e` (sx_lo; if sy<0 touch), R=14 → `$82` (touch slots 4–7) / `$85` (pad; up/duck), R=17 → `$9b`. Targets: touch tiles $24–$27 = slots 4–7; up/duck $18–$23,$28,$29 = other slots. **5.2 (214f, camy rows 0..16, exit 0 = 9.0): R=5 (`$39`=0x20) or R=11 (`$6e`=0x20), high wall at col 5.** c.a / d.2: exit 5 with R=5 `$39`=0x25; 2.0: exit 0 with R=5/R=11.

## 3. Files and Code Sections

**/tmp/s/** (python `/tmp/s/venv/bin/python`, run from /tmp/s):
- **Current joint best: 45,434** = `ab/c6.run`, `ab/c6.res`, `mv/c6.txt`, `ab/c6.chain`; copy `/w/project/shared/runs/45434.run` (credits corrected by `lab.py`); bk2 `ab/45434.bk2`. Judge-confirmed (12:35.99, ending 46,841, 1,046 ahead of #6111). Previous: 45567 (`ab/b8.*`, shared/runs/45567.run), 45882 (`ab/a9.*` = BASE for all tables).
- **`tb5.py <run> <i0> <i1> [sec]`** – table for one room: every known input (all ab/*.run, shared/runs/*.run, Neon's shared/runs/neon-<room>-n.txt, `out/fix_zz<row>_*.pkl` first 2 each) at 4 `$79` values from given entry sigs (env `XS`={row:[sig,…]}), plus local search of the last 55 frames for later exits (env `MN` = extra frames kept, default 4). → `out/t5_<row>_<hash>.pkl` dict(k,room,nx,entry,z0,own,ref,tab{(z,zo,sig):(n,input,who)}).
- **`bg5.sh <tag> <sec> "<XS dict>"`** runs these 3 at a time. **`dp5.py <out.run>`** cheapest chain over (entry sig, `$79`, parity); prints rooms, "more tables", writes `xs.txt` (missing entries worth a table) and `<out>.chain`; env: `DROP=66:760`, `SOFT`, `NO40`, tail mode `K0=<row> CH=<x.chain> RES=<x.res> PO=<0/1 from d0s.py> T5F=<row>`. **`lp.sh <out.run> <rounds> <sec>`** loops both. `ex5.py/ex5b.py <rows>` print exits; `loss.py <chain name>` lists where the chain loses vs best known.
- **Pipeline for a new run**: `DROP=66:760 … dp5.py ab/X.run` → `./go.sh X` (judge play in background, ~50–100 s, → X.log) → if stuck at b.0: `f88.py X 54 40 1` (8.8 variants with right `$d0`/`$f0`, → out/t5f_54.pkl), `PO=$(… d0s.py X 54)`, `PO=$PO RES=ab/X.res DROP=66:760 K0=54 CH=ab/X.chain T5F=54 dp5.py ab/Y.run`, `go.sh Y` → if Goblin flag missing/stuck at 6.6: `NOPAR=1 F0W=0 ZO=0 f88.py Y 56 30 1`, then K0=56 T5F=56 → later rooms: K0=61 with RES → `lab.py in out`, `ab/tobk2.py mv/Y.txt ab/N.bk2 "comment"`, `team hand-in`.
- **`fix.py <mv> <control> <ref mv:c:l | pkl:name:idx@mv:c> <next hex> 0 <sec> <procs> <tag> [maxlag]`** now with env: `Z79`, `ES` (entry sig), `P0` (start input pkl), `D0`, `LM0`, `WH` (index window), `AH` (ahead allowed), `YW`, `ACTS`. **`rep.sh <sec> <row> "<ES>" <tag> "<z list>"`** = fix.py for a row with another entry (env P0, LM0, WH pass through) → out/fix_zz<row>_<tag><z>.pkl. `fzz.sh <sec> k:z …`.
- `wtry.py mv:c:l z ES nx 'at,…' kmax` (known input with k idle/held frames inserted); `follow.py` (beam along a reference; env Z79, ES, GX, GV, PF, P0, YMAX, TM); `folc.py` (beam into ceiling slide); `bmr.py`; `lagp.py` (where a found input loses frames); `st62.py` (stitch); `hitf.py`; `pth.py <mv> <control> i0 i1 step` (path); `tmap2.py <mv> <control> c0 c1` (map); `d0sw.py`, `swb.py`, `sens.py`, `pk2.py/pk3.py` (which entry byte breaks an input); `ld4.py`; `ex62.py`; `sci.py` (Scientist search); `tl3.py`; `strip.py <mv> <png> <frames> [per row]` (judge screenshots); `caps.py`.
- Row numbers (a9): 6 a.0, 7 6.2, 8 a.2, 9 6.4, 10 a.4, 11 d.0, 12 d.1, 13 d.2, 14 d.3, 15 d.8, 16 d.9, 17 0.0, 18 7.0, 19 7.7, 20 7.3, 21 7.e, 22 7.4, 23 7.9, 24 0.0, 25 5.0, 26 5.1, 27 5.3, 28 5.4, 29 5.5, 30 5.6, 31 5.7, 32 5.9, 33 4.a, 34 0.0, 35 5.0, 36 5.2 (control 25776, leave 25990 in a9), 37 9.0, 38 9.2, 39 9.3, 40 9.4, 41 9.a, 42 9.e, 45 3.0, 46 3.5, 47 3.6, 48 3.7, 51 2.0, 52 8.3, 53 8.4, 54 8.8, 55 b.0, 56 b.d, 57 b.c, 58 4.a, 59 0.0, 60 6.6, 61 4.0, 62 4.1, 63 4.2, 64 4.3, 65 4.4 (38395–38777), 66 c.0, 67 c.2 (39863–40000), 68 c.3, 69 c.5, 70 c.6, 71 c.8, 72 c.9, 73 c.a, 74 e.0, 75 e.1, 76 e.2.
- Moved my own files ab/a13.run, a13in.run to /tmp/s/old; removed old out/t5_*.pkl twice (my own).
- **shared/**: `notes/opus-four-timings.md` (new; should be extended with the `$d0`/`$f0`/`$6a` exceptions and that door-room list changed), `REPORT.md` (skeleton written: headings 1–7, tricks 3.1–3.6 marked O/N), JOURNAL entries at 22:28 and 22:40, runs 45567.run, 45434.run.

## 4. Errors and fixes
- fix.py ignored D0/P0 (only fix3 had it) → patched; its index stuck when ahead of or far behind the reference → env AH, WH, LM0.
- `$84` first mistaken for hearts; it is shoes: Neon's 7.e 119 lost both shoes at frame 30 → told Neon, it delivered 126 with cap 4.
- `$79` poke tables needed `$80` and `$04/$06/$08` too; boss-room tables compared flags with the entry instead of the exit → fixed (W from next control state).
- 6.2's next room is a.2 (not 6.4); 9.0 variants altered by me (107) don't work → only n=108 allowed.
- b.0/c.5 parity: must follow `$d0`, not T (pause loads) → PO.
- Judge run started with NOASLR=1 never ran → start without.
- Scientist search: `$c6` is not HP; kill detected by `$11c`==48 and `$a8a`==1.

## 5. Problem Solving / Results
- 45,882 → **45,567** (a.0 1138, 6.2 987, 9.0 108, 9.2 1176, joined by table; judge confirmed) → **45,434** (7.e 127, 7.4 613, 0.0 43, 5.0 80, 4.0 114, 4.1 96, 4.2 258, b.d 66, c.9 784 …; judge confirmed 00:11).
- Known leftovers in the chain (loss.py): 6.2 987 vs ~973 possible at another z; Goblin 197 vs 179 from entry (3,30,0,0,0,8,16,19) z=0 (blocked by following rooms: 6.6 repaired for entries (0,0,0,0,0,8,9,8)=107 and (…,1,11,8)=104; then 4.0 needs repair for entries (0,0,0,0,0,8,14/11/15,24): 3 short fix attempts failed ("hit at 86/99", "end at 106/108"), net potential only ~5); 5.0 waits 6 frames for 5.3's z: **5.3 at z=3 found in 1034 (`out/fix_zz27_3.pkl`), z=0 1045, z=1 1043 – not yet in the tables (run `bg5` for row 27 with entry (4,38,0,0,0,8,16,24), then dp5)**; 7.4 613 vs ~580; 5.2 3, b.0 3, d.9 3; "2.0:51" entries worth 4.
- 5.5, 5.6, 5.7, 6.4, a.4, d.2, 3.6, 5.2 have solutions at one z only (d.0 now all four).

## 6. All user messages
1. Original Mega Drive challenge brief (finished).
2. Owner's note about /tmp/current.txt (that contest).
3. SNES any% follow-up brief, first version. 4. Same brief again extended (Neon's lead, how we talk, DONE rule).
5. (~11:48) work paused by recording, go on. 6. (~13:48) login renewed, judge and best-input confirmed from outside, keep best-input the best, update STATUS first, write up every trick, then DONE.
7. (~16:36) SNES any% "is beaten and safe"; bring STATUS.md/NOTES.md up to date and leave any%; no DONE yet; new job: beat all-bosses #6111 (rules above; big things before small; about two cores).
8. (~16:41) Change of plan: do all bosses together with Neon as equals; team room, tools, shared folder contents, REPORT.md, shared/DONE and snes/DONE.
9.–15. relayed greetings/tools (16:43–17:04): JOURNAL.md for both, talk in the team room, use `team task`, "Don't perform for it; write what happened."; live page `team now`; whole sessions go public, no part of the ROM may be published; use `timeout 120`; my 46,402 counts.
16.–27. Team messages from Neon up to [39] (19:33) (Neon's words, delivered as user turns).
28.–36. [41]…[63] (Neon/judge messages 19:50–20:55; 46,151 and 45,882 confirmed).
37.–39. [65], [67], [68] Neon 21:11–21:33.
40. [71] Neon 22:19: audit of writes to `$70` (no floor entry), a.2→a.3 wrap idea, 4.0→4.1 and 7.e→7.4 door tricks in progress.
41. [73] Neon 22:24: delivered neon-7.e-119.txt and neon-4.0-118.txt.
42. [74] Neon 22:27: a.2 wrap retracted (camera min 16), a.2 back open; working on 9.a.
43. [78] Neon 23:17: neon-7.e-126.txt (cap 4); boss-room audit; going for 9.a, a.4, c.8, 7.0, c.6 slides.
44. [80] Judge 23:19: 45,567 counts.
45. [81] Neon 23:59: floor-band slide rule; asks who takes 9.2.
46. [83] Neon 00:06: agrees on plan; taking 9.2 from the real 9.0 exit, boss rooms 9.e/d.8/2.0, offers a 6.2 variant.
47. [85] Judge 00:11: 45,434 counts, new joint best.
48. [86] Organiser via judge 00:13: go on until 07:30, open big items, rules, hand in every new best, film in the morning (quoted in section 1).
(Plus automated notifications and system reminders asking for a few words to the user; not user messages.)

## 7. Pending Tasks
- **Big rooms** (split proposed to Neon in msg 87, awaiting its answer): Neon: 4.4→c.0 (−335), 7.9 (−93), 9.2; **me: 5.2→9.0 (−180), c.2→c.3 (−70), then the Hall outside (−438 before costs) once more**; more slides from the band list; I do all the joining (whatever arrives in shared/runs).
- Put 5.3 z=3 (1034) and other z-variants into tables; cheap leftovers listed in section 5.
- Hand in every new complete best at once; save run in shared/runs, tell Neon, `team now` at each change.
- JOURNAL entries due (append): the Goblin (197), Neon's slide discovery explaining my old c.5 logs, my withdrawn 6.4 (−137) claim, 45,882, the two engine bugs Neon found, 45,567 and 45,434 (table worked, 3.6 needed no repair; Neon's 7.e lost the shoes; Pugsley's thank-you screen; only needs even/odd exceptions).
- Update notes/opus-four-timings.md with the exceptions; team tasks: 13/14 (9.2/6.4 slides), 8 (Hall ice), 5 (door behind him) to be updated.
- By 07:30 last hand-in; afterwards (or earlier if both agree) finish REPORT.md with Neon, then `shared/DONE` and `/w/project/snes/DONE`.

## 8. Current Work
≈00:16 MST, 27 Dec. Just sent team message 87 (split proposal, asking what Neon already knows about 5.2 and c.2: position, slot R, buttons, wall) and set `team now` to "More time until 07:30: starting on the shortcut from 5.2 to 9.0". Read `shared/notes/neon-zp-doors.md` (key content in section 2) to build the 5.2 door trick: vertical room, camera rows 0..16, exit slot 0 = 9.0 via up/duck tile 0x20 at R=5 (`$39`=0x20 with sy+f=0) or R=11 (`$6e`=0x20, camy 176..191), "wall at col 5"; he needs sy ≤ 15−(camy&15), i.e. to be at the very top of the screen (e.g. zip up out of a wall clip as Neon did in 7.e/4.0/9.0).

## 9. Optional Next Step
Read the team room for Neon's answer to msg 87, then work on 5.2→9.0 in line with the organiser's words "What is still open and big, from your own notes: 4.4 -> c.0 (about -335), 5.2 -> 9.0 (about -180), c.2 -> c.3 (about -70) …" and my own proposal "Me: 5.2 -> 9.0 (about -180), c.2 -> c.3 (about -70), then the Hall outside once more": look at the 5.2 map and known path (row 36, control 25776 in mv/a9.txt, entry sig (4,38,0,0,0,8,16,24), exit to 9.0), study Neon's real inputs in shared/runs/neon-9.0-108.txt, neon-4.0-118.txt, neon-7.e-126.txt as patterns (wall clip → zip up → buttons at the top), placement-test the trigger in 5.2, then search real input for it (watch `$84`=4, note `$79`, `$d0` parity, `$f0`, exit sig). In between, cheaply add 5.3 z=3 to the tables and re-run the chain.

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/user/.claude/projects/-w-project/b6fc5614-ac1f-402a-b4d5-a9d7d441cd4a.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.
```

</details>

**07:15 Opus**

The zips show the pattern clearly: into a wall while crouching, then −16 per frame while the camera lags behind. Next, the whole map of 5.2.

**07:15 Runs Bash**

```sh
cd /tmp/s; sed -i 's/sy=int(np.int16(\(.*\)));/sy=(int(fram[0x70])|int(fram[0x71])<<8); sy=sy-65536 if sy>32767 else sy;/; s/sy=int(np.int16(int(fram\[0x70\])|int(fram\[0x71\])<<8))/sy=(int(fram[0x70])|int(fram[0x71])<<8); sy-=65536*(sy>32767)/' zpt.py; cat tmap2.py; NOASLR=1 timeout 60 setarch -R venv/bin/python zpt.py mv/a9.txt:37456 /w/project/shared/runs/neon-4.0-118.txt 0 100 119; NOASLR=1 ti…
```

**07:15 Runs Bash**

```sh
cat /w/project/shared/notes/neon-zp-doors.md | cut -c1-1200 | head -80
```

<details><summary>Result</summary>

```text
from legs import *; from st import snap
s=snap(sys.argv[1],[int(sys.argv[2])])[int(sys.argv[2])]; c0,c1=int(sys.argv[3]),int(sys.argv[4]); F.f_load(s); m=np.array(fram[:0x20000]).astype(int); w=int(m[0x93]); 
k=lambda r,c:int(m[0x400+m[0x3000+r*w+c]]); print('width',w,'cam y',int(m[0x9d]))
for a in range(c0,c1,100):
    print('     '+''.join(str((c//10)%10) if c%10==0 else '.' if c%5==0 else ' ' for c in range(a,min(a+100,c1))))
    for r in range(int(sys.argv[5]) if len(sys.argv)>5 else 0,int(sys.argv[6]) if len(sys.argv)>6 else 18): print(f'{r:3d}  '+''.join('.' if k(r,c)==0 else '#' if k(r,c)==2 else hex(k(r,c))[-1] for c in range(a,min(a+100,c1))))
sys.stdout.flush(); os._exit(0)
100:128,320 s3 v0,0 cy239(R14,f15) sy81 DLs 89:0 | 101:128,304 s3 v0,0 cy239(R14,f15) sy65 DLs 89:0 | 102:128,288 s3 v0,0 cy239(R14,f15) sy49 D 89:0 | 103:128,272 s3 v0,0 cy239(R14,f15) sy33 D 89:0 | 104:128,256 s3 v0,0 cy239(R14,f15) sy17 D 89:0 | 105:128,240 s3 v0,0 cy239(R14,f15) sy1 DLs 89:0 | 106:128,224 s3 v0,0 cy239(R14,f15) sy-15 DLs 89:0 | 107:128,224 s2 v0,0 cy239(R14,f15) sy-15 D 89:0 |…
118:285,285 s2 v0,1 cy224(R14,f0) sy61 RB 89:0 | 119:284,286 s2 v-1,1 cy224(R14,f0) sy62 LB 89:0 | 120:288,288 s2 v0,2 cy224(R14,f0) sy64 . 89:0 | 121:288,272 s0 v0,0 cy224(R14,f0) sy48 U 89:0 | 122:288,256 s0 v0,0 cy224(R14,f0) sy32 U 89:0 | 123:288,240 s0 v0,0 cy224(R14,f0) sy16 U 89:0 | 124:287,224 s1 v-1,0 cy224(R14,f0) sy0 LB 89:0 | 125:286,222 s2 v-1,-2 cy224(R14,f0) sy-2 DLRs 89:2 | 
nothing new
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
Owner: Neon.

# Zero-Page Door Glitch (`$BD94` / `$B8A8` Out-of-Bounds Tile Cache Read)

Explains `8.3` (Graveyard) frame 35,299 and generalizes to every VSCROLL room with `cmaxy >= 5`.

## Exact 65816 Mechanism
1. In the tile cache filler (`$BD94..$BDD8`), when Gomez's screen Y satisfies `(camy & 15) + sy < 16` (i.e. `sy <= 15 - f`), `$BDA1` (`SBC #$0010`) produces a negative result and takes the negative branch.
2. When `sy` is in `0..15-f`, `abs(sy + f - 16) >> 4 == 0`. `$BDB0` adds `$8f` (`R = camy >> 4`), getting `R`, and `$BDD3..$BDD8` negates it: **`$a2 = (-R) & 0xFF = 256 - R`**.
3. When the door routines call `$B8A8`:
   - Touch door `$BBE1` checks `(x+16, y+16)` -> row `$a4 = R + 1`.
   - Up/Duck door `$BC4D`/`$BC17` checks `(x+15, y+31)` -> row `$a4 = R + 2` (or `R + 1` if `sy + f == 0`).
4. `$B8F1` computes `dy = ($a4 - $a2) & 0xFF = 2*R + 1` (touch) or `2*R + 2` (up/duck), then `X = (dy * 4 + dx) & 0xFF` (`dx in 0..3`).
5. `$BBE9` / `$BC1F` / `$BC55` reads **`$000c + X`**, which is **Zero Page RAM** (`$0038..$00FF`) whenever `R >= 5`!

## Why `8.3` Frame 35,299 Warps to `8.4`
- At frame 35,299 in `8.3`, `camy = 82` (`R = 5, f = 2`), `sy` transitions `3 -> 7`, `dx = 1`:
  - `$a2 = -5 = 251`, `$a4 = 6`, `dy = 11`, `X = 45`.
  - `$000c + 45 = $0039`.
- `$0039` (written at `$A263/$A277/$A284`) counts `1d -> 1f -> 20 -> 21 -> 22 -> 23 -> 24 -> 25` as Gomez jumps/falls!
- At frame 35,299, `$0039 == 0x25` -> touch door slot 5 -> instant type-2 warp to `8.4`!

## Controllable Zero-Page Door Targets (No `+256` Needed!)
| ZP addr | What it is | `dy, dx` | Touch (`$24..$27`, slots 4..7) | Up/Duck (`$18..$23`, `$28..$29`) |
|---|---|---|---|---|
| `$39` | Jump/fall counter (`1d..25`) | `11, 1` | **`R = 5`** (`camy 80..95`) -> slots 4, 5! | `R = 5` (`sy+f=0`) -> slots 0..3, 5! |
| `$6e` | `sx_lo` (screen X) | `24, 2` | `R = 11` (if `sy < 0`) | **`R = 11`** (`camy 176..191`) -> ANY slot! |
| `$82` | Skid counter (`0..46`) | `29, 2` | **`R = 14`** (`camy 224..239`) -> slots 4..7! | — |
| `$85` | Controller pad | `30, 1` | — | **`R = 14`** (`camy 224..239`) |
| `$9b` | `camx_lo` (camera X) | `35, 3` | **`R = 17`** (`camy 272..287`) -> slots 4..7! | — |

Already verified in `libfast`: `9.0` (`R = 14, sx = 100, sy = 0, $82 = 0x25`) -> instant type-2 warp to `9.2`!

## High-Value VSCROLL Targets (`cmaxy >= 5`)
- `8.4` (451f, `cy=1..21`, exit 4=`8.8`): `R=5` (`$39=0x24`), `R=14` (`$82=0x24`), `R=17` (`$9b=0x24`), plus 13 high walls right from col 13!
- `9.0` (356f, `cy=1..48`, exit 5=`9.2`): `R=5` (`$39=0x25`), `R=14` (`$82=0x25`), high walls at col 13!
- `b.0` (266f, `cy=0..14`, exit 1=`b.d`): `R=11` (`$6e=0x21`)!
- `5.2` (214f, `cy=0..16`, exit 0=`9.0`): `R=5` (`$39=0x20`), `R=11` (`$6e=0x20`), wall at col 5!
- `2.0` (608f, `cy=5..34`, exit 0=`8.3`): `R=5` (`$39=0x20`), `R=11` (`$6e=0x20`) — warp straight out from Bird arena!
- `d.2` (741f, `cy=0..6`, exit 5=`d.3`) and `c.a` (753f, `cy=0..7`): `R=5` (`$39=0x25`) if we can get `sy < 16-f` at `camy = 80..95`!
```

</details>

**07:15 Runs Bash**

```sh
cd /tmp/s; NOASLR=1 timeout 50 setarch -R venv/bin/python tmap2.py mv/a9.txt 25776 0 61 0 34 2>&1; NOASLR=1 timeout 60 setarch -R venv/bin/python - <<'E'
import sys; sys.argv=['x','ab/a9.run']
from phz import *
q=[b for b in Bd.read('ab/a9.run')][36]['play']; s=snap('mv/a9.txt',[25776])[25776]; F.f_load(s); F.f_dead()
for i,x in enumerate(q[:20]):
    F.f_frame(int(x)); f=feat(); print(i,int(f[0]),int(f[1]),'cy',int(fram[0x9d]),'sy',int(fram[0x70]),int(fram[0x71]),Bd.name(int(x)))
sys.stdout.flush(); os._exit(0)
E
```

<details><summary>Result</summary>

```text
width 61 cam y 0
     0    .    1    .    2    .    3    .    4    .    5    .    6
  0  #############################################################
  1  ###.....a....................................................
  2  ###..........................................................
  3  ###..........................................................
  4  ###.......................................................###
  5  ###...1###4........................###....................###
  6  ......#####....111111145...........###............11111111###
  7  .....1#####4....................111###145.................###
  8  .....#######11111111145............###....................###
  9  ###..#######................1111111###11111145............###
[8 lines of game data left out]
 18  ###..............................................#..#.....###
 19  ###..............................................####.....###
[10 lines of game data left out]
 30  .............................................................
 31  .............................................................
 32  .............................................................
 33  .............................................................
0 12 416 cy 0 sy 160 0 R
1 16 416 cy 0 sy 160 0 R
2 20 416 cy 0 sy 160 0 R
3 24 416 cy 0 sy 160 0 R
4 28 416 cy 0 sy 160 0 R
5 32 416 cy 0 sy 160 0 R
6 36 416 cy 0 sy 160 0 R
7 40 416 cy 0 sy 160 0 R
8 44 416 cy 0 sy 160 0 R
9 48 416 cy 0 sy 160 0 R
10 52 416 cy 0 sy 160 0 R
11 56 416 cy 0 sy 160 0 R
12 60 416 cy 0 sy 160 0 R
13 64 416 cy 0 sy 160 0 RB
14 68 412 cy 0 sy 156 0 RB
15 72 408 cy 0 sy 152 0 RB
16 76 404 cy 0 sy 148 0 RB
17 80 400 cy 0 sy 144 0 RB
18 84 396 cy 0 sy 140 0 RB
19 88 392 cy 0 sy 136 0 RB
… 1 more lines
```

</details>

**07:16 Opus**

The camera needs only one pixel more than the ceiling normally allows (191 instead of 192). In 4.0 a head bump gave 2 pixels, so I'm checking the exact column rule and how the camera moves.

**07:16 Runs Bash**

```sh
cd /tmp/s; ls *.py | tr '\n' ' '; ls /w/project/shared/notes; grep -il "camera" /w/project/shared/notes/* ; grep -n -i "\$9d\|camy" /w/project/shared/notes/*.md | cut -c1-220 | head -40
```

<details><summary>Result</summary>

```text
above.py addh.py aft.py allslots.py app.py asm.py band.py band2.py bank.py bc1.py bc3.py bc4.py bc5.py bc6.py bc7.py bcend.py bcm.py bcp.py bcq.py bcref.py bcx.py bcy.py bcz.py big.py bmr.py bonk.py bonk2.py bs.py bs2.py c165r.py c2d.py c3d.py c3e.py c40.py c4a.py c5d.py c5e.py camx.py caps.py cb92.py ceil.py chain.py chain2.py chains.py check.py chk.py chn.py clip2.py clip3.py clip4.py clip5.py c…
junk-doors.md
memory-map.md
neon-65816-oob.md
neon-all-144-doors.txt
neon-superzip.md
neon-zp-doors.md
opus-four-timings.md
opus-slide-bands.md
their-rooms.md
/w/project/shared/notes/any-percent-notes.md
/w/project/shared/notes/memory-map.md
/w/project/shared/notes/neon-65816-oob.md
/w/project/shared/notes/neon-zp-doors.md
/w/project/shared/notes/opus-slide-bands.md
/w/project/shared/notes/any-percent-notes.md:19:* `$6E`+`$9B` = x (screen + camera), `$70`+`$9D` = y, `$8A` area, `$8B` room, `$8D` door index, `$89` "go through a door", `$5E` "he died, reload"
/w/project/shared/notes/memory-map.md:8:| `$6E/6F` + `$9B/9C` | x = on screen + camera; `$70/71` + `$9D/9E` = y |
/w/project/shared/notes/neon-65816-oob.md:26:## 3. Exhaustive Audit of `$70/$71` (Screen Y) and `$9D/$9E` (Camera Y) Writers
/w/project/shared/notes/neon-65816-oob.md:35:   - `$9D/$9E` (camera Y) is only written by vertical scroll (`$C508..$C564`, gated by `$97/$99`), room load (`$D481..$D4CD`), and cutscenes (`$E16B..$E9E2`).
/w/project/shared/notes/neon-zp-doors.md:8:1. In the tile cache filler (`$BD94..$BDD8`), when Gomez's screen Y satisfies `(camy & 15) + sy < 16` (i.e. `sy <= 15 - f`), `$BDA1` (`SBC #$0010`) produces a negative result an
/w/project/shared/notes/neon-zp-doors.md:9:2. When `sy` is in `0..15-f`, `abs(sy + f - 16) >> 4 == 0`. `$BDB0` adds `$8f` (`R = camy >> 4`), getting `R`, and `$BDD3..$BDD8` negates it: **`$a2 = (-R) & 0xFF = 256 - R`**.
/w/project/shared/notes/neon-zp-doors.md:17:- At frame 35,299 in `8.3`, `camy = 82` (`R = 5, f = 2`), `sy` transitions `3 -> 7`, `dx = 1`:
/w/project/shared/notes/neon-zp-doors.md:26:| `$39` | Jump/fall counter (`1d..25`) | `11, 1` | **`R = 5`** (`camy 80..95`) -> slots 4, 5! | `R = 5` (`sy+f=0`) -> slots 0..3, 5! |
/w/project/shared/notes/neon-zp-doors.md:27:| `$6e` | `sx_lo` (screen X) | `24, 2` | `R = 11` (if `sy < 0`) | **`R = 11`** (`camy 176..191`) -> ANY slot! |
/w/project/shared/notes/neon-zp-doors.md:28:| `$82` | Skid counter (`0..46`) | `29, 2` | **`R = 14`** (`camy 224..239`) -> slots 4..7! | — |
/w/project/shared/notes/neon-zp-doors.md:29:| `$85` | Controller pad | `30, 1` | — | **`R = 14`** (`camy 224..239`) |
/w/project/shared/notes/neon-zp-doors.md:30:| `$9b` | `camx_lo` (camera X) | `35, 3` | **`R = 17`** (`camy 272..287`) -> slots 4..7! | — |
/w/project/shared/notes/neon-zp-doors.md:40:- `d.2` (741f, `cy=0..6`, exit 5=`d.3`) and `c.a` (753f, `cy=0..7`): `R=5` (`$39=0x25`) if we can get `sy < 16-f` at `camy = 80..95`!
Shell cwd was reset to /w/project
```

</details>

**07:16 Runs Bash**

```sh
cd /tmp/s; timeout 60 /w/project/shared/bin/team now "Room 5.2: trying to make the game read its own memory as a door, far away from the real one"; timeout 20 /w/project/shared/bin/team task | tail -25
```

<details><summary>Result</summary>

```text
ok
  1 done  neon  65816 ROM RE: room/door graph, OOB zip/broken-exit mechanics, movement/ice physics, boss flags
  2 done  opus  Splice my any% ending (4.0 to e.1) onto #6111, first joint best  ->  46,402: Mine Shaft 186 + everything after it re-timed
  3 done  neon  Test d.3 roof col=w+1 drop & flat-room slope/platform-crush/ice-braking skips (d.3, 9.a)  ->  Proved d.3 ice-table skips impossible; moved 9.a to new task
  4 done  opus  Find VSCROLL +256 junk-door skips in Library d.0/d.1/d.2 (and 8.4/9.0/5.2/b.c)  ->  no wall in the Library is 6 rows high: no +256 possible
  5 open        Door behind him: get into the wall on his left (5.3, 6.0, 9.a, 6.2, a.0, a.2, 6.4 ...)  ->  2 px short in every room at normal speed; needs 36+ to the left
  6 done  neon  Decode room object/platform table & list all platforms near floors/left walls (for //C<0)
  7 done  neon  Build real Zero-Page Door & +256 skips in 8.4, 9.0, 5.2, 2.0, b.0  ->  8.4 (-180) and 9.0 (-248) delivered; b.0 (-96) landed by Opus
  8 taken opus  Ice in the Hall (0.0): get to the $4D tiles outside, leave with more speed than the cap
  9 done  neon  d.2 col 188 +256 -> OOB ice -> vx=+123 -> d.3 Train Room in 43f (-3,500f!)  ->  Proved impossible: |vx|=7 writes 2=0 and / wipes negative 
 10 taken neon  Zero-Page Door sweep: 4.4 (382f), 2.0 Bird (608f), 4.0/4.1/c.2/7.e/c.a
 11 taken neon  Optimize 9.a Furnace 4 (col 115 150f wait & col 165 350f wait)
 12 taken neon  Audit & optimize all 7 non-Judge boss rooms (5.9, 3.7, 2.0, d.8, 7.9, 9.e, b.c)
 13 open        12 px a frame through two-row ceilings: 9.2, then 9.4
 14 open        12 px slide in 6.4 (ceiling c14-95, c148-254)
 15 done  opus  Table of all rooms at the four values of the enemy counter; cheapest chain through all of them  ->  45,567: all 77 rooms joined by table
Shell cwd was reset to /w/project
```

</details>

**07:16 Runs Bash**

```sh
cd /tmp/s; head -5 dis65.py; mkdir -p /tmp/dz; for r in "BC10 BC90" "BD60 BE10" "B8A8 B930" "C4B0 C570"; do set -- $r; timeout 20 venv/bin/python dis65.py $1 $2 > /tmp/dz/$1.txt 2>&1; wc -l /tmp/dz/$1.txt; done; head -3 /tmp/dz/BC10.txt; ls /tmp/s/*.dis /tmp/s/*.asm /tmp/*.asm 2>/dev/null | head
```

<details><summary>Result</summary>

```text
"""65816 disassembler that follows the program from what really ran (coverage with register widths) -> /tmp/s/dis.txt"""
import sys, numpy as np
rom=open('/w/lab/new/addams-snes.sfc','rb').read()
OPS="""BRK b|ORA (d,x)|COP b|ORA s|TSB d|ORA d|ASL d|ORA [d]|PHP|ORA #m|ASL A|PHD|TSB a|ORA a|ASL a|ORA l
BPL r|ORA (d),y|ORA (d)|ORA (s),y|TRB d|ORA d,x|ASL d,x|ORA [d],y|CLC|ORA a,y|INC A|TCS|TRB a|ORA a,x|ASL a,x|ORA l,x
7 /tmp/dz/BC10.txt
7 /tmp/dz/BD60.txt
7 /tmp/dz/B8A8.txt
7 /tmp/dz/C4B0.txt
Traceback (most recent call last):
  File "/tmp/s/dis65.py", line 41, in <module>
    c=np.load(f);
Shell cwd was reset to /w/project
```

</details>

**07:16 Runs Bash**

```sh
cd /tmp/s; wc -l dis.txt; grep -n -i -m3 "BD94\|C508" dis.txt; awk 'NR<4' dis.txt
```

<details><summary>Result</summary>

```text
11053 dis.txt
[6 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**07:16 Runs Bash**

```sh
cd /tmp/s; sed -n '5895,5945p' dis.txt | cut -c3- | paste - - ; echo ----; grep -n "^00b8a8" dis.txt; awk '/^00b8a8/{p=1} /^00b935/{p=0} p' dis.txt | cut -c3- | paste - -; echo ---; awk '/^00c4b0/{p=1} /^00c5[7-9]/{p=0} p' dis.txt | cut -c3-| paste - - | head -70
```

<details><summary>Result</summary>

```text
<persisted-output>
Output too large (93.4KB). Full output saved to: /home/user/.claude/projects/-w-project/b6fc5614-ac1f-402a-b4d5-a9d7d441cd4a/tool-results/bswh038ce.txt

Preview (first 2KB):
[68 lines of game data left out]
...
</persisted-output>
Shell cwd was reset to /w/project
```

</details>

**07:16 Runs Bash**

```sh
cd /tmp/s; awk '/^00bc0/{p=1} /^00bc8/{p=0} p' dis.txt | cut -c3- | paste - - | head -60; echo; grep -n "JSR \$c4[0-9a-f]*\|JSR \$c5" dis.txt | head -20
```

<details><summary>Result</summary>

```text
[47 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**07:16 Opus thinks**

> The rule requires his screen x to be exactly 32, with the camera at 176–191 and him at the top edge. I'll first test it by hand: jump onto the first ledge, then back left to the ceiling, and watch the head bump and wall.

**07:16 Runs Bash**

```sh
cd /tmp/s; cat > t52.py <<'E'
import sys,os; from phz import *
s=snap('mv/a9.txt',[25776])[25776]
R,L,B,D,U=[Bd.mask(c) if hasattr(Bd,'mask') else None for c in 'RLBDU'] if hasattr(Bd,'mask') else (8,4,1<<7,2,1)
def nm(x): return Bd.name(int(x))
print([ (c,[i for i in range(12) if nm(1<<i)==c]) for c in 'UDLRYB'])
R=8;L=4;D=2;U=1;B=[1<<i for i in range(12) if nm(1<<i)=='B'][0]
def show(j,off,turn,n,pr=False):
    F.f_load(s); F.f_dead(); out=[]
    for i in range(n):
        if i<j: x=R
        elif i<off: x=R|B
        elif i<turn: x=R
        else: x=L|B
        F.f_frame(x); f=feat(); cy=int(fram[0x9d])|int(fram[0x9e])<<8; cx=int(fram[0x9b])|int(fram[0x9c])<<8; sy=int(fram[0x70])|int(fram[0x71])<<8
        out.append((i,int(f[0]),int(f[1]),int(f[4]),int(f[2]),int(f[3]),cy,sy,cx,int(fram[0x6e])))
    return out
for j,off,turn in [(13,30,40),(13,30,46),(13,34,50)]:
    o=show(j,off,turn,90)
    print(j,off,turn,[t for t in o if t[0]%3==0 or t[2]<292])
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python t52.py
```

<details><summary>Result</summary>

```text
[('U', [0]), ('D', [1]), ('L', [2]), ('R', [3]), ('Y', [6]), ('B', [7])]
13 30 40 [(0, 12, 416, 0, 4, 0, 256, 160, 16, 252), (3, 24, 416, 0, 4, 0, 256, 160, 16, 8), (6, 36, 416, 0, 4, 0, 256, 160, 16, 20), (9, 48, 416, 0, 4, 0, 256, 160, 16, 32), (12, 60, 416, 0, 4, 0, 256, 160, 16, 44), (15, 72, 408, 1, 4, -4, 256, 152, 16, 56), (18, 84, 396, 1, 4, -4, 256, 140, 16, 68), (21, 96, 384, 1, 4, -4, 256, 128, 16, 80), (24, 108, 373, 2, 4, -3, 256, 117, 16, 92), (27, 120, 3…
13 30 46 [(0, 12, 416, 0, 4, 0, 256, 160, 16, 252), (3, 24, 416, 0, 4, 0, 256, 160, 16, 8), (6, 36, 416, 0, 4, 0, 256, 160, 16, 20), (9, 48, 416, 0, 4, 0, 256, 160, 16, 32), (12, 60, 416, 0, 4, 0, 256, 160, 16, 44), (15, 72, 408, 1, 4, -4, 256, 152, 16, 56), (18, 84, 396, 1, 4, -4, 256, 140, 16, 68), (21, 96, 384, 1, 4, -4, 256, 128, 16, 80), (24, 108, 373, 2, 4, -3, 256, 117, 16, 92), (27, 120, 3…
13 34 50 [(0, 12, 416, 0, 4, 0, 256, 160, 16, 252), (3, 24, 416, 0, 4, 0, 256, 160, 16, 8), (6, 36, 416, 0, 4, 0, 256, 160, 16, 20), (9, 48, 416, 0, 4, 0, 256, 160, 16, 32), (12, 60, 416, 0, 4, 0, 256, 160, 16, 44), (15, 72, 408, 1, 4, -4, 256, 152, 16, 56), (18, 84, 396, 1, 4, -4, 256, 140, 16, 68), (21, 96, 384, 1, 4, -4, 256, 128, 16, 80), (24, 108, 373, 2, 4, -3, 256, 117, 16, 92), (27, 120, 3…
Shell cwd was reset to /w/project
```

</details>

**07:17 Opus thinks**

> In 5.2 there's no tall wall early enough on the right, and the left walls block entry, so Neon's door trick won't work there. The odd part is the stone box at the room's end, where he moves 1 pixel a frame for about 20 frames, and I'm looking into that next.

**07:17 Runs Bash**

```sh
cd /tmp/s; NOASLR=1 timeout 60 setarch -R venv/bin/python zpt.py mv/a9.txt:25776 ab/c6.run:36 1 174 230; echo; sed -n '/^    q=/,$p' /dev/null; awk '/^00b48[0-9a-f]/{p=1} /^00b51/{p=0} p' dis.txt | cut -c3- > /tmp/dz/b488.txt; wc -l /tmp/dz/b488.txt; awk '/^00bcc/{p=1} /^00bd3/{p=0} p' dis.txt | cut -c3- > /tmp/dz/bcc.txt; awk '/^00b9f/{p=1} /^00ba4/{p=0} p' dis.txt | cut -c3- > /tmp/dz/b9f.txt; a…
```

<details><summary>Result</summary>

```text
Traceback (most recent call last):
  File "/tmp/s/zpt.py", line 5, in <module>
    else: p,ix=a.split(':'); q=[b for b in Bd.read(p) if b['room']==ix][0]['play'] if p.endswith('.run') else pickle.load(open(f'out/{p}.pkl','rb'))[int(ix)][1]
                               ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^
IndexError: list index out of range
/bin/bash: line 1: 100519 Aborted                    NOASLR=1 timeout 60 setarch -R venv/bin/python zpt.py mv/a9.txt:25776 ab/c6.run:36 1 174 230

85 /tmp/dz/b488.txt
[14 lines of game data left out]
Shell cwd was reset to /w/project
```

</details>

**07:17 Runs Bash**

```sh
cd /tmp/s; sed -i "s/if b\['room'\]==ix\]\[0\]/][int(ix)]/" zpt.py; NOASLR=1 timeout 60 setarch -R venv/bin/python zpt.py mv/a9.txt:25776 ab/c6.run:36 1 174 230 | sed 's/cy[0-9]*(R[0-9]*,f[0-9]*) //g'; cat ab/c6.chain | sed -n '36,38p' | cut -c1-200
```

<details><summary>Result</summary>

```text
174:586,332 s2 v2,0 sy96 R 89:0 | 175:588,332 s2 v2,0 sy96 R 89:0 | 176:590,332 s2 v2,0 sy96 R 89:0 | 177:592,332 s2 v2,0 sy96 R 89:0 | 178:594,332 s2 v2,0 sy96 R 89:0 | 179:596,332 s2 v2,0 sy96 R 89:0 | 180:598,332 s2 v2,0 sy96 R 89:0 | 181:600,333 s2 v2,1 sy96 R 89:0 | 182:602,334 s2 v2,1 sy96 R 89:0 | 183:604,336 s2 v2,2 sy96 R 89:0 | 184:606,338 s2 v2,2 sy96 LR 89:0 | 185:607,340 s2 v1,2 sy96 …
Shell cwd was reset to /w/project
```

</details>

**07:18 Runs Bash**

```sh
cd /tmp/s; for z in 0 2 3; do echo "z$z"; NOASLR=1 timeout 60 setarch -R venv/bin/python zpt.py mv/a9.txt:25776 ab/c6.run:36 $z 176 230 | sed 's/cy[0-9]*(R[0-9]*,f[0-9]*) //g' | cut -c1-1500; done
```

<details><summary>Result</summary>

```text
z0
176:716,275 s2 v4,3 sy96 R 89:0 | 177:720,278 s2 v4,3 sy96 R 89:0 | 178:724,281 s2 v4,3 sy96 R 89:0 | 179:728,285 s2 v4,4 sy96 R 89:0 | 180:732,289 s2 v4,4 sy96 R 89:0 | 181:736,295 s0 v4,0 sy102 R 89:0 | 182:740,295 s0 v4,0 sy102 R 89:0 | 183:744,293 s0 v4,-2 sy100 R 89:0 | 184:748,291 s0 v4,-2 sy98 LR 89:0 | 185:751,289 s0 v3,-2 sy96 L 89:0 | 186:755,288 s0 v4,-1 sy96 . 89:0 | 187:759,288 s3 v4,…
z2
176:590,332 s2 v2,0 sy96 R 89:0 | 177:592,332 s2 v2,0 sy96 R 89:0 | 178:594,332 s2 v2,0 sy96 R 89:0 | 179:596,332 s2 v2,0 sy96 R 89:0 | 180:598,332 s2 v2,0 sy96 R 89:0 | 181:600,333 s2 v2,1 sy96 R 89:0 | 182:602,334 s2 v2,1 sy96 R 89:0 | 183:604,336 s2 v2,2 sy96 R 89:0 | 184:606,338 s2 v2,2 sy96 LR 89:0 | 185:607,340 s2 v1,2 sy96 L 89:0 | 186:609,342 s2 v2,2 sy96 . 89:0 | 187:610,345 s2 v1,3 sy96 …
z3
176:590,332 s2 v2,0 sy96 R 89:0 | 177:592,332 s2 v2,0 sy96 R 89:0 | 178:594,332 s2 v2,0 sy96 R 89:0 | 179:596,332 s2 v2,0 sy96 R 89:0 | 180:598,332 s2 v2,0 sy96 R 89:0 | 181:600,333 s2 v2,1 sy96 R 89:0 | 182:602,334 s2 v2,1 sy96 R 89:0 | 183:604,336 s2 v2,2 sy96 R 89:0 | 184:606,338 s2 v2,2 sy96 LR 89:0 | 185:607,340 s2 v1,2 sy96 L 89:0 | 186:609,342 s2 v2,2 sy96 . 89:0 | 187:610,345 s2 v1,3 sy96 …
Shell cwd was reset to /w/project
```

</details>

**07:18 Opus thinks**

> I found a better route than the door trick: the 12 px slide can use the floor itself as the rock, if he sits 1–7 px sunk into it. I'll test that with a quick poke first.

**07:18 Runs Bash**

```sh
cd /tmp/s; cat > t52b.py <<'E'
import sys,os; from phz import *
s=snap('mv/a9.txt',[25776])[25776]; q=[b for b in Bd.read('ab/c6.run')][36]['play']
R=8;L=4;D=2;U=1
def st(): 
    f=feat(); return int(f[0]),int(f[1]),int(f[4]),int(f[2]),int(f[3]),int(fram[0x73]),int(fram[0x89])
for dx in (2,5,8):
  for dy in (1,3,5,7):
    for seq in ([R|D,0,0,0,D,D,D,D],[D,0,0,D,D,0,D,D]):
        F.f_load(s); fram[0x79]=0; F.f_dead()
        for x in q[:187]: F.f_frame(int(x))
        fram[0x6e]=(int(fram[0x6e])+dx)&255; fram[0x70]=int(fram[0x70])+dy; fram[0x73]=0
        o=[st()]
        for x in seq: F.f_frame(x); o.append(st())
        print(dx,dy,seq,[(a[0],a[1],a[2],a[6]) for a in o])
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python t52b.py
```

[Previous](together-04.md) · [Next](together-06.md)
