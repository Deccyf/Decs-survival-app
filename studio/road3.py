# everyone who walks: people, the cart, the dog and the donkey
from road2 import *
import ex1,mv
from core2 import lathe_to
SUN='walk'
LIGHT['walk']=((-1.5,3.0,1.5),3.4,(1,.93,.82),.95)
def ground(s):
    """catches the shadow and nothing else"""
    o=s.mesh([[-6,0,-6],[6,0,-6],[6,0,6],[-6,0,6]],[[3,2,1,0]],flat('#8a8a86',.9),smooth=False);o.is_shadow_catcher=True;return o
def walk(p,ph,yaw=78,lean=5,head=(0,0,0),arms='swing',stride=.205,bob=1.):
    """one moment of a steady walk. ph runs from 0 to 1 over two steps"""
    h=p.h;F=A([math.sin(math.radians(yaw)),0,math.cos(math.radians(yaw))]);rt=np.cross(F,UPV);sw=math.sin(2*np.pi*ph);GP=rot(UPV,-6*math.cos(2*np.pi*ph))@rot(rt,-lean*.5)@RY(yaw);GC=rot(UPV,7*math.cos(2*np.pi*ph))@rot(rt,-lean)@RY(yaw);GH=rot(rt,-lean*.2)@RY(yaw+head[0])@RX(head[1])@RZ(head[2])
    leg=p.j('root')[1]-p.y0;p.root=UPV*(leg*(.962-.016*bob*math.cos(4*np.pi*ph)))-F*math.sin(math.radians(lean))*h*.10+rt*0;p.G={};p.spine(p.G,GP,GC,GH);p.go();ank=p.j('foot.L')[1]-p.y0;fl=h*.13
    for sd,q,o in(('L',1,0.),('R',-1,.5)):
        t=(ph+o)%1.;a=stride*h
        if t<.60: u=t/.60;x=a*(1-2*u);y=0;pt=16*max(0,1-u/.16) if u<.16 else (-34*max(0,(u-.62)/.38)**1.4)
        else: u=(t-.60)/.40;e=u*u*(3-2*u);x=-a+2*a*e;y=h*.052*math.sin(np.pi*min(1,u*1.05));pt=-34*(1-u)**1.2+16*max(0,(u-.55)/.45)
        ap=-rt*q*h*.036+F*x;ap[1]=ank+y
        if pt<0: ap=ap+UPV*fl*.72*math.sin(math.radians(-pt))+F*fl*.72*(1-math.cos(math.radians(pt)))
        R=rot(rt,pt);toe=nrm(F-rt*q*.12);p.leg(p.G,sd,p.at('upperleg01.'+sd),ap,F-rt*q*.05,(R@toe,R@UPV))
    p.go();[p.rest_arm(x) for x in 'LR'];p.go()
    for sd,q,o in(('L',1,-1.),('R',-1,1.)):
        S=p.at('upperarm01.'+sd);w=o*math.cos(2*np.pi*ph)
        if arms=='swing' or arms.get(sd) is None: W=S-UPV*h*(.300-.022*max(0,w))+F*h*(.115*w+.030)-rt*q*h*.040;p.hand(sd,W,nrm(-UPV+F*(.55*w+.35)),nrm(rt*q),nrm(-F-rt*q*.15),'relax',palmk=0)
        else: a=arms[sd];W=S+F*h*a[0]+UPV*h*a[1]-rt*q*h*a[2];p.hand(sd,W,A(a[3]) if len(a)>3 else None,None,nrm(-F*.4-UPV*.6-rt*q*.6),a[4] if len(a)>4 else 'grip')
    return p.go()
_TO=[None]
def TORSO():
    if _TO[0] is None: w=WG[:NB];_TO[0]=w[:,[i for i,b in enumerate(BN) if b.startswith(('spine','clavicle','breast','shoulder01','root','pelvis'))]].sum(1)>.55
    return _TO[0]
