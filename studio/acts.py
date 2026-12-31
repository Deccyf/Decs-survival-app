# First aid actions, posed so that hands and faces meet the right place on the other person
from sets import *
A=np.array
MVP={}
from folk import PEOPLE
def mv(k,d=0.):
    """a number that changes from frame to frame in a moving picture; its usual value in a still"""
    return MVP.get(k,d)
def armlen(h): return np.linalg.norm(h.j('lowerarm01.L')-h.j('upperarm01.L'))+np.linalg.norm(h.j('wrist.L')-h.j('lowerarm01.L'))
def flatdir(yaw): return A([math.sin(math.radians(yaw)),0,math.cos(math.radians(yaw))])
def over(h,c,yaw=0,dist=.26,reach=1.03,head=(0,14,0),plumb=.8,lean0=40,up0=.93,floor=0,side=0,knees=.10,maxlean=78):
    """kneels beside a point and leans until straight arms reach it. dist: how far back the knees are"""
    F=flatdir(yaw);rt=np.cross(F,UPV);k=c*[1,0,1]-F*dist+rt*side;L=armlen(h)*reach
    def go(x):
        le,u=x;h.kneel(k,yaw,min(maxlean,max(5,le)),head,min(1,max(.62,u)),floor,knees);S_=(h.at('upperarm01.L')+h.at('upperarm01.R'))/2;d=np.linalg.norm(h.at('upperarm01.L')-c);return abs(d-L)+abs((S_-c)@F)*plumb+max(0,le-maxlean)*.05+max(0,.62-u)*2+max(0,u-1)*2
    h.fit(go,[lean0,up0],[8,-.08],70);return h
def cpr(h,v,yaw=0,dist=.27,press=.0,head=(0,16,0),c=None):
    """two hands, heel on the lower half of the breastbone, arms straight"""
    c=v.sternum() if c is None else A(c);n=UPV;over(h,c+n*.03,yaw,dist,1.04,head);F=flatdir(yaw);rt=np.cross(F,UPV)
    for sd,lift,q in(('R',.010-press,1),('L',.034-press,-1)): h.hand(sd,c+n*lift+F*.004,nrm(rt*q*-.35*-1*-1+F*.86-UPV*.22),nrm(-UPV-F*.12),nrm(rt*q*.8-F*.5),'flat',palmk=.20,curl=((8,8,10,12),3,(14,4,4)) if sd=='R' else ((40,42,44,46),1,(16,4,8)))
    return h.go()
def cpr1(h,v,yaw=0,dist=.24,press=0,head=(0,16,0),other=None):
    """one hand, for a child"""
    c=v.sternum()+v.X*v.h*.016;F=flatdir(yaw);rt=np.cross(F,UPV);over(h,c+UPV*.02,yaw,dist,1.0,head,.7);h.hand('L',c+UPV*(.010-press),nrm(F*.9+rt*.25-UPV*.2),nrm(-UPV-F*.12),nrm(-rt*.8-F*.5),'flat',palmk=.20,curl=((6,6,8,10),3,(14,4,4)))
    o=other if other is not None else v.lm('brow')+UPV*.012;h.hand('R',o,nrm(F*.6-rt*-.5-UPV*.15),-UPV,nrm(rt*.9-F*.3),'flat',palmk=.6);return h.go()
def breath(h,v,yaw=0,dist=.22,gap=.012,pinch=True,small=False):
    """mouth to mouth, one hand pinching the nose and the other lifting the chin"""
    m=v.lm('mouth');F=flatdir(yaw);rt=np.cross(F,UPV);t=m+UPV*gap
    def go(x):
        le,u,sd,hp,hr=x;h.kneel(m*[1,0,1]-F*(dist+max(-.1,min(.16,sd))),yaw,min(88,max(20,le)),(0,hp,hr),min(1,max(.5,u)),0,.09);q=h.lm('mouth');n=h.R[BI['head']]@A([0,0,1.]);return np.linalg.norm(q-t)+(1+n@UPV)*.06+max(0,le-88)*.02+abs(sd)*.05+max(0,.5-u)+max(0,u-1)
    h.fit(go,[68,.78,0,20,0],[8,-.1,.05,15,8],260)
    b=v.lm('brow');c=v.lm('chin');n=v.lm('nose');h.hand('R',b+UPV*.014+A([-.03,0,0]) if not pinch else n+UPV*.014+A([-.045,0,0]),nrm(rt*-1*-.0+A([1,-.35,.25])),-UPV,nrm(rt*.7-UPV*.6-F*.2),'hold' if pinch else 'flat',palmk=.9 if pinch else .6)
    h.hand('L',c+A([.035,-.005,-.02]),nrm(A([-.8,.05,.55])),nrm(UPV*.4+A([-.5,0,0])),nrm(-rt*.7-UPV*.7),'two',palmk=1.05);return h.go()
def listen(h,v,yaw=0,dist=.22,gap=.045,hands=True):
    m=v.lm('mouth');F=flatdir(yaw);rt=np.cross(F,UPV);t=m+UPV*gap
    def go(x):
        le,u,hy,hp,hr=x;h.kneel(m*[1,0,1]-F*dist-rt*0,yaw,min(86,max(20,le)),(hy,hp,hr),min(1,max(.5,u)),0,.09);q=(h.lm('earR')+h.lm('cheekR'))/2;n=h.R[BI['head']]@A([0,0,1.]);return np.linalg.norm(q-t)*1.4+(1-n@nrm(-rt*1.0*-1*-1+A([1.,-.12,0])*0+A([1.,-.15,.1])))*.10+max(0,.5-u)+max(0,u-1)+max(0,le-86)*.02+max(0,abs(hy)-85)*.01
    h.fit(go,[60,.8,60,10,0],[8,-.1,15,15,15],300);b=v.lm('brow');c=v.lm('chin')
    if hands: h.hand('R',b+UPV*.014+A([-.02,0,-.01]),nrm(A([.35,-.1,.9])),-UPV,nrm(rt*.7-UPV*.6-F*.2),'flat',palmk=.6);h.hand('L',c+A([.03,.0,-.02]),nrm(A([-.8,.05,.55])),nrm(UPV*.4+A([-.5,0,0])),nrm(-rt*.7-UPV*.7),'two',palmk=1.05)
    return h.go()
