# survival skills: things rather than people
from acts import *
from core2 import paper,pillbox,blister,lathe_to,bench,blanket
from core4 import desk,steam,biro,bottle
from core3 import ray
def nightdesk(s,cam,to,lens=44,wall='#4a5568',top='WoodFloor040',back=-.9,amb=.05,moon=5):
    s.cam(cam,to,lens);s.sky('studio_small_03',amb,rot=200,tint=None);s.mesh([[-3,0,back-.6],[3,0,back-.6],[3,0,2.5],[-3,0,2.5]],[[3,2,1,0]],scanned(top,1.2),smooth=False);s.wall(scanned('beige_wall_001',1.8,tint=wall,nst=.4),-4,4,back-.6,3,y0=-1);s.area((1.4,1.6,.8),(0,.05,0),moon,.8,(.45,.62,1.))
def spot(s,pos,to,power=60,ang=38,blend=.5,c=(1,.93,.78),r=.01):
    l=bpy.data.lights.new('s','SPOT');l.energy=power;l.color=c;l.spot_size=math.radians(ang);l.spot_blend=blend;l.shadow_soft_size=r;o=bpy.data.objects.new('s',l);d=Vector(B(to))-Vector(B(pos));o.location=B(pos);o.rotation_mode='QUATERNION';o.rotation_quaternion=d.to_track_quat('-Z','Y');s.S.collection.objects.link(o)
def torchlit(s,at,d,k=1.,c='#c9302a',on=True):
    """a small torch, lit"""
    d=nrm(d);a=A(at,float);X,U,N=frame(d);L=lambda pr,m:lathe_to(s,[(r*k,h*k) for r,h in pr],a,d,m);L([(0,-.10),(.0125,-.10),(.0135,-.098),(.0135,-.010),(.0195,.012),(.0215,.016),(.0215,.036),(.0195,.036),(.0195,.030)],flat(c,.35,coat=.3));L([(.0195,.026),(.012,.012),(.004,.006),(0,.006)],flat('#e8ecee',.06,metal=1));L([(0,.030),(.0195,.030)],flat('#fffbe8',.1,emit=16 if on else .2));slab(s,a+U*.0140*k-N*.045*k,U,N,.010*k,.018*k,.004*k,flat('#22282c',.5),r=.004)
    if on: spot(s,a+d*.05*k,a+d*1.,42*k*k,44)
def tin(s,at,r=.037,h=.105,c='#b5452f',txt='Beans',yaw=0,band='#f3e6c8',sub=''):
    """a tin of food with a plain made-up label"""
    m=flat('#c4c9cc',.22,metal=1);lathe(s,[(0,.002),(r*.93,.002),(r*.95,0),(r,0),(r,.0035),(r*.975,.005)]+[(r*(.975-(.010 if i%2 else 0)),.006+(h-.012)*i/24) for i in range(25)]+[(r*.975,h-.005),(r,h-.0035),(r,h),(r*.95,h),(r*.93,h-.0035),(0,h-.0035)],at,m,80)
    def f(d,q,I): d.rectangle([0,0,I.width,I.height],fill=c);d.rounded_rectangle([I.width*.32,60*q,I.width*.68,I.height-50*q],14*q,fill=band);ctext(d,I.width/2/q,130,txt,46,'#22344a',q);sub and ctext(d,I.width/2/q,185,sub,26,'#22344a',q)
    w=np.linspace(0,2*np.pi,65);y0,y1=.013,h-.013;V=[[at[0]+math.sin(a+math.radians(yaw)-np.pi)*r*.986,at[1]+y,at[2]+math.cos(a+math.radians(yaw)-np.pi)*r*.986] for y in(y0,y1) for a in w];i=np.arange(64);F=np.stack([i,i+1,i+66,i+65],1);u=w/(2*np.pi);s.mesh(V,F,picmat(art('tin'+txt+c[1:]+sub.replace(' ',''),int(600*r/.037),int(240*h/.105),f),.42,0,.25),np.concatenate([np.stack([u,0*u],1),np.stack([u,0*u+1],1)]),F)
def scr_dial(big,top,sub,bg=('#10273a','#1f4c66')):
    def f(d,s,I):
        a,b=[tuple(int(q[i:i+2],16) for i in(1,3,5)) for q in bg]
        for y in range(I.height): d.line([(0,y),(I.width,y)],fill=tuple(int(p+(q-p)*y/I.height) for p,q in zip(a,b)))
        ctext(d,180,120,top,24,'#cfe0ea',s);ctext(d,180,215,big,96,'#fff',s);ctext(d,180,295,sub,24,'#cfe0ea',s)
        for r in range(3):
            for c in range(3): x,y=90+c*90,390+r*78;d.ellipse([(x-31)*s,(y-31)*s,(x+31)*s,(y+31)*s],fill='#2c5a75');ctext(d,x,y,str(r*3+c+1),28,'#fff',s)
        d.ellipse([(180-34)*s,(650-34)*s,(180+34)*s,(650+34)*s],fill='#2f9e5a')
    return f
def scr_msg(to,mine,theirs):
    def f(d,s,I):
        d.rectangle([0,0,I.width,I.height],fill='#eef2f4');d.rectangle([0,0,I.width,110*s],fill='#17324a');ctext(d,180,72,to,46,'#fff',s);y=160
        for t,m in((mine,1),(theirs,0)):
            for l in t: w=44+len(l)*19;x0=340-w if m else 20;d.rounded_rectangle([x0*s,y*s,(x0+w)*s,(y+58)*s],22*s,fill='#187253' if m else '#fff');ctext(d,x0+w/2,y+29,l,35,'#fff' if m else '#22344a',s);y+=68
            y+=24
        d.rounded_rectangle([18*s,670*s,342*s,718*s],24*s,fill='#fff',outline='#c3ccd2',width=2*s)
    return f
