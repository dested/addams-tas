"""endv.py <mv> <control> <pools,>: speed at the end of the room and at the next control"""
from legs import *; from st import snap; import pickle; from collections import Counter
mv,c=sys.argv[1],int(sys.argv[2]); s=snap(mv,[c])[c]; C=Counter()
for p in sys.argv[3].split(','):
    for z in pickle.load(open(f'out/{p}.pkl','rb')):
        F.f_load(s); F.f_dead()
        for x in z[1]: F.f_frame(int(x))
        g=feat(); n=len(z[1]); k=0
        while (fram[0x89] or k<30) and k<130: F.f_frame(0); k+=1
        h=feat(); C[(n,k,'end',int(g[0]),int(g[2]),'next',int(h[0]),int(h[1]),int(h[2]),tuple(int(fram[j]) for j in (4,6,8,10)))]+=1
for a,b in sorted(C.items()): print(a,b)
sys.stdout.flush(); os._exit(0)
