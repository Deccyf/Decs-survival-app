# The game's road: hills for each season, the road itself, the places on the way, and everyone who walks it.
# python3 road.py OUT pxPerUnit spp key...
# One drawing unit is 1/27.6 of a metre where people walk (14 m from the camera). The horizon is at 112 and feet are at 180.
import sys,os,math,json
import numpy as np
from sets import *
from acts import *
from folk import *
import folk,cv2
F0=386.;EYE=2.46;HZ=112.;D0=14.
Y=lambda d:HZ+F0*EYE/d              # where the ground is drawn at a distance
DY=lambda y:F0*EYE/(y-HZ)           # and how far away a drawn line of ground is
def frame(s,x0,x1,y0,y1,k,xc=0.):
    """a level camera at (xc) that covers this part of the drawing"""
    s.w,s.h=int(round((x1-x0)*k)),int(round((y1-y0)*k));s.cam((xc,EYE,D0),(xc,EYE,0),F0/(x1-x0)*36);c=s.co.data;c.sensor_fit='HORIZONTAL';c.shift_x=(x0+x1)/2/(x1-x0);c.shift_y=(HZ-(y0+y1)/2)/(x1-x0);c.clip_end=20000
    s.S.render.film_transparent=True;s.S.render.image_settings.color_mode='RGBA'
LIGHT={'spring':((-2.,2.6,1.1),3.6,(1,.93,.80),.85),'summer':((-1.8,3.,1.2),4.2,(1,.92,.78),.85),'autumn':((-2.6,1.7,1.),3.8,(1,.84,.62),.80),'winter':((-2.6,1.5,1.),2.4,(1,.90,.78),.85),'snow':((-2.4,2.,1.),2.2,(1,.95,.90),.95)}
def light(s,k='summer',soft=3.):
    f,p,c,a=LIGHT[k];s.sky('kloofendal_48d_partly_cloudy_puresky',a,rot=40);s.sun(f,p,c,soft);s.expo=.12
def haze(d,c,mx=.92):
    """everything further off goes paler and bluer"""
    for m in bpy.data.materials:
        if not m.use_nodes: continue
        nt=m.node_tree;o=next((n for n in nt.nodes if n.type=='OUTPUT_MATERIAL' and n.inputs[0].links),None)
        if not o or 'hz' in m: continue
        m['hz']=1;src=o.inputs[0].links[0].from_socket;e=nt.nodes.new('ShaderNodeEmission');e.inputs[0].default_value=(*lin(hx(c)),1);e.inputs[1].default_value=.95;cd=nt.nodes.new('ShaderNodeCameraData');a=nt.nodes.new('ShaderNodeMath');a.operation='DIVIDE';a.inputs[1].default_value=-d;b=nt.nodes.new('ShaderNodeMath');b.operation='EXPONENT';q=nt.nodes.new('ShaderNodeMath');q.operation='MULTIPLY_ADD';q.inputs[1].default_value=-mx;q.inputs[2].default_value=mx;lp=nt.nodes.new('ShaderNodeLightPath');z=nt.nodes.new('ShaderNodeMath');z.operation='MULTIPLY';mix=nt.nodes.new('ShaderNodeMixShader');L=nt.links.new
        L(cd.outputs['View Distance'],a.inputs[0]);L(a.outputs[0],b.inputs[0]);L(b.outputs[0],q.inputs[0]);L(q.outputs[0],z.inputs[0]);L(lp.outputs['Is Camera Ray'],z.inputs[1]);L(z.outputs[0],mix.inputs[0]);L(src,mix.inputs[1]);L(e.outputs[0],mix.inputs[2]);L(mix.outputs[0],o.inputs[0])
