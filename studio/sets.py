import hashlib
# Rooms, outdoors, props and cast for the studio
from folk import *
import zlib
from PIL import ImageDraw,ImageFont,ImageFilter
TX='/home/claude/render5/tx/';os.makedirs(TX,exist_ok=True)
hsh=lambda s:zlib.crc32(s.encode())
def crisp(prof,ang=35,e=.06):
    """keeps the walls flat right up to the corners, so glass bends light as it should"""
    P=[np.array(p,float) for p in prof];o=[P[0]]
    for i in range(1,len(P)):
        a,b=P[i-1],P[i];d=b-a;L=np.linalg.norm(d)
        if L<1e-9: continue
        def turn(j):
            if j<=0 or j>=len(P)-1: return False
            u,v=P[j]-P[j-1],P[j+1]-P[j];n=np.linalg.norm(u)*np.linalg.norm(v);return n>0 and math.degrees(math.acos(np.clip(u@v/n,-1,1)))>ang
        k=min(.0006,L*.2) if L<.02 else .0009
        if turn(i-1): o.append(a+d/L*k)
        if turn(i): o.append(b-d/L*k)
        o.append(b)
    return o
def lathe(s,prof,at,mat,seg=64,tilt=0,yaw=0,sub=0,smooth=True,squash=1.):
    """prof: (radius, height) points. Turns round the upright axis"""
    prof=crisp(prof)
    w=np.linspace(0,2*np.pi,seg,endpoint=False);V=np.concatenate([np.stack([r*np.cos(w),np.full(seg,h),r*np.sin(w)*squash],1) for r,h in prof])@(RY(yaw)@RZ(tilt)).T+np.array(at);i=np.arange(seg);j=(i+1)%seg;F=np.concatenate([np.stack([q*seg+i,(q+1)*seg+i,(q+1)*seg+j,q*seg+j],1) for q in range(len(prof)-1)]);return s.mesh(V,F,mat,sub=sub,smooth=smooth)
def tube(s,P,r,mat,seg=12):
    P=np.array(P,float);T=nrm_(np.gradient(P,axis=0));r=np.broadcast_to(r,len(P));V=[];a=None
    for p,t,q in zip(P,T,r):
        a=nrm(np.cross(t,[.1,.2,.97])) if a is None else nrm(a-t*(a@t));b=np.cross(t,a);w=np.linspace(0,2*np.pi,seg,endpoint=False);V.append(p+q*(np.cos(w)[:,None]*a+np.sin(w)[:,None]*b))
    i=np.arange(seg);j=(i+1)%seg;return s.mesh(np.concatenate(V),np.concatenate([np.stack([q*seg+i,q*seg+j,(q+1)*seg+j,(q+1)*seg+i],1) for q in range(len(P)-1)]),mat)
def curve(P,n=40):   # smooth line through points
    from scipy.interpolate import CubicSpline
    P=np.array(P,float);t=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]);return CubicSpline(t,P)(np.linspace(0,t[-1],n))
def frame(n,up=(0,1,0)):   # axes for something flat that faces n
    n=nrm(n);u=np.array(up,float);u=u-n*(u@n);u=nrm(u) if np.linalg.norm(u)>1e-3 else nrm(np.cross(n,[1,0,0]));r=np.cross(u,n);return r,u,n
def slab(s,at,n,up,w,h,t,mat,r=.008,face=None,facemat=None,inset=.0,bevel=.0015):
    """rounded rectangle block facing n. facemat goes on the front with its own picture"""
    R,U,N=frame(n,up);q=[];k=8
    for cx,cy,a0 in((w/2-r,h/2-r,0),(-w/2+r,h/2-r,90),(-w/2+r,-h/2+r,180),(w/2-r,-h/2+r,270)): q+=[(cx+r*math.cos(math.radians(a0+i*90/k)),cy+r*math.sin(math.radians(a0+i*90/k))) for i in range(k+1)]
    q=np.array(q);m=len(q);at=np.array(at,float);P=lambda z,sc=0:at+(q[:,:1]*(1-sc/w*2))*R+(q[:,1:]*(1-sc/h*2))*U+N*z
    b=min(bevel,t*.4);V=np.concatenate([P(-t/2,b),P(-t/2+b),P(t/2-b),P(t/2,b),[at-N*t/2],[at+N*t/2]]);i=np.arange(m);j=(i+1)%m;F=np.concatenate([np.stack([a*m+i,a*m+j,(a+1)*m+j,(a+1)*m+i],1) for a in range(3)]+[np.stack([np.full(m,4*m),j,i,i],1),np.stack([np.full(m,4*m+1),3*m+i,3*m+j,3*m+j],1)]);o=s.mesh(V,F,mat,smooth=False)
    if facemat is not None: iw,ih=w-2*inset,h-2*inset;C=[at+R*x*iw/2+U*y*ih/2+N*(t/2+.0004) for x,y in((-1,-1),(1,-1),(1,1),(-1,1))];s.mesh(C,[[0,1,2,3]],facemat,uv=[[0,0],[1,0],[1,1],[0,1]],T=[[0,1,2,3]],smooth=False)
    return o
def picmat(f,rough=.6,emit=0,coat=0):
    m=Mat('pic');x=m.tex(f,vec=m.co('UV'),ext='EXTEND',cubic=True);m.L(x.outputs[0],m.I['Base Color']);m.I['Roughness'].default_value=rough;m.I['Coat Weight'].default_value=coat
    if emit: m.L(x.outputs[0],m.I['Emission Color']);m.I['Emission Strength'].default_value=emit
    return m.m
