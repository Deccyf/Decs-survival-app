# the rest of first aid: people
from acts import *
from core1 import lay
from core2 import fore,bench,blanket,tuck,inbed,lathe_to,tapscene,handunder,CLEAN,press_
from core4 import biro,steam,bottle,desk
def swaddle(s,b,c,floor):
    """a blanket wrapped snugly round a newborn: a smooth bundle, wide at the shoulders, narrow at the feet, with the edge folded across"""
    h=b.h;X=nrm((b.X if hasattr(b,'X') else A([1.,0,0]))*[1,0,1]);Z=np.cross(X,UPV);n0=b.at('neck01');L=h*.66;n=72;M=60;t=np.linspace(0,1,M);prof=np.interp(t,[0,.03,.09,.20,.38,.60,.80,.92,.975,1.],[.098,.116,.140,.156,.153,.137,.112,.088,.060,.004])*h;prof=ndi.gaussian_filter1d(prof,1.2);prof[-1]=.002*h;hk=np.interp(t,[0,.2,.6,1],[.80,.76,.78,.80]);c0=n0*[1,0,1]+X*h*.015;cy=np.interp(t,[0,.12,.35,1.],[n0[1],floor+prof[8]*hk[8]+.004*h,0,0]);V=[];a=np.linspace(0,2*np.pi,n,endpoint=False);rs=np.random.RandomState(4)
    for i,x in enumerate(t):
        r=prof[i];ry=r*hk[i];w=np.clip((x-.05)/.12,0,1);w=w*w*(3-2*w);y=(floor+ry)*w+(n0[1])*(1-w)
        for q in a:
            fold=(q-(2.35-2.0*x))%(2*np.pi);e=.0125*h*(1/(1+np.exp(-(fold-.05)*26)))*np.exp(-fold*.55)*np.clip((1-x)*8,0,1);wr=.0045*h*(np.sin(q*2+x*21)+.7*np.sin(q*3-x*33+1.))*np.clip(np.sin(q),0,1)**.5+.0035*h*np.sin(x*46+1.7*np.sin(q*2))*np.clip(1-abs(x-.16)*7,0,1);R=1+(e+wr)/max(r,1e-4)*(r>.03*h);sy=np.sin(q);V.append(c0+X*(x*L)+Z*(math.cos(q)*r*R)+UPV*(y+ (sy if sy>0 else sy*.96)*ry*R))
    i=np.arange(n);F=np.concatenate([np.stack([k*n+(i+1)%n,k*n+i,(k+1)*n+i,(k+1)*n+(i+1)%n],1) for k in range(M-1)]);uv=np.stack([np.tile(a/(2*np.pi)*.5,M),np.repeat(t*L,n)],1);s.mesh(V,F,scanned('waffle_pique_cotton',.16,tint=c,vec='Object') if 0 else blankmat(c,.25),uv,F,sub=1)
    P=[c0+X*(.012*h+.010*h*math.sin(q*2))+Z*(math.cos(q)*prof[1]*.98)+UPV*(n0[1]+math.sin(q)*prof[1]*hk[0]*.98) for q in a];tube(s,P+[P[0]],np.array([h*(.017+.004*math.sin(3*q)) for q in a]+[h*.017]),blankmat(c,.25),14)
def swaddled(s,at,yaw=0,c='#e9dcc0',hat='#8fb0c4',skin='#e9b594',tilt=0,face='closed',look=0):
    """a newborn wrapped up, lying on its back with the head to the left"""
    b=baby(s,skin=skin,face=face,h=.54);babysup(b,(at[0],0,at[2]),yaw,at[1],tilt);tuckin(b);swaddle(s,b,c,at[1]);f=~(WG[:NB,[BI[q] for q in ('head','neck03','neck02','jaw')]].sum(1)>.5);b.look={**b.look,'top':None,'tr':None};b.dress(shoes=False,sim=False,hide=f&(V0[:NB,1]<6.4));hat and beanie(s,b,hat);return b
def water_edge(s): pass
@pic('buoy@drown')
def _(s,L):
    s.cam((1.15,1.25,2.6),(.05,.80,-.6),36);s.sky('lakeside_sunrise' if 0 else 'river_walk_1',1.,rot=100,res='2k');s.sun((-2,3,2),2.2);g=scanned('brown_mud_leaves_01' if 'brown_mud_leaves_01' in IDX else 'forrest_ground_01',2.);s.mesh([[-6,0,-.30],[6,0,-.30],[6,0,6],[-6,0,6]],[[3,2,1,0]],g,smooth=False);s.mesh([[-6,0,-.30],[6,0,-.30],[6,-.5,-.9],[-6,-.5,-.9]],[[0,1,2,3]],g,smooth=False)
    w=Mat('w');nz=w.noise(5,4);b=w.bump(nz,.5,.02);w.I['Base Color'].default_value=(.02,.045,.04,1);w.I['Roughness'].default_value=.06;w.L(b,w.I['Normal']);s.mesh([[-30,-.16,-40],[30,-.16,-40],[30,-.16,-.2],[-30,-.16,-.2]],[[3,2,1,0]],w.m,smooth=False)
    h=grown(s,'dee',face=('worry','talk')).stand((-.35,0,.15),150,lean=8,step=.6);h.hand('R',h.lm('shR')+A(mv('hr',[.40,.18,-.52])),A(mv('hd',[.5,.3,-.8])),A([0,-1,0]),None,mv('hk','open'));h.hand('L',h.lm('chest')+A([.15,-.15,-.42]),None,None,None,'grip');h.go();q=h.lm('shR')+A(mv('ring',[.78,.10,-1.10]));s.model('lifebuoy' if 'lifebuoy' in IDX else 'seadogs_lifebuoy',q,40,tilt=mv('rt',65),size=.72,origin='mid');m=h.at('finger3-1.L');tube(s,curve([q,q+A([-.15,-.25,.2])*mv('sl',1.),(q+m)/2+A([.1,-.42,.1])*mv('sl',1.),m+A([.1,-.12,-.05]),m],60),.006,flat('#e7dfc8',.8),10);h.dress()
@pic('out@gas','house@off-cold') if 0 else (lambda f:f)
def _(s,L): pass
def street(s,sky='residential_garden',rot=0,ground='grass_path_2',k=1.,sun=(-2,3,2),sc=2.):
    s.sky(sky,k,rot=rot,res='2k');s.floor(scanned(ground,sc));sun and s.sun(sun,2.4)
