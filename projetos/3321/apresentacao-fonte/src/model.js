import * as THREE from 'three';
import {scene,B,S,M,E,mat,edge,fadeMat,W} from './geo.js';
const TE=.25,TH=.15,H=3.0,Z1=3.2,H2=3.0; // espessuras e alturas
export const G={};            // grupos
const gl=[];                   // vidros
const opt=(extra={})=>({glass:G._g,...extra});
G._g=[];
const add=(name,arr)=>{(G[name]||(G[name]=[])).push(...arr);return G[name];};

/* ---------- terreno ---------- */
export const ground=(()=>{
  const g=new THREE.Group();
  const out=new THREE.Mesh(new THREE.PlaneGeometry(240,240),new THREE.MeshStandardMaterial({color:0x0b0b0b,roughness:1}));
  out.rotation.x=-Math.PI/2;out.position.y=-.02;out.receiveShadow=true;g.add(out);
  const lot=new THREE.Mesh(new THREE.PlaneGeometry(14,40),new THREE.MeshStandardMaterial({color:0x1d221b,roughness:1}));
  lot.rotation.x=-Math.PI/2;lot.position.set(0,-.005,0);lot.receiveShadow=true;g.add(lot);
  const grid=new THREE.GridHelper(120,120,0x6b5a35,0x3a3320);grid.position.y=.002;grid.material.transparent=true;grid.material.opacity=.45;g.add(grid);
  scene.add(g);return {out,lot,grid};
})();

/* ---------- lote: contorno e recuos ---------- */
const goldL=new THREE.MeshBasicMaterial({color:0xDEC28D});
export const lotLine=[];
[[0,0,14,0],[14,0,14,40],[14,40,0,40],[0,40,0,0]].forEach(([a,b,c,d],i)=>{
  const hor=b===d;const k=hor?B(Math.min(a,c),b-.07,Math.max(a,c),b+.07,0,.04,goldL,{edge:null,cast:false}):B(a-.07,Math.min(b,d),a+.07,Math.max(b,d),0,.04,goldL,{edge:null,cast:false});
  k.userData.seg={hor,sx:a-7,sz:20-b,ex:c-7,ez:20-d};lotLine.push(k);});
export const recuo=[];
{const dm=new THREE.MeshBasicMaterial({color:0x85DFA3,transparent:true,opacity:.7});
 const rect=[[1.5,5],[12.5,5],[12.5,40],[1.5,40],[1.5,5]];
 for(let s=0;s<4;s++){const [x0,y0]=rect[s],[x1,y1]=rect[s+1],L=Math.hypot(x1-x0,y1-y0),n=Math.floor(L/.9);
  for(let i=0;i<n;i++){const t0=i/n,t1=(i+.5)/n;const ax=x0+(x1-x0)*t0,ay=y0+(y1-y0)*t0,bx=x0+(x1-x0)*t1,by=y0+(y1-y0)*t1;
   const k=B(Math.min(ax,bx)-.04,Math.min(ay,by)-.04,Math.max(ax,bx)+.04,Math.max(ay,by)+.04,0,.03,dm,{edge:null,cast:false});recuo.push(k);}}}

/* ---------- muros do lote ---------- */
add('muros',[
 ...S(0,0,14,0,.18,0,2,mat.muro,[[4.25,5.5,0,2,false],[11.5,1.0,0,2,false]],opt()),
 ...S(0,0,0,40,.18,0,2,mat.muro,[],opt()),...S(14,0,14,40,.18,0,2,mat.muro,[],opt()),...S(0,40,14,40,.18,0,2,mat.muro,[],opt())]);

/* ---------- laje existente nos fundos ---------- */
add('slab0',[B(0,36,14,40,Z1-.2,Z1,mat.slab),B(.05,36.05,.35,36.35,0,Z1-.2,mat.slab),B(4.6,36.05,4.9,36.35,0,Z1-.2,mat.slab),B(9.3,36.05,9.6,36.35,0,Z1-.2,mat.slab),B(13.65,36.05,13.95,36.35,0,Z1-.2,mat.slab)]);

