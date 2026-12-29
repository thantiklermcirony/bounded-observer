"""R393 Local. Synthetic checks for the interaction-order theorem, no files read."""
from itertools import product
from math import exp, log, sqrt, cos, pi, tanh, atanh, cosh
from functools import reduce

import numpy as np
from scipy.special import gammaln, logsumexp
from scipy.optimize import brentq, minimize_scalar


def info(x):
    if abs(x) == 1:
        return log(2)
    return ((1+x)*log(1+x)+(1-x)*log(1-x))/2


def spin(n):
    j = np.arange(n+1, dtype=float)
    l = gammaln(n+1)-gammaln(j+1)-gammaln(n-j+1)-n*log(2)
    return 2*j-n, l


def price(n, beta, P):
    S, lp = spin(n)
    e = beta*n*P(S/n)
    return logsumexp(lp-e)+np.exp(lp) @ e


def cap(n, g, w):
    # The endpoints require w >= 2g. Each interior point gives an affine cap.
    assert w >= 2*g
    m = (2*np.arange(1, n)-n)/n
    return np.min((w-g*(1+m))/(1-m*m))


def stationarity(n, beta, g, a):
    s, lp = spin(n)
    logz = lp+beta*(g*s-a*s*s/n)
    return 1-np.exp(logz-logsumexp(logz)) @ (s*s/n)


def unconstrained(n, beta, g):
    b = 1.
    while stationarity(n,beta,g,b) < 0:
        b *= 2
    return brentq(lambda a: stationarity(n,beta,g,a),0,b,xtol=2e-14)


def projections():
    # Random Hermitian 2-body model including noncommuting terms.
    rng = np.random.default_rng(393)
    X = np.array([[0,1],[1,0]],dtype=complex)
    Z = np.diag([1.,-1.])
    I = np.eye(2)
    P = [I,X,1j*X@Z,Z]
    n = 4
    h = np.zeros((2**n,2**n),dtype=complex)
    r2 = np.zeros(n)
    rates = np.zeros(n)
    for ix in product(range(4),repeat=n):
        support = np.flatnonzero(ix)
        if not (0 < len(support) <= 2):
            continue
        coeff = rng.standard_normal()/5
        h += coeff*reduce(np.kron,[P[j] for j in ix])
        r2[support] += coeff**2
        if len(support) == 1 and ix[support[0]] == 2:
            rates[support] = -coeff
    energies,U = np.linalg.eigh(h)
    W = np.ptp(energies)
    gaps = energies[None,:]-energies[:,None]
    T, g = 1.7, 0.5
    eps = []
    for j in range(n):
        Q = reduce(np.kron, [((Z+1j*X)/sqrt(2)) if i == j else I for i in range(n)])
        wt = abs(U.conj().T@Q@U)**2 / (2**n)
        assert abs(wt.sum()-1) < 2e-14
        assert abs((wt*gaps).sum()-2*rates[j]) < 3e-13
        assert (wt*gaps**2).sum() <= 4*r2[j]+1e-13
        err = (wt*(1-np.sinc((gaps-2*g)*T/pi))).sum()
        assert abs(g-rates[j]) <= sqrt(7*err)*(sqrt(r2[j])+g+1/(2*T))
        # Weak-generator identity with an imaginary bias on the other sites.
        M = reduce(np.kron, [(I-1j*P[2]/sqrt(n)) if i != j else I for i in range(n)])
        Yj = reduce(np.kron, [P[2] if i == j else I for i in range(n)])
        R = h@Q-Q@h+2*g*Q
        lhs = np.trace((Q@M).conj().T@R)/2**n
        rhs = 2*(g+np.trace(M.conj().T@Yj@h)/2**n)
        assert abs(lhs-rhs)<1e-13
        eps.append(err)
    assert sum(np.sqrt(r2)) <= 6*W
    print("noncommuting n=4  sum r = %.8f, width = %.8f, mean error = %.8f"
          % (sum(np.sqrt(r2)),W,np.mean(eps)))
    # Exact mask/cube average of first-order energy gain, reconstructed from H.
    coeffs = {}
    for ix in product(range(4),repeat=n):
        if not (0 < np.count_nonzero(ix) <= 2):
            continue
        word = reduce(np.kron, [P[j] for j in ix])
        coeffs[ix] = (np.trace(word@h)/(2**n)).real
    cube = list(product([-1,1],repeat=3))
    gain = 0.
    for mask in product(range(2),repeat=n):
        a, b = np.flatnonzero(mask),np.flatnonzero(np.logical_not(mask))
        if not len(a):
            continue
        vectors = np.zeros((8**len(b),n,3))
        if len(b):
            vectors[:,b,:] = np.array(list(product(cube,repeat=len(b))))/sqrt(3)
        for i in a:
            ell = np.zeros((len(vectors),3))
            for ix,c in coeffs.items():
                if ix[i]:
                    term = c
                    for j,t in enumerate(ix):
                        if j != i and t:
                            term = term * vectors[:,j,t-1]
                    ell[:,ix[i]-1] += term
            gain += np.linalg.norm(ell,axis=1).mean()/2**n
    assert sum(np.sqrt(r2))/12 <= gain <= W/2
    print("field check   sum r /12 = %.8f, gain = %.8f, W/2 = %.8f"
          % (sum(np.sqrt(r2))/12,gain,W/2))


