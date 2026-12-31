"""Cross-check the actual projective measurement against the loop/Jordan calculation."""
import numpy as np
from math import exp


def swap_pair(x,y):
    m = x.shape[0]
    I = np.eye(m*m)
    S = I.reshape(m,m,m,m).swapaxes(0,1).reshape(m*m,m*m)
    rho = np.kron(x,y)
    def branch(s):
        P = (I+s*S)/2
        return np.trace((P@rho@P).reshape(m,m,m,m),axis1=1,axis2=3)
    diff = branch(1)-branch(-1)
    assert np.allclose(diff,(x@y+y@x)/2,atol=1e-13,rtol=1e-11)
    return diff


def path(xs):
    x = xs[0]
    for y in xs[1:]:
        x = swap_pair(x,y)
    return np.trace(x).real


def cycle(m,phi,rad):
    n=m+1
    G = np.eye(n,dtype=complex)
    for j in range(n):
        G[j,(j+1)%n] = rad*np.exp(1j*phi/n)
        G[(j+1)%n,j] = G[j,(j+1)%n].conjugate()
    vals,Q = np.linalg.eigh(G)
    assert vals.min()>-1e-11
    keep=vals>1e-11
    V = np.sqrt(vals[keep,None])*Q[:,keep].conj().T
    assert np.allclose(V.conj().T@V,G)
    return [np.outer(x,x.conj()) for x in V.T]


for m in range(2,10):
    n = m+1
    r = 1/(2*np.cos(np.pi/(2*n)))
    for phi,rad in [(np.pi/2,r),(0.0,0.4),(0.39,0.4),(-1.1,0.4)]:
        ps = cycle(m,phi,rad)
        if phi==np.pi/2:
            assert len(ps[0])==m
        product = np.prod([path([ps[j],ps[(j+1)%n]]) for j in range(n)])
        s = path(ps)
        assert abs(s-2**(3-n)*rad**n*np.cos(phi))<1e-12
        gap = product-(2**(n-3)*s)**2
        assert abs(gap/rad**(2*n)-np.sin(phi)**2)<1e-7
    print(f"cycle length {n:2}: return products and four phase checks passed")

def density(m,theta):
    A = np.diag(np.ones(m-1),1).astype(complex)
    A[-1,0] = np.exp(1j*theta)
    return (4*np.eye(m)+A+A.conj().T)/(4*m)


for m in range(3,9):
    x = density(m,np.pi/2)
    y = x.T
    z = np.diag(np.diag(x))
    p = path([x,x])
    for state,gap in [(x,0),(y,1/(2*m*m)),(z,1/(8*m))]:
        q,r = path([state,state]),path([x,state])
        assert abs((p+q-2*r)-gap)<1e-12
    # Compare all signs at two internal nodes, then the signs at the root.
    D = np.diag(np.arange(1,m+1))*2/(m*(m+1))
    tree = path([swap_pair(x,D),swap_pair(D,x)])
    words = [x@D,D@x]
    loop = sum(np.trace(i@j) for i in words for j in words)/4
    assert abs(tree-loop)<1e-13
    # Signed path moments and Newton identities.
    sigma = (D+x)/2
    moments = [None]+[path([sigma]*j) for j in range(1,m+1)]
    e = [1]
    for j in range(1,m+1):
        e.append(sum((-1)**(i-1)*moments[i]*e[j-i] for i in range(1,j+1))/j)
    assert abs(e[m]-np.linalg.det(sigma))<1e-13
print("Three sign means, branched comparison and moment determinant passed for m=3..8.")
N = 216000
delta = 1/150
risk = 6*exp(-N*delta**2/2)
assert risk<0.05 and 4*delta < 1/36
print(f"Three-level power calculation, {N} trials per mean, decision error at most {risk:.6f}.")