@pic('out@gas','go@gas','go@off-infect','upst@__')
def _(s,L):
    s.cam((.55,1.15,2.7),(.0,.72,-.1),36);living(s,1,back=-1.6,sofa=False,plant=False,pic=False,tab=False,win=None);z=-1.6;x=-.55;fr=flat('#f1efea',.35);outside(s,'greenwich_park_02',x,1.05,z+.012,.92,2.05,60,2.2);[s.box(c,q,fr) for c,q in(((x-.49,1.05,z+.03),(.07,2.14,.08)),((x+.49,1.05,z+.03),(.07,2.14,.08)),((x,2.11,z+.03),(1.05,.07,.08)))];R=RY(mv('door',-98));s.box(tuple(A([x+.49,1.03,z+.05])+R@A([.44,0,.0])),(.88,2.03,.045),flat('#39605a',.35,coat=.2),rot=mv('door',-98));s.area((x,1.6,z+.3),(x+.1,.6,z+2.2),60,.9,(.95,.98,1))
    go_=mv('go');h=grown(s,'dee',face=('worry','talk')).stand((-.12-.42*go_,0,-.45-.91*go_),205,lean=8,step=mv('sp',.55),head=(38,0,0));c=child(s,face=('worry',),skin='#c98d63',hc='#2b1c14',h=1.0,age=.08).stand((.36-.50*go_,0,-.20-.87*go_),215,lean=4,step=-mv('sp',-.55)*.8);t=h.lm('shL')*.5+c.lm('shR')*.5;m=(h.at('upperarm01.L')+c.at('upperarm01.R'))/2;m=A([m[0],.72,m[2]]);h.hand('L',m,A([.2,-.9,.2]),None,None,'hold');c.hand('R',m+A([.01,-.01,0]),A([-.2,.8,0]),None,None,'grip');h.hand('R',h.at('upperarm01.R')+A([-.20,.05,-.42]),A([-.2,.2,-1]),A([.6,-.3,0]),None,'open');h.go();c.go();h.dress();c.dress()
@pic('gasoff@gas',sub=2)
def _(s,L):
    s.cam((.16,.66,.56),(.0,.52,.0),48);s.sky('small_empty_room_1',.45,rot=90);s.wall(scanned('painted_plaster_wall' if 'painted_plaster_wall' in IDX else 'beige_wall_001',1.6,tint='#c9c3b6'),-3,3,-.09,2);s.floor(scanned('concrete_floor' if 'concrete_floor' in IDX else 'WoodFloor040',1.6));s.area((-.8,1.4,1.0),(0,.5,0),18,.6,(1,.95,.88));s.area((1.1,.9,.8),(0,.5,0),6,.5,(.86,.93,1));m=flat('#8a5a3a',.32,metal=1);br=flat('#c9a24a',.25,metal=1);tube(s,curve([(.0,-.1,.0),(.0,.50,0),(.0,.60,0),(.0,1.4,0)],50),.014,m,24);lathe(s,[(0,0),(.021,0),(.021,.018),(.027,.020),(.027,.062),(.021,.064),(.021,.082),(0,.082)],(0,.479,0),br,6*8);lathe_to(s,[(0,0),(.013,0),(.013,.034),(0,.034)],A([0,.52,.018]),A([0,0,1.]),br);s.box((.052,.52,.050),(.120,.020,.007),flat('#d9a21e',.35,coat=.3),bevel=.003);lathe_to(s,[(0,0),(.0065,0),(.0065,.006),(0,.006)],A([0,.52,.052]),A([0,0,1.]),flat('#8f9599',.3,metal=1))
    h=grown(s,'dee').stand((.72,0,.10),262,lean=20);h.root=h.root-A([0,.42,0]);h.go();touch(h,'R',A([.100,.525,.056]),nrm(A([-.95,.10,-.10])),nrm(A([-.1,.1,-1])),'pinch',maxmove=.6);h.dress(headless=True);L.tag((52,24),'Off',14);L.arrow(A([.16,.60,.06]),A([.10,.545,.06]))
@pic('nocloth@heat')
def _(s,L):
    s.cam((.42,.62,.80),(-.02,.24,-.36),42);living(s,1,win=None,sofa=False,tab=False,plant=False,pic=False);s.model('Sofa_01',(-.05,0,-.80),0);c=child(s,face=('worry',),h=1.0,age=.08).sit((-.05,.44,-.53),8,lean=-8);c.dress(floor=None,shoes=False);shoes_(s,(.17,0,-.12),-28);folded(s,(-.30,0,-.10),16,.24,.18,.045,'#a8583f',2);[roll(s,(-.30+x,.062,-.13+z),(-.22+x,.062,-.09+z),.020,blankmat('#e9e4d8',.1)) for x,z in((0,0),(-.01,.05))]
def shoes_(s,at,yaw,who=None):
    """an empty pair of trainers on the floor"""
    p=child(s,h=1.0,age=.08).stand(at,yaw,spread=.045);pr=proxy('clothes','shoes02');V=posed(pr,p,p.unit)
    for c,f in pieces('shoes02'):
        if c>300: s.mesh(V,pr.F[f],shoemat('#8a8f96'),pr.uv,pr.T[f],sub=1)
@pic('fan@heat','fan@__',sub=2)
def _(s,L):
    s.cam((.05,.95,1.10),(-.34,.36,-.05),42);living(s,4,sofax=-1.6,win=1.2);v=grown(s,'eve',face=('worry',('down',.6)),flush=.9).lie((-.95,0,.08),0,-6,hd=.075);pillow(s,(-.88,-.02,.08),(.40,.50),.11,'#c9b48a');q=v.head_at(A([0,8.15,1.15]));sp=q+A([0,.024,0]);ball(s,sp,.040,scanned('terry_cloth',.12,tint='#7fa6bf',vec='Object'),(1.15,.62,.85),20);h=grown(s,'joy',face=('down','worry'));kneelto(h,(-.46,0,-.48),-10,{'R':sp+A([0,.04,0]),'L':v.lm('chest')+A([.05,.36,-.05])},(-6,-16,0));h.hand('R',sp+A([.004,.026,-.004]),A([-.5,-.2,.8]),-UPV,None,'hold',palmk=.8);t=v.lm('chest')+A([.33,.19+mv('fan'),.06+mv('fan')*.6]);h.hand('L',t,A([-.35,.5,.75]),A([-.9,-.1,-.2]),None,'grip');h.go();g=h.at('finger3-1.L')
    d=nrm(A([-.10,.93,.25]));n_=nrm(A([-.30,-mv('fan')*4,.95]));n_=nrm(n_-d*(n_@d));tube(s,[g-d*.03,g+d*.05],.007,flat('#a9835a',.6));slab(s,g+d*.13,n_,d,.22,.17,.003,flat('#c9702f',.6),r=.05);v.dress();h.dress();bowl(s,(-.10,0,-.12) if 0 else (-1.18,0,-.32),.12,.075,'#e7e2d6','#9fc3cc')
