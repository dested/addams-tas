"""dv4.py <mvA> <cA> <mvB> <cB> <end A>: A's input from A's and from B's entry state; first differences"""
from legs import *; from ref import load; from st import snap
a,ca,b,cb,e=sys.argv[1],int(sys.argv[2]),sys.argv[3],int(sys.argv[4]),int(sys.argv[5]); q=load(a)[ca:e]; q+=[0]*(e-ca-len(q))
def tr(s):
    F.f_load(s); F.f_dead(); o=[(feat().copy(),bytes(fram[:0x1400]))]
    for x in q: F.f_frame(x); o.append((feat().copy(),bytes(fram[:0x1400])))
    return o
A=tr(snap(a,[ca])[ca]); B=tr(snap(b,[cb])[cb])
d=[i for i in range(0x1400) if A[0][1][i]!=B[0][1][i]]; print('entry differs at',' '.join(f'{i:x}:{A[0][1][i]:x}/{B[0][1][i]:x}' for i in d if i<0x100 or 0x100<=i<0x400)[:900],len(d))
n=0
for i,(x,y) in enumerate(zip(A,B)):
    if x[0][:5].tolist()!=y[0][:5].tolist():
        print(i,name(q[i-1]) if i else '',x[0][:6].tolist(),y[0][:6].tolist(),'hp',x[0][12],y[0][12]); n+=1
        if n>6: break
sys.stdout.flush(); os._exit(0)