def kneelto(h,at,yaw,T,head=(0,14,0),lean0=40,up0=.85,knees=.10,slack=.93,floor=0,maxlean=80):
    """kneels at a place and leans no further than it takes for each hand to reach. T: {'L':point,'R':point}"""
    L=armlen(h)*slack;at=A(at,float)
    def go(x):
        le,u,f=x;F=flatdir(yaw);h.kneel(at+F*max(-.15,min(.12,f)),yaw,min(maxlean,max(0,le)),head,min(1,max(.55,u)),floor,knees);return sum(max(0,np.linalg.norm(h.at('upperarm01.'+q)-A(t))-L)*3+max(0,.55*L-np.linalg.norm(h.at('upperarm01.'+q)-A(t))) for q,t in T.items())+max(0,le-20)*.0012+max(0,-le)*.01+max(0,.55-u)+max(0,u-1)+(1-u)*.03+abs(f)*.08+max(0,le-maxlean)*.02
    h.fit(go,[lean0,up0,0],[10,-.1,.04],160);return h
def tapsh(h,v,yaw=0,dist=.24,gap=.012,lift=0,side=-.10): # both hands on the shoulders
    a,b=v.lm('shL'),v.lm('shR');c=(a+b)/2;F=flatdir(yaw);rt=np.cross(F,UPV);far,near=(a,b) if a@F<b@F else (b,a);over(h,c,yaw,dist,.96,(12,4,0),.25,34,.95,side=side)
    up=nrm(v.R[BI['spine01']]@A([0,0,1.]));h.hand('R',near+up*.03+UPV*.01,nrm(F+rt*.3-UPV*.2),nrm(-UPV*.8-F*.2),nrm(rt-F*.3),'flat');h.hand('L',far+up*.03+UPV*.01,nrm(F*.8+rt*.5-UPV*.2),nrm(-UPV),nrm(-rt-F*.3),'flat');return h.go()
def recover(v,crown,yaw=0,floor=0,tilt=14,hd_=.012):
    """recovery position: on their side facing the camera, head to the left, top knee bent, hand under the cheek"""
    X=RY(yaw)@A([1.,0,0]);Zc=RY(yaw)@A([0,0,1.]);roll=18;fr=nrm(Zc*math.cos(math.radians(roll))-UPV*math.sin(math.radians(roll)));hd=-X;GP=np.stack([np.cross(hd,fr),hd,fr],1);left_up=(GP@A([1.,0,0]))[1]>0;top,low=('L','R') if left_up else ('R','L');GH=rot(np.cross(hd,fr),-tilt)@GP;wid=np.linalg.norm(v.j('upperarm01.L')-v.j('upperarm01.R'))/2;v.root=A(crown,float)*[1,0,1]+X*(v.V[:NB,1].max()-v.j('root')[1])+UPV*(floor+v.h*.085);v.G={};v.spine(v.G,GP,GP,GH);v.go();h=v.h
    # rest the hip and the lower shoulder on the floor, and the head on its side
    BW=WG[:NB];aw=BW[:,[BI[q] for q in BN if ('arm' in q or 'wrist' in q or 'finger' in q or 'hand' in q or 'metacarpal' in q) and q.endswith('.'+low)]].sum(1) if 'BN' in globals() else 0*BW[:,0]
    HD=BW[:,BI['head']]>.9;hipv=BW[:,BI['root']]+BW[:,BI['upperleg01.'+low]]>.55
    def rest(a,b,y):
        GC=rot(fr,a)@GP;v.root[1]=y;v.spine(v.G,GP,GC,GH)
        for i,bn in enumerate(NK[:-1]): v.G[bn]=rot(fr,b)@slerp(GC,GH,(i+1)/len(NK))
        v.go();return v.P[:NB][hipv][:,1].min()-floor,v.at('upperarm01.'+low)[1]-h*.030-floor,v.P[:NB][HD][:,1].min()-floor
    from scipy.optimize import minimize
    y0=float(v.root[1]);best=minimize(lambda x:(lambda r:(r[0]+.012)**2+(r[1]+.006)**2+(r[2]-hd_)**2+1e-6*(x[0]**2+x[1]**2*.5))(rest(x[0],x[1],y0+x[2]*.01)),[0,0,4],method='Nelder-Mead',options={'maxfev':120,'initial_simplex':[[0,0,4],[8,0,4],[0,12,4],[0,0,8]]}).x;rest(best[0],best[1],y0+best[2]*.01)
    H=v.at('upperleg01.'+low);T=H+X*h*.47+Zc*h*.02;T[1]=floor+h*.035;v.leg(v.G,low,H,T,Zc,(nrm(X*.35+Zc*.9),nrm(-X*.9+UPV*.1)))
    H=v.at('upperleg01.'+top);kn=H+Zc*h*.20+X*h*.12;kn[1]=floor+h*.05;an=kn+X*h*.19+Zc*h*.02;an[1]=floor+h*.035;tl=np.linalg.norm(v.j('lowerleg01.L')-v.j('upperleg01.L'));sl=np.linalg.norm(v.j('foot.L')-v.j('lowerleg01.L'));kn=H+nrm(kn-H)*tl;an=kn+nrm(an-kn)*sl;v.leg(v.G,top,H,an,nrm(kn-(H+an)/2),(nrm(X*.4+Zc*.9),nrm(UPV*.6-X*.6)))
    S_=v.at('upperarm01.'+low);W=S_+Zc*h*.20-X*h*.10;W[1]=floor+h*.022;v.arm(v.G,low,S_,W,nrm(X*.9+Zc*.3),nrm(-X*.8+Zc*.4),UPV);v.fingers(v.G,low,*CURL['relax']);v.go()
    ck=v.lm('cheek'+('L' if v.lm('cheekL')[1]<v.lm('cheekR')[1] else 'R'));v.hand(top,ck+A([0,-.012,.0])-X*.0+Zc*.01,nrm(-X*.8-Zc*.35),UPV,nrm(Zc+X*.6+UPV*.2),'flat',palmk=.75);v.X=X;return v.go()
def babysup(b,crown,yaw=0,floor=0,tilt=0):
    """a baby on their back, relaxed: knees up and out, arms by the head"""
    b.lie(crown,yaw,tilt,floor);X=b.X
    for sd in 'LR':
        la=b.R[BI['spine01']]@A([1. if sd=='L' else -1.,0,0]);H=b.at('upperleg01.'+sd);T=H+X*b.h*.25+la*b.h*.07;T[1]=floor+b.h*.04;b.leg(b.G,sd,H,T,UPV+la*.9,(nrm(X*.4+la*.7+UPV*.5),nrm(UPV*.4-X)));S_=b.at('upperarm01.'+sd);T=S_+la*b.h*.13-X*b.h*.05;T[1]=floor+b.h*.05;b.hand(sd,T,nrm(-X+la*.4+UPV*.2),UPV,la-UPV*.1,'grip')
    return b.go()
