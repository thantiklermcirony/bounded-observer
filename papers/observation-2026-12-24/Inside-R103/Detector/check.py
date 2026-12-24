"""R103 contact detector. Python 3.10+, NumPy. No network or data files."""
from math import asinh, cosh, sinh, exp, sqrt, pi, hypot, sin
from fractions import Fraction
from itertools import product
import numpy as np

assert __debug__
I = np.eye(2)
X = I[::-1]
Z = np.diag([1., -1.])
J = np.kron(X, np.eye(3))
T = (I + 1j*X)/sqrt(2)
C = np.eye(6)[:, [0, 3]]   # direction inputs in the ready state
D = np.eye(6)[:, [1, 5]]   # outputs in paired pointer states
def adj(H): return H.conj().T
def close(A, B):
    assert np.allclose(A, B, atol=2e-10, rtol=2e-10)
def contact(T):
    V = J @ D @ T @ adj(C) + C @ adj(T) @ adj(D) @ J + D @ adj(D)
    return J @ V

U = contact(T)
close(adj(U) @ U, np.eye(6))
close(J @ U, adj(J @ U))
close(U @ C, D @ T)
def scatter(U, r):
    return np.linalg.solve(np.eye(6)-r*U@J, U-r*J)
def pair(m,M,k,h,sign):
    # h is the Lorentz boost rapidity from the two-body center of momentum.
    u = h+sign*asinh(k/m)
    v = h-sign*asinh(k/M)
    p,q = m*sinh(u),M*sinh(v)
    e,f = m*cosh(u),M*cosh(v)
    # Unit spinor in the chirality basis where the kinetic term is diagonal.
    def spin(t):
        return np.exp([t/2,-t/2])/sqrt(2*cosh(t))
    z = np.kron(spin(u),spin(v))
    H = np.kron(p*Z+m*X,I) + np.kron(I,q*Z+M*X)
    close(H@z,(e+f)*z)
    flux = p/e-q/f
    close(z @ (np.kron(Z,I)-np.kron(I,Z)) @ z,flux)
    assert sign*flux>0
    return e+f,p+q,z[[1,2]]/sqrt(abs(flux))

rng = np.random.default_rng(103)
n = 0
for m in range(2,10):
    for M in [2,5.5,17]:
        for k in [.05,.8,sqrt(65/3),12]:
            for h in [-1.4,0,.6,1.9]:
                e,p,(A,B) = pair(m,M,k,h,1)
                f,q,(b,a) = pair(m,M,k,h,-1)
                close([e,p,A,B],[f,q,a,b])
                r = exp(-asinh(k/m)-asinh(k/M))
                close([B/A,2*(A*A-B*B)],[r,1])
                S = scatter(U,r)
                close(S,U)
                v = rng.normal(size=6)+1j*rng.normal(size=6)
                close(U@(A*v+B*J@S@v), A*S@v+B*J@v)
                for delta in [0,.28,pi/2,-pi/2]:
                    out = S@C@np.array([1, np.exp(1j*delta)])/sqrt(2)
                    close(abs(out)**2, [0,(1-sin(delta))/2,0,0,0,(1+sin(delta))/2])
                n += 1
print(n, "two-body mass, momentum and boost combinations. Flux, energy, momentum, contact and fringe passed.")

k = sqrt(65/3)
E = hypot(2,k)
mass = np.arange(2,10)
w = np.array([884,3094,4760,4250,2380,833,168,15])/16384
s = np.sqrt(w[:-1]*w[1:]).sum()
psi = np.sqrt(w)*np.exp(-1j*mass*.37)
equal = np.ones(2)/sqrt(2)
ledger = []
columns = []
for m in mass:
    rest = [x for x in mass if x!=m]
    ledger.append([sum(hypot(x,k) for x in rest+[m,2]),7*k])
    r = exp(-asinh(k/m)-asinh(k/2))
    columns.append(scatter(U,r)@C@equal)
close(ledger,ledger[0])
for row in [1,5]:
    R = np.diag(np.array(columns)[:,row])
    close(R, (1+1j)/2*np.eye(8))
    close(adj(R)@R, np.eye(8)/2)
    close(sqrt(2)*R@psi, np.exp(1j*pi/4)*psi)
print("Eight-level code, seven spectators at +k, recoil mass 2. E %.9f P %.9f."%tuple(ledger[0]))
print("Each recorded branch is (1+i)/2 times identity in channel labels. Encoded mean cosine %.10f."%s)

