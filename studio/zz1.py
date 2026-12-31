# the pictures for pages, meals and packs: things on a table
from core4 import *
from lg1 import jerry,pan,bread,carrot,desk as _d
from sk1 import tin,torchlit,nightdesk,WATERTOP,cal,potato,mappin,ph
from ex1 import rucksack,flames
from lg2 import checkpaper,candle
# ---- real looking food: lots of small pieces dropped into a bowl, each resting on the ones below
def food(c,c2=None,sc=60,rough=.32,coat=.45,sss=.25,bump=.0006,bsc=140,lo=.35,hi=.65):
    m=Mat('food');a=lin(hx(c));b=lin(hx(c2)) if c2 else a*.72;nz=m.noise(sc,4,.55,m.co('Object'));cr=m.rng(nz,lo,hi,0.,1.) if hasattr(m,'rng') else nz;m.L(m.mix(tuple(a),tuple(b),cr,'MIX'),m.I['Base Color']);m.I['Roughness'].default_value=rough;m.I['Coat Weight'].default_value=coat;m.I['Coat Roughness'].default_value=.12;m.I['Subsurface Weight'].default_value=sss;m.I['Subsurface Scale'].default_value=.004;m.L(m.bump(m.noise(bsc,3,.5,m.co('Object')),.6,bump),m.I['Normal']);return m.m
def sph(nu=14,nv=9,sq=(1,1,1),bend=0,cut=0,seed=0,rough=0):
    u=np.linspace(0,2*np.pi,nu,endpoint=False);v=np.linspace(0,np.pi,nv);V=np.array([[math.sin(b)*math.cos(a),math.cos(b),math.sin(b)*math.sin(a)] for b in v for a in u])
    if rough: rs=np.random.RandomState(seed);k=rs.normal(size=(6,3))*2.2;V=V*(1+rough*np.sin(V@k.T+np.arange(6)).mean(1))[:,None]
    V=V*np.array(sq);
    if bend: V[:,2]+=bend*(V[:,0]**2)
    i=np.arange(nu);F=np.concatenate([np.stack([r*nu+i,r*nu+(i+1)%nu,(r+1)*nu+(i+1)%nu,(r+1)*nu+i],1) for r in range(nv-1)]);return V,F
def pennes(L=.034,r=.0052,t=.0011,n=18):
    a=np.linspace(0,2*np.pi,n,endpoint=False);V=[]
    for rr,x0,x1 in((r,-.5,.5),(r-t,.5,-.5)):
        for x in(x0,x1): V+=[[x*L+math.cos(q)*rr*.9*np.sign(.5) ,math.cos(q)*rr*(1+.035*math.cos(9*q)),math.sin(q)*rr*(1+.035*math.cos(9*q))] for q in a]
    i=np.arange(n);j=(i+1)%n;F=[np.stack([k*n+i,k*n+j,((k+1)%4)*n+j,((k+1)%4)*n+i],1) for k in range(4)];return np.array(V),np.concatenate(F)
def cubes(w=.013,seed=0):
    rs=np.random.RandomState(seed);V=np.array([[a,b,c] for a in(-1,1) for b in(-1,1) for c in(-1,1)])*w/2;V=V*(1+rs.normal(size=V.shape)*.10);return V,np.array([[0,1,3,2],[4,6,7,5],[0,4,5,1],[2,3,7,6],[0,2,6,4],[1,5,7,3]])
def drop(s,at,R,kinds,seed=0,y0=.0,dome=.0,flatk=.8,lay=.62,mound=1.8):
    """kinds: [(shape, how many, radius, material, thickness, bevel)]. Drops them one at a time on to the heap"""
    rs=np.random.RandomState(seed);Q=[(k,) for k,(sh,n,r,m,t,b) in enumerate(kinds) for _ in range(n)];rs.shuffle(Q);P=[];out={}
    for (k,) in Q:
        sh,n,r,m,t,b=kinds[k];best=None
        for _ in range(5):
            a=rs.uniform(0,6.283);d=(R-r*.8)*math.sqrt(rs.rand());x,z=math.cos(a)*d,math.sin(a)*d;y=y0+t
            for px,pz,py,pr,pt in P:
                q=math.hypot(px-x,pz-z);w=(pr+r)*lay
                if q<w: y=max(y,py+(pt+t)*math.sqrt(max(0,1-(q/w)**2))*.86)
            y2=y+(d/R)**2*mound*t
            if best is None or y2<best[0]: best=(y2,x,z,y)
        _,x,z,y=best;P.append((x,z,y,r,t));V,F=sh;q=rs.uniform(0,360);R_=RY(q)@RZ(rs.normal()*26*(1-flatk*.5))@RX(rs.normal()*30 if t<r*.8 else rs.uniform(0,360));out.setdefault(k,[]).append(V@R_.T*rs.uniform(.88,1.1)+A([x,y+dome*(1-(x*x+z*z)/R/R),z])+A(at))
    for k,VV in out.items():
        sh,n,r,m,t,b=kinds[k];nv=len(sh[0]);F=np.concatenate([sh[1]+i*nv for i in range(len(VV))]);s.mesh(np.concatenate(VV),F,m,sub=1 if not b else 0,smooth=not b,bevel=b)
    return max(p[2] for p in P)
