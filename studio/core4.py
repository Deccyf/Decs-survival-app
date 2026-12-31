# things on a table: no people, or just a hand
from acts import *
from core2 import timer,paper,pillbox,blister,lathe_to,bench
def desk(s,cam=(.04,.30,.44),to=(0,.02,0),lens=44,wall='#a9b7bd',top='WoodFloor040',dof=None,fstop=4,win=None,back=-.9):
    s.cam(cam,to,lens,dof=dof,fstop=fstop);studio(s,wall,top,back=back);win is not None and window(s,win,.62,back-.56,.9,1.0,'garden_nook',200,'#d8cfbd',strength=1.3)
def steam(s,at,h=.16,r=.03,k=.16,seed=0):
    m=Mat('steam');T=m.N('ShaderNodeBsdfTransparent');E=m.N('ShaderNodeEmission');E.inputs[1].default_value=.9;X=m.N('ShaderNodeMixShader');nz=m.noise(18,5,.6);uv=m.co('UV');sp=m.N('ShaderNodeSeparateXYZ');m.L(uv,sp.inputs[0])
    def mt(op,a,b): n=m.N('ShaderNodeMath',operation=op);[m.L(v,n.inputs[i]) if not isinstance(v,(int,float)) else n.inputs[i].__setattr__('default_value',v) for i,v in enumerate((a,b))];return n.outputs[0]
    x,y=sp.outputs[0],sp.outputs[1];ex=mt('MULTIPLY',mt('MULTIPLY',x,mt('SUBTRACT',1.,x)),4.);ey=mt('MULTIPLY',mt('MULTIPLY',y,mt('SUBTRACT',1.,y)),4.);a=mt('MULTIPLY',mt('MULTIPLY',ex,ey),mt('MULTIPLY',mt('MAXIMUM',mt('SUBTRACT',nz,.42),0.),k*9));m.L(a,X.inputs[0]);m.L(T.outputs[0],X.inputs[1]);m.L(E.outputs[0],X.inputs[2]);m.L(X.outputs[0],m.nt.nodes['Material Output'].inputs[0])
    for i in range(3): w=r*(1.6+.4*i);z=(i-1)*r*.5;s.mesh([A(at)+A(q) for q in((-w,0,z),(w,0,z),(w*1.2,h,z),(-w*1.2,h,z))],[[0,1,2,3]],m.m,[(0,0),(1,0),(1,1),(0,1)],[[0,1,2,3]],smooth=False)
@pic('clock@heat')
def _(s,L): desk(s,(.04,.27,.36),(.02,.02,0));timer(s,'30:00','Feeling better?',(-.05,.012,.02));s.box((-.03,.007,-.055),(.05,.014,.012),flat('#22282c'));tumbler(s,(.11,0,-.03),.6)
@pic('juice@hypo')
def _(s,L):
    desk(s,(.06,.27,.46),(.0,.045,0),46,'#8fa3a0',win=.55);tumbler(s,(-.10,0,-.02),.78,'#e8912a');rs=np.random.RandomState(2);[lathe(s,[(0,0),(.0095,0),(.0105,.001),(.0105,.0045),(.0095,.0055),(0,.0055)],(.035+x,y,.065+z),flat(c,.55)) for x,y,z,c in((0,0,0,'#f3e6c8'),(.026,0,.012,'#f0d2cf'),(.012,.0055,.004,'#f3e6c8'),(.052,0,-.004,'#f0d2cf'),(.040,0,.034,'#f3e6c8'))];lathe(s,[(0,0),(.0118,0),(.0118,.062),(.0105,.066),(0,.066)],(.05,.0118,-.045),flat('#c9622a',.35,coat=.4),tilt=90,yaw=62)
    for x,z,c,y in((.135,.02,'#c6362c',20),(.160,.055,'#d9a21e',-35),(.118,.062,'#3f8f4c',70),(.172,-.01,'#d9782a',10)): jb(s,(x,0,z),c,y)
    L.tag((62,20),'Juice, or',11);L.tag((146,124),'5 tablets, or 4 jelly babies',9.5)
