# the long haul: things
from acts import *
from core2 import paper,lathe_to,blister,pillbox
from core4 import desk,steam,biro,bottle
from sk1 import *
def barkm(): return scanned('bark_brown_02' if 'bark_brown_02' in IDX else [k for k in IDX if 'bark' in k and 'debris' not in k][0],.30,box=True)
def endgrain():
    def f(d,q,I):
        W=I.width;d.rectangle([0,0,W,W],fill='#d9b98a');rs=np.random.RandomState(3)
        for i in range(26,0,-1): r=W*.49*i/26;c=int(200+18*rs.rand());d.ellipse([W/2-r+rs.uniform(-3,3),W/2-r+rs.uniform(-3,3),W/2+r,W/2+r],fill=(c,int(c*.80),int(c*.56)),outline=(165,122,78),width=2)
        for a in(.3,2.2,4.1): d.line([(W/2,W/2),(W/2+math.cos(a)*W*.44,W/2+math.sin(a)*W*.44)],fill='#8a6238',width=4)
    return picmat(art('endg',420,420,f),.8)
def log(s,a,b,r,split=0,seed=0,bm=None,em=None):
    """a log from a to b. split: 0 whole, 2 half, 4 quarter"""
    a,b=A(a,float),A(b,float);d=nrm(b-a);L=np.linalg.norm(b-a);X,U,N=frame(d);rs=np.random.RandomState(seed);bm=bm or barkm();em=em or endgrain();t0=rs.uniform(0,6.28);n=28;ang=np.linspace(0,2*np.pi/(split or 1),n+1) if split else np.linspace(0,2*np.pi,n+1);rr=r*(1+.05*np.sin(ang*3+seed)+.03*np.sin(ang*7+2*seed));P=lambda t,k,h:a+d*h+(X*math.cos(t+t0)+U*math.sin(t+t0))*k;m=8;V=[P(t,k*(1+.015*math.sin(h*40+t*3)),h) for h in np.linspace(0,L,m) for t,k in zip(ang,rr)];i=np.arange(n);s.mesh(V,np.concatenate([np.stack([q*(n+1)+i,q*(n+1)+i+1,(q+1)*(n+1)+i+1,(q+1)*(n+1)+i],1) for q in range(m-1)]),bm)
    for h,fl in((-.0002,1),(L+.0002,0)):
        V=[a+d*h]+[P(t,k,h) for t,k in zip(ang,rr)];uv=[(.5,.5)]+[(.5+.48*math.cos(t+t0),.5+.48*math.sin(t+t0)) for t in ang];F=np.stack([0*i,1+i,2+i,2+i],1) if not fl else np.stack([0*i,2+i,1+i,1+i],1);s.mesh(V,F,em,uv,F,smooth=False)
    if split:
        wm=scanned('WoodFloor040',.5,box=True)
        for t,k in((ang[0],rr[0]),(ang[-1],rr[-1])): V=[a,b,P(t,k,L),P(t,k,0)];s.mesh(V,[[0,1,2,3]],wm,smooth=False)
def garden(s,cam,to,lens=42,ground='forrest_ground_01',sky='greenwich_park_02',rot=60,sun=(-2,3,1.6),turf_=None,strength=.95): s.cam(cam,to,lens);outdoors(s,sky,ground,rot=rot,strength=strength,sun=sun);turf_ and turf(s,*turf_)
@pic('dead@lg-wood')
def _(s,L):
    garden(s,(.25,.62,.95),(.0,.08,-.05),42);turf(s,-1.6,1.6,-2.2,.6,40000,'#5a6a33',.05,avoid=lambda x,z:(abs(x)<.52)&(abs(z)<.30));s.model('dry_branches_medium_01',(0,.0,-.05),20,size=1.0);[s.model('3DStick001',(-.2+i*.11,.02+.02*(i%2),.06-.05*i),60+i*17,size=.42) for i in range(4)]
@pic('split@lg-wood')
def _(s,L):
    garden(s,(.35,.92,1.30),(.0,.30,-.05),42);turf(s,-2.2,2.2,-2.6,.9,60000,'#5a7a33',.05,avoid=lambda x,z:(x*x+z*z<.12));s.model('tree_stump_01',(-.02,0,-.08),20,size=.62);t=s.dims('tree_stump_01');y=t[2]*.62/max(t);bm,em=barkm(),endgrain();log(s,(.02,y*.96,-.06),(.03,y*.96+.30,-.05),.075,2,1,bm,em);s.model('wooden_axe',(.42,.02,.18),-35,size=.70,tilt=82)
    for i,(x,z,a) in enumerate(((-.52,.18,20),(-.44,.32,-15),(.10,.42,70),(-.62,-.02,50))): d=A([math.cos(math.radians(a)),0,math.sin(math.radians(a))])*.15;c=A([x,.05,z]);log(s,c-d,c+d,.070,(2,4,4,2)[i],i+5,bm,em)
    L.tag((146,20),'Under 10 cm thick',10.5)
