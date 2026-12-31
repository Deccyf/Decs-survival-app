# film lighting, lived-in rooms, and the finishing pass
from acts import *
import cv2,sys
from mathutils import Vector
def finish(f,out,faces=(),grain=.018,bloom=.20,vig=.24,warm=1.,seed=0,facek=.85):
    """bloom, haze, colour, grain: what a camera and a colourist would add"""
    im=cv2.imread(f)
    if faces:
        sys.path.insert(0,'/home/claude/ext/fx');import facefx
        
        for P,k,small in faces: im=facefx.fix(im,P,k*(.6 if small else 1.))
    x=im.astype(np.float32)/255;h,w=x.shape[:2];L=x.max(2);hi=x*np.clip((L-.72)/.28,0,1)[:,:,None];g=sum(cv2.GaussianBlur(hi,(0,0),w*q)*k for q,k in((.006,.5),(.02,.3),(.07,.35)));x=1-(1-x)*(1-np.clip(g*bloom*2.2,0,1));l=(x@np.array([.114,.587,.299],np.float32))[:,:,None]
    sh=np.clip(1-l*2.2,0,1);hl=np.clip(l*1.6-.55,0,1);x=x+sh*np.array([.020,.008,-.006],np.float32)*warm+hl*np.array([-.030,.004,.026],np.float32)*warm;x=np.clip(x,0,1);x=x+(x*x*(3-2*x)-x)*.22;x=l+(x-l)*1.06
    yy,xx=np.mgrid[0:h,0:w];r=np.hypot((xx-w/2)/(w/2),(yy-h/2)/(h/2));x*=(1-vig*np.clip(r-.35,0,1)**2)[:,:,None];n=np.random.RandomState(seed).normal(size=(h,w)).astype(np.float32);n=cv2.GaussianBlur(n,(0,0),.7)*1.6;x=x+(n*grain*(1-np.abs(l[:,:,0]*2-1)**2*.6))[:,:,None];cv2.imwrite(out,np.clip(x*255,0,255).astype(np.uint8),[cv2.IMWRITE_PNG_COMPRESSION,4])
def facepts(s,p,W=1040):
    """where the eyes, nose and mouth corners land in the picture"""
    k=W/200.;e1=p.head_at(V0[CUBE['joint-r-eye']].mean(0));e2=p.head_at(V0[CUBE['joint-l-eye']].mean(0));f=p.R[BI['head']]@A([0,0,1.])*p.h*.007;m=[p.head_at(A([x,6.70,1.36])) for x in(-.33,.33)];P=[e1+f,e2+f,p.lm('nose'),m[0],m[1]];return [A(s.px(a))*k for a in P]
def faces(s,W):
    """every face that can be seen well enough to be worth the detail"""
    out=[];dg=bpy.context.evaluated_depsgraph_get();cam=s.co.matrix_world.translation;I=lambda v:A([v[0],v[2],-v[1]]);c=I(cam)
    for p in s.people:
        if p.h<.75 or getattr(p,'plain',False): continue
        n=p.lm('nose');v=c-n;L=np.linalg.norm(v);f=p.R[BI['head']]@A([0,0,1.]);q=float(f@(v/L));P=facepts(s,p,W)
        if q<.30: continue
        w=np.linalg.norm(P[0]-P[1]);x=np.mean(P,0)
        if w<9 or not(0<x[0]<W and 0<x[1]<W*.7): continue
        hit=0
        for a in (p.head_at(V0[CUBE['joint-r-eye']].mean(0))+f*p.h*.012,p.head_at(V0[CUBE['joint-l-eye']].mean(0))+f*p.h*.012,n+f*.006,p.lm('mouth')+f*.006):
            d=c-a;ok,*_=s.S.ray_cast(dg,Vector(B(a+d/np.linalg.norm(d)*.004)),Vector(B(d/np.linalg.norm(d))),distance=np.linalg.norm(d)-.01);hit+=not ok
        if hit>=3: out.append((P,.9 if q>.6 else .55,p.h<1.3))
    return out