/* ---------- radier / fundação ---------- */
add('radier',[B(3.5,10.3,12.2,27.7,-.15,.05,M(0x34322e),{edge:edge.dark})]);

/* ---------- conversão da planta da 123 (R03, 90 dpi, 70,8 px/m) para o mundo do modelo ---------- */
export const X=px=>(px-472)/70.8, Y=py=>(2180-py)/70.8;
const vw=(px,p0,p1,th,m,gaps=[],o={},z0=0,h=H)=>S(X(px),Y(Math.max(p0,p1)),X(px),Y(Math.min(p0,p1)),th,z0,h,m,gaps.map(([c,w,a,b,g])=>[Y(c),w,a,b,g]),o);
const hw=(py,p0,p1,th,m,gaps=[],o={},z0=0,h=H)=>S(X(Math.min(p0,p1)),Y(py),X(Math.max(p0,p1)),Y(py),th,z0,h,m,gaps.map(([c,w,a,b,g])=>[X(c),w,a,b,g]),o);
const bx=(p0,q0,p1,q1,z0,z1,m,o)=>B(X(Math.min(p0,p1)),Y(Math.max(q0,q1)),X(Math.max(p0,p1)),Y(Math.min(q0,q1)),z0,z1,m,o);

/* ---------- TÉRREO ---------- */
const T={keep:[],go:[],neu:[]};
const ng=e=>({edge:edge.gold,glass:G._g,...e});
// envoltória que fica
T.keep.push(...hw(1688,966,1306,TE,mat.wall,[[1045,1.26,0,2.24,true],[1215,2.14,1.0,2.0,true]],opt()));
T.keep.push(...vw(966,1397,1688,TE,mat.wall,[],opt()));
T.keep.push(...vw(742,832,1397,TE,mat.wall,[[1110,.6,1.5,2.1,true],[1320,1.5,1.0,2.2,true]],opt()));
T.keep.push(...vw(1306,626,1688,TE,mat.wall,[[780,.6,1.5,2.1,true],[1010,1.5,1.0,2.2,true]],opt()));
T.keep.push(...hw(626,1154,1306,TE,mat.wall,[[1230,1.5,1.0,2.1,true]],opt()));
T.keep.push(...vw(1154,626,832,TH,mat.wall,[],opt()),...hw(832,1154,1306,TH,mat.wall,[[1256,.8,0,2.2]],opt()));
// banheiro, despensa/dormitório que ficam
T.keep.push(...hw(1055,742,966,TH,mat.wall),...vw(966,1055,1171,TH,mat.wall,[[1112,.8]]));
T.keep.push(...vw(966,1171,1243,TH,mat.wall,[[1198,.8]]),...vw(966,1243,1397,TH,mat.wall));
// escada em U (19 degraus, esp. 17,5 / piso 28): lance 1 (1-9) segue em +x, patamar à direita, lance 2 (10-19) volta em -x
const RS=3.2/19,SX0=8.66,SXL=SX0+9*.28;
for(let i=1;i<=9;i++){const x=SX0+(i-1)*.28;T.keep.push(B(x,12.95,x+.28,14.0,0,i*RS,mat.wall,{cast:false}));}
T.keep.push(B(SXL,12.95,11.84,15.0,0,9*RS,mat.wall,{cast:false}));
for(let i=10;i<=19;i++){const x=SXL-(i-9)*.28;T.keep.push(B(x,14.05,x+.28,15.0,0,i*RS,mat.wall,{cast:false}));}
// sai: parede dos fundos da cozinha (varanda), fundo do banheiro e frente do dormitório
T.go.push(...hw(832,742,1154,TE,mat.wall,[[1070,2.45,0,2.1]],opt()));
T.go.push(...hw(1171,742,966,TH,mat.wall));
T.go.push(...hw(1397,742,966,TE,mat.wall));
// entra: cozinha de 4,00 m, banheiro de 1,30 m, despensa de 1,05 m, dormitório de 2,50 m (cresce 0,50 m para a frente)
T.neu.push(...hw(761,742,1154,TH,mat.gold,[[1070,2.45,0,2.1]],ng()),...vw(742,761,832,TE,mat.gold,[],ng()));
T.neu.push(...hw(1158,742,966,TH,mat.gold,[],ng()),...hw(1243,742,966,TH,mat.gold,[],ng()));
T.neu.push(...hw(1431,742,966,TE,mat.gold,[],ng()),...vw(742,1397,1431,TE,mat.gold,[],ng()),...vw(966,1397,1431,TH,mat.gold,[],ng()));
add('T_keep',T.keep);add('T_go',T.go);add('T_new',T.neu);
add('T_glass',[]);
add('garR',[]);add('garN',[]);
add('garFloor',[bx(575,1405,962,1700,0,.03,M(0x59616b),{edge:null,cast:false})]);
// carros na garagem
const carM=fadeMat(0x24272c);
add('cars',[...[X(690),X(870)].flatMap(x=>[B(x-.85,6.5,x+.85,10.3,.25,.95,carM,{edge:null}),B(x-.7,7.4,x+.7,9.4,.95,1.45,carM,{edge:null})])]);
add('cars_m',[]);
// o que some / o que fica de móvel
const kitOld=fadeMat(0xaab2bb);
add('furn_old',[bx(790,775,1040,810,0,.5,kitOld,{edge:edge.dark})]);   // cadeira suspensa / banco da varanda
const fm=fadeMat(0xc9d1d9),fm2=fadeMat(0x7d8896);
add('furn_T',[bx(1180,940,1260,1075,0,.75,fm2,{edge:edge.dark}),bx(1010,1290,1090,1400,0,.5,fm,{edge:edge.dark}),bx(1180,1450,1250,1560,0,.5,fm,{edge:edge.dark}),bx(1170,640,1250,820,0,.9,fm,{edge:edge.dark})]);
const isl=fadeMat(0x35E07A,1,{emissive:0x0c4a22});
add('furn_k',[bx(750,790,790,1045,0,.9,isl,{edge:edge.gold}),bx(840,880,900,1000,0,.9,isl,{edge:edge.gold}),bx(750,1075,930,1100,0,.4,isl,{edge:edge.gold}),bx(750,1263,780,1420,0,.9,isl,{edge:edge.gold})]);
/* ---------- ÁREA GOURMET (nova) ---------- */
const gW=[];
gW.push(...S(2.3,36,4.3,36,TH,0,H,mat.gold,[],{edge:edge.gold}));
gW.push(...S(2.3,36,2.3,40,TH,0,H,mat.gold,[[37.0,.8],[39.0,.8]],{edge:edge.gold}));
gW.push(...S(4.3,36,4.3,40,TH,0,H,mat.gold,[],{edge:edge.gold}));
gW.push(...S(2.3,38,4.3,38,TH,0,H,mat.gold,[],{edge:edge.gold}));
add('G_walls',gW);
// muros laterais elevados até a laje
add('G_muros',[B(-.09,36,.09,40,2,Z1-.2,mat.muro),B(13.91,36,14.09,40,2,Z1-.2,mat.muro),B(0,39.91,14,40.09,2,Z1-.2,mat.muro)]);
add('G_floor',[B(0,36,14,40,0,.04,M(0x8a8478),{edge:null,cast:false})]);
const woodF=fadeMat(0x9a6b3c,1),chair=fadeMat(0x3a3a3a,1),tvM=fadeMat(0x111111,1),bbq=fadeMat(0x35E07A,1,{emissive:0x0c4a22});
const gf=[B(5.5,37.5,9.7,38.6,.0,.78,woodF,{edge:edge.dark}),B(4.34,37.2,4.42,38.8,1.0,2.0,tvM,{edge:null})];
for(let i=0;i<6;i++){const x=5.55+i*.7;gf.push(B(x,36.95,x+.45,37.4,0,.5,chair,{edge:null}),B(x,38.7,x+.45,39.15,0,.5,chair,{edge:null}));}
gf.push(B(13.1,36.4,14,40,0,.92,bbq,{edge:edge.gold}),B(10.9,39.3,14,40,0,.92,bbq,{edge:edge.gold}),B(13.3,39.2,14,40,.92,3.0,bbq,{edge:edge.gold}),B(10.9,39.7,13.2,40,1.5,2.2,bbq,{edge:edge.gold}));
add('G_furn',gf);
// piscina 4,50 x 3,00 m (6,50 m da casa, 3,00 m da área gourmet, 0,50 m do muro direito)
const dk=fadeMat(0xb9b2a3,1),cp=fadeMat(0xf0ede6,1),wt=fadeMat(0x3fa9d8,.92,{emissive:0x0b3a52,roughness:.15});
add('pool',[B(10,28,14,33.5,0,.04,dk,{edge:null,cast:false}),B(10.4,28.4,13.6,28.5,0,.1,cp,{edge:null}),B(10.4,33.0,13.6,33.1,0,.1,cp,{edge:null}),B(10.4,28.5,10.5,33.0,0,.1,cp,{edge:null}),B(13.5,28.5,13.6,33.0,0,.1,cp,{edge:null}),B(10.5,28.5,13.5,33.0,.01,.07,wt,{edge:null,cast:false})]);
// escada do subsolo + raio-x do subsolo
const sub=new THREE.MeshBasicMaterial({color:0xDEC28D,transparent:true,opacity:.14,depthWrite:false,depthTest:false});sub.userData.max=.14;
export const subBox=(()=>{const [ax,az]=W(0,31),[bx,bz]=W(7.7,40);const m=new THREE.Mesh(new THREE.BoxGeometry(7.7,3.2,9),sub);m.position.set((ax+bx)/2,-1.6,(az+bz)/2);m.renderOrder=20;
 m.add(new THREE.LineSegments(new THREE.EdgesGeometry(m.geometry),new THREE.LineBasicMaterial({color:0xDEC28D,transparent:true,opacity:.9,depthTest:false})));m.children[0].renderOrder=21;m.visible=false;scene.add(m);return m;})();
