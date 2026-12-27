"""tab.py <prefix>: room table from the recorded memory"""
import numpy as np,sys,pickle
W=np.load(sys.argv[1]+'_ram.npy',mmap_mode='r'); rm=W[:,0x8a].astype(int)<<4|W[:,0x8b]; tr=np.array(W[:,0x89]); n=len(rm); ch=[0]+[i for i in range(1,n) if rm[i]!=rm[i-1]]+[n]; o=[]
for a,b in zip(ch,ch[1:]):
    c=next((i for i in range(a,b) if tr[i]==0 and W[i,0x74]!=0xff),b); o.append((f'{rm[a]>>4:x}.{rm[a]&15:x}',a,c,b,int(W[min(b-1,c),0xc3]),int(W[min(b-1,c),0x84]),int(W[min(b-1,c),0xee])))
pickle.dump(o,open(sys.argv[1]+'_rooms.pkl','wb')); print(len(o)); print(' '.join(f'{r}@{a}/{c-a}+{b-c}h{h}s{s}{"w" if e else ""}' for r,a,c,b,h,s,e in o))
