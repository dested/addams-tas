"""roof.py <mv> <control> [x] : test only: puts him above the ceiling at several heights, holds right, and says what becomes of him"""
from legs import *; from st import snap
mv,c=sys.argv[1],int(sys.argv[2]); X0=int(sys.argv[3]) if len(sys.argv)>3 else None; s=snap(mv,[c])[c]; F.f_load(s); W=int(fram[0x93])*16; H=(int(fram[0x99])+14)*16; cy=int(fram[0x9d])|int(fram[0x9e])<<8; print('room',f'{fram[0x8a]:x}.{fram[0x8b]:x}',W,'x',H,'start',feat()[:2].tolist(),'cam',cy)
for y in list(range(-8,-140,-12))+[H+8,H+24,H+40,H+60]:
    F.f_load(s); F.f_dead(); x=X0 if X0 is not None else int(feat()[0]); cx=min(max(0,x-120),W-256); 
    fram[0x9b]=cx&255; fram[0x9c]=cx>>8; fram[0x8e]=(cx>>4)&255; fram[0x6e]=(x-cx)&255; fram[0x6f]=0; sy=y-cy; fram[0x70]=sy&255; fram[0x71]=(sy>>8)&255; fram[0x74]=2; fram[0x81]=0; fram[0x7f]=4; o=[]
    for i in range(1300):
        F.f_frame(mask('R')); g=feat()
        if i in (3,20,60,150,300,600,900): o.append(f'{g[0]},{g[1]}t{g[4]}')
        if fram[0x5e] or g[4]==15: o.append(f'dies {i} at {g[0]},{g[1]}'); break
        if fram[0x89] or g[8]<<4|g[9]!=0 and (int(g[8])<<4|int(g[9]))!=ROOM if 'ROOM' in globals() else fram[0x89]: o.append(f'EXIT {i} at {g[0]},{g[1]} to {fram[0x8a]:x}.{fram[0x8b]:x}'); break
    print(y,' '.join(o))
sys.stdout.flush(); os._exit(0)
