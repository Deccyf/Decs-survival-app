# the long haul: power, nursing, cooking, mending, talking, pests
from acts import *
from core2 import *
from core4 import desk,steam,biro,bottle
from core3 import sofa1,shoes_
from sk1 import *
from lg1 import *
# ---- power
@pic('note@lg-power')
def _(s,L): desk(s,(.05,.36,.42),(.0,.01,.0),42,'#8fa3a0');paper(s,(-.05,.002,.0),.19,.24,6,['1  Lights','2  Radio','3  Phone','4  Medical kit','5  Tool batteries'],'pwn',fs=32);biro(s,(.075,.005,.09),(-.7,0,-.5));s.model('lightbulb_led',(.16,0,-.08),20,size=.11)
def station(s,at,yaw=0,pct='78%',k=1.):
    a=A(at,float);R=RY(yaw);b=lambda c,q,m,bv=.004:s.box(tuple(a+R@A(c,float)*k),tuple(A(q)*k),m,rot=yaw,bevel=bv*k);dk=flat('#2a2f33',.5);b((0,.13,0),(.34,.21,.22),flat('#3a4146',.45),.022);b((0,.135,.108),(.30,.17,.012),dk,.004);[b((x,.262,0),(.03,.06,.16),dk,.008) for x in(-.145,.145)];tube(s,[a+R@A([x,.288,0])*k for x in(-.15,.15)],.014*k,dk,16)
    def f(d,q,I): d.rectangle([0,0,I.width,I.height],fill='#06202a');ctext(d,150,58,pct,64,'#8ff0d0',q);[d.rounded_rectangle([(36+i*46)*q,104*q,(72+i*46)*q,124*q],5*q,fill='#3fcf9a' if i<4 else '#17424a') for i in range(5)]
    slab(s,a+R@A([-.065,.170,.1155])*k,R@A([0,0,1.]),(0,1,0),.115*k,.055*k,.002,flat('#06202a',.1),r=.004*k,facemat=picmat(art('st'+pct,300,144,f),.1,1.6,.5))
    for x in(.03,.10): b((x,.172,.1155),(.052,.052,.004),flat('#eceeee',.35),.008);[b((x+u,.172+v,.1180),(.007,.013,.002),flat('#111',.6),.0005) for u,v in((-.011,-.008),(.011,-.008),(0,.010))]
    [b((-.105+i*.032,.098,.1155),(.018,.008,.003),flat('#111',.5),.001) for i in range(4)];lathe_to(s,[(0,0),(.014*k,0),(.014*k,.004*k),(0,.004*k)],a+R@A([.07,.098,.1145])*k,R@A([0,0,1.]),flat('#111',.5))
def panelm():
    def f(d,q,I):
        W,H=600,400;d.rectangle([0,0,I.width,I.height],fill='#0b1730')
        for i in range(6):
            for j in range(4): x,y=8+i*98,8+j*97;d.rounded_rectangle([x*q,y*q,(x+92)*q,(y+91)*q],9*q,fill=('#12264e','#142a55')[(i+j)%2]);[d.line([((x+k)*q,y*q),((x+k)*q,(y+91)*q)],fill='#8fa3b8',width=q) for k in(23,46,69)]
    return picmat(art('panel',600,400,f),.12,0,1.)
def panel(s,at,yaw,tilt,w=1.0,h=.66,k=1.):
    n=RY(yaw)@A([0,math.sin(math.radians(90-tilt)),math.cos(math.radians(90-tilt))]);u=nrm(UPV-n*(UPV@n));c=A(at,float)+u*h/2+n*.02;slab(s,c,n,u,w,h,.03,flat('#c9cdd0',.3,metal=1),r=.006,face=1,facemat=panelm(),inset=.012);X=np.cross(u,n);[tube(s,[c+X*q*w*.38+u*h*.30-n*.02,A([*(c+X*q*w*.38)[:1],at[1]+.005,(c+X*q*w*.38-n*h*.75)[2]])],.009,flat('#8f9599',.3,metal=1),10) for q in(-1,1)]
@pic('station@lg-power')
def _(s,L): garden(s,(.35,.85,1.35),(.05,.22,-.10),42);turf(s,-2.2,2.2,-2.6,.9,60000,'#5a7a33',.03);station(s,(-.32,0,.18),18);panel(s,(.38,.0,-.30),12,52,.84,.56);tube(s,curve([(-.18,.08,.24),(.0,.02,.30),(.15,.015,.05),(.30,.02,-.30)],50),.004,flat('#17191b',.5),10);L.tag((52,124),'About 500 Wh',11)
@pic('panel@lg-power')
def _(s,L): garden(s,(.75,.75,1.65),(.0,.45,-.20),40,sun=(1.2,1.6,2.4));turf(s,-3,3,-3,1.1,80000,'#5a7a33',.04);panel(s,(-.05,.0,-.10),14,28,1.25,.82);L.tag((52,20),'Face south',12)
@pic('lamp@lg-power')
def _(s,L):
    nightdesk(s,(.06,.34,.70),(.0,.12,.0),44,amb=.03,moon=4);a=A([-.06,0,-.02]);g=flat('#3f7f6a',.4);lathe(s,[(0,0),(.052,0),(.054,.004),(.054,.045),(.046,.052),(0,.052)],a,g,80);lathe(s,[(.040,.052),(.043,.054),(.043,.150),(.040,.152)],a,flat('#fff6df',.4,emit=3.2),80);lathe(s,[(0,.152),(.048,.152),(.050,.156),(.046,.176),(.02,.186),(0,.187)],a,g,80);tube(s,curve([a+A([-.046,.165,0]),a+A([-.04,.225,0]),a+A([0,.245,0]),a+A([.04,.225,0]),a+A([.046,.165,0])],30),.003,flat('#c9cdd0',.25,metal=1),10);s.point(a+A([0,.10,.0]),14,(1,.80,.52),.04);s.model('book_encyclopedia_set_01',(.20,0,-.12),-20,size=.24);mug(s,(.13,0,.09),'#a8583f',30)
def batt_(s,at,d,k=1.,c='#2f7f86',c2='#c9a24a'): lathe_to(s,[(r*k,h*k) for r,h in((0,0),(.0066,0),(.0072,.0006),(.0072,.0125))],at,d,flat(c2,.25,metal=1));lathe_to(s,[(r*k,h*k) for r,h in((.0072,.0125),(.0072,.0488),(.0064,.0494),(0,.0494))],at,d,flat(c,.35,coat=.3));lathe_to(s,[(r*k,h*k) for r,h in((0,.0494),(.0027,.0494),(.0027,.0506),(0,.0506))],at,d,flat('#c9cdd0',.2,metal=1))
@pic('wbat@lg-power')
def _(s,L):
    desk(s,(.04,.24,.36),(.0,.03,.0),46,'#a9957c');w=flat('#eceeee',.4,coat=.2);s.box((-.07,.014,-.02),(.085,.028,.125),w,bevel=.006);[batt_(s,(-.098+i*.0187,.030,-.048),(0,0,1),1.2,'#3f8f4c') for i in range(4)];[batt_(s,(.03+i*.024,0,.05),(0,1,0),1.25,'#2f7f86' if i%2 else '#c9562a') for i in range(4)];torchlit(s,(.13,.022,-.05),(-.6,0,.6),.85,'#2a6fa0',False);L.tag((146,20),'Keep spares',11.5)
@pic('batt@lg-power')
def _(s,L): desk(s,(.05,.34,.62),(.0,.12,.0),44,'#a9957c','WoodFloor034');station(s,(-.02,0,-.04),14,'60%',.8);thermo(s,(.20,.006,.10),(0,1,0),(-1,0,-.35),'15.0',1.4);L.tag((52,122),'5 to 25°C',12)
# ---- nursing at home
@pic('ward@lg-nurse')
def _(s,L):
    s.cam((.55,1.30,1.55),(.02,.72,-.75),38);living(s,0,win=.95,back=-1.75,sofa=False,tab=False,plant=False,pic=False);bed(s,(-.25,0,-1.05),1.95,.95,.46);p=grown(s,'eve',face=('closed',)).lie((-1.10,0,-1.05),0,-6,floor=.460,drop=True,hd=.085);pillow(s,(-1.02,.455,-1.05),(.42,.64),.13,'#e9e4d8');p.dress(floor=None,shoes=False,hide=feet());blanket(s,[undersheet(p,.475)],(.05,.86,-1.03),(1.65,1.25),'#a8b7a0',0,floor=.475);s.model('small_wooden_table_01',(1.02,0,-.95),90,size=.60);t=s.dims('small_wooden_table_01');y=t[2]*.60/max(t);tumbler(s,(1.0,y,-.90),.7);bowl(s,(1.05,y,-1.10),.08,.05);L.tag((150,18),'Window open',11)
