"""More quilt tops drawn from scratch, piece by piece, measured from her photos. Each block is drawn on its own small grid."""
import numpy as np
from pieced import Top
UP={'hG','hM','hN','kH','vH','vN'}                                       # prints that always stand upright
TURN=lambda n:[lambda x,y:(x,y),lambda x,y:(n-y,x),lambda x,y:(n-x,n-y),lambda x,y:(y,n-x)]
class Sheet:                                                         # grid units in, picture out; the long side becomes 2000 px
    def __init__(s,w,h,seed): s.z=100/max(w,h);s.t=Top(w*s.z,h*s.z,seed);s.R=s.t.R;s.w,s.h=w,h
    def p(s,pts,f,o=(0,0),T=None): s.t.poly([((o[0]+a)*s.z,(o[1]+b)*s.z) for a,b in ([T(*q) for q in pts] if T else pts)],f,0 if f in UP or f[0]=='f' else None)
    def b(s,x,y,w,h,f,o=(0,0),T=None): s.p([(x,y),(x+w,y),(x+w,y+h),(x,y+h)],f,o,T)
    def ring(s,d,t,f):                                               # a mitred border: d in from the edge, t wide
        W,H=s.w,s.h;e=d+t
        for q in([(d,d),(W-d,d),(W-e,e),(e,e)],[(d,H-d),(W-d,H-d),(W-e,H-e),(e,H-e)],[(d,d),(e,e),(e,H-e),(d,H-d)],[(W-d,d),(W-e,e),(W-e,H-e),(W-d,H-d)]): s.p(q,f)
    def done(s,inch): a=s.t.done();m=round(1.26/inch*max(a.shape));return np.pad(a,((m,m),(m,m),(0,0)),mode='reflect')   # the trim covers that much
def autumn():
    m=5.5;s=Sheet(60+2*m,72+2*m,31);s.ring(0,4,'aB');s.ring(4,1.5,'aR')
    for i in range(5):
        for j in range(6):
            o=(m+12*i,m+12*j)
            if (i+j)%2==0:                                           # star
                s.b(4,4,4,4,'aT',o)
                for k,T in enumerate(TURN(12)):
                    s.p([(0,0),(4,0),(0,4)],('aN','aR','aN','aR')[k],o,T);s.p([(4,0),(4,4),(0,4)],'aG',o,T)
                    s.p([(4,0),(8,0),(6,2)],'aC',o,T);s.p([(4,4),(8,4),(6,2)],'aC',o,T);s.p([(4,0),(6,2),(4,4)],'aR',o,T);s.p([(8,0),(8,4),(6,2)],'aN',o,T)
            else:                                                    # framed square
                s.b(3,3,6,6,'aB',o)
                for T in TURN(12): s.b(0,0,3,3,'aN',o,T);s.b(3,0,6,1,'aT',o,T);s.b(3,1,6,1,'aR',o,T);s.b(3,2,6,1,'aN',o,T)
    return s.done(83)
def garden():
    m=2.5;s=Sheet(36+2*m,30+2*m,32);s.ring(0,1.6,'gK');s.ring(1.6,.9,'gP')
    for i in range(6):
        for j in range(5):
            o=(m+6*i,m+6*j)
            if (i+j)%2:                                              # rose
                s.b(2,2,2,2,'gK',o);s.p([(3,2),(4,3),(3,4),(2,3)],'gT',o)
                for T in TURN(6):
                    s.b(0,0,1,1,'gL',o,T);s.p([(1,0),(2,0),(2,1)],'gW',o,T);s.p([(1,0),(2,1),(1,1)],'gL',o,T);s.p([(0,1),(0,2),(1,2)],'gW',o,T);s.p([(0,1),(1,1),(1,2)],'gL',o,T)
                    s.b(1,1,1,1,'gR',o,T);s.b(2,1,2,1,'gR',o,T);s.b(2,0,2,1,'gD',o,T);s.p([(2,1),(3,0),(4,1)],'gR',o,T)
            else:                                                    # purple star
                s.b(2,2,2,2,'gV',o);s.p([(3,2),(4,3),(3,4),(2,3)],'gP',o)
                for T in TURN(6): s.b(0,0,2,2,'gW',o,T);s.p([(0,0),(1,0),(0,1)],'gL',o,T);s.b(2,0,2,2,'gV',o,T);s.p([(2,0),(4,0),(4,1),(3,2),(2,1)],'gD',o,T)
    return s.done(82)
