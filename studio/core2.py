from acts import *
from core1 import lay,kid,bb,mat_
# ---- choking
@pic('coughb@baby-choke',sub=2)
def _(s,L):
    s.cam((.20,1.42,1.25),(.0,1.22,.05),44);living(s,1,win=-1.0,sofa=False,tab=False,plant=False,pic=False);p=grown(s,'liv',face=('worry','down')).sit((0,.46,-.35),8,lean=-2,head=(8,22,0));b=baby(s,face=('open','cry'));cradle(p,b,'L');s.model('ArmChair_01',(0,0,-.55),8);dressbaby(b);p.dress(floor=None);L.say((150,26),'Cough!',b.lm('mouth')+A([.02,.02,0]),13)
@pic('bbaby5@baby-choke',sub=2)
def _(s,L):
    s.cam((.62,1.02,1.12),(.05,.66,.10),42);living(s,1,win=-1.0,sofa=False,tab=False,plant=False,pic=False);s.model('ArmChair_01',(0,0,-.55),22);p=grown(s,'liv',face=('down','focus')).sit((0,.46,-.33),28,lean=16,head=(0,20,0),apart=.10);kn,hp=p.at('lowerleg01.L'),p.at('upperleg01.L');ax=nrm((kn-hp)+A([0,-.10,0]));b=baby(s,face=());prone(b,hp+(kn-hp)*.80+UPV*.075,ax)
    c=b.lm('back');p.hand('L',b.lm('chin')+A([0,-.020,0])-ax*.02,nrm(ax*.8+UPV*.35),UPV,A([.9,-.2,-.2]),'hold',((22,26,20),4,(30,-20,6)),.8);p.hand('R',c+A([-.012,.085,.0]),nrm(ax*.55+A([.75,-.05,.2])),nrm(-UPV-A([.15,0,0])),A([-.8,.25,-.3]),'flat',palmk=.28);p.go();dressbaby(b);p.dress(floor=None);L.arrow(c+A([-.16,.30,0]),c+A([-.045,.13,0]))
@pic('tbaby5@baby-choke',sub=2)
def _(s,L):
    s.cam((.72,1.05,.98),(.09,.68,.12),42);living(s,1,win=-1.0,sofa=False,tab=False,plant=False,pic=False);s.model('ArmChair_01',(0,0,-.55),22);p=grown(s,'liv',face=('down','focus')).sit((0,.46,-.33),28,lean=16,head=(0,20,0),apart=.05);kn=(p.at('lowerleg01.L')+p.at('lowerleg01.R'))/2;hp=(p.at('upperleg01.L')+p.at('upperleg01.R'))/2;ax=nrm((kn-hp)+A([0,-.10,0]));b=baby(s,face=());supine(b,hp+(kn-hp)*.74+UPV*.085,ax);c=b.sternum();la=np.cross(UPV,ax)
    for sd,q in(('L',1),('R',-1)): p.hand(sd,c+la*q*.066+A([0,-.030,0])-ax*.018,nrm(ax*.92-UPV*.30-la*q*.08),nrm(-la*q-UPV*.08),nrm(la*q*.9-UPV*.3),'hold',((34,50,34),2,(26,-36,4)),.62)
    p.go();dressbaby(b);p.dress(floor=None);L.arrow(c+A([-.0,.20,0]),c+A([.0,.065,0]))
def choker(s,face=('worry','open'),at=(0,0,0),yaw=70,lean=0,head=(0,0,0),**k): return child(s,face=face,skin='#d9a074',hc='#2b1c14',h=.98,age=.075,**k).stand(at,yaw,lean=lean,head=head)
@pic('cough@child-choke',sub=2)
def _(s,L):
    s.cam((.35,.95,1.85),(.10,.62,-.02),40);living(s,3,win=1.35,sofax=-1.3);c=choker(s,('open','worry'),(.18,0,0),40,18,(0,10,0));c.hand('R',c.lm('mouth')+A([.02,-.05,.05]),A([.8,.5,.1]),A([-.3,0,-1]),A([-.6,-.8,.2]),'fist');c.go();h=grown(s,'joy',face=('worry',)).kneel((-.32,0,-.05),70,lean=12,head=(0,14,0),up=.86);h.hand('L',c.lm('back')+A([-.03,.0,-.03]),None,A([.8,0,.3]),None,'flat');h.go();c.dress();h.dress();L.say((156,24),'Cough!',c.lm('mouth')+A([.04,.01,0]),13)
@pic('bback@child-choke',sub=2)
def _(s,L):
    s.cam((.42,1.08,1.85),(.08,.62,-.05),40);living(s,3,win=1.45,sofax=-1.35);c=choker(s,('open','worry'),(.06,0,.02),76,50,(0,-12,0));f=c.lm('chest');t=c.lm('back');n=nrm(t-f);h=grown(s,'joy',face=('focus',)).kneel((.02,0,-.46),12,lean=22,head=(0,18,0),up=.90);T={'L':f+A([.02,-.03,-.03]),'R':t+n*.11};bring(h,T,.93,.3)
    h.hand('L',f-n*.004+A([.0,-.0,-.015]),nrm(A([.15,.05,1.])),n,A([.9,-.4,-.2]),'flat',palmk=.55);h.hand('R',t+n*.105+A([-.01,.0,-.02]),nrm(A([.45,.15,.9])),-n,A([-.8,.5,-.2]),'flat',palmk=.28);h.go();c.hand('R',c.at('upperleg01.R')+A([.16,-.10,.05]),None,None,None,'relax');c.go();c.dress();h.dress();L.arrow(t+n*.40+A([-.03,.04,.02]),t+n*.20+A([-.01,.02,.02]))
