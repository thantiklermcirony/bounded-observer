"""R196: count outgoing waves and test the exact adjacent-site ceiling."""
from math import cos, sin, sqrt, pi, hypot
import numpy as np

rng = np.random.default_rng(196031)

def noise(shape):
    return rng.normal(size=shape) + 1j*rng.normal(size=shape)

def columns(k):
    return np.column_stack((np.ones_like(k), np.exp(1j*k)))

for _ in range(240):
    p = rng.uniform(-pi, pi)
    R = sqrt(1.25+cos(p))
    theta = np.angle(.5+np.exp(1j*p))
    phi = rng.uniform(.05, pi-.05)
    E = 6-R*cos(phi)
    k = theta + np.array([-phi,phi])
    assert max(abs(6-np.cos(p-k)-.5*np.cos(k)-E)) < 2e-14
    U = columns(k)
    # The two outgoing waves separate the adjacent sites.
    gram = U.conj().T @ U / (2*pi*R*sin(phi))
    eig = np.linalg.eigvalsh(gram)
    assert abs(eig[0]-(1-abs(cos(phi)))/(pi*R*sin(phi))) < 1e-12
    assert eig[0] > 0
    # Three consecutive sites give exactly one dark direction.
    V = np.column_stack((np.exp(-1j*k),U))
    d = np.array([-.5*R*np.exp(1j*theta),6-E,-.5*R*np.exp(-1j*theta)])
    assert np.linalg.norm(V@d) < 3e-14 and np.linalg.matrix_rank(V)==2
print("240 interior shells. Adjacent-site density minimum and three-site null vector verified.")

# Compare direct finite solves with the infinite-volume center formula.
# Widths here resolve many mesh points. The last table uses exact integrals.
n = 192
k = 2*pi*np.arange(n)/n
U = columns(k)/sqrt(n)
for _ in range(32):
    theta = rng.uniform(-pi,pi)
    R = rng.uniform(.5,1.5)
    eta = rng.uniform(.35,.9)
    z = 6+1j*eta
    s = hypot(R,eta)
    L = 6-R*np.cos(k-theta)
    M = U.conj().T @ (U/(z-L)[:,None])
    w = (1-eta/s)/R
    F = np.array([[-1j/s,w*np.exp(1j*theta)],[w*np.exp(-1j*theta),-1j/s]])
    assert np.linalg.norm(M-F)<1e-12 and np.linalg.norm(M,2)<=sqrt(2)/R
    c = noise(2)
    C = noise((2,2))
    C = (C+C.conj().T)/2
    bath = np.diag(L) + U@C@U.conj().T
    v = U@c
    y = np.linalg.solve(z*np.eye(n)-bath,v)
    d = np.linalg.solve(np.eye(2)-C@M,c)
    X = np.vdot(y,y).real
    assert abs(X-np.vdot(d,d).real/(eta*s)) < 1e-10
    assert X >= np.vdot(c,c).real/(eta*s*(1+sqrt(2)*np.linalg.norm(C,2)/R)**2)-1e-12
    H = np.zeros((n+1,n+1),complex)
    H[0,0] = 6-np.vdot(v,y).real
    H[1:,0],H[0,1:],H[1:,1:] = v,v.conj(),bath
    b = np.zeros(n+1)
    b[0] = 1
    score = -eta*np.linalg.solve(z*np.eye(n+1)-H,b)[0].imag
    assert abs(score-1/(1+X))<1e-12
print("32 Hermitian rescattering examples. Direct bath and full-port solves agree with the bound.")

R = sqrt(1.25)
lam = .5
g2 = lam**2*R**2/2
print("Same squared coupling norm %.6f at P = pi/2, E = 6, no rescattering."%g2)
for eta in (.01,.0001,.000001):
    s = hypot(R,eta)
    adjacent = 1/(1+g2/(eta*s))
    separated = 1/(1+lam**2*(1-eta/s))
    print("Width %g. Adjacent maximum %.8f. Separated protected score %.8f."%
          (eta,adjacent,separated))
assert adjacent < 8e-6 and abs(separated-.8)<1e-6
