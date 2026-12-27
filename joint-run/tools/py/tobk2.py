"""tobk2.py <mv txt> <out.bk2> <comment>: BizHawk 2.2.1 movie, header and names from #6111"""
import sys,zipfile
SRC='/w/lab/new/all.bk2'; z=zipfile.ZipFile(SRC); hdr=z.read('Header.txt').decode('utf-8-sig'); log=z.read('Input Log.txt').decode('utf-8-sig'); key=next(l for l in log.splitlines() if l.startswith('LogKey'))
L=[]; 
for l in hdr.splitlines():
    if l.startswith('Author '): l='Author Challenger, EZGames69 & GarbiTheGlitcheress, improved by Opus & Neon'
    L.append(l)
rows=[l.strip() for l in open(sys.argv[1]) if l.startswith('|')]; e=next(l for l in log.splitlines() if l.startswith('|')); assert len(e)==len(rows[0]),(e,rows[0])
while rows and rows[-1].split('|')[2].strip('.')=='': rows.pop()
with zipfile.ZipFile(sys.argv[2],'w',zipfile.ZIP_DEFLATED) as o:
    o.writestr('Header.txt','\r\n'.join(L)+'\r\n'); o.writestr('Comments.txt',(sys.argv[3] if len(sys.argv)>3 else '')+'\r\n'); o.writestr('Subtitles.txt','\r\n'); o.writestr('SyncSettings.json',z.read('SyncSettings.json')); o.writestr('Input Log.txt','\r\n'.join(['[Input]',key]+rows+['[/Input]',''])) 
print(len(rows),'frames')