@pic('maskp@lg-nurse',sub=1)
def _(s,L):
    s.cam((-.05,1.56,.62),(.01,1.42,-.36),46);living(s,0,win=1.0,sofa=False,tab=False,plant=False,pic=False);p=grown(s,'joy').stand((0,0,-.42),-6);cl=flat('#7fb3cf',.75);p.cut(lambda C:(C[:,1]>6.25)&(C[:,1]<7.12-.0*C[:,0])&(C[:,2]>.55)&(np.abs(C[:,0])<.72),.12*p.unit,cl,it=8,thick=.0016)
    for q,e in((1,'earL'),(-1,'earR')):
        for y in(6.95,6.42): a=p.head_at(A([q*.70,y,.62]))+p.R[BI['head']]@A([q*.004,0,0]);b=p.lm(e)+p.R[BI['head']]@A([q*.002,.012 if y>6.6 else -.014,-.012]);tube(s,curve([a,(a+b)/2+p.R[BI['head']]@A([q*.007,0,0]),b],16),.0010,flat('#eef3f4',.6),8)
    c=p.lm('chest')+A([0,.02,.17]);gl=flat('#4f8fc4',.35,coat=.4);p.hand('R',c+A([-.045,.03,0]),A([.25,1,.0]),A([.6,0,-.8]),None,'open');p.hand('L',c+A([.045,.03,0]),A([-.25,1,.0]),A([-.6,0,-.8]),None,'open');p.go();p.dress()
@pic('chart2@lg-nurse')
def _(s,L):
    desk(s,(.04,.38,.42),(.0,.005,.0),42,'#8fa3a0')
    def f(d,q,I):
        d.rectangle([0,0,I.width,I.height],fill='#fbfaf6');C=[60,170,290,410];ctext(d,240,34,'Jo, Monday',32,'#17324a',q);[ctext(d,x,84,t,24,'#5a6a74',q) for x,t in zip(C,('Time','Temp','Drink','Wee'))]
        for j,r in enumerate((('8:00','38.2','150 ml','Yes'),('10:00','38.6','200 ml','No'),('12:00','38.0','180 ml','Yes'),('14:00','37.8','200 ml','Yes'))): y=130+j*48;d.line([(16*q,(y-24)*q),(464*q,(y-24)*q)],fill='#c3ccd2',width=2*q);[ctext(d,x,y,t,25,'#1f3f7f',q) for x,t in zip(C,r)]
        [d.line([(x*q,66*q),(x*q,350*q)],fill='#c3ccd2',width=2*q) for x in(115,230,350)]
    s.box((-.03,.004,0),(.25,.007,.30),flat('#8a5a34',.6),rot=5,bevel=.003);slab(s,(-.03,.0085,.008),(0,1,0),RY(5)@A([0,0,-1.]),.22,.25,.001,flat('#fbfaf6'),r=.002,facemat=picmat(art('chart',480,545,f),.7));s.box((-.042,.013,-.138),(.09,.010,.024),flat('#c9cdd0',.22,metal=1),rot=5,bevel=.003);biro(s,(.13,.005,.09),(-.6,0,-.6));thermo(s,(.18,.006,-.05),(0,1,0),(-.3,0,-1),'38.2',1.1)
@pic('roll@lg-nurse')
def _(s,L):
    s.cam((-.42,1.45,.85),(-.34,.62,-.80),40);living(s,0,win=None,back=-1.75,sofa=False,tab=False,plant=False,pic=False);bed(s,(-.10,0,-.75),1.95,.95,.46);p=grown(s,'pat',face=('closed',));recover(p,(-.98,0,-.62),0,floor=.462,hd_=.07);pillow(s,(-.90,.45,-.70),(.42,.64),.11,'#e9e4d8');h=grown(s,'dee',face=('down','smile')).stand((-.02,0,-1.42),6,lean=30);u='L' if p.lm('shL')[1]>p.lm('shR')[1] else 'R';T={'R':p.lm('sh'+u),'L':p.lm('out'+u)};bring(h,T,.95,.8);h.hand('R',T['R']+A([.02,.03,-.03]),None,A([0,-.8,.6]),None,'flat');h.hand('L',T['L']+A([-.02,.03,-.03]),None,A([0,-.8,.6]),None,'flat');h.go();p.dress(floor=None);h.dress(floor=None);L.tag((150,20),'Every 4 hours',12)
# ---- keeping well
def checkpaper(s,at,w,h,yaw,title,items,name,fs=30):
    def f(d,q,I):
        d.rectangle([0,0,I.width,I.height],fill='#fbf8ef');ctext(d,26,46,title,38,'#17324a',q,'lm')
        for i,(t,k) in enumerate(items): y=112+i*56;d.rounded_rectangle([26*q,(y-17)*q,60*q,(y+17)*q],7*q,fill='#187253' if k else '#fff',outline='#187253',width=3*q);k and d.line([(34*q,y*q),(41*q,(y+8)*q),(53*q,(y-9)*q)],fill='#fff',width=5*q);ctext(d,76,y,t,fs,'#22344a',q,'lm')
    return slab(s,at,(0,1,0),RY(yaw)@A([0,0,-1.]),w,h,.0012,flat('#fbf8ef'),r=.003,facemat=picmat(art(name,360,int(360*h/w),f),.7))
@pic('tick@lg-well')
def _(s,L): desk(s,(.05,.34,.40),(.0,.01,.0),44,'#8fa3a0');checkpaper(s,(-.03,.001,.0),.19,.22,6,'Do it now',(('Dentist',1),('Optician',1),('Tetanus jab',0),('Children’s jabs',0)),'donow',32);biro(s,(.09,.005,.08),(-.7,0,-.5));s.model('round_spectacles',(.16,0,-.06),-20,size=.14)
@pic('dent@lg-well')
def _(s,L):
    desk(s,(.04,.24,.40),(.0,.045,.0),46,'#a9b7bd');lathe(s,[(0,0),(.036,0),(.038,.004),(.040,.090),(.037,.090),(.035,.006),(0,.006)],(-.08,0,-.02),flat('#546b78',.3,coat=.4),80);[brush(s,A([-.08+x,.012,-.02]),nrm(A([x*2.2,1,z])),c) for x,z,c in((-.012,-.05,'#c9562a'),(.014,.03,'#2a8fa0'))];tubep(s,(.07,.0,.04),24)
def brush(s,b,d,c,L_=.165):
    d=nrm(d);X,U,N=frame(d,(0,0,1));m=flat(c,.3,coat=.3);t=np.linspace(0,1,24);tube(s,[b+d*L_*x for x in t],.0042*(1-.42*np.exp(-((t-.72)/.12)**2))+.0002,m,14);h=b+d*(L_+.008);slab(s,h,U,d,.011,.026,.005,m,r=.005);[s.mesh(*brick(h+U*.0068+d*y+X*x,X,U,d,(.0026,.010,.0030)),flat('#f4f6f7' if (i+j)%2 else c,.7),smooth=False) for i,x in enumerate((-.0034,0,.0034)) for j,y in enumerate(np.linspace(-.010,.010,6))]
def brick(c,X,U,D,q): V=[c+X*q[0]/2*a+U*q[1]/2*b+D*q[2]/2*e for a in(-1,1) for b in(-1,1) for e in(-1,1)];return V,[[0,1,3,2],[4,6,7,5],[0,4,5,1],[2,3,7,6],[0,2,6,4],[1,5,7,3]]
def tubep(s,at,yaw):
    R=RY(yaw);a=np.linspace(0,2*np.pi,40,endpoint=False);V=[]
    for t in np.linspace(0,1,16): w=.019+.006*t;h=.0165*(1-t**1.6)+.0012;V+=[A(at)+R@A([-.065+.115*t,.0165+0*h,0])+R@A([0,math.sin(q)*h-(.0165-h)*1.,math.cos(q)*w]) for q in a]
    i=np.arange(40);U=[(t,.5+.5*math.cos(q)) for t in np.linspace(0,1,16) for q in a];F=np.concatenate([np.stack([k*40+i,k*40+(i+1)%40,(k+1)*40+(i+1)%40,(k+1)*40+i],1) for k in range(15)])
    def f(d,q,I): d.rectangle([0,0,I.width,I.height],fill='#f4f6f7');d.polygon([(0,0),(I.width*.32,0),(I.width*.22,I.height),(0,I.height)],fill='#c9302a');ctext(d,390,100,'Fluoride',58,'#17324a',q)
    s.mesh(V,F,picmat(art('tpaste',600,200,f),.35,0,.4),U,F);lathe(s,[(.0165,0),(.0165,.004),(.009,.008),(.0088,.024),(0,.024)],A(at)+R@A([-.065,.0165,0]),flat('#c9302a',.35),40,tilt=90,yaw=yaw)
