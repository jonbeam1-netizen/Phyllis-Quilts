"""Winter quilts, drawn from scratch from her photos: 23 and 24 the two peppermint tree sisters, 25 the Santas, 26 the blue and lime sampler."""
import math,numpy as np
from PIL import Image,ImageDraw
from fabrics import cloth,REC,ALT,TAU,dots,curls,sprigs,leaves,specks,marble,oval,blob
from pieced import Top
R4=[lambda x,y:(x,y),lambda x,y:(-y,x),lambda x,y:(-x,-y),lambda x,y:(y,-x)]          # quarter turns round a block's middle
class Quilt:                                                         # real inches in, picture out; the long side becomes 2000 px
    E=.8                                                             # the trim covers this much, so the outside border is drawn that much wider
    def __init__(s,w,h,seed): s.w,s.h=w,h;s.z=100/(max(w,h)+2*s.E);s.t=Top((w+2*s.E)*s.z,(h+2*s.E)*s.z,seed);s.R=s.t.R
    def p(s,pts,f,o=(0,0),T=None,turn=None): s.t.poly([((o[0]+a+s.E)*s.z,(o[1]+b+s.E)*s.z) for a,b in ([T(*q) for q in pts] if T else pts)],f,turn)
    def b(s,x,y,w,h,f,o=(0,0),T=None,turn=None): s.p([(x,y),(x+w,y),(x+w,y+h),(x,y+h)],f,o,T,turn)
    def frame(s,d,t,f,corner=None):                                  # a border with straight joins: sides between top and bottom, or corner squares
        W,H=s.w,s.h;q=0
        if d==0: q=s.E
        for y in(d-q,H-d-t): s.b(d+t,y,W-2*d-2*t,t+q,f) if corner else s.b(d-q,y,W-2*d+2*q,t+q,f)
        for x in(d-q,W-d-t): s.b(x,d+t,t+q,H-2*d-2*t,f)
        if corner: [s.b(x,y,t+q,t+q,corner) for x in(d-q,W-d-t) for y in(d-q,H-d-t)]
    def done(s): return s.t.done()
# ---------- small shapes for the prints
def holly(c,T,a,l,w,col,vein=None,x=0,y=0):                           # a prickly holly leaf from (x,y) in direction a
    P=[(0,0),(.14,.3),(.2,.52),(.32,.36),(.46,.42),(.52,.6),(.64,.36),(.76,.3),(.82,.42),(.9,.16),(1,0)];P=P+[(u,-v) for u,v in P[-2:0:-1]];co,si=math.cos(a),math.sin(a);G=lambda u,v:(x+u*l*co-v*w*si,y+u*l*si+v*w*co)
    c.poly(T,[G(u,v) for u,v in P],col)
    if vein: c.line(T,[G(.05,0),G(.88,0)],vein,max(1,w*.07))
def fern(c,T,a,l,col,w=1.6,x=0,y=0,n=5):
    co,si=math.cos(a),math.sin(a);c.line(T,[(x,y),(x+l*co,y+l*si)],col,w)
    for i in range(1,n+1):
        u=i/(n+.6);q=l*.34*(1.15-u)
        for f in(-1,1): c.line(T,[(x+l*u*co,y+l*u*si),(x+l*u*co+q*math.cos(a+f*.8),y+l*u*si+q*math.sin(a+f*.8))],col,w)
def mottle(c,cols,r,n,a=70):                                          # soft overlapping blobs, like hand-dyed cotton
    for _ in range(n):
        x,y=c.R.random(2)*2048;q=r*c.R.uniform(.4,1.3);c.poly(c.at(x,y),oval(q,q*c.R.uniform(.45,.9),c.R.random()*TAU,14,.14,c.R.random()*TAU),tuple(cols[c.R.integers(len(cols))])+(a,))
# ---------- 23, 24: peppermint trees
def hollyprint(c):                                                   # moss and lime ground, painted leaves, frosty sprigs, dark holly and berries
    mottle(c,[(168,188,108),(116,142,74),(182,200,130),(98,126,66),(138,164,88)],50,520,95);pick=lambda *k:k[c.R.integers(len(k))]
    for x,y,_ in c.spots(50,5000):                                   # big soft brush-stroke leaves
        T=c.at(x,y);a=c.R.random()*TAU;l=c.R.uniform(58,84);g=pick((186,204,130),(112,140,72),(94,122,62),(152,176,96),(172,194,114));X,Y=-l/2*math.cos(a),-l/2*math.sin(a);c.leaf(T,X,Y,a,l,l*.5,(*g,210))
        for d in(-.2,0,.2): c.leaf(T,X+4*math.cos(a),Y+4*math.sin(a),a+d,l*.8,3.4,(*pick((206,222,150),(82,114,50),(196,214,134)),170))
    for x,y,_ in c.spots(74,4000):                                   # frosty sprigs
        T=c.at(x,y);a=c.R.random()*TAU
        for d in(-.75,-.25,.25,.75): fern(c,T,a+d,c.R.uniform(30,42),(192,210,200,190),2,n=6)
        for u,v in c.R.uniform(-24,24,(9,2)): c.dot(T,u,v,2.2,(214,226,218,210))
    for x,y,_ in c.spots(52,4000):                                   # holly
        T=c.at(x,y);a=c.R.random()*TAU;k=c.R.random()
        for d in(0,2.3) if k<.55 else (0,1.7,3.9) if k<.8 else (0,): holly(c,T,a+d,c.R.uniform(20,30),14,pick((48,86,44),(66,104,50),(38,72,42),(84,118,58)))
        if k<.72:
            for d in(.6,1.7,2.8,4.1)[:c.R.integers(3,5)]: X,Y=7.5*math.cos(a+d+2.4),7.5*math.sin(a+d+2.4);c.dot(T,X,Y,4.3,(156,48,46));c.dot(T,X-1.1,Y-1.2,1.3,(200,108,96))
