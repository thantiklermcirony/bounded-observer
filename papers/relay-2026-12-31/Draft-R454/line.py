"""R454. Compare direct spin histories and exterior determinants on [0,1].

Run with Python 3.11, NumPy and SciPy. No sampling or fitted parameters.
The tested amplitude is the highest number component, before normalization.
"""
import os
for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[key] = "1"

from itertools import combinations
from math import prod

import numpy as np
from numpy.linalg import norm
from scipy.linalg import hessenberg
from scipy.sparse import coo_matrix, diags
from scipy.sparse.linalg import expm_multiply

d = 2
# Two independent, nonorthogonal emissions. The reverse actions also
# create lower sectors, and S on the occupied port is not diagonal.
jump = {
    "A": np.array([[0, np.sqrt(.17), 0], [np.sqrt(.275), 0, 0],
                   [1j * np.sqrt(.275), 0, 0]]),
    "B": np.array([[0, 1j * np.sqrt(.145), np.sqrt(.145)],
                   [np.sqrt(.175), 0, 0], [np.sqrt(.175), 0, 0]]),
}
S = sum(J.conj().T @ J for J in jump.values())
R = S[0, 0].real
z = {a: norm(J[1:, 0]) for a, J in jump.items()}
y = {a: J[1:, 0] / z[a] for a, J in jump.items()}
assert np.allclose(S[:, 0], [.9, 0, 0]) and np.linalg.eigvalsh(S)[-1] <= R + 1e-13
assert 0.6 < abs(np.vdot(y["A"], y["B"])) < 0.8


def chain(M):
    # Orthogonal reduction preserving the chosen first spectral row.
    q = 2*M - 1
    p = np.convolve(np.ones(M)/M, np.ones(M)/M)
    v = np.sqrt(p)
    v[0] -= 1
    U = np.eye(q) - 2*np.outer(v, v)/(v @ v)
    w = 2*np.pi*np.arange(q)
    H = hessenberg((U*w) @ U.T)
    T = np.diag(np.diag(H, -1), -1)
    h = T + T.T + np.diag(np.diag(H))
    e, V = np.linalg.eigh(h)
    assert norm(e-w) + norm(V[0]**2-p) < 1e-11
    return h, lambda t: V @ (V[0] * np.exp(-1j*e*t))


def cell(state):
    if state and state[0] < d:
        return state[0]+1, state[1:]
    return 0, state


