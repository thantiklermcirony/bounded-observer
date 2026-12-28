"""R336. One Gaussian ranking field on the R335 flipped meshes.

Run python -B gaussian.py with Python 3.11, NumPy and SciPy, assertions on.
Mesh construction and sparse Newton proposal adapted from R335 edge_test.py.
The acceptance inequalities in certify() use exact integers.
"""
import os
from math import isqrt, pi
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
        if err < 1e-13:
            assert np.linalg.norm(K) < 1e-10
            return u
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


def certify(faces, radii):
    """Exact sign, argument, curvature, Hessian and neighbouring-ratio bounds."""
    assert __debug__
    R = [int(x) for x in radii]
    N = len(R)
    assert N >= 3 and min(R) > 0 and len(faces) == 2*N
    re, im, degree = [1]*N, [0]*N, [0]*N
    directed = set()
    for f in faces:
        i,j,k = map(int, f)
        assert 0 <= min(i,j,k) and max(i,j,k) < N and len({i,j,k}) == 3
        a,b,c = R[i],R[j],R[k]
        num,den = a*b*c,a+b+c
        rho = isqrt(num//den)
        assert rho*rho*den <= num < (rho+1)**2*den
        for x,y in ((i,j),(j,k),(k,i)):
            assert (x,y) not in directed
            directed.add((x,y))
            # Each incident face contributes strictly less than pi/4 in half-angle.
            assert rho < R[x]
            # Face conductance lower bound 1/8. Pair of faces gives 1/4.
            assert 8*rho >= R[x]+R[y]
            # Ratio at proposal < 5/3. At equilibrium this will be < 2.
            assert 3*R[x] < 5*R[y]
            degree[x] += 1
            re[x],im[x] = re[x]*R[x]-im[x]*rho, re[x]*rho+im[x]*R[x]
    assert all((j,i) in directed for i,j in directed)
    assert all(d in (5,6,7) for d in degree)
    gi,gj = zip(*directed)
    g = csr_matrix((np.ones(len(gi),dtype=np.int8),(gi,gj)),shape=(N,N))
    assert len(breadth_first_order(g, 0, directed=False, return_predecessors=False)) == N
    for x in range(N):
        # 2*(|Im/Re| + degree/R) < 10^-13. No trigonometric evaluation.
        pos = -re[x]
        assert pos > 0
        assert 2*10**13*(abs(im[x])*R[x] + degree[x]*pos) < pos*R[x]
    # sqrt(N) * 10^-13 < 9 / (400 * (N-1)^2)
    assert N*(400*(N-1)**2)**2 < (9*10**13)**2


def sample_scores(t, radii, rng):
    """Draw one joint vertex list for the positive-edge construction."""
    r = np.asarray(radii, dtype=float)
    x, y = t.ravel(), np.roll(t,-1,axis=1).ravel()
    i,j = x[x<y], y[x<y]   # each unoriented edge once on an oriented closed mesh
    h = (r[i]-r[j])**2/(4*r[i]*r[j])
    row = np.bincount(i,h,minlength=len(r)) + np.bincount(j,h,minlength=len(r))
    if not np.all(row < 1):
        raise ValueError("Positive-edge sufficient condition failed")
    z = np.sqrt(h)*rng.standard_normal(len(i))
    raw = np.sqrt(1-row)*rng.standard_normal(len(r))
    raw += np.bincount(i,z,minlength=len(r)) + np.bincount(j,z,minlength=len(r))
    return np.sqrt(2)*r*raw


def report(n):
    t = mesh(5,n)
    u = solve(t)
    # Rounding or a different proposal algorithm cannot invalidate the
    # integer checks. Those take the produced integers themselves as input.
    R = [round(float(x)*10**16) for x in np.exp(u)]
    certify(t, R)
    trial = sample_scores(t, np.exp(u), np.random.default_rng(336+n))
    assert len(np.unique(trial)) == len(u)  # illustrative floating-point draw
    i, j = t.ravel(), np.roll(t,-1,axis=1).ravel()
    h = np.sinh((u[i]-u[j])/2)**2
    max_row = np.max(np.bincount(i, weights=h))
    edge_ratio = np.exp(np.max(u[i]-u[j]))
    print(f'{n:2d} {len(u):7d} {np.ptp(u):13.8f} {edge_ratio:14.8f} {max_row:14.8f}  passed')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run with assertions enabled.')
    print('Flipped torus L=5. Numerical estimates and integer acceptance tests')
    print(' n   sites   log range   max edge ratio   max row sum   certificate')
    for level in (1,2,4,8,16,32):
        report(level)
    print('All integer tests passed at the proposed radii, including |K_i| < 1e-13.')
    print('By the ball estimate in Gaussian.md the exact flat solution has')
    print('all neighbouring ratios below 2 and Gaussian correlation row sums below 7/8.')
