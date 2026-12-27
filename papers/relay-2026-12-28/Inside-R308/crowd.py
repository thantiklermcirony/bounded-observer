"""Crowds measuring different light partners. Run with Python -B crowd.py.

The linear example is checked exactly. Three fixed circuits are separate
floating comparisons. No private data or outside project modules are used.
"""
import os
for key in ('OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS', 'OMP_NUM_THREADS'):
    os.environ[key] = '1'
from itertools import combinations
from fractions import Fraction as F
import numpy as np


def linear_example():
    # Word order is keeper bits u,v, then the light in emission order.
    xlist = [1,2,4,8,3,12,5,6,7,9,10,11,13,14]
    assert sorted(xlist) == list(range(1,15))
    def word(j):
        z,u,v = j%16,(j>>4)&1,j>>5
        return (u,v)+tuple(((z&x).bit_count()+u*((x&3)==3)+v*((x&12)==12))%2
                          for x in xlist)
    words = [word(j) for j in range(64)]
    assert len({w[6:] for w in words})==64
    assert len({w[:6] for w in words})==64
    assert len({w[2:] for w in words})==64
    assert min(sum(w[2:]) for w in words[1:])>=3
    for a,b in combinations(range(2,16),2):
        assert len({(w[0],w[1],w[a],w[b]) for w in words})==16
        # Distinct complement labels kill off-diagonals after tracing.
        assert len({tuple(w[j] for j in range(2,16) if j not in (a,b))
                    for w in words})==64
    assert all(s*(s+2)>=0 for s in range(-14,15,2))
    print('Linear example. All 91 keeper-plus-two marginals exactly uniform.')
    print('Gaps with keepers %.8f and without %.8f'%(1-64/2**16,1-64/2**14))


def prepare(seed):
    """Twelve initial sites, arrivals at two and four. Keep the final vector only."""
    rng = np.random.default_rng(seed)
    initial = np.zeros((2,)*16,complex)
    for x in range(2):
        for y in range(2):
            initial[(0,)*12+(x,y,x,y)] = .5
    active = list(range(12))
    out = []
    gates = 0
    def stir(state,scale):
        nonlocal gates
        if len(active)<2:
            return state
        for _ in range(len(active)*scale):
            sites = tuple(rng.choice(active,2,replace=False))
            h = rng.normal(size=(4,4))+1j*rng.normal(size=(4,4))
            q,r = np.linalg.qr(h)
            d = r.diagonal()
            u = q*(d/np.abs(d))
            a = np.moveaxis(state,sites,(0,1))
            state = np.moveaxis((u@a.reshape(4,-1)).reshape(a.shape),(0,1),sites)
            gates += 1
        return state
    state = stir(initial,8)
    while active:
        if len(out) in (2,4):
            active.append(12 if len(out)==2 else 13)
            state = stir(state,6)
        out.append(active.pop(int(rng.integers(len(active)))))
        state = stir(state,4)
    assert len(out)==14
    assert abs(np.linalg.norm(state)-1)<1e-11
    return state.transpose([14,15]+out).copy(),gates


def matrix(state,chosen):
    indices = list(chosen)+[j for j in range(16) if j not in chosen]
    return state.transpose(indices).reshape(2**len(chosen),-1)


def pair_gap(state):
    vals = []
    for a,b in combinations(range(2,16),2):
        v = matrix(state,(0,1,a,b))
        vals.append(.5*np.abs(np.linalg.eigvalsh(v@v.conj().T)-1/16).sum())
    return max(vals)


def purity_max(state):
    """A 7-light complement suffices. Binary64 integer products on a fixed grid."""
    v = np.rint(2**24*state.real)+1j*np.rint(2**24*state.imag)
    assert max(abs(v.real).max(),abs(v.imag).max())<2**22
    z = sum(int(a)**2+int(b)**2 for a,b in zip(v.real.ravel(),v.imag.ravel()))
    assert (1<<47)<z<(1<<49)
    best = 0
    # Sum of squared rounded entries <= 2*z*z/scale**2 + 2*2*128**2 < 2**53.
    scale = 2**24
    for s in combinations(range(2,16),7):
        a = matrix(v,s)
        g = a@a.conj().T
        u = np.ceil(np.abs(g.view(np.float64))/scale)
        best = max(best,int(np.vdot(u,u)))
    return F(512*best*scale**2,z**2)


def local(state):
    p = np.abs(state.ravel())**2
    gap = .5*np.abs(p-1/len(p)).sum()
    # Walsh transform for every 16-bit parity.
    y = p.copy()
    for j in range(16):
        t = y.reshape(-1,2,2**j)
        a,b = t[:,0].copy(),t[:,1].copy()
        t[:,0],t[:,1] = a+b,a-b
    assert abs(y[0]-1)<1e-10
    keep = [i for i in range(len(y)) if (i%2**14).bit_count()>=3]
    arg = keep[np.argmax(np.abs(y[keep]))]
    return gap,abs(y[arg])/2,format(arg,'016b')


def repeats():
    d = 2**16
    miss = ((1+F(1,d))/2)**2*(1+F(2,d*d))/3
    assert 1-miss > F(916,1000)
    def max_product(n):
        return max([1]+[k*max_product(n-k) for k in range(1,n+1)])
    assert [max_product(n) for n in range(1,8)] == [1,2,3,4,6,9,12]
    print('Seven identical preparations, cyclic test gap %.9f'%(1-miss))


def main():
    linear_example()
    repeats()
    print('Numerical circuits. Bits in mask are two keepers, then fourteen lights.')
    print('seed gates max_two  grid_purity_cap  Z_all  Z_parity  mask')
    rows = []
    for seed in (1,2,3):
        state,n = prepare(seed)
        pair = pair_gap(state)
        purity = purity_max(state)
        joint,parity,mask = local(state)
        cap = -((-purity)*10**7//1)/10**7
        print('%d %d %.7f %.7f %.7f %.7f %s'%(seed,n,pair,cap,joint,parity,mask),flush=True)
        rows.append(pair)
        assert purity < F('5.115')
    assert round(float(np.mean(rows)),3)==.035
    print('Mean maximum over two light partners %.7f'%np.mean(rows))


if __name__ == '__main__':
    main()
