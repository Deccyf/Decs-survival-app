# people and places for the pages, the emergency steps and the game
import folk
from zz1 import *
from ex2 import lathe_to_
from sk1 import bigmap,spot
from sk2 import outdoor_sit
from core3 import bust
from lg1 import soil
from lg1 import carton
from lg1 import log,barkm,endgrain,garden
from ex1 import soilm,flames
def housef(s,lit=None,hole=None):
    """the brick house from the front. lit: how bright each of its five windows is"""
    br=scanned('brick_wall_001',1.5);W,H,D=5.6,4.2,4.2;z=-1.0;ho=[(-1.55,1.35,1.2,1.15),(1.55,1.35,1.2,1.15),(-1.55,3.05,1.2,1.05),(0,3.05,.85,1.05),(1.55,3.05,1.2,1.05)];dk=[flat('#0c1014',.08,coat=1.)]*5 if lit is None else [flat('#ffcf80',.3,emit=lit[k]) if lit[k] else flat('#0c1014',.08,coat=1.) for k in range(5)]
    if hole is None: s.mesh([[-W/2,0,z],[W/2,0,z],[W/2,H,z],[-W/2,H,z]],[[0,1,2,3]],br,[[0,0],[W/1.5,0],[W/1.5,H/1.5],[0,H/1.5]],[[0,1,2,3]],smooth=False)
    else:
        hx0,hy0,hw,hh=ho[hole];xs=[-W/2,hx0-hw/2,hx0+hw/2,W/2];ys=[0,hy0-hh/2,hy0+hh/2,H]
        for a in range(3):
            for b in range(3):
                if (a,b)==(1,1): continue
                s.mesh([[xs[a],ys[b],z],[xs[a+1],ys[b],z],[xs[a+1],ys[b+1],z],[xs[a],ys[b+1],z]],[[0,1,2,3]],br,[[(xs[a]+W/2)/1.5,ys[b]/1.5],[(xs[a+1]+W/2)/1.5,ys[b]/1.5],[(xs[a+1]+W/2)/1.5,ys[b+1]/1.5],[(xs[a]+W/2)/1.5,ys[b+1]/1.5]],[[0,1,2,3]],smooth=False)
        rm=flat('#e3c38f',.8);s.box((hx0,hy0,z-1.3),(2.6,2.4,.05),rm);s.box((hx0,hy0+1.2,z-.65),(2.6,.05,1.3),rm);s.box((hx0,hy0-1.2,z-.65),(2.6,.05,1.3),rm)
    s.mesh([[W/2,0,z],[W/2,0,z-D],[W/2,H,z-D],[W/2,H,z],[W/2,H+1.5,z-D/2]],[[0,1,2,3],[3,2,4,4]],br,[[0,0],[D/1.5,0],[D/1.5,H/1.5],[0,H/1.5],[D/3,(H+1.5)/1.5]],[[0,1,2,3],[3,2,4,4]],smooth=False);wh=flat('#f1efea',.35,coat=.2);st=flat('#cfc8b8',.8)
    for hi_,(x,y,w,h) in enumerate(ho): hi_!=hole and s.box((x,y,z+.005),(w,h,.02),dk[hi_],bevel=0);[s.box(c,q,wh,bevel=.006) for c,q in(((x-w/2,y,z+.03),(.07,h+.07,.07)),((x+w/2,y,z+.03),(.07,h+.07,.07)),((x,y+h/2,z+.03),(w+.07,.07,.07)),((x,y-h/2,z+.03),(w+.07,.07,.07)),((x,y,z+.03),(.05,h,.06)),((x,y+h*.18,z+.03),(w,.045,.055)))[:4 if hi_==hole else 6]];s.box((x,y-h/2-.08,z+.07),(w+.24,.08,.18),st);s.box((x,y+h/2+.12,z+.02),(w+.20,.16,.06),st);[curtain(s,x+q*w*.40,y-h/2,y+h/2,z-.0+.004,.16,'#d8cfbd',int(x*3+q)) for q in()]
    s.box((0,1.05,z+.03),(1.0,2.1,.06),wh);s.box((0,1.03,z+.07),(.86,2.0,.05),flat('#2f5a50',.32,coat=.4),bevel=.008);[s.box((q*.20,yy,z+.10),(.28,hh,.012),flat('#2f5a50',.32,coat=.4),bevel=.006) for q in(-1,1) for yy,hh in((.55,.62),(1.42,.72))];lathe_to_(s,(.33,1.05,z+.10));s.box((0,.07,z+.35),(1.5,.14,.7),st);s.box((0,2.32,z+.25),(1.5,.07,.55),wh)
    rt=scanned('clay_roof_tiles_02' if 'clay_roof_tiles_02' in IDX else 'clay_roof_tiles',1.6);o=.28;s.mesh([[-W/2-o,H-.12,z+o],[W/2+o,H-.12,z+o],[W/2+o,H+1.5,z-D/2],[-W/2-o,H+1.5,z-D/2]],[[0,1,2,3]],rt,[[0,0],[W/1.6,0],[W/1.6,1.7],[0,1.7]],[[0,1,2,3]],smooth=False,solid=.09);s.box((-1.6,H+1.75,z-D/2),(.7,1.1,.55),br);[lathe(s,[(.09,0),(.10,.02),(.085,.30),(.095,.32),(.075,.32),(.075,0)],(-1.6+q*.17,H+2.30,z-D/2),flat('#a8583f',.8)) for q in(-1,1)];tube(s,[(-W/2-.2,H-.12,z+o+.05),(W/2+.2,H-.12,z+o+.05)],.055,flat('#23282c',.4),16);tube(s,curve([(W/2-.2,H-.15,z+o+.05),(W/2-.2,H-.35,z+.10),(W/2-.2,H-.8,z+.08),(W/2-.2,.1,z+.08)],40),.035,flat('#23282c',.4),14);[s.model('shrub_02' if 'shrub_02' in IDX else 'potted_plant_04',(x,0,z+.55),40*x,size=1.1) for x in(-2.1,2.2)];s.model('planter_pot_clay',(.85,0,z+.75),0,size=.4)