def scr_map(pin=True,lbl='Safe'):
    def f(d,s,I):
        d.rectangle([0,0,I.width,I.height],fill='#e6eadb');rs=np.random.RandomState(5)
        d.polygon([(0,430*s),(120*s,470*s),(230*s,440*s),(360*s,500*s),(360*s,560*s),(220*s,500*s),(110*s,530*s),(0,490*s)],fill='#9cc4d8');d.polygon([(20*s,40*s),(150*s,60*s),(130*s,210*s),(10*s,190*s)],fill='#bcd3a0');d.polygon([(230*s,560*s),(350*s,580*s),(340*s,730*s),(210*s,700*s)],fill='#bcd3a0')
        for P,c,w in(([(0,300),(120,320),(220,250),(360,230)],'#f3c76a',16),([(180,0),(200,140),(220,250),(180,400),(200,740)],'#fff',13),([(0,120),(200,140),(360,100)],'#fff',9),([(60,740),(100,600),(200,560),(360,620)],'#fff',9)): d.line([(x*s,y*s) for x,y in P],fill=c,width=w*s,joint='curve')
        if pin: x,y=220,250;d.ellipse([(x-46)*s,(y-46)*s,(x+46)*s,(y+46)*s],fill='#2a62a055');d.polygon([(x*s,y*s),((x-26)*s,(y-52)*s),((x+26)*s,(y-52)*s)],fill='#c62a1c');d.ellipse([(x-32)*s,(y-100)*s,(x+32)*s,(y-36)*s],fill='#c62a1c');d.ellipse([(x-12)*s,(y-80)*s,(x+12)*s,(y-56)*s],fill='#fff')
        d.rounded_rectangle([20*s,640*s,340*s,715*s],22*s,fill='#17324a');ctext(d,180,678,lbl,30,'#fff',s)
    return f
def scr_note(title,lines,ticks=True,bg='#f7f5ef'):
    def f(d,s,I):
        d.rectangle([0,0,I.width,I.height],fill=bg);ctext(d,28,80,title,34,'#17324a',s,'lm');y=160
        for l in lines: (d.rounded_rectangle([28*s,(y-16)*s,60*s,(y+16)*s],7*s,fill='#187253'),d.line([(36*s,y*s),(42*s,(y+8)*s),(53*s,(y-8)*s)],fill='#fff',width=5*s)) if ticks else None;ctext(d,78 if ticks else 28,y,l,26,'#22344a',s,'lm');y+=58
    return f
def ph(s,at,scr,name,yaw=.12,lift=.98): phone(s,at,(.0,lift,.18),(yaw,.18,-1),screen=art(name,360,740,scr));s.box((at[0]+.018,.007,at[2]-.075),(.05,.014,.012),flat('#22282c'))
CLOSE=((.04,.27,.36),(.0,.012,.0),44)
@pic('p105@sk-power')
def _(s,L): desk(s,(.05,.28,.40),(.0,.02,.0),44,'#8fa3a0');ph(s,(-.05,.012,.02),scr_dial('105','Power cut','Free to call'),'s105');s.model('small_plastic_torch',(.10,0,-.03),-40,size=.13)
@pic('text@sk-signal')
def _(s,L): desk(s,(.03,.21,.24),(.0,.012,.0),44,'#8fa3a0');ph(s,(-.0,.012,.012),scr_msg('999',['register'],['Reply YES','to finish','signing up']),'stext2',.10)
@pic('pin@sk-signal','pin@sk-leave')
def _(s,L): desk(s,(.05,.28,.38),(.0,.015,.0),44,'#a9b7bd');ph(s,(-.05,.012,.02),scr_map(True,'ME2 3AB, Strood'),'spin',.10);s.model('seadogs_compass',(.10,0,-.03),20,size=.10)
@pic('radio@sk-flood','radio@sk-fallout','radio@lg-radio')
def _(s,L): desk(s,(.06,.30,.72),(.0,.10,.0),44,'#8fa3a0',win=.75);s.model('boombox',(-.04,0,-.04),14,size=.42);mug(s,(.27,0,.04),'#a8583f',30);paper(s,(.20,.002,.16),.13,.17,-14,['92 to 95 FM','96.7 Kent'],'radn',fs=34)
@pic('torch@sk-power')
def _(s,L):
    nightdesk(s,(.10,.36,.62),(.0,.08,-.02),44,amb=.03,moon=3.5);torchlit(s,(-.10,.024,.05),(.72,.0,-.62),1.15);s.model('alarm_clock_01',(.17,0,-.18),-20,size=.14);s.model('book_encyclopedia_set_01',(-.24,0,-.28),20,size=.22) if 0 else None;tumbler(s,(-.02,0,-.22),.6)
@pic('hob@sk-power')
def _(s,L): s.cam((-.42,1.30,.95),(.02,.80,-.60),44);living(s,5,back=-1.0,sofa=False,win=.95,tab=False,plant=False,pic=False);s.model('electric_stove',(-.05,0,-.66),0);t=s.dims('electric_stove');s.model('pot_enamel_01',(-.18,t[2],-.62),30);L.tag((52,20),'All off',13)
@pic('fridge@sk-power')
def _(s,L):
    s.cam((.75,1.30,2.15),(.05,.95,-.62),40);living(s,0,back=-1.0,sofa=False,win=1.15,tab=False,plant=False,pic=False);w=flat('#eceeee',.22,coat=.6);x=-.15;s.box((x,.92,-.68),(.60,1.80,.60),w,bevel=.018)
    for y,h in((1.42,.76),(.52,.98)): s.box((x,y,-.352),(.592,h,.055),w,bevel=.014);tube(s,curve([(x+.235,y-(.17 if y>1 else -.38),-.325),(x+.235,y-(.16 if y>1 else -.37),-.285),(x+.235,y-(.0 if y>1 else -.24),-.283),(x+.235,y+(.10 if y>1 else .10),-.283),(x+.235,y+(.11 if y>1 else .11),-.325)],40),.009,flat('#c4c9cc',.2,metal=1),14)
    slab(s,(x-.08,1.50,-.322),(0,0,1),(.03,1,0),.13,.16,.0012,flat('#fbf8ef'),r=.002,facemat=picmat(art('fnote',260,320,lambda d,q,I:(d.rectangle([0,0,I.width,I.height],fill='#fbf8ef'),ctext(d,130,90,'Keep',52,'#22344a',q),ctext(d,130,160,'me',52,'#22344a',q),ctext(d,130,230,'shut',52,'#c62a1c',q))),.7));lathe_to(s,[(0,0),(.012,0),(.012,.006),(0,.006)],A([x-.08,1.565,-.321]),A([0,0,1.]),flat('#2a62a0',.3));L.tag((150,60),'Freezer 48 hours',10.5);L.tag((150,104),'Fridge 4 hours',10.5)
@pic('shower@sk-fallout')
def _(s,L):
    s.cam((.30,.72,.98),(.0,.16,-.10),42);living(s,3,sofa=False,win=None,tab=False,plant=False,pic=False);s.model('trashbag',(-.16,0,-.16),30,size=.48);folded(s,(.26,0,-.10),-14,.26,.20,.06,'#7f97ab',2);s.box((.24,.075,-.09),(.075,.030,.050),flat('#e7d9b0',.35,coat=.3,sss=.3),bevel=.010,rot=-20);L.tag((58,122),'Bagged',12)