def raspberry():
    m=2.5;s=Sheet(28+2*m,38+2*m,33);D=lambda x,y,r:[(x,y-r),(x+r,y),(x,y+r),(x-r,y)];s.ring(0,m,'rB');X=lambda i:m+4+10*i
    for i in range(3):                                               # plain raspberry behind everything, seamed like the blocks
        for j in range(4): s.b(-4,-4,8,8,'rM',(X(i),X(j)))
    for i in range(3):
        for j in range(4):
            o=(X(i),X(j))
            if i<2:
                s.b(4,-4,2,8,'rM',o)
                for f in(1,-1): V=lambda x,y,f=f:(x,y*f);s.p([(4,-2),(6,-2),(6,-1),(5,0),(4,-1)],'rW',o,V);s.b(4,-3,2,1,'rD',o,V);s.b(4,-4,2,1,'rS',o,V)
            if j<3:
                s.b(-4,4,8,2,'rM',o)
                for f in(1,-1): V=lambda x,y,f=f:(y*f,x);s.p([(4,-2),(6,-2),(6,-1),(5,0),(4,-1)],'rW',o,V);s.b(4,-3,2,1,'rD',o,V);s.b(4,-4,2,1,'rS',o,V)
            if i<2 and j<3: s.b(4,4,2,2,'rW',o)
    for i in range(3):
        for j in range(4):
            o=(X(i),X(j));R=[lambda x,y:(x,y),lambda x,y:(-y,x),lambda x,y:(-x,-y),lambda x,y:(y,-x)]
            s.p([(-2,-3),(2,-3),(3,-2),(3,2),(2,3),(-2,3),(-3,2),(-3,-2)],'rD',o);s.p(D(0,0,3),'rM',o)
            for T in R: s.p([(2,-1),(2.5,-.5),(2,0),(1.5,-.5)],'rD',o,T);s.p([(2,1),(2.5,.5),(2,0),(1.5,.5)],'rD',o,T)
            for T in R: s.p([(0,-2),(2,0),(1,0),(0,-1)],'rS',o,T)
            for T in R: s.p(D(1.5,0,.5),'rM',o,T);s.p([(3,-2),(2,-1),(2.5,-.5),(2,0),(2.5,.5),(2,1),(3,2)],'rW',o,T);s.p([(3,-2),(5,0),(3,2)],'rS',o,T)
            s.p(D(0,0,1),'rW',o)
    return s.done(86)
def orange():
    m=5;s=Sheet(80,80,34);s.ring(0,2,'bG');s.ring(2,2,'bW');s.ring(4,1,'bB')
    for T in TURN(80):
        for k in range(19): s.p([(2+4*k,2),(6+4*k,2),(4+4*k,.05)],'bW',T=T)
        for k in range(18): s.p([(4+4*k,2),(8+4*k,2),(6+4*k,4)],'bO',T=T)
        s.p([(2,2),(4,2),(2,4)],'bO',T=T)
    for i in range(7):
        for j in range(7):
            o=(m+10*i,m+10*j)
            if (i+j)%2:                                              # wreath
                s.b(4,4,2,2,'bW',o)
                for T in TURN(10):
                    s.b(0,0,2,2,'bO',o,T);s.p([(0,0),(1.6,0),(0,1.6)],'bG',o,T);s.p([(2,0),(4,0),(2,2)],'bB',o,T);s.p([(8,0),(6,0),(8,2)],'bB',o,T);s.p([(4,0),(6,0),(8,2),(2,2)],'bW',o,T)
                    s.b(2,2,2,2,'bG',o,T);s.p([(4,2),(6,2),(5,3)],'bW',o,T);s.p([(4,2),(5,3),(4,4)],'bO',o,T);s.p([(6,2),(6,4),(5,3)],'bO',o,T);s.p([(4,4),(5,3),(6,4)],'bB',o,T)
            else:                                                    # cross
                s.b(4.5,4.5,1,1,'bO',o)
                for T in TURN(10):
                    s.b(4.5,0,1,4.5,'bB',o,T);s.b(0,0,3,3,'bW',o,T);s.p([(0,0),(2.6,0),(0,2.6)],'bO',o,T)
                    s.b(3,0,1.5,3,'bW',o,T);s.p([(3,0),(4.5,3),(3,3)],'bG',o,T);s.b(0,3,3,1.5,'bW',o,T);s.p([(0,3),(3,3),(3,4.5)],'bG',o,T)
                    s.b(3,3,1.5,1.5,'bW',o,T);s.p([(3,3),(4.5,3),(3,4.5)],'bO',o,T)
    return s.done(80)
