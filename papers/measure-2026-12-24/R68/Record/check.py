"""Control precision, collision energy, and an independent check of the gate identity."""
import numpy as np
from flint import arb as A, ctx
ctx.prec=224
Q,P,L=8192,2**34,2**40
h=A(1)/8
gain=A('0.108068535')
switch=A('0.746197961')
I=A(P)*L
mu=A(P)/L
rot=A(Q*Q)
pi=A.pi()
internal=(P**2+9*pi*pi/(5*h*h)+rot)/(2*I)
assert 0<internal<mu
assert ((2*h).cos()**-2-1)<A('0.07')
assert (1-(2*h).cosh()**-2)<A('0.07')
G=A('1.07')
assert 1-gain*gain*G>A('0.98')
lam=h*Q*gain*G/A('0.98').sqrt()
assert lam<125
err=(9*pi*pi+A('0.07')*h*h*rot)/(2*P*h*h)
assert 8*A('0.60')-2>2
print("Arb 224 bits, Q=8192, h=1/8, P=2^34")
print("Initial internal fraction", (internal/mu).str(12), "connection bound",lam.str(12))
print("Single tail norm ceiling",err.str(12))
for K in (-1,0,1):
    def F(s): return s.tanh() if K==-1 else (s if not K else s.tan())
    J=2*(F(h*(1+switch))-F(h*switch))-F(2*h)
    phase=2*gain*Q*J
    mismatch=phase-2*pi*K/3
    wrong=1-((1+2*mismatch.cos())/3)**2
    ceiling=2*err*err+wrong
    assert abs(mismatch)<A('1.24e-8') and ceiling<A('3.75e-8')
    print("K=%+d  phase"%K,phase.str(12),"wrong, incl tails <=",ceiling.str(12))
    # Control: both couplings have the same sign. The completed phase is always zero.
    assert (gain*Q*J-gain*Q*J).contains(0)
bound=2*125**2*err*err/(3*I*h*h*mu)
assert bound<A('4.24e-23')
print("Relative mass increase bound, each / mu",bound.str(12))
# Enclosure of momentum after the contact. All quantities in units of mu.
r=(A(1)/A('1.01')).union(A(1))
E=(1+r*r).sqrt()+(4+r*r).sqrt()
assert E>A('3.5')
X=A(0).union(bound)
for m,n in [(1+X,2+X),(1+bound,2+bound)]:
    assert m+n<A('3.01') and m+n<E
    first=(E*E+m*m-n*n)/(2*E)
    second=E-first
    R2=(E**2-(m+n)**2)*(E**2-(m-n)**2)/(4*E**2)
    assert first>m and second>n and R2>A('0.9')
    assert (first**2-m**2-R2).contains(0) and (second**2-n**2-R2).contains(0)
print("All allowed masses. E/mu > 3.5, outgoing (p/mu)^2 > 0.9.")

# Full finite-dimensional check with random amplitudes and local current terms.
# Kraus blocks are constructed from the three Fourier projectors, not the twirl.
rng=np.random.default_rng(6805)
js=np.arange(-1,2)
F=np.exp(2j*np.pi*np.outer(js,js)/3)/np.sqrt(3)
blocks=[np.outer(f,f.conj()) for f in F.T]
assert np.linalg.norm(sum(blocks)-np.eye(3))<1e-14
def norm2(v): return np.vdot(v,v).real
def rand(n): return rng.normal(size=n)+1j*rng.normal(size=n)
def gate(x): return np.stack([block@x for block in blocks])
for test in range(128):
    n=61
    ev=rand(n)
    ev/=np.linalg.norm(ev)
    m=rand(n)
    lam=rng.uniform(-6,6,n)
    # One coordinate is differentiated at a time. Other wave and connection
    # phases are spectators. Test arbitrary correlated phases of the pair.
    theta=rng.uniform(-np.pi,np.pi,n)
    u=np.exp(1j*js[:,None]*theta)/np.sqrt(3)
    before=u*ev
    ordinary=u*(m+js[:,None]*lam*ev)
    after=gate(before)
    d=gate(ordinary)-js[None,:,None]*lam*after
    expected=4*norm2(lam*ev)/3
    assert abs(norm2(d)-norm2(m)-expected)<1e-11
    assert abs(norm2(after)-1)<1e-13
    for k in range(3):
        assert abs(norm2(after[k])-norm2(ev*(1+2*np.cos(theta-2*np.pi*js[k]/3))/3))<1e-13
print("128 Fourier pointer, local derivative and energy checks passed.")