const stM=fadeMat(0x35E07A,1,{emissive:0x0c4a22});
const st=[B(.25,36.3,1.55,39.8,.0,.05,fadeMat(0x050505),{edge:null})];
for(let i=0;i<9;i++)st.push(B(.25,36.4+i*.36,1.55,36.4+i*.36+.34,-.02-i*.0,.02,stM,{edge:edge.gold,cast:false}));
add('G_stair',st);
const gym=fadeMat(0x35E07A,.9,{emissive:0x0c4a22});
add('G_gym',[B(1.0,33,2.6,34.2,-3.1,-2.5,gym),B(3.2,33.5,4.6,34.1,-3.1,-2.2,gym),B(5.4,32,6.8,35,-3.1,-2.9,gym),B(1.0,37,2.4,38.4,-3.1,-2.6,gym)]);

/* ---------- 1º PAVIMENTO (base R03) ---------- */
const U={keep:[],go:[],neu:[]},z=Z1,h=H2;
const uo=(e={})=>({glass:G._g,...e});
const ne=e=>({edge:edge.gold,glass:G._g,glassMat:mat.glassG,...e});
const uvw=(px,p0,p1,th,m,gaps,o)=>vw(px,p0,p1,th,m,gaps,o,z,h), uhw=(py,p0,p1,th,m,gaps,o)=>hw(py,p0,p1,th,m,gaps,o,z,h);
// lajes existentes
add('U_slab',[bx(740,565,1075,1690,Z1-.2,Z1,mat.slab),bx(1075,565,1312,1116,Z1-.2,Z1,mat.slab),bx(570,1402,1075,1768,Z1-.2,Z1,mat.slab)]);
// existentes que ficam
U.keep.push(...uhw(565,1069,1312,TE,mat.wall,[[1190,1.5,1.0,2.1,true]],uo()));
U.keep.push(...uhw(634,740,1063,TH,mat.wall,[[905,4.3,0,2.1,true]],uo()));
U.keep.push(...uvw(1069,565,826,TH,mat.wall,[[770,.8,0,2.1]],uo()),...uvw(1069,838,1116,TH,mat.wall,[[880,.8,0,2.1]],uo()));
U.keep.push(...uhw(832,1069,1312,TH,mat.wall),...uhw(1112,1069,1312,TE,mat.wall));
U.keep.push(...uvw(1312,565,1116,TE,mat.wall,[[788,.8,0,2.1],[875,.8,0,2.1]],uo()),...uvw(1308,1116,1690,TE,mat.wall));
U.keep.push(...uhw(882,746,955,TH,mat.wall,[[828,.8,0,2.1]]),...uhw(1115,746,955,TH,mat.wall,[[810,.8,0,2.1]]),...uhw(1228,746,955,TH,mat.wall),...uhw(1396,746,1075,TH,mat.wall,[[1038,.8,0,2.1]]));
U.keep.push(...uvw(959,1117,1228,TH,mat.wall,[[1172,.8,0,2.1]]),...uvw(959,1228,1396,TH,mat.wall,[[1335,.8,0,2.1]]));
U.keep.push(...uvw(740,882,1396,TE,mat.wall,[[940,1.5,1.0,2.2,true],[1170,.6,1.5,2.1,true],[1320,.6,1.5,2.1,true]],uo()));
U.keep.push(...uvw(1069,1396,1690,TE,mat.wall));
// guarda-corpo do vazio (pé-direito duplo) e do trecho do vazio da escada
U.keep.push(...uvw(1075,1262,1690,.06,mat.glass,[],{edge:null,cast:false}).map(k=>{k.scale.y=1;return k;}));
// demolir
const goExt=[...uvw(740,634,882,TE,mat.wall,[[755,2.5,1.0,2.2,true]],uo())];
const goCol=[...uhw(988,746,955,TH,mat.wall),...uvw(964,882,986,TH,mat.wall,[[935,.8,0,2.1]])];
const goDemi=[];
const goSala=[...uvw(740,1402,1690,TE,mat.wall),...uhw(1688,740,1075,TE,mat.wall,[[840,2.0,0,2.1,true]],uo())];
add('U_goExt',goExt);add('U_goCol',goCol);add('U_goDemi',goDemi);add('U_goSala',goSala);
add('U_keep',U.keep);
// novos
add('U_slabQ',[bx(565,626,746,882,Z1-.2,Z1,mat.gold,{edge:edge.gold})]);
add('U_newQ',[...uvw(571,626,882,TE,mat.gold,[[755,2.5,1.0,2.2,true]],ne()),...uhw(632,565,746,TE,mat.gold,[],ne()),...uhw(882,565,746,TE,mat.gold,[],ne()),...uvw(961,626,882,TH,mat.gold,[[823,.8,0,2.1]],ne())]);
add('U_newCol',[...uvw(959,888,1117,TH,mat.gold,[],ne()),...uhw(1489,740,884,TH,mat.gold,[],ne()),...uvw(884,1402,1489,TH,mat.gold,[[1453,.8,0,2.1]],ne()),...uvw(740,1402,1495,TE,mat.gold,[],ne())]);
add('U_slabS',[bx(1312,565,1405,1116,Z1-.2,Z1,mat.gold,{edge:edge.gold})]);
add('U_newRear',[...uvw(1405,565,1116,TE,mat.gold,[[640,1.0,1.5,2.1,true],[1010,1.0,1.5,2.1,true]],ne()),...uhw(565,1312,1405,TE,mat.gold,[],ne()),...uhw(832,1312,1405,TH,mat.gold,[],ne()),...uhw(1116,1312,1405,TE,mat.gold,[],ne())]);
add('U_rail',[]);
// vidro de piso a teto: contorno da sala + sacada (esquerda, frente, lado de cima e retorno)
const gl2={edge:edge.gold,cast:false};
add('U_salaGl',[...uvw(571,1402,1768,.08,mat.glassG,[],gl2),...uhw(1768,571,1075,.08,mat.glassG,[],gl2),...uhw(1402,571,746,.08,mat.glassG,[],gl2),...uvw(1075,1694,1768,.08,mat.glassG,[],gl2)]);
// cobertura
add('roof',[bx(740,565,1312,1690,Z1+H2+.1,Z1+H2+.3,mat.roof),bx(1330,1130,1400,1200,Z1+H2+.3,Z1+H2+1.5,fadeMat(0x4a6fa5),{edge:edge.dark})]);
add('roofN',[bx(565,626,746,882,Z1+H2+.1,Z1+H2+.3,mat.gold,{edge:edge.gold}),bx(1312,565,1405,1116,Z1+H2+.1,Z1+H2+.3,mat.gold,{edge:edge.gold})]);
// mobiliário 1º pavimento
const bed=fadeMat(0xc9d1d9),bedN=fadeMat(0x35E07A,1,{emissive:0x0c4a22});
add('furn_U',[bx(1130,610,1250,740,Z1,Z1+.55,bed,{edge:edge.dark}),bx(1110,930,1230,1060,Z1,Z1+.55,bed,{edge:edge.dark}),bx(640,690,750,820,Z1,Z1+.55,bedN,{edge:edge.gold}),bx(590,1470,780,1620,Z1,Z1+.7,bedN,{edge:edge.gold}),bx(760,1260,880,1290,Z1,Z1+.75,bedN,{edge:edge.gold})]);

