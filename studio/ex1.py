# the last scenes: garden, animals' homes, washing, gates and leftovers
from acts import *
from core2 import *
from core4 import desk,steam,biro,bottle
from core3 import sofa1
from sk1 import *
from sk2 import door,beam
from lg1 import *
from lg2 import scissors,hay,sock,heap,panel,garden,flour_
G='#5a7a33'
def soilm(): return scanned('brown_mud_leaves_01' if 'brown_mud_leaves_01' in IDX else 'forrest_ground_01',.7,tint='#4a3424')
@pic('water@shock')
def _(s,L): PICS['water@burns'][0](s,L)
@pic('rinse@off-wound',sub=2)
def _(s,L): PICS['water@burns'][0](s,L);L.o.clear();L.tag((152,20),'5 to 10 minutes',12)
@pic('bag@sk-leave')
def _(s,L):
    s.cam((.45,.92,1.35),(.0,.28,-.25),42);living(s,5,back=-1.35,sofa=False,tab=False,plant=False,win=None);rucksack(s,(-.26,0,-.40),12);s.model('medical_box',(.22,0,-.36),-16,size=.34);s.model('plastic_jerrycan' if 'plastic_jerrycan' in IDX else 'plastic_bottle_gallon',(.58,0,-.42),20,size=.40);folded(s,(-.30,0,.10),10,.32,.25,.10,'#a8583f',2);bottle(s,(.10,0,.02));phone(s,(.33,.012,.08),(0,1,.02),(.3,0,-1),screen=art('spin',360,740,scr_map(True,'ME2 3AB, Strood')));torchlit(s,(.55,.022,.02),(-.7,0,.5),1.,on=False)
def rucksack(s,at,yaw,c='#4f6a58',c2='#c98a3a'):
    a=A(at,float);R=RY(yaw);m=scanned('denim_fabric_05' if 'denim_fabric_05' in IDX else 'rough_linen',.14,tint=c,box=True);b=lambda q,z,mm=m,bv=.05:s.box(tuple(a+R@A(q,float)),z,mm,rot=yaw,bevel=bv);b((0,.27,0),(.36,.52,.22));b((0,.17,.125),(.27,.22,.09),m,.035);b((0,.50,.02),(.38,.10,.27),m,.045);[b((q*.205,.17,0),(.07,.22,.15),m,.03) for q in(-1,1)];st=flat('#2a2f33',.6);[b((q*.09,.36,.118),(.022,.30,.006),st,.002) for q in(-1,1)];[b((q*.09,.29,.176),(.030,.034,.010),flat('#17191b',.35),.003) for q in(-1,1)];b((0,.275,.172),(.25,.008,.006),flat('#c9a24a',.3,metal=1),.001);roll(s,a+R@A([-.24,.60,.0]),a+R@A([.24,.60,.0]),.058,blankmat(c2));[tube(s,[a+R@A([q*.13+0*t,.60+.061*math.cos(t),.061*math.sin(t)]) for t in np.linspace(0,6.28,30)],.0045,st,8) for q in(-1,1)];tube(s,curve([a+R@A(p) for p in((-.05,.545,-.08),(-.04,.60,-.10),(.04,.60,-.10),(.05,.545,-.08))],20),.008,st,10)
@pic('flush@sk-toilet')
def _(s,L):
    s.cam((.55,1.15,.95),(.0,.42,-.55),42);living(s,2,back=-1.05,sofa=False,tab=False,plant=False,win=None);c=flat('#f4f5f3',.10,coat=1.);a=np.linspace(0,2*np.pi,96,endpoint=False);V=[];pr=((.0,.10,.10),(.02,.105,.12),(.12,.09,.10),(.22,.10,.12),(.32,.155,.20),(.385,.185,.235),(.405,.188,.240),(.405,.150,.195),(.36,.135,.175),(.26,.09,.12),(.21,.05,.07),(.205,.001,.001))
    for y,rx,rz in pr: V+=[A([math.cos(t)*rx,y,-.42+math.sin(t)*rz*(1.12 if math.sin(t)>0 else .92)]) for t in a]
    i=np.arange(96);s.mesh(V,np.concatenate([np.stack([k*96+i,(k+1)*96+i,(k+1)*96+(i+1)%96,k*96+(i+1)%96],1) for k in range(len(pr)-1)]),c,sub=1);s.box((0,.60,-.86),(.40,.38,.19),c,bevel=.02);s.box((0,.80,-.86),(.42,.03,.21),c,bevel=.012);lathe(s,[(0,0),(.022,0),(.022,.008),(0,.010)],(0,.815,-.86),flat('#c9cdd0',.15,metal=1));s.box((0,.20,-.70),(.20,.40,.20),c,bevel=.03);lathe(s,[(0,.225),(.062,.225)],(0,0,-.42),flat('#cfe6ec',.02,trans=.8));pail(s,(.42,0,-.30),'#2a6fa0',.15,.27,.82);s.model('plunger',(-.40,0,-.75),0,size=.45) if 'plunger' in IDX else None
@pic('pit@sk-toilet')
def _(s,L):
    garden(s,(.45,1.15,1.65),(.0,.10,-.25),40);hole=lambda x,z:(np.abs(x+.05)<.34)&(np.abs(z+.25)<.34);turf(s,-2.6,2.6,-2.8,1.0,90000,G,.05,avoid=lambda x,z:hole(x,z)|((x-.68)**2+(z+.3)**2<.12));so=soilm();s.box((-.05,.008,-.25),(.66,.02,.66),flat('#120c08',1.));[s.box(c,q,so,bevel=.01) for c,q in(((-.05,.03,-.60),(.74,.06,.06)),((-.05,.03,.10),(.74,.06,.06)),((-.40,.03,-.25),(.06,.06,.74)),((.30,.03,-.25),(.06,.06,.74)))];heap(s,(.70,.0,-.30),.34,.26,'#4a3424',4,so);s.model('rusted_spade_01',(.62,.12,-.10),20,size=.95,tilt=-24);L.tag((56,20),'30 m from water',11.5)
@pic('lidpit@sk-toilet')
def _(s,L):
    garden(s,(.35,.95,1.25),(.0,.10,-.20),42);turf(s,-2.2,2.2,-2.6,.9,70000,G,.05,avoid=lambda x,z:(np.abs(x+.05)<.40)&(np.abs(z+.22)<.36));w=scanned('WoodFloor034',.6);[s.box((-.05,.025,-.22+q*.135),(.74,.035,.125),w,bevel=.004) for q in(-2,-1,0,1,2)];[s.box((-.05+x,.052,-.22),(.07,.022,.66),w,bevel=.003) for x in(-.24,.24)];tube(s,curve([(-.13,.062,-.22),(-.11,.10,-.22),(.01,.10,-.22),(.03,.062,-.22)],20),.010,flat('#3a2418',.5),12);pail(s,(.52,0,-.02),'#8f9599',.14,.24);heap(s,(.52,.17,-.02),.115,.05,'#8f8a84',3,flat('#8f8a84',.95));s.model('trowel_01',(.50,.20,-.04),60,size=.24)
@pic('cook@sk-forage')
def _(s,L):
    desk(s,(.05,.32,.46),(.0,.04,.0),44,'#a9957c');bowl(s,(-.04,0,.0),.12,.075,'#c4c9cc');rs=np.random.RandomState(3);m=LMAT(s,'#4f7f3a','#9fbf7a');[leaf(s,A([-.04+math.cos(t)*r,.050+rs.uniform(0,.025),math.sin(t)*r]),A([math.cos(t+rs.uniform(-1,1)),rs.uniform(.1,.7),math.sin(t+rs.uniform(-1,1))]),rs.uniform(.045,.07),rs.uniform(.028,.04),m,.7,.18,i,fr=8,n=22,k=11) for i,(t,r) in enumerate(zip(rs.uniform(0,6.28,46),.075*np.sqrt(rs.rand(46))))];splash(s,(-.04,.10,.0),R=.04,n=26);s.model('garden_gloves_01',(.18,0,.02),-20,size=.22)
def sprouted(s,at,k,seed): potato(s,at,k,seed);rs=np.random.RandomState(seed);m=flat('#a9b36a',.45,sss=.3);[tube(s,curve([A(at)+A([x,.044*k,z]),A(at)+A([x*1.2,.058*k,z*1.2]),A(at)+A([x*1.3+rs.uniform(-.004,.004),.070*k,z*1.3])],10),np.linspace(.0036,.0022,10),m,10) for x,z in zip(rs.uniform(-.018,.018,4),rs.uniform(-.012,.012,4))]
@pic('seedp@sk-grow')
def _(s,L):
    desk(s,(.05,.34,.42),(.0,.04,.0),44,'#a9957c');opencrate(s,(-.02,0,-.02),.38,.26,.055,6);[sprouted(s,(-.02+(i-1.5)*.088,.012,-.02+(j-1)*.075),.95,i*7+j) for i in range(4) for j in range(3)];slab(s,(.235,.003,.10),(0,1,0),RY(-14)@A([0,0,-1.]),.10,.07,.002,flat('#f6efdc'),r=.003,facemat=picmat(art('cert',300,210,lambda d,q,I:(d.rectangle([0,0,I.width,I.height],fill='#f6efdc'),d.rectangle([0,0,I.width,54*q],fill='#187253'),ctext(d,150,28,'Certified',34,'#fff',q),ctext(d,150,105,'Seed',46,'#22344a',q),ctext(d,150,160,'potatoes',40,'#22344a',q))),.6))
