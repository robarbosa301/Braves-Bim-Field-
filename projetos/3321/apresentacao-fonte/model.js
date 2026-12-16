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

/* ---------- TÉRREO antes ---------- */
const T={keep:[],go:[],neu:[]};
// envoltória
T.keep.push(...S(3.8,10.6,11.9,10.6,TE,0,H,mat.wall,[[5.4,1,0,2.1],[7.9,1.4,.9,2.2,true],[9.6,1.2,0,2.2,true]],opt()));
T.keep.push(...S(3.8,10.6,3.8,27.4,TE,0,H,mat.wall,[[12.6,1.6,.9,2.2,true],[16.4,1.4,.9,2.2,true],[19.0,.6,1.5,2.2,true]],opt()));
T.keep.push(...S(11.9,10.6,11.9,27.4,TE,0,H,mat.wall,[[12.5,1.6,.9,2.2,true],[21.5,1.6,.9,2.2,true],[24.6,1.0,1.2,2.2,true]],opt()));
T.keep.push(...S(3.8,27.4,11.9,27.4,TE,0,H,mat.wall,[[5.6,1.8,0,2.2,true],[10.8,.9,0,2.1]],opt()));
// interiores que permanecem
T.keep.push(...S(3.8,14.9,7.0,14.9,TH,0,H,mat.wall));
T.keep.push(...S(7.0,14.9,7.0,19.9,TH,0,H,mat.wall,[[16.3,.9],[19.1,.8]]));
T.keep.push(...S(3.8,18.2,7.0,18.2,TH,0,H,mat.wall));
T.keep.push(...S(3.8,19.9,7.0,19.9,TH,0,H,mat.wall));
T.keep.push(...S(7.2,19.9,7.2,23.2,TH,0,H,mat.wall,[[21.5,1.3]]));
T.keep.push(...S(8.2,23.2,11.9,23.2,TH,0,H,mat.wall,[[10.8,.9]]));
T.keep.push(...S(9.8,23.2,9.8,27.4,TH,0,H,mat.wall,[[24.4,.8]]));
T.keep.push(...S(9.8,25.7,11.9,25.7,TH,0,H,mat.wall,[[10.8,.8]]));
// escada em U (19 degraus, esp. 17,5 / piso 28): lance 1 (1-9) segue em +x, patamar à direita, lance 2 (10-19) volta em -x
const RS=3.2/19,SX0=8.45,SXL=SX0+9*.28;
for(let i=1;i<=9;i++){const x=SX0+(i-1)*.28;T.keep.push(B(x,16.7,x+.28,17.8,0,i*RS,mat.wall,{cast:false}));}
T.keep.push(B(SXL,16.7,11.9,18.95,0,9*RS,mat.wall,{cast:false}));
for(let i=10;i<=19;i++){const x=SXL-(i-9)*.28;T.keep.push(B(x,17.85,x+.28,18.95,0,i*RS,mat.wall,{cast:false}));}
// removidos na planta nova (cozinha/despensa/gourmet antiga)
T.go.push(...S(5.0,19.9,5.0,23.2,TH,0,H,mat.wall,[[21.2,.8]]));
T.go.push(...S(3.8,23.2,8.2,23.2,TH,0,H,mat.wall,[[4.4,.8],[6.4,1.0]]));
// novos na planta nova
T.neu.push(...S(8.2,23.2,8.2,27.4,TH,0,H,mat.gold,[[24.6,.8]],{edge:edge.gold}));
add('T_keep',T.keep);add('T_go',T.go);add('T_new',T.neu);
add('T_glass',[]); 
// garagem (carport): cobertura + pilares
add('garR',[B(1.9,5.2,7.0,10.6,Z1-.2,Z1,mat.slab),B(1.9,5.2,2.1,5.4,0,Z1-.2,mat.slab),B(6.8,5.2,7.0,5.4,0,Z1-.2,mat.slab),B(1.9,10.4,2.1,10.6,0,Z1-.2,mat.slab)]);
add('garN',[B(1.5,5.2,1.9,10.6,Z1-.2,Z1,mat.gold,{edge:edge.gold}),B(1.5,5.2,1.7,5.4,0,Z1-.2,mat.gold,{edge:edge.gold}),B(1.5,10.4,1.7,10.6,0,Z1-.2,mat.gold,{edge:edge.gold})]);
add('garFloor',[B(1.5,5.2,7.0,10.6,0,.03,M(0x59616b),{edge:null,cast:false})]);
// carros
const carM=fadeMat(0x24272c);
add('cars',[...[3.3,5.8].flatMap(x=>[B(x-.85,6.0,x+.85,9.7,.25,.95,carM,{edge:null}),B(x-.7,6.9,x+.7,8.8,.95,1.45,carM,{edge:null})])]);
add('cars_m',[]);
// bancada da cozinha antiga e área gourmet antiga (somem)
const kitOld=fadeMat(0xaab2bb);
add('furn_old',[B(5.2,19.95,7.1,20.6,0,.9,kitOld,{edge:edge.dark}),B(4.0,24.0,9.4,24.7,0,.9,kitOld,{edge:edge.dark}),B(4.2,26.4,6.4,27.3,0,.9,kitOld,{edge:edge.dark})]);
// mobiliário que fica
const fm=fadeMat(0xc9d1d9),fm2=fadeMat(0x7d8896);
add('furn_T',[B(7.4,10.9,10.8,11.9,0,.7,fm,{edge:edge.dark}),B(8.0,12.6,10.2,13.9,0,.45,fm2,{edge:edge.dark}),B(4.2,15.4,6.5,17.6,0,.5,fm,{edge:edge.dark}),B(8.0,20.5,10.8,21.7,.0,.75,fm2,{edge:edge.dark}),B(10.1,23.8,11.8,24.9,0,.9,fm,{edge:edge.dark})]);
// ilha da cozinha única
const isl=fadeMat(0x35E07A,1,{emissive:0x0c4a22});
add('furn_k',[B(4.6,21.4,6.6,22.4,0,.9,isl,{edge:edge.gold}),B(4.0,19.95,7.1,20.5,0,.9,isl,{edge:edge.gold}),B(4.0,25.2,8.0,25.9,0,.9,isl,{edge:edge.gold}),B(8.35,23.4,9.7,23.6,0,2.0,isl,{edge:edge.gold}),B(8.35,27.2,9.7,27.35,0,2.0,isl,{edge:edge.gold})]);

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

