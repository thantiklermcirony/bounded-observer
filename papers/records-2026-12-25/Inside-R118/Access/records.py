"""Finite examples for the energy-resolved component and label tests."""
import numpy as np
from math import pi,sqrt
def adj(M):return M.conj().T
def components(states,labels):
    V=np.stack(states,axis=1)
    matrices=[adj(V)@np.diag(np.array(labels)==e)@V for e in sorted(set(labels))]
    edge=np.maximum.reduce([np.abs(g) for g in matrices])>1e-10
    for _ in states:edge=(edge.astype(int)@edge.astype(int))>0
    groups=sorted(set(tuple(np.flatnonzero(row).tolist()) for row in edge))
    for g in groups:
        H=np.zeros((len(labels),len(labels)),complex)
        for e in set(labels):
            M=np.diag(np.array(labels)==e)@V[:,list(g)]
            H+=M@np.linalg.pinv(M)
        assert np.max(np.abs(H@V-V@np.diag([j in g for j in range(len(states))])))<1e-10
        assert np.max(np.abs(H@np.diag(labels)-np.diag(labels)@H))<1e-10
    return groups
B=np.array([[1.,1],[1,-1]])/sqrt(2)
assert components(B,[0,1])==[(0,1)]
assert components(B,[1,1])==[(0,),(1,)]
assert components([np.eye(2)[0],np.eye(2)[1],B[0]],[0,1])==[(0,1,2)]
print('Split energies, degenerate energies and a bridge input passed.')
rng=np.random.default_rng(2217)
for dim in range(2,11):
    for _ in range(25):
        V=np.linalg.qr(rng.normal(size=(dim,dim))+1j*rng.normal(size=(dim,dim)))[0]
        assert len(components(V,range(dim)))==1
        assert len(components(V,[0]*dim))==dim
print('225 random orthogonal bases checked with nondegenerate and degenerate spectra.')
for n in range(2,14):
    V=np.exp(2j*pi*np.outer(np.arange(n),np.arange(n))/n)/sqrt(n)
    assert np.allclose(adj(V)@V,np.eye(n))
    for row in V:
        gram=np.outer(row.conj(),row)
        assert abs(gram[0,1])>.99*sqrt(gram[0,0].real*gram[1,1].real)
print('Orthogonal Fourier timing labels from dimensions 2 to 13 fail the 0.99 sector test.')
# Three pure target labels admit pairwise tests, yet the inferred waste is not positive.
B=.5*np.eye(3)+.5*np.ones((3,3))
D=1.75*np.eye(3)-.75*np.ones((3,3))
C=B*D
for G in (B,C):assert np.linalg.eigvalsh(G).min()>0
for j in range(3):
    J=[k for k in range(3) if k!=j]
    assert np.linalg.eigvalsh(D[np.ix_(J,J)]).min()>0
assert abs(np.linalg.eigvalsh(D).min()+.5)<1e-10
print('All pairs pass. Inferred three-input waste has lowest eigenvalue -0.5.')