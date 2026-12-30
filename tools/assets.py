"""Turns the finished pictures into the small web files in docs/img, plus the list of quilts."""
import json,os,sys,more,numpy as np
from multiprocessing import Pool
from PIL import Image,ImageDraw,ImageFilter
from flatten import ROOT
from relief import loops,height,normals,tone
from fabrics import cloth
O=ROOT+'/docs/img/'
# order on the page: (number, name, binding colour or None for a cloth binding, repeat length of the binding cloth)
LIST=[(8,'Wedding Ring',[22,24,26]),(12,'Rose Garden',[74,34,80]),(4,'Rose Patchwork',None),(6,'Snail Trail Stars',None),(10,'Little Cowboy',[24,24,28]),(1,'Red and Aqua Stars',[244,196,186]),
 (15,'Fruit Stand',[66,20,56]),(2,'Blue and Green Diamonds',[196,218,232]),(11,'Christmas Trees',[24,84,52]),(13,'Cowboy Boot',None),(7,'Navy and Gold Stars',None),(5,'Autumn Blocks',[236,228,206]),
 (9,'Raspberry',[250,204,216]),(3,'Blue and Orange Stars',[92,136,214]),(0,'Black and White Steps',None),(14,'Hearts',[112,34,92])]
# longest side in inches, judged by eye; Jon decides. Measuring against the 6 foot fence gave sizes that Jon found far too small.
# Put real ones here when known. From Phyllis: 8 is 100 x 100 (101 here, the scallops draw in a little), 16 is 80 x 80, 17 at least 80 x 80, 0 around 50 x 60, 18 around 70 x 90 (queen), 1 is 80 x 80, 4 is 70 x 90, 12 and 22 are 60 x 70, 9 is about 50 x 60, 7 is 60 x 70, 3 is 80 x 80, 2 is 60 x 70, 6, 26, 5, 13 and 21 are about 50 x 60, 10 and 15 are 50 x 50, 14 and 20 (she thinks) are 50 x 70, 25 is 105 x 105
INCH={8:101,12:70,4:90,6:64,10:50,1:80,15:50,2:70,11:102,13:60,7:76,5:59,9:62,3:80,0:61,14:70}
NEW=more.info();LIST+=[(n,q['name'],q.get('bind')) for n,q in NEW.items()];INCH.update({n:q['inch'] for n,q in NEW.items()})
# order on the page (Jon): her first two quilts, then the same colours and styles together with the bigger quilts first, Christmas last
ORDER=[17,16, 8,18,0, 4,1,12,22,9, 3,7,2,6,26, 5,13,10, 14,20,21,15, 25,11,23,19]   # first two; black; pink, red and roses; blue; autumn and western; brights; Christmas
LIST.sort(key=lambda l:ORDER.index(l[0]) if l[0] in ORDER else 99)
def front(n):
    im=Image.open(f'{ROOT}/build/flat{n:02d}.png').convert('RGB');w,ht=im.size;f=1024/max(w,ht);size=(round(w*f),round(ht*f));p=1024/INCH[n]
    sm=np.asarray(Image.open(f'{ROOT}/build/seam{n:02d}.png').resize(size,Image.BOX),float)/255;sm=np.clip(sm*2.2,0,1)
    t=loops();m=round(31*p);t=np.asarray(Image.fromarray((t*255).astype('uint8')).resize((m,m),Image.LANCZOS),float)/255;o=n*97;q=t[(np.arange(size[1])+o)%m][:,(np.arange(size[0])+o*3)%m]
    H=height(sm,np.clip(q*1.3,0,1),p,n+1);normals(H,p).save(O+f'n{n:02d}.jpg',quality=88,subsampling=0,optimize=True)
    k=np.asarray(Image.fromarray(tone(H,p).astype('float32'),'F').resize((w,ht),Image.BICUBIC));a=np.asarray(im,float)*k[...,None]
    M=round(31*p*w/size[0]);l=np.asarray(Image.fromarray((loops()*255).astype('uint8')).resize((M,M),Image.LANCZOS),float)/255;z=w/size[0];l=l[(np.arange(ht)+round(o*z))%M][:,(np.arange(w)+round(o*3*z))%M][...,None]   # the quilting thread
    g=a.mean(2,keepdims=True);a=a*(1-.09*l)+np.where(g<105,g+75,g*.66)*.09*l
    Image.fromarray(a.clip(0,255).astype('uint8')).save(O+f'q{n:02d}.jpg',quality=84,optimize=True,progressive=True,subsampling=0);return n
