while ! grep -q XONG /tmp/r/final.log; do sleep 3; done
cd /tmp/r; export EX=1.18
for n in hanoi hue saigon; do ./run.sh $n spp=56 t=_W; ./run.sh $n spp=56 t=_D doc=1; ./run.sh $n spp=24 t=_Wm dim=1;./run.sh $n spp=24 t=_Dm dim=1 doc=1; done; echo XONG2