@pic('chkm@child-choke',sub=2)
def _(s,L):
    s.cam((.42,.92,1.15),(.03,.72,.0),42);living(s,3,win=1.35,sofax=-1.3);c=choker(s,('open',),(.24,0,0),-62,0,(0,-6,0));h=grown(s,'joy',face=('focus',)).kneel((-.30,0,-.02),82,lean=8,head=(0,12,0),up=.74);bring(h,{'R':c.lm('chin'),'L':c.lm('outL')},.97);touch(h,'R',c.lm('chin')+A([.006,-.012,.006]),nrm(A([.80,.55,-.15])),nrm(A([.55,.55,-.6])),'pinch',move=False);h.hand('L',c.lm('shR' if c.lm('shR')[2]<c.lm('shL')[2] else 'shL')+A([-.02,.02,-.02]),None,A([.5,-.7,.3]),None,'flat');h.go();c.dress();h.dress();L.say((44,24),'Out?',h.lm('mouth')+A([.02,.0,0]),13)
@pic('abdo@child-choke',sub=2)
def _(s,L):
    s.cam((.78,.92,1.35),(.02,.56,.0),42);living(s,3,win=-1.2,sofax=1.2,plant=False);c=choker(s,('open','worry'),(.12,0,.02),58,12,(0,4,0));h=grown(s,'joy',face=('focus',)).kneel((-.15,0,-.12),58,lean=20,head=(8,12,0),up=.50);b=c.lm('navel')+A([0,.055,0]);F=flatdir(58);n=nrm(F+A([0,.1,0]));rt=np.cross(F,UPV);bring(h,{'R':b+n*.03+rt*.06,'L':b+n*.05-rt*.06},.90);h.hand('R',b+n*.030,nrm(-rt*.9+F*.1+UPV*.15),nrm(-n),nrm(rt+F*.4-UPV*.3),'fist',palmk=.62);h.hand('L',b+n*.062+UPV*.01,nrm(rt*.9+F*.05+UPV*.1),nrm(-n),nrm(-rt+F*.4-UPV*.3),'hold',palmk=.66);h.go();c.dress();h.dress();q=b+n*.10;L.arrow(q+F*.20+A([0,-.10,0]),q+F*.035+A([0,.03,0]))
# ---- bleeding: a forearm, close to
def fore(s,n='tom',sx=-.30,y=.035,palm=(0,1,0),sd='R',top='WoodFloor040',wall='#a9b3ac',**k):
    """somebody's bare forearm resting on a table, hand to the right"""
    p=grown(s,n,**k);p.stand((0,0,0),90 if sd=='R' else 90);el,wr=A([sx,y,0]),A([sx+np.linalg.norm(p.j('wrist.'+sd)-p.j('lowerarm01.'+sd)),y,.01]);S_=el+A([-.23,.17,-.02]);p.root=p.root+S_-p.at('upperarm01.'+sd);p.go();p.arm(p.G,sd,p.at('upperarm01.'+sd),wr,A([0,-1,-.2]),A([1,.02,.04]),A(palm));p.fingers(p.G,sd,*CURL['relax']);p.go();return p,el,wr
def helparm(s,n,sd,at,d,palm,elbow,kind='flat',curl=None,palmk=None,**k):
    """a helper's arm coming in from somewhere: the rest of them stays out of the picture"""
    p=grown(s,n,**k);p.stand((0,0,0),0);at=A(at,float);S_=A(elbow,float);S_=at+nrm(S_-at)*armlen(p)*.93;p.root=p.root+S_-p.at('upperarm01.'+sd);p.go();p.hand(sd,at,d,palm,A([0,-1,0]) if S_[1]<at[1]+.25 else A([.2 if sd=='L' else -.2,.6,-.6]),kind,curl,palmk);p.go();return p
def armonly(p,sd): # everything except one arm is hidden
    ab=[BI[b] for b in BN if b.endswith('.'+sd) and b.startswith(('upperarm','lowerarm','wrist','finger','meta','shoulder','clavicle'))];return WG[:NB,ab].sum(1)<.4
def blood(s,at,r=.012,n=(0,1,0),seed=0,k=1.):
    rs=np.random.RandomState(seed);w=np.linspace(0,2*np.pi,64,endpoint=False);q=r*(1+.22*np.sin(w*3+seed)+.12*np.sin(w*5+2*seed));R,U,N=frame(n,(0,0,-1) if abs(n[1])>.8 else (0,1,0));P=[A(at)+N*.0006]+[A(at)+R*a*math.cos(t)*k+U*a*math.sin(t)+N*.0002 for a,t in zip(q,w)];i=np.arange(64);s.mesh(P,np.stack([np.zeros(64,int),1+i,1+(i+1)%64,1+(i+1)%64],1),flat('#6b0a0a',.12,coat=.8))
def bench(s,wall='#a9b3ac',top='WoodFloor040',back=-.95,x=.55,**k): studio(s,wall,top,back=back,**k);window(s,x,.62,back-.62+.02,.8,.9,'garden_nook',200,'#cfc6b4',strength=1.2)
def press_(s,a,n,off=.018,sd='R',q=.012):
    a.hand('L',n[0]+n[1]*off,nrm(A([-.55,-.1,.8])),-n[1],None,'flat',palmk=.62);a.hand('R',n[0]+n[1]*(off+.030),nrm(A([.45,-.1,.85])),-n[1],None,'flat',palmk=.62);a.go()
def skinat(p,x,z,sd='R'): return A([x,p.top_at(x,z,.03),z])
@pic('press@bleed','press@off-bone','press@off-wound','press@head',sub=2)
def _(s,L):
    s.cam((.14,.44,.72),(-.03,.09,-.04),42);bench(s);v,el,wr=fore(s,'tom',-.30,.045);c=(el+wr)/2+A([.03,0,0]);c[1]=v.top_at(c[0],c[2],.03);MVP.get('wound') and patch(s,v,c,.020,'#8d1a14',seed=1);dressing(s,c+A([0,mv('up'),0]),UPV,(0,0,-1),.13,.11,.022);a=across(s,'dee',.04,-.44,.42,22);press_(s,a,(c+A([0,mv('up'),0]),UPV),.022+.012);v.dress(floor=None);a.dress(floor=None)
