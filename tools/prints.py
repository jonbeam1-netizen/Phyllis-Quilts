"""Draws the backing fabrics: seamless prints modelled on a fabric used in each quilt."""
import sys,math,numpy as np
from multiprocessing import Pool
from PIL import Image,ImageDraw,ImageFilter
from flatten import ROOT
S=1024;K=2;N=S*K
def noise(R,p,lo=1):   # seamless cloudy noise, -1..1
    f=np.fft.fftfreq(N//4)*N//4;f=np.hypot(f[:,None],f[None]);a=np.where(f>=lo,1/np.maximum(f,1)**p,0)
    z=np.fft.ifft2(a*np.exp(2j*np.pi*R.random(f.shape))).real;z=z/np.abs(z).max();return np.asarray(Image.fromarray(z.astype('float32'),'F').resize((N,N),Image.BICUBIC))
class Cloth:
    def __init__(s,seed,base,other=None,amt=.5,p=1.6):
        s.R=np.random.default_rng(seed);t=(noise(s.R,p,2)*1.3).clip(-1,1)[...,None]*amt
        base=np.array(base,float);o=np.array(other if other else [v*.8 for v in base],float)
        s.im=Image.fromarray((base*(1-np.abs(t))+np.where(t>0,o,base*2-o)*np.abs(t)).clip(0,255).astype('uint8'));s.d=ImageDraw.Draw(s.im,'RGBA')
    def spots(s,gap,tries=6000,pre=None):   # evenly tossed places that also wrap round the edges
        P=list(pre or []);out=[]
        for _ in range(tries):
            q=s.R.random(2)*N;ok=True
            for (x,y,g) in P:
                dx=abs(q[0]-x);dy=abs(q[1]-y);dx=min(dx,N-dx);dy=min(dy,N-dy)
                if dx*dx+dy*dy<((gap+g)/2*K)**2: ok=False;break
            if ok: P.append((q[0],q[1],gap));out.append((q[0],q[1],gap))
        return out
    def at(s,x,y,r=0):   # local -> cloth, drawn at every wrapped copy that shows
        c,n=math.cos(r),math.sin(r)
        return [lambda pts,ox=ox,oy=oy:[(x+ox+(a*c-b*n)*K,y+oy+(a*n+b*c)*K) for a,b in pts] for ox in(-N,0,N) for oy in(-N,0,N) if -260*K<x+ox<N+260*K and -260*K<y+oy<N+260*K]
    def poly(s,T,pts,col): 
        for t in T: s.d.polygon(t(pts),fill=tuple(col))
    def line(s,T,pts,col,w):
        for t in T:
            q=t(pts);s.d.line(q,fill=tuple(col),width=max(1,round(w*K)),joint='curve');r=w*K/2
            for x,y in(q[0],q[-1]): s.d.ellipse((x-r,y-r,x+r,y+r),fill=tuple(col))
    def dot(s,T,x,y,r,col): s.poly(T,[(x+r*math.cos(a),y+r*math.sin(a)) for a in np.linspace(0,2*math.pi,22)[:-1]],col)
    def leaf(s,T,x,y,a,l,w,col,vein=None):
        c,n=math.cos(a),math.sin(a);u=np.linspace(0,1,13);h=np.sin(np.pi*u**.8)*w/2;p=[(l*t,-k) for t,k in zip(u,h)]+[(l*t,k) for t,k in zip(u[::-1],h[::-1])]
        s.poly(T,[(x+p0*c-p1*n,y+p0*n+p1*c) for p0,p1 in p],col)
        if vein: s.line(T,[(x+l*.08*c,y+l*.08*n),(x+l*.85*c,y+l*.85*n)],vein,max(.7,w*.07))
    def flower(s,T,x,y,r,n,col,mid,a=0,w=.62,line=None):
        for i in range(n): s.leaf(T,x,y,a+i*2*math.pi/n,r,r*w,col,line)
        s.dot(T,x,y,r*.27,mid)
    def done(s,n,weave=.05,soft=.5):
        a=np.asarray(s.im.filter(ImageFilter.GaussianBlur(soft)).resize((S,S),Image.LANCZOS),float);y,x=np.mgrid[:S,:S]
        w=np.sin(x*np.pi*2/4)*np.where((y//2)%2,1,-1)*.5+np.sin(y*np.pi*2/4)*.5;g=s.R.normal(0,1,(S,S));a=a*(1+weave*(w*.6+g*.35))[...,None]
        Image.fromarray(a.clip(0,255).astype('uint8')).save(f'{ROOT}/build/back{n:02d}.png')
spiral=lambda r,turn=2.2,n=46,k=.9:[(r*(1-i/n)**k*math.cos(turn*2*math.pi*i/n),r*(1-i/n)**k*math.sin(turn*2*math.pi*i/n)) for i in range(n)]
star=lambda r,q=.45,n=5:[((r if i%2==0 else r*q)*math.sin(i*math.pi/n),-(r if i%2==0 else r*q)*math.cos(i*math.pi/n)) for i in range(2*n)]
def heart(r): return [(r*.0625*16*math.sin(t)**3,-r*.0625*(13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t))) for t in np.linspace(0,2*math.pi,40)]
def make(n):
    TAU=2*math.pi
    if n==0:   # black with white scrolls and dots
        c=Cloth(1,(24,24,26),(44,44,48),.6);W=(238,236,230);G=(150,150,152)
        big=c.spots(118)
        for x,y,_ in big:
            r=c.R.random()*TAU;T=c.at(x,y,r);f=c.R.choice([-1,1]);z=c.R.uniform(.85,1.1);sp=[(a*z,b*f*z) for a,b in spiral(34)];c.line(T,sp+[],W,3.4)
            tail=[((34+22*t)*z*math.cos(-t*1.5),(34+22*t)*z*math.sin(-t*1.5)*f) for t in np.linspace(0,1,14)];c.line(T,tail,W,3.4)
            for t in np.linspace(.15,1,6): q=(34+22*t)*z+9;c.dot(T,q*math.cos(-t*1.5),q*math.sin(-t*1.5)*f,2.6+1.6*t,W)
            for a in np.linspace(.6,4.6,8): c.dot(T,45*z*math.cos(a),45*z*math.sin(a)*f,2.3,G)
        for x,y,_ in c.spots(40,pre=[(a,b,122) for a,b,_ in big]): c.poly(c.at(x,y,c.R.random()*TAU),heart(8) if c.R.random()<.45 else star(8,.5),W)
    elif n==1: # aqua with little blue flowers
        c=Cloth(2,(150,214,222),(120,196,212),.55);b=c.spots(58)
        for x,y,_ in b:
            T=c.at(x,y,c.R.random()*TAU);z=c.R.uniform(.85,1.15);dk=c.R.random()<.6;c.leaf(T,8,6,.6,26*z,9,(64,140,150),(150,214,222));c.leaf(T,-8,6,2.5,24*z,9,(64,140,150),(150,214,222))
            c.flower(T,0,0,17*z,5,(38,116,190) if dk else (250,250,246),(250,214,150) if dk else (222,74,62),w=.75)
        for x,y,_ in c.spots(20,pre=[(a,q,66) for a,q,_ in b]): c.dot(c.at(x,y),0,0,3,(246,250,248))
    elif n==2: # navy with white and blue curls
        c=Cloth(3,(28,36,104),(20,24,74),.7);b=c.spots(128)
        for x,y,_ in b:
            T=c.at(x,y,c.R.random()*TAU);f=c.R.choice([-1,1]);z=c.R.uniform(.8,1.1);q=[(u*z,v*f*z) for u,v in spiral(52,2.4)]
            for col,w in(((62,120,206),17),((236,240,246),9),((40,52,140),2)): c.line(T,q,col,w)
        for x,y,_ in c.spots(38,pre=[(a,q,130) for a,q,_ in b]):
            T=c.at(x,y,c.R.random()*TAU);g=c.R.random()<.4;c.leaf(T,-13,0,0,28,11,(128,176,72) if g else (62,120,206),(28,36,104))
    elif n==3: # periwinkle with orange blossoms
        c=Cloth(4,(118,152,216),(150,182,226),.7);b=c.spots(84)
        for x,y,_ in b:
            T=c.at(x,y,c.R.random()*TAU)
            for a in(.4,2.4,4.6): c.leaf(T,8*math.cos(a),8*math.sin(a),a,32,13,(172,212,176),(118,152,216))
            c.flower(T,0,0,21,6,(238,154,56),(255,244,214),w=.66,line=(214,120,30))
        for x,y,_ in c.spots(24,pre=[(a,q,84) for a,q,_ in b]): c.dot(c.at(x,y),0,0,3,(240,246,252))
    elif n==4: # roses on warm grey
        c=Cloth(5,(222,212,200),(208,196,184),.6);b=c.spots(150)
        for x,y,_ in b:
            T=c.at(x,y,c.R.random()*TAU);z=c.R.uniform(.85,1.12)
            for a,l in((.3,64),(1.0,50),(2.7,62),(3.6,48),(5.2,56)): c.leaf(T,14*math.cos(a),14*math.sin(a),a,l*z,24*z,(126,154,84) if l>50 else (158,180,112),(94,122,64))
            for i in range(6): a=i*TAU/6;c.dot(T,19*z*math.cos(a),19*z*math.sin(a),17*z,(214,72,78) if i%2 else (224,88,90))
            c.dot(T,0,0,22*z,(232,108,104));c.dot(T,2*z,-2*z,15*z,(208,58,68))
            for rr,cc,w in((20,(246,158,146),3),(13,(244,150,138),2.6),(6,(246,170,150),2.4)):
                for k0 in(0,2.1,4.2): c.line(T,[(rr*z*math.cos(k0+rr+t),rr*z*math.sin(k0+rr+t)) for t in np.linspace(0,1.5,9)],cc,w)
        for x,y,_ in c.spots(46,pre=[(a,q,150) for a,q,_ in b]):
            T=c.at(x,y,c.R.random()*TAU);c.line(T,[(-16,4),(-4,0),(10,2)],(150,170,110),1.6);c.leaf(T,-6,0,-1,13,6,(158,180,112));c.leaf(T,0,1,1,13,6,(158,180,112));c.dot(T,12,2,5,(226,96,96))
    elif n==5: # gold with dark leaves
        c=Cloth(6,(196,142,62),(164,110,44),.8);b=c.spots(62)
        for x,y,_ in b:
            T=c.at(x,y,c.R.random()*TAU);D=(44,40,52) if c.R.random()<.7 else (122,36,38)
            c.line(T,[(-24,0),(0,-2),(24,0)],D,2)
            for i in range(4):
                for f in(-1,1): c.leaf(T,-18+i*12,-1,f*.75,20-i*1.5,8.5,D,(226,178,96))
            c.leaf(T,20,0,0,18,8,D,(226,178,96))
        for x,y,_ in c.spots(20,pre=[(a,q,70) for a,q,_ in b]): c.dot(c.at(x,y),0,0,2.6,(238,200,124))
    elif n==6: # night sky navy
        c=Cloth(7,(24,38,78),(38,60,112),.8);b=c.spots(74)
        for x,y,_ in b:
            k=c.R.random();T=c.at(x,y,c.R.random()*TAU);z=c.R.uniform(.7,1.15)
            if k<.5: c.poly(T,star(19*z,.38,4),(150,190,234));c.poly(T,star(9*z,.4,4),(232,242,252))
            else: c.poly(T,star(16*z,.45,5),(242,214,118) if k<.8 else (226,132,44))
        for x,y,_ in c.spots(15,9000,pre=[(a,q,58) for a,q,_ in b]): c.dot(c.at(x,y),0,0,c.R.choice([1.2,1.8,2.4]),(128,164,214))
    elif n==7: # her real backing: sea green, white and sky blue in loose brush strokes
        c=Cloth(8,(120,204,178),(158,220,204),.7);f,g,h,d=(noise(c.R,p,l) for p,l in((1.7,3),(1.5,5),(1.5,6),(1.9,2)));f,g,h,d=(v/v.std() for v in(f,g,h,d))
        for lay,(m,gap) in enumerate(((7600,0),(9000,0),(5200,0))):
            for _ in range(m):
                x,y=c.R.random(2)*N;q=(int(y)%N,int(x)%N);v=f[q]+c.R.normal(0,.55);a=.95*d[q]+c.R.normal(0,.22);l=c.R.uniform(16,44)*(1.15-.25*lay);w=c.R.uniform(3,8)*(1.2-.3*lay)
                if g[q]>1.15 and c.R.random()<.6: col=(150,202,236) if c.R.random()<.8 else (176,214,240)
                elif h[q]>1.5 and c.R.random()<.4: col=(206,230,178)
                elif v>.75: col=(214,238,230) if c.R.random()<.7 else (232,244,240)
                elif v>-.15: col=(158,222,204)
                elif v>-1.1: col=(116,204,176)
                else: col=(86,182,152)
                k=c.R.uniform(-.5,.5);P=[(l*(t-.5),k*l*.5*(1-(2*t-1)**2)) for t in np.linspace(0,1,7)];T=c.at(x,y,a);c.line(T,P,(*col,150 if lay<2 else 120),w)
                if lay==2: c.line(T,[(u,z+w*.45) for u,z in P[1:-1]],tuple(int(b*.86) for b in col)+(90,),.9)
        for x,y,_ in c.spots(150): c.leaf(c.at(x,y,c.R.normal(0,.5)),-6,0,0,14,4.5,(104,134,218,190))
    elif n==8: # teal batik with ferns and hearts (her quilting stitches are hearts)
        c=Cloth(9,(22,112,118),(10,72,82),1,1.9);b=c.spots(140)
        for x,y,_ in b:
            T=c.at(x,y,c.R.random()*TAU);L=(98,196,190)
            c.line(T,[(-54+i*9,9*math.sin(i*.35)) for i in range(13)],L,2.2)
            for i in range(1,12):
                l=26*math.sin(math.pi*(i+1.5)/14)+5
                for f in(-1,1): c.leaf(T,-54+i*9,9*math.sin(i*.35),f*.95,l,7.5,L)
        for x,y,_ in c.spots(50,pre=[(a,q,128) for a,q,_ in b]): c.poly(c.at(x,y,c.R.uniform(-.6,.6)),heart(12),(214,122,62) if c.R.random()<.5 else (168,220,208))
    elif n==9: # raspberry marble with tone-on-tone petals
        c=Cloth(10,(206,30,88),(168,16,66),1,1.9);b=c.spots(112)
        for x,y,_ in b: T=c.at(x,y,c.R.random()*TAU);c.flower(T,0,0,42*c.R.uniform(.8,1.1),8,(232,82,128,235),(250,190,208),w=.4,line=(206,30,88))
        for x,y,_ in c.spots(32,pre=[(a,q,112) for a,q,_ in b]): c.dot(c.at(x,y),0,0,4,(250,190,208))
    elif n==10: # bandana red with stars
        c=Cloth(11,(168,32,40),(134,20,32),.7);b=c.spots(110);C=(246,236,214)
        for x,y,_ in b:
            k=c.R.random();T=c.at(x,y,c.R.uniform(-.5,.5));c.poly(T,star(31,.45),(C if k<.5 else (226,166,58) if k<.78 else (52,86,170)))
            for i in range(20): c.dot(T,42*math.cos(i*TAU/20),42*math.sin(i*TAU/20),2,C)
        for x,y,_ in c.spots(30,pre=[(a,q,122) for a,q,_ in b]): c.dot(c.at(x,y),0,0,3.4,C)
    elif n==11: # evergreen with snowflakes
        c=Cloth(12,(22,98,56),(10,68,38),.9,1.8);b=c.spots(104);W=(240,246,240)
        for x,y,_ in b:
            T=c.at(x,y,c.R.random()*TAU);z=c.R.choice([.62,.85,1.15])
            for i in range(6):
                a=i*TAU/6;co,si=math.cos(a),math.sin(a);c.line(T,[(0,0),(36*z*co,36*z*si)],W,2.8*z+.6)
                for q,l in((.45,.3),(.72,.24)):
                    for f in(-1,1): c.line(T,[(36*z*q*co,36*z*q*si),(36*z*(q*co+l*math.cos(a+f)),36*z*(q*si+l*math.sin(a+f)))],W,2.2*z+.5)
        for x,y,_ in c.spots(26,pre=[(a,q,100) for a,q,_ in b]): c.dot(c.at(x,y),0,0,c.R.choice([1.8,2.6,3.6]),(212,232,214))
    elif n==12: # pink with plum and white garden flowers
        c=Cloth(13,(242,178,172),(232,156,156),.6);b=c.spots(92)
        for x,y,_ in b:
            T=c.at(x,y,c.R.random()*TAU);k=c.R.random();col,m=((94,40,98),(246,214,150)) if k<.4 else ((214,40,78),(255,236,214)) if k<.7 else ((255,248,244),(214,40,78))
            for a in(.5,2.2,4.2): c.leaf(T,12*math.cos(a),12*math.sin(a),a+.3,32,12,(98,142,76),(242,178,172))
            c.flower(T,0,0,24,7,col,m,w=.55)
        for x,y,_ in c.spots(28,pre=[(a,q,94) for a,q,_ in b]): c.flower(c.at(x,y),0,0,7,5,(255,246,242),(214,120,130),w=.8)
    elif n==13: # brown with horseshoes, like the zigzag border
        c=Cloth(14,(74,52,40),(50,34,28),.9);b=c.spots(100)
        for x,y,_ in b:
            T=c.at(x,y,c.R.random()*TAU);g=c.R.random()<.72;C=(196,156,98) if g else (150,146,142);D=(74,52,40)
            u=[(32*math.sin(t)*(1 if abs(t)<2 else 1-.12*(abs(t)-2)),-36*math.cos(t)) for t in np.linspace(-2.62,2.62,34)];c.line(T,u,C,14);c.line(T,u,D,2.2)
            for t in(-2.3,-1.7,-1.1,1.1,1.7,2.3): c.dot(T,32*math.sin(t),-36*math.cos(t),2.7,(34,24,20))
        for x,y,_ in c.spots(30,pre=[(a,q,112) for a,q,_ in b]): c.poly(c.at(x,y,c.R.random()*TAU),star(7,.45),(196,156,98))
    elif n==14: # burnt orange with daisies
        c=Cloth(15,(206,112,34),(176,84,26),.7);b=c.spots(108)
        for x,y,_ in b:
            T=c.at(x,y,c.R.random()*TAU);k=c.R.random();z=c.R.uniform(.75,1.1)
            if k<.42: c.flower(T,0,0,38*z,12,(252,240,234),(232,170,44),w=.3)
            elif k<.7: c.flower(T,0,0,34*z,8,(240,142,160),(120,32,84),w=.5,line=(214,96,126))
            else: c.flower(T,0,0,34*z,9,(120,32,84),(238,184,60),w=.45,line=(170,70,130))
        for x,y,_ in c.spots(40,pre=[(a,q,104) for a,q,_ in b]):
            T=c.at(x,y,c.R.random()*TAU)
            if c.R.random()<.5: c.leaf(T,-15,0,0,31,13,(34,84,60),(120,160,90))
            else: c.dot(T,0,0,8,(240,190,70));c.dot(T,0,0,3.4,(150,56,30))
    elif n==15: # garden leaves on plum
        c=Cloth(16,(84,30,74),(56,16,52),.9,1.9);b=c.spots(92)
        for x,y,_ in b:
            T=c.at(x,y,c.R.random()*TAU);k=c.R.random();z=c.R.uniform(.85,1.1)
            if k<.6:
                g=(104,176,68) if k<.35 else (62,134,56);c.line(T,[(-34*z,0),(30*z,0)],g,2.4)
                for i in range(3):
                    for f in(-1,1): c.leaf(T,(-20+i*17)*z,0,f*.8,26*z,13*z,g,(178,220,128))
                c.leaf(T,26*z,0,0,24*z,13*z,g,(178,220,128))
            elif k<.8:
                for px,py in((-9,6),(9,6),(0,-9)): c.dot(T,px,py,11,(214,44,46));c.dot(T,px-3,py-3,3,(250,170,150))
                c.leaf(T,0,-14,-2.3,20,9,(104,176,68));c.leaf(T,0,-14,-.8,20,9,(104,176,68))
            else: c.dot(T,0,0,20,(238,128,36));c.dot(T,0,0,16,(250,190,96));[c.leaf(T,2*math.cos(a),2*math.sin(a),a,13,6.5,(238,140,44)) for a in np.arange(8)*TAU/8]
        for x,y,_ in c.spots(28,pre=[(a,q,92) for a,q,_ in b]): c.dot(c.at(x,y),0,0,2.8,(188,120,170))
    else: import more;q=more.info()[n];c=Cloth(n+1,*q['cloth']);q['back'](c)
    c.done(n);return n
def binds():
    # grey and white chevron, seen on the edge of the black and white quilt
    w,h=192,64;y,x=np.mgrid[:h*4,:w*4]/4;t=((y+np.abs((x%32)-16))%16)<8;a=np.where(t[...,None],[120,120,124],[244,242,238]);Image.fromarray(a.astype('uint8')).resize((w,h),Image.LANCZOS).save(f'{ROOT}/build/bind00.png')
if __name__=='__main__':
    binds()
    with Pool(5) as p:
        for r in p.imap_unordered(make,[int(x) for x in sys.argv[1:]] or [*range(16),*__import__('more').info()]): print(r,end=' ',flush=True)
