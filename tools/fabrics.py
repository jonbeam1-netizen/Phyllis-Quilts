"""Drawn quilting cottons, modelled on the prints in the quilts. cloth(name) gives a seamless square of colour; 20 px is about one inch."""
import math,functools,numpy as np
from PIL import Image,ImageDraw,ImageFilter
from prints import Cloth,N,K,spiral,star
TAU=2*math.pi;PX=512
def mk(seed,base,other=None,amt=.5,p=1.6): return Cloth(seed,base,other,amt,p)
def dots(c,col,r,gap):
    for x,y,_ in c.spots(gap,4000): c.dot(c.at(x,y),0,0,r,col)
def stripes(c,col,w,gap,wob=0):
    n=round(1024/gap)
    for i in range(n):
        y=(i+.5)*N/n;P=[(x,y+wob*K*math.sin(x/N*TAU*3+i*2.1)+wob*K*.6*math.sin(x/N*TAU*7+i*1.3)) for x in range(-8,N+9,24)]
        for oy in(-N,0,N): c.d.line([(a,b+oy) for a,b in P],fill=tuple(col),width=round(w*K),joint='curve')
def squares(c,col,q,gap):
    for x,y,_ in c.spots(gap,5000): r=c.R.normal(0,.12);w=q*c.R.uniform(.8,1.15);c.poly(c.at(x,y,r),[(-w,-q),(w,-q),(w,q),(-w,q)],col)
def leaves(c,col,l,w,gap,cols=None):
    for x,y,_ in c.spots(gap,4000): c.leaf(c.at(x,y,c.R.random()*TAU),-l/2,0,0,l,w,(cols or [col])[c.R.integers(len(cols or [col]))])
def sprigs(c,col,z,gap):
    for x,y,_ in c.spots(gap,3000):
        T=c.at(x,y,c.R.random()*TAU);c.line(T,[(-z,0),(z,0)],col,max(1.4,z*.09))
        for i in range(4):
            for f in(-1,1): c.leaf(T,-z*.8+i*z*.45,0,f*.85,z*.62,z*.26,col)
def curls(c,col,r,gap,w):
    for x,y,_ in c.spots(gap,3000): f=c.R.choice([-1,1]);c.line(c.at(x,y,c.R.random()*TAU),[(a,b*f) for a,b in spiral(r,1.7,26)],col,w)
def bursts(c,col,r,gap,mid=None):
    for x,y,_ in c.spots(gap,3000):
        T=c.at(x,y,c.R.random()*TAU)
        for i in range(12): c.leaf(T,r*.3*math.cos(i*TAU/12),r*.3*math.sin(i*TAU/12),i*TAU/12,r*.7,r*.24,col)
        c.dot(T,0,0,r*.2,mid or col)
def roses(c,z,gap,A=(214,72,78),B=(244,150,138),G=(126,154,84)):
    for x,y,_ in c.spots(gap,3000):
        T=c.at(x,y,c.R.random()*TAU)
        for a in(.3,1.9,3.4,4.9): c.leaf(T,z*.5*math.cos(a),z*.5*math.sin(a),a,z*1.5,z*.65,G)
        for i in range(6): c.dot(T,z*.5*math.cos(i*TAU/6),z*.5*math.sin(i*TAU/6),z*.46,A)
        c.dot(T,0,0,z*.55,A)
        for rr in(.62,.34): c.line(T,[(z*rr*math.cos(t+rr*9),z*rr*math.sin(t+rr*9)) for t in np.linspace(0,4.6,16)],B,z*.13)
def flakes(c,col,z,gap):
    for x,y,_ in c.spots(gap,3000):
        T=c.at(x,y,c.R.random()*TAU);q=z*c.R.uniform(.7,1.1)
        for i in range(6):
            a=i*TAU/6;co,si=math.cos(a),math.sin(a);c.line(T,[(0,0),(q*co,q*si)],col,q*.12)
            for f in(-1,1): c.line(T,[(q*.55*co,q*.55*si),(q*(.55*co+.32*math.cos(a+f)),q*(.55*si+.32*math.sin(a+f)))],col,q*.1)
def berries(c,z,gap,leaf=(62,110,64),ball=(196,40,58),third=None):
    for x,y,_ in c.spots(gap,3000):
        T=c.at(x,y,c.R.random()*TAU)
        for a in(.2,1.3,2.6,4.0,5.2): c.leaf(T,0,0,a,z*1.15,z*.4,leaf if a<4.5 or not third else third)
        for a in(.8,2.0,3.3): c.dot(T,z*.35*math.cos(a),z*.35*math.sin(a),z*.24,ball)