@pic('lookE@shock')
def _(s,L):
    s.cam((.35,1.32,3.05),(-.05,.72,-.2),36);living(s,1,sofa=False,win=-1.5,tab=False,pic=False,plant=False);s.model('vintage_electric_kettle',(.30,0,.30),30,size=.24);tube(s,curve([(.40,.03,.28),(.62,.006,.45),(.95,.006,.20),(1.15,.006,-.6),(1.22,.25,-1.95)],70),.0042,flat('#23282c',.5),10);slab(s,(1.22,.30,-1.985),(0,0,1),(0,1,0),.146,.086,.012,flat('#f2f1ec',.3),r=.006);v=grown(s,'max',face='closed').lie((-.62,0,-.10),12,0);v.hand('L' if v.lm('shL')[2]>v.lm('shR')[2] else 'R',A([.20,.05,.27]),A([1,0,.05]),-UPV,None,'relax');v.go();h=grown(s,'mei',face=('worry','talk')).stand((-1.18,0,.30),75,lean=-2,head=(0,12,0));h.hand('R',h.lm('chest')+A([.34,.02,.14]),A([.1,1,.1]),A([1,.1,0]),None,'open');h.hand('L',h.lm('chest')+A([.34,.02,-.14]),A([.1,1,-.1]),A([1,.1,0]),None,'open');h.go();v.dress();h.dress();L.say((52,20),'Don’t touch!',h.lm('mouth')+A([.05,0,0]),12)
@pic('broom@shock')
def _(s,L):
    s.cam((.30,1.42,3.45),(-.02,.92,-.1),36);living(s,1,sofa=False,win=-1.5,tab=False,pic=False,plant=False);s.model('vintage_electric_kettle',(.52+mv('push'),0,.32),30,size=.24);tube(s,curve([(.62+mv('push'),.03,.30),(.80+mv('push')*.5,.006,.45),(1.05,.006,.20),(1.2,.006,-.6),(1.22,.25,-1.95)],70),.0042,flat('#23282c',.5),10);slab(s,(1.22,.30,-1.985),(0,0,1),(0,1,0),.146,.086,.012,flat('#f2f1ec',.3),r=.006);v=grown(s,'max',face='closed').lie((-.45,0,-.62),6,0);s.model('wooden_crate_01' if 'wooden_crate_01' in IDX else 'wooden_crate_02',(-.95,0,.35),12,size=.60);t=s.dims('wooden_crate_01' if 'wooden_crate_01' in IDX else 'wooden_crate_02');k=.60/max(t);y=t[2]*k
    a=A([.44+mv('push'),.10,.32]);b=A([-.92+mv('push')*.35,1.32-mv('push')*.2,.42]);d=nrm(a-b);tube(s,[b,a],.0125,scanned('WoodFloor040',.4),16);h=grown(s,'mei',face=('focus','down')).stand((-.95,y,.35),88,lean=10,head=(0,14,0));h.hand('R',b+d*.18,nrm(A([-.2,-.6,-.8])),nrm(A([.5,-.8,0])),None,'grip',palmk=.8);h.hand('L',b+d*.62,nrm(A([.1,-.4,.9])),nrm(A([.5,-.8,0])),None,'grip',palmk=.8);h.go();R=np.cross(d,A([0,0,1.]));s.box(tuple(a+d*.0),(.05,.05,.30),scanned('WoodFloor040',.4),rot=0);v.dress();h.dress(floor=y);L.tag((150,20),'Dry wood only',12)
# ---- wounds
def armtop(v,el,wr,o=.03): c=(el+wr)/2+A([o,0,0]);q=ray(v,c[0],c[2]);c[1]=q[1] if q is not None else v.top_at(c[0],c[2],.03);return c
@pic('tweez@off-wound',sub=2)
def _(s,L):
    s.cam((-.0,.30,.42),(-.12,.06,.0),50);bench(s);v,el,wr=fore(s,'tom',-.29,.045,palm=(0,-1,0));c=armtop(v,el,wr,.02);patch(s,v,c,.022,'#a8322a',strength=.75,seed=2);rs=np.random.RandomState(3);[ball(s,A([c[0]+x,v.top_at(c[0]+x,c[2]+z,.012)+.0004,c[2]+z]),r,flat('#4a3a2c',.8),(1,.7,1.2),7) for x,z,r in zip(rs.normal(size=9)*.009,rs.normal(size=9)*.008,rs.uniform(.0007,.0016,9))];d=nrm(A([-.55,-.72,-.02]));tp=c+A([.002,.002+mv('off')*.5,.0])-d*mv('off');tweezers(s,tp,d,(0,0,1),.125);a=across(s,'mei',.22,-.42,.40,18);touch(a,'R',tp-d*.088,nrm(A([-.70,-.50,.45])),nrm(A([-.4,-.75,-.4])));a.go();v.dress(floor=None);a.dress(floor=None);L.tag((146,122),'Boil them first',11.5)
@pic('dress@off-wound','dress@off-infect',sub=2)
def _(s,L):
    s.cam((-.02,.38,.56),(-.13,.07,.0),46);bench(s);v,el,wr=fore(s,'tom',-.32,.055,palm=(0,-1,0));c=armtop(v,el,wr,.0);wrapband(s,v,c+A([-.055,-.04,0]),c+A([.055,-.04,0]));a=across(s,'dee',.05,-.44,.42,20);touch(a,'R',c+A([-.045,.006,-.012]),nrm(A([.35,-.45,.85])),nrm(A([.3,-1,0])),move=False);touch(a,'L',c+A([.050,.006,-.006]),nrm(A([-.35,-.45,.85])),nrm(A([-.3,-1,0])),move=True);lathe(s,[(.012,0),(.034,0),(.034,.05),(.012,.05)],(.24,0,-.14),scanned('waffle_pique_cotton',.05,tint='#f3efe4',box=True));s.model('medical_tape',(.30,0,-.05),20,size=.07) if 'medical_tape' in IDX else None;v.dress(floor=None);a.dress(floor=None)
@pic('peekw@off-wound',sub=2)
def _(s,L):
    s.cam((-.02,.34,.48),(-.13,.07,.0),48);bench(s);v,el,wr=fore(s,'tom',-.29,.045,palm=(0,-1,0));c=armtop(v,el,wr,.0);patch(s,v,c,.017,'#c26a58',strength=.45,rough=.6,coat=0);patch(s,v,c,.006,'#5a1f18',strength=.9,rough=.7,coat=0,out=.0011)
    n=nrm(A([-.30,.72,-.20]));t=c+A([-.052,.034,.0]);R,U,N=frame(n,(1,0,0));V=[];
    for i in range(14):
        q=i/13;ang=q*1.35;p0=c+A([-.040,.004,0])+A([.0,0,0]);V+=[p0+A([math.sin(ang)*.0-.075*q*math.cos(1.05*q)*.55+.0,.075*q*math.sin(.55+1.05*q)*.95,z])+A([.036*(1-q)*0,0,0]) for z in np.linspace(-.036,.036,10)]
    i=np.arange(130).reshape(13,10)
    F=[[int(a*10+b),int(a*10+b+1),int((a+1)*10+b+1),int((a+1)*10+b)] for a in range(13) for b in range(9)];s.mesh(V,F,scanned('waffle_pique_cotton',.08,tint='#f4f2ec',box=True),sub=1,solid=.004);top=np.mean(V[-10:],0);a=across(s,'dee',-.05,-.40,.42,20);touch(a,'R',top+A([.0,.0,-.012]),nrm(A([.25,-.55,.75])),nrm(A([.85,-.1,-.3])));v.dress(floor=None);a.dress(floor=None);L.tag((148,122),'Once a day',12)
