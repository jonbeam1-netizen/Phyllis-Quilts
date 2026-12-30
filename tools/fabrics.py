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
from prints import heart
def grid(nx,ny,off=False):                                           # even rows of places, seamless; off = every second row shifted
    for j in range(ny):
        for i in range(nx): yield (i+(.5 if off and j%2 else 0)+.25)*N/nx,(j+.5)*N/ny
def mixc(a,b,t): return tuple(int(a[i]+(b[i]-a[i])*t) for i in range(3))
def zigzag(c,col,n,m,amp,w):
    for j in range(-1,n+1):
        y=(j+.5)*N/n;c.d.line([(i*N/m/2,y+(amp if i%2 else -amp)*K) for i in range(-1,2*m+2)],fill=tuple(col),width=round(w*K),joint='curve')
def scrolls(c,ink,soft):                                             # big black scrolls with beads, little curls, clubs and hearts
    big=c.spots(150,3000)
    for x,y,_ in big:
        f=c.R.choice([-1,1]);T=c.at(x,y,c.R.random()*TAU);c.line(T,[(a,b*f) for a,b in spiral(72,1.7,54,.8)],ink,5.5);c.line(T,[((72+u*34)*math.cos(-u*1.7),(72+u*34)*math.sin(-u*1.7)*f) for u in np.linspace(0,1,16)],ink,5.5)
        for a in np.linspace(.3,5.4,19): c.dot(T,84*math.cos(a),84*math.sin(a)*f,4.6,ink)
        for a in np.linspace(.9,4.6,7): c.line(T,[(52*math.cos(a)+u,52*math.sin(a)*f+v) for u,v in spiral(9,1.2,14)],ink,2.4)
        c.poly(T,heart(17),soft)
        for a in(1.2,2.4,3.6): c.dot(T,29*math.cos(a),29*math.sin(a)*f,5,ink)
    for x,y,_ in c.spots(36,7000,pre=[(a,b,138) for a,b,_ in big]):
        T=c.at(x,y,c.R.random()*TAU);k=c.R.random()
        if k<.62: c.line(T,spiral(17,1.5,24),ink,3.4);c.line(T,[(19,0),(24,14),(20,30)],ink,2.8)
        elif k<.82: [c.dot(T,8*math.cos(a),8*math.sin(a),6.5,ink) for a in(0,2.1,4.2)];c.line(T,[(0,0),(-13,8)],ink,2.6)
        else: c.poly(T,heart(12),soft)
def tusks(c,g,hi):                                                   # black print with grey banded curls and little bones
    big=c.spots(70,5000)
    for x,y,_ in big:
        f=c.R.choice([-1,1]);T=c.at(x,y,c.R.random()*TAU);P=[(a,b*f) for a,b in spiral(38,.95,30,.55)];c.line(T,P,g,11);c.line(T,P,(30,30,33),6.5)
        for (a,b),(a2,b2) in zip(P[::3],P[1::3]): d=math.hypot(a2-a,b2-b) or 1;u,v=-(b2-b)/d*4.4,(a2-a)/d*4.4;c.line(T,[(a-u,b-v),(a+u,b+v)],hi,2.4)
    for x,y,_ in c.spots(26,5000,pre=[(a,b,78) for a,b,_ in big]):
        T=c.at(x,y,c.R.random()*TAU);c.leaf(T,-15,0,0,30,8,g);c.dot(T,14,7,2.6,hi)
def beads(c,col,line):                                               # upright strings of drop beads
    for i in range(34):
        x=(i+.5)*N/34;c.d.line([(x,0),(x,N)],fill=tuple(line),width=3*K)
        for j in range(18): T=c.at(x,(j+.5)*N/18);f=1 if i%2 else -1;c.leaf(T,0,-26*f,math.pi/2*f,36,17,col);c.dot(T,0,20*f,5,col)
def meadow(c,big,small,butter=True):                                  # tossed daisies
    P=c.spots(74,4000)
    for i,(x,y,_) in enumerate(P):
        T=c.at(x,y,c.R.random()*TAU);k=c.R.random();r=c.R.uniform(20,31)
        if butter and k<.12:
            for f in(-1,1): c.leaf(T,0,0,f*.75,38,26,(226,128,38));c.leaf(T,0,0,f*2.2,28,20,(238,152,54));c.line(T,[(4*f,2),(30*f,25*1)],(60,28,24),2.4)
            c.line(T,[(-9,0),(13,0)],(50,24,24),5)
        else: a,m=big[c.R.integers(len(big))];c.flower(T,0,0,r,12,a,m,w=.36)
    for x,y,_ in c.spots(35,5000,pre=[(a,b,70) for a,b,_ in P]):
        T=c.at(x,y,c.R.random()*TAU);k=c.R.random();s=small[c.R.integers(len(small))]
        if k<.45: c.dot(T,0,0,c.R.uniform(4,9),s)
        else: c.flower(T,0,0,14,6,s,(250,214,96),w=.5)
