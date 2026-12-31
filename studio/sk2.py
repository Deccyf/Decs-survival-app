# survival skills: people
from acts import *
from core2 import *
from core2 import _  # noqa
from core3 import sofa1,outside
from core4 import desk,steam
from sk1 import torchlit,spot,tin,bigmap,comp,tubb,jarj,nightdesk,pail,paper,yardy
def door(s,x,z,yaw=0,w=.86,h=2.03,c='#e9e6de',open_=0,knob=1,wallc=None):
    """an inside door with four panels; open_ turns it on its left edge"""
    m=flat(c,.32,coat=.2);R=RY(yaw+open_);hinge=A([x,0,z])+RY(yaw)@A([-w/2,0,0]);P=lambda u,v,q:hinge+R@A([u,v,q]);b=lambda u,v,q,sz:s.box(tuple(P(u,v,q)),sz,m,rot=yaw+open_,bevel=.004)
    b(w/2,h/2,0,(w,h,.040))
    for u in(.27,.73):
        for v0,v1 in((.10,.40),(.47,.93)): b(w*u,h*(v0+v1)/2,.021,(w*.34,h*(v1-v0),.008));b(w*u,h*(v0+v1)/2,.026,(w*.27,h*(v1-v0)-.07,.010))
    k=P(w-.065,1.0,.022);n=R@A([0,0,1.]);lathe_to(s,[(0,0),(.026,0),(.026,.006),(.010,.010),(.009,.038),(0,.038)],k,n,flat('#c9a24a',.2,metal=1));t=R@A([-1.,0,0]);tube(s,[k+n*.034,k+n*.036+t*.03,k+n*.034+t*.105],.0085,flat('#c9a24a',.2,metal=1),16);f=flat('#f1efea',.35)
    if not open_: [s.box(tuple(A([x,0,z])+RY(yaw)@A(cc)),sz,f,rot=yaw) for cc,sz in(((-w/2-.045,h/2,.012),(.075,h+.09,.045)),((w/2+.045,h/2,.012),(.075,h+.09,.045)),((0,h+.045,.012),(w+.165,.075,.045)))]
    return k,n
def smoke(s,y0=1.05,y1=2.6,dens=1.5,c=(.16,.15,.14),box=(6,4),z=-.5):
    """a layer of smoke under the ceiling"""
    m=bpy.data.materials.new('smoke');m.use_nodes=True;nt=m.node_tree;[nt.nodes.remove(n) for n in list(nt.nodes) if n.type!='OUTPUT_MATERIAL'];o=nt.nodes[0];v=nt.nodes.new('ShaderNodeVolumePrincipled');v.inputs['Color'].default_value=(*c,1);v.inputs['Anisotropy'].default_value=.3;g=nt.nodes.new('ShaderNodeNewGeometry');sp=nt.nodes.new('ShaderNodeSeparateXYZ');mr=nt.nodes.new('ShaderNodeMapRange');mr.inputs[1].default_value=y0;mr.inputs[2].default_value=y0+.75;mr.inputs[3].default_value=0;mr.inputs[4].default_value=dens;nz=nt.nodes.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=2.2;nz.inputs['Detail'].default_value=3;mu=nt.nodes.new('ShaderNodeMath');mu.operation='MULTIPLY';r2=nt.nodes.new('ShaderNodeMapRange');r2.inputs[1].default_value=.32;r2.inputs[2].default_value=.62;l=nt.links.new;l(g.outputs['Position'],sp.inputs[0]);l(sp.outputs[2],mr.inputs[0]);l(g.outputs['Position'],nz.inputs[0]);l(nz.outputs[0],r2.inputs[0]);l(mr.outputs[0],mu.inputs[0]);l(r2.outputs[0],mu.inputs[1]);l(mu.outputs[0],v.inputs['Density']);l(v.outputs[0],o.inputs['Volume']);s.box((0,(y0+y1)/2,z),(box[0],y1-y0,box[1]),m,bevel=0);s.S.cycles.volume_step_rate=4;s.S.cycles.volume_max_steps=64
def hall(s,v=0,back=-1.2,night=True):
    living(s,v,back=back,sofa=False,win=None,tab=False,plant=False,pic=False,night=night)
