// Emergency mode. It asks one thing first: can you get through to 999?
// Yes: the normal steps, with your address to read out and a timeline for the crew.
// No: steps that never wait for an ambulance, then what to do over the next hours.

// ---- Steps for when nobody can come ----
// o: steps that change, as {step number: [title, text, picture]}. d: the whole Don't list, if it changes.
// a: "If that isn't enough", where a number copies that line from the lesson. n: the next hours. w: signs to go to a hospital.
// l: what first aid can't do. g: lessons to open next. s: sources.
FA.alone={
check:{o:{2:['Shout for help','Get another adult to you. Ask them to keep trying 999 while you stay here.','fetch']},
n:['Someone stays beside them the whole time, day and night.','Check their breathing every few minutes, and be ready to start CPR.','A child or adult who’s been on one side for 30 minutes needs rolling onto the other.','Keep them warm, with something soft between them and the ground.','Nothing to eat or drink until they’re fully awake.','Look for a cause: a medical bracelet, medicines, a head injury, or fumes in the room.'],
w:['Noisy, slow or gasping breathing.','A fit.','They still won’t wake.'],
l:'Someone who won’t wake needs a hospital. What you can do is keep their airway open and watch them until you can get them to one.',g:['hypo','head','lg-nurse'],s:['sjr','ifr']},

'baby-cpr':{o:{2:['Check breathing for up to 10 seconds','If it isn’t normal, start now. Someone else keeps trying 999 and looks for a defibrillator.'],6:['Use a defibrillator if you can get one','Send someone while you keep going. It runs on its own battery and talks you through it. On a baby, one pad goes on the chest and one on the back.']},
d:['Don’t tilt a baby’s head right back, or press under the chin.','Don’t stop because you’re worried about doing it perfectly.'],a:[1],
n:['Keep going for as long as you have the strength. Swap over every 2 minutes.','Red Cross guidance says that where there’s no ambulance service, CPR on a baby or child can stop after 20 minutes with no sign of life.','Don’t stop at 20 minutes after drowning, or if they’re very cold. Carry on for longer.','You can also stop if you’re exhausted, or it’s no longer safe.'],
l:'CPR keeps blood moving, but on its own it rarely restarts a heart. If it doesn’t work, that isn’t because you did it wrong.',g:['check','lg-loss'],s:['ifr','rk'],cpr:1},
'child-cpr':{o:{2:['Check breathing for up to 10 seconds','If it isn’t normal, start now. Someone else keeps trying 999 and looks for a defibrillator.'],6:['Use a defibrillator if you can get one','Send someone while you keep going. It runs on its own battery and talks you through it. Under 25 kg, one pad goes on the chest and one on the back.']},
d:['Don’t press on the soft area under the chin.','Don’t stop because you’re worried about doing it perfectly.'],a:[1],
n:['Keep going for as long as you have the strength. Swap over every 2 minutes.','Red Cross guidance says that where there’s no ambulance service, CPR on a baby or child can stop after 20 minutes with no sign of life.','Don’t stop at 20 minutes after drowning, or if they’re very cold. Carry on for longer.','You can also stop if you’re exhausted, or it’s no longer safe.'],
l:'CPR keeps blood moving, but on its own it rarely restarts a heart. If it doesn’t work, that isn’t because you did it wrong.',g:['check','lg-loss'],s:['ifr','rk'],cpr:1},
'adult-cpr':{o:{1:['No response? Shout for help','Someone else keeps trying 999 and looks for a defibrillator. You stay and carry on.','fetch'],5:['Use a defibrillator if you can get one','It runs on its own battery. Stick the pads on bare skin and do what it says. Nobody touches them while it checks or shocks. Then press again straight away.']},
n:['Keep going for as long as you have the strength. Swap over every 2 minutes.','Mountain rescue guidance says that with no defibrillator, you can think about stopping after 20 minutes with no sign of life. Wilderness doctors say about 30.','Carry on for longer after drowning or a lightning strike, or if they’re very cold.','You can also stop if you’re exhausted, or it’s no longer safe.'],
l:'CPR keeps blood moving, but on its own it rarely restarts a heart. If it doesn’t work, that isn’t because you did it wrong.',g:['check','lg-loss'],s:['icr','wms','ifr'],cpr:1},

'baby-choke':{o:{4:['Still choking? Keep repeating','5 back blows, then 5 chest thrusts, until it clears or they stop responding. Someone else keeps trying 999.','five'],5:['If they become unresponsive, start CPR','Put them on a firm, flat surface. Before the breaths, look in the mouth. Take out anything you can clearly see and easily grasp.']},
n:['Hold them upright while they get their breath back.','Look at what came out. Could a piece be missing?','Check on them often for the next day or two.'],
w:['A cough that won’t go away.','Drooling, or trouble swallowing or feeding.','Noisy or fast breathing.','Blue or grey lips.'],
l:'If something has gone down into a lung, only a hospital can take it out.',g:['check'],s:['rk']},
'child-choke':{o:{4:['Still choking? Keep repeating','5 back blows, then 5 thrusts, until it clears or they stop responding. Someone else keeps trying 999.','five'],5:['If they become unresponsive, start CPR','Lay them down. Before the breaths, look in the mouth. Take out anything you can clearly see and easily grasp.']},
n:['Sit them down and let them get their breath back.','Look at what came out. Could a piece be missing?','Check on them often for the next day or two, and ask about tummy pain if you gave thrusts.'],
w:['A cough that won’t go away, or a feeling that something is still stuck.','Trouble swallowing.','Noisy or fast breathing.','Bad tummy pain, or a hard, swollen tummy.'],
l:'If something has gone down into a lung, only a hospital can take it out. Thrusts can also bruise things inside.',g:['check'],s:['rb']},

burns:{o:{1:['Cool under running water for 20 minutes','No tap? Pour clean, cool water over the burn into a bowl, then use it again.'],4:['Cover loosely with cling film','Lay it over the burn after cooling. No cling film? Use a clean plastic bag or a clean, non-fluffy cloth.']},
n:['Give small, frequent drinks if they’re fully awake.','Keep it covered. Wash your hands before you change the dressing.','Look at it every day for infection: more pain, a bad smell, pus or a fever.','Leave blisters alone.'],
w:['Bigger than their own hand, or it goes all the way round a limb.','White, brown or charred skin.','On the face, neck, hands, feet, genitals or a joint.','Caused by chemicals or electricity.','Any burn on a baby or young child that’s more than mild redness.'],
l:'Large and deep burns lose a lot of fluid and get infected easily. They need a hospital, even if it’s a long way.',g:['off-infect','off-dehyd'],s:['ifr']},

bleed:{o:{1:['Get someone to help you','They find more cloths and keep trying 999. Don’t stop pressing to go yourself.','fetch'],3:['Keep the pressure on','Don’t keep lifting the cloth to look. If blood soaks through, put another on top and press harder.']},a:[1,2],
n:['Once it stops, tie a firm bandage over the cloths. Don’t lift them off to look.','Check the fingers or toes beyond it. Cold, blue or numb means it’s too tight.','Keep them lying down, warm and still.','If a hospital is a long way off and they’re fully awake, small sips of water are fine.','Don’t start cleaning the wound until the bleeding has properly stopped.'],
w:['Bleeding that won’t stop, or starts again.','Pale, cold, clammy skin, fast breathing or confusion.','A tourniquet is on.','Something is stuck in it, or it’s deep or dirty.'],
l:'Blood loss can kill within minutes, and you can’t replace it at home. A tourniquet left on for hours can cost them the limb. Save it for bleeding you can’t stop any other way, then set off as soon as it’s on.',g:['off-wound','off-infect'],s:['ifr']},

head:{o:{0:['Check they’re awake and responding','If not, check their breathing. Keep the head and neck still, and only move them if you have to.']},
n:['Let them rest. No hard work, climbing or driving until they feel normal again.','Someone stays with them for the first 24 hours.','They can sleep. Check on them often, and make sure they wake up normally.','No alcohol.'],
w:['They can’t be woken, or can’t stay awake.','A fit, or being sick more than once.','A bad headache that lasts more than 2 hours.','Trouble seeing, hearing, speaking or walking.','Blood or clear fluid from the ears or nose, or bruising behind the ears.','A dent or object in the wound.','Any bruise, swelling or large cut on the head of a baby under 1.'],
l:'Bleeding inside the skull can only be treated in a hospital. At any of these signs, set off straight away, even if they seemed fine at first.',g:['check','fit'],s:['ifr']},

fit:{n:['Keep them on their side until they’re fully awake.','Nothing to eat or drink until then.','Write down how long it lasted and what you saw.','Think about the cause: a fever, a knock to the head, low blood sugar or missed medicine.','If they have their own rescue medicine, follow their plan.'],
w:['It lasts more than 5 minutes.','Another one starts before they’ve fully woken.','They’re still very sleepy an hour later.','It’s their first, or they’re pregnant.','They were hurt, or it happened in water.'],
l:'A fit that goes on past 5 minutes needs medicine that ambulances and hospitals carry. While one of you times it, someone else gets the car ready.',g:['check','ill','hypo'],s:['ifr']},

ill:{o:{2:['Check any rash with a glass','Press a clear glass on it. A rash that doesn’t fade is an emergency.','rash']},
n:['Keep milk or drinks going, little and often.','Check them through the night. If you aren’t sure, wake them.','Write down the time, their temperature, drinks and wet nappies.','Keep them away from the other children if you can.'],
w:['Trouble breathing, or blue, grey, pale or blotchy skin.','A rash that doesn’t fade under a glass.','Floppy, hard to wake, or a weak, high-pitched cry.','No wee for 12 hours.','38°C or more under 3 months, 39°C or more at 3 to 6 months, or below 36°C.','A stiff neck, dislike of light, or a fit.'],
l:'Sepsis and meningitis need hospital medicine, and they move fast. Nothing at home replaces that, so leave at the first of these signs.',g:['off-dehyd','off-infect','lg-nurse'],s:['ifr']},

allergy:{o:{1:['Get their second injector ready','They may need it in 5 minutes. Someone else keeps trying 999.','fetch']},d:['Don’t let them stand or walk, even if they feel better.','Don’t rely on antihistamines for a severe reaction.','Don’t wait to be certain. If in doubt, use the injector.'],
n:['Keep them lying down, and only sit them up if breathing is hard.','Stay with them. A reaction can come back hours or even days later, so watch them for 3 days.','Keep them well away from whatever caused it.','Replace any injector you’ve used as soon as you can.'],
w:['Trouble breathing, a hoarse voice or a swollen throat.','Faint, cold or clammy.','Both injectors have been used.'],
l:'Without adrenaline, no first aid will stop a severe reaction. Anyone at risk needs 2 injectors with them at all times, in date.',g:['check','asthma'],s:['ifr']},

poison:{o:{1:['Get them to help if any is open','Swallowed a button battery, or it might be one? Set off now. Someone else tries 999 and 111 on the way.','drive']},
n:['Stay with them. If they want to lie down, their left side is best.','Check their breathing often.','Skin or eyes still stinging? Rinse again.','Keep the packet or plant, as it tells a medic what to treat.'],
w:['They swallowed a battery, a magnet, medicine or a strong cleaner.','Drowsy, confused or hard to wake.','Burns round the mouth, drooling or trouble swallowing.','Trouble breathing, a fit, or being sick again and again.'],
l:'A swallowed button battery can burn through within hours, and nothing at home will stop it. Some poisons do their harm later, so looking well now doesn’t mean they’re safe.',g:['check'],s:['ifr']},

drown:{o:{0:['Shout for help','Get other adults to you. One looks for a defibrillator, and one keeps trying 999.'],4:['Then 30 compressions and 2 breaths','Breaths matter most after drowning. Keep going, and swap over every 2 minutes.']},
n:['Doing CPR? Don’t give up early. After drowning, people can come back even without a defibrillator.','Breathing? Keep them warm, dry and on their side until they’re fully awake.','Someone watches their breathing for at least the next day, including overnight.'],
w:['Coughing that won’t settle, or fast or noisy breathing.','Blue or grey lips.','Sleepy, confused or not themselves.','A fever.'],
l:'Water in the lungs can make breathing worse hours later, and that needs oxygen in a hospital.',g:['off-cold','check'],s:['ifr']},

heart:{o:{1:['Send for help, and plan to go','Someone else keeps trying 999. If a hospital may be open, get the car ready. They don’t walk to it, and they don’t drive.','drive'],5:['Send for a defibrillator and stay','If they stop responding and aren’t breathing normally, start CPR.']},d:['Don’t let them walk about, lift anything or drive.','Don’t give aspirin to anyone allergic to it, or to a child.'],
n:['Keep them sitting and resting. Other people do everything for them.','Don’t leave them alone. The first hours are the most dangerous, and their heart could stop.','Keep the defibrillator beside them if you have one.','Write down when the pain started, and what they’ve taken.'],
w:['Any chest pain that lasts more than a few minutes, or comes back.','Breathless, grey, sweating or faint.'],
l:'A blocked artery needs a hospital. Rest and aspirin can help, but they don’t clear it.',g:['adult-cpr','check','lg-nurse'],s:['ifr']},

stroke:{o:{3:['Any one of these? Get to a hospital','Go now, even if it goes away. Someone else keeps trying 999.','drive']},
n:['Go even if they seem to have recovered. It can be a warning of a bigger one.','No food or drink while they’re drowsy or can’t swallow properly, as they could choke.','Support the weak side, and don’t pull on that arm.','If they’re stuck in bed, help them change position at least every 4 hours.'],
w:['One side of the face or body is weak.','Speech is slurred, muddled or missing.','Sight has gone or is blurred.','The worst headache of their life.'],
l:'The treatments that limit a stroke only work in the first few hours, and only a hospital has them.',g:['check','lg-nurse'],s:['ifr']},

asthma:{o:{4:['No better, or getting worse? Set off','Head for a hospital or clinic if one may be open. Keep them sitting up, and take the inhaler. Someone else keeps trying 999.','drive'],5:['Still bad after 10 minutes?','Repeat the same puffs, on the way if you’re travelling.']},
n:['Keep them sitting up and calm, away from smoke, dust and animals.','Don’t leave them alone tonight. It can flare up again over the next 2 days.','Count what’s left in the inhaler, and look for a spare.'],
w:['They can’t finish a sentence.','Blue or grey lips.','Drowsy, confused or worn out.','The inhaler isn’t helping, or there isn’t one.','Any child under 5 who’s struggling to breathe.'],
l:'A severe attack needs oxygen and hospital medicine. If someone seems to go quiet and tired, that’s worse, not better.',g:['check'],s:[]},

hypo:{o:{5:['Still unconscious? Get to a hospital','Keep them on their side and take them if one may be open. Someone else keeps trying 999.','drive']},
n:['Check them again every hour or so, and overnight, as it can drop again.','If they have a meter, use it.','Work out why: a missed meal, extra insulin, hard work or illness.','Keep sugar within reach of them from now on.'],
w:['They’re unconscious or can’t swallow safely.','It keeps dropping, even after sugar and a snack.','They’re being sick and can’t keep sugar down.'],
l:'If they can’t swallow safely, you can’t treat this by mouth. They need a glucagon kit or a hospital.',g:['check','fit'],s:[]},

eye:{o:{2:['Keep rinsing, then get to a hospital','Twenty minutes is the least for a chemical. Take the bottle with you.','drive'],4:['Something stuck in it? Leave it','Cover it without pressing, for example with a paper cup. Keep still and get to a hospital if one may be open.']},
n:['Rest the eye, and keep it clean.','Wash your hands before going near it.','Grit should settle within a day.'],
w:['A strong chemical, such as oven cleaner or cement.','Something stuck in it, or something that hit it at speed.','Any change in sight.','Bad pain, blood, pus, or an eye that won’t open.'],
l:'Anything that has gone into the eyeball needs a hospital. Taking it out yourself can cost them their sight.',g:[],s:[]},

shock:{o:{3:['Check response and breathing','Once they’re clear, start CPR if they aren’t breathing normally. Someone else keeps trying 999.']},d:['Never go near a fallen power line or a railway’s live rail. Stay at least 10 metres away, further if you can.','Don’t use anything metal or wet.','Don’t assume a small mark means a small injury.'],
n:['Stay with them for the next day. The heartbeat can go wrong afterwards.','Look for two burns, and keep both clean and covered.','Keep the power off until the fault is found.'],
w:['They passed out, even for a moment.','Chest pain, or a racing or uneven heartbeat.','Confused, weak or numb.','Any electrical burn.','A baby or child, or a high-voltage shock.'],
l:'Electricity burns deep under the skin, where you can’t see it. A small mark can hide a serious injury.',g:['burns','check'],s:[]},

gas:{o:{2:['Look after anyone who’s unwell','Keep them outside, sitting or lying down, and warm. Collapse, confusion or chest pain means a hospital, if one may be open.','lay'],4:['Stay out until it’s safe','Open every door and window. Find out what made the fumes, and stop it, before anyone goes back in.','out']},d:['Never use a barbecue, camping stove or generator indoors, in a tent or in a garage.','Don’t go into a smoky or gas-filled room to rescue someone. You could collapse too.','Don’t go back in because you feel better.'],
n:['Everyone who was inside rests in fresh air.','Sleep somewhere else tonight.','Someone stays awake to check on anyone who was unwell.','Cook and burn fuel outdoors only.'],
w:['Collapse, confusion or chest pain.','A headache or sickness that doesn’t ease in fresh air.','Coughing, wheezing or a hoarse voice after smoke.','A baby, a young child or anyone pregnant was inside.'],
l:'Carbon monoxide poisoning is treated with oxygen. Without it, fresh air and rest are the best you can do.',g:['check'],s:[]},

heat:{o:{5:['Not better, or confused? Cool them hard','This is heatstroke. Put them in cold water up to the neck, and hold their head up the whole time. No bath? Use a cold, wet sheet and fan them.','tub']},
n:['Cool first, travel second. Fast cooling is the treatment.','Stop when they’re thinking clearly, or their temperature is below 39°C.','Give drinks only when they’re fully awake.','Keep them resting in the cool for the next day.'],
w:['Confused, drowsy or hard to wake.','A fit.','Still hot after 30 minutes of cooling.','A baby who’s floppy or won’t feed.'],
l:'Heatstroke can damage the brain, heart and kidneys. They need a hospital afterwards, even if they wake up.',g:['off-dehyd','check'],s:['ifr']},

'off-birth':{o:{0:['Get warm and wash your hands','Heat the room and warm some clean towels. Someone else keeps trying 999, the maternity unit and any midwife you know.','warm'],5:['Let the placenta come by itself','It often takes about 30 minutes, and early feeding helps. Put it in a bag, still attached, and keep it level with the baby.']},
n:['Keep mother and baby skin to skin, covered and warm.','Check them both every few minutes: breathing, colour and bleeding.','Let the baby feed as soon as they want to, and give her drinks and food.','Leave the cord. A midwife should cut it. The exception is a baby who needs CPR, if you can’t do it with the cord attached.','Keep the placenta, so a midwife can check it’s all there.'],
w:['She’s losing a lot of blood, or feels faint.','No placenta an hour after the birth.','The baby is floppy, blue, cold or won’t feed.','A fit, a bad headache or a fever.'],
l:'Heavy bleeding after a birth can kill within hours, and only a hospital can stop it. Finding a midwife is the next job, even if both seem well.',g:['baby-cpr','off-cold'],s:['ifr']},

'sk-fire':{o:{4:['Once you’re outside, count everyone','Go to your meeting point. Someone keeps trying 999. Warn the neighbours, as the fire may spread with nobody to stop it.','count'],5:['Trapped? Seal yourselves in','Choose a room with a window. Block the gap under the door with bedding, open the window and shout for the others.']},
d:['Never go back in, even for a pet.','Don’t use a lift.','Don’t stop to fight it or find out how it started.','Don’t jump.'],
a:['In danger, on the ground or first floor, and nobody can reach you? Throw bedding out to land on. Cover any broken glass, hang from the sill by your hands, then drop.','Two adults? One goes first. The other lowers the children to them.'],
n:['Stay well back and upwind, and keep everyone together.','Cool any burns for 20 minutes.','Go to your backup home. Fires can flare up again, so nobody goes back in until it’s completely cold.'],
w:['Coughing, wheezing or a hoarse voice after smoke.','Confusion, or a bad headache.','Any large or deep burn.'],
l:'You can’t put out a house fire yourselves. Getting everyone out and away is the whole job.',g:['burns','gas','sk-leave'],s:['fwn']},
'sk-flood':{o:{0:['Watch the water, and listen','Use a battery or car radio. Don’t wait for a warning if the water is rising.','rain'],4:['In danger? Go higher and signal','Stay upstairs or on high ground. Wave something bright, or flash a torch six times a minute.','flash']},d:null,s:[]},
'sk-power':{o:{1:['Listen for news','Use a battery, wind-up or car radio. If phones work, 105 reports a power cut.']},s:[]}
};
Object.assign(FA.sources=FA.sources||{},{
ifr:['International Red Cross first aid guidelines 2020','https://www.ifrc.org/sites/default/files/2022-02/EN_GFARC_GUIDELINES_2020.pdf'],
icr:['Mountain rescue (ICAR): when to stop CPR, 2023','https://www.alpine-rescue.org/articles/1217--icar-termination-of-resuscitation-in-mountain-rescue-updated-recommendations'],
wms:['Mountain Rescue Association, on wilderness CPR','https://mra.org/on-the-cpr-debate/'],
sjr:['St John Ambulance: recovery position','https://www.sja.org.uk/first-aid-advice/recovery-position/'],
fwn:['Surrey Fire and Rescue: if a fire breaks out','https://www.surreycc.gov.uk/community/fire-and-rescue/community-safety/home-safety/what-to-do-if-fire-breaks-out/fire-in-home']});