@pic('shard@bleed',sub=2)
def _(s,L):
    s.cam((.10,.40,.66),(-.03,.06,-.03),44);bench(s);v,el,wr=fore(s,'tom',-.32,.045);c=(el+wr)/2+A([.02,0,0]);c[1]=v.top_at(c[0],c[2],.03);patch(s,v,c,.020,'#8d1a14',seed=1);blood(s,c+A([0,.0006,.004]),.007,seed=3)
    g=flat('#7fbfa6',.03,trans=.9);s.mesh([c+A(q) for q in((-.013,-.012,-.003),(.012,-.012,.003),(.004,.052,.004),(-.012,.034,-.004),(-.013,-.012,.001),(.012,-.012,.007),(.004,.052,.008),(-.012,.034,.0))],[[0,1,2,3],[7,6,5,4],[0,4,5,1],[1,5,6,2],[2,6,7,3],[3,7,4,0]],g,smooth=False,bevel=.0008)
    w=scanned('waffle_pique_cotton',.08,tint='#f4f2ec',vec='Object')
    for q in(-1,1): t=c+A([q*.040,.016,0]);roll(s,t+A([0,-.006,-.060]),t+A([0,-.004,.060]),.017,w)
    a=across(s,'dee',.0,-.44,.42,20)
    for sd,q in(('L',1),('R',-1)): a.hand(sd,c+A([q*.062,.040,-.010]),nrm(A([q*.10,-.25,.95])),nrm(A([-q*.15,-1,0])),None,'flat',palmk=.95)
    a.go();v.dress(floor=None);a.dress(floor=None);L.tag((150,124),'Leave it in',12)
def blanket(s,p,at,size=(1.5,1.2),c='#7c93a6',yaw=0,floor=0,mat='fabric_pattern_07',seed=0,**k): return cloth(s,at,size,scanned('terry_cloth',.35,tint=c),floor,[puffed(p)] if not isinstance(p,(list,tuple)) else p,yaw=yaw,seed=seed,thick=.007,**k)
@pic('layup@bleed','lieh@stroke',sub=1)
def _(s,L):
    s.cam((.05,1.15,2.15),(-.12,.28,-.05),36);living(s,2,sofax=-1.3,win=1.6);v=grown(s,'pat',face=('worry',),blue=.15).lie((-1.0,0,.12),0,8);h=grown(s,'dee',face=('worry','talk'));kneelto(h,(-.25,0,-.36),-20,{'R':v.lm('shL')+A([.10,.06,-.02]),'L':v.lm('chest')+A([.35,.14,-.05])},(-14,14,0));v.dress();blanket(s,v,(-.02,.30,.10),(1.35,1.05),'#a8583f',2);c=v.lm('chest')
    h.hand('R',v.lm('shL')+A([.05,.055,-.03]),None,-UPV,None,'flat');h.hand('L',c+A([.26,.10,-.05]),None,-UPV,None,'flat');h.go();h.dress()
# ---- burns
@pic('clearb@burns')
def _(s,L):
    s.cam((-.05,1.2,2.0),(-.05,.76,-.3),36);living(s,5,sofa=False,win=-1.35,tab=False,plant=False,pic=False);s.model('electric_stove',(.72,0,-1.55),0);t=s.dims('electric_stove');s.model('pot_enamel_01',(.62,t[2],-1.50),35);h=grown(s,'dee',face=('worry','talk')).stand((-.10,0,-.35),-62,lean=16,head=(6,16,0),step=.5);c=child(s,face=('cry',),skin='#c98d63',hc='#2b1c14',h=.98,age=.075).stand((-.52,0,-.12),-58,lean=2,head=(0,-6,0),step=.35)
    h.hand('L',c.lm('back')+A([.03,.02,.02]),None,A([-.8,0,.5]),None,'flat');h.hand('R',c.lm('shR')+A([.0,.02,-.02]),None,A([-.3,-.7,.4]),None,'flat');h.go();c.hand('L',c.lm('chest')+A([-.10,-.03,.06]),A([-.6,.5,.2]),A([.2,.2,-1]),None,'relax');c.hand('R',c.lm('chest')+A([-.08,-.05,.0]),None,None,None,'relax');c.go();h.dress();c.dress();L.arrow((92,122),(48,122))
def tapscene(s,n='tom',palm=(0,1,0),wx=.075,hy=-.045,view=('garden_nook',200),hx=-.0,both=None,arm='R',**k):
    """hands under a running tap in a kitchen sink"""
    s.sky('small_empty_room_1',.5,rot=90);top=scanned('WoodFloor040',1.2)
    for q in((-1.6,-.26,-.6,.7),(.26,1.6,-.6,.7),(-.26,.26,-.6,-.20),(-.26,.26,.20,.7)): s.mesh([[q[0],0,q[2]],[q[1],0,q[2]],[q[1],0,q[3]],[q[0],0,q[3]]],[[3,2,1,0]],top,[[q[0]/1.2,q[2]/1.2],[q[1]/1.2,q[2]/1.2],[q[1]/1.2,q[3]/1.2],[q[0]/1.2,q[3]/1.2]],[[3,2,1,0]],smooth=False,solid=.03)
    s.wall(scanned('long_white_tiles',1.4,tint='#dfe5e0'),-3,3,-.60,2,y0=-.3,hole=(-.45,.45,.34,1.3));window(s,0,.82,-.63,.9,.96,view[0],view[1],None,strength=1.3);e=sink(s,0,0,0,**k);s.area((-.9,1.2,.8),(0,0,0),15,.6,(1,.95,.88));s.area((1.1,.9,.6),(0,0,0),6,.5,(.9,.95,1));s.area((0,.8,-.5),(0,-.05,.0),7,.5,(.92,.97,1));return e
def handunder(s,n,sd,at,d,palm,sh,kind='flat',palmk=.72,**k):
    p=grown(s,n,**k);p.stand((0,0,0),180);S_=A(sh,float);p.root=p.root+S_-p.at('upperarm01.'+sd);p.go();p.hand(sd,at,d,palm,None,kind,palmk=palmk);p.go();return p