def forest(c,fern,gold,bud,curl):                                     # gold hearts, ferns, mushrooms and buds on a dark ground
    P=c.spots(128,4000)
    for x,y,_ in P:
        T=c.at(x,y,c.R.random()*TAU);c.poly(T,heart(50),gold);c.poly(T,heart(41),mixc(gold,(255,220,130),.45));c.poly(T,heart(35),gold);c.poly(T,heart(19),(214,112,44))
        for i in range(9): a=.5+i*.27;c.dot(T,44*math.cos(a),44*math.sin(a)-4,2.6,(250,236,200))
    for x,y,_ in c.spots(50,6000,pre=[(a,b,128) for a,b,_ in P]):
        T=c.at(x,y,c.R.random()*TAU);k=c.R.random()
        if k<.5:
            c.line(T,[(-34,0),(34,0)],fern,2.6)
            for i in range(7):
                for f in(-1,1): c.leaf(T,-30+i*9,0,f*.95,25-i*2,7,fern)
        elif k<.72: c.line(T,[(0,0),(3,26)],(240,232,220),5);c.poly(T,[(20*math.cos(t),16*math.sin(t)) for t in np.linspace(math.pi,TAU,14)],(208,58,60));[c.dot(T,u,v,2.8,(250,242,232)) for u,v in((-10,-5),(0,-10),(9,-5),(1,-3))]
        else: c.line(T,[(-28,18),(-6,6),(6,0)],(150,150,60),2.6);c.leaf(T,-14,10,2.6,18,8,(150,150,60));c.dot(T,12,-3,9,bud);c.leaf(T,2,4,-.9,18,8,(170,170,70));c.leaf(T,2,4,.2,18,8,(170,170,70))
    for x,y,_ in c.spots(120,2000): c.line(c.at(x,y,c.R.random()*TAU),spiral(20,1.4,20),curl,1.6)
def tulips(c,stem,bud,gap=92,z=1):                                    # thin wandering stems with little three-petal buds
    for x,y,_ in c.spots(gap,4000):
        T=c.at(x,y,c.R.uniform(-.8,.8)+(math.pi if c.R.random()<.2 else 0));f=c.R.choice([-1,1]);c.line(T,[(0,0),(6*f*z,22*z),(2*f*z,46*z),(-10*f*z,66*z)],stem,2.2);c.line(T,[(5*f*z,30*z),(22*f*z,20*z)],stem,2)
        for a in(-2.05,-1.57,-1.09): c.leaf(T,0,2,a,20*z,8*z,bud)
        for a in(-.9,-.45): c.leaf(T,22*f*z,20*z,a if f>0 else math.pi-a,14*z,6*z,bud)
def marble(c,cols,n=5200):                                            # linen-like mottling
    for _ in range(n): x,y=c.R.random(2)*N;w,h=c.R.uniform(3,15),c.R.uniform(1,4);c.poly(c.at(x,y),[(-w,0),(0,-h),(w,0),(0,h)],tuple(cols[c.R.integers(len(cols))])+(90,))
def check(c,line,n,w):
    for i in range(n): v=(i+.5)*N/n;c.d.line([(v,0),(v,N)],fill=tuple(line),width=round(w*K));c.d.line([(0,v),(N,v)],fill=tuple(line),width=round(w*K))
