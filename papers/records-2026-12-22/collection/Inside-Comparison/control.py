"""Reproduce Control.md with Python 3, NumPy and SciPy. No random sampling."""
from fractions import Fraction as Q
from math import comb, log, ceil, sqrt, atanh
import numpy as np
from scipy.linalg import expm
from scipy.optimize import brentq


def exposure(n, m, t, detuning=0., common=0., gains=(1., 1.)):
    x, y = gains[0]/n, gains[1]/m
    H = np.array([[0., x, y], [x, common, 0.], [y, 0., common+detuning]])
    z = expm(-1j*t*H)[1:, 0]
    ready = np.vdot(z, z).real
    assert 1.e-14 < ready <= 1.+1.e-11
    return ready, np.outer(z, z.conj())/ready


def stats(rho):
    # P(plus), then destructive-port probabilities at phases 0 and pi/2.
    return rho[0, 0].real, .5-rho[0, 1].real, .5+rho[0, 1].imag


def exposures():
    print("Conditional on ready. Equal source sizes in the detuned control.")
    print(" n m   time    detuning     ready       plus      dark0      dark90")
    target = 9/13
    delta = brentq(lambda d: exposure(3, 3, 2, d)[1][0, 0].real-target, .01, 2.5)
    for n, m, t, d in [(2,3,.7,0), (3,2,2,0), (3,3,2,0),
                       (3,3,2,delta), (3,3,.7,delta)]:
        ready, rho = exposure(n, m, t, d)
        p, a, b = stats(rho)
        print(f"{n:2d}{m:2d}  {t:5.2f}  {d:10.6f} {ready:10.6f} {p:10.6f} {a:10.6f} {b:10.6f}")
        if d == 0:
            assert abs(p - m*m/(n*n+m*m)) < 1.e-12
            assert abs(a - (n-m)**2/(2*(n*n+m*m))) < 1.e-12
        elif t == 2:
            assert abs(p-target) < 1.e-11 and a > .05
    for n, m in ((2,3), (3,2), (3,3), (7,9)):
        for t in (.1, .75, 2.9, 12.2):
            for c in (-3., 0., 1.):
                _, rho = exposure(n,m,t,common=c)
                x = np.array([m,n])
                np.testing.assert_allclose(rho,np.outer(x,x)/(m*m+n*n),atol=1.e-12)
    _, rho = exposure(2,3,2)
    erased = np.diag(np.diag(rho))
    assert stats(erased)[0] == stats(rho)[0] and stats(erased)[1] == .5
    print("2,3 fully dephased, same plus and dark0 =", *[round(x,8) for x in stats(erased)[:2]])


def bridge():
    print("\nHidden blocks, k=12. Contrast norm, C, mixedness, phase variance, deficit, TV.")
    print("TV is to the balanced count law implied by C under saturation.")
    for name,c0,c1,phase,f in [
        ("ideal",.28,-.28,0.,1.),
        ("dephased",.28,-.28,0.,0.),
        ("phase tag",.28,-.28,.5,1.),
        ("drift",.28,-.275,0.,1.)]:
        c = np.array([c0,c1])
        z = f*np.sqrt(1-c*c)*np.exp(1j*np.array([0.,phase]))
        C = np.mean(c*c)
        v = z.mean()
        q = np.mean(1-c*c-abs(z)**2)
        var = np.mean(abs(z-v)**2)
        eps = 1-C-abs(v)**2
        assert abs(q+var-eps)<1.e-14 and min(q,var,eps)>-1.e-14
        def law(b):
            p = (1+b)/2
            return np.array([comb(12,j)*p**j*(1-p)**(12-j) for j in range(13)])
        TV = np.sum(abs(law(c0)+law(c1)-law(sqrt(C))-law(-sqrt(C))))/4
        A = 2*max(eps,0)+2*sqrt(max(eps,0))
        bound = 12*A/(2*sqrt(C))+(abs(c.mean())+A/sqrt(C))/(2*sqrt(C))
        assert TV <= bound+1.e-13
        if name=="ideal":
            assert abs(eps)<1.e-14 and TV<1.e-14
        else:
            assert eps>0
        print(f"{name:10s}"+"".join(f"{max(0.,x):12.8f}" for x in (abs(v),C,q,var,eps,TV)))


def coin(odds):
    return odds/(1+odds)


def discord(p, q):
    keep = p*(1-q)+q*(1-p)
    return p*(1-q)/keep, keep