def snail():
    s=Sheet(32,44,35);s.b(0,0,32,44,'nN');s.ring(2,1,'nN');X=lambda i:3+6*i;P=lambda i,j:'nY' if (i+j)%2==0 else 'nB'
    def stone(i,j,f='nN'): o=(X(i),X(j));s.b(0,0,2,2,P(i,j),o);s.p([(1,0),(2,1),(1,2),(0,1)],f,o)
    def bar(o,a,b,T):                                                # a long diamond, each end in the colour of its star
        s.b(0,0,4,2,'nN',o,T)
        for y,f in((0,1),(2,-1)): s.p([(0,y),(2,y),(0,1)],a,o,T);s.p([(4,y),(2,y),(4,1)],b,o,T)
    A,B=lambda x,y:(x,y),lambda x,y:(y,x)
    GOLD={(1,2),(3,2),(2,3),(1,4),(3,4)}
    for i in range(5):
        for j in range(7):
            stone(i,j,'nO' if (i,j) in GOLD else 'nN')
            if i<4: bar((X(i)+2,X(j)),P(i,j),P(i+1,j),A)
            if j<6: bar((X(i),X(j)+2),P(i,j),P(i,j+1),B)
    # the outer row of diamonds, turn about with the inside
    def out(x,y,a,f=A): o=(x,y);s.b(0,0,2,2,a,o);s.p([(1,0),(2,1),(1,2),(0,1)],'nN',o)
    C=lambda k:'nB' if k%2==0 else 'nY'
    for i in range(5):
        for y in(0,42):
            out(X(i),y,C(i))
            if i<4: bar((X(i)+2,y),C(i),C(i+1),A)
    for j in range(7):
        for x in(0,30):
            out(x,X(j),C(j))
            if j<6: bar((x,X(j)+2),C(j),C(j+1),B)
    for i in range(4):
        for j in range(6):
            o=(X(i)+4,X(j)+4);q=lambda pts,f:s.p([(2*x,2*y) for x,y in pts],f,o);R=[lambda x,y:(x,y),lambda x,y:(-y,x),lambda x,y:(-x,-y),lambda x,y:(y,-x)];odd=(i+j)%2;edge=i in(0,3) and j in(0,5)
            for k,T in enumerate(R):                                 # k 0 top, 1 right, 2 bottom, 3 left; corners start at the upper left
                a,b=('nO','nN') if (k+odd)%2==0 else ('nN','nO');M=lambda *z:[T(x,y) for x,y in z]
                q(M((-1,-1),(0,-1),(-1,0)),'nN' if edge else a);q(M((0,-1),(.5,-.5),(-.5,-.5)),a);q(M((-.5,-.5),(0,-.5),(-.5,0)),b);q(M((0,-.5),(.25,-.25),(0,0),(-.25,-.25)),b)
    return s.done(76)
# blue and green diamonds, as in the photo. frames: 4 tips (top right bottom left), 4 sides (nw ne se sw), 4 middle; stars: 4 corners, 4 inner, 4 tips
DIA={(0,0):'frsn kkbg spfr',(0,1):'kbgg bgkg nspf',(0,2):'srfn kbgg rsnf',(0,3):'kkgb ggkg prsn',(0,4):'fnns gbbk nprs',(1,0):'kgbb gkgg prns',(1,1):'fnrs kbbg nfrs',(1,2):'kbkb gkgg rnfp',(1,3):'fnsr kgbb nfrp',(1,4):'kbkg ggbg nsfp',
 (2,0):'prnf kggb rfnp',(2,1):'bkgk ggkg nfsp',(2,2):'rnpf kbgg rnfp',(2,3):'bkgk gggk prns',(2,4):'pnrs kgbk rsnp',(3,0):'gkbk ggbg srnp',(3,1):'prsn gkbb rsfn',(3,2):'bkgg gggk rppf',(3,3):'rnps bbgk snrp',(3,4):'bggk gkgg nrps',
 (4,0):'pnnr kgbk nrfp',(4,1):'ggkk bggk rpsn',(4,2):'frpn bkgb rpfn',(4,3):'ggkk kggg fnsp',(4,4):'rsrn bgkb spfn',(5,0):'kgbb gkgg npfs',(5,1):'rpfn ggbk nrsf',(5,2):'kbgb ggkg fsrp',(5,3):'psrn gbkg rpsf',(5,4):'ggbk kgbg fpsn'}
