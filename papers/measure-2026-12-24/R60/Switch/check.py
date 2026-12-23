"""Flat switch energy. NumPy only. See README.md for conventions and limits."""
import os
os.environ["OPENBLAS_NUM_THREADS"] = "1"
from functools import lru_cache
from math import pi
import numpy as np

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

LX, LY = 12.0, 8.0
VOL = LX**2*LY
START, STOP = -0.12, -0.005
MID, HALF = (START+STOP)/2, (STOP-START)/2


def step(u):
    """Smooth unit step and derivative, evaluated on the nearer half."""
    t = np.minimum(u, 1-u)
    x = np.maximum(t, 1e-12)
    e = np.exp(1/(1-x)-1/x)
    r = e/(1+e)
    return np.where(u < 0.5, r, 1-r), r*(1-r)*(x**-2+(1-x)**-2)


def gate(x, transverse):
    if transverse:
        return step(5-np.abs(x))[0]
    return np.sign(x)*step((0.8-np.abs(np.abs(x)-2))/0.1)[0]


@lru_cache(None)
def gl(order):
    return np.polynomial.legendre.leggauss(order)


def bump(x):
    return np.exp(-1/(1-x*x))


def pulse(order):
    z, w = gl(order)
    weights = w*bump(z)
    return HALF*z, weights/weights.sum()


def folded(L, n, transverse):
    x = L*(np.arange(n)/n - 0.5)
    f = gate(x, transverse)
    c = np.abs(np.fft.rfft(f, norm="forward"))**2
    c[1:-1] *= 2
    assert n % 2 == 0 and abs(c.sum()-np.mean(f**2)) < 3e-15
    k = (2*pi/L)*np.arange(len(c))
    return k, c


def physical(order):
    """Independent integrals for static gradient and the 1-D response."""
    z, w = gl(order)
    u, du = step((1+z)/2)
    a = w @ (u*u)/2
    b = w @ (du*du)/2
    C, C1 = 8+2*a, 2*b
    Y, Y1 = 2.8+0.4*a, 40*b
    static = (2*C*C1*Y+C*C*Y1)/2
    lag, wt = pulse(order)
    span = 0.05+HALF
    slopes = step(0.5+(span*z[:,None]-lag[None,:])/0.1)[1]/0.1
    one = 2*span*(w @ ((slopes @ wt)**2))
    return static, one


def transform(maximum, order, delta):
    # The phase due to the pulse center drops out of the modal energy.
    tau, w = pulse(order)
    grid = np.arange(-1, int(np.ceil(maximum/delta))+3)*delta
    f = np.empty_like(grid)
    for lo in range(0,len(grid),2048):
        sl = slice(lo,lo+2048)
        f[sl] = np.cos(grid[sl,None]*tau) @ w
    assert abs(f[1]-1)<1e-14
    def evaluate(k):
        idx = k/delta
        i = idx.astype(np.int64)
        u = idx-i
        # Four adjacent samples at the offsets -1,0,1,2.
        return (-(u-1)*(u-2)*(u/6)*f[i]
                +(u+1)*(u-1)*((u-2)/2)*f[i+1]
                -(u+1)*(u-2)*(u/2)*f[i+2]
                +(u+1)*(u-1)*(u/6)*f[i+3])
    return evaluate


