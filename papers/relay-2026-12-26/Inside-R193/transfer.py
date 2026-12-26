"""R193. Matched transfers and frame words. Purely synthetic."""
import numpy as np
from itertools import product

rng=np.random.default_rng(193)
def boost(n,t):
    n=n/np.linalg.norm(n)
    c,h=np.cosh(t),np.sinh(t)
    M=np.eye(len(n)+1)
    M[0,0]=c
    M[1:,0]=M[0,1:]=h*n
    M[1:,1:]+=(c-1)*np.outer(n,n)
    return M
def images(q,F):
    mats=[np.eye(len(q)),*F,*[np.linalg.inv(x) for x in F]]
    first=np.stack([M@q for M in mats],axis=1)
    return first,np.column_stack([M@first for M in mats])
def norm(A):
    return np.linalg.norm(A,2)
def rank(A):
    return np.linalg.matrix_rank(A,1e-9)
for d in [2,3,4,5]:
    for _ in range(40):
        N=rng.normal(size=(d,d))
        while np.linalg.cond(N)>6:
            N=rng.normal(size=(d,d))
        N=N/np.linalg.norm(N,axis=1)[:,None]
        F=[boost(n,rng.uniform(.3,1.2)) for n in N]
        v=rng.normal(size=d)
        v/=np.linalg.norm(v)
        cases=[np.r_[0,v],np.r_[1,v],np.r_[1,2*v],np.r_[1,0*v],
               np.r_[1,np.linalg.solve(N,rng.choice([-1,1],d))]]
        for q in cases:
            P,X=images(q,F)
            assert rank(X)==d+1
            if q[0]!=0: assert rank(P)==d+1
            # Independent perturbations of base and extended transfer tables.
            R=F[0]+.02*rng.normal(size=(d+1,d+1))
            Y=X+.01*rng.normal(size=X.shape)
            RHS=(norm(F[0]@X-R@Y)+norm(R)*norm(Y-X))/np.linalg.svd(X,compute_uv=False)[-1]
            assert norm(F[0]-R)<=RHS+1e-11
        # Solve for all symmetric metrics invariant under this family.
        basis=[]
        for i,j in product(range(d+1),repeat=2):
            if i<=j:
                E=np.zeros((d+1,d+1))
                E[i,j]=E[j,i]=1
                basis.append(E)
        C=np.stack([np.array([M.T@E@M-E for M in F]).ravel() for E in basis],axis=1)
        assert rank(C)==len(basis)-1
        metric=np.diag([1]+[-1]*d)
        assert all(norm(M.T@metric@M-metric)<1e-10 for M in F)
print("800 synthetic nonzero transfers in spatial dimensions 2 to 5.")
print("All depth-two spans and error bounds passed. All 160 symmetric invariant spaces had dimension one.")
F=[boost(n,.7) for n in np.eye(3)]
q=np.array([0.,1.,0.,0.])
C=np.diag([1,1,2,3])
R=[np.linalg.inv(C)@M@C for M in F]
P,X=images(q,F)
Q,Y=images(q,R)
assert norm(P-Q)<1e-10 and rank(P)==2
assert rank(X)==4 and norm(X-Y)>.1
assert abs((F[1]@F[0]@q-R[1]@R[0]@q)[2]-np.sinh(.7)**2/2)<1e-12
print(f"Unequal cones agree on every single change. A two-step discrepancy is {np.sinh(.7)**2/2:.9f}.")
one=[boost([1],.4)]
assert rank(images(np.ones(2),one)[1])==1
print("One-dimensional null transfer stays rank one as predicted.")
