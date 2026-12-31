"""All trials for a short autonomous read, with integer interval endpoints."""
from math import isqrt
from phases import U, trace, cosine_inputs


class I:
    def __init__(self,a,b=None):
        self.a=a*U if b is None else a
        self.b=a*U if b is None else b
        assert self.a<=self.b

    def __neg__(self):
        return I(-self.b,-self.a)

    def __add__(self,z):
        if isinstance(z,int):
            z=I(z)
        return I(self.a+z.a,self.b+z.b)

    __radd__=__add__

    def __sub__(self,z):
        return self+-z

    def __mul__(self,z):
        if isinstance(z,int):
            z=I(z)
        if not isinstance(z,I):
            return NotImplemented
        p=[x*y for x in (self.a,self.b) for y in (z.a,z.b)]
        return I(min(p)//U,-((-max(p))//U))

    __rmul__=__mul__

    def __truediv__(self,z):
        if isinstance(z,int):
            z=I(z)
        assert z.a>0
        return self*I(U**2//z.b,-((-U**2)//z.a))

    def root(self):
        assert self.a>=0
        return I(isqrt(U*self.a),isqrt(U*self.b)+1)


class Z:
    def __init__(self,r,i=I(0)):
        self.r=r
        self.i=i

    def __add__(self,z):
        return Z(self.r+z.r,self.i+z.i)

    def __neg__(self):
        return Z(-self.r,-self.i)

    def __sub__(self,z):
        return self+-z

    def __mul__(self,z):
        if isinstance(z,Z):
            return Z(self.r*z.r-self.i*z.i,self.r*z.i+self.i*z.r)
        return Z(self.r*z,self.i*z)

    __rmul__=__mul__

    def mass(self):
        return self.r*self.r+self.i*self.i


def add(a,b):
    return tuple(x+y for x,y in zip(a,b))


def mul(a,k):
    return tuple(x*k for x in a)


def chi(a):
    return a[0],-a[1]


def onsite(a):
    return add(mul(chi(a),I(-2)/3),mul(a[::-1],I(5).root()/3))


def mass(a):
    return a[0].mass()+a[1].mass()


def coeff(x,t):
    c=I(*trace(x,t))
    prev=I(*trace(x,t-1))
    x=I(*x)
    b=(prev-c*x)/(I(1)-x*x)
    return Z(c+(2*x-1)*b/2,-b/2),Z(-b/2,b/2)


def branch(w,row):
    L=(I(6)-I(14*w)/3+w*w).root()
    spin=add(mul(chi(row),I(7)/3-w),mul(row[::-1],I(5).root()/3))
    return mul(spin,I(1)/L)


def read(t,s,src):
    assert s in (-1,1) and src in (-1,1)
    u,v=7+3*s*I(6).root(),I(5).root()
    r=u*u+v*v
    psi=(Z(u),Z(v))
    ix=0 if s>0 else 1
    a=list(zip(*(coeff(x,t) for x in cosine_inputs())))
    out=[]
    for row in a:
        zero=mul(psi,row[ix])
        if src==1:
            def split(w,i):
                b0=(row[i]+row[i+1])*(I(1)/2)
                b1=(row[i]-row[i+1])*(I(1)/2)
                return add(mul(psi,b0),mul(branch(w,psi),b1))
            left,right=split(2,2),split(-2,4)
        else:
            left,right=mul(psi,row[6+ix]),mul(psi,row[8+ix])
        even=mul(add(left,right),I(1)/2)
        odd=mul(add(left,mul(right,-1)),I(1)/2)
        if src<0:
            odd=chi(odd)
        out.append((mul(add(zero,mul(even,src)),I(1)/2),mul(odd,I(src)/2)))
    (F,_),(G,J)=out
    X=add(F,chi(G))
    Y=add(F,mul(chi(J),-1))
    B=add(F,mul(chi(G),-1))
    C=add(F,onsite(G))
    both=(4*mass(X)+2*mass(Y)+mass(B)+mass(C))/(8*r)
    projected=add(add(mul(X,4),mul(Y,2)),add(B,C))
    strict=(projected[0]*u+projected[1]*v).mass()/(64*r*r)
    assert strict.b<=both.a and 0<strict.a and both.b<U
    return both,strict


if __name__=='__main__':
    for t,s in [(844,-1),(844,1),(10327,-1),(10328,-1),(10329,-1),(784522,-1),
                (1298462,1),(1298463,1),(1298464,1)]:
        for q in (1,-1):
            a,b=read(t,s,q)
            if t==1298463:
                assert a.a*1000>993*U and b.a*1000>991*U
            if t in (1298462,1298464):
                assert a.b*10<9*U
            if 10327<=t<=10329:
                assert a.a*1000>895*U
            def show(x):
                d=10**10
                y=x.a*d//U
                assert x.b*d<(y+1)*U
                return y
            print("t",t,"spin",s,"sign",q,"both",show(a),"also restored",show(b))
    print("Lower endpoints / 10^10, bracket widths 10^-10.")
