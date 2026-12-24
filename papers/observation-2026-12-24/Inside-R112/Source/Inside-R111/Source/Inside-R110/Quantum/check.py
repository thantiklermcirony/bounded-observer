"""Adapted from R110 Main. t denotes area here. r=d(area)/dT.
All arithmetic for the enclosures uses outward rounded rational operations.
"""
from fractions import Fraction as F

load=F(1,64)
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
    R=((p*p+v*v*U+b*b+H)*t*F(3,4)+L*load)*r.inv()-n*F(1,4)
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

def advance(stage,amp,state,span,N,order,trace=False):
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
        assert x.lo>-2*unit and x.hi<2*unit and B.hi<unit
        minimum=min(minimum,p.lo)
        if trace and i%(max(1,N//8))==0:print(stage,i,p.show(),x.show(),t.show())
        if stage!="free":
            hh=4*z*(1-z)
            correction=amp*hh*hh*hh*x*(x*x-1)*D
            assert bounded(correction,F(-3,20),F(3,20))
        if stage=="active":assert p.lo>0
        if stage=="free":assert p.lo>0
        jets_top=jets(region,order)
        jets_left=jets(state,order-1)
        for k,(top,left) in enumerate(zip(jets_top,jets_left)):
            val=top[-1]
            for coeff in reversed(left):val=val*h+coeff
            state[k]=val
    return state,minimum
def initial(sign):
    return list(map(asbox,[0,4,F(1,4),sign,0,0,0,F(1,4),4,0,1,0,1,1]))


def loaded(sign,N=128,d=10):
    a=F(3,10)
    state,lo=advance("active",a,initial(sign),one,N,d)
    t=state[1]
    charge=t*state[6]
    assert bounded(charge,F("0.001"),F("0.010")) if sign>0 else bounded(charge,F("0.010"),F("0.015"))
    print(sign,"end area",t.show(),"charge",charge.show(11))
    assert bounded(t,F(46,10),F(49,10))
    state,_=advance("free",a,state,5-t,N//6,d)
    z,t,p,x,v,w,b,U,E,B,L,J,r,D=state
    assert t.lo<=5*unit<=t.hi
    assert (r-1-load*J).lo<=0<=(r-1-load*J).hi
    print(sign,"J",J.show(12),"A prime",r.show(10))
    return J


def clock(name,plus,minus,radius,b,maximum):
    jp,jm,r=map(F,(plus,minus,radius))
    delta=jp-jm
    gap_upper=F(22,7)/delta
    eps=F(1,10**8)
    strength=(1+75/(8*eps))*gap_upper/2
    error=r+2*b*eps
    loss=(gap_upper*error/2)**2
    assert strength<10**14 and loss<F(maximum) and error<delta
    shifted=(gap_upper*(error+(jp+r)*F(1,10**8))/2)**2
    assert shifted<F(1,10**5)
    print(name, "duration difference", str(delta))
    print("gap upper %.8g error upper %.8g mass sufficient %.8g"%(float(gap_upper),float(loss),float(strength)))
    print("with relative gap error <= 1e-8, error upper %.8g"%float(shifted))
    return jp,jm,r

if __name__=='__main__':
    if not __debug__:raise RuntimeError("Assertions required")
    for load,plus,minus in [(F(0),"1.50283004906","1.50239817935"),
                            (F(1,64),"1.49332091282","1.49290518539")]:
        print("load",load)
        jp,jm,r=clock("direct",plus,minus,"1e-8",3,"8e-8")
        for sign,j in [(1,jp),(-1,jm)]:
            val=loaded(sign)
            assert bounded(val,j-r,j+r)
    clock("earlier pressureless example","1.06047499295","1.06043492975","5e-11",2,"2.5e-6")
    print("PASS")