STR=dict(L=(.085,-.075,-.035,(.1,.8,-.3),'grip'),R=(.085,-.075,-.035,(.1,.8,-.3),'grip'))
PULL=dict(L=(-.10,-.330,.045,(-.5,-.8,0),'grip'),R=(-.10,-.330,.045,(-.5,-.8,0),'grip'))
def pack(s,p,c,c2,yaw,k=1.,big=True):
    """a rucksack that sits on the back and moves with it"""
    G=p.R[BI['spine01']];bk=p.lm('back');F=G@A([0,0,1.]);o0=set(bpy.data.objects);ex1.rucksack(s,(0,0,0),0,c,c2);new=[o for o in bpy.data.objects if o not in o0];R=np.stack([-(G@A([1.,0,0])),G@A([0,1.,0]),-F],1);z=(.80 if big else .62)*p.h/1.7*k;at=bk-F*.105*z-(G@A([0,1.,0]))*.40*z;M=np.eye(4);M[:3,:3]=R*z;M[:3,3]=at;C=np.array([[1,0,0,0],[0,0,-1,0],[0,1,0,0],[0,0,0,1.]]);W=Matrix((C@M@C.T).tolist())
    for o in new: o.matrix_world=W@o.matrix_world
    st=flat('#23282b',.6)
    for q in(1,-1):
        S=p.lm('shL' if q>0 else 'shR')
        P=p.P[:NB][TORSO()];up=G@A([0,1.,0]);x=G@A([1.,0,0]);cc=(p.lm('shL')+p.lm('shR'))/2;w=abs((p.lm('shL')-p.lm('shR'))@x)*.27;path=[]
        for a in np.linspace(-.25,1.25,16):   # over the shoulder, from the back to the ribs
            an=a*np.pi;d=nrm(-F*math.cos(an)+up*math.sin(an)*.9) if a<=1 else F;b=cc+x*q*w-up*(.10*p.h/1.7 if a<=1 else .10*p.h/1.7+(a-1)*.6*p.h/1.7);path.append((b,d))
        pts=[]
        for b,d in path:
            r=(P-b);l=r@d;off=np.linalg.norm(r-l[:,None]*d,axis=1);on=(off<.045*p.h/1.7)&(l>0)&(l<.30);pts.append(b+d*((l[on].max() if on.any() else .10)+.028))
        tube(s,curve(pts,40),.014*p.h/1.7,st,8)
