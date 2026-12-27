"""under.py <mv> <control,...>: TEST by hand: from which height, state, speed and buttons does the program itself put him from the ceiling (y < 0) to under the floor (y > 200)?"""
from legs import *; from st import snap
mv=sys.argv[1]
for c in map(int,sys.argv[2].split(',')):
    s=snap(mv,[c])[c]; F.f_load(s); base=csave(); W=int(fram[0x93])*16; H=(int(fram[0x99])+14)*16; cy=int(fram[0x9d])|int(fram[0x9e])<<8; hit={}; n=0
    for x in (W//2,W//2+5):
        for y in range(-70,24):
            for st in (0,1,2,3):
                for vy in (-4,-1,0,1,2,4):
                    for b in ('.','D','DB','B','U'):
                        cload(base); F.f_dead(); cx=min(max(0,x-120),W-256); fram[0x9b]=cx&255; fram[0x9c]=cx>>8; fram[0x8e]=(cx>>4)&255; fram[0x6e]=(x-cx)&255; fram[0x6f]=0; sy=y-cy; fram[0x70]=sy&255; fram[0x71]=(sy>>8)&255; fram[0x74]=st; fram[0x81]=vy&255; fram[0x7f]=0; n+=1; y0=y
                        for t in range(5):
                            F.f_frame(mask(b)); y1=int(fram[0x70])|int(fram[0x71])<<8; y1=(y1-65536 if y1>32767 else y1)+cy
                            if y1-y0>150: hit.setdefault((st,vy,b),[]).append((y,y0,y1,t)); break
                            y0=y1
    print(f'room {fram[0x8a]:x}.{fram[0x8b]:x} height {H}: {n} tries, {sum(map(len,hit.values()))} jump down;',list(hit.items())[:6],flush=True)
sys.stdout.flush(); os._exit(0)
