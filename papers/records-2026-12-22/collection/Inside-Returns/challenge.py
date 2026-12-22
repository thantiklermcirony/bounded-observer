"""Challenge.md. Python 3.10+ and NumPy. No fitting or random draws."""
from itertools import combinations
from math import sqrt
import numpy as np


def check(x, y):
    np.testing.assert_allclose(x, y, atol=2e-11, rtol=0)


def action(k, x, z, label):
    # Base permutation with bath word z=0,1,2,3. Label selects edge and coin.
    edge, coin = divmod(label, 2)
    pair = (x >> edge) & 3
    if z in (0, 3):
        if pair in (0, 3):
            return x ^ ((pair ^ z) << edge), pair
        if coin:
            return x ^ (3 << edge), z
    return x, z


def gate(k):
    c = 2*(k-1)
    U = np.zeros((4*c*2**k,)*2, complex)
    for x in range(2**k):
        for z in range(4):
            for label in range(c):
                y,t = action(k,x,z,label)
                U[(4*y+t)*c+label,(4*x+z)*c+label] = 1
    return U


def change_pair(M, x, y, value):
    M[x,y] += value
    M[y,x] += np.conj(value)


def square(M, sites, w):
    for i,p in enumerate(sites):
        left, right = sites[i-1], sites[(i+1)%4]
        change_pair(M[p], left, right, w[i])
        z = (w[(i+1)%4]-w[i])/2
        change_pair(M[p], p, right, z)
        change_pair(M[right], p, right, -z)


def reflection(M, psi, c):
    """Make a quiet involution with system effects M and fresh uniform label."""
    d = len(psi)
    unit = np.ones(c)/sqrt(c)
    # Complete the first column to a real orthonormal basis of the label.
    Q,_ = np.linalg.qr(np.column_stack([unit,np.eye(c)[:,1:]]))
    J = np.kron(np.eye(d),unit[:,None])
    V = np.zeros(J.shape,complex)
    check(sum(M),np.eye(d))
    for i,E in enumerate(M):
        check(E,E.conj().T)
        check(psi@E@psi, psi[i]**2)
        h = psi@E/psi[i]
        vals, vecs = np.linalg.eigh(E-np.outer(h.conj(),h))
        assert vals.min() > -1e-12
        pos = vals > 1e-12
        assert pos.sum() < c
        B = np.sqrt(vals[pos])[:,None]*vecs[:,pos].conj().T
        block = np.outer(unit,h) + Q[:,1:1+len(B)]@B
        V[i*c:(i+1)*c] = block
        check(block.conj().T@block,E)
    check(V@psi,J@psi)
    check(V.conj().T@V,np.eye(d))
    check(J.T@V,V.conj().T@J)
    left, singular, _ = np.linalg.svd(J-V,full_matrices=False)
    basis = left[:,singular>1e-10]
    U = np.eye(len(J))-2*basis@basis.conj().T
    check(U@J,V)
    return U


def adversary(k):
    # Only change total occupation two, target parity even.
    U = gate(k)
    c = 2*(k-1)
    xs = [x for x in range(2**k) if x.bit_count() in (0,2)]
    sectors = [(x,3 if x==0 else 0) for x in xs]
    rows = [(4*x+z)*c+h for x,z in sectors for h in range(c)]
    d = len(xs)
    M = np.zeros((d,d,d),complex)
    for idx,(x,z) in enumerate(sectors):
        for label in range(c):
            dst = sectors.index(action(k,x,z,label))
            M[dst,idx,idx] += 1/c
    sites = [0,6,5,3] if k==3 else [5,9,10,6]
    w = [0.25j]*4 if k==3 else [0.125,0.125,-0.125,-0.125]
    square(M,[xs.index(x) for x in sites],w)
    U[np.ix_(rows,rows)] = reflection(M,np.ones(d)/sqrt(d),c)
    if k==4:
        check(U.imag,0)
    return U,sites