def bullseye(c):                                                      # olive rings and blue squares, turn about
    for i,(x,y) in enumerate(grid(22,22)):
        T=c.at(x,y)
        if (i%22+i//22)%2: c.poly(T,[(18*math.cos(a+math.pi/8),18*math.sin(a+math.pi/8)) for a in np.arange(8)*math.pi/4],(38,38,62));c.poly(T,[(14.5*math.cos(a+math.pi/8),14.5*math.sin(a+math.pi/8)) for a in np.arange(8)*math.pi/4],(62,74,178))
        else:
            for r,k in((22,(232,224,186)),(18.5,(104,106,76)),(13.5,(236,230,200)),(9.5,(70,70,58)),(5,(240,234,208))): c.dot(T,0,0,r,k)
def ribbons(c):                                                       # blue, green, white and teal stripes, little flowers on the white
    y=0;S=[(46,(34,82,170)),(20,(150,200,110)),(44,(240,240,228)),(20,(150,200,110)),(30,(24,34,88)),(34,(34,104,120)),(12,(20,26,64)),(34,(38,92,150)),(16,(20,26,64))]
    for r in range(4):
        for h,k in S:
            c.d.rectangle((0,y*K,N,(y+h)*K),fill=k)
            if h==44:
                for i in range(22): c.flower(c.at((i+.5)*N/22,(y+22)*K),0,0,14,5,(40,52,120),(240,240,228),w=.7)
            y+=h
def waves(c):                                                         # white with big blue rolling waves
    P=c.spots(148,4000)
    for x,y,_ in P:
        f=c.R.choice([-1,1]);T=c.at(x,y,c.R.random()*TAU);Q=[(a,b*f) for a,b in spiral(70,1.45,50,.75)]
        for a,b in Q[:34:3]: c.dot(T,a*1.09,b*1.09,9,(84,88,76))
        c.line(T,Q,(58,70,170),22);c.line(T,Q[:44],(136,146,214),7);c.line(T,Q,(34,38,110),2.4)
    for x,y,_ in c.spots(64,3000,pre=[(a,b,150) for a,b,_ in P]): c.line(c.at(x,y,c.R.random()*TAU),spiral(20,1.4,22),(58,70,170),6)
def tossed(c,gap,z,col,mid):
    for x,y,_ in c.spots(gap,5000): c.flower(c.at(x,y,c.R.random()*TAU),0,0,z*c.R.uniform(.7,1.15),6,col,mid,w=.6)
WH=(250,240,246)
REC.update({
 # snail trail stars
 'nN':((32,42,78),lambda c:specks(c,[(70,92,150),(54,72,122),(92,114,170)],3.6,15)),'nB':((176,206,238),lambda c:curls(c,(192,218,244),18,44,2.4)),'nY':((240,226,142),lambda c:dots(c,(44,44,66),3.2,21)),'nO':((214,122,36),lambda c:sprigs(c,(226,140,54),20,46)),
 # blue and green diamonds
 'dn':((26,28,108),lambda c:(curls(c,(98,108,212),24,70,4.5),sprigs(c,(98,108,212),25,66))),'df':((44,102,204),lambda c:(tossed(c,58,24,(30,42,126),(180,212,248)),dots(c,(140,182,238),4,22),curls(c,(108,156,230),11,44,2.4))),
 'dp':((243,242,248),waves),'dr':((122,124,92),bullseye),'ds':((34,82,170),ribbons),'dg':((122,186,56),lambda c:check(c,(82,138,36),64,3.2)),'dk':((76,72,56),lambda c:marble(c,[(96,92,72),(58,54,42)],4000)),'db':((36,114,200),lambda c:None),
 'dz':((210,224,226),lambda c:(sprigs(c,(164,198,216),24,40),sprigs(c,(186,210,220),18,34))),'dc':((240,231,214),lambda c:None),
 # black and white steps
 'kD':((25,25,28),lambda c:tusks(c,(146,146,150),(214,214,212))),'kF':((243,241,234),lambda c:scrolls(c,(28,27,30),(136,134,138))),'kH':((243,242,239),lambda c:zigzag(c,(152,150,154),36,26,12,10.5)),
 'kO':((24,23,27),lambda c:[c.dot(c.at(x,y),0,0,10.5,(244,243,238)) for x,y in grid(24,28,True)]),
 # hearts
 'hG':((58,160,62),lambda c:beads(c,(20,102,46),(34,126,52))),'hM':((178,34,130),lambda c:beads(c,(128,18,92),(150,24,108))),'hN':((246,150,52),lambda c:beads(c,(224,108,30),(232,124,36))),
 'hD':((18,64,54),lambda c:forest(c,(48,142,128),(204,142,46),(222,84,92),(34,86,74))),'hV':((84,22,62),lambda c:forest(c,(54,128,88),(200,132,48),(206,98,190),(112,44,88))),
 'hA':((124,22,70),lambda c:meadow(c,[(WH,(226,84,120)),((234,140,44),(196,90,30)),((238,152,60),(120,40,30))],[(232,134,44),(214,104,38),WH,(170,52,60)])),
 'hO':((202,110,38),lambda c:meadow(c,[(WH,(214,66,110)),((246,190,60),(208,116,34)),(WH,(238,170,60))],[(248,196,70),WH,(160,62,34),(234,146,50)],False)),
 'hR':((224,72,72),lambda c:tulips(c,(240,120,96),(250,168,70))),'hr':((226,66,72),lambda c:curls(c,(234,86,88),26,90,2)),'hY':((222,164,38),lambda c:tulips(c,(150,104,36),(154,70,120))),'hL':((138,134,34),lambda c:tulips(c,(184,176,66),(240,140,60))),
 'hT':((202,164,126),lambda c:marble(c,[(222,192,158),(178,136,100),(212,178,142)])),'hW':((220,206,196),lambda c:marble(c,[(234,224,216),(200,182,170),(226,214,204)])),
 'hS':((245,243,238),lambda c:[c.flower(c.at(x,y,c.R.random()*TAU),0,0,8,4,[(226,160,130),(176,190,160),(214,190,150)][c.R.integers(3)],(240,226,200),w=.6) for x,y,_ in c.spots(52,3000)]),
})
ALT.update({'nN':(0,(22,30,60),1),'nB':(0,(204,224,246),.9),'nY':(0,(248,238,170),.8),'nO':(0,(238,158,70),1),'db':(0,(62,140,222),.9),'dz':(0,(232,236,230),1),'dc':(0,(248,242,228),.7),'hr':(0,(236,84,84),.8),'hR':(0,(214,56,64),.7),'hY':(0,(234,184,60),.8),'hL':(0,(154,150,48),.9),'hT':(0,(184,144,108),1),'hW':(0,(204,186,174),1),
 'kF':(0,(236,233,224),.4),'kH':(0,(236,235,231),.4),'hS':(0,(238,235,228),.5),'dp':(0,(232,232,244),.5)})
# ---------- painted fruit and vegetables, piled up
def oval(rx,ry,a,n=26,bump=0,ph=0): return [((rx*math.cos(t)*(1+bump*math.sin(3*t+ph)))*math.cos(a)-ry*math.sin(t)*math.sin(a),(rx*math.cos(t)*(1+bump*math.sin(3*t+ph)))*math.sin(a)+ry*math.sin(t)*math.cos(a)) for t in np.linspace(0,TAU,n,endpoint=False)]
def round3(c,T,pts,lo,md,hi,z,steps=8,shine=None):                    # any outline, shaded as a solid thing lit from the upper left
    c.poly(T,[(x*1.07+z*.05,y*1.07+z*.08) for x,y in pts],tuple(int(v*.42) for v in lo)+(200,))
    for i in range(steps):
        t=i/(steps-1);k=1-.8*t;col=mixc(lo,md,t*2) if t<.5 else mixc(md,hi,t*2-1);c.poly(T,[(x*k-z*.24*t,y*k-z*.27*t) for x,y in pts],col)
    if shine: c.poly(T,[(x-z*.36,y-z*.42) for x,y in oval(z*.13,z*.07,-.6)],shine)
def pile(c,gap,one):
    for x,y,_ in c.spots(gap,9000): one(c.at(x,y),c.R.random()*TAU,c.R.uniform(.88,1.12))
def leafy(c,T,a,l,w,lo=(34,96,34),hi=(120,180,76)): c.leaf(T,0,0,a,l*1.05,w*1.12,tuple(int(v*.6) for v in lo));c.leaf(T,0,0,a,l,w,lo,hi);c.leaf(T,l*.12*math.cos(a)-2,l*.12*math.sin(a)-3,a,l*.7,w*.45,mixc(lo,hi,.6))
def calyx(c,T,x,y,z,col,n=5,a=0): [c.leaf(T,x,y,a+i*TAU/n,z,z*.4,col) for i in range(n)]
def ruffle(c,gap,z,lo,md,hi,vein):
    def one(T,a,k):
        p1,p2=c.R.random(2)*TAU;P=[(z*k*(1+.1*math.sin(5*t+p1)+.09*math.sin(9*t+p2))*math.cos(t),z*k*.78*(1+.1*math.sin(5*t+p1)+.09*math.sin(9*t+p2))*math.sin(t)) for t in np.linspace(0,TAU,46,endpoint=False)];co,si=math.cos(a),math.sin(a);P=[(x*co-y*si,x*si+y*co) for x,y in P]
        round3(c,T,P,lo,md,hi,z*k*.5,6);R=lambda x,y:(x*co-y*si,x*si+y*co);c.line(T,[R(-z*.8*k,0),R(-z*.1,3),R(z*.7*k,0)],vein,3.4)
        for u in(-.5,-.2,.1,.36):
            for f in(-1,1): c.line(T,[R(u*z,0),R(u*z+z*.2,f*z*.26),R(u*z+z*.3,f*z*.52)],vein,1.8)
    pile(c,gap,one)
def lemons(c):
    def one(T,a,k):
        if c.R.random()<.2: leafy(c,T,a,74,34)
        P=oval(56*k,42*k,a)+[];P=[(x+(9*math.cos(a) if x*math.cos(a)+y*math.sin(a)>50*k else 0),y+(9*math.sin(a) if x*math.cos(a)+y*math.sin(a)>50*k else 0)) for x,y in P];round3(c,T,P,(206,138,10),(250,204,34),(255,240,130),50,8,(255,253,226))
    pile(c,72,one)
def apples(c):
    def one(T,a,k): round3(c,T,oval(60*k,57*k,a,bump=.03),(104,4,18),(192,18,38),(236,84,84),60,9,(255,226,220));calyx(c,T,18*math.cos(a),20*abs(math.sin(a))+8,13,(92,30,16),6,a)
    pile(c,92,one)
def strawb(c):
    def one(T,a,k):
        co,si=math.cos(a),math.sin(a);R=lambda x,y:(x*co-y*si,x*si+y*co);P=[R(38*k*(math.cos(t)),30*k*math.sin(t)*(1-.32*math.cos(t))) for t in np.linspace(0,TAU,26,endpoint=False)];round3(c,T,P,(164,18,22),(226,48,40),(250,120,92),32)
        for i in range(-2,4):
            for j in(-2,-1,0,1,2):
                u,v=i*9+(j%2)*4.5-4,j*9
                if u*u/900+v*v/520<1: c.dot(T,*R(u,v),1.9,(250,214,120))
        calyx(c,T,*R(-34*k,0),19,(92,150,44),6,a);c.dot(T,*R(-35*k,0),4,(150,190,80))
    pile(c,52,one)
def apricots(c):
    def one(T,a,k):
        if c.R.random()<.18: leafy(c,T,a,58,28)
        round3(c,T,oval(39*k,36*k,a),(198,70,14),(244,136,34),(255,196,96),38);c.line(T,[(30*math.cos(a+u)*(.3+abs(u)*.5),30*math.sin(a+u)*(.3+abs(u)*.5)) for u in np.linspace(-1.3,1.3,9)],(204,82,22),2.2)
    pile(c,58,one)
def smalltom(c):
    def one(T,a,k):
        round3(c,T,oval(24*k,23*k,a),(140,12,8),(220,38,20),(250,112,66),24,7,(255,232,214))
        if c.R.random()<.45: calyx(c,T,6,6,12,(60,110,34),5,a)
    pile(c,36,one)
def peppers(c):
    C=[((190,64,8),(246,134,28),(255,200,90)),((150,14,14),(224,46,32),(250,124,84)),((186,40,14),(238,88,36),(252,160,90)),((200,132,10),(250,196,40),(255,236,140))]
    def one(T,a,k):
        if c.R.random()<.2: leafy(c,T,a,58,34,(74,130,44),(180,214,116));return
        co,si=math.cos(a),math.sin(a);P=[(x*co-y*si,x*si+y*co) for x,y in [(66*k*math.cos(t),19*k*math.sin(t)*(1.1-.55*math.cos(t))+6*math.cos(2*t)) for t in np.linspace(0,TAU,26,endpoint=False)]];round3(c,T,P,*C[c.R.integers(4)],22,8,(255,248,224));c.line(T,[(-62*k*co,-62*k*si),(-76*k*co+4,-76*k*si)],(84,130,44),6)
    pile(c,46,one)
def cherries(c):
    def one(T,a,k): round3(c,T,oval(23*k,21*k,a),(98,2,16),(196,14,36),(240,82,88),22,7,(255,232,230));c.line(T,[(4,-6),(18*math.cos(a),18*math.sin(a)-8),(44*math.cos(a+.3),44*math.sin(a+.3)-8)],(214,196,110),2.6)
    pile(c,34,one)
def potatoes(c):
    def one(T,a,k): round3(c,T,oval(54*k,41*k,a,bump=.06,ph=a*3),(128,92,38),(200,166,92),(232,208,144),46);[c.dot(T,x,y,2.2,(140,104,52)) for x,y in c.R.uniform(-26,26,(6,2))]
    pile(c,70,one)
def yellows(c):
    def one(T,a,k): round3(c,T,oval(66*k,23*k,a,bump=.03),(204,146,16),(250,212,58),(255,240,150),24);c.dot(T,62*k*math.cos(a),62*k*math.sin(a),4.5,(120,92,30))
    pile(c,44,one)
def onions(c):
    def one(T,a,k):
        round3(c,T,oval(50*k,46*k,a),(62,6,38),(132,22,82),(206,104,158),46,9,(255,226,242));co,si=math.cos(a),math.sin(a)
        for v in(-.7,-.42,-.15,.15,.42,.7): c.line(T,[((46*k*math.cos(t))*co-(44*k*v*math.sin(t))*si,(46*k*math.cos(t))*si+(44*k*v*math.sin(t))*co) for t in np.linspace(.12,math.pi-.12,12)],(206,130,174,130),1.8)
        c.leaf(T,46*k*co,46*k*si,a,24,11,(196,150,110))
    pile(c,70,one)
def bigtom(c):
    def one(T,a,k): round3(c,T,oval(52*k,46*k,a,bump=.02),(190,52,16),(244,106,46),(255,186,128),48,8,(255,244,232));calyx(c,T,12,10,15,(214,190,96),5,a);c.dot(T,12,10,3.5,(110,120,40))
    pile(c,72,one)
def corn(c):
    def one(T,a,k):
        co,si=math.cos(a),math.sin(a);R=lambda x,y:(x*co-y*si,x*si+y*co)
        for f in(-1,1): c.leaf(T,*R(-88*k,0),a+f*.3,130*k,36,(166,176,70),(206,212,120))
        P=[R(86*k*math.cos(t),27*k*math.sin(t)*(1-.25*math.cos(t))) for t in np.linspace(0,TAU,26,endpoint=False)];round3(c,T,P,(168,110,10),(236,184,36),(252,222,96),26,6)
        for i in range(-8,8):
            for j in(-2,-1,0,1,2):
                u,v=i*10*k+(j%2)*5,j*9.5*k
                if (u/82/k)**2+(v/(26*k*(1-.25*u/86/k)))**2<1: q=R(u,v);c.dot(T,*q,4.6*k,(196,138,20));c.dot(T,q[0]-.8,q[1]-1,3.7*k,(250,214,78));c.dot(T,q[0]-1.6,q[1]-1.8,1.4*k,(255,246,190))
    pile(c,70,one)
def garlic(c):
    def one(T,a,k):
        co,si=math.cos(a),math.sin(a);R=lambda x,y:(x*co-y*si,x*si+y*co);P=[R(43*k*math.cos(t)*(1+(.32 if abs(math.sin(t))<.2 and math.cos(t)>0 else 0)),39*k*math.sin(t)) for t in np.linspace(0,TAU,40,endpoint=False)];round3(c,T,P,(176,164,148),(238,232,222),(255,254,250),38)
        for v in(-.62,-.22,.22,.62): c.line(T,[R(40*k*math.cos(t),36*k*v*math.sin(t)) for t in np.linspace(.1,math.pi-.1,11)],(196,176,170),2)
        if c.R.random()<.4: c.dot(T,*R(-20,4),8,(134,98,60));c.dot(T,*R(-20,4),4,(94,64,38))
    pile(c,58,one)
def citrus(c):
    def one(T,a,k):
        q=c.R.random()
        if q<.3: leafy(c,T,a,70,26,(60,130,40),(190,220,110));return
        if q<.62:
            o=c.R.random()<.72;A,B=((244,150,26),(252,196,84)) if o else ((150,190,50),(212,230,130));c.dot(T,2,3,50*k,(120,80,20));c.dot(T,0,0,48*k,A);c.dot(T,0,0,42*k,(255,246,214))
            for i in range(9): t=a+i*TAU/9;c.poly(T,[(5*math.cos(t),5*math.sin(t))]+[(37*k*math.cos(t+u),37*k*math.sin(t+u)) for u in(-.28,-.1,.1,.28)],B if i%2 else A)
        elif q<.72: calyx(c,T,0,0,27,(252,250,244),5,a);c.dot(T,0,0,6,(246,206,90))
        else: round3(c,T,oval(47*k,44*k,a),*(((200,96,8),(250,166,34),(255,216,110)) if q<.9 else ((96,138,24),(168,206,64),(220,238,140))),44,8,(255,250,226))
    pile(c,50,one)
def peas(c):
    def one(T,a,k): round3(c,T,[(x,y+7*math.cos(x/30)) for x,y in oval(58*k,12*k,a)],(66,122,34),(134,194,78),(196,230,140),13,5);c.line(T,[(54*k*math.cos(a)*u,54*k*math.sin(a)*u+7*math.cos(54*k*math.cos(a)*u/30)) for u in np.linspace(-1,1,9)],(84,142,46),1.6)
    pile(c,27,one)
def plums(c):
    def one(T,a,k):
        round3(c,T,oval(38*k,35*k,a),(28,8,28),(76,26,62),(138,84,132),36,8,(222,216,246));c.poly(T,[(x+13,y+14) for x,y in oval(13,5,-.8)],(104,96,164,120))
        if c.R.random()<.3: c.line(T,[(0,-8),(12*math.cos(a),12*math.sin(a)-14),(34*math.cos(a),34*math.sin(a)-18)],(206,176,130),2.8)
    pile(c,54,one)
REC.update({
 'fL':((150,104,14),lemons),'fA':((48,4,12),apples),'fS':((92,16,16),strawb),'fC':((130,52,10),apricots),'fT':((86,8,6),smalltom),'fP':((110,30,14),peppers),'fH':((64,4,12),cherries),'fO':((74,52,26),potatoes),'fB':((178,126,18),yellows),
 'fN':((40,6,28),onions),'fM':((132,44,16),bigtom),'fZ':((66,46,18),corn),'fG':((86,72,60),garlic),'fU':((120,110,30),citrus),'fE':((48,88,28),peas),'fQ':((22,8,24),plums),
 'fV':((16,60,24),lambda c:ruffle(c,56,58,(26,104,42),(82,178,78),(158,222,128),(188,232,160))),'fK':((44,16,34),lambda c:(ruffle(c,74,60,(58,18,42),(112,52,78),(176,140,140),(222,220,180)),ruffle(c,120,50,(120,120,84),(186,200,146),(226,234,196),(240,242,216)))),
 'fX':((88,34,78),lambda c:marble(c,[(104,46,92),(72,24,64)],3000)),'fY':((240,92,40),lambda c:None),
})
ALT.update({'fX':(0,(60,16,52),.9),'fY':(0,(250,120,60),.7)})
# ---------- cowboy boot prints
def blob(P,n=5):
    P=np.array(P,float);o=[]
    for i in range(len(P)):
        a,b,c,d=P[i-1],P[i],P[(i+1)%len(P)],P[(i+2)%len(P)]
        for t in np.linspace(0,1,n,endpoint=False): o.append(tuple(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3)))
    return o
