import * as THREE from 'three';
import {scene,clamp,ease,lerp,W,clip,rise,drop,fade,track,mat} from './geo.js';
import {G,ground,lotLine,recuo,subBox,X,Y} from './model.js';

const $=s=>document.querySelector(s);
const DUR=122;
/* ---------- renderer / câmera ---------- */
const cv=$('#cv');
let renderer;try{renderer=new THREE.WebGLRenderer({canvas:cv,antialias:true,preserveDrawingBuffer:true});}catch(e){document.body.insertAdjacentHTML('beforeend','<p style="position:fixed;inset:0;display:grid;place-items:center;color:#DEC28D;font:16px sans-serif;text-align:center">Este navegador não conseguiu abrir o 3D.<br>Tente outro navegador ou atualize o atual.</p>');throw e;}
renderer.setPixelRatio(Math.min(devicePixelRatio,2));
renderer.localClippingEnabled=true; renderer.shadowMap.enabled=true; renderer.shadowMap.type=THREE.PCFSoftShadowMap;
renderer.toneMapping=THREE.ACESFilmicToneMapping; renderer.toneMappingExposure=1.05;
scene.background=new THREE.Color(0x080808);
scene.add(new THREE.HemisphereLight(0xfff4e0,0x2b2b2b,1.15));
const sun=new THREE.DirectionalLight(0xfff0d8,2.6);sun.position.set(-30,50,28);sun.castShadow=true;
sun.shadow.mapSize.set(2048,2048);const sc=sun.shadow.camera;sc.left=-34;sc.right=34;sc.top=34;sc.bottom=-34;sc.near=1;sc.far=140;sun.shadow.bias=-.0004;
scene.add(sun);
const cam=new THREE.OrthographicCamera(-10,10,10,-10,-300,600);
const K=[ // t, az, el, zoom, tx,ty,tz
 [0,0,89.5,64,0,0,0],[7,0,89.5,58,0,0,0],[10.5,-36,38,54,0,0,-1],[19,-40,36,50,0,0,-1],[22,90,89.5,32,0,0,0],[27.5,90,89.5,32,0,0,0],
 [36,-42,36,36,0,1,0],[54,-20,33,34,0,1,0],
 [58,-36,50,36,0,0,-1],[61,-34,52,22,0,0,-3.5],[66,-30,52,22,-2,0,-3.5],[67,-40,50,22,-3,0,12],[70,-40,50,22,-3,0,12],
 [71,-24,44,26,0,0,-17],[78,-22,46,24,0,-1,-17],[83,-22,46,24,0,-1,-17],[86.5,-36,50,34,0,3,-1],[88.5,-36,52,26,-2,3,1],[92,-42,48,26,-2,3,-2],[96,-30,46,26,0,3,-5],[100,-34,48,28,0,3,-2],[104,-38,40,36,0,2,-2],[108,-38,40,36,0,2,-2],
 [122,320,30,42,0,1.5,-3]];
let dAz=0,dEl=0,zMul=1;
function camAt(t){let i=0;while(i<K.length-2&&t>=K[i+1][0])i++;const a=K[i],b=K[i+1];const p=ease(clamp((t-a[0])/(b[0]-a[0])));return a.map((v,j)=>j===0?t:lerp(v,b[j],p));}
function place(t){const [,az,el,zm,tx,ty,tz]=camAt(t);const A=rad(az+dAz),Ee=rad(clamp(el+dEl,12,89.5));
 const asp=cv.clientWidth/cv.clientHeight,hh=zm*zMul/2,wide=cv.clientWidth>900,fx=wide?.62:.5,fy=wide?.58:.66;cam.left=-2*hh*asp*fx;cam.right=2*hh*asp*(1-fx);cam.top=2*hh*(1-fy);cam.bottom=-2*hh*fy;cam.updateProjectionMatrix();
 cam.position.set(tx+Math.sin(A)*Math.cos(Ee)*200,ty+Math.sin(Ee)*200,tz+Math.cos(A)*Math.cos(Ee)*200);cam.up.set(0,1,0);cam.lookAt(tx,ty,tz);}
const rad=d=>d*Math.PI/180;