def project(U,k,v):
    a,b = (1+v)/2,(1-v)/2
    c = 2*(k-1)
    bath = np.kron(np.array([a,sqrt(a*b),sqrt(a*b),b]),np.ones(c)/sqrt(c))
    J = np.kron(np.eye(2**k),bath[:,None])
    psi = np.array([sqrt(a**(k-x.bit_count())*b**x.bit_count()) for x in range(2**k)])
    V = U@J
    H = J.T@V
    check(V@psi,J@psi)
    E = np.array([block.conj().T@block for block in V.reshape(2**k,-1,2**k)])
    check(H, np.array([psi@M/psi[i] for i,M in enumerate(E)]))
    return H,E,psi


def probabilities(E,x):
    return np.array([np.vdot(x,M@x).real for M in E])


def mode_test(H,E,psi,x):
    # Four site histograms determine the vector D H x.
    check(psi@x,0)
    g = []
    for z in (1,1j):
        diff = sum(sign*probabilities(E,(psi+sign*z*x)/sqrt(2)) for sign in [1,-1])
        g.append(diff/2)
    check(g[0]-1j*g[1],psi*(H@x))


def cube_test(k,E,K):
    # Index each conserved parity sector by the k-1 independent adjacent flips.
    m = k-1
    residual = 0.
    for sector in (0,1):
        words = []
        for x in range(2**m):
            word = sector
            for j in range(m):
                if x & (1<<j):
                    word ^= 3<<j
            words.append(word)
        for j,l in combinations(range(m),2):
            mask = (1<<j)|(1<<l)
            for side in [0,1]:
                chosen = [x for x in range(2**m) if (x & mask).bit_count()%2==side]
                for phase in (1,1j):
                    w = np.zeros(2**k,complex)
                    for x in chosen:
                        w[words[x]] = phase**((x>>j)&1)/sqrt(len(chosen))
                    diff = probabilities(E,w)-K@abs(w)**2
                    for x,y in enumerate(words):
                        if x in chosen:
                            continue
                        left,right = words[x^(1<<j)],words[x^(1<<l)]
                        term = 2*np.real(w[left].conjugate()*E[y,left,right]*w[right])
                        check(diff[y],term)
                        residual = max(residual,abs(diff[y]))
    return residual


def run(k):
    U,sites = adversary(k)
    base = gate(k)
    c = 2*(k-1)
    energy = np.repeat([x.bit_count()+z.bit_count() for x in range(2**k)
                        for z in range(4)],c)
    check(U,U.conj().T)
    check(U@U,np.eye(len(U)))
    check((energy[:,None]-energy[None,:])*U,0)
    for v in (0.,0.3,0.8,12/13,24/25):
        H0,E0,psi = project(base,k,v)
        H,E,_ = project(U,k,v)
        K = E0.diagonal(axis1=1,axis2=2).real
        check(E0,np.array([np.diag(row) for row in K]))
        check(E.diagonal(axis1=1,axis2=2),K)
        check(H0,K*psi[None,:]/psi[:,None])
        if k==3:
            check(E.real,E0)
        unit = np.eye(2**k)
        probe = (unit[sites[1]]+(1j if k==3 else 1)*unit[sites[3]])/sqrt(2)
        at = sites[2]
        actual = probabilities(E,probe)[at]
        ideal = probabilities(E0,probe)[at]
        a,b = (1+v)/2,(1-v)/2
        check(ideal,(a*a+b*b)/c)
        check(actual,ideal-a*a/(4 if k==3 else 8))
        mode = (unit[sites[1]]-unit[sites[3]])/sqrt(2)
        mode_test(H,E,psi,mode)
        if v == 24/25:
            print(f"k={k} full dimension {len(U)}, v={v:.2f}")
            print(f"  P({at:0{k}b}) standard={ideal:.9f} alternative={actual:.9f}")
            print(f"  return block norm difference {np.linalg.norm(H-H0,2):.9f}")
            even = [x for x in range(2**k) if x.bit_count()%2==0]
            for tag,M in (("standard",H0),("alternative",H)):
                eig = np.linalg.eigvalsh(M[np.ix_(even,even)])
                print(f"  {tag} even spectrum " + " ".join(f"{x:.8f}" for x in eig))
            check(cube_test(k,E0,K),0)
            err = cube_test(k,E,K)
            assert err>0.01
            print(f"  largest parallel-probe probability discrepancy {err:.9f}")


if __name__ == "__main__":
    for k in (3,4):
        run(k)
    print("All checks passed for v=0, 0.3, 0.8, 12/13 and 24/25.")