// ---- Pictures for the steps that change ----
{const{c,l,f,r,tx,floor,SK,HD,W,J,Y,K,R,cl,mx,n1,k,g,op,limb,waves,lying,back,cap,head,walker,el,N,car,Q,QP,HP,PT,RM,TB,OD,KT,BT,NIGHT}=FA.filmKit,F=FA.film,S=Math.sin;
const say=(id,i,a,b)=>({d:F[id][i].d,f:t=>F[id][i].f(t).replace(a,b)}),late=(id,i,from)=>({d:F[id][i].d-from,f:t=>F[id][i].f(from+Math.min(t,F[id][i].d-from-.02))});
// Someone kneels with them while another person runs in
const fetch=t=>{const q=k(t%6,1.4,2.6),x=mx(214,166,q),p=q<1?t*9:0;return (()=>{const h=Q.kneel({x:62,hands:[[54,96],[76,92]],look:0,open:1});return h.b+lying(0,-6,.92,-22)+h.a})()+(q<.9?op(waves(107,30,t),1-q)+op(tx(170,24,19,'Help!'),1-q):'')+walker(x,W,PT.s,p,-6)+limb(PT.s,9,x-4,58,x-22+S(t*9)*(1-q)*5,74,14,14,1)};
// A car on its way to a hospital
const drive=t=>{const x=mx(-112,14,k(t%6,.2,3.2));return r(0,112,200,28,'#22303a',0)+l(W,3,N(6).map(i=>`M${i*38+2} 128h18`).join(''))+r(126,32,66,80,'#f4efe4',3)+r(126,26,66,9,'#c9d2d8',2)+[0,1,2].map(i=>r(133+i*19,66,13,14,'#8fc6e6',1)).join('')+r(150,88,18,24,'#22303a',1)+r(143,38,32,24,'#1557a6',4)+l(W,5,'M152 43V57M166 43V57M152 50H166')+g(car(k(t%6,.2,3.2)<1?t:0),`translate(${n1(x)} 124) scale(.86)`)};
// Cold bath up to the neck, with someone holding their head up
const tub=t=>{const w=S(t*2)*1.5;return Q.head(66,58,1.050,PT,{rot:-34,closed:1})+f('#5fb2dc',`M44 ${n1(76+w*.3)}${N(6).map(i=>`q11 ${n1(-4+3*S(t*2.4+i))} 22 0`).join('')}V112H44z`)+N(3).map(i=>r(92+i*24+S(t+i)*3,n1(72+S(t*2+i)*2),13,11,'#e4f5fc',3)).join('')+f(W,'M32 80H186Q184 122 160 122H58Q34 122 32 80z')+r(26,75,166,9,'#e4e9ec',4)+limb(HP.s,11,-6,40,50,60,36,36,-1)+r(68,4,122,24,W,6)+tx(129,21,13.5,'Hold their head up',K)};
FA.film._em=[{d:6,f:fetch},{d:6,f:drive},{d:6,f:tub},late('baby-choke',4,3),late('off-birth',0,3),late('sk-fire',4,3),late('sk-flood',4,3),{d:6,f:t=>F['sk-flood'][2].f(t%F['sk-flood'][2].d)},say('ill',2,'Still there? Call 999','Still there? Emergency'),F.bleed[4],say('gas',4,'Everyone gets checked','Stay in fresh air')];
FA.filmPlace._em=[RM('teal'),OD('day',112),BT,RM('rose'),RM('warm'),NIGHT,()=>Q.out('rain',86),RM('blue',{b:200}),TB('blue',112),TB('slate',112),OD('day',112)];
FA.alonePic=['fetch','drive','tub','five','warm','count','flash','rain','rash','lay','out'];
// A still of each one for the printed cards, taken at its clearest moment
const at=[4.6,4,2,1,2,2,2,5,3.5,4,2];
// Each one as an HD picture: some share a lesson's picture, and four have their own
const PIC3={drive:['go','gas'],five:['bbaby5','baby-choke'],warm:['warmr','off-birth'],rain:['upst','sk-flood'],rash:['glass','ill'],lay:['layup','bleed'],out:['out','gas'],fetch:['e-fetch','em'],count:['e-count','em'],flash:['e-flash','em'],tub:['e-tub','em']};
for(const n of ['fetch','count','flash','tub'])FA.alt['e-'+n]=()=>{const k=FA.alonePic.indexOf(n);FA.k.cast('_em');return FA.wrap(FA.film._em[k].f(at[k]),()=>FA.filmBg('_em',k))};
FA.alonePics=i=>PIC3[FA.alonePic[i]];FA.aloneArt=(id,i)=>{const h=PIC3[FA.alone[id]?.o?.[i]?.[2]];if(FA.a3&&!document.documentElement.hasAttribute('data-bs')){if(h&&(FA.a3.i[h.join('@')]||FA.a3.k[h[0]]))return FA.draw(...h);if(!h)return''}FA.k.cast(id);const n=FA.alonePic.indexOf(FA.alone[id]?.o?.[i]?.[2]),q=FA.film[id]?.[i],[b,id2,i2]=n>=0?[FA.film._em[n].f(at[n]),'_em',n]:/^(phone|text)$/.test(FA.art[id][i])&&q?[q.f(q.d*.6),id,i]:[''];return b&&FA.wrap(b,()=>FA.filmBg(id2,i2))}}