@pic('sore@off-infect',sub=2)
def _(s,L): s.cam((-.02,.36,.44),(-.12,.055,.0),50);bench(s);v,el,wr=fore(s,'ann',-.29,.045,palm=(0,-1,0),gm='tee');c=armtop(v,el,wr,.0);patch(s,v,c,.040,'#c2453c',strength=.75,rough=.45,coat=.25,soft=.4);patch(s,v,c,.008,'#e0b56a',strength=.8,rough=.3,coat=.6,out=.0012);v.dress(floor=None);[L.arrow(c+A([x*.028,.004,z*.02]),c+A([x*.062,.004,z*.04]),3.6) for x,z in((-1,.5),(1,.6))];L.tag((150,122),'Spreading?',12)
@pic('edge@off-infect',sub=2)
def _(s,L):
    s.cam((-.02,.36,.44),(-.12,.055,.0),50);bench(s);v,el,wr=fore(s,'ann',-.29,.045,palm=(0,-1,0),gm='tee');c=armtop(v,el,wr,.0);patch(s,v,c,.032,'#c2453c',strength=.7,rough=.45,coat=.25,soft=.45);T=cKDTree(v.P[:NB]);N=vn(v.P[:NB],GR['body'][0]);Q=[]
    for t in np.linspace(-.75,2*np.pi-1.0,90): r=.041*(1+.06*math.sin(3*t+1)+.04*math.sin(5*t));x,z=c[0]+math.cos(t)*r*1.12,c[2]+math.sin(t)*r*.72;Q.append(ray(v,x,z))
    Q=[q for q in Q if q is not None];tube(s,[q+A([0,.0004,0]) for q in Q],.0009,flat('#1d3f8f',.6),6);d=nrm(A([-.50,-.80,.42]));biro(s,Q[0]+A([0,.001,0]),d);a=across(s,'mei',.25,-.42,.40,18);touch(a,'R',Q[0]-d*.045,nrm(A([-.62,-.45,.62])),nrm(A([-.6,-.7,-.2])),'pinch');v.dress(floor=None);a.dress(floor=None);L.tag((150,122),'6 pm',13)
@pic('raise@off-infect','raise@off-bone')
def _(s,L):
    s.cam((.42,1.08,1.25),(.10,.84,-.45),42);living(s,2,win=1.5,sofa=False,tab=False,plant=False,pic=False);s.model('sofa_02',(0,0,-.85),0);v=grown(s,'ann',face=('down',)).sit((-.12,.42,-.62),12,lean=-6,head=(-14,10,0));pillow(s,(.24,.42,-.52),(.46,.40),.20,'#c9b48a',10);pillow(s,(.25,.60,-.50),(.42,.36),.14,'#546b78',4);t=A([.30,.765,-.40]);v.hand('L',t,A([.55,.02,.8]),A([0,-1,0]),A([.8,-.5,-.2]),'relax');v.go();w=v.at('wrist.L');wrapband(s,v,v.at('lowerarm01.L')*.45+w*.55,w*1.0,part='.L') if 0 else None;v.dress(floor=None);ball(s,v.at('wrist.L')*.55+v.at('lowerarm01.L')*.45+A([0,.040,0]),.062,scanned('terry_cloth',.12,tint='#7fa6bf',vec='Object'),(1.05,.45,1.25),20);L.tag((56,20),'Up to 20 minutes',10.5)
@pic('still@off-bone')
def _(s,L):
    s.cam((.30,.85,1.35),(-.52,.22,-.02),40);living(s,3,sofax=-1.7,win=1.0);v=lay(s,'tom',tilt=0,face=('worry',));h=grown(s,'joy',face=('down','talk'));e1,e2=v.lm('earR'),v.lm('earL');m=(e1+e2)/2;kneelto(h,(m[0]-.34,0,m[2]),90,{'L':e2,'R':e1},(0,20,0),50)
    for sd,e in(('L',e2 if e2[2]<m[2] else e1),('R',e1 if e1[2]>m[2] else e2)): o=nrm(A([0,0,e[2]-m[2]]));h.hand(sd,e+o*.014,A([1,-.05,0]),-o,None,'flat')
    h.go();v.dress();h.dress();L.tag((150,20),'Keep still',12)
@pic('splint@off-bone',sub=2)
def _(s,L):
    s.cam((.0,.42,.60),(-.07,.06,.0),46);bench(s);v,el,wr=fore(s,'tom',-.33,.075,palm=(0,-1,0));m=scanned('WoodFloor040',.35);c=armtop(v,el,wr,0);d_=nrm((v.at('wrist.R')-v.at('lowerarm01.R'))*[1,1,0]);n_=nrm(A([-d_[1],d_[0],0]));o_=(v.at('wrist.R')+v.at('lowerarm01.R'))/2*[1,1,0]+d_*.035-n_*.040;roll(s,o_-d_*.17,o_+d_*.17,.020,scanned('terry_cloth',.15,tint='#d9c39a',box=True));slab(s,o_-n_*.024,n_,A([0,0,1.]),.44,.080,.011,m,r=.006)
    for x in(-.030,.105): p=A([c[0]+x,.045,.0]);wrapsling(s,v,p,.016,'#7f97ab')
    a=across(s,'dee',.06,-.42,.42,20);touch(a,'R',A([c[0]-.030,c[1]+.030,-.01]),nrm(A([.3,-.45,.85])),nrm(A([.3,-1,0])),move=False);touch(a,'L',A([c[0]+.115,c[1]+.016,-.012]),nrm(A([-.3,-.45,.85])),nrm(A([-.3,-1,0])));v.dress(floor=None);a.dress(floor=None);L.tag((150,124),'Tie each side',12)
def wrapsling(s,v,p,w,c):
    """a cloth tie round arm and board, with a knot on top"""
    m=scanned('terry_cloth',.10,tint=c,box=True);P=v.P[:NB];q=P[np.abs(P[:,0]-p[0])<w];q=q[(np.abs(q[:,2]-p[2])<.09)&(q[:,1]<.25)];zmax=max(.040,q[:,2].max());zmin=min(-.040,q[:,2].min());y1=q[:,1].max();t=np.linspace(0,2*np.pi,64,endpoint=False);cy=(y1+.006)/2;cz=(zmax+zmin)/2;n=2.6
    V=[];
    for x in np.linspace(-w,w,7):
        k=.0035+.0016*math.cos(x/w*1.5)
        V+=[A([p[0]+x+.002*math.sin(3*a),cy+math.copysign(abs(math.sin(a))**(2/n),math.sin(a))*(cy-.002+k),cz+math.copysign(abs(math.cos(a))**(2/n),math.cos(a))*((zmax-zmin)/2+k)]) for a in t]
    i=np.arange(64);s.mesh(V,np.concatenate([np.stack([a*64+i,(a+1)*64+i,(a+1)*64+(i+1)%64,a*64+(i+1)%64],1) for a in range(6)]),m,solid=.0025);k=A([p[0],y1+.012,cz]);ball(s,k,.011,m,(1.1,.8,1),14);[tube(s,curve([k,k+A([q*.018,.010,.010]),k+A([q*.040,.002,.022])],16),np.linspace(.0055,.0075,16),m,12) for q in(-1,1)]