/* ---------- animadores ---------- */
const A=[];const an=f=>A.push(f);
const T_=G; for(const k of ['t_gourmet','t_banheiroG','t_depositoG','t_escada']) G[k]=G[k]||[];
// terreno / lote
an(t=>{const v=track(0,[[8,12,1]])(t);lotLine.forEach((k,i)=>{const p=ease(clamp(v*4-i)),s=k.userData.seg;k.visible=p>.001;
  const L=Math.hypot(s.ex-s.sx,s.ez-s.sz);const cx=lerp(s.sx,s.ex,p/2),cz=lerp(s.sz,s.ez,p/2);k.position.x=cx;k.position.z=cz;
  if(s.hor)k.scale.x=Math.max(.001,L*p);else k.scale.z=Math.max(.001,L*p);});});
an(t=>{const v=track(0,[[12,14,1],[19,21,0]])(t);recuo.forEach(k=>{k.visible=v>.01;});recuo[0].material.opacity=.7*v;});
an(t=>rise(G.muros,track(0,[[13,18,1]])(t),.7));
an(t=>drop(G.slab0,track(0,[[14.5,17.5,1]])(t),10,.5));
an(t=>{rise(G.radier,track(0,[[19.5,21.5,1]])(t),0);rise(G.garFloor,track(0,[[20,22,1]])(t),0);sun.castShadow=t>=28;});
// planta (linhas) -> volume
const flat=(ms,pv)=>ms.forEach(k=>{k.visible=pv>.01;k.scale.y=Math.max(.001,.09*pv);});
an(t=>{const pv=track(0,[[20.5,23,1]])(t),rv=track(0,[[28,36,1]])(t),gv=track(1,[[58.5,61.5,0]])(t);
  if(rv<=0){flat(G.T_keep,pv);flat(G.T_go,pv);}else{rise(G.T_keep,rv,.55);rise(G.T_go,rv*gv,.55);}});
an(t=>{const v=track(0,[[32,35,1]])(t);fade(G.furn_T,v);fade(G.cars,track(0,[[33,36,1]])(t));fade(G.furn_old,Math.min(track(0,[[34,36.5,1]])(t),track(1,[[58.5,60.5,0]])(t)));});
an(t=>drop(G.garR,track(0,[[34,38,1]])(t),6,.4));
// 1º pavimento (construção)
an(t=>drop(G.U_slab,track(0,[[37,41,1]])(t),9,.3));
an(t=>{const rv=track(0,[[41,48,1]])(t);rise(G.U_keep,rv,.55);
  rise(G.U_goExt,rv*track(1,[[91,93.5,0]])(t),.55);rise(G.U_goCol,rv*track(1,[[85,88,0]])(t),.55);rise(G.U_goDemi,rv*track(1,[[96,98.5,0]])(t),.3);rise(G.U_goSala,rv*track(1,[[99,101.5,0]])(t),.3);});
an(t=>drop(G.roof,track(0,[[48,52,1]])(t),8,.4));
an(t=>fade(G.furn_U,track(0,[[49,52,1]])(t)));
// corte horizontal (planta aberta)
an(t=>{clip.constant=track(100,[[54,58,2.99],[83.5,86.5,6.25],[112,115.5,100]])(t);});
// térreo: o que muda
an(t=>{const v=track(0,[[61,63.5,1],[112,115,0]])(t);fade(G.t_cozinha1,v);fade(G.t_cozinha2,v);});
an(t=>fade(G.furn_k,track(0,[[63,65.5,1]])(t)));
an(t=>{rise(G.T_new,track(0,[[64,67,1]])(t),.4);const v=track(0,[[66,68,1],[112,115,0]])(t);fade(G.t_despensa,v);});
an(t=>{drop(G.garN,track(0,[[67.5,70,1]])(t),5,.4);fade(G.t_garagem,track(0,[[69,71,1],[112,115,0]])(t));});
an(t=>{rise(G.G_floor,track(0,[[71,72.5,1]])(t),0);rise(G.G_walls,track(0,[[72,75,1]])(t),.5);rise(G.G_muros,track(0,[[73,75.5,1]])(t),.3);});
an(t=>{fade(G.pool,track(0,[[77,80,1]])(t));});
an(t=>{fade(G.G_furn,track(0,[[75,78,1]])(t));const v=track(0,[[77,79,1],[112,115,0]])(t);['t_gourmet','t_banheiroG','t_depositoG','t_escada'].forEach(n=>fade(G[n],v));});
an(t=>{const v=track(0,[[78,80.5,1]])(t);fade(G.G_stair,v);const vs=v*track(1,[[84,86,0]])(t);fade(G.G_gym,track(0,[[80,83,1],[84,86,0]])(t));subBox.visible=vs>.01;subBox.material.opacity=.14*vs;subBox.children[0].material.opacity=.9*vs;});
// 1º pavimento: o que muda
an(t=>{rise(G.U_newCol,track(0,[[87,90,1]])(t),.5);rise(G.U_salaGl,track(0,[[89,91.5,1]])(t),0);
  const v=track(0,[[89.5,92,1],[112,115,0]])(t);['u_closet','u_banho','u_escrit','u_banhoS','u_sala'].forEach(n=>fade(G[n],v));});