// ---- National Grid reference, from a phone's GPS position ----
FA.gridRef=(la,lo)=>{const D=Math.PI/180,{sin,cos,tan,sqrt,atan2}=Math;let a=6378137,b=6356752.3142,e=1-b*b/(a*a),p=la*D,q=lo*D,v=a/sqrt(1-e*sin(p)**2);
const x=v*cos(p)*cos(q),y=v*cos(p)*sin(q),z=v*(1-e)*sin(p),s=1+20.4894e-6,X=-.1502/3600*D,Y=-.2470/3600*D,Z=-.8421/3600*D;
const x2=-446.448+x*s-y*Z+z*Y,y2=125.157+x*Z+y*s-z*X,z2=-542.060-x*Y+y*X+z*s;a=6377563.396;b=6356256.909;e=1-b*b/(a*a);
const h=sqrt(x2*x2+y2*y2);p=atan2(z2,h*(1-e));for(let i=0;i<6;i++){v=a/sqrt(1-e*sin(p)**2);p=atan2(z2+e*v*sin(p),h)}q=atan2(y2,x2);
const F0=.9996012717,p0=49*D,n=(a-b)/(a+b),A=p-p0,B=p+p0,sp=sin(p),cp=cos(p),t2=tan(p)**2,nu=a*F0/sqrt(1-e*sp*sp),rh=a*F0*(1-e)/(1-e*sp*sp)**1.5,et=nu/rh-1,L=q+2*D;
const M=b*F0*((1+n+1.25*n*n+1.25*n**3)*A-(3*n+3*n*n+2.625*n**3)*sin(A)*cos(B)+(1.875*n*n+1.875*n**3)*sin(2*A)*cos(2*B)-35/24*n**3*sin(3*A)*cos(3*B));
const No=M-100000+nu/2*sp*cp*L**2+nu/24*sp*cp**3*(5-t2+9*et)*L**4+nu/720*sp*cp**5*(61-58*t2+t2*t2)*L**6;
const Ea=400000+nu*cp*L+nu/6*cp**3*(nu/rh-t2)*L**3+nu/120*cp**5*(5-18*t2+t2*t2+14*et-58*t2*et)*L**5;
if(!(Ea>=0&&Ea<7e5&&No>=0&&No<13e5))return'';const i=Math.floor(Ea/1e5),j=Math.floor(No/1e5);let u=19-j-(19-j)%5+Math.floor((i+10)/5),w=(19-j)*5%25+i%5;if(u>7)u++;if(w>7)w++;
const d=m=>String(Math.floor(m%1e5/10)).padStart(4,'0');return String.fromCharCode(65+u,65+w)+' '+d(Ea)+' '+d(No)};

