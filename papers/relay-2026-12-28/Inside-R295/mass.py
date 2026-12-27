"""R295. Sharp mass outside a full turn. No fitted contacts.
Use exact polynomial elimination and sign isolation throughout.
"""
import sympy as s
from math import acos,pi
import numpy as np

def run():
    b,z,x=s.symbols("b z x")
    f=lambda u:4*u**3-3*u
    A=(4+3*(1+2*b)/b**2)/(2*b*(1+b)**2)
    Q=s.cancel(f(x)+x*(1-x)*(x-b)**2*(A*x*x+A*(1+2*b)*x+3/b**2))
    assert s.cancel(Q-Q.subs(x,-x))==0
    D=s.together(s.diff(Q+f(x),x).subs(x,z)).as_numer_denom()[0]
    v=[0,b,1,-z]
    w=[(8*b**2*z**2-2*b**2-2*z**2+1)/(16*b**2*z**2),
       (1-2*z**2)/(16*b**2*(z-b)*(b*b-1)*(b+z)),
       (8*b**2*z**2-6*b**2-6*z**2+5)/(16*(b*b-1)*(z*z-1)),
       (2*b**2-1)/(16*z**2*(z-b)*(b+z)*(z*z-1))]
    for k,t in enumerate([1,s.Rational(1,2),s.Rational(3,8),s.Rational(5,16)]):
        assert s.cancel(sum(a*u**(2*k) for a,u in zip(w,v))-t)==0
    L=s.fraction(s.cancel(sum(a*f(u) for a,u in zip(w,v))))[0]
    seq=s.subresultants(D,L,z)
    P,=[s.Poly(q,b,domain=s.QQ) for q,j in s.factor_list(seq[-1])[1] if s.degree(q,b)==21]
    lo,hi=s.Rational(7216197125570599,10**16),s.Rational(7216197125570601,10**16)
    assert P.count_roots(lo,hi)==1
    lo,hi=P.refine_root(lo,hi,eps=s.Rational(1,10**75))
    lin=s.Poly(seq[-2],z)
    assert lin.degree()==1
    Z=-lin.nth(0)/lin.nth(1)
    from functools import lru_cache
    @lru_cache(None)
    def reduce(e):
        if e==z:return reduce(Z)
        if e==b or e.is_Rational:return s.Poly(e,b,domain=s.QQ)
        if e.is_Add:return sum(map(reduce,e.args),reduce(s.Integer(0)))%P
        if e.is_Mul:
            q=reduce(s.Integer(1))
            for a in e.args:q=q*reduce(a)%P
            return q
        if e.is_Pow:
            a,n=e.args
            t=reduce(a)
            if n<0:t=t.invert(P)
            return t**abs(int(n))%P
        raise ValueError(e)
    def pos(e):
        q=reduce(e)
        assert q.count_roots(lo,hi)==0 and q.eval(hi)>0
    for eq in (D,L):
        assert reduce(eq).is_zero
    pos(z-s.Rational(54158955433730,10**14))
    pos(s.Rational(54158955433731,10**14)-z)
    for a in w:pos(a)
    pos(w[3]-s.Rational(54983181193,10**12))
    pos(s.Rational(54983181195,10**12)-w[3])
    deriv=s.Poly(s.diff(Q+f(x),x),x)
    # Descending nonzero coefficient signs are -, +, +, -, -.
    for k,sign in enumerate([-1,-1,1,1,0,-1]):
        if sign:pos(sign*deriv.nth(k))
        else:assert deriv.nth(k)==0
    pos(s.diff(Q+f(x),x,2).subs(x,z))
    C=-Q.subs(x,z)-f(z)
    pos(C)
    pos(Q.subs(x,1)+f(1))
    H=s.Poly(Q,x)
    mean=H.nth(2)/2+H.nth(4)*s.Rational(3,8)+H.nth(6)*s.Rational(5,16)
    assert reduce(mean+w[3]*C).is_zero
    a3=H.nth(6)/32
    a2=(H.nth(4)+48*a3)/8
    a1=(H.nth(2)+8*a2-18*a3)/2
    for v0 in (a1,a2,-a3,mean+C*s.Rational(55,1000),
               C*s.Rational(128,100)-1-a1-a2+a3):pos(v0)
    risk=sum(a*a/s.Rational(q,100) for a,q in zip((a1,1,a2,a3),(27,42,25,6)))
    pos((s.Rational(127,100)*C)**2-risk)
    root=s.nsolve(P.as_expr(),b,.72162,prec=65)
    def val(e):return float(reduce(e).as_expr().subs(b,root))
    B,T=val(b),val(z)
    weights=[val(a) for a in w]
    K=[];probs=[]
    for a,u in zip(weights,[0,B,1,-T]):
        if u==1:K.append(0.);probs.append(a)
        else:
            K.extend([2*acos(u),-2*acos(u)])
            probs.extend([a/2,a/2])
    assert max(abs(np.exp(-1j*np.outer([1,1.5,2,3],K))@probs))<1e-12
    assert abs(sum(p for p,k in zip(probs,K) if abs(k)>pi)-weights[-1])<1e-13
    print("Exact elimination, contacts, signs, moments and root isolation passed.")
    print("b %.12f  z %.12f  C %.12f"%(B,T,val(C)))
    print("Weights at 0, b, 1, -z:"," ".join("%.12f"%a for a in weights))
    print("Coefficient of max return amplitude %.10f"%val((1+a1+a2-a3)/C))
    print("Pooled coefficient %.10f"%(val(risk)**.5/val(C)))
    print("Seven occupied energies attain the outside-mass bound.")
if __name__=='__main__':run()