def plot(s,cam,to,ridges=3,lens=42,size=(2.4,1.7),h=.05,c=(0,.03,-.30)): garden(s,cam,to,lens);turf(s,-3,3,-3.2,1.4,90000,G,.05,avoid=lambda x,z:(np.abs(x-c[0])<size[0]/2+.02)&(np.abs(z-c[2])<size[1]/2+.02));soil(s,c,size[0],size[1],soilm(),2,ridges,h)
@pic('trench@sk-grow')
def _(s,L): plot(s,(.35,.85,1.10),(.0,.05,.02),2,h=.085);[sprouted(s,(-.80+i*.29,.016,.125),1.45,i+3) for i in range(6)];s.model('rusted_spade_01',(.72,.10,-.35),10,size=.9,tilt=-14);L.tag((56,20),'15 cm deep',11.5);L.arrow(A([.21,.30,.125]),A([.21,.10,.125]))
def potplant(s,at,k=1.,seed=0,c='#4f7a34',ill=0):
    rs=np.random.RandomState(seed);m=LMAT(s,c,'#9fbf7a');m2=LMAT(s,'#6a5a2a','#8a7a4a') if ill else None;st=flat('#6f8f4a',.6);a=A(at,float)
    for q in range(6):
        t=q*1.05+rs.uniform(-.2,.2);top=a+A([math.cos(t)*.09*k,.23*k*rs.uniform(.8,1.1),math.sin(t)*.09*k]);tube(s,curve([a,a+(top-a)*.5+A([0,.02*k,0]),top],10),np.linspace(.006,.003,10)*k,st,8)
        for i in range(7): f=.35+.10*i;b=a+(top-a)*min(1,f);u=t+i*2.4;leaf(s,b,A([math.cos(u),rs.uniform(.15,.7),math.sin(u)]),.095*k*rs.uniform(.8,1.15),.058*k,m2 if ill and rs.rand()<.35 else m,.8,.10,rs.randint(999),n=9,k=7)
@pic('earth@sk-grow')
def _(s,L): plot(s,(.45,.85,1.25),(.0,.12,-.28),3,h=.075,c=(0,.05,-.30));[potplant(s,(-.85+i*.42,.10,z),.85,i+int(z*9)+20) for i in range(5) for z in(-.30-.567,-.30,.267)];L.tag((56,20),'Soil up to the leaves',10)
@pic('blight@sk-grow')
def _(s,L):
    garden(s,(.05,.34,.36),(.0,.16,-.02),46);soil(s,(0,.05,-.2),3,2.4,soilm(),2);potplant(s,(.0,.02,-.08),1.25,5,'#5f7a34',1);potplant(s,(-.45,.02,-.35),1.1,8);potplant(s,(.46,.02,-.40),1.1,9);h=grown(s,'joy').stand((.42,0,.45),225,lean=30);h.root=h.root-A([0,.55,0]);h.go();scissors(s,(.13,.175,.05),30);h.hand('R',A([.17,.18,.09]),nrm(A([-.6,-.1,-.6])),nrm(A([-.3,-.9,0])),None,'grip',palmk=.8);h.go();h.dress(headless=True)
@pic('sack@sk-grow')
def _(s,L):
    s.cam((.30,.62,.95),(.0,.17,-.12),42);living(s,5,back=-1.05,sofa=False,win=None,tab=False,plant=False,pic=False);bag=scanned('rough_linen',.16,tint='#b08a5a');a=np.linspace(0,2*np.pi,96,endpoint=False);V=[];rs=np.random.RandomState(1);pr=((.0,.02),(.0,.16),(.03,.20),(.12,.215),(.22,.20),(.29,.185),(.325,.200),(.330,.212),(.312,.222),(.285,.218),(.262,.208))
    for i,(y,r) in enumerate(pr): V+=[A([-.12+math.cos(t)*r*(1+.05*math.sin(5*t+y*9)+.02*math.sin(11*t)),y+.012*math.sin(4*t)*(y>.25),-.18+math.sin(t)*r*(1+.05*math.sin(5*t+y*9))]) for t in a]
    j=np.arange(96);F=np.concatenate([np.stack([k*96+j,(k+1)*96+j,(k+1)*96+(j+1)%96,k*96+(j+1)%96],1) for k in range(len(pr)-1)]);uv=np.stack([np.tile(np.arange(96)/96*1.3,len(pr)),np.repeat([p[0]+.05*i for i,p in enumerate(pr)],96)],1);s.mesh(V,F,bag,uv,F,sub=1,solid=.004);[potato(s,(-.12+math.cos(t)*r,.245+.03*(1-r/.15),-.18+math.sin(t)*r),1.2,i+3) for i,(t,r) in enumerate(zip(np.arange(16)*2.4,.14*np.sqrt(np.linspace(0,1,16))))];[potato(s,(.22+x,0,.05+z),1.2,q+40) for q,(x,z) in enumerate(((0,0),(.10,-.06),(.06,.08)))];L.tag((150,20),'Cool and dark',12)
@pic('squash@sk-store')
def _(s,L):
    s.cam((.12,.85,1.10),(.0,.52,-.45),42);living(s,3,back=-1.05,sofa=False,win=None,tab=False,plant=False,pic=False);w=scanned('WoodFloor040',.8);[s.box((0,y,-.75),(1.35,.035,.42),w) for y in(.36,.80)];[s.box((x,.45,z),(.05,.90,.05),w) for x in(-.65,.65) for z in(-.56,-.94)];[squashy(s,(x,.38,-.70),c,r) for x,c,r in((-.46,'#d9822a',.115),(-.18,'#7a8a4a',.10),(.10,'#c9a24a',.10))];opencrate(s,(.42,.378,-.72),.34,.28,.15,0);heap(s,(.42,.43,-.72),.13,.03,'#d9bd8a',3,scanned('forrest_ground_01',.2,tint='#d9bd8a'));[carrot(s,(.33+i*.035,.485,-.68),-80+i*9,.14,.016,False,i) for i in range(5)];[squashy(s,(x,.82,-.72),c,r) for x,c,r in((-.40,'#c9a24a',.10),(-.12,'#d9822a',.12),(.20,'#7a8a4a',.105),(.47,'#d9822a',.09))]
def onion(s,at,size=.075,rot=0): s.model('yellow_onion',at,rot,size=size)
@pic('dry@sk-store')
def _(s,L):
    s.cam((.05,1.25,.85),(.0,1.22,-.55),44);living(s,1,back=-1.05,sofa=False,win=.62,tab=False,plant=False,pic=False);w=scanned('WoodFloor040',.7);s.box((-.05,1.66,-.62),(1.5,.05,.05),w)
    for x in(-.42,-.22): tube(s,[(x,1.64,-.60),(x,1.00,-.60)],.007,flat('#c9b07a',.8),10);[onion(s,(x+(.030 if i%2 else -.030),1.42-i*.075,-.575),.082,i*50) for i in range(7)]
    rs=np.random.RandomState(1);m=LMAT(s,'#6f7f4a','#a9b07a')
    for x in(.05,.26): tube(s,[(x,1.64,-.60),(x,1.52,-.60)],.0025,flat('#c9b07a',.8),6);[leaf(s,A([x+rs.normal()*.006,1.53,-.60]),A([rs.normal()*.22,-1,rs.normal()*.18]),rs.uniform(.16,.28),.022,m,.05,.12,i,n=12,k=5) for i in range(34)]
@pic('nappy@ill','nappy@off-dehyd')
def _(s,L):
    desk(s,(.05,.28,.44),(.0,.045,.0),44,'#c2a58d');m=scanned('cotton_jersey',.12,tint='#f4f5f3',box=True)
    for q,(x,z,y0,r) in enumerate(((-.09,-.02,0,8),(-.088,-.018,.024,5),(-.092,-.02,.048,10),(.06,.04,0,-16))): folded(s,(x,y0,z),r,.125,.150,.024,m,2,seed=q);R=RY(r);y=y0+.0255;[s.box(tuple(A([x,y,z])+R@A([k*.040,0,.055])),(.034,.0016,.022),flat('#7fb3cf',.45),rot=r,bevel=.0006) for k in(-1,1)];s.box(tuple(A([x,y,z])+R@A([0,0,.055])),(.060,.0012,.012),flat('#a9cfdf',.45),rot=r,bevel=.0004)
    s.model('wall_clock',(.17,.02,-.08),0,tilt=-90,size=.15);L.tag((56,20),'No wee for 12 hours',10)
