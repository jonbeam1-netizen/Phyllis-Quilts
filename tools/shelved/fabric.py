"""Binding cloth. Takes a small piece of one fabric out of a quilt and grows it into a
repeating cloth by overlapping pieces of itself along the least visible cut."""
import os,sys,json,numpy as np
from multiprocessing import Pool
from PIL import Image,ImageOps
from quilts import Q,F
from flatten import ROOT,build
# only two bindings still come from the photos; the backs are drawn in prints.py
BIND={4:('photo',19.6,86.6,23.8,90.4,.7),13:('strip',10.9,7.2,91.4,9.77,.8,2.4)}
def piece(n,d):
    im=ImageOps.exif_transpose(Image.open(f"{ROOT}/{F[n]}")).convert('RGB') if d[0] in('photo','strip') else Image.open(f'{ROOT}/build/flat{n:02d}.png') if d[0]=='flat' else build(Q['7a'],1100)[0]
    w,h=im.size
    if d[0]=='strip':
        x0,y0,x1,y1,t,z=d[1:];t=t/100*h;p=[(x0/100*w,y0/100*h),(x0/100*w,y0/100*h+t),(x1/100*w,y1/100*h+t),(x1/100*w,y1/100*h)]
        return im.transform((round((x1-x0)/100*w*z),round(t*z)),Image.QUAD,sum(p,()),Image.BICUBIC)
    f=1/100 if d[0]=='photo' else 1;c=im.crop([round(v*f*s) for v,s in zip(d[1:5],(w,h,w,h))]);z=d[5];return c.resize((round(c.width*z),round(c.height*z)),Image.LANCZOS)
def cut(e):   # cheapest path down an overlap
    c=e.copy()
    for i in range(1,len(c)): p=np.pad(c[i-1],1,constant_values=1e18);c[i]+=np.minimum(np.minimum(p[:-2],p[1:-1]),p[2:])
    j=c[-1].argmin();m=np.zeros(e.shape,bool)
    for i in range(len(c)-1,-1,-1):
        m[i,j:]=1
        if i: lo=max(0,j-1);j=lo+c[i-1,lo:j+2].argmin()
    return m
def grow(im,size,seed=0):
    s=np.asarray(im,float);L=s.mean(2);mu=L.mean()   # even out light first
    gy=np.polyfit(np.arange(len(L)),L.mean(1),1);gx=np.polyfit(np.arange(L.shape[1]),L.mean(0),1)
    s=s*(mu/(np.polyval(gy,np.arange(len(L)))[:,None]+np.polyval(gx,np.arange(L.shape[1]))[None]-mu))[...,None]
    s=np.concatenate([s]);h,w=s.shape[:2];B=max(10,min(int(min(h,w)*.72),72));O=max(3,B//4);st=B-O;n=int(np.ceil(size/st));N=n*st;R=np.random.default_rng(seed)
    out=np.zeros((N+O,N+O,3));ys,xs=np.mgrid[0:h-B+1,0:w-B+1];ys=ys.ravel();xs=xs.ravel()
    if len(ys)>500: k=R.choice(len(ys),500,False);ys,xs=ys[k],xs[k]
    P=np.stack([s[y:y+B,x:x+B] for y,x in zip(ys,xs)])
    for i in range(n):
        for j in range(n):
            y,x=i*st,j*st;T=out[y:y+B,x:x+B];e=np.zeros(len(P));m=np.ones((B,B),bool)
            sides=[]
            if j: sides.append('l')
            if i: sides.append('t')
            if j==n-1: T[:,-O:]=out[y:y+B,:O];sides.append('r')
            if i==n-1: T[-O:]=out[:O,x:x+B];sides.append('b')
            for q in sides:
                a,b={'l':(P[:,:,:O],T[:,:O]),'t':(P[:,:O],T[:O]),'r':(P[:,:,-O:],T[:,-O:]),'b':(P[:,-O:],T[-O:])}[q];e+=((a-b)**2).sum((1,2,3))
            c=P[R.choice(np.argsort(e)[:4])] if sides else P[R.integers(len(P))]
            for q in sides:
                D=((c-T)**2).sum(2)
                if q=='l': m[:,:O]&=cut(D[:,:O])
                if q=='t': m[:O]&=cut(D[:O].T).T
                if q=='r': m[:,-O:]&=cut(D[:,-O:][:,::-1])[:,::-1]
                if q=='b': m[-O:]&=cut(D[-O:][::-1].T).T[::-1]
            T[m]=c[m]
    out[:O,:]=out[N:N+O,:];out[:,:O]=out[:,N:N+O]
    return Image.fromarray(out[:N,:N].clip(0,255).astype('uint8'))
for n,d in BIND.items():
    c=piece(n,d);c=c if d[0]=='strip' else grow(c,128,n);c.save(f'{ROOT}/build/bind{n:02d}.png');print(n,c.size)