W=(242,241,236)
REC={
 'white':lambda c:None,
 # wedding ring arcs, dark end to light end
 'r0':((34,30,38),lambda c:dots(c,(206,168,140),3.4,15)),'r1':((44,28,30),lambda c:stripes(c,(182,74,58),7,22,9)),'r2':((172,58,40),lambda c:curls(c,(206,96,60),13,34,2.4)),'r3':((202,98,44),lambda c:curls(c,(232,150,74),15,38,3)),
 'r4':((198,164,136),lambda c:sprigs(c,(74,52,50),19,44)),'r5':((226,208,176),lambda c:curls(c,(206,182,144),12,32,2)),'r6':((240,234,232),lambda c:squares(c,(112,48,76),7,20)),
 'p0':((46,34,42),lambda c:bursts(c,(196,152,124),18,40)),'p1':((104,54,66),lambda c:stripes(c,(62,32,46),5,13,2)),'p2':((152,66,60),lambda c:dots(c,(206,126,96),3,16)),'p3':((210,172,138),lambda c:dots(c,(124,78,62),4,15)),
 'p4':((166,122,110),lambda c:dots(c,(124,82,76),3.4,17)),'p5':((228,212,182),lambda c:curls(c,(186,158,120),17,38,2.2)),'p6':((242,236,230),lambda c:bursts(c,(134,48,66),20,42)),
 'o0':((36,28,30),lambda c:stripes(c,(226,150,118),6,19,7)),'o1':((150,112,96),lambda c:stripes(c,(50,34,38),6,13,1)),'o2':((196,100,46),lambda c:leaves(c,(166,76,32),30,11,30)),'o3':((186,96,50),lambda c:dots(c,(230,166,106),3.2,15)),
 'o4':((184,144,112),lambda c:curls(c,(124,86,66),16,40,2.6)),'o5':((238,216,134),lambda c:stripes(c,(250,238,186),5,13,3)),'o6':((243,239,228),lambda c:dots(c,(226,200,146),3,17)),
 't0':((46,54,84),lambda c:dots(c,(176,124,122),3.4,15)),'t1':((74,126,128),lambda c:leaves(c,0,26,10,24,[(150,184,122),(48,92,108)])),'t2':((34,136,148),lambda c:stripes(c,(14,78,96),6,13,1)),'t3':((34,140,158),lambda c:squares(c,(140,208,218),6.5,20)),
 't4':((40,160,174),lambda c:leaves(c,(120,212,216),28,9,28)),'t5':((202,220,222),lambda c:dots(c,(150,174,186),3.4,16)),'t6':((222,228,230),lambda c:leaves(c,(120,130,152),26,9,34)),
 'g0':((44,56,50),lambda c:dots(c,(142,150,110),3.2,16)),'g1':((92,108,66),lambda c:leaves(c,(58,76,50),28,10,26)),'g2':((128,150,84),lambda c:sprigs(c,(88,112,58),17,38)),'g3':((62,150,140),lambda c:squares(c,(150,212,198),6.5,20)),
 'g4':((150,178,112),lambda c:leaves(c,(196,212,152),28,10,28)),'g5':((212,220,192),lambda c:dots(c,(158,176,140),3.4,16)),'g6':((226,230,220),lambda c:leaves(c,(128,142,116),26,9,34)),
 'cream':((243,232,202),lambda c:None),'ivory':((245,240,226),lambda c:None),'dkgreen':((20,74,68),lambda c:None),'brownblack':((52,33,42),lambda c:None),
}
ALT={'white':(W,None,.03),'cream':(None,(250,244,224),.7),'ivory':(None,(250,247,238),.7),'dkgreen':(None,(10,50,50),1),'brownblack':(None,(32,20,28),1)}
@functools.lru_cache(None)
def cloth(name):
    r=REC[name];base,fn=(ALT[name][0],r) if callable(r) else r;o=ALT.get(name,(0,None,.45));c=mk(sum(map(ord,name))*7+len(name),base,o[1],o[2]);fn(c)
    return np.asarray(c.im.filter(ImageFilter.GaussianBlur(.8)).resize((PX,PX),Image.LANCZOS),float)
def lay(name,shape,off=(0,0),turn=0):
    a=np.rot90(cloth(name),turn);return a[(np.arange(shape[0])+off[0])%PX][:,(np.arange(shape[1])+off[1])%PX]
