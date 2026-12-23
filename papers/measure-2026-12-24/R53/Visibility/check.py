"""Gaussian readout for a spectator two-state label, R53. Python 3 + NumPy."""
from math import comb, exp, factorial, fsum, pi, prod, sin, sqrt
import numpy as np

if not __debug__:
    raise RuntimeError("Enable assertions")

M = 1024/45045
SCALE = 2*pi/M
MAX = 2048
K = np.arange(1, MAX+1)*(pi/2)
RADII = (1/4, 1/128)
SEP = .26
NORM = 2*prod(2*i/(2*i+1) for i in range(1, 7))


def edge(j):
    return factorial(j)*comb(6,j-6)*2**(12-j)


def spectrum(r):
    # Mean-one bump centered at zero, complex Fourier convention.
    x = K*r
    t, w = np.polynomial.legendre.leggauss(64)
    n = np.count_nonzero(x < 12.)
    low = np.cos(np.outer(x[:n+8], t)) @ (w*(1-t*t)**6)/NORM
    a = 1j*x[n:]
    high = (2/NORM)*np.real(np.exp(a)*sum(
        (-1)**j*edge(j)/a**(j+1) for j in range(6,13)))
    assert max(abs(low[n:]-high[:8])) < 1e-13
    return np.r_[low[:n],high]


def edge_bound(r,n):
    return 2/NORM*sum(edge(j)*(2/(pi*r))**(j+1)*n**(6-j)
                      for j in range(6,13))


def tail(n):
    cs,ct = [edge_bound(r,n) for r in RADII]
    # v0 a0 > 1. Both estimates of |I| in README apply.
    imax = min(4**(4/3)/(12*36*8),170/(pi*n/2)**2)
    coef = 4*SCALE*(pi/2)**3*imax**2/(10*n**10)
    d = (pi/M)*1100*cs*min(1/(6*n**6),ct/(13*n**13))
    return coef*cs**2,coef*ct**2,d


def run(steps):
    s = np.linspace(0.,1.,2*steps+1)
    v = 2+2*s
    for _ in range(6):
        v -= (v+2*np.log(v)-4-3*s)*v/(v+2)
    assert max(abs(v+2*np.log(v)-4-3*s)) < 1e-13
    c0 = v[0]**(2/3)*sqrt(2/(v[0]+2))
    t = 2*s-1
    f = t*(1-t*t)**3
    F = (v+2)*f/24
    a = c0/(v+2)**2
    b = 2*v**(4/3)/(v+2)**3/c0
    j = 4*f*v**(4/3)/(3*(v+2)**2)
    I = np.zeros(MAX, complex)
    g = np.ones(MAX, complex)
    p = -1j*g
    X = np.zeros(MAX)
    P = np.zeros(MAX)
    J = np.zeros(MAX)
    kk = K*K
    h = 1/steps

    def rhs(i,g,p,x,w):
        y = x+F[i]
        return (K*a[i]*p,-K*b[i]*g,K*a[i]*w,-K*b[i]*y,
                c0*b[i]*F[i]*g,f[i]**2-j[i]*kk*y)

    for i in range(0,2*steps,2):
        a1,b1,c1,d1,e1,f1 = rhs(i,g,p,X,P)
        a2,b2,c2,d2,e2,f2 = rhs(i+1,g+h/2*a1,p+h/2*b1,X+h/2*c1,P+h/2*d1)
        a3,b3,c3,d3,e3,f3 = rhs(i+1,g+h/2*a2,p+h/2*b2,X+h/2*c2,P+h/2*d2)
        a4,b4,c4,d4,e4,f4 = rhs(i+2,g+h*a3,p+h*b3,X+h*c3,P+h*d3)
        g += h/6*(a1+2*a2+2*a3+a4)
        p += h/6*(b1+2*b2+2*b3+b4)
        X += h/6*(c1+2*c2+2*c3+c4)
        P += h/6*(d1+2*d2+2*d3+d4)
        I += h/6*(e1+2*e2+2*e3+e4)
        J += h/6*(f1+2*f2+2*f3+f4)
    # Independent endpoint formula by pulling the classical shift back to launch.
    W = max(abs((g*p.conj()).imag-1))
    end = c0*(p*X-g*P)/K
    return 4*SCALE/c0*K**3*abs(I)**2, J, W, max(abs(I-end))


def main():
    S,T = map(spectrum,RADII)
    C = np.cos(K*SEP)
    print("R53 vacuum visibility, nonzero longitudinal modes, hbar=1")
    print(f"A eta^2 = {SCALE:.12f}, radii {RADII}, separation {SEP}")
    print("Gamma = -log V, d = phase for one fixed sender sign (radians)")
    print("Time refinement, cutoff n =",MAX)
    print(" steps       Gamma slab      Gamma narrow       d pair       W drift    I mismatch")
    old = None
    for steps in (1024,2048,4096,8192):
        G,J,W,err = run(steps)
        def metrics(n):
            return (fsum((G*S*S)[:n]),fsum((G*T*T)[:n]),
                    pi/(2*M)*(M+2*fsum((J*C*S*T)[:n])))
        gs,gt,d = metrics(MAX)
        print(f"{steps:6d}  {gs:16.12f}  {gt:15.6f}  {d: .11f}  {W:.3e}  {err:.3e}")
        if old is not None:
            change = abs(np.array([gs,gt,d])-old)
        old = np.array([gs,gt,d])
    assert np.all(change < [1e-10,.003,1e-9])
    assert W < 2e-6 and err < 1e-10
    print("\nSpatial refinement, same time grid")
    print(" n max       Gamma slab      Gamma narrow       d pair")
    for n in (1,8,16,32,64,128,256,512,1024,2048):
        x,y,z = metrics(n)
        print(f"{n:6d}  {x:16.12f}  {y:15.6f}  {z: .11f}")
    print("Analytic tail estimates evaluated in floating point (exclude time error)")
    for n in (512,1024,2048):
        print(f"{n:6d}  "+"  ".join(f"{x:.5e}" for x in tail(n)))
    assert 1.485932189 < gs < 1.485932190 and gt > 5e5 and metrics(32)[1] > 400
    assert -.435 < d < -.434
    point = pi/(2*M)*(M+2*fsum(J*C*S))
    assert -.420 < point < -.419
    print(f"\nPoint test only at .26, d = {point:.12f}")
    print(f"Finite pair |sin d| = {abs(sin(d)):.12f}")
    print(f"Coherent slab V = {exp(-gs):.12f}, TV = {exp(-gs)*abs(sin(d)):.12f}")
    print(f"Coherent narrow log V = {-gt:.6f}")
    for gamma in (gs,gt):
        scale = 1/sqrt(2*gamma)
        print(f"Receiver coupling x {scale:.10f}: V = {exp(-.5):.9f}, "
              f"TV = {exp(-.5)*abs(sin(scale*d)):.12f}")
    print("Quadratic model only. No emitted wave is measured or postselected.")


if __name__ == "__main__":
    main()