@pic('water@burns',sub=2)
def _(s,L):
    s.cam((.42,.42,.50),(.0,.06,-.01),46);e=tapscene(s,to=.03);p=handunder(s,'tom','L',(.0,.012,.01),A([.96,-.06,-.12]),A([0,-1,.1]),(-.42,.22,.24));c=A([.0,0,.0]);c[1]=p.top_at(0,.0,.02);patch(s,p,c+A([-.012,0,.008]),.020,'#c8463c',strength=.75);stream(s,e-A([0,.014,0]),c[1]);splash(s,c,R=.022,n=36);p.dress(floor=None);L.tag((152,20),'20 minutes',13)
@pic('ring@burns',sub=2)
def _(s,L):
    s.cam((.10,.36,.52),(.06,.05,.0),50);bench(s);v,el,wr=fore(s,'tom',-.26,.040,palm=(0,-1,0));f=v.at('finger4-2.R');f2=v.at('finger4-3.R');d=nrm(f2-f);gold=flat('#d9a53a',.16,metal=1);X,U,N=frame(d);t=np.linspace(0,2*np.pi,49);c=f+(f2-f)*.55;tube(s,[c+(X*math.cos(q)+U*math.sin(q))*.0098 for q in t],.0017,gold);patch(s,v,A([-.02,v.top_at(-.02,.02,.02),.0]),.030,'#c8463c',strength=.7)
    a=across(s,'dee',.20,-.42,.42,20);touch(a,'R',c+A([.006,.010,-.002]),nrm(A([-.30,-.80,.50])),nrm(A([-.92,.1,-.25])));a.go();v.dress(floor=None);a.dress(floor=None);L.arrow(c+A([.015,.0,.05]),c+A([.085,.0,.05]))
@pic('warm@burns')
def _(s,L):
    s.cam((.10,1.0,1.45),(.08,.68,-.45),40);living(s,1,win=1.35,sofa=False,tab=False,plant=False,pic=False);s.model('Sofa_01',(0,0,-.80),0);c=child(s,face=('worry',),skin='#c98d63',hc='#2b1c14',h=.98,age=.075).sit((-.02,.44,-.55),8,lean=-10,head=(0,6,0));h=grown(s,'dee',face=('smile','down')).sit((.42,.44,-.62),-22,lean=4,head=(-26,12,0));h.hand('R',c.lm('shL')+A([.02,.03,-.02]),None,A([-.6,-.6,.2]),None,'flat');h.go();c.dress(floor=None);h.dress(floor=None);cocoon(s,c,blankmat('#c8a05a'),bot=-4.5)
def filmsheet(s,v,c,f):
    """cling film laid over the arm: held up at the back edge, resting on the skin, hanging at the front"""
    X=np.linspace(c[0]-.105,c[0]+.105,64);Z=np.linspace(c[2]-.072,c[2]+.070,54);Y=np.zeros((len(Z),len(X)));P=v.P[:NB]
    for a,z in enumerate(Z):
        for b,x in enumerate(X): q=ray(v,x,z);Y[a,b]=q[1] if q is not None and q[1]<c[1]+.03 else .002
    Y=ndi.gaussian_filter(np.maximum(Y,ndi.gaussian_filter(Y,3.0)*1.0),1.2);bk=np.clip((c[2]-.030-Z)/.042,0,1)[:,None];Y=np.maximum(Y,(c[1]+.012)*bk+Y*(1-bk))+.0022;u_=mv('up');Y=np.maximum(Y,(c[1]+u_*(.75+.45*np.clip((c[2]+.03-Z)/.08,-.6,1)))[:,None]) if u_>0 else Y;rs=np.random.RandomState(2);w=ndi.gaussian_filter(rs.normal(size=Y.shape),(1.2,4))*.006+ndi.gaussian_filter(rs.normal(size=Y.shape),(5,1.1))*.004;Y=Y+np.abs(w);XX,ZZ=np.meshgrid(X,Z);i=np.arange(XX.size).reshape(XX.shape);s.mesh(np.stack([XX,Y,ZZ],-1).reshape(-1,3),np.stack([q.ravel() for q in(i[1:,:-1],i[1:,1:],i[:-1,1:],i[:-1,:-1])],1),f,sub=1)
@pic('film@burns',sub=2)
def _(s,L):
    s.cam((.12,.42,.66),(-.02,.05,.0),44);bench(s);v,el,wr=fore(s,'tom',-.32,.045);c=(el+wr)/2+A([.03,0,0]);c[1]=v.top_at(c[0],c[2],.03);patch(s,v,c,.032,'#c8463c',strength=.8);f=filmmat(.16,'#f4fbff');filmsheet(s,v,c,f);a=across(s,'dee',.02,-.46,.42,20)
    for sd,q in(('L',1),('R',-1)): touch(a,sd,c+A([q*.085,.012+mv('up')*1.15,-.060]),nrm(A([-q*.25,-.45,.9])),nrm(A([-q*.3,-1,0])),move=sd=='L')
    a.go();v.dress(floor=None);a.dress(floor=None);roll(s,(.20,.026,-.30),(.46,.026,-.20),.026,flat('#dfeaf0',.06,coat=1,trans=.25))
# ---- a knock to the head
@pic('wake@head','wake@ill','wake@off-infect')
def _(s,L):
    s.cam((.62,.98,1.45),(-.04,.66,-.35),40);living(s,2,win=1.5,sofa=False,tab=False,plant=False,pic=False);s.model('sofa_02',(-.05,0,-.85),0);c=child(s,face=('worry',),h=1.0,age=.08).sit((-.12,.42,-.60),18,lean=-6,head=(8,4,0));h=grown(s,'amir',face=('talk','worry')).kneel((.52,0,-.12),-68,lean=8,head=(0,14,0),up=.72);h.hand('R',c.lm('outL')+A([.02,.02,.02]),None,None,None,'flat');h.go();c.dress(floor=None);h.dress();L.say((52,22),'What’s my name?',h.lm('mouth')+A([-.04,.0,0]),12)