@pic('crawl@sk-fire',spp=20)
def _(s,L):
    s.cam((.25,.62,2.55),(.0,.62,-.3),36);hall(s,5,night=False);door(s,-.95,-1.17);smoke(s,1.0,2.6,2.6);h=grown(s,'amir',face=('worry',));X_=mv('x');la,ra=X_+mv('al'),X_-mv('al');lu,ru=.05*max(0,mv('lu')),.05*max(0,-mv('lu'));kneelto(h,(-.10+X_,0,-.15),-84,{'L':A([-.60+X_,.03,-.32]),'R':A([-.52+X_,.03,.04])},(0,-34,0),70,.9,.10,1.0,0,96);h.hand('L',A([-.62+la,.03+lu,-.32]),A([-1,0,.1]),-UPV,None,'flat');h.hand('R',A([-.50+ra,.03+ru,.04]),A([-1,0,-.1]),-UPV,None,'flat');h.go();h.dress();L.tag((50,18),'Clean air is low',10.5)
@pic('feel@sk-fire',sub=2)
def _(s,L):
    s.cam((-.62,1.42,-.28),(-.08,1.27,-1.12),44);hall(s,0,night=False);door(s,-.02,-1.17);h=grown(s,'dee',face=('worry',)).stand((.40,0,-.52),205);p=A([-.13,1.26,-1.128]);bring(h,{'R':p},.95,.3);h.hand('R',p+A([0,0,.012]),nrm(A([-.25,.95,0])),A([0,0,1]),None,'flat');h.go();h.dress(headless=True);L.tag((52,122),'Back of your hand',11);lp=s.point((-.02,.06,-1.12),2.5,(1,.45,.12),.05)
@pic('shut@sk-fire','shut@sk-fallout')
def _(s,L):
    s.cam((.30,1.25,1.75),(-.05,.98,-.75),38);hall(s,1,night=False);k,n=door(s,-.30,-1.17,open_=mv('open',-34));h=grown(s,'dee',face=('worry','down')).stand((.42,0,-.38),225,lean=8,step=.35);bring(h,{'R':k+n*.04},.97,.3);h.hand('R',k+n*.045+A([-.03,0,0]),nrm(A([-.8,-.2,-.4])),nrm(-n),None,'grip',palmk=.7);h.go();h.dress();s.box((-.30,1.03,-1.19),(.86,2.05,.01),flat('#1b1c1e',.9))
@pic('seal@sk-fire',sub=1)
def _(s,L):
    s.cam((.45,.72,.85),(-.03,.30,-1.0),42);hall(s,2,night=False);door(s,-.05,-1.17,c='#d8d2c4');[roll(s,(-.50+i*.0,.045+.0*i,-1.10),(.42,.045,-1.10),.050,blankmat('#7f97ab')) for i in(0,)];heap(s,(.10,.0,-1.02),.20,.10,'#c8a05a',3);h=grown(s,'joy',face=('down','worry')).kneel((.52,0,-.62),232,lean=44,head=(0,8,0),up=.60);T={'R':A([.10,.10,-1.06]),'L':A([.30,.09,-1.05])};bring(h,T,.95,.5);h.hand('R',T['R'],nrm(A([-.6,-.3,-.7])),-UPV,None,'relax');h.hand('L',T['L'],nrm(A([-.5,-.3,-.8])),-UPV,None,'relax');h.go();h.dress();L.tag((52,20),'Block the gap',12)
from sk1 import heap
@pic('upst@sk-flood')
def _(s,L):
    s.cam((1.35,1.25,3.0),(-.05,1.32,-.45),36);living(s,5,back=-1.55,sofa=False,win=None,tab=False,plant=False,pic=False,night=False);w=scanned('WoodFloor040',.9);wh=flat('#eceae3',.4,coat=.1);n=11
    for i in range(n): x=.95-i*.255;y=.185*(i+1);s.box((x-.02,y-.016,-1.05),(.29,.032,.96),w,bevel=.006);s.box((x-.13+.12,y-.10,-1.05),(.02,.17,.94),wh)
    s.mesh([[1.08,0,-.555],[-1.9,0,-.555],[-1.9,2.17,-.555],[1.08,.02,-.555]],[[0,1,2,3]],wh,smooth=False,solid=.03);[tube(s,[(.80-i*.255,.185*(i+2)-.05,-.56),(.80-i*.255,.185*(i+2)+.80,-.56)],.013,wh,12) for i in range(n-1)];tube(s,[(1.0,.92,-.56),(-1.75,.92+.185*10.8,-.56)],.028,w,16);wt=WAT();s.mesh([[-5,.14,-1.5],[5,.14,-1.5],[5,.14,5],[-5,.14,5]],[[3,2,1,0]],wt,smooth=False)
    h=grown(s,'dee',face=('worry',)).stand((.02+mv('st')*-.255,.185*(4+mv('st')),-1.02),262,lean=8,head=(40,0,0),step=mv('sp',.55));c=child(s,face=('worry',),skin='#c98d63',hc='#2b1c14',h=1.0,age=.08).stand((-.52+mv('st')*-.255,.185*(6+mv('st')),-1.02),262,lean=6,step=mv('sp',.55)*.82);h.hand('L',c.lm('back')+A([.02,.02,0]),None,A([-1,0,0]),None,'flat');h.go();h.dress(floor=None);c.dress(floor=None)
