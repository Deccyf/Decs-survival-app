# People built on the MakeHuman CC0 body: shape, skeleton, posing, clothes, hair and faces. Numpy only; Blender just draws the result.
import json,gzip,os,math,functools,glob
import numpy as np
X='/home/claude/ext/mpfb2/src/mpfb/data/';PX='/home/claude/ext/mhd/package/public/data/'
def _load():
    c='/home/claude/render5/base.npz'
    if os.path.exists(c): z=np.load(c,allow_pickle=True);return z['V'],z['UV'],z['G'].item()
    V=[];T=[];G={};g=None
    for l in open(X+'3dobjs/base.obj'):
        p=l.split()
        if not p: continue
        if p[0]=='v': V.append([float(q) for q in p[1:4]])
        elif p[0]=='vt': T.append([float(q) for q in p[1:3]])
        elif p[0]=='g': g=p[1]
        elif p[0]=='f':
            q=[a.split('/') for a in p[1:]];vi=[int(a[0])-1 for a in q];ti=[int(a[1])-1 if len(a)>1 and a[1] else 0 for a in q]
            if len(vi)==3: vi.append(vi[2]);ti.append(ti[2])
            G.setdefault(g,[[],[]]);G[g][0].append(vi);G[g][1].append(ti)
    G={k:(np.array(a),np.array(b)) for k,(a,b) in G.items()};V=np.array(V);T=np.array(T);np.savez(c,V=V,UV=T,G=np.array(G,dtype=object));return V,T,G
V0,UV0,GR=_load();NB=13380
RIG=json.load(open(X+'rigs/standard/rig.default.json'));_w=json.load(open(X+'rigs/standard/weights.default.json'))['weights']
BN=[];
def _add(b):
    if b in BN: return
    p=RIG[b]['parent']
    if p: _add(p)
    BN.append(b)
for b in RIG: _add(b)
BI={b:i for i,b in enumerate(BN)};PAR=[BI[RIG[b]['parent']] if RIG[b]['parent'] else -1 for b in BN]
WG=np.zeros((len(V0),len(BN)),np.float32)
for b,L in _w.items():
    if not len(L): continue
    a=np.array(L);WG[a[:,0].astype(int),BI[b]]=a[:,1]
_s=WG.sum(1);WG[_s==0,BI['root']]=1;WG/=WG.sum(1)[:,None]
CUBE={g:np.unique(f[0]) for g,f in GR.items() if g.startswith('joint-')}
def _pt(V,e):
    s=e['strategy']
    if s=='CUBE': return V[CUBE[e['cube_name']]].mean(0)
    if s=='VERTEX': return V[e['vertex_index']]
    if s=='MEAN': return V[e['vertex_indices']].mean(0)
    if s=='XYZ': i=e['vertex_indices'];return np.array([V[i[0]][0],V[i[1]][1],V[i[2]][2]])
    raise Exception(s)
@functools.lru_cache(None)
def target(n):
    f=X+'targets/'+n+'.target.gz';a=np.array([[float(q) for q in l.split()[:4]] for l in gzip.open(f,'rt') if l.strip() and l[0]!='#']).reshape(-1,4);return a[:,0].astype(int),a[:,1:4]
def parts(v,names):   # linear blend between named stops
    out={};n=len(names);x=[s for s,_ in names]
    for i in range(n-1):
        a,b=names[i],names[i+1]
        if a[0]<=v<=b[0]: t=(v-a[0])/(b[0]-a[0]);out[a[1]]=out.get(a[1],0)+1-t;out[b[1]]=out.get(b[1],0)+t;return {k:q for k,q in out.items() if q>1e-3}
    return {names[-1][1]:1.}
def shape(sp):
    V=V0.copy()
    def ap(n,w):
        if abs(w)<1e-3: return
        try: i,d=target(n)
        except FileNotFoundError: return
        V[i]+=d*w
    ge=parts(sp.get('sex',.5),[(0,'female'),(1,'male')]);ag=parts(sp.get('age',.5),[(0,'baby'),(.1875,'child'),(.5,'young'),(1,'old')]);mu=parts(sp.get('muscle',.5),[(0,'minmuscle'),(.5,'averagemuscle'),(1,'maxmuscle')]);we=parts(sp.get('weight',.5),[(0,'minweight'),(.5,'averageweight'),(1,'maxweight')]);he=sp.get('height',.5);pr=sp.get('prop',.6)
    ra=sp.get('race',{'caucasian':1.})
    for g,a in ge.items():
        for y,b in ag.items():
            for r,c in ra.items(): ap(f'macrodetails/{r}-{g}-{y}',a*b*c)
            for m,d in mu.items():
                for w,e in we.items():
                    k=a*b*d*e;ap(f'macrodetails/universal-{g}-{y}-{m}-{w}',k)
                    if he!=.5: ap(f'macrodetails/height/{g}-{y}-{m}-{w}-'+('maxheight' if he>.5 else 'minheight'),k*abs(he-.5)*2)
                    ap(f'macrodetails/proportions/{g}-{y}-{m}-{w}-'+('idealproportions' if pr>.5 else 'uncommonproportions'),k*abs(pr-.5)*2)
                    if g=='female' and y in('young','old','child'): ap(f'breast/{g}-{y}-{m}-{w}-averagecup-averagefirmness',k)
    for n,w in sp.get('more',{}).items(): ap(n,w)
    return V
