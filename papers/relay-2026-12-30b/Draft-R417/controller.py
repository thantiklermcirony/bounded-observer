"""A single repeated tick for arbitrary prefix distributions. Synthetic checks."""
from fractions import Fraction as Q
from math import comb, lcm
from itertools import product
import numpy as np
from scipy.sparse import csr_matrix, eye

def groups(p,t):
    out = {}
    for j,m in enumerate(p):
        if m:
            a = min(j,t)
            out[a] = out.get(a,Q(0))+m
    return out


def build(p):
    assert all(x >= 0 for x in p) and sum(p)==1
    d = len(p)-1
    g = [groups(p,t) for t in range(d+1)]
    addr = []
    N = 0
    for row in g:
        addr.append({j:N+i for i,j in enumerate(row)})
        N += len(row)
    # Borrow the complement of the current slice inside the final ready space.
    spare = iter(addr[-1].values())
    U = np.zeros((N,N))
    gate_on = np.zeros(N)
    for t in range(d):
        for j,w in g[t].items():
            children = [k for k in g[t+1] if min(k,t)==j]
            a = addr[t][j]
            for k in children:
                b = addr[t+1][k]
                U[b,a] = np.sqrt(float(g[t+1][k]/w))
                gate_on[b] = int(k == t+1)
            if len(children)==2:
                lo,hi = (addr[t+1][k] for k in children)
                c = next(spare)
                U[lo,c],U[hi,c] = -U[hi,a],U[lo,a]
    U[0,next(spare)] = 1.
    assert not list(spare)
    U = csr_matrix(U)
    gate = U.T@csr_matrix(gate_on[:,None]*U.toarray())
    assert np.linalg.norm((U.T@U-eye(N)).data)<1e-12
    assert np.linalg.norm((gate@gate-gate).data)<1e-12
    assert np.linalg.norm((gate.T-gate).data)<1e-12
    return U,gate,addr,g


def test(p, trials):
    U,P,addr,g = build(p)
    d,N = len(p)-1,U.shape[0]
    for z in trials:
        v = np.zeros(N,complex)
        v[0] = 1
        phase = np.cumprod([1,*z])
        for t,c in enumerate(z,1):
            v = U@(v+(c-1)*(P@v))
            target = np.zeros(N,complex)
            for j,w in g[t].items():
                target[addr[t][j]] = phase[j]*np.sqrt(float(w))
            assert np.linalg.norm(v-target) < 3.e-12
            assert abs(np.linalg.norm(v[list(addr[-1].values())])-int(t==d))<3.e-12
    return N


def pulses(d,rng,n):
    return [[1]*d,[-1]*d]+list(np.exp(2j*np.pi*rng.random((n,d))))


def off_path():
    # Same reference-arm amplitude for every pulse, different return kernel.
    e = np.eye(3)
    x = e.sum(axis=0)/np.sqrt(3)
    v = (e[0]-e[1])/np.sqrt(2)
    Q1 = np.diag([0,1,1])
    Q2 = np.diag([0,0,1])
    Q3 = Q2 + np.outer(v,v)
    def run(M,a,b):
        return (e+(b-1)*M)@(e+(a-1)*Q1)@x
    for a,b in product((1,-1,1j,-1j),repeat=2):
        assert abs(x@run(Q2,a,b)-x@run(Q3,a,b))<1.e-12
    vals = [np.vdot(run(M,-1,1),run(M,-1,-1)).real for M in (Q2,Q3)]
    np.testing.assert_allclose(vals,[1/3,-1],atol=1e-12)
    print("two-arm overlap changes from 1/3 to -1 with equal launch comparisons")


def main():
    rng = np.random.default_rng(417)
    n = 0
    for d in range(1,7):
        for w in product([0,1],repeat=d+1):
            if not any(w):
                continue
            p = [Q(k,sum(w)) for k in w]
            cost = test(p,pulses(d,rng,2))
            assert cost == sum(len(groups(p,t)) for t in range(d+1))
            n += 1
    print(n,"small distributions, all slices and finish flags verified")
    print("d parity   support   timed dimension   trace denominator")
    for d in (2,4,8,16,32):
        for r in (0,1):
            p = [Q(comb(d,j) if j%2==r else 0,2**(d-1)) for j in range(d+1)]
            D = test(p,pulses(d,rng,6))
            m = lcm(*(v.denominator for v in p))
            assert m == (2**(d-1) if not r else 2**(d-1)//(d & -d))
            assert d != 32 or D == [305,288][r]
            print(f"{d:2} {r:6} {len(groups(p,d)):9} {D:17} {m:19}")
    off_path()


if __name__ == '__main__':
    main()