@pic('hug@head','sitby@sk-kids','hugk@sk-kids')
def _(s,L):
    s.cam((-.42,1.02,1.15),(-.03,.76,-.50),42);living(s,2,win=1.5,sofa=False,tab=False,plant=False,pic=False);s.model('sofa_02',(0,0,-.85),0);h=grown(s,'amir',face=('down','smile')).sit((.17,.42,-.66),-10,lean=-3,head=(-26,16,0));c=child(s,face=('worry',),h=1.0,age=.08).sit((-.15,.42,-.44),8,lean=-2,head=(18,6,-12));h.hand('R',(c.at('upperarm01.R')+c.at('lowerarm01.R'))/2+A([-.045,.0,.0]),A([-.25,-.2,.95]),A([1,0,.1]),A([-.2,-.9,-1.2]),'flat');h.hand('L',c.lm('outL')+A([.06,-.10,.10]),None,None,None,'relax');h.go();c.dress(floor=None);h.dress(floor=None)
@pic('cold@head',sub=2)
def _(s,L):
    s.cam((.30,.98,.42),(-.03,.90,-.42),46);living(s,2,win=1.5,sofa=False,tab=False,plant=False,pic=False);s.model('sofa_02',(0,0,-.85),0);c=child(s,face=('worry',),h=1.0,age=.08).sit((-.05,.42,-.58),16,lean=-6,head=(0,4,0));t=c.head_at(A([.55,8.05,.95]));n=nrm(t-c.at('head',True)*.5-c.at('head')*.5);n=nrm(A([.45,.35,.75]));w=scanned('terry_cloth',.12,tint='#7fa6bf',vec='Object');ball(s,t+n*.024,.060,w,(1.05,.80,.62),20)
    h=grown(s,'amir').kneel((.36,0,-.10),-60,lean=0,up=.8);h.hand('R',t+n*.058+A([.022,0,0]),nrm(A([-.6,.55,-.3])),-n,None,'hold',palmk=.72);h.go();c.dress(floor=None);h.dress(headless=True);L.tag((52,126),'Wrap it first',12)
@pic('sitby@head')
def _(s,L):
    s.cam((.35,1.20,1.15),(.02,.72,-.75),38);living(s,2,win=1.25,sofa=False,tab=False,plant=False,pic=False,night=True,fill=2.6);bed(s,(-.05,0,-.60),1.75,.90,.46);c=child(s,face=('closed',),h=1.0,age=.08).lie((-.78,0,-.60),0,-6,floor=.460,drop=True,hd=.112);pillow(s,(-.72,.455,-.60),(.42,.62),.13,'#e9e4d8');c.dress(floor=None,shoes=False,hide=feet());blanket(s,[undersheet(c,.475)],(.18,.80,-.58),(1.25,1.15),'#7f97ab',0,floor=.475);s.model('ClassicNightstand_01',(-1.22,0,-1.45),0);t=s.dims('ClassicNightstand_01');lampp(s,(-1.20,t[2],-1.50));h=grown(s,'amir',face=('smile','down')).sit((.18,.46,-1.32),-12,lean=14,head=(-22,14,0));h.hand('R',c.lm('shL')+A([.10,.06,-.02]),None,-UPV,None,'relax');h.go();h.dress(floor=None);L.tag((160,124),'24 hours',12)
# ---- a fit
def timer(s,t,sub,at=(-.02,.012,.02)): phone(s,at,(.0,.98,.18),(.10,.18,-1),screen=art('tm'+t.replace(':','').replace(' ',''),360,740,scr_time(t,sub)))
@pic('fitc@fit')
def _(s,L):
    s.cam((.04,.27,.36),(.0,.012,.0),44,dof=(.0,.02,.05),fstop=4);studio(s,'#b8ab97','WoodFloor040',back=-.9);timer(s,'0:00','Start timing');s.box((.0,.007,-.055),(.05,.014,.012),flat('#22282c'));mug(s,(-.27,0,-.20),'#4f7f8a',150);s.model('alarm_clock_01',(.26,0,-.24),-20,size=.13)
@pic('fitend@fit')
def _(s,L):
    s.cam((.04,.27,.36),(.0,.012,.0),44,dof=(.0,.02,.05),fstop=4);studio(s,'#b8ab97','WoodFloor040',back=-.9);timer(s,'2:00','Stopped',(-.10,.012,.02));s.box((-.08,.007,-.055),(.05,.014,.012),flat('#22282c'));paper(s,(.12,.002,.03),.17,.22,-8,['Fit started 2:14 pm','Stopped 2:16 pm','2 minutes'],'fitnote');s.model('alarm_clock_01',(.26,0,-.26),-20,size=.13);L.tag((158,22),'Write it down',11.5)
def paper(s,at,w,h,yaw,lines,name,title=None,fs=30,hand=True,bg='#fbf8ef'):
    def f(d,q,I):
        d.rectangle([0,0,I.width,I.height],fill=bg);y=60
        for i in range(12): d.line([(24*q,(92+i*46)*q),(I.width-24*q,(92+i*46)*q)],fill='#cfd9e2',width=2*q)
        if title: ctext(d,30,y,title,fs+10,'#17324a',q,'lm');y+=60
        for t in lines: ctext(d,30,y+14,t,fs,'#22344a',q,'lm');y+=46
    W=360;H=int(360*h/w);return slab(s,at,(0,1,0),RY(yaw)@A([0,0,-1.]),w,h,.0012,flat(bg,.7),r=.003,facemat=picmat(art(name,W,H,f),.7),inset=0)