def nrm(v): v=np.asarray(v,float);return v/(np.linalg.norm(v)+1e-9)
def rot(ax,deg): a=nrm(ax);t=math.radians(deg);K=np.array([[0,-a[2],a[1]],[a[2],0,-a[0]],[-a[1],a[0],0]]);return np.eye(3)+math.sin(t)*K+(1-math.cos(t))*K@K
def RX(d): return rot((1,0,0),d)
def RY(d): return rot((0,1,0),d)
def RZ(d): return rot((0,0,1),d)
def basis(d,p): d=nrm(d);p=np.asarray(p,float);p=p-d*(p@d);n=np.linalg.norm(p);p=p/n if n>1e-6 else nrm(np.cross(d,[.3,.9,.2]));return np.stack([d,p,np.cross(d,p)],1)
def between(a,b):
    a,b=nrm(a),nrm(b);c=np.cross(a,b);s=np.linalg.norm(c);return np.eye(3) if s<1e-7 else rot(c,math.degrees(math.atan2(s,a@b)))
def slerp(A,B,t):
    R=A.T@B;an=math.acos(max(-1,min(1,(np.trace(R)-1)/2)))
    if an<1e-5: return A
    ax=np.array([R[2,1]-R[1,2],R[0,2]-R[2,0],R[1,0]-R[0,1]])
    if np.linalg.norm(ax)<1e-6: return A if t<.5 else B
    return A@rot(ax,math.degrees(an)*t)