@pic('boot@lg-well')
def _(s,L):
    s.cam((.35,.62,.92),(.0,.20,-.16),42);living(s,5,back=-1.05,sofa=False,win=None,tab=False,plant=False,pic=False);woodstove(s,(-.42,0,-.72),True);s.point((-.42,.60,-.42),16,(1,.55,.22),.08);bootsp(s,(.12,0,-.10),-24);[s.box((x,.42,-.42),(.02,.84,.02),scanned('WoodFloor040',.5)) for x in(.18,.72)];tube(s,[(.16,.80,-.42),(.74,.80,-.42)],.007,scanned('WoodFloor040',.5),12);[sock(s,(x,.80,-.42),c) for x,c in((.28,'#546b78'),(.38,'#546b78'),(.55,'#a8583f'),(.65,'#a8583f'))];L.tag((52,20),'Dry daily',12.5)
def sock(s,top,c,k=1.):
    a=A(top,float);m=scanned('knitted_fleece',.10,tint=c,box=True);P=curve([a+A([0,.004,0]),a+A([.002,-.09,.004])*k,a+A([.004,-.17,.004])*k,a+A([.012,-.215,.008])*k,a+A([.045,-.232,.010])*k,a+A([.088,-.236,.010])*k],40);r=np.interp(np.linspace(0,1,40),[0,.05,.5,.62,.75,.95,1],[.034,.033,.030,.034,.030,.026,.010])*k;o=tube(s,P,r,m,20);return o
def bootsp(s,at,yaw,c='#6a4326'):
    """a pair of real scanned shoes, sized for a grown-up"""
    p=grown(s,'dee').stand(at,yaw,spread=.055);pr=proxy('clothes','shoes02');V=posed(pr,p,p.unit)
    for cc,f in pieces('shoes02'):
        if cc>300: s.mesh(V,pr.F[f],shoemat(c),pr.uv,pr.T[f],sub=1)
@pic('pads@lg-well')
def _(s,L):
    desk(s,(.05,.34,.46),(.0,.03,.0),44,'#c2a58d');[padw(s,(-.10,.008+i*.013,-.02),14+i*5,c) for i,c in enumerate(('#7f97ab','#a8583f','#d9c39a'))];cp=flat('#d98a9a',.25,trans=.35,sss=.4);lathe(s,[(0,.0),(.0022,.0),(.0024,.018),(.010,.024),(.019,.040),(.0215,.060),(.0220,.066),(.0195,.066),(.0180,.042),(.008,.027),(0,.026)][::1],(.08,.0,.07),cp,64);bott(s,(.13,0,-.05),'Folic acid','#3f7f6a')
def padw(s,at,yaw,c):
    R=RY(yaw);a=np.linspace(0,2*np.pi,72,endpoint=False);rr=lambda q:A([math.copysign(abs(math.cos(q))**.55,math.cos(q))*.105,0,math.copysign(abs(math.sin(q))**.75,math.sin(q))*(.036+.030*math.exp(-(math.cos(q)/.22)**2))]);V=[];pr=((0,.0065),(.6,.0062),(.92,.0045),(1.,.001),(.97,-.004),(0,-.005))
    for k,y in pr: V+=[A(at)+R@(rr(q)*k+A([0,y,0])) for q in a]
    i=np.arange(72);s.mesh(V,np.concatenate([np.stack([k*72+(i+1)%72,k*72+i,(k+1)*72+i,(k+1)*72+(i+1)%72],1) for k in range(5)])[:,::-1],scanned('terry_cloth',.12,tint=c,box=True))
@pic('liftk@lg-well')
def _(s,L):
    s.cam((.65,1.0,2.05),(.0,.62,-.25),38);living(s,5,back=-1.45,sofa=False,win=None,tab=False,plant=False,pic=False);h=grown(s,'kai',face=('focus',));F=flatdir(62);h.stand((-.05,0,-.25),62,lean=26,head=(0,-18,0),spread=.085);h.root=h.root-A([0,.26,0])-F*.10
    h.go();ank=h.j('foot.L')[1]-h.y0
    for sd,q in(('L',1),('R',-1)): rt=np.cross(F,UPV);H=h.at('upperleg01.'+sd);h.leg(h.G,sd,H,A([-.05,ank,-.25])-rt*q*h.h*.085,F-rt*q*.35,(nrm(F-rt*q*.25),UPV))
    h.go();bx=A([-.05,.46,-.25])+F*.44;s.model('cardboard_box_01',tuple(bx-A([0,.0,0])),62,size=.46);t=s.dims('cardboard_box_01');hh=t[2]*.46/max(t);rt=np.cross(F,UPV);w=.21;[h.hand(sd,bx+A([0,.05,0])-rt*q*w,nrm(F*.9-UPV*.2),nrm(rt*q),None,'hold') for sd,q in(('L',1),('R',-1))];h.go();h.dress();L.tag((52,20),'Back straight',12);L.arrow((176,96),(176,54))
@pic('restd@lg-well')
def _(s,L): desk(s,(.06,.32,.56),(.0,.08,.0),42,'#c2a58d',win=-.6);cal(s,(-.05,.0,-.05),'SUNDAY',None);mug(s,(.13,0,.04),'#546b78',30);steam(s,(.13,.10,.04),.14,.034,.2);s.model('book_encyclopedia_set_01',(.24,0,-.10),-20,size=.20) if 0 else None;L.tag((150,20),'Rest day',12)
# ---- cooking with less fuel
@pic('soak@lg-cook')
def _(s,L):
    desk(s,(.05,.34,.44),(.0,.04,.0),44,'#a9957c',win=.6);bowl(s,(-.03,0,.0),.115,.075,'#e7e2d6');rs=np.random.RandomState(1);[ball(s,(-.03+math.cos(a)*r,.030+rs.uniform(-.004,.010),math.sin(a)*r),.0080,flat(('#7a241f','#8a2f2a','#6a1d1a')[i%3],.3,coat=.5),(1.4,.8,.9),12) for i,(a,r) in enumerate(zip(rs.uniform(0,6.28,150),.078*np.sqrt(rs.rand(150))))];lathe(s,[(0,.062),(.1065,.062)],(-.03,0,.0),filmmat(.05),80);L.tag((148,122),'Overnight, then drain',9.5)
def hay(s,c,R,n=5000,h=.03,seed=0,col='#c9ab62',avoid=None,L=.09):
    rs=np.random.RandomState(seed);x,z=rs.uniform(-R[0],R[0],n),rs.uniform(-R[1],R[1],n);k=np.ones(n,bool) if avoid is None else ~avoid(x,z);x,z=x[k],z[k];n=len(x);a=rs.uniform(0,6.28,n);l=rs.uniform(.4,1.2,n)*L;y=rs.rand(n)*h;t=np.linspace(-.5,.5,5)[None,:];b=rs.normal(size=n)*.25;P=np.stack([x[:,None]+np.cos(a)[:,None]*l[:,None]*t,y[:,None]+rs.uniform(-.2,.2,n)[:,None]*l[:,None]*t+b[:,None]*l[:,None]*(t*t-.1)*-1.2,z[:,None]+np.sin(a)[:,None]*l[:,None]*t],2)+A(c);m=Mat('hay');q=m.N('ShaderNodeHairInfo');cc=lin(hx(col));m.L(m.mix(tuple(cc*.55),tuple(np.minimum(cc*1.5,1)),q.outputs['Random'],'MIX'),m.I['Base Color']);m.I['Roughness'].default_value=.55;strands(s,P,.0016,.0011,m.m)
@pic('box@lg-cook')
def _(s,L):
    s.cam((.12,.98,.86),(.0,.16,-.04),42);living(s,5,back=-1.35,sofa=False,win=None,tab=False,plant=False,pic=False);opencrate(s,(0,0,-.04),.62,.50,.34,8);hay(s,(0,.05,-.04),(.29,.23),16000,.27,1,avoid=lambda x,z:(x*x+z*z<.128**2));pan(s,A([0,.10,-.04]),.120,.17,'#b5452f',True,True);L.tag((52,122),'10 cm all round',11)
