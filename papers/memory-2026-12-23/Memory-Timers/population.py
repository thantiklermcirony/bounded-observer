"""Reproduce a population-only design. Units have hbar = 1. No hardware counts."""
import numpy as np
from math import pi, sqrt, sin, ceil
from scipy.integrate import quad
from scipy.linalg import eigh

if not __debug__: raise RuntimeError('Run with assertions on')
rng=np.random.default_rng(44732)

def check(x,y,tol=1e-9):
    assert np.max(np.abs(np.asarray(x)-np.asarray(y)))<tol,(x,y)
def vertex(r):
    l,m,h=r[:3]
    return (l-h)/(2*(l+h-2*m))
def block(p,v,k,g):
    # Four orthogonal labels (o,0), (o,1), (i,0), (i,1).
    # All spectator levels outside this subspace keep their bit.
    H=np.diag([0.,k,v,v+k])
    H[1,2]=H[2,1]=g
    w,V=eigh(H)
    def dephased(x,z):
        # One initially occupied active label, resolve the flipped label.
        B=V[x,:]*V[z,:]
        return B@(np.isclose(w[:,None],w[None,:],rtol=1e-13,atol=1e-13)@B)
    return np.array([p[0]*dephased(1,2),p[1]*dephased(2,1)])
def experiment(p,E,k,gs):
    probs=[1.]
    gaps=[]
    for i,g in enumerate(gs,1):
        v=E[i]-E[0]
        signals=np.array([block(p[[0,i]],v,j*k,g) for j in [-1,0,1,2]])
        check(signals[:,1]/signals[:,0],p[i]/p[0])
        probs.append(signals[1,1]/signals[1,0])
        R=1/signals[:,0]
        check(R[3],3*R[2]-3*R[1]+R[0],1e-7)
        gaps.append(vertex(R))
    probs=np.asarray(probs)
    check(probs/probs.sum(),p)
    check(gaps,(E[1:]-E[0])/k)
    L=np.log(probs[1:])
    # first transition calibrates one free slope, the others are checks
    return np.array(gaps)-gaps[0]*L/L[0]
for _ in range(200):
    n=rng.integers(3,8)
    p=rng.uniform(.1,1,n)
    p/=p.sum()
    gs=rng.uniform(.2,1.4,n-1)
    k=rng.uniform(.35,1.7)
    E=rng.uniform(-3,4,n)
    experiment(p,E,k,gs)
    check(experiment(p,-np.log(p)*rng.uniform(.3,1.7),k,gs),0,1e-7)
print('400 finite spectra, population ratios, 3-point reconstruction and 4th-setting tests passed')
p=np.array([25,20,16])/61
for e in [2,3]:
    E=np.array([0,1,e])
    values=experiment(p,E,1,[.4,.65])
    print(f'e = {e} first-gap fit, held-out residual {values[1]:.6f}')
    check(values[1],e-2)
# Scaled positive time u=a*t. Check a compact frequency response,
# including exactly at cutoff. Quadrature has a rigorous tail bound.
def density(u):return (3/pi)*(sin(u)/u if u else 1.)**4
U=32*pi
def integral(w):
    return quad(density,0,U,weight='cos',wvar=w,limit=800,epsabs=1e-12)[0]
eps=1/(pi*U**3)
mass=integral(0)
assert 0<1-mass<eps
for s in [4,4.2,5,6,8,10,12,14,16,30,60]:
    assert abs(integral(s))<=eps+1e-11
assert abs(integral(2))>.2
print(f'Positive-time density, cutoff U = 32 pi, tail < {eps:.9g}, measured by quadrature {1-mass:.9g}')
print(f'Truncated fractional transfer error bound {eps/(1-eps):.9g}')
# Average at a single fixed wait can defeat the parabola.
def fixed(v,g,x,t):
    q=np.hypot(g,(v-x)/2)
    return p[0]*(g*sin(q*t)/q)**2
def mismatch(R):return R[3]-3*R[2]+3*R[1]-R[0]
v=1.25
R=1/np.array([fixed(v,.4,j,2.) for j in [-1,0,1,2]])
assert abs(vertex(R)-v)>.1 and abs(mismatch(R))>1
print(f'Fixed wait, true {v}, inferred {vertex(R):.6f}, fourth-point residual {mismatch(R):.6f}')
# Different unknown gains for every setting can fit another quadratic exactly.
def inv(p,g,v,x):return (4*g*g+(v-x)**2)/(2*p*g*g)
R=[]
for x in [-1,0,1,2]:
    # true gap 1.25, targeted apparent gap 0.75
    actual_g=.4*abs((1.25-x)/(.75-x))
    R.append(inv(p[0],actual_g,1.25,x))
    check(R[-1],inv(p[0],.4,.75,x))
