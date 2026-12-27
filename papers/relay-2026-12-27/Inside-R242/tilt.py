"""Independent all-tilt tests for Tilt.md. Needs NumPy. Run with assertions."""
from fractions import Fraction as F
from math import sqrt
import numpy as np

lor = np.diag([1., -1., -1., -1.])
I = np.eye(2)
outer = np.outer
rng = np.random.default_rng(124242)


def state(L, Q, z, t):
    return np.array([[0., L[0], 0., 0.], [0., 0., L[1], 0.],
                     [t[0], *Q[0], z[0]], [t[1], *Q[1], z[1]]])


def terms(grad, T, eta, a):
    S = np.ones((4, 4))
    S[:2, 2:] = S[2:, :2] = sqrt(eta)
    K = np.diag([0., 0., T, T]) - S * (grad @ lor @ grad.T)
    assert np.linalg.eigvalsh(K)[0] > 0
    W = np.linalg.inv(K)
    R = sqrt(np.linalg.det(K))
    J = np.diag([a, a, 0., 0.]) + R * (S*W)
    return S, W, R, J


def symbol(grad, T, eta, a, k):
    """Raw derivative of the original four-field determinant along a covector."""
    S, W, R, J = terms(grad, T, eta, a)
    sig = float(k @ lor @ k)*J
    Z = grad @ lor @ k
    mats = np.array([W @ ((outer(w, Z)+outer(Z, w))*S) for w in np.eye(4)])
    tr = np.trace(mats, axis1=1, axis2=2)
    return sig + R*(np.einsum('iab,jba->ij', mats, mats)/2 - outer(tr, tr)/4)


def blocks(L, Q, z, t, T, eta, a, p, r):
    """Closed expression for arbitrary tilt in the material rest frame."""
    l = 1-eta
    W = T*I - outer(t, t) + outer(z, z) + l*Q@Q.T
    G = np.linalg.inv(np.linalg.cholesky(W))
    R, Z = G @ Q, G @ z
    rho = L.prod()*sqrt(np.linalg.det(W))
    d = 1-eta*(Z@Z)
    s = R@p + r*Z
    f = l*(R@p) + r*Z
    D = l*(p@p)+r*r-f@f
    B = (eta*d*r*r*R - l*outer(s, p)
         - eta*l*r*((Z@s)*I-outer(s, Z)+outer(Z, s))@R)
    A = a/rho*((p@p)+r*r)*np.diag(L**2)+r*r*d*(I+eta*R.T@R)
    res = np.block([[A, -B.T], [-B, D*I]])
    change = np.block([[np.diag(1/L), 0*I], [0*I, G]])
    return -rho*change.T @ res @ change, res


def spectrum(P):
    """First-order frequency reduction, used for independent spectra."""
    S = P(0)
    F = P(1)
    R = P(-1)
    T = (F+R)/2-S
    J = (F-R)/2
    n = len(S)
    return np.linalg.eigvals(np.block([[0*S, np.eye(n)],
        [-np.linalg.solve(T, S), -np.linalg.solve(T, J)]]))


for tsize in [0., .7, 1.05]:
    for _ in range(180):
        T = np.exp(rng.uniform(-1, 1))
        a = np.exp(rng.uniform(-2, 2))
        L = np.exp(rng.uniform(-1, 1, 2))
        eta = rng.uniform(.05, .95)
        Q = rng.normal(size=(2, 2))*np.exp(rng.uniform(-2, 1))
        z = rng.normal(size=2)
        t = rng.normal(size=2)
        t *= tsize*sqrt(T)/np.linalg.norm(t)
        if tsize > 1:     # Keep W positive while testing excess temporal strain.
            z = 2*t
        D = state(L, Q, z, t)
        n = rng.normal(size=3)
        k = np.r_[0., n]
        raw = symbol(D, T, eta, a, k)
        closed, res = blocks(L, Q, z, t, T, eta, a, n[:2], n[2])
        assert np.allclose(raw, closed, atol=3e-9, rtol=3e-9)
        if tsize < 1:
            assert res[3,3] > 0
        else:
            assert blocks(L,Q,z,t,T,eta,a,np.linalg.solve(
                T*I, Q.T@t), z@t/T)[1][3,3] < 0
