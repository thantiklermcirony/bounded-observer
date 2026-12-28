"""R349. Exact slot counts and independent finite matrix contact checks.

Python 3.11 with NumPy. Cases use full complex contact coefficients on
the permitted active rows. The last case holds the contact vector fixed.
"""
import os
for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[key] = "1"
from itertools import combinations, product
import numpy as np
if not __debug__:
    raise RuntimeError("Assertions required.")
TOL = 1.e-8
rng = np.random.default_rng(349026)

def adj(a):
    return a.conj().T

def rank(a):
    return np.linalg.matrix_rank(a, tol=TOL)

def haar(n):
    return np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]

def check(x,y):
    assert np.max(np.abs(np.subtract(x,y))) < TOL

def bound(m, caps):
    """Maximal multiplicity rank with one consecutive power list per seed."""
    m = sorted(m, reverse=True)
    return min(sum(m[k:]) + sum(min(k,h) for h in caps) for k in range(len(m)+1))

def exact(m,caps):
    # Enumerate all assignments with at most one row per (seed, eigenvalue).
    states = {tuple(0 for _ in m)}
    for h in caps:
        choices = [z for k in range(min(h,len(m))+1)
                   for z in combinations(range(len(m)),k)]
        states = {tuple(t+(j in z) for j,t in enumerate(row))
                  for row in states for z in choices if all(row[j]<m[j] for j in z)}
    return max(map(sum,states))

def slots(widths,j,T):
    # U moves sector i to i+1 modulo L. Count its visits to target j.
    L = len(widths)
    return [len(range((j-i)%L,T,L)) for i,w in enumerate(widths) for _ in range(w)]

def exact_tests():
    count = 0
    for h,k in product(range(1,4),range(4)):
        for m in product(range(1,4),repeat=h):
            for n in product(range(4),repeat=k):
                assert exact(m,n)==bound(m,n)
                count += 1
    print(count,"integer rank bounds checked against exhaustive slot assignments.")
    count = 0
    for h in range(1,5):
        for m in product(range(1,4),repeat=h):
            for L,b,T in product(range(1,6),range(1,5),range(1,12)):
                target = bound(m,slots([b]*L,0,T))
                assert target==min(b*T,sum(min(b*L,u) for u in m))
                assert (target==sum(m))==(b*T>=sum(m) and b*L>=max(m))
                count += 1
    print(count,"integer checks of the unrestricted depth and contact thresholds.")

