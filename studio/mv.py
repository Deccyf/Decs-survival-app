# Moving pictures: the same scenes as the stills, made a frame at a time with small changes to the pose.
# python3 mv.py OUT width spp clip[:frame,frame] ...
import sys,json,os,importlib,traceback,math
import acts,folk
from sets import *
from acts import *
from folk import *
import cine
for m in 'core1 core2 core3 core4 sk1 sk2 lg1 lg2 ex1 ex2 zz1 zz2 mv1'.split(): importlib.import_module(m)
BI_=BI
# ---- remember how each arm was placed, so it can be moved and solved again
_arm=folk.Person.arm if hasattr(folk,'Person') else None
from mh import Person
_arm0=Person.arm
def _arm1(s,G,sd,S,W,pole,hand=None,palm=None,k=1.):
    if G is s.G: s.__dict__.setdefault('ARM',{})[sd]=(np.array(W,float),pole,hand,palm,k)
    return _arm0(s,G,sd,S,W,pole,hand,palm,k)
Person.arm=_arm1
_go0=Folk.go
def dented(P,N,dn): 
    for c,d,r,a in dn: w=np.exp(-(np.linalg.norm(P-c,axis=1)/r)**2)[:,None];P=P+d*a*w
    return P
def _go1(s):
    _go0(s);dn=getattr(s,'dents',None)
    if dn: s.P=dented(s.P,None,dn);s.tree=None
    return s
Folk.go=_go1
UP_=[b for b in BN];KID={}
def under(b0):
    """a bone and everything that hangs from it"""
    if b0 in KID: return KID[b0]
    i0=BI[b0];on={i0}
    for i,b in enumerate(BN):
        if PAR[i] in on: on.add(i)
    KID[b0]=[BN[i] for i in sorted(on)];return KID[b0]
import mh;PAR=mh.PAR
def turn(p,b0,ax,deg,keep=()):
    """turns part of the body about a joint; hands in 'keep' stay where they were"""
    Rm=rot(ax,deg);R=list(p.R)
    for b in under(b0): p.G[b]=Rm@R[BI[b]]
    p.go();again(p,keep)
def again(p,sds,d=None):
    for sd in sds:
        if sd not in getattr(p,'ARM',{}): continue
        W,pole,hand,palm,k=p.ARM[sd];W=W+(d if d is not None else 0);fing={b:p.G[b] for b in p.G if b.startswith('finger') and b.endswith('.'+sd)};old=p.R[BI['wrist.'+sd]];_arm0(p,p.G,sd,p.at('upperarm01.'+sd),W,pole,hand if hand is not None else None,palm,k)
        p.ARM[sd]=(W,pole,hand,palm,k);Q=p.G['wrist.'+sd]@old.T
        for b,g in fing.items(): p.G[b]=Q@g
    p.go()
def side(p): return p.R[BI['spine01']]@A([1.,0,0])
def front(p): return nrm(p.R[BI['spine01']]@A([0,0,1.]))
class Op:
    """the changes one person makes in a frame"""
    @staticmethod
    def shift(p,d,keep='LR'): p.root=p.root+A(d,float);p.go();again(p,keep)
    @staticmethod
    def hands(p,d,sds='LR'): again(p,sds,A(d,float))
    @staticmethod
    def lean(p,deg,keep='LR'): turn(p,'spine05',side(p),deg,keep)
    @staticmethod
    def nod(p,deg,ax=None): turn(p,'neck02',side(p) if ax is None else A(ax,float),deg)
    @staticmethod
    def dent(p,a,r=.07,at='chest',d=None): p.dents=getattr(p,'dents',[])+[(p.lm(at),A(d,float) if d is not None else -front(p),r*p.h/1.7,a)];p.go()
OPS=[None]
_dress0=Folk.dress;COUNT=[0]
def _dress1(s,*a,**k):
    s.go();i=PEOPLE.index(s) if s in PEOPLE else -1
    if OPS[0]: OPS[0](i,s,PEOPLE)
    s.gk=0;s.pi=i;return _dress0(s,*a,**k)
