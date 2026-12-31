"""R505 deterministic synthetic checks. Assertions must be enabled."""
import numpy as np
from scipy.linalg import expm
from scipy.optimize import minimize_scalar

rng = np.random.default_rng(731505)
I = np.eye(2)
X = I[::-1].copy()
Z = np.diag([1., -1.])
R = X @ Z
W = np.kron(R, R)
basis = [I, X, Z, R]

def check(left, right):
    np.testing.assert_allclose(left, right, atol=3e-8, rtol=3e-8)

def mat(f):
    return np.array([[np.sum(x*f(y))/2 for y in basis] for x in basis])

def dynamics(jumps, k):
    H = k*R
    def evolve(x):
        v = H@x-x@H
        for D in jumps:
            L = D.T@D
            v += D@x@D.T-(L@x+x@L)/2
        return v
    return mat(evolve)

def split(G):
    A = G[1:3,1:3]
    b = G[1:3,0]
    return -(A+A.T)/2, b, -G[3,3], (A[0,1]-A[1,0])/4

def gram(D, b, l):
    t = np.trace(D)-l
    return np.block([[2*D-t*I,b[:,None]],[b[None,:],np.array([[t]])]])

def reconstruct(D, b, l, k):
    eig, V = np.linalg.eigh(gram(D, b, l))
    assert eig.min() >= -1e-8
    jumps = [-y*X+x*Z+r*R for x,y,r in (V*np.sqrt(eig.clip(min=0))/2).T]
    return dynamics(jumps,k)

def roots(D, b):
    # K(l)=K(0)+diag(1,1,-1)*l. Assumes inwardness established.
    v = np.linalg.eigvals(np.diag([-1.,-1.,1.])@gram(D,b,0))
    assert max(abs(v.imag)) < 1e-6
    return np.sort(v.real)[1:]

def margin(D, b):
    def loss(x):
        p = np.array([np.cos(x), np.sin(x)])
        return p@(D@p-b)
    angles = np.linspace(0,2*np.pi,201)
    idx = np.argmin([loss(x) for x in angles])
    v = angles[idx]
    return minimize_scalar(loss,bounds=(v-.04,v+.04),method='bounded',
                           options={'xatol':1e-14}).fun

def channel(ops,x):
    return sum(K@x@K.T for K in ops)

def normalise(x):
    return x/np.trace(x)

# Direct finite Kraus test with correlated inputs, repeatable second use,
# and an arbitrary reset supported on a reported sign sector.
for sample in range(256):
    ops = np.linalg.qr(rng.normal(size=(10,2)))[0].reshape(5,2,2)
    check(sum(K.T@K for K in ops),I)
    gain = sum(np.linalg.det(K) for K in ops)
    check(channel(ops,R),gain*R)
    check(sum(K.T@R@K for K in ops),gain*R)
    G = mat(lambda x:channel(ops,x))-np.eye(4)
    D,b,l,k = split(G)
    check(gram(D,b,l),sum(4*np.outer(w,w) for w in
          [np.array([np.sum(Z*K),-np.sum(X*K),np.sum(R*K)])/2 for K in ops]))
    both = [np.kron(K,I) for K in ops]
    z = rng.normal(size=(4,4))
    rho = normalise(z@z.T)
    for s in (-1,1):
        P = (np.eye(4)+s*W)/2
        w = P@rng.normal(size=(4,1))
        for post in (normalise(P@rho@P), normalise(w@w.T)):
            returned = channel(both,post)
            check(s*np.trace(returned@W),gain)
            for j in (-1,1):
                Q = (np.eye(4)+j*W)/2
                post2 = normalise(Q@returned@Q)
                check(j*np.trace(channel(both,post2)@W),gain)
print("256 random channels. 1,024 first returns and 2,048 repeated returns checked.")

for sample in range(160):
    jumps = rng.normal(size=(6,2,2))/3
    G = dynamics(jumps,rng.normal())
    D,b,l,k = split(G)
    low,high = roots(D,b)
    assert low-1e-8 <= l <= high+1e-8
    delta = margin(D,b)
    assert high-low >= 2*delta-1e-7
    assert (high-low)**2 <= 4*delta*(2*np.linalg.eigvalsh(D)[1]-delta)+1e-7
    for x in (low-1e-4,high+1e-4):
        assert np.linalg.eigvalsh(gram(D,b,x))[0] < 0
    for x in (low,(low+high)/2,high):
        A = reconstruct(D,b,x,k)
        target = G.copy()
        target[3,3] = -x
        check(target,A)
        check(expm(A*.7)[:3,:3],expm(G*.7)[:3,:3])
        check(expm(A*.7)[3,3],np.exp(-x*.7))
print("160 generators. Both endpoints and midpoint rebuilt. 320 outside rates rejected.")

for a,d,b,expect in [(1,1,0,[0,2]),(1,1,.8,[.4,1.6]),(1,1,1,[1,1]),
                     (0,2,0,[2,2]),(4,2,4,[2,2]),(0,0,0,[0,0])]:
    D = np.diag([float(a),float(d)])
    v = np.array([float(b),0.])
    check(roots(D,v),expect)
    for x in expect:
        check(reconstruct(D,v,x,.3)[1:3,:3],np.column_stack((v,-D-.6*R)))
    print("D diagonal", (a,d), "drift", (b,0), "hidden rate",expect)
for s in (-1,1):
    ops = np.array([I,R] if s==1 else [X,Z])/np.sqrt(2)
    check(mat(lambda x:channel(ops,x)), np.diag([1,0,0,s]))
# Same visible decay at unit rate. One process has no parity loss.
g0 = dynamics([R/np.sqrt(2)],0)
g2 = dynamics([X/np.sqrt(2),Z/np.sqrt(2)],0)
check(g0,np.diag([0,-1,-1,0]))
check(g2,np.diag([0,-1,-1,-2]))
t = np.log(2)
p = (1-expm(g2*t)[3,3])/2
check(p,3/8)
check(expm(g2*t)[:3,:3],expm(g0*t)[:3,:3])
print("Matched laws after visible contrast halves. Flip probabilities 0 and 3/8.")
print("Under the second ideal law, probability of ten unchanged signs %.8f." % ((1-p)**10))
# The protected memory matters. Two simultaneous reversals cancel.
check(np.kron(Z,Z).T@W@np.kron(Z,Z),W)
check(np.kron(Z,I).T@W@np.kron(Z,I),-W)
print("Two simultaneous reflections conceal each other. Synthetic checks complete.")