REC.update({
 # navy and gold stars
 'navy':((36,31,80),lambda c:dots(c,(226,226,238),2.3,17)),'gold':((224,184,88),lambda c:(bursts(c,(250,236,200),17,46,(206,150,60)),leaves(c,(248,232,190),17,7,26))),'pin':((240,241,233),lambda c:dots(c,(220,223,214),1.6,12)),
 # rose patchwork
 'B':((106,26,48),lambda c:dots(c,(176,92,104),2.2,14)),'T':((58,92,96),lambda c:dots(c,(150,178,176),2.6,20)),'S':((158,182,166),lambda c:squares(c,(128,156,142),3,13)),'C':((230,122,104),lambda c:dots(c,(172,72,66),2.4,19)),
 'R':((214,86,96),lambda c:curls(c,(232,122,126),9,24,1.8)),'P':((232,158,152),lambda c:squares(c,(208,112,116),2.8,13)),'E':((222,204,178),lambda c:dots(c,(172,144,116),2.2,15)),'F':((214,206,194),lambda c:roses(c,19,62)),
 'K':((54,26,38),lambda c:berries(c,15,36,(74,104,86),(204,70,80))),'sash':((243,240,231),lambda c:None),
 # christmas trees
 'xG':((24,98,54),lambda c:(flakes(c,(238,246,240),21,52),dots(c,(206,230,210),2.2,30))),'xV':((176,184,156),lambda c:curls(c,(208,212,190),13,27,2)),'xL':((192,208,196),lambda c:sprigs(c,(222,232,224),20,34)),
 'xM':((92,122,102),lambda c:(flakes(c,(128,156,136),24,52),dots(c,(140,164,146),2,24))),'xD':((112,138,96),lambda c:bursts(c,(206,216,190),12,25,(150,172,130))),'xO':((240,233,224),lambda c:berries(c,24,58,(134,142,88),(204,52,62),(172,150,96))),
 'xH':((240,236,226),lambda c:berries(c,25,60,(58,84,56),(190,40,46),(150,160,110))),'xN':((238,236,230),lambda c:(sprigs(c,(108,128,112),24,50),bursts(c,(112,84,74),13,60,(84,60,54)),dots(c,(176,40,60),3.2,34))),
 'xK':((240,227,203),lambda c:(curls(c,(206,176,128),14,36,1.6),bursts(c,(196,70,70),8,64))),'xX':((152,28,38),lambda c:(curls(c,(206,150,104),14,38,1.8),flakes(c,(238,214,196),11,62))),'xQ':((241,243,240),lambda c:curls(c,(230,233,230),16,40,2)),'xT':((122,114,132),lambda c:stripes(c,(98,90,110),2,9)),
})
REC.update({
 # little cowboy
 'cW':((243,238,223),lambda c:None),'cK':((27,25,31),lambda c:None),'cH':((36,40,56),lambda c:dots(c,(48,53,72),2,15)),
 'cN':((31,46,102),lambda c:curls(c,(44,64,128),12,30,2)),'cU':((43,86,172),lambda c:curls(c,(66,110,194),12,30,2)),'cL':((92,134,212),lambda c:dots(c,(118,156,224),2.6,16)),
 'cR':((196,46,52),lambda c:dots(c,(214,78,76),2.4,16)),'cM':((156,34,46),lambda c:curls(c,(206,112,108),9,23,1.7)),'cY':((228,160,44),lambda c:dots(c,(240,184,84),2.6,15)),'cy':((236,192,98),lambda c:curls(c,(244,210,136),11,28,1.8)),
 'cG':((42,96,54),lambda c:leaves(c,(62,120,72),20,8,24)),'cO':((104,124,56),lambda c:curls(c,(186,194,124),10,23,2)),'cS':((168,196,164),lambda c:dots(c,(188,212,184),2.6,17)),
 'cV':((168,42,58),lambda c:dots(c,(184,62,76),2,14)),'cs':((222,28,62),lambda c:None),'cB':((122,58,42),lambda c:curls(c,(142,76,56),10,28,1.8)),'cb':((156,82,62),lambda c:curls(c,(174,102,80),10,28,1.8)),
 'cC':((142,200,118),lambda c:leaves(c,(166,216,142),26,9,30)),'cD':((84,164,104),lambda c:leaves(c,(108,182,124),26,9,30)),'ce':((116,184,112),lambda c:leaves(c,(142,202,136),26,9,30)),
})
REC.update({
 # red and aqua stars
 'w0':((243,241,234),lambda c:dots(c,(226,225,220),1.7,13)),'w1':((240,238,232),lambda c:curls(c,(225,223,216),12,30,1.6)),'w2':((245,241,230),lambda c:sprigs(c,(230,226,214),15,36)),
 'd0':((192,30,36),lambda c:curls(c,(208,54,54),12,30,1.8)),'d1':((206,48,34),lambda c:dots(c,(222,76,56),2.2,15)),'d2':((168,24,38),lambda c:leaves(c,(186,44,54),20,7,24)),'d3':((184,34,48),lambda c:squares(c,(202,58,68),3,14)),
 'sA':((150,212,214),lambda c:(leaves(c,0,25,9,21,[(38,140,150),(72,172,176),(28,108,128)]),dots(c,(236,246,242),2.6,24))),
 'sB':((104,176,220),lambda c:(bursts(c,(38,88,150),11,33,(24,58,116)),dots(c,(168,214,238),2.4,18))),
 'sG':((184,204,190),lambda c:(sprigs(c,(92,136,122),17,28),dots(c,(226,234,222),2.4,20))),
 'sP':((246,190,164),lambda c:curls(c,(238,162,134),10,24,1.8)),'sQ':((238,118,100),lambda c:(roses(c,12,38,(208,60,60),(250,176,156),(246,206,186)),dots(c,(250,196,176),2.2,22))),
})
def specks(c,cols,r,gap):
    for x,y,_ in c.spots(gap,9000): c.dot(c.at(x,y),0,0,r*c.R.uniform(.6,1.5),cols[c.R.integers(len(cols))])
