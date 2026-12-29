"""Turns the finished pictures into the small web files in docs/img, plus the list of quilts."""
import json,os,numpy as np
from PIL import Image,ImageDraw,ImageFilter
from flatten import ROOT
O=ROOT+'/docs/img/'
# order on the page: (number, name, binding colour or None for a cloth binding, repeat length of the binding cloth)
LIST=[(8,'Wedding Ring',[22,24,26]),(12,'Rose Garden',[74,34,80]),(4,'Rose Patchwork',None),(6,'Snail Trail Stars',None),(10,'Little Cowboy',[24,24,28]),(1,'Red and Aqua Stars',[244,196,186]),
 (15,'Fruit Stand',[66,20,56]),(2,'Blue and Green Diamonds',[196,218,232]),(11,'Christmas Trees',[24,84,52]),(13,'Cowboy Boot',None),(7,'Navy and Gold Stars',[30,28,72]),(5,'Autumn Blocks',[236,228,206]),
 (9,'Raspberry',[250,204,216]),(3,'Blue and Orange Stars',[92,136,214]),(0,'Black and White Steps',None),(14,'Hearts',[112,34,92])]
# longest side in inches. JUDGED FROM THE PHOTOS (bed, couch, fence, people), not measured: put real ones here when known
INCH={8:98,12:80,4:104,6:76,10:60,1:78,15:60,2:76,11:94,13:80,7:100,5:78,9:82,3:80,0:75,14:70}
def stitches():   # the all-over quilting line and the puff between the lines
    N=1024;R=np.random.default_rng(5);im=Image.new('L',(N,N),0);d=ImageDraw.Draw(im);P=[]
    for _ in range(9000):
        q=R.random(2)*N
        if all(min(abs(q[0]-x),N-abs(q[0]-x))**2+min(abs(q[1]-y),N-abs(q[1]-y))**2>118**2 for x,y in P): P.append(tuple(q))
    for i,(x,y) in enumerate(P):   # loops, joined to the next nearest loop
        a0=R.random()*6.28;r=R.uniform(30,44);t=np.linspace(0,1,60);L=[(x+r*(1+.25*np.sin(2*np.pi*u*2+a0))*np.cos(a0+u*6.6),y+r*(1+.25*np.cos(2*np.pi*u*3+a0))*np.sin(a0+u*6.6)) for u in t]
        near=sorted(range(len(P)),key=lambda j:min(abs(P[j][0]-x),N-abs(P[j][0]-x))**2+min(abs(P[j][1]-y),N-abs(P[j][1]-y))**2)[1:4]
        segs=[L]
        for j in near:
            dx=(P[j][0]-x+N/2)%N-N/2;dy=(P[j][1]-y+N/2)%N-N/2;m=R.uniform(-.35,.35);u=np.linspace(0,1,24);w=np.sin(u*np.pi*2)*m
            if j>i or i not in sorted(range(len(P)),key=lambda q:min(abs(P[q][0]-P[j][0]),N-abs(P[q][0]-P[j][0]))**2+min(abs(P[q][1]-P[j][1]),N-abs(P[q][1]-P[j][1]))**2)[1:4]: segs.append([(x+dx*(.27+.46*k)-dy*z,y+dy*(.27+.46*k)+dx*z) for k,z in zip(u,w)])
        for s in segs:
            for ox in(-N,0,N):
                for oy in(-N,0,N): d.line([(a+ox,b+oy) for a,b in s],fill=255,width=4,joint='curve')
    a=np.asarray(im,float)/255;h=np.zeros((N,N));F=np.fft.fft2(a);f=np.fft.fftfreq(N);g=lambda s:np.fft.ifft2(F*np.exp(-2*(np.pi*s)**2*(f[:,None]**2+f[None]**2))).real
    for s,w in((3,1.0),(8,2.4),(18,3.2)): h+=w*g(s)
    h=1-np.clip(h/np.percentile(h,99.5),0,1)**.7;return (h*255).astype('uint8'),a
if __name__=='__main__':
    h,line=stitches();Image.fromarray(h).resize((512,512),Image.LANCZOS).save(O+'puff.jpg',quality=88)
    out=[]
    for n,name,col in LIST:
        im=Image.open(f'{ROOT}/build/flat{n:02d}.png').convert('RGB');im.save(O+f'q{n:02d}.jpg',quality=85,optimize=True,progressive=True,subsampling=0)
        w,ht=im.size;c=im if n!=8 else im.crop((80,80,w-80,ht-80));s=min(c.size);t=c.crop(((c.width-s)//2,(c.height-s)//2,(c.width+s)//2,(c.height+s)//2)).resize((144,144),Image.LANCZOS);t.save(O+f't{n:02d}.jpg',quality=80)
        b=Image.open(f'{ROOT}/build/back{n:02d}.png').convert('RGB')
        a=np.asarray(b,float);l=line[...,None]*.8;dark=a.mean()<120;thread=a.mean((0,1))*(.35 if dark else .8)+(150 if dark else 0);a=a*(.86+.14*(h[...,None]/255));a=a*(1-l*.36)+thread*l*.36   # stitching shows on the back
        Image.fromarray(a.clip(0,255).astype('uint8')).save(O+f'b{n:02d}.jpg',quality=82,optimize=True)
        e={'id':f'{n:02d}','name':name,'w':w,'h':ht,'inch':INCH[n]}
        if n==8: e['w']=e['h']=6;e['rings']=6
        if col: e['bind']='#%02x%02x%02x'%tuple(col)
        elif n==6:
            Y,B=(240,226,140),(172,206,238);e['strip']='e06.jpg';e['once']=1;S=np.zeros((16,2048,3));W,H=w,ht;per=2*(W+H);x=np.arange(2048)/2048*per
            q=lambda a,b,c:S.__setitem__((slice(None),(x>=a)&(x<b)),c)
            q(0,.38*W,Y);q(.38*W,W+.15*H,B);q(W+.15*H,W+.78*H,Y);q(W+.78*H,W+H+.53*W,B);q(W+H+.53*W,2*W+H+.03*H,Y);q(2*W+H+.03*H,2*W+H+.63*H,B);q(2*W+H+.63*H,per+1,Y);Image.fromarray(S.astype('uint8')).save(O+'e06.jpg',quality=92,subsampling=0)
        else:
            s=Image.open(f'{ROOT}/build/bind{n:02d}.png').convert('RGB');e['strip']=f'e{n:02d}.jpg'
            e['each'],s={0:(.36,s.crop((0,0,192,32))),4:(.16,s.crop((0,0,150,38))),13:(2.0,s)}[n];s.save(O+e['strip'],quality=90,subsampling=0)
        out.append(e)
    open(ROOT+'/docs/quilts.js','w').write('export default '+json.dumps(out,indent=1)+';\n')
    print(len(out),sum(os.path.getsize(O+f) for f in os.listdir(O))//1024,'KB')
