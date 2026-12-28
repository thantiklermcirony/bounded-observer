"""One-clock channel identification, precision and exact counterexamples."""
from math import pi, sqrt
import numpy as np

assert __debug__
rng = np.random.default_rng(982323)


def op(x):
    return np.linalg.norm(x, 2)


def gate(h, time):
    e, u = np.linalg.eigh(h)
    return (u*np.exp(-1j*e*time)) @ u.conj().T


def basis(d):
    out = []
    for i, a in enumerate(np.eye(d)):
        for b in np.eye(d)[i+1:]:
            for t in (1,1j):
                w = t*np.outer(a,b)
                out.append((w+w.conj().T)/sqrt(2))
        if i:
            out.append(np.diag([1.]*i+[-i]+[0.]*(d-1-i))/sqrt(i*(i+1)))
    s = np.array(out)
    assert op(np.einsum('aij,bji->ab',s,s)-np.eye(d*d-1)) < 1e-12
    return s


def channel_matrix(u,s):
    return np.einsum('aij,bji->ab', s, u@s@u.conj().T).real


def coordinates(a,s):
    return np.einsum('aij,ji->a', s, a).real


def design(h,a,time,values):
    s = basis(len(h))
    n = len(s)
    rows = [np.eye(n)-channel_matrix(gate(h+g*a,time),s) for g in values]
    r = [-g*row@coordinates(a,s) for row,g in zip(rows,values)]
    return np.vstack(rows), np.concatenate(r), s


def fit(h,a,time,values):
    mat, rhs, s = design(h,a,time,values)
    exact = coordinates(h,s)
    y = np.linalg.lstsq(mat,rhs,rcond=None)[0]
    gap = np.linalg.svd(mat,compute_uv=False)[-1]
    assert gap > 1e-6
    assert np.linalg.norm(y-exact) < 1e-9
    noisy, data = [], []
    eL2 = eb2 = 0.
    coord = coordinates(a,s)
    for block,g in zip(np.vsplit(mat,len(values)),values):
        noise = rng.uniform(-1,1,block.shape)*1.e-7
        noisy.append(block+noise)
        data.append(-g*(block+noise)@coord)
        eL2 += op(noise)**2
        eb2 += (g*op(noise)*np.linalg.norm(coord))**2
    L, b = np.vstack(noisy), np.concatenate(data)
    fitted = np.linalg.lstsq(L,b,rcond=None)[0]
    denom = np.linalg.svd(L,compute_uv=False)[-1] - sqrt(eL2)
    assert denom > 0
    radius = (np.linalg.norm(L@fitted-b)+sqrt(eb2)+sqrt(eL2)*np.linalg.norm(fitted))/denom
    assert np.linalg.norm(fitted-exact) <= radius+1.e-11
    return gap


X = np.array([[0.,1.],[1.,0.]])
Z = np.diag([1.,-1.])
for k in range(3,24):
    for sign in (-1,1):
        g = sign*sqrt(k*k-9)
        for h in (3*X,-3*X):
            assert op(gate(h+g*Z,pi)-(-1)**k*np.eye(2)) < 1e-12
print('42 blind strength entries (zero tested twice), both drifts passed.')
print('Pauli reconstruction, strengths 1 and 2, smallest singular value %.8f' % fit(3*X,Z,pi,[1.,2.]))

count = 0
for d in range(2,7):
    a = np.diag([1.]+[0.]*(d-1))
    for j in range(6):
        m = rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
        h = (m+m.conj().T)/sqrt(4*d)
        fit(h,a,0.7+0.2*j,[0.3,1.1,-0.8])
        count += 1
print(f'{count} complex Hermitian fits using a rank-one control and {count+1} noise radii passed.')

# Reducibility, a hidden turn, and a larger sampled commutant.
eye = np.eye(2)
h = np.kron(X,eye)+np.kron(eye,Z)
a = np.kron(Z,eye)
p = np.kron(eye,(eye+Z)/2)
t = pi
for g in np.linspace(-1,1,13):
    u = gate(h+g*a,t)
    assert op(gate(h+g*a+2*pi*p/t,t)-u) < 1e-12
    assert op(gate(np.kron(X,eye)+np.kron(eye,X)+g*a,t)-u) < 1e-12
    assert op(u@np.kron(eye,X)-np.kron(eye,X)@u) < 1e-12
assert op(h@np.kron(eye,X)-np.kron(eye,X)@h)>1
print('13 hidden-turn and rotated invisible-factor checks passed.')
for n in (1,2,4,8,16,32,64):
    largest = 0.
    for g in np.linspace(-1.,1.,21):
        dist = op(gate(n*X+g*Z,pi)-gate(-n*X+g*Z,pi))
        assert dist <= pi*g*g/n + 1e-12
        largest = max(largest,dist)
    print(f'N={n:2d}   largest sampled unitary difference {largest:.8f}   bound {pi/n:.8f}')
