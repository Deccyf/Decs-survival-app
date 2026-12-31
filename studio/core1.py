from acts import *
def lay(s,n='tom',tilt=8,face='closed',x=-.95,z=.1,**k): return grown(s,n,face=face,**k).lie((x,0,z),0,tilt)
def pov(s,n,scr,L,txt,bg=None,v=0,screen=None,cam=None):
    """looking down at the phone in your own hand"""
    p=grown(s,n).stand((0,0,0),0);c=A([-.02,1.18,.36]);nn=nrm(A([.05,.62,-.52]));up=nrm(A([.0,.60,.70]));phone(s,c,nn,up,screen);R,U,N=frame(nn,up)
    p.hand('L',c-N*.020-U*.012+R*.004,nrm(U*.62+R*.78),N,A([.8,-.6,-.2]),'hold',(((2,26,30),(2,28,32),(3,30,34),(5,32,36)),2,(6,30,16)),.74);return p,c,N,U,R
@pic('twohands@adult-cpr','twohands@drown')
def _(s,L):
    s.cam((.30,1.30,2.15),(-.20,.40,-.05),36);living(s,0,sofax=-1.25);v=lay(s);h=grown(s,'dee',face=('down','focus'));cpr(h,v);v.dress();h.dress();c=v.sternum();L.arrow(c+A([.36,.34,0]),c+A([.36,.08,0]));L.tag(c+A([.70,.21,0]),'5 to 6 cm',10)
@pic('tap@adult-cpr')
def _(s,L):
    s.cam((-.15,1.05,1.75),(-.55,.36,-.05),36);living(s,0,sofax=-1.6);v=lay(s,tilt=0);h=grown(s,'dee',face=('talk','worry'));tapsh(h,v);v.dress();h.dress();L.say((150,24),'Hello?',h.lm('mouth')+A([.06,0,0]),14)
@pic('listen@adult-cpr','listen@check','listen@drown',sub=2)
def _(s,L):
    s.cam((.62,.62,1.12),(-.50,.24,-.02),40);living(s,0,sofax=-1.6);v=lay(s,tilt=20);h=grown(s,'dee',face=('focus',));listen(h,v);v.dress();h.dress();L.tag((160,20),'10 seconds',12)
@pic('bchild@adult-cpr',sub=2)
def _(s,L):
    s.cam((.62,.62,1.12),(-.50,.24,-.02),40);living(s,0,sofax=-1.6);v=lay(s,tilt=22);h=grown(s,'dee',face=('closed',));breath(h,v);v.dress();h.dress();c=v.sternum();L.arrow(c+A([.10,.06,0]),c+A([.10,.22,0]))
@pic('swap@adult-cpr')
def _(s,L):
    s.cam((.25,1.45,2.55),(-.05,.55,-.1),36);living(s,0,sofax=-1.25);v=lay(s);h=grown(s,'dee',face=('down','focus'));cpr(h,v);k=grown(s,'mei',face=('focus',)).kneel((.10,0,-.32),-25,lean=10,head=(-20,22,0),up=.95);[k.hand(q,k.at('upperleg01.'+q)+A([-.05,.12,.26]),None,-UPV,None,'relax') for q in 'LR'];k.go();v.dress();h.dress();k.dress();L.tag((152,18),'Every 2 minutes',10.5)
