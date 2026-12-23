"""R53. Fourier replay of prescribed first-order comoving scalar equations.
Run python -B check.py. Add --export to regenerate the local chart data.
NumPy only. All coefficients are per unit perturbation.
"""
from math import comb, factorial, prod, pi, fsum
import json
from pathlib import Path
import sys
import numpy as np

if not __debug__:
    raise RuntimeError("Enable assertions")

M = 1024/45045
PERIOD = 4.
RADIUS = .25
MAX = 2048
N = np.arange(MAX+1)
K = N*(2*pi/PERIOD)
K2 = K*K
X = np.array([.26, .28, .31, 2.])
COS = np.cos(X[:, None]*K)
COS[-1] = (-1.)**N
COS[:, 1:] *= 2  # real, even coefficients, n and -n


def slab():
    # S = C (1 - 16 x^2)^6 on |x|<1/4, zero outside, repeated every 4.
    # C chosen for spatial mean one. The join is C^5, not C-infinity.
    # Fourier coefficient convention (1/4) integral S exp(-ikx) dx.
    # Substitute u=4x. Integral of (1-u^2)^6 on [-1,1] is norm below.
    norm = 2*prod(2*j/(2*j+1) for j in range(1, 7))
    C = PERIOD/(RADIUS*norm)
    freq = K*RADIUS
    u, w = np.polynomial.legendre.leggauss(64)
    small = np.cos(np.outer(freq[:65], u)) @ (w*(1-u*u)**6) / norm
    # Exact finite integration by parts for the high modes; no spatial FFT.
    # At u=1 the polynomial in (u-1) is (u-1)^6 (2+u-1)^6.
    a = 1j*freq[32:]
    large = 2*np.real(np.exp(a)*sum(
        (-1)**j*factorial(j)*comb(6,j-6)*2**(12-j)/a**(j+1)
        for j in range(6,13)))/norm
    assert abs(small[0]-1)<1e-14 and max(abs(small[32:]-large[:33]))<1e-14
    coeff = np.r_[1., small[1:32], large]
    return C, coeff


def rates(steps):
    # z=1+s. dz/dy = v+2. On the RK4 half grid invert v+2 log(v)=4+3s.
    grid = 2*steps
    s = np.linspace(0,1,grid+1)
    v = 2+2*s
    for _ in range(6):
        v -= (v+2*np.log(v)-4-3*s)*v/(v+2)
    assert max(abs(v+2*np.log(v)-4-3*s))<1e-13
    h = 1+2/v
    hy = -6/v
    w = 4/v+8/v**2
    b = v**(1/3)
    dy = 1/(v+2)  # dy/dz
    t = 2*s-1
    f = t*(1-t*t)**3
    fz = 2*(1-t*t)**2*(1-7*t*t)
    R = h*h*f/2
    P = -R-(h*hy*f + h*h*fz/(2*dy))/3
    # Q_z = a - c*k^2 Z.  Z_z = d*Q + e.
    # J_z = (4 f/h) L,  L = R/(2h) - k^2 Z/(3 h b^2).
    a = dy*(R/(2*h*h)-P/w)
    c = dy/(3*h*h*b*b)
    d = -dy*hy/h
    e = -dy*P/w
    g = 4*f*c/dy
    j0 = 2*f*R/h**2
    assert max(abs(j0-f*f))<1e-15
    # In z the spatial principal part of Z_zz is c*d*Z_xx.
    # Integrate the scalar and light speeds by composite Simpson.
    def integral(q):
        return (q[0]+q[-1]+4*sum(q[1::2])+2*sum(q[2:-1:2]))/(3*grid)
    cone = integral(np.sqrt(c*d))
    light = integral(dy/(h*b))
    return np.stack((a,c,d,e,g,j0),axis=1),cone,light