@pic('sandw@hypo')
def _(s,L):
    desk(s,(.05,.26,.42),(.0,.04,.0),46,'#a9957c');plate(s,(-.02,0,.0),.125,'#e9e4d8');cr=scanned('3DBread006',.2) if 0 else None;br=doughlike('#e8d2a4');cst=flat('#9a5f2c',.7)
    for k,(x,z,r) in enumerate(((-.055,.0,20),(.035,.01,-24))):
        R=RY(r);y=.012
        for h,mm,sc in((.016,br,1.),(.004,flat('#e9b84a',.35,sss=.3),1.03),(.004,LMAT(s,'#6fa03a','#cfe0a0'),1.07),(.005,flat('#c2382a',.25,coat=.5),.98),(.016,br,1.)):
            P=[(-.052,-.045),(.052,-.045),(-.052,.052)];V=[A([-.02+x,0,z])+R@A([a*sc,y+e,b*sc]) for e in(0,h) for a,b in P];s.mesh(V,[[0,1,2,2],[5,4,3,3],[0,3,4,1],[1,4,5,2],[2,5,3,0]],mm,smooth=False,bevel=.0015);h>.01 and s.mesh([A([-.02+x,0,z])+R@A([a,y+e,b]) for a,b,e in((-.053,-.0462,0),(.053,-.0462,0),(.053,-.0462,h),(-.053,-.0462,h))],[[0,1,2,3]],cst,smooth=False,solid=.0015);y+=h
    tumbler(s,(.16,0,-.06),.7);s.model('3DApple002',(-.19,.0,-.06),20,size=.08)
def doughlike(c): m=Mat('crumb');nz=m.noise(240,3);cc=lin(hx(c));m.L(m.mix(tuple(cc*.75),tuple(np.minimum(cc*1.15,1)),nz,'MIX'),m.I['Base Color']);m.I['Roughness'].default_value=.9;m.I['Subsurface Weight'].default_value=.2;m.L(m.bump(nz,.7,.002),m.I['Normal']);return m.m
# ---- hens' house, eggs
def coop(s,at,door_=1,night=False):
    a=A(at,float);w=scanned('WoodFloor034',.7);p=flat('#5f7f6a',.55);b=lambda c,q,m=w,r=0:s.box(tuple(a+A(c,float)),q,m,rot=r,bevel=.005);[b((x,.22,z),(.06,.44,.06)) for x in(-.55,.55) for z in(-.33,.33)];b((0,.46,0),(1.2,.05,.76))
    for i in range(6): y=.52+i*.095;b((0,y,-.36),(1.16,.088,.022),p);b((-.58,y,0),(.022,.088,.72),p);b((.58,y,0),(.022,.088,.72),p);(b((-.36,y,.36),(.44,.088,.022),p),b((.36,y,.36),(.44,.088,.022),p)) if i<4 else b((0,y,.36),(1.16,.088,.022),p)
    s.mesh([a+A(q) for q in((-.68,1.06,.46),(.68,1.06,.46),(.68,1.38,0),(-.68,1.38,0),(.68,1.06,-.46),(-.68,1.06,-.46))],[[0,1,2,3],[3,2,4,5]],scanned('clay_roof_tiles' if 0 else 'WoodFloor034',.8),[[0,0],[1.6,0],[1.6,.7],[0,.7],[1.6,1.4],[0,1.4]],[[0,1,2,3],[3,2,4,5]],smooth=False,solid=.03);s.mesh([a+A(q) for q in((-.56,1.06,.36),(.56,1.06,.36),(.0,1.34,.36))],[[0,1,2,2]],p,smooth=False,solid=.02) if 0 else None
    b((0,.70,.345),(.28,.40,.01),flat('#0c0806',1.));door_ and b((0,.71,.375),(.30,.42,.02),w);not door_ and b((0,.98,.38),(.30,.12,.02),w)
    n=9;[s.box(tuple(a+A([0,.46-.052*i,.40+.075*i])),(.26,.018,.03),w) for i in range(n)];s.mesh([a+A(q) for q in((-.14,.47,.37),(.14,.47,.37),(.14,.0,1.05),(-.14,.0,1.05))],[[3,2,1,0]],w,[[0,0],[.3,0],[.3,.8],[0,.8]],[[3,2,1,0]],smooth=False,solid=.02)
@pic('coop@sk-hens')
def _(s,L): garden(s,(1.15,1.15,2.45),(.0,.62,-.25),40);turf(s,-3.4,3.4,-3.4,1.6,110000,G,.045);coop(s,(-.05,0,-.45),0);hay(s,(-.05,.0,.75),(.45,.25),900,.02,2);wire(s,(-1.75,0,-1.2),(1.9,0,-1.2),1.1)
def wire(s,a,b,h,bury=False,g=.05,yb=0.):
    """posts with welded mesh between them"""
    a,b=A(a,float),A(b,float);L=np.linalg.norm(b-a);d=(b-a)/L;st=flat('#a9afb3',.3,metal=1);n=int(L/g);P=[[a+d*i*g+A([0,y,0]) for y in(yb,h)] for i in range(n+1)]+[[a+d*0+A([0,y,0]),a+d*L+A([0,y,0])] for y in np.arange(yb,h+.001,g)];strands(s,A(P),.0011,.0011,st);w=scanned('WoodFloor034',.6);k=max(2,int(L/1.1)+1);[s.box(tuple(a+d*L*i/(k-1)+A([0,h/2,0])),(.06,h+.06,.06),w) for i in range(k)]
@pic('mesh@sk-hens','fence@lg-pest')
def _(s,L):
    s.cam((.45,.40,1.80),(.0,.13,.0),42);s.sky('greenwich_park_02',.75,rot=60,res='2k');s.sun((-1.5,1.8,1.1),6.,(1,.82,.60),.8);s.area((-2,2,2.6),(0,.3,0),40,2,(.8,.88,1));ground(s,2.1,0,.55,[(.10,'brown_mud_leaves_01','#5a4030',.5),(.34,'forrest_ground_01','#8a6a4a',.6)],at=(0,0,-.05));wire(s,(-1.0,0,.02),(1.0,0,.02),.62);st=flat('#a9afb3',.3,metal=1);g=.05;P=[[A([-1.0+i*g,0,.234]),A([-1.0+i*g,-.20,.234]),A([-1.0+i*g,-.205,.36])] for i in range(41)]+[[A([-1.0,y,.236]),A([0,y,.236]),A([1.0,y,.236])] for y in(-.05,-.10,-.15,-.20)];strands(s,A(P),.0015,.0015,st);L.tag((150,124),'Bury the mesh',12)
@pic('feed@sk-hens')
def _(s,L):
    garden(s,(.30,.62,.90),(.0,.14,-.10),42);turf(s,-1.8,1.8,-2.2,.8,42000,G,.035,avoid=lambda x,z:(np.abs(x)<.52)&(np.abs(z+.02)<.26));m=flat('#a9b3b8',.32,metal=1);lathe(s,[(0,.01),(.17,.01),(.18,.02),(.18,.06),(.172,.06),(.170,.025),(0,.02)],(-.20,0,-.14),m,96);lathe(s,[(.10,.03),(.105,.03),(.105,.36),(.09,.39),(.03,.42),(0,.42)],(-.20,0,-.14),m,96);tube(s,curve([(-.26,.41,-.14),(-.25,.47,-.14),(-.15,.47,-.14),(-.14,.41,-.14)],20),.004,m,10);grain(s,(-.20,.022,-.14),.165,.018,'#c98f3f',2600,k=1.3);pail(s,(.24,0,-.16),'#2a6fa0',.13,.17,.85,False);grain(s,(.02,.0,.16),.20,.004,'#c98f3f',420,3,1.3);L.tag((150,22),'120 g each a day',11)
