# People for the studio: posed MakeHuman bodies with simulated clothes and strand hair
from lib import *
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.spatial import cKDTree
from scipy import ndimage as ndi
from PIL import Image
import hashlib
DRAFT=bool(os.environ.get('DRAFT'))
SUB=[1]
SKD=PX+'skins/';CL=PX+'proxies/clothes/'
SKINS={'light':SKD+'young_caucasian_female/textures/young_lightskinned_female_diffuse2.png','lightm':SKD+'young_caucasian_male/textures/young_lightskinned_male_diffuse2.png','dark':SKD+'young_african_female/textures/young_darkskinned_female_diffuse.png','darkm':SKD+'young_african_male/textures/young_darkskinned_male_diffuse.png','old':SKD+'old_caucasian_male/textures/old_lightskinned_male_diffuse.png'}
@functools.lru_cache(None)
def meanface(f): a=np.asarray(Image.open(f).convert('RGB'),float)/255;n=a.shape[0];q=a[int(n*.42):int(n*.62),int(n*.80):int(n*.86)].reshape(-1,3);return lin(np.median(q,0))
@functools.lru_cache(None)
def bigskin(f):   # enlarge the skin map cleanly and take the shine baked round the eyes and mouth down a little
    o='/home/claude/render5/skin_'+os.path.basename(f)
    if not os.path.exists(o):
        im=Image.open(f).convert('RGB');im=im.resize((2048,2048),Image.LANCZOS);a=np.asarray(im,float);b=np.stack([ndi.gaussian_filter(a[...,i],1.6) for i in range(3)],-1);r=np.random.RandomState(1);n=ndi.gaussian_filter(r.normal(size=a.shape[:2]),1.1);n/=n.std();n2=ndi.gaussian_filter(r.normal(size=a.shape[:2]),7);n2/=n2.std();b=b*(1+.020*n[...,None])+n2[...,None]*np.array([2.2,-.6,-.9]);Image.fromarray(np.clip(b,0,255).astype(np.uint8)).save(o)
    return o
def skin(tone,male=0,blue=0,flush=0,old=0,wet=0,scalp=None):
    t=lin(hx(tone))*np.array([.90,.80,.70]);dark=t.mean()<.115;f=SKINS['old'] if old else SKINS[('dark' if dark else 'light')+('m' if male else '')];m=Mat('skin');uv=m.co('UV');x=m.tex(bigskin(f),vec=uv,cubic=True);g=np.clip(t/meanface(f),.2,5);c=m.mix(x.outputs[0],tuple(g))
    if blue: c=m.mix(c,(.60,.70,1.0),.6)
    if flush: c=m.mix(c,(1.12,.72,.68),flush)
    if scalp: a=m.N('ShaderNodeVertexColor');a.layer_name='scalp';c=m.mix(c,tuple(lin(hx(scalp))*.8),a.outputs[0],'MIX')
    m.L(c,m.I['Base Color']);o=m.co('Object')
    pore=m.N('ShaderNodeTexVoronoi');pore.inputs['Scale'].default_value=900;m.L(o,pore.inputs[0]);fine=m.noise(420,4,.6,o);mid=m.noise(60,3,.55,o)
    n=m.bump(pore.outputs[0],.16,.0006);n=m.bump(fine,.18,.0007,n);n=m.bump(mid,.10,.0015,n);m.L(n,m.I['Normal'])
    m.L(m.rng(m.noise(35,3,.5,o),.3,.7,.36 if wet else .44,.52 if wet else .62),m.I['Roughness']);m.I['Specular IOR Level'].default_value=.45;m.I['Subsurface Weight'].default_value=.18 if not dark else .10;m.I['Subsurface Radius'].default_value=(1.,.36,.18);m.I['Subsurface Scale'].default_value=.012;m.I['Coat Weight'].default_value=.06;m.I['Coat Roughness'].default_value=.35;return m.m
def cutout(f,c,gain=.5):
    m=Mat('cut');x=m.tex(f,ext='CLIP',vec=m.co('UV'));bw=m.N('ShaderNodeRGBToBW');m.L(x.outputs[0],bw.inputs[0]);m.L(m.mix(m.rng(bw.outputs[0],0,gain,.4,1.2),tuple(lin(hx(c)))),m.I['Base Color']);m.L(x.outputs[1],m.I['Alpha']);m.I['Roughness'].default_value=.6;return m.m
# ---- cloth
FAB={'jersey':('cotton_jersey',.22),'knit':('knitted_fleece',.30),'denim':('denim_fabric_05',.30),'linen':('rough_linen',.22),'fleece':('polar_fleece',.25),'poplin':('stretch_poplin',.25),'wool':('jersey_melange',.25),'terry':('terry_cloth',.25)}
def crease(m,nr,st=1.,sc=9.,dist=.048):
    """soft folds and creases on top of the weave"""
    v=m.co('Object',(1.,1.35,.8));w=m.N('ShaderNodeTexNoise');w.inputs['Scale'].default_value=sc;w.inputs['Detail'].default_value=2.2;w.inputs['Roughness'].default_value=.42;w.inputs['Distortion'].default_value=.9;w.noise_type='RIDGED_MULTIFRACTAL';w.normalize=True if hasattr(w,'normalize') else None;m.L(v,w.inputs[0]);b=m.noise(sc*.55,2,.5,v);h=m.N('ShaderNodeMath',operation='MULTIPLY_ADD');m.L(w.outputs[0],h.inputs[0]);h.inputs[1].default_value=.55;m.L(b,h.inputs[2]);return m.bump(h.outputs[0],st,dist,nr)
def fabric(c,kind='jersey',uvtile=None,nst=1.,normal=None):
    name,size=FAB[kind];t=texset(name,'1k');m=Mat('fab');k=uvtile or 1.35/size;v=m.co('UV',k);x=m.tex(t['c'],vec=v).outputs[0];bw=m.N('ShaderNodeRGBToBW');m.L(x,bw.inputs[0]);mean=avg(t['c']);q=m.rng(bw.outputs[0],mean*.3,mean*1.7,.45,1.55,False);col=m.mix(q,tuple(lin(hx(c))));wash=m.rng(m.noise(6,3,.55,m.co('Object')),.3,.7,.93,1.04);col=m.mix(col,wash);m.L(col,m.I['Base Color'])
    m.I['Roughness'].default_value=.88;m.I['Sheen Weight'].default_value=.25;m.I['Sheen Roughness'].default_value=.4;n=m.nmap(t['n'],v,1.0*nst) if t.get('n') else None
    if normal: # keep the seams and stitching from the garment itself
        n2=m.nmap(normal,m.co('UV'),.8);mx=m.N('ShaderNodeMix',data_type='VECTOR');mx.inputs[0].default_value=.5;m.L(n,mx.inputs[4]);m.L(n2,mx.inputs[5]);n=mx.outputs[1]
    m.L(crease(m,n) if kind!='terry' else n,m.I['Normal']);return m.m