def bigmap(s,at,yaw,w=.52,h=.38,pin=None,tilt=0):
    def f(d,q,I):
        scr_map(False)(d,q,I) if 0 else None;W,H=I.width/q,I.height/q;d.rectangle([0,0,I.width,I.height],fill='#eceadb');rs=np.random.RandomState(8)
        for i in range(9): x,y=rs.uniform(0,W),rs.uniform(0,H);r=rs.uniform(40,120);d.polygon([((x+math.cos(a)*r*rs.uniform(.7,1.2))*q,(y+math.sin(a)*r*rs.uniform(.7,1.2))*q) for a in np.linspace(0,6.28,11)[:-1]],fill='#c3d6a6')
        for i in range(8): y=H*(i+.5)/8;d.line([(x*q,(y+18*math.sin(x/90+i)+10*math.sin(x/37+i*2))*q) for x in range(0,int(W)+8,8)],fill='#d9c3a0',width=int(1.6*q))
        d.line([(x*q,(H*.62+30*math.sin(x/120)+14*math.sin(x/50))*q) for x in range(0,int(W)+8,8)],fill='#8fbcd6',width=13*q)
        for P,c,wd in(([(0,.30),(.3,.38),(.55,.30),(1,.42)],'#e8a93c',9),([(.42,0),(.45,.3),(.40,.62),(.52,1)],'#c65a4a',8),([(.7,0),(.66,.4),(.8,.7),(.78,1)],'#fff',7),([(0,.8),(.4,.75),(.8,.88),(1,.8)],'#fff',7)): d.line([(x*W*q,y*H*q) for x,y in P],fill='#8a7a60',width=(wd+3)*q,joint='curve');d.line([(x*W*q,y*H*q) for x,y in P],fill=c,width=wd*q,joint='curve')
        for x in range(1,6): d.line([(x*W/6*q,0),(x*W/6*q,I.height)],fill='#a9bccc',width=q)
        for y in range(1,5): d.line([(0,y*H/5*q),(I.width,y*H/5*q)],fill='#a9bccc',width=q)
        for x,y,t in((.43,.27,'Strood'),(.68,.36,'Rochester'),(.2,.72,'Cobham'),(.8,.80,'Wigmore')): ctext(d,x*W,y*H-18,t,17,'#33302a',q)
    n=(12,8);R=RY(yaw)@RX(tilt);V=[];U=[]
    for i in range(n[0]*4+1):
        for j in range(n[1]*4+1): u,v=i/(n[0]*4),j/(n[1]*4);z=.006*(1-abs(((u*4)%1)*2-1))+.004*(1-abs(((v*2)%1)*2-1));V.append(A(at)+R@A([(u-.5)*w,z+.001,(v-.5)*h]));U.append((u,1-v))
    m=n[1]*4+1;F=[[i*m+j,i*m+j+1,(i+1)*m+j+1,(i+1)*m+j] for i in range(n[0]*4) for j in range(n[1]*4)];s.mesh(V,F,picmat(art('bigmap',int(900),int(900*h/w),f),.6),U,F)
    P=lambda u,v:A(at)+R@A([(u-.5)*w,.008,(v-.5)*h]);return P
def mappin(s,p,c='#c62a1c',k=1.): tube(s,[p,p+A([.004,.026,.0])*k],.0007*k,flat('#c9cdd0',.2,metal=1),8);ball(s,p+A([.0045,.031,0])*k,.0065*k,flat(c,.25,coat=.5),n=14)
@pic('mapp@sk-leave')
def _(s,L): desk(s,(.06,.48,.56),(.0,.01,.0),42,'#a9b7bd');P=bigmap(s,(0,0,0),6);mappin(s,P(.42,.30),'#c62a1c',1.6);mappin(s,P(.79,.80),'#2a62a0',1.6);biro(s,(.02,.013,.17),(-.8,0,-.35));mug(s,(.33,0,-.16),'#546b78',30);L.tag((52,22),'Meet here',11);L.tag((150,120),'Backup',11)
@pic('compass@sk-map')
def _(s,L): desk(s,(.05,.26,.32),(.0,.015,.0),46,'#a9b7bd');bigmap(s,(0,0,0),0);comp(s,(.0,.011,.02),20,1.15)
def comp(s,at,yaw,k=1.,north=0):
    """a walker's compass: clear plate, turning ring, red needle to the north"""
    a=A(at,float);R=RY(yaw);slab(s,a+A([0,.0015,0])*k,(0,1,0),R@A([0,0,-1.]),.056*k,.105*k,.0026*k,flat('#eaf4f6',.05,trans=.92),r=.006*k);c=a+R@A([0,.0,.020])*k
    def f(d,q,I): d.ellipse([0,0,I.width,I.height],fill='#f7f7f3');[ctext(d,150+math.sin(math.radians(t))*112,150-math.cos(math.radians(t))*112,x,38 if len(x)==1 else 20,'#c62a1c' if x=='N' else '#17324a',q) for x,t in(('N',0),('E',90),('S',180),('W',270),('NE',45),('SE',135),('SW',225),('NW',315))];[d.line([((150+math.sin(math.radians(t))*b)*q,(150-math.cos(math.radians(t))*b)*q) for b in(134,146)],fill='#17324a',width=2*q) for t in range(0,360,10)]
    lathe(s,[(0,.003*k),(.026*k,.003*k),(.027*k,.004*k),(.027*k,.010*k),(.0245*k,.011*k),(.0238*k,.008*k),(0,.008*k)],c,flat('#22282c',.35),64);w=np.linspace(0,2*np.pi,49)[:-1];Rn=RY(north);V=[c+A([0,.0083,0])*k]+[c+Rn@A([math.sin(t)*.0236,.0083,-math.cos(t)*.0236])*k for t in w];U=[(.5,.5)]+[(.5+math.sin(t)*.5,.5+math.cos(t)*.5) for t in w];i=np.arange(48);s.mesh(V,np.stack([0*i,1+(i+1)%48,1+i,1+i],1),picmat(art('compf',300,300,f),.5),U,np.stack([0*i,1+(i+1)%48,1+i,1+i],1),smooth=False)
    for sg,cc in((1,'#d9281c'),(-1,'#f4f4f1')): s.mesh([c+Rn@A(q)*k for q in((-.0032,.0098,0),(.0032,.0098,0),(0,.0098,-.0165*sg))],[[0,1,2,2]] if sg>0 else [[1,0,2,2]],flat(cc,.3),smooth=False,solid=.0005)
    lathe(s,[(0,.0100*k),(.0018*k,.0100*k),(.0018*k,.0112*k),(0,.0112*k)],c,flat('#c9a24a',.2,metal=1));lathe(s,[(0,.0122*k),(.0245*k,.0122*k),(.0245*k,.0112*k)],c,filmmat(.02))
