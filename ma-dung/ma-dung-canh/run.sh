#!/bin/bash
# run.sh "danh sách" tham-số...
cd /tmp/r; . v/bin/activate; L=$1; shift
for n in $L; do python s/$n.py "$@" > out/$n.log 2>&1 || tail -5 out/$n.log; T=$(echo "$@"|grep -o 't=[^ ]*'|cut -c3-); grep 'render [0-9]' out/$n.log; python s/post.py $n$T ${EX:-1}; done