def font(z,w='bold'):
    f='/tmp/ar/arch-'+w+'.ttf'
    for p in (f,'/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'):
        if os.path.exists(p): return ImageFont.truetype(p,z)
def art(name,w,h,fn,bg='#fff',ss=2):
    """draws a small flat design once, for a screen, a label or a sheet of paper"""
    f=TX+name+'.png'
    if not os.path.exists(f) or os.path.getmtime(f)<os.path.getmtime(__file__): I=Image.new('RGB',(w*ss,h*ss),bg);d=ImageDraw.Draw(I);fn(d,ss,I);I.save(f)
    return f
def ctext(d,x,y,t,z,c,s=1,anchor='mm',w='bold'): d.text((x*s,y*s),t,font=font(int(z*s),w),fill=c,anchor=anchor)
def scr_999(d,s,I):
    for y in range(I.height): d.line([(0,y),(I.width,y)],fill=tuple(int(a+(b-a)*y/I.height) for a,b in zip((38,12,16),(104,18,22))))
    ctext(d,180,120,'Emergency call',22,'#f3c9c6',s);ctext(d,180,210,'999',104,'#fff',s);ctext(d,180,290,'Speaker on',22,'#f3c9c6',s)
    for i,(x,c) in enumerate(((80,'#ffffff33'),(180,'#ffffff33'),(280,'#ffffff33'))): d.ellipse([(x-34)*s,(430-34)*s,(x+34)*s,(430+34)*s],fill='#8a3a3c' if i!=1 else '#f4f1ee')
    d.polygon([(166*s,424*s),(174*s,424*s),(184*s,414*s),(184*s,446*s),(174*s,436*s),(166*s,436*s)],fill='#5a1418');d.arc([176*s,416*s,196*s,444*s],-50,50,fill='#5a1418',width=3*s)
    d.ellipse([(180-42)*s,(610-42)*s,(180+42)*s,(610+42)*s],fill='#e5342a');d.rounded_rectangle([(180-22)*s,(610-6)*s,(180+22)*s,(610+6)*s],6*s,fill='#fff')
def phone(s,at,n,up,screen=None,scr='999',emit=1.6,k=1.):
    f=screen or art('scr_999',360,740,scr_999);slab(s,at,n,up,.074*k,.152*k,.0085*k,flat('#101214',.25,metal=.4,coat=.6),r=.0095*k,facemat=picmat(f,.12,emit,.8),inset=.0028*k,bevel=.0018)
    R,U,N=frame(n,up);return np.array(at)
GLASS=lambda:flat('#f4fbfd',.02,trans=1,ior=1.45);WATER=lambda c='#e9f6fb':flat(c,.0,trans=1,ior=1.33)
def tumbler(s,at,fill=.6,c='#e9f6fb',h=.105,r=.036):
    lathe(s,[(0,.0),(r*.82,.0),(r*.86,.003),(r,h),(r-.0018,h),(r*.86-.0018,.009),(0,.009)],at,GLASS(),80)
    if fill: q=.009+(h-.012)*fill;rr=lambda y:(r*.86+(r-r*.86)*y/h)-.0021;lathe(s,[(0,.0095),(rr(.0095),.0095),(rr(q),q),(0,q)],at,WATER(c),80)
def mug(s,at,c='#c8553d',yaw=40,fill='#3b2314',k=1.):
    m=flat(c,.28,coat=.5);r=.041*k;h=.095*k;lathe(s,[(0,.0),(r*.86,0),(r*.95,.004),(r,.012),(r,h-.002),(r-.0015,h),(r-.004,h-.001),(r-.0045,.01),(0,.008)],at,m,80);A=np.array(at);R=RY(yaw);tube(s,[A+R@np.array([r-.002+.030*k*math.sin(t)*1.0,h*.5+h*.33*math.cos(t),0]) for t in np.linspace(0,math.pi,22)],.0058*k,m,14)
    if fill: lathe(s,[(0,h*.84),(r-.0044,h*.84)],at,flat(fill,.08,coat=.3),64)
def spoon(s,at,yaw=0,L=.14,m=None):
    m=m or flat('#c9cdd0',.18,metal=1);R=RY(yaw);A=np.array(at,float);P=[A+R@np.array([float(x),float(.004+.010*math.sin(max(0,(x/L-.25))*2.2)),0.]) for x in np.linspace(.03,L,20)];tube(s,P,np.linspace(.0022,.0036,20),m,10);w=np.linspace(0,2*np.pi,32,endpoint=False);V=[];rs_=np.linspace(0,1,7)
    for q in rs_: V.append(A+np.stack([.021*q*np.cos(w)+.012,.0065*q*q+.0005+0*w,.0145*q*np.sin(w)],1)@R.T)
    i=np.arange(32);j=(i+1)%32;s.mesh(np.concatenate(V),np.concatenate([np.stack([a*32+i,a*32+j,(a+1)*32+j,(a+1)*32+i],1) for a in range(6)]),m,solid=.0012)