/* ---------- 1º PAVIMENTO ---------- */
const U={keep:[],go:[],neu:[]},z=Z1,h=H2;
const uo=(e={})=>({glass:G._g,...e});
// lajes
add('U_slab',[B(3.8,10.6,7.7,27.4,Z1-.2,Z1,mat.slab),B(7.7,15.5,8.35,27.4,Z1-.2,Z1,mat.slab),B(8.35,18.95,11.9,27.4,Z1-.2,Z1,mat.slab)]);
add('U_slabQ',[B(1.5,18.5,3.8,25,Z1-.2,Z1,mat.gold,{edge:edge.gold})]);add('U_slabS',[B(1.5,25,11.9,27.0,Z1-.2,Z1,mat.gold,{edge:edge.gold})]);
// guarda-corpo do vazio sobre a sala de estar
U.keep.push(...S(8.35,15.5,8.35,18.95,.06,z,1.1,mat.glass,[],{edge:null,cast:false}),...S(8.35,18.95,11.9,18.95,.06,z,1.1,mat.glass,[],{edge:null,cast:false}));
// fachada e laterais
U.keep.push(...S(7.7,10.6,11.9,10.6,TE,z,h,mat.wall,[[10.1,1.8,1.0,2.3,true]],uo()));
U.keep.push(...S(3.8,13.6,3.8,20.0,TE,z,h,mat.wall,[[15.9,.7,1.6,2.3,true],[17.7,.7,1.6,2.3,true],[19.2,.9]],uo()));
U.keep.push(...S(3.8,20,3.8,25,TH,z,h,mat.wall));
U.keep.push(...S(11.9,10.6,11.9,25,TE,z,h,mat.wall,[[13,1.4,1.0,2.3,true],[22.5,1.6,1.0,2.3,true]],uo()));
U.keep.push(...S(3.8,20,6.5,20,TH,z,h,mat.wall));
U.keep.push(...S(6.5,20,7.7,20,TH,z,h,mat.wall));
U.keep.push(...S(8.1,20,11.9,20,TH,z,h,mat.wall,[[9.0,.9]]));
U.keep.push(...S(6.5,20,6.5,25,TH,z,h,mat.wall,[[21.2,.9]]));
U.keep.push(...S(8.1,20,8.1,25,TH,z,h,mat.wall,[[21.2,.9]]));
U.keep.push(...S(7.7,10.6,7.7,20,TH,z,h,mat.wall,[[12.1,.9],[14.3,.9],[16.5,.9],[18.7,.9]]));
// antes (somem)
const goExt=[...S(3.8,25,11.9,25,TE,z,h,mat.wall,[[4.9,1.4,1.0,2.3,true],[7.3,.7,1.6,2.3,true],[10.0,1.6,1.0,2.3,true]],uo())];
const goCol=[...S(3.8,10.6,7.7,10.6,TE,z,h,mat.wall,[[5.7,2.2,1.0,2.3,true]],uo()),...S(3.8,10.6,3.8,13.6,TE,z,h,mat.wall,[[12.2,1.4,1.0,2.3,true]],uo()),...S(3.8,14.0,7.7,14.0,TH,z,h,mat.wall),...S(3.8,15.9,7.7,15.9,TH,z,h,mat.wall),...S(3.8,17.5,7.7,17.5,TH,z,h,mat.wall)];
const goDemi=[...S(6.5,22.6,8.1,22.6,TH,z,h,mat.wall,[[7.3,.7]])];
const goSala=[...S(9.7,15.5,9.7,20,TH,z,h,mat.wall,[[17.8,.9]]),...S(9.7,15.5,11.9,15.5,TH,z,h,mat.wall)];
add('U_goExt',goExt);add('U_goCol',goCol);add('U_goDemi',goDemi);add('U_goSala',goSala);
// novos (dourados)
const ne=e=>({edge:edge.gold,glass:G._g,glassMat:mat.glassG,...e});
add('U_newQ',[...S(1.5,18.5,1.5,25,TE,z,h,mat.gold,[[22.4,1.4,1.0,2.3,true]],ne()),...S(1.5,18.5,3.8,18.5,TH,z,h,mat.gold,[],ne())]);
add('U_newRear',[...S(1.5,25,11.9,25,TE,z,h,mat.gold,[[2.65,1.4,0,2.3,true],[5.2,1.8,0,2.3,true],[7.3,1.35,0,2.3,true],[10.0,2.5,0,2.3,true]],ne())]);
add('U_newCol',[...S(3.8,13.6,7.7,13.6,TH,z,h,mat.gold,[],ne()),...S(3.8,15.0,7.7,15.0,TH,z,h,mat.gold,[],ne()),...S(3.8,16.9,7.7,16.9,TH,z,h,mat.gold,[],ne()),...S(3.8,18.5,7.7,18.5,TH,z,h,mat.gold,[[5.0,.8]],ne())]);
add('U_rail',[...S(1.5,25,1.5,27,.06,z,1.1,mat.glassG,[],{edge:null,cast:false}),...S(1.5,27,11.9,27,.06,z,1.1,mat.glassG,[],{edge:null,cast:false}),...S(11.9,25,11.9,27,.06,z,1.1,mat.glassG,[],{edge:null,cast:false})]);
add('U_salaGl',[...S(3.8,10.6,7.7,10.6,.08,z,h,mat.glassG,[],{edge:edge.gold,cast:false}),...S(3.8,10.6,3.8,13.6,.08,z,h,mat.glassG,[],{edge:edge.gold,cast:false})]);
add('U_keep',U.keep);
// cobertura
add('roof',[B(3.4,10.2,12.3,25.4,Z1+H2+.1,Z1+H2+.3,mat.roof),B(10.2,19.3,11.7,20.8,Z1+H2+.3,Z1+H2+1.5,fadeMat(0x4a6fa5),{edge:edge.dark})]);
add('roofN',[B(1.3,18.3,3.4,27.2,Z1+H2+.1,Z1+H2+.3,mat.gold,{edge:edge.gold})]);
// mobiliário 1º pav
const bed=fadeMat(0xc9d1d9),bedN=fadeMat(0x35E07A,1,{emissive:0x0c4a22});
add('furn_U',[B(9.3,21.6,11.3,23.6,Z1,Z1+.55,bed,{edge:edge.dark}),B(4.4,21.4,6.4,23.6,Z1,Z1+.55,bed,{edge:edge.dark}),B(1.85,21.7,3.45,23.9,Z1,Z1+.55,bedN,{edge:edge.gold}),B(4.1,10.9,7.4,11.9,Z1,Z1+.7,bedN,{edge:edge.gold}),B(4.0,15.3,6.0,15.9,Z1,Z1+.75,bedN,{edge:edge.gold})]);

