/* ---------- さかな・採集・つり道具 ---------- */
const I=(id,name,price,sh,o)=>({id,name,price,sh:sh.split('/'),...o});
const ROD=(id,name,price,sh,c,o)=>I(id,name,price,sh,{gear:'rod',k:'rod',c,...o}),BAIT=(id,name,price,c,o)=>I(id,name,price,'1',{gear:'bait',k:'bait',c,...o});
const ITEMS=[
/* w場所 se季節(0春1夏2秋3冬) t時間(m朝d昼n夜) b餌 r出やすさ */
I('aji','マアジ',45,'11',{w:'sea',se:'0123',t:'mdn',b:['neri','ebi'],r:10,c:'#8fb3b5',c2:'#e9eee6',s:[15,32]}),
I('saba','マサバ',70,'11',{w:'sea',se:'123',t:'md',b:['neri','ebi','lure'],r:8,c:'#3f7f95',c2:'#e9eee6',s:[25,48]}),
I('kasa','カサゴ',130,'11',{w:'sea',se:'023',t:'mdn',b:['mimi','ebi'],r:5,c:'#c4533a',c2:'#eea57c',s:[15,30],fat:1.3}),
I('fugu','トラフグ',220,'11/11',{w:'sea',se:'03',t:'d',b:['mimi','ebi'],r:4,c:'#6d7b68',c2:'#fff',s:[25,55],fat:1.9}),
I('ika','アオリイカ',240,'1111',{w:'sea',se:'02',t:'n',b:['ebi','hika'],r:6,c:'#e9c9c2',c2:'#c98f94',s:[20,45],k:'squid'}),
I('katsu','カツオ',300,'111',{w:'sea',se:'01',t:'md',b:['lure'],r:5,c:'#34557d',c2:'#dfe6ea',s:[40,75],fat:1.1}),
I('tako','マダコ',380,'11/11',{w:'sea',se:'1',t:'dn',b:['ebi'],r:3.5,c:'#b5524a',c2:'#e9a79a',s:[30,70],k:'octo'}),
I('tachi','タチウオ',340,'11111',{w:'sea',se:'12',t:'n',b:['lure','hika'],r:4,c:'#cfd9e0',c2:'#9db0bf',s:[70,130],k:'long'}),
I('hira','ヒラメ',480,'111/111',{w:'sea',se:'3',t:'mn',b:['ebi','lure'],r:3,c:'#8b7350',c2:'#b99e73',s:[40,85],fat:1.5}),
I('tai','マダイ',520,'111/111',{w:'sea',se:'02',t:'md',b:['ebi'],r:2,c:'#e5776b',c2:'#fbd3c4',s:[35,88],fat:1.35}),
I('magu','クロマグロ',1500,'111111/111111',{w:'sea',se:'23',t:'m',b:['lure'],r:.6,c:'#23406a',c2:'#cdd8dc',s:[120,260],fat:1.2}),
I('funa','フナ',40,'11',{w:'canal pond',se:'0123',t:'mdn',b:['neri','mimi'],r:10,c:'#9a8a55',c2:'#d9cd9c',s:[12,30],fat:1.2}),
I('oika','オイカワ',55,'1',{w:'canal',se:'01',t:'md',b:['neri'],r:8,c:'#6fb0a8',c2:'#f0a58c',s:[8,16]}),
I('zari','ザリガニ',80,'11/10',{w:'canal pond',se:'01',t:'dn',b:['mimi','ebi'],r:6,c:'#c93f2c',c2:'#e5765c',s:[7,14],k:'cray'}),
I('koi','ニシキゴイ',380,'111',{w:'canal',se:'0123',t:'md',b:['neri','mimi'],r:2,c:'#f7f1e6',c2:'#e8552f',s:[40,80]}),
I('unagi','ウナギ',460,'1111',{w:'canal',se:'12',t:'n',b:['mimi','hika'],r:3,c:'#4b4a3c',c2:'#c9bd87',s:[40,90],k:'long'}),
I('supp','スッポン',620,'11/11',{w:'canal',se:'12',t:'d',b:['mimi','ebi'],r:2,c:'#6f7a4c',c2:'#a9a878',s:[15,35],k:'turtle'}),
I('kin','夜光キンギョ',900,'1',{w:'canal',se:'1',t:'n',b:['hika'],r:1.2,c:'#ff8a3d',c2:'#ffe27a',s:[8,18],fat:1.5}),
I('dojo','ドジョウ',50,'11',{w:'pond',se:'0123',t:'n',b:['mimi','neri'],r:9,c:'#a08756',c2:'#e3d3a3',s:[9,18],k:'long'}),
I('tana','タナゴ',90,'1',{w:'pond',se:'02',t:'md',b:['neri'],r:6,c:'#8e86c9',c2:'#f2a0b3',s:[5,10],fat:1.5}),
I('ayu','アユ',110,'11',{w:'pond',se:'12',t:'md',b:['neri','lure'],r:7,c:'#a9b36a',c2:'#f0ecc9',s:[15,28]}),
I('nama','ナマズ',260,'1111/0110',{w:'pond',se:'01',t:'n',b:['mimi','ebi'],r:4,c:'#56574f',c2:'#c9c4a8',s:[35,70],fat:1.1}),
I('rai','ライギョ',420,'1111',{w:'pond',se:'1',t:'d',b:['lure'],r:3,c:'#4f6b48',c2:'#b8b889',s:[45,90],fat:.8}),
I('nushi','池のぬし',1200,'11111/11111',{w:'pond',se:'0123',t:'mn',b:['hika'],r:.8,c:'#3d6b4d',c2:'#e3d06a',s:[90,140],fat:1.4}),
I('waka','ワカサギ',60,'1',{w:'ice',se:'0123',t:'mdn',b:['neri'],r:10,c:'#b9cfd6',c2:'#fff',s:[7,15]}),
I('kaji','カジカ',95,'1',{w:'ice',se:'23',t:'dn',b:['mimi'],r:7,c:'#8d7355',c2:'#dbc59f',s:[8,17],fat:1.4}),
I('iwana','イワナ',210,'11',{w:'ice',se:'012',t:'md',b:['mimi','lure'],r:5,c:'#6a7f74',c2:'#f2d9b5',s:[20,45]}),
I('hime','ヒメマス',260,'111',{w:'ice',se:'01',t:'mdn',b:['ebi','lure'],r:4,c:'#c25a4b',c2:'#9fb3b0',s:[22,40]}),
I('ito','イトウ',980,'11111/01110',{w:'ice',se:'23',t:'mn',b:['lure'],r:1,c:'#8a7f6d',c2:'#e88f78',s:[70,130]}),
I('auro','オーロラマス',1300,'111',{w:'ice',se:'3',t:'n',b:['hika'],r:1,c:'#62d0b6',c2:'#b79bf0',s:[30,60]}),
I('shell','さくら貝',35,'1',{k:'shell',c:'#f3a9a9',h:'潮見町の砂浜'}),I('star','ひとで',60,'11/10',{k:'star',c:'#f08a3c',h:'潮見町の砂浜'}),I('apple','赤りんご',30,'1',{k:'fruit',c:'#d8392f',h:'綿風村の果樹園'}),I('pear','洋なし',34,'1/1',{k:'fruit',c:'#c9cf55',h:'綿風村の果樹園'}),I('flower','綿毛の花',28,'1/1',{k:'flower',c:'#fff7dd',h:'綿風村の花畑'}),I('mush','まるきのこ',55,'1',{k:'mush',c:'#c4503e',h:'綿風村の草地'}),I('crys','雪の結晶石',90,'1/1',{k:'crys',c:'#9fdcf0',h:'白鐘の雪の上'}),I('petal','ひかり花びら',48,'1',{k:'flower',c:'#f59fc0',h:'灯坂の道ばた'}),
I('bab','アブラゼミ',60,'1',{k:'bug',bk:'semi',c:'#5a3a28',c2:'#8a5a38',se:'1',t:'md',w:'all',at:'tree',r:10,s:[5.2,6.2]}),
I('bmin','ミンミンゼミ',95,'1',{k:'bug',bk:'semi',c:'#3f5a44',c2:'#8fb07a',se:'1',t:'d',w:'all',at:'tree',r:6,s:[5.5,6.4],clear:1}),
I('bhig','ヒグラシ',150,'1',{k:'bug',bk:'semi',c:'#6a4a3a',c2:'#7d9a5a',se:'1',t:'mn',w:'all',at:'tree',r:4,s:[4.1,5.0],clear:1}),
I('bkab','カブトムシ',480,'1',{k:'bug',bk:'kabu',c:'#4a2418',c2:'#4a2418',se:'1',t:'mn',w:'all',at:'tree',r:1.6,s:[6.5,8.4]}),
I('bkuw','ノコギリクワガタ',420,'1',{k:'bug',bk:'kuwa',c:'#3a1c18',c2:'#3a1c18',se:'1',t:'n',w:'all',at:'tree',r:1.8,s:[5.0,7.2]}),
I('bmon','モンシロチョウ',30,'1',{k:'bug',bk:'cho',c:'#fbfaf2',c2:'#f3f0dc',se:'02',t:'md',w:'all',at:'fly',r:10,s:[4.5,5.4]}),
I('bage','アゲハ',110,'1',{k:'bug',bk:'cho',c:'#f2dc7a',c2:'#f2dc7a',se:'01',t:'d',w:'all',at:'fly',r:5,s:[7.0,9.0],rim:'#26232a'}),
I('bsio','シオカラトンボ',85,'1',{k:'bug',bk:'tombo',c:'#8fb0c8',c2:'#8fb0c8',se:'1',t:'md',w:'all',at:'water',r:7,s:[4.8,5.6]}),
I('boni','オニヤンマ',340,'1',{k:'bug',bk:'tombo',c:'#23242a',c2:'#23242a',se:'1',t:'d',w:'all',at:'water',r:1.8,s:[9.0,10.6],st:'#e8d24a',ey:'#3fa06a'}),
I('baka','アキアカネ',60,'1',{k:'bug',bk:'tombo',c:'#c8402f',c2:'#c8402f',se:'2',t:'md',w:'all',at:'fly',r:10,s:[3.6,4.4],ey:'#7a2a20'}),
I('bbat','ショウリョウバッタ',50,'1',{k:'bug',bk:'batta',c:'#8fbf4f',c2:'#a5cf68',se:'12',t:'d',w:'all',at:'ground',r:7,s:[4.5,8.0]}),
I('bkoo','コオロギ',70,'1',{k:'bug',bk:'batta',c:'#5a3a28',c2:'#6f4a34',se:'2',t:'n',w:'all',at:'ground',r:9,s:[2.4,3.2]}),
I('bten','ナナホシテントウ',40,'1',{k:'bug',bk:'tento',c:'#d8402f',c2:'#d8402f',se:'01',t:'md',w:'all',at:'ground',r:5,s:[0.6,0.9],ws:.4}),
I('bhot','ゲンジボタル',210,'1',{k:'bug',bk:'hotaru',c:'#2b2622',c2:'#d9ff6a',se:'1',t:'n',w:'all',at:'water',r:7,s:[1.2,1.8],ws:.42}),
I('bmino','ミノムシ',90,'1',{k:'bug',bk:'mino',c:'#7a5a3c',c2:'#7a5a3c',se:'23',t:'mdn',w:'both',at:'tree',r:4,s:[3.0,4.5]}),
I('byuki','ゆきむし',130,'1',{k:'bug',bk:'yuki',c:'#5a6a86',c2:'#fff',se:'3',t:'dn',w:'both',at:'fly',r:6,s:[0.4,0.6],ws:.5}),
I('boot','ながれついた長ぐつ',5,'10/11',{k:'boot',c:'#54724f',junk:1,h:'水の中'}),I('bottle','空きびん',8,'1/1',{k:'bottle',c:'#8fc9b4',junk:1,h:'水の中'}),
I('net','むしとりあみ',150,'111',{gear:'net',k:'net',c:'#b98a4a',d:'そっと近づいて、虫のそばでふる'}),
ROD('rod1','竹ざお',200,'1111','#b98a4a',{zone:1,reel:1,keep:1,luck:1,d:'軽くて素直な、はじめの一本'}),
ROD('rodi','氷穴ざお',900,'11','#5f9fc4',{zone:.85,reel:.9,keep:1,luck:1,ice:1.45,d:'短くてかさばらない。白鐘の氷の穴でだけ本領を発揮'}),
ROD('rod2','しなりグラス竿',1200,'11111','#3f8c95',{zone:1.18,reel:1.2,keep:1.2,luck:1.15,d:'よくしなって糸が切れにくい'}),
ROD('rod3','くろがねカーボン竿',4500,'11111','#30343d',{zone:1.28,reel:1.55,keep:1.35,luck:1.4,d:'巻きが速い。大物ねらいに'}),
ROD('rod4','名匠の漆竿',15000,'111111','#a52a35',{zone:1.55,reel:1.75,keep:1.8,luck:2,d:'長くてかさばるが、すべてが一級品'}),
BAIT('neri','ねりえ',5,'#e3c9a0',{d:'小さめの魚むけ。どの町でも使いやすい'}),BAIT('mimi','ミミズ',10,'#c97a72',{d:'水の底にいる魚むけ'}),BAIT('ebi','エビ',20,'#f09a7a',{d:'海の高級魚や、タコ、イカむけ'}),BAIT('hika','ひかり餌',60,'#8ff0c8',{d:'夜の魚や、めずらしい魚むけ'}),BAIT('lure','銀のルアー',900,'#cdd6dc',{keepu:1,d:'ほかの魚を追う魚むけ。減らないが、糸が切れるとなくなる'})];
const IT=Object.fromEntries(ITEMS.map(i=>[i.id,i])),FISH=ITEMS.filter(i=>i.w&&i.k!='bug'),RODS=ITEMS.filter(i=>i.gear=='rod'),BAITS=ITEMS.filter(i=>i.gear=='bait');
const SEA=['春','夏','秋','冬'],BAND={m:'朝',d:'昼',n:'夜'},PLACE={sea:'潮見町',canal:'灯坂',pond:'綿風村',ice:'白鐘'};
for(const f of ITEMS)if(f.k=='bug')f.h=(f.w=='both'?'どの町でも':'白鐘のほか')+' '+(f.se.length>3?'一年中':[...f.se].map(i=>SEA[i]).join(''))+' '+(f.t.length>2?'いつでも':[...f.t].map(t=>BAND[t]).join(''))+' '+{tree:'木の幹',fly:'草むらの上',water:'水辺',ground:'草の中'}[f.at];
for(const f of FISH)f.h=f.w.split(' ').map(w=>PLACE[w]).join('と')+' '+(f.se.length>3?'一年中':[...f.se].map(i=>SEA[i]).join(''))+' '+(f.t.length>2?'いつでも':[...f.t].map(t=>BAND[t]).join(''));
function drawItem(b,d){const c=d.c,e=d.c2,f=d.fat||1;
 if(d.k=='bug')bugB(b,d);
 else if(d.k=='net'){b.tube('#b98a4a',[[-.15,.2,0],[1.2,.2,0]],[.028,.034],{n:2,s:10});b.as('metal',b=>b.ring('#c9d0d2',-.42,.2,0,.28,.018,PI/2));b.as('cloth',b=>b.turn('#eef4ee',-.42,.0,0,[[0,-.32],[.12,-.27],[.22,-.1],[.27,.12],[.28,.2]],22))}
 else if(d.k=='rod'){const L=d.sh[0].length,n=L*.5;b.cyl(c,0,.2-n,0,.02,.045,n*2,8,0,-PI/2);b.cyl('#4a3122',-n*.78,.2-n*.2,0,.075,.075,n*.4,10,0,PI/2);b.put(geo('t0.35',()=>new T.TorusGeometry(1,.35,8,20)),'#c9d0d2',-n*.45,.08,.02,.1,.1,.1);b.ball('#34525a',-n*.45,.08,.02,.06);for(let i=0;i<L;i++)b.ball('#e9edf0',-n*.2+i*n*1.15/L,.16,0,.028)}
 else if(d.k=='bait'){if(d.id=='lure'){b.ball(c,0,.3,0,.3,.42,.3);b.ball('#4f8fc4',0,.36,0,.24,.3,.28);b.ball('#222',-.2,.33,.07,.03);b.ring('#8c979c',.3,.2,0,.07,.018)}else{b.cyl('#f7f1e2',0,0,0,.3,.26,.3,16);b.cyl('#2f7d8c',0,.08,0,.293,.28,.12,16);for(let i=0;i<9;i++)b.ball(c,Math.sin(i*2.4)*.16,.33+(i%3)*.05,Math.cos(i*2.4)*.16,d.id=='mimi'?.06:.09,.8,d.id=='mimi'?2:1)}}
 else if(d.k=='boot'){b.cyl(c,-.16,.1,0,.17,.16,.62,12);b.ball(c,.06,.13,0,.18,.75,.9,1.9);b.cyl('#c9b98a',-.16,.66,0,.18,.18,.07,12);b.box('#3a4a36',.06,0,0,.62,.05,.3)}
 else if(d.k=='bottle'){b.cyl(c,0,0,0,.18,.18,.5,14);b.cyl(c,0,.5,0,.06,.18,.16,14);b.cyl(c,0,.64,0,.06,.06,.2,10);b.cyl('#a96d3f',0,.82,0,.065,.055,.08,10);b.box('#fff8e4',0,.14,.16,.2,.22,.05)}
 else if(d.k=='octo')b.as('gloss',b=>{const sp=(x,y)=>hash(Math.round(x*30),Math.round(y*30))>.8?e:c;b.put((g=>g)(new T.SphereGeometry(1,24,18)),sp,0,.6,-.03,.27,.33,.27,-.15);b.ball(c,0,.34,0,.2,.8);for(let i=0;i<8;i++){const a=i*PI/4+.39,S=Math.sin(a),C=Math.cos(a),q=i%2?1:-1;b.tube(i%2?c:shade(c,1.12),[[S*.1,.3,C*.1],[S*.3,.16,C*.3],[S*.42+C*.05*q,.06,C*.42-S*.05*q],[S*.48+C*.16*q,.1,C*.48-S*.16*q],[S*.42+C*.2*q,.17,C*.42-S*.2*q]],[.085,.068,.048,.03,.008],{n:14,s:9});for(let k=0;k<3;k++)b.ball(e,S*(.3+k*.06)+C*.05,.1-k*.02,C*(.3+k*.06)-S*.05,.02)}for(const q of[-1,1]){b.ball('#f7efe0',q*.11,.48,.2,.055);b.ball('#16161a',q*.115,.48,.243,.032,.8,.6);b.ball('#fff',q*.105,.495,.262,.01)}b.tube(shade(c,.7),[[-.03,.37,.2],[0,.355,.215],[.03,.37,.2]],[.015,.022,.015],{n:5})});
 else if(d.k=='turtle'){b.as('stone',b=>b.turn((x,y,z)=>{const r=Math.hypot(x,z),a=Math.atan2(x,z);return r>.36?shade(c,.75):Math.abs(Math.sin(a*3))<.12&&r>.14||Math.abs(r-.2)<.018?shade(c,.6):hash(Math.round(a*2),Math.round(r*5))>.5?shade(c,1.18):c},0,.1,0,[[0,-.04],[.36,-.02],[.43,.04],[.4,.12],[.3,.23],[.2,.28],[.1,.305],[0,.31]],36));b.as('skin',b=>{b.tube(e,[[-.32,.16,0],[-.47,.2,0],[-.6,.27,0]],[.08,.07,.09],{n:8,s:12,u:[0,1,0]});b.ball(e,-.63,.28,0,.1,.85,.9,1.2);b.tube(e,[[-.72,.29,0],[-.8,.29,0]],[.03,.018],{n:3});for(const x of[-.26,.28])for(const z of[-1,1]){b.tube(e,[[x,.12,z*.28],[x*1.25,.07,z*.42],[x*1.45,.02,z*.5]],[.08,.075,.05],{n:6,s:10,f:.7,u:[0,1,0]})}b.tube(e,[[.4,.1,0],[.55,.07,0]],[.04,.008],{n:4})});b.as('gloss',b=>{for(const z of[-1,1]){b.ball('#f3e9a8',-.67,.33,z*.07,.025);b.ball('#111',-.68,.332,z*.083,.015)}})}
 else if(d.k=='cray')b.as('gloss',b=>{b.tube((x,y)=>y>.24?c:mixC(c,e,.6),[[-.3,.22,0],[-.1,.25,0],[.1,.23,0]],[.06,.14,.12],{n:10,s:14,u:[0,1,0]});for(let i=0;i<5;i++)b.tube(i%2?shade(c,1.15):c,[[.08+i*.095,.22-i*.012,0],[.2+i*.095,.21-i*.012,0]],[.122-i*.012,.105-i*.012],{n:3,s:14,u:[0,1,0]});for(let i=0;i<5;i++){const a=(i-2)*.42;b.tube(e,[[.56,.16,0],[.66+Math.cos(a)*.04,.15,Math.sin(a)*.1],[.72+Math.cos(a)*.08,.13,Math.sin(a)*.2]],[.03,.055,.02],{n:5,s:8,f:.3,u:[0,1,0]})}for(const s of[-1,1]){b.tube(c,[[-.16,.2,s*.1],[-.22,.16,s*.28],[-.42,.17,s*.32]],[.035,.03,.04],{n:8});b.tube(c,[[-.4,.17,s*.32],[-.55,.18,s*.36],[-.74,.18,s*.27]],[.04,.095,.012],{n:9,s:10,f:.55,u:[0,1,0]});b.tube(shade(c,.85),[[-.46,.18,s*.27],[-.6,.18,s*.2],[-.72,.18,s*.21]],[.03,.045,.01],{n:7,s:8,f:.6,u:[0,1,0]});for(let i=0;i<3;i++)b.tube(shade(c,.85),[[-.1+i*.09,.18,s*.1],[-.1+i*.11,.2,s*.26],[-.1+i*.13,.01,s*.34]],[.018,.015,.005],{n:7,s:5});b.tube(c,[[-.32,.25,s*.03],[-.6,.42,s*.14],[-.85,.36,s*.3]],[.009,.006,.002],{n:10,s:5});b.tube(c,[[-.28,.29,s*.06],[-.32,.33,s*.085]],[.018,.016],{n:2});b.ball('#111',-.33,.345,s*.09,.028)}b.tube(c,[[-.3,.27,0],[-.43,.29,0]],[.03,.004],{n:3})});
 else if(d.k=='squid')b.as('gloss',b=>{const sp=(x,y)=>hash(Math.round(x*26),Math.round(y*26))>.72?e:y>.5?mixC(c,e,.35):c;b.put((g=>{g.rotateZ(PI/2);return g})(lathe([[0,-.12],[.13,-.12],[.17,-.02],[.175,.18],[.14,.42],[.07,.6],[0,.68]],22)),sp,0,.45,0);b.as('cloth',b=>{for(const q of[-1,1]){b.fan(mixC(c,e,.45),[[-.12,.45+q*.13,0],[-.2,.45+q*.27,.01],[-.4,.45+q*.29,.01],[-.58,.45+q*.16,.01],[-.67,.45,0]])}});b.ball(sp,.18,.45,0,.125,1,.95,1.1);for(let i=0;i<8;i++){const q=(i-3.5)/3.5,z=i%2?.05:-.05;b.tube(i%2?c:mixC(c,e,.5),[[.24,.45+q*.07,z],[.46,.45+q*.13,z*1.6],[.68+hash(i)*.08,.45+q*.12+Math.sin(i)*.05,z]],[.032,.022,.005],{n:9,s:7})}for(const q of[-1,1])b.tube(c,[[.24,.45,.06],[.6,.45+q*.17,.1],[.95,.45+q*.13,.06],[1.02,.45+q*.09,.05]],[.014,.011,.03,.008],{n:12,s:6});b.ball('#f7efe0',.2,.47,.112,.05,1,.5);b.ball('#16161a',.2,.47,.13,.032,1,.5);b.ball('#fff',.19,.485,.145,.01)});
 else if(d.k=='long')longB(b,d);
 else if(0){const L=d.sh[0].length,q=L*.19;for(let i=0;i<20;i++)b.ball(c,-q+i*q/10,.4+Math.sin(i*.45)*.05,0,(.14-i*.0045));for(const z of[-1,1])b.ball('#222',-q-.06,.46,z*.1,.028);b.ball(e,-q*.8,.33,.03,.11)}
 else if(d.w)fishB(b,d);
 else if(0){const lx=d.sh[0].length/Math.max(1,d.sh.length*1.4),k=clamp(lx*.62,.8,1.7);b.ball(c,0,.45,0,.5*k,.5*f/k,.36/k);b.ball(e,-.02,.36,0,.46*k,.42*f/k,.35/k);b.at(.52*k,.45,0,0,b=>{b.box(c,.1,-.02,0,.3,.13,.05,0,0,.7);b.box(c,.1,-.12,0,.3,.13,.05,0,0,-.7)});b.box(c,0,.6*f**.4,0,.35*k,.16,.04,0,0,-.1);for(const s of[-1,1]){b.ball('#fff',-.36*k,.5,s*.1,.06);b.ball('#1c1c1c',-.37*k,.5,s*.14,.035)}b.box(e,-.08,.36,.19,.18,.09,.03,0,0,-.4)}
 else if(d.k=='shell')b.as('gloss',b=>{for(let i=0;i<11;i++){const a=(i-5)*.235,S=Math.sin(a),C=Math.cos(a),l=.3-.03*Math.abs(i-5)*.4;b.tube(i%2?'#fbdcd3':c,[[S*.02,.04,.12],[S*l*.55,.13,.12-C*l*.55],[S*l,.05,.12-C*l]],[.014,.034,.041],{n:7,s:7,f:.6,u:[0,1,0]})}b.tube(c,[[-.07,.045,.115],[0,.06,.135],[.07,.045,.115]],[.02,.032,.02],{n:6})});
 else if(d.k=='star')b.as('stone',b=>{for(let i=0;i<5;i++){const a=i*1.257;b.tube(c,[[0,.07,0],[Math.sin(a)*.15,.08,Math.cos(a)*.15],[Math.sin(a+.08)*.3,.04,Math.cos(a+.08)*.3]],[.095,.075,.022],{n:8,s:10,f:.65,u:[0,1,0]});for(let k=1;k<6;k++)b.ball('#ffd0a0',Math.sin(a)*k*.047,.135-k*.011,Math.cos(a)*k*.047,.013)}});
 else if(d.k=='fruit'){const p=d.id=='pear';b.as('gloss',b=>b.turn((x,y)=>p?(y<.16?'#b9c24a':'#d6d860'):(y>.325?'#d99a3c':x>.05?'#b8241f':'#d23329'),0,0,0,p?[[0,.02],[.1,0],[.185,.07],[.2,.16],[.16,.26],[.1,.36],[.07,.43],[0,.45]]:[[0,.05],[.09,.0],[.18,.07],[.215,.19],[.18,.31],[.09,.355],[.03,.325],[0,.31]],26));b.as('wood',b=>b.tube('#6b4426',[[0,p?.43:.31,0],[.015,p?.5:.39,0],[.045,p?.55:.44,0]],[.013,.012,.015],{n:5,s:6}));b.as('leaf',b=>b.tube('#5a9a4c',[[.01,p?.5:.38,0],[.09,p?.55:.45,.03],[.19,p?.5:.4,.05]],[.005,.048,.004],{f:.15,n:8,s:8,u:[0,1,0]}))}
 else if(d.k=='flower'){b.as('leaf',b=>{b.tube('#5f9a4c',[[0,0,0],[.02,.2,0],[0,.4,0]],[.016,.013,.013],{n:6,s:6});for(const s of[-1,1])b.tube('#6aad52',[[0,.06,0],[s*.1,.2,.02],[s*.17,.2,.04]],[.008,.034,.003],{f:.2,n:7,s:6})});b.as('cloth',b=>{for(let r=0;r<2;r++)for(let i=0;i<8;i++){const a=i*.785+r*.39,R=.17-r*.05,C=r?shade(c,.94):c;b.tube(C,[[0,.4+r*.015,0],[Math.sin(a)*R*.6,.44+r*.02,Math.cos(a)*R*.6],[Math.sin(a)*R,.43+r*.03,Math.cos(a)*R]],[.014,.046,.012],{f:.25,n:6,s:7,u:[0,1,0]})}for(let i=0;i<12;i++)b.ball(i%2?'#f3bf45':'#e39a2c',Math.sin(i*2.4)*.035*Math.sqrt(i/4),.475,Math.cos(i*2.4)*.035*Math.sqrt(i/4),.017)})}
 else if(d.k=='mush'){b.turn('#f5ead2',0,0,0,[[0,0],[.12,0],[.1,.06],[.07,.16],[.08,.24]],18);b.as('cloth',b=>{b.turn('#ecd9b8',0,.19,0,[[.07,.03],[.2,0],[.24,.015]],26);for(let i=0;i<20;i++){const a=i*.314;b.tube('#d9c29c',[[Math.sin(a)*.08,.215,Math.cos(a)*.08],[Math.sin(a)*.22,.2,Math.cos(a)*.22]],[.004,.006],{n:1,s:4})}});b.as('gloss',b=>{b.turn(c,0,.2,0,[[.23,.0],[.25,.03],[.22,.12],[.13,.2],[0,.235]],28);for(let i=0;i<9;i++){const u=.25+hash(i,4)*.6,a=i*2.4;b.ball('#fff8ea',Math.sin(a)*.235*u,.2+.23*Math.sqrt(1-u*u*.93),Math.cos(a)*.235*u,.024+hash(i)*.014,.5)}})}
 else if(d.k=='crys')b.as('gloss',b=>{const C=(x,z,r,h,l,k)=>b.put(geo('crysg',()=>{const v=[],f=[];for(const[y,q]of[[0,.75],[.72,1]])for(let i=0;i<6;i++)v.push(Math.sin(i*1.047)*q,y,Math.cos(i*1.047)*q);v.push(0,1,0);for(let i=0;i<6;i++){const n=(i+1)%6;f.push(i,n,i+6,n,n+6,i+6,i+6,n+6,12)}const g=mesh3(v,f).toNonIndexed();g.computeVertexNormals();return g}),k,x,0,z,r,h,r,l[0],0,l[1]);C(0,0,.1,.6,[0,0],c);C(.12,.04,.07,.42,[.1,-.35],'#cdeffa');C(-.11,.03,.065,.36,[.1,.4],'#b9e6f6');C(.02,.12,.055,.26,[.45,0],'#e2f7ff');C(-.03,-.11,.06,.34,[-.35,.1],'#8fcfe6')})}
{const Z={top:'11/11',bottom:'1/1',shoes:'11',hat:'11',face:'1',back:'1/1'};for(const c of CLOTHES)IT[c.id]=I(c.id,c.name,c.price,Z[c.slot],{k:'wear',gear:'wear',d:SLOT[c.slot]+'。着替えられる'})}
/* ---------- 10×5のもちもの ---------- */
const IW=10,IH=5,STK=20;
const shape=(id,r=0)=>{let a=IT[id].sh.map(s=>[...s].map(Number));for(let i=0;i<r%4;i++)a=a[0].map((_,x)=>a.map(q=>q[x]).reverse());return a};
const cells=(id,r)=>shape(id,r).flatMap((q,y)=>q.flatMap((v,x)=>v?[[x,y]]:[]));
const fits=(id,x,y,r,skip)=>{const oc=new Set();for(const e of S.inv)if(e!=skip)for(const[a,b]of cells(e.id,e.r))oc.add((e.y+b)*IW+e.x+a);return cells(id,r).every(([a,b])=>x+a>=0&&x+a<IW&&y+b>=0&&y+b<IH&&!oc.has((y+b)*IW+x+a))};
const spot=id=>{for(const r of[0,1,2,3])for(let y=0;y<IH;y++)for(let x=0;x<IW;x++)if(fits(id,x,y,r))return{x,y,r};return null};
/* 入らなかったぶんを返す */
function stow(id,n=1){const left=[];if(IT[id].gear=='bait'){for(const e of S.inv)if(e.id==id&&e.n<STK){const k=Math.min(n,STK-e.n);e.n+=k;n-=k}while(n>0){const k=Math.min(n,STK),p=spot(id);p?S.inv.push({id,...p,n:k}):left.push({id,r:0,n:k});n-=k}return left}while(n-->0){const p=spot(id);p?S.inv.push({id,...p}):left.push({id,r:0})}return left}
const cnt=id=>S.inv.reduce((a,e)=>a+(e.id==id?e.n||1:0),0);
function takeI(id,n=1){for(let i=S.inv.length-1;i>=0&&n>0;i--){const e=S.inv[i];if(e.id!=id)continue;if(e.n>n){e.n-=n;n=0}else{n-=e.n||1;S.inv.splice(i,1)}}}
const has=id=>Object.values(S.look).includes(id)||cnt(id)>0||S.box[id]>0;const toBox=e=>S.box[e.id]=(S.box[e.id]||0)+(e.n||1);
const rodNow=()=>cnt(S.rod)?S.rod:(RODS.find(r=>cnt(r.id))||{}).id,baitNow=()=>cnt(S.bait)?S.bait:(BAITS.find(r=>cnt(r.id))||{}).id;
const season=()=>(Math.floor((S.day-1)/7)+(S.so||0))%4,band=()=>{const h=S.min/60;return h<5||h>=18?'n':h<10?'m':'d'};
