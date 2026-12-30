import * as T from './lib/three.module.min.js';
import{furnish}from'./room.js?v=40';
import QUILTS from './quilts.js?v=40';
const $=id=>document.getElementById(id), stage=$('stage'), clamp=(v,a,b)=>Math.min(b,Math.max(a,v)), TAU=Math.PI*2;
const calm=matchMedia('(prefers-reduced-motion: reduce)').matches, touch=matchMedia('(pointer: coarse)').matches;
$('hint').textContent=touch?'Drag to turn it. Pinch to zoom.':'Drag to turn it. Scroll to zoom.';

let gl;
try{ gl=new T.WebGLRenderer({canvas:stage,antialias:true,powerPreference:'high-performance'}); }catch(e){ $('plain').style.display='grid'; }
const scene=new T.Scene(), cam=new T.PerspectiveCamera(32,1,.05,40), loader=new T.TextureLoader();
const world=new T.Group(), hanger=new T.Group(); scene.add(world); world.add(hanger);

/* ---------- the room ---------- */
function board(){            // plain painted wall: no lines, because boards or stripes make the quilts look small
  const c=document.createElement('canvas');c.width=c.height=256;const g=c.getContext('2d');g.fillStyle='#8dbcd8';g.fillRect(0,0,256,256);
  for(let i=0;i<2600;i++){const x=Math.random()*256,y=Math.random()*256,r=1+Math.random()*2.6;g.fillStyle='rgba(255,255,255,.05)';g.beginPath();g.arc(x-.6,y-.6,r,0,7);g.fill();g.fillStyle='rgba(30,70,86,.05)';g.beginPath();g.arc(x+.7,y+.7,r,0,7);g.fill();}   // rolled paint, like hers
  const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.wrapS=t.wrapT=T.RepeatWrapping;t.repeat.set(40,30);t.anisotropy=8;return t;}
function shine(){            // a soft window-lit room for the brass and varnish to reflect
  const c=document.createElement('canvas');c.width=256;c.height=128;const g=c.getContext('2d'),l=g.createLinearGradient(0,0,0,128);l.addColorStop(0,'#fffaf0');l.addColorStop(.45,'#a9b3ab');l.addColorStop(.6,'#5c5a50');l.addColorStop(1,'#2e2a24');g.fillStyle=l;g.fillRect(0,0,256,128);
  g.fillStyle='#ffffff';g.fillRect(40,18,34,34);g.fillRect(150,14,46,30);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.mapping=T.EquirectangularReflectionMapping;const p=new T.PMREMGenerator(gl),o=p.fromEquirectangular(t).texture;t.dispose();p.dispose();return o;}
if(gl){
  gl.outputColorSpace=T.SRGBColorSpace;gl.shadowMap.enabled=true;gl.shadowMap.type=T.PCFShadowMap;
  const wall=new T.Mesh(new T.PlaneGeometry(16,12),new T.MeshStandardMaterial({map:board(),roughness:.8}));wall.position.z=-1.75;wall.receiveShadow=true;scene.add(wall);
  scene.add(new T.HemisphereLight('#fffaf0','#b0a99b',1.7));
  const sun=new T.DirectionalLight('#fff3de',1.75);sun.position.set(-1.7,3.3,4);sun.castShadow=true;sun.shadow.mapSize.set(1024,1024);sun.shadow.radius=6;sun.shadow.bias=-.0006;sun.shadow.normalBias=.022;
  Object.assign(sun.shadow.camera,{left:-2.4,right:2.4,top:2.2,bottom:-2.4,near:.5,far:11});scene.add(sun);
  const rake=new T.DirectionalLight('#ffeccd',1.15);rake.position.set(-5,2.6,1.5);scene.add(rake);      // low side light that brings out every pucker
}
const room=gl?shine():null, S=.52, RODR=.025*S, RODY=.104*S, RINGR=.043*S;   // S: real-life thickness of the rod and rings next to the quilts
const brass=new T.MeshStandardMaterial({color:'#a9aeb3',metalness:1,roughness:.3,envMap:room,envMapIntensity:1.35}), pewter=new T.MeshStandardMaterial({color:'#70767c',metalness:.85,roughness:.36,envMap:room,envMapIntensity:1.2});   // a curtain rod like the ones in her sewing room
const part=(g,m,to=hanger)=>{const o=new T.Mesh(g,m);o.castShadow=o.receiveShadow=true;to.add(o);return o;};
const rod=part(new T.CylinderGeometry(RODR*.8,RODR*.8,1,28),pewter);rod.rotation.z=Math.PI/2;
const ends=[-1,1].map(s=>{const g=new T.Group(),c=part(new T.CylinderGeometry(.031,.031,.05,24),pewter,g);c.position.y=.01;const n=part(new T.CylinderGeometry(.014,.024,.03,20),pewter,g);n.position.y=.05;
  for(let k=0;k<4;k++){const o=part(new T.TorusGeometry(.044,.0052,8,30),pewter,g);o.position.y=.1;o.rotation.y=k*Math.PI/4;}const t=part(new T.SphereGeometry(.013,14,10),pewter,g);t.position.y=.15;g.rotation.z=-s*Math.PI/2;g.scale.setScalar(S);hanger.add(g);return g;});   // little cage ends