// ---- The screens ----
FA.emUI=C=>{const SV='fa-em',DAYH=432e5,PICS=FA.alonePic,VO='speechSynthesis'in window;
let em={},old=null,beat=null,ac=null,rang=0,tk=0,tm=0,wipe=0;
const no=()=>em.r==='n',A=t=>FA.alone[t.id],cp=t=>/cpr$/.test(t.id),ci=t=>t.id==='adult-cpr'?3:4,aid=t=>!t.sk;
const rd=()=>{try{const o=JSON.parse(localStorage.getItem(SV)||'null');return o&&typeof o==='object'&&C.getT(o.t)&&Array.isArray(o.lg)&&Date.now()-o.sv<DAYH?o:null}catch(e){return null}};old=rd();
const keep=()=>{if(em.pr||!em.t)return;em.sv=Date.now();const{run,...o}=em;try{localStorage.setItem(SV,JSON.stringify(o))}catch(e){}},drop=()=>{old=null;try{localStorage.removeItem(SV)}catch(e){}};
const log=x=>{(em.lg=em.lg||[]).push([Date.now(),x]);if(em.lg.length>120)em.lg.shift();keep();plg()};
// What this person needs, using the "nobody can come" version of a step where there is one
const steps=t=>{const o=no()&&A(t)?.o||{};return t.st.map((s,i)=>o[i]||s)},more=t=>no()?!!A(t)?.n:!em.wk&&aid(t)&&(!t.off||t.id==='off-birth'),skill=t=>em.pr&&t?.sk&&t.sk!=='now';
const clock=ts=>new Date(ts).toLocaleTimeString('en-GB',{hour:'2-digit',minute:'2-digit'}),mmss=m=>{const x=Math.max(0,Math.floor(m/1000));return(x/60|0)+':'+String(x%60).padStart(2,'0')};
const WHO={baby:'Baby',child:'Child',adult:'Adult'},what=()=>{const x=em.who&&em.who!=='x'&&C.NOWL(em.who).find(y=>y[0]===em.t);return(WHO[em.who]?WHO[em.who]+': ':'')+(x?x[1][0].toLowerCase()+x[1].slice(1):C.getT(em.t).n)};

// Sound and voice
const audio=()=>{try{ac=ac||new(window.AudioContext||window.webkitAudioContext)();ac.resume()}catch(e){}};
const loud=(fr,d=.05)=>{if(!ac)return;try{const o=ac.createOscillator(),v=ac.createGain();o.frequency.value=fr;v.gain.setValueAtTime(.3,ac.currentTime);v.gain.exponentialRampToValueAtTime(.001,ac.currentTime+d);o.connect(v).connect(ac.destination);o.start();o.stop(ac.currentTime+d)}catch(e){}};
const hush=()=>{tk++;clearTimeout(tm);if(VO)try{speechSynthesis.cancel()}catch(e){}};
// Prefer a voice that's stored on the phone, as online voices stop working with the internet
const voice=()=>{const v=speechSynthesis.getVoices().filter(x=>/^en/i.test(x.lang)),b=x=>/^en[-_]GB/i.test(x.lang);return v.find(x=>x.localService&&b(x))||v.find(x=>x.localService)||v.find(b)||null};
const speak=(s,done)=>{if(!VO)return;hush();const my=tk;let hit=0;const fin=()=>{if(hit||my!==tk)return;hit=1;clearTimeout(tm);done?.()};try{const u=new SpeechSynthesisUtterance(s.replace(/<[^>]*>/g,''));u.lang='en-GB';u.rate=.95;const v=voice();if(v)u.voice=v;u.onend=fin;u.onerror=e=>{if(!/interrupted|canceled/.test(e.error))fin()};speechSynthesis.speak(u)}catch(e){}
// Some phones never say when they've finished, so carry on after a generous guess
tm=setTimeout(fin,3500+s.split(/\s+/).length*520)};
const fill=w=>{const b=C.$('.now .go i');if(!b)return;b.style.transition='none';b.style.width='0';if(w){void b.offsetWidth;b.style.transition=`width ${w}s linear`;b.style.width='100%'}};
const pause=s=>/10 seconds/.test(s)?10:/rescue breaths/i.test(s)?11:/blows|thrusts/i.test(s)?9:5;
// Hands-free: read this step, wait long enough to do it, then move on
function flow(){hush();fill(0);if(!em.hf||!em.t||em.run||C.route()!=='now')return;const t=C.getT(em.t),L=steps(t),n=L.length;
if(em.i>=n){const a=A(t);return speak(no()&&a?.n?(a.cpr?'When to stop. ':'What to do next. ')+a.n.join(' ')+(a.w?' Get them to a hospital if you see any of these. '+a.w.join(' '):''):'Stay with them, and keep listening to the 999 call handler.')}
const s=L[em.i];if(t.id==='burns'&&em.i===1&&!em.burn&&em.hf===1){em.burn=Date.now();log('Started cooling')}speak(s[0]+'. '+s[1],()=>{if(em.hf!==1||C.route()!=='now')return;if(em.i===n-1&&!more(t))return;const w=pause(s[0]+' '+s[1]),my=tk;fill(w);tm=setTimeout(()=>{if(my!==tk||C.route()!=='now')return;
if(cp(t)&&em.i===ci(t))return go(0);
// Choking: keep cycling back blows and thrusts until someone taps
if(/choke$/.test(t.id)&&em.i===4)em.i=t.id==='baby-choke'?2:1;else em.i++;keep();C.draw(1);flow()},w*1000)})}

// CPR that runs itself: beat, breaths, a clock, and a reminder to swap every 2 minutes
const stop=()=>{if(beat){clearTimeout(beat.tm);beat=null}};
const calm=FA.still,film=i=>{const e=C.$('#ef');if(e&&+e.dataset.one!==i){e.dataset.one=i;FA.filmUI(e,C.getT(em.t))}};
const call=s=>{if(em.hf||no())speak(s)};
function go(first){audio();hush();em.run=1;if(!em.cp0){em.cp0=Date.now();log('CPR started')}else log('CPR started again');if(em.only===undefined)em.only=em.t==='adult-cpr';C.draw(1);const n=performance.now();beat={n:0,five:first&&(em.t!=='adult-cpr'||em.dr)?5:0,at:n+700,sw:n+12e4,due:0,tm:0};beat.tm=setTimeout(bt,700)}
function bt(){const b=beat;if(!b||C.route()!=='now'||!em.run)return stop();const T=C.getT(em.t),c0=ci(T),now=performance.now();
const breath=n=>{b.n=0;C.txt('#bn',n+' breaths');film(n===5&&c0===4?3:c0+1);for(let i=0;i<n;i++)setTimeout(()=>beat===b&&loud(330,.9),i*2000);b.at+=n*2000+500};
if(!b.due&&now>b.sw)b.due=1;
if(b.five){b.five=0;call('Give 5 breaths');breath(5);b.at0=1}
else if(b.n>=30&&!em.only){if(b.due){b.due=0;b.sw=now+12e4;C.txt('#sw','Swap over now');loud(1500,.35);call('Two breaths. Then swap over.')}else{call('Two breaths');setTimeout(()=>beat===b&&C.txt('#sw',''),6000)}breath(2)}
else{if(b.n>=30)b.n=0;if(b.due&&em.only){b.due=0;b.sw=now+12e4;C.txt('#sw','Swap over now');loud(1500,.35);call('Swap over now');setTimeout(()=>beat===b&&C.txt('#sw',''),9000)}
b.n++;if(b.n===1)film(c0);C.txt('#bn',calm()?'Press '+b.n:'Press');FA.beatAt=performance.now();FA.beatN=b.n;loud(b.n===30?1100:800);b.at+=60000/110}
if(b.at<performance.now()-1500)b.at=performance.now()+500;b.tm=setTimeout(bt,Math.max(0,b.at-performance.now()))}

// Shared pieces
const e9=x=>em.pr?`<button class="em9" data-a="epr9">${x}</button>`:`<a class="em9" href="tel:999">${x}</a>`;
const bar=()=>skill(C.getT(em.t))?'':`${em.pr?'<p class="em-pr"><b>Practice.</b> Nothing here calls anyone. <span id="p9" role="status"></span></p>':''}${em.r?`<div class="em-bar">${e9(no()?'Try 999 again':'Call 999')}<button class="o" data-a="eroute">${no()?'Got through':'Lost the call'}</button></div>`:''}`;
const ctl=()=>`<div class="em-ctl"><button class="x" data-a="eback">Back</button>${em.wk?`<a class="x" href="#l-${em.wk}">Close</a>`:'<button class="x" data-a="ereset">Start again</button>'}${em.t&&VO?`<button class="x" data-a="ehf" aria-pressed="${!!em.hf}">Hands-free ${em.hf?'on':'off'}</button>${em.hf&&!em.run?`<button class="x" data-a="ehp">${em.hf===2?'Carry on':'Pause'}</button>`:''}`:''}</div>`;
const pics=L=>`<div class="picks">${L.map(x=>`<button class="big" data-a="${x[2]||'ewhat'}" data-t="${x[0]}">${C.thumb(C.getT(x[0]))}<span>${x[1]}</span></button>`).join('')}</div>`;
const CH={bleed:['Tourniquet on','Bleeding stopped'],fit:['Fit stopped','Another fit started'],allergy:['First injector','Second injector'],asthma:['10 puffs given','Breathing easier'],hypo:['Sugar given','Feeling better'],heart:['Aspirin taken','Used own spray'],stroke:['Signs went away'],burns:['Started cooling','Covered it'],heat:['Started cooling','Feeling better'],'off-birth':['Baby born','Placenta out'],eye:['Started rinsing'],drown:['Out of the water']};
const lines=()=>(em.lg||[]).map(x=>`<li><time>${clock(x[0])}</time> ${C.esc(x[1])}</li>`).join('');
const plg=()=>{const e=C.$('#elg');if(e)e.innerHTML=lines();const u=C.$('[data-a=eundo]');if(u)u.hidden=!(em.lg||[]).length};
const tline=(t,h='Timeline')=>`<h2>${h}</h2><p class="em-s">Tap when something happens. It notes the time for whoever takes over.</p><div class="em-ch">${[...(CH[t.id]||[]),...(cp(t)?['Shock given','Signs of life']:t.id==='off-birth'?[]:['Was sick','Passed out','Woke up'])].map(x=>`<button class="o" data-a="elog" data-t="${x}">${x}</button>`).join('')}</div><ol class="em-lg" id="elg">${lines()}</ol><button class="x" data-a="eundo" ${(em.lg||[]).length?'':'hidden'}>Undo the last one</button>`;
const where=()=>{const a=(C.P.house?.adr||'').trim(),g=em.loc;return`<div class="em-ad"><h2>Where you are</h2>${a?`<p class="em-a">${C.esc(a)}</p>`:''}<p id="eloc" role="status">${g?`${g.g?`Grid reference <b>${g.g}</b>, w`:'W'}ithin ${g.ac} metres. Latitude ${g.la}, longitude ${g.lo}.`:a?'':'Say the road, the town and something people can see.'}</p>${'geolocation'in navigator?'<button class="o" data-a="eloc">Find where I am</button>':''}</div>`};
const people=()=>{const L=(C.P.house?.people||[]).filter(p=>(p.n||'').trim()&&((p.a||'').trim()||(p.m||'').trim()));return L.length?`<h2>Allergies and medicines</h2><ul class="d">${L.map(p=>`<li><b>${C.esc(p.n)}.</b> ${p.a?.trim()?'Allergies: '+C.esc(p.a.trim())+'. ':''}${p.m?.trim()?'Medicines and conditions: '+C.esc(p.m.trim())+'.':''}</li>`).join('')}</ul>`:''};
const helpers=t=>{const h=C.home(),L=Object.values(C.everyone()).filter(m=>m.name&&(m.course||C.cur(m.pass?.[t.id]))).sort((a,b)=>(b.home===h)-(a.home===h));return`<h2>Who to fetch</h2>${L.length?`<ul class="d">${L.slice(0,8).map(m=>`<li><b>${C.esc(m.name)}</b>, ${m.home===h?'here in '+m.home:m.home}. ${m.course?'Has done a first aid course.':'Passed this lesson.'}</li>`).join('')}</ul>`:'<p>Nobody on your group list has done a course or passed this lesson yet. Fetch the calmest adult you can.</p>'}`};
const hosp=()=>{const h=FA.homes.find(x=>x.n===C.home()),L=(h?.ae||[]).filter(x=>em.who!=='baby'||!/aged 1 or over/.test(x[3]));return`<h2>Where to go</h2>${L.length?`<ul class="d">${L.map((x,i)=>`<li>${i?'If that’s shut or cut off: ':''}<b>${x[0]}</b>, ${x[1]}, ${x[2]}.</li>`).join('')}</ul>`:'<p>Go to the nearest hospital you know of. Choose your home in <a href="#setup">Settings</a> and it’ll show here next time.</p>'}<p>Not sure it’s open? If you see any of the danger signs, go anyway. If nowhere is open, take them to the home with the most trained people. <a href="#homes">Routes from each home</a>. <a href="#map" ${L[0]?.[5]?`data-map="a-${L[0][2].replace(/ /g,'')}"`:''}>Open the map</a></p>`};
const fin=()=>em.pr?`<div class="em-ad"><h2>Before you need it for real</h2><ul class="d"><li><a href="#setup">Add your address</a>, so it’s there to read out.</li><li><a href="#group">Fill in the group list</a>, so it knows who’s trained.</li><li><a href="#l-sk-signal">Set up texting 999</a>, for when a call won’t go through.</li><li><a href="#setup">Check it opens with no signal</a>, on every phone.</li></ul><button class="b" data-a="ereset">Finish practising</button></div>`:`<button class="x" data-a="eclear">${wipe?'Tap again to clear it all':'Clear this emergency'}</button>`;

function start(){return`<div class="w pg now">${bar()}<h1 tabindex="-1">Can you get through to 999?</h1><p>Always try it, even with no signal showing. It uses any network your phone can find.</p>${em.pr?'<button class="c999" data-a="epr9">Call 999</button>':'<a class="c999" href="tel:999">Call 999</a>'}<div class="em-yn"><button class="big" data-a="eyes"><b>Yes</b><span>I’m on the phone to them</span></button><button class="big" data-a="eno"><b>No</b><span>No signal, or nobody answers</span></button></div>${old&&!em.pr?`<div class="em-ad"><h2>Carry on where you left off</h2><p>${C.esc(old.wh||'')}, started at ${clock(old.at)}.</p><div class="row"><button class="b" data-a="eold">Carry on</button><button class="x" data-a="eclear">${wipe?'Tap again to clear it':'Clear it'}</button></div></div>`:''}<p id="wls" class="wls" role="status"></p><p class="em-end">${em.pr?'<button class="x" data-a="ereset">Stop practising</button>':'<button class="x" data-a="epr">Practise without calling</button>'}<a href="#home">Close emergency steps</a></p></div>`}
const face=k=>FA.draw(k,'',1);
function who(){return`<div class="w pg now">${bar()}${ctl()}<h1 tabindex="-1">Who needs help?</h1><div class="whos">${[['baby','whoB','Baby<small>Under 1</small>'],['child','whoC','Child<small>1 or over</small>'],['adult','whoA','Adult']].map(x=>`<button class="big who" data-a="ewho" data-t="${x[0]}">${face(x[1])}<span>${x[2]}</span></button>`).join('')}</div><p id="wls" class="wls" role="status"></p>${no()?'':where()}<h2>Or is it something else?</h2>${pics([C.getT('off-birth'),...C.SKL.filter(t=>t.sk==='now')].map(t=>[t.id,t.n,'eelse']))}<a href="#home">Close emergency steps</a></div>`}
function pick(){return`<div class="w pg now">${bar()}${ctl()}<h1 tabindex="-1">What’s happening?</h1><p>Not sure if they’re breathing normally? Choose the first one.</p>${VO?`<button class="em-hf" data-a="ehf" aria-pressed="${!!em.hf}"><i></i><span><b>Hands-free</b><small>Reads each step and moves on by itself</small></span></button>`:''}${pics(C.NOWL(em.who))}</div>`}
const stopb=t=>!aid(t)||t.off&&t.id!=='off-birth'?'':cp(t)?'':t.id==='off-birth'?'<div class="row"><button class="o" data-a="ecpr" data-t="baby">Baby not breathing</button><button class="o" data-a="ecpr" data-t="adult">Mother not breathing</button></div>':em.who==='x'?'':`<button class="o em-cp" data-a="ecpr" data-t="${em.who}">${t.id==='drown'&&em.i>2?'Start CPR now':'Stopped breathing? Start CPR'}</button>`;
function step(t){const L=steps(t),n=L.length,s=L[em.i],a=no()&&A(t)||{},last=em.i===n-1,nx=t.id in FA.film,pi=PICS.indexOf(s[2]),c0=cp(t)&&em.i===ci(t),also=(a.a||[]).map(x=>typeof x==='number'?t.h[x]:x);
return`<div class="w pg now">${bar()}${ctl()}<div>Step ${em.i+1} of ${n}</div><h1 tabindex="-1">${s[0]}</h1><p>${s[1]}</p>${t.id==='burns'?`<div class="tool"><strong id="tm">20:00</strong><button class="b" data-a="burn">${em.burn?'Restart':'Start 20-minute timer'}</button></div>`:''}${t.id==='fit'?`<div class="tool"><strong id="tm">0:00</strong><button class="b" data-a="fitt">Restart the clock</button><span id="fm" role="status"></span></div>`:''}${pi>=0?`<div class="film one" data-film="_em" data-cast="${t.id}" data-one="${pi}"></div>`:nx?`<div class="film one" data-film="${t.id}" data-one="${em.i}"></div>`:FA.draw(FA.art[t.id][em.i],t.id,1)}
${cp(t)&&em.i<ci(t)?`<button class="o em-cp" data-a="ego" data-n="1">Already checked? Start CPR now</button>`:''}${c0?'<button class="big go" data-a="ego" data-n="0"><i></i>Start CPR</button><button class="x" data-a="enext">Next step</button>':`<button class="big go" data-a="enext"><i></i>${!last?'Next step':more(t)?no()?a.cpr?'When to stop':'What to do next':'While you wait':em.h?.length?'Done':em.wk?'Back to the lesson':'Back to step 1'}</button>`}${stopb(t)}
<div class="warn"><h2>Don’t</h2><ul class="d">${C.li(a.d||t.no)}</ul>${also.length?`<h2>If that isn’t enough</h2><ul class="d">${C.li(also)}</ul>`:''}${no()?a.w?`<h2>Get them to a hospital if you see</h2><ul class="d">${C.li(a.w)}</ul>`:'':`<h2>Get help</h2><ul class="d">${C.li(t.h)}</ul>`}</div>${aid(t)&&!em.wk?tline(t):''}${no()||!aid(t)||em.wk?'':where()}<p id="wls" class="wls" role="status"></p></div>`}
function runner(t){const L=steps(t),c0=ci(t),a=A(t);return`<div class="w pg now em-run">${bar()}${ctl()}<div class="em-rt"><h1 tabindex="-1" id="bn">Get ready</h1><span>CPR for <b id="rt">0:00</b><br><em id="sw" role="status"></em></span></div><div class="film one" id="ef" data-film="${t.id}" data-one="${c0}"></div><div class="row"><button class="o" data-a="only">${em.only?'Add breaths':'Compressions only'}</button><button class="o" data-a="eback">Pause</button></div><p>${L[c0][1]}</p>
<button class="big go" data-a="eback2">They’re breathing</button>${no()?`<details id="cs"><summary>When can we stop?</summary><ul class="d">${C.li(a.n)}</ul><p>${a.l}</p></details>`:''}<h2>While someone presses</h2><ul class="d">${L.slice(c0+1).map(s=>`<li><b>${s[0]}.</b> ${s[1]}</li>`).join('')}</ul>${tline(t)}<p id="wls" class="wls" role="status"></p></div>`}
// Yes: what to have ready for the ambulance
function crew(t){return`<div class="w pg now">${bar()}${ctl()}<h1 tabindex="-1">While you wait</h1><ul class="d em-big"><li>Stay on the line until they tell you to hang up.</li><li>Send someone outside to wave them in.</li><li>Unlock the door, put a light on and shut pets away.</li><li>Fetch their medicines, or a list of them.</li><li>Call 999 again if they get worse.</li></ul><button class="o" data-a="enext">Back to step 1</button>${stopb(t)}${tline(t,'Tell the crew')}${where()}${people()}<h2>Are they still coming?</h2><p>If the call drops, or they say nobody can get to you, use the other set of steps.</p><button class="o" data-a="eroute">Nobody can come</button><br><br>${fin()}</div>`}
// No: the next hours
function after(t){const a=A(t);return`<div class="w pg now">${bar()}${ctl()}<h1 tabindex="-1">${a.cpr?'When to stop':'The next few hours'}</h1><ul class="d em-big">${C.li(a.n)}</ul>${a.w?`<div class="warn"><h2>Get them to a hospital if you see</h2><ul class="d">${C.li(a.w)}</ul></div>`:''}<h2>What first aid can’t do</h2><p>${a.l}</p><button class="o" data-a="enext">Back to step 1</button>${stopb(t)}${helpers(t)}${a.cpr?'':hosp()}${a.cpr||!aid(t)||em.pr?'':`<h2>Looking after them</h2><p>One tap notes a drink, a wee or a check. It warns you about danger signs and what’s overdue.</p><button class="b" data-a="ecare">${em.cr?'Open their care record':'Start a care record'}</button>`}${a.g?.length?`<h2>Steps you may need next</h2>${pics(a.g.map(i=>[i,C.getT(i).n]))}`:''}${tline(t)}${people()}<p class="src">Based on published first aid and rescue guidance. No medic has checked this for the app.</p>${fin()}</div>`}
function view(){const t=em.t&&C.getT(em.t);return!em.r?start():!em.who?who():!t?pick():em.run?runner(t):em.i>=t.st.length?no()?after(t):crew(t):step(t)}

// Every button on these screens
const open=(t,w,note)=>{if(em.t&&em.t!==t)(em.h=em.h||[]).push([em.t,em.i,em.who]);if(w)em.who=w;em.t=t;em.i=0;em.run=0;em.wh=em.wh||what();if(note)log(what());if(t==='fit'&&!em.fit)em.fit=Date.now();keep()};
const route=r=>{if(!em.r)em.at=Date.now();const ch=em.r!==r;em.r=r;if(ch)log(r==='y'?'Got through to 999':'Couldn’t get through to 999')};
const sh=()=>{C.draw(1);flow()};
function act(a,t,n,b){if(a!=='eclear')wipe=0;audio();
if(a==='ecare'){hush();C.care(em);keep();return}
if(a==='epr'){hush();em={pr:1};C.draw(1)}
if(a==='epr9')C.txt('#p9','For real, that would call 999.');
if(a==='eyes'||a==='eno'){route(a==='eyes'?'y':'n');C.draw(1)}
if(a==='eroute'){const T=em.t&&C.getT(em.t),e=T&&em.i>=T.st.length;route(no()?'y':'n');if(em.run){hush();stop();em.run=0;em.i=ci(T)}if(e&&!more(T))em.i=0;keep();sh()}
if(a==='ewho'){em.who=t;C.draw(1)}
if(a==='ewhat'){const f=!em.t;if(f){em.h=[];em.wh=''}open(t,'',f);sh()}
if(a==='eelse'){em.h=[];em.wh='';open(t,'x',1);sh()}
if(a==='ecpr'){const w=WHO[t]?t:'adult',d=em.t==='drown';log('Not breathing normally');open(w+'-cpr',w);em.i=3;if(d){em.dr=1;em.only=false;go(1);return}keep();sh()}
if(a==='enext'){const T=C.getT(em.t),m=T.st.length-(more(T)?0:1);if(em.i>=m&&!more(T)&&em.h?.length)[em.t,em.i,em.who]=em.h.pop();else if(em.i>=m&&em.wk&&!more(T)){location.hash='l-'+em.wk;return}else em.i=em.i>=m?0:em.i+1;keep();sh()}
if(a==='eback'){hush();if(em.run){stop();em.run=0;log('CPR paused');em.i=ci(C.getT(em.t))}else if(em.t&&em.i)em.i--;else if(em.t&&em.h?.length)[em.t,em.i,em.who]=em.h.pop();else if(em.wk){location.hash='l-'+em.wk;return}else if(em.t){em.t='';if(em.who==='x')em.who=''}else if(em.who)em.who='';else em.r='';keep();sh()}
if(a==='eback2'){hush();stop();em.run=0;log('Breathing again');open('check');em.i=5;keep();sh()}
if(a==='ereset'){hush();stop();if(!em.pr){keep();old=rd()}em={};C.draw(1)}
if(a==='eold'&&old){em=old;em.run=0;old=null;sh()}
if(a==='eclear'){if(!wipe){wipe=1;b.textContent='Tap again to clear it all';return}wipe=0;hush();stop();drop();em={};C.draw(1)}
if(a==='ehf'){em.hf=em.hf?0:1;if(!em.t){b.setAttribute('aria-pressed',!!em.hf);if(em.hf)speak('Hands-free is on. Choose what’s happening.');else hush();return}if(em.run){b.setAttribute('aria-pressed',!!em.hf);b.textContent='Hands-free '+(em.hf?'on':'off');return}keep();C.draw();app(a);flow()}
if(a==='ehp'){em.hf=em.hf===2?1:2;const m=em.hf===1;if(!m){hush();fill(0)}b.textContent=m?'Pause':'Carry on';if(m)flow()}
if(a==='ego')go(n);
if(a==='only'){em.only=!em.only;b.textContent=em.only?'Add breaths':'Compressions only'}
if(a==='burn'){audio();em.burn=Date.now();b.textContent='Restart';log('Started cooling')}
if(a==='fitt'){audio();em.fit=Date.now();em.fe=0;log('Fit started')}
if(a==='elog'){if(t==='Fit stopped'&&em.fit&&!em.fe){em.fe=Date.now();log('Fit stopped after '+mmss(em.fe-em.fit))}else{if(t==='Another fit started'){em.fit=Date.now();em.fe=0}log(t)}b.classList.add('em-ok');setTimeout(()=>b.classList.remove('em-ok'),900)}
if(a==='eundo'){em.lg.pop();keep();plg()}
if(a==='eloc'){b.disabled=true;C.txt('#eloc','Looking. This can take a minute.');navigator.geolocation.getCurrentPosition(p=>{const c=p.coords;em.loc={la:c.latitude.toFixed(5),lo:c.longitude.toFixed(5),ac:Math.max(1,Math.round(c.accuracy)),g:FA.gridRef(c.latitude,c.longitude)};keep();const e=C.$('#eloc')?.closest('.em-ad');if(e)e.outerHTML=where()},()=>{b.disabled=false;C.txt('#eloc','Couldn’t find you. Say the road, the town and something people can see.')},{enableHighAccuracy:true,timeout:45000,maximumAge:6e4})}}
const app=a=>C.$(`[data-a=${a}]`)?.focus({preventScroll:true});
setInterval(()=>{if(C.route()!=='now')return;if(em.run&&em.cp0){const m=Date.now()-em.cp0;C.txt('#rt',mmss(m));if(m>12e5&&!em.d20&&no()){em.d20=1;const d=C.$('#cs');if(d)d.open=true}}
if(em.t==='burns'&&em.burn){const m=em.burn+12e5-Date.now();C.txt('#tm',m>0?mmss(m+999):'Done');if(m<=0&&rang!==em.burn){rang=em.burn;log('20 minutes of cooling done');loud(900,.8);setTimeout(()=>loud(900,.8),1000)}}
if(em.t==='fit'&&em.fit){const m=(em.fe||Date.now())-em.fit;C.txt('#tm',mmss(m));C.txt('#fm',m<=3e5?'':no()?'Over 5 minutes. Get them to a hospital if you can.':'Over 5 minutes: call 999 now')}},400);
if(VO)try{speechSynthesis.getVoices()}catch(e){}
return{view,act,leave(){if(beat||em.run){stop();em.run=0}hush()},walk(t){hush();stop();em={pr:1,r:C.getT(t).off&&t!=='off-birth'?'n':'y',who:'x',t,i:0,wk:t};if(/^(baby|child|adult)-cpr$/.test(t)||t==='baby-choke')em.who=t.split('-')[0]},get s(){return em},set s(v){em=v||{}}}};