Folk.dress=_dress1
# ---- clothes keep the folds they settled into, and move with the body
STORE={};CAP=[True]
_gar0=folk.garment
def _gar1(S,p,kind,mat,ease=.012,frames=26,loose=1.0,stiff=1.,sim=True,sub=1,pin=None,thick=.0022,cut=None):
    key=(getattr(p,'pi',0),getattr(p,'gk',0),kind);p.gk=getattr(p,'gk',0)+1
    if not sim: return _gar0(S,p,kind,mat,ease,frames,loose,stiff,sim,sub,pin,thick,cut)
    box={}
    if CAP[0] or key not in STORE:
        mesh0=S.mesh
        def spy(V,F,*a,**k):
            if k.get('name')=='g_'+kind: box.setdefault('m',[]).append((np.asarray(V,float).copy(),))
            return mesh0(V,F,*a,**k)
        S.mesh=spy
        try: o=_gar0(S,p,kind,mat,ease,frames,loose,stiff,sim,sub,pin,thick,cut)
        finally: S.mesh=mesh0
        full=box['m'][-1][0];R,W=rest_of(p,kind,ease,sub);P=lbs(R,W,p);M=lin3(R,W,p);dl=np.linalg.solve(M,(full-P)[:,:,None])[:,:,0];STORE[key]=(R,W,dl);return o
    R,W,dl=STORE[key];ez=None;F,T,U=topo_of(p,kind,sub);V=lbs(R+dl,W,p) if False else lbs(R,W,p)+np.einsum('vij,vj->vi',lin3(R,W,p),dl)
    if getattr(p,'dents',None): V=dented(V,None,p.dents)
    # keep it outside the body
    bV=p.P[:NB];tr=cKDTree(bV);bN=vn(bV,GR['body'][0]);d,i=tr.query(V,k=4);w=1/(d+1e-5);w/=w.sum(1)[:,None];q=(bV[i]*w[:,:,None]).sum(1);nn=(bN[i]*w[:,:,None]).sum(1);h=((V-q)*nn).sum(1);low=(h<.003)&(d[:,0]<.05);V[low]+=nn[low]*(.0035-h[low])[:,None]
    return S.mesh(V,F,mat,U,T,solid=thick,sub=1,name='g_'+kind)
def lbs(R,W,p): return sum_lbs(R,W,p.R,p.J,p.H)
def lin3(R,W,p): o=lbs(R,W,p);return np.stack([lbs(R+A(e,float),W,p)-o for e in((1,0,0),(0,1,0),(0,0,1))],2)
def _rt(p,kind,ease,sub):
    ease=ease*max(.32,min(1,p.h/1.7));n,c=GAR[kind];pr=proxy('clothes',n);f=next(g for k,g in pieces(n) if k==c);F,T=pr.F[f],pr.T[f];R=pr.rest(p.V,p.unit);W=pr.W;u=np.unique(F);ix=np.full(len(R),-1);ix[u]=np.arange(len(u));F=ix[F];R=R[u];W=W[u];N=vn(R,F);R=smooth(R,F,3,.5)+N*ease;tu=np.unique(T);tx=np.full(len(pr.uv),-1);tx[tu]=np.arange(len(tu));T=tx[T];U=pr.uv[tu]
    for _ in range(sub): F,T,(R,),U,W=quadsub(F,T,[R],U,W)
    return smooth(R,F,2,.5),W,F,T,U
def rest_of(p,kind,ease,sub): q=_rt(p,kind,ease,sub);return q[0],q[1]
def topo_of(p,kind,sub): q=_rt(p,kind,.012,sub);return q[2],q[3],q[4]
folk.garment=_gar1
CLIPS={}
def clip(name,pic,frames,ops=None,p=None,rest=None,**k):
    """frames: a list of numbers; ops(q) -> fn(person number, person, everybody); p(q) -> numbers for the scene"""
    CLIPS[name]=dict(pic=pic,frames=frames,ops=ops,p=p,rest=rest,**k)
def per(**kw):
    """one function per person: a=person 0, b=person 1, c=person 2"""
    L={ord(a)-97:f for a,f in kw.items()};return lambda i,s,P: L[i](s,P) if i in L else None
def build(pic,s,pp):
    acts.MVP.clear();acts.MVP.update(pp or {});PEOPLE.clear();fn,keys,n,sb=PICS[pic];folk.SUB[0]=sb;L=Labels(s);fn(s,L);bpy.context.view_layer.update();return n
def run(name,O,W,spp,only=None):
    c=CLIPS[name];rest=c['rest'] if c['rest'] is not None else c['frames'][0];STORE.clear()
    if not os.environ.get('NOSIM'): CAP[0]=True;OPS[0]=None;s=Shot();build(c['pic'],s,c['p'](rest) if c['p'] else {});CAP[0]=False
    for i,q in enumerate(c['frames']):
        if only and i not in only: continue
        f=f'{O}/{name}.{i:02d}.png';s=Shot();OPS[0]=c['ops'](q) if c['ops'] else None;n=build(c['pic'],s,c['p'](q) if c['p'] else {});s.render(f+'.t.png',spp or n,W);cine.finish(f+'.t.png',f,cine.faces(s,W) if c.get('face',1) else (),grain=.010);os.remove(f+'.t.png');print('FRAME',name,i,flush=True)
import clips
if __name__=='__main__':
    O,W,spp=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);os.makedirs(O,exist_ok=True)
    for a in sys.argv[4:]:
        n,_,k=a.partition(':')
        try: run(n,O,W,spp,[int(x) for x in k.split(',')] if k else None)
        except Exception: print('FAIL',n,traceback.format_exc()[-1500:],flush=True)