an(t=>{drop(G.U_slabQ,track(0,[[91,94,1]])(t),5,0);rise(G.U_newQ,track(0,[[93,96,1]])(t),.5);fade(G.u_quarto,track(0,[[95,97,1],[112,115,0]])(t));});
an(t=>{drop(G.U_slabS,track(0,[[95,98,1]])(t),5,0);rise(G.U_newRear,track(0,[[97,100,1]])(t),.5);rise(G.U_rail,track(0,[[99,101,1]])(t),.3);fade(G.u_sacada,track(0,[[100,102,1],[112,115,0]])(t));});
an(t=>fade(G.u_corredor,track(0,[[98.5,100.5,1],[112,115,0]])(t)));
an(t=>fade(G.u_livre,track(0,[[101.5,103.5,1],[112,115,0]])(t)));
an(t=>drop(G.roofN,track(0,[[112,115.5,1]])(t),6,0));
an(t=>{const e=ground.grid.material;e.opacity=.45*(t<7?1:lerp(1,.55,clamp((t-7)/4)));});

const tint=(ms,on)=>ms.forEach(k=>{if(!k.userData.m0)k.userData.m0=k.material;k.material=on?mat.red:k.userData.m0;});
an(t=>{tint(G.T_go,t>=57.4&&t<62);tint(G.U_goCol,t>=84.2&&t<89);tint(G.U_goExt,t>=90&&t<95);tint(G.U_goDemi,t>=95.2&&t<100);tint(G.U_goSala,t>=98.2&&t<103);});
/* ---------- rótulos ---------- */
const labs=[];const L=$('#labels');
function lab(t0,t1,x,y,z,n,txt,c='#DEC28D',cls=''){const el=document.createElement('div');el.className='lb '+cls;el.innerHTML=(n?`<b style="background:${c}">${n}</b>`:'')+`<span>${txt}</span>`;L.appendChild(el);const [wx,wz]=W(x,y);labs.push({t0,t1,el,p:new THREE.Vector3(wx,z,wz)});}
const P=(px,py)=>[X(px),Y(py)];
const lp=(t0,t1,px,py,z,n,txt,c,cls)=>{const [x,y]=P(px,py);lab(t0,t1,x,y,z,n,txt,c,cls);};
// planta de hoje (nomes simples)
[['Garagem',760,1580],['Sala de estar',1150,1500],['Dormitório',850,1320],['Banheiro',850,1110],['Circulação',1010,1215],['Escada',1170,1190],['Cozinha',850,930],['Sala de jantar',1130,930],['Varanda',940,720],['Lavanderia',1230,760]].forEach(([n,px,py])=>lp(21.5,27.8,px,py,.1,'',n,'#fff','sm'));
lab(14.5,19,7,38,3.6,'','Laje já existente nos fundos','#85DFA3','tag');
lab(9.5,19,7,0,.2,'','14,00 m de frente','#DEC28D','dim');lab(10.5,19,14,20,.2,'','40,00 m de fundo','#DEC28D','dim');
lab(12.5,19,11,5.2,0,'','recuo frontal 5 m','#85DFA3','sm');
// térreo
lp(61.5,70,855,920,1.2,'1','Cozinha de 4,00 m','#E8B923');lp(65,71.5,855,1200,1.2,'2','Despensa nova','#B77CFF');lp(67.5,74,855,1337,1.4,'3','Dormitório · +0,50 m à frente','#E8B923');lp(65,71.5,855,1107,1.2,'','Banheiro 1,30 m','#fff','sm');
lab(73,80,9,38,1.6,'4','Nova área gourmet · 14 × 4 m','#E8B923');lab(75,80,3.3,38,3.0,'5','Banheiro e depósito','#B77CFF');lab(79,86,.9,38,.3,'6','Escada do subsolo · academia','#B77CFF');lab(77.5,86,12,30.7,.3,'7','Piscina · 4,50 × 3,00 m','#4DA3FF');
// 1º pavimento
lp(90,98,665,760,Z(),'1','Suíte nova · ampliação','#1FB5A5');lp(100,106,905,598,Z(),'2','Sacada (como está)','#B77CFF');lp(99,106,1010,880,Z(),'3','Corredor','#4DA3FF');
lp(90,98,850,990,Z(),'4','Closet e banheiro da suíte','#FF9F43');lp(91,99,850,1320,Z(),'5','Escritório','#3ED67A');lp(91,99,650,1585,Z(),'6','Sala + sacada · vidro','#9a9a9a');lp(102,106,1355,700,Z(),'7','Banheiros dos quartos','#35E07A');
function Z(){return 3.9;}