@pic('dusk@sk-hens',spp=22)
def _(s,L): s.cam((1.0,1.05,2.2),(.0,.62,-.25),40);s.sky('evening_meadow',.30,rot=140,res='2k');s.floor(scanned('forrest_ground_01',2.2),size=3.4);turf(s,-3.4,3.4,-3.4,1.6,90000,'#3f5a2a',.045);coop(s,(-.05,0,-.45),1);s.area((2.2,2.4,1.2),(0,.6,-.3),46,1.4,(.55,.66,1.));s.model('Lantern_01',(.72,0,.25),0,size=.36);s.point((.72,.19,.25),32,(1,.62,.30),.04);s.expo=1.0;L.tag((56,20),'Shut at dusk',12)
@pic('eggs@sk-hens')
def _(s,L):
    garden(s,(.12,.52,.62),(.0,.08,-.02),44);turf(s,-1.4,1.4,-1.8,.6,40000,G,.035,avoid=lambda x,z:(x*x+z*z<.06));s.model('wicker_basket_01',(-.02,0,-.02),20,size=.40);t=s.dims('wicker_basket_01');y=t[2]*.40/max(t)*.42;hay(s,(-.02,y*.6,-.02),(.12,.09),900,.03,1,L=.05);rs=np.random.RandomState(4);[ball(s,(-.02+math.cos(a)*r,y+.022+.018*(1-r/.10),-.02+math.sin(a)*r*.7),.0245,flat(('#c99a6e','#e3c4a0','#b98658','#efe3d0')[i%4],.5,sss=.25),(1,1.26,1),24) for i,(a,r) in enumerate(zip(np.arange(9)*2.4,.105*np.sqrt(np.linspace(0,1,9))))]
# ---- washing, a stair gate
@pic('line@sk-wash')
def _(s,L):
    garden(s,(.35,1.25,2.35),(.0,1.02,-.45),40);turf(s,-3.4,3.4,-3.4,1.6,90000,G,.045);w=scanned('WoodFloor034',.6);[s.box((x,.95,-.45),(.07,1.9,.07),w) for x in(-1.45,1.45)];y=lambda x:1.80-.10*(1-(x/1.45)**2);tube(s,[(x,y(x),-.45) for x in np.linspace(-1.45,1.45,40)],.003,flat('#e9e4d8',.7),8)
    for x,W,H,c,sd in((-1.0,.50,.62,'#f1efe8',1),(-.38,.52,.48,'#7f97ab',2),(.20,.40,.44,'#f1efe8',3),(.68,.36,.52,'#a8583f',4),(1.12,.30,.30,'#c8a05a',5)): hang(s,x,W,H,c,y,sd)
def hang(s,x,W,H,c,y,seed):
    rs=np.random.RandomState(seed);n,m=50,40;U,V_=np.meshgrid(np.linspace(-.5,.5,n),np.linspace(0,1,m));ph=rs.uniform(0,6);amp=.012+.05*V_;Zz=-.45+amp*np.sin(U*W*32+ph)+.05*V_**2*math.sin(ph)+.02*V_*np.sin(U*9+ph);X=x+U*W*(1-.03*V_);Y=np.array([[y(a) for a in r] for r in X])-V_*H-.004+.006*np.cos(U*W*32+ph)*0;V=np.stack([X,Y,Zz],-1).reshape(-1,3);i=np.arange(n*m).reshape(m,n);F=np.stack([i[1:,:-1].ravel(),i[1:,1:].ravel(),i[:-1,1:].ravel(),i[:-1,:-1].ravel()],1);s.mesh(V,F,scanned('terry_cloth' if seed%2 else 'rough_linen',.25,tint=c),np.stack([U.ravel()*W,V_.ravel()*H],1),F,sub=1,solid=.003);[s.box((x+q*W*.42,y(x+q*W*.42)-.01,-.45),(.012,.07,.014),scanned('WoodFloor040',.2),bevel=.002) for q in(-1,1)]
@pic('gate@sk-kids')
def _(s,L):
    s.cam((.42,1.05,1.75),(.0,.62,-.45),40);living(s,5,back=-2.6,sofa=False,win=None,tab=False,plant=False,pic=False);w=scanned('WoodFloor040',.9);wh=flat('#eceae3',.4,coat=.1);n=11
    for i in range(n): z=-.70-i*.25;y_=.185*(i+1);s.box((0,y_-.016,z),(.92,.032,.28),w,bevel=.006);s.box((0,y_-.10,z+.125),(.92,.17,.02),wh)
    [s.box((q*.56,1.35,-1.35),(.16,2.7,2.2),flat('#d9d0bd',.7),bevel=.002) for q in(-1,1)];[s.box((0,y_,-.36),(.92,.035,.03),wh,bevel=.006) for y_ in(.08,.80)];[tube(s,[(x,.08,-.36),(x,.80,-.36)],.0105,wh,14) for x in np.linspace(-.42,.42,12)];[s.box((q*.455,.44,-.36),(.03,.78,.035),wh,bevel=.006) for q in(-1,1)];s.box((.36,.84,-.36),(.13,.05,.045),flat('#546b78',.4),bevel=.01);c=child(s,face=('smile',),h=.86,age=.05).stand((-.10,0,.05),190,step=.1);t=A([-.02,.62,-.33]);bring(c,{'R':t,'L':t-A([.18,0,0])},.95,.2);c.hand('R',t,A([0,1,-.2]),A([0,0,-1]),None,'grip');c.hand('L',t-A([.18,0,0]),A([0,1,-.2]),A([0,0,-1]),None,'grip');c.go();c.dress()
# ---- fire, compost, soil
def flames(s,at,w,h,n=26,seed=0,e=22):
    """tongues of fire"""
    rs=np.random.RandomState(seed);m=Mat('fl');uv=m.co('UV');sp=m.N('ShaderNodeSeparateXYZ');m.L(uv,sp.inputs[0]);T=m.N('ShaderNodeBsdfTransparent');E=m.N('ShaderNodeEmission');X=m.N('ShaderNodeMixShader');r=m.N('ShaderNodeValToRGB');r.color_ramp.elements[0].color=(1,.52,.14,1);r.color_ramp.elements[1].color=(1,.10,.01,1);m.L(sp.outputs[1],r.inputs[0]);m.L(r.outputs[0],E.inputs[0]);E.inputs[1].default_value=e;lw=m.N('ShaderNodeLayerWeight');lw.inputs[0].default_value=.35;f=m.N('ShaderNodeMath',operation='MULTIPLY');inv=m.N('ShaderNodeMath',operation='SUBTRACT');inv.inputs[0].default_value=1.;m.L(lw.outputs[1],inv.inputs[1]);m.L(inv.outputs[0],f.inputs[0]);q=m.rng(sp.outputs[1],0,1,.42,.05);m.L(q,f.inputs[1]);m.L(f.outputs[0],X.inputs[0]);m.L(T.outputs[0],X.inputs[1]);m.L(E.outputs[0],X.inputs[2]);m.L(X.outputs[0],m.nt.nodes['Material Output'].inputs[0])
    for i in range(n):
        a=rs.uniform(0,6.28);r0=w*math.sqrt(rs.rand());b=A(at)+A([math.cos(a)*r0,0,math.sin(a)*r0*.7]);H=h*(1-.6*r0/w)*rs.uniform(.6,1.1);R0=w*rs.uniform(.10,.22);t=np.linspace(0,1,22);k=12;ph=rs.uniform(0,6);V=[];U=[]
        for u in t:
            c=b+A([math.sin(u*5+ph)*.10*H*u,u*H,math.cos(u*4+ph)*.08*H*u]);rr=R0*(math.sin(math.pi*min(1,u*.86+.14))**.9)*(1-u)**.35+.0002
            for j in range(k): v=6.2832*j/k;V.append(c+A([math.cos(v)*rr,0,math.sin(v)*rr]));U.append((j/k,u))
        j=np.arange(k);F=np.concatenate([np.stack([q_*k+j,q_*k+(j+1)%k,(q_+1)*k+(j+1)%k,(q_+1)*k+j],1) for q_ in range(21)]);o=s.mesh(V,F,m.m,U,F);o.visible_shadow=False
    s.point(A(at)+A([0,h*.35,0]),h*h*170,(1,.42,.12),w*.6)
@pic('kindle@lg-wood',spp=26)
def _(s,L):
    s.cam((.15,.78,1.25),(.0,.18,-.05),42);s.sky('evening_meadow',.35,rot=140,res='2k');s.floor(scanned('forrest_ground_01',2.2),size=3.2);turf(s,-3.2,3.2,-3.2,1.,80000,'#4a5a2a',.05,avoid=lambda x,z:x*x+z*z<.32);bm,em=barkm(),endgrain();rs=np.random.RandomState(3);[s.model('stone_01' if 'stone_01' in IDX else 'rock_07',(math.cos(a)*.40,0,math.sin(a)*.34),a*57,size=rs.uniform(.17,.23)) for a in np.linspace(0,6.28,12)[:-1]];[log(s,(math.cos(a)*.26,.03,math.sin(a)*.22),(math.cos(a)*-.03,.20,math.sin(a)*-.03),.032,(0,2,4)[i%3],i,bm,em) for i,a in enumerate(np.linspace(0,6.28,8)[:-1])];st=scanned('WoodFloor040',.3,box=True);[tube(s,[A([math.cos(a)*.15,.02,math.sin(a)*.13]),A([math.cos(a+2.6)*.05,.13,math.sin(a+2.6)*.05])],.006,st,8) for a in rs.uniform(0,6.28,16)];flames(s,(0,.05,0),.12,.42,30,2);s.expo=.1;L.tag((56,124),'Paper, thin, then thick',9.5)