def broth(s,at,R,y,m,amp=.0016,seed=0,dome=0,n=70,fr=1.4,edge=.0):
    """the top of a sauce or a soup: nearly flat, thick, and climbing a little at the edge"""
    a=np.linspace(0,2*np.pi,n,endpoint=False);rr=np.linspace(0,1,34);rs=np.random.RandomState(seed);H=ndi.gaussian_filter(rs.normal(size=(90,90)),fr*2.2);H/=H.std();V=[[0,y+dome,0]]
    for r in rr[1:]:
        for q in a: x,z=math.cos(q)*r,math.sin(q)*r;V.append([x*R,y+dome*(1-r*r)+amp*ndi.map_coordinates(H,[[44+x*42],[44+z*42]],order=1)[0]*(1-r**8)+edge*r**12,z*R])
    i=np.arange(n);F=[np.stack([0*i,1+(i+1)%n,1+i,1+i],1)]+[np.stack([1+k*n+i,1+k*n+(i+1)%n,1+(k+1)*n+(i+1)%n,1+(k+1)*n+i],1) for k in range(len(rr)-2)];s.mesh(A(V)+A(at),np.concatenate(F),m,sub=1)
def herbs(s,at,R,y,n=26,seed=0,c='#3f6b2a',L=.007,dome=0):
    rs=np.random.RandomState(seed);m=flat(c,.55,sss=.1);V=[];F=[]
    for i in range(n):
        a=rs.uniform(0,6.28);d=R*math.sqrt(rs.rand())*.86;p=A([math.cos(a)*d,y+dome*(1-(d/R)**2)+.0012,math.sin(a)*d]);R_=RY(rs.uniform(0,360))@RZ(rs.normal()*18);l=L*rs.uniform(.5,1.2);w=l*rs.uniform(.25,.5);V+=[p+R_@A(q)+A(at) for q in((-l/2,0,0),(0,.0006,-w/2),(l/2,.0008,0),(0,.0006,w/2))];F.append([4*i,4*i+1,4*i+2,4*i+3])
    s.mesh(V,F,m,smooth=False,solid=.0004)
def dish_(s,c='#e9e4d8',R=.105,h=.062,win=.6,cam=(.05,.285,.40),wall='#8d9a92',top='WoodFloor040',bg=True,napkin='#5f7f86'):
    desk(s,cam,(.0,.045,.0),46,wall,top,win=win,dof=(0,.05,.03),fstop=5.6)
    lathe(s,[(0,0),(R*.42,0),(R*.45,.005),(R*.62,.010),(R*.90,h*.62),(R*1.0,h),(R*1.0-.0015,h+.0012),(R*1.0-.005,h),(R*.87,h*.62),(R*.58,.016),(0,.012)],(0,0,0),flat(c,.16,coat=.7),110)
    napk(s,(.02,0,.045),(.34,.30),14,napkin) if napkin else None
    spoon(s,(.165,.006,.05),-8,.175)
    if bg: tin(s,(-.20,0,-.20),c='#b5452f',txt='Tomatoes',yaw=20,sub='');tumbler(s,(.18,0,-.17),.6)
def napk(s,at,size,yaw,c,seed=1):
    """a linen napkin folded once, lying on the table with soft creases"""
    R=RY(yaw);w,d=size;nx,nz=90,80;m=scanned('rough_linen',.14,tint=c)
    for k,(sx,sz,dy) in enumerate(((1.,1.,0.),(.985,.975,.0042))):
        rs=np.random.RandomState(seed+k);u=np.linspace(-.5,.5,nx);v=np.linspace(-.5,.5,nz);X,Z=np.meshgrid(u,v);H=ndi.gaussian_filter(rs.normal(size=X.shape),(13,17));H/=np.abs(H).max();cr=.0016*np.exp(-(X*w/.006)**2)+.0012*np.exp(-((Z-.02)*d/.006)**2);e=np.minimum(.5-np.abs(X),.5-np.abs(Z));Y=.0028+dy+.0050*np.clip(H,-.15,1)*np.clip(e*7,.25,1)+cr;ex=.010*np.interp(Z.ravel(),v,ndi.gaussian_filter(rs.normal(size=nz),9)*3).reshape(X.shape)*np.abs(X)*2;ez=.010*np.interp(X.ravel(),u,ndi.gaussian_filter(rs.normal(size=nx),9)*3).reshape(X.shape)*np.abs(Z)*2
        P=np.stack([(X*w*sx+ex).ravel(),Y.ravel(),(Z*d*sz+ez).ravel()],1)@R.T+A(at);i=np.arange(nx*nz).reshape(nz,nx);F=np.stack([i[1:,:-1].ravel(),i[1:,1:].ravel(),i[:-1,1:].ravel(),i[:-1,:-1].ravel()],1);s.mesh(P,F,m,np.stack([X.ravel()*w,Z.ravel()*d],1),F,solid=.0022,sub=1)
