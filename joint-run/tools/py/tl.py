"""tl.py <mv> <control> <pkl:idx | mv:control:end>: per frame path, compressed"""
from legs import *; from ref import load; from st import snap; import pickle
mv,c,r=sys.argv[1],int(sys.argv[2]),sys.argv[3].split(':'); a,b=int(sys.argv[4]),int(sys.argv[5]); st=int(sys.argv[6]) if len(sys.argv)>6 else 1
q=[int(x) for x in pickle.load(open(f'out/{r[0]}.pkl','rb'))[int(r[1])][1]] if len(r)==2 else load(r[0])[int(r[1]):int(r[2])]
F.f_load(snap(mv,[c])[c]); F.f_dead(); o=[]
for i,x in enumerate(q):
    F.f_frame(x); g=feat()
    if a<=i+1<=b and (i+1-a)%st==0: o.append(f'{i+1}{name(x)}({g[0]},{g[1]} v{g[2]},{g[3]} s{g[15]&255 if g[15]>=0 else g[15]}{"" if g[4]==2 else "t"+str(g[4])} f{g[24]&15}{"#" if g[28]==2 else ""})')
print(len(q),' '.join(o)); sys.stdout.flush(); os._exit(0)