@pic('mapt@sk-map')
def _(s,L):
    s.cam((.02,.52,.46),(.0,.02,-.02),42);outdoors(s,'greenwich_park_02','forrest_ground_01',rot=40,strength=.9,sun=(-2,3,1));turf(s,-1.2,1.2,-1.6,.6,42000,'#5a7a33',.05,avoid=lambda x,z:(abs(x)<.30)&(abs(z)<.22));bigmap(s,(0,.012,0),10);comp(s,(-.12,.024,.06),0,1.2);L.arrow((150,70),(150,28));L.tag((150,18),'North',11)
@pic('spring@sk-grow','late@__')
def _(s,L):
    desk(s,(.06,.34,.52),(.0,.07,.0),42,'#a9b7bd',win=-.6);cal(s,(-.03,.0,-.05),'APRIL',15,1);s.model('trowel_01',(.17,.012,.06),-30,size=.24);[potato(s,(-.16+x,.0,.10+z),k,sd) for x,z,k,sd in((0,0,1.,1),(.062,.018,.85,2),(.022,.058,.95,3))]
def cal(s,at,mon,ring=None,style=0,first=2,days=30):
    def f(d,q,I):
        d.rectangle([0,0,I.width,I.height],fill='#fbfaf6');d.rectangle([0,0,I.width,84*q],fill='#b5452f');ctext(d,240,44,mon,48,'#fff',q)
        for i,t in enumerate('MTWTFSS'): ctext(d,48+i*64,116,t,24,'#7a868e',q)
        for n in range(days): c=(n+first)%7;r=(n+first)//7;x,y=48+c*64,160+r*46;ring==n+1 and d.ellipse([(x-24)*q,(y-23)*q,(x+24)*q,(y+23)*q],outline='#c62a1c',width=5*q);ctext(d,x,y,str(n+1),26,'#22344a',q)
    k=nrm(A([0,.32,1.]));slab(s,A(at)+A([0,.098,.0]),k,(0,1,-.32),.24,.20,.004,flat('#fbfaf6',.6),r=.003,facemat=picmat(art('cal'+mon+str(ring),480,400,f),.55));slab(s,A(at)+A([0,.092,-.070]),nrm(A([0,.32,-1])),(0,1,.36),.24,.20,.003,flat('#d8c9a8',.8),r=.003);[tube(s,[A(at)+A([x+.006*math.cos(t),.197+.009*math.sin(t),-.032+.010*math.cos(t)]) for t in np.linspace(0,6.28,22)],.0010,flat('#8f9599',.25,metal=1),6) for x in np.linspace(-.10,.10,15)]
def potato(s,at,k=1.,seed=0,c='#b58a55',sprouts=0):
    rs=np.random.RandomState(seed);t=np.linspace(0,np.pi,30);a=np.linspace(0,2*np.pi,48,endpoint=False);T,P_=np.meshgrid(t,a,indexing='ij');D=np.stack([np.sin(T)*np.cos(P_),np.cos(T),np.sin(T)*np.sin(P_)],-1).reshape(-1,3);r=np.ones(len(D))
    for _ in range(7): v=nrm(rs.normal(size=3));r+=rs.uniform(-.09,.10)*np.exp(3*(D@v-1))
    for _ in range(9): v=nrm(rs.normal(size=3));r-=.045*np.exp(160*(D@v-1))
    R=RY(rs.uniform(0,360));V=(D*r[:,None]*A([.040,.026,.030])*k)@R.T;V[:,1]-=V[:,1].min();n=48;i=np.arange(n);m=Mat('pot');nz=m.noise(90,4,.6);n2=m.noise(420,3,.6);cc=lin(hx(c));m.L(m.mix(m.mix(tuple(cc),tuple(cc*A([.55,.45,.35])),m.rng(nz,.45,.75,0,.8),'MIX'),tuple(cc*.4),m.rng(n2,.62,.72,0,.6),'MIX'),m.I['Base Color']);m.I['Roughness'].default_value=.72;m.L(m.bump(n2,.35,.0012),m.I['Normal'])
    return s.mesh(V+A(at),np.concatenate([np.stack([q*n+i,q*n+(i+1)%n,(q+1)*n+(i+1)%n,(q+1)*n+i],1) for q in range(29)]),m.m)
@pic('tins@sk-store','rice@__')
def _(s,L):
    desk(s,(.05,.28,.66),(.0,.085,.0),44,'#a9957c',win=None);[tin(s,(x,0,z),c=c,txt=t,yaw=y,sub='Eat by '+b) for x,z,c,t,y,b in((-.17,.0,'#b5452f','Beans',8,'2027'),(-.06,.02,'#3f7f6a','Peas',-6,'2028'),(.05,.0,'#d9a21e','Corn',4,'2029'),(.16,.02,'#2a62a0','Tuna',-8,'2030'))];[tin(s,(x,0,-.12),c=c,txt=t,yaw=y,sub='2030') for x,c,t,y in((-.12,'#a8583f','Soup',5),(-.01,'#6a5a9a','Plums',0),(.10,'#b5452f','Beans',-4),(.21,'#3f7f6a','Peas',3))];L.tag((36,122),'Oldest first',11);L.arrow((40,22),(130,22)) if 0 else None
@pic('tub@sk-store')
def _(s,L):
    desk(s,(.05,.34,.66),(.0,.09,.0),44,'#a9957c');tubb(s,(-.12,0,-.03),'Oats',.20,.16);tubb(s,(.13,0,-.05),'Rice',.20,.16);tubb(s,(.13,.165,-.05),'Flour',.18,.12);s.model('mousetrap',(-.02,0,.16),30,size=.11)