def serve(s,y=.0): steam(s,(0,.065,0),.20,.05,.13)
@pic('z-dish-0@z',sub=1)
def _(s,L):
    dish_(s);sc=food('#a8321a','#c25228',60,.24,.7,.3,.0030,75);broth(s,(0,0,0),.094,.046,sc,.0030,1,.010);drop(s,(0,.040,0),.089,[(pennes(),84,.013,food('#e3b765','#c8623a',26,.24,.8,.35),.0052,0),(sph(16,10,(.0085,.0050,.0052),18),46,.008,food('#ecdcc0','#d9b48f',30,.3,.6),.0048,0)],3,0,.010);herbs(s,(0,.012,0),.080,.050,30,2,dome=.018);serve(s)
@pic('z-dish-1@z')
def _(s,L):
    dish_(s,'#4f6f7a',napkin='#c9b48a');m=food('#d9a441','#b9802a',40,.4,.3,.3,.002,90);broth(s,(0,0,0),.092,.044,m,.003,2,.012);drop(s,(0,.044,0),.082,[(sph(8,6,(.0038,.0012,.0012)),620,.0034,food('#ecd9a4','#d9b25a',50,.4,.3),.0012,0),(sph(12,7,(.0032,.0015,.0032)),260,.003,food('#c9692a','#a84f1e',40,.45,.2),.0014,0),(sph(12,5,(.010,.0010,.0035),12),22,.008,food('#a8682a','#7a4418',30,.25,.6),.0012,0)],5,0,.016);herbs(s,(0,.012,0),.07,.050,16,4,dome=.020);serve(s)
@pic('z-dish-2@z')
def _(s,L):
    dish_(s,'#e3ddd0',napkin='#8a5a4a');m=food('#e6d5b4','#cdb68c',30,.28,.6,.5,.0035,85);broth(s,(0,0,0),.094,.046,m,.0032,3,.006);rs=np.random.RandomState(3);drop(s,(0,.046,0),.085,[(sph(9,5,(.0036,.0008,.0028)),150,.0034,food('#dcc79c','#c9ac74',40,.5,.3),.0007,0)],3,0,.006);P=food('#f0a23a','#e07f22',26,.12,.9,.5,.0006)
    for a,r in((20,.030),(75,.034),(135,.030),(200,.032),(262,.030),(318,.036)): peach(s,(math.cos(math.radians(a))*r,.056,math.sin(math.radians(a))*r),a+90,P,.030)
    serve(s)
def peach(s,at,yaw,m,L=.034):
    t=np.linspace(-1,1,15);R=RY(yaw);V=[];k=10
    for x in t:
        w=max(.02,(1-abs(x)**2.4))**.6*L*.30;c=A([x*L*.62,-.0+.004*(1-x*x),L*.42*(x*x)-L*.15])
        for q in np.linspace(0,2*np.pi,k,endpoint=False): V.append(A(at)+R@(c+A([0,math.sin(q)*w*.72*(1 if math.sin(q)>0 else .6),math.cos(q)*w])))
    i=np.arange(k);s.mesh(V,np.concatenate([np.stack([j*k+i,j*k+(i+1)%k,(j+1)*k+(i+1)%k,(j+1)*k+i],1) for j in range(14)]),m,sub=1)
@pic('z-dish-3@z')
def _(s,L):
    dish_(s,'#dfe3de',napkin='#c98a3a',win=.6);broth(s,(0,0,0),.080,.030,food('#d9b06a','#c99a55',30,.4,.4),.001,3);drop(s,(0,.030,0),.080,[(sph(16,12,(.0056,.0053,.0056),seed=2,rough=.22),150,.0060,food('#e0bd82','#c99a55',34,.42,.25,.3),.0054,0),(sph(9,7,(.0046,.0030,.0036),seed=5,rough=.15),110,.0046,food('#f2c23a','#dfa01e',30,.2,.8,.4),.0032,0),(sph(12,8,(.011,.0042,.008),seed=8,rough=.9),42,.010,food('#d9ab90','#b98468',46,.5,.2,.3,.0022,160),.0045,0)],7,0,.018,mound=1.2);herbs(s,(0,0,0),.055,.052,34,6,'#4f8a34',.012,dome=.016)
