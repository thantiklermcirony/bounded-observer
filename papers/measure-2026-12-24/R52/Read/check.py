"""R52. Slater minors, reduced states and repeated occupation decisions.

Run with Python 3 and NumPy. All enumerations are of small finite systems.
Neither Monte Carlo nor an assumption of distinguishable fermions is used.
"""

from itertools import combinations, product
from math import factorial, pi, sin, sqrt
import numpy as np

if not __debug__:
    raise RuntimeError("Enable assertions")


def chain(links,t):
    edges=np.sqrt(np.arange(1,links+1)*np.arange(links,0,-1))
    H=np.diag(edges,1)+np.diag(edges,-1)
    ev,V=np.linalg.eigh(H)
    return (V*np.exp(-1j*ev*t))@V.T


def reduced(U,signs,A):
    """Put all observed modes first. Trace over identical remaining masks."""
    size=len(U)
    occupied=[2*j+size*fl for j,fl in enumerate(signs) if fl is not None]
    mat=np.kron(np.eye(2),U)[:,occupied]
    front=[a+size*f for f in (0,1) for a in A]
    order=front+[i for i in range(2*size) if i not in front]
    mat=mat[order]
    dim=2**len(front)
    groups={}
    for chosen in combinations(range(2*size),len(occupied)):
        i=sum(1<<k for k in chosen if k<len(front))
        rest=tuple(k for k in chosen if k>=len(front))
        if rest not in groups:
            groups[rest]=np.zeros(dim,complex)
        groups[rest][i]=np.linalg.det(mat[list(chosen),:])
    X=np.column_stack(list(groups.values()))
    rho=X@X.conj().T
    assert abs(np.trace(rho)-1)<1e-12
    return rho


def distance(a,b):
    return np.sum(abs(np.linalg.eigvalsh(a-b)))/2


def detector(f,h,r):
    """Column indexed by 00,10,01,11. Last output is a flagged erasure."""
    C=np.array([[1-f,1-h],[f,h]])
    return np.vstack([(1-r)*np.kron(C,C),np.full((1,4),r)])


def vote_error(probs,n):
    """True sign plus. Resolve ties fairly."""
    kernel=np.array([probs[2],probs[0]+probs[3]+probs[4],probs[1]])
    law=np.array([1.])
    for _ in range(n):
        law=np.convolve(law,kernel)
    return law[:n].sum()+law[n]/2


def bayes(a,b,n):
    """Independent brute-force optimal decision between two full output laws."""
    u=v=np.array([1.])
    for _ in range(n):
        u,v=np.kron(u,a),np.kron(v,b)
    return .5*np.minimum(u,v).sum()


def one_target(U,f,h,r):
    # Occupied nodes 0,2,4 are L inputs. Nodes 1,3,5 are blank S.
    # Link 0->5 carries the sought bit in this example.
    weights=abs(U[5,::2])**2
    w=weights[0]
    b=weights[1:].sum()
    T=detector(f,h,r)
    laws={}
    for signs in product((0,1),repeat=3):
        rho=reduced(U,signs,[5])
        x,y=[sum(v for v,s in zip(weights,signs) if s==i) for i in (0,1)]
        diag=np.array([(1-x)*(1-y),x*(1-y),(1-x)*y,x*y])
        assert np.max(abs(rho-np.diag(diag)))<1e-12
        laws[signs]=T@np.diag(rho).real
    for a,c in product((0,1),repeat=2):
        u,v=laws[0,a,c],laws[1,a,c]
        delta=abs(sum(z*(1-2*t) for z,t in zip(weights[1:],(a,c))))
        assert abs(.5*sum(abs(u-v))-(1-r)*(h-f)*w*(1+(h-f)*delta))<1e-12
    if w<=b:
        return
    # A numerically diagonalized perfect transfer can exceed 1 by roundoff.
    assert 0<=w+b<1+1e-12
    a,c=min(1.,f+(h-f)*w),min(1.,f+(h-f)*b)
    left,right=laws[0,1,1],laws[1,0,0]
    B=r+(1-r)*(sqrt(a*c)+sqrt((1-a)*(1-c)))**2
    assert abs(vote_error(left,1)-.5*(1-(1-r)*(h-f)*(w-b)))<1e-12
    for n in (1,2,3,6):
        risks=[]
        for signs,p in laws.items():
            if signs[0]==1:
                p=p[[0,2,1,3,4]]
            risks.append(vote_error(p,n))
        assert abs(max(risks)-bayes(left,right,n))<1e-12
        assert max(risks) <= .5*B**n+1e-12
    return w,b,left,B


def leakage():
    rng=np.random.default_rng(52)
    A=[4,5]
    worst=0.
    for j in range(16):
        if j<8:
            U=chain(5,(j+1)/8)
        else:
            U=np.linalg.qr(rng.normal(size=(6,6))+1j*rng.normal(size=(6,6)))[0]
        p=sum(abs(U[i,0])**2 for i in A)
        for s,t in product((0,1),repeat=2):
            empty,plus,minus=(reduced(U,[fl,s,t],A) for fl in (None,0,1))
            for M in (plus,minus):
                worst=max(worst,abs(distance(empty,M)-p))
            D=distance(plus,minus)
            assert p-1e-12<=D<=min(1.,2*p)+1e-12
    assert worst<1e-12
    print(f"Two-output access, 64 backgrounds. Max |add-one distance - p| = {worst:.3e}.")
    for t in (.15,.25,.5,.75):
        U=chain(5,t)
        p=abs(U[5,0])**2
        assert abs(p-sin(t)**10)<1e-12
        bound=(np.prod(np.sqrt(np.arange(1,6)*np.arange(5,0,-1)))*t**5/factorial(5))**2
        assert p<=bound
        if t==.25:
            print(f"Early t=0.25. p={p:.10g}, advantage over 1/2 <= t^10={bound:.10g}.")


def ambiguous():
    # Two equal weights permit a hidden swap at any repeat count.
    v=np.zeros(6)
    v[[0,2,4,5]]=np.sqrt([.2,.2,.35,.25])
    n=np.eye(6)[5]-v
    U=np.eye(6)-2*np.outer(n,n)/(n@n)
    assert np.max(abs(reduced(U,[0,1,1],[5])-reduced(U,[1,0,1],[5])))<1e-12
    print("Indistinguishable sign swap confirmed at w=0.2, b=0.55.")


if __name__=="__main__":
    leakage()
    ambiguous()
    U=chain(5,1.36)
    f,h,r=.02,.94,.08
    w,b,law,B=one_target(U,f,h,r)
    print(f"Late t=1.36. w={w:.8f}, b={b:.8f}, f={f}, h={h}, r={r}.")
    print("runs     minimax error      upper bound")
    for n in (1,3,6,10,20):
        print(f"{n:4d}     {vote_error(law,n):.9g}     {.5*B**n:.9g}")
    phases=np.exp(1j*np.arange(6)**2)
    rotated=one_target(phases[:,None]*U*phases[None,::-1],f,h,r)
    assert np.max(abs(law-rotated[2]))<1e-12
    for t in (pi/2,1.4,1.3,1.2):
        for noisy in ((0.,1.,0.),(.25,.25,0.),(0.,1.,1.),(.05,.9,.4)):
            one_target(chain(5,t),*noisy)
    print("Full-output decision checks passed, including phases, perfect transfer, blind readout and total erasure.")
