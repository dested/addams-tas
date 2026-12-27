"""dscan.py <movie> <frame> <target hex> <row lo> <row hi>: puts him at every x (2 px) and y in the junk rows, lets him settle/press Up, and lists where the target room starts"""
import multiprocessing as mp; from legs import *
mv,fr,tgt,r0,r1=sys.argv[1],int(sys.argv[2]),int(sys.argv[3],16),int(sys.argv[4]),int(sys.argv[5]); s=snap(mv,[fr])[fr]
def go(r):
    F.f_load(s); st=csave(); cam=g16(0x9d); W=int(fram[0x93])*16; out=[]
    for y in range(16*r,16*r+16,4):
        for x in range(0,W-24,2):
            cload(st); F.f_dead(); camx=min(max(0,x-120),max(0,W-256)); sx=x-camx; sy=y-cam
            fram[0x9b]=camx&255; fram[0x9c]=camx>>8; fram[0x8e]=camx>>4; fram[0x6e]=sx&255; fram[0x6f]=(sx>>8)&255; fram[0x70]=sy&255; fram[0x71]=(sy>>8)&255; fram[0x74]=2; fram[0x75]=0; fram[0x7f]=0; fram[0x81]=0; fram[0x82]=0
            for i in range(14):
                F.f_frame(mask('U') if i%2 or i>5 else 0)
                rm=int(fram[0x8a])<<4|int(fram[0x8b])
                if fram[0x89] or rm!=int(R0): 
                    out.append((x,y,i+1,rm,int(fram[0x89]))); break
                if fram[0x74]==15: break
    return out
F.f_load(s); R0=int(fram[0x8a])<<4|int(fram[0x8b])
if __name__=='__main__':
    with mp.get_context("fork").Pool(int(__import__("os").environ.get("NP","4"))) as p: o=sum(p.map(go,range(r0,r1)),[])
    o=[z for z in o if z[3]==tgt]; g={}
    for x,y,i,rm,t in o: g.setdefault((y>>4,x>>4,t),[]).append((x,y,i))
    for k in sorted(g): print('row',k[0],'col',k[1],'type',k[2],len(g[k]),'x',min(z[0] for z in g[k]),'-',max(z[0] for z in g[k]),'y',min(z[1] for z in g[k]),'-',max(z[1] for z in g[k]),'soonest',min(z[2] for z in g[k]))
    sys.stdout.flush(); os._exit(0)