const cords=[-1,1].map(()=>part(new T.CylinderGeometry(.0024,.0024,1,8),pewter));cords.forEach(c=>c.castShadow=false);   // longer than any view shows, also zoomed out; a shadow would stop in mid-air
const knots=[-1,1].map(()=>{const g=new T.Group(),o=part(new T.TorusGeometry(RODR*.8+.003,.0034,10,28),pewter,g);o.rotation.y=Math.PI/2;hanger.add(g);return g;});
const jaw=new T.CylinderGeometry(.0085*S,.0155*S,.05*S,4,1);jaw.rotateY(Math.PI/4);jaw.scale(1.25,1,2.15);
const pins=Array.from({length:20},()=>{const g=new T.Group(),o=part(new T.TorusGeometry(RINGR,.0044*S,10,36),brass,g);o.rotation.y=Math.PI/2+.16;o.position.y=RODY-(RINGR-.0044*S-RODR);
  const e=part(new T.TorusGeometry(.0085*S,.0026*S,8,18),brass,g);e.position.y=RODY-2*RINGR+RODR+.0005;const j=part(jaw,brass,g);j.position.y=-.002*S;hanger.add(g);return g;});

const den=gl?furnish(T,room):null;if(den)scene.add(den.all);let ground=-2;

/* ---------- the cloth ---------- */
const NU=104,NV=120,THICK=.0075,COLS=NU+1,ROWS=NV+1,COUNT=COLS*ROWS;
const mid=new Float32Array(COUNT*3), nor=new Float32Array(COUNT*3), flat=new Float32Array(COUNT*2), loose=new Float32Array(COUNT), wrinkle=new Float32Array(COUNT*3);
function sheet(back){
  const g=new T.BufferGeometry(),ix=[];g.setAttribute('position',new T.BufferAttribute(new Float32Array(COUNT*3),3).setUsage(T.DynamicDrawUsage));g.setAttribute('normal',new T.BufferAttribute(new Float32Array(COUNT*3),3).setUsage(T.DynamicDrawUsage));g.setAttribute('uv',new T.BufferAttribute(new Float32Array(COUNT*2),2));
  for(let j=0;j<NV;j++)for(let i=0;i<NU;i++){const a=j*COLS+i,b=a+1,c=a+COLS,d=c+1;back?ix.push(a,b,c,b,d,c):ix.push(a,c,b,b,c,d);}
  g.setIndex(ix);return g;}
// walk once round the edge, starting top left and going right
const rim=[];for(let i=0;i<NU;i++)rim.push(i);for(let j=0;j<NV;j++)rim.push(j*COLS+NU);for(let i=NU;i>0;i--)rim.push(NV*COLS+i);for(let j=NV;j>0;j--)rim.push(j*COLS);
const RN=rim.length, RING=9;
function trim(){
  const g=new T.BufferGeometry(),n=(RN+1)*RING,ix=[];g.setAttribute('position',new T.BufferAttribute(new Float32Array(n*3),3).setUsage(T.DynamicDrawUsage));g.setAttribute('normal',new T.BufferAttribute(new Float32Array(n*3),3).setUsage(T.DynamicDrawUsage));g.setAttribute('uv',new T.BufferAttribute(new Float32Array(n*2),2));
  for(let k=0;k<RN;k++)for(let r=0;r<RING-1;r++){const a=k*RING+r,b=a+1,c=a+RING,d=c+1;ix.push(a,c,b,b,c,d);}
  g.setIndex(ix);return g;}