@pic('stack@lg-wood')
def _(s,L):
    garden(s,(.55,.98,1.75),(.0,.48,-.35),40);turf(s,-3,3,-3,1.2,80000,'#5a7a33',.05,avoid=lambda x,z:(abs(x)<.95)&(abs(z+.35)<.30));bm,em=barkm(),endgrain();w=scanned('WoodFloor034',.7);rs=np.random.RandomState(2);[s.box((0,.07,z),(1.75,.10,.08),w) for z in(-.50,-.20)];[s.box((x,.55,z),(.06,1.10,.06),w) for x in(-.90,.90) for z in(-.50,-.20)];row=0;y=.185
    while y<.92:
        x=-.80+(.06 if row%2 else 0)
        while x<.82: r=rs.uniform(.055,.075);log(s,(x,y+rs.uniform(-.006,.006),-.56+rs.uniform(-.02,.02)),(x,y,-.14+rs.uniform(-.02,.02)),r*1.04,[0,0,2,4][rs.randint(4)],rs.randint(999),bm,em);x+=.132
        y+=.112;row+=1
    s.mesh([[-1.05,1.10,.0],[1.05,1.10,.0],[1.05,1.24,-.70],[-1.05,1.24,-.70]],[[0,1,2,3]],scanned('corrugated_iron' if 'corrugated_iron' in IDX else 'WoodFloor034',.8),[[0,0],[2,0],[2,.7],[0,.7]],[[0,1,2,3]],smooth=False,solid=.018)
@pic('knock@lg-wood',sub=2)
def _(s,L):
    s.cam((.04,1.32,.72),(.0,1.16,-.05),46);s.sky('greenwich_park_02',1.,rot=60,res='2k');s.sun((-2,3,1.6),2.2);p=grown(s,'kai').stand((0,0,-.42),0);bm,em=barkm(),endgrain();a1,b1=A([-.24,1.05,.02]),A([-.02,1.20,.0]);a2,b2=A([.24,1.07,.02]),A([.03,1.24,.0]);log(s,a1,b1,.050,2,3,bm,em);log(s,a2,b2,.050,4,5,bm,em)
    for sd,a,b in(('R',a1,b1),('L',a2,b2)): c=a*.62+b*.38;d=nrm(b-a);p.hand(sd,c+A([0,-.035,.02]),nrm(A([0,.25,1])-d*(A([0,.25,1])@d)),nrm(A([0,1,-.1])),None,'grip',palmk=.72)
    p.go();p.dress(headless=True);L.say((150,24),'Knock!',(118,48),13)
@pic('sweep@lg-wood')
def _(s,L):
    s.cam((.55,.95,1.55),(.02,.42,-.55),40);living(s,5,back=-1.15,sofa=False,win=None,tab=False,plant=False,pic=False);woodstove(s,(-.16,0,-.78));pail(s,(.42,0,-.52),'#9aa3a8',.14,.27);heap(s,(.42,.16,-.52),.115,.05,'#8f8a84',3,flat('#8f8a84',.95));s.model('dustpan',(.12,0,-.05),-30,size=.34);tube(s,[(-.62,.02,-.02),(-.62,1.05,-.95)],.010,flat('#3a2418',.5),12);br=A([-.62,1.08,-.98]);rs=np.random.RandomState(1);P=[[br,br+nrm(rs.normal(size=3))*.13] for _ in range(420)];strands(s,A(P),.0012,.0009,flat('#22282c',.6))
@pic('butt@lg-water')
def _(s,L):
    s.cam((.55,1.15,1.95),(.0,.62,-.45),40);s.sky('greenwich_park_02',1.,rot=60,res='2k');s.sun((-1.2,3,2.2),2.6);s.floor(scanned('patio_tiles',1.6),size=30);s.wall(scanned('brick_wall_001',1.5),-6,6,-.85,3);s.model('barrel_03',(-.05,.18,-.42),30,size=.92);[s.box((-.05+x,.09,-.42),(.20,.18,.42),scanned('concrete_floor' if 'concrete_floor' in IDX else 'patio_tiles',.6)) for x in(-.22,.22)];pp=flat('#23282c',.35,coat=.2);tube(s,curve([(.62,2.6,-.78),(.62,1.55,-.78),(.60,1.38,-.76),(.30,1.22,-.60),(.10,1.16,-.46),(.06,1.05,-.44)],60),.034,pp,20);[s.box((.62,y,-.82),(.10,.03,.05),pp) for y in(1.7,2.3)];s.model('watering_can_metal_01',(.58,0,-.15),200,size=.42)
@pic('sand@lg-water')
def _(s,L):
    desk(s,(.05,.34,.80),(.0,.16,.0),44,'#8fa3a0',win=-.7);R=.085;lathe(s,[(0,.09),(R,.09),(R+.003,.094),(R+.003,.330),(R-.001,.330),(R-.001,.096),(0,.095)],(0,0,0),filmmat(.06),96);y=.096
    for h,tex,tint,sc in((.045,'gravel_concrete' if 'gravel_concrete' in IDX else 'forrest_ground_01','#8f8a80',.10),(.035,'gravel_floor' if 'gravel_floor' in IDX else 'forrest_ground_01','#a39a88',.16),(.095,[k for k in IDX if 'sand' in k and ('floor' in k or 'beach' in k or 'coast' in k)][0],'#d9bd8a',.22)): lathe(s,[(0,y),(R-.0015,y),(R-.0015,y+h),(0,y+h)],(0,0,0),scanned(tex,sc,tint=tint,box=True),96);y+=h
    lathe(s,[(0,y),(R-.0016,y),(R-.0016,y+.04),(0,y+.04)],(0,0,0),flat('#dbe6dc',.03,trans=.95,ior=1.33),96);w=scanned('WoodFloor040',.5);s.box((0,.082,0),(.26,.014,.22),w);[s.box((x,.041,z),(.02,.082,.02),w) for x in(-.11,.11) for z in(-.09,.09)];tube(s,[(0,.09,0),(0,.066,0)],.006,flat('#c9cdd0',.3,metal=1),12);stream(s,(0,.066,0),.030,.0022);lathe(s,[(0,0),(.040,0),(.044,.055),(.0425,.055),(.0385,.004),(0,.004)],(0,.0005,0),filmmat(.06));lathe(s,[(0,.0045),(.039,.0045),(.0405,.028),(0,.028)],(0,0,0),flat('#eaf6fb',.02,trans=1.,ior=1.33));L.tag((150,58),'Sand',11);L.tag((150,86),'Gravel',11)
