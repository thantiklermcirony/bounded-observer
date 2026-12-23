"""R47 invariant readout. Finite matrices with Python and NumPy."""
import os
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
from math import pi, sqrt
import numpy as np

tol = 2e-11
L = 32
phis = 2*pi*np.arange(L)/L
a = [0, 48]  # 48 = 4^2 + 4^2 + 4^2
E = 169
cases = [(120, 7, 1), (0, 13, 11)]  # 120 = 10^2 + 4^2 + 2^2
d0, d1 = [p1-p0 for k, p0, p1 in cases]
delta = pi/(d1-d0)
beta = d0*delta
mom = np.arange(1, 14)
P = np.tile(mom, 2)
J = np.repeat([0, 1], len(mom))
G = np.array(a)[J] + P**2
size = len(G)
I = np.eye(size)
seed = [np.array([[1, sign], [sign, 1]])/2 for sign in (1, -1)]
zeta = .731


def proj(z):
    return np.outer(z, z.conj())


def pinch(effect, labels):
    return effect * (labels[:, None] == labels[None, :])


def expectation(z, effect):
    return np.vdot(z, effect @ z).real


def source(k, p0, p1):
    z = np.zeros(size, complex)
    for j, p in enumerate([p0, p1]):
        ix, = np.flatnonzero((J == j) & (P == p))
        assert G[ix] + k == E
        z[ix] = np.exp(1j*j*zeta)/sqrt(2)
    return z


def one_copy():
    z = [source(*case) for case in cases]
    contrast = np.empty((2,L))
    for l, phi in enumerate(phis):
        phase = np.exp(-1j*mom*phi)
        effects = [pinch(np.kron(f, proj(phase)), G) for f in seed]
        assert np.max(abs(sum(effects)-I)) < tol
        for e in effects:
            assert np.linalg.eigvalsh(e).min() > -tol
            assert np.max(abs(pinch(e, G)-e)) < tol
            assert np.max(abs(pinch(e, P)-I/2)) < tol
        for j, (_, p0, p1) in enumerate(cases):
            val = expectation(z[j], effects[0]-effects[1])
            assert abs(val - np.cos(zeta+(p1-p0)*phi)) < tol
            contrast[j,l] = val
    for values, d in zip(contrast, (d0,d1)):
        assert abs(np.mean(values)) < tol
        relative = np.array([np.mean(values*np.roll(values,l)) for l in range(L)])
        assert np.max(abs(relative-.5*np.cos(d*phis))) < tol
        print(f'  gap {d:3d}   relative parity at pi/4: {relative[L//8]: .6f}   at pi/8: {relative[L//16]: .6f}')
    print('Common POVM, shell conservation, independent-origin erasure and joint shift passed.')


def swap_matrix():
    # Each column has one nonzero entry. Verify commutators by the permutation.
    left, right = np.indices((size,size)).reshape(2,-1)
    same = G[left] == G[right]
    permutation = np.where(same, right*size+left, left*size+right)
    ix = np.arange(size*size)
    assert np.array_equal(permutation[permutation],ix)
    load1, load2 = G[left], G[right]
    total_p, total_j = P[left]+P[right], J[left]+J[right]
    diff = J[left] != J[right]
    for values in [load1,load2,total_p,total_j,diff]:
        assert np.array_equal(values, values[permutation])
    phase = np.exp(1j*(delta*P[left]-beta*J[left]))
    factors = phase*phase[permutation].conj()
    assert np.max(abs(factors[permutation]*factors-1))<tol
    assert np.all(permutation[same & diff] != ix[same & diff])
    print('Global sign operator preserves both free loads and common shifts.')
    return permutation, factors, diff


def readout():
    perm, phase, diff = swap_matrix()
    for ix, case in enumerate(cases):
        k, p0, p1 = case
        x = source(*case)
        pair = np.kron(x,x)
        # Compress to the four occupied product labels, which form an invariant block.
        keep = np.flatnonzero(abs(pair)>0)
        y = pair[keep]
        F = np.diag(diff[keep].astype(float))
        Z = (perm[keep][None,:] == keep[:,None])*phase[keep][None,:]
        ident = np.eye(4)
        effects = [ident-F, F@(ident+Z)/2, F@(ident-Z)/2]
        assert np.max(abs(sum(effects)-ident))<tol
        for e in effects:
            assert np.max(abs(e@e-e)) < tol
            assert np.max(abs(e.conj().T-e)) < tol
        probabilities = np.array([expectation(y,e) for e in effects])
        decohered = np.array([np.dot(abs(y)**2,e.diagonal()).real for e in effects])
        assert np.max(abs(decohered-[.5,.25,.25])) < tol
        wanted = np.array([.5,.5*(ix==0),.5*(ix==1)])
        assert np.max(abs(probabilities-wanted)) < tol
        W = np.zeros((16,16),complex)
        for j,e in enumerate(effects,1):
            bits = np.arange(4)
            bits[0],bits[j] = j,0
            W += np.kron(e,np.eye(4)[bits])
        assert np.max(abs(W.conj().T-W)) < tol
        assert np.max(abs(W@W-np.eye(16))) < tol
        inputs = np.kron(y,np.eye(4)[0])
        outputs = W@inputs
        observed = np.sum(abs(outputs.reshape(4,4))**2,axis=0)
        assert np.max(abs(observed-np.r_[0,wanted])) < tol
        # The extra pair has states |1,-1> and |0,0>, both of charge zero.
        K = (np.eye(16)-W)/2
        e0 = 2*E
        extra = np.kron(2*K,np.eye(2)) + np.kron(np.eye(16),np.diag([2.,0.]))
        Xi = np.kron(inputs-K@inputs,[1,0]) + np.kron(K@inputs,[0,1])
        assert abs(np.linalg.norm(Xi)-1)<tol
        assert np.max(abs(extra@Xi-2*Xi))<tol
        energy, vec = np.linalg.eigh(extra)
        levels = np.rint(energy).astype(int)
        assert np.max(abs(energy-levels))<tol
        for sign, target in [(1,inputs),(-1,outputs)]:
            aux = np.array([sign,1.])/sqrt(2)
            amp = Xi.reshape(16,2)@aux
            assert np.max(abs(amp-sign*target/sqrt(2)))<tol
            # At sign -1 the global sign depends on which phase ket is chosen.
            for b in range(4):
                raw = np.kron(np.kron(ident,proj(ident[b])),proj(aux))
                meas = vec@pinch(vec.conj().T@raw@vec,levels)@vec.conj().T
                assert np.max(abs(extra@meas-meas@extra))<tol
                predicted = np.sum(abs(target.reshape(4,4)[:,b])**2)/2
                assert abs(expectation(Xi,meas)-predicted)<tol
        print(f'  source {k:3d}   shell {E}   gap {p1-p0:3d}   enlarged load {e0+2}')
        print('  probabilities (other,+,-):', np.round(abs(probabilities),6),
              'dephased:', np.round(decohered,6))
    print('Degenerate pointer, stationary history and pinched joint phase readout passed.')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    one_copy()
    readout()
