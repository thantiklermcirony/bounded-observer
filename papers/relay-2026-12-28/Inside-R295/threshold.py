"""A signed polynomial certificate for the four-zero width.
Exact fractions and real root isolation, plus one independent matrix check.
"""
import sympy as s
import numpy as np
from math import acos,pi,sqrt
from scipy.linalg import expm

def certificate():
    l,b,x=s.symbols('l b x')
    p=64*l**6+96*l**5-32*l**4-72*l**3+10*l+1
    lo,hi=s.Rational(-108656,10**6),s.Rational(-108655,10**6)
    assert s.Poly(p,l).count_roots(lo,hi)==1
    assert p.subs(l,lo)*p.subs(l,hi)<0
    b0=-(8*l**3+4*l**2-4*l-1)/(32*l**4+32*l**3-8*l**2-8*l)
    # Reduce at every product to keep the exact polynomials small.
    # Polynomial inversion succeeds only for units modulo p.
    from functools import lru_cache
    P=s.Poly(p,l,domain=s.QQ)
    def scalar(x):return s.Poly(x,l,domain=s.QQ)
    @lru_cache(None)
    def reduced(expr):
        if expr==b:return reduced(b0)
        if expr==l or expr.is_Rational:return scalar(expr)
        if expr.is_Add:return sum(map(reduced,expr.args),scalar(0))%P
        if expr.is_Mul:
            t=scalar(1)
            for y in expr.args:t=t*reduced(y)%P
            return t
        if expr.is_Pow:
            r,n=expr.args
            t=reduced(r)
            if n<0:t=t.invert(P)
            return t**abs(int(n))%P
        raise ValueError(expr)
    def zero(expr):assert reduced(expr).is_zero
    def pos(expr):
        f=reduced(expr)
        assert f.count_roots(lo,hi)==0
        assert f.eval(hi)>0
    pos(b-s.Rational(7158,10000))
    pos(s.Rational(7159,10000)-b)
    zero(8*l**2*b**2-2*l**2-2*b**2+1)
    v=(4*b**2-1)/(8*(b*b-l*l)*(1-l*l))
    w=(1-4*l*l)/(8*(b*b-l*l)*(1-b*b))
    h=1-v-w
    for y in (v,w,h):pos(y)
    def mean(f):
        return v*f.subs(x,l)+w*f.subs(x,b)+h*f.subs(x,1)
    for k in (2,3,4,6):
        zero(mean(s.chebyshevt(k,x)))
    den=2*b*(b+1)**2*(b+l)**2*(l+1)
    g=(4*b*b*l+4*b*b+8*b*l+6*b+3*l+3)/den
    H=(2*b+l+1)*g
    j=(8*b**3*l+6*b**3+4*b*b*l*l+16*b*b*l+12*b*b+6*b*l*l+12*b*l+6*b+3*l*l+3*l)/den
    for y in (g,H,2*g*l+H,g*l*l+H*l+j):pos(y)
    D=(x-l)*(1-x)*(x-b)**2*(g*x*x+H*x+j)
    A=s.Poly(D+s.chebyshevt(3,x),x,domain="EX")
    for i in (1,3,5):zero(A.nth(i))
    const=sum(A.nth(2*k)*s.binomial(2*k,k)/4**k for k in range(4))
    zero(const)
    r=s.nsolve(p,l,-.109,prec=55)
    def val(f):return float(f.subs(b,b0).subs(l,r))
    L,B,V,W,R=map(val,[l,b,v,w,h])
    states=np.array([2*acos(L),-2*acos(L),2*acos(B),-2*acos(B),0.])
    psi=np.sqrt(np.array([V/2,V/2,W/2,W/2,R]))
    for t in [1.,1.5,2.,3.]:
        assert abs(psi@expm(-1j*t*np.diag(states))@psi)<2.e-13
    print("Exact root isolation, signs, moments and dual polynomial passed.")
    print("l %.12f b %.12f width/pi %.12f"%(L,B,4*acos(L)/pi))
    print("Weights at l, b, 1: %.12f %.12f %.12f"%(V,W,R))
    print("Five-level witness confirmed all four zeros.")
if __name__=='__main__':certificate()
