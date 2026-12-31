"""Model checks for the no-recurrence interruption contrast."""
import numpy as np
from scipy.stats import binom
from math import ceil, log, sqrt

rng = np.random.default_rng(501020)
def check(x,y):
    np.testing.assert_allclose(x,y,atol=1e-10,rtol=1e-10)

def tr(M):
    return M.trace().real/len(M)

def unit(d):
    G = rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
    return np.linalg.qr(G)[0]

def process(A):
    out = np.zeros(A.shape,complex)
    for w in rng.dirichlet(np.ones(3)):
        U = unit(len(A))
        out += w*U@A@U.conj().T
    return out

def verify(p,q,F,B):
    d = p+q
    A = np.diag([1.]*p+[-1.]*q)
    off = lambda H: (H-A@H@A)/2
    g,w = tr(F@B),tr(F@(B-off(B)))
    K = g-w
    G = F if K>=0 else -F
    O = (off(G)+off(B))/2
    W,sv,Vh = np.linalg.svd(O[:p,p:],full_matrices=False)
    J = np.zeros((d,d),complex)
    J[:p,p:] = W@Vh
    J += J.conj().T
    check(A@J+J@A,0)
    check(J@J@J,J)
    check(tr(J@J),2*min(p,q)/d)
    assert abs(K)<=1-abs(tr(A))+1e-10
    assert tr((G-J)@(G-J)+(B-J)@(B-J))<=4*(1-abs(K))+1e-10
    assert abs(K)<=tr(O@O)+1e-10
    check(tr(O@J),2*sum(sv)/d)
    return K

def run():
    cases = tight = 0
    for d in range(2,15):
        for p in range(1,d):
            q = d-p
            A = np.diag([1.]*p+[-1.]*q)
            for _ in range(20):
                verify(p,q,process(A),process(A))
                cases += 1
            match = min(p,q)
            F = np.zeros((d,d))
            for j in range(match):
                F[j,p+j] = F[p+j,j] = 1.
            F += (np.eye(d)-F@F)@A
            check(F@F,np.eye(d))
            for s in [1,-1]:
                B = F if s>0 else A@F@A
                check(verify(p,q,F,B),s*2*match/d)
                tight += 1
    print(cases,"random process pairs and",tight,"sharp endpoints passed.")

def plan():
    n = 8192
    delta = 2*sqrt(log(100)/n)
    threshold = .90 + delta
    # In the ideal oriented model every unbroken score is +1.
    # Interrupted successes are fair, independently across the n trials.
    last = ceil((2-threshold)*n/2)-1
    print("Per arm",n,"one-sided 99 percent margin %.8f"%delta)
    print("To certify contrast above 0.90, observed contrast must exceed %.8f"%threshold)
    print("Ideal model, largest interrupted +1 count passing:",last)
    print("Ideal probability of missing the threshold %.8g"%binom.sf(last,n,.5))
    assert 2-2*last/n>threshold>=2-2*(last+1)/n

if __name__=="__main__":
    run()
    plan()
