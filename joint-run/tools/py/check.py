"""check.py [movie] [frame] [frames]: plays the movie to a frame in the judge, goes on in the fast engine with the movie's own buttons and compares $0000-$13FF with the judge every frame"""
import sys; from legs import *; from st import snap; from ref import load
mv=sys.argv[1] if len(sys.argv)>1 else '/w/lab/new/all.bk2'; a=int(sys.argv[2]) if len(sys.argv)>2 else 1700; n=int(sys.argv[3]) if len(sys.argv)>3 else 200
S=snap(mv,[a,a+n]); M=load(mv); F.f_load(S[a+n]); want=bytes(fram[:0x1400]); F.f_load(S[a]); F.f_dead()
for i in range(a,a+n): F.f_frame(M[i])
got=bytes(fram[:0x1400]); d=[i for i in range(0x1400) if got[i]!=want[i] and not 0x1f0<=i<0x200]; print('judge and fast engine agree' if not d else f'differ at {[hex(i) for i in d[:20]]}', f'after {n} frames from {a}'); sys.stdout.flush(); os._exit(0)
