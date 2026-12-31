"""R527. Invert two optimized binary spin scores. Finite chains, no data files.
Use only actual maxima or justified intervals. A local floor can censor a score.
"""
from math import sqrt, atan2, hypot, sin, cos, pi, isfinite, fsum
from scipy.optimize import brentq

def length(n):
    if not isinstance(n,int) or n<4 or n%2:
        raise ValueError('length must be even and at least four')

def shape(v):
    if not 0<=v<=1:
        raise ValueError('singular ratio outside [0,1]')
    return v*v/(1+sqrt(1-v*v+v**4))

def six(v):
    r=shape(v)
    return 2*(2-r)*sqrt((1+r)/(1-r))

def advance(x,t,v):
    sa,ca=sin(x),cos(x)
    return (x+atan2((1-v)*sa*ca,v*ca*ca+sa*sa)
              +atan2(hypot(sqrt((1-v)*(1+v))*sa,v*sin(t)),v*cos(t)))

def angles(n,v):
    length(n)
    shape(v)
    if v==0: return [0.]*n+[pi]
    if v==1: return [pi*j/n for j in range(n+1)]
    def residual(t):
        x=t
        for _ in range(n//2-1):
            x=advance(x,t,v)
            if x>=pi/2: break
        return x-pi/2
    # Small visibility can require an exceptionally small first angle.
    t=brentq(residual,0.,pi/2,xtol=5e-324,rtol=2e-15,maxiter=1600)
    if t<=0 or abs(residual(t))>1e-8:
        raise ArithmeticError('first angle unresolved in double precision')
    x=[0.,t]
    for _ in range(n//2-2): x.append(advance(x[-1],t,v))
    return x+[pi/2]+[pi-z for z in reversed(x)]

def corr(x,v):
    return fsum(cos(a)*cos(b)+v*sin(a)*sin(b) for a,b in zip(x,x[1:]))

def score(n,v):
    length(n)
    shape(v)
    if n==4:return 2*hypot(1,v)
    if n==6:return six(v)
    if v==0:return float(n-2)
    if v==1:return n*cos(pi/n)
    return corr(angles(n,v),v)

def invert(m,n,X,Y,full=False):
    """Use spin maxima or two uncensored full maxima, m<n."""
    length(m); length(n)
    if not (m<n and isfinite(X) and isfinite(Y)):
        raise ValueError('need ordered lengths and finite scores')
    if full and (X<=m-2 or Y<=n-2):
        raise ValueError('full maxima can be censored by deterministic outputs')
    if X==0 and Y==0: return 0.,0.
    if X<=0 or Y<=0: raise ValueError('invalid scores')
    R=Y/X
    lo=score(n,1)/score(m,1)
    hi=(n-2)/(m-2)
    if R<lo-2e-13 or R>hi+2e-13: raise ValueError('impossible ratio')
    if R<=lo+2e-15: v=1.
    elif R>=hi-2e-15: v=0.
    elif (m,n)==(4,6):
        u=R-sqrt(R*R-3)
        z=u*u
        r=(z-1)/(1+sqrt(max(0.,3-2*z)))
        v=sqrt(r*(2-r)/(1-r*r))
    else:
        v=brentq(lambda v:score(n,v)/score(m,v)-R,0.,1.,xtol=1e-13)
    a=X/score(m,v)
    if a>1+2e-7:raise ValueError('first strength exceeds one')
    return min(1.,a),min(1.,a*v)

def predicted(n,a,b,full=False):
    if not 0<=b<=a<=1: raise ValueError('unordered axes')
    y=a*score(n,b/a) if a else 0.
    return max(y,n-2) if full else y

def frame(x):
    """Sharp limits on the six-edge spin optimum from the four-edge spin optimum."""
    if not 0<=x<=2*sqrt(2)+1e-13: raise ValueError('invalid four-edge maximum')
    v=sqrt(min(1.,max(0.,x*x/4-1)))
    return x*sqrt(27/8), min(x/2,1.)*six(v)

def test():
    from itertools import combinations
    import numpy as np
    from scipy.integrate import quad
    rng=np.random.default_rng(527)
    lengths=(4,6,8,10,12,16,20)
    for v in [0.,.001,.02,.2,.5,.8,.95,.99,1.]:
        for L in (4,6):
            assert abs(score(L,v)-corr(angles(L,v),v))<1e-11
    print('Tiny first angle, L=20 V=.001:',format(angles(20,.001)[1],'.6e'))
    print('Optimum',format(score(20,.001),'.12f'))
    count=0
    for m,n in combinations(lengths,2):
        prev=float('inf')
        for v in np.linspace(0,1,81):
            a=.05+.95*rng.random()
            x,y=a*score(m,v),a*score(n,v)
            assert y/x<prev
            prev=y/x
            A,B=invert(m,n,x,y)
            assert abs(A-a)+abs(B-a*v)<1e-8,(a,v,A,B)
            assert abs(predicted(14,A,B)-a*score(14,v))<1e-8
            count+=1
    print(count,'strict-order and inversion checks with a held-out length 14')
    for n in lengths:
        for v in (.4,.6,.8,.9,.95,.99):
            t=angles(n,v)[1]
            k=v*cos(t)
            R=lambda a:sin(a)**2+(v*cos(a))**2
            H=lambda a:hypot(v*sin(t),sqrt(1-v*v)*sin(a))
            A=quad(lambda a:1/H(a),0,pi/2)[0]
            B=quad(lambda a:1/(R(a)*H(a)),0,pi/2)[0]
            assert abs(score(n,v)/n-k*v*B/A)<2e-10
    print('42 slide-average identities by independent quadrature')
    print('a, b, four, six, inferred strengths, held-out spin eight, binary eight')
    for a,b in [(1,.8),(.97,.74),(.82,.7),(.5,.25),(1.,0.),(1.,1.)]:
        x,y=[predicted(n,a,b) for n in (4,6)]
        A,B=invert(4,6,x,y)
        print(' '.join(f'{s:.8f}' for s in (a,b,x,y,A,B,predicted(8,A,B),predicted(8,A,B,True))))
    for _ in range(250):
        a,b=sorted(rng.random(2),reverse=True)
        x,y=[predicted(n,a,b) for n in (4,6)]
        lo,hi=frame(x)
        q=(a*a-b*b)**2*y**4-8*(2*a*a-b*b)*(a*a-2*b*b)*(a*a+b*b)*y*y-432*a**4*b**4
        assert abs(q)<1e-10 and lo-1e-11<=y<=hi+1e-11
    print('250 independent ellipse polynomial and boundary checks')
    for x,y,full in [(2.,4.,True),(2.6,4.,True),(2.,4.2,False),(2.5,5.,False)]:
        try: invert(4,6,x,y,full)
        except ValueError: pass
        else: raise AssertionError((x,y))
    print('Censoring and impossible pairs rejected. No physical data.')
if __name__=='__main__':test()