/* ---------- legendas ---------- */
const CH=[[0,'Abertura'],[7,'O terreno'],[19,'A planta de hoje'],[36,'A casa como está'],[54,'Térreo · o que muda'],[80,'1º pavimento · o que muda'],[104,'O resultado']];
const CAP=[
 [0,7,'','',''],
 [7,19,'O terreno','14 m de frente por 40 m de fundo','Nos fundos já existe uma laje pronta. Ela vai ser aproveitada.'],
 [19,28,'A planta de hoje','Assim o projeto está desenhado','Os ambientes do térreo, como na planta original.'],
 [28,36,'A planta ganha volume','Da planta para a casa','As paredes sobem sobre o desenho.'],
 [36,54,'A casa como está','Os dois pavimentos do projeto original','Laje, paredes e cobertura, como estão no projeto hoje.'],
 [54,61,'Térreo · o que muda','Cortamos a casa na altura do térreo','Em vermelho, o que será demolido. Em verde, o que será construído.'],
 [61,64.5,'Cozinha de 4,00 m','A parede dos fundos da cozinha vai 1,00 m para trás','A varanda diminui e a cozinha ganha comprimento.'],
 [64.5,67,'Despensa nova','Entre o banheiro e o dormitório','Despensa de 1,05 m, com porta pela circulação.'],
 [67,71,'Dormitório e banheiro','O dormitório cresce 0,50 m para a frente','Dormitório com 2,50 m e banheiro com 1,30 m de comprimento.'],
 [71,75.5,'Nova área gourmet','Sobre a laje que já existe','Largura toda do lote: mesa para 12 lugares, TV, churrasqueira, banheiro e depósito.'],
 [75.5,78.5,'Piscina','4,50 × 3,00 m, junto ao muro direito','A 3,00 m da área gourmet e a 6,50 m dos fundos da casa.'],
 [78.5,86,'Subsolo','Escada para uma possível academia','Estudo inicial. A profundidade e a estrutura ainda serão definidas.'],
 [86,89,'1º pavimento · o que muda','Agora subimos para o 1º pavimento','Os dois quartos e a sacada dos fundos ficam como estão.'],
 [89,93,'Da suíte à sala','Closet, banheiro da suíte, escritório, lavabo e sala','Os ambientes da coluna da esquerda se reorganizam, da suíte até a sala da frente.'],
 [93,98,'Suíte nova','A laje cresce para a esquerda','A sala íntima vira suíte e ganha 2,56 m na ampliação. Os dois quartos continuam do mesmo tamanho.'],
 [98,104,'Banheiros e sala de vidro','Um banheiro de 1,20 m em cada quarto','A sala da frente e a sacada viram um só ambiente, com o contorno em vidro de piso a teto.'],
 [104,112,'O resultado','1º pavimento com as modificações','Cada cor é um ambiente do andar de cima, na nova distribuição.'],
 [112,122,'O resultado','Projeto com as modificações','Em verde, o que foi construído. Use «Explorar em 3D» para girar a maquete e comparar o original com as modificações.']
];