def grade(f,out,k=1.,sat=1.06):
    """colour and a little contrast, and tidy edges"""
    im=cv2.imread(f,cv2.IMREAD_UNCHANGED).astype(np.float32)/(65535. if cv2.imread(f,cv2.IMREAD_UNCHANGED).dtype==np.uint16 else 255.);a=im[:,:,3:];x=im[:,:,:3];x=np.clip(x,0,1);x=x+(x-.5)*.10*(1-abs(2*x-1));g=x.mean(2,keepdims=True);x=g+(x-g)*sat;x=x*np.array([.975,1.,1.025],np.float32);x=np.clip(x,0,1)
    # carry colour out past the edge so nothing dark shows round it
    w=(a>.5).astype(np.float32);b=cv2.GaussianBlur(x*w,(0,0),3)/np.maximum(cv2.GaussianBlur(w,(0,0),3)[:,:,None] if cv2.GaussianBlur(w,(0,0),3).ndim==2 else cv2.GaussianBlur(w,(0,0),3),1e-3);x=np.where(a<.04,b,x);cv2.imwrite(out,(np.concatenate([np.clip(x,0,1),a],2)*255+.5).astype(np.uint8))
def shoot(s,out,spp,k=1.):
    s.render(out+'.t.png',spp,s.w);grade(out+'.t.png',out);os.remove(out+'.t.png');print('FRAME',os.path.basename(out),flush=True)
# ---------------------------------------------------------------- trees that can be planted by the hundred
TREE={}
def strip(o,keepleaf,leafc=None):
    """takes the leaves off (or recolours them)"""
    me=o.data;ix=[i for i,m in enumerate(me.materials) if m and any(q in m.name.lower() for q in('leaf','leaves','twig','needle','foliage'))]
    return ix
def treekind(s,name,season):
    """loads one tree as a set of pieces to copy"""
    b4=set(bpy.data.objects);ms=s.model(name,(0,0,0),0);dim=s.dim;info=[(o.name,len(o.data.polygons),[m.name for m in o.data.materials]) for o in ms];return ms,dim,info
if __name__=='__main__' and len(sys.argv)>1 and sys.argv[1]=='probe':
    for n in sys.argv[2:]:
        s=Shot();ms,d,i=treekind(s,n,'summer');print('PROBE',n,[round(float(x),2) for x in d],i[:6],len(i),flush=True)
# ---------------------------------------------------------------- a broadleaf tree, grown branch by branch
def tubes(P0,P1,R0,R1,n=5):
    """many tapered twigs in one mesh"""
    P0,P1=A(P0),A(P1);d=P1-P0;d/=np.linalg.norm(d,axis=1)[:,None]+1e-9;a=np.cross(d,np.where(np.abs(d[:,1:2])>.9,A([1.,0,0]),A([0,1.,0])));a/=np.linalg.norm(a,axis=1)[:,None]+1e-9;b=np.cross(d,a);t=np.linspace(0,2*np.pi,n,endpoint=False);c=np.cos(t)[None,:,None]*a[:,None]+np.sin(t)[None,:,None]*b[:,None]
    V=np.concatenate([P0[:,None]+c*A(R0)[:,None,None],P1[:,None]+c*A(R1)[:,None,None]],1).reshape(-1,3);k=np.arange(len(P0))[:,None]*2*n;i=np.arange(n)[None,:];j=(i+1)%n;F=np.stack([k+i,k+j,k+j+n,k+i+n],2).reshape(-1,4);return V,F