WALK=[ # name, what they wear, how they carry themselves
('dee',dict(top='#a8342a',tr='#38465c'),dict(arms='swing',lean=9),None),
('mei',dict(top='#2f5f93',gm='jumper',tr='#3a3f49'),dict(arms=STR,lean=6),('#4f6a58','#c98a3a')),
('amir',dict(top='#6c6f4a',tr='#4a4338'),dict(arms='swing',lean=5,head=(-14,0,0)),('#7a4a2c','#4a6a78')),
('joy',dict(top='#c98a22',gm='jumper',tr='#33415a'),dict(arms='swing',lean=4,head=(16,-3,0)),('#3f5570','#a8432f')),
('tom',dict(top='#3f6f5a',gm='jumper',tr='#4a5568'),dict(arms=STR,lean=7),('#2f3a44','#c9a24a')),
('ann',dict(top='#8a4a5f',tr='#4a5a72'),dict(arms='swing',lean=4),('#6a7a4a','#c9b48a')),
('kai',dict(top='#5a6a7a',gm='jumper',tr='#2f3540'),dict(arms='swing',lean=5,head=(12,0,0)),('#a8562a','#33475a')),
('liv',dict(top='#d9cdb4',tr='#5a4a3c'),dict(arms=STR,lean=6,head=(-10,2,0)),('#35606a','#b5452f')),
('max',dict(top='#33475f',gm='jumper',tr='#6a5a44'),dict(arms='swing',lean=6),('#5a4a6a','#8a9a5a')),
('zara',dict(top='#7a6a9a',tr='#3a4250'),dict(arms='swing',lean=4,head=(10,0,0)),('#8a3f34','#5f7a86')),
('pat',dict(top='#7a8a5a',tr='#5b5f63'),dict(arms='stick',lean=8,stride=.175),('#4a4f45','#a8743c')),
('eve',dict(top='#b5542f',gm='jumper',tr='#46546a'),dict(arms='swing',lean=5,head=(-8,-2,0)),('#3a5a48','#c98a3a')),
('amir',dict(top='#445a80',tr='#3a3a40',skin='#8a5a3a',hc='#17110f'),dict(arms=STR,lean=6),('#6a5a3a','#35606a'))]
KID=[dict(skin='#eebf98',hc='#6b4426',top='#c23b2e',tr='#4a5568'),dict(skin='#8a5a3b',hc='#17110f',top='#e0a52c',tr='#3f5a70',hair='curls'),dict(skin='#d9a074',hc='#1d1411',top='#3f7fae',tr='#6a5140')]
def strip8(name,out,k,spp,x0,x1,y0,y1,draw,n=8,rest=0):
    """eight moments in a row. clothes settle once, then move with the body"""
    from PIL import Image as I;im=[];mv.STORE.clear();mv.CAP[0]=True;s=Shot();frame(s,x0,x1,y0,y1,k);PEOPLE.clear();folk.SUB[0]=1;mv.OPS[0]=None;draw(s,.12);mv.CAP[0]=False
    for i in range(n):
        s=Shot();frame(s,x0,x1,y0,y1,k);light(s,SUN,5.);s.expo=-.12;ground(s);PEOPLE.clear();draw(s,i/n);bpy.context.view_layer.update();f=f'{out[:-4]}.{i}.png';s.render(f+'.t.png',spp,s.w);grade(f+'.t.png',f);os.remove(f+'.t.png');im.append(I.open(f).convert('RGBA'));os.remove(f)
    W=I.new('RGBA',(sum(i.width for i in im),im[0].height));x=0
    for i in im: W.paste(i,(x,0));x+=i.width
    W.save(out);print('FRAME',name,flush=True)
def walker(b,out,k,spp):
    i=int(b);n,look_,how,pk=WALK[i];how=dict(how)
    def draw(s,ph):
        q=dict(how);stick=q['arms']=='stick'
        if stick: q['arms']='swing'
        p=grown(s,n,face=('talk',) if i%5==3 else (),**look_);walk(p,(ph+i*.13)%1.,**q)
        if stick:
            h=p.h;t=(ph+i*.13)%1.;S=p.at('upperarm01.R');fx=.26*math.cos(2*np.pi*t);W=S-UPV*h*.20+A([1.,0,0])*h*(.10+.07*math.cos(2*np.pi*t))+A([0,0,.05]);p.hand('R',W,nrm(A([.8,-.4,.2])),nrm(A([0,0,-1])),nrm(A([-.6,-.6,.4])),'grip');p.go();g=(p.at('finger2-1.R')+p.at('finger4-2.R'))/2;ft=A([g[0]+.10+fx*.30,max(0,.05*math.sin(2*np.pi*t+3.6)),g[2]+.03]);tube(s,[ft,g,g+(g-ft)*.13],.013,flat('#6b4a2c',.6),10)
        p.dress(frames=14)
        if pk: pack(s,p,*pk,78)
    strip8('walker'+b,out,k,spp,-26,44,-56,9,draw) if 0 else strip8('walker'+b,out,k,spp,-26,44,124,189,draw)
def kid(b,out,k,spp):
    i=int(b)
    def draw(s,ph):
        p=child(s,h=1.02,age=.09,face=('smile',),**KID[i]);walk(p,(ph+i*.3)%1.,lean=4,head=((14,-8,6)[i],0,0),stride=.19);p.dress(frames=14);i==1 and pack(s,p,'#c23b2e','#e0c44a',78,1.,False)
    strip8('kid'+b,out,k,spp,-18,30,143,188,draw)
def puller(b,out,k,spp):
    def draw(s,ph): p=grown(s,'dee',top='#a8342a',tr='#38465c');walk(p,ph,lean=13,arms=PULL,stride=.19);p.dress(frames=14)
    strip8('puller',out,k,spp,-26,44,124,189,draw)