def hold_side(p,sd,at,n,kind='flat',d=None): return p.hand(sd,at,d,n,None,kind)

def prone(b,chest,axis,floor=None,legs=.0):
    """a baby face down along an arm or thigh. chest: where the chest rests. axis: from bottom to head"""
    hd=nrm(axis);dn=nrm(-UPV-hd*(-UPV@hd));GP=np.stack([np.cross(hd,dn),hd,dn],1);b.G={};b.root=A([0,0,0.]);b.spine(b.G,GP,GP,GP@RX(-14));b.go();b.root=A(chest,float)-b.lm('chest');b.go()
    for sd in 'LR':
        la=b.R[BI['spine01']]@A([1. if sd=='L' else -1.,0,0]);H=b.at('upperleg01.'+sd);b.leg(b.G,sd,H,H-hd*b.h*.36+la*b.h*.08-UPV*b.h*.10,dn+la*.3,(nrm(-hd*.5-UPV),nrm(-hd+UPV*.3)));S_=b.at('upperarm01.'+sd);b.hand(sd,S_+la*b.h*.10-UPV*b.h*.16+hd*b.h*.05,nrm(-UPV+hd*.3),-la,la+UPV*.2,'grip')
    return b.go()
def supine(b,back,axis):
    """a baby face up along a thigh"""
    hd=nrm(axis);fr=nrm(UPV-hd*(UPV@hd));GP=np.stack([np.cross(hd,fr),hd,fr],1);b.G={};b.root=A([0,0,0.]);b.spine(b.G,GP,GP,GP@RX(-6));b.go();b.root=A(back,float)-b.lm('back');b.go()
    for sd in 'LR':
        la=b.R[BI['spine01']]@A([1. if sd=='L' else -1.,0,0]);H=b.at('upperleg01.'+sd);b.leg(b.G,sd,H,H-hd*b.h*.30+la*b.h*.08+fr*b.h*.08,fr+la*.6,(nrm(-hd*.4+fr),nrm(-hd+fr*.2)));S_=b.at('upperarm01.'+sd);b.hand(sd,S_+la*b.h*.15+fr*b.h*.06-hd*b.h*.02,nrm(hd*.4+fr*.5+la*.4),fr,la-hd*.6,'grip')
    return b.go()
def cradle(p,b,sd='L',yaw=0):
    """holding a baby against the chest, head in the crook of the arm"""
    q=1 if sd=='L' else -1;R=p.R[BI['spine01']];lat=R@A([q,0,0.]);fw=R@A([0,0,1.]);hd=nrm(lat*.86+UPV*.45+fw*.1);fr=nrm(UPV*.62+fw*.45-lat*.35);fr=nrm(fr-hd*(fr@hd));GP=np.stack([np.cross(hd,fr),hd,fr],1);b.G={};b.root=A([0,0,0.]);b.spine(b.G,GP,GP,GP@RX(10));b.go();c=p.lm('chest');b.root=c+fw*.115-UPV*.075-lat*.02-b.lm('back');b.go()
    for s2 in 'LR':
        la=b.R[BI['spine01']]@A([1. if s2=='L' else -1.,0,0]);H=b.at('upperleg01.'+s2);b.leg(b.G,s2,H,H-hd*b.h*.32+fr*b.h*.05+la*b.h*.02,fr+la*.3,(nrm(-hd*.6+fr),nrm(-hd+fr*.2)));S_=b.at('upperarm01.'+s2);b.hand(s2,S_+fr*b.h*.12-hd*b.h*.06-la*b.h*.05,nrm(fr-la*.4),-la,la-hd*.3,'grip')
    b.go();e=b.lm('occ');o='R' if sd=='L' else 'L';p.hand(sd,b.lm('low')-fr*.03-hd*.02+fw*.0,nrm(-lat*.9+fw*.35),nrm(fr),nrm(lat*.8-UPV-fw*.2),'hold',palmk=.6);p.hand(o,b.lm('low')-hd*.10-fr*.035+fw*.02,nrm(lat*.95+fw*.2),nrm(fr*.8+UPV*.2),nrm(-lat*.8-UPV),'hold',palmk=.6);return p.go()
def dressing(s,at,n,up,w=.10,h=.10,t=.018): return slab(s,A(at)+nrm(n)*t*.5,n,up,w,h,t,scanned('waffle_pique_cotton',.10,tint='#f4f2ec',vec='Object'),r=.012,bevel=.007)
def lonearm(s,n,sd,elbow,wrist,palm,kind='flat',curl=None,fd=None,**k):
    """a person placed so that one forearm lies where it's wanted; the camera only sees the arm"""
    p=grown(s,n,**k);p.stand((0,0,0),0);elbow,wrist=A(elbow,float),A(wrist,float);d=nrm(wrist-elbow);return p,elbow,wrist,d

def across(s,n,x=0,z=-.40,sh=.40,lean=14,face=('down','focus'),head=(0,10,0),yaw=0,**k):
    """somebody sitting on the far side of a table, facing us; the table hides their legs"""
    p=grown(s,n,face=face,**k);p.stand((x,0,z),yaw,lean=lean,head=head);c=(p.at('upperarm01.L')+p.at('upperarm01.R'))/2;p.root=p.root+A([x-c[0],sh-c[1],z-c[2]]);p.go();return p
def rash(s,p,at,R=.035,n=26,r=.0022,c='#a33a34',seed=0,out=.0006,mask=None,bump=.10):
    """spots that sit on the skin near a point"""
    F=GR['body'][0];P=p.P[:NB];N=vn(P,F);C=P[F].mean(1);NN=N[F].mean(1);d=np.linalg.norm(C-A(at),axis=1);i=np.where((d<R*1.05))[0];rs=np.random.RandomState(seed);m=flat(c,.5);pts=[]
    for _ in range(n*30):
        if len(pts)>=n or not len(i): break
        f=rs.choice(i);w=rs.dirichlet([1,1,1,1]);q=(P[F[f]]*w[:,None]).sum(0)
        if all(np.linalg.norm(q-a)>r*2.6 for a,_ in pts): pts.append((q,nrm(NN[f])))
    a=np.linspace(0,2*np.pi,16,endpoint=False)
    for q,nn in pts:
        X,U,N_=frame(nn,(0,0,-1) if abs(nn[1])>.8 else (0,1,0));k=r*rs.uniform(.5,1.3);sq=rs.uniform(.75,1.25);X=X*sq;V=[q+N_*(out+k*bump)]
        for t in (.6,1.): V+=[q+(X*math.cos(b)+U*math.sin(b))*k*t+N_*(out+k*bump*(1-t*t)-(.0006 if t==1 else 0)) for b in a]
        j=np.arange(16);s.mesh(V,np.concatenate([np.stack([np.zeros(16,int),1+j,1+(j+1)%16,1+(j+1)%16],1),np.stack([1+j,17+j,17+(j+1)%16,1+(j+1)%16],1)]),m)