/* ---------- UI ---------- */
let t=0,playing=true,last=performance.now();
const CL=['O terreno','Planta de hoje','Casa como está','Térreo: o que muda','1º Pav.: o que muda','Resultado'];
const chips=$('#chips');
CL.forEach((n,i)=>{const d=document.createElement('button');d.innerHTML='<u></u><b>'+(i+1)+'</b><span>'+n+'</span>';d.title=n;d.onclick=()=>{setMode('anim');seek(CH[i+1][0]);playing=true;};chips.appendChild(d);});
const ch=$('#chn'),ct=$('#cht'),cs=$('#chs'),cp=$('#chp');
let capKey='';
function seek(x){t=clamp(x,0,DUR-.01);dAz=dEl=0;zMul=1;}
$('#play').onclick=()=>{if(t>=DUR-.05){seek(0);playing=true;}else playing=!playing;};
const prevCh=()=>{let i=CH.findIndex(c=>c[0]>t-1.5)-1;seek(CH[Math.max(0,i)][0]);};
const nextCh=()=>{const c=CH.find(c=>c[0]>t+.1);seek(c?c[0]:DUR-1);};
let mode='anim';
function setMode(mm){const was=mode;mode=mm;document.body.classList.toggle('m3d',mm==='3d');
  document.querySelectorAll('#modes button').forEach(b=>b.classList.toggle('on',b.dataset.mode===mm));
  if(window.__plan){if(mm==='plan')window.__plan.open();else window.__plan.close();}
  if(mm==='3d'&&was!=='3d'){playing=false;seek(DUR-5);document.querySelectorAll('#v3 button').forEach(b=>b.classList.toggle('on',b.dataset.v==='novo'));}
  if(mm==='anim'&&was==='3d'){playing=true;}}
document.querySelectorAll('#modes button').forEach(b=>b.onclick=()=>setMode(b.dataset.mode));
document.querySelectorAll('#v3 button').forEach(b=>b.onclick=()=>{seek(b.dataset.v==='orig'?53.5:DUR-3);playing=false;document.querySelectorAll('#v3 button').forEach(x=>x.classList.toggle('on',x===b));});
addEventListener('keydown',e=>{if(e.code==='Space'&&mode==='anim'){e.preventDefault();$('#play').click();}if(e.code==='ArrowRight'&&mode==='anim')nextCh();if(e.code==='ArrowLeft'&&mode==='anim')prevCh();});
let drag=null;cv.addEventListener('pointerdown',e=>{drag={x:e.clientX,y:e.clientY,a:dAz,e:dEl};cv.setPointerCapture(e.pointerId);});
cv.addEventListener('pointermove',e=>{if(!drag)return;dAz=drag.a-(e.clientX-drag.x)*.4;dEl=drag.e+(e.clientY-drag.y)*.3;});
cv.addEventListener('pointerup',()=>{drag=null;});
cv.addEventListener('wheel',e=>{e.preventDefault();zMul=clamp(zMul*(1+Math.sign(e.deltaY)*.08),.4,1.8);},{passive:false});
function size(){const w=innerWidth,h=innerHeight;renderer.setSize(w,h,false);}
addEventListener('resize',size);size();
const q=new URLSearchParams(location.search);if(q.has('t')){t=+q.get('t');playing=false;}
if(q.has('ui')&&q.get('ui')==='0')document.body.classList.add('noui');
window.__setT=x=>{t=x;};

