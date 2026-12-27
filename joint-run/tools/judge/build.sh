#!/bin/bash
# build.sh [out dir]: the judge as a shared library (libjudge.so) from bsnes v087 as it is in BizHawk 2.2.1 (waterbox/libsnes), compatibility profile.
# Needs g++, gcc, tar, xz. Takes about a minute on 7 cores.
set -e; H="$(cd "$(dirname "$0")" && pwd)"; O=${1:-/tmp/snes-judge}; mkdir -p "$O/src" "$O/obj"; cd "$O/src"; tar xJf "$H/bsnes-bizhawk-2.2.1.tar.xz"; cp "$H"/{arena.c,judge.cpp,pre.h,co.c,libco.h,emulibc.h} .
F="-DHOOKS -DBIZHAWK -DPROFILE_COMPATIBILITY -DGAMEBOY -D_GNU_SOURCE -I. -Ibsnes -Wno-everything -w -fpermissive -fPIC -fvisibility=hidden -fno-threadsafe-statics -std=gnu++11 -include pre.h -O3 -fno-strict-aliasing"
S="bsnes/base/base bsnes/gameboy/apu/apu bsnes/gameboy/cartridge/cartridge bsnes/gameboy/cpu/cpu bsnes/snes/alt/dsp/dsp bsnes/gameboy/interface/interface bsnes/gameboy/lcd/lcd bsnes/gameboy/memory/memory bsnes/gameboy/scheduler/scheduler bsnes/gameboy/system/system bsnes/gameboy/video/video bsnes/snes/cartridge/cartridge $(cd bsnes/snes/chip && for c in armdsp bsx hitachidsp icd2 link msu1 necdsp nss obc1 sa1 sdd1 spc7110 srtc sufamiturbo superfx; do echo bsnes/snes/chip/$c/$c; done) bsnes/snes/config/config bsnes/snes/controller/controller bsnes/snes/cpu/core/core bsnes/snes/interface/interface bsnes/snes/memory/memory bsnes/snes/smp/core/core bsnes/snes/system/system bsnes/target-libsnes/libsnes bsnes/snes/alt/ppu-compatibility/ppu bsnes/snes/cpu/cpu bsnes/snes/smp/smp judge"
for s in $S; do (g++ -c $F $s.cpp -o "$O/obj/$(echo $s | tr / _).o" || echo "FAILED $s") & while [ $(jobs -r | wc -l) -ge 7 ]; do sleep 0.02; done; done; wait
gcc -c -O2 -fPIC -I. co.c -o "$O/obj/co.o"; gcc -c -O2 -fPIC arena.c -o "$O/obj/arena.o"
g++ -shared -Wl,-Bsymbolic -o "$O/libjudge.so" "$O"/obj/*.o -lm; ls -la "$O/libjudge.so"