def patch(s,p,at,R=.035,c='#b8322a',soft=.55,seed=0,out=.0007,rough=.35,coat=.4,emit=0,strength=.8):
    """a red area that fades into the skin around it"""
    F=GR['body'][0];P=p.P[:NB];N=vn(P,F);d=np.linalg.norm(P[F].mean(1)-A(at),axis=1);i=np.where(d<max(R*1.8,.032))[0];f=F[i];u=np.unique(f);mp=-np.ones(NB,int);mp[u]=np.arange(len(u));m=Mat('patch');g=m.N('ShaderNodeNewGeometry');v=m.N('ShaderNodeVectorMath',operation='DISTANCE');m.L(g.outputs['Position'],v.inputs[0]);v.inputs[1].default_value=B(A(at));nz=m.noise(60,3);ad=m.N('ShaderNodeMath',operation='MULTIPLY_ADD');m.L(nz,ad.inputs[0]);ad.inputs[1].default_value=R*.7;m.L(v.outputs['Value'],ad.inputs[2]);h=m.rng(ad.outputs[0],R*(1-soft)+R*.35,R+R*.35,strength,0);b=m.nt.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*lin(hx(c)),1);b.inputs['Roughness'].default_value=rough;b.inputs['Coat Weight'].default_value=coat;m.L(h,b.inputs['Alpha']);return s.mesh(P[u]+N[u]*out,mp[f],m.m)
def sink(s,x=0,z=0,y=0,w=.52,d=.40,h=.19,hot=False,run=True,to=None,wall='#b9c4c0',spout=.235):
    """a steel sink, a tap and running water. y is the worktop; to: where the water lands"""
    m=scanned('Metal009',.5) if 0 else flat('#b9bec1',.24,metal=1);t=.012
    for c,q in (((x,y-h,z),(w,.012,d)),((x-w/2,y-h/2,z),(.010,h,d)),((x+w/2,y-h/2,z),(.010,h,d)),((x,y-h/2,z-d/2),(w,h,.010)),((x,y-h/2,z+d/2),(w,h,.010)),((x,y,z-d/2-.02),(w+.06,.008,.045)),((x,y,z+d/2+.018),(w+.06,.008,.045)),((x-w/2-.018,y,z),(.045,.008,d+.02)),((x+w/2+.018,y,z),(.045,.008,d+.02))): s.box(c,q,m,bevel=.003)
    lathe(s,[(0,.004),(.020,.004),(.034,.006),(.036,.002)],(x,y-h+.006,z),flat('#8d9396',.3,metal=1));ch=flat('#d7dbdd',.08,metal=1);b=A([x,y,z-d/2-.055]);e=A([x,y+spout,z+.0]);lathe(s,[(0,0),(.028,0),(.028,.010),(.018,.018),(.016,.05),(0,.05)],b,ch);tube(s,curve([b+A([0,.03,0]),b+A([0,spout*.85,.0]),b+A([0,spout+.055,.06]),e+A([0,.045,-.045]),e+A([0,.02,-.004]),e],60),.0115,ch,20);tube(s,[b+A([.02,.05,0]),b+A([.085,.075,.02])],.006,ch);lathe(s,[(0,0),(.0135,0),(.0135,.018),(0,.018)],e-A([0,.014,0]),ch)
    if run: stream(s,e-A([0,.014,0]),y-h+.01 if to is None else to)
    return e
def stream(s,a,y1,r=.0065):
    a=A(a);L=a[1]-y1;n=60;w=flat('#eaf6fb',.02,trans=1.,ior=1.33) if 'ior' in flat.__code__.co_varnames else flat('#eaf6fb',.02,trans=1.);rs=np.random.RandomState(2);T=np.linspace(0,1,n);j=np.linspace(0,2*np.pi,20,endpoint=False);V=[]
    for t in T: k=r*(1-.35*t**.5)*(1+.10*math.sin(t*38-mv('ph')*6.283)+.05*math.sin(t*91-mv('ph')*12.566));V+=[a+A([math.cos(q)*k*(1+.12*math.sin(3*q+t*20)),-L*t,math.sin(q)*k]) for q in j]
    i=np.arange(20);s.mesh(V,np.concatenate([np.stack([q*20+i,q*20+(i+1)%20,(q+1)*20+(i+1)%20,(q+1)*20+i],1) for q in range(n-1)]),w)
def splash(s,at,p=None,R=.03,n=40,seed=0,up=(0,1,0)):
    rs=np.random.RandomState(seed+int(round(mv('ph')*12))*7);w=flat('#eaf6fb',.02,trans=1.);a=np.linspace(0,2*np.pi,10,endpoint=False)
    for _ in range(n):
        q=A(at)+A([rs.normal()*R,abs(rs.normal())*R*.5,rs.normal()*R]);k=rs.uniform(.0008,.0030);ball(s,q,k,w)
def ball(s,c,r,m,sq=(1,1,1),n=10):
    t=np.linspace(0,np.pi,n);a=np.linspace(0,2*np.pi,n*2,endpoint=False);T,P_=np.meshgrid(t,a,indexing='ij');V=np.stack([np.sin(T)*np.cos(P_)*sq[0],np.cos(T)*sq[1],np.sin(T)*np.sin(P_)*sq[2]],-1).reshape(-1,3)*r+A(c);k=n*2;i=np.arange(k);return s.mesh(V,np.concatenate([np.stack([q*k+i,q*k+(i+1)%k,(q+1)*k+(i+1)%k,(q+1)*k+i],1) for q in range(n-1)]),m)