@pic('label2@lg-water')
def _(s,L):
    s.cam((.15,.55,1.05),(.0,.20,-.05),44);studio(s,'#8fa3a0','WoodFloor040',back=-.7)
    for x,c,t,tc in((-.20,'#c9562a','RAW','#c62a1c'),(.20,'#2a6fa0','SAFE','#187253')): jerry(s,(x,0,-.06),c,t,tc)
def jerry(s,at,c,t,tc,k=1.):
    a=A(at,float);m=flat(c,.42,coat=.15,sss=.1);s.box(tuple(a+A([0,.15,0])*k),(.27*k,.30*k,.17*k),m,bevel=.030*k);tube(s,curve([a+A([-.075,.295,0])*k,a+A([-.06,.345,0])*k,a+A([.03,.345,0])*k,a+A([.045,.295,0])*k],24),.0125*k,m,16);lathe(s,[(0,0),(.026*k,0),(.026*k,.028*k),(.022*k,.032*k),(0,.032*k)],a+A([.095,.298,0])*k,flat('#f4f4f1',.4));slab(s,a+A([0,.14,.0862])*k,(0,0,1),(0,1,0),.18*k,.10*k,.001,flat('#fbfaf6'),r=.006,facemat=picmat(art('jr'+t,360,200,lambda d,q,I:(d.rectangle([0,0,I.width,I.height],fill='#fbfaf6'),ctext(d,180,100,t,96,tc,q))),.6))
@pic('pot@off-water','pot@lg-water','kid10@lg-cook','boil10@lg-cook')
def _(s,L):
    s.cam((.05,1.36,-.02),(.0,.96,-.62),46);living(s,5,back=-1.0,sofa=False,win=None,tab=False,plant=False,pic=False);s.model('electric_stove',(.10,0,-.66),0);t=s.dims('electric_stove');y=t[2]*1.0;y=.868;c=A([-.02,y,-.52]);pan(s,c,.115,.11,'#c4c9cc');lathe(s,[(0,.082),(.1125,.082)],c,WATERTOP((.80,.86,.86)),96);rs=np.random.RandomState(3+int(mv('ph')*12));w=flat('#fbfeff',.05,trans=.35,ior=1.15,coat=1.,sss=.3);[ball(s,c+A([math.cos(a)*r,.0815,math.sin(a)*r]),rs.uniform(.0025,.008),w,(1,.62,1),12) for a,r in zip(rs.uniform(0,6.28,150),.108*np.sqrt(rs.rand(150)))];steam(s,c+A([0,.10,0]),.34,.10,.22)
def pan(s,c,r,h,col='#c4c9cc',lid=False,enamel=False):
    m=flat(col,.22,metal=0 if enamel else 1,coat=.6 if enamel else 0);lathe(s,[(0,0),(r*.96,0),(r,.006),(r,h),(r+.004,h+.002),(r+.004,h+.005),(r-.002,h+.004),(r-.003,.008),(0,.007)],c,m,96)
    for q in(-1,1): tube(s,curve([c+A([q*r,h*.80,-.030]),c+A([q*(r+.030),h*.82,-.028]),c+A([q*(r+.034),h*.82,0]),c+A([q*(r+.030),h*.82,.028]),c+A([q*r,h*.80,.030])],30),.006,flat('#23282c',.4),14)
    if lid: lathe(s,[(r+.006,h+.006),(r+.002,h+.012),(r*.6,h+.026),(.02,h+.032),(0,h+.032)][::-1],c,m,96);lathe(s,[(0,h+.031),(.010,h+.032),(.010,h+.044),(.022,h+.050),(.020,h+.060),(0,h+.062)],c,flat('#23282c',.35,coat=.3))
@pic('beds@lg-soil')
def _(s,L):
    garden(s,(.25,2.15,2.35),(.0,.05,-.10),38);turf(s,-3.2,3.2,-3.,1.8,90000,'#5a7a33',.04,avoid=lambda x,z:(abs(abs(x)-.62)<.56)&(abs(abs(z+.1)-.52)<.45));w=scanned('WoodFloor034',.8);so=scanned('dirt' if 'dirt' in IDX else 'brown_mud_leaves_01' if 'brown_mud_leaves_01' in IDX else 'forrest_ground_01',.7,tint='#4a3424')
    for i,(x,z) in enumerate(((-.62,-.62),(.62,-.62),(-.62,.42),(.62,.42))):
        [s.box((x,.085,z+q*.41),(1.06,.17,.035),w) for q in(-1,1)];[s.box((x+q*.53,.085,z),(.035,.17,.85),w) for q in(-1,1)];soil(s,(x,.12,z),1.02,.80,so,i);rs=np.random.RandomState(i)
        for r in np.linspace(-.27,.27,3):
            for k in np.linspace(-.40,.40,6 if i!=1 else 5): plantlet(s,(x+k+rs.uniform(-.02,.02),.13,z+r),i,rs)
    [L.tag(p,t,13) for p,t in(((56,46),'1'),((136,46),'2'),((38,98),'3'),((158,98),'4'))]
