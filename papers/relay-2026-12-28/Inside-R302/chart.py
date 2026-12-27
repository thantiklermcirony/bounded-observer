"""Exact recurrence data, converted to floating point only for display."""
from fractions import Fraction as F

def curve(x):
    u=2*x-1
    p,q=u.numerator,u.denominator
    a,b,d=1,p,1
    for j in range(501):
        yield float(F(a*a,d*d))
        a,b=b,2*p*b-q*q*a
        d*=q

def samples():
    c=F(63,253)
    scale=F(1,1000*47**2*252)
    fixed=[[float(c**t),float(1051*scale*c**t) if t==142 else 0.,
            float(1048*scale*c**t) if t==142 else 0.] for t in range(143)]
    return dict(forward=fixed,reverse=list(zip(*map(curve,[c,F(64,253),F(2945,11891)]))))