@pic('z-dish-4@z')
def _(s,L):
    desk(s,(.08,.30,.42),(.03,.025,.0),44,'#8d9a92',win=.6,dof=(0,.04,.03),fstop=5.6);s.model('wooden_cutting_board',(.02,0,.0),4,size=.40);y=s.dim[2]*1.0+.001 if s.dim[2]<.06 else .030;m=flat('#1f2224',.42,metal=.6);c=A([-.01,y,.0]);lathe(s,[(0,0),(.105,0),(.128,.034),(.131,.034),(.131,.037),(.126,.037),(.102,.005),(0,.004)],c,m,110);tube(s,curve([c+A([.122,.030,.02]),c+A([.18,.040,.045]),c+A([.27,.046,.085])],24),np.linspace(.008,.011,24),m,16)
    drop(s,(-.01,y+.004,0),.096,[(cubes(.017,1),44,.0115,food('#dfae55','#9a5a1e',46,.38,.5,.25,.0014,70),.0080,.0016),(cubes(.016,4),36,.0115,food('#e6bf6a','#b3742a',40,.38,.5,.25,.0014,70),.0078,.0016),(sph(14,10,(.0044,.0044,.0044)),70,.0046,food('#6fa03a','#4f7f26',30,.25,.7,.3),.0042,0),(cubes(.010,6),34,.0068,food('#e0762a','#c95a18',30,.25,.7,.3),.0048,.0010),(sph(10,7,(.011,.005,.009),seed=4,rough=.9),26,.010,food('#a8553f','#7a3424',46,.45,.4,.2,.002,120),.0050,0)],9,0,.010,mound=1.0);herbs(s,(-.01,y+.02,0),.085,.020,22,3);steam(s,(0,.07,0),.22,.06,.13);tin(s,(-.21,0,-.18),c='#3f7f6a',txt='Peas',yaw=16)
@pic('z-dish-5@z')
def _(s,L):
    desk(s,(.06,.27,.42),(.0,.03,.0),46,'#8d9a92',win=.6,dof=(0,.04,.05),fstop=5.6);s.model('wooden_cutting_board',(-.0,0,.0),6,size=.40);rs=np.random.RandomState(5);y=.024
    for k in range(6):
        n=54;a=np.linspace(0,2*np.pi,n,endpoint=False);rr=np.linspace(0,1,20);R=.098*rs.uniform(.92,1.05);H=ndi.gaussian_filter(rs.normal(size=(64,64)),4.0);H/=H.std();ph_=rs.uniform(0,6.28,3);ed=1+.045*np.sin(2*a+ph_[0])+.025*np.sin(3*a+ph_[1])+.012*np.sin(7*a+ph_[2]);c=A([-.012+rs.normal()*.006,y,rs.normal()*.006]);hh=lambda x,z:.0034*ndi.map_coordinates(H,[[32+x*28],[32+z*28]],order=1)[0];V=[c+A([0,hh(0,0),0])]
        for r in rr[1:]: V+=[c+A([math.cos(q)*R*r*e,hh(math.cos(q)*r,math.sin(q)*r)-.0035*r**6*(k>0),math.sin(q)*R*r*e]) for q,e in zip(a,ed)]
        i=np.arange(n);F=np.concatenate([np.stack([0*i,1+(i+1)%n,1+i,1+i],1)]+[np.stack([1+j*n+i,1+j*n+(i+1)%n,1+(j+1)*n+(i+1)%n,1+(j+1)*n+i],1) for j in range(len(rr)-2)])
        m=Mat('fb');nz=m.noise(34,5,.62,m.co('Object',(1,1,1)));n2=m.noise(120,3,.5,m.co('Object'));base=m.mix(tuple(lin(hx('#ecd5a2'))),tuple(lin(hx('#cf9d57'))),m.rng(nz,.38,.60,0.,1.),'MIX');m.L(m.mix(base,tuple(lin(hx('#5a2f12'))),m.rng(nz,.55,.66,0.,.92),'MIX'),m.I['Base Color']);m.I['Roughness'].default_value=.72;m.I['Subsurface Weight'].default_value=.15;m.L(m.bump(n2,.5,.0012),m.I['Normal']);s.mesh(V,F,m.m,solid=.0032,sub=1);y+=.0066
    napk(s,(.235,0,.135),(.20,.20),-14,'#5f7f86',3);bowl(s,(-.19,0,-.15),.062,.045,'#4f6f7a');drop(s,(-.19,.028,-.15),.050,[(sph(9,6,(.004,.002,.003)),120,.004,food('#d9c79a'),.002,0)],2);steam(s,(-.01,.07,0),.18,.06,.10)
@pic('z-dish-6@z')
def _(s,L):
    dish_(s,'#4f6f7a',napkin='#d9cdb4');m=food('#cf6420','#b9501a',18,.20,.7,.45,.0014,70);broth(s,(0,0,0),.096,.050,m,.0012,6,0,fr=1.0);a=np.linspace(0,4.6*np.pi,120);r=np.linspace(.012,.062,120);tube(s,[A([math.cos(t)*q,.0508,math.sin(t)*q]) for t,q in zip(a,r)],.0021*(1-.5*np.abs(np.linspace(-1,1,120))),flat('#f3e6d0',.25,coat=.5,sss=.4),10);herbs(s,(0,0,0),.055,.0520,20,5,L=.009);bread(s,(-.20,.0,-.06),30,.17);serve(s)