def run(steps):
    coeff, cone, light = rates(steps)
    delta = 1/steps
    Q = np.zeros_like(K)
    Z = np.zeros_like(K)
    J = np.zeros_like(K)

    def rhs(i,q,z):
        a,c,d,e,g,j0 = coeff[i]
        grad = K2*z
        return a-c*grad, d*q+e, j0-g*grad

    for i in range(0,2*steps,2):
        q1,z1,j1 = rhs(i,Q,Z)
        q2,z2,j2 = rhs(i+1,Q+delta/2*q1,Z+delta/2*z1)
        q3,z3,j3 = rhs(i+1,Q+delta/2*q2,Z+delta/2*z2)
        q4,z4,j4 = rhs(i+2,Q+delta*q3,Z+delta*z3)
        Q += delta/6*(q1+2*q2+2*q3+q4)
        Z += delta/6*(z1+2*z2+2*z3+z4)
        J += delta/6*(j1+2*j2+2*j3+j4)
    return J, cone, light


def sample(J, S, limit=MAX):
    # Antipode x=2 uses cos(k_n*2)=(-1)^n exactly. math.fsum helps when
    # the nonzero modes cancel J_0. A residual near roundoff is not a signal.
    return np.array([fsum(row[:limit+1]) for row in COS*(S*J)])


def export(J, S, cone, light):
    # Save signed coefficients for the even cosine series and independent
    # Python point sums. No sampling/interpolation in the cutoff coordinate.
    limits = [0,1,4,8,16,32,64,128,256,512,1024,MAX]
    data = dict(length=PERIOD, radius=RADIUS, scalar=RADIUS+cone,
                light=RADIUS+light, cutoff=limits, points=X.tolist(),
                samples=[sample(J,S,n).tolist() for n in limits],
                coefficients=(S*J).tolist())
    Path(__file__).with_name("samples.js").write_text(
        "const fieldData = " + json.dumps(data,indent=1) + ";\n", encoding="utf-8")


def main():
    C, S = slab()
    print("Periodic slab length L=4, S=C(1-16x^2)^6 on |x|<1/4, zero elsewhere")
    print(f"C={C:.10f}   S_0={S[0]:.1f}   J_0 exact=1024/45045={M:.15f}")
    print("Q=Z=J=0 at z=1, integrate dJ/dz=4 f L_k/h to z=2")
    print("Fourier response per unit source, signed real coefficients")
    print(f"\nTime refinement at cutoff |n| <= {MAX}")
    print(" z steps    abs J_0 error      near x=.26         antipode x=2     max change J_k")
    prev = None
    for steps in (512, 1024, 2048, 4096):
        J, cone, light = run(steps)
        near, _, _, remote = sample(J,S)
        assert np.isfinite(J).all() and abs(J[0]-M) < 2e-14
        change = max(abs(J-prev)) if prev is not None else None
        label = f"{change:.4e}" if change is not None else "-"
        print(f" {steps:6d}     {abs(J[0]-M):.4e}     {near: .12e}   {remote: .4e}       {label}")
        prev = J
    assert change < 1e-6
    print(f"\nComoving paths over the pulse: scalar {cone:.12f}, light {light:.12f}")
    print(f"Furthest reach from slab center: scalar {RADIUS+cone:.12f}, light {RADIUS+light:.12f}")
    assert RADIUS < X[0] < X[1] < RADIUS+cone < X[2] < RADIUS+light < X[3]
    print("\nSpatial refinement at 4096 z steps, sum S_n J_n exp(i k_n x)")
    print(" |n| max       x=.26           x=.28           x=.31            x=2")
    for cutoff in (0, 8, 16, 32, 64, 128, 256, 512, 1024, MAX):
        values = sample(J,S,cutoff)
        print(f" {cutoff:6d}   " + "  ".join(f"{q: .7e}" for q in values))
    assert max(abs(sample(J,S,MAX//2)-values)) < 5e-10
    assert -.006073 < values[0] < -.006072
    assert -.00002475 < values[1] < -.00002474
    assert max(abs(values[2:])) < 1e-11
    print(f"\nAntipode: summed nonzero modes {fsum((COS[-1]*S*J)[1:]):.15f}")
    print("Finite numerical check of the specified linear equations only.")
    print("Small residuals depend on truncation and floating-point arithmetic.")
    if "--export" in sys.argv:
        export(J, S, cone, light)


if __name__ == "__main__":
    main()