print('540 independent symbol comparisons passed, including excess time load.')
# Static equal stretches. At fixed largest singular direction, both sides
# of the exact threshold must be realized. Test random wave normals too.
for _ in range(120):
    eta = rng.uniform(.05, .95)
    T = np.exp(rng.uniform(-1, 1))
    Q = rng.normal(size=(2, 2))
    t = z = np.zeros(2)
    L = np.ones(2)*np.exp(rng.uniform(-1, 1))
    _, q, V = np.linalg.svd(Q)
    x1, x2 = (1-eta)*q*q/T
    a0 = T*x1*sqrt((1+x1)*(1+x2))
    D = state(L, Q, z, t)
    for scale in [.9, 1, 1.1]:
        k = np.r_[0., V[0], 0.]
        value = np.linalg.eigvalsh(-symbol(D, T, eta, a0*scale, k))[0]
        if scale == 1:
            assert abs(value) < 1e-9
        else:
            assert value*(scale-1) > 0
    n = rng.normal(size=3)
    n /= np.linalg.norm(n)
    P = lambda s: symbol(D, T, eta, 1.1*a0, np.r_[s,n])
    assert np.linalg.eigvalsh(P(0))[-1] < 0
    vals = spectrum(P)
    assert np.abs(vals.imag).max() < 1e-7 and abs(vals).max() < 1+1e-8
print('120 static matrices bracketed at 90%, 100%, 110% of exact stiffness.')
print('120 stable all-field spectra in arbitrary directions stayed in the metric cone.')

L = np.ones(2)
t = np.zeros(2)
z = np.zeros(2)
Q = np.diag([sqrt(2), 0.])
grad = state(L, Q, z, t)
T = a = 1.
eta = .5
vals = spectrum(lambda f: symbol(grad, T, eta, a, np.array([f, 1., 0., 0.])))
growth = vals.imag.max()
assert growth > 0
# Check the negative generalized eigenvalue in the active sector independently.
alpha, tau = 1/sqrt(2), 1.
A = np.array([[alpha+1+eta*tau*tau, -eta*tau], [-eta*tau, 1.]])
C = np.array([[alpha, .5*tau], [.5*tau, .5*(1-.5*tau*tau)]])
assert abs(np.linalg.eigvals(np.linalg.solve(A,C)).min()+growth**2) < 1e-10
print('Static x=1, a=T=1, eta=1/2. Growth per wave number %.8f.' % growth)
# Perturb to four independent gradients with a mixed-sign signal Gram matrix.
for eps in [.01, .001, .0001]:
    grad = state(L, Q, np.array([eps,0.]), np.array([0.,eps]))
    assert abs(np.linalg.det(grad)) > 0
    vals = spectrum(lambda f: symbol(grad,T,eta,a,np.array([f,1.,0.,0.])))
    assert vals.imag.max() > .95*growth
print('Three full-rank continuations retained complex frequencies.')

# One oblique probe detects a failure missed by every transverse probe.
# Static energy quadratic for U=1, V=-2 at (p1,p2,r)=(1,0,1/3).
D = F(1,3)
g = F(2,5)
U = F(8,75)+F(10,27)
B = -F(2,3)
assert U + 4*g*D + 4*g*B == -F(38,675)
T = 1.
a = sqrt(2.5)/3
Q = np.diag([1.,0.])
z = np.array([1.,0.])
grad = state(L, Q, z, t)
k = np.array([0.,1.,0.,1/3])
w = np.array([1.,0.,-2.,0.])
assert abs(w@symbol(grad,T,eta,a,k)@w/sqrt(2.5)-38/675) < 1.e-12
for t0 in np.linspace(0,np.pi,51):
    k0 = np.array([0., np.cos(t0), np.sin(t0), 0.])
    assert np.linalg.eigvalsh(symbol(grad,T,eta,a,k0))[-1] < 0
assert np.linalg.eigvalsh(symbol(grad,T,eta,a,np.array([0.,0.,0.,1.])))[-1] < 0
print('Oblique spatial energy -38/675 in response units. Pure axes pass.')

# Boost a stable vacuum. The transverse mode acquires a positive static
# principal sign but still has two real subluminal speeds.
u = .9
c = sqrt(1-eta)
assert u > c
grad = state(L, 0*I, t, t)
boost = np.eye(4)
boost[:2,:2] = np.array([[1,u],[u,1]])/sqrt(1-u*u)
boosted = grad @ boost.T
P = lambda f: symbol(boosted,T,eta,a,np.array([f,1.,0.,0.]))
assert P(0)[2,2] > 0
vals = spectrum(P)
assert abs(vals.imag).max() < 1.e-8 and abs(vals).max() < 1+1.e-8
for f in [(u+c)/(1+u*c), (u-c)/(1-u*c)]:
    assert abs(P(f)[2,2]) < 1.e-9
