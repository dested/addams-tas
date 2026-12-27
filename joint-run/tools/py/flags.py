import numpy as np,sys
W=np.load(sys.argv[1]+'_ram.npy',mmap_mode='r'); n=len(W); a0=int(sys.argv[2]) if len(sys.argv)>2 else 400
for lo in range(0,0x1400,0x100):
    A=np.array(W[a0:46600,lo:lo+0x100]); D=A[1:]!=A[:-1]; c=D.sum(0)
    for j in np.nonzero((c>0)&(c<=9))[0]:
        t=np.nonzero(D[:,j])[0]; v=[int(A[0,j])]+[int(A[i+1,j]) for i in t]
        if v[-1]!=v[0] or 1: print(f'${lo+j:04x}',' '.join(f'{a0+i+1}:{x:02x}' for i,x in zip(t,v[1:])),'from',f'{v[0]:02x}')