@pic('z-dish-7@z')
def _(s,L):
    dish_(s,'#dfd9cc',napkin='#8a4a3a');rs=np.random.RandomState(7);m=food('#8a2f16','#6f2410',36,.18,.8,.3,.002,70);broth(s,(0,0,0),.094,.043,m,.002,7,.006);n=1500;a=rs.uniform(np.pi*.60,np.pi*1.66,n);d=.082*np.sqrt(rs.rand(n));V0_,F0=sph(8,6,(.0042,.0013,.0013));V=[];
    for i in range(n): x,z=math.cos(a[i])*d[i],math.sin(a[i])*d[i];V.append(V0_@(RY(rs.uniform(0,360))@RZ(rs.normal()*22)).T+A([x,.048+.020*(1-(d[i]/.09)**2)*min(1,max(0,-(x*.85+z*.25)/.045))+rs.uniform(-.002,.003),z]))
    s.mesh(np.concatenate(V),np.concatenate([F0+i*len(V0_) for i in range(n)]),food('#f6f0e2','#e6dcc6',40,.4,.3,.4),sub=1)
    class _H: pass
    b4=set(o.name for o in s.S.collection.objects);drop(s,(.030,.046,.006),.060,[(sph(16,10,(.0088,.0050,.0054),20),62,.0085,food('#6a1f1c','#8f3524',34,.2,.8,.3),.0050,0),(sph(9,7,(.0044,.0030,.0036),seed=5,rough=.15),40,.0044,food('#f2c23a','#dfa01e',30,.2,.8,.4),.0032,0),(cubes(.012,3),12,.008,food('#c03a1c','#a82a14',30,.16,.9,.3),.0050,.0014)],4,0,.012,mound=1.);herbs(s,(.02,.01,0),.07,.050,24,3,dome=.018);serve(s)
@pic('z-dish-8@z')
def _(s,L):
    dish_(s,'#5f7f86',napkin='#d9cdb4');m=food('#f6eeda','#ece0c2',26,.20,.7,.6,.0016,80);broth(s,(0,0,0),.096,.048,m,.0016,8,.004);drop(s,(0,.0475,0),.086,[(sph(8,6,(.0036,.0013,.0014)),170,.0034,food('#fbf5e6','#f0e6cc',40,.25,.6,.5),.0009,0)],8,0,.004);P=food('#f0a23a','#e07f22',26,.12,.9,.5,.0006)
    for a,r in((10,.026),(70,.030),(128,.026),(190,.030),(250,.026),(306,.030)): peach(s,(math.cos(math.radians(a))*r,.056,math.sin(math.radians(a))*r),a+80,P,.030)
    rs=np.random.RandomState(3);n=420;V=[];F=[]
    for i in range(n): a=rs.uniform(0,6.28);d=abs(rs.normal())*.034;q=A([math.cos(a)*d,.0545-.004*(d/.09)**2+rs.uniform(0,.006)*(d<.04),math.sin(a)*d]);w=.00055*rs.uniform(.5,1.3);V+=[q+A(k)*w for k in((-1,0,-1),(1,0,-1),(1,0,1),(-1,0,1))];F.append([4*i+3,4*i+2,4*i+1,4*i])
    s.mesh(V,F,flat('#7a4018',.9),smooth=False)
# ---- packs and lists
def sf(c,name='cotton_jersey',sz=.3): return scanned(name,sz,tint=c)
def pump(s,at,c='#e9eef0',txt='Soap'):
    a=A(at,float);lathe(s,[(0,0),(.034,0),(.037,.003),(.037,.110),(.033,.122),(.016,.132),(.016,.140),(0,.140)],a,flat(c,.18,coat=.6,sss=.1),72);lathe(s,[(.0175,.136),(.0175,.152),(.006,.155),(.006,.176),(.0125,.178),(.0125,.188),(0,.189)],a,flat('#f4f4f1',.3,coat=.3),40);tube(s,curve([a+A([0,.183,0]),a+A([.018,.183,.016]),a+A([.030,.178,.026])],14),.0052,flat('#f4f4f1',.3),14)
    w=np.linspace(-.9,.9,26);V=[a+A([math.sin(q)*.0373,y,math.cos(q)*.0373]) for y in(.030,.088) for q in w];i=np.arange(25);u=(w+.9)/1.8;s.mesh(V,np.stack([i,i+1,i+27,i+26],1),picmat(art('pump'+txt,260,220,lambda d,q,I:(d.rectangle([0,0,I.width,I.height],fill='#2f7f86'),ctext(d,130,110,txt,74,'#fff',q))),.4,0,.3),np.concatenate([np.stack([u,0*u],1),np.stack([u,0*u+1],1)]),np.stack([i,i+1,i+27,i+26],1))
def looroll(s,at,yaw=0,R=.056,h=.10,stand=True):
    a=A(at,float);m=scanned('cotton_jersey',.05,tint='#f7f5ef',nst=.5);n=90;q=np.linspace(0,2*np.pi,n,endpoint=False);prof=[(.0205,0),(R*.98,0),(R,.002),(R,h-.002),(R*.98,h),(.0205,h),(.0205,0)];lathe(s,prof,a,m,n);lathe(s,[(.0206,.0005),(.0206,h-.0005),(.0190,h-.0005),(.0190,.0005),(.0206,.0005)],a,flat('#b89a70',.85),50);d=flatdir(yaw);o=np.cross(UPV,d);V=[];
    for t in np.linspace(0,1,12): c=a+o*(R+.0006)+d*(t*.075)+o*(.010*t*t);V+=[c+A([0,.001,0]),c+A([0,h-.001,0])]
    s.mesh(V,[[2*i,2*i+1,2*i+3,2*i+2] for i in range(11)],m,solid=.0006)
