# the places on the way: each one stands about 70 m back from the road
from road4 import *
from lg1 import barkm
_mesh0=Shot.mesh
def _pad(F): return F if hasattr(F,'dtype') or len({len(f) for f in F})<2 else [list(f)+[f[-1]]*(4-len(f)) for f in F]
def _mesh1(s,V,F,mat,uv=None,T=None,**k): return _mesh0(s,V,_pad(F),mat,uv,None if T is None else _pad(T),**k)
Shot.mesh=_mesh1
SX0,SX1,SY0,SY1=-108,108,34,150
D1=73.;ZB=D0-D1;UX=D1/F0            # one drawing unit is 19 cm out there
ux=lambda u,d=D1:u/F0*d
def T_(n,sz,tint=None,**k):
    return scanned(n,sz,tint=tint,**k)
def wallm(k):
    return {'red':lambda:T_('brick_wall_001',2.2),'dark':lambda:T_('brick_wall_001',2.2,'#7a4a36',tf=.5),'buff':lambda:T_('brick_wall_001',2.2,'#b89468',tf=.75),'white':lambda:T_('white_bricks' if 0 else 'beige_wall_001',3.,'#e6e0d2',tf=.9),'cream':lambda:T_('beige_wall_001',3.,'#dccfae',tf=.85),'stone':lambda:T_('castle_brick_01',3.4,'#c9bda2',tf=.6),'rag':lambda:T_('castle_brick_07' if 'castle_brick_07' in IDX else 'castle_brick_01',3.2,'#a89f8a',tf=.6),'black':lambda:T_('WoodFloor034',2.2,'#2a2724',tf=.95)}[k]()
def roofm(k): return {'tile':lambda:T_('clay_roof_tiles',2.6,'#8a4a32',tf=.45),'slate':lambda:T_('grey_roof_tiles',2.6,'#555c64',tf=.6),'brown':lambda:T_('clay_roof_tiles',2.6,'#6a4a38',tf=.7)}[k]()
WH=lambda:flat('#ece8de',.5,coat=.1)
def quad(s,P,m,uvk=1.): P=A(P);u=nrm(P[1]-P[0]);n=nrm(np.cross(P[1]-P[0],P[-1]-P[0]));v=np.cross(n,u);uv=[[float((p-P[0])@u),float((p-P[0])@v)] for p in P];return s.mesh(P,[list(range(len(P)))],m,uv,[list(range(len(P)))],smooth=False)
def window(s,x,y,z,w,h,lit=0,bars=(2,2),fr=None,sill=True):
    fr=fr or WH();s.box((x,y,z+.02),(w,h,.03),flat('#ffcf80',.3,emit=lit) if lit else flat('#0f151a',.06,coat=1.),bevel=0);[s.box((x+q*w/2,y,z+.06),(.10,h+.10,.10),fr) for q in(-1,1)];[s.box((x,y+q*h/2,z+.06),(w+.10,.10,.10),fr) for q in(-1,1)];[s.box((x-w/2+w*i/bars[0],y,z+.05),(.045,h,.05),fr) for i in range(1,bars[0])];[s.box((x,y-h/2+h*i/bars[1],z+.05),(w,.045,.05),fr) for i in range(1,bars[1])];sill and s.box((x,y-h/2-.10,z+.10),(w+.30,.10,.24),flat('#cfc7b6',.8))
def chimney(s,x,y,z,m,h=1.5,w=.95,pots=2): s.box((x,y+h/2,z),(w,h,.60),m);s.box((x,y+h+.05,z),(w+.14,.14,.74),m);[lathe(s,[(0,0),(.14,0),(.12,.45),(.09,.45),(.09,.40)],(x+(i-(pots-1)/2)*.36,y+h+.12,z),flat('#b0653f',.8),20) for i in range(pots)]
def eaves(s,x,z,w,d,h,rh,wall,roof,ov=.35):
    """a plain house whose roof slopes towards us"""
    a,b=x-w/2,x+w/2;quad(s,[(a,0,z),(b,0,z),(b,h,z),(a,h,z)],wall);[quad(s,[(q,0,z-d) if q==a else (q,0,z),(q,0,z) if q==a else (q,0,z-d),(q,h,z) if q==a else (q,h,z-d),(q,h+rh,z-d/2),(q,h,z-d) if q==a else (q,h,z)],wall) for q in(a,b)];quad(s,[(b,0,z-d),(a,0,z-d),(a,h,z-d),(b,h,z-d)],wall)
    e=ov*rh/(d/2);s.mesh([(a-.12,h-e,z+ov),(b+.12,h-e,z+ov),(b+.12,h+rh,z-d/2),(a-.12,h+rh,z-d/2),(b+.12,h-e,z-d-ov),(a-.12,h-e,z-d-ov)],[[0,1,2,3],[3,2,4,5]],roof,smooth=False,solid=.12);s.box((x,h-e+.02,z+ov+.03),(w+.24,.10,.12),flat('#e9e5da',.5));s.box((x,h+rh+.04,z-d/2),(w+.24,.14,.24),roof)