def bed(s,at,L=1.95,W=.95,h=.46,head='L',c='#e9e4d8',fr='#8a6a4a'):
    x,_,z=at;w=scanned('dark_wood',.9,tint=fr) if 0 else scanned('WoodFloor040',.9,tint=fr);hx_=x-L/2-.03 if head=='L' else x+L/2+.03
    s.box((x,h-.25,z),(L+.04,.12,W+.06),w,bevel=.01);s.box((hx_,.42,z),(.05,.90,W+.08),w,bevel=.012);[s.box((x+a*(L/2-.05),.10,z+b*(W/2-.03)),(.06,.20,.06),w) for a in(-1,1) for b in(-1,1)];m=scanned('terry_cloth' if 0 else 'cotton_jersey',.5,tint=c);o=s.box((x,h-.085,z),(L,.19,W),m,bevel=.045);return h+.01
def lampp(s,at,on=True,c='#f0d9b0',k=1.):
    at=A(at,float);b=flat('#9a7a52',.3,metal=.6);lathe(s,[(0,0),(.06*k,0),(.06*k,.012*k),(.014*k,.022*k),(.010*k,.10*k),(.020*k,.13*k),(.010*k,.17*k),(.006*k,.24*k),(0,.24*k)],at,b);lathe(s,[(.115*k,.19*k),(.075*k,.36*k)],at,flat(c,.8,emit=2.2 if on else 0))
    if on: s.point(at+A([0,.27*k,0]),9,(1,.72,.42),.05)

def pillow(s,at,size=(.42,.42),h=.13,c='#b5653f',yaw=0,tilt=0,mat=None,n=36,roll=0):
    """a plump plain cushion"""
    u=np.linspace(-1,1,n);X,Z=np.meshgrid(u,u);e=np.clip((1-np.abs(X)**2.6)*(1-np.abs(Z)**2.6),0,1)**.42;pin=1-.075*(1-np.abs(X)**2)*np.abs(Z)**3;pin2=1-.075*(1-np.abs(Z)**2)*np.abs(X)**3;rs=np.random.RandomState(3);w=ndi.gaussian_filter(rs.normal(size=X.shape),2.4)*.10;V=[]
    for q in(1,-1): V.append(np.stack([X*pin2*size[0]/2,q*e*h/2*(1+w*q)+0,Z*pin*size[1]/2],-1).reshape(-1,3))
    R=RY(yaw)@RX(tilt)@RZ(roll);P=np.concatenate(V)@R.T+A(at)+A([0,h/2,0]);i=np.arange(n*n).reshape(n,n);a,b,c_,d=[q.ravel() for q in(i[:-1,:-1],i[1:,:-1],i[1:,1:],i[:-1,1:])];F=np.concatenate([np.stack([a,b,c_,d],1),np.stack([a+n*n,d+n*n,c_+n*n,b+n*n],1)]);uv=np.tile(np.stack([(X.ravel()+1)*size[0],(Z.ravel()+1)*size[1]],1),(2,1));return s.mesh(P,F,mat or scanned('terry_cloth',.30,tint=c),uv,F,sub=1)
def puffed(p,k=.022): P=p.P[:NB];F=GR['body'][0];return (P+vn(P,F)*k,F)
def cocoon(s,p,mat,top=6.35,bot=-9,off=.022,blur=.022,vox=.011,hood=False,seed=0,wr=.010,close=4,arms=True,open_=None,neck=True):
    """a blanket wrapped round somebody: the body's outline, blurred into soft folds"""
    from skimage import measure
    hw=WG[:NB,[BI[b] for b in ('head','neck03','neck02','jaw')]].sum(1);k=(V0[:NB,1]<top)&(V0[:NB,1]>bot)&(hw<.5)|((hw<.5)&(np.abs(V0[:NB,0])>1.9)&(V0[:NB,1]>bot));P=p.P[:NB]+vn(p.P[:NB],GR['body'][0])*off;F=GR['body'][0];f=F[k[F].all(1)];q=[P[f].mean(1)];
    for w in((.7,.1,.1,.1),(.1,.7,.1,.1),(.1,.1,.7,.1),(.1,.1,.1,.7),(.4,.4,.1,.1),(.1,.1,.4,.4)): q.append((P[f]*A(w)[None,:,None]).sum(1))
    q=np.concatenate(q);u=p.R[BI['spine01']]@A([0,1.,0]);lo=q.min(0)-.12;hi=q.max(0)+.12;N=np.ceil((hi-lo)/vox).astype(int);G=np.zeros(N,np.float32);ii=((q-lo)/vox).astype(int);G[ii[:,0],ii[:,1],ii[:,2]]=1;G=np.pad(G>0,close+2);G=ndi.binary_closing(G,iterations=close)[close+2:-close-2,close+2:-close-2,close+2:-close-2];G=ndi.binary_fill_holes(G)
    for a in range(3): G=np.stack([ndi.binary_fill_holes(x) for x in np.moveaxis(G,a,0)],0);G=np.moveaxis(G,0,a)
    g=ndi.gaussian_filter(G.astype(np.float32),blur/vox);V,T,_,_=measure.marching_cubes(g,.42);V=V*vox+lo;V=smoothtri(V,T,12);rs=np.random.RandomState(seed)
    # folds that run round and down
    c=V.mean(0);h=(V-c)@u;ang=np.arctan2(V[:,2]-c[2],V[:,0]-c[0]);n=trin(V,T);w=np.sin(h*42+ang*2.2+1.3*np.sin(ang*3+seed))*.5+np.sin(h*23-ang*3.1+2)*.6+np.sin(ang*7+h*11)*.35;V=V+n*(w*wr)[:,None]
    if neck:  # a turned-back edge at the neck
        j=p.at('neck02') if 'neck02' in BI else p.at('neck01');R=p.R[BI['spine01']];r0=p.h*.052;t=np.linspace(0,2*np.pi,70);Q=[j+R@A([math.cos(a)*r0*1.32,-.012*p.h/1+.022*p.h*(-math.sin(a)-0)*1.0,math.sin(a)*r0*1.18+.006*p.h]) for a in t];tube(s,Q,np.array([p.h*(.021+.005*math.sin(3*a+1)+.003*math.sin(7*a)) for a in t]),mat,18)
    return s.mesh(V,np.concatenate([T,T[:,2:]],1)[:,::-1] if 0 else [list(x[::-1]) for x in T],mat)
def smoothtri(V,T,it,k=.5):
    from scipy.sparse import coo_matrix
    n=len(V);e=np.concatenate([T[:,[0,1]],T[:,[1,2]],T[:,[2,0]]]);e=np.concatenate([e,e[:,::-1]]);W=coo_matrix((np.ones(len(e)),(e[:,0],e[:,1])),(n,n)).tocsr();W.data[:]=1;d=np.asarray(W.sum(1)).ravel()[:,None]
    for i in range(it*2): V=V+(W@V/d-V)*(k if i%2==0 else -k*1.03)
    return V