@pic('clear@fit')
def _(s,L):
    s.cam((.15,1.36,2.75),(.05,.56,-.1),36);living(s,3,sofax=-1.5,win=1.2);v=grown(s,'max',face='closed').lie((-1.05,0,.0),4,0);h=grown(s,'mei',face=('worry',)).stand((1.10,0,-.30),-70,lean=24,head=(0,4,0),step=.4);s.model('side_table_tall_01',(.70,0,-.10),10);t=s.dims('side_table_tall_01');h.hand('R',A([.72,t[2]-.02,.06]),A([-.8,-.2,.4]),A([-.3,-.3,-1]),None,'hold');h.hand('L',A([.72,t[2]-.02,-.28]),A([-.8,-.2,-.4]),A([-.3,-.3,1]),None,'hold');h.go()
    v.dress();h.dress()
@pic('cushion@fit',sub=2)
def _(s,L):
    s.cam((.20,.72,1.20),(-.42,.20,-.02),40);living(s,3,sofax=-1.7,win=1.3);v=grown(s,'max',face='closed').lie((-.70,0,.0),0,-4,hd=.075);h=grown(s,'mei',face=('down','focus'));cushion(s,(-.66,-.02,.0),90,.40);q=v.head_at(A([0,7.4,-.4]));kneelto(h,(-1.05,0,-.30),50,{'R':q+A([0,.0,.12]),'L':q+A([.02,.0,-.12])},(0,12,0),40);h.hand('R',q+A([-.02,.02,.11]),A([.9,-.1,.1]),A([0,.3,-1]),None,'flat');h.hand('L',q+A([-.02,.02,-.11]),A([.9,-.1,.1]),A([0,.3,1]),None,'flat');h.go();v.dress();h.dress()
@pic('runit@fit')
def _(s,L):
    s.cam((.10,1.15,2.35),(-.15,.42,-.1),36);living(s,3,sofax=-1.5,win=1.2);v=grown(s,'max',face='closed').lie((-1.0,.0,.12),0,-4,hd=.070);h=grown(s,'mei',face=('worry',)).kneel((-.25,0,-.62),-14,lean=2,head=(-10,18,0),up=.72);[h.hand(q,h.at('upperleg01.'+q)+A([0,.07,.30]),None,-UPV,None,'relax') for q in 'LR'];h.go();v.hand('L',v.lm('chest')+A([.05,.10,.0]),A([-.5,.7,0]),None,None,'fist');v.hand('R',v.lm('shR')+A([.18,.05,.22]),A([-.3,.5,.4]),None,None,'fist');v.go();v.dress();h.dress();cushion(s,(-.95,-.03,.12),90,.38);L.tag((146,18),'Don’t hold them down',10.5)
# ---- an ill child
def tuck(s,c,col='#7f97ab',at=(.18,.80,-.58),size=(1.25,1.15),floor=.475): return blanket(s,c,at,size,col,0,floor=floor)
def inbed(s,face=('closed',),L=1.75,z=-.60,x=-.78,tilt=10,h=1.0,who=None,floor=.460,pc='#e9e4d8',bc=None,**k):
    bed(s,(-.05,0,z),L,.90,.46,**({'c':bc} if bc else {}));p=child(s,face=face,h=h,age=.08,**k) if who is None else grown(s,who,face=face,**k);p.lie((x,0,z),0,-tilt*.6,floor=floor,drop=True,hd=.112);pillow(s,(x+.06,.455,z),(.42,.62),.13,pc);return p
@pic('thermo@ill',sub=2)
def _(s,L):
    s.cam((-.12,1.10,.16),(-.46,.66,-.58),46);living(s,1,win=1.25,sofa=False,tab=False,plant=False,pic=False);c=inbed(s,(('worry',.6),('down',.5)),flush=.5);h=grown(s,'dee',face=('down',)).kneel((-.10,0,-1.06),-6,up=.80,lean=18);a=c.at('upperarm01.R')+A([.050,-.004,-.022]);u=nrm(A([-.80,-.56,-.10]));n=nrm(A([-.25,.52,.80]));t=a-u*.090;thermo(s,t,n,u,'38.4',1.35);h.hand('R',c.at('lowerarm01.R')+A([.055,.035,.0]),nrm(A([-.25,-.25,.95])),nrm(A([-.05,-1,-.25])),None,'relax');h.go();c.dress(floor=None);tuck(s,c,at=(.27,.80,-.58));h.dress(floor=None);L.tag((150,20),'38° or more',12.5)
@pic('colour@ill','colour@lg-nurse',sub=1)
def _(s,L):
    s.cam((-.28,1.10,.12),(-.52,.60,-.58),46);living(s,1,win=1.25,sofa=False,tab=False,plant=False,pic=False);c=inbed(s,(('worry',.6),('down',.9)),blue=.25);c.dress(floor=None);tuck(s,c,'#a8b7a0')
def glass(s,at,n,r=.034,h=.10):
    X,U,N=frame(n);o=len(s.S.collection.objects);lathe_to(s,[(0,0),(r*.92,0),(r,.006),(r*1.10,h),(r*1.10-.0016,h),(r-.0022,.010),(0,.009)],at,N,flat('#eef7fa',.02,trans=1.,ior=1.45))
def lathe_to(s,prof,at,n,m,seg=72):
    X,U,N=frame(n);prof=crisp(prof);a=np.linspace(0,2*np.pi,seg,endpoint=False);V=np.concatenate([[A(at)+(X*math.cos(q)+U*math.sin(q))*r+N*h for q in a] for r,h in prof]);i=np.arange(seg);return s.mesh(V,np.concatenate([np.stack([k*seg+i,k*seg+(i+1)%seg,(k+1)*seg+(i+1)%seg,(k+1)*seg+i],1) for k in range(len(prof)-1)]),m)