def denim(c):
    d=CL+'male_casualsuit02/textures/male_casualsuit02';m=Mat('jean');uv=m.co('UV');x=m.tex(d+'_diffuse.png',vec=uv,cubic=True).outputs[0];t=texset('denim_fabric_05','1k');v=m.co('UV',4.2);w=m.tex(t['c'],vec=v).outputs[0];b1=m.N('ShaderNodeRGBToBW');m.L(x,b1.inputs[0]);b2=m.N('ShaderNodeRGBToBW');m.L(w,b2.inputs[0]);q=m.rng(b1.outputs[0],.03,.35,.45,1.7,False);r=m.rng(b2.outputs[0],avg(t['c'])*.3,avg(t['c'])*1.7,.55,1.45,False);m.L(m.mix(m.mix(tuple(lin(hx(c))),q),r),m.I['Base Color']);m.I['Roughness'].default_value=.86;m.I['Sheen Weight'].default_value=.1;n=m.nmap(t['n'],v,.9);n2=m.nmap(d+'_normal.png',uv,1.);mx=m.N('ShaderNodeMix',data_type='VECTOR');mx.inputs[0].default_value=.6;m.L(n,mx.inputs[4]);m.L(n2,mx.inputs[5]);m.L(crease(m,mx.outputs[1],.9,11.,.032),m.I['Normal']);return m.m
@functools.lru_cache(None)
def pieces(name):
    p=proxy('clothes',name);R=p.rest(V0);a=p.F[:,:3].ravel();b=p.F[:,1:4].ravel();n=len(p.ref);c,l=connected_components(coo_matrix((np.ones(len(a)),(a,b)),(n,n)),directed=False);return [(int((l==i).sum()),l[p.F[:,0]]==i) for i in range(c)]
GAR={'jumper':('male_casualsuit02',1250),'tee':('male_casualsuit04',810),'teef':('female_casualsuit01',1311),'shirt':('male_casualsuit02',1250),'jeans':('male_casualsuit02',886),'jeansf':('female_casualsuit01',886)}
def quadsub(F,T,V,U,W):
    """splits every quad in four, for the shape, its uv map and its bone weights"""
    F=np.asarray(F);n=len(V[0]);E=np.sort(np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,3]],F[:,[3,0]]]),1);ue,inv=np.unique(E,axis=0,return_inverse=True);inv=inv.ravel();m=len(F);ev=lambda X:(X[ue[:,0]]+X[ue[:,1]])/2;fc=lambda X:X[F].mean(1);nV=[np.concatenate([X,ev(X),fc(X)]) for X in V];nW=np.concatenate([W,ev(W),fc(W)]);e=[n+inv[i*m:(i+1)*m] for i in range(4)];c=n+len(ue)+np.arange(m)
    G=np.concatenate([np.stack([F[:,i],e[i],c,e[i-1]],1) for i in range(4)]);nu=len(U);E2=np.sort(np.concatenate([T[:,[0,1]],T[:,[1,2]],T[:,[2,3]],T[:,[3,0]]]),1);u2,i2=np.unique(E2,axis=0,return_inverse=True);i2=i2.ravel();U2=np.concatenate([U,(U[u2[:,0]]+U[u2[:,1]])/2,U[T].mean(1)]);t=[nu+i2[i*m:(i+1)*m] for i in range(4)];tc=nu+len(u2)+np.arange(m);H=np.concatenate([np.stack([T[:,i],t[i],tc,t[i-1]],1) for i in range(4)]);return G,H,nV,U2,nW
def smooth(V,F,it,k=.5,fix=None):
    n=len(V);a=np.concatenate([F[:,0],F[:,1],F[:,2],F[:,3]]);b=np.concatenate([F[:,1],F[:,2],F[:,3],F[:,0]]);ok=a!=b;A=coo_matrix((np.ones(ok.sum()*2),(np.r_[a[ok],b[ok]],np.r_[b[ok],a[ok]])),(n,n)).tocsr();A.data[:]=1;d=np.maximum(np.asarray(A.sum(1)).ravel(),1);V=V.copy()
    for _ in range(it):
        q=V+((A@V)/d[:,None]-V)*k
        if fix is not None: q[fix]=V[fix]
        V=q
    return V
def vn(V,F):
    n=np.cross(V[F[:,2]]-V[F[:,0]],V[F[:,3]]-V[F[:,1]]);N=np.zeros_like(V);[np.add.at(N,F[:,i],n) for i in range(4)];return N/(np.linalg.norm(N,axis=1)[:,None]+1e-12)
def collider(S,p,floor=None,extra=(),name='col'):
    F=GR['body'][0];o=S.mesh(p.P[:NB],F,flat('#888'),name=name);c=o.modifiers.new('c','COLLISION');o.collision.thickness_outer=.0025;o.collision.thickness_inner=.02;o.collision.cloth_friction=18;o.hide_render=True;L=[o]
    if floor is not None: q=S.mesh([[-9,floor-.002,-9],[9,floor-.002,-9],[9,floor-.002,9],[-9,floor-.002,9]],[[3,2,1,0]],flat('#888'),smooth=False);q.modifiers.new('c','COLLISION');q.collision.thickness_outer=.004;q.collision.cloth_friction=30;q.hide_render=True;L.append(q)
    return L
def objv(o): q=np.empty(len(o.data.vertices)*3,np.float32);o.data.vertices.foreach_get('co',q);q=q.reshape(-1,3).astype(float);return np.stack([q[:,0],q[:,2],-q[:,1]],1)
def overlap(top,tr,gap=.0065):
    """the hem of the shirt hangs outside the waistband all the way round"""
    A_=objv(top);B_=objv(tr);n=np.empty(len(B_)*3,np.float32);tr.data.vertices.foreach_get('normal',n);n=n.reshape(-1,3).astype(float);N=np.stack([n[:,0],n[:,2],-n[:,1]],1);T=cKDTree(B_);E=np.empty(len(top.data.edges)*2,np.int32);top.data.edges.foreach_get('vertices',E);E=E.reshape(-1,2)
    for _ in range(5):
        d,i=T.query(A_,k=5);w=1/(d+1e-5);w/=w.sum(1)[:,None];q=(B_[i]*w[:,:,None]).sum(1);m=(N[i]*w[:,:,None]).sum(1);h=((A_-q)*m).sum(1);lo=(h<gap)&(d[:,0]<.05);D=np.zeros_like(A_);D[lo]=m[lo]*(gap-h[lo])[:,None]
        for _ in range(3):   # ease the push into the cloth above it
            S_=np.zeros_like(D);c=np.zeros(len(D));np.add.at(S_,E[:,0],D[E[:,1]]);np.add.at(S_,E[:,1],D[E[:,0]]);np.add.at(c,E[:,0],1);np.add.at(c,E[:,1],1);D=np.where(lo[:,None],D,S_/np.maximum(c,1)[:,None]*.9)
        A_=A_+D
        if not lo.any(): break
    top.data.vertices.foreach_set('co',BV(A_).astype(np.float32).ravel());top.data.update()