def soil(s,c,w,d,m,seed=0,ridges=0,h=.03):
    rs=np.random.RandomState(seed);nx,nz=90,70;X,Z=np.meshgrid(np.linspace(-.5,.5,nx),np.linspace(-.5,.5,nz));hn=.022 if ridges else h;Y=ndi.gaussian_filter(rs.normal(size=X.shape),2)*hn*3+ndi.gaussian_filter(rs.normal(size=X.shape),.8)*hn*.5+(ridges and h*1.15*np.cos(Z*2*np.pi*ridges)+h*1.15);V=np.stack([X*w,Y,Z*d],-1).reshape(-1,3)+A(c);i=np.arange(nx*nz).reshape(nz,nx);F=np.stack([i[1:,:-1].ravel(),i[1:,1:].ravel(),i[:-1,1:].ravel(),i[:-1,:-1].ravel()],1);uv=np.stack([X.ravel()*w,Z.ravel()*d],1);return s.mesh(V,F,m,uv,F,sub=1)
def leafm(c,c2=None):
    m=Mat('leaf');u=m.co('UV');sp=m.N('ShaderNodeSeparateXYZ');m.L(u,sp.inputs[0]);w=m.N('ShaderNodeMath',operation='SUBTRACT');m.L(sp.outputs[0],w.inputs[0]);w.inputs[1].default_value=.5;ab=m.N('ShaderNodeMath',operation='ABSOLUTE');m.L(w.outputs[0],ab.inputs[0]);rib=m.rng(ab.outputs[0],.0,.035,1,0);nz=m.noise(30,3);a=tuple(lin(hx(c)));b=tuple(lin(hx(c2 or '#b7c98a')));col=m.mix(m.mix(a,tuple(A(a)*1.5),nz,'MIX'),b,rib,'MIX');m.L(col,m.I['Base Color']);m.I['Roughness'].default_value=.45;m.I['Subsurface Weight'].default_value=.25;m.I['Subsurface Radius'].default_value=(.004,.008,.002);m.L(m.bump(m.noise(55,4),.5,.004),m.I['Normal']);return m.m
def leaf(s,base,dirn,L,W,m,curl=.5,wav=.12,seed=0,up=None,fr=5,n=16,k=9):
    """one leaf: a stalk side at base, growing along dirn and bending over"""
    rs=np.random.RandomState(seed);d=nrm(dirn);side=nrm(np.cross(d,UPV)) if abs(d[1])<.98 else A([1.,0,0]);nn=np.cross(side,d);V=[];U=[]
    for i in range(n):
        t=i/(n-1);a=curl*t*t*1.6;c=A(base)+d*L*(t-.12*a*t)+nn*0-UPV*L*a*t*.42;w=W*(math.sin(math.pi*min(1,t*.96+.03)**.75))**.8*(1-.10*t)
        for j in range(k): v=j/(k-1)*2-1;V.append(c+side*v*w/2+nn*(abs(v)*w*.22+wav*w*math.sin(t*fr*6.28+v*3+seed)*abs(v)**1.5*.5));U.append(((v+1)/2,t))
    i=np.arange(n*k).reshape(n,k);F=np.stack([i[:-1,:-1].ravel(),i[:-1,1:].ravel(),i[1:,1:].ravel(),i[1:,:-1].ravel()],1);return s.mesh(V,F,m,U,F,sub=1)
LM={}
def LMAT(s,c,c2=None):
    k=(id(s),c,c2)
    if k not in LM: LM.clear() if len(LM)>40 else None;LM[k]=leafm(c,c2)
    return LM[k]
def plantlet(s,at,kind,rs,k=1.):
    """0 potatoes, 1 cabbages, 2 beans, 3 leeks"""
    a=A(at,float);m=LMAT(s,('#4f7a34','#6f9a8a','#5f8f3a','#4f7f5a')[kind],('#9fbf7a','#cfe0cf','#a9c97a','#a9c9a0')[kind])
    if kind==0: [leaf(s,a+A([0,.01,0]),A([math.cos(t),rs.uniform(.9,1.6),math.sin(t)]),.085*k*rs.uniform(.8,1.2),.045*k,m,.8,.1,rs.randint(99)) for t in np.arange(7)*.9+rs.uniform(0,6)]
    elif kind==1: [leaf(s,a+A([0,.008,0]),A([math.cos(t),.55+.12*i,math.sin(t)]),.095*k*(1-.05*i),.085*k,m,.5-.10*i,.12,i) for i,t in enumerate(np.arange(9)*2.4)]
    elif kind==2: [leaf(s,a+A([0,.03*i,0]),A([math.cos(t),.7,math.sin(t)]),.070*k,.050*k,m,.9,.06,i) for i,t in enumerate(np.arange(6)*2.4)]
    else: [leaf(s,a,A([(-1)**i*.45*(1+.2*i),1.5,rs.uniform(-.1,.1)]),.17*k*rs.uniform(.8,1.1),.018*k,m,.6,.02,i) for i in range(6)]
