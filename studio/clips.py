# Which scenes move, and how. Every frame starts from the finished still and changes only what is said here.
import sys
M=sys.modules['__main__'] if hasattr(sys.modules['__main__'],'Op') else sys.modules['mv']
from acts import *
Op,clip,per,front,side=M.Op,M.clip,M.per,M.front,M.side
C5=[0,.25,.5,.75,1]
def push(depth,follow,r=.075,hands='LR',lean=2.2):
    """chest compressions: the chest goes in, the hands and shoulders go with it"""
    return lambda q: per(a=lambda p,P:Op.dent(p,depth*q,r),b=lambda p,P:(Op.shift(p,(0,-follow*.55*q,0),''),Op.lean(p,lean*q,''),Op.hands(p,(0,-follow*q,0),hands),Op.hands(p,(0,0,0),''.join(x for x in 'LR' if x not in hands))))
clip('cpr-a','twohands@adult-cpr',C5,push(.050,.048))
clip('cpr-s','swap@adult-cpr',C5,push(.050,.048))
clip('cpr-f','e-fetch@em',C5,push(.050,.048))
clip('cpr-c','onehand@child-cpr',C5,push(.055,.032,.085,'L',1.6))
clip('cpr-b','thumbs@baby-cpr',[0,.35,.7,1],push(.055,.017,.085,'LR',.4))
def breath_(rise,up):
    """head up, down to the mouth, breath in: the chest rises"""
    return lambda q: per(a=lambda p,P:Op.dent(p,-rise*q[1],.13),b=lambda p,P:Op.lean(p,-up*q[0]))
BR=[(1,.0),(.6,0),(.2,0),(0,0),(0,.5),(0,1),(.35,.8),(.8,.35)]
clip('br-a','bchild@adult-cpr',BR,breath_(.022,24),rest=(0,0))
clip('br-c','bchild@child-cpr',BR,breath_(.032,22),rest=(0,0))
clip('br-b','bbaby@baby-cpr',BR,breath_(.040,20),rest=(0,0))
LS=[0,.35,.7,1]
for n,k,r in(('ls-a','listen@adult-cpr',.013),('ls-c','listen@child-cpr',.018),('ls-b','listb@baby-cpr',.024),('ls-l','listenlie@check',.013)): clip(n,k,LS,(lambda r:lambda q:per(a=lambda p,P:Op.dent(p,-r*q,.14)))(r))
SH=[-1,-.3,.4,1]
clip('tap-a','tap@adult-cpr',SH,lambda q:per(a=lambda p,P:Op.shift(p,(.012*q,0,0)),b=lambda p,P:Op.hands(p,(.018*q,.004*abs(q),0))),rest=0)
clip('tap-c','tap@child-cpr',[0,.5,1],lambda q:per(b=lambda p,P:Op.hands(p,(0,.035*q,0))))
clip('tap-b','tapb@baby-cpr',[0,.5,1],lambda q:per(b=lambda p,P:Op.hands(p,(.030*q,.010*q,.035*q),'L')))
clip('air-a','airway@check',[0,6,12,18,23,26],p=lambda q:dict(tilt=q),rest=26)
clip('air-c','airc@child-cpr',[-9,-5,-1,4],p=lambda q:dict(tilt=q),rest=4)
clip('air-b','airb@baby-cpr',[-12,-8,-4,0],p=lambda q:dict(tilt=q),rest=0)
clip('bb5','bbaby5@baby-choke',[.11,.05,0,-.045,-.072],lambda q:per(a=lambda p,P:Op.hands(p,(0,q,0),'R'),b=lambda p,P:Op.shift(p,(0,-.006 if q<-.06 else 0,0),'')),rest=0)
clip('tb5','tbaby5@baby-choke',[0,.35,.7,1],lambda q:per(b=lambda p,P:Op.dent(p,.050*q,.085),a=lambda p,P:Op.hands(p,(0,-.016*q,0))))
def bk(q):
    def h(p,P): c=P[0];n=nrm(c.lm('back')-c.lm('chest'));Op.hands(p,n*q,'R');Op.lean(p,4 if q<-.06 else 0) if q<-.06 else None
    return per(b=h,a=lambda p,P:Op.lean(p,3,'') if q<-.08 else None)
clip('bk5','bback@child-choke',[.09,.03,-.03,-.075,-.096],bk,rest=.09)
def ab(q):
    def h(p,P): F=front(p)*A([1,0,1.]);Op.hands(p,-nrm(F)*.034*q+UPV*.030*q);Op.lean(p,-2.5*q)
    return per(a=lambda p,P:(Op.dent(p,.055*q,.10,'navel'),Op.lean(p,4*q)),b=h)
