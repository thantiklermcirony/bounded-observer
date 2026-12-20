"""Same walk, two area gradients. All bounds below use exact fractions.
We certify inclusion of ideal synthetic amplitudes by enclosing radicals.
"""
from fractions import Fraction as F
from itertools import product
from math import isqrt
import csv
from certify import bracket, trim, getdata


class I:
    def __init__(self,x,y=None):
        self.l,self.h=F(x),F(x if y is None else y)
        assert self.l<=self.h
    def __neg__(self): return I(-self.h,-self.l)
    def __add__(self,b):
        b=iv(b)
        return I(self.l+b.l,self.h+b.h)
    __radd__=__add__
    def __sub__(self,b): return self+(-b)
    def __rsub__(self,b): return b+(-self)
    def __mul__(self,b):
        b=iv(b)
        v=[x*y for x,y in product([self.l,self.h],[b.l,b.h])]
        return I(min(v),max(v))
    __rmul__=__mul__
    def __truediv__(self,b):
        b=iv(b)
        assert b.l*b.h>0
        return self*I(1/b.h,1/b.l)
    def __rtruediv__(self,b):return iv(b)/self
    def sqrt(self):
        assert self.l>=0
        n=10**23
        return I(F(isqrt(self.l*n*n//1),n),F(isqrt(self.h*n*n//1)+1,n))
    def endpoints(self):return [trim(self.l,1),trim(self.h,-1)]
    def mid(self):return (self.l+self.h)/2
    def has(self,x):return self.l<=x<=self.h


def iv(x): return x if isinstance(x,I) else I(x)


def dot(a,b):return sum(x*y for x,y in zip(a,b))


def translate(states,v,direction):
    out={}
    for x,psi in states.items():
        t=dot(v,psi)
        for y,m in [(x,[u-t*w for u,w in zip(psi,v)]),(x+direction,[t*w for w in v])]:
            out[y]=[u+w for u,w in zip(out.get(y,[0,0,0]),m)]
    return out


def simulate(l,r,v):
    a=[r.sqrt(),0,(1-r).sqrt()]
    b=[0,l.sqrt(),(1-l).sqrt()]
    d={0:v}
    out={}
    for t in range(4):
        for x,w in d.items():
            out[t,x]=iv(dot(v,w))
        if t<3:
            d=translate(translate(d,b,-1),a,1)
            d={x:[i,j,-k] for x,(i,j,k) in d.items()}
    return out


def check_inputs():
    for (eta,s),sample in getdata().items():
        u=-s*F(2,25)
        g=I(F(81,100)-F(4,625)+u*u).sqrt()
        n=2*g/9
        z=n/(1+2*n)
        trace=-eta*u*(2*z*(1-z)*u*u/g+3*z*g)
        det=2*z*(eta*(1+2*z)*u*u-1)
        discr=(trace*trace-4*det).sqrt()
        ideal=simulate((discr-trace)/2,(discr+trace)/2,[F(4,5),F(3,5),0])
        for key,x in sample.items():
            for p in (14,16,20,24):
                y=F(round(x*2**p),2**p)
                assert (ideal[key]-y).l>=-F(1,2**p)
                assert (ideal[key]-y).h<= F(1,2**p)
    print("PASS  Exact radical enclosures for the work test at all four precisions.")


def infer(data,J,u,h,p):
    a,T,D=[I(*ab) for ab in bracket(data,p,geometry=True)]
    d=T-a
    c=-J*D-u*h*d
    X=u*J*c/(J*a+u*h)
    assert X.l>0
    return X-u*u,J/X.sqrt()


def run():
    # h=dp/d(rho)=1/4, physical sound speed 1/2, B=5/4, label speed 2/5
    s=I(F(1,2)).sqrt()
    v=[s,-s,0]
    raw=simulate(I(F(2,5)),I(F(2,5)),v)
    data={k:w.mid() for k,w in raw.items()}
    out=[]
    for p in [14,16,20,24]:
        for key,x in data.items():
            y=F(round(x*2**p),2**p)
            assert (raw[key]-y).l>=-F(1,2**p) and (raw[key]-y).h<=F(1,2**p)
        for M,R in [(F(1,5),2),(F(2,5),4)]:
            for e in (0,16):
                ref=1-2*M/R
                actual=ref+e*M*M/R**4
                u=F(-1,10)
                j=I(actual+u*u).sqrt()*F(5,4)
                center=F(round(j.mid()*2**p),2**p)
                rad=F(1,2**p)
                J=I(center-rad,center+rad)
                assert J.l<=j.l<=j.h<=J.h
                C,B=infer(data,J,u,F(1,4),p)
                assert C.has(actual) and B.has(F(5,4))
                if p>=20: assert C.has(ref)==(e==0)
                print(R,e,p,"C",C.endpoints(),"B",B.endpoints())
                out.append([R,str(M),e,p,str(center),float(actual),*C.endpoints(),*B.endpoints()])
    with open("geometry.csv","w",newline="") as f:
        w=csv.writer(f)
        w.writerow("R,M,correction,bits,J_nominal,C_true,C_lower,C_upper,B_lower,B_upper".split(","))
        w.writerows(out)
    with open("density.csv","w",newline="") as f:
        w=csv.writer(f)
        w.writerow(["tick","site","amplitude_24bits"])
        for (t,x),q in sorted(data.items()):w.writerow([t,x,str(F(round(q*2**24),2**24))])
    print("PASS  Same port records, independently rounded area gradient, two laws, two scales.")


if __name__=="__main__":
    if not __debug__: raise RuntimeError("Enable assertions")
    check_inputs()
    run()