@pic('fingers@off-bone',sub=2)
def _(s,L):
    s.cam((.10,.28,.42),(-.01,.04,.0),50);bench(s);v,el,wr=fore(s,'tom',-.30,.045,palm=(0,-1,0));f=v.at('finger3-3.R',True);wrapband(s,v,wr+A([-.16,0,0]),wr+A([-.045,0,0]));a=across(s,'dee',.24,-.42,.40,18);touch(a,'R',f+A([-.008,.004,-.002]),nrm(A([-.86,-.30,.35])),nrm(A([-.1,-.55,-.85])));v.dress(floor=None);a.dress(floor=None);L.tag((62,122),'Warm, and can feel?',11)
# ---- too little water, too cold
def sofa1(s,c,v=2,x=0,**k): living(s,v,win=1.5,sofa=False,tab=False,plant=False,pic=False,**k);s.model('sofa_02' if v%2==0 else 'Sofa_01',(x,0,-.85),0)
@pic('sip@off-dehyd',sub=2)
def _(s,L):
    s.cam((-.10,.96,.30),(.045,.86,-.42),46);sofa1(s,None);c=child(s,face=(('open',.55),),h=.92,age=.06).sit((-.02,.44,-.58),22,lean=-4,head=(0,2,0));m=c.lm('mouth');d=nrm(A([.93,.06,.16]));sp=m+d*(.012+mv('off'))+A([0,-.002+mv('off')*-.25,0]);spoonat(s,sp,d);h=grown(s,'amir').kneel((.55,0,-.02),-66,up=.72);touch(h,'R',sp+d*.115+A([0,.004,0]),nrm(A([-.93,.10,-.10])),nrm(A([.0,-.75,-.6])));c.dress(floor=None);h.dress(headless=True);L.tag((150,122),'1 teaspoon',12.5)
def spoonat(s,p,d,L=.135,up=(0,1,0)):
    d=nrm(d);u=nrm(A(up)-d*(A(up)@d));z=np.cross(d,u);m=flat('#c9cdd0',.18,metal=1);T=lambda x,y,q:A(p)+d*x+u*y+z*q;w=np.linspace(0,2*np.pi,32,endpoint=False);V=[]
    for q in np.linspace(0,1,7): V+=[T(.018*q*math.cos(a)+.006,.006*q*q-.006,.0125*q*math.sin(a)) for a in w]
    i=np.arange(32);s.mesh(V,np.concatenate([np.stack([a*32+i,a*32+(i+1)%32,(a+1)*32+(i+1)%32,(a+1)*32+i],1) for a in range(6)]),m,solid=.0011);tube(s,[T(x,.0+.012*math.sin(max(0,x/L-.2)*1.6),0) for x in np.linspace(.022,L,20)],np.linspace(.0022,.0036,20),m,10);s.mesh([T(.006,-.0012,0)]+[T(.0145*math.cos(a)+.006,-.0012,.0098*math.sin(a)) for a in w],np.stack([0*i,1+i,1+(i+1)%32,1+(i+1)%32],1),flat('#e6f2f5',.03,trans=.9))
@pic('warmc@off-cold','blanket@__')
def _(s,L):
    s.cam((.10,1.08,1.35),(.02,.82,-.50),42);sofa1(s,None,1);v=grown(s,'eve',face=('worry',),blue=.15).sit((.0,.42,-.62),6,lean=2,head=(0,6,0));v.hand('L',v.lm('chest')+A([-.03,-.06,.07]),A([-1,.2,0]),A([0,0,-1]),None,'grip');v.hand('R',v.lm('chest')+A([.03,-.08,.06]),A([1,.2,0]),A([0,0,-1]),None,'grip');v.go();beanie(s,v,'#a8583f');v.dress(floor=None);wrapped(s,v,'#7f97ab',(1.30,1.30),slit=False,neck=1.12,stiff=1.1,frames=46)
@pic('skin@off-cold','roost@__',sub=1)
def _(s,L):
    s.cam((.20,1.32,1.0),(.0,.90,-.48),42);sofa1(s,None,1);v=grown(s,'eve',face=('down','smile')).sit((.0,.42,-.58),6,lean=-18,head=(4,26,0));newborn_on(s,v,'#f0c5a0','#7f97ab','#c98f63');return
    b=baby(s,face='closed',h=.56);c=v.lm('chest');ax=nrm(A([.08,.86,-.42]));hd=ax;dn=nrm(A([0,-.35,-.92])-hd*(A([0,-.35,-.92])@hd));GP=np.stack([np.cross(hd,dn),hd,dn],1);b.G={};b.root=A([0,0,0.]);b.spine(b.G,GP,GP,GP@RY(70));b.go();b.root=c+A([.01,-.035,.075])-b.lm('chest');b.go();v.hand('L',b.lm('back')+A([.02,-.09,.015]),A([-.9,.3,-.1]),A([0,0,-1]),None,'flat');v.hand('R',b.lm('back')+A([-.02,-.01,.02]),A([.9,.35,-.1]),A([0,0,-1]),None,'flat');v.go();b.look={**b.look,'top':'#e6dcc6'};dressbaby(b,floor=None);beanie(s,b,'#c98f63');v.dress(floor=None);blanket(s,[puffed(v,.03),puffed(b,.03)],(.0,1.0,-.18),(1.15,.95),'#7f97ab',2,floor=None)

# ---- signs in the face and the body
def bust(s,v,who,face,cam=(.10,1.32,.95),to=(0,1.22,-.35),lens=46,yaw=0,at=(0,0,-.40),head=(0,0,0),sit=False,lean=0,**k):
    s.cam(cam,to,lens);living(s,v,win=1.05,sofa=False,tab=False,plant=False,pic=True,sofax=-.9);return grown(s,who,face=face,**k).stand(at,yaw,lean=lean,head=head)
@pic('hypoA@hypo',sub=2)
def _(s,L):
    p=bust(s,2,'eve',('worry',('down',.6)),(-.12,1.42,.85),(.03,1.28,-.35),46,12,blue=.12,wet=1,head=(6,10,-8),lean=6);p.hand('R',p.head_at(A([-.55,7.95,1.05]))+A([-.01,.0,.02]),A([.55,.6,-.2]),A([.1,-.2,-1]),A([-.6,-.8,.1]),'relax',palmk=.9);p.go();p.dress();L.tag((54,122),'Shaky, sweaty',11.5)
@pic('chestp@heart',sub=1)
def _(s,L):
    p=bust(s,2,'pat',('pain',),(-.10,1.42,1.25),(.02,1.32,-.35),42,10,lean=10,head=(0,10,0));c=p.lm('chest');p.hand('R',c+A([.02,.02,.035]),A([.85,.35,.1]),A([-.1,-.1,-1]),None,'hold');p.hand('L',c+A([.10,-.02,.06]),A([-.8,.4,.1]),A([-.1,.0,-1]),None,'flat');p.go();p.dress()