@pic('turn@lg-soil')
def _(s,L):
    s.cam((.05,.95,1.25),(.0,.62,-.25),42);living(s,1,back=-.95,sofa=False,win=None,tab=False,plant=False,pic=False)
    def f(d,q,I):
        W,H=640,460;d.rectangle([0,0,I.width,I.height],fill='#2c4a40');rs=np.random.RandomState(1);cc=((170,130,'Potatoes','#e8d9b0'),(470,130,'Beans, onions','#cfe3c0'),(470,330,'Cabbages','#c9dbe8'),(170,330,'Resting','#e3cfc0'))
        for x,y,t,c in cc: d.rounded_rectangle([(x-125)*q,(y-62)*q,(x+125)*q,(y+62)*q],12*q,outline=c,width=5*q);ctext(d,x,y,t,30,c,q)
        for a,b in(((300,130),(340,130)),((470,198),(470,262)),((340,330),(300,330)),((170,262),(170,198))): d.line([(a[0]*q,a[1]*q),(b[0]*q,b[1]*q)],fill='#ffd45a',width=7*q);v=nrm(A([b[0]-a[0],b[1]-a[1],0.]));p=A([-v[1],v[0],0]);d.polygon([((b[0]+v[0]*14)*q,(b[1]+v[1]*14)*q),((b[0]+p[0]*13)*q,(b[1]+p[1]*13)*q),((b[0]-p[0]*13)*q,(b[1]-p[1]*13)*q)],fill='#ffd45a')
    n=nrm(A([0,.12,1.]));slab(s,(0,.66,-.42),n,(0,1,-.12),.92,.66,.022,scanned('WoodFloor040',.8),r=.006);slab(s,A([0,.66,-.42])+n*.0116,n,(0,1,-.12),.86,.60,.002,flat('#2c4a40'),r=.003,facemat=picmat(art('turnb',640,460,f),.85));[tube(s,[(x,.0,-.36),(x*.7,1.08,-.62)],.014,scanned('WoodFloor040',.5),10) for x in(-.40,.40)]
@pic('pack@lg-seed')
def _(s,L):
    desk(s,(.05,.34,.44),(.0,.01,.0),44,'#a9957c');P=[('Broad bean','#5f8f3a',-.15,-.03,12),('Pea','#3f7f6a',-.045,.01,-4),('Tomato','#b5452f',.06,-.02,6),('Lettuce','#7fa03a',.165,.02,-10)]
    for t,c,x,z,y in P: seedpack(s,(x,.003,z),y,t,c)
    rs=np.random.RandomState(2);[ball(s,(-.12+rs.normal()*.02,.006,.115+rs.normal()*.012),.0075,flat('#b98a5a',.5),(1.3,.7,.9),12) for _ in range(9)];[ball(s,(-.02+rs.normal()*.016,.004,.12+rs.normal()*.010),.0042,flat('#c9c98a',.5),n=10) for _ in range(16)]
def seedpack(s,at,yaw,t,c):
    def f(d,q,I):
        d.rectangle([0,0,I.width,I.height],fill='#f6efdc');d.rectangle([0,0,I.width,62*q],fill=c);ctext(d,120,32,'Heritage',30,'#fff',q);rs=np.random.RandomState(len(t))
        for i in range(7): x,y=60+rs.randint(120),120+rs.randint(90);r=26 if t=='Tomato' else 20;d.ellipse([(x-r)*q,(y-r*.9)*q,(x+r)*q,(y+r*.9)*q],fill=c if t!='Broad bean' else '#8fb05a',outline='#3a4a2a',width=2*q)
        ctext(d,120,268,t,34,'#22344a',q);ctext(d,120,306,'open-pollinated',19,'#5a6a74',q)
    slab(s,at,(0,1,0),RY(yaw)@A([0,0,-1.]),.080,.112,.004,flat('#f6efdc',.6),r=.002,facemat=picmat(art('sp'+t.replace(' ',''),240,336,f),.55),bevel=.0015)
@pic('tin@lg-seed')
def _(s,L):
    desk(s,(.05,.30,.46),(.0,.045,.0),44,'#a9957c');m=flat('#8fa6ae',.28,metal=1);lathe(s,[(0,0),(.072,0),(.074,.003),(.074,.085),(.071,.085),(.071,.004),(0,.004)],(-.05,0,-.02),m,96);lathe(s,[(.0755,0),(.0755,.022),(.073,.026),(0,.027)],(.135,.0,.035),m,96)
    for i,(t,c,y) in enumerate((('BEANS','#b5452f',10),('PEAS','#3f7f6a',-6),('LETTUCE','#7fa03a',3))):
        def f(d,q,I,t=t): d.rectangle([0,0,I.width,I.height],fill='#d9b98a');ctext(d,120,70,t,42,'#22344a',q);ctext(d,120,120,'2027',32,'#22344a',q)
        slab(s,(-.05,.075,-.055+i*.022),nrm(A([0,.25,1])),(0,1,-.25),.085,.075,.003,flat('#d9b98a',.8),r=.002,facemat=picmat(art('se'+t,240,212,f),.8))
    rs=np.random.RandomState(2);[ball(s,(.02+rs.normal()*.02,.006,.13+rs.normal()*.012),.0075,flat('#e8dcc4' if _%2 else '#8a4a3a',.4,coat=.3),(1.35,.75,.9),12) for _ in range(11)]
