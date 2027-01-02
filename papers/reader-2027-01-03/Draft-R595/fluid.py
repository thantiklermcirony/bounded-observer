"""Self-gravitating material reader. Interval primitives adapted from R594 helix.py."""
from math import isqrt
from fractions import Fraction as Q
U=10**32
class I:
    __slots__=('a','b')
    def __init__(self,a,b=None):
        if b is None:
            v=Q(a)*U
            a,b=v//1,-((-v)//1)
        self.a,self.b=int(a),int(b)
        assert self.a<=self.b
    def __add__(x,y):
        if not isinstance(y,I):y=I(y)
        return I(x.a+y.a,x.b+y.b)
    __radd__=__add__
    def __neg__(x):return I(-x.b,-x.a)
    def __sub__(x,y):return x+-y
    def __rsub__(x,y):return -x+y
    def __mul__(x,y):
        if not isinstance(y,I):y=I(y)
        z=(x.a*y.a,x.a*y.b,x.b*y.a,x.b*y.b)
        return I(min(z)//U,-((-max(z))//U))
    __rmul__=__mul__
    def __repr__(x):
        return '['+str(x.a)+','+str(x.b)+']'
    def within(x,y):
        return y.a<x.a and x.b<y.b
    def inv(x):
        assert x.a>0
        return I(U*U//x.b,-((-U*U)//x.a))
    def mid(x):
        return Q(x.a+x.b,2*U)
    def ratio(x):
        return x.a/U,x.b/U
    def sqrt(x):
        assert x.a>0
        return I(isqrt(x.a*U),isqrt(x.b*U)+1)


class T:
    # Truncated power series. A coefficient is a fraction or an enclosure.
    def __init__(self,v):self.v=v
    def __add__(self,b):
        if isinstance(b,T):return T([x+y for x,y in zip(self.v,b.v)])
        return T([self.v[0]+b]+self.v[1:])
    __radd__=__add__
    def __neg__(self):return T([-x for x in self.v])
    def __sub__(self,b):return self+(-b)
    def __rsub__(self,b):return -self+b
    def __mul__(self,b):
        if isinstance(b,T):
            return T([sum(x*y for x,y in zip(self.v,b.v[j::-1])) for j in range(len(self.v))])
        return T([x*b for x in self.v])
    __rmul__=__mul__

K=2
S=Q(3,4)
H=Q(9,8)
BEAM=Q(45,64)
def start(k=K,s=S,h=H):
    return [h+s,h-s,h,1,1,1,k,k,1,1,0,1,1,1,Q(1,2),1,1,-1,Q(1,2)]
def rhs(y,beta,k=K,beam=BEAM,mean=0,cut=0):
    b,l=y[:3],y[3:6]
    n,m,d,w,phase=y[6:11]
    theta=sum(b)
    r=(n*n-m*m)*Q(1,2)
    ric=[r,-r,-(n-m)*(n-m)*Q(1,2)]
    half=d*Q(1,2)
    press=[0,0,d*w*beam]
    streams=[]
    for j in (0,1):
        x,y1,z,u=y[11+4*j:15+4*j]
        du=d*u*(2+(2 if j==0 else -2)*beta)
        half=half+du*Q(1,2)
        sq=[p*p*a for p,a in zip([x,y1,z],l)]
        press=[v+du*t for v,t in zip(press,sq)]
        streams.extend([l[2]*y1*z*u*k,-l[2]*x*z*u*k,(l[1]-l[0])*x*y1*u*k,
                        u*u*u*sum(t*h for t,h in zip(sq,b))])
    shift=(d*((d-cut)*(d-cut)-(1-cut)**2)-d*d*(d-cut)*2)*mean*Q(1,6)
    db=[shift+-theta*x-j+(v+half)*Q(1,3) for x,j,v in zip(b,ric,press)]
    return db+[-2*a*x for a,x in zip(l,b)]+[(2*b[0]-theta)*n,(2*b[1]-theta)*m,-theta*d,-b[2]*w,w]+streams+[(d-cut)*(d-cut)]

CASES=[Q(-1),Q(-1,2),Q(-1,3),Q(0),Q(1,2),Q(1)]
CUT=Q(3,8)
AVG=Q(1,16)
def taylor(y,beta,N,mean,cut):
    state=[T([x]) for x in y]
    for j in range(N):
        r=rhs(state,beta,mean=mean,cut=cut)
        state=[T(x.v+[p.v[j]*Q(1,j+1)]) for x,p in zip(state,r)]
    return [x.v for x in state]
def bounds(y,beta,dt,N,mean,cut,light):
    box=[x+I(-10*U,10*U)*dt for x in y]
    reach=[x+p*I(0,dt.b) for x,p in zip(y,rhs(box,beta,mean=mean,cut=cut))]
    assert all(r.within(z) for r,z in zip(reach,box))
    assert min(z.a for z in box[2:6]+box[8:10]+[box[14],box[18]])>0
    assert sum(box[:3]).a>0 and (not light or box[2].a>0)
    a=taylor(y,beta,N-1,mean,cut);v=taylor(box,beta,N,mean,cut)
    return [c+[b[-1]] for c,b in zip(a,v)]
def val(c,dt):
    r=c[-1]
    for x in c[-2::-1]:r=x+r*dt
    return r
def check(y,beta,mean,cut,rest=None,beam=BEAM):
    b,l=y[:3],y[3:6]
    n,m,d,w=y[6:10]
    errs=[w*w-l[2],d*d-l[0]*l[1]*l[2],n*l[0]-K*d,m*l[1]-K*d]
    if rest is None:rest=1+mean*((d-cut)*(d-cut)-(1-cut)**2)
    rho=d*(rest+w*beam)
    for j in (0,1):
        x,y1,z,u=y[11+4*j:15+4*j]
        e=1+x*x*l[0]+y1*y1*l[1]+z*z*l[2]
        errs.extend([x*x+y1*y1-2,e*u*u-1])
        rho=rho+d*u*e*(2+(2 if j==0 else -2)*beta)
    errs.append(sum(b)*sum(b)-sum(a*a for a in b)-(n-m)*(n-m)*Q(1,2)-rho*Q(2,3))
    for error in errs:assert error.a<=0<=error.b
def solve(beta,light=False,mean=AVG,cut=CUT,order=14):
    # Extend the active polynomial past the event only for a monotone root bracket.
    if light:mean=Q(0)
    j,target=(9,Q(4,5)) if light else (8,cut)
    level=I(target)
    dt=I(Q(1,128))
    y=list(map(I,start()+[0]))
    check(y,beta,mean,cut)
    for i in range(70):
        assert y[j].a>level.b
        cs=bounds(y,beta,dt,order,mean,cut,light)
        y=[val(c,dt) for c in cs]
        check(y,beta,mean,cut)
        if y[j].b<level.a:break
    assert y[j].b<level.a
    def bracket(left):
        lo=0;hi=dt.b
        while hi-lo>1:
            mid=(lo+hi)//2
            z=val(cs[j],I(mid,mid))
            flag=(z.a>level.b) if left else (z.b>=level.a)
            if flag:lo=mid
            else:hi=mid
        return lo if left else hi
    delta=I(bracket(True),bracket(False))
    assert val(cs[j],I(delta.a,delta.a)).a>level.b
    assert val(cs[j],I(delta.b,delta.b)).b<level.a
    y=[val(c,delta) for c in cs]
    y[j]=level
    check(y,beta,mean,cut)
    return (i*dt+delta),y
def jets(beta,mean=AVG,cut=CUT):
    return taylor(list(map(Q,start()+[0])),beta,6,mean,cut)
def main():
    print('Scale',U,'D cutoff',CUT,'mean',AVG)
    base=jets(0)
    ref=[]
    for beta in CASES:
        a=jets(beta)
        assert a[8][:4]==base[8][:4] and a[8][4]-base[8][4]==beta*Q(7,96)
        t,y=solve(beta)
        print('Fluid',beta,t,y[10],y[-1])
        ref.append(y[-1])
    g=min(y.a-x.b for x,y in zip(ref,ref[1:]))
    print('Min action gap',g,'over',U)
    print('Max width',max(x.b-x.a for x in ref),'over',U)
    assert g>0
if __name__=='__main__':main()
