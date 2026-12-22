"""Checks for local thermal realizations of the two-layer count law."""
from fractions import Fraction as F
from itertools import product
from math import prod, tanh
import numpy as np


def degree(n):
    # Rational tanh(Ax) for A=n*log(9/8)/2.
    pts = []
    for j in range(n//2+1, n+1):
        x = F(2*j-n, n)
        odds = F(9, 8)**(2*j-n)
        pts.append((x*x, (odds-1)/(odds+1)/x))
    order = 0
    vals = [y for _,y in pts]
    while vals:
        assert all((-1)**order*y > 0 for y in vals)
        order += 1
        vals = [(v-u)/(pts[i+order][0]-pts[i][0])
                for i,(u,v) in enumerate(zip(vals,vals[1:]))]
    return 2*order-1


def approx(d, A=1.05):
    # Testing approximation on selected positive magnetizations at N=450.
    m = (d+1)//2+1
    xs = [round((i+1)*225/m)/225 for i in range(m)]
    w = [1/(x*prod(x*x-y*y for y in xs if y != x)) for x in xs]
    gap = abs(sum(v*tanh(A*x) for v,x in zip(w,xs)))/sum(map(abs,w))
    print("depth", d, "absolute error lower bound (numerical)", "%.10g"%gap)


def bridge(n, A=1.05):
    # Build all spin configurations and sum out every accumulator by transfer.
    q = n+1
    k = 2*np.arange(q)-n
    K = np.exp((A/n)*np.outer(k,k))
    eps = np.exp(-2*A*n)/(16*n)
    r = (1-eps)**n
    I = np.eye(q)
    U = np.ones((q,q))/q
    inv = U+(I-U)/r
    B = inv@K@inv.T
    assert np.min(B)>0 and np.linalg.matrix_rank(K)==q
    updates = [(1-eps)*np.roll(I,bit,axis=1)+eps*U for bit in range(2)]
    labels = np.array(list(product([0,1], repeat=n)))
    counts = labels.sum(axis=1)
    messages = []
    for bits in labels:
        row = I[0]
        for b in bits:
            row = row@updates[b]
        messages.append(row)
    M = np.array(messages)
    assert np.max(abs(M-(r*I+(1-r)*U)[counts]))<1e-13
    H = M@B@M.T
    assert np.max(abs(H/K[np.ix_(counts,counts)]-1))<1e-10
    P = H/H.sum(axis=1,keepdims=True)
    x = k[counts]/n
    y = P@x
    assert max(abs(y-np.tanh(A*x)))<1e-12
    assert max(abs(n*(P@(x*x)-y*y)-(1-y*y)))<1e-11
    print("bridge N",n,"rank",q,"noise %.7g minimum weight %.7g"%(eps,B.min()))


def mirror(n=3, A=1.05):
    # Direct two-layer energy. Rate one per spin, joint Gibbs equilibrium.
    spins = np.array(list(product([-1,1], repeat=2*n)))
    size = len(spins)
    left = spins[:,:n].sum(axis=1)
    right = spins[:,n:].sum(axis=1)
    weight = np.exp(A*left*right/n)
    pi = weight/weight.sum()
    root = np.sqrt(pi)
    Q = np.zeros((size,size))
    idx = np.arange(size)
    for b in range(2*n):
        nbr = idx^(1<<b)
        Q[idx,nbr] = pi[nbr]/(pi[idx]+pi[nbr])
    Q -= np.diag(Q.sum(axis=1))
    H = root[:,None]*Q/root[None,:]
    R = np.eye(size)[(idx>>n)+((idx%(1<<n))<<n)]
    assert np.max(abs(H-H.T))+np.max(abs(R@H-H@R))<1e-13
    eig,V = np.linalg.eigh(H)
    masks = left[:,None]==(2*np.arange(n+1)-n)
    masses = pi@masks
    W = root[:,None]*masks/np.sqrt(masses)
    for t in [0,0.1,1,5]:
        K = R@(V*np.exp(t*eig))@V.T
        short = W.T@K@W
        long = W.T@K@K@W
        diff = long-short@short
        residual = K@W-W@short
        assert np.max(abs(diff-residual.T@residual))<1e-12
        spectrum = np.linalg.eigvalsh(diff)
        assert spectrum[0]>-1e-12 and spectrum[-1]>1e-8
        print("alternating N",n,"time %g largest excess %.9f"%(t,spectrum[-1]))


if __name__=="__main__":
    for n in range(1,32):
        assert degree(n)==n-(n+1)%2
    print("Checked exact degrees N=1 through 31 with rational odds")
    for d in [1,3,5,7,9]:
        approx(d)
    for n in [2,3,4,5,6]:
        bridge(n)
    mirror()