def plate(s,at,r=.13,c='#efece4'): lathe(s,[(0,.004),(r*.62,.004),(r*.72,.010),(r,.020),(r+.001,.0225),(r-.004,.0225),(r*.72,.0135),(r*.62,.0075),(0,.0075)],at,flat(c,.2,coat=.5),96)
def bowl(s,at,r=.08,h=.055,c='#e7e2d6',fill=None): lathe(s,[(0,0),(r*.45,0),(r*.5,.004),(r*.86,h*.55),(r,h),(r-.004,h),(r*.86-.004,h*.55),(r*.46,.009),(0,.008)],at,flat(c,.25,coat=.5),96);fill and lathe(s,[(0,h*.7),(r*.90,h*.7)],at,flat(fill,.3),64)
def cloth(s,at,size,mat,floor=0,over=(),frames=45,n=46 if not DRAFT else 26,yaw=0,drop=.25,stiff=1.,thick=.003,wrinkle=.02,pinc=None,seed=0,sheet=None,cutout=None):
    """a loose sheet that falls over whatever is in 'over' (world meshes) and settles"""
    w,d=size;nx=n;nz=max(8,int(n*d/w));rs=np.random.RandomState(seed);X,Z=np.meshgrid(np.linspace(-w/2,w/2,nx),np.linspace(-d/2,d/2,nz));Y=ndi.gaussian_filter(rs.normal(size=X.shape),3)*wrinkle*8;V=np.stack([X.ravel(),Y.ravel(),Z.ravel()],1)@RY(yaw).T+np.array(at)+[0,drop,0];i=np.arange(nx*nz).reshape(nz,nx);F=np.stack([i[1:,:-1].ravel(),i[1:,1:].ravel(),i[:-1,1:].ravel(),i[:-1,:-1].ravel()],1);F=F[~cutout(X.ravel()[F].mean(1),Z.ravel()[F].mean(1))] if cutout else F;uv=np.stack([(X.ravel()/w+.5)*w,(Z.ravel()/d+.5)*d],1);U_=np.unique(F);M_=np.full(len(V),-1);M_[U_]=np.arange(len(U_));V,uv,F=V[U_],uv[U_],M_[F];o=s.mesh(V,F,mat,uv,F);m=o.modifiers.new('cl','CLOTH');q=m.settings;q.quality=6;q.mass=.25;q.tension_stiffness=12*stiff;q.compression_stiffness=10*stiff;q.shear_stiffness=4*stiff;q.bending_stiffness=.12*stiff;q.air_damping=1.5;c=m.collision_settings;c.distance_min=.004;c.collision_quality=3;c.use_self_collision=True;c.self_distance_min=.004;cl=[]
    for P,G in over: b=s.mesh(P,G,flat('#888'),name='c');b.modifiers.new('c','COLLISION');b.collision.thickness_outer=.004;b.collision.cloth_friction=20;b.hide_render=True;cl.append(b)
    if floor is not None: b=s.mesh([[-9,floor,-9],[9,floor,-9],[9,floor,9],[-9,floor,9]],[[3,2,1,0]],flat('#888'),smooth=False);b.modifiers.new('c','COLLISION');b.collision.thickness_outer=.004;b.collision.cloth_friction=30;b.hide_render=True;cl.append(b)
    m.point_cache.frame_end=frames+1;s.S.frame_end=frames+1
    for fr in range(1,(frames if not DRAFT else 24)+1): s.S.frame_set(fr)
    e=o.evaluated_get(bpy.context.evaluated_depsgraph_get());q=np.empty(len(e.data.vertices)*3,np.float32);e.data.vertices.foreach_get('co',q);q=q.reshape(-1,3).astype(float);Q=np.stack([q[:,0],q[:,2],-q[:,1]],1);[bpy.data.objects.remove(x) for x in [o,*cl]];s.S.frame_set(1);return s.mesh(Q,F,mat,uv,F,sub=1,solid=thick)
def bodymesh(p): return (p.P[:NB],GR['body'][0])
# ---- rooms
def outside(s,name,x,y,z,w,h,rot=0,strength=1.6):
    """a view through a window, taken from a real captured place"""
    f=fetch(name,lambda q:q.endswith('2k.hdr') or q.endswith('1k.hdr'));f=next((q for q in f if '2k' in q),f[0]);m=Mat('view');t=m.N('ShaderNodeTexEnvironment');t.image=bpy.data.images.load(f);g=m.N('ShaderNodeNewGeometry');mp=m.N('ShaderNodeMapping');mp.vector_type='VECTOR';mp.inputs['Rotation'].default_value=(0,0,math.radians(rot));v=m.N('ShaderNodeVectorMath',operation='SUBTRACT');m.L(g.outputs['Position'],v.inputs[0]);v.inputs[1].default_value=B((x,y-.15,z+2.2));m.L(v.outputs[0],mp.inputs[0]);m.L(mp.outputs[0],t.inputs[0]);e=m.N('ShaderNodeEmission');m.L(t.outputs[0],e.inputs[0]);e.inputs[1].default_value=strength;m.L(e.outputs[0],m.nt.nodes['Material Output'].inputs[0]);return s.mesh([[x-w/2,y-h/2,z],[x+w/2,y-h/2,z],[x+w/2,y+h/2,z],[x-w/2,y+h/2,z]],[[0,1,2,3]],m.m,smooth=False)
def curtain(s,x,y0,y1,z,w,c,seed=0):
    n=90;rs=np.random.RandomState(seed);u=np.linspace(0,1,n);v=np.linspace(0,1,24);ph=np.cumsum(rs.uniform(.7,1.3,n));ph=ph/ph[-1]*2*np.pi*max(3,w/.085);V=[];
    for t in v: am=.020+.014*t;V.append(np.stack([x+(u-.5)*w*(1+.05*t)+.008*np.sin(ph*2+t*2),np.full(n,y1+(y0-y1)*t),z+am*np.sin(ph+.5*np.sin(t*3))],1))
    i=np.arange(n-1);F=np.concatenate([np.stack([a*n+i,(a+1)*n+i,(a+1)*n+i+1,a*n+i+1],1) for a in range(23)]);U=np.stack([np.tile(u*w*1.6,24),np.repeat(v*(y1-y0),n)],1);return s.mesh(np.concatenate(V),F,fabric(c,'linen',uvtile=4),U,F,sub=1,solid=.002)
