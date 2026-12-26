"""Reconstruct each inverse spatial form from six active preparations."""
import numpy as np

rng = np.random.default_rng(1974)
I = np.eye(3)
cycle = [(0,1),(1,2),(2,0)]
def response(K,w):
    # Work in (E,p) for dynamics. Divide Gp by E only at readout.
    G = np.linalg.inv(K)
    maps = []
    for v in w:
        c = 1/np.sqrt(1-v@K@v)
        M = np.eye(4)
        M[0,0],M[0,1:],M[1:,0] = c,c*v,c*K@v
        M[1:,1:] += c*c/(1+c)*np.outer(K@v,v)
        eta = np.zeros((4,4))
        eta[0,0],eta[1:,1:] = 1.,-G
        assert np.linalg.norm(M.T@eta@M-eta)<1e-10
        maps.append(M)
    base = np.array([rng.uniform(.2,8.),0.,0.,0.])
    def read(z):
        return G@z[1:]/z[0]
    V = np.array([read(T@base) for T in maps])
    D = np.array([read(maps[j]@maps[i]@base) for i,j in cycle])
    assert np.max(abs(V-w))<1e-10
    return V,D

def reconstruct(V,D):
    gram = np.zeros((3,3))
    for velocity,(i,j) in zip(D,cycle):
        h = V[[i,j]].T
        a,b = np.linalg.lstsq(h,velocity,rcond=None)[0]
        assert np.linalg.norm(h@[a,b]-velocity)<1e-10
        assert a>0 and 1+a>b>0
        c = b/(1+a-b)
        gram[j,j] = 1-1/(c*c)
        gram[i,j] = gram[j,i] = 1/(a*c)-1
    W = np.linalg.inv(V)
    return W@gram@W.T

for _ in range(300):
    F = rng.normal(size=(3,3))
    K = F@F.T+.4*I
    V = rng.normal(size=(3,3))
    while np.linalg.cond(V)>6:
        V = rng.normal(size=(3,3))
    V *= (rng.uniform(.16,.8,size=3)/np.sqrt(np.diag(V@K@V.T)))[:,None]
    assert np.linalg.norm(reconstruct(*response(K,V))-K)<1e-8
print("300 positive forms recovered from six preparations using oblique commands.")
K = I.copy()
K[0,2] = K[2,0] = .5
a,b = response(I,.6*I)
c,d = response(K,.6*I)
assert np.linalg.norm(a-c)+np.linalg.norm(b[:2]-d[:2])<1e-10
assert abs(b[2,2]/.6-.8)<1e-12 and abs(d[2,2]/.6-40/59)<1e-12
assert np.linalg.norm(b[2]-d[2])>.07
print(f"Five preparations agree. Sixth velocity discrepancy {np.linalg.norm(b[2]-d[2]):.9f}.")
# Verify a real energy release in common units by a feasible momentum step.
def prepare(K,m,v):
    return m*K@v/np.sqrt(1-v@K@v)
G = np.linalg.inv(K)
p = prepare(I,2.,b[2])
r = prepare(K,3.,d[2])
def F(q):
    return np.sqrt(4+(p+q)@(p+q))+np.sqrt(9+(r-q)@G@(r-q))
z = b[2]-d[2]
M = I/2+G/3
q = -np.linalg.solve(M,z)
saved = F(0)-F(q)
assert saved>=-z@q/2>0
print(f"Sixth preparation, masses 2 and 3. Feasible decrease {saved:.9f}.")
