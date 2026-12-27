"""recall.py <movie> <out prefix> [frames]: plays a movie in the judge; saves $0000-$13FF of every frame, lag, and the first frame of the ending"""
import sys; sys.path.insert(0,'/tmp/s'); from jsnap import *; from jd import *
M=load(sys.argv[1]); n=int(sys.argv[3]) if len(sys.argv)>3 else len(M)+2600; jinit(); W=np.lib.format.open_memmap(sys.argv[2]+'_ram.npy','w+',np.uint8,(n+1,0x1400)); W[0]=wram()[:0x1400]
for i in range(n):
    J.j_frame(M[i] if i<len(M) else 0); W[i+1]=wram()[:0x1400]
W.flush(); last=max(i for i,x in enumerate(M) if x)+1; e=np.nonzero(W[:,0x12d]==5)[0]; print('inputs',len(M),'last button',last,'ending',e[:1]); sys.stdout.flush(); os._exit(0)
