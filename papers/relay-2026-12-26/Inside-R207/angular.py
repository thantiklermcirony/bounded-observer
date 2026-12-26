"""R207. Scalar kinematics and normalized finite-packet comparisons in 3+1D.
This is a synthetic asymptotic model. All angular integrals use dx/2.
"""
from math import pi, sqrt
import numpy as np
from numpy.polynomial.legendre import leggauss, legvander

rng = np.random.default_rng(20703)

def check(x, y, eps=3.e-10):
    assert np.max(np.abs(np.asarray(x)-y)) < eps

def dot(a, b):
    return a[0]*b[0] - a[1:] @ b[1:]

def mass2(p):
    return dot(p, p)

def unit():
    x = rng.normal(size=3)
    return x / np.linalg.norm(x)

def boost(p, v):
    # Active boost. The spatial coefficient remains finite at zero velocity.
    gamma = 1 / sqrt(1-v@v)
    t = v@p[1:]
    return np.r_[gamma*(p[0]+t), p[1:] + v*(gamma*p[0]+gamma**2*t/(1+gamma))]

def scales(m, W, w):
    q = np.sqrt((W**2-(w+m)**2)*(W**2-(w-m)**2))/(2*W)
    k = np.sqrt(w**2-4*m**2)/2
    ell = W*q/w
    mu = q*k/(32*pi**3*W*w)
    return q, k, ell, mu

def reconstruct(a, b, c, m):
    W, w = sqrt(mass2(a+b+c)), sqrt(mass2(a+b))
    q, k, ell, mu = scales(m, W, w)
    x = (mass2(b+c)-mass2(a+c))/(4*k*ell)
    check(mass2(b+c), (W**2 + 3*m*m-w*w)/2+2*k*ell*x)
    check(4*sqrt(dot(a,b)**2-m**4), 4*w*k)
    check(mu/(4*k*ell), 1/(128*pi**3*W**2), 1.e-17)
    return np.array([W,w,x])

for _ in range(1200):
    m = rng.uniform(.4,1.75)
    W = m*rng.uniform(3.25,8.)
    w = m*(2 + (W/m-3)*rng.uniform(.05,.95))
    q,k,ell,mu = scales(m,W,w)
    n,d = unit(),unit()
    # Construct directly in the pair rest frame. c is the tagged spectator.
    a = np.r_[w/2,k*n]
    b = np.r_[w/2,-k*n]
    c = np.r_[sqrt(ell*ell+m*m),ell*d]
    cm = -c[1:]/(w+c[0])
    abc = [boost(p,cm) for p in (a,b,c)]
    check(sum(abc),np.r_[W,0.,0.,0.])
    check(np.linalg.norm(abc[2][1:]), q)
    v = unit()*rng.uniform(0.,.85)
    A,B,C = [boost(p,v) for p in abc]
    check([mass2(p) for p in (A,B,C)], m*m)
    check(reconstruct(A,B,C,m),[W,w,n@d])
    check(reconstruct(B,A,C,m),[W,w,-(n@d)])
print("1200 moving-frame tests of mass, internal angle, exchange, flux and Dalitz density passed.")

t,weights = leggauss(64)
def leg(x, top):
    return legvander(x, top)*np.sqrt(2*np.arange(top+1)+1)

modes = leg(t,24)
check(modes.T @ (weights[:,None]*modes/2), np.eye(25))
check(modes[::-1], modes*(-1.)**np.arange(25))
print("Scalar angular Gram matrix and exchange parity checked through l=24.")

# Nonzero-width radial test. Unit-norm g vanishes at both edges.
m = 1.
w0,w1 = 2.3,3.1
width = .1
offset = width*t
g = np.sqrt(15/(16*width))*(1-t**2)
omega = width*weights
check(omega @ g**2, 1.)
for W in np.linspace(4.5,5.5,41):
    overlap = 0j
    norm = 0.
    for center in (w0,w1):
        w = center + offset
        q,k,ell,mu = scales(m,W,w)
        measure = 2*w*mu*omega
        amplitude = g/np.sqrt(2*w*mu)/sqrt(2)
        alternative = amplitude*np.exp(1j*pi*(w-w0)/(w1-w0))
        check(measure*abs(amplitude)**2, measure*abs(alternative)**2)
        norm += measure @ abs(amplitude)**2
        overlap += measure @ (amplitude.conj()*alternative)
    check(norm, 1.)
    check(abs(overlap), 0.)
print("41 total masses, two finite bands. Radial overlap 0, identical momentum probabilities.")

# An angular phase flip. The decision bin is the positive region of P_2.
a = 1/sqrt(3)
outer_x = a+(1-a)*(t+1)/2
inner_x = a*(t+1)/2
def branch(sign,z):
    return (1+sign*leg(z,2)[:,2])/sqrt(2)