def trin(V,T):
    a=np.cross(V[T[:,1]]-V[T[:,0]],V[T[:,2]]-V[T[:,0]]);n=np.zeros_like(V);[np.add.at(n,T[:,i],a) for i in range(3)];n/=np.linalg.norm(n,axis=1)[:,None]+1e-12;return n if ((n*(V-V.mean(0))).sum(1).mean()>0) else -n
def blankmat(c,sc=.35): return scanned('terry_cloth',sc,tint=c,box=True)

def roll(s,a,b,r,mat,n=14):
    """a soft roll with rounded ends"""
    a,b=A(a,float),A(b,float);d=nrm(b-a);t=np.linspace(0,1,n);e=.35*r;L=np.linalg.norm(b-a);x=np.concatenate([[0,.15*e,.5*e,e],np.linspace(e,L-e,10)[1:-1],[L-e,L-.5*e,L-.15*e,L]]);q=np.concatenate([[.001,.62*r,.90*r,r],np.full(8,r),[r,.90*r,.62*r,.001]]);return tube(s,[a+d*k for k in x],q,mat,32)
def filmmat(k=.035,tint='#ffffff'):
    m=Mat('film');T=m.N('ShaderNodeBsdfTransparent');G=m.N('ShaderNodeBsdfGlossy');G.inputs['Roughness'].default_value=.06;X=m.N('ShaderNodeMixShader');F=m.N('ShaderNodeFresnel');F.inputs[0].default_value=1.55;nz=m.noise(28,4);b=m.bump(nz,.5,.004);m.L(b,F.inputs['Normal']);m.L(b,G.inputs['Normal']);a=m.N('ShaderNodeMath',operation='MULTIPLY_ADD');m.L(F.outputs[0],a.inputs[0]);a.inputs[1].default_value=1.0;a.inputs[2].default_value=k;mn=m.N('ShaderNodeMath',operation='MINIMUM');m.L(a.outputs[0],mn.inputs[0]);mn.inputs[1].default_value=.4;m.L(mn.outputs[0],X.inputs[0]);m.L(T.outputs[0],X.inputs[1]);m.L(G.outputs[0],X.inputs[2]);m.L(X.outputs[0],m.nt.nodes['Material Output'].inputs[0]);return m.m

def tipmid(p,sd,kind='pinch'):
    a=p.at('finger1-3.'+sd,True);b=p.at('finger2-3.'+sd,True);return (a+b)/2 if kind in('pinch','two','hold','grip') else b
def touch(p,sd,pt,d,palm,kind='pinch',curl=None,palmk=1.3,pole=None,move=True,it=7,maxmove=.35):
    """puts the finger tips themselves on a point, leaning the whole person in if the arm is too short"""
    pt=A(pt,float);q=pt.copy();r0=p.root.copy()
    for i in range(it):
        p.hand(sd,q,d,palm,pole,kind,curl,palmk);p.go();e=pt-tipmid(p,sd,kind);n=np.linalg.norm(e)
        if n<.0015: break
        if move and i>=2 and n>.004 and np.linalg.norm(p.root+e-r0)<maxmove: p.root=p.root+e*.9
        else: q=q+e
    return p

def foam(s,c,R=(.03,.014,.024),n=150,seed=0,r=(.003,.009),vox=.0011):
    """a blob of soap suds"""
    from skimage import measure
    rs=np.random.RandomState(seed);R=A(R,float);C=rs.normal(size=(n,3))*.55*R;q=rs.uniform(*r,n);lo=-R*2.2-.012;N=np.ceil((R*4.4+.024)/vox).astype(int);g=np.stack(np.meshgrid(*[lo[i]+np.arange(N[i])*vox for i in range(3)],indexing='ij'),-1);D=np.full(tuple(N),1e3,np.float32)
    for k,b in zip(C,q): D=np.minimum(D,np.linalg.norm(g-k,axis=-1)-b)
    V,T,_,_=measure.marching_cubes(D,0.);V=V*vox+lo;V=smoothtri(V,T,1)+A(c);return s.mesh(V,[list(t[::-1]) for t in T],flat('#fbfdfd',.22,coat=.7,sss=.5))

def wrapband(s,p,a,b,mat=None,off=.0035,ridges=9,thick=.0015,part='.R'):
    """a bandage round a limb, between two points along it"""
    a,b=A(a,float),A(b,float);d=nrm(b-a);L=np.linalg.norm(b-a);F=GR['body'][0];P=p.P[:NB];C=P[F].mean(1);h=(C-a)@d;r=np.linalg.norm((C-a)-h[:,None]*d,axis=1);w=WG[:NB,[BI[q] for q in BN if q.endswith(part)]].sum(1)[F].mean(1);k=(h>0)&(h<L)&(r<p.h*.075)&(w>.4);N=vn(P,F);f=F[k];Q=P+N*off;V,G=[],[]
    # a clean tube: rings fitted to the limb, so the edges are straight
    M=ridges*8;n=48;ax=(P[np.unique(f)]).mean(0);ax=a+d*((ax-a)@d);X,U,_=frame(d,(0,1,0) if abs(d[1])<.8 else (0,0,1));u=np.unique(F[(h>-.02)&(h<L+.02)&(r<p.h*.08)&(w>.3)]);q=Q[u];hq=(q-a)@d;cs=[]
    for i in range(M+1):
        t=i/M;x=t*L;z=np.abs(hq-x)<.014;pt=q[z] if z.sum()>6 else q[np.argsort(np.abs(hq-x))[:12]];c=a+d*x+X*np.median((pt-a)@X)+U*np.median((pt-a)@U);e=pt-c;an=np.arctan2(e@U,e@X);rr=np.hypot(e@U,e@X);R=[];
        for j in range(n): v=2*np.pi*j/n;da=np.abs((an-v+np.pi)%(2*np.pi)-np.pi);wt=np.exp(-(da/.35)**2);R.append((wt*rr).sum()/wt.sum())
        cs.append((c,A(R)))
    RR=ndi.gaussian_filter1d(ndi.gaussian_filter1d(np.stack([c[1] for c in cs]),3,axis=0),1.2,axis=1,mode='wrap');CC=ndi.gaussian_filter1d(np.stack([c[0] for c in cs]),3,axis=0)
    for i in range(M+1): k=(i/8)%1.;rd=.0016*(1-k)+.0004;V+=[CC[i]+(X*math.cos(2*np.pi*j/n)+U*math.sin(2*np.pi*j/n))*(RR[i,j]+rd+.0008*math.sin(3*2*np.pi*j/n+i*.2)) for j in range(n)]
    j=np.arange(n);G=np.concatenate([np.stack([i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j],1) for i in range(M)]);uv=np.stack([np.tile(j/n*.25,M+1),np.repeat(np.arange(M+1)/M*L,n)],1)
    return s.mesh(V,G,mat or scanned('waffle_pique_cotton',.05,tint='#f3efe4'),uv,G,solid=thick)