const gF=sheet(false),gB=sheet(true),gT=trim();
const under={roughness:.93,polygonOffset:true,polygonOffsetFactor:2,polygonOffsetUnits:6},mF=new T.MeshStandardMaterial(under),mB=new T.MeshStandardMaterial(under),mT=new T.MeshStandardMaterial({roughness:.9,side:T.DoubleSide});
const cloth=new T.Group();for(const[g,m]of[[gF,mF],[gB,mB],[gT,mT]]){const o=new T.Mesh(g,m);o.castShadow=o.receiveShadow=true;o.frustumCulled=false;cloth.add(o);}
hanger.add(cloth);cloth.visible=false;
let Wd=1.6,Hd=2,top0=1;
const WIDE=2.12,TALL=2.16;   // the biggest quilts. The room, the rod and the camera are set up once for these and never move, so sizes can be compared

// soft random hills, the same every time for the same quilt
function hills(seed){const g=new Float32Array(4096);let s=seed*7919+17;for(let i=0;i<4096;i++){s=(s*16807)%2147483647;g[i]=s/1073741823-1;}
  return(x,y)=>{x+=20;y+=20;const i=Math.floor(x),j=Math.floor(y),a=x-i,b=y-j,u=a*a*a*(a*(a*6-15)+10),v=b*b*b*(b*(b*6-15)+10),q=(m,n)=>g[(m&63)+(n&63)*64];return(q(i,j)*(1-u)+q(i+1,j)*u)*(1-v)+(q(i,j+1)*(1-u)+q(i+1,j+1)*u)*v;};}
function crumple(q,n){       // how a used quilt really hangs: slack between the clips, soft creases, dents, an edge that is not ruler straight
  const h=hills(+q.id+3);
  for(let j=0;j<ROWS;j++)for(let i=0;i<COLS;i++){const k=j*COLS+i,x=flat[k*2],y=flat[k*2+1],l=loose[k],free=.3+.7*Math.min(1,l*3.2);
    const wx=x+.09*h(x*3+9,y*3),wy=y+.09*h(x*3,y*3+31);          // bend the creases so they wander
    const fold=1-Math.abs(h(wx*3.1+wy*1.2,wy*2.2-wx*.7))*2.6,crease=1-Math.abs(h(wx*6.2-wy*2.6+5,wy*5.1+wx*2+40))*2.4,dent=h(x*9.5+3,y*9.5+11);
    const calmEdge=q.rings?1:clamp(Math.min(Wd/2-Math.abs(x),y,Hd-y)/.07,.25,1);   // the sewn trim keeps the edge smoother
    const round=q.rings?clamp((Math.min(Math.hypot(Math.abs(x)-Math.abs(flat[0]),y-flat[1]),Math.hypot(Math.abs(x)-Math.abs(flat[0]),y-flat[NV*COLS*2+1]))-.03)/.2,0,1):1;   // no sharp crease through a round corner, or the trim folds over itself
    wrinkle[k*3+2]=free*round*(.017*fold+calmEdge*(.0095*crease+.0062*dent));
    const e=Math.max(0,1-(Wd/2-Math.abs(x))/.16),b=Math.max(0,1-(Hd-y)/.16);
    wrinkle[k*3]=.0045*h(x*5+50,y*5)+e*.005*h(7,y*7.5)*Math.sign(x);
    const s=q.rings?i/NU*q.rings-.5:(i/NU-.02)/.96*(n-1),sag=q.rings?0:Math.max(0,.5-.5*Math.cos(s*TAU))*Math.exp(-y*9);
    wrinkle[k*3+1]=.0045*h(x*5,y*5+70)+b*.006*h(x*7.5,3)+sag*.011;wrinkle[k*3+2]+=sag*.012*(Math.round(s-.5)%2?1:-.55);}}
