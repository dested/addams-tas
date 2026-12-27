"""app.py <in> <out> <results.pkl> <next room|-> : appends the best result for the last room of <in>, plays it in the judge, enters the next room"""
import sys
from plan import *
from mk import write
jinit(); inn,out,res,nx=sys.argv[1:5]; h,TP=theirs(); h,P,r=pickle.load(open(f'out/{inn}.pkl','rb')); d=pickle.load(open(f'out/{res}.pkl','rb')); b=d[int(sys.argv[5]) if len(sys.argv)>5 else 0]
P[-1]=dict(P[-1],inp=tuple(b[1])+(0,0),src=res)
if nx!='-':
    t=next((p for p in TP if p['room']==nx),None); P.append(dict(room=nx,inp=(0,),src='-',pre=t['pre'] if t else (),control=None,leave=None))
r=play(h,P); k=r['rows']; print(out,'last rooms',k[-2:],'cap',wram()[0x84],'hearts',wram()[0xc3]); pickle.dump((h,P,r),open(f'out/{out}.pkl','wb')); write(f'mv/{out}.txt',r['inputs']); sys.stdout.flush(); os._exit(0)
