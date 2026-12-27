"""strip.py <mv> <out png> <frame,frame,...> [per row 4]: judge pictures side by side (starts from the stored states of build.py)"""
import os,sys,hashlib,zlib
if os.environ.get('NOASLR')!='1': os.environ['NOASLR']='1'; os.execvp('setarch',['setarch','-R',sys.executable]+sys.argv)
from jsnap import *; from jd import *
CD='/tmp/s/cache/'; M=load(sys.argv[1]); W=sorted(int(x) for x in sys.argv[3].split(',')); n=int(sys.argv[4]) if len(sys.argv)>4 else 4; jinit(); o=[]; i=0
C=sorted(((int(f.split('.')[0]),f) for f in os.listdir(CD) if f.endswith('.z')),reverse=True); H={}; h=hashlib.md5(); m=0
for k in sorted({c[0] for c in C if c[0]<=W[-1] and c[0]<=len(M)}): h.update(b''.join(int(x).to_bytes(2,'little') for x in M[m:k])); m=k; H[k]=h.hexdigest()[:16]
for f in W:
    for k,c in C:
        if i<k<f and c.split('.')[1]==H.get(k): jload(ctypes.create_string_buffer(zlib.decompress(open(CD+c,'rb').read()))); i=k; break
    while i<f: J.j_want(1 if i+1==f else 0,0); J.j_frame(M[i] if i<len(M) else 0); i+=1
    o.append(picture()[:240])
w=min(a.shape[1] for a in o); o=[a[:,:w] for a in o]; rows=[np.concatenate(o[i:i+n]+[np.zeros_like(o[0])]*(n-len(o[i:i+n])),1) for i in range(0,len(o),n)]; png(sys.argv[2],np.concatenate(rows,0)); sys.stdout.flush(); os._exit(0)
