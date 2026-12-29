"""R392. Synthetic calibration, thermal gaps and reusable quarter-period probes."""
from itertools import product
from math import cosh, log, pi, sin, tanh

import numpy as np


X = np.array([[0., 1.], [1., 0.]], complex)
Y = np.array([[0., -1j], [1j, 0.]], complex)
Z = np.diag([1., -1.]).astype(complex)


def test(a, b, tol=2e-11):
    assert np.max(np.abs(np.asarray(a)-np.asarray(b))) < tol


def func(h, f):
    e, u = np.linalg.eigh(h)
    return (u*f(e)) @ u.conj().T


def unitary(h, t):
    return func(h, lambda e: np.exp(-1j*t*e))


def thermal(h, beta):
    z = func(h, lambda e: np.exp(-beta*e))
    return z/np.trace(z).real


def kl(rho, tau):
    return np.trace(rho @ (func(rho, np.log)-func(tau, np.log))).real


def contrast(h, x, z, rho, t):
    u = unitary(h, t)
    v = u.conj().T
    return .5*np.trace(rho @ (x@v@z@u-z@v@x@u)).real


def spectrum(e, p, q, h, beta, t):
    # Energy basis, common calibration diagonal in that basis.
    u = np.exp(-beta*e)
    u = u/u.sum()
    weights = p[:, None]*abs(q)**2
    hot = (u[:, None]+u[None, :])*abs(q)**2/2
    delta = np.abs(e[:, None]-e[None, :])
    active = weights > 0
    test(weights.sum(), 1.)
    test(weights, weights.T)
    test(hot.sum(), 1.)
    relative = np.sum(weights[active]*np.log(weights[active]/hot[active]))
    price = np.sum(weights*np.log(np.cosh(.5*beta*delta)))
    test(np.sum(p*np.log(p/u)), relative+price)
    current = .5*np.sum(hot*delta*np.tanh(.5*beta*delta))
    g = thermal(h, beta)
    test(current, .5*np.trace(h @ (q@g@q-g)).real)
    v = unitary(h, t)
    for a, w in ((np.diag(p), weights), (g, hot)):
        test(np.sum(w*np.cos(t*delta)), np.trace(a@q@v.conj().T@q@v).real)
    return weights, current


def verify_spectral():
    rng = np.random.default_rng(392)
    for d in range(2, 12):
        for _ in range(12):
            e = rng.normal(size=d)
            h = np.diag(e)
            t, beta = rng.uniform(.1, 2., 2)
            p = np.ones(d)/d
            x, z = [random_sign(rng, d) for _ in range(2)]
            wx, _ = spectrum(e, p, x, h, beta, t)
            wz, _ = spectrum(e, p, z, h, beta, t)
            c = contrast(h, x, z, np.diag(p), t)
            s = 1 if c >= 0 else -1
            nu = p[:, None]*abs((z+1j*s*x)/np.sqrt(2))**2
            r = t*(e[None, :]-e[:, None])
            test(nu.sum(), 1.)
            test(nu+nu.T, wx+wz)
            test(np.sum(nu*np.sin(r)), abs(c))
            assert kl(np.diag(p), thermal(h,beta))+1e-10 >= log(cosh(.5*beta*np.arcsin(abs(c))/t))
    print("120 random stationary sign pairs. Spectral split, signed response, heat and bound agree.")


def random_sign(rng,d):
    v = rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
    u = np.linalg.qr(v)[0]
    return (u*np.where(np.arange(d)%2, 1., -1.)) @ u.conj().T


def full_curve(beta):
    rates = np.array([-3.2, -.75, 0., .75, 2.1])
    m = np.array([.14,.05,.13,.27,.41])
    offset = -np.log(m/(2*np.cosh(beta*rates/2)))/beta
    h = np.kron(np.diag(offset),np.eye(2))-.5*np.kron(np.diag(rates),Y)
    rho = np.kron(np.diag(m),np.eye(2)/2)
    x, z = (np.kron(np.eye(len(m)),q) for q in (X,Z))
    cost = kl(rho,thermal(h,beta))
    test(cost, m@np.log(np.cosh(.5*beta*rates)))
    for t in np.linspace(0,7,41):
        u = unitary(h,t)
        expected = m@np.exp(1j*rates*t)
        for q in (x,z):
            test(np.trace(rho@q@u.conj().T@q@u).real,expected.real)
        test(contrast(h,x,z,rho,t),expected.imag)
    print("Five signed frequencies, 41 waits. Minimum setup beta F_excess %.9f." % cost)


