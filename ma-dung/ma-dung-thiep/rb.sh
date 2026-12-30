#!/bin/bash
cd /tmp/r; . v/bin/activate; O=$1; L=$2; shift 2; F=""
for n in $L; do python s/bia.py noi=$n "$@" > out/bia_$n.log 2>&1 || tail -4 out/bia_$n.log; grep "render [0-9]" out/bia_$n.log; F="$F bia_$n"; done; python anhbia.py $O $F
