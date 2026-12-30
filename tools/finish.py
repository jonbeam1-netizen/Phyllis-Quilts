"""Draws the flat front of each quilt into build/flatNN.png and the map of its seams into build/seamNN.png."""
import sys,os,numpy as np
from multiprocessing import Pool
from PIL import Image
from flatten import ROOT
LONG=2048
WHERE={0:'tops.steps',1:'pieced.aqua',2:'tops.diamonds',3:'tops.orange',4:'pieced.rose',5:'tops.autumn',6:'tops.snail',7:'pieced.navy',8:'ring.make',9:'tops.raspberry',10:'pieced.cowboy',11:'pieced.trees',12:'tops.garden',13:'tops.boot',14:'tops.hearts',15:'tops.fruit'}
def make(n):
    import importlib,pieced
    if n in WHERE: m,f=WHERE[n].split('.');a=getattr(importlib.import_module(m),f)()
    else: import more;a=more.info()[n]['make']()
    if n==8: a,e=a
    else:
        e=pieced.SEAMS;p=(a.shape[0]-e.shape[0])//2,(a.shape[1]-e.shape[1])//2;e=np.pad(e,((p[0],a.shape[0]-e.shape[0]-p[0]),(p[1],a.shape[1]-e.shape[1]-p[1])))
    if n==12: a,e=np.rot90(a),np.rot90(e)                                # Rose Garden hangs upright (Jon); her photo shows it sideways
    im=Image.fromarray(a.clip(0,255).astype('uint8'));s=LONG/max(im.size);size=(round(im.width*s),round(im.height*s)) if s<1 else im.size
    im.resize(size,Image.LANCZOS).save(f'{ROOT}/build/flat{n:02d}.png');Image.fromarray((e*255).astype('uint8')).save(f'{ROOT}/build/seam{n:02d}.png');return n,size
if __name__=='__main__':
    os.makedirs(ROOT+'/build',exist_ok=True)
    with Pool(5) as p:
        for r in p.imap_unordered(make,[int(x) for x in sys.argv[1:]] or [*WHERE,*__import__('more').info()]): print(r,flush=True)
