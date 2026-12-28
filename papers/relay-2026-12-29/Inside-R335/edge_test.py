"""R335. A flipped periodic lattice with uniformly controlled drawing geometry.

Run python -B edge_test.py with Python 3.11, NumPy and SciPy.
Graph, lifted areas, edge lengths, incidences, shells and cuts use integers.
The equilibrium and the printed comparison with the analytic bound use floats.
"""
import os
from fractions import Fraction
from math import pi
os.environ["OPENBLAS_NUM_THREADS"] = "1"
import numpy as np
from scipy.sparse import coo_matrix, csr_matrix
from scipy.sparse.csgraph import breadth_first_order
from scipy.sparse.linalg import splu


def mesh(L, n):
    """Split the flipped base faces into n^2 faces before quotienting by periods."""
    assert L >= 5 and n >= 1
    basic = []
    for i in range(L):
        for j in range(L):
            p, q = (i, j), (i+1, j)
            r, s = (i, j+1), (i+1, j+1)
            if (i, j) != (0, 0):
                basic.append((p, q, r))
            if (i, j) != (0, L-1):
                basic.append((s, r, q))
    # Replace edge [0,e] by [e-f,f]. Keep coherent orientations on the lift.
    basic.extend([((0,0), (1,-1), (0,1)), ((1,-1), (1,0), (0,1))])
    assert len(basic) == 2*L*L
    a, b, c = np.array(basic, dtype=np.int64).transpose(1,0,2)
    small = []
    for i in range(n):
        for j in range(n-i):
            small.append([(i,j), (i+1,j), (i,j+1)])
            if i+j+2 <= n:
                small.append([(i+1,j+1), (i,j+1), (i+1,j)])
    assert len(small) == n*n
    x, y = np.array(small, dtype=np.int64).transpose(2,0,1)
    lift = (n*a[:,None,None,:] + x[None,:,:,None]*(b-a)[:,None,None,:]
            + y[None,:,:,None]*(c-a)[:,None,None,:]).reshape(-1,3,2)
    # Twice the displayed coordinates. Each unit step has l1 norm 2 here.
    twice = lift @ np.array([[2,0],[1,1]], dtype=np.int64)
    step = np.roll(twice,-1,axis=1) - twice
    assert np.all(np.abs(step).sum(axis=2) == 2)
    det = step[:,0,0]*step[:,1,1] - step[:,0,1]*step[:,1,0]
    assert np.all(det == 2)  # Signed area = det/8 = 1/4.
    N = n*L
    t = (lift[:,:,0] % N)*N + lift[:,:,1] % N
    assert len(t) == 2*N*N
    assert len(np.unique(np.sort(t,axis=1),axis=0)) == len(t)
    return t


def graph(L,n,t):
    N = L*n
    size = N*N
    i, j = t.ravel(), np.roll(t,-1,axis=1).ravel()
    assert np.all(i != j)
    ij = np.sort(i*size+j)
    assert np.all(np.diff(ij) > 0)
    assert np.array_equal(ij, np.sort(j*size+i))  # unique reverse of every side
    assert size - len(ij)//2 + len(t) == 0
    g = csr_matrix((np.ones(len(i),dtype=np.int8),(i,j)),shape=(size,size))
    deg = np.diff(g.indptr)
    # Check the whole link, not just degree and incidence.
    nxt = np.empty(len(i),dtype=np.int64)
    nxt[np.searchsorted(ij, i*size+j)] = np.searchsorted(ij, j*size+i)
    assert np.array_equal(nxt[nxt], np.arange(len(i)))  # edge reversal
    k = np.roll(t,1,axis=1).ravel()
    # Directed arcs (i,j) -> (i,k) take one step around the link of i.
    rotation = np.empty_like(nxt)
    rotation[np.searchsorted(ij,i*size+j)] = np.searchsorted(ij,i*size+k)
    center = g.indptr[:-1].astype(np.int64)
    cursor = center.copy()
    for step in range(1,8):
        cursor = rotation[cursor]
        assert np.array_equal(cursor == center, deg == step)
    special = np.array([0, n*N, n, n*N+(N-n)])
    assert np.array_equal(np.sort(np.where(deg != 6)[0]), np.sort(special))
    assert list(deg[special]) == [5,5,7,7]
    lengths = []
    for u in special:
        order, parent = breadth_first_order(g, int(u), directed=False)
        assert len(order) == size
        dist = np.zeros(size, dtype=np.int64)
        for a in order[1:]:
            dist[a] = dist[parent[a]] + 1
        lengths.extend(dist[special[special != u]])
        assert np.all(dist[special[special != u]] >= n)
        # Every edge that leaves a ball goes from level r to level r+1.
        assert np.max(np.abs(dist[i]-dist[j])) == 1
        out = dist[i][dist[j] > dist[i]]
        r = np.arange(n)
        shells = np.bincount(dist)[:n]
        cuts = np.bincount(out)[:n]
        assert shells[0] == 1 and np.array_equal(shells[1:],deg[u]*r[1:])
        assert np.array_equal(cuts,deg[u]*(2*r+1))
    return min(lengths)