HORSE=blob([(1.02,-.44),(.9,-.62),(.82,-.72),(.79,-.84),(.73,-.72),(.55,-.55),(.36,-.32),(.05,-.25),(-.28,-.31),(-.47,-.2),(-.51,-.02),(-.42,.14),(-.5,.36),(-.47,.64),(-.38,.65),(-.4,.38),(-.25,.15),(-.05,.13),(.16,.15),(.23,.22),(.2,.42),(.15,.64),(.25,.65),(.29,.42),(.37,.16),(.46,-.02),(.6,-.24),(.74,-.42),(.88,-.36),(.99,-.35)])
FAR=[blob([(-.36,.02),(-.2,.08),(-.2,.24),(-.29,.4),(-.2,.6),(-.28,.63),(-.38,.4),(-.32,.22)]),blob([(.24,.05),(.42,.05),(.46,.22),(.58,.34),(.52,.52),(.46,.5),(.49,.37),(.36,.26)])]
MANE=blob([(.82,-.78),(.7,-.74),(.5,-.62),(.28,-.42),(.24,-.26),(.36,-.3),(.46,-.36),(.58,-.44),(.68,-.6)]);TAIL=blob([(-.45,-.22),(-.6,-.22),(-.76,-.02),(-.8,.22),(-.72,.3),(-.62,.12),(-.5,.0)])
COATS=[((124,50,30),(30,20,20),None),((178,94,42),(120,58,26),None),((206,166,112),(70,48,34),None),((222,214,202),(150,140,130),None),((240,234,224),(110,64,44),(132,66,42)),((92,54,38),(26,18,18),None),((196,120,62),(236,214,176),None)]
def horses(c,z,gap):
    for x,y,_ in sorted(c.spots(gap,5000),key=lambda p:p[1]):
        f=c.R.choice([-1,1]);T=c.at(x,y,c.R.uniform(-.1,.1));q=z*c.R.uniform(.88,1.1);b,m,s=COATS[c.R.integers(len(COATS))];g=lambda P,k=1,u=0,v=0:[((a*k+u)*q*f,(e*k+v)*q) for a,e in P];dk=tuple(int(v*.66) for v in b)
        c.poly(T,[(a,e+q*.64) for a,e in oval(q*.7,q*.07,0)],(168,140,106,120))
        for P in FAR: c.poly(T,g(P),dk)
        c.poly(T,g(TAIL),m);c.poly(T,g(HORSE),dk);c.poly(T,g(HORSE,.95,.004,-.022),b);c.poly(T,g(oval(.36,.1,-.03),1,-.04,-.13),mixc(b,(255,244,226),.22))
        if s: [c.poly(T,g(blob(P)),s) for P in([(-.4,-.2),(-.2,-.24),(-.1,-.1),(-.24,.06),(-.42,.0)],[(.2,-.22),(.38,-.24),(.44,-.06),(.3,.06),(.16,-.04)],[(.66,-.6),(.8,-.6),(.86,-.46),(.72,-.44)])]
        c.poly(T,g(MANE),m);c.dot(T,.82*q*f,-.57*q,q*.022,(20,14,14))