function shape(q){           // lay the quilt out flat: where every point of the cloth sits
  const big=q.inch/50;   // real size: 1 = 50 inches
  Wd=q.w>=q.h?big:big*q.w/q.h;Hd=q.w>=q.h?big*q.h/q.w:big;top0=Hd/2;hanger.position.y=TALL/2-top0;
  const uF=gF.attributes.uv,uB=gB.attributes.uv,R=q.rings||0,out=t=>{const f=t-Math.floor(t);const c=clamp((f-.08)/.84,0,1);return .062+.135*(1-(2*c-1)**2);};
  for(let j=0;j<ROWS;j++)for(let i=0;i<COLS;i++){const k=j*COLS+i;let u=i/NU,v=j/NV;
    if(R){let x=u*R,y=v*R;const e=(a)=>clamp((a-(R-.5))/.5,0,1),s=(a)=>clamp((.5-a)/.5,0,1),dx=e(x)*out(y)-s(x)*out(y),dy=e(y)*out(x)-s(y)*out(x);x+=dx;y+=dy;const qx=Math.min(u*R,R-u*R),qy=Math.min(v*R,R-v*R);
      if(qx<.5&&qy<.5){const a=1-qx*2,b=1-qy*2,r=Math.max(a,b)*.697,f=Math.PI/4*Math.min(a,b)/Math.max(a,b),lo=Math.sin(f)*r,hi=Math.cos(f)*r,X=.5-(b>=a?lo:hi),Y=.5-(b>=a?hi:lo);x=u<.5?X:R-X;y=v<.5?Y:R-Y;}   // each corner follows its ring: one round curve
      u=x/R;v=y/R;
      flat[k*2]=(u-.5)*Wd*.93;flat[k*2+1]=(v*Hd-.0)*.93+.035*Hd;uF.setXY(k,(x+.35)/(R+.7),1-(y+.35)/(R+.7));}
    else{flat[k*2]=(u-.5)*Wd;flat[k*2+1]=v*Hd;uF.setXY(k,u,1-v);}
    loose[k]=clamp(flat[k*2+1]/Hd,0,1);uB.setXY(k,-flat[k*2]/1.05,-flat[k*2+1]/1.05);}
  uF.needsUpdate=uB.needsUpdate=true;
  const ut=gT.attributes.uv;let len=0;const per=[];
  for(let k=0;k<=RN;k++){per.push(len);const a=rim[k%RN],b=rim[(k+1)%RN];len+=Math.hypot(flat[a*2]-flat[b*2],flat[a*2+1]-flat[b*2+1]);}
  const side=k=>{const W=2*(q.w+q.h);return k<=NU?k/NU*q.w/W:k<=NU+NV?(q.w+(k-NU)/NV*q.h)/W:k<=2*NU+NV?(q.w+q.h+(k-NU-NV)/NU*q.w)/W:(2*q.w+q.h+(k-2*NU-NV)/NV*q.h)/W;};
  for(let k=0;k<=RN;k++)for(let r=0;r<RING;r++)ut.setXY(k*RING+r,q.once?side(k):per[k]/(q.each||1),r/(RING-1));
  ut.needsUpdate=true;
  const X=Wd/2+.1,ry=top0+RODY;rod.scale.y=2*X;rod.position.y=ry;ends.forEach((e,i)=>e.position.set((i?1:-1)*X,ry,0));
  cords.forEach((c,i)=>{const s=i?1:-1,x=s*(X-.045),y=ry+RODR*.8,h=8;c.scale.y=h;c.position.set(x,y+h/2,0);knots[i].position.set(x,ry,0);});
  const n=R?R:clamp(Math.round(Wd/.125),6,20);pins.forEach((p,i)=>{p.visible=i<n;p.userData.k=Math.round(R?(i+.5)/n*NU:(.02+.96*i/(n-1))*NU);});
  crumple(q,n);
}
const drape={wave:0,swing:0,swingV:0,twist:0,twistV:0,phase:0};
const still=new Float32Array(COUNT*6);
function settle(){           // everything about the folds that does not move, worked out once per quilt
  const phase=drape.phase,am=.036;
  for(let k=0;k<COUNT;k++){const x=flat[k*2],y=flat[k*2+1],l=loose[k],f=Math.pow(l,.85)*(.55+.45*l),a=x*3.1+phase,edge=Math.abs(x)/(Wd/2),o=k*6,g=am*(.12+f);
    still[o]=a*1.9;still[o+1]=g;still[o+2]=g*(.55*Math.sin(a*4.1+1.3+l*.7)+.25*Math.sin(a*7.3+y*1.1))+.05*l*l*edge*edge*Math.sin(phase+x*2)+wrinkle[k*3+2];
    still[o+3]=x*(1-.022*f)+wrinkle[k*3]-.0096*f*Math.cos(a*1.9);still[o+4]=top0-y-wrinkle[k*3+1]+.004*Math.sin(a*1.9)*l;still[o+5]=x*2+y;}}
