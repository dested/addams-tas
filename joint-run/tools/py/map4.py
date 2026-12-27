from legs import *
mv,fr,c0,c1=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]); s=snap(mv,[fr])[fr]; F.f_load(s); w=int(fram[0x93]); h=int(fram[0x99])+14; T=fram[0x400:0x500]
M=np.array([[int(T[int(fram[0x3000+r*w+c])]) for c in range(w)] for r in range(h+2)]); print('cols',c0,'x',c0*16)
for r in range(h): print(f'{r:3d} y{r*16:3d} '+''.join('#' if v==2 else '-' if v==1 else '/' if v>=0x80 else '.' if v==0 else '^' if v in (3,4) else '?' for v in M[r][c0:c1]))
sys.stdout.flush(); os._exit(0)