def root_series(q):
    # Mendo square-root coin. Accumulate success mass and expected input count.
    rem = 1.
    prob = used = 0.
    j = 0
    while rem > 1.e-17:
        j += 1
        used += rem
        prob += rem*q
        rem *= (1-q)*(1-1/(2*j))
    assert abs(prob-sqrt(q)) < 1.e-12 and abs(used-1/sqrt(q)) < 1.e-10
    return prob, used


def challenge():
    print("\nFixed arm efficiency ratio L. Keep = discordance with equal reference.")
    print(" n m     L    forward   reverse  reference     keep  corrected   swap-only")
    for n,m in ((2,3),(3,2),(4,5),(4,4)):
        R = Q(m*m,n*n)
        for L in (Q(1,3),Q(1),Q(9,4)):
            p, q, ref = map(coin, (L*R,L/R,L))
            out, keep = discord(p,ref)
            alt, k2 = discord(p,q)
            assert out == coin(R) and alt == coin(R*R)
            assert abs(float((p/(1-p))/(q/(1-q)))**.25-m/n) < 1.e-13
            a, u = root_series(float(alt))
            b, v = root_series(float(1-alt))
            swap = a/(a+b)
            assert abs(swap-float(out)) < 1.e-12
            assert abs((u+v)/(a+b)-float(R+1/R)) < 1.e-10
            print(f"{n:2d}{m:2d}{float(L):7.3f}" +
                  "".join(f"{float(z):10.6f}" for z in (p,q,ref,keep,out,swap)))
    # Equal components and assignment-dependent erasure counterfeit the target.
    target = Q(9,13)
    assert discord(coin(Q(9,4)),Q(1,2))[0] == target
    assert discord(coin(Q(4,9)),Q(1,2))[0] == 1-target
    print("Equal sources with retention (1,4/9) then (4/9,1) fake the 2,3 swap.")


def ratio(k,n,m):
    # Exact ratio of first outer bin to a central bin for a balanced mixture.
    j = (k+1)//2
    a, b = m*m, n*n
    def num(i):
        return comb(k,i)*(a**i*b**(k-i)+a**(k-i)*b**i)
    return Q(num(j+1),num(j))


def stress():
    print("\nAdjacent onset. N=n(n+1). Dip is neighbor/center minus one at k=N.")
    print(" n     N          dip    log-gap  prior-gap     delta-gap  ready-95")
    for n in (2,3,4,5,10,20):
        m = n+1
        N = n*m
        d = 2*log(m/n)
        delta = (2*n+1)/(2*N+1)
        for k in (N-2, N-1, N, N+1):
            assert (ratio(k,n,m)>1) == (k>=N)
        dip = ratio(N,n,m)-1
        assert dip == Q(1,2*N*(N+2))
        prior = Q(1,2*(2*N+1)*(2*n+1))
        R = Q(m*m,n*n)
        assert Q(N,N+2)*((Q(1,2)-prior)*R+(Q(1,2)+prior)/R) == 1
        g = min(d-2*atanh(1/sqrt(N+1)), 2*atanh(1/sqrt(N-1))-d)
        h = min(delta-1/sqrt(N+1), 1/sqrt(N-1)-delta)
        assert g>0 and h>0
        # Count to make the two-sided 95% Hoeffding radius < h/2.
        count = ceil(8*log(40)/h**2)
        print(f"{n:2d} {N:5d}  {float(dip):11.4g} {g:10.4g} {float(prior):10.4g} {h:13.4g} {count:13d}")
    # Compare raw equal-weight histograms with an unequal prior and label flips.
    n, m, N = 3, 4, 12
    print("\n3 versus 4, k=12. Exact binomial mixture, no sampling.")
    print(" P(B=+)   flip      left/center  right/center")
    for prior,flip in [(Q(1,2),Q(0)), (Q(51,100),Q(0)), (Q(1,2),Q(1,100))]:
        p = Q(16,25)*(1-flip)+Q(9,25)*flip
        def binmass(j):
            return comb(N,j)*(prior*p**j*(1-p)**(N-j)+(1-prior)*(1-p)**j*p**(N-j))
        left, right = binmass(5)/binmass(6), binmass(7)/binmass(6)
        assert (min(left,right)>1)==(prior==Q(1,2) and flip==0)
        print(f"{float(prior):7.3f} {float(flip):7.3f}  {float(left):14.8f}  {float(right):12.8f}")


if __name__ == "__main__":
    exposures()
    challenge()
    stress()
    bridge()
    print("PASS common detuning, dark port, false signal, gain cancellation, finite onset and contrast identity.")