def wtr(s,w,d,y,c=(.09,.12,.14),x=0,z=0,sc=3.4,b=.03,rough=.07):
    m=Mat('fw2');m.I['Base Color'].default_value=(*c,1);m.I['Roughness'].default_value=rough;m.L(m.bump(m.noise(sc,6,.58,m.co('Object',(1.,1.7,1.))),.6,b),m.I['Normal']);s.mesh([[x-w,y,z-d],[x+w,y,z-d],[x+w,y,z+d],[x-w,y,z+d]],[[3,2,1,0]],m.m,smooth=False)
def rain(s,n=700,seed=1,box=((-3,3),(0,4),(-1.5,3)),L=.20,r=.0011,k=.35):
    rs=np.random.RandomState(seed);m=flat('#dfe9f0',.1,alpha=k,emit=.25);P=np.stack([rs.uniform(*q,n) for q in box],1);d=nrm(A([.10,-1,.05]));import folk;t=np.linspace(0,1,3)[None,:,None];folk.strands(s,P[:,None]+d*L*rs.uniform(.6,1.4,n)[:,None,None]*t,r,r*.6,m)
@pic('whoA@')
def _(s,L): p=bust(s,4,'ann',(('smile',.45),),(.10,1.46,.62),(.0,1.43,-.35),50,6);p.go();p.dress()
@pic('whoC@')
def _(s,L):
    s.cam((.10,.93,.66),(.0,.86,-.35),50);living(s,1,win=.95,sofa=True,sofax=-1.2,tab=False,plant=False,pic=False);c=child(s,face=(('smile',.5),),h=1.02,age=.10,hc='#4a2f1c',skin='#e3b188',hair='bob').stand((0,0,-.35),8);c.rest_arm('L');c.rest_arm('R');c.go();c.dress()
@pic('whoB@',sub=2)
def _(s,L):
    s.cam((-.10,.66,.36),(-.10,.06,-.01),44);living(s,3,sofa=False,tab=False,plant=False,pic=False,winlight=.7);s.mesh([[-.55,.014,-.34],[.45,.014,-.34],[.45,.014,.36],[-.55,.014,.36]],[[3,2,1,0]],scanned('terry_cloth',.35,tint='#8fb0c4'),smooth=False,solid=.018);b=babysup(baby(s,face=(('smile',.6),)),(-.30,0,-.02),0,.02,0);dressbaby(b)
