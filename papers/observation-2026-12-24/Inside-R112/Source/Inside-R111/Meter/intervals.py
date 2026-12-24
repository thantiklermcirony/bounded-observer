"""R111. Derived from Source/Inside-R110/Quantum/check.py. t denotes area here. r=d(area)/dT.
All arithmetic for the enclosures uses outward rounded rational operations.
"""
from fractions import Fraction as F

load=F(1,64)
beam=F(1,1024)
unit=1<<112
class Ball:
    def __init__(self,x,y):
        assert type(x)==type(y)==int and x<=y
        self.lo,self.hi=x,y
    def __neg__(self):return Ball(-self.hi,-self.lo)
    def __add__(self,b):
        b=asbox(b)
        return Ball(self.lo+b.lo,self.hi+b.hi)
    __radd__=__add__
    def __sub__(self,b):return self+-asbox(b)
    def __rsub__(self,b):return b+-self
    def __mul__(self,b):
        b=asbox(b)
        vals=[x*y for x in (self.lo,self.hi) for y in (b.lo,b.hi)]
        return Ball(min(vals)//unit,-((-max(vals))//unit))
    __rmul__=__mul__
    def __truediv__(self,n):
        assert type(n)==int and n>0
        return Ball(self.lo//n,-((-self.hi)//n))
    def inside(self,b):return b.lo<self.lo and self.hi<b.hi
    def show(self,p=9):
        l=self.lo*10**p//unit
        r=-((-self.hi*10**p)//unit)
        return f'[{l},{r}] / 10^{p}'
def asbox(x):
    if isinstance(x,Ball):return x
    v=F(x)*unit
    return Ball(v.numerator//v.denominator,-((-v.numerator)//v.denominator))

def inverse(b):
    assert b.lo>0
    return Ball(unit**2//b.hi,-((-unit**2)//b.lo))
def cover(x,y):
    return Ball(min(x.lo,y.lo),max(x.hi,y.hi))
def widen(x,n=16):
    r=(x.hi-x.lo)//n+4
    return Ball(x.lo-r,x.hi+r)
def bounded(x,a,b):
    return x.inside(Ball(asbox(a).hi,asbox(b).lo))
# Formal series. Build a directed graph for one vector field.
zero=asbox(0)
one=asbox(1)
graph=[]
class Jet:
    def __init__(self,step=None):
        self.a=[]
        if step:
            graph.append((self.a,step))
    def __neg__(self):
        return Jet(lambda i:-self.a[i])
    def __mul__(self,b):
        if not isinstance(b,Jet):
            v=asbox(b)
            return Jet(lambda i:self.a[i]*v)
        return Jet(lambda i:sum((self.a[l]*b.a[i-l] for l in range(i+1)),zero))
    __rmul__=__mul__
    def __add__(self,b):
        if isinstance(b,Jet):return Jet(lambda i:self.a[i]+b.a[i])
        return Jet(lambda i:self.a[i]+b if not i else self.a[i])
    __radd__=__add__
    def __sub__(self,b):return self+-b
    def __rsub__(self,b):return -self+b
    def inv(self):
        def step(i):
            if i==0:return inverse(self.a[0])
            return -out.a[0]*sum((self.a[l]*out.a[i-l] for l in range(1,i+1)),zero)
        out=Jet(step)
        return out

def field(stage,amp):
    graph.clear()
    I=[Jet() for j in range(14)]
    z,t,p,x,v,w,b,U,E,B,L,J,r,D=I
    d=F(3,20)
    if stage=="free":
        f=fp=0
    else:
        h=z*(1-z)
        f=h*h*h*(64*amp)
        fp=h*h*(1-2*z)*(192*amp/d)
    n=r*t.inv()
    g=x*(x*x-1)
    H=F(1,5)+f*g*D
    R=((p*p+v*v*U+b*b+H)*t*F(3,4)+L*load+beam)*r.inv()-n*F(1,4)
    rhs=[p*(1/d),r,
         -n*p-U*v*v*F(1,2)-fp*g*D*F(1,2),
         v,(p-n)*v-E*f*(3*x*x-1)*D*F(1,2),
         b,-n*b-f*g*D*F(1,2),-p*U,p*E,R,R*L,L,L*load,b*D]
    if stage=="active":
        speed=p.inv()*d
        rhs=[t*0+1]+[e*speed for e in rhs[1:]]
    else:
        speed=r.inv()
        rhs=[e*speed for e in rhs]
    def jets(state,order):
        for y,x0 in zip(I,state):y.a[:]=[x0]
        for a,op in graph:a.clear()
        for j in range(order):
            for a,op in graph:a.append(op(j))
            for y,r in zip(I,rhs):y.a.append(r.a[j]/(j+1))
        return [y.a[:] for y in I]
    return jets

def advance(stage,amp,state,span,N,order,trace=False,visit=None):
    h=span/N
    rng=Ball(0,h.hi)
    jets=field(stage,amp)
    minimum=state[2].lo
    for i in range(N):
        region=[widen(x) for x in state]
        for m in range(40):
            bounds=jets(region,1)
            end=[x+rng*b[1] for x,b in zip(state,bounds)]
            if all(x.inside(y) for x,y in zip(end,region)):break
            region=[y if x.inside(y) else widen(cover(x,y)) for x,y in zip(end,region)]
        else:raise ArithmeticError("inclusion failed at "+str((stage,i,N)))
        z,t,p,x,v,w,b,U,E,B,L,J,r,D=region
        assert r.lo>0 and L.lo>0 and L.hi<3*r.lo
        assert bounded(r,F('.99'),F('1.08')) and bounded(L,F('.99'),F(3))
        assert x.lo>-2*unit and x.hi<2*unit and B.hi*2<3*unit and B.lo*10>-unit
        minimum=min(minimum,p.lo)
        if trace and i%(max(1,N//8))==0:print(stage,i,p.show(),x.show(),t.show())
        if stage!="free":
            hh=4*z*(1-z)
            correction=amp*hh*hh*hh*x*(x*x-1)*D
            assert bounded(correction,F(-3,20),F(3,20))
        if stage=="active":assert p.lo>0
        if stage=="free":assert p.lo>0
        if visit:visit(region)
        jets_top=jets(region,order)
        jets_left=jets(state,order-1)
        for k,(top,left) in enumerate(zip(jets_top,jets_left)):
            val=top[-1]
            for coeff in reversed(left):val=val*h+coeff
            state[k]=val
    return state,minimum
def initial(sign):
    return list(map(asbox,[0,4,F(1,4),sign,0,0,0,F(1,4),4,0,1,0,1,1]))

box=asbox
def around(x,r):
    return Ball(box(x-r).lo,box(x+r).hi)
def start(sign,z0,delta):
    y=initial(sign)
    z,t,p,x,v,w,b,U,E,B,L,J,r,D=[around(F(a.lo,unit),12*z0) for a in y]
    assert all(a.lo==a.hi for a in y)
    # First-exit enclosure for 0 <= z <= z0 with arbitrary monotone switching.
    z=Ball(0,box(z0).hi)
    s=Ball(0,unit)
    f=F(3,10)*(4*z*(1-z))*(4*z*(1-z))*(4*z*(1-z))
    fp=384*z*z*(1-z)*(1-z)*(1-2*z)
    g=x*(x*x-1)
    H=F(1,5)+f*D*g
    assert bounded(H,F(1,10),F(3,10))
    damping=r*inverse(t)
    G=F(3,4)*(p*p+v*v*U+b*b+H)*t
    P=(G+beam+load*(1+s*(L-1)))*inverse(r)-F(1,4)*damping
    da=F(3,20)*inverse(p)
    assert bounded(da*r,F(1,2),F(2,3))
    assert bounded(P*inverse(r),F(7,10),F(4,5))
    rhs=[p*F(20,3),r,
         -damping*p-U*v*v/2-fp*g*D/2,
         v,(p-damping)*v-E*f*(3*x*x-1)*D/2,b,-damping*b-f*g*D/2,
         -p*U,p*E,P,P*L,L,L*load*s,b*D]
    for i,j in enumerate(rhs):
        assert bounded(da*j,-10,10)
        y[i]=y[i]+box(z0)*da*j
    y[0]=box(z0)
    assert 10*z0<F(1,1000) and y[1].lo>box(4+delta).hi
    return y
