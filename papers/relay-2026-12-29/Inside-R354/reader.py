"""Direct propagation with a clock, internal output ports and recorders.
Use only the constant Hamiltonian, never the closed-form state as input.
"""
from itertools import product
from math import pi, prod
import numpy as np
from scipy.sparse import csr_matrix, eye, kron
from scipy.sparse.linalg import expm_multiply


def layer_gate(k, r, kind, inbound):
    idx = np.arange(k)
    F = np.exp((2j*pi/k)*np.outer(idx, idx))/np.sqrt(k)
    unit = np.eye(r)
    if not inbound:
        return np.kron(F, unit)
    controlled = np.zeros((k*r, k*r))
    co, si = np.cos(pi/3), np.sin(pi/3)
    for a in range(k):
        if kind == 'turn':
            V = np.array([[co, si], [-si, co]]) if a == 0 else unit
        else:
            shift = dict(full=a, bit=int(a == 0), sum=1, blank=0)[kind]
            V = np.roll(unit, shift, axis=0)
        block = slice(a*r, (a+1)*r)
        controlled[block, block] = V
    return np.kron(F.conj().T, unit) @ controlled


def check(k, L, h, kind):
    r = k if kind == 'full' else 2
    rules = [kind if e < h else 'blank' for e in range(L)]
    factors = [k * r for _ in rules]
    n = 2*L
    dim = prod(factors)
    A = csr_matrix((2**n*dim,)*2, dtype=complex)
    for j in range(n):
        e = j if j < L else n-1-j
        gate = csr_matrix(layer_gate(k, r, rules[e], j >= L))
        assert np.linalg.norm((gate.getH()@gate-eye(k*r)).toarray()) < 1e-12
        G = kron(kron(eye(prod(factors[:e])), gate), eye(prod(factors[e+1:])), format='csr')
        pairs = [(S | (1 << b), S) for S in range(2**n) if S.bit_count() == j
                 for b in range(n) if not (S >> b) & 1]
        cube = csr_matrix((np.ones(len(pairs)), tuple(zip(*pairs))), shape=(2**n,)*2)
        A += kron(cube, G, format='csr')
    H = (A + A.getH()).tocsr()
    start = np.zeros(H.shape[0], complex)
    start[0] = 1
    states = expm_multiply(-1j*H, start, start=0, stop=pi, num=5, traceA=0.)
    mid = np.sum(abs(states[1].reshape(-1, dim))**2, axis=1)
    assert np.max(abs(mid-2.**(-n))) < 1.e-11
    end = states[2][-dim:].reshape([k, r]*L)
    ready = (0, slice(None))*L
    win = np.sum(abs(end[ready])**2)
    p = 1/k
    predicted = dict(full=p, bit=p*p+(1-p)**2, turn=1-p*(1-p), sum=1)[kind]**h
    errors = [abs(win-predicted), abs(np.sum(abs(end)**2)-1),
              np.linalg.norm(states[-1]-start)]
    marg = np.sum(abs(end)**2, axis=tuple(range(0, 2*L, 2)))
    for ix in product(range(r), repeat=L):
        q = 1.
        for a, label in zip(ix, rules):
            t = dict(blank=0, bit=p, sum=1, turn=.75*p, full=p)[label]
            q *= p if label == 'full' else (t if a else 1-t)
        errors.append(abs(marg[ix]-q))
    assert max(errors) < 5e-11
    return H.shape[0], win


if __name__ == '__main__':
    for k, L, h in [(2, 3, 3), (3, 2, 1), (3, 2, 2), (4, 1, 1)]:
        for kind in ('full', 'bit', 'turn', 'sum'):
            dim, win = check(k, L, h, kind)
            print(f'k={k} length={L} reads={h} {kind:>4} dim={dim:4} '
                  f'origin=1 ports_blank={win:.9f} cycle=1')
    print('All final record distributions and clock midpoint probabilities agree.')