/* ---------- pisos coloridos (planta nova) ---------- */
const tileMat={};const TC={teal:0x1FB5A5,blue:0x4DA3FF,orange:0xFF9F43,pink:0xFF6FB5,green:0xA3B18A,brown:0xB5835A,gray:0x9a9a9a,red:0xFF5A5A,vio:0x35E07A,gold:0x35E07A};
export function tile(name,x0,y0,x1,y1,zz,c){const m=fadeMat(TC[c],.62,{roughness:.7,depthWrite:false});const k=B(x0+.05,y0+.05,x1-.05,y1-.05,zz,zz+.02,m,{edge:null,cast:false});k.userData.tile=name;add(name,[k]);return k;}
const tp=(name,a,b,c,d,zz,col)=>tile(name,X(a),Y(Math.max(b,d)),X(c),Y(Math.min(b,d)),zz,col);
tp('t_cozinha1',750,767,960,1049,.04,'gold');
tp('t_despensa',750,1163,960,1237,.04,'vio');
tp('t_cozinha2',750,1248,960,1425,.04,'gold');tp('t_garagem',750,1061,960,1153,.04,'gold');
tile('t_gourmet',4.3,36,14,40,.05,'gold');tile('t_banheiroG',2.3,36,4.3,38,.05,'vio');tile('t_depositoG',2.3,38,4.3,40,.05,'vio');tile('t_escada',0,36,1.6,40,.05,'vio');
tp('u_quarto',578,638,955,876,Z1+.01,'teal');tp('u_closet',746,888,953,1105,Z1+.01,'orange');tp('u_banho',746,1127,953,1224,Z1+.01,'pink');
tp('u_escrit',746,1237,953,1392,Z1+.01,'green');tp('u_banhoS',746,1402,884,1489,Z1+.01,'brown');tp('u_sala',570,1402,1070,1768,Z1+.01,'gray');
tp('u_livre',1322,570,1400,830,Z1+.01,'vio');tp('u_sacada',1322,838,1400,1110,Z1+.01,'vio');tp('u_corredor',967,640,1063,1100,Z1+.01,'blue');