@pic('boxt@lg-cook')
def _(s,L):
    s.cam((.20,.86,1.05),(.02,.18,-.06),42);living(s,5,back=-1.35,sofa=False,win=None,tab=False,plant=False,pic=False);opencrate(s,(-.06,0,-.06),.62,.50,.32,8);pillow(s,(-.06,.26,-.06),(.60,.48),.17,'#7f97ab',8);s.model('alarm_clock_01',(.44,0,.10),-24,size=.17);L.tag((58,20),'Rice 1 h, stew 2 to 3 h',9.5)
@pic('cook@lg-cook','cook@__')
def _(s,L):
    desk(s,(.05,.30,.46),(.0,.045,.0),44,'#a9957c',win=.6);bowl(s,(-.04,0,.0),.095,.062,'#546b78');lathe(s,[(0,.047),(.083,.047)],(-.04,0,.0),flat('#8a4a22',.16,coat=.7,sss=.2),80);rs=np.random.RandomState(4)
    for i in range(26): a,r=rs.uniform(0,6.28),.070*math.sqrt(rs.rand());c=('#d9661c','#d9bd8a','#7a241f','#5f8f3a')[i%4];p=(-.04+math.cos(a)*r,.049,math.sin(a)*r);(s.box(p,(.013,.011,.012),flat(c,.35,coat=.4,sss=.2),rot=rs.randint(90),bevel=.003) if i%4<2 else ball(s,p,.0065,flat(c,.3,coat=.5),(1.4,.8,.9),12))
    steam(s,(-.04,.06,.0),.20,.06,.24);bread(s,(.15,.0,-.05),30,.13);spoon(s,(.06,0,.09),-20,.15);L.tag((52,122),'Steaming hot',11.5)
# ---- bread
def bigjar(s,at,fill,c='#e6d5b4',k=1.,bub=True,cloth_=True,band=None):
    a=A(at,float);T=lambda p:[(x*k,y*k) for x,y in p];lathe(s,T([(0,0),(.043,0),(.046,.004),(.046,.120),(.043,.128),(.043,.142),(.0412,.142),(.0412,.128),(.0442,.119),(.0442,.005),(0,.005)]),a,filmmat(.05),96);h=.006+.112*fill;m=Mat('st');vo=m.N('ShaderNodeTexVoronoi');vo.inputs['Scale'].default_value=130 if bub else 60;m.L(m.co('Object'),vo.inputs[0]);cc=lin(hx(c));m.L(m.mix(tuple(cc*.62),tuple(cc),m.rng(vo.outputs[0],.12,.38,0,1),'MIX') if bub else m.mix(tuple(cc),tuple(cc),1.),m.I['Base Color']);m.I['Roughness'].default_value=.6;m.L(m.bump(vo.outputs[0],.5,.004),m.I['Normal']);lathe(s,T([(0,.0055),(.0440,.0055),(.0440,h-.004),(.040,h),(.02,h+.003),(0,h+.004)]),a,m.m,96)
    if band: lathe(s,T([(.0462,band-.002),(.0476,band-.0015),(.0476,band+.0015),(.0462,band+.002)]),a,flat('#c9302a',.5))
    if cloth_:
        w=np.linspace(0,2*np.pi,96,endpoint=False);V=[];pr=((0,.1455),(.030,.1452),(.042,.1445),(.0455,.139),(.0462,.128),(.052,.112),(.058,.100))
        for i,(r,y) in enumerate(pr): f=max(0,i-4)/2;V+=[a+A([math.cos(q)*(r+f*.006*math.sin(q*11)),y+f*.003*math.sin(q*4+1),math.sin(q)*(r+f*.006*math.sin(q*11))])*k for q in w]
        j=np.arange(96);s.mesh(V,np.concatenate([np.stack([n*96+j,n*96+(j+1)%96,(n+1)*96+(j+1)%96,(n+1)*96+j],1) for n in range(6)]),scanned('waffle_pique_cotton',.07,tint='#c9d6dc',box=True),sub=1,solid=.0012);tube(s,[a+A([math.cos(q)*.0478,.1275,math.sin(q)*.0478])*k for q in np.linspace(0,2*np.pi,60)],.0015*k,flat('#b98a4a',.6),8)
@pic('jar@lg-bread')
def _(s,L): desk(s,(.05,.28,.48),(.0,.06,.0),44,'#a9957c',win=-.6);bigjar(s,(-.10,0,-.02),.30,bub=False,cloth_=False);bowl(s,(.05,0,-.03),.065,.042,'#e7e2d6');heap(s,(.05,.030,-.03),.054,.022,'#efe0c2',6,flat('#e6d3b0',.95));tumbler(s,(.18,0,.02),.45);spoon(s,(.02,0,.09),20,.15);L.tag((100,122),'50 g flour, 50 ml water',10.5)
@pic('feedj@lg-bread')
def _(s,L): desk(s,(.05,.30,.52),(.0,.075,.0),42,'#a9957c',win=-.6);bigjar(s,(-.12,0,-.01),.45);cal(s,(.10,.0,-.06),'EVERY DAY',None);spoon(s,(-.03,0,.10),20,.15)
@pic('dbl@lg-bread')
def _(s,L): desk(s,(.04,.24,.44),(.0,.07,.0),44,'#a9957c',win=-.6);bigjar(s,(-.09,0,-.01),.40,cloth_=False,band=.050);bigjar(s,(.09,0,-.01),.86,cloth_=False,band=.050);L.arrow(A([.0,.045,.03]),A([.0,.105,.03]));L.tag((52,124),'Fed',11);L.tag((146,124),'8 hours later',11)
def doughm(c='#e9d9ba'):
    m=Mat('dg');nz=m.noise(30,4);cc=lin(hx(c));m.L(m.mix(tuple(cc),tuple(np.minimum(cc*1.25,1)),nz,'MIX'),m.I['Base Color']);m.I['Roughness'].default_value=.55;m.I['Subsurface Weight'].default_value=.35;m.I['Subsurface Radius'].default_value=(.012,.009,.006);m.L(m.bump(m.noise(9,3),.5,.006,None),m.I['Normal']);return m.m
def flour_(s,c,R,n=900,seed=0): rs=np.random.RandomState(seed);[ball(s,A(c)+A([rs.normal()*R,0,rs.normal()*R*.7]),rs.uniform(.0004,.0012),FL(s),n=5) for _ in range(n)]
def FL(s):
    if getattr(s,'_fl',None) is None: s._fl=flat('#f7f1e4',.95)
    return s._fl
@pic('dough@lg-bread')
def _(s,L):
    desk(s,(.05,.42,.56),(.0,.05,.0),44,'#a9957c');s.box((0,.010,0),(.46,.020,.34),scanned('WoodFloor034',.5),bevel=.006);flour_(s,(0,.0208,.0),.10,420);ball(s,(-.01,.062,-.01),.095,doughm(),(1.12,.50,1.),40);a=across(s,'liv',.0,-.42,.44,24);T={'R':A([-.060,.105,-.03]),'L':A([.055,.105,-.03])};bring(a,T,.95,.3);a.hand('R',T['R'],nrm(A([.25,-.25,1])),-UPV,None,'flat');a.hand('L',T['L'],nrm(A([-.25,-.25,1])),-UPV,None,'flat');a.go();a.dress(floor=None,headless=True)