def gable(s,x,z,w,d,h,rh,wall,roof,ov=.35,tim=False):
    a,b=x-w/2,x+w/2;quad(s,[(a,0,z),(b,0,z),(b,h,z),(x,h+rh,z),(a,h,z)],wall);quad(s,[(a,0,z-d),(a,0,z),(a,h,z),(a,h,z-d)],wall);quad(s,[(b,0,z),(b,0,z-d),(b,h,z-d),(b,h,z)],wall);e=ov*rh/(w/2);s.mesh([(a-ov,h-e,z+ov),(x,h+rh,z+ov),(x,h+rh,z-d),(a-ov,h-e,z-d),(b+ov,h-e,z+ov),(b+ov,h-e,z-d)],[[0,1,2,3],[1,4,5,2]],roof,smooth=False,solid=.12)
    for q in(-1,1): P=A([(x+q*(w/2+ov),h-e,z+ov+.03),(x,h+rh,z+ov+.03)]);tube(s,P,.09,flat('#e9e5da',.5),6)
    if tim:
        dk=flat('#2f2721',.8);[s.box((x+q*w*.16,h+rh*.28,z+.04),(.12,rh*.62*(1-abs(q)*.22),.05),dk) for q in(-2,-1,0,1,2) if abs(q)<3];s.box((x,h-.02,z+.05),(w,.16,.06),dk)
def door(s,x,z,c,w=1.,h=2.1,y=.18): s.box((x,y+h/2,z+.03),(w,h,.06),flat(c,.35,coat=.4),bevel=.01);[s.box((x+q*(w/2+.06),y+h/2,z+.05),(.12,h+.12,.12),WH()) for q in(-1,1)];s.box((x,y+h+.06,z+.05),(w+.24,.12,.12),WH());s.box((x,y/2,z+.35),(w+.4,y,.7),flat('#b9b2a4',.9))
def bay(s,x,z,w,h,wall,lit=0,roof=None):
    """a three-sided bay window"""
    d=.85;P=[(x-w/2,z),(x-w*.30,z+d),(x+w*.30,z+d),(x+w/2,z)];fr=WH()
    for (a,b),(c,e) in zip(P[:-1],P[1:]):
        quad(s,[(a,0,b),(c,0,e),(c,1.0,e),(a,1.0,b)],wall);n=nrm(A([-(e-b)*-1 if 0 else (b-e),0,(c-a)]));n=n if n[2]>=0 else -n;q=n*.03;quad(s,[(a+q[0],1.0,b+q[2]),(c+q[0],1.0,e+q[2]),(c+q[0],h,e+q[2]),(a+q[0],h,b+q[2])],flat('#ffcf80',.3,emit=lit) if lit else flat('#0f151a',.06,coat=1.))
    for a,b in P: s.box((a,(1.0+h)/2,b),(.13,h-1.0,.13),fr)
    for y_ in(1.0,h,h*.72+.28): tube(s,[(a,y_,b+.02) for a,b in P],.07,fr,6)
    s.mesh([(a,h+.05,b+.10 if b>z else b) for a,b in P]+[(x-w*.26,h+.62,z),(x+w*.26,h+.62,z)],[[0,1,4],[1,2,5,4],[2,3,5]],roof or roofm('slate'),smooth=False,solid=.06)
def water(s,u0,u1,d0,d1,c='#2f4a55',ripple=1.):
    w=Mat('w');b=w.bump(w.noise(1.1,4),.35*ripple,.05);w.I['Base Color'].default_value=(*lin(hx(c)),1);w.I['Roughness'].default_value=.10;w.L(b,w.I['Normal']);n=60;V=[];rs=np.random.RandomState(3)
    a=np.linspace(0,2*np.pi,n,endpoint=False);dm,dr=(1/d0+1/d1)/2,(1/d0-1/d1)/2
    for e in a: k=1+rs.normal()*.02;D=1/(dm+dr*math.sin(e)*k*(abs(math.sin(e))**-.35 if abs(math.sin(e))>.05 else 1) if 0 else dm+dr*np.sign(math.sin(e))*abs(math.sin(e))**.55*k);u=(u0+u1)/2+(u1-u0)/2*np.sign(math.cos(e))*abs(math.cos(e))**.6*k;V.append((u/F0*D,.03,D0-D))
    s.mesh(V,[list(range(n))][::1],w.m,smooth=False)
def reeds(s,u0,u1,d,n=900,h=.9,c=('#6f8a3c','#93934e'),seed=1):
    rs=np.random.RandomState(seed);D=d+rs.uniform(-1.2,1.2,n);x=rs.uniform(u0,u1,n)/F0*D;t=np.linspace(0,1,4)[None,:];hh=h*rs.uniform(.4,1.2,n);b=rs.normal(size=(n,2))*.22;P=np.stack([x[:,None]+b[:,:1]*t**2,hh[:,None]*t,(D0-D)[:,None]+b[:,1:]*t**2],2);[folk.strands(s,P[q::2],.022,.004,flat(cc,.7)) for q,cc in enumerate(c)]
def lamp(s,x,z): tube(s,[(x,0,z),(x,4.4,z)],.06,flat('#22282b',.5),10);s.box((x,4.7,z),(.34,.50,.34),flat('#cfd6d6',.1,trans=.3));s.box((x,5.0,z),(.42,.10,.42),flat('#22282b',.5))
def terrace(s,x0,n,z,w=5.4,walls=('red','dark','buff'),rf='slate',doors=('#1f4a3f','#7a2a22','#2a3f66','#c9a227'),lit=1,h=5.6):
    for i in range(n):
        x=x0+(i-(n-1)/2)*w;wl=wallm(walls[i%len(walls)]);eaves(s,x,z,w+.02,8.5,h,2.7,wl,roofm(rf));door(s,x+w*.27,z,doors[i%4]);bay(s,x-w*.17,z,2.7,2.65,wl,1.0 if i==lit else 0);window(s,x-w*.20,4.25,z,1.25,1.5,0,(2,2));window(s,x+w*.25,4.25,z,1.05,1.5,0.9 if i==(lit+2)%n else 0,(2,2));chimney(s,x+w/2-.1,h+1.6,z-4.25,wl,1.9);s.box((x,.45,z+3.0),(w-1.6,.9,.24),wl);s.box((x,.93,z+3.),(w-1.6,.08,.32),flat('#b9b2a4',.9))