SP=['spine05','spine04','spine03','spine02','spine01'];NK=['neck01','neck02','neck03','head']
class Person:
    def __init__(s,sp):
        s.sp=sp;V=shape(sp);s.V=V;s.J=np.array([_pt(V,RIG[b]['head']) for b in BN]);s.T=np.array([_pt(V,RIG[b]['tail']) for b in BN])
        # change proportions: scale parts about their joints (bigger head, shorter limbs and so on)
        sc=sp.get('scale')
        if sc:
            S=np.ones(len(BN));
            for i,b in enumerate(BN): S[i]=sc.get(b,1.)*(S[PAR[i]] if PAR[i]>=0 and b not in sc.get('_stop',()) else 1.)
            H=s.J.copy();
            for i in range(len(BN)):
                p=PAR[i];H[i]=s.J[i] if p<0 else H[p]+(s.J[i]-s.J[p])*S[p]
            s.V=sum_lbs(s.V,WG,[np.eye(3)*q for q in S],s.J,H);s.J=np.array([_pt(s.V,RIG[b]['head']) for b in BN]);s.T=np.array([_pt(s.V,RIG[b]['tail']) for b in BN])
        s.y0=s.V[:NB,1].min();s.h=s.V[:NB,1].max()-s.y0
    def j(s,b): return s.J[BI[b]]
    def pose(s,G,pos,root='root'):
        """G: {bone: 3x3 world rotation}. Bones not named follow their parent. pos: where the root joint goes."""
        n=len(BN);R=[None]*n;H=np.zeros((n,3))
        for i,b in enumerate(BN):
            p=PAR[i]
            if p<0: R[i]=G.get(b,np.eye(3));H[i]=pos
            else: R[i]=G[b] if b in G else R[p];H[i]=H[p]+R[p]@(s.J[i]-s.J[p])
        s.R=R;s.H=H;
        if not getattr(s,'light',0): s.P=sum_lbs(s.V,WG,R,s.J,H)
        return s
    def at(s,b,tail=False): i=BI[b];return s.H[i]+(s.R[i]@(s.T[i]-s.J[i]) if tail else 0)
    # ---- limbs
    def arm(s,G,sd,S,W,pole,hand=None,palm=None,k=1.):
        """Puts the wrist of side sd at W (as near as it can), elbow towards pole. S is where the shoulder joint is."""
        u0,l0,w0=s.j('upperarm01.'+sd),s.j('lowerarm01.'+sd),s.j('wrist.'+sd);a=np.linalg.norm(l0-u0)*k;b=np.linalg.norm(w0-l0)*k;d=W-S;L=np.linalg.norm(d);L2=min(max(L,abs(a-b)+.05*(a+b)),(a+b)*.9985);d=d/(L+1e-9);W=S+d*L2
        x=(a*a-b*b+L2*L2)/(2*L2);h=math.sqrt(max(0,a*a-x*x));p=np.asarray(pole,float);p=p-d*(p@d);p=nrm(p) if np.linalg.norm(p)>1e-6 else nrm(np.cross(d,[0,0,1]));E=S+d*x+p*h;du,df=nrm(E-S),nrm(W-E)
        r0u,r0f=nrm(l0-u0),nrm(w0-l0);hin=np.cross(du,df)
        fw=np.array([0,0,1.]);                        # at rest the forearm bends towards the front
        bend=df-du*(df@du) if np.linalg.norm(hin)>.02 else -p
        GU=basis(du,bend)@basis(r0u,fw).T;GF=between(GU@r0f,df)@GU
        G['upperarm01.'+sd]=slerp(G.get('shoulder01.'+sd,GU),GU,.72) if False else GU;G['upperarm02.'+sd]=GU;G['lowerarm01.'+sd]=GF
        f0=nrm(s.j('finger3-1.'+sd)-w0);n0=s.palm0(sd)
        if hand is not None:
            f=nrm(hand);n=np.asarray(palm if palm is not None else GF@n0,float);GH=basis(f,n)@basis(f0,n0).T
            # share the twist along the forearm
            q=GF.T@GH;tw=basis(GF.T@df,q@n0)@basis(GF.T@df,n0).T;G['lowerarm02.'+sd]=slerp(GF,GF@tw,.55);G['wrist.'+sd]=GH
        else: G['lowerarm02.'+sd]=GF;G['wrist.'+sd]=GF
        return E,W
    def palm0(s,sd):
        w,a,b=s.j('wrist.'+sd),s.j('finger2-1.'+sd),s.j('finger5-1.'+sd);n=nrm(np.cross(a-w,b-w));return -n if (n[1]>0) else n
    def leg(s,G,sd,H,A,pole,foot=None):
        u0,l0,f0=s.j('upperleg01.'+sd),s.j('lowerleg01.'+sd),s.j('foot.'+sd);a,b=np.linalg.norm(l0-u0),np.linalg.norm(f0-l0);d=A-H;L=np.linalg.norm(d);L2=min(max(L,abs(a-b)+.05*(a+b)),(a+b)*.9985);d=d/(L+1e-9);A=H+d*L2
        x=(a*a-b*b+L2*L2)/(2*L2);h=math.sqrt(max(0,a*a-x*x));p=np.asarray(pole,float);p=p-d*(p@d);p=nrm(p) if np.linalg.norm(p)>1e-6 else np.array([0,0,1.]);K=H+d*x+p*h;du,df=nrm(K-H),nrm(A-K);fw=np.array([0,0,1.])
        GU=basis(du,p)@basis(nrm(l0-u0),fw).T;GF=between(GU@nrm(f0-l0),df)@GU
        for b_ in('upperleg01.','upperleg02.'): G[b_+sd]=GU
        for b_ in('lowerleg01.','lowerleg02.'): G[b_+sd]=GF
        if foot is not None:   # foot: (toe direction, up)
            t0=s.T[BI['foot.'+sd]]-f0;t0[1]=0;G['foot.'+sd]=basis(foot[0],foot[1])@basis(t0,(0,1,0)).T
        return K,A
    def spine(s,G,GP,GC,GH=None):
        """pelvis, chest and head rotations, shared along the bones between them"""
        G['root']=GP
        for i,b in enumerate(SP): G[b]=slerp(GP,GC,(i+1)/len(SP))
        if GH is not None:
            for i,b in enumerate(NK): G[b]=slerp(GC,GH,(i+1)/len(NK))
    def fingers(s,G,sd,cur,spread=0,thumb=(0,0)):
        """cur: curl in degrees for index, middle, ring, little (one number or three per finger)"""
        GW=G['wrist.'+sd];w=s.j('wrist.'+sd);n0=s.palm0(sd)
        for i,c in enumerate(cur):
            f=i+2;k=c if isinstance(c,(tuple,list)) else (c,c*1.05,c*.7);P=GW;off=(1.5-i)*spread
            for q in range(3):
                b=f'finger{f}-{q+1}.{sd}';h=s.j(b);t=s.T[BI[b]];d=nrm(t-h);ax=np.cross(d,n0)
                P=P@rot(ax,k[q]);
                if q==0 and spread: P=P@rot(n0,off*(1 if sd=='L' else -1))
                G[b]=P
        P=GW;t1=s.j(f'finger1-1.{sd}');t2=s.j(f'finger1-2.{sd}');d=nrm(t2-t1);acr=nrm(s.j(f'finger5-1.{sd}')-s.j(f'finger2-1.{sd}'))   # across the palm
        P=P@rot(np.cross(d,acr),thumb[0]);G[f'finger1-1.{sd}']=P@rot(np.cross(d,n0),thumb[1] if len(thumb)>1 else 0)
        P=G[f'finger1-1.{sd}'];c=thumb[2] if len(thumb)>2 else 0
        for q in (2,3): h=s.j(f'finger1-{q}.{sd}');dd=nrm(s.T[BI[f'finger1-{q}.{sd}']]-h);P=P@rot(np.cross(dd,nrm(acr+n0*.4)),c);G[f'finger1-{q}.{sd}']=P
