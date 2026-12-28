"""R313. Finite replay of the continuous-input proof."""
from fractions import Fraction as F
from itertools import combinations
from math import sqrt
import numpy as np
assert __debug__

R=F(4864,3375)
C=sqrt(float(R))
r=(C-1)/(C+1)
assert r<0.1

def minimum(k):
    d=2
    while d*(d-1)<k:
        d+=1
    return d

def replay(k):
    d=minimum(k)
    I=np.eye(d)
    H=[]
    for i,j in combinations(range(d),2):
        for angle in (1,1j):
            a=np.zeros((d,d),complex)
            a[i,j],a[j,i]=angle,angle.conjugate()
            H.append(a)
    H=H[:k]
    b=np.array([r**(a/2)/sqrt(2) for a in range(1,k+1)])
    assert 2*b.sum()<1
    F2=np.eye(d*d,dtype=complex)/2
    F2+=r/(4*b[0])*(np.kron(I,H[0])-np.kron(H[0],I))
    for a in range(1,k):
        F2+=r**(2*a+1)/(8*b[a-1]*b[a])*(np.kron(H[a-1],H[a])-np.kron(H[a],H[a-1]))
    assert np.max(abs(np.linalg.eigvalsh(F2)-.5))<.25
    states=[]
    for w in np.linspace(1,float(R),19):
        u=(w-float(C))/(w+float(C))/r
        rho=(1-2*b.sum())*I/d + sum(v*(op@op+u**a*op) for a,(v,op) in enumerate(zip(b,H),1))
        assert np.min(np.linalg.eigvalsh(rho))>0 and abs(np.trace(rho)-1)<1e-14
        states.append((w,rho))
    err1=err2=0.
    for q in np.geomspace(.001,1000,49):
        p=q/(q+float(C))
        E=p*I-p*(1-p)*sum(r**a/v*(2*p-1)**(a-1)*op for a,(v,op) in enumerate(zip(b,H),1))
        assert np.max(abs(np.linalg.eigvalsh(E)-.5))<.5
        for w,A in states:
            err1=max(err1,abs(np.trace(E@A)-q/(q+w)))
    for w,A in states:
        for q,B in states:
            err2=max(err2,abs(np.trace(F2@np.kron(A,B))-q/(q+w)))
    ub1=r**(k+1)/(2*(1-r))
    ub2=r**(2*k+1)/(1+r*r)
    assert err1<=ub1+4e-15 and err2<=ub2+4e-15
    print(k,2*k+1,d,'%.6g %.6g'%(ub1,ub2))

print('moments, classical labels, dimension, one-sided and two-sided upper bounds')
for k in [1,2,3,4,5,6,10,16]:
    replay(k)
print('All grids passed. Finite comparisons allow 4e-15 for numerical rounding.')

print('Tolerance denominator, exact reuse cost for a continuum, nine-block menu cost')
weights=[1+j*F(1489,27000) for j in range(9)]
for b in [100,200,206,1000,10000,100000,1000000,10000000]:
    a=F(b+2,b-2)**2
    # Propose a ceiling with logarithms, certify both sides by exact rational bounds.
    import decimal as dec
    with dec.localcontext() as ctx:
        ctx.prec=54
        ln=lambda x:(dec.Decimal(x.numerator)/x.denominator).ln()
        t=ln(R)/ln(a)
        m=1+int(t)
        assert min(m-t,t-(m-1)) > dec.Decimal('1e-20')
    # log(y)=2 atanh((y-1)/(y+1)) with a rational tail bound
    def log_bounds(y):
        t=(y-1)/(y+1)
        assert 0<t<1
        low=2*sum(t**(2*i+1)/(2*i+1) for i in range(18))
        return low,low+2*t**37/(37*(1-t*t))
    l,u=log_bounds(a)
    A,B=log_bounds(R)
    assert (m-1)*u<A<=B<=m*l
    if b<100000: assert a**(m-1)<R<=a**m
    start=None
    count=0
    for w in weights:
        if start is None or w>start*a:
            count+=1
            start=w
    print(b,m,count)
