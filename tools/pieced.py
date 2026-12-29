"""Bed quilts drawn from scratch, piece by piece (inches, 20 px each). The photos only show parts of these three."""
import math,numpy as np
from PIL import Image,ImageDraw,ImageFilter
from fabrics import lay
PPI=20
class Top:
    def __init__(s,w,h,seed): s.w,s.h=w,h;s.k=PPI*2;s.lab=Image.new('I',(round(w*s.k),round(h*s.k)),0);s.d=ImageDraw.Draw(s.lab);s.P=[];s.R=np.random.default_rng(seed)
    def poly(s,pts,fab,turn=None):
        s.P.append((fab,[(x*s.k,y*s.k) for x,y in pts],s.R.integers(4) if turn is None else turn));s.d.polygon(s.P[-1][1],fill=len(s.P))
    def box(s,x,y,w,h,fab,turn=None): s.poly([(x,y),(x+w,y),(x+w,y+h),(x,y+h)],fab,turn)
    def done(s):
        L=np.asarray(s.lab);H,W=L.shape;out=np.zeros((H//2,W//2,3),'float32');acc=np.zeros((H//2,W//2),'float32')
        for i,(fab,pts,turn) in enumerate(s.P,1):
            xs=[p[0] for p in pts];ys=[p[1] for p in pts];x0,y0=max(0,int(min(xs))//2-1),max(0,int(min(ys))//2-1);x1,y1=min(W//2,int(max(xs))//2+2),min(H//2,int(max(ys))//2+2)
            if x1<=x0 or y1<=y0: continue
            m=(L[2*y0:2*y1,2*x0:2*x1]==i).reshape(y1-y0,2,x1-x0,2).mean((1,3)).astype('float32')
            if not m.any(): continue
            f=lay(fab,m.shape,tuple(s.R.integers(0,512,2)),turn)*s.R.uniform(.97,1.02);out[y0:y1,x0:x1]+=f*m[...,None];acc[y0:y1,x0:x1]+=m
        e=np.zeros(L.shape,'float32');e[:,1:]+=L[:,1:]!=L[:,:-1];e[1:]+=L[1:]!=L[:-1]     # sewn seams: a soft dip along every join
        e=np.asarray(Image.fromarray(((e>0)*255).astype('uint8')).filter(ImageFilter.GaussianBlur(2.6)).resize((W//2,H//2),Image.BOX),float)/255
        return out/np.maximum(acc,.01)[...,None]*(1-np.minimum(e*.75,.26))[...,None]
def navy():
    b,r=18.2,1.95;p=b+3*r;n=4;t=Top(n*p+3*r,n*p+3*r,7)
    for i in range(n+1):
        for j in range(n+1):
            x,y=i*p,j*p
            for a in range(3):
                for c in range(3): t.box(x+a*r,y+c*r,r,r,'gold' if (a+c)%2==0 else 'navy')
                if i<n: t.box(x+3*r,y+a*r,b,r,'pin' if a==1 else 'navy')
                if j<n: t.box(x+a*r,y+3*r,r,b,'pin' if a==1 else 'navy')
            if i==n or j==n: continue
            X,Y=x+3*r,y+3*r;q=b/4;t.box(X,Y,b,b,'navy');M=lambda pts:[(X+u*b,Y+v*b) for u,v in pts]
            for tri in([(.25,0),(.75,0),(.5,.25)],[(.25,1),(.75,1),(.5,.75)],[(0,.25),(0,.75),(.25,.5)],[(1,.25),(1,.75),(.75,.5)]): t.poly(M(tri),'pin')
            for u in(0,3):
                for v in(0,3):
                    for a in(0,1):
                        for c in(0,1): t.box(X+u*q+a*q/2,Y+v*q+c*q/2,q/2,q/2,'gold' if (a==c)==(u==v) else 'pin')
            g,h=.25+.18,.75-.18                                      # churn dash in the middle
            t.box(X+g*b,Y+g*b,(h-g)*b,(h-g)*b,'gold');z=.09
            t.box(X+g*b,Y+(g-z)*b,(h-g)*b,z*b,'pin');t.box(X+g*b,Y+h*b,(h-g)*b,z*b,'pin');t.box(X+(g-z)*b,Y+g*b,z*b,(h-g)*b,'pin');t.box(X+h*b,Y+g*b,z*b,(h-g)*b,'pin')
            for u,v,a,c in((g,g,-1,-1),(h,g,1,-1),(g,h,-1,1),(h,h,1,1)): t.poly(M([(u,v),(u+a*.18,v),(u,v+c*.18)]),'gold')
    return t.done()
# rose patchwork as seen in the photo, 7 x 10 blocks. X = one block, X/Y = upper and lower half, X|Y = left and right half, * = star.
# <XY_Z: two blocks wide, X and Y above a long Z.  <Z_XY: long Z above X and Y.  ^X,Y|Z / ^Z|X,Y: two blocks tall with a long Z right / left.
ROSE=['^B,R|C T S B ^F,E|S E *','. T <T_PF . . R T/S','<TF_R . S ^T|E,R <TS_F . C','P E * . B T P','^C,E|F T B F ^E,T|T C E','. R <C_SB . . B R/S','<TB_E . R ^T|F,B <CT_P . C','F T C . R F *','S|P * F P ^E,B|T T R','C B B/T C . R F/B']
def rose():
    nx,ny,s,b=11,13,1.,7.;p=b+s;t=Top(nx*p+s,ny*p+s,4);t.box(0,0,t.w,t.h,'sash');G=[[None]*nx for _ in range(ny)]
    for j,row in enumerate(ROSE):
        for i,c in enumerate(row.split()): G[j+1][i+2]=c
    R=np.random.default_rng(12);F=list('BTSCRPEFT');last=[]
    def pick():
        while True:
            f=F[R.integers(len(F))]
            if f not in last[-2:]: last.append(f);return f
    for j in range(ny):                                              # the part hanging over the bed: carried on in the same style
        for i in range(nx):
            if G[j][i]: continue
            k=R.random();a,c,d=pick(),pick(),pick()
            if k<.16 and i+1<nx and not G[j][i+1]: G[j][i]=f'<{a}{c}_{d}' if R.random()<.5 else f'<{d}_{a}{c}';G[j][i+1]='.'
            elif k<.36 and j+1<ny and not G[j+1][i]: G[j][i]=f'^{a},{c}|{d}' if R.random()<.5 else f'^{d}|{a},{c}';G[j+1][i]='.'
            elif k<.43: G[j][i]=f'{a}/{c}'
            elif k<.49 and (i+j)%2: G[j][i]='*'
            else: G[j][i]=a
    for j in range(ny):
        for i in range(nx):
            c=G[j][i];x,y=i*p+s,j*p+s;h=b/2;w2=2*b+s
            if c=='.': continue
            if c=='*':
                cx,cy=x+b/2,y+b/2;tilt=.0
                for q in range(8):
                    a=q*math.pi/4+math.pi/8;A=lambda r,g:(cx+r*b*math.cos(g),cy+r*b*math.sin(g));t.poly([(cx,cy),A(.2929,a-math.pi/8),A(.53,a),A(.2929,a+math.pi/8)],'K')
            elif c[0]=='<':
                u,v=c[1:].split('_')
                for part,yy in((u,y),(v,y+h)):
                    if len(part)==1: t.box(x,yy,w2,h,part)
                    else: t.box(x,yy,b,h,part[0]);t.box(x+p,yy,b,h,part[1])
            elif c[0]=='^':
                u,v=c[1:].split('|')
                for part,xx in((u,x),(v,x+h)):
                    if len(part)==1: t.box(xx,y,h,w2,part)
                    else: t.box(xx,y,h,b,part[0]);t.box(xx,y+p,h,b,part[2])
            elif '/' in c: t.box(x,y,b,h,c[0]);t.box(x,y+h,b,h,c[2])
            elif '|' in c: t.box(x,y,h,b,c[0]);t.box(x+h,y,h,b,c[2])
            else: t.box(x,y,b,b,c)
    return t.done()
# christmas trees, background+tree, row by row as in the photo. In the last rows the first one or two are out of the picture (my choice).
TREES='GQ OM DK LG MV QX VK NG MO/KN ML QN VO NK GO LV DM OQ/VX OH DV HM GQ KD VM NL MK/ND GL QL MK LN XV HG DO KX/VQ OG MD OK DV KL MN KM LD/NL XK QG VO NQ VH HO GO LM/KG LD MO HK XQ NM MQ KO DH/LN DK QV GN OG DN KM VL QM'
def trees():
    a,b,wh,gr=7.,9.2,4.5,7.;m=wh+gr;t=Top(9*a+2*m,8*b+2*m,11);W,H=t.w,t.h
    for z,fab,o in((gr,'xV',0),(wh,'xQ',gr)):
        for pts in([(o,o),(W-o,o),(W-o-z,o+z),(o+z,o+z)],[(o,H-o),(W-o,H-o),(W-o-z,H-o-z),(o+z,H-o-z)],[(o,o),(o+z,o+z),(o+z,H-o-z),(o,H-o)],[(W-o,o),(W-o-z,o+z),(W-o-z,H-o-z),(W-o,H-o)]): t.poly(pts,fab)
    for j,row in enumerate(TREES.split('/')):
        for i,(g,f) in enumerate(row.split()):
            x,y=m+i*a,m+j*b;bg='x'+g;tb=y+7.9;turn=int(t.R.integers(4));n=len(t.P);lean=t.R.uniform(-.25,.25)
            t.box(x,y,a,b,bg,turn);t.poly([(x+a/2+lean,y+.75),(x+a-.85,tb),(x+.85,tb)],'x'+f,turn=0);t.box(x+a/2-.6,tb,1.2,y+b-tb,'xT')
    return t.done()
# ---------- little cowboy: every strip and block in the order of the photo. The top-left corner star is folded away there: green is my choice.
def smooth(P,n=9):                                                   # rounds a cut-out shape through its points
    P=np.array(P,float);o=[]
    for i in range(len(P)):
        a,b,c,d=P[i-1],P[i],P[(i+1)%len(P)],P[(i+2)%len(P)]
        for t in np.linspace(0,1,n,endpoint=False): o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return [tuple(v) for v in o]
BOOT=[(.33,.13),(.42,.16),(.52,.13),(.62,.16),(.73,.12),(.72,.36),(.75,.6),(.745,.84),(.61,.84),(.575,.745),(.47,.855),(.3,.87),(.145,.855),(.15,.775),(.34,.67),(.42,.47),(.38,.28)]
HAT=[(.075,.47),(.13,.415),(.21,.45),(.29,.52),(.32,.36),(.385,.225),(.45,.22),(.5,.265),(.55,.22),(.615,.225),(.68,.36),(.71,.52),(.79,.45),(.87,.415),(.925,.47),(.87,.64),(.72,.755),(.5,.79),(.28,.755),(.13,.64)]
def shoe(cx,w=.2,th=.078):
    f=lambda r,t:(cx-(w+r)*math.cos(t)*(1.04-.1*max(0,-math.sin(t))),.52+(.27+r)*math.sin(t) if math.sin(t)>0 else .52+.27*math.sin(t)/math.sin(.9))
    T=np.linspace(-.9,math.pi+.9,34);return [f(th/2,t) for t in T]+[f(-th/2,t) for t in T[::-1]]
def star5(cx,cy,r,a): return [(cx+(r if i%2==0 else r*.46)*math.sin(a+i*math.pi/5),cy-(r if i%2==0 else r*.46)*math.cos(a+i*math.pi/5)) for i in range(10)]
TAU=2*math.pi
MAN=[('cs','446,600 395,606 350,638 306,666 370,669 415,656 446,632',0),('cs','592,526 618,540 684,544 656,570 674,599 632,591 604,566',0),
 ('cV','443,600 500,556 588,500 616,560 640,598 712,616 704,655 660,690 656,730 560,712 452,695 446,650',0),
 ('cH','337,375 355,345 400,338 435,345 450,322 480,314 515,332 545,370 580,358 630,350 670,366 684,405 668,455 625,500 570,532 520,560 460,590 400,609 355,600 332,565 340,520 372,490 350,435',1),
 ('cN','457,730 560,738 668,726 692,790 699,890 640,900 575,888 520,917 470,836 466,790',0),('cY','450,686 560,697 664,724 672,740 560,744 455,738',0),
 ('cH','430,830 472,832 524,918 510,942 440,985 356,1003 313,962 366,900 400,850',0),('cH','362,1000 415,984 445,1004 472,1040 472,1064 440,1076 395,1064 364,1032',1),
 ('cH','572,886 640,893 713,908 692,1000 664,1060 600,1052 581,1032 575,950',0),('cH','652,1012 700,994 742,1020 780,1044 784,1068 740,1077 690,1072 650,1060',1),
 ('cL','630,776 680,734 692,746 632,802',0),('cK','704,618 752,616 772,640 750,682 742,735 705,753 675,737 650,712 658,682 698,650',1),('cL','786,582 812,602 738,696 712,694 716,664 752,630',0),
 ('cB','753,550 800,488 845,420 900,393 992,376 940,424 908,470 886,512 882,560 852,592 814,608',0),('cb','992,376 976,420 986,490 999,542 966,579 928,570 896,512 906,458 942,412',1),
 ('cK',' '.join(f'{770+28*math.cos(t):.0f},{656+28*math.sin(t):.0f}' for t in np.linspace(0,TAU,12,endpoint=False)),1),
 ('cD','800,705 840,696 874,728 881,778 850,800 815,776 792,735',1),('ce','940,812 958,776 984,767 1006,790 1000,824 962,848 938,838',1),('cC','850,800 892,781 945,802 969,870 966,940 942,998 910,1009 875,966 845,900 837,842',1)]
EDGE=dict(top='UGYRLSYUMyONYMNOyLR',right='NyGMUYNSYRUYSMNOUyN',left='yUGRLOUMyGNYMUSYNOR',bottom='USyNROUySRUOYRNyNGy')
BAND=dict(nw='YUGMYNyON',ne='LyNRGUYSN',se='GNYORLYSM',sw='MSNYUOYRL')
def cowboy():
    t=Top(100,100,10);A=[]
    def app(pts,fab): t.poly([(x/10,y/10) for x,y in pts],fab);A.append((fab,t.P[-1][1]))
    e,s=78,22;L=1000-2*e;w=L/19;t.box(0,0,100,100,'cK')
    for i in range(19):
        a=(e+i*w)/10;t.box(a,0,w/10,e/10,'c'+EDGE['top'][i]);t.box(a,100-e/10,w/10,e/10,'c'+EDGE['bottom'][i]);t.box(0,a,e/10,w/10,'c'+EDGE['left'][i]);t.box(100-e/10,a,e/10,w/10,'c'+EDGE['right'][i])
    for x,y,f,r in((0,0,'cG',.1),(1000-e,0,'cY',-.12),(0,1000-e,'cN',.1),(1000-e,1000-e,'cM',.16)): t.box(x/10,y/10,e/10,e/10,'cW');app(star5(x+e/2,y+e/2+2,33,r),f)
    C=lambda i,j:(100+100*i,100+100*j)
    def cell(i,j,f): x,y=C(i,j);t.box(x/10,y/10,10,10,f)
    def half(i,j,d,up,lo):                                           # d '/' : up is the upper left; d '\\' : up is the upper right
        x,y=C(i,j);x/=10;y/=10;cell(i,j,lo);t.poly([(x,y),(x+10,y),(x,y+10)] if d=='/' else [(x,y),(x+10,y),(x+10,y+10)],up)
    for i,j,f in((3,0,'N'),(2,1,'M'),(1,2,'y'),(0,3,'G'),(4,0,'R'),(5,1,'G'),(6,2,'N'),(7,3,'y'),(0,4,'N'),(1,5,'O'),(2,6,'R'),(3,7,'Y'),(7,4,'N'),(6,5,'M'),(5,6,'Y'),(4,7,'S')): cell(i,j,'c'+f)
    for i,j,d,a,b in((0,0,'/','G','M'),(1,0,'/','N','O'),(0,1,'/','Y','N'),(6,0,'\\','M','L'),(7,0,'\\','U','Y'),(7,1,'\\','S','N'),(0,6,'\\','y','R'),(0,7,'\\','U','G'),(1,7,'\\','y','S'),(7,6,'/','Y','O'),(6,7,'/','N','R'),(7,7,'/','U','Y')): half(i,j,d,'c'+a,'c'+b)
    def pic(i,j,*parts):
        cell(i,j,'cW');x,y=C(i,j)
        for P,f in parts: app([(x+100*u,y+100*v) for u,v in P],'c'+f)
    b,h=smooth(BOOT),smooth(HAT)
    pic(2,0,(b,'Y'));pic(7,2,(b,'G'));pic(1,6,(b,'U'));pic(5,7,(b,'R'));pic(0,2,(h,'O'));pic(6,1,(h,'Y'));pic(2,7,(h,'M'));pic(6,6,(h,'U'))
    pic(1,1,(shoe(.36),'M'),(shoe(.63),'L'));pic(5,0,(shoe(.63),'S'),(shoe(.36),'N'));pic(0,5,(shoe(.36),'y'),(shoe(.63),'R'));pic(7,5,(shoe(.63),'Y'),(shoe(.36),'O'))
    q=math.sqrt(.5);D=lambda u,v:(50+(u-v)*q/10,50+(u+v)*q/10)       # the diamond: u runs to the lower right, v to the lower left
    sq=lambda u0,v0,u1,v1,f:t.poly([D(u0,v0),D(u1,v0),D(u1,v1),D(u0,v1)],f)
    O=400*q;I=O-s;n=175.;z=2*n/9;sq(-O,-O,O,O,'cK')
    for i in range(9):
        a=-n+i*z;sq(-I,a,-n,a+z,'c'+BAND['nw'][i]);sq(a,-I,a+z,-n,'c'+BAND['ne'][i]);sq(n,a,I,a+z,'c'+BAND['se'][i]);sq(a,n,a+z,I,'c'+BAND['sw'][i])
    m=(n+I)/2
    for u,v,f,r in((-1,-1,'cR',.12),(1,-1,'cY',.1),(1,1,'cG',.05),(-1,1,'cU',-.1)):
        sq(min(u*n,u*I),min(v*n,v*I),max(u*n,u*I),max(v*n,v*I),'cW');x,y=D(u*m,v*m);app(star5(x*10,y*10+1,35,r),f)
    sq(-n,-n,n,n,'cW')
    for f,P,r in MAN:
        P=[tuple(map(float,v.split(','))) for v in P.split()];z,ox,oy=(.86,112,96) if f in('cD','ce','cC') else (1,0,0);app([(273.4+(x*z+ox)*.3743,259+(y*z+oy)*.3743) for x,y in(smooth(P) if r else P)],f)
    out=t.done();H,W=out.shape[:2];lab=np.asarray(t.lab);sh=np.zeros((H,W));ed=Image.new('RGBA',(2*W,2*H),(0,0,0,0));d=ImageDraw.Draw(ed)
    for f,P in A:                                                    # the close stitching that holds each cut-out down
        d.polygon(P,fill=(0,0,0,0));c=lay(f,(64,64)).mean((0,1))*.74;d.line(P+P[:2],fill=tuple(int(v) for v in c)+(255,),width=7,joint='curve')
    m=Image.new('L',(2*W,2*H),0);dm=ImageDraw.Draw(m)
    for f,P in A: dm.polygon(P,fill=255)
    m=m.resize((W,H),Image.BOX);b=np.asarray(m.filter(ImageFilter.GaussianBlur(7)),float)/255;mm=np.asarray(m,float)/255
    out=out*(1-.3*b*(1-mm))[...,None];e=np.asarray(ed.resize((W,H),Image.BOX),float);k=e[...,3:]/255*.85
    return np.pad(out*(1-k)+e[...,:3]*k,((44,44),(44,44),(0,0)),mode='edge')   # the trim covers this much, so the corner stars stay whole