def hats(c,z,gap):
    from pieced import HAT
    for x,y,_ in c.spots(gap,5000):
        T=c.at(x,y,c.R.uniform(-.7,.7));b=[(214,188,150),(178,140,100),(232,218,194),(150,112,78)][c.R.integers(4)];P=[((u-.5)*z,(v-.5)*z) for u,v in blob(HAT)];c.poly(T,[(a,e+z*.05) for a,e in P],(12,14,24));c.poly(T,P,tuple(int(v*.72) for v in b));c.poly(T,[(a*.94,e*.93-z*.035) for a,e in P],b)
        c.poly(T,[(-.2*z,.0),(0,.05*z),(.2*z,.0),(.205*z,.055*z),(0,.11*z),(-.205*z,.055*z)],(70,44,32));c.line(T,[(-.07*z,-.22*z),(0,-.14*z),(.07*z,-.22*z)],tuple(int(v*.66) for v in b),3)
def ropes(c):
    for x,y,_ in c.spots(30,6000):
        r=c.R.uniform(17,29);T=c.at(x,y,c.R.random()*TAU);k=[(150,122,84),(118,90,60),(176,148,106),(98,72,50)][c.R.integers(4)];e=TAU if c.R.random()<.6 else 4.7
        c.line(T,[(r*math.cos(t),r*math.sin(t)) for t in np.linspace(0,e,24)],(38,26,20),6);c.line(T,[(r*math.cos(t),r*math.sin(t)) for t in np.linspace(0,e,24)],k,3)
