"""The crumple: how high the cloth stands everywhere. Patches puff up between seams and quilting lines, the stitches pull
small puckers into the cloth, and washing leaves soft dents. Gives a height map in inches."""
import numpy as np
from PIL import Image,ImageDraw
def blur(a,s,F={}):
    f=np.fft.fftfreq(a.shape[0])[:,None]**2+np.fft.rfftfreq(a.shape[1])[None]**2;return np.fft.irfft2(np.fft.rfft2(a)*np.exp(-2*(np.pi*s)**2*f),a.shape)
def loops():                                                         # the all-over quilting line, a seamless tile
    N=1024;R=np.random.default_rng(5);im=Image.new('L',(N,N),0);d=ImageDraw.Draw(im);P=[]
    for _ in range(9000):
        q=R.random(2)*N
        if all(min(abs(q[0]-x),N-abs(q[0]-x))**2+min(abs(q[1]-y),N-abs(q[1]-y))**2>118**2 for x,y in P): P.append(tuple(q))
    near=[sorted(range(len(P)),key=lambda j:min(abs(P[j][0]-x),N-abs(P[j][0]-x))**2+min(abs(P[j][1]-y),N-abs(P[j][1]-y))**2)[1:4] for x,y in P]
    for i,(x,y) in enumerate(P):                                     # loops, each joined to its neighbours
        a0=R.random()*6.28;r=R.uniform(30,44);t=np.linspace(0,1,60);S=[[(x+r*(1+.25*np.sin(2*np.pi*u*2+a0))*np.cos(a0+u*6.6),y+r*(1+.25*np.cos(2*np.pi*u*3+a0))*np.sin(a0+u*6.6)) for u in t]]
        for j in near[i]:
            dx=(P[j][0]-x+N/2)%N-N/2;dy=(P[j][1]-y+N/2)%N-N/2;m=R.uniform(-.35,.35);u=np.linspace(0,1,24);w=np.sin(u*np.pi*2)*m
            if j>i or i not in near[j]: S.append([(x+dx*(.27+.46*k)-dy*z,y+dy*(.27+.46*k)+dx*z) for k,z in zip(u,w)])
        for s in S:
            for ox in(-N,0,N):
                for oy in(-N,0,N): d.line([(a+ox,b+oy) for a,b in s],fill=255,width=4,joint='curve')
    return np.asarray(im,float)/255
def groove(l,s):                                                     # 1 on a line, falling away over s pixels
    b=blur(l,s);return np.clip(b/max(np.percentile(b[l>.5],55),1e-6),0,1.25)
def height(seam,quilt,p,seed):                                       # p = pixels per inch; seam may be None
    R=np.random.default_rng(seed);h,w=quilt.shape;H=np.zeros((h,w));L=quilt*.8
    for s,k in((.10,.035),(.28,.06),(.7,.075)): H-=k*groove(quilt,s*p)
    if seam is not None:
        L=np.maximum(L,seam)
        for s,k in((.09,.045),(.26,.065),(.6,.05)): H-=k*groove(seam,s*p)
    g=blur(L,.5*p);gy,gx=np.gradient(g);m=np.hypot(gx,gy)+1e-9;gx/=m;gy/=m                    # puckers run away from the stitches
    n=blur(R.normal(0,1,(h,w)),.11*p);n/=n.std();acc=n.copy();yy,xx=np.mgrid[:h,:w].astype('float32');st=.085*p
    for sg in(-1,1):
        y,x=yy.copy(),xx.copy()
        for _ in range(8): i,j=y.round().astype(int)%h,x.round().astype(int)%w;y+=sg*st*gy[i,j];x+=sg*st*gx[i,j];acc+=n[y.round().astype(int)%h,x.round().astype(int)%w]
    acc=blur(acc,.05*p);acc-=blur(acc,.45*p);acc/=acc.std();near=groove(L,.42*p);H+=.026*np.clip(acc,-2.4,2.4)*(.3+.75*np.clip(near,0,1))
    for s,k in((.8,.03),(2.2,.075)):                                 # soft wash wrinkles
        z=blur(R.normal(0,1,(h,w)),s*p);z/=z.std();H+=k*(1-1.6*np.abs(z))*.6
    return H
def normals(H,p,k=1.):                                               # as a picture the viewer can light
    gy,gx=np.gradient(H*p);x,y=-gx*k,gy*k;l=1/np.sqrt(x*x+y*y+1);return Image.fromarray(np.stack([(v*l*.5+.5)*255 for v in(x,y,np.ones_like(x))],-1).round().clip(0,255).astype('uint8'))
def tone(H,p):                                                       # creases a touch darker, tops a touch lighter
    c=blur(H,.55*p)-H;return 1-.09*np.clip(c/.11,0,1)+.03*np.clip(-c/.11,0,1)