def sum_lbs(V,W,R,J,H):
    R=np.asarray(R);J=np.asarray(J);H=np.asarray(H);t=H-np.einsum('bij,bj->bi',R,J);M=np.concatenate([R,t[:,:,None]],2).reshape(len(R),12);A=(W@M).reshape(len(V),3,4);return np.einsum('vij,vj->vi',A[:,:,:3],V)+A[:,:,3]
# ---- things worn, fitted to whatever body is underneath
class Proxy:
    def __init__(s,path):
        d=json.load(open(path));s.ref=np.array(d['ref_vIdxs']);s.w=np.array(d['weights'],float);s.off=np.array(d['offsets'],float);n=len(s.ref);s.uv=np.array(d['uvs'][0]).reshape(-1,2);f=d['faces'];F=[];T=[];i=0
        while i<len(f):
            t=f[i];i+=1;q=4 if t&1 else 3;v=f[i:i+q];i+=q
            if t&2: i+=1
            if t&8: uv=f[i:i+q];i+=q
            else: uv=[0]*q
            if t&32: i+=q
            if q==3: v=v+[v[2]];uv=uv+[uv[2]]
            F.append(v);T.append(uv)
        s.F=np.array(F);s.T=np.array(T);s.W=np.zeros((n,len(BN)),np.float32)
        for k in range(3): s.W+=WG[s.ref[:,k]]*s.w[:,k:k+1].astype(np.float32)
        s.dele=np.array(d['metadata'].get('deleteVerts') or [],bool);s.dir=os.path.dirname(path)
    def rest(s,V,k=1.): return (V[s.ref]*s.w[:,:,None]).sum(1)+s.off*k
@functools.lru_cache(None)
def proxy(kind,name): 
    p=PX+f'proxies/{kind}/{name}/{name}.json';return Proxy(p if os.path.exists(p) else glob.glob(PX+f'proxies/{kind}/{name}/*.json')[0])
def posed(pr,per,k=1.): return sum_lbs(pr.rest(per.V,k),pr.W,per.R,per.J,per.H)

# ---- places on the body, by name
_LP={'mouth':(0,6.70,1.50),'nose':(0,7.0,1.75),'chin':(0,6.3,1.35),'brow':(0,7.75,1.42),'crown':(0,8.75,.2),'earL':(.80,7.15,.35),'earR':(-.80,7.15,.35),'chest':(0,4.55,1.45),'belly':(0,2.35,1.30),'navel':(0,2.0,1.3),'back':(0,5.0,-1.0),'low':(0,2.6,-.8),'shL':(1.75,5.95,.1),'shR':(-1.75,5.95,.1),'cheekL':(.55,6.95,1.15),'cheekR':(-.55,6.95,1.15),'thighL':(1.3,-1.6,.95),'thighR':(-1.3,-1.6,.95),'outL':(1.85,-1.2,.1),'outR':(-1.85,-1.2,.1),'shinL':(1.1,-5.0,.4),'shinR':(-1.1,-5.0,.4),'kneeL':(1.15,-3.4,.75),'kneeR':(-1.15,-3.4,.75),'sideL':(1.4,3.2,.2),'sideR':(-1.4,3.2,.2),'nape':(0,6.6,-.6),'occ':(0,7.6,-1.05)}
LI={k:int(np.argmin(((V0[:NB]-np.array(v))**2).sum(1))) for k,v in _LP.items()}
def _lm(s,n):
    i=LI[n] if isinstance(n,str) else n;w=WG[i];b=np.where(w>1e-4)[0];return sum(w[q]*(s.H[q]+s.R[q]@(s.V[i]-s.J[q])) for q in b)
Person.lm=_lm
_near={}
def _base(s,v):   # a spot given on the standard head, moved onto this one (still in its rest pose)
    k=tuple(np.round(np.asarray(v,float),3))
    if k not in _near: _near[k]=int(np.argmin(((V0[:NB]-np.array(k))**2).sum(1)))
    i=_near[k];return s.V[i]+(np.array(k)-V0[i])*s.hs
Person.base=_base