def tiny(c):
    q=N/64;C=[(178,34,46),(44,112,66),(232,168,60),(120,136,160),(232,168,60),(178,34,46),(44,112,66)]
    for i in range(64):
        for j in range(64):
            if (i+j)%2: c.d.rectangle((i*q,j*q,(i+1)*q-1,(j+1)*q-1),fill=C[c.R.integers(len(C))])
def squig(c,col): curls(c,col,13,23,2.2)
REC.update({'vN':((24,29,48),lambda c:hats(c,86,82)),'vB':((62,43,33),ropes),'vH':((234,219,192),lambda c:horses(c,74,86)),'vC':((244,238,224),tiny),'vP':((62,42,62),lambda c:squig(c,(196,172,192))),'vG':((58,82,38),lambda c:squig(c,(142,164,104))),'vR':((164,30,44),lambda c:squig(c,(214,112,112))),
 'vO':((222,156,56),lambda c:squig(c,(246,204,124))),'vU':((28,52,118),lambda c:squig(c,(66,98,172))),'vM':((174,16,62),lambda c:squig(c,(210,60,100))),'vT':((140,72,56),lambda c:squig(c,(174,112,92))),'vS':((122,28,44),lambda c:check(c,(110,22,38),128,1)),'vK':((21,23,33),lambda c:None),'vW':((241,233,216),lambda c:None)})
