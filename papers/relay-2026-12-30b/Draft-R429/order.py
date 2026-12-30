"""Independent dense test of the pair certificate and its two information limits."""
import itertools as it
from functools import reduce
import numpy as np
rng = np.random.default_rng(429)
base = (np.eye(2), np.array([[0,1],[1,0]]), np.array([[0,-1j],[1j,0]]), np.diag([1,-1]))


def pauli(seq):
    return reduce(np.kron, [base[i] for i in seq])


def weight(x):
    return float(np.vdot(x,x).real/len(x))


def check(n,r,h):
    sites = range(n)
    d = 2**n
    def basis(seq):
        return np.kron(pauli(seq), np.eye(r))
    singles = {i: [basis([a if j==i else 0 for j in sites]) for a in (1,2,3)] for i in sites}
    f = {}
    for k in (1,2,3):
        for t in it.combinations(sites,k):
            f[t] = 0
            for choices in it.product(range(4),repeat=k):
                labels = dict(zip(t,choices))
                p = basis([labels.get(j,0) for j in sites])
                f[t] += weight(p@h-h@p)/(2*4**k)
    on = sum(f[i,] for i in sites)
    pair = sum(v for t,v in f.items() if len(t)==2)
    fields = 0
    for i in sites:
        for a,b in zip(singles[i],singles[i][1:]+singles[i][:1]):
            y = 1j*(h@a-a@h)
            fields += (np.vdot(b,y).real/(2*d*r))**2
    z = (2*n-3)*on-2*pair+fields
    triples = sum(f[i,]+f[j,]+f[k,]-f[i,j]-f[i,k]-f[j,k]+f[i,j,k]
                  for i,j,k in it.combinations(sites,3))
    vals = np.zeros(n+1)
    for seq in it.product(range(4),repeat=n):
        v = np.einsum("ab,ajbk->jk",pauli(seq).conj(),h.reshape(d,r,d,r))/d
        vals[n-seq.count(0)] += weight(v)
    assert abs(z - (sum(k*(k-2)*vals[k] for k in range(1,n+1))+fields))<2e-10
    if r==1:
        assert abs(fields-vals[1])<1e-12
        assert z>=-1e-12 and z/3+1e-12>=sum(vals[3:])
    assert abs(triples - sum(k*(k-1)*(k-2)*vals[k]/6 for k in range(3,n+1)))<2e-10
    return z, triples


def run():
    for n,r in it.product((2,3,4),(1,2)):
        for _ in range(4):
            d = 2**n*r
            a = rng.normal(size=(d,d)) + 1j*rng.normal(size=(d,d))
            check(n,r,(a+a.conj().T)/(2*np.sqrt(d)))
    print("24 dense Hamiltonians, including 12 with a spectator. Pair and triple formulas passed.")
    p = pauli([3,3,0,0])+pauli([0,0,3,3])
    q = pauli([3,3,3,3])
    assert check(4,1,p)==(0.,0.) and check(4,1,q)==(8.,4.)
    probes = np.array([pauli(s) for s in it.product(range(4),repeat=4) if s.count(0)==3])
    def cross(h,t):
        u = np.diag(np.exp(1j*t*np.diag(h)))
        return np.einsum("aij,bij->ab",probes.conj(),u@probes@u.conj().T)/16
    for t in np.linspace(-2,3,41):
        assert np.max(abs(cross(p,t)-cross(q,t)))<1e-12
    print("Two pairs and a four-site term. All 144 singleton entries agree at 41 lags. Z = 0 and 8.")
    h = pauli([3,3,3,0])+np.sqrt(3)*pauli([3,0,0,3])
    z,triples = check(3,2,h)
    assert abs(z)<1e-12 and abs(triples-1)<1e-12
    print("Hidden spectator example passes the pair statistic falsely. Triple statistic 1.")
    print("Generated data only, using exact derivatives from dense matrices.")


if __name__ == "__main__":
    run()
