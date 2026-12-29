"""Straightens each quilt photo into a flat picture.
Points are read off the photo in percent of its size. A thin-plate spline carries the cloth
from where it hangs in the photo to a flat rectangle measured in quilt blocks."""
import sys, os, json, numpy as np
from PIL import Image, ImageOps, ImageDraw
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def _k(a,b):
    d=((a[:,None]-b[None])**2).sum(-1); return .5*d*np.log(d+1e-12)
class TPS:
    def __init__(s,src,dst,reg=1e-4):
        s.src=np.asarray(src,float); dst=np.asarray(dst,float); n=len(s.src)
        s.mu=s.src.mean(0); s.sc=s.src.std(); p=(s.src-s.mu)/s.sc; s.p=p
        K=_k(p,p)+np.eye(n)*reg; P=np.c_[np.ones(n),p]
        A=np.zeros((n+3,n+3)); A[:n,:n]=K; A[:n,n:]=P; A[n:,:n]=P.T
        s.w=np.linalg.solve(A,np.r_[dst,np.zeros((3,2))])
    def __call__(s,q):
        q=(np.asarray(q,float)-s.mu)/s.sc
        return np.concatenate([_k(c,s.p)@s.w[:-3]+np.c_[np.ones(len(c)),c]@s.w[-3:] for c in np.array_split(q,max(1,len(q)//20000))])
def homog(src,dst):
    A=[]
    for (x,y),(u,v) in zip(src,dst): A+= [[x,y,1,0,0,0,-u*x,-u*y,-u],[0,0,0,x,y,1,-v*x,-v*y,-v]]
    return np.linalg.svd(np.array(A))[2][-1].reshape(3,3)
def ap(H,p):
    q=np.c_[p,np.ones(len(p))]@H.T; return q[:,:2]/q[:,2:]
class Warp:   # perspective first, then the soft cloth part
    def __init__(s,src,dst,reg=1e-4):
        src=np.asarray(src,float);dst=np.asarray(dst,float)
        s.m=src.mean(0);s.d=src.std();s.H=homog((src-s.m)/s.d,dst/50-1)
        s.t=TPS(src,dst-s.h(src),reg)
    def h(s,p): return (ap(s.H,(np.asarray(p,float)-s.m)/s.d)+1)*50
    def __call__(s,p): return s.h(p)+s.t(p)

def sample(a,x,y):
    H,W=a.shape[:2]
    def r(i,n): i=np.abs(i); return np.where(i>n-1,2*(n-1)-i,i).clip(0,n-1)
    x0=np.floor(x).astype(int);y0=np.floor(y).astype(int);fx=(x-x0)[...,None];fy=(y-y0)[...,None]
    g=lambda j,i:a[r(j,H),r(i,W)]
    return (g(y0,x0)*(1-fx)+g(y0,x0+1)*fx)*(1-fy)+(g(y0+1,x0)*(1-fx)+g(y0+1,x0+1)*fx)*fy

def build(q,long=1536,margin=0.0):
    """q: size [w,h] in blocks, pts [[u,v,x,y]..] in blocks / photo %, edges, fix stages."""
    W,H=q['size']; uv=[p[:2] for p in q['pts']]; xy=[p[2:] for p in q['pts']]
    im=ImageOps.exif_transpose(Image.open(os.path.join(ROOT,q['file']))).convert('RGB')
    asp=np.array([1,im.height/im.width])
    E=q.get('edges',{})
    L=[(dict(l=0,r=0,t=1,b=1)[k],dict(l=0,t=0,r=W,b=H)[k],v) for k,v in E.items()]+q.get('lines',[])   # (axis, value, points on that seam)
    if L:
        inv=Warp(np.array(xy)*asp,np.array(uv)*100/max(W,H))
        for ax,val,ps in L:
            g=inv(np.array(ps)*asp)*max(W,H)/100
            for t,p in zip(g,ps):
                t[ax]=val
                if -.02*W<=t[0]<=1.02*W and -.02*H<=t[1]<=1.02*H: uv.append(list(t));xy.append(p)
    f=Warp(np.array(uv,float),np.array(xy),q.get('reg',2e-4))
    k=long/max(W,H); w,h=round(W*k),round(H*k); m=round(margin*long)
    X,Y=np.meshgrid((np.arange(-m,w+m)+.5)/w*W,(np.arange(-m,h+m)+.5)/h*H)
    P=np.c_[X.ravel(),Y.ravel()]
    for st in reversed(q.get('fix',[])):   # later corrections: [want_u,want_v,seen_u,seen_v]
        st=np.array(st,float); P=P+TPS(st[:,:2],st[:,2:]-st[:,:2],1e-3)(P)
    G=f(P).reshape(X.shape+(2,))
    a=np.asarray(im,float)
    ss=max(1,round(im.width/ (w*1.6)))
    if ss>1: im2=im.resize((im.width//ss,im.height//ss),Image.LANCZOS);a=np.asarray(im2,float)
    out=sample(a,G[...,0]/100*a.shape[1]-.5,G[...,1]/100*a.shape[0]-.5)
    return Image.fromarray(out.clip(0,255).astype('uint8')),k,m

def check(q,path,long=1000):
    im,k,m=build(q,long,.035); d=ImageDraw.Draw(im,'RGBA'); W,H=q['size']; ox,oy=q.get('grid',[0,0])
    d.rectangle((m,m,im.width-m,im.height-m),outline=(255,255,0,255))
    i=ox
    while i<=W+1e-6: d.line((m+i*k,0,m+i*k,im.height),fill=(255,0,255,170));d.text((m+i*k+2,1),f'{i:.2f}'.rstrip('0').rstrip('.'),fill='yellow',font_size=16,stroke_width=2,stroke_fill='black');i+=1
    i=oy
    while i<=H+1e-6: d.line((0,m+i*k,im.width,m+i*k),fill=(255,0,255,170));d.text((1,m+i*k+2),f'{i:.2f}'.rstrip('0').rstrip('.'),fill='yellow',font_size=16,stroke_width=2,stroke_fill='black');i+=1
    im.save(path,quality=88)
