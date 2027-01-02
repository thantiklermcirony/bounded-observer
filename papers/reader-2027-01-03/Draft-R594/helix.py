"""Integer interval integration of the R594 self-gravitating signal. Interval primitives from R593."""
from math import isqrt
from fractions import Fraction as Q
U=10**24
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
def rhs(y,beta,k=K,beam=BEAM):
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
    db=[-theta*x-j+(v+half)*Q(1,3) for x,j,v in zip(b,ric,press)]
    return db+[-2*a*x for a,x in zip(l,b)]+[(2*b[0]-theta)*n,(2*b[1]-theta)*m,-theta*d,-b[2]*w,w]+streams
def taylor(y,beta,N,k=K,beam=BEAM):
    state=[T([x]) for x in y]
    for j in range(N):
        r=rhs(state,beta,k,beam)
        state=[T(x.v+[p.v[j]*Q(1,j+1)]) for x,p in zip(state,r)]
    return [x.v for x in state]
def step(y,beta,dt,N,k,beam):
    box=[x+I(-10*U,10*U)*dt for x in y]
    reach=[x+p*I(0,dt.b) for x,p in zip(y,rhs(box,beta,k,beam))]
    assert all(r.within(z) for r,z in zip(reach,box))
    assert min(z.a for z in box[2:6]+box[8:10]+[box[14],box[18]])>0
    a=taylor(y,beta,N-1,k,beam);v=taylor(box,beta,N,k,beam)
    out=[]
    for coeff,tail in zip(a,v):
        c=tail[-1]
        for p in coeff[::-1]:c=p+c*dt
        out.append(c)
    return out
def check(y,beta,k,beam):
    b,l=y[:3],y[3:6]
    n,m,d,w=y[6:10]
    errs=[w*w-l[2],d*d-l[0]*l[1]*l[2],n*l[0]-k*d,m*l[1]-k*d]
    rho=d*(1+w*beam)
    for j in (0,1):
        x,y1,z,u=y[11+4*j:15+4*j]
        e=1+x*x*l[0]+y1*y1*l[1]+z*z*l[2]
        errs.extend([x*x+y1*y1-2,e*u*u-1])
        rho=rho+d*u*e*(2+(2 if j==0 else -2)*beta)
    errs.append(sum(b)*sum(b)-sum(a*a for a in b)-(n-m)*(n-m)*Q(1,2)-rho*Q(2,3))
    for error in errs:
        if isinstance(error,I):assert error.a<=0<=error.b
        else:assert not error
def solve(beta,t=Q(1,4),steps=32,order=6,k=K,s=S,h=H,beam=BEAM):
    v=list(map(Q,start(k,s,h)))
    check(v,beta,k,beam)
    y=list(map(I,v))
    for j in range(steps):
        y=step(y,beta,I(t/steps),order,k,beam)
        check(y,beta,k,beam)
    return y

def main():
    print('Scale',U,'  t = 1/4   k =',K,'   beam =',BEAM)
    packets=[]
    base=taylor(list(map(Q,start())),0,5)
    for j in range(5):
        beta=Q(j-2,2)
        series=taylor(list(map(Q,start())),beta,5)
        assert series[10][:5]==base[10][:5] and series[10][5]-base[10][5]==-beta*Q(19,480)
        assert series[8][4]-base[8][4]==beta*Q(7,96)
        D,w,chi=solve(beta)[8:11]
        print(j,beta,D,w,chi)
        assert 0<w.a<w.b<U and chi.a>0
        packets.append(chi)
    g=min(x.a-y.b for x,y in zip(packets,packets[1:]))
    print('Lower adjacent phase gap',g,'/',U)
    assert g*10**6>7*U
    for j,chi in enumerate(packets):
        # label j is painted onto an initial interval in minus z.
        print('Stripe',j,chi.a-3*U//10**6,chi.b+3*U//10**6)
    z=solve(Q(-1,3))[10]
    print('Extra bias -1/3',z)
    original=packets[:1]+[z]+packets[2:]
    extended=packets[:2]+[z]+packets[2:]
    for label,menu,limit in [('R593',original,4),('Union',extended,2)]:
        sep=min(x.a-y.b for x,y in zip(menu,menu[1:]))
        assert sep*10**6>limit*U
        print(label,'lower gap',sep,'/',U)
    for k,s,beam in ((0,S,BEAM),(K,0,Q(153,64))):
        a,b=[solve(sign,k=k,s=s,beam=beam)[10] for sign in (-1,1)]
        print('Overlap control k',k,'s',s,'beam',beam,a,b)
        assert max(a.a,b.a)<=min(a.b,b.b)
    print('All boxes, positive axial expansion, auxiliary identities and constraint overlaps checked')
if __name__=='__main__':main()
