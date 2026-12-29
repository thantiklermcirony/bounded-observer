"""Synthetic checks for Fluctuations.md. No fresh starts within a trial."""
from math import comb, cos, exp, log, pi, sin, sqrt
from itertools import product
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.special import ndtr


def binom(n, u):
    return np.array([comb(n, i)*u**i*(1-u)**(n-i) for i in range(n+1)])


def leakage(d, eta, G):
    b = 2*eta/G
    return 1. if d <= b else exp(-d*log(d/b)+d-b)


def reduced(n, k, p, theta, a, eta=1., G=1.):
    # Index of terminal reader histogram is the number of its plus signs.
    j = eta/k
    r = (1+p)/2
    w = sin(theta)**2
    ref = np.convolve(binom(k, (1+p*(1-w))/2), binom(n-k,r))
    rival = np.zeros(k+1)
    wrong = np.zeros(5)
    ds = np.arange(1,6,dtype=float)
    for m, wm in enumerate(binom(k,.5)):             # opposite active signs
        for h, wh in enumerate(binom(k-m,r)):       # frozen active ++ pairs
            for g, wg in enumerate(binom(n-k,.5)):  # idle source plus signs
                B = 2*h-(k-m)+2*g-(n-k)
                for l in range(m//2+1):
                    mult = comb(m,l)-(comb(m,l-1) if l else 0)
                    d = m-2*l
                    x = np.arange(d+1)
                    V = G*np.maximum(abs(B+2*x-d)-a,0.)
                    init = (wm*wh*wg*mult)*(1-r)**(x+l)*r**(m-x-l)
                    if not init.any():
                        continue
                    if d == 0:
                        trans = np.ones((1,1))
                    else:
                        off = j*np.sqrt(x[1:]*(d-x[1:]+1))
                        vals, vecs = eigh_tridiagonal(V, off)
                        U = (vecs*np.exp(-1j*theta/j*vals)) @ vecs.T
                        trans = abs(U)**2
                    rival[h+m-l-x] += trans @ init
                    joint = trans*init[None,:]
                    gain = (V[:,None]-V[None,:])/G
                    wrong += [joint[gain>u].sum() for u in ds]
    rival = np.convolve(rival, binom(n-k,r))
    assert abs(rival.sum()-1)<2e-10
    assert np.all(wrong <= np.array([leakage(d,eta,G) for d in ds])+1e-10)
    return ref, rival


def direct(n, k, p, theta, a, eta=1., G=1.):
    # Full word basis, only for n <= 4. The commuting common field drops out.
    j = eta/k
    words = np.array(list(product([1,-1], repeat=2*n)))
    S, R = words[:,:n], words[:,n:]
    V = G*np.maximum(abs(S.sum(axis=1))-a,0.)
    H = np.diag(V)
    for i in range(k):
        x = np.flatnonzero(S[:,i]!=R[:,i])
        H[x, x^((1<<(2*n-1-i))+(1<<(n-1-i)))] = j
    vals, vecs = np.linalg.eigh(H)
    U = (vecs*np.exp(-1j*theta/j*vals)) @ vecs.T
    prob = abs(U)**2 @ (np.prod((1+p*R)/2,axis=1)/2**n)
    return np.bincount((R>0).sum(axis=1),weights=prob,minlength=n+1)


def main():
    num = 0
    for n in range(1,5):
        for k in sorted({1,n}):
            for p in [.6,1.]:
                for theta in [.72,pi/2]:
                    a = k*p*sin(theta)**2
                    ref, rival = reduced(n,k,p,theta,a)
                    assert np.max(abs(rival-direct(n,k,p,theta,a)))<1.e-10
                    assert np.max(abs(ref-reduced(n,k,p,theta,n)[1]))<1.e-10
                    num += 1
    print(f"{num} full word checks matched spin blocks and reference histograms")
    print("One launch. n k p angle cut  threshold_TV  histogram_TV")
    for n,k,p,theta in [(12,7,.6,1.16556),(24,24,.6,1.16556),
                         (24,24,.6,pi/2),(24,24,1.,1.16556)]:
        for z in [-1.,0.,1.]:
            a = min(n,max(0,k*p*sin(theta)**2+z*sqrt(n)))
            ref,rival = reduced(n,k,p,theta,a)
            diff = rival-ref
            threshold = max(0.,np.max(np.cumsum(diff[::-1])))
            tv = np.sum(abs(diff))/2
            assert threshold < tv+1e-10
            print(f"{n:2} {k:2} {p:.1f} {theta:.5f} {a:8.4f} {threshold:.7f} {tv:.7f}")
    print("At equality: active fraction, p, angle, optimal y in Gaussian bound, TV floor")
    for f,p,theta in [(.5,.6,1.16556),(1.,.6,1.16556),(1.,.6,pi/2),(1.,1.,1.16556)]:
        M = 2-p*p
        R = (1-f)*(1-p*p)+f*(1-p*p*cos(theta)**4)
        y = sqrt(M*R*log(M/R)/(M-R))
        floor = ndtr(y/sqrt(R))-ndtr(y/sqrt(M))
        print(f"{f:.1f} {p:.1f} {theta:.5f} {y:.7f} {floor:.7f}")
    n,p,theta = 16384,.6,1.16556
    d = .20*n
    miss = exp(-d*d/(32*n))
    false = exp(-d*d/(64*n))+2*miss+leakage(d/4,1.,1.)
    assert 0 < d < n*p*sin(theta)**2
    print(f"n={n}, gap={d:.1f}, analytic error bounds: ref {miss:.5e}, cut {false:.5e}")


if __name__ == "__main__":
    main()