def main():
    projections()
    g,beta,w = .5,1.,1.25
    a0 = unconstrained(2,beta,g)
    assert abs(a0-atanh(tanh(beta*g)**2)/beta)<1e-13
    print("n=2 unconstrained coupling = %.9f" % a0)
    a = (w-g+sqrt(w*(w-2*g)))/2
    m = brentq(lambda x: atanh(x)+2*beta*a*x-beta*g,0,1-1e-14)
    limit = beta*(g*m-a*m*m)-info(m)
    print("pair width %.5f  a = %.9f, m = %.9f, C/n limit = %.9f, independent = %.9f"
          % (w,a,m,limit,log(cosh(beta*g))))
    P3 = lambda x: -g*x+4*g*x**3/3
    m3 = brentq(lambda x: atanh(x)-beta*g*(1-4*x*x),0,.5)
    limit3 = -beta*P3(m3)-info(m3)
    u = np.linspace(-1,1,10001)
    assert abs(np.ptp(P3(u))-2*g/3)<1e-13
    assert (-beta*P3(u)-np.array([info(x) for x in u])).max() < limit3+1e-12
    print("cubic width %.9f  C/n limit = %.9f" % (2*g/3,limit3))
    print("n   a_cap   a_free/sqrt(n)   C_cap/n   C_free/sqrt(n)   C_cubic/n")
    for n in (16,64,256,1024,4096,16384):
        free = unconstrained(n,beta,g)
        a_n = cap(n,g,w)
        assert free > a_n and a_n >= a-1e-11
        s = spin(n)[0]/n
        assert abs(np.ptp(-g*s+a_n*s*s)-w)<1e-12
        val = lambda x: price(n,beta,lambda m:-g*m+x*m*m)
        p = val(a_n)
        if n <= 256:
            check = minimize_scalar(val,bounds=(-a_n,a_n),method="bounded",
                                    options={"xatol":1e-12})
            assert check.success and abs(check.fun-p)<n*1e-7
        vals = [a_n,free/sqrt(n),p/n,val(free)/sqrt(n),price(n,beta,P3)/n]
        print("%5d " % n + " ".join("%.8f"%x for x in vals))
    assert abs(vals[2]-limit)<1e-4 and abs(vals[4]-limit3)<1e-4
    assert abs(vals[1]-g/2)<.01 and abs(vals[3]-beta*g)<.05
    n,t,d = 256,3*pi,.8
    a_n = cap(n,g,w)
    # Exact tracial average by enumerating the binomial law and by factorization.
    s,l = spin(n-1)
    gaps = 2*g-4*a_n*s/n
    z = np.exp(l) @ np.exp(1j*t*gaps)
    pair = cos(4*a_n*t/n)**(n-1)
    assert abs(z+pair)<1e-12
    alt_w = w-d/sqrt(n)
    alt = (alt_w-g+sqrt(alt_w*(alt_w-2*g)))/2
    dimers = cos(4*alt*t/n)**(n-2)*cos(4*alt*t/n+2*d*t/sqrt(n))
    print("finite n=256, t=3pi   -B  pair %.9f  independent 1  dimer %.9f"
          % (pair,dimers))
    delta = .02+.01*(2*g+4*a_n)
    risk_ind = exp(-256*(1-delta-.65)**2/2)
    risk_pair = exp(-256*(.65-pair-delta)**2/2)
    assert pair+delta<.65<1-delta
    print("bias <= %.9f  independent error <= %.8g  pair error <= %.8g"
          % (delta,risk_ind,risk_pair))
    print("n   cubic demodulated at t=n/10, real and imaginary parts")
    for n in (64,1024,16384):
        s, l = spin(n-1)
        z = np.exp(l) @ np.exp(-1j*8*g*(s*s+1/3)/(10*n))
        print("%5d %.9f %.9f"%(n,z.real,z.imag))
    z0 = (1+1j*16*g/10)**(-.5)
    print("limit %.9f %.9f"%(z0.real,z0.imag))
    assert abs(z-z0)<1e-4
    print("window T=1, n times pair error, n^2 times cubic error")
    for n in (64,1024,16384):
        s,l = spin(n-1)
        d2 = -4*a*s/n
        d3 = -8*g*(s*s+1/3)/(n*n)
        # Taylor control avoids subtracting nearly equal floating values.
        def deficit(z):
            return np.where(abs(z)<.01,z*z*(1/6-z*z*(1/120-z*z/5040)),
                            1-np.sinc(z/pi))
        x,y = n*(np.exp(l) @ deficit(d2)), n*n*(np.exp(l) @ deficit(d3))
        print("%5d %.8f %.8f"%(n,x,y))
    print("limit %.8f %.8f"%(8*a*a/3,32*g*g))
    assert abs(x-8*a*a/3)<.001 and abs(y-32*g*g)<.01


if __name__ == "__main__":
    main()