def bushes(s,L_,season='summer',H=1.5,W=2.6,seed=71):
    K=[bushmesh(s,seed+q,season,H,W,9000,.075) for q in range(2)];[park(o) for o in K]
    for i,(x,z,k) in enumerate(L_): plant(s,K[i%2],(x,-.05,z),i*77,k)
def trees(s,L_,season='summer',H=9,seed=81,shape='oak',leaves=26000):
    K=[treemesh(s,seed+q*3,season,H,shape,leaves,.17) for q in range(2)];[park(o) for o in K]
    for i,(x,z,k) in enumerate(L_): plant(s,K[i%2],(x,-.1,z),i*67,k)
def arcade(s,xs,y0,y1,z,d,m,top,r,spring):
    """a wall with round arches through it"""
    for i,(a,b) in enumerate(zip(xs[:-1],xs[1:])):
        c=(a+b)/2;t=np.linspace(np.pi,0,25);R=(b-a)/2*r;arc=[(c+R*math.cos(e),spring+R*math.sin(e)) for e in t];P=[(a,y0),(c-R,y0)]+arc+[(c+R,y0),(b,y0),(b,y1),(a,y1)]
        for zz,fl in((z,1),(z-d,-1)): # front and back, as strips so it stays clean
            Q=[(a,y0),(c-R,y0),(c-R,spring),(a,spring)];s.mesh([(p[0],p[1],zz) for p in Q],[[0,1,2,3][::fl]],m,[[p[0]/3,p[1]/3] for p in Q],[[0,1,2,3][::fl]],smooth=False);Q=[(c+R,y0),(b,y0),(b,spring),(c+R,spring)];s.mesh([(p[0],p[1],zz) for p in Q],[[0,1,2,3][::fl]],m,[[p[0]/3,p[1]/3] for p in Q],[[0,1,2,3][::fl]],smooth=False)
            up=[(a+(b-a)*(j/24),y1) for j in range(25)];lo=[(a,spring)]+[(p) for p in arc]+[(b,spring)];up=[(a,y1)]+[(p[0],y1) for p in arc]+[(b,y1)];V=[(p[0],p[1],zz) for p in lo+up];n=len(lo);s.mesh(V,[[j,j+1,n+j+1,n+j][::fl] for j in range(n-1)],m,[[p[0]/3,p[1]/3] for p in lo+up],[[j,j+1,n+j+1,n+j][::fl] for j in range(n-1)],smooth=False)
        L_=[(c-R,y0)]+arc+[(c+R,y0)];n=len(L_);s.mesh([(p[0],p[1],z) for p in L_]+[(p[0],p[1],z-d) for p in L_],[[j,j+1,n+j+1,n+j] for j in range(n-1)],top,smooth=False)
        tube(s,[(c+(R+.18)*math.cos(e),spring+(R+.18)*math.sin(e),z+.03) for e in t],.13,top,6)
def plane_(s,x,z,yaw,c,k=1.):
    """an airliner in a made-up livery"""
    o0=set(bpy.data.objects);w=flat('#eef1f3',.25,coat=.6);g=flat('#c3cbd1',.35,metal=.3);cc=flat(c,.3,coat=.5);n=48;prof=[(0,-18.6),(.35,-18.3),(.95,-17.4),(1.55,-15.8),(1.9,-13.8),(1.98,-12),(1.98,6),(1.85,9),(1.45,12.5),(.85,16),(.3,18.6),(0,18.9)];V=[];a=np.linspace(0,2*np.pi,n,endpoint=False)
    for r,l in prof: up=max(0,(l-6)/13)*1.25;V+=[(-l,3.4+up+r*math.sin(e),r*math.cos(e)) for e in a]
    s.mesh(V,[[i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j] for i in range(len(prof)-1) for j in range(n)],w,sub=1)
    def foil(P,t,m): P=A(P);n_=nrm(np.cross(P[1]-P[0],P[3]-P[0]));s.mesh(np.concatenate([P+n_*A(t)[:,None],P-n_*A(t)[:,None]]),[[0,1,2,3],[7,6,5,4],[0,4,5,1],[1,5,6,2],[2,6,7,3],[3,7,4,0]],m,smooth=False,bevel=.05)
    for q in(-1,1):
        foil([(3.5,2.6,q*1.6),(-3.2,2.6,q*1.6),(-8.6,3.7,q*17),(-6.9,3.7,q*17)],[.32,.28,.06,.06],g);foil([(-14.2,4.7,q*.5),(-17.2,4.8,q*.5),(-18.4,5.2,q*6),(-17.0,5.2,q*6)],[.14,.12,.05,.05],g);lathe_to(s,[(0,0),(.78,0),(1.0,.3),(1.05,1.6),(.80,3.2),(.45,3.9),(0,4.1)],A([2.6,1.65,q*5.6]),A([-1.,0,0]),w,40);lathe_to(s,[(0,.02),(.78,.02)],A([2.62,1.65,q*5.6]),A([-1.,0,0]),flat('#23282c',.5),40)
        [lathe_to(s,[(0,-.22),(.55,-.22),(.62,-.1),(.62,.1),(.55,.22),(0,.22)],A([xx,.62,q*zz]),A([0,0,1.]),flat('#1d2022',.8),30) for xx,zz in((-1.5,2.7),(11.5,.35))];tube(s,[(-1.5,.6,q*2.7),(-1.5,2.4,q*2.5)],.14,g,8)
        [s.box((xx,4.15,q*1.93),(.26,.38,.05),flat('#1b2329',.1,coat=1.),bevel=.03) for xx in np.arange(-11,12,.82)];s.box((0,3.52,q*1.995),(27,.16,.03),cc,bevel=0)
    tube(s,[(11.5,.6,0),(11.5,2.2,0)],.12,g,8);foil([(-12.6,5.2,0),(-17.6,5.6,0),(-19.2,11.2,0),(-16.8,11.2,0)],[.20,.16,.06,.06],cc);[s.box((16.55-i*.0,4.35,q*(.55+0)),(.05,.42,.62),flat('#141a1f',.08,coat=1.),bevel=.02) for i in range(1) for q in(-1,1)]
    M=np.eye(4);M[:3,:3]=RY(yaw)*k;M[:3,3]=(x,0,z);C=np.array([[1,0,0,0],[0,0,-1,0],[0,1,0,0],[0,0,0,1.]]);W=Matrix((C@M@C.T).tolist())
    for o in bpy.data.objects:
        if o not in o0: o.matrix_world=W@o.matrix_world