@pic('rotaA@')
def _(s,L):
    s.cam((.05,1.36,1.18),(.0,1.30,-.90),44);living(s,1,back=-1.0,win=None,sofa=False,plant=False,tab=False,pic=False)
    def f(d,q,I):
        d.rectangle([0,0,I.width,I.height],fill='#fbfbf8');D=('Mon','Tue','Wed','Thu');J=('Cook','Water','Watch','Child care')
        for i,t in enumerate(D): ctext(d,270+i*180,56,t,46,'#17324a',q)
        for j,t in enumerate(J): ctext(d,24,150+j*112,t,32,'#17324a',q,'lm')
        for i in range(5): d.line([((180+i*180)*q,20*q),((180+i*180)*q,540*q)],fill='#c9d2d6',width=3*q)
        for j in range(5): d.line([(16*q,(94+j*112)*q),(884*q,(94+j*112)*q)],fill='#c9d2d6',width=3*q)
    W,H=1.02,.64;y=1.36;z=-.985;slab(s,(0,y,z+.012),(0,0,1),(0,1,0),W+.05,H+.05,.022,flat('#b9c0c4',.25,metal=.9),r=.012);slab(s,(0,y,z+.024),(0,0,1),(0,1,0),W,H,.006,flat('#fbfbf8',.18,coat=.6),r=.006,facemat=picmat(art('rota',900,565,f),.16,0,.7))
    N_=['Dan','Mei','Kai','Joy','Tom','Ann','Pat','Sam','Liv','Max','Eve','Raj'];C=['#c9302a','#d9a21e','#2a62a0','#3f8f4c','#d9782a','#6a5a9a'];k=0
    for j in range(4):
        for i in range(4):
            if (i,j)==(3,3): continue
            n=N_[k%12];c=C[(k*5)%6];X=(270+i*180-450)/900*W;Y=y+H/2-(150+j*112)/565*H;slab(s,(X,Y,z+.034),(0,0,1),(.03*math.sin(k*3),1,0),.148,.066,.010,flat(c,.3,coat=.5),r=.014,facemat=picmat(art('mg'+n+c[1:],300,134,lambda d,q,I:(d.rectangle([0,0,I.width,I.height],fill=c),ctext(d,150,66,n,64,'#fff',q))),.3,0,.5));k+=1
    s.box((0,y-H/2-.045,z+.05),(.5,.016,.08),flat('#b9c0c4',.3,metal=.9));[tube(s,[(x,y-H/2-.026,z+.06),(x+.12,y-H/2-.026,z+.065)],.0085,flat(c,.35),14) for x,c in((-.2,'#c9302a'),(-.03,'#17324a'))]
@pic('quizA@')
def _(s,L):
    def scr(d,q,I):
        d.rectangle([0,0,I.width,I.height],fill='#f6f4ee');d.rounded_rectangle([24*q,60*q,336*q,230*q],22*q,fill='#17324a');ctext(d,180,120,'Burned hand.',38,'#fff',q);ctext(d,180,172,'What first?',38,'#fff',q)
        for i,(t,on) in enumerate((('Butter',0),('Cool water',1),('A plaster',0))): y=290+i*132;d.rounded_rectangle([24*q,y*q,336*q,(y+108)*q],24*q,fill='#187253' if on else '#fff',outline='#187253' if on else '#c3ccd0',width=4*q);ctext(d,180,y+54,t,38,'#fff' if on else '#17324a',q)
    pov(s,'amir',scr,L,'',screen=art('quizs',360,740,scr)) if 0 else None
    s.cam((.02,.36,.30),(.0,.02,.0),46);studio(s,'#8d9a92','WoodFloor040',back=-.9);phone(s,(-.02,.012,.0),(.0,.99,.12),(.06,.12,-1),screen=art('quizs',360,740,scr));mug(s,(.17,0,-.15),'#c8553d',30);biro(s,(-.17,.006,.05),(.25,0,-1))
@pic('moonA@',spp=22)
def _(s,L):
    s.cam((2.0,1.35,6.4),(-.05,1.72,-1.2),36);s.sky('dikhololo_night',.9,rot=150,res='2k');s.sun((2.5,3.,2.2),.55,(.60,.74,1.),.7);s.area((4,4,6),(0,1.5,0),40,4,(.55,.68,1.));s.floor(scanned('patio_tiles',1.8),size=9,c=(0,1.2));turf(s,-7,7,.4,3.2,90000,'#3a4a2c',.07,avoid=lambda x,z:abs(x-.2)<.75);housef(s,(7,0,0,5,0));s.point((-1.55,1.2,-.5),14,(1,.70,.38),.2);p=grown(s,'dee',face=('focus',)).stand((1.05,0,1.75),-150,head=(16,0,0),step=.35);p.hand('R',p.lm('shR')+A([.04,-.26,-.34]),None,None,None,'grip');p.go();p.dress();g=p.at('finger2-1.R');torchlit(s,g+A([-.01,.0,-.05]),(-.45,-.18,-1),1.2);spot(s,g+A([-.03,0,-.13]),g+A([-.9,-.35,-2.]),170,36)