@pic('glass@ill',sub=2)
def _(s,L):
    s.cam((.16,.38,.56),(-.02,.075,-.01),46);bench(s);v,el,wr=fore(s,'tom',-.27,.045,palm=(0,1,0));c=(el+wr)/2+A([-.03,0,0]);c[1]=v.top_at(c[0],c[2],.03);rash(s,v,c+A([.03,0,0]),.085,95,.0021,'#8e2430',seed=4);g=c+A([.030,.004,0]);glass(s,g,nrm(A([.05,1,.12])));a=across(s,'mei',.16,-.40,.42,20);a.hand('R',g+A([.040,.072,-.004]),nrm(A([-.15,-.05,.95])),nrm(A([-1,-.05,0])),None,'grip',palmk=.80);a.go();v.dress(floor=None);a.dress(floor=None);L.tag((152,122),'Does it fade?',12)
@pic('cup@ill','cup@lg-nurse','cup@heat','cup@off-dehyd')
def _(s,L):
    s.cam((.12,.26,.50),(.0,.075,.0),50,dof=(0,.07,.03),fstop=2.8);studio(s,'#a9b7bd','WoodFloor040',back=-.9);window(s,-.5,.62,-1.46,.9,1.0,'garden_nook',200,'#d8cfbd',strength=1.3);tumbler(s,(-.02,0,.03),.72);lathe(s,[(0,0),(.055,0),(.062,.02),(.062,.15),(.040,.19),(.044,.215),(.041,.215),(.037,.19),(.058,.148),(.058,.022),(0,.006)],(.16,0,-.13),flat('#eef7fa',.03,trans=1.));lathe(s,[(0,.007),(.0575,.022),(.0575,.125),(0,.125)],(.16,0,-.13),flat('#eaf6fb',.02,trans=1.,ior=1.33));spoon(s,(-.13,0,.08),65,.13);L.tag((150,18),'Little and often',12)
# ---- a severe allergic reaction
def thigh(s,n='ann',yaw=0,x=0,z=-.38,**k):
    s.model('dining_chair_02',(x,0,z-.06),yaw);return grown(s,n,face=('worry','down'),**k).sit((x,.46,z),yaw,lean=4,head=(0,16,0),apart=.10)
@pic('pen@allergy',sub=2)
def _(s,L):
    s.cam((.70,.74,.66),(.14,.54,-.06),50);living(s,4,sofax=-1.6,win=1.2);v=thigh(s,'ann',0,gm='tee');k_=v.at('lowerleg01.L');hp=v.at('upperleg01.L');t=hp+(k_-hp)*.52;P=v.P[:NB];q=P[(np.linalg.norm(P-t,axis=1)<.13)];d=nrm(A([.80,.60,.10]));t=q[np.argmax((q-t)@d-np.linalg.norm(np.cross(q-t,d),axis=1)*3)]+d*(.013+mv('away'));pen(s,t,-d,1.12);v.hand('L',t+d*.100+A([.0,-.0,.034]),nrm(np.cross(d,A([0,0,1.]))*-1),A([0,.0,-1]),A([.8,-.2,-.6]),'grip',((58,60,62,64),0,(26,20,30)),.60);v.go();v.dress();L.tag((150,122),'Outer thigh',12.5);L.ring(t,13)
@pic('legsup@allergy','legsup@heat','legsup@hypo') 
def _(s,L):
    s.cam((.10,1.12,2.25),(-.08,.36,-.05),36);living(s,4,sofax=-1.4,win=1.35);v=grown(s,'ann',face=('worry','down')).lie((-1.02,0,.12),0,6,legs_up=.22);a=(v.at('foot.L')+v.at('foot.R')+v.at('lowerleg01.L')+v.at('lowerleg01.R'))/4;y=v.P[:NB][np.abs(v.P[:NB,0]-a[0])<.05][:,1].min()+.01;[pillow(s,(a[0]+.03,y/2*i*.92,.12),(.50,.56),y/2*1.10,c,8*i) for i,c in enumerate(('#546b78','#c9b48a'))];h=grown(s,'joy',face=('worry','talk'));kneelto(h,(-.62,0,-.38),6,{'R':v.lm('shL')+A([.02,.06,-.02]),'L':v.lm('chest')+A([.16,.10,-.05])},(-6,14,0));h.hand('R',v.lm('shL')+A([.02,.045,-.02]),None,-UPV,None,'flat');h.hand('L',v.at('wrist.L')+A([-.04,.05,-.01]),None,-UPV,None,'hold');h.go();v.dress();h.dress()
@pic('bee@allergy','sting@tick',sub=2)
def _(s,L):
    s.cam((.10,.30,.40),(-.005,.055,.0),50);bench(s);v,el,wr=fore(s,'ann',-.27,.045,palm=(0,-1,0),top_=None) if 0 else fore(s,'tom',-.27,.045,palm=(0,-1,0));c=(el+wr)/2+A([.03,0,0]);c[1]=v.top_at(c[0],c[2],.02);patch(s,v,c,.017,'#c8463c',strength=.55,rough=.5,coat=.1);ball(s,c+A([0,.0012,0]),.0016,flat('#3a2418',.4),(1.2,1,1));tube(s,[c+A([.0,.001,0]),c+A([-.004,.004,.001])],np.array([.0006,.0003]),flat('#3a2418',.4),8)
    n=nrm(A([-.75,.62,.0]));d=c+A([.020,.018,.0]);slab(s,d+A([.016,.016,0]),n,nrm(A([.62,.75,0])),.054,.0856,.0008,flat('#2a6fa0',.35,coat=.3),r=.0032);a=across(s,'mei',.20,-.42,.40,18);touch(a,'R',d+A([.040,.046,.0]),nrm(A([-.72,-.42,.42])),nrm(A([-.45,-.75,-.3])));a.go();v.dress(floor=None);a.dress(floor=None);L.arrow(c+A([.045,.004,.05]),c+A([-.045,.002,.05]))
@pic('pen2@allergy')
def _(s,L):
    s.cam((.03,.34,.36),(.0,.005,.0),46);studio(s,'#a9b7bd','WoodFloor051',back=-.9);pen(s,(-.12,.014,.045),(-1,0,.10),1.15,False);pen(s,(-.12,.014,-.045),(-1,0,-.05),1.15,True);phone(s,(.13,.012,.0),(.0,1,.05),(.12,.05,-1),screen=art('tm500',360,740,scr_time('5:00','No better?')));s.box((.13,.004,-.06),(.05,.008,.012),flat('#22282c'));L.tag((58,24),'Second injector',11);L.tag((58,118),'First, used',11)