outer = []
for sign in (1,-1):
    # Both branches are even. Fold the two symmetric bins onto [0,1].
    p = (1-a)*weights @ branch(sign,outer_x)**2/2
    r = a*weights @ branch(sign,inner_x)**2/2
    check(p+r,1.)
    outer.append(p)
check(weights @ (branch(1,t)*branch(-1,t))/2, 0.)
success = (1+outer[0]-outer[1])/2
check(success,.5+sqrt(5)/(3*sqrt(3)))
print("Angular sign flip. Outer bin probabilities %.9f and %.9f." % tuple(outer))
print("Equal-prior success from one scalar bin %.9f, coherent optimum 1." % success)

# Finite phase variation. The nominal analyzer is the positive projector
# for the two pure states at the central pair mass.
def wave(phases):
    return np.exp(1j*phases)/sqrt(2)

for _ in range(400):
    phi = rng.uniform(-pi,pi,size=(2,2))
    u0,u1 = wave(phi)
    diff = np.outer(u0,u0.conj())-np.outer(u1,u1.conj())
    d,V = np.linalg.eigh(diff)
    target = abs(np.sin(((phi[1,0]-phi[0,0])-(phi[1,1]-phi[0,1]))/2))
    check(d[-1],target)
    spread = rng.uniform(.05,5.,size=(2,2))
    actual = wave(phi[:,None,:]+spread[:,None,:]*offset[None,:,None])
    probs = abs(actual @ V[:,-1].conj())**2 @ (omega*g**2)
    eta = np.max(abs(np.exp(1j*spread[:,None,:]*offset[None,:,None])-1),axis=(1,2))
    assert abs((probs[0]-probs[1])-target)<=sum(eta)+1.e-12
print("400 finite-band comparisons respected the phase-variation bound.")

# One active line in the auxiliary source controller. At fixed momentum
# the two infinite Jacobi mass matrices differ by d times the first
# coordinate projection. Check finite upper-left blocks by quadrature.
nodes = 2048
theta = (np.arange(nodes)+.5)*(pi/nodes)
c,d = 5.,.5
W = c+d*np.cos(theta)
arg = np.outer(np.arange(384)+.5,theta)
C,T = np.sqrt(2/nodes)*np.cos(arg),np.sqrt(2/nodes)*np.sin(arg)
for mat in [C,T]:
    check(mat[:40] @ mat[:40].T,np.eye(40))
change = (C[:40]*W) @ C[:40].T - (T[:40]*W) @ T[:40].T
change[0,0] -= d
check(change,0.)
print("Controller mass perturbation checked on 40 basis vectors.")

# Norm of (D^* - i) exp(-itH_0) f and its early-time counterpart.
# These are truncated coefficient norms. The quadrature and cutoffs
# are finite tests of the analytic statement, not bounds on the limit.
f = np.exp(-1/np.maximum(1.e-5,1-((theta-pi/2)/1.1)**2))
f /= np.linalg.norm(f)
for momentum in (0.,2.,8.):
    energy = np.hypot(W,momentum)
    errors=[]
    conversion=[]
    for step in (0,20,100,300):
        largest=0.
        for direction in (1,-1):
            vec = np.exp(-1j*direction*step*energy)*f
            cos_coeff, sin_coeff = C@vec, T@vec
            check(np.linalg.norm(cos_coeff),1.,1.e-8)
            check(np.linalg.norm(sin_coeff),1.,1.e-8)
            residual = sin_coeff-1j*direction*cos_coeff
            largest=max(largest,np.linalg.norm(residual))
        errors.append(largest)
        # D = T^t C on the truncated quadrature, with the factors
        # applied separately for numerical stability.
        phase = np.exp(1j*step*energy)
        early = C.T @ (T @ (phase*f))
        out = phase*(T.T @ (C @ ((phase.conj()**2)*early)))
        check(np.linalg.norm(out),1.,2.e-8)
        p = np.linalg.norm((f-out)/2)**2
        assert 1-p <= largest**2+2.e-8
        assert 2*np.arcsin(sqrt(min(1.,p))) <= (d+2*momentum**2/(c-d))*2*step+1.e-6
        conversion.append(p)
    assert conversion[-1]>.999999
    assert errors[-1]<.001
    print("P=%.0f, early/late residuals at |t|=0,20,100,300:" % momentum,
          " ".join("%.6f" % x for x in errors))

    print("Conversion at the same half-durations:", " ".join("%.8f" % x for x in conversion))

v = np.array([1.,-1.])/sqrt(2)
source = np.eye(2)-2*np.outer(v,v)
check(source,np.array([[0.,1.],[1.,0.]]))
print("The active minus sign exchanges the two source alternatives.")
