"""More quilt tops drawn from scratch, piece by piece, measured from her photos. Each block is drawn on its own small grid."""
import numpy as np
from pieced import Top
TURN=lambda n:[lambda x,y:(x,y),lambda x,y:(n-y,x),lambda x,y:(n-x,n-y),lambda x,y:(y,n-x)]
class Sheet:                                                         # grid units in, picture out; the long side becomes 2000 px
    def __init__(s,w,h,seed): s.z=100/max(w,h);s.t=Top(w*s.z,h*s.z,seed);s.R=s.t.R;s.w,s.h=w,h
    def p(s,pts,f,o=(0,0),T=None): s.t.poly([((o[0]+a)*s.z,(o[1]+b)*s.z) for a,b in ([T(*q) for q in pts] if T else pts)],f)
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