def bigbottle(s,at,k=1.):
    a=A(at,float);r=.045*k;m=Mat('pet');m.I['Base Color'].default_value=(.90,.96,.99,1);m.I['Transmission Weight'].default_value=1.;m.I['IOR'].default_value=1.38;m.I['Roughness'].default_value=.03;pr=[(0,.004),(r*.7,0),(r,.010)]
    for i in range(7): y=.030+i*.026;pr+=[(r,y*k),(r*.955,(y+.006)*k),(r*.955,(y+.010)*k),(r,(y+.016)*k)]
    pr+=[(r,.225*k),(r*.80,.262*k),(r*.36,.292*k),(r*.34,.300*k),(0,.300*k)];lathe(s,pr,a,m.m,64);lathe(s,[(0,.298*k),(r*.40,.298*k),(r*.40,.318*k),(r*.36,.321*k),(0,.321*k)],a,flat('#2a62a0',.35,coat=.3),40);lathe(s,[(r*1.012,.120*k),(r*1.012,.182*k)],a,flat('#dfeaf0',.35,coat=.3),64);lathe(s,[(r*1.016,.140*k),(r*1.016,.158*k)],a,flat('#2a62a0',.35,coat=.3),64)
@pic('z-pack-bag@z')
def _(s,L):
    s.cam((.46,.80,1.50),(.02,.33,-.10),42);living(s,1,back=-1.1,sofa=False,win=None,tab=False,plant=False,pic=False);rucksack(s,(0,0,-.12),8);bigbottle(s,(.30,0,.06),.8);s.model('small_plastic_torch',(-.24,0,.22),50,size=.13) if 'small_plastic_torch' in IDX else None;folded(s,(-.36,0,-.02),20,.26,.20,.10,'#7a4a3a',3)
@pic('z-pack-baby@z')
def _(s,L):
    desk(s,(.05,.26,.52),(.0,.075,.0),46,'#b8a48a',win=.6,dof=(0,.07,.04),fstop=5.6);bottle(s,(-.13,0,.03),.62);teddy(s,(.02,0,-.03),1.);folded(s,(.19,0,-.02),-12,.15,.12,.055,'#dfe6ea',4);folded(s,(.19,.056,-.02),-16,.14,.11,.030,'#8fb0c4',2);s.model('rubber_duck_toy',(.15,0,.12),-30,size=.062)
def teddy(s,at,k=1.,c='#c4a071'):
    """a plain sewn bear with a short pile"""
    a=A(at,float);m=flat(c,.9,sheen=.6);pad_=flat('#e3c9a0',.9,sheen=.4);P=[((0,.062,0),.052,(1,1.12,.92)),((0,.148,.006),.043,(1.06,.95,.95)),((-.034,.184,0),.0165,(1,1,.55)),((.034,.184,0),.0165,(1,1,.55)),((-.052,.080,.018),.020,(1.45,.8,.8)),((.052,.080,.018),.020,(1.45,.8,.8)),((-.034,.022,.050),.023,(.85,.85,1.55)),((.034,.022,.050),.023,(.85,.85,1.55))];rs=np.random.RandomState(4);X=[]
    for i,(q,r,sq) in enumerate(P):
        M=RZ((38 if i==4 else -38 if i==5 else 0))@RY((-14 if i==6 else 14 if i==7 else 0));V,F=sph(40,24);V=V*A(sq)*r*k@np.eye(3);V=V@M.T+a+A(q)*k;s.mesh(V,F,m,sub=1);n=int(26000*r*r/.0025);u=nrm_(rs.normal(size=(n,3)));p0=(u*A(sq)*r*k)@M.T+a+A(q)*k;N=nrm_((u/A(sq))@M.T);d=nrm_(N+rs.normal(size=(n,3))*.45);L_=rs.uniform(.0028,.0052,n)[:,None]*k;import folk;X.append(np.stack([p0,p0+d*L_*.5,p0+nrm_(d+rs.normal(size=(n,3))*.5)*L_],1))
    import folk;folk.strands(s,np.concatenate(X),.00016,.00005,folk.hairmat(c,.6))
    ball(s,a+A([0,.140,.043])*k,.019*k,pad_,(1.15,.85,.85),24);dk=flat('#1b1410',.12,coat=1.);[ball(s,a+A([x,.160,.0405])*k,.0046*k,dk,n=16) for x in(-.0165,.0165)];ball(s,a+A([0,.147,.0605])*k,.0058*k,dk,(1.3,.85,.7),16);tube(s,curve([a+A([-.008,.131,.0600])*k,a+A([0,.128,.0615])*k,a+A([.008,.131,.0600])*k],12),.0008*k,dk,8)
