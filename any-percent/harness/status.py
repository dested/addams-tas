"""status.py <run.pkl> "<now>" "<next>": rewrites STATUS.md"""
import sys,pickle,datetime
from table import NM,splits
import numpy as np; from jd import load
h,P,r=pickle.load(open(sys.argv[1],'rb')); lo=np.load('/tmp/s/out/any.lo.npy',mmap_mode='r'); M=load('/w/lab/new/any.bk2'); T=[(k,a,c or a,b) for k,a,c,b in splits(lo,len(M))][2:]
f=lambda n:f'{int(n/60.0988//60)}:{n/60.0988%60:05.2f}'
o=[f'# STATUS, {datetime.datetime.now():%H:%M}','',f'| clock | theirs (3875M) | mine | gain |','|---|---|---|---|',f'| (a) power-on to last button press | 10,383 ({f(10383)}) | **{r["a"]:,}** ({f(r["a"])}) | {10383-r["a"]} frames |',f'| (b) power-on to first frame of the ending | 11,791 ({f(11791)}) | **{r["b"]:,}** ({f(r["b"])}) | {11791-r["b"]} frames |','','Both measured in the judge (bsnes v087 as in BizHawk 2.2.1): `python3 judge/clocks.py best-input.bk2`. One run is best at both clocks for now.' if len(sys.argv)<5 else sys.argv[4],'','**Now:** '+sys.argv[2],'','**Next:** '+sys.argv[3],'','| room | left at: theirs | mine | ahead | room took: theirs | mine | inputs |','|---|---|---|---|---|---|---|']
import difflib
NM.setdefault('4.8','Side cave with shoes'); mine=[x[0] for x in r['rows']]; th=[x[0] for x in T]
al={}
for t in difflib.SequenceMatcher(None,mine,th,autojunk=False).get_matching_blocks():
    for k in range(t.size): al[t.a+k]=t.b+k
used=set(al.values())
for j in range(len(th)):
    if j not in used: pass
done=0
def skipped(upto):
    global done
    for j in range(done,upto):
        if j not in used: x=T[j]; o.append(f'| {NM[x[0]]} ({x[0]}) | {(x[3] or 10383):,} | not visited | | {(x[3] or 10383)-x[2]} | – | |')
    done=max(done,upto)
for i,(k,e,c,l) in enumerate(r['rows']):
    ml=l or r['a']; src='theirs' if P[i]['src']=='theirs' else 'new'
    if i in al: skipped(al[i]); done=al[i]+1; t=T[al[i]]; tl=t[3] or 10383; o.append(f'| {NM[k]} ({k}) | {tl:,} | {ml:,} | {tl-ml} | {tl-t[2]} | {ml-c} | {src} |')
    else: o.append(f'| {NM[k]} ({k}) | – | {ml:,} | | – | {ml-c} | {src} |')
open('/w/project/snes/STATUS.md','w').write('\n'.join(o)+'\n'); print('\n'.join(o[:14]))
import sys,os; sys.stdout.flush(); os._exit(0)
