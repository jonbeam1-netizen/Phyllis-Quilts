"""Takes sun-and-shade out of a photo of a quilt made of plain fabrics: works out which fabric each
spot is, sees how much lighter or darker (and bluer) it is than that fabric should be, smooths that
into a map of the light, and divides the light out."""
import numpy as np
from PIL import Image
def blur(a,s):
    p=int(3*s)+1;q=np.pad(a,p,mode='reflect');fy=np.fft.fftfreq(q.shape[0]);fx=np.fft.rfftfreq(q.shape[1])
    return np.fft.irfft2(np.fft.rfft2(q)*np.exp(-2*(np.pi*s)**2*(fy[:,None]**2+fx[None]**2)),q.shape)[p:-p,p:-p]
def relight(a,refs,bad=None,N=768,sig=(60,40,26,16,11,9),soft=.7):
    """refs: {fabric:[(x,y)...]} sunlit sample spots, 0-1000. bad: mask of spots that are not quilt."""
    H,W=a.shape[:2];s=np.asarray(Image.fromarray(a.clip(0,255).astype('uint8')).resize((N,N),Image.BOX),float)
    lin=lambda v:np.log((v.clip(0,255)/255)**2.2+.004);S=lin(s);C=np.array([np.median([np.median(S[int(y*N/1000)-3:int(y*N/1000)+4,int(x*N/1000)-3:int(x*N/1000)+4],(0,1)) for x,y in p],0) for p in refs.values()])
    ok=np.ones((N,N)) if bad is None else 1-np.asarray(Image.fromarray(bad.astype('uint8')*255).resize((N,N)))/255.
    E=np.zeros_like(S);M=np.array([[1/3,1/3,1/3],[1,-1,0],[.5,.5,-1]]).T
    for i,g in enumerate(sig):
        D=S-E;d=((D[:,:,None]-C[None,None])@M);w=np.array([.55 if i<2 else 1.,1.5,1.2]);q=(d*w)**2;q=q.sum(3);k=q.argmin(2);e=S-C[k]
        dark=C[k].mean(2)<-4.2                           # black tells little about the light
        c=np.exp(-q.min(2)/.35)*ok*np.where(dark,.12,1)+1e-5;n=blur(c,g)
        E=np.stack([blur(e[...,j]*c,g)/n for j in range(3)],2).clip(-2.2,1.2)
        l=E.mean(2);t=((E[...,2]-E[...,0])/2).clip(-.45,.45);E=np.stack([l-t,l,l+t],2)   # light only goes warmer or bluer, never greener
    up=lambda x:np.stack([np.asarray(Image.fromarray(x[...,j].astype('float32'),'F').resize((W,H),Image.BICUBIC)) for j in range(3)],2)
    F=lin(a)-up(E);kk=np.asarray(Image.fromarray(k.astype('uint8')).resize((W,H),Image.NEAREST))   # calm the leftover glare and creases
    base=C[kk];dl=(F-base).mean(2);near=np.exp(-((((F-base)@M)*[.45,1.3,1.1])**2).sum(2)/.5)
    pale=(C.mean(1)>-1.6)[kk];keep=np.where(pale,.38,.72);near=blur(near,2.5);F=F-(dl*(1-keep)*near)[...,None]
    o=((np.exp(F)-.004).clip(0,None))**(1/2.2)*255
    return o,k,E