@pic('rise@lg-bread')
def _(s,L): desk(s,(.05,.32,.46),(.0,.055,.0),44,'#a9957c',win=.6);bowl(s,(-.04,0,.0),.125,.080,'#c9a27a');ball(s,(-.04,.066,.0),.112,doughm(),(1,.42,1),40);s.model('wall_clock',(.17,.02,-.02),0,tilt=-90,size=.15);flour_(s,(.10,.0004,.13),.03,160,2);L.tag((52,122),'4 to 8 hours',12)
@pic('loaf@lg-bread')
def _(s,L): desk(s,(.05,.30,.50),(.0,.055,.0),44,'#a9957c',win=.6);s.model('wooden_cutting_board',(-.02,0,.02),4,size=.42);t=s.dims('wooden_cutting_board');y=t[2]*.42/max(t);bread(s,(-.03,y,.0),24,.24);pan(s,A([.24,0,-.16]),.10,.09,'#2a2d30',False,True);steam(s,(-.03,y+.12,.0),.16,.06,.12)
# ---- mending
@pic('kitp@lg-mend')
def _(s,L):
    desk(s,(.05,.40,.46),(.0,.01,.0),44,'#c2a58d')
    for i,(x,z,c) in enumerate(((-.17,-.08,'#c9302a'),(-.12,-.10,'#2a62a0'),(-.07,-.085,'#23282c'),(-.02,-.10,'#e9e4d8'))): spool(s,(x,0,z),c)
    scissors(s,(.12,.004,-.03),-28);[btn(s,(-.14+q*.024+(q%2)*.004,.0,.03+.018*(q%3)),c) for q,c in enumerate(('#a8583f','#f3efe4','#546b78','#3a2418','#d9a21e'))]
    st=flat('#d5d9db',.12,metal=1);[tube(s,[(.02+i*.012,.0012,.04),(.026+i*.016,.0012,.095)],np.array([.0009,.0002]),st,8) for i in range(4)];folded(s,(.16,0,.09),-10,.09,.07,.012,'#546b78',2,'denim_fabric_05');lathe(s,[(.0075,0),(.0092,.002),(.0080,.016),(.004,.021),(0,.0215)],(-.03,0,.10),flat('#d9c07a',.25,metal=1))
def spool(s,at,c):
    w=scanned('WoodFloor040',.3,box=True);lathe(s,[(0,0),(.016,0),(.016,.004),(.010,.006),(.010,.034),(.016,.036),(.016,.040),(.004,.040),(.004,.030),(0,.030)],at,w,48);lathe(s,[(.010,.006)]+[(.0142+(.0004 if i%2 else 0),.0065+i*.0274/40) for i in range(41)]+[(.010,.034)],at,flat(c,.55,sheen=.3),64)
def btn(s,at,c): m=flat(c,.25,coat=.5);lathe(s,[(0,.0014),(.0045,.0014),(.0060,.0026),(.0074,.0026),(.0080,.0016),(.0074,.0004),(0,.0004)],at,m,40);[lathe(s,[(0,.0018),(.0008,.0018)],A(at)+A([x,0,z]),flat('#1a1410',.8),10) for x in(-.0015,.0015) for z in(-.0015,.0015)]
def scissors(s,at,yaw,k=1.):
    R=RY(yaw);st=flat('#d5d9db',.14,metal=1);hd=flat('#c9562a',.35,coat=.3);T=lambda x,z,y=0.:A(at)+R@A([x,y,z])*k
    for q in(-1,1): Rq=RY(q*13);P=lambda x,z,y=0.:A(at)+R@(Rq@A([x,y+.0012*q,z]))*k;s.mesh([P(0,-.006),P(0,.006),P(-.085,q*.002+.0),P(-.085,q*.002-.001)],[[0,1,2,3]],st,smooth=False,solid=.0016);tube(s,[P(0,0),P(.03,q*.004)],.0036*k,st,10);tube(s,[P(.052+math.cos(t)*.024,q*.010+math.sin(t)*.015) for t in np.linspace(0,2*np.pi,40)],.0036*k,hd,12)
    lathe(s,[(0,.004),(.0035,.004),(.004,.002),(.004,0)],T(0,0),flat('#8f9599',.2,metal=1))
def clothflat(s,c,name='jersey_melange',size=(1.0,.8),seed=0,wr=.006):
    n=80;rs=np.random.RandomState(seed);X,Z=np.meshgrid(np.linspace(-size[0]/2,size[0]/2,n),np.linspace(-size[1]/2,size[1]/2,n));Y=ndi.gaussian_filter(rs.normal(size=X.shape),6)*6*wr*2.2;Y=Y-Y.min()+.002;V=np.stack([X,Y,Z],-1).reshape(-1,3);i=np.arange(n*n).reshape(n,n);F=np.stack([i[1:,:-1].ravel(),i[1:,1:].ravel(),i[:-1,1:].ravel(),i[:-1,:-1].ravel()],1);s.mesh(V,F,scanned(name,.16,tint=c),np.stack([X.ravel(),Z.ravel()],1),F,sub=1);f=lambda x,z:float(ndi.map_coordinates(Y,[[(z/size[1]+.5)*(n-1)],[(x/size[0]+.5)*(n-1)]],order=1)[0]);return f
def stitches(s,P,Y,c,r=.0007,gap=.45,d=(0,0,0)):
    m=flat(c,.55)
    for a,b in zip(P[:-1],P[1:]): a,b=A(a,float),A(b,float);q=a+(b-a)*(1-gap);k=lambda p,h:A([p[0],Y(p[0],p[2])+h,p[2]]);tube(s,curve([k(a,.0),k((a+q)/2,.0013),k(q,.0)],8),r,m,8)
def needle(s,p,d,L=.052): d=nrm(d);p=A(p,float);t=np.linspace(0,1,16);tube(s,[p-d*L*x for x in t],.0006*np.concatenate([[.1,.5],np.full(14,1.)]),flat('#d5d9db',.1,metal=1),10);return p-d*L*.95
@pic('stitch@lg-mend',sub=2)
def _(s,L):
    desk(s,(.02,.17,.20),(.0,.015,.0),48,'#c2a58d');Y=clothflat(s,'#546b78',size=(.9,.7),seed=2);P=[A([-.055+i*.0085,0,.004*math.sin(i*.9)+(.0035 if i%2 else -.0035)]) for i in range(8)];tube(s,[A([x,Y(x,0)+.0006,.0]) for x in np.linspace(.008,.05,14)],np.linspace(.0002,.0022,14),flat('#1a2026',.9),8);stitches(s,[A([p[0],0,(.005 if i%2 else -.005)]) for i,p in enumerate(P)],Y,'#e9b83a',.0008,.0);tip=A([.030,.024,-.010]);e=needle(s,tip,nrm(A([.55,.35,-.75])),.055);l=P[-1];tube(s,curve([A([l[0],Y(l[0],0)+.001,.0]),A([.015,.020,.03]),A([-.01,.030,.055]),e],30),.0006,flat('#e9b83a',.55),8);a=grown(s,'mei').stand((.0,0,.60),180,lean=20);a.root=a.root-A([0,.80,0]);a.go();touch(a,'R',e*.45+tip*.55+A([0,.001,0]),nrm(A([-.35,-.50,-.80])),nrm(A([-.75,-.45,-.2])),maxmove=.6);a.dress(headless=True)
@pic('patch@lg-mend')
def _(s,L):
    desk(s,(.03,.24,.26),(.0,.005,.0),48,'#c2a58d');Y=clothflat(s,'#4f5d70','denim_fabric_05',size=(.9,.7),seed=3,wr=.004);w,h=.10,.085;n=24;X,Z=np.meshgrid(np.linspace(-w/2,w/2,n),np.linspace(-h/2,h/2,n));V=[A([x,Y(x,z)+.0016,z]) for x,z in zip(X.ravel(),Z.ravel())];i=np.arange(n*n).reshape(n,n);F=np.stack([i[1:,:-1].ravel(),i[1:,1:].ravel(),i[:-1,1:].ravel(),i[:-1,:-1].ravel()],1);s.mesh(V,F,scanned('gingham_check' if 'gingham_check' in IDX else 'terry_cloth',.07,tint=None if 'gingham_check' in IDX else '#a8583f'),np.stack([X.ravel(),Z.ravel()],1),F,solid=.0014)
    for q in(1.,.84): c=[(-1,-1),(1,-1),(1,1),(-1,1),(-1,-1)];P=[];[P.extend([A([(a[0]+(b[0]-a[0])*t)*w/2*q,0,(a[1]+(b[1]-a[1])*t)*h/2*q]) for t in np.linspace(0,1,13)[:-1]]) for a,b in zip(c[:-1],c[1:])];stitches(s,P+[P[0]],lambda x,z:Y(x,z)+.0024,'#f3efe4',.0006)
    L.tag((150,122),'2 cm over',12)
