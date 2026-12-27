import numpy as np,sys,json
from jd import load,name
NM={'1.0':'Addams Residence','0.0':'Hall of Stairs','0.8':'Living room','0.1':'Conservatory','6.6':'Music Room','4.0':'Chain Room','4.1':'Amazing Chains','4.2':'Hall of Chains','4.3':'Steps Down','4.4':'Chain of Coins','c.0':'Caves','c.2':'Down Deeper','c.3':'Catacombs','c.5':'Mine Shaft','c.6':'Big Cavern','c.8':'Volcanoes','c.9':'To the River','c.a':'Gondola','e.0':"Addams' Vault",'e.1':'Treasury','e.2':'Nasty Judge'}
def splits(lo,n):
    """rooms: [name, frame of entry (door taken), first frame in control, frame it is left]"""
    out=[]; cur=None
    for i in range(1,len(lo)):
        r=lo[i]; k=f'{r[0x8a]:x}.{r[0x8b]:x}'; ctl=r[0x89]==0 and r[0xb4]==1 and r[0x5e]==0
        if i<350 or k not in NM: continue
        if k!=cur: out.append([k,i,None,None]); cur=k; 
        if ctl and out[-1][2] is None: out[-1][2]=i
        if len(out)>1 and out[-2][3] is None: out[-2][3]=out[-1][1]
    return out
if __name__=='__main__':
    which=sys.argv[1]; lo=np.load(f'/tmp/s/out/{which}.lo.npy',mmap_mode='r'); lag=np.load(f'/tmp/s/out/{which}.lag.npy'); m=load(f'/w/lab/new/{which}.bk2') if which in('any','all') else load(sys.argv[2])
    s8=lambda v:int(v)-256*(int(v)>127); tot=0
    end=next(i for i in range(1,len(lo)) if lo[i][0x12d]==5)
    print('room                  enter control  leave  play  load lag  |v|avg  slow stop'); 
    for k,a,c,b in splits(lo,len(m)):
        b=b or end; c=c or a; v=[abs(s8(lo[i][0x7f])) for i in range(c,b)]; cap=int(lo[b-1][0x84]); slow=sum(1 for q in v if 0<q<cap); stop=sum(1 for q in v if q==0)
        print(f'{k} {NM[k]:17s} {a:6d} {c:6d} {b:6d} {b-c:5d} {c-a:5d} {int(lag[a:b].sum()):3d}  {sum(v)/max(1,len(v)):6.2f} {slow:5d} {stop:4d}')
    print('last input',len(m),'ending',end,'lag up to the ending',int(lag[:end].sum()))
