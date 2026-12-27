"""snapshots of the judge"""
import os; os.environ['JUDGE'] = '/tmp/s/j/obj2/libjudge.so'
from jd import *
import re, sys
J.j_ssize.restype = ctypes.c_size_t; J.j_arena_at.restype = ctypes.c_void_p; J.j_arena_used.restype = ctypes.c_size_t
def regions():
    """writable segments of libjudge.so except the arena's unused tail (and without the relocated pointer tables, which never change)"""
    at = J.j_arena_at(); used = (J.j_arena_used() + 4096) & ~4095; end = at + (40 << 20); segs = []
    last = None
    for l in open('/proc/self/maps'):
        a, b = [int(v, 16) for v in l.split()[0].split('-')]; perm = l.split()[1]; so = 'libjudge.so' in l
        if so and 'w' in perm: segs.append([a, b]); last = b
        elif last == a and 'w' in perm and len(l.split()) < 6: segs.append([a, b]); last = b
        elif so: last = b
    out = []
    for a, b in segs:
        if a <= at < b: out += [(a, at + used - a), (end, b - end)]
        elif a <= end < b: out.append((end, b - end))
        elif at + used <= a and b <= end: pass
        else: out.append((a, b - a))
    return [(a, n) for a, n in out if n > 0]
def jinit():
    init(); r = regions()
    for a, n in r: J.j_region(ctypes.c_void_p(a), ctypes.c_size_t(n))
    return J.j_ssize()
def jsave(): b = ctypes.create_string_buffer(J.j_ssize()); J.j_save(b); return b
def jload(b): J.j_load(b)