function hang(t){            // folds, breeze, and the lag when it is spun
  const{swing,twist}=drape;
  for(let k=0;k<COUNT;k++){const l=loose[k],o=k*6;
    const z=still[o+2]+still[o+1]*Math.sin(still[o]+Math.sin(t*.55+l*1.2)*.32)+.012*l*Math.sin(t*.8+still[o+5])+swing*l*l;
    const xx=still[o+3],tw=twist*l*l,c=Math.cos(tw),s=Math.sin(tw);
    mid[k*3]=xx*c+z*s;mid[k*3+1]=still[o+4];mid[k*3+2]=z*c-xx*s;}
  for(let j=0;j<ROWS;j++)for(let i=0;i<COLS;i++){const k=j*COLS+i,l=(i?k-1:k)*3,r=(i<NU?k+1:k)*3,u=(j?k-COLS:k)*3,d=(j<NV?k+COLS:k)*3;
    const ax=mid[r]-mid[l],ay=mid[r+1]-mid[l+1],az=mid[r+2]-mid[l+2],bx=mid[u]-mid[d],by=mid[u+1]-mid[d+1],bz=mid[u+2]-mid[d+2];
    let x=ay*bz-az*by,y=az*bx-ax*bz,z=ax*by-ay*bx;const m=1/(Math.hypot(x,y,z)||1);nor[k*3]=x*m;nor[k*3+1]=y*m;nor[k*3+2]=z*m;}
  // the scalloped quilt has round corners: both edges run in one line there, so take the direction from the cloth just inside and let the trim turn evenly
  if(QUILTS[now].rings){for(const j of[0,NV])for(const i of[0,NU]){const k=(j*COLS+i)*3,d=((j?NV-1:1)*COLS+(i?NU-1:1))*3;for(let c=0;c<3;c++)nor[k+c]=nor[d+c];}
    for(const m of[0,NU,NU+NV,2*NU+NV]){const even=[];
      for(let q=-5;q<=5;q++){let x=0,y=0,z=0;for(let r=-3;r<=3;r++){const k=rim[(m+q+r+RN)%RN]*3;x+=nor[k];y+=nor[k+1];z+=nor[k+2];}const l=1/(Math.hypot(x,y,z)||1);even.push([x*l,y*l,z*l]);}
      even.forEach((n,q)=>nor.set(n,rim[(m+q-5+RN)%RN]*3));}}
  const pF=gF.attributes.position.array,pB=gB.attributes.position.array,nF=gF.attributes.normal.array,nB=gB.attributes.normal.array;
  for(let k=0;k<COUNT*3;k++){const o=nor[k]*THICK;pF[k]=mid[k]+o;pB[k]=mid[k]-o;nF[k]=nor[k];nB[k]=-nor[k];}
  const pT=gT.attributes.position.array,nT=gT.attributes.normal.array;
  for(let q=0;q<=RN;q++){const w=q%RN,a=rim[w]*3,b=rim[(w+1)%RN]*3,c=rim[(w+RN-1)%RN]*3,nx=nor[a],ny=nor[a+1],nz=nor[a+2];
    let tx=mid[b]-mid[c],ty=mid[b+1]-mid[c+1],tz=mid[b+2]-mid[c+2];     // along the edge, then outwards
    let ex=ty*nz-tz*ny,ey=tz*nx-tx*nz,ez=tx*ny-ty*nx;const m=-1/(Math.hypot(ex,ey,ez)||1);ex*=m;ey*=m;ez*=m;
    for(let r=0;r<RING;r++){let e,h,ne,nh;
      if(r===0||r===RING-1){const s=r?-1:1;e=-.0145;h=s*(THICK+.0022);ne=-.35;nh=s*.94;}
      else{const g=(r-1)/(RING-3)*Math.PI-Math.PI/2;e=.0045*Math.cos(g)+(r===1||r===RING-2?-.003:0);h=-Math.sin(g)*(THICK+.0034);ne=Math.cos(g);nh=-Math.sin(g);}
      const o=(q*RING+r)*3;pT[o]=mid[a]+ex*e+nx*h;pT[o+1]=mid[a+1]+ey*e+ny*h;pT[o+2]=mid[a+2]+ez*e+nz*h;nT[o]=ex*ne+nx*nh;nT[o+1]=ey*ne+ny*nh;nT[o+2]=ez*ne+nz*nh;}}
  for(const g of[gF,gB,gT]){g.attributes.position.needsUpdate=true;g.attributes.normal.needsUpdate=true;}
  for(const p of pins){const k=p.userData.k*3;if(p.visible)p.position.set(mid[k],top0,mid[k+2]);}
}

