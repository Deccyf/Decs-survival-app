# The recovery position, step by step, seen by the person doing it
from core1 import *
def full(p): return {b:np.array(p.R[i]) for i,b in enumerate(BN)},np.array(p.root,float)
def blend(p,a,b,t):
    p.G={k:slerp(a[0][k],b[0][k],t) for k in a[0]};p.root=a[1]*(1-t)+b[1]*t;p.go();return p
def grounded(p,y=0.):
    P=p.P[:NB];w=WG[:NB,[BI[b] for b in ('root','spine05','spine04','spine03','spine02','spine01','upperleg01.L','upperleg01.R','head')]].sum(1)>.5;p.root=p.root+UPV*(y+.004-np.percentile(P[w][:,1],.4));p.go();return p
@pic('rec@check',sub=2)
def _(s,L):
    q=mv('q',2.);s.cam((-.15,1.76,-.02),(-.15,.0,-.245),30);living(s,0,back=-1.7,fill=2.2,sofa=False,win=None,tab=False,plant=False,pic=False)
    v=grown(s,'tom',face='closed').lie((-1.02,0,-.20),0,4);K=[full(v)];Z=A([0,0,1.]);X=A([1.,0,0]);h=v.h
    S_=v.at('upperarm01.R');W=S_+Z*h*.20-X*h*.13;W[1]=h*.030;v.arm(v.G,'R',S_,W,nrm(X*.5+Z*1.),nrm(-X+Z*.15),UPV);v.fingers(v.G,'R',*CURL['relax']);v.go();K.append(full(v))
    ck=v.lm('cheekR');v.hand('L',ck+A([.012,-.006,.022]),nrm(A([-.80,-.10,.35])),nrm(A([0,.35,1.])),nrm(A([.5,.7,-.5])),'flat',palmk=.72);v.go();K.append(full(v))
    H=v.at('upperleg01.L');an=H+X*h*.215-Z*h*.01;an[1]=h*.045;v.leg(v.G,'L',H,an,UPV+Z*.05,(nrm(X*1.+UPV*-.05),nrm(UPV)));v.go();K.append(full(v))
    e=grown(s,'tom',face='closed');recover(e,(-1.02,0,-.10),tilt=2);K.append(full(e));PEOPLE.remove(e)
    i=min(3,int(q));t=min(1.,q-i);t=t*t*(3-2*t);blend(v,K[i],K[i+1],t*(.86 if i==3 else 1)) if q<4 else blend(v,K[3],K[4],.86);
    if i==0 and 0<t<1: # the arm swings out just above the floor
        W=K[1][0] and None;p0=[v.at('upperarm01.R')];wa=[];G_=v.G
        for k in(0,1): v.G=dict(K[k][0]);v.go();wa.append(v.at('wrist.R'))
        v.G=G_;v.go();W=wa[0]*(1-t)+wa[1]*t+UPV*(.02+.06*math.sin(math.pi*t))+Z*.05*math.sin(math.pi*t);v.arm(v.G,'R',v.at('upperarm01.R'),W,nrm(UPV*.7+Z*.6),None);v.go()
    if q>4: u=min(1,q-4);[v.G.__setitem__(b,rot(np.cross(nrm(v.R[BI['head']]@A([0,1.,0])),front_(v)),0)@v.G[b]) for b in ()];ax=v.R[BI['spine01']]@A([1.,0,0]);R0=list(v.R);[v.G.__setitem__(b,rot(ax,-16*u*k)@R0[BI[b]]) for b,k in(('neck01',.25),('neck02',.5),('neck03',.75),('head',1.))];v.go()
    if q>3: grounded(v)
    # the helper's hands go with each move
    m=grown(s,'dee',face=('down',));wr=v.at('wrist.R');el=v.at('lowerarm01.R');wl=(v.at('wrist.L')+v.at('finger3-1.L'))/2;kn=v.at('lowerleg01.L');br=v.lm('brow');cn=v.lm('chin');rs=[A([-.42,.36,.50]),A([.12,.36,.50])]
    TL=[rs[0],wr+A([.0,.035,.03]),wl+A([.0,.05,.03]),wl+A([.0,.05,.03]),wl+A([.0,.05,.03]),br+A([.0,.05,.0])];TR=[rs[1],el+A([.03,.04,.03]),rs[1],kn+A([.0,.045,.045]),kn+A([.0,.05,.03]),cn+A([.05,.0,.05])]
    i=min(4,int(q));t=min(1.,q-i);t=t*t*(3-2*t);tl=TL[i]*(1-t)+TL[i+1]*t;tr=TR[i]*(1-t)+TR[i+1]*t;lift=.10*math.sin(math.pi*t);tl=tl+UPV*lift*(np.linalg.norm(TL[i]-TL[i+1])>.12);tr=tr+UPV*lift*(np.linalg.norm(TR[i]-TR[i+1])>.12)
    # only the arms are in view: the shoulders stay just below the picture
    SX=[-.40,-.52,-.52,-.40,-.40,-.62];sx=SX[i]*(1-t)+SX[i+1]*t;m.kneel((sx,0,.62),180,lean=42);sh=(m.at('upperarm01.L')+m.at('upperarm01.R'))/2;m.root=m.root+A([sx,.50,.350])-sh;m.go()
    for _ in range(2):
        m.hand('L',tl,nrm(A([-.12,-.45,-.9])),nrm(A([.1,-1,-.1])),None,'hold' if .4<q<4.4 else 'relax',palmk=.75);m.hand('R',tr,nrm(A([.12,-.45,-.9])),nrm(A([-.1,-1,-.1])),None,'hold' if .4<q<1.6 or q>2.4 else 'relax',palmk=.75);m.go()
    v.dress();o0=set(bpy.data.objects);m.dress(headless=True,shoes=False);armsonly(m,[o for o in bpy.data.objects if o not in o0])
def armsonly(m,O):
    import bmesh
    SG=[(A(B(m.at(a+sd))),A(B(m.at(b+sd))),r) for sd in('.L','.R') for a,b,r in(('upperarm01','lowerarm01',.088),('lowerarm01','wrist',.080),('wrist','finger3-1',.10),('finger3-1','finger3-3',.09))]
    for o in O:
        if o.type!='MESH': continue
        b=bmesh.new();b.from_mesh(o.data);P=np.array([v.co for v in b.verts]);keep=np.zeros(len(P),bool)
        dd=lambda a,c:np.linalg.norm(P-a-np.clip(((P-a)@(c-a))/((c-a)@(c-a)),0,1)[:,None]*(c-a),axis=1);ds=np.min([dd(a,c) for a,c,r in SG],0);keep=(ds<.17)&(ds<dd(A(B(m.at('root'))),A(B(m.at('neck01'))))-.015)
        bmesh.ops.delete(b,geom=[v for v,k in zip(b.verts,keep) if not k],context='VERTS');b.to_mesh(o.data);b.free()
def front_(p): return nrm(p.R[BI['spine01']]@A([0,0,1.]))