def window(s,x,y,z,w=1.1,h=1.15,view='residential_garden',rot=0,cur='#cfc6b4',night=False,strength=1.8):
    if night: s.mesh([[x-w/2,y-h/2,z-.06],[x+w/2,y-h/2,z-.06],[x+w/2,y+h/2,z-.06],[x-w/2,y+h/2,z-.06]],[[0,1,2,3]],flat('#060a14',.05,coat=1),smooth=False)
    else: outside(s,view,x,y,z-.10,w*1.5,h*1.5,rot,strength)
    m=flat('#f1efea',.35);t=.045;[s.box(c,q,m) for c,q in(((x-w/2,y,z),(t,h+t,.07)),((x+w/2,y,z),(t,h+t,.07)),((x,y+h/2,z),(w+t,t,.07)),((x,y-h/2,z),(w+t,t,.07)),((x,y,z-.005),(t*.8,h,.045)),((x,y+h*.18,z-.005),(w,t*.6,.04)),((x,y-h/2-.03,z+.05),(w+.18,.028,.17)))]
    if cur: r=flat('#5b4a3a',.4,metal=.3);tube(s,[(x-w/2-.32,y+h/2+.14,z+.10),(x+w/2+.32,y+h/2+.14,z+.10)],.011,r);[curtain(s,x+q*(w/2+.13),y-h/2-.35,y+h/2+.135,z+.10,.34,cur,int(q)+2) for q in(-1,1)]
def picture(s,x,y,z,w=.5,h=.36,view='wildflower_field',rot=0,fr='#6b4a30'):
    outside(s,view,x,y,z+.006,w,h,rot,.55);m=scanned('dark_wood',.5) if fr=='wood' else flat(fr,.4);t=.028;[s.box(c,q,m,bevel=.003) for c,q in(((x-w/2,y,z+.012),(t,h+t,.026)),((x+w/2,y,z+.012),(t,h+t,.026)),((x,y+h/2,z+.012),(w+t,t,.026)),((x,y-h/2,z+.012),(w+t,t,.026)))]
STY=[dict(w='#93aa9f',f='WoodFloor051',c='#d8cfbd',sofa='sofa_02',tab='side_table_01',pl='potted_plant_01'),dict(w='#b9ad9a',f='WoodFloor040',c='#8b9a86',sofa='Sofa_01',tab='side_table_tall_01',pl='potted_plant_04'),dict(w='#8397a8',f='WoodFloor043',c='#e2dccd',sofa='sofa_02',tab='ClassicNightstand_01',pl='pachira_aquatica_01'),dict(w='#c2a58d',f='WoodFloor044',c='#6f7f8d',sofa='sofa_02',tab='small_wooden_table_01',pl='potted_plant_02'),dict(w='#a3a99b',f='WoodFloor034',c='#c98f63',sofa='sofa_02',tab='side_table_01',pl='potted_plant_01'),dict(w='#c9c3b6',f='WoodFloor051',c='#546b78',sofa='Sofa_01',tab='painted_wooden_nightstand',pl='potted_plant_04')]
ROOM=[dict(w='#6f8a80',f='WoodFloor043',c='#c9b79a',sofa='sofa_02',tab='side_table_01',pl='potted_plant_01'),dict(w='#b39c82',f='WoodFloor040',c='#6f7f6a',sofa='Sofa_01',tab='side_table_01',pl='potted_plant_04'),dict(w='#637789',f='WoodFloor043',c='#c9bfa8',sofa='sofa_02',tab='ClassicNightstand_01',pl='pachira_aquatica_01'),dict(w='#b08a70',f='WoodFloor034',c='#566878',sofa='sofa_02',tab='small_wooden_table_01',pl='potted_plant_02'),dict(w='#89927e',f='WoodFloor034',c='#a8693f',sofa='sofa_02',tab='side_table_01',pl='potted_plant_01'),dict(w='#bdb09a',f='WoodFloor043',c='#4a6070',sofa='Sofa_01',tab='painted_wooden_nightstand',pl='potted_plant_04')]
def gobo(s,to,d,w=1.3,h=1.5,dist=3.2,nx=2,ny=3,bar=.07,off=(0,0)):
    """an unseen window between the sun and the scene, so the light falls in panes"""
    R,U,N=frame(nrm(d),(0,1,0));c=np.array(to,float)+N*dist+R*off[0]+U*off[1];q=[];big=5.
    q+=[(-big,-w/2,-big,big),(w/2,big,-big,big),(-w/2,w/2,-big,-h/2),(-w/2,w/2,h/2,big)]+[(-w/2+w*i/nx-bar/2,-w/2+w*i/nx+bar/2,-h/2,h/2) for i in range(1,nx)]+[(-w/2,w/2,-h/2+h*i/ny-bar/2,-h/2+h*i/ny+bar/2) for i in range(1,ny)]
    V=[];F=[]
    for a,b,e,f in q: k=len(V);V+=[c+R*x+U*y for x,y in((a,e),(b,e),(b,f),(a,f))];F.append([k,k+1,k+2,k+3])
    o=s.mesh(V,F,flat('#000000'),smooth=False);o.visible_camera=o.visible_diffuse=o.visible_glossy=o.visible_transmission=o.visible_volume_scatter=False;return o