def WAT(c=(.10,.11,.09)):
    m=Mat('fw');m.I['Base Color'].default_value=(*c,1);m.I['Roughness'].default_value=.05;m.L(m.bump(m.noise(3.5,4),.5,.02),m.I['Normal']);return m.m
@pic('dark@sk-power',spp=22)
def _(s,L):
    s.cam((.10,1.45,1.55),(.0,1.32,-1.1),36);s.sky('studio_small_03',.02);s.floor(scanned('WoodFloor040',2.));wm=scanned('beige_wall_001',2.6,tint='#6f7f8d',nst=.45);s.wall(wm,-9,9,-1.4,2.7,hole=(-.60,.60,.85,2.05));window(s,0,1.45,-1.43,1.2,1.2,'modern_buildings_night',200,'#4a5a68',strength=.10);s.area((0,1.5,-1.2),(0,1.,1.),14,1.,(.5,.66,1.));s.area((-1.6,2.2,1.2),(0,1.2,-1.2),26,1.,(.55,.68,1.));h=grown(s,'joy',face=('worry',)).stand((.52,0,-.62),205,head=(10,0,0));h.dress();torchlit(s,(-.62,1.02,-1.30),(.9,.12,.5),1.) if 0 else None;L.tag((50,122),'Just us?',13)
@pic('room@sk-power','room@sk-warm')
def _(s,L):
    s.cam((.05,1.25,2.15),(.0,.66,-.45),38);living(s,3,back=-1.55,win=1.15,sofa=False,tab=False,plant=False,pic=False,night=True,fill=1.7);s.model('sofa_02',(0,0,-.92),0);a=grown(s,'amir',face=('smile',)).sit((-.42,.42,-.68),14,lean=-4,head=(18,6,0));b=grown(s,'zara',face=('smile',)).sit((.46,.42,-.68),-14,lean=-4,head=(-18,6,0));c=child(s,face=('smile',),h=1.0,age=.08).sit((.02,.42,-.60),0,lean=-4);s.model('small_wooden_table_01',(.0,0,.12),0,size=.62);t=s.dims('small_wooden_table_01');k=.62/max(t);s.model('Lantern_01',(-.05,t[2]*k,.10),0,size=.26);s.point((-.05,t[2]*k+.13,.10),34,(1,.66,.34),.04)
    for p in(a,b,c): p.dress(floor=None)
    blanket(s,[puffed(a),puffed(b),puffed(c)],(.0,.86,-.16),(1.75,.62),'#a8583f',1,floor=None)
@pic('drop@sk-fallout')
def _(s,L):
    s.cam((.25,1.05,2.05),(-.05,.18,-.05),38);outdoors(s,'greenwich_park_02','forrest_ground_01',rot=40,strength=.9,sun=(-2,2.4,1.5));turf(s,-2.4,2.4,-2.2,1.2,90000,'#5a7a33',.055,avoid=lambda x,z:(abs(z)<.26)&(x>-1.0)&(x<1.0));v=facedown(grown(s,'dee'),(-.92,0,0));v.dress();L.tag((150,20),'Face down, head covered',9.5)
def facedown(p,crown,yaw=0,floor=0):
    """flat on the front with both hands over the back of the head"""
    X=RY(yaw)@A([1.,0,0]);dn=-UPV;GP=np.stack([np.cross(-X,dn),-X,dn],1);p.root=A(crown,float);p.root[2]=0;p.root+=X*(p.V[:NB,1].max()-p.j('root')[1])+UPV*(floor+p.h*.075);p.G={};p.spine(p.G,GP,GP,GP@RX(6));p.go()
    for sd in 'LR':
        la=GP@A([1. if sd=='L' else -1.,0,0]);H=p.at('upperleg01.'+sd);A_=H+X*p.h*.485+la*p.h*.03;A_[1]=floor+p.h*.045;p.leg(p.G,sd,H,A_,dn,(nrm(X*.9+dn*.4),nrm(UPV)));o=p.lm('occ')+UPV*.018;p.hand(sd,o+la*.035-X*.01,nrm(-la*.75-X*.65),-UPV,nrm(la-X*.35-UPV*.1),'flat',palmk=.8)
    p.go();lo=p.P[:NB,1].min();p.root=p.root-UPV*(lo-floor-.004);return p.go()