def garment(S,p,kind,mat,ease=.012,frames=26,loose=1.0,stiff=1.,sim=True,sub=1,pin=None,thick=.0022,cut=None):
    """fits, poses and simulates one garment on a posed person"""
    ease=ease*max(.32,min(1,p.h/1.7));thick=thick*max(.6,min(1,p.h/1.2));n,c=GAR[kind];pr=proxy('clothes',n);f=next(g for k,g in pieces(n) if k==c);F,T=pr.F[f],pr.T[f];R=pr.rest(p.V,p.unit);W=pr.W;u=np.unique(F);ix=np.full(len(R),-1);ix[u]=np.arange(len(u));F=ix[F];R=R[u];W=W[u]
    if cut is not None: pass
    N=vn(R,F);R=smooth(R,F,3,.5)+N*ease;tu=np.unique(T);tx=np.full(len(pr.uv),-1);tx[tu]=np.arange(len(tu));T=tx[T];U=pr.uv[tu]
    for _ in range(sub): F,T,(R,),U,W=quadsub(F,T,[R],U,W)
    R=smooth(R,F,2,.5);P=sum_lbs(R,W,p.R,p.J,p.H);P=smooth(P,F,3,.45);G=F
    if not sim: return S.mesh(P,G,mat,U,T,solid=thick,sub=1,name='g_'+kind)
    # push out anything that starts inside the body
    bV=p.P[:NB];bF=GR['body'][0];bN=vn(bV,bF);tr=p.tree if getattr(p,'tree',None) is not None else cKDTree(bV);p.tree=tr
    for _ in range(3):
        d,i=tr.query(P,k=4);w=1/(d+1e-5);w/=w.sum(1)[:,None];q=(bV[i]*w[:,:,None]).sum(1);nn=(bN[i]*w[:,:,None]).sum(1);h=((P-q)*nn).sum(1);low=(h<.006)&(d[:,0]<.06);P[low]+=nn[low]*(.007-h[low])[:,None];P=np.where(low[:,None],P,P);P=smooth(P,F,1,.3)
    o=S.mesh(P,G,mat,U,T,name='g_'+kind);me=o.data;bpy.context.view_layer.objects.active=o;o.shape_key_add(name='Basis');k=o.shape_key_add(name='rest');u2=np.unique(G);k.data.foreach_set('co',BV(R[u2]*loose).astype(np.float32).ravel());k.value=0
    m=o.modifiers.new('cl','CLOTH');s=m.settings;s.quality=5;s.mass=.18;s.air_damping=3;s.tension_stiffness=20*stiff;s.compression_stiffness=14*stiff;s.shear_stiffness=6*stiff;s.bending_stiffness=.02*stiff;s.tension_damping=8;s.compression_damping=8;s.shear_damping=8;s.bending_damping=.4;s.rest_shape_key=k;s.use_dynamic_mesh=False;cs=m.collision_settings;cs.collision_quality=3;cs.distance_min=.003;cs.use_self_collision=False;cs.impulse_clamp=0
    if pin is not None:
        g=o.vertex_groups.new(name='pin');a=pin(R[u2]);[g.add([int(i)],float(a[i]),'REPLACE') for i in np.where(a>.01)[0]];s.vertex_group_mass='pin';s.pin_stiffness=1
    m.point_cache.frame_start=1;m.point_cache.frame_end=frames+1;S.S.frame_start=1;S.S.frame_end=frames+1
    for fr in range(1,frames+1): S.S.frame_set(fr)
    dg=bpy.context.evaluated_depsgraph_get();e=o.evaluated_get(dg);q=np.empty(len(e.data.vertices)*3,np.float32);e.data.vertices.foreach_get('co',q);q=q.reshape(-1,3).astype(float);Q=np.stack([q[:,0],q[:,2],-q[:,1]],1);bad=~np.isfinite(Q).all(1);mv=np.linalg.norm(Q-P[u2],axis=1);print('cloth',kind,len(Q),'moved',round(float(np.nanmedian(mv)),4),round(float(np.nanmax(mv)),3),'bad',int(bad.sum()))
    bpy.data.objects.remove(o);S.S.frame_set(1)
    if bad.any() or np.nanmax(mv)>.6: Q=P[u2]
    full=P.copy();full[u2]=Q;full=smooth(full,F,1,.35);return S.mesh(full,G,mat,U,T,solid=thick,sub=1,name='g_'+kind)
# ---- hair, one strand at a time
def hairmat(c,rough=.34,ri=.3):
    m=Mat('hair');h=m.N('ShaderNodeHairInfo');cc=lin(hx(c));a=m.mix(tuple(cc*.62),tuple(np.minimum(1,cc*1.45+.004)),h.outputs['Random'],'MIX');m.L(m.mix(a,m.rng(h.outputs['Intercept'],0,.5,.45,1.)),m.I['Base Color']);m.I['Roughness'].default_value=rough;m.I['Specular IOR Level'].default_value=.55;m.I['Anisotropic'].default_value=.7;return m.m
def strands(S,P,r0,r1,mat):
    """P: n strands x k points x 3"""
    n,k,_=P.shape;h=bpy.data.hair_curves.new('h');h.add_curves([k]*n);h.position_data.foreach_set('vector',BV(P.reshape(-1,3)).astype(np.float32).ravel());a=h.attributes.get('radius') or h.attributes.new('radius','FLOAT','POINT');r=np.tile(np.linspace(1,0,k)**.7*(r0-r1)+r1,n);a.data.foreach_set('value',r.astype(np.float32));o=bpy.data.objects.new('h',h);h.materials.append(mat);S.S.collection.objects.link(o);return o
@functools.lru_cache(None)
def scalpmask():
    """how hairy each head face is, read from the skin map with short hair painted on it"""
    a=np.asarray(Image.open(SKINS['darkm']).convert('L'),float)/255;F,T=GR['body'];h=WG[:NB,BI['head']]+WG[:NB,BI['neck03']];f=np.where((h[F].mean(1)>.6))[0];uv=UV0[T[f]].mean(1);y=((1-uv[:,1])*a.shape[0]).astype(int).clip(0,a.shape[0]-1);x=(uv[:,0]*a.shape[1]).astype(int).clip(0,a.shape[1]-1);v=ndi.gaussian_filter(a,2)[y,x];c=V0[F[f]].mean(1);w=np.clip((.24-v)/.10,0,1);w[(c[:,1]<7.62)&(c[:,2]>.78)]=0;w[(c[:,1]<6.75)]=0;w[(c[:,2]>1.0)&(c[:,1]<7.8)]=0;w[w<.3]=0;return f,w
def seeds(p,n,rs,mask=None):
    f,w=scalpmask();F=GR['body'][0][f];V=p.P;A=V[F];ar=np.linalg.norm(np.cross(A[:,2]-A[:,0],A[:,3]-A[:,1]),axis=1)/2
    if mask is not None: w=w*mask(V0[F].mean(1))
    q=ar*w;i=rs.choice(len(f),n,p=q/q.sum());a,b=rs.uniform(size=(2,n));P=(A[i,0].T*(1-a)*(1-b)+A[i,1].T*a*(1-b)+A[i,2].T*a*b+A[i,3].T*(1-a)*b).T;N=vn(p.P[:NB],GR['body'][0]);nn=nrm_(N[F[i]].mean(1));R=V0[F[i]];r0=(R[:,0].T*(1-a)*(1-b)+R[:,1].T*a*(1-b)+R[:,2].T*a*b+R[:,3].T*(1-a)*b).T;return P,nn,r0