def living(s,v=0,back=-2.0,night=False,sofa=True,win=1.25,fill=1.,plant=True,rug=None,sofax=-1.1,pic=True,tab=True,winlight=1.,sunto=None):
    S=ROOM[v%len(ROOM)];y=1.42;W,H=1.30,1.40;hb=win is not None;s.sky('small_empty_room_1',.30 if not night else .05,rot=90);s.floor(scanned(S['f'],1.9));wm=scanned('beige_wall_001',2.4,tint=S['w'],nst=.6);s.wall(wm,-9,9,back,2.75,hole=(win-W/2,win+W/2,y-H/2,y+H/2) if hb else None);s.box((0,.07,back+.012),(18,.14,.024),flat('#e6e2d8',.35));C=s.S.collection.objects
    if hb:
        b4=set(o.name for o in C);window(s,win,y,back-.03,W,H,['garden_nook','greenwich_park_02','greenwich_park','suburban_field_01','sunny_rose_garden','belfast_farmhouse'][v%6],[200,60,60,140,200,20][v%6],S['c'],night,strength=4.2)
        for o in C:
            if o.name not in b4 and o.data.materials and o.data.materials[0].name.startswith('view'): o.visible_shadow=o.visible_diffuse=False
    t=np.array(sunto if sunto is not None else (-.25,0,.15),float)
    if not night:
        if hb and back<-1.2: d=np.array([win,y,back])-t;s.sun(tuple(d),17*winlight,(1,.74,.48),.7);sd=-1
        else: d=np.array([-2.0,1.75,1.55]);s.sun(tuple(d),9,(1,.78,.54),.8);gobo(s,t+np.array([0,.45,-.3]),d);sd=1
        hb and s.area((win,y,back+.04),(win-.35,.5,back+2.4),75*winlight,1.2,(.82,.91,1.),sy=1.3);s.area((-2.6,2.3,2.8),(0,.5,0),(34 if sd<0 else 18)*fill,2.2,(.84,.90,1.));s.area((2.4,1.5,2.6),(0,.6,0),(16 if sd<0 else 22)*fill,1.8,(1.,.93,.84))
        s.expo=.22
    else: s.area((-1.8,2.2,1.8),(0,.4,0),26*fill,.7,(1,.74,.44));s.area((2.7,2.0,1.4),(0,.5,0),17*fill,1.6,(.42,.58,1));s.expo=.25
    if sofa:
        s.model(S['sofa'],(sofax,0,back+.52),0);import acts;acts.pillow(s,(sofax-.52,.42,back+.42),(.42,.42),.15,'#c98a3a',8,72);acts.pillow(s,(sofax+.50,.42,back+.44),(.40,.40),.14,'#3f5a66',-10,70)
    if tab:
        import acts;x=sofax+1.22 if sofax<0 else sofax-1.22;s.model(S['tab'],(x,0,back+.38),0);k=s.dims(S['tab'])[2];acts.lampp(s,(x,k,back+.34),True,'#f0d3a0',1.2)
    if plant: s.model(S['pl'],((win or 1.2)-.98 if (win or 1.2)>0 and not (sofa and abs((win or 1.2)-.98-sofax-1.22)<.5) else (win or 1.2)+.95,0,back+.38),30*v,size=1.15)
    if pic: picture(s,sofax-.35,1.66,back,.46,.60,'misty_pines',40+30*v);picture(s,sofax+.30,1.74,back,.34,.44,'wildflower_field',90+40*v,'#23201c');picture(s,sofax+.68,1.60,back,.30,.38,'stream',10+50*v,'#c9b79a')
    if rug: s.mesh([[rug[0]-rug[2]/2,.006,rug[1]-rug[3]/2],[rug[0]+rug[2]/2,.006,rug[1]-rug[3]/2],[rug[0]+rug[2]/2,.006,rug[1]+rug[3]/2],[rug[0]-rug[2]/2,.006,rug[1]+rug[3]/2]],[[3,2,1,0]],scanned('Carpet008',.9,tint=rug[4] if len(rug)>4 else '#8a4a3e'),smooth=False,solid=.012)