def evaluate(u,t):
    radii = np.exp(u)
    a = radii[t]
    rho = np.sqrt(a.prod(axis=1)/a.sum(axis=1))
    angle = 2*np.arctan(rho[:,None]/a)
    assert np.max(np.abs(angle.sum(axis=1)-pi)) < 1e-13
    K = 2*pi-np.bincount(t.ravel(),weights=angle.ravel())
    weights = rho[:,None]/(a+np.roll(a,-1,axis=1))
    return K,weights.ravel()


def solve(t):
    """R331 log-radius Newton iteration with a gauge-fixed sparse Laplacian."""
    i, j = t.ravel(), np.roll(t,-1,axis=1).ravel()
    rows, cols = np.r_[i,j,i,j], np.r_[i,j,j,i]
    u = np.zeros(int(t.max())+1)
    for step in range(32):
        K,c = evaluate(u,t)
        err = np.max(np.abs(K))
        if err < 1e-12:
            assert np.linalg.norm(K) < 1e-10
            return float(np.ptp(u)),float(err),step
        H = coo_matrix((np.r_[c,c,-c,-c], (rows,cols)),
                       shape=(len(u),len(u))).tocsc()
        # Each face contributes rho_f/(r_i+r_j) once per unoriented side.
        factor = splu(H[1:,1:],permc_spec='MMD_AT_PLUS_A')
        # Enforce the analytic zero-sum identity only for the Newton step.
        # Always test the original, unprojected angle residual above.
        rhs = K.mean()-K
        delta = np.r_[0.,factor.solve(rhs[1:])]
        delta -= delta.mean()
        for jstep in range(32):
            trial = u + (2.**(-jstep))*delta
            if np.linalg.norm(evaluate(trial,t)[0]) < np.linalg.norm(K):
                u = trial
                break
        else:
            raise AssertionError("Newton backtracking failed")
    raise AssertionError("Newton did not meet tolerance")


def main(L=5):
    print("Flipped torus L =",L)
    print("n  vertices  faces  min_dist  Newton  osc(log r)  analytic_lower  max_abs_K")
    for n in (1,2,4,8,16,32):
        t = mesh(L,n)
        distance = graph(L,n,t)
        osc,err,count = solve(t)
        odd = sum(Fraction(1,2*r+1) for r in range(n))
        lower = pi*float(odd)/30
        assert osc >= lower
        print(f"{n:2d} {(L*n)**2:8d} {len(t):6d} {distance:9d} {count:7d} "
              f"{osc:.9f} {lower:15.9f} {err:.3e}")
    print("Exact checks passed on the listed meshes. Each lifted edge has l1 length 1 and each face area 1/4.")
    print("All links are cycles. The degrees at 0, e, f, e-f are 5, 5, 7, 7. All others have degree 6.")
    print("Each defect of degree d has shell size d*r for 1 <= r < n and cut size d*(2*r+1) for 0 <= r < n.")
    print("Newton residuals and oscillations are floating-point checks. The lower bound is (pi/30) times the odd harmonic sum.")


if __name__ == "__main__":
    main()