@pic('flames@sk-fire',spp=26)
def _(s,L):
    s.cam((.30,1.30,1.15),(.02,1.06,-.58),40);living(s,5,back=-1.05,sofa=False,win=None,tab=False,plant=False,pic=False,fill=.25);s.model('electric_stove',(-.05,0,-.66),0);pan(s,A([-.16,.868,-.55]),.13,.055,'#23282c');flames(s,(-.16,.90,-.55),.12,.62,34,5+int(mv('ph')*12)*3,26);from sk2 import smoke;smoke(s,1.25,2.6,2.2,(.10,.09,.08));s.expo=.05;L.say((152,24),'Out!',(196,60),15)
def pallet(s,c,w,h,rot=0,m=None):
    m=m or scanned('WoodFloor034',.6);R=RY(rot);b=lambda q,z:s.box(tuple(A(c)+R@A(q,float)),z,m,rot=rot,bevel=.004);[b((0,h*(i+.5)/6,.03),(w,h/6-.025,.018)) for i in range(6)];[b((x,h/2,0),(.07,h,.035)) for x in(-w/2+.04,0,w/2-.04)]
def scraps(s,c,R,h,seed=0,n=130):
    rs=np.random.RandomState(seed);cs=[LMAT(s,'#6f8f3a','#a9c97a'),LMAT(s,'#8a6a3a','#b09a6a'),LMAT(s,'#4f7a34','#9fbf7a'),LMAT(s,'#a98a4a','#c9b07a')]
    for i in range(n): a,r=rs.uniform(0,6.28),math.sqrt(rs.rand());y=h*(1-r**2.2);leaf(s,A(c)+A([math.cos(a)*r*R[0],y+.005,math.sin(a)*r*R[1]]),A([rs.normal(),rs.uniform(-.1,.5),rs.normal()]),rs.uniform(.06,.13),rs.uniform(.03,.06),cs[rs.randint(4)],.6,.2,i,n=8,k=6)
@pic('compost@lg-soil')
def _(s,L):
    garden(s,(.35,1.35,1.85),(.0,.34,-.35),40);turf(s,-3,3,-3.2,1.2,80000,G,.05,avoid=lambda x,z:(np.abs(x)<.55)&(np.abs(z+.45)<.5));pallet(s,(0,0,-.95),1.05,.72);pallet(s,(-.52,0,-.45),.96,.72,90);pallet(s,(.52,0,-.45),.96,.72,-90);heap(s,(0,.02,-.45),.50,.46,'#4a3424',6,soilm());scraps(s,(0,.10,-.42),(.44,.44),.42,2);[s.model(n,(x,.44,z),r,size=.075) for n,x,z,r in(('3DApple003',.10,-.30,20),('lemon',-.14,-.34,60))];hay(s,(0,.40,-.50),(.28,.22),700,.05,3)
@pic('forkc@lg-soil')
def _(s,L):
    garden(s,(.30,1.05,1.45),(.0,.30,-.25),40);turf(s,-2.6,2.6,-3,1.,80000,G,.05,avoid=lambda x,z:(x*x+(z+.25)**2<.34));heap(s,(0,.0,-.25),.60,.40,'#3f2c1e',8,soilm());scraps(s,(0,.05,-.22),(.50,.46),.34,5,70);fork(s,(.18,.30,-.05),nrm(A([.32,.92,.22])),1.05);steam(s,(-.05,.40,-.25),.35,.12,.10);L.tag((52,20),'Turn it, damp it',11)
def fork(s,p,d,L_):
    d=nrm(d);X,U,N=frame(d,(0,0,1));p=A(p,float);st=flat('#8f979b',.35,metal=1);w=scanned('WoodFloor040',.4,box=True);tube(s,[p+d*.02,p+d*L_*.92],.016,w,18);[tube(s,curve([p+d*.05,p+X*q*.085+d*.0,p+X*q*.085-d*.10,p+X*q*.080-d*.28],20),np.linspace(.0085,.0035,20),st,10) for q in(-1,-.33,.33,1)];tube(s,[p+d*L_*.92+X*-.055,p+d*L_*.92+X*.055],.014,w,14)
@pic('cover@lg-soil')
def _(s,L): plot(s,(.40,.80,1.15),(.0,.03,-.28),0,h=.02);hay(s,(-.55,.03,-.30),(.62,.80),15000,.045,2,L=.13);rs=np.random.RandomState(1);[leaf(s,A([rs.uniform(.10,1.15),.03,rs.uniform(-1.1,.5)]),A([rs.normal(),1.5,rs.normal()]),rs.uniform(.035,.06),.030,LMAT(s,'#5f8f3a','#b7cf8a'),.9,.05,i,n=6,k=5) for i in range(420)];L.tag((52,122),'Straw',12);L.tag((148,122),'Clover',12)
@pic('dung@lg-soil')
def _(s,L): garden(s,(.35,1.0,1.55),(.0,.28,-.30),40);turf(s,-2.8,2.8,-3,1.,80000,G,.05,avoid=lambda x,z:(x*x+(z+.3)**2<.52));heap(s,(0,0,-.30),.78,.52,'#4a3220',11,scanned('brown_mud_leaves_01',.6,tint='#5a3e28') if 'brown_mud_leaves_01' in IDX else soilm());rs=np.random.RandomState(1);hayon(s,(0,0,-.30),.70,.48,2600);fork(s,(.38,.22,.05),nrm(A([.25,.95,.20])),1.0);L.tag((56,20),'6 months or more',11)
def hayon(s,c,R,h,n,seed=2,col='#c9a75a',L=.09):
    rs=np.random.RandomState(seed);a=rs.uniform(0,6.28,n);r=np.sqrt(rs.rand(n));x,z=np.cos(a)*r*R,np.sin(a)*r*R;y=h*np.clip(1-r**2.4,0,1)*.72+.012;t=np.linspace(-.5,.5,4)[None,:];b=rs.uniform(0,6.28,n);l=rs.uniform(.4,1.1,n)*L;P=np.stack([x[:,None]+np.cos(b)[:,None]*l[:,None]*t,y[:,None]+rs.uniform(-.25,.25,n)[:,None]*l[:,None]*t,z[:,None]+np.sin(b)[:,None]*l[:,None]*t],2)+A(c);strands(s,P,.0016,.0011,flat(col,.6))
# ---- seed saving
def tomato(s,at,r=.032,c='#c62a1c'): ball(s,A(at)+A([0,r*.88,0]),r,flat(c,.12,coat=.6,sss=.2),(1,.88,1),36);m=LMAT(s,'#4f7a34','#7a9a5a');[leaf(s,A(at)+A([0,r*1.70,0]),A([math.cos(t),.15,math.sin(t)]),r*.95,r*.24,m,.9,.05,i,n=8,k=5) for i,t in enumerate(np.arange(5)*1.257)]
def pod(s,at,yaw,L_=.085,r=.0085,c='#6f9a3a',beads=7,dry=False):
    R=RY(yaw);t=np.linspace(0,1,40);b=1+.16*np.cos(t*beads*2*np.pi)**2*(1 if not dry else 1.6);tube(s,[A(at)+R@A([(x-.5)*L_,r*.9,.010*math.sin(x*3.1)]) for x in t],r*np.sin(np.pi*np.clip(t,.03,.97))**.35*b,flat(c,.45 if not dry else .8,coat=.2 if not dry else 0,sss=.15),18)