def stop(b,out,k,spp):
    nm,_,se=b.partition('-');se=se or 'summer';s=Shot();frame(s,SX0,SX1,SY0,SY1,k);light(s,'summer',2.5);s.expo=-.10;z=ZB;gs=s.mesh([[-60,0,-30],[60,0,-30],[90,0,-400],[-90,0,-400]],[[0,1,2,3]],flat('#7a7a5a',.95),smooth=False);gs.is_shadow_catcher=True;hz_=1500;rs=np.random.RandomState(3)
    if nm=='start': terrace(s,-1,6,z);lamp(s,-13,z+5.5);lamp(s,8,z+5.5);bushes(s,[(-18.5,z+3,1.),(16.5,z+3,1.1),(3,z+3.3,.5)]);trees(s,[(-19,z-9,1.),(19.5,z-6,1.1)])
    elif nm=='blk':
        for i in range(3):
            x=(i-1)*12.6;wl=wallm(('white','cream','white')[i]);rf=roofm(('tile','brown','tile')[i]);eaves(s,x,z,11.2,8.5,5.4,3.3,wl,rf)
            for q in(-1,1): gable(s,x+q*3.3,z+1.0,3.9,2.6,5.3,1.8,wl,rf,.25,True);bay(s,x+q*3.3,z+1.0,3.0,2.6,wallm('red'),1.0 if (i,q)==(1,-1) else 0,rf);window(s,x+q*3.3,4.1,z+1.0,2.1,1.35,0.9 if (i,q)==(2,1) else 0,(3,1));door(s,x+q*.95,z,('#7a2a22','#1f4a3f','#2a3f66')[(i+(q>0))%3]);window(s,x+q*.9,4.2,z,.8,1.1,0,(1,2))
            chimney(s,x,5.4+2.6,z-4.2,wallm('red'),1.8,1.3,4)
        bushes(s,[(x,z+5+(j%2)*.4,rs.uniform(.55,.8)) for j,x in enumerate(np.arange(-19,20,2.1)) if abs((x%12.6)-6.3)>1.2]);trees(s,[(-20,z-10,.9),(20,z-8,1.)])
    elif nm=='rut':
        st=wallm('stone');s2=flat('#d8cdb4',.85);water(s,-106,106,55,150,'#38545f',.8);zc=D0-92;b_=lambda c,q,m=st,**kw:s.box((c[0]+4,c[1],c[2]+zc),q,m,**kw)
        s.mesh(*lump_((0,-.6,zc+.6),15.5,np.random.RandomState(1),40),T_('castle_brick_01',2.,'#8f8a7a',tf=.6));b_((0,4.2,0),(17,8.4,9));b_((0,8.6,0),(17.8,.5,9.8),s2);s.mesh([(4-8.9,8.8,zc+4.9),(4+8.9,8.8,zc+4.9),(4+8.9,10.6,zc),(4-8.9,10.6,zc),(4+8.9,8.8,zc-4.9),(4-8.9,8.8,zc-4.9)],[[0,1,2,3],[3,2,4,5]],roofm('slate'),smooth=False,solid=.15)
        for i in range(5): x=-6.8+i*3.4;b_((x,5.0,4.5),(1.35,3.6,.16),flat('#12181c',.08,coat=1.));lathe_to(s,[(0,0),(.675,0),(.675,.10),(0,.10)],A([x+4,6.8,zc+4.5]),A([0,0,1.]),flat('#12181c',.08,coat=1.),40);[b_((x+q*1.0,4.4,4.56),(.34,7.6,.2),s2) for q in(-1.35+.0,1.35)]
        b_((-11.6,5.4,0),(6.2,10.8,6.2));b_((-11.6,10.95,0),(6.9,.5,6.9),s2);lathe(s,[(0,0),(3.5,0),(3.5,.45),(3.3,.5)],(4-14.7,8.2 if 0 else 0,zc),s2,48);[lathe(s,[(.30,0),(.24,.2),(.21,6.4),(.32,6.7),(0,6.7)],(4-14.7+3.0*math.cos(a),.5,zc+3.0*math.sin(a)),s2,20) for a in np.linspace(np.pi/2,np.pi*1.5,6)];lathe(s,[(0,7.2),(3.5,7.2),(3.5,7.9),(0,8.6)],(4-14.7,0,zc),s2,48)
        cx=4-11.6;lathe(s,[(0,11.2),(2.7,11.2),(2.7,12.2),(2.1,12.25),(0,12.25)],(cx,0,zc),s2,48);[lathe(s,[(.22,0),(.18,.15),(.16,3.4),(.24,3.6),(0,3.6)],(cx+2.05*math.cos(a),12.2,zc+2.05*math.sin(a)),s2,16) for a in np.linspace(0,2*np.pi,10,endpoint=False)];lathe(s,[(0,12.2),(1.3,12.2),(1.3,15.8),(0,15.8)],(cx,0,zc),st,40);lathe(s,[(0,15.75),(2.6,15.75),(2.6,16.4),(2.2,16.5),(2.0,17.3),(1.4,18.0),(.6,18.5),(.12,18.7),(.12,19.6),(0,19.7)],(cx,0,zc),s2,48);reeds(s,-104,-60,57,700);reeds(s,50,104,57,900)
    elif nm=='nene':
        st=wallm('stone');water(s,-108,108,54,120,'#3a5550',.7);xs=np.linspace(-23,23,7);zz=D0-84;arcade(s,xs,-.3,6.6,zz,5,st,flat('#cbbfa4',.85),.80,2.2);s.box((0,6.75,zz-2.5),(47,.35,5.6),flat('#cbbfa4',.85));[s.box((0,7.4,zz-q),(47,1.1,.45),st) for q in(.1,4.9)];s.box((0,8.0,zz-.1),(47,.16,.62),flat('#cbbfa4',.85))
        for x in xs[1:-1]: s.mesh([(x-.75,-.3,zz),(x,-.3,zz+1.6),(x+.75,-.3,zz),(x-.75,3.0,zz),(x,3.0,zz+1.6),(x+.75,3.0,zz),(x,4.0,zz)],[[0,1,4,3],[1,2,5,4],[3,4,6],[4,5,6]],st,smooth=False)
        reeds(s,-108,-40,56,1100);reeds(s,30,108,56,1300,1.1,seed=2);trees(s,[(-19,D0-98,1.),(17,D0-104,1.2),(23,D0-96,.9)]);bushes(s,[(-22,D0-80,1.2),(22,D0-80,1.3)])
    elif nm=='hunt':
        cs=('#b8392c','#2f6596','#c98a22','#2a7a58','#8a4a7a');eaves(s,2,z-9,26,9,8.2,3,wallm('red'),roofm('tile'));[window(s,2-10.5+i*3.5,6.2,z-9,1.3,2.0,0,(3,4)) for i in range(7)];[window(s,2-10.5+i*3.5,2.6,z-9,1.3,2.2,0.9 if i==2 else 0,(3,4)) for i in range(7) if i!=3];door(s,2,z-9,'#1f3a34',1.6,2.8);lathe(s,[(0,0),(1.3,0),(1.3,1.6),(1.6,1.7),(1.2,2.6),(.3,3.4),(.1,4.6),(0,4.7)],(2,11,z-13.5),WH(),32);[chimney(s,x,9.3,z-13.5,wallm('red'),2.4,1.2,3) for x in(-9.5,13.5)]
        for i in range(5):
            x=-15.4+i*7.7;zz=z+3.4;m=flat(cs[i],.8);w=flat('#efeae0',.8);[tube(s,[(x+q*2.5,0,zz+r),(x+q*2.5,2.5 if r>0 else 3.2,zz+r)],.05,flat('#8a8f92',.4,metal=1),8) for q in(-1,1) for r in(1.3,-1.3)]
            for j in range(10): a,b_=x-2.9+j*.58,x-2.9+(j+1)*.58;s.mesh([(a,2.35,zz+1.9),(b_,2.35,zz+1.9),(b_,3.35,zz-1.4),(a,3.35,zz-1.4),(a,2.0,zz+1.95),(b_,2.0,zz+1.95)],[[0,1,2,3],[4,5,1,0]],m if j%2 else w,smooth=False,solid=.02)
            s.box((x,.85,zz+.5),(5.,.10,1.5),flat('#a8804e',.7));s.box((x,.42,zz+1.2),(5.,.84,.06),m)
            for j in range(7):
                q=x-2.1+j*.7;s.box((q,1.0,zz+.7),(.58,.22,.9),flat('#9a7040',.8));cc=('#c8421f','#6f9a34','#d9a227','#8a3a5a','#e0c04a','#4f7f2f','#d0662a')[(i+j)%7];[ball(s,(q+rs.uniform(-.2,.2),1.15+rs.uniform(0,.06),zz+.7+rs.uniform(-.32,.36)),.095,flat(cc,.45)) for _ in range(12)]
        for i,(n,x,zz,yw,tp) in enumerate((('joy',-11.6,4.,160,'#c98a22'),('pat',-3.6,6.4,200,'#7a8a5a'),('liv',4.2,6.6,150,'#a8342a'),('amir',11.6,4.1,190,'#2f5f93'))): PEOPLE.clear();p=grown(s,n,top=tp).stand((x,0,z+zz),yw,step=.2);p.dress(sim=False,quick=True,dens=.3)
    elif nm=='roy':
        g=T_('forrest_ground_01',3.,{'summer':'#6a7a34'}.get(se,'#6a7a34'),tf=.75);n=90;xs=np.linspace(-34,34,n);zs=np.linspace(z+4,z-60,50);X,Z=np.meshgrid(xs,zs);nzz=noiseg(X.shape,(4,7),5);H=4.2*np.exp(-np.abs((X-7)/25)**3)*np.clip((z+4-Z)/24,0,1)**1.3+nzz*.12*np.clip((z+4-Z)/6,0,1)-.02;V=np.stack([X,H,Z],2).reshape(-1,3);i=np.arange(n*50).reshape(50,n);F=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],2).reshape(-1,4);s.mesh(V,F,g,V[:,[0,2]]/3,F)
        hh=lambda x,zz:float(4.2*math.exp(-abs((x-7)/25)**3)*min(1,max(0,(z+4-zz)/24))**1.3);pth=[(-12+26*t+3*math.sin(t*7),z+3-29*t) for t in np.linspace(0,1,40)];s.mesh([(a+q*(.75),hh(a,b)+.10,b) for a,b in pth for q in(-1,1)],[[2*j,2*j+1,2*j+3,2*j+2] for j in range(39)],flat('#ddd6bd',.95),smooth=False)
        cz=z-27;y=4.1;fl=wallm('rag');cx=5;o0=set(bpy.data.objects);eaves(s,cx+7.5,cz,12,7,4.6,3.6,fl,roofm('tile'));[window(s,cx+3.2+i*2.8,2.7,cz,.9,2.0,0,(2,3),flat('#cfc6b0',.8)) for i in range(4)];s.box((cx-1.6,6.,cz-3.4),(6,12,6.4),fl);[s.box((cx-1.6+q*3.0,5.4,cz-.2),(.7,10.8,.8),fl) for q in(-1,1)];window(s,cx-1.6,9.2,cz-.2,1.0,2.2,0,(2,3),flat('#cfc6b0',.8));window(s,cx-1.6,4.2,cz-.2,1.3,2.8,0,(3,3),flat('#cfc6b0',.8));[s.box((cx-1.6+q,12.3,cz-.35),(.8,.8,.5),fl) for q in(-2.6,-1.3,0,1.3,2.6)];s.box((cx-1.6,12.05,cz-3.4),(6.4,.3,6.8),flat('#cfc6b0',.8));lathe(s,[(1.7,12.2),(.9,13.6),(.08,16.6),(0,16.7)],(cx-1.6,0,cz-3.4),flat('#6b747b',.5,metal=.3),8,smooth=False);tube(s,[(cx-1.6,16.6,cz-3.4),(cx-1.6,17.6,cz-3.4)],.05,flat('#c9a24a',.3,metal=1),6)
        for o in bpy.data.objects:
            if o not in o0: o.matrix_world=Matrix.Translation(B((0,y-.3,0)))@o.matrix_world
        K=[treemesh(s,81,'summer',8,'oak',24000,.16),treemesh(s,87,'evergreen',7,'ash',20000,.13)];[park(o) for o in K];[plant(s,K[j],(x,hh(x,zz)-.1,zz),x*31,kk) for x,zz,kk,j in((-10,z-14,1.,0),(-15,z-6,.9,0),(20.5,z-12,1.1,0),(-3,z-22,1.1,1),(18,z-20,1.2,1),(24,z-4,.9,0))]
    elif nm=='stn':
        cc=flat('#d3d8da',.5);gl=flat('#1c2a33',.06,coat=1.);x=ux(76,310)-13;zz=D0-310;lathe(s,[(0,0),(3.2,0),(2.6,3),(2.4,40),(3.4,43),(0,43)],(x+13,0,zz),cc,40);lathe(s,[(0,43),(5.2,43),(5.6,44),(4.9,44.2),(5.9,48.2),(0,48.2)],(x+13,0,zz),gl,20,smooth=False);lathe(s,[(5.7,43.9),(5.7,44.3)],(x+13,0,zz),cc,40);lathe(s,[(0,48.2),(6.4,48.2),(6.2,49),(2,49.4),(2,51),(0,51)],(x+13,0,zz),cc,40);tube(s,[(x+13,51,zz),(x+13,57,zz)],.10,cc,6)
        s.box((-22,5,D0-190),(75,10,18),flat('#c9d0d4',.4));s.box((-22,4.6,D0-180.8),(74,5.4,.3),gl);[s.box((-59+i*3.2,4.6,D0-180.5),(.25,5.4,.25),cc) for i in range(24)];s.box((-22,10.3,D0-189),(80,.7,22),cc)
        ap=T_('concrete_floor_01',6.,'#a9aaa6',tf=.6);quad(s,[(-60,.02,D0-66),(60,.02,D0-66),(75,.02,D0-150),(-75,.02,D0-150)],ap);plane_(s,-9,D0-104,14,'#c2562a',1.);plane_(s,17,D0-125,14,'#2a6a8a',1.)
    elif nm=='epp':
        ls='none' if se in('winter','snow') else se;K=[treemesh(s,3+q*2,ls,h_,sh,30000,.19,t_) for q,(h_,sh,t_) in enumerate(((13,'oak',0),(16,'ash',.08),(12,'oak',-.12),(17,'ash',-.05)))]+([treemesh(s,33,'evergreen',14,'ash',24000,.16)]);U_=[bushmesh(s,21+q,ls if q else 'evergreen',2.2,3.6,9000,.11) for q in range(2)];[park(o) for o in K+U_]
        for q in range(74): d=rs.uniform(66,120);u=rs.uniform(-112,112);plant(s,K[rs.randint(4 if rs.rand()<.9 else 5)],(u/F0*d,-.1,D0-d),rs.uniform(0,360),rs.uniform(.75,1.1))
        for q in range(50): d=rs.uniform(62,75);u=rs.uniform(-108,108);plant(s,U_[rs.randint(2)],(u/F0*d,-.1,D0-d),rs.uniform(0,360),rs.uniform(.4,.85))
    elif nm=='dart':
        water(s,-190,190,57,900,'#54707a',1.3);hz_=2600;m=flat('#c9d0d2',.6);dk=flat('#8f9a9f',.6);D=980.;zz=D0-D;y=57.
        for x in(-225.,225.):
            for q in(-1,1): s.box((x,68,zz+q*13),(7.5,136,7),m);
            s.box((x,50,zz),(7,6,26),m)
            for i in range(14): [tube(s,[(x,132-i*3.6,zz+13),(x+q*(30+i*13.8),y+1.5,zz+13)],.34,flat('#e6eaea',.5),5) for q in(-1,1)]
        s.box((0,y,zz),(840,3.6,27),dk);[quad(s,[(q*420,y-1.8,zz+13.5),(q*900,20,zz+13.5),(q*900,24,zz+13.5),(q*420,y+1.8,zz+13.5)][::1 if q>0 else -1],dk) for q in(-1,1)];[s.box((x,y/2 if abs(x)<430 else (y-(abs(x)-420)*.075)/2,zz),(5,y if abs(x)<430 else y-(abs(x)-420)*.075,20),m) for x in(-405,-330,330,405,-500,500,-600,600)]
        for i in range(26): x=rs.uniform(-600,600);w_=rs.uniform(20,60);h_=rs.uniform(8,26);s.box((x,h_/2,zz+rs.uniform(-160,-60)),(w_,h_,30),flat(rs.choice(['#8f9a9c','#a59a86','#7f8a90','#b0a894']),.8))
        reeds(s,-108,108,57.5,2600,.9,('#8a8a4a','#a69a5a'));trees(s,[(ux(-98,130),D0-130,1.),(ux(96,140),D0-140,1.1)])
    elif nm in('str','hb'):
        st=wallm('stone');zz=D0-205;cx=ux(42,205);hw=11;H=30;s.box((cx,H/2,zz),(22,H,22),st)
        for qx in(-1,1):
            for qz in(-1,1): s.box((cx+qx*10,H/2+2.5,zz+qz*10),(5.4,H+5,5.4),st);[s.box((cx+qx*10+a,H+5.7,zz+qz*10+2.4),(1.1,1.5,.7),st) for a in(-2.1,0,2.1)]
        [s.box((cx+a,H+.7,zz+10.8),(1.5,1.5,.8),st) for a in(-6,-3,0,3,6)];s.box((cx,H/2,zz+11.2),(2.2,H,1.),st);dk=flat('#14110e',.9)
        for a in(-6.2,-2.9,2.9,6.2): [s.box((cx+a,yy,zz+11.05),(1.05,2.5,.2),dk) or lathe_to(s,[(0,0),(.525,0),(.525,.12),(0,.12)],A([cx+a,yy+1.25,zz+11.05]),A([0,0,1.]),dk,30) for yy in(10,17,24)]
        s.box((cx-2,4,zz+17),(52,8,2),st);[s.box((cx-2-25+i*2.2,8.6,zz+17.6),(1.2,1.3,.8),st) for i in range(24)];sx=ux(88,235);sz=D0-235;s.box((sx-10,8,sz),(34,16,10),st);s.mesh([(sx-28,16,sz+5.4),(sx+7,16,sz+5.4),(sx+7,22,sz),(sx-28,22,sz)],[[0,1,2,3]],roofm('slate'),smooth=False);s.box((sx,13,sz),(9,27,9),st);lathe(s,[(5.2,26.5),(4.2,28.5),(.15,48),(0,48.2)],(sx,0,sz),flat('#77827f',.5,metal=.3),8,smooth=False)
        water(s,-108,108,96,170,'#4a5f62',.9);terrace(s,ux(-62),3,z,5.4,('red','buff','dark'),'slate');lamp(s,ux(-12),z+4);trees(s,[(ux(8,100),D0-100,.75),(ux(-104),z-7,.9),(ux(104,110),D0-110,.8)]);bushes(s,[(ux(-6),z+1,.8),(ux(4),z+2,.7),(ux(16),z+1,.9),(ux(-103),z+3,.9)])
    elif nm=='snod':
        water(s,-108,108,56,105,'#46636b',.8);n=260;m_=70;xs=np.linspace(-46,46,n);t=np.linspace(0,1,m_);zz=D0-112;R=np.random.RandomState(4);top=13+7*np.clip((xs-0)/40,-1,1)+3.2*np.sin(xs*.13+1)+ndi.gaussian_filter(R.normal(size=n),7)*4;top*=np.clip((xs+46)/14,0,1)**.7;G=noiseg((m_,n),(5,3),6);G2=noiseg((m_,n),(16,2),7);bk_=noiseg((m_,n),(1.1,1.1),8);V=[]
        for j,u in enumerate(t):
            for i,x in enumerate(xs): V.append((x+G[j,i]*.25,top[i]*min(1,u/.80)+(max(0,u-.80)*8),zz-5.5*min(1,u/.80)-max(0,u-.80)*90+(G[j,i]*.75+G2[j,i]*.85+bk_[j,i]*.16)*(1-np.clip((u-.76)/.05,0,1))+3.5*math.sin(x*.21)))
        V=A(V);i=np.arange(n*m_).reshape(m_,n);F=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],2).reshape(-1,4);c=V[F].mean(1);u=(np.arange(len(F))//(n-1))/(m_-1);ch=Mat('chalk');nn=ch.rng(ch.noise(.8,6,.65),.35,.7,0,1);ch.L(ch.mix(nn,(.80,.79,.74)) if 0 else ch.mix(flat_(ch,(.80,.785,.735)),ch.mix(ch.rng(ch.noise(.5,6,.65),.38,.66,1.,.62),(1,1,1)) if 0 else flat_(ch,(1,1,1))),ch.I['Base Color']);ch.L(ch.bump(ch.noise(1.6,7,.68),.9,.25),ch.I['Normal']);ch.I['Roughness'].default_value=.95;g=T_('forrest_ground_01',3.,'#61742f',tf=.75);s.mesh(V,F[u<.79],ch.m);s.mesh(V,F[u>=.79],g,V[:,[0,2]]/3,F[u>=.79],smooth=True)
        tl=[(xs[q],top[q]) for q in range(20,n,9)];K=[bushmesh(s,91+q,'summer' if q else 'evergreen',2.8,4.4,9000,.13) for q in range(2)];[park(o) for o in K];[plant(s,K[j%2],(x,y+rs.uniform(-.2,.4),zz-9-rs.uniform(0,6)),j*50,rs.uniform(.6,1.2)) for j,(x,y) in enumerate(tl)];[plant(s,K[j%2],(x,-.1,zz+rs.uniform(1.5,5)),j*50,rs.uniform(.45,.9)) for j,x in enumerate(np.arange(-40,42,2.6))];reeds(s,-108,108,57,2600,1.,('#7f8f3f','#a3984e'))
        bx=ux(-45,80);bz=D0-80;hu=flat('#2f5f7a',.3,coat=.4);s.mesh([(bx-3.6,1.1,bz-.9),(bx+3.2,1.1,bz-.9),(bx+4.6,1.3,bz),(bx+3.2,1.1,bz+.9),(bx-3.6,1.1,bz+.9),(bx-3.2,0,bz-.5),(bx+2.8,0,bz-.4),(bx+3.6,0,bz),(bx+2.8,0,bz+.4),(bx-3.2,0,bz+.5)],[[0,1,6,5],[1,2,7,6],[2,3,8,7],[3,4,9,8],[4,0,5,9],[4,3,2,1],[4,1,0]],hu,smooth=False);s.box((bx-.6,1.7,bz),(2.6,1.2,1.3),WH(),bevel=.08);s.box((bx-.6,1.85,bz+.66),(2.0,.5,.03),flat('#141a1f',.06,coat=1.));tube(s,[(bx+1.2,1.2,bz),(bx+1.2,6.4,bz)],.05,flat('#d9d4c8',.4),8)
    elif nm=='farm':
        wl=wallm('red');rf=roofm('tile');eaves(s,ux(-6),z,10.5,7.5,5.,3.4,wl,rf);x=ux(-6);[window(s,x+q,4.0,z,1.35,1.25,(0,.9,0)[i],(2,2)) for i,q in enumerate((-3.5,0,3.5))];[window(s,x+q,1.75,z,1.6,1.45,1.0 if i==0 else 0,(3,2)) for i,q in enumerate((-3.4,3.4))];door(s,x,z,'#1f4a3f',1.1);s.mesh([(x-1.2,2.65,z+1.2),(x+1.2,2.65,z+1.2),(x+1.2,3.2,z),(x-1.2,3.2,z)],[[0,1,2,3]],rf,smooth=False,solid=.08);[tube(s,[(x+q*1.05,0,z+1.1),(x+q*1.05,2.65,z+1.1)],.06,WH(),8) for q in(-1,1)];[chimney(s,x+q*4.4,6.2,z-3.7,wl,2.6,1.1,2) for q in(-1,1)]
        for i,(u,zz) in enumerate(((34,z-3.),(62,z-4.6))):   # oast houses
            cx=ux(u);lathe(s,[(2.75,0),(2.75,5.6),(2.95,5.7)],(cx,0,zz),wl,64);lathe(s,[(3.15,5.5),(.62,12.0),(.62,12.1)],(cx,0,zz),rf,64);lathe(s,[(.75,11.9),(.80,12.1),(.42,14.4),(0,15.0)],(cx,0,zz),WH(),24);s.box((cx+.55,12.9,zz),(1.0,.08,.10),WH());window(s,cx,3.2,zz+2.72,.8,.9,0.9 if i==0 else 0,(2,2))
        eaves(s,ux(50),z-8.5,14,7,5.6,3.2,wl,rf);bk=wallm('black');gable(s,ux(-68),z-2,10.5,14,4.6,4.2,bk,rf,.45);s.box((ux(-68),2.1,z-1.94),(4.2,4.2,.12),flat('#1a1715',.9));[s.box((ux(-68)+q*2.9,2.1,z-1.7),(2.0,4.1,.10),T_('WoodFloor034',1.6,'#4a4038')) for q in(-1,1)];s.box((ux(-68),5.9,z-1.95),(1.4,1.4,.10),flat('#1a1715',.9))
        for i in range(3): lathe(s,[(0,0),(.62,0),(.62,1.2),(0,1.2)],(ux(-68)+3.6+i*1.3,.0,z+1.),flat('#c9a95a',.95),30)
        bushes(s,[(ux(-31),z+1.6,.8),(ux(-24),z+1.2,.7),(ux(18),z+1.4,.7),(ux(96),z+1,1.),(ux(-100),z+1,1.)]);trees(s,[(ux(-104),z-9,.85),(ux(100),z-9,.95),(ux(12),z-14,.95),(ux(-30),z-16,1.)]);wd=scanned('WoodFloor034',.9,tint='#efe9dc');[s.box((x,.55,z+4.2),(.10,1.1,.10),wd) for x in np.arange(ux(-104),ux(104),1.6) if abs(x-ux(-6))>1.];[s.box(((a+b_)/2,y,z+4.25),(b_-a,.10,.05),wd) for a,b_ in((ux(-104),ux(-6)-1.6),(ux(-6)+1.6,ux(104))) for y in(.45,.85)]
    haze(hz_,'#bfd0db',.9);shoot(s,out,spp)
def flat_(m,c): n=m.N('ShaderNodeRGB');n.outputs[0].default_value=(*c,1);return n.outputs[0]
EXTRA['stop']=stop
if __name__=='__main__':
    import traceback;O,k,spp=sys.argv[1],float(sys.argv[2]),int(sys.argv[3])
    for a in sys.argv[4:]:
        n,_,q=a.partition(':')   # name:pixels per unit
        try: run(O,float(q or k),spp,n)
        except Exception: print('FAIL',a,traceback.format_exc()[-1800:],flush=True)