@pic('aed@adult-cpr','aed@heart')
def _(s,L):
    s.cam((-.42,1.42,1.40),(-.26,.18,.06),37);living(s,0,sofax=-1.9);v=grown(s,'tom',face='closed',top=None,gm='tee').lie((.30,0,-.08),180,8);h=grown(s,'dee',face=('down','focus'));aed(s,(.02,.095,.46),(.0,1,.45),(.0,.45,-1));up=nrm(v.R[BI['spine01']]@A([0,0,1.]))
    r=v.lm(int(np.argmin(((V0[:NB]-A([-.85,4.95,1.2]))**2).sum(1))));l=v.lm(int(np.argmin(((V0[:NB]-A([1.32,3.7,.75]))**2).sum(1))));pad(s,v,r+UPV*.004,nrm(up+A([.1,0,-.2])),(1,0,0));pad(s,v,l+UPV*.002,nrm(up*.8+A([0,0,.75])),(1,0,0));m=flat('#e9e7e0',.5)
    tube(s,curve([r+UPV*.012,r+A([.06,.05,.12]),A([.16,.12,.16]),A([.17,.015,.32]),A([.09,.05,.40]),A([.06,.09,.41])],50),.0024,m,8);tube(s,curve([l+up*.006+A([0,.0,.010]),l+A([.03,.03,.06]),A([-.13,.012,.30]),A([-.08,.02,.38]),A([-.02,.09,.40])],50),.0024,m,8)
    h.kneel((-.22,0,-.56),0,lean=14,head=(0,20,0),up=.9);h.hand('L',A([.10,.64,-.26]),A([.25,.55,.8]),A([.1,-.35,.9]),None,'open');h.hand('R',A([-.50,.64,-.26]),A([-.25,.55,.8]),A([-.1,-.35,.9]),None,'open');h.go();v.dress();h.dress();g=A([-.02,.14,.485]);L.tag((40,112),'Switch it on',11);L.arrow((66,112),s.px(g))
@pic('phone@adult-cpr','phone@check','phone@bleed','phone@allergy','phone@heart','phone@drown','phone@eye','phone@sk-flood','phone@child-choke')
def _(s,L):
    s.cam((.10,.42,.66),(-.01,.03,.08),42,dof=(.0,.03,.20),fstop=3.2);living(s,0,sofax=-1.6);v=grown(s,'tom',face='closed').lie((-.75,0,-.42),0,8);h=grown(s,'dee',face=('down','focus'));cpr(h,v);phone(s,(.0,.012,.20),(.0,.995,.10),(-.12,.10,-1));s.box((.0,.006,.115),(.05,.012,.012),flat('#22282c'));v.dress();h.dress()
@pic('phone@poison','phone@stroke','phone@asthma','phone@hypo','phone@heat','phone@gas','phone@sk-signal','phone@sk-mush','phone@sk-fire','phone@baby-choke')
def _(s,L):
    s.cam((.05,.30,.50),(.0,.045,.0),44,dof=(.0,.02,.05),fstop=2.8);studio(s,'#b8ab97','WoodFloor040',back=-.9);phone(s,(.0,.012,.03),(.0,.98,.18),(.10,.18,-1));s.box((.02,.007,-.045),(.05,.014,.012),flat('#22282c'));mug(s,(-.27,0,-.20),'#4f7f8a',150);s.model('office_notepads',(.27,0,-.22),20,size=.24)
@pic('side@check','side@drown','side@fit','side@poison','side@hypo')
def _(s,L):
    s.cam((-.35,1.15,2.45),(-.16,.42,-.05),36);living(s,2,sofax=-1.3,win=1.6);v=grown(s,'ann',face='closed');recover(v,(-.95,0,.15));h=grown(s,'amir',face=('down',));u='L' if v.lm('shL')[1]>v.lm('shR')[1] else 'R';kneelto(h,(-.10,0,-.34),-6,{'R':v.lm('sh'+u)+A([.05,.05,-.04]),'L':v.lm('out'+u)+A([-.02,.05,-.02])},(-10,14,0));h.hand('R',v.lm('sh'+u)+A([.05,.035,-.04]),None,-UPV,None,'flat');h.hand('L',v.lm('out'+u)+A([-.02,.035,-.02]),None,-UPV,None,'flat');h.go();v.dress();h.dress()
@pic('look@check')
def _(s,L):
    s.cam((.35,1.35,3.1),(-.1,.72,-.2),36);living(s,4,sofa=False,win=-1.5,tab=False,pic=False);v=grown(s,'eve',face='closed').lie((-.1,0,-.35),8,0);h=grown(s,'joy',face=('worry',)).stand((-1.0,0,.55),62,lean=8,head=(0,14,0),step=.5);h.hand('R',h.at('upperarm01.R')+A([.36,-.12,.10]),A([1,.1,.1]),A([.2,-1,0]),None,'open');h.go();v.dress();h.dress()