EXTRA.update(walker=walker,kid=kid,puller=puller)
# ---------------------------------------------------------------- the cart
WR=.435
def wheel(s,c,r=WR,m=None,a=0):
    wd=scanned('WoodFloor034',.5,tint='#a07a4c');ir=flat('#4a4540',.45,metal=.8);n=72;t=np.linspace(0,2*np.pi,n+1);z=c[2]
    def ring(r0,r1,w,mm):
        V=[];q=np.linspace(0,2*np.pi,n,endpoint=False);pr=((r0,-w),(r1,-w),(r1,w),(r0,w));
        for R_,zz in pr: V+=[(c[0]+R_*math.cos(e),c[1]+R_*math.sin(e),z+zz) for e in q]
        F=[[k*n+i,k*n+(i+1)%n,((k+1)%4)*n+(i+1)%n,((k+1)%4)*n+i] for k in range(4) for i in range(n)];s.mesh(V,F,mm,smooth=False,bevel=.004)
    ring(r-.012,r,.030,ir);ring(r-.075,r-.012,.028,wd);lathe_to(s,[(0,-.07),(.035,-.07),(.040,-.055),(.062,-.045),(.070,0),(.062,.045),(.040,.055),(.035,.07),(0,.07)],A(c),A([0,0,1.]),wd,40);lathe_to(s,[(0,.07),(.028,.07),(.026,.082),(0,.084)],A(c),A([0,0,1.]),ir,30)
    for i in range(12): e=a+i/12*2*np.pi;d=A([math.cos(e),math.sin(e),0]);tube(s,[A(c)+d*.055,A(c)+d*.20,A(c)+d*(r-.065)],[.020,.017,.019],wd,10)
def cartbody(s):
    wd=scanned('WoodFloor034',.9,tint='#9a6f42');dk=scanned('WoodFloor034',.7,tint='#7a5432');ir=flat('#3a3633',.45,metal=.8);L_,W,y0,H=2.30,1.02,.66,.46
    s.box((0,y0,0),(L_,.05,W),dk)
    for q in(-1,1):
        for i in range(3): s.box((0,y0+.10+i*.150,q*(W/2)),(L_,.132,.028),wd,bevel=.006)
        [s.box((x,y0+.23,q*(W/2+.030)),(.06,.52,.036),dk,bevel=.006) for x in(-1.08,-.36,.36,1.08)]
    for q in(-1,1):
        for i in range(3): s.box((q*(L_/2),y0+.10+i*.150,0),(.028,.132,W),wd,bevel=.006)
    [s.box((.0,y0-.06,q*.36),(L_+.1,.08,.07),dk) for q in(-1,1)];[s.box((x,y0-.13,0),(.07,.09,W+.14),dk) for x in(-.62,.52)];[tube(s,[(x,WR,-W/2-.20),(x,WR,W/2+.20)],.020,ir,14) for x in(-.62,.52)];[s.box((x,y0-.21,q*.40),(.10,.16,.06),dk) for x in(-.62,.52) for q in(-1,1)]
def goods(s,tent=False):
    y=.69;can=flat('#3f7f9f',.35,coat=.2)
    s.model('wooden_crate_01' if 'wooden_crate_01' in IDX else 'cardboard_box_01',(-.90,y,.22),4,size=.40);s.model('cardboard_box_01',(-.86,y,-.24),-8,size=.42);s.model('cardboard_box_01',(-.90,y+.37,.05),12,size=.34)
    for i,z in enumerate((.30,-.05,-.36)):   # water cans
        x=1.0;w=A([x,y,z]);s.box((x,y+.19,z),(.17,.36,.27),can,bevel=.03);tube(s,curve([(x,y+.37,z-.09),(x,y+.43,z-.06),(x,y+.43,z+.04),(x,y+.37,z+.07)],16),.014,can,8);lathe(s,[(0,0),(.028,0),(.028,.03),(0,.034)],(x,y+.365,z+.10),flat('#e8e6df',.4))
    folded(s,(-.87,y+.62,.05),16,.34,.28,.08,'#a8432f',3) if 'folded' in globals() else None
    roll(s,(-1.05,y+.55,.46),(-.62,y+.55,.46),.075,blankmat('#3f6f5a'))