@pic('z-pack-car@z')
def _(s,L):
    s.cam((.35,.95,1.45),(.0,.20,-.05),42);yardy_(s);s.model('old_tyre',(-.36,0,-.32),20);s.model('metal_jerrycan_green',(.30,0,-.30),-14,size=.46);folded(s,(-.02,0,.02),12,.36,.28,.11,'#7a4a3a',3);s.model('medical_box',(-.02,.112,.02),-10,size=.24);torchlit(s,(.40,.030,.22),(-1,0,.4),1.) if 0 else s.model('signal_flashlight',(.34,0,.20),30,size=.20);red=flat('#c62a1c',.35,coat=.3,emit=.05);n=A([0,.25,1.]);c=A([-.42,.0,.18])
    T=lambda r:[c+A([math.sin(q)*r,.155+math.cos(q)*r,-.03*math.cos(q)]) for q in(0,2.0944,4.1888)];V=T(.24)+T(.155);s.mesh(V,[[0,3,4,1],[1,4,5,2],[2,5,3,0]],red,smooth=False,solid=.010)
    m1=flat('#c62a1c',.5);m2=flat('#1f2326',.5);[tube(s,curve([(.02+.02*k,.006,.34),(.12,.007,.42+.02*k),(.24,.012,.36+.03*k),(.16,.018,.30+.02*k),(.05,.012,.36+.02*k),(.14,.008,.46),(.30,.007,.44+.03*k)],60),.0065,(m1,m2)[k],12) for k in(0,1)]
def yardy_(s): s.sky('residential_garden',.8,rot=60,res='2k');s.floor(scanned('patio_tiles',1.6),size=30);s.sun((-2.4,2.0,1.2),5.5,(1,.82,.60),.8);s.area((2,2,2.5),(0,.2,0),40,2.,(.82,.90,1))
@pic('z-more-water@z')
def _(s,L):
    desk(s,(.10,.36,.92),(.01,.15,.0),44,'#7f9aa6',win=.75,dof=(0,.15,.04),fstop=5.6);[bigbottle(s,(x,0,z),1.) for x,z in((-.25,.0),(-.14,.05),(-.20,-.12))];jerry(s,(.12,0,-.05),'#3f7fa8','Water','#17324a',.86);tumbler(s,(-.02,0,.13),.75)
@pic('z-more-torch@z',spp=24)
def _(s,L):
    nightdesk(s,(.10,.30,.50),(.02,.035,.0),44,amb=.10,moon=7);torchlit(s,(-.09,.028,.04),(1,.02,-.30),1.);candle(s,(-.13,0,-.17),.10);candle(s,(-.03,0,-.24),.07)
@pic('z-more-wash@z')
def _(s,L):
    desk(s,(.08,.27,.56),(.0,.075,.0),46,'#9fb0a8','WoodFloor040',win=.7,dof=(0,.07,.03),fstop=5.6);pump(s,(-.14,0,.03));looroll(s,(.04,0,.05),0);looroll(s,(.13,0,-.05),30);looroll(s,(.09,.101,-.01),160);folded(s,(-.02,0,-.12),8,.20,.14,.06,'#c98a3a',3);slab(s,(-.05,.012,.13),(0,1,0),(.4,0,-1),.055,.085,.024,flat('#f2ead6',.35,coat=.3,sss=.4),r=.018,bevel=.006)
@pic('z-more-deck@z')
def _(s,L):
    desk(s,(.04,.30,.36),(.0,.012,.0),46,'#7f8f9c',win=.6)
    C=[('Give CPR','#b3261e'),('Stop bleeding','#b3261e'),('Cool a burn','#b3261e'),('Make water safe','#187253'),('Keep warm','#187253')];rs=np.random.RandomState(3)
    def card(t,c):
        def f(d,q,I):
            d.rectangle([0,0,I.width,I.height],fill='#fbfaf6');d.rectangle([0,0,I.width,96*q],fill=c);ctext(d,24,50,t,40,'#fff',q,'lm')
            for i in range(5): y=150+i*78;d.ellipse([22*q,(y-20)*q,62*q,(y+20)*q],fill=c);ctext(d,42,y,str(i+1),26,'#fff',q);[d.rounded_rectangle([82*q,(y-14+k*20)*q,(82+w)*q,(y-4+k*20)*q],4*q,fill='#9aa8b0') for k,w in enumerate((rs.randint(190,270),rs.randint(110,200)))]
        return f
    w=flat('#fbfaf6',.45)
    for i,(t,c) in enumerate(C): an=math.radians(-34+i*17);u=A([math.sin(an),0,-math.cos(an)]);p=A([0,.003+i*.0022,.10])+u*.105;slab(s,p,(0,1,0),u,.088,.130,.0012,w,r=.006,facemat=picmat(art('ck'+t.replace(' ',''),360,532,card(t,c)),.35,0,.4))