@pic('sitk@heart')
def _(s,L):
    s.cam((.50,.95,.75),(.10,.52,-1.40),40);living(s,5,sofa=False,win=1.35,tab=False,plant=False,pic=False);v=grown(s,'pat',face=('worry',('down',.6))).sit((-.10,.02,-1.60),14,lean=-12,head=(0,10,0),legs='knees');[v.hand(sd,v.lm('belly')+A([q*.05,.0,.10]),A([-q*.8,-.1,.4]),A([0,-.2,-1]),None,'relax') for sd,q in(('L',1),('R',-1))];v.go();pillow(s,(-.13,.30,-1.86),(.46,.42),.16,'#546b78',0,80);h=grown(s,'joy',face=('worry','talk')).kneel((.62,0,-1.20),-72,lean=10,head=(0,12,0),up=.75);bring(h,{'R':v.lm('outL')},.95);h.hand('R',v.lm('outL')+A([.04,.02,.03]),None,A([-1,-.1,-.3]),None,'flat');h.go();v.dress();h.dress();L.tag((56,18),'Knees bent, back supported',9)
def droop(s,who,yaw=0,**k):
    """one side of the face lifts in a smile, the other side hangs"""
    a=grown(s,who,face=(('smile',.05+1.2*mv('smile',1.)),),**k);b=grown(s,who,face=(('worry',.35),('down',.35)),**k);x=a.V[:,0]/a.unit;w=np.clip(x/.35*.5+.5,0,1)[:,None];d=b.V*(w)+a.V*(1-w);f=np.linalg.norm(a.V/a.unit-A([0,6.9,1.2]),axis=1)<1.3;z=(f&(a.V[:,1]/a.unit<7.35))[:,None]*w*np.exp(-((np.abs(x)-.35)/.32)**2)[:,None]*np.exp(-((a.V[:,1]/a.unit-6.85)/.32)**2)[:,None];d[:,1:2]-=z*.17*a.unit;a.V=d;a.plain=True;b.G=None;PEOPLE and PEOPLE.remove(b) if b in PEOPLE else None;return a
@pic('smile@stroke',sub=1)
def _(s,L):
    s.cam((.02,1.64,.50),(.01,1.605,-.35),64);living(s,0,win=.95,sofa=False,tab=False,plant=False,pic=False);p=droop(s,'pat').stand((0,0,-.40),0);p.dress();m=p.lm('mouth');L.arrow(m+A([.105,.04,0]),m+A([.045,-.012,0]));L.say((42,24),'Smile',(4,60),13)
@pic('arms@stroke')
def _(s,L):
    p=bust(s,0,'pat',('worry',),(.0,1.45,1.80),(.02,1.28,-.35),42,0);a=p.at('upperarm01.R');b=p.at('upperarm01.L');p.hand('R',a+A([-.03,.04,.52]),A([0,.05,1]),A([0,1,0]),None,'open');p.hand('L',b+A([.10,.04-.31*mv('drop',1.),.50-.08*mv('drop',1.)]),A([.1,.05-.45*mv('drop',1.),1]),A([-.2,1,0]),None,'relax');p.go();p.dress();q=p.at('finger3-1.L');L.arrow(q+A([.09,.20,0]),q+A([.09,.03,0]))
@pic('slur@stroke',sub=1)
def _(s,L):
    s.cam((.62,1.60,.85),(.05,1.50,-.32),44);living(s,0,win=.95,sofa=False,tab=False,plant=False,pic=False);p=droop(s,'pat').stand((-.18,0,-.40),50);h=grown(s,'dee',face=('worry','talk')).stand((.42,-.05,-.55),-62,lean=4);p.dress();h.dress();L.say((52,20),'Wha... shur...',p.lm('mouth')+A([.05,0,0]),12)
@pic('upright@asthma')
def _(s,L):
    s.cam((.62,1.15,1.50),(.04,.85,-.30),40);living(s,4,win=1.3,sofa=False,tab=False,plant=True,pic=False);s.model('dining_chair_02',(-.12,0,-.42),35);p=grown(s,'nia',face=(('open',.5),'worry')).sit((-.10,.46,-.38),35,lean=10,head=(0,-4,0),apart=.12);h=grown(s,'mei',face=('worry','talk')).kneel((.60,0,-.10),-75,lean=6,head=(0,4,0),up=.72);bring(h,{'R':p.at('lowerleg01.L')},.95);h.hand('R',p.at('lowerleg01.L')+A([.02,.075,-.02]),None,-UPV,None,'flat');h.go();p.dress(floor=None);h.dress();L.tag((52,20),'Sit upright',12)
@pic('blue@asthma',sub=2)
def _(s,L):
    s.cam((.66,1.60,.32),(.17,1.50,-.34),48);living(s,4,win=-.8,sofa=False,tab=False,plant=False,pic=False);p=grown(s,'nia',face=(('open',.30),('down',.4))).stand((0,0,-.40),62,head=(0,0,0));m=p.lm('mouth');F=flatdir(62);d=F;b=m+d*.004-UPV*.002
    prof=[(.009,0),(.0095,.018),(.016,.026),(.0235,.036),(.0245,.050),(.0245,.140),(.022,.150),(.020,.152),(.020,.150),(.0225,.139),(.0225,.050),(.0215,.038),(.014,.027),(.0075,.017),(.0075,0)];lathe_to(s,prof,b,d,flat('#e8f1f4',.12,trans=.85));lathe_to(s,[(.0100,-.001),(.0125,.004),(.0125,.020),(.0100,.021)],b,d,flat('#2f77c9',.4));lathe_to(s,[(.0252,.138),(.0252,.154),(.012,.156)],b,d,flat('#2f77c9',.4))
    z=-d;R=np.stack([np.cross(UPV,z),UPV,z],1);e=b+d*.186-UPV*.012;T=inhaler(s,e,0,'#2f77c9',1.05,False,R=R);g=T((0,.045,-.012));p.hand('L',g+d*.02+A([0,.0,0]),nrm(-d*.35+UPV*.75+np.cross(UPV,d)*-.2),nrm(-d*.9),A([.4,-1,.2]),'grip',palmk=.85);p.hand('R',b+d*.095-UPV*.024,nrm(d*.55+UPV*.5),nrm(UPV*.8-d*.2),A([-.3,-1,0]),'hold',palmk=.9);p.go();p.dress();L.tag((60,20),'10 puffs at most',11);L.tag((146,124),'30 to 60 sec apart',10)
# ---- eyes
def sidehead(s,who='ann',yaw=0,at=(-.30,0,0),tilt=0,**k): return grown(s,who,**k)
def pour(s,t,d,r,e):
    """clear water running from the lowest point of a cup's rim down to the eye"""
    lip=A(t)+nrm(-UPV+d*(d@UPV))*r;o=nrm((A(e)-lip)*[1,0,1]);ph_=mv('ph')*6.283;P=curve([lip+d*.012,lip-d*.004,lip-d*.012-UPV*.008,(lip+e)/2+[0,.004,0]-o*.004,A(e)+[0,.016,0],A(e)+[0,.001,0]],40);k=np.linspace(0,1,40);tube(s,P,(.0060-.0028*k)*(1+.09*np.sin(k*24-ph_)),filmmat(.20),18);tube(s,P,(.0060-.0028*k)*.45,filmmat(.30),12)
