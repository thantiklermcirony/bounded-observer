"""One-pass degeneracy, two-pass break and a coherent order measurement."""
import numpy as np
from scipy.linalg import block_diag
from functools import reduce
from itertools import combinations
from math import sqrt, pi
from tables import I,X,Y,Z
from matched import pairs
def kron(ops):
    return reduce(np.kron,ops,np.ones((1,1),complex))
def gammas(n):
    r=n//2
    out=[]
    for j in range(r):
        for b in [X,Y]:out.append(kron([Z]*j+[b]+[I]*(r-j-1)))
    if n%2:out.append(kron([Z]*r))
    return out
def step(ops,k):
    n=len(ops)
    a=np.eye(len(ops[0]))
    return ((np.cos(k).sum()-n+1)*a+1j*sum(np.sin(t)*b for t,b in zip(k,ops)))/(2*n-1)
def visit(u):
    return u.conj().T@u
def mix(h):
    return float(np.trace(h).real/len(h))
def full(ops,k):
    # Same selector with eight equal-frequency input states in both alternatives.
    D=len(ops[0]);n=len(ops)
    vec=np.sqrt(np.array([n-1]+[1]*n)/(2*n-1))
    h=vec-np.eye(n+1)[0]
    L=np.kron(np.eye(n+1)-2*np.outer(h,h)/(h@h),np.eye(D))
    return L@block_diag(-np.eye(D),*(np.cos(x)*np.eye(D)+1j*np.sin(x)*a for a,x in zip(ops,k)))@L
def exact_axis(ops,i):
    u=full(ops,np.eye(3)[i]*pi/2)
    for a,r in pairs:
        C=np.diag([r]*8+[1.]*24)
        u=u@C@u.conj().T@C@u
    assert np.linalg.norm(u[8:,:8])<2.e-12
    assert np.linalg.norm(visit(u)-np.eye(32))<1.e-11
    return u
if __name__=="__main__":
    rng=np.random.default_rng(4702)
    for n in range(2,10):
        ops=gammas(n)
        for k in rng.uniform(-pi,pi,(41,n)):
            F=visit(step(ops,k))
            a=1-np.cos(k)
            p=(1+sum(2*x*y for x,y in combinations(a,2)))/(2*n-1)**2
            assert np.linalg.norm(F-p*np.eye(len(F)))<1.e-12
        print("directions",n,"sector",len(ops[0]),"baseline 1/%d"%(2*n-1)**2)
    anti=[np.kron(b,np.eye(4)) for b in [X,Y,Z]]
    comm=[kron([Z if i==j else I for i in range(3)]) for j in range(3)]
    for k in rng.uniform(-pi,pi,(400,3)):
        a,b=[visit(step(u,k)) for u in (anti,comm)]
        assert abs(mix(a)-mix(b))<1.e-13
    print("400 mixed means agree")
    for name,ops in [("anticommuting",anti),("commuting",comm)]:
        F=visit(step(ops,[pi/2,pi/2,0]))
        assert abs(mix(F)-3/25)<1.e-12
        assert abs(mix(F@F)-(9 if name=="anticommuting" else 13)/625)<1.e-12
        U,V=exact_axis(ops,0),exact_axis(ops,1)
        diff=(U@V-V@U)[:,:8]/2
        plus=(U@V+V@U)[:,:8]/2
        assert np.linalg.norm(visit(diff)+visit(plus)-np.eye(8))<1e-11
        assert np.linalg.norm(visit(diff)-(name=="anticommuting")*np.eye(8))<1e-11
        print(name,"first %.4f second %.4f order minus %.6f"%(mix(F),mix(F@F),mix(visit(diff))))
    # Same number of active controls but different subsets.
    def pieces(k):
        return block_diag(step([X,Y],k[:2]),step([X,Y],k[1:]))
    for i,j in combinations(range(3),2):
        val=visit(pieces((np.eye(3)[i]+np.eye(3)[j])*pi/2))
        print("pair",i+1,j+1,"two sector probabilities"," ".join("%.6f"%x for x in val.diagonal().real[::2]))