/* ---------- pisos coloridos (planta nova) ---------- */
const tileMat={};const TC={teal:0x1FB5A5,blue:0x4DA3FF,orange:0xFF9F43,pink:0xFF6FB5,green:0xA3B18A,brown:0xB5835A,gray:0x9a9a9a,red:0xFF5A5A,vio:0x35E07A,gold:0x35E07A};
export function tile(name,x0,y0,x1,y1,zz,c){const m=fadeMat(TC[c],.62,{roughness:.7,depthWrite:false});const k=B(x0+.05,y0+.05,x1-.05,y1-.05,zz,zz+.02,m,{edge:null,cast:false});k.userData.tile=name;add(name,[k]);return k;}
tile('t_cozinha1',3.8,19.9,7.2,23.2,.04,'gold');tile('t_cozinha2',3.8,23.2,8.2,27.4,.04,'gold');
tile('t_despensa',8.2,23.2,9.8,27.4,.04,'vio');tile('t_garagem',1.5,5.2,1.9,10.6,.04,'gold');
tile('t_gourmet',4.3,36,14,40,.05,'gold');tile('t_banheiroG',2.3,36,4.3,38,.05,'vio');tile('t_depositoG',2.3,38,4.3,40,.05,'vio');tile('t_escada',0,36,1.6,40,.05,'vio');
tile('u_quarto',1.5,18.5,3.8,25,Z1+.01,'teal');tile('u_corredor',6.5,20,8.1,25,Z1+.01,'blue');tile('u_closet',3.8,18.5,7.7,20,Z1+.01,'orange');tile('u_banho',3.8,16.9,7.7,18.5,Z1+.01,'pink');
tile('u_escrit',3.8,15,7.7,16.9,Z1+.01,'green');tile('u_banhoS',3.8,13.6,7.7,15,Z1+.01,'brown');tile('u_sala',3.8,10.6,7.7,13.6,Z1+.01,'gray');tile('u_livre',9.7,15.5,11.9,20,Z1+.01,'red');tile('u_sacada',1.5,25,11.9,27,Z1+.01,'vio');