def spectrum(nx, ny, cut, order, delta):
    kx, c = folded(LX,nx,True)
    ky, y = folded(LY,ny,False)
    k2x, k2y = kx*kx, ky*ky
    A, B, S, R = c.sum(), c @ k2x, y.sum(), y @ k2y
    upper = VOL/2*(2*A*B*S+A*A*R)
    # Only c modes are filtered. Explicitly sum their static-energy cost.
    keep = c >= cut
    ad, bd = c[~keep].sum(), c[~keep] @ k2x[~keep]
    ak, bk = c[keep].sum(), c[keep] @ k2x[keep]
    loss = VOL/2*(2*(bd*A+bk*ad)*S+ad*(A+ak)*R)
    # Group common squared radii on the square X1,X3 mesh.
    i = np.flatnonzero(keep)**2
    r = np.bincount(np.add.outer(i,i).ravel(),
                    weights=np.multiply.outer(c[keep],c[keep]).ravel())
    shell = np.flatnonzero(r)
    assert abs(r.sum()-ak**2)<3e-15
    K = (2*pi/LX)**2 * shell
    ph = transform(np.sqrt(K[-1]+k2y[-1]),order,delta)
    ans = 0.
    for n in range(0,len(shell),96):
        sl = slice(n,n+96)
        d = K[sl,None]+k2y
        ans += r[shell[sl]] @ ((d*ph(np.sqrt(d))**2) @ y)
    ans *= VOL/2
    # No interpolation in this independent one-dimensional modal sum.
    tau, w = pulse(order)
    one = LY/2*((k2y*y) @ ((np.cos(ky[:,None]*tau) @ w)**2))
    assert 1 < ans <= upper and loss < 1e-6
    return ans, upper, one, loss


def finite(theta, n, steps, uniform=False):
    """Complex field F and covariant velocity Z. Exact split subflows."""
    x = LY*(np.arange(n)/n-0.5)
    h = np.ones(n) if uniform else gate(x, False)
    k = np.abs(2*pi*np.fft.fftfreq(n, d=LY/n))
    dt = (STOP-START)/steps
    c, s = np.cos(k*dt), dt*np.sinc(k*dt/pi)
    q = -k*k*s
    F = np.ones(n, dtype=complex)
    Z = np.zeros_like(F)
    # Half rotations from midpoint samples. Independent unit normalization
    # uses the continuous pulse integral computed by Gauss quadrature.
    z, w = gl(192)
    norm = HALF*(w @ bump(z))
    p = bump(2*(np.arange(steps)+0.5)/steps-1)/norm
    assert abs(dt*p.sum()-1)<1e-11
    for rate in p:
        rot = np.exp(0.5j*theta*dt*rate*h)
        U,V = np.fft.fft(rot*F), np.fft.fft(rot*Z)
        F = rot*np.fft.ifft(c*U+s*V)
        Z = rot*np.fft.ifft(q*U+c*V)
    # At STOP the covariant and ordinary velocities coincide. The
    # remaining .005 of free evolution preserves the total energy.
    U,V = np.fft.fft(F)/n, np.fft.fft(Z)/n
    energy = LY/2*np.sum((np.abs(k*U))**2+np.abs(V)**2)
    plateau = np.abs(np.abs(x)-2)<=0.5
    exact = np.exp(1j*theta*h[plateau])
    return energy, np.max(np.abs(F[plateau]-exact)), np.max(np.abs(Z[plateau]))



def radial(order):
    """Independent continuum check via spherical means of gradient correlations."""
    z,w = gl(order)
    t,wt = (1+z)/2,w/2
    norm = HALF*(w @ bump(z))
    sq = wt @ step(t)[0]**2

    def correlations(width, count, base):
        # Uniform cubic interpolation in displacement. Distinct ramps never
        # overlap under any translation allowed by the pulse autocorrelation.
        n = 12*order
        dx = 2*HALF/n
        u = (np.arange(n+3)*dx/width)[:,None]
        def piece(a,b):
            s = a+(b-a)*t
            return (b-a).ravel()*((step(s+u)[0]-step(s)[0])**2 @ wt)
        left,right = np.minimum(0,1-u),np.maximum(0,1-u)
        loss = piece(-u,left)+piece(left,right)+piece(right,np.ones_like(u))
        val = base+count*width*(sq-loss/2)
        extent = np.maximum(0,1-u)
        v = extent*t
        grad = count/width*extent.ravel()*((step(v)[1]*step(v+u)[1]) @ wt)
        def lookup(d):
            # Even extension handles the first interpolation stencil.
            x = d/dx
            i = x.astype(np.int64)
            y = x-i
            def interp(a):
                return (-y*(y-1)*(y-2)*a[np.abs(i-1)]
                        +3*(y+1)*(y-1)*(y-2)*a[i]
                        -3*(y+1)*y*(y-2)*a[i+1]+(y+1)*y*(y-1)*a[i+2])/6
            return interp(val),interp(grad)
        return lookup

    C = correlations(1,2,8)
    Y = correlations(.1,4,2.8)
    ny = t[:,None]
    nx = np.sqrt(1-ny**2)*np.cos(pi*t[None,:]/2)
    nz = np.sqrt(1-ny**2)*np.sin(pi*t[None,:]/2)
    total, unit = 0.,0.
    for R,dR in zip(2*HALF*t,2*HALF*wt):
        span = 2*HALF-R
        u = -1+span*t/HALF
        v = u+R/HALF
        corr_deriv = span*(wt @ (bump(u)*bump(v)*(-2*v)/(1-v*v)**2))/(HALF*norm**2)
        cx,gx = C(R*nx)
        cy,gy = Y(R*ny)
        cz,gz = C(R*nz)
        avg = wt @ (gx*cy*cz+cx*gy*cz+cx*cy*gz) @ wt
        total -= dR*R*corr_deriv*avg
        unit -= dR*R*corr_deriv
    assert abs(unit-0.5)<1e-7
    return total


