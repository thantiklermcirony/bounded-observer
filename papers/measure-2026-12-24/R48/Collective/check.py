"""Collective R48 checks. Python + NumPy. Run without -O."""
from fractions import Fraction as F
from math import ceil, comb, exp, log, sqrt
import numpy as np

if not __debug__:
    raise RuntimeError('Assertions required')


def constants():
    # Rational slack in the analytic bounds.
    c, u, v = F(9,20), F(9,25), F(33,32)
    assert F(16,27)**3 > c*c
    assert (F(8,3)-u)**2 < F(16,3)
    assert 1-u*u/8 > F(49,50)
    assert F(4,5)*c*F(49,50)-u/10 > F(3,10)
    assert (F(3,20)-u/4)/2 >= F(3,100)
    slope = F(4,5)*(F(49,50)*c-u*u*v/4)-F(2,5)*u*v/2
    assert slope == F('0.25182') and slope > F(1,4)
    assert u*u < F(1,5)
    assert F('1.32') < F(4,3) and F('.12')/2+(6+u)/5 < F(4,3)
    print('Rational slack checked. Lower bound for N dW/dt divided by B = %.5f.' % slope)


def nodes(order):
    x,w = np.polynomial.legendre.leggauss(order)
    return (1+x)/2,w/2


Q1,Q2 = nodes(40),nodes(56)


def kernel(zf):
    def primitive(r):
        return r**3/3-2*r-1/r
    return primitive(sqrt(3))-primitive(sqrt(1+2*zf))


def h(x,z,lam):
    return np.sqrt(1+2*z+2*x*z**2+lam*z**4*(x-.5)**2/(1+z)**2)


def binom(n):
    # Exact integer coefficients, followed by one floating conversion.
    p = np.empty(n+1)
    a = 1
    for i in range(n+1):
        p[i] = a/(1 << n)
        a = a*(n-i)//(i+1)
    assert abs(p.sum()-1) < 5e-15
    return p


def pair(n,zf,lam):
    # Cell increment by subtracting adjacent squares, never large phases.
    z,w = Q1
    z,w = zf+(1-zf)*z,(1-zf)*w
    x = np.arange(n)[:,None]/n
    y = x+1/n
    delta = (4*(2+lam*(x+y-1)*(z/(1+z))**2)/(h(x,z,lam)+h(y,z,lam)))@w
    r = delta - 4*log(2/(1+zf))
    a,b = r[:-1],r[1:]
    p = binom(n-2)
    yy = p@np.sin((a+b)/2)**2
    yz = p@(np.sin(b)-np.sin(a))/2
    W = 1-.4*yy-1.6*yz
    mu = binom(n-1)@np.cos(r)
    return mu, 1+(n-1)*(yy+4*yz)/5, W


def amplitudes(n,zf,lam):
    # Independent quadrature of the relative action at each population vs zero.
    z,w = Q2
    z,w = zf+(1-zf)*z,(1-zf)*w
    k = np.arange(n+1)
    x = k[:,None]/n
    phase = 4*n*(x*(2+lam*(x-1)*(z/(1+z))**2)/(h(x,z,lam)+h(0,z,lam)))@w
    phase -= 4*k*log(2/(1+zf))
    psi = np.sqrt(binom(n))*np.exp(-1j*phase)
    return psi


def matrices(n):
    # Tridiagonal sums of local signed observables in the symmetric basis.
    k = np.arange(n+1)
    off = np.sqrt((n-k[:-1])*(1+k[:-1]))
    def sx(v):
        return np.r_[off*v[1:],0]+np.r_[0,off*v[:-1]]
    def sp(v):
        return (2*(2*k-n)*v+1j*(np.r_[off*v[1:],0]-np.r_[0,off*v[:-1]]))/sqrt(5)
    return sx,sp


def moments(n,psi):
    sx,sp = matrices(n)
    mu = np.vdot(psi,sx(psi)).real/n
    p = sp(psi)
    V = np.vdot(p,p).real/n
    pp = sp(p)
    fourth = np.vdot(pp,pp).real/n**2
    return mu,V,fourth