def beanie(s,p,c='#a8583f',low=7.36):
    """a knitted hat with a turned-up brim"""
    p.look={**p.look,'hair':None};m=fabric(c,'knit',uvtile=7);f=lambda C,a: (C[:,1]>low+a+.20*np.clip(C[:,2],-.6,1.2))&(C[:,1]>7.0);F,T=GR['body'];C=V0[:NB][F].mean(1);q=.55 if p.h<.8 else 1;p.cut(lambda C:f(C,0),.16*p.unit*q,m,it=3,thick=.004*q);p.cut(lambda C:f(C,0)&~f(C,.52),.25*p.unit*q,m,it=1,thick=.006*q)
def tweezers(s,tip,d,side,L=.10,gap=.0016,m=None):
    d=nrm(d);sd=nrm(A(side)-d*(A(side)@d));tip=A(tip,float);m=m or flat('#c6cacd',.2,metal=1)
    for q in(-1,1):
        P=[tip-d*x+sd*q*(gap+.0085*math.sin(min(1,x/L)*np.pi)**.8*(1 if x<L*.98 else 0)) for x in np.linspace(0,L,26)];up=np.cross(d,sd);V=[];
        for x,c in zip(np.linspace(0,1,26),P): w=.0006+.0052*min(1,x*2.2);V+=[c+up*w,c-up*w]
        i=np.arange(25)*2;s.mesh(V,np.stack([i,i+1,i+3,i+2],1),m,solid=.0011)
def folded(s,at,yaw,w,d,h,c,n=4,name='terry_cloth',seed=0):
    """a neat pile: folded cloth, layer on layer"""
    rs=np.random.RandomState(seed);m=scanned(name,.22,tint=c,box=True) if isinstance(c,str) else c;t=h/n;R=RY(yaw)
    for i in range(n):
        e=rs.uniform(-.004,.004,2);W,D=w-abs(e[0]),d-abs(e[1]);u=np.linspace(-1,1,26);v=np.linspace(0,np.pi*2,28,endpoint=False);V=[];k=t*.52
        for x in u:
            q=(1-abs(x)**14)**.5;V+=[A(at)+R@A([x*W/2+e[0],t*(i+.5)+math.sin(a)*k*(.35+.65*q)*(1+.06*math.sin(x*5+i)) ,math.copysign(abs(math.cos(a))**.10,math.cos(a))*(D/2)*(1-.02*(1-q))+e[1]]) for a in v]
        j=np.arange(28);G=[np.stack([a*28+j,a*28+(j+1)%28,(a+1)*28+(j+1)%28,(a+1)*28+j],1) for a in range(25)];nv=len(V);V+=[np.mean(V[:28],0),np.mean(V[25*28:26*28],0)];G+=[np.stack([0*j+nv,(j+1)%28,j,0*j+nv],1)[:,:4],np.stack([0*j+nv+1,25*28+j,25*28+(j+1)%28,0*j+nv+1],1)];s.mesh(V,np.concatenate(G),m,sub=1)
def inhaler(s,at,yaw=0,c='#3f7fc4',k=1.,lie=True,cap=True,R=None):
    """a puffer: an L-shaped plastic body with the metal can showing at the top"""
    F0=np.array([[0,0,-1.],[1,0,0],[0,-1,0]]);R=(RY(yaw)@(F0 if lie else np.eye(3))) if R is None else R;o=A(at,float)+(A([0,.0142*k,0]) if lie else A([0,.0,0]));m=flat(c,.34,coat=.25,sss=.08);T=lambda q:o+R@(A(q)*k);n=48;a_=np.linspace(0,2*np.pi,n,endpoint=False);sg=lambda v,e:np.sign(v)*np.abs(v)**e;i=np.arange(n)
    def sweep(rs,mat,cl=False): V=np.concatenate(rs);s.mesh(V,np.concatenate([np.stack([a*n+(i+1)%n,a*n+i,(a+1)*n+i,(a+1)*n+(i+1)%n],1) for a in range(len(rs)-1)]),mat)
    ring=lambda a,b,y,z=0,e=.46:[T((sg(math.cos(t),e)*a,y,z+sg(math.sin(t),e)*b)) for t in a_]
    # the sleeve: a squared-off tube, open at the top, with a flat foot
    sweep([ring(.0002,.0002,.0),ring(.0122,.0118,.0),ring(.0132,.0128,.0012),ring(.0136,.0130,.010),ring(.0138,.0128,.030),ring(.0142,.0128,.050),ring(.0144,.0126,.0610),ring(.0140,.0122,.0622),ring(.0128,.0110,.0622),ring(.0124,.0106,.050),ring(.0120,.0104,.040)],m)
    for y in(.0055,.0085,.0115): sweep([ring(.0139,.0133,y-.0007),ring(.0142,.0136,y),ring(.0139,.0133,y+.0007)],m)
    # the metal can
    r1=lambda r,y:[T((math.cos(t)*r,y,math.sin(t)*r)) for t in a_];sweep([r1(.0098,.040)]+[r1(.0102,y) for y in(.042,.078)]+[r1(.0099,.0815),r1(.0085,.0835),r1(.0070,.0838),r1(.0062,.0826),r1(.0001,.0824)],flat('#cfd3d5',.20,metal=1));sweep([r1(.01035,.0635),r1(.01035,.0760)],flat('#f3f3ef',.4,coat=.2))
    # the mouthpiece, sloping down a little and open at the end
    up=math.radians(8);rz=lambda a,b,z,e=.50:[T((sg(math.cos(t),e)*a,.0122+(z-.010)*math.sin(-up)*-.0+sg(math.sin(t),e)*b-(z-.010)*math.tan(up)*.25,z)) for t in a_]
    sweep([rz(.0118,.0106,.004),rz(.0118,.0106,.0125),rz(.0114,.0100,.018),rz(.0110,.0094,.030),rz(.0108,.0092,.0400),rz(.0104,.0088,.0408),rz(.0096,.0080,.0406),rz(.0096,.0080,.022),rz(.0092,.0076,.012)],m);sweep([rz(.0094,.0078,.016),rz(.0001,.0001,.0158)],flat('#1a2026',.8))
    if lie and cap is not False:   # the dust cap, taken off and left beside it
        cR=RY(yaw+35);co=A(at,float)+RY(yaw)@A([-.062*k,0,.022*k]);g_=lambda a,b,y,e=.50:[co+cR@(A([sg(math.cos(t),e)*a,y,sg(math.sin(t),e)*b])*k) for t in a_];sweep([g_(.0001,.0001,.0002),g_(.0112,.0096,.0002),g_(.0120,.0104,.0016),g_(.0122,.0106,.0150),g_(.0116,.0100,.0152),g_(.0112,.0096,.0030),g_(.0001,.0001,.0028)],m)
    return T
