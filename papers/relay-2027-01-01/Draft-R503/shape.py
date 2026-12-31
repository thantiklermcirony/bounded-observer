"""Finite R502 clocks. Convex scalar certificate and direct sign-orbit checks.

Python 3 with NumPy and SciPy. All physical inputs are constructed examples.
"""
import numpy as np
from scipy.linalg import solve_banded
from scipy.optimize import minimize_scalar

def close(x, y, tol=1.e-10):
    np.testing.assert_allclose(x, y, atol=tol, rtol=tol)


def rows(d, y):
    # y_j = squared radius minus one. Entry y_0 stays fixed at zero.
    v = np.diff(y)/(2*d)
    h = (y[:-1]+y[1:])/2-d*d/4-v*v
    if h.min() <= -1:
        return None
    p = np.sqrt(1+h)
    e = h/(1+p)
    value = d@(e*e+v*v)
    a = (.5*d*e-v)/p
    b = (.5*d*e+v)/p
    g = b.copy()
    g[:-1] += a[1:]
    return value, p, v, g


def optimum(d):
    # Strict convexity and the tangent certificate in Shape.md.
    d = np.asarray(d, float)
    y = np.r_[0., np.cumsum(d*d)]
    for _ in range(100):
        val,p,v,g = rows(d,y)
        if max(abs(g))<1.e-11:
            return (val+d@(d*d)/12)/d.sum(), p,v,y
        plus = .5+v/d
        minus = .5-v/d
        h = d/(2*p**3)
        r = .5/(p*d)
        diag = r+h*minus**2
        diag[:-1] += (r+h*plus**2)[1:]
        off = (h*plus*minus-r)[1:]
        band = np.array([np.r_[0.,off],diag,np.r_[off,0.]])
        step = solve_banded((1,1),band,-g)
        scale = 1.
        while scale>1.e-14:
            candidate = y+scale*np.r_[0.,step]
            nxt = rows(d,candidate)
            if nxt is not None and nxt[0] <= val+1.e-4*scale*g@step+1.e-23+1.e-13*val:
                y = candidate
                break
            scale /= 2
        else:
            raise ArithmeticError("line search")
    raise ArithmeticError("stationarity")


def planar(d,p,v):
    z = 1.+0j
    result = []
    for h,c,s in zip(d,p,v):
        x = z/(c+1j*(s-h/2))
        close(abs(x),1.)
        z += 1j*h*x
        result.append(x)
    return np.array(result)


def lifted_angles(x):
    # A single spin, advanced by positive times. Extra whole turns allowed.
    delta = np.angle(x/np.r_[1.+0j,x[:-1]])%(2*np.pi)
    delta[delta==0] = 2*np.pi
    return np.cumsum(delta)


def spin_checks(d,x):
    # No variables from the radial minimization enter this comparison.
    angles = lifted_angles(x)
    X = np.array([[0.,1.],[1.,0.]])
    Y = np.array([[0.,-1j],[1j,0.]])
    U = np.array([np.diag(np.exp(1j*a*np.array([-1.,1.])/2)) for a in angles])
    sign = U@X@U.conj().transpose(0,2,1)
    tangent = U@Y@U.conj().transpose(0,2,1)
    close(sign[:,1,0],x)
    z = X.astype(complex)
    total = 0.
    for h,A,B in zip(d,sign,tangent):
        # Simpson is exact for the bin's degree-two squared residual.
        def score(u):
            r = A-z-u*h*B
            return np.trace(r@r).real/2
        total += h*(score(0)+4*score(.5)+score(1))/6
        z += h*B
    return total/d.sum()


def identity(d, target,p,v,rng):
    z = np.eye(7)[0].copy()
    actual = gap = 0.
    for h,a,b in zip(d,p,v):
        x,y = np.linalg.qr(rng.normal(size=(7,2)))[0].T
        c = z@x
        s = z@y+h/2
        e = z-c*x-(s-h/2)*y
        r = x-z-(h/2)*y
        actual += h*(r@r+h*h/12)
        gap += h/a*((c-a)**2+(s-b)**2+e@e)
        z += h*y
    close((actual-gap)/d.sum(),target,1.e-9)
    assert gap>=0

def run():
    rng = np.random.default_rng(503)
    count = 0
    for n in [1,2,3,6,9,17]:
        for k in [.2,1.,2.,6.,13.]:
            for _ in range(4):
                d = rng.uniform(.3,2.,size=n)
                d *= k/d.sum()
                value,p,v,_ = optimum(d)
                assert value>d@(d*d)/(12*k)
                close(spin_checks(d,planar(d,p,v)),value)
                identity(d,value,p,v,rng)
                split = np.r_[d[0]/2,d[0]/2,d[1:]]
                assert optimum(split)[0]<value
                count += 1
    print(count,"clocks. Spin realization, arbitrary-frame gap and first-bin split passed.")
    print("N=2, k=2. Equal masses and an optimized unequal allocation")
    def loss(w):
        return optimum([2*w, 2-2*w])[0]
    res = minimize_scalar(loss,bounds=(.2,.8),method="bounded",
                          options={"xatol":1.e-11})
    print("w1=0.500000000   score %.10f"%loss(.5))
    print("w1=%.9f   score %.10f"%(res.x,res.fun))
    assert res.fun<loss(.5)
    print("Corrected coefficient  N^4 (S - k^2/(12 N^2))")
    for k in [.5,2.,6.]:
        a = []
        for n in [16,64,256]:
            d = np.full(n,k/n)
            value,p,v,y = optimum(d)
            x = planar(d,p,v)
            angles = lifted_angles(x)
            assert angles[-1]<k
            close(spin_checks(d,x),value)
            coeff = n**4*(value-k*k/(12*n*n))
            a.append(coeff)
        exact = k**3*np.tanh(k)/64
        print("k=%.1f   N=16 %.9f   N=64 %.9f   N=256 %.9f   limit %.9f"%(k,*a,exact))
        assert abs(a[-1]/exact-1)<.002


if __name__=="__main__":
    run()