# ---- poisons
@pic('takea@poison','one@sk-kids')
def _(s,L):
    s.cam((.30,.82,1.55),(-.02,.46,.0),40);living(s,0,sofax=-1.5,win=1.2);c=child(s,face=(('open',.5),),skin='#d9a074',hc='#2b1c14',h=.84,age=.05).stand((-.26,0,.0),58,lean=2,head=(6,2,0));h=grown(s,'mei',face=('worry','talk')).kneel((.42,0,-.06),-76,lean=6,head=(0,12,0),up=.62);b=A([.09,.50,.13]);bring(h,{'R':b+A([.09,.02,-.03])},.95,.3);h.hand('R',b+A([.006,.02,-.030]),nrm(A([-.62,.05,.78])),nrm(A([-.80,0,-.60])),None,'hold',palmk=.8);h.rest_arm('L');h.go();s.model('bleach_bottle' if 'bleach_bottle' in IDX else 'plastic_bottle_gallon',(.055,.40,.13),200,size=.26);c.hand('R',A([.015,.47,.17]),nrm(A([.9,.05,-.1])),A([0,.3,-1]),None,'open');c.hand('L',A([.015,.47,.085]),nrm(A([.9,.05,.1])),A([0,.3,1]),None,'open');c.go();c.dress();h.dress();L.arrow((118,40),(150,34))
@pic('packet@poison')
def _(s,L):
    s.cam((.05,.42,.52),(.0,.055,-.02),44);studio(s,'#b8ab97','WoodFloor051',back=-.9);s.model(CLEAN,(-.15,0,-.09),25,size=.25);pillbox(s,(.05,0,-.02),-18);blister(s,(.02,.002,.10),24);paper(s,(.19,.002,.08),.13,.17,-10,['What?','When?','How much?'],'poisnote',fs=34);lathe(s,[(0,0),(.010,0),(.010,.0025),(0,.0025)],(-.06,0,.13),flat('#cfd4d6',.18,metal=1));lathe(s,[(0,0),(.0079,0),(.0079,.0021),(0,.0021)],(-.10,0,.12),flat('#cfd4d6',.18,metal=1))
def pillbox(s,at,yaw,w=.105,h=.055,d=.022,txt='Tablets',c='#2f7f86',nm='box'):
    def f(q,k,I): q.rectangle([0,0,I.width,I.height],fill='#f7f7f3');q.rectangle([0,0,I.width,66*k],fill=c);q.rectangle([0,190*k,I.width,I.height],fill=c);ctext(q,24,128,txt,52,'#17324a',k,'lm')
    R=RY(yaw);slab(s,A(at)+A([0,h/2,0]),R@A([0,0,1.]),(0,1,0),w,h,d,flat('#f7f7f3',.45),r=.001,facemat=picmat(art('pb'+txt.replace(' ','')+c[1:],440,230,f),.4),bevel=.0006)
def blister(s,at,yaw,n=(5,2)):
    R=RY(yaw);slab(s,A(at)+A([0,.001,0]),(0,1,0),R@A([0,0,-1.]),.095,.042,.0006,flat('#c9cdd0',.28,metal=1),r=.004)
    for i in range(n[0]):
        for j in range(n[1]): ball(s,A(at)+R@A([(i-(n[0]-1)/2)*.0175,.0015,(j-(n[1]-1)/2)*.019]),.0062,flat('#f4f6f7',.12,coat=.6),(1,.6,1),14)
CLEAN=next(k for k in IDX if 'bleach' in k or 'cleaner' in k)
def soapy(s,h,n=70,R=.035,seed=0):
    rs=np.random.RandomState(seed);w=flat('#ffffff',.15,coat=1.,trans=.55,ior=1.1)
    for _ in range(n): ball(s,A(h)+rs.normal(size=3)*A([R,R*.45,R*.6]),rs.uniform(.0007,.0030),w,n=7)
def bothhands(s,n,c,sh=(0,.24,.30),kind='flat',spread=.40,**k):
    """somebody standing at the sink, rubbing their hands together; we look over their shoulder from the side"""
    p=grown(s,n,**k);p.stand((0,0,0),180);m=(p.at('upperarm01.L')+p.at('upperarm01.R'))/2;p.root=p.root+A(sh)-m;p.go();c=A(c,float)
    p.hand('R',c+A([.004,.014,0]),nrm(A([-.62,-.05,-.72])),nrm(A([-.15,-1,.1])),None,'flat',palmk=.70);p.hand('L',c+A([-.004,-.014,0]),nrm(A([.62,.02,-.72])),nrm(A([.15,1,.1])),None,'flat',palmk=.70);p.go();return p
@pic('wash@poison','wash@off-wound','wash@off-dehyd','soap@sk-flood','soap@sk-toilet',sub=2)
def _(s,L):
    s.cam((.52,.34,.08),(.0,.0,.0),46);e=tapscene(s,to=.0);p=bothhands(s,'dee',(.0,-.03,.02));c=A([0,-.0,.015]);foam(s,c+A([.0,.004,.012]),(.030,.012,.022));foam(s,c+A([.035,-.006,-.022]),(.014,.007,.012),50,1);splash(s,c+A([0,.01,-.01]),R=.02,n=20);lathe(s,[(0,0),(.034,0),(.036,.006),(.036,.105),(.014,.125),(.014,.140),(0,.140)],(.34,0,-.27),flat('#5fa38a',.12,trans=.55));tube(s,[A([.34,.14,-.27]),A([.34,.172,-.27]),A([.315,.176,-.262]),A([.295,.170,-.255])],.0045,flat('#eef0ee',.3));p.dress(floor=None,headless=True)
