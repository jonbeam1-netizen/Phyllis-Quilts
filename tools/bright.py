"""Three bright quilts drawn from scratch: Turquoise Stars, Kites and Dots, Peach Roses. The big border prints are painted at full size
in the scale and order of the real cloth, so nothing is squeezed into a small repeating tile."""
import math,numpy as np
from PIL import Image,ImageDraw,ImageFilter
import pieced
from pieced import Top
from prints import N,K,noise
from fabrics import REC,ALT,lay,dots,specks,mk
TAU=2*math.pi;arr=lambda *v:np.array(v,float)
class Big:                                                           # like tops.Sheet, but a patch may also be painted: fab = function(x0,y0,x1,y1 in pixels) -> colours
    def __init__(s,w,h,seed): s.z=100/max(w,h);s.t=Top(w*s.z,h*s.z,seed);s.w,s.h=w,h;s.q=20*s.z;s.R=s.t.R     # q: pixels per unit
    def p(s,pts,f,o=(0,0),T=None,turn=None): s.t.poly([((o[0]+a)*s.z,(o[1]+b)*s.z) for a,b in ([T(*q) for q in pts] if T else pts)],f,turn)
    def b(s,x,y,w,h,f,o=(0,0),T=None,turn=None): s.p([(x,y),(x+w,y),(x+w,y+h),(x,y+h)],f,o,T,turn)
    def done(s):
        t=s.t;L=np.asarray(t.lab);H,W=L.shape;H,W=H//2*2,W//2*2;L=L[:H,:W];out=np.zeros((H//2,W//2,3),'float32');acc=np.zeros((H//2,W//2),'float32')
        for i,(fab,pts,turn) in enumerate(t.P,1):
            xs=[p[0] for p in pts];ys=[p[1] for p in pts];x0,y0=max(0,int(min(xs))//2-1),max(0,int(min(ys))//2-1);x1,y1=min(W//2,int(max(xs))//2+2),min(H//2,int(max(ys))//2+2)
            if x1<=x0 or y1<=y0: continue
            m=(L[2*y0:2*y1,2*x0:2*x1]==i).reshape(y1-y0,2,x1-x0,2).mean((1,3)).astype('float32')
            if not m.any(): continue
            f=lay(fab,m.shape,tuple(s.R.integers(0,512,2)),turn) if isinstance(fab,str) else fab(x0,y0,x1,y1)
            out[y0:y1,x0:x1]+=f*(s.R.uniform(.98,1.015)*m[...,None]);acc[y0:y1,x0:x1]+=m
        e=np.zeros(L.shape,'float32');e[:,1:]+=L[:,1:]!=L[:,:-1];e[1:]+=L[1:]!=L[:-1];pieced.SEAMS=e.reshape(H//2,2,W//2,2).max((1,3))>0
        e=np.asarray(Image.fromarray(((e>0)*255).astype('uint8')).filter(ImageFilter.GaussianBlur(2.6)).resize((W//2,H//2),Image.BOX),float)/255
        a=out/np.maximum(acc,.01)[...,None]*(1-np.minimum(e*.75,.26))[...,None];return a
def grain(c,a,b,lo,p=1.,k=1.6):                                      # fine mottling between two colours, seamless
    n=(noise(c.R,p,lo)*k).clip(-1,1)[...,None];im=np.asarray(c.im,float);c.im=Image.fromarray((im+np.where(n>0,arr(*a),arr(*b))*np.abs(n)).clip(0,255).astype('uint8'));c.d=ImageDraw.Draw(c.im,'RGBA')
def cat(P,n=8,close=False):                                          # smooth line through points; extra columns (width) are smoothed along
    P=np.array(P,float);P=np.vstack([P[-1],P,P[:2]]) if close else np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]);t=np.linspace(0,1,n,endpoint=False)[:,None];o=[]
    for a,b,c,d in zip(P[:-3],P[1:-2],P[2:-1],P[3:]): o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return np.vstack(o+([] if close else [P[-2:-1]]))
def ribbon(P):                                                       # the two edges of a line whose third column is its width
    d=np.gradient(P[:,:2],axis=0);d/=np.hypot(*d.T)[:,None]+1e-9;n=np.c_[-d[:,1],d[:,0]]*P[:,2:3]/2;return P[:,:2]+n,P[:,:2]-n
# ---------- 20: Turquoise Stars. The yellow print, read off the cloth: one flower of three striped swirls, with everything that goes round it (520 = 2 inches)
SWIRLS=[[(612,850,44),(570,805,54),(545,735,62),(545,665,68),(574,588,72),(620,543,76),(675,521,78),(740,531,78),(788,580,76),(803,650,74),(785,712,66),(745,750,62),(692,764,58),(654,735,48),(645,700,38),(660,665,26),(692,645,5)],
 [(680,856,42),(735,836,58),(818,833,68),(895,865,76),(946,922,80),(954,1000,78),(928,1070,76),(870,1109,72),(800,1105,74),(746,1070,66),(724,1010,60),(737,956,52),(775,932,42),(815,948,32),(834,1000,5)],
 [(642,915,36),(640,985,46),(606,1045,62),(555,1086,70),(480,1115,76),(400,1106,80),(342,1060,80),(319,1000,80),(336,935,80),(385,887,78),(445,872,68),(505,885,64),(539,925,56),(534,967,44),(505,995,32),(470,1000,20),(436,985,4)]]
CURLS=[[(545,845,20),(460,797,24),(395,740,25),(357,660,30),(325,575,40),(280,495,32),(215,428,36),(150,392,44),(88,395,44),(55,440,37),(56,510,32),(90,556,30),(132,568,28),(163,538,23),(152,492,19),(128,468,10)],
 [(330,590,34),(362,540,32),(408,543,36),(438,590,30),(428,632,26),(400,638,19),(386,612,9)],
 [(772,790,28),(850,738,34),(900,702,36),(940,630,30),(976,550,30),(1002,480,35),(1000,392,42),(958,326,42),(900,336,40),(857,400,36),(855,460,34),(890,486,29),(925,460,21),(932,412,9)],
 [(890,714,30),(960,704,24),(1040,700,30),(1100,716,38),(1119,752,38),(1095,795,33),(1045,810,26),(1000,797,20),(992,766,14),(1048,752,7)],
 [(686,970,14),(672,1060,24),(650,1145,32),(600,1232,32),(540,1286,34),(480,1295,36),(451,1258,36),(465,1202,33),(505,1170,26),(546,1182,19),(524,1222,8)],
 [(648,1140,30),(720,1212,38),(820,1266,36),(920,1300,34),(1040,1310,36),(1130,1290,44),(1170,1246,46),(1128,1205,36),(1060,1189,28),(1000,1198,28),(980,1226,21),(1058,1251,9)]]
RED=[(272,1232,98,8,-2,66),(198,770,96,-8,14,66),(652,1385,98,11,-5,69),(493,515,95,-6,2,61)];GREEN=[(1147,993,112,88)];SMALL=[(1122,690,22),(685,1270,30),(513,1393,25),(285,468,17),(725,216,2)]
def yellow(w,h,q,dot,rot=0,seed=3,ss=3):                             # w x h units at q pixels each; dot: where one flower has its heart; rot: quarter turns clockwise
    X,Y=dot;x,y={0:(X,Y),1:(Y,w-X),2:(w-X,h-Y),3:(h-Y,X)}[rot]
    if rot%2: w,h=h,w
    k=q*ss/520;W,H=round(w*q*ss),round(h*q*ss);R=np.random.default_rng(seed);im=Image.new('RGB',(W,H));f=noise(R,1.7,2);o=R.integers(0,N,2);a=.5+.5*(f[(np.arange(H//ss+1)*2+o[0])%N][:,(np.arange(W//ss+1)*2+o[1])%N]*1.5).clip(-1,1)
    f=noise(R,1.1,14)[(np.arange(H//ss+1)*2+o[0])%N][:,(np.arange(W//ss+1)*2+o[1])%N];a=(a+.35*f).clip(0,1)[...,None];a=arr(255,224,130)*a+arr(246,200,94)*(1-a);im.paste(Image.fromarray(a.astype('uint8')).resize((W,H),Image.BICUBIC));d=ImageDraw.Draw(im)
    at=[]
    for i in range(-30,31):
        for j in range(-30,31):
            u,v=x*520+i*1032-j*36,y*520+j*1064
            if -900<u<w*520+900 and -900<v<h*520+900: at.append((u,v))
    S=lambda P,c:[((c[0]+a-640)*k,(c[1]+b-875+(a-640)*.037)*k) for a,b in P]
    def disc(c,x,y,r,col,sq=.96,wob=.02): d.polygon(S([(x+r*math.cos(t)*(1+wob*math.sin(3*t+x)),y+r*sq*math.sin(t)*(1+wob*math.cos(2*t+y))) for t in np.linspace(0,TAU,40)[:-1]],c),fill=col)
    def green(c,x,y,r): 
        for i,(z,col) in enumerate(((1,(150,172,62)),(.93,(196,208,84)),(.72,(158,178,60)),(.64,(210,219,104)),(.44,(160,178,62)),(.36,(214,221,110)),(.16,(120,140,48)))): disc(c,x-r*.05*i,y+r*.02*i,r*z,col)
    def tape(c,P,z,col): l,r=ribbon(P*[1,1,z]);d.polygon(S(np.vstack([l,r[::-1]]),c),fill=col)
    G=[cat(p,7) for p in CURLS];B=[cat(p,9) for p in SWIRLS]
    for c in at:
        for x,y,r in SMALL[:4]: disc(c,x,y,r+3,(112,146,80));disc(c,x,y,r-4,(178,192,104))
        for P in G: tape(c,P,1.1,(66,150,170))
        for P in G: tape(c,P,.78,(106,196,214))
        for P in G: tape(c,P+[P[:,2].mean()*.12,-P[:,2].mean()*.12,0],.3,(140,214,226))
        for x,y,r,r2 in GREEN: disc(c,x,y,r,(62,146,164));disc(c,x,y,r-7,(104,190,204));green(c,x-3,y-4,r2)
        for x,y,r,ox,oy,r2 in RED: disc(c,x,y,r+3,(120,16,26),wob=.035);disc(c,x-1,y-2,r-3,(176,28,38),wob=.035);disc(c,x+ox,y+oy,r2+3,(74,128,140));disc(c,x+ox,y+oy,r2,(130,194,200));green(c,x+ox,y+oy,r2-13)
    for c in at:
        for P in B:
            tape(c,P+[0,0,9],1,(20,17,20));L=np.r_[0,np.cumsum(np.hypot(*np.diff(P[:,:2],axis=0).T))];s,n=44,0;l,r=ribbon(P)
            while s<L[-1]-34:
                w0=(54 if n%3 else 48)*(1 if s<L[-1]*.72 else .72);u=np.linspace(s,min(s+w0,L[-1]-20),6);g=lambda E:np.c_[np.interp(u,L,E[:,0]),np.interp(u,L,E[:,1])];d.polygon(S(np.vstack([g(l),g(r)[::-1]]),c),fill=(246,244,240));s+=w0+(56 if n%2 else 62)*(1 if s<L[-1]*.72 else .7);n+=1
        disc(c,638,877,48,(66,138,150));disc(c,638,877,42,(116,188,190));green(c,637,877,33)
    a=np.asarray(im.filter(ImageFilter.GaussianBlur(.9)).resize((round(w*q),round(h*q)),Image.LANCZOS),'float32');return np.rot90(a,-rot)
def picture(a,x,y):                                                  # a painting laid at x,y (pixels); past its edge the last row goes on
    return lambda x0,y0,x1,y1:a[(np.arange(y0,y1)-round(y)).clip(0,a.shape[0]-1)][:,(np.arange(x0,x1)-round(x)).clip(0,a.shape[1]-1)]
# the yellow squares in the stars, row by row as in the photo: where the flower's heart lies (in units from the corner) and the quarter turns
HEART=[(1.89,.8,3),(1.53,.5,3),(1.69,.36,3),(1.26,1.67,0),(.3,1.73,2),(.23,1.74,2),(.2,1.62,1),(1.55,.29,3),(1.61,1.98,0),(1.57,1.91,0),(1.89,1.23,1),(1.35,.29,3)]
CROSS=[(.21,.68,0),(.28,1.47,0),(.34,-.15,0),(1.2,.36,1),(1.53,1.0,2),(-.03,1.26,1)]
def stars():
    m=3.12;                                                            # the print runs on under the trim, which covers the outer .4
    s=Big(20+2*m,27+2*m,20);q=s.q;Y=lambda x,y,w,h,dot,rot,seed:(lambda a:s.b(x,y,w,h,picture(a,x*q,y*q)))(yellow(w+.1,h+.1,q,dot,rot,seed))
    j=m+11.1;Y(0,0,j,m,(m+1.65,m-1.04),0,1);Y(j,0,s.w-j,m,(m+12.85-j,m-1.1),0,2)                                  # top border, joined from two lengths as in the photo
    Y(0,m,m,27+m,(m-.45,.4),1,3);Y(m+20,m,m,27+m,(.08,.1),1,4);Y(m,m+27,20,m,(.28,1.52),0,5)
    for i in range(3):
        for k in range(4):
            o=(m+7*i,m+7*k)
            if i<2: s.b(6,0,1,6,'b_red',o)
            if k<3: s.b(0,6,6,1,'b_red',o)
            for T in [lambda x,y:(x,y),lambda x,y:(6-y,x),lambda x,y:(6-x,6-y),lambda x,y:(y,6-x)]:
                s.b(0,0,2,2,'b_black',o,T);s.b(0,0,1,1,'b_teal',o,T);s.b(2,0,2,1,'b_teal',o,T);s.b(2,1,2,1,'b_teal',o,T);s.p([(2,0),(3,0),(2,1)],'b_black',o,T);s.p([(3,0),(4,0),(4,1)],'b_black',o,T);s.p([(2,2),(3,1),(4,2)],'b_red',o,T)
            hx,hy,r=HEART[k*3+i];Y(o[0]+2,o[1]+2,2,2,(hx,hy),r,10+k*3+i)
    for n,(hx,hy,r) in enumerate(CROSS): Y(m+6+7*(n%2),m+6+7*(n//2),1,1,(hx,hy),r,30+n)
    return s.done()
def pindot(c):                                                       # small white dots, some bright and some faint
    for x,y,_ in c.spots(8.8,36000): v=c.R.choice([1,.85,.7,.55,.4]);c.dot(c.at(x,y),0,0,c.R.uniform(1.6,2.3),(232,231,236,int(255*v)))
def teal(c): grain(c,(34,28,24),(-22,-42,-42),44,.6,2.2);grain(c,(14,12,10),(-8,-14,-14),110,.3,2)
def redtone(c): grain(c,(8,4,5),(-10,-5,-6),60,.5);dots(c,(184,50,68),1.7,9.5)
REC.update({'b_black':((17,15,20),pindot),'b_teal':((20,170,192),teal),'b_red':((160,24,42),redtone)});ALT.update({'b_black':(0,(22,19,26),.5),'b_teal':(0,(28,178,198),.5),'b_red':(0,(150,20,38),.5)})
def back20(c):                                                       # her striped flowers and circles, tossed on the turquoise
    teal(c);b=c.spots(168);big=[(x,y,150) for x,y,_ in b];C=[cat(p,7) for p in SWIRLS]
    for x,y,_ in b:
        T=c.at(x,y,c.R.random()*TAU);z=.2*c.R.uniform(.92,1.06);J=lambda E:[((a-640)*z,(v-877)*z) for a,v in E]
        for P in C:
            l,r=ribbon(P+[0,0,12]);c.poly(T,J(np.vstack([l,r[::-1]])),(20,17,20));l,r=ribbon(P);L=np.r_[0,np.cumsum(np.hypot(*np.diff(P[:,:2],axis=0).T))]
            for a in np.arange(46,L[-1]-40,112): u=np.linspace(a,min(a+54,L[-1]-20),5);g=lambda E:np.c_[np.interp(u,L,E[:,0]),np.interp(u,L,E[:,1])];c.poly(T,J(np.vstack([g(l),g(r)[::-1]])),(246,244,240))
        c.dot(T,0,0,9,(246,206,104));c.dot(T,0,0,6,(190,204,84))
    d=c.spots(56,pre=big)
    for x,y,_ in d:
        T=c.at(x,y,0);r=c.R.uniform(11,18);c.dot(T,0,0,r,(170,28,42));c.dot(T,1,0,r*.68,(250,222,130));c.dot(T,1,0,r*.5,(186,202,82));c.dot(T,1,0,r*.26,(214,222,112))
    for x,y,_ in c.spots(24,pre=[(a,b_,136) for a,b_,_ in big]+[(a,b_,48) for a,b_,_ in d]): c.dot(c.at(x,y),0,0,3.6,(250,222,130))
# ---------- 21: Kites and Dots. Six by eight blocks: a chain of four small squares one way, two kites the other way, turned about from block to block.
# hand-dyed cloth: colour, its light clouds, its dark clouds, how cloudy
DYE=dict(M=((180,16,74),(206,48,104),(150,6,56),.5),m=((212,34,98),(234,88,136),(182,14,74),.6),P=((230,70,128),(246,130,168),(206,38,100),.65),R=((188,14,40),(210,44,62),(160,6,30),.4),r=((204,32,52),(234,104,110),(180,14,40),.65),
 O=((242,112,28),(252,156,70),(224,86,14),.6),o=((245,138,66),(252,188,128),(238,110,38),.7),K=((246,146,40),(253,204,92),(240,112,24),.9),c=((248,166,102),(252,206,158),(244,136,72),.75),a=((250,190,104),(253,218,152),(246,162,70),.7),A=((247,172,50),(253,206,104),(238,140,30),.65),y=((248,204,96),(252,226,146),(244,174,60),.65),Y=((244,218,112),(250,236,158),(238,198,82),.6),
 L=((154,182,54),(190,208,96),(126,156,38),.65),l=((134,154,40),(168,182,72),(108,128,28),.6),G=((122,160,68),(164,194,106),(90,136,60),.75),B=((58,122,162),(112,164,190),(34,92,136),.75),b=((82,142,176),(162,198,210),(48,110,152),.9),W=((150,184,202),(214,222,222),(98,148,176),.95))
# per block: the four squares from the top corner down the chain, then the upper and the lower kite. q: orange with a pink tip, p: pale pink with an orange tip
KITES=['OOOA MM|AAAA Wb|MMMm LG|bbWb RR|LLLL Wb|RRrR yA','RRRR Bb|lGlG MM|ccAA rR|OOoO PP|MMMM YA|OooO Bb','acay Ll|BBBB mP|mmPm AY|bBbB qO|lGGL Pm|bBBB Ll','mMMM PP|RRRR lL|LGGL OK|RRRR Aa|mMMM RR|accA mm',
 'OoOO MM|MMMm oO|YAaa MM|aOoo RR|LLLL Ac|rrRR MM','PmmP OO|yyyY Bb|LLGG Rr|RRRr PP|WBbW MM|mPmm Ll','BBbW Mm|OoOO Ll|mmmm bb|bbBW Ay|acay lL|RRRR oo','yAca Oo|mmmm RR|oOoO Ay|MMMM bb|mPmm pO|LlLL RR']
FIELD=[]
def dyed(k,R,tip=None):                                              # one piece of hand-dyed cloth; tip: where the kite's point lies, in pixels
    if not FIELD: q=np.random.default_rng(77);FIELD.extend([noise(q,2.1,6),noise(q,1.7,15),noise(q,.8,70)])
    ink=None
    if k=='q': k,ink='O',(242,150,150)
    if k=='p': k,ink='p',(246,150,70)
    B,H,D,amt=DYE[k] if k!='p' else ((236,164,160),(248,204,196),(226,132,130),.7);o=R.integers(0,N,6)
    def f(x0,y0,x1,y1):
        g=[F[(np.arange(y0,y1)*2+o[2*i])%N][:,(np.arange(x0,x1)*2+o[2*i+1])%N] for i,F in enumerate(FIELD)];n=np.tanh((g[0]*1.7+g[1]*1.1)*amt*1.3)*.85+g[2]*.3*amt
        a=np.full(n.shape+(3,),arr(*B));u=np.clip(n,0,1)[...,None];v=np.clip(-n,0,1)[...,None];a=a*(1-u)+arr(*H)*u;a=a*(1-v)+arr(*D)*v
        if ink: y,x=np.mgrid[y0:y1,x0:x1];w=np.clip(1.25-np.hypot(x-tip[0],y-tip[1])/tip[2]+g[1]*.5,0,1)[...,None]*.85;a=a*(1-w)+arr(*ink)*w
        return a
    return f
def kites():
    m=.225;s=Big(6+2*m,8+2*m,21);q=s.q;s.b(m,0,6,m,'b_dots');s.b(m,m+8,6,m,'b_dots');s.b(0,0,m,s.h,'b_dots');s.b(m+6,0,m,s.h,'b_dots');z=.25
    for j,row in enumerate(KITES):
        for i,t in enumerate(row.split('|')):
            sq,kt=t.split();o=(m+i,m+j);T=(lambda x,y:(x,y)) if (i+j)%2==0 else (lambda x,y:(1-x,y));U=lambda x,y:T(1-x,1-y)
            for V,e,k in((T,sq[:2],kt[0]),(U,sq[:1:-1],kt[1])):
                s.b(0,0,z,z,dyed(e[0],s.R),o,V);s.b(z,z,z,z,dyed(e[1],s.R),o,V);s.b(z,0,z,z,'b_dots',o,V);s.b(0,z,z,z,'b_dots',o,V)
                s.p([(.5,0),(1,0),(.5,z)],'b_dots',o,V);s.p([(1,0),(1,.5),(.75,.5)],'b_dots',o,V);x,y=V(1,0);s.p([(.5,.5),(.5,z),(1,0),(.75,.5)],dyed(k,s.R,((o[0]+x)*q,(o[1]+y)*q,.42*q)),o,V)
    return s.done()
def bluedots(c):                                                     # rows of dots in five colours
    grain(c,(8,8,6),(-10,-12,-12),26,.9);n=35;p=N/n;C=[(240,241,236),(240,232,144),(226,108,66),(112,194,98),(36,94,152)];G=[[9]*n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            while True:
                k=int(c.R.choice(5,p=[.27,.22,.2,.17,.14]))
                if k not in(G[i-1][j],G[i][j-1]): break
            G[i][j]=k;c.dot(c.at((i+.5)*p+c.R.normal(0,1),(j+.5)*p+c.R.normal(0,1)),0,0,7.3,tuple(int(v*.55+w*.45) for v,w in zip(C[k],(70,110,160))));c.dot(c.at((i+.5)*p,(j+.5)*p),0,0,6.5,C[k])
def limes(c): grain(c,(34,26,38),(-38,-34,-26),30,1.,2)
REC.update({'b_dots':((92,141,187),bluedots),'b_lime':((166,198,74),limes)});ALT.update({'b_dots':(0,(84,132,179),.6),'b_lime':(0,(154,188,64),.5)})
def back21(c):                                                       # kites tossed as little stars, with dots between, on a sky wash
    grain(c,(26,18,12),(-22,-20,-16),10,1.3);b=c.spots(150);C='MOLRAPmyo'
    for x,y,_ in b:
        T=c.at(x,y,c.R.random()*TAU);u,v=c.R.choice(len(C),2,replace=False);z=44*c.R.uniform(.9,1.1)
        for i in range(4):
            k=DYE[C[u if i%2 else v]];r=lambda a,w:(lambda t:(z*(a*math.cos(t)-w*math.sin(t)),z*(a*math.sin(t)+w*math.cos(t))))(i*TAU/4);c.poly(T,[r(.06,0),r(.5,-.32),r(1.42,0),r(.5,.32)],k[0]);c.poly(T,[r(.06,0),r(.5,.32),r(1.42,0)],k[2])
        c.dot(T,0,0,z*.13,(246,246,242))
    for x,y,_ in c.spots(29,pre=[(a,d,132) for a,d,_ in b]): c.dot(c.at(x,y),0,0,5.6,[(246,246,242),(242,234,142),(228,106,62),(112,198,98),(34,94,156)][c.R.integers(5)])
def lime_trim():
    from fabrics import cloth
    return .51,Image.fromarray(cloth('b_lime').clip(0,255).astype('uint8')).crop((0,60,512,100))
# ---------- 22: Peach Roses. Every flower of the black border is painted petal by petal, back petals first, each with its own shade, streaks and lit rim.
class Paint:
    def __init__(s,w,h,k,seed): s.k=k;s.H,s.W=round(h*k),round(w*k);s.R=np.random.default_rng(seed);s.a=np.empty((s.H,s.W,3),'float32');s.a[:]=(20,19,24)
    def cut(s,P,pad):                                                # the window round a shape and the shape's mask in it
        x0,y0=np.floor(P.min(0)-pad).astype(int);x1,y1=np.ceil(P.max(0)+pad).astype(int);x0,y0,x1,y1=max(x0,0),max(y0,0),min(x1,s.W),min(y1,s.H)
        if x1-x0<2 or y1-y0<2: return None
        m=Image.new('L',(x1-x0,y1-y0),0);ImageDraw.Draw(m).polygon([(float(x)-x0,float(y)-y0) for x,y in P],fill=255);return x0,y0,x1,y1,m
    def shape(s,P,col,al=1.):
        c=s.cut(np.asarray(P,float),1)
        if c: x0,y0,x1,y1,m=c;m=np.asarray(m,'float32')[...,None]/255*al;q=s.a[y0:y1,x0:x1];q+=(np.array(col,'float32')-q)*m
    def line(s,P,w,col,al=1.):                                       # w: width along the line
        P=np.asarray(P,float);l,r=ribbon(np.c_[P[:,:2],np.broadcast_to(np.asarray(w,float),len(P))]);s.shape(np.vstack([l,r[::-1]]),col,al)
    def petal(s,x,y,a,L,W,cols,ruff=.05,full=.75,streak=.3,rim=.35,shade=.5,base=.0):
        """x,y: foot, a: direction, L: length, W: width, cols: dark, middle, light; full: where it is widest"""
        R=s.R;n=9;b=np.linspace(-1,1,n);top=full+(1-full)*np.sqrt(np.clip(1-b**2,0,1))+R.normal(0,ruff,n)*(1-.3*np.abs(b));P=[(0,-.07),(full*.45,-.66),*zip(top,b),(full*.45,.66),(0,.07)];P=cat(P,5,True)*[L,W/2]
        c,q=math.cos(a),math.sin(a);Q=np.c_[x+P[:,0]*c-P[:,1]*q,y+P[:,0]*q+P[:,1]*c];w=s.cut(Q,L*.16+2)
        if not w: return
        x0,y0,x1,y1,m=w;bl=np.asarray(m.filter(ImageFilter.GaussianBlur(L*.075)),'float32')/255;win=s.a[y0:y1,x0:x1];win*=(1-shade*bl)[...,None]
        ed=np.asarray(m.filter(ImageFilter.GaussianBlur(max(1,L*.035))),'float32')/255;m=np.asarray(m,'float32')/255;yy,xx=np.mgrid[y0:y1,x0:x1].astype('float32');dx,dy=xx-x,yy-y
        t=np.clip((dx*c+dy*q)/L,0,1.2);v=(-dx*q+dy*c)/(W/2);f=v/(.3+.7*np.clip(t,0,1));st=sum(np.sin(f*k+p+t*z) for k,p,z in zip((*R.uniform(1.5,6,4),*R.uniform(9,26,3)),R.uniform(0,6,7),R.uniform(-3,3,7)))/3
        lit=.12*(-(c*(t-.5))-(q*(t-.5)))+.1*(v*(q-c));g=np.clip((t-base)/.95+st*streak*.5+lit,0,1.25);D,M,H=(np.array(z,'float32') for z in cols)
        e=np.clip((1-ed)*2,0,1)*np.clip(t*1.6-.5,0,1);u=np.clip(g/.5,0,1)[...,None];h=np.clip((g-.5)/.6,0,1)[...,None];col=D+(M-D)*u;col=col+(H-col)*h;col=col+(H*1.03-col)*(e*rim)[...,None];win+=(col-win)*m[...,None]
    def disc(s,x,y,r,col,al=1.): t=np.linspace(0,TAU,18)[:-1];s.shape(np.c_[x+r*np.cos(t),y+r*np.sin(t)],col,al)
    def leaf(s,x,y,a,L,W,tone=0.):                                   # two halves in different greens, with veins
        R=s.R;u=np.linspace(0,1,12);h=np.sin(np.pi*u**.75)**.9*W/2;bend=R.uniform(-.12,.12)*L*np.sin(np.pi*u);c,q=math.cos(a),math.sin(a);T=lambda p:np.c_[x+p[:,0]*c-p[:,1]*q,y+p[:,0]*q+p[:,1]*c];d=np.array((58,82,58))*(1+tone);l=np.array((92,118,84))*(1+tone)
        if R.random()<.5: d,l=l,d
        mid=np.c_[u*L,bend];s.shape(T(np.vstack([mid+np.c_[0*h,h],(mid)[::-1]])),d);s.shape(T(np.vstack([mid-np.c_[0*h,h],(mid)[::-1]])),l);s.line(T(mid),max(1,W*.055),(142,164,120),.8)
        for i in(3,5,7,9):
            for g in(-1,1): p=np.array([[u[i-1]*L,bend[i-1]],[u[i]*L+L*.06,bend[i]+g*h[i]*.78]]);s.line(T(p),max(1,W*.03),(134,158,114),.55)
CREAM=((140,112,82),(216,198,170),(252,247,236));CORAL=((150,42,32),(226,100,70),(250,184,154));PINKC=((160,34,48),(220,76,88),(248,150,150));WHITE=((206,196,196),(238,236,232),(255,255,252))
def peony(s,x,y,r):                                                  # cream, wide open, orange heart
    R=s.R;a0=R.uniform(0,TAU)
    for n,l,w,d in((6,1.,1.12,.0),(5,.84,1.,.5),(5,.64,.8,.1),(3,.42,.5,.3)):
        for i in R.permutation(n): a=a0+d+i*TAU/n+R.normal(0,.16);s.petal(x+R.normal(0,.05)*r,y+R.normal(0,.05)*r,a,r*l*R.uniform(.82,1.1),r*w*R.uniform(.8,1.12),CREAM,.034,.66,.4,.6,.5)
    for i in range(26): a=R.uniform(0,TAU);q=r*.2*R.uniform(.25,1);s.line([(x,y),(x+q*math.cos(a),y+q*math.sin(a))],max(1,r*.02),(186,96,34));s.disc(x+q*math.cos(a),y+q*math.sin(a),r*.028,(232,150,56) if i%2 else (206,92,46))
    s.disc(x,y,r*.055,(150,70,40))
def ranunculus(s,x,y,r):                                             # coral, tight rings of petals
    R=s.R;a0=R.uniform(0,TAU);n0=(7,7,6,6,5,4,3);u=R.uniform(0,TAU)
    for j,l in enumerate((1.,.87,.74,.6,.46,.33,.21)):
        for i in R.permutation(n0[j]): a=a0+j*.55+i*TAU/n0[j]+R.normal(0,.14);s.petal(x+.07*r*j/6*math.cos(u)+R.normal(0,.02)*r,y+.07*r*j/6*math.sin(u)+R.normal(0,.02)*r,a,r*l*R.uniform(.88,1.05),r*l*R.uniform(1.15,1.5),((168,66,54),(236,136,112),(254,214,196)) if j<2 else ((146,40,28),(224,94,64),(252,188,158)) if j<5 else ((140,50,30),(206,88,52),(244,166,120)),.022,.68,.3,1.,.55,.34)
    s.disc(x,y,r*.07,(150,112,50));s.disc(x-r*.02,y-r*.02,r*.035,(196,160,80))
def frilly(s,x,y,r):                                                 # coral, ruffled, gold heart a little off the middle
    R=s.R;a0=R.uniform(0,TAU);u=R.uniform(0,TAU);X,Y=x+.12*r*math.cos(u),y+.12*r*math.sin(u)
    for n,l,w,d,c in((6,1.,1.,0,0),(6,.88,.86,.5,1),(5,.7,.72,.1,0),(5,.52,.56,.4,1),(4,.34,.36,.2,0)):
        for i in R.permutation(n): a=a0+d+i*TAU/n+R.normal(0,.13);s.petal(x+(X-x)*(1-l),y+(Y-y)*(1-l),a,r*l*R.uniform(.82,1.12),r*w*R.uniform(.75,1.2),CORAL if c==0 else ((176,60,44),(234,124,92),(252,204,176)),.055,.78,.55,.55,.5,.05)
    for i in range(22): a=R.uniform(0,TAU);q=r*.17*math.sqrt(R.random());s.disc(X+q*math.cos(a),Y+q*math.sin(a),r*.034,(226,170,70) if i%3 else (168,104,36))
def cup(s,x,y,r):                                                    # cream, half closed, with a pink-red throat
    R=s.R;u=R.uniform(0,TAU);X,Y=x+.12*r*math.cos(u),y+.12*r*math.sin(u)
    for i in R.permutation(9): a=u+i*TAU/9+R.normal(0,.08);s.petal(x,y,a,r*R.uniform(.88,1.08),r*.66*R.uniform(.85,1.1),CREAM,.034,.6,.4,.55,.5)
    for i in R.permutation(7): a=u+.35+i*TAU/7+R.normal(0,.1);s.petal(x,y,a,r*.74*R.uniform(.88,1.05),r*.54,CREAM,.04,.64,.3,.45,.5)
    for i in range(6): a=u+i*TAU/6+R.normal(0,.2);s.petal(X,Y,a,r*.42*R.uniform(.8,1.1),r*.3,((168,30,50),(216,66,82),(240,150,146)),.05,.7,.3,.3,.4)
    for i in range(4): a=u+math.pi+(i-1.5)*.62;s.petal(X+.1*r*math.cos(u),Y+.1*r*math.sin(u),a,r*.36*R.uniform(.9,1.1),r*.3,CREAM,.04,.68,.25,.5,.5)
    s.disc(X,Y,r*.05,(226,186,96))
def daisy(s,x,y,r,cols,mid,n=19,rows=2):
    R=s.R;a0=R.uniform(0,1);f=R.uniform(.82,1)
    for j in range(rows):
        for i in range(n): a=a0+(i+j*.5)*TAU/n+R.normal(0,.05);s.petal(x,y,a,r*(1-.16*j)*R.uniform(.9,1.06),r*.23,cols,.03,.8,.2,.3,.34,.1)
    D,M,H=mid;s.disc(x,y,r*.41,D);s.disc(x-r*.02,y-r*.02,r*.36,M)
    for i in range(24): a=i*2.4;q=r*.33*math.sqrt(i/24);s.disc(x+q*math.cos(a),y+q*math.sin(a),r*.04,H if i%2 else D,.8)
def halfdaisy(s,x,y,r):                                              # seen from the side: a fan of coral petals over a cream cup
    R=s.R;u=R.uniform(0,TAU);X,Y=x-.25*r*math.cos(u),y-.25*r*math.sin(u)
    for j in(0,1):
        for i in range(11): s.petal(X,Y,u+(i-5+j*.5)*.3,r*(1.2-.14*j)*R.uniform(.92,1.05),r*.36,((176,64,36),(230,116,70),(250,180,132)),.03,.76,.25,.35,.4,.1)
    for i in(-1,1,0): s.petal(X-.35*r*math.cos(u),Y-.35*r*math.sin(u),u+i*.5,r*.72,r*.6,((178,138,92),(232,212,176),(252,242,218)),.03,.6,.2,.4,.4)
def bud(s,x,y,r):
    u=s.R.uniform(0,TAU)
    for i in(-1,1,0): s.petal(x-r*.6*math.cos(u),y-r*.6*math.sin(u),u+i*.35,r*1.5,r*1.0,CORAL,.03,.6,.2,.4,.4)
    for i in(-1,1): s.leaf(x-r*.8*math.cos(u),y-r*.8*math.sin(u),u+i*.6,r*1.1,r*.4)
def forgets(s,x,y,r):                                                # a spray of tiny white flowers
    R=s.R;P=[]
    for _ in range(60):
        q=R.uniform(-1,1,2)*r
        if all(np.hypot(*(q-p))>r*.52 for p in P) and np.hypot(*q)<r: P.append(q)
    for p in P[:6]: s.line(cat([(x,y+r*1.1),(x+p[0]*.4,y+p[1]*.3+r*.3),(x+p[0],y+p[1])],5),max(1,r*.05),(86,112,78),.9)
    for p in P[:6]:
        a=R.uniform(0,TAU);z=r*.2*R.uniform(.85,1.2)
        for i in range(5): t=a+i*TAU/5;s.disc(x+p[0]+z*.62*math.cos(t),y+p[1]+z*.62*math.sin(t),z*.5,(214,222,238) if i%2 else (240,243,248))
        s.disc(x+p[0],y+p[1],z*.26,(198,184,120))
KINDS=dict(A=(peony,.57),B=(ranunculus,.49),C=(frilly,.51),D=(cup,.54),w=(lambda s,x,y,r:daisy(s,x,y,r,WHITE,((160,48,70),(212,92,112),(240,168,176)),22),.29),y=(lambda s,x,y,r:daisy(s,x,y,r,PINKC,((140,84,24),(222,166,52),(246,212,110))),.30),h=(halfdaisy,.29),b=(bud,.10),f=(forgets,.24))
def rosecloth(w,h,q,places,seed,ss=3):                               # places: letter -> spots in units; leaves and stems fill what is left
    k=q*ss;s=Paint(w,h,k,seed);R=s.R;big=[(x,y,KINDS[c][1]) for c,P in places.items() for x,y in P]
    s.a*=(1+.1*np.asarray(Image.fromarray(noise(R,1.6,3).astype('float32'),'F').resize((s.W,s.H),Image.BICUBIC)))[...,None]
    P=[]
    for _ in range(9000):                                            # leafy twigs, tossed between the flowers
        p=R.random(2)*[w,h]
        if all(np.hypot(p[0]-a,p[1]-b)>.4 for a,b in P) and all(np.hypot(p[0]-a,p[1]-b)>r*.72 for a,b,r in big): P.append(tuple(p))
    for x,y in P:                                                    # fine tendrils first
        a=R.uniform(0,TAU);n=np.linspace(0,1,14);z=R.uniform(.5,.9);g=R.choice([-1,1])*R.uniform(1,3);s.line(np.c_[x*k+k*z*n*np.cos(a+g*n),y*k+k*z*n*np.sin(a+g*n)],k*.007,(70,90,70),.6)
    for x,y in P:
        a=R.uniform(0,TAU);L=k*R.uniform(.25,.35);x,y=x*k,y*k;b=R.uniform(.85,1.15);tone=R.uniform(-.42,.02);s.line(cat([(x-L*1.1*math.cos(a+.4),y-L*1.1*math.sin(a+.4)),(x-L*.4*math.cos(a+.1),y-L*.4*math.sin(a+.1)),(x,y)],6),k*.02,(70,98,66))
        for u,z in((-b,.85),(b,.85),(0,1.)) if R.random()<.8 else ((-b*1.7,.7),(-b*.8,.9),(b*.8,.9),(b*1.7,.7),(0,1.)): g=(0 if u==0 else .32 if abs(u)>.9 else .12)*L;s.leaf(x-g*math.cos(a+.1),y-g*math.sin(a+.1),a+u,L*z*R.uniform(.88,1.12),L*z*R.uniform(.46,.6),tone)
    for c in 'fbywhABDC':
        for x,y in places.get(c,[]): f,r=KINDS[c];f(s,x*k,y*k,r*k*R.uniform(.96,1.05))
    return np.asarray(Image.fromarray(s.a.clip(0,255).astype('uint8')).resize((round(w*q),round(h*q)),Image.LANCZOS),'float32')
def lineroses(c):                                                    # peach cloth with fine white and gold outlines of roses, leaves and seeds
    grain(c,(12,10,8),(-12,-14,-14),7,1.4);A,B=(250,228,212),(246,206,158);F=lambda:(lambda e:(226+e,176+e,152+e))(int(c.R.uniform(-7,8)))
    def leafline(T,x,y,a,L,W,col): 
        u=np.linspace(0,1,9);h=np.sin(np.pi*u**.8)*W/2;R=lambda p,q:(x+p*math.cos(a)-q*math.sin(a),y+p*math.sin(a)+q*math.cos(a));P=[R(p*L,q) for p,q in zip(u,h)]+[R(p*L,-q) for p,q in zip(u[::-1],h[::-1])];c.poly(T,P,F());c.line(T,P,col,1.5);c.line(T,[R(0,0),R(L*.85,0)],col,1.2)
    b=c.spots(140,9000)
    for x,y,_ in c.spots(35,12000):
        T=c.at(x,y,c.R.random()*TAU);col=A if c.R.random()<.68 else B
        if c.R.random()<.6: [leafline(T,0,0,k*.75-1.1,36,15,col) for k in range(4)]
        else: [c.line(T,[(q[0]+3.4*math.cos(t),q[1]+3.4*math.sin(t)) for t in np.linspace(0,TAU,9)],col,1.3) for q in c.R.uniform(-17,17,(9,2))]
    for x,y,_ in b:
        T=c.at(x,y,c.R.random()*TAU);col=A if c.R.random()<.72 else B;z=c.R.uniform(62,78);X,Y=c.R.uniform(-7,7,2)
        for j,(n,l) in enumerate(((8,1.),(7,.78),(6,.56),(5,.36),(3,.18))):
            for i in range(n):
                a=j*.5+i*TAU/n+c.R.normal(0,.1);L=z*l*c.R.uniform(.88,1.08);W=L*c.R.uniform(.42,.56)*(1 if j<4 else 1.3);P=cat([(0,0),(L*.55,-W),(L*.93,-W*.62),(L*c.R.uniform(.96,1.06),0),(L*.93,W*.62),(L*.55,W)],4,True);P=[(X*(1-l)+p*math.cos(a)-q*math.sin(a),Y*(1-l)+p*math.sin(a)+q*math.cos(a)) for p,q in P];c.poly(T,P,F());c.line(T,P+P[:1],col,1.6)
BIRD=[(-15,3),(-9,-3),(-2,-7),(4,-11),(9,-14),(14,-13),(18,-11),(14,-8),(12,-2),(8,5),(1,8),(-6,8),(-14,13),(-18,12)]
def vines(c,z=1.,K1=(38,54,42),flower=None):                         # leafy vines with little birds and stars, dark on green
    grain(c,(15,14,10),(-13,-13,-11),7,1.5);n=round(14/z);d=N/n;sh=n//2;V=(56,78,58);pts=[];am=c.R.uniform(-1,1,(n,3))
    f=lambda i,x:i*d-x/N*sh*d+K*z*(26*am[i,0]*math.sin(x/N*TAU)+16*am[i,1]*math.sin(x/N*TAU*3)+9*am[i,2]*math.sin(x/N*TAU*6))
    for i in range(n):
        x=0;m=0
        while x<N:
            y=f(i,x)%N;T=c.at(x,y);g=9*K*z;c.line(T,[(0,0),(g/K,(f(i,x+g)-f(i,x))/K)],K1,2.7*z);pts.append((x,y,20*z))
            if m%5==2:                                               # a side twig with leaves
                w=c.R.choice([-1,1]);a=-.45+w*c.R.uniform(.6,1.2);L=z*c.R.uniform(38,58);q=cat([(0,0),(L*.5*math.cos(a),L*.5*math.sin(a)),(L*math.cos(a-w*.45),L*math.sin(a-w*.45))],4);c.line(T,[tuple(p) for p in q],K1,1.9*z)
                for u,g2 in((3,1),(4,-1),(6,1),(7,-1)): p=q[u];c.line(T,[tuple(p),(p[0]+7*z*math.cos(a+g2*.8),p[1]+7*z*math.sin(a+g2*.8))],K1,1.3*z);c.leaf(T,p[0]+6*z*math.cos(a+g2*.8),p[1]+6*z*math.sin(a+g2*.8),a+g2*.8,18*z,9*z,K1,V)
                e=q[-1];c.leaf(T,e[0],e[1],a-w*.5,20*z,9.5*z,K1,V);pts.append((x+L*.6*K*math.cos(a),y+L*.6*K*math.sin(a),50*z))
            elif m%2: w=1 if m%4==1 else -1;a=-.45+w*c.R.uniform(.7,1.2);c.line(T,[(0,0),(8*z*math.cos(a),8*z*math.sin(a))],K1,1.4*z);c.leaf(T,7*z*math.cos(a),7*z*math.sin(a),a,19*z,9*z,K1,V)
            x+=g;m+=1
    pts=[(a%N,b%N,g) for a,b,g in pts];w=c.spots(37*z,9000,pre=[(a,b,g*.9) for a,b,g in pts])
    for x,y,_ in w[1::2]:                                            # loose sprigs fill the gaps between the vines
        T=c.at(x,y,-.45+c.R.normal(0,.5));c.line(T,[(-17*z,3*z),(0,0),(9*z,-3*z)],K1,1.5*z);[c.leaf(T,p*z,0,g*1.0,15*z,7.5*z,K1,V) for p,g in((-10,1),(-6,-1),(1,1),(4,-1))];c.leaf(T,9*z,-3*z,-.2,15*z,7.5*z,K1,V)
    pts+=[(a,b,40*z) for a,b,_ in w[1::2]];q=c.spots(31*z,9000,pre=pts);free=[(x,y) for x,y,_ in q]
    for i,(x,y) in enumerate(free):
        if i%2==0: T=c.at(x,y,c.R.uniform(-.5,.3));w=c.R.choice([-1,1]);c.poly(T,[(p*w*z*.92,q*z*.92) for p,q in cat(BIRD,3,True)],K1);c.line(T,[(-6*w*z,0),(2*w*z,2*z),(7*w*z,-3*z)],V,1.6*z)
        elif flower: c.flower(c.at(x,y,c.R.random()*TAU),0,0,13*z,5,flower,(250,226,190),w=.8,line=(240,190,164))
        else: c.poly(c.at(x,y,c.R.random()*TAU),[(6.5*(1 if k%2==0 else .5)*z*math.cos(k*TAU/10),6.5*(1 if k%2==0 else .5)*z*math.sin(k*TAU/10)) for k in range(10)],K1)
    for x,y,_ in c.spots(17*z,9000,pre=pts+q): c.poly(c.at(x,y,c.R.random()*TAU),[(5*(1 if k%2==0 else .5)*z*math.cos(k*TAU/10),5*(1 if k%2==0 else .5)*z*math.sin(k*TAU/10)) for k in range(10)],K1)
def letters(c):                                                      # off-white cloth: faint lines of old writing, small tan flowers, grey dots, a word here and there
    from PIL import ImageFont
    F=ImageFont.truetype('C:/Windows/Fonts/georgia.ttf',30);h=N/160
    for i in range(160):
        x=0
        while x<N: w=c.R.uniform(3,13)*K;v=int(c.R.uniform(204,222));c.d.line((x,i*h+h/2,min(x+w,N),i*h+h/2),fill=(v,v-3,v-10),width=3);x+=w+c.R.uniform(2,4)*K
    f=noise(c.R,1.6,5);a=np.asarray(c.im,float);c.im=Image.fromarray((a+np.where(f>.12,-9,np.where(f<-.2,5,0))[...,None]*[.7,1,1.4]).clip(0,255).astype('uint8'));c.d=ImageDraw.Draw(c.im,'RGBA')     # pale clouds of old paper
    b=c.spots(104,9000);TAN=[(212,194,168),(196,170,140),(224,210,188),(202,196,186),(184,156,126)]
    for x,y,_ in b:                                                  # loose bunches: one open flower with a dark seed, small leaves and rings round it
        T=c.at(x,y,c.R.random()*TAU);z=c.R.uniform(1.05,1.5)
        for i in range(15): a=i*2.4;q=z*(10+i*.75);c.leaf(T,q*math.cos(a),q*math.sin(a),c.R.uniform(0,TAU),z*c.R.uniform(9,13),z*c.R.uniform(6,8.5),TAN[c.R.integers(5)])
        for i in range(4): a=c.R.uniform(-2.2,2.2);q=z*c.R.uniform(15,20);X,Y=q*math.cos(a),q*math.sin(a);c.dot(T,X,Y,4.6*z,(236,228,212));c.dot(T,X,Y,3*z,(176,160,142));c.dot(T,X,Y,1.3*z,(236,228,212))
        for i in range(6): a=i*TAU/6;c.leaf(T,3*z*math.cos(a),3*z*math.sin(a),a,11*z,9*z,(247,243,235),(210,194,170))
        c.leaf(T,-5*z,0,0,10*z,7.5*z,(158,118,84))
    for x,y,_ in c.spots(27,9000,pre=[(a,d,82) for a,d,_ in b]):
        T=c.at(x,y,c.R.random()*TAU);k=c.R.random();g=c.R.uniform(.7,1.2)
        if k<.5: c.dot(T,0,0,4.6*g,(204,199,190));c.dot(T,.6,.4,2.2*g,(170,160,148))
        elif k<.7: c.dot(T,0,0,5*g,(198,190,178));c.dot(T,0,0,3.3*g,(240,236,226));c.dot(T,0,0,1.4*g,(166,140,112))
    for x,y,_ in c.spots(170,3000,pre=[(a,d,60) for a,d,_ in b]):
        w=['DREAM','BELIEVE'][c.R.integers(2)]
        if x<N-150 and y<N-50: c.d.text((x,y),w,font=F,fill=(176,170,160))
# the border flowers where they are in the photo (150 = one unit; the strips were read piece by piece). A cream peony, B tight coral rose, C ruffled coral peony, D half-open cream with pink heart,
# w white daisy, y coral daisy, h daisy from the side, b bud, f tiny white flowers
def spots_(ox,oy,t): return {k:[(ox+float(p.split(',')[0])/150,oy+float(p.split(',')[1])/150) for p in v.split()] for k,v in (e.split(':') for e in t.split(';'))}
def both(*D): return {k:sum((d.get(k,[]) for d in D),[]) for k in 'ABCDwyhbf'}
TOP=both(spots_(-.2,-2.1,'A:128,250 655,165 1605,200;B:980,92 1205,205;C:210,72 510,248 1450,290;D:400,72 880,278 1355,102;w:275,145 800,85 1270,300;y:45,95 1035,260;h:322,235 845,165;b:750,308 1235,108 1367,230;f:40,185 372,150 560,110 745,245 1060,160 1330,190 1500,140 240,290'),
 spots_(9.8,-2.1,'A:765,112 1225,285;B:620,210 1150,100;C:405,98 740,265 1370,200 1550,262;D:318,280 1015,205;w:235,100 692,292 1525,165;y:465,258 870,238;h:285,175 597,105 1040,322 1487,90;b:200,325 1130,172 1438,260;f:205,265 480,170 850,145 1045,100 1105,240 860,315 1295,100 1465,300'))
BOT=both(spots_(-.2,23.7,'A:415,215 860,22 1310,215 650,310;B:340,42 795,185 1235,22;C:565,120 1455,150;D:205,120 1100,105;w:735,90;y:75,145 955,130;h:245,225 690,12 1135,215;b:305,105 640,190 1215,72;f:65,60 315,155 470,45 690,215 935,225 940,35 1205,135 1400,280 85,215'),
 spots_(9.8,23.7,'A:250,88 770,215;B:195,230 1315,235;C:1080,90 640,275 1530,320;D:520,115 990,275 1460,100;w:125,135 910,95 1375,330;y:360,185 675,85 1145,295;h:75,60 955,195 545,250;b:845,50 1345,120 1490,265 35,205;f:80,225 350,265 370,95 680,170 890,240 860,290 1160,190 1340,60 1425,220'))
LEFT=both(spots_(-2.2,0,'A:218,755 125,1665;B:222,205 258,1155;C:125,440 295,910 155,1380 300,5;D:110,60 285,535 150,1010 330,1460;w:315,150 130,620 330,1090 155,1540;y:275,380 115,855 320,1325 255,1700;h:195,570 240,1490;b:127,178 240,40 165,1130 262,1000 200,1770;f:210,75 180,345 265,645 180,860 240,1030 225,1290 120,1110 205,390 250,1600'),
 spots_(-2.2,12,'A:130,830 285,1270 250,1780;B:258,265 285,890 110,1320;C:140,485 205,1120 330,30 120,1650;D:150,115 235,570 210,1460;w:345,215 135,640 190,955 275,1610;y:310,435 230,730;h:320,555 110,990 320,1440;b:170,235 285,110 265,1045 170,1355 190,1540;f:120,220 235,405 210,690 310,740 320,1000 220,1370 120,1180 235,150 215,1690'))
RIGHT=both(spots_(19.7,0,'A:210,165 240,860 260,1445;B:255,350 70,795 50,1510 300,1720;C:120,25 125,565 170,1300 305,1010 135,1680;D:115,1090 100,330 320,665;w:140,730 235,1600;y:95,955 295,510;h:230,685 285,1125;b:75,250 70,640 155,1215 190,1555;f:260,80 135,245 220,485 240,240 190,930 85,1210 65,1390 290,760'),
 spots_(19.7,12,'A:60,120 275,565 75,1040 285,1490;B:255,170 60,640 275,1105 50,1550;C:180,410 205,1355 275,1760;D:195,780 165,1690;w:160,235 185,1180 305,1625;y:195,25 225,935 65,1780;h:65,290 85,1225 305,750;b:150,660 245,325 275,1275 30,900 185,1545;f:290,30 280,285 90,480 230,690 45,760 310,950 85,1400 100,360 130,1580'))
def roses():
    m=2.03;s=Big(20+2*m,24+2*m,22);q=s.q
    for n,(x,y,w,h,P) in enumerate(((0,-m,20,m,TOP),(0,24,20,m,BOT),(-m,0,m,24,LEFT),(20,0,m,24,RIGHT))): s.b(m+x,m+y,w,h,picture(rosecloth(w+.1,h+.1,q,{k:[(a-x,b-y) for a,b in v] for k,v in P.items()},40+n),(m+x)*q,(m+y)*q))
    for x in(0,m+20):
        for y in(0,m+24): s.b(x,y,m,m,'b_peach')
    for i in range(5):
        for j in range(6):
            o=(m+4*i,m+4*j)
            for T in [lambda x,y:(x,y),lambda x,y:(4-y,x),lambda x,y:(4-x,4-y),lambda x,y:(y,4-x)]:
                s.b(0,0,1,1,'b_cream',o,T)
                if (i+j)%2==0: s.p([(1,0),(2,1),(1,1)],'b_green',o,T);s.p([(3,0),(3,1),(2,1)],'b_green',o,T);s.p([(1,0),(3,0),(2,1)],'b_cream',o,T)
                else: s.p([(0,0),(1,0),(0,1)],'b_green',o,T);s.b(1,0,2,1,'b_peach',o,T)
            s.b(1,1,2,2,'b_green' if (i+j)%2 else 'b_peach',o)
    return s.done()
REC.update({'b_peach':((227,178,154),lineroses),'b_green':((98,117,83),vines),'b_cream':((243,240,231),letters)});ALT.update({'b_peach':(0,(220,168,144),.6),'b_green':(0,(84,106,76),.6),'b_cream':(0,(236,230,218),.5)})
def back22(c): vines(c,1.75,(62,88,64),(242,196,170))
def cream_trim():
    from fabrics import cloth
    return .51,Image.fromarray(cloth('b_cream').clip(0,255).astype('uint8')).crop((0,60,512,100))
INFO={20:dict(name='Turquoise Stars',inch=66,make=stars,cloth=((20,170,192),(28,178,198),.5),back=back20,bind=(146,22,40)),
 21:dict(name='Kites and Dots',inch=78,make=kites,cloth=((104,156,206),(86,138,192),.6),back=back21,strip=lime_trim),
 22:dict(name='Peach Roses',inch=80,make=roses,cloth=((136,164,126),(124,152,114),.6),back=back22,strip=cream_trim)}
