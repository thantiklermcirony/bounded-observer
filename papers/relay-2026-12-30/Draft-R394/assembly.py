"""Clock, resource and propagation checks for Assembly, Machine, Speed."""
from math import ceil, log, pi, exp, sqrt, floor, sinh, cosh, e
import numpy as np
from scipy.fft import dst
from scipy.linalg import expm, norm
from scipy.special import gammaln, jv, xlogy
from scipy.stats import binom


def clock():
    print("p C N samples max unfinished bound max image error < 1e-9")
    for p,C in [(11,4),(33,6),(60,8),(80,16),(150,24)]:
        N = 12*C*p
        x = pi*np.arange(1,N+1)/(N+1)
        w = (2/(N+1))**.5*np.sin(x)
        unfinished = []
        j = np.arange(p)
        for u in np.linspace(C*p/3,C*p,49):
            state = dst(w*np.exp(-2j*u*np.cos(x)),type=1,norm="ortho")
            assert abs(norm(state)-1) < 1.e-10
            image = (-1j)**j*(j+1)*jv(j+1,2*u)/u
            assert norm(image-state[:p]) < 1.e-9
            unfinished.append(norm(state[:p])**2)
        bound = 9/C**2 + 4*(e/6)**N/(1-1/6)
        assert max(unfinished) < bound
        print(f"{p} {C} {N} 49 {max(unfinished):.9f} {bound:.9f} True")
    # Too little space to coast. For a single completed vertex it is
    # possible to lose nearly the whole late-read probability.
    N=34
    x=pi*np.arange(1,N+1)/(N+1)
    state=dst(sqrt(2/(N+1))*np.sin(x)*np.exp(-2j*264*np.cos(x)),type=1,norm="ortho")
    print(f"Single final vertex, time 264, completed probability {abs(state[-1])**2:.8f}")


def I(q):
    return (xlogy(1+q,1+q)+xlogy(1-q,1-q))/2


def resources():
    # Worst layer at the low end by the adjacent binomial ratio.
    # log factorials approximate label counts here. Small exact counts
    # are tested separately with integer arithmetic in machine.py.
    G,q = 1.,.50
    print("s l bits cost/s support lower-price estimate/s thermal upper/s")
    for s in [256,1024,4096,16384,65536,262144,1048576,4194304]:
        l = floor(q*s/2)
        low = ceil(s/2-s**(2/3))
        assert l <= low
        c = ceil((gammaln(low-l+1)+gammaln(s-low+l+1)-gammaln(low+1)
                 -gammaln(s-low+1))/log(2))
        C = ceil(sqrt(s))
        lam = 2*G*l
        # Generous alphabet for the explicit finite command templates.
        names = 100*(s+c+2)*(l+2)
        port = 4+8*(1+2*names)*(l+1)
        overhead = (log(port)+(12*C-1)*log(7)+1)/s
        support = 1-2*binom.cdf(low-1,s,.5)
        logD = overhead+(c+1)*log(2)/s
        logZ = overhead+np.logaddexp(c*np.log1p(1/s),c*log(2)-lam)/s
        lower = lam/s*(support-9/C**2-1.e-12)-logD
        assert 0 <= logZ <= logD and lower <= G*q-I(q)+1.e-10
        print(f"{s} {l} {c} {logD:.6f} {support:.8f} {lower:.6f} {logZ:.6f}")
    print(f"limits {I(q):.7f} 1 {G*q-I(q):.7f} 0")
    print("Resource estimates assume the large shared program is amortized.")


def speed():
    rng = np.random.default_rng(394)
    counts = np.repeat(np.arange(14),[1,2]*7)
    delta = counts[:,None]-counts[None,:]
    tests = 0
    strict = 0
    for h in range(1,6):
        for _ in range(6):
            a = rng.normal(size=delta.shape)+1j*rng.normal(size=delta.shape)
            K = (a+a.conj().T)*(abs(delta)<=h)
            K /= norm(K,2)
            H = np.diag(rng.normal(size=len(K))*15)+K
            for v in [.05,.1,.3,.6,1.]:
                tilted = K*np.exp(v*delta)
                assert norm((tilted-tilted.conj().T)/(2j),2) <= sinh(h*v)+1.e-10
                for t in [.1,.4,1.2]:
                    U = expm(-1j*t*H)
                    block = U[counts>=9,:][:,counts<=3]
                    limit = exp(-6*v+t*sinh(h*v))
                    assert norm(block,2) <= limit+1.e-11
                    strict += limit < 1.
                    tests += 1
            theta = (np.arange(h)+.5)*pi/h
            xs = np.cos(theta)
            for v in [.1,.8,1.5]:
                val = 0.
                for i,x in enumerate(xs):
                    other = np.delete(xs,i)
                    term = np.prod((cosh(v)-other)/(x-other))
                    assert term*(-1)**i > 0
                    val += abs(term)/np.sin(theta[i])
                assert np.isclose(val*sinh(v),sinh(h*v))
    print(f"Propagation comparisons {tests}, nontrivial bounds {strict}")
    print("PASS: path, estimates, interpolation, tilted norms, block propagation")


if __name__ == "__main__":
    clock()
    resources()
    speed()