def darkstars(c):                                                    # almost black with olive clouds and gold specks
    mottle(c,[(76,82,58),(88,92,64),(26,34,28),(20,28,24),(64,72,52)],30,900,85)
    for x,y,_ in c.spots(20,1500):
        r=c.R.choice([1.2,1.6,2.1,2.9],p=[.35,.35,.2,.1]);q=c.R.uniform(.55,1);c.dot(c.at(x,y),0,0,r*2,(140,134,84,50));c.dot(c.at(x,y),0,0,r,(int(212*q),int(198*q),int(142*q)))
def pinhead(c,cols,gap):                                             # a very sparse little dot
    for x,y,_ in c.spots(gap,4000): c.dot(c.at(x,y),0,0,2.9,cols[c.R.integers(len(cols))])
REC.update({
 'n_white':((246,246,243),lambda c:None),'n_red':((154,24,34),lambda c:mottle(c,[(176,36,44),(126,14,26),(164,30,40)],24,700,80)),
 'n_peach':((238,207,186),lambda c:pinhead(c,[(126,112,66),(176,72,62),(126,112,66)],52)),'n_mint':((188,227,180),lambda c:pinhead(c,[(64,110,60),(178,52,56),(64,110,60)],58)),
 'n_pale':((190,216,186),lambda c:(mottle(c,[(204,224,198),(174,200,170)],22,600,70),specks(c,[(214,230,208),(172,198,168),(210,228,206)],2.6,9),curls(c,(216,232,210),9,22,1.8))),
 'n_forest':((48,84,62),lambda c:mottle(c,[(64,106,80),(34,64,48),(54,94,70),(40,74,54)],13,2600,85)),'n_night':((44,54,42),darkstars),
 'n_olive':((106,122,52),lambda c:mottle(c,[(130,146,68),(84,100,40),(118,134,58),(94,112,46)],22,1300,80)),'n_holly':((142,172,82),hollyprint),
 'n_bark':((86,66,56),lambda c:(marble(c,[(116,92,70),(54,38,30),(66,48,38)],2600),specks(c,[(176,150,112),(140,112,82)],1.5,17))),
})
ALT.update({'n_white':(0,(240,241,240),.5),'n_red':(0,(140,12,26),.7),'n_forest':(0,(36,68,50),.8),'n_olive':(0,(88,106,40),.8),'n_peach':(0,(246,220,204),.6),'n_mint':(0,(190,236,190),.6)})
GREEN=dict(M='n_pale',D='n_forest',K='n_night',L='n_holly',O='n_olive')
# the greens of every tree from tip to trunk, read off the photo row by row (M pale mint, D forest, K nearly black, L holly print, O olive)
LEFT='MDKLO DMOLK/KLMOD OLMKD/KDLOM MODKL/LMODK LDKMO/KOLDM OKDML';RIGHT='LOMKD OMKDL/MDOLK DMOLK/DKLOM ODLKM/LKDMO KLDOM/KOMDL MLKOD'
def peppermint(trees,inner,outer,seed):
    q=Quilt(60,72,seed);R=q.R;q.frame(0,4,outer,'n_forest');q.frame(4,2,inner);rows=[r.split() for r in trees.split('/')]
    for j in range(5):
        for i in range(4):
            o=(6+12*i+6,6+12*j+6)
            if (i+j)%2==0:                                           # peppermint
                for T in R4:
                    q.b(-6,-6,3,3,'n_white',o,T);q.p([(-6,-6),(-3.35,-6),(-6,-3.35)],'n_mint',o,T)
                    q.b(-3,-6,6,3,'n_white',o,T);q.p([(0,-6),(3,-3),(-3,-3)],'n_peach',o,T)
                    q.b(-3,-3,3,3,'n_white',o,T);q.p([(-3,-3),(0,-3),(0,0)],'n_red',o,T)
            else:                                                    # tree: five bands and a trunk, 2 inches each
                for k,(g,w) in enumerate(zip(rows[j][i//2],(4.2,6.2,8.2,10.3,10.3))):
                    y=-6+2*k;w+=R.uniform(-.1,.1);d=R.uniform(-.06,.06);a,b=d-w/2,d+w/2;c1,c2=(a+2.05,b-2.05)
                    if k==0: c1=c2=d
                    q.p([(-6,y),(c1,y),(a,y+2),(-6,y+2)],'n_white',o);q.p([(c2,y),(6,y),(6,y+2),(b,y+2)],'n_white',o);q.p([(c1,y),(c2,y),(b,y+2),(a,y+2)],GREEN[g],o)
                q.b(-6,4,4.95,2,'n_white',o);q.b(1.05,4,4.95,2,'n_white',o);q.b(-1.05,4,2.1,2,'n_bark',o)
    return q.done()
def candystripe():                                                   # red and white, 1.24 inches from red to red
    n=8;im=Image.new('RGB',(512,40),(248,247,244));d=ImageDraw.Draw(im)
    for i in range(n): d.rectangle((i*64,0,i*64+31,40),fill=(186,24,38))
    return n*1.24/50,im
def candy(c,T,r,red=(186,24,40)):
    c.dot(T,0,0,r*1.07,(150,170,150));c.dot(T,0,0,r,(250,248,244))
    for i in range(6): a=i*TAU/6;c.poly(T,[(r*u*math.cos(a+u*.9),r*u*math.sin(a+u*.9)) for u in np.linspace(0,1,9)]+[(r*math.cos(a+.9+v),r*math.sin(a+.9+v)) for v in np.linspace(0,.52,5)]+[(r*u*math.cos(a+u*.9+.52),r*u*math.sin(a+u*.9+.52)) for u in np.linspace(1,0,9)],red)
def back23(c):                                                       # peppermints and holly on mint
    b=c.spots(104)
    for x,y,_ in b:
        T=c.at(x,y,c.R.random()*TAU)
        if c.R.random()<.55: candy(c,T,29*c.R.uniform(.85,1.1))
        else:
            for a in(.1,2.2,4.3): holly(c,T,a,44,26,(38,98,58) if a>1 else (112,140,56),(150,190,130),5*math.cos(a),5*math.sin(a))
            for a in(1.1,3.2,5.3): c.dot(T,8*math.cos(a),8*math.sin(a),6.5,(186,24,40));c.dot(T,8*math.cos(a)-2,8*math.sin(a)-2,1.8,(246,170,160))
    for x,y,_ in c.spots(28,pre=[(a,q,98) for a,q,_ in b]): c.dot(c.at(x,y),0,0,c.R.choice([2.2,3.2]),(250,252,248) if c.R.random()<.7 else (186,24,40))
def back24(c):                                                       # little trees and peppermints on forest green
    b=c.spots(108)
    for x,y,_ in b:
        T=c.at(x,y,c.R.uniform(-.45,.45));k=c.R.random();z=c.R.uniform(.85,1.1)
        if k<.6:
            g=[(196,222,190),(150,186,86),(126,146,62),(232,240,230)][c.R.integers(4)];c.poly(T,[(-4*z,30*z),(4*z,30*z),(4*z,42*z),(-4*z,42*z)],(150,112,80))
            for u,w,h in((-36,15,18),(-22,21,20),(-6,27,20),(10,32,21)): c.poly(T,[(0,(u-4)*z),(w*z,(u+h)*z),(-w*z,(u+h)*z)],g)
        else: candy(c,T,25*z)
    for x,y,_ in c.spots(24,pre=[(a,q,100) for a,q,_ in b]): c.dot(c.at(x,y),0,0,c.R.choice([1.6,2.4,3.4]),(220,234,222))
# ---------- 25: Santa, 4 x 4 pieced faces with holly leaves and berries between them
def frond(c,T,a,l,cols,x=0,y=0,n=5,w=.3,both=True):                   # a painted sprig: slim leaves in pairs along a stem
    co,si=math.cos(a),math.sin(a);c.line(T,[(x,y),(x+l*co,y+l*si)],cols[0],1.1)
    for i in range(n):
        u=.12+i*.8/n;q=l*.42*(1.1-.5*u)
        for f in(-1,1) if both else (1 if i%2 else -1,): c.leaf(T,x+l*u*co,y+l*u*si,a+f*.62,q,q*w,cols[c.R.integers(len(cols))])
    c.leaf(T,x+l*.9*co,y+l*.9*si,a,l*.3,l*.3*w,cols[0])
def berrysprigs(c):                                                  # the wide border: cream with little red berries, twigs and soft sprigs
    soft=[((186,192,150),(200,202,164)),((172,188,186),(190,202,198)),((198,192,142),(182,178,126)),((196,204,184),(178,190,170))];deep=[((112,126,82),(136,146,96)),((94,112,88),(120,136,108)),((138,140,84),(158,156,100))];red=[(162,58,62),(176,74,72),(144,46,56),(118,52,60)]
    for x,y,_ in c.spots(27,9000): frond(c,c.at(x,y),c.R.random()*TAU,c.R.uniform(36,54),soft[c.R.integers(4)],w=.17,n=5)
    B=c.spots(82,5000)
    for x,y,_ in c.spots(33,8000,pre=[(a,b,38) for a,b,_ in B]):
        T=c.at(x,y);a=c.R.random()*TAU;k=c.R.random()
        if k<.62: frond(c,T,a,c.R.uniform(18,28),deep[c.R.integers(3)],n=3,w=.28)
        else:                                                        # brown twig with berries
            c.line(T,[(0,0),(13*math.cos(a),13*math.sin(a)),(27*math.cos(a+.22),27*math.sin(a+.22))],(104,74,66),1.5)
            for i in range(5): u=5+i*5.5;v=a+(.75 if i%2 else -.75)*.45;c.dot(T,u*math.cos(v),u*math.sin(v),c.R.uniform(1.9,2.8),red[c.R.integers(4)])
    for x,y,_ in B:
        T=c.at(x,y);a=c.R.random()*TAU;c.line(T,[(0,0),(19*math.cos(a),19*math.sin(a)),(26*math.cos(a+.35),26*math.sin(a+.35))],(116,96,88),1.5)
        for u,v in c.R.normal(0,6.2,(13,2)): c.dot(T,u,v,c.R.uniform(2.3,3.5),red[c.R.integers(3)])
        for u,v in c.R.normal(0,4,(3,2)): c.dot(T,u,v,1.2,(238,206,190))
    for x,y,_ in c.spots(21,9000): 
        if c.R.random()<.75: c.dot(c.at(x,y),0,0,c.R.uniform(1.7,3),red[c.R.integers(4)])
def calico(c,star,leaf,bit,solid=True):                               # tiny flowers, hooked leaves and dots, as on the brim and the blue leaves
    P=c.spots(20,14000)
    for i,(x,y,_) in enumerate(P):
        T=c.at(x,y,c.R.random()*TAU);k=c.R.random()
        if k<.27 and solid: c.poly(T,[((7.8 if j%2==0 else 4.3)*math.cos(j*math.pi/6),(7.8 if j%2==0 else 4.3)*math.sin(j*math.pi/6)) for j in range(12)],star);c.dot(T,0,0,1.5,(222,196,178))
        elif k<.55:
            for j in range(4):
                a=j*TAU/4
                for f in(-.32,.32): c.dot(T,5.6*math.cos(a+f),5.6*math.sin(a+f),1.9,star)
                c.line(T,[(0,0),(4.5*math.cos(a+TAU/8),4.5*math.sin(a+TAU/8))],leaf,1.3)
        else: c.line(T,[(5.6*math.cos(t),5.6*math.sin(t)) for t in np.linspace(.2,3.6,9)],leaf,3.4);c.dot(T,1,.6,2.4,leaf)
    for x,y,_ in c.spots(8,12000,pre=[(a,b,16) for a,b,_ in P]): c.dot(c.at(x,y),0,0,1.6,bit)
def scrollgreen(c,dark,light): mottle(c,[light,dark],20,420,60);curls(c,dark,17,35,2.3);curls(c,dark,8,22,1.6);leaves(c,0,9,4,24,[light,tuple(min(255,v+26) for v in light)])
def tonal(c,lo,hi,r=22): mottle(c,[lo,hi],r,900,75);specks(c,[lo,hi],1.8,13)
def pindot(c,col,r,gap): dots(c,col,r,gap)
def openrings(c):                                                    # the hat: small open rings
    for x,y,_ in c.spots(42,4000): c.line(c.at(x,y),[(3.6*math.cos(t),3.6*math.sin(t)) for t in np.linspace(0,TAU,16)],(196,140,142),1.4)
REC.update({
 'n_beard':((243,242,238),lambda c:None),'n_snow':((243,244,243),lambda c:pindot(c,(222,225,228),1.7,20)),'n_border':((243,240,229),berrysprigs),
 'n_grey':((141,143,152),lambda c:pindot(c,(218,221,226),1.9,23)),'n_hat':((112,42,52),openrings),'n_brim':((243,239,224),lambda c:calico(c,(108,44,52),(92,90,66),(150,144,126))),
 'n_skin':((230,203,176),lambda c:mottle(c,[(238,216,192),(218,186,156),(234,206,180)],30,380,70)),'n_nose':((206,150,112),lambda c:mottle(c,[(220,168,130),(192,134,96)],24,420,75)),
 'n_cheek':((224,178,180),lambda c:mottle(c,[(234,196,196),(212,160,166)],24,420,75)),'n_coal':((44,42,48),lambda c:None),'n_vein':((203,207,208),lambda c:marble(c,[(214,217,218),(192,197,199)],1500)),
 'n_bd':((116,32,44),lambda c:mottle(c,[(132,42,54),(98,24,36)],14,1300,80)),'n_bm':((148,46,54),lambda c:mottle(c,[(164,60,66),(130,34,44)],14,1300,80)),'n_bb':((178,58,56),lambda c:(mottle(c,[(196,78,72),(158,44,46)],14,1300,80),specks(c,[(224,128,112)],1.4,20))),
 'n_lb':((62,116,70),lambda c:tonal(c,(50,100,60),(84,136,90))),'n_lf':((58,92,64),lambda c:tonal(c,(46,78,54),(72,106,76))),'n_lg':((62,98,66),lambda c:marble(c,[(54,86,54),(80,114,76)],3200)),
 'n_le':((46,80,62),lambda c:tonal(c,(32,62,48),(74,108,86),17)),'n_lk':((46,60,48),lambda c:(mottle(c,[(34,46,38),(62,76,60)],20,700,80),pindot(c,(150,160,136),1.6,19))),'n_lo':((120,130,84),lambda c:tonal(c,(102,112,68),(140,150,102))),
 'n_lp':((56,90,78),lambda c:pindot(c,(206,222,212),1.8,20)),'n_ls':((80,136,84),lambda c:scrollgreen(c,(42,90,56),(116,168,110))),'n_lw':((178,196,198),lambda c:calico(c,(122,62,70),(92,96,88),(126,148,152),False)),
})
ALT.update({'n_beard':(0,(236,235,231),.5),'n_snow':(0,(238,239,239),.5),'n_border':(0,(236,234,222),.6),'n_grey':(0,(134,136,146),.6),'n_hat':(0,(98,30,40),.8),'n_coal':(0,(34,32,38),.6),'n_lb':(0,(52,102,60),.6)})
# read off the photo. Three berries at each crossing: which side the pair is on (T op, B ottom, L eft, R ight), the pair, then the single one (d dark, m middle, b bright red)
BERRIES='Tmdb Tbdm Lddb Ldbd Bbdd/Rddb Lmdd Rdmb Rdmd Ldmb/Rmdd Rdmd Ldbd Rbdd Rmmd/Bddd Tmdd Bmmb Lbdd Tmbd/Bdbd Lddm Lmdd Tdmd Lbdd'
# leaves. ROWS: the five rows of lying leaves, a pair over each Santa; COLS: the five columns of standing leaves, a pair (upper, lower) beside each Santa
ROWS='bf os kg es/fs pg be sg/og ps ef eb/sf fs gb gf/sp gf fb sg';COLS='wg eb ws gw/bw wk gw wg/wo bw we ew/gw ws bw wf/gw ew pf wb'
def santa():
    S,D,G,B=16,1,4.7,4.3;P=S+2*D+G;W=4*P+G+2*B;q=Quilt(W,W,25);R=q.R;q.frame(0,B,'n_border')
    def leaf(o,T,f):                                                 # lying leaf 7.95 x 4.7, T stands it up
        L,m,v=7.95,G/2,.27;a,b=R.uniform(-.1,.1,2);c=2.1;f='n_l'+f
        q.p([(0,m-v+a),(c,0),(L-c,0),(L,m-v+b)],f,o,T);q.p([(0,m+v+a),(c,G),(L-c,G),(L,m+v+b)],f,o,T);q.p([(0,m-v+a),(L,m-v+b),(L,m+v+b),(0,m+v+a)],'n_vein',o,T)
    def pair(o,T,fs): q.b(0,0,9,G,'n_snow',o,T);q.b(9,0,9,G,'n_snow',o,T);[leaf((o[0]+T(x,0)[0],o[1]+T(x,0)[1]),T,f) for x,f in((.35,fs[0]),(9.7,fs[1]))]
    A,U=(lambda x,y:(x,y)),(lambda x,y:(y,x))
    for j,row in enumerate(BERRIES.split('/')):
        for i,c in enumerate(row.split()):
            o=(B+i*P,B+j*P);q.b(0,0,G,G,'n_snow',o)
            for (x,y),f in zip(((1.17,1.14),(1.17,3.56),(3.5,2.35)),c[1:]):
                x,y={'L':(x,y),'R':(G-x,y),'T':(y,x),'B':(y,G-x)}[c[0]];x+=R.uniform(-.07,.07);y+=R.uniform(-.07,.07);h,k=1.08,.62;q.b(x-h,y-h,2*h,2*h,'n_snow',o);z=R.uniform(-.04,.04)
                q.p([(x-h+k+z,y-h),(x+h-k,y-h),(x+h,y-h+k),(x+h,y+h-k+z),(x+h-k,y+h),(x-h+k,y+h),(x-h,y+h-k),(x-h,y-h+k)],'n_b'+f,o)
    for j,row in enumerate(ROWS.split('/')):
        for i,c in enumerate(row.split()): pair((B+G+i*P,B+j*P),A,c)
    for i,col in enumerate(COLS.split('/')):
        for j,c in enumerate(col.split()): pair((B+i*P,B+G+j*P),U,c)
    for i in range(4):
        for j in range(4):
            o=(B+G+i*P,B+G+j*P);q.b(0,0,S+2,D,'n_snow',o);q.b(0,S+D,S+2,D,'n_snow',o);q.b(0,D,D,S,'n_snow',o);q.b(S+D,D,D,S,'n_snow',o);face(q,(o[0]+D,o[1]+D))
    return q.done()
def face(q,o):                                                       # her Santa, piece by piece, on a 16 inch square
    p=lambda pts,f:q.p(pts,'n_'+f,o);b=lambda x0,y0,x1,y1,f:q.b(x0,y0,x1-x0,y1-y0,'n_'+f,o)
    b(0,0,16,2.1,'grey');b(0,14.1,16,16,'grey');b(0,2.1,1.3,14.1,'grey');b(14.8,2.1,16,14.1,'grey')
    p([(2.95,2.1),(13.3,2.1),(14.8,3.6),(14.8,8.85),(13.95,9.7),(12,7.75),(12,4.15),(1.3,4.15),(1.3,3.75)],'hat');p([(1.3,2.1),(2.95,2.1),(1.3,3.75)],'grey');p([(13.3,2.1),(14.8,2.1),(14.8,3.6)],'grey')
    b(1.3,4.15,12,5.75,'brim');b(1.3,5.75,2.4,9.8,'beard');p([(12,7.75),(13.95,9.7),(12,9.7)],'grey');p([(14.8,8.85),(14.8,9.7),(13.95,9.7)],'grey')   # the hat folds down to a point
    p([(12,7.75),(13,8.75),(13,9.8),(12,9.8)],'beard')
    b(2.4,5.75,12,6.3,'skin');b(2.4,6.3,3.8,6.9,'skin');b(3.8,6.3,5.4,6.9,'beard');b(5.4,6.3,9.1,6.9,'skin');b(9.1,6.3,10.7,6.9,'beard');b(10.7,6.3,12,6.9,'skin')
    b(2.4,6.9,3,9.8,'skin');b(3,6.9,5.1,8.35,'skin');b(3,8.35,5.1,9.8,'cheek');b(5.1,6.9,6.7,9.8,'skin');b(6.7,6.9,7.8,9.8,'nose');b(7.8,6.9,9.4,9.8,'skin');b(9.4,6.9,11.5,8.35,'skin');b(9.4,8.35,11.5,9.8,'cheek');b(11.5,6.9,12,9.8,'skin')
    b(4.55,7.12,5.1,7.76,'coal');b(9.4,7.12,9.95,7.76,'coal')
    b(1.3,9.8,6.45,14.1,'beard');b(6.45,9.8,8.05,10.8,'beard');b(6.45,10.8,8.05,11.35,'coal');b(6.45,11.35,8.05,14.1,'beard');b(8.05,9.8,13,14.1,'beard')
    p([(1.3,12.6),(2.8,14.1),(1.3,14.1)],'grey');p([(13,12.8),(13,14.1),(11.7,14.1)],'grey');b(13,11.65,14.8,14.1,'grey');b(12.95,9.7,14.8,11.65,'brim')
def redgreen():                                                      # the trim changes between maroon and green, once round the quilt from the upper left corner
    n=2048;im=np.zeros((40,n,3));D,E=np.array((120,32,42.)),np.array((44,84,52.));side=n/4;R=np.random.default_rng(3)
    for a,c in((0,D),(.13,E),(.5,D),(.93,E),(1.2,D),(1.72,E),(2.12,D),(2.58,E),(3.1,D),(3.62,E),(3.93,D)): im[:,int(a*side):]=c     # top, right, bottom (right to left), left (upwards)
    im*=1+R.normal(0,.05,(40,n,1));return 4*105/50,Image.fromarray(im.clip(0,255).astype('uint8'))
def back25(c):                                                       # holly sprigs on the red of the hats
    b=c.spots(86)
    for x,y,_ in b:
        T=c.at(x,y,c.R.random()*TAU);k=c.R.random();g=[(74,142,76),(122,136,76),(150,178,140)][c.R.integers(3)]
        for a in(0,2.1,4.2) if k<.5 else (.5,2.6): holly(c,T,a,36,21,g,(196,214,180),4*math.cos(a),4*math.sin(a))
        for a in(1.05,3.15,5.25): c.dot(T,7*math.cos(a),7*math.sin(a),5.6,(243,236,220));c.dot(T,7*math.cos(a)+1,7*math.sin(a)+1,3.6,(222,196,178))
    for x,y,_ in c.spots(27,pre=[(a,q,84) for a,q,_ in b]):
        T=c.at(x,y,c.R.random()*TAU);c.line(T,[(4.6*math.cos(t),4.6*math.sin(t)) for t in np.linspace(0,TAU,16)],(206,150,150),1.6)
# ---------- 26: blue and lime sampler, twelve different blocks of 12 x 12 inches
def medallions(c):                                                   # Spanish-tile print: rosettes and little crossed tiles, turn about
    n=18;g=1024/n;Cr,Na,Bl,Aq,Li=(248,245,236),(38,34,72),(70,96,178),(74,184,196),(162,180,66)
    for i in range(n):
        for j in range(n):
            T=c.at((i+.5)*g*2,(j+.5)*g*2)
            if (i+j)%2:                                              # crossed tile
                q=g*.36;c.poly(T,[(q*u,q*v) for u,v in((-1,-1),(-.3,-.62),(0,-.95),(.3,-.62),(1,-1),(.62,-.3),(.95,0),(.62,.3),(1,1),(.3,.62),(0,.95),(-.3,.62),(-1,1),(-.62,.3),(-.95,0),(-.62,-.3))],Cr)
                for a in(0,TAU/4): c.line(T,[(-q*.55*math.cos(a),-q*.55*math.sin(a)),(q*.55*math.cos(a),q*.55*math.sin(a))],Bl,2.6)
            else:
                k='024135203514230415'[(i*7+j*5+(i*j)//4)%18];k=int(k);r=g*.68;c.dot(T,0,0,r,Cr)
                for a in np.arange(26)*TAU/26: c.dot(T,r*.91*math.cos(a),r*.91*math.sin(a),1.25,Na)
                if k<3:                                              # four scrolled leaves on navy, aqua or blue
                    f,l=((Na,Na),(Aq,Bl),(Bl,Na))[k];c.dot(T,0,0,r*.82,f)
                    for a in np.arange(4)*TAU/4+TAU/8: c.dot(T,r*.41*math.cos(a),r*.41*math.sin(a),r*.37,Cr)
                    c.dot(T,0,0,r*.3,Cr)
                    for a in np.arange(4)*TAU/4+TAU/8:               # a curl in every leaf, a dart between them
                        X,Y=r*.36*math.cos(a),r*.36*math.sin(a);c.line(T,[(X+r*.12*math.cos(t+a),Y+r*.12*math.sin(t+a)) for t in np.linspace(0,TAU,14)],l,3)
                        for d in(-.6,.6): c.leaf(T,r*.5*math.cos(a+d*.3),r*.5*math.sin(a+d*.3),a+d*1.3,r*.2,r*.1,l)
                        c.leaf(T,r*.78*math.cos(a+TAU/8),r*.78*math.sin(a+TAU/8),a+TAU/8+math.pi,r*.4,r*.1,f)
                    c.dot(T,0,0,r*.09,Li)
                elif k==3:                                           # lime sunflower with an aqua heart
                    for a in np.arange(12)*TAU/12: c.leaf(T,r*.3*math.cos(a),r*.3*math.sin(a),a,r*.56,r*.3,Li)
                    c.dot(T,0,0,r*.36,Cr);c.dot(T,0,0,r*.27,Aq);c.dot(T,0,0,r*.13,Cr)
                elif k==4:                                           # ring of navy diamonds
                    for a in np.arange(8)*TAU/8: X,Y=r*.68*math.cos(a),r*.68*math.sin(a);c.poly(T,[(X+r*.15*math.cos(a+t),Y+r*.15*math.sin(a+t)) for t in(0,TAU/4,TAU/2,TAU*.75)],Na);c.leaf(T,r*.24*math.cos(a+TAU/16),r*.24*math.sin(a+TAU/16),a+TAU/16,r*.42,r*.22,Li)
                    c.dot(T,0,0,r*.3,Na);c.dot(T,0,0,r*.19,Cr);c.dot(T,0,0,r*.09,Bl)
                else:                                                # navy star flower
                    for a in np.arange(10)*TAU/10: c.leaf(T,r*.22*math.cos(a),r*.22*math.sin(a),a,r*.62,r*.36,Na)
                    c.dot(T,0,0,r*.42,Cr);c.line(T,[(r*.33*math.cos(t),r*.33*math.sin(t)) for t in np.linspace(0,TAU,22)],Bl,2.2)
                    for a in np.arange(8)*TAU/8: c.dot(T,r*.2*math.cos(a),r*.2*math.sin(a),2,Bl)
def lattice(c):                                                      # little navy diamonds in a yellow-green lattice
    n=42;g=2048/n;d=c.d
    for i in range(-n,2*n):
        for f in(1,-1): d.line([(i*g,0),(i*g+2048*f,2048)],fill=(218,208,122),width=7)
    for j in range(2*n+1):
        for i in range(n+1):
            x,y=(i+(.5 if j%2==0 else 0))*g,j*g/2
            for q,k in((12,(62,58,82)),(7.6,(168,190,194))): d.polygon([(x,y-q*1.12),(x+q*.92,y),(x,y+q*1.12),(x-q*.92,y)],fill=k)
def linen(c):                                                        # olive with a scratchy woven look
    for k,w in(((88,108,32),2.6),((152,168,70),2.2),((62,80,26),1.7),((132,150,52),2.6),((58,74,26),1.3)):
        for _ in range(1700):
            x,y=c.R.random(2)*2048;l=c.R.uniform(10,74);b=c.R.normal(0,.8);h=c.R.random()<.56;P=[(-l,-b),(0,b*.4),(l,b)] if h else [(-b,-l*.7),(b*.4,0),(b,l*.7)]
            for t in c.at(x,y): c.d.line(t(P),fill=(*k,185),width=max(1,round(w*c.R.uniform(.7,1.6))))
def limeflowers(c):                                                  # tone on tone line-drawn daisies
    mottle(c,[(196,208,100),(172,188,72)],40,240,60);L=(140,158,48);P=c.spots(47,7000)
    for x,y,_ in P:
        T=c.at(x,y);a0=c.R.random()*TAU;r=c.R.uniform(19,28);m=c.R.integers(5,8);k=c.R.random()
        if k<.16: c.flower(T,0,0,r*.55,5,(158,176,56),(170,186,70),a0,w=.8);continue
        for i in range(m):
            a=a0+i*TAU/m;u=np.linspace(0,1,12);h=np.sin(np.pi*u**1.35)*r*.27;Q=[(r*(.2+.8*t),-q) for t,q in zip(u,h)]+[(r*(.2+.8*t),q) for t,q in zip(u[::-1],h[::-1])];c.line(T,[(p*math.cos(a)-q*math.sin(a),p*math.sin(a)+q*math.cos(a)) for p,q in Q],L,1.6)
        c.dot(T,0,0,r*.13,L)
    for x,y,_ in c.spots(20,5000,pre=[(a,b,50) for a,b,_ in P]): c.dot(c.at(x,y),0,0,2.4,L)
def skyswirl(c):                                                     # hand-dyed sky with hair-fine white curls
    mottle(c,[(150,184,228),(112,154,212),(140,176,224)],52,300,70)
    for x,y,_ in c.spots(46,4000):
        f=c.R.choice([-1,1]);T=c.at(x,y,c.R.random()*TAU);r=c.R.uniform(16,30);c.line(T,[(a,b*f) for a,b in [(r*(1-i/30)*math.cos(i*.24),r*(1-i/30)*math.sin(i*.24)) for i in range(26)]],(186,208,238,150),1.1)
REC.update({
 'n_sky':((128,168,220),skyswirl),'n_bright':((18,108,172),lambda c:mottle(c,[(34,126,188),(10,92,156),(26,116,180)],44,360,75)),'n_lime':((190,198,86),limeflowers),
 'n_lattice':((249,235,196),lattice),'n_linen':((124,136,48),linen),'n_tile':((156,174,66),medallions),
})
ALT.update({'n_sky':(0,(144,180,226),.7),'n_bright':(0,(12,94,160),.7),'n_lime':(0,(200,206,98),.6),'n_lattice':(0,(248,236,194),.3),'n_linen':(0,(108,120,38),.8),'n_tile':(0,(164,182,74),.4)})
TWELVE=[lambda x,y:(x,y),lambda x,y:(12-y,x),lambda x,y:(12-x,12-y),lambda x,y:(y,12-x)]
def blocks(q):                                                       # s sky, b bright blue, l lime, y yellow lattice, o olive linen, m medallions
    F=dict(s='n_sky',b='n_bright',l='n_lime',y='n_lattice',o='n_linen',m='n_tile')
    def tools(o): return (lambda f,*pts,T=None:q.p(pts,F[f],o,T)),(lambda f,x,y,w,h,T=None:q.b(x,y,w,h,F[f],o,T))
    def cards(p,b):                                                  # card trick: four cards, each tucked under the next
        for k,T in enumerate(TWELVE): f,g='yoml'[k],'omly'[k];p('s',(0,0),(4,0),(0,4),T=T);p(f,(4,0),(4,4),(0,4),T=T);p('s',(4,0),(8,0),(6,2),T=T);p(f,(4,0),(8,4),(4,4),T=T);p(g,(8,0),(8,4),(6,2),T=T);p(f,(4,4),(8,4),(6,6),T=T)
    def star(p,b):                                                   # star with a turning diamond
        for k,T in enumerate(TWELVE): b('s',0,0,3,3,T=T);p('s',(3,0),(9,0),(6,3),T=T);p('m',(3,0),(6,3),(3,3),T=T);p('m',(9,0),(9,3),(6,3),T=T);p('b',(3,3),(6,3),(3,6),T=T);p('lo'[k%2],(6,3),(6,6),(3,6),T=T)
    def rails(p,b):                                                  # square in a square corners, two-strip sides
        b('m',4,4,4,4)
        for T in TWELVE: p('y',(2,0),(4,2),(2,4),(0,2),T=T);p('l',(0,0),(2,0),(0,2),T=T);p('l',(4,2),(4,4),(2,4),T=T);p('b',(2,0),(4,0),(4,2),T=T);p('b',(0,2),(2,4),(0,4),T=T);b('o',4,0,4,2,T=T);b('s',4,2,4,2,T=T)
    def paws(p,b):                                                   # four bear paws
        for k,T in enumerate(TWELVE):
            f='oybl'[k];b('s',0,0,2,2,T=T);b(f,2,2,4,4,T=T)
            for x in(2,4): p('s',(x,0),(x+2,0),(x+2,2),T=T);p(f,(x,0),(x+2,2),(x,2),T=T);p('s',(0,x),(2,x+2),(0,x+2),T=T);p(f,(0,x),(2,x),(2,x+2),T=T)
    def nines(p,b):                                                  # nine-patches and snowballs
        for x,y in((0,0),(6,6)): [b('om'[(i+j)%2],x+2*i,y+2*j,2,2) for i in range(3) for j in range(3)]
        for x,y in((6,0),(0,6)):
            p('s',(x+2,y),(x+4,y),(x+6,y+2),(x+6,y+4),(x+4,y+6),(x+2,y+6),(x,y+4),(x,y+2));p('y',(x,y),(x+2,y),(x,y+2));p('l',(x+4,y),(x+6,y),(x+6,y+2));p('y',(x+6,y+4),(x+6,y+6),(x+4,y+6));p('l',(x,y+4),(x+2,y+6),(x,y+6))
    def ring(p,b):                                                   # hourglass sides round a sky blue middle
        b('s',4,4,4,4)
        for T in TWELVE: b('y',0,0,2,2,T=T);b('l',2,2,2,2,T=T);p('b',(2,0),(4,2),(2,2),T=T);p('s',(2,0),(4,0),(4,2),T=T);p('b',(0,2),(2,2),(2,4),T=T);p('s',(0,2),(2,4),(0,4),T=T);p('s',(4,0),(8,0),(6,2),T=T);p('m',(4,0),(6,2),(4,4),T=T);p('m',(8,0),(8,4),(6,2),T=T);p('o',(4,4),(6,2),(8,4),T=T)
    def cross(p,b):                                                  # lime cross in an olive eight-sided frame
        b('m',4,4,4,4)
        for T in TWELVE: b('o',0,0,2,2,T=T);p('o',(2,0),(4,0),(2,2),T=T);p('s',(4,0),(4,2),(2,2),T=T);p('o',(0,2),(2,2),(0,4),T=T);p('s',(2,2),(2,4),(0,4),T=T);b('b',2,2,2,2,T=T);b('l',4,0,4,4,T=T)
    def wheel(p,b):                                                  # pinwheel star
        for T in TWELVE: p('m',(6,0),(9,3),(6,6),T=T);p('b',(6,6),(9,3),(9,6),T=T);p('s',(6,0),(12,0),(12,3),(9,3),T=T);p('s',(9,3),(12,3),(12,6),(9,6),T=T)
    def spokes(p,b):                                                 # striped spokes
        for T in TWELVE:
            p('s',(6,0),(12,0),(6,6),T=T)
            for f,u,v in(('y',0,1.6),('o',1.6,3.1),('m',3.1,4.55),('l',4.55,6)): p(f,(12,u),(12,v),(6+v,6),(6+u,6),T=T)
    def diamond(p,b):                                                # medallion in a bright blue and an olive diamond
        b('m',4,4,4,4)
        for T in TWELVE: b('y',0,0,2,2,T=T);b('s',2,0,2,2,T=T);b('s',0,2,2,2,T=T);b('y',2,2,2,2,T=T);p('s',(4,0),(6,0),(4,2),T=T);p('s',(6,0),(8,0),(8,2),T=T);p('o',(6,0),(6,2),(4,4),(4,2),T=T);p('o',(6,0),(8,2),(8,4),(6,2),T=T);p('b',(4,4),(6,2),(8,4),T=T)
    def bows(p,b):                                                   # four bow ties
        for k,T in enumerate(TWELVE): f='oybm'[k];p('s',(0,0),(3,0),(3,1.5),(1.5,3),(0,3),T=T);p(f,(3,1.5),(3,3),(1.5,3),T=T);b(f,3,0,3,3,T=T);b(f,0,3,3,3,T=T);p('s',(4.5,3),(6,3),(6,6),(3,6),(3,4.5),T=T);p(f,(3,3),(4.5,3),(3,4.5),T=T)
    def points(p,b):                                                 # long-pointed star round a checkerboard
        [b('lo'[(i+j)%2],4+i,4+j,1,1) for i in range(4) for j in range(4)]
        for T in TWELVE: b('y',0,0,2,2,T=T);b('s',2,0,2,2,T=T);b('s',0,2,2,2,T=T);b('b',2,2,2,2,T=T);p('s',(4,0),(8,0),(6,4),T=T);p('m',(4,0),(6,4),(4,4),T=T);p('m',(8,0),(8,4),(6,4),T=T)
    return [(cards,star,rails),(paws,nines,ring),(cross,wheel,spokes),(diamond,bows,points)],tools
def sampler():
    A,L,S=1.75,1.5,2;m=A+L;q=Quilt(3*12+4*S+2*m,4*12+5*S+2*m,26);q.frame(0,A,'n_tile');q.frame(A,L,'n_lime');G,tools=blocks(q)
    for j in range(5):
        for i in range(4):
            x,y=m+14*i,m+14*j;q.b(x,y,S,S,'n_tile')
            if i<3: q.b(x+S,y,12,S,'n_linen',turn=0)
            if j<4: q.b(x,y+S,S,12,'n_linen',turn=1)
            if i<3 and j<4: G[j][i](*tools((x+S,y+S)))
    return q.done()
def olivetrim(): return 17.3/50,Image.fromarray(cloth('n_linen').clip(0,255).astype('uint8')).crop((0,200,512,218)).resize((512,40),Image.LANCZOS)
def back26(c):                                                       # lime, white and aqua flowers on bright blue
    b=c.spots(92)
    for x,y,_ in b:
        T=c.at(x,y,c.R.random()*TAU);k=c.R.random();z=c.R.uniform(.85,1.12);col,mid=((190,206,92),(250,250,244)) if k<.4 else ((248,248,242),(184,198,86)) if k<.75 else ((150,192,234),(38,34,72))
        for a in(.4,2.5,4.6): c.leaf(T,14*math.cos(a),14*math.sin(a),a+.3,34*z,13*z,(126,150,58),(178,196,96))
        c.flower(T,0,0,27*z,8,col,mid,w=.5)
        for a in np.arange(8)*TAU/8+TAU/16: c.dot(T,31*z*math.cos(a),31*z*math.sin(a),2,(248,248,242))
    for x,y,_ in c.spots(30,pre=[(a,q,96) for a,q,_ in b]): c.dot(c.at(x,y),0,0,c.R.choice([2.4,3.6]),(150,192,234) if c.R.random()<.6 else (190,206,92))
INFO={
 23:dict(name='Peppermint Trees',inch=86,make=lambda:peppermint(LEFT,'n_holly','n_pale',23),cloth=((190,224,190),(208,234,206),.6),back=back23,strip=candystripe),
 25:dict(name='Santa',inch=105,make=santa,cloth=((118,34,44),(96,24,36),.8),back=back25,strip=redgreen),
 26:dict(name='Blue and Lime Sampler',inch=76,make=sampler,cloth=((20,108,172),(12,86,150),.8),back=back26,strip=olivetrim),
}
SHELVED={                                                            # the second tree quilt: Jon wants only one on the site. Move the line back into INFO to show it
 24:dict(name='Peppermint Trees, Green Border',inch=86,make=lambda:peppermint(RIGHT,'n_pale','n_holly',24),cloth=((34,82,56),(24,62,42),.8),back=back24,strip=candystripe),
}
