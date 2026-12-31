"""R456. Dense checks of the two local spectral bounds. Python 3.11 and NumPy."""
import os
for key in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS"):
    os.environ[key] = "1"

from fractions import Fraction
from itertools import product
from math import prod

import numpy as np

rng = np.random.default_rng(456)
signs = (-1,1)
tol = 1e-10


def close(A, B):
    assert np.max(abs(A-B)) < tol


def lift(A, sites, dims):
    order = list(sites) + [i for i in range(len(dims)) if i not in sites]
    sizes = tuple(dims[i] for i in order)
    n = len(dims)
    undo = list(np.argsort(order))
    full = np.kron(A, np.eye(prod(dims)//len(A)))
    return full.reshape(sizes*2).transpose(undo+[n+i for i in undo]).reshape(full.shape)


def marginal(rho, sites, dims):
    n = len(dims)
    perm = list(sites) + [i for i in range(n) if i not in sites]
    a = prod(dims[i] for i in sites)
    b = prod(dims)//a
    T = rho.reshape(dims*2).transpose(perm+[n+i for i in perm])
    return T.reshape(a,b,a,b).trace(axis1=1,axis2=3)


def phi(rho, i, dims, q, s):
    d, n = dims[i], len(dims)
    T = rho.reshape(dims*2)
    X = np.moveaxis(T,(i,n+i),(0,1))
    I = np.eye(d).reshape((d,d)+(1,)*(2*n-2))
    Y = ((q/d)*I*X.trace(axis1=0,axis2=1)+s*X.swapaxes(0,1))/(q+s)
    return np.moveaxis(Y,(0,1),(i,n+i)).reshape(rho.shape)


def sharp_law(dims, edges, C):
    # The test graphs use even indices for A and odd indices for B.
    # Work in rationals, cancelling the common square root in the slope.
    def node(d,s):
        return Fraction((d+s)*(C-d*s),2*d*(C-1))

    def pair(d,e,s,t):
        return Fraction((d+s)*(e+t)*(C-d*e*s*t),4*d*e*(C-1))

    def transition(d,e,s,t):
        slope = Fraction(d*(e*e-1),e*(d*d-1))
        x = (2*node(e,1)-1)+slope*(s-(2*node(d,1)-1))
        assert -1 <= x <= 1
        return (1+t*x)/2

    neighbors = [set() for _ in dims]
    for i,j in edges:
        assert i%2 != j%2
        neighbors[i].add(j)
        neighbors[j].add(i)
    B = sorted((i for i in range(1,len(dims),2) if neighbors[i]),
               key=lambda i:-dims[i])
    chosen = [(i,next(j for j in B if j in neighbors[i]))
              for i in range(0,len(dims),2) if neighbors[i]]
    independent = B[:1]+[i for i,N in enumerate(neighbors) if not N]

    law = []
    for w in product(signs,repeat=len(dims)):
        p = prod(node(dims[i],w[i]) for i in independent)
        for i,j in zip(B,B[1:]):
            p *= transition(dims[i],dims[j],w[i],w[j])
        for i,j in chosen:
            p *= pair(dims[i],dims[j],w[i],w[j])/node(dims[j],w[j])
        assert p >= 0
        if p:
            law.append((w,p))
    assert sum(p for _,p in law) == 1
    for i,d in enumerate(dims):
        for s in signs:
            assert sum(p for w,p in law if w[i]==s)==node(d,s)
    for i,j in edges:
        for s,t in product(signs,repeat=2):
            assert sum(p for w,p in law if w[i]==s and w[j]==t)==pair(dims[i],dims[j],s,t)
    return [(w,float(p)) for w,p in law]


def check_state(rho, H, dims, edges, use_sharp):
    q = max(dims)
    if use_sharp:
        C = max([q]+[dims[i]*dims[j] for i,j in edges])
        law = sharp_law(dims,edges,C)
        parameters = dims
    else:
        C = q*q
        law = [(tuple(s*(-1)**i for i in range(len(dims))),.5) for s in signs]
        parameters = (q,)*len(dims)
    sigma = np.zeros_like(rho)
    for w,p in law:
        X = rho.T
        for i,s in enumerate(w):
            X = phi(X,i,dims,parameters[i],s)
        sigma += p*X
    close(sigma,sigma.conj().T)
    assert abs(sigma.trace()-1) < tol
    assert np.linalg.eigvalsh(sigma)[0] >= -tol
    for support in [(i,) for i in range(len(dims))]+edges:
        A = marginal(rho,support,dims)
        B = marginal(sigma,support,dims)
        close((C-1)*B+A,C*np.eye(len(A))/len(A))
    close(np.trace(H @ ((C-1)*sigma+rho)), C*H.trace()/len(H))


def random_case(dims, cycle=False):
    n = len(dims)
    edges = [(i,i+1) for i in range(n-1)]
    if cycle:
        assert n%2 == 0
        edges.append((0,n-1))
    C = max(dims[i]*dims[j] for i,j in edges)
    nearest = 1.
    for _ in range(3):
        terms = []
        for S in [(i,) for i in range(n)]+edges:
            a = prod(dims[i] for i in S)
            X = rng.normal(size=(a,a))+1j*rng.normal(size=(a,a))
            terms.append(lift((X+X.conj().T)/np.sqrt(2*a),S,dims))
        A,B = terms[n:n+2]
        assert np.linalg.norm(A @ B-B @ A) > .01
        H = sum(terms)
        E,V = np.linalg.eigh(H)
        mu = H.trace().real/len(H)
        ratio = min(mu-E[0],E[-1]-mu)/np.ptp(E)
        assert ratio >= 1/C-tol
        nearest = min(nearest,ratio)
        for j in (0,-1):
            rho = np.outer(V[:,j],V[:,j].conj())
            local = marginal(rho,(0,),dims)
            assert (local @ local).trace().real < 1-1e-8
            check_state(rho,H,dims,edges,False)
            check_state(rho,H,dims,edges,True)
    print(f"{'cycle' if cycle else 'chain'} {str(dims):16}  {nearest:.7f}   {1/C:.7f}")


def sharp(dims):
    edges = [(i,i+1) for i in range(len(dims)-1)]
    ij = max(edges,key=lambda e:dims[e[0]]*dims[e[1]])
    a,b = (dims[i] for i in ij)
    v = np.eye(a,b).ravel()/np.sqrt(min(a,b))
    P = lift(np.outer(v,v),ij,dims)
    for s in signs:
        E = np.linalg.eigvalsh(s*P)
        distance = E.mean()-E[0] if s==1 else E[-1]-E.mean()
        assert abs(distance/np.ptp(E)-1/(a*b)) < tol
    print(f"Sharp for both signs on {dims}, ratio 1/{a*b}.")


if __name__ == "__main__":
    print("Three noncommuting draws per graph. Smaller endpoint distance / width.")
    print("Graph and dimensions       minimum     bound")
    random_case((2,2,2,2,2))
    random_case((3,3,3))
    random_case((2,3,2,4))
    random_case((2,3,2,4),cycle=True)
    # Two-step regression, different earliest neighbours, an optional
    # isolated vertex and exact edge laws on all 2^6 sign assignments.
    ring = [(i,(i+1)%6) for i in range(6)]
    sharp_law((2,5,3,4,2,3),ring,15)
    sharp_law((2,5,3,4,2,3,17),ring,17)
    print("Exact sign laws passed on a six-cycle, with and without an isolated vertex.")
    sharp((2,2,2))
    sharp((3,3))
    sharp((3,2,4))
    z = np.diag([1.,-1.])
    H = np.linalg.matrix_power(np.eye(16)+sum(lift(z,(i,),(2,)*4) for i in range(4)),2)
    E = np.linalg.eigvalsh(H)
    close(np.array([E[0],E.mean(),E[-1]]), np.array([1.,5.,25.]))
    assert (E.mean()-E[0])/np.ptp(E) < .25
    print("Complete graph K4, commuting example. Ratio 1/6 violates 1/4.")
    print("All state positivity, marginal and expectation checks passed.")