def shafts(s,to):
    dk=scanned('WoodFloor034',.7,tint='#7a5432')
    for q in(-1,1): tube(s,curve([(1.10,.62,q*.34),(1.5,.70,q*.33),(to[0],to[1],q*.30)],20),.026,dk,12)
    tube(s,[(to[0]-.02,to[1],-.34),(to[0]-.02,to[1],.34)],.022,dk,12)
CART=(-72,82,112,190)
def holdall(objs): 
    for o in objs: o.is_holdout=True
def cart(b,out,k,spp):
    """body: the cart on its own. kidN: one child sitting in it. tent: a rolled tent. wheel: one wheel. hand/donkey: the shafts"""
    s=Shot()
    if b=='wheel': frame(s,-13,13,-13+168,13+168,k);s.cam((0,EYE,D0),(0,EYE,0),F0/26*36);c=s.co.data;c.shift_x=0;c.shift_y=(HZ-168)/26;yy=EYE-(168-HZ)/F0*D0;light(s,SUN,5.);wheel(s,(0,yy,0));shoot(s,out,spp);return
    frame(s,*CART,k);light(s,SUN,5.);s.expo=-.10;b4=set(bpy.data.objects);PEOPLE.clear();folk.SUB[0]=1;z0=0.
    cartbody(s);goods(s)
    if b in('hand','donkey'): shafts(s,(1.92,.86) if b=='hand' else (2.4,.80))
    for x in(-.62,.52): wheel(s,(x,WR,-.66),a=.2)
    if b=='body':
        g=ground(s);w0=set(bpy.data.objects);[wheel(s,(x,WR,.66)) for x in(-.62,.52)]
        for o in bpy.data.objects:
            if o not in w0: o.visible_camera=False
        shoot(s,out,spp);return
    base=[o for o in bpy.data.objects if o not in b4 and o.type in('MESH','CURVES')];holdall(base)
    if b in('hand','donkey'):
        for o in base: bpy.data.objects.remove(o)
        shafts(s,(1.92,.86) if b=='hand' else (2.4,.80));shoot(s,out,spp);return
    if b=='tent': roll(s,(-.62,1.30,-.30),(.72,1.30,-.30),.12,blankmat('#2f7a5a'));[tube(s,[A([x,1.30+.123*math.cos(t),-.30+.123*math.sin(t)]) for t in np.linspace(0,6.28,24)],.009,flat('#22282b',.6),6) for x in(-.3,.4)];shoot(s,out,spp);return
    i=int(b[3:]);d=[dict(skin='#d9a074',hc='#1d1411',top='#e0a52c'),dict(skin='#f0c5a0',hc='#a8642c',top='#c23b2e',hair='baby'),dict(skin='#8a5a3b',hc='#17110f',top='#3f9a7a',hair='curls'),dict(skin='#eebf98',hc='#6b4426',top='#3f7fae')][i]
    p=child(s,h=.90,age=.05,face=(('smile',.8),),tr='#5a6a80',**d).sit((-.46+i*.36,.83,.10 if i%2 else .02),(20,-12,34,8)[i],lean=(4,-3,6,2)[i],head=((-10,-6,6),(8,-10,-5),(-16,-4,0),(12,-8,4))[i],legs='floor' if 0 else 'chair')
    for sd in 'LR': p.hand(sd,p.at('lowerleg01.'+sd)+A([0,.05,.02]),None,-UPV,None,'relax')
    if i==1: p.hand('R',p.lm('shR')+A([-.10,.20,.10]),A([-.2,1,.1]),A([0,0,1]),None,'open')
    p.go();p.dress(floor=None,frames=14,shoes=False);shoot(s,out,spp)
EXTRA['cart']=cart
