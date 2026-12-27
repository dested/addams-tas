"""tobk2.py <inputs.txt|run.pkl> <out.bk2> : writes a BizHawk 2.2.1 movie (core BSNES) out of a list of inputs; header from Challenger & EZGames69's movie, their names kept"""
import sys, pickle, zipfile
SRC = '/w/lab/new/any.bk2'; COLS = 'UDLRsSYBXAlr'
def write(seq, out, note=''):
    z = zipfile.ZipFile(SRC); hdr = z.read('Header.txt').decode(); log = z.read('Input Log.txt').decode(); key = next(l for l in log.splitlines() if l.startswith('LogKey'))
    hdr = hdr.replace('Author Challenger & EZGames69', 'Author Challenger & EZGames69, improved by Claude'); assert 'improved by Claude' in hdr
    n = max(i for i, a in enumerate(seq) if a) + 1; rows = ['|..|' + ''.join(c if m >> i & 1 else '.' for i, c in enumerate(COLS)) + '|............|' for m in seq[:n]]
    txt = '\r\n'.join(['[Input]', key] + rows + ['[/Input]', ''])
    with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as o:
        o.writestr('Header.txt', hdr); o.writestr('Comments.txt', (note + '\r\n') if note else '\r\n'); o.writestr('Subtitles.txt', '\r\n'); o.writestr('SyncSettings.json', z.read('SyncSettings.json')); o.writestr('Input Log.txt', txt)
    return n
if __name__ == '__main__':
    p = sys.argv[1]
    if p.endswith('.pkl'): seq = pickle.load(open(p, 'rb'))[2]['inputs']
    else: seq = [sum(1 << i for i, c in enumerate(l.split('|')[2]) if c != '.') for l in open(p) if l.startswith('|')]
    print(write(list(seq), sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else ''), 'frames')