def diamonds():
    m=4.0/11;v=lambda x:x/11;b1,b2=v(2.3),v(1.7);m=b1+b2;s=Sheet(5+2*m,6+2*m,36);W,H=s.w,s.h;R=s.R;F=['d'+c for c in 'nfprsgkb'];last=[]
    def pick():
        while True:
            f=F[R.integers(8)]
            if f not in last[-3:]: last.append(f);return f
    for T,L in((lambda x,y:(x,y),W),(lambda x,y:(W-y,x),H),(lambda x,y:(W-x,H-y),W),(lambda x,y:(y,H-x),H)):   # slanted strips round the outside
        x=-b1;w=v(2.9)
        while x<L: s.p([(x,b1),(x+w,b1),(x+w+b1*.75,0),(x+b1*.75,0)],pick(),T=T);x+=w
    pin=[(0,0),(W-b1,0),(0,H-b1),(W-b1,H-b1),((W-b1)/2,0),((W-b1)/2,H-b1),(0,(H-b1)/2),(W-b1,(H-b1)/2)]
    for x,y in pin:
        q=b1/2
        for T in [lambda u,w:(u,w),lambda u,w:(-w,u),lambda u,w:(-u,-w),lambda u,w:(w,-u)]: s.b(0,0,q,q,'dg',(x+q,y+q),T);s.p([(0,0),(q,0),(q,q)],'dn',(x+q,y+q),T)
    s.ring(b1,b2,'dc');S=[lambda x,y:(x,y),lambda x,y:(-y,x),lambda x,y:(-x,-y),lambda x,y:(y,-x)]
    for (r,c),t in DIA.items():
        o=(m+c+.5,m+r+.5);t=t.split();g=lambda pts,f,T:s.p([(x/2,y/2) for x,y in pts],'d'+f,o,T)
        for k,T in enumerate(S):                                     # the pale corners make pinwheels where four blocks meet
            dx,dy=[(-1,-1),(1,-1),(1,1),(-1,1)][k];inside=0<=r+dy<6 and 0<=c+dx<5
            h=['z','c','z','c'][k] if inside else 'z';u=['c','z','c','z'][k] if inside else 'z'      # h: beside the level edge, u: beside the upright edge
            a,b=(h,u) if k%2==0 else (u,h)
            g([(-1,-1),(0,-1),(-.5,-.5)],a,T);g([(-1,-1),(-1,0),(-.5,-.5)],b,T)
        if (r+c)%2==0:
            tip,side,mid=t
            for k,T in enumerate(S): g([(0,-1),(.25,-.75),(0,-.5),(-.25,-.75)],tip[k],T);g([(-.25,-.75),(0,-.5),(-.5,0),(-.75,-.25)],side[k],T);g([(0,0),(-.5,0),(0,-.5)],mid[k],T)
        else:
            cor,inn,tip=t;pr='nfprs';e=[pr[(r*3+c*5+k*2)%5] for k in range(12)]
            for k,T in enumerate(S):
                g([(0,-1),(.25,-.75),(-.25,-.75)],tip[k],T);g([(-.25,-.75),(.25,-.75),(0,-.5)],inn[k],T);g([(-.25,-.75),(0,-.5),(-.25,-.25)],e[k],T);g([(.25,-.75),(.25,-.25),(0,-.5)],e[(k+4)%12],T)
                g([(-.25,-.75),(-.25,-.25),(-.75,-.25)],cor[k],T);g([(0,0),(-.5,0),(0,-.5)],e[(k+8)%12],T)
    return s.done(76)
