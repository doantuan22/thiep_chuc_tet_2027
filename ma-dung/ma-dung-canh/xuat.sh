#!/bin/bash
cd /tmp/r; . v/bin/activate; export EX=1.3
r(){ [ -f out/$1$2.ok ] || { ./run.sh $1 t=$2 "${@:3}"; touch out/$1$2.ok; }; }
for n in danang hue hoian saigon hanoi halong; do
r $n _W spp=64; r $n _D spp=48 doc=1; r $n _Wm spp=32 dim=1; r $n _Dm spp=32 dim=1 doc=1; echo xong $n $(date +%T); done
for n in danang hanoi halong hue hoian saigon; do python s/bia.py noi=$n spp=64 t=_F >out/bf_$n.log 2>&1; python s/bia.py noi=$n spp=12 kim=1 t=_F >>out/bf_$n.log 2>&1; grep "render [0-9]" out/bf_$n.log; done; echo BIA $(date +%T)
for n in danang hanoi halong hue hoian saigon; do python s/tach.py noi=$n spp=44 >out/tf_$n.log 2>&1; grep "render [0-9]" out/tf_$n.log; done; echo XONG5 $(date +%T)