print('Boosted vacuum at speed 0.9. Positive spatial symbol, real frequencies.')
# Independent Einstein check on the threshold slice. h is the conformal
# factor. H is the pure-trace extrinsic curvature coefficient.
T = 1.
eta = .5
a = .5*sqrt(1.5)
kappa = .25
clock = .4
q = 1.


def rhs(x, state):
    h, hx, H = state
    s = np.exp(-h)
    w = kappa*x
    W = 1+(1-eta)*(s*q)**2-w*w
    energy = a*s*s+s*s*(1+(1-eta)*(s*q)**2)/sqrt(W)+clock**2/2
    momentum = w*(1-eta)*s*s*q/sqrt(W)
    return np.array([hx, (6*H*H-2*energy)/(4*s*s)-hx*hx/2, momentum/2])


def direct_constraints(x, data):
    h, hx, H = data
    _, hxx, Hx = rhs(x, data)
    g = np.diag([1., *(-np.exp(2*h)*np.ones(3))])
    gi = np.linalg.inv(g)
    dg = np.zeros((4, 4, 4))
    ddg = np.zeros((4, 4, 4, 4))
    dg[0,1:,1:] = -2*H*g[1:,1:]
    dg[1,1:,1:] = 2*hx*g[1:,1:]
    ddg[1,1,1:,1:] = (2*hxx+4*hx*hx)*g[1:,1:]
    ddg[0,1,1:,1:] = ddg[1,0,1:,1:] = -2*(Hx+2*H*hx)*g[1:,1:]
    # Any second time derivatives give the same constraint rows.
    ddg[0,0,1:,1:] = np.diag([.19,.41,-.73])

    def conn(inverse, derivative):
        C = derivative.transpose(2,0,1)+derivative.transpose(2,1,0)-derivative
        return np.einsum('ij,jab->iab',inverse,C)/2
    G = conn(gi,dg)
    dG = np.array([conn(-gi@dg[i]@gi,dg)+conn(gi,ddg[i])
                   for i in range(4)])
    Ric = np.einsum('iimn->mn',dG)-np.einsum('nimi->mn',dG)
    Ric += np.einsum('imn,jij->mn',G,G)-np.einsum('imj,jni->mn',G,G)
    Einstein = Ric-np.trace(gi@Ric)*g/2

    s = np.exp(-h)
    D = np.diag([1,s,s,s])
    grads = np.array([[0.,s,0.,0.],[0.,0.,s,0.],[kappa*x,s*q,0.,0.],[0.,0.,0.,0.]])
    _, _, R, J = terms(grads,T,eta,a)
    Y = np.array([clock,0.,0.,0.])
    stress = grads.T@J@grads + outer(Y,Y) - (-a*s*s-R+clock**2/2)*lor
    assert np.allclose(Einstein[0,:], (stress@np.linalg.inv(D))[0,:],atol=1.e-11,rtol=0)


def solve(n):
    dx = .16/n
    data = np.zeros(3)
    direct_constraints(0.,data)
    for i in range(n):
        x = i*dx
        k1 = rhs(x,data)
        k2 = rhs(x+dx/2,data+k1*dx/2)
        k3 = rhs(x+dx/2,data+k2*dx/2)
        k4 = rhs(x+dx,data+k3*dx)
        data += dx*(k1+2*k2+2*k3+k4)/6
        direct_constraints(x+dx,data)
    return data


v = [solve(n) for n in (8,16,32,64)]
for i in range(2):
    assert np.linalg.norm(v[i]-v[i+1])>12*np.linalg.norm(v[i+1]-v[i+2])
print('Constraint slice. 124 direct Einstein tensor and stress comparisons passed.')
print('x=.16, h %.8f, h_x %.8f, H %.8f' % tuple(v[-1]))
slope = -(1-eta)*2*q*kappa*(sqrt(1.5)+.25/sqrt(1.5))
assert np.isclose(slope,-7/(16*sqrt(1.5)))
print('Threshold margin derivative %.8f. Evolution through the threshold is analytic work.'%slope)