def main():
    static, one = physical(384)
    check = physical(512)
    assert max(abs(static-check[0]),abs(one-check[1]))<2e-9
    print("Flat energy from one incident unit constant. Rotating two real fields.")
    print(f"Physical quadrature: static upper {static:.8f}, linear 1D {one:.8f}")
    print("nx=nz   ny    Gauss   dK     E_3D           static         E_1D        discarded bound")
    rows = []
    for nx,ny,cut,o,delta in [(768,512,1e-16,96,.10),
                             (1536,1024,1e-18,128,.05),
                             (3072,2048,1e-19,160,.04),
                             (6144,4096,1e-20,192,.025)]:
        e,b,y,lost = spectrum(nx,ny,cut,o,delta)
        rows.append(e)
        print(f"{nx:5} {ny:5} {o:6} {delta:6.3f}  {e:13.7f} {b:13.7f} {y:12.7f}  <{cut*1e9:.0e}")
        assert lost < cut*1e9
    assert abs(b-static)<1e-5 and abs(y-one)<1e-6
    assert abs(rows[-1]-rows[-2])<1e-5
    print(f"Smoothed/static {e/static:.8f}; E_3D / E_1D {e/one:.8f}")
    rd = [radial(i) for i in (48,80,128)]
    print("Independent 3D spherical means, orders 48, 80, 128:", *(f"{v:.7f}" for v in rd))
    assert abs(rd[-1]-rd[-2])<1e-7 and abs(rd[-1]-e)<1e-7
    refining = []
    for n,steps in [(1024,256),(2048,512),(4096,1024)]:
        E,F,Z = finite(pi/2,n,steps)
        refining.append(E)
        assert F<1e-7 and Z<1e-5
        print(f"Refinement n={n:4d} steps={steps:3d}  E(pi/2)={E:.7f}")
    assert abs(refining[2]-refining[1])<abs(refining[1]-refining[0])<.002
    print("Finite 1D rotation: theta      E(theta)    E(theta)/(theta^2 E_1D)")
    previous = 1.
    for theta in [pi/2,1.,.5,.25,.125,.0625,.03125]:
        E,F,Z = finite(theta,2048,512)
        ratio = E/(theta*theta*one)
        assert abs(ratio-1)<previous
        previous = abs(ratio-1)
        print(f"{theta:27.6f} {E:13.7f}    {ratio:.8f}")
        assert F<1e-7 and Z<1e-5
    assert abs(ratio-1)<1e-4
    E,F,Z = finite(pi/2,2048,256,True)
    assert E<1e-16 and max(F,Z)<1e-8
    print("Plateaus: F error <1e-7, Z error <1e-5. Uniform gate energy <1e-16.")
    print("Numerical diagnostics only. No certified continuum discretization bounds.")


if __name__ == "__main__":
    main()
