"""Frozen spectra, one-dimensional input. Exact integers, rationals and Arb intervals."""
from fractions import Fraction as F
from flint import arb as A, ctx

if not __debug__:
    raise RuntimeError("Enable assertions")
ctx.prec=224
pi=A.pi()
P,d=2**34,5
S=3*P
Aplus=(P-2*d)**2
Aminus=(P+2*d)**2
a=A(1).union(A("1.01"))
cap=2*P*d/(S+A(S*S-Aminus).sqrt())
assert cap<A("1.716") and 2*pi/a>6
print("Arb 224 bits, P=2^34, d=5, q=2 pi n.")
print("Upper bound on positive common-energy momentum offset",cap.str(16))
print("Forbidden below scale", (2*pi/cap).str(16))

alpha=F(S*S-P*P-4*d*d,2*P*d)
beta=F(S*S,2*P*d)
assert alpha>3
def D(t):
    return t*t-alpha*t+1
def radius_factor(t):
    assert t>1 and D(t)>0
    return t+beta*t*t/D(t)
def derivative(t):
    return 1-beta*t*(alpha*t-2)/D(t)**2
def energy2(n,m):
    assert n>m>0
    return Aminus+F(8*P*d*m*m,n*n-m*m)
def ball(r):
    return A(r.numerator)/r.denominator

# No scan of billions of modes. Exact branch minimization using convexity.
m=14160748873
n=m+1
t=2*m+1
assert derivative(t)<0<derivative(t+2)
assert radius_factor(t)<radius_factor(t+2)
E2=energy2(n,m)
assert E2>S*S
assert E2==P*P+4*d*d+2*P*d*(t+F(1,t))
def k2(D2):
    return (E2-S*S)*(E2-D2)/(4*E2)
a2_pi2=4*m*m/k2(Aminus)
assert a2_pi2==4*n*n/k2(Aplus)
assert a2_pi2==F(2,P*d)*radius_factor(t)
amin=pi*ball(a2_pi2).sqrt()
assert amin<4*pi/cap and A("3.6621087674172224")<amin<A("3.6621087674172225")
print("First exact nonzero coincidence, indices",n,m,"scale",amin.str(21))
print("Exact derivative signs and radius comparison passed.")
for i,D2,sgn in [(n,Aplus,1),(m,Aminus,-1)]:
    k=2*pi*i/amin
    E=((P+sgn*d)**2+k*k).sqrt()+((2*P-sgn*d)**2+k*k).sqrt()
    assert (k*k-ball(k2(D2))).contains(0)
    assert (E**2-ball(E2)).contains(0)

def H(M,q,a):
    return (M*M+(q/a)**2).sqrt()
def split(q,a):
    def g(M):
        return 4*d*M/(H(M+d,q,a)+H(M-d,q,a))
    return g(2*P)-g(P)
def speed(q,a):
    return q/a**2*(1/H(P,q,a)+1/H(2*P,q,a))
q=A(P-2048).union(A(P+2048))
spl=split(q,a)
v=speed(A(P),a)
assert A("1.83")<spl<A("1.9")
assert A("1.13")<v<A("1.16")
for j in (-1,1):
    assert q/a**2*(1/H(P+j*d,q,a)+1/H(2*P-j*d,q,a))>A("1.13")
assert 2*pi*A("1.13")-A("1.90")>A("5.19")
assert A("5.19")<3*A("1.83")
R=A(2048**2+25)/P
assert A(1)/(P-5)+A(1)/(2*P-5)<A(2)/P
# At one tangential return time the entire band rephases, apart from the channel phase.
T=1/v
angle=T*5*(2*P/H(2*P,A(P),a)-P/H(P,A(P),a))
sin_half=angle.sin()
coefficient=2*T/(2*sin_half-2*T*R)
assert 0<coefficient<A("1.25")
assert A("0.9999")/coefficient>A("0.80")
print("Uniform split in launch band (1.83, 1.90), |q-P|<=2048.")
print("Uniform upper bound on contrast / commutator norm",coefficient.upper().str(10))
print("Contrast 0.9999 requires dimensionless commutator norm above 0.80.")

# Coherent time reference averaged over a uniform timing uncertainty window.
# For the same-mode balanced effect, each visibility is the absolute sinc.
def sinc(x):
    return x.sin()/x

af=A("1.007510137235")
gap=split(A(P),af)
for tau in [A(1)/10,A(1),2*pi/gap]:
    value=sinc(gap*tau/2)
    print("Timing width / L",tau.str(11),"central signed factor",value.str(11))
assert sinc(pi).contains(0)
assert 1-(A("1.90")/20)**2/6>A("0.998")
# Under a physical rescaling keeping P, d and a fixed, the phase cost
# of a timing uncertainty equal to a fixed fraction of L stays constant.
for size in [1,2**40,2**80]:
    assert (gap/size*(size*A(1)/10)-gap/10).contains(0)

print("Physical dilation and timing-window checks passed.")

# The n-level reference for one sharp incoming shell. Cost is spectral width.
def optimum(n):
    return (pi/(n+1)).cos()
for n in [1,2,3,8,32,221,222,496,497]:
    r=[(A(2)/(n+1)).sqrt()*(pi*i/(n+1)).sin() for i in range(1,n+1)]
    assert (sum(x*x for x in r)-1).contains(0)
    visibility=sum((v*w for v,w in zip(r,r[1:])),A(0))
    assert (visibility-optimum(n)).contains(0)
    print("Reference levels",n,"max contrast",visibility.str(12))
assert optimum(221)<A("0.9999")<optimum(222)
assert optimum(495)<A("0.99998")<optimum(496)
print("Sharp mode. Minimum levels 222 at 0.9999 and 496 at 0.99998.")
# Same continuous reference, no adaptive retuning across different incoming q.
W=A(960)
uniform=1-(pi*A("1.90")/W)**2/2
assert uniform>A("0.99998")
print("Uniform sine store, W=960, guaranteed mode contrast",uniform.str(11))

# Independent exact finite matrix sector test. A binary projective detector on
# the paired energies, with effect I/2 on the two single unmatched states.
import numpy as np
for n in [1,2,9,64]:
    E=np.diag(np.r_[np.arange(n),np.arange(n)+1])
    M=np.eye(2*n)*.5
    for j in range(n-1):
        M[j+1,n+j]=M[n+j,j+1]=.5
    assert np.all(E@M==M@E)
    assert min(np.linalg.eigvalsh(M))>=-1e-13 and max(np.linalg.eigvalsh(M))<=1+1e-13
    u=np.sin(np.pi*np.arange(1,n+1)/(n+1))*np.sqrt(2/(n+1))
    for phi in [0.,.52,1.7,np.pi]:
        psi=np.r_[u,u*np.exp(1j*phi)]/np.sqrt(2)
        prob=np.vdot(psi,M@psi).real
        assert abs(prob-(1+float(optimum(n))*np.cos(phi))/2)<1e-13
print("Exact commutator and 16 phase readings passed on finite reference matrices.")