def nrm_(v): return v/(np.linalg.norm(v,axis=1)[:,None]+1e-12)
def hair(S,p,style,colour,rs=None,dens=1.):
    rs=rs or np.random.RandomState(3);u=p.hs;hR,hH,hj=p.R[BI['head']],p.H[BI['head']],p.j('head');h2w=lambda d:np.asarray(d)@hR.T;w2=lambda v:(p.base(v)-hj)@hR.T+hH;bV=p.P[:NB];tr=cKDTree(bV);bN=vn(bV,GR['body'][0]);grav=np.array([0,-1.,0]);m=hairmat(colour)
    def grow(P,N,L,k,dirf,stiff,curl=0,cr=0,lift=.6,g=.0,noise=.12,keep=.002):
        n=len(P);X=np.zeros((n,k,3));X[:,0]=P;d=nrm_(N*lift+dirf(P,0));st=(L/(k-1));ph=rs.uniform(0,6.28,n);nz=rs.normal(size=(n,3))*noise;hf=getattr(p,'hairfloor',None);fz=rs.uniform(0,.022,n)**1.;oz=rs.normal(size=(n,3))*.35;oz[:,1]=0
        for i in range(1,k):
            t=i/(k-1);d=nrm_(d*stiff+(dirf(X[:,i-1],t)+nz+grav*g*t)*(1-stiff));q=X[:,i-1]+d*st[:,None];dd,j=tr.query(q);hgt=((q-bV[j])*bN[j]).sum(1);lo=(hgt<keep)&(dd<.05);q[lo]+=bN[j][lo]*(keep-hgt[lo])[:,None]
            if hf is not None:
                u_=q[:,1]<hf+.004+fz
                if u_.any(): o=q[u_]-hH;o[:,1]=0;o=nrm_(o+oz[u_]);q[u_]=X[:,i-1][u_]+o*st[u_][:,None];q[u_,1]=np.maximum(q[u_,1]*0+hf+.004+fz[u_],0);d[u_]=o
            X[:,i]=q
        if curl:
            T=np.gradient(X,axis=1);T/=np.linalg.norm(T,axis=2)[:,:,None]+1e-9;a=np.cross(T,[.3,.8,.5]);a/=np.linalg.norm(a,axis=2)[:,:,None]+1e-9;b=np.cross(T,a);t=np.linspace(0,1,k)[None,:]*curl*L[:,None]*2*np.pi+ph[:,None];am=cr*np.minimum(1,np.linspace(0,3,k))[None,:,None];X=X+am*(np.cos(t)[:,:,None]*a+np.sin(t)[:,:,None]*b)
        return X
    def clump(X,n,s=.6):
        c=rs.choice(len(X),n,replace=False);_,i=cKDTree(X[c,0]).query(X[:,0]);t=(np.linspace(0,1,X.shape[1])**1.3)[None,:,None]*s;return X*(1-t)+X[c][i]*t
    n=lambda a:int(a*dens);out=[]
    if style in('short','quiff','fade','baby','grey'):
        cnt={'short':26000,'quiff':28000,'fade':30000,'baby':9000,'grey':22000}[style];P,N,r=seeds(p,n(cnt),rs);top=np.clip((r[:,1]-7.75)/.55,0,1);side=1-top
        LT,LS={'short':(.45,.16),'quiff':(.46,.12),'fade':(.11,.035),'baby':(.22,.12),'grey':(.34,.14)}[style];L=(LT*top+LS*side)*rs.uniform(.75,1.15,len(P))*u
        if style=='quiff': D=lambda X,t:h2w([.30,.35,-.75*t])+h2w([0,.5,.5])*(1-t)
        elif style=='fade': D=lambda X,t:h2w([0,.1,.1])
        else: D=lambda X,t:h2w([.45,-.05,.55])*1.0
        X=grow(P,N,L,7 if style!='fade' else 4,D,.35,lift=.75,noise=.22 if style!='fade' else .5)
        if style in('short','quiff','grey'): X=clump(X,n(700),.42)
        out.append(strands(S,X,.00009,.00004,m))
    elif style in('curls','afro','puff'):
        P,N,r=seeds(p,n(26000),rs);top=np.clip((r[:,1]-7.2)/.9,0,1);L=(.34+.42*top if style!='puff' else .10+0*top)*rs.uniform(.75,1.1,len(P))*u;X=grow(P,N,L,14,lambda X,t:np.zeros(3),.85,curl=2.2/(.1*u),cr=.055*u,lift=1.,noise=.25);X=clump(X,n(1500),.45);out.append(strands(S,X,.00009,.00006,m))
        if style=='puff': c=w2([0,8.75,.02]);r=rs.normal(size=(n(16000),3));r=nrm_(r);P=c+r*.05*u;L=rs.uniform(.7,1.,len(P))*.62*u;X=grow(P,r,L,14,lambda X,t:np.zeros(3),.9,curl=2.2/(.1*u),cr=.055*u,lift=1,noise=.2);out.append(strands(S,X,.00009,.00006,m))
    elif style=='locs':
        P,N,r=seeds(p,n(170),rs);L=rs.uniform(1.0,1.7,len(P))*u;c=w2([0,7.6,.45]);D=lambda X,t:nrm_(X-c)*.35+grav*(.2+1.0*t)+h2w([0,0,-.5]);X=grow(P,N,L,16,D,.55,lift=.9,g=.8,noise=.12,keep=.004);out.append(strands(S,X,.0034,.0022,m));q=np.repeat(X,60,0);T=np.gradient(q,axis=1);a=nrm_(rs.normal(size=(len(q),3)))[:,None,:];tw=np.linspace(0,1,16)[None,:]*30+rs.uniform(0,6.28,len(q))[:,None];b=np.cross(T/ (np.linalg.norm(T,axis=2)[:,:,None]+1e-9),a);b/=np.linalg.norm(b,axis=2)[:,:,None]+1e-9;c2=np.cross(b,T/(np.linalg.norm(T,axis=2)[:,:,None]+1e-9));out.append(strands(S,q+.0036*(np.cos(tw)[:,:,None]*b+np.sin(tw)[:,:,None]*c2),.00009,.00005,m))
    elif style in('bob','long'):
        P,N,r=seeds(p,n(30000),rs);LL=1.75 if style=='bob' else 3.6;c=w2([0,7.55,.45]);part=.12;sx=np.where(r[:,0]>part,1.,-1.);low=np.clip((r[:,1]-6.9)/1.4,0,1);L=(LL*(.55+.45*low))*rs.uniform(.92,1.04,len(P))*u;ax=h2w([1,0,0]);bk=h2w([0,0,-1]);up=h2w([0,1,0]);world=grav if (hR@np.array([0,1,0]))[1]>.4 else grav
        def D(X,t): return ax*(sx*np.clip(1.2-t*4,0,1))[:,None]*1.0+bk*(.42 if t<.35 else .10)+world*(.35+2.2*t)
        X=grow(P,N,L,20,D,.62,lift=.55,noise=.05,keep=.004);X=clump(X,n(420),.55);out.append(strands(S,X,.00009,.00005,m))
    elif style in('pony','bun'):
        P,N,r=seeds(p,n(30000),rs);g=w2([0,7.95,-.62] if style=='pony' else [0,8.22,-.52]);L=np.linalg.norm(P-g,axis=1)*1.12
        def D(X,t): return nrm_(g-X)
        X=grow(P,N,L,14,D,.45,lift=.25,noise=.03,keep=.0035);X[:,-1]=g+(X[:,-1]-g)*.25;X=clump(X,n(260),.35);out.append(strands(S,X,.00009,.00007,m))
        if style=='pony': q=n(9000);a=nrm_(rs.normal(size=(q,3)))*rs.uniform(0,.012,q)[:,None];P=g+a;L=rs.uniform(.85,1.05,q)*2.3*u;bk=h2w([0,0,-1]);X=grow(P,np.tile(h2w([0,.15,-1.]),(q,1)),L,18,lambda X,t:bk*(.5*(1-t)**2)+grav*(1.2+2.6*t),.45,lift=.9,noise=.05);sp=(np.sin(np.linspace(0,1,18)*2.5))[None,:,None];X=X+(X[:,:1]-g)*sp*1.9;X=clump(X,n(60),.35);out.append(strands(S,X,.00009,.00005,m))
        else:
            c=g+h2w([0,.05,-.26])*u;q=n(9000);t0=np.linspace(0,1,26);th=rs.uniform(0,6.28,q);tl=rs.uniform(-1,1,q);R_=.034*(1+0*th);A=h2w([1,0,0]);Bb=h2w([0,.92,-.38]);C=h2w([0,.38,.92]);ang=th[:,None]+t0[None,:]*4.6;ph=tl[:,None]*1.25+.25*np.sin(ang*2);rr=(R_*rs.uniform(.86,1.02,q))[:,None];X=c+rr[:,:,None]*(np.cos(ph)[:,:,None]*(np.cos(ang)[:,:,None]*A+np.sin(ang)[:,:,None]*Bb)+np.sin(ph)[:,:,None]*C);out.append(strands(S,X,.00009,.00007,m))
    return out