@pic('sprout@lg-seed')
def _(s,L):
    desk(s,(.03,.20,.20),(.0,.01,.0),46,'#a9b7bd');plate(s,(0,0,0),.125,'#efece4');heap(s,(0,.010,0),.105,.004,'#e9eef0',2,scanned('waffle_pique_cotton',.07,tint='#dfe8ea',box=True));rs=np.random.RandomState(4);sm=flat('#d9c79a',.4,coat=.3,sss=.2);wm=flat('#f3f1e2',.3,coat=.3,sss=.5);gm=flat('#a9c96a',.4,sss=.4)
    for i in range(10):
        x,z=((i%5)-2)*.036,(-.022 if i<5 else .026);p=A([x,.0165,z]);ball(s,p,.0062,sm,(1.3,.85,.95),14)
        if i not in(3,8): d=nrm(A([rs.uniform(-1,1),.2,rs.uniform(.4,1)]));tube(s,curve([p+d*.005,p+d*.012+A([0,.002,0]),p+d*.022+A([rs.uniform(-.004,.004),.001,0])],14),np.linspace(.0017,.0006,14),wm,10);tube(s,curve([p,p+A([rs.uniform(-.004,.004),.008,-.002]),p+A([rs.uniform(-.008,.008),.016,-.004])],12),np.linspace(.0016,.0011,12),gm,10)
    L.tag((146,20),'8 out of 10',11.5)
@pic('mill@lg-grain')
def _(s,L):
    desk(s,(.06,.34,.56),(.0,.06,.0),44,'#a9957c',win=.65);bowl(s,(-.12,0,-.02),.095,.06,'#c9a27a');grain(s,(-.12,.052,-.02),.082,.022,'#b9853f',900);bowl(s,(.12,0,-.03),.095,.06,'#e7e2d6');heap(s,(.12,.045,-.03),.080,.030,'#efe6d2',6,flat('#efe6d2',.95));grain(s,(.0,.0,.13),.045,.006,'#b9853f',160);s.model('wooden_spoon',(.22,.0,.10),30,size=.24)
def grain(s,at,R,h,c,n,seed=0,k=1.):
    rs=np.random.RandomState(seed);T=[];V=[];t=np.linspace(0,np.pi,5);a=np.linspace(0,2*np.pi,6,endpoint=False);TT,PP=np.meshgrid(t,a,indexing='ij');U=np.stack([np.sin(TT)*np.cos(PP)*.0016,np.sin(TT)*np.sin(PP)*.0015,np.cos(TT)*.0034],-1).reshape(-1,3)*k;b=np.array([[q*6+i,q*6+(i+1)%6,(q+1)*6+(i+1)%6,(q+1)*6+i] for q in range(4) for i in range(6)])
    for i in range(n): r=R*math.sqrt(rs.rand());w=rs.uniform(0,6.28);y=h*(1-(r/R)**2)*rs.uniform(.75,1.05)+.0012;R_=RY(rs.uniform(0,360))@RX(rs.uniform(-35,35));V.append(U@R_.T+A(at)+A([math.cos(w)*r,y,math.sin(w)*r]));T.append(b+i*30)
    m=Mat('gr');cc=lin(hx(c));q=m.N('ShaderNodeNewGeometry');m.L(m.mix(tuple(cc*.65),tuple(np.minimum(cc*1.45,1)),q.outputs['Random Per Island'],'MIX'),m.I['Base Color']);m.I['Roughness'].default_value=.5;return s.mesh(np.concatenate(V),np.concatenate(T),m.m)
@pic('plate@lg-diet')
def _(s,L):
    desk(s,(.06,.34,.50),(.0,.03,.0),44,'#a9957c',win=.65);plate(s,(-.05,0,.02),.135);[potato(s,(-.05+x,.013+y,.02+z),k,i+3,'#d9bd8a') for i,(x,y,z,k) in enumerate(((-.045,0,-.02,.85),(.02,0,-.045,.8),(.045,0,.02,.85),(-.02,0,.045,.8),(.0,.040,.0,.75)))];s.model('wooden_cutting_board',(.20,0,-.10),12,size=.30);bread(s,(.20,.022,-.10),20,.20);bowl(s,(.20,0,.12),.055,.035);grain(s,(.20,.028,.12),.045,.006,'#d9c79a',300,k=1.3)
def bread(s,at,yaw,size,name='3DBread006'): return s.model(name,at,yaw,size=size)
@pic('eggsb@lg-diet')
def _(s,L):
    desk(s,(.06,.30,.52),(.0,.055,.0),44,'#a9b7bd',win=-.65);bowl(s,(-.13,0,-.02),.085,.05,'#546b78');[ball(s,(-.13+x,.055+y,-.02+z),.0235,flat(c,.5,sss=.25),(1,1.28,1),24) for x,y,z,c in((-.032,0,.012,'#c99a6e'),(.030,0,.018,'#e3c4a0'),(.0,0,-.034,'#b98658'),(.0,.026,.004,'#d9b08a'))];bowl(s,(.02,0,.09),.065,.038,'#e7e2d6');rs=np.random.RandomState(1);[ball(s,(.02+math.cos(a)*r,.034+.012*(1-r/.055)+rs.uniform(-.003,.003),.09+math.sin(a)*r),.0068,flat(('#8a2f2a','#c98a5a','#e8dcc4')[i%3],.35,coat=.4),(1.35,.8,.9),12) for i,(a,r) in enumerate(zip(rs.uniform(0,6.28,90),.053*np.sqrt(rs.rand(90))))];g=filmmat(.06);lathe(s,[(0,0),(.034,0),(.037,.004),(.037,.115),(.024,.145),(.024,.168),(.0225,.168),(.0225,.145),(.0355,.114),(.0355,.005),(0,.005)],(.13,0,-.07),g,80);lathe(s,[(0,.0055),(.0352,.0055),(.0352,.112),(.031,.122),(0,.122)],(.13,0,-.07),flat('#fbf8ee',.25,sss=.4,coat=.3),80)