/* ---------- laço ---------- */
const v3=new THREE.Vector3();
function frame(now){
  const dt=(now-last)/1000;last=now;if(playing){t+=dt;if(t>=DUR){t=DUR-.01;playing=false;}}
  A.forEach(f=>f(t));place(t);renderer.render(scene,cam);
  // rótulos
  const w=cv.clientWidth,h=cv.clientHeight;
  labs.forEach(l=>{const on=t>=l.t0&&t<=l.t1;const a=on?clamp(Math.min(t-l.t0,l.t1-t)/.8):0;if(a<=0){l.el.style.opacity=0;return;}
   v3.copy(l.p).project(cam);l.el.style.opacity=a;l.el.style.transform=`translate(${(v3.x*.5+.5)*w}px,${(-v3.y*.5+.5)*h}px) translate(-50%,-50%)`;});
  // legenda do capítulo
  let ci=0;CH.forEach((c,i)=>{if(t>=c[0])ci=i;});
  const cap=CAP.find(c=>t>=c[0]&&t<c[1])||CAP[CAP.length-1];const key=ci+'|'+cap[1]+cap[3];
  if(key!==capKey){capKey=key;const box=$('#cap');box.classList.remove('in');void box.offsetWidth;ch.textContent=String(ci).padStart(2,'0')+' / '+String(CH.length-1).padStart(2,'0');ct.textContent=cap[3]||'';cs.textContent=cap[4]||'';cp.textContent=cap[2]||'';box.classList.add('in');box.style.display=ci===0?'none':'block';}
  {const lab=playing?'❚❚  Pausar':(t>=DUR-.05?'↺  Rever do início':'▶  Continuar');const pb=$('#play');if(pb.textContent!==lab)pb.textContent=lab;
  [...chips.children].forEach((d,i)=>{const s=CH[i+1][0],en=i+2<CH.length?CH[i+2][0]:DUR,p=clamp((t-s)/(en-s));d.classList.toggle('on',t>=s&&t<en);d.classList.toggle('done',t>=en);d.firstChild.style.width=(p*100)+'%';});}
  const intro=t<8?(t<6.5?1:clamp((8-t)/1.5)):0;$('#intro').style.opacity=intro;$('#intro').style.pointerEvents='none';
  $('#outro').style.opacity=t>112?clamp((t-112)/2):0;
  document.body.dataset.end=t>112?'1':'0';
  requestAnimationFrame(frame);
}
requestAnimationFrame(frame);

/* ---------- plantas (antes / depois) ---------- */
(()=>{const IMG=window.__PL||{};let pav='ter',pm='ab',was=true,prevMode='anim';const pv=$('#plv'),body=$('#pbody');
 function draw(){const ks=pav==='imp'?['depois']:pm==='ab'?['antes','depois']:[pm==='a'?'antes':'depois'];body.innerHTML=ks.map(k=>'<figure><figcaption>'+(pav==='imp'?'Terreno de 14 × 40 m · casa, área gourmet e piscina (cotas reais)':k==='antes'?'Antes · projeto original':'Depois · com as modificações')+'</figcaption><img alt="" src="data:image/jpeg;base64,'+IMG[pav+'_'+k]+'"></figure>').join('');
  document.querySelectorAll('#ptab button').forEach(b=>b.classList.toggle('on',b.dataset.p===pav));document.querySelectorAll('#pmod button').forEach(b=>b.classList.toggle('on',b.dataset.m===pm));}
 const open=()=>{was=playing;playing=false;pv.classList.add('on');draw();};
 const close=()=>{pv.classList.remove('on');if(was&&mode==='anim')playing=true;};
 window.__plan={open,close};
 $('#pclose').onclick=()=>setMode(prevMode);
 document.querySelectorAll('#ptab button').forEach(b=>b.onclick=()=>{pav=b.dataset.p;draw();});
 document.querySelectorAll('#pmod button').forEach(b=>b.onclick=()=>{pm=b.dataset.m;draw();});
 document.querySelectorAll('#modes button').forEach(b=>b.addEventListener('mousedown',()=>{if(mode!=='plan')prevMode=mode;},true));
 addEventListener('keydown',e=>{if(e.code==='Escape'&&mode==='plan')setMode(prevMode);if(e.code==='KeyP'){if(mode!=='plan')prevMode=mode;setMode(mode==='plan'?prevMode:'plan');}});
 if(new URLSearchParams(location.search).has('plantas'))setMode('plan');
})();