def grid():
    count,err,peak,min_gap,min_slope = 0,0.,0.,100.,100.
    for n in (2,3,4,8,16,64,257,1024):
        for zf in (0,.25,.8,.95):
            B = kernel(zf)
            last = None
            for t in np.linspace(0,1,21):
                mu,v,W = pair(n,zf,1-t)
                a,b,fourth = moments(n,amplitudes(n,zf,1-t))
                err = max(err,abs(mu-a),abs(v-b),abs(1-(n-1)*(W-1)/2-v))
                assert fourth < 32/3
                peak = max(peak,fourth)
                if last is not None:
                    slope = (last-v)*20/B
                    gap = (2*mu-1-v)/(t*B)
                    assert slope > 1/16 and gap > .03 and W-1 > .3*t*B/n
                    min_gap,min_slope = min(gap,min_gap),min(slope,min_slope)
                last = v
                count += 1
    assert err < 1e-9
    print('%d comparisons against symmetric-state amplitudes, discrepancy < 1e-9.'%count)
    print('Minimum (2 mu - 1 - V)/q %.8f, minimum secant of V vs lambda divided by B %.8f.'%
          (min_gap,min_slope))
    print('Largest fourth moment divided by N squared %.8f.'%peak)
    print('N   z_f  lambda       mu           V          W        2 mu - 1 - V')
    for n,zf,lam in ((2,0,0),(64,0,0),(1024,0,0),(64,.25,0),(64,.25,.5),
                     (64,.25,1),(64,.8,0),(64,.95,0)):
        mu,v,W = pair(n,zf,lam)
        print('%4d %.2f %.2f   %.9f %.9f %.9f %.9f'%(n,zf,lam,mu,v,W,2*mu-1-v))


def distribution(n,psi,axis):
    mat = np.column_stack([axis(x) for x in np.eye(n+1)])
    assert np.linalg.norm(mat-mat.conj().T)<1e-12
    vals,Q = np.linalg.eigh(mat)
    labels = np.arange(-n,n+1,2)
    assert max(abs(vals-labels)) < 1e-10
    p = abs(Q.conj().T@psi)**2
    assert abs(p.sum()-1) < 1e-12
    return labels,p/p.sum()


def illustration():
    # Actual probability laws of the two signed sums, then a seeded sample.
    n,zf,lam = 64,.25,.5
    psi = amplitudes(n,zf,lam)
    sx,sp = matrices(n)
    x,px = distribution(n,psi,sx)
    p,pp = distribution(n,psi,sp)
    mu,v,f = moments(n,psi)
    assert abs(px@(x/n)-mu) < 1e-12
    assert abs(pp@(p**2/n)-v) < 1e-12
    assert abs(pp@(p**4/n**2)-f) < 1e-11
    rng = np.random.default_rng(4813)
    m = 100000
    xs = rng.choice(x,m,p=px)/n
    vs = rng.choice(p,m,p=pp)**2/n
    lo,hi = 0.,1.
    for _ in range(32):
        mid = (lo+hi)/2
        if pair(n,zf,mid)[1] < vs.mean():
            lo = mid
        else:
            hi = mid
    print('Simulated %d fresh preparations per axis at N=64, z_f=.25, lambda=.5.'%m)
    print('Sample mu %.7f, V %.7f, inverted lambda %.7f.'%(xs.mean(),vs.mean(),(lo+hi)/2))
    print('Illustrative draw only. No observed data or confidence claim.')


def sample_bounds():
    L = 64
    a = sqrt(L)-3
    bias = 4*(1+3/a)*exp(-a*a/2)
    gap = .03*kernel(0)
    m = ceil(8*(L+4)*log(20)/(gap-bias)**2)
    assert bias < 2.39e-5 and m < 14300000
    print('Clip %d, bias bound %.10f, conservative 5%%-each test at lambda=0,z_f=0: %d pairs.'%
          (L,bias,m))


if __name__=='__main__':
    constants()
    grid()
    illustration()
    sample_bounds()
