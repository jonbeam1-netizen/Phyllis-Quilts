// One of the teddy bears Phyllis sews from Christmas Hawaiian shirts. Built in real inches: about 17 tall, sitting, y = 0 is the seat, +z is where it looks.
// Every piece of cloth is its own panel, pulled in along the seams. The prints are drawn here, no photo is used.
export function bear(T){
  const all=new T.Group(),PI=Math.PI,{sin,cos,exp,min,max,abs,hypot,sqrt,pow}=Math;
  let s=4711;const rnd=()=>(s=(s*16807)%2147483647)/2147483647,rr=(a,b)=>a+(b-a)*rnd(),pick=a=>a[rnd()*a.length|0];   // its own dice, so the room does not change
  const mix=(a,b,t)=>a+(b-a)*t,norm=v=>{const l=hypot(...v)||1;return[v[0]/l,v[1]/l,v[2]/l];},cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],far=(a,b)=>hypot(a[0]-b[0],a[1]-b[1],a[2]-b[2]),smooth=(a,b,x)=>{x=min(1,max(0,(x-a)/(b-a)));return x*x*(3-2*x);};

  /* ---------- three sheets of cloth: head, body, limbs ---------- */
  const SIZE=1024,sheets=[0,1,2].map(()=>{const c=document.createElement('canvas');c.width=c.height=SIZE;const h=document.createElement('canvas');h.width=h.height=SIZE/2;const g=c.getContext('2d'),q=h.getContext('2d',{willReadFrequently:true});g.fillStyle='#d9d0bd';g.fillRect(0,0,SIZE,SIZE);q.fillStyle='#808080';q.fillRect(0,0,SIZE/2,SIZE/2);q.scale(.5,.5);g.lineCap=g.lineJoin=q.lineCap=q.lineJoin='round';return{c,h,g,q,pos:[],nor:[],uv:[],col:[],ix:[]};});

  // One panel. f(a,b) gives a point and the way out, a and b run 0..1. seam: which sides are sewn. at: its place on the sheet (x, y, wide, high, pixels per inch, middle u, middle v)
  function panel(sheet,f,na,nb,{seam={},uv,at,art,wrap=false,ao,move,deep=.17}){
    const S=sheets[sheet],[X,Y,W,H,K,U=0,V=0]=at,g=S.g,q=S.q,px=(u,v)=>[X+W/2+(u-U)*K,Y+H/2-(v-V)*K];
    g.save();g.beginPath();g.rect(X,Y,W,H);g.clip();g.translate(X+W/2-U*K,Y+H/2+V*K);g.scale(K,-K);art(g);g.restore();
    const sides=[seam.a0&&((a,b)=>[0,b]),seam.a1&&((a,b)=>[1,b]),seam.b0&&((a,b)=>[a,0]),seam.b1&&((a,b)=>[a,1])].filter(Boolean);
    const point=(a,b)=>{const[p,o]=f(a,b);let d=9;for(const e of sides)d=min(d,far(p,f(...e(a,b))[0]));
      const lump=.075*sin(p[0]*1.25+p[1]*.7+1)*sin(p[1]*1.4-p[2]*.8+2)+.04*sin(p[0]*2.3-p[2]*1.9)*sin(p[1]*2.1+p[0]),k=-deep*exp(-d/.17)-.09*exp(-d/.8)+lump;return[p[0]+o[0]*k,p[1]+o[1]*k,p[2]+o[2]*k];};
    // more points close to a seam, where the cloth dips
    const ease=(t,lo,hi)=>lo&&hi?.5-.5*cos(PI*t)*(1-.16*sin(PI*t)**2):hi?1-pow(1-t,1.55):lo?pow(t,1.55):t,first=S.pos.length/3,E=.006;let turn=0;
    for(let i=0;i<=na;i++)for(let j=0;j<=nb;j++){const a=ease(i/na,seam.a0,seam.a1),b=ease(j/nb,seam.b0,seam.b1),p=point(a,b),o=f(max(a,.004),b)[1],clip=x=>min(1,max(0,x));
      const a2=max(a,.012),l=point(clip(a2-E),b),r=point(clip(a2+E),b),d=wrap?point(a2,b-E):point(a2,clip(b-E)),u=wrap?point(a2,b+E):point(a2,clip(b+E));
      let n=norm(cross([r[0]-l[0],r[1]-l[1],r[2]-l[2]],[u[0]-d[0],u[1]-d[1],u[2]-d[2]]));if(dot(n,o)<0){n=n.map(x=>-x);turn--;}else turn++;
      const P=new T.Vector3(...p),N=new T.Vector3(...n);if(move){P.applyMatrix4(move);N.transformDirection(move);}
      S.pos.push(P.x,P.y,P.z);S.nor.push(N.x,N.y,N.z);const[x,y]=px(...uv(a,b));S.uv.push(x/SIZE,1-y/SIZE);const c=ao?ao(p,a,b):1;S.col.push(c,c,c*.995+.005);}
    for(let i=0;i<na;i++)for(let j=0;j<nb;j++){const m=first+i*(nb+1)+j,n=m+nb+1;turn>0?S.ix.push(m,n,m+1,m+1,n,n+1):S.ix.push(m,m+1,n,m+1,n+1,n);}
    // along the seams: a breath of shade, and small gathers in the cloth
    g.save();q.save();for(const c of[g,q]){c.beginPath();c.rect(X,Y,W,H);c.clip();}
    for(const e of sides){const pts=[],ins=[];for(let i=0;i<=90;i++){const t=i/90,[a,b]=e(t,t),v=px(...uv(a,b)),w=px(...uv(mix(a,.5,.12),wrap?b:mix(b,.5,.12))),l=hypot(w[0]-v[0],w[1]-v[1])||1;pts.push(v);ins.push([(w[0]-v[0])/l,(w[1]-v[1])/l]);}
      for(const[w,o]of[[.34,.07],[.2,.1],[.09,.2]]){g.strokeStyle=`rgba(28,26,44,${o})`;g.lineWidth=w*K;g.beginPath();pts.forEach((p,i)=>i?g.lineTo(...p):g.moveTo(...p));g.stroke();}
      let run=0;for(let i=1;i<pts.length;i++){run+=hypot(pts[i][0]-pts[i-1][0],pts[i][1]-pts[i-1][1])/K;if(run<.17)continue;run=rr(-.12,.05);const l=rr(.22,.85)*K,z=rr(-.35,.35),[dx,dy]=ins[i],[x,y]=pts[i];
        q.lineWidth=rr(.05,.11)*K;q.strokeStyle=`rgba(0,0,0,${rr(.25,.75)})`;q.beginPath();q.moveTo(x,y);q.lineTo(x+(dx-dy*z)*l*.5,y+(dy+dx*z)*l*.5);q.stroke();q.lineWidth*=.6;q.strokeStyle=`rgba(0,0,0,${rr(.12,.35)})`;q.beginPath();q.moveTo(x,y);q.lineTo(x+(dx-dy*z)*l,y+(dy+dx*z)*l);q.stroke();}}
    g.restore();q.restore();}

  /* ---------- drawing tools, all in inches ---------- */
  const C={navy:'#2b3c66',deep:'#202c4e',mid:'#4f6d93',soft:'#8fabbd',pale:'#c2cfd4',cream:'#e4dccb',white:'#ece7db',sepia:'#6b4f2e',dark:'#38291a',gold:'#b48f4e',straw:'#d3b478',peach:'#eec48c',hib:'#f2dba2',vein:'#d8743f',red:'#a93a33',wine:'#7d2a2a',green:'#4d7248',leaf:'#6f9367',teal:'#5f9a9c',skin:'#dfab7f'};
  const fill=(g,c,w=30)=>{g.fillStyle=c;g.fillRect(-w,-w,w*2,w*2);};
  const curve=(g,p,shut)=>{const n=p.length;g.beginPath();if(shut){g.moveTo((p[n-1][0]+p[0][0])/2,(p[n-1][1]+p[0][1])/2);for(let i=0;i<n;i++){const b=p[(i+1)%n];g.quadraticCurveTo(p[i][0],p[i][1],(p[i][0]+b[0])/2,(p[i][1]+b[1])/2);}g.closePath();}else{g.moveTo(...p[0]);for(let i=1;i<n-1;i++)g.quadraticCurveTo(p[i][0],p[i][1],(p[i][0]+p[i+1][0])/2,(p[i][1]+p[i+1][1])/2);g.lineTo(...p[n-1]);}};
  const line=(g,c,w,p)=>{g.strokeStyle=c;g.lineWidth=w;curve(g,p);g.stroke();},shape=(g,c,p,ink,w=.03)=>{curve(g,p,true);g.fillStyle=c;g.fill();if(ink){g.strokeStyle=ink;g.lineWidth=w;g.stroke();}};
  const dab=(g,c,x,y,a,b=a,r=0)=>{g.fillStyle=c;g.beginPath();g.ellipse(x,y,a,b,r,0,7);g.fill();};
  const blob=(g,c,x,y,a,b,rough=.2,n=14,ink,w)=>{const p=[];for(let i=0;i<n;i++){const t=i/n*2*PI,k=1+rr(-rough,rough);p.push([x+a*k*cos(t),y+b*k*sin(t)]);}shape(g,c,p,ink,w);};
  const at=(g,x,y,r,k,f)=>{g.save();g.translate(x,y);g.rotate(r);g.scale(k,abs(k));f(g);g.restore();};
  // a palm frond: a bent rib with hanging leaflets
  function frond(g,x,y,a,l,cols,{sag=.5,n=26,w=.045,wide=.34}={}){const rib=t=>[x+cos(a)*l*t,y+sin(a)*l*t-sag*l*t*t],pts=[0,.25,.5,.75,1].map(rib);
    for(let i=2;i<=n;i++){const t=i/n,[px,py]=rib(t),q=rib(min(1.02,t+.03)),d=Math.atan2(q[1]-py,q[0]-px),m=l*wide*pow(sin(PI*min(1,t*.86+.12)),.7);for(const e of[-1,1])for(let k=0;k<2;k++){const z=d+e*rr(.55,1.05),ml=m*rr(.65,1.1);line(g,pick(cols),w*rr(.6,1.25),[[px,py],[px+cos(z)*ml*.55,py+sin(z)*ml*.55-.02*l],[px+cos(z)*ml*.95,py+sin(z)*ml*.95-.13*l*rr(.4,1.2)]]);}}
    line(g,cols[0],w*1.3,pts);}
  function palm(g,x,y,h,cols,trunk){const top=[x,y+h];const tr=t=>[x+.1*h*sin(t*2.2)*(1-t),y+h*t];for(let i=0;i<=60;i++){const t=i/60,[a,b]=tr(t),w=h*mix(.055,.035,t);line(g,i%3?trunk[0]:trunk[1],h*.014,[[a-w,b+rr(-.02,.02)],[a,b-.03*h*.4],[a+w,b+rr(-.02,.02)]]);}
    for(const[a,l,sg]of[[1.62,.62,.1],[2.25,.72,.28],[.98,.74,.3],[2.75,.8,.5],[.42,.82,.5],[3.2,.78,.62],[-.08,.8,.62],[3.6,.66,.6],[-.5,.66,.6],[4.1,.5,.4],[-1,.5,.4]])frond(g,...top,a+rr(-.08,.08),h*l,cols,{sag:sg,n:30,w:h*.0095,wide:.3});
    for(let i=0;i<7;i++)dab(g,pick(['#8a5a2c','#5b3d20',C.vein]),top[0]+rr(-.05,.05)*h,top[1]-rr(0,.07)*h,h*.017);}
  function hibiscus(g,x,y,r,k){at(g,x,y,r,k,()=>{for(let i=0;i<5;i++)at(g,0,0,i*1.2566,1,()=>{const p=[[.06,-.04]];for(let j=0;j<=9;j++){const t=j/9*2-1;p.push([.7+.32*cos(t*1.45)+(j%2?.05:-.05)+rr(-.03,.03),t*.47*(1+.08*rr(-1,1))]);}p.push([.06,.04]);shape(g,i%2?C.hib:'#f6e4b6',p,'#d99a55',.018);
        for(const t of[-.36,-.24,-.12,0,.12,.24,.36])line(g,abs(t)<.2?C.vein:'#e6ab6a',.014+.012*rnd(),[[.1,t*.12],[.42,t*.75+rr(-.03,.03)],[rr(.66,.88),t*1.12+rr(-.04,.04)]]);dab(g,'rgba(205,80,50,.5)',.17,0,.15,.06);});
      line(g,'#c9473a',.05,[[0,0],[.22,.3],[.3,.66]]);for(let i=0;i<13;i++)dab(g,i%2?'#f0b13c':'#c9473a',.3+rr(-.1,.1),.62+rr(-.2,.14),.028);});}
  function fish(g,x,y,r,k){at(g,x,y,r,k,()=>{const ink='#2a2636';
      shape(g,'#e8b45c',[[-.75,.03],[-1.12,.36],[-1.24,.3],[-1.05,.02],[-1.26,-.3],[-1.12,-.36],[-.75,-.05]],ink,.025);for(const t of[-.22,-.1,.02,.13,.24])line(g,'#b5562f',.018,[[-.85,t*.3],[-1.13,t*1.15]]);
      const fin=[[-.62,.26]];for(let i=0;i<=8;i++)fin.push([-.6+i*.12,.42+.2*sin(i/8*PI)+(i%2?.09:0)]);fin.push([.42,.26]);shape(g,'#d9543a',fin,ink,.02);shape(g,'#e08a45',[[-.3,-.3],[-.42,-.62],[-.2,-.56],[.02,-.36]],ink,.02);shape(g,'#e08a45',[[.12,-.34],[.1,-.62],[.28,-.52],[.36,-.28]],ink,.02);
      const b=[[-.86,0],[-.6,.24],[-.1,.41],[.4,.38],[.76,.16],[.98,-.02],[.76,-.2],[.36,-.38],[-.1,-.38],[-.6,-.22]];shape(g,'#f3dc9d',b,ink,.03);g.save();curve(g,b,true);g.clip();for(let i=-6;i<=6;i++)line(g,i%2?'#4a3b34':'#c98b3e',i%2?.034:.02,[[-.9,i*.022],[-.4,i*.055],[.1,i*.068],[.5,i*.06]]);
      shape(g,'#cf4433',[[.5,.5],[.44,.12],[.52,-.14],[.42,-.5],[1.1,-.5],[1.1,.5]]);line(g,ink,.028,[[.5,.42],[.42,.14],[.52,-.12],[.42,-.42]]);line(g,'#f3dc9d',.03,[[.62,-.26],[.74,-.1],[.7,.06]]);g.restore();
      dab(g,'#f6ecd2',.68,.1,.085);dab(g,'#17151f',.69,.1,.05);line(g,ink,.024,[[.98,-.03],[.86,-.07],[.8,-.13]]);shape(g,'#f0c46c',[[.28,-.02],[.04,.1],[-.06,-.02],[.06,-.17],[.28,-.1]],ink,.02);});}
  function pineapple(g,x,y,r,k){at(g,x,y,r,k,()=>{for(let i=0;i<17;i++){const t=(i/16-.5)*2.5;shape(g,pick(['#d99e5c','#e3b375','#c98848','#eac994']),[[.74,t*.07],[1.12,t*.2+.05],[1.5-.14*t*t,t*.42],[1.12,t*.2-.06]],'#b5763c',.012);}
      const e=[];for(let i=0;i<22;i++){const t=i/22*2*PI;e.push([.93*cos(t),.68*sin(t)*(1+.05*cos(t))]);}shape(g,'#efdcb8',e,'#c48b52',.03);g.save();curve(g,e,true);g.clip();for(let i=-7;i<8;i++)for(let j=-6;j<7;j++){const a=(i+(j&1)*.5)*.165,b=j*.13;blob(g,pick(['#e2ab6c','#d9975a','#ecc791','#f5e8cd','#f7edd8']),a,b,.074,.052,.3,7);if(rnd()<.5)line(g,'#c07c42',.014,[[a-.05,b-.04],[a,b-.055],[a+.05,b-.03]]);}for(let i=-9;i<10;i++)for(const e of[-1,1])line(g,'rgba(176,112,58,.55)',.018,[[i*.165-.55,-.72*e],[i*.165,rr(-.02,.02)],[i*.165+.55,.72*e]]);g.restore();
      for(let i=0;i<34;i++){const t=rr(-2.5,1.4);if(rnd()<.8)dab(g,'#2a1f1c',.88*cos(t),-.63*sin(t),rr(.018,.045),rr(.015,.03),t);}});}
  function stocking(g,x,y,r,k,c=C.red){at(g,x,y,r,k,()=>{shape(g,c,[[-.2,.5],[-.2,.1],[-.19,-.3],[-.12,-.52],[.18,-.6],[.5,-.56],[.55,-.36],[.34,-.24],[.2,-.12],[.2,.2],[.2,.5]],C.wine,.03);line(g,'rgba(255,220,190,.35)',.05,[[-.08,.35],[-.09,0],[-.07,-.35]]);shape(g,C.white,[[-.27,.66],[-.28,.42],[0,.38],[.28,.42],[.27,.66],[0,.69]],'#a99b86',.025);line(g,'rgba(80,20,20,.4)',.03,[[.2,-.14],[.3,-.3],[.3,-.5]]);});}
  function bow(g,x,y,k){at(g,x,y,0,k,()=>{for(const e of[-1,1]){shape(g,'#cda75d',[[0,0],[e*.3,.3],[e*.56,.24],[e*.52,-.06],[e*.2,-.08]],'#80602c',.03);shape(g,'#8f6d35',[[e*.12,.03],[e*.32,.18],[e*.42,.1],[e*.3,0]]);shape(g,'#cda75d',[[0,-.02],[e*.16,-.3],[e*.5,-.52],[e*.56,-.38],[e*.3,-.16]],'#80602c',.03);}dab(g,'#dcbb76',0,.02,.11,.1);});}
  const star=(g,c,x,y,r,a=0)=>{g.fillStyle=c;g.beginPath();for(let i=0;i<10;i++){const q=i%2?r*.42:r,t=a+PI/2+i*PI/5;g.lineTo(x+q*cos(t),y+q*sin(t));}g.fill();};
  // sea: navy water, blue swells, white surf with torn edges
  function sea(g,surf,w=6,h=7){fill(g,C.navy);for(let i=0;i<16;i++)blob(g,pick(['#2f4a82','#35568c',C.deep]),rr(-w,w),rr(-h,h),rr(.8,2.2),rr(.12,.4),.4,12);
    for(const[x,y,a,b]of surf){const stroke=(c,n,lo,hi,tall)=>{for(let i=0;i<n;i++){const t=rr(-1,1),u=x+a*t,v=y+b*tall*rr(-1,1)*sqrt(1-t*t*.9),l=a*rr(.12,.34),d=rr(-.14,.14);line(g,typeof c==='string'?c:pick(c),rr(lo,hi),[[u-l,v-d],[u-l*.3,v+rr(.02,.12)],[u+l*.3,v-rr(0,.08)],[u+l,v+d]]);}};
      stroke([C.soft,C.mid],16*a,.03,.09,1.15);stroke(C.white,34*a,.05,.2,.86);stroke([C.white,'#d3dcdc','#c3d1d7'],16*a,.08,.24,.7);stroke([C.soft,'#a9bfcc',C.soft,C.mid,C.navy],9*a*b+4,.02,.055,.8);for(let i=0;i<40;i++){const t=rr(-.95,.95);dab(g,C.white,x+a*t,y-b*rr(.85,1.3)*sqrt(1-t*t),rr(.012,.035));}}}
  const hatch=(g,cols,x,y,w,h,n,l,a,k=.035)=>{for(let i=0;i<n;i++){const u=x+rr(0,w),v=y+rr(0,h),t=a+rr(-.22,.22),q=l*rr(.4,1.2);line(g,pick(cols),k*rr(.5,1.4),[[u,v],[u+cos(t)*q*.5,v+sin(t)*q*.5+.01],[u+cos(t)*q,v+sin(t)*q]]);}};
  // big garden leaves in blues and greys, the ground of many aloha shirts
  function leaves(g,ground,cols,n,w,h,flowers=0){fill(g,ground);for(let i=0;i<n;i++)at(g,rr(-w,w),rr(-h,h),rr(0,6.3),rr(1,1.75),()=>{const c=pick(cols);shape(g,c,[[0,0],[.5,.34],[1.2,.36],[2,.02],[1.2,-.3],[.5,-.3]],'rgba(240,236,220,.75)',.035);line(g,'rgba(240,236,220,.8)',.035,[[.05,0],[1,.05],[1.9,.02]]);for(let k=1;k<7;k++)for(const e of[-1,1])line(g,'rgba(240,236,220,.45)',.02,[[k*.27,.03],[k*.27+.14,e*.13],[k*.27+.24,e*.24*sin(k/7*PI)+e*.03]]);});
    for(let i=0;i<flowers;i++)at(g,rr(-w*.8,w*.8),rr(-h*.8,h*.8),rnd()*6,rr(.5,.75),()=>{for(let k=0;k<5;k++)at(g,0,0,k*1.2566,1,()=>shape(g,k%2?'#bf4640':C.red,[[0,0],[.35,.3],[.85,.28],[.95,0],[.8,-.28],[.35,-.26]],'#f0dcc4',.03));dab(g,'#efc25c',0,0,.13);});}
  function face(g,k=1){   // a small Santa face, looking at us
    shape(g,C.skin,[[-.3,.16],[-.32,-.1],[0,-.3],[.32,-.1],[.3,.16],[0,.28]],'#7a4b2e',.02);shape(g,C.white,[[-.4,.06],[-.36,-.3],[-.16,-.62],[0,-.7],[.16,-.62],[.36,-.3],[.4,.06],[.24,-.1],[0,-.07],[-.24,-.1]],'#a69a88',.022);for(let i=0;i<9;i++){const u=rr(-.26,.26);line(g,'#c9beab',.018,[[u,-.2],[u*1.1,-.35],[u*.8,-.5]]);}
    for(const e of[-1,1]){shape(g,C.white,[[0,-.05],[e*.14,-.02],[e*.26,-.12],[e*.12,-.16]],'#b5a997',.014);dab(g,'#26201f',e*.12,.08,.03,.036);line(g,C.white,.036,[[e*.05,.17],[e*.13,.2],[e*.2,.16]]);dab(g,'rgba(200,80,60,.45)',e*.19,-.01,.05,.035);}dab(g,'#c9684c',0,.01,.055,.045);
    shape(g,C.red,[[-.33,.18],[-.26,.46],[.02,.66],[.34,.58],[.56,.3],[.44,.34],[.33,.18]],C.wine,.022);shape(g,C.white,[[-.38,.25],[-.36,.13],[0,.21],[.36,.13],[.38,.25],[0,.34]],'#b5a997',.018);dab(g,C.white,.55,.28,.09);}
  const limb=(g,c,w,p,ink='#7a4b2e')=>{line(g,ink,w+.045,p);line(g,c,w,p);};
  function hammock(g){   // Santa resting in his hammock between two palms
    line(g,C.dark,.05,[[-2.5,1.3],[-1.6,-.05],[-.2,-.72],[1.1,-.42],[2.4,1.0]]);for(let i=0;i<26;i++){const t=i/25,u=mix(-1.75,1.65,t),v=-.72+.62*pow((t-.45)*1.9,2);line(g,pick([C.sepia,C.gold,C.dark]),.028,[[u,v+.3],[u+.09,v],[u+rr(-.05,.1),v-.2]]);}
    limb(g,C.skin,.25,[[.35,-.28],[.85,.12],[1.15,-.1]]);limb(g,C.skin,.25,[[.3,-.36],[1,-.2],[1.55,.1]]);shape(g,'#9a4a34',[[1.05,-.02],[1.2,.16],[1.36,-.1],[1.2,-.24]],C.dark,.025);shape(g,'#a3543a',[[1.45,.02],[1.62,.3],[1.78,.1],[1.66,-.06]],C.dark,.025);
    shape(g,C.gold,[[-.05,-.1],[.35,.08],[.68,.02],[.72,-.3],[.3,-.52],[-.1,-.5]],C.dark,.03);for(let i=0;i<10;i++)dab(g,C.sepia,rr(0,.6),rr(-.4,-.08),.03);
    shape(g,'#9c4133',[[-.95,.12],[-.72,.3],[-.2,.18],[.06,-.1],[0,-.52],[-.5,-.6],[-.95,-.32]],C.dark,.03);for(const[u,v]of[[-.6,.02],[-.3,-.1],[-.55,-.32],[-.22,-.36],[-.78,-.14]])for(let k=0;k<5;k++)dab(g,C.hib,u+.055*cos(k*1.26),v+.055*sin(k*1.26),.034);
    limb(g,C.skin,.18,[[-.42,.05],[-.1,-.32],[.3,-.16]]);at(g,-.95,.42,.5,.92,()=>face(g));}
  function dancer(g){   // Santa on the beach in flowered shorts
    fill(g,'#50704a');for(let i=0;i<60;i++)hatch(g,['#5d7f55','#45633f','#6b8c60'],-3,-3,6,6,1,.7,.2,.05);shape(g,'#d8bd86',[[-3,-1.35],[-1.5,-1.25],[0,-1.38],[1.6,-1.22],[3,-1.35],[3,-3],[-3,-3]]);hatch(g,['#c3a46a','#ead4a4'],-2.5,-2.6,5,1.2,60,.3,0,.03);
    for(const e of[-1,1])frond(g,e*2.5,1.55,e>0?2.8:.34,1.7,['#30502f','#7ea06d','#8fae78'],{sag:.35,w:.05});
    for(const e of[-1,1]){limb(g,C.skin,.27,[[e*.24,-.7],[e*.36,-1.1],[e*.34,-1.52]]);dab(g,'#7a4b2e',e*.42,-1.6,.21,.1);limb(g,C.skin,.23,[[e*.45,.42],[e*.95,.62],[e*1.3,e>0?1.12:.92]]);dab(g,C.skin,e*1.32,e>0?1.2:1,.13);}
    shape(g,C.skin,[[-.55,.55],[-.62,.1],[-.66,-.3],[0,-.5],[.66,-.3],[.62,.1],[.55,.55],[0,.66]],'#7a4b2e',.03);dab(g,'#a96f48',0,-.13,.035);shape(g,C.red,[[-.67,-.2],[-.72,-.72],[-.6,-.98],[-.08,-.92],[0,-.7],[.08,-.92],[.6,-.98],[.72,-.72],[.67,-.2],[0,-.36]],C.wine,.03);for(const[u,v]of[[-.45,-.5],[-.3,-.78],[.05,-.5],[.4,-.75],[.5,-.42]])for(let k=0;k<5;k++)dab(g,C.white,u+.06*cos(k*1.26),v+.06*sin(k*1.26),.035);
    at(g,0,.86,0,1.12,()=>face(g));}

  /* ---------- what every piece is cut from ---------- */
  const art={
    // cheek with the tall palm, in brown ink on a pale sky
    palm(g){fill(g,'#d8dcdc');for(let i=0;i<40;i++)blob(g,pick(['rgba(240,236,226,.6)','rgba(178,192,200,.35)']),rr(-5,5),rr(-5,5),rr(.6,1.6),rr(.15,.4),.4);hatch(g,['rgba(120,140,155,.4)'],-5,-1.5,10,6,90,.8,0,.025);
      hatch(g,[C.sepia,C.gold,C.straw,C.dark],-5.5,-5.5,11,2.6,520,.5,.05,.05);hatch(g,['#efe6cf'],-5.5,-4.4,11,1,60,.7,0,.05);palm(g,1.9,-3.4,3.9,['#4a3820','#7a5c30','#a9853f','#5f5a2e','#8a4d28'],['#5b4226','#b08d58']);palm(g,-1.75,-3.5,4.5,['#40301c','#6e5229','#a07c3a','#5d5a2c','#93592c'],['#4b3620','#b79560']);},
    // cheek with the thatched hut and the row of red stockings
    hut(g){fill(g,'#8a6b3c');hatch(g,[C.dark,C.sepia,'#a5803f','#c9a562','#4d3d22','#8d7a42'],-6,-1,12,7,900,.95,-1.25,.06);hatch(g,['#e0c688',C.straw],-6,0,12,6,170,.7,-1.3,.04);{const sky=[[-7,7],[-7,5],[-2,4.6],[.6,3.7],[2.4,2.3],[4,1.5],[7,.7],[8,8]];shape(g,'#c9d3d8',sky);g.save();curve(g,sky,true);g.clip();for(let i=0;i<14;i++)blob(g,pick(['rgba(240,236,226,.7)','rgba(160,180,196,.5)']),rr(-3,5),rr(1,6),rr(.5,1.2),rr(.12,.3),.4);frond(g,4.3,1.1,1.7,2.6,['#6e4a2a','#9a5a30',C.gold],{sag:.5});frond(g,4.3,1.1,2.5,2.2,['#6e4a2a','#9a5a30',C.gold],{sag:.2});g.restore();hatch(g,[C.straw,C.dark,'#a5803f'],-1.2,3.6,2.2,.5,40,.6,-.5,.05);hatch(g,[C.straw,C.dark,'#a5803f'],1.4,1.9,2.6,.6,46,.6,-.6,.05);}shape(g,'#46331f',[[-6,-.7],[-2,-.55],[2,-.72],[6,-.5],[6,-6],[-6,-6]]);hatch(g,['#6b4f2e','#8a6b3c','#2b2015'],-6,-5.5,12,4.8,430,.7,1.5,.06);
      for(let i=0;i<9;i++)line(g,i%2?C.straw:'#7d5f34',.11,[[-5+i*1.25,-.55],[-5+i*1.25+.08,-2.4],[-5+i*1.25,-5]]);line(g,C.straw,.16,[[-5.5,-.62],[-2,-.5],[2,-.68],[5.5,-.5]]);line(g,'#caa25a',.05,[[-3.4,.9],[-1,.45],[1,.55],[3.6,1.05]]);
      [[-2.9,.1,.12],[-1.35,-.18,-.05],[.2,-.3,.06],[1.7,-.2,-.08],[3.2,.12,.1]].forEach(([x,y,r],i)=>stocking(g,x,y,r,1.4,i%2?'#a8302c':C.red));for(let i=0;i<5;i++){const u=-4+i*2;line(g,'#c98a3c',.07,[[u,-2.6],[u+1,-3.15],[u+2,-2.6]]);line(g,'#e8cf96',.04,[[u,-2.5],[u+1,-3.02],[u+2,-2.5]]);}},
    // forehead: hibiscus over the sea
    brow(g){sea(g,[[-.4,-4.1,3,.75],[1.4,4.8,2.2,.5]],3,6);frond(g,-2.6,1.8,.35,2.6,['#a9c4d2',C.soft,'#6d93b8'],{sag:.3});frond(g,2.4,-1.8,2.5,2.4,['#a9c4d2',C.soft,'#6d93b8'],{sag:.1});hibiscus(g,.12,-.55,.5,1.72);hibiscus(g,-.9,3.1,1.7,1.15);},
    nape(g){sea(g,[[0,2,2.5,.6],[.4,-2.4,2.4,.6]],3,6);fish(g,.1,0,.2,1.1);},
    // blue denim-like print with a pale net of odd shapes
    ear(g){fill(g,'#384c74');for(let i=0;i<260;i++)hatch(g,['#4d6892','#324872','#5a76a0'],-2,-2,4,4,1,.4,rnd()<.5?0:PI/2,.03);for(let i=-2;i<3;i++)for(let j=-2;j<3;j++){const x=(i+(j&1)*.5)*.98+rr(-.16,.16),y=j*.84+rr(-.14,.14),p=[];for(let k=0;k<6;k++){const t=k/6*2*PI+.5;p.push([x+rr(.2,.56)*cos(t),y+rr(.2,.48)*sin(t)]);}for(let k=0;k<6;k++)if(rnd()<.9){const a=p[k],b=p[(k+1)%6];line(g,'rgba(206,204,188,.85)',rr(.07,.12),[a,[(a[0]+b[0])/2+rr(-.05,.05),(a[1]+b[1])/2+rr(-.05,.05)],b]);}}for(let i=0;i<9;i++)hatch(g,['#3d5580','#4d6892'],-2,-2,4,4,26,.12,rnd()*3,.035);for(let i=0;i<3;i++)blob(g,'rgba(170,70,60,.55)',rr(-1.4,1.4),rr(.6,1.5),.2,.12,.4,8);},
    // snout: cream with sand and a brush of grey blue
    snout(g){fill(g,C.cream);for(let i=0;i<24;i++)blob(g,pick(['rgba(222,182,134,.35)','rgba(235,205,160,.45)','rgba(246,240,226,.6)']),rr(-4,4),rr(-4,4),rr(.4,1.3),rr(.2,.5),.4);hatch(g,['rgba(125,146,170,.5)','rgba(160,178,192,.6)'],-5,-1.4,2.6,3.4,130,.8,1.2,.09);for(let i=0;i<9;i++)frond(g,2.4,-.6,.3+i*.62,1.9,['rgba(206,164,116,.5)','rgba(222,186,140,.5)'],{sag:.12,n:9,w:.07,wide:.2});
      line(g,'#2a2630',.055,[[-.42,1.15],[-.75,2.4],[-.95,4.6]]);line(g,'#2a2630',.055,[[-.42,1.15],[-.9,.5],[-1.35,-.6],[-1.2,-2],[-.9,-4.5]]);line(g,'rgba(181,118,60,.7)',.07,[[.6,1.4],[1.2,2.2],[1.1,3.6]]);},
    // body, viewer's left: the sea with the big fish
    fish(g){sea(g,[[-1.7,3.5,3.1,1.5],[-3.6,-3.3,2.9,.9]],6,6);fish(g,-2.0,.1,-.06,1.75);for(const[x,y,r]of[[-.12,.95,.12],[-.3,1.32,.08],[-4.1,1.3,.1],[-.42,.68,.06],[-4.3,.9,.06]]){g.strokeStyle='#bcd0da';g.lineWidth=.035;g.beginPath();g.arc(x,y,r,0,7);g.stroke();}frond(g,-5.6,-2.6,1,2.7,['#9dbccd',C.soft,'#5f86ae'],{sag:.2});hibiscus(g,-1.1,-2.55,.3,1.25);},
    // body, viewer's right: Santa in the hammock
    hammock(g){fill(g,'#d5d8d6');hatch(g,['rgba(120,138,152,.5)','rgba(245,241,230,.8)'],-1,-6,8,12,330,.8,.05,.035);hatch(g,[C.dark,C.sepia,C.gold],-1,3,8,3.4,360,.75,-.35,.06);
      for(const[x,y,w,h]of[[.45,1.35,.85,.8],[1.45,1.5,.7,.75]]){g.strokeStyle='#4b4a52';g.lineWidth=.05;g.strokeRect(x,y,w,h);hatch(g,['#5a5a62','#3c3a42'],x+.08,y+.08,w-.22,h-.2,26,.28,.9,.035);}line(g,'#4b4a52',.05,[[-.5,2.38],[1.4,2.5],[3.4,2.36]]);line(g,'#4b4a52',.05,[[-.5,1.12],[1.4,1.22],[3,1.14]]);
      palm(g,5.1,-3.0,4.3,['#40301c','#6e5229','#a07c3a','#5d5a2c'],['#4b3620','#b79560']);line(g,C.wine,.05,[[1.7,3.4],[2.2,1.8],[2.6,.1]]);at(g,2.3,-.35,.1,1.36,()=>hammock(g));hatch(g,[C.sepia,C.straw,C.gold],-1,-5.8,8,2.9,320,.6,.1,.055);for(let i=0;i<5;i++)stocking(g,.6+i*.72,2.78+.05*(i%2),.05,.46);},
    back(g){leaves(g,C.navy,['#8eafc6','#5b80a8','#c3d3da',C.teal],16,4,6,2);},
    // legs
    legA(g){leaves(g,'#c9d3cf',['#8c9f9d','#a9b8b2','#5a6f98','#73897f',C.mid],42,5,5);for(const[x,y]of[[-1.9,-1.3],[2,1]])hibiscus(g,x,y,rnd()*3,.9);},
    legB(g){leaves(g,'#33507f',[C.teal,'#8fb8b5','#c3d3da',C.mid,'#a9c0b0'],36,5,5,5);},
    // sleeves
    stars(g){fill(g,C.cream);for(let i=-5;i<6;i++)for(let j=-5;j<6;j++)star(g,pick([C.navy,C.mid,C.navy]),(i+(j&1)*.5)*.72+rr(-.1,.1),j*.62+rr(-.1,.1),rr(.13,.2),rnd());for(let i=0;i<60;i++){const t=rr(-1,1);line(g,pick([C.mid,C.mid,C.navy,C.soft]),rr(.04,.12),[[.75+.45*t*t+rr(-.22,.22),t*1.5],[.85+.45*t*t+rr(-.2,.2),t*1.5+.2],[1+.45*t*t+rr(-.2,.2),t*1.5+.42]]);}},
    holly(g){fill(g,C.cream);const sprig=(x,y,k)=>at(g,x,y,0,k,()=>{for(let i=0;i<15;i++)frond(g,0,0,i*.42,.85,['#3f5f3d',C.green,C.leaf],{sag:.05,n:9,w:.04,wide:.24});for(const e of[-1,1]){shape(g,'#c99b48',[[e*.12,.2],[e*.4,.12],[e*.52,-.36],[e*.62,-.44],[e*.1,-.5],[e*.12,-.38]],'#7a5a26',.03);dab(g,'#7a5a26',e*.34,-.5,.06);}for(let i=0;i<8;i++)dab(g,C.red,rr(-.5,.5),rr(.1,.6),.075);bow(g,0,.28,.62);});sprig(-.1,.1,1.15);sprig(-2.9,1.5,.85);sprig(2.7,-1.8,.85);sprig(2.4,2,.7);sprig(-2.6,-1.9,.7);},
    paw(g){fill(g,C.cream);for(let i=0;i<10;i++)blob(g,'rgba(246,240,226,.7)',rr(-3,3),rr(-3,3),.8,.3,.3);line(g,'#2a2630',.05,[[-3,1.72],[-.5,1.62],[1.4,1.78],[2.6,1.5]]);},
    // the two soles
    socks(g){fill(g,'#ece5d5');for(let i=0;i<50;i++){const t=i/50*2*PI;blob(g,pick([C.mid,'#5b7dab',C.navy]),2.06*cos(t),2.26*sin(t),.36,.26,.3,9);}line(g,'#9a7a42',.05,[[.1,2.2],[.05,1.3],[0,.9]]);stocking(g,-.62,-.25,.16,1.22);stocking(g,.62,-.42,-.12,1.12,C.green);bow(g,0,.86,1.05);line(g,'#9a7a42',.04,[[0,.8],[-.3,.62],[-.5,.5]]);line(g,'#9a7a42',.04,[[0,.8],[.3,.6],[.52,.3]]);dab(g,C.red,-.16,.52,.07);dab(g,C.red,.02,.44,.07);},
    santa(g){at(g,0,.05,0,1.12,()=>dancer(g));}};

  /* ---------- body ---------- */
  const lift=y=>.5*(y+sqrt(y*y+.5)),trunk=(ps,ph)=>{const c=max(0,cos(ps)),k=pow(c,.66),sy=sin(ps),w=3.95*k*(1-.19*sy),d=3.05*k*(1-.2*sy);return[[w*sin(ph),lift(4.95+5*sy),.3*c+d*cos(ph)],norm([sin(ph)*c*.9,sy,cos(ph)*c]),w,d];};
  const under=p=>mix(.62,1,smooth(0,2.6,9.7-p[1]))*mix(.72,1,smooth(0,1.7,p[1]));   // shade below the chin and on the seat
  const side=(e,a,b,at,art,na,nb)=>panel(1,(u,v)=>trunk(mix(-1.5,1.5,u),e*mix(a,b,v)),na,nb,{seam:{b0:1,b1:1},at,art,ao:under,uv:(u,v)=>{const ps=mix(-1.5,1.5,u),t=trunk(ps,0),ph=mix(a,b,v);return[e*(a>1?ph-a:ph)*(t[2]+t[3])/2,5*(.3*ps+.7*sin(ps))];}});
  side(-1,0,1.72,[0,0,376,664,56,-3.3,0],art.fish,34,18);side(1,0,1.72,[380,0,376,664,56,3.3,0],art.hammock,34,18);side(-1,1.72,PI,[760,0,130,330,28,-2.3,0],art.back,14,8);side(1,1.72,PI,[892,0,130,330,28,2.3,0],art.back,14,8);

  /* ---------- head ---------- */
  const HC=[0,12.75,.35],tip=new T.Matrix4().makeTranslation(...HC).multiply(new T.Matrix4().makeRotationFromEuler(new T.Euler(.02,.05,-.055)));
  const EYE=.3,skull=(th,ph)=>{const x=cos(th),y=sin(th)*sin(ph),z=sin(th)*cos(ph),o=norm([x/4.15,y/3.55,z/3.6]);let p=[4.15*x*(1-.07*y),3.55*y,3.6*z+.25*exp(-((y+.2)**2)*4)*max(0,z)];return[p,o];};
  const half=ph=>1.78+.32*sin(ph),rim=ph=>Math.acos(half(ph)/4.15),spots=[-1,1].map(e=>skull(e>0?rim(EYE):PI-rim(EYE),EYE));
  const poke=(p,o)=>{let k=0;for(const[q]of spots)k-=.16*exp(-(far(p,q)**2)/.34);return[[p[0]+o[0]*k,p[1]+o[1]*k,p[2]+o[2]*k],o];},chin=(p)=>mix(.66,1,smooth(-3.4,-1.4,p[1]))*mix(.8,1,smooth(1.8,2.9,hypot(p[0],p[1]+.75)+(p[2]<0?9:0)));
  for(const e of[1,-1])panel(0,(a,b)=>{const ph=b*2*PI,th=a*rim(ph);return poke(...skull(e>0?th:PI-th,ph));},17,44,{seam:{a1:1},wrap:true,move:tip,ao:chin,at:e>0?[514,0,510,510,51,0,0]:[0,0,510,510,51,0,0],art:e>0?art.palm:art.hut,uv:(a,b)=>{const ph=b*2*PI,r=a*rim(ph)*4.05;return[-e*r*cos(ph),r*sin(ph)];}});
  const strip=(p0,p1,at,art,n,m)=>panel(0,(a,b)=>{const ph=mix(p0,p1,a),h=half(ph)*(1-2*b);return poke(...skull(Math.acos(h/4.15),ph));},n,m,{seam:{b0:1,b1:1},move:tip,ao:chin,at,art,uv:(a,b)=>{const ph=mix(p0,p1,a);return[half(ph)*(1-2*b),(ph-(p0+p1)/2)*3.6];}});
  strip(-.6,2.6,[0,514,240,508,44],art.brow,34,12);strip(2.6,2*PI-.6,[244,514,150,330,29],art.nape,16,8);
  for(const e of[1,-1]){const m=tip.clone().multiply(new T.Matrix4().makeTranslation(e*3.05,2.6,-.2)).multiply(new T.Matrix4().makeRotationFromEuler(new T.Euler(-.12,e*.3,-e*.62)));   // ears: two round pieces, a little cupped
    for(const k of[1,-1])panel(0,(a,b)=>{const t=b*2*PI,r=1.72*a,x=r*cos(t)*1.04,y=r*sin(t);return[[x,y,k*.62*pow(max(0,1-a*a),.6)-(k>0?.16*(1-a*a):0)+.12*a*a],norm([cos(t)*a*a,sin(t)*a*a,k*(1-a**6)+1e-4*k])];},9,42,{seam:{a1:1},wrap:true,move:m,deep:.08,ao:p=>mix(.68,1,smooth(-1.1,.1,p[1])),at:[400+(e>0?160:0),516+(k>0?0:160),156,156,44],art:art.ear,uv:(a,b)=>[1.6*a*cos(b*2*PI)*k,1.6*a*sin(b*2*PI)]});}

  /* ---------- soft tubes: snout, arms, legs ---------- */
  function tube(p0,p1,p2,ref){return(t)=>{const u=1-t,p=[0,1,2].map(i=>u*u*p0[i]+2*u*t*p1[i]+t*t*p2[i]),d=norm([0,1,2].map(i=>2*u*(p1[i]-p0[i])+2*t*(p2[i]-p1[i]))),k=dot(ref,d),f=norm([0,1,2].map(i=>ref[i]-k*d[i]));return{p,d,f,w:cross(d,f)};};}
  const out=(c,f,w,a,b,z)=>[[0,1,2].map(i=>c.p[i]+c.f[i]*a+c.w[i]*b),norm([0,1,2].map(i=>f*c.f[i]+w*c.w[i]+z*c.d[i]))];
  const nose=tube([0,-.55,1.6],[0,-.8,4],[0,-1.5,6.75],[0,1,0]);   // round tip first, then back into the head
  const muzzle=(a,b)=>{const t=b*2*PI,cap=.34,z=a<cap?(1-cos(a/cap*PI/2))*.24:.24+(a-cap)/(1-cap)*.76,c=nose(1-z),r=a<cap?1.3*pow(sin(a/cap*PI/2),.9):mix(1.3,2.0,pow((a-cap)/(1-cap),.9)),k=a<cap?cos(a/cap*PI/2):0;return out(c,cos(t),sin(t),r*cos(t)*.96,r*sin(t)*1.04,k);};
  panel(1,muzzle,22,34,{wrap:true,move:tip,ao:(p,a)=>mix(.66,1,smooth(.86,.6,a)),at:[0,672,350,350,40],art:art.snout,uv:(a,b)=>{const t=b*2*PI,r=a*4.2;return[-r*sin(t),r*cos(t)];}});
  for(const e of[-1,1]){const up=e>0?.55:-.25,c=tube([e*2.0,7.75,.1],[e*4.9,7.75+up*.4,1.5],[e*7.55,8.75+up,3.7],[0,-.12,1]),sg=dot(c(.5).w,[0,1,0])>0?1:-1,L=7.1,cap=.8;   // arms, held out for a hug
    const arm=(q,t)=>{const z=q<cap?q:cap+(1-cap)*sin((q-cap)/(1-cap)*PI/2),k=q<cap?1:pow(max(0,cos((q-cap)/(1-cap)*PI/2)),.72),r=(1.42-.1*sin(q*4.4)+.16*smooth(.55,.85,q))*k;return out(c(z),cos(t),sg*sin(t),r*cos(t),sg*r*sin(t)*1.04,q<cap?0:1.2*(1-k));};
    const cut=.56,piece=(q0,q1,front,at,art,n)=>panel(2,(a,b)=>arm(mix(q0,q1,a),front?mix(-PI/2,PI/2,b):mix(PI/2,PI*1.5,b)),n,front?18:10,{seam:{a0:q0>0,a1:q1<1,b0:1,b1:1},deep:.13,ao:(p,a)=>q0>0?1:mix(.68,1,smooth(.3,.75,a)),at,art,uv:(a,b)=>[(front?e:-e)*(mix(q0,q1,a)-(q0+q1)/2)*L,(b-.5)*PI*1.45*(front?1:-1)]});
    const y=e>0?664:844;piece(0,cut,1,[0,y,228,178,52],e>0?art.stars:art.holly,12);piece(cut,1,1,[232,y,196,178,52],g=>{art.paw(g);pineapple(g,e*.36,-.1,e>0?PI-.12:.12,1.2);},14);
    piece(0,cut,0,[432,y,130,100,28],art.legA,8);piece(cut,1,0,[566,y,110,100,28],art.paw,10);

    const l=tube([e*1.75,1.95,.6],[e*2.55,1.6,3.9],[e*3.55,2.42,7.3],[0,1,0]),ws=dot(l(.5).w,[1,0,0])>0?1:-1,wide=q=>mix(1.72,1.6,smooth(0,.55,q))+.42*smooth(.5,1,q),high=q=>mix(1.8,1.5,smooth(0,.55,q))+.78*smooth(.45,1,q);   // legs, straight out, with the feet turned up
    const leg=(q,t)=>{const o=out(l(q),cos(t),ws*sin(t),high(q)*cos(t),ws*wide(q)*sin(t),0);o[0][1]=lift(o[0][1]*1.02-.1);return o;};
    const shin=(t0,t1,at,art,m)=>panel(2,(a,b)=>leg(a,mix(t0,t1,b)),18,m,{seam:{a1:1,b0:1,b1:1},ao:(p,a)=>mix(.66,1,smooth(.12,.55,a))*mix(.7,1,smooth(0,1.4,p[1])),at,art,uv:(a,b)=>[(mix(t0,t1,b)-(t0+t1)/2)*1.72,(.5-a)*7.2]});
    shin(-1.75,1.75,[e>0?332:0,0,328,328+4,52],e>0?art.legA:art.legB,18);shin(1.75,2*PI-1.75,[e>0?840:664,664,170,200,26],art.back,10);
    panel(2,(a,b)=>{const t=b*2*PI,r=leg(1,t)[0],c=l(1),m=c.p.slice();m[1]=lift(m[1]*1.02-.1);const d=.3*(1-a*a);const z=leg(1,t)[1],e2=a**8;return[[0,1,2].map(i=>mix(m[i],r[i],a)+c.d[i]*d),norm([0,1,2].map(i=>mix(c.d[i],z[i],e2)))];},10,50,{seam:{a1:1},wrap:true,at:[e>0?346:0,334,342,328,70],art:e>0?art.santa:art.socks,uv:(a,b)=>{const t=b*2*PI;return[a*wide(1)*sin(t),a*high(1)*cos(t)];}});}

  /* ---------- sew it up ---------- */
  const n=SIZE/2,soft=(a,r)=>{for(let pass=0;pass<2;pass++)for(const[u,v]of[[1,n],[n,1]])for(let j=0;j<n;j++){let sum=0;const row=new Float32Array(n);for(let i=-r;i<=r;i++)sum+=a[j*v+max(0,i)*u];for(let i=0;i<n;i++){row[i]=sum/(2*r+1);sum+=a[j*v+min(n-1,i+r+1)*u]-a[j*v+max(0,i-r)*u];}for(let i=0;i<n;i++)a[j*v+i*u]=row[i];}return a;},dice=()=>{const a=new Float32Array(n*n);for(let i=0;i<n*n;i++)a[i]=rnd();return a;};
  const dent=soft(dice(),7),weave=soft(dice(),1),linen=document.createElement('canvas');linen.width=linen.height=256;{const g=linen.getContext('2d');   // linen threads, and a print that has been washed many times
    for(let i=0;i<950;i++){g.fillStyle=`rgba(${rnd()<.45?'30,28,40':'240,234,220'},${.02+rnd()*.06})`;const l=8+rnd()*30,x=rnd()*256|0,y=rnd()*256|0;for(const o of[0,256])i%2?g.fillRect(x-o,y,l,1):g.fillRect(x,y-o,1,l);}
    for(let i=0;i<260;i++){g.fillStyle=`rgba(236,230,216,${rr(.08,.34)})`;g.fillRect(rnd()*255|0,rnd()*255|0,1+rnd()*1.6,1+rnd()*1.6);}}
  sheets.forEach(S=>{const{g,q}=S;g.setTransform(1,0,0,1,0,0);for(let i=0;i<16;i++)g.drawImage(linen,i%4*256,(i>>2)*256);
    const src=q.getImageData(0,0,n,n).data,H=new Float32Array(n*n),o=q.createImageData(n,n),D=o.data;for(let i=0;i<n*n;i++)H[i]=(src[i*4]-128)/128;soft(H,1);for(let i=0;i<n*n;i++)H[i]=H[i]*3.2+(dent[i]-.5)*34+(weave[i]-.5)*1.5;
    for(let y=0;y<n;y++)for(let x=0;x<n;x++){const i=y*n+x,dx=(H[y*n+min(n-1,x+1)]-H[y*n+max(0,x-1)])*.5,dy=(H[min(n-1,y+1)*n+x]-H[max(0,y-1)*n+x])*.5,m=1/sqrt(dx*dx+dy*dy+1),k=i*4;D[k]=(-dx*m*.5+.5)*255;D[k+1]=(dy*m*.5+.5)*255;D[k+2]=(m*.5+.5)*255;D[k+3]=255;}
    q.putImageData(o,0,0);
    const map=new T.CanvasTexture(S.c),normalMap=new T.CanvasTexture(S.h);map.colorSpace=T.SRGBColorSpace;map.anisotropy=normalMap.anisotropy=8;
    const geo=new T.BufferGeometry();for(const[k,a,z]of[['position',S.pos,3],['normal',S.nor,3],['uv',S.uv,2],['color',S.col,3]])geo.setAttribute(k,new T.Float32BufferAttribute(a,z));geo.setIndex(S.ix);
    const o3=new T.Mesh(geo,new T.MeshStandardMaterial({map,normalMap,normalScale:new T.Vector2(.9,.9),roughness:.96,vertexColors:true}));o3.castShadow=o3.receiveShadow=true;all.add(o3);});

  const put=(g,m,to=all)=>{const o=new T.Mesh(g,m);o.castShadow=o.receiveShadow=true;to.add(o);return o;},face3=new T.Group();face3.applyMatrix4(tip);all.add(face3);
  // black pompom nose: a ball of short yarn ends
  const nz=nose(1),yarn=new T.MeshStandardMaterial({color:'#1b191e',roughness:1,side:T.DoubleSide}),tuft=new T.Group(),hair=[],hn=[];tuft.position.set(nz.p[0],nz.p[1]+.3,nz.p[2]+.2);face3.add(tuft);put(new T.SphereGeometry(.6,22,16),yarn,tuft);
  for(let i=0;i<900;i++){const d=norm([rr(-1,1),rr(-1,1),rr(-1,1)]),n=norm([d[0]+rr(-.5,.5),d[1]+rr(-.5,.5),d[2]+rr(-.5,.5)]),w=norm(cross(d,[rnd()-.5,rnd()-.5,rnd()-.5])),l=rr(.68,.79),k=.045;for(const p of[[0,1,2].map(j=>d[j]*.55+w[j]*k),[0,1,2].map(j=>d[j]*.55-w[j]*k),[0,1,2].map(j=>d[j]*l+(n[j]-d[j])*.12)]){hair.push(...p);hn.push(...n);}}
  const hg=new T.BufferGeometry();hg.setAttribute('position',new T.Float32BufferAttribute(hair,3));hg.setAttribute('normal',new T.Float32BufferAttribute(hn,3));put(hg,yarn,tuft);
  // brown four-hole buttons, sewn on over the seams
  const wood=new T.MeshStandardMaterial({color:'#7a4526',roughness:.38}),thread=new T.MeshStandardMaterial({color:'#2a1a12',roughness:.9}),disc=new T.LatheGeometry([[0,.07],[.3,.07],[.36,.09],[.4,.16],[.47,.18],[.53,.13],[.545,.05],[.5,-.03],[0,-.03]].map(p=>new T.Vector2(...p)),30);
  spots.forEach(([p,o],i)=>{const b=new T.Group();b.position.set(p[0]+o[0]*.02,p[1]+o[1]*.02,p[2]+o[2]*.02);b.quaternion.setFromUnitVectors(new T.Vector3(0,1,0),new T.Vector3(...norm([o[0]*.8,o[1],o[2]*1.1])));face3.add(b);put(disc,wood,b);
    for(let k=0;k<4;k++){const a=k*PI/2+PI/4+i*.3,h=put(new T.CylinderGeometry(.05,.05,.02,10),thread,b);h.position.set(.13*cos(a),.068,.13*sin(a));if(k<2){const x=put(new T.CylinderGeometry(.026,.026,.28,6),thread,b);x.rotation.set(PI/2,0,a+PI/2,'YXZ');x.rotation.set(0,-a,PI/2);x.position.y=.09;}}});
  return all;
}