def tubb(s,at,txt,w,h,c='#eef3f4'):
    a=A(at,float);g=flat(c,.18,trans=.55,ior=1.2);s.box(tuple(a+A([0,h*.46,0])),(w,h*.92,w*.72),g,bevel=.012);s.box(tuple(a+A([0,h*.36,0])),(w*.93,h*.68,w*.66),flat('#d8c39a' if txt!='Flour' else '#f3eee2',.8),bevel=.008);s.box(tuple(a+A([0,h*.96,0])),(w*1.05,h*.10,w*.77),flat('#c9302a',.35,coat=.2),bevel=.007);[s.box(tuple(a+A([q*w*.53,h*.86,0])),(.012,h*.24,w*.25),flat('#a8261f',.35),bevel=.004) for q in(-1,1)];slab(s,a+A([0,h*.45,w*.362]),(0,0,1),(0,1,0),w*.5,h*.30,.001,flat('#fbfaf6'),r=.003,facemat=picmat(art('tb'+txt,260,120,lambda d,q,I:(d.rectangle([0,0,I.width,I.height],fill='#fbfaf6'),ctext(d,130,62,txt,58,'#22344a',q))),.6))
def jarj(s,at,c,txt,k=1.,lid='#c9a24a',cloth_=None,fill=.86,coat=.5):
    a=A(at,float);T=lambda p:[(x*k,y*k) for x,y in p];lathe(s,T([(0,0),(.034,0),(.037,.004),(.037,.082),(.031,.094),(.031,.100),(.0295,.100),(.0295,.094),(.0352,.081),(.0352,.005),(0,.004)]),a,filmmat(.05));y=.004+.086*fill;lathe(s,T([(0,.0042),(.0350,.0048),(.0350,min(y,.080)),(.0318,min(y+.006,.090)) if y>.078 else (.0350,y),(0,min(y+.006,.090) if y>.078 else y)]),a,flat(c,.22,coat=coat,sss=.35));lathe(s,T([(0,.110),(.0320,.110),(.0338,.108),(.0338,.094),(.0325,.094)]),a,flat(lid,.3,metal=1));w=np.linspace(-.72,.72,20);r=.0374*k;i=np.arange(19);u=(w+.72)/1.44;F=np.stack([i,i+1,i+21,i+20],1);s.mesh([[a[0]+math.sin(t)*r,a[1]+y_*k,a[2]+math.cos(t)*r] for y_ in(.024,.060) for t in w],F,picmat(art('jl'+txt.replace(' ',''),300,210,lambda d,q,I:(d.rectangle([0,0,I.width,I.height],fill='#fbf6e8'),d.rectangle([10*q,10*q,290*q,200*q],outline='#b5452f',width=4*q),[ctext(d,150,(105 if len(txt.split('|'))==1 else 78+54*n),t,42,'#22344a',q) for n,t in enumerate(txt.split('|'))])),.7),np.concatenate([np.stack([u,0*u],1),np.stack([u,0*u+1],1)]),F)