@pic('centre@sk-fallout')
def _(s,L):
    s.cam((2.6,4.6,4.6),(.0,.20,.0),38);s.sky('studio_small_03',.7,rot=200);s.floor(flat('#c9d2d4',.9),size=60);s.area((-3,6,4),(0,0,0),420,3,(1,.95,.88));s.area((4,4,2),(0,0,0),120,2.5,(.86,.93,1));wl=flat('#e9e4d8',.7);br=scanned('red_brick' if 'red_brick' in IDX else 'brick_wall_001' if 'brick_wall_001' in IDX else 'beige_wall_001',1.4,box=True);fl=scanned('WoodFloor040',1.6);s.box((0,.0,0),(4.6,.10,3.4),fl,bevel=.01);H=.95
    for c,q in(((0,H/2,-1.70),(4.7,H,.14)),((0,H/2,1.70),(4.7,H,.14)),((-2.3,H/2,0),(.14,H,3.4)),((2.3,H/2,0),(.14,H,3.4))): s.box(c,q,br,bevel=.004)
    for c,q in(((-.80,H/2,-.9),(.09,H,1.5)),((-.80,H/2,1.15),(.09,H,1.0)),((.80,H/2,-1.15),(.09,H,1.0)),((.80,H/2,.9),(.09,H,1.5)),((0,H/2,-.62),(1.6,H,.09)),((-.42,H/2,.62),(.85,H,.09))): s.box(c,q,wl,bevel=.004)
    s.model('sofa_02',(-1.55,.05,-1.15),0,size=1.2);s.model('small_wooden_table_01',(1.6,.05,.85),0,size=.7);s.model('GothicBed_01',(1.55,.05,-.95),0,size=1.3) if 0 else None;s.model('electric_stove',(-1.95,.05,1.25),90,size=.75)
    k=.52;[ (lambda p:p.dress(sim=False))(q) for q in(grown(s,'dee',h=1.0).sit((-.22,.06,-.12),25,legs='floor',floor=.05),grown(s,'mei',h=.95).sit((.30,.06,-.18),-25,legs='floor',floor=.05),child(s,h=.6,age=.08).sit((.05,.06,.12),0,legs='floor',floor=.05))];[L.arrow(a,b,3.4) for a,b in((A([-2.0,.9,.0]),A([-1.1,.9,.0])),(A([2.0,.9,.0]),A([1.1,.9,.0])))];L.tag((100,18),'The middle',12)
@pic('curtain@sk-warm')
def _(s,L):
    s.cam((.35,1.15,1.55),(.05,1.02,-1.2),40);living(s,1,back=-1.45,sofa=False,win=.05,tab=False,plant=False,pic=False);curtain(s,-.22,.55,2.16,-1.28,.62,'#a8583f',3);curtain(s,.36,.55,2.16,-1.28,.30,'#a8583f',5);roll(s,(-.62,.935,-1.19),(.62,.935,-1.19),.046,blankmat('#7f97ab'));h=grown(s,'zara',face=('focus',)).stand((.78,0,-.72),225,lean=6);t=A([.50,1.35,-1.22]);bring(h,{'R':t},.95,.3);touch(h,'R',t,nrm(A([-.8,.15,-.5])),nrm(A([.2,-.2,-1])),'pinch',move=False);h.dress();L.tag((52,122),'Block the draught',11)
@pic('bed@sk-warm')
def _(s,L):
    s.cam((.35,.78,1.45),(.0,.18,-.35),40);living(s,3,back=-1.35,sofa=False,win=None,tab=False,plant=False,pic=False,fill=.9);cb=scanned('corrugated_cardboard' if 'corrugated_cardboard' in IDX else 'cardboard' if 'cardboard' in IDX else 'WoodFloor040',.6,tint='#b98f5e');s.box((.02,.010,-.30),(1.95,.018,1.10),cb,bevel=.002);s.mesh([[-.92,.024,-.80],[.94,.024,-.80],[.94,.024,.18],[-.92,.024,.18]],[[3,2,1,0]],scanned('Carpet008',.8,tint='#8a4a3e'),smooth=False,solid=.016);s.box((.03,.115,-.32),(1.75,.15,.84),scanned('cotton_jersey',.5,tint='#e9e4d8'),bevel=.045);pillow(s,(-.62,.185,-.32),(.42,.62),.13,'#e9e4d8');folded(s,(.42,.19,-.32),2,.62,.52,.10,'#7f97ab',2);L.tag((150,122),'Card, rug, mattress',10.5)