@pic('darn@lg-mend')
def _(s,L):
    desk(s,(.02,.20,.20),(.0,.012,.0),48,'#c2a58d');Y=clothflat(s,'#5f7f8a','knitted_fleece',size=(.9,.7),seed=5,wr=.005);R=.024;m1,m2=flat('#d9a21e',.75),flat('#c9562a',.75);n=11;g=np.linspace(-R,R,n);lathe(s,[(0,.0004),(R*.80,.0005)],(0,Y(0,0),0),flat('#2a3238',.95),40)
    for i,x in enumerate(g): z=np.linspace(-R*1.12,R*1.12,60);tube(s,[A([x,Y(x,q)+.0016+.0009*math.sin((q/R*(n-1)/2)*np.pi+i*np.pi),q]) for q in z],.00105,m1,8);tube(s,[A([q,Y(q,x)+.0016-.0009*math.sin((q/R*(n-1)/2)*np.pi+i*np.pi),x]) for q in z],.00105,m2,8)
    e=needle(s,(.055,.010,.018),(.7,.1,.5),.055);tube(s,curve([A([R*1.12,Y(R,g[-1])+.0016,g[-1]]),A([.035,.006,.035]),A([.02,.006,.055]),e],24),.0009,m2,8);L.tag((150,122),'Keep it flat',11.5)
@pic('bootw@lg-mend')
def _(s,L):
    s.cam((.10,.46,.60),(.0,.06,-.02),44);studio(s,'#a9957c','WoodFloor034',back=-.7);bootsp(s,(-.05,0,-.06),-28,'#7a4a26');lathe(s,[(0,0),(.040,0),(.041,.003),(.041,.020),(.038,.020),(.038,.012),(0,.012)],(.20,0,.05),flat('#23282c',.3,metal=.7),64);lathe(s,[(0,.0165),(.030,.0165),(.0378,.0145)],(.20,0,.05),flat('#c98a3a',.35,coat=.3,sss=.3),48);sbrush(s,(.18,.0,-.13),30);L.tag((150,122),'Brush, dry, wax',11)
def sbrush(s,at,yaw):
    R=RY(yaw);w=scanned('WoodFloor040',.4,box=True);s.box(tuple(A(at)+A([0,.036,0])),(.17,.020,.052),w,rot=yaw,bevel=.008);rs=np.random.RandomState(1);n=2600;x,z=rs.uniform(-.078,.078,n),rs.uniform(-.021,.021,n);P=np.stack([np.stack([x*(1+.04*t),.028-.028*t+0*x,z*(1+.10*t)],1) for t in np.linspace(0,1,3)],1)@R.T+A(at);strands(s,P,.0006,.0004,flat('#2a1a10',.6))
# ---- radio and messages
def walkie(s,at,yaw,c='#3a4146',n=None,up=None,k=1.,ch='5'):
    n=A(n if n is not None else (0,1,0),float);up=A(up if up is not None else RY(yaw)@A([0,0,-1.]),float);X,U,N=frame(n,up);a=A(at,float);b=flat(c,.5);P=lambda x,y,z:a+(X*x+U*y+N*z)*k;slab(s,P(0,0,.014),n,up,.056*k,.105*k,.028*k,b,r=.010*k,bevel=.004*k);tube(s,[P(-.017,.05,.014),P(-.017,.075,.014),P(-.017,.135,.014)],np.array([.0062,.0058,.0042])*k,flat('#1d2124',.6),16);tube(s,[P(.016,.05,.014),P(.016,.064,.014)],.0068*k,flat('#1d2124',.5),16)
    slab(s,P(0,.022,.0285),n,up,.036*k,.022*k,.001,flat('#a9c9a0',.2),r=.002*k,facemat=picmat(art('wt'+ch,240,146,lambda d,q,I:(d.rectangle([0,0,I.width,I.height],fill='#a9c9a0'),ctext(d,120,74,'CH '+ch,64,'#17261a',q))),.2,.5,.4));[slab(s,P(0,-.018-i*.007,.0285),n,up,.034*k,.0026*k,.001,flat('#111',.8),r=.0012*k) for i in range(4)];[slab(s,P(x,.001,.0285),n,up,.010*k,.006*k,.002,flat(cc,.4),r=.002*k) for x,cc in((-.013,'#8f9599'),(0,'#c9562a'),(.013,'#8f9599'))]
@pic('wt2@lg-radio')
def _(s,L): desk(s,(.03,.28,.30),(.0,.01,.0),46,'#8fa3a0');walkie(s,(-.055,0,.0),10);walkie(s,(.055,0,.01),-12,'#c9562a');L.tag((52,122),'1 to 3 km',12)
@pic('chan@lg-radio')
def _(s,L): desk(s,(.04,.30,.36),(.0,.01,.0),44,'#8fa3a0');walkie(s,(-.10,0,.0),10);s.model('wall_clock',(.10,.02,-.02),0,tilt=-90,size=.17);L.tag((54,124),'Channel 5',12);L.tag((150,124),'On the hour',11.5)
@pic('over@lg-radio',sub=1)
def _(s,L):
    s.cam((.42,1.56,.72),(.02,1.46,-.36),46);living(s,1,win=-.9,sofa=False,tab=False,plant=False,pic=False);p=grown(s,'zara',face=('talk',)).stand((0,0,-.42),18);m=p.lm('mouth');F=flatdir(18);rt=np.cross(F,UPV);c=m+F*.075+rt*.045+A([0,-.085,0]);walkie(s,c+F*.012,0,'#3a4146',-F-rt*.5+A([0,.12,0]),A([0,1,0])+F*.35+rt*.25,ch='5');p.hand('R',c+F*.030-UPV*.015+np.cross(F,UPV)*.0,nrm(A([0,.9,0])-np.cross(F,UPV)*.35),nrm(-F-np.cross(F,UPV)*.35),None,'grip',palmk=.80);p.go();p.dress();L.say((150,24),'Over.',m+A([.05,.01,0]),13)
@pic('hill@lg-radio')
def _(s,L):
    s.cam((.60,.95,3.1),(.02,1.38,-.4),38);s.sky('kloppenheim_06_puresky' if 'kloppenheim_06_puresky' in IDX else 'kloofendal_48d_partly_cloudy_puresky',1.,rot=40,res='2k');s.sun((-2,2.4,2.2),2.8);n=70;X,Z=np.meshgrid(np.linspace(-7,7,n),np.linspace(-7,2.2,n));Y=.55*np.exp(-((X/2.4)**2+((Z+.4)/2.2)**2))-.55*0;V=np.stack([X,Y,Z],-1).reshape(-1,3);i=np.arange(n*n).reshape(n,n);F=np.stack([i[1:,:-1].ravel(),i[1:,1:].ravel(),i[:-1,1:].ravel(),i[:-1,:-1].ravel()],1);s.mesh(V,F,scanned('leafy_grass',2.),np.stack([X.ravel()/2,Z.ravel()/2],1),F);turfon(s,lambda x,z:.55*np.exp(-((x/2.4)**2+((z+.4)/2.2)**2)),-2.6,2.6,-2.4,1.7,90000)
    h=grown(s,'joy',face=('talk',)).stand((-.05,.53,-.40),38);m=h.lm('mouth');f=flatdir(38);c=m+f*.085+A([0,-.04,0]);walkie(s,c,0,'#c9562a',-f,A([0,1,0]));h.hand('R',c+f*.030,nrm(A([0,.9,0])),nrm(-f),None,'grip',palmk=.80);h.go();h.dress(floor=None);L.tag((52,20),'Twice as far',12)
def turfon(s,hf,x0,x1,z0,z1,n,c='#5a7a33',h=.06,seed=1):
    rs=np.random.RandomState(seed);x,z=rs.uniform(x0,x1,n),rs.uniform(z0,z1,n);L=rs.gamma(6,h/6,n);a=rs.uniform(0,6.28,n);b=rs.uniform(.15,.75,n);t=np.linspace(0,1,5)[None,:];y=hf(x,z);P=np.stack([x[:,None]+np.cos(a)[:,None]*L[:,None]*b[:,None]*t**2,y[:,None]+L[:,None]*(t-.25*b[:,None]*t**2),z[:,None]+np.sin(a)[:,None]*L[:,None]*b[:,None]*t**2],2);m=Mat('grass');q=m.N('ShaderNodeHairInfo');cc=lin(hx(c));m.L(m.mix(tuple(cc*.55),tuple(np.minimum(cc*A([2.0,1.7,1.3]),1)),q.outputs['Random'],'MIX'),m.I['Base Color']);m.I['Roughness'].default_value=.5;strands(s,P,.0019,.0004,m.m)
@pic('note@lg-radio','note@sk-leave')
def _(s,L):
    desk(s,(.05,.32,.44),(.0,.03,.0),44,'#a9957c','WoodFloor034');paper(s,(-.06,.002,.03),.17,.20,6,['Mon 9 June, 8 am','All 5 of us','To Ranscombe Farm','By the A228'],'leaven',fs=30);bigjar(s,(.13,0,-.04),0.0001,cloth_=False) if 0 else tubb(s,(.14,0,-.05),'Notes',.15,.10);biro(s,(.045,.005,.12),(-.8,0,-.3))