@pic('z-more-trolley@z')
def _(s,L):
    s.cam((.95,1.22,1.75),(.02,.62,-.10),40);s.sky('small_empty_room_1',.55,rot=90);s.floor(scanned('floor_tiles_06' if 'floor_tiles_06' in IDX else 'patio_tiles',1.2),size=12);s.area((-1.5,2.8,1.8),(0,.6,0),70,1.8,(1,.95,.88));s.area((2.4,2.,1.),(0,.6,0),36,1.6,(.86,.92,1));w=scanned('beige_wall_001',2.,tint='#a9b7bd',nst=.4);s.wall(w,-6,6,-1.7,3.)
    for y in(.12,.52,.92,1.32,1.72):
        s.box((0,y,-1.45),(4.4,.03,.42),flat('#e9e9e4',.4),bevel=.004);rs=np.random.RandomState(int(y*100));x=-2.0
        while x<2.1: c=('#b5452f','#3f7f6a','#d9a21e','#2a62a0','#a8583f','#6a5a9a')[rs.randint(6)];h=rs.uniform(.12,.24);k=rs.uniform(.07,.12);[lathe(s,[(0,0),(k*.5,0),(k*.5,h),(0,h)],(x+j*k*1.06,y+.016,-1.38),flat(c,.35,coat=.3),20) for j in range(rs.randint(2,4))] if rs.rand()<.55 else [s.box((x+j*k*1.06,y+.016+h/2,-1.38),(k,h,.09),flat(c,.5)) for j in range(rs.randint(2,4))];x+=k*3.4
    st=flat('#cfd4d6',.18,metal=1);T=lambda a,b,r=.0022:tube(s,[a,b],r,st,8);G=lambda u,v,y:A([-.40+u*.80+(.05*(1-y)*(1 if u<.5 else -1)*2*abs(u-.5)*1.0),.46+y*.42,-.38+v*.52+(.04*(1-y)*(1-2*v))])
    for y in np.linspace(0,1,9): [T(G(*a,y),G(*b,y),.0022 if 0<y<1 else .0055) for a,b in(((0,0),(1,0)),((1,0),(1,1)),((1,1),(0,1)),((0,1),(0,0)))]
    for u in np.linspace(0,1,23): [T(G(u,v,0),G(u,v,1)) for v in(0,1)];T(G(u,0,0),G(u,1,0))
    for v in np.linspace(0,1,15): [T(G(u,v,0),G(u,v,1)) for u in(0,1)];T(G(0,v,0),G(1,v,0))
    [tube(s,curve([(-.40,.88,z),(-.50,.96,z),(-.54,.98,z)],14),.011,st,14) for z in(-.36,.12)];tube(s,[(-.54,.98,-.40),(-.54,.98,.16)],.017,flat('#c62a1c',.35,coat=.4),20)
    for z in(-.32,.08): tube(s,curve([(-.36,.46,z),(-.38,.20,z),(-.30,.145,z),(.0,.15,z),(.34,.13,z)],40),.011,st,14)
    for x,z in((-.34,-.32),(-.34,.08),(.32,-.32),(.32,.08)): s.box((x,.105,z),(.03,.07,.034),flat('#5a6166',.4,metal=.6));lathe_to(s,[(0,-.012),(.040,-.012),(.045,-.008),(.045,.008),(.040,.012),(0,.012)],(x,.046,z),A([0,0,1.]),flat('#1f2326',.7),40)
    R=np.random.RandomState(6);
    for i,(x,z) in enumerate([(u,v) for v in(-.28,-.12,.04) for u in(-.28,-.16,-.04,.08,.20)]):
        c=('#b5452f','#3f7f6a','#d9a21e','#2a62a0','#a8583f')[i%5];t=('Beans','Peas','Corn','Tuna','Soup')[i%5];tin(s,(x,.47,z),c=c,txt=t,yaw=R.randint(-30,30));(tin(s,(x+.02,.578,z),c=('#d9a21e','#b5452f','#6a5a9a')[i%3],txt=('Corn','Tomatoes','Plums')[i%3],yaw=R.randint(-30,30)) if i%2 else None)
    [bigbottle(s,(.31,.47,z),.95) for z in(-.24,-.10,.04)];s.model('compost_bag_02',(0,0,0),0,size=.1) if 0 else s.box((-.10,.735,-.10),(.20,.09,.14),scanned('Paper003' if 'Paper003' in IDX else 'Cardboard001',.2,tint='#e8dcc0'),rot=14,bevel=.018);s.box((.10,.74,-.16),(.17,.10,.10),flat('#c98a3a',.5),rot=-20,bevel=.006);bread(s,(-.26,.69,-.02),20,.24)
@pic('z-sofa@z')
def _(s,L):
    s.cam((.35,1.05,2.0),(-.05,.45,-.6),40);living(s,2,back=-1.35,sofax=-.05,win=1.45,tab=True,plant=True);cloth(s,(.45,.62,-.55),(.75,.95),blankmat('#c98a3a'),0,[],yaw=10,drop=.02,wrinkle=.05,frames=30) if 0 else None