@pic('heard@sk-signal',spp=22)
def _(s,L):
    s.cam((.30,1.42,1.65),(-.02,1.35,-2.0),34);s.sky('dikhololo_night',.55,rot=60,res='2k');s.floor(scanned('forrest_ground_01',2.2),size=40);turf(s,-3,3,-4,1.2,60000,'#3a5a2a',.09);h=grown(s,'joy',face=('smile',)).stand((-.32,0,.10),190,head=(0,-2,0));t=h.lm('shR')+A([.10,.04,-.42]);h.hand('R',t,A([.1,.3,-.9]),A([-1,0,0]),None,'grip');h.go();torchlit(s,h.at('finger2-1.R')+A([.0,.01,-.06]),(.12,.04,-1),1.1);h.dress();s.area((1.5,3,2),(0,1,0),34,1.5,(.5,.64,1.))
    for x,y,k in((.62,1.42,1.),): ball(s,(x,y,-9),.055,flat('#fff3cf',.2,emit=60));s.point((x,y,-8.9),400,(1,.92,.75),.05)
    L.tag((146,30),'3 flashes back',11);L.ring(A([.62,1.42,-9]),9)
@pic('bright@sk-signal')
def _(s,L):
    s.cam((.35,1.35,3.3),(.05,1.02,-.3),36);outdoors(s,'greenwich_park_02','forrest_ground_01',rot=40,strength=.95,sun=(-2,3,1.5));turf(s,-3.4,3.4,-3.6,1.6,130000,'#5a7a33',.055,avoid=lambda x,z:(abs(x-.75)<.85)&(abs(z-.25)<.55));cloth(s,(.75,.10,.25),(1.65,1.05),flat('#e2641c',.6),0,[],yaw=8,drop=.03,wrinkle=.05,frames=14);h=grown(s,'kai',face=('open',),top='#e2641c').stand((-.55,0,-.20),20,step=.2);h.hand('R',h.lm('shR')+A([-.16,.52,.10]),A([-.2,1,0]),A([0,0,1]),None,'open');h.hand('L',h.lm('shL')+A([.18,.50,.10]),A([.2,1,0]),A([0,0,1]),None,'open');h.go();h.dress()
def outdoor_sit(s,p,at,yaw): return p.sit(at,yaw,lean=4,head=(0,18,0),legs='knees')
@pic('stop@sk-map')
def _(s,L):
    s.cam((.35,1.05,2.15),(-.02,.60,-.25),38);outdoors(s,'greenwich_park_02','forrest_ground_01',rot=130,strength=.95,sun=(-2,3,1.5));turf(s,-3.,3.,-3.4,1.0,110000,'#5a7a33',.055,avoid=lambda x,z:((abs(x+.02)<.42)&(abs(z+.05)<.55))|((abs(x+.05)<.42)&(abs(z+.45)<.3)));s.model('dead_tree_trunk',(-.05,0,-.50),0,size=1.9) if 'dead_tree_trunk' in IDX else None;h=grown(s,'kai',face=('down','focus')).sit((-.05,.36,-.42),10,lean=14,head=(0,20,0));m=(h.at('lowerleg01.L')+h.at('lowerleg01.R'))/2+A([0,.09,-.02]);bigmap(s,m,10,.46,.32,tilt=16);h.hand('L',m+A([.21,.0,.02]),A([-.3,0,1]),A([-1,0,0]),None,'hold');h.hand('R',m+A([-.21,.0,.02]),A([.3,0,1]),A([1,0,0]),None,'hold');h.go();h.dress()
# ---- a group
@pic('meet@sk-group','lead@__')
def _(s,L):
    s.cam((.0,1.55,2.25),(.0,.66,-.35),36);living(s,1,back=-1.75,win=1.25,sofa=False,tab=False,plant=True,pic=True,sofax=-.6);s.model('dining_table',(0,0,-.35),0,size=1.75);t=s.dims('dining_table');y=t[2]*1.75/max(t)+.012;P=[]
    for n,x,z,yw,f in(('dee',-.52,-1.02,10,'smile'),('zara',.10,-1.06,-2,'talk'),('kai',.70,-.98,-14,'smile'),('mei',-1.12,-.35,84,'smile'),('pat',1.14,-.32,-84,'smile')): s.model('dining_chair_02',(x-.10*math.sin(math.radians(yw)),0,z-.10*math.cos(math.radians(yw))),yw);p=grown(s,n,face=(f,)).sit((x,.46,z),yw,lean=6,head=(0,4,0));[p.hand(q,A([x,y+.03,z])+flatdir(yw)*.36+np.cross(flatdir(yw),UPV)*(-.12 if q=='L' else .12),None,-UPV,None,'relax') for q in 'LR'];p.go();P.append(p)
    [p.dress(floor=None) for p in P];mug(s,(-.35,y,-.30),'#546b78',30);mug(s,(.42,y,-.45),'#a8583f',200);paper(s,(.05,y+.001,-.25),.20,.26,6,['Water','Wood','Kids'],'agenda',title='Today',fs=34)
