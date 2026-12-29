"""Static Clifford networks. Exact finite matrices evaluated in floating point."""
import os
for var in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS"):
    os.environ[var] = "1"

from itertools import product, combinations, permutations
from math import sqrt, pi, cos, sin
import numpy as np
from scipy.linalg import block_diag

I = np.eye(2)
X = np.array([[0.,1.],[1.,0.]])
Y = np.array([[0.,-1j],[1j,0.]])
Z = np.diag([1.,-1.])
tol = 2.e-9
omega = 2*sqrt(2)
tau = pi/omega
rng = np.random.default_rng(39728)


def adj(a):
    return a.conj().T


def near(a,b):
    assert np.max(abs(a-b)) < tol


def clifford(d):
    # Jordan-Wigner strings Z ... Z X or Z ... Z Y. Append all Z in odd rank.
    m = d//2
    mats = []
    for j in range(m):
        for P in (X,Y):
            w = np.array([[1.]])
            for h in range(m):
                w = np.kron(w,Z if h<j else P if h==j else I)
            mats.append(w)
    if d%2:
        w = np.array([[1.]])
        for _ in range(m):
            w = np.kron(w,Z)
        mats.append(w)
    return np.array(mats)


def gram(G):
    vals,V = np.linalg.eigh(G)
    assert vals[0]>-tol
    keep = vals>1.e-12
    U = V[:,keep]*np.sqrt(vals[keep])
    near(U @ U.T,G)
    return U


def realize(A):
    n = len(A)
    U,V = gram((np.eye(n)+A)/2),gram((np.eye(n)-A)/2)
    r,s = U.shape[1],V.shape[1]
    c,g = clifford(r+2*s),clifford(n)
    lift = lambda C,i: np.kron(C,g[i])
    left = np.einsum("ij,jkl->ikl",U,c[:r])
    right = np.einsum("ij,jkl->ikl",V,c[r:r+s])
    up = np.einsum("ij,jkl->ikl",V,c[r+s:])
    H = .5j*omega*sum(c[r+j] @ c[r+s+j] for j in range(s))
    H = np.kron(H,np.eye(len(g[0])))
    def questions(t):
        C = left+cos(omega*t)*right+sin(omega*t)*up
        return [lift(C[i],i) for i in range(n)]
    return H,questions,r,s


def minors(K):
    # Entry S is det(K_SS), including the empty event with probability one.
    n = len(K)
    values = np.ones(1<<n)
    for m in range(1,1<<n):
        S = [i for i in range(n) if m & (1<<i)]
        values[m] = np.linalg.det(K[np.ix_(S,S)])
    return values


def exact_sets(inclusion,n):
    mass = inclusion.copy()
    for i in range(n):
        for m in range(1<<n):
            if not (m & (1<<i)):
                mass[m] -= mass[m | (1<<i)]
    assert np.min(mass)>-tol and abs(mass.sum()-1.)<tol
    return mass


def conserved_edges(A,H,Q,mid):
    n = len(Q)
    eye = np.eye(len(H))
    edge = {(i,j):(mid[i]@Q[j]-Q[j]@mid[i])/2
            for i,j in permutations(range(n),2)}
    for (i,j),R in edge.items():
        near(R,-edge[j,i])
        near(R @ R,-A[i,j]**2*eye)
        near(R @ H,H @ R)
        for k,q in enumerate(Q):
            near(R @ q,(-1 if k in (i,j) else 1)*(q @ R))
    for length in range(3,n+1):
        for path in permutations(range(n),length):
            if path[0]!=min(path) or path[1]>path[-1]:
                continue
            factor,word = 1.,eye
            for i,j in zip(path,path[1:]+path[:1]):
                factor *= A[i,j]
                word = word @ edge[i,j]
            near(word,factor*eye)