def operators(h, states):
    # Direct occupation matrices. A hop picks up the sign of the
    # occupied intervening bits. Missing final states are projected out.
    index = {s: i for i, s in enumerate(states)}
    modes = d * len(h)
    def matrix(transitions):
        row, col, data = zip(*((index[t], j, c) for j, s in enumerate(states)
                               for t, c in transitions(s) if t in index))
        return coo_matrix((data, (row, col)), shape=(len(states),)*2).tocsr()

    def moves(s):
        yield s, sum(h[k//d, k//d] for k in s)
        for k in s:
            for l in (k-d, k+d):
                if 0 <= l < modes and l not in s:
                    sign = (-1)**sum(min(k,l) < b < max(k,l) for b in s)
                    t = tuple(sorted((set(s) - {k}) | {l}))
                    yield t, sign*h[l//d, k//d]

    def port(J):
        def act(s):
            b, rest = cell(s)
            for c, x in enumerate(J[:, b]):
                if x:
                    yield ((c-1,) if c else ()) + rest, x
        return matrix(act)

    G = matrix(moves)
    assert (G-G.T).nnz == 0
    return G, port


def check_reserve():
    # Independent tensor construction with explicit reserve on the first
    # bond. Test the entire invariant sector, including its upper boundary.
    h, _ = chain(2)
    J = 2
    bits = d*(len(h)-1)
    rest = 2**bits
    I = np.eye((1+d)*(1+J)*rest)
    low = np.array([[0.,1.],[0.,0.]])
    parity = np.diag([1.,-1.])
    shift = np.kron(np.eye(1+d), np.kron(np.diag(np.ones(J),1), np.eye(rest)))
    lift = lambda A: np.kron(A, np.eye((J+1)*rest))
    c = [lift(np.eye(1+d)[[0]].T @ np.eye(1+d)[[b+1]]) for b in range(d)]
    for k in range(bits):
        a = np.kron(np.diag([1.,-1.,-1.]), np.eye(1+J))
        for l in range(bits):
            a = np.kron(a, parity if l<k else low if l==k else np.eye(2))
        c.append(a)
    H = sum(h[i//d,i//d]*(a.T @ a) for i,a in enumerate(c))
    for i in range(bits):
        bond = h[i//d+1,i//d]*(c[i+d].T @ c[i])
        if i < d:
            bond = bond @ shift
        H += bond + bond.T
    Q = I.copy()
    Q[J*rest:(J+1)*rest, J*rest:(J+1)*rest] = 0
    states = [s for n in range(J+2) for s in combinations(range(bits+d), n)
              if sum(b<d for b in s)<=1 and len(cell(s)[1])<=J]
    E = np.zeros((len(H),len(states)))
    for j,s in enumerate(states):
        b, away = cell(s)
        word = sum(1 << (bits-1-(k-d)) for k in away)
        E[(b*(J+1)+J-len(away))*rest+word,j] = 1
    G, port = operators(h, states)
    assert norm(E.T @ E - np.eye(len(states))) == 0
    assert norm(H @ E - E @ G) < 1e-12
    assert norm(Q @ E - E*(np.arange(len(states))!=0)) == 0
    for op in (*jump.values(), S):
        assert norm(lift(op) @ E - E @ port(op)) < 1e-12
    eig = np.linalg.eigvalsh(G.toarray())
    assert eig[0] >= -1e-10 and eig[-1] <= (J+1)*2*np.pi*(len(h)-1)+1e-10
    print(f"Reserve J={J}, tensor dim {len(H)}, sector dim {len(states)}."
          " H, Q, S, both jumps and width passed.")


def bound(M, times):
    # Exact trigonometric-polynomial integrals up to floating point,
    # cross-checked by piecewise Gauss-Legendre using a geometric sum.
    B = 2*d * 2*np.pi*(2*M-2)
    k = np.arange(1-M,M)
    def integral(coeff, a):
        length = 1-a
        freq = np.arange(len(coeff)) - len(coeff)//2
        mid = np.exp(-1j*np.pi*freq*(1+a))
        return length * np.dot(coeff, mid*np.sinc(length*freq)).real

    coeffs = [(M-abs(k))/M**2 * np.exp(2j*np.pi*k*s) for s in times]
    damping = R/2*sum(integral(c,s) for c,s in zip(coeffs,times))
    contact = B*sum(integral(np.convolve(coeffs[i],coeffs[j]),times[j])
                    for i,j in combinations(range(len(times)),2))
    x, weights = np.polynomial.legendre.leggauss(80)
    quad = 0
    for i,(a,b) in enumerate(zip(times, times[1:]+(1.,))):
        t = a + (x+1)*(b-a)/2
        r = [abs(np.exp(-2j*np.pi*np.outer(t-s,np.arange(M))).mean(axis=1))**2
             for s in times[:i+1]]
        quad += (b-a)/2 * weights @ (R/2*sum(r)+B*sum(u*v for u,v in combinations(r,2)))
    assert abs(quad-damping-contact) < 1e-10
    return damping+contact


def evolve(K, dt, v):
    return expm_multiply(K*dt, v, traceA=dt*K.diagonal().sum())

def averaged(M):
    # For independent uniform s_i at each t, E[r_i(t)] is the truncated
    # return integral mu(t), and E[r_i(t) r_j(t)] = mu(t)^2. Include
    # the indicator s_i <= t. Sum the exponential series analytically.
    x, w = np.polynomial.legendre.leggauss(80)
    t, w = (1+x)/2, w/2
    k = np.arange(1,M)
    mu = t/M + np.sin(2*np.pi*np.outer(t,k)) @ ((M-k)/(np.pi*k*M**2))
    B = 2*d*2*np.pi*(2*M-2)
    prefactor = np.exp(R)*R**2
    certified = prefactor*(1/M + B/M**2)
    integrated = prefactor*(w @ (mu + B*mu**2))
    assert abs(w @ mu - .5/M) < 1e-12 and 0 < integrated < certified
    print(f"M={M} integrated envelope {integrated:.6f}, Delta_M {certified:.6f}")


def run(M):
    h, f = chain(M)
    full = {n: list(combinations(range(d*len(h)), n)) for n in range(4)}
    states = [s for layer in full.values() for s in layer if sum(k<d for k in s)<=1]
    G, port = operators(h, states)
    # Damping must use the full port S even at the numerical count cutoff.
    K = -1j*G - port(S)/2
    ops = {a: port(J) for a,J in jump.items()}
    Q = diags([float(bool(s)) for s in states])
    count = np.array([len(s) for s in states])
    vacuum = np.zeros(len(states), complex)
    vacuum[0] = 1
    rows = {j: np.array(full[j]) for j in range(1,4)}
    occ = {j: (r<d).sum(axis=1) for j,r in rows.items()}

    def exterior(t, times, labels):
        j = len(times)
        columns = np.column_stack([np.kron(f(t-s), y[a])
                                   for s,a in reversed(list(zip(times,labels)))])
        coeff = np.linalg.det(columns[rows[j]])
        gram = np.linalg.det(columns.conj().T @ columns)
        assert abs(norm(coeff)**2-gram) < 1e-11
        r = [norm(col[:d]) for col in columns.T]
        bad = norm(coeff[occ[j]>=2])
        assert norm(coeff[occ[j]>=1]) <= sum(r)+1e-11
        assert bad <= sum(a*b for a,b in combinations(r,2))+1e-11
        return coeff, bad

    def embed(coeff, j):
        v = np.zeros(len(states), complex)
        v[count==j] = coeff[occ[j]<2]
        return v

    tests = [("AB",(.120,.123)), ("AA",(.120,.123)), ("BA",(.15,.54)),
             ("ABA",(.06,.07,.09)), ("BAB",(.01,.39,.76)),
             ("AAB",(.0001,.38,.999))]
    for labels,times in tests:
        n = len(times)
        scale = prod(z[a] for a in labels)
        F = bound(M,times)
        # Independent free propagation without the occupancy constraint.
        # Check the projected creation identity at every actual jump.
        peak = 0
        for j,(s,a) in enumerate(zip(times,labels),1):
            before = (vacuum if j==1 else
                      embed(exterior(s,times[:j-1],labels[:j-1])[0],j-1))
            coeff, bad = exterior(s,times[:j],labels[:j])
            peak = max(peak, bad)
            made = (ops[a] @ before)*(count==j)/z[a]
            assert norm(made-embed(coeff,j)) < 1e-11
        end, bad = exterior(1.,times,labels)
        peak = max(peak,bad)
        if M==3:
            G0, _ = operators(h, full[n])
            assert norm(evolve(-1j*G0,1-times[-1],coeff)-end) < 1e-10
        target = np.exp(-R/2)*embed(end,n)[count==n]
        ref = None
        for offset in (0., 13.5):
            A = K-1j*offset*Q
            v = vacuum
            t = 0.
            for a,s in zip(labels,times):
                v = ops[a] @ evolve(A,s-t,v)
                t = s
            v = evolve(A,1-t,v)/scale
            top = v[count==n]*np.exp(1j*offset*(1-times[0]))
            low = norm(v[count<n])
            assert norm(v[count>n]) < 1e-12
            err = norm(top-target)
            assert max(norm(top),norm(target)) <= 1+1e-11
            assert err <= F+1e-11
            # Largest absolute difference over all effects on this layer
            # from the two nonzero eigenvalues of vv* - ww*.
            p, q = norm(top)**2, norm(target)**2
            effect = (abs(p-q)+np.sqrt(max(0,(p+q)**2-4*abs(np.vdot(top,target))**2)))/2
            assert effect <= 2*F + 1e-10
            if ref is None:
                ref = top
            else:
                assert norm(top-ref) < 1e-10
        if labels=="AB":
            assert peak > .65 and err > 1e-5 and low > .01
        if labels=="AA":
            assert peak < 1e-11 and norm(end) < .15
        if M==9 and labels=="BA":
            assert F < .5
        middle = f"{times[1]:.4f}" if n==3 else "     -"
        print(f"{M:2d} {labels:3s} {times[0]:.4f} {middle} {times[-1]:.4f}  {peak:.6f}"
              f"  {norm(top):.6f}  {low:.6f}  {err:.6f}  {F:10.6f}  {effect:.6f}")


if __name__ == "__main__":
    check_reserve()
    print("Vectors divided by product of z, effects by its square. Offsets 0 and 13.5.")
    print("Shown at 13.5. Top agrees after phase removal. Low includes every lower sector.")
    print("Bad = maximum forbidden wedge norm over jumps and endpoint, before scaling.")
    print(" M seq first  middle last    bad       top       low       error              F  effect")
    for size in (3,6,9):
        run(size)
    print("All-count error envelopes, independent uniform times. Bounds can exceed one.")
    for size in (3,6,9):
        averaged(size)
    print("Passed projected creation, determinant, interference, detuning and integral checks.")