# ---- planning and pests
@pic('gap@lg-winter')
def _(s,L):
    desk(s,(.05,.34,.50),(.0,.03,.0),42,'#a9957c',win=-.6);[slab(s,(x,.0012+.001*i,.03+.01*i),(0,1,0),RY(yw)@A([0,0,-1.]),.115,.10,.001,flat('#fbfaf6'),r=.003,facemat=picmat(art('gap'+t,280,244,lambda d,q,I,t=t:(d.rectangle([0,0,I.width,I.height],fill='#fbfaf6'),d.rectangle([0,0,I.width,74*q],fill='#b5452f'),ctext(d,140,38,t,48,'#fff',q),[d.line([(24*q,(110+k*28)*q),(256*q,(110+k*28)*q)],fill='#c3ccd2',width=2*q) for k in range(5)])),.6)) for i,(x,t,yw) in enumerate(((-.15,'MAR',7),(-.01,'APR',-4),(.13,'MAY',5)))];[carrot(s,(-.12+i*.05,.0,-.10),-150+14*i,.16,.016,False,i) for i in range(2)];jarj(s,(.12,0,-.11),'#a8621e','Chutney');L.tag((100,124),'The hungry gap',11.5)
@pic('hole@lg-pest')
def _(s,L):
    s.cam((.10,.26,.52),(.0,.10,-.20),46);s.sky('greenwich_park_02',.9,rot=60,res='2k');s.sun((-1.4,2.2,2.2),2.4);s.floor(scanned('patio_tiles',1.4),size=20);s.wall(scanned('brick_wall_001',1.2),-3,3,-.24,2);lathe_to(s,[(0,.001),(.045,.001),(.052,.0004)],A([-.01,.115,-.2395]),A([0,0,1.]),flat('#0c0806',.95));rs=np.random.RandomState(1);P=[];n=1500
    for _ in range(n): a=rs.uniform(0,6.28);r=.040*math.sqrt(rs.rand());c=A([-.01+math.cos(a)*r,.115+math.sin(a)*r,-.232+rs.uniform(0,.016)*(1-(r/.045)**2)]);t0=rs.uniform(0,6.28);k=rs.uniform(.006,.014);v=nrm(rs.normal(size=3));w=nrm(np.cross(v,rs.normal(size=3)));P.append([c+(v*math.cos(t0+t)+w*math.sin(t0+t))*k for t in np.linspace(0,3.6,9)])
    strands(s,A(P),.00055,.00055,flat('#a9afb3',.3,metal=1));s.model('street_rat' if 0 else 'trowel_01',(.22,.012,-.08),40,size=.24);L.tag((150,20),'Over 6 mm? Block it',10.5)
@pic('bin@lg-pest')
def _(s,L):
    s.cam((.35,.95,1.55),(.02,.34,-.25),42);s.sky('greenwich_park_02',.9,rot=60,res='2k');s.sun((-1.4,2.2,2.2),2.2);s.floor(scanned('patio_tiles',1.6),size=20);s.wall(scanned('brick_wall_001',1.5),-5,5,-.85,2.6);m=scanned('metal_plate' if 'metal_plate' in IDX else 'brushed_concrete',.6,box=True) if 0 else flat('#9aa3a8',.34,metal=1);R=.23;pr=[(0,0),(R*.86,0),(R*.88,.01)]+[(R*(.88+.12*i/22)+(.004 if i%2 else 0),.02+.56*i/22) for i in range(23)]+[(R*1.03,.585),(R*1.03,.60),(R*.98,.60)];lathe(s,pr,(-.08,0,-.35),m,96);lathe(s,[(R*1.07,.585),(R*1.08,.60),(R*1.0,.62),(R*.4,.66),(0,.67)],(-.08,0,-.35),m,96);tube(s,curve([(-.13,.655,-.35),(-.12,.70,-.35),(-.04,.70,-.35),(-.03,.655,-.35)],20),.008,m,12);[tube(s,curve([(-.08+q*R*1.0,.40,-.35),(-.08+q*(R+.045),.41,-.35),(-.08+q*(R+.045),.47,-.35),(-.08+q*R*1.0,.48,-.35)],20),.006,m,10) for q in(-1,1)];s.model('wooden_broom',(.44,0,-.72),0,size=1.25,tilt=-8);s.model('dustpan',(.38,0,-.20),-30,size=.32);L.tag((52,122),'Every night',12)
# ---- a death
@pic('check@lg-loss')
def _(s,L):
    s.cam((.35,1.15,.55),(-.42,.62,-.72),44);living(s,1,win=1.05,back=-1.75,sofa=False,tab=False,plant=False,pic=False,fill=.8);bed(s,(-.10,0,-.75),1.95,.95,.46);p=grown(s,'pat',face=('closed',)).lie((-.98,0,-.75),0,-8,floor=.460,drop=True,hd=.085);pillow(s,(-.90,.455,-.75),(.42,.64),.13,'#e9e4d8');h=grown(s,'mei',face=('down',('worry',.4))).stand((-.42,0,-1.36),-8,lean=34,head=(0,10,0));T={'L':p.lm('chest')+A([.05,.05,0])};bring(h,T,.95,.35);h.hand('L',T['L'],None,-UPV,None,'flat');h.go();p.dress(floor=None);blanket(s,p,(.28,.86,-.73),(1.35,1.25),'#a8b7a0',0,floor=.475);h.dress(floor=None);L.tag((152,122),'1 minute',12)
@pic('sit@lg-loss')
def _(s,L):
    s.cam((.05,1.20,1.55),(.0,.76,-.60),40);living(s,2,win=1.35,back=-1.75,sofa=False,tab=False,plant=False,pic=False,fill=.8);s.model('sofa_02',(0,0,-.95),0);a=grown(s,'ann',face=('down',('worry',.6))).sit((-.20,.42,-.72),10,lean=8,head=(0,18,-6));b=grown(s,'joy',face=('down',)).sit((.30,.42,-.72),-16,lean=6,head=(-22,12,0));b.hand('R',a.lm('shL')+A([.0,.030,-.01]),A([-.9,.1,.45]),A([-.15,-1,.0]),A([.2,-.8,-.9]),'relax');b.go();a.dress(floor=None);b.dress(floor=None)
@pic('note@lg-loss')
def _(s,L): desk(s,(.05,.34,.44),(.0,.015,.0),44,'#c2a58d',win=-.6);paper(s,(-.04,.002,.02),.19,.24,5,['Full name','Date and time','Where','What happened','Who was there'],'lossn',fs=32);biro(s,(.085,.005,.09),(-.7,0,-.5));candle(s,(.16,0,-.08),.10)
def candle(s,at,h,r=.022,lit=True):
    a=A(at,float);lathe(s,[(0,0),(.045,0),(.048,.006),(.044,.010),(.028,.009),(0,.009)],a,flat('#c9a24a',.25,metal=1),64);lathe(s,[(0,.009),(r,.009),(r,h),(r*.9,h+.002),(r*.5,h-.003),(0,h-.004)],a,flat('#f6ecd2',.4,sss=.6,emit=.05),64);tube(s,[a+A([0,h-.004,0]),a+A([.001,h+.012,0])],.0010,flat('#1a1410',.9),8)
    if lit: t=np.linspace(0,1,24);tube(s,[a+A([.0008*math.sin(x*3),h+.008+.034*x,0]) for x in t],.0068*np.sin(np.pi*np.clip(t,0.02,1)**.62)**1.2+.0002,flat('#ffb54a',.5,emit=14),20);s.point(a+A([0,h+.024,0]),1.6,(1,.66,.30),.008)
@pic('sheet@lg-loss')
def _(s,L):
    desk(s,(.08,.42,.70),(.0,.06,.0),42,'#c2a58d',win=.6);[folded(s,(-.08,i*.050,-.02),(4,2)[i],.36,.27,.050,'#f3f1ea',2,seed=i) for i in range(2)]
    def f(d,q,I): d.rectangle([0,0,I.width,I.height],fill='#fbf8ef');ctext(d,150,58,'Name',42,'#22344a',q);d.line([(40*q,92*q),(260*q,92*q)],fill='#8a96a0',width=3*q);ctext(d,150,130,'Date',42,'#22344a',q);d.line([(40*q,164*q),(260*q,164*q)],fill='#8a96a0',width=3*q)
    slab(s,(.20,.002,.12),(0,1,0),RY(-12)@A([0,0,-1.]),.12,.080,.0012,flat('#fbf8ef'),r=.004,facemat=picmat(art('tagn',300,200,f),.7));s.box((.20,.018,-.08),(.12,.036,.16),flat('#dfe6e9',.5),rot=-14,bevel=.006);heap(s,(.20,.034,-.08),.040,.014,'#7fb3cf',5,flat('#7fb3cf',.5))
