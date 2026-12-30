// Phyllis's sewing room, drawn from scratch. Everything is built in real inches so the quilts can be judged against it.
import{bear}from'./bear.js?v=37';
export function furnish(T,envMap){
  const all=new T.Group(),PI=Math.PI,WALL=-1.75;
  const canvas=(w,h,f,color=true)=>{const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'));const t=new T.CanvasTexture(c);if(color)t.colorSpace=T.SRGBColorSpace;t.wrapS=t.wrapT=T.RepeatWrapping;t.anisotropy=8;return t;};
  let s=7;const rnd=()=>(s=(s*16807)%2147483647)/2147483647;
  const std=o=>new T.MeshStandardMaterial(o);
  const add=(to,g,m,x=0,y=0,z=0)=>{const o=new T.Mesh(g,m);o.position.set(x,y,z);o.castShadow=o.receiveShadow=true;to.add(o);return o;};
  const spin=(pts,n=24)=>new T.LatheGeometry(pts.map(p=>new T.Vector2(p[0],p[1])),n);
  const stick=(to,a,b,r,m)=>{const A=new T.Vector3(...a),B=new T.Vector3(...b),d=B.clone().sub(A),g=new T.CylinderGeometry(r,r,d.length(),12),o=add(to,g,m);o.position.copy(A).add(B).multiplyScalar(.5);o.quaternion.setFromUnitVectors(new T.Vector3(0,1,0),d.normalize());return o;};
  const tube=(to,pts,r,m,n=24)=>add(to,new T.TubeGeometry(new T.CatmullRomCurve3(pts.map(p=>new T.Vector3(...p))),n,r,10),m);
  const box=(to,w,h,d,m,x,y,z)=>add(to,new T.BoxGeometry(w,h,d),m,x,y,z);
  const round=(w,h,r)=>{const q=new T.Shape(),x=-w/2,y=-h/2;q.moveTo(x+r,y);q.lineTo(x+w-r,y);q.quadraticCurveTo(x+w,y,x+w,y+r);q.lineTo(x+w,y+h-r);q.quadraticCurveTo(x+w,y+h,x+w-r,y+h);q.lineTo(x+r,y+h);q.quadraticCurveTo(x,y+h,x,y+h-r);q.lineTo(x,y+r);q.quadraticCurveTo(x,y,x+r,y);return q;};
  const thick=(shape,d,b=.3)=>{const g=new T.ExtrudeGeometry(shape,{depth:d,bevelEnabled:b>0,bevelThickness:b,bevelSize:b,bevelSegments:4,curveSegments:18});g.translate(0,0,-d/2);return g;};
  const piece=()=>{const g=new T.Group();g.scale.setScalar(.02);all.add(g);return g;};
  const chrome=std({color:'#c9ced2',metalness:1,roughness:.22,envMap,envMapIntensity:1.3}),steel=std({color:'#7d8388',metalness:.55,roughness:.42,envMap}),dark=std({color:'#23262a',roughness:.6}),white=std({color:'#f6f6f4',roughness:.32,envMap,envMapIntensity:.45});

  /* carpet and white skirting board */
  const pile=canvas(256,256,g=>{g.fillStyle='#a2978d';g.fillRect(0,0,256,256);for(let i=0;i<15000;i++){const v=rnd();g.fillStyle=v<.4?'rgba(92,80,72,.32)':v<.75?'rgba(214,204,192,.34)':'rgba(150,136,124,.4)';g.fillRect(rnd()*256,rnd()*256,1+rnd()*2,1+rnd()*2);}});pile.repeat.set(26,20);
  const floor=new T.Mesh(new T.PlaneGeometry(16,12),std({map:pile,roughness:1}));floor.rotation.x=-PI/2;floor.position.z=4.25;floor.receiveShadow=true;all.add(floor);
  const paint=std({color:'#f3f1ea',roughness:.55});box(all,16,.066,.018,paint,0,.033,WALL+.009);box(all,16,.012,.012,paint,0,.07,WALL+.006);

  /* sewing desk, 29 inches high, with the white machine on it */
  const grain=canvas(512,256,g=>{g.fillStyle='#96602f';g.fillRect(0,0,512,256);for(let i=0;i<260;i++){g.strokeStyle=`rgba(${rnd()<.62?'70,38,14':'196,138,80'},${.05+rnd()*.17})`;g.lineWidth=.6+rnd()*2.2;const y=rnd()*256,b=rnd()*16-8;g.beginPath();g.moveTo(0,y);g.bezierCurveTo(170,y+b,340,y-b,512,y+b*.2);g.stroke();}});
  const oak=std({map:grain,roughness:.45,envMap,envMapIntensity:.45}),grainUp=grain.clone();grainUp.rotation=PI/2;const oakUp=std({map:grainUp,roughness:.5,envMap,envMapIntensity:.35});
  const desk=piece();
  add(desk,thick(round(43,19,.5),.7,.25),oak,0,28.4,0).rotation.x=-PI/2;
  box(desk,14,25.6,17,oakUp,13.4,15.2,-.3);box(desk,12.4,22.4,.7,oakUp,13.4,15.6,8.5);box(desk,9.4,18.6,.3,oakUp,13.4,15.6,8.95);tube(desk,[[8.4,17.6,9.2],[8.4,17.2,10],[8.4,14.8,10],[8.4,14.4,9.2]],.22,dark,14);
  box(desk,1,25.6,17,oakUp,-20,15.2,-.3);box(desk,27,1,12,oak,-6.5,9,-1.5);box(desk,27,15,.6,oakUp,-6.5,20,-8);
  for(const[x,z]of[[-20,7],[-20,-7.5],[7.5,7],[19.4,7],[7.5,-7.5],[19.4,-7.5]]){const w=add(desk,new T.CylinderGeometry(1,1,.9,16),dark,x,1.05,z);w.rotation.z=PI/2;stick(desk,[x,1.4,z],[x,2.6,z],.4,steel);}
  const mach=new T.Group();mach.position.set(-4.5,29,-.6);desk.add(mach);
  const m=new T.Shape();m.moveTo(-8.6,.4);m.lineTo(8.8,.4);m.quadraticCurveTo(9.6,.4,9.6,1.4);m.lineTo(9.4,10);m.quadraticCurveTo(9.2,11.7,7.4,11.8);m.lineTo(-6.4,12.1);m.quadraticCurveTo(-9,12.1,-9.1,9.8);m.lineTo(-9,5.9);m.quadraticCurveTo(-8.9,5.3,-8.2,5.3);m.lineTo(-5.3,5.5);m.quadraticCurveTo(-4.5,5.6,-4.3,6.6);m.quadraticCurveTo(-4,7.6,-2.8,7.6);m.lineTo(2.6,7.5);m.quadraticCurveTo(4.2,7.3,4.4,5.6);m.lineTo(4.5,2.9);m.quadraticCurveTo(4.4,2.4,3.8,2.4);m.lineTo(-8.6,2.4);m.closePath();
  add(mach,thick(m,5,.55),white);
  add(mach,thick(round(25,15.5,1.6),.5,.22),white,-3.6,2.15,1.6).rotation.x=-PI/2;for(const[x,z]of[[-15,8],[8,8],[-15,-4.6]])stick(mach,[x,0,z],[x,2,z],.55,white);
  box(mach,3.6,.12,3.4,chrome,-6.8,2.68,.6);stick(mach,[-6.8,5.6,0],[-6.8,3.6,0],.28,chrome);stick(mach,[-6.8,3.8,0],[-6.8,2.7,0],.07,chrome);stick(mach,[-6.1,5.6,-.3],[-6.1,3.1,-.1],.2,chrome);box(mach,1.1,.2,1.6,chrome,-6.5,2.95,.3);
  const panel=canvas(128,192,g=>{g.fillStyle='#e6e8ea';g.fillRect(0,0,128,192);g.fillStyle='#2b3236';g.fillRect(12,12,104,74);g.fillStyle='#9fb8a4';g.fillRect(20,20,88,58);g.fillStyle='#44584c';for(let i=0;i<4;i++)g.fillRect(27,28+i*12,[60,44,70,34][i],4);for(let r=0;r<4;r++)for(let c=0;c<4;c++){g.fillStyle='#b9c0c5';g.beginPath();g.arc(24+c*27,106+r*22,8,0,7);g.fill();}});
  add(mach,new T.PlaneGeometry(3.7,5.6),std({map:panel,roughness:.4}),7,6.8,3.09);box(mach,9,.18,.1,std({color:'#7fa9bd',roughness:.4}),-1.6,9.2,3.05);
  const wheel=add(mach,new T.CylinderGeometry(1.5,1.6,1,26),white,10.5,8,0);wheel.rotation.z=PI/2;const pink=std({color:'#e58fb4',roughness:.8});add(mach,new T.CylinderGeometry(.62,.62,1.7,18),pink,3.6,13.4,-.6);for(const y of[12.5,14.3])add(mach,new T.CylinderGeometry(.8,.8,.18,18),std({color:'#d9b98a',roughness:.7}),3.6,y,-.6);
  // things on the desk: folded fabric and a pin cushion
  [['#6b3fa0',0],['#2f9c93',.9],['#e7a83a',1.8]].forEach(([c,y],i)=>{const o=add(desk,thick(round(7.6-i*.5,5.8-i*.3,.4),.6,.2),std({color:c,roughness:.95}),14.6,29.5+y,1.6);o.rotation.set(-PI/2,0,.1+i*.09);});
  const lamp=new T.Group();desk.add(lamp);lamp.position.set(18,28.9,-6);add(lamp,spin([[0,0],[3,0],[3,.6],[1,.9],[0,.9]],28),steel);tube(lamp,[[0,.8,0],[0,15,0],[-.6,18,.4],[-5,25,2]],.32,steel,30);add(lamp,new T.SphereGeometry(.7,14,10),steel,-.3,16.8,.2);
  const hood=add(lamp,spin([[.2,3.3],[1.3,3.1],[2.2,2.2],[2.9,.6],[3.1,-1.4]],28),std({color:'#cfd4d6',metalness:.8,roughness:.32,envMap,side:T.DoubleSide}),-6,24.6,2.4);hood.rotation.set(.25,0,-.5);

  /* ironing board, 36 inches high, 53 long, palm leaf cover, teal iron */
  const press=piece(),bs=new T.Shape();bs.moveTo(-26,-6.4);bs.quadraticCurveTo(-26.6,0,-26,6.4);bs.quadraticCurveTo(-25.6,7,-24.6,7);bs.lineTo(8,7);bs.bezierCurveTo(18,6.6,26.6,4,26.8,0);bs.bezierCurveTo(26.6,-4,18,-6.6,8,-7);bs.lineTo(-24.6,-7);bs.quadraticCurveTo(-25.6,-7,-26,-6.4);
  const palm=canvas(512,512,g=>{g.fillStyle='#f2efe4';g.fillRect(0,0,512,512);const leaf=(x,y,a,l)=>{g.save();g.translate(x,y);g.rotate(a);g.strokeStyle=['#8d9b78','#a3ae8d','#7f8e6c'][rnd()*3|0];g.lineCap='round';g.lineWidth=3;g.beginPath();g.moveTo(0,0);g.quadraticCurveTo(l*.5,-14,l,0);g.stroke();for(let i=2;i<17;i++){const t=i/17,px=l*t,py=-28*t*(1-t),r=l*.42*Math.sin(PI*Math.min(1,t*.9+.12));for(const k of[-1,1]){g.lineWidth=7*(1-t*.5);g.beginPath();g.moveTo(px,py);g.quadraticCurveTo(px+r*.35,py+k*r*.5,px+r*.72,py+k*r);g.stroke();}}g.restore();};
    for(let i=0;i<15;i++){const x=rnd()*512,y=rnd()*512,a=rnd()*7,l=150+rnd()*70;for(const dx of[-512,0,512])for(const dy of[-512,0,512])if(Math.abs(x+dx-256)<520&&Math.abs(y+dy-256)<520){const keep=s;leaf(x+dx,y+dy,a,l);s=keep;}}});palm.repeat.set(1/19,1/19);
  add(press,thick(bs,.7,.45),std({map:palm,roughness:.95}),0,35.2,0).rotation.x=-PI/2;
  for(const k of[-1,1]){const z=k*3.2;tube(press,[[-17*k,34.4,z*.6],[-9*k,24,z*.6],[12*k,6,z*.6],[17*k,1,z*.6]],.55,steel,30);stick(press,[17*k,.8,-8],[17*k,.8,8],.6,steel);for(const e of[-8,8])add(press,new T.SphereGeometry(.85,12,10),dark,17*k,.8,e);}
  stick(press,[0,16,-2.6],[0,16,2.6],.4,steel);
  const iron=new T.Group();press.add(iron);iron.position.set(-15.5,36.2,0);iron.rotation.y=.35;const sole=k=>{const q=new T.Shape();q.moveTo(-4.4*k,-2.1*k);q.lineTo(-4.4*k,2.1*k);q.bezierCurveTo(1*k,2.4*k,4*k,1.5*k,5.4*k,0);q.bezierCurveTo(4*k,-1.5*k,1*k,-2.4*k,-4.4*k,-2.1*k);return q;},teal=std({color:'#2aa7b5',roughness:.3,envMap,envMapIntensity:.6});
  add(iron,thick(sole(1),.2,.08),chrome,0,.2,0).rotation.x=-PI/2;add(iron,thick(sole(.9),1.3,.35),teal,0,1.25,0).rotation.x=-PI/2;add(iron,thick(sole(.62),.7,.4),white,-.3,2.5,0).rotation.x=-PI/2;tube(iron,[[-3.5,2.2,0],[-3.9,4.2,0],[-2.6,5.2,0],[1,5,0],[2.7,3.9,0],[3.1,2.4,0]],.55,teal,30);
  // its cord: out of the heel, loose over the board, down over the edge, a slack coil on the carpet and the plug
  const flex=std({color:'#e9e7df',roughness:.55});tube(iron,[[-4.1,3.3,0],[-5,3.45,0],[-6,3.3,.05]],.24,std({color:'#8f979b',roughness:.6}),10);
  const run=[[-21.1,39.5,1.95],[-22.3,38.6,2.6],[-22.9,37,3.3],[-22.4,36.15,4.3],[-23.6,36.12,5],[-25.2,36.12,4.4],[-26.5,35.95,3.7],[-27.05,35.1,3.5],[-27.1,31,3.5],[-26.9,22,3.3],[-27,12,3.2],[-27.2,5,3],[-27.4,1.3,2.8]];
  for(let i=0;i<=26;i++){const a=i*.52,q=4.1-.04*i+.35*Math.sin(i*1.7);run.push([-23.2-q*Math.cos(a+.1),.2+.012*i,3+q*1.05*Math.sin(a+.1)]);}
  run.push([-21.4,.45,-1],[-22.6,.25,-3.4],[-24.4,.2,-4.6],[-26.4,.45,-4.9]);   // the coil lies clear of the foot of the board
  const cord=new T.CatmullRomCurve3(run.map(p=>new T.Vector3(...p)),false,'centripetal');add(press,new T.TubeGeometry(cord,420,.13,7),flex);
  const plug=new T.Group();press.add(plug);plug.position.set(-26.2,.55,-4.9);plug.rotation.y=PI+.1;const pb=add(plug,new T.CylinderGeometry(.62,.36,1.5,16),flex,.6,0,0);pb.rotation.z=-PI/2;for(const z of[-.26,.26])box(plug,.75,.3,.07,chrome,1.7,0,z);

  /* grey office chair */
  const chair=piece(),grey=std({color:'#3b3d43',roughness:.55,envMap,envMapIntensity:.35}),back=new T.BoxGeometry(17.9,19.4,1.5,20,20,4),bp=back.attributes.position;for(let i=0;i<bp.count;i++){let x=bp.getX(i),y=bp.getY(i),z=bp.getZ(i);const e=Math.hypot(Math.max(0,Math.abs(x)-4.5),Math.max(0,Math.abs(y)-5.25)),m=Math.max(Math.abs(x)-4.5,Math.abs(y)-5.25);if(Math.abs(x)>4.5&&Math.abs(y)>5.25){x=Math.sign(x)*(4.5+(Math.abs(x)-4.5)*m/e);y=Math.sign(y)*(5.25+(Math.abs(y)-5.25)*m/e);}const q=1-.05*(1-Math.sqrt(Math.max(0,1-(z/.75)**2)));x*=q;y*=q;bp.setXYZ(i,x,y,z+2.6*(x/8.5)**2-.9*(y/9)**2);}back.computeVertexNormals();
  const seat=thick(round(19,18,5),1.6,.9);add(chair,seat,grey,0,18.6,0).rotation.x=-PI/2;const b=add(chair,back,grey,0,31,-9.6);b.rotation.x=-.1;
  const net=canvas(64,64,g=>{g.fillStyle='#75787e';g.fillRect(0,0,64,64);g.fillStyle='#2a2c31';for(let y=0;y<8;y++)for(let x=0;x<8;x++){g.beginPath();g.arc(x*8+(y%2)*4+2,y*8+4,2.5,0,7);g.fill();}});net.repeat.set(5,5);
  for(const f of[-1,1]){const q=new T.PlaneGeometry(12.6,13.4,14,14),v=q.attributes.position;for(let i=0;i<v.count;i++){let x=v.getX(i)/6.3,y=v.getY(i)/6.7;const e=Math.max(1,Math.hypot(Math.max(0,Math.abs(x)-.6),Math.max(0,Math.abs(y)-.6))/.4);if(e>1){x=Math.sign(x)*(.6+(Math.abs(x)-.6)/e);y=Math.sign(y)*(.6+(Math.abs(y)-.6)/e);}const X=x*6.3,Y=y*6.7+.6;v.setXYZ(i,X,Y,2.6*(X/8.5)**2-.9*(Y/9)**2+f*.82);}q.computeVertexNormals();const o=new T.Mesh(q,std({map:net,roughness:.9,side:T.DoubleSide}));b.add(o);}tube(chair,[[0,17.4,-3],[0,17.6,-9.6],[0,20.5,-11.4],[0,29,-11.4]],.75,dark,20);
  add(chair,new T.CylinderGeometry(1.1,1.1,9,18),chrome,0,12.6,0);add(chair,new T.CylinderGeometry(1.6,1.8,3,18),chrome,0,7.4,0);for(let i=0;i<5;i++){const a=i*PI*.4+.3,c=Math.cos(a),d=Math.sin(a);tube(chair,[[c,7.4,d],[c*6,6.4,d*6],[c*11.4,3.6,d*11.4]],.62,chrome,14);
    // caster: stem under the end of the leg, cover, two wheels
    add(chair,new T.SphereGeometry(.78,14,10),chrome,c*11.4,3.6,d*11.4);stick(chair,[c*11.4,3.7,d*11.4],[c*11.4,1.7,d*11.4],.42,steel);const w=new T.Group();chair.add(w);w.position.set(c*11.4,1.25,d*11.4);w.rotation.y=-a+[.5,-.7,.9,.2,-.4][i];
    for(const z of[-.62,.62]){const o=add(w,new T.CylinderGeometry(1.25,1.25,.62,20),dark,0,0,z);o.rotation.x=PI/2;}const cap=add(w,new T.CylinderGeometry(1.42,1.42,1.5,20,1,false,0,PI),dark,0,.12,0);cap.rotation.set(PI/2,PI/2,0);box(w,.5,1.5,.5,dark,0,.5,0);}

  // the teddy bear she sewed, sitting on it
  const ted=bear(T);ted.position.set(0,19.96,-4.95);ted.rotation.set(-.06,0,0,'YXZ');chair.add(ted);
  /* her blue flowered sewing basket, standing on a wicker one */
  const cane=(a,b,c)=>canvas(256,128,g=>{g.fillStyle=c;g.fillRect(0,0,256,128);for(let r=0;r<8;r++)for(let i=-1;i<9;i++){const x=i*32+(r%2)*16,y=r*16,l=g.createLinearGradient(0,y,0,y+15);l.addColorStop(0,a);l.addColorStop(.45,b);l.addColorStop(1,a);g.fillStyle=l;g.beginPath();g.ellipse(x+16,y+7.5,17,7,0,0,7);g.fill();}});
  const kit=piece(),tan=std({map:cane('#b08a52','#dcbb80','#6d4f28'),roughness:.85}),navy=std({map:cane('#1d2c54','#34487c','#0f1730'),roughness:.7});
  const bloom=canvas(512,340,g=>{g.fillStyle='#f4f5f3';g.fillRect(0,0,512,340);const petal=(x,y,a,l,w,c)=>{g.save();g.translate(x,y);g.rotate(a);g.fillStyle=c;g.beginPath();g.moveTo(0,0);g.quadraticCurveTo(l*.5,-w,l,0);g.quadraticCurveTo(l*.5,w,0,0);g.fill();g.restore();};
    for(let i=0;i<24;i++){const x=rnd()*512,y=rnd()*340,c=['#26407f','#3f62a8','#6f8dc4'][i%3],a0=rnd()*6;if(i%2)for(let k=0;k<5;k++)petal(x,y,a0+k*1.257,34,17,c);else{g.strokeStyle=c;g.lineWidth=3;g.beginPath();g.moveTo(x,y);g.lineTo(x+70*Math.cos(a0),y+70*Math.sin(a0));g.stroke();for(let k=1;k<5;k++)for(const e of[-.7,.7])petal(x+k*15*Math.cos(a0),y+k*15*Math.sin(a0),a0+e,26,9,c);}if(i%2){g.fillStyle='#f4f5f3';g.beginPath();g.arc(x,y,5,0,7);g.fill();}}});
  const cloth=std({map:bloom,roughness:.9});
  box(kit,16,5.6,11,tan,0,2.8,0);box(kit,14.6,6.4,10,navy,0,8.8,0);box(kit,14.7,2,10.1,cloth,0,8.6,0);const lid=add(kit,thick(round(14.4,9.8,.9),1,.4),new T.MeshStandardMaterial({color:'#fff',roughness:.9}),0,12.9,0);lid.rotation.x=-PI/2;bloom.repeat.set(1,1);
  const top=add(kit,new T.PlaneGeometry(14.6,10),cloth,0,13.83,0);top.rotation.x=-PI/2;top.castShadow=false;box(kit,1.2,2.6,.2,cloth,0,11.6,5.2);tube(kit,[[-7.6,9,0],[-7.7,15,0],[-6.6,17.6,0],[0,18,0],[6.6,17.6,0],[7.7,15,0],[7.6,9,0]],.35,std({color:'#1f2f58',roughness:.45}),40);

  // Real quilted cloth: the lines are stitches, everything between them puffs up. Returns a normal map.
  function puffed(w,h,sew,deep=5){
    const c=document.createElement('canvas');c.width=w;c.height=h;const g=c.getContext('2d',{willReadFrequently:true});g.fillStyle='#000';g.fillRect(0,0,w,h);g.strokeStyle='#fff';g.lineWidth=2.4;g.lineCap=g.lineJoin='round';sew(g);
    const src=g.getImageData(0,0,w,h).data,n=w*h,base=new Float32Array(n);for(let i=0;i<n;i++)base[i]=src[i*4]/255;
    const blur=(a,r)=>{let b=a;for(let pass=0;pass<2;pass++){const t=new Float32Array(n),o=new Float32Array(n),k=2*r+1;
      for(let y=0;y<h;y++){let v=0;for(let x=-r;x<=r;x++)v+=b[y*w+Math.min(w-1,Math.max(0,x))];for(let x=0;x<w;x++){t[y*w+x]=v/k;v+=b[y*w+Math.min(w-1,x+r+1)]-b[y*w+Math.max(0,x-r)];}}
      for(let x=0;x<w;x++){let v=0;for(let y=-r;y<=r;y++)v+=t[Math.min(h-1,Math.max(0,y))*w+x];for(let y=0;y<h;y++){o[y*w+x]=v/k;v+=t[Math.min(h-1,y+r+1)*w+x]-t[Math.max(0,y-r)*w+x];}}b=o;}return b;};
    const near=blur(base,2),mid=blur(base,6),raw=new Float32Array(n);for(let i=0;i<n;i++)raw[i]=rnd();const soft=blur(raw,5),fine=blur(raw,2),H=new Float32Array(n);
    for(let i=0;i<n;i++)H[i]=-deep*(1-Math.exp(-(near[i]*1.5+mid[i]*2.6)))+(soft[i]-.5)*16*(.35+Math.min(1,mid[i]*4))+(fine[i]-.5)*2.4;   // plus the little puckers beside the stitches
    const out=g.createImageData(w,h);for(let y=0;y<h;y++)for(let x=0;x<w;x++){const i=y*w+x,dx=(H[y*w+Math.min(w-1,x+1)]-H[y*w+Math.max(0,x-1)])*.5,dy=(H[Math.min(h-1,y+1)*w+x]-H[Math.max(0,y-1)*w+x])*.5,m=1/Math.hypot(dx,dy,1);out.data[i*4]=(-dx*m*.5+.5)*255;out.data[i*4+1]=(dy*m*.5+.5)*255;out.data[i*4+2]=(m*.5+.5)*255;out.data[i*4+3]=255;}
    g.putImageData(out,0,0);const t=new T.CanvasTexture(c);t.anisotropy=8;return t;}
  // a small quilt hanging from two pins: soft edges, a little sag and wave
  function wallQuilt(to,w,h,map,normalMap,seed){
    const g=new T.BoxGeometry(w,h,.55,26,30,2),q=g.attributes.position,uv=g.attributes.uv;for(let i=0;i<q.count;i++){const x=q.getX(i),y=q.getY(i),z=q.getZ(i),u=x/w*2,v=.5-y/h,e=Math.max(Math.abs(u),Math.abs(y/h*2)),edge=Math.max(0,(e-.9)/.1);
      q.setXYZ(i,x*(1-.012*Math.sin(v*PI))+.1*Math.sin(v*9+seed)*Math.abs(u),y-.32*Math.sin((u+1)*PI/2)*(1-v)-.1*v*Math.sin(u*5+seed),z*(1-.45*edge*edge)+(.28*Math.sin(u*3.4+seed)+.3*Math.sin(u*2+v*4+seed*2))*v+.55*v*v*Math.abs(u)+.35);}
    for(let i=0;i<uv.count;i++)if(Math.abs(g.attributes.normal.getZ(i))<.5)uv.setXY(i,.008,.008);g.computeVertexNormals();
    const o=add(to,g,std({map,normalMap,normalScale:new T.Vector2(1.25,1.25),roughness:.95}));for(const e of[-1,1]){const k=new T.Mesh(new T.SphereGeometry(.24,10,8),chrome);k.position.set(e*w*.43,h/2-.15,.95);o.add(k);}return o;}

  /* on the wall */
  const wall=piece(),yin=new T.Group(),sign=new T.Group(),drape=new T.Group();wall.add(yin,sign,drape);wall.position.z=WALL;
  const taiji=canvas(512,512,g=>{g.fillStyle='#16283f';g.fillRect(0,0,512,512);const batik=(a,n,o)=>{for(let i=0;i<n;i++){g.fillStyle=a[rnd()*a.length|0];g.globalAlpha=o*rnd();const x=rnd()*512,y=rnd()*512,r=8+rnd()*34;g.beginPath();g.ellipse(x,y,r,r*.35,rnd()*3,0,7);g.fill();}g.globalAlpha=1;},D=['#2f5b73','#1e3c5c','#4a8090','#0f1c30'],L=['#eef2ee','#a9bcc0','#c9d6d0','#8fa6ad'];batik(D,420,.6);
    const pale=()=>{g.fillStyle='#c4d0cf';g.fillRect(0,0,512,512);batik(L,420,.6);g.strokeStyle='rgba(70,96,106,.4)';g.lineWidth=1.4;for(let r=12;r<420;r+=11){g.beginPath();g.arc(256,256,r,0,7);g.stroke();}};
    g.save();g.beginPath();g.moveTo(0,0);g.lineTo(256,0);g.lineTo(256,512);g.lineTo(0,512);g.clip();pale();g.restore();const R=206;g.save();g.beginPath();g.arc(256,256,R,0,7);g.clip();g.fillStyle='#16283f';g.fillRect(0,0,512,512);batik(D,300,.6);
    g.save();g.beginPath();g.arc(256,256,R,-PI/2,PI/2);g.arc(256,256+R/2,R/2,PI/2,PI*1.5);g.arc(256,256-R/2,R/2,PI/2,-PI/2,true);g.clip();pale();g.restore();g.save();g.beginPath();g.arc(256,256-R/2,R*.24,0,7);g.clip();pale();g.restore();g.fillStyle='#16283f';g.beginPath();g.arc(256,256+R/2,R*.24,0,7);g.fill();g.restore();g.strokeStyle='#0f1a28';g.lineWidth=20;g.strokeRect(5,5,502,502);});
  const ring=(g,x,y,r)=>{g.beginPath();g.arc(x,y,r,0,7);g.stroke();},small=wallQuilt(yin,25,25,taiji,puffed(512,512,g=>{g.lineWidth=2.2;for(let q=20;q<370;q+=21)ring(g,256,256,q);g.lineWidth=4;ring(g,256,256,206);ring(g,256,153,49);ring(g,256,359,49);g.beginPath();g.arc(256,359,103,PI/2,PI*1.5);g.arc(256,153,103,PI/2,-PI/2,true);g.stroke();g.strokeRect(17,17,478,478);},5.5),1);small.rotation.z=.012;
  // three little wall quilts: lighthouse, pin cushion, spool
  const mini=f=>canvas(260,360,g=>{f(g);g.strokeStyle='#1c1a20';g.lineWidth=30;g.strokeRect(9,9,242,342);g.strokeStyle='rgba(255,255,255,.14)';g.lineWidth=1.5;g.setLineDash([5,4]);g.strokeRect(20,20,220,320);g.setLineDash([]);});
  const patch=(g,dim)=>{const cols=['#f3e7d0','#efd9c4','#e9e2ee','#dfe9dc','#f6efe2'],low=['#3c2a4a','#7a2f3f','#2f5548','#8a5a2a','#27406b'];for(let y=0;y<9;y++)for(let x=0;x<7;x++){const deep=dim(x,y);g.fillStyle=(deep?low:cols)[rnd()*5|0];g.fillRect(x*38,y*40,38,40);for(let k=0;k<7;k++){g.fillStyle=['#d9566b','#6f9a5a','#e4b04a','#5f83b8','#c98bb0'][rnd()*5|0];g.beginPath();g.arc(x*38+rnd()*38,y*40+rnd()*40,1.6+rnd()*3.4,0,7);g.fill();}}};
  const line=(g,w,c)=>{g.strokeStyle=c||'#15161c';g.lineWidth=w;g.lineJoin=g.lineCap='round';};
  const arts=[mini(g=>{const k=g.createLinearGradient(0,0,0,360);k.addColorStop(0,'#5c9fd6');k.addColorStop(1,'#a9d3ea');g.fillStyle=k;g.fillRect(0,0,260,360);g.fillStyle='#4f8a48';g.beginPath();g.moveTo(0,262);g.quadraticCurveTo(130,236,260,258);g.lineTo(260,310);g.lineTo(0,310);g.fill();g.fillStyle='#2f6d8f';g.fillRect(0,304,260,60);line(g,6);g.beginPath();g.moveTo(0,262);g.quadraticCurveTo(130,236,260,258);g.moveTo(0,306);g.quadraticCurveTo(90,290,150,308);g.quadraticCurveTo(210,322,260,304);g.stroke();
      const tower=(a,b,c)=>{const w=y=>24+(y-110)*.1;g.fillStyle=c;g.beginPath();g.moveTo(130-w(a),a);g.lineTo(130+w(a),a);g.lineTo(130+w(b),b);g.lineTo(130-w(b),b);g.closePath();g.fill();g.stroke();};tower(112,160,'#f6f3ea');tower(160,212,'#a3243a');tower(212,258,'#f6f3ea');g.fillStyle='#ffd65c';g.fillRect(114,80,32,30);g.strokeRect(114,80,32,30);g.fillStyle='#a3243a';g.beginPath();g.moveTo(106,80);g.lineTo(130,52);g.lineTo(154,80);g.closePath();g.fill();g.stroke();line(g,5);for(const e of[-1,1])for(const t of[-22,0,22]){g.beginPath();g.moveTo(130+e*34,92+t*.35);g.lineTo(130+e*86,90+t*1.4);g.stroke();}}),
    mini(g=>{patch(g,(x,y)=>y>5||x<1);g.fillStyle='#c62838';g.beginPath();g.ellipse(130,226,74,60,0,0,7);g.fill();line(g,4,'#8d1524');for(const w of[24,52]){g.beginPath();g.ellipse(130,226,w,60,0,0,7);g.stroke();}g.fillStyle='#3f7d3c';for(let i=0;i<6;i++){g.save();g.translate(130,172);g.rotate(i*1.047+.3);g.beginPath();g.ellipse(17,0,20,7,0,0,7);g.fill();g.restore();}[['#f4c43a',84,120],['#3f7fd0',112,98],['#f3f3f3',140,90],['#e35d92',166,104],['#58b26a',186,130]].forEach(([c,x,y])=>{line(g,2.4,'#5a5d66');g.beginPath();g.moveTo(x,y);g.lineTo(130+(x-130)*.5,184);g.stroke();g.fillStyle=c;g.beginPath();g.arc(x,y,7,0,7);g.fill();});}),
    mini(g=>{patch(g,(x,y)=>x+y<3||x+y>12);g.fillStyle='#c99b62';for(const y of[112,246]){g.beginPath();g.ellipse(130,y,58,15,0,0,7);g.fill();line(g,3,'#7d572c');g.stroke();}g.fillStyle='#2f62b5';g.fillRect(84,122,92,118);for(let y=126;y<240;y+=7){line(g,2,y%2?'#6f97dc':'#1e468c');g.beginPath();g.moveTo(84,y);g.quadraticCurveTo(130,y+9,176,y);g.stroke();}line(g,4,'#2f62b5');g.beginPath();g.moveTo(176,150);g.bezierCurveTo(232,130,226,80,176,74);g.bezierCurveTo(120,66,96,62,70,82);g.stroke();line(g,4,'#c8ccd2');g.beginPath();g.moveTo(70,82);g.lineTo(200,58);g.stroke();})];
  const bound=g=>{g.lineWidth=3.4;g.strokeRect(24,24,212,312);g.lineWidth=2.4;},grid=g=>{for(let x=38;x<260;x+=38){g.beginPath();g.moveTo(x,24);g.lineTo(x,336);g.stroke();}for(let y=40;y<360;y+=40){g.beginPath();g.moveTo(24,y);g.lineTo(236,y);g.stroke();}},clear=(g,f)=>{g.fillStyle='#000';g.beginPath();f();g.fill();g.lineWidth=4;g.beginPath();f();g.stroke();g.lineWidth=2.4;};
  const sewn=[g=>{for(let y=44;y<262;y+=19){g.beginPath();for(let x=24;x<=236;x+=6)x>24?g.lineTo(x,y+5*Math.sin(x/21+y)):g.moveTo(x,y+5*Math.sin(x/21+y));g.stroke();}clear(g,()=>{g.moveTo(106,80);g.lineTo(130,52);g.lineTo(154,80);g.lineTo(146,110);g.lineTo(169,258);g.lineTo(91,258);g.lineTo(114,110);g.closePath();});for(const y of[80,111,160,212]){g.beginPath();g.moveTo(98,y);g.lineTo(162,y);g.stroke();}for(const y of[258,274,290,306,322]){g.beginPath();g.moveTo(24,y);g.bezierCurveTo(90,y-14,160,y+10,236,y-2);g.stroke();}bound(g);},
    g=>{grid(g);clear(g,()=>g.ellipse(130,226,76,62,0,0,7));for(const w of[24,52]){g.beginPath();g.ellipse(130,226,w,60,0,0,7);g.stroke();}for(let i=0;i<6;i++){g.beginPath();g.moveTo(130,172);g.lineTo(130+36*Math.cos(i*1.047+.3),172+36*Math.sin(i*1.047+.3));g.stroke();}bound(g);},
    g=>{grid(g);clear(g,()=>{g.rect(82,120,96,122);});for(const y of[112,246])clear(g,()=>g.ellipse(130,y,59,16,0,0,7));for(let y=140;y<232;y+=15){g.beginPath();g.moveTo(84,y);g.quadraticCurveTo(130,y+9,176,y);g.stroke();}bound(g);}];
  const minis=arts.map((t,i)=>{const o=wallQuilt(wall,13,18,t,puffed(260,360,sewn[i],4.6),i*2.1);o.rotation.z=[-.015,.01,-.008][i];return o;});
  const plaque=canvas(512,400,g=>{g.fillStyle='#b08a62';g.fillRect(0,0,512,400);for(let i=0;i<130;i++){g.strokeStyle=`rgba(${rnd()<.6?'96,64,36':'214,180,138'},${.06+rnd()*.14})`;g.lineWidth=1+rnd()*2;const y=rnd()*400;g.beginPath();g.moveTo(0,y);g.bezierCurveTo(170,y+6,340,y-6,512,y);g.stroke();}g.fillStyle='#2a1c12';g.textAlign='center';g.font='italic 700 86px "Segoe Script","Snell Roundhand","Dancing Script",Georgia,serif';g.fillText('Sewing',236,112);g.font='italic 700 52px "Segoe Script","Snell Roundhand","Dancing Script",Georgia,serif';g.fillText('is my',392,212);g.font='700 60px Georgia,serif';g.fillText('- THERAPY -',256,366);});plaque.repeat.set(1/17,1/13.3);
  const w=new T.Shape();w.moveTo(0,0);w.lineTo(17,0);w.lineTo(17,3.5);w.lineTo(15.8,3.7);w.lineTo(15.8,8.6);w.lineTo(17,9);w.lineTo(17,11.4);w.lineTo(15.8,11.8);w.quadraticCurveTo(15,13,13.4,13);w.lineTo(3,13);w.quadraticCurveTo(1,13,1,11);w.lineTo(1,6.8);w.lineTo(2.2,5.8);w.lineTo(3.6,5.8);w.lineTo(3.9,7.8);w.quadraticCurveTo(5,8.6,9,8.4);w.quadraticCurveTo(10.8,8,10.8,3.7);w.lineTo(0,3.5);w.closePath();
  add(sign,thick(w,.5,.08),std({map:plaque,roughness:.75}),-8.5,-6.5,.5);tube(sign,[[-5,6.4,.4],[-5.6,9,.4],[-2,12.6,.4],[0,14.4,.3],[2,12.4,.4],[5.8,9.4,.4],[5.2,6.4,.4]],.12,dark,40);
  const silk=canvas(512,640,g=>{g.fillStyle='#a5d3dc';g.fillRect(0,0,512,640);for(let i=0;i<9;i++){const x=i*62+10,p=rnd()*6,n=4+(i%3)*2,a=16+rnd()*16;for(let k=0;k<n;k++){g.strokeStyle=k%2?'rgba(255,255,255,.95)':'rgba(214,230,234,.95)';g.lineWidth=1.8;g.beginPath();for(let y=0;y<=640;y+=8){const q=x+Math.sin(y/88+p)*a+k*4.4*(.35+.65*Math.abs(Math.sin(y/88+p+.8)));y?g.lineTo(q,y):g.moveTo(q,y);}g.stroke();}}});
  const cg=new T.PlaneGeometry(38,50,110,8),cp=cg.attributes.position;for(let i=0;i<cp.count;i++){const x=cp.getX(i),y=cp.getY(i)/50+.5;cp.setZ(i,1.55*Math.sin(x*1.02)*(.75+.3*(1-y))+.4*Math.sin(x*.43+y*2));cp.setX(i,x*(1+.03*(1-y)));}cg.computeVertexNormals();
  add(drape,cg,std({map:silk,roughness:.5,side:T.DoubleSide}),0,-25,3.6);stick(drape,[-22,-1.6,3.6],[22,-1.6,3.6],.5,steel);for(const e of[-1,1]){for(let k=0;k<4;k++){const o=add(drape,new T.TorusGeometry(1.2,.13,6,20),steel,e*23.2,-1.6,3.6);o.rotation.y=k*PI/4;}stick(drape,[e*20.6,-1.6,0],[e*20.6,-1.6,3.6],.35,steel);}
  for(let k=0;k<12;k++){const x=-17.2+k*3.08;const o=add(drape,new T.TorusGeometry(.95,.2,8,20),chrome,x,-1.6,3.6);o.rotation.y=PI/2-.35*(k%2?1:-1);}

  // side: is there space next to the quilt? half: half its width. low: its bottom edge. gap: from there to the floor. see: half the visible width at the quilt. d: how far away the viewer is
  function place(side,half,low,gap,see,d,phone){
    all.position.y=low-gap;const tall=gap>.9,k=(d-WALL)/d,near=(half+.08)*k;
    chair.visible=lamp.visible=wall.visible=desk.visible=press.visible=side||tall||phone;kit.visible=true;
    if(side){
      press.position.set(-half-.4,0,-.06);press.rotation.y=1.12;desk.position.set(near+.42,0,WALL+.235);desk.rotation.y=0;chair.position.set(near+.66,0,-.78);chair.rotation.y=-.42;ted.rotation.y=0;
      kit.position.set(-near-.14,0,WALL+.3);kit.rotation.y=.2;
      yin.position.set(-near*50-17,56,0);sign.position.set(-near*50-44,57,0);minis.forEach((o,i)=>{o.position.set(-near*50-12-i*18.5,83+(i%2?-2.5:0),0);});sign.visible=see*k>near+1.02;minis[2].visible=see*k>near+1.1;drape.position.set((near+.5)*50,86,0);}
    else if(tall){desk.position.set(-see+.5,0,-.42);desk.rotation.y=.22;press.position.set(see-.45,0,-.04);press.rotation.y=2.05;chair.position.set(-see*(d-.72)/d+.205,0,.72);chair.rotation.y=.86;ted.rotation.y=-.36;kit.position.set(see-.5,0,-.75);kit.rotation.y=-.25;
const e=see*k*50;minis.forEach((o,i)=>o.position.set(e-[10,14,9.5][i],110-i*22.5,0));yin.position.set(-e+14.5,53,0);sign.position.set(-e-17,101,0);drape.position.set(e+25,112,0);sign.visible=true;}   // the last three show when you pinch out
    else if(phone){   // a short phone: everything stands back against the wall, behind the biggest quilts, so nothing touches when they turn
      const r=see*k,e=r*50;desk.position.set(-r+.5,0,WALL+.27);desk.rotation.y=.06;chair.position.set(-r+.36,0,-.98);chair.rotation.y=.62;ted.rotation.y=-.3;press.position.set(r-.56,0,WALL+.3);press.rotation.y=PI-.2;kit.position.set(r-.5,0,WALL+.22);kit.rotation.y=-.2;
      minis.forEach((o,i)=>o.position.set(e-[10,14,9.5][i],114-i*21,0));yin.position.set(-e+14.5,80,0);sign.position.set(-e-17,101,0);drape.position.set(e+25,112,0);sign.visible=true;}
    else{const x=Math.min(half-.17,see-.22);kit.position.set(-x,0,0);kit.rotation.y=.3;}
  }
  return{all,place};
}