def beard(S,p,c,rs,L=.10,dens=1.):
    F=GR['body'][0];C=V0[F].mean(1);w=((C[:,1]<6.98)&(C[:,1]>6.05)&(C[:,2]>.42)&(np.abs(C[:,0])<.86)&~((np.abs(C[:,0])<.30)&(C[:,1]>6.60)&(C[:,1]<6.86))&~((C[:,1]>6.80)&(np.abs(C[:,0])>.33)&(np.abs(C[:,0])<.60)));w&=(WG[:NB][F][:,:,BI['head']].mean(1)+WG[:NB][F][:,:,BI['jaw']].mean(1))>.05;f=np.where(w)[0];A=p.P[F[f]];ar=np.linalg.norm(np.cross(A[:,2]-A[:,0],A[:,3]-A[:,1]),axis=1);n=int(15000*dens);i=rs.choice(len(f),n,p=ar/ar.sum());a,b=rs.uniform(size=(2,n));P=(A[i,0].T*(1-a)*(1-b)+A[i,1].T*a*(1-b)+A[i,2].T*a*b+A[i,3].T*(1-a)*b).T;N=nrm_(vn(p.P[:NB],F)[F[f][i]].mean(1));dn=np.array([0,-1.,.1])@p.R[BI['head']].T;d=nrm_(N*.7+dn*.8+rs.normal(size=(n,3))*.25);Lh=rs.uniform(.6,1.1,n)[:,None]*L*p.hs;X=np.stack([P,P+d*Lh*.5,P+nrm_(d+dn*.5)*Lh],1);strands(S,X,.00009,.00005,hairmat(c,.4))
def shoemat(c):   # keeps the laces, seams and sole of the real shoe, in a plain colour
    d=CL+'shoes02/textures/';f=[x for x in glob.glob(d+'*.png')];di=next(x for x in f if 'diffuse' in x);m=Mat('shoe');uv=m.co('UV');x=m.tex(di,vec=uv,cubic=True).outputs[0];b=m.N('ShaderNodeRGBToBW');m.L(x,b.inputs[0]);q=m.rng(b.outputs[0],.02,.32,.62,1.10,False);t=texset('fabric_leather_02');v=m.co('UV',9);m.L(m.mix(tuple(lin(hx(c))),q),m.I['Base Color']);m.I['Roughness'].default_value=.55;n=m.nmap(t['n'],v,.6);nn=[y for y in f if 'normal' in y]
    if nn: n2=m.nmap(nn[0],uv,1.);mx=m.N('ShaderNodeMix',data_type='VECTOR');mx.inputs[0].default_value=.7;m.L(n,mx.inputs[4]);m.L(n2,mx.inputs[5]);n=mx.outputs[1]
    m.L(m.bump(b.outputs[0],.25,.001,n),m.I['Normal']);return m.m
