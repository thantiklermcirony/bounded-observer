"""Exact-memory obstruction checks on the rightward scalar family. NumPy + stdlib."""
from math import comb
from decimal import Decimal, localcontext
import os
for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[key] = "1"
import numpy as np


def derivative_coeff(j):
    return (j+1)*(comb(2*j+2, j+1)/4**(j+1))**2


def kernel(x, s):
    t = 1+x
    w = (s*s-x*x)/(4*t)
    z = 0.
    for j in reversed(range(22)):
        z = z*w + derivative_coeff(j)
    return z*((s-1)**2-t*t)/(8*t)


def minor(n, precision):
    # Samples entirely across the cut 0.45. No row/column interchanges needed.
    with localcontext() as ctx:
        ctx.prec = precision
        coeff = [Decimal(j+1)*(Decimal(comb(2*j+2, j+1))/4**(j+1))**2
                 for j in range(precision)]
        def entry(i, j):
            x = Decimal(55+4*i)/100
            s = Decimal(5+4*j)/100
            w = (s*s-x*x)/(4*(1+x))
            z = Decimal(0)
            for d in reversed(coeff):
                z = z*w+d
            return z*((s-1)**2-(1+x)**2)/(8*(1+x))
        a = [[entry(i,j) for j in range(n)] for i in range(n)]
        det = Decimal(1)
        for i in range(n):
            diag = a[i][i]
            det *= diag
            for j in range(i+1,n):
                c = a[j][i]/diag
                for k in range(i+1,n):
                    a[j][k] -= c*a[i][k]
        return det


def trace(x):
    # p(s)=s^6 on the measured interval. Gaussian quadrature of the kernel.
    nodes, w = np.polynomial.legendre.leggauss(28)
    s = x[:,None]*(1+nodes)/2
    return x**6 + .5*x*((kernel(x[:,None],s)*s**6) @ w)


def difference_check(n):
    # Independent second-order wave computation. Only the initial diamond enters.
    dx = .9/n
    r = np.maximum(0, -np.arange(-n, n+1)*dx)
    old = r**6
    now = .5*(old[2:]+old[:-2]) + dx*6*r[1:-1]**5 - dx**2/8*old[1:-1]
    for j in range(1,n):
        old, now = now, (now[:-2]+now[2:]-old[2:-2]
                         -(dx/(2*(1+j*dx)))**2*now[1:-1])
    assert len(now)==1
    return abs(now[0]-trace(np.array([.9]))[0])


def moments(x,m):
    # Interpolate F' at Chebyshev nodes. Horner in the old variable s.
    q = x[-1]**2/(4*(1+x[-1]))
    nodes = q*(np.cos((2*np.arange(m)+1)*np.pi/(2*m))-1)/2
    samples = np.polynomial.polynomial.polyval(nodes,[derivative_coeff(j) for j in range(22)])
    poly = np.linalg.solve(np.vander(nodes,m,increasing=True),samples)
    t = (1+x)[:,None]
    w0, w2 = -x[:,None]**2/(4*t), 1/(4*t)
    h = np.zeros((len(x),2*m-1))
    for j in reversed(range(m)):
        z = h*w0
        z[:,2:] += w2*h[:,:-2]
        z[:,0] += poly[j]
        h = z
    out = np.zeros((len(x),2*m+1))
    out[:,:-2] += (1-t*t)*h/(8*t)
    out[:,1:-1] -= h/(4*t)
    out[:,2:] += h/(8*t)
    assert np.max(abs(out[:,-2]+2*out[:,-1])) < 1e-15
    return np.column_stack((out[:,:-2],out[:,-1]))


def recover(steps,m):
    x = np.linspace(0.,.9,2*steps+1)
    y, coeff = trace(x), moments(x,m)
    powers = x[:,None]**np.arange(2*m)
    powers[:,-1] *= x-2
    def rhs(i,v):
        return powers[i]*(y[i]-coeff[i] @ v)
    v = np.zeros(2*m)
    err = 0.
    h = .9/steps
    for i in range(0,2*steps,2):
        a = rhs(i,v)
        b = rhs(i+1,v+h*a/2)
        c = rhs(i+1,v+h*b/2)
        d = rhs(i+2,v+h*c)
        v += (h/6)*(a+2*b+2*c+d)
        err = max(err,abs(y[i+2]-coeff[i+2] @ v-x[i+2]**6))
    return err/.9**6


def block_check():
    x = np.linspace(0,.9,161)
    a = np.tril(kernel(x[:,None],x[None,:]))*x[1]
    a[:,0] *= .5
    a[0,0] = 0.
    j = np.arange(len(x))
    a[j,j] *= .5
    a[j,j] += 1
    m = 81
    inv = np.linalg.inv(a)
    b = -inv[m:,m:] @ a[m:,:m] @ inv[:m,:m]
    assert np.max(abs(inv[m:,:m]-b)) < 1e-15
    y = np.zeros_like(x)
    support = x<.4
    y[support] = np.sin(np.pi*x[support]/.4)**6
    p = inv @ y
    assert np.max(abs((a @ p)[m:])) < 1e-14
    assert np.max(abs(p[m:])) > 1e-4
    # Predetermined deadlines. Accumulate one precomputed inverse row per sample.
    deadlines = np.array([98, 127, 155])
    y2 = np.cos(7*x)*np.sin(16*x)**2
    sums = np.zeros(len(deadlines))
    expected = np.linalg.solve(a,y2)
    for j,val in enumerate(y2):
        active = deadlines >= j
        sums[active] += (inv[deadlines[active],j] - (deadlines[active]==j))*val
        hit = deadlines==j
        if np.any(hit):
            assert abs(sums[hit][0]+val-expected[j]) < 1e-13
    return np.max(abs(p[m:]))


print("Finite differences vs exact-kernel quadrature at elapsed time 0.9")
previous = 1.
for n in (100,200,400,800):
    err = difference_check(n)
    assert err < previous/3.7
    previous = err
    print(f"{n:4d}   {err:.4e}")
print("Kernel minors across cut 0.45, checked at 80 and 120 decimal digits")
for n in (2,4,6,8):
    a,b = minor(n,80), minor(n,120)
    assert a != 0 and abs(a/b-1) < Decimal("1e-25")
    print(f"{n:2d}    {a:.5E}")
print(f"Inverse block identity passed. Zero future trace, future max |p| {block_check():.7f}")
print("Three precomputed deadline accumulators matched a direct matrix solve.")
print("Moment observer, relative sup error over grid, continuum bound")
print("states    RK4 512    RK4 1024    bound")
def report(value):
    return "<1.0e-12" if value < 1e-12 else f"{value:.2e}"


for m in (1,2,4,6):
    a,b = recover(512,m),recover(1024,m)
    upper = .2*(.9**2/(16*1.9))**m
    assert a < upper and b < upper
    print(f"{2*m:3d}      {report(a)}   {report(b)}    {upper:.2e}")
