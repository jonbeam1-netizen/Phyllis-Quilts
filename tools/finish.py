"""Makes the final flat picture of each quilt: evens the light, repairs what the photo hides
(only ever with the same quilt's own photographed fabric), and trims to the edge."""
import sys,os,json,numpy as np
from multiprocessing import Pool
from PIL import Image,ImageFilter
from quilts import Q
from flatten import build,ROOT
LONG=2048
COW=dict(white=[(500,330),(330,520),(560,350),(500,690)],blue=[(555,225),(340,665),(695,385)],navy=[(610,285),(160,280),(300,600)],red=[(640,310),(550,130),(340,745)],
 gold=[(565,265),(420,710),(260,370),(180,740)],green=[(650,340),(130,440),(130,130)],olive=[(265,165),(265,430),(240,650)],sage=[(245,580),(245,830)],black=[(82,400),(460,900)],
 hat=[(450,430)],maroon=[(355,235),(530,770)],brown=[(600,440)],vest=[(470,495)],cactus=[(610,595)])   # sunlit spots of each fabric in the Little Cowboy photo
def arr(q,long=LONG,m=0): im,k,mm=build(q,long,m); return np.asarray(im,float),k,mm
def even(a,s=.5,r=.16):
    L=a.mean(2);im=Image.fromarray(L.astype('float32'),'F');h,w=L.shape;f=64/max(h,w)
    p=np.pad(np.asarray(im.resize((max(8,int(w*f)),max(8,int(h*f))),Image.BOX)),32,mode='reflect')
    x=np.arange(-40,41);g=np.exp(-(x/(64*r))**2/2);g/=g.sum()
    p=np.apply_along_axis(lambda v:np.convolve(v,g,'same'),0,p);p=np.apply_along_axis(lambda v:np.convolve(v,g,'same'),1,p)[32:-32,32:-32]
    B=np.asarray(Image.fromarray(p.astype('float32'),'F').resize((w,h),Image.BICUBIC))
    return a*((B.mean()/B)**s)[...,None]
def unfold(a,s=28,m=.9):   # takes out the shadows of folds, keeps the small quilting shadows
    a=a.clip(0,255);L=np.log(a@[.3,.59,.11]+12);h,w=L.shape;p=3*s;q=np.pad(L,p,mode='reflect');fy=np.fft.fftfreq(q.shape[0]);fx=np.fft.rfftfreq(q.shape[1])
    d=np.fft.irfft2(np.fft.rfft2(q)*np.exp(-2*(np.pi*s)**2*(fy[:,None]**2+fx[None]**2)),q.shape)[p:p+h,p:p+w]
    return (a+12)*np.exp(m*(np.median(d)-d))[...,None]-12
def levels(a,lo=1,hi=99,to=(12,244),mix=1,sat=1):
    l,h=np.percentile(a.mean(2),[lo,hi]);b=(a-l)/(h-l)*(to[1]-to[0])+to[0];a=a*(1-mix)+b*mix
    m=a.mean(2,keepdims=True);return m+(a-m)*sat