if __name__=='__main__':
    some=[int(x) for x in sys.argv[1:]]                                  # with numbers: only those quilts get new pictures
    with Pool(4) as P: P.map(front,some or [l[0] for l in LIST])
    t=np.asarray(Image.fromarray((loops()*255).astype('uint8')).resize((512,512),Image.LANCZOS),float)/255;line=np.tile(np.clip(t*1.3,0,1),(2,2));H=height(None,line,1024/52.5,99);normals(H,1024/52.5).save(O+'nb.jpg',quality=88,subsampling=0);h=tone(H,1024/52.5)
    out=[]
    for n,name,col in LIST:
        im=Image.open(f'{ROOT}/build/flat{n:02d}.png').convert('RGB')
        w,ht=im.size
        if not some or n in some:
            c=im if n!=8 else im.crop((80,80,w-80,ht-80));s=min(c.size);t=c.crop(((c.width-s)//2,(c.height-s)//2,(c.width+s)//2,(c.height+s)//2)).resize((144,144),Image.LANCZOS);t.save(O+f't{n:02d}.jpg',quality=80)
            b=Image.open(f'{ROOT}/build/back{n:02d}.png').convert('RGB')
            a=np.asarray(b,float);l=line[...,None]*.8;dark=a.mean()<120;thread=a.mean((0,1))*(.35 if dark else .8)+(150 if dark else 0);a=a*h[...,None];a=a*(1-l*.36)+thread*l*.36   # stitching shows on the back
            Image.fromarray(a.clip(0,255).astype('uint8')).save(O+f'b{n:02d}.jpg',quality=82,optimize=True)
        e={'id':f'{n:02d}','name':name,'w':w,'h':ht,'inch':INCH[n]}
        if n==8: e['w']=e['h']=6;e['rings']=6
        if col: e['bind']='#%02x%02x%02x'%tuple(col)
        elif n==6:
            Y,B=(240,226,140),(172,206,238);e['strip']='e06.jpg';e['once']=1;S=np.zeros((16,2048,3));W,H=w,ht;per=2*(W+H);x=np.arange(2048)/2048*per
            q=lambda a,b,c:S.__setitem__((slice(None),(x>=a)&(x<b)),c)
            q(0,.38*W,Y);q(.38*W,W+.15*H,B);q(W+.15*H,W+.78*H,Y);q(W+.78*H,W+H+.53*W,B);q(W+H+.53*W,2*W+H+.03*H,Y);q(2*W+H+.03*H,2*W+H+.63*H,B);q(2*W+H+.63*H,per+1,Y);Image.fromarray(S.astype('uint8')).save(O+'e06.jpg',quality=92,subsampling=0)
        elif n in NEW: e['strip']=f'e{n:02d}.jpg';e['each'],s=NEW[n]['strip']();s.convert('RGB').save(O+e['strip'],quality=90,subsampling=0)
        else:
            e['strip']=f'e{n:02d}.jpg';e['each'],s={0:lambda:(.36,Image.open(f'{ROOT}/build/bind00.png').convert('RGB').crop((0,0,192,32))),7:lambda:(.335,Image.fromarray(cloth('gold').astype('uint8')).crop((0,100,512,138))),4:lambda:(.53,Image.fromarray(cloth('F').astype('uint8')).crop((0,100,512,138))),13:lambda:(.41,Image.fromarray(cloth('vN').astype('uint8')).crop((0,60,512,112)))}[n]();s.save(O+e['strip'],quality=90,subsampling=0)
        out.append(e)
    open(ROOT+'/docs/quilts.js','w').write('export default '+json.dumps(out,indent=1)+';\n')
    print(len(out),sum(os.path.getsize(O+f) for f in os.listdir(O))//1024,'KB')
