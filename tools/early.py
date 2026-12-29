"""Four quilts from the second set of photos, drawn from scratch: Four Patch Diamonds (16), Blue Around the World (17), Twisting Ribbons (18), Christmas Stars (19).
Fabric names start with a_. In a fabric 40 units are one inch and the cloth repeats after 25.6 inches."""
import math,functools,numpy as np
from PIL import Image,ImageDraw,ImageFilter
import pieced
from pieced import Top
from prints import N,K,spiral,star,heart,noise
from fabrics import REC,ALT,TAU,mk,dots,curls,sprigs,leaves,specks,marble,mixc,blob,oval
U=1024                                                               # units across one cloth
def spread(c):                                                       # Cloth.spots, quick enough for very fine prints
    def spots(gap,tries=6000,pre=None):
        s=max(14*K,gap*K/2);n=max(1,int(N//s));s=N/n;B={};far=max([gap]+[g for _,_,g in pre or []]);out=[]
        put=lambda x,y,g:B.setdefault((int(x/s)%n,int(y/s)%n),[]).append((x,y,g))
        for p in pre or []: put(*p)
        m=min(n//2,math.ceil((gap+far)/2*K/s));Z=range(-m,m+1);R=c.R.random((tries,2))*N
        for x,y in R.tolist():
            i,j=int(x/s),int(y/s);ok=True
            for a in Z:
                for b in Z:
                    for u,v,g in B.get(((i+a)%n,(j+b)%n),()):
                        dx=abs(x-u);dy=abs(y-v);dx=min(dx,N-dx);dy=min(dy,N-dy)
                        if dx*dx+dy*dy<((gap+g)/2*K)**2: ok=False;break
                    if not ok: break
                if not ok: break
            if ok: put(x,y,gap);out.append((x,y,gap))
        return out
    c.spots=spots;return c
@functools.lru_cache(None)
def tex(name):                                                       # like fabrics.cloth, but sharp enough to turn and to draw larger, with a trace of thread
    r=REC[name];base,fn=(ALT[name][0],r) if callable(r) else r;o=ALT.get(name,(0,None,.45));c=spread(mk(sum(map(ord,name))*7+len(name),base,o[1],o[2]));fn(c)
    a=np.asarray(c.im.filter(ImageFilter.GaussianBlur(.8)),'float32');g=c.R.normal(0,1,(2,N,N)).astype('float32')
    for i in range(2):                                               # threads both ways
        z=g[i];z=sum(np.roll(z,k,1-i) for k in range(-7,8))/15**.5;g[i]=(z+np.roll(z,1,i))/2**.5
    return (a*(1+.017*(g[0]+g[1]))[...,None]).clip(0,255).astype('uint8')
class Art(Top):                                                      # a Top with its own sharpness, and cloth that can be laid at any angle
    def __init__(s,w,h,seed,ppi): super().__init__(w,h,seed);s.ppi=ppi;s.k=ppi*2;s.lab=Image.new('I',(round(w*s.k),round(h*s.k)),0);s.d=ImageDraw.Draw(s.lab);s.X={}
    def poly(s,pts,fab,ang=None,at=None,tint=1.):                    # ang: degrees (none = any quarter turn); at: which spot of the cloth (units) lies in the middle of the piece
        super().poly(pts,fab,0);s.X[len(s.P)]=(ang,at,tint)
    def box(s,x,y,w,h,fab,ang=None,at=None,tint=1.): s.poly([(x,y),(x+w,y),(x+w,y+h),(x,y+h)],fab,ang,at,tint)
    def done(s):
        L=np.asarray(s.lab);H,W=L.shape;out=np.zeros((H//2,W//2,3),'float32');acc=np.zeros((H//2,W//2),'float32');q=80/s.k
        for i,(fab,pts,_) in enumerate(s.P,1):
            xs=[p[0] for p in pts];ys=[p[1] for p in pts];x0,y0=max(0,int(min(xs))//2-1),max(0,int(min(ys))//2-1);x1,y1=min(W//2,int(max(xs))//2+2),min(H//2,int(max(ys))//2+2)
            if x1<=x0 or y1<=y0: continue
            m=(L[2*y0:2*y1,2*x0:2*x1]==i).reshape(y1-y0,2,x1-x0,2).mean((1,3)).astype('float32')
            if not m.any(): continue
            ang,at,tint=s.X[i];r=s.R.integers(4)*math.pi/2 if ang is None else math.radians(ang);o=s.R.random(2)*N if at is None else np.array(at)*K
            Y,X=np.mgrid[2*y0:2*y1,2*x0:2*x1].astype('float32');X=(X-(min(xs)+max(xs))/2)*q;Y=(Y-(min(ys)+max(ys))/2)*q
            u=X*math.cos(r)+Y*math.sin(r)+o[0];v=-X*math.sin(r)+Y*math.cos(r)+o[1];t=tex(fab);iu=np.floor(u).astype(int);iv=np.floor(v).astype(int);a=(u-iu)[...,None];b=(v-iv)[...,None]
            g=lambda j,k:t[j%N,k%N].astype('float32')
            f=(g(iv,iu)*(1-a)+g(iv,iu+1)*a)*(1-b)+(g(iv+1,iu)*(1-a)+g(iv+1,iu+1)*a)*b;f=f.reshape(y1-y0,2,x1-x0,2,3).mean((1,3))
            f=f*s.R.uniform(.975,1.02)*tint;out[y0:y1,x0:x1]+=f*m[...,None];acc[y0:y1,x0:x1]+=m
        e=np.zeros(L.shape,'float32');e[:,1:]+=L[:,1:]!=L[:,:-1];e[1:]+=L[1:]!=L[:-1];pieced.SEAMS=(e[:H//2*2,:W//2*2].reshape(H//2,2,W//2,2).max((1,3))>0)
        e=np.asarray(Image.fromarray(((e>0)*255).astype('uint8')).filter(ImageFilter.GaussianBlur(.065*s.k)).resize((W//2,H//2),Image.BOX),'float32')/255*(s.k/40)
        return out/np.maximum(acc,.01)[...,None]*(1-np.minimum(e*.75,.26))[...,None]
def hem(a,inch,m=.8): p=round(m*max(a.shape)/(inch-2*m));return np.pad(a,((p,p),(p,p),(0,0)),mode='edge' if m<.3 else 'reflect')     # the trim covers this much
# ---------- ways to draw a print
def rows(nx,ny,off=False,jit=0,R=None):                              # even rows of places, seamless (in cloth pixels)
    for j in range(ny):
        for i in range(nx): yield i,j,(i+(.5 if off and j%2 else 0)+.25)*N/nx+(R.normal(0,jit)*K if jit else 0),(j+.5)*N/ny+(R.normal(0,jit)*K if jit else 0)
def woven(c,warp,weft=None,mix=.5,thread=.05):                       # a real woven plaid: coloured threads one way and the other. (repeats, [(width,colour)..])
    def line(sp):
        n,S=sp;t=sum(w for w,_ in S);x=(np.arange(N)*n/N%1)*t;o=np.zeros((N,3),'float32');a=0
        for w,k in S: o[(x>=a)&(x<a+w)]=k;a+=w
        return o
    A=line(warp)[None];B=line(weft or warp)[:,None];y,x=np.mgrid[:N,:N];t=(((x+y)//4)%2*2-1)*thread;im=np.asarray(c.im,'float32').mean(2,keepdims=True);im=im/im.mean()
    c.im=Image.fromarray(((A*(mix+t)[...,None]+B*(1-mix-t)[...,None])*im).clip(0,255).astype('uint8'));c.d=ImageDraw.Draw(c.im,'RGBA')
def streaks(c,cols,n,lo,hi):                                         # brushed streaks all one way
    for _ in range(n):
        y=c.R.random()*N;w=c.R.uniform(lo,hi)*K;l=c.R.uniform(.2,.7)*N;x=c.R.random()*N;k=tuple(cols[c.R.integers(len(cols))])+(int(c.R.uniform(50,130)),);p=c.R.uniform(0,6)
        P=[(x+l*u,y+math.sin(u*4+p)*5*K-w/2*math.sin(math.pi*u)**.4) for u in np.linspace(0,1,18)];P+=[(a,y+math.sin((a-x)/l*4+p)*5*K+w/2*max(0,math.sin(math.pi*(a-x)/l))**.4) for a,_ in P[::-1]]
        for ox in(-N,0,N):
            for oy in(-N,0,N): c.d.polygon([(a+ox,b+oy) for a,b in P],fill=k)
def petal(c,T,x,y,a,l,w,col):                                        # narrow at the heart, round at the tip
    co,si=math.cos(a),math.sin(a);t=np.linspace(0,1,9);P=[(0,0)]+[(l*(.62-.38*math.cos(math.pi*u*1.0+0)),w/2*math.sin(math.pi*u)**.6*(.55+.45*u)) for u in t];P=P+[(u,-v) for u,v in P[::-1]]
    c.poly(T,[(x+u*co-v*si,y+u*si+v*co) for u,v in P],col)
def posy(c,T,r,pet,edge,mid,n=5,a=0,w=.8):                           # a flower with a drawn outline
    for i in range(n): petal(c,T,0,0,a+i*TAU/n,r,r*w,edge)
    for i in range(n): petal(c,T,r*.1*math.cos(a+i*TAU/n),r*.1*math.sin(a+i*TAU/n),a+i*TAU/n,r*.8,r*w*.7,pet)
    c.dot(T,0,0,r*.2,mid)
def move(T,x,y,a=0):                                                 # the same place, shifted and turned
    co,si=math.cos(a),math.sin(a);return [lambda P,t=t:t([(x+u*co-v*si,y+u*si+v*co) for u,v in P]) for t in T]
def clusters(c,gap,z,ink,pale,mid):                                  # small grey posies with leaves, tossed on white
    P=c.spots(gap,7000)
    for x,y,_ in P:
        T=c.at(x,y,c.R.random()*TAU);k=c.R.uniform(.7,1.15)*z;n=c.R.integers(1,4)
        for a in c.R.random(4)*TAU: c.leaf(T,k*.25*math.cos(a),k*.25*math.sin(a),a,k*.75,k*.36,ink);c.leaf(T,k*.36*math.cos(a),k*.36*math.sin(a),a,k*.5,k*.16,pale)
        c.line(T,[(0,0),(k*.5,k*.7),(k*.4,k*1.15)],ink,1)
        for i in range(n): a=i*TAU/3+1;d=0 if n==1 else .36*k;posy(c,move(T,d*math.cos(a),d*math.sin(a)),k*(.55 if n==1 else .42),pale,ink,mid,5,c.R.random()*6,1.)
    for x,y,_ in c.spots(gap*.42,7000,pre=[(a,b,gap*1.1) for a,b,_ in P]): T=c.at(x,y,c.R.random()*TAU);c.leaf(T,0,0,0,z*.4,z*.2,ink);c.leaf(T,0,0,2.2,z*.34,z*.18,pale)
def yellowposy(c):                                                   # yellow with olive leaves round a lavender flower
    for i,j,x,y in rows(14,14,True,5,c.R):
        T=c.at(x,y,c.R.random()*TAU);D=(104,98,72);L=(160,150,110)
        for q in range(7): a=q*TAU/7+c.R.normal(0,.16);l=c.R.uniform(15,22);petal(c,T,4*math.cos(a),4*math.sin(a),a,l,13,D);petal(c,T,8*math.cos(a+.1),8*math.sin(a+.1),a+.1,l*.66,6.5,L);c.line(T,[(8*math.cos(a),8*math.sin(a)),((l+1)*math.cos(a),(l+1)*math.sin(a))],D,1.2)
        for dx,dy in((-6,2),(6,-3),(1,7)): posy(c,move(T,dx,dy),8.5,(206,200,226),(112,104,112),(236,214,150),5,c.R.random()*6)
        c.dot(T,-9,-10,3,(158,96,66));c.dot(T,11,8,2.6,(158,96,66))
def calico(c,cols,gap,ink):                                          # very fine all-over calico
    for x,y,_ in c.spots(gap,16000):
        T=c.at(x,y,c.R.random()*TAU);k=c.R.random();col=cols[c.R.integers(len(cols))]
        if k<.42: [c.dot(T,2.1*math.cos(a),2.1*math.sin(a),1.6,col) for a in(0,1.57,3.14,4.71)]
        elif k<.75: c.leaf(T,-3.4,0,0,7.4,3,ink)
        else: c.line(T,[(-5,0),(0,2),(5,-1)],ink,1)
def leafy(c,gap,ink,fill):                                           # little paisley leaves
    for x,y,_ in c.spots(gap,14000):
        T=c.at(x,y,c.R.random()*TAU);k=c.R.uniform(.62,.95)
        if c.R.random()<.78: c.leaf(T,-8*k,0,0,17*k,10.5*k,ink);c.leaf(T,-6*k,0,0,13*k,6.6*k,fill);c.line(T,[(-5*k,0),(5*k,0)],ink,1);c.line(T,[(8*k,0),(12*k,4*k)],ink,1.1)
        else: c.leaf(T,0,0,0,7,3.4,ink);c.leaf(T,0,0,2.4,7,3.4,ink);c.dot(T,-2,-3,1.7,ink)
def vines(c,ink,mid,gap,z):                                          # tiny vines with buds, all over
    for x,y,_ in c.spots(gap,14000):
        T=c.at(x,y,c.R.random()*TAU);f=c.R.choice([-1,1]);c.line(T,[(-z,2*f),(-z*.3,-1.5*f),(z*.4,1.5*f),(z,-f)],ink,1)
        for u,a in((-z*.6,1),(-z*.1,-1),(z*.45,1)): c.leaf(T,u,0,a*f*1.1,z*.62,z*.3,ink)
        if c.R.random()<.45: c.dot(T,z,-f,z*.24,mid)
def rosebuds(c,z,gap,A,B,G,S,lean=None):                             # small rosebuds on a stem
    for x,y,_ in c.spots(gap,5000): rosebud(c,c.at(x,y,c.R.random()*TAU if lean is None else c.R.normal(0,lean)),z*c.R.uniform(.85,1.15),A,B,G,S)
def rosebud(c,T,z,A,B,G,S):
    c.line(T,[(0,0),(z*.12,z*.55),(-z*.05,z*1.15)],S,max(1,z*.08));c.leaf(T,z*.1,z*.6,.35,z*.62,z*.28,G);c.leaf(T,z*.05,z*.8,2.6,z*.6,z*.28,G)
    for a in(-2.5,-1.57,-.64,.5,2.6): c.leaf(T,0,0,a,z*.56,z*.46,A)
    c.dot(T,0,-z*.05,z*.3,B);c.line(T,[(z*.2*math.cos(t),z*.2*math.sin(t)-z*.05) for t in np.linspace(.4,4.6,10)],A,max(1,z*.08))
    c.leaf(T,z*.3,-z*.25,-.5,z*.42,z*.2,G)
def nightflower(c):                                                  # navy with big shaded blooms, white clover sprigs and dots
    P=c.spots(88,5000)
    for x,y,_ in P:
        T=c.at(x,y,c.R.random()*TAU);r=c.R.uniform(30,40)
        for a in(.3,2.5,4.4): c.leaf(T,r*.5*math.cos(a),r*.5*math.sin(a),a,r*1.05,r*.46,(50,66,78));c.leaf(T,r*.6*math.cos(a),r*.6*math.sin(a),a,r*.8,r*.18,(78,100,112))
        for i in range(5): a=i*TAU/5;petal(c,T,0,0,a,r,r*1.05,(58,64,96));petal(c,T,r*.12*math.cos(a),r*.12*math.sin(a),a,r*.84,r*.8,(92,100,134));petal(c,T,r*.4*math.cos(a+.2),r*.4*math.sin(a+.2),a+.2,r*.52,r*.34,(160,168,194))
        c.dot(T,0,0,r*.17,(34,36,60));[c.dot(T,r*.24*math.cos(a),r*.24*math.sin(a),1.6,(214,214,226)) for a in np.arange(6)*TAU/6]
    for x,y,_ in c.spots(27,8000,pre=[(a,b,78) for a,b,_ in P]):
        T=c.at(x,y,c.R.random()*TAU);W=(204,208,222)
        if c.R.random()<.7:
            for a in(-2.6,-1.57,-.54): c.leaf(T,0,0,a,12,8,W);c.leaf(T,2.5*math.cos(a),2.5*math.sin(a),a,7.5,3.6,(90,96,128))
            c.line(T,[(0,0),(1,9)],W,1.4)
        else: c.dot(T,0,0,3.4,W);c.dot(T,0,0,1.4,(60,66,100))
def pansies(c):                                                      # white with soft bunches of lavender pansies
    for i,j,x,y in rows(6,6,True,8,c.R):
        T=c.at(x,y,c.R.random()*TAU)
        for _ in range(9): a=c.R.random()*TAU;d=c.R.uniform(20,44);c.leaf(T,d*math.cos(a),d*math.sin(a),a+c.R.normal(0,.6),22,10,[(196,204,160,210),(222,216,166,210),(158,176,142,210)][c.R.integers(3)])
        for dx,dy,r,k in((0,0,21,0),(-27,8,16,1),(20,-24,15,1),(24,20,13,0),(-14,-28,12,1)):
            M=move(T,dx,dy,c.R.random()*TAU);A,B=((158,146,196),(104,98,150)) if k==0 else ((196,190,220),(130,126,172))
            for a in(-2.3,-.85,.3,1.57,2.85): c.leaf(M,0,0,a,r,r*.86,B);c.leaf(M,r*.08*math.cos(a),r*.08*math.sin(a),a,r*.86,r*.66,A)
            c.dot(M,0,0,r*.2,(240,220,130));c.line(M,[(0,2),(0,r*.45)],(72,66,104),1.3)
        for _ in range(3): a=c.R.random()*TAU;M=move(T,56*math.cos(a),56*math.sin(a),a);c.dot(M,0,0,5,(150,144,186));c.line(M,[(-14,2),(0,0)],(150,168,130),1.4)
def daisies(c,pet,mid,big=60):                                       # teal with tossed white daisies and loose petals
    P=c.spots(big,5000)
    for x,y,_ in P:
        T=c.at(x,y,c.R.random()*TAU)
        for i in range(5): a=i*TAU/5;c.dot(T,5*math.cos(a),5*math.sin(a),3.9,pet)
        c.dot(T,0,0,2.7,mid)
    for x,y,_ in c.spots(27,6000,pre=[(a,b,big*.95) for a,b,_ in P]): c.leaf(c.at(x,y,c.R.random()*TAU),-5,0,0,11,7.5,(172,190,192))
def garden(c):                                                       # crowded little blue, brown and black flowers on cream
    for x,y,_ in c.spots(10.8,18000):
        T=c.at(x,y,c.R.random()*TAU);k=c.R.random()
        if k<.42: posy(c,T,c.R.uniform(6.5,9.5),*(((118,142,160),(46,60,76)) if c.R.random()<.6 else ((158,176,184),(76,92,106))),(226,196,130),5)
        elif k<.62: posy(c,T,7,(146,120,92),(80,62,50),(226,212,176),5)
        else: c.leaf(T,-6,0,0,13,6,(44,46,46));c.leaf(T,-2,0,1,9,4.6,(104,108,92));c.dot(T,-5,-4,2.2,(150,96,62))
def rowbuds(c):                                                      # pale peach, bigger and smaller red sprigs turn about
    for i,j,x,y in rows(28,28):
        T=c.at(x,y,-math.pi/4+c.R.normal(0,.12));R=(198,104,88);G=(142,140,110)
        if (i+j)%2:
            for dx,dy in((0,-6),(-6,1),(6,2)): posy(c,move(T,dx,dy),5.6,(240,190,172),R,(238,214,150),5)
            c.line(T,[(0,5),(1,13)],G,1.2);c.leaf(T,1,9,.5,7,3.4,G);c.leaf(T,1,10,2.6,7,3.4,G)
        else: c.dot(T,0,0,2.8,(120,108,92));c.leaf(T,0,1,1.0,8,3.6,G);c.leaf(T,0,1,2.2,8,3.6,G);c.dot(T,1,-4,2,R)
def ticks(c,col,gap,l,w):
    for x,y,_ in c.spots(gap,12000): c.leaf(c.at(x,y,c.R.random()*TAU),-l/2,0,0,l,w,col)
def sparkle(c,pale,deep):                                            # mottled, with a fine glitter
    marble(c,[deep,mixc(pale,deep,.6)],1800);ticks(c,pale+(150,),7,3.4,1.5)
REC.update({
 'a_tan':((206,184,142),lambda c:None),'a_grey':((112,112,107),lambda c:None),'a_red':((196,28,34),lambda c:None),'a_navy':((20,25,46),lambda c:None),'a_peach':((250,200,176),lambda c:None),'a_lblue':((168,206,232),lambda c:None),
 'a_streak':((84,142,212),lambda c:streaks(c,[(46,104,186),(124,176,230),(60,120,200),(150,194,236),(36,90,172)],150,5,34)),
 'a_pais':((243,241,233),lambda c:leafy(c,13.2,(142,138,140),(206,203,202))),'a_clus':((246,245,239),lambda c:clusters(c,37,17,(118,118,120),(200,200,202),(132,120,110))),'a_yel':((244,229,182),yellowposy),
 'a_cal':((228,192,158),lambda c:calico(c,[(172,96,80),(108,110,130),(192,128,100),(94,98,118)],5.8,(136,108,92))),'a_green':((88,128,112),lambda c:[c.leaf(c.at(x,y,math.pi/4),-3.2,0,0,6.6,5.4,(24,42,40)) for _,_,x,y in rows(48,96,True)]),
 'a_pplaid':((200,200,200),lambda c:woven(c,(8,[(64,(250,192,166)),(12,(216,200,192)),(5,(156,164,166)),(12,(248,240,232)),(5,(156,164,166)),(18,(214,206,198)),(5,(156,164,166)),(12,(248,240,232)),(5,(156,164,166)),(12,(216,200,192)),(26,(250,194,170)),(4,(224,150,136)),(6,(252,226,212)),(4,(224,150,136)),(22,(250,194,170))]))),
 'a_pflo':((251,222,202),rowbuds),'a_mist':((234,239,240),lambda c:(vines(c,(152,162,172),(134,144,158),10,7),specks(c,[(176,188,200),(196,206,214)],1.8,11))),
 'a_vine':((245,243,236),lambda c:vines(c,(108,108,116),(86,86,98),10.5,6.6)),'a_sprig':((246,245,240),lambda c:rosebuds(c,10,24,(112,114,124),(196,198,206),(92,96,98),(92,96,98))),
 'a_bloom':((246,244,236),lambda c:rosebuds(c,14,33,(92,90,96),(170,166,168),(80,84,78),(80,84,78))),'a_bdot':((114,156,200),lambda c:[c.leaf(c.at(x,y,.8),-4,0,0,8,6,(164,196,224)) for _,_,x,y in rows(64,128,True)]),
 'a_pink':((222,134,156),lambda c:sparkle(c,(244,190,202),(208,112,138))),'a_drop':((222,134,156),lambda c:[c.leaf(c.at(x,y,-math.pi/4+c.R.normal(0,.25)),-6,0,0,13,8,(238,184,198)) for _,_,x,y in rows(24,44,True)]),
 'a_night':((24,27,50),nightflower),'a_rose':((249,244,230),lambda c:rosebuds(c,21,64,(158,96,94),(212,168,158),(104,98,78),(92,78,62))),'a_blush':((240,212,214),lambda c:sparkle(c,(250,238,236),(228,190,194))),
 'a_pansy':((247,248,242),pansies),'a_tick':((245,247,241),lambda c:ticks(c,(158,166,160),14,6,3)),'a_psprig':((240,196,204),lambda c:rosebuds(c,11.5,34,(140,74,94),(206,130,146),(122,116,104),(122,116,104),.35)),
 'a_tplaid':((200,200,200),lambda c:woven(c,(12,[(9,(196,172,156)),(1.6,(228,212,196)),(9,(186,162,148)),(1.6,(228,212,196)),(9,(172,146,134)),(1.6,(222,204,188)),(9,(160,134,124)),(1.6,(222,204,188)),(9,(176,150,138)),(1.6,(228,212,196))]))),
 'a_dkdot':((33,38,34),lambda c:[c.leaf(c.at(x,y),-3,0,0,6.4,3.8,(150,122,84) if (i+j)%2 else (112,136,104)) for i,j,x,y in rows(60,60)]),'a_teal':((88,112,122),lambda c:daisies(c,(238,242,238),(208,166,112),50)),'a_gard':((242,232,206),garden),
 'a_bind':((198,170,120),lambda c:(curls(c,(222,200,158),9,20,1.8),specks(c,[(180,150,102),(226,206,166)],2,13))),
})
ALT.update({**{k:(0,None,.15) for k in('a_pplaid','a_tplaid')},'a_tan':(0,(214,194,154),.7),'a_grey':(0,(122,122,116),.7),'a_red':(0,(182,20,30),.7),'a_navy':(0,(28,34,58),.7),'a_peach':(0,(252,210,190),.7),'a_lblue':(0,(180,214,236),.7),'a_streak':(0,(110,164,224),.8),
 **{k:(0,None,.12) for k in('a_pais','a_clus','a_mist','a_vine','a_sprig','a_bloom','a_rose','a_pansy','a_tick','a_yel','a_pflo','a_gard')},'a_green':(0,(98,138,122),.6),'a_bdot':(0,(124,166,208),.6),'a_drop':(0,(214,120,146),.6)})
# ---------- 16: four patch diamonds. Each block: the coloured square, then the four prints at the top, right, bottom and left of the diamond
BLOCKS={'S':('a_streak','a_pais a_yel a_clus a_cal'),'P':('a_peach','a_green a_pflo a_mist a_pplaid'),'b':('a_lblue','a_pais a_yel a_clus a_cal'),'B':('a_lblue','a_clus a_yel a_pais a_cal'),
 'N':('a_navy','a_sprig a_bloom a_bdot a_vine'),'G':('a_grey','a_pink a_rose a_drop a_night'),'R':('a_red','a_blush a_tick a_psprig a_pansy'),'T':('a_tan','a_tplaid a_dkdot a_gard a_teal')}
FOUR=['SPBPS','PNGRP','bGTGb','PRGNP','SPBPS']
def fourpatch():
    b=12.2;t=Art(5*b,5*b,16,32)
    for j,row in enumerate(FOUR):
        for i,k in enumerate(row):
            x,y=i*b,j*b;bg,pr=BLOCKS[k];h=b/2;q=b/4;M=lambda *P:[(x+u*q,y+v*q) for u,v in P]
            for n,P in enumerate((((0,0),(2,0),(0,2)),((4,0),(4,2),(2,0)),((4,4),(2,4),(4,2)),((0,4),(0,2),(2,4)))): t.poly(M(*P),bg,ang=[45,135,0,90,-45,20][t.R.integers(6)] if k=='S' else None,tint=t.R.uniform(.985,1.01))
            for f,P in zip(pr.split(),(((2,0),(3,1),(2,2),(1,1)),((3,1),(4,2),(3,3),(2,2)),((2,2),(3,3),(2,4),(1,3)),((1,1),(2,2),(1,3),(0,2)))):
                at=None
                if f=='a_pansy': at=((t.R.integers(6)+.25)*U/6,(2*t.R.integers(3)+.5)*U/6)
                t.poly(M(*P),f,ang=45 if f in('a_pflo','a_psprig','a_drop','a_green') else 45+90*t.R.integers(4),at=at)
    return hem(t.done(),62.6)
def back16(c):                                                       # peach with grey and blue posies
    P=c.spots(104)
    for x,y,_ in P:
        T=c.at(x,y,c.R.random()*TAU);k=c.R.random()
        for a in(.4,1.5,2.8,4.2,5.3): c.leaf(T,10*math.cos(a),10*math.sin(a),a,34,15,(92,136,118) if a<3 else (150,176,150),(250,214,196))
        for dx,dy,r in((-11,3,19),(12,-6,19),(3,15,16)): posy(c,move(T,dx,dy),r,*(((150,190,224),(72,112,164)) if k<.5 else ((238,150,170),(186,82,110)) if k<.8 else ((250,244,230),(150,140,130))),(246,220,150),5,c.R.random()*6)
    for x,y,_ in c.spots(34,pre=[(a,b,104) for a,b,_ in P]): T=c.at(x,y,c.R.random()*TAU);c.dot(T,0,0,3.2,(196,104,96));c.leaf(T,3,0,.6,11,5,(130,160,136));c.leaf(T,3,0,-.6,11,5,(130,160,136))
# ---------- 17: blue around the world. Squares on point, read off the photos one by one; a runs to the lower right, b to the lower left. ring = |a|+|b|
def bands(c,n,S,wob=1.2):                                            # stripes one way: n repeats of [(width,colour)..], edges a little uneven
    t=sum(w for w,_ in S);y,x=np.mgrid[:N,:N];z=((y+wob*K*(np.sin(x/N*TAU*3+1)+.6*np.sin(x/N*TAU*8)))*n/N%1)*t;o=np.zeros((N,N,3),'float32');a=0
    for w,k in S: o[(z>=a)&(z<a+w)]=k;a+=w
    im=np.asarray(c.im,'float32').mean(2,keepdims=True);c.im=Image.fromarray((o*im/im.mean()).clip(0,255).astype('uint8'));c.d=ImageDraw.Draw(c.im,'RGBA')
def grain(c,amp,sx,sy=None):                                         # nap, terry loops, crinkle: soft seamless speckle, sx and sy its size in cloth pixels
    f=np.fft.fftfreq(N);g=np.exp(-2*(math.pi**2)*((f[None]*sx)**2+(f[:,None]*(sy or sx))**2));z=np.fft.ifft2(np.fft.fft2(c.R.normal(0,1,(N,N)))*g).real;z=z/z.std();return 1+amp*z.clip(-2.6,2.6)[...,None]
def nap(*L): return lambda c:[paint(c,np.asarray(c.im,'float32')*grain(c,*q)) for q in L]
def wale(c):                                                         # fine corduroy
    x=np.arange(N)[None,:,None];paint(c,np.asarray(c.im,'float32')*(1+.12*np.sin(x*TAU*112*2/N))*grain(c,.05,1.2,9)*grain(c,.03,18))
def pique(amp,n=150):
    def f(c): y,x=np.mgrid[:N,:N];paint(c,np.asarray(c.im,'float32')*(1+amp*np.sin(x*TAU*n/N)*np.sin(y*TAU*n/N))[...,None]*grain(c,.025,14))
    return f
def satin(c):                                                        # smooth grey with tiny white specks
    paint(c,np.asarray(c.im,'float32')*grain(c,.03,40,14))
    for x,y,_ in c.spots(30,7000): T=c.at(x,y,c.R.random()*TAU);c.line(T,[(-1.5,0),(1.5,0)],(226,230,234),1.7)
def bouquet(c,T):                                                    # one folk-art bunch: blue bloom over a rust one, a tulip, a tan bloom, berries, little blue bells hanging down
    ST,OL,OD,OP=(116,66,60),(138,140,106),(100,104,78),(172,170,136);RU,RD,BL,BD,BP=(180,80,54),(126,50,40),(92,130,166),(52,80,114),(142,172,196);TA,TD,TP=(184,142,112),(124,82,66),(212,176,144)
    def lf(x,y,a,l=12,w=5.6): c.leaf(T,x,y,a,l,w,OD);c.leaf(T,x+.6*math.cos(a),y+.6*math.sin(a),a,l*.86,w*.62,OL if (x*7+y)%2<1 else OP);c.line(T,[(x,y),(x+l*.7*math.cos(a),y+l*.7*math.sin(a))],OD,.7)
    def berries(P,col,dk,r,side):
        c.line(T,P,ST,1.5)
        for (x,y,u,v) in side: c.line(T,[(x,y),(u,v)],ST,1.1);c.dot(T,u,v,r+.5,dk);c.dot(T,u-.4,v-.5,r-.5,col)
    berries([(-14,-25),(-27,-31),(-42,-34),(-58,-38)],RU,RD,3.7,[(-20,-28,-17,-37),(-30,-32,-29,-42),(-42,-34,-41,-44.5),(-50,-36,-50,-45),(-58,-38,-65,-40),(-26,-31,-29,-23.5),(-38,-33,-41,-25),(-47,-35,-54,-27),(-52,-36,-63,-31)])
    berries([(16,-19),(27,-28),(40,-33),(50,-35)],RU,RD,3.7,[(24,-26,24,-36),(32,-30,33,-41),(42,-34,43,-43),(50,-35,56,-37),(30,-29,38,-23),(40,-33,47,-27),(23,-25,28,-18)])
    berries([(42,8),(54,11),(64,13)],BL,BD,3.4,[(49,10,52,3),(56,11,60,4),(64,13,70,8),(54,11,54,19),(61,12.5,64,19)])
    berries([(-20,8),(-28,18),(-31,30),(-35,44)],(204,150,122),(146,92,72),3.1,[(-25,14,-34,14),(-29,22,-38,24),(-30,26,-23,28),(-31,32,-39,34),(-33,38,-26,37),(-35,44,-36,49)])
    c.line(T,[(40,18),(49,28),(62,34)],ST,1.4);[lf(*q) for q in((45,24,-.5,12),(47,27,2.,11),(54,31,-.3,11),(57,33,1.3,9),(62,34,.4,9))]
    c.line(T,[(1,-28),(-3,-39),(-8,-46)],ST,1.4);[lf(*q) for q in((-1,-34,-2.6,13),(-3,-40,-.9,12),(-8,-46,-2.8,12),(1,-30,-1.3,12),(6,-29,-.9,14))]
    [lf(*q) for q in((-14,-23,2.8,11),(-41,-9,-2.7,13,6.5),(-43,-2,2.7,15,7.5),(-44,3,2.2,11),(-20,10,2.7,12),(-19,11,1.6,11),(44,-5,-.9,11),(45,-3,.5,13),(14,21,.5,13),(13,24,.9,15),(10,24,1.8,11),(-6,24,2.5,11),(-3,26,2.1,14),(35,14,1.6,11))]
    c.line(T,[(1,22),(1,50)],ST,1.3)
    for y,r in((27,7.6),(39,7.4),(51,6.)): posy(c,move(T,1,y),r,(122,162,198),(64,98,138),(186,92,62),5,.3+y,.95)
    S=lambda P,k:c.poly(T,P,k)
    S(blob([(-10,-11),(-22,-15),(-34,-16),(-46,-20),(-41,-12),(-50,-8),(-42,-4),(-47,5),(-34,4),(-20,3),(-10,1)],2),TD);S(blob([(-11,-10),(-22,-13.8),(-34,-14.4),(-43,-18),(-39,-11.5),(-47.5,-8),(-39.5,-4.5),(-44,3.4),(-33,2.7),(-20,1.8),(-11,0)],2),TA)
    S([(-24,-12),(-39,-10),(-32,-8),(-42,-6.6),(-32,-4.4),(-37,-1),(-24,-1.6),(-19,-6)],BD);S([(-24,-10.4),(-36,-9.4),(-29,-7.4),(-38,-6.4),(-29,-4.6),(-33,-2),(-24,-3),(-20,-6)],BL)
    for P in([(-12,-9),(-22,-12),(-33,-12.6)],[(-12,-6),(-20,-7)],[(-12,-2),(-22,.6),(-32,.8)]): c.line(T,P,TD,1.);
    c.line(T,[(-13,-8),(-24,-11.4)],TP,1.6)
    M=move(T,30,-1)
    for i in range(11): a=i*TAU/11+.2;petal(c,M,0,0,a,16.5,9.4,TD);petal(c,M,0,0,a,15.2,7.8,TP if -1.9<((a+math.pi)%TAU-math.pi)<.5 else TA)
    for i in range(8): a=i*TAU/8;petal(c,M,-1,2,a,10.4,7.2,TD);petal(c,M,-1,2,a,9.2,5.8,TA)
    for i in range(5): a=i*TAU/5+.6;petal(c,M,-1,2.6,a,5.6,4.6,TD);petal(c,M,-1,2.6,a,4.4,3.2,TP)
    M=move(T,1,5)
    for a in np.linspace(-.25,math.pi+.25,8): petal(c,M,0,0,a,20.5,13,RD);petal(c,M,0,0,a,19,11,RU);[c.line(M,[(7*math.cos(a+q),7*math.sin(a+q)),(15*math.cos(a+q*.8),15*math.sin(a+q*.8))],RD,.9) for q in(-.13,.13)]
    for a in np.linspace(.35,math.pi-.35,5): petal(c,M,0,-2,a,13,9,RD);petal(c,M,0,-2,a,11.6,7.2,(206,104,70))
    M=move(T,2,-12)
    for i in range(12): a=i*TAU/12;petal(c,M,0,0,a,18.5,9.6,BD);petal(c,M,0,0,a,17.2,8,BP if i%2 else BL)
    for i in range(9): a=i*TAU/9+.2;petal(c,M,0,1,a,12.6,8.2,BD);petal(c,M,0,1,a,11.2,6.6,BL)
    for i in range(6): a=i*TAU/6;petal(c,M,.5,1,a,7.4,5.6,BD);petal(c,M,.5,1,a,6,4,BP)
    c.line(M,[(1+q*math.cos(2.2*q),1+q*math.sin(2.2*q)) for q in np.linspace(.4,3,9)],(96,52,60),1.1)
def bunches(c):                                                      # tan cream with one big bouquet every five inches
    for i,j,x,y in rows(5,5,False,0): bouquet(c,c.at(x,y,0))
def trailing(c):                                                     # grey-blue with cream vines, leaves and little clustered flowers
    A,B=(232,229,216),(176,180,186)
    for x,y,_ in c.spots(31,9000):
        T=c.at(x,y,c.R.random()*TAU);f=c.R.choice([-1,1]);z=c.R.uniform(.9,1.12);q=lambda P:[(u*z,v*f*z) for u,v in P]
        c.line(T,q([(-21,7),(-13,1),(-3,-1),(8,3),(17,10)]),A,1.1);c.line(T,q([(-3,-1),(2,-9),(9,-13)]),A,1.);c.line(T,q([(-13,1),(-15,-8)]),A,1.)
        for u,v,a,l in((-21,7,2.7,12),(-21,7,1.7,11),(-20,6,-2.5,8),(9,-13,-.3,11),(9,-13,-1.4,11)):
            a=a*f if f>0 else -a;p=q([(u,v)])[0];c.leaf(T,p[0],p[1],a,l*z,5.6*z,A);c.line(T,[p,(p[0]+l*.6*z*math.cos(a),p[1]+l*.6*z*math.sin(a))],B,.6)
        for u,v,r in((17,10,4.8),(10,14,4.6),(18,1.5,4.2),(-15,-9,4.6),(-1,7,3.8)): p=q([(u,v)])[0];posy(c,move(T,*p),r*z,A,(196,197,196),(188,176,140),6,c.R.random()*6,.95)
def ditsy(c):                                                        # beige with fine blue vines, orange flowers, tiny blue and violet stars, olive leaves
    P=c.spots(17,16000)
    for x,y,_ in P:
        T=c.at(x,y,c.R.random()*TAU);f=c.R.choice([-1,1]);V=(104,118,154);c.line(T,[(-10,5*f),(-5,1*f),(0,-1*f),(6,1*f),(11,6*f)],V,1.);c.line(T,[(0,-1*f),(4,-6*f),(9,-7*f)],V,.9);c.line(T,[(-5,1*f),(-8,-5*f)],V,.9)
        for u,v,a in((-10,5*f,2.6*f),(6,1*f,-.6*f),(-3,-1*f,-1.8*f)): c.leaf(T,u,v,a,5.6,2.4,(150,138,72))
        posy(c,move(T,-9,-7*f),3.9,(226,122,78),(194,88,58),(240,176,110),5,c.R.random()*6,1.);k=[(84,98,146),(124,98,148)][c.R.integers(2)]
        for a in range(5): c.leaf(T,10,-8*f,a*TAU/5,3.4,1.7,k)
        c.dot(T,12,7*f,1.8,(226,132,90))
OAK=blob([(0,-1),(.2,-.78),(.46,-.8),(.38,-.5),(.7,-.42),(.5,-.12),(.72,.12),(.38,.3),(.36,.62),(.08,.66),(0,1),(-.08,.66),(-.36,.62),(-.38,.3),(-.72,.12),(-.5,-.12),(-.7,-.42),(-.38,-.5),(-.46,-.8),(-.2,-.78)])
def borderprint(c):                                                  # gold stripes with rose sprays between them
    G=(206,172,104);D=(130,100,62);bands(c,8,[(6,G),(2.2,D),(4,(236,216,164)),(1.6,D),(6,(224,196,132)),(89,(247,229,196)),(6,(224,196,132)),(1.6,D),(4,(236,216,164)),(2.2,D),(5.4,G)],.5)
    for i in range(16):
        for j in range(8):
            x=(i+.5*(j%2)+.25)*N/16;y=(j+.5)*N/8;T=c.at(x,y,c.R.normal(0,.12)+(math.pi if (i+j)%2 else 0));S=(134,140,112)
            c.line(T,[(-31,7),(-16,-3),(0,2),(16,-5),(31,4)],S,1.4)
            for u,v,a in((-25,-2,-1),(-20,9,1.2),(9,-11,-1),(24,9,1),(27,-8,-.6),(-6,13,2)): c.leaf(T,u,v*1.2,a,17,9,S);c.leaf(T,u+1,v*1.2,a,11,3.4,(176,180,146))
            for u,v,r in((-13,-6,8.5),(-2,6,9.5),(12,5,8),(17,-11,6),(-27,8,5.5)): posy(c,move(T,u,v*1.25),r*1.28,(208,122,98),(158,80,64),(238,204,140),5,c.R.random()*6,1.)
def nightbloom(c):                                                   # binding: near-black navy, blue shadows, light blue drawn tulips, leaves and curls
    L,F,G=(132,176,206),(62,98,132),(40,62,92)
    for x,y,_ in c.spots(40,5000): c.poly(c.at(x,y,c.R.random()*TAU),blob([(u*c.R.uniform(.8,1.2),v*c.R.uniform(.8,1.2)) for u,v in oval(22,13,0)[::3]],2),(29,46,84))
    P=c.spots(60,9000)
    for x,y,_ in P:
        T=c.at(x,y,c.R.random()*TAU);z=c.R.uniform(1.4,1.65)
        c.line(T,[(0,10*z),(2,17*z),(-2,23*z)],L,1.6);c.line(T,[(-2+u,25*z+v) for u,v in spiral(8,1.4,18)],L,1.3)
        for s in(-1,1): M=move(T,s*3,14*z,s*1.9);petal(c,M,0,0,-math.pi/2,17*z,9*z,L);petal(c,M,0,-.6,-math.pi/2,14.8*z,6.8*z,F);c.line(M,[(0,-2),(0,-12*z)],L,.8)
        for a,l in((-.85,15),(.85,15),(-.45,18),(.45,18),(0,19)): M=move(T,0,8*z,a);S=lambda k,e:[(u*k*z,v*k*z) for u,v in blob([(0,0),(-4.6,-.42*l),(-3,-.78*l),(0,-l*1.1),(3,-.78*l),(4.6,-.42*l)],2)];c.poly(M,S(1.1,0),L);c.poly(M,[(u,v-.9) for u,v in S(.94,0)],F if a else (84,124,158));c.line(M,[(0,-4),(0,-l*.7*z)],L,.8)
solid=lambda c:None
PLAIN={'a_w':((222,223,226),pique(.02)),'a_n':((27,35,62),pique(.09)),'a_nd':((35,40,76),nap((.12,3.4,8),(.05,16))),'a_d':((93,112,136),nap((.07,1.3),(.022,6))),'a_b':((142,155,172),nap((.03,2),(.025,16))),'a_B':((106,128,150),nap((.04,2),(.025,12))),
 'a_h':((152,172,184),pique(.05,130)),'a_g':((150,153,163),satin),'a_u':((122,117,128),nap((.03,2.4),(.03,18))),'a_pl':((82,79,96),nap((.06,2),(.055,11))),'a_cord':((112,112,130),wale),'a_q':((180,214,210),nap((.045,1.5,2.2),(.018,9))),'a_P':((206,224,222),nap((.04,1.5,2.2),(.018,9))),
 'a_l':((188,200,210),nap((.02,3),(.02,18))),'a_t':((112,143,163),nap((.05,2),(.035,9))),'a_e1':((84,110,150),nap((.06,1.3,5),(.03,14))),'a_e2':((134,152,184),nap((.05,1.3,5),(.03,14))),'a_e3':((62,71,106),nap((.06,1.3,5),(.03,14))),'a_e4':((100,104,122),nap((.05,2),(.04,11))),'a_e5':((180,214,210),nap((.045,1.5,2.2),(.018,9)))}
REC.update(PLAIN);ALT.update({k:(0,mixc(v[0],(255,255,255),.08),.6) for k,v in PLAIN.items()})
TB,TW,TR,TS,TK=(234,202,150),(240,220,182),(204,108,70),(116,136,156),(74,76,92)
REC.update({
 'a_mid':((200,200,200),lambda c:woven(c,(16,[(11,(196,176,176)),(3,(150,128,130)),(9,(188,166,168)),(5,(120,98,104))]),(23,[(9,(214,194,192)),(3,(92,74,82)),(4,(44,36,46)),(3,(92,74,82))]),.42)),
 'a_ser':((200,200,200),lambda c:(bands(c,6,[(20,(44,108,176)),(13,(190,32,52)),(21,(34,32,56)),(9.5,(116,166,64)),(3.6,(190,40,56)),(43,(206,192,168)),(3.6,(190,40,56)),(9.5,(116,166,64)),(21,(34,32,56)),(13,(190,32,52)),(20,(44,108,176))],1.4),nap((.05,2,4))(c))),
 'a_cone':((228,208,176),bunches),'a_frost':((134,144,166),trailing),'a_fl2':((232,213,178),ditsy),
 'a_kp':((200,200,200),lambda c:woven(c,(13,[(17,(46,82,88)),(2.4,(206,158,92)),(17,(46,82,88)),(1.8,(216,220,208)),(3,(46,82,88)),(1.8,(216,220,208)),(4,(46,82,88)),(2.4,(206,158,92)),(4,(46,82,88)),(1.8,(216,220,208)),(3,(46,82,88)),(1.8,(216,220,208))]))),
 'a_chk':((200,200,200),lambda c:woven(c,(61,[(5.6,(80,94,142)),(3.2,(224,218,212)),(2.6,(142,104,98)),(3.2,(224,218,212))]))),
 'a_tan12':((200,200,200),lambda c:woven(c,(13,[(21,TB),(6,TS),(3,TW),(9,TR),(3,TB),(22,TB),(5,TS),(3,TB),(1.6,TK),(5,TB)]),(11,[(19,TR),(25,TB)]+[(1.7,TK),(3.6,TW)]*4+[(1.7,TK),(6,TS),(20,TB)]),.5)),
 'a_fbor':((246,226,190),borderprint),'a_bd17':((22,27,44),nightbloom),
})
ALT.update({**{k:(0,None,.12) for k in('a_mid','a_ser','a_kp','a_chk','a_tan12','a_fbor')},'a_cone':(0,(220,198,164),.6),'a_frost':(0,(124,135,158),.6),'a_fl2':(0,(226,205,170),.6),'a_bd17':(0,(17,21,36),.8)})
RING=['a_mid','a_w','a_ser','a_n','a_cone','a_d','a_frost','a_b','a_kp','a_q','a_chk','a_nd','a_tan12']
ODD={'a_g':[(4,-3),(7,0),(0,7),(-3,4),(-7,0),(0,-7)],'a_u':[(4,3),(-5,-2),(-6,1)],'a_cord':[(7,-2),(8,1),(1,-8),(-8,-1),(-8,1),(-2,7),(2,7)],'a_pl':[(11,0),(10,-1),(6,-5),(2,-9),(-1,-10),(-5,-6),(-9,-2),(-11,0),(-7,4),(-3,8),(-1,10),(1,10),(5,6),(9,2)],
 'a_B':[(1,-6),(2,-5),(3,-4),(-2,-5)],'a_h':[(6,-1),(5,-2),(6,1),(-5,2)],'a_t':[(9,0),(0,-9),(-1,8)],'a_l':[(6,-3),(3,-6),(-2,-7),(-3,-6),(-7,-2),(-7,2),(3,6)],'a_P':[(-6,-3),(-5,-4),(-6,3),(-5,4),(4,5),(5,4),(6,3)],'a_b':[(-4,5)],'a_fl2':[(12,0),(3,-9),(0,12),(0,-12),(-12,0)],
 'a_fbor':[(8,-4),(7,-5),(5,-7),(-4,-8),(-5,-7),(-7,-5),(-9,3),(-8,4),(-6,6),(7,5),(5,7),(4,8),(2,10),(-1,11),(-10,-2)]}
EDGES={(7,6):3,(8,5):2,(9,4):4,(10,3):1,(11,2):5,(12,1):3,(13,0):3,(12,-1):3,(6,7):1,(10,-3):1,(9,-4):1,(8,-5):1,(7,-6):1,(6,-7):3,(5,-8):2,(4,-9):3,(3,-10):1,(2,-11):5,(1,-12):5,(-11,2):4,(-10,3):1,(-9,4):2,(-8,5):1,(-7,6):3,(-6,7):2,(-5,8):4,(-4,9):1,(-3,10):4,(-5,-8):1,(-4,-9):1,(-7,-6):1}
def world():
    odd={q:f for f,L in ODD.items() for q in L};h=4.5/2**.5;S=26*h;t=Art(S,S,17,24);R=np.random.default_rng(5);X=lambda x,y:(S/2+x*h,S/2+y*h)
    t.box(0,0,S,S,'a_e1')
    for a in range(-13,14):
        for b in range(-13,14):
            r=abs(a)+abs(b);x,y=a-b,a+b
            if r<=12:
                f=odd.get((a,b),RING[r]);ang=45 if f in('a_ser','a_mid') else 45+90*int(R.integers(4));at=None
                if f=='a_cone':                                      # the bouquet stands upright in its square, its top to the outside; now and then the seam cuts it
                    ang=(0 if y==-r else 180) if abs(y)==r else (90 if x>0 else 270);g=34 if R.random()<.25 else 7;at=((int(R.integers(5))+.25)*U/5+R.uniform(-g,g),(int(R.integers(5))+.5)*U/5+9+R.uniform(-g,g))
                if f=='a_fbor': at=(R.uniform(0,U),(int(R.integers(8))+.5)*U/8+R.uniform(-26,26))
                t.poly([X(x,y-1),X(x+1,y),X(x,y+1),X(x-1,y)],f,ang,at,R.uniform(.97,1.03))
            elif r==13:                                              # the half squares along the edge (the four corners are quarter ones)
                k=EDGES.get((a,b)) or int(R.choice([1,1,3,1,5]));m=max(abs(x),abs(y))
                P=[(x,y-1),(x+1,y),(x,y+1),(x-1,y)];P=[(u,v) for u,v in P if max(abs(u),abs(v))<=13]
                if abs(x)==13 and abs(y)==13: P=[(x,y),(x-np.sign(x),y),(x,y-np.sign(y))]
                t.poly([X(*q) for q in P],f'a_e{k}',45)
    return hem(t.done(),S+1.6)
back17=lambda c:None                                                 # her backing is a plain dark blue
# ---------- 18: twisting ribbons. Plum ribbons fold back and forth, the printed ones wave from side to side; all measured in ribbon widths
def paint(c,a): c.im=Image.fromarray(np.asarray(a).clip(0,255).astype('uint8'));c.d=ImageDraw.Draw(c.im,'RGBA')
def ramp(v,cols): v=np.clip(v,0,1)*(len(cols)-1);i=np.minimum(v.astype(int),len(cols)-2);f=(v-i)[...,None];C=np.array(cols,'float32');return C[i]*(1-f)+C[i+1]*f
def noise2(c): v=noise(c.R,1.5,3);return v/v.std()
def dyed(c,cols,tide,turns=1.9):                                     # hand-dyed cotton: clouds of colour with crinkled tide marks where the dye stopped
    a,b,d,e=(noise(c.R,p,l) for p,l in((2.3,3),(2.1,8),(.8,24),(1.6,22)));a,b,d,e=(v/v.std() for v in(a,b,d,e));t=(a*.6+b*.34+e*.085)*turns%1
    z=.5+a*.1+b*.07+d*.05+.62*(.5-t);m=np.clip(.55+.5*noise2(c),.12,1);k=(np.clip((t-.62)/.36,0,1)**2*.6+np.clip(1-np.abs(t-.94)/.07,0,1)*.4)*m
    paint(c,ramp(z,cols)*(1-k[...,None])+np.array(tide,'float32')*k[...,None])
def wax(c,ink,gap=96):                                               # feathery scrolls with beads, left pale by the wax
    P=c.spots(gap,6000)
    for x,y,_ in P:
        T=c.at(x,y,c.R.random()*TAU);f=c.R.choice([-1,1]);z=c.R.uniform(.8,1.1);S=[(a,b*f) for a,b in spiral(32*z,1.35,40,.8)];tail=[((32+30*u)*z*math.cos(-u*1.9),(32+30*u)*z*math.sin(-u*1.9)*f) for u in np.linspace(0,1,16)];c.line(T,S,ink,2.3);c.line(T,tail,ink,2.3)
        for a in np.linspace(.25,5.6,17): c.dot(T,41*z*math.cos(a),41*z*math.sin(a)*f,2.5,ink)
        for i in range(3,30,4):
            (a,b),(a2,b2)=S[i],S[i+1];g=math.atan2(b2-b,a2-a)
            for q in(-1,1): c.leaf(T,a,b,g+q*.95,10.5*z*(1-i/50),4.4*z,ink)
        for i in range(3,16,3):
            (a,b),(a2,b2)=tail[i-1],tail[i];g=math.atan2(b2-b,a2-a)
            for q in(-1,1): c.leaf(T,a,b,g+q*.9,13*z,5*z,ink)
            c.dot(T,a+9*math.cos(g+1.57),b+9*math.sin(g+1.57),1.8,ink)
    for x,y,_ in c.spots(34,8000,pre=[(a,b,gap*.94) for a,b,_ in P]):
        T=c.at(x,y,c.R.random()*TAU);c.line(T,[(-15,3),(-4,-2),(13,2)],ink,1.8)
        for i in range(4):
            for q in(-1,1): c.leaf(T,-13+i*7.5,0,q*.85,9,4,ink)
def jewel(c):                                                        # green, violet and night blue running into each other
    f=[noise(c.R,1.6,2.6) for _ in range(4)];f=np.stack([v/v.std() for v in f]);w=np.exp(f*2.3);w/=w.sum(0);C=np.array([(118,204,92),(158,44,156),(42,54,112),(96,150,150)],'float32');b=noise(c.R,.9,16);b=b/b.std()
    paint(c,np.tensordot(w.transpose(1,2,0),C,1)*(1+.075*b[...,None]));wax(c,(208,240,196))
def stone(c):                                                        # warm grey with outlined flowers in yellow, mint and pink, black bamboo strokes and butterflies
    b=noise(c.R,1.3,4);b=b/b.std();d=noise(c.R,.9,18);d=d/d.std();paint(c,ramp(.5+b*.2+d*.08,[(136,126,126),(166,156,152),(190,180,172)]));D=(44,44,48);A=[(238,236,170),(190,232,196),(238,212,212),(234,238,206)]
    P=c.spots(76,6000)
    for x,y,_ in P:
        T=c.at(x,y,c.R.random()*TAU);k=c.R.random();h=A[c.R.integers(4)]
        for _ in range(int(c.R.integers(1,4))): a=c.R.random()*TAU;u=c.R.uniform(18,34);M=move(T,u*math.cos(a),u*math.sin(a),a+c.R.normal(0,.5));[c.line(M,[(-17,v),(18+c.R.uniform(-5,5),v*.8)],D,2.1) for v in(-3.4,0,3.4)]
        if k<.62:
            n=int(c.R.integers(8,12));r=c.R.uniform(22,31)
            for i in range(n): a=i*TAU/n;petal(c,T,4*math.cos(a),4*math.sin(a),a,r,r*.52,h);petal(c,T,8*math.cos(a),8*math.sin(a),a,r*.74,r*.3,mixc(h,(158,148,146),.62));c.line(T,[(9*math.cos(a),9*math.sin(a)),(r*.72*math.cos(a),r*.72*math.sin(a))],h,1)
            c.dot(T,0,0,r*.27,h);c.dot(T,0,0,r*.17,(120,104,92));[c.dot(T,r*.11*math.cos(a),r*.11*math.sin(a),1.3,h) for a in(0,2.1,4.2)]
        else:
            for q in(-1,1):
                for a,r,w in((.75,31,23),(2.15,23,18)): petal(c,T,0,0,q*a,r,w,h);petal(c,T,6*math.cos(q*a),6*math.sin(q*a),q*a,r*.66,w*.62,mixc(h,(154,144,142),.6));c.dot(T,r*.66*math.cos(q*a),r*.66*math.sin(q*a),2.6,h)
                c.line(T,[(8,0),(16,q*5),(21,q*4)],D,1.3)
            c.line(T,[(-10,0),(10,0)],D,3.6)
    for x,y,_ in c.spots(30,8000,pre=[(a,b,74) for a,b,_ in P]):
        T=c.at(x,y,c.R.random()*TAU);h=A[c.R.integers(4)]
        if c.R.random()<.55: [c.line(T,[(4*math.cos(a),4*math.sin(a)),(11*math.cos(a+.3),11*math.sin(a+.3))],h,1.5) for a in np.arange(6)*TAU/6]
        else: c.leaf(T,-10,0,0,21,8,h);c.leaf(T,-6,0,0,14,3.6,(154,144,142))
REC.update({'a_plumD':((112,34,74),lambda c:dyed(c,[(84,20,54),(114,34,76),(132,46,88),(152,68,104)],(56,8,36))),'a_plumL':((152,48,124),lambda c:dyed(c,[(122,28,100),(148,44,122),(166,60,138),(190,92,160)],(88,12,72))),
 'a_jewel':((90,120,130),jewel),'a_stone':((142,132,130),stone),'a_ink':((24,23,27),lambda c:(leaves(c,0,30,15,26,[(33,32,37),(30,29,33)]),curls(c,(35,34,39),11,34,2)))})
ALT.update({'a_ink':(0,(18,17,21),.7)})
def ribbons():
    w=6.5;r=.73*w;m=2.;P=2*w;n=7;H=(.5+2*n)*w+2*m;W=5*w+8*r+2*m;t=Art(W,H,18,21);R=t.R;I='a_ink'
    t.box(0,0,W,m,I);t.box(0,H-m,W,m,I);t.box(0,m,m,H-2*m,I);t.box(W-m,m,m,H-2*m,I);x=m
    for col in 'PSPJPSPJP':
        q=lambda pts,f,**k:t.poly([(x+a,m+b) for a,b in pts],f,**k)
        if col=='P':                                                 # light square on its point, then the dark fold across, over and over
            y=.5*w;q([(0,0),(w/2,0),(0,w/2)],I);q([(w/2,0),(w,0),(w,w/2)],I);h=w/2
            for i in range(n):
                q([(0,y),(h,y-h),(w,y),(h,y+h)],'a_plumL',tint=R.uniform(.94,1.05));q([(w,y),(w,y+w),(h,y+h)],I)
                q([(0,y),(w,y+w),(w,y+P),(0,y+w)],'a_plumD',tint=R.uniform(.92,1.05));y+=P
                if i<n-1: q([(0,y-w),(h,y-h),(0,y)],I)
                else: q([(0,y-w),(w,y),(0,y)],I)
            x+=w
        else:                                                        # half wheels of four wedges, left and right in turn along the middle line
            L=H-2*m;k=13;d=(L-2*r)/(k-1);f={'S':'a_stone','J':'a_jewel'}[col];s=r*.5**.5;X=r
            for side in(-1,1):
                Q=lambda pts,fab,**z:q([(X+side*a,b) for a,b in pts],fab,**z);last=0
                for i in range(0 if side<0 else 1,k,2):
                    c=r+i*d;top=c-r
                    if top>last+.01: Q([(0,last),(r,last),(r,top),(0,top)],I)
                    O=[(0,c-r),(s,c-s),(r,c),(s,c+s),(0,c+r)]
                    for v in(1,-1): Q([(0,c-v*r),(r,c-v*r),(s,c-v*s)],I);Q([(r,c-v*r),(r,c),(s,c-v*s)],I)
                    for a,b in zip(O,O[1:]): Q([(0,c),a,b],f,ang=float(R.uniform(0,360)))
                    last=c+r
                if last<L-.01: Q([(0,last),(r,last),(r,L),(0,L)],I)
            x+=2*r
    return hem(t.done(),H+1.6)
def back18(c):                                                       # deep plum with wax scrolls in violet and mint
    dyed(c,[(70,18,54),(96,28,72),(118,40,92),(138,58,112)],(44,8,32));wax(c,(206,150,196),104)
    for x,y,_ in c.spots(88,3000): posy(c,c.at(x,y,c.R.random()*TAU),13,(178,222,176),(54,40,70),(236,226,150),6)
# ---------- 19: christmas stars
def caps(c):                                                         # cream with small sage woolly hats
    for x,y,_ in c.spots(57,8000):
        T=c.at(x,y,c.R.random()*TAU);A=(180,194,168);B=(206,212,190);z=c.R.uniform(.88,1.08);c.poly(T,[(u*z,v*z) for u,v in blob([(-10,4),(-8,-5),(0,-10),(8,-6),(11,4),(0,6)])],B);c.line(T,[(-10*z,4*z),(-6*z,-7*z),(1*z,-10*z),(8*z,-6*z),(11*z,4*z)],A,1.6)
        for u in(-5,0,5): c.line(T,[(u*z,5*z),(u*.55*z,-7*z)],A,1.1)
        c.line(T,[(-11*z,7*z),(0,9*z),(12*z,7*z)],A,5);c.line(T,[(-10*z,7*z),(0,9*z),(11*z,7*z)],B,2.4);c.dot(T,-1*z,-14*z,4.6*z,A);c.dot(T,-1.4*z,-14.4*z,2.8*z,B)
def willow(c):                                                       # black, crowded with small sage leaves
    for x,y,_ in c.spots(8.2,26000):
        a=c.R.random()*TAU;T=c.at(x,y,a);k=c.R.uniform(.8,1.15);A=[(150,172,140),(122,150,116),(176,188,150),(104,134,104)][c.R.integers(4)];c.leaf(T,-9*k,0,0,19*k,7.4*k,A);c.leaf(T,-7*k,0,0,15*k,3.6*k,(62,88,66));c.line(T,[(-9*k,0),(8*k,0)],A,.8)
HOLLY=blob([(0,-1),(.16,-.72),(.44,-.62),(.3,-.36),(.56,-.12),(.32,.08),(.5,.38),(.22,.46),(.1,.78),(0,1),(-.1,.78),(-.22,.46),(-.5,.38),(-.32,.08),(-.56,-.12),(-.3,-.36),(-.44,-.62),(-.16,-.72)],3)
def hollyleaf(c,T,x,y,a,l):
    M=move(T,x,y,a);G=(196,170,104);c.poly(M,[(u*l*.62*1.16,v*l*.55-l*.5) for u,v in HOLLY],G);c.poly(M,[(u*l*.5,v*l*.45-l*.5) for u,v in HOLLY],(74,82,46));c.poly(M,[(max(0,u)*l*.46,v*l*.42-l*.5) for u,v in HOLLY],(104,104,62));c.line(M,[(0,l*.08),(0,-l*.92)],G,1.1)
def holly(c):                                                        # red with gold-edged holly
    curls(c,(164,18,28),12,34,2)
    for x,y,_ in c.spots(33,9000):
        T=c.at(x,y,c.R.random()*TAU);k=c.R.random();n=3 if k<.36 else 2 if k<.62 else 1
        for i in range(n): hollyleaf(c,T,0,0,(i-(n-1)/2)*1.15+c.R.normal(0,.12),c.R.uniform(17,21))
        if n>1: c.line(T,[(0,0),(1,7),(4,11)],(196,170,104),1.3)
def pine(c):                                                         # dark pine boughs with round red ornaments
    for x,y,_ in c.spots(34,9000):
        T=c.at(x,y,c.R.random()*TAU);A=[(48,96,66),(66,118,78),(38,80,58),(92,138,92)]
        for i in range(15):
            u=-26+i*3.6
            for q in(-1,1): c.line(T,[(u,0),(u+13+c.R.uniform(-2,3),q*c.R.uniform(9,14))],A[c.R.integers(4)],1.4)
        c.line(T,[(-28,0),(27,0)],(84,74,50),1.8)
    for x,y,_ in c.spots(50,8000):
        T=c.at(x,y);z=c.R.uniform(8.4,10.2);c.dot(T,1,1.6,z*1.1,(14,34,26));c.dot(T,0,0,z,(176,34,28));c.dot(T,-1.2,-1.2,z*.78,(212,56,38));c.dot(T,-2.6,-2.8,z*.42,(238,112,76));c.dot(T,-3.4,-3.8,z*.16,(255,226,200));c.poly(T,[(-2.6,-z-2.6),(2.6,-z-2.6),(2.2,-z+1),(-2.2,-z+1)],(206,176,104))
def poinsettia(c):                                                   # warm grey with sprays of little red poinsettias
    P=c.spots(37,8000)
    for x,y,_ in P:
        T=c.at(x,y,c.R.random()*TAU);G=(74,82,58);c.line(T,[(-24,9),(-10,1),(4,-1),(20,8),(28,4)],(96,92,74),1.3)
        for u,v,a in((-22,8,2.6),(-15,4,-1.2),(14,5,1.4),(22,7,-.8),(27,4,.3),(6,0,1.9)): c.leaf(T,u,v,a,12,4.6,G if a>0 else (118,126,96))
        for u,v,r in((-3,-3,11),(9,-9,8)):
            M=move(T,u,v,c.R.random()*6)
            for i in range(6): c.leaf(M,0,0,i*TAU/6,r,r*.42,(168,24,40))
            for i in range(6): c.leaf(M,0,0,i*TAU/6+.5,r*.68,r*.34,(216,62,74))
            c.dot(M,0,0,1.8,(236,206,128))
    for x,y,_ in c.spots(17,9000,pre=[(a,b,32) for a,b,_ in P]): T=c.at(x,y,c.R.random()*TAU);c.leaf(T,-5,0,0,11,4,(100,106,82));c.dot(T,7,1,1.6,(178,36,48))
def pines(c):                                                        # brick red with little trees and snow dots
    P=c.spots(24,9000)
    for x,y,_ in P:
        T=c.at(x,y,c.R.normal(0,.35));z=c.R.uniform(.85,1.15)
        for k,(v,w) in enumerate(((7,8.6),(2,6.8),(-3,4.8))): c.poly(T,[(-w*z,v*z),(0,(v-9)*z),(w*z,v*z)],((40,96,48),(56,118,58),(82,142,74))[k])
        c.poly(T,[(-1.4*z,7*z),(1.4*z,7*z),(1.4*z,10.5*z),(-1.4*z,10.5*z)],(84,52,34));[c.dot(T,u*z,v*z,1.1,(236,226,190)) for u,v in((-4,5),(3,3),(0,-2),(5,6))]
    for x,y,_ in c.spots(12,14000,pre=[(a,b,24) for a,b,_ in P]): c.dot(c.at(x,y),0,0,c.R.uniform(1.6,2.9),(246,240,224) if c.R.random()<.72 else (214,96,72))
# her border print is full of winter animals; these little ones are drawn new, in the same spirit
def critter(c,kind,x,y,z,f,tilt=0):
    T=c.at(x,y,tilt);E=lambda u,v,rx,ry,a,col:c.poly(T,[(f*(u+p)*z,(v+q)*z) for p,q in oval(rx,ry,a)],col);L=lambda P,col,w:c.line(T,[(f*u*z,v*z) for u,v in P],col,w*z);S=lambda P,col:c.poly(T,[(f*u*z,v*z) for u,v in P],col)
    TAN,TD,CR,RED,GR,INK,SM,SD=(204,160,106),(158,112,70),(246,238,222),(188,34,44),(74,122,78),(34,32,38),(122,124,132),(84,86,96)
    if kind in(0,1):                                                 # reindeer, and moose with a small bird riding along
        m=kind==1;A,B=((196,152,100),(140,98,62)) if m else (TAN,TD)
        for u,k,q in((-19,-3,B),(9,3,B),(-13,3,A),(15,-2,A)): L([(u,10),(u+k*.6,24),(u+k,37)],q,5);L([(u+k,36),(u+k,39)],INK,4.6)
        E(-1,4,25,13.5,-.04,B);E(-1,2,24,12,-.04,A);E(-3,10,17,5,0,mixc(A,CR,.55));S([(10,-2),(19,-22),(30,-20),(23,9)],A);E(29,-23,12.5,7.6,.22,A);E(38,-20,5.4,4.4,.2,mixc(A,CR,.5) if not m else B);E(41,-21.5,2.6,2.2,0,RED if not m else INK);E(20,-29,6,2.7,-2.6,A);c.dot(T,f*30*z,-25*z,1.5*z,INK);E(-26,-1,4.5,2.8,-.7,CR)
        if m:
            for q in(0,7): S([(23-q,-29),(16-q,-42),(6-q,-45),(9-q,-50),(17-q,-49),(20-q,-55),(25-q,-49),(31-q,-54),(31-q,-46),(36-q,-45),(30-q,-38),(27-q,-29)],CR if q==0 else (222,210,188))
        else:
            for q in(0,6): L([(22+q,-29),(17+q,-39),(19+q,-52)],CR,2.4);L([(17+q,-39),(9+q,-46)],CR,2);L([(18+q,-45),(26+q,-51)],CR,2)
        S([(-13,-9),(9,-10),(10,8),(-12,9)],RED);L([(-13,8),(10,7)],CR,2);L([(-12,-3),(9,-4)],CR,1.3);L([(13,-6),(25,-7)],GR,3.4)
        if m: E(-2,-15,6,4.4,-.2,(214,92,60));c.dot(T,f*4*z,-19*z,3.4*z,(214,92,60));S([(7,-19.6),(10.5,-18.4),(7,-17.6)],(236,186,80))
    elif kind==2:                                                    # snowman with bunting and a friend's lantern
        L([(-13,-6),(-26,-15),(-30,-23)],TD,2);L([(-26,-15),(-33,-16)],TD,1.6);L([(13,-6),(25,-1)],TD,2);E(0,21,21,18,0,(214,218,226));E(-1.5,19.5,19.5,16.6,0,CR);E(0,-4,14.5,13,0,(216,220,228));E(-1,-5,13.4,12,0,CR);E(0,-24,10.5,10,0,(218,222,230));E(-.8,-24.8,9.8,9.2,0,CR)
        S([(-10.5,-29),(10.5,-29),(8,-39),(0,-43),(-8,-39)],GR);L([(-11,-29),(11,-29)],(118,158,112),4);c.dot(T,0,-44*z,3.6*z,CR);L([(-9,-16),(0,-13.5),(9,-16)],RED,4.2);S([(4,-14),(9,-15),(12,1),(6,2)],RED)
        for u in(-4,4): c.dot(T,f*u*z,-26*z,1.4*z,INK)
        S([(0,-24),(11,-21.5),(0,-20.6)],(232,130,50));[c.dot(T,0,v*z,1.6*z,INK) for v in(-7,0)];L([(-17,14),(-8,18),(0,19),(8,18),(16,14)],TD,1)
        for i,u in enumerate((-13,-6,1,8)): S([(u,17),(u+6,17.6),(u+3,25)],(RED,GR,(228,176,84),RED)[i])
        L([(25,-1),(25,5)],INK,1.2);S([(21,5),(29,5),(28,15),(22,15)],(238,196,96))
    elif kind==3:                                                    # bear with a scarf on a sled
        L([(-34,26),(28,26),(37,19),(35,12)],TD,3.2);L([(-32,20),(30,20)],TAN,4.4)
        for u in(-22,0,20): L([(u,20),(u,26)],TD,2.6)
        E(-6,4,20,15.5,0,SD);E(-7,2.5,18.6,14,0,SM);E(16,14,11,5,0,SD);E(12,2,10,5,.7,SM);E(7,-18,11.6,10.4,0,SD);E(6.6,-18.8,10.8,9.6,0,SM);E(-1,-27,3.8,3.8,0,SD);E(13,-28,3.8,3.8,0,SD);E(12,-15.6,6,4.6,0,(206,200,196));c.dot(T,f*15.6*z,-17.4*z,2*z,INK);c.dot(T,f*8*z,-21*z,1.4*z,INK);L([(-2,-9),(6,-7),(14,-9)],(154,186,84),4.6);L([(-2,-9),(-14,-13),(-23,-9)],(154,186,84),4.4)
        S([(-29,20),(-29,8),(-17,8),(-17,20)],RED);L([(-23,8),(-23,20)],CR,1.8);L([(-29,14),(-17,14)],CR,1.8)
    elif kind==4:                                                    # fox on skis
        L([(-28,33),(26,31),(33,26)],(230,190,110),2.8);L([(-22,38),(30,36),(37,31)],(230,190,110),2.8);E(-20,12,16,6.6,.5,(206,116,58));E(-30,6.5,6.5,5,.5,CR);L([(-3,16),(-6,31)],(168,88,44),5.4);L([(5,16),(10,34)],(206,116,58),5.4);E(0,4,11.5,16,.12,(206,116,58));E(4,6,6,11.5,.12,CR);E(6,-18,11.4,9.4,.1,(214,124,62));S([(-4,-23),(-4,-36),(5,-27)],(206,116,58));S([(6,-27),(14,-36),(15,-23)],(206,116,58));S([(4,-15),(21,-13),(6,-9.6)],CR);c.dot(T,f*20.6*z,-13.2*z,2*z,INK);c.dot(T,f*9*z,-19.6*z,1.5*z,INK)
        L([(-8,-7),(2,-5),(11,-7)],GR,4.6);L([(-6,-6),(-17,-12)],GR,4);L([(6,0),(19,3)],(168,88,44),4.4);L([(19,-3),(15,34)],CR,1.6);L([(-4,0),(-9,34)],CR,1.6)
    elif kind==5:                                                    # little snowy tree with a star
        S([(-3,24),(3,24),(3,33),(-3,33)],TD)
        for v,w in((25,19),(12,15),(0,11),(-11,7)): S([(-w,v),(0,v-19),(w,v)],(52,100,64));L([(-w+1,v-.5),(-w*.45,v-3.6),(0,v-1),(w*.45,v-3.6),(w-1,v-.5)],CR,2.2)
        for u,v in((-8,18),(6,16),(-4,6),(5,3),(0,-7)): c.dot(T,f*u*z,v*z,1.9*z,(214,64,58))
        S([(u,v-34) for u,v in star(7,.45)],(240,196,92))
def frolic(c):
    for i,j,x,y in rows(11,9,False,0):
        k=(0,2,4,1,5,3,0,4,2,3,5)[(i+j*4)%11];critter(c,k,x+c.R.uniform(-9,9)*K,y+c.R.uniform(-7,7)*K,(1.,.98,1.12,1.1,1.12,1.05)[k]*c.R.uniform(.96,1.04),(1,-1)[(i+j)%2],c.R.normal(0,.05))
    for i,j,x,y in rows(11,9,False,0):
        X,Y=x+N/22,y+(-36 if (i+j)%2 else 34)*K;T=c.at(X,Y,c.R.random()*6);q=(i*2+j)%3
        if q<2: c.poly(T,[(u*c.R.uniform(.9,1.1),v*c.R.uniform(.9,1.1)) for u,v in star(15,.42)],(40,30,44))
        else:
            c.line(T,[(0,13),(0,-13)],(236,226,206),1.4)
            for v in(-8,-2,4): c.leaf(T,0,v+4,-.7,9,4,(236,226,206));c.leaf(T,0,v+4,-2.44,9,4,(236,226,206))
            c.dot(T,0,-14,2.2,(214,64,58))
def linen(c,A,B): marble(c,[A,B],2600);[c.d.line([(0,y),(N,y+c.R.uniform(-6,6))],fill=tuple(B if c.R.random()<.5 else A)+(46,),width=int(c.R.integers(2,5))) for y in c.R.random(420)*N];[c.d.line([(x,0),(x+c.R.uniform(-6,6),N)],fill=tuple(B if c.R.random()<.5 else A)+(46,),width=int(c.R.integers(2,5))) for x in c.R.random(420)*N]
REC.update({
 'a_xc':((246,238,220),caps),'a_xL':((26,34,30),willow),'a_xH':((168,28,36),holly),'a_xB':((20,48,36),pine),'a_xP':((206,202,188),poinsettia),'a_xT':((158,42,36),pines),
 'a_xM':((200,200,200),lambda c:woven(c,(42,[(1,(158,24,46)),(1,(92,8,28))]))),'a_xG':((52,112,74),lambda c:linen(c,(76,138,98),(34,86,54))),'a_xR':((128,24,36),frolic),
})
ALT.update({'a_xc':(0,(240,230,208),.5),'a_xL':(0,(18,24,22),.6),'a_xH':(0,(152,20,30),.6),'a_xB':(0,(12,34,26),.8),'a_xP':(0,(214,210,198),.6),'a_xT':(0,(144,34,30),.6),'a_xM':(0,None,.12),'a_xR':(0,(116,18,30),.6),'a_xG':(0,(44,100,64),.6)})
# every block: the big corner triangle, the wide piece beside it, the two small points. The solid corner moves: even rows upper left / lower left, odd rows upper right / lower right
STARS=['TLM PTL LMH HBL TBM PHL','HBP PTM TLB BMH HBP BHM','MBT LHB TLM LMP MPH LTB','MPB LMH HPL PHT TPL LMH','BHT TLP BTM HPB BHT MPB','BMP MLH PMB TLM BHP MBT','HBT PTB HLT BTL PMH PTL','HPL LTM MLP TPH MBP LHT']
def spinstars():
    b=7.25;g=.95;m=3.55;M=g+m;W=6*b+2*M;H=8*b+2*M;t=Art(W,H,19,30);R=t.R;d=1.45
    e=16;y0=lambda:(int(R.integers(9))+.5)*U/9;x0=lambda:(int(R.integers(11))+.25)*U/11   # the outer .8 inch lies under the trim, so the pictures sit e units further in
    t.box(0,0,W,m,'a_xR',0,(R.uniform(0,U),y0()-e));t.box(0,H-m,W,m,'a_xR',0,(R.uniform(0,U),y0()+e));t.box(0,m,m,H-2*m,'a_xR',0,(x0()-e,R.uniform(0,U)));t.box(W-m,m,m,H-2*m,'a_xR',0,(x0()+e,R.uniform(0,U)))
    for q in((m,m,W-2*m,g),(m,H-M,W-2*m,g),(m,M,g,H-2*M),(W-M,M,g,H-2*M)): t.box(*q,'a_xG',0)
    for j,row in enumerate(STARS):
        for i,cell in enumerate(row.split()):
            big,wide,tip=('a_x'+k for k in cell);x,y=M+i*b,M+j*b;fx,fy=((0,0),(0,1),(1,0),(1,1))[(j%2)*2+i%2];C='a_xc'   # drawn with the solid corner at the upper right, then flipped into place
            Q=lambda pts,f,**k:t.poly([(x+(u if fx else 4-u)*b/4,y+(4-v if fy else v)*b/4) for u,v in pts],f,**k)
            for sw,(A,B,D) in enumerate(((big,C,wide),(C,tip,C))):   # one side of the seam that joins the two star centres, then the same shapes mirrored
                V=(lambda P:P) if sw==0 else (lambda P:[(v,u) for u,v in P])
                Q(V([(d,0),(4,0),(4,4-d)]),A);Q(V([(0,0),(d,0),(1+d,1),(1,1)]),B);Q(V([(4,4),(4,4-d),(3,3-d),(3,3)]),B);Q(V([(1,1),(1+d,1),(3,3-d),(3,3)]),D)
    return t.done()
def back19(c):                                                       # evergreen with white snowflakes, holly and red berries
    marble(c,[(40,96,62),(26,72,46)],2400);P=c.spots(118)
    for x,y,_ in P:
        T=c.at(x,y,c.R.random()*TAU)
        if c.R.random()<.55:
            for i in range(3): hollyleaf(c,T,0,0,(i-1)*1.3,44)
            for a in(.6,2.1,3.7): c.dot(T,6.5*math.cos(a),6.5*math.sin(a)+4,6.4,(140,16,28));c.dot(T,6.5*math.cos(a)-1,6.5*math.sin(a)+3,5,(206,40,46));c.dot(T,6.5*math.cos(a)-2.4,6.5*math.sin(a)+1.4,1.6,(255,206,190))
        else:
            for i in range(6):
                a=i*TAU/6;q=36;co,si=math.cos(a),math.sin(a);c.line(T,[(0,0),(q*co,q*si)],(240,242,232),2.6)
                for r,l in((.45,.3),(.72,.24)):
                    for f in(-1,1): c.line(T,[(q*r*co,q*r*si),(q*(r*co+l*math.cos(a+f)),q*(r*si+l*math.sin(a+f)))],(240,242,232),2.1)
    for x,y,_ in c.spots(28,pre=[(a,b,112) for a,b,_ in P]): c.dot(c.at(x,y),0,0,c.R.uniform(1.8,3.2),(236,228,204) if c.R.random()<.7 else (206,52,52))
def strip(name,y=100,h=38,n=1): return lambda:(.512,Image.fromarray(tex(name)).resize((512,512),Image.LANCZOS).crop((0,y,512,y+h)))
INFO={
 16:dict(name='Four Patch Diamonds',inch=62.6,make=fourpatch,cloth=((250,208,186),(246,196,172),.7),back=back16,strip=strip('a_bind')),
 17:dict(name='Blue Around the World',inch=26*4.5/2**.5+1.6,make=world,cloth=((38,45,78),(33,39,69),.3),back=back17,strip=strip('a_bd17')),
 18:dict(name='Twisting Ribbons',inch=14.5*6.5+5.6,make=ribbons,cloth=((96,28,72),(118,40,92),.6),back=back18,strip=strip('a_plumL')),
 19:dict(name='Christmas Stars',inch=86,make=spinstars,cloth=((32,84,54),(24,68,44),.7),back=back19,strip=strip('a_xG')),
}