@pic('shake@sk-group')
def _(s,L):
    s.cam((.05,1.45,1.95),(.02,1.20,-.35),40);s.sky('greenwich_park_02',1.,rot=60,res='2k');s.sun((-2,3,2.),2.2);s.floor(scanned('patio_tiles',1.6),size=40);a=grown(s,'joy',face=('smile','talk')).stand((-.46,0,-.35),82,lean=4);b=grown(s,'pat',face=('smile',)).stand((.46,0,-.35),-82,lean=4);m=A([.0,1.02,-.26]);a.hand('R',m+A([-.012,0,.014]),nrm(A([.95,-.02,-.15])),nrm(A([.05,.1,-1])),None,'hold',((30,34,38,42),0,(10,0,8)),.95);b.hand('R',m+A([.012,0,-.014]),nrm(A([-.95,-.02,.15])),nrm(A([-.05,.1,1])),None,'hold',((30,34,38,42),0,(10,0,8)),.95);a.go();b.go();a.dress();b.dress()
@pic('watch@sk-group',spp=22)
def _(s,L):
    s.cam((.25,1.40,1.95),(.0,1.18,-.6),38);s.sky('dikhololo_night',.8,rot=150,res='2k');s.floor(scanned('patio_tiles',1.6),size=40);turf(s,-4,4,-6,-1.2,60000,'#3a5a2a',.09);s.area((1.8,2.6,1.6),(0,1,-.3),120,1.2,(.60,.72,1.));s.area((-2.4,1.8,-1.6),(0,1.2,-.4),70,1.,(.62,.76,1.));a=grown(s,'dee',face=('focus',)).stand((-.36,0,-.42),150,head=(-20,0,0));b=grown(s,'mei',face=('focus',)).stand((.38,0,-.48),205,head=(20,0,0));a.hand('R',a.lm('shR')+A([.02,-.28,-.34]),None,None,None,'grip');a.go();mug(s,tuple(b.lm('chest')+A([.0,-.10,-.30])),'#a8583f',120);b.hand('R',b.lm('chest')+A([.05,-.05,-.30]),None,None,None,'grip');b.go();a.dress();b.dress();g=a.at('finger2-1.R');torchlit(s,g+A([.02,.0,-.07]),(.25,-.12,-1),1.);s.model('Lantern_01',(.95,0,-.35),0,size=.34);s.point((.95,.18,-.35),16,(1,.62,.30),.04)
# ---- mending the house
@pic('board@sk-repair')
def _(s,L):
    s.cam((.38,1.45,1.05),(.0,1.32,-1.1),40);living(s,5,back=-1.45,sofa=False,win=.0,tab=False,plant=False,pic=False,winlight=.08);w=scanned('plywood' if 'plywood' in IDX else 'WoodFloor040',1.1);[s.box((0,1.05+i*.262,-1.40),(1.30,.250,.022),w,bevel=.003) for i in range(3)];sc=flat('#8f9599',.3,metal=1);[lathe_to(s,[(0,0),(.007,0),(.006,.003),(0,.003)],A([x,1.05+i*.262+q,-1.388]),A([0,0,1.]),sc) for i in range(3) for x in(-.60,.60) for q in(-.07,.07)];h=grown(s,'kai',face=('focus',)).stand((.62,0,-.70),215,lean=4);t=A([.34,1.60,-1.375]);bring(h,{'R':t,'L':A([.05,1.68,-1.375])},.95,.3);g=flat('#c9a27a',.8);h.hand('L',A([.02,1.72,-1.372]),A([-.5,.85,0]),A([0,0,-1]),None,'flat');h.hand('R',t+A([.05,-.03,.10]),nrm(A([-.4,.3,-.8])),nrm(A([-.6,0,.4])),None,'grip');h.go();h.dress();L.tag((52,122),'Gloves on',12)
