"""Direct pooling, finite matrices. Python 3.11 and NumPy."""
import numpy as np
from itertools import combinations

rng = np.random.default_rng(51052)
def adj(a):
    return a.conj().T
def realroot(d):
    e,u = np.linalg.eigh(d)
    return (u*np.sqrt(np.maximum(0,e)))@adj(u)
def trial(ts,c):
    # T^*T is the transpose of the marginal on the inaccessible records.
    m,d = len(ts),ts[0].shape[1]
    assert np.isclose(np.vdot(c,c),1)
    assert all(np.isclose(np.vdot(t,t),1) for t in ts)
    inv = [np.linalg.pinv(t,rcond=1e-11) for t in ts]
    vals,b = np.linalg.eigh(sum(np.eye(d)-u@t for u,t in zip(inv,ts)))
    b = b[:,vals<1e-9]
    if b.shape[1]==0:
        return 0.
    M = adj(b)@sum(abs(a)**2*u@adj(u) for a,u in zip(c,inv))@b
    H = b@np.linalg.inv(M)@adj(b)
    lam = np.trace(H).real/m
    X = realroot(np.linalg.inv(M)/(m*lam))@adj(b)
    assert np.isclose(np.vdot(X,X),1)
    W = [np.sqrt(m*lam)*a*X@u for a,u in zip(c,inv)]
    V = np.hstack(W)
    assert np.max(np.abs(V@adj(V)-np.eye(b.shape[1])))<1e-8
    for a,w,t in zip(c,W,ts):
        assert np.max(np.abs(w@t-np.sqrt(m*lam)*a*X))<1e-8
    # Check the saturated block inequality. Any positive increase fails.
    G = np.kron((c.conj()[:,None]@c[None,:]),H)
    D = np.zeros_like(G,dtype=complex)
    for i,t in enumerate(ts):
        D[d*i:d*(i+1),d*i:d*(i+1)]=adj(t)@t
    assert np.linalg.eigvalsh(D-G).min()>-1e-8
    assert np.linalg.eigvalsh(D-1.001*G).min()<-1e-12
    assert 0<lam<=1/m+1e-9
    return lam

def equal(m):
    return np.ones(m)/np.sqrt(m)

t = [np.diag([0 if i==j else 1/np.sqrt(2) for j in range(3)]) for i in range(3)]
assert trial(t,equal(3))==0
pairs=[trial(list(a),equal(2)) for a in combinations(t,2)]
assert np.allclose(pairs,.25)
print("Three missing-one records, pair coefficients",*[round(x,4) for x in pairs],"whole 0")
for m in range(3,12):
    ts = [(np.eye(m)-np.diag(e))/np.sqrt(m-1) for e in np.eye(m)]
    for k in range(1,m+1):
        assert np.isclose(trial(ts[:k],equal(k)),(m-k)/(k*(m-1)))
print("63 equal-weight subset checks for 3-11 routes.")
n = 0
for m in [2,3,4,6]:
    for d in [2,3,4]:
        for j in range(10):
            ts = [rng.normal(size=(d+1,d))+1j*rng.normal(size=(d+1,d)) for i in range(m)]
            ts = [t/np.linalg.norm(t) for t in ts]
            c = rng.normal(size=m)+1j*rng.normal(size=m)
            c /= np.linalg.norm(c)
            assert trial(ts,c)>0
            n+=1
print(n,"full-rank complex cases with a saturating contraction.")
for eps in [0,.00001,.1,.5]:
    ts=[np.diag(np.sqrt([1-eps,eps])),np.diag(np.sqrt([eps,1-eps]))]
    assert np.isclose(trial(ts,equal(2)),2*eps*(1-eps))
print("Binary noisy copies, coefficient 2e(1-e) checked at four noise levels.")