def jb(s,at,c,yaw):
    m=flat(c,.18,coat=.3,sss=.6);R=RY(yaw);P=lambda x,y,z:A(at)+R@A([x,y,z]);[ball(s,P(*q),r,m,sq,12) for q,r,sq in(((0,.0062,0),.0078,(1,.8,1.25)),((0,.0062,-.0135),.0062,(1,.92,1)),((-.0062,.005,-.004),.0036,(1,.8,1.4)),((.0062,.005,-.004),.0036,(1,.8,1.4)),((-.0040,.0045,.0105),.0042,(.9,.8,1.25)),((.0040,.0045,.0105),.0042,(.9,.8,1.25)))]
@pic('wait15@hypo')
def _(s,L): desk(s,(.03,.24,.32),(.0,.015,0),46,'#8fa3a0');timer(s,'15:00','Check again',(-.075,.012,.01));s.box((-.055,.007,-.065),(.05,.014,.012),flat('#22282c'));meter(s,(.07,.009,.01),(0,1,.02),(.12,0,-1),'4.6');L.tag((146,124),'Above 4?',12)
@pic('aspir@heart')
def _(s,L):
    desk(s,(.03,.22,.34),(.0,.025,0),46,'#b8ab97','WoodFloor051');pillbox(s,(-.045,0,-.04),12,.105,.055,.022,'Aspirin','#b5452f');blister(s,(-.06,.002,.055),-14,(4,2));lathe(s,[(0,.0000),(.0052,0),(.0060,.0008),(.0060,.0032),(.0052,.0040),(0,.0040)],(.045,0,.045),flat('#fbfaf6',.55));tumbler(s,(.12,0,-.03),.7);L.tag((58,20),'300 mg',12.5);L.tag((130,124),'Adults: chew it',11)
@pic('spray@heart')
def _(s,L):
    desk(s,(.03,.20,.30),(.0,.035,0),48,'#8fa3a0');lathe(s,[(0,0),(.0145,0),(.0150,.002),(.0150,.062),(.0125,.067),(.0125,.070),(0,.070)],(0,0,0),flat('#b8322a',.25,coat=.5));lathe(s,[(0,.070),(.0128,.070),(.0128,.088),(.0112,.092),(0,.092)],(0,0,0),flat('#f4f4f1',.4));s.box((.0,.082,.0125),(.010,.007,.006),flat('#f4f4f1',.4),bevel=.002);lathe(s,[(.0156,0),(.0156,.034),(.0140,.037),(0,.037)],(.055,0,.025),flat('#eef3f5',.12,trans=.6))
    def f(d,q,I): d.rectangle([0,0,I.width,I.height],fill='#f7f7f3');ctext(d,130,70,'GTN',86,'#17324a',q);ctext(d,130,150,'Heart spray',36,'#17324a',q)
    w=np.linspace(-.95,.95,26);r=.0152;V=[[math.sin(a)*r,y,math.cos(a)*r] for y in(.012,.048) for a in w];i=np.arange(25);u=(w+.95)/1.9;s.mesh(V,np.stack([i,i+1,i+27,i+26],1),picmat(art('gtn',260,200,f),.35,0,.3),np.concatenate([np.stack([u,0*u],1),np.stack([u,0*u+1],1)]),np.stack([i,i+1,i+27,i+26],1));L.tag((150,122),'Under the tongue',10.5) if 0 else None