/* ---------- pictures ---------- */
const store=new Map(), aniso=gl?Math.min(8,gl.capabilities.getMaxAnisotropy()):1;
const puffB=loader.load('img/nb.jpg?v=40');puffB.wrapS=puffB.wrapT=T.RepeatWrapping;puffB.anisotropy=aniso;
mB.normalMap=puffB;mB.normalScale.set(1.15,1.15);mF.normalScale.set(1.15,1.15);
function fetchTex(file,wrap,relief){
  if(store.has(file)){const p=store.get(file);store.delete(file);store.set(file,p);return p;}
  const p=loader.loadAsync('img/'+file+'?v=40').then(t=>{if(!relief)t.colorSpace=T.SRGBColorSpace;t.anisotropy=aniso;if(wrap)t.wrapS=t.wrapT=T.RepeatWrapping;return t;});
  p.catch(()=>store.delete(file));store.set(file,p);return p;}
const files=q=>[['q'+q.id+'.jpg',0],['b'+q.id+'.jpg',1],['n'+q.id+'.jpg',0,1],...(q.strip?[[q.strip,1]]:[])];
function tidy(){             // phones run out of memory if every quilt stays loaded
  const keep=new Set();for(const d of[0,1,-1])for(const f of files(QUILTS[(now+d+QUILTS.length)%QUILTS.length]))keep.add(f[0]);
  for(const[f,p]of store)if(!keep.has(f)){store.delete(f);p.then(t=>t.dispose()).catch(()=>{});}}

/* ---------- looking ---------- */
let now=0,turn=-.1,turnTo=-.1,tilt=.03,tiltTo=.03,zoom=1,zoomTo=1,panX=0,panY=0,panXTo=0,panYTo=0,touched=false,enter=0,ticket=0,lastTouch=-1e9,dist=6,midY=0;
const isBack=()=>Math.cos(turnTo)<0;
function label(){$('flip').textContent=isBack()?'See the front':'See the back';}
async function show(i,first){
  now=(i+QUILTS.length)%QUILTS.length;const q=QUILTS[now],mine=++ticket;
  const nm=$('name');nm.textContent=q.name;nm.style.fontSize='';if(nm.scrollWidth>nm.clientWidth)nm.style.fontSize=Math.floor(186*nm.clientWidth/nm.scrollWidth)/10+'px';   // always one line: a second line made the bar taller and moved the room
  $('count').textContent=`${now+1} of ${QUILTS.length}`;history.replaceState(null,'','#'+(now+1));
  [...$('tray').children].forEach((b,n)=>{b.setAttribute('aria-current',n===now);if(n===now)b.scrollIntoView({inline:'center',block:'nearest',behavior:first?'auto':'smooth'});});
  if(!gl){$('plain').querySelector('img').src='img/q'+q.id+'.jpg?v=40';return;}
  const slow=setTimeout(()=>$('wait').classList.add('on'),180);
  try{
    const[f,b,n,s]=await Promise.all(files(q).map(x=>fetchTex(...x)));if(mine!==ticket)return;
    mF.map=f;mF.normalMap=n;mB.map=b;mT.map=s||null;mT.color.set(s?'#ffffff':q.bind);for(const m of[mF,mB,mT])m.needsUpdate=true;
    shape(q);drape.phase=now*1.7+.6;settle();cloth.visible=true;zoomTo=1;panXTo=panYTo=0;if(!first){turnTo=Math.round(turnTo/TAU)*TAU-.1;turn=turnTo-.7;}else{turn=-.8;}tiltTo=.03;drape.swingV=.5;label();
    for(const d of[1,-1])files(QUILTS[(now+d+QUILTS.length)%QUILTS.length]).forEach(x=>fetchTex(...x).catch(()=>{}));tidy();
  }catch(e){if(mine===ticket)$('count').textContent='That picture did not load. Tap an arrow to try again.';}
  finally{clearTimeout(slow);if(mine===ticket)$('wait').classList.remove('on');}
}
let vw=1,vh=1,padT=70,padB=170,upright=false;   // upright: a phone held upright, where the room stands under the quilt
function fit(){
  if(!gl)return;vw=innerWidth;vh=innerHeight;gl.setPixelRatio(Math.max(.9,Math.min(devicePixelRatio||1,2)*sharp));gl.setSize(vw,vh,false);cam.aspect=vw/vh;
  padT=vw>=900?8:document.querySelector('header').offsetHeight+4;padB=document.querySelector('footer').offsetHeight-14;
  const free=Math.max(120,vh-padT-padB),tan=Math.tan(cam.fov*Math.PI/360),hNeed=TALL+.2,phone=vw<vh*.85&&vw<600,wNeed=phone?2.16:vw<vh*.85?2.58:WIDE+.04;
  upright=vw<vh*.85;dist=Math.max((hNeed+(phone?.38:upright?.9:0))*vh/free/(2*tan),wNeed*vh/(vw*.99)/(2*tan))+.12;midY=(padB-padT)/2/vh*2*tan;   // sit in the space between title and buttons
  const see=tan*dist*vw/vh,side=see>WIDE/2+.5,spare=2*tan*dist*free/vh-hNeed,gap=side?.1:clamp(spare+.12,.44,.98);   // furniture beside the quilt, or under it on a narrow screen
  if(!side)midY+=clamp((spare-(gap>.9?Math.max(0,spare-.98):0))/2,0,1)/dist;
  const low=phone?.2:0;midY-=low/dist;const under=gap-low*.8;   // Jon: on a phone the quilts hang lower, nearer the middle; the floor stays about where it was
  ground=-TALL/2-under;den.place(side,WIDE/2,-TALL/2,under,see,dist,phone);
  cam.updateProjectionMatrix();}