def growtree(seed,H=10.,spread=1.,leaves=26000,shape='oak'):
    rs=np.random.RandomState(seed);S=[];tips=[]
    def go(p,d,L,r,lev):
        n=3 if lev<3 else 2;q=p
        for k in range(n):
            d=nrm(d+rs.normal(size=3)*(.10+.05*lev)+UPV*(.05 if lev else .02));e=q+d*L/n;r1=r*(1-.16*(1 if lev else .6));S.append((q,e,r,r1));q,r=e,r1
            if lev>=1 and lev<5 and k<n-1 and rs.rand()<.75: side(q,d,L*.62,r*.55,lev+1)
        if lev>=5 or r<.012: tips.append((q,L));return
        m=(4 if lev==0 else 2+(rs.rand()<.55))
        for a in range(m): side(q,d,L*rs.uniform(.66,.84),r*(.62 if m>2 else .72),lev+1,a/m*6.28)
        if lev>=3: tips.append((q,L))
    def side(q,d,L,r,lev,a=None):
        a=rs.uniform(0,6.28) if a is None else a+rs.uniform(-.4,.4);u=nrm(np.cross(d,A([.3,.1,1.])));w=np.cross(d,u);t=(.62 if lev==1 else .55)*spread*(1.15 if shape=='oak' else .7)*rs.uniform(.7,1.25);go(q,nrm(d*math.cos(t)+(u*math.cos(a)+w*math.sin(a))*math.sin(t)),L,r,lev)
    go(A([0.,-.1,0]),nrm(A([rs.normal()*.05,1,rs.normal()*.05])),H*(.22 if shape=='oak' else .30),H*.034,0)
    P0,P1,R0,R1=[A([x[i] for x in S]) for i in range(4)];T=A([t[0] for t in tips]);k=H/max(1e-6,T[:,1].max()+.3);P0,P1,T=P0*k,P1*k,T*k
    i=rs.randint(0,len(T),leaves);c=T[i]+rs.normal(size=(leaves,3))*H*.040*A([1,.75,1]);return (P0,P1,R0*k,R1*k),c,rs
LEAF={'spring':('#8fae3e','#a9c257','#6f9434'),'summer':('#4f7427','#648a33','#3d5f20'),'autumn':('#a8672a','#b98d38','#86451f'),'evergreen':('#2f4a2a','#3a5a30','#243c22')}
def treemesh(s,seed,season,H=10.,shape='oak',leaves=26000,lf=.16,tone=0):
    tw,c,rs=growtree(seed,H,1.,leaves,shape);b=scanned('tree_bark_03',1.2,tint='#6a5a48') if 0 else flat('#5b4c3d',.9);V,F=tubes(*tw,6 if H>6 else 5);O=[s.mesh(V,F,b,smooth=True,name='tw')]
    if season in LEAF:
        n=len(c);u=nrm_(rs.normal(size=(n,3))+A([0,.9,0]));t=nrm_(np.cross(u,rs.normal(size=(n,3))));w=np.cross(u,t);z=lf*rs.uniform(.6,1.25,n)[:,None]
        for q,cc in enumerate(LEAF[season]):
            I=np.arange(q,n,3);Q=np.stack([c[I]-t[I]*z[I],c[I]+w[I]*z[I]*.55,c[I]+t[I]*z[I],c[I]-w[I]*z[I]*.55],1).reshape(-1,3);O.append(s.mesh(Q,np.arange(len(Q)).reshape(-1,4),leafm(cc,tone),smooth=False,name='lv'))
    return O
def bushmesh(s,seed,season,H=3.,W=4.6,leaves=11000,lf=.13,tone=0):
    """a hedge plant: leaves down to the ground, no trunk to speak of"""
    rs=np.random.RandomState(seed);O=[];B_=[(rs.uniform(-W*.34,W*.34),rs.uniform(H*.30,H*.62),rs.uniform(-.5,.5),rs.uniform(.30,.42)*H) for _ in range(9)];b=flat('#5b4c3d',.9);g=A(B_);i=rs.randint(0,len(g),260);u=nrm_(rs.normal(size=(260,3)));e=g[i,:3]+u*g[i,3:]*A([1.15,1.,1.]);e[:,1]=np.maximum(e[:,1],.1);r=np.stack([e[:,0]*.35+rs.normal(size=260)*.25,np.zeros(260)-.05,e[:,2]*.3],1);V,F=tubes(r,e,np.full(260,.022),np.full(260,.006),4);O.append(s.mesh(V,F,b,name='tw'))
    if season in LEAF:
        i=rs.randint(0,len(g),leaves);u=nrm_(rs.normal(size=(leaves,3)));c=g[i,:3]+u*(g[i,3:]*rs.uniform(.72,1.04,leaves)[:,None])*A([1.2,1.,1.]);c[:,1]=np.maximum(c[:,1],rs.uniform(0,.25,leaves));w=nrm_(u+rs.normal(size=u.shape)*.6);t=nrm_(np.cross(w,rs.normal(size=u.shape)));q_=np.cross(w,t);z=lf*rs.uniform(.6,1.25,leaves)[:,None]
        for q,cc in enumerate(LEAF[season]): I=np.arange(q,leaves,3);Q=np.stack([c[I]-t[I]*z[I],c[I]+q_[I]*z[I]*.55,c[I]+t[I]*z[I],c[I]-q_[I]*z[I]*.55],1).reshape(-1,3);O.append(s.mesh(Q,np.arange(len(Q)).reshape(-1,4),leafm(cc,tone),smooth=False,name='lv'))
    return O