@pic('tarp@sk-repair')
def _(s,L):
    s.cam((.30,1.30,2.0),(.0,1.02,-1.0),34);s.sky('small_empty_room_1',.35,rot=90);w=scanned('WoodFloor040',1.1);s.floor(scanned('WoodFloor043',1.8));br=scanned('brick_wall_001',1.6);s.wall(br,-5,5,-1.9,1.4);y=lambda z:1.02+(z+1.75)*.62
    for x in np.linspace(-1.65,1.65,6): s.mesh(*beam((x,y(-1.9),-1.9),(x,y(1.6),1.6),.05,.12),w,smooth=False,bevel=.004)
    s.mesh([[-4,y(-1.9)+.075,-1.9],[4,y(-1.9)+.075,-1.9],[4,y(2.4)+.075,2.4],[-4,y(2.4)+.075,2.4]],[[0,1,2,3]],scanned('plywood',1.4,tint='#8a7458'),[[0,0],[5,0],[5,3],[0,3]],[[0,1,2,3]],smooth=False,solid=.02);n=44;X,Z=np.meshgrid(np.linspace(-1,1,n),np.linspace(0,1,n));zz=-1.45+Z*1.75;Y=y(zz)-.085-.13*(1-X**2)*np.sin(Z*np.pi)**.8-.02*np.abs(np.sin(X*8))*(1-np.abs(X));V=np.stack([X*.86,Y,zz],-1).reshape(-1,3);i=np.arange(n*n).reshape(n,n);F=np.stack([i[1:,:-1].ravel(),i[1:,1:].ravel(),i[:-1,1:].ravel(),i[:-1,:-1].ravel()],1);s.mesh(V,F,flat('#2a6fa8',.32,coat=.4),solid=.002,sub=1);pail(s,(.0,0,-1.40),'#d9a21e',.17,.30,.55);[waterdrop(s,(.0,q,-1.40),.008) for q in(.45,.66,.88)];s.area((-2.,2.2,2.2),(0,1.4,-1.),70,1.2,(1,.92,.82));s.area((2.2,1.,1.2),(0,1.2,-1.),24,1.,(.86,.93,1))
from sk1 import waterdrop
def beam(a,b,w,h):
    a,b=A(a,float),A(b,float);d=nrm(b-a);x=nrm(np.cross(d,UPV));y=np.cross(x,d);V=[p+x*w/2*i+y*h/2*j for p in(a,b) for i,j in((-1,-1),(1,-1),(1,1),(-1,1))];return V,[[3,2,1,0],[4,5,6,7],[0,1,5,4],[1,2,6,5],[2,3,7,6],[3,0,4,7]]
# ---- children
@pic('onejob@sk-kids')
def _(s,L):
    s.cam((.30,1.05,1.85),(.0,.52,-.35),38);living(s,2,back=-1.55,win=1.2,sofax=-1.0,tab=False,plant=False,pic=False);s.mesh([[-.75,.008,-.85],[.85,.008,-.85],[.85,.008,.35],[-.75,.008,.35]],[[3,2,1,0]],scanned('Carpet008',.8,tint='#5f8794'),smooth=False,solid=.014);h=grown(s,'amir',face=('smile','talk')).kneel((-.42,0,-.42),52,lean=8,head=(0,12,0),up=.55);c=child(s,face=('smile',),h=.86,age=.05).sit((.12,.03,-.35),-40,legs='floor',floor=.015,lean=6);d=child(s,face=('smile',),h=.80,age=.045,skin='#c98d63',hc='#2b1c14',top='#c98f63').sit((.52,.03,-.05),-60,legs='floor',floor=.015,lean=6)
    for i,(x,z,cc,y) in enumerate(((.10,.02,'#c9302a',0),(.17,.03,'#2a62a0',0),(.135,.025,'#d9a21e',.052),(.02,.12,'#3f8f4c',0),(.26,.13,'#d9782a',0))): s.box((x,.042+y,z),(.05,.05,.05),flat(cc,.45,coat=.2),rot=17*i,bevel=.004)
    for q in(h,c,d): q.dress(floor=None)
    L.say((56,20),'I’ve got them',h.lm('mouth')+A([.03,.01,0]),12)