def run(name,A):
    n = len(A)
    H,questions,r,s = realize(A)
    Q = questions(0.)
    conserved_edges(A,H,Q,questions(tau))
    d = len(H)
    eye = np.eye(d)
    near(H,adj(H))
    B = [(H-q @ H @ q)/2 for q in Q]
    for i in range(n):
        near(Q[i]@Q[i],eye)
        near(B[i]@B[i],eye)
        for j in range(n):
            if i==j:
                continue
            near(Q[i]@Q[j],Q[j]@Q[i])
            near(B[i]@Q[j],Q[j]@B[i])
            comm = B[i]@B[j]-B[j]@B[i]
            near(adj(comm)@comm/4,A[i,j]**2*eye)

    # Diagonalize the question word once. Label + by 1, - by 0.
    labels,R = np.linalg.eigh(sum((1<<i)*q for i,q in enumerate(Q)))
    ids = np.rint((labels+(1<<n)-1)/2).astype(int)
    signs = np.array([2*((ids>>i)&1)-1 for i in range(n)])
    for i in range(n):
        near(adj(R)@Q[i]@R,np.diag(signs[i]))
    groups = [np.flatnonzero(ids==m) for m in range(1<<n)]
    assert all(len(g)>0 for g in groups)
    flips = ids[:,None]^ids[None,:]
    energies,S = np.linalg.eigh(H)
    # A random coherent state in this basis, including off-diagonal blocks.
    psi = rng.normal(size=d)+1j*rng.normal(size=d)
    psi /= np.linalg.norm(psi)
    frames = []
    for t in (0.,tau/3,tau/2,tau,.714,1.834,-.48):
        U = (S*np.exp(-1j*t*energies)) @ adj(S)
        for q,y in zip(Q,questions(t)):
            near(adj(U)@q@U,y)
        U = adj(R)@U@R
        K = sin(sqrt(2)*t)**2*(np.eye(n)-A)/2
        inclusion = minors(K)
        mass = exact_sets(inclusion,n)
        frames.append(mass)

        # For every first outcome x and terminal outcome y verify the full
        # conditional effect on the x subspace. This covers arbitrary states.
        hist = np.zeros_like(mass)
        for x,g in enumerate(groups):
            for y,h in enumerate(groups):
                branch = U[np.ix_(h,g)]
                near(adj(branch)@branch,mass[x^y]*np.eye(len(g)))
                hist[x^y] += np.linalg.norm(branch @ psi[g])**2
        near(hist,mass)
        m = np.arange(1<<n)
        for subset in m:
            near(hist[(m & subset)==subset].sum(),inclusion[subset])

        # Check pair-only measurements too. Masking selects the transitions
        # between opposite answer sectors, keeping all other coherences.
        for i,j in combinations(range(n),2):
            mask = (1<<i)|(1<<j)
            opp = U*((flips & mask)==mask)
            near(adj(opp)@opp,inclusion[mask]*eye)
        if t==tau:
            U2 = U@U
            for i,j in product(range(n),repeat=2):
                diff = (flips & (1<<i))!=0
                mid = (U*signs[j])@U
                phase = mid*diff
                read = [(.5*(U2+s0*mid))*diff for s0 in [1,-1]]
                target = 1. if i==j else A[i,j]**2
                near(adj(phase)@phase,target*eye)
                near(sum(adj(b)@b for b in read),.5*target*eye)
            all_flip = hist[-1]
            parity = sum((-1)**int(mask).bit_count()*hist[mask] for mask in m)
            near(parity,np.linalg.det(A))

    for i,j in combinations(range(n),2):
        mask = (1<<i)|(1<<j)
        h = [a[(m & mask)==mask].sum() for a in frames]
        near(4*h[1],h[2])
        near(4*h[3],1.-A[i,j]**2)
    print(f"{name:17s} {n} {r} {s} {d:3d} {np.linalg.norm(A,2):.7f} "
          f"{all_flip:.8f} {0. if abs(parity)<tol else parity:.8f}")
    return all_flip