@pic('cabb@lg-diet')
def _(s,L):
    desk(s,(.05,.32,.54),(.0,.065,.0),44,'#a9957c',win=-.65);cabbage(s,(-.11,.0,-.03),.095);bowl(s,(.09,0,.06),.065,.04,'#e7e2d6');rs=np.random.RandomState(3);[bramble(s,(.09+math.cos(a)*r,.040+rs.uniform(0,.010),.06+math.sin(a)*r),i) for i,(a,r) in enumerate(zip(np.arange(9)*2.4,.045*np.sqrt(np.linspace(0,1,9))))];s.model('lemon',(.19,0,-.06),20,size=.085);[potato(s,(.03+i*.075,0,-.13),.95,i+8) for i in range(2)];L.tag((52,20),'Vitamin C',12.5)
def cabbage(s,at,R,c='#6f9a5a'):
    a=A(at,float);m=LMAT(s,c,'#dbe6c0');m2=LMAT(s,'#a9c47a','#eef3da');ball(s,a+A([0,R*.92,0]),R*.80,m2,(1,.92,1),24);rs=np.random.RandomState(1)
    for ring,(n,el,L_,cu) in enumerate(((5,1.30,1.45,1.35),(6,1.0,1.75,1.05),(7,.45,1.95,.85))):
        for i in range(n): t=i*2*np.pi/n+ring*.5+rs.uniform(-.1,.1);d=A([math.cos(t),el,math.sin(t)]);cup(s,a+A([math.cos(t)*R*.10,R*.10,math.sin(t)*R*.10]),t,R*(1.02+.13*ring),el,m2 if ring==0 else m,rs.randint(99))
def cup(s,b,t,R,el,m,seed):
    """a cupped leaf hugging a ball"""
    n,k=14,13;rs=np.random.RandomState(seed);V=[];U=[];op=.14*(1.4-el)
    for i in range(n):
        tt=i/(n-1);ph=-1.30+(1.75+el*.80)*tt;w=1.05*(1-(2*max(tt,.5)-1)**5*.75)*min(1,.35+tt*1.6)*max(.25,math.cos(min(1.45,max(0,ph))*.80))
        for j in range(k): v=(j/(k-1)*2-1);th=t+v*w*.80;r=R*(1+op*max(0,ph+.9)*.8+.035*math.sin(9*v+seed+4*ph)*abs(v)*(i/(n-1))+.03*abs(v)**3);V.append(A([b[0],b[1]+R*.86,b[2]])+A([math.cos(th)*math.cos(ph)*r,math.sin(ph)*r,math.sin(th)*math.cos(ph)*r]));U.append(((v+1)/2,i/(n-1)))
    i=np.arange(n*k).reshape(n,k);F=np.stack([i[:-1,:-1].ravel(),i[1:,:-1].ravel(),i[1:,1:].ravel(),i[:-1,1:].ravel()],1);s.mesh(V,F,m,U,F,sub=1,solid=.0012)
def bramble(s,at,seed,c='#1a0a18'):
    rs=np.random.RandomState(seed);m=flat(c,.18,coat=.8);[ball(s,A(at)+A([math.cos(a)*math.sin(t),math.cos(t)*1.15,math.sin(a)*math.sin(t)])*.0085,.0034,m,n=8) for t,n in((.35,4),(.95,8),(1.55,10),(2.1,8)) for a in np.linspace(0,6.28,n,endpoint=False)+t]
def carrot(s,at,yaw,L=.17,r=.017,top=True,seed=0):
    R=RY(yaw);t=np.linspace(0,1,30);P=[A(at)+R@A([x*L,r*.95-r*.4*x,.004*math.sin(x*5+seed)]) for x in t];rr=r*np.concatenate([[.35,.8,1.],np.interp(t[3:],[0,.8,1],[1,.35,.06])])*(1+.03*np.sin(t*90));m=Mat('car');nz=m.noise(60,2);m.L(m.mix(tuple(lin(hx('#d9661c'))),tuple(lin(hx('#b34a10'))),nz,'MIX'),m.I['Base Color']);m.I['Roughness'].default_value=.45;m.I['Subsurface Weight'].default_value=.2;tube(s,P,rr,m.m,24);rs=np.random.RandomState(seed)
    if top: g=flat('#4f8a34',.5,sss=.2);b=P[0];[tube(s,curve([b,b+R@A([-.05,.012+.01*i%.02,(i-3.5)*.007]),b+R@A([-.10-.02*rs.rand(),.02*rs.rand(),(i-3.5)*.017])],16),np.linspace(.0022,.0010,16),g,8) for i in range(8)]
