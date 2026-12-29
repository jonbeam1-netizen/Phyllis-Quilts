"""Wedding ring quilt, 6 x 6 rings, drawn from scratch the way it was sewn: true shapes, measured from the close-up,
and drawn fabrics after hers. Only the colour order of the arcs is read from the wide photo, where it can be seen.
Arm coordinates: t runs from a dark crossing (0) to a star crossing (1), s is sideways (- left, + right)."""
import numpy as np
import math
from PIL import Image,ImageDraw,ImageFilter
from quilts import Q
from flatten import build,sample,ROOT
from prints import heart
from fabrics import cloth,lay
big2=lambda a:a.repeat(2,0).repeat(2,1)
hump=lambda u:1-(2*u-1)**2
s_in=lambda u:.09*hump(u);s_out=lambda u:.08+.135*hump(u)
def make(U=305):
    L=2*U;T,Z=np.meshgrid((np.arange(L)+.5)/L,(np.arange(L)+.5)/L-.5);m=np.abs(Z);wedge=m<=np.minimum(T,1-T)+1e-9
    v=np.full_like(T,.5)
    for _ in range(8): u=((T-.16+.08*v)/(.68+.16*v)).clip(0,1);v=((m-s_in(u))/(s_out(u)-s_in(u))).clip(-1,3)
    lab=np.zeros(T.shape,int);side=(Z>0).astype(int)                      # which piece every spot belongs to
    lab[v>1]=1;big=(v>1)&(T>.5+(.5-m)*(.2/.316));lab[big]=2
    strip=(v>=0)&(v<=1);k8=(u*8).astype(int).clip(0,7);lab[strip]=10+k8[strip]
    melon=(m<.09*(1-((T-.5)/.34)**2))&(T>.16)&(T<.84);lab[melon]=3
    kw=np.where(T<.70,(T-.40)/.30,(.84-T)/.14)*.046;lab[melon&(m<kw)]=4
    lab[T+m<=.16]=5;lab[(1-T)+m<=.16]=6
    code=lab*2+side*~np.isin(lab,(5,6));e=np.zeros(T.shape)
    e[:,1:]+=code[:,1:]!=code[:,:-1];e[1:]+=code[1:]!=code[:-1];rim=np.abs(m-np.minimum(T,1-T))<.6/L;e[rim]=1
    seam=np.asarray(Image.fromarray(((e>0)*255).astype('uint8')).filter(ImageFilter.GaussianBlur(U/150)),float)/255
    seam=1-np.minimum(seam*.55,.3)[...,None]
    # fabrics: all drawn. Each patch of an arc is turned to lie across the arc, like the real ones
    green=big2(lay('dkgreen',(U,U)));dark=big2(lay('brownblack',(U,U)))
    hearts=Image.new('L',(L,L),0);d=ImageDraw.Draw(hearts)
    for sg in(-1,1):                                   # her heart quilting on the cream
        for tc,sc,z,a in((.40,.335,.062,.5),(.56,.31,.05,-.45)):
            P=heart(1);P=[(x*math.cos(a*sg)-y*math.sin(a*sg),x*math.sin(a*sg)+y*math.cos(a*sg)) for x,y in P];P=[((tc+z*x)*L,(sg*sc+z*y+.5)*L) for x,y in P];d.line(P+P[:1],fill=255,width=2)
    hearts=np.asarray(hearts.filter(ImageFilter.GaussianBlur(.8)),float)[...,None]/255*.17
    base={}
    for kk in range(4):
        o=np.zeros((L,L,3))
        for sg,bgn in((-1,'cream'),(1,'ivory')):
            sd=side==(sg>0);bg=big2(lay(bgn,(U,U),(kk*131,kk*77+sg*50)))*(1-hearts);q=((lab==1)|(lab==3))&sd;o[q]=bg[q]
            f=green if sg>0 else dark;q=(lab==2)&sd;o[q]=f[q];f=dark if sg>0 else green;q=(lab==4)&sd;o[q]=f[q]
        base[kk]=o
    arc={};mean={}
    for name,key in(('red','r'),('plum','p'),('orange','o'),('teal','t'),('green','g')):
        x=np.zeros((L,L,3));mm=[]
        for i in range(8):
            fab=cloth(f'{key}{i}' if i<7 else 'white');uu=((u*8-i)*.105*U+97*i+13)%512;vv=((v*.13)*U+61*i+29)%512
            q=strip&(k8==i);x[q]=sample(np.pad(fab,((0,2),(0,2),(0,0)),mode='wrap'),uu[q],vv[q]);mm.append(fab.mean((0,1)))
        arc[name]=x;mean[name]=np.array(mm)
    # ---- which arc goes where ----
    wide,k,mg=build(Q[8],1500,.06);wide=np.asarray(wide.convert('RGB').filter(ImageFilter.GaussianBlur(4)),float)
    seen={(c,r,1) for r in(1,2,3) for c in range(5)}|{(2,4,1),(3,4,1),(4,4,1),(0,4,1),(2,5,1),(3,5,1),(1,5,1)}|{(c,r,0) for r in range(4) for c in range(1,5)}|{(2,4,0),(3,4,0),(4,4,0),(2,5,0),(3,5,0),(4,5,0),(5,0,0),(5,1,0),(5,2,0)}
    cu=(np.arange(8)+.5)/8;ct=.12+.76*cu;cs=(s_in(cu)+s_out(cu))/2;names=list(arc);why=[]
    def look(dk,d,left,sg):
        best=None
        for ds in(-.05,-.025,0,.025,.05,.08):
            p=np.array(dk)[None]+ct[:,None]*np.array(d)-(sg*(cs+ds))[:,None]*np.array(left);c=sample(wide,mg+k*p[:,0],mg+k*p[:,1]);c=c[1:6]
            for nm in names:
                r=mean[nm][1:6];g=c.mean()/r.mean();z=np.abs(c/g-r).mean()+18*abs(np.log(g/.75))
                if best is None or z<best[0]: best=(z,nm)
        return best
    N=round(6.7*L);sew=np.zeros((N,N),'uint8');out=np.full((N,N,3),(236,227,203),'uint8');P=.35;rng=np.random.default_rng(21);last=[]
    for hz in(1,0):
        for r in range(-1,8):
            for c in range(-1,8):
                n1=(c,r);n2=(c+1,r) if hz else (c,r+1);dk,st=(n1,n2) if sum(n1)%2 else (n2,n1);d=(st[0]-dk[0],st[1]-dk[1]);left=(d[1],-d[0]);pick=[]
                for sg in(-1,1):
                    z=look(dk,d,left,sg) if (c,r,hz) in seen else None
                    if z is None or z[0]>46:
                        warm=['red','plum','orange'];cool=['teal','green'];pool=cool if (sg==1 and pick[0] in warm and rng.random()<.62) or (sg<0 and rng.random()<.3) else warm
                        pool=[q for q in pool if q[:3] not in [x[:3] for x in last[-1:]+pick]] or pool;nm=pool[rng.integers(len(pool))]
                    else: nm=z[1]
                    pick.append(nm);last.append(nm);why.append((c,r,hz,sg,nm,None if z is None else round(z[0])))
                o=base[rng.integers(4)].copy()
                for sg,nm in zip((-1,1),pick): q=strip&(side==(sg>0));o[q]=arc[nm][q]
                o[lab==5]=(green if hz else dark)[lab==5];o[lab==6]=(dark if hz else green)[lab==6];o=(o*seam).clip(0,255).astype('uint8')
                j={(1,0):0,(0,1):-1,(-1,0):2,(0,-1):1}[d];o=np.rot90(o,j);M=np.rot90(wedge,j)
                x0=round(((c if hz else c-.5)+P)*L);y0=round(((r-.5 if hz else r)+P)*L);X0,Y0=max(0,x0),max(0,y0);X1,Y1=min(N,x0+L),min(N,y0+L)
                if X1<=X0 or Y1<=Y0: continue
                sl=(slice(Y0-y0,Y1-y0),slice(X0-x0,X1-x0));t=out[Y0:Y1,X0:X1];t[M[sl]]=o[sl][M[sl]];sew[Y0:Y1,X0:X1][M[sl]]=np.rot90(e>0,j)[sl][M[sl]]
    im=Image.fromarray(out).resize((round(6.7*U),)*2,Image.LANCZOS)
    return np.asarray(im,float),np.asarray(Image.fromarray(sew*255).resize(im.size,Image.BOX))>60
