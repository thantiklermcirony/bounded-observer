"""Synthetic Gibbs orientation test in the instrument class of R391."""
from itertools import product
import numpy as np
from scipy.linalg import expm
from scipy.optimize import brentq
from calibrate import I, X, Y, Z, pauli, table, kron, words


def density(h, beta):
    a = expm(-beta*h)
    z = np.trace(a).real
    return a/z, z


def infer(sigma, h, g):
    # Reconstruct using just the visible table and the two motion generators.
    marginal = np.trace(sigma.reshape(4,2,4,2), axis1=1, axis2=3)
    E, V = np.linalg.eigh(h)
    assert np.min(np.diff(E)) > .01
    r = np.diag(V.conj().T @ marginal @ V).real
    def interpolate(x):
        a, b, c = E[:3]
        return (r[0]*np.sinh(x*(c-b)) + r[2]*np.sinh(x*(b-a)))/np.sinh(x*(c-a))-r[1]
    beta = brentq(interpolate, 1e-7, 30., xtol=1e-14)
    states = np.stack([kron(density(h,s*beta)[0],density(g,t*beta)[0]).ravel()
                       for s,t in product([1,-1],repeat=2)], axis=1)
    weights, _, rank, _ = np.linalg.lstsq(states,sigma.ravel(),rcond=None)
    assert rank == 4 and np.max(abs(weights.imag)) < 1e-12
    assert np.linalg.norm(states@weights.real - sigma.ravel()) < 1e-12
    assert np.min(weights.real) > -1e-12
    assert abs(np.sum(weights.real)-1) < 1e-12
    # The first three log populations bend strictly upward.
    assert np.diff(np.log(r))[0]/(E[1]-E[0]) < np.diff(np.log(r))[1]/(E[2]-E[1])
    return beta,weights.real


def main():
    h = pauli('ZI') + .6*pauli('IY') + .5*pauli('XX') + .36*pauli('ZZ')
    g = .5*Y + .25*Z
    beta = .74
    signs = [(1,1),(1,-1),(-1,-1)]
    w = np.array([.41,.15,.44])
    C, D = (np.diag(t) for t in zip(*signs))
    F = table([C,C,D])
    H = np.zeros((24,24),complex)
    for k,(s,t) in enumerate(signs):
        a = h if s == 1 else -h.conj()
        b = g if t == 1 else -g.conj()
        z = density(a,beta)[1]*density(b,beta)[1]
        offset = -np.log(w[k]/z)/beta
        proj = np.diag(np.arange(3)==k)
        H += kron(kron(a,I)+kron(np.eye(4),b)+offset*np.eye(8),proj)
    thermal = density(H,beta)[0]
    # Direct probabilities of the allowed single-time words.
    sigma = sum(pauli(v)*np.trace(thermal @ F[v]).real/8 for v in words(3))
    recovered,weights = infer(sigma,h,g)
    assert abs(recovered-beta) < 1e-12
    assert max(abs(weights-np.array([.41,.15,0,.44]))) < 1e-12
    print("64 raw word means from total dimension 24, visible dimension 8.")
    print("Recovered beta %.8f in chosen clock units." % recovered)
    print("Weights (++,+-,-+,--)",' '.join('%.5f'%abs(x) for x in weights))
    print("Three occupied sectors in this constructed instance. Reconstruction tolerance 1e-12.")
    # Compare after allowing full evolution on the actual source with an
    # initial primitive followed by a visible word.
    for u,v in (('IIY','IIX'),('ZII','YYI'),('IXI','XZY')):
        U = expm(-.87j*H)
        W = expm(-.87j*(kron(h,I)+kron(np.eye(4),g)))
        a = np.trace((F[u]@thermal+thermal@F[u])/2 @ U.conj().T @ F[v] @ U).real
        p,q = pauli(u),pauli(v)
        b = np.trace((p@sigma+sigma@p)/2 @ W.conj().T @ q @ W).real
        assert abs(a-b) < 1e-12
    for b in (.5,1.,2.):
        a = (1+.27/np.tanh(b))/2
        p = a*density(Z,b)[0]+(1-a)*density(Z,-b)[0]
        assert np.max(abs(p-np.diag([.365,.635]))) < 1e-12
        print("Two levels. beta=%.1f, positive weight=%.7f, same populations."%(b,a))


if __name__ == '__main__':
    main()