@pic('four@lg-seed')
def _(s,L): desk(s,(.05,.34,.46),(.0,.03,.0),44,'#a9957c');[tomato(s,(-.15+x,0,-.05+z)) for x,z in((0,0),(.066,.018),(.028,-.060))];[pod(s,(-.14+i*.012,.0,.09+.018*i),14+7*i) for i in range(4)];[pod(s,(.03+.010*i,.0,.08+.017*i),-20+6*i,.135,.0062,'#5f8f3a',9) for i in range(5)];lettuce(s,(.13,0,-.06))
def lettuce(s,at): m=LMAT(s,'#7fae3f','#dbe6b0');rs=np.random.RandomState(2);[leaf(s,A(at)+A([math.cos(t)*.012,.008+.004*i,math.sin(t)*.012]),A([math.cos(t),.30+.075*i,math.sin(t)]),.105-.0028*i,.092-.002*i,m,.55-.02*i,.30,i,fr=6,n=20,k=15) for i,t in enumerate(np.arange(20)*2.4)]
@pic('ribbon@lg-seed')
def _(s,L): garden(s,(.10,.52,.72),(.0,.24,-.05),44);soil(s,(0,.05,-.2),3,2.6,soilm(),3);beanplant(s,(.0,.02,-.05),.52,3,True);[beanplant(s,(x,.02,z),.46,i+5) for i,(x,z) in enumerate(((-.48,-.35),(.50,-.40),(.02,-.70),(-.55,-.95),(.60,-1.0)))];L.tag((150,122),'Keep for seed',12)
def beanplant(s,at,H,seed,rib=False):
    rs=np.random.RandomState(seed);a=A(at,float);m=LMAT(s,'#4f7f34','#9fbf7a');tube(s,[a,a+A([0,H*1.15,0])],.006,scanned('WoodFloor040',.3,box=True),10);tube(s,[a+A([math.cos(t*22)*.014,t*H,math.sin(t*22)*.014]) for t in np.linspace(0,1,80)],.0032,flat('#6f8f4a',.6),8)
    for i in range(22): t=i/22;u=i*2.4;b=a+A([math.cos(u)*.012,t*H+.03,math.sin(u)*.012]);leaf(s,b,A([math.cos(u),.35,math.sin(u)]),rs.uniform(.075,.11),rs.uniform(.055,.075),m,.8,.06,rs.randint(999),n=9,k=7)
    for i in range(8): u=i*2.1;p=a+A([math.cos(u)*.045,H*(.35+.07*i),math.sin(u)*.045]);tube(s,[p+A([0,-.10*x,.004*math.sin(x*5)]) for x in np.linspace(0,1,20)],.0058*np.sin(np.pi*np.clip(np.linspace(0,1,20),.05,.95))**.4,flat('#7fa04a',.5,sss=.2),12)
    if rib: c=flat('#c9302a',.35,sheen=.6);k=a+A([0,H*.62,.022]);tube(s,[a+A([math.cos(t)*.020,H*.62,math.sin(t)*.020]) for t in np.linspace(0,6.28,30)],.0045,c,8);[s.mesh(*rbn(k,q),c,solid=.0008) for q in(-1,1)]
