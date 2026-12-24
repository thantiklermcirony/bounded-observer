"""Integer outward-rounded interval Taylor proof of the finite response.
All arithmetic for the enclosures uses outward rounded rational operations.
"""
from fractions import Fraction as F
from functools import reduce
from operator import mul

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
    I=[Jet() for j in range(13)]
    z,t,p,x,v,w,b,U,E,B,L,J,D=I
    d=F(3,20)
    if stage=="free":
        f=fp=0
    else:
        h=z*(1-z)
        f=h*h*h*(64*amp)
        fp=h*h*(1-2*z)*(192*amp/d)
    n=t.inv()
    g=x*(x*x-1)
    H=F(1,5)+f*g*D
    R=(p*p+v*v*U+b*b+H)*t*F(3,4)-n*F(1,4)
    rhs=[p*(1/d),t*0+1,
         -n*p-U*v*v*F(1,2)-fp*g*D*F(1,2),
         v,(p-n)*v-E*f*(3*x*x-1)*D*F(1,2),
         b,-n*b-f*g*D*F(1,2),-p*U,p*E,R,R*L,L,b*D]
    if stage=="active":
        speed=p.inv()*d
        rhs=[t*0+1]+[e*speed for e in rhs[1:]]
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
        z,t,p,x,v,w,b,U,E,B,L,J,D=region
        minimum=min(minimum,p.lo)
        if trace and i%(max(1,N//8))==0:print(stage,i,p.show(),x.show(),t.show())
        if stage!="free":
            hh=4*z*(1-z)
            r=amp*hh*hh*hh*x*(x*x-1)*D
            assert bounded(r,F(-3,20),F(3,20)), (i,r.show())
        if stage=="early":
            assert z.hi<unit
            if i:assert z.lo>0
            else:assert p.lo>0
        if stage=="active":assert p.lo>0
        if stage=="free":assert p.lo>0
        assert B.hi<unit and x.lo>-2*unit and x.hi<2*unit
        jets_top=jets(region,order)
        jets_left=jets(state,order-1)
        for k,(top,left) in enumerate(zip(jets_top,jets_left)):
            val=top[-1]
            for coeff in reversed(left):val=val*h+coeff
            state[k]=val
    return state,minimum
def initial(sign):
    return list(map(asbox,[0,4,F(1,4),sign,0,0,0,F(1,4),4,0,1,0,1]))

def solve(sign,n,d,trace=False):
    a=F(3,10)
    state,lo=advance("active",a,initial(sign),one,n,d,trace)
    t=state[1]
    assert bounded(t,F(47,10),F(49,10))
    poweroff=state[:]
    charge=t*state[6]
    print(sign,"end",t.show(),"charge",charge.show(11))
    state,lower=advance("free",a,state,5-t,n//8,d,trace)
    z,t,p,x,v,w,b,U,E,B,L,J,D=state
    assert t.lo<=5*unit<=t.hi
    print("p lower",Ball(min(lo,lower),min(lo,lower)).show(5),"L",L.show(10),"J",J.show(10),"B",B.show(10))
    assert min(lo,lower)*25>unit
    expected=F(".009206600") if sign>0 else F(".012291827")
    assert bounded(charge,expected-F("1e-9"),expected+F("1e-9"))
    tau=F("1.502830") if sign>0 else F("1.502398")
    assert bounded(J,tau-F("1e-6"),tau+F("1e-6"))
    # Independent first integral of the analytic system at switch-off and at T=5.
    for sample in (poweroff,state):
        _,t0,p0,x0,v0,w0,b0,U0,E0,B0,L0,J0,D0=sample
        energy=p0*p0+U0*v0*v0+b0*b0
        identity=t0*t0*energy+4*t0*b0-1
        assert identity.lo<=0<=identity.hi
    print("memory at T=5",w.show(10),"drift X",x.show(8))
    return state,charge

if __name__=="__main__":
    for n,d in ((128,10),(160,11)):
        print("Active steps",n,"terms through degree",d)
        for sign in [1,-1]:solve(sign,n,d)
    test,_=advance("early",F(1,2),initial(-1),asbox(F(23,40)),128,10)
    assert test[2].hi*20<-unit
    print("Overdrive at T=4.575, z",test[0].show(),"p",test[2].show())
    print("PASS")