@pic('moon@sk-kids')
def _(s,L):
    s.cam((.35,1.20,1.15),(.02,.72,-.75),38);living(s,2,win=1.05,sofa=False,tab=False,plant=False,pic=False,night=True,fill=2.4);bed(s,(-.05,0,-.60),1.75,.90,.46);c=child(s,face=('closed',('smile',.4)),h=1.0,age=.08).lie((-.78,0,-.60),0,-6,floor=.460,turn=-30,drop=True,hd=.112);pillow(s,(-.72,.455,-.60),(.42,.62),.13,'#e9e4d8');c.dress(floor=None,shoes=False,hide=feet());blanket(s,[undersheet(c,.475)],(.18,.80,-.58),(1.25,1.15),'#c8a05a',0,floor=.475);s.model('ClassicNightstand_01',(-1.22,0,-1.45),0);t=s.dims('ClassicNightstand_01');lampp(s,(-1.20,t[2],-1.50));L.tag((160,124),'Same bedtime',11.5)
@pic('swapk@sk-kids')
def _(s,L):
    s.cam((.12,1.0,1.25),(.0,.62,-.35),42);living(s,1,back=-1.55,win=1.2,sofax=-1.0,tab=False,plant=False,pic=False);s.model('CoffeeTable_01',(0,0,-.15),0,size=1.05);t=s.dims('CoffeeTable_01');y=t[2]*1.05/max(t);C=['#c9302a','#c9302a','#d9a21e','#d9a21e','#3f8f4c','#3f8f4c'];[tin(s,(-.32+i*.09+(i//2)*.035,y,-.03+.0*i),c=q,txt=('Beans','Corn','Peas')[i//2],yaw=6-3*i,k=1) if 0 else tin(s,(-.32+i*.09+(i//2)*.035,y,-.03),c=q,txt=('Beans','Corn','Peas')[i//2],yaw=6-3*i) for i,q in enumerate(C)]
    c=child(s,face=('smile',('down',.4)),h=1.02,age=.08).stand((.0,0,-.62),0,lean=16,head=(6,14,0));g=A([.34,y+.06,-.14]);tin(s,(.36,y,-.13),c='#c9302a',txt='Beans',yaw=20);bring(c,{'L':g},.95,.3);c.hand('L',A([.30,y+.06,-.14]),A([.3,.1,1]),A([1,0,.1]),None,'grip');c.hand('R',A([-.10,y+.02,-.22]),None,-UPV,None,'relax');c.go();c.dress();L.tag((150,20),'Sort by colour',11)
@pic('rest@sk-kids','rest@__')
def _(s,L):
    s.cam((.45,1.12,1.55),(-.02,.52,-.60),40);living(s,3,back=-1.55,win=1.25,sofa=False,tab=False,plant=False,pic=False,fill=.8);s.model('sofa_02',(0,0,-.80),0,size=2.1);t=s.dims('sofa_02');v=grown(s,'amir',face=('closed',)).lie((-.88,0,-.62),0,-8,floor=.425,arms=.05,drop=True,hd=.09);v.hand('R',v.lm('belly')+A([.02,.03,.03]),None,-UPV,None,'flat');v.go();pillow(s,(-.80,.42,-.62),(.40,.50),.14,'#546b78');v.dress(floor=None);blanket(s,v,(.20,.95,-.52),(1.35,1.0),'#c8a05a',0,floor=None);L.tag((160,124),'Your turn off',11.5)
@pic('sure@sk-forage','sure@sk-berry',sub=2)
def _(s,L):
    s.cam((.05,.46,.52),(.0,.10,.0),46);outdoors(s,'greenwich_park_02','forrest_ground_01',rot=60,strength=1.,sun=(-1.5,3,1.5));turf(s,-1.2,1.2,-1.6,.5,26000,'#5a7a33',.028);s.model('nettle_plant',(.16,0,-.02),0,size=1.05);a=A([.0,.20,.10]);n=nrm(A([.05,.62,.78]));X,U,N=frame(n);lathe_to(s,[(.050,-.004),(.054,-.004),(.054,.004),(.050,.004)],a,n,flat('#22282c',.3,metal=.5));lathe_to(s,[(0,.0),(.050,.0),(.050,.0008),(.03,.0032),(0,.0048)],a,n,flat('#f4fbff',.0,trans=1.,ior=1.5));e=a+nrm(X*.8-U*.6)*.054;e2=a+nrm(X*.8-U*.6)*.150;tube(s,[e,e2],.0075,flat('#3a2418',.35,coat=.4),18);h=grown(s,'joy').stand((.55,0,.35),250,lean=30);h.root=h.root-A([0,.72,0]);h.go();h2=(e+e2)/2+(e2-e)*.2;h.hand('R',h2,nrm(A([-.8,.2,-.5])),nrm(-X*.3-N*.5+A([-.3,-.3,0])),None,'grip');h.go();h.dress(headless=True);L.tag((52,20),'100% certain?',12)