@pic('when@stroke')
def _(s,L): desk(s,(.03,.28,.36),(.0,.01,0),46,'#b8ab97','WoodFloor051');paper(s,(-.05,.002,.02),.15,.19,8,['Last well: 9:40','Face drooping left','Called 999: 9:52'],'whenn',fs=33);s.model('wall_clock',(.12,.02,-.04),0,tilt=-90,size=.16);biro(s,(.075,.005,.085),(-.8,0,-.45))
def biro(s,at,d,c='#1f4f8f',L=.14): D=nrm(d);a=A(at,float);tube(s,[a-D*x for x in np.linspace(.008,L,10)],.0040,flat(c,.25,coat=.4),16);tube(s,[a-D*x for x in np.linspace(0,.008,5)],np.linspace(.0006,.0036,5),flat('#c9cdd0',.25,metal=1),14);tube(s,[a-D*x for x in(L,L+.006)],.0043,flat('#e8e8e4',.3),14)
@pic('inh2@asthma')
def _(s,L): desk(s,(.01,.23,.25),(.0,.004,.0),46,'#8fa3a0');inhaler(s,(-.028,0,.040),12,'#2f77c9',1.08);inhaler(s,(.094,0,.036),-8,'#c0567a',1.08);L.tag((58,120),'Reliever',12);L.tag((142,120),'AIR or MART',12)
@pic('mart@asthma')
def _(s,L): desk(s,(.03,.13,.27),(.0,.040,0),46,'#a9b7bd');inhaler(s,(-.01,0,.0),52,'#c0567a',1.2,False);L.tag((56,22),'6 puffs at most',10.5);L.tag((140,122),'1 to 3 min apart',10.5)
@pic('again@asthma')
def _(s,L): desk(s,(.03,.24,.32),(.0,.015,0),46,'#a9b7bd');timer(s,'10:00','Any better?',(-.06,.012,.01));s.box((-.04,.007,-.065),(.05,.014,.012),flat('#22282c'));inhaler(s,(.095,0,.045),8,'#2f77c9',1.1)
@pic('note@tick')
def _(s,L): desk(s,(.03,.28,.36),(.0,.01,0),46,'#8fa3a0');paper(s,(-.03,.002,.02),.16,.20,6,['Tick, behind left knee','14 June, Ranscombe','Out in one piece','Watch until mid Sept'],'tickn',fs=30);biro(s,(.080,.005,.075),(-.8,0,-.45));lathe(s,[(0,0),(.026,0),(.027,.002),(.027,.050),(.020,.058),(0,.058)],(.13,0,-.06),flat('#e9eef0',.12,trans=.5));lathe(s,[(0,.058),(.021,.058),(.021,.074),(0,.074)],(.13,0,-.06),flat('#3f7f6a',.35))
@pic('milk@off-dehyd','feed@__')
def _(s,L):
    desk(s,(.05,.22,.46),(.0,.075,0),48,'#c2a58d',win=-.5,fstop=2.8,dof=(0,.07,0));bottle(s,(-.02,0,0));folded(s,(.15,0,-.06),-14,.17,.13,.05,'#d9c39a',3);L.tag((150,18),'Little and often',12)
def bottle(s,at,fill=.62):
    g=filmmat(.08);lathe(s,[(0,0),(.027,0),(.030,.003),(.030,.045),(.0265,.065),(.0265,.085),(.030,.105),(.030,.120),(.024,.130)],at,g);h=.120*fill;lathe(s,[(0,.003),(.0275,.004),(.0275,.045),(.0245,.062),(.0245,h),(0,h)],at,flat('#f7f1e4',.3,sss=.4));lathe(s,[(.0265,.126),(.0285,.127),(.0285,.146),(.020,.149)],at,flat('#5fa3b0',.35));lathe(s,[(.021,.147),(.018,.152),(.0095,.160),(.0072,.168),(.0072,.176),(.0050,.181),(0,.182)],at,flat('#e3c9a4',.3,trans=.3,sss=.3));[s.box((at[0]+.018,at[1]+y,at[2]+.0235),(.008,.0009,.0006),flat('#40616c'),rot=37) for y in(.030,.050,.070,.090,.108)]
@pic('sachet@off-dehyd')
def _(s,L):
    desk(s,(.05,.26,.44),(.0,.045,0),46,'#8fa3a0',win=.55);tumbler(s,(.06,0,-.02),.78,'#f3ecc9')
    def f(d,q,I): d.rectangle([0,0,I.width,I.height],fill='#f4f1e6');d.rectangle([0,0,I.width,60*q],fill='#d9782a');ctext(d,150,150,'Rehydration',42,'#17324a',q);ctext(d,150,200,'salts',42,'#17324a',q);ctext(d,150,300,'Mix with 200 ml',30,'#17324a',q)
    for x,z,y in((-.10,.03,14),(-.04,.075,-12)): slab(s,(x,.004,z),(0,1,0),RY(y)@A([0,0,-1.]),.060,.082,.005,flat('#f4f1e6',.35,coat=.4),r=.002,facemat=picmat(art('ors',300,410,f),.35,0,.4),bevel=.002)
    spoon(s,(.10,0,.075),150,.13);L.tag((60,20),'Exact amount',12)