@pic('tap@check','tap@child-cpr') if 0 else (lambda f:f)
def _(s,L): pass
@pic('airway@check',sub=2)
def _(s,L):
    s.cam((-.45,.52,.88),(-.70,.17,.06),44);living(s,0,sofax=-1.9);v=lay(s,'max',tilt=mv('tilt',26),face=('closed',('talk',.6)));h=grown(s,'dee',face=('down','focus'));b=v.lm('brow');c=v.lm('chin');kneelto(h,(-.98,0,-.24),34,{'R':b,'L':c},(0,8,0),50);h.hand('R',b+A([-.015,.014,.0]),A([.25,-.12,.95]),-UPV,A([-.8,.1,-.3]),'flat',palmk=.6);h.hand('L',c+A([.030,.0,-.015]),A([-.85,.10,.45]),A([-.5,.5,0]),A([.7,-.6,-.3]),'two',palmk=1.05);h.go();v.dress();h.dress();L.arrow(c+A([.07,.05,.05]),c+A([-.0,.16,.05]))
@pic('listenlie@check','listenlie@bleed','listenlie@allergy','listenlie@gas','listenlie@shock','listenlie@off-cold')
def _(s,L):
    s.cam((.20,1.05,1.95),(-.42,.36,-.05),36);living(s,3,sofax=-1.7,win=1.1);v=grown(s,'eve',face='closed').lie((-.95,0,.12),0,14);h=grown(s,'amir',face=('focus',));listen(h,v,gap=.07);v.dress();h.dress()
# ---- a child
def kid(s,face='closed',x=-.55,tilt=0,**k): return child(s,face=face,**k).lie((x,0,.1),0,tilt)
@pic('tap@child-cpr')
def _(s,L):
    s.cam((.0,.95,1.45),(-.22,.30,-.05),36);living(s,1,sofax=-1.5);v=kid(s);h=grown(s,'mei',face=('talk','worry'));tapsh(h,v,dist=.20,side=-.06);v.dress();h.dress();L.say((152,24),'Hello?',h.lm('mouth')+A([.05,0,0]),14)
@pic('airc@child-cpr',sub=2)
def _(s,L):
    s.cam((-.12,.46,.78),(-.36,.12,.05),44);living(s,1,sofax=-1.7);v=kid(s,tilt=mv('tilt',4));h=grown(s,'mei',face=('down','focus'));b=v.lm('brow');c=v.lm('chin');kneelto(h,(-.60,0,-.24),34,{'R':b,'L':c},(0,8,0),50);h.hand('R',b+A([-.01,.012,.0]),A([.25,-.12,.95]),-UPV,A([-.8,.1,-.3]),'flat',palmk=.6);h.hand('L',c+A([.018,-.004,-.01]),A([-.85,.10,.45]),A([-.5,.5,0]),A([.7,-.6,-.3]),'two',palmk=1.08);h.go();v.dress();h.dress();L.tag((112,122),'Lift the chin gently',10)
@pic('listen@child-cpr',sub=2)
def _(s,L):
    s.cam((.52,.52,.95),(-.28,.20,-.02),40);living(s,1,sofax=-1.6);v=kid(s,tilt=4);h=grown(s,'mei',face=('focus',));listen(h,v,dist=.18);v.dress();h.dress();L.tag((160,20),'10 seconds',12)
@pic('bchild@child-cpr','bchild@drown',sub=2)
def _(s,L):
    s.cam((.52,.52,.95),(-.28,.20,-.02),40);living(s,1,sofax=-1.6);v=kid(s,tilt=4);h=grown(s,'mei',face=('closed',));breath(h,v,dist=.18);v.dress();h.dress();c=v.sternum();L.arrow(c+A([.07,.04,0]),c+A([.07,.17,0]))