@pic('finder@')
def _(s,L):
    desk(s,(.04,.40,.30),(.0,.0,.0),46,'#8d9a92',win=.6);C=[('CPR','#b3261e'),('Bleeding','#b3261e'),('Burns','#b3261e'),('Choking','#b3261e'),('Water','#187253'),('Fire','#187253'),('Food','#187253'),('Warmth','#187253'),('Radio','#2a62a0'),('Map','#2a62a0'),('Tools','#2a62a0'),('Seeds','#2a62a0')];rs=np.random.RandomState(5)
    for i,(t,c) in enumerate(C):
        x,z=(i%4-1.5)*.125+rs.normal()*.002,(i//4-1)*.098+rs.normal()*.002;slab(s,(x,.0012,z),(0,1,0),(rs.normal()*.03,0,-1),.115,.086,.0014,flat('#fbfaf6',.45),r=.006,facemat=picmat(art('fd'+t,360,270,lambda d,q,I:(d.rectangle([0,0,I.width,I.height],fill='#fbfaf6'),d.rectangle([0,0,I.width,70*q],fill=c),ctext(d,180,166,t,62,c,q))),.45))
    c=A([-.015,.060,-.012]);n=nrm(A([-.10,1,.16]));R,U,N=frame(n,(0,0,-1));w=np.linspace(0,2*np.pi,90);r=.062;tube(s,[c+R*math.cos(q)*r+U*math.sin(q)*r for q in w],.0042,flat('#c9a24a',.18,metal=1),18);g=Mat('lens');g.I['Transmission Weight'].default_value=1.;g.I['IOR'].default_value=1.52;g.I['Roughness'].default_value=.0;pr=[(0,-.0090)]+[(r*q,-.0090+.0085*q*q) for q in(.2,.4,.6,.8,.97)]+[(r*q,.0090-.0085*q*q) for q in(.97,.8,.6,.4,.2)]+[(0,.0090)];lathe_to(s,pr,c,n,g.m,90)
    d=nrm(R*.72-U*.70);tube(s,[c+d*r,c+d*(r+.022)],.0050,flat('#c9a24a',.18,metal=1),16);tube(s,[c+d*(r+.02),c+d*(r+.03),c+d*(r+.10),c+d*(r+.15),c+d*(r+.158)],[.0075,.0092,.0098,.0105,.006],scanned('dark_wood',.2),24)
@pic('homesA@')
def _(s,L):
    desk(s,(.03,.50,.40),(.0,.0,.0),46,'#8d9a92',win=.6);bigmap(s,(0,.001,0),4,.62,.46);P=((-.06,.02),(.0,.05),(.21,-.01),(-.15,-.17),(-.10,.11));[mappin(s,A([x,.006,z]),'#c62a1c' if i==0 else '#2a62a0',2.0 if i==0 else 1.5) for i,(x,z) in enumerate(P)];str_=flat('#c62a1c',.8);[tube(s,curve([A([P[0][0],.026,P[0][1]]),(A([P[0][0],.016,P[0][1]])+A([x,.016,z]))/2,A([x,.024,z])],16),.0008,str_,6) for x,z in P[1:]];comp_(s)
def comp_(s): s.model('seadogs_compass',(.24,0,.16),20,size=.09);biro(s,(-.24,.006,.15),(1,0,-.3))
@pic('askA@')
def _(s,L):
    s.cam((.55,1.42,2.2),(.12,1.18,-.4),40);outdoors(s,'epping_forest_01','forrest_ground_01',rot=40,strength=.95,sun=(-2,3,1.5));turf(s,-3.4,3.4,-3.6,1.6,130000,'#56702f',.06);p=grown(s,'mei',face=(('worry',.9),),top='#c98a3a').stand((-.15,0,-.35),24,head=(26,-4,6),step=.3);p.hand('R',p.head_at(A([-.62,7.9,.75]))+A([-.01,.01,.02]),None,None,None,'flat') if 0 else None;h=p.lm('brow');p.hand('L',h+A([.075,.030,.03]),nrm(A([-.75,.25,-.1])),nrm(A([-.2,-1,-.3])),nrm(A([1,-.2,.2])),'flat');p.rest_arm('R');p.go();p.dress()
@pic('jabA@')
def _(s,L):
    desk(s,(.06,.24,.60),(.0,.085,.0),46,'#7f9aa6',win=.75,dof=(0,.07,.0),fstop=5.6);jarj_(s,(-.17,0,.0),'#7a1f2a','Jam');tin(s,(-.035,0,.02),c='#2a62a0',txt='Use by',sub='14 May',yaw=-4);carton(s,(.075,0,-.01),'Oats','500 g','#d9782a',yaw=-10);lathe(s,[(0,0),(.022,0),(.023,.002),(.023,.055),(.012,.062),(.012,.070),(0,.070)],(.16,0,.05),flat('#f4f4f1',.2,coat=.5,sss=.2),48);lathe(s,[(.0145,.062),(.0145,.080),(.013,.082),(0,.082)],(.16,0,.05),flat('#2f8f7a',.35),36);cal(s,(.20,0,-.16),'May',14)
def jarj_(s,at,c,t):
    from sk1 import jarj;jarj(s,at,c,t)
@pic('daysA@')
def _(s,L):
    s.cam((.03,1.30,.36),(.0,1.316,-.5),44);s.sky('small_empty_room_1',.35,rot=90);s.area((-1.1,2.2,.9),(0,1.3,-.5),26,.8,(1,.86,.66));s.area((1.6,1.6,1.),(0,1.3,-.5),10,1.2,(.84,.90,1));s.wall(scanned('Cork001',.35),-2,2,-.5,3.);rs=np.random.RandomState(2)
    for i,(t,ls,c,ok) in enumerate((('Hour 1',('Check','Call'),'#b3261e',1),('Day 1',('Meet','Water'),'#c9622a',1),('Week 1',('Stores','Rota'),'#c98a1e',0),('Month 1',('Dig','Sow'),'#3f8f4c',0),('Year 1',('Harvest','Save seed'),'#2a62a0',0),('Year 2',('Repair','Teach'),'#6a5a9a',0))):
        x,y=(i%3-1)*.215+rs.normal()*.003,1.32+(.095 if i<3 else -.105)+rs.normal()*.002;u=A([rs.normal()*.035,1,0])
        def f(d,q,I):
            d.rectangle([0,0,I.width,I.height],fill='#fbfaf4');d.rectangle([0,0,I.width,92*q],fill=c);ctext(d,180,48,t,56,'#fff',q)
            for j,w in enumerate(ls): Y=150+j*86;d.rounded_rectangle([34*q,(Y-24)*q,82*q,(Y+24)*q],8*q,fill='#187253' if ok else '#fff',outline='#187253',width=4*q);ok and d.line([(44*q,Y*q),(54*q,(Y+12)*q),(72*q,(Y-13)*q)],fill='#fff',width=7*q);ctext(d,102,Y,w,42,'#22344a',q,'lm')
        slab(s,(x,y,-.496),(0,.0,1),u,.196,.160,.0012,flat('#fbfaf4',.6),r=.003,facemat=picmat(art('dy'+t.replace(' ',''),360,294,f),.6));p=A([x,y+.070,-.492]);lathe_to(s,[(0,0),(.0045,0),(.005,.004),(.0035,.007),(.0035,.012),(.0065,.016),(.0065,.018),(0,.019)],p,A([0,0,1.]),flat('#c62a1c',.25,coat=.6),24)
@pic('seat@sk-leave')
def _(s,L):
    """a small child strapped into a car seat, seen through the open door"""
    s.cam((.16,1.10,1.22),(.0,.70,-.25),42);s.sky('residential_garden',.55,rot=60,res='2k');s.area((-1.2,1.7,1.3),(0,.6,-.2),46,1.2,(1,.92,.82));s.area((1.4,1.3,1.2),(0,.6,-.2),26,1.2,(.84,.90,1));cl=scanned('Fabric030' if 'Fabric030' in IDX else 'cotton_jersey',.25,tint='#3a4046');dk=flat('#23282c',.7)
    # the back seat of the car
    s.box((0,.14,-.20),(2.2,.30,.62),cl,bevel=.05);s.box((0,.62,-.58),(2.2,.80,.20),cl,bevel=.06);[s.box((x,1.12,-.60),(.28,.18,.10),cl,bevel=.04) for x in(-.62,.62)];s.box((0,.0,.35),(2.4,.04,.7),dk);s.box((0,1.62,-1.0),(3.,.9,.05),flat('#8fa3a8',.3)) if 0 else None
    for x in(-.40,.40): s.box((x,.60,-.505),(.012,.72,.03),dk)
    # the child seat: a shell with padded sides
    sh=flat('#2b3136',.45,coat=.2);pd=scanned('cotton_jersey',.16,tint='#a8432f',nst=.7);y0=.30
    s.box((0,y0+.05,-.18),(.44,.10,.44),sh,bevel=.035);s.box((0,y0+.115,-.17),(.36,.06,.40),pd,bevel=.028);s.box((0,y0+.42,-.44),(.42,.72,.09),sh,bevel=.04);s.box((0,y0+.42,-.40),(.30,.68,.07),pd,bevel=.032)
    for q in(-1,1): s.box((q*.215,y0+.20,-.20),(.075,.16,.38),pd,bevel=.034);s.box((q*.205,y0+.44,-.34),(.07,.34,.17),pd,bevel=.033,rot=q*8);s.box((q*.175,y0+.66,-.31),(.07,.22,.19),pd,bevel=.034,rot=q*10)
    c=child(s,face=(('smile',.6),),h=.92,age=.07,top='#e2ddcf',tr='#5b7f94',hc='#2a1a12',skin='#b57f56').sit((0,y0+.205,-.30),0,lean=-8,head=(6,8,0),legs='chair',knee=.02,apart=.05);[c.hand(q,c.lm('belly')+A([(.12 if q=='L' else -.12),-.045,.09]),None,nrm(A([0,-1,-.2])),None,'relax') for q in 'LR'];c.go();c.dress(floor=None)
    st=flat('#171b1e',.55);P=c.P[:NB];T=cKDTree(P)
    def web(pts,w=.034):
        C=curve(pts,26);V=[]
        for i,p in enumerate(C):
            t=nrm(C[min(i+1,25)]-C[max(i-1,0)]);z=max(p[2],P[(np.abs(P[:,0]-p[0])<.02)&(np.abs(P[:,1]-p[1])<.02)][:,2].max(initial=-9)+.017) if 1<i else p[2];o=nrm(np.cross(t,[0,0,1.]));V+=[A([p[0],p[1],z])-o*w/2,A([p[0],p[1],z])+o*w/2]
        s.mesh(V,[[2*i,2*i+1,2*i+3,2*i+2] for i in range(25)],st,solid=.002)
    b=c.lm('belly')+A([0,.02,.0]);ch=c.lm('chest')
    for q,sd in((1,'L'),(-1,'R')): sh_=c.at('upperarm01.'+sd);web([A([q*.075,sh_[1]+.075,-.38]),A([q*.072,sh_[1]+.045,sh_[2]+.02]),A([q*.060,ch[1],ch[2]+.02]),A([q*.018,b[1]-.01,b[2]+.02])]);web([A([q*.15,b[1]-.07,b[2]-.04]),A([q*.09,b[1]-.035,b[2]+.01]),A([q*.02,b[1]-.02,b[2]+.02])],.030)
    web([A([0,b[1]-.12,b[2]+.02]),A([0,b[1]-.08,b[2]+.03]),A([0,b[1]-.03,b[2]+.02])],.030);zf=b[2]+.040;slab(s,(0,b[1]-.018,zf),(0,.12,1),(0,1,0),.062,.075,.018,flat('#2b3136',.35,coat=.3),r=.014);slab(s,(0,b[1]-.026,zf+.010),(0,.12,1),(0,1,0),.030,.030,.006,flat('#c62a1c',.3,coat=.4),r=.006);slab(s,(0,ch[1]-.0,P[(np.abs(P[:,0])<.02)&(np.abs(P[:,1]-ch[1])<.02)][:,2].max()+.024),(0,0,1),(0,1,0),.13,.030,.010,flat('#2b3136',.35,coat=.3),r=.008) if 0 else None
@pic('z-more-camp@z',spp=26)
def _(s,L):
    s.cam((.9,1.25,3.5),(.05,.80,-.55),38);s.sky('dikhololo_night',1.,rot=150,res='2k');s.sun((2.5,3.,2.2),.45,(.60,.74,1.),.7);s.floor(scanned('forrest_ground_01',2.2),size=8);turf(s,-5,5,-4.5,2.2,130000,'#3a4a2c',.06,avoid=lambda x,z:x*x+z*z<.55);bm,em=barkm(),endgrain();rs=np.random.RandomState(3)
    [s.model('stone_01',(math.cos(a)*.40,0,math.sin(a)*.34),a*57,size=rs.uniform(.17,.23)) for a in np.linspace(0,6.28,12)[:-1]];[log(s,(math.cos(a)*.26,.03,math.sin(a)*.22),(math.cos(a)*-.03,.20,math.sin(a)*-.03),.032,(0,2,4)[i%3],i,bm,em) for i,a in enumerate(np.linspace(0,6.28,8)[:-1])];flames(s,(0,.05,0),.13,.46,30,2);s.point((0,.42,.05),30,(1,.50,.18),.12)
    s.model('dead_tree_trunk',(-.95,0,-.55),62,size=1.5) if 0 else log(s,(-1.35,.16,-.95),(-.62,.16,-1.15),.16,0,4,bm,em);log(s,(.62,.16,-1.10),(1.40,.16,-.80),.16,0,5,bm,em)
    a=grown(s,'dee',face=(('smile',.5),)).sit((-.95,.35,-.98),38,lean=12,head=(-8,4,0));b=grown(s,'liv',face=(('smile',.6),)).sit((.98,.35,-.92),-36,lean=10,head=(8,4,0))
    for p,k in((a,1),(b,-1)): [p.hand(q,(p.at('lowerleg01.'+q)+A([0,.075,.0])),None,-UPV,None,'relax') for q in 'LR'];p.go();p.dress()
    mug(s,(.35,0,.62),'#a8583f',120)
@pic('z-zombie@z',spp=24)
def _(s,L):
    """the joke card: a hand coming up out of a garden bed by moonlight"""
    s.cam((.16,.48,1.12),(-.02,.24,-.10),42);s.sky('dikhololo_night',1.,rot=150,res='2k');s.sun((1.6,2.2,-1.2),4.0,(.62,.76,1.),.6);s.area((-1.4,1.3,1.5),(0,.2,0),26,1.2,(.62,.78,.95));s.floor(scanned('forrest_ground_01',2.2),size=5);turf(s,-3.4,3.4,-3.4,1.2,110000,'#3f5230',.055,avoid=lambda x,z:(np.abs(x)<.44)&(np.abs(z+.12)<.42));soil(s,(0,.045,-.12),1.0,.95,soilm(),1,0,.030);s.box((0,.012,-.12),(.90,.02,.86),soilm());st=scanned('concrete_wall_003',.6,tint='#9aa09a')
    pr=[(-.19,0),(-.19,.36)]+[(-.19*math.cos(q),.36+.13*math.sin(q)) for q in np.linspace(0,np.pi,18)[1:-1]]+[(.19,.36),(.19,0)];n=len(pr);V=[[x-.42,y,-.62+z] for z in(.05,-.05) for x,y in pr];c=len(V);V+=[[-.42,.20,-.57],[-.42,.20,-.67]];F=[[i,i+1,n+i+1,n+i] for i in range(n-1)]+[[c,(i+1)%n,i,i] for i in range(n)]+[[c+1,n+i,n+(i+1)%n,n+(i+1)%n] for i in range(n)];s.mesh(V,F,st,smooth=False,bevel=.006);ctx=lambda d,q,I:(d.rectangle([0,0,I.width,I.height],fill='#8f958f'),ctext(d,130,60,'R.I.P.',70,'#4a504a',q));slab(s,(-.42,.30,-.566),(0,0,1),(0,1,0),.24,.115,.002,st,r=.004,facemat=picmat(art('rip',260,124,ctx),.9))
    p=grown(s,'tom',skin='#8fae86',top='#5a6672',gm='shirt').stand((.04,-1.80,-.12),0);W=A([.10,.235,-.04]);p.arm(p.G,'R',p.at('upperarm01.R'),W,A([-.4,-.6,-.6]),nrm(A([.05,1,.12])),nrm(A([.0,.1,1])));p.fingers(p.G,'R',(26,38,30,46),7,(8,-14,20));p.go();d=W-p.at('wrist.R');p.root=p.root+(W-p.at('wrist.R'));p.go();p.dress(floor=None,sim=False)
    rs=np.random.RandomState(4);m=soilm();[ball(s,(.02+math.cos(a)*r*1.5,.060+rs.uniform(0,.012),-.04+math.sin(a)*r*1.4),k,m,(1.2,.8,1),10) for a,r,k in zip(rs.uniform(0,6.28,46),rs.uniform(.05,.16,46),rs.uniform(.008,.022,46))]
@pic('e-fetch@em')
def _(s,L):
    s.cam((.30,1.35,2.95),(.10,.72,-.15),36);living(s,1,sofax=-1.4,win=1.7);v=grown(s,'ann',face='closed').lie((-1.05,0,.05),0,8);h=grown(s,'dee',face=('talk','focus'));cpr(h,v);k=grown(s,'joy',face=('worry',)).stand((1.02,0,.15),62,lean=9,head=(-26,4,0),step=.75);k.hand('L',k.lm('shL')+A([.05,-.30,-.24]),None,None,None,'relax');k.hand('R',k.lm('shR')+A([.16,-.20,.20]),None,None,None,'relax');k.go();v.dress();h.dress();k.dress();L.say((60,22),'Get help!',h.lm('mouth')+A([.05,.02,0]),12)
def bathtub(s,x=0,z=-.45,L_=1.62,W=.74,H=.56,water=.42):
    en=flat('#f4f3ee',.12,coat=.8);n=96;a=np.linspace(0,2*np.pi,n,endpoint=False);se=lambda w,d,k=4.2:np.stack([np.sign(np.cos(a))*np.abs(np.cos(a))**(2/k)*w/2,np.sign(np.sin(a))*np.abs(np.sin(a))**(2/k)*d/2],1);R=[(L_*.86,W*.84,0.02),(L_*.90,W*.88,.05),(L_*.97,W*.95,H*.7),(L_*1.0,W*.99,H-.02),(L_*1.02,W*1.02,H),(L_*1.0,W*1.0,H+.008),(L_*.94,W*.90,H),(L_*.90,W*.85,H-.05),(L_*.84,W*.78,H*.4),(L_*.78,W*.70,.12),(L_*.60,W*.50,.09)];V=[]
    for w,d,y in R: q=se(w,d);V+=[[x+p[0],y,z+p[1]] for p in q]
    i=np.arange(n);F=[np.stack([k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i],1) for k in range(len(R)-1)];c=len(V);V.append([x,.088,z]);F.append(np.stack([(len(R)-1)*n+i,(len(R)-1)*n+(i+1)%n,0*i+c,0*i+c],1));s.mesh(V,np.concatenate(F),en,sub=1)
    q=se(L_*.885,W*.83);V=[[x+p[0],water,z+p[1]] for p in q]+[[x,water,z]];wm=filmmat(.05,'#a9d3df');s.mesh(V,np.stack([i,(i+1)%n,0*i+n,0*i+n],1),wm,smooth=False)
@pic('e-tub@em')
def _(s,L):
    s.cam((.02,1.50,1.02),(-.42,.50,-.42),40);s.sky('small_empty_room_1',.45,rot=90);s.floor(scanned('floor_tiles_06' if 'floor_tiles_06' in IDX else 'patio_tiles',1.1,tint='#c9d2d2'));tl=scanned('blue_floor_tiles_01' if 'blue_floor_tiles_01' in IDX else 'patio_tiles',.8,tint='#cfe0e2');s.wall(tl,-5,5,-.92,3.);s.area((1.6,2.3,1.6),(0,.5,-.4),46,1.4,(1,.95,.86));s.area((-1.8,2.0,1.4),(0,.5,-.4),30,1.6,(.84,.92,1));bathtub(s)
    v=grown(s,'tom',face=('closed',),flush=.7,wet=1).sit((.0,.17,-.45),90,lean=-52,head=(0,22,0),legs='floor') if 0 else grown(s,'tom',face=(('worry',.5),('down',.6)),flush=.7).lie((-.72,0,-.45),0,-26,floor=.16,hd=.335,drop=True,arms=.05)
    h=grown(s,'joy',face=('down','focus'));c=v.head_at(A([0,8.2,.1]));T={'L':c+A([.05,-.095,-.075]),'R':c+A([.05,-.095,.075])};kneelto(h,(-1.16,0,-.45),90,T,(0,14,0),20,1.,.12);[h.hand(q,T[q],A([1,-.05,.15 if q=='L' else -.15]),A([0,1,-.25 if q=='R' else .25]),None,'hold') for q in 'LR'];h.go();v.dress(floor=None,shoes=False);h.dress();L.tag((140,18),'Hold their head up',11.5)
@pic('e-count@em',spp=24)
def _(s,L):
    s.cam((2.2,1.65,7.4),(.25,1.55,-.6),38);s.sky('evening_meadow',.45,rot=140,res='2k');s.sun((-2.6,1.4,2.4),2.2,(1,.62,.40),.9);s.area((3.,3.2,5.),(.8,1.,1.4),120,2.6,(.70,.80,1.));s.floor(scanned('patio_tiles',1.8),size=9,c=(0,1.2));turf(s,-7,7,.2,4.2,130000,'#4a5a30',.07,avoid=lambda x,z:abs(x+.3)<.7);housef(s,(0,0,.03,.02,0));[flames(s,(x,y-.45,-.84),.34,1.05,16,i,9) for i,(x,y) in enumerate(((-1.55,3.05),(0,3.05)))];s.point((-1.0,3.3,.3),110,(1,.48,.16),.4)
    P=[('dee',.62,1.65,-30),('liv',1.98,1.72,-150)];ps=[]
    a=grown(s,'dee',face=('worry','talk')).stand((.45,0,1.95),24,head=(10,6,0),step=.2);b=grown(s,'liv',face=('worry',)).stand((1.85,0,1.75),-24,head=(-12,8,0),step=.15);c1=child(s,face=('worry',),h=1.12,age=.10,top='#c98a3a',hc='#3a2418').stand((.98,0,2.20),12);c2=child(s,face=('worry',),h=.98,age=.08,top='#7fa9c4',hc='#6b4426',skin='#e3b188').stand((1.42,0,2.16),-10)
    g=c1.lm('crown')+A([-.02,.35,-.1]) if 0 else None;a.hand('L',c1.lm('shR')+A([-.0,.06,-.03]),None,-UPV,None,'relax');a.rest_arm('R');b.hand('R',c2.lm('shL')+A([.0,.06,-.03]),None,-UPV,None,'relax');b.rest_arm('L');[c.rest_arm(q) for c in(c1,c2) for q in 'LR'];[p.go() for p in(a,b,c1,c2)];[p.dress() for p in(a,b,c1,c2)]
    for i,p in enumerate((a,c1,c2,b)): q=s.px(p.head_at(A([0,8.9,.2])));L.tag((q[0],q[1]-9),str(i+1),12)
@pic('e-flash@em',spp=22)
def _(s,L):
    s.cam((.6,2.1,5.6),(-.62,2.15,-1.),38);s.sky('rural_asphalt_road' if 'rural_asphalt_road' in IDX else 'evening_meadow',.10,rot=100,res='2k');s.sun((2.5,3.,2.2),.35,(.60,.74,1.),1.2);s.area((4,5,6),(0,1.5,0),70,5,(.55,.68,.90));housef(s,None,2);wtr(s,14,9,.62,(.045,.055,.06),z=6.,sc=2.2,b=.06,rough=.10);z=-1.0
    p=grown(s,'amir',face=('talk','worry')).stand((-1.55,1.80,-1.34),10,lean=8);p.hand('R',p.lm('shR')+A([.10,-.02,.42]),A([.3,.1,1]),None,None,'grip');p.hand('L',A([-1.16,2.60,-.96]),None,-UPV,None,'relax');s.box((-1.55,3.05,-1.32),(1.15,1.0,.02),flat('#ffcf80',.4,emit=2.2)) if 0 else None;p.go();p.dress(floor=None);g=p.at('finger2-1.R');torchlit(s,g+A([.0,.0,.06]),(.35,-.05,1),1.3);s.point(tuple(g+A([.03,.02,.18])),30,(1,.92,.75),.05);s.point((-1.2,3.75,-1.9),70,(1,.74,.42),.1);rain(s,1500,2,((-4,4),(0,5.5),(-.6,5)),.26,.0016,.30)