def mixed_triangles():
    # Coherent initial superposition across the two triangle signs, equal
    # block weights. Sum histories, retaining the post-read state each time.
    setups = [realize(cycle([.5,.5,w])) for w in [.5,-.5]]
    angles = []
    psi = []
    for H,_,_,_ in setups:
        e,u = np.linalg.eigh(H)
        angles.append((u*np.exp(-1j*tau*e))@adj(u))
        v = rng.normal(size=len(H))+1j*rng.normal(size=len(H))
        psi.append(v/(sqrt(2)*np.linalg.norm(v)))
    v = np.concatenate(psi)
    U = block_diag(*angles)
    eye = np.eye(len(v))
    Q = [block_diag(*[q(0.)[i] for _,q,_,_ in setups]) for i in range(3)]
    projectors = [np.linalg.multi_dot([(eye+s*q)/2 for s,q in zip(signs,Q)])
                  for signs in product([-1,1],repeat=3)]
    one,two = 0.,0.
    for i,P in enumerate(projectors):
        after = projectors[7-i] @ U @ P @ v
        one += np.linalg.norm(after)**2
        two += np.linalg.norm(P @ U @ after)**2
    near(np.array([one,two]),np.array([1/32,1/512]))
    print(f"Equal hidden triangle weights: all flip once {one:.10f}, twice {two:.10f}, product {one*one:.10f}")


def cycle(values):
    n = len(values)
    A = np.zeros((n,n))
    for i,v in enumerate(values):
        A[i,(i+1)%n] = A[(i+1)%n,i] = v
    return A


def signing_test(n,p):
    rows = []
    for signs in product([1,-1],repeat=n):
        A = cycle(np.array(signs)*sqrt(p))
        K = (np.eye(n)-A)/2
        norm = np.linalg.norm(A,2)
        rows.append((np.prod(signs),norm,np.linalg.det(K),np.linalg.det(np.eye(n)-K)))
    for sign in [1,-1]:
        matches = [r for r in rows if r[0]==sign]
        _,norm,all_flip,no_flip = matches[0]
        near(np.array(matches),np.array(matches[0]))
        label = "allowed" if norm<=1+tol else "excluded"
        if abs(all_flip)<tol:
            all_flip = 0.
        if abs(no_flip)<tol:
            no_flip = 0.
        print(f"{n} {p:.6f} {sign:+d} {len(matches):2d} {norm:.7f} {all_flip:+.7f} {no_flip:+.7f} {label}")
    return sum(r[1]<=1+tol for r in rows)


if __name__=="__main__":
    print("Cycle: n p sign-product count norm all-flip no-flip contraction-test")
    assert signing_test(3,1/3)==0
    assert signing_test(3,.25)==8
    assert signing_test(4,.5)==8
    print("Network n rankU rankV dimension norm all-flip(tau) parity(tau)")
    near(run("triangle +",cycle([.5,.5,.5])),0.)
    near(run("triangle -",cycle([.5,.5,-.5])),1/16)
    near(run("square +",cycle([.5]*4)),0.)
    near(run("square -",cycle([.5,.5,.5,-.5])),1/64)
    run("square saturated",cycle(np.array([1.,1.,1.,-1.])/sqrt(2)))
    # Both p and sqrt(p) violate a triangle inequality if read as distances.
    values = np.array([.75,.40,.15])
    assert values[0]>values[1:].sum() and values[0]**2>sum(values[1:]**2)
    run("nonmetric",cycle(values))
    dense = np.array([[0,3,-2,1],[3,0,1,4],[-2,1,0,-1],[1,4,-1,0]],float)
    run("dense signed",dense/np.linalg.norm(dense,2))
    mixed_triangles()
    print("Passed all subset effects, conditional on every first answer, at seven delays.")
    print("Passed conserved edge, sign parity and cycle product identities.")
    print("Passed both orders of all pair checks, including phase, middle read and double flips.")
