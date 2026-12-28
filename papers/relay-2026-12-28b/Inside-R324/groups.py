"""Six group elements on a ring with two cuts. Compute directly in the group basis."""
from itertools import permutations
from math import pi,sqrt,log
import numpy as np
assert __debug__
S=list(permutations(range(3)))
mulS=lambda x,y:tuple(x[j] for j in y)
def perms(q):
    P=np.eye(3)[:,q]
    tr=int(np.trace(P))
    s=1 if tr in (0,3) else -1
    return [1,s,tr-1]
Z=list(range(6))
def analyse(G,mul,chars):
    N=len(G)
    c=np.array([chars(x) for x in G])
    dims=np.rint(c[0].real).astype(int)
    assert np.linalg.norm(c.conj().T@c/N-np.eye(len(dims)))<1.e-11
    W=np.zeros((N,N,N))
    for i,x in enumerate(G):
        for j,y in enumerate(G):
            W[i,j,G.index(mul(x,y))]=1/sqrt(N)
    def run(p):
        wave=c@np.sqrt(p)/sqrt(N)
        A=W@wave
        # Closed ring state is invariant under conjugation of its holonomy.
        assert np.linalg.norm(A-A.T)<1e-12
        for h in G:
            i=[G.index(mul(x,h)) for x in G]
            j=[G.index(mul(h,x)) for x in G]
            assert np.linalg.norm(A[i,:]-A[:,j])<1e-12
        vals=np.linalg.eigvalsh(A@A.conj().T)
        expected=np.sort(np.repeat(p/(dims**2),dims**2))
        assert np.linalg.norm(vals-expected)<1e-12
        H=-sum(x*log(x) for x in vals if x>1e-12)
        H0=-sum(x*log(x) for x in p if x>0)
        extra=2*np.dot(p,np.log(dims))
        assert abs(H-H0-extra)<1e-12
        print("  %.8f + %.8f = %.8f"%(H0,extra,H))
        return H
    for i,d in enumerate(dims):
        assert abs(run(np.eye(len(dims))[i])-2*log(d))<1e-12
    assert abs(run(dims**2/N)-log(N))<1e-12
    return run(np.ones(len(dims))/len(dims))
print("Sector entropy + two end contributions. Fixed sectors, then squared dimensions, then uniform sectors.")
print("Z6")
H1=analyse(Z,lambda x,y:(x+y)%6,lambda x:[np.exp(2j*pi*i*x/6) for i in Z])
print("S3")
H2=analyse(S,mulS,perms)
assert H2<H1
# Independent rotations on the two replicas versus one common rotation.
U=np.stack([np.array([1,-1,0])/sqrt(2),np.array([1,1,-2])/sqrt(6)],axis=1)
R=[U.T@np.eye(3)[:,p]@U for p in S]
W=np.eye(4).reshape(2,2,2,2).swapaxes(0,1).reshape(4,4)
def miss(A,B):
    C=np.kron(A,B)
    return np.linalg.norm(C@W-W@C,2)
assert max(miss(A,A) for A in R)<1e-12
assert max(miss(A,B) for A in R for B in R)>1.
print("Swap is invariant under a common rotation and fails for independent endpoint rotations.")
