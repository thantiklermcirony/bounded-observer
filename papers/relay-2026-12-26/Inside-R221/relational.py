"""Internal clocks, unknown read times, R221. Deterministic numerical checks."""
from math import ceil, exp, pi, sin, sqrt
import numpy as np
from scipy.integrate import quad
from scipy.special import ndtr

def mass_window(N,p):
    j = int((N+1)*p)
    w = ceil(10*sqrt(N*p*(1-p)))
    assert 0 < j-w < j+w < N
    k = np.arange(j-w, j+w+1, dtype=np.float64)
    up = (N-k[w:-1])/(k[w:-1]+1)*p/(1-p)
    down = k[1:w+1][::-1]/(N+1-k[1:w+1][::-1])*(1-p)/p
    mass = np.r_[np.cumprod(down)[::-1], 1., np.cumprod(up)]
    omitted = (mass[0]/(1-down[-1])+mass[-1]/(1-up[-1]))/mass.sum()
    assert omitted < 1e-18
    mass /= mass.sum()
    return k,mass

def twin(T,f,rho=0.):
    theta = T**3/24
    L = round((2/theta)**2)
    N = round(L*f)
    result = []
    for b,p in enumerate((np.sin(T)**2,1-np.cos(T/sqrt(2))**4)):
        tr = T+(-1)**b*rho*theta
        ref,weight = mass_window(L-N,np.sin(tr)**2)
        cdf = np.r_[0.,np.cumsum(weight)]
        k,mass = mass_window(N,p)
        est = np.clip(np.arcsin(np.sqrt(k/N)),0,4*T)
        threshold = est+theta/2*(np.clip(est/T,1,2)**3 if rho else 1)
        # Here the window is [T,2T], n=2, sgn=+1.
        index = np.searchsorted(np.arcsin(np.sqrt(ref/(L-N))),threshold,side='right')
        p0 = float(mass @ cdf[index])
        result.append(1-p0 if b else p0)
    return min(result),ndtr(2*sqrt(f*(1-f))*(1-2*rho))

def finite(tfrac, T, b, a=2.0):
    """Exact n=2 count model, numerical truncation around its mode."""
    t = tfrac*T
    theta = T**3/24
    N = round((a/theta)**2)
    xi = 2*pi/9
    p = np.sin(t)**2 if b == 0 else 1-np.cos(t/sqrt(2))**4
    k,mass = mass_window(N,p)
    prior = np.arcsin(np.sqrt(k/N))
    s = np.clip(prior/T, 1, 2)
    v = (t-prior)/theta
    correct = (1+(-1)**b*np.sin(xi*(s**3/2-v)))/2
    estimate = float(mass @ correct)
    target = (1+exp(-xi**2/(8*a*a))*sin(xi*tfrac**3/2))/2
    return estimate, target

def clock(d, width, a, u, sine=False):
    xi = np.linspace(0., width, d)
    c = np.sin(np.arange(1,d+1)*pi/(d+1)) if sine else np.ones(d)
    c /= np.linalg.norm(c)
    freq = xi[:,None]-xi[None,:]
    base = c[:,None]*c[None,:]*np.exp(-freq**2/(8*a*a))
    def success(v):
        delta = base*(1-np.exp(-1j*freq*v))
        return .5+.25*np.abs(np.linalg.eigvalsh(delta)).sum()
    return np.array([success(v) for v in u])

def main():
    if not __debug__:
        raise RuntimeError("Assertions are required")
    print('n=2 two levels, a=2, interval [T,2T], worst error vs limiting conditional success at 7 times')
    for T in (.4,.2,.1,.05):
        rows = [finite(s,T,b) for b in (0,1) for s in np.linspace(1,2,7)]
        err = max(abs(x-y) for x,y in rows)
        print('T %.2f max deviation %.6f'%(T,err))
    assert err < .004
    print('Two chains n=2, earliest age T=0.08, A=2. Signal fraction, success, limit')
    for f in (.25,.5,.75):
        val,limit = twin(.08,f)
        print('%.2f %.6f %.6f'%(f,val,limit))
        assert abs(val-limit)<.003
    for rho in (.25,.50):
        val,limit = twin(.08,.5,rho)
        print('Opposite rate drift %.2f, earliest age %.6f limit %.6f'%(rho,val,limit))
        assert abs(val-limit)<.004
    # Test the two-level formula and the grid coverage for a larger clock.
    R = 32
    a = 2.
    u = np.linspace(1,R,3101)
    xi = 2*pi/(R+1)
    d2 = clock(2,xi,a,u)
    analytic = (1+np.exp(-xi**2/(8*a*a))*np.sin(xi*u/2))/2
    assert np.max(abs(d2-analytic)) < 1e-12
    print('n=3 a=2 two levels %.7f, unlimited signal ceiling %.7f'%(min(d2),.5+.5*sin(pi/(R+1))))
    d = 32
    W = (d-1)*2*pi/34
    values = clock(d,W,a,u)
    lower = min(values)-W*(u[1]-u[0])/8
    assert lower > .90 and max(values) < 1
    print('32 levels W %.6f, grid minimum %.7f, with interpolation allowance %.7f'%(W,min(values),lower))
    # Compare limits at one displacement. The finite trial is a lower bound on the optimum.
    s = 1/(2*a)
    def normal(x):
        return exp(-x*x/(2*s*s))/(sqrt(2*pi)*s)
    print('At displacement 1, W, test success, universal upper, timestamp limit')
    for W in (8.,16.,32.,64.):
        gap = .5*quad(lambda z:(normal(.5-z)-normal(.5+z))*(1-W*z),0.,1/W)[0]
        val = clock(96,W,a,[1.],True)[0]
        assert val < ndtr(a)-gap < ndtr(a)
        print('%2d %.7f %.7f %.7f'%(int(W),val,ndtr(a)-gap,ndtr(a)))
    print('PASS finite binomial comparisons, dephasing, alias and bandwidth checks.')

if __name__=='__main__':
    main()
