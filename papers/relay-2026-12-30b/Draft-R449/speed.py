"""R449. Probability of any minus with retained probes and one continuing device."""
import os
for name in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[name] = "1"
from math import exp, log1p, expm1, sqrt
import numpy as np

def target(lam, b):
    return -expm1(b*log1p(expm1(-2*lam/b)/2))


def run(b, n, lam, speed, m, seed):
    rng = np.random.default_rng(seed)
    z = rng.normal(size=(2*m,2*m))+1j*rng.normal(size=(2*m,2*m))
    H = z+z.conj().T
    d,V = np.linalg.eigh(H)
    d -= (d[0]+d[-1])/2
    d *= speed/d[-1]
    U = (V*np.exp(-1j*d/(b*n)))@V.conj().T
    J = np.kron(np.array([[0.,1.],[1.,0.]]),np.eye(m))
    C = np.vstack([np.eye(m),np.eye(m)])/sqrt(2.)
    F = U@J
    S = np.linalg.matrix_power(F,n)
    diff = np.linalg.norm(J@S@C-S@C,ord=2)/2
    assert diff <= np.linalg.norm(F-J,ord=2)+1e-10
    # All-plus amplitude on the same private register. Probes are never reused.
    A = C.conj().T@S@C
    v = rng.normal(size=m)+1j*rng.normal(size=m)
    v /= np.linalg.norm(v)
    allplus = np.linalg.matrix_power(A,b)@v
    p = 1-np.linalg.norm(allplus)**2
    bound = speed**2/(b*n*n)
    assert -1e-10 <= p <= min(1., bound)+1e-9
    if b <= 4:
        # Keep every past output explicitly as a label and check the contraction.
        rows = v[None,:]
        for _ in range(b):
            rows = (rows@(S@C).T).reshape(-1,m)
        f = rows.sum(axis=0)/sqrt(2**b)
        assert np.linalg.norm(f-allplus)<2e-11
        assert abs(np.linalg.norm(rows)-1)<2e-11
    return p,bound,target(lam,b)


if __name__=="__main__":
    assert __debug__
    count = 0
    for m in [1,2,5,9]:
        for b in [1,2,3,4,8,25]:
            for n in [1,3,8,39,100]:
                for speed in [.4,1.,4.]:
                    run(b,n,1.,speed,m,449+m)
                    count += 1
    print(count,"deterministic Hermitian examples checked; explicit joint outputs through B=4")
    print("One continuing register, private dimension 5, lambda 1, speed 1")
    print("blocks ticks per block   any minus    upper bound   target    forced gap at least")
    for b,n in [(1,10),(1,100),(4,25),(10,10),(20,50)]:
        p,bound,t = run(b,n,1.,1.,5,454)
        print(f"{b:4d} {n:4d}    {p:.8f}   {bound:.8f}   {t:.8f}   {t-bound:.8f}")
    print("B=1, n=100, error .01, necessary generator norm at least",
          f"{100*sqrt(target(1,1)-.01):.6f}")
    print("Unlimited control minimax gap", f"{1-exp(-1):.8f}")
