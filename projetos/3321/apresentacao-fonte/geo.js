import * as THREE from 'three';
export const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
export const ease=x=>x*x*x*(x*(x*6-15)+10);
export const lerp=(a,b,t)=>a+(b-a)*t;
export const W=(x,y)=>[x-7,20-y];            // planta (x 0..14, y 0..40 da rua p/ fundos) -> mundo
export const scene=new THREE.Scene();
export const clip=new THREE.Plane(new THREE.Vector3(0,-1,0),100); // mantém y<=h
const planes=[clip];
export function M(c,o={}){return new THREE.MeshStandardMaterial({color:c,roughness:.92,metalness:0,side:THREE.DoubleSide,clippingPlanes:planes,clipShadows:true,...o});}
export function E(c,op=.35){return new THREE.LineBasicMaterial({color:c,transparent:true,opacity:op,clippingPlanes:planes});}
export const mat={
  wall:M(0xe1e5ea), slab:M(0xaab2bb), roof:M(0x5f6a76), red:M(0xFF5A5A,{emissive:0x4a1010,roughness:.5}),
  gold:M(0x35E07A,{emissive:0x0c4a22,roughness:.55}), vio:M(0x35E07A,{emissive:0x0c4a22,roughness:.55}),
  glass:M(0x9fd4e8,{transparent:true,opacity:.38,roughness:.1,depthWrite:false}),
  glassG:M(0x35E07A,{transparent:true,opacity:.35,roughness:.1,depthWrite:false}),
  muro:M(0xd3d9df), dark:M(0x2b2b2b), wood:M(0x9a6b3c), car:M(0x23262b), stone:M(0x6b6b6b)
};
export const edge={dark:E(0x000000,.28),gold:E(0x0b5a2a,.85)};
const UB=new THREE.BoxGeometry(1,1,1); UB.translate(0,.5,0);
const UE=new THREE.EdgesGeometry(UB);
export function B(x0,y0,x1,y1,z0,z1,m,o={}){
  const [ax,az]=W(x0,y0),[bx,bz]=W(x1,y1);
  const k=new THREE.Mesh(UB,m);
  k.position.set((ax+bx)/2,z0,(az+bz)/2);
  k.scale.set(Math.max(.02,Math.abs(bx-ax)),z1-z0,Math.max(.02,Math.abs(bz-az)));
  k.userData={h:z1-z0,z0,lint:false,base:z0};
  k.castShadow=o.cast!==false; k.receiveShadow=true;
  if(o.edge!==null) k.add(new THREE.LineSegments(UE,o.edge||edge.dark));
  k.visible=false; scene.add(k); return k;
}
// parede reta com aberturas: gaps=[centro,largura,peitoril=0,topo=2.1,vidro=false]
export function S(x0,y0,x1,y1,th,z0,h,m,gaps=[],o={}){
  const hor=Math.abs(y1-y0)<1e-6, a0=hor?x0:y0, a1=hor?x1:y1, c=hor?y0:x0, out=[];
  const mk=(s,e,zz0,hh,lint)=>{ if(e-s<.03||hh<.03)return; const k=hor?B(s,c-th/2,e,c+th/2,zz0,zz0+hh,m,o):B(c-th/2,s,c+th/2,e,zz0,zz0+hh,m,o); k.userData.lint=lint; out.push(k); return k;};
  let cur=a0; const gs=[...gaps].sort((p,q)=>p[0]-q[0]);
  const pane=(ct,w,sill,top)=>{const t2=th+.05;const k=hor?B(ct-w/2,c-t2/2,ct+w/2,c+t2/2,z0+sill,z0+top,o.glassMat||mat.glass,{edge:null,cast:false}):B(c-t2/2,ct-w/2,c+t2/2,ct+w/2,z0+sill,z0+top,o.glassMat||mat.glass,{edge:null,cast:false});k.userData.glass=true;k.userData.lint=true;out.push(k);};
  for(const g of gs){ const [ct,w,sill=0,top=2.1,gl=false]=g;
    if(sill>0){ pane(ct,w,sill,top); continue; }   // janela: parede contínua, vidro por cima
    mk(cur,ct-w/2,z0,h,false);
    const lt=mk(ct-w/2,ct+w/2,z0+top,h-top,true); if(lt&&lt.children[0])lt.remove(lt.children[0]);
    if(gl) pane(ct,w,0,top);
    cur=ct+w/2;}
  mk(cur,a1,z0,h,false); return out;
}
export function rise(ms,v,st=.55){const n=ms.length;ms.forEach((k,i)=>{const vi=clamp(v*(1+st)-st*i/Math.max(1,n-1)),e=ease(vi);
  if(k.userData.lint){k.visible=vi>.98;k.scale.y=k.userData.h;}else{k.visible=e>.003;k.scale.y=Math.max(1e-4,k.userData.h*e);} });}
export function drop(ms,v,H=9,st=.4){const n=ms.length;ms.forEach((k,i)=>{const vi=clamp(v*(1+st)-st*i/Math.max(1,n-1)),e=ease(vi);k.visible=vi>.002;k.position.y=k.userData.base+(1-e)*H;});}
export function fade(ms,v){ms.forEach(k=>{k.visible=v>.01; if(k.material.transparent){k.material.opacity=v*(k.material.userData.max??1);} });}
export function track(init,evs){return t=>{let v=init,prev=init;for(const [a,b,to] of evs){if(t<a)break;v=lerp(prev,to,ease(clamp((t-a)/(b-a))));prev=to;}return v;};}
export function fadeMat(c,max=1,o={}){const m=M(c,{transparent:true,opacity:max,...o});m.userData.max=max;return m;}
export const group=()=>[];