clip('abd','abdo@child-choke',[0,.33,.67,1],ab)
clip('cgh','cough@child-choke',[0,.5,1],lambda q:per(a=lambda p,P:(Op.lean(p,9*q,'R'),Op.nod(p,5*q))))
clip('cgb','coughb@baby-choke',[0,.5,1],lambda q:per(b=lambda p,P:Op.nod(p,9*q)))
clip('pen','pen@allergy',[.16,.10,.045,0],p=lambda q:dict(away=q),rest=0)
clip('prs','press@bleed',[.085,.045,.015,0,-.004],p=lambda q:dict(up=q,wound=1),rest=0)
clip('flm','film@burns',[.075,.045,.018,0],p=lambda q:dict(up=q),rest=0)
RG=[dict(ring=[.30,-.42,-.10],hr=[.22,-.42,.06],hd=[.3,-.8,.3],rt=30,hk='grip',sl=.3),dict(ring=[.42,-.12,-.52],hr=[.32,-.14,-.38],hd=[.4,-.2,-.9],rt=45,hk='grip',sl=.5),dict(),dict(ring=[1.10,.24,-1.9],rt=74,sl=1.2),dict(ring=[1.42,-.10,-2.9],rt=84,sl=1.4),dict(ring=[1.62,-1.42,-3.7],rt=90,sl=.4)]
clip('ring','buoy@drown',list(range(6)),p=lambda q:RG[q],rest=2)
CR=[(0,0,0),(-.06,-.05,1),(-.12,-.10,0),(-.19,-.03,-1),(-.26,.06,-1),(-.32,.10,0)]
clip('crl','crawl@sk-fire',CR,p=lambda q:dict(x=q[0]+.16,al=q[1],lu=q[2]),rest=CR[0])
clip('fan','fan@heat',[-.06,-.02,.02,.06],p=lambda q:dict(fan=q),rest=-.02)
clip('smi','smile@stroke',[0,.35,.7,1],p=lambda q:dict(smile=q),rest=1)
clip('arm','arms@stroke',[0,.25,.5,.75,1],p=lambda q:dict(drop=q),rest=1)
clip('tkg','tickg@tick',[.035,.018,.006,0],p=lambda q:dict(off=q),rest=0)
clip('tkp','tickp@tick',[0,.004,.009,.016,.026],p=lambda q:dict(up=q),rest=.009)
clip('twz','tweez@off-wound',[.045,.022,.006,0],p=lambda q:dict(off=q),rest=0)
PH=[0,1/3,2/3]
for n,k in(('wtr','water@burns'),('wre','eyew@eye'),('wri','rinse@off-wound'),('frb','flames@sk-fire'),('pot','pot@off-water')): clip(n,k,PH,p=lambda q:dict(ph=q))
clip('wsh','wash@poison',[0,.25,.5,.75],lambda q:per(a=lambda p,P:(Op.hands(p,(.010*math.sin(q*6.283),0,.016*math.sin(q*6.283)),'R'),Op.hands(p,(-.010*math.sin(q*6.283),0,-.014*math.sin(q*6.283)),'L'))),p=lambda q:dict(ph=q))
clip('brm','broom@shock',[0,.10,.20,.30],p=lambda q:dict(push=q))
clip('sip','sip@off-dehyd',[.10,.05,.018,0],p=lambda q:dict(off=q),rest=0)
ST=[(0,.55),(.25,.2),(.5,-.2),(.75,-.55),(1.0,.0)]
clip('ups','upst@sk-flood',ST,p=lambda q:dict(st=q[0]-.3,sp=q[1]),rest=ST[0])
WK=[(-.05,.55),(.10,.1),(.25,-.4),(.40,-.55),(.55,0),(.70,.55)]
clip('out','out@gas',WK,p=lambda q:dict(go=q[0]*.55,sp=q[1]),rest=WK[0])
clip('sht','shut@sk-fire',[-58,-46,-34,-20,-7],p=lambda q:dict(open=q),rest=-34)
def jk(q):
    a=[(0,0,0),(.022,.012,5),(-.014,.018,-6),(.010,-.010,3)][q]
    return per(a=lambda p,P:(Op.hands(p,(a[0],a[1],0),'L'),Op.hands(p,(-a[1],a[0]*.6,a[0]),'R'),Op.nod(p,a[2]*.7)))
clip('fit','runit@fit',[0,1,2,3],jk)
clip('wak','wake@head',[0,.5,1],lambda q:per(b=lambda p,P:Op.hands(p,(0,.035*q,0),'R')) if False else per(a=lambda p,P:None,b=lambda p,P:Op.hands(p,(0,.035*q,0),'R')))
RQ=[0,.5,1,1.5,2,2.5,3,3.25,3.5,3.75,4,4.5,5]
clip('rec','rec@check',RQ,p=lambda q:dict(q=q),rest=0)
