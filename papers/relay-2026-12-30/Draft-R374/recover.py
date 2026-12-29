"""Check the fourth-order single-link identity by direct matrix powers."""
from itertools import combinations
import numpy as np
from numpy.linalg import norm
rng = np.random.default_rng(7374)


def check(n,d):
    cfg = [(i,) for i in range(n)]
    pairs = list(combinations(range(n),2))
    def rand():
        return (rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))/5
    def herm():
        z = rand()
        return z+z.conj().T
    a0 = herm()
    one = np.array([herm() for i in range(n)])
    b = {p:herm() for p in pairs}
    h = {p:rand() for p in pairs}
    def hop(i,l):
        return h[i,l] if i<l else h[l,i].conj().T
    w0 = rand()
    s = w0@w0.conj().T+.08*np.eye(d)
    s = s/np.trace(s)
    def dot(r,t):
        return np.trace(s@r.conj().T@t).real
    def block(i,j):
        if i==j:
            return a0+sum(one[x] for x in i)+sum(b[p] for p in combinations(i,2))
        x,y = set(i)-set(j),set(j)-set(i)
        if len(x)==1:
            return hop(x.pop(),y.pop())
        return np.zeros((d,d))
    def op(L):
        return np.block([[block(i,j) for j in L] for i in L])
    L,R = op(cfg),op(pairs)
    def entry(M,i,j):
        return M[i*d:(i+1)*d,j*d:(j+1)*d]
    u = one-one.mean(axis=0)
    avg = np.mean(list(b.values()),axis=0)
    v = np.array([(sum(b[p]-avg for p in pairs if i in p))/(n-2) for i in range(n)])
    w = {p:b[p]-avg-v[p[0]]-v[p[1]] for p in pairs}
    D = np.zeros((n,n))
    g = .73
    for j in range(n):
        J = np.array([[int(j in p and i in p and j!=i) for i in range(n)] for p in pairs])
        E = g*np.kron(J,np.eye(d))
        T = np.block([[L,E.conj().T],[E,R]])
        T2 = T@T
        T3 = T2@T
        for i in range(n):
            if i==j:
                continue
            a = pairs.index(tuple(sorted((i,j))))
            # Fourth coefficient of the measured transfer probability.
            M,N = entry(T2,n+a,i),entry(T3,n+a,i)
            c = dot(M,M)/4-dot(entry(T,n+a,i),N)/3
            def power(H,x,y):
                F = entry(H,x,y)
                return dot(F,F)
            l = sum(power(L,x,i) for x in range(n) if x!=i)
            r = sum(power(R,x,a) for x in range(len(pairs)) if x!=a)
            D[i,j] = -12*c/g**2-4*(g**2+l+r+l-power(L,j,i))
            A = entry(L,i,i)-entry(R,a,a)
            assert abs(D[i,j]-dot(A,A))<1e-10
    S = np.zeros_like(D)
    for i,j in pairs:
        S[i,j] = (D[i,j]-D[j,i]-dot(u[i],u[i])+dot(u[j],u[j]))/2
        S[i,j] -= dot(u[j]-u[i],u[i]+u[j]+w[i,j])
        S[j,i] = -S[i,j]
    P = np.eye(n)-np.ones((n,n))/n
    C = np.array([[dot(x,y) for y in v] for x in u])
    assert norm(P@S@P-(C.T-C)) < 1e-10
    # Circulations on triangles through a single reference give the same answer.
    Z = S+S[:,:1]*(-1)+S[:1,:]*(-1)
    assert norm(P@Z@P-(C.T-C)) < 1e-10


count = 0
for n in (5,6,7,8):
    for _ in range(12):
        check(n,3)
        count += n*(n-1)
    print("n =",n,"12 complex nontracial examples passed.")
assert count==1776
print("48 cases, 1776 directed edge distances. Double centring and triangle recovery passed.")