def sheep(s,seed=1):
    rs=np.random.RandomState(seed);w=flat('#d9d3c4',.95);d=flat('#2c2622',.8);O=[];n=0
    for c,r in(((0,.62,0),(.46,.30,.27)),((-.25,.60,0),(.26,.28,.25)),((.25,.64,0),(.26,.27,.24))): O.append(ell(s,c,r,w))
    O.append(ell(s,(.56,.74,0),(.17,.11,.085),d));[O.append(ell(s,(x,.20,z),(.038,.24,.038),d)) for x in(-.28,.26) for z in(-.11,.11)];return O
def ell(s,c,r,m,n=20):
    a=np.linspace(0,np.pi,n//2+1);b=np.linspace(0,2*np.pi,n,endpoint=False);V=[(c[0]+r[0]*math.cos(p)*1.,c[1]+r[1]*math.sin(p)*math.cos(q),c[2]+r[2]*math.sin(p)*math.sin(q)) for p in a for q in b];F=[[i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j] for i in range(len(a)-1) for j in range(n)];return s.mesh(V,F,m)
def nrm_(x): return x/(np.linalg.norm(x,axis=1)[:,None]+1e-9)
def leafm(c,tone=0):
    m=Mat('leaf');q=lin(hx(c))*(1+tone);m.I['Base Color'].default_value=(*q,1);m.I['Roughness'].default_value=.55;m.I['Specular IOR Level'].default_value=.25;t=m.N('ShaderNodeBsdfTranslucent');t.inputs[0].default_value=(*np.clip(q*A([1.5,1.5,.7]),0,1),1);x=m.N('ShaderNodeMixShader');x.inputs[0].default_value=.35;o=m.nt.nodes['Material Output'];m.L(m.b.outputs[0],x.inputs[1]);m.L(t.outputs[0],x.inputs[2]);m.L(x.outputs[0],o.inputs[0]);return m.m
def plant(s,objs,at,rot=0,k=1.,ky=None):
    """another copy of a tree"""
    for o in objs:
        n=o.copy();n.matrix_world=Matrix.Translation(B(at))@Matrix.Rotation(math.radians(rot),4,'Z')@Matrix.Diagonal((k,k,ky or k,1));s.S.collection.objects.link(n)
def park(objs):
    for o in objs: o.location=(0,0,-500)
# ---------------------------------------------------------------- the hills
FIELD={'spring':['#7f9f3f','#6f9438','#8fa94a','#5f8a34','#a3a052','#c9b92e','#7a9a44'],'summer':['#8f9a45','#c2a552','#6f8c3a','#cbb264','#7d9440','#b5a04c','#5f7f34'],'autumn':['#8a7444','#a0854c','#7f8240','#6b5238','#97894a','#73793a','#b2935a'],'winter':['#76804c','#6a5a44','#808652','#5c4d3b','#878458','#6f7a48','#75654c'],'snow':['#e6ebf0','#dfe5ec','#eceff2','#d9dfe6','#e3e8ee','#cfd6dc','#e8ecf0']}
HAZE={'spring':'#bdd2de','summer':'#b9cfdd','autumn':'#dccbb2','winter':'#c6cdd0','snow':'#d3dce3'}
def far(se,out,k,spp):
    X0,X1,Y0,Y1=-170,560,46,172;s=Shot();frame(s,X0,X1,Y0,Y1,k);light(s,se,1.2);rs=np.random.RandomState(4);snow=se=='snow'
    N=lambda sx,seed:(lambda G:lambda x,z:ndi.map_coordinates(G,[(np.asarray(z)/sx)%256,(np.asarray(x)/sx)%256],order=3,mode='grid-wrap'))(ndi.gaussian_filter(np.random.RandomState(seed).normal(size=(256,256)),1.0,mode='wrap')*3.5)
    n1,n2,n3=N(150.,1),N(60.,2),N(14.,3)
    def hgt(x,z):
        d=D0-z;r=np.clip((d-70)/500,0,1);r=r*r*(3-2*r);e=np.clip((d-420)/900,0,1);return r*(16+n1(x,z)*13+n2(x,z)*2.6)+e*e*(3-2*e)*(46+n1(x*.55+900,z*.35)*30)+np.clip((d-26)/60,0,1)*n3(x,z)*.10
    nu,nd=700,230;U=np.linspace(X0-14,X1+14,nu)/F0;Dd=np.geomspace(24,2600,nd);UU,DD=np.meshgrid(U,Dd);XX=UU*DD;ZZ=D0-DD;HH=hgt(XX,ZZ);V=np.stack([XX,HH,ZZ],2).reshape(-1,3);i=np.arange(nu*nd).reshape(nd,nu);F=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],2).reshape(-1,4);uv=np.stack(np.meshgrid(np.linspace(0,1,nu),np.linspace(0,1,nd)),2).reshape(-1,2)
    # the patchwork, painted straight onto the hills
    tw,th=3000,1500;tu=np.linspace(U[0],U[-1],tw);td=np.geomspace(24,2600,th);tx,tz=np.meshgrid(tu,td);wx=tx*tz;wz=D0-tz
    C=np.random.RandomState(11);cs=np.stack([C.uniform(-3200,3200,2600),C.uniform(-2800,40,2600)],1);cs=cs*A([1,1.]);T=cKDTree(cs*A([1.,.72]));wq=lambda x,z:np.stack([(np.asarray(x)+n2(x,z)*9).ravel(),((np.asarray(z)+n2(np.asarray(z),x)*9)*.72).ravel()],1)
    dd,ii=T.query(wq(wx,wz),k=2);cid=ii[:,0].reshape(th,tw);ed=(dd[:,1]-dd[:,0]).reshape(th,tw)/2
    pal=lin(np.array([hx(c) for c in FIELD[se]]));pc=pal[C.randint(0,len(pal),2600)];home=T.query(wq(np.array([0.,30.]),np.array([-40.,-60.])),k=1)[1];pc[home]=pal[0];img_=pc[cid];ang=C.uniform(0,3.14,2600)[cid];rows=np.sin((wx*np.cos(ang)+wz*np.sin(ang))*(6.28/7.))*np.clip(1-tz/500,0,1);img_=img_*(1+.05*rows*(C.rand(2600)[cid]>.4))[:,:,None]
    q8=np.random.RandomState(8);g1=ndi.gaussian_filter(q8.normal(size=wx.shape),(.8,1.6));g1/=g1.std();g2=ndi.gaussian_filter(q8.normal(size=wx.shape),(3,14));g2/=g2.std();g3=ndi.gaussian_filter(q8.normal(size=wx.shape),(14,60));g3/=g3.std();f_=np.clip(1.15-tz/420,.15,1);nz=n3(wx,wz)*.10+n2(wx,wz)*.09+(g1*.17+g2*.10+g3*.07)*f_*(1 if not snow else .30);img_=img_*(.70 if not snow else .97)*np.exp(nz)[:,:,None];img_=img_*(1+(g3*.05*f_)[:,:,None]*A([1.,-.2,-.8]));hed=np.clip(1-(ed-.8)/1.2,0,1)*(tz>95);hc=lin(hx('#39482a' if not snow else '#8d8f86'));img_=img_*(1-hed[:,:,None]*.8)+hc*hed[:,:,None]*.8
    im=bpy.data.images.new('fields',tw,th,float_buffer=True);im.colorspace_settings.name='Non-Color';im.pixels.foreach_set(np.concatenate([np.clip(img_,0,1),np.ones((th,tw,1))],2).astype(np.float32).ravel());m=Mat('fields');t=m.N('ShaderNodeTexImage');t.image=im;t.extension='EXTEND';m.L(m.co('UV').outputs[0] if hasattr(m.co('UV'),'outputs') else m.co('UV'),t.inputs[0]);m.L(t.outputs[0],m.I['Base Color']);m.I['Roughness'].default_value=.95 if not snow else .6;m.I['Specular IOR Level'].default_value=.1
    s.mesh(V,F,m.m,uv,F)
    # trees in the hedges, on the skyline and in little woods
    ls='none' if se in('winter','snow') else se;K=[treemesh(s,3,ls,11,'oak',30000,.20),treemesh(s,5,ls,13,'ash',30000,.20,.12),treemesh(s,9,ls,9,'oak',24000,.19,-.12),treemesh(s,14,ls,12,'oak',28000,.21,.05)];bu=[bushmesh(s,21+q,ls if q else 'evergreen',2.6+.5*q,4.8,11000,.13,-.05) for q in range(3)];ev=treemesh(s,33,'evergreen',14,'ash',30000,.17);[park(o) for o in K+bu+[ev]]
    def put(x,z,ob,k): plant(s,ob,(x,float(hgt(np.array([x]),np.array([z]))[0])-.15*k,z),rs.uniform(0,360),k*rs.uniform(.85,1.15),k*rs.uniform(.85,1.1))
    n=90000;d=np.exp(rs.uniform(np.log(95),np.log(1500),n));x=rs.uniform(U[0],U[-1],n)*d;z=D0-d;q,_=T.query(wq(x,z),k=2);e=(q[:,1]-q[:,0])/2;on=e<1.6;cnt=0
    for a,b,dd_ in zip(x[on],z[on],d[on]):
        u=a/dd_*F0
        if dd_<140 and 150<u<430: continue
        if rs.rand()<min(1.,(dd_/300)**1.1): put(a,b,bu[rs.randint(3)],.7+.35*rs.rand());cnt+=1
        if rs.rand()<.10*min(1,(dd_/420)): put(a,b,K[rs.randint(4)] if rs.rand()<.9 else ev,rs.uniform(.7,1.1));cnt+=1
    w=N(230.,17);n=5200;d=rs.uniform(230,1700,n);x=rs.uniform(U[0],U[-1],n)*d;z=D0-d;on=w(x,z)>1.05
    for a,b in zip(x[on],z[on]): put(a,b,K[rs.randint(4)] if rs.rand()<.86 else ev,rs.uniform(.8,1.2));cnt+=1
    # a few big ones near the road, clear of where the stops stand
    for u,d_,j,k_ in((-150,58,0,1.),(-96,74,1,.95),(-40,96,2,1.05),(8,62,3,.92),(64,88,0,.9),(118,110,1,.9),(152,150,2,1.),(438,66,1,1.),(486,92,3,1.),(540,60,0,1.05)): put(u/F0*d_,D0-d_,K[j],k_)
    for u,d_ in [(rs.uniform(-168,170),rs.uniform(42,80)) for _ in range(34)]+[(rs.uniform(420,556),rs.uniform(42,80)) for _ in range(22)]: put(u/F0*d_,D0-d_,bu[rs.randint(3)],rs.uniform(.5,1.0))
    sh=sheep(s);park(sh)
    for _ in range(17):
        d_=rs.uniform(84,150);u=rs.uniform(170,330) if rs.rand()<.65 else rs.uniform(-120,150);x=u/F0*d_;plant(s,sh,(x,float(hgt(np.array([x]),np.array([D0-d_]))[0]),D0-d_),rs.choice([0,170,20,200,40]),rs.uniform(.9,1.1))
    print('trees',cnt,flush=True);haze({'spring':1500,'summer':1400,'autumn':900,'winter':900,'snow':800}[se],HAZE[se]);shoot(s,out,spp)
def run(O,k,spp,key):
    os.makedirs(O,exist_ok=True);out=f'{O}/{key}.png';a,_,b=key.partition('-')
    if a=='far': far(b,out,k,spp)
    elif a in EXTRA: EXTRA[a](b,out,k,spp)
EXTRA={}
