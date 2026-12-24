"""Opposed stations and two stored bits. Bounds use Arb. The search uses floats."""
from flint import arb, ctx
from math import fsum
ctx.prec=176
if not __debug__:
    raise RuntimeError("assertions required")
tables=[
(25,((6,8),(7,8),(7,9)),((7,7),(6,9),(8,8))),
(100,((7,40),(23,44),(24,27)),((7,44),(23,24),(27,40)))]
m=arb(1)/4
def angular(x,y):
    import numpy as np
    from scipy.special import roots_legendre
    from numpy.polynomial.legendre import legvander
    z=1-x-y;q=np.sqrt(z*z-1/16);t=1-(x+y-15/32)/(x*y)
    mu,w=roots_legendre(240)
    # Deterministic quadrature on a separate formula for the recoil Legendre moment.
    b=legvander(mu,240)[:,2:].T@(w/(512*(z-q*mu)**3))
    angles=np.array([t,-(x+y*t)/q,-(y+x*t)/q])
    out=[]
    prev=np.zeros(3);cur=np.ones(3)
    for l in range(8193):
        if l>=2:
            d=b[l-2] if l<=240 else 0.
            v=x*x+y*y+d*d+2*(x*y*cur[0]+x*d*cur[1]+y*d*cur[2])
            out.append(v*2*(2*l+1)/((l-1)*l*(l+1)*(l+2)))
        prev,cur=cur,((2*l+1)*angles*cur-l*prev)/(l+1)
    return out
def event(i,j,n):
    x=arb(i)/n
    y=arb(j)/n
    u=(1-m*m)/2
    z=1-x-y
    t=x+y-u
    assert 0<t<2*x*y and z>m
    L=lambda f:f*(2*f).log()
    def J(g):
        return (g*g-m**4/2)*(g/m**2).acosh()/(g*g-m**4).sqrt()
    C=arb(1)/2-2*(z*z-m*m/2)*(z/m).acosh()/(z*z-m*m).sqrt()-2*(L(x)+L(y))
    mix=lambda a,b:L(a)+L(b)-(a+b)*m.log()
    P=C+m*m/2+2*(L(t)+mix(u-y,u-x))
    Q=C+J(2*z*z-m*m)+L(2*x*x)+L(2*y*y)+2*(L(2*x*y-t)+mix(2*x*z-u+y,2*y*z-u+x))
    p=angular(i/n,j/n)
    assert abs(float(P)-fsum(p))<3.1e-8
    assert abs(float(Q)-fsum((-1)**k*a for k,a in enumerate(p)))<3.1e-8
    return P,Q

def pair(n,A,B):
    marg=lambda law:(sorted(v for row in law for v in row),sorted(map(sum,law)))
    assert marg(A)==marg(B) and not set(A)&set(B)
    rs=[]
    for law in (A,B):
        P,Q=[sum(row)/len(law) for row in zip(*(event(i,j,n) for i,j in law))]
        rs.append((P,Q/P))
        assert (P-Q)>0 and P>0 and (Q/P).rad()<arb('1e-40')
        print(n,'P Q rho',*(f'{float(v):.12f}' for v in (P,Q,Q/P)))
    assert rs[0][0].overlaps(rs[1][0])
    return rs[0][0],rs[0][1],rs[1][1]

def certify():
    _,u,v=pair(*tables[0])
    P,r,s=pair(*tables[1])
    assert (r-s)>142*(u-v)>0
    print('gain in absolute correlation difference %.6f'%float((r-s)/(u-v)))
    t=arb(14)/5
    M=128
    h2=(1-m*m)**2/P
    def bounds(d):
        assert d<M
        return (-d/(1-d/M)).exp(),(-d*(1-t*t*h2/(3*M))).exp()
    def parity(r):
        l1,u1=bounds(t*t*(1-r));l2,u2=bounds(t*t*(1+r))
        return (l1-u2)/2,(u1-l2)/2
    a=parity(r)[0]; b=parity(s)[1]
    thresh=arb(43)/200
    slack=arb(2)/2**14
    margin=arb(28)/1000
    assert a-thresh>margin+slack and thresh-b>margin+slack
    error=(-12000*margin**2/2).exp()
    assert error<arb('0.01')
    print('parity A lower, B upper, Hoeffding bound for 12000 windows',*(f'{float(v):.9f}' for v in (a,b,error)))
    print('PASS arithmetic enclosures, second angular calculation, one-bit comparison')
if __name__=='__main__':
    certify()
