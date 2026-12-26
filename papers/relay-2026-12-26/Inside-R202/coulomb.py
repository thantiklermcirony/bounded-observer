"""Coulomb phase and real-probe checks. All quantities are synthetic."""
import math
import numpy as np

PI=math.pi

# m*alpha*r0/2 = exp(-Euler), and Coulomb prefactor set to one.
# Direct series for 0 < nu nonintegral. Bound the tail separately.
def direct(nu):
    N=500000
    n=np.arange(1,N+1,dtype=float)
    gamma=0.5772156649015329
    val=-.5/nu+math.log(nu)+gamma-np.sum(nu/(n*(nu-n)))
    return val,nu/(N-nu)

def digamma(x):
    # recurrence and Euler-Maclaurin series on a positive argument
    shift=0.
    while x<24:
        shift-=1/x
        x+=1
    z=1/x**2
    return shift+math.log(x)-.5/x-z*(1/12-z*(1/120-z*(1/252-z/240)))

def core(nu):
    return math.log(nu)-.5/nu-digamma(nu)-PI/math.tan(PI*nu)

for nu in (.3,1.1,2.7,11.4,22.9,93.25):
    v,b=direct(nu)
    assert abs(v-core(nu))<b+1e-10
print("6 direct Coulomb series checks within analytic truncation bound")
print("n     residual times (n+1/4)^2   scalar contrast   rapidity interval")
for n in (4,16,64,256):
    v=n+.25
    diff=(core(v)+PI)*v*v
    assert abs(diff-1/12)<.0006
    # T = -i, coupling one. Peak and trough phase points approach 1 and 0.
    phase=n+1/(n+1)
    contrast=1/(1+core(n+.5)**2)-1/(1+core(phase)**2)
    # Toy moving onset s^3 exp(2r)=1. Take s=1, R=1, detuning exp(2r)-1.
    r=lambda x:.5*math.log1p(-1/x**2)
    gap=abs(r(n+.5)-r(n))
    assert gap>0 and .25 < gap*n**3 < .65
    print(f"{n:3d}        {diff:.6f}               {contrast:.6f}       {gap:.4e}")

def probes(d):
    I=np.eye(d)
    return np.array(list(I)+[(I[i]+sign*I[j])/math.sqrt(2) for i in range(d)
                               for j in range(i) for sign in (-1,1)])

rng=np.random.default_rng(202)
trials=0
for d in (1,2,3,4,6):
    P=probes(d)
    assert P.shape==(d*d,d)
    for run in range(32):
        def draw():
            return rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
        X,Y=draw(),draw()
        T=X+X.conj().T-1j*(np.eye(d)+Y@Y.conj().T)
        w=draw()[:,0]
        A=np.linalg.inv(T)
        C=w.conj()@A@w
        assert C.imag>0
        L=A@np.outer(w,w.conj())@A
        gain=np.einsum('ij,jk,ik->i',P,L,P)
        idx=np.argmax(abs(gain))
        D=abs(gain[idx])/C.imag
        assert D>=1/(math.sqrt(2)*d*np.linalg.norm(T,2))-1e-10
        f=P[idx]
        circle=.5j/C.imag
        base=f@A@f
        center=base+gain[idx]*circle
        for phase in (.035,.237,.623,.849):
            m=-PI/math.tan(PI*phase)
            W=np.linalg.inv(T-m*np.outer(w,w.conj()))
            assert np.max(abs(W-(A+L*m/(1-C*m))))<1e-10
            assert np.linalg.eigvalsh((W-W.conj().T)/(2j)).min()>-1e-10
            assert abs(abs(f@W@f-center)-D/2)<1e-10
        # Real z=1/m chosen on three equally spaced points of the image circle.
        y=circle + np.exp(2j*PI*np.arange(3)/3)/(2*C.imag)
        z=C+1/y
        assert max(abs(z.imag))<1e-10
        measured=(base+gain[idx]/(z.real-C)).imag
        assert np.ptp(measured)>=.75*D-1e-10
        trials+=1
print(f"{trials} passive matrices. Inversion, positivity, circle and three-phase bound passed")

A=1j*np.array([[1,0],[-1,1]])
w=np.ones(2)
L=A@np.outer(w,w)@A
C=w@A@w
assert np.linalg.eigvalsh((A-A.conj().T)/(2j)).min()>0
D=np.array([abs(f@L@f)/C.imag for f in probes(2)])
assert np.allclose(D,[0,0,.5,.5])
print("Two diagonal probes miss the signal. Both real mixtures have contrast 0.5")

# Weak-coupling nonuniformity in the limiting scalar phase profile.
for a in (1.,.1,.01):
    # Im 1/(-i-a^2 m) = 1/(1+a^4 m^2). m=-pi cot(pi phase).
    half_period=math.atan(PI*a*a)/PI
    assert abs(1/(1+(a*a*PI/math.tan(PI*half_period))**2)-.5)<1e-10
    print(f"Coupling {a:.2f} gives half-height phase {half_period:.7f}")
for delta in (.04,.01,.0025,.000625):
    flat=1/math.expm1(1/math.sqrt(delta))
    assert flat>0
    print(f"Repulsive tail at {delta:.6f} is {flat:.4e}")

# Phase offset and finite damping retain a circle of nonzero radius.
q=np.exp(2j*PI*np.arange(512)/512)
for damping in (0,.2,.75,2):
    u=q*np.exp(-2*PI*damping)
    # normalized Coulomb response G = i(1+u)/(1-u), including pole by continuity.
    # With T=-i, w=1, the dressed amplitude is i(1-u)/2.
    W=(1-u)/(-1j*(1-u)-1j*(1+u))
    assert max(abs(W-.5j*(1-u)))<1e-12
    amp=math.exp(-2*PI*damping)
    assert abs(np.ptp(W.imag)-amp)<1e-12
    print(f"Imaginary phase shift {damping:.2f} gives contrast {amp:.8f}")