check(vertex(R),.75)
check(mismatch(R),0)
print('Drifting coupling, true 1.25, inferred 0.75 even with fourth-point residual zero')

# Positive exponentially distributed waits. Resolve the exact mean from
# the full spectral expansion, independently of the reciprocal formula.
def exponential(p,v,x,g,rate):
    H=np.diag([0.,x,v,v+x])
    H[1,2]=H[2,1]=g
    z,V=eigh(H)
    B=V[1,:]*V[2,:]
    mean=(B@((rate/(rate+1j*(z[:,None]-z[None,:])))@B)).real
    check(mean,2*g*g/(rate**2+4*g*g+(v-x)**2))
    return p*mean
for i in range(800):
    p1,p2=rng.uniform(.1,.45,2)
    v=rng.uniform(-3,3)
    k=rng.uniform(.4,1.5)
    gain=rng.uniform(.2,1.5)
    rate=rng.uniform(.12,4.)
    detect=rng.uniform(.25,1)
    pairs=np.array([exponential(np.array([p1,p2]),v,j*k,gain,rate)*detect for j in [-1,0,1,2]])
    check(pairs[:,1]/pairs[:,0],p2/p1)
    invs=1/pairs[:,0]
    check(vertex(invs),v/k)
    check(mismatch(invs),0,1e-7)
    if i<25:
        omega=np.hypot(gain,(v-k)/2)
        integral=quad(lambda t:rate*np.exp(-rate*t)*(gain*sin(omega*t)/omega)**2,0,np.inf,limit=2000,epsabs=1e-12,epsrel=1e-10)[0]
        check(integral*p1*detect,pairs[2,0])
print('800 exponential schedules match, with 25 direct time integrals')
for e in [2,3]:
    rates=[]
    for v,g,rate in [(1,.6,.8),(e,.55,1.1)]:
        D=[exponential(25/61,v,j,g,rate) for j in [-1,0,1,2]]
        rates.append(vertex(1/np.array(D)))
        print(f'e {e} true {v} rates ' + ' '.join(f'{x:.8f}' for x in D)+f' inferred {rates[-1]:.7f}')
    check(rates[1]-2*rates[0],e-2)
print('Rival residuals 0 and 1 using k = 1 and the same two timing schedules')
# An unknown longitudinal shift disguises the same gap for any wait, not only on average.
for v in [1.,1.5,2.]:
    for x in [-1,0,1,2]:
        check(exponential(.3,v,x,.4,.9),exponential(.3,v+1,x+1,.4,.9))
print('A unit offset in the assigned probe gap can mask a unit change of the gap')
# At one timer rate a fixed two-state jump channel fits every setting.
def jump(p,r,h):return p*r/(h+2*r)
def crossing(p,v,k,g,h):
    R=np.array([1/exponential(p,v,0,g,i*h) for i in [1,2,3]])
    J=2*h*g*g/(h*h+v*v)
    S=np.array([1/jump(p,J,i*h) for i in [1,2,3]])
    check(R[0],S[0])
    c=R[0]-2*R[1]+R[2]
    check(c,h*h/(p*g*g))
    check(S[0]-2*S[1]+S[2],0.)
    B=np.array([1/exponential(p,v,i*k,g,h) for i in [-1,0,1]])
    check(c/(B[0]+B[2]-2*B[1]),(h/k)**2)
    return R,S
for i in range(200):
    p1,k,g,h=rng.uniform(.25,1.25,4)
    crossing(p1/2,rng.uniform(-2,2),k,g,h)
R,S=crossing(25/61,1,1,.6,.8)
print('200 clock-to-memory calibrations match. Race one, two, three identical timers')
print('Coherent flips',' '.join(f'{x:.8f}' for x in 1/R))
print('Fixed jump     ',' '.join(f'{x:.8f}' for x in 1/S))
print(f'Inverse-rate second differences {R[0]-2*R[1]+R[2]:.8f} and {abs(S[0]-2*S[1]+S[2]):.8f}')
# Fixed, completely specified alternatives at three timers, including the
# rate of the competing jump process. Informational example only.
from scipy.stats import binom
q=1/R[2]
b=1/S[2]
n=9000
c=370
assert q<b
errQ=binom.sf(c,n,q)
errJ=binom.cdf(c,n,b)
assert max(errQ,errJ)<.01
print(f'Fixed three-timer design n = {n}, split after {c} flips. Model error tails {errQ:.8f}, {errJ:.8f}')