def model(L,a,m,q,widths):
    """Construct a device. Each link contains an independent active unitary.
    In transported coordinates the last link carries all hidden phases.
    """
    c = sum(m)
    P = [haar(c) for _ in range(L)]
    W = np.diag(np.repeat(np.exp(2j*np.pi*np.arange(len(m))/len(m)),m))
    U = np.zeros((L*a*c,L*a*c),complex)
    v = np.zeros((L,a,c,q),complex)
    seeds = []
    for i in range(L):
        j = (i+1)%L
        B = P[j] @ (W if j==0 else np.eye(c)) @ adj(P[i])
        U[j*a*c:(j+1)*a*c,i*a*c:(i+1)*a*c] = np.kron(haar(a),B)
        for z in range(widths[i]):
            v[i,z//q,:,z%q] = rng.normal(size=c)+1j*rng.normal(size=c)
        seeds.append(adj(P[i])@v[i].transpose(1,0,2).reshape(c,-1))
    check(adj(U)@U,np.eye(L*a*c))
    S = np.hstack(seeds)
    # Exact criterion for particular vectors, evaluated independently of U.
    ultimate = sum(rank(x) for x in np.split(S,np.cumsum(m)[:-1],axis=0))
    return U,v.reshape(-1,q),ultimate

def oracle(U,v,L,a,T):
    c = len(U)//(L*a)
    powers = []
    x = v.copy()
    for _ in range(T):
        powers.append(x.reshape(L,a,c,-1).transpose(0,2,1,3).reshape(L,c,-1))
        x = U@x
    return [rank(Z) for Z in np.concatenate(powers,axis=-1)]

def numerical_tests():
    count, tests = 0,0
    for L,a,q in product((1,2,3),(1,2),(1,2)):
        for m in ((1,),(4,),(2,1),(1,1,1,1),(2,2,1),(4,1,1),(3,2,2)):
            for widths in ([a*q]*L, [a*q]+[0]*(L-1),
                           list(rng.integers(a*q+1,size=L))):
                U,v,last = model(L,a,m,q,widths)
                for T in sorted({1,2,3,L,L+1,L*len(m)}):
                    values = oracle(U,v,L,a,T)
                    want = [bound(m,slots(widths,j,T)) for j in range(L)]
                    assert values==want
                    tests += L
                assert values==[last]*L
                count += 1
    print(count,"complex devices,",tests,"direct sector and depth ranks.")

def generated_dimension(generators):
    """Independent algebra closure by left multiplication on orthonormal words."""
    n = len(generators[0])
    Q = np.zeros((n*n,n*n),complex)
    Q[:,0] = np.eye(n).ravel()/np.sqrt(n)
    head,size = 0,1
    while head<size and size<n*n:
        for g in generators:
            x = (g@Q[:,head].reshape(n,n)).ravel()
            Z = Q[:,:size]
            for _ in (0,1):
                x -= Z@(adj(Z)@x)
            if np.linalg.norm(x)>TOL:
                Q[:,size] = x/np.linalg.norm(x)
                size += 1
                if size==n*n:
                    break
        head += 1
    Z = Q[:,:size]
    check(adj(Z)@Z,np.eye(size))
    for g in generators:
        X = np.kron(g,np.eye(n))@Z
        check(X,Z@(adj(Z)@X))
    return size

def direct(U,V,a,c,T):
    """Generate actual matrix products from sector units and translated swaps."""
    N = len(U)
    d = N+1
    r = np.eye(d,dtype=complex)[:,-1]
    R = np.outer(r,r.conj())
    gens = [R]
    for i,s in enumerate(a):
        off = sum(x*y for x,y in zip(a[:i],c[:i]))
        block = slice(off,off+s*c[i])
        for E in np.eye(s*s).reshape(-1,s,s):
            Y = np.zeros_like(R)
            Y[block,block] = np.kron(E,np.eye(c[i]))
            gens.append(Y)
    tick = np.zeros_like(R)
    tick[:-1,:-1] = U
    tick[-1,-1] = np.exp(0.27j)
    for w in V.T:
        v = np.r_[w/np.linalg.norm(w),0]
        swap = np.eye(d)-np.outer(v-r,(v-r).conj())
        check(adj(swap)@swap,np.eye(d))
        for _ in range(T):
            gens.append(swap)
            swap = tick@swap@adj(tick)
    return generated_dimension(gens)

def examples():
    # Two cycles, one common contact. Project onto each sector separately.
    A,v,_ = model(2,1,(2,),1,[1,1])
    B,w,_ = model(1,2,(2,),1,[2])
    U = np.zeros((8,8),complex)
    U[:4,:4],U[4:,4:] = A,B
    assert direct(U,np.vstack((v,w)),[1,1,2],[2,2,2],2)==81
    print("One contact, two cycles, joint algebra dimension 81 of 81.")
    # One fixed vector. Three sectors see e0,e1,e2 respectively.
    P = [np.roll(np.eye(3),i,axis=0) for i in range(3)]
    v = np.eye(3).reshape(-1,1)
    def tick(gauge,angles):
        U = np.zeros((9,9),complex)
        for i in range(3):
            j = (i+1)%3
            W = np.diag(np.exp(1j*np.array(angles))) if j==0 else np.eye(3)
            U[j*3:j*3+3,i*3:i*3+3] = gauge[j]@W@adj(gauge[i])
        return U
    A = tick([np.eye(3)]*3,[0,.3,.8])
    B = tick(P,[0,.3,.8])
    C = tick(P,[0,.4,1.1])
    check(np.sort(np.angle(np.linalg.eigvals(A))),np.sort(np.angle(np.linalg.eigvals(B))))
    for T in (1,2,3,4,9):
        for U,k in ((A,min(3,T)),(B,1),(C,1)):
            assert oracle(U,v,3,1,T)==[k]*3
    for t in range(20):
        check(np.linalg.matrix_power(B,t)@v,np.linalg.matrix_power(C,t)@v)
    assert abs(np.trace(B@B@B)-np.trace(C@C@C))>.01
    assert direct(A,v,[1]*3,[3]*3,3)==100
    assert direct(B,v,[1]*3,[3]*3,9)==19
    assert direct(C,v,[1]*3,[3]*3,9)==19
    print("Same contact, same cycle spectrum, full dimension 100 versus 19.")
    print("Changed dark phases leave all tested translates fixed and change tr(U^3).")
    # Change the access arrangement. Every sector now has full row rank.
    assert direct(B,np.vstack([np.eye(3)]*3),[1]*3,[3]*3,1)==100
    print("Three fixed contacts per device recover dimension 100 at offset zero.")

if __name__=="__main__":
    print("Seed 349026. Absolute numerical tolerance 1e-8. No measurement noise.")
    exact_tests()
    numerical_tests()
    examples()
