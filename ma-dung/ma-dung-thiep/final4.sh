cd /tmp/r; . v/bin/activate
for n in danang hanoi halong hue hoian saigon lung; do python s/bia.py noi=$n spp=72 t=_F >out/bf_$n.log 2>&1; python s/bia.py noi=$n spp=12 kim=1 t=_F >>out/bf_$n.log 2>&1; grep "render [0-9]" out/bf_$n.log; done; echo BIA
for n in danang hanoi halong hue hoian saigon; do python s/tach.py noi=$n spp=56 >out/tf_$n.log 2>&1; grep "render [0-9]" out/tf_$n.log; done; echo XONG4
