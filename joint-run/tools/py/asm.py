"""asm.py <in.pkl> <out.pkl> room_index:file.pkl ... : replace rooms, play in the judge, save"""
from plan import *
from mk import write
jinit(); a=sys.argv
if a[1]=='theirs': h,P=theirs()
else: h,P,_=pickle.load(open(a[1],'rb'))
for z in a[3:]:
    i,f=z.split(':'); i=int(i)
    if f=='theirs': P[i]=theirs()[1][i]; continue
    d=pickle.load(open(f,'rb')); d=sorted(d,key=lambda q:q[0]) if isinstance(d[0][0],int) else d
    P[i]=dict(P[i],inp=tuple(d[0][1])+(0,0),src=os.path.basename(f))
r=play(h,P); report(r,theirs()[1]); pickle.dump((h,P,r),open(a[2],'wb')); write(a[2].replace('out/','mv/').replace('.pkl','.txt'),r['inputs']); print('hearts',wram()[0xc3]); sys.stdout.flush(); os._exit(0)
