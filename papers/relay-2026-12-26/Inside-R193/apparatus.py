"""R193. An inelastic recoil record in a supplied two-speed scalar field model.

No measured data. The polynomial and sign tests use rational arithmetic.
The conditional averages use the leading scattering weight. All momenta are
components in the laboratory calibration, with neither boosts nor a universal
limiting speed assumed for the collision.
"""
from fractions import Fraction as F
from math import sqrt, log, isqrt
import numpy as np


def polynomial(u):
    y = (u*u + 46*u + 12)**2 - 768*u*(u+4)
    assert y == u**4 + 92*u**3 + 1372*u*u - 1968*u + 144
    return y


def root(lo, hi):
    fa, fb = polynomial(lo), polynomial(hi)
    assert fa*fb < 0
    for _ in range(100):
        x = (lo+hi)/2
        if polynomial(x)*fa <= 0:
            hi = x
        else:
            lo = x
    assert hi-lo < F(1,10**28)
    return float((hi+lo)/2)


def check(lhs, rhs):
    assert np.max(abs(np.array(lhs)-np.array(rhs))) < 2e-11


def boost(n, t, speed):
    c,h = np.cosh(t),np.sinh(t)
    M = np.eye(4)
    M[0,0] = c
    M[0,1:] = speed*h*n
    M[1:,0] = h*n/speed
    M[1:,1:] += (c-1)*np.outer(n,n)
    return M


def threshold():
    # Outward rational enclosures of all square roots. Given x, the integer
    # square root below is the floor of 10^12 sqrt(x).
    def bracket(x):
        scale = 10**12
        k = isqrt((x*scale**2)//1)
        lo,hi = F(k,scale),F(k+1,scale)
        assert 0 <= lo and lo**2 <= x < hi**2
        return lo,hi
    K, beta, C = F(5,2), F(17,20), F(4,3)
    e0,e1 = bracket(9+C*K*K)
    a0,a1 = bracket(1/(1-beta**2))
    b0,b1 = bracket(1/(1-beta**2/C))
    # Convex support bound excludes every outgoing split at rest.
    deficit = K/2+bracket(F(3))[0]+F(13,4)-2-e1
    assert deficit > F(68,1000)
    vals = [(2*a+b*(e-beta*K), -2*a*beta+b*(K-beta*e/C))
            for a in (a0,a1) for b in (b0,b1) for e in (e0,e1)]
    # Both functions are separately affine, so the box corners enclose them.
    E = min(z[0] for z in vals)
    assert max(z[0] for z in vals)<7
    recoil = max(abs(z[1]+F(3,2)) for z in vals)
    surplus = E-F(5,2)-bracket(13+C*recoil**2)[1]
    assert surplus > F(54,1000)
    print(f"Bit-only test. Certified deficit > 0.068, available surplus > 0.054.")
    print(f"Outward bounds before display rounding {float(deficit):.9f}, {float(surplus):.9f}.")


def main():
    a,b = root(F(3,40),F(1)),root(F(1),F(4,3))
    assert F(13) < (F(5)-F(4,3))**2
    low,high = 9+4*a,9+4*b
    d = 1/low-1/high
    z = log(high/low)
    U = (z-9*d)/(4*d)
    U2 = (high-low-18*z+81*d)/(16*d)
    W = (U2+46*U+12)/(16*sqrt(3))
    print(f"Click support u = [{a:.9f}, {b:.9f}].")
    print(f"Leading conditional mean energy {U:.9f}, longitudinal momentum {W:.9f}.")

    # Four launches, 32 radial nodes, 12 azimuths. Reconstruct both external
    # energy shells and the exchanged matrix element directly from the momenta.
    tetra = np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])/sqrt(3)
    X,gw = np.polynomial.legendre.leggauss(32)
    q_columns = []
    for n in tetra:
        K = 2*sqrt(3)*n
        e1 = np.cross(n,[1.,0.,0.])
        e1 /= np.linalg.norm(e1)
        e2 = np.cross(n,e1)
        samples, weights = [],[]
        for x,w in zip(X,gw):
            u = (a+b)/2 + (b-a)*x/2
            parallel = (u*u+46*u+12)/(16*sqrt(3))
            transverse = sqrt(u*(u+4)-parallel**2)
            for angle in np.arange(12)*np.pi/6:
                v = parallel*n+transverse*(np.cos(angle)*e1+np.sin(angle)*e2)
                EA = sqrt(4+v@v)
                EB = sqrt(13+(4/3)*((K-v)@(K-v)))
                check([EA,EB],[2+u,5-u])
                gain = np.r_[EA-2,v]
                loss = np.r_[5-EB,K-(K-v)]
                check(gain,loss)
                pole = gain[0]**2 - v@v - 9
                check(pole,-9-4*u)
                weights.append(w/pole**2)
                samples.append(gain)
        mean = np.average(samples,axis=0,weights=weights)
        check(mean,np.r_[U,W*n])
        q_columns.append(mean)
    Q = np.array(q_columns).T
    check(Q@Q.T,np.diag([4*U**2]+[4*W**2/3]*3))
    sig = np.linalg.svd(Q,compute_uv=False)[-1]
    assert sig>1.16
    print(f"1536 on-shell quadrature samples, four mean transfers. Smallest singular value {sig:.9f}.")

    # Every future B-isometry satisfies the analytical bound in the note.
    # Include the minimizing image of e0 to check that this witness is sharp.
    x = np.array([1.,0.,0.])
    T = boost(x,log(2),1)
    G = np.diag([1.,-4/3,-4/3,-4/3])
    Ze = np.array([1.25,-1.,0.,0.])
    margin = sqrt(13)/4-13/16
    same = Ze@(T-T)@Q
    check(same,0)
    rng = np.random.default_rng(1934)
    for j in range(301):
        if j==0:
            n,t = x,np.arctanh((3/5)*sqrt(4/3))
        else:
            n = rng.normal(size=3)
            n /= np.linalg.norm(n)
            t = rng.uniform(-1.8,1.8)
        R = boost(n,t,sqrt(4/3))
        check(R.T@G@R,G)
        error = (R-T)@Q
        score = np.mean(Ze@error)
        if j==0:
            check(score,U*margin)
        assert score>=U*margin-2e-11
        # If an unreported store were allowed to pay the discrepancy,
        # the measured two-sector balance would no longer identify the maps.
        store = -error
        check((R@Q+store)-T@Q,0)
    print(f"301 frame comparisons. Sharp mean score {U*margin:.9f}, common-map score 0.")
    print(f"Acceptance-independent bound for balanced rotations > {3*margin/40:.9f} (rounded).")
    print("An unrestricted third transfer can cancel the score algebraically.")
    threshold()


if __name__ == "__main__":
    main()