def rings(c,col,r,gap,w):
    for x,y,_ in c.spots(gap,3000): q=r*c.R.uniform(.6,1.2);c.line(c.at(x,y),[(q*math.cos(t),q*math.sin(t)) for t in np.linspace(0,TAU,22)],col,w)
def panes(c,cols,gap):                                               # little hand-drawn squares, like tiny windows
    for x,y,_ in c.spots(gap,6000):
        q=gap*.3*c.R.uniform(.7,1.1);T=c.at(x,y);k=cols[c.R.integers(len(cols))]
        if c.R.random()<.3: c.poly(T,[(-q*.6,-q*.6),(q*.6,-q*.6),(q*.6,q*.6),(-q*.6,q*.6)],k)
        else: c.line(T,[(-q,-q),(q,-q),(q,q),(-q,q),(-q,-q)],k,1.5)
REC.update({
 # autumn blocks (batiks)
 'aB':((196,134,54),lambda c:(leaves(c,0,28,11,17,[(30,34,58),(42,40,56),(64,48,44)]),curls(c,(34,36,58),11,24,2.6))),'aN':((54,72,106),lambda c:(curls(c,(74,98,146),15,40,2.2),sprigs(c,(62,86,132),18,52))),
 'aR':((186,34,42),lambda c:(rings(c,(222,110,100),7,42,1.8),dots(c,(214,92,88),2.6,34))),'aT':((228,188,146),lambda c:(specks(c,[(204,142,92),(212,152,104),(238,208,172)],2.6,11),sprigs(c,(206,146,98),14,48))),
 'aG':((164,206,152),lambda c:leaves(c,0,30,11,36,[(126,176,112),(186,222,174),(140,188,126)])),'aC':((243,234,210),lambda c:None),
 # rose garden
 'gR':((214,40,76),lambda c:(specks(c,[(232,84,112),(196,24,60)],2.4,10),curls(c,(230,86,114),12,36,1.8))),'gD':((52,72,44),lambda c:dots(c,(74,98,62),1.8,9)),'gL':((138,204,88),lambda c:sprigs(c,(154,216,108),15,40)),
 'gV':((66,28,62),lambda c:curls(c,(88,46,84),14,38,2)),'gP':((246,176,156),lambda c:dots(c,(250,192,174),2.2,16)),'gT':((62,178,154),lambda c:(specks(c,[(158,216,190),(34,140,124)],2.6,12),leaves(c,(24,122,112),18,7,34))),
 'gK':((236,198,200),lambda c:(curls(c,(188,78,104),9,22,1.9),leaves(c,0,14,6,24,[(120,140,126),(206,112,130)]),dots(c,(250,238,236),2.6,22))),'gW':((243,243,238),lambda c:None),
 # raspberry
 'rW':((244,204,214),lambda c:dots(c,(248,216,224),2,16)),'rS':((226,70,104),lambda c:sprigs(c,(234,98,126),15,44)),'rM':((206,28,94),lambda c:curls(c,(218,56,114),14,38,1.8)),'rD':((152,16,52),lambda c:sprigs(c,(174,36,72),16,46)),
 'rB':((188,18,60),lambda c:(sprigs(c,(212,56,90),18,46),sprigs(c,(160,8,44),16,60))),
 # blue and orange stars
 'bW':((222,229,238),lambda c:panes(c,[(126,140,170),(160,172,196),(84,98,136),(176,190,212)],16)),'bG':((174,212,180),lambda c:(dots(c,(212,234,214),4.2,17),dots(c,(150,194,160),2.2,25))),
 'bO':((240,160,62),lambda c:bursts(c,(252,226,184),7,46)),'bB':((84,126,216),lambda c:dots(c,(222,232,250),2.3,24)),
})
ALT.update({'aB':(0,(172,104,38),.8),'aN':(0,(36,50,80),1),'aR':(0,(158,20,34),.9),'aG':(0,(196,224,178),.9),'aC':(0,(250,244,228),.6),'gR':(0,(228,66,96),.8),'gT':(0,(120,206,176),.9),'gV':(0,(48,18,48),.8),'rS':(0,(214,48,88),.9),'rM':(0,(190,14,78),.8),'rD':(0,(124,8,38),1),'rB':(0,(160,8,44),1)})
