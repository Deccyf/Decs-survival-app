# the dog and the donkey: smooth shapes grown round a skeleton, with fur
from road3 import *
from skimage import measure
def seg(P,a,b): d=b-a;u=np.clip(((P-a)@d)/(d@d+1e-12),0,1);return np.linalg.norm(P-a-u[...,None]*d,axis=-1),u
def bodymesh(parts,k,h):
    """parts: (bone, a, b, ra, rb, squash) blended smoothly into one skin"""
    pts=np.concatenate([np.array([p[1],p[2]]) for p in parts]);R=max(max(p[3],p[4]) for p in parts);lo=pts.min(0)-R-.05;hi=pts.max(0)+R+.05;n=((hi-lo)/h).astype(int)+1;ax=[lo[i]+np.arange(n[i])*h for i in range(3)];G=np.stack(np.meshgrid(*ax,indexing='ij'),-1);acc=np.zeros(n)
    for b,a,c,ra,rb,sq in parts:
        P=G.copy();a,c=A(a),A(c);m=(a+c)/2;P[...,2]=m[2]+(P[...,2]-m[2])/sq;a2,c2=a.copy(),c.copy();a2[2]=m[2]+(a[2]-m[2])/sq;c2[2]=m[2]+(c[2]-m[2])/sq;d,u=seg(P,a2,c2);acc+=np.exp(-np.clip((d-(ra+(rb-ra)*u))*min(1.,sq+.15)/k,-40,40))
    f=-k*np.log(acc+1e-30);V,F,_,_=measure.marching_cubes(f,0,spacing=(h,)*3);return V+lo,F[:,::-1]
def weights(V,parts,names,pw=3.5):
    W=np.zeros((len(V),len(names)))
    for b,a,c,ra,rb,sq in parts: d,u=seg(V,A(a),A(c));r=ra+(rb-ra)*u;w=1/(np.maximum(d/r,.25))**(pw*2);W[:,names.index(b)]=np.maximum(W[:,names.index(b)],w)
    return W/W.sum(1)[:,None]
RZ_=lambda t:rot(A([0,0,1.]),t)
class Beast:
    """a skeleton of joints, each turning about the side-to-side axis"""
    def __init__(s,bones,parts,k,h): s.B=bones;s.N=list(bones);s.parts=parts;s.V,s.F=bodymesh(parts,k,h);s.W=weights(s.V,parts,s.N)
    def pose(s,ang,root=(0,0,0),yawb={}):
        T={}
        for b,(par,j) in s.B.items():
            j=A(j);R=RZ_(ang.get(b,0.))
            if b in yawb: R=rot(UPV,yawb[b])@R
            M=np.eye(4);M[:3,:3]=R;M[:3,3]=j-R@j;T[b]=(T[par]@M) if par else M
            if not par: T[b][:3,3]+=A(root)
        return T
    def skin(s,T,V,W): M=np.stack([T[b] for b in s.N]);Q=np.einsum('vb,bij->vij',W,M);return np.einsum('vij,vj->vi',Q[:,:3,:3],V)+Q[:,:3,3],Q[:,:3,:3]
