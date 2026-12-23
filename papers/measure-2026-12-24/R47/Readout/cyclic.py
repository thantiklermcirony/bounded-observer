"""Independent matrix calculation of common-origin cyclic comparisons."""
from itertools import product
from math import pi, sqrt
import numpy as np

cases = [(120,7,1), (105,8,4), (0,13,11)]
assert all(k+p*p == k+48+q*q == 169 for k,p,q in cases)
tol = 1e-10


def verify(m, multi, w1=.5):
    rows = np.array(list(product([0,1], repeat=m)))
    count = len(rows)
    h = rows.sum(axis=1)
    rotate = np.roll(rows,1,axis=1) @ (2**np.arange(m-1,-1,-1))
    assert np.array_equal(h,h[rotate])
    powers = np.arange(count)
    rotations = []
    for _ in range(m):
        rotations.append(powers)
        powers = rotate[powers]
    assert np.array_equal(powers, np.arange(count))
    inputs = cases if multi else cases[:2]
    gaps = np.array([p1-p0 for k,p0,p1 in inputs])
    if multi:
        delta, beta = 2*pi/m, 0.
        assert len(set(gaps%m)) == len(gaps)
    else:
        delta = 2*pi/(m*(gaps[1]-gaps[0]))
        beta = gaps[0]*delta
    baseline = []
    wrong = []
    for j, (_, p0, p1) in enumerate(inputs):
        p = np.where(rows==0,p0,p1)
        assert np.array_equal(p.sum(axis=1),p[rotate].sum(axis=1))
        # Unknown phase common to the matched cells, different between classes.
        z = np.sqrt(w1**h * (1-w1)**(m-h)) * np.exp(1j*(.19+.71*j)*h)
        gradient = np.exp(1j*((delta*p-beta*rows)@np.arange(m)))
        probs = np.zeros((m+1,m))
        diag = np.zeros((count,m))
        for q in range(m):
            coeffs = np.exp(2j*pi*q*np.arange(m)/m)/m
            # Explicit finite Fourier projection in the permutation basis.
            for r, destination in enumerate(rotations):
                back = gradient[destination].conj()*gradient*coeffs[r]
                diag[:,q] += (back*(destination==np.arange(count))).real
                probs[:,q] += np.bincount(h, weights=(z[destination].conj()*back*z).real,
                                            minlength=m+1)
        baseline.append(diag)
        assert abs(np.sum(probs)-1)<tol and np.min(probs)>-tol
        expected_q = ((gaps[j] if multi else j)*np.arange(m+1))%m
        correct = np.array([probs[i,q] for i,q in enumerate(expected_q)])
        assert abs(correct.sum()-1)<tol
        assert abs(np.sum(correct[[0,m]])-w1**m-(1-w1)**m)<tol
        # A uniform guess at the two extreme strings.
        wrong.append(1-correct[1:m].sum()-correct[[0,m]].sum()/len(inputs))
    assert np.max(abs(np.array(baseline)-baseline[0]))<tol
    target = (1-1/len(inputs))*(w1**m+(1-w1)**m)
    assert np.max(abs(np.array(wrong)-target)) < tol
    print(f'classes {len(inputs)}   cells {m:2d}   weight {w1:.2f}   exact-form error {target:.10f}')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    for m in (2,3,4,8,10):
        verify(m,False)
    for m in (3,5,7):
        verify(m,True)
    verify(5,True,.3)
    print('Cyclic eigenspaces, per-string controls and lower-bound equality passed.')