@pic('mug@off-cold','mug@sk-warm')
def _(s,L): desk(s,(.05,.24,.42),(.0,.045,0),46,'#a9957c',win=.55);mug(s,(-.07,0,.0),'#546b78',30);steam(s,(-.07,.10,.0),.17,.034,.22);bowl(s,(.10,0,.02),.078,.055,'#e7e2d6','#d8c39a');steam(s,(.10,.055,.02),.12,.04,.16,1);spoon(s,(-.0,0,.10),18,.13)
@pic('strain@off-water','strain@lg-water',spp=24)
def _(s,L):
    desk(s,(.06,.34,.60),(.0,.095,0),44,'#8fa3a0',win=-.6);g=flat('#eef7fa',.03,trans=1.);lathe(s,[(0,0),(.066,0),(.070,.006),(.070,.150),(.060,.165),(.060,.182),(.0575,.182),(.0575,.166),(.067,.149),(.067,.008),(0,.007)],(0,0,0),g);lathe(s,[(0,.008),(.0665,.009),(.0665,.070),(0,.070)],(0,0,0),flat('#e6f2f2',.02,trans=1.,ior=1.33))
    a=np.linspace(0,2*np.pi,72,endpoint=False);V=[];pr=[(.001,.118),(.020,.122),(.040,.140),(.054,.166),(.0615,.187),(.068,.186),(.076,.165),(.082,.140),(.088,.112)]
    for i,(r,y) in enumerate(pr): f=max(0,(i-4)/4);V+=[A([math.cos(t)*(r+f*.012*math.sin(t*9+.6*math.sin(2*t))),y-f*.012*abs(math.sin(t*2)),math.sin(t)*(r+f*.012*math.sin(t*9+.6*math.sin(2*t)))]) for t in a]
    i=np.arange(72);G=np.concatenate([np.stack([k*72+i,k*72+(i+1)%72,(k+1)*72+(i+1)%72,(k+1)*72+i],1) for k in range(len(pr)-1)]);uv=np.stack([np.tile(np.cos(a),len(pr))*np.repeat([p[0]*1.5 for p in pr],72),np.tile(np.sin(a),len(pr))*np.repeat([p[0]*1.5 for p in pr],72)],1);s.mesh(V,G,scanned('waffle_pique_cotton',.09,tint='#efe9da'),uv,G,sub=1,solid=.0016)
    tube(s,[A([math.cos(t)*.0715,.170,math.sin(t)*.0715]) for t in np.linspace(0,2*np.pi,60)],.0022,flat('#b5452f',.6),8);stream(s,(.0,.30,0),.128,.006);stream(s,(.0,.118,0),.072,.0022);s.model('wooden_bucket_01' if 'wooden_bucket_01' in IDX else 'wooden_bucket_02',(.24,0,-.16),20,size=.24);L.tag((150,122),'Clean cloth',12)
@pic('lid@off-water','store@__')
def _(s,L):
    desk(s,(.06,.28,.58),(.0,.085,0),44,'#8fa3a0',win=-.6)
    def f(d,q,I): d.rounded_rectangle([0,0,I.width,I.height],16*q,fill='#f7f5ef');ctext(d,150,58,'SAFE',62,'#187253',q);ctext(d,150,118,'boiled Mon',34,'#22344a',q)
    for x,z,k in((-.10,.0,1.),(.075,-.04,1.12)):
        g=flat('#eef7fa',.03,trans=1.);T=lambda p:[(a*k,b*k) for a,b in p];lathe(s,T([(0,0),(.052,0),(.056,.005),(.056,.125),(.044,.142),(.044,.156),(.042,.156),(.042,.142),(.0535,.124),(.0535,.007),(0,.006)]),(x,0,z),g);lathe(s,T([(0,.007),(.053,.008),(.053,.115),(0,.115)]),(x,0,z),flat('#e6f2f5',.02,trans=1.,ior=1.33));lathe(s,T([(0,.170),(.044,.170),(.0475,.167),(.0475,.146),(.0455,.146)]),(x,0,z),flat('#c9a24a',.3,metal=1));w=np.linspace(-.55,.55,20);r=.0568*k;i=np.arange(19);u=(w+.55)/1.1;F=np.stack([i,i+1,i+21,i+20],1);s.mesh([[x+math.sin(a)*r,y*k,z+math.cos(a)*r] for y in(.040,.088) for a in w],F,picmat(art('safel',300,150,f),.6),np.concatenate([np.stack([u,0*u],1),np.stack([u,0*u+1],1)]),F)