def meter(s,at,n,up,v='4.6',c='#2c3f52'):
    def f(d,q,I): d.rounded_rectangle([0,0,I.width,I.height],14*q,fill='#dfe8dc');ctext(d,150,90,v,110,'#13202a',q);ctext(d,150,170,'mmol/L',30,'#13202a',q)
    R,U,N=frame(n,up);slab(s,at,n,up,.056,.092,.016,flat(c,.35,coat=.3),r=.016,bevel=.004);slab(s,A(at)+N*.0084+U*.012,n,up,.042,.034,.001,flat('#dfe8dc',.3),r=.003,facemat=picmat(art('gm'+v,300,220,f),.2,.35,.4));[slab(s,A(at)+N*.0086-U*.024+R*x,n,up,.012,.008,.002,flat('#e8edf0',.4),r=.0035) for x in(-.012,.012)];slab(s,A(at)-U*.056,n,up,.006,.026,.0008,flat('#f5f5f2',.5),r=.001)

def bring(h,T,k=.96,maxmove=.6,it=30):
    """moves somebody close enough for their hands to get to the points in T"""
    r0=h.root.copy();L=armlen(h)*k
    for _ in range(it):
        mv=np.zeros(3)
        for sd,pt in T.items():
            v=A(pt,float)-h.at('upperarm01.'+sd);d=np.linalg.norm(v)
            if d>L: mv=mv+v/d*(d-L)
        mv=mv/len(T)*1.2;n=np.linalg.norm(mv)
        if n<.002: break
        q=h.root+mv*min(.6,.2/n)-r0;m=np.linalg.norm(q);h.root=r0+q*min(1,maxmove/max(m,1e-9));h.go()
        if m>maxmove: break
    return h

def wrapped(s,p,c='#7f97ab',size=(1.25,1.25),yaw=0,slit=True,floor=None,seed=0,frames=34,extra=(),lift=.0,neck=1.,front=0.,stiff=.8):
    """a blanket round the shoulders: a sheet with room for the neck, let fall over them"""
    j=p.at('neck01');r=p.h*.050*neck;F=p.R[BI['spine01']]@A([0,0,1.]);y=math.degrees(math.atan2(F[0],F[2]))+yaw;body=[puffed(p,.016),*extra];cut=lambda X,Z:(X*X+(Z)**2<r*r)|((np.abs(X)<.010)&(Z>0)&slit)
    return cloth(s,(j[0]+F[0]*front,j[1]+p.h*.030+lift,j[2]+F[2]*front),size,blankmat(c),floor,body,frames=frames,yaw=y,drop=0,stiff=stiff,thick=.007,wrinkle=.006,seed=seed,cutout=cut,n=62 if not DRAFT else 34)

def eyeat(p,q=1): c=V0[CUBE['joint-l-eye' if q>0 else 'joint-r-eye']].mean(0);return p.head_at(c)+p.R[BI['head']]@A([0,0,1.])*p.h*(.0075 if p.h>1.3 else .013)
def tuckin(b):
    """a baby's arms and legs folded in, ready to be wrapped"""
    R=b.R[BI['spine01']];ax=R@A([0,1.,0]);fr=R@A([0,0,1.])
    for sd in 'LR':
        la=R@A([1. if sd=='L' else -1.,0,0]);H=b.at('upperleg01.'+sd);b.leg(b.G,sd,H,H-ax*b.h*.30-la*b.h*.012+fr*b.h*.02,fr+la*.2,(nrm(-ax*.6+fr),nrm(-ax+fr*.2)));b.hand(sd,b.lm('chest')+la*b.h*.045+fr*b.h*.035-ax*b.h*.03,nrm(ax*.5-la*.8),-fr,la-ax*.6,'fist')
    return b.go()

def feet(k=.35): return WG[:NB,[BI[b] for b in BN if b.startswith('foot') or b.startswith('toe')]].sum(1)>k
def undersheet(p,floor,k=.022):
    """what a blanket rests on: the body with its feet lying flat, so the cloth doesn't snag on the toes"""
    P,F=puffed(p,k);P=P.copy();lg=WG[:NB,[BI[b] for b in BN if b.startswith('foot') or b.startswith('toe') or b.startswith('lowerleg')]].sum(1)>.5;top=np.percentile(P[lg&~feet()][:,1],96);P[:,1]=np.where(feet(.1),np.minimum(P[:,1],top-.01),P[:,1]);return P,F
def ray(p,x,z):
    P=p.P[:NB];F=GR['body'][0];C=P[F].mean(1);k=np.where((np.abs(C[:,0]-x)<.03)&(np.abs(C[:,2]-z)<.03))[0];b=None
    for f in F[k]:
        for tr in((0,1,2),(0,2,3)):
            a_,b_,c_=P[f[tr[0]]],P[f[tr[1]]],P[f[tr[2]]];d=(b_[2]-c_[2])*(a_[0]-c_[0])+(c_[0]-b_[0])*(a_[2]-c_[2])
            if abs(d)<1e-12: continue
            u=((b_[2]-c_[2])*(x-c_[0])+(c_[0]-b_[0])*(z-c_[2]))/d;w=((c_[2]-a_[2])*(x-c_[0])+(a_[0]-c_[0])*(z-c_[2]))/d
            if u>=-.001 and w>=-.001 and u+w<=1.001:
                y=u*a_[1]+w*b_[1]+(1-u-w)*c_[1]
                if b is None or y>b: b=y
    return None if b is None else A([x,b,z])
