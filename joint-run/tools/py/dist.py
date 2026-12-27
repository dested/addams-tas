import numpy as np,sys,pickle
W=np.load(sys.argv[1]+'_ram.npy',mmap_mode='r'); R=pickle.load(open(sys.argv[1]+'_rooms.pkl','rb')); s16=lambda l,h:(W[:,l].astype(int)|W[:,h].astype(int)<<8).astype(np.int16).astype(int)
x=s16(0x6e,0x6f)+s16(0x9b,0x9c); y=s16(0x70,0x71)+s16(0x9d,0x9e); w=W[:,0x93].astype(int)*16; h=(W[:,0x99].astype(int)+14)*16; T=0; print('room@control frames | start -> end | map | travelled x, up, down | slack = frames - x/4')
for r,a,c,b,hh,s,e in R:
    if b-c<30: continue
    X=x[c:b]; Y=y[c:b]; dx=np.diff(X); dy=np.diff(Y); ok=np.abs(dx)<9; tx=np.abs(dx[ok]).sum(); up=-dy[(dy<0)&(dy>-20)].sum(); dn=dy[(dy>0)&(dy<20)].sum(); sl=b-c-tx/4; net=abs(X[-1]-X[0])
    print(f'{r}@{c} {b-c}+{c-a} | {X[0]},{Y[0]} -> {X[-1]},{Y[-1]} | {w[c]}x{h[c]} | {tx} (net {net}) {up} {dn} | {sl:.0f} / {b-c-net/4:.0f}')