def rs(a,w,h): return np.asarray(Image.fromarray(a.clip(0,255).astype('uint8')).resize((max(1,round(w)),max(1,round(h))),Image.LANCZOS),float)
def run(strip,n):   # lengthen a strip by folding it back and forth
    o=[strip,strip[:,::-1]];c=np.concatenate(o*(n//(2*strip.shape[1])+1),1);return c[:,:n]
def frame(a,strip,t,r,b,l):
    """strip: inside edge at the top. Sews it round all four sides with mitred corners."""
    h,w=a.shape[:2];y,x=np.mgrid[:h,:w].astype(float);d=np.stack([y/t,(w-1-x)/r,(h-1-y)/b,x/l]);side=d.argmin(0);hit=d.min(0)<1
    T=run(rs(strip,strip.shape[1],t),w)[::-1];B=run(rs(strip,strip.shape[1],b),w);L=np.rot90(run(rs(strip,strip.shape[1],l),h),-1);R=np.rot90(run(rs(strip,strip.shape[1],r),h),1)
    F=np.zeros((4,)+a.shape);F[0,:T.shape[0]]=T;F[2,-B.shape[0]:]=B;F[3,:,:L.shape[1]]=L;F[1,:,-R.shape[1]:]=R
    o=a.copy()
    for i in range(4): m=hit&(side==i);o[m]=F[i][m]
    return o
def put(a,src,x,y): h,w=src.shape[:2];a[y:y+h,x:x+w]=src[:a.shape[0]-y,:a.shape[1]-x]
def make(n):
    q=Q.get(n,Q['7a']);W,H=q['size']
    if n in (0,1,2,3,6,12):
        a,k,_=arr(q);a=even(a,*{0:(.6,.16),1:(.55,.1),3:(.75,.09)}.get(n,(.5,.16)))
        a=levels(a,mix={1:.55,3:.35}.get(n,.75),sat=1.0);i={1:8,2:5}.get(n,6);a=a[i:-i,(16 if n==12 else i):-(18 if n==3 else i)]
        if n==3: a[-130:,-200:]=a[-130:,:200][:,::-1]
        if n in(1,3): a=unfold(a)
    elif n==4:
        import pieced;a=pieced.rose()
    elif n==5:
        a,k,_=arr(q);a=even(a,.4);c=lambda v:int(v*k)
        gold=a[c(6.82):c(7.03),c(.9):c(5.0)].copy();red=a[c(.385):c(.455),c(.95):c(2.5)][::-1].copy()
        a=frame(a,red,*[c(.53)]*4);a=frame(a,gold,*[c(.41)]*4);a=levels(a,mix=.7)
    elif n==9:
        a,k,_=arr(q);r=int(1.1*k);a=even(a[r:],.85,.07);a=np.concatenate([a[-r:][::-1],a]);a=levels(a,mix=.3,sat=.95);a=a[5:-5,8:-8]
    elif n==10:
        import shade;a,k,_=arr(q);y,x=np.mgrid[:a.shape[0],:a.shape[1]]*1000/a.shape[0];bad=(x<150)&(y<90)|(x<78)&(y<180)
        a=shade.relight(a,COW,bad)[0];c=lambda v:int(v*a.shape[0]/1000);f=a[:,::-1].copy()   # top-left corner is folded away in the photo: use the top-right one
        t=rs(f[c(78):c(173),:c(104)],c(95),c(180)-c(80));a[c(80):c(180),:c(95)]=t;t=rs(f[:c(103),:c(155)],c(150),c(105));a[:c(105),:c(150)]=t
        a=levels(a,mix=.6);a=a[9:-9,9:-9]
    elif n==13:
        a,k,_=arr(q);a=even(a,.4);c=lambda v:int(v*k)
        bl=a[c(7.54):c(8.48),c(.49):c(1.42)];br=a[c(7.54):c(8.48),c(5.81):c(6.7)]
        put(a,rs(bl[::-1],bl.shape[1],c(1.0)),c(.49),c(.44));put(a,rs(br[::-1],br.shape[1],c(1.0)),c(5.81),c(.44))
        a=frame(a,a[c(.06):c(.36),c(1.7):c(5.5)][::-1],c(.44),c(.5),c(.53),c(.49));a=levels(a,mix=.8)
    elif n==14:
        a,k,_=arr(q);c=lambda v:int(v*k);t=c(.125);m=a.shape[0]//2;a[:m,:t]=a[-m:,:t][::-1];a=even(a,.8);a=levels(a,1,97,(18,236),.9,1.08);a=a[6:-10,24:-9]
    elif n==11:
        import pieced;a=pieced.trees()
    elif n==7:
        import pieced;a=pieced.navy()
    elif n==8:
        import ring;a,_=ring.make()
    elif n==15:
        a,k,_=arr(q);c=lambda v:int(v*k);a=even(a,.35);g=a[c(.12):c(.62),c(.12):c(.62)].copy()
        pur=a[c(.1):c(.55),c(1.4):c(9.5)][::-1].copy();pur=(pur-pur.mean((0,1)))*.8+[82,30,72];org=a[c(3.5):c(9),c(.79):c(.9)].transpose(1,0,2)[::-1].copy();org=(org-org.mean((0,1)))*.2+[232,84,40]
        a=frame(a,org,*[c(.95)]*4);a=frame(a,pur,*[c(.74)]*4);t=c(.72);g=rs(g,t,t)
        a[:t,:t]=g;a[:t,-t:]=g[:,::-1];a[-t:,:t]=g[::-1];a[-t:,-t:]=g[::-1,::-1];a=levels(a,mix=.7)
    a=a.clip(0,255).astype('uint8');im=Image.fromarray(a)
    if max(im.size)>(LONG if n in(4,7,8,11) else 1536): s=(LONG if n in(4,7,8,11) else 1536)/max(im.size);im=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS)
    im=im if n in(4,7,8,11) else im.filter(ImageFilter.UnsharpMask(1.6,60,2));im.save(f'{ROOT}/build/flat{n:02d}.png');return n,im.size
if __name__=='__main__':
    os.makedirs(ROOT+'/build',exist_ok=True)
    with Pool(5) as p:
        for r in p.imap_unordered(make,[int(x) for x in sys.argv[1:]] or range(16)): print(r,flush=True)