def legset(name,j0,j1,j2,j3,r,par='body'): return {name+'1':(par,j0),name+'2':(name+'1',j1),name+'3':(name+'2',j2),name+'4':(name+'3',j3)}
def donkey_():
    B={'body':(None,(0,.9,0)),'neck':('body',(.40,1.02,0)),'head':('neck',(.74,1.36,0)),'tail':('body',(-.70,1.02,0))};P=[('body',(-.44,.93,0),(.02,.88,0),.235,.262,.95),('body',(.02,.88,0),(.34,.93,0),.262,.230,.92),('body',(-.52,.98,0),(-.40,.95,0),.205,.225,.95),('body',(.40,.93,0),(.46,.86,0),.200,.150,.90),('neck',(.42,1.04,0),(.60,1.20,0),.165,.130,.72),('neck',(.60,1.20,0),(.75,1.37,0),.130,.112,.70),('head',(.77,1.40,0),(.90,1.32,0),.118,.100,.78),('head',(.90,1.32,0),(1.07,1.13,0),.092,.066,.80),('head',(1.07,1.13,0),(1.10,1.09,0),.074,.066,.95),('tail',(-.70,1.02,0),(-.80,.70,0),.034,.022,1),('tail',(-.80,.72,0),(-.81,.48,0),.026,.044,1)]
    for q,sd in((1,'L'),(-1,'R')):
        z=.125*q
        B.update({'f1'+sd:('body',(.34,.82,z)),'f2'+sd:('f1'+sd,(.345,.47,z)),'f3'+sd:('f2'+sd,(.335,.13,z)),'h1'+sd:('body',(-.44,.86,z)),'h2'+sd:('h1'+sd,(-.40,.62,z)),'h3'+sd:('h2'+sd,(-.585,.45,z)),'h4'+sd:('h3'+sd,(-.555,.12,z)),'ear'+sd:('head',(.73,1.50,z*.45))})
        P+=[('f1'+sd,(.35,.86,z*.9),(.345,.60,z),.115,.066,.8),('f1'+sd,(.345,.60,z),(.345,.47,z),.062,.048,1),('f2'+sd,(.345,.47,z),(.338,.40,z),.050,.034,1),('f2'+sd,(.338,.40,z),(.335,.16,z),.031,.029,1),('f3'+sd,(.335,.13,z),(.345,.09,z),.038,.032,1),('f3'+sd,(.352,.055,z),(.358,.028,z),.042,.050,1),
            ('h1'+sd,(-.45,.90,z*.9),(-.42,.68,z),.165,.105,.75),('h2'+sd,(-.41,.66,z),(-.56,.49,z),.088,.050,.9),('h3'+sd,(-.580,.46,z),(-.572,.38,z),.049,.035,1),('h3'+sd,(-.572,.38,z),(-.557,.15,z),.032,.030,1),('h4'+sd,(-.555,.12,z),(-.545,.09,z),.039,.033,1),('h4'+sd,(-.538,.055,z),(-.532,.028,z),.042,.050,1),
            ('ear'+sd,(.735,1.47,z*.42),(.715,1.60,z*.60),.030,.046,.62),('ear'+sd,(.715,1.60,z*.60),(.690,1.76,z*.72),.046,.010,.60)]
    return Beast(B,P,.018,.0125)
def dog_():
    B={'body':(None,(0,.44,0)),'neck':('body',(.20,.50,0)),'head':('neck',(.33,.68,0)),'tail':('body',(-.36,.50,0))};P=[('body',(-.24,.46,0),(.0,.455,0),.098,.108,.92),('body',(.0,.455,0),(.17,.45,0),.112,.128,.88),('body',(-.30,.47,0),(-.22,.46,0),.090,.098,.92),('body',(.21,.46,0),(.23,.41,0),.108,.075,.85),('neck',(.20,.52,0),(.32,.67,0),.092,.074,.85),('head',(.345,.715,0),(.39,.71,0),.074,.062,.95),('head',(.39,.70,0),(.505,.668,0),.047,.031,.95),('head',(.505,.672,0),(.518,.668,0),.031,.028,1),('tail',(-.36,.50,0),(-.50,.56,0),.032,.040,1),('tail',(-.50,.56,0),(-.62,.68,0),.040,.014,1)]
    for q,sd in((1,'L'),(-1,'R')):
        z=.072*q
        B.update({'f1'+sd:('body',(.17,.44,z)),'f2'+sd:('f1'+sd,(.155,.235,z)),'f3'+sd:('f2'+sd,(.16,.065,z)),'h1'+sd:('body',(-.26,.45,z)),'h2'+sd:('h1'+sd,(-.225,.29,z)),'h3'+sd:('h2'+sd,(-.345,.185,z)),'h4'+sd:('h3'+sd,(-.33,.05,z)),'ear'+sd:('head',(.325,.765,z*.75))})
        P+=[('f1'+sd,(.18,.46,z*.9),(.155,.30,z),.066,.037,.85),('f1'+sd,(.155,.30,z),(.155,.235,z),.035,.029,1),('f2'+sd,(.155,.235,z),(.160,.08,z),.028,.022,1),('f3'+sd,(.160,.055,z),(.195,.028,z),.026,.027,1.1),('h1'+sd,(-.27,.47,z*.9),(-.235,.32,z),.092,.060,.75),('h2'+sd,(-.23,.30,z),(-.335,.20,z),.050,.028,.9),('h3'+sd,(-.345,.185,z),(-.332,.07,z),.027,.021,1),('h4'+sd,(-.33,.045,z),(-.295,.027,z),.025,.027,1.1),('ear'+sd,(.325,.765,z*.78),(.300,.735,z*1.18),.026,.030,.55),('ear'+sd,(.300,.735,z*1.18),(.315,.665,z*1.30),.030,.012,.55)]
    return Beast(B,P,.010,.0070)