center = ledger[0][0]
margin = 1e6
for signs in product([-.25,.25],repeat=9):
    L,P,*deltas = signs
    L += center
    momenta = k+np.array(deltas)
    for m in mass:
        others = mass[mass!=m]
        rest = np.hypot(others,momenta).sum()
        pair_energy = L-rest
        margin = min(margin,pair_energy-hypot(P,m+2))
        W = sqrt(pair_energy**2-P**2)
        K = sqrt((W**2-(m+2)**2)*(W**2-(m-2)**2))/(2*W)
        close(hypot(hypot(m,K)+hypot(2,K),P)+rest,L)
assert margin>4-9/4
print("4096 sector and box-corner assignments. Smallest sampled margin %.9f."%margin)

r,t = [exp(-asinh(k/m)-asinh(k/2)) for m in [2,9]]
limit = 2*(t-r)/(1-r*t)
demand = (9/hypot(9,k)-2/hypot(2,k))/2
close(limit,1/6)
close(demand,5/(4*E))
assert Fraction(25*3,16*77)>Fraction(1,36)
for _ in range(150):
    A = np.linalg.qr(rng.normal(size=(6,6))+1j*rng.normal(size=(6,6)))[0]
    R,S = scatter(A,r),scatter(A,t)
    close(adj(R)@R,np.eye(6))
    close(adj(S)@S,np.eye(6))
    assert np.linalg.norm(R-S,2)<=limit+2e-12
print("Bare spin fringe endpoint contrast %.10f, common-contact bound %.10f. 150 other unitaries passed."%(demand,limit))

# The other positive-energy momentum at given total laboratory momentum.
def reflect(m,M,P,p):
    e = hypot(m,p)
    beta = P/(e+hypot(M,P-p))
    return (2*beta*e-(1+beta**2)*p)/(1-beta**2)
for P in [-7.2,-1,0,1,7.2]:
    for p in np.linspace(-10,10,81):
        for m in [2,9]:
            q = reflect(m,2,P,p)
            close(hypot(m,p)+hypot(2,P-p),hypot(m,q)+hypot(2,P-q))
            close(reflect(m,2,P,q),p)
        q = reflect(9,2,P,reflect(2,2,P,p))
        if P:
            assert (q-p)*P>0
        else:
            close(q,p)
print("405 packet samples checked. Distinct mass reflections drift at nonzero total momentum.")

# Conditional ordered tag circuit. All carriers have the same central velocity.
n = 8
p = .7*mass
v = p/np.hypot(mass,p)
close(v,v[0])
encounters = np.arange(1.,n+1)/(.9-v)
assert np.all(np.diff(encounters)>0) and encounters[0]>0
F = np.exp(2j*pi*np.outer(np.arange(n),np.arange(n))/n)/sqrt(n)
close(adj(F)@F,np.eye(n))
# Each gate block acts on one occupied tag or slot plus the vacuum.
gates = []
for j in range(n):
    G = np.eye(n+2,dtype=complex)
    G[[0,j+1]] = G[[j+1,0]]
    if j==n-1: G[1:9] = F@G[1:9]
    close(adj(G)@G,np.eye(n+2))
    gates.append(G)
# Counter shift takes input block j to block j+1. Its reverse is the adjoint.
W = np.zeros((80,80),complex)
for j,G in enumerate(gates):
    q = (j+1)%8
    W[q*10:q*10+10,j*10:j*10+10]=G
close(adj(W)@W,np.eye(80))
Y = np.zeros_like(W)
gate = np.block([[W,Y],[Y,adj(W)]])
swap = np.block([[Y,np.eye(80)],[np.eye(80),Y]])
close((swap@gate)@(swap@gate),np.eye(160))
def ordered(order):
    state = np.vstack((np.eye(n),np.zeros((n,n)))).astype(complex)
    for j,encounter in enumerate(order):
        indices = [encounter]+list(range(n,2*n))
        state[indices] = gates[j][:9,:9]@state[indices]
    close(state[:n],np.zeros((n,n)))
    return state[n:]
close(ordered(range(n)), F)
assert np.linalg.norm(ordered([1,0,2,3,4,5,6,7])-F)>1
print("Transmitting tag gate, equal central velocities and all eight columns passed. Reordering changes the map.")
