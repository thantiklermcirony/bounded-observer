"""Accuracy.md. Sequential, offline checks on angular and matter evolution."""
import os
for var in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
            "NUMBA_NUM_THREADS", "BLIS_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[var] = "1"
import sys
sys.dont_write_bytecode = True
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp, quad
import evolve as e

here = Path(__file__).resolve().parent
rows = np.loadtxt(here/"motion.txt").reshape(-1, 8, 7)
control = np.loadtxt(here.parent/"Imprint"/"plasma.txt", skiprows=12)
assert control.shape == (8, 7) and np.all(control[:, 0] == 1)
assert np.max(abs(rows[:, :, 1:3]-control[:, 1:3])) < 2e-8


def residual(x, s, h, b, n):
    """Hamiltonian constraint and its analytic derivative in log scale factor."""
    y = np.exp(-x)
    H = np.sqrt(e.A/y**2+e.C*y+e.R*y*y)
    Hx = (e.A/y**2-.5*e.C*y-e.R*y*y)/H
    def pieces(t):
        return (1.5*y*(e.C0*t[1]+e.B*t[3]),
                6*y*y*(e.G*t[7]+e.N*t[8+n]),
                1.5*y*(e.C0*t[2]+e.B*t[4]),
                2*y*y*np.sqrt(3.)*(e.G*t[8]+e.N*t[9+n]))
    m, r, v, f = pieces(s)
    dm, dr, dv, df = pieces(h)
    c = b*b*s[0]+m+r+3*H*(v+f)/b
    dc = b*b*h[0]+dm-m+dr-2*r+3*(Hx*(v+f)+H*(dv-v+df-2*f))/b
    return np.abs([c,dc+c])/(b*b+H*H)


def stage(s, y0, y1, b, n, method, tol, w, absorb=False):
    d, p = e.matrix(b, w, n)
    args = (b, w, d, p, e.opacity, absorb)
    x = np.linspace(-e.log(y0), -e.log(y1), 65)
    sol = solve_ivp(e.rhs, (x[0], x[-1]), s, args=args, method=method, rtol=tol,
                    atol=tol*.001, t_eval=x)
    assert sol.success
    errs = np.array([residual(a, t, e.rhs(a,t,*args), b, n) for a,t in zip(x,sol.y.T)])
    edge = abs(sol.y[7:].reshape(3,n+1,-1)[:, -8:, :]).max()
    return sol.y[:, -1], np.r_[errs.max(axis=0),edge]


def long(b, Y, w=e.W, tol=1e-10, n=80, extra=120):
    """No artificial damping. Pad all three angular hierarchies at y=1500."""
    phase = b*quad(lambda y: 1/np.sqrt(e.A+y**3*(e.C+e.R*y)), e.ZOBS, Y)[0]
    N = int(np.ceil(phase))+extra
    s, early = stage(e.seed(Y,b,n), Y, 1500., b,n,"LSODA",tol,w)
    pad = np.zeros(7+3*(N+1))
    pad[:7] = s[:7]
    pad[7:].reshape(3,N+1)[:, :n+1] = s[7:].reshape(3,n+1)
    u, late = stage(pad, 1500., e.ZOBS, b,N,"DOP853",tol,w)
    t = e.check(e.ZOBS,b,N,u)
    return t, N, np.maximum(early,late)


def summary(s, b):
    # Form all four powers directly from the transfer outputs.
    k = b/e.SV
    m, v, f = s[1:4]
    p = 2*np.pi**2*k**(-3)*e.AS*((b/e.RD)/.05)**(e.NS-1)
    out = p*np.array([m*m, v*v, m*v, f*f])
    assert np.allclose(out, e.power(s,k), rtol=1.e-13)
    return out


def mode(b, Y, n=48, tol=1e-8):
    return e.solve(b,start=Y,n=n,rtol=tol)


def err(a,b):
    return np.max(np.abs(a/b-1.))


def angular(b, Y, ref):
    lo = int(np.floor(np.sqrt(1+b*b/e.W)-1))
    def degree(j):
        z = np.sqrt(e.W*j*(j+2))
        return z, summary(mode(z,Y,tol=1e-10),z)
    l, u = degree(lo)
    h, v = degree(lo+1)
    f = (b-l)/(h-l)
    assert 0. <= f <= 1.
    return lo, f, err(u if f<.5 else v,ref), err((1-f)*u+f*v,ref)


def probe(row):
    y, k = row[:2]
    b = k*e.SV
    base = mode(b,y)
    p0 = summary(base,b)
    assert err(p0,row[3:]) < 3e-6
    a, u1 = stage(e.seed(y,b,48),y,1500.,b,48,"LSODA",1e-8,e.W,True)
    c, u2 = stage(a,1500.,e.ZOBS,b,48,"DOP853",1e-8,e.W,True)
    check = e.check(e.ZOBS,b,48,c)
    assert err(summary(check,b),p0) < 1e-6
    ref, N, residuals = long(b,y)
    flat, _, _ = long(b,y,w=0.)
    p = summary(ref,b)
    tight = summary(mode(b,y,tol=1.e-10),b)
    changes = [err(summary(mode(b,y,n=n),b),p) for n in (24,96)]
    idx, f, nearest, interp = angular(b,y,tight)
    print("%7d %.3f %4d  %.3g %.3g %.3g %.3g %.3g %.3g %.3g" %
          (y,k,N,changes[0],err(p0,p),changes[1],err(tight,p0),
           err(summary(flat,b),p),nearest,interp))
    print("  degree %d fraction %.5f  constraint %.3g identity %.3g tail %.3g  "
          "abs late photon changes %.3g %.3g  marker %.3g" %
          (idx,f,*residuals,abs(base[5]-ref[5]),abs(base[6]-ref[6]),ref[7]))
    print("  n48 constraint %.3g identity %.3g end %.3g" %
          (*np.maximum(u1,u2)[:2],abs(base[4])))
    assert max(residuals) < 1e-6
    assert err(p0,p) < .0005 and nearest < .001 and interp < .0001
    if k > .09:
        z, n2, diag = long(b,y,n=96,tol=6.e-11,extra=180)
        print("  repeat without damping 96 -> %d, tighter tol: %.3g  "
              "constraint %.3g identity %.3g tail %.3g"%(n2,err(summary(z,b),p),*diag))


if __name__ == "__main__":
    print("Max abs fractional changes across four powers. n24/48/96 relative to undamped long.")
    print("Y     k    long_n   n24    n48     n96    tol48   w=0    nearest   interp")
    for group in (rows[0], rows[-1]):
        for i in (0,3,7):
            probe(group[i])
    print("Motion table / CAMB case 1 ratios across all eight nodes")
    print("Y     density min max     CDM velocity min max   cross min max   baryon velocity min max")
    for group in rows:
        ratio = group[:,3:]/control[:,3:]
        print("%7d "%group[0,0]+" ".join("%.7f %.7f"%(min(r),max(r)) for r in ratio.T))