BACKS=[('lythwood_room',200),('kiara_interior',30),('lythwood_lounge',120),('cabin',60),('anniversary_lounge',180),('comfy_cafe',90)]
def studio(s,wall='#9fb0a8',top='WoodFloor040',back=-.55,power=1.,tint=None,size=1.,topsize=1.2,sky=None,sk=.45,hue=None):
    """a table top for close-ups, in a real room that falls out of focus behind it"""
    h=int(hashlib.md5((wall+str(top)).encode()).hexdigest()[:6],16);n,r=BACKS[h%len(BACKS)];s.sky(sky or n,.55,rot=r,res='2k');t,tc=[(('WoodFloor043',1.1),'#b9a58c'),(('WoodFloor034',.9),None),(('WoodFloor040',1.15),'#9a6f48'),(('WoodFloor043',1.1),None),(('WoodFloor051',1.0),'#8a6a4e')][h//7%5] if top.startswith('WoodFloor') else ((top,topsize),None);tint=tint or tc;s.mesh([[-3,-.0151,back-.05],[3,-.0151,back-.05],[3,-.0151,2.5],[-3,-.0151,2.5]],[[3,2,1,0]],scanned(t[0],t[1],tint=tint),[[0,0],[6/t[1],0],[6/t[1],(2.55-back)/t[1]],[0,(2.55-back)/t[1]]],[[3,2,1,0]],smooth=False,solid=.03)
    d=np.array([1.25,1.05,-1.10]);s.sun(tuple(d),7.2*power,(1,.84,.64),.9);gobo(s,(0,.03,0),d,.62*size,.75*size,1.4,2,2,.035);s.area((-.9*size,1.0*size,.85*size),(0,.05,0),7*power*size**2,.7*size,(.90,.94,1));s.area((.2*size,.9*size,-.6*size),(0,.05,0),3*power*size**2,.4*size,(1,.88,.72));s.expo=.32
def outdoors(s,sky,ground,rot=0,strength=1.,size=2.2,sun=None,suncol=(1,.94,.84),grass=None,seed=1,res='2k',far=3.6,gt=None):
    s.sky(sky,strength*.75,rot,res);s.floor(scanned(ground,size,tint=gt),size=far)
    if sun: s.sun((sun[0]*1.25,sun[1]*.62,-abs(sun[2])*.55),6.5,(1,.80,.56),.8);s.area((-2.5,2.6,3.),(0,.6,0),55,2.6,(.80,.88,1));s.expo=.05
    if grass: turf(s,*grass,seed=seed)
def turf(s,x0,x1,z0,z1,n=60000,c='#4f6a2a',h=.075,seed=1,avoid=None):
    """individual blades of grass"""
    rs=np.random.RandomState(seed);x,z=rs.uniform(x0,x1,n),rs.uniform(z0,z1,n)
    if avoid is not None: k=~avoid(x,z);x,z=x[k],z[k]
    n=len(x);L=rs.gamma(6,h/6,n);a=rs.uniform(0,6.28,n);b=rs.uniform(.15,.75,n);t=np.linspace(0,1,5)[None,:];P=np.stack([x[:,None]+np.cos(a)[:,None]*L[:,None]*b[:,None]*t**2,L[:,None]*(t-.25*b[:,None]*t**2),z[:,None]+np.sin(a)[:,None]*L[:,None]*b[:,None]*t**2],2);m=Mat('grass');q=m.N('ShaderNodeHairInfo');cc=lin(hx(c));m.L(m.mix(m.mix(tuple(cc*.55),tuple(np.minimum(cc*np.array([2.0,1.7,1.3]),1)),q.outputs['Random'],'MIX'),m.rng(q.outputs['Intercept'],0,.7,.35,1.1)),m.I['Base Color']);m.I['Roughness'].default_value=.5;m.I['Subsurface Weight'].default_value=0;strands(s,P,.0019,.0004,m.m)
def scatter(s,name,pts,size=None,seed=0,rnd=.3,**k):
    """copies of one model at several places"""
    rs=np.random.RandomState(seed);ms=None
    for i,(x,z,*r) in enumerate(pts):
        if ms is None: ms=s.model(name,(x,0,z),rs.uniform(0,360),**({'size':size} if size else {}),**k);base=(x,z);M0=[o.matrix_world.copy() for o in ms]
        else:
            q=Matrix.Translation(B((x,0,z)))@Matrix.Rotation(rs.uniform(0,6.28),4,'Z')@Matrix.Scale(rs.uniform(1-rnd,1+rnd),4)@Matrix.Translation(Vector(B((base[0],0,base[1])))*-1)
            for o,m in zip(ms,M0): c=o.copy();c.matrix_world=q@m;s.S.collection.objects.link(c)
# ---- who's who. Helpers wear yellow; the person being helped wears white or grey
CAST={
'dee':dict(skin='#8d5a3a',sex=1,hair='fade',hc='#15100d',beard=.05,gm='jumper',top='#d59b1c',tr='#33415a',shoe='#7a4a2c'),
'mei':dict(skin='#d9a074',sex=0,hair='pony',hc='#1d1411',gm='tee',top='#d59b1c',tr='#2f3b50',shoe='#8a8f96',body=dict(race={'asian':1.})),
'amir':dict(skin='#c98f63',sex=1,hair='short',hc='#1d1512',beard=.10,gm='shirt',top='#d59b1c',tr='#3a4350',shoe='#3a2a20'),
'zara':dict(skin='#c68a5e',sex=0,hijab='#3f6f78',hc='#241812',gm='jumper',top='#d59b1c',tr='#2c3340',shoe='#8a8f96'),
'joy':dict(skin='#7a4a2e',sex=0,hair='curls',hc='#15100d',gm='tee',top='#d59b1c',tr='#3d4a63',shoe='#7a4a2c'),
'kai':dict(skin='#6b4129',sex=1,hair='locs',hc='#17110f',gm='tee',top='#d59b1c',tr='#3a4350',shoe='#7a4a2c'),
'liv':dict(skin='#f4cfb0',sex=0,hair='bun',hc='#8a4f24',gm='jumper',top='#d59b1c',tr='#3d4a63',shoe='#7a4a2c',eyes='green'),
'tom':dict(skin='#eebf98',sex=1,hair='short',hc='#3a2618',beard=.07,gm='tee',top='#dedbd3',tr='#5a6f8c',eyes='blue',shoe='#5b4636'),
'ann':dict(skin='#f2c9a6',sex=0,hair='bob',hc='#8a5a2e',gm='jumper',top='#dedbd3',tr='#5f6d7d',eyes='green',shoe='#5b4636'),
'eve':dict(skin='#f0c5a0',sex=0,hair='long',hc='#3a2418',gm='tee',top='#dedbd3',tr='#5a6f8c',eyes='brownlight',shoe='#5b4636'),
'pat':dict(skin='#f0c39c',sex=1,age=.78,hair='grey',hc='#a9a6a0',gm='shirt',top='#d4d6d4',tr='#5b5f63',eyes='grey',glasses=1,shoe='#4a3426',old=1),
'max':dict(skin='#f3cba9',sex=1,hair='quiff',hc='#a8763c',gm='shirt',top='#dedbd3',tr='#4f5d70',eyes='blue',shoe='#5b4636'),
'nia':dict(skin='#8d5a3a',sex=0,hair='puff',hc='#1a1210',gm='tee',top='#dedbd3',tr='#5a6f8c',shoe='#5b4636'),
}
def look(n,**k): return {**CAST[n],**k}
def grown(s,n,h=None,face=(),**k): L=look(n,**k);return Folk(s,L,h or (1.78 if L['sex'] else 1.66),face)
def child(s,skin='#eebf98',hc='#6b4426',top='#7fa9c4',tr='#6a5140',h=.92,age=.055,face=(),hair='short',**k): return Folk(s,dict(skin=skin,sex=.4,age=age,hair=hair,hc=hc,gm='tee',top=top,tr=tr,shoe='#8a8f96',brow='eyebrow009',**k),h,face)
def baby(s,skin='#f0c5a0',hc='#7a5232',top='#e6dcc6',tr='#8fa9b8',h=.64,face=(),**k): return Folk(s,dict(skin=skin,sex=.4,age=0.,hair=k.pop('hair','baby'),hc=hc,gm='jumper',fab='terry',top=top,tr=tr,trfab='jersey',shoe=None,brow='eyebrow009',body=dict(scale={'head':1.08}),**k),h,face)
def dressbaby(p,**k): return p.dress(shoes=False,**k)
# ---- labels that sit on top of the picture as sharp text
def esc(t): return t.replace('&','&amp;').replace('<','&lt;')
class Labels:
    def __init__(s,shot): s.s=shot;s.o=[]
    def pos(s,p): return s.s.px(p) if len(p)==3 else p
    def tag(s,p,t,z=11,w=None,c='#0f2430',f='#fff'):
        x,y=s.pos(p);w=w or max(22,len(t)*z*.53+12);h=z*1.62;x=min(max(x,w/2+5),195-w/2);y=min(max(y,h/2+5),135-h/2);s.o.append(f'<g><rect x="{x-w/2:.1f}" y="{y-h/2:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{h*.32:.1f}" fill="{c}" fill-opacity=".9"/><text x="{x:.1f}" y="{y+z*.36:.1f}" font-size="{z}" font-weight="700" text-anchor="middle" fill="{f}" font-family="Archivo,Arial,sans-serif">{esc(t)}</text></g>')
    def say(s,p,t,to,z=12):
        x,y=s.pos(p);a,b=s.pos(to);w=len(t)*z*.54+16;h=z*1.9;x=min(max(x,w/2+5),195-w/2);y=min(max(y,h/2+5),135-h/2);d=np.array([a-x,b-y]);d=d/(np.linalg.norm(d)+1e-6);n=np.array([-d[1],d[0]]);c=np.array([x,y]);e=np.array([a,b]);L=min(np.linalg.norm(e-c)-3,h*.5+13+abs(d[0])*w*.35);t1=c+d*L;s.o.append(f'<g><path d="M{x-w/2+h*.4:.1f} {y-h/2:.1f}h{w-h*.8:.1f}a{h*.4:.1f} {h*.4:.1f} 0 0 1 {h*.4:.1f} {h*.4:.1f}v{h*.2:.1f}a{h*.4:.1f} {h*.4:.1f} 0 0 1 -{h*.4:.1f} {h*.4:.1f}h-{w-h*.8:.1f}a{h*.4:.1f} {h*.4:.1f} 0 0 1 -{h*.4:.1f} -{h*.4:.1f}v-{h*.2:.1f}a{h*.4:.1f} {h*.4:.1f} 0 0 1 {h*.4:.1f} -{h*.4:.1f}z" fill="#fff"/><path d="M{(c+n*4.5)[0]:.1f} {(c+n*4.5)[1]:.1f}L{t1[0]:.1f} {t1[1]:.1f}L{(c-n*4.5)[0]:.1f} {(c-n*4.5)[1]:.1f}z" fill="#fff"/><text x="{x:.1f}" y="{y+z*.36:.1f}" font-size="{z}" font-weight="700" text-anchor="middle" fill="#0f2430" font-family="Archivo,Arial,sans-serif">{esc(t)}</text></g>')
    def arrow(s,a,b,w=4.4,c='#ffc629'):
        a,b=np.array(s.pos(a),float),np.array(s.pos(b),float);d=b-a;L=np.linalg.norm(d);d/=L;n=np.array([-d[1],d[0]]);h=w*1.9;k=b-d*h*1.05;P=[a+n*w/2,k+n*w/2,k+n*h,b,k-n*h,k-n*w/2,a-n*w/2];q='M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in P)+'z';s.o.append(f'<path d="{q}" fill="#0f2430" fill-opacity=".38" transform="translate(.9 1.1)"/><path d="{q}" fill="{c}" stroke="{c}" stroke-width="1.2" stroke-linejoin="round"/>')
    def ring(s,p,r=12,c='#ffc629',w=2.4): x,y=s.pos(p);s.o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="none" stroke="#0f2430" stroke-opacity=".35" stroke-width="{w+1.4}"/><circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="none" stroke="{c}" stroke-width="{w}"/>')
    def cross(s,p,r=9): x,y=s.pos(p);s.o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="#c62a1c"/><path d="M{x-r*.42:.1f} {y-r*.42:.1f}l{r*.84:.1f} {r*.84:.1f}M{x+r*.42:.1f} {y-r*.42:.1f}l-{r*.84:.1f} {r*.84:.1f}" stroke="#fff" stroke-width="{r*.3:.1f}" stroke-linecap="round"/>')
    def tick(s,p,r=9): x,y=s.pos(p);s.o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="#187253"/><path d="M{x-r*.45:.1f} {y+r*.02:.1f}l{r*.32:.1f} {r*.34:.1f}l{r*.6:.1f} -{r*.68:.1f}" fill="none" stroke="#fff" stroke-width="{r*.3:.1f}" stroke-linecap="round" stroke-linejoin="round"/>')
def scr_time(big,sub='',bg=('#0d1b26','#173247')):
    def f(d,s,I):
        a,b=[tuple(int(q[i:i+2],16) for i in(1,3,5)) for q in bg]
        for y in range(I.height): d.line([(0,y),(I.width,y)],fill=tuple(int(p+(q-p)*y/I.height) for p,q in zip(a,b)))
        d.arc([50*s,200*s,310*s,460*s],-90,200,fill='#ffc629',width=12*s);ctext(d,180,330,big,64,'#fff',s);ctext(d,180,520,sub,26,'#b9cad6',s)
    return f
def aed_face(d,s,I):
    d.rectangle([0,0,I.width,I.height],fill='#e8b61e');d.rounded_rectangle([20*s,20*s,420*s,520*s],26*s,fill='#f3f1ea');d.rounded_rectangle([44*s,44*s,396*s,210*s],14*s,fill='#dfe6ea');ctext(d,220,250,'AED',46,'#17202a',s)
    d.ellipse([190*s,66*s,250*s,126*s],fill='#c9b09a');d.rounded_rectangle([150*s,118*s,290*s,206*s],26*s,fill='#c9b09a');d.rounded_rectangle([166*s,130*s,196*s,172*s],6*s,fill='#fff',outline='#2a62a0',width=4*s);d.rounded_rectangle([256*s,160*s,286*s,202*s],6*s,fill='#fff',outline='#2a62a0',width=4*s)
    d.ellipse([70*s,310*s,190*s,430*s],fill='#1e8a4c');d.arc([102*s,342*s,158*s,398*s],-60,240,fill='#fff',width=8*s);d.line([130*s,334*s,130*s,366*s],fill='#fff',width=8*s);d.ellipse([250*s,310*s,370*s,430*s],fill='#e2571c');d.polygon([(318*s,326*s),(288*s,376*s),(308*s,376*s),(300*s,414*s),(334*s,362*s),(313*s,362*s)],fill='#fff');ctext(d,130,462,'ON',28,'#17202a',s);ctext(d,310,462,'SHOCK',28,'#17202a',s)
def aed(s,at,n=(0,1,.25),up=(0,.25,-1),k=1.):
    slab(s,at,n,up,.24*k,.29*k,.075*k,flat('#dba714',.45,coat=.2),r=.028*k,face=1,facemat=picmat(art('aed',440,540,aed_face),.4,.10,.3),inset=.012*k,bevel=.007);R,U,N=frame(n,up);tube(s,curve([A(at)+U*.145*k+R*x*k-N*.0+U*y*k for x,y in((-.07,-.005),(-.055,.04),(.055,.04),(.07,-.005))],24),.011*k,flat('#22282c',.6));return R,U,N
A=np.array
def pad(s,p,at,n,up,w=.095,h=.125): # sticks to the skin
    slab(s,A(at)+nrm(n)*.004,n,up,w,h,.0035,flat('#f4f4f1',.7),r=.02);slab(s,A(at)+nrm(n)*.0062,n,up,w*.5,h*.42,.001,flat('#2a62a0',.5),r=.01)
def drawn(name,w,h,fn): return art(name,w,h,fn)
def pen(s,at,d,k=1.,cap=True):
    """an adrenaline injector: a plain pen with an orange tip"""
    D=nrm(d);A0=np.array(at,float);tube(s,[A0-D*q*k for q in np.linspace(0,.018,4)],.0085*k,flat('#e2571c',.4),20);tube(s,[A0-D*q*k for q in np.linspace(.018,.125,8)],.0115*k,flat('#f1d21e',.35,coat=.3),24);tube(s,[A0-D*q*k for q in np.linspace(.050,.095,4)],.0119*k,flat('#f7f5ef',.4),24);cap and tube(s,[A0-D*q*k for q in np.linspace(.125,.142,4)],.0095*k,flat('#2a62a0',.4),20)
def cushion(s,pos,rot=0,size=.42,tilt=0,c='#b5653f',h=.13):
    import acts;return acts.pillow(s,pos,(size,size*.9),h,c,rot,tilt)
def thermo(s,at,n,up,txt='38.4',k=1.):
    def f(d,q,I): d.rectangle([0,0,I.width,I.height],fill='#c9d6c4');ctext(d,150,60,txt,74,'#17202a',q);ctext(d,262,40,'°C',28,'#17202a',q)
    R,U,N=frame(n,up);a=A(at);slab(s,a,n,up,.022*k,.085*k,.010*k,flat('#f3f1ea',.35,coat=.3),r=.0105*k);slab(s,a+N*.0052*k-U*.004*k,n,R*1.,.030*k,.0125*k,.001,flat('#8fa08a',.3),r=.002,facemat=picmat(art('th'+txt,300,120,f),.25,.12,.4));tube(s,[a+U*q*k for q in np.linspace(.042,.085,6)],np.linspace(.0052,.0030,6)*k,flat('#f3f1ea',.35),14);tube(s,[a+U*q*k for q in np.linspace(.085,.096,4)],.0028*k,flat('#c9cdd0',.2,metal=1),12);slab(s,a+N*.0052*k-U*.030*k,n,up,.010*k,.010*k,.002,flat('#2a62a0',.4),r=.0048*k)
def grip(p,sd,at,d,palm,kind='grip',pole=None,k=.62,curl=None): return p.hand(sd,at,d,palm,pole,kind,curl,k)
PICS={}
def pic(*keys,spp=28,sub=1):
    def w(f): PICS[keys[0]]=(f,keys,spp,sub);return f
    return w