def steps():
    m=.36;s=Sheet(11+2*m,14+2*m,37);s.ring(0,m,'kD')
    for c in range(11):
        for r in range(14):
            o=(m+c,m+r);up=r<4;k=((c+r) if up else (c-r+3-3+4+3))%8;k=(c+r-3)%8 if up else (c-r)%8   # steps climb in the top rows, then come down
            if k in(0,4):
                s.b(0,0,1,1,'kF',o)
                for a in(0,1): s.b(a*.5,(.5-a*.5) if up else a*.5,.5,.5,'kO',o)
            else:
                k=k if up else k
                star=(k==2) if up else (k==6);chev={5:'br',7:'tl'}.get(k) if up else {1:'tr',3:'bl'}.get(k)
                if star and r in(3,4): chev='br' if r==3 else 'tr'
                s.b(0,0,1,1,'kD' if star and r not in(3,4) else 'kF',o)
                if chev: s.p({'br':[(1,0),(1,1),(0,1)],'tl':[(0,0),(1,0),(0,1)],'tr':[(0,0),(1,0),(1,1)],'bl':[(0,0),(0,1),(1,1)]}[chev],'kH',o);s.t.P[-1]=(*s.t.P[-1][:2],0)
    return s.done(75)
# hearts, row by row: upper left, top, corner, right, lower left, bottom left, bottom right, big heart, small heart; then the little corner squares
HEARTS='rVAWTRYGA DNLAWLRTG WLRWLrMDT GTrLOVWYM/RAMDGYNWr MDTNrOLAW VYLOAMrWL ARWLDTWML/TWYGRATON WOVrNDLTR TMNTYWDLO YGTVLNOLW/NTDMVWARY OLGTMWVrD LWARTGTNV LrWYWLGVT'
def hearts():
    w,h,g,m=10.6,15.7,1.15,1.9;s=Sheet(4*w+3*g+2*m,4*h+3*g+2*m,38);s.b(0,0,s.w,s.h,'hS')
    for i in range(3):
        for j in range(4): s.b(m+w+i*(w+g),m+j*(h+g),g,h,'hS');s.b(m+j*(w+g),m+h+i*(h+g),w,g,'hS')
    for i,f in enumerate('OMDGDNANA'): s.b(m+w+(i%3)*(w+g),m+h+(i//3)*(h+g),g,g,'h'+f)
    for j,row in enumerate(HEARTS.split('/')):
        for i,f in enumerate(row.split()):
            J=lambda x,y:(x+s.R.uniform(-.012,.012),y+s.R.uniform(-.01,.01));A,B,N1,E,D,Z=J(.245,.03),J(.1,.33),J(.41,.365),J(.85,.1),J(.86,.13),(.53+s.R.uniform(-.01,.01),.965)
            o=(m+i*(w+g),m+j*(h+g));q=lambda pts,c:s.p([(x*w,y*h) for x,y in pts],'h'+c,o);L=lambda P,Q,y:(P[0]+(Q[0]-P[0])*(y-P[1])/(Q[1]-P[1]),y);bl,br=L(B,Z,.725),L(D,Z,.675);x0=A[0]+.012
            q([(0,0),(1,0),(1,1),(0,1)],f[1]);q([(0,0),(x0,0),A,B,(0,.47)],f[0]);q([(0,.47),B,bl,(0,.70)],f[4]);q([(0,.70),bl,Z,(Z[0],1),(0,1)],f[5]);q([(.775,0),(1,0),(1,.225),E],f[2])
            q([E,(1,.225),(1,.755),br,D],f[3]);q([(Z[0],1),Z,br,(1,.755),(1,1)],f[6]);q([A,N1,E,D,Z,B],f[7]);q([J(.165,.30),J(.205,.28),J(.4,.44),J(.635,.28),J(.69,.30),J(.51,.79)],f[8])
    return s.done(70)
# fruit stand, 8 x 8 squares in the order of the photo. L lemons A apples S strawberries C apricots T little tomatoes K radicchio P peppers H cherries O potatoes B yellow beans N red onions M big tomatoes Z corn G garlic U citrus E peas
FRUIT='LASCTKPH OCBKNMZG TPHUZEHM KZOBSULA LMUNEPOG ESZAGNTC GCOUPBML SKTBAEHN'.split()
def fruit():
    q,g,a,b=115,50,24,82;m=a+b;s=Sheet(1320+2*m,1320+2*m,39);s.ring(0,b,'fX');s.ring(b,a,'fY');K='qggqqggqqggqqggq';P=[];x=m;n=0
    for k in K: P.append((k,x,q if k=='q' else g,n));x+=q if k=='q' else g;n+=1
    for cx,cy in((0,0),(s.w-b,0),(0,s.h-b),(s.w-b,s.h-b)): s.b(cx,cy,b,b,'fV')
    num=lambda n:sum(1 for k in K[:n] if k=='q');first=lambda n:n==0 or K[n-1]!='g'
    for k1,y,h,j in P:
        for k2,x,w,i in P:
            if k1=='q' and k2=='q': f='f'+FRUIT[num(j)][num(i)]
            else:                                                    # lettuce and plums, turn about
                u=0 if k2=='q' else (0 if first(i) else 1);v=0 if k1=='q' else (0 if first(j) else 1);e=num(j) if k1=='q' else num(i) if k2=='q' else 1;f='fV' if (u+v+e)%2==0 else 'fQ'
            s.b(x,y,w,h,f)
    return s.done(60)
FD='C:/Windows/Fonts/'
def poster(k,w,h):                                                   # the four little printed pictures, drawn again
    from PIL import Image,ImageDraw,ImageFont
    from fabrics import HORSE,FAR,MANE,TAIL,blob
    from pieced import BOOT,HAT
    z=4;W,H=w*z,h*z;im=Image.new('RGB',(W,H),{0:(212,226,206),1:(240,230,208),2:(98,28,42),3:(236,192,128)}[k]);d=ImageDraw.Draw(im)
    def word(t,y,hh,col,font='ROCKB.TTF',x=.5,wide=.86):              # centred word made to fit
        F=ImageFont.truetype(FD+font,200);b=F.getbbox(t);g=Image.new('L',(b[2]-b[0],b[3]-b[1]),0);ImageDraw.Draw(g).text((-b[0],-b[1]),t,font=F,fill=255);ww=min(int(wide*W),int(g.width*hh*H/g.height*1.5));g=g.resize((ww,int(hh*H)),Image.LANCZOS);im.paste(Image.new('RGB',g.size,col),(int(x*W-ww/2),int(y*H)),g)
    def horse(cx,cy,q,a,body,mane,f=1):
        co,si=np.cos(a),np.sin(a);G=lambda P:[(cx*W+f*q*W*(x*co-y*si),cy*H+q*W*(x*si+y*co)) for x,y in P]
        for P in FAR: d.polygon(G(P),fill=tuple(int(v*.7) for v in body))
        d.polygon(G(TAIL),fill=mane);d.polygon(G(HORSE),fill=body);d.polygon(G(MANE),fill=mane);return G
    def rider(G,shirt,trousers,hat):
        d.polygon(G(blob([(-.05,-.3),(.12,-.34),(.2,-.1),(.26,.12),(.36,.18),(.3,.24),(.14,.16),(.04,-.08)])),fill=trousers);d.polygon(G(blob([(-.1,-.72),(.08,-.78),(.16,-.6),(.14,-.3),(-.05,-.28)])),fill=shirt);d.line(G([(.05,-.66),(-.16,-.92),(-.34,-1.08)]),fill=shirt,width=int(W*.03))
        d.polygon(G([(x*.1+.03,y*.11-.86) for x,y in [(np.cos(t),np.sin(t)) for t in np.linspace(0,6.28,16)]]),fill=(222,170,130));d.polygon(G([((x-.5)*.46+.03,(y-.5)*.46-.98) for x,y in blob(HAT)]),fill=hat)
    ink=(44,50,54);red=(192,40,40)
    if k==0:
        d.rectangle((W*.05,H*.035,W*.95,H*.965),outline=ink,width=5);word('RODEO',.07,.1,ink,wide=.6)
        for x in(.13,.87): d.polygon([(W*x+W*.04*(1 if i%2==0 else .42)*np.sin(i*np.pi/5),H*.12-W*.04*(1 if i%2==0 else .42)*np.cos(i*np.pi/5)) for i in range(10)],fill=ink)
        d.line((W*.05,H*.2,W*.95,H*.2),fill=ink,width=4);word('THE WILD WEST',.215,.06,ink,'ROCKB.TTF');word('AT ITS BEST',.29,.055,ink,'ROCKB.TTF',wide=.66);d.line((W*.05,H*.365,W*.95,H*.365),fill=ink,width=4)
        rider(horse(.29,.58,.2,-.45,(70,92,112),ink),red,(60,74,110),ink);word('THRILLS',.4,.085,red,'impact.ttf',.72,.44);word('AND',.51,.065,red,'impact.ttf',.72,.24);word('SPILLS',.6,.085,red,'impact.ttf',.72,.42)
        d.line((W*.05,H*.725,W*.95,H*.725),fill=ink,width=4);word('RIDERS AND ROPERS',.75,.04,ink);word('ALL COMERS WELCOME',.82,.042,red);word('BRING THE FAMILY',.89,.038,red,wide=.7)
    elif k==1:
        br=(112,46,34);word('COWBOY',.24,.17,br,'ROCKEB.TTF',.38,.6);word('BOOTS',.47,.2,br,'ROCKEB.TTF',.36,.52);word('HAND MADE',.71,.075,(188,112,60),x=.36,wide=.42)
        G=lambda P,u=0,v=0:[(W*(.46+.62*x+u),H*(.16+.74*y+v)) for x,y in P];B=blob(BOOT);d.polygon(G(B),fill=(120,34,44));d.polygon(G([p for p in B if p[1]<.52]),fill=(206,138,78));d.line(G([(.41,.5),(.55,.46),(.74,.5)]),fill=(80,30,30),width=5)
        from prints import spiral
        for yy,f in((.11,1),(.89,-1)):
            for cx in np.linspace(.12,.88,7): d.line([(W*cx+x*W*.052*(1 if cx<.5 else -1),H*yy+y*W*.052*f) for x,y in spiral(1,1.3,24)]+[(W*(cx+.06*(1 if cx<.5 else -1)*-1),H*(yy+.045*f))],fill=(64,40,34),width=5,joint='curve')
    elif k==2:
        d.rectangle((0,H*.5,W,H),fill=(32,74,112));d.ellipse((W*.17,H*.22,W*.83,H*.22+W*.66),fill=(244,196,92));d.ellipse((W*.24,H*.27,W*.76,H*.27+W*.52),fill=(240,150,70));d.rectangle((0,H*.66,W,H),fill=(32,74,112));word('WILD WEST',.05,.1,(244,206,140));horse_=horse(.48,.58,.27,-.2,(196,44,44),(120,20,34));rider(horse_,(196,44,44),(150,28,40),(120,20,34))
        for x,y in((.1,.24),(.9,.24),(.08,.4),(.92,.4),(.12,.52),(.9,.54)): d.polygon([(W*x+W*.03*(1 if i%2==0 else .42)*np.sin(i*np.pi/5),H*y-W*.03*(1 if i%2==0 else .42)*np.cos(i*np.pi/5)) for i in range(10)],fill=(250,232,200))
        word('RODEO',.77,.12,(244,120,110),wide=.8);word('SATURDAY NIGHT',.91,.045,(214,226,232))
    else:
        dk=(82,44,24);word('RODEO',.07,.13,dk,'ROCKEB.TTF');d.ellipse((W*.42,H*.27,W*.94,H*.27+W*.52),fill=(222,70,58));rider(horse(.58,.6,.27,-.6,(70,44,46),(34,24,28)),(150,40,60),(60,60,90),(60,36,28))
        for i,t in enumerate(('BRONCS','ROPING','RACING','MUSIC')): word(t,.33+i*.085,.05,dk,x=.2,wide=.28)
        word('BIG SHOW TONIGHT',.85,.07,dk)
    return im.resize((w,h),Image.LANCZOS)
def boot():
    from PIL import Image,ImageDraw
    K,B,cw,ch=75,140,810,1090;W,H=cw+2*B+2*K,ch+2*B+2*K;s=Sheet(W,H,40);s.b(K,K,W-2*K,H-2*K,'vB');X0,Y0=K+B,K+B
    IW,IH=W-2*K,H-2*K;Q=lambda f:lambda x,y:(lambda p:(p[0]+K,p[1]+K))(f(x,y))
    for f,L,n in((lambda x,y:(x,y),IW,3),(lambda x,y:(IW-y,x),IH,4),(lambda x,y:(IW-x,IH-y),IW,3),(lambda x,y:(y,IH-x),IH,4)):   # ribbon of hats and ropes with cream points
        P=(L-2*B)/n;h=B/2;T=Q(f)
        for i in range(-1,n+1):
            c=B+P*i+B;s.p([(c+h,h),(c+B,0),(c+P,0),(c+P-h,h),(c+P-B,B),(c,B)],'vB',T=T)
        for i in range(-1,n+1):
            c=B+P*i+B;s.p([(c,0),(c+h,h),(c,B),(c-h,h)],'vN',T=T);s.p([(c,0),(c+B,0),(c+h,h)],'vW',T=T);s.p([(c-B,B),(c,B),(c-h,h)],'vW',T=T)
    for x,y in((K,K),(W-K-B,K),(K,H-K-B),(W-K-B,H-K-B)):             # pinwheel corners
        s.b(x,y,B,B,'vP');q=B/2
        for T in(lambda u,v:(u,v),lambda u,v:(-v,u),lambda u,v:(-u,-v),lambda u,v:(v,-u)): s.b(0,0,q,q,'vP',(x+q,y+q),T);s.p([(0,0),(q,0),(q,q)],'vS',(x+q,y+q),T)
    s.ring(0,K,'vK');s.b(X0,Y0,cw,ch,'vW')
    for i in range(6):
        for y in(Y0,Y0+ch-B): o=(X0+135*i,y);s.b(0,0,135,B,'vW',o);s.p([(67.5,0),(135,70),(67.5,140),(0,70)],'vH',o)
    C=(X0+120,Y0+B+120);n=570;w=190/8
    for a in(X0,X0+cw-120):
        for b in(Y0+B,Y0+ch-B-120): s.b(a,b,120,120,'vW')
    for T,cols in zip(TURN(n),('GRO','UMT','GRO','UMT')):            # the stepped mountains
        for m,f in enumerate(cols):
            for k in range(8):
                x=190*m+k*w;j=k if k<4 else 7-k;hi,lo=31*j+22,31*j+2;s.b(x,-120,w,120,'vW',C,T);s.p([(x,0),(x,-(hi if k<4 else lo)),(x+w,-(lo if k<4 else hi)),(x+w,0)],'v'+f,C,T)
    s.b(0,0,n,n,'vK',C);e=20;c=48
    for T in TURN(n): s.b(e+c,e,n-2*(e+c),c,'vP',C,T)
    for x,y in((e,e),(n-e-c,e),(e,n-e-c),(n-e-c,n-e-c)): o=(C[0]+x,C[1]+y);s.b(0,0,c,c,'vW',o);s.p([(0,c/2),(c,0),(c,c)] if x==e else [(c,c/2),(0,0),(0,c)],'vS',o)
    d=e+c;r=n-2*d;u=r/6;o=(C[0]+d,C[1]+d)
    for T in TURN(r):
        s.b(0,0,u,u,'vW',o,T);s.p([(0,0),(u,0),(0,u)],'vC',o,T)
        for k in(1,2,3,4): s.b(k*u,0,u,u,'vW',o,T);s.p([(k*u,0),(k*u,u),(k*u+u,u)] if k<3 else [(k*u+u,0),(k*u+u,u),(k*u,u)],'vC',o,T)
    r2=r-2*u;o=(o[0]+u,o[1]+u);g=25;s.b(0,0,r2,r2,'vS',o)
    for T in TURN(r2): s.b(g,0,r2-2*g,g,'vS',o,T);s.b(0,0,g,g,'vW',o,T)
    s.b(g,g,r2-2*g,r2-2*g,'vK',o);g+=11;z=r2-2*g;s.b(g,g,z,z,'vW',o);o=(o[0]+g,o[1]+g);M=lambda P:[(x*z,y*z) for x,y in P]
    s.p(M([(.08,.07),(.48,.07),(.49,.5),(.51,.6),(.35,.7),(.35,.92),(.24,.92),(.13,.85),(.1,.5)]),'vN',o);s.p(M([(.255,.07),(.31,.07),(.335,.71),(.28,.74)]),'vB',o);s.p(M([(.31,.7),(.51,.6),(.63,.7),(.89,.7),(.89,.82),(.81,.91),(.46,.92),(.35,.83)]),'vB',o)
    a=s.t.done();k=s.z*20;im=Image.fromarray(a.clip(0,255).astype('uint8'));dr=ImageDraw.Draw(im)
    for i,(x,y,w,h) in enumerate(((X0+22,Y0+B+4,78,110),(X0+cw-114,Y0+B+10,108,94),(X0+22,Y0+ch-B-116,78,110),(X0+cw-98,Y0+ch-B-114,78,106))):
        p=poster(i,round(w*k),round(h*k));im.paste(p,(round(x*k),round(y*k)));dr.rectangle((round(x*k)-1,round(y*k)-1,round(x*k)+p.width,round(y*k)+p.height),outline=(196,184,162))
    a=np.asarray(im,float);m=round(1.26/80*max(a.shape));return np.pad(a,((m,m),(m,m),(0,0)),mode='reflect')
