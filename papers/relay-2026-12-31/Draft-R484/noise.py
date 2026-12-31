"""Exact extension beyond random unitary mixtures and its boundary."""
import numpy as np
from fractions import Fraction as Q
from reader import eye, simulate


def unit(i,j):
    a = eye(3)*0
    a[i,j] = 1
    return a


if __name__ == '__main__':
    L = [unit(i,j)-unit(j,i) for i in range(3) for j in range(i+1,3)]
    products = [a@b for a in L for b in L]
    for i in range(3):
        for j in range(3):
            if i != j:
                assert any(np.array_equal(s*a,unit(i,j)) for s in [-1,1] for a in products)
    simulate('skew noise',L,[(3,1)],2)
    _,_,signals = simulate('skew noise with a qubit',[np.kron(a,eye(2)) for a in L],[(3,2)],2)
    assert signals[0]==Q(1,105)
    K = [unit(0,0)+unit(1,1), unit(0,2)]
    R = sum(np.kron(g,g) for g in K)
    assert np.array_equal(sum(a.T@a for a in K),eye(3))
    assert np.array_equal(R@R,R) and not np.array_equal(R.T,R)
    assert not np.array_equal(R@eye(3).ravel(),eye(3).ravel())
    for i in range(2):
        for j in range(2):
            v = unit(i,j).ravel()
            assert np.array_equal(R@v,v)
    print('Nonunital boundary: all four qubit matrix units preserved, oblique projection confirmed.')
