# python3 make.py OUT width spp module key ... : renders pictures and saves their labels beside them
import sys,json,os,importlib,traceback
from sets import *
O,W,spp=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);os.makedirs(O,exist_ok=True)
for m in sys.argv[4].split(','): importlib.import_module(m)
import __main__
last=sys.argv[4].split(',')[-1];ks=sys.argv[5:] or [k for k in PICS if PICS[k][0].__module__==last]
DONE=0;LIM=int(os.environ.get('LIMIT','999'))
for k in ks:
    if DONE>=LIM: sys.exit(3)
    f=O+'/'+k+'.png'
    if len(sys.argv)<6 and os.path.exists(f): continue
    try:
        fn,keys,n,sb=PICS[k];import folk;folk.SUB[0]=sb;s=Shot();L=Labels(s);fn(s,L);bpy.context.view_layer.update();json.dump({'keys':keys,'ov':''.join(L.o)},open(O+'/'+k+'.json','w'));s.render(f+'.tmp.png',spp or n,W);import cine;cine.finish(f+'.tmp.png',f,cine.faces(s,W),grain=.012 if W>700 else .006);os.remove(f+'.tmp.png');DONE+=1
    except Exception: print('FAIL',k,traceback.format_exc()[-1200:],flush=True)