addEventListener('resize',fit);addEventListener('hashchange',()=>{const n=parseInt(location.hash.slice(1));if(n>0&&n<=QUILTS.length&&n-1!==now)show(n-1);});
function toCentre(cx,cy){const tan=Math.tan(cam.fov*Math.PI/360),d=dist/zoomTo;return[(cx/vw*2-1)*tan*d*vw/vh,-(cy/vh*2-1)*tan*d-midY*d];}
function zoomAt(z,cx,cy){z=clamp(z,upright?(vw<600?.55:.66):1,7);const a=toCentre(cx,cy),r=zoomTo/z;panXTo+=a[0]*(1-r);panYTo+=a[1]*(1-r);zoomTo=z;keep();}
function keep(){const k=Math.max(0,1-1/zoomTo);panXTo=clamp(panXTo,-WIDE/2*k*1.15,WIDE/2*k*1.15);panYTo=clamp(panYTo,-TALL/2*k*1.15,TALL/2*k*1.15);}
const fingers=new Map();let pinch=null,tap=0,moved=0,tapAt=[0,0];
function used(){lastTouch=performance.now();if(!touched){touched=true;setTimeout(()=>$('hint').classList.add('gone'),2500);}}
stage.addEventListener('pointerdown',e=>{stage.setPointerCapture(e.pointerId);fingers.set(e.pointerId,[e.clientX,e.clientY]);stage.classList.add('held');if(fingers.size===1)moved=0;pinch=null;used();});
stage.addEventListener('pointermove',e=>{const p=fingers.get(e.pointerId);if(!p)return;const dx=e.clientX-p[0],dy=e.clientY-p[1];p[0]=e.clientX;p[1]=e.clientY;moved+=Math.abs(dx)+Math.abs(dy);lastTouch=performance.now();
  if(fingers.size===1&&!e.shiftKey&&!(e.buttons&2)){turnTo+=dx/Math.min(vw,700)*(3.6/Math.pow(zoomTo,.7));tiltTo=clamp(tiltTo+dy/vh*1.1/Math.pow(zoomTo,.6),-.42,.42);label();}
  else if(fingers.size===1)slide(dx,dy);
  else if(fingers.size===2){const[a,b]=[...fingers.values()],d=Math.hypot(a[0]-b[0],a[1]-b[1]),m=[(a[0]+b[0])/2,(a[1]+b[1])/2];if(pinch){slide(m[0]-pinch.m[0],m[1]-pinch.m[1]);if(pinch.d>10)zoomAt(zoomTo*d/pinch.d,m[0],m[1]);}pinch={d,m};}});
