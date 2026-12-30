"""R451. Independent numerical checks for Window.md and First.md.
Python 3.11, NumPy, SciPy. No inputs. All probabilities are unconditional.
"""
import os
for name in ("MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[name] = "1"

import numpy as np
from scipy.linalg import expm

pi = np.pi


def check(ok):
    if not ok:
        raise ArithmeticError("Numerical comparison failed")


def verify_grid(n, tau):
    # Discrete Fourier inversion of the proposed real return, after shifting
    # its frequencies to 0,...,n. The sample count excludes aliasing.
    c = np.cos(pi*tau/2)
    target = 1/np.cosh(n*np.arccosh(1/c))
    k = np.arange(n+1)
    points = 4*n+3
    theta = pi*np.arange(points)/points
    co = np.zeros(n+1)
    co[-1] = target
    val = np.polynomial.chebyshev.chebval(np.cos(theta)/c, co)
    p = np.fft.fft(val*np.exp(1j*n*theta))/points
    check(np.max(abs(p.imag)) < 2e-12 and np.max(abs(p[n+1:])) < 2e-12)
    p = p[:n+1].real
    check(min(p) >= -2e-12 and abs(sum(p)-1) < 2e-12)
    check(np.max(abs(p-p[::-1])) < 2e-12)
    s = np.linspace(tau, 1., 2001)
    ret = np.exp(-1j*pi*np.outer(s,k)) @ p
    check(abs(np.max(abs(ret))-target) < 3e-12)
    # Dual certificate. Signed interpolation weights of total variation one
    # give the same positive number on every centered pure mode. Folding a
    # negative x uses parity to move its delay into the actual read interval.
    if n:
        x = c*np.cos(pi*k/n)
        alpha = (-1.)**k/(1-x)
        alpha[[0,-1]] *= .5
        alpha /= sum(abs(alpha))
        alpha[x < 0] *= (-1.)**n
        nodes = np.arccos(abs(x))
        modes = np.exp(1j*np.outer(nodes,2*k-n))
        check(np.max(abs(alpha @ modes.real-target)) < 3e-12)
        check(np.max(abs(modes @ p-np.sign(alpha)*target)) < 3e-12)
    bound = 4*np.arccos(tau)*np.arccosh(max(1.,1/target))/(pi*tau)
    check(bound <= n*pi+3e-10)


def window():
    for n in (0,1,2,3,4,7,8,11,16,21):
        for tau in (.02,.09,.24,.37,.52):
            verify_grid(n,tau)
    print("50 grids. Fourier weights, primal returns and general lower bound passed.")
    print("45 nonconstant grids also passed the signed extrema dual certificate.")
    print("Worst blank probability 0.001. Width / (2 arcosh(1/delta) / tau).")
    print("    tau    levels     lower      grid")
    v = np.arccosh(1/np.sqrt(.001))
    for tau in (.4,.1,.025,.005,.001):
        y = pi*tau/2
        z = np.arctanh(np.sin(y))
        n = int(np.ceil(v/z))
        low = 2*np.arccos(tau)/pi
        high = n*y/v
        check(low <= high and (n-1)*z < v <= n*z)
        print(f"{tau:7.3f} {n+1:8d} {low:10.6f} {high:10.6f}")


def first(wt, b, t, rate):
    # wt[k] = sum of p[j]*p[j+k]. The cosine sum has doubled positive lags.
    x = b*np.arange(1,len(wt))
    q = np.exp(-rate*t)
    j1 = rate*q*(wt[0]*t+2*(wt[1:] @ (np.sin(x*t)/x)))
    j2 = rate**2*q*(wt[0]*t*t/2+4*(wt[1:] @ (np.sin(x*t/2)/x)**2))
    # All counts in a commuting comparison detector C_plus=0. The characteristic
    # function of total minus time is [1,1] exp(t G) [1,0]^T for the two-state
    # flip generator G with i*x added to its minus entry. Subtract zero jumps.
    v = 1j*x/2
    z = np.sqrt(rate**2+v*v)
    s = np.full_like(z,t)
    np.divide(np.sinh(t*z),z,out=s,where=z!=0)
    phi = np.exp((v-rate)*t)*(np.cosh(t*z)+(rate-v)*s)
    full = wt[0]*(1-q)+2*(wt[1:] @ (phi.real-q))
    check(j1 >= 0 and j2 >= 0 and j1+j2-1e-12 <= full <= 1-q+1e-12)
    return j1, j2, full


def direct(p, b, a, t, rate):
    # Separate dense master-equation calculation for small positive gaps
    # and for the commuting case. Pointer Hamiltonians are used directly.
    m = len(p)
    eye = np.eye(m)
    u = np.sqrt(p)
    P = np.outer(u,u)
    def evolve(H):
        return -1j*(np.kron(H,eye)-np.kron(eye,H))
    plus = evolve(a*(eye-P))
    minus = evolve(np.diag(a+b*np.arange(m)))
    flips = rate*np.eye(m*m)
    G = np.block([[plus-flips,flips],[flips,minus-flips]])
    rho = (expm(t*G) @ np.r_[P.ravel(),np.zeros(m*m)]).reshape(2,m,m)
    check(abs(np.trace(rho.sum(axis=0))-1)<1e-11)
    return (u @ rho.sum(axis=0) @ u).real - np.exp(-rate*t)


def uniform(B, m, t):
    r = min(m,int(np.floor(B*t/pi))+1)
    b = min(B/(r-1),2*pi/(t*(1+r**(-1/3))))
    wt = (r-np.arange(r,dtype=float))/float(r)**2
    check(b*(r-1) <= B*(1+1e-13) and t < 2*pi/b <= 2*t+1e-12)
    return wt,b


def triangle(M):
    # Lag weights by one zero-padded autocorrelation.
    p = (M-abs(np.arange(1-M,M,dtype=float)))/M**2
    n = 4*M
    wt = np.fft.irfft(abs(np.fft.rfft(p,n))**2,n)[:len(p)]
    check(abs(wt[0]-(2*M*M+1)/(3*M**3)) < 1e-13)
    return wt


def small():
    for rate in (.4, 1., 2.5):
        for t in (.37,1.):
            for m in (3,5,9):
                for b in (pi,2*rate):
                    p = np.ones(m)/m
                    wt = np.correlate(p,p,mode="full")[m-1:]
                    j1,j2,all0 = first(wt,b,t,rate)
                    check(abs(direct(p,b,0.,t,rate)-all0)<1e-11)
                    for a in (1.,4.*m):
                        check(j1+j2-1e-11 <= direct(p,b,a,t,rate) <= 1-np.exp(-rate*t)+1e-11)
    print("36 commuting all-count probabilities agree with independent dense evolution.")
    print("72 positive-gap evolutions satisfy the one-plus-two event bound.")


def limits():
    t,rate = .7,1.
    c = rate*np.exp(-rate*t)*(1+rate*t)
    print("First reading T=0.7, rate 1. Ratios to c * max(pi/B, T/(2m)).")
    print("J1 and J2 hold for every a. Jall0 uses C_plus=0, including all counts.")
    print("   BT/(pi m)      m    levels     J1       J2     J1+J2    Jall0")
    for ratio in (.6,1.6,2.,5.):
        for m in (32,512,8192,131072):
            B = ratio*m*pi/t
            wt,b = uniform(B,m,t)
            j1,j2,all0 = first(wt,b,t,rate)
            h = np.sqrt(B/t)
            base = c*max(pi/B,t/(2*m))
            floor = c*max(t/(2*m),pi/(B+2*h)*max(0,1-4/(pi*t*h))**2)
            check(j1+j2 >= floor-1e-12)
            print(f"{ratio:10.1f} {m:8d} {len(wt):8d} {j1/base:8.5f} {j2/base:8.5f}"
                  f" {(j1+j2)/base:8.5f} {all0/base:8.5f}")
        check(abs(j1/base-1/(1+rate*t)) < .015 and abs(all0/base-1)<.025)
    print("Triangular pointer. Limiting M*J and ratio %.7f, %.7f." % (2*c/3,4/3))
    print("       M     M*(J1+J2)     M*Jall0   Jall0/base")
    for M in (12,48,192,1024,16384):
        j1,j2,all0 = first(triangle(M),pi,t,rate)
        base = c*max(1/(2*(M-1)),t/(2*(2*M-1)))
        print(f"{M:8d}    {M*(j1+j2):10.7f}    {M*all0:9.7f}   {all0/base:10.7f}")
    check(abs(all0/base-4/3) < .001)
    print("All comparisons passed. Finite examples do not establish the asymptotic theorem.")


if __name__ == "__main__":
    window()
    small()
    limits()
