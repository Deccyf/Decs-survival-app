// The road half of the game: stops, packing list, events and scenery. The rules that use them are in game.js.
// Effects: h health, s spirits, f food days, w water days, m miles, d days that pass.
// Extras: on or off, something you have. p, [adults, children] who join. ill, [what, days]. sw, things to swap. kit, uses of the first aid kit. need, what you must have to choose it. r, a list of [chance, text, effects, extras] that luck picks from.
FA.road={
// The route, with miles from Leicester. Distances are straight lines between the real places, plus a fifth for bends.
stops:[['start','Leicester',0],['rut','Rutland Water',24],['nene','Oundle and the River Nene',41],['hunt','Huntingdon',60],['roy','Royston',85],['stn','Stansted Airport',104],['epp','Epping Forest',125],['dart','the Thames at Dartford',144],['blk','Blackfen',153],['str','Strood',173],['snod','Snodland',179],['farm','the farm at Wateringbury',186]],
// The cart: [key, name, kilos, why take it]
cap:110,dayFood:2.7,dayWater:12,
pack:[['tent','Tents',10,'Somewhere dry to sleep'],['layers','Waterproofs and warm layers',9,'Cold and rain do less harm'],['stove','Camping stove and pot',4,'Boils water quickly, so fewer stomach bugs'],['kit','First aid kit',4,'Patches people up five times'],['wheel','Spare wheel',7,'A broken wheel won’t cost you two days'],['rope','Tarpaulin and rope',6,'Helps in storms and at rivers'],['swaps','Coffee, batteries and chocolate',8,'Four things to swap on the way'],['radio','Wind-up radio',1,'Tells you tomorrow’s weather'],['toys','A football and some toys',3,'Keeps spirits up'],['karaoke','Karaoke machine',20,'Entirely unnecessary']],
best:['tent','layers','stove','kit','wheel','rope','toys'],
names:['Sam','Alex','Jo','Robin','Charlie','Frankie','Ash','Billie','Ray','Pat','Kit','Max'],
wx:{fine:['Fine',1,''],sun:['Sunny',1.05,'Good walking weather'],cloud:['Grey and dry',1,''],rain:['Rain',.82,'Slower going, but you can fill up on water'],storm:['A storm',.45,'Hardly worth going out in'],fog:['Fog',.75,'Easy to get lost'],frost:['Hard frost',.9,'Cold nights without warm layers'],snow:['Snow',.5,'Slow and very cold'],heat:['Baking hot',.8,'You’ll drink much more']},
pace:[['Easy',6,'Kinder on everyone'],['Steady',9,'What most groups can keep up'],['Hard',13,'Quick, but people get hurt']],
eat:[['Full meals',1],['Small meals',.65],['Scraps',.4]],
ills:{bug:['a stomach bug',5,2.4],blister:['bad blisters',3,1],ankle:['a twisted ankle',4,1.2],fever:['a fever',4,2.2],back:['a bad back',3,1],cold:['a heavy cold',3,1]},
// What happens to people: [what, how likely, text]
sick:[['bug',5,'{A} has dysentery.'],['bug',3,'{A} has been sick since breakfast.'],['blister',5,'{A} has blisters the size of pound coins.'],['ankle',4,'{A} has twisted an ankle in a rabbit hole.'],['fever',3,'{A} has a fever and can’t stop shivering.'],['back',3,'{A} has put their back out lifting the cart.'],['cold',4,'{A} has a heavy cold, and is being very brave about it.']],
// Things that just happen: [how likely, text, effects, extras]. if: has, hasnt, wx, m (months)
news:[
[3,'You find a road atlas from 1998. Most of it’s still true.','m3 s2'],
[3,'A farmer gives you all a lift on a hay trailer.','m7 s6'],
[3,'You pass a farm shop with an honesty box. You leave an IOU.','f2 s2'],
[3,'The hedges are full of raspberries.','f0.7 s4',{m:[6,7,8]}],
[4,'Blackberries, for five miles straight. Everyone’s hands are purple.','f1 s5',{m:[8,9,10]}],
[3,'The path’s covered in sweet chestnuts.','f1.2 s3',{m:[10,11]}],
[3,'Someone’s left bottles of clean water by the road, with a note saying “Take one”.','w1 s5'],
[3,'A church hall is handing out soup. No questions, no charge.','f0.5 h4 s4'],
[2,'You meet a choir walking to Norwich. Everyone sings until dark.','s10'],
[3,'{A} finds a torch that works. It’s the best day of their life.','s5'],
[2,'A woman swaps you six pairs of dry socks for a good story.','h3 s4'],
[3,'You smell the bakery a mile before you see it. It’s open.','f1.5 s8'],
[3,'The sun comes out, and someone tells a joke that’s actually funny.','s6',{wx:['fine','sun','cloud']}],
[2,'You find a sealed sack of dog biscuits. Nobody mentions it at dinner.','f1 s-2',{hasnt:'dog'}],
[2,'You find a sealed sack of dog biscuits. One of you is thrilled.','f0.5 s7',{has:'dog'}],
[3,'A boy on a bike warns you about a flooded road ahead.','m4 s1'],
[3,'You join an old railway path. No tracks, no hills, no traffic.','m5 s4'],
[2,'{T} says a first proper word. It’s “cart”.','s9'],
[2,'A vet checks everyone over. “Technically, you’re all animals.”','h9 s2'],
[2,'There’s a box of batteries in a bus shelter, still in the wrapper.','s2',{sw:1}],
[3,'Somebody’s painted KEEP GOING on the side of a barn.','s6'],
[2,'A retired postman knows every footpath for ten miles.','m5 s2'],
[3,'A pub lets you sleep in the function room.','h5 s8'],
[2,'Two horses follow you for an hour, like they’re in charge.','s4'],
[2,'You find an unopened box of plasters and bandages in an abandoned car.','h2',{kit:2}],
[2,'A scout group shares its campfire. They’re far better at this than you are.','h3 s7'],
[2,'You find a trampoline. You lose an hour, and nobody minds.','m-2 s11'],
[2,'A lollipop lady stops the traffic for you. There isn’t any traffic.','s6'],
[2,'An army truck slows down and somebody throws out ration packs.','f2.5 s4'],
[2,'A beekeeper gives you a jar of honey. It’s gone by the evening.','f0.4 s7',{m:[5,6,7,8,9]}],
[3,'You walk the wrong way for an hour. Nobody admits whose idea it was.','m-3 s-3'],
[3,'A swan won’t let you past. You go round.','m-1 s1'],
[2,'A long argument about whether soup is a drink passes four whole miles.','s3'],
[3,'{A} has been humming the same tune since Tuesday.','s-4'],
[2,'A goose joins the group. It leaves at lunchtime, without saying why.','s3'],
[2,'You pass a garden centre. Three people want to go in.','m-1 s2'],
[2,'A man on a mobility scooter overtakes you. He waves.','s2'],
[2,'{T} throws a shoe off the cart, somewhere in the last four miles.','m-2 s-1'],
[3,'Fog. You can’t see the far end of the cart.','m-3 s-2',{wx:['fog']}],
[3,'Miles of parked lorries block the road, and you have to squeeze the cart past every one.','m-4 s-2'],
[3,'A fox gets into the food bag.','f-1.5 s-3',{hasnt:'dog'}],
[3,'Someone helps themselves to your food in the night.','f-2 s-5',{hasnt:['dog','watch']}],
[2,'Someone creeps up to the cart at 2 am. The dog has opinions about that.','s4',{has:'dog'}],
[2,'The person on watch chases off a thief. It turns out to be a badger.','s5',{has:'watch'}],
[3,'One of the water bottles has split.','w-1 s-1'],
[2,'{A} leaves the matches out in the rain.','s-4',{wx:['rain','storm']}],
[2,'{A} sits on a wasps’ nest. Everybody runs.','h-4 m1 s-2',{m:[6,7,8,9]}],
[3,'The bridge on the map isn’t there any more.','m-5 s-3'],
[2,'The football goes into a canal. You hold a minute’s silence.','s-6',{has:'toys',off:'toys'}],
[3,'There’s a hole in the food bag. Behind you, the pigeons are delighted.','f-1 s-2'],
[3,'Everyone’s boots are soaked through.','h-3 s-3',{wx:['rain','storm','snow']}],
[2,'A cow is sitting on the path. It isn’t moving, so you do.','m-2 s1'],
[2,'It hails. It isn’t even the right season.','h-2 s-3',{wx:['rain','storm']}],
[2,'The tent blows down at 2 am. In the rain. In a field of thistles.','h-4 s-6',{has:'tent',hasnt:'rope',wx:['rain','storm']}],
[2,'The wind tries to take the tent. The extra rope says no.','s3',{has:['tent','rope'],wx:['rain','storm']}],
[2,'The stream’s dry. You ration sips until you find another.','w-1 h-2 s-3',{wx:['heat','sun']}],
[3,'It’s so cold that the water bottles freeze.','w-0.5 h-3 s-3',{wx:['frost','snow']}],
[2,'A snowball fight breaks out. {T} wins.','s10',{wx:['snow']}],
[2,'The donkey won’t cross a puddle. Talks take an hour.','m-2 s4',{has:'donkey'}],
[2,'The donkey eats a map. It wasn’t the one you needed.','s4',{has:'donkey'}],
[2,'The luggage trolley squeaks. All day. Every wheel.','s-3',{has:'trolley'}],
[3,'Karaoke by the campfire. {A} won’t give the microphone back.','s9',{has:'karaoke'}],
[2,'Half a village turns up to hear the karaoke, and they’ve brought pies.','f2 s8',{has:'karaoke'}],
[2,'The radio plays an entire song before it cuts out. Nobody speaks until it’s over.','s7',{has:'radio'}],
[2,'The nurse treats a farmer’s hand. He pays in sausages.','f1.5 s3',{has:'nurse'}],
[2,'The dog brings you a stick, a glove and somebody’s sandwich.','f0.2 s5',{has:'dog'}],
[2,'Everyone sleeps in a bus shelter. It’s a bus shelter.','h-3 s-4',{hasnt:'tent'}],
[2,'You pass a house with every light on. Nobody’s in. It’s solar.','s2'],
[2,'{A} insists they can smell the sea. You’re in Cambridgeshire.','s3',{mi:[41,90]}],
[2,'A sign says LONDON 30. Somebody’s added “don’t bother”.','s-1',{mi:[95,140]}],
[2,'You can see the tops of the towers in London. No lights.','s-3',{mi:[118,150]}],
[2,'“Welcome to Kent.” There’s a cheer you can hear for miles.','s10',{mi:[144,160],once:1}]],
// Spare wheel, or not
wheel:[['A wheel comes off the cart. The spare’s on in ten minutes, and everyone’s very smug.','s4'],['A wheel comes off the cart, and there’s no spare. Mending it takes two days.','d2 s-7']],
// The farm: random happenings, about one every two weeks
farm:[
[3,'The hens have laid more than you can carry.','f4 s3'],[2,'A swarm of bees moves into an empty hive.','f4 s6',{m:[5,6,7]}],[3,'Somebody digs up a row of potatoes that everyone had forgotten.','f5 s3'],[3,'Perfect growing weather.','g7 s2',{m:[4,5,6]}],[2,'A traveller mends your pump in return for dinner.','w8 f-0.5'],[3,'Film night, on a bedsheet, in the barn.','s10'],[2,'The toddlers have learned to shut gates. Lives are changed.','s6'],[2,'{A} builds a swing.','s8'],[2,'A letter arrives. An actual letter, from friends you’d lost touch with.','s10'],[3,'The apple trees are bending over.','f8 s4',{m:[9,10]}],[2,'You find a dry stack of logs behind the barn.','o9 s2'],[2,'The village holds a market in your yard.','f4 s7'],[2,'{A} finds a fiddle, and learns one tune. Only one.','s4'],[2,'A stray cat moves in. The mice move out.','f3 s4'],[2,'The well-dressed man at the gate turns out to be a dentist. He stays for a week.','h8 s2'],[2,'You’re given a ewe in lamb. Then there are three of them.','f5 s8',{m:[2,3,4]}],
[3,'Slugs.','g-7 s-3',{m:[4,5,6,7,8]}],[3,'Deer get into the crops overnight.','g-6 s-3',{m:[4,5,6,7]}],[2,'A gale takes the polytunnel two fields away.','g-5 s-3',{m:[1,2,3,11,12]}],[3,'Mice get into the oats.','f-4 s-2'],[3,'Everyone has a cold. Everyone.','h-7 s-3'],[2,'A water barrel splits.','w-8 s-2'],[2,'The log pile collapses on {A}. Mostly on their pride.','h-4 o-3'],[2,'A batch of chutney goes wrong. It takes the pan with it.','f-2 s-1'],[3,'Nobody will say who used the last of the soap.','s-6'],[2,'The goats eat the washing.','s2',{has:'goats'}],[2,'The cow gets out. She’s found in the church.','s5',{has:'cow'}],[2,'The dog has learned to open the pantry.','f-2 s3',{has:'dog'}],[2,'The donkey has made friends with the postman.','s6',{has:'donkey'}],[2,'It rains for nine days. {A} starts a countdown on the wall.','s-6 w6',{m:[1,2,3,10,11,12]}],[2,'You wake to snow, and total silence. Nobody works. Nobody minds.','s8',{m:[12,1,2]}]]
};
// The scenery. Everyone who's walking is drawn, and so are the cart, the weather and the next stop.
{const {c,l,f,r}=FA.h,N=n=>[...Array(Math.max(0,n)).keys()],
PAL=[['#a9c4d6','#e8f0f3','#a9bdb8','#8fa9a0','#a3b5a2'],['#8fd0ee','#e6f5fb','#b4d6a0','#86bd72','#7fb56c'],['#6fbfe6','#dff2fb','#cdd48c','#9cbd62','#93b85c'],['#e6b887','#fdebcf','#d3a968','#b08a48','#a5975a']],
HC=['#c8382c','#2f6fb3','#e8a12c','#1f8f63','#7a55b8','#d1573a'],SK=['#f0c7a4','#c98d63','#8a5a3b','#e3b08a'],HR=['#3a2418','#6b4526','#22180f','#a8642c'],
man=(x,b,k,col,s,h,i,sick)=>`<g transform="translate(${x} ${b}) scale(${k})"><g class="tw" style="animation-delay:${-(i*137%360)}ms">${l('#22303a',4.6,i%2?'M-3 0L-1-12M4-1L1-12':'M-5-1L-1-12M3 0L1-12')}${r(-7,-30,14,20,col,6)}${l(s,4,i%2?'M-6-26L-10-16M6-26L11-18':'M-6-26L-11-18M6-26L9-15')}${c(sick?-2:0,sick?-34:-37,6.6,s)}${f(h,`M${sick?-8.6:-6.6} ${sick?-35:-38}a6.600 6.600 0 0 1 13.200 0q-6.600-3-13.200 0z`)}</g></g>`,
tree=(x,b,k,se,p)=>`<g transform="translate(${x} ${b}) scale(${k})">${r(-3,-8,6,14,'#5a3b22',1)}${se===0?l('#5d4634',3.4,'M0 0V-36M0-16L-13-31M0-21L12-36'):c(0,-26,19,p)+c(-12,-17,12,p)+c(12,-16,12,p)}</g>`,
house=(x,b,w,h,wall,roof,lit)=>r(x,b-h,w,h,wall,1)+f(roof,`M${x-5} ${b-h}L${x+w/2} ${b-h-w*.42}L${x+w+5} ${b-h}z`)+r(x+w*.16,b-h*.72,w*.24,h*.32,lit?'#ffdf94':'#4a5a66',1)+r(x+w*.6,b-h*.72,w*.24,h*.32,'#4a5a66',1)+r(x+w*.4,b-h*.42,w*.2,h*.42,'#3f5d6d',1),
SPOT={
start:b=>house(214,b,40,34,'#b5674a','#6b3225')+house(262,b,40,34,'#c08d72','#7f3f2e',1)+house(310,b,40,34,'#a85c44','#5c2c20'),
rut:b=>`<ellipse cx="300" cy="${b+3}" rx="150" ry="13" fill="#6fb2d6"/>`+l('#fff',2,`M220 ${b+2}h30M290 ${b+6}h42M340 ${b-1}h24`)+r(268,b-22,24,20,'#e9dfc8')+r(274,b-44,12,24,'#e9dfc8')+f('#8a4a34',`M271 ${b-44}L280 ${b-54}L289 ${b-44}z`),
nene:b=>f('#6fb2d6',`M196 ${b+14}Q250 ${b-6} 390 ${b-4}V${b+14}z`)+l('#d9cdb4',6,`M226 ${b+4}Q250 ${b-20} 276 ${b}Q302 ${b-22} 328 ${b-3}Q350 ${b-20} 376 ${b-6}`)+l('#c9bb9d',5,`M218 ${b-13}H390`),
hunt:b=>N(4).map(i=>f(['#d8472f','#2f6fb3','#e8a12c','#1f8f63'][i],`M${212+i*42} ${b-20}l17-13 17 13z`)+r(215+i*42,b-20,28,3,'#fff',0)+l('#6b4526',2,`M${217+i*42} ${b-18}V${b}M${241+i*42} ${b-18}V${b}`)+r(218+i*42,b-8,22,8,'#a8743c',1)).join(''),
roy:b=>f('#d6cfae',`M200 ${b}Q290 ${b-34} 390 ${b-10}V${b+10}H200z`)+r(300,b-46,16,26,'#cfc6b2')+r(316,b-36,38,18,'#d9d1bf')+f('#6b7780',`M297 ${b-46}L308 ${b-70}L319 ${b-46}z`)+f('#7d5a44',`M314 ${b-36}L335 ${b-48}L357 ${b-36}z`),
stn:b=>r(330,b-58,9,58,'#d5dbe0',1)+f('#8fa3b1',`M320 ${b-58}h29l-4-13h-21z`)+[[214,'#e8752c'],[262,'#2f6fb3']].map(([x,k])=>r(x,b-15,46,9,'#fff',4)+f(k,`M${x+1} ${b-13}l-4-15h7l9 14z`)+f('#b9c4cc',`M${x+18} ${b-8}l-7 11h6l13-11z`)+N(5).map(i=>c(x+15+i*6,b-11,1.200,'#4a5a66')).join('')).join(''),
epp:(b,se,p)=>N(11).map(i=>tree(196+i*20,b+(i%3)*2,.95+(i%4)*.13,se,['#4d8b4a','#3f7a40','#5d9a52'][i%3])).join(''),
dart:b=>f('#6fa9c9',`M190 ${b+14}V${b-1}H390V${b+14}z`)+l('#c3ced6',4,`M196 ${b-14}Q292 ${b-26} 390 ${b-16}`)+[246,322].map(x=>l('#9fb0bc',5,`M${x} ${b+3}V${b-66}`)+N(6).map(i=>l('#c3ced6',1.100,`M${x} ${b-64+i*4}L${x-9-i*7} ${b-20-(i<2?0:0)}M${x} ${b-64+i*4}L${x+9+i*7} ${b-20}`)).join('')).join(''),
blk:b=>N(4).map(i=>house(206+i*44,b,36,30,['#e6dcc6','#d9c3a5','#efe6d3','#cbb393'][i],['#a8492c','#7f3f2e','#94402a','#6b3225'][i],i===1)).join(''),
str:b=>house(204,b,40,34,'#b5674a','#6b3225',1)+house(252,b,42,36,'#c08d72','#7f3f2e',1)+r(318,b-46,40,46,'#c7bfae',0)+N(4).map(i=>r(316+i*12,b-53,7,8,'#c7bfae',0)).join('')+r(332,b-16,12,16,'#5a5348',5),
snod:b=>f('#eef0e8',`M196 ${b}Q236 ${b-46} 290 ${b-34}T390 ${b-50}V${b+4}H196z`)+f('#8fb876',`M196 ${b-3}Q236 ${b-52} 290 ${b-41}T390 ${b-57}V${b-44}Q340 ${b-26} 290 ${b-30}T196 ${b+2}z`)+f('#6fb2d6',`M190 ${b+14}Q270 ${b-6} 390 ${b+2}V${b+14}z`),
farm:b=>r(270,b-34,62,34,'#efe4cc',2)+f('#a8492c',`M262 ${b-34}L301 ${b-62}L340 ${b-34}z`)+r(318,b-62,9,18,'#8a4a34',1)+r(278,b-25,13,13,'#ffdf94',1)+r(310,b-25,13,13,'#ffdf94',1)+r(295,b-19,11,19,'#3f6d58',1)+f('#8a4a34',`M212 ${b}V${b-26}L232 ${b-40}L252 ${b-26}V${b}z`)+r(225,b-18,14,18,'#5c3024',0)};
SPOT.hb=SPOT.str;
const drawn=q=>{const m=q.month,se=m<2||m===11?0:m<5?1:m<8?2:3,P=PAL[se],wx=q.wx,wet=wx==='rain'||wx==='storm',dim=wx==='storm',snow=wx==='snow',B=122,A=Math.min(13,q.a),F=q.fl||{},ill=q.ill||0,sp=SPOT[q.spot],W=x=>wet||wx==='fog'||snow||wx==='cloud'?x[1]:x[0],
back=N(9).map(i=>tree(-150+i*88+(i*37%40),B+2+(i%2)*3,.62+(i*29%30)/100,se,se===3?['#c9752c','#d99a35','#b85c2a'][i%3]:P[3])).join(''),
sky=dim?['#56677a','#a7b2ba']:wet||snow||wx==='cloud'||wx==='fog'?['#9fb2be','#dfe6e9']:[P[0],P[1]];
// everyone, strung out in front of and behind the cart
const at=F.donkey?[272,296,96,72,318,48,340,24,360,120,378,8,-8]:[232,258,96,72,284,48,308,24,332,120,356,8,374],who=N(A).map(i=>man(at[i],176+(i%3)*4,.98,HC[i%6],SK[i*7%4],HR[i*5%4],i,i>=A-ill)).join(''),kids=Math.min(7,q.c);
return`<svg viewBox="0 0 390 212" role="img" aria-label="${q.a} adults and ${q.c} ${q.c===1?'child':'children'} on the road with a handcart. ${FA.road.wx[wx]?.[0]||''}."><defs><linearGradient id="tr-s" x2="0" y2="1"><stop offset="0" stop-color="${sky[0]}"/><stop offset="1" stop-color="${sky[1]}"/></linearGradient></defs>${r(-900,-300,2300,460,'url(#tr-s)',0)}
${wx==='heat'?c(330,34,26,'#ffb52e')+c(330,34,36,'#ffc93c').replace('/>',' opacity=".35"/>'):wet||snow||wx==='fog'||wx==='cloud'?`<g fill="#fff" opacity="${dim?.25:.7}"><ellipse cx="80" cy="34" rx="56" ry="13"/><ellipse cx="300" cy="24" rx="70" ry="14"/><ellipse cx="190" cy="48" rx="46" ry="10"/></g>`:c(330,34,17,se===0?'#fdf6dc':'#ffc93c')}
<g class="l1"><path d="M-500 ${B}Q-330 ${B-40} -170 ${B-14}T130 ${B-22}T440 ${B-16}T760 ${B-20}V260H-500z" fill="${P[2]}"/><path d="M-500 ${B+4}Q-250 ${B-18} -40 ${B-3}T360 ${B-6}T760 ${B-2}V260H-500z" fill="${snow?'#eef3f4':P[3]}"/>${sp?`<g class="sp">${sp(B+3,se,P[3])}</g>`:''}${back.replace(/<g transform="translate\((\d+)/g,(z,x)=>sp&&+x>186?'<g opacity="0" transform="translate('+x:z)}</g>
<path d="M-900 ${B+8}H1400V600H-900z" fill="${snow?'#f3f7f8':wx==='frost'?'#cbd8cf':P[4]}"/><path d="M-900 150H1400V196H-900z" fill="${snow?'#d6dee2':wet?'#6d7378':'#8b8478'}"/><g class="l2">${N(24).map(i=>r(-300+i*46,171,24,3,snow?'#eef3f4':'#e9e2cf',1)).join('')}</g>
${F.dog?`<g transform="translate(${A>4?192:120} 194)"><g class="tw">${l('#8a5a34',3,'M-7-4L-9 2M5-4L7 2')+r(-10,-12,18,9,'#8a5a34',4)+c(11,-13,5,'#8a5a34')+f('#5d3a1f','M8-17l1-6 4 4z')+l('#8a5a34',2.600,'M-9-10l-6-6')+c(13,-14,1,'#111')}</g></g>`:''}
<g class="tw ct">${F.donkey?`${l('#6b4526',3,'M196 158H214')}<g transform="translate(224 184)">${l('#45403d',4,'M-12-8L-14 2M-6-8V2M9-8L8 2M14-8L17 2')+r(-16,-25,33,18,'#625b57',8)+f('#625b57','M12-22L22-38 32-34 22-16z')+r(19,-40,17,11,'#625b57',5)+l('#625b57',4,'M21-39l-3-10M26-40l1-10')+c(28,-35,1.300,'#111')+c(35,-33,3,'#d9d3cb')}</g>`:l('#6b4526',3.500,'M196 164L226 160')}
${r(134,146,66,18,'#a8743c',2)}${r(134,152,66,3,'#8d5e34',0)}${r(140,132,18,15,'#d9c08c',2)}${F.tent?r(158,136,26,11,'#1f8f63',5):''}${r(184,130,12,17,'#5aa6d0',2)}${N(Math.min(4,kids)).map(i=>c(146+i*13,F.tent?127:134,5.200,SK[(i*3+1)%4])+f(HR[(i*3+2)%4],`M${140.800+i*13} ${F.tent?126:133}a5.200 5.200 0 0 1 10.400 0q-5.200-2.500-10.400 0z`)+r(141+i*13,F.tent?131:138,10,7,HC[(i+3)%6],3)).join('')}${[152,184].map(x=>c(x,170,12,'#4a2f1b')+c(x,170,8.500,'#c9a878')+l('#4a2f1b',2,`M${x-8} 170h16M${x} 162v16`)+c(x,170,2.500,'#4a2f1b')).join('')}</g>
${who}${N(Math.max(0,kids-4)).map(i=>man(66+i*24,188,.6,HC[(i+1)%6],SK[i*3%4],HR[i%4],i+20)).join('')}
${wet?`<g stroke="#e6f1f7" stroke-width="1.600" stroke-linecap="round" opacity=".7" class="rn">${N(dim?70:42).map(i=>{const x=i*53%470-30,y=i*37%210;return`<path d="M${x} ${y}l${dim?-9:-4} 13"/>`}).join('')}</g>`:snow?`<g fill="#fff" class="rn">${N(60).map(i=>c(i*53%430-10,i*37%205,1.400+i%3*.6,'#fff')).join('')}</g>`:wx==='fog'?r(-900,60,2300,160,'#e9eef0',0).replace('/>',' opacity=".55"/>'):''}</svg>`}
// The same scene made from rendered pictures: a real sky, hills for the season, the road, the next stop, and a walking strip of eight frames for each person and animal.
// Feet are drawn at 180 and the horizon is at 112, so anything lower down is nearer and bigger. Battery saver uses the drawing above.
const TOP={fine:'#7a92c8',sun:'#91aad8',cloud:'#caced9',rain:'#b3b5c0',storm:'#6f7276',frost:'#94a2b8',snow:'#b0bcd2',fog:'#c9ced5',heat:'#6083ad'},u=n=>FA.pic('road/'+n),v2=n=>+n.toFixed(2),
im=(n,x,y,w,h,a='')=>`<image href="${u(n)}" x="${v2(x)}" y="${v2(y)}" width="${v2(w)}" height="${v2(h)}" preserveAspectRatio="none"${a}/>`,
// a layer that carries on past both ends by turning the same picture round
wide=(n,x,y,w,h)=>`${im(n,x,y,w,h)}<g transform="translate(${2*x+.6} 0) scale(-1 1)">${im(n,x,y,w,h)}</g><g transform="translate(${2*(x+w)-.6} 0) scale(-1 1)">${im(n,x,y,w,h)}</g>`,
rep=(n,x,y,w,h,o)=>N(6).map(i=>{const j=i-3,X=x+j*(w-o);return j%2?`<g transform="translate(${v2(2*X+w)} 0) scale(-1 1)">${im(n,X,y,w,h)}</g>`:im(n,X,y,w,h)}).join(''),
step=(n,[x0,x1,y0,y1],x,y,ill)=>{const s=(y-112)/68,w=x1-x0,h=y1-y0,q=`<svg x="${v2(x+x0*s)}" y="${v2(y+(y0-180)*s)}" width="${v2(w*s)}" height="${v2(h*s)}" viewBox="0 0 ${w} ${h}">${im(n,0,0,w*8,h,` class="stp" style="--w:-${w*8}px"`)}</svg>`;return ill?`<g transform="rotate(7 ${x} ${y})">${q}</g>`:q},
MAN=[-26,44,124,189],TOT=[-18,30,143,188],DONK=[-34,44,118,190],DOG=[-26,32,150,188],CX=165;
FA.roadNames=[...Object.keys(TOP).map(k=>'sky-'+k),...['spring','summer','autumn','winter','snow'].flatMap(k=>['far-'+k,'near-'+k]),...Object.keys(SPOT).filter(k=>k!=='hb').flatMap(k=>k==='epp'?['stop-epp-summer','stop-epp-autumn','stop-epp-winter']:['stop-'+k]),...N(13).map(i=>'walker-'+i),...N(3).map(i=>'kid-'+i),...['body','hand','donkey','tent','kid0','kid1','kid2','kid3','wheel'].map(k=>'cart-'+k),'puller','dog','donkey'].map(n=>'road/'+n);
FA.trail=q=>{if(!FA.a3||document.documentElement.hasAttribute('data-bs'))return drawn(q);
const m=q.month,wx=TOP[q.wx]?q.wx:'fine',snow=wx==='snow',se=snow?'snow':m<2||m===11?'winter':m<5?'spring':m<8?'summer':'autumn',wet=wx==='rain'||wx==='storm',A=Math.min(13,q.a),F=q.fl||{},ill=q.ill||0,kids=Math.min(7,q.c),sp=q.spot&&SPOT[q.spot]?q.spot==='hb'?'str':q.spot==='epp'?'epp-'+(se==='snow'||se==='winter'?'winter':se==='autumn'?'autumn':'summer'):q.spot:'',
at=F.donkey?[272,298,98,72,322,48,344,24,364,122,384,4,-10]:[221,262,98,72,286,48,310,24,334,122,358,4,378],
who=N(A).map(i=>{const y=!i&&!F.donkey?181:174+(i*5%4)*3;return{y,b:!i&&!F.donkey?step('puller',MAN,at[0],y):step('walker-'+i,MAN,at[i],y,i>=A-ill)}}).concat(N(Math.max(0,kids-4)).map(i=>({y:187,b:step('kid-'+i,TOT,64+i*25,187)}))).sort((a,b)=>a.y-b.y),
tint=se==='autumn'?'tr-a':se==='winter'||snow?'tr-w':'',cart=n=>im('cart-'+n,CX-72,112,154,78);
return`<svg viewBox="0 0 390 212" role="img" class="rr" aria-label="${q.a} adults and ${q.c} ${q.c===1?'child':'children'} on the road with a handcart. ${FA.road.wx[q.wx]?.[0]||''}."><defs><filter id="tr-w" color-interpolation-filters="sRGB"><feColorMatrix type="saturate" values=".42"/><feComponentTransfer><feFuncR type="linear" slope=".9" intercept=".07"/><feFuncG type="linear" slope=".9" intercept=".08"/><feFuncB type="linear" slope=".9" intercept=".11"/></feComponentTransfer></filter><filter id="tr-a" color-interpolation-filters="sRGB"><feColorMatrix values="1 .95 -.95 0 0 0 .84 .16 0 0 0 0 .92 0 0 0 0 0 1 0"/></filter><linearGradient id="tr-f" x2="0" y2="1"><stop offset="0" stop-color="#eef5fa" stop-opacity="0"/><stop offset=".45" stop-color="#eef5fa" stop-opacity=".26"/><stop offset="1" stop-color="#eef5fa" stop-opacity=".2"/></linearGradient><linearGradient id="tr-g" x2="0" y2="1"><stop offset=".2" stop-color="#d3d8dc" stop-opacity="0"/><stop offset=".45" stop-color="#d3d8dc" stop-opacity=".36"/><stop offset="1" stop-color="#d3d8dc" stop-opacity=".3"/></linearGradient><linearGradient id="tr-t" gradientUnits="userSpaceOnUse" x1="0" x2="0" y1="-80" y2="66"><stop offset="0" stop-color="#0b2138" stop-opacity=".66"/><stop offset=".5" stop-color="#0b2138" stop-opacity=".42"/><stop offset="1" stop-color="#0b2138" stop-opacity="0"/></linearGradient></defs>
<rect x="-900" y="-300" width="2300" height="240" fill="${TOP[wx]}"/>${wide('sky-'+wx,-330,-70,1050,200)}<rect x="-900" y="-300" width="2300" height="366" fill="url(#tr-t)"/>
<g class="l1">${wide('far-'+se,-170,46,730,126)}${sp?`<g${tint&&!sp.startsWith('epp')?` filter="url(#${tint})"`:''}>${/epp|nene/.test(sp)?sp==='nene'?rep('stop-nene',187,34,216,116,7):rep('stop-'+sp,187,10.5,177,134.5,.6):im('stop-'+sp,187,34,216,116)+(sp==='snod'?`<g transform="translate(805.4 0) scale(-1 1)">${im('stop-snod',187,34,216,116)}</g>`:'')}</g>`:''}${wx==='fog'?'<rect x="-900" y="-60" width="2300" height="240" fill="#d3d8dc" opacity=".72"/>':''}</g>
<g class="l2 nr">${wide('near-'+se,-200,110,800,102.5)}</g>${wx==='frost'?'<rect x="-900" y="60" width="2300" height="154" fill="url(#tr-f)"/>':wx==='fog'?'<rect x="-900" y="60" width="2300" height="154" fill="url(#tr-g)"/>':''}
${who.filter(p=>p.y<180).map(p=>p.b).join('')}
<g class="ct">${cart(F.donkey?'donkey':'hand')}${cart('body')}${F.tent?cart('tent'):''}${N(Math.min(4,kids)).map(i=>cart('kid'+i)).join('')}</g>${[-17.9,15].map(x=>`<svg x="${v2(CX+x-13.65)}" y="156.95" width="27.3" height="27.3" viewBox="-13 -13 26 26">${im('cart-wheel',-13,-13,26,26,' class="whl"')}</svg>`).join('')}
${F.donkey?step('donkey',DONK,CX+61,181):''}${who.filter(p=>p.y>=180).map(p=>p.b).join('')}${F.dog?step('dog',DOG,A>4?200:118,193):''}
${wx==='storm'?'<rect x="-900" y="-300" width="2300" height="520" fill="#1c2a3a" opacity=".34"/>':wx==='rain'?'<rect x="-900" y="-300" width="2300" height="520" fill="#2c3c4c" opacity=".16"/>':wx==='heat'?'<rect x="-900" y="-300" width="2300" height="520" fill="#ffb347" opacity=".12"/>':wx==='fog'?'<rect x="-900" y="-60" width="2300" height="280" fill="#dfe3e6" opacity=".2"/>':''}
${wet?`<g stroke="#e6f1f7" stroke-width="${wx==='storm'?1:.8}" stroke-linecap="round" opacity=".55" class="rn">${N(wx==='storm'?110:70).map(i=>{const x=i*53.7%900-260,y=i*37.3%230-10;return`<path d="M${v2(x)} ${v2(y)}l${wx==='storm'?-6:-3} ${10+i%3*3}"/>`}).join('')}</g>`:snow?`<g fill="#fff" class="rn">${N(110).map(i=>c(v2(i*53.7%900-260),v2(i*37.3%226-10),v2(.7+i%4*.45),'#fff')).join('')}</g>`:''}</svg>`}
}