@pic('jam@sk-store')
def _(s,L): desk(s,(.05,.24,.56),(.0,.055,.0),46,'#a9957c',win=.7);jarj(s,(-.13,0,.0),'#8c1420','Plum jam|Sept');jarj(s,(-.035,0,-.03),'#4a1030','Bramble|jam');jarj(s,(.06,0,.0),'#a8621e','Apple|chutney');s.model('wooden_bowl_01',(.20,0,-.05),0,size=.18);[s.model('3DApple00%d'%q,(.20+x,.035,-.05+z),r,size=.075) for q,x,z,r in((1,-.03,.0,20),(2,.035,.015,80),(3,.0,-.035,200))];spoon(s,(-.05,0,.12),20,.14)
@pic('peek@sk-store')
def _(s,L):
    desk(s,(.10,.50,.60),(.0,.06,.0),44,'#a9957c');opencrate(s,(-.04,0,-.03),.44,.30,.15,6);rs=np.random.RandomState(4)
    for i in range(34): potato(s,(-.04+rs.uniform(-.165,.165),.015+.040*(i//12),-.03+rs.uniform(-.10,.10)),rs.uniform(1.05,1.35),i+3,'#4a3826' if i==30 else '#b58a55')
    potato(s,(.27,0,.12),1.25,40,'#4a3826');L.tag((158,122),'Bad one out',11)
def opencrate(s,at,w,d,h,yaw=0,m=None):
    m=m or scanned('WoodFloor040',.5);R=RY(yaw);a=A(at,float);n=3;t=h/n;g=.008;b=lambda c,q:s.box(tuple(a+R@A(c,float)),q,m,rot=yaw,bevel=.002)
    for i in range(n):
        y=t*(i+.5)
        for q in(-1,1): b((0,y,q*d/2),(w,t-g,.010));b((q*w/2,y,0),(.010,t-g,d))
    [b((x*(w/2-.014),h/2,z*(d/2-.014)),(.022,h+.004,.022)) for x in(-1,1) for z in(-1,1)];[b((0,.005,z),(w,.008,d/4-.01)) for z in np.linspace(-d*.36,d*.36,4)]
@pic('swapw@sk-group')
def _(s,L):
    desk(s,(.04,.40,.46),(.0,.005,.0),42,'#b8ab97','WoodFloor051')
    def f(d,q,I):
        d.rectangle([0,0,I.width,I.height],fill='#fbf8ef');ctext(d,260,44,'This week',40,'#17324a',q);C=['Mon','Tue','Wed','Thu'];Rr=['Cook','Water','Wood','Kids'];N=['Sam','Jo','Ali','Kit']
        for i,c in enumerate(C): ctext(d,170+i*96,104,c,26,'#5a6a74',q)
        for j,r in enumerate(Rr):
            y=160+j*56;ctext(d,24,y,r,28,'#17324a',q,'lm')
            for i in range(4): x=170+i*96;d.rounded_rectangle([(x-42)*q,(y-22)*q,(x+42)*q,(y+22)*q],8*q,fill=('#f3d9a0','#bfe0cf','#c9d8ef','#efc9c2')[(i+j)%4]);ctext(d,x,y,N[(i+j)%4],24,'#22344a',q)
    slab(s,(-.02,.001,.0),(0,1,0),RY(5)@A([0,0,-1.]),.34,.25,.0014,flat('#fbf8ef'),r=.003,facemat=picmat(art('rota',520,382,f),.7));biro(s,(.16,.005,.09),(-.7,0,-.5));mug(s,(.23,0,-.10),'#b5653f',30)
@pic('cupb@sk-group')
def _(s,L):
    s.cam((.05,.96,.95),(.0,.87,-.80),42);living(s,1,back=-1.05,sofa=False,win=None,tab=False,plant=False,pic=False,fill=.9);w=scanned('WoodFloor040',.9);x0,x1=-.42,.42
    for c,q in(((0,1.36,-.84),(.88,.03,.40)),((0,.36,-.84),(.88,.03,.40)),((x0-.005,.86,-.84),(.03,1.0,.40)),((x1+.005,.86,-.84),(.03,1.0,.40)),((0,.86,-1.03),(.86,1.0,.02)),((0,.86,-.85),(.84,.022,.36)),((0,1.11,-.85),(.84,.022,.36)),((0,.60,-.85),(.84,.022,.36))): s.box(c,q,w,bevel=.003)
    for q,a in((-1,118),(1,-26)): R=RY(a if q<0 else a);h=A([x0 if q<0 else x1,.86,-.64]);d=R@A([.42*(1 if q<0 else -1),0,0]);s.box(tuple(h+d*.5),(.42,1.0,.022),scanned('WoodFloor040',.9),rot=a,bevel=.004)
    N=[('#b5452f','Beans'),('#3f7f6a','Peas'),('#d9a21e','Corn'),('#2a62a0','Tuna'),('#a8583f','Soup'),('#6a5a9a','Plums')]
    for i in range(7): c,t=N[i%6];tin(s,(-.36+i*.09,1.121,-.80),c=c,txt=t,yaw=i*7-20)
    for i in range(4): jarj(s,(-.33+i*.10,.871,-.80),('#8c1420','#a8621e','#4a1030','#c9a24a')[i],('Jam','Chutney','Bramble','Honey')[i],1.1)
    tubb(s,(.24,.871,-.84),'Oats',.20,.15);tubb(s,(-.22,.611,-.84),'Rice',.24,.17);tubb(s,(.10,.611,-.84),'Flour',.24,.17)
@pic('cheer@sk-group')
def _(s,L): desk(s,(.10,.42,.60),(.0,.05,-.02),42,'#a9957c',win=-.7);s.model('chess_set',(-.02,0,-.03),24,size=.42);mug(s,(.29,0,.08),'#546b78',30);mug(s,(-.28,0,-.16),'#a8583f',200)
def waterdrop(s,p,r=.006): ball(s,p,r,flat('#eaf6fb',.02,trans=1.,ior=1.33),(1,1.35,1),16)
@pic('drip@sk-repair')
def _(s,L):
    s.cam((.30,.86,1.05),(.06,.36,-.34),42);living(s,3,sofa=False,win=1.15,tab=False,plant=False,pic=False);s.model('wooden_bucket_01' if 0 else 'wooden_bucket_02',(-.05,0,-.30),20,size=.42);t=s.dims('wooden_bucket_02');k=.42/max(t);lathe(s,[(0,0),(.115,0)],(-.05,t[2]*k*.45,-.30),flat('#cfe2e6',.03,trans=.85));[waterdrop(s,(-.05,y,-.30),.009) for y in(.62,.80,.98)];folded(s,(.55,0,-.55),-18,.36,.28,.14,'#7f97ab',3);L.arrow((150,60),(178,60)) if 0 else None
@pic('pipe@sk-repair',sub=1)
def _(s,L):
    s.cam((.05,.46,.52),(.0,.36,.0),46);s.sky('small_empty_room_1',.45,rot=90);s.wall(scanned('beige_wall_001',1.6,tint='#c9c3b6'),-3,3,-.09,2);s.area((-.8,1.2,1.0),(0,.35,0),18,.6,(1,.95,.88));s.area((1.1,.8,.8),(0,.35,0),6,.5,(.86,.93,1));m=flat('#b0683c',.25,metal=1);tube(s,[(x,.36,.0) for x in np.linspace(-1.2,1.2,30)],.0150,m,28);rb=flat('#23282c',.7);[lathe_to(s,[(.0155,0),(.0195,.0008),(.0195,.020),(.0155,.0208)],A([-.075+i*.0205,.36,0]),A([1,.10,0]),rb) for i in range(7)]
    st=flat('#c9cdd0',.2,metal=1)
    for x in(-.055,.050): lathe_to(s,[(.0196,0),(.0212,0),(.0212,.009),(.0196,.009)],A([x,.36,0]),A([1.,0,0]),st);s.box((x+.0045,.385,.004),(.012,.010,.016),st,bevel=.002);lathe_to(s,[(0,0),(.0042,0),(.0042,.006),(0,.006)],A([x+.0045,.386,.012]),A([0,0,1.]),st)
    h=grown(s,'dee',face=('focus',)).stand((.42,0,.42),240,lean=12);h.root=h.root-A([0,.62,0]);h.go();touch(h,'R',A([.060,.392,.022]),nrm(A([-.85,-.10,-.50])),nrm(A([-.3,-.4,-.85])),'pinch',maxmove=.6);h.dress(headless=True);L.tag((52,120),'Dry, wrap, clip',11.5)
@pic('tools@sk-repair')
def _(s,L): desk(s,(.06,.56,.62),(.0,.01,.0),42,'#a9957c','WoodFloor034');[s.model(n,p,r,size=z,tilt=90 if n not in('small_oil_can_01','handsaw_wood') else 0,roll=90 if n=='handsaw_wood' else 0) for n,p,r,z in(('handsaw_wood',(-.14,.0,-.13),6,.44),('cross_pein_hammer',(-.20,0,.08),80,.30),('hatchet',(.16,0,-.06),-70,.34),('adjustable_wrench',(.02,0,.13),20,.20),('small_oil_can_01',(.27,0,.10),30,.17))];folded(s,(-.04,0,.02),-20,.16,.12,.016,'#c9a27a',1)
@pic('two@sk-wash')
def _(s,L):
    s.cam((.10,.72,1.10),(.0,.17,-.08),42);yardy(s);[pail(s,(x,0,-.10),c,.15,.27) for x,c in((-.20,'#c9562a'),(.20,'#2a6fa0'))];rs=np.random.RandomState(2)
    for x,cs in((-.20,('#f3f1ea','#e9e4d8','#f3f1ea')),(.20,('#7f97ab','#a8583f','#c8a05a'))): [heap(s,(x+rs.uniform(-.03,.03),.215+i*.018,-.10+rs.uniform(-.03,.03)),.115,.045,c,i+int(x*10)+9) for i,c in enumerate(cs)]
    L.tag((62,122),'Nappies',12);L.tag((140,122),'Clothes',12)
def yardy(s,sun=(-2,3,2),sky='residential_garden',rot=60): s.sky(sky,.9,rot=rot,res='2k');s.floor(scanned('patio_tiles',1.6),size=30);sun and s.sun(sun,2.8)
def pail(s,at,c,r,h,water=None,handle=True,rough=.38):
    a=A(at,float);lathe(s,[(0,.004),(r*.78,.004),(r*.80,0),(r*.82,.004),(r*.985,h*.93),(r*1.05,h*.94),(r*1.06,h),(r*1.0,h),(r*.80,.010),(0,.009)],a,flat(c,rough,coat=.15),80)
    if handle: tube(s,curve([a+A([-r*1.04,h*.93,0]),a+A([-r*.95,h*.80,r*.62]),a+A([0,h*.70,r*1.10]),a+A([r*.95,h*.80,r*.62]),a+A([r*1.04,h*.93,0])],40),.0030,flat('#c9cdd0',.25,metal=1),10);tube(s,[a+A([x,h*.70+.0+.02*abs(x/r)**2,r*1.10]) for x in(-.045,0,.045)],.0085,flat('#eceae4',.5),16)
    if water: lathe(s,[(0,h*water),(r*(.80+.19*water),h*water)],a,WATERTOP())
def WATERTOP(c=(.55,.70,.74)):
    m=Mat('wt');m.I['Base Color'].default_value=(*c,1);m.I['Roughness'].default_value=.03;m.I['Transmission Weight'].default_value=.6;m.I['IOR'].default_value=1.33;m.L(m.bump(m.noise(26,2),.5,.004),m.I['Normal']);return m.m
def heap(s,at,r,h,c,seed=0,mat=None):
    """a crumpled piece of cloth"""
    rs=np.random.RandomState(seed);n=70;u=np.linspace(-1,1,n);X,Z=np.meshgrid(u,u);q=np.hypot(X,Z);g=lambda k:ndi.gaussian_filter(rs.normal(size=(n,n)),k)*k*3.2;f=(np.abs(g(8))*.55+np.abs(g(4.5))*.22) if r<.28 else np.abs(g(13))*.16+np.abs(g(3))*.10+.25;Y=h*np.clip(1-q**2.4,0,1)*(.55+f)+.002;t=np.arctan2(Z,X);R=r*(1+.10*np.sin(3*t+seed)+.05*np.sin(7*t+2*seed));V=np.stack([X*R,Y,Z*R],-1).reshape(-1,3)+A(at);i=np.arange(n*n).reshape(n,n);F=np.stack([i[1:,:-1].ravel(),i[1:,1:].ravel(),i[:-1,1:].ravel(),i[:-1,:-1].ravel()],1);C=q.ravel()[F].mean(1);return s.mesh(V,F[C<1.02],mat or scanned('terry_cloth',.22,tint=c,box=True),sub=1,solid=.004)
@pic('scrape@sk-wash')
def _(s,L):
    s.cam((.12,.62,.78),(.0,.16,-.06),44);yardy(s);pail(s,(-.02,0,-.08),'#c9562a',.17,.27,.80);heap(s,(-.03,.205,-.09),.11,.055,'#f3f1ea',5);h=grown(s,'joy').stand((.55,0,-.25),285,lean=30);h.root=h.root-A([0,.50,0]);h.go();gl=flat('#e2b72a',.45,coat=.2);touch(h,'R',A([.045,.265,-.05]),nrm(A([-.72,-.66,.10])),nrm(A([-.4,.2,-.8])),'pinch',maxmove=.7);h.dress(headless=True);stream(s,(.0,.62,-.13),.22,.007)
@pic('paddle@sk-wash')
def _(s,L):
    s.cam((.14,.80,.90),(.0,.24,-.06),44);yardy(s);pail(s,(-.02,0,-.08),'#2a6fa0',.18,.29,.86);foam(s,(-.05,.252,-.06),(.055,.010,.045),240,1,(.004,.012),.0022);foam(s,(.06,.252,-.12),(.035,.008,.030),120,2,(.004,.010),.0022);steam(s,(-.02,.27,-.08),.26,.075,.20);s.model('plunger',(.03,.10,-.06),0,size=.56,tilt=-10,roll=-14);L.tag((150,22),'60°C, 10 minutes',11)
@pic('water0@sk-wash')
def _(s,L):
    s.cam((.10,.72,1.02),(.0,.16,-.08),42);yardy(s);[pail(s,(x,0,-.10),'#e7ebec',.16,.26,.84,rough=.3) for x in(-.20,.20)];heap(s,(-.21,.205,-.11),.09,.035,'#7f97ab',4);heap(s,(.205,.205,-.11),.08,.03,'#7f97ab',6);L.tag((60,124),'Rinse 1',12);L.tag((142,124),'Rinse 2',12);L.arrow((86,24),(118,24))
@pic('folded@sk-wash')
def _(s,L): desk(s,(.08,.42,.74),(.0,.09,-.02),42,'#a9b7bd',win=.6);[folded(s,(-.10,i*.045,-.02),(5,2,6,3)[i],.28,.22,.045,c,1,seed=i) for i,c in enumerate(('#c8a05a','#546b78','#a8583f','#e9e4d8'))];[folded(s,(.19,i*.024,.0),-10+4*i,.17,.17,.024,'#f3f1ea',1,seed=9+i) for i in range(5)];L.tag((52,22),'Bone dry',12.5)
@pic('bucket@sk-toilet')
def _(s,L):
    s.cam((.30,.72,1.05),(.02,.20,-.12),42);living(s,3,sofa=False,win=None,tab=False,plant=False,pic=False);pail(s,(-.12,0,-.15),'#5a6a74',.165,.32,None,False);g=flat('#1d2124',.35,coat=.2);a=np.linspace(0,2*np.pi,73)[:-1];V=[];pr=[(.163,.20),(.166,.325),(.178,.327),(.182,.30),(.190,.235)]
    for i,(r,y) in enumerate(pr): V+=[A([-.12+math.cos(t)*(r+.004*(i>1)*math.sin(11*t)),y-.012*(i>3)*abs(math.sin(5*t)),-.15+math.sin(t)*(r+.004*(i>1)*math.sin(11*t))]) for t in a]
    j=np.arange(72);s.mesh(V,np.concatenate([np.stack([k*72+j,(k+1)*72+j,(k+1)*72+(j+1)%72,k*72+(j+1)%72],1) for k in range(4)]),g,sub=1);lathe(s,[(0,0),(.170,0),(.182,.004),(.182,.022),(.176,.024),(.170,.010),(.06,.012),(0,.018)],(.30,.10,-.20),flat('#5a6a74',.4),80,tilt=68,yaw=20);tubb(s,(.24,0,.12),'Ash',.17,.15);L.tag((56,122),'Strong bag inside',10.5)
def ground(s,w,h,d,layers,at=(0,0,0),top=True,hole=None,seed=0,water=None):
    """a block cut out of the ground, showing what is under the grass. hole=(x0,x1,depth)"""
    x,y,z=at;rs=np.random.RandomState(seed);Y=y
    def bx(x0,x1,y0,y1,m): x1>x0+1e-6 and y0>y1+1e-6 and s.box(((x0+x1)/2,(y0+y1)/2,z),(x1-x0,y0-y1,d),m,bevel=.002)
    for t,tex,tint,sc in layers:
        m=scanned(tex,sc,tint=tint,box=True)
        if hole and Y>y-hole[2]+1e-6:
            b=max(Y-t,y-hole[2]);bx(x-w/2,hole[0],Y,b,m);bx(hole[1],x+w/2,Y,b,m)
            hb=z-d/2;s.box(((hole[0]+hole[1])/2,(Y+b)/2,z-d*.36),(hole[1]-hole[0],Y-b,d*.28),m,bevel=.001);bx(x-w/2,x+w/2,b,Y-t,m)
        else: bx(x-w/2,x+w/2,Y,Y-t,m)
        Y-=t
    if top: turf(s,x-w/2,x+w/2,z-d/2,z+d/2,int(9000*w*d/.25),'#5a7a33',.035,avoid=(lambda a,b:(a>hole[0]-.01)&(a<hole[1]+.01)&(b>z-d*.23)) if hole else None)
@pic('pit2@sk-toilet')
def _(s,L):
    s.cam((.42,.55,1.75),(.0,-.12,.0),42);s.sky('kloofendal_48d_partly_cloudy_puresky',.9,rot=40,res='2k');s.sun((-1.5,3,2.5),2.6);D=[(.10,'brown_mud_leaves_01','#5a4030',.5),(.24,'dry_ground_01' if 'dry_ground_01' in IDX else 'forrest_ground_01','#8a6a4a',.6),(.22,'forrest_ground_01','#a07a52',.7)];ground(s,1.25,0,.50,[d for d in D if d[1] in IDX] or [(.5,'forrest_ground_01','#8a6a4a',.6)],hole=(-.17,.17,.26));w=WATERTOP((.10,.22,.28));s.box((0,-.62,0),(1.25,.11,.50),flat('#4f8fa8',.05,trans=.75,ior=1.33),bevel=.002);s.floor(flat('#c9d6da',.9),y=-.68,size=30)
    L.arrow((108,86),(108,108));L.arrow((108,100),(108,80));L.tag((150,92),'1.5 m or more',11);L.tag((48,128),'Ground water',10)
@pic('form@sk-hens','form2@lg-goat')
def _(s,L):
    desk(s,(.05,.42,.46),(.0,.005,.0),42,'#8fa3a0')
    def f(d,q,I):
        d.rectangle([0,0,I.width,I.height],fill='#fbfaf6');d.rectangle([0,0,I.width,70*q],fill='#17324a');ctext(d,24,36,'Register your animals',30,'#fff',q,'lm')
        for i,t in enumerate(('Name','Address','Holding number','How many')): y=112+i*74;ctext(d,24,y,t,22,'#5a6a74',q,'lm');d.rectangle([24*q,(y+16)*q,396*q,(y+50)*q],outline='#9aa8b0',width=2*q)
        ctext(d,40,162-16,'',22,'#1f4f8f',q,'lm');[ctext(d,36,112+i*74+33,t,24,'#1f4f8f',q,'lm') for i,t in enumerate(('Sam Hill','Orchard Farm','','6'))]
    slab(s,(-.03,.001,.0),(0,1,0),RY(6)@A([0,0,-1.]),.21,.24,.0014,flat('#fbfaf6'),r=.002,facemat=picmat(art('regf',420,480,f),.7));biro(s,(.105,.005,.06),(-.7,0,-.5));s.model('wicker_basket_01',(.24,0,-.10),20,size=.24);[ball(s,(.24+x,.085,-.10+z),.024,flat(c,.55,sss=.2),(1,1.25,1),24) for x,z,c in((-.03,.0,'#c99a6e'),(.03,.02,'#e3c4a0'),(.0,-.035,'#b98658'),(.005,.042,'#d9b08a'))]
@pic('speed@sk-map')
def _(s,L): desk(s,(.04,.30,.38),(.0,.01,.0),44,'#a9b7bd');bigmap(s,(0,0,-.01),-5);phone(s,(.10,.022,.03),(0,1,.02),(.12,0,-1),screen=art('tm100',360,740,scr_time('1:00','1 hour')),k=.8);L.tag((56,120),'2 miles an hour',11)
@pic('whistle@sk-signal')
def _(s,L):
    desk(s,(.03,.20,.28),(.0,.02,.0),46,'#a9b7bd');m=flat('#e2681c',.3,coat=.4);a=A([-.015,.018,.0]);R=RY(-28);lathe_to(s,[(0,-.011),(.0165,-.011),(.0175,-.009),(.0175,.009),(.0165,.011),(0,.011)],a,R@A([0,0,1.]),m);s.box(tuple(a+R@A([.030,.0095,0])),(.046,.013,.020),m,rot=-28,bevel=.003);s.box(tuple(a+R@A([.010,.0178,0])),(.007,.004,.0165),flat('#1d1512',.8),rot=-28,bevel=.0005);tube(s,[a+R@A([-.022+.005*math.cos(t),.004+.005*math.sin(t),0]) for t in np.linspace(0,6.28,24)],.0014,flat('#c9cdd0',.2,metal=1),8);tube(s,curve([a+R@A([-.026,.004,0]),a+A([-.055,-.014,.03]),a+A([-.03,-.0155,.075]),a+A([.05,-.0155,.065]),a+A([.09,-.0155,.01]),a+A([.05,-.0155,-.06]),a+A([-.03,-.0155,-.055]),a+A([-.06,-.0155,-.01]),a+R@A([-.026,.004,0])],140),.0022,flat('#22344a',.7),8);torchlit(s,(.10,.022,-.05),(-.5,0,.7),.8,on=False);L.tag((52,122),'6 in a minute',12)
@pic('late@sk-mush')
def _(s,L): nightdesk(s,(.05,.32,.52),(.0,.08,.0),44,amb=.10,moon=7);s.point((-.5,.7,.5),10,(1,.72,.42),.08);s.model('mantel_clock_01',(-.06,0,-.08),14,size=.24);tumbler(s,(.14,0,.02),.5);thermo(s,(.10,.006,.12),(0,1,0),(-1,0,-.3),'37.9',1.2);L.tag((52,124),'6 to 24 hours later',10.5)