@pic('wet@off-cold','layers@sk-warm','layers@lg-mend')
def _(s,L):
    desk(s,(.10,.46,.78),(.0,.075,-.02),42,'#a9957c',win=-.6);folded(s,(-.10,0,-.03),6,.30,.24,.05,'#c8a05a',1,seed=1);folded(s,(-.10,.05,-.03),4,.29,.23,.045,'#546b78',1,seed=2);folded(s,(-.105,.095,-.03),8,.28,.22,.05,'#a8583f',1,seed=3);folded(s,(-.10,.145,-.03),3,.26,.21,.035,'#d8cfbd',1,seed=4);folded(s,(.20,0,-.02),-12,.17,.24,.03,'#7f97ab',2,seed=5);folded(s,(.21,.03,-.02),-14,.10,.20,.03,'#4d5a4a',1,seed=6)
@pic('warmr@off-birth')
def _(s,L):
    desk(s,(.08,.44,.74),(.0,.075,-.02),42,'#c2a58d',win=.6);[folded(s,(-.10,i*.052,-.02),(5,2,6,3)[i],.32,.24,.052,c,1,seed=i) for i,c in enumerate(('#e9e4d8','#d9c39a','#e9e4d8','#b7c7c9'))];phone(s,(.19,.012,.07),(0,1,.04),(.10,.0,-1));L.tag((150,20),'Warm towels',12)
@pic('bagp@off-birth')
def _(s,L):
    from core3 import swaddled
    desk(s,(.05,.62,.86),(-.02,.06,.0),40,'#c2a58d',win=.7);folded(s,(-.02,0,.0),0,.86,.52,.03,'#b7c7c9',1);swaddled(s,(-.36,.05,.02),0);g=flat('#eaf2f5',.12,trans=.75,ior=1.1);b=A([.30,.03,.03]);pillow(s,b,(.24,.22),.070,yaw=-8,mat=g);ball(s,b+A([0,.036,0]),.082,flat('#7a2028',.25,coat=.8,sss=.3),(1,.30,.92),24);slab(s,b+A([.0,.04,-.115]),(0,1,0),(0,0,-1),.24,.018,.006,flat('#2a62a0',.4));L.tag((150,22),'Same height',12)
@pic('off@shock','off@sk-flood','off@sk-leave','off@sk-repair',sub=2)
def _(s,L):
    s.cam((.10,1.52,.62),(.0,1.46,.0),46);s.sky('small_empty_room_1',.5,rot=90);s.wall(scanned('beige_wall_001',1.8,tint='#b9b2a2',nst=.4),-3,3,-.02,3);s.area((-.9,2.4,1.2),(0,1.4,0),22,.7,(1,.95,.88));s.area((1.2,1.6,1.0),(0,1.4,0),7,.6,(.86,.93,1));w=flat('#f2f1ec',.35,coat=.2)
    slab(s,(0,1.46,.02),(0,0,1),(0,1,0),.40,.24,.07,w,r=.012,bevel=.004);slab(s,(0,1.455,.058),(0,0,1),(0,1,0),.355,.085,.004,flat('#dcdad2',.4),r=.004);bk=flat('#23282c',.35);dn=flat('#b8322a',.35)
    def lab(d,q,I): d.rectangle([0,0,I.width,I.height],fill='#f2f1ec');[ctext(d,40+i*72,24,t,17,'#22344a',q) for i,t in enumerate(('MAIN','Cooker','Lights','Sockets','Boiler','Shower','Spare'))]
    slab(s,(0,1.522,.0565),(0,0,1),(0,1,0),.355,.030,.001,w,r=.001,facemat=picmat(art('fuse',520,48,lab),.5));X=[-.150+i*.0415 for i in range(8)]
    slab(s,(-.150,1.455,.066),(0,0,1),(0,1,0),.046,.075,.018,w,r=.002);slab(s,(-.150,1.441,.080),A([0,-.45,1]),(0,1,0),.026,.030,.012,dn,r=.002)
    for i in range(1,7): x=-.150+i*.0520;slab(s,(x-.004,1.455,.064),(0,0,1),(0,1,0),.034,.075,.014,w,r=.002);slab(s,(x-.004,1.462,.075),A([0,.45,1]),(0,1,0),.018,.024,.010,bk,r=.002)
    h=grown(s,'dee').stand((-.22,0,.55),165);touch(h,'R',A([-.150,1.452,.094]),nrm(A([.10,.25,-1])),nrm(A([.2,-1,-.2])),'point',palmk=1.6);h.dress(headless=True);L.tag((62,24),'Mains switch off',11);L.arrow(A([-.205,1.49,.09]),A([-.205,1.42,.09]))