# ---- the whole person
FACE={'closed':[('eye-left-closure',1.),('eye-right-closure',1.)],'down':[('eye-left-closure',.5),('eye-right-closure',.5)],'open':[('mouth-open',.75)],'talk':[('mouth-open',.35)],'worry':[('eyebrows-left-inner-up',.9),('eyebrows-right-inner-up',.9),('mouth-depression',.45)],'smile':[('mouth-corner-puller',.6)],'focus':[('eyebrows-left-down',.35),('eyebrows-right-down',.35)],'pain':[('eye-left-closure',.7),('eye-right-closure',.7),('eyebrows-left-down',.8),('eyebrows-right-down',.8),('mouth-retraction',.6),('mouth-open',.2)],'cry':[('eye-left-closure',.75),('eye-right-closure',.75),('eyebrows-left-inner-up',1.),('eyebrows-right-inner-up',1.),('mouth-open',.8),('mouth-depression',.5)]}
CURL={'flat':((9,12,12,14),2,(8,6,8)),'relax':((20,24,28,32),1,(10,8,14)),'fist':((82,84,86,88),0,(38,26,42)),'two':((6,6,95,98),4,(42,34,48)),'grip':((52,55,58,62),0,(34,10,24)),'hold':((36,38,40,44),1,(24,0,16)),'point':((4,84,88,90),0,(40,34,46)),'open':((4,4,4,6),6,(0,-8,2)),'pinch':((44,48,52,56),1,(40,22,26))}
PEOPLE=[]
class Folk(Person):
    def __init__(s,S,look,height=1.72,face=(),name=''):
        sp=dict(look.get('body',{}));sp.setdefault('sex',look.get('sex',.5));sp.setdefault('age',look.get('age',.5));t=lin(hx(look['skin'])).mean();rc='african' if t<.12 else 'caucasian';sp.setdefault('race',{'african':1.} if t<.12 else {'african':.5,'caucasian':.5} if t<.24 else {'asian':.4,'caucasian':.6} if t<.36 else {'caucasian':1.});more=dict(sp.get('more',{}))
        for f in ([face] if isinstance(face,str) else face):
            n,k=(f,1.) if isinstance(f,str) else f
            for a,b in FACE[n]: q=f'expression/units/{rc}/{a}';more[q]=max(more.get(q,0),b*k)
        rs=np.random.RandomState(int(hashlib.md5(repr((look['skin'],look.get('hc'),look.get('hair'))).encode()).hexdigest()[:8],16))
        for q in ('head/head-oval','head/head-round','head/head-square','chin/chin-width-incr','nose/nose-width1-incr','nose/nose-scale-vert-incr'): more.setdefault(q,rs.uniform(0,.4))
        sp['more']=more;sp.setdefault('weight',.5+rs.uniform(-.05,.12));super().__init__(sp);s.S=S;s.look=look;k=height/s.h;s.V=s.V*k;s.J=s.J*k;s.T=s.T*k;s.y0*=k;s.h=height;s.unit=k;s.hs=float(np.linalg.norm(s.V[LI['crown']]-s.V[LI['chin']])/np.linalg.norm(V0[LI['crown']]-V0[LI['chin']]));s.rs=rs;s.G={};s.root=np.array([0,s.j('root')[1]-s.y0,0]);PEOPLE.append(s)
    def go(s): s.pose(s.G,s.root);s.tree=None;return s
    def fit(s,fn,x0,step,n=160):
        """tries poses until fn (a distance) is as small as it gets"""
        from scipy.optimize import minimize
        s.light=1;x0=np.array(x0,float);st=np.array(step,float);sm=np.vstack([x0]+[x0+st*np.eye(len(x0))[i] for i in range(len(x0))]);q=minimize(lambda x:float(fn(x)),x0,method='Nelder-Mead',options={'maxfev':n,'initial_simplex':sm,'xatol':1e-4,'fatol':1e-5});fn(q.x);s.light=0;s.err=q.fun;s.go();return q.x
    def head_at(s,v): return s.H[BI['head']]+s.R[BI['head']]@(s.base(v)-s.j('head'))
    # hands ------------------------------------------------------------
    def hand(s,sd,palm_at,dirn=None,palm=None,pole=None,kind='flat',curl=None,palmk=None):
        """puts the palm of one hand at a point. dirn: where the fingers point. palm: which way the palm faces"""
        S_=s.at('upperarm01.'+sd);q=1 if sd=='L' else -1;lat=s.R[BI['spine01']]@np.array([q,0,0.]);fw=s.R[BI['spine01']]@np.array([0,0,1.]);palm_at=np.asarray(palm_at,float);hl=np.linalg.norm(s.j('finger3-1.'+sd)-s.j('wrist.'+sd));pole=(-UPV+lat*.5-fw*.4) if pole is None else np.asarray(pole,float);n=nrm(palm) if palm is not None else nrm(-UPV-lat*.4);d=nrm(dirn) if dirn is not None else nrm(palm_at-S_);k=palmk if palmk is not None else (.55 if kind in('fist','grip') else .72);W=palm_at-d*hl*k-n*.012
        s.arm(s.G,sd,S_,W,pole)
        if dirn is None: E=S_+s.G['upperarm01.'+sd]@(s.j('lowerarm01.'+sd)-s.j('upperarm01.'+sd));d=nrm(W-E)
        s.arm(s.G,sd,S_,W,pole,d,n);c,sp,th=curl or CURL[kind];s.fingers(s.G,sd,c,sp,th);return s
    def rest_arm(s,sd,out=.10,fwd=.06): q=1 if sd=='L' else -1;R=s.R[BI['spine01']];lat=R@np.array([q,0,0.]);fw=R@np.array([0,0,1.]);S_=s.at('upperarm01.'+sd);s.arm(s.G,sd,S_,S_+(-UPV*.97+lat*out+fw*fwd)*s.h*.315,-fw+lat*.3,nrm(-UPV+fw*.12),nrm(-lat));s.fingers(s.G,sd,*CURL['relax'])
    # body poses -------------------------------------------------------
    def stand(s,at,yaw=0,lean=0,head=(0,0,0),step=0,spread=.055):
        F=np.array([math.sin(math.radians(yaw)),0,math.cos(math.radians(yaw))]);rt=np.cross(F,UPV);GP=rot(rt,-lean*.5)@RY(yaw);GC=rot(rt,-lean)@RY(yaw);GH=GC@RY(head[0])@RX(head[1])@RZ(head[2]);leg=s.j('root')[1]-s.y0;s.root=np.array(at,float)+UPV*leg*(.988-.06*abs(step))-F*math.sin(math.radians(lean))*s.h*.10;s.G={};s.spine(s.G,GP,GC,GH);s.go();ank=s.j('foot.L')[1]-s.y0
        for sd,q in(('L',1),('R',-1)):
            H=s.at('upperleg01.'+sd);a=q*step;ap=np.array(at,float)-rt*q*s.h*spread+F*a*s.h*.16;ap[1]+=ank+(s.h*.03 if a<0 else 0);toe=nrm(F-rt*q*.22);tl=rot(rt,-26) if a<0 else np.eye(3);s.leg(s.G,sd,H,ap,F-rt*q*.1,(tl@toe,tl@UPV))
        s.go();[s.rest_arm(x) for x in 'LR'];return s.go()
    def sit(s,hip,yaw=0,lean=0,head=(0,0,0),legs='chair',floor=0,knee=0,apart=.05):
        F=np.array([math.sin(math.radians(yaw)),0,math.cos(math.radians(yaw))]);rt=np.cross(F,UPV);GP=rot(rt,-lean*.6+(6 if legs!='chair' else 2))@RY(yaw);GC=rot(rt,-lean)@RY(yaw);GH=GC@RY(head[0])@RX(head[1])@RZ(head[2]);s.root=np.array(hip,float)+UPV*s.h*.055;s.G={};s.spine(s.G,GP,GC,GH);s.go();ank=s.j('foot.L')[1]-s.y0;tl=np.linalg.norm(s.j('lowerleg01.L')-s.j('upperleg01.L'));sl=np.linalg.norm(s.j('foot.L')-s.j('lowerleg01.L'))
        for sd,q in(('L',1),('R',-1)):
            H=s.at('upperleg01.'+sd);lat=-rt*q
            if legs=='chair': kn=H+F*tl*.98+lat*s.h*apart*.5;an=kn-UPV*sl*.97+F*s.h*(.02+knee*q);an[1]=max(an[1],floor+ank);s.leg(s.G,sd,H,an,F*.9+UPV*.6,(nrm(F+lat*.18),UPV))
            elif legs=='knees': an=H+F*s.h*(.29 if q>0 else .25)+lat*s.h*.05;an[1]=floor+ank;s.leg(s.G,sd,H,an,UPV+F*.3+lat*.1,(nrm(F+lat*.15),UPV))
            else: an=H+F*s.h*.475+lat*s.h*.06;an[1]=floor+s.h*.03;s.leg(s.G,sd,H,an,UPV+lat*.1,(nrm(UPV+F*.25+lat*.25),nrm(-F+UPV*.2)))
        s.go();[s.hand(x,s.at('lowerleg01.'+x)+UPV*s.h*.045-F*s.h*.07,F-(-rt if x=='L' else rt)*.3,-UPV,-F*.6+(-rt if x=='L' else rt)*.8,'relax') for x in 'LR'];return s.go()
    def lie(s,crown,yaw=0,tilt=0,floor=0,legs_up=0,arms=.09,turn=0,feet=1,hd=0.,drop=None):
        """on their back. tilt: chin up. crown: where the top of the head is. yaw 0: head to the left of the picture, feet to the right"""
        X=RY(yaw)@np.array([1.,0,0]);up=UPV;GP=np.stack([np.cross(-X,up),-X,up],1);GH=rot(np.cross(-X,up),-tilt)@GP@RY(turn);s.root=np.array(crown,float);s.root[1]=0;s.root+=X*(s.V[:NB,1].max()-s.j('root')[1])+up*(floor+s.h*.062);s.G={};s.spine(s.G,GP,GP,GH);s.go();s.hairfloor=None
        if drop is None: drop=floor==0
        if drop: s.settle(floor,hd,np.cross(-X,up),GP,GP,GH,X)
        for sd in 'LR':
            la=GP@np.array([1 if sd=='L' else -1,0,0.]);H=s.at('upperleg01.'+sd)
            if legs_up: A_=H+X*s.h*.42+up*legs_up;s.leg(s.G,sd,H,A_,up+X*.1,(nrm(up*.85+X*.4+la*.2),nrm(-X*.85+up*.5)))
            else: A_=H+X*s.h*.485+la*s.h*.04;A_[1]=floor+s.h*.026;s.leg(s.G,sd,H,A_,up,(nrm(up+la*.6),nrm(-X+up*.05)))
            S_=s.at('upperarm01.'+sd);W=S_+X*s.h*.31+la*s.h*arms;W[1]=floor+s.h*.024;s.arm(s.G,sd,S_,W,la*1.+up*.3,nrm(X+la*.10),nrm(-up*1.+la*-.25));s.fingers(s.G,sd,*CURL['relax'])
        s.go();s.X,s.up=X,up;return s
    def settle(s,floor,hd,ax,GP,GC,GH,X):
        """let the weight down: hips and shoulder blades on the floor, then the head back onto it (or onto a pillow hd high)"""
        P=s.P[:NB];mid=s.at('spine01');lat=np.cross(X,UPV);w=np.abs((P-mid)@lat)<s.h*.075;T=w&(np.abs((P-mid)@X)<s.h*.26)&(WG[:NB,BI['head']]<.05);s.root-=UPV*(P[T][:,1].min()+s.h*.004-floor);GC=rot(ax,-2.5)@GP;H=WG[:NB,BI['head']]>.9
        def go(a):
            s.spine(s.G,GP,GC,GH)
            for i,b in enumerate(NK[:-1]): s.G[b]=rot(ax,-a)@slerp(GC,GH,(i+1)/len(NK))
            s.go();return s.P[:NB][H][:,1].min()-floor-hd
        lo,hi=-10.,38.
        if go(hi)>0: lo=hi
        else:
            for _ in range(9):
                m=(lo+hi)/2
                if go(m)>0: lo=m
                else: hi=m
        go((lo+hi)/2 if lo<38 else 38.);s.hairfloor=floor+hd;return s
    def kneel(s,at,yaw=0,lean=30,head=(0,0,0),up=1.,floor=0,knees=.10):
        """kneeling with the knees at a point, body leaning forward"""
        F=np.array([math.sin(math.radians(yaw)),0,math.cos(math.radians(yaw))]);rt=np.cross(F,UPV);tl=np.linalg.norm(s.j('lowerleg01.L')-s.j('upperleg01.L'));sl=np.linalg.norm(s.j('foot.L')-s.j('lowerleg01.L'));GP=rot(rt,-lean*.72)@RY(yaw);GC=rot(rt,-lean)@RY(yaw);GH=GC@RY(head[0])@RX(head[1])@RZ(head[2]);hh=tl*up;back=math.sqrt(max(0,tl*tl-hh*hh));s.root=np.array(at,float)*[1,0,1]+UPV*(floor+hh+s.h*.075)-F*(back+s.h*.015);s.G={};s.spine(s.G,GP,GC,GH);s.go()
        for sd,q in(('L',1),('R',-1)):
            lat=-rt*q;H=s.at('upperleg01.'+sd);kn=np.array(at,float)*[1,0,1]+lat*s.h*knees+UPV*(floor+s.h*.032);dd=nrm(kn-H);kn=H+dd*tl;an=kn-F*sl;an[1]=floor+s.h*.032;GU=basis(dd,F+UPV*.4)@basis(nrm(s.j('lowerleg01.'+sd)-s.j('upperleg01.'+sd)),(0,0,1.)).T;s.G['upperleg01.'+sd]=s.G['upperleg02.'+sd]=GU;f0=nrm(s.j('foot.'+sd)-s.j('lowerleg01.'+sd));GF=between(GU@f0,nrm(an-kn))@GU;s.G['lowerleg01.'+sd]=s.G['lowerleg02.'+sd]=GF;t0=(s.T[BI['foot.'+sd]]-s.j('foot.'+sd))*[1,0,1];s.G['foot.'+sd]=basis(-F-UPV*.35,F*.35-UPV)@basis(t0,(0,1.,0)).T
        s.go();[s.rest_arm(x) for x in 'LR'];return s.go()
    def top_at(s,x,z,r=.05): P=s.P[:NB];d=((P[:,0]-x)**2+(P[:,2]-z)**2);q=P[d<r*r];return float(q[:,1].max()) if len(q) else 0.
    def sternum(s): return s.lm('chest')
    # draw -------------------------------------------------------------
    def dress(s,floor=0,sim=True,frames=16,quick=False,extra=None,shoes=True,dens=1.,only=None,hide=None,headless=False):
        S,L=s.S,s.look;s.go();sim=sim and not DRAFT;dens=dens*(.25 if DRAFT else 1);F,T=GR['body'];hd=np.zeros(NB,bool);cl=[] if not sim else collider(S,s,floor);male=L.get('sex',.5)>.5
        g=L.get('gm','tee');topk={'tee':'tee' if male else 'teef','jumper':'jumper','shirt':'jumper'}.get(g,g);fk=L.get('fab') or {'tee':'jersey','jumper':'knit','shirt':'poplin'}[g];pin=lambda R:np.clip((np.abs(R[:,1]-R[:,1].max())<.018)*1.,0,1)
        if L.get('top'):
            n=GAR[topk][0];tm_=fabric(L['top'],fk,normal=None);gt=garment(S,s,topk,tm_,ease=.013 if g!='jumper' else .017,sim=sim,frames=frames,loose=1.075 if g!='jumper' else 1.07,sub=SUB[0] if sim else 1,thick=.002 if g!='jumper' else .0035);d=proxy('clothes',n).dele;up=(V0[:NB,1]>1.4);hd|=d[:NB]&up
        if L.get('tr'):
            gj=garment(S,s,'jeans',denim(L['tr']) if not L.get('trfab') else fabric(L['tr'],L['trfab']),ease=.010,sim=sim,frames=frames,loose=1.045,stiff=2.,sub=SUB[0] if sim else 1,thick=.0025,pin=lambda R:(R[:,1]>R[:,1].max()-.03)*1.);d=proxy('clothes','male_casualsuit02').dele;hd|=d[:NB]&(V0[:NB,1]<(1.7 if L.get('top') else 1.15))&(np.abs(V0[:NB,0])<3)
        if L.get('top') and L.get('tr') and L.get('gm','tee') in('tee','jumper','shirt'): overlap(gt,gj);s.cut(lambda C:(C[:,1]>1.0)&(C[:,1]<2.15)&(np.abs(C[:,0])<1.75),.0045,tm_,6,.0015)
        if shoes and L.get('shoe','#e9e7e2'):
            pr=proxy('clothes','shoes02');V=posed(pr,s,s.unit);
            for c,f in pieces('shoes02'): S.mesh(V,pr.F[f],shoemat(L.get('shoe','#e9e7e2')) if c>300 else fabric(L.get('sock','#2f353c'),'terry'),pr.uv,pr.T[f],sub=1)
            hd|=pr.dele[:NB]
        if hide is not None: hd|=hide
        if L.get('hijab'):
            for q_ in(1,-1): hd|=np.linalg.norm((V0[:NB]-np.array([q_*.98,7.15,.12]))*np.array([1.,.75,1.]),axis=1)<.40
        for o in cl: bpy.data.objects.remove(o)
        f=~hd[F].all(1);hr=L.get('hair') if not L.get('hijab') else None
        if headless: f&=~((WG[:NB,[BI[b] for b in ('head','neck03','neck02','jaw')]].sum(1)>.5)[F].any(1))&~(V0[F].mean(1)[:,1]>6.1)
        o=S.mesh(s.P,F[f],skin(L['skin'],male,L.get('blue',0),L.get('flush',0),L.get('old',0),scalp=L.get('hc') if hr and not headless else None),UV0,T[f],sub=2 if not quick else 1,name='body')
        if hr and not headless:
            q,w=scalpmask();v=np.zeros(NB);n_=np.zeros(NB);[np.add.at(v,F[q][:,i],w) for i in range(4)];[np.add.at(n_,F[q][:,i],1) for i in range(4)];v=v/np.maximum(n_,1)*{'baby':.35,'fade':.85,'grey':.35}.get(hr,.7);u=np.unique(F[f]);a=o.data.color_attributes.new('scalp','FLOAT_COLOR','POINT');c=np.stack([v[u]]*3+[np.ones(len(u))],1);a.data.foreach_set('color',c.astype(np.float32).ravel())
        if not headless: s.face_parts(dens);S.people.append(s)
        return s
    def face_parts(s,dens=1.):
        S,L=s.S,s.look;e=proxy('eyes','HighPolyEyes');V=posed(e,s,s.unit);a=e.F[:,:3].ravel();b=e.F[:,1:4].ravel();n=len(e.ref);c,l=connected_components(coo_matrix((np.ones(len(a)),(a,b)),(n,n)),directed=False);inn=np.isin(l[e.F[:,0]],[i for i in range(c) if (l==i).sum()==276]);m=Mat('eye');x=m.tex(PX+f"proxies/eyes/HighPolyEyes/textures/{L.get('eyes','brown')}_eye.png",vec=m.co('UV'),cubic=True);m.L(m.mix(x.outputs[0],(.92,.92,.92)),m.I['Base Color']);m.I['Roughness'].default_value=.35;m.I['Subsurface Weight'].default_value=.1;m.I['Subsurface Scale'].default_value=.003;S.mesh(V,e.F[inn],m.m,e.uv,e.T[inn],sub=1);w=Mat('cornea');w.nt.nodes.remove(w.b);tr=w.N('ShaderNodeBsdfTransparent');gl=w.N('ShaderNodeBsdfGlossy');gl.inputs['Roughness'].default_value=.02;fr=w.N('ShaderNodeFresnel');fr.inputs[0].default_value=1.38;mx=w.N('ShaderNodeMixShader');w.L(fr.outputs[0],mx.inputs[0]);w.L(tr.outputs[0],mx.inputs[1]);w.L(gl.outputs[0],mx.inputs[2]);w.L(mx.outputs[0],w.nt.nodes['Material Output'].inputs[0]);S.mesh(V,e.F[~inn],w.m,sub=1)
        t=proxy('teeth','Teeth_Base');S.mesh(posed(t,s,s.unit),t.F,flat('#e6ddcc',.25,sss=.2),t.uv,t.T,sub=1)
        for kind,n,c in (('eyebrows',L.get('brow','eyebrow001'),L.get('hc','#33241a')),('eyelashes','eyelashes02','#120c0a')):
            if L.get('hijab') and kind=='x': continue
            q=proxy(kind,n);tx=glob.glob(q.dir+'/textures/*.png')
            if tx: S.mesh(posed(q,s,s.unit),q.F,cutout(tx[0],c),q.uv,q.T)
        if L.get('hijab'): s.scarf(L['hijab'])
        elif L.get('hair'): hair(S,s,L['hair'],L.get('hc','#33241a'),s.rs,dens)
        if L.get('beard'): beard(S,s,L.get('hc','#33241a'),s.rs,L['beard'],dens)
        if L.get('glasses'): s.glasses()
    def cutear(s,test,off,mat,it=18,thick=.003,sub=1):
        """like cut, but the cloth runs straight over the ears instead of shrink-wrapping them"""
        F,T=GR['body'];V=s.V[:NB].copy();C=V0[F].mean(1);f=test(C);v0=V0[:NB];ear=np.zeros(NB,bool)
        for q in(1,-1): ear|=np.linalg.norm((v0-np.array([q*.92,7.15,.15]))*np.array([1.,.75,.9]),axis=1)<.62
        e=np.repeat(ear[:,None],3,1);N=vn(V,F);W=V.copy()
        for _ in range(60): W=np.where(e,smooth(W,F[f],4,.5),W)
        N2=vn(W,F);U=smooth(W+N2*off,F[f],it,.5);dd=((U-W)*N2).sum(1);U=U+N2*np.maximum(0,off*.62-dd)[:,None];s.earhide=ear;S=s.S;return S.mesh(sum_lbs(U,WG[:NB],s.R,s.J,s.H),F[f],mat,UV0,T[f],sub=sub,solid=thick)
    def cut(s,test,off,mat,it=8,thick=.003,sub=1): F,T=GR['body'];V=s.V[:NB];C=V0[F].mean(1);f=test(C);N=vn(V,F);U=smooth(V+N*off,F[f],it,.5);dd=((U-V)*N).sum(1);U=U+N*np.maximum(0,off*.62-dd)[:,None];S=s.S;return S.mesh(sum_lbs(U,WG[:NB],s.R,s.J,s.H),F[f],mat,UV0,T[f],sub=sub,solid=thick)
    def scarf(s,c): m=fabric(c,'poplin',uvtile=9);s.cutear(lambda C:(C[:,1]>5.55)&(np.abs(C[:,0])<1.7)&(np.linalg.norm(C-np.array([0,6.9,.45]),axis=1)<2.0)&~((C[:,2]>.75)&(C[:,1]<7.66)&(C[:,1]>6.33)&(np.abs(C[:,0])<.66)),.016*1.0,m,18,.003)
    def glasses(s):
        m=flat('#17191b',.25,coat=.5);e={q:s.head_at(V0[CUBE['joint-l-eye' if q>0 else 'joint-r-eye']].mean(0)) for q in(1,-1)};R=s.R[BI['head']];k=np.linalg.norm(e[1]-e[-1])/.064;X=nrm(e[1]-e[-1]);Y=nrm(R@np.array([0,1.,0])-X*(R@np.array([0,1.,0])@X));Z=np.cross(X,Y);at=lambda q,x,y,z:e[q]+(X*x+Y*y+Z*z)*k;T=np.linspace(0,2*np.pi,49);g=flat('#eef6f8',.02,alpha=.10,coat=1.)
        for q in(1,-1):
            L_=[at(q,.0245*math.copysign(abs(math.cos(t))**.85,math.cos(t))+q*.002,.0175*math.copysign(abs(math.sin(t))**.85,math.sin(t))-.003,.0275-.004*max(0,math.cos(t)*q)) for t in T];s.wire(L_,.0011*k,m);s.wire([at(q,q*.0262,.004,.0235),at(q,q*.036,.005,.012),at(q,q*.041,.005,-.02),at(q,q*.043,.004,-.07),at(q,q*.042,-.008,-.090)],.0012*k,m)
        s.wire([at(1,-.0222,.004,.0275),(at(1,-.032,.0065,.030)+at(-1,.032,.0065,.030))/2,at(-1,.0222,.004,.0275)],.0011*k,m)
    def wire(s,P,r,m,seg=10):
        P=np.array(P);T=nrm_(np.gradient(P,axis=0));V=[]
        for p,t in zip(P,T): a=nrm(np.cross(t,[.1,.2,.97]));b=np.cross(t,a);w=np.linspace(0,2*np.pi,seg,endpoint=False);V.append(p+r*(np.cos(w)[:,None]*a+np.sin(w)[:,None]*b))
        i=np.arange(seg);j=(i+1)%seg;return s.S.mesh(np.concatenate(V),np.concatenate([np.stack([q*seg+i,q*seg+j,(q+1)*seg+j,(q+1)*seg+i],1) for q in range(len(P)-1)]),m)
UPV=np.array([0,1.,0])
LOOKS={
'dee':dict(skin='#8d5a3a',sex=1,hair='fade',hc='#15100d',beard=.05,gm='jumper',top='#d9a21f',tr='#33415a'),
'mei':dict(skin='#d9a074',sex=0,hair='pony',hc='#1d1411',gm='tee',top='#d9a21f',tr='#2f3b50'),
'tom':dict(skin='#eebf98',sex=1,hair='short',hc='#3a2618',beard=.08,gm='tee',top='#e9e7e1',tr='#5a6f8c',eyes='blue'),
'ann':dict(skin='#f2c9a6',sex=0,hair='bob',hc='#8a5a2e',gm='jumper',top='#e9e7e1',tr='#5f6d7d',eyes='green'),
}
