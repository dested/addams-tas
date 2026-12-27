"""vf.py <mv> <run>: every room of a run played by the fast engine from the judge's entry state: does it stay equal (zero page, position) to the judge's next room entry?"""
import pickle; from legs import *; from ref import load
h,P,r=pickle.load(open(f'out/{sys.argv[1]}.pkl','rb')); mv=f'mv/{sys.argv[1]}.txt'; M=load(mv); R=r['rows']; ends={}
for k,a,c,b in R:
    if b: ends[c]=b-1
s=snap(mv,sorted(set(list(ends)+list(ends.values())))); bad=0
for k,a,c,b in R:
    if not b: continue
    F.f_load(s[c]); F.f_dead(); [F.f_frame(x) for x in M[c:b-1]]; z=bytes(fram[:0x20000]); F.f_load(s[b-1]); y=bytes(fram[:0x20000]); d=[hex(i) for i in range(0x100) if z[i]!=y[i]]; d2=sum(z[i]!=y[i] for i in range(0x100,0x1400)); print(k,c,b,'equal' if not d else d[:12],d2)
sys.stdout.flush(); os._exit(0)
