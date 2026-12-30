cd /tmp/r; export EX=1.18
for n in danang halong hanoi hue hoian saigon; do ./run.sh $n spp=56 t=_W; ./run.sh $n spp=56 t=_D doc=1; ./run.sh $n spp=24 t=_Wm dim=1;./run.sh $n spp=24 t=_Dm dim=1 doc=1; done
EX=1.1 ./run.sh lich spp=80 t=_W; EX=1.1 ./run.sh lich spp=80 t=_D doc=1; echo XONG