function slide(dx,dy){const s=2*Math.tan(cam.fov*Math.PI/360)*dist/zoomTo/vh;panXTo-=dx*s;panYTo+=dy*s;keep();}
function lift(e){if(!fingers.delete(e.pointerId))return;pinch=null;if(!fingers.size){stage.classList.remove('held');const t=performance.now();
  if(e.type==='pointerup'&&moved<10){if(t-tap<330&&Math.hypot(e.clientX-tapAt[0],e.clientY-tapAt[1])<40){if(zoomTo>1.4){zoomTo=1;panXTo=panYTo=0;}else zoomAt(3,e.clientX,e.clientY);tap=0;}else{tap=t;tapAt=[e.clientX,e.clientY];}}}}
stage.addEventListener('pointerup',lift);stage.addEventListener('pointercancel',lift);stage.addEventListener('contextmenu',e=>e.preventDefault());
stage.addEventListener('wheel',e=>{e.preventDefault();used();zoomAt(zoomTo*Math.exp(-clamp(e.deltaY,-120,120)*.0022),e.clientX,e.clientY);},{passive:false});
for(const n of['gesturestart','gesturechange'])document.addEventListener(n,e=>e.preventDefault());
const flip=()=>{used();const side=isBack();turnTo=Math.round(turnTo/Math.PI)*Math.PI+Math.PI;if(!side!==isBack())turnTo+=Math.PI;zoomTo=1;panXTo=panYTo=0;tiltTo=.03;label();};
$('flip').onclick=flip;$('prev').onclick=()=>show(now-1);$('next').onclick=()=>show(now+1);
addEventListener('keydown',e=>{if(e.key==='ArrowRight')show(now+1);else if(e.key==='ArrowLeft')show(now-1);else if(e.key==='f'||e.key==='F')flip();});
QUILTS.forEach((q,i)=>{const b=document.createElement('button'),m=new Image();m.src='img/t'+q.id+'.jpg?v=40';m.alt='';b.append(m);b.setAttribute('aria-label',q.name);b.onclick=()=>show(i);$('tray').append(b);});

/* ---------- every frame ---------- */
let last=performance.now(),before=turn;
// a slow phone gets slightly softer pictures instead of a stutter; if that does not help it goes back to sharp
const pace={n:0,sum:0,step:0,was:0,skip:30};let sharp=1;
function steady(ms){if(pace.step>2||ms>250||document.hidden)return;if(pace.skip-->0)return;pace.sum+=ms;if(++pace.n<80)return;const a=pace.sum/pace.n;pace.n=pace.sum=0;pace.skip=20;
  if(pace.step&&a>pace.was*.88){sharp=1;pace.step=9;fit();}else if(a>27){pace.was=a;pace.step++;sharp*=.68;fit();}else pace.step=9;}
function frame(t){
  requestAnimationFrame(frame);const gap=t-last,dt=Math.min(.05,(t-last)/1000);last=t;if(!cloth.visible)return;steady(gap);
  const idle=!touched&&!calm?Math.sin(t/1000*.45)*.15:0,ease=1-Math.exp(-dt*(fingers.size?16:5.5));
  turn+=(turnTo+idle-turn)*ease;tilt+=(tiltTo-tilt)*ease;zoom+=(zoomTo-zoom)*(1-Math.exp(-dt*12));panX+=(panXTo-panX)*(1-Math.exp(-dt*12));panY+=(panYTo-panY)*(1-Math.exp(-dt*12));
  const speed=dt?clamp((turn-before)/dt,-7,7):0;before=turn;    // cloth trails behind, then settles
  drape.twistV+=((-speed*.055-drape.twist)*46-drape.twistV*6.5)*dt;drape.twist+=drape.twistV*dt;drape.swingV+=(-drape.swing*30-drape.swingV*3.4)*dt;drape.swing=clamp(drape.swing+drape.swingV*dt,-.3,.3);
  hang(calm?0:t/1000);hanger.rotation.y=turn;
  const d=dist/zoom;cam.position.set(panX,panY-midY*d+Math.sin(tilt)*d,Math.cos(tilt)*d);cam.position.y=Math.max(cam.position.y,ground+.15);cam.lookAt(panX,panY-midY*d,0);
  gl.render(scene,cam);
}
fit();show(clamp((parseInt(location.hash.slice(1))||1)-1,0,QUILTS.length-1),true);if(gl)requestAnimationFrame(frame);
