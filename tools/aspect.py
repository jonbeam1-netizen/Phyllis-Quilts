# how tall is a block compared with its width? worked out from the perspective of the photo
import numpy as np,sys
from quilts import Q; from flatten import homog; from PIL import Image,ImageOps
for n in (4,11,'7a',8,12,13,10,2,14,6,9):
    q=Q[n];im=Image.open(q['file']);im=ImageOps.exif_transpose(im);w,h=im.size;P=np.array(q['pts'],float);
    s=P[:,:2]-P[:,:2].mean(0);c=(P[:,2:]/100*[w,h]-[w/2,h/2])/h
    H=homog(s,c);a,b=H[:,0],H[:,1]
    f2=-(a[0]*b[0]+a[1]*b[1])/(a[2]*b[2])
    for f in ([f2**.5] if f2>0 else [])+[.75]:
        n1=lambda v:((v[0]**2+v[1]**2)/f**2+v[2]**2)**.5
        print(n,'focal',round(f,2),'height/width of one unit',round(n1(b)/n1(a),3))
