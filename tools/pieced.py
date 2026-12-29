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