@pic('eyew@eye','grit@eye',sub=2)
def _(s,L):
    s.cam((-.16,.60,.60),(-.40,.27,.0),44);living(s,1,sofax=-1.7,win=1.2);v=grown(s,'eve',face=(('worry',.6),)).lie((-.52,0,.05),0,-4,turn=0,hd=.07);pillow(s,(-.50,-.02,.05),(.46,.62),.10,'#8fb0c4',mat=blankmat('#8fb0c4'));v.root=v.root+A([0,.055,0]);v.go();e=max((eyeat(v,1),eyeat(v,-1)),key=lambda a:a[2]);t=e+A([.012,.115,-.02]);cupt(s,t,nrm(A([.70,.55,-.18])),.04,.095,flat('#dfe9ec',.15,trans=.7));pour(s,t,nrm(A([.70,.55,-.18])),.036,e);splash(s,e,R=.012,n=26)
    h=grown(s,'joy',face=('down','focus')).kneel((-.10,0,-.52),-22,lean=24,up=.72,head=(0,16,0));c=t+nrm(A([.70,.55,-.18]))*.05;touch(h,'L' if 0 else 'R',c+A([.0,.0,-.045]),nrm(A([-.45,-.1,.85])),nrm(A([-.75,-.3,-.3])),'grip');h.go();v.dress(floor=None);h.dress();L.tag((152,20),'20 minutes',12)
def cupt(s,at,axis,r,h,m): lathe_to(s,[(0,h),(r*.80,h),(r*.82,h-.003),(r,.0),(r-.0016,.0),(r*.80,h-.006),(0,h-.006)],at,axis,m)
@pic('eyeside@eye',sub=2)
def _(s,L):
    s.cam((-.14,.52,.66),(-.40,.22,.0),46);living(s,1,sofax=-1.7,win=1.2);v=grown(s,'eve',face=(('worry',.6),)).lie((-.52,0,.05),0,0,turn=-58,hd=.07);pillow(s,(-.50,-.02,.08),(.46,.62),.10,'#8fb0c4',mat=blankmat('#8fb0c4'));v.root=v.root+A([0,.055,0]);v.go();e=min((eyeat(v,1),eyeat(v,-1)),key=lambda a:a[1]);t=e+A([-.034,.120,-.012]);d=nrm(A([-.58,.70,-.30]));cupt(s,t,d,.04,.095,flat('#dfe9ec',.15,trans=.7));pour(s,t,d,.036,e);splash(s,e,R=.012,n=22)
    h=grown(s,'joy',face=('down','focus')).kneel((-.56,0,-.60),6,lean=28,up=.72,head=(-6,12,0));c=t+d*.055;touch(h,'R',c+A([-.020,.012,-.030]),nrm(A([.45,-.05,.88])),nrm(A([.80,-.25,-.40])),'grip');h.go();v.dress(floor=None);h.dress();L.tag((150,20),'Hurt side down',12)
@pic('eyecup@eye',sub=1)
def _(s,L):
    s.cam((-.10,1.52,.30),(.02,1.48,-.36),52);living(s,1,win=.95,sofa=False,tab=False,plant=False,pic=False);p=grown(s,'eve',face=(('worry',.5),('down',.7))).stand((0,0,-.40),-8);n=nrm(p.R[BI['head']]@A([.28,.05,1.]));q=eyeat(p,1)-n*.004+p.R[BI['head']]@A([.004,0,0]);cupt(s,q+n*.0,n,.040,.062,flat('#f3efe4',.75));tp=flat('#f7f5ee',.7)
    p.hand('L',q+n*.030+A([.052,-.016,.0]),nrm(A([-.35,.80,-.10])),nrm(A([-.85,-.15,-.35])),A([.8,-.9,.1]),'hold',((22,26,30,34),4,(22,6,10)),.95);p.go()
    p.dress();L.tag((52,122),'Don’t press',12)
def strip(s,p,q,n,d,w,m,h):
    """a strip of tape over the cup and down on to the skin"""
    T=cKDTree(p.P[:NB]);o=np.cross(n,d);V=[]
    pts=[(-.062,None),(-.050,None),(-.043,.006),(-.036,h*.75),(-.031,h+.001),(0,h+.001),(.031,h+.001),(.036,h*.75),(.043,.006),(.050,None),(.062,None)]
    for a,z in pts:
        for b in(-w/2,w/2):
            v=q+d*a+o*b
            if z is None: P=p.P[:NB];k=np.linalg.norm((P-v)-((P-v)@n)[:,None]*n,axis=1);i=np.argsort(k)[:4];z_=np.max((P[i]-q)@n)+.0015
            else: z_=z
            V.append(v+n*z_)
    i=np.arange(len(pts)-1)*2;s.mesh(V,np.stack([i,i+1,i+3,i+2],1),m,solid=.0006,smooth=False)
# ---- ticks
@pic('tickc@tick',sub=1)
def _(s,L):
    s.cam((.42,1.15,.45),(.0,.92,-.40),46);living(s,2,win=1.3,sofa=False,tab=False,plant=False,pic=False);s.model('sofa_02',(0,0,-.85),0);c=child(s,face=(('down',.5),),h=1.0,age=.08).sit((-.02,.44,-.56),40,lean=2,head=(-10,24,0));h=grown(s,'dee',face=('down','focus')).sit((-.34,.44,-.66),48,lean=8,head=(10,16,0));q=c.head_at(A([-.55,7.7,-.55]));w=c.head_at(A([.35,8.15,-.55]));bring(h,{'R':q,'L':w},.95,.3);h.hand('R',q+A([-.02,.0,.0]),A([.6,.5,.1]),nrm(c.at('head')-q),None,'two',palmk=1.3);h.hand('L',w+A([-.01,.03,-.02]),A([.7,.1,.5]),-UPV,None,'relax',palmk=1.1);h.go();c.dress(floor=None);h.dress(floor=None)
def ticky(s,c,k=1.,up=0):
    m=flat('#3a2018',.3,coat=.4);ball(s,c+A([.0022,.0020+up,0])*k,.0024*k,m,(1.25,.75,1.),14);ball(s,c+A([-.0008,.0012+up,0])*k,.0010*k,flat('#1d100c',.3),(1.2,.8,1.),10)
    for q in(-1,1):
        for i in range(4): x=.0002+i*.0010;tube(s,curve([c+A([x,.0014+up,q*.0008])*k,c+A([x+(i-1.5)*.0006,.0026+up,q*.0026])*k,c+A([x+(i-1.5)*.0014,.0002+up,q*.0040])*k],10),np.linspace(.00030,.00014,10)*k,flat('#2a1610',.35),6)