def photoframe(s,at,yaw,w=.135,h=.175,view='wildflower_field',lon=.30):
    """a standing frame with a photo of a summer field in it"""
    def ctx(d,q,I):
        import cv2
        g=fetch(view,lambda z:z.endswith('2k.hdr') or z.endswith('1k.hdr'));g=next((z for z in g if '2k' in z),g[0]);a_=cv2.imread(g,-1)[:,:,:3][:,:,::-1];H_,W_=a_.shape[:2];ch=int(H_*.34);cw=int(ch*w/h);y0=int(H_*.36);x0=int(W_*lon);c_=a_[y0:y0+ch,x0:x0+cw];c_=c_/np.percentile(c_,88);c_=(np.clip(c_/(1+c_*.35)*1.25,0,1)**(1/2.2)*255).astype(np.uint8);I.paste(Image.fromarray(c_).resize(I.size,Image.LANCZOS),(0,0))
    from PIL import Image
    R=RY(yaw);n=nrm(R@A([0,.20,.98]));u=nrm(A([0,1.,0])-n*n[1]);wd=scanned('dark_wood',.4,tint='#4a3222') if 'dark_wood' in IDX else flat('#3a271a',.35,coat=.4);c=A(at)+u*(h/2+.018)
    slab(s,c-n*.006,n,u,w+.034,h+.034,.012,wd,r=.004,bevel=.003);slab(s,c+n*.0008,n,u,w,h,.0016,flat('#f4f0e6',.7),r=.001,facemat=picmat(art('ph_'+view,int(w*3600),int(h*3600),ctx),.30,coat=.6),inset=.010)
    slab(s,c-n*.045-u*.02,nrm(n*.2+R@A([1.,0,0])),u,.075,h*.8,.004,wd,r=.002)
@pic('candle@lg-loss')
def _(s,L): nightdesk(s,(.05,.26,.50),(.0,.075,.0),44,amb=.05,moon=5);candle(s,(-.09,0,.0),.12);candle(s,(-.16,0,-.07),.08);photoframe(s,(.085,0,-.05),-16);v=flat('#7a8a5a',.5,sss=.2);[leaf(s,A([.02+.02*i,.004,.10]),RY(-20+22*i)@A([1.,.25,0]),.07,.022,v,.4,.03,i) for i in range(4)]
@pic('t72@lg-goat')
def _(s,L):
    s.cam((.05,1.36,.02),(.0,.95,-.60),46);living(s,5,back=-1.0,sofa=False,win=None,tab=False,plant=False,pic=False);s.model('electric_stove',(.10,0,-.66),0);c=A([-.02,.868,-.52]);pan(s,c,.115,.10,'#c4c9cc');lathe(s,[(0,.076),(.1125,.076)],c,flat('#fbf8ee',.18,sss=.4,coat=.5),96);thermo(s,c+A([.085,.150,.045]),nrm(A([.0,.55,.85])),nrm(A([.75,.62,-.1])),'72.0',1.7);steam(s,c+A([0,.09,0]),.28,.09,.14);L.tag((52,20),'72°C, 15 seconds',11)
@pic('licF@lg-fish')
def _(s,L):
    desk(s,(.04,.28,.36),(.0,.01,.0),44,'#8fa3a0')
    def f(d,q,I): d.rectangle([0,0,I.width,I.height],fill='#e6f0ea');d.rectangle([0,0,I.width,70*q],fill='#187253');ctext(d,24,36,'Rod licence',36,'#fff',q,'lm');[ctext(d,24,110+i*40,t,25,'#22344a',q,'lm') for i,t in enumerate(('Sam Hill','Trout and coarse','12 months'))];P=[(300+math.cos(t)*62,150+math.sin(t)*30) for t in np.linspace(.35,5.93,30)];d.polygon([(x*q,y*q) for x,y in P]+[(395*q,115*q),(380*q,150*q),(395*q,185*q)],fill='#5f9a8a');d.ellipse([250*q,136*q,262*q,148*q],fill='#17324a')
    slab(s,(-.06,.0014,.02),(0,1,0),RY(8)@A([0,0,-1.]),.17,.095,.0012,flat('#e6f0ea',.4,coat=.3),r=.006,facemat=picmat(art('rodl',430,240,f),.4,0,.3));reel(s,(.12,0,-.02),20)
def reel(s,at,yaw):
    a=A(at,float);m=flat('#23282c',.35,metal=.6);R=RY(yaw);lathe(s,[(0,0),(.030,0),(.032,.003),(.032,.006),(.020,.008),(.020,.024),(.032,.026),(.032,.029),(.010,.031),(0,.031)],a+A([0,.012,0]),m,64);lathe(s,[(.0205,.0085)]+[(.0285+(.0004 if i%2 else 0),.009+.0145*i/20) for i in range(21)]+[(.0205,.0238)],a+A([0,.012,0]),flat('#c9e0d6',.25,coat=.4),64);tube(s,[a+R@A([0,.044,0]),a+R@A([.022,.047,0]),a+R@A([.030,.048,0])],.0026,m,10);lathe(s,[(0,0),(.006,0),(.007,.012),(0,.014)],a+R@A([.030,.048,0]),flat('#e9e4d8',.4),24)
@pic('hook@lg-fish')
def _(s,L):
    desk(s,(.02,.20,.24),(.0,.012,.0),48,'#8fa3a0');reel(s,(-.10,0,-.04),30);st=flat('#c9cdd0',.15,metal=1);o=A([.045,.0012,.035]);hk=[o+A([0,0,-.022]),o,o+A([.001,0,.006]),o+A([.006,0,.010]),o+A([.011,0,.006]),o+A([.0115,0,-.001])];tube(s,curve(hk,40),np.concatenate([np.full(34,.0008),np.linspace(.0008,.0001,6)]),st,10);tube(s,[o+A([math.cos(t)*.0018,0,-.0238+math.sin(t)*.0018]) for t in np.linspace(0,6.28,20)],.0006,st,8);fl=A([.0,.009,-.020]);tube(s,[fl+A([x,0,x*.35]) for x in np.linspace(-.030,.030,24)],.0088*np.sin(np.linspace(.12,3.02,24))**.6,flat('#c9302a',.3,coat=.5),20);tube(s,[fl+A([x,0,x*.35]) for x in np.linspace(.0,.030,14)],.0090*np.sin(np.linspace(1.57,3.02,14))**.6,flat('#f4f4f1',.3,coat=.5),20);tube(s,[fl+A([x,0,x*.35]) for x in(-.045,.045)],.0012,flat('#3a2418',.5),8);tube(s,curve([A([-.075,.02,-.035]),A([-.06,.001,-.005]),A([-.045,.001,-.033]),fl+A([-.045,-.006,-.016]),fl+A([.045,-.007,.016]),A([.055,.001,.0]),A([.05,.001,.012]),o+A([0,0,-.0245])],80),.00035,flat('#a9c4c9',.2),6)
    for i,(x,z) in enumerate(((.085,-.03),(.10,-.012))): ball(s,(x,.0035,z),.0036,flat('#6f767a',.4,metal=1),n=12)
@pic('quick@lg-fish')
def _(s,L): garden(s,(.10,.52,.62),(.0,.03,.0),44);turf(s,-1.4,1.4,-1.8,.6,46000,'#5a7a33',.05,avoid=lambda x,z:(abs(x)<.34)&(abs(z)<.17));s.box((0,.012,0),(.62,.024,.28),scanned('WoodFloor034',.5),bevel=.004);t=np.linspace(0,1,40);r=np.interp(t,[0,.05,.45,.52,.56,.95,1],[.008,.014,.012,.0125,.019,.021,.012]);tube(s,[A([-.16+.32*x,.046,.02+.06*x]) for x in t],r,scanned('WoodFloor040',.25,box=True),28);tube(s,curve([(-.16,.046,.02),(-.21,.03,.03),(-.22,.026,.07),(-.17,.026,.075),(-.155,.044,.022)],30),.0022,flat('#3a2418',.6),8);L.tag((150,122),'One firm blow',11)