def gait(t,fore):
    """thigh, knee and foot angles through one stride"""
    t%=1.;s=t/.62 if t<.62 else (t-.62)/.38
    if t<.62: a=20*(1-2*s);k=4*math.sin(np.pi*s);f=0 if s<.75 else (s-.75)/.25*26
    else: e=s*s*(3-2*s);a=-20+40*e;k=(37 if fore else 34)*math.sin(np.pi*min(1,s*1.08))**1.1;f=26*(1-s)+(26 if fore else 22)*math.sin(np.pi*s)
    return a,k,f
def beast(which,out,k,spp):
    D=which=='donkey';b=donkey_() if D else dog_();V0_,F=b.V,b.F;W=b.W;rs=np.random.RandomState(2);fr=(-34,44,118,190) if D else (-26,32,150,188);N_=lambda:None
    # coat colours painted by place on the resting animal
    x,y,z=V0_.T
    def col(P):
        x,y,z=P.T
        if D:
            c=np.tile(lin(hx('#5d544d')),(len(P),1));pale=lin(hx('#cfc4b4'));dk=lin(hx('#2a2420'));m=np.clip((.76-y)/.10,0,1)*np.clip(1-abs(z)/.16,0,1)*((x>-.45)&(x<.36));muz=np.clip((x+(1.20-y)*.55-1.055)/.05,0,1)*(x>.9);eye=np.exp(-(((x-.90)/.045)**2+((y-1.375)/.040)**2))*.55;low=np.clip((.40-y)/.2,0,1)*.45;st=np.clip(1-abs(z)/.020,0,1)*np.clip((y-1.08)/.04,0,1)*(x<.42);cr=np.clip(1-abs(x-.36+(.0))/.022,0,1)*(y>.86)*.8;hoof=np.clip((.055-y)/.012,0,1);ear=np.clip((y-1.69)/.05,0,1)
            for w_,q in((m,pale),(low,pale*.8),(muz,pale),(eye*.9,pale),(np.maximum(st,cr),dk),(hoof,dk),(ear,dk)): c=c*(1-w_[:,None])+q*w_[:,None]
        else:
            c=np.tile(lin(hx('#94683d')),(len(P),1));pale=lin(hx('#e8d3b0'));dk=lin(hx('#3a2415'));m=np.clip((.40-y)/.06,0,1)*(abs(z)<.10);ch=np.clip((x-.22)/.05,0,1)*np.clip((.58-y)/.08,0,1);paw=np.clip((.10-y)/.05,0,1);mz=np.clip((x-.40)/.05,0,1)*np.clip((.69-y)/.03,0,1);sad=np.clip((y-.52)/.04,0,1)*(x<.2)*.55;ear=(np.abs(z)>.052)*(y>.66)*(x>.27)*(x<.35)*.6
            for w_,q in((m,pale*.8),(ch,pale),(paw,pale),(mz,pale),(sad,dk*1.6),(ear,dk*1.5)): c=c*(1-w_[:,None])+q*w_[:,None]
        return c
    C=col(V0_);tri=V0_[F];ar=np.linalg.norm(np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0]),axis=1);n=46000 if D else 52000;fi=rs.choice(len(F),n,p=ar/ar.sum());bc=rs.dirichlet((1,1,1),n);S0=(tri[fi]*bc[:,:,None]).sum(1);fn=nrm_(np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0]))[fi];SW=(W[F[fi]]*bc[:,:,None]).sum(1);SC=col(S0)*rs.uniform(.72,1.22,n)[:,None]
    keep=(S0[:,1]>(.075 if D else .03));flow=np.where((S0[:,1:2]<(.62 if D else .30)),A([-.10,-1.,0]),A([-1.,-.25,0]));flow=np.where((S0[:,0:1]>(.42 if D else .22)),A([-.55,-.85,0]) if not D else A([-.7,-.7,0]),flow);tl=(S0[:,0]<(-.73 if D else -.40));L_=np.where(tl,.10 if D else .055,.016 if D else .022)*rs.uniform(.7,1.3,n);L_=np.where((~tl)&(not D)&(S0[:,1]<.40)&(S0[:,1]>.30),L_*1.5,L_)
    def draw(s,ph):
        an={};ox={'fL':.25,'fR':.75,'hL':0.,'hR':.5}
        for sd in 'LR':
            a,kk,f=gait(ph+ox['f'+sd],True);an['f1'+sd]=a*.95;an['f2'+sd]=-kk;an['f3'+sd]=-f*.8;a,kk,f=gait(ph+ox['h'+sd],False);an['h1'+sd]=a*.95-kk*.25+kk*.45;an['h2'+sd]=-kk*.75;an['h3'+sd]=kk*.55;an['h4'+sd]=-f*.9
        c2=math.cos(4*np.pi*ph);an['neck']=(-4 if D else 2)+3*c2;an['head']=(-3 if D else 0)-3*c2;an['tail']=6*math.sin(2*np.pi*ph) if D else 14*math.sin(2*np.pi*ph*2)*.4+8;an['earL']=3*c2+(-10 if D else 0);an['earR']=-3*c2+(6 if D else 0);T=b.pose(an,(0,0,0),{'tail':10*math.sin(2*np.pi*ph)*(1 if D else 2.2)})
        P,_=b.skin(T,V0_,W);lowy=np.percentile(P[:,1],.03);dy=-lowy+.0;P=P+UPV*dy
        Ry=RY(-8);off=A([-.05 if D else 0,0,0]);X_=lambda q:(q+off)@Ry.T
        m=Mat('coat');a_=m.N('ShaderNodeAttribute');a_.attribute_name='coat';m.L(a_.outputs[0],m.I['Base Color']);m.I['Roughness'].default_value=.7;m.I['Specular IOR Level'].default_value=.2
        o=s.mesh(X_(P),F,m.m,name='beast');ca=o.data.color_attributes.new('coat','FLOAT_COLOR','POINT');ca.data.foreach_set('color',np.concatenate([C*.85,np.ones((len(C),1))],1).astype(np.float32).ravel())
        Q,R=b.skin(T,S0,SW);Q=Q+UPV*dy;nn=nrm_(np.einsum('nij,nj->ni',R,fn));nn=np.where(((nn*0+1)[:,:1]>0),nn,nn);fl=np.einsum('nij,nj->ni',R,np.broadcast_to(flow,S0.shape));fl=nrm_(fl-nn*(fl*nn).sum(1)[:,None]+rs_(n)*.18)
        t=np.linspace(0,1,4)[None,:,None];lay=.30 if D else .38;H=Q[:,None]+L_[:,None,None]*(t*nn[:,None]*lay*(1.4-t*.8)+t*fl[:,None]*.95);on=keep
        ix=np.argsort(SC[on].sum(1));Hs=H[on][ix];Cs=SC[on][ix]
        for g in range(14):   # hairs of a like colour together
            sl=slice(g*len(ix)//14,(g+1)*len(ix)//14);cg=Cs[sl];K_=2
            lab=(cg[:,0]-cg[:,2]>np.median(cg[:,0]-cg[:,2])).astype(int)
            for q in range(K_):
                e=lab==q
                if e.sum()<5: continue
                hm=Mat('hair');hm.I['Base Color'].default_value=(*np.clip(cg[e].mean(0),0,1),1);hm.I['Roughness'].default_value=.55;hm.I['Specular IOR Level'].default_value=.25;folk.strands(s,X_(Hs[sl][e].reshape(-1,3)).reshape(-1,4,3),.0022 if D else .0016,.0006,hm.m)
        def at(bn,p): M=T[bn];return X_((M[:3,:3]@A(p)+M[:3,3]+UPV*dy)[None])[0]
        ek=flat('#0d0a08',.08,coat=1.);r=.024 if D else .0155
        for q in(1,-1): ball(s,at('head',(.905,1.385,.078*q) if D else (.412,.734,.049*q)),r,ek)
        if D:
            [ball(s,at('head',(1.112,1.118,.034*q)),.013,flat('#1a1512',.6)) for q in(1,-1)];rr=np.random.RandomState(5);M0=[];nk=1500   # a stubby mane
            for i in range(nk): u=rr.rand();p=A([.40+.33*u,1.20+.31*u,rr.normal()*.012]);e=nrm(A([-.62,.78,rr.normal()*.14]));M0.append([p+e*rr.uniform(.06,.085)*w for w in(0,.35,.7,1)])
            M0=A(M0);T_=T['neck'];folk.strands(s,X_(np.einsum('ij,nkj->nki',T_[:3,:3],M0).reshape(-1,3)+T_[:3,3]+UPV*dy).reshape(-1,4,3),.004,.001,flat('#2a221d',.7));hl=flat('#7a3a24',.6)
            for q in((.93,1.31,.105),(1.035,1.19,.092)):   # head collar
                cen=A([q[0],q[1],0]);dr=nrm(A([1.,.95 if 0 else .92,0]));tube(s,[at('head',cen+(dr*math.cos(t)*q[2]*1.02+A([0,0,1.])*math.sin(t)*q[2]*.90)) for t in np.linspace(0,6.283,40)],.011,hl,8)
            [tube(s,[at('head',(.93-.075*.0+.02,1.31+.02,.094*q)),at('head',(1.035,1.19,.083*q))],.009,hl,8) for q in(1,-1)]
            bw=flat('#4a2f1c',.6);[tube(s,[at('body',(xx+.02*math.sin(t)*0,.905+.262*math.cos(t)*1.03,.250*math.sin(t)*1.02)) for t in np.linspace(0,6.283,50)],.016,bw,8) for xx in(.05,)];tube(s,curve([at('body',(.02,.98,.262)),at('body',(.30,.95,.235)),at('body',(.52,.92,.13)),at('body',(.575,.915,0)),at('body',(.52,.92,-.13)),at('body',(.30,.95,-.235)),at('body',(.02,.98,-.262))],50),.022,bw,8)
        else: tube(s,[at('neck',A([.262,.592,0])+(nrm(A([.80,-.62,0]))*math.cos(t)*.092+A([0,0,1.])*math.sin(t)*.080)) for t in np.linspace(0,6.283,40)],.009,flat('#b5322a',.5),8);ball(s,at('head',(.538,.680,0)),.0135,flat('#120e0c',.3,coat=.5))
    rn=np.random.RandomState(9).normal(size=(n,3));rs_=lambda m_:rn[:m_]
    strip8(which,out,k,spp,*fr,draw)
EXTRA['donkey']=lambda b,o,k,s:beast('donkey',o,k,s)
EXTRA['dog']=lambda b,o,k,s:beast('dog',o,k,s)