def tickpic(s,L,pull):
    s.cam((-.095,.195,.215),(-.145,.086,-.01),50,dof=(-.145,.075,-.0),fstop=14);bench(s);v,el,wr=fore(s,'tom',-.29,.045,palm=(0,-1,0));c=armtop(v,el,wr,.015);c=ray(v,c[0],c[2]);patch(s,v,c,.007,'#c8463c',strength=.45,rough=.5,coat=.1);up=mv('up',.013 if pull else 0);ticky(s,c,1.5,up/1.5);d=nrm(A([-.72,-.64,.12]));tp=c+A([-.0012,.0016+up,0])-d*mv('off');tweezers(s,tp,d,(0,0,1),.12,.0012);a=across(s,'mei',.20,-.42,.40,18);touch(a,'R',tp-d*.082,nrm(A([-.70,-.45,.50])),nrm(A([-.45,-.75,-.35])));v.dress(floor=None);a.dress(floor=None);return c
@pic('tickg@tick',sub=2)
def _(s,L): tickpic(s,L,0);L.tag((146,122),'Close to the skin',11)
@pic('tickp@tick',sub=2)
def _(s,L): c=tickpic(s,L,1);L.arrow((48,78),(48,36));L.tag((142,122),'Slow, straight up',11)
# ---- a birth
@pic('allf@off-birth')
def _(s,L):
    s.cam((.30,1.05,1.75),(.05,.50,-.50),38);living(s,1,win=1.45,sofa=False,tab=False,plant=False,pic=False,night=False);s.model('Sofa_01',(-.55,0,-1.25),0);s.mesh([[-.55,.008,-.95],[.75,.008,-.95],[.75,.008,.15],[-.55,.008,.15]],[[3,2,1,0]],blankmat('#8fb0c4'),smooth=False,solid=.016);m=grown(s,'nia',face=('pain',),gm='tee',top='#c9a7a0',body=dict(more={'stomach/stomach-pregnant-incr':1.} if hastarget('stomach/stomach-pregnant-incr') else {})).kneel((.30,0,-.35),-88,lean=52,head=(0,-14,0),up=.86);bring(m,{'L':A([-.40,.47,-.62]),'R':A([-.36,.47,-.30])},.95,.3);m.hand('L',A([-.30,.03,-.60]),A([-1,0,0]),-UPV,None,'flat');m.hand('R',A([-.30,.03,-.18]),A([-1,0,0]),-UPV,None,'flat');m.go()
    h=grown(s,'liv',face=('smile','down')).kneel((.38,0,-.95),-20,lean=12,head=(-10,14,0),up=.72);t=m.lm('back');bring(h,{'R':t},.95,.3);h.hand('R',t+A([.05,.03,-.02]),None,-UPV,None,'flat');h.go();m.dress();h.dress();L.say((150,18),'You’re OK',h.lm('mouth')+A([.03,0,0]),12)
def hastarget(n):
    import glob;return bool(glob.glob('/home/claude/ext/mpfb2/**/'+n+'.target*',recursive=True))
@pic('cupbaby@off-birth',sub=2)
def _(s,L):
    s.cam((-.04,.62,.36),(-.05,.085,-.01),44);living(s,1,sofa=False,win=None,tab=False,plant=False,pic=False);folded(s,(-.02,.0,.0),3,.80,.52,.035,'#e9e4d8',1);b=swaddled(s,(-.24,.035,.0),0,'#d9c39a',None);k=b.lm('crown') if 0 else b.at('head');h=grown(s,'liv').kneel((-.12,0,-.52),2,lean=66,up=.55);oc=b.at('head');bring(h,{'R':oc,'L':oc+A([.15,0,0])},.90,.9);h.hand('R',b.at('head')+A([-.045,-.030,-.035]),A([.25,-.30,.90]),A([.55,.80,.25]),None,'hold',palmk=.95);h.hand('L',b.at('neck01')+A([.125,.092,-.012]),A([-.42,-.12,.9]),A([.05,-1,.15]),None,'flat',curl=((14,16,18,20),7,(12,4,8)),palmk=.75);h.go();h.dress(headless=True);L.tag((146,122),'Support, don’t pull',10.5)
@pic('chest@off-birth')
def _(s,L):
    s.cam((-.25,1.32,1.0),(.0,.90,-.48),42);sofa1(s,None,1);v=grown(s,'nia',face=('down','smile')).sit((.0,.42,-.58),6,lean=-18,head=(4,26,0));newborn_on(s,v,skin='#a8744f')
def newborn_on(s,v,skin='#f0c5a0',c='#e9dcc0',hat='#8fb0c4'):
    b=baby(s,face='closed',h=.54,skin=skin);q=v.lm('chest');hd=nrm(A([.08,.86,-.42]));dn=nrm(A([0,-.35,-.92])-hd*(A([0,-.35,-.92])@hd));GP=np.stack([np.cross(hd,dn),hd,dn],1);b.G={};b.root=A([0,0,0.]);b.spine(b.G,GP,GP,GP@RY(70));b.go();b.root=q+A([.01,-.035,.075])-b.lm('chest');b.go();v.hand('L',b.lm('back')+A([.02,-.09,.015]),A([-.9,.3,-.1]),A([0,0,-1]),None,'flat');v.hand('R',b.lm('back')+A([-.02,-.01,.02]),A([.9,.35,-.1]),A([0,0,-1]),None,'flat');v.go();beanie(s,b,hat);b.dress(shoes=False,floor=None);v.dress(floor=None);blanket(s,[puffed(v,.03),puffed(b,.03)],(.0,.98,-.10),(1.20,.80),c,2,floor=None);return b
@pic('cord@off-birth',sub=2)
def _(s,L):
    s.cam((.06,.46,.50),(.02,.06,.0),44);living(s,1,sofa=False,win=None,tab=False,plant=False,pic=False);folded(s,(-.02,.0,.0),3,.90,.56,.035,'#b7c7c9',1);b=swaddled(s,(-.32,.035,-.02),0,'#e9dcc0');c=b.lm('navel');P=[];q0=A([c[0]+.02,c[1]+.012,c[2]+.05]);cc=curve([q0,q0+A([.05,.012,.04]),A([.14,.050,.12]),A([.26,.045,.06]),A([.36,.045,-.03]),A([.50,.045,.05])],160)
    cr=flat('#d9cbd2',.22,coat=.8,sss=.5);tube(s,cc,.0072,cr,16);k=np.linspace(0,1,160);T=np.gradient(cc,axis=0);X=np.cross(T,UPV);X/=np.linalg.norm(X,axis=1)[:,None];Y=np.cross(X,T);Y/=np.linalg.norm(Y,axis=1)[:,None]
    for ph,col in((0,'#b88a9c'),(np.pi,'#c3bccb')): tube(s,cc+X*.0052*np.cos(k*46+ph)[:,None]+Y*.0052*np.sin(k*46+ph)[:,None],.0040,flat(col,.22,coat=.8,sss=.4),12)
    L.tag((146,22),'Don’t cut or tie',11.5)
