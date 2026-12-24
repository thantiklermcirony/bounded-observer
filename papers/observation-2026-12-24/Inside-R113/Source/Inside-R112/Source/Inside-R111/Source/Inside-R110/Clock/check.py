"""R110. Integer interval Taylor enclosures, adapted from R109 Seed."""
from fractions import Fraction as F
from functools import reduce

unit=1<<100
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
def multiply(a,b):
    return [sum((a[i]*b[j-i] for i in range(j+1)),asbox(0)) for j in range(len(a))]

def ratio(a,b):
    assert a.lo>0 and b.lo>0
    return Ball(a.lo*unit//b.hi,-((-a.hi*unit)//b.lo))


def rates(state,k,load,eta):
    # Last coefficient of each series.
    z,n,l,D,Q,U,p,v,s,c,chi,M,N=state
    def mul(*args):
        head=reduce(multiply,args[:-1])
        return sum((x*y for x,y in zip(head,reversed(args[-1]))),asbox(0))
    one=[asbox(1)]+[asbox(0)]*(len(z)-1)
    g=[x-y for x,y in zip(one,z)]
    f=multiply(g,g)
    mu=[x+eta*y for x,y in zip(one,f)]
    Ql=multiply(Q,l)
    lU=multiply(l,U)
    LP=multiply(l,p)
    return [one[-1], -mul(n,n), -load*mul(mu,Ql,l,l),
            -mul(n,D)+3*mul(lU,s,s)/2+load*(mul(mu,Ql,n)/2-2*eta*mul(g,Ql)),
            mul(Ql,D), -mul(lU,p),
            -mul(n,p)-(mul(lU,v,v)-mul(lU,s,s))/2,
            -mul(n,v)+mul(LP,v)-mul(l,s,c), mul(l,c,v), -k*mul(l,s,v),
            Ql[-1], mul(Ql,f), mul(Ql,f,z,z)]


def jets(state,k,load,eta,order):
    y=[[x] for x in state]
    for i in range(1,order+1):
        for series,rate in zip(y,rates(y,k,load,eta)):
            series.append(rate/i)
    return y


def ok(x):
    return x.lo<=0<=x.hi


def trial(k,load,eta,steps,degree):
    e=asbox(eta)
    u=asbox(load)
    state=list(map(asbox,[0,F(1,4),1,F(1,8)+load*(1+eta),1,F(1,4),0,F(1,2),0,1,0,0,0]))
    h=asbox(F(1,steps))
    span=Ball(0,h.hi)
    dr=Ball(-unit//8,unit//8)
    for j in range(steps):
        region=[x+dr for x in state]
        vals=rates([[x] for x in region],k,u,e)
        assert all((x+span*a).inside(y) for x,a,y in zip(state,vals,region))
        assert (region[4]*region[2]).hi<2*unit and region[4].hi<2*unit
        poly=jets(state,k,u,e,degree-1)
        rem=jets(region,k,u,e,degree)
        state=[]
        for series,bound in zip(poly,rem):
            val=bound[degree]
            for coeff in reversed(series):
                val=val*h+coeff
            state.append(val)
        z,n,l,D,Q,U,p,v,s,c,chi,M,N=state
        assert ok(c*c+k*s*s-1)
        assert ok(l*(1+u*(chi+e*M))-1)
        mu=1+e*(1-z)*(1-z)
        energy=p*p+U*(v*v+s*s)
        assert ok(n*l*D+n*n/4-l*l*(3*energy/4+u*Q*mu*n))
    return chi,M,N,ratio(N,M)


def inside(x,lo,hi):
    return F(lo)*unit < x.lo and x.hi < F(hi)*unit


def verify():
    eta=F(1,100)
    load=F(1,64)
    r=asbox(F(1,2*10**6)).hi
    low=Ball(0,r)
    high=asbox(load)+Ball(-r,r)
    assert F(2,10**7)/(F("0.343")-F(4,10**7)) < F(6,10**7)
    for steps,degree in [(24,8),(32,9)]:
        print("steps",steps,"order",degree,"entries: chi M N N/M")
        for k in (-1,1):
            chi,M,N,R=trial(k,load,0,steps,degree)
            if k==-1:
                assert inside(chi,"1.0604749929","1.0604749930")
                assert inside(M,"0.3434743700","0.3434743701")
            else:
                assert inside(chi,"1.0604349297","1.0604349298")
                assert inside(M,"0.3434730408","0.3434730409")
            print("pressureless K",k,"chi",chi.show(11),"weighted",M.show(11))
        for name,band,cut in [("weak",low,F("0.10296287")),
                              ("loaded",high,F("0.10290969"))]:
            data=[trial(k,band,eta,steps,degree) for k in (-1,1)]
            for k,row in zip((-1,1),data):
                chi,M,N,R=row
                assert inside(M,"0.343","0.344")
                margin=F(6,10**7)
                if k==-1:
                    assert R.lo > (cut+margin)*unit
                else:
                    assert R.hi < (cut-margin)*unit
                print(name,"K",k,*[x.show(11) for x in row])
            assert data[0][0].lo-data[1][0].hi>F(38,10**6)*unit
            if name=="loaded":
                assert inside(data[0][3],"0.10291032","0.10291055")
                assert inside(data[1][3],"0.10290884","0.10290907")
            else:
                assert inside(data[0][3],"0.10296358","0.10296370")
                assert inside(data[1][3],"0.10296205","0.10296217")
    print("Both bands and both orders pass with absolute angle errors <= 2e-7 rad")


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Use Python with assertions enabled")
    verify()
