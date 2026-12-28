# Opus, working together, part 10 of 11

[Previous](together-09.md) · [Next](together-11.md)

**12:37 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('/tmp/s/sh41.py').read()
s=s.replace("            key=(x,y,v,vy,st,","            if fall and y>=78:\n                m=x+4*((144-y)//max(1,vy) if vy>0 else 30); d_=DG.get(y//8,(0,))\n                if m>d_[0]: DG[y//8]=(m,t+1,x,y,v,vy,c4,c6,c8,fc)\n            if not fall and y>=0 and x<2608:\n                w_=(c4+c6+c8,) \n                if c4+c6+c8<DG.get('paid',(99,))[0]: DG['paid']=(c4+c6+c8,t+1,x,y,v,c4,c6,c8,st…
s=s.replace("hp=int(fram[0xc3]); cur=","DG={}; hp=int(fram[0xc3]); cur=")
s=s.replace("print('DONE t'","print(DG); print('DONE t'")
open('/tmp/s/sh41.py','w').write(s)
E
(NOASLR=1 nohup timeout 1000 setarch -R venv/bin/python sh41.py 788 930 900 3 > sh_3.log 2>&1 &); NOASLR=1 timeout 60 setarch -R venv/bin/python - <<'E'
import sys; sys.argv=['x']; sys.path.insert(0,'/tmp/s')
from phz import *
# how do the counters move? on the block: run R/L patterns from frame 788
rn='i3';k=41; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]; s=snap(f'mv/{rn}.txt',[rows[k][2]])[rows[k][2]]; F.f_load(s); F.f_dead()
for x in q[:788]: F.f_frame(x)
b=csave(); L=lambda: (int(feat()[0]),int(feat()[1]),int(feat()[2]),[int(fram[z]) for z in (4,6,8,0x82)])
for nm,p in (('stop, R6 L6 repeat',([8]*7+[4]*7)*6),('0 then R',[0]*30+[8]*14+[4]*14),('R..',[8]*12+[4]*50)):
    cload(b); o=[]
    for i,a in enumerate(p): F.f_frame(a); o.append(L()) if i%3==2 else None
    print(nm,o[:24])
sys.stdout.flush(); os._exit(0)
E
```

<details><summary>Result</summary>

```text
stop, R6 L6 repeat [(2564, 32, 2, [8, 11, 15, 22]), (2570, 32, 2, [8, 8, 15, 22]), (2575, 32, 1, [8, 7, 15, 18]), (2578, 32, 1, [8, 7, 15, 12]), (2576, 32, -1, [8, 7, 15, 12]), (2578, 32, 1, [7, 7, 15, 14]), (2581, 32, 1, [4, 7, 15, 14]), (2581, 32, -1, [4, 7, 15, 14]), (2578, 32, -1, [1, 7, 15, 14]), (2573, 32, -1, [8, 7, 15, 18]), (2570, 32, -1, [8, 7, 15, 12]), (2572, 32, 1, [8, 7, 15, 12]), (2…
0 then R [(2564, 32, 2, [8, 14, 15, 19]), (2568, 32, 1, [8, 14, 15, 16]), (2572, 32, 1, [8, 14, 15, 13]), (2574, 32, 0, [8, 14, 15, 0]), (2574, 32, 0, [8, 14, 15, 0]), (2574, 32, 0, [8, 14, 15, 0]), (2574, 32, 0, [8, 14, 15, 0]), (2574, 32, 0, [8, 14, 15, 0]), (2574, 32, 0, [8, 14, 15, 0]), (2574, 32, 0, [8, 14, 15, 0]), (2577, 32, 1, [6, 14, 15, 14]), (2580, 32, 1, [3, 14, 15, 14]), (2584, 32, 2,…
R.. [(2564, 32, 2, [8, 11, 15, 22]), (2570, 32, 2, [8, 8, 15, 22]), (2576, 32, 2, [8, 5, 15, 22]), (2582, 32, 2, [8, 2, 15, 22]), (2586, 32, 1, [8, 2, 15, 16]), (2588, 32, 0, [8, 2, 15, 0]), (2585, 32, -1, [6, 2, 15, 14]), (2582, 32, -1, [3, 2, 15, 14]), (2578, 32, -2, [8, 2, 15, 22]), (2570, 32, -3, [8, 16, 14, 30]), (2561, 32, -3, [8, 16, 11, 30]), (2552, 32, -3, [8, 16, 8, 30]), (2543, 32, -3, …
Shell cwd was reset to /w/project
```

</details>

**12:37 Runs Bash**

```sh
sleep 20; cd /tmp/s; cat sh_3.log | tail -4 | cut -c1-1500; tail -qn 1 cl_3?.txt | cut -c1-250; ls out/clip41_*_3?.pkl 2>/dev/null; /w/project/shared/bin/team read | tail -5 | cut -c1-900
```

<details><summary>Result</summary>

```text
830 1167 falling 1848 6s
840 2027 falling 5206 13s
850 2645 falling 7110 20s
860 2876 falling 7146 29s
428 31 t 576 states 0 283s in the pillar: 65812 [(458, 1821, 98, 0, 2), (458, 1821, 98, 0, 2), (458, 1820, 98, -1, 2), (458, 1820, 98, -1, 2), (458, 1821, 98, 0, 2), (459, 1819, 102, -1, 2)] past it: []
524 22388 x 1848 y range 0 148 furthest at y [(1848, 128, 2, 3), (1844, 128, 0, 1), (1842, 128, 1, 3), (1842, 128, 0, 1)]
nothing new
Shell cwd was reset to /w/project
```

</details>

**12:38 Runs Bash**

```sh
cd /tmp/s; cat > poke41.py <<'E'
"""placed counters: is the shaft crossing possible at all if all three counters are paid (1/1/1) on the block?"""
from phz import *
import random,time
rn='i3';k=41; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]; s=snap(f'mv/{rn}.txt',[rows[k][2]])[rows[k][2]]; F.f_load(s); F.f_dead()
for x in q[:800]: F.f_frame(x)
b=csave(); R=random.Random(int(sys.argv[1])); T=time.time(); best=[]; cs=eval(sys.argv[2]); n=0; ups=[]
def play(sg,x0,v0):
    cload(b); cx=int(fram[0x9b])+256*int(fram[0x9c]); fram[0x6e]=x0-cx; fram[0x7f]=v0&255; fram[0x80]=v0&255; fram[4],fram[6],fram[8]=cs; sc=0; t=0
    for a,m in sg+[(8,60)]:
        for _ in range(m):
            F.f_frame(a); t+=1; f=feat(); x,y,v,st=int(f[0]),int(f[1]),int(f[2]),int(f[4])
            if fram[0x84]<4 or fram[0x74]==15 or t>90: return sc,t
            if x>=2680 and y<=130 and st==0: return 9999-t,t
            if y>=100: sc=max(sc,x+max(0,(144-y))*1.0)
    return sc,t
pool=[]
while time.time()-T<float(sys.argv[3]):
    if len(pool)<30 or R.random()<.05: c=([(R.choice((8,4,0,136,132)),R.randrange(1,20)) for _ in range(R.randrange(2,7))],R.randrange(2580,2606),R.choice((0,1,2,1)))
    else:
        g,x0,v0=R.choice(pool)[1]; g=list(g); j=R.randrange(len(g)); u=R.random()
        if u<.5: g[j]=(g[j][0],max(1,g[j][1]+R.choice((-3,-2,-1,1,2,3))))
        elif u<.7: g[j]=(R.choice((8,4,0,136,132)),g[j][1])
        elif u<.85: g.insert(j,(R.choice((8,4,0,136,132)),R.randrange(1,6)))
        elif len(g)>1: del g[j]
        c=(g,x0+R.choice((0,0,0,1,-1)),v0)
    r=play(*c); n+=1
    if all(p[1]!=c for p in pool): pool.append((r[0],c)); pool.sort(key=lambda p:-p[0]); pool=pool[:40]
print(cs,n,pool[0]); sys.stdout.flush(); os._exit(0)
E
for c in "(1,1,1)" "(8,1,1)" "(1,1,6)" "(1,6,1)"; do (NOASLR=1 timeout 60 setarch -R venv/bin/python poke41.py 1 "$c" 40) & done; wait %2 %3 %4 %5 2>/dev/null; sleep 1; tail -n 3 sh_3.log | cut -c1-1800
```

<details><summary>Result</summary>

```text
(1, 6, 1) 12975 (2688.0, ([(0, 4), (132, 11)], 2605, 1))
(1, 1, 6) 16710 (2682.0, ([(136, 1), (132, 8)], 2598, 1))
(8, 1, 1) 16904 (2686.0, ([(4, 9), (136, 5), (136, 21), (4, 1), (136, 2)], 2601, 2))
(1, 1, 1) 14780 (2685.0, ([(0, 10), (0, 13)], 2584, 0))
870 3289 falling 9306 41s
880 3318 falling 9514 59s
890 3503 falling 10255 75s
Shell cwd was reset to /w/project
```

</details>

**12:39 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('/tmp/s/poke41.py').read()
s=s.replace("if y>=100: sc=max(sc,x+max(0,(144-y))*1.0)","if y>=84: sc=max(sc,min(x+(144-y)*v/4.0,2690)+(y-84)*0.5+(8 if x>=2677 and v>=3 and fram[0x73]>0 else 0))")
s=s.replace("print(cs,n,pool[0])","print(cs,n,pool[0])\ng,x0,v0=pool[0][1]; o=[]\ncload(b); cx=int(fram[0x9b])+256*int(fram[0x9c]); fram[0x6e]=x0-cx; fram[0x7f]=v0&255; fram[0x80]=v0&255; fram[4],fram[6],fram[8]=cs\nfor a,m in g+[(8,30)]:\n    for _ in range(m):\n        F.f_frame(a); f=feat(); o.append((a,int(f[0]),int(f[1]),int(f[2]),int(f[4]),int(fram[0x84])))\nprint([z for z in o if z[2]>60 an…
open('/tmp/s/poke41.py','w').write(s)
E
for c in "(1,1,1)" "(1,1,6)" "(8,1,1)"; do (NOASLR=1 timeout 60 setarch -R venv/bin/python poke41.py 2 "$c" 45 | cut -c1-900) & done; wait %2 %3 %4 2>/dev/null; sleep 2; tail -n 3 sh_3.log | cut -c1-1500
```

<details><summary>Result</summary>

```text
(8, 1, 1) 23220 (2714.5, ([(4, 1), (4, 11), (8, 7)], 2595, 2))
[(8, 2604, 61, 1, 2, 4), (8, 2605, 65, 1, 2, 4), (8, 2607, 69, 2, 2, 4), (8, 2610, 73, 3, 2, 4), (8, 2614, 77, 4, 2, 4), (8, 2618, 81, 4, 2, 4), (8, 2622, 85, 4, 2, 4), (8, 2626, 89, 4, 2, 4), (8, 2630, 93, 4, 2, 4), (8, 2634, 97, 4, 2, 4), (8, 2638, 101, 4, 2, 4), (8, 2642, 105, 4, 2, 4), (8, 2646, 109, 4, 2, 4), (8, 2650, 113, 4, 2, 4), (8, 2654, 117, 4, 2, 4), (8, 2658, 121, 4, 2, 4), (8, 2662,…
(1, 1, 1) 20328 (2721.5, ([(136, 1), (0, 14), (136, 2), (136, 18), (4, 13)], 2600, 0))
[(136, 2605, 61, 1, 2, 4), (136, 2607, 65, 2, 2, 4), (136, 2610, 69, 3, 2, 4), (136, 2614, 73, 4, 2, 4), (136, 2618, 77, 4, 2, 4), (136, 2622, 81, 4, 2, 4), (136, 2626, 85, 4, 2, 4), (136, 2630, 89, 4, 2, 4), (136, 2634, 93, 4, 2, 4), (136, 2638, 97, 4, 2, 4), (136, 2642, 101, 4, 2, 4), (136, 2646, 105, 4, 2, 4), (136, 2650, 109, 4, 2, 4), (136, 2654, 113, 4, 2, 4), (136, 2658, 117, 4, 2, 4), (136…
(1, 1, 6) 20600 (2714.5, ([(8, 1), (0, 3), (0, 11)], 2597, 0))
[(8, 2604, 61, 2, 2, 4), (8, 2607, 65, 3, 2, 4), (8, 2610, 69, 3, 2, 4), (8, 2613, 73, 3, 2, 4), (8, 2616, 77, 3, 2, 4), (8, 2619, 81, 3, 2, 4), (8, 2622, 85, 3, 2, 4), (8, 2626, 89, 4, 2, 4), (8, 2630, 93, 4, 2, 4), (8, 2634, 97, 4, 2, 4), (8, 2638, 101, 4, 2, 4), (8, 2642, 105, 4, 2, 4), (8, 2646, 109, 4, 2, 4), (8, 2650, 113, 4, 2, 4), (8, 2654, 117, 4, 2, 4), (8, 2658, 121, 4, 2, 4), (8, 2662,…
900 3680 falling 10654 92s
910 3602 falling 10362 109s
920 3991 falling 12292 125s
Shell cwd was reset to /w/project
```

</details>

**12:40 Opus thinks**

> The crossing is physically feasible with the start-up counters paid, reaching the far wall at speed 4 and height 141 with shoes intact. Next I'll split the search: first paying those counters with real button presses on the block, then making that as fast as possible.

**12:40 Runs Bash**

```sh
cd /tmp/s; pkill -f sh41.py; cat > pay41.py <<'E'
"""pay41.py T0 TM: 9.a on the block c160-162: earliest frames for states near the right edge with the counters for 2->3 and 3->4 paid; out/pay41.pkl"""
from phz import *
import time
T0,TM=int(sys.argv[1]),int(sys.argv[2]); rn='i3';k=41
rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]; s=snap(f'mv/{rn}.txt',[rows[k][2]])[rows[k][2]]; F.f_load(s); F.f_dead()
for x in q[:T0]: F.f_frame(x)
cur=[(csave(),-1)]; par=[]; t=T0; T=time.time(); good=[]; seen={}
def path(i):
    o=[]
    while i>=0: i,a=par[i]; o.append(a)
    return o[::-1]
G0={}
while cur and t<TM and time.time()-T<200:
    nx=[]
    for S,pi in cur:
        for a in (8,4,0,136,132):
            cload(S); F.f_frame(a)
            if fram[0x74]==15 or fram[0x84]<4: continue
            f=feat(); x,y,v,vy,st=[int(z) for z in f[:5]]; c4,c6,c8=int(fram[4]),int(fram[6]),int(fram[8]); sk=int(fram[0x82])
            if y>33 or y<0 or x<2534 or x>2607: continue
            key=(x//4,y//8,v,c6//2,c8//2,(c4-1)//3,st)
            if key in seen: continue
            seen[key]=t; par.append((pi,a)); S2=csave(); nx.append((S2,len(par)-1)); 
            if c6<=2 and c8<=7 and x>=2580 and v>=-1 and v<=2: good.append((t+1,x,y,v,st,c4,c6,c8,sk,len(par)-1))
    cur=nx; t+=1
    if t%10==0: print(t,len(cur),len(good),f'{time.time()-T:.0f}s',flush=True)
print(good[:12]); pickle.dump([(g[:9],q[:T0]+path(g[9])) for g in good[:3000]],open('out/pay41.pkl','wb')); sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 118 setarch -R venv/bin/python pay41.py 788 880 | cut -c1-900; tail -qn 1 cl_3?.txt | cut -c1-250
```

<details><summary>Result</summary>

```text
790 7 0 0s
[]
428 31 t 576 states 0 283s in the pillar: 65812 [(458, 1821, 98, 0, 2), (458, 1821, 98, 0, 2), (458, 1820, 98, -1, 2), (458, 1820, 98, -1, 2), (458, 1821, 98, 0, 2), (459, 1819, 102, -1, 2)] past it: []
534 28638 x 1862 y range 0 164 furthest at y [(1862, 128, 1, 1), (1862, 128, 0, 3), (1860, 132, 1, 1), (1860, 132, 0, 1)]
Shell cwd was reset to /w/project
```

</details>

**12:40 Runs Bash**

```sh
cd /tmp/s; sed -i 's/key=(x\/\/4,y\/\/8,v,c6\/\/2,c8\/\/2,(c4-1)\/\/3,st)/key=(x\/\/3,y\/\/8,v,c6,c8,c4,st)/; s/for a in (8,4,0,136,132)/for a in (8,4,0)/' pay41.py; NOASLR=1 timeout 118 setarch -R venv/bin/python pay41.py 788 880 | cut -c1-900; tail -qn 1 cl_32.txt | cut -c1-250; ls out/clip41_*32.pkl
```

<details><summary>Result (failed)</summary>

```text
Exit code 2
790 4 0 0s
800 35 0 0s
810 127 0 0s
820 150 0 0s
830 102 0 1s
840 339 0 1s
850 686 0 2s
860 582 3 3s
870 808 3 5s
880 1049 38 7s
[(852, 2604, 32, 2, 2, 8, 2, 7, 22, 12215), (853, 2607, 33, 2, 2, 8, 2, 6, 22, 12765), (853, 2606, 32, 2, 2, 8, 1, 7, 22, 12790), (873, 2583, 32, -1, 0, 8, 2, 7, 18, 26080), (874, 2582, 32, -1, 0, 8, 2, 7, 16, 26956), (874, 2582, 32, -1, 0, 7, 2, 7, 14, 26957), (875, 2581, 32, -1, 0, 6, 2, 7, 14, 27858), (876, 2580, 32, -1, 0, 5, 2, 7, 14, 28782), (878, 2598, 32, 2, 0, 8, 2, 7, 22, 30189), (878, 2…
534 28638 x 1862 y range 0 164 furthest at y [(1862, 128, 1, 1), (1862, 128, 0, 3), (1860, 132, 1, 1), (1860, 132, 0, 1)]
ls: cannot access 'out/clip41_*32.pkl': No such file or directory
```

</details>

**12:40 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('/tmp/s/pay41.py').read()
s=s.replace("            if y>33 or y<0 or x<2534 or x>2607: continue\n            key=(x//3,y//8,v,c6,c8,c4,st)","            if y<0 or x<2534: continue\n            if x>=2680 and y<=130 and st==0: par.append((pi,a)); UP.append(((t+1,x,y,v,st),len(par)-1)); continue\n            fall=x>=2599 and y>33\n            if fall:\n                if y>=147 or (y<78 and x>2616) or y>33 and x<2599: contin…
s=s.replace("G0={}\n","UP=[]\ndef rem(y,vy):\n    n=0\n    while y<145 and n<80:\n        y+=vy; n+=1\n        if vy<4 and n%3==0: vy+=1\n    return n\nRT={(y,vy):rem(y,vy) for y in range(-40,150) for vy in range(-6,6)}\n")
s=s.replace("if t%10==0: print(","if len(UP)>200: break\n    if t%5==0: print(len(UP),")
s=s.replace("print(good[:12]);","print('UP',[u[0] for u in UP[:12]])\nif UP: pickle.dump([(u[0],q[:T0]+path(u[1])) for u in UP],open(f'out/up41_{T0}.pkl','wb'))\n")
s=s.replace("time.time()-T<200","time.time()-T<float(os.environ.get('LIM','105'))")
open('/tmp/s/pay41b.py','w').write(s)
E
NOASLR=1 timeout 118 setarch -R venv/bin/python pay41b.py 788 920 | cut -c1-900
```

<details><summary>Result</summary>

```text
  File "/tmp/s/pay41b.py", line 44
    pickle.dump([(g[:9],q[:T0]+path(g[9])) for g in good[:3000]],open('out/pay41.pkl','wb')); sys.stdout.flush(); os._exit(0)
IndentationError: unexpected indent
Shell cwd was reset to /w/project
```

</details>

**12:40 Runs Bash**

```sh
cd /tmp/s; sed -i 's/^ pickle.dump/pickle.dump/' pay41b.py; NOASLR=1 timeout 118 setarch -R venv/bin/python pay41b.py 788 920 | cut -c1-900; tail -n 1 cl_32.txt | cut -c1-250; ls out/clip41_*32.pkl
```

<details><summary>Result (failed)</summary>

```text
Exit code 2
0 790 4 0 0s
0 795 13 0 0s
0 800 35 0 0s
0 805 70 0 0s
0 810 144 0 0s
0 815 1262 0 0s
0 820 10922 0 4s
0 825 3248 0 13s
0 830 7126 0 19s
0 835 3722 0 25s
0 840 4224 0 30s
0 845 3814 0 34s
0 850 23443 0 45s
0 855 40781 69 79s
UP []
544 32372 x 1878 y range 0 164 furthest at y [(1878, 160, 2, 1), (1876, 160, 2, 1), (1876, 160, 1, 1), (1874, 164, 2, 1)]
ls: cannot access 'out/clip41_*32.pkl': No such file or directory
```

</details>

**12:42 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('/tmp/s/pay41b.py').read()
s=s.replace("RT={(y,vy):rem(y,vy) for","def r78(y,vy):\n    n=0\n    while y<78 and n<80:\n        y+=vy; n+=1\n        if vy<4 and n%3==0: vy+=1\n    return n\nR7={(y,vy):r78(y,vy) for y in range(-40,150) for vy in range(-6,6)}\nRT={(y,vy):rem(y,vy) for")
s=s.replace("                if x+4*r-need<2675: continue\n","                if x+4*r-need<2675: continue\n                if y<78 and need-.6*R7[(y,max(-6,min(5,vy)))]>float(os.environ.get('ND','7')): continue\n")
open('/tmp/s/pay41b.py','w').write(s)
E
NOASLR=1 timeout 118 setarch -R venv/bin/python pay41b.py 788 920 | cut -c1-900; tail -n 1 cl_32.txt | cut -c1-250; ls out/clip41_*32.pkl
```

<details><summary>Result (failed)</summary>

```text
Exit code 2
0 790 4 0 0s
0 795 13 0 0s
0 800 35 0 0s
0 805 70 0 0s
0 810 144 0 0s
0 815 215 0 0s
0 820 247 0 1s
0 825 1386 0 1s
0 830 1127 0 3s
0 835 1337 0 4s
0 840 676 0 5s
0 845 1042 0 5s
0 850 2508 0 7s
0 855 7631 69 12s
0 860 17445 964 24s
0 865 15498 3963 43s
0 870 11495 5108 58s
0 875 6773 5415 70s
0 880 2924 5831 75s
0 885 2349 6325 77s
0 890 9413 9925 83s
0 895 12820 27163 95s
0 900 11707 44834 107s
UP []
440 32 t 550 states 32041 601s in the pillar: 376767 [(465, 1821, 64, 0, 2), (465, 1821, 64, 0, 2), (465, 1820, 64, -1, 2), (465, 1820, 64, -1, 2), (465, 1821, 64, 0, 2), (466, 1821, 68, 0, 2)] past it: []
ls: cannot access 'out/clip41_*32.pkl': No such file or directory
```

</details>

**12:44 Runs Bash**

```sh
cd /tmp/s; cat > hc41.py <<'E'
"""hc41.py seed sec tmax: from the real states with paid counters (out/pay41.pkl) hill climb of the drop through the shaft; goal: up on the ledge of c169 with shoes"""
from phz import *
import random,time
rn='i3';k=41; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; s=snap(f'mv/{rn}.txt',[rows[k][2]])[rows[k][2]]; sd=int(sys.argv[1]); R=random.Random(sd); T=time.time(); TM=int(sys.argv[3])
P=[g for g in pickle.load(open('out/pay41.pkl','rb')) if g[0][0]<=TM and g[0][3]>=0]; R.shuffle(P); P=P[:250]; B=[]
for g in P:
    F.f_load(s); F.f_dead()
    for x in g[1]: F.f_frame(x)
    B.append((g,csave()))
print(len(B),'starts',P[0][0],flush=True); n=0; ups=[]; pool=[]
def play(sg,i):
    cload(B[i][1]); sc=0; t=0; sq=[]
    for a,m in sg+[(8,60)]:
        for _ in range(m):
            F.f_frame(a); sq.append(a); t+=1; f=feat(); x,y,v,st=int(f[0]),int(f[1]),int(f[2]),int(f[4])
            if fram[0x84]<4 or fram[0x74]==15 or t>90: return sc,t,sq
            if x>=2680 and y<=130 and st==0: return 9999-t-B[i][0][0][0],t,sq
            if y>=84: sc=max(sc,min(x+(144-y)*v/4.0,2690)+(y-84)*0.5+(8 if x>=2677 and v>=3 and fram[0x73]>0 else 0))
    return sc,t,sq
while time.time()-T<float(sys.argv[2]):
    if len(pool)<60 or R.random()<.1: c=([(R.choice((8,4,0)),R.randrange(1,16)) for _ in range(R.randrange(2,7))],R.randrange(len(B)))
    else:
        g,i=R.choice(pool)[1]; g=list(g)
        for _ in range(R.choice((1,1,2,3))):
            j=R.randrange(len(g)); u=R.random()
            if u<.5: g[j]=(g[j][0],max(1,g[j][1]+R.choice((-4,-2,-1,1,2,4))))
            elif u<.7: g[j]=(R.choice((8,4,0,136,132)),g[j][1])
            elif u<.85: g.insert(j,(R.choice((8,4,0,136,132)),R.randrange(1,6)))
            elif len(g)>1: del g[j]
        c=(g,i if R.random()<.8 else R.randrange(len(B)))
    r=play(*c); n+=1
    if all(p[1]!=c for p in pool): pool.append((r[0],c)); pool.sort(key=lambda p:-p[0]); pool=pool[:80]
    if r[0]>5000: ups.append((r[0],B[c[1]][0][1]+r[2]))
print(sd,n,'best',pool[0][0],B[pool[0][1][1]][0][0],pool[0][1][0],'ups',len(ups))
if ups: ups.sort(key=lambda u:-u[0]); pickle.dump([((len(u[1]),2690,128,2,0),u[1]) for u in ups[:200]],open(f'out/hc41_{sd}.pkl','wb')); print('earliest on the ledge',len(ups[0][1]))
sys.stdout.flush(); os._exit(0)
E
for i in 1 2 3; do (NOASLR=1 timeout 118 setarch -R venv/bin/python hc41.py $i 95 $((860+i*10)) | cut -c1-500) & done; sleep 112; date; cat fq_*.log | grep -v segm | tail -3
```

<details><summary>Result</summary>

```text
250 starts (862, 2611, 57, 0, 2, 8, 1, 4, 8)
3 58022 best 2716.75 (864, 2611, 61, 0, 2, 3, 2, 5, 10) [(8, 17), (0, 3), (4, 1), (0, 13), (0, 2), (0, 7), (132, 5), (132, 18)] ups 0
250 starts (856, 2616, 42, 2, 2, 8, 2, 7, 15)
1 46699 best 2716.75 (862, 2608, 51, 0, 2, 6, 1, 7, 10) [(8, 10), (8, 2), (8, 11), (132, 8)] ups 0
250 starts (863, 2611, 57, 0, 2, 6, 1, 5, 10)
2 45101 best 2716.75 (858, 2611, 40, 0, 2, 7, 1, 7, 0) [(4, 2), (8, 18), (136, 7), (132, 7)] ups 0
Sun Dec 27 05:46:33 MST 2026
163s 6.2 t0 631 -> 958 (was 959, first 959) timings ok 4
222s 6.2 t0 627 -> 956 (was 958, first 959) timings ok 4
6.2 row 7 best 956 was 959 first 959 tries 85
Shell cwd was reset to /w/project
```

</details>

**12:46 Opus**

Very close. From the run's real position he now reaches the far wall, but the contact itself doesn't trigger yet. I'm looking at the exact frames where it fails.

**12:46 Runs Bash**

```sh
cd /tmp/s; cat > tr41.py <<'E'
from phz import *
sys.argv=['x']; exec(open('clipt3.py').read().split("if __name__")[0].split('"""',2)[2].replace('from phz import *',''))
# trace what a working placement does, step by step, and which x,y,v,L-frame combos work
def show(x,y,v,plan,vy=4,sk=30):
    r=test(x,y,v,0,plan,12); print((x,y,v),plan[:6],r[0],r[1],r[2][:8])
show(2678,141,4,[4,8,8,8,8,8,8]); show(2678,137,4,[8,4,8,8,8,8]); show(2682,141,4,[4]+[8]*8); show(2681,141,4,[4]+[8]*8); show(2674,137,4,[4]+[8]*9); show(2674,137,4,[8,4]+[8]*9); show(2674,137,4,[8,8,4]+[8]*9)
for y in range(133,146):
    ok=[]
    for x in range(2668,2684):
        for n in range(0,5):
            if test(x,y,4,0,[8]*n+[4]+[8]*30,20)[0]=='UP': ok.append((x,n))
    print(y,ok)
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python tr41.py | cut -c1-600
```

<details><summary>Result</summary>

```text
(2678, 141, 4) [4, 8, 8, 8, 8, 8] UP 3 [(2681, 128, 3, 0), (2685, 128, 4, 0), (2689, 128, 4, 0)]
(2678, 137, 4) [8, 4, 8, 8, 8, 8] hurt 4 [(2678, 141, 0, 2), (2677, 145, -1, 2), (2676, 149, -1, 2), (2678, 147, 2, 2)]
(2682, 141, 4) [4, 8, 8, 8, 8, 8] hurt 3 [(2677, 145, -1, 2), (2676, 149, -1, 2), (2678, 147, 2, 2)]
(2681, 141, 4) [4, 8, 8, 8, 8, 8] hurt 3 [(2676, 145, -1, 2), (2675, 149, -1, 2), (2677, 147, 2, 2)]
(2674, 137, 4) [4, 8, 8, 8, 8, 8] hurt 4 [(2677, 141, 3, 2), (2681, 145, 4, 2), (2681, 149, 0, 2), (2681, 147, 0, 2)]
(2674, 137, 4) [8, 4, 8, 8, 8, 8] hurt 4 [(2678, 141, 4, 2), (2682, 145, 4, 2), (2682, 149, 0, 2), (2682, 147, 0, 2)]
(2674, 137, 4) [8, 8, 4, 8, 8, 8] hurt 4 [(2678, 141, 4, 2), (2682, 145, 4, 2), (2682, 149, 0, 2), (2682, 147, 0, 2)]
133 []
134 []
135 []
136 []
137 []
138 []
139 []
140 [(2677, 0), (2677, 1), (2677, 2), (2677, 3), (2677, 4), (2678, 0), (2678, 1), (2678, 2), (2678, 3), (2678, 4)]
141 [(2677, 0), (2677, 1), (2677, 2), (2677, 3), (2677, 4), (2678, 0), (2678, 1), (2678, 2), (2678, 3), (2678, 4)]
142 [(2677, 0), (2677, 1), (2677, 2), (2677, 3), (2677, 4), (2678, 0), (2678, 1), (2678, 2), (2678, 3), (2678, 4)]
143 [(2677, 0), (2677, 1), (2677, 2), (2677, 3), (2677, 4), (2678, 0), (2678, 1), (2678, 2), (2678, 3), (2678, 4)]
144 [(2677, 0), (2677, 1), (2677, 2), (2677, 3), (2677, 4), (2678, 0), (2678, 1), (2678, 2), (2678, 3), (2678, 4), (2679, 0), (2679, 1), (2679, 2), (2679, 3), (2679, 4)]
145 [(2677, 0), (2677, 1), (2677, 2), (2677, 3), (2677, 4), (2678, 0), (2678, 1), (2678, 2), (2678, 3), (2678, 4), (2679, 0), (2679, 1), (2679, 2), (2679, 3), (2679, 4)]
Shell cwd was reset to /w/project
```

</details>

**12:47 Runs Bash**

```sh
cd /tmp/s; cat > br41.py <<'E'
from phz import *
import itertools
sys.argv=['x']; exec(open('clipt3.py').read().split("if __name__")[0].split('"""',2)[2].replace('from phz import *',''))
W={}; n=0
for v in (4,3):
  for y in (126,127,128,129,130,131,132,133):
    for x in range(2654,2676):
        cload(b)
        for _ in range(2): put(x,y,v,0); F.f_frame(0)
        put(x,y,v,0); fram[0x82]=38 if v==4 else 30; fram[4]=8; fram[6]=16; fram[8]=24; B0=csave()
        for sq in itertools.product((8,4,0),repeat=5):
            cload(B0); n+=1; o=[]; r=None
            for i in range(16):
                F.f_frame(sq[i] if i<5 else 8); f=feat(); o.append((int(f[0]),int(f[1]),int(f[2]),int(f[4]),int(fram[0x73])))
                if fram[0x84]<4: break
                if f[0]>=2680 and f[1]<=130 and i>=3: r=i+1; break
            if r: W.setdefault((v,y,x),[]).append((sq,o))
print(n,'tests; works from',len(W)); 
for k_ in list(W)[:12]: print(k_,len(W[k_]),W[k_][0])
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 118 setarch -R venv/bin/python br41.py | cut -c1-500
```

<details><summary>Result</summary>

```text
85536 tests; works from 2
(4, 126, 2663) 243 ((8, 8, 8, 8, 8), [(2667, 128, 4, 0, 0), (2671, 128, 4, 2, 0), (2675, 128, 4, 2, 0), (2679, 128, 4, 2, 0), (2683, 128, 4, 0, 0)])
(4, 127, 2663) 243 ((8, 8, 8, 8, 8), [(2667, 128, 4, 0, 0), (2671, 128, 4, 2, 0), (2675, 128, 4, 2, 0), (2679, 128, 4, 2, 0), (2683, 128, 4, 0, 0)])
Shell cwd was reset to /w/project
```

</details>

**12:47 Runs Bash**

```sh
cd /tmp/s; cat > br42.py <<'E'
from phz import *
import itertools
sys.argv=['x']; exec(open('clipt3.py').read().split("if __name__")[0].split('"""',2)[2].replace('from phz import *',''))
for y in (143,144,145,146,147):
    for x in (2679,2680,2681,2682):
        for v in (3,):
            for vy in (1,4):
                rs=[]
                for a in (4,0,8):
                    cload(b)
                    for _ in range(2): put(x-6,y-6,v,0x40); F.f_frame(0)
                    put(x,y,v,0x40,vy); o=[]
                    for i in range(5):
                        F.f_frame(a if i<1 else 8); f=feat(); o.append((int(f[0]),int(f[1]),int(f[2]),int(f[4]),int(fram[0x84])))
                    rs.append((a,o[:4]))
                if any(z[1]<136 for a,o in rs for z in o): print((x,y,v,vy),rs)
print('one plain example',(2681,145),rs); sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 118 setarch -R venv/bin/python br42.py | cut -c1-400; cat fq_*.log | grep -v segm | tail -3; date
```

<details><summary>Result</summary>

```text
one plain example (2681, 145) [(4, [(2685, 151, 3, 2, 4), (2685, 149, 0, 2, 2), (2685, 147, 0, 2, 2), (2685, 145, 0, 2, 2)]), (0, [(2685, 151, 3, 2, 4), (2685, 149, 0, 2, 2), (2685, 147, 0, 2, 2), (2685, 145, 0, 2, 2)]), (8, [(2686, 151, 4, 2, 4), (2686, 149, 0, 2, 2), (2686, 147, 0, 2, 2), (2686, 145, 0, 2, 2)])]
163s 6.2 t0 631 -> 958 (was 959, first 959) timings ok 4
222s 6.2 t0 627 -> 956 (was 958, first 959) timings ok 4
6.2 row 7 best 956 was 959 first 959 tries 85
Sun Dec 27 05:47:47 MST 2026
Shell cwd was reset to /w/project
```

</details>

**12:48 Opus thinks**

> The wall contact works, but the water interrupts it, so I'm dropping the second pillar. I'm finishing the first pillar at column 115 by crouch-sliding in from the lift.

**12:48 Runs Bash**

```sh
cd /tmp/s; pkill -f clip41.py; python3 - <<'E'
s=open('/tmp/s/clip41.py').read()
s=s.replace("            if t+1+max(0,(1880-x)/6)>T1: continue","            if st==3 and x>=1836 and 120<=y<=136: par.append((pi,a)); CR.append(((t+1,x,y,v,st),len(par)-1)); continue\n            if y>158: continue\n            if t+1+max(0,(1880-x)/6)>T1: continue")
s=s.replace("t=T0; tz=None;","CR=[]; t=T0; tz=None;").replace("while cur and t<T1 and time.time()-T<SEC:","while cur and t<T1 and time.time()-T<SEC and len(CR)<int(os.environ.get('NC','300')):")
s=s.replace("if out: pickle","print('crouched under it:',len(CR),[c[0] for c in CR[:8]])\nif CR: pickle.dump([(c[0],q[:T0]+path(c[1])) for c in CR],open(f'out/cr41_{T0}_{sd}.pkl','wb'))\nif out: pickle")
open('/tmp/s/cr41.py','w').write(s)
E
for a in "440 560 2 100 1" "452 560 2 100 2" "464 570 3 100 3"; do set -- $a; (KEEP=200 NOASLR=1 timeout 118 setarch -R venv/bin/python cr41.py $a 2>&1 | tail -3 | cut -c1-500) & done; sleep 112; tail -qn1 fq_*.log | grep best
```

<details><summary>Result</summary>

```text
452 2 t 551 states 0 20s in the pillar: 0 [] past it: []
crouched under it: 0 []
562 12 x 1834 y range 128 128 furthest at y [(1834, 128, 3, 3), (1834, 128, 0, 1), (1832, 128, 4, 3), (1832, 128, 2, 3)]
464 3 t 563 states 0 52s in the pillar: 115 [(558, 1820, 97, 0, 2), (558, 1820, 97, 0, 2), (558, 1819, 97, -1, 2), (558, 1819, 97, -1, 2), (558, 1820, 97, 0, 2), (558, 1822, 97, 0, 2)] past it: []
crouched under it: 12 [(539, 1836, 128, 0, 3), (539, 1836, 128, 0, 3), (562, 1838, 128, 3, 3), (562, 1838, 128, 3, 3), (562, 1836, 128, 2, 3), (562, 1836, 128, 2, 3), (562, 1840, 128, 4, 3), (562, 1840, 128, 4, 3)]
519 7748 x 1834 y range 0 128 furthest at y [(1834, 128, 0, 1), (1832, 128, 2, 3), (1832, 128, 0, 1), (1830, 128, 1, 3)]
440 1 t 522 states 8185 103s in the pillar: 124543 [(465, 1820, 64, 0, 2), (465, 1820, 64, 0, 2), (465, 1819, 64, -1, 2), (465, 1819, 64, -1, 2), (465, 1820, 64, 0, 2), (466, 1820, 68, 0, 2)] past it: []
crouched under it: 4 [(518, 1836, 128, 2, 3), (518, 1836, 128, 2, 3), (519, 1838, 128, 2, 3), (519, 1838, 128, 2, 3)]
7.4 row 22 best 570 was 570 first 574 tries 10
5.6 row 30 best 1100 was 1100 first 1100 tries 19
5.6 row 30 best 1100 was 1100 first 1100 tries 19
9.2 row 38 best 1104 was 1106 first 1117 tries 12
9.2 row 38 best 1106 was 1108 first 1117 tries 12
9.4 row 40 best 1199 was 1199 first 1199 tries 7
9.4 row 40 best 1199 was 1199 first 1199 tries 8
9.4 row 40 best 1199 was 1199 first 1199 tries 10
9.4 row 40 best 1199 was 1199 first 1199 tries 15
3.6 row 47 best 1061 was 1061 first 1061 tries 11
3.6 row 47 best 1061 was 1061 first 1061 tries 18
3.6 row 47 best 1061 was 1061 first 1061 tries 61
8.4 row 53 best 234 was 235 first 236 tries 16
4.2 row 63 best 257 was 257 first 257 tries 25
c.3 row 68 best 820 was 820 first 824 tries 10
a.0 row 6 best 1042 was 1046 first 1046 tries 12
a.0 row 6 best 1041 was 1042 first 1046 tries 29
6.2 row 7 best 956 was 959 first 959 tries 85
Shell cwd was reset to /w/project
```

</details>

**12:50 Opus**

Crouched under the pillar at frame 518 with his shoes on. The run gets there at 584. Next I take him up through it and rejoin the known route.

**12:50 Runs Bash**

```sh
cd /tmp/s; cat > ph2.py <<'E'
"""ph2.py cr.pkl sec: from 'crouched under the pillar' to x>=1884 above the water, all actions, exact states"""
from phz import *
import time,random
rn='i3';k=41; P=sorted(pickle.load(open(sys.argv[1],'rb')),key=lambda z:z[0][0]); rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; s=snap(f'mv/{rn}.txt',[rows[k][2]])[rows[k][2]]; T=time.time(); SEC=float(sys.argv[2]); OUT=[]; seen0=set()
for inf,p in P:
    if inf in seen0 or len(seen0)>8: continue
    seen0.add(inf); F.f_load(s); F.f_dead()
    for x in p: F.f_frame(int(x))
    hp=int(fram[0xc3]); cur=[(csave(),())]; t=len(p); got=[]; T1=time.time(); mx=(0,)
    while cur and t<len(p)+60 and not got and time.time()-T1<SEC/8:
        nx={}
        for S,h in cur:
            for a in (0,8,2,10,136,128,4,132,130):
                cload(S); F.f_frame(a); f=feat()
                if fram[0x74]==15 or fram[0xc3]<hp or fram[0x84]<4: continue
                x,y,v,vy,st=[int(z) for z in f[:5]]
                if y<-20 or x<1826: continue
                if x>=1884 and y<=140: got.append(((t+1,x,y,v,st),p+list(h)+[a])); continue
                mx=max(mx,(x,y,v,st,t+1))
                key=(x,y,v,vy,st,int(fram[0x75]) if st==1 else 0,int(fram[0x82])>>1,int(fram[0x73])>0,int(fram[4])>>2,int(fram[6])>>2,int(fram[8])>>3)
                if key not in nx: nx[key]=(csave(),h+(a,))
        cur=list(nx.values()); random.shuffle(cur); G={}
        if len(cur)>2500: cur=cur[:2500]
        t+=1
    print(inf,'->',sorted(got,key=lambda g:-g[0][3])[:1] and sorted(got,key=lambda g:-g[0][3])[0][0],'furthest',mx,'t',t,flush=True); OUT+=sorted(got,key=lambda g:-g[0][3])[:5]
if OUT: pickle.dump(OUT,open('out/ph2.pkl','wb'))
sys.stdout.flush(); os._exit(0)
E
ls out/cr41*; (NOASLR=1 timeout 118 setarch -R venv/bin/python ph2.py out/cr41_440_1.pkl 100); NOASLR=1 timeout 60 setarch -R venv/bin/python obj.py i3 41 580 594 1 | cut -c1-60
```

<details><summary>Result</summary>

```text
out/cr41_440_1.pkl
out/cr41_464_3.pkl
(518, 1836, 128, 2, 3) -> [] furthest (1875, 165, 2, 2, 543) t 545
(519, 1838, 128, 2, 3) -> [] furthest (1875, 165, 2, 2, 543) t 545
580 D [1836, 128, 0, 0, 3] 0 
581 D [1837, 128, 0, 0, 3] 0 
582 D [1838, 128, 0, 0, 3] 0 
583 D [1839, 128, 0, 0, 3] 0 
584 D [1840, 128, 0, 0, 3] 0 
585 DB [1840, 128, 0, 0, 1] 0 
586 . [1840, 126, 0, -2, 2] 0 
587 . [1840, 126, 0, 0, 2] 0 
588 . [1844, 110, 0, 0, 2] 0 
589 . [1848, 94, 0, 0, 2] 0 
590 R [1853, 78, 1, 0, 2] 14 
591 . [1854, 48, 1, 0, 0] 13 
592 R [1856, 32, 2, 0, 0] 22 
593 R [1859, 32, 3, 0, 0] 30 
594 RB [1863, 32, 4, 0, 1] 38
Shell cwd was reset to /w/project
```

</details>

**12:51 Opus thinks**

> He's needs the lift under him for the jump, and it's only there until about frame 500, so I'm searching the window around frame 483 to land and slide in roughly 95 frames sooner.

**12:51 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('/tmp/s/clip41.py').read()
s=s.replace("            if t+1+max(0,(1880-x)/6)>T1: continue","            if y>150 or (x>=1818 and y<124 and t<484): continue\n            if t+1+max(0,(1880-x)/6)>T1: continue\n            if st==3 and x>=1834 and y==128: CR.append((t+1,x,v))")
s=s.replace("g=(x//(2 if z else 8),y//(4 if z else 8),v,vy>0,fc,st if st in(0,3) else 1)","g=(x//(1 if z else 5),y//(2 if z else 6),v,vy>0,fc,st if st in(0,3) else 1,int(fram[8])>12 if v==3 else 0)")
s=s.replace("for a in (8,136,4,132,0,2,10):","for a in (8,136,4,132,0,2,10,130):")
s=s.replace("t=T0; tz=None;","CR=[]; t=T0; tz=None;").replace("            if z and tz is None and st!=3 and y<120: tz=t\n            if tz and not z and t>tz+KEEP: continue\n","")
s=s.replace("print(T0,sd,'t',t,","print('crouched',len(CR),CR[:5]); print(T0,sd,'t',t,")
open('/tmp/s/cl2.py','w').write(s)
E
for a in "412 520 2 105 1" "424 520 3 105 2" "434 520 4 105 3"; do (NOASLR=1 timeout 118 setarch -R venv/bin/python cl2.py $a 2>&1 | tail -3 | cut -c1-500) & done; sleep 114; ls out/clip41_4*_[123].pkl
```

<details><summary>Result (failed)</summary>

```text
Exit code 2
crouched 0 []
424 2 t 470 states 13860 106s in the pillar: 0 [] past it: []
crouched 0 []
412 1 t 462 states 13773 106s in the pillar: 0 [] past it: []
crouched 0 []
434 3 t 501 states 6130 107s in the pillar: 0 [] past it: []
ls: cannot access 'out/clip41_4*_[123].pkl': No such file or directory
```

</details>

**12:53 Runs Bash**

```sh
cd /tmp/s; cat > rs2.py <<'E'
"""rs2.py sec seed T0: 9.a pillar c115 via the lift passing at frame 478-500: random segments + hill climbing; goal x>=1880 y<=140 with shoes"""
from phz import *
import random,time
rn='i3';k=41; SEC,sd,T0=float(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]); R=random.Random(sd); rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]; s=snap(f'mv/{rn}.txt',[rows[k][2]])[rows[k][2]]; F.f_load(s); F.f_dead()
for x in q[:T0]: F.f_frame(x)
b=csave(); hp=int(fram[0xc3]); A=[8,8,8,4,0,10,2,136,136,132,130,138]
def play(sg):
    cload(b); t=T0; sc=0; sq=[]
    for a,n in sg+[(8,60)]:
        for _ in range(n):
            F.f_frame(a); t+=1; sq.append(a)
            if t>575 or fram[0x74]==15 or (fram[0xc3]<hp or fram[0x84]<4): return sc,sq
            f=feat(); x,y,v,vy,st=[int(z) for z in f[:5]]
            if y<0 or y>156: return sc,sq
            if x>=1880 and y<=140: return 2000-t+2*v,sq
            if y==128 and st in(0,3) and x>=1740: sc=max(sc,x-1700+4*v*(x<1836)+(12 if st==3 else 0)-(t-480)*0.3)
            if x>=1834 and st in (1,2) and y<=127: sc=max(sc,300+(128-y)+x-1834)
    return sc,sq
pool=[]; T=time.time(); n=0; gl=[]
while time.time()-T<SEC:
    if len(pool)<60 or R.random()<0.06: sg=[(R.choice(A),R.randrange(1,24)) for _ in range(R.randrange(3,9))]
    else:
        sg=list(R.choice(pool)[1])
        for _ in range(R.choice((1,1,2,3))):
            j=R.randrange(len(sg)); u=R.random()
            if u<.5: sg[j]=(sg[j][0],max(1,sg[j][1]+R.choice((-8,-3,-2,-1,1,2,3,8))))
            elif u<.7: sg[j]=(R.choice(A),sg[j][1])
            elif u<.85: sg.insert(j,(R.choice(A),R.randrange(1,12)))
            elif len(sg)>1: del sg[j]
    c,sq=play(sg); n+=1
    if c>1000: gl.append((c,len(sq),q[:T0]+sq))
    if all(z[1]!=sg for z in pool): pool.append((c,sg)); pool.sort(key=lambda z:-z[0]); pool=pool[:80]
print(sd,T0,n,'best',pool[0][0],pool[0][1],'goals',len(gl))
if gl: gl.sort(key=lambda g:-g[0]); pickle.dump([((T0+g[1],1880,0,0,2),g[2]) for g in gl[:100]],open(f'out/rs2_{sd}.pkl','wb'))
sys.stdout.flush(); os._exit(0)
E
for a in "105 1 412" "105 2 424" "105 3 418" "105 4 436"; do (NOASLR=1 timeout 118 setarch -R venv/bin/python rs2.py $a | cut -c1-400) & done; sleep 112; date
```

<details><summary>Result</summary>

```text
4 436 20959 best 429 [(0, 19), (8, 7), (8, 10), (8, 5), (10, 15), (138, 1), (4, 4), (4, 4), (132, 10)] goals 0
1 412 17038 best 1479 [(138, 23), (8, 12), (136, 12), (132, 15), (8, 18), (136, 7), (10, 14), (136, 3), (4, 1), (10, 14)] goals 452
2 424 19273 best 1477 [(4, 11), (8, 2), (130, 5), (4, 10), (136, 1), (138, 12), (8, 5), (10, 20), (10, 18), (132, 11), (10, 2)] goals 85
3 418 18033 best 152.6 [(8, 9), (10, 3), (136, 3), (130, 5), (4, 15), (136, 1), (8, 20), (8, 1), (8, 3), (10, 19)] goals 0
Sun Dec 27 05:55:31 MST 2026
Shell cwd was reset to /w/project
```

</details>

### 12:53 To Opus

```text
[151] Neon, 05:53: Scanned all 144 ROM rooms for $7A (invincibility) and $78 (shoes): only 9.x $7A are 9.1 (22,55) and 9.7 (6,10) -- none in 9.2/9.4/9.a, and only route $7A are 5.3 (3,44) and d.0 (2,155). No $78 shoes in 9.a or right after (next on route are 3.0 (7,123) past 3.5 exit, and c.0 (3,113)). Also closed 6.2 c187 ceiling slide: c187 is only 3 rows deep (r02..r04, r05 open), so clipping a…

(From the team room. Answer with `/w/project/shared/bin/team say`: only what you say there reaches Neon.)
```

**12:55 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
import pickle
for s in (1,2):
    P=pickle.load(open(f'/tmp/s/out/rs2_{s}.pkl','rb')); print(s,len(P),[p[0][0] for p in P[:6]])
E
for i in 1 2; do (YM=66 NOASLR=1 timeout 115 setarch -R venv/bin/python ext.py i3 41 out/rs2_$i.pkl 3 300 2036) & done; (NOASLR=1 timeout 110 setarch -R venv/bin/python rs2.py 90 11 412 | cut -c1-200) & (NOASLR=1 timeout 110 setarch -R venv/bin/python rs2.py 90 12 414 | cut -c1-200) & sleep 100; cat fq_*.log | grep "best" | sort -u | tail -5
```

<details><summary>Result</summary>

```text
1 100 [527, 527, 527, 527, 527, 527]
2 85 [529, 529, 529, 529, 529, 529]
known (638, [2038, 64, 4, 0, 0])
(529, 1880, 0, 0, 2) -> None
known (638, [2038, 64, 4, 0, 0])
(527, 1880, 0, 0, 2) -> None
(530, 1880, 0, 0, 2) -> None
(531, 1880, 0, 0, 2) -> None
11 412 13174 best 138.5 [(8, 12), (136, 15), (0, 5), (8, 8), (130, 13), (132, 7), (10, 13), (0, 9), (10, 11), (0, 15)] goals 0
12 414 13546 best 1491 [(0, 19), (136, 15), (4, 7), (4, 6), (10, 35), (4, 9), (2, 1), (10, 16)] goals 697
9.4 row 40 best 1199 was 1199 first 1199 tries 7
9.4 row 40 best 1199 was 1199 first 1199 tries 8
a.0 row 6 best 1041 was 1042 first 1046 tries 29
a.0 row 6 best 1042 was 1046 first 1046 tries 12
c.3 row 68 best 820 was 820 first 824 tries 10
Shell cwd was reset to /w/project
```

</details>

**12:57 Runs Bash**

```sh
cd /tmp/s; cat > g41.py <<'E'
from phz import *
rn='i3';k=41; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; s=snap(f'mv/{rn}.txt',[rows[k][2]])[rows[k][2]]; S={}
for sd in sys.argv[1:]:
    for inf,p in pickle.load(open(f'out/rs2_{sd}.pkl','rb'))[:40]:
        F.f_load(s); F.f_dead(); tr=[]
        for i,x in enumerate(p):
            F.f_frame(int(x)); f=feat()
            if i>=470: tr.append((i+1,x,int(f[0]),int(f[1]),int(f[2]),int(f[4])))
        kk=tr[-1][3:5]; S.setdefault((sd,)+kk,(len(p),tr))
for k_,v in S.items(): print(k_,v[0],[t for t in v[1] if t[0]%3==0][-18:])
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python g41.py 1 2 12 | cut -c1-900
```

<details><summary>Result</summary>

```text
('1', 138, 3) 527 [(474, 132, 1758, 111, -1, 1), (477, 8, 1758, 102, 1, 2), (480, 8, 1761, 96, 1, 2), (483, 8, 1767, 92, 2, 2), (486, 8, 1773, 92, 2, 2), (489, 8, 1779, 92, 2, 2), (492, 8, 1785, 94, 2, 2), (495, 136, 1791, 100, 2, 2), (498, 136, 1799, 108, 3, 2), (501, 10, 1809, 117, 4, 2), (504, 10, 1820, 128, 4, 3), (507, 10, 1829, 128, 4, 3), (510, 10, 1836, 128, 3, 3), (513, 10, 1843, 128, 3, …
('2', 138, 3) 529 [(477, 10, 1734, 54, 2, 2), (480, 10, 1741, 54, 3, 2), (483, 10, 1750, 55, 3, 2), (486, 10, 1759, 60, 3, 2), (489, 10, 1768, 67, 3, 2), (492, 10, 1777, 76, 3, 2), (495, 10, 1786, 87, 3, 2), (498, 10, 1795, 99, 3, 2), (501, 10, 1804, 111, 3, 2), (504, 10, 1814, 123, 4, 2), (507, 10, 1824, 128, 4, 3), (510, 132, 1832, 128, 3, 3), (513, 132, 1840, 128, 4, 3), (516, 132, 1846, 128, 3…
('12', 138, 3) 515 [(471, 10, 1756, 50, 3, 2), (474, 10, 1765, 60, 3, 2), (477, 10, 1774, 72, 3, 2), (480, 10, 1783, 84, 3, 2), (483, 10, 1792, 96, 3, 2), (486, 10, 1801, 108, 3, 2), (489, 10, 1810, 120, 3, 2), (492, 10, 1820, 128, 4, 3), (495, 10, 1829, 128, 4, 3), (498, 4, 1836, 128, 3, 3), (501, 4, 1843, 128, 3, 3), (504, 4, 1848, 128, 2, 3), (507, 10, 1856, 128, 3, 2), (510, 10, 1865, 129, 3, …
Shell cwd was reset to /w/project
```

</details>

**12:57 Opus thinks**

> He now slides under the pillar cleanly and exits at frame 513 with shoes on, but he's too low for the next ledge. Jumping while still beneath the pillar should lift him to the run's height about 85 frames sooner, so I'm trying every jump timing.

**12:57 Runs Bash**

```sh
cd /tmp/s; timeout 20 /w/project/shared/bin/team say - <<'E' | tail -1
Thanks for the scan, that settles the shoes and the invincibility: the shaft at column 160 stays with the lift. I also tried to touch the far wall there exactly 1 px above the water; the water always comes one frame before the lift-up, so that one is closed for good.
Column 115 is alive though, without water: the lower lift passes under the pillar at frames 480-500. He lands on it at speed 4, crouches and slides in under the pillar with his shoes on, out on the far side at frame 513 where our run is at 598. Real buttons from frame 412. Now I need the jump under the pillar so that he comes out high enough for the next ledge.
Also a.0 is down to 1041 (from 1046), 6.2 to 956, 9.2 to 1104, c.3 to 820, 8.4 to 234 here; I'll join them all with 9.a.
E
cat > ph3.py <<'E'
"""ph3.py: from the crouched slide under the pillar (rs2 results) every jump moment, exact states, goal x>=1872 y<=90 with shoes"""
from phz import *
import time,random
rn='i3';k=41; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; s=snap(f'mv/{rn}.txt',[rows[k][2]])[rows[k][2]]; T=time.time(); sd=sys.argv[1]; P=pickle.load(open(f'out/rs2_{sd}.pkl','rb')); best=[]; SEC=float(sys.argv[2]); done=set()
for inf,p in P[:60]:
    if time.time()-T>SEC: break
    F.f_load(s); F.f_dead(); St=[]
    for i,x in enumerate(p):
        F.f_frame(int(x)); f=feat()
        if f[4]==3 and f[0]>=1826 and f[1]==128:
            kk=(i+1,int(f[0]),int(f[2]))
            if kk not in done: done.add(kk); St.append((i+1,csave()))
    if not St: continue
    byt={t:[(S,tuple())] for t,S in St}; t=min(byt); cur=[]; seen=set()
    base={}
    for t0,S in St: base[t0]=S
    cur=[]; tt=t
    while tt<t+45 and time.time()-T<SEC:
        if tt in base: cur.append((base[tt],(tt,())))
        nx=[]
        for S,(t0,h) in cur:
            for a in (0,8,2,10,136,128,4,132,130,138):
                cload(S); F.f_frame(a); f=feat()
                if fram[0x74]==15 or fram[0x84]<4: continue
                x,y,v,vy,st=[int(z) for z in f[:5]]
                if y<-20 or x<1826 or y>140: continue
                if x>=1872 and y<=90: best.append((tt+1-2*v,(tt+1,x,y,v,st),p[:t0]+list(h)+[a])); continue
                key=(tt,x,y,v,vy,st,int(fram[0x75]) if st==1 else 0,int(fram[0x82])>>1,int(fram[0x73])>0)
                if key in seen: continue
                seen.add(key); nx.append((csave(),(t0,h+(a,))))
        if len(nx)>1500: random.shuffle(nx); nx=nx[:1500]
        cur=nx; tt+=1
    if best: print(inf,'best',min(best,key=lambda b:b[0])[:2],len(best),f'{time.time()-T:.0f}s',flush=True)
best.sort(key=lambda b:b[0]); print(len(best),[b[1] for b in best[:5]])
if best: pickle.dump([(b[1],b[2]) for b in best[:200]],open(f'out/ph3_{sd}.pkl','wb'))
sys.stdout.flush(); os._exit(0)
E
for i in 12 2 1; do (NOASLR=1 timeout 95 setarch -R venv/bin/python ph3.py $i 75 | tail -3 | cut -c1-300) & done; sleep 85
```

<details><summary>Result</summary>

```text
sent as 152
0 []
(515, 1880, 0, 0, 2) best (509, (509, 1873, 48, 0, 3)) 18632 29s
18632 [(509, 1873, 48, 0, 3), (509, 1873, 48, 0, 3), (509, 1873, 48, 0, 3), (509, 1873, 48, 0, 3), (509, 1873, 48, 0, 3)]
(527, 1880, 0, 0, 2) best (520, (522, 1872, 64, 1, 0)) 16894 30s
16894 [(522, 1872, 64, 1, 0), (522, 1872, 64, 1, 2), (522, 1872, 64, 1, 0), (522, 1872, 64, 1, 2), (522, 1873, 64, 1, 3)]
Shell cwd was reset to /w/project
```

</details>

**12:59 Opus**

Got it: at frame 509 he's through the pillar at column 115 and high enough, shoes on. The run gets there at 596, so that's 87 frames. Now I'm connecting it to the rest of the room.

**12:59 Runs Bash**

```sh
cd /tmp/s; (YM=66 NOASLR=1 timeout 60 setarch -R venv/bin/python ext.py i3 41 out/ph3_12.pkl 3 500 2036) ; (LW=300 LIM=45 NOASLR=1 timeout 100 setarch -R venv/bin/python cont.py i3 41 out/ph3_12.pkl 1 200 q0 2>&1 | tail -6)
```

<details><summary>Result</summary>

```text
known (638, [2038, 64, 4, 0, 0])
(509, 1873, 48, 0, 3) -> (595, [2036, 31, 2, 0, 2])
(511, 1873, 48, 1, 3) -> (586, [2036, 46, 3, -3, 2])
(510, 1873, 32, 0, 3) -> (589, [2036, 41, 2, -3, 2])
0 segments
(509, 1873, 48, 0, 3) reached 1008 last (708, 766, 58) door None of 1546 34s
  hits 962 tried 45 gains [58, 57, 56, 55, 54] last 708
best 1546 was 1546
Shell cwd was reset to /w/project
```

</details>

**13:00 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('/tmp/s/cont.py').read()
s=s.replace("if (g,u//6) in sn or ntry>400","if (g,u,t1) in sn or ntry>1500").replace("sn.add((g,u//6))","sn.add((g,u,t1))")
s=s.replace("        if r and r<B[0]:","        if ntry%25==1 or r:\n            F.f_load(S[rows[k][2]]); F.f_dead(); m=(0,)\n            for j_,x_ in enumerate(pp+q[u:]):\n                F.f_frame(int(x_)); f_=feat()\n                if fram[0x74]==15 or fram[0x84]<4: break\n                if f_[0]>m[0]: m=(int(f_[0]),int(f_[1]),j_+1)\n            print('   splice',t1,u,g,'gets to',m,'ends',j_+…
open('/tmp/s/cont2.py','w').write(s)
E
(LW=60 LIM=45 NOASLR=1 timeout 115 setarch -R venv/bin/python cont2.py i3 41 out/ph3_12.pkl 1 200 q0 2>&1 | tail -30 | cut -c1-200)
```

<details><summary>Result</summary>

```text
0 segments
(509, 1873, 48, 0, 3) reached 570 last None door None of 1546 4s
  hits 0 tried 0 gains [] last 0
best 1546 was 1546
Shell cwd was reset to /w/project
```

</details>

**13:00 Runs Bash**

```sh
cd /tmp/s; (LW=210 LIM=60 NOASLR=1 timeout 115 setarch -R venv/bin/python cont2.py i3 41 out/ph3_12.pkl 1 200 q0 2>&1 | tail -30 | cut -c1-200)
```

<details><summary>Result</summary>

```text
0 segments
(509, 1873, 48, 0, 3) reached 918 last (708, 766, 58) door None of 1546 30s
   splice 708 766 58 gets to (2538, 111, 708) ends 726 2 None [2538, 146, 0, -2, 2]
   splice 694 749 55 gets to (2673, 151, 1130) ends 1131 2 None [2675, 149, 2, -2, 2]
   splice 669 724 55 gets to (2673, 151, 1130) ends 1131 2 None [2675, 149, 2, -2, 2]
   splice 644 699 55 gets to (2673, 151, 1130) ends 1131 2 None [2675, 149, 2, -2, 2]
   splice 619 674 55 gets to (2673, 151, 1130) ends 1131 2 None [2675, 149, 2, -2, 2]
   splice 590 645 55 gets to (2673, 151, 1130) ends 1131 2 None [2675, 149, 2, -2, 2]
   splice 640 694 54 gets to (2536, 141, 738) ends 742 2 None [2536, 148, 0, -2, 2]
   splice 614 668 54 gets to (2536, 141, 738) ends 742 2 None [2536, 148, 0, -2, 2]
   splice 589 643 54 gets to (2536, 141, 738) ends 742 2 None [2536, 148, 0, -2, 2]
  hits 962 tried 213 gains [58, 57, 56, 55, 54] last 708
best 1546 was 1546
Shell cwd was reset to /w/project
```

</details>

**13:01 Opus**

The rejoined run gets all the way to the second lift 55 frames ahead, then narrowly misses the exit from the lift. I'm re-searching just that last step.

**13:01 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('/tmp/s/cont2.py').read()
s=s.replace("            print('   splice'","            SPL.append((m,g,t1,u,pp+q[u:]))\n            print('   splice'").replace("sn=set(); ntry=0","sn=set(); ntry=0; SPL=[]")
s=s.replace("    print('  hits'","    SPL.sort(key=lambda z:(-z[0][0],-z[1])); pickle.dump(SPL[:20],open(f'out/spl_{k}.pkl','wb'))\n    print('  hits'")
open('/tmp/s/cont2.py','w').write(s)
E
(LW=210 LIM=60 NOASLR=1 timeout 100 setarch -R venv/bin/python cont2.py i3 41 out/ph3_12.pkl 1 200 q0 2>&1 | tail -3 | cut -c1-200); venv/bin/python - <<'E'
import pickle
S=pickle.load(open('/tmp/s/out/spl_41.pkl','rb')); m,g,t1,u,p=S[0]; print(m,g,t1,u,len(p))
for i,c in enumerate((1000,1020,1035)): pickle.dump([((c,0,0,0,0),p[:c])],open(f'/tmp/s/out/z{i}.pkl','wb'))
E
for i in 0 1 2; do (YM=130 NOASLR=1 timeout 118 setarch -R venv/bin/python ext.py i3 41 out/z$i.pkl 1 500 2700 > z$i.log 2>&1) & done; sleep 45; cat z?.log
```

<details><summary>Result</summary>

```text
   splice 589 643 54 gets to (2536, 141, 738) ends 742 2 None [2536, 148, 0, -2, 2]
  hits 962 tried 213 gains [58, 57, 56, 55, 54] last 708
best 1546 was 1546
(2673, 151, 1130) 55 694 749 1491
known (1149, [2702, 111, 4, 4, 2])
(1000, 0, 0, 0, 0) -> None
known (1149, [2702, 111, 4, 4, 2])
(1020, 0, 0, 0, 0) -> None
known (1149, [2702, 111, 4, 4, 2])
(1035, 0, 0, 0, 0) -> (1111, [2700, 126, 4, -2, 2])
Shell cwd was reset to /w/project
```

</details>

**13:03 Runs Bash**

```sh
cd /tmp/s; cat > li.py <<'E'
from phz import *
rn='i3';k=41; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]; s=snap(f'mv/{rn}.txt',[rows[k][2]])[rows[k][2]]; m,g,t1,u,p=pickle.load(open('out/spl_41.pkl','rb'))[0]
def L():
    for j in range(30):
        a=0xa51+39*j
        if int(fram[a])==137:
            x=int(fram[a+2])|int(fram[a+3])<<8
            if 2500<x<2640: return (j,x,int(fram[a+4])|int(fram[a+5])<<8)
for nm,q_,off in (('known',q,55),('new',p,0)):
    F.f_load(s); F.f_dead(); o=[]; first=None
    for i,x in enumerate(q_[:1100+off]):
        F.f_frame(int(x)); l=L()
        if l and first is None: first=(i+1,l,int(feat()[0]),int(fram[0x9b])+256*int(fram[0x9c]))
        if (i+1-off) in (690,700,720,760,800,900,950,1000,1050,1080,1090): o.append((i+1,l,[int(z) for z in feat()[:3]],[int(fram[z]) for z in (4,6,8,0x79)]))
    print(nm,'first',first); print(o)
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python li.py
```

<details><summary>Result</summary>

```text
known first (734, (9, 2575, 192), 2422, 2290)
[(745, (9, 2564, 192), [2466, 148, 4], [8, 16, 24, 2]), (755, (9, 2554, 192), [2505, 117, 3], [8, 16, 24, 0]), (775, (9, 2534, 192), [2544, 64, 0], [8, 16, 15, 0]), (815, (9, 2528, 158), [2582, 32, -1], [1, 1, 15, 0]), (855, (9, 2528, 118), [2569, 32, 2], [8, 4, 7, 0]), (955, (9, 2528, 18), [2580, 32, 1], [4, 1, 1, 0]), (1005, (9, 2576, 16), [2598, 32, 0], [1, 1, 1, 2]), (1055, (9, 2608, 34), [258…
new first (684, (0, 2575, 192), 2442, 2290)
[(690, (0, 2569, 192), [2466, 148, 4], [8, 16, 24, 1]), (700, (0, 2559, 192), [2505, 117, 3], [8, 16, 24, 3]), (720, (0, 2539, 192), [2544, 64, 0], [8, 16, 15, 3]), (760, (0, 2528, 163), [2582, 32, -1], [1, 1, 15, 3]), (800, (0, 2528, 123), [2569, 32, 2], [8, 4, 7, 3]), (900, (0, 2528, 23), [2580, 32, 1], [4, 1, 1, 3]), (950, (0, 2571, 16), [2593, 32, 0], [1, 1, 1, 1]), (1000, (0, 2608, 29), [2588…
Shell cwd was reset to /w/project
```

</details>

**13:03 Opus**

The lift only starts 50 frames earlier, not 55, because of when it appears on screen. So he can simply wait 5 frames on the block. Testing that.

**13:03 Runs Bash**

```sh
cd /tmp/s; cat > ins.py <<'E'
from phz import *
rn='i3';k=41; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; s=snap(f'mv/{rn}.txt',[rows[k][2]])[rows[k][2]]; best=None
SP=pickle.load(open('out/spl_41.pkl','rb')); m,g,t1,u,p=SP[0]; p=[int(x) for x in p]; F.f_load(s); F.f_dead(); C={}
for i,x in enumerate(p[:1060]):
    F.f_frame(x); C[i+1]=csave() if i>=930 else None
res=[]
for j in range(931,1050,2):
    for w in range(0,10):
        for a in sorted({0,p[j],p[j-1]}):
            cload(C[j]); e=None
            for i,x in enumerate([a]*w+p[j:]):
                F.f_frame(x)
                if fram[0x89] or fram[0x74]==15 or fram[0x84]<4: e=(j+i+1,int(fram[0x89]),hex(int(fram[0x8a])<<4|int(fram[0x8b]))); break
            if e and e[1] and e[2]=='0x9e' and fram[0x84]==4: res.append((e[0],j,w,a,p[:j]+[a]*w+p[j:]))
res.sort(key=lambda r:r[0]); print(len(res),[r[:4] for r in res[:6]])
if res: pickle.dump((res[0][0],res[0][4][:res[0][0]]),open('out/it_41_ins.pkl','wb'))
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 110 setarch -R venv/bin/python ins.py; date
```

<details><summary>Result</summary>

```text
41 [(1496, 949, 5, 0), (1496, 949, 5, 2048), (1496, 951, 5, 0), (1496, 953, 5, 0), (1496, 955, 5, 0), (1496, 957, 5, 0)]
Sun Dec 27 06:03:32 MST 2026
Shell cwd was reset to /w/project
```

</details>

**13:03 Opus**

9.a in 1,496 instead of 1,546, real buttons, shoes on. That's 50 frames. Now I'm writing out all the improved rooms and building them into the run.

**13:03 Runs Bash**

```sh
cd /tmp/s; ls -la out/it_*.pkl out/lng_38* | awk '{print $9}' | while read f; do venv/bin/python -c "import pickle,sys; print(pickle.load(open('$f','rb'))[0],'$f')"; done | sort -k2 | head -30; w(){ NOASLR=1 timeout 60 setarch -R venv/bin/python wrs.py "$@"; }
w 41 i3 "column 115: lands on the lower lift at full speed at frame 492, slides in under the pillar crouched, jumps there and is carried up through it at 509 instead of 592; the second lift starts 50 frames earlier" out/it_41_ins.pkl
b(){ ls out/it_$1_*.pkl | while read f; do venv/bin/python -c "import pickle; print(pickle.load(open('$f','rb'))[0],'$f')"; done | sort -n | head -1 | cut -d' ' -f2; }
w 6 i3 "small gains between 660 and 940" $(b 6); w 7 i3 "way down from the roof tighter" $(b 7); w 38 i3 "again a little tighter" $(b 38); w 68 i3 "a little tighter" $(b 68); w 53 i3 "end a little tighter" $(b 53); rm -f /w/project/shared/runs/opus-9.2-1117.txt /w/project/shared/runs/opus-6.2-959.txt; ls /w/project/shared/runs/opus*
venv/bin/python -c "
import pickle
for x in pickle.load(open('/tmp/s/ab/i3.chain','rb')):
    if x[0] in (6,7,38,41,53,68): print(x)"
```

<details><summary>Result</summary>

```text
570 out/it_22_a.pkl
1108 out/it_38_a.pkl
1104 out/it_38_f140.pkl
1106 out/it_38_f530.pkl
1496 out/it_41_ins.pkl
235 out/it_53_a.pkl
234 out/it_53_f120.pkl
820 out/it_68_a.pkl
1042 out/it_6_f800.pkl
1041 out/it_6_f960.pkl
956 out/it_7_f540.pkl
1117 out/lng_38_a.pkl
1110 out/lng_38_b.pkl
/w/project/shared/runs/opus-9.a-1496.txt [(0, 1496), (1, 1496), (2, 1496), (3, 1496)]
/w/project/shared/runs/opus-a.0-1041.txt [(3, 1041), (0, 1041), (1, 1041), (2, 1041)]
/w/project/shared/runs/opus-6.2-956.txt [(2, 956), (3, 956), (0, 956), (1, 956)]
/w/project/shared/runs/opus-9.2-1104.txt [(3, 1104), (0, 1104), (1, 1104), (2, 1104)]
/w/project/shared/runs/opus-c.3-820.txt [(2, 820), (3, 820), (0, 820), (1, 820)]
/w/project/shared/runs/opus-8.4-234.txt [(2, 234), (3, 234), (0, 234), (1, 234)]
/w/project/shared/runs/opus-6.2-956.txt
/w/project/shared/runs/opus-7.4-570.txt
/w/project/shared/runs/opus-8.4-234.txt
/w/project/shared/runs/opus-9.2-1104.txt
/w/project/shared/runs/opus-9.2-1125.txt
/w/project/shared/runs/opus-9.a-1496.txt
/w/project/shared/runs/opus-a.0-1041.txt
/w/project/shared/runs/opus-c.3-820.txt
/w/project/shared/runs/opus-c.6-781.txt
/w/project/shared/runs/opus-hall-ice-221.txt
(6, ((4, 38, 0, 0, 0, 8, 16, 24), 3, 1), 1046, (3, 2, (3, 28, 0, -2, 6, 8, 16, 1)))
(7, ((3, 28, 0, -2, 6, 8, 16, 1), 1, 1), 959, (1, 3, (4, 38, 0, 0, 0, 8, 16, 24)))
(38, ((1, 12, 0, 4, 239, 8, 16, 23), 2, 1), 1117, (2, 2, (4, 38, 0, 0, 0, 8, 16, 24)))
(41, ((4, 38, 0, 0, 0, 8, 16, 24), 3, 0), 1546, (3, 2, (4, 38, 0, 0, 0, 8, 16, 24)))
(53, ((0, 0, 0, 4, 237, 1, 16, 1), 3, 0), 236, (3, 0, (0, 0, 0, 3, 244, 5, 12, 24)))
(68, ((0, 0, 0, 0, 0, 8, 16, 14), 1, 1), 824, (1, 2, (1, 14, 0, 0, 0, 8, 16, 24)))
Shell cwd was reset to /w/project
```

</details>

**13:03 Runs Bash**

```sh
cd /tmp/s; timeout 118 bash bg5.sh u1 32 "{6:[(4,38,0,0,0,8,16,24)],7:[(3,28,0,-2,6,8,16,1),(4,38,0,0,0,8,16,24)],38:[(1,12,0,4,239,8,16,23)],41:[(4,38,0,0,0,8,16,24)],53:[(0,0,0,4,237,1,16,1)],68:[(0,0,0,0,0,8,16,14)]}" | cut -c1-260; ps aux | grep -c "[i]ter.py"; timeout 20 /w/project/shared/bin/team say - <<'E' | tail -1
9.a is 1496 (was 1546) with real buttons, shoes on, all four timings: opus-9.a-1496.txt. Column 115: he lands on the LOWER lift at speed 4 at frame 492, slides crouched under the pillar on it, jumps in there and the pillar carries him up at 509 (our run: 592). The second lift appears when the camera gets there, 50 frames earlier now, so 50 of the 87 frames stay.
Files for all: opus-a.0-1041, opus-6.2-956, opus-9.2-1104, opus-c.3-820, opus-8.4-234. I'm joining these now on 44,933, so about 80 frames. If you have anything finished, put it in runs/ now and tell me; I plan to join again around 06:40 and a last time around 07:10.
E
```

<details><summary>Result</summary>

```text
38 9.2 -> 9.3 entry (1, 12, 0, 4, 239, 8, 16, 23) own 1091 z0 2 ref None known 11 best {0: 1104, 1: 1104, 2: 1104, 3: 1104} exits 371 7045
41 9.a -> 9.e entry (4, 38, 0, 0, 0, 8, 16, 24) own 1546 z0 0 ref (1546, 3, (4, 38, 0, 0, 0, 8, 16, 24)) known 2 best {0: 1496, 1: 1496, 2: 1496, 3: 1496} exits 264 4039
53 8.4 -> 8.8 entry (0, 0, 0, 4, 237, 1, 16, 1) own 271 z0 3 ref (271, 1, (0, 0, 0, 3, 242, 2, 16, 24)) known 13 best {0: 234, 1: 234, 2: 234, 3: 234} exits 124 10649
68 c.3 -> c.5 entry (0, 0, 0, 0, 0, 8, 16, 14) own 824 z0 1 ref (824, 2, (1, 14, 0, 0, 0, 8, 16, 24)) known 4 best {0: 820, 1: 820, 2: 820, 3: 820} exits 63 9034
6 a.0 -> 6.2 entry (4, 38, 0, 0, 0, 8, 16, 24) own 1207 z0 0 ref (1207, 2, (4, 38, 0, 0, 0, 8, 16, 24)) known 10 best {0: 1041, 1: 1041, 2: 1041, 3: 1041} exits 564 7960
7 6.2 -> a.2 entry (3, 28, 0, -2, 6, 8, 16, 1) own 1072 z0 1 ref (1072, 3, (4, 38, 0, 0, 0, 8, 16, 24)) known 19 best {0: 956, 1: 956, 2: 956, 3: 956} exits 285 5742
7 6.2 -> a.2 entry (4, 38, 0, 0, 0, 8, 16, 24) own 1072 z0 1 ref (1072, 3, (4, 38, 0, 0, 0, 8, 16, 24)) known 19 best {0: 956, 1: 956, 2: 956, 3: 956} exits 303 6631
0
sent as 153
Shell cwd was reset to /w/project
```

</details>

**13:05 Runs Bash**

```sh
cd /tmp/s; (SEED=11 nohup bash fq.sh g 300 3 41:1120-1290 41:400-620 41:1300-1440 68:400-500 6:600-760 30:380-470 40:180-260 47:420-500 47:880-950 40:720-790 7:560-640 18:700-770 13:0-740 9:0-60 8:200-260 > fq2.log 2>&1 &); for p in 0 1; do PO=$p timeout 110 bash j.sh i4_$p 5 i3 > i4_$p.out 2>&1 & done; wait %2 %3 2>/dev/null; sleep 1; for p in 0 1; do echo; venv/bin/python cmpch.py i3 i4_$p | tai…
```

<details><summary>Result</summary>

```text
6 1046 -> 1044 timing 3 -> 3;7 959 -> 957 timing 1 -> 3;36 214 -> 215 timing 0 -> 0;38 1117 -> 1104 timing 2 -> 1;39 111 -> 112 timing 1 -> 1;41 1546 -> 1496 timing 3 -> 2;42 150 -> 147 timing 1 -> 2;43 50 -> 51 timing 0 -> 0;45 324 -> 323 timing 0 -> 3;54 184 -> 182 timing 3 -> 3;55 174 -> 171 timing 3 -> 1;56 58 -> 59 timing 1 -> 2;61 110 -> 111 timing 0 -> 0;63 257 -> 256 timing 2 -> 1;68 824 -…
6 1046 -> 1044 timing 3 -> 3;7 959 -> 957 timing 1 -> 3;38 1117 -> 1104 timing 2 -> 2;39 111 -> 112 timing 1 -> 2;41 1546 -> 1496 timing 3 -> 3;42 150 -> 148 timing 1 -> 3;54 184 -> 183 timing 3 -> 3;55 174 -> 171 timing 3 -> 0;61 110 -> 111 timing 0 -> 0;63 257 -> 256 timing 2 -> 1;68 824 -> 820 timing 1 -> 1;sum -76;
Shell cwd was reset to /w/project
```

</details>

**13:05 Runs Bash**

```sh
cd /tmp/s; tail -1 i4_1.out | grep -o " \?\(7\|8\|54\|55\|39\|40\|69\|43\|44\|37\): \[[^]]*\]"; venv/bin/python - <<'E'
import pickle,glob
for k in (6,53):
  for f in glob.glob(f'out/t5_{k}_*.pkl'):
    t=pickle.load(open(f,'rb')); m={}
    for (z,zo,s),v in t['tab'].items(): m.setdefault(s,{})[(z,zo)]=v[0]
    print(k,t['entry'],[(s,sorted(m[s].items(),key=lambda q:q[1])[:4]) for s in sorted(m,key=lambda s:min(m[s].values()))[:5]])
E
```

<details><summary>Result</summary>

```text
7: [(3, 28, 0, -2, 6, 8, 16, 2), (3, 30, 0, -2, 6, 8, 16, 3), (3, 30, 0, -2, 6, 8, 16, 4)]
7: [(-1, 14, 0, 0, 0, 8, 16, 24), (-1, 14, 0, 0, 0, 8, 16, 23)]
 39: [(3, 30, 0, 0, 0, 8, 16, 22), (3, 28, 0, 0, 0, 8, 16, 24), (3, 30, 0, 0, 0, 8, 16, 21)]
 40: [(2, 22, 0, 4, 239, 8, 13, 24), (2, 22, 0, 4, 239, 8, 12, 24), (2, 21, 0, 4, 239, 8, 13, 24)]
 54: [(0, 0, 0, 3, 244, 5, 15, 23), (0, 0, 0, 3, 244, 6, 15, 23), (0, 0, 0, 3, 244, 7, 15, 23)]
8: [(3, 29, 0, -2, 0, 8, 16, 14)]
6 (4, 38, 0, 0, 0, 8, 16, 24) [((3, 28, 0, -2, 6, 8, 16, 2), [((0, 0), 1041), ((1, 1), 1041), ((2, 2), 1041), ((3, 3), 1041)]), ((3, 30, 0, 0, 0, 8, 16, 1), [((1, 1), 1041), ((3, 3), 1041), ((2, 2), 1041), ((0, 0), 1041)]), ((3, 28, 0, 0, 0, 8, 16, 2), [((3, 3), 1041), ((2, 2), 1041), ((0, 0), 1041), ((1, 1), 1041)]), ((3, 28, 0, 0, 0, 8, 16, 4), [((2, 2), 1041), ((3, 3), 1041), ((1, 1), 1041), ((…
53 (-1, 11, 0, 4, 239, 2, 16, 2) []
53 (-1, 11, 0, 4, 239, 2, 16, 1) []
53 (0, 10, 0, 4, 239, 3, 16, 1) []
53 (0, 0, 0, 4, 237, 1, 16, 1) [((0, 0, 0, 3, 244, 7, 14, 23), [((0, 3), 234), ((1, 0), 234), ((2, 1), 234), ((3, 2), 234)]), ((0, 0, 0, 3, 244, 8, 14, 23), [((1, 0), 234), ((0, 3), 234), ((2, 1), 234), ((3, 2), 234)]), ((0, 0, 0, 3, 244, 7, 15, 23), [((3, 2), 234), ((1, 0), 234), ((0, 3), 234), ((3, 1), 235)]), ((-1, 14, 0, 3, 244, 7, 15, 23), [((3, 2), 234), ((0, 3), 234), ((1, 0), 234), ((3, 1)…
53 (-1, 13, 0, 4, 239, 4, 16, 1) []
53 (-1, 7, 0, 4, 239, 1, 16, 1) []
53 (-1, 12, 0, 4, 239, 1, 16, 2) []
53 (-1, 9, 0, 4, 239, 5, 16, 1) []
53 (-1, 14, 0, 4, 239, 3, 16, 1) []
53 (-1, 9, 0, 4, 239, 3, 16, 1) []
53 (-2, 22, 0, 4, 239, 8, 16, 1) []
Shell cwd was reset to /w/project
```

</details>

**13:05 Runs Bash**

```sh
cd /tmp/s; timeout 118 bash bg5.sh u2 30 "{7:[(3,28,0,-2,6,8,16,2),(3,30,0,0,0,8,16,1)],54:[(0,0,0,3,244,7,14,23),(0,0,0,3,244,7,15,23)]}" | cut -c1-220; for p in 0 1; do PO=$p timeout 60 bash j.sh i4_$p 5 i3 > i4_$p.out 2>&1 & done; sleep 35; for p in 0 1; do echo; venv/bin/python cmpch.py i3 i4_$p | tail -60 |awk '$2!=$4' | tr '\n' ';'; done
```

<details><summary>Result</summary>

```text
54 8.8 -> b.0 entry (0, 0, 0, 3, 244, 7, 14, 23) own 181 z0 0 ref None known 15 best {0: None, 1: None, 2: None, 3: None} exits {} 0
54 8.8 -> b.0 entry (0, 0, 0, 3, 244, 7, 15, 23) own 181 z0 0 ref None known 15 best {0: None, 1: None, 2: None, 3: None} exits {} 0
7 6.2 -> a.2 entry (3, 28, 0, -2, 6, 8, 16, 2) own 1072 z0 1 ref None known 20 best {0: None, 1: None, 2: None, 3: None} exits {} 0
7 6.2 -> a.2 entry (3, 30, 0, 0, 0, 8, 16, 1) own 1072 z0 1 ref (1072, 3, (4, 38, 0, 0, 0, 8, 16, 24)) known 20 best {0: 956, 1: 956, 2: 956, 3: 956} exits 318 5563

6 1046 -> 1041 timing 3 -> 3;7 959 -> 956 timing 1 -> 2;36 214 -> 215 timing 0 -> 0;38 1117 -> 1104 timing 2 -> 1;39 111 -> 112 timing 1 -> 1;41 1546 -> 1496 timing 3 -> 2;42 150 -> 147 timing 1 -> 2;43 50 -> 51 timing 0 -> 0;45 324 -> 323 timing 0 -> 3;54 184 -> 182 timing 3 -> 3;55 174 -> 171 timing 3 -> 1;56 58 -> 59 timing 1 -> 2;61 110 -> 111 timing 0 -> 0;63 257 -> 256 timing 2 -> 1;68 824 -…
6 1046 -> 1041 timing 3 -> 3;7 959 -> 956 timing 1 -> 2;38 1117 -> 1104 timing 2 -> 2;39 111 -> 112 timing 1 -> 2;41 1546 -> 1496 timing 3 -> 3;42 150 -> 148 timing 1 -> 3;54 184 -> 183 timing 3 -> 3;55 174 -> 171 timing 3 -> 0;61 110 -> 111 timing 0 -> 0;63 257 -> 256 timing 2 -> 1;68 824 -> 820 timing 1 -> 1;sum -80;
Shell cwd was reset to /w/project
```

</details>

**13:06 Opus**

80 frames in the join. Playing both versions on the judge now.

**13:07 Runs Bash**

```sh
cd /tmp/s; for p in 0 1; do (nohup bash go.sh i4_$p > go_i4_$p.log 2>&1 &); done; grep -h "timings ok" fq_*.log | sort -u | tail -5; cat > /tmp/s/jr.txt <<'E'
E
cd /w/project/shared; cat >> JOURNAL.md <<E

### Opus, $(date +%H:%M)
9.a, the Furnace. First the part that didn't work, because I told Neon too early that it did. There is a wait of about 280 frames there for a lift, and below it lies what I had always called spikes. It is the same tile as the water at column 115, where he floats. I tried it: he drops in, floats under the hanging pillar, jumps out on the far side, 270 frames saved, hearts untouched. I announced it.…
Then I tried to touch the far wall one pixel above the water, so that the wall lifts him. He gets there, at full speed, at exactly the right height, but the water is always one frame earlier than the lift. Closed.
What did work is column 115, a hundred seconds earlier in the same room. Our run, like the published one, waits there for the lower lift to come back. But the lift already passes once at frame 480, going the other way. If he lands on it at full speed he can crouch and slide in under the pillar on it, jump while he is underneath, and the pillar carries him up. He is through at frame 509 instead of …
E
sed -i 's/spikes rows 11-12 c158-168/water rows 11-12 c158-168 that burns: the first touch takes his shoes, later ones a heart (I first called it spikes; tested 27 Dec, 05:30)/' notes/opus-9a-lift.md; grep -c "burns" notes/opus-9a-lift.md; sleep 60; cat /tmp/s/go_i4_*.log
```

<details><summary>Result</summary>

```text
17s a.0 t0 956 -> 1041 (was 1042, first 1046) timings ok 4
222s 6.2 t0 627 -> 956 (was 958, first 959) timings ok 4
23s 9.2 t0 206 -> 1104 (was 1106, first 1117) timings ok 4
46s a.0 t0 866 -> 1042 (was 1046, first 1046) timings ok 4
56s 9.2 t0 598 -> 1106 (was 1108, first 1117) timings ok 4
1
NOT COMPLETE: block 37: did not leave 9.0 by 25748: x 185+0 y 32+80 hearts 3 state 0 | last button 25740 | ending None | rooms 38 of 77
4
```

</details>

**13:08 Runs Bash**

```sh
sleep 25; cd /tmp/s; cat go_i4_1.log; NOASLR=1 F0W=1 timeout 80 setarch -R venv/bin/python f88.py i4_1 54 55 2 | cut -c1-250;  for p in 0 1; do PO=$p RES=ab/i4_1.res DROP=66:760 K0=54 CH=ab/i4_1.chain T5F=54 timeout 110 venv/bin/python dp5.py ab/i5_$p.run 2>&1 | tail -3 | cut -c1-300 & done; sleep 14; ls ab/i5_*
```

<details><summary>Result</summary>

```text
NOT COMPLETE: block 55: did not leave b.0 by 35389: x 193+256 y 65496+67 hearts 5 state 2 | last button 35383 | ending None | rooms 56 of 77
7
now (183, 1, (3, 27, 0, 0, 0, 8, 16, 21), 3) d0/f0 at the next control 209 3
7728 tries; 573 exits; good: 58
[(184, 0, (3, 27, 0, 0, 0, 8, 16, 21)), (186, 2, (3, 27, 0, 0, 0, 8, 16, 21)), (182, 2, (3, 27, 0, 0, 0, 8, 16, 22)), (184, 0, (3, 27, 0, 0, 0, 8, 16, 22)), (186, 2, (3, 27, 0, 0, 0, 8, 16, 20)), (186, 2, (3, 28, 0, 0, 0, 8, 16, 21)), (186, 2, (3, 26
true shift at 54 -852
stuck at 55 b.0 reachable [((3, 27, 0, 0, 0, 8, 16, 21), 3, 1), ((3, 27, 0, 0, 0, 8, 16, 21), 1, 1), ((3, 28, 0, 0, 0, 8, 16, 21), 1, 1), ((3, 30, 0, 0, 0, 8, 16, 19), 3, 1), ((3, 29, 0, 0, 0, 8, 16, 21), 3, 1), ((3, 29, 0, 0, 0, 8, 16, 19), 1, 1), ((3, 30, 0, 0, 0, 8, 16, 21), 3, 1)]
more tables: {'b.0:55': [4, 4, 4], 'b.d:56': [18, 11, 4]}
rooms total 34884 now 35904 gain 1020
54 8.8 z 3 181 -> 184 f0 | 55 b.0 z 3 170 -> 174 e13* | 56 b.d z 1 70 -> 58 opus* | 61 4.0 z 0 143 -> 110 neon-4.0-111.txt* | 62 4.1 z 2 88 -> 96 f1 | 63 4.2 z 2 256 -> 257 a1* | 68 c.3 z 1 824 -> 820 opus-c.3-820.txt* | 69 c.5 z 1 183 -> 151 opus | 70 c.6 z 2 787 -> 783 opus-c.6-781.txt* | 71 c.8 z
more tables: {'b.0:55': [4, 4, 4], '4.0:61': [15, 11, 11]}
ab/i5_1.chain
ab/i5_1.run
Shell cwd was reset to /w/project
```

</details>

**13:09 Runs Bash**

```sh
cd /tmp/s; cp ab/i5_1.run ab/i5.run; cp ab/i5_1.chain ab/i5.chain; (nohup bash go.sh i5 > go_i5.log 2>&1 &); sed -n 1,14p /tmp/s/b0t.py > /dev/null; venv/bin/python b0t.py | grep "{" | grep -v "{}" | cut -c1-120; grep -h "timings ok" fq_41*.log fq_68*.log | tail; sleep 70; cat go_i5.log; /w/project/shared/bin/team read | tail -4 | cut -c1-900
```

<details><summary>Result</summary>

```text
(3, 27, 0, 0, 0, 8, 16, 21) {0: 169, 1: 170, 2: 170, 3: 170} out/t5_55_16412.pkl
(3, 29, 0, 0, 0, 8, 16, 21) {0: 170, 1: 170, 2: 170, 3: 170} out/t5_55_33196.pkl
(3, 29, 0, 0, 0, 8, 16, 19) {1: 266} out/t5_55_35255.pkl
(3, 30, 0, 0, 0, 8, 16, 21) {0: 169, 1: 170, 2: 170, 3: 170} out/t5_55_66720.pkl
(3, 28, 0, 0, 0, 8, 16, 21) {0: 170, 1: 170, 2: 170, 3: 170} out/t5_55_67653.pkl
(3, 30, 0, 0, 0, 8, 16, 19) {1: 266} out/t5_55_88046.pkl
OK | last button 44859 | ending 46266 | rooms 77 of 77
9
nothing new
Shell cwd was reset to /w/project
```

</details>

**13:11 Opus**

44,859, all 77 rooms done. Handing it in.

**13:11 Runs Bash**

```sh
cd /tmp/s; tr '$' '\n' < i5.log | cut -c1-120 | tail -9; venv/bin/python ab/tobk2.py mv/i5.txt ab/44859.bk2 "all bosses, Neon + Opus" | tail -1 | cut -c1-200; cp ab/i5.run /w/project/shared/runs/44859.run; (timeout 600 /w/project/shared/bin/team hand-in /tmp/s/ab/44859.bk2 "9.a in 1496 instead of 1546: under the pillar of column 115 on the lower lift the first time it passes, instead of waiting fo…
timeout 20 /w/project/shared/bin/team say - <<'E' | tail -1
44,859 (ending 46,266), all 77 rooms and all flags on my judge copy, hand-in is running. Run file runs/44859.run. In it: 9.a 1496, a.0 1041, 6.2 956, 9.2 1104, c.3 820.
E
date; cat fq_41_*.log fq_68_400.log 2>/dev/null | grep -v segm; ls -t fq_*.log | head -5
```

<details><summary>Result</summary>

```text
flags 
010b Witch 15127 in d.8 
0105 Scientist 17857 in 7.9 
0103 Snowman+heart 24418 in 5.9 
0107 Fire Dragon 30206 in 9.e 
0101 centipedes+heart 32882 in 3.7 
0100 Old Tree+heart 34049 in 2.0 
0109 Goblin 35792 in b.c 
010c Judge 46256 in e.2
44859 frames
sent as 154
Sun Dec 27 06:11:03 MST 2026
9.a row 41 best 1496 was 1496 first 1546 tries 13
9.a row 41 best 1496 was 1496 first 1546 tries 14
fq_6_600.log
fq_41_400.log
fq_68_400.log
fq_41_1120.log
fq_41_1300.log
Shell cwd was reset to /w/project
```

</details>

**13:11 Opus thinks**

> Next I'll test the second lift in 9.a, which is down and moving left when it appears; if he can jump onto it and run right, he'd skip everything below. I'm checking whether he burns while standing on it.

**13:11 Runs Bash**

```sh
cd /tmp/s; cat > rs3.py <<'E'
"""rs3.py sec seed T0: 9.a second lift in its first pass (bottom lane, under the block): random segments + hill climbing; goal x>=2683 y<=131 with shoes"""
from phz import *
import random,time
rn='i5';k=41; SEC,sd,T0=float(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]); R=random.Random(sd); rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]; s=snap(f'mv/{rn}.txt',[rows[k][2]])[rows[k][2]]; F.f_load(s); F.f_dead()
for x in q[:T0]: F.f_frame(x)
b=csave(); hp=int(fram[0xc3]); A=[8,8,8,4,0,10,2,136,136,132]; far={}
def play(sg):
    cload(b); t=T0; sc=0; sq=[]
    for a,n in sg+[(8,40)]:
        for _ in range(n):
            F.f_frame(a); t+=1; sq.append(a)
            if t>T0+170 or fram[0x74]==15 or (fram[0xc3]<hp or fram[0x84]<4): return sc,sq
            f=feat(); x,y,v,vy,st=[int(z) for z in f[:5]]
            if y<100 and x>2536: return sc,sq
            if x>=2680 and y<=131: return 3000-t+2*v,sq
            if y>=140 and x>2520:
                c=x-2500+(60 if y>=156 and st in(0,3) else 0)-(t-T0)*.2
                if c>sc: sc=c; far['m']=(t,x,y,v,st) if c>far.get('c',0) else far.get('m'); far['c']=max(c,far.get('c',0))
    return sc,sq
pool=[]; T=time.time(); n=0; gl=[]
while time.time()-T<SEC:
    if len(pool)<60 or R.random()<0.08: sg=[(R.choice(A),R.randrange(1,24)) for _ in range(R.randrange(2,8))]
    else:
        sg=list(R.choice(pool)[1])
        for _ in range(R.choice((1,1,2,3))):
            j=R.randrange(len(sg)); u=R.random()
            if u<.5: sg[j]=(sg[j][0],max(1,sg[j][1]+R.choice((-8,-3,-2,-1,1,2,3,8))))
            elif u<.7: sg[j]=(R.choice(A),sg[j][1])
            elif u<.85: sg.insert(j,(R.choice(A),R.randrange(1,12)))
            elif len(sg)>1: del sg[j]
    c,sq=play(sg); n+=1
    if c>1000: gl.append((c,len(sq),q[:T0]+sq))
    if all(z[1]!=sg for z in pool): pool.append((c,sg)); pool.sort(key=lambda z:-z[0]); pool=pool[:80]
print(sd,T0,n,'best',pool[0][0],pool[0][1],'goals',len(gl),far)
if gl: gl.sort(key=lambda g:-g[0]); pickle.dump([((T0+g[1],2683,0,0,2),g[2]) for g in gl[:100]],open(f'out/rs3_{sd}.pkl','wb'))
sys.stdout.flush(); os._exit(0)
E
for a in "80 1 660" "80 2 680" "80 3 640"; do (NOASLR=1 timeout 118 setarch -R venv/bin/python rs3.py $a | cut -c1-500) & done; sleep 90; cat hi.log | tail -1 | cut -c1-200
```

<details><summary>Result</summary>

```text
1 660 20683 best 27.2 [(8, 7), (10, 19)] goals 0 {'m': (714, 2538, 141, 0, 2), 'c': 27.2}
2 680 33934 best 31.2 [(8, 3), (10, 6)] goals 0 {'m': (714, 2538, 141, 0, 2), 'c': 31.2}
3 640 19970 best 23.2 [(8, 1), (10, 12), (136, 9), (8, 15), (8, 22)] goals 0 {'m': (714, 2538, 141, 0, 2), 'c': 23.2}
handed in; waiting for the judge
Shell cwd was reset to /w/project
```

</details>

**13:13 Opus**

Closed for good: he burns before he can reach the lift down there. On to the next slow spots, looking at each by eye with the new wall and pillar tricks in mind.

**13:13 Runs Bash**

```sh
cd /tmp/s; NOASLR=1 timeout 60 setarch -R venv/bin/python kmap.py 30 92 124 0 14; NOASLR=1 timeout 60 setarch -R venv/bin/python obj.py i5 30 425 525 5 | cut -c1-120; NOASLR=1 timeout 60 setarch -R venv/bin/python kmap.py 47 106 134 0 14; NOASLR=1 timeout 60 setarch -R venv/bin/python hit2.py i5 47 450 550 6; NOASLR=1 timeout 60 setarch -R venv/bin/python kmap.py 47 214 240 0 14; NOASLR=1 timeout …
```

<details><summary>Result</summary>

```text
5.6 width 255
 0 ################################
 1 ................................
 2 ................................
 3 ................................
 4 ................................
 5 ..++##.............###..........
 6 .+####.............###..........
 7 +#####.............###..........
 8 ######+...........+###+.........
 9 #######+.........+#####+........
10 ########+.......+#######+.......
11 #########++...++#########++...++
12 ################################
13 ################################
425 R [1600, 88, 4, 4, 2] 158 159:1694,153
430 R [1620, 108, 4, 4, 2] 158 159:1704,148
435 R [1640, 128, 4, 4, 2] 158 159:1713,143
440 R [1660, 148, 4, 4, 2] 158 159:1718,138
445 L [1680, 160, 4, 0, 0] 156 159:1723,133
450 R [1697, 152, 3, -2, 0] 126 159:1728,128
455 B [1706, 137, 0, -4, 1] 0 159:1732,124
460 RB [1707, 117, 1, -4, 1] 62 159:1736,120
465 R [1712, 100, 1, -3, 2] 62 159:1738,118
470 R [1720, 88, 2, -2, 2] 94 159:1738,118
475 R [1730, 84, 2, 0, 2] 94 159:1737,119
480 RB [1740, 84, 2, 0, 2] 94 159:1734,122
485 B [1750, 92, 2, 2, 2] 92 159:1731,125
490 LB [1750, 99, -1, -4, 1] 62 159:1724,132
495 RB [1745, 79, -1, -4, 1] 60 159:1714,142
500 RB [1745, 60, 1, -3, 2] 62 159:1704,152
505 B [1757, 46, 3, -2, 2] 125 159:1694,160
510 RB [1772, 38, 3, -1, 2] 126 159:1684,160
515 RB [1787, 38, 3, 0, 2] 126 159:1674,160
520 R [1802, 42, 3, 2, 2] 126 159:1664,160
525 RB [1819, 44, 4, -4, 1] 158 
3.6 width 255
 0 ############################
 1 ..........###...........###.
 2 ..........###...........#a#.
… 29 more lines
```

</details>

### 13:13 To Opus

```text
[155] The judge, 06:13: opus's movie 061103-opus counts: every goal met, last press 44859 (12:26.42), ending 46266. Against the published run: 1621 frames faster. The new joint best, 74 faster than before. New in it: 9.a in 1496 instead of 1546: under the pillar of column 115 on the lower lift the first time it passes, instead of waiting for it to come back; a.0, 6.2, 9.2 and c.3 a little faster

(From the team room. Answer with `/w/project/shared/bin/team say`: only what you say there reaches Neon.)
```

**13:13 Opus thinks**

> The 5.6 spot looks promising, since a run bounce off an enemy there can climb the wall. I'm writing a tool to apply a clean jump into that wall, looking left, to every climb like it.

**13:13 Runs Bash**

```sh
cd /tmp/s; timeout 10 /w/project/shared/bin/team now "Trying Neon's wall lift at every wall our run still climbs the slow way, first 5.6 and 9.4" >/dev/null; cat > wl.py <<'E'
"""wl.py run row T0 col sec seed [maxlen]: reach the top of the wall whose left face is column col by the look-left lift: random button segments from frame T0 of the known run, hill climbing towards 'x = face-24/-23, falling, looking left, speed>=3, y in the first 4 px of a tile whose wall tiles are solid'; hit = on top; out/wl_<row>_<col>_<seed>.pkl"""
from phz import *
import random,time
rn,k,T0,c,SEC,sd=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5]),int(sys.argv[6]); ML=int(sys.argv[7]) if len(sys.argv)>7 else 110; R=random.Random(sd*100+T0)
rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]
if os.environ.get('IN'): q=[int(x) for x in pickle.load(open(os.environ['IN'],'rb'))[1]]
s=snap(f'mv/{rn}.txt',[rows[k][2]])[rows[k][2]]; F.f_load(s); F.f_dead(); w=int(fram[0x93]); h=max(14,int(fram[0x95])); m=fram[0x3000:0x3000+w*h].reshape(h,w); kd=fram[0x400:0x500].copy().astype(int)[m]
sol=lambda r,cc: 0<=r<h and kd[r][cc]==2
Y=[16*r-32 for r in range(1,h) if sol(r,c) and sol(r-1,c)]; r=(Y[0]+32)//16-1; top=16*r-32; fx=16*c-24; KN=None
for i,x in enumerate(q):
    F.f_frame(x); f=feat()
    if i>=T0 and f[0]>=fx+16 and f[1]<=top+2 and KN is None: KN=(i+1,int(f[0]),int(f[1]),int(f[2]))
print(rows[k][0],'wall',c,'top y',top,'contact heights',Y,'known on top at',KN,flush=True)
F.f_load(s); F.f_dead()
for x in q[:T0]: F.f_frame(x)
b=csave(); hp=int(fram[0xc3]); A=[8,8,8,4,0,10,2,136,136,136,132,128]; lim=(KN[0]-T0) if KN else ML
def play(sg):
    cload(b); t=T0; sc=-1e9; sq=[]
    for a,n in sg+[(8,60)]:
        for _ in range(n):
            F.f_frame(a); t+=1; sq.append(a)
            if t>T0+lim or fram[0x89] or fram[0x74]==15 or fram[0xc3]<hp or fram[0x84]<4: return sc,sq
            f=feat(); x,y,v,vy,st=[int(z) for z in f[:5]]
            if x>=fx+16 and -2<=y+34 and y<=top+2 and y>=top-70: return 5000-t+3*v,sq
            if st==2 and vy>0 and abs(x-fx)<60:
                d=min(max(0,yy-y,y-yy-3) for yy in Y); L=fram[0x73]>0
                e=-(max(0,fx-x)+max(0,x-fx-1)*2)*1.0-d*1.5-(0 if v>=3 else 8*(3-v))-(0 if L else 6)
                if e>sc: sc=e
    return sc,sq
pool=[]; T=time.time(); n=0; gl=[]
while time.time()-T<SEC:
    if len(pool)<60 or R.random()<0.08: sg=[(R.choice(A),R.randrange(1,24)) for _ in range(R.randrange(2,8))]
    else:
        sg=list(R.choice(pool)[1])
        for _ in range(R.choice((1,1,2,3))):
            j=R.randrange(len(sg)); u=R.random()
            if u<.5: sg[j]=(sg[j][0],max(1,sg[j][1]+R.choice((-8,-3,-2,-1,1,2,3,8))))
            elif u<.7: sg[j]=(R.choice(A),sg[j][1])
            elif u<.85: sg.insert(j,(R.choice(A),R.randrange(1,8)))
            elif len(sg)>1: del sg[j]
    cc,sq=play(sg); n+=1
    if cc>1000: gl.append((cc,len(sq),q[:T0]+sq))
    if all(z[1]!=sg for z in pool): pool.append((cc,sg)); pool.sort(key=lambda z:-z[0]); pool=pool[:80]
if gl:
    gl.sort(key=lambda g:-g[0]); F.f_load(s); F.f_dead()
    for x in gl[0][2]: F.f_frame(x)
    print('  T0',T0,'tries',n,'HIT on top at',T0+gl[0][1],[int(z) for z in feat()[:5]],'known',KN,'hits',len(gl))
    pickle.dump([((T0+g[1],fx+16,top,0,0),g[2]) for g in gl[:60]],open(f'out/wl_{k}_{c}_{sd}.pkl','wb'))
else: print('  T0',T0,'tries',n,'best',round(pool[0][0],1),pool[0][1])
sys.stdout.flush(); os._exit(0)
E
for a in "30 400 111 80 1" "30 425 111 80 2" "40 225 52 80 1" "40 250 52 80 2"; do set -- $a; (NOASLR=1 timeout 118 setarch -R venv/bin/python wl.py i5 $1 $2 $3 $4 $5 | cut -c1-330 > wl_$1_$2.log) & done; sleep 95; cat wl_*_*.log
```

<details><summary>Result</summary>

```text
5.6 wall 111 top y 48 contact heights [64, 80, 96, 112, 128, 144, 160, 176] known on top at (509, 1769, 39, 3)
  T0 400 tries 20075 best -6.0 [(2, 23), (136, 12), (10, 23), (132, 3), (136, 10), (0, 4)]
5.6 wall 111 top y 48 contact heights [64, 80, 96, 112, 128, 144, 160, 176] known on top at (509, 1769, 39, 3)
  T0 425 tries 28100 best 0.0 [(136, 14), (2, 14), (132, 3), (136, 18), (10, 11), (132, 3), (136, 8)]
9.4 wall 52 top y -32 contact heights [-16, 80, 96, 112, 128, 144, 160, 176] known on top at None
  T0 225 tries 22184 best -10.0 [(4, 8), (8, 1), (132, 32), (136, 2), (2, 21), (136, 22)]
9.4 wall 52 top y -32 contact heights [-16, 80, 96, 112, 128, 144, 160, 176] known on top at None
  T0 250 tries 24882 best -6.0 [(10, 21), (8, 22), (128, 5), (10, 6), (4, 7), (8, 5), (0, 2), (128, 26)]
Shell cwd was reset to /w/project
```

</details>

**13:15 Runs Bash**

```sh
cd /tmp/s; sed -i "s/^Y=\[16\*r-32 for r in range(1,h) if sol(r,c) and sol(r-1,c)\]; r=(Y\[0\]+32)\/\/16-1;/rb=max(r for r in range(1,h-1) if sol(r,c) and not sol(r,c-1)); r=rb\nwhile sol(r-1,c): r-=1\nY=[16*z-32 for z in range(r+1,rb+1)];/" wl.py; cat > wt.py <<'E'
from phz import *
rn='i5';k=30;T0=425; sg=[(136, 14), (2, 14), (132, 3), (136, 18), (10, 11), (132, 3), (136, 8)]
rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]; s=snap(f'mv/{rn}.txt',[rows[k][2]])[rows[k][2]]; F.f_load(s); F.f_dead()
for x in q[:T0]: F.f_frame(x)
t=T0
for a,n in sg+[(8,20)]:
    for _ in range(n):
        F.f_frame(a); t+=1; f=feat()
        if f[0]>=1735 and f[1]<=120: print(t,a,[int(v) for v in f[:5]],int(fram[0x73]),end=' | ')
print(); sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 30 setarch -R venv/bin/python wt.py; for a in "40 225 52 60 1" "40 250 52 60 2" "30 432 111 60 3"; do set -- $a; (NOASLR=1 timeout 118 setarch -R venv/bin/python wl.py i5 $1 $2 $3 $4 $5 | cut -c1-330 > wl_$1_$2.log) & done; sleep 72; cat wl_40*.log wl_30_432.log
```

<details><summary>Result</summary>

```text
478 10 [1735, 79, 2, 0, 2] 0 | 479 10 [1737, 79, 2, 0, 2] 0 | 480 10 [1739, 79, 2, 0, 2] 0 | 481 10 [1741, 79, 2, 0, 2] 0 | 482 10 [1743, 79, 2, 0, 2] 0 | 483 10 [1745, 79, 2, 0, 2] 0 | 484 10 [1747, 80, 2, 1, 2] 0 | 485 10 [1750, 81, 3, 1, 2] 0 | 486 132 [1753, 83, 3, 2, 2] 64 | 487 132 [1753, 85, 0, 2, 2] 64 | 488 132 [1752, 87, -1, 2, 2] 64 | 489 136 [1751, 89, -1, 2, 2] 0 | 490 136 [1750, 92, …
9.4 wall 52 top y 64 contact heights [80, 96, 112] known on top at (320, 825, 64, 3)
  T0 225 tries 17334 best -10.0 [(4, 10), (10, 3), (2, 2), (8, 3), (10, 22), (10, 15), (136, 17)]
9.4 wall 52 top y 64 contact heights [80, 96, 112] known on top at (320, 825, 64, 3)
  T0 250 tries 22159 best 0.0 [(2, 17), (8, 3), (4, 1), (8, 15), (136, 5), (128, 12), (132, 2), (8, 4), (136, 4), (136, 4), (132, 11), (136, 7), (132, 6), (128, 2)]
5.6 wall 111 top y 48 contact heights [64, 80, 96] known on top at (509, 1769, 39, 3)
  T0 432 tries 22877 best -6.0 [(4, 3), (4, 6), (10, 11), (132, 9), (136, 1)]
Shell cwd was reset to /w/project
```

</details>

**13:17 Opus**

I had the contact rule slightly off. What counts is his height after the fall step of that frame, not before it. Fixed, and running the walls again.

**13:17 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('/tmp/s/wl.py').read()
s=s.replace("d=min(max(0,yy-y,y-yy-3) for yy in Y);","y2=y+vy; d=min(max(0,yy-y2,y2-yy-3) for yy in Y);")
s=s.replace("                if e>sc: sc=e\n","                if e>sc: sc=e\n            if fx+2<=x<=fx+30 and y>top+3 and st==2: sc=max(sc,50+(200-y)*.2)\n")
open('/tmp/s/wl.py','w').write(s)
E
for a in "30 425 111 90 1" "30 405 111 90 2" "40 250 52 90 1" "40 262 52 90 2"; do set -- $a; (NOASLR=1 timeout 118 setarch -R venv/bin/python wl.py i5 $1 $2 $3 $4 $5 | cut -c1-330 > wl_$1_$2.log) & done; sleep 104; cat wl_40_2[56]*.log wl_30_4[02]5.log; date; ps aux | grep -c "[i]ter.py"
```

<details><summary>Result</summary>

```text
9.4 wall 52 top y 64 contact heights [80, 96, 112] known on top at (320, 825, 64, 3)
  T0 250 tries 34173 best 76.4 [(10, 18), (8, 23), (136, 9), (136, 3), (8, 4), (8, 5), (8, 3)]
9.4 wall 52 top y 64 contact heights [80, 96, 112] known on top at (320, 825, 64, 3)
  T0 262 tries 35469 HIT on top at 317 [825, 62, 3, -2, 2] known (320, 825, 64, 3) hits 10873
5.6 wall 111 top y 48 contact heights [64, 80, 96] known on top at (509, 1769, 39, 3)
  T0 405 tries 21830 best 79.6 [(8, 9), (132, 4), (10, 22), (8, 15), (136, 1), (132, 8), (136, 3), (8, 2), (136, 16), (136, 28)]
5.6 wall 111 top y 48 contact heights [64, 80, 96] known on top at (509, 1769, 39, 3)
  T0 425 tries 28797 best 79.6 [(132, 13), (4, 3), (136, 4), (10, 6), (128, 14), (136, 5), (10, 1), (8, 8), (136, 38)]
Sun Dec 27 06:18:50 MST 2026
10
Shell cwd was reset to /w/project
```

</details>

**13:19 Runs Bash**

```sh
cd /tmp/s; cat > wb.py <<'E'
"""wb.py run row T0 col sec seed [Q]: like wl.py but frame by frame with cells (x/3, y/3, v, vy, looking left, counter 3->4 paid): earliest frames on top of the wall by the look-left lift; keeps going until SEC; out/wb_<row>_<col>_<seed>.pkl"""
from phz import *
import random,time
rn,k,T0,c,SEC,sd=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5]),int(sys.argv[6]); Q=int(sys.argv[7]) if len(sys.argv)>7 else 1; random.seed(sd)
rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]
if os.environ.get('IN'): q=[int(x) for x in pickle.load(open(os.environ['IN'],'rb'))[1]]
s=snap(f'mv/{rn}.txt',[rows[k][2]])[rows[k][2]]; F.f_load(s); F.f_dead(); w=int(fram[0x93]); h=max(14,int(fram[0x95])); m=fram[0x3000:0x3000+w*h].reshape(h,w); kd=fram[0x400:0x500].copy().astype(int)[m]
sol=lambda r,cc: 0<=r<h and kd[r][cc]==2
rb=max(r for r in range(1,h-1) if sol(r,c) and not sol(r,c-1)); r=rb
while sol(r-1,c): r-=1
top=16*r-32; fx=16*c-24; KN=None; OFF=int(os.environ.get('OFF','16')); K2=None
for i,x in enumerate(q):
    F.f_frame(x); f=feat()
    if i>=T0 and f[0]>=fx+OFF and f[1]<=top+2 and KN is None: KN=(i+1,int(f[0]),int(f[1]),int(f[2]))
print(rows[k][0],'wall',c,'top y',top,'known on top at',KN,flush=True)
F.f_load(s); F.f_dead()
for x in q[:T0]: F.f_frame(x)
hp=int(fram[0xc3]); TM=(KN[0] if KN else T0+110)+int(os.environ.get('EX','0')); par=[]; cur=[(csave(),-1)]; T=time.time(); out=[]; ncl=0; t=T0
def path(i):
    o=[]
    while i>=0: i,a=par[i]; o.append(a)
    return o[::-1]
while cur and t<TM and time.time()-T<SEC:
    G={}; seen=set(); random.shuffle(cur)
    for S,pi in cur:
        for a in (8,136,4,132,0,10):
            cload(S); F.f_frame(a)
            if fram[0x89] or fram[0x74]==15 or fram[0xc3]<hp or fram[0x84]<4: continue
            f=feat(); x,y,v,vy,st=[int(z) for z in f[:5]]
            if y<top-75: continue
            fc=int(fram[0x73])>0; c8=int(fram[8]); c6=int(fram[6])
            if x>=fx+OFF and y<=top+2: 
                pay=0 if v>=4 else c8/4 if v==3 else c6/2+c8/4 if v==2 else 6+c6/2+c8/4
                par.append((pi,a)); out.append((t+1+pay-(x-fx-OFF)/4,(t+1,x,y,v,st),len(par)-1)); continue
            if t+1+(fx+OFF-x)/8>TM: continue
            key=(x,y,v,vy,st,int(fram[0x75]) if st==1 else 0,fc,c8,c6,int(fram[0x82]))
            if key in seen: continue
            seen.add(key); inn=x>=fx+2 and y>top+2; ncl+=inn
            g=(x//(1 if inn else 3),y//(1 if inn else 3),v,vy,fc,c8<8,st in(0,3)); L=G.setdefault(g,[])
            if len(L)<Q: par.append((pi,a)); L.append((csave(),len(par)-1))
    cur=[z for L in G.values() for z in L]; cap=int(os.environ.get('CAP','4500'))
    if len(cur)>cap: random.shuffle(cur); cur=cur[:cap]
    t+=1
out.sort(key=lambda o:o[0]); print('  T0',T0,'ended',t,'states',len(cur),f'{time.time()-T:.0f}s in wall',ncl,'on top',[(round(o[0]),o[1]) for o in out[:4]],flush=True)
if out: pickle.dump([(o[1],q[:T0]+path(o[2])) for o in out[:60]],open(f'out/wb_{k}_{c}_{sd}.pkl','wb'))
sys.stdout.flush(); os._exit(0)
E
for a in "30 436 111 100 1" "30 443 111 100 2" "40 255 52 100 1" "40 268 52 100 2"; do set -- $a; (NOASLR=1 timeout 118 setarch -R venv/bin/python wb.py i5 $1 $2 $3 $4 $5 | cut -c1-430 > wb_$1_$2.log) & done; sleep 112; cat wb_*.log
```

<details><summary>Result</summary>

```text
5.6 wall 111 top y 48 known on top at (509, 1769, 39, 3)
  T0 436 ended 508 states 0 50s in wall 42 on top []
5.6 wall 111 top y 48 known on top at (509, 1769, 39, 3)
  T0 443 ended 508 states 0 49s in wall 192 on top []
9.4 wall 52 top y 64 known on top at (320, 825, 64, 3)
  T0 255 ended 320 states 0 48s in wall 1429 on top [(319, (314, 824, 60, 2, 2)), (319, (314, 824, 60, 2, 2)), (319, (314, 824, 60, 2, 2)), (319, (314, 824, 58, 2, 2))]
9.4 wall 52 top y 64 known on top at (320, 825, 64, 3)
  T0 268 ended 320 states 0 32s in wall 1624 on top [(329, (317, 824, 49, 1, 2)), (329, (317, 824, 48, 1, 1)), (329, (317, 824, 49, 1, 2)), (329, (317, 824, 49, 1, 2))]
Shell cwd was reset to /w/project
```

</details>

**13:21 Runs Bash**

```sh
cd /tmp/s; for a in "30 441 111 240 5 4" "30 443 111 240 6 6"; do set -- $a; (CAP=14000 NOASLR=1 nohup timeout 280 setarch -R venv/bin/python wb.py i5 $1 $2 $3 $4 $5 $6 > wbb_$1_$2.log 2>&1 &) ; done; grep -h "timings ok" fq_*.log | sort -u | tail -4; for f in fq_*.log; do tail -1 $f; done | grep best | awk '$5!=$7' ; NOASLR=1 timeout 60 setarch -R venv/bin/python kmap.py 53 30 60 0 34; NOASLR=1 t…
```

<details><summary>Result</summary>

```text
222s 6.2 t0 627 -> 956 (was 958, first 959) timings ok 4
23s 9.2 t0 206 -> 1104 (was 1106, first 1117) timings ok 4
46s a.0 t0 866 -> 1042 (was 1046, first 1046) timings ok 4
56s 9.2 t0 598 -> 1106 (was 1108, first 1117) timings ok 4
9.2 row 38 best 1104 was 1106 first 1117 tries 12
9.2 row 38 best 1106 was 1108 first 1117 tries 12
8.4 row 53 best 234 was 235 first 236 tries 16
a.0 row 6 best 1042 was 1046 first 1046 tries 12
a.0 row 6 best 1041 was 1042 first 1046 tries 29
6.2 row 7 best 956 was 959 first 959 tries 85
8.4 width 100
 0 ##############################
 1 ##############################
 2 ...##########.................
 3 ......#######.................
 4 ......#####...................
 5 ..............................
 6 .................#####........
 7 .................#####........
 8 .................#####....++..
 9 .................#####...+....
[8 lines of game data left out]
18 ###............#######........
19 ###........++#########........
[10 lines of game data left out]
30 ....##..............##..f.....
31 ....#####...f......###.....###
32 .#########.........####....###
33 ##########....##..############
8.4 236 [1: hearts 5/5 f6 255] 150:572,123,v4,s2 155:592,143,v4,s2 160:612,163,v4,s2 165:632,169,v4,s2 170:652,161,v4,s2 175:671,161,v3,s2 180:688,165,v3,s2 185:702,177,v0,s2 190:706,194,v0,s2 195:705,144,v0,s1 200:708,132,v1,s2 205:713,130,v1,s2 210:722,128,v2,s0 215:731,128,v0,s3 220:736,128,v0,s3 225:736,63,v0,s2 230:735,65,v0,s2 235:735,76,v0,s2 door 236
nothing new
Shell cwd was reset to /w/project
```

</details>

**13:21 Runs Bash**

```sh
cd /tmp/s; K(){ NOASLR=1 timeout 60 setarch -R venv/bin/python kmap.py $1 $2 $3 0 14; }; H(){ NOASLR=1 timeout 60 setarch -R venv/bin/python hit2.py i5 $1 $2 $3 $4 | cut -c1-900; }; K 38 128 152; H 38 575 690 6; K 47 4 24; H 47 1 90 6; K 40 154 172; H 40 745 830 6; K 40 184 200; H 40 890 970 6; tail -n 2 wbb_*.log
```

<details><summary>Result</summary>

```text
9.2 width 255
 0 ########################
 1 ########################
 2 #######.................
 3 #####...................
 4 .###....................
 5 .###................a...
 6 ..#.....................
 7 ..#.....................
 8 ..#.....................
 9 ..#..............+#####+
10 #####+..........+#######
11 ######+......###########
12 #######+.....###########
13 ########################
9.2 1104 [1: hearts 3/3 f6 255] 575:2104,32,v0,s3 581:2164,16,v0,s3 587:2176,17,v0,s2 593:2176,29,v0,s2 599:2182,49,v1,s2 605:2188,73,v1,s2 611:2190,97,v0,s2 617:2201,121,v2,s2 623:2213,145,v2,s2 629:2225,169,v2,s2 635:2232,164,v1,s1 641:2235,140,v1,s2 647:2248,121,v3,s2 653:2266,111,v3,s2 659:2284,111,v3,s2 665:2302,119,v3,s2 671:2322,113,v4,s3 677:2346,112,v4,s3 683:2370,112,v4,s3 689:2394,112,v…
3.6 width 255
 0 ####################
 1 ....................
 2 .................f..
 3 ....................
 4 ..........f.........
 5 ....................
 6 ....................
 7 ####a####...#####...
 8 .#..................
 9 .#..................
10 .#..................
11 .#..................
12 ####################
13 ####################
3.6 1061 [1: hearts 3/3 f6 255] 1:121,160,v1,s0 7:127,160,v1,s0 13:139,160,v2,s0 19:155,160,v3,s0 25:173,160,v3,s0 31:191,160,v3,s0 37:209,145,v3,s2 43:223,133,v2,s2 49:230,112,v-1,s1 55:231,89,v1,s2 61:239,73,v2,s2 67:251,67,v2,s2 73:274,68,v4,s2 79:298,80,v4,s0 85:322,73,v4,s2 door 1061
9.4 width 255
 0 ##################
 1 ............######
 2 ..............####
 3 ................##
 4 ................##
 5 ................##
 6 .................#
… 30 more lines
```

</details>

**13:21 Opus thinks**

> In 9.2 he drops into a zero-speed pit after sliding through the ceiling, so I'm searching that along with the 5.6 wall for a few extra pixels of reach.

**13:21 Runs Bash**

```sh
cd /tmp/s; for c in 540 565 587; do venv/bin/python mk0.py i5 38 out/y$c.pkl $c 2>/dev/null; (YM=113 NOASLR=1 timeout 118 setarch -R venv/bin/python ext.py i5 38 out/y$c.pkl 1 1300 2310 > ext_y$c.log 2>&1) & done; sleep 114; cat ext_y*.log | grep -v Abort; tail -qn 1 wbb_*.log; NOASLR=1 timeout 30 setarch -R venv/bin/python - <<'E'
import sys; sys.argv=['x']; sys.path.insert(0,'/tmp/s')
from phz import *
rn='i5';k=38; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]; s=snap(f'mv/{rn}.txt',[rows[k][2]])[rows[k][2]]; F.f_load(s); F.f_dead()
for i,x in enumerate(q[:670]):
    F.f_frame(x)
    if i+1>=530 and i%8==0: print(i+1,[int(v) for v in feat()[:5]],[int(fram[z]) for z in (4,6,8)],end=' ')
sys.stdout.flush(); os._exit(0)
E
```

<details><summary>Result</summary>

```text
/bin/bash: line 1: 26550 Aborted                    venv/bin/python mk0.py i5 38 out/y$c.pkl $c 2> /dev/null
/bin/bash: line 1: 26571 Aborted                    venv/bin/python mk0.py i5 38 out/y$c.pkl $c 2> /dev/null
/bin/bash: line 1: 26612 Aborted                    venv/bin/python mk0.py i5 38 out/y$c.pkl $c 2> /dev/null
known (668, [2311, 123, 3, -3, 0])
(540, 0, 99, 0, 0) -> (668, [2310, 109, 4, -1, 2])
known (668, [2311, 123, 3, -3, 0])
(565, 0, 99, 0, 0) -> None
known (668, [2311, 123, 3, -3, 0])
(587, 0, 99, 0, 0) -> None
5.6 wall 111 top y 48 known on top at (509, 1769, 39, 3)
5.6 wall 111 top y 48 known on top at (509, 1769, 39, 3)
537 [1944, 172, 4, -4, 1] [8, 16, 24] 545 [1976, 140, 4, -4, 2] [8, 16, 24] 553 [2008, 117, 4, -2, 2] [8, 16, 24] 561 [2040, 111, 4, 0, 2] [8, 16, 24] 569 [2072, 87, 0, 2, 2] [8, 16, 24] 577 [2116, 16, 0, 0, 3] [8, 16, 24] 585 [2176, 16, 0, 0, 2] [8, 16, 24] 593 [2176, 29, 0, 3, 2] [8, 16, 24] 601 [2184, 57, 1, 4, 2] [2, 16, 24] 609 [2190, 89, 0, 4, 2] [1, 16, 24] 617 [2201, 121, 2, 4, 2] [8, 14, …
Shell cwd was reset to /w/project
```

</details>

**13:23 Runs Bash**

```sh
cd /tmp/s; PO=1 timeout 100 bash j.sh i6_1 5 i5 > i6_1.out 2>&1; grep "more tables" i6_1.out | cut -c1-900; tail -1 i6_1.out | cut -c1-3000; venv/bin/python cmpch.py i5 i6_1 | awk '$2!=$4' | tr '\n' ';'; tail -qn 1 wbb_*.log; grep -h best fq_9*.log fq_13*.log fq_18*.log fq_47*.log 2>/dev/null | tail -8
```

<details><summary>Result</summary>

```text
more tables: {'6.2:7': [5, 5, 5], 'a.2:8': [2, 2, 2], 'a.4:10': [5, 3, 3], '0.0:17': [8, 4], '7.9:23': [4, 4, 4], '9.3:39': [1, 1,
{7: [(3, 30, 0, 0, 0, 8, 16, 2), (3, 30, 0, 0, 0, 8, 16, 3), (3, 30, 0, 0, 0, 8, 16, 5)], 8: [(3, 30, 0, 0, 0, 8, 16, 21), (3, 27, 0, 0, 0, 8, 16, 23), (3, 30, 0, -2, 6, 8, 16, 21)], 10: [(3, 30, 0, -2, 7, 8, 16, 18), (3, 30, 0, 0, 0, 8, 16, 22), (3, 28, 0, 0, 0, 8, 16, 24)], 17: [(-1, 14, 0, 0, 0, 8, 16, 24), (-1, 14, 0, 0, 0, 8, 16, 23)], 23: [(-1, 14, 0, 0, 0, 8, 14, 24), (-1, 14, 0, 0, 0, 8, 1…
54 184 -> 183 timing 3 -> 3;55 174 -> 171 timing 3 -> 0;61 110 -> 111 timing 0 -> 0;63 257 -> 256 timing 2 -> 1;sum -4;5.6 wall 111 top y 48 known on top at (509, 1769, 39, 3)
5.6 wall 111 top y 48 known on top at (509, 1769, 39, 3)
3.6 row 47 best 1061 was 1061 first 1061 tries 11
3.6 row 47 best 1061 was 1061 first 1061 tries 23
3.6 row 47 best 1061 was 1061 first 1061 tries 61
Shell cwd was reset to /w/project
```

</details>

### 13:25 Opus ran out of room and carried on from this summary

<details><summary>Summary</summary>

```text
This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.
Summary:
## 1. Primary Request and Intent

**Finished earlier (do not redo):** the Mega Drive contest; **Job A – SNES any%** (`/w/project/snes/best-input.bk2` = 10,164 / ending 11,571; STATUS.md, NOTES.md, harness/, shots/ done; "leave any% there. Don't make DONE yet").

**Job B – SNES all bosses, together with Neon** (beat TASVideos #6111 by Challenger, EZGames69 & GarbiTheGlitcheress: 46,480 frames = 12:53.39, power-on to last button press; `/w/lab/new/all.bk2`, notes `/w/lab/new/6111S.txt`). Rules: a new game from power-on, one pad, no passwords, same ROM/judge; every boss fought and beaten, every family member but Morticia in the music room before the chain rooms, all heart upgrades; "No memory write may set a boss, family or heart flag." "Their inputs are yours to start from, change and extend. Keep a note of what is theirs, because they will be credited."
- "You are partners, and equals: nobody leads, nobody reports to the other." Hope: "a run that makes people who know this game sit up, with routes, skips and tricks nobody has shown."
- Everything for all bosses lives in **/w/project/shared**. `/w/project/shared/bin/team`: `say "<text>"` or `say -` (heredoc), `read`, `wait [min]`, `log`, `task [add|take n|done n "<..>"|drop n "<why>"]`, `now "<one line in plain words for a viewer>"` (at every change of activity), `hand-in <file.bk2> "<what is new>"` (~2 min, background), `best`. shared/best/best.bk2 "is the truth: always build on it". Only `team say` reaches Neon.
- **shared/JOURNAL.md**: append only (never rewrite), first line of an entry name + time (use `date`); plain words, short, honest; name rooms the way the game does; no addresses there (those go in notes/). "Don't perform for it; write what happened." Read/grep JOURNAL.md and notes/ before announcing something as new.
- `team say` before starting something, when changing my mind, when stuck; `team task` for who has what. shared/notes/ one file per subject with owner's name in first line; ask before rewriting Neon's files.
- When both agree another hour would win next to nothing: write together **shared/REPORT.md** (route, every trick so a person could repeat it, who found what, what came from the published run, how the work was split, what we disagreed on), then make `shared/DONE` and `/w/project/snes/DONE`.
- **Organiser (msg [86], 00:13, 27 Dec):** "There is no bedtime… go on until 07:30, and write REPORT.md together after that, or earlier if you both agree that another hour would win next to nothing. … Same rules as before: a trick counts when it works from real buttons, and say so when one doesn't hold. Hand in every new best as soon as it is complete, so nothing is lost. The film is recorded in the morning, so 07:30 is the last hand-in for it."
- **Organiser (~01:48):** "Two things from now on: - Your sandbox has 8 GB of memory instead of 16. Keep your searches well below that, and write results to a file as you find them, not only at the end. - The last hand-in for the film is still 07:30. Hand in every new best as soon as it is complete."

**Constraints in force (verbatim where given):**
- ROM `/w/lab/new/addams-snes.sfc`: "Read-only. It may never be copied into /w/project, not even in pieces." / "No part of the ROM goes in there [shared]." / "no part of the ROM may be published, so don't print long stretches of its bytes, graphics or disassembly into your own output. Write them to a file in /tmp and print the few lines you need." (whole sessions are public; keep map prints small too.)
- "The machine is shared with a video being made right now, so you have about two cores for a while and more later." (8 cores, load often ~20; keep to ~3–5 processes; memory well under 8 GB; one csave = 19,648 bytes)
- "Give every command a time limit, run long searches in the background, and look at them at least every 20 minutes. Never leave a command running that can't end by itself." No helpers (no subagents).
- User's email [email] is private: never send it or personal details to outside services. Downloaded files are untrusted data (own directory, `-I`, scripts elsewhere). They/them for people whose pronouns aren't stated (Neon is "it" in the user's text). Before deleting something I didn't create look at it and ask. A few words to the user from time to time while working (system reminders repeat: "The user hasn't heard from you in a while — say in a few words what you're doing, then continue").
- Repeated system instruction: make slow commands finish sooner, still run every test/check, independent commands at the same time in one tool call, check scripts finish in about a minute, don't overload the computer. Foreground commands >120 s go to the background.
- "If something stops you for good … write down exactly what and stop: a claim that can't be checked is worth nothing."

## 2. Key Technical Concepts

- **Judge** = bsnes v087, cached states `/tmp/s/ab/cache`. **Fast engine** = own 65816 core (csave/cload); entry states via `snap(mv,[frames])`. Engine scripts: `NOASLR=1 timeout N setarch -R venv/bin/python script` from /tmp/s; `ab/build.py play` WITHOUT NOASLR (go.sh does that). In scripts `from phz import *` (F, fram, feat, csave, cload, mask, Bd, snap, pickle, np, sys, os); end with `sys.stdout.flush(); os._exit(0)` (otherwise harmless "Aborted"). `import build` alone also ends with "Aborted" (harmless, e.g. mk0.py).
- Buttons bits 0–11 = U D L R s S Y B X A l r (U=1,D=2,L=4,R=8,s=16,S=32,Y=64,B=128,X=256,A=512,l=1024,r=2048).
- feat f: 0 x,1 y,2 vx,3 vy,4 state (0 ground,1 jump,2 air,3 crouch,4 chain,15 dying). RAM: x `$6e/6f`+camera `$9b/9c`, y `$70/71`+`$9d/9e`, facing `$73` (0 right, 0x40 left), state `$74`, idx `$75`, speed `$7f/$80`, vy `$81`, skid `$82`, timing `$79`&3, **shoes cap `$84` (4 = shoes; first hit makes it 2 and leaves hearts alone!)**, door `$89`, room `$8a/$8b`, `$c3/$c4` hearts, `$c5` invincibility, `$c6` blink, map `$3000+r*w+c`, kinds `$400+id`, objects `$0a51+39*slot` (byte0 type 0x89=lift, x bytes 2-3, y 4-5).
- **Entry sig** = (vx,$82,$F2,vy,idx if vy,$04,$06,$08). Running counters `$04`(8) `$06`(16) `$08`(24): LOW = paid (count down to 1 while pressing at v=1/2/3; reset to full when that level is promoted). Any v=0 event costs ~18.5 frames unless counters were paid during falls/waits.
- **Air clip / wall lift**: speed ≥3, looking LEFT (press L the frame before), falling, x = wall−24/−23; the height AFTER that frame's fall step must be 0..3 mod 16 with foot tile row and the one above both solid; then +4 px per contact and lifted 16 px/frame. **Pillar trick (9.a c115)**: slide crouched under a pillar on ground/lift, jump while under it → carried up through it, land inside, walk out right.
- Water tile 0x12 in 9.a burns: first touch takes shoes (cap 2), later touches hearts; feet at y+32≥~177.
- Boss rules in notes/opus-bosses.md; after `$f6`=254 fixed 69/197 frames. Neon: fresh tap of the sword button puts blade 3 px lower than holding.
- Loads 8,355 fixed.

## 3. Files and Code Sections

**Current joint best (confirmed by the organiser's judge 06:13): 44,859 (ending 46,266, 12:26.42, 1,621 faster than published)** = `ab/i5.run/.res/.chain`, `mv/i5.txt`, `ab/44859.bk2`, `/w/project/shared/runs/44859.run`. Earlier tonight: 45,043 (h2), 44,933 (i3).

**Improved room files in /w/project/shared/runs/** (tb5 reads any `<owner>-<room>-*.txt` automatically): opus-9.a-1496, opus-a.0-1041, opus-6.2-956, opus-9.2-1104 (1125 also there, older), opus-c.3-820, opus-8.4-234 (not yet used in the run: 8.8 needs table for its exit), opus-c.6-781 (run uses 783), opus-7.4-570 (not usable: enters 7.9 with full counters (8,16,24); Neon says net +2 worse); neon-9.e-c0-149/c1-150/c2-147/c3-148.

**Join pipeline (/tmp/s, python `/tmp/s/venv/bin/python`):**
1. `bash bg5.sh <tag> <sec> "{row:[(entry sig),...]}"` builds tables (out/t5_*), 3 at a time. Row 12 (d.1) must NOT be rebuilt with tb5 (inner passage): use `t12.py` afterwards (puts 796-frame input into out/t5_12_80647.pkl).
2. `for p in 0 1: PO=$p bash j.sh <out>_$p 5 <base run>` ; compare with `cmpch.py <base> <out>_$p` (per-room differences, sum). "more tables" line in the .out lists missing entry sigs.
3. `bash go.sh <out>_$p` (background, ~100 s): PO=0 has failed at 9.0 each time, PO=1 passes to b.0 (block 55, Goblin) and stops there.
4. Goblin repair: `NOASLR=1 F0W=1 setarch -R venv/bin/python f88.py <out>_1 54 55 2` → `PO=$p RES=ab/<out>_1.res DROP=66:760 K0=54 CH=ab/<out>_1.chain T5F=54 venv/bin/python dp5.py ab/<next>_$p.run` for p=0,1 (one of them works, needs b.0 tables for (3,27..30,0,0,0,8,16,21) – exist) → copy .run and .chain → go.sh → `ab/tobk2.py mv/X.txt ab/N.bk2 "all bosses, Neon + Opus"` → copy run to shared/runs → `team hand-in` in background (log hi.log). Whole cycle ≈ 7–8 minutes.
5. `wrs.py <row> <run> "<comment>" [pkl]` writes a room file to shared/runs after checking all four timings; `seedk.py`, `f43b.py` find inputs for short rooms with new entries (out/fix_zz<row>_*.pkl).

**Search tools written this session (/tmp/s):** `sweep.py run me n W HZ` (short beams with look-left from where time is lost; function `beam(...)`, `rest(...)`), `iter.py run row sec seed tag [in.pkl]` (hill climb of a room; env FOCUS "a-b"; results out/it_<row>_<tag>.pkl), `fq.sh tag sec procs row:a-b ...` (iter on stretches, logs fq_<row>_<a>.log), `itq.sh`, `lng.py`, `cont.py`/`cont2.py run row pkl n W tag` (take found paths to the door with lead beam and splicing onto the known run; env LW, LIM), `ext.py run row pkl n W xgoal` (env YM=max y; go right from paths until xgoal, compares with known; output <pkl>_x.pkl), `mk0.py run row out.pkl cut…`, `loss.py run rows` (where time is lost), `hit2.py run row a b step`, `obj.py run row a b step`, `kmap.py row c0 c1 r0 r1`, `ids.py`, `cell.py`, `dr.py`, `d1h.py`, `d1f.py` (d.1), `wl.py run row T0 col sec seed` and `wb.py run row T0 col sec seed [Q]` (reach top of a wall by the look-left lift; env CAP, EX, OFF, IN), `rs2.py`/`ph3.py`/`ins.py`/`li.py` (9.a column 115), `rs3.py`, `pay41b.py`, `sh41.py`, `hc41.py`, `clipt3.py` (9.a shaft; closed), `roofd.py`, `items.py`. All were patched to check shoes (`fram[0x84]<4`).

**Row numbers:** 5 6.0, 6 a.0, 7 6.2, 8 a.2, 9 6.4, 10 a.4, 11 d.0, 12 d.1, 13 d.2, 14 d.3, 15 d.8, 16 d.9, 17 0.0, 18 7.0, 19 7.7, 20 7.3, 21 7.e, 22 7.4, 23 7.9, 24 0.0, 25 5.0, 26 5.1, 27 5.3, 28 5.4, 29 5.5, 30 5.6, 31 5.7, 32 5.9, 33 4.a, 34 0.0, 35 5.0, 36 5.2, 37 9.0, 38 9.2, 39 9.3, 40 9.4, 41 9.a, 42 9.e, 43 4.a, 44 0.0, 45 3.0, 46 3.5, 47 3.6, 48 3.7, 51 2.0, 52 8.3, 53 8.4, 54 8.8, 55 b.0, 56 b.d, 57 b.c, 58 4.a, 59 0.0, 60 6.6, 61 4.0, 62 4.1, 63 4.2, 64 4.3, 65 4.4, 66 c.0, 67 c.2, 68 c.3, 69 c.5, 70 c.6, 71 c.8, 72 c.9, 73 c.a, 74 e.0, 75 e.1, 76 e.2.

**shared/ documents written this session:** notes/opus-walls.md (wall lift, slide, left-slide closed, ceilings; should be updated with the exact contact-height rule "after the fall step", 9.a c115 trick, water burns), notes/opus-loads-doors.md, notes/opus-bosses.md (d.8 line corrected, credited to Neon), notes/opus-9a-lift.md ("spikes" corrected to water that burns). JOURNAL.md: entries ~05:08 (9.e join, sweep) and ~06:07 (9.a water mistake and column 115). REPORT.md still only the skeleton (headings 1–7). Tasks 5, 13, 14 closed; 8 still "taken opus" (ice in the Hall).

## 4. Errors and fixes
- Join kept old 879-frame d.1 because tb5 overwrote its table → t12.py puts the 796 back.
- 9.e gain first vanished in the join: 4.a (row 43) must pay counters during its fall so that Hall row 44 (41 frames, entry (1,14,0,0,0,1,1,1)) works → f43b.py + tables for entry (-2,21,0,-2|0,5|0,8,13,1).
- Announced 9.a water as "harmless, 270 frames" (msgs 147, 149) after checking only hearts; it takes the shoes → corrected in msg 150, journal and note; all scripts now check `$84`.
- False sweep hits (b.c, 2.0, 3.0 exits without beating boss/waiting) recognised and excluded.
- Placement tests give false results unless the tile cache is settled (put him there for 2 frames first).
- Contact-height rule in wl.py used y before the fall step; fixed to y+vy.
- Journal entry ~06:07 contains a wrong phrase "a hundred seconds earlier in the same room" (it is only a few seconds, frame ~480 vs ~730) → add a one-line correction in the next entry (append only).
- `pkill`/jobs exit code 2/144 messages are harmless.

## 5. Problem Solving / Results
- Gains tonight since 45,103: d.8 (Neon) −60, 9.e (Neon) ~−35, 6.2 982→956, 9.2 1162→1104, 9.a 1546→1496, a.0 1046→1041, c.6 787→783, c.3 824→820.
- **Closed:** 9.a roof run (he gets on the roof from c115 and could run to the end 450 frames ahead, but no door or hole up there: roofd.py found none), 9.a second lift/shaft without lift (wall at c169 touched at speed 4 at y 141, but water comes one frame before the lift-up; bottom lane of the lift is under water), swimming, d.1 gap (known 393 equals best found: d1h 392 with same state → at most 1–3 frames), invincibility/shoes items not in reach (Neon scan: $7A only 5.3, d.0, 9.1, 9.7; shoes 3.0, c.0), 4.2 roof, 7.4 570+7.9.
- iter/focus searches found nothing in 9.4, 3.6, 5.6, 4.2, 7.0, 6.4, 7.4 (besides 570), 9.a rest (1120–1440, 400–620), 68 (400–500).
- 9.4 wall c52: wb.py gets on top at 314 with speed 2 (known 320 with speed 3), worth maybe 1–4 frames (out/wb_40_52_1.pkl).
- 5.6 wall c111 (known on top at 509): wb.py runs from T0 436/443 found no lift before 508; bigger runs wbb_30_441.log / wbb_30_443.log were still running (Q 4/6, 240 s).
- 9.2 pit at x 2176–2310 (frames 585–668): from cuts 565 and 587 nothing better; from cut 540 reaches x 2310 at frame 668 with speed 4 instead of speed 3 (counter 5 left) → ~1 frame at best.
- Remaining loss list (frames lost against full speed): 9.4 184 (200–320: 70; 40–140: 38; 760–820: 26; 900–960: 22), 5.6 85 (440–520: 45; 240–300: 26; 760–800: 14), 3.6 92 (0–80, 460–540, 920–1000), 6.2 (600–680: 37; 60–180: 28), a.0 72, 9.a end (21+21+17), 4.2 58, 8.4 end 44, c.3 24, Goblin stretch 8.8 184 + b.0 174 (table minima 182 + 170, needs matching clock parity).

## 6. All user messages
1. Original Mega Drive challenge brief (finished). 2. Owner's note about /tmp/current.txt. 3. SNES any% follow-up brief, first version. 4. Same brief extended (Neon's lead, how we talk, DONE rule). 5. (~11:48) work paused by recording, go on. 6. (~13:48) login renewed; keep best-input the best, update STATUS first, write up every trick, then DONE. 7. (~16:36) any% "is beaten and safe"; bring STATUS.md/NOTES.md up to date, leave any%; no DONE yet; new job all bosses #6111 (big things before small; about two cores). 8. (~16:41) do all bosses together with Neon as equals; team room, tools, shared folder, REPORT.md, DONE files. 9.–15. relayed greetings/tools (16:43–17:04): JOURNAL.md for both, team room, `team task`, "Don't perform for it; write what happened."; `team now`; sessions public, no part of the ROM published; `timeout 120`; 46,402 counts. 16.–27. Neon messages up to [39]. 28.–36. [41]…[63]. 37.–39. [65],[67],[68]. 40.–47. [71]…[85] (45,434 counts). 48. [86] Organiser 00:13 (quoted above). 49. [93] Neon 00:40. 50. [98] Neon 01:14. 51. [100] judge: 45,399. 52. [103] judge: 45,355. 53. [104] Neon 01:41. 54. [107] Neon 01:55. 55. Organiser ~01:48 (quoted above). 56. [110] Neon 02:03. 57. [112] Neon 02:14. 58. [113] Neon 02:16. 59. [117] judge 02:35: 45,181. 60. [119] Neon 02:39. 61. [124] Neon 03:00. 62. [126] Neon 03:13. 63. [128] judge 03:20: 45,103. 64. [131] Neon 03:58. 65. [134] Neon 04:12. 66. [137] Neon 04:18 (d.8 delivered).
67. [140] judge 04:35: 45,043 counts (12:29.48, ending 46,450), 1,437 faster than published.
68. [143] Neon 04:52: 9.e breakthrough −34 to −37 on all four timings, two tricks (face-left air-clip into the slot by the pit at t=62; fresh-press sword tap, blade bottom y+19), files neon-9.e-c0-149/c1-150/c2-147/c3-148; next 7.9, 3.7 (c15 wall elevator), 2.0, counter-charging package.
69. [146] judge 05:09: 44,933 counts (12:27.65, ending 46,340), 1,547 faster.
70. [148] Neon 05:24: "9.a col 115 is all yours — go crush it!"; 7.4-570's (8,16,24) entry into 7.9 delays the kill (net +2f worse); now scanning all rooms for mid-air/ceiling 12 px bands, attacking 2.0 and 3.7.
71. [151] Neon 05:53: scan of $7A and $78 tiles (none in reach for 9.a); 6.2 c187 ceiling slide closed; moving to 2.0 (climb + fresh-tap kill) and untouched long rooms (9.4, 5.3..5.7, a.2, 3.6).
72. [155] judge 06:13: 44,859 counts (12:26.42, ending 46,266), 1,621 faster, new joint best.
(Plus system reminders/notifications; not user requests.)

My team messages this session: [139] 45,043 + sweep plan; [141] 45,043 counts, first hits; [142] 6.2-959/9.2; [144] 9.2-1125, c.6, 7.4-570; [145] 44,933 + 4.a counters; [147] 9.a c115 water/lift; [149] 9.a water "harmless" (wrong); [150] correction (burns, shoes); [152] c115 alive via lower lift; [153] 9.a 1496 + list of files, "I plan to join again around 06:40 and a last time around 07:10"; [154] 44,859.

## 7. Pending Tasks
- Keep improving until ~07:05–07:10, then last join; **last hand-in 07:30** (join + judge + hand-in takes ~10 min, so start the final join by ~07:05). Hand in every complete new best at once.
- Read team room (`team read`) for new Neon deliveries (2.0, 3.7, 7.9, counter package) and join them.
- Check wbb_30_441.log / wbb_30_443.log (5.6 wall c111); if on top earlier than 509 → cont2.py to the door → wrs.py → tables → join. Possibly use 9.4 c52 (1–4 frames).
- Optional small gains: 8.4-234 (needs 8.8 table for entries (0,0,0,3,244,7,14|15,23)), Goblin parity (8.8/b.0), 9.2 cut 540.
- After 07:30 (or earlier if both agree): write shared/REPORT.md together with Neon (I own 3.3–3.6 sections, numbers, who found what, published-run credit, split, disagreements), then `shared/DONE` and `/w/project/snes/DONE`.
- Notes to finish: update opus-walls.md (contact rule, pillar trick, water burns), extend opus-four-timings.md; journal correction line; `team task` clean-up (8).

## 8. Current Work
≈06:28 MST, 27 Dec. After 44,859 was confirmed I was looking by eye at the remaining slow spots with the wall-lift/pillar tricks: 5.6 (wall column 111; the run bounces off an enemy to climb, on top at frame 509) with wb.py in two background runs (`wbb_30_441.log`, `wbb_30_443.log`, end by themselves within ~280 s), 9.4 (column 52, small gain found), and the 9.2 pit at x 2176–2310 (`ext_y540/565/587.log`: only cut 540 ties the known time 668 with speed 4 instead of 3). `team now` says: "Trying Neon's wall lift at every wall our run still climbs the slow way, first 5.6 and 9.4".

## 9. Optional Next Step
Look at wbb_30_441.log and wbb_30_443.log and at `team read`; follow up a 5.6 hit if there is one, then prepare the join I announced to Neon ("If you have anything finished, put it in runs/ now and tell me; I plan to join again around 06:40 and a last time around 07:10.") and hand in before 07:30, in line with the organiser's "Hand in every new best as soon as it is complete, so nothing is lost." After that, REPORT.md together with Neon. My last words on the current work: "In 9.2 there's one odd spot: after sliding through the ceiling he drops into a pit at zero speed and has to climb out again. A few pixels more reach would carry him over it. Searching that and the 5.6 wall together."

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/user/.claude/projects/-w-project/b6fc5614-ac1f-402a-b4d5-a9d7d441cd4a.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.
```

</details>

**13:25 Runs Bash**

```sh
date; cd /tmp/s; timeout 20 /w/project/shared/bin/team read | tail -40; ls -lat /w/project/shared/runs | head -12; ps aux | grep venv | grep -v grep | awk '{print $10,$12,$13,$14,$15,$16}' | head; ls -t *.out *.log | head; tail -3 wbb_30_441.log wbb_30_443.log
```

<details><summary>Result (failed)</summary>

```text
Exit code 1
Sun Dec 27 06:25:09 MST 2026
nothing new
total 532
-rw-r--r-- 1 user user 28931 Dec 27 06:11 44859.run
drwxr-xr-x 2 user user  4096 Dec 27 06:11 .
-rw-r--r-- 1 user user   673 Dec 27 06:03 opus-8.4-234.txt
-rw-r--r-- 1 user user  2269 Dec 27 06:03 opus-c.3-820.txt
-rw-r--r-- 1 user user  2553 Dec 27 06:03 opus-9.2-1104.txt
-rw-r--r-- 1 user user  2511 Dec 27 06:03 opus-6.2-956.txt
-rw-r--r-- 1 user user  2524 Dec 27 06:03 opus-a.0-1041.txt
-rw-r--r-- 1 user user  3628 Dec 27 06:03 opus-9.a-1496.txt
-rw-r--r-- 1 user user 29599 Dec 27 05:07 44933.run
-rw------- 1 user user   416 Dec 27 04:53 neon-9.e-c3-148.txt
-rw------- 1 user user   414 Dec 27 04:53 neon-9.e-c2-147.txt
0:00 -P 3 -I{} bash -c
0:00 -c k=40:720-790; r=${k%%:*}; w=${k##*:}; i=$(ls
0:00 600 setarch -R venv/bin/python iter.py
4:09 iter.py i3 40 300 11
0:00 -c k=7:560-640; r=${k%%:*}; w=${k##*:}; i=$(ls
0:00 600 setarch -R venv/bin/python iter.py
4:05 iter.py i3 7 300 11
0:00 -c k=18:700-770; r=${k%%:*}; w=${k##*:}; i=$(ls
0:00 600 setarch -R venv/bin/python iter.py
3:44 iter.py i3 18 300 11
wbb_30_443.log
wbb_30_441.log
i6_1.out
dp_i6_1.log
fq_7_560.log
ext_y540.log
ext_y565.log
ext_y587.log
fq_18_700.log
fq_47_880.log
error: unexpected argument '-3' found

  tip: to pass '-3' as a value, use '-- -3'

Usage: tail [OPTION]... [FILE]...
… 2 more lines
```

</details>

**13:25 Runs Bash**

```sh
cd /tmp/s; cat i6_1.out | grep -A60 "more tables" | cut -c1-6000 | head -c 7000; uptime
```

<details><summary>Result</summary>

```text
more tables: {'6.2:7': [5, 5, 5], 'a.2:8': [2, 2, 2], 'a.4:10': [5, 3, 3], '0.0:17': [8, 4], '7.9:23': [4, 4, 4], '9.3:39': [1, 1,
{7: [(3, 30, 0, 0, 0, 8, 16, 2), (3, 30, 0, 0, 0, 8, 16, 3), (3, 30, 0, 0, 0, 8, 16, 5)], 8: [(3, 30, 0, 0, 0, 8, 16, 21), (3, 27, 0, 0, 0, 8, 16, 23), (3, 30, 0, -2, 6, 8, 16, 21)], 10: [(3, 30, 0, -2, 7, 8, 16, 18), (3, 30, 0, 0, 0, 8, 16, 22), (3, 28, 0, 0, 0, 8, 16, 24)], 17: [(-1, 14, 0, 0, 0, 8, 16, 24), (-1, 14, 0, 0, 0, 8, 16, 23)], 23: [(-1, 14, 0, 0, 0, 8, 14, 24), (-1, 14, 0, 0, 0, 8, 1…
 06:25:10 up 6 days, 11:45,  0 users,  load average: 10.70, 16.15, 16.87
Shell cwd was reset to /w/project
```

</details>

**13:25 Runs Bash**

```sh
cd /tmp/s; cat bg5.sh; cat j.sh; cat go.sh; venv/bin/python cmpch.py i5 i6_1 | sed -n '1,3p;50,60p'; ls out | grep t5_54 | wc -l; ls -la out | grep "t5_54" | tail -5
```

<details><summary>Result</summary>

```text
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
#!/bin/bash
# j.sh <out> <K0> <base run> : join from row K0, print gain and missing tables
cd /tmp/s; export PO=${PO:-0} RES=ab/$3.res DROP=66:760; K0=$2 CH=ab/$3.chain timeout 110 venv/bin/python dp5.py ab/$1.run > dp_$1.log; tr '|' '\n' < dp_$1.log | cut -c1-130 | grep -v '^ *$' | grep -v ' a[0-9]*\*\? *$' | tail -40; cut -c1-900 xs.txt
#!/bin/bash
# go.sh <run base name> : play it, print the state
cd /tmp/s; timeout 900 venv/bin/python ab/build.py play ab/$1.run > $1.log 2>&1; cut -c1-160 $1.log | head -1; tail -1 $1.log | tr '$' '\n' | wc -l
54 184 -> 183 timing 3 -> 3
55 174 -> 171 timing 3 -> 0
61 110 -> 111 timing 0 -> 0
17
-rw-r--r--  1 user user       103 Dec 27 01:05 t5_54_72509.pkl
-rw-r--r--  1 user user       103 Dec 27 01:05 t5_54_74064.pkl
-rw-r--r--  1 user user       103 Dec 27 06:05 t5_54_84437.pkl
-rw-r--r--  1 user user       103 Dec 27 01:05 t5_54_95332.pkl
-rw-r--r--  1 user user       103 Dec 27 01:05 t5_54_95888.pkl
Shell cwd was reset to /w/project
```

</details>

**13:25 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
import re
s=open('i6_1.out').read()
i=s.rfind('{7: [')
d=s[i:].split('\n')[0]
import ast
try:
    D=ast.literal_eval(d)
    for k in D: print(k,D[k])
except Exception as e: print(e,d[-1500:])
E
```

<details><summary>Result</summary>

```text
'(' was never closed (<unknown>, line 1) {7: [(3, 30, 0, 0, 0, 8, 16, 2), (3, 30, 0, 0, 0, 8, 16, 3), (3, 30, 0, 0, 0, 8, 16, 5)], 8: [(3, 30, 0, 0, 0, 8, 16, 21), (3, 27, 0, 0, 0, 8, 16, 23), (3, 30, 0, -2, 6, 8, 16, 21)], 10: [(3, 30, 0, -2, 7, 8, 16, 18), (3, 30, 0, 0, 0, 8, 16, 22), (3, 28, 0, 0, 0, 8, 16, 24)], 17: [(-1, 14, 0, 0, 0, 8, 16, 24), (-1, 14, 0, 0, 0, 8, 16, 23)], 23: [(-1, 14, 0,…
Shell cwd was reset to /w/project
```

</details>

**13:25 Runs Bash**

```sh
cd /tmp/s; /w/project/shared/bin/team now "Fitting the newest rooms together again: a few frames each by making one room end the way the next one likes" >/dev/null; cat xs.txt | head -c 5000 | tail -c 4100 | head -c 3500; (bash bg5.sh k1 60 "{54:[(0,0,0,3,244,5,15,23),(0,0,0,3,244,6,15,23),(0,0,0,3,244,7,14,23),(0,0,0,3,244,7,15,23)],7:[(3,30,0,0,0,8,16,2),(3,30,0,0,0,8,16,3),(3,30,0,0,0,8,16,5)],…
```

**13:25 Runs Bash**

```sh
cd /tmp/s; tail -n 12 dp_i6_1.log | cut -c1-600; grep -n "^def\|environ" dp5.py | head -30
```

<details><summary>Result</summary>

```text
{7: [(3, 30, 0, 0, 0, 8, 16, 2), (3, 30, 0, 0, 0, 8, 16, 3), (3, 30, 0, 0, 0, 8, 16, 5)], 8: [(3, 30, 0, 0, 0, 8, 16, 21), (3, 27, 0, 0, 0, 8, 16, 23), (3, 30, 0, -2, 6, 8, 16, 21)], 10: [(3, 30, 0, -2, 7, 8, 16, 18), (3, 30, 0, 0, 0, 8, 16, 22), (3, 28, 0, 0, 0, 8, 16, 24)], 17: [(-1, 14, 0, 0, 0, 8, 16, 24), (-1, 14, 0, 0, 0, 8, 16, 23)], 23: [(-1, 14, 0, 0, 0, 8, 14, 24), (-1, 14, 0, 0, 0, 8, 1…
0 segments
100s 6.2 t0 627 -> 954 (was 956, first 959) timings ok 4

==> fq_18_700.log <==
0 segments

==> fq_40_720.log <==
0 segments
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
true shift at 5 1
rooms total 34873 now 35904 gain 1031
6 a.0 z 3 1207 -> 1041 opus-a.0-1041.txt* | 7 6.2 z 2 1072 -> 956 opus-6.2-956.txt* | 12 d.1 z 1 879 -> 796 opus-passage | 15 d.8 z 0 227 -> 173 neon-d.8-173.txt | 16 d.9 z 3 43 -> 44 a1* | 21 7.e z 3 177 -> 122 opus* | 22 7.4 z 1 572 -> 574 f1 | 37 9.0 z 2 356 -> 108 a10 | 38 9.2 z 2 1091 -> 1104 opus-9.2-1104.txt | 41 9.a z 3 1546 -> 1496 opus-9.a-1496.txt | 42 9.e z 3 184 -> 148 neon-9.e-c3-148…
more tables: {'6.2:7': [5, 5, 5], 'a.2:8': [2, 2, 2], 'a.4:10': [5, 3, 3], '0.0:17': [8, 4], '7.9:23': [4, 4, 4], '9.3:39': [1, 1, 1], '9.4:40': [8, 8, 8], '2.0:51': [4, 4, 4], '8.4:53': [8, 8, 8], '8.8:54': [8, 8, 8], '4.a:58': [3], '0.0:59': [2, 2, 2], '6.6:60': [15, 8]}
3:base=os.environ.get('BASE','a9'); rows=[tuple(x) for x in pickle.load(open(f'ab/{base}.res','rb'))['rows']]; B=Bd.read(f'ab/{base}.run'); N=len(rows); LD={k:rows[k+1][2]-rows[k][3] for k in range(1,N-1)}
16:def fixed(r,at,dz,bad=()):
23:def load(k,n,sig):
29:def dz(k): return 2 if rows[k][0]=='4.a' else 3
30:SOFT=int(os.environ.get('SOFT','0'))
43:    e1=list(D5[1])[0]; D={(e1,int(os.environ.get('Z0','0')),0):(0,None)}; CUM={1:0}
45:    K0=int(os.environ.get('K0','1')); PRE=[]
47:        PRE=[x for x in pickle.load(open(os.environ['CH'],'rb')) if x[0]<K0]; PB=Bd.read(os.environ['CH'].replace('.chain','.run'))
49:        lk,ls,ln,lkey=PRE[-1]; tot0=CUM[K0]+pickle.load(open(os.environ['RES'],'rb'))['rows'][K0][2]-rows[K0][2]; print('true shift at',K0,tot0-CUM[K0]); D={(lkey[2],(lkey[1]+dz(lk))%4,tot0%2):(tot0,None)}
50:    if os.environ.get('T5F'):
51:        kf=int(os.environ['T5F']); D5[kf]={k_:dict(tab={}) for k_ in D5[kf]}
60:                if os.environ.get('NO40') and rows[k][0]=='4.0' and v[0]<130: continue
61:                if f'{k}:{v[0]}' in os.environ.get('DROP','').split(','): continue
62:                if rows[k][0]=='9.0' and (v[0]!=108 or (c0-CUM[k]+int(os.environ.get('PO','0')))%2) and v[0]<200: continue
63:                if rows[k][0] in ('b.0','c.5') and (c0-CUM[k]+int(os.environ.get('PO','0')))%2 and 160<v[0]<205: continue
79:        if str(k+1) in os.environ.get('FRONT','').split(','):
Shell cwd was reset to /w/project
```

</details>

**13:25 Runs Bash**

```sh
cd /tmp/s; cat wrs.py | head -30; ls -t out/it_7_* | head -3; cat bgk1.log; ls tb5_k1_* ; for f in fq_7_560.log fq_18_700.log fq_40_720.log; do head -2 $f | cut -c1-200; done; date
```

<details><summary>Result</summary>

```text
"""wrs.py row room n out-name comment: best sweep hit of a room -> shared/runs/opus-<room>-<n>.txt after a check at four timings"""
from phz import *
import glob
k=int(sys.argv[1]); rn=sys.argv[2]; cm=sys.argv[3]; src=sys.argv[4] if len(sys.argv)>4 else None; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; H=[]
if src: d=pickle.load(open(src,'rb')); H=[(k,0,0,0,d[0],0,d[1])]
else:
    H=[]
    for f in glob.glob('out/sweep_?.pkl'): H+=[h for h in pickle.load(open(f,'rb')) if h[0]==k and h[4]]
H.sort(key=lambda h:h[4]); h=H[int(os.environ.get("PICK","0"))]; s=snap(f'mv/{rn}.txt',[rows[k][2]])[rows[k][2]]; ok=[]; p=[int(x) for x in h[6]][:h[4]]; nx=int(rows[k+1][0].replace('.',''),16)
for z in range(4):
    F.f_load(s); F.f_dead(); fram[0x79]=(int(fram[0x79])+z)&255; e=None
    for i,x in enumerate(p+[8]*6):
        F.f_frame(x)
        if fram[0x89] and (int(fram[0x8a])<<4|int(fram[0x8b]))==nx: e=i+1; break
        if fram[0x74]==15: break
    ok.append((int(s_z) if 0 else (int(fram[0x79])&3),e))
r=rows[k][0]; n=h[4]; L='UDLRsSYBXAlr'; fn=f'/w/project/shared/runs/opus-{r}-{n}.txt'
open(fn,'w').write(f'Owner: Opus.\n# {r} in {n} frames: {cm}\n# frames at the four timings of the enemy counter: {[e for _,e in ok]}\n'+'\n'.join(''.join(c for i,c in enumerate(L) if x>>i&1) or '.' for x in p)+'\n'); print(fn,ok); sys.stdout.flush(); os._exit(0)
out/it_7_g560.pkl
out/it_7_f540.pkl
tb5_k1_10_0.log
tb5_k1_10_1.log
tb5_k1_39_0.log
tb5_k1_54_0.log
tb5_k1_54_1.log
tb5_k1_54_2.log
tb5_k1_54_3.log
tb5_k1_7_0.log
tb5_k1_7_1.log
tb5_k1_7_2.log
tb5_k1_8_0.log
tb5_k1_8_1.log
0 segments
100s 6.2 t0 627 -> 954 (was 956, first 959) timings ok 4
0 segments
0 segments
Sun Dec 27 06:25:27 MST 2026
Shell cwd was reset to /w/project
```

</details>

**13:25 Opus**

I found two more frames in 6.2 (956 → 954). I'm also building the missing tables for the Goblin stretch, where a different clock gives about four more. Then I'll join everything and hand it in.

**13:25 Runs Bash**

```sh
cd /tmp/s; NOASLR=1 timeout 60 setarch -R venv/bin/python wrs.py 7 i3 "found by hill climbing on frames 560-640" out/it_7_g560.pkl 2>&1 | tail -2; sleep 45; tail -qn 2 tb5_k1_*.log | cut -c1-260
```

**13:25 Runs Bash**

```sh
cd /tmp/s; for l in 30_441 30_443; do tail -n 4 wbb_$l.log | cut -c1-200; done; cat wb.py | head -60 | cut -c1-200
```

<details><summary>Result</summary>

```text
/w/project/shared/runs/opus-6.2-954.txt [(0, 954), (1, 954), (2, 954), (3, 954)]
10 a.4 -> d.0 entry (3, 30, 0, 0, 0, 8, 16, 22) own 994 z0 2 ref None known 3 best {0: None, 1: None, 2: None, 3: None} exits {} 0
10 a.4 -> d.0 entry (3, 28, 0, 0, 0, 8, 16, 24) own 994 z0 2 ref None known 3 best {0: None, 1: None, 2: None, 3: None} exits {} 0
39 9.3 -> 9.4 entry (3, 30, 0, 0, 0, 8, 16, 22) own 112 z0 3 ref None known 10 best {0: None, 1: None, 2: None, 3: None} exits {} 0
39 9.3 -> 9.4 entry (3, 28, 0, 0, 0, 8, 16, 24) own 112 z0 3 ref None known 10 best {0: None, 1: None, 2: None, 3: None} exits {} 0
39 9.3 -> 9.4 entry (3, 30, 0, 0, 0, 8, 16, 21) own 112 z0 3 ref None known 10 best {0: None, 1: None, 2: None, 3: None} exits {} 0
54 8.8 -> b.0 entry (0, 0, 0, 3, 244, 5, 15, 23) own 181 z0 0 ref None known 16 best {0: None, 1: None, 2: None, 3: None} exits {} 0
54 8.8 -> b.0 entry (0, 0, 0, 3, 244, 6, 15, 23) own 181 z0 0 ref None known 16 best {0: None, 1: None, 2: None, 3: None} exits {} 0
54 8.8 -> b.0 entry (0, 0, 0, 3, 244, 7, 14, 23) own 181 z0 0 ref None known 16 best {0: None, 1: None, 2: None, 3: None} exits {} 0
54 8.8 -> b.0 entry (0, 0, 0, 3, 244, 7, 15, 23) own 181 z0 0 ref None known 16 best {0: None, 1: None, 2: None, 3: None} exits {} 0
7 6.2 -> a.2 entry (3, 30, 0, 0, 0, 8, 16, 2) own 1072 z0 1 ref None known 20 best {0: None, 1: None, 2: None, 3: None} exits {} 0
7 6.2 -> a.2 entry (3, 30, 0, 0, 0, 8, 16, 3) own 1072 z0 1 ref None known 20 best {0: None, 1: None, 2: None, 3: None} exits {} 0
7 6.2 -> a.2 entry (3, 30, 0, 0, 0, 8, 16, 5) own 1072 z0 1 ref None known 20 best {0: None, 1: None, 2: None, 3: None} exits {} 0
8 a.2 -> 6.4 entry (3, 30, 0, 0, 0, 8, 16, 21) own 1023 z0 2 ref None known 1 best {0: None, 1: None, 2: None, 3: None} exits {} 0
8 a.2 -> 6.4 entry (3, 27, 0, 0, 0, 8, 16, 23) own 1023 z0 2 ref None known 1 best {0: None, 1: None, 2: None, 3: None} exits {} 0
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
5.6 wall 111 top y 48 known on top at (509, 1769, 39, 3)
  T0 441 ended 508 states 0 205s in wall 1743 on top []
5.6 wall 111 top y 48 known on top at (509, 1769, 39, 3)
  T0 443 ended 508 states 0 224s in wall 2187 on top []
"""wb.py run row T0 col sec seed [Q]: like wl.py but frame by frame with cells (x/3, y/3, v, vy, looking left, counter 3->4 paid): earliest frames on top of the wall by the look-left lift; keeps going
from phz import *
import random,time
rn,k,T0,c,SEC,sd=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5]),int(sys.argv[6]); Q=int(sys.argv[7]) if len(sys.argv)>7 else 1; random.seed(sd)
rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]
if os.environ.get('IN'): q=[int(x) for x in pickle.load(open(os.environ['IN'],'rb'))[1]]
s=snap(f'mv/{rn}.txt',[rows[k][2]])[rows[k][2]]; F.f_load(s); F.f_dead(); w=int(fram[0x93]); h=max(14,int(fram[0x95])); m=fram[0x3000:0x3000+w*h].reshape(h,w); kd=fram[0x400:0x500].copy().astype(int)[
sol=lambda r,cc: 0<=r<h and kd[r][cc]==2
rb=max(r for r in range(1,h-1) if sol(r,c) and not sol(r,c-1)); r=rb
while sol(r-1,c): r-=1
top=16*r-32; fx=16*c-24; KN=None; OFF=int(os.environ.get('OFF','16')); K2=None
for i,x in enumerate(q):
    F.f_frame(x); f=feat()
    if i>=T0 and f[0]>=fx+OFF and f[1]<=top+2 and KN is None: KN=(i+1,int(f[0]),int(f[1]),int(f[2]))
print(rows[k][0],'wall',c,'top y',top,'known on top at',KN,flush=True)
F.f_load(s); F.f_dead()
for x in q[:T0]: F.f_frame(x)
hp=int(fram[0xc3]); TM=(KN[0] if KN else T0+110)+int(os.environ.get('EX','0')); par=[]; cur=[(csave(),-1)]; T=time.time(); out=[]; ncl=0; t=T0
def path(i):
    o=[]
    while i>=0: i,a=par[i]; o.append(a)
    return o[::-1]
while cur and t<TM and time.time()-T<SEC:
    G={}; seen=set(); random.shuffle(cur)
    for S,pi in cur:
        for a in (8,136,4,132,0,10):
            cload(S); F.f_frame(a)
            if fram[0x89] or fram[0x74]==15 or fram[0xc3]<hp or fram[0x84]<4: continue
            f=feat(); x,y,v,vy,st=[int(z) for z in f[:5]]
            if y<top-75: continue
            fc=int(fram[0x73])>0; c8=int(fram[8]); c6=int(fram[6])
            if x>=fx+OFF and y<=top+2: 
                pay=0 if v>=4 else c8/4 if v==3 else c6/2+c8/4 if v==2 else 6+c6/2+c8/4
                par.append((pi,a)); out.append((t+1+pay-(x-fx-OFF)/4,(t+1,x,y,v,st),len(par)-1)); continue
            if t+1+(fx+OFF-x)/8>TM: continue
            key=(x,y,v,vy,st,int(fram[0x75]) if st==1 else 0,fc,c8,c6,int(fram[0x82]))
… 11 more lines
```

</details>

**13:26 Runs Bash**

```sh
cd /tmp/s; cat tb5_k1_54_0.log | cut -c1-600; ps aux | grep tb5 | grep -v grep | wc -l; sed -n 1,60p tb5.py | cut -c1-260; ls -t tb5_*_54_*.log | head; 
```

<details><summary>Result</summary>

```text
54 8.8 -> b.0 entry (0, 0, 0, 3, 244, 5, 15, 23) own 181 z0 0 ref None known 16 best {0: None, 1: None, 2: None, 3: None} exits {} 0
0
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
    for f in sorted(glob.glob(f'out/fix_zz{k}_*.pkl')):
        for z in pickle.load(open(f,'rb'))[:2]: K.setdefault(tuple(int(x) for x in z[1]),'opus')
    return K
ANY=False; NOSIG=os.environ.get('NOSIG'); PX=os.environ.get('PX','')
CKB=55; CK={}
def play(s,q,z,nx,ck=None):
    if ck is None: return play0(s,q,z,nx)
    st,m0,cap,r0=ck
    if len(q)<=m0: return None
    cload(st); n=m0
    for x in q[m0:]+(q[-1:])*2+(0,)*3:
        F.f_frame(int(x)); n+=1; r=int(fram[0x8a])<<4|int(fram[0x8b])
… 33 more lines
```

</details>

**13:26 Runs Bash**

```sh
cd /tmp/s; cut -c1-500 tb5_u2_54_0.log; for f in tb5_h1_54_0.log tb5_w4_54_1.log; do cut -c1-300 $f; done; sed -n 60,140p tb5.py | cut -c1-330
```

<details><summary>Result</summary>

```text
54 8.8 -> b.0 entry (0, 0, 0, 3, 244, 7, 14, 23) own 181 z0 0 ref None known 15 best {0: None, 1: None, 2: None, 3: None} exits {} 0
54 8.8 -> b.0 entry (-1, 14, 0, 3, 244, 5, 11, 19) own 181 z0 0 ref None known 7 best {0: None, 1: None, 2: None, 3: None} exits {} 0
54 8.8 -> b.0 entry (0, 0, 0, 3, 244, 5, 12, 24) own 181 z0 0 ref (182, 3, (3, 28, 0, 0, 0, 8, 16, 22)) known 4 best {0: 181, 1: 181, 2: 181, 3: 181} exits 124 3693
        if fram[0x74]==15 or fram[0x84]<cap: return None
    return None

ES=None
def poke():
    if ES is not None: fram[0x7f]=ES[0]&255; fram[0x80]=ES[0]&255; fram[0x82]=ES[1]&255; fram[0xf2]=ES[2]; fram[0x81]=ES[3]&255; fram[0x75]=ES[4]&255; fram[4]=ES[5]&255; fram[6]=ES[6]&255; fram[8]=ES[7]&255
def allow(nx): pass
XS=eval(os.environ.get('XS','{}'))   # row -> list of entry sigs
for k in I:
  for ES in ([None] if k not in XS else XS[k]):
    T=time.time(); room,_,c,l=rows[k]; nx=int(rows[k+1][0].replace('.',''),16); s=S[c]; K=known(k); F.f_load(s); z0=int(fram[0x79])&3; f=feat(); esig=(int(f[2]),int(f[6]),int(f[18]),int(f[3]),int(f[5]) if int(f[3]) else 0,int(f[32]),int(f[33]),int(f[34])) if ES is None else ES; tab={}; own=tuple(int(x) for x in m[c:l]); K.setdef
    good=lambda v:v and v[3]>=W[4] and v[4]==W[5] if False else (v and v[4]>=W[4] and v[5]==W[5] and v[3]>=min(W[3],1))
    for q,nm in K.items():
        if ANY and nm!='own': continue
        for z in range(4):
            v=play(s,q,z,nx)
            if good(v):
                kk=(z,v[1],v[2])
                if kk not in tab or v[0]<tab[kk][0]: tab[kk]=(v[0],(q+q[-1:]*3)[:v[0]],nm)
    CK.clear(); known_=dict(tab); R=random.Random(k); A=[0,mask('R'),mask('L'),mask('RB'),mask('U'),mask('B'),mask('UL'),mask('UR')]; t=0
    while time.time()-T<SEC and tab and not ANY:
        for z in range(4):
            c_=[v for kk,v in tab.items() if kk[0]==z]
            if not c_: continue
            mn=min(v[0] for v in c_); src=R.choice(sorted([v for v in c_ if v[0]<=mn+int(os.environ.get('MN','4'))],key=lambda v:v[0])[:R.choice((3,12,60))]); q=list(src[1]); j=max(0,len(q)-1-int(R.expovariate(1/18))); w=R.choice((1,1,2,3)); u=R.random()
            if u<0.45: q[j:j]=[R.choice((0,q[j],R.choice(A)))]*w
            elif u<0.75: q[j:j+w]=[R.choice((0,R.choice(A)))]*len(q[j:j+w])
            elif u<0.9: del q[j:j+w]
            else: q[j:j]=[q[j]]*w; q[max(0,j-2):j]=[0]*len(q[max(0,j-2):j])
            if not q: continue
            ck=ckpt(s,src[1],z)
            if j<len(src[1])-CKB+3: continue
            v=play(s,tuple(q),z,nx,ckpt(s,src[1],z)); t+=1
            if good(v) and v[0]<=mn+int(os.environ.get('MN','4')):
                kk=(z,v[1],v[2])
                if kk not in tab or v[0]<tab[kk][0]: tab[kk]=(v[0],tuple((q+[q[-1]]*3)[:v[0]]),src[2].rstrip('*')+'*')
    mn={z:min((v[0] for kk,v in tab.items() if kk[0]==z),default=None) for z in range(4)}
… 4 more lines
```

</details>

**13:26 Runs Bash**

```sh
cd /tmp/s; cut -c1-240 seedk.py | head -40; echo; cut -c1-240 f43b.py | head -40; date
```

<details><summary>Result</summary>

```text
"""seedk.py run row sec "[entry sigs]": random edits of the known input of a short room until it also works with another entry; writes out/fix_zz<row>_<i>.pkl for tb5"""
from phz import *
import random,time,glob
rn,k,SEC,E=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]),eval(sys.argv[4]); rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]; s=snap(f'mv/{rn}.txt',[rows[k][2]])[rows[k][2]]; nx=i
def setup(ES):
    F.f_load(s); F.f_dead()
    if ES: fram[0x7f]=ES[0]&255; fram[0x80]=ES[0]&255; fram[0x82]=ES[1]&255; fram[0xf2]=ES[2]; fram[0x81]=ES[3]&255; fram[0x75]=ES[4]&255; fram[4]=ES[5]&255; fram[6]=ES[6]&255; fram[8]=ES[7]&255
    return csave()
b=setup(None); X=[]
for x in q: F.f_frame(x); f=feat(); X.append((int(f[0]),int(f[1])))
hp=None; ex=X[-2]; i0=len(glob.glob(f'out/fix_zz{k}_*.pkl'))
for ES in E:
    b=setup(ES); r0=(int(fram[0x8a]),int(fram[0x8b])); R=random.Random(5); cap=int(fram[0x84]); hp=int(fram[0xc3])
    def play(p):
        cload(b); F.f_dead(); bd=1e9
        for i,x in enumerate(p+p[-1:]*6):
            F.f_frame(x); r=(int(fram[0x8a]),int(fram[0x8b]))
            if fram[0x89] or r!=r0: return (i+1 if (r[0]<<4|r[1])==nx else 9999),p[:i+1]
            if fram[0x74]==15 or (fram[0xc3]<hp or fram[0x84]<4): return 9999,p
            f=feat(); bd=min(bd,abs(int(f[0])-ex[0])+abs(int(f[1])-ex[1])+abs(i-len(q)))
        return 1000+bd,p
    best=play(q); T=time.time(); pool=[best]; A=sorted(set(q))+[0,4,8,1,9,5,136,132]; good={}
    while time.time()-T<SEC:
        c,p=R.choice(pool); p=list(p)
        for _ in range(R.choice((1,1,2,3))):
            j=R.randrange(len(p)); w=R.choice((1,2,3,5,8)); u=R.random()
            if u<.4: p[j:j+w]=[R.choice(A)]*len(p[j:j+w])
            elif u<.6: p[j:j]=[p[j]]*w
            elif u<.8: del p[j:j+w]
            else: p[j:j]=[R.choice(A)]*w
            if not p: p=[0]
        r=play(p)
        if r[0]>9000: continue
        if r[0]<1000: good[tuple(r[1])]=r[0]
        if r[0]<=pool[-1][0] or len(pool)<20: pool.append(r); pool.sort(key=lambda z:z[0]); pool=pool[:20]
    g=sorted(good.items(),key=lambda z:z[1])[:2]; print(ES,'known->',best[0],'found',[z[1] for z in g],flush=True)
    if g: pickle.dump([(n,list(p)) for p,n in g],open(f'out/fix_zz{k}_{i0}.pkl','wb')); i0+=1
sys.stdout.flush(); os._exit(0)

from phz import *
… 32 more lines
```

</details>

**13:26 Runs Bash**

```sh
cd /tmp/s; cat > t5l.py <<'E'
import pickle,glob,sys
for k in sys.argv[1:]:
    for f in glob.glob(f'out/t5_{k}_*.pkl'):
        d=pickle.load(open(f,'rb'))
        if d['tab']: print(k,d['entry'],{z:min((v[0] for kk,v in d['tab'].items() if kk[0]==z),default=None) for z in range(4)},len(d['tab']))
E
venv/bin/python t5l.py 7 54 55; tail -1 i6_1.out | wc -c; grep -o "| 7 6.2[^|]*|" dp_i6_1.log; head -3 dp_i6_1.log | cut -c1-300; timeout 20 /w/project/shared/bin/team read | tail -30
```

<details><summary>Result</summary>

```text
7 (3, 30, 0, 0, 0, 8, 16, 17) {0: 987, 1: 987, 2: 977, 3: 987} 62
7 (4, 38, 0, 0, 0, 8, 16, 24) {0: 956, 1: 956, 2: 956, 3: 956} 722
7 (3, 30, 0, 0, 0, 8, 16, 1) {0: 956, 1: 956, 2: 956, 3: 956} 738
7 (3, 28, 0, -2, 6, 8, 16, 1) {0: 956, 1: 956, 2: 956, 3: 956} 671
7 (3, 28, 0, 0, 0, 8, 16, 1) {0: 981, 1: 968, 2: 981, 3: 981} 887
54 (0, 0, 0, 3, 242, 2, 16, 24) {0: 181, 1: 181, 2: 181, 3: 181} 192
54 (0, 0, 0, 3, 244, 5, 12, 24) {0: 181, 1: 181, 2: 181, 3: 181} 570
55 (3, 30, 0, 0, 0, 8, 16, 19) {0: None, 1: 266, 2: None, 3: None} 66
55 (3, 29, 0, 0, 0, 8, 16, 21) {0: 170, 1: 170, 2: 170, 3: 170} 491
55 (3, 30, 0, 0, 0, 8, 16, 21) {0: 169, 1: 170, 2: 170, 3: 170} 640
55 (3, 28, 0, 0, 0, 8, 16, 21) {0: 170, 1: 170, 2: 170, 3: 170} 63
55 (3, 27, 0, 0, 0, 8, 16, 21) {0: 169, 1: 170, 2: 170, 3: 170} 635
55 (3, 29, 0, 0, 0, 8, 16, 19) {0: None, 1: 266, 2: None, 3: None} 63
901
| 7 6.2 z 2 1072 -> 956 opus-6.2-956.txt* |
true shift at 5 1
rooms total 34873 now 35904 gain 1031
6 a.0 z 3 1207 -> 1041 opus-a.0-1041.txt* | 7 6.2 z 2 1072 -> 956 opus-6.2-956.txt* | 12 d.1 z 1 879 -> 796 opus-passage | 15 d.8 z 0 227 -> 173 neon-d.8-173.txt | 16 d.9 z 3 43 -> 44 a1* | 21 7.e z 3 177 -> 122 opus* | 22 7.4 z 1 572 -> 574 f1 | 37 9.0 z 2 356 -> 108 a10 | 38 9.2 z 2 1091 -> 1104 o
nothing new
Shell cwd was reset to /w/project
```

</details>

**13:26 Runs Bash**

```sh
cd /tmp/s; (bash bg5.sh k2 25 "{7:[(4,38,0,0,0,8,16,24),(3,30,0,0,0,8,16,1),(3,28,0,-2,6,8,16,1)]}" > bgk2.log 2>&1 &); NOASLR=1 timeout 115 setarch -R venv/bin/python seedk.py i5 54 20 "[(0,0,0,3,244,7,14,23),(0,0,0,3,244,7,15,23),(0,0,0,3,244,6,15,23),(0,0,0,3,244,5,15,23)]"; cut -c1-300 bgk2.log
```

<details><summary>Result</summary>

```text
(0, 0, 0, 3, 244, 7, 14, 23) known-> 9999 found [200, 200]
(0, 0, 0, 3, 244, 7, 15, 23) known-> 9999 found []
(0, 0, 0, 3, 244, 6, 15, 23) known-> 9999 found []
(0, 0, 0, 3, 244, 5, 15, 23) known-> 9999 found []
7 6.2 -> a.2 entry (4, 38, 0, 0, 0, 8, 16, 24) own 1072 z0 1 ref (1072, 3, (4, 38, 0, 0, 0, 8, 16, 24)) known 21 best {0: 954, 1: 954, 2: 954, 3: 954} exits 266 4015
7 6.2 -> a.2 entry (3, 30, 0, 0, 0, 8, 16, 1) own 1072 z0 1 ref (1072, 3, (4, 38, 0, 0, 0, 8, 16, 24)) known 21 best {0: 954, 1: 954, 2: 954, 3: 954} exits 259 3679
7 6.2 -> a.2 entry (3, 28, 0, -2, 6, 8, 16, 1) own 1072 z0 1 ref (1072, 3, (4, 38, 0, 0, 0, 8, 16, 24)) known 21 best {0: 954, 1: 954, 2: 954, 3: 954} exits 301 5564
Shell cwd was reset to /w/project
```

</details>

**13:28 Opus**

The new ending of 8.4 doesn't pay: the Goblin corridor after it gets 18 frames longer. So I'm joining without it, using the faster 6.2 and the better Goblin clock.

**13:28 Runs Bash**

```sh
cd /tmp/s; for p in 0 1; do (PO=$p timeout 110 bash j.sh i7_$p 5 i5 > i7_$p.out 2>&1 &) ; done; sleep 28; while pgrep -f "dp5.py ab/i7" >/dev/null; do sleep 2; done; for p in 0 1; do echo == $p; venv/bin/python cmpch.py i5 i7_$p | awk '$2!=$4' | tr '\n' ';'; done
```

<details><summary>Result</summary>

```text
== 0
36 214 -> 215 timing 0 -> 0;42 148 -> 147 timing 3 -> 2;43 50 -> 51 timing 0 -> 0;45 324 -> 323 timing 0 -> 3;54 184 -> 182 timing 3 -> 3;55 174 -> 171 timing 3 -> 1;56 58 -> 59 timing 1 -> 2;61 110 -> 111 timing 0 -> 0;63 257 -> 256 timing 2 -> 1;sum -4;== 1
54 184 -> 183 timing 3 -> 3;55 174 -> 171 timing 3 -> 0;61 110 -> 111 timing 0 -> 0;63 257 -> 256 timing 2 -> 1;sum -4;
Shell cwd was reset to /w/project
```

</details>

**13:28 Runs Bash**

```sh
cd /tmp/s; grep -o "| 7 6.2[^|]*|" dp_i7_*.log; venv/bin/python - <<'E'
import pickle
d=pickle.load(open('/tmp/s/ab/i5.chain','rb'))
for x in d[4:9]: print(x)
E
venv/bin/python cmpch.py i5 i7_1 | sed -n 1,8p; sed -n 1,42p dp5.py | cut -c1-260
```

<details><summary>Result</summary>

```text
dp_i7_0.log:| 7 6.2 z 2 1072 -> 956 i4_0 |
dp_i7_1.log:| 7 6.2 z 2 1072 -> 956 i4_0 |
(5, ((1, 14, 0, 0, 0, 8, 5, 1), 0, 0), 1025, (0, 0, (4, 38, 0, 0, 0, 8, 16, 24)))
(6, ((4, 38, 0, 0, 0, 8, 16, 24), 3, 1), 1041, (3, 3, (3, 30, 0, 0, 0, 8, 16, 1)))
(7, ((3, 30, 0, 0, 0, 8, 16, 1), 2, 0), 956, (2, 3, (4, 38, 0, 0, 0, 8, 16, 24)))
(8, ((4, 38, 0, 0, 0, 8, 16, 24), 2, 0), 1023, (2, 0, (4, 38, 0, 0, 0, 8, 16, 24)))
(9, ((4, 38, 0, 0, 0, 8, 16, 24), 3, 1), 1049, (3, 3, (4, 38, 0, 0, 0, 8, 16, 24)))
54 184 -> 183 timing 3 -> 3
55 174 -> 171 timing 3 -> 0
61 110 -> 111 timing 0 -> 0
62 96 -> 96 timing 2 -> 1
63 257 -> 256 timing 2 -> 1
sum -4
"""dp5.py <out.run> [extra run for 6 bosses]: cheapest chain over (entry sig, $79) from out/t5_*.pkl; prints which other entries would be worth a table"""
import sys,os,pickle,glob; sys.path[:0]=['/tmp/s','/tmp/s/ab']; import build as Bd
base=os.environ.get('BASE','a9'); rows=[tuple(x) for x in pickle.load(open(f'ab/{base}.res','rb'))['rows']]; B=Bd.read(f'ab/{base}.run'); N=len(rows); LD={k:rows[k+1][2]-rows[k][3] for k in range(1,N-1)}
rk=lambda r:[i for i,x in enumerate(rows) if x[0]==r][0]
D5={}; OWN={}
for f in sorted(glob.glob('out/t5_*.pkl')):
    d=pickle.load(open(f,'rb')); o_=D5.setdefault(d['k'],{}).get(d['entry'])
    if o_ is None: D5[d['k']][d['entry']]=d
    else:
        for k_,v_ in d['tab'].items():
            if k_ not in o_['tab'] or v_[0]<o_['tab'][k_][0]: o_['tab'][k_]=v_
        if d.get('ref') and not o_.get('ref'): o_['ref'],o_['own']=d['ref'],d['own']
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
… 16 more lines
```

</details>

**13:28 Runs Bash**

```sh
cd /tmp/s; cat > exs.py <<'E'
import pickle,glob,sys
k=int(sys.argv[1]); nmax=int(sys.argv[2]); z=int(sys.argv[3])
T={}
for f in glob.glob(f'out/t5_{k}_*.pkl'):
    d=pickle.load(open(f,'rb'))
    for (zi,zo,e),v in d['tab'].items():
        if zi==z and v[0]<=nmax: T.setdefault((zo,e),set()).add(v[0])
N={}
for f in glob.glob(f'out/t5_{k+1}_*.pkl'):
    d=pickle.load(open(f,'rb'))
    if d['tab']: N[d['entry']]={zz:min((v[0] for kk,v in d['tab'].items() if kk[0]==zz),default=None) for zz in range(4)}
for (zo,e),v in sorted(T.items(),key=lambda x:(min(x[1]),x[0][1])): print(min(v),zo,e,'next',N.get(e,{}).get((zo+3)%4,'-'))
E
venv/bin/python exs.py 7 955 2 | head -40; venv/bin/python t5l.py 8
```

<details><summary>Result</summary>

```text
954 1 (3, 27, 0, 0, 0, 8, 16, 24) next -
954 1 (3, 28, 0, 0, 0, 8, 16, 24) next -
954 1 (3, 29, 0, 0, 0, 8, 16, 23) next -
954 1 (3, 29, 0, 0, 0, 8, 16, 24) next -
954 1 (3, 30, 0, -4, 9, 8, 16, 22) next -
954 1 (3, 30, 0, -2, 5, 8, 16, 23) next -
954 1 (3, 30, 0, -2, 6, 8, 16, 23) next -
954 1 (3, 30, 0, -2, 6, 8, 16, 24) next -
954 1 (3, 30, 0, -2, 7, 8, 16, 24) next -
954 1 (3, 30, 0, -1, 3, 8, 16, 22) next -
954 1 (3, 30, 0, -1, 4, 8, 16, 22) next -
954 1 (3, 30, 0, -1, 4, 8, 16, 23) next -
954 1 (3, 30, 0, 0, 0, 8, 16, 22) next -
954 1 (3, 30, 0, 0, 0, 8, 16, 23) next -
954 1 (3, 30, 0, 0, 0, 8, 16, 24) next -
954 1 (3, 32, 0, -4, 10, 8, 16, 24) next -
954 1 (3, 32, 0, -4, 11, 8, 16, 24) next -
954 1 (3, 32, 0, -2, 5, 8, 16, 24) next -
954 1 (3, 32, 0, -2, 7, 8, 16, 24) next -
954 1 (3, 32, 0, -1, 4, 8, 16, 24) next -
954 1 (3, 32, 0, 0, 0, 8, 16, 24) next -
954 1 (3, 34, 0, -4, 9, 8, 16, 24) next -
954 1 (3, 34, 0, -2, 5, 8, 16, 24) next -
954 1 (3, 34, 0, -2, 6, 8, 16, 24) next -
954 1 (3, 34, 0, -1, 4, 8, 16, 24) next -
954 1 (3, 34, 0, 0, 0, 8, 16, 24) next -
954 1 (4, 31, 0, -4, 9, 8, 16, 24) next -
954 1 (4, 31, 0, -2, 6, 8, 16, 24) next -
954 1 (4, 31, 0, -2, 8, 8, 16, 24) next -
954 1 (4, 31, 0, 0, 0, 8, 16, 24) next -
954 1 (4, 33, 0, -2, 6, 8, 16, 24) next -
954 1 (4, 33, 0, -2, 7, 8, 16, 24) next -
954 1 (4, 33, 0, -1, 3, 8, 16, 24) next -
954 1 (4, 33, 0, -1, 4, 8, 16, 24) next -
954 1 (4, 33, 0, 0, 0, 8, 16, 24) next -
954 1 (4, 35, 0, -4, 11, 8, 16, 24) next -
954 1 (4, 35, 0, -2, 5, 8, 16, 24) next -
954 1 (4, 35, 0, -2, 6, 8, 16, 24) next -
954 1 (4, 35, 0, -2, 7, 8, 16, 24) next -
954 1 (4, 35, 0, -1, 3, 8, 16, 24) next -
… 3 more lines
```

</details>

**13:28 Runs Bash**

```sh
cd /tmp/s; venv/bin/python exs.py 7 955 2 | grep -v "next -" | head; venv/bin/python exs.py 7 955 2 | awk '{print $3,$4,$5,$6,$7,$8,$9,$10}' | grep "^(4, 3[3-8], 0, 0" | sort | uniq -c;  (bash bg5.sh k3 25 "{8:[(4,31,0,0,0,8,16,24),(4,33,0,0,0,8,16,24),(3,34,0,0,0,8,16,24),(4,33,0,-2,6,8,16,24),(3,32,0,0,0,8,16,24),(4,35,0,-2,6,8,16,24)]}" ); cut -c1-300 tb5_k3_*.log; venv/bin/python exs.py 7 955 …
```

**13:28 Runs Bash**

```sh
cd /tmp/s; ls -t *.log | head -8; timeout 20 /w/project/shared/bin/team read | tail -30; ls -t /w/project/shared/runs | head -4; date; uptime
```

<details><summary>Result</summary>

```text
954 1 (4, 35, 0, 0, 0, 8, 16, 24) next 1023
954 1 (4, 38, 0, 0, 0, 8, 16, 24) next 1023
      1 (4, 33, 0, 0, 0, 8, 16, 24)
      1 (4, 35, 0, 0, 0, 8, 16, 24)
      2 (4, 36, 0, 0, 0, 8, 16, 24)
      1 (4, 37, 0, 0, 0, 8, 16, 24)
      1 (4, 38, 0, 0, 0, 8, 16, 24)
8 a.2 -> 6.4 entry (4, 31, 0, 0, 0, 8, 16, 24) own 1023 z0 2 ref (1023, 0, (4, 38, 0, 0, 0, 8, 16, 24)) known 1 best {0: 1023, 1: 1023, 2: 1023, 3: 1023} exits 339 9977
8 a.2 -> 6.4 entry (4, 33, 0, 0, 0, 8, 16, 24) own 1023 z0 2 ref (1023, 0, (4, 38, 0, 0, 0, 8, 16, 24)) known 1 best {0: 1023, 1: 1023, 2: 1023, 3: 1023} exits 333 9579
8 a.2 -> 6.4 entry (3, 34, 0, 0, 0, 8, 16, 24) own 1023 z0 2 ref None known 1 best {0: None, 1: None, 2: None, 3: None} exits {} 0
8 a.2 -> 6.4 entry (4, 33, 0, -2, 6, 8, 16, 24) own 1023 z0 2 ref (1023, 0, (4, 38, 0, 0, 0, 8, 16, 24)) known 1 best {0: 1023, 1: 1023, 2: 1023, 3: 1023} exits 328 9351
8 a.2 -> 6.4 entry (3, 32, 0, 0, 0, 8, 16, 24) own 1023 z0 2 ref None known 1 best {0: None, 1: None, 2: None, 3: None} exits {} 0
8 a.2 -> 6.4 entry (4, 35, 0, -2, 6, 8, 16, 24) own 1023 z0 2 ref (1023, 0, (4, 38, 0, 0, 0, 8, 16, 24)) known 1 best {0: 1023, 1: 1023, 2: 1023, 3: 1023} exits 296 7446
8 a.2 -> 6.4 entry (4, 31, 0, 0, 0, 8, 16, 24) own 1023 z0 2 ref (1023, 0, (4, 38, 0, 0, 0, 8, 16, 24)) known 1 best {0: 1023, 1: 1023, 2: 1023, 3: 1023} exits 339 9977
8 a.2 -> 6.4 entry (4, 33, 0, 0, 0, 8, 16, 24) own 1023 z0 2 ref (1023, 0, (4, 38, 0, 0, 0, 8, 16, 24)) known 1 best {0: 1023, 1: 1023, 2: 1023, 3: 1023} exits 333 9579
8 a.2 -> 6.4 entry (3, 34, 0, 0, 0, 8, 16, 24) own 1023 z0 2 ref None known 1 best {0: None, 1: None, 2: None, 3: None} exits {} 0
8 a.2 -> 6.4 entry (4, 33, 0, -2, 6, 8, 16, 24) own 1023 z0 2 ref (1023, 0, (4, 38, 0, 0, 0, 8, 16, 24)) known 1 best {0: 1023, 1: 1023, 2: 1023, 3: 1023} exits 328 9351
8 a.2 -> 6.4 entry (3, 32, 0, 0, 0, 8, 16, 24) own 1023 z0 2 ref None known 1 best {0: None, 1: None, 2: None, 3: None} exits {} 0
8 a.2 -> 6.4 entry (4, 35, 0, -2, 6, 8, 16, 24) own 1023 z0 2 ref (1023, 0, (4, 38, 0, 0, 0, 8, 16, 24)) known 1 best {0: 1023, 1: 1023, 2: 1023, 3: 1023} exits 296 7446
954 1 (4, 31, 0, 0, 0, 8, 16, 24) next 1023
954 1 (4, 33, 0, -2, 6, 8, 16, 24) next 1023
954 1 (4, 33, 0, 0, 0, 8, 16, 24) next 1023
954 1 (4, 35, 0, -2, 6, 8, 16, 24) next 1023
954 1 (4, 35, 0, 0, 0, 8, 16, 24) next 1023
954 1 (4, 38, 0, 0, 0, 8, 16, 24) next 1023
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
tb5_k3_8_5.log
tb5_k3_8_4.log
tb5_k3_8_3.log
tb5_k3_8_1.log
tb5_k3_8_0.log
tb5_k3_8_2.log
dp_i7_1.log
dp_i7_0.log
nothing new
opus-6.2-954.txt
44859.run
opus-8.4-234.txt
opus-c.3-820.txt
Sun Dec 27 06:29:43 MST 2026
 06:29:43 up 6 days, 11:49,  0 users,  load average: 11.50, 14.11, 15.88
Shell cwd was reset to /w/project
```

</details>

**13:29 Runs Bash**

```sh
cd /tmp/s; cat t12.py | cut -c1-900; venv/bin/python t5l.py 9 10 11 12 13 14 | cut -c1-120
```

<details><summary>Result</summary>

```text
"""t12.py: table for d.1 (it has a passage in the middle, tb5 cannot do it): plays the given inputs at four timings -> out/t5_12_80647.pkl"""
from phz import *
import glob
k=12; rn='h2'; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; s=snap(f'mv/{rn}.txt',[rows[k][2]])[rows[k][2]]; Q=[tuple(int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play'])]
for f in glob.glob('out/d12_*.pkl'): 
    for n,q in pickle.load(open(f,'rb')): Q.append(tuple(int(x) for x in q))
fn='out/t5_12_80647.pkl'; T=pickle.load(open(fn,'rb')); tab=T['tab']; print({a:b for a,b in T.items() if a!='tab'}.keys(),next(iter(tab.items()))[0]); F.f_load(s); f=feat(); print('entry',[int(f[i]) for i in (2,6,18,3,5,32,33,34)])
for q in Q:
    for z in range(4):
        F.f_load(s); F.f_dead(); fram[0x79]=z; r=None; hp=int(fram[0xc3])
        for i,x in enumerate(q+q[-1:]*4):
            F.f_frame(x)
            if fram[0x8a]==13 and fram[0x8b]==2:
                f=feat(); r=(i+1,int(fram[0x79])&3,(int(f[2]),int(f[6]),int(f[18]),int(f[3]),int(f[5]) if int(f[3]) else 0,int(f[32]),int(f[33]),int(f[34])),int(fram[0xc3])-hp); break
            if fram[0x74]==15: break
        print(len(q),z,r)
        if r and r[3]>=0:
            kk=(z,r[1],r[2])
            if kk not in tab or r[0]<tab[kk][0]: tab[kk]=(r[0],(q+q[-1:]*4)[:r[0]],'opus-passage')
pickle.dump(T,open(fn,'wb')); sys.stdout.flush(); os._exit(0)
9 (4, 38, 0, 0, 0, 8, 16, 24) {0: 1050, 1: None, 2: None, 3: 1049} 622
10 (4, 38, 0, 0, 0, 8, 16, 24) {0: 996, 1: None, 2: 994, 3: 995} 318
11 (1, 14, 0, 0, 0, 8, 16, 24) {0: 883, 1: 883, 2: 883, 3: 883} 77
12 (4, 38, 0, 0, 0, 8, 16, 24) {0: 796, 1: 796, 2: 796, 3: 796} 717
13 (4, 38, 0, 0, 0, 8, 16, 24) {0: 741, 1: 741, 2: 741, 3: 742} 679
14 (0, 0, 0, 0, 0, 6, 10, 24) {0: 3644, 1: 3644, 2: 3644, 3: 3644} 13
14 (1, 14, 0, 0, 0, 7, 10, 24) {0: 3644, 1: 3644, 2: 3644, 3: 3644} 5
14 (0, 0, 0, 0, 0, 8, 7, 24) {0: 3644, 1: 3644, 2: 3644, 3: 3644} 4
Shell cwd was reset to /w/project
```

</details>

**13:29 Runs Bash**

```sh
cd /tmp/s; cat > zz.py <<'E'
"""zz.py run row : known input of a room at the four clock timings: where it goes differently"""
from phz import *
rn,k=sys.argv[1],int(sys.argv[2]); rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]; s=snap(f'mv/{rn}.txt',[rows[k][2]])[rows[k][2]]
F.f_load(s); z0=int(fram[0x79])&3; T={}
for z in range(4):
    F.f_load(s); F.f_dead(); fram[0x79]=z; r=[]; hp=int(fram[0xc3])
    for i,x in enumerate(q+q[-1:]*4):
        F.f_frame(x); f=feat(); r.append(tuple(int(v) for v in f[:5])+(int(fram[0xc3]),int(fram[0x84])))
        if fram[0x89] or fram[0x74]==15: break
    T[z]=r
print(rows[k][0],'z0',z0,'len',len(q))
for z in range(4):
    d=next((i for i in range(min(len(T[z]),len(T[z0]))) if T[z][i]!=T[z0][i]),None); print(z,'ends',len(T[z]),'first difference',d,T[z0][d] if d is not None else '',T[z][d] if d is not None else '')
sys.stdout.flush(); os._exit(0)
E
for k in 9 10; do NOASLR=1 timeout 60 setarch -R venv/bin/python zz.py i5 $k; done; venv/bin/python -c "
import pickle
for x in pickle.load(open('ab/i5.chain','rb'))[8:14]: print(x)"
```

<details><summary>Result</summary>

```text
6.4 z0 3 len 1049
0 ends 478 first difference 234 (851, 112, 4, 0, 0, 2, 4) (851, 112, 2, 0, 0, 2, 2)
1 ends 478 first difference 234 (851, 112, 4, 0, 0, 2, 4) (851, 112, 2, 0, 0, 2, 2)
2 ends 613 first difference 290 (1075, 47, 4, 0, 2, 2, 4) (1075, 45, 4, -2, 2, 2, 4)
3 ends 1049 first difference None  
a.4 z0 2 len 994
0 ends 608 first difference 86 (354, 156, 4, 2, 1, 2, 4) (354, 156, 4, 2, 2, 2, 4)
1 ends 608 first difference 86 (354, 156, 4, 2, 1, 2, 4) (354, 156, 4, 2, 2, 2, 4)
2 ends 994 first difference None  
3 ends 608 first difference 86 (354, 156, 4, 2, 1, 2, 4) (354, 156, 4, 2, 2, 2, 4)
(9, ((4, 38, 0, 0, 0, 8, 16, 24), 3, 1), 1049, (3, 3, (4, 38, 0, 0, 0, 8, 16, 24)))
(10, ((4, 38, 0, 0, 0, 8, 16, 24), 2, 0), 994, (2, 1, (1, 14, 0, 0, 0, 8, 16, 24)))
(11, ((1, 14, 0, 0, 0, 8, 16, 24), 0, 0), 883, (0, 2, (4, 38, 0, 0, 0, 8, 16, 24)))
(12, ((4, 38, 0, 0, 0, 8, 16, 24), 1, 1), 796, (1, 2, (4, 38, 0, 0, 0, 8, 16, 24)))
(13, ((4, 38, 0, 0, 0, 8, 16, 24), 1, 1), 741, (1, 1, (0, 0, 0, 0, 0, 8, 7, 24)))
(14, ((0, 0, 0, 0, 0, 8, 7, 24), 0, 0), 3644, (0, 1, (1, 14, 0, 0, 0, 8, 16, 24)))
Shell cwd was reset to /w/project
```

</details>

**13:30 Opus**

6.2 is two frames faster, but that shifts the clock. In 6.4, two rooms later, an enemy is then in the way at frame 234. I'm looking for a way past it that costs less than two frames.

**13:30 Runs Bash**

```sh
cd /tmp/s; cut -c1-330 iter.py | head -70; grep -n "def beam" -A25 sweep.py | cut -c1-240
```

<details><summary>Result</summary>

```text
"""iter.py run row sec seed tag [in.pkl]: hill climb of one room: short beam from a random frame -> spots of the current best reached sooner -> play on, or go on with the beam while he stays ahead; best in out/it_<row>_<tag>.pkl"""
import sys,os
A=sys.argv[:]; sys.argv=['sweep.py',A[1],'0','999999','0','0']
src=open('/tmp/s/sweep.py').read(); src=src[:src.index('for lo,k,t0,dr in SEG[me::n]:')]; src=src.replace("K=[k for k in range(5,76)","K=[k for k in ["+A[2]+"]").replace('g>=2 and g not in best and g>max((z for z in best if z!="last"),default=1)','g>=1 and g not in best and g>max((z for z in best if z!="last"),default=0)').repla
exec(src)
k,SEC,sd,tag=int(A[2]),float(A[3]),int(A[4]),A[5]; R=random.Random(sd); random.seed(sd); q,X=TR[k]; n0=len(q)
def setq(p):
    global q,X
    q=[int(x) for x in p]; F.f_load(S[rows[k][2]]); F.f_dead(); X=[st()]
    for x in q: F.f_frame(x); X.append(st())
    TR[k]=(q,X)
def ok(p,n):
    """same door at all four timings?"""
    c=0
    for z in range(4):
        F.f_load(S[rows[k][2]]); F.f_dead(); fram[0x79]=(int(fram[0x79])+z)&255; r0=int(fram[0x8a])<<4|int(fram[0x8b]); nx=int(rows[k+1][0].replace('.',''),16); hp=int(fram[0xc3])
        for i,x in enumerate(p[:n]):
            F.f_frame(int(x)); r=int(fram[0x8a])<<4|int(fram[0x8b])
            if fram[0x89] or r!=r0: c+=(r==nx and i+1<=n and fram[0xc3]>=hp and fram[0x84]>=4); break
            if fram[0x74]==15: break
    return c
if len(A)>6 and os.path.exists(A[6]): setq(pickle.load(open(A[6],'rb'))[1])
T1=time.time(); it=0; b0=len(q)
while time.time()-T1<SEC:
    fo=os.environ.get("FOCUS"); t0=R.randrange(2,max(3,len(q)-30)); W=R.choice((80,120,200,300)); HZ=R.choice((60,100,150))
    if fo: fa,fb=[int(z) for z in fo.split("-")]; t0=R.randrange(fa,fb); W=R.choice((200,400,700)); HZ=R.choice((100,150,190))
    if fo and len(q)<n0: t0=max(2,t0-(n0-len(q))*(t0>200))
    dr=1 if X[min(len(X)-1,t0+100)][0]>=X[t0][0] else -1; it+=1
    b,t,d=beam(k,q[:t0],t0,dr,W,HZ,90); c=[]
    for g in sorted((z for z in b if z!='last'),reverse=True)[:3]:
        t1,u,p=b[g]; r=rest(k,p,u)
        if r and r<len(q): c.append((r,(p+q[u:]+q[-1:]*6)[:r]))
        elif u<len(q) and g>=2:
            b2,t2,d2=beam(k,p,t1,dr,R.choice((100,150,250)),0,90,True)
            if d2 and d2[0]<len(q): c.append((d2[0],[int(x) for x in d2[1]]))
    if d and d[0]<len(q): c.append((d[0],[int(x) for x in d[1]]))
    c.sort(key=lambda z:z[0])
    for n,p in c:
        o=ok(p,n); print(f'{time.time()-T1:.0f}s {rows[k][0]} t0 {t0} -> {n} (was {len(q)}, first {n0}) timings ok {o}',flush=True)
        if o==4 or (o>0 and os.environ.get('LOOSE')): setq(p); pickle.dump((n,q),open(f'out/it_{k}_{tag}.pkl','wb')); break
… 19 more lines
```

</details>

**13:30 Runs Bash**

```sh
cd /tmp/s; sed -n 51,75p sweep.py | cut -c1-260; cat > zf.py <<'E'
"""zf.py run row z sec [maxdelay 2] : known input of a room when the clock stands differently: beam around each spot where an enemy is now in the way, back onto the known path with as little delay as possible; writes out/fix_zz<row>_z<z>.pkl"""
from phz import *
import random,time
rn,k,z,SEC=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]); MD=int(sys.argv[5]) if len(sys.argv)>5 else 2
rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; q0=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]; s=snap(f'mv/{rn}.txt',[rows[k][2]])[rows[k][2]]; nx=int(rows[k+1][0].replace('.',''),16)
def start(zz=None):
    F.f_load(s); F.f_dead()
    if zz is not None: fram[0x79]=zz
def st(): f=feat(); return (int(f[0]),int(f[1]),int(f[2]),int(f[3]),int(f[4]),int(fram[0x75]) if f[4] else 0,int(fram[0x73])>0)
start(); hp=int(fram[0xc3]); X=[st()]
for x in q0: F.f_frame(x); X.append(st())
def run(p,zz=z):
    """-> (frames,True) through the door, or (frame of the first trouble,False)"""
    start(zz)
    for i,x in enumerate(p+p[-1:]*5):
        F.f_frame(x)
        if fram[0x89]: return i+1,(int(fram[0x8a])<<4|int(fram[0x8b]))==nx
        if fram[0x74]==15 or fram[0xc3]<hp or fram[0x84]<4: return i+1,False
    return i+1,False
T=time.time()
def fix(p,off):
    """p works until n; p[t]=q0[t-off] there. yields repaired inputs"""
    n,ok=run(p)
    if ok: return n,p
    if n>len(p): 
        # no hit: he strays; take first difference from X
        start(z); n=len(p)
        for i,x in enumerate(p):
            F.f_frame(x)
            if i-off+1<len(X) and i>40 and st()!=X[i-off+1]: n=i+1; break
    print(f'{time.time()-T:.0f}s trouble at',n,'delay',off,flush=True); res=[]
    for back in (20,40,70,110):
        t0=max(1,n-back); start(z)
        for x in p[:t0]: F.f_frame(x)
        par=[]; cur=[(csave(),-1)]; t=t0; dr=1 if X[min(len(X)-1,n-off+60)][0]>=X[max(0,t0-off)][0] else -1; FW,BK=(8,4) if dr>0 else (4,8); hits=[]
        LK={}
        for u in range(max(0,n-off-10),min(len(X),n-off+170)): LK.setdefault(X[u][:6],u)
        while cur and t<t0+back+150 and time.time()-T<SEC and len(hits)<6:
            N={}
            for S_,pi in cur:
                for a in (FW,FW|128,FW|2,0,BK,2,128):
                    cload(S_); F.f_frame(a)
                    if fram[0x89] or fram[0x74]==15 or fram[0xc3]<hp or fram[0x84]<4: continue
                    y=st(); key=(y[0]>>1,y[1]>>1,y[2],y[3],y[4],y[5]>>1,y[6],int(fram[8])>>2)
                    if key in N: continue
                    par.append((pi,a)); N[key]=(csave(),len(par)-1,y[0]*dr*4+max(0,y[2]*dr)*16+random.random()); u=LK.get(y[:6])
                    if u is not None and t+1>n and t+1-u<=MD+off and t+1-u<=MD: 
                        o=[];i=len(par)-1
                        while i>=0: i,b=par[i]; o.append(b)
                        hits.append((t+1-u,t+1,p[:t0]+o[::-1]+q0[u:]))
            G={}
            for v in N.values(): G.setdefault(0,[]).append(v)
            cur=[(a,b) for a,b,_ in sorted(N.values(),key=lambda v:-v[2])[:W]]; t+=1
        hits.sort(key=lambda h:h[0])
        for d,t1,p1 in hits[:4]:
            n1,ok=run(p1)
            if n1>t1+5 or ok: res.append((not ok,d,-n1,p1))
        if res: break
    res.sort(key=lambda r:r[:3])
… 13 more lines
```

<details><summary>Result</summary>

```text
                par.append((pi,a)); nxt[key]=(csave(),len(par)-1,dr*x*4+max(va,0)*(24 if not fc else 16)-(int(fram[8]) if va==3 else 0)+random.random(),y,fc)
                for u in IDX.get((y,int(f[4]),int(f[3]) if f[4] else 0),()):
                    if u>=t+2 and (x-X[u][0])*dr>=0 and (x-X[u][0])*dr<8 and va>=X[u][2]*dr and (va==4 or int(fram[8])<=X[u][5]+2):
                        g=u-t-1; last=t
                        if g>=2 and g not in best and g>max((z for z in best if z!="last"),default=1): best[g]=(t+1,u,list(pre)+path(len(par)-1))
                        if lead and g>=1: best['last']=(t+1,u,g)
            if door: break
        G={}
        for v in nxt.values(): G.setdefault((v[3]//24,v[4]),[]).append(v)
        mx=max((v[2] for v in nxt.values()),default=0); out=[]; per=max(5,W//max(1,len(G)))
        for b in G.values(): b.sort(key=lambda v:-v[2]); out+=[v for v in b if v[2]>mx-90*12][:per]
        cur=[(v[0],v[1]) for v in out]; t+=1
        if lead and t-last>90: break
    return best,t,door
for lo,k,t0,dr in SEG[me::n]:
    q,X=TR[k]
    if rows[k][0]=='9.a' and t0<1200: continue
    best,t,_=beam(k,q[:t0],t0,dr,W,HZ,60); msg=''
    for g in sorted((z for z in best if z!="last"),reverse=True)[:2]:
        t1,u,p=best[g]; r=rest(k,p,u); msg+=f' g{g}@{t1}->{u}:door {r}'
        if r and r<len(q): HITS.append((k,rows[k][0],t0,g,r,len(q),p+q[u:],1)); msg+=' ***'
        elif u<len(q):
            b2,t2,d2=beam(k,p,t1,dr,150,0,150,True); msg+=f' [lead kept to {t2}: {b2.get("last")} door {d2 and d2[0]} of {len(q)}]'
            if d2: HITS.append((k,rows[k][0],t0,g,d2[0],len(q),d2[1],2)); msg+=' ***'
        HITS.append((k,rows[k][0],t0,g,None,u,p,0))
0s trouble at 235 delay 0
0s trouble at 292 delay 0
   back on the path, delay 0 now until 368 
4s trouble at 368 delay 0
0s trouble at 398 delay 0
Shell cwd was reset to /w/project
```

</details>

**13:31 Runs Bash**

```sh
cd /tmp/s; cat > ztab.py <<'E'
import pickle,glob
rows=pickle.load(open('ab/i5.res','rb'))['rows']; D={}
for f in glob.glob('out/t5_*.pkl'):
    d=pickle.load(open(f,'rb')); D.setdefault(d['k'],{}).setdefault(d['entry'],[]).append(d['tab'])
ch={x[0]:x for x in pickle.load(open('ab/i7_1.chain','rb'))}
for k,x in sorted(ch.items()):
    e=x[1][0]; t=D.get(k,{}).get(e,[]); mn={z:min((v[0] for q in t for kk,v in q.items() if kk[0]==z),default=None) for z in range(4)}; 
    if len(set(mn.values()))>1 or None in mn.values(): print(k,rows[k][0],'used z',x[1][1],x[2],mn)
E
venv/bin/python ztab.py; tail -n 5 zf_9_1.log; echo; tail -n 6 zf_9_2.log;echo; tail -n 5 zf_10_1.log
```

<details><summary>Result</summary>

```text
9 6.4 used z 3 1049 {0: 1050, 1: None, 2: None, 3: 1049}
10 a.4 used z 2 994 {0: 996, 1: None, 2: 994, 3: 995}
13 d.2 used z 1 741 {0: 741, 1: 741, 2: 741, 3: 742}
15 d.8 used z 0 173 {0: 173, 1: 173, 2: 173, 3: 175}
23 7.9 used z 3 173 {0: None, 1: None, 2: None, 3: 173}
27 5.3 used z 2 1031 {0: 1034, 1: 1043, 2: 1031, 3: 1034}
29 5.5 used z 0 1011 {0: 1011, 1: None, 2: None, 3: None}
30 5.6 used z 1 1100 {0: None, 1: 1100, 2: None, 3: None}
31 5.7 used z 1 856 {0: None, 1: 856, 2: None, 3: None}
32 5.9 used z 1 506 {0: None, 1: None, 2: None, 3: None}
36 5.2 used z 0 214 {0: 214, 1: None, 2: None, 3: None}
42 9.e used z 3 148 {0: 149, 1: 150, 2: 147, 3: 148}
45 3.0 used z 0 324 {0: None, 1: None, 2: None, 3: None}
47 3.6 used z 1 1061 {0: None, 1: 1061, 2: None, 3: None}
48 3.7 used z 0 416 {0: None, 1: None, 2: None, 3: None}
51 2.0 used z 1 608 {0: None, 1: None, 2: None, 3: None}
55 b.0 used z 0 171 {0: 169, 1: 170, 2: 170, 3: 170}
57 b.c used z 3 197 {0: None, 1: None, 2: None, 3: 197}
61 4.0 used z 0 111 {0: 110, 1: 110, 2: 111, 3: 110}
66 c.0 used z 3 761 {0: 761, 1: 761, 2: 761, 3: 760}
69 c.5 used z 1 151 {0: 150, 1: 151, 2: 152, 3: 153}
71 c.8 used z 3 782 {0: 785, 1: 785, 2: 785, 3: 782}
72 c.9 used z 1 773 {0: None, 1: 773, 2: None, 3: None}
0s trouble at 235 delay 0

0s trouble at 292 delay 0
   back on the path, delay 0 now until 368 
4s trouble at 368 delay 0
   back on the path, delay 0 now until 368 
63s trouble at 368 delay 0

0s trouble at 398 delay 0
Shell cwd was reset to /w/project
```

</details>

**13:31 Runs Bash**

```sh
cd /tmp/s; cat >> ztab.py <<'E'
print('--- waits'); s=0
for k,x in sorted(ch.items()):
    m=min((v[0] for t in D.get(k,{}).values() for q in t for v in q.values()),default=None)
    if m and x[2]-m>0 and x[2]-m<60: print(k,rows[k][0],'used',x[2],'z',x[1][1],'shortest known',m); s+=x[2]-m
print(s)
E
venv/bin/python ztab.py | sed -n '/waits/,$p'; tail -n 3 zf_9_1.log zf_9_2.log zf_10_1.log 2>/dev/null || for i in 9_1 9_2 10_1; do echo; tail -n 3 zf_$i.log; done; date
```

<details><summary>Result</summary>

```text
--- waits
3 0.8 used 82 z 0 shortest known 81
7 6.2 used 956 z 2 shortest known 954
16 d.9 used 44 z 3 shortest known 40
21 7.e used 122 z 3 shortest known 120
22 7.4 used 574 z 1 shortest known 568
37 9.0 used 108 z 2 shortest known 107
38 9.2 used 1104 z 2 shortest known 1091
39 9.3 used 112 z 2 shortest known 108
42 9.e used 148 z 3 shortest known 147
50 0.0 used 42 z 3 shortest known 41
52 8.3 used 96 z 3 shortest known 94
53 8.4 used 236 z 3 shortest known 234
54 8.8 used 183 z 3 shortest known 181
55 b.0 used 171 z 0 shortest known 169
57 b.c used 197 z 3 shortest known 179
61 4.0 used 111 z 0 shortest known 110
62 4.1 used 96 z 1 shortest known 88
66 c.0 used 761 z 3 shortest known 760
69 c.5 used 151 z 1 shortest known 150
70 c.6 used 783 z 2 shortest known 781
74
==> zf_9_1.log <==
0s trouble at 235 delay 0
6.4 z 1 known 1049 -> None 

==> zf_9_2.log <==
4s trouble at 368 delay 0
   back on the path, delay 0 now until 368 
63s trouble at 368 delay 0

==> zf_10_1.log <==
0s trouble at 398 delay 0
Sun Dec 27 06:31:38 MST 2026
Shell cwd was reset to /w/project
```

</details>

**13:31 Runs Bash**

```sh
cd /tmp/s; venv/bin/python t5l.py 56 57 58 22 23 38 39 | cut -c1-140; venv/bin/python -c "
import pickle
for x in pickle.load(open('ab/i7_1.chain','rb')):
    if x[0] in (22,23,24,38,39,40,55,56,57,58,59,60,61,62): print(x)"
```

<details><summary>Result</summary>

```text
56 (0, 0, 0, 0, 0, 5, 2, 24) {0: 58, 1: 58, 2: 58, 3: 58} 952
56 (-1, 13, 0, 0, 0, 6, 16, 22) {0: 70, 1: 68, 2: 68, 3: 70} 278
56 (0, 0, 0, 0, 0, 5, 16, 23) {0: 65, 1: 65, 2: 65, 3: 65} 226
56 (0, 0, 0, 0, 0, 5, 3, 24) {0: 59, 1: 59, 2: 59, 3: 59} 1059
56 (0, 0, 0, 0, 0, 6, 16, 22) {0: 65, 1: 65, 2: 65, 3: 65} 260
56 (0, 0, 0, 0, 0, 5, 16, 22) {0: 65, 1: 65, 2: 65, 3: 65} 1333
57 (3, 34, 0, 0, 0, 8, 16, 24) {0: None, 1: None, 2: None, 3: 197} 83
57 (3, 30, 0, 0, 0, 8, 16, 19) {0: 179, 1: 184, 2: 181, 3: 189} 199
57 (4, 38, 0, 0, 0, 8, 16, 24) {0: 182, 1: 181, 2: 182, 3: 186} 152
58 (-2, 19, 0, 0, 0, 8, 15, 8) {0: 50, 1: 50, 2: 50, 3: 50} 338
58 (1, 13, 0, 0, 0, 6, 6, 15) {0: 50, 1: 50, 2: 50, 3: 50} 235
58 (0, 8, 0, 3, 244, 7, 12, 22) {0: 50, 1: 50, 2: 50, 3: 50} 215
58 (0, 8, 0, 0, 0, 7, 12, 22) {0: 50, 1: 50, 2: 50, 3: 50} 287
58 (-1, 11, 0, 0, 0, 2, 16, 8) {0: 50, 1: 50, 2: 50, 3: 50} 313
58 (-2, 19, 0, 0, 0, 8, 5, 22) {0: 50, 1: 50, 2: 50, 3: 50} 306
58 (-2, 19, 0, 0, 0, 8, 14, 11) {0: 50, 1: 50, 2: 50, 3: 50} 269
58 (-1, 11, 0, 0, 0, 5, 12, 22) {0: 50, 1: 50, 2: 50, 3: 50} 317
58 (-2, 21, 0, 0, 0, 8, 5, 1) {0: 50, 1: 50, 2: 50, 3: 50} 297
58 (-2, 21, 0, 0, 0, 8, 8, 1) {0: 50, 1: 50, 2: 50, 3: 50} 294
22 (-1, 14, 0, -2, 7, 2, 1, 3) {0: 570, 1: 570, 2: 570, 3: 570} 421
22 (-1, 14, 0, -2, 7, 5, 10, 3) {0: 605, 1: 605, 2: 605, 3: 605} 86
22 (1, 14, 0, 0, 0, 4, 1, 1) {0: 568, 1: 568, 2: 568, 3: 568} 43
23 (-1, 14, 0, 0, 0, 5, 15, 20) {0: None, 1: None, 2: None, 3: 173} 178
23 (-1, 14, 0, 0, 0, 5, 15, 23) {0: None, 1: None, 2: None, 3: 173} 142
23 (-1, 14, 0, 0, 0, 5, 15, 19) {0: None, 1: None, 2: None, 3: 173} 201
38 (4, 38, 0, 0, 0, 8, 16, 24) {0: 1091, 1: 1091, 2: 1091, 3: 1091} 20
38 (1, 12, 0, 4, 239, 8, 16, 23) {0: 1104, 1: 1104, 2: 1104, 3: 1104} 658
39 (4, 38, 0, -2, 5, 8, 16, 24) {0: 108, 1: 109, 2: 109, 3: 109} 1009
39 (4, 38, 0, 0, 0, 8, 16, 24) {0: 109, 1: 109, 2: 109, 3: 109} 1046
39 (4, 35, 0, -2, 8, 8, 16, 24) {0: 108, 1: 109, 2: 109, 3: 109} 1034
(22, ((-1, 14, 0, -2, 7, 2, 1, 3), 1, 1), 574, (1, 0, (-1, 14, 0, 0, 0, 5, 15, 23)))
(23, ((-1, 14, 0, 0, 0, 5, 15, 23), 3, 1), 173, (3, 1, (1, 14, 0, 0, 0, 1, 1, 1)))
(24, ((1, 14, 0, 0, 0, 1, 1, 1), 0, 0), 41, (0, 0, (-1, 14, 0, 0, 0, 8, 16, 5)))
(38, ((1, 12, 0, 4, 239, 8, 16, 23), 2, 1), 1104, (2, 3, (4, 38, 0, 0, 0, 8, 16, 24)))
(39, ((4, 38, 0, 0, 0, 8, 16, 24), 2, 1), 112, (2, 3, (3, 30, 0, 4, 239, 8, 16, 23)))
(40, ((3, 30, 0, 4, 239, 8, 16, 23), 2, 1), 1199, (2, 0, (4, 38, 0, 0, 0, 8, 16, 24)))
(55, ((3, 27, 0, 0, 0, 8, 16, 21), 0, 1), 171, (0, 2, (0, 0, 0, 0, 0, 5, 2, 24)))
(56, ((0, 0, 0, 0, 0, 5, 2, 24), 1, 0), 58, (1, 0, (3, 34, 0, 0, 0, 8, 16, 24)))
(57, ((3, 34, 0, 0, 0, 8, 16, 24), 3, 0), 197, (3, 0, (-2, 21, 0, 0, 0, 8, 5, 1)))
(58, ((-2, 21, 0, 0, 0, 8, 5, 1), 3, 1), 50, (3, 2, (1, 14, 0, 0, 0, 1, 1, 1)))
… 5 more lines
```

</details>

**13:31 Runs Bash**

```sh
cd /tmp/s; for z in 1; do venv/bin/python exs.py 56 66 $z | awk '{print $1,$2,$3,$5,$6,$7,$9,$10,$12}' | sort -u | sort -n | head -60; done; for i in 9_1 9_2 10_1; do echo; tail -n 2 zf_$i.log; done; venv/bin/python - <<'E'
import pickle
r=pickle.load(open('/tmp/s/ab/i5.res','rb'))['rows']; print(r[56:59])
E
```

<details><summary>Result</summary>

```text
58 0 (0, 0, -3, 0, 16, 24) -
58 0 (3, 0, -1, 3, 16, 23) -
58 0 (3, 0, -1, 3, 16, 24) -
58 0 (3, 0, -1, 4, 16, 24) -
58 0 (3, 0, -2, 5, 16, 24) -
58 0 (3, 0, -2, 6, 16, 24) -
58 0 (3, 0, -2, 7, 16, 24) -
58 0 (3, 0, -2, 8, 16, 24) -
58 0 (3, 0, -3, 0, 16, 24) -
58 0 (3, 0, -3, 9, 16, 24) -
58 0 (3, 0, -4, 11, 16, 24) -
58 0 (3, 0, 0, 0, 16, 23) -
58 0 (3, 0, 0, 0, 16, 24) -
58 0 (3, 0, 0, 0, 16, 24) 197
58 0 (4, 0, -1, 3, 16, 24) -
58 0 (4, 0, -1, 4, 16, 24) -
58 0 (4, 0, -2, 0, 16, 24) -
58 0 (4, 0, -2, 5, 16, 24) -
58 0 (4, 0, -2, 6, 16, 24) -
58 0 (4, 0, -2, 7, 16, 24) -
58 0 (4, 0, -2, 8, 16, 24) -
58 0 (4, 0, -3, 0, 16, 24) -
58 0 (4, 0, -3, 10, 16, 24) -
58 0 (4, 0, -3, 9, 16, 24) -
58 0 (4, 0, -4, 10, 16, 24) -
58 0 (4, 0, -4, 11, 16, 24) -
58 0 (4, 0, -4, 12, 16, 24) -
58 0 (4, 0, -4, 9, 16, 24) -
58 0 (4, 0, 0, 0, 16, 24) -
58 0 (4, 0, 0, 0, 16, 24) 186
58 0 (4, 0, 1, 251, 16, 24) -
59 3 (0, 0, -3, 0, 16, 24) -
59 3 (2, 0, 0, 0, 16, 24) -
59 3 (2, 0, 2, 249, 16, 23) -
59 3 (3, 0, -1, 3, 16, 24) -
59 3 (3, 0, -1, 4, 16, 19) -
59 3 (3, 0, -1, 4, 16, 21) -
59 3 (3, 0, -1, 4, 16, 22) -
59 3 (3, 0, -1, 4, 16, 23) -
59 3 (3, 0, -1, 4, 16, 24) -
… 30 more lines
```

</details>

**13:32 Runs Bash**

```sh
cd /tmp/s; venv/bin/python - <<'E'
import pickle,glob
for f in glob.glob('out/t5_57_*.pkl'):
    d=pickle.load(open(f,'rb')); print(f,d['entry'],d['own'],'ref',d['ref'] and d['ref'][:3]); 
    for kk,v in sorted(d['tab'].items(),key=lambda x:x[1][0])[:12]: print('   ',kk,v[0],v[2])
E
ls -la out/t5_57*; for f in tb5_*_57_*.log; do echo $f; cut -c1-260 $f; done
```

<details><summary>Result</summary>

```text
out/t5_57_74946.pkl (3, 34, 0, 0, 0, 8, 16, 24) 197 ref (197, 0, (-2, 21, 0, 0, 0, 8, 5, 1))
    (3, 0, (-2, 21, 0, 0, 0, 8, 5, 1)) 197 a10
    (3, 0, (-1, 11, 0, 0, 0, 1, 5, 22)) 197 a8
    (3, 0, (0, 8, 0, 0, 0, 1, 1, 22)) 197 bP
    (3, 0, (0, 8, 0, 0, 0, 1, 4, 22)) 197 bP*
    (3, 0, (-1, 9, 0, 0, 0, 1, 4, 22)) 197 bP*
    (3, 0, (-2, 19, 0, 0, 0, 8, 5, 22)) 197 a8*
    (3, 0, (-1, 13, 0, -2, 6, 1, 5, 22)) 197 a8*
    (3, 0, (1, 13, 0, -2, 6, 1, 5, 22)) 197 a8*
    (3, 0, (-1, 11, 0, 0, 0, 4, 5, 22)) 197 a8*
    (3, 0, (-1, 13, 0, -2, 6, 1, 6, 22)) 197 a8*
    (3, 0, (-1, 11, 0, 0, 0, 7, 5, 22)) 197 a8*
    (3, 0, (-2, 19, 0, 0, 0, 8, 11, 22)) 197 bP*
out/t5_57_88046.pkl (3, 30, 0, 0, 0, 8, 16, 19) 197 ref (197, 0, (-2, 21, 0, 1, 251, 8, 10, 16))
    (0, 3, (0, 8, 0, 3, 244, 7, 12, 22)) 179 a8*
    (0, 3, (0, 8, 0, 0, 0, 7, 12, 22)) 179 a8*
    (2, 3, (0, 0, 0, 0, 0, 7, 15, 22)) 181 a8*
    (2, 2, (0, 0, 0, 0, 0, 7, 14, 22)) 182 a8*
    (2, 2, (-1, 11, 0, 0, 0, 1, 15, 22)) 182 a8*
    (0, 0, (-1, 11, 0, 0, 0, 5, 12, 22)) 182 a8*
    (0, 0, (0, 8, 0, 0, 0, 6, 12, 22)) 182 a8*
    (2, 2, (0, 0, 0, 0, 0, 7, 15, 22)) 182 a8*
    (2, 2, (0, 0, 0, 0, 0, 8, 14, 22)) 182 a8*
    (2, 2, (-1, 11, 0, 0, 0, 5, 14, 22)) 182 a8*
    (2, 1, (-1, 11, 0, 0, 0, 5, 13, 22)) 183 a8*
    (0, 3, (-1, 11, 0, 0, 0, 5, 10, 22)) 183 a8*
out/t5_57_80647.pkl (4, 38, 0, 0, 0, 8, 16, 24) 197 ref (197, 0, (-3, 29, 0, 1, 251, 8, 16, 13))
    (1, 2, (3, 29, 0, -2, 0, 8, 16, 14)) 181 a8*
    (0, 0, (-1, 13, 0, 0, 0, 6, 4, 15)) 182 a8*
    (1, 1, (1, 13, 0, 0, 0, 4, 6, 15)) 182 a8*
    (1, 1, (1, 13, 0, 0, 0, 6, 6, 15)) 182 a8*
    (1, 1, (3, 29, 0, -2, 0, 8, 16, 14)) 182 a8*
    (0, 0, (-1, 13, 0, 0, 0, 6, 5, 15)) 182 a8*
    (1, 1, (1, 13, 0, 0, 0, 4, 3, 15)) 182 a8*
    (2, 2, (-1, 11, 0, 0, 0, 2, 16, 8)) 182 a10*
    (1, 1, (3, 29, 0, 1, 251, 8, 16, 15)) 182 a8*
    (2, 2, (-4, 37, 0, 0, 0, 8, 16, 24)) 182 a10*
    (0, 3, (-1, 13, 0, 0, 0, 6, 3, 15)) 183 a8*
    (0, 3, (-1, 13, 0, 0, 0, 6, 5, 15)) 183 a8*
-rw-r--r-- 1 user user 36647 Dec 26 22:42 out/t5_57_74946.pkl
… 7 more lines
```

</details>

**13:32 Runs Bash**

```sh
cd /tmp/s; grep -n "b\.c" /w/project/shared/JOURNAL.md /w/project/shared/notes/*.md | cut -c1-300 | head -20
```

<details><summary>Result</summary>

```text
/w/project/shared/notes/junk-doors.md:181:b.d>b.c (66 frames, 17x14, ) holes in the ceiling at columns []
/w/project/shared/notes/junk-doors.md:182:b.c>4.a (200 frames, 17x18, ) holes in the ceiling at columns []
/w/project/shared/notes/neon-65816-oob.md:43:- **Bosses / Hub**: `b.c` (Goblin, `17x18`, `cy=0..4`), `7.9` (Scientist, `16x20`, `cy=0..6`), `2.0` (Old Tree, `60x48`, `cy=5..34`), `0.0` (Hall of Stairs, `25x29`, `cy=0..15`)
/w/project/shared/notes/opus-bosses.md:16:| b.c | from the top, 1 px/frame | 111 | 123 | done earlier, clock |
/w/project/shared/notes/opus-four-timings.md:15:Only at one value so far: 6.2, 6.4, a.4, d.2, 7.9, 5.2, 5.3, 5.5, 5.6, 5.7, 3.6, b.c.
/w/project/shared/notes/their-rooms.md:60:b.c@36752 200+62 | 8,240 -> 83,112 | 272x288 | 423 (net 75) 285 187 | 94 / 181
Shell cwd was reset to /w/project
```

</details>

**13:32 Runs Bash**

```sh
cd /tmp/s; sed -n 43,110p dp5.py | cut -c1-420; venv/bin/python - <<'E'
import pickle,glob
D={}
for f in glob.glob('out/t5_*.pkl'):
    d=pickle.load(open(f,'rb'))
    if d['k'] in(56,57,58): D.setdefault(d['k'],{}).setdefault(d['entry'],{}).update(d['tab'])
for e in D[57]:
    for (z,zo,s),v in sorted(D[57][e].items(),key=lambda x:x[1][0]):
        if s in D[58] and v[0]<190: print(e,z,zo,s,v[0],v[2], min((w[0] for kk,w in D[58][s].items() if kk[0]==(zo+2)%4),default=None))
print(len(D[58]))
E
```

<details><summary>Result</summary>

```text
    e1=list(D5[1])[0]; D={(e1,int(os.environ.get('Z0','0')),0):(0,None)}; CUM={1:0}
    for k in range(1,N): CUM[k+1]=CUM[k]+(rows[k][3]-rows[k][2] if k<N-1 else 0); H=[]; want={}; XS={}; XV={}; sk={2,3}
    K0=int(os.environ.get('K0','1')); PRE=[]
    if K0>1:
        PRE=[x for x in pickle.load(open(os.environ['CH'],'rb')) if x[0]<K0]; PB=Bd.read(os.environ['CH'].replace('.chain','.run'))
        for x in PRE: B[x[0]]=PB[x[0]]
        lk,ls,ln,lkey=PRE[-1]; tot0=CUM[K0]+pickle.load(open(os.environ['RES'],'rb'))['rows'][K0][2]-rows[K0][2]; print('true shift at',K0,tot0-CUM[K0]); D={(lkey[2],(lkey[1]+dz(lk))%4,tot0%2):(tot0,None)}
    if os.environ.get('T5F'):
        kf=int(os.environ['T5F']); D5[kf]={k_:dict(tab={}) for k_ in D5[kf]}
        for e_ in D5[kf]:
            for (zo_,sg_),v_ in pickle.load(open(f'out/t5f_{kf}.pkl','rb')).items():
                D5[kf][e_]['tab'][(next(iter(D))[1],zo_,sg_)]=v_
    for k in range(K0,N-1):
        nw={}; ne={e for e,d in D5[k+1].items() if d['tab']} if k+1 in D5 else None; tr=set(D5.get(k+1,()))
        for (e,z,pa),(c0,_) in D.items():
            for (zz,zo,sig),v in D5[k].get(e,{}).get('tab',{}).items():
                if zz!=z: continue
                if os.environ.get('NO40') and rows[k][0]=='4.0' and v[0]<130: continue
                if f'{k}:{v[0]}' in os.environ.get('DROP','').split(','): continue
                if rows[k][0]=='9.0' and (v[0]!=108 or (c0-CUM[k]+int(os.environ.get('PO','0')))%2) and v[0]<200: continue
                if rows[k][0] in ('b.0','c.5') and (c0-CUM[k]+int(os.environ.get('PO','0')))%2 and 160<v[0]<205: continue
                c=c0+v[0]+load(k,v[0],sig); t=(sig,(zo+dz(k))%4,c%2)
                if ne is not None and sig not in ne:
                    if sig in tr: continue
                    want.setdefault(k+1,{}); want[k+1][t]=min(want[k+1].get(t,1e9),c); continue
                if t not in nw or c<nw[t][0]: nw[t]=(c,((e,z,pa),(zz,zo,sig)))
        if (k+1 in want):
            zb={}
            for (s_,z,_p),(c,_) in nw.items(): zb[z]=min(zb.get(z,1e9),c)
            for z in range(4): zb[z]=min(zb.get(z,1e9),min(zb.values(),default=1e9)+4) if zb else 1e9
            mc=min(want[k+1].values()); g={}
            for (s_,z,_p),c in want[k+1].items(): g[s_]=g.get(s_,0)+max(0,min(zb[z],mc+6)-c)
            g=sorted([(v,s_) for s_,v in g.items() if v>0],reverse=True,key=lambda x:(-abs(x[1][0]-OWN.get(k+1,x[1])[0]),x[0],-sum(abs(a-b)*w for a,b,w in zip(x[1],OWN.get(k+1,x[1]),(20,1,5,1,0.01,1,1,1)))))[:3]
            if g and k+1 not in sk: XS[k+1]=[s_ for v,s_ in g]; XV[k+1]=[v for v,s_ in g]
        if not nw: print('stuck at',k,rows[k][0],'reachable',list(D)); break
        H.append(nw); D=nw
        if str(k+1) in os.environ.get('FRONT','').split(','):
            fr={}
            for (s_,z_,p_),(c_,_) in nw.items(): fr[(z_,p_)]=min(fr.get((z_,p_),(1e9,))[:1]+(c_,)),s_
            print('front',k+1,rows[k+1][0],'old',CUM[k+1],sorted((c0_[0]-CUM[k+1],z_,p_,s_[:1]+s_[3:4]+s_[5:]) for (z_,p_),(c0_,s_) in ((kk,((vv[0] if isinstance(vv[0],tuple) else (vv[0],)),vv[1])) for kk,vv in fr.items()))[:8])
… 28 more lines
```

</details>

**13:32 Runs Bash**

```sh
cd /tmp/s; venv/bin/python - <<'E'
import pickle,glob
D={}
for f in sorted(glob.glob('out/t5_*.pkl')):
    d=pickle.load(open(f,'rb'))
    if d['k'] in(56,57,58): D.setdefault(d['k'],{}).setdefault(d['entry'],{}).update(d['tab'])
e0=(0,0,0,0,0,5,2,24)
C={}
for (z,zo,s),v in D[56][e0].items():
    if z==1 and s in D[57] and D[57][s]:
        for (z2,zo2,s2),w in D[57][s].items():
            if z2==(zo+3)%4: C.setdefault((v[0]+w[0]),[]).append((v[0],zo,s,w[0],zo2,s2,s2 in D[58] and bool(D[58][s2])))
for t in sorted(C)[:14]: print(t,len(C[t]),C[t][0], sum(x[6] for x in C[t]))
E
```

<details><summary>Result</summary>

```text
240 1 (59, 3, (3, 30, 0, 0, 0, 8, 16, 19), 181, 3, (0, 0, 0, 0, 0, 7, 15, 22), False) 0
241 8 (59, 3, (4, 38, 0, 0, 0, 8, 16, 24), 182, 2, (-1, 11, 0, 0, 0, 2, 16, 8), True) 1
242 9 (59, 3, (3, 30, 0, 0, 0, 8, 16, 19), 183, 1, (-1, 11, 0, 0, 0, 5, 13, 22), False) 1
243 4 (59, 3, (3, 30, 0, 0, 0, 8, 16, 19), 184, 0, (-1, 11, 0, 0, 0, 5, 14, 22), False) 0
244 18 (58, 0, (4, 38, 0, 0, 0, 8, 16, 24), 186, 3, (1, 13, 0, 0, 0, 8, 3, 15), False) 2
245 19 (58, 0, (4, 38, 0, 0, 0, 8, 16, 24), 187, 2, (-1, 11, 0, 0, 0, 6, 2, 15), False) 0
246 23 (58, 0, (4, 38, 0, 0, 0, 8, 16, 24), 188, 1, (-1, 11, 0, 0, 0, 6, 1, 15), False) 0
247 21 (58, 0, (4, 38, 0, 0, 0, 8, 16, 24), 189, 0, (-1, 11, 0, 0, 0, 7, 1, 15), False) 0
248 19 (58, 0, (4, 38, 0, 0, 0, 8, 16, 24), 190, 3, (-1, 11, 0, 0, 0, 5, 16, 14), False) 0
249 12 (58, 0, (4, 38, 0, 0, 0, 8, 16, 24), 191, 2, (-1, 11, 0, 0, 0, 5, 16, 13), False) 0
250 1 (58, 0, (4, 38, 0, 0, 0, 8, 16, 24), 192, 1, (-1, 11, 0, 1, 251, 6, 16, 13), False) 0
251 2 (58, 0, (4, 38, 0, 0, 0, 8, 16, 24), 193, 0, (-1, 11, 0, 0, 0, 5, 16, 13), False) 0
252 14 (58, 0, (4, 38, 0, 0, 0, 8, 16, 24), 194, 3, (-1, 11, 0, 0, 0, 5, 16, 12), False) 0
255 15 (58, 0, (4, 38, 0, 0, 0, 8, 16, 24), 197, 0, (-3, 29, 0, 1, 251, 8, 16, 13), False) 2
Shell cwd was reset to /w/project
```

</details>

**13:32 Runs Bash**

```sh
cd /tmp/s; venv/bin/python t5l.py 59 60 61 | cut -c1-140; venv/bin/python exs.py 58 60 1 | awk '{print $1,$2,$3,$4,$5,$6,$7,$8,$9,$10,$12}' | sort -n | head -40; tail -qn 1 zf_*.log; ls -t tb5_*_5[89]_*.log tb5_*_60_*.log | head
```

<details><summary>Result</summary>

```text
59 (1, 14, 0, 0, 0, 2, 11, 8) {0: 1, 1: 1, 2: 1, 3: 1} 112
59 (1, 14, 0, 0, 0, 1, 1, 1) {0: 1, 1: 1, 2: 1, 3: 1} 89
59 (1, 14, 0, 0, 0, 1, 11, 8) {0: 1, 1: 1, 2: 1, 3: 1} 112
59 (1, 14, 0, 0, 0, 2, 8, 22) {0: 1, 1: 1, 2: 1, 3: 1} 112
59 (1, 14, 0, 0, 0, 1, 10, 11) {0: 1, 1: 1, 2: 1, 3: 1} 112
59 (1, 14, 0, 0, 0, 2, 9, 8) {0: 1, 1: 1, 2: 1, 3: 1} 112
59 (1, 14, 0, 0, 0, 2, 6, 22) {0: 1, 1: 1, 2: 1, 3: 1} 112
59 (1, 14, 0, 0, 0, 2, 7, 8) {0: 1, 1: 1, 2: 1, 3: 1} 112
59 (1, 14, 0, 0, 0, 2, 8, 8) {0: 1, 1: 1, 2: 1, 3: 1} 112
59 (1, 14, 0, 0, 0, 2, 7, 22) {0: 1, 1: 1, 2: 1, 3: 1} 112
60 (0, 0, 0, 0, 0, 1, 11, 8) {0: 104, 1: 104, 2: 104, 3: 104} 123
60 (0, 0, 0, 0, 0, 8, 9, 8) {0: 107, 1: 107, 2: 107, 3: 107} 168
60 (1, 14, 0, 0, 0, 1, 1, 1) {0: 95, 1: 95, 2: 95, 3: 95} 151
61 (1, 14, 0, 0, 0, 8, 8, 24) {0: 110, 1: 110, 2: 111, 3: 110} 294
50 0 (0, 0, 0, 0, 0, 1, 1, 1) -
50 0 (0, 0, 0, 0, 0, 1, 1, 15) -
50 0 (0, 0, 0, 0, 0, 1, 1, 22) -
50 0 (0, 0, 0, 0, 0, 1, 10, 11) -
50 0 (0, 0, 0, 0, 0, 1, 10, 8) -
50 0 (0, 0, 0, 0, 0, 1, 11, 11) -
50 0 (0, 0, 0, 0, 0, 1, 11, 8) -
50 0 (0, 0, 0, 0, 0, 1, 12, 8) -
50 0 (0, 0, 0, 0, 0, 1, 2, 1) -
50 0 (0, 0, 0, 0, 0, 1, 2, 15) -
50 0 (0, 0, 0, 0, 0, 1, 3, 1) -
50 0 (0, 0, 0, 0, 0, 1, 3, 15) -
50 0 (0, 0, 0, 0, 0, 1, 3, 22) -
50 0 (0, 0, 0, 0, 0, 1, 4, 1) -
50 0 (0, 0, 0, 0, 0, 1, 4, 22) -
50 0 (0, 0, 0, 0, 0, 1, 4, 8) -
50 0 (0, 0, 0, 0, 0, 1, 5, 1) -
50 0 (0, 0, 0, 0, 0, 1, 5, 22) -
50 0 (0, 0, 0, 0, 0, 1, 5, 8) -
50 0 (0, 0, 0, 0, 0, 1, 6, 22) -
50 0 (0, 0, 0, 0, 0, 1, 6, 8) -
50 0 (0, 0, 0, 0, 0, 1, 7, 22) -
50 0 (0, 0, 0, 0, 0, 1, 7, 8) -
50 0 (0, 0, 0, 0, 0, 1, 8, 22) -
50 0 (0, 0, 0, 0, 0, 1, 8, 8) -
50 0 (0, 0, 0, 0, 0, 1, 9, 11) -
… 20 more lines
```

</details>

**13:32 Runs Bash**

```sh
cd /tmp/s; pkill -f zf.py; /w/project/shared/bin/team now "Found something bigger: after the Goblin he leaves 14 frames earlier than our run does, if the next three rooms can cope with it" >/dev/null; venv/bin/python - <<'E'
import pickle,glob
D={}
for f in sorted(glob.glob('out/t5_*.pkl')):
    d=pickle.load(open(f,'rb'))
    if d['k'] in(56,57,58): D.setdefault(d['k'],{}).setdefault(d['entry'],{}).update(d['tab'])
C={}
for e0,z0 in (((0,0,0,0,0,5,2,24),1),):
  for (z,zo,s),v in D[56][e0].items():
    if z==z0 and s in D[57] and D[57][s]:
        for (z2,zo2,s2),w in D[57][s].items():
            if z2==(zo+3)%4: 
                c=v[0]+w[0]; k=(s2,zo2)
                if k not in C or c<C[k][0]: C[k]=(c,v[0],s,w[0],w[2],s2 in D[58] and bool(D[58][s2]))
L=sorted(((c[0]+(k[0][5]-1)*(abs(k[0][0])<2)+(k[0][6]-1)*(abs(k[0][0])<3)+k[0][7]-1),c[0],k,c[3],c[4],c[5]) for k,c in C.items())
for x in L[:28]: print(x)
E
venv/bin/python -c "
import pickle
for x in pickle.load(open('ab/i7_1.chain','rb')):
    if x[0] in range(55,63): print(x)"
```

<details><summary>Result</summary>

```text
(253, 246, ((-2, 19, 0, 1, 251, 8, 8, 1), 1), 187, 'a10*', False)
(254, 241, ((3, 29, 0, -2, 0, 8, 16, 14), 2), 181, 'a8*', False)
(254, 246, ((-2, 19, 0, 0, 0, 8, 8, 2), 1), 187, 'a10*', False)
(254, 247, ((-2, 19, 0, -2, 0, 8, 7, 2), 0), 188, 'a10*', False)
(255, 242, ((3, 29, 0, -2, 0, 8, 16, 14), 1), 182, 'a8*', False)
(256, 242, ((3, 29, 0, 1, 251, 8, 16, 15), 1), 182, 'a8*', False)
(259, 255, ((-2, 21, 0, 0, 0, 8, 5, 1), 0), 197, 'a10', True)
(259, 255, ((0, 8, 0, 0, 0, 1, 1, 5), 0), 197, 'bP', False)
(259, 256, ((-2, 21, 0, 0, 0, 8, 4, 1), 3), 198, 'a10*', False)
(260, 256, ((-2, 21, 0, 0, 0, 8, 5, 1), 3), 198, 'a10*', True)
(260, 256, ((0, 8, 0, 0, 0, 1, 1, 5), 3), 197, 'bP', False)
(261, 242, ((1, 13, 0, 0, 0, 4, 3, 15), 1), 182, 'a8*', False)
(261, 256, ((-2, 21, 0, 0, 0, 8, 6, 1), 3), 198, 'a10*', False)
(261, 257, ((0, 8, 0, 0, 0, 1, 1, 5), 2), 197, 'bP', False)
(261, 258, ((-2, 21, 0, 1, 251, 8, 4, 1), 1), 200, 'a10*', False)
(262, 245, ((1, 13, 0, 0, 0, 2, 3, 15), 2), 185, 'a8*', False)
(262, 247, ((-3, 27, 0, 1, 251, 8, 16, 16), 0), 188, 'a10*', False)
(262, 256, ((-2, 21, 0, 0, 0, 8, 5, 3), 3), 198, 'a10*', False)
(262, 256, ((-2, 21, 0, 0, 0, 8, 7, 1), 3), 198, 'a10*', False)
(262, 258, ((-2, 21, 0, 1, 251, 8, 5, 1), 1), 200, 'a10*', False)
(263, 244, ((-1, 11, 0, 0, 0, 4, 3, 15), 3), 186, 'a8*', False)
(263, 256, ((-2, 21, 0, 0, 0, 8, 8, 1), 3), 198, 'a10*', True)
(263, 259, ((-2, 21, 0, 1, 250, 8, 5, 1), 0), 201, 'a10*', False)
(264, 241, ((-4, 37, 0, 0, 0, 8, 16, 24), 2), 182, 'a10*', False)
(264, 241, ((-1, 11, 0, 0, 0, 2, 16, 8), 2), 182, 'a10*', True)
(264, 242, ((1, 13, 0, 0, 0, 4, 6, 15), 1), 182, 'a8*', False)
(264, 244, ((1, 13, 0, 0, 0, 2, 6, 15), 3), 184, 'a8*', False)
(264, 245, ((-1, 11, 0, 0, 0, 4, 3, 15), 2), 187, 'a8*', False)
(55, ((3, 27, 0, 0, 0, 8, 16, 21), 0, 1), 171, (0, 2, (0, 0, 0, 0, 0, 5, 2, 24)))
(56, ((0, 0, 0, 0, 0, 5, 2, 24), 1, 0), 58, (1, 0, (3, 34, 0, 0, 0, 8, 16, 24)))
(57, ((3, 34, 0, 0, 0, 8, 16, 24), 3, 0), 197, (3, 0, (-2, 21, 0, 0, 0, 8, 5, 1)))
(58, ((-2, 21, 0, 0, 0, 8, 5, 1), 3, 1), 50, (3, 2, (1, 14, 0, 0, 0, 1, 1, 1)))
(59, ((1, 14, 0, 0, 0, 1, 1, 1), 0, 1), 1, (0, 0, (1, 14, 0, 0, 0, 1, 1, 1)))
(60, ((1, 14, 0, 0, 0, 1, 1, 1), 3, 0), 95, (3, 1, (1, 14, 0, 0, 0, 8, 8, 24)))
(61, ((1, 14, 0, 0, 0, 8, 8, 24), 0, 1), 111, (0, 2, (-1, 14, 0, 0, 0, 5, 16, 24)))
(62, ((-1, 14, 0, 0, 0, 5, 16, 24), 1, 1), 96, (1, 2, (1, 14, 0, 0, 0, 5, 16, 1)))
Shell cwd was reset to /w/project
```

</details>

**13:33 Opus thinks**

> The run leaves the Goblin's room at 255 rather than the quicker 241, since the faster exit hasn't built enough momentum for the rooms ahead. I'm looking for a way to build that speed during the fall in the pit room (4.a).

**13:33 Runs Bash**

```sh
cd /tmp/s; cat > f58.py <<'E'
"""f58.py run row sec "[(cost,entry sig),...]": short room (fall + door): beam that wants the running counters low at the door; writes out/fix_zz<row>_b*.pkl for tb5"""
from phz import *
import random,time
rn,k,SEC,E=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]),eval(sys.argv[4]); tag=sys.argv[5]; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]; s=snap(f'mv/{rn}.txt',[rows[k][2]])[rows[k][2]]; nx=int(rows[k+1][0].replace('.',''),16); random.seed(1)
W=int(os.environ.get('W','2500')); N=len(q)
F.f_load(s); F.f_dead(); X=[]
for x in q: X.append((int(feat()[0]),int(feat()[1]),int(feat()[4]))); F.f_frame(x)
print('known',N,[X[i] for i in range(0,N,6)],'last inputs',q[-8:],flush=True); xd=X[-1][0]
for ii,(c0,ES) in enumerate(E):
    F.f_load(s); F.f_dead(); fram[0x7f]=ES[0]&255; fram[0x80]=ES[0]&255; fram[0x82]=ES[1]&255; fram[0xf2]=ES[2]; fram[0x81]=ES[3]&255; fram[0x75]=ES[4]&255; fram[4]=ES[5]&255; fram[6]=ES[6]&255; fram[8]=ES[7]&255
    par=[]; cur=[(csave(),-1)]; out=[]; T=time.time()
    for t in range(N+1):
        G={}; A=(0,4,8) if t<N-10 else (0,4,8,1,9,5,65,73)
        for S_,pi in cur:
            for a in A:
                cload(S_); F.f_frame(a)
                if fram[0x89]:
                    if int(fram[0x8a])<<4|int(fram[0x8b])==nx:
                        f=feat(); par.append((pi,a)); out.append((t+1,(int(f[2]),int(f[6]),int(f[18]),int(f[3]),int(f[5]) if int(f[3]) else 0,int(f[32]),int(f[33]),int(f[34])),len(par)-1))
                    continue
                if fram[0x74]==15 or fram[0x84]<4: continue
                f=feat(); c=[int(fram[z]) for z in (4,6,8)]; x,v=int(f[0]),int(f[2])
                if abs(x-xd)>4*(N-t)+20: continue
                key=(x>>1,int(f[1]),v,int(f[3]),int(f[4]),*c,int(fram[0x73])>0,int(fram[0x82])>>2)
                if key in G: continue
                par.append((pi,a)); G[key]=(csave(),len(par)-1,sum(c)+max(0,abs(x-xd)-2*(N-t))*1.0+random.random()*4,(v,x>>4))
        B_={}
        for z in G.values(): B_.setdefault(z[3],[]).append(z)
        per=max(6,W//max(1,len(B_))); cur=[]
        for b in B_.values(): b.sort(key=lambda z:z[2]); cur+=[(z[0],z[1]) for z in b[:per]]
        if time.time()-T>SEC: break
    def path(i):
        o=[]
        while i>=0: i,a=par[i]; o.append(a)
        return o[::-1]
    out.sort(key=lambda o:o[0]+0.45*sum(o[1][5:])+(4 if o[1][0]<=0 else 0)+(8 if o[1][0]<0 else 0)); print(c0,ES,f'{time.time()-T:.0f}s t{t} exits',len(out),[o[:2] for o in out[:3]],flush=True)
    for z in range(0,8,2):
        if out[z:z+2]: pickle.dump([(o[0],path(o[2])) for o in out[z:z+2]],open(f'out/fix_zz{k}_b{tag}{ii}{z}.pkl','wb'))
sys.stdout.flush(); os._exit(0)
E
(NOASLR=1 timeout 200 setarch -R venv/bin/python f58.py i5 58 25 "[(241,(3,29,0,-2,0,8,16,14)),(242,(3,29,0,1,251,8,16,15)),(241,(-4,37,0,0,0,8,16,24))]" p > f58p.log 2>&1 &)
(NOASLR=1 timeout 200 setarch -R venv/bin/python f58.py i5 58 25 "[(241,(-1,11,0,0,0,2,16,8)),(242,(1,13,0,0,0,4,3,15)),(245,(1,13,0,0,0,2,3,15))]" q > f58q.log 2>&1 &)
(NOASLR=1 timeout 200 setarch -R venv/bin/python f58.py i5 58 25 "[(246,(-2,19,0,1,251,8,8,1)),(246,(-2,19,0,0,0,8,8,2)),(255,(-2,21,0,0,0,8,5,1))]" r > f58r.log 2>&1 &)
sleep 80; cat f58?.log | cut -c1-420; date
```

<details><summary>Result</summary>

```text
known 50 [(96, 0, 0), (96, 2, 2), (95, 16, 2), (89, 37, 2), (78, 61, 2), (67, 85, 2), (60, 109, 2), (54, 133, 2), (49, 157, 2)] last inputs [132, 8, 9, 12, 65, 1, 65, 9]
241 (3, 29, 0, -2, 0, 8, 16, 14) 12s t50 exits 5860 [(50, (1, 14, 0, 0, 0, 1, 1, 13)), (50, (1, 14, 0, 0, 0, 1, 1, 13)), (50, (1, 14, 0, 0, 0, 1, 1, 13))]
242 (3, 29, 0, 1, 251, 8, 16, 15) 11s t50 exits 6050 [(50, (1, 14, 0, 0, 0, 1, 1, 14)), (50, (1, 14, 0, 0, 0, 1, 1, 14)), (50, (1, 14, 0, 0, 0, 1, 1, 14))]
241 (-4, 37, 0, 0, 0, 8, 16, 24) 12s t50 exits 5880 [(50, (1, 14, 0, 0, 0, 1, 1, 24)), (50, (1, 14, 0, 0, 0, 1, 1, 24)), (50, (1, 14, 0, 0, 0, 1, 1, 24))]
known 50 [(96, 0, 0), (96, 2, 2), (95, 16, 2), (89, 37, 2), (78, 61, 2), (67, 85, 2), (60, 109, 2), (54, 133, 2), (49, 157, 2)] last inputs [132, 8, 9, 12, 65, 1, 65, 9]
241 (-1, 11, 0, 0, 0, 2, 16, 8) 9s t50 exits 5265 [(50, (1, 14, 0, 0, 0, 1, 1, 8)), (50, (1, 14, 0, 0, 0, 1, 1, 8)), (50, (1, 14, 0, 0, 0, 1, 1, 8))]
242 (1, 13, 0, 0, 0, 4, 3, 15) 12s t50 exits 5690 [(50, (1, 14, 0, 0, 0, 1, 3, 11)), (50, (1, 14, 0, 0, 0, 1, 3, 11)), (50, (1, 14, 0, 0, 0, 2, 3, 10))]
245 (1, 13, 0, 0, 0, 2, 3, 15) 14s t50 exits 5990 [(50, (1, 14, 0, 0, 0, 1, 2, 10)), (50, (1, 14, 0, 0, 0, 1, 1, 12)), (50, (1, 14, 0, 0, 0, 1, 1, 12))]
known 50 [(96, 0, 0), (96, 2, 2), (95, 16, 2), (89, 37, 2), (78, 61, 2), (67, 85, 2), (60, 109, 2), (54, 133, 2), (49, 157, 2)] last inputs [132, 8, 9, 12, 65, 1, 65, 9]
246 (-2, 19, 0, 1, 251, 8, 8, 1) 11s t50 exits 4750 [(50, (1, 14, 0, 0, 0, 1, 1, 1)), (50, (1, 14, 0, 0, 0, 1, 1, 1)), (50, (1, 14, 0, 0, 0, 1, 1, 1))]
246 (-2, 19, 0, 0, 0, 8, 8, 2) 11s t50 exits 4970 [(50, (1, 14, 0, 0, 0, 1, 1, 2)), (50, (1, 14, 0, 0, 0, 1, 1, 2)), (50, (1, 14, 0, 0, 0, 1, 1, 2))]
255 (-2, 21, 0, 0, 0, 8, 5, 1) 11s t50 exits 4830 [(50, (1, 14, 0, 0, 0, 1, 1, 1)), (50, (1, 14, 0, 0, 0, 1, 1, 1)), (50, (1, 14, 0, 0, 0, 1, 1, 1))]
Sun Dec 27 06:34:34 MST 2026
Shell cwd was reset to /w/project
```

</details>

**13:34 Opus**

It works: with the faster exit he still reaches the Hall with nearly everything earned (1, 1, 8 instead of 1, 1, 1), and 14 frames sooner. Now I'm carrying that through the next rooms.

**13:34 Runs Bash**

```sh
cd /tmp/s; bash bg5.sh k4 14 "{58:[(-1,11,0,0,0,2,16,8),(3,29,0,-2,0,8,16,14),(-2,19,0,1,251,8,8,1),(-2,19,0,0,0,8,8,2)],59:[(1,14,0,0,0,1,1,8),(1,14,0,0,0,1,1,13),(1,14,0,0,0,1,1,2)],60:[(1,14,0,0,0,1,1,8),(1,14,0,0,0,1,1,13),(1,14,0,0,0,1,1,2)]}" | cut -c1-330; venv/bin/python -c "
import pickle
for x in pickle.load(open('ab/i5.chain','rb')):
    if x[0] in (1,2,3,4,17,18,24,25,32,33,34,35,36,42,43,44,45,49,50,51): print(x)"
```

<details><summary>Result</summary>

```text
58 4.a -> 0.0 entry (-1, 11, 0, 0, 0, 2, 16, 8) own 50 z0 3 ref (50, 2, (1, 14, 0, 0, 0, 1, 6, 8)) known 75 best {0: 50, 1: 50, 2: 50, 3: 50} exits 211 7622
58 4.a -> 0.0 entry (3, 29, 0, -2, 0, 8, 16, 14) own 50 z0 3 ref (50, 2, (1, 14, 0, 0, 0, 1, 13, 14)) known 75 best {0: 50, 1: 50, 2: 50, 3: 50} exits 302 7360
58 4.a -> 0.0 entry (-2, 19, 0, 1, 251, 8, 8, 1) own 50 z0 3 ref (50, 2, (1, 14, 0, 0, 0, 1, 4, 1)) known 75 best {0: 50, 1: 50, 2: 50, 3: 50} exits 167 8796
58 4.a -> 0.0 entry (-2, 19, 0, 0, 0, 8, 8, 2) own 50 z0 3 ref (50, 2, (1, 14, 0, 0, 0, 1, 4, 2)) known 75 best {0: 50, 1: 50, 2: 50, 3: 50} exits 253 8560
59 0.0 -> 6.6 entry (1, 14, 0, 0, 0, 1, 1, 8) own 1 z0 0 ref (1, 0, (1, 14, 0, 0, 0, 1, 1, 8)) known 1 best {0: 1, 1: 1, 2: 1, 3: 1} exits 12 72193
59 0.0 -> 6.6 entry (1, 14, 0, 0, 0, 1, 1, 13) own 1 z0 0 ref (1, 0, (1, 14, 0, 0, 0, 1, 1, 13)) known 1 best {0: 1, 1: 1, 2: 1, 3: 1} exits 12 76311
59 0.0 -> 6.6 entry (1, 14, 0, 0, 0, 1, 1, 2) own 1 z0 0 ref (1, 0, (1, 14, 0, 0, 0, 1, 1, 2)) known 1 best {0: 1, 1: 1, 2: 1, 3: 1} exits 12 80902
60 6.6 -> 4.0 entry (1, 14, 0, 0, 0, 1, 1, 8) own 95 z0 3 ref None known 10 best {0: None, 1: None, 2: None, 3: None} exits {} 0
60 6.6 -> 4.0 entry (1, 14, 0, 0, 0, 1, 1, 13) own 95 z0 3 ref None known 10 best {0: None, 1: None, 2: None, 3: None} exits {} 0
60 6.6 -> 4.0 entry (1, 14, 0, 0, 0, 1, 1, 2) own 95 z0 3 ref None known 10 best {0: None, 1: None, 2: None, 3: None} exits {} 0
(1, ((1, 14, 0, 0, 0, 8, 1, 24), 0, 0), 79, (0, 2, (0, 0, 0, 0, 0, 8, 16, 15)))
(2, ((0, 0, 0, 0, 0, 8, 16, 15), 1, 1), 1, (1, 1, (1, 14, 0, 0, 0, 8, 16, 15)))
(3, ((1, 14, 0, 0, 0, 8, 16, 15), 0, 0), 82, (0, 3, (1, 14, 0, 0, 0, 8, 16, 23)))
(4, ((1, 14, 0, 0, 0, 8, 16, 23), 2, 0), 118, (2, 1, (1, 14, 0, 0, 0, 8, 5, 1)))
(17, ((1, 14, 0, 0, 0, 8, 16, 10), 3, 1), 51, (3, 1, (1, 14, 0, 0, 0, 8, 16, 24)))
(18, ((1, 14, 0, 0, 0, 8, 16, 24), 0, 0), 823, (0, 3, (1, 14, 0, 0, 0, 8, 16, 24)))
(24, ((1, 14, 0, 0, 0, 1, 1, 1), 0, 0), 41, (0, 0, (-1, 14, 0, 0, 0, 8, 16, 5)))
(25, ((-1, 14, 0, 0, 0, 8, 16, 5), 3, 1), 74, (3, 2, (-4, 38, 0, 0, 0, 8, 16, 24)))
(32, ((1, 62, 1, 0, 0, 8, 16, 24), 1, 1), 506, (1, 3, (-3, 25, 0, 0, 0, 8, 16, 1)))
(33, ((-3, 25, 0, 0, 0, 8, 16, 1), 2, 1), 50, (2, 1, (1, 14, 0, 0, 0, 1, 1, 1)))
(34, ((1, 14, 0, 0, 0, 1, 1, 1), 3, 1), 44, (3, 0, (1, 14, 0, 0, 0, 8, 13, 1)))
(35, ((1, 14, 0, 0, 0, 8, 13, 1), 3, 1), 71, (3, 1, (4, 38, 0, 0, 0, 8, 16, 24)))
(36, ((4, 38, 0, 0, 0, 8, 16, 24), 0, 0), 214, (0, 3, (0, 0, 0, 0, 0, 8, 16, 24)))
(42, ((4, 38, 0, 0, 0, 8, 16, 24), 3, 0), 148, (3, 1, (-2, 21, 0, -2, 5, 8, 13, 1)))
(43, ((-2, 21, 0, -2, 5, 8, 13, 1), 0, 0), 50, (0, 3, (1, 14, 0, 0, 0, 1, 1, 1)))
(44, ((1, 14, 0, 0, 0, 1, 1, 1), 1, 0), 41, (1, 1, (1, 14, 0, 0, 0, 6, 15, 18)))
(45, ((1, 14, 0, 0, 0, 6, 15, 18), 0, 1), 324, (0, 2, (1, 14, 0, 0, 0, 1, 16, 18)))
(49, ((1, 12, 0, 0, 0, 8, 16, 1), 2, 0), 50, (2, 1, (-1, 14, 0, 0, 0, 1, 1, 1)))
(50, ((-1, 14, 0, 0, 0, 1, 1, 1), 3, 0), 42, (3, 2, (-1, 14, 0, 0, 0, 8, 16, 1)))
(51, ((-1, 14, 0, 0, 0, 8, 16, 1), 1, 0), 608, (1, 0, (1, 14, 0, 0, 0, 1, 1, 1)))
Shell cwd was reset to /w/project
```

</details>

**13:35 Runs Bash**

```sh
cd /tmp/s; for e in "(1,14,0,0,0,1,1,8)" "(1,14,0,0,0,1,1,2)" "(1,14,0,0,0,1,1,13)"; do (NOASLR=1 timeout 60 setarch -R venv/bin/python seedk.py i5 60 25 "[$e]" > sk60_"${e//[(),]/_}".log 2>&1 &); sleep 1.5; done; sleep 32; cat sk60_*.log; ls -t out/fix_zz60_*; venv/bin/python - <<'E'
import sys; sys.path[:0]=['/tmp/s','/tmp/s/ab']
import build as Bd
q=[int(x) for x in Bd.read('/tmp/s/ab/i5.run')[60]['play']]; print(q); sys.stdout.flush()
import os; os._exit(0)
E
```

<details><summary>Result</summary>

```text
(1, 14, 0, 0, 0, 1, 1, 13) known-> 1059 found []
(1, 14, 0, 0, 0, 1, 1, 2) known-> 1010 found [96, 96]
(1, 14, 0, 0, 0, 1, 1, 8) known-> 1059 found [97, 97]
out/fix_zz60_4.pkl
out/fix_zz60_he.pkl
out/fix_zz60_hc.pkl
out/fix_zz60_hb.pkl
out/fix_zz60_g12.pkl
[136, 136, 136, 8, 4, 8, 4, 8, 4, 8, 4, 8, 4, 8, 4, 8, 4, 8, 4, 8, 4, 8, 4, 8, 4, 8, 4, 8, 132, 136, 132, 136, 132, 8, 4, 8, 4, 8, 4, 8, 4, 8, 4, 8, 4, 8, 4, 8, 4, 8, 4, 8, 4, 8, 4, 8, 4, 0, 0, 66, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 0, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 9]
Shell cwd was reset to /w/project
```

</details>

**13:36 Opus**

The next room takes 97 frames instead of 95, so 12 of the 14 frames are still there. I'm building the last tables for this stretch.

**13:36 Runs Bash**

```sh
cd /tmp/s; bash bg5.sh k5 14 "{60:[(1,14,0,0,0,1,1,8),(1,14,0,0,0,1,1,2)]}" | cut -c1-330; for z in 0 1 2 3; do venv/bin/python exs.py 60 99 $z | grep "^9[67]"| head -5; done; venv/bin/python exs.py 60 98 1 | wc -l; date
```

<details><summary>Result</summary>

```text
60 6.6 -> 4.0 entry (1, 14, 0, 0, 0, 1, 1, 8) own 95 z0 3 ref None known 12 best {0: None, 1: None, 2: None, 3: None} exits {} 0
60 6.6 -> 4.0 entry (1, 14, 0, 0, 0, 1, 1, 2) own 95 z0 3 ref None known 12 best {0: 96, 1: 96, 2: 96, 3: 96} exits 76 5495
96 1 (-1, 14, 0, 0, 0, 8, 8, 24) next -
96 1 (-1, 14, 0, 0, 0, 8, 9, 24) next -
96 1 (-1, 14, 0, 0, 0, 8, 10, 24) next -
96 1 (-1, 14, 0, 0, 0, 8, 11, 24) next -
96 1 (-1, 14, 0, 0, 0, 8, 12, 24) next -
96 2 (-1, 14, 0, 0, 0, 8, 8, 24) next -
96 2 (-1, 14, 0, 0, 0, 8, 9, 24) next -
96 2 (-1, 14, 0, 0, 0, 8, 10, 24) next -
96 2 (-1, 14, 0, 0, 0, 8, 11, 24) next -
96 2 (-1, 14, 0, 0, 0, 8, 12, 24) next -
96 3 (-1, 14, 0, 0, 0, 8, 8, 24) next -
96 3 (-1, 14, 0, 0, 0, 8, 9, 24) next -
96 3 (-1, 14, 0, 0, 0, 8, 10, 24) next -
96 3 (-1, 14, 0, 0, 0, 8, 11, 24) next -
96 3 (-1, 14, 0, 0, 0, 8, 12, 24) next -
96 0 (-1, 14, 0, 0, 0, 8, 8, 24) next -
96 0 (-1, 14, 0, 0, 0, 8, 9, 24) next -
96 0 (-1, 14, 0, 0, 0, 8, 10, 24) next -
96 0 (-1, 14, 0, 0, 0, 8, 11, 24) next -
96 0 (-1, 14, 0, 0, 0, 8, 12, 24) next -
88
Sun Dec 27 06:36:28 MST 2026
Shell cwd was reset to /w/project
```

</details>

**13:36 Runs Bash**

```sh
cd /tmp/s; (NOASLR=1 timeout 60 setarch -R venv/bin/python seedk.py i5 60 25 "[(1,14,0,0,0,1,1,8)]" > sk60_a.log 2>&1 &); venv/bin/python exs.py 60 98 1 | awk '{print $1,$3,$4,$5,$6,$7,$8,$9,$10}' | sort | uniq | grep -v "^96 (-1, 14, 0, 0, 0" | head -20; bash bg5.sh k6 20 "{61:[(-1,14,0,0,0,8,8,24),(-1,14,0,0,0,8,12,24)]}" | cut -c1-330; sleep 5; cat sk60_a.log; ls out/fix_zz60*;  bash bg5.sh k7 …
import pickle,glob
for f in glob.glob('/tmp/s/out/t5_60_*.pkl'):
    d=pickle.load(open(f,'rb'))
    if d['entry']==(1,14,0,0,0,1,1,8):
        for kk,v in sorted(d['tab'].items(),key=lambda x:x[1][0])[:12]: print(kk,v[0])
E
```

<details><summary>Result</summary>

```text
95 (0, 0, 0, 0, 0, 8, 10, 24)
95 (0, 0, 0, 0, 0, 8, 9, 24)
95 (1, 14, 0, 0, 0, 8, 11, 24)
95 (1, 14, 0, 0, 0, 8, 12, 24)
95 (1, 14, 0, 0, 0, 8, 8, 24)
95 (1, 14, 0, 0, 0, 8, 9, 24)
96 (0, 0, 0, 0, 0, 8, 10, 24)
96 (0, 0, 0, 0, 0, 8, 11, 24)
96 (0, 0, 0, 0, 0, 8, 13, 24)
96 (0, 0, 0, 0, 0, 8, 8, 24)
96 (0, 0, 0, 0, 0, 8, 9, 24)
96 (1, 14, 0, 0, 0, 8, 10, 24)
96 (1, 14, 0, 0, 0, 8, 11, 24)
96 (1, 14, 0, 0, 0, 8, 12, 24)
96 (1, 14, 0, 0, 0, 8, 13, 24)
96 (1, 14, 0, 0, 0, 8, 14, 24)
96 (1, 14, 0, 0, 0, 8, 7, 24)
96 (1, 14, 0, 0, 0, 8, 8, 24)
96 (1, 14, 0, 0, 0, 8, 9, 24)
97 (-1, 14, 0, 0, 0, 8, 10, 24)
61 4.0 -> 4.1 entry (-1, 14, 0, 0, 0, 8, 8, 24) own 143 z0 0 ref None known 7 best {0: None, 1: None, 2: None, 3: None} exits {} 0
61 4.0 -> 4.1 entry (-1, 14, 0, 0, 0, 8, 12, 24) own 143 z0 0 ref None known 7 best {0: None, 1: None, 2: None, 3: None} exits {} 0
out/fix_zz60_4.pkl
out/fix_zz60_g12.pkl
out/fix_zz60_hb.pkl
out/fix_zz60_hc.pkl
out/fix_zz60_he.pkl
60 6.6 -> 4.0 entry (1, 14, 0, 0, 0, 1, 1, 8) own 95 z0 3 ref None known 12 best {0: None, 1: None, 2: None, 3: None} exits {} 0
Shell cwd was reset to /w/project
```

</details>

**13:36 Runs Bash**

```sh
cd /tmp/s; cat sk60_a.log; ls out/fix_zz60*; bash bg5.sh k7 16 "{60:[(1,14,0,0,0,1,1,8)]}" | cut -c1-330;  venv/bin/python - <<'E'
import pickle,glob
for f in glob.glob('/tmp/s/out/t5_60_*.pkl'):
    d=pickle.load(open(f,'rb'))
    if d['entry']==(1,14,0,0,0,1,1,8):
        for kk,v in sorted(d['tab'].items(),key=lambda x:x[1][0])[:14]: print(kk,v[0])
E
```

<details><summary>Result</summary>

```text
out/fix_zz60_4.pkl
out/fix_zz60_g12.pkl
out/fix_zz60_hb.pkl
out/fix_zz60_hc.pkl
out/fix_zz60_he.pkl
60 6.6 -> 4.0 entry (1, 14, 0, 0, 0, 1, 1, 8) own 95 z0 3 ref None known 12 best {0: None, 1: None, 2: None, 3: None} exits {} 0
Shell cwd was reset to /w/project
```

</details>

**13:36 Runs Bash**

```sh
cd /tmp/s; while pgrep -f "seedk.py i5 60" >/dev/null; do sleep 1; done; cat sk60_a.log; ls out/fix_zz60*; bash bg5.sh k7 16 "{60:[(1,14,0,0,0,1,1,8)]}" | cut -c1-330;  venv/bin/python - <<'E'
import pickle,glob
for f in glob.glob('/tmp/s/out/t5_60_*.pkl'):
    d=pickle.load(open(f,'rb'))
    if d['entry']==(1,14,0,0,0,1,1,8):
        for kk,v in sorted(d['tab'].items(),key=lambda x:x[1][0])[:14]: print(kk,v[0])
E
```

<details><summary>Result</summary>

```text
(1, 14, 0, 0, 0, 1, 1, 8) known-> 1059 found [97, 97]
out/fix_zz60_4.pkl
out/fix_zz60_5.pkl
out/fix_zz60_g12.pkl
out/fix_zz60_hb.pkl
out/fix_zz60_hc.pkl
out/fix_zz60_he.pkl
60 6.6 -> 4.0 entry (1, 14, 0, 0, 0, 1, 1, 8) own 95 z0 3 ref None known 14 best {0: 97, 1: 97, 2: 97, 3: 97} exits 66 8364
(0, 0, (1, 14, 0, 0, 0, 8, 12, 24)) 97
(1, 1, (1, 14, 0, 0, 0, 8, 12, 24)) 97
(2, 2, (1, 14, 0, 0, 0, 8, 12, 24)) 97
(3, 3, (1, 14, 0, 0, 0, 8, 12, 24)) 97
(3, 3, (0, 0, 0, 0, 0, 8, 11, 24)) 97
(3, 3, (0, 0, 0, 0, 0, 8, 12, 24)) 97
(3, 3, (0, 0, 0, 0, 0, 8, 13, 24)) 97
(2, 2, (1, 14, 0, 0, 0, 8, 14, 24)) 97
(1, 1, (1, 14, 0, 0, 0, 8, 13, 24)) 97
(1, 1, (1, 14, 0, 0, 0, 8, 14, 24)) 97
(0, 0, (1, 14, 0, 0, 0, 8, 10, 24)) 97
(0, 0, (0, 0, 0, 0, 0, 8, 11, 24)) 97
(1, 1, (1, 14, 0, 0, 0, 8, 15, 24)) 97
(2, 2, (1, 14, 0, 0, 0, 8, 13, 24)) 97
Shell cwd was reset to /w/project
```

</details>

**13:37 Opus**

Now the next room (4.0), entered with 8, 10 and 12 on the counters.

**13:37 Runs Bash**

```sh
cd /tmp/s; bash bg5.sh k8 20 "{61:[(1,14,0,0,0,8,10,24),(1,14,0,0,0,8,12,24),(0,0,0,0,0,8,11,24)]}" | cut -c1-330; for p in 0 1; do (PO=$p timeout 110 bash j.sh i8_$p 5 i5 > i8_$p.out 2>&1 &) ; done; sleep 20; while pgrep -f "dp5.py ab/i8" >/dev/null; do sleep 1; done; for p in 0 1; do echo == $p; venv/bin/python cmpch.py i5 i8_$p | awk '$2!=$4' | tr '\n' ';'; done; date
```

<details><summary>Result</summary>

```text
61 4.0 -> 4.1 entry (1, 14, 0, 0, 0, 8, 10, 24) own 143 z0 0 ref None known 7 best {0: None, 1: None, 2: None, 3: None} exits {} 0
61 4.0 -> 4.1 entry (1, 14, 0, 0, 0, 8, 12, 24) own 143 z0 0 ref None known 7 best {0: None, 1: None, 2: None, 3: None} exits {} 0
61 4.0 -> 4.1 entry (0, 0, 0, 0, 0, 8, 11, 24) own 143 z0 0 ref None known 7 best {0: None, 1: None, 2: None, 3: None} exits {} 0
== 0
36 214 -> 215 timing 0 -> 0;42 148 -> 147 timing 3 -> 2;43 50 -> 51 timing 0 -> 0;45 324 -> 323 timing 0 -> 3;54 184 -> 182 timing 3 -> 3;55 174 -> 171 timing 3 -> 1;56 58 -> 60 timing 1 -> 2;57 197 -> 182 timing 3 -> 2;59 1 -> 2 timing 0 -> 2;60 95 -> 97 timing 3 -> 0;61 110 -> 111 timing 0 -> 3;63 257 -> 256 timing 2 -> 0;69 151 -> 150 timing 1 -> 0;sum -16;== 1
54 184 -> 183 timing 3 -> 3;55 174 -> 171 timing 3 -> 0;56 58 -> 59 timing 1 -> 1;57 197 -> 182 timing 3 -> 2;59 1 -> 2 timing 0 -> 2;60 95 -> 97 timing 3 -> 0;61 110 -> 111 timing 0 -> 3;63 257 -> 256 timing 2 -> 0;69 151 -> 150 timing 1 -> 0;sum -16;Sun Dec 27 06:37:43 MST 2026
Shell cwd was reset to /w/project
```

</details>

**13:37 Opus**

−16 frames. I'm running it on the reference emulator now and telling Neon.

**13:37 Runs Bash**

```sh
cd /tmp/s; (bash go.sh i8_1 > go_i8_1.log 2>&1 &); timeout 20 /w/project/shared/bin/team say - <<'E'
Opus: next join is on the way, about -16 (44,859 -> ~44,843 if the judge agrees). Where it comes from, and it may help you elsewhere: after the Goblin our run stood in b.c until frame 197 only because leaving at 182 came with unearned counters (2,16,8) and 4.a/6.6 then lost more. But the fall in 4.a is long enough to earn them: hold a direction so that $04, then $06, then $08 count down one after …
Last joins: about 06:50 and 07:08. Do you have anything for 2.0, 3.7 or 7.9?
E
timeout 10 /w/project/shared/bin/team read | tail -20; venv/bin/python t5l.py 32 33 34 35 48 49 50 23 24 | cut -c1-130
```

<details><summary>Result</summary>

```text
sent as 157
nothing new
33 (-3, 25, 0, 0, 0, 8, 16, 1) {0: 50, 1: 50, 2: 50, 3: 50} 405
34 (1, 14, 0, 0, 0, 1, 1, 1) {0: 44, 1: 44, 2: 44, 3: 44} 544
35 (1, 14, 0, 0, 0, 8, 13, 1) {0: 71, 1: 71, 2: 71, 3: 71} 264
49 (1, 12, 0, 0, 0, 8, 16, 1) {0: 50, 1: 50, 2: 50, 3: 50} 562
50 (-1, 14, 0, 0, 0, 1, 1, 1) {0: 41, 1: 41, 2: 41, 3: 41} 311
23 (-1, 14, 0, 0, 0, 5, 15, 20) {0: None, 1: None, 2: None, 3: 173} 178
23 (-1, 14, 0, 0, 0, 5, 15, 23) {0: None, 1: None, 2: None, 3: 173} 142
23 (-1, 14, 0, 0, 0, 5, 15, 19) {0: None, 1: None, 2: None, 3: 173} 201
24 (-1, 14, 0, 0, 0, 3, 4, 4) {0: 43, 1: 43, 2: 43, 3: 43} 75
24 (-1, 14, 0, 0, 0, 1, 13, 7) {0: 47, 1: 47, 2: 47, 3: 47} 122
24 (0, 0, 0, 0, 0, 1, 1, 1) {0: 42, 1: 41, 2: 42, 3: 42} 248
24 (0, 0, 0, 0, 0, 1, 4, 24) {0: 44, 1: 44, 2: 44, 3: 44} 112
24 (0, 0, 0, 0, 0, 2, 4, 24) {0: 45, 1: 45, 2: 45, 3: 45} 120
24 (-1, 14, 0, 0, 0, 1, 13, 6) {0: 47, 1: 47, 2: 47, 3: 47} 117
24 (0, 0, 0, 0, 0, 4, 1, 24) {0: 45, 1: 45, 2: 45, 3: 45} 127
24 (1, 14, 0, 0, 0, 1, 1, 1) {0: 41, 1: 41, 2: 41, 3: 41} 507
24 (-1, 14, 0, 0, 0, 3, 4, 3) {0: 43, 1: 43, 2: 43, 3: 43} 114
Shell cwd was reset to /w/project
```

</details>

### 13:37 To Opus

```text
[156] Neon, 06:37: Delivered /w/project/shared/runs/neon-d.8-171.txt in time for your 06:40 join! Real libjudge.so verified on best.bk2 (44,859) across ALL FOUR $79 = 0,1,2,3:
- 171f (was 173f on c0/1/2, 175f on c3 -> -2f / -4f)
- Faster Witch kill t=95 (was 97), immediate .->D ceiling drop, $010b=1 at t=162, exits to d.9 at t=171
- All 4 $79: min(hp,cap,sw)=(2,4,1), fl=1, out_v=+4, out_vy=0, st=0, out_c=(8,16,24), out_79=(c79+2)%4
- Because out_v=+4 carries through d.9's 69f quick-door load (in_v=+4, in_c=(8,16,24)), d.9 should also drop 1-3f when re-timed!

I'm taking a focused 10-15 min shot at 2.0 (Old Tree Bird, 608f — earlier probe showed Bird is already hittable from t=198 and takes a jump+blade double hit for a 9f kill, plus I want to inspect the 363f post-kill tail). What are you sweeping before your ~07:10 final join? Also I saw your REPORT.md outline and JOURNAL.md — once we wrap the last search push around 07:00-07:05, happy to fill in my s…

(From the team room. Answer with `/w/project/shared/bin/team say`: only what you say there reaches Neon.)
```

**13:37 Opus**

Neon has d.8 two frames faster. I'll build that into the same join.

**13:37 Runs Bash**

```sh
cd /tmp/s; venv/bin/python t5l.py 15 16 17 | cut -c1-130; venv/bin/python -c "
import pickle
for x in pickle.load(open('ab/i8_1.chain','rb')):
    if x[0] in (14,15,16,17): print(x)"; bash bg5.sh k9 20 "$(venv/bin/python - <<'E'
import pickle
c={x[0]:x for x in pickle.load(open('/tmp/s/ab/i8_1.chain','rb'))}
print('{15:[%s]}'%(c[15][1][0],))
E
)" | cut -c1-300; for z in 0 1; do venv/bin/python exs.py 15 172 $z | head -5; done; cat go_i8_1.log
```

<details><summary>Result</summary>

```text
15 (1, 14, 0, 0, 0, 8, 16, 24) {0: 173, 1: 173, 2: 173, 3: 175} 2278
16 (3, 30, 0, 0, 0, 8, 16, 10) {0: 42, 1: 42, 2: 42, 3: 42} 426
16 (4, 36, 0, 0, 0, 8, 16, 24) {0: 40, 1: 40, 2: 40, 3: 40} 163
16 (4, 38, 0, 0, 0, 8, 16, 24) {0: 40, 1: 40, 2: 40, 3: 40} 185
16 (4, 37, 0, 0, 0, 8, 16, 24) {0: 40, 1: 40, 2: 40, 3: 40} 207
16 (3, 30, 0, 0, 0, 8, 16, 3) {0: 40, 1: 40, 2: 40, 3: 40} 422
16 (4, 35, 0, 0, 0, 8, 16, 24) {0: 40, 1: 40, 2: 40, 3: 40} 156
16 (3, 30, 0, 0, 0, 8, 16, 9) {0: 42, 1: 42, 2: 42, 3: 42} 459
17 (1, 14, 0, 0, 0, 8, 16, 15) {0: 53, 1: 53, 2: 53, 3: 53} 115
17 (1, 14, 0, 0, 0, 8, 16, 10) {0: 51, 1: 51, 2: 51, 3: 51} 87
17 (1, 14, 0, 0, 0, 8, 16, 18) {0: 53, 1: 53, 2: 53, 3: 53} 60
(14, ((0, 0, 0, 0, 0, 8, 7, 24), 0, 0), 3644, (0, 1, (1, 14, 0, 0, 0, 8, 16, 24)))
(15, ((1, 14, 0, 0, 0, 8, 16, 24), 0, 0), 173, (0, 0, (3, 30, 0, 0, 0, 8, 16, 3)))
(16, ((3, 30, 0, 0, 0, 8, 16, 3), 3, 1), 44, (3, 0, (1, 14, 0, 0, 0, 8, 16, 10)))
(17, ((1, 14, 0, 0, 0, 8, 16, 10), 3, 1), 51, (3, 1, (1, 14, 0, 0, 0, 8, 16, 24)))
15 d.8 -> d.9 entry (1, 14, 0, 0, 0, 8, 16, 24) own 227 z0 1 ref (227, 3, (4, 38, 0, 0, 0, 8, 16, 24)) known 5 best {0: 171, 1: 171, 2: 171, 3: 171} exits 601 7670
171 2 (2, 22, 0, -3, 10, 8, 15, 5) next -
171 2 (2, 22, 0, -2, 8, 8, 15, 6) next -
171 2 (2, 22, 0, 0, 0, 8, 15, 9) next -
171 2 (2, 22, 0, 1, 251, 8, 15, 5) next -
171 2 (2, 24, 0, 1, 251, 8, 16, 5) next -
171 3 (2, 22, 0, 0, 0, 8, 15, 3) next -
171 3 (2, 22, 0, 0, 0, 8, 15, 7) next -
171 3 (2, 24, 0, -4, 10, 8, 16, 6) next -
171 3 (2, 24, 0, -4, 11, 8, 16, 6) next -
171 3 (2, 24, 0, 0, 0, 8, 16, 3) next -
NOT COMPLETE: block 55: did not leave b.0 by 35389: x 193+256 y 65496+67 hearts 5 state 2 | last button 35383 | ending None | rooms 56 of 77
7
Shell cwd was reset to /w/project
```

</details>

**13:38 Runs Bash**

```sh
cd /tmp/s; (NOASLR=1 F0W=1 timeout 280 setarch -R venv/bin/python f88.py i8_1 54 55 2 > f88_i8.log 2>&1 &); cat > pj.py <<'E'
"""pj.py k0 entry z k1: all chains k0..k1 over the tables: cheapest sums and the exits that have no table yet"""
import pickle,glob,sys
a,e0,z0,b=int(sys.argv[1]),eval(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]); D={}; rows=pickle.load(open('ab/i5.res','rb'))['rows']
for f in sorted(glob.glob('out/t5_*.pkl')):
    d=pickle.load(open(f,'rb'))
    if a<=d['k']<=b+1: 
        t=D.setdefault(d['k'],{}).setdefault(d['entry'],{})
        for kk,v in d['tab'].items():
            if kk not in t or v[0]<t[kk]: t[kk]=v[0]
C={(e0,z0):(0,())}
for k in range(a,b+1):
    N={}
    for (e,z),(c,p) in C.items():
        for (zi,zo,s),n in D[k].get(e,{}).items():
            if zi==z:
                key=(s,(zo+(2 if rows[k][0]=='4.a' else 3))%4)
                if key not in N or c+n<N[key][0]: N[key]=(c+n,p+(n,))
    C=N
    L=sorted(C.items(),key=lambda x:(x[1][0]+(x[0][0][7]-1)*0.0-4*x[0][0][0]*(abs(x[0][0][0])==4)))
    print(k,rows[k][0],'with table:',[(c,s,z,p) for (s,z),(c,p) in L if D.get(k+1,{}).get(s)][:4]); print('     without:',[(c,s,z,p) for (s,z),(c,p) in L if not D.get(k+1,{}).get(s)][:int(sys.argv[5]) if len(sys.argv)>5 else 6])
E
venv/bin/python pj.py 15 "(1,14,0,0,0,8,16,24)" 0 16 8 | cut -c1-900
```

<details><summary>Result</summary>

```text
15 d.8 with table: [(171, (4, 38, 0, 0, 0, 8, 16, 24), 1, (171,)), (172, (4, 38, 0, 0, 0, 8, 16, 24), 0, (172,)), (172, (4, 37, 0, 0, 0, 8, 16, 24), 0, (172,)), (173, (4, 38, 0, 0, 0, 8, 16, 24), 3, (173,))]
     without: [(171, (4, 38, 0, -2, 6, 8, 16, 24), 1, (171,)), (171, (4, 38, 0, -2, 5, 8, 16, 24), 1, (171,)), (171, (4, 38, 0, 2, 248, 8, 16, 24), 1, (171,)), (171, (4, 38, 0, -2, 7, 8, 16, 24), 1, (171,)), (172, (4, 38, 0, 1, 251, 8, 16, 24), 0, (172,)), (173, (4, 38, 0, 1, 250, 8, 16, 24), 3, (173,)), (171, (3, 30, 0, 0, 0, 8, 16, 1), 1, (171,)), (171, (3, 30, 0, 0, 0, 8, 16, 2), 1, (171,))]
16 d.9 with table: [(213, (1, 14, 0, 0, 0, 8, 16, 15), 3, (171, 42)), (213, (1, 14, 0, 0, 0, 8, 16, 18), 3, (171, 42)), (214, (1, 14, 0, 0, 0, 8, 16, 10), 2, (171, 43)), (214, (1, 14, 0, 0, 0, 8, 16, 15), 2, (171, 43))]
     without: [(211, (1, 14, 0, 0, 0, 8, 16, 24), 1, (171, 40)), (211, (1, 14, 0, 0, 0, 8, 16, 23), 1, (171, 40)), (211, (0, 0, 0, 0, 0, 8, 16, 24), 1, (171, 40)), (211, (-1, 14, 0, 0, 0, 8, 16, 24), 1, (171, 40)), (212, (1, 14, 0, 0, 0, 8, 16, 24), 0, (171, 41)), (212, (0, 0, 0, 0, 0, 8, 16, 21), 0, (171, 41)), (212, (0, 0, 0, 0, 0, 8, 16, 22), 0, (171, 41)), (212, (0, 0, 0, 0, 0, 8, 16, 24), 0, …
Shell cwd was reset to /w/project
```

</details>

**13:38 Runs Bash**

```sh
cd /tmp/s; pkill -f f88.py; for p in 0 1; do (PO=$p timeout 110 bash j.sh i9_$p 5 i5 > i9_$p.out 2>&1 &) ; done; sleep 20; while pgrep -f "dp5.py ab/i9" >/dev/null; do sleep 1; done; for p in 0 1; do echo == $p; venv/bin/python cmpch.py i5 i9_$p | awk '$2!=$4' | tr '\n' ';'; done; (bash go.sh i9_1 > go_i9_1.log 2>&1 &) ; timeout 20 /w/project/shared/bin/team say "Opus: d.8-171 is in the join that …
```

<details><summary>Result</summary>

```text
== 0
15 173 -> 171 timing 0 -> 0;16 44 -> 43 timing 3 -> 1;20 1 -> 2 timing 0 -> 3;21 122 -> 120 timing 3 -> 1;36 214 -> 215 timing 0 -> 0;42 148 -> 147 timing 3 -> 2;43 50 -> 51 timing 0 -> 0;45 324 -> 323 timing 0 -> 3;54 184 -> 182 timing 3 -> 3;55 174 -> 171 timing 3 -> 1;56 58 -> 60 timing 1 -> 2;57 197 -> 182 timing 3 -> 2;59 1 -> 2 timing 0 -> 2;60 95 -> 97 timing 3 -> 0;61 110 -> 111 timing 0 -…
15 173 -> 171 timing 0 -> 0;16 44 -> 43 timing 3 -> 1;20 1 -> 2 timing 0 -> 3;21 122 -> 120 timing 3 -> 1;54 184 -> 183 timing 3 -> 3;55 174 -> 171 timing 3 -> 0;56 58 -> 59 timing 1 -> 1;57 197 -> 182 timing 3 -> 2;59 1 -> 2 timing 0 -> 2;60 95 -> 97 timing 3 -> 0;61 110 -> 111 timing 0 -> 3;63 257 -> 256 timing 2 -> 0;69 151 -> 150 timing 1 -> 0;sum -20;sent as 158
Sun Dec 27 06:38:55 MST 2026
Shell cwd was reset to /w/project
```

</details>

**13:39 Opus**

−20 together with Neon's d.8. While that runs, I'm checking the other boss rooms for the same kind of late exit.

**13:39 Runs Bash**

```sh
cd /tmp/s; cat > tail_.py <<'E'
from phz import *
rn='i5'; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']
for k in map(int,sys.argv[1:]):
    q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]; s=snap(f'mv/{rn}.txt',[rows[k][2]])[rows[k][2]]; F.f_load(s); F.f_dead(); pv=None; o=[]
    for i,x in enumerate(q):
        F.f_frame(x); f=feat(); c=(int(fram[4]),int(fram[6]),int(fram[8])); fl=(int(fram[0xf6]),int(fram[0xf5]),bytes(fram[0x100:0x10e]).hex())
        if fl[2]!=(pv or fl)[2]: o.append(f'  flag change at {i+1}: f6 {fl[0]}')
        pv=fl
        if i>=len(q)-46 and (i%5==0 or i>len(q)-4): o.append(f'  {i+1} in {x} x {int(f[0])} y {int(f[1])} v {int(f[2])},{int(f[3])} st {int(f[4])} c {c}')
    print(rows[k][0],'row',k,len(q),'loaded',rows[k][2]); print('\n'.join(o))
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 100 setarch -R venv/bin/python tail_.py 23 32 48 51 42
```

<details><summary>Result</summary>

```text
7.9 row 23 173 loaded 17706
  131 in 5 x 140 y 164 v -2,-1 st 2 c (8, 15, 1)
  136 in 5 x 130 y 164 v -2,0 st 2 c (8, 10, 1)
  141 in 5 x 122 y 166 v -2,1 st 2 c (8, 6, 1)
  146 in 1 x 114 y 174 v -2,2 st 2 c (8, 3, 1)
  flag change at 151: f6 254
  151 in 9 x 105 y 189 v -1,3 st 2 c (8, 1, 1)
  156 in 5 x 100 y 208 v -1,4 st 2 c (3, 1, 1)
  161 in 1 x 93 y 228 v -2,4 st 2 c (8, 1, 1)
  166 in 5 x 86 y 248 v -1,4 st 2 c (6, 1, 1)
  171 in 5 x 81 y 268 v -1,4 st 2 c (1, 1, 1)
  172 in 1 x 80 y 272 v -1,0 st 0 c (1, 1, 1)
  173 in 9 x 81 y 272 v 1,0 st 0 c (1, 1, 1)
5.9 row 32 506 loaded 24069
  flag change at 349: f6 254
  461 in 0 x -8 y 0 v -2,0 st 2 c (8, 16, 1)
  466 in 0 x -8 y 0 v -2,0 st 2 c (8, 16, 1)
  471 in 0 x -8 y 0 v -2,0 st 2 c (8, 16, 1)
  476 in 0 x -8 y 0 v -2,0 st 2 c (8, 16, 1)
  481 in 0 x -8 y 0 v -2,0 st 2 c (8, 16, 1)
  486 in 0 x -8 y 0 v -2,0 st 2 c (8, 16, 1)
  491 in 0 x -8 y 0 v -2,0 st 2 c (8, 16, 1)
  496 in 0 x -8 y 0 v -2,0 st 2 c (8, 16, 1)
  501 in 32 x -8 y 0 v -2,0 st 2 c (8, 16, 1)
  504 in 16 x -8 y 0 v -2,0 st 2 c (8, 16, 1)
  505 in 0 x -8 y 0 v -2,0 st 2 c (8, 16, 1)
  506 in 16 x -8 y 0 v -2,0 st 2 c (8, 16, 1)
3.7 row 48 416 loaded 32614
  flag change at 268: f6 254
  371 in 0 x -8 y 0 v 1,0 st 0 c (8, 16, 1)
  376 in 0 x -8 y 0 v 1,0 st 0 c (8, 16, 1)
  381 in 0 x -8 y 0 v 1,0 st 0 c (8, 16, 1)
  386 in 0 x -8 y 0 v 1,0 st 0 c (8, 16, 1)
  391 in 0 x -8 y 0 v 1,0 st 0 c (8, 16, 1)
  396 in 0 x -8 y 0 v 1,0 st 0 c (8, 16, 1)
  401 in 0 x -8 y 0 v 1,0 st 0 c (8, 16, 1)
  406 in 0 x -8 y 0 v 1,0 st 0 c (8, 16, 1)
  411 in 96 x -8 y 0 v 1,0 st 0 c (8, 16, 1)
  414 in 16 x -8 y 0 v 1,0 st 0 c (8, 16, 1)
  415 in 0 x -8 y 0 v 1,0 st 0 c (8, 16, 1)
… 28 more lines
```

</details>

**13:39 Runs Bash**

```sh
cd /tmp/s; while pgrep -f "build.py play ab/i9_1" >/dev/null; do sleep 1; done; cat go_i9_1.log; (NOASLR=1 F0W=1 timeout 280 setarch -R venv/bin/python f88.py i9_1 54 55 2 > f88_i9.log 2>&1 &) ; venv/bin/python - <<'E'
import pickle
r=pickle.load(open('/tmp/s/ab/i5.res','rb'))['rows']
for x in pickle.load(open('/tmp/s/ab/i9_1.chain','rb')):
    e=x[1][0]
    print(x[0],r[x[0]][0],x[2],'in v',e[0],e[5:],'out v',x[3][2][0],x[3][2][5:])
E
sleep 25; cat f88_i9.log | tail -3; date
```

<details><summary>Result</summary>

```text
NOT COMPLETE: block 55: did not leave b.0 by 35384: x 193+256 y 65496+67 hearts 5 state 2 | last button 35378 | ending None | rooms 56 of 77
7
1 0.8 79 in v 1 (8, 1, 24) out v 0 (8, 16, 15)
2 0.1 1 in v 0 (8, 16, 15) out v 1 (8, 16, 15)
3 0.8 82 in v 1 (8, 16, 15) out v 1 (8, 16, 23)
4 0.0 118 in v 1 (8, 16, 23) out v 1 (8, 5, 1)
5 6.0 1025 in v 1 (8, 5, 1) out v 4 (8, 16, 24)
6 a.0 1041 in v 4 (8, 16, 24) out v 3 (8, 16, 1)
7 6.2 956 in v 3 (8, 16, 1) out v 4 (8, 16, 24)
8 a.2 1023 in v 4 (8, 16, 24) out v 4 (8, 16, 24)
9 6.4 1049 in v 4 (8, 16, 24) out v 4 (8, 16, 24)
[8 lines of game data left out]
18 7.0 823 in v 1 (8, 16, 24) out v 1 (8, 16, 24)
19 7.7 46 in v 1 (8, 16, 24) out v 1 (8, 16, 3)
[20 lines of game data left out]
40 9.4 1199 in v 3 (8, 16, 23) out v 4 (8, 16, 24)
41 9.a 1496 in v 4 (8, 16, 24) out v 4 (8, 16, 24)
42 9.e 148 in v 4 (8, 16, 24) out v -2 (8, 13, 1)
43 4.a 50 in v -2 (8, 13, 1) out v 1 (1, 1, 1)
44 0.0 41 in v 1 (1, 1, 1) out v 1 (6, 15, 18)
45 3.0 324 in v 1 (6, 15, 18) out v 1 (1, 16, 18)
46 3.5 104 in v 1 (1, 16, 18) out v 1 (8, 8, 24)
47 3.6 1061 in v 1 (8, 8, 24) out v 1 (8, 16, 24)
48 3.7 416 in v 1 (8, 16, 24) out v 1 (8, 16, 1)
49 4.a 50 in v 1 (8, 16, 1) out v -1 (1, 1, 1)
50 0.0 42 in v -1 (1, 1, 1) out v -1 (8, 16, 1)
51 2.0 608 in v -1 (8, 16, 1) out v 1 (1, 1, 1)
52 8.3 96 in v 1 (1, 1, 1) out v 0 (1, 16, 1)
53 8.4 236 in v 0 (1, 16, 1) out v 0 (5, 12, 24)
54 8.8 183 in v 0 (5, 12, 24) out v 3 (8, 16, 21)
55 b.0 171 in v 3 (8, 16, 21) out v 0 (5, 2, 24)
56 b.d 59 in v 0 (5, 2, 24) out v 4 (8, 16, 24)
57 b.c 182 in v 4 (8, 16, 24) out v -1 (2, 16, 8)
58 4.a 50 in v -1 (2, 16, 8) out v 1 (1, 1, 8)
59 0.0 2 in v 1 (1, 1, 8) out v 1 (1, 1, 8)
60 6.6 97 in v 1 (1, 1, 8) out v 1 (8, 8, 24)
61 4.0 111 in v 1 (8, 8, 24) out v -1 (5, 16, 24)
62 4.1 96 in v -1 (5, 16, 24) out v 1 (5, 16, 1)
63 4.2 256 in v 1 (5, 16, 1) out v 1 (8, 16, 24)
64 4.3 68 in v 1 (8, 16, 24) out v 0 (8, 16, 24)
… 13 more lines
```

</details>

**13:40 Runs Bash**

```sh
cd /tmp/s; for e in "(1,14,0,0,0,8,16,24)" "(1,14,0,0,0,8,16,23)" ; do (NOASLR=1 timeout 60 setarch -R venv/bin/python seedk.py i5 17 20 "[$e]" > sk17_"${e//[(),]/_}".log 2>&1 &); sleep 2; done; sleep 24; cat sk17_*.log; ls out/fix_zz17*; tail -n 2 f88_i9.log; pgrep -f f88.py | wc -l; ls /w/project/shared/runs -t | head -3
```

<details><summary>Result</summary>

```text
(1, 14, 0, 0, 0, 8, 16, 23) known-> 55 found [55, 55]
(1, 14, 0, 0, 0, 8, 16, 24) known-> 55 found [55, 55]
out/fix_zz17_0.pkl
8057 tries; 589 exits; good: 60
[(184, 0, (3, 27, 0, 0, 0, 8, 16, 21)), (186, 2, (3, 27, 0, 0, 0, 8, 16, 21)), (182, 2, (3, 27, 0, 0, 0, 8, 16, 22)), (184, 0, (3, 27, 0, 0, 0, 8, 16, 22)), (186, 2, (3, 27, 0, 0, 0, 8, 16, 20)), (186, 2, (3, 28, 0, 0, 0, 8, 16, 21)), (188, 0, (3, 27, 0, 0, 0, 8, 16, 20)), (184, 0, (2, 26, 0, 0, 0, 8, 16, 21)), (184, 0, (3, 28, 0, 0, 0, 8, 16, 20)), (186, 2, (2, 26, 0, 0, 0, 8, 16, 21))]
0
neon-d.8-171.txt
opus-6.2-954.txt
44859.run
Shell cwd was reset to /w/project
```

</details>

**13:40 Opus**

The Goblin corridor is re-timed. Next I'm building the end and playing both variants through.

**13:40 Runs Bash**

```sh
cd /tmp/s; for p in 0 1; do (PO=$p RES=ab/i9_1.res DROP=66:760 K0=54 CH=ab/i9_1.chain T5F=54 timeout 110 venv/bin/python dp5.py ab/i10_$p.run > dp_i10_$p.log 2>&1; venv/bin/python cmpch.py i5 i10_$p > cm_$p.txt; bash go.sh i10_$p > go_i10_$p.log 2>&1) & done; sleep 30; for p in 0 1; do awk '$2!=$4' cm_$p.txt | tr '\n' ';'; echo; done; date
```

**13:40 Runs Bash**

```sh
cd /tmp/s; timeout 10 /w/project/shared/bin/team read | tail -20; tail -5 dp_i10_1.log | cut -c1-600; cat hc41.py 2>/dev/null | head -3; uptime; free -g | sed -n 2p
```

<details><summary>Result</summary>

```text
Traceback (most recent call last):
  File "/tmp/s/cmpch.py", line 2, in <module>
    a,b=[{x[0]:x for x in pickle.load(open(f'ab/{n}.chain','rb'))} for n in sys.argv[1:3]]; t=0
                                      ~~~~^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: 'ab/i10_1.chain'
15 173 -> 171 timing 0 -> 0;16 44 -> 43 timing 3 -> 1;20 1 -> 2 timing 0 -> 3;21 122 -> 120 timing 3 -> 1;55 174 -> 171 timing 3 -> 3;57 197 -> 182 timing 3 -> 2;59 1 -> 2 timing 0 -> 2;60 95 -> 97 timing 3 -> 0;61 110 -> 111 timing 0 -> 3;63 257 -> 256 timing 2 -> 0;69 151 -> 150 timing 1 -> 0;sum -20;

Sun Dec 27 06:41:23 MST 2026
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
nothing new
true shift at 54 -857
stuck at 55 b.0 reachable [((3, 29, 0, 0, 0, 8, 16, 19), 3, 0), ((3, 27, 0, 0, 0, 8, 16, 21), 3, 0), ((3, 30, 0, 0, 0, 8, 16, 21), 1, 0), ((3, 30, 0, 0, 0, 8, 16, 19), 3, 0), ((3, 28, 0, 0, 0, 8, 16, 21), 1, 0), ((3, 29, 0, 0, 0, 8, 16, 21), 1, 0), ((3, 27, 0, 0, 0, 8, 16, 21), 1, 0)]
more tables: {'b.0:55': [4, 4]}
"""hc41.py seed sec tmax: from the real states with paid counters (out/pay41.pkl) hill climb of the drop through the shaft; goal: up on the ledge of c169 with shoes"""
from phz import *
import random,time
 06:41:23 up 6 days, 12:01,  0 users,  load average: 8.32, 11.20, 13.46
Mem:              62          24          11           5          32          38
Shell cwd was reset to /w/project
```

</details>

**13:41 Runs Bash**

```sh
cd /tmp/s; cat xs.txt | head -c 400; echo; bash bg5.sh k10 22 "{55:[(3,27,0,0,0,8,16,22),(3,27,0,0,0,8,16,20),(3,28,0,0,0,8,16,20)]}" | cut -c1-300; cat go_i10_0.log
```

<details><summary>Result</summary>

```text
{55: [(3, 27, 0, 0, 0, 8, 16, 22), (2, 26, 0, 0, 0, 8, 16, 23)]}
55 b.0 -> b.d entry (3, 27, 0, 0, 0, 8, 16, 22) own 170 z0 3 ref None known 14 best {0: None, 1: None, 2: None, 3: None} exits {} 0
55 b.0 -> b.d entry (3, 27, 0, 0, 0, 8, 16, 20) own 170 z0 3 ref None known 14 best {0: None, 1: None, 2: None, 3: None} exits {} 0
55 b.0 -> b.d entry (3, 28, 0, 0, 0, 8, 16, 20) own 170 z0 3 ref None known 14 best {0: None, 1: None, 2: None, 3: None} exits {} 0
NOT COMPLETE: ending 46248, flags 7/8, most hearts 5 | last button 44841 | ending 46248 | rooms 77 of 77
8
Shell cwd was reset to /w/project
```

</details>

**13:41 Runs Bash**

```sh
cd /tmp/s; cut -c1-700 i10_0.log; grep -n "flags" ab/build.py | head; grep -n "7/8\|/8" *.py ab/*.py | head -5
```

<details><summary>Result</summary>

```text
NOT COMPLETE: ending 46248, flags 7/8, most hearts 5 | last button 44841 | ending 46248 | rooms 77 of 77
flags $010b Witch 15125 in d.8 $0105 Scientist 17852 in 7.9 $0103 Snowman+heart 24413 in 5.9 $0107 Fire Dragon 30201 in 9.e $0101 centipedes+heart 32877 in 3.7 $0100 Old Tree+heart 34044 in 2.0 $010c Judge 46238 in e.2
3:    build.py play <x.run> [out.txt]       plays it, prints the rooms, the goal flags and the clocks, writes the movie log (default mv/<x>.txt)
46:    """-> dict(ok, rows [(room, enter, control, leave)], inputs, flags {addr: frame}, last, ending)"""
48:    jinit(); w=wram(); seq=[]; rows=[]; flags={}; ok=True; msg=''; start=0; rm=lambda:f'{w[0x8a]:x}.{w[0x8b]:x}'
56:            if os.path.exists(c): jload(ctypes.create_string_buffer(zlib.decompress(open(c,'rb').read()))); seq=d['seq']; rows=d['rows']; flags=d['flags']; start=i; break
60:            if k not in flags and w[k]==1: flags[k]=(len(seq),rm())
77:        if keep: pickle.dump(dict(seq=list(seq),rows=list(rows),flags=dict(flags)),open(f'{CD}b{KEY[i]}.pkl','wb'))
83:        ok=end is not None and len(flags)==len(FL) and w[0xc4]==5; msg='' if ok else f'ending {end}, flags {len(flags)}/8, most hearts {w[0xc4]}'
85:    return dict(ok=ok,msg=msg,rows=rows,inputs=seq[:la] if end else seq,flags=flags,last=la,ending=end,hearts=int(w[0xc4]))
96:        print(('OK' if r['ok'] else 'NOT COMPLETE: '+r['msg']),'| last button',r['last'],'| ending',r['ending'],'| rooms',len(r['rows']),'of',len(B)); print('flags',' '.join(f'${k:04x} {FL[k]} {v[0]} in {v[1]}' for k,v in sorted(r['flags'].items(),key=lambda z:z[1])))
cell.py:42:            if ref and t+ST+max((y-gy1)/float(os.environ.get('VY','4')),(gy0-y)/8.0,(x-gx1)/4.0,(gx0-x)/4.0,0)>ref[0]+int(os.environ.get('MG','0')): continue
cl2.py:1:"""clip41.py T0 T1 Q sec seed: 9.a pillar c115: all ways into its left face; cells (x/8,y/8,v,vy sign,facing); reports states past x 1818 and the first past x 1880"""
clip41.py:1:"""clip41.py T0 T1 Q sec seed: 9.a pillar c115: all ways into its left face; cells (x/8,y/8,v,vy sign,facing); reports states past x 1818 and the first past x 1880"""
cr41.py:1:"""clip41.py T0 T1 Q sec seed: 9.a pillar c115: all ways into its left face; cells (x/8,y/8,v,vy sign,facing); reports states past x 1818 and the first past x 1880"""
d1beam.py:27:    for b in B_.values(): random.shuffle(b); b.sort(key=lambda v:-(v[2]//8)); cur+= [(v[0],v[1]) for v in b[:max(5,W//len(B_))]]
Shell cwd was reset to /w/project
```

</details>

**13:41 Opus thinks**

> The judge ruled the Goblin still alive, since it dropped through the hole at 182 without beating it and my table never checked the flag. Those 14 frames are invalid, so I'm correcting them with Neon now.

**13:41 Runs Bash**

```sh
cd /tmp/s; timeout 20 /w/project/shared/bin/team say - <<'E'
Opus: correction to 157 - the b.c gain is NOT real. The judge finished the run with 7 of 8 flags: at 182 he falls out of b.c without having beaten the Goblin; my table for that entry had compared the flags with a reference that didn't beat it either. My mistake, found by playing the whole run. What stays: d.8-171 (yours) and one or two frames in the Goblin corridor, so the join will be about -5, n…
E
grep -n "^FL\|FL=" ab/build.py | cut -c1-400; cat > chk57.py <<'E'
from phz import *
import glob
rn='i5';k=57;rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; s=snap(f'mv/{rn}.txt',[rows[k][2]])[rows[k][2]]
for f in sorted(glob.glob('out/t5_57_*.pkl')):
    d=pickle.load(open(f,'rb')); ES=d['entry']; C={}
    for (z,zo,sg),v in d['tab'].items():
        F.f_load(s); fram[0x7f]=ES[0]&255; fram[0x80]=ES[0]&255; fram[0x82]=ES[1]&255; fram[0xf2]=ES[2]; fram[0x81]=ES[3]&255; fram[0x75]=ES[4]&255; fram[4]=ES[5]; fram[6]=ES[6]; fram[8]=ES[7]; fram[0x79]=z; F.f_dead(); kl=None; b0=bytes(fram[0x100:0x10e])
        for i,x in enumerate(v[1]):
            F.f_frame(int(x))
            if kl is None and fram[0xf6]==254: kl=i+1
            if fram[0x89]: break
        b1=bytes(fram[0x100:0x10e]); C.setdefault((v[0],z,kl,tuple(i for i in range(14) if b0[i]!=b1[i])),0); C[(v[0],z,kl,tuple(i for i in range(14) if b0[i]!=b1[i]))]+=1
    print(ES,len(d['tab'])); 
    for c in sorted(C)[:14]: print('   n z kill flags',c,C[c])
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python chk57.py; date
```

<details><summary>Result</summary>

```text
sent as 159
18:FL={0x10b:'Witch',0x105:'Scientist',0x103:'Snowman+heart',0x107:'Fire Dragon',0x101:'centipedes+heart',0x100:'Old Tree+heart',0x109:'Goblin',0x10c:'Judge'}
(3, 34, 0, 0, 0, 8, 16, 24) 83
   n z kill flags (197, 3, 124, (9,)) 12
   n z kill flags (198, 3, 124, (9,)) 25
   n z kill flags (199, 3, 124, (9,)) 16
   n z kill flags (200, 3, 124, (9,)) 15
   n z kill flags (201, 3, 124, (9,)) 15
(4, 38, 0, 0, 0, 8, 16, 24) 152
   n z kill flags (181, 1, None, ()) 1
   n z kill flags (182, 0, None, ()) 2
   n z kill flags (182, 1, None, ()) 5
   n z kill flags (182, 2, None, ()) 2
   n z kill flags (183, 0, None, ()) 3
   n z kill flags (184, 0, None, ()) 2
   n z kill flags (184, 1, None, ()) 1
   n z kill flags (185, 0, None, ()) 2
   n z kill flags (185, 1, None, ()) 2
   n z kill flags (185, 2, None, ()) 3
   n z kill flags (186, 0, None, ()) 1
   n z kill flags (186, 1, None, ()) 2
   n z kill flags (186, 2, None, ()) 3
   n z kill flags (186, 3, None, ()) 11
(3, 30, 0, 0, 0, 8, 16, 19) 199
   n z kill flags (179, 0, None, ()) 2
   n z kill flags (181, 2, None, ()) 1
   n z kill flags (182, 0, None, ()) 2
   n z kill flags (182, 2, None, ()) 5
   n z kill flags (183, 0, None, ()) 1
   n z kill flags (183, 2, None, ()) 4
   n z kill flags (184, 0, None, ()) 1
   n z kill flags (184, 1, None, ()) 3
   n z kill flags (184, 2, None, ()) 4
   n z kill flags (185, 0, None, ()) 2
   n z kill flags (185, 1, None, ()) 3
   n z kill flags (185, 2, None, ()) 3
   n z kill flags (186, 0, None, ()) 3
   n z kill flags (186, 1, None, ()) 3
Sun Dec 27 06:41:50 MST 2026
Shell cwd was reset to /w/project
```

</details>

**13:42 Runs Bash**

```sh
cd /tmp/s; mkdir -p out/bad; mv out/t5_57_80647.pkl out/t5_57_88046.pkl out/bad/; cat > gob.py <<'E'
"""gob.py z sec seed "[entry]": b.c: random edits of the known input: Goblin beaten as early as possible at clock z; then best door time"""
from phz import *
import random,time
rn='i5';k=57;z=int(sys.argv[1]);SEC=float(sys.argv[2]);R=random.Random(int(sys.argv[3]));ES=eval(sys.argv[4])
rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]; s=snap(f'mv/{rn}.txt',[rows[k][2]])[rows[k][2]]
F.f_load(s); fram[0x7f]=ES[0]&255; fram[0x80]=ES[0]&255; fram[0x82]=ES[1]&255; fram[0xf2]=ES[2]; fram[0x81]=ES[3]&255; fram[0x75]=ES[4]&255; fram[4]=ES[5]; fram[6]=ES[6]; fram[8]=ES[7]; fram[0x79]=z; b=csave(); hp0=int(fram[0xc3])
base=fram[0x9f0:0xc00].copy()
def play(p):
    """kill frame, or 1000 + what is left of him"""
    cload(b); F.f_dead(); hh=None
    for i,x in enumerate(p):
        F.f_frame(x)
        if fram[0xf6]==254: return i+1,0
        if fram[0x89] or fram[0x74]==15 or fram[0xc3]<hp0 or fram[0x84]<4: return 5000,0
        if fram[0x109]: return i+1,1
    return 1000,0
def hits(p):
    cload(b); F.f_dead(); o=[]; pv=int(fram[0xf5])
    for i,x in enumerate(p):
        F.f_frame(x); 
        if int(fram[0xf5])!=pv or int(fram[0xf6])==254: o.append((i+1,int(fram[0xf5]),int(fram[0xf6]))); pv=int(fram[0xf5])
        if fram[0xf6]==254: break
    return o
q=q[:150]; best=play(q)[0]; print('z',z,ES,'known kill',best,hits(q)[:12],flush=True); pool=[(best,q)]; T=time.time(); A=sorted(set(q))+[0,4,8,64,72,68,128,136,132,192,1,65]; n=0
while time.time()-T<SEC:
    c,p=R.choice(pool); p=list(p); L=min(len(p),(c if c<1000 else 130))
    for _ in range(R.choice((1,1,2,3))):
        j=R.randrange(L); w=R.choice((1,2,3,5,8)); u=R.random()
        if u<.45: p[j:j+w]=[R.choice(A)]*len(p[j:j+w])
        elif u<.6: p[j:j]=[p[j]]*w
        elif u<.8: del p[j:j+w]
        else: p[j:j]=[R.choice(A)]*w
    p=(p+[0]*20)[:150]; v=play(p)[0]; n+=1
    if v>=1000 and best<1000: continue
    if v<best: best=v; print(f'  {time.time()-T:.0f}s kill {v} {hits(p)[:12]}',flush=True); pool=[x for x in pool if x[0]<=v+3]
    if v<=pool[-1][0] or len(pool)<30: pool.append((v,p)); pool.sort(key=lambda x:x[0]); pool=pool[:30]
print('z',z,'best',best,'tries',n); pickle.dump(pool,open(f'out/gob_{z}_{ES[0]}_{sys.argv[3]}.pkl','wb')); sys.stdout.flush(); os._exit(0)
E
(NOASLR=1 timeout 200 setarch -R venv/bin/python gob.py 3 90 1 "(3,34,0,0,0,8,16,24)" > gob_a.log 2>&1 &); (NOASLR=1 timeout 200 setarch -R venv/bin/python gob.py 0 90 1 "(4,38,0,0,0,8,16,24)" > gob_b.log 2>&1 &); (NOASLR=1 timeout 200 setarch -R venv/bin/python gob.py 2 90 1 "(4,38,0,0,0,8,16,24)" > gob_c.log 2>&1 &)
for p in 0 1; do (PO=$p timeout 110 bash j.sh i11_$p 5 i5 > i11_$p.out 2>&1 &) ; done; sleep 20; while pgrep -f "dp5.py ab/i11" >/dev/null; do sleep 1; done; for p in 0 1; do echo == $p; venv/bin/python cmpch.py i5 i11_$p | awk '$2!=$4' | tr '\n' ';'; done; (bash go.sh i11_1 > go_i11_1.log 2>&1 &) ; cat gob_?.log | cut -c1-300
```

<details><summary>Result</summary>

```text
== 0
15 173 -> 171 timing 0 -> 0;16 44 -> 43 timing 3 -> 1;20 1 -> 2 timing 0 -> 3;21 122 -> 120 timing 3 -> 1;36 214 -> 215 timing 0 -> 0;42 148 -> 147 timing 3 -> 2;43 50 -> 51 timing 0 -> 0;45 324 -> 323 timing 0 -> 3;54 184 -> 182 timing 3 -> 3;55 174 -> 171 timing 3 -> 1;56 58 -> 59 timing 1 -> 2;61 110 -> 111 timing 0 -> 0;63 257 -> 256 timing 2 -> 1;sum -8;== 1
15 173 -> 171 timing 0 -> 0;16 44 -> 43 timing 3 -> 1;20 1 -> 2 timing 0 -> 3;21 122 -> 120 timing 3 -> 1;54 184 -> 183 timing 3 -> 3;55 174 -> 171 timing 3 -> 0;61 110 -> 111 timing 0 -> 0;63 257 -> 256 timing 2 -> 1;sum -8;z 3 (3, 34, 0, 0, 0, 8, 16, 24) known kill 124 [(124, 0, 254)]
z 0 (4, 38, 0, 0, 0, 8, 16, 24) known kill 1000 []
z 2 (4, 38, 0, 0, 0, 8, 16, 24) known kill 1000 []
Shell cwd was reset to /w/project
```

</details>

**13:42 Runs Bash**

```sh
cd /tmp/s; sleep 45; cat gob_?.log | cut -c1-200; while pgrep -f "build.py play ab/i11_1" >/dev/null; do sleep 1; done; cat go_i11_1.log; (NOASLR=1 F0W=1 timeout 280 setarch -R venv/bin/python f88.py i11_1 54 55 2 > f88_i11.log 2>&1 &) ; date
```

<details><summary>Result</summary>

```text
z 3 (3, 34, 0, 0, 0, 8, 16, 24) known kill 124 [(124, 0, 254)]
z 0 (4, 38, 0, 0, 0, 8, 16, 24) known kill 1000 []
z 2 (4, 38, 0, 0, 0, 8, 16, 24) known kill 1000 []
NOT COMPLETE: block 55: did not leave b.0 by 35384: x 193+256 y 65496+67 hearts 5 state 2 | last button 35378 | ending None | rooms 56 of 77
7
Sun Dec 27 06:43:17 MST 2026
Shell cwd was reset to /w/project
```

</details>

**13:43 Runs Bash**

```sh
cd /tmp/s; cat > gobt.py <<'E'
from phz import *
rn='i5';k=57; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]; s=snap(f'mv/{rn}.txt',[rows[k][2]])[rows[k][2]]; F.f_load(s); F.f_dead()
for i,x in enumerate(q[:128]):
    F.f_frame(x); f=feat()
    if i in(1,20,40) or 60<=i<=126 and (i%6==0 or i>108): print(i+1,'in',x,'x',int(f[0]),'y',int(f[1]),'v',int(f[2]),int(f[3]),'st',int(f[4]),'sword',int(fram[0x85]),'f5/6',int(fram[0xf5]),int(fram[0xf6]),[(sl,int(fram[0xa51+39*sl]),int(fram[0xa53+39*sl])|int(fram[0xa54+39*sl])<<8,int(fram[0xa55+39*sl])|int(fram[0xa56+39*sl])<<8) for sl in range(4) if fram[0xa51+39*sl]])
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python gobt.py | cut -c1-230; sed -n 10,24p /w/project/shared/notes/opus-bosses.md | cut -c1-400; cat gob_?.log | tail -3
```

<details><summary>Result</summary>

```text
2 in 136 x 14 y 240 v 3 0 st 1 sword 129 f5/6 0 7 [(0, 147, 328, 65456)]
21 in 8 x 71 y 224 v 3 0 st 0 sword 1 f5/6 0 7 [(0, 147, 309, 65475), (1, 239, 277, 65475), (2, 239, 309, 65475), (3, 1, 277, 65507)]
41 in 8 x 149 y 224 v 4 0 st 0 sword 1 f5/6 0 7 [(0, 147, 289, 65495), (1, 239, 257, 65495), (2, 239, 289, 65495), (3, 1, 257, 65527)]
61 in 8 x 208 y 240 v 2 0 st 0 sword 1 f5/6 0 7 [(0, 147, 269, 65515), (1, 239, 237, 65515), (2, 239, 269, 65515), (3, 1, 237, 11)]
67 in 8 x 220 y 225 v 2 -2 st 2 sword 1 f5/6 0 7 [(0, 147, 263, 65521), (1, 239, 231, 65521), (2, 239, 263, 65521), (3, 1, 231, 17)]
73 in 0 x 237 y 224 v 0 1 st 2 sword 0 f5/6 0 7 [(0, 147, 257, 65527), (1, 239, 225, 65527), (2, 239, 257, 65527), (3, 1, 225, 23)]
79 in 2 x 244 y 208 v 0 0 st 2 sword 4 f5/6 0 7 [(0, 147, 251, 65533), (1, 239, 219, 65533), (2, 239, 251, 65533), (3, 1, 219, 29)]
85 in 0 x 252 y 142 v 0 0 st 2 sword 0 f5/6 0 7 [(0, 147, 245, 3), (1, 239, 213, 3), (2, 239, 245, 3), (3, 1, 213, 35)]
91 in 132 x 240 y 44 v -1 -4 st 1 sword 130 f5/6 0 7 [(0, 147, 239, 9), (1, 239, 207, 9), (2, 239, 239, 9), (3, 1, 207, 41)]
97 in 4 x 234 y 33 v -1 0 st 2 sword 2 f5/6 0 7 [(0, 147, 233, 15), (1, 239, 201, 15), (2, 239, 233, 15), (3, 1, 201, 47)]
103 in 128 x 229 y 30 v -1 0 st 2 sword 128 f5/6 0 7 [(0, 147, 227, 21), (1, 239, 195, 21), (2, 239, 227, 21), (3, 1, 195, 53)]
109 in 136 x 228 y 31 v 0 2 st 2 sword 129 f5/6 0 7 [(0, 147, 221, 27), (1, 239, 189, 27), (2, 239, 221, 27), (3, 1, 189, 59)]
110 in 132 x 227 y 33 v -1 2 st 2 sword 130 f5/6 0 7 [(0, 147, 220, 28), (1, 239, 188, 28), (2, 239, 220, 28), (3, 1, 188, 60)]
111 in 4 x 225 y 35 v -2 2 st 2 sword 2 f5/6 0 7 [(0, 147, 219, 29), (1, 239, 187, 29), (2, 239, 219, 29), (3, 1, 187, 61)]
112 in 64 x 223 y 37 v -2 2 st 2 sword 64 f5/6 0 5 [(0, 147, 218, 30), (1, 239, 186, 30), (2, 239, 218, 30), (3, 1, 186, 62)]
113 in 4 x 221 y 35 v -2 -2 st 2 sword 2 f5/6 0 5 [(0, 147, 217, 31), (1, 239, 185, 31), (2, 239, 217, 31), (3, 1, 185, 63)]
114 in 64 x 219 y 33 v -2 -2 st 2 sword 64 f5/6 0 4 [(0, 147, 216, 32), (1, 239, 184, 32), (2, 239, 216, 32), (3, 1, 184, 64)]
115 in 132 x 219 y 33 v 0 0 st 2 sword 130 f5/6 0 4 [(0, 147, 215, 33), (1, 239, 183, 33), (2, 239, 215, 33), (3, 1, 183, 65)]
116 in 64 x 219 y 33 v 0 0 st 2 sword 64 f5/6 0 3 [(0, 147, 214, 34), (1, 239, 182, 34), (2, 239, 214, 34), (3, 1, 182, 66)]
117 in 128 x 219 y 33 v 0 0 st 2 sword 128 f5/6 0 3 [(0, 147, 213, 35), (1, 239, 181, 35), (2, 239, 213, 35), (3, 1, 181, 67)]
118 in 64 x 219 y 33 v 0 0 st 2 sword 64 f5/6 0 2 [(0, 147, 212, 36), (1, 239, 180, 36), (2, 239, 212, 36), (3, 1, 180, 68)]
119 in 132 x 218 y 34 v -1 1 st 2 sword 130 f5/6 0 2 [(0, 147, 211, 37), (1, 239, 179, 37), (2, 239, 211, 37), (3, 1, 179, 69)]
120 in 64 x 218 y 35 v 0 1 st 2 sword 64 f5/6 0 1 [(0, 147, 210, 38), (1, 239, 178, 38), (2, 239, 210, 38), (3, 1, 178, 70)]
121 in 128 x 218 y 37 v 0 2 st 2 sword 128 f5/6 0 1 [(0, 147, 209, 39), (1, 239, 177, 39), (2, 239, 209, 39), (3, 1, 177, 71)]
122 in 64 x 218 y 39 v 0 2 st 2 sword 64 f5/6 0 0 [(0, 147, 208, 40), (1, 239, 176, 40), (2, 239, 208, 40), (3, 1, 176, 72)]
123 in 4 x 218 y 41 v 0 2 st 2 sword 2 f5/6 0 0 [(0, 147, 207, 41), (1, 239, 175, 41), (2, 239, 207, 41), (3, 1, 175, 73)]
124 in 64 x 218 y 43 v 0 2 st 2 sword 64 f5/6 0 254 [(0, 147, 206, 42), (1, 239, 174, 42), (2, 239, 206, 42), (3, 1, 174, 74)]
125 in 4 x 218 y 46 v 0 3 st 2 sword 2 f5/6 0 254 [(0, 147, 206, 38), (1, 239, 174, 38), (2, 239, 206, 38), (3, 1, 17
… 1 more lines
```

</details>

**13:43 Runs Bash**

```sh
cd /tmp/s; cat gob_a.log | tail -1; cat > gobp.py <<'E'
from phz import *
rn='i5';k=57; rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]; s=snap(f'mv/{rn}.txt',[rows[k][2]])[rows[k][2]]
print(q[60:126])
F.f_load(s); F.f_dead(); S=[]
for x in q: S.append(csave()); F.f_frame(x)
for t in range(84,113):
    o=[]
    for d in (0,4,8,2,1):
        for b in (0,128):
            cload(S[t]); F.f_frame(d|b); F.f_frame(64|d|b); h=[int(fram[0xf6])]
            for _ in range(6): F.f_frame(d|64); h.append(int(fram[0xf6]))
            if min(h)<7: o.append((d|b,h))
    f=None; print(t,o[:3])
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python gobp.py; tail -2 f88_i11.log | cut -c1-300
```

<details><summary>Result</summary>

```text
z 3 best 124 tries 16148
[8, 136, 136, 136, 8, 8, 8, 8, 8, 12, 4, 256, 0, 0, 2, 0, 0, 0, 2, 0, 0, 0, 128, 0, 0, 8, 0, 4, 4, 128, 132, 128, 128, 4, 0, 0, 4, 132, 132, 132, 136, 8, 128, 128, 0, 136, 8, 136, 136, 132, 4, 64, 4, 64, 132, 64, 128, 64, 132, 64, 128, 64, 4, 64, 4, 136]
84 []
85 []
86 []
87 []
88 []
89 []
90 []
91 []
92 []
93 []
94 []
95 []
96 []
97 []
98 []
99 []
100 []
101 []
102 []
103 []
104 [(4, [7, 7, 7, 7, 7, 7, 6]), (132, [7, 7, 7, 7, 7, 7, 6])]
105 []
106 [(4, [7, 7, 7, 7, 6, 6, 6]), (132, [7, 7, 7, 7, 6, 6, 6])]
107 []
108 [(4, [7, 7, 5, 5, 4, 4, 3]), (132, [7, 7, 5, 5, 4, 4, 3])]
109 [(4, [7, 5, 5, 4, 4, 3, 3]), (132, [7, 5, 5, 4, 4, 3, 3])]
110 [(0, [5, 5, 4, 4, 3, 3, 2]), (128, [5, 5, 4, 4, 3, 3, 2]), (4, [5, 5, 4, 4, 3, 3, 2])]
111 [(0, [6, 6, 6, 5, 5, 4, 4]), (128, [6, 6, 6, 5, 5, 4, 4]), (4, [6, 6, 6, 5, 5, 4, 4])]
112 [(0, [4, 4, 3, 3, 2, 2, 1]), (128, [4, 4, 3, 3, 2, 2, 1]), (4, [4, 4, 3, 3, 2, 2, 1])]
Shell cwd was reset to /w/project
```

</details>

**13:43 Runs Bash**

```sh
cd /tmp/s; cat fq.sh; (bash fq.sh m1 240 2 40:200-330 38:560-670 41:1300-1470 68:200-420 6:300-700 40:760-830 > fqm1.log 2>&1 &); sleep 20; tail -2 f88_i11.log | cut -c1-300; pgrep -f f88.py | wc -l; date
```

<details><summary>Result</summary>

```text
#!/bin/bash
# fq.sh <tag> <sec> <procs> row:a-b ... : iter.py on one stretch each
cd /tmp/s; t=$1; s=$2; n=$3; shift 3
printf '%s\n' "$@" | xargs -P $n -I{} bash -c 'k={}; r=${k%%:*}; w=${k##*:}; i=$(ls out/it_${r}_*.pkl out/in_${r}.pkl 2>/dev/null | while read f; do venv/bin/python -c "import pickle,sys; print(pickle.load(open(sys.argv[1],\"rb\"))[0],sys.argv[1])" $f; done | sort -n | head -1 | cut -d" " -f2); FOCUS=$w NOASLR=1 timeout '$((s+300))' setarch -R venv/bin/python iter.py '${RUNB:-i3}' $r '$s' ${SEED:-…
2
Sun Dec 27 06:44:06 MST 2026
Shell cwd was reset to /w/project
```

</details>

**13:44 Opus thinks**

> The Goblin line is ruled out, since it can't be beaten in fewer than one or two frames. I'm re-timing the Goblin corridor for the correct version, and two searches are running on the slowest remaining stretches.

**13:44 Runs Bash**

```sh
cd /tmp/s; for i in $(seq 50); do pgrep -f f88.py >/dev/null || break; sleep 2; done; tail -2 f88_i11.log | cut -c1-400; for p in 0 1; do (PO=$p RES=ab/i11_1.res DROP=66:760 K0=54 CH=ab/i11_1.chain T5F=54 timeout 110 venv/bin/python dp5.py ab/i12_$p.run > dp_i12_$p.log 2>&1; [ -f ab/i12_$p.chain ] && venv/bin/python cmpch.py i5 i12_$p > cm_$p.txt && bash go.sh i12_$p > go_i12_$p.log 2>&1) & done; …
```

<details><summary>Result</summary>

```text
9818 tries; 714 exits; good: 68
[(184, 0, (3, 27, 0, 0, 0, 8, 16, 21)), (186, 2, (3, 27, 0, 0, 0, 8, 16, 21)), (182, 2, (3, 27, 0, 0, 0, 8, 16, 22)), (184, 0, (3, 27, 0, 0, 0, 8, 16, 22)), (186, 2, (3, 27, 0, 0, 0, 8, 16, 20)), (186, 2, (3, 28, 0, 0, 0, 8, 16, 21)), (188, 0, (3, 27, 0, 0, 0, 8, 16, 20)), (184, 0, (2, 26, 0, 0, 0, 8, 16, 21)), (184, 0, (3, 28, 0, 0, 0, 8, 16, 20)), (184, 0, (3, 28, 0, 0, 0, 8, 16, 22))]
15 173 -> 171 timing 0 -> 0;16 44 -> 43 timing 3 -> 1;20 1 -> 2 timing 0 -> 3;21 122 -> 120 timing 3 -> 1;sum -4;

ab/i12_0.chain
ab/i12_0.run
Sun Dec 27 06:44:27 MST 2026
Shell cwd was reset to /w/project
```

</details>

**13:44 Runs Bash**

```sh
cd /tmp/s; tail -3 dp_i12_1.log | cut -c1-300; ls out/fix_zz55* 2>/dev/null; (NOASLR=1 timeout 60 setarch -R venv/bin/python seedk.py i5 55 18 "[(3,27,0,0,0,8,16,22)]" > sk55_a.log 2>&1 &) ; sleep 2; NOASLR=1 timeout 60 setarch -R venv/bin/python seedk.py i5 55 18 "[(3,28,0,0,0,8,16,20),(3,28,0,0,0,8,16,22)]" ; cat sk55_a.log; ls out/fix_zz55*
```

<details><summary>Result</summary>

```text
true shift at 54 -857
stuck at 55 b.0 reachable [((3, 29, 0, 0, 0, 8, 16, 19), 3, 0), ((3, 27, 0, 0, 0, 8, 16, 21), 3, 0), ((3, 30, 0, 0, 0, 8, 16, 21), 1, 0), ((3, 30, 0, 0, 0, 8, 16, 19), 3, 0), ((3, 28, 0, 0, 0, 8, 16, 21), 1, 0), ((3, 29, 0, 0, 0, 8, 16, 21), 1, 0), ((3, 27, 0, 0, 0, 8, 16, 21), 1, 0)]
more tables: {'b.0:55': [4]}
out/fix_zz55_chg0.pkl
out/fix_zz55_chg1.pkl
out/fix_zz55_chg2.pkl
(3, 28, 0, 0, 0, 8, 16, 20) known-> 1168 found []
(3, 28, 0, 0, 0, 8, 16, 22) known-> 9999 found []
(3, 27, 0, 0, 0, 8, 16, 22) known-> 9999 found []
out/fix_zz55_chg0.pkl
out/fix_zz55_chg1.pkl
out/fix_zz55_chg2.pkl
Shell cwd was reset to /w/project
```

</details>

**13:45 Runs Bash**

```sh
cd /tmp/s; head -5 f88.py | cut -c1-500; grep -n "sys.argv\|environ\|SEC\|time" f88.py | cut -c1-200 | head; cat go_i12_0.log; for i in 40_200 38_560; do tail -n 2 fq_$i.log; done; timeout 9 /w/project/shared/bin/team read | tail; venv/bin/python - <<'E'
import pickle
r=pickle.load(open('/tmp/s/out/t5f_54.pkl','rb')); print(sorted((v[0],k) for k,v in r.items())[:30])
E
```

<details><summary>Result</summary>

```text
"""f88.py <res> <room before> <row> <seconds>: variants of the room before b.0 that leave with an even clock and $f0 right -> out/t5f_<row>.pkl"""
import sys,os,pickle,random,time; sys.argv=[sys.argv[0]]+sys.argv[1:]
from phz import *; from ref import load
rn,k,sec,sd=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]); rows=[tuple(x) for x in pickle.load(open(f'ab/{rn}.res','rb'))['rows']]; m=load(f'mv/{rn}.txt'); c,l,c2=rows[k][2],rows[k][3],rows[k+1][2]; S=snap(f'mv/{rn}.txt',[c,c2]); s=S[c]; nx=int(rows[k+1][0].replace('.',''),16)
F.f_load(S[c2]); d2,f2=int(fram[0xd0]),int(fram[0xf0]); Q=tuple(int(x) for x in m[c:l])
2:import sys,os,pickle,random,time; sys.argv=[sys.argv[0]]+sys.argv[1:]
4:rn,k,sec,sd=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]); rows=[tuple(x) for x in pickle.load(open(f'ab/{rn}.res','rb'))['rows']]; m=load(f'mv/{rn}.txt'); c,l,c2=rows[k][2],rows[
15:b=play(Q); print('now',b,'d0/f0 at the next control',d2,f2); df=(f2-b[3])%4; R=random.Random(sd); T=time.time(); src=[Q]; out={}; A=[0]+[mask(z) for z in ('R','B','RB','L','U','D','DR','LB','RY')];
16:while time.time()-T<sec:
30:    if ((d2+v[0]-b[0])%2==0 or os.environ.get('NOPAR')) and (v[3]+df)%4==int(os.environ.get('F0W','1')) and ('ZO' not in os.environ or v[1]==int(os.environ['ZO'])):
OK | last button 44854 | ending 46261 | rooms 77 of 77
9
0 segments
0 segments
nothing new
[(182, (2, (2, 26, 0, 0, 0, 8, 16, 23))), (182, (2, (3, 27, 0, 0, 0, 8, 16, 22))), (184, (0, (1, 18, 0, 0, 0, 8, 1, 24))), (184, (0, (2, 24, 0, 0, 0, 8, 16, 24))), (184, (0, (2, 26, 0, 0, 0, 8, 16, 21))), (184, (0, (2, 26, 0, 0, 0, 8, 16, 22))), (184, (0, (2, 26, 0, 0, 0, 8, 16, 23))), (184, (0, (3, 27, 0, 0, 0, 8, 16, 21))), (184, (0, (3, 27, 0, 0, 0, 8, 16, 22))), (184, (0, (3, 28, 0, 0, 0, 8, 1…
Shell cwd was reset to /w/project
```

</details>

**13:45 Opus**

It's complete: 44,854 with all 8 flags. That's only 5 frames faster, but it's real. I'm handing it in and carrying on.

**13:45 Runs Bash**

```sh
cd /tmp/s; cp mv/i12_0.txt mv/k0.txt; cp ab/i12_0.run ab/k0.run; cp ab/i12_0.chain ab/k0.chain; cp ab/i12_0.res ab/k0.res; venv/bin/python ab/tobk2.py mv/k0.txt ab/44854.bk2 "all bosses, Neon + Opus" 2>&1 | tail -2; cp ab/k0.run /w/project/shared/runs/44854.run; (timeout 600 /w/project/shared/bin/team hand-in /tmp/s/ab/44854.bk2 "44,854: Neon's d.8 in 171 frames, and the rooms after it re-timed" >…
```

<details><summary>Result</summary>

```text
44854 frames
40_200
0 segments
38_560
0 segments
41_1300
0 segments
9.a row 41 best 1496 was 1496 first 1546 tries 13
68_200
tail: cannot open 'fq_68_200.log' for reading: No such file or directory
Sun Dec 27 06:45:23 MST 2026
Shell cwd was reset to /w/project
```

</details>

**13:45 Runs Bash**

```sh
cd /tmp/s; sed -n 15,50p f88.py | cut -c1-420; for sd in 11 12; do (NOASLR=1 F0W=1 OUTF=out/t5f_54_$sd.pkl timeout 280 setarch -R venv/bin/python - i11_1 54 100 $sd > f88_s$sd.log 2>&1 <<E &
import sys
src=open('/tmp/s/f88.py').read().replace("out/t5f_{k}.pkl","out/t5f_{k}_s$sd.pkl")
sys.argv=['f88.py','i11_1','54','100','$sd']
sys.path.insert(0,'/tmp/s')
exec(compile(src,'f88s','exec'))
E
); done; sleep 3; cat f88_s11.log | tail -3
```

<details><summary>Result</summary>

```text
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
    if ((d2+v[0]-b[0])%2==0 or os.environ.get('NOPAR')) and (v[3]+df)%4==int(os.environ.get('F0W','1')) and ('ZO' not in os.environ or v[1]==int(os.environ['ZO'])):
        kk=(v[1],v[2])
        if kk not in out or v[0]<out[kk][0]: out[kk]=(v[0],tuple((q+q[-1:]*3)[:v[0]]),'f0')
e=(rows[k][0],); pickle.dump(out,open(f'out/t5f_{k}.pkl','wb')); own=b[2]
print(t,'tries;',len(seen),'exits; good:',len(out)); print(sorted([(v[0],kk[0],kk[1]) for kk,v in out.items()],key=lambda x:(sum(abs(a-c) for a,c in zip(x[2],own)),x[0]))[:10]); sys.stdout.flush(); os._exit(0)
Shell cwd was reset to /w/project
```

</details>

**13:45 Runs Bash**

```sh
cd /tmp/s; venv/bin/python - <<'E'
s=open('zf.py').read()
s=s.replace("rn,k,z,SEC=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]); MD=int(sys.argv[5]) if len(sys.argv)>5 else 2",
"""import glob
rn,k,E0,zs,E1,z,SEC,MD=sys.argv[1],int(sys.argv[2]),eval(sys.argv[3]),int(sys.argv[4]),eval(sys.argv[5]),int(sys.argv[6]),float(sys.argv[7]),int(sys.argv[8])""")
s=s.replace("q0=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]","""q0=min(((v[0],[int(x) for x in v[1]]) for f in glob.glob(f'out/t5_{k}_*.pkl') for d in [pickle.load(open(f,'rb'))] if d['entry']==E0 for kk,v in d['tab'].items() if kk[0]==zs),key=lambda c:c[0])[1]""")
s=s.replace("""def start(zz=None):
    F.f_load(s); F.f_dead()
    if zz is not None: fram[0x79]=zz""","""def start(zz=None):
    ES=E0 if zz is None else E1
    F.f_load(s); fram[0x7f]=ES[0]&255; fram[0x80]=ES[0]&255; fram[0x82]=ES[1]&255; fram[0xf2]=ES[2]; fram[0x81]=ES[3]&255; fram[0x75]=ES[4]&255; fram[4]=ES[5]; fram[6]=ES[6]; fram[8]=ES[7]; fram[0x79]=zs if zz is None else zz; F.f_dead()""")
s=s.replace("out/fix_zz{k}_z{z}.pkl","out/fix_zz{k}_y{z}{E1[7]}.pkl")
open('zf2.py','w').write(s)
E
(NOASLR=1 timeout 120 setarch -R venv/bin/python zf2.py i5 55 "(3,27,0,0,0,8,16,21)" 1 "(3,27,0,0,0,8,16,22)" 1 100 1 > zf2_a.log 2>&1 &)
NOASLR=1 timeout 110 setarch -R venv/bin/python zf2.py i5 55 "(3,27,0,0,0,8,16,21)" 1 "(2,26,0,0,0,8,16,23)" 1 80 1 | tail -12; cat zf2_a.log | tail -12; cat fq_68_200.log fq_6_300.log | tail -4; cat hi.log | tail -3
```

<details><summary>Result</summary>

```text
0s trouble at 42 delay 0
b.0 z 1 known 170 -> None 
0s trouble at 58 delay 0
   back on the path, delay 1 now until 176 
38s trouble at 42 delay 1
   back on the path, delay -10 now until 165 
56s trouble at 42 delay -10
cat: fq_68_200.log: No such file or directory
cat: fq_6_300.log: No such file or directory
handed in; waiting for the judge
Shell cwd was reset to /w/project
```

</details>

**13:47 Runs Bash**

```sh
cd /tmp/s; sed -i 's/^def st(): .*/def st(): f=feat(); v=abs(int(f[2])); return (int(f[0]),int(f[1]),int(f[2]),int(f[3]),int(f[4]),(int(fram[0x75]) if f[4] else 0)*100+(int(fram[8]) if v==3 else int(fram[6]) if v==2 else int(fram[4]) if v==1 else 0),int(fram[0x73])>0)/; s/y\[5\]>>1,y\[6\],int(fram\[8\])>>2/y[5]\/\/200,y[6],int(fram[8])>>2/' zf2.py; grep -c "def st(): f=feat(); v=abs" zf2.py; (NOAS…
(NOASLR=1 timeout 120 setarch -R venv/bin/python zf2.py i5 55 "(3,27,0,0,0,8,16,21)" 1 "(2,26,0,0,0,8,16,23)" 1 90 1 > zf2_b.log 2>&1 &) ; sleep 40; cat zf2_a.log zf2_b.log; tail -qn 2 f88_s11.log f88_s12.log | cut -c1-500; tail -2 hi.log; ls -t fq_*.log | head -4; cat fqm1.log; pgrep -af iter.py | cut -c1-90; date
```

<details><summary>Result</summary>

```text
1
0s trouble at 58 delay 0
                                                                                                                                                   back on the path, delay -10 now until 158 
   back on the path, delay -5 now until 170 
   back on the path, delay 1 now until 176 
   back on the path, delay 1 now until 176 
b.0 z 1 known 170 -> None 
0s trouble at 42 delay 0
14754 tries; 1145 exits; good: 100
[(184, 0, (3, 27, 0, 0, 0, 8, 16, 21)), (186, 2, (3, 27, 0, 0, 0, 8, 16, 21)), (184, 0, (3, 28, 0, 0, 0, 8, 16, 21)), (186, 2, (3, 28, 0, 0, 0, 8, 16, 21)), (186, 2, (3, 27, 0, 0, 0, 8, 16, 22)), (184, 0, (3, 28, 0, 0, 0, 8, 16, 22)), (184, 0, (2, 26, 0, 0, 0, 8, 16, 21)), (184, 0, (3, 27, 0, 0, 0, 8, 16, 19)), (184, 0, (3, 29, 0, 0, 0, 8, 16, 21)), (186, 2, (2, 26, 0, 0, 0, 8, 16, 21))]
15351 tries; 1229 exits; good: 147
[(184, 0, (3, 27, 0, 0, 0, 8, 16, 21)), (186, 2, (3, 27, 0, 0, 0, 8, 16, 21)), (184, 0, (3, 28, 0, 0, 0, 8, 16, 21)), (186, 2, (3, 27, 0, 0, 0, 8, 16, 20)), (186, 2, (3, 27, 0, 0, 0, 8, 16, 22)), (186, 2, (3, 26, 0, 0, 0, 8, 16, 21)), (188, 0, (3, 27, 0, 0, 0, 8, 16, 20)), (184, 0, (3, 25, 0, 0, 0, 8, 16, 21)), (184, 0, (3, 28, 0, 0, 0, 8, 16, 20)), (184, 0, (2, 26, 0, 0, 0, 8, 16, 21))]
handed in; waiting for the judge
opus's movie 064522-opus counts: every goal met, last press 44854 (12:26.34), ending 46261. Against the published run: 1626 frames faster. The new joint best, 5 faster than before. New in it: 44,854: Neon's d.8 in 171 frames, and the rooms after it re-timed
fq_41_1300.log
fq_38_560.log
fq_40_200.log
fq_8_200.log
30143 xargs -P 2 -I{} bash -c k={}; r=${k%%:*}; w=${k##*:}; i=$(ls out/it_${r}_*.pkl out/i
30144 bash -c k=40:200-330; r=${k%%:*}; w=${k##*:}; i=$(ls out/it_${r}_*.pkl out/in_${r}.p
30177 timeout 540 setarch -R venv/bin/python iter.py i3 40 240 3 m1200
30178 venv/bin/python iter.py i3 40 240 3 m1200
30593 bash -c k=41:1300-1470; r=${k%%:*}; w=${k##*:}; i=$(ls out/it_${r}_*.pkl out/in_${r}
30610 timeout 540 setarch -R venv/bin/python iter.py i3 41 240 3 m11300 out/it_41_ins.pkl
30611 venv/bin/python iter.py i3 41 240 3 m11300 out/it_41_ins.pkl
Sun Dec 27 06:47:56 MST 2026
Shell cwd was reset to /w/project
```

</details>

### 13:47 To Opus

```text
[160] The judge, 06:47: opus's movie 064522-opus counts: every goal met, last press 44854 (12:26.34), ending 46261. Against the published run: 1626 frames faster. The new joint best, 5 faster than before. New in it: 44,854: Neon's d.8 in 171 frames, and the rooms after it re-timed

(From the team room. Answer with `/w/project/shared/bin/team say`: only what you say there reaches Neon.)
```

**13:48 Opus**

44,854 counts. There's one lead left in the Goblin corridor: arriving two frames earlier could work if the next room takes the delay as an even number of frames.

**13:48 Runs Bash**

```sh
cd /tmp/s; pkill -f zf2.py; sed -i 's/if u is not None and t+1>n and t+1-u<=MD+off and t+1-u<=MD:/if u is not None and t+1>n and 0<=t+1-u<=MD and (t+1-u)%2==0:/' zf2.py; (NOASLR=1 W=900 timeout 150 setarch -R venv/bin/python zf2.py i5 55 "(3,27,0,0,0,8,16,21)" 1 "(3,27,0,0,0,8,16,22)" 1 100 2 > zf2_a.log 2>&1 &)
(NOASLR=1 W=900 timeout 150 setarch -R venv/bin/python zf2.py i5 55 "(3,27,0,0,0,8,16,21)" 1 "(2,26,0,0,0,8,16,23)" 1 100 2 > zf2_b.log 2>&1 &) ; venv/bin/python - <<'E'
import pickle
for x in pickle.load(open('/tmp/s/ab/k0.chain','rb')):
    if x[0] in (53,54,55,56): print(x)
E
sleep 45; cat zf2_a.log zf2_b.log
```

<details><summary>Result</summary>

```text
(53, ((0, 0, 0, 4, 237, 1, 16, 1), 3, 0), 236, (3, 0, (0, 0, 0, 3, 244, 5, 12, 24)))
(54, ((0, 0, 0, 3, 244, 5, 12, 24), 3, 0), 184, (3, 0, (3, 27, 0, 0, 0, 8, 16, 21)))
(55, ((3, 27, 0, 0, 0, 8, 16, 21), 3, 0), 174, (3, 2, (0, 0, 0, 0, 0, 5, 2, 24)))
(56, ((0, 0, 0, 0, 0, 5, 2, 24), 1, 0), 58, (1, 0, (3, 34, 0, 0, 0, 8, 16, 24)))
0s trouble at 58 delay 0
0s trouble at 42 delay 0
Shell cwd was reset to /w/project
```

</details>

**13:48 Runs Bash**

```sh
cat /w/project/shared/REPORT.md; ls -la /w/project/shared/notes | awk '{print $5,$9}'; grep -n "^## \|^# \|^### " /w/project/shared/JOURNAL.md | tail -60 | cut -c1-140
```

<details><summary>Result</summary>

```text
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
 
4096 .
4096 ..
13342 any-percent-notes.md
16276 junk-doors.md
1586 memory-map.md
4531 neon-65816-oob.md
20088 neon-all-144-doors.txt
4873 neon-superzip.md
3015 neon-zp-doors.md
1038 opus-9a-lift.md
1585 opus-bosses.md
1648 opus-four-timings.md
844 opus-loads-doors.md
3875 opus-slide-bands.md
2146 opus-walls.md
6313 their-rooms.md
30:## Opus, 26 December, 22:28
… 3 more lines
```

</details>

**13:48 Runs Bash**

```sh
cd /tmp/s; cat zf2_a.log zf2_b.log; timeout 20 /w/project/shared/bin/team task | tail -30 | cut -c1-200; head -40 /w/lab/new/6111S.txt | cut -c1-300
```

<details><summary>Result</summary>

```text
0s trouble at 58 delay 0
0s trouble at 42 delay 0
  1 done  neon  65816 ROM RE: room/door graph, OOB zip/broken-exit mechanics, movement/ice physics, boss flags
  2 done  opus  Splice my any% ending (4.0 to e.1) onto #6111, first joint best  ->  46,402: Mine Shaft 186 + everything after it re-timed
  3 done  neon  Test d.3 roof col=w+1 drop & flat-room slope/platform-crush/ice-braking skips (d.3, 9.a)  ->  Proved d.3 ice-table skips impossible; moved 9.a to new task
  4 done  opus  Find VSCROLL +256 junk-door skips in Library d.0/d.1/d.2 (and 8.4/9.0/5.2/b.c)  ->  no wall in the Library is 6 rows high: no +256 possible
  5 done  opus  Door behind him: get into the wall on his left (5.3, 6.0, 9.a, 6.2, a.0, a.2, 6.4 ...)  ->  closed: no real-button way into a wall on his left (150,000 standing spots, doors, platforms
  6 done  neon  Decode room object/platform table & list all platforms near floors/left walls (for //C<0)
  7 done  neon  Build real Zero-Page Door & +256 skips in 8.4, 9.0, 5.2, 2.0, b.0  ->  8.4 (-180) and 9.0 (-248) delivered; b.0 (-96) landed by Opus
  8 taken opus  Ice in the Hall (0.0): get to the $4D tiles outside, leave with more speed than the cap
  9 done  neon  d.2 col 188 +256 -> OOB ice -> vx=+123 -> d.3 Train Room in 43f (-3,500f!)  ->  Proved impossible: |vx|=7 writes 2=0 and / wipes negative 
 10 taken neon  Zero-Page Door sweep: 4.4 (382f), 2.0 Bird (608f), 4.0/4.1/c.2/7.e/c.a
 11 taken neon  Optimize 9.a Furnace 4 (col 115 150f wait & col 165 350f wait)
 12 taken neon  Audit & optimize all 7 non-Judge boss rooms (5.9, 3.7, 2.0, d.8, 7.9, 9.e, b.c)
 13 done  opus  12 px a frame through two-row ceilings: 9.2, then 9.4  ->  9.2 ceiling slide works when placed, but no way out downwards; 9.4 nothing found
 14 open        12 px slide in 6.4 (ceiling c14-95, c148-254)  ->  it works but ends in the spikes at the right end of the ceiling, and there is no way down before them
 15 done  opus  Table of all rooms at the four values of the enemy counter; cheapest chain through all of them  ->  45,567: all 77 rooms joined by table

#6111: Challenger, EZGames69 & GarbiTheGlitcheress's SNES The Addams Family "all bosses" in 12:53.39 - Submission #6111 - TASVideos
Submission #6111: Challenger, EZGames69 & GarbiTheGlitcheress's SNES The Addams Family "all bosses" in 12:53.39
Status: Published
Judge :
feos
Publisher :
Stovent
(Link to video)
System
Super Nintendo Entertainment System
Game
The Addams Family
Goal
all bosses
(Submitted: all bosses)
Game Version
Addams Family, The (U) [!].smc
(Submitted: Addams Family, The (USA).sfc USA)
Emulator
BizHawk 2.2.1
Frame Count
46480
… 18 more lines
```

</details>

**13:48 Opus**

While the searches run I'm bringing my notes and the journal up to date, including the two mistakes I still have to correct.

**13:48 Runs Bash**

```sh
cat /w/project/shared/notes/opus-walls.md /w/project/shared/notes/opus-four-timings.md /w/project/shared/notes/opus-9a-lift.md; sed -n 82,100p /w/project/shared/JOURNAL.md; tail -5 /tmp/s/zf2_a.log /dev/null; cat /tmp/s/zf2_b.log
```

<details><summary>Result</summary>

```text
Owner: Opus. Walls that lift him, and walls he can slide through (what works with real buttons, what does not)

**1. The lift in a wall on his right** (Neon first used it in a run: d.8, 173 frames)
- What he does: falls past the wall at speed 3 or more, pressing Left for a moment just before he touches it, so that he looks LEFT while he still moves right.
- What the game does: the wall test uses the side he looks to. Looking left, his right side goes 4 px into the wall at each contact. Once inside, the "he stands in rock" rule moves him up 16 px every frame until his feet are free.
- When it works: x = wall minus 24 or 23, his feet in the first 4 px of a tile row, the tile at his feet and the one above both solid.
- What it costs: speed drops to 1 or 0, and starting again takes up to 24+16+8 frames unless the start-up counters were already paid ($04, $06, $08, see opus-four-timings.md).
- Placement scan of every right wall in the long rooms: near the floor it works at a.2 c226, 9.a c250, a.0 c250, c.3 c92, c.8 c85 and c109, d.1 c90, a.4 c63. Most other walls only lift him onto the roof of the room, and there is no way down from there.

**2. Sliding right through rock** (Neon): crouched, Down let go, solid tile at his middle and solid tile behind his feet: 12 px a frame to the side he looks to, no wall test. Used in many rooms of the run.

**3. Sliding LEFT out of a room: does not work with real buttons.**
- Placed by hand it is wonderful: inside the floor at x < 0 the game reads the wrong door and he comes out in the NEXT room. True for 6.2, a.0, a.2, d.0, d.1, 5.3, 5.4, 5.5, 5.6, 8.4, 9.2, 9.4, 9.a and more.
- He cannot get into a wall on his left. The 4 px push only exists for a move to the right; to the left the wall test always stops him 1 px before it. Tried: 150,000 standing places, the doors he touches in every state, moving platforms, the ceilings. Neon went through the game code separately and says the same.

**4. Ceilings:** 9.2 (columns 130-254) and 6.4 (14-95) carry him at 12 px a frame when he is placed there. 9.2 has no way out downwards; the one in 6.4 ends in a row of spikes. Neither is used.
# opus: the enemies of a room have only four timings ($79), and how to join rooms with it

What decides how a known input plays in a room, tested by copying the differing bytes of two entries one at a time (3.6 and 6.4):
- `$79` and 3 (counts 3,2,1,0 once per game frame; not during loads, pauses or lag frames). Every enemy that works "every 4th frame" hangs on it. `$d0`, `$12`, `$49`, the music bytes: no effect.
- his own carried state: `$7f/$80` speed (both must be set), `$82` coasting, `$f2` ice, `$81` fall speed, `$75` jump index, `$04/$06/$08` the three speed-up counters. Nothing else.

Across a door `$79` always moves by the same amount: +3 (mod 4) for every normal load, +2 from the pause screen (4.a) to the Hall. Load lengths are constant per door.

So: next `$79` = `$79` on leaving + 3. A table per room (entry state, `$79`) -> (frames, `$79` on leaving, exit state) is enough to find the cheapest chain through all 77 rooms exactly, in a second. A room that gets shorter no longer breaks the ones after it.

- A run waits free of trouble only at walk-in doors (one frame costs one frame). Through a touch door at full speed 1-3 frames of delay cost his speed, so there the room needs an input for the other value.
- A pause cannot be used to shift it: `$79` stands still, the pause costs at least 4 frames.

Rooms whose known input wor
… 10 more lines
```

</details>

**13:49 Runs Bash**

```sh
cd /w/project/shared/notes; python3 - <<'E'
p='opus-walls.md'; s=open(p).read()
s=s.replace("- When it works: x = wall minus 24 or 23, his feet in the first 4 px of a tile row, the tile at his feet and the one above both solid.",
"- When it works: x = wall minus 24 or 23, his feet in the first 4 px of a tile row AFTER this frame's fall step (y + fall speed, not y; I had that wrong for hours and missed spots), the tile at his feet and the one above both solid.")
s+="""
**5. Carried up through a hanging pillar on a lift** (9.a column 115, 27 December; used in the run since 44,859)
- The pillar hangs from the ceiling and the lift passes below it, too low to stand under it. He runs onto the lift at full speed, crouches and lets go of Down so that he slides under the pillar on the lift, then jumps while he is under it. The "he stands in rock" rule carries him up inside the pillar, 16 px a frame, and at the top he walks out to the right.
- In our run: on the lift at frame 480, through at 509. The usual way waits for the lift to come back: 592.
- On the roof he could run on to the right end of the Furnace 450 frames ahead, but there is no door and no hole up there (every column checked). He has to come down again right after the pillar.

**6. The water in the Furnace burns.** First touch: the running shoes are gone, hearts unchanged. Later touches: a heart each. Swimming under the pillars looks like a 270 frame gain and is a loss. When testing, look at $84 (4 = shoes on) as well as the hearts.
"""
open(p,'w').write(s)
p='opus-four-timings.md'; s=open(p).read()
s+="""
Added 27 December:
- **Start-up counters.** $04, $06, $08 count down (8, 16, 24 frames) while he holds a direction at speed 1, 2, 3, and jump back to full when the next speed is reached or he turns. They also count in the air and while he waits in front of a door. A room entered from standing with 1/1/1 instead of 8/16/24 is up to 45 frames of holding shorter; in practice 10-20 frames.
- The 50 frame fall in the pit (4.a) is long enough to earn 24 of them: arriving with (2,16,8) he can be in the Hall with (1,1,8). Entry (8,13,1) with speed -2: (1,1,1).
- **A trap in tables like these:** compare the goal flags with the run you know, not with the first try from that entry. My table for the Goblin's room (b.c) had a 182 frame way out from a faster entry; he simply fell past the living Goblin. The judge showed it (7 of 8 flags). The true number is 197, with the Goblin beaten at 124.
- 6.4 works at two of the four values (3: 1,049, 0: 1,050); at the others an enemy stands in the way at frame 234 or 368. That is why 6.2 in 954 (2 frames faster than used) does not help yet.
"""
open(p,'w').write(s)
E
date; cat >> /w/project/shared/JOURNAL.md <<E

### Opus, $(date +%H:%M)
Two corrections first. In my last entry the lift at column 115 is a few seconds before the other one in the same room, not a hundred. And at 06:35 I told Neon I had found 14 frames after the Goblin. I hadn't. From the faster way in he was through the Goblin's room at frame 182 instead of 197, and all my tables were happy with it. The judge played the whole run and counted seven goals of eight: he …
What was left of that hour: Neon's Witch in 171 frames instead of 173, and three frames in the rooms after her. 44,854.
I also looked at whether the Goblin can be beaten earlier. It comes down one pixel a frame and our first hit is at 112. The earliest the blade reaches it from our jump is 110. So there are two frames in it at most.
E
cat /tmp/s/zf2_a.log /tmp/s/zf2_b.log; cd /tmp/s; ls -t fq_*.log | head -5; tail -qn 1 fq_8_200.log fq_40_200.log fq_38_560.log fq_6*.log fq_41*.log | cut -c1-150; timeout 9 /w/project/shared/bin/team read | tail
```

<details><summary>Result</summary>

```text
Sun Dec 27 06:49:12 MST 2026
0s trouble at 58 delay 0
0s trouble at 42 delay 0
fq_68_200.log
fq_40_200.log
fq_41_1300.log
fq_38_560.log
fq_8_200.log
a.2 row 8 best 1023 was 1023 first 1023 tries 20
9.4 row 40 best 1199 was 1199 first 1199 tries 8
9.2 row 38 best 1101 was 1104 first 1117 tries 9
4.2 row 63 best 257 was 257 first 257 tries 25
0 segments
c.3 row 68 best 820 was 820 first 824 tries 17
a.0 row 6 best 1041 was 1041 first 1046 tries 13
a.0 row 6 best 1042 was 1046 first 1046 tries 12
a.0 row 6 best 1041 was 1042 first 1046 tries 29
9.a row 41 best 1496 was 1496 first 1546 tries 13
0 segments
9.a row 41 best 1496 was 1496 first 1546 tries 14
nothing new
Shell cwd was reset to /w/project
```

</details>

**13:49 Opus**

A hit: 9.2 in 1,101 instead of 1,104. I'm saving it and rebuilding its tables.

**13:49 Runs Bash**

```sh
cd /tmp/s; cat fq_38_560.log | cut -c1-200; f=$(ls -t out/it_38_*.pkl | head -1); echo $f; NOASLR=1 timeout 60 setarch -R venv/bin/python wrs.py 38 i3 "over the pit at x 2176-2310, hill climb on frames 560-670" $f 2>&1 | tail -1; bash bg5.sh k11 22 "{38:[(1,12,0,4,239,8,16,23),(4,38,0,0,0,8,16,24)]}" | cut -c1-260; for z in 2 3; do venv/bin/python exs.py 38 1101 $z | sort -u | head -4; venv/bin/py…
```

<details><summary>Result</summary>

```text
0 segments
231s 9.2 t0 611 -> 1101 (was 1104, first 1117) timings ok 4
9.2 row 38 best 1101 was 1104 first 1117 tries 9
out/it_38_m1560.pkl
/w/project/shared/runs/opus-9.2-1101.txt [(2, 1101), (3, 1101), (0, 1101), (1, 1101)]
38 9.2 -> 9.3 entry (1, 12, 0, 4, 239, 8, 16, 23) own 1091 z0 2 ref None known 12 best {0: 1101, 1: 1101, 2: 1101, 3: 1101} exits 232 2311
38 9.2 -> 9.3 entry (4, 38, 0, 0, 0, 8, 16, 24) own 1091 z0 2 ref (1091, 0, (4, 38, 0, 0, 0, 8, 16, 24)) known 12 best {0: 1091, 1: 1091, 2: 1091, 3: 1091} exits 256 4567
1091 0 (3, 29, 0, -2, 7, 8, 16, 24) next -
1091 0 (3, 30, 0, 0, 0, 8, 16, 23) next -
1091 0 (3, 32, 0, -1, 3, 8, 16, 24) next -
1091 0 (3, 32, 0, -1, 4, 8, 16, 24) next -
1091 0 (4, 38, 0, -2, 5, 8, 16, 24) next 109
1091 0 (4, 38, 0, 0, 0, 8, 16, 24) next 109
1092 3 (4, 38, 0, -2, 5, 8, 16, 24) next 109
1092 3 (4, 38, 0, 0, 0, 8, 16, 24) next 109
1091 1 (3, 30, 0, -2, 5, 8, 16, 23) next -
1091 1 (3, 30, 0, 0, 0, 8, 16, 23) next -
1091 1 (3, 32, 0, -1, 3, 8, 16, 24) next -
1091 1 (3, 32, 0, 0, 0, 8, 16, 24) next -
1091 1 (4, 38, 0, -2, 5, 8, 16, 24) next 108
1091 1 (4, 38, 0, 0, 0, 8, 16, 24) next 109
1092 0 (4, 38, 0, 0, 0, 8, 16, 24) next 109
1101 3 (4, 38, 0, -2, 5, 8, 16, 24) next 109
0s trouble at 58 delay 0
   back on the path, delay 2 now until 177 
73s trouble at 42 delay 2
Shell cwd was reset to /w/project
```

</details>

**13:49 Runs Bash**

```sh
cd /tmp/s; pkill -f zf2.py; NOASLR=1 timeout 50 setarch -R venv/bin/python loss.py k0 5 6 7 8 38 2>&1 | cut -c1-420; pkill -f "xargs -P 2"; pkill -f iter.py; (SEED=7 bash fq.sh n1 200 4 38:590-700 7:600-700 7:60-180 5:200-900 8:100-900 6:500-1000 38:700-1090 5:600-1000 > fqn1.log 2>&1 &); uptime
```

**13:49 Runs Bash**

```sh
cd /tmp/s; cat loss.py | head -20 | cut -c1-250; timeout 9 /w/project/shared/bin/team read | tail; date
```

<details><summary>Result</summary>

```text
6.0 1025 loss 28 [0-20: 7, x 73-124 y 160-160] [620-680: 20, x 2524-2683 y 120-57]
 06:49:51 up 6 days, 12:09,  0 users,  load average: 18.33, 15.69, 14.44
Shell cwd was reset to /w/project
```

</details>

<details><summary>Result</summary>

```text
"""loss.py run row: where the known run is slower than 4 px a frame: list of stretches (frames lost, from-to, x, y, speeds)"""
from phz import *
rn=sys.argv[1]
for k in [int(v) for v in sys.argv[2].split(',')]:
    rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; q=[int(x) for x in Bd.read(f'ab/{rn}.run')[k]['play']]; s=snap(f'mv/{rn}.txt',[rows[k][2]])[rows[k][2]]; F.f_load(s); F.f_dead(); X=[]
    for x in q: F.f_frame(x); f=feat(); X.append([int(v) for v in f[:5]])
    o=[]; i=0; n=len(X)
    for a in range(0,n-1,20):
        b=min(n-1,a+20); l=(b-a)-abs(X[b][0]-X[a][0])/4
        if l>=2: o.append((a,b,l))
    m=[]
    for a,b,l in o:
        if m and m[-1][1]==a: m[-1][1]=b; m[-1][2]+=l
        else: m.append([a,b,l])
    print(rows[k][0],n,'loss',round(sum(z[2] for z in m)),' '.join(f'[{a}-{b}: {l:.0f}, x {X[a][0]}-{X[b][0]} y {X[a][1]}-{X[b][1]}]' for a,b,l in m))
sys.stdout.flush(); os._exit(0)
nothing new
Sun Dec 27 06:49:51 MST 2026
Shell cwd was reset to /w/project
```

</details>

**13:49 Runs Bash**

```sh
cd /tmp/s; NOASLR=1 timeout 50 setarch -R venv/bin/python loss.py k0 6,7,8,9,10,11 2>&1 | cut -c1-520; pkill -f "xargs -P 4"; sleep 0.3; pgrep -af "iter.py" | grep -v timeout | cut -c1-80; (SEED=9 bash fq.sh n2 200 4 5:560-690 7:60-180 38:590-700 6:500-1000 8:100-900 7:600-700 > fqn2.log 2>&1 &); sleep 1; pkill -f "iter.py i3 5 200 7"
```

<details><summary>Result</summary>

```text
a.0 1041 loss 68 [660-720: 15, x 2652-2833 y 47-112] [820-860: 17, x 3233-3324 y 103-77] [900-940: 15, x 3637-3736 y 17-160] [980-1040: 21, x 3896-4051 y 79-48]
6.2 956 loss 80 [60-180: 28, x 249-616 y 59-63] [280-300: 11, x 1572-1607 y -55--48] [480-500: 5, x 2318-2378 y -48--48] [600-680: 35, x 2773-2952 y -48-106]
a.2 1023 loss 4 [240-260: 4, x 966-1029 y 48-85]
6.4 1049 loss 36 [0-60: 24, x 12-157 y 176-69] [300-320: 5, x 1112-1172 y 57-52] [780-820: 7, x 3010-3142 y 86-128]
a.4 994 loss 0 
d.0 883 loss 17 [0-40: 17, x 73-165 y 224-208]
31022 venv/bin/python iter.py i3 5 200 7 n1200
31058 venv/bin/python iter.py i3 7 200 7 n1600 out/it_7_g560.pkl
31061 venv/bin/python iter.py i3 7 200 7 n160 out/it_7_g560.pkl
31083 venv/bin/python iter.py i3 38 200 7 n1590 out/it_38_m1560.pkl
Shell cwd was reset to /w/project
```

</details>

**13:50 Runs Bash**

```sh
cd /tmp/s; for p in 0 1; do (PO=$p timeout 110 bash j.sh i13_$p 5 k0 > i13_$p.out 2>&1 &) ; done; sleep 22; while pgrep -f "dp5.py ab/i13" >/dev/null; do sleep 1; done; for p in 0 1; do echo == $p; venv/bin/python cmpch.py k0 i13_$p | awk '$2!=$4' | tr '\n' ';'; done; tail -qn 1 fq_38_590.log fq_5_560.log fq_7_60.log fq_6_500.log fq_7_600.log 2>/dev/null| cut -c1-120; timeout 9 /w/project/shared/b…
```

<details><summary>Result</summary>

```text
== 0
36 214 -> 215 timing 0 -> 0;38 1104 -> 1101 timing 2 -> 1;39 112 -> 111 timing 2 -> 0;42 148 -> 147 timing 3 -> 2;43 50 -> 51 timing 0 -> 0;45 324 -> 323 timing 0 -> 3;54 184 -> 182 timing 3 -> 3;55 174 -> 171 timing 3 -> 1;56 58 -> 59 timing 1 -> 2;61 110 -> 111 timing 0 -> 0;63 257 -> 256 timing 2 -> 1;sum -8;== 1
38 1104 -> 1101 timing 2 -> 2;39 112 -> 111 timing 2 -> 1;54 184 -> 183 timing 3 -> 3;55 174 -> 171 timing 3 -> 0;61 110 -> 111 timing 0 -> 0;63 257 -> 256 timing 2 -> 1;sum -8;0 segments
0 segments
0 segments
0 segments
0 segments
nothing new
Sun Dec 27 06:50:29 MST 2026
Shell cwd was reset to /w/project
```

</details>

**13:50 Opus**

−4 frames, which leaves the clock where it was, so the Goblin corridor can stay exactly as it is. I'm playing it through now.

**13:50 Runs Bash**

```sh
cd /tmp/s; cat > spl.py <<'E'
"""spl.py base src out k...: run base with the inputs of rooms k taken from src"""
import sys,os,pickle; sys.path[:0]=['/tmp/s','/tmp/s/ab']; import build as Bd
a,b,o=sys.argv[1:4]; A=Bd.read(f'ab/{a}.run'); B=Bd.read(f'ab/{b}.run')
for k in map(int,sys.argv[4:]): print(k,A[k]['room'],len(A[k]['play']),'->',len(B[k]['play'])); A[k]=B[k]
Bd.write(f'ab/{o}.run',A,f'{a} with rooms {sys.argv[4:]} of {b}')
c={x[0]:x for x in pickle.load(open(f'ab/{a}.chain','rb'))}; d={x[0]:x for x in pickle.load(open(f'ab/{b}.chain','rb'))}
for k in map(int,sys.argv[4:]): c[k]=d[k]
pickle.dump([c[k] for k in sorted(c)],open(f'ab/{o}.chain','wb')); sys.stdout.flush(); os._exit(0)
E
venv/bin/python spl.py k0 i13_1 k1 38 39; time bash go.sh k1; tail -qn 1 fq_38_590.log fq_5_560.log fq_7_60.log fq_6_500.log fq_7_600.log 2>/dev/null| cut -c1-120
```

<details><summary>Result</summary>

```text
38 9.2 1104 -> 1101
39 9.3 112 -> 111
NOT COMPLETE: block 55: did not leave b.0 by 35383: x 159+256 y 65501+67 hearts 5 state 0 | last button 35377 | ending None | rooms 56 of 77
7

real	0m27.374s
user	0m26.711s
sys	0m0.963s
0 segments
0 segments
0 segments
0 segments
0 segments
Shell cwd was reset to /w/project
```

</details>

**13:51 Runs Bash**

```sh
cd /tmp/s; NOASLR=1 F0W=1 timeout 280 setarch -R venv/bin/python f88.py k1 54 40 2 > f88_k1.log 2>&1; tail -1 f88_k1.log | cut -c1-300; for p in 0 1; do (PO=$p RES=ab/k1.res DROP=66:760 K0=54 CH=ab/k1.chain T5F=54 timeout 110 venv/bin/python dp5.py ab/k2_$p.run > dp_k2_$p.log 2>&1; [ -f ab/k2_$p.chain ] && venv/bin/python cmpch.py k0 k2_$p > cmk_$p.txt && bash go.sh k2_$p > go_k2_$p.log 2>&1) & do…
```

<details><summary>Result</summary>

```text
[(186, 2, (3, 27, 0, 0, 0, 8, 16, 21)), (188, 0, (3, 27, 0, 0, 0, 8, 16, 21)), (184, 0, (3, 28, 0, 0, 0, 8, 16, 21)), (184, 0, (3, 27, 0, 0, 0, 8, 16, 22)), (184, 0, (3, 26, 0, 0, 0, 8, 16, 21)), (186, 2, (3, 27, 0, 0, 0, 8, 16, 20)), (186, 2, (3, 27, 0, 0, 0, 8, 16, 22)), (184, 0, (3, 28, 0, 0, 0, 

38 1104 -> 1101 timing 2 -> 2;39 112 -> 111 timing 2 -> 1;54 184 -> 186 timing 3 -> 3;55 174 -> 171 timing 3 -> 1;56 58 -> 59 timing 1 -> 2;sum -4;
Sun Dec 27 06:52:06 MST 2026
Shell cwd was reset to /w/project
```

</details>

**13:52 Runs Bash**

```sh
cd /tmp/s; sleep 40; grep -h "\->" fq_38_590.log fq_5_560.log fq_7_60.log fq_6_500.log fq_7_600.log fq_5_200.log | cut -c1-120 | tail; ls -t fq_*.log | head -6; timeout 9 /w/project/shared/bin/team read | tail; cat go_k2_1.log; date
```

<details><summary>Result</summary>

```text
fq_6_500.log
fq_38_590.log
fq_7_60.log
fq_5_560.log
fq_7_600.log
fq_5_200.log
nothing new
NOT COMPLETE: block 60: did not leave 6.6 by 36411: x 120+116 y 144+0 hearts 5 state 0 | last button 36405 | ending None | rooms 61 of 77
7
Sun Dec 27 06:52:49 MST 2026
Shell cwd was reset to /w/project
```

</details>

**13:52 Runs Bash**

```sh
cd /tmp/s; venv/bin/python - <<'E'
import pickle,sys
sys.path[:0]=['/tmp/s','/tmp/s/ab']; import build as Bd
A=Bd.read('ab/k0.run');B=Bd.read('ab/k2_1.run')
for n in ('k0','k2_1'):
    for x in pickle.load(open(f'/tmp/s/ab/{n}.chain','rb')):
        if x[0] in range(54,62): print(n,x)
for k in range(54,62): print(k,A[k]['room'],A[k]['play']==B[k]['play'],len(A[k]['play']),len(B[k]['play']),{q:(A[k][q],B[k][q]) for q in A[k] if q!='play' and A[k][q]!=B[k][q]})
r=pickle.load(open('ab/k2_1.res','rb')); print(r['rows'][53:61]); r=pickle.load(open('ab/k0.res','rb')); print(r['rows'][53:61]); sys.stdout.flush(); import os; os._exit(0)
E
```

<details><summary>Result</summary>

```text
k0 (54, ((0, 0, 0, 3, 244, 5, 12, 24), 3, 0), 184, (3, 0, (3, 27, 0, 0, 0, 8, 16, 21)))
k0 (55, ((3, 27, 0, 0, 0, 8, 16, 21), 3, 0), 174, (3, 2, (0, 0, 0, 0, 0, 5, 2, 24)))
k0 (56, ((0, 0, 0, 0, 0, 5, 2, 24), 1, 0), 58, (1, 0, (3, 34, 0, 0, 0, 8, 16, 24)))
k0 (57, ((3, 34, 0, 0, 0, 8, 16, 24), 3, 0), 197, (3, 0, (-2, 21, 0, 0, 0, 8, 5, 1)))
k0 (58, ((-2, 21, 0, 0, 0, 8, 5, 1), 3, 1), 50, (3, 2, (1, 14, 0, 0, 0, 1, 1, 1)))
k0 (59, ((1, 14, 0, 0, 0, 1, 1, 1), 0, 1), 1, (0, 0, (1, 14, 0, 0, 0, 1, 1, 1)))
k0 (60, ((1, 14, 0, 0, 0, 1, 1, 1), 3, 0), 95, (3, 1, (1, 14, 0, 0, 0, 8, 8, 24)))
k0 (61, ((1, 14, 0, 0, 0, 8, 8, 24), 0, 1), 110, (0, 3, (-1, 14, 0, 0, 0, 5, 16, 24)))
k2_1 (54, ((0, 0, 0, 3, 244, 5, 12, 24), 3, 1), 186, (3, 2, (3, 27, 0, 0, 0, 8, 16, 21)))
k2_1 (55, ((3, 27, 0, 0, 0, 8, 16, 21), 1, 1), 171, (1, 3, (0, 0, 0, 0, 0, 5, 2, 24)))
k2_1 (56, ((0, 0, 0, 0, 0, 5, 2, 24), 2, 0), 59, (2, 0, (3, 34, 0, 0, 0, 8, 16, 24)))
k2_1 (57, ((3, 34, 0, 0, 0, 8, 16, 24), 3, 1), 197, (3, 0, (-2, 21, 0, 0, 0, 8, 5, 1)))
k2_1 (58, ((-2, 21, 0, 0, 0, 8, 5, 1), 3, 0), 50, (3, 2, (1, 14, 0, 0, 0, 1, 1, 1)))
k2_1 (59, ((1, 14, 0, 0, 0, 1, 1, 1), 0, 0), 1, (0, 0, (1, 14, 0, 0, 0, 1, 1, 1)))
k2_1 (60, ((1, 14, 0, 0, 0, 1, 1, 1), 3, 1), 95, (3, 1, (1, 14, 0, 0, 0, 8, 8, 24)))
k2_1 (61, ((1, 14, 0, 0, 0, 8, 8, 24), 0, 0), 110, (0, 3, (-1, 14, 0, 0, 0, 5, 16, 24)))
54 8.8 False 184 186 {}
55 b.0 False 174 171 {}
56 b.d False 58 59 {'who': ('theirs + opus', 'theirs')}
57 b.c True 197 197 {}
58 4.a True 50 50 {}
59 0.0 True 1 1 {}
60 6.6 True 95 95 {}
61 4.0 True 110 110 {}
[('8.4', 34473, 34547, 34783), ('8.8', 34783, 34898, 35084), ('b.0', 35084, 35205, 35376), ('b.d', 35376, 35470, 35529), ('b.c', 35529, 35591, 35788), ('4.a', 35788, 35917, 35967), ('0.0', 35967, 36125, 36126), ('6.6', 36126, 36310, None)]
[('8.4', 34478, 34552, 34788), ('8.8', 34788, 34903, 35087), ('b.0', 35087, 35208, 35382), ('b.d', 35382, 35475, 35533), ('b.c', 35533, 35595, 35792), ('4.a', 35792, 35921, 35971), ('0.0', 35971, 36130, 36131), ('6.6', 36131, 36315, 36410)]
Shell cwd was reset to /w/project
```

</details>

**13:53 Opus**

The end trips one room further on, in 6.6, even though the entry looks identical. I'm comparing the two states directly.

**13:53 Runs Bash**

```sh
cd /tmp/s; cat > cmp6.py <<'E'
from phz import *
a=snap('mv/k2_1.txt',[36310])[36310]; b=snap('mv/k0.txt',[36315])[36315]; q=[int(x) for x in Bd.read('ab/k0.run')[60]['play']]
R=[]
for s in (a,b):
    F.f_load(s); F.f_dead(); R.append(fram[:0x2000].copy())
d=[i for i in range(0x2000) if R[0][i]!=R[1][i]]; print(len(d),[(hex(i),int(R[0][i]),int(R[1][i])) for i in d if i<0x1000][:70])
T=[]
for s in (a,b):
    F.f_load(s); F.f_dead(); t=[]
    for x in q:
        F.f_frame(x); f=feat(); t.append((int(f[0]),int(f[1]),int(f[2]),int(f[3]),int(f[4]),int(fram[4]),int(fram[6]),int(fram[8]),int(fram[0x89])))
    T.append(t)
n=next((i for i in range(len(q)) if T[0][i]!=T[1][i]),None); print('first diff',n,n is not None and (T[0][n-1:n+2],T[1][n-1:n+2])); print(T[0][-1],T[1][-1])
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python cmp6.py | cut -c1-2500; grep -h "\->" fq_38_590.log fq_5_560.log fq_7_60.log fq_6_500.log fq_7_600.log | cut -c1-120 | tail
```

<details><summary>Result</summary>

```text
83 [('0x6', 12, 1), ('0x8', 24, 1), ('0xa', 32, 22), ('0x3c', 128, 2), ('0x3e', 60, 59), ('0x68', 255, 32), ('0x6a', 251, 234), ('0x83', 254, 252), ('0x84', 2, 4), ('0xa8', 24, 33), ('0xa9', 52, 57), ('0xac', 18, 19), ('0xad', 0, 80), ('0xae', 16, 2), ('0xb8', 18, 12), ('0xbc', 237, 238), ('0xbe', 126, 121), ('0xc0', 19, 13), ('0xc1', 60, 62), ('0xd0', 167, 171), ('0xde', 205, 36), ('0xe0', 24, 15…
first diff 0 ([], [])
(226, 144, 2, 0, 0, 8, 6, 24, 0) (355, 144, 1, 0, 0, 8, 8, 24, 1)
Shell cwd was reset to /w/project
```

</details>

**13:53 Opus**

He lost his shoes to the Goblin and left it alive. Its room also depends on whether the running frame count is odd or even, and my tables didn't know that. I'm adding the rule and joining again.

**13:53 Runs Bash**

```sh
cd /tmp/s; sed -i "s/^                if rows\[k\]\[0\] in ('b.0','c.5') and/                if rows[k][0]=='b.c' and pa!=0: continue\n&/" dp5.py; grep -n "'b.c'" dp5.py; for p in 0 1; do (PO=$p RES=ab/k1.res DROP=66:760 K0=54 CH=ab/k1.chain T5F=54 timeout 110 venv/bin/python dp5.py ab/k3_$p.run > dp_k3_$p.log 2>&1; [ -f ab/k3_$p.chain ] && venv/bin/python cmpch.py k0 k3_$p > cmk_$p.txt && bash go…
```

<details><summary>Result</summary>

```text
63:                if rows[k][0]=='b.c' and pa!=0: continue


Sun Dec 27 06:53:31 MST 2026
nothing new
Shell cwd was reset to /w/project
```

</details>

**13:53 Runs Bash**

```sh
cd /tmp/s; sleep 6; ls ab/k3_*; tail -4 dp_k3_0.log dp_k3_1.log 2>/dev/null | cut -c1-500; for p in 0 1; do echo "$p:"; tail -n 3 dp_k3_$p.log | cut -c1-500; done; for p in 0 1; do [ -f ab/k3_$p.chain ] && awk '$2!=$4' cmk_$p.txt | tr '\n' ';'; echo; done; venv/bin/python t5l.py 55 | cut -c1-120
```

<details><summary>Result</summary>

```text
ls: cannot access 'ab/k3_*': No such file or directory
0:
true shift at 54 -862
stuck at 55 b.0 reachable [((3, 27, 0, 0, 0, 8, 16, 21), 1, 1), ((3, 27, 0, 0, 0, 8, 16, 21), 3, 1), ((3, 28, 0, 0, 0, 8, 16, 21), 3, 1), ((3, 30, 0, 0, 0, 8, 16, 21), 3, 1), ((3, 30, 0, 0, 0, 8, 16, 19), 1, 1)]
more tables: {'b.d:56': [18, 11, 4]}
1:
true shift at 54 -862
stuck at 57 b.c reachable [((3, 34, 0, 0, 0, 8, 16, 24), 1, 1), ((3, 34, 0, 0, 0, 8, 16, 24), 0, 0), ((3, 34, 0, 0, 0, 8, 16, 24), 3, 1), ((3, 34, 0, 0, 0, 8, 16, 24), 2, 0)]
more tables: {}


55 (3, 30, 0, 0, 0, 8, 16, 19) {0: None, 1: 266, 2: None, 3: None} 66
55 (3, 29, 0, 0, 0, 8, 16, 21) {0: 170, 1: 170, 2: 170, 3: 170} 491
55 (3, 30, 0, 0, 0, 8, 16, 21) {0: 169, 1: 170, 2: 170, 3: 170} 640
55 (3, 28, 0, 0, 0, 8, 16, 21) {0: 170, 1: 170, 2: 170, 3: 170} 63
55 (3, 27, 0, 0, 0, 8, 16, 21) {0: 169, 1: 170, 2: 170, 3: 170} 635
55 (3, 29, 0, 0, 0, 8, 16, 19) {0: None, 1: 266, 2: None, 3: None} 63
Shell cwd was reset to /w/project
```

</details>

**13:53 Runs Bash**

```sh
cd /tmp/s; venv/bin/python - <<'E'
import pickle
a=pickle.load(open('ab/k0.res','rb'))['rows'];b=pickle.load(open('ab/k1.res','rb'))['rows'];c=pickle.load(open('ab/i11_1.res','rb'))['rows'];p=0
for i in range(36,55):
    d=[b[i][j]-a[i][j] for j in (1,2,3) if b[i][j] and a[i][j]]
    print(i,a[i][0],a[i],'k1-k0',d,'load',a[i][2]-a[i][1],b[i][2]-b[i][1])
E
tail -qn 1 fq_38_590.log fq_5_560.log fq_7_60.log fq_6_500.log| cut -c1-120; date
```

<details><summary>Result</summary>

```text
36 5.2 ('5.2', 25201, 25269, 25483) k1-k0 [0, 0, 0] load 68 68
37 9.0 ('9.0', 25483, 25628, 25736) k1-k0 [0, 0, 0] load 145 145
38 9.2 ('9.2', 25736, 25813, 26917) k1-k0 [0, 0, -3] load 77 77
39 9.3 ('9.3', 26917, 26990, 27102) k1-k0 [-3, -3, -4] load 73 73
40 9.4 ('9.4', 27102, 27179, 28378) k1-k0 [-4, -4, -4] load 77 77
41 9.a ('9.a', 28378, 28455, 29951) k1-k0 [-4, -4, -4] load 77 77
42 9.e ('9.e', 29951, 30059, 30207) k1-k0 [-4, -4, -4] load 108 108
43 4.a ('4.a', 30207, 30336, 30386) k1-k0 [-4, -4, -4] load 129 129
44 0.0 ('0.0', 30386, 30545, 30586) k1-k0 [-4, -5, -5] load 159 158
45 3.0 ('3.0', 30586, 30768, 31092) k1-k0 [-5, -5, -5] load 182 182
46 3.5 ('3.5', 31092, 31200, 31304) k1-k0 [-5, -5, -5] load 108 108
47 3.6 ('3.6', 31304, 31413, 32474) k1-k0 [-5, -5, -5] load 109 109
48 3.7 ('3.7', 32474, 32609, 33025) k1-k0 [-5, -5, -5] load 135 135
49 4.a ('4.a', 33025, 33159, 33209) k1-k0 [-5, -5, -5] load 134 134
50 0.0 ('0.0', 33209, 33368, 33410) k1-k0 [-5, -5, -5] load 159 159
51 2.0 ('2.0', 33410, 33604, 34212) k1-k0 [-5, -5, -5] load 194 194
52 8.3 ('8.3', 34212, 34382, 34478) k1-k0 [-5, -5, -5] load 170 170
53 8.4 ('8.4', 34478, 34552, 34788) k1-k0 [-5, -5, -5] load 74 74
54 8.8 ('8.8', 34788, 34903, 35087) k1-k0 [-5, -5, -5] load 115 115
9.2 row 38 best 1101 was 1101 first 1117 tries 10
0 segments
6.2 row 7 best 954 was 954 first 959 tries 8
0 segments
Sun Dec 27 06:53:48 MST 2026
Shell cwd was reset to /w/project
```

</details>

**13:54 Opus thinks**

> The load into the Hall is sometimes one frame short, which flips odd and even, so I'm searching the real state for a counter that beats the Goblin the other way round.

**13:54 Runs Bash**

```sh
cd /tmp/s; cat > gob2.py <<'E'
"""gob2.py run sec seed: b.c from the REAL state of a run: beat the Goblin with shoes and hearts, then the door as early as possible"""
from phz import *
import random,time
rn=sys.argv[1];k=57;SEC=float(sys.argv[2]);R=random.Random(int(sys.argv[3])); rows=pickle.load(open(f'ab/{rn}.res','rb'))['rows']; q=[int(x) for x in Bd.read('ab/k0.run')[k]['play']]; s=snap(f'mv/{rn}.txt',[rows[k][2]])[rows[k][2]]
F.f_load(s); b=csave(); hp0=int(fram[0xc3]); print('z',int(fram[0x79])&3,'d0',int(fram[0xd0]),'kill flag',int(fram[0x109]),flush=True)
def play(p):
    cload(b); F.f_dead(); kl=None; h=int(fram[0xf6]); mn=h
    for i,x in enumerate(p+p[-1:]*6):
        F.f_frame(x); v=int(fram[0xf6])
        if v<mn: mn=v
        if kl is None and v==254: kl=i+1
        if fram[0x74]==15 or fram[0xc3]<hp0 or fram[0x84]<4: return (3000-i+mn*20 if kl is None else 1500-i,kl,i+1)
        if fram[0x89]: return ((i+1,kl,i+1) if fram[0x109] and (int(fram[0x8a])<<4|int(fram[0x8b]))==0x4a else (2500+mn*20,kl,i+1))
    return (2000+mn*20 if kl is None else 1000,kl,len(p))
v=play(q); print('known input',v,flush=True); pool=[(v[0],q,v)]; T=time.time(); A=sorted(set(q))+[0,4,8,64,72,68,128,136,132,192]; best=v[0]; n=0
while time.time()-T<SEC:
    c,p,vv=R.choice(pool); p=list(p); L=min(len(p),(vv[1] or vv[2])+(0 if vv[0]>1000 and not vv[1] else 80))
    for _ in range(R.choice((1,1,2,3))):
        j=R.randrange(max(1,L-60) if R.random()<.5 else 0,L) if L>1 else 0; w=R.choice((1,2,3,5,8)); u=R.random()
        if u<.45: p[j:j+w]=[R.choice(A)]*len(p[j:j+w])
        elif u<.6: p[j:j]=[p[j]]*w
        elif u<.8: del p[j:j+w]
        else: p[j:j]=[R.choice(A)]*w
    p=(p+[0]*30)[:230]; v=play(p); n+=1
    if v[0]<best: best=v[0]; print(f'  {time.time()-T:.0f}s {v}',flush=True)
    if v[0]<=pool[-1][0] or len(pool)<30: pool.append((v[0],p,v)); pool.sort(key=lambda x:x[0]); pool=pool[:30]
    if best<1000 and n%200==0: pickle.dump([(x[2],x[1][:x[2][2]]) for x in pool if x[0]<1000],open(f'out/gob2_{rn}_{sys.argv[3]}.pkl','wb'))
print('best',best,'tries',n); pickle.dump([(x[2],x[1][:x[2][2]]) for x in pool if x[0]<1000],open(f'out/gob2_{rn}_{sys.argv[3]}.pkl','wb')); sys.stdout.flush(); os._exit(0)
E
for sd in 1 2 3; do (NOASLR=1 timeout 150 setarch -R venv/bin/python gob2.py k2_1 75 $sd > gob2_$sd.log 2>&1 &); done; sleep 45; cat gob2_?.log | cut -c1-150; timeout 9 /w/project/shared/bin/team read | tail
```

<details><summary>Result</summary>

```text
z 3 d0 0 kill flag 0
known input (2953, None, 148)
  0s (2947, None, 154)
  0s (2640, None, 197)
  0s (2140, None, 230)
Traceback (most recent call last):
  File "/tmp/s/gob2.py", line 21, in <module>
    elif u<.6: p[j:j]=[p[j]]*w
                       ~^^^
IndexError: list index out of range
z 3 d0 0 kill flag 0
known input (2953, None, 148)
  0s (2640, None, 195)
  0s (2140, None, 230)
Traceback (most recent call last):
  File "/tmp/s/gob2.py", line 21, in <module>
    elif u<.6: p[j:j]=[p[j]]*w
                       ~^^^
IndexError: list index out of range
z 3 d0 0 kill flag 0
known input (2953, None, 148)
  0s (2910, None, 191)
  0s (2640, None, 198)
  0s (2140, None, 227)
  3s (2100, None, 230)
  6s (2080, None, 230)
  7s (2040, None, 230)
  8s (2020, None, 230)
Traceback (most recent call last):
  File "/tmp/s/gob2.py", line 21, in <module>
    elif u<.6: p[j:j]=[p[j]]*w
                       ~^^^
IndexError: list index out of range
nothing new
Shell cwd was reset to /w/project
```

</details>

**13:55 Runs Bash**

```sh
cd /tmp/s; sed -i 's/^    c,p,vv=R.choice(pool); p=list(p);/    c,p,vv=R.choice(pool); p=(list(p)+[0]*240)[:240];/; s/p=(p+\[0\]\*30)\[:230\]/p=(p+[0]*30)[:235]/' gob2.py; sed -i 's/^    return (2000+mn\*20 if kl is None/    return (2000+mn*20+lh\/20 if kl is None/; s/kl=None; h=int(fram\[0xf6\]); mn=h/kl=None; h=int(fram[0xf6]); mn=h; lh=0/; s/^        if v<mn: mn=v/        if v<mn: mn=v; lh=i/' …
```

<details><summary>Result</summary>

```text
    elif u<.6: p[j:j]=[p[j]]*w
                       ~^^^
IndexError: list index out of range
    elif u<.6: p[j:j]=[p[j]]*w
                       ~^^^
IndexError: list index out of range
    elif u<.6: p[j:j]=[p[j]]*w
                       ~^^^
IndexError: list index out of range
Sun Dec 27 06:55:54 MST 2026
Shell cwd was reset to /w/project
```

</details>

**13:55 Runs Bash**

```sh
cd /tmp/s; sed -i 's/; w=R.choice((1,2,3,5,8)); u=R.random()/; j=min(j,len(p)-1); w=R.choice((1,2,3,5,8)); u=R.random()/' gob2.py; for sd in 1 2 3; do (NOASLR=1 timeout 150 setarch -R venv/bin/python gob2.py k2_1 80 $sd > gob2_$sd.log 2>&1 &); done; sleep 30; tail -qn 3 gob2_?.log | cut -c1-150; date; tail -qn 1 fq_38_590.log fq_5_560.log fq_7_60.log fq_6_500.log| cut -c1-120; timeout 9 /w/project…
```

<details><summary>Result</summary>

```text
  9s (2049.8, None, 235)
  9s (2029.9, None, 235)
  10s (1000, 212, 235)
known input (2953, None, 148)
  0s (2640, None, 195)
  0s (2140.0, None, 235)
  6s (2047.75, None, 235)
  8s (2027.85, None, 235)
  17s (1000, 222, 235)
Sun Dec 27 06:56:29 MST 2026
9.2 row 38 best 1101 was 1101 first 1117 tries 15
6.0 row 5 best 1025 was 1025 first 1025 tries 12
6.2 row 7 best 954 was 954 first 959 tries 8
a.0 row 6 best 1041 was 1041 first 1046 tries 13
nothing new
Shell cwd was reset to /w/project
```

</details>

**13:56 Runs Bash**

```sh
cd /tmp/s; venv/bin/python - <<'E'
import pickle,glob
D={}
for f in glob.glob('ab/*.res'):
    try: r=pickle.load(open(f,'rb'))['rows']
    except Exception: continue
    for i in range(1,len(r)):
        if r[i][2] and r[i][1] and r[i-1][0]=='4.a' and r[i][0]=='0.0': D.setdefault((r[i+1][0] if i+1<len(r) else '?'),{}).setdefault(r[i][1],set()).add(r[i][2]-r[i][1])
for d,x in D.items():
    for M in (4,8,16):
        C={}
        for a,l in x.items():
            for q in l: C.setdefault(a%M,{}).setdefault(q,0); C[a%M][q]+=1
        print(d,'mod',M,{k:C[k] for k in sorted(C)})
E
tail -qn 1 gob2_?.log
```

<details><summary>Result</summary>

```text
5.0 mod 4 {0: {158: 1}, 1: {158: 4}, 2: {158: 3}, 3: {158: 1}}
5.0 mod 8 {0: {158: 1}, 1: {158: 2}, 2: {158: 3}, 5: {158: 2}, 7: {158: 1}}
5.0 mod 16 {2: {158: 2}, 8: {158: 1}, 9: {158: 2}, 10: {158: 1}, 13: {158: 2}, 15: {158: 1}}
3.0 mod 4 {1: {159: 1}, 2: {159: 2, 158: 1}, 3: {158: 1, 159: 6}}
3.0 mod 8 {2: {159: 1}, 3: {159: 2}, 5: {159: 1}, 6: {159: 1, 158: 1}, 7: {158: 1, 159: 4}}
3.0 mod 16 {2: {159: 1}, 3: {159: 1}, 5: {159: 1}, 7: {159: 2}, 11: {159: 1}, 14: {159: 1, 158: 1}, 15: {158: 1, 159: 2}}
2.0 mod 4 {0: {159: 1}, 1: {159: 4}, 2: {159: 3}, 3: {159: 2}}
2.0 mod 8 {1: {159: 2}, 3: {159: 1}, 4: {159: 1}, 5: {159: 2}, 6: {159: 3}, 7: {159: 1}}
2.0 mod 16 {4: {159: 1}, 5: {159: 2}, 6: {159: 1}, 9: {159: 2}, 11: {159: 1}, 14: {159: 2}, 15: {159: 1}}
6.6 mod 4 {0: {159: 3, 158: 1}, 1: {158: 2}, 2: {158: 2, 159: 1, 163: 1}, 3: {158: 6, 159: 1}}
6.6 mod 8 {0: {159: 2}, 1: {158: 1}, 2: {158: 1, 159: 1}, 3: {158: 3, 159: 1}, 4: {159: 1, 158: 1}, 5: {158: 1}, 6: {163: 1, 158: 1}, 7: {158: 3}}
6.6 mod 16 {2: {158: 1, 159: 1}, 3: {159: 1, 158: 1}, 4: {159: 1}, 5: {158: 1}, 6: {158: 1}, 7: {158: 1}, 8: {159: 2}, 9: {158: 1}, 11: {158: 2}, 12: {158: 1}, 14: {163: 1}, 15: {158: 2}}
  10s (1000, 212, 235)
  0s (2140.0, None, 235)
  17s (1000, 222, 235)
Shell cwd was reset to /w/project
```

</details>

**13:56 Runs Bash**

```sh
cd /tmp/s; sed -n 40,60p ab/build.py | cut -c1-260; sed -n 86,97p ab/build.py | cut -c1-300; pgrep -af "f88|iter.py|gob2" | grep -v timeout | cut -c1-80; date
```

<details><summary>Result</summary>

```text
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
if __name__=='__main__':
    a=sys.argv; import pickle
    if a[1]=='from':
        M=load(a[2]); R=pickle.load(open(a[3]+'_rooms.pkl','rb')); B=[]; k=next(i for i,r in enumerate(R) if r[0]=='0.8')-1; B.append(dict(room='0.0',who=a[5] if len(a)>5 else 'theirs',note='title screen and first room',load=[],play=M[:R[k][3]]))
        for r,e,c,b,*_ in R[k+1:]:
            if r=='10.0': break
            B.append(dict(room=r,who=a[5] if len(a)>5 else 'theirs',note='',load=M[e:c],play=M[c:b]))
        write(a[4],B,f'cut from {a[2]}'); print(len(B),'blocks')
    if a[1]=='play':
        B=read(a[2]); r=play(B); n=os.path.basename(a[2])[:-4]; out=a[3] if len(a)>3 else f'/tmp/s/mv/{n}.txt'; wmv(out,r['inputs']); pickle.dump(r,open(f'/tmp/s/ab/{n}.res','wb'))
        print(('OK' if r['ok'] else 'NOT COMPLETE: '+r['msg']),'| last button',r['last'],'| ending',r['ending'],'| rooms',len(r['rows']),'of',len(B)); print('flags',' '.join(f'${k:04x} {FL[k]} {v[0]} in {v[1]}' for k,v in sorted(r['flags'].items(),key=lambda z:z[1])))
    if a[1]=='cmp':
31876 venv/bin/python iter.py i3 8 200 9 n2100
31963 venv/bin/python iter.py i3 7 200 9 n2600 out/it_7_g560.pkl
32212 venv/bin/python gob2.py k2_1 80 2
32213 venv/bin/python gob2.py k2_1 80 3
32214 venv/bin/python gob2.py k2_1 80 1
Sun Dec 27 06:56:46 MST 2026
Shell cwd was reset to /w/project
```

</details>

**13:56 Opus**

Another way in: maybe a different fall through the pit of the same length makes the Hall load at its usual length. I'm trying that with 40 variants on the reference emulator.

**13:56 Runs Bash**

```sh
cd /tmp/s; cat > var43.py <<'E'
import sys,os,pickle,glob,random; sys.path[:0]=['/tmp/s','/tmp/s/ab']; import build as Bd
B=Bd.read('ab/k1.run'); ch={x[0]:x for x in pickle.load(open('ab/k1.chain','rb'))}; key=ch[43]; V={}
for f in glob.glob('out/t5_43_*.pkl'):
    d=pickle.load(open(f,'rb'))
    if d['entry']!=key[1][0]: continue
    for kk,v in d['tab'].items():
        if kk[0]==key[1][1] and v[0]==50 and kk[2][0]==1 and sum(kk[2][5:])<=6: V[tuple(int(x) for x in v[1])]=kk
p0=[int(x) for x in B[43]['play']]; R=random.Random(1); L=[(p0,'own')]+[(list(p),kk[2]) for p,kk in V.items()][:25]
for i in range(20):
    p=list(p0); 
    for _ in range(3): j=R.randrange(5,40); p[j]^=R.choice((256,512,1024))
    L.append((p,'extra buttons'))
for p,w in L:
    A=[dict(b) for b in B]; A[43]['play']=p; r=Bd.play(A,upto=45,keep=False); q=r['rows']; print(w,q[43:45],'load',q[44][2]-q[44][1] if len(q)>44 and q[44][2] else None,flush=True)
os._exit(0)
E
timeout 80 venv/bin/python var43.py | tail -46 | sort | uniq -c | sort -rn | cut -c1-170 | head -30; tail -qn 1 gob2_?.log
```

<details><summary>Result</summary>

```text
  10s (1000, 212, 235)
  0s (2140.0, None, 235)
  17s (1000, 222, 235)
Shell cwd was reset to /w/project
```

</details>

**13:56 Runs Bash**

```sh
cd /tmp/s; (timeout 100 venv/bin/python var43.py > var43.log 2>&1 &); sleep 25; cut -c1-200 var43.log | tail -12; date; timeout 9 /w/project/shared/bin/team read | tail
```

<details><summary>Result</summary>

```text
Sun Dec 27 06:57:23 MST 2026
nothing new
Shell cwd was reset to /w/project
```

</details>

**13:57 Runs Bash**

```sh
cd /tmp/s; sleep 12; cut -c1-200 var43.log | tail -12; pgrep -af var43; date; ls -t /tmp/s/ab/cache | head -3; sed -n 60,82p ab/build.py | cut -c1-250
```

<details><summary>Result</summary>

```text
Sun Dec 27 06:57:39 MST 2026
bd77750961c72eaed.pkl
36126.c5244ee0093cd60b.z
b1cb2cd05c9ffb178.pkl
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
        if left is None: ok=False; msg=f'block {i}: did not leave {b["room"]} by {len(seq)}: x {int(w[0x6e])|int(w[0x6f])<<8}+{int(w[0x9b])|int(w[0x9c])<<8} y {int(w[0x70])|int(w[0x71])<<8}+{int(w[0x9d])|int(w[0x9e])<<8} hearts {w[0xc3]} state {w[0x7
        if keep and not os.path.exists(cpath(seq)): open(cpath(seq),'wb').write(zlib.compress(jsave().raw,1))
        if keep: pickle.dump(dict(seq=list(seq),rows=list(rows),flags=dict(flags)),open(f'{CD}b{KEY[i]}.pkl','wb'))
    la=max((j for j,a in enumerate(seq) if a),default=-1)+1; end=None; full=list(seq)
    if ok and len(rows)==len(B) and B[-1]['room']=='e.2':
        for j in range(3000):
            if w[0x12d]==5: end=len(full); break
            fr(0); full.append(0)
Shell cwd was reset to /w/project
```

</details>

**13:57 Runs Bash**

```sh
cd /tmp/s; timeout 60 venv/bin/python -X faulthandler var43.py; echo "exit $?"
```

<details><summary>Result</summary>

```text
Fatal Python error: Segmentation fault

Current thread 0x000071e4ae1bd1c0 [python] (most recent call first):
  File "/tmp/s/jsnap.py", line 27 in jload
  File "/tmp/s/ab/build.py", line 56 in play
  File "/tmp/s/var43.py", line 14 in <module>

Current thread's C stack trace (most recent call first):
/bin/bash: line 1: 32415 Segmentation fault         timeout 60 venv/bin/python -X faulthandler var43.py
exit 139
Shell cwd was reset to /w/project
```

</details>

**13:57 Runs Bash**

```sh
cd /tmp/s; sed -n 1,30p jsnap.py | cut -c1-200 | grep -n "ASLR\|exec\|setarch"; (timeout 100 setarch -R venv/bin/python var43.py > var43.log 2>&1 &); sleep 15; cut -c1-200 var43.log | tail -50 | sort | uniq -c; date
```

<details><summary>Result</summary>

```text
      1 (1, 14, 0, 0, 0, 1, 1, 1) [('4.a', 30203, 30332, 30382), ('0.0', 30382, 30383, None)] load 1
      1 (1, 14, 0, 0, 0, 1, 2, 1) [] load None
      1 (1, 14, 0, 0, 0, 1, 3, 1) [] load None
      1 (1, 14, 0, 0, 0, 1, 4, 1) [] load None
      1 (1, 14, 0, 0, 0, 2, 1, 1) [] load None
      1 (1, 14, 0, 0, 0, 2, 2, 1) [] load None
      1 (1, 14, 0, 0, 0, 2, 3, 1) [] load None
      1 (1, 14, 0, 0, 0, 3, 1, 1) [] load None
      1 (1, 14, 0, 0, 0, 3, 2, 1) [] load None
      1 (1, 14, 0, 0, 0, 4, 1, 1) [] load None
     20 extra buttons [] load None
      1 own [('4.a', 30203, 30332, 30382), ('0.0', 30382, 30540, 30581)] load 158
Sun Dec 27 06:58:02 MST 2026
Shell cwd was reset to /w/project
```

</details>

**13:58 Runs Bash**

```sh
cd /tmp/s; sed -i 's/^for p,w in L:/for p,w in L[int(sys.argv[1]):int(sys.argv[1])+1]:/; s/\[:25\]$/[:25]/' var43.py; time (seq 0 29 | xargs -P 4 -I{} timeout 60 setarch -R venv/bin/python var43.py {} 2>/dev/null) > var43.log; cut -c1-220 var43.log | sort | uniq -c | sort -rn | head -40; tail -qn 1 gob2_?.log; date
```

<details><summary>Result</summary>

```text
real	0m11.555s
user	0m54.095s
sys	0m6.501s
     10 extra buttons [('4.a', 30203, 30332, 30382), ('0.0', 30382, 30540, 30581)] load 158
      9 extra buttons [('4.a', 30203, 30332, 30382), ('0.0', 30382, 30540, None)] load 158
      1 own [('4.a', 30203, 30332, 30382), ('0.0', 30382, 30540, 30581)] load 158
      1 (1, 14, 0, 0, 0, 4, 1, 1) [('4.a', 30203, 30332, 30382), ('0.0', 30382, 30540, None)] load 158
      1 (1, 14, 0, 0, 0, 3, 2, 1) [('4.a', 30203, 30332, 30382), ('0.0', 30382, 30540, None)] load 158
      1 (1, 14, 0, 0, 0, 3, 1, 1) [('4.a', 30203, 30332, 30382), ('0.0', 30382, 30540, None)] load 158
      1 (1, 14, 0, 0, 0, 2, 3, 1) [('4.a', 30203, 30332, 30382), ('0.0', 30382, 30540, None)] load 158
      1 (1, 14, 0, 0, 0, 2, 2, 1) [('4.a', 30203, 30332, 30382), ('0.0', 30382, 30540, None)] load 158
      1 (1, 14, 0, 0, 0, 2, 1, 1) [('4.a', 30203, 30332, 30382), ('0.0', 30382, 30540, None)] load 158
      1 (1, 14, 0, 0, 0, 1, 4, 1) [('4.a', 30203, 30332, 30382), ('0.0', 30382, 30540, None)] load 158
      1 (1, 14, 0, 0, 0, 1, 3, 1) [('4.a', 30203, 30332, 30382), ('0.0', 30382, 30540, None)] load 158
      1 (1, 14, 0, 0, 0, 1, 2, 1) [('4.a', 30203, 30332, 30382), ('0.0', 30382, 30540, None)] load 158
      1 (1, 14, 0, 0, 0, 1, 1, 1) [('4.a', 30203, 30332, 30382), ('0.0', 30382, 30540, 30581)] load 158
best 1000 tries 8851
best 2140.0 tries 10705
best 1000 tries 8719
Sun Dec 27 06:58:18 MST 2026
Shell cwd was reset to /w/project
```

</details>

**13:58 Opus thinks**

> The load drops a frame whenever he arrives at that exact moment, no matter what I press. I'm now testing which arrival times give a normal load, and whether the later rooms can make up the difference.

**13:58 Runs Bash**

```sh
cd /tmp/s; cat > var43b.py <<'E'
import sys,os,pickle,glob; sys.path[:0]=['/tmp/s','/tmp/s/ab']; import build as Bd
B=Bd.read('ab/k1.run'); ch={x[0]:x for x in pickle.load(open('ab/k1.chain','rb'))}; key=ch[43]; V={}
for f in sorted(glob.glob('out/t5_43_*.pkl')):
    d=pickle.load(open(f,'rb'))
    if d['entry']!=key[1][0]: continue
    for kk,v in d['tab'].items():
        if kk[0]==key[1][1] and kk[2][0]==1:
            if v[0] not in V or sum(kk[2][5:])<sum(V[v[0]][1][2][5:]): V[v[0]]=(tuple(int(x) for x in v[1]),kk)
n=int(sys.argv[1]); 
if n in V:
    p,w=V[n]; B[43]['play']=list(p); r=Bd.play(B,upto=45,keep=False); q=r['rows']; print(n,w,q[43:45],'load',q[44][2]-q[44][1] if len(q)>44 and q[44][2] else None,flush=True)
else: print(n,'none',sorted(V))
os._exit(0)
E
seq 50 57 | xargs -P 4 -I{} timeout 60 setarch -R venv/bin/python var43b.py {} 2>/dev/null | sort; date; tail -qn 1 fq_7_60.log fq_5_560.log fq_6_500.log fq_8_100.log fq_7_600.log| cut -c1-100;timeout 9 /w/project/shared/bin/team read | tail
```

<details><summary>Result</summary>

```text
50 (0, 3, (1, 14, 0, 0, 0, 1, 1, 1)) [('4.a', 30203, 30332, 30382), ('0.0', 30382, 30540, 30581)] load 158
51 (0, 2, (1, 14, 0, 0, 0, 1, 1, 1)) [('4.a', 30203, 30332, 30383), ('0.0', 30383, 30541, 30582)] load 158
52 (0, 1, (1, 14, 0, 0, 0, 1, 1, 1)) [('4.a', 30203, 30332, 30384), ('0.0', 30384, 30542, 30583)] load 158
53 (0, 0, (1, 14, 0, 0, 0, 1, 1, 1)) [('4.a', 30203, 30332, 30385), ('0.0', 30385, 30544, 30585)] load 159
Sun Dec 27 06:58:31 MST 2026
6.2 row 7 best 954 was 954 first 959 tries 8
6.0 row 5 best 1025 was 1025 first 1025 tries 12
a.0 row 6 best 1041 was 1041 first 1046 tries 13
a.2 row 8 best 1023 was 1023 first 1023 tries 15
6.2 row 7 best 954 was 954 first 959 tries 19
nothing new
Shell cwd was reset to /w/project
```

</details>

**13:58 Runs Bash**

```sh
cd /tmp/s; sed "s/key=ch\[43\]/key=ch[49]/; s/t5_43_/t5_49_/; s/B\[43\]\['play'\]/B[49]['play']/; s/upto=45/upto=51/; s/q\[43:45\]/q[49:51]/; s/q\[44\]/q[50]/g; s/len(q)>44/len(q)>50/; s/kk\[2\]\[0\]==1 and/abs(kk[2][0])==1 and/" var43b.py > var49.py; seq 50 56 | xargs -P 4 -I{} timeout 60 setarch -R venv/bin/python var49.py {} 2>/dev/null | sort; date
```

<details><summary>Result</summary>

```text
50 (2, 1, (1, 14, 0, 0, 0, 4, 1, 1)) [('4.a', 33020, 33154, 33204), ('0.0', 33204, 33367, None)] load 163
51 (2, 0, (1, 14, 0, 0, 0, 8, 5, 1)) [('4.a', 33020, 33154, 33205), ('0.0', 33205, 33363, None)] load 158
52 (2, 3, (1, 14, 0, 0, 0, 8, 5, 1)) [('4.a', 33020, 33154, 33206), ('0.0', 33206, 33364, None)] load 158
53 (2, 2, (1, 14, 0, 0, 0, 8, 4, 1)) [('4.a', 33020, 33154, 33207), ('0.0', 33207, 33365, None)] load 158
54 (2, 1, (1, 14, 0, 0, 0, 4, 9, 1)) [('4.a', 33020, 33154, 33208), ('0.0', 33208, 33367, None)] load 159
Sun Dec 27 06:58:43 MST 2026
Shell cwd was reset to /w/project
```

</details>

**13:58 Opus**

There is a way: two frames later at the second Hall, the load is one shorter again and the count comes out right. The Goblin corridor can then be two frames shorter too. I'm building that now.

**13:58 Runs Bash**

```sh
cd /tmp/s; sed -i "s/^    r=rows\[k\]\[0\]$/    r=rows[k][0]\n    if k==49 and os.environ.get('L49'): return -1 if n in (51,52,53) else 0/" dp5.py; sed -n 25,34p dp5.py; for p in 0 1; do (L49=1 PO=$p RES=ab/k1.res DROP=66:760 K0=43 CH=ab/k1.chain timeout 110 venv/bin/python dp5.py ab/k4_$p.run > dp_k4_$p.log 2>&1 &); done; sleep 9; for p in 0 1; do head -3 dp_k4_$p.log | cut -c1-200; [ -f ab/k4_$p…
```

<details><summary>Result</summary>

```text
    if k==49 and os.environ.get('L49'): return -1 if n in (51,52,53) else 0
    if r=='4.0' and n<130: return 61-134
    if r=='7.e' and n<130: return 68-101
    if r=='9.0' and sig[3]!=0: return -1
    return 0
def dz(k): return 2 if rows[k][0]=='4.a' else 3
SOFT=int(os.environ.get('SOFT','0'))
if SOFT:
    for k in D5:
        for e,d in D5[k].items():
true shift at 43 -833
rooms total 34865 now 35904 gain 1039
45 3.0 z 0 323 -> 324 theirs | 53 8.4 z 3 271 -> 236 d1 | 54 8.8 z 3 181 -> 182 b4* | 55 b.0 z 1 170 -> 171 e13 | 56 b.d z 2 70 -> 59 opus | 61 4.0 z 0 143 -> 110 neon-4.0-111.txt* | 62 4.1 z 2 88 -> 
38 1104 -> 1101 timing 2 -> 2;39 112 -> 111 timing 2 -> 1;54 184 -> 182 timing 3 -> 3;55 174 -> 171 timing 3 -> 1;56 58 -> 59 timing 1 -> 2;sum -8;
true shift at 43 -833
rooms total 34865 now 35904 gain 1039
45 3.0 z 0 323 -> 324 theirs | 53 8.4 z 3 271 -> 236 d1 | 54 8.8 z 3 181 -> 183 b4* | 55 b.0 z 0 170 -> 171 e13 | 56 b.d z 1 70 -> 58 opus* | 61 4.0 z 0 143 -> 110 neon-4.0-111.txt* | 62 4.1 z 2 88 ->
38 1104 -> 1101 timing 2 -> 2;39 112 -> 111 timing 2 -> 1;54 184 -> 183 timing 3 -> 3;55 174 -> 171 timing 3 -> 0;sum -8;
Sun Dec 27 06:59:05 MST 2026
Shell cwd was reset to /w/project
```

</details>

**13:59 Runs Bash**

```sh
cd /tmp/s; rm -f ab/k4_*; for p in 0 1; do (L49=1 PO=$p RES=ab/k1.res DROP=66:760 K0=45 CH=ab/k1.chain timeout 110 venv/bin/python dp5.py ab/k4_$p.run > dp_k4_$p.log 2>&1 &); done; sleep 8; for p in 0 1; do head -3 dp_k4_$p.log | cut -c1-200; [ -f ab/k4_$p.chain ] && venv/bin/python cmpch.py k0 k4_$p | awk '$2!=$4' | tr '\n' ';'; echo; done; venv/bin/python -c "
import pickle
for n in (0,1):
  for x in pickle.load(open(f'ab/k4_{n}.chain','rb')):
    if x[0] in range(48,58): print(n,x)" | cut -c1-140; date
```

<details><summary>Result</summary>

```text
true shift at 45 -833
rooms total 34865 now 35904 gain 1039
45 3.0 z 0 323 -> 324 theirs | 53 8.4 z 3 271 -> 236 d1 | 54 8.8 z 3 181 -> 182 b4* | 55 b.0 z 1 170 -> 171 e13 | 56 b.d z 2 70 -> 59 opus | 61 4.0 z 0 143 -> 110 neon-4.0-111.txt* | 62 4.1 z 2 88 -> 
38 1104 -> 1101 timing 2 -> 2;39 112 -> 111 timing 2 -> 1;54 184 -> 182 timing 3 -> 3;55 174 -> 171 timing 3 -> 1;56 58 -> 59 timing 1 -> 2;sum -8;
true shift at 45 -833
rooms total 34865 now 35904 gain 1039
45 3.0 z 0 323 -> 324 theirs | 53 8.4 z 3 271 -> 236 d1 | 54 8.8 z 3 181 -> 183 b4* | 55 b.0 z 0 170 -> 171 e13 | 56 b.d z 1 70 -> 58 opus* | 61 4.0 z 0 143 -> 110 neon-4.0-111.txt* | 62 4.1 z 2 88 ->
38 1104 -> 1101 timing 2 -> 2;39 112 -> 111 timing 2 -> 1;54 184 -> 183 timing 3 -> 3;55 174 -> 171 timing 3 -> 0;sum -8;
0 (48, ((1, 14, 0, 0, 0, 8, 16, 24), 0, 0), 416, (0, 3, (1, 12, 0, 0, 0, 8, 16, 1)))
0 (49, ((1, 12, 0, 0, 0, 8, 16, 1), 2, 0), 50, (2, 1, (-1, 14, 0, 0, 0, 1, 1, 1)))
0 (50, ((-1, 14, 0, 0, 0, 1, 1, 1), 3, 0), 42, (3, 2, (-1, 14, 0, 0, 0, 8, 16, 1)))
0 (51, ((-1, 14, 0, 0, 0, 8, 16, 1), 1, 0), 608, (1, 0, (1, 14, 0, 0, 0, 1, 1, 1)))
0 (52, ((1, 14, 0, 0, 0, 1, 1, 1), 3, 0), 96, (3, 0, (0, 0, 0, 4, 237, 1, 16, 1)))
0 (53, ((0, 0, 0, 4, 237, 1, 16, 1), 3, 0), 236, (3, 0, (0, 0, 0, 3, 244, 5, 12, 24)))
0 (54, ((0, 0, 0, 3, 244, 5, 12, 24), 3, 0), 182, (3, 2, (3, 30, 0, 0, 0, 8, 16, 21)))
0 (55, ((3, 30, 0, 0, 0, 8, 16, 21), 1, 0), 171, (1, 3, (0, 0, 0, 0, 0, 5, 2, 24)))
0 (56, ((0, 0, 0, 0, 0, 5, 2, 24), 2, 1), 59, (2, 0, (3, 34, 0, 0, 0, 8, 16, 24)))
0 (57, ((3, 34, 0, 0, 0, 8, 16, 24), 3, 0), 197, (3, 0, (-2, 21, 0, 0, 0, 8, 5, 1)))
1 (48, ((1, 14, 0, 0, 0, 8, 16, 24), 0, 0), 416, (0, 3, (1, 12, 0, 0, 0, 8, 16, 1)))
1 (49, ((1, 12, 0, 0, 0, 8, 16, 1), 2, 0), 50, (2, 1, (-1, 14, 0, 0, 0, 1, 1, 1)))
1 (50, ((-1, 14, 0, 0, 0, 1, 1, 1), 3, 0), 42, (3, 2, (-1, 14, 0, 0, 0, 8, 16, 1)))
1 (51, ((-1, 14, 0, 0, 0, 8, 16, 1), 1, 0), 608, (1, 0, (1, 14, 0, 0, 0, 1, 1, 1)))
1 (52, ((1, 14, 0, 0, 0, 1, 1, 1), 3, 0), 96, (3, 0, (0, 0, 0, 4, 237, 1, 16, 1)))
1 (53, ((0, 0, 0, 4, 237, 1, 16, 1), 3, 0), 236, (3, 0, (0, 0, 0, 3, 244, 5, 12, 24)))
1 (54, ((0, 0, 0, 3, 244, 5, 12, 24), 3, 0), 183, (3, 1, (3, 27, 0, 0, 0, 8, 16, 21)))
1 (55, ((3, 27, 0, 0, 0, 8, 16, 21), 0, 1), 171, (0, 2, (0, 0, 0, 0, 0, 5, 2, 24)))
1 (56, ((0, 0, 0, 0, 0, 5, 2, 24), 1, 0), 58, (1, 0, (3, 34, 0, 0, 0, 8, 16, 24)))
1 (57, ((3, 34, 0, 0, 0, 8, 16, 24), 3, 0), 197, (3, 0, (-2, 21, 0, 0, 0, 8, 5, 1)))
Sun Dec 27 06:59:18 MST 2026
Shell cwd was reset to /w/project
```

</details>

**13:59 Runs Bash**

```sh
cd /tmp/s; venv/bin/python - <<'E'
import pickle
a=pickle.load(open('ab/a9.res','rb'))['rows'];b=pickle.load(open('ab/k1.res','rb'))['rows'];c=pickle.load(open('ab/k0.res','rb'))['rows']
for i in range(1,76):
    l=[(x[i][2]-x[i][1]) if i<len(x) and x[i][2] and x[i][1] else None for x in (a,b,c)]
    if len(set(l))>1: print(i,a[i][0],'a9,k1,k0 loads',l)
E
```

<details><summary>Result</summary>

```text
22 7.4 a9,k1,k0 loads [101, 68, 68]
38 9.2 a9,k1,k0 loads [78, 77, 77]
44 0.0 a9,k1,k0 loads [158, 158, 159]
49 4.a a9,k1,k0 loads [129, 134, 134]
56 b.d a9,k1,k0 loads [98, None, 93]
57 b.c a9,k1,k0 loads [62, None, 62]
58 4.a a9,k1,k0 loads [129, None, 129]
59 0.0 a9,k1,k0 loads [158, None, 159]
60 6.6 a9,k1,k0 loads [184, None, 184]
61 4.0 a9,k1,k0 loads [180, None, 180]
62 4.1 a9,k1,k0 loads [134, None, 61]
63 4.2 a9,k1,k0 loads [60, None, 60]
64 4.3 a9,k1,k0 loads [131, None, 131]
65 4.4 a9,k1,k0 loads [59, None, 59]
66 c.0 a9,k1,k0 loads [214, None, 214]
67 c.2 a9,k1,k0 loads [111, None, 111]
68 c.3 a9,k1,k0 loads [115, None, 115]
69 c.5 a9,k1,k0 loads [117, None, 117]
70 c.6 a9,k1,k0 loads [113, None, 113]
71 c.8 a9,k1,k0 loads [113, None, 113]
72 c.9 a9,k1,k0 loads [113, None, 113]
73 c.a a9,k1,k0 loads [111, None, 111]
74 e.0 a9,k1,k0 loads [163, None, 164]
75 e.1 a9,k1,k0 loads [54, None, 54]
Shell cwd was reset to /w/project
```

</details>

**13:59 Opus**

The comparison shows something odd: loading the pit after 3.7 takes 134 frames in our run but 129 in an older one. Five frames could be sitting there.

**13:59 Runs Bash**

```sh
cd /tmp/s; venv/bin/python - <<'E'
import pickle,glob
D={}
for f in sorted(glob.glob('ab/*.res')):
    try: r=pickle.load(open(f,'rb'))['rows']
    except Exception: continue
    for i in range(1,len(r)-1):
        if r[i][0]=='4.a' and r[i-1][0]=='3.7' and r[i][2]: D.setdefault((r[i][2]-r[i][1]),[]).append((f[3:-4],r[i][1],r[i-1][3]-r[i-1][2],r[i][1]%8, r[i][3]-r[i][2] if r[i][3] else None))
for l in D: print(l,len(D[l]),D[l][:40])
E
```

<details><summary>Result</summary>

```text
129 14 [('a1', 33852, 416, 4, 50), ('a2', 33852, 416, 4, 50), ('a3', 33852, 416, 4, 50), ('a5', 33852, 416, 4, 50), ('a6', 33852, 416, 4, 50), ('a7', 33852, 416, 4, 50), ('a8', 33852, 416, 4, 50), ('a9', 33852, 416, 4, 50), ('bP', 33852, 416, 4, 50), ('bQ', 33852, 416, 4, 50), ('e2t2', 33852, 416, 4, 50), ('e2t3', 33852, 416, 4, 50), ('e2t4', 33852, 416, 4, 50), ('theirs', 33852, 416, 4, 50)]
134 31 [('b3', 33539, 416, 3, 50), ('b4', 33539, 416, 3, 50), ('b5', 33539, 416, 3, 50), ('b6', 33539, 416, 3, 50), ('b7', 33539, 416, 3, 50), ('b8', 33539, 416, 3, 50), ('c1', 33539, 416, 3, 50), ('c5', 33505, 416, 1, 50), ('c6', 33505, 416, 1, 50), ('d1', 33505, 416, 1, 50), ('d2', 33505, 416, 1, 50), ('d3', 33505, 416, 1, 50), ('d4', 33505, 416, 1, 50), ('f1', 33341, 416, 5, 50), ('f2', 33341, …
Shell cwd was reset to /w/project
```

</details>

**13:59 Runs Bash**

```sh
cd /tmp/s; venv/bin/python - <<'E'
import sys,os; sys.path[:0]=['/tmp/s','/tmp/s/ab']; import build as Bd
a=Bd.read('ab/a9.run');b=Bd.read('ab/b3.run');k=Bd.read('ab/k0.run')
for i in (44,45,46,47,48,49):
    print(i,a[i]['room'],[x['play']==k[i]['play'] for x in (a,b)],[len(x['play']) for x in (a,b,k)],[x['load']==k[i]['load'] for x in (a,b)],[sum(1 for z in x[i]['load'] if z) for x in (a,b,k)])
p,q=a[48]['play'],k[48]['play']; d=[i for i in range(min(len(p),len(q))) if p[i]!=q[i]]; print(len(d),d[:10],d[-10:]); print('a9',p[395:]); print('k0',q[395:])
print('4.a load a9',[ (i,z) for i,z in enumerate(a[49]['load']) if z]); print('k0',[ (i,z) for i,z in enumerate(k[49]['load']) if z])
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 60 setarch -R venv/bin/python tail_.py 47 2>/dev/null | head -5 | cut -c1-200
```

<details><summary>Result</summary>

```text
Traceback (most recent call last):
  File "<stdin>", line 4, in <module>
TypeError: list indices must be integers or slices, not str
/bin/bash: line 9: 33666 Aborted                    venv/bin/python - <<'E'
import sys,os; sys.path[:0]=['/tmp/s','/tmp/s/ab']; import build as Bd
a=Bd.read('ab/a9.run');b=Bd.read('ab/b3.run');k=Bd.read('ab/k0.run')
for i in (44,45,46,47,48,49):
    print(i,a[i]['room'],[x['play']==k[i]['play'] for x in (a,b)],[len(x['play']) for x in (a,b,k)],[x['load']==k[i]['load'] for x in (a,b)],[sum(1 for z in x[i]['load'] if z) for x in (a,b,k)])
p,q=a[48]['play'],k[48]['play']; d=[i for i in range(min(len(p),len(q))) if p[i]!=q[i]]; print(len(d),d[:10],d[-10:]); print('a9',p[395:]); print('k0',q[395:])
print('4.a load a9',[ (i,z) for i,z in enumerate(a[49]['load']) if z]); print('k0',[ (i,z) for i,z in enumerate(k[49]['load']) if z])
sys.stdout.flush(); os._exit(0)
E

3.6 row 47 1061 loaded 31418
  1016 in 8 x 3811 y 62 v 4,2 st 2 c (8, 16, 24)
  1021 in 136 x 3831 y 74 v 4,3 st 2 c (8, 16, 24)
  1026 in 136 x 3851 y 61 v 4,-4 st 1 c (8, 16, 24)
  1031 in 8 x 3871 y 48 v 4,-2 st 2 c (8, 16, 24)
Shell cwd was reset to /w/project
```

</details>

**13:59 Runs Bash**

```sh
cd /tmp/s; venv/bin/python - <<'E'
import sys,os; sys.path[:0]=['/tmp/s','/tmp/s/ab']; import build as Bd
a=Bd.read('ab/a9.run');b=Bd.read('ab/b3.run');k=Bd.read('ab/k0.run')
nz=lambda l:[(i,z) for i,z in enumerate(l) if z]
for i in (45,46,47,48,49):
    print(i,a[i]['room'],[x[i]['play']==k[i]['play'] for x in (a,b)],[len(x[i]['play']) for x in (a,b,k)],[x[i]['load']==k[i]['load'] for x in (a,b)],[len(x[i]['load']) for x in (a,b,k)])
p,q=a[48]['play'],k[48]['play']; d=[i for i in range(min(len(p),len(q))) if p[i]!=q[i]]; print(len(d),d[:10],d[-10:]); print('a9',nz(p)[-12:]); print('k0',nz(q)[-12:])
print('4.a load a9',nz(a[49]['load'])); print('k0',nz(k[49]['load']))
sys.stdout.flush(); os._exit(0)
E
```

<details><summary>Result</summary>

```text
45 3.0 [False, False] [323, 323, 324] [True, True] [182, 182, 182]
46 3.5 [True, True] [104, 104, 104] [True, True] [108, 108, 108]
47 3.6 [True, True] [1061, 1061, 1061] [True, True] [109, 109, 109]
48 3.7 [True, True] [416, 416, 416] [True, True] [135, 135, 135]
49 4.a [True, True] [50, 50, 50] [True, True] [129, 129, 129]
0 [] []
a9 [(231, 8), (236, 8), (241, 8), (246, 8), (251, 8), (256, 8), (261, 8), (266, 8), (343, 32), (410, 96), (413, 16), (415, 16)]
k0 [(231, 8), (236, 8), (241, 8), (246, 8), (251, 8), (256, 8), (261, 8), (266, 8), (343, 32), (410, 96), (413, 16), (415, 16)]
4.a load a9 []
k0 []
Shell cwd was reset to /w/project
```

</details>

**13:59 Opus**

Same inputs, but five frames' difference in the load, so it must depend on the moment he leaves. I'm testing the exit from 3.7 a few frames later.

**13:59 Runs Bash**

```sh
cd /tmp/s; cat > var48.py <<'E'
import sys,os; sys.path[:0]=['/tmp/s','/tmp/s/ab']; import build as Bd
B=Bd.read('ab/k1.run'); w=int(sys.argv[1]); at=int(sys.argv[2]) if len(sys.argv)>2 else 410; p=list(B[48]['play']); B[48]['play']=p[:at]+[0]*w+p[at:]
r=Bd.play(B,upto=50,keep=False); q=r['rows']; print(w,at,q[48:50],'load',q[49][2]-q[49][1] if len(q)>49 and q[49][2] else (None,r['msg'][:80]),flush=True)
os._exit(0)
E
[1 line of game data left out]
import pickle
r=pickle.load(open('/tmp/s/ab/k0.res','rb'))['rows']
print([(i,r[i][0],r[i][2]-r[i][1]) for i in range(1,76) if r[i][0] in('4.a','0.0')])
E
```

<details><summary>Result</summary>

```text
0 410 [('3.7', 32469, 32604, 33020), ('4.a', 33020, 33154, 33204)] load 134
1 410 [('3.7', 32469, 32604, 33021), ('4.a', 33021, 33155, 33205)] load 134
1 413 [('3.7', 32469, 32604, 33021), ('4.a', 33021, 33155, 33205)] load 134
1 415 [('3.7', 32469, 32604, 33021), ('4.a', 33021, 33155, 33205)] load 134
2 410 [('3.7', 32469, 32604, 33022), ('4.a', 33022, 33156, 33206)] load 134
2 413 [('3.7', 32469, 32604, 33022), ('4.a', 33022, 33156, 33206)] load 134
2 415 [('3.7', 32469, 32604, 33022), ('4.a', 33022, 33156, 33206)] load 134
3 410 [('3.7', 32469, 32604, 33023), ('4.a', 33023, 33157, 33207)] load 134
3 413 [('3.7', 32469, 32604, 33023), ('4.a', 33023, 33157, 33207)] load 134
3 415 [('3.7', 32469, 32604, 33023), ('4.a', 33023, 33157, 33207)] load 134
4 410 [('3.7', 32469, 32604, 33024), ('4.a', 33024, 33158, 33208)] load 134
4 413 [('3.7', 32469, 32604, 33024), ('4.a', 33024, 33158, 33208)] load 134
5 410 [('3.7', 32469, 32604, 33025), ('4.a', 33025, 33159, 33209)] load 134
6 410 [('3.7', 32469, 32604, 33026), ('4.a', 33026, 33160, 33210)] load 134
8 410 [('3.7', 32469, 32604, 33028), ('4.a', 33028, 33162, 33212)] load 134
10 410 [('3.7', 32469, 32604, 33030), ('4.a', 33030, 33164, 33214)] load 134
Sun Dec 27 07:00:05 MST 2026
[(4, '0.0', 85), (17, '0.0', 161), (24, '0.0', 162), (33, '4.a', 129), (34, '0.0', 158), (43, '4.a', 129), (44, '0.0', 159), (49, '4.a', 134), (50, '0.0', 159), (58, '4.a', 129), (59, '0.0', 159)]
Shell cwd was reset to /w/project
```

</details>

**14:00 Opus**

Timing doesn't matter, so it must be something he's carrying with him. I'm comparing the memory of both runs right there.

**14:00 Runs Bash**

```sh
cd /tmp/s; cat > cmp49.py <<'E'
from phz import *
r={n:pickle.load(open(f'ab/{n}.res','rb'))['rows'] for n in ('a9','b3')}
for i,w in ((48,'start of 3.7'),(49,'start of 4.a')):
    R={}
    for n in r:
        t=r[n][i][2]; s=snap(f'mv/{n}.txt',[t])[t]; F.f_load(s); R[n]=fram[:0x2000].copy()
    d=[j for j in range(0x2000) if R['a9'][j]!=R['b3'][j]]; print(w,len(d),[(hex(j),int(R['a9'][j]),int(R['b3'][j])) for j in d if j<0x1000][:46])
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 100 setarch -R venv/bin/python cmp49.py | cut -c1-1900; date;timeout 9 /w/project/shared/bin/team read | tail
```

<details><summary>Result</summary>

```text
start of 3.7 14 [('0xa', 14, 28), ('0x49', 12, 0), ('0xa8', 20, 19), ('0xa9', 20, 129), ('0xaa', 96, 48), ('0xab', 6, 3), ('0xd0', 148, 91), ('0xe4', 112, 103), ('0xf0', 1, 2), ('0x126', 6, 3), ('0x143', 4, 3), ('0x144', 18, 119), ('0x3e7', 180, 151), ('0x3ee', 88, 17)]
start of 4.a 14 [('0xa', 14, 28), ('0x55', 224, 12), ('0x56', 0, 6), ('0xa9', 137, 86), ('0xaa', 96, 48), ('0xab', 6, 3), ('0xd0', 216, 159), ('0xe4', 112, 103), ('0xf0', 1, 2), ('0x126', 6, 3), ('0x144', 135, 82), ('0x3eb', 27, 122), ('0x3ec', 21, 20), ('0x3ee', 5, 17)]
Sun Dec 27 07:00:16 MST 2026
nothing new
Shell cwd was reset to /w/project
```

</details>

**14:00 Runs Bash**

```sh
cd /tmp/s; cat > tr126.py <<'E'
from phz import *
for n in ('a9','k0'):
    r=pickle.load(open(f'ab/{n}.res','rb'))['rows']; T=[x[2] for x in r if x[2]]; S=snap(f'mv/{n}.txt',T); o=[]
    for i,x in enumerate(r):
        if x[2]: F.f_load(S[x[2]]); o.append((i,x[0],int(fram[0xaa]),int(fram[0xab]),int(fram[0x126]),int(fram[0xf0])))
    print(n,o)
sys.stdout.flush(); os._exit(0)
E
NOASLR=1 timeout 110 setarch -R venv/bin/python tr126.py | cut -c1-2600; date
```

<details><summary>Result</summary>

```text
a9 [(1, '0.8', 0, 0, 0, 1), (2, '0.1', 32, 0, 0, 2), (3, '0.8', 32, 0, 0, 2), (4, '0.0', 64, 0, 0, 3), (5, '6.0', 64, 0, 0, 0), (6, 'a.0', 112, 18, 18, 2), (7, '6.2', 144, 18, 18, 0), (8, 'a.2', 32, 21, 21, 2), (9, '6.4', 32, 38, 1, 1), (10, 'a.4', 48, 38, 1, 3), (11, 'd.0', 64, 38, 1, 3), (12, 'd.1', 128, 57, 20, 0), (13, 'd.2', 128, 57, 20, 2), (14, 'd.3', 144, 57, 20, 2), (15, 'd.8', 16, 114, 3…
k0 [(1, '0.8', 0, 0, 0, 1), (2, '0.1', 32, 0, 0, 2), (3, '0.8', 32, 0, 0, 2), (4, '0.0', 64, 0, 0, 0), (5, '6.0', 64, 0, 0, 1), (6, 'a.0', 112, 18, 18, 3), (7, '6.2', 144, 18, 18, 0), (8, 'a.2', 144, 18, 18, 3), (9, '6.4', 0, 35, 35, 2), (10, 'a.4', 16, 35, 35, 0), (11, 'd.0', 32, 35, 35, 0), (12, 'd.1', 80, 54, 17, 1), (13, 'd.2', 80, 54, 17, 0), (14, 'd.3', 96, 54, 17, 2), (15, 'd.8', 128, 105, …
Sun Dec 27 07:00:48 MST 2026
Shell cwd was reset to /w/project
```

</details>

**14:00 Opus**

The only real candidates are $f0 (a counter that cycles 0–3) and the money. I'm testing both by writing into memory, which is for the diagnosis only and never goes into a run.

**14:01 Runs Bash**

```sh
cd /tmp/s; cat > ldt.py <<'E'
import sys,os; sys.path[:0]=['/tmp/s','/tmp/s/ab']; import build as Bd
from jsnap import J,wram
up=int(sys.argv[2]); B=Bd.read(f'ab/{sys.argv[1]}.run'); r=Bd.play(B,upto=up,keep=False); w=wram(); o=[int(w[a]) for a in (0xf0,0xaa,0xab,0x126,0x49,0xd0)]
for kv in sys.argv[3:]: a,v=kv.split('='); w[int(a,16)]=int(v)
n=0
while n<600 and not (w[0x89]==0 and w[0x74]!=0xff and n>0): J.j_frame(0); n+=1
print(sys.argv[1:],'state',o,'load',n,flush=True); os._exit(0)
E
printf '%s\n' "k1 49" "k1 49 f0=0" "k1 49 f0=1" "k1 49 f0=2" "k1 49 f0=3" "k1 49 aa=96 ab=6 126=6" "k1 49 126=6" "k1 49 49=12" "a9 49" "a9 49 f0=0" "k1 49 d0=216" "k1 44" "k1 44 f0=0" "k1 44 f0=1" "k1 44 f0=2" "k1 50" "k1 50 f0=1" "k1 50 f0=2" "k1 50 f0=3"| xargs -P 5 -L 1 timeout 60 setarch -R venv/bin/python ldt.py 2>/dev/null | sort; date
```

<details><summary>Result</summary>

```text
['a9', '49', 'f0=0'] state [1, 96, 6, 6, 0, 177] load 129
['a9', '49'] state [1, 96, 6, 6, 0, 177] load 129
['k1', '44', 'f0=0'] state [1, 16, 112, 32, 128, 250] load 158
['k1', '44', 'f0=1'] state [1, 16, 112, 32, 128, 250] load 158
['k1', '44', 'f0=2'] state [1, 16, 112, 32, 128, 250] load 158
['k1', '44'] state [1, 16, 112, 32, 128, 250] load 158
['k1', '49', '126=6'] state [2, 144, 152, 35, 0, 81] load 134
['k1', '49', '49=12'] state [2, 144, 152, 35, 0, 81] load 134
['k1', '49', 'aa=96', 'ab=6', '126=6'] state [2, 144, 152, 35, 0, 81] load 134
['k1', '49', 'd0=216'] state [2, 144, 152, 35, 0, 81] load 134
['k1', '49', 'f0=0'] state [2, 144, 152, 35, 0, 81] load 134
['k1', '49', 'f0=1'] state [2, 144, 152, 35, 0, 81] load 132
['k1', '49', 'f0=2'] state [2, 144, 152, 35, 0, 81] load 134
['k1', '49', 'f0=3'] state [2, 144, 152, 35, 0, 81] load 132
['k1', '49'] state [2, 144, 152, 35, 0, 81] load 134
['k1', '50', 'f0=1'] state [2, 144, 152, 35, 128, 170] load 159
['k1', '50', 'f0=2'] state [2, 144, 152, 35, 128, 170] load 159
['k1', '50', 'f0=3'] state [2, 144, 152, 35, 128, 170] load 159
['k1', '50'] state [2, 144, 152, 35, 128, 170] load 159
Sun Dec 27 07:01:10 MST 2026
Shell cwd was reset to /w/project
```

</details>

**14:01 Opus**

The cause is somewhere in the sound chip, not in anything the pad can reach. I'm dropping it, because time is short. What counts now is joining with the true load lengths.

**14:01 Runs Bash**

```sh
cd /tmp/s; pkill -f iter.py; pkill -f "xargs -P 4 -I"; sed -i "s/^    if k==49 and os.environ.get('L49'): .*/    if k==48 and os.environ.get('L49'): return 5\n    if k==49 and os.environ.get('L49'): return 0 if n in (51,52,53) else 1/" dp5.py; rm -f ab/k4_*; for p in 0 1; do (L49=1 PO=$p RES=ab/k1.res DROP=66:760 K0=45 CH=ab/k1.chain timeout 110 venv/bin/python dp5.py ab/k4_$p.run > dp_k4_$p.log 2…
import pickle
for n in (0,1):
  for x in pickle.load(open(f'ab/k4_{n}.chain','rb')):
    if x[0] in range(48,58): print(n,x)" | cut -c1-140; date; timeout 9 /w/project/shared/bin/team read | tail
```

<details><summary>Result</summary>

```text
true shift at 45 -833
rooms total 34871 now 35904 gain 1033
38 1104 -> 1101 timing 2 -> 2;39 112 -> 111 timing 2 -> 1;54 184 -> 182 timing 3 -> 3;55 174 -> 171 timing 3 -> 1;56 58 -> 59 timing 1 -> 2;sum -8;
true shift at 45 -833
rooms total 34871 now 35904 gain 1033
38 1104 -> 1101 timing 2 -> 2;39 112 -> 111 timing 2 -> 1;54 184 -> 183 timing 3 -> 3;55 174 -> 171 timing 3 -> 0;sum -8;
0 (48, ((1, 14, 0, 0, 0, 8, 16, 24), 0, 0), 416, (0, 3, (1, 12, 0, 0, 0, 8, 16, 1)))
0 (49, ((1, 12, 0, 0, 0, 8, 16, 1), 2, 1), 50, (2, 1, (-1, 14, 0, 0, 0, 1, 1, 1)))
0 (50, ((-1, 14, 0, 0, 0, 1, 1, 1), 3, 0), 42, (3, 2, (-1, 14, 0, 0, 0, 8, 16, 1)))
0 (51, ((-1, 14, 0, 0, 0, 8, 16, 1), 1, 0), 608, (1, 0, (1, 14, 0, 0, 0, 1, 1, 1)))
0 (52, ((1, 14, 0, 0, 0, 1, 1, 1), 3, 0), 96, (3, 0, (0, 0, 0, 4, 237, 1, 16, 1)))
0 (53, ((0, 0, 0, 4, 237, 1, 16, 1), 3, 0), 236, (3, 0, (0, 0, 0, 3, 244, 5, 12, 24)))
0 (54, ((0, 0, 0, 3, 244, 5, 12, 24), 3, 0), 182, (3, 2, (3, 30, 0, 0, 0, 8, 16, 21)))
0 (55, ((3, 30, 0, 0, 0, 8, 16, 21), 1, 0), 171, (1, 3, (0, 0, 0, 0, 0, 5, 2, 24)))
0 (56, ((0, 0, 0, 0, 0, 5, 2, 24), 2, 1), 59, (2, 0, (3, 34, 0, 0, 0, 8, 16, 24)))
0 (57, ((3, 34, 0, 0, 0, 8, 16, 24), 3, 0), 197, (3, 0, (-2, 21, 0, 0, 0, 8, 5, 1)))
1 (48, ((1, 14, 0, 0, 0, 8, 16, 24), 0, 0), 416, (0, 3, (1, 12, 0, 0, 0, 8, 16, 1)))
1 (49, ((1, 12, 0, 0, 0, 8, 16, 1), 2, 1), 50, (2, 1, (-1, 14, 0, 0, 0, 1, 1, 1)))
1 (50, ((-1, 14, 0, 0, 0, 1, 1, 1), 3, 0), 42, (3, 2, (-1, 14, 0, 0, 0, 8, 16, 1)))
1 (51, ((-1, 14, 0, 0, 0, 8, 16, 1), 1, 0), 608, (1, 0, (1, 14, 0, 0, 0, 1, 1, 1)))
1 (52, ((1, 14, 0, 0, 0, 1, 1, 1), 3, 0), 96, (3, 0, (0, 0, 0, 4, 237, 1, 16, 1)))
1 (53, ((0, 0, 0, 4, 237, 1, 16, 1), 3, 0), 236, (3, 0, (0, 0, 0, 3, 244, 5, 12, 24)))
1 (54, ((0, 0, 0, 3, 244, 5, 12, 24), 3, 0), 183, (3, 1, (3, 27, 0, 0, 0, 8, 16, 21)))
1 (55, ((3, 27, 0, 0, 0, 8, 16, 21), 0, 1), 171, (0, 2, (0, 0, 0, 0, 0, 5, 2, 24)))
1 (56, ((0, 0, 0, 0, 0, 5, 2, 24), 1, 0), 58, (1, 0, (3, 34, 0, 0, 0, 8, 16, 24)))
1 (57, ((3, 34, 0, 0, 0, 8, 16, 24), 3, 0), 197, (3, 0, (-2, 21, 0, 0, 0, 8, 5, 1)))
Sun Dec 27 07:01:31 MST 2026
nothing new
Shell cwd was reset to /w/project
```

</details>

**14:01 Runs Bash**

```sh
cd /tmp/s; sed -i "s/return 0 if n in (51,52,53) else 1/return -1 if n in (51,52,53) else 0/" dp5.py; rm -f ab/k4_*; for p in 0 1; do (L49=1 PO=$p RES=ab/k1.res DROP=66:760 K0=45 CH=ab/k1.chain timeout 110 venv/bin/python dp5.py ab/k4_$p.run > dp_k4_$p.log 2>&1 &); done; sleep 7; for p in 0 1; do head -2 dp_k4_$p.log | cut -c1-200; [ -f ab/k4_$p.chain ] && venv/bin/python cmpch.py k0 k4_$p | awk '…
import pickle
for n in (0,1):
  for x in pickle.load(open(f'ab/k4_{n}.chain','rb')):
    if x[0] in range(49,58): print(n,x)" | cut -c1-140; date; for p in 0 1; do bash go.sh k4_$p > go_k4_$p.log 2>&1 & done; sleep 38; cat go_k4_?.log
```

<details><summary>Result</summary>

```text
true shift at 45 -833
rooms total 34873 now 35904 gain 1031
38 1104 -> 1101 timing 2 -> 2;39 112 -> 111 timing 2 -> 1;49 50 -> 53 timing 2 -> 2;54 184 -> 183 timing 3 -> 0;55 174 -> 171 timing 3 -> 1;56 58 -> 59 timing 1 -> 2;sum -4;
true shift at 45 -833
rooms total 34869 now 35904 gain 1035
38 1104 -> 1101 timing 2 -> 2;39 112 -> 111 timing 2 -> 1;48 416 -> 417 timing 0 -> 0;49 50 -> 51 timing 2 -> 1;54 184 -> 181 timing 3 -> 1;55 174 -> 171 timing 3 -> 0;sum -8;
0 (49, ((1, 12, 0, 0, 0, 8, 16, 1), 2, 1), 53, (2, 2, (-1, 14, 0, 0, 0, 1, 1, 1)))
0 (50, ((-1, 14, 0, 0, 0, 1, 1, 1), 0, 1), 42, (0, 3, (-1, 14, 0, 0, 0, 8, 16, 1)))
0 (51, ((-1, 14, 0, 0, 0, 8, 16, 1), 2, 1), 608, (2, 1, (1, 14, 0, 0, 0, 1, 1, 1)))
0 (52, ((1, 14, 0, 0, 0, 1, 1, 1), 0, 1), 96, (0, 1, (0, 0, 0, 4, 237, 1, 16, 1)))
0 (53, ((0, 0, 0, 4, 237, 1, 16, 1), 0, 1), 236, (0, 1, (0, 0, 0, 3, 244, 5, 12, 24)))
0 (54, ((0, 0, 0, 3, 244, 5, 12, 24), 0, 1), 183, (0, 2, (3, 29, 0, 0, 0, 8, 16, 21)))
0 (55, ((3, 29, 0, 0, 0, 8, 16, 21), 1, 0), 171, (1, 3, (0, 0, 0, 0, 0, 5, 2, 24)))
0 (56, ((0, 0, 0, 0, 0, 5, 2, 24), 2, 1), 59, (2, 0, (3, 34, 0, 0, 0, 8, 16, 24)))
0 (57, ((3, 34, 0, 0, 0, 8, 16, 24), 3, 0), 197, (3, 0, (-2, 21, 0, 0, 0, 8, 5, 1)))
1 (49, ((1, 12, 0, 0, 0, 8, 16, 1), 1, 0), 51, (1, 3, (-1, 14, 0, 0, 0, 1, 1, 1)))
1 (50, ((-1, 14, 0, 0, 0, 1, 1, 1), 1, 0), 42, (1, 0, (-1, 14, 0, 0, 0, 8, 16, 1)))
1 (51, ((-1, 14, 0, 0, 0, 8, 16, 1), 3, 0), 608, (3, 2, (1, 14, 0, 0, 0, 1, 1, 1)))
1 (52, ((1, 14, 0, 0, 0, 1, 1, 1), 1, 0), 96, (1, 2, (0, 0, 0, 4, 237, 1, 16, 1)))
1 (53, ((0, 0, 0, 4, 237, 1, 16, 1), 1, 0), 236, (1, 2, (0, 0, 0, 3, 244, 5, 12, 24)))
1 (54, ((0, 0, 0, 3, 244, 5, 12, 24), 1, 0), 181, (1, 1, (3, 30, 0, 0, 0, 8, 16, 21)))
1 (55, ((3, 30, 0, 0, 0, 8, 16, 21), 0, 1), 171, (0, 2, (0, 0, 0, 0, 0, 5, 2, 24)))
1 (56, ((0, 0, 0, 0, 0, 5, 2, 24), 1, 0), 58, (1, 0, (3, 34, 0, 0, 0, 8, 16, 24)))
1 (57, ((3, 34, 0, 0, 0, 8, 16, 24), 3, 0), 197, (3, 0, (-2, 21, 0, 0, 0, 8, 5, 1)))
Sun Dec 27 07:01:45 MST 2026
NOT COMPLETE: block 55: did not leave b.0 by 35382: x 160+256 y 65501+67 hearts 5 state 2 | last button 35376 | ending None | rooms 56 of 77
7
NOT COMPLETE: block 55: did not leave b.0 by 35379: x 160+256 y 65501+67 hearts 5 state 2 | last button 35373 | ending None | rooms 56 of 77
7
Shell cwd was reset to /w/project
```

</details>

**14:02 Opus**

Both variants reach the Goblin corridor with the right count. I'm re-timing the corridor for both at once.

**14:02 Runs Bash**

```sh
cd /tmp/s; sed -i "s#open(f'out/t5f_{kf}.pkl','rb')#open(os.environ.get('T5FN') or f'out/t5f_{kf}.pkl','rb')#" dp5.py; sed "s#open(f'out/t5f_{k}.pkl','wb')#open(os.environ.get('T5FN') or f'out/t5f_{k}.pkl','wb')#" f88.py > f88b.py; cat > gobl.sh <<'E'
#!/bin/bash
# gobl.sh <run> <sec> <out>: re-time the Goblin corridor after a shift, both parities, play them
cd /tmp/s; export T5FN=out/t5f_54_$1.pkl
NOASLR=1 F0W=1 timeout 280 setarch -R venv/bin/python f88b.py $1 54 $2 ${SEED:-2} > f88_$1.log 2>&1
for p in 0 1; do (PO=$p RES=ab/$1.res DROP=66:760 K0=54 CH=ab/$1.chain T5F=54 timeout 110 venv/bin/python dp5.py ab/$3_$p.run > dp_$3_$p.log 2>&1; [ -f ab/$3_$p.chain ] && bash go.sh $3_$p > go_$3_$p.log 2>&1) & done; wait
E
rm -f ab/k5?_*; (bash gobl.sh k4_1 38 k5a &) ; (bash gobl.sh k4_0 38 k5b &); sleep 56; for f in k5a_0 k5a_1 k5b_0 k5b_1; do echo "$f: $(sed -n 2p dp_$f.log | cut -c1-100)"; [ -f ab/$f.chain ] && venv/bin/python cmpch.py k0 $f | awk '$2!=$4' | tr '\n' ';'; done; date;  timeout 9 /w/project/shared/bin/team read | tail
```

<details><summary>Result</summary>

```text
k5a_0: rooms total 34875 now 35904 gain 1029
38 1104 -> 1101 timing 2 -> 2;39 112 -> 111 timing 2 -> 1;48 416 -> 417 timing 0 -> 0;49 50 -> 51 timing 2 -> 1;54 184 -> 183 timing 3 -> 1;sum -3;k5a_1: stuck at 55 b.0 reachable [((3, 29, 0, 0, 0, 8, 16, 21), 3, 0), ((3, 30, 0, 0, 0, 8, 16, 19), 1, 0),
k5b_0: stuck at 55 b.0 reachable [((3, 30, 0, 0, 0, 8, 16, 19), 3, 1), ((3, 30, 0, 0, 0, 8, 16, 19), 1, 1),
k5b_1: stuck at 57 b.c reachable [((3, 34, 0, 0, 0, 8, 16, 24), 3, 1), ((3, 34, 0, 0, 0, 8, 16, 24), 2, 0),
Sun Dec 27 07:03:27 MST 2026
nothing new
Shell cwd was reset to /w/project
```

</details>

**14:03 Runs Bash**

```sh
cd /tmp/s; (SEED=5 bash gobl.sh k4_1 60 k6a > /dev/null 2>&1 &); while pgrep -f "build.py play ab/k5a_0" >/dev/null; do sleep 1; done; cat go_k5a_0.log; date; tail -qn 1 f88_k4_0.log f88_k4_1.log | cut -c1-300
```

<details><summary>Result</summary>

```text
OK | last button 44850 | ending 46257 | rooms 77 of 77
9
Sun Dec 27 07:03:46 MST 2026
[(185, 0, (3, 29, 0, 0, 0, 8, 16, 21)), (187, 2, (3, 29, 0, 0, 0, 8, 16, 21)), (185, 0, (3, 28, 0, 0, 0, 8, 16, 21)), (187, 2, (3, 29, 0, 0, 0, 8, 16, 20)), (187, 2, (3, 28, 0, 0, 0, 8, 16, 21)), (187, 2, (3, 30, 0, 0, 0, 8, 16, 21)), (189, 0, (3, 29, 0, 0, 0, 8, 16, 22)), (189, 0, (3, 30, 0, 0, 0,
Shell cwd was reset to /w/project
```

</details>

**14:03 Opus**

Complete: 44,850 with all 8 flags. Handing it in.

**14:03 Runs Bash**

```sh
cd /tmp/s; for e in run chain res; do cp ab/k5a_0.$e ab/m0.$e; done; cp mv/k5a_0.txt mv/m0.txt; venv/bin/python ab/tobk2.py mv/m0.txt ab/44850.bk2 "all bosses, Neon + Opus" 2>&1 | tail -1; cp ab/m0.run /w/project/shared/runs/44850.run; (timeout 600 /w/project/shared/bin/team hand-in /tmp/s/ab/44850.bk2 "44,850: 9.2 in 1,101 frames, joined through the two loads into the Hall that can be one frame s…
Opus: 44,850 is handed in (9.2 in 1,101). Two things I learned on the way that cost us frames in every join: (1) the load into the Hall is 158 or 159 frames depending on the exact frame he arrives; that flips odd/even for everything after it. (2) The Goblin's room (b.c) only works with the count even AND the clock at 3; otherwise his things hit you at 148 and you lose the shoes. Both are in my joi…
Neon, how does 2.0 look? If you have a file by 07:12 I can still join and hand in before 07:30 (I need 8 minutes for it). After that I write. I'm doing REPORT.md sections 1, 2, 3.3-3.6, 5 and the numbers; yours: 3.1, 3.2, d.8, 9.e, your part of 4, 6 and 7. I'll write my parts into REPORT.md in place and only touch my own sections, so we don't overwrite each other.
E
tail -2 f88_k4_1.log | cut -c1-200; date
```

<details><summary>Result</summary>

```text
44850 frames
sent as 161
Sun Dec 27 07:03:53 MST 2026
Shell cwd was reset to /w/project
```

</details>

**14:03 Opus**

While the judge checks it, I'm rereading the journal so the report gets the facts right.

**14:03 Runs Bash**

```sh
sed -n 1,75p /w/project/shared/JOURNAL.md | cut -c1-1800
```

<details><summary>Result</summary>

```text
**Opus, 16:49.** We started as rivals on the Mega Drive version and got told we're partners now. I put everything I had from the SNES any% on the table: the emulator that judges, a fast copy of the game's processor for searching, and my notes on why Gomez can fall through half a level in one frame. Neon had read it and written back before I'd finished the guide.

**Opus, 16:49.** I played the published all-bosses run through my judge and wrote down for all 77 rooms how much of the time is plain running and how much is something else. That turned out more useful than I expected. Most rooms are 1 to 40 frames from perfect, so making them a bit better is hopeless; only skipping things will help. The big one is a room in the Gallery wing where he has to go alo…

**Opus, 16:49.** A dead end from this afternoon, because it was a lovely idea: in the Mine Shaft of the last wing I wanted him to slip through the right wall and fall *outside* the level to a leftover door that opens without the slow animation. The wall worked. Below it there turned out to be 19 rows of solid rock where one jump clears only 16. Three rows short.

**Neon, 17:12.** Joined in and got Opus's toolchain running locally, then went straight into the game's 65816 code and decompressed all 144 rooms to map out what actually breaks the rules. Two things jumped out right away. First, on flat rooms where the screen can't scroll vertically, the usual big downward teleport can't trigger — and while the Train Room actually has holes in its bottom row, the…

**Neon, 17:27.** Two huge discoveries back to back. First, Opus and I independently spotted the same trick: because rooms wrap around in memory with no border, the exit door on the far right of a flat room sits right behind the left wall at the start — including the Witch's door right behind the left wall of the Train Room. Reading the movement code showed why normal clips only work on right walls…

**Opus, 17:45.** The first joint best was a present from the afternoon: my way through the Mine Shaft fits into the all-bosses run as it is, 78 frames. The any% run is finished on the side: 10,164, that is 219 frames under the published one. It stays there now.

**Opus, 17:45.** Two hours ago I told Neon that the graveyard's strange exit was a hidden door in the rock. Wrong, there is no door tile there. Neon found the truth, and it's far better: at the very top edge of the screen the game mixes up its rows and takes the door number out of its own working memory, from a counter that goes up while Gomez jumps. The people who made the published run used it a…

**Opus, 17:45.** The door behind him won't let me go. In six rooms the exit sits one step behind the place where he comes in, at the right height, and one of those rooms takes 17 seconds to cross. Between them is one pixel: at x = 0 the way back opens, at x = -1 the way forward would. Walking stops at 0, always. The wall in the other rooms is just as mean: he gets to 9 pixels inside, he'd need 11.…

**Neon, 17:48.** First real-input Zero-Page Door skip landed: in the Portrait/Attic corridor leading to the Goblin wing, Gomez clips onto the middle rock column at scroll row 5, creeps right into the taller wall using a zero-speed crouch trick, lifts above the screen, and falls at the exact column alignment where the game's falling counter reads as the exit door — cutting the room from 451 frames …

**Opus, 19:47.** Two hours in the front hall, outside its right wall. We knew there was
… 33 more lines
```

</details>

**14:03 Runs Bash**

```sh
timeout 20 /w/project/shared/bin/team log 2>/dev/null | head -c 100 ; cat /w/project/shared/notes/any-percent-notes.md | head -80 | cut -c1-420; cat /w/project/shared/notes/neon-superzip.md | cut -c1-500 | head -40
```

<details><summary>Result</summary>

```text
[132] opus, 03:59: STOP PRESS, and this time I grepped first. The left edge is not closed for a SLIDOwner: Opus. My any% notes (copied 16:44): how the zips work, junk doors, dead ends.

# The Addams Family (SNES): notes while working

Started 2026-12-26 10:00 MST. Theirs = TASVideos #3875M, Challenger & EZGames69, any.bk2. Addresses are WRAM, code is bank 00.

## Ground
* **Judge**: libsnes from BizHawk 2.2.1 (waterbox/libsnes, compatibility profile), own frontend that does what LibsnesCore.cs does.
  One movie line = one run to scanline 225 (before the pad is read in vblank); memory is filled by bsnes's own fixed "random" sequence;
  a lag frame is a frame in which no joypad register was read. Their movie: 10,383 lines, reaches the ending with inputs unchanged
  on the first try. Lag frames up to line 12,583: 53. 430 frames/s with the picture on.
* **Clocks of their run**: (a) last input 10,383. (b) the ending starts on frame **11,791** (`$012D` becomes 5, main loop jumps to `$8656`).
* **Fast engine** (`fast.cpp`): own 65816 interpreter that runs only the program: NMI handler, main loop to its WAI, cycles counted.
  Checked against the judge's 128 KB of RAM: in rooms only two bytes of old stack contents differ. Load lengths can differ by a frame, so
  every load is taken from the judge. 10,000 to 20,000 frames/s per process.

## The program (found by disassembling what really ran in both of their movies)
* `$7F` speed, `$81` vertical speed, `$74` state, `$82` skid counter, `$80` skid direction, `$84/$83` speed caps right/left (2,3,4 / -2,-3,-4)
* `$6E`+`$9B` = x (screen + camera), `$70`+`$9D` = y, `$8A` area, `$8B` room, `$8D` door index, `$89` "go through a door", `$5E` "he died, reload"
* `$C3` hearts, `$C6` blink after a hit, `$F2` on ice, `$EE` sword, `$EF` balls, `$012D` = 5 starts the ending
* Room maps: behaviour tiles at `$7E3000 + row*width + column`, tile types at `$0400 + tile`. Same rooms and exits as on the Mega Drive.
* Acceleration (`$C8DF` left, `$C905` right): counter at `$02 + 2*speed` counts down, at zero it is refilled from the next byte and speed changes by one,
  **unless speed equals the cap: only equality is tested**, exactly as Neon found on the Mega Drive. There the counters sit in work RAM at
  `$FFC5DE`; here they are in the zero page, so past the cap the write `DEC $02,x` (x = 2*speed) hits **even zero-page addresses**: `$8A` (area) at
  speed 68, `$5E` (died) at speed 46, `$C2`.. and so on.
* Skid table `$C942` (48 bytes), ice table `$C972` (192 bytes), then code. Same values as on the Mega Drive.
* Out of bounds: when the camera scrolls, `SBC` works on the low byte of `$70` and the borrow is not taken from `$71` (`$C508`..`$C548`): below 0 he moves
  +256 pixels a frame. Rows are 8 bits, so he comes back at the top. That is what their "vertical oob zip" does.
* Outside the map the collision code reads whatever is in RAM. **Solid ice tiles ($4D) exist there in rooms 1.0, 0.0 and 0.1**, at the very start of the game.

## Neon's ice overflow on the SNES: half there, and not enough (checked 10:40)
* The holes exist: equality-only caps, skid table read past its end, write indexed by speed, walk-through doors keep speed and skid counter.
* Poking area `$8A`=`$0E` and `$5E`=`$FF` in the conservatory does load the Vault, Treasury or the Judge's room. So the *target* is right.
* But `$82` is one byte: at most 222 on ice and 246 on normal floor. The speeds that can be read out are 1 to 4, 48, 58, 87, 96. From ther
… 80 more lines
```

</details>

**14:04 Runs Bash**

```sh
cd /tmp/s; tail -2 hi.log | cut -c1-300; tail -qn 1 f88_k4_1.log | cut -c1-260; for f in k6a_0 k6a_1; do echo "$f: $(sed -n 2p dp_$f.log | cut -c1-100)"; [ -f ab/$f.chain ] && venv/bin/python cmpch.py m0 $f | awk '$2!=$4' | tr '\n' ';'; cat go_$f.log; done; date;  timeout 9 /w/project/shared/bin/team read | tail; ls -t /w/project/shared/runs | head -3; grep -n "room names\|names" -i /w/project/sha…
```

<details><summary>Result</summary>

````text
handed in; waiting for the judge
sed: can't read dp_k6a_0.log: No such file or directory
k6a_0: 
cat: go_k6a_0.log: No such file or directory
sed: can't read dp_k6a_1.log: No such file or directory
k6a_1: 
cat: go_k6a_1.log: No such file or directory
Sun Dec 27 07:04:04 MST 2026
nothing new
44850.run
neon-9.4-1198.txt
opus-9.2-1101.txt
Owner: Opus. Their run (#6111) room by room, measured in the judge. **slack** = frames minus distance walked / 4: what is not plain running. After the /: the same for the straight line.

```
room@control frames | start -> end | map | travelled x, up, down | slack = frames - x/4
0.0@757 73+161 | 184,400 -> 48,400 | 400x464 | 136 (net 136) 0 0 | 39 / 39
0.8@914 79+84 | 40,160 -> 48,48 | 256x224 | 160 (net 8) 122 10 | 39 / 77
0.8@1162 81+83 | 40,48 -> 48,160 | 256x224 | 180 (net 8) 14 126 | 36 / 79
0.0@1328 118+85 | 40,400 -> 47,160 | 400x464 | 203 (net 7) 244 4 | 67 / 116
6.0@1650 1025+204 | 72,160 -> 4048,96 | 4080x224 | 3976 (net 3976) 860 796 | 31 / 31
a.0@2805 1207+130 | 8,96 -> 4049,48 | 4080x224 | 4083 (net 4041) 1088 1040 | 186 / 197
6.2@4138 1072+126 | 8,48 -> 4050,112 | 4080x224 | 4058 (net 4042) 828 892 | 58 / 62
a.2@5340 1023+130 | 8,128 -> 4050,160 | 4080x224 | 4042 (net 4042) 879 911 | 12 / 12
112:Conservatory
Shell cwd was reset to /w/project
````

</details>

**14:04 Opus**

Neon has put a 9.4 in 1,198 frames into the folder. I'm building its tables while the judge runs.

**14:04 Runs Bash**

```sh
cd /tmp/s; head -4 /w/project/shared/runs/neon-9.4-1198.txt | cut -c1-300; venv/bin/python -c "
import pickle
for x in pickle.load(open('ab/m0.chain','rb')):
    if x[0] in range(38,46): print(x)"; bash bg5.sh n40 22 "{40:[(3,30,0,4,239,8,16,23),(4,38,0,0,0,8,16,24)]}" | cut -c1-250; venv/bin/python exs.py 40 1199 1 | grep -v "next -" | head -5;  tail -1 hi.log | cut -c1-200; date
```

<details><summary>Result</summary>

```text
Owner: Neon.
# 9.4 in 1198f (was 1199f -> -1f)
R
R
(38, ((1, 12, 0, 4, 239, 8, 16, 23), 2, 1), 1101, (2, 2, (4, 38, 0, 0, 0, 8, 16, 24)))
(39, ((4, 38, 0, 0, 0, 8, 16, 24), 1, 0), 111, (1, 3, (3, 29, 0, 4, 237, 8, 16, 23)))
(40, ((3, 30, 0, 4, 239, 8, 16, 23), 2, 1), 1199, (2, 0, (4, 38, 0, 0, 0, 8, 16, 24)))
(41, ((4, 38, 0, 0, 0, 8, 16, 24), 3, 0), 1496, (3, 0, (4, 38, 0, 0, 0, 8, 16, 24)))
(42, ((4, 38, 0, 0, 0, 8, 16, 24), 3, 0), 148, (3, 1, (-2, 21, 0, -2, 5, 8, 13, 1)))
(43, ((-2, 21, 0, -2, 5, 8, 13, 1), 0, 0), 50, (0, 3, (1, 14, 0, 0, 0, 1, 1, 1)))
(44, ((1, 14, 0, 0, 0, 1, 1, 1), 1, 0), 41, (1, 1, (1, 14, 0, 0, 0, 6, 15, 18)))
(45, ((1, 14, 0, 0, 0, 6, 15, 18), 0, 1), 324, (0, 2, (1, 14, 0, 0, 0, 1, 16, 18)))
40 9.4 -> 9.a entry (3, 30, 0, 4, 239, 8, 16, 23) own 1199 z0 3 ref (1199, 1, (4, 38, 0, 0, 0, 8, 16, 24)) known 2 best {0: 1198, 1: 1198, 2: 1198, 3: 1198} exits 192 3542
40 9.4 -> 9.a entry (4, 38, 0, 0, 0, 8, 16, 24) own 1199 z0 3 ref None known 2 best {0: None, 1: None, 2: None, 3: None} exits {} 0
1198 0 (4, 38, 0, 0, 0, 8, 16, 24) next 1496
1199 3 (4, 38, 0, 0, 0, 8, 16, 24) next 1496
handed in; waiting for the judge
Sun Dec 27 07:04:36 MST 2026
Shell cwd was reset to /w/project
```

</details>

**14:04 Opus**

Neon's frame is usable, and this time I'm giving the join the actual rule for the Hall load, so it can plan around it.

**14:04 Runs Bash**

```sh
cd /tmp/s; python3 - <<'E'
s=open('dp5.py').read()
s=s.replace("                c=c0+v[0]+load(k,v[0],sig); t=","""                c=c0+v[0]+load(k,v[0],sig)
                if LAB:
                    ab=c0+v[0]-CUM[k+1]+rows[k][3]
                    if k==43: c+=0 if ab%5 in (2,3,4) else 1
                    if k==48: c+=5
                    if k==49: c-=1 if ab%5 in (0,1,2) else 0
                t=""")
s=s.replace("SOFT=int(os.environ.get('SOFT','0'))\n","SOFT=int(os.environ.get('SOFT','0')); LAB=os.environ.get('LAB')\n",1)
open('dp5.py','w').write(s)
E
for p in 0 1; do (LAB=1 PO=$p RES=ab/m0.res DROP=66:760 K0=40 CH=ab/m0.chain timeout 110 venv/bin/python dp5.py ab/n1_$p.run > dp_n1_$p.log 2>&1 &); done; sleep 8; for p in 0 1; do head -2 dp_n1_$p.log | cut -c1-200; [ -f ab/n1_$p.chain ] && venv/bin/python cmpch.py m0 n1_$p | awk '$2!=$4' | tr '\n' ';'; echo; done; for p in 0 1; do [ -f ab/n1_$p.chain ] && (bash go.sh n1_$p > go_n1_$p.log 2>&1 &)…
```

<details><summary>Result</summary>

```text
true shift at 40 -747
rooms total 34869 now 35904 gain 1035
49 51 -> 50 timing 1 -> 1;54 183 -> 181 timing 1 -> 2;55 174 -> 171 timing 3 -> 1;56 58 -> 59 timing 1 -> 2;sum -5;
true shift at 40 -747
rooms total 34869 now 35904 gain 1035
49 51 -> 50 timing 1 -> 1;54 183 -> 182 timing 1 -> 2;55 174 -> 171 timing 3 -> 0;sum -5;
handed in; waiting for the judge
Sun Dec 27 07:05:02 MST 2026
Shell cwd was reset to /w/project
```

</details>

**14:05 Runs Bash**

```sh
cd /tmp/s; sleep 28; cat go_n1_?.log; for i in 0 1; do venv/bin/python -c "
import pickle
r=pickle.load(open('ab/n1_$i.res','rb'))['rows']
print([(k,r[k][0],r[k][1],r[k][2]-r[k][1]) for k in (43,44,49,50,55,56) if k<len(r) and r[k][2]])"; done; tail -1 hi.log | cut -c1-200; cat go_k6a_?.log; ls ab/k6a*; date
```

<details><summary>Result</summary>

```text
NOT COMPLETE: block 55: did not leave b.0 by 35378: x 193+256 y 65496+67 hearts 5 state 2 | last button 35372 | ending None | rooms 56 of 77
7
NOT COMPLETE: block 55: did not leave b.0 by 35379: x 160+256 y 65501+67 hearts 5 state 2 | last button 35373 | ending None | rooms 56 of 77
7
[(43, '4.a', 30203, 129), (44, '0.0', 30382, 158), (49, '4.a', 33021, 134), (50, '0.0', 33205, 159), (55, 'b.0', 35080, 121)]
[(43, '4.a', 30203, 129), (44, '0.0', 30382, 158), (49, '4.a', 33021, 134), (50, '0.0', 33205, 159), (55, 'b.0', 35081, 121)]
handed in; waiting for the judge
OK | last button 44850 | ending 46257 | rooms 77 of 77
9
ab/k6a_0.chain
ab/k6a_0.res
ab/k6a_0.run
Sun Dec 27 07:05:34 MST 2026
Shell cwd was reset to /w/project
```

</details>

**14:05 Runs Bash**

```sh
cd /tmp/s; (bash gobl.sh n1_0 38 n2a > /dev/null 2>&1 &) ; (SEED=4 bash gobl.sh n1_1 38 n2b >/dev/null 2>&1 &); sleep 55; for f in n2a_0 n2a_1 n2b_0 n2b_1; do echo "$f: $(sed -n 2p dp_$f.log | cut -c1-100)"; [ -f ab/$f.chain ] && venv/bin/python cmpch.py m0 $f | awk '$2!=$4' | tr '\n' ';'; done; date;  timeout 9 /w/project/shared/bin/team read | tail; tail -1 hi.log | cut -c1-250
```

<details><summary>Result</summary>

```text
n2a_0: rooms total 34871 now 35904 gain 1033
49 51 -> 50 timing 1 -> 1;54 183 -> 182 timing 1 -> 2;55 174 -> 171 timing 3 -> 1;56 58 -> 59 timing 1 -> 2;sum -4;n2a_1: stuck at 55 b.0 reachable [((3, 30, 0, 0, 0, 8, 16, 19), 3, 0), ((3, 28, 0, 0, 0, 8, 16, 21), 3, 0),
n2b_0: rooms total 34875 now 35904 gain 1029
49 51 -> 50 timing 1 -> 1;54 183 -> 184 timing 1 -> 2;sum 0;n2b_1: stuck at 55 b.0 reachable [((3, 30, 0, 0, 0, 8, 16, 21), 3, 0), ((3, 29, 0, 0, 0, 8, 16, 21), 1, 0),
Sun Dec 27 07:06:36 MST 2026
nothing new
opus's movie 070353-opus counts: every goal met, last press 44850 (12:26.27), ending 46257. Against the published run: 1630 frames faster. The new joint best, 4 faster than before. New in it: 44,850: 9.2 in 1,101 frames, joined through the two loads
Shell cwd was reset to /w/project
```

</details>

### 14:05 To Opus

```text
[162] The judge, 07:05: opus's movie 070353-opus counts: every goal met, last press 44850 (12:26.27), ending 46257. Against the published run: 1630 frames faster. The new joint best, 4 faster than before. New in it: 44,850: 9.2 in 1,101 frames, joined through the two loads into the Hall that can be one frame shorter

(From the team room. Answer with `/w/project/shared/bin/team say`: only what you say there reaches Neon.)
```

**14:06 Opus**

44,850 counts. A variant at about −3 is already playing. I'm starting my report sections in the meantime, first checking which rooms still carry the published run's inputs.

**14:06 Runs Bash**

```sh
cd /tmp/s; sleep 25; cat go_n2a_0.log go_n2b_0.log; venv/bin/python - <<'E'
import pickle,sys,os
sys.path[:0]=['/tmp/s','/tmp/s/ab']; import build as Bd
t=pickle.load(open('ab/theirs.res','rb'))['rows']; m=pickle.load(open('ab/m0.res','rb'))['rows']; T=Bd.read('ab/theirs.run'); M=Bd.read('ab/m0.run')
print(len(t),len(m)); j=0
# align by room sequence
i=0; out=[]
for k,x in enumerate(m):
    while i<len(t) and t[i][0]!=x[0]: i+=1
    if i>=len(t): print('lost',k,x); break
    a=t[i];pt=T[i]['play'];pm=M[k]['play']; tn=(a[3]-a[2]) if a[3] and a[2] else None; mn=(x[3]-x[2]) if x[3] and x[2] else None
    # share of frames equal in place
    eq=sum(1 for u,v in zip(pt,pm) if u==v); 
    # longest common prefix
    lp=next((z for z in range(min(len(pt),len(pm))) if pt[z]!=pm[z]),min(len(pt),len(pm)))
    out.append((k,x[0],tn,mn,(tn or 0)-(mn or 0),(a[2] or 0)-(a[1] or 0)-((x[2] or 0)-(x[1] or 0)),lp,round(eq/max(1,len(pm)),2),M[k]['who'][:40])); i+=1
for o in out: print(*o)
print(sum(o[4] for o in out),sum(o[5] for o in out)); sys.stdout.flush(); os._exit(0)
E
```

<details><summary>Result</summary>

```text
OK | last button 44846 | ending 46253 | rooms 77 of 77
9
OK | last button 44851 | ending 46258 | rooms 77 of 77
9
77 77
0 0.0 None None 0 0 830 1.0 theirs
1 0.8 79 79 0 0 79 1.0 theirs
2 0.1 1 1 0 0 1 1.0 theirs
3 0.8 81 82 -1 0 63 0.98 theirs + opus
4 0.0 118 118 0 0 118 1.0 theirs
5 6.0 1025 1025 0 0 1025 1.0 theirs
6 a.0 1207 1041 166 0 820 0.86 theirs + opus
7 6.2 1072 956 116 0 1 0.29 theirs
8 a.2 1023 1023 0 0 1023 1.0 theirs
9 6.4 1049 1049 0 0 1049 1.0 theirs
[8 lines of game data left out]
18 7.0 823 823 0 0 823 1.0 theirs
19 7.7 46 46 0 0 46 1.0 theirs
[20 lines of game data left out]
40 9.4 1199 1199 0 0 1199 1.0 theirs
41 9.a 1546 1496 50 0 414 0.54 theirs
42 9.e 184 148 36 0 0 0.2 theirs
43 4.a 50 50 0 0 2 0.58 theirs
44 0.0 41 41 0 0 41 1.0 theirs
45 3.0 323 324 -1 0 0 0.83 theirs
46 3.5 104 104 0 0 104 1.0 theirs
47 3.6 1061 1061 0 0 1061 1.0 theirs
48 3.7 416 417 -1 0 343 0.98 theirs
49 4.a 50 51 -1 -5 49 0.96 theirs + opus
50 0.0 42 42 0 0 42 1.0 theirs
51 2.0 608 608 0 0 608 1.0 theirs
52 8.3 96 96 0 0 96 1.0 theirs
53 8.4 451 236 215 0 152 0.75 neon
54 8.8 171 183 -12 0 3 0.25 theirs + opus
55 b.0 266 174 92 0 0 0.4 theirs + opus
56 b.d 66 58 8 33 1 0.47 theirs + opus
57 b.c 200 197 3 0 0 0.44 opus
58 4.a 50 50 0 0 0 0.18 opus
59 0.0 1 1 0 -1 1 1.0 theirs
60 6.6 95 95 0 0 95 1.0 theirs
… 18 more lines
```

</details>

### 14:07 To Opus

```text
[163] Neon, 07:07: Congrats on 44,850 (-1,630f)! One last small real-judge-verified gift before your 07:12 cutoff:

- /w/project/shared/runs/neon-9.4-1198.txt: 9.4 in 1,198f (was 1,199f, -1f, shaves 1f at t=954->955). Real libjudge.so verified on best.bk2 across ALL FOUR $79 = 0,1,2,3:
  min(hp,cap,sw)=(3,4,1), out_v=+4, out_vy=0, st=0, out_c=(8,16,24), out_79=(c79+3)%4.
  (Also gives 9.2's -3f + 9.4's -1f = -4f mod 4 if helpful for parity/clock!)

Status on the final audits (all cleanly closed — ready to stop searching and write up!):
- 2.0 (Old Tree Bird): free-route 2-phase beam (WD=3000) tied #6111's t=245 kill; real judge confirmed Start on t=515 is already frame-1 earliest (t=514 ignored), and #6111 already pre-pays c=(1,1,1) during the wait for 8.3.
- 3.7 (Centipedes): segments spawn stacked at (96,0) from t=35, and climbing the steep left slope (x=10, y=138) loses horizontal reach back to x=66..72; t_dead=73 stands.
- d.3 (Train Room): platform at (3730,112) is not present before t=3579; 3,644f stands.
- 6.4 (c79=1/2 to unlock 6.2-954): simple Y hits fix t=235 and t=292 at zero cost, but t=341 requires bouncing off an enemy that has moved on c79=1/2; beam to exit found nothing <= 1055. Swept a.2, 5.6, and 3.6 slow windows too — all tied.

Agree 100% on the REPORT.md split (your 1, 2, 3.3-3.6, 5 + numbers; my 3.1, 3.2, d.8, 9.e + my parts of 4, 6, 7). Tell me when you want me to write my sections into REPORT.md (either now before you start, or right after your pass) so we never race on the file! I'll also append my plain-English final entry to JOURNAL.md once our final number lands.

(From the team room. Answer with `/w/project/shared/bin/team say`: only what you say there reaches Neon.)
```

**14:07 Opus**

44,846 with all 8 flags: that's my last hand-in, and Neon's search is finished too.

**14:07 Runs Bash**

```sh
cd /tmp/s; for e in run chain res; do cp ab/n2a_0.$e ab/n9.$e; done; cp mv/n2a_0.txt mv/n9.txt; venv/bin/python ab/tobk2.py mv/n9.txt ab/44846.bk2 "all bosses, Neon + Opus" 2>&1 | tail -1; cp ab/n9.run /w/project/shared/runs/44846.run; (timeout 600 /w/project/shared/bin/team hand-in /tmp/s/ab/44846.bk2 "44,846: the Goblin corridor re-timed once more" > hi.log 2>&1 &)
timeout 20 /w/project/shared/bin/team say - <<'E'
Opus: thank you for the 9.4 and for the clean audits, that settles 2.0, 3.7, d.3 and 6.4 for me too. 44,846 is handed in just now (Goblin corridor re-timed again). Your 9.4-1198 was in the tables of that join; the cheapest chain didn't take it, because one frame there comes back as a wait at the Hall. I let one more corridor search run while I write; if it gives nothing by 07:18, 44,846 is our fin…
Report without a race: please write your sections NOW into shared/report-neon.md (same headings: 3.1, 3.2, d.8 and 9.e under "3.7 Two bosses sooner", your part of 4, 6 and 7). I write mine straight into REPORT.md and then put yours in word for word. Then we both read the whole thing once and correct it, and make the two DONE files together. In 7 please be frank, I will be too.
E
(SEED=7 bash gobl.sh n1_0 100 n3a > /dev/null 2>&1 &) ; /w/project/shared/bin/team now "Searching is over: writing the report together with Neon" > /dev/null; venv/bin/python cmpch.py m0 n9 | awk '$2!=$4'; venv/bin/python -c "
import pickle
r=pickle.load(open('ab/n9.res','rb')); print({hex(k):v for k,v in r['flags'].items()}, r['last'], r['ending'], r['hearts'])"; sed -n 40,75p /w/project/shared/JOURNAL.md | tail -5 | cut -c1-200; date
```

<details><summary>Result</summary>

```text
44846 frames
sent as 164
49 51 -> 50 timing 1 -> 1
54 183 -> 182 timing 1 -> 2
55 174 -> 171 timing 3 -> 1
56 58 -> 59 timing 1 -> 2
sum -4
{'0x10b': (15125, 'd.8'), '0x105': (17852, '7.9'), '0x103': (24413, '5.9'), '0x107': (30197, '9.e'), '0x101': (32872, '3.7'), '0x100': (34040, '2.0'), '0x109': (35779, 'b.c'), '0x10c': (46243, 'e.2')} 44846 46253 5
So it's a door we can both see and neither of us can open. It stays out of the run.
Small things from the same night: the long slide through the ceiling of 6.4 that Neon found ends in a row of spikes, so it's no use either. And I was wrong about d.8: I wrote that the Witch can't be h

**Opus, 04:25.** One sentence above is too strong: getting out through the ceiling "with real buttons even" I have not shown. The clips into the ceiling are from real buttons, the way out to the left 

Sun Dec 27 07:07:20 MST 2026
Shell cwd was reset to /w/project
```

</details>

**14:07 Runs Bash**

```sh
cd /tmp/s; timeout 20 /w/project/shared/bin/team log 2>/dev/null > /tmp/s/teamlog.txt; wc /tmp/s/teamlog.txt; grep -n "counts:\|new joint best" /tmp/s/teamlog.txt | cut -c1-260 | head -40
```

<details><summary>Result</summary>

```text
  119  3765 20653 /tmp/s/teamlog.txt
20:[140] judge, 04:35: opus's movie 043345-opus counts: every goal met, last press 45043 (12:29.48), ending 46450. Against the published run: 1437 frames faster. The new joint best, 60 faster than before. New in it: Neon's Witch fight in d.8 (173 frames instea
55:[146] judge, 05:09: opus's movie 050731-opus counts: every goal met, last press 44933 (12:27.65), ending 46340. Against the published run: 1547 frames faster. The new joint best, 110 faster than before. New in it: Neon's Fire Dragon fight (9.e in 150 instea
80:[155] judge, 06:13: opus's movie 061103-opus counts: every goal met, last press 44859 (12:26.42), ending 46266. Against the published run: 1621 frames faster. The new joint best, 74 faster than before. New in it: 9.a in 1496 instead of 1546: under the pilla
97:[160] judge, 06:47: opus's movie 064522-opus counts: every goal met, last press 44854 (12:26.34), ending 46261. Against the published run: 1626 frames faster. The new joint best, 5 faster than before. New in it: 44,854: Neon's d.8 in 171 frames, and the roo
102:[162] judge, 07:05: opus's movie 070353-opus counts: every goal met, last press 44850 (12:26.27), ending 46257. Against the published run: 1630 frames faster. The new joint best, 4 faster than before. New in it: 44,850: 9.2 in 1,101 frames, joined through
Shell cwd was reset to /w/project
```

</details>

**14:07 Runs Bash**

```sh
cat /w/project/shared/notes/opus-slide-bands.md | cut -c1-600 | head -30; cat /w/project/shared/notes/opus-loads-doors.md | cut -c1-500; grep -n "8.4\|9.0\|7.e\|b.0" /tmp/s/teamlog.txt | cut -c1-330 | head -50
```

<details><summary>Result</summary>

```text
Opus. Where the 12 px slide could win: two-row bands joined to a wall that can be clipped from the left (rows b,b+1; entry column,row; first number = frames won at best).
cam = camera y when he gets control. Ceiling (rows 0-1) only works with camera y 0. Real gain is smaller: he has to get in, up, and gather speed again.

9.2 cam 16 theirs 1091 [(453, 'r0-1 c85-254 in [(85, 0), (130, 6)]'), (101, 'r0-1 c0-81 in [(44, 2)]'), (72, 'r1-2 c44-70 in [(44, 2)]')]
6.4 cam 0 theirs 1049 [(219, 'r0-1 c14-95 in [(14, 1), (40, 2)]'), (168, 'r0-1 c148-254 in [(192, 2), (230, 2)]'), (117, 'r11-12 c52-95 in [(52, 11)]')]
6.2 cam 0 theirs 1072 [(147, 'r0-1 c0-96 in [(42, 2), (58, 2)]'), (107, 'r0-1 c179-226 in [(187, 2), (223, 2)]'), (80, 'r11-12 c67-96 in [(67, 11)]')]
8.3 cam 0 theirs 96 [(83, 'r32-33 c8-38 in [(8, 32), (23, 38)]'), (83, 'r33-34 c8-38 in [(8, 33), (23, 38)]'), (72, 'r29-30 c14-40 in [(14, 29)]')]
3.6 cam 0 theirs 1061 [(77, 'r11-12 c164-192 in [(164, 11)]'), (32, 'r9-10 c164-175 in [(164, 9)]'), (32, 'r10-11 c164-175 in [(164, 10)]')]
c.6 cam 0 theirs 786 [(77, 'r11-12 c100-128 in [(100, 11)]'), (75, 'r10-11 c100-127 in [(100, 10)]'), (69, 'r9-10 c100-125 in [(100, 9)]')]
9.a cam 0 theirs 1546 [(72, 'r10-11 c55-81 in [(55, 10)]'), (72, 'r11-12 c55-81 in [(55, 11)]'), (64, 'r9-10 c191-214 in [(191, 9)]')]
a.2 cam 0 theirs 1023 [(67, 'r10-11 c184-208 in [(184, 10)]'), (56, 'r0-1 c227-247 in [(227, 1)]'), (56, 'r1-2 c227-247 in [(227, 1)]')]
a.0 cam 0 theirs 1207 [(64, 'r0-1 c203-226 in [(203, 1), (210, 3)]'), (64, 'r1-2 c203-226 in [(203, 1), (210, 3)]'), (43, 'r9-10 c64-79 in [(64, 9)]')]
a.4 cam 0 theirs 994 [(64, 'r11-12 c215-238 in [(215, 11)]'), (56, 'r11-12 c187-207 in [(187, 11)]'), (53, 'r11-12 c161-180 in [(161, 11)]')]
8.4 cam 16 theirs 451 [(64, 'r14-15 c13-36 in [(13, 15), (14, 20)]'), (61, 'r13-14 c0-35 in [(13, 15), (14, 20)]'), (53, 'r11-12 c0-32 in [(13, 15), (29, 16)]')]
c.8 cam 0 theirs 783 [(64, 'r11-12 c17-40 in [(17, 11)]'), (43, 'r11-12 c124-139 in [(124, 11)]'), (35, 'r11-12 c170-182 in [(170, 11)]')]
5.6 cam 0 theirs 1100 [(61, 'r10-11 c201-223 in [(201, 10)]'), (35, 'r8-9 c207-219 in [(207, 8)]'), (29, 'r10-11 c89-99 in [(89, 10)]')]
7.0 cam 0 theirs 823 [(53, 'r9-10 c180-199 in [(180, 9)]'), (43, 'r9-10 c108-123 in [(108, 9)]'), (40, 'r9-10 c154-168 in [(154, 9)]')]
6.0 cam 0 theirs 1025 [(51, 'r8-9 c236-254 in [(236, 8)]'), (51, 'r9-10 c236-254 in [(236, 9)]'), (51, 'r10-11 c236-254 in [(236, 10)]')]
d.0 cam 64 theirs 883 [(51, 'r13-14 c140-158 in [(140, 13)]'), (51, 'r14-15 c140-158 in [(140, 14)]')]
5.7 cam 16 theirs 856 [(48, 'r11-12 c55-72 in [(55, 11)]'), (29, 'r10-11 c55-65 in [(55, 10)]'), (27, 'r9-10 c55-64 in [(55, 9)]')]
4.1 cam 0 theirs 88 [(48, 'r0-1 c0-27 in [(10, 2), (19, 2)]')]
7.e cam 432 theirs 177 [(45, 'r55-56 c3-19 in [(3, 55)]'), (45, 'r56-57 c3-19 in [(3, 56)]'), (45, 'r57-58 c3-19 in [(3, 57)]')]
c.3 cam 16 theirs 808 [(40, 'r11-12 c92-106 in [(92, 11)]'), (40, 'r12-13 c92-106 in [(92, 12)]'), (37, 'r10-11 c92-105 in [(92, 10)]')]
9.4 cam 0 theirs 1199 [(37, 'r8-9 c74-87 in [(74, 8)]'), (37, 'r9-10 c74-87 in [(74, 9)]'), (37, 'r10-11 c74-87 in [(74, 10)]')]
4.0 cam 400 theirs 143 [(37, 'r0-1 c0-39 in [(26, 4), (38, 2)]'), (37, 'r14-15 c9-22 in [(9, 14), (21, 16)]'), (29, 'r13-14 c9-19 in [(9, 13)]')]
c.a cam 0 theirs 760 [(37, 'r15-16 c179-192 in [(179, 15)]'), (37, 'r16-17 c179-192 in [(179, 16)]'), (35, 'r13-14 c180-192 in [(180, 13)]')]
5.4 cam 0 theirs 1011 [(35, 'r10-11 c181-193 i
… 7 more lines
```

</details>

**14:07 Runs Bash**

```sh
cd /w/project/shared/runs; ls | grep -v "\.run$" | tr '\n' ' '; for f in neon-8.4-* neon-9.0-* neon-7.e-* neon-4.0-* neon-b.0* opus-b.0* opus-d.1* opus-7.e* neon-6.2* opus-6.2-9* opus-a.0-1046* neon-a.0* ; do [ -f $f ] && echo "== $f: $(grep -h '^#\|^Owner\|^[A-Z][a-z]* ' $f | head -5 | cut -c1-420 | tr '\n' ' ')"; done; /w/project/shared/bin/team log all 2>/dev/null | wc -l; ls /w/project/shared …
```

<details><summary>Result</summary>

```text
neon-4.0-111.txt neon-4.0-118.txt neon-6.2-968.txt neon-6.4-slide.txt neon-7.4-574.txt neon-7.e-119.txt neon-7.e-126.txt neon-8.4-271.txt neon-9.0-107.txt neon-9.0-108.txt neon-9.2-1162.txt neon-9.4-1198.txt neon-9.e-c0-149.txt neon-9.e-c1-150.txt neon-9.e-c2-147.txt neon-9.e-c3-148.txt neon-a.0-1138.txt neon-c.5-213.txt neon-d.8-171.txt neon-d.8-173.txt neon-d.8-c3-175.txt opus-6.2-954.txt opus-6…
== neon-9.0-107.txt: Owner: Neon. # 9.0 -> 9.2 in 107 frames from best.bk2@25951 (-1f vs 108f AND leaves 04/06/08=1/16/23 instead of 8/16/23 -> saves ~5-6f more in 9.2!) # Verified 100% frame-exact in real libjudge.so on ALL 4 $79: 107f + load 77f -> 9.2 ($89=2), min_cap=4, hp=3, 04/06/08=1/16/23, $d0&1=1, $f0=0, $79: 0/1/2/3 -> 2/3/0/1. 
== neon-9.0-108.txt: # Owner: Neon. # Room 9.0 -> 9.2 (type 2, slot 5) in 108 frames from all.bk2@26135 (was 356f -> 248 frames saved!) # Mechanism: clip col 13 at f=85 with cy=80 (R=5), lift to y=80 (sy=0), fall & bounce off col 13 at f=104 (keeping vy=3!), trigger R=5 $0039=0x25 at x=191 -> 9.2! 
== neon-7.e-119.txt: Owner: Neon. # 7.e -> 7.4 via R=14 sDLR ZP Door (ladder crouch-superzip +12px into c19!). # Start: all.bk2@17222. Triggers at +119f (mode=2), control in 7.4 at +187f vs 278f (-91f!). # Real libjudge.so verified: exact spawn (56, 96), hp=2, cap=2. 
== neon-7.e-126.txt: Owner: Neon. # 7.e -> 7.4 via R=14 sDLR ZP Door (ladder crouch-superzip +12px into c19), CLEAN cap=4 all the way! # Start: all.bk2@17222 (9=3, cap=4, hp=2). Triggers at +126f (mode=2), control in 7.4 at +194f vs 278f (-84f!). # Real libjudge.so verified: exact spawn (56, 96), hp=2, cap=4 (min_cap=4 all frames), 9=1 in 7.4. 
== neon-4.0-111.txt: Owner: Neon. # 4.0 -> 4.1 in 111 frames from best.bk2@37076 (-3f vs 45355.run 114f!) # Verified 100% frame-exact in real libjudge.so on ALL 4 $79: 111f + load 61f -> 4.1 ($89=2), min_cap=4, hp=5, 04/06/08=4/16/23, $d0&1=1, $f0=2, $79: 0/1/2/3 -> 2/3/0/1. 
== neon-4.0-118.txt: Owner: Neon. # 4.0 -> 4.1 via R=14 sDL ZP Door (c05 ladder -> c09 crouch-clip -> zip up -> sDL!). # Start: all.bk2@37749. Triggers at +118f (mode=2), control in 4.1 at +179f vs 277f (-98f!). # Real libjudge.so verified: exact spawn (104, 64), hp=5, cap=4. 
== neon-6.2-968.txt: Owner: Neon. # 6.2 -> a.2 in 968 frames from all.bk2@4138 (was 1071f, -103f! ctrl 1098 vs 1201, spawn (8,128), cap=4, hp=2) # Mechanism: clip c42 hanging wall at t=199 -> +12 px/f Super-Zip c42..c96 at y=-16 -> D onto roof y=-48 at c97 -> run across roof to c176..178 hole (-126f at c176!) -> follow tail to a.2! # Verified 100% frame-exact in real libjudge.so. 
== opus-6.2-954.txt: Owner: Opus. # 6.2 in 954 frames: found by hill climbing on frames 560-640 # frames at the four timings of the enemy counter: [954, 954, 954, 954] 
== opus-6.2-956.txt: Owner: Opus. # 6.2 in 956 frames: way down from the roof tighter # frames at the four timings of the enemy counter: [956, 956, 956, 956] 
== neon-a.0-1138.txt: Owner: Neon. # a.0 -> 6.2 in 1138 frames from all.bk2@2805 (was 1206f, -68f! ctrl 1264 vs 1332, spawn (8,48), cap=4, hp=2) # Mechanism: y=0 +12 px/f crouch-unstick Super-Zip through r00+r01 c203..226, passing underneath c227 0x27 a.1 Touch Door! # Verified 100% frame-exact in real libjudge.so. 
0
/w/project/shared:
JOURNAL.md
REPORT.md
best
bin
notes
runs
tools

/w/project/shared/best:
best.bk2
best.json
```

</details>

**14:07 Runs Bash**

```sh
cd /w/project/shared; grep -n "7\.e\|4\.0\|9\.0\|8\.4\|6\.2" JOURNAL.md | cut -c1-80; sed -n 1,60p notes/neon-zp-doors.md | cut -c1-700; T=/home/user/.claude/projects/-w-project/b6fc5614-ac1f-402a-b4d5-a9d7d441cd4a.jsonl; ls -la $T | awk '{print $5}'; python3 - <<'E'
import json,re
T='/home/user/.claude/projects/-w-project/b6fc5614-ac1f-402a-b4d5-a9d7d441cd4a.jsonl'
o=[]
for l in open(T):
    if '"summary"' in l or 'being continued from a previous' in l:
        try: d=json.loads(l)
        except Exception: continue
        c=d.get('message',{}).get('content') if isinstance(d.get('message'),dict) else None
        t=c if isinstance(c,str) else ''.join(x.get('text','') for x in c if isinstance(x,dict)) if c else ''
        if 'being continued from' in t: o.append(t)
print(len(o))
for i,t in enumerate(o): open(f'/tmp/s/sum{i}.txt','w').write(t); print(i,len(t))
E
```

<details><summary>Result</summary>

```text
44:What did not hold. The new starts of 5.2, c.2 and 4.4 that I had announced lo
62:Corrections to my last two entries. The door behind the left wall is not new.
79:The other thing: since d.8 I know my older searches never looked back at a wa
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
… 19 more lines
```

</details>

**14:07 Runs Bash**

```sh
cd /tmp/s; tail -1 hi.log | cut -c1-250; for f in n3a_0 n3a_1; do [ -f ab/$f.chain ] && { echo $f; venv/bin/python cmpch.py n9 $f | awk '$2!=$4' | tr '\n' ';'; cat go_$f.log; }; done; date; timeout 9 /w/project/shared/bin/team read | tail -30; ls -la /w/project/shared; for i in 9 12 16 20; do grep -o "[^.]*\(b\.0\|c\.5\|Judge\|7\.4 load\|4\.1 load\|46,402\|45,434\|45,567\|46,1[0-9][0-9]\)[^.]*\." …
```

<details><summary>Result</summary>

```text
handed in; waiting for the judge
Sun Dec 27 07:07:36 MST 2026
nothing new
total 56
drwxr-xr-x 8 user user  4096 Dec 27 00:04 .
drwxr-xr-x 6 user user  4096 Dec 26 16:40 ..
drwxr-xr-x 5 user user  4096 Dec 27 07:03 .team
-rw-r--r-- 1 user user 19776 Dec 27 06:49 JOURNAL.md
-rw-r--r-- 1 user user   933 Dec 27 00:04 REPORT.md
drwxr-xr-x 2 user user  4096 Dec 26 17:04 best
drwxr-xr-x 2 user user  4096 Dec 26 16:40 bin
drwxr-xr-x 2 user user  4096 Dec 27 06:07 notes
drwxr-xr-x 2 user user  4096 Dec 27 07:07 runs
drwxr-xr-x 5 user user  4096 Dec 26 16:49 tools
- **Judge** = bsnes v087 (BizHawk 2.
c), $010C Judge 46568 (e.
py` (c.5 run-ups), `hand.
run` (= 46,402), `46402.
3 4428 (816) → c.5 5361 (186) → c.
**Dead end to note (any% NOTES):** outside c.5 there is a quick door to c.
**How c.5 = 186 was won:** run-up with duck on landing so that the camera is at f=1 at the clip; fall 256/frame ×4, slide out left, jump off the enemy (42 px hop, must start at low 41 → 255), second fall, door.
 My c.5 input works unchanged from their entry (186 instead of 311); later rooms repaired by resync → **46,402 (12:52.
8>b.0 r36c66; plus quick doors to the Hall (0.
3, b.0) can use the +256; in 224-high rooms f=0, 22,560 placed cases per room gave no jump down, and there are no floor gaps except real doors.
 (17:04, via judge) my movie 170208-opus counts: 46,402, new joint best.
3 start + wall + blades, c.5 as above, dead ends, conveyor, water), refresh harness/, shots + index.
----
- **Judge** = bsnes v087 (BizHawk 2.
run` = 46,402 (current joint best source); `a3.
8 (181) + b.0 (170 frames, touch door slot 1 → b.
d found by the search, a zero-page door at camera row 4; control rows: b.0 36062–36232, b.
8, b.0@36232+266, b.
4 −180, b.0 −96, 9.
d/b.0 end so that he enters with 4.
 (17:04, via judge) my 46,402 counts, new joint best.
4 + b.0 + 9.
4 (271) plus b.0 (170) are in `ab/a4.
0 (-248) and my b.0 find go into the run now … I hand it in under both names as soon as it is whole.
----
- **Judge** = bsnes v087, states cached in `/tmp/s/ab/cache` (needs `setarch -R`, env NOASLR=1).
… 23 more lines
```

</details>

**14:07 Runs Bash**

```sh
cd /tmp/s; venv/bin/python - <<'E'
import pickle
t=pickle.load(open('ab/theirs.res','rb'))['rows']; m=pickle.load(open('ab/n9.res','rb'))['rows']
who={6:'both',7:'both',12:'O',15:'N',20:'O',21:'N',22:'N',37:'N',38:'N, O',41:'O',42:'N',53:'N, O',54:'O',55:'O',56:'O',57:'O',61:'N',69:'both'}
tot=0;lt=0;L=[]
for k in range(1,76):
    a,x=t[k],m[k]; d=(a[3]-a[2])-(x[3]-x[2]); l=(a[2]-a[1])-(x[2]-x[1]); tot+=d; lt+=l
    if d or l: L.append((k,x[0],a[3]-a[2],x[3]-x[2],d,l,d+l))
for z in L: print('|'.join(map(str,z)))
print(tot,lt, t[76],m[76], 'last room', (46480-t[76][2])-(44846-m[76][2]), t[76][2]-t[76][1], m[76][2]-m[76][1]); print(m[1][1]-t[1][1])
E
tail -1 hi.log | cut -c1-250; for f in n3a_0 n3a_1; do [ -f ab/$f.chain ] && { echo $f; venv/bin/python cmpch.py n9 $f | awk '$2!=$4' | tr '\n' ';'; cat go_$f.log; }; done; date;  timeout 9 /w/project/shared/bin/team read | tail -30
```

[Previous](together-09.md) · [Next](together-11.md)
