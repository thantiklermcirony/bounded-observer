"""R196. Reference-probe bound and exact bounded changes of two blocks."""
from math import atan, hypot, sqrt
import numpy as np

norm=np.linalg.norm
rng=np.random.default_rng(196061)
def X(B,v,s):
    f=np.linalg.solve(B+1j*s*np.eye(len(v)),v)
    return norm(f)**2

def envelope(x,c,eta,kappa,delta):
    # Concave function of b. Include endpoints and refine the interior maximum.
    def value(b):
        return x*b+(delta+kappa*sqrt(b)+eta*sqrt(max(0.,c*c-b)))**2
    l,h=0.,c*c
    for _ in range(95):
        a,d=(2*l+h)/3,(l+2*h)/3
        if value(a)<value(d):l=a
        else:h=d
    return max(value(0.),value(c*c),value((l+h)/2))

def peak(B,v,eta):
    # E=0. Cancel the real part of the inverse return with the bare energy.
    n=len(v)
    e=-np.vdot(v,np.linalg.solve(B+1j*eta*np.eye(n),v)).real
    H=np.zeros((n+1,n+1),complex)
    H[0,0]=e
    H[0,1:]=v.conj()
    H[1:,0]=v
    H[1:,1:]=-B
    return -eta*np.linalg.inv(1j*eta*np.eye(n+1)-H)[0,0].imag

for i in range(120):
    n=2+i%8
    z=rng.uniform(-2,2,n)
    if i%2:z[0]=0.
    B=np.diag(z)
    v=rng.normal(size=n)+1j*rng.normal(size=n)
    v/=norm(v)
    x=rng.uniform(.08,1.4)
    g=z*v/(z*z+x)
    r=v-B@g
    a,L=norm(g),norm(r)
    eta=.45*sqrt(x)
    kappa=(i%4)/10*L/a
    u=eta*a/(kappa+x*a/L)
    c=hypot(a,u)
    delta=L-kappa*a-eta*u
    assert delta>0 and abs(x*X(B,v,sqrt(x))-x*a*a-L*L)<1.e-12
    # Boundary calibration. The scalar objective has derivative zero at b=a^2.
    w=g/a-r/L
    R=np.eye(n) if norm(w)<1.e-12 else np.eye(n)-2*np.outer(w,w.conj())/norm(w)**2
    D=-kappa*R
    d=-delta*r/L
    assert norm(D-D.conj().T)<1.e-11 and abs(norm(D,2)-kappa)<1.e-11
    assert norm((B-D)@g+eta*u*r/L-v-d)<1.e-10
    assert abs(peak(B-D,v+d,eta)-1/(1+c*c))<1.e-10
    F=x*X(B,v,sqrt(x))
    assert abs(F-envelope(x,c,eta,kappa,delta))<1.e-10
    assert F>envelope(x,c,eta,kappa,.99*delta)+1.e-7
    for s in (.01,.12,.55,1.5,5.):
        assert s*s*X(B,v,s)<=envelope(s*s,c,eta,kappa,delta)+1.e-10
    for tau in (.02,.35,2.):
        assert X(B,v,hypot(eta,tau))<=c*c+((delta+kappa*c)/tau)**2+1.e-10
print("120 sharp boundaries checked with full complex Hamiltonians. A 1% smaller coupling allowance fails at the witness.")

# Pure atom at the test energy, kernel padding, unit score and fixed environment.
B=np.zeros((2,2))
v=np.array([1.,0.])
for c in (0.,.25,1.,2.):
    eta,kappa=.2,.3
    delta=1.-c*hypot(eta,kappa)
    assert abs(envelope(0.,c,eta,kappa,delta)-1)<1.e-12
    assert envelope(1.e-7,c,eta,kappa,.999*delta)<1.
    assert abs(peak(B-kappa*np.eye(2),(1.-delta)*v,eta)-1/(1+c*c))<1.e-12
    assert abs(envelope(.09,c,eta,0.,0.)-.09*c*c)<1.e-12
print("Zero-frequency atom, unit score and unchanged environment controls passed.")

for p,s in ((.5,.04),(2/3,.06)):
    c=sqrt(1/p-1)
    ref=.045*atan(.2/s)/s
    drift=sqrt((s*s-.02**2)*(ref-c*c))
    print("Target %.6f. Probe %.2f. Necessary delta + %.6f kappa >= %.8f (rounded)."%(p,s,c,drift))