@pic('onehand@child-cpr','onehand@child-choke')
def _(s,L):
    s.cam((.25,.98,1.55),(-.12,.34,-.05),36);living(s,1,sofax=-1.5);v=kid(s,tilt=4);h=grown(s,'mei',face=('down','focus'));cpr1(h,v,dist=.22);v.dress();h.dress();c=v.sternum();L.arrow(c+A([.26,.26,0]),c+A([.26,.05,0]));L.tag(c+A([.47,.16,0]),'About 5 cm',10)
@pic('aed@child-cpr','aedb@baby-cpr')
def _(s,L):
    s.cam((.02,.52,.50),(.0,.02,-.02),42);studio(s,'#9fb0a8','WoodFloor051',back=-.7,topsize=1.4);aed(s,(-.13,.04,-.02),(.0,1,.0),(.0,0,-1),.95)
    def diag(d,q,I):
        d.rectangle([0,0,I.width,I.height],fill='#f7f5ef');d.rounded_rectangle([10*q,10*q,390*q,290*q],20*q,outline='#2a62a0',width=6*q)
        for x,t,b in((110,'Chest',0),(290,'Back',1)): d.ellipse([(x-26)*q,38*q,(x+26)*q,90*q],fill='#d9b79c');d.rounded_rectangle([(x-42)*q,92*q,(x+42)*q,200*q],22*q,fill='#d9b79c');d.rounded_rectangle([(x-74)*q,96*q,(x-46)*q,176*q],13*q,fill='#d9b79c');d.rounded_rectangle([(x+46)*q,96*q,(x+74)*q,176*q],13*q,fill='#d9b79c');d.rounded_rectangle([(x-24)*q,112*q,(x+24)*q,172*q],9*q,fill='#fff',outline='#2a62a0',width=5*q);ctext(d,x,245,t,34,'#17202a',q)
    slab(s,(.175,.010,.03),(0,1,0),(.10,0,-1),.24,.18,.004,flat('#f7f5ef',.5),r=.012,facemat=picmat(art('childpads',400,300,diag),.5),inset=.0);m=flat('#e9e7e0',.5);tube(s,curve([(-.03,.05,.03),(.03,.012,.10),(.08,.008,.16),(.14,.008,.13)],40),.0022,m,8)
# ---- a baby
def bb(s,face='closed',x=-.30,y=0,z=.05,tilt=0,**k): b=baby(s,face=face,**k);return babysup(b,(x,0,z),0,y,tilt)
def mat_(s,y=0): s.mesh([[-.55,y+.012,-.24],[.52,y+.012,-.24],[.52,y+.012,.36],[-.55,y+.012,.36]],[[3,2,1,0]],scanned('terry_cloth',.35,tint='#8fb0c4'),smooth=False,solid=.018)
@pic('tapb@baby-cpr',sub=2)
def _(s,L):
    s.cam((.50,.62,1.02),(-.02,.12,.0),42);living(s,3,sofax=-1.6);mat_(s);b=bb(s,y=.02);h=grown(s,'liv',face=('talk','worry'));ft=b.at('toe3-1.R')+A([.005,.0,0]);kneelto(h,(.16,0,-.36),-14,{'L':ft,'R':A([-.16,.03,-.20])},(-8,12,0),50)
    h.hand('L',ft+A([.030,.0,-.005]),A([-.65,-.25,.7]),A([-1,-.1,0]),A([.6,-.5,-.5]),'two',palmk=1.0);h.hand('R',A([-.16,.035,-.20]),A([-.2,-.1,.9]),-UPV,None,'flat');h.go();dressbaby(b);h.dress();L.say((44,24),'Hello?',h.lm('mouth')+A([-.05,0,0]),13)
