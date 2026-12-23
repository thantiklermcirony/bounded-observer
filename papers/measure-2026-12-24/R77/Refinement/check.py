"""R77. Positive walk recurrence adapted from R76 Meter. Upper bound by row sums."""
from math import factorial, pi, sqrt
from fractions import Fraction as F
from flint import ctx,arb
import numpy as np
from scipy.linalg import expm, eigh_tridiagonal
from itertools import combinations
ctx.prec=1250

def ball(x):
    return arb(x.numerator)/x.denominator

def rank(a,b,survive=False):
    # c[j] is the walk sum divided by monotone path weight, scaled by b^((n-j)/2).
    N=324
    w=[(j+1)*(N-j)*b for j in range(N)]
    w[0 if survive else -1]=a*N
    end=0 if survive else N
    u=arb(1)/18 if survive else arb.pi()/2
    steps=128 if survive else 1680
    assert 0<a<=4*b
    bound=(325*u)**(steps+1)/factorial(steps+1)
    assert bound<arb('1e-45')
    vals=[0]*(N+2)
    vals[0]=1
    w.append(0)
    # Two parities updated in place. The last array cell remains a zero boundary.
    p=arb(0)
    term=arb(1) if survive else u**N*(arb(a)/b).sqrt()
    for n in range(steps+1):
        if n>=end and (n-end)%2==0:
            p+=term*vals[end]
            term*=(-u*u)/(b*(n+1)*(n+2))
        for j in range((n+1)%2,min(N,n+1)+1,2):
            vals[j]=vals[j-1]+w[j]*vals[j+1]
    assert p.rad()<arb('1e-36')
    p+=arb(0,bound)
    assert p>0
    A=np.sqrt(np.arange(1,N+1)*np.arange(N,0,-1).astype(float))
    A[0 if survive else -1]*=np.sqrt(a/b)
    eig,V=eigh_tridiagonal(np.zeros(N+1),A)
    assert abs((V[0]*V[end])@np.exp(-1j*eig*float(u))-float(p))<5e-11
    return p*p


# Absolute row sums at most 325 for all endpoint multipliers up to 2.
for j in range(325):
    def rate(i):return 0 if i<0 or i>=324 else (2 if i==323 else 1)*sqrt((324-i)*(1+i))
    assert rate(j-1)+rate(j)<325
g=F(1,10**8)
D=F(1,10000)
nu=F(1,10**13)
gamma=g/18
C=F(1,2048)-F(21,100000)-5*nu/4
assert D*F(3,2)+F(2,10**6)<C
tilt=F(355,113)*9*4*nu/g
err=tilt+F(355,113)*9*5*g/D*(1+F(4,100))
assert tilt<F(114,100000) and err<F(159,10000)
print("Full comparison. Direct error < .00114, relay error < .0159, measured in amplitude.")
def certificate(n,d,e):
    p=rank(n,d)
    lo=(p.sqrt()-ball(e))**2
    hi=(p.sqrt()+ball(e))**2
    print('squared multiplier',F(n,d),'ideal',p.str(12),'lower',lo.str(10),'upper',hi.str(10))
    return lo,hi
one=certificate(4,5,tilt)
two=certificate(20,9,err)
sym=certificate(16,9,err)
bridge=certificate(4,3,err)
off=certificate(1,1,err)
# Numerical calculation for the full ideal ladder with both temporary states kept.
def clock(m,lam,ratio,mode='refined',t=9*pi):
    # in units of g=1
    N=324
    w=np.sqrt(np.arange(1,N+1)*np.arange(N,0,-1))/18
    if mode=='direct':
        w[-1]/=sqrt(1+(lam*m)**2)
    else:
        w=np.r_[w[:-1],sqrt(ratio)/(1+m),ratio/sqrt(1+(lam*m)**2),sqrt(ratio)/(1-m)]
    v,U=eigh_tridiagonal(np.zeros(len(w)+1),w)
    return ((U[0]*U[-1])@np.exp(-1j*v*t))*np.exp(-1j*np.arctan(lam*m))
for mode in ('direct','refined'):
    for lam in (0,1):
        a,b=[clock(m,lam,10000,mode) for m in (.5,-.5)]
        ready=(abs(a)**2+abs(b)**2)/2
        flip=abs(a-b)**2/(4*ready)
        print(mode,'lambda',lam,'ready %.9f conditional flip %.9f'%(ready,flip))
        assert abs(flip-lam/5)<1e-5
        lo,hi=one if mode=='direct' and lam else ((.999,1.0001) if mode=='direct' else (two if lam else sym))
        assert float(lo)<ready<float(hi)

assert one[0]>arb('.975') and one[1]<arb('.980')
assert two[0]>arb('.644') and two[1]<arb('.697')
assert sym[0]>arb('.795') and sym[1]<arb('.854')
assert bridge[0]>arb('.926') and off[0]>arb('.9685')
# The Schur step, changing one complex gain in the middle, both weak links outside.
def eliminate(u,v,k):
    W=np.diag([u,-v])
    A=np.array([[0,k.conjugate()],[k,0.]])
    return (-W@np.linalg.inv(A)@W)[1,0]
cases=0
for t in np.linspace(-.8,.8,81):
    for lam in (-2.,-.5,0.,1.,2.):
        k=1/(1+1j*lam*t)
        a=eliminate(1/(1+t),1/(1-t),k)
        assert abs(a/k-(1+(lam*t)**2)/(1-t*t))<1e-12
        h=np.exp(-1j*np.arctan(lam*t))/np.sqrt(1-t*t)
        assert abs(eliminate(1/(1+t),1/(1-t),h)-h)<1e-12
        cases+=1
print(cases,'feedback mismatches or zero-setting equalities, and matched replacements checked.')
z=F(3,5)
assert (5*z-3)/(5-3*z)==0 and 2*z**2-1==F(-7,25)
print('At flip 1/5, addition of response strengths predicts 0, addition of phases predicts -7/25.')
