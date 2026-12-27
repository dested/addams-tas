#!/bin/bash
# setup.sh [dir, default /tmp/s]: copies the tools there, builds the judge (bsnes v087 from BizHawk 2.2.1) and the fast engine, makes a Python with numpy + Pillow. 1-3 minutes.
# Needs g++, gcc, xz, python3; the ROM stays where it is (/w/lab/new/addams-snes.sfc).
set -e; H="$(cd "$(dirname "$0")" && pwd)"; D=${1:-/tmp/s}; mkdir -p $D/{j,f,out,mv,snap,ab,cache}
for f in "$H"/py/*.py; do sed "s#/tmp/s/#$D/#g; s#'/tmp/s'#'$D'#g; s#/j/obj2/libjudge.so#/j/libjudge.so#; s#/j/obj/libjudge.so#/j/libjudge.so#" "$f" > $D/$(basename "$f"); done
cp "$H"/engine/*.cpp $D/f/; cp "$H"/judge/clocks.py $D/
[ -x $D/venv/bin/python ] && $D/venv/bin/python -c 'import numpy, PIL' 2>/dev/null || { python3 -m venv --system-site-packages $D/venv && $D/venv/bin/python -c 'import numpy, PIL' 2>/dev/null || $D/venv/bin/pip install -q numpy pillow; }
(cd $D/f && g++ -O3 -march=native -shared -fPIC -fvisibility=hidden -o libfast.so ext.cpp) & bash "$H"/judge/build.sh $D/j; wait
echo "ready: cd $D; venv/bin/python <tool>.py. First check: venv/bin/python check.py"