def rbn(k,q): t=np.linspace(0,1,20);V=[];[V.extend([k+A([q*(.015+.05*u),-.11*u+.012*math.sin(u*6),.01+.012*math.sin(u*5+q)]),k+A([q*(.015+.05*u)+.014,-.11*u+.012*math.sin(u*6)+.004,.01+.012*math.sin(u*5+q)])]) for u in t];i=np.arange(19)*2;return V,np.stack([i,i+1,i+3,i+2],1)
@pic('dry@lg-seed')
def _(s,L): desk(s,(.05,.28,.40),(.0,.02,.0),46,'#a9957c');[pod(s,(-.10+.045*(i%4)+.01*(i//4),.0+.010*(i//5),-.04+.035*(i//4)),20+31*i%80,.12,.0075,'#b98f5a',7,True) for i in range(11)];rs=np.random.RandomState(1);[ball(s,(.11+rs.normal()*.022,.006,.05+rs.normal()*.02),.0076,flat(('#e8dcc4','#8a3a2f')[i%2],.35,coat=.3),(1.35,.75,.9),12) for i in range(14)];L.tag((52,122),'Brown and rattling',10.5)
# ---- a little wheat
def wheat(s,x0,x1,z0,z1,n,h=.80,seed=1,c='#d9a94a',avoid=None,P0=None,lean=.10):
    rs=np.random.RandomState(seed)
    if P0 is None: x,z=rs.uniform(x0,x1,n),rs.uniform(z0,z1,n);k=np.ones(n,bool) if avoid is None else ~avoid(x,z);x,z=x[k],z[k];n=len(x);b=np.stack([x,0*x,z],1);d=np.stack([rs.normal(size=n)*lean+.05,np.ones(n),rs.normal(size=n)*lean],1)
    else: b,d=P0;n=len(b)
    H=h*rs.uniform(.86,1.08,n);cur=rs.normal(size=(n,2))*.10;t=np.linspace(0,1,7);S=b[:,None,:]+d[:,None,:]*(t[None,:,None]*H[:,None,None]);S[:,:,0]+=cur[:,:1]*t**3*H[:,None];S[:,:,2]+=cur[:,1:]*t**3*H[:,None];m=Mat('wh');q=m.N('ShaderNodeHairInfo');cc=lin(hx(c));m.L(m.mix(tuple(cc*.7),tuple(np.minimum(cc*1.35,1)),q.outputs['Random'],'MIX'),m.I['Base Color']);m.I['Roughness'].default_value=.5;strands(s,S,.0016,.0010,m.m)
    top=S[:,-1];up=nrm_(S[:,-1]-S[:,-2]+rs.normal(size=(n,3))*.02);E=top[:,None,:]+up[:,None,:]*(np.linspace(0,1,6)[None,:,None]*.085);strands(s,E,.0058,.0030,m.m);aw=np.repeat(np.arange(n),9);o=rs.uniform(0,.08,len(aw))[:,None];A0=top[aw]+up[aw]*o;dv=nrm_(up[aw]*1.4+rs.normal(size=(len(aw),3))*.42);strands(s,np.stack([A0,A0+dv*.035,A0+dv*.075],1),.0005,.0002,m.m)
from folk import nrm_
@pic('field@lg-grain')
def _(s,L): s.cam((.10,1.02,1.35),(.0,.66,-1.5),36,dof=(0,.75,.1),fstop=2.2);s.sky('farm_field_puresky' if 'farm_field_puresky' in IDX else 'kloofendal_48d_partly_cloudy_puresky',.9,rot=80,res='2k');s.sun((-1.6,1.1,-1.2),7.,(1,.80,.52),.8);s.floor(scanned('dry_ground_01' if 'dry_ground_01' in IDX else 'forrest_ground_01',2.,tint='#a98a5a'),size=40);wheat(s,-2.2,2.2,-2.6,.75,5200);wheat(s,-7,7,-10,-2.6,16000,seed=3);s.expo=.1;L.tag((56,124),'Golden and hard',11.5)
@pic('sow@lg-grain')
def _(s,L): plot(s,(.20,.95,1.05),(.0,.16,-.25),5,h=.018);h=grown(s,'kai').stand((.0,0,-1.02),0,lean=44);h.root=h.root-A([0,.22,0]);h.go();t=A([.03,.40,-.30]);h.hand('R',t,nrm(A([.05,-.55,.8])),nrm(A([0,-.8,-.5])),None,'relax');h.go();h.dress(floor=None);grain(s,(.03,.022,-.16),.28,.010,'#c98f3f',420,1,1.5);rs=np.random.RandomState(2);m=flat('#c98f3f',.5);[ball(s,(.03+rs.normal()*.05,rs.uniform(.08,.36),-.22+rs.normal()*.05),.0034,m,(1,.8,1.6),7) for _ in range(40)];L.tag((52,20),'October, 3 cm deep',10.5)
@pic('cover@lg-grain')
def _(s,L): plot(s,(.25,.70,.95),(.0,.12,-.25),6,h=.015);rs=np.random.RandomState(1);m=LMAT(s,'#6f9a3a','#b7cf8a');[leaf(s,A([x+rs.normal()*.01,.03,z+rs.normal()*.012]),A([rs.normal()*.5,2.2,rs.normal()*.4]),rs.uniform(.12,.20),.008,m,.8,.02,i,n=8,k=3) for i,(x,z) in enumerate([(x,z) for z in np.linspace(-1.05,.45,7) for x in np.linspace(-1.1,1.1,62)])];s.model('dandelion_01',(.10,.03,.12),20,size=.24);h=grown(s,'joy').stand((.95,0,.12),268,lean=36);h.root=h.root-A([0,.55,0]);h.go();touch(h,'R',A([.12,.12,.13]),nrm(A([-.6,-.55,-.35])),nrm(A([-.4,-.6,.5])),'pinch',maxmove=.7);h.dress(headless=True);L.tag((52,20),'Weed in spring',11.5)
@pic('sheaf@lg-grain')
def _(s,L):
    garden(s,(.35,.95,1.95),(.0,.48,-.25),40,sun=(-1.6,2.4,1.4));turf(s,-3,3,-3.2,1.4,30000,'#a9945a',.045)
    for i,(x,z,ty,tx) in enumerate(((-.30,-.25,.0,.22),(.28,-.25,.0,-.22),(-.01,-.52,.24,0),(.02,.02,-.24,0))): sheafb(s,(x,0,z),tx,ty,i)
def sheafb(s,at,tx,tz,seed,n=420,h=.80):
    rs=np.random.RandomState(seed);a,r=rs.uniform(0,6.28,n),np.sqrt(rs.rand(n));w=.42;b=np.stack([np.cos(a)*r*.13,0*a,np.sin(a)*r*.13],1);mid=np.stack([np.cos(a)*r*.055,0*a+h*w,np.sin(a)*r*.055],1);d=(mid-b);d=d/d[:,1:2];top=np.stack([np.cos(a)*r*.17,0*a+h,np.sin(a)*r*.17],1);t=A([tx,0,tz]);T=np.array([[1,tx,0],[0,1,0],[0,tz,1.]]);P=[]
    B0=(b@T.T+A(at)*1.);D=((top-b)/h)@T.T;wheat(s,0,0,0,0,n,h,seed,P0=(B0,D));c=A(at)+T@A([0,h*w,0]);tube(s,[c+A([math.cos(q)*.088,.006*math.sin(q*2),math.sin(q)*.088]) for q in np.linspace(0,6.28,50)],.009,flat('#b98a3a',.8),10)
@pic('flail@lg-grain')
def _(s,L):
    garden(s,(.25,1.05,1.35),(.0,.05,-.10),42,ground='patio_tiles');cloth(s,(0,.05,-.10),(1.7,1.2),scanned('rough_linen',.3,tint='#e6dcc4'),0,[],yaw=6,drop=.02,wrinkle=.03,frames=14);rs=np.random.RandomState(3);n=260;b=np.stack([rs.uniform(-.55,.05,n),rs.uniform(.03,.09,n),rs.uniform(-.40,.25,n)],1);a=rs.normal(size=n)*.35;wheat(s,0,0,0,0,n,.55,4,P0=(b,np.stack([np.cos(a),rs.normal(size=n)*.03,np.sin(a)],1)));grain(s,(.32,.035,.15),.20,.025,'#b9853f',2600,k=1.3);w=scanned('WoodFloor040',.4,box=True);tube(s,[(.62,.06,.40),(-.05,.10,-.42)],.014,w,14);tube(s,[(-.09,.10,-.44),(-.42,.09,-.18)],.021,w,16);tube(s,curve([(-.05,.10,-.42),(-.075,.13,-.45),(-.09,.10,-.44)],12),.005,flat('#3a2418',.6),8)
# ---- winter crops and pests
def kalep(s,at,k=1.,seed=0,c='#3f6f4a'):
    rs=np.random.RandomState(seed);a=A(at,float);m=LMAT(s,c,'#a9c79a');tube(s,[a,a+A([0,.24*k,0])],.014*k,flat('#8fa97a',.6),12)
    for i in range(16): t=i*2.4;y=(.05+.012*i)*k;leaf(s,a+A([0,y,0]),A([math.cos(t),.55+.06*i,math.sin(t)]),(.25-.006*i)*k,(.105-.002*i)*k,m,.7,.30,rs.randint(999),fr=9,n=24,k=13)
def cabp(s,at,R=.10,seed=0): cabbage(s,at,R,'#5f8a6a')
@pic('kale@lg-winter')
def _(s,L): plot(s,(.42,.85,1.25),(.0,.16,-.28),0,h=.02);[kalep(s,(-.78+i*.52,.02,z),1.05,i*5+int(z*7)+30) for i in range(4) for z in(-.72,-.10)]
@pic('picks@lg-winter')
def _(s,L): garden(s,(.10,.52,.62),(.0,.20,-.05),44);soil(s,(0,.05,-.2),3,2.6,soilm(),3);kalep(s,(-.05,.01,-.10),1.25,3);kalep(s,(-.65,.01,-.55),1.1,4);kalep(s,(.60,.01,-.60),1.1,6);h=grown(s,'joy').stand((.52,0,.42),232,lean=30);h.root=h.root-A([0,.55,0]);h.go();touch(h,'R',A([.14,.17,.08]),nrm(A([-.75,-.10,-.5])),nrm(A([-.2,-.8,-.4])),'pinch',maxmove=.7);h.dress(headless=True);L.tag((52,122),'Lowest leaves first',10.5)
@pic('net@lg-winter','net@lg-pest')
def _(s,L):
    plot(s,(.55,.95,1.55),(.0,.18,-.28),0,h=.02);[cabp(s,(-.80+i*.40,.02,z),.085,i) for i in range(5) for z in(-.60,-.05)];m=flat('#e9ecec',.35);R=.50;c=A([0,.0,-.32]);[tube(s,[c+A([x,math.sin(t)*.42,math.cos(t)*R]) for t in np.linspace(0,np.pi,30)],.006,m,10) for x in(-1.0,-.5,0,.5,1.0)];g=.028;P=[[c+A([x,math.sin(t)*.425,math.cos(t)*R*1.01]) for t in np.linspace(0,np.pi,30)] for x in np.arange(-1.02,1.03,g)]+[[c+A([x,math.sin(t)*.425,math.cos(t)*R*1.01]) for x in np.linspace(-1.02,1.02,30)] for t in np.linspace(0,np.pi,46)];strands(s,A(P),.00055,.00055,flat('#f4f6f6',.6))
def garlicb(s,at,k=1.):
    a=A(at,float);n=72;t=np.linspace(0,2*np.pi,n,endpoint=False);V=[];pr=((.0,.10),(.03,.55),(.18,.92),(.40,1.),(.62,.82),(.80,.42),(.92,.20),(1.25,.13),(1.6,.12))
    for y,r in pr: V+=[a+A([math.cos(q)*r*.030*(1-.10*abs(math.sin(q*4))**.5*(y<.85)),y*.038,math.sin(q)*r*.030*(1-.10*abs(math.sin(q*4))**.5*(y<.85))])*k for q in t]
    i=np.arange(n);m=Mat('gar');nz=m.noise(160,3);m.L(m.mix(tuple(lin(hx('#f1ece0'))),tuple(lin(hx('#cdb8c4'))),m.rng(nz,.45,.7,0,.8),'MIX'),m.I['Base Color']);m.I['Roughness'].default_value=.45;m.I['Subsurface Weight'].default_value=.25;s.mesh(V,np.concatenate([np.stack([q*n+i,(q+1)*n+i,(q+1)*n+(i+1)%n,q*n+(i+1)%n],1) for q in range(len(pr)-1)]),m.m,sub=1)
@pic('garlic@lg-winter')
def _(s,L): desk(s,(.05,.32,.48),(.0,.055,.0),44,'#a9957c');cal(s,(.11,.0,-.06),'OCTOBER',12,first=4);[garlicb(s,(-.15+x,0,.0+z),1.25) for x,z in((0,0),(.085,.03),(.03,-.075))];[ball(s,(-.02+i*.03,.010,.115+.01*(i%2)),.0098,flat('#e9dccf',.35,coat=.3,sss=.2),(.8,.85,1.7),14) for i in range(5)]
@pic('frame@lg-winter')
def _(s,L):
    garden(s,(.45,.95,1.35),(.0,.20,-.22),40);turf(s,-2.6,2.6,-2.8,1.,70000,G,.05,avoid=lambda x,z:(np.abs(x)<.62)&(np.abs(z+.25)<.42));w=scanned('WoodFloor034',.6);[s.box(c,q,w) for c,q in(((0,.09,.12),(1.16,.18,.03)),((0,.16,-.62),(1.16,.32,.03)),((-.57,.12,-.25),(.03,.24,.74)),((.57,.12,-.25),(.03,.24,.74)))];soil(s,(0,.05,-.25),1.08,.70,soilm(),3);rs=np.random.RandomState(1);[lettuce2(s,(-.42+i*.21,.055,z),rs) for i in range(5) for z in(-.45,-.25,-.05)]
    a,b=.19,.34;P=[(-.60,a,.16),(.60,a,.16),(.60,b,-.66),(-.60,b,-.66)];s.mesh(P,[[0,1,2,3]],filmmat(.05),smooth=False);[s.mesh(*beam(P[i],P[(i+1)%4],.035,.03),flat('#f1efea',.4),smooth=False) for i in range(4)];s.mesh(*beam((0,a,.16),(0,b,-.66),.03,.03),flat('#f1efea',.4),smooth=False)
def lettuce2(s,at,rs): m=LMAT(s,'#7fae3f','#cfe09a');[leaf(s,A(at),A([math.cos(t),.8+.1*i,math.sin(t)]),.075,.055,m,.7,.22,rs.randint(99),n=9,k=7) for i,t in enumerate(np.arange(8)*2.4)]
@pic('cloche@lg-pest')
def _(s,L):
    garden(s,(.12,.42,.60),(.0,.11,-.05),44);soil(s,(0,.05,-.2),2.6,2.2,soilm(),3);rs=np.random.RandomState(1);[(lathe(s,[(.108,.0),(.110,.002),(.108,.12),(.095,.175),(.060,.212),(.018,.228),(.018,.226),(.058,.2095),(.0925,.1735),(.1055,.119),(.1075,.002)],(x,.012,z),filmmat(.07),96),lathe(s,[(0,.226),(.010,.226),(.012,.238),(.018,.248),(.012,.258),(0,.261)],(x,.012,z),flat('#dfeef0',.04,trans=.8),40),lettuce2(s,(x,.015,z),rs)) for x,z in((-.17,-.02),(.17,-.12))];lettuce2(s,(-.42,.012,-.42),rs);lettuce2(s,(.0,.012,-.48),rs)
@pic('slug@lg-pest',spp=22)
def _(s,L):
    s.cam((.04,.16,.22),(.0,.022,-.01),50,dof=(0,.02,.01),fstop=9);s.sky('evening_meadow',.25,rot=140,res='2k');soil(s,(0,-.008,-.2),1.8,1.4,soilm(),3,h=.012);rs=np.random.RandomState(2);m=LMAT(s,'#6f9a3a','#cfe09a');[leaf(s,A([-.05,.006,-.05]),A([math.cos(t),.55,math.sin(t)]),.13,.085,m,.9,.16,i,n=18,k=11) for i,t in enumerate((-.2,1.1,2.4,3.8,5.0))];b=Mat('slug');nz=b.noise(330,3);cc=lin(hx('#5a4632'));b.L(b.mix(tuple(cc*.5),tuple(cc*1.3),nz,'MIX'),b.I['Base Color']);b.I['Roughness'].default_value=.12;b.I['Coat Weight'].default_value=1.;b.L(b.bump(nz,.5,.0008),b.I['Normal']);P=curve([(.075,.007,.035),(.050,.010,.045),(.018,.011,.036),(-.008,.011,.022),(-.024,.013,.004)],60);t=np.linspace(0,1,60);tube(s,P,.0098*np.sin(np.pi*np.clip(t*.93+.03,0,1))**.45*(1-.12*t),b.m,28);e=P[-1];[tube(s,curve([e+A([0,.004,0]),e+A([-.004,.012,q*.004]),e+A([-.008,.019,q*.008])],10),np.linspace(.0011,.0008,10),b.m,8) for q in(-1,1)];[ball(s,e+A([-.008,.0195,q*.008]),.0013,flat('#17120e',.2),n=8) for q in(-1,1)];s.area((.5,.6,.5),(0,.02,0),3.,.25,(.55,.68,1.));spot(s,(-.55,.45,.35),(0,.01,0),22,24);s.expo=.3
# ---- people outside
@pic('sund@lg-diet')
def _(s,L): garden(s,(.35,1.35,2.6),(.0,.95,-.3),38);turf(s,-3.4,3.4,-3.4,1.6,110000,G,.055);h=grown(s,'mei',face=('smile',('closed',.6))).stand((-.10,0,-.30),24,head=(0,-16,0),step=.35);s.area((-1.2,2.0,3.0),(0,1.1,0),120,1.6,(1,.90,.78));h.dress();c=child(s,face=('smile',),h=1.0,age=.08).stand((.52,0,-.18),-10,step=.3);t=(h.at('wrist.L')+A([.02,-.02,.03]));bring(c,{'R':t},.98,.2);c.dress();L.tag((52,20),'April to September',10.5)
@pic('walk@sk-map')
def _(s,L): s.cam((.30,1.35,2.75),(.05,1.0,-1.2),38);s.sky('ballawley_park' if 'ballawley_park' in IDX else 'greenwich_park_02',.8,rot=30,res='2k');s.sun((-1.8,1.7,-1.),6,(1,.82,.60),.8);s.floor(scanned('grass_path_2',2.6),size=4.2);turf(s,-4,4,-4,2.2,110000,G,.06,avoid=lambda x,z:np.abs(x-.05-.10*np.sin(z))<.55);h=grown(s,'kai').stand((.05,0,-.15),182,lean=5,step=.75);h.dress();s.area((-2,2.4,3),(0,1,0),45,2.2,(.85,.92,1));L.arrow((132,52),(132,24));L.tag((150,18),'Church',11)
@pic('rail@sk-map')
def _(s,L):
    s.cam((.55,1.30,2.75),(.0,.88,-1.0),38);s.sky('greenwich_park_02',.75,rot=60,res='2k');s.sun((-1.8,1.7,1.4),6,(1,.82,.60),.8);s.floor(scanned('grass_path_2',2.6),size=4.2);turf(s,-4,4,-4,2.2,110000,G,.06,avoid=lambda x,z:np.abs(x-.35)<.55);w=scanned('WoodFloor034',.6);[s.box((-.52,.55,z),(.10,1.12,.10),w) for z in np.arange(-3.6,1.9,1.35)];[s.box((-.52,y,-1.0),(.04,.10,6.2),w) for y in(.42,.72,1.0)];h=grown(s,'mei').stand((.12,0,-.25),182,lean=4,step=.7);h.hand('L',A([-.50,1.075,-.55]),A([0,0,-1]),-UPV,None,'relax');h.go();h.dress();s.area((2,2.4,3),(0,1,0),45,2.2,(.85,.92,1));L.tag((150,20),'Follow the fence',11)
@pic('grave@lg-loss')
def _(s,L):
    s.cam((.35,.95,2.05),(.0,.24,-.35),40);s.sky('evening_meadow',.55,rot=140,res='2k');s.sun((-1.8,.9,-1.1),4.5,(1,.70,.42),1.);s.area((-1.8,2.2,2.6),(0,.3,0),34,2.2,(.80,.88,1));s.floor(scanned('forrest_ground_01',2.2),size=3.4);turf(s,-3.4,3.4,-3.4,1.4,110000,'#56702f',.055,avoid=lambda x,z:(np.abs(x)<.36)&(np.abs(z+.30)<.72));n=60;u=np.linspace(-1,1,n);X,Z=np.meshgrid(u,u);rs=np.random.RandomState(2);Y=.15*(1-np.abs(X)**2.6)*(1-np.abs(Z)**6)+ndi.gaussian_filter(rs.normal(size=X.shape),1.4)*.05;V=np.stack([X*.40,Y,-.30+Z*.76],-1).reshape(-1,3);i=np.arange(n*n).reshape(n,n);F=np.stack([i[1:,:-1].ravel(),i[1:,1:].ravel(),i[:-1,1:].ravel(),i[:-1,:-1].ravel()],1);s.mesh(V,F,soilm(),np.stack([X.ravel()*.4,Z.ravel()*.76],1),F,sub=1);w=scanned('WoodFloor034',.5);s.box((0,.30,-1.12),(.07,.62,.05),w);s.box((0,.44,-1.10),(.38,.07,.04),w)
    for j in range(9): b=A([.02+rs.normal()*.03,.155,-.30+rs.normal()*.03]);d=nrm(A([rs.normal()*.3-.4,.18,1.+rs.normal()*.3]));tube(s,[b,b+d*.24],.0022,flat('#6f8f4a',.6),8);q=b+d*.25;pm=flat(('#f3f1ea','#e9c94a','#c98ab0')[j%3],.6,sss=.3);[ball(s,q+A([math.cos(t)*.020,.004,math.sin(t)*.020]),.013,pm,(1.1,.35,.7),10) for t in np.arange(7)*.9];ball(s,q+A([0,.006,0]),.009,flat('#c98a2a',.7),(1,.6,1),10)
@pic('well@lg-water')
def _(s,L):
    garden(s,(.75,1.35,2.35),(.0,.62,-.45),40);turf(s,-3.4,3.4,-3.6,1.6,110000,G,.055,avoid=lambda x,z:(x*x+(z+.5)**2<.42));st=scanned('stone_brick_wall_001' if 'stone_brick_wall_001' in IDX else 'brick_wall_001',1.0);R=.55;a=np.linspace(0,2*np.pi,97);V=[];U=[];pr=((R,0),(R,.70),(R-.16,.70),(R-.16,.10))
    l=0
    for k,(r,y) in enumerate(pr): l+=0 if k==0 else math.hypot(r-pr[k-1][0],y-pr[k-1][1]);V+=[A([math.cos(t)*r,y,-.5+math.sin(t)*r]) for t in a];U+=[(t*R,l) for t in a]
    i=np.arange(96);F=np.concatenate([np.stack([k*97+i,(k+1)*97+i,(k+1)*97+i+1,k*97+i+1],1) for k in range(3)]);s.mesh(V,F,st,U,F);lathe(s,[(0,.16),(R-.165,.16)],(0,0,-.5),flat('#0f2028',.04,coat=1.));w=scanned('WoodFloor034',.6);[s.box((x,1.0,-.5),(.09,1.75,.09),w) for x in(-.60,.60)];tube(s,[(-.72,1.45,-.5),(.72,1.45,-.5)],.045,w,20);tube(s,[(-.12+.24*t+0*t,1.45+.052*math.cos(t*60),-.5+.052*math.sin(t*60)) for t in np.linspace(0,1,260)],.010,flat('#c9b07a',.8),8);tube(s,[(.12,1.42,-.452),(.12,.98,-.45)],.010,flat('#c9b07a',.8),8);s.model('wooden_bucket_01',(.12,.70,-.45),20,size=.34)
