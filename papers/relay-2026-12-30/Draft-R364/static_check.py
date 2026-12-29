"""R364. Independent checks of the scalar margins and the signed-shift example."""
from fractions import Fraction as F
from math import cos, pi, sqrt
import numpy as np


def main():
    # Rational overestimates. Use sin(x) < x, cos(x) > 1-x*x/2 for small x.
    h = F(1, 2)
    x = F(1, 100000)
    assert (1-x-x*x/2)**2*h > F(707, 1000)**2
    assert (1+x)**2*h < F(708, 1000)**2
    b = F(29, 10000)
    assert F(14143, 10000)**2 > 2
    assert F(14143, 10000)*x < b*b*F(1707, 1000)
    assert F(283, 100)**2 > 8
    assert F(14143, 10000)*9*x/10+x/10 < b*b*F(1707,1000)
    assert 12*b+4*F(283, 100)*b*b+2*x/10 < F(349, 10000) < F(76, 100)*F(46, 1000)
    assert (2-F(76, 100)**2)**2 > 2
    assert 2*x/h < F(64, 10000)**2
    e = F(115, 1000)
    assert F(46, 1000)**2+4*(F(46, 1000)+F(64, 10000))**2 < e**2
    assert 2*x < F(45, 10000)**2
    assert (e*e/2+F(45, 10000)*F(708, 1000))/F(707, 1000) < F(14, 1000)
    assert (e*e+x+F(14, 1000)**2)/F(707, 1000) < F(2, 100)
    assert e*e+x*x+F(45, 10000)**2+F(14, 1000)**2+F(20, 1000)**2 < F(12, 100)**2
    assert F(64, 54)*F(708, 1000)**2 < F(78, 100)**2
    assert 1-F(48, 100)**2/2 > F(78, 100)
    print("Rational margin checks passed for the constant-generator exclusion.")
    j = np.arange(4)
    X = np.array([[0., 1.], [1., 0.]])
    def H(eta):
        freq = (j+eta)*pi/2
        cols = np.exp(1j*np.outer(j, freq))/2
        return (cols*freq) @ cols.conj().T
    left, right = H(0), H(.5)
    G = (left-right)/2
    total = np.kron(np.eye(2), (left+right)/2)+np.kron(X, G)
    eig, T = np.linalg.eigh(total)
    assert np.linalg.norm((T*np.exp(-1j*eig)) @ T.conj().T-np.roll(np.eye(8), 1, axis=0)) < 1.e-12
    a,b,c = [1/cos(k*pi/8) for k in [1,2,3]]
    high = (a+c+sqrt((a-c)**2+4*(a+b)**2))/2
    low = (-a-c-sqrt((a-c)**2+4*(a-b)**2))/2
    val = pi*(high-low)/16
    ev = np.linalg.eigvalsh(G)
    assert abs(val-(ev[-1]-ev[0])/2) < 1.e-12 and val < 1.40214
    print("The signed-shift exponential is the eight-cycle. Cost of the construction: %.10f" % val)


if __name__ == "__main__":
    main()