@pic('airb@baby-cpr',sub=2)
def _(s,L):
    s.cam((.02,.34,.62),(-.19,.085,.03),46);living(s,3,sofax=-1.6);mat_(s);b=bb(s,y=.02,tilt=mv('tilt',0));h=grown(s,'liv',face=('down','focus'));q=b.lm('brow');c=b.lm('chin');kneelto(h,(-.36,0,-.32),28,{'R':q,'L':c},(0,8,0),55);h.hand('R',q+A([-.01,.012,-.01]),A([.3,-.1,.95]),-UPV,A([-.8,.1,-.3]),'flat',palmk=.72);h.hand('L',c+A([.010,-.004,-.004]),A([-.8,.05,.55]),A([-.5,.5,0]),A([.7,-.6,-.3]),'point',palmk=1.12);h.go();dressbaby(b);h.dress();L.tag((112,122),'Keep the head level',10)
@pic('listb@baby-cpr',sub=2)
def _(s,L):
    s.cam((.44,.46,.86),(-.14,.17,-.02),40);living(s,3,sofax=-1.6);mat_(s);b=bb(s,y=.02);h=grown(s,'liv',face=('focus',));listen(h,b,dist=.17);dressbaby(b);h.dress();L.tag((160,20),'10 seconds',12)
@pic('bbaby@baby-cpr',sub=2)
def _(s,L):
    s.cam((.44,.46,.86),(-.14,.17,-.02),40);living(s,3,sofax=-1.6);mat_(s);b=bb(s,y=.02);h=grown(s,'liv',face=('closed',));breath(h,b,dist=.17,pinch=False,gap=.004);dressbaby(b);h.dress();c=b.sternum();L.arrow(c+A([.05,.03,0]),c+A([.05,.13,0]))
@pic('thumbs@baby-cpr','thumbs@baby-choke',sub=2)
def _(s,L):
    s.cam((-.20,.66,-.50),(.0,.08,.06),42);living(s,3,sofa=False,tab=False,plant=False,pic=False,winlight=.42,sunto=(.9,0,.3));s.mesh([[-.30,.012,-.50],[.30,.012,-.50],[.30,.012,.45],[-.30,.012,.45]],[[3,2,1,0]],scanned('terry_cloth',.35,tint='#8fb0c4'),smooth=False,solid=.018);b=babysup(baby(s,face='closed'),(0,0,-.30),-90,.02,0);c=b.sternum();h=grown(s,'liv',face=('down','focus'));kneelto(h,(.0,0,.52),180,{'L':c+A([-.06,.03,.05]),'R':c+A([.06,.03,.05])},(0,8,0),50,.8,.16)
    sh=(b.at('upperarm01.L')+b.at('upperarm01.R'))/2;hp=(b.at('upperleg01.L')+b.at('upperleg01.R'))/2;z=sh[2]+.27*(hp[2]-sh[2]);c=A([0,b.top_at(0,z,.02)+.004,z]);wd=[abs(b.P[:NB][(np.abs(b.P[:NB][:,2]-z)<.02)&(np.abs(b.P[:NB][:,1]-c[1]+.05)<.015)&(np.abs(b.P[:NB][:,0])<.10)][:,0]).max()]*2;print('chest',c,wd[0])
    for sd,q in(('L',-1),('R',1)):
        def go(x,sd=sd,q=q): h.hand(sd,c+A([q*(wd[0]+.012+x[0]),-.034+x[1],.028+x[2]]),A([-q*.12,-.80,-.52]),A([-q,-.10,-.05]),A([q*.9,.1,.5]),'hold',((26,46,34),2,(x[3],x[4],x[5])),.62);h.go();tip=h.at('finger1-3.'+sd,True);md=h.at('finger1-2.'+sd,True);return np.linalg.norm(tip-(c+A([q*.0095,.007,-.012])))+.35*abs(md[1]-c[1]-.012)+.002*abs(x[0]/.01)+.002*abs(x[1]/.02)
        h.fit(go,[0,0,0,10,-10,6],[.01,-.012,.012,14,16,12],220);print('thumb',sd,h.err)
    h.go();dressbaby(b);h.dress(headless=True);L.tag((164,18),'4 cm deep',11.5);L.arrow(c+A([-.0,.17,-.0]),c+A([-.0,.055,-.0]))
