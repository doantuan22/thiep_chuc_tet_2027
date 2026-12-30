cd /tmp/r; . v/bin/activate; export EX=1.3; n=saigon
./run.sh $n t=_W spp=72; ./run.sh $n t=_D spp=60 doc=1; ./run.sh $n t=_Wm spp=36 dim=1; ./run.sh $n t=_Dm spp=36 dim=1 doc=1
python s/tach.py noi=saigon spp=44 > out/tf_saigon.log 2>&1; grep "render [0-9]" out/tf_saigon.log; echo XONG6
