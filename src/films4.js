// The films, made from rendered pictures. Each step shows its own picture with a slow camera move, and the actions that matter most really move:
// a clip is one still background plus a sheet of frames for just the part that moves. films.js, films2.js and films3.js hold the drawn versions,
// which battery saver uses, and so does any step whose pictures haven't arrived.
{const C=/*CLIPS*/{abd:[4,268,0,450,558,4],"air-a":[9,0,0,960,657,4],"air-b":[7,72,0,888,505,4],"air-c":[7,0,0,794,672,4],arm:[8,466,154,272,343,8],bb5:[5,404,0,531,515,5],bk5:[5,306,6,397,579,5],"br-a":[13,0,8,960,587,4],"br-b":[13,0,0,874,672,4],"br-c":[13,0,0,733,624,5],brm:[5,118,100,727,572,5],cgb:[3,442,418,220,208,3],cgh:[3,448,120,251,413,3],"cpr-a":[5,0,112,532,560,5],"cpr-b":[4,118,0,842,559,4],"cpr-c":[5,0,134,589,538,5],"cpr-f":[5,0,258,392,414,5],"cpr-s":[5,74,200,442,472,5],crl:[11,118,356,842,316,4],fan:[6,208,70,452,602,6],fit:[4,18,336,380,336,4],flm:[6,0,0,844,574,4],frb:[3,210,0,366,518,3],"ls-a":[4,8,302,600,292,4],"ls-b":[4,378,312,207,143,4],"ls-c":[4,124,348,407,237,4],"ls-l":[4,172,352,349,289,4],out:[11,0,0,960,672,4],pen:[7,252,0,676,474,5],pot:[3,170,262,497,333,3],prs:[7,0,0,882,648,4],rec:[20,0,80,960,592,4],ring:[10,244,28,716,624,5],sht:[8,0,0,960,672,4],sip:[6,398,178,562,467,6],smi:[6,326,316,222,136,6],"tap-a":[4,232,188,728,484,4],"tap-b":[3,198,0,762,672,3],"tap-c":[3,0,222,606,450,3],tb5:[4,306,4,652,401,4],tkg:[6,364,0,596,364,6],tkp:[7,282,0,678,369,5],twz:[6,0,0,960,652,4],ups:[9,274,20,499,487,7],wak:[3,478,162,374,318,3],wre:[3,352,206,195,236,3],wri:[3,360,56,244,423,3],wsh:[4,0,0,960,672,4],wtr:[3,358,58,246,420,3]}/*END*/,PI=Math.PI,cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),E=x=>{x=cl(x);return x*x*(3-2*x)},f1=x=>(+x).toFixed(1),BPM=110,B30=30*60/BPM;
// Which picture each clip belongs to. A step that uses that picture gets the clip.
const PIC={'cpr-a':'twohands@adult-cpr','cpr-s':'swap@adult-cpr','cpr-f':'e-fetch@em','cpr-c':'onehand@child-cpr','cpr-b':'thumbs@baby-cpr','br-a':'bchild@adult-cpr','br-c':'bchild@child-cpr','br-b':'bbaby@baby-cpr','ls-a':'listen@adult-cpr','ls-c':'listen@child-cpr','ls-b':'listb@baby-cpr','ls-l':'listenlie@check','tap-a':'tap@adult-cpr','tap-c':'tap@child-cpr','tap-b':'tapb@baby-cpr','air-a':'airway@check','air-c':'airc@child-cpr','air-b':'airb@baby-cpr',bb5:'bbaby5@baby-choke',tb5:'tbaby5@baby-choke',bk5:'bback@child-choke',abd:'abdo@child-choke',cgh:'cough@child-choke',cgb:'coughb@baby-choke',pen:'pen@allergy',prs:'press@bleed',flm:'film@burns',ring:'buoy@drown',crl:'crawl@sk-fire',fan:'fan@heat',smi:'smile@stroke',arm:'arms@stroke',tkg:'tickg@tick',tkp:'tickp@tick',twz:'tweez@off-wound',wtr:'water@burns',wre:'eyew@eye',wri:'rinse@off-wound',frb:'flames@sk-fire',pot:'pot@off-water',wsh:'wash@poison',brm:'broom@shock',sip:'sip@off-dehyd',ups:'upst@sk-flood',out:'out@gas',sht:'shut@sk-fire',fit:'runit@fit',wak:'wake@head'};
// ---- How each clip moves: time in, frame number out ----
const beat=t=>{const w=performance.now(),b=FA.beatAt&&w-FA.beatAt<700,p=b?(w-FA.beatAt)*BPM/60000:t*BPM/60;return{dip:.5+.5*Math.cos(2*PI*p),n:b?FA.beatN:Math.floor(p%30)+1}};
const press=(t,n)=>beat(t).dip*(n-1),pp=T=>(t,n)=>(.5-.5*Math.cos(2*PI*t/T))*(n-1),once=(s,d)=>(t,n)=>E((t-s)/d)*(n-1),pan=(t,n,d)=>cl(t/d)*(n-1)*.999,spin=q=>(t,n)=>Math.floor(t*q)%n,flow=q=>(t,n)=>t*q%n,
breath=(t,n)=>cl(t%2/1.95)*(n-1),blow=(t,n)=>{const q=t%1.5;return(q<.5?1-E(q/.45):q<.95?E((q-.5)/.13):1)*(n-1)},thrust=(t,n)=>Math.sin(PI*cl((t%1.5-.3)/.5))**1.4*(n-1),tilt=(t,n)=>{const q=t%3.2;return E((q-.4)/.9)*(1-E((q-2.85)/.3))*(n-1)},hack=(t,n)=>{const q=t%1.9;return(Math.sin(PI*cl((q-.2)/.3))+.8*Math.sin(PI*cl((q-.6)/.3)))*(n-1)};
const HOW={'cpr-a':press,'cpr-s':press,'cpr-f':press,'cpr-c':press,'cpr-b':press,'br-a':breath,'br-c':breath,'br-b':breath,'ls-a':pp(3.2),'ls-c':pp(2.8),'ls-b':pp(2),'ls-l':pp(3.4),'tap-a':pp(.62),'tap-c':pp(.62),'tap-b':pp(.7),'air-a':tilt,'air-c':tilt,'air-b':tilt,bb5:blow,bk5:blow,tb5:thrust,abd:thrust,cgh:hack,cgb:hack,pen:once(.9,.7),prs:once(.5,.9),flm:once(.5,1.3),ring:once(.7,1.7),crl:pan,fan:pp(.8),smi:once(1,1.2),arm:once(1.4,1.7),tkg:once(.6,1.5),tkp:once(.9,2.6),twz:once(.6,1.5),wtr:spin(9),wri:spin(9),wre:spin(8),frb:flow(7),pot:flow(5),wsh:flow(4.6),brm:once(1,1.4),sip:pp(3),ups:pan,out:pan,sht:once(.4,2.4),fit:spin(8),wak:pp(1.5),rec:null};
// Some clips are shown closer up, round this point
const NEAR={'cpr-a':[1.2,62,84],'cpr-c':[1.2,70,88],'ls-l':[1.25,60,110]};
const CUT={wtr:1,wri:1,wre:1,fit:1};
// The recovery position goes through five moves, and waits on each one
const MOVES=[['Near arm out',4],['Hand to cheek',8],['Far knee up',11],['Pull the knee to roll',16],['Lift the chin',19]];
HOW.rec=(t,n,d)=>{const T=(d-.6)/5,i=Math.min(4,Math.floor(t/T)),a=i?MOVES[i-1][1]:0;return a+(MOVES[i][1]-a)*E((t-i*T-.25)/(i===3?1.5:1.15))};
// ---- What sits on top: counters, clocks and short notes, in the same style as the picture labels ----
const wd=(s,z)=>[...s].reduce((a,c)=>a+(/[iIl.,:!’' ]/.test(c)?.30:/[mwMW]/.test(c)?.86:/[A-Z0-9%]/.test(c)?.64:.55),0)*z,
tag=(x,y,s,z=11,a='m')=>{const w=wd(s,z)+13,X=a==='m'?x-w/2:a==='r'?x-w:x;return`<g><rect x="${f1(X)}" y="${f1(y-z*.86)}" width="${f1(w)}" height="${f1(z*1.62)}" rx="${f1(z*.52)}" fill="#0f2430" fill-opacity=".9"/><text x="${f1(X+w/2)}" y="${f1(y+z*.31)}" font-size="${z}" font-weight="700" text-anchor="middle" fill="#fff">${s}</text></g>`},
big=(n,s='',hot)=>`<g><rect x="8" y="8" width="${s?46:38}" height="${s?38:32}" rx="8" fill="#0f2430" fill-opacity=".9"/><text x="${s?31:27}" y="${s?31:32}" font-size="${s?22:23}" font-weight="800" text-anchor="middle" fill="${hot?'#ffc629':'#fff'}">${n}</text>${s?`<text x="31" y="41" font-size="8" font-weight="700" text-anchor="middle" fill="#fff">${s}</text>`:''}</g>`,
sec=t=>{const n=Math.floor(t%10)+1;return big(n,n===1?'second':'seconds')},count=t=>{const b=beat(t);return big(b.n,'',b.dip>.6)},nth=T=>t=>big(Math.floor(t/T)+1),nth5=t=>big(Math.floor(t/1.5)%5+1),
seq=(...L)=>t=>L.filter(([a,b])=>t>=a&&t<b).map(([,,...s])=>tag(...s)).join(''),list=(...L)=>(t,d)=>L.map(([x,y,s],i)=>t>.3+i*((d-1.6)/L.length)?tag(x,y,s,9,'l'):'').join(''),
clock=(a,b)=>(t,d)=>{const s=Math.min(b,Math.floor(a+t));return tag(8,20,`${Math.floor(s/60)}:${String(s%60).padStart(2,0)}`,15,'l')},
puffs=(n,say)=>(t,d)=>tag(8,18,`Puff ${Math.min(n,Math.floor(t/1.6)+1)} of ${n}`,12.5,'l')+(say?tag(8,133,say,8.5,'l'):'');
// An arrow beside the hands that goes down with each press, and how far to press
const arr=(x,y,d)=>`<path transform="translate(${x} ${f1(y+d*7)}) scale(.8)" d="M-3.8 0V17H-10.500L0 28.500L10.500 17H3.800V0z" fill="#ffc629" stroke="#0f2430" stroke-width="2.600" stroke-linejoin="round"/>`,
down=(x,y,s,X,Y)=>t=>count(t)+arr(x,y,beat(t).dip)+tag(X,Y,s,11);
const HUD={'cpr-a':down(97,48,'5 to 6 cm',137,60),'cpr-s':count,'cpr-c':down(116,56,'About 5 cm',158,68),'cpr-b':down(46,52,'4 cm deep',158,18),'br-a':nth(2),'br-c':nth(2),'br-b':nth(2),'ls-a':sec,'ls-c':sec,'ls-b':sec,'ls-l':sec,bb5:nth5,tb5:nth5,bk5:nth5,abd:nth5,rec:(t,d)=>tag(100,14,MOVES[Math.min(4,Math.floor(t/((d-.6)/5)))][0],12)};
// Clips that show the movement themselves don't need the arrow from the still picture
const BARE={rec:1,'cpr-a':1,'cpr-c':1,'cpr-b':1,'air-a':1,bb5:1,tb5:1,bk5:1,abd:1,arm:1,'br-a':1,'br-c':1,'br-b':1};
// ---- Steps that need more than one shot, or something extra on top. d: seconds, c: clip, k: picture, h: what sits on top, x: leave the picture's own labels off ----
const R={};
Object.assign(R,{
'child-cpr':{6:[{d:2.4,h:seq([.5,9,100,16,'Pads on'])},{d:2.6,x:1,h:seq([0,9,100,16,'Stand clear'])},{d:2,c:'cpr-c',h:t=>count(t)+tag(150,16,'Press again')}]},
'adult-cpr':{5:[{d:2.4,h:seq([.5,9,100,16,'Pads on'])},{d:2.6,x:1,h:seq([0,9,100,16,'Stand clear'])},{d:2,c:'cpr-a',h:t=>count(t)+tag(150,16,'Press again')}],6:[{d:5,x:1,h:t=>count(t)+tag(108,17,'Swap every 2 minutes')}]},
'baby-choke':{4:[{d:3,c:'bb5',h:()=>tag(100,130,'5 back blows',12)},{d:3,c:'tb5',h:()=>tag(100,130,'5 chest thrusts',12)}]},
'child-choke':{4:[{d:3,c:'bk5',h:()=>tag(100,130,'5 back blows',12)},{d:3,c:'abd',h:()=>tag(100,130,'5 abdominal thrusts',12)}]},
check:{5:[{d:12,c:'rec'}]},
fit:{0:[{d:6,h:clock(0,5)}],3:[{d:5,c:'fit',h:clock(40,44)}],4:[{d:10,c:'ls-l'},{d:11.5,c:'rec'}]},
poison:{1:[{d:6.5,h:seq([2.8,9,100,18,'Button battery? A&amp;E now',11])}],4:[{d:10,c:'ls-l'},{d:11.5,c:'rec'}]},
hypo:{4:[{d:11.5,c:'rec'}]},
asthma:{2:[{d:16,x:1,h:puffs(10,'Sped up: leave 30 to 60 seconds between')}],3:[{d:9.6,x:1,h:puffs(6,'Sped up: leave 1 to 3 minutes between')}],5:[{d:3},{d:8,h:seq([.3,99,8,18,'The same puffs again',11.5,'l'])}]},
drown:{4:[{d:B30,c:'cpr-a'},{d:4,c:'br-a'}]},
'off-infect':{4:[{d:7.5,x:1,h:list([8,100,'Confused?'],[70,100,'Fast breathing?'],[8,116,'Blotchy, pale or blue?'],[8,132,'Hard to wake?'],[84,132,'No wee all day?'])}]},
'off-water':{2:[{d:7,c:'pot',h:t=>{const s=Math.round(cl((t-1)/5.2)*60);return tag(8,20,s>59?'1:00':'0:'+String(s).padStart(2,0),15,'l')}}]},
'sk-fire':{4:[{d:3},{d:3.5,k:'e-count@em'}]}});
// Emergency steps for when nobody can come, in the order that emerg.js lists them
const EM=['e-fetch@em','','e-tub@em','','','e-count@em','e-flash@em'];
FA.clipNames=Object.keys(C).flatMap(k=>['c/'+k,'c/'+k+'-m']);
const ok=()=>FA.a3&&!document.documentElement.hasAttribute('data-bs'),still=(k,id)=>k.includes('@')?FA.a3.i[k]||FA.a3.k[k.split('@')[0]]:FA.a3.i[k+'@'+id]||FA.a3.k[k];let own;
const clipOf=n=>{if(!own){own={};for(const c in PIC){const q=still(PIC[c]);if(q&&C[c]&&own[q[0]]===undefined)own[q[0]]=c}}return own[n]};
// The shots for one step, or null when only the drawing will do
const memo={};FA.shots=(id,i,d)=>{if(!ok())return null;const m=memo[id+i];if(m!==undefined)return m;const e=id==='_em',P=e?FA.alonePics?.(i):FA.art[id]?.[i];
const L=(R[id]?.[i]||[{d}]).map(s=>{const q=s.k?still(s.k,id):P?(e?still(P.join('@')):still(P,id)):null,c=s.c||(q&&clipOf(q[0]));return q||c?{...s,q,c:C[c]?c:0,h:s.h||HUD[c]}:null});return memo[id+i]=L.every(Boolean)?L:null};
const src=n=>FA.pic(n),pre=(id,i,d)=>FA.shots(id,i,d)?.forEach(s=>{const go=n=>{const u=src(n);if(!u.startsWith('data:'))new Image().src=u};s.c?(go('c/'+s.c),go('c/'+s.c+'-m')):go(FA.a3.f[s.q[0]])});
// Draws one moment. back and top are the two groups in the film's svg. Returns false if the drawing has to do it.
FA.movie=()=>{let on='',N=null;const bad={};return{off(){on=''},fail(k){bad[k]=1;on=''},
draw(back,top,id,i,at,d,one,calm,more){const L=FA.shots(id,i,d);if(!L||bad[id+i])return false;let n=0,t=at;while(n<L.length-1&&t>=L[n].d)t-=L[n++].d;const s=L[n],D=n===L.length-1?Math.max(s.d,d-(at-t)):s.d,key=[id,i,n].join();
if(on!==key){on=key;const c=s.c&&C[s.c],W=960/200;back.innerHTML=`<g class="mv" data-m="${id+i}"><g>${`<image href="${src(c?'c/'+s.c:FA.a3.f[s.q[0]])}" width="200" height="140" preserveAspectRatio="none"/>`}${c?[0,1].map(()=>`<svg x="${(c[1]+2)/W}" y="${(c[2]+2)/W}" width="${(c[3]-4)/W}" height="${(c[4]-4)/W}" viewBox="2 2 ${c[3]-4} ${c[4]-4}" preserveAspectRatio="none" overflow="hidden"><image href="${src('c/'+s.c+'-m')}" width="${c[3]*c[5]}" height="${c[4]*Math.ceil(c[0]/c[5])}" preserveAspectRatio="none"/></svg>`).join(''):''}${s.x||!s.q||BARE[s.c]||(s.c&&s.c!==clipOf(s.q[0]))?'':FA.a3.o[s.q[1]]}</g></g>`;N={cam:back.firstChild.firstChild,f:back.querySelectorAll('svg'),c};const nr=NEAR[s.c];if(nr)N.cam.setAttribute('transform',`translate(${f1(nr[1]*(1-nr[0]))} ${f1(nr[2]*(1-nr[0]))}) scale(${nr[0]})`);if(more)pre(id,i+1,1)}
if(N.c){const c=N.c,q=cl(HOW[s.c](t,c[0],D),0,c[0]-.001),a=Math.floor(q),b=CUT[s.c]?a:HOW[s.c]===HOW.frb||s.c==='pot'||s.c==='wsh'?(a+1)%c[0]:Math.min(c[0]-1,a+1),at_=(e,j)=>e.setAttribute('viewBox',`${j%c[5]*c[3]+2} ${Math.floor(j/c[5])*c[4]+2} ${c[3]-4} ${c[4]-4}`);at_(N.f[0],a);at_(N.f[1],b);N.f[1].setAttribute('opacity',(q-a).toFixed(2))}
else{const u=calm?0:one?.5-.5*Math.cos(2*PI*t/D):(i+n)%2?1-cl(t/D):cl(t/D),z=1+u*(one?.045:.075),x=(i%3-1)*14+100;N.cam.setAttribute('transform',`translate(${f1(x*(1-z)*100)/100} ${f1(64*(1-z)*100)/100}) scale(${z.toFixed(4)})`)}
top.innerHTML=s.h?s.h(t,D):'';return true}}}
}
