// Step drawings. Each is a 200x140 scene. FA.art maps a lesson id to one scene per step.
{
const SK='#f2c9a6',HD='#8d5a3a',W='#fff',J='#8cc4e4',Y='#ffd43b',K='#0c2118',R='#e2483f';
const k_=FA.k,tn=k_.tone,thick=(s,w)=>w>=9&&k_.hex(s);
// Every shape is lit from the upper left. Wide strokes get a lighter top edge.
const c=(x,y,r,f)=>`<circle cx="${x}" cy="${y}" r="${r}" fill="${r>3?tn(f):f}"/>`;
const l=(s,w,d)=>{const p=(s,w,x='')=>`<path d="${d}" fill="none" stroke="${s}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"${x}/>`;return thick(s,w)?p(k_.dk(s,.2),w)+p(s,k_.n1(w*.72),` transform="translate(${k_.n1(-w*.07)} ${k_.n1(-w*.1)})"`):p(s,w)};
const f=(s,d)=>`<path d="${d}" fill="${tn(s)}"/>`;
const r=(x,y,w,h,s,q=5)=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${q}" fill="${tn(s)}"/>`;
const t=(x,y,z,s,k=W)=>`<text x="${x}" y="${y}" font-size="${z}" font-weight="800" fill="${k}" text-anchor="middle" font-family="Overpass,Arial,sans-serif">${s}</text>`;
const ar=(x,y,X,Y2,s=Y)=>{const a=Math.atan2(Y2-y,X-x),p=(o)=>`${(X-11*Math.cos(a+o)).toFixed(1)} ${(Y2-11*Math.sin(a+o)).toFixed(1)}`;return l(s,5,`M${x} ${y}L${X} ${Y2}M${p(.6)}L${X} ${Y2}L${p(-.6)}`)};
const floor='';
const eyes=(x,y,g=6)=>l('#6b4128',2.5,`M${x-g-3} ${y}q3 3 6 0M${x+g-3} ${y}q3 3 6 0`);
const open=(x,y,g=6)=>c(x-g,y,2,K)+c(x+g,y,2,K);
const lie=(legs='M104 106H176')=>c(34,100,14,SK)+l(J,15,legs)+l(W,26,'M62 102H98')+l(SK,8,'M66 106L94 111');
const kneel=c(122,28,13,HD)+l(K,14,'M128 92L154 112H122')+l(Y,24,'M122 56L128 86');
const arm=(x,y)=>l(HD,9,`M120 56L${x} ${y}`);
const face=c(84,86,33,SK)+f(SK,'M76 56l8-13 8 13z')+l(W,44,'M146 98H210')+l(SK,24,'M112 92H136')+l('#6b4128',3,'M58 74q4-5 9-5M106 64q4 2 5 6');
const sit=c(36,18,14,HD)+l(Y,34,'M36 54V88')+l(K,28,'M44 106H140V140');
const fore=l(SK,30,'M-10 86H132')+l(SK,24,'M132 86H156')+l(SK,8,'M156 78H178M158 88H182M156 97H176');
const tap=f('#cfd8d3','M70 6h34q20 0 20 20v16h-20V28H70z')+r(60,0,14,34,'#aab8b0',3);
const stand=(x,s=Y)=>l(K,14,`M${x} 130V88`)+l(s,26,`M${x} 80V50`)+c(x,24,14,HD);
const baby=(up)=>c(152,up?86:90,15,SK)+l(W,24,'M92 80L126 82')+l(SK,8,'M82 78L64 72M84 84L66 88')+(up?eyes(152,80,5):'');
const A={
eye:()=>f(W,'M20 70Q100 0 180 70Q100 140 20 70z')+c(100,70,28,'#00733f')+c(100,70,13,K)+c(108,62,5,W),
soap:()=>l(HD,26,'M0 104L78 78')+l(HD,26,'M200 104L122 78')+r(74,58,54,28,Y,10)+c(66,42,9,W)+c(88,34,12,W)+c(114,40,8,W)+c(136,48,10,W)+c(102,18,5,W),

};
FA.h={c,l,f,r,t,ar,floor,stand,eyes,tap,SK,HD,W,J,Y,K,R};FA.sc=A;
// FA.bg says where a drawing happens. true means the drawing brings its own place with it.
FA.bg={};const base='<rect class="b0" width="200" height="140" style="fill:var(--sec,#00733f)"/>';
FA.wrap=(s,b)=>`<svg viewBox="0 0 200 140" preserveAspectRatio="xMidYMid slice" aria-hidden="true" class="art">${base}${b===true?'':typeof b==='function'?b():b?`<rect class="bk" width="200" height="140" fill="${b}"/>`:k_.studio()}${s}</svg>`;
// The drawn version. The second value is the lesson it's for, which decides who is in the picture.
FA.alt={};FA.sketch=(k,id)=>{if(FA.alt[k])return FA.alt[k]();k_.cast(id||'p-'+k);return FA.wrap(A[k]?A[k]():'',FA.bg[k])};
// The HD version: a picture rendered in 3D, with its labels as live text on top so they're always sharp.
// Battery saver uses the drawing, and so does any picture that isn't on this device yet. big is for anything wider than a thumbnail.
FA.pic=n=>FA.pk?FA.pk(n):'art/'+n+'.webp';
FA.draw=(k,id,big)=>{const a=FA.a3,q=a&&!document.documentElement.hasAttribute('data-bs')&&(a.i[k+'@'+(id||'')]||a.k[k]);return q?`<svg viewBox="0 0 200 140" preserveAspectRatio="xMidYMid slice" aria-hidden="true" class="art a3" data-k="${k}" data-l="${id||''}"><rect class="b3" width="200" height="140"/><image href="${FA.pic((big?'':'s/')+a.f[q[0]])}" width="200" height="140" preserveAspectRatio="none"/>${a.o[q[1]]}</svg>`:FA.sketch(k,id)};
document.addEventListener('error',e=>{const t=e.target,s=t?.tagName==='image'&&!t.closest?.('.mv,.rr')&&t.closest?.('.a3,.fv');if(!s)return;const k=s.dataset.k,d=document.createElement('div'),f=!k&&s.closest('[data-film]')?.dataset.film;if(k){d.innerHTML=FA.sketch(k,s.dataset.l);s.replaceWith(d.firstChild)}else if(f)t.parentNode.innerHTML=FA.poster(f,1)},true);
FA.art={
'sk-fire':['flames','crawl','feel','shut','phone','seal'],'sk-flood':['radio','off','upst','nocar','phone','soap'],'sk-power':['house','p105','torch','off','fridge','room'],'sk-fallout':['drop','house','centre','shower','shut','radio'],'sk-leave':['mapp','bag','off','seat','note','pin'],
'sk-warm':['house','room','curtain','bed','layers','mug'],'sk-toilet':['flush','bucket','pit','pit2','lidpit','soap'],'sk-signal':['phone','text','pin','whistle','eye','bright'],'sk-map':['mapp','compass','walk','rail','clock','stop'],
'sk-forage':['sure','berry','shroom','hemlock','river','cook'],'sk-grow':['seedp','spring','trench','earth','blight','sack'],'sk-store':['tins','squash','dry','jam','tub','eye'],'sk-group':['meet','swap','shake','cupb','watch','cheer'],
drown:['phone','buoy','listen','bchild','twohands','side'],gas:['out','off','phone','listenlie','out'],heat:['legsup','nocloth','cup','fan','clock','phone'],shock:['look','off','broom','listenlie','water'],
check:['look','tap','phone','airway','listen','side','listenlie'],
'baby-cpr':['tap','airway','listen','bbaby','thumbs','bbaby','aed'],'child-cpr':['tap','airway','listen','bchild','onehand','bchild','aed'],'adult-cpr':['tap','phone','listen','twohands','bchild','aed','swap'],
'baby-choke':['cough','phone','bbaby5','tbaby5','phone','thumbs'],'child-choke':['cough','bback','eye','abdo','phone','onehand'],
burns:['clear','water','ring','warm','film'],bleed:['press','phone','shard','press','layup','listenlie'],head:['wake','hug','cold','press','eye'],
fit:['clock','clear','cushion','eye','side','clock'],ill:['thermo','colour','glass','wake','nappy','cup'],allergy:['pen','phone','legsup','bee','pen','listenlie'],poison:['packet','phone','packet','wash','side'],
'off-wound':['press','wash','rinse','tweez','dress','eye'],'off-infect':['sore','edge','dress','raise','wake','go'],'off-dehyd':['nappy','milk','sachet','sip','cup','wash'],
'off-cold':['house','wet','warm','skin','mug','listenlie'],'off-water':['river','strain','pot','lid','lid'],'off-bone':['still','press','splint','splint','fingers','raise']};
}