ALT.update({'vW':(0,(248,243,230),.7),'vK':(0,(14,15,24),.8)})
def poppies(c):                                                       # aqua with white and gold poppies, navy hearts, small flowers and teal leaves
    NV=(38,42,92);GO=(222,196,62);WH=(246,248,244);TE=(66,166,164)
    def disc(T,r,n,wob,col,a0): c.poly(T,[(r*(1+wob*math.cos(n*a+a0))*math.cos(a),r*(1+wob*math.cos(n*a+a0))*math.sin(a)) for a in np.linspace(0,TAU,64)[:-1]],col)
    big=c.spots(148);small=c.spots(92,pre=[(x,y,122) for x,y,_ in big])
    for x,y,_ in c.spots(56,9000,pre=[(x,y,104) for x,y,_ in big]+[(x,y,74) for x,y,_ in small]):
        T=c.at(x,y,c.R.random()*TAU);c.line(T,[(-17,3),(0,0),(12,-1)],TE,1.6)
        for a,q in((0,1),(1.15,.9),(-1.15,.9))[:int(c.R.integers(2,4))]: c.leaf(T,2*math.cos(a),2*math.sin(a),a,27*q,14*q,TE,(48,142,146))
    for i,(x,y,_) in enumerate(small):
        T=c.at(x,y,c.R.random()*TAU);gold=i%2==0;z=c.R.uniform(.9,1.1)
        for k in range(5): a=k*TAU/5;c.dot(T,15*z*math.cos(a),15*z*math.sin(a),12*z,GO if gold else WH)
        c.dot(T,0,0,14*z,GO if gold else WH);c.dot(T,0,0,8.5*z,(196,234,226))
        for k in range(4): a=k*TAU/4+.5;c.dot(T,4.6*z*math.cos(a),4.6*z*math.sin(a),2.5,NV)
    for i,(x,y,_) in enumerate(big):
        T=c.at(x,y,c.R.random()*TAU);z=c.R.uniform(.88,1.08);o,n=(GO,WH) if i%2 else (WH,GO);a0=c.R.random()*TAU
        disc(T,49*z,7,.05,o,a0);disc(T,32*z,9,.03,n,a0)
        for k in range(26):
            a=k*TAU/26;c.leaf(T,30*z*math.cos(a),30*z*math.sin(a),a,7.5*z,5.2*z,NV)
            if k%3==0: c.line(T,[(17*z*math.cos(a),17*z*math.sin(a)),(29*z*math.cos(a),29*z*math.sin(a))],NV,1)
            if k%4==1: c.line(T,[(36*z*math.cos(a),36*z*math.sin(a)),(44*z*math.cos(a),44*z*math.sin(a))],NV,.9)
        disc(T,14.5*z,5,.13,NV,a0)
def mist(c):                                                          # cream with tiny sea green sprigs that gather in clouds
    from prints import noise
    f=noise(c.R,1.3,3);f=f/f.std();h=len(f)
    for x,y,_ in c.spots(11.5,30000):
        v=f[int(y)%h,int(x)%h]
        if c.R.random()>.62+.3*v: continue
        T=c.at(x,y,c.R.random()*TAU);k=int(150+55*min(1,max(0,v*.5+.5)))
        for a in(0,2.1,4.2): c.leaf(T,0,0,a,7.2,2.9,(112,190,168,k))
REC.update({'n_pop':((142,220,206),poppies),'n_mist':((236,237,226),mist)});ALT.update({'n_pop':(0,(154,228,214),.6),'n_mist':(0,(228,233,221),.6)})
