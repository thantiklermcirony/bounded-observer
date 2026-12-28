"""R325. Spectral counts at a cut and within a history. Synthetic tests."""
import itertools
import numpy as np

def check(x):
    n = len(x)
    assert np.isclose(sum(x),n)
    a,b = np.mean(x*x),np.mean(x**3)
    e = b-a*a
    l = min(x)
    assert np.isclose(np.mean(x*(x-a)**2),e)
    gap = (1-l)*e - l*(a-1)*(a-l)
    assert gap >= -1e-10
    rank = sum(x>=a/3)
    assert abs(rank-n/a) <= 4*n*e/a**3+1e-9
    return a,e,gap
count = 0
for n in range(1,9):
    for y in itertools.combinations_with_replacement(range(6),n):
        if max(y)==0:continue
        check(np.array(y)*n/sum(y))
        count += 1
print(count, "spectra passed identity, floor and rank bounds")
for l in [0,.001,.1,.75,1.]:
    a,e,gap = check(np.array([l,l,2-l,2-l]))
    assert abs(gap)<1e-12
    print("floor %.3f a %.6f variance %.9f sharp" % (l,a,e))
omega = np.exp(2j*np.pi/3)
V = np.array([[1,0]]+[[1/np.sqrt(3),np.sqrt(2/3)*omega**j] for j in range(3)])
for label,v,dimension in [("repeat",np.repeat(np.eye(2),2,axis=0),2),("tetrahedron",V,4)]:
    g = v@v.conj().T
    projectors = np.array([np.outer(w.conj(),w).ravel() for w in v])
    assert np.linalg.matrix_rank(projectors)==dimension
    assert np.allclose(g@g,2*g)
    assert np.allclose(np.diag(g),1)
    assert np.allclose(np.sum(abs(g)**2/2,axis=1),1)
    assert np.isclose(np.trace((g/4)@(g/4)),.5)
    if dimension==4:assert np.allclose(abs(g)**2,(np.ones((4,4))+2*np.eye(4))/3)
    for j in range(1,9):
        assert np.isclose(np.trace(np.linalg.matrix_power(g,j)),2*2**j)
        assert np.isclose(np.trace(np.linalg.matrix_power(g/2,j)),2)
    print(label,"projector span",dimension,"rank 2; length 8 raw 512, normalized 2")