def models(w):
    h = -.5*w*Y
    e = w*(np.arange(4)-1.5)
    b = np.exp(1j*pi/4)*np.roll(np.eye(4), -1, axis=0)
    x = (b-b.conj().T)/(1j*np.sqrt(2))
    z = (b+b.conj().T)/np.sqrt(2)
    test(x@x, np.eye(4))
    test(z@z, np.eye(4))
    test(x@z,z@x)
    # On the commuting apparatus find permutations of label pairs that
    # preserve the measured sign and flip the other one.
    labels = np.linalg.eigh(2*x+z)[1]
    pairs = [tuple(int(round((a.conj().T@q@a).real)) for q in (x,z))
             for a in labels.T]
    flips = []
    for k in (0,1):
        swap = np.zeros((4,4))
        for j,pair in enumerate(pairs):
            new = list(pair)
            new[1-k] *= -1
            swap[pairs.index(tuple(new)),j] = 1
        flips.append(labels @ swap @ labels.conj().T)
    return [(h,(X,Z),(np.eye(2),)*2), (np.diag(e),(x,z),flips)]


def sequence_check(machine, t):
    h, axes, flips = machine
    eye = np.eye(len(h))
    start = eye/len(h)
    ops = {}
    for k in range(2):
        for s in (-1,1):
            proj = (eye+s*axes[k])/2
            ops[k,s] = (proj,flips[k]@proj)
    def read(a,k,s):
        return sum(v@a@v.conj().T for v in ops[k,s])/2
    for k in (0,1):
        test(sum(read(start,k,s) for s in (-1,1)),start)
    u = [unitary(h,m*t) for m in range(4)]
    stats = []
    for a,b,c,i,j in product(range(2),range(2),range(2),range(4),range(4)):
        post = 0
        for r,s,v in product((-1,1), repeat=3):
            one = read(start,a,r)
            two = read(u[i]@one@u[i].conj().T,b,s)
            three = read(u[j]@two@u[j].conj().T,c,v)
            stats.append(np.trace(three).real)
            post += three
        test(post,start)
    return np.array(stats)


def main():
    verify_spectral()
    beta = .8
    full_curve(beta)
    t = 1.
    w = pi/(2*t)
    real, rival = models(w)
    a = sequence_check(real,t)
    b = sequence_check(rival,t)
    test(a,b)
    print(len(a),"joint probabilities agree on the quarter-period grid, both sources restored on average.")
    prices = []
    for h,(x,z),_ in (real, rival):
        rho = np.eye(len(h))/len(h)
        price = kl(rho,thermal(h,beta))
        prices.append(price)
        at = contrast(h,x,z,rho,t)
        half = contrast(h,x,z,rho,.5*t)
        test(at,1.)
        print("dim %d, A(t) %.6f, A(t/2) %.6f, setup beta F_excess %.9f" %
              (len(h),at,half,price))
    test(prices[0],log(cosh(beta*w/2)))
    test(prices[1]-prices[0],log(cosh(beta*w)))
    for v in (.07,.2,.6,1.,1.3,pi/2):
        h = -.5*v/t*Y
        test(contrast(h,X,Z,np.eye(2)/2,t),sin(v))
        test(kl(np.eye(2)/2,thermal(h,beta)),log(cosh(.5*beta*v/t)))
    print("Six optimal qubits attain the sharp unrestricted price.")
    # One Lüders heat measurement recovers beta, then the orientation weight.
    mixed = .72
    e = np.array([-1.,1.,1.,-1.])
    offsets = np.repeat(-np.log([mixed,1-mixed])/beta,2)
    h = np.diag(e+offsets)
    tau = thermal(h,beta)
    q = np.kron(np.eye(2),X)
    gain = .5*np.trace(h@(q@tau@q-tau)).real
    recovered = np.arctanh(gain)
    m = np.trace(tau@np.kron(np.eye(2),Z)).real
    weight = .5*(1+m/np.tanh(recovered))
    test([recovered,weight],[beta,mixed])
    print("Two levels with hidden signs. Heat %.8f, inferred beta %.6f, weight %.6f." %
          (gain,recovered,weight))


if __name__ == "__main__":
    main()