@pic('veg@lg-diet')
def _(s,L): desk(s,(.05,.36,.52),(.0,.035,.0),44,'#a9957c',win=.65);[carrot(s,(-.02+.0*i,.0,-.0+i*.045),-172+7*i,.19,.018,True,i) for i in range(4)];kaleb(s,(-.20,.0,-.10));s.model('3DMelon001',(.20,0,-.08),30,size=.17) if 0 else squashy(s,(.19,0,-.07))
def kaleb(s,at,n=9):
    rs=np.random.RandomState(5);m=LMAT(s,'#3f6f4a','#a9c79a');[leaf(s,A(at)+A([0,.012+.004*i,0]),RY(-70+i*17)@A([1.,.28,0]),.20*rs.uniform(.85,1.1),.085,m,.35,.30,i,fr=9,n=40,k=21) for i in range(n)]
def squashy(s,at,c='#d9822a',R=.075):
    a=np.linspace(0,2*np.pi,96,endpoint=False);V=[];pr=[(t,) for t in np.linspace(0.02,np.pi-.02,30)]
    for (t,) in pr: V+=[A(at)+A([math.cos(q),0,math.sin(q)])*R*math.sin(t)**.75*(1-.075*abs(math.sin(q*5))**.35*0-.09*(1-abs(math.sin(q*5))**.5))+A([0,R*.72*(1+math.cos(t))*(1-.10*math.exp(-(t/.35)**2)),0]) for q in a]
    i=np.arange(96);m=Mat('sq');nz=m.noise(25,3);m.L(m.mix(tuple(lin(hx(c))),tuple(lin(hx('#b5601a'))),nz,'MIX'),m.I['Base Color']);m.I['Roughness'].default_value=.35;m.I['Coat Weight'].default_value=.3;s.mesh(V,np.concatenate([np.stack([k*96+i,(k+1)*96+i,(k+1)*96+(i+1)%96,k*96+(i+1)%96],1) for k in range(29)])[:,::-1],m.m);b=A(at)+A([0,R*1.30,0]);tube(s,curve([b,b+A([.004,.02,0]),b+A([.018,.036,.004])],12),np.linspace(.011,.007,12),flat('#7a7a4a',.7),12)
@pic('salt@lg-diet')
def _(s,L):
    desk(s,(.05,.28,.48),(.0,.055,.0),44,'#a9b7bd');carton(s,(-.10,0,-.03),'Salt','with iodine','#2a6fa0');bott(s,(.055,0,-.04),'B12','#b5452f');blister(s,(.03,.002,.085),18);bowl(s,(.17,0,.03),.05,.032,'#e7e2d6');grain(s,(.17,.024,.03),.042,.008,'#ffffff',900,k=.42)
def carton(s,at,t,sub,c,w=.085,h=.135,d=.055,yaw=12):
    def f(dr,q,I): dr.rectangle([0,0,I.width,I.height],fill=c);dr.rounded_rectangle([20*q,80*q,(I.width/q-20)*q,250*q],14*q,fill='#fbfaf6');ctext(dr,I.width/2/q,142,t,62,'#17324a',q);ctext(dr,I.width/2/q,205,sub,30,'#17324a',q)
    R=RY(yaw);slab(s,A(at)+A([0,h/2,0]),R@A([0,0,1.]),(0,1,0),w,h,d,flat(c,.45,coat=.1),r=.002,facemat=picmat(art('ct'+t+c[1:],300,int(300*h/w),f),.45),bevel=.001)
def bott(s,at,t,c,k=1.,cap='#f4f4f1',body='#e9eef0'):
    a=A(at,float);lathe(s,[(0,0),(.026*k,0),(.028*k,.002*k),(.028*k,.064*k),(.020*k,.072*k),(0,.072*k)],a,flat(body,.25,coat=.4));lathe(s,[(0,.072*k),(.023*k,.072*k),(.023*k,.092*k),(.021*k,.094*k),(0,.094*k)],a,flat(cap,.4));w=np.linspace(-1.3,1.3,30);r=.0283*k;i=np.arange(29);u=(w+1.3)/2.6;F=np.stack([i,i+1,i+31,i+30],1);s.mesh([[a[0]+math.sin(q)*r,a[1]+y*k,a[2]+math.cos(q)*r] for y in(.012,.056) for q in w],F,picmat(art('bo'+t+c[1:],420,250,lambda d,q,I:(d.rectangle([0,0,I.width,I.height],fill='#fbfaf6'),d.rectangle([0,0,I.width,50*q],fill=c),ctext(d,210,145,t,80 if len(t)<5 else 54,'#17324a',q))),.5),np.concatenate([np.stack([u,0*u],1),np.stack([u,0*u+1],1)]),F)

def woodstove(s,at,fire=False):
    a=A(at,float);m=flat('#24272a',.55,metal=.3);b=lambda c,q,mm=m,bv=.008:s.box(tuple(a+A(c,float)),q,mm,bevel=bv)
    b((0,.52,0),(.58,.62,.40));b((0,.845,0),(.64,.03,.46));[b((x,.10,z),(.045,.22,.045)) for x in(-.24,.24) for z in(-.15,.15)];b((0,.56,.205),(.44,.42,.02));b((0,.58,.214),(.34,.28,.012),flat('#120c08',.08,coat=1.,emit=0) if not fire else flat('#d9601c',.2,emit=3.));b((.245,.56,.225),(.016,.12,.03),flat('#c9cdd0',.25,metal=1));b((0,.29,.21),(.40,.05,.02));tube(s,[a+A([0,y,0]) for y in(.86,2.7)],.065,m,28)
