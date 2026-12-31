# the road itself, the walkers, the cart and the animals
from road import *
import road
def noiseg(shape,sig,seed): g=ndi.gaussian_filter(np.random.RandomState(seed).normal(size=shape),sig);return g/g.std()
GRS={'spring':('#5c8a2b','#76a038','#456f22'),'summer':('#64802f','#8b8c3e','#4c6c2a'),'autumn':('#7a7238','#957c3e','#5d6230'),'winter':('#6a7040','#807748','#545d36'),'snow':('#968c62','#7f7b58','#a89f7a')}
def near(se,out,k,spp):
    X0,X1,Y0,Y1=-200,600,110,212.5;s=Shot();frame(s,X0,X1,Y0,Y1,k);light(s,se,1.6);s.expo={'snow':-.55,'winter':-.10}.get(se,-.22);rs=np.random.RandomState(6);snow=se=='snow';wet=se=='winter';dens=float(os.environ.get('TURF','1'))
    L,R=-30.,52.;zf=D0-18.5;zn=D0-10.75;zb=D0-29.                       # road between zf (far edge) and zn (near edge)
    # tarmac: old, patched, cracked and pale, with worn paint
    m=Mat('road');n1=m.noise(70,4,.7);n2_=m.noise(1.1,5,.6);n3_=m.noise(9,4,.6);k0={'summer':1.12,'winter':.60}.get(se,.9)
    def mx(f,a,b): n=m.N('ShaderNodeMix');n.data_type='RGBA';m.L(f,n.inputs[0]) if not isinstance(f,float) else setattr(n.inputs[0],'default_value',f);[m.L(z,n.inputs[i]) if hasattr(z,'links') else setattr(n.inputs[i],'default_value',(*[float(e) for e in z],1)) for i,z in((6,a),(7,b))];return n.outputs[2]
    base=mx(m.rng(n1,.32,.68,0,1),A([.022,.023,.025])*k0,A([.135,.132,.126])*k0);base=mx(m.rng(n2_,.30,.70,0,.55),base,A([.052,.051,.049])*k0);base=mx(m.rng(n3_,.45,.75,0,.35),base,A([.105,.100,.090])*k0)
    tw,th=3600,360;tx,tz=np.meshgrid(np.linspace(L,R,tw),np.linspace(zf,zn,th));mk=np.zeros((th,tw,3),np.float32);nz=noiseg((th,tw),(3,12),1);nf=noiseg((th,tw),1.,2);zc=(zf+zn)/2
    line=((np.abs(tz-zc)<.055)&((tx%6.)<2.4))|((np.abs(tz-zf-.22)<.05))|((np.abs(tz-zn+.22)<.05));mk[:,:,0]=np.clip(line*np.clip(.72+.35*nf+.30*nz,0,1),0,1)
    tar=np.zeros((th,tw),np.float32);q=np.random.RandomState(12)
    for _ in range(17): x_,z_,w_,h_=q.uniform(L,R),q.uniform(zf+.3,zn-.8),q.uniform(.8,3.4),q.uniform(.5,1.6);tar=np.maximum(tar,((np.abs(tx-x_)<w_/2)&(np.abs(tz-z_)<h_/2)).astype(np.float32))
    cr=np.zeros((th,tw),np.float32)
    for _ in range(46):
        x_,z_=q.uniform(L,R),q.uniform(zf,zn);a=q.uniform(-.4,.4)+(1.57 if q.rand()<.4 else 0)
        for _ in range(int(q.uniform(60,260))):
            a+=q.normal()*.22;x_+=math.cos(a)*.03;z_+=math.sin(a)*.03;i,j=int((z_-zf)/(zn-zf)*th),int((x_-L)/(R-L)*tw)
            if 0<=i<th and 0<=j<tw: cr[i,j]=1
    cr=np.clip(ndi.gaussian_filter(cr,.6)*2.2,0,1);edge=np.clip(1-np.minimum(tz-zf,zn-tz)/(.16+.10*np.clip(nz,-1,2)),0,1);mk[:,:,1]=tar;mk[:,:,2]=np.maximum(cr,edge*.9)
    im=bpy.data.images.new('mk',tw,th,float_buffer=True);im.colorspace_settings.name='Non-Color';im.pixels.foreach_set(np.concatenate([mk,np.ones((th,tw,1),np.float32)],2).astype(np.float32).ravel());tm=m.N('ShaderNodeTexImage');tm.image=im;m.L(m.co('UV'),tm.inputs[0]);sp=m.N('ShaderNodeSeparateColor');m.L(tm.outputs[0],sp.inputs[0])
    x=mx(sp.outputs[1],base,mx(.35,base,(.020,.022,.025)));x=mx(sp.outputs[2],x,(.030,.028,.022));x=mx(sp.outputs[0],x,(.50,.48,.43));m.L(x,m.I['Base Color']);m.I['Roughness'].default_value=.82 if not wet else .45;m.L(m.bump(n1,.35,.004),m.I['Normal'])
    if not snow: s.mesh([[L,0,zf-.12],[R,0,zf-.12],[R,0,zn+.12],[L,0,zn+.12]],[[3,2,1,0]],m.m,[[0,0],[1,0],[1,1],[0,1]],[[3,2,1,0]],smooth=False)
    # verges
    def strip_(z0,z1,h0,h1,nz_,mat,amp,seed,nx=900):
        xs=np.linspace(L,R,nx);zs=np.linspace(z0,z1,nz_);G=noiseg((nz_,nx),(1.2,3),seed);u=np.linspace(0,1,nz_)[:,None];H=(h0+(h1-h0)*(u*u*(3-2*u)))+G*amp;V=np.stack([np.tile(xs,(nz_,1)),H,np.tile(zs[:,None],(1,nx))],2).reshape(-1,3);i=np.arange(nx*nz_).reshape(nz_,nx);F=np.stack([i[:-1,1:],i[:-1,:-1],i[1:,:-1],i[1:,1:]],2).reshape(-1,4);uv=V[:,[0,2]]/2;s.mesh(V,F[:,::-1] if (z1-z0)>0 else F,mat,uv,F[:,::-1] if (z1-z0)>0 else F);return lambda x,z:ndi.map_coordinates(H,[np.clip((z-z0)/(z1-z0),0,1)*(nz_-1),np.clip((x-L)/(R-L),0,1)*(nx-1)],order=1)
    if snow: sm=Mat('snow');sm.I['Base Color'].default_value=(.78,.82,.88,1);sm.I['Roughness'].default_value=.6;sm.L(sm.bump(sm.noise(7,6,.6),.6,.03),sm.I['Normal']);g=sm.m
    else: g=scanned('forrest_ground_01',2.2,tint={'autumn':'#6b5a34','winter':'#5f5a3a'}.get(se,'#5b6530'),tf=.55)
    if snow:   # trodden snow on the road
        xs=np.linspace(L,R,1500);zs=np.linspace(zf-.75,zn+.75,70);G=noiseg((70,1500),(1.5,3),31);tr=np.zeros((70,1500))
        for z_,w_ in((zf+2.2,.28),(zf+3.6,.28),(zf+5.0,.30),(zf+6.2,.26)): tr=np.maximum(tr,np.exp(-((zs[:,None]-z_+noiseg((70,1500),(8,60),int(z_*10+99))*.05)/w_)**2))
        H=.075+G*.016-tr*.060+noiseg((70,1500),(1,1.4),32)*.010*tr;V=np.stack([np.tile(xs,(70,1)),H,np.tile(zs[:,None],(1,1500))],2).reshape(-1,3);i=np.arange(70*1500).reshape(70,1500);F=np.stack([i[1:,:-1],i[1:,1:],i[:-1,1:],i[:-1,:-1]],2).reshape(-1,4);s.mesh(V,F,g,V[:,[0,2]],F)
    hb=strip_(zf+.40,zb,-.05 if not snow else .05,.55,26,g,.03,21);hn=strip_(zn-.40,D0-8.6,-.05 if not snow else .05,.16,12,g,.02,22)
    cols=GRS[se];ms=[flat(c,.6,sheen=.1) for c in cols]
    def grass(n,z0,z1,h0,h1,f,pw=1.,w=.0045,ml=ms,seed=3):
        rs=np.random.RandomState(seed);n=int(n*dens);z=z0+(z1-z0)*rs.rand(n)**pw;d=D0-z;x=rs.uniform(-214,614,n)/F0*d;cl=ndi.map_coordinates(noiseg((60,900),(2,5),seed+5),[np.clip((z-min(z0,z1))/abs(z1-z0),0,1)*59,(x-L)/(R-L)*899],order=1);keep=rs.rand(n)<np.clip(.75+.35*cl,.12,1);x,z,cl=x[keep],z[keep],cl[keep];n=len(x);y=f(x,z);h=rs.uniform(h0,h1,n)*np.clip(1+.30*cl,.4,1.7);an=rs.uniform(0,6.28,n);le=rs.uniform(.1,.6,n);t=np.linspace(0,1,4)[None,:]
        P=np.stack([x[:,None]+(np.cos(an)*le*h)[:,None]*t**1.8,y[:,None]+h[:,None]*t*(1-.18*t),z[:,None]+(np.sin(an)*le*h)[:,None]*t**1.8],2)
        for q,m_ in enumerate(ml): folk.strands(s,P[q::len(ml)],w,w*.2,m_)
        return x,y,z,h
    q=.38 if snow else 1
    grass(330000*q,zf+.02,zb+.6,.10,.34 if se!='winter' else .22,hb,.8);grass(60000*q,zf+.10,zf-.35,.05,.15,hb,seed=8);grass(90000*q,zn+.02,D0-8.7,.05,.17,hn,.9,.0035,seed=9)
    # taller things in the verge
    tall=lambda n,c,h0,h1,seed,w=.004:grass(n,zf-1.0,zb+.4,h0,h1,hb,1.,w,[flat(c,.7)],seed)
    if se in('summer','autumn','winter'): x,y,z,h=tall(5200,'#c9b06a' if se=='summer' else '#a98f5c',.45,.85,41);folk.strands(s,np.stack([np.stack([x,y+h*.80,z],1),np.stack([x,y+h*.90,z],1),np.stack([x+.01,y+h*1.0,z],1)],1),.011,.004,flat('#c2a468',.9))
    def heads(n,c,h0,h1,seed,r,um=False):
        x,y,z,h=tall(n,'#6f8f3a',h0,h1,seed,.005);rr=np.random.RandomState(seed);V=[];F=[];kk=0
        for a,b,c_,hh in zip(x,y,z,h):
            for _ in range(14 if um else 1):
                p=A([a+(rr.normal()*r*1.0 if um else 0),b+hh*.83+rr.uniform(-.01,.02),c_+(rr.normal()*r*1.0 if um else 0)]);e=r*(.30 if um else 1)
                V+=[(p[0]-e,p[1]+e*.2,p[2]-e),(p[0]+e,p[1],p[2]-e*.6),(p[0]+e*.8,p[1]+e*.3,p[2]+e),(p[0]-e*.7,p[1]+e*.5,p[2]+e*.8)];F.append([kk+3,kk+2,kk+1,kk]);kk+=4
        s.mesh(V,F,flat(c,.6),smooth=False)
    if se=='spring': heads(620,'#f3f1e6',.55,1.0,51,.055,True);heads(900,'#e8c81e',.12,.26,52,.028);heads(500,'#f2efe6',.10,.2,53,.022)
    if se=='summer': heads(420,'#c8281c',.35,.62,54,.036);heads(420,'#f3f1e6',.55,1.0,55,.050,True);heads(520,'#efece2',.15,.35,56,.026)
    if se=='autumn':   # leaves on the road
        n=5200;d=1/rs.uniform(1/29.,1/9.4,n);x=rs.uniform(-214,614,n)/F0*d;z=D0-d;on=(rs.rand(n)<np.where((z>zf+1)&(z<zn-1),.45,1.));x,z=x[on],z[on];y=np.where(z<zf,hb(x,z)+.05,np.where(z>zn,hn(x,z)+.03,.012));V=[];F=[[],[],[]]
        for i,(a,b,c_) in enumerate(zip(x,y,z)): r=rs.uniform(.035,.065);an=rs.uniform(0,6.28);u=A([math.cos(an),rs.uniform(-.3,.3),math.sin(an)])*r;w=A([-math.sin(an),rs.uniform(-.3,.4),math.cos(an)])*r*.6;p=A([a,b+.01,c_]);V+=[p-u,p+w,p+u,p-w];F[i%3].append([4*i+3,4*i+2,4*i+1,4*i])
        V=A(V)
        for f_,c_ in zip(F,('#b0692a','#c4933a','#8a4520')): f_=np.array(f_);ii=np.unique(f_);jx=np.full(len(V),-1);jx[ii]=np.arange(len(ii));s.mesh(V[ii],jx[f_],leafm(c_),smooth=False)
    # a hedge with gaps, a gate, and a fence where there is no hedge
    ls='none' if se in('winter','snow') else se;B_=[bushmesh(s,61+q_,ls if q_!=1 else 'evergreen',1.35,2.6,15000,.055,-.04) for q_ in range(3)];[park(o) for o in B_];zh=zb+.9;wd=scanned('WoodFloor034',.9,tint='#8a7a62');gaps=[(-3.3,4.2),(11.5,16.),(-14.5,-10.5),(27.,31.)];x=L
    while x<R:
        if not any(a<x<b for a,b in gaps): plant(s,B_[rs.randint(3)],(x,float(hb(np.array([x]),np.array([zh]))[0])-.05,zh+rs.uniform(-.2,.2)),rs.choice([0,180])+rs.uniform(-12,12),rs.uniform(.8,1.15),rs.uniform(.75,1.05))
        x+=rs.uniform(.9,1.3)
    y0=lambda x:float(hb(np.array([x]),np.array([zh]))[0])
    for gi,(a,b) in enumerate(gaps):
        if gi%2==0:   # five-bar gate
            w=3.3;c_=(a+b)/2;[s.box((c_+q_*w/2,y0(c_)+.62,zh),(.16,1.35,.16),wd,bevel=.02) for q_ in(-1,1)];[s.box((c_,y0(c_)+y,zh+.05),(w-.18,.085,.035),wd,bevel=.006) for y in(.22,.42,.62,.84,1.08)];[s.box((c_+q_*(w/2-.14),y0(c_)+.65,zh+.05),(.08,.95,.05),wd,bevel=.006) for q_ in(-1,1)];tube(s,[(c_-w/2+.2,y0(c_)+.22,zh+.085),(c_+w/2-.25,y0(c_)+1.06,zh+.085)],.026,wd,6);snow and s.box((c_,y0(c_)+1.145,zh+.05),(w-.2,.05,.06),g,bevel=.02)
        else: [s.box((x,y0(x)+.50,zh),(.11,1.15,.11),wd,bevel=.02) for x in np.arange(a,b+.1,1.5)];[s.box(((a+b)/2,y0((a+b)/2)+y,zh+.06),(b-a+.6,.10,.04),wd,bevel=.006) for y in(.35,.80)];snow and s.box(((a+b)/2,y0((a+b)/2)+.87,zh+.06),(b-a+.6,.045,.06),g,bevel=.02)
    if snow: [s.mesh(*lump_((x,y0(x)+rs.uniform(.75,1.05),zh+rs.uniform(-.2,.35)),rs.uniform(.25,.5),rs),g) for x in np.arange(L,R,.42) if not any(a-.4<x<b+.4 for a,b in gaps)]
    # a milestone and a road sign with nothing on it
    haze(900,HAZE[se],.8);shoot(s,out,spp)
def lump_(c,r,rs,n=10):
    a=np.linspace(0,np.pi*.55,5);b=np.linspace(0,2*np.pi,n,endpoint=False);k=rs.uniform(.8,1.2,(5,n));V=[(c[0]+r*math.sin(p)*math.cos(q)*k[i,j],c[1]+r*.26*math.cos(p),c[2]+r*.6*math.sin(p)*math.sin(q)*k[i,j]) for i,p in enumerate(a) for j,q in enumerate(b)];return V,[[i*n+(j+1)%n,i*n+j,(i+1)*n+j,(i+1)*n+(j+1)%n] for i in range(4) for j in range(n)]
EXTRA['near']=near
