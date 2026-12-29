"""Autonomous record under repeated inspections. Uses only NumPy beyond stdlib."""
from fractions import Fraction as F
from math import ceil, cosh, factorial, pi, sin, sinh, sqrt
import numpy as np


def finite_exclusion():
    # Conservative rational enclosures. Use 3.14 < pi < 3.142.
    b, q, n = F(61,20), F(1,10), 9000
    lo, hi = F(314,100), F(3142,1000)
    assert 1+(n*hi/b)**2 < 10000**2
    # t1 < 1.5 and t3 > 2.5
    assert 1+(hi/b)**2 < F(9,4) and 1+(3*lo/b)**2 > F(25,4)
    sl = sum(b**k/factorial(k) for k in range(1,40,2))
    cl = sum(b**k/factorial(k) for k in range(0,40,2))
    tail = 2*b**40/factorial(40)
    su, cu = sl+tail, cl+tail
    left = sl/b + 2*b*sl/(b*b+hi*hi)
    rem = 2*b*su/(n*lo*lo)
    right = cl-su/b-sum(2*b*su/(b*b+(j*lo)**2) for j in (1,2))-rem
    D = q*cu-1+(1-q)*rem
    assert right>0 and left>0 and D>0
    u = max(0,q-D/left)
    v = max(0,q-D/right)
    fail = u*u+max(0,v-q*q)**2/2
    assert fail > F(1052,100000)
    print("B=3.05 R=10000 two-read contradiction, certified failure > 0.01052")


def known_failure():
    # R304-style single-look latch. The second inspection exposes it.
    n = 64
    b = n*np.arccos(1/np.cosh(np.arccosh(10.)/n))
    def amp(t):
        v = np.clip(np.cos(b*t/n)/np.cos(b/n),-1.,1.)
        return np.cos(n*np.arccos(v))*.1
    t = n/b*np.arccos(np.cos(b/n)*np.cos(2*pi/n))
    assert 2<t<5 and b*5/n<=pi-b/n
    loss = amp(1)**2+(amp(t)-amp(1)*amp(t-1))**2
    assert loss > .018
    print("Single-read design at %.6f, second read %.6f, joint failure %.6f"%(b,t,loss))


def rank_test():
    rng = np.random.default_rng(883)
    count = 0
    for d in range(3,11):
        for k in range(1,d):
            P = np.diag(np.arange(d)>=k).astype(float)
            for r in {1,k}:
                Q = np.diag(np.arange(d)<r).astype(float)
                U = np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))[0]
                A = P@U
                S = np.zeros_like(P,dtype=complex)
                v = Q
                for j in range(1,14):
                    v = A@v@A.conj().T
                    S += v
                    assert np.linalg.eigvalsh(P-S).min()>-1.e-10
                    assert j*np.trace(v).real <= d-k+1.e-10
                    count += 1
    print("Projective trace bounds passed, %d matrix checks"%count)


def finite_window(R):
    P = 4*ceil(R)
    x = pi/P
    n = 2*ceil(3.3*P/pi)
    M = P//2
    B = n*x
    L = n//2+M-1
    width = 2*pi*L/P
    assert width<6.6+pi+1.e-12
    def amp(t):
        y = np.cos(x*t)/np.cos(x)
        z = np.where(abs(y)<=1, np.cos(n*np.arccos(np.clip(y,-1.,1.))),
                     np.cosh(n*np.arccosh(np.maximum(abs(y),1.))))
        g = z/np.cosh(n*np.arccosh(1/np.cos(x)))
        w = (np.sinc(t/2)/np.sinc(t/P))**2
        return g*w
    cap = (1+3*pi+(1+pi*pi/4)*B)/cosh(B)
    assert cap**2 < .01
    return P,L,amp,cap


def second_window(R,B):
    # Truncated periodization, numerical diagnostic only.
    P = 4*ceil(R)+4
    L = int((B+4*pi)*P/(2*pi))
    def raw(t):
        z = (t*t-1)
        return np.where(z>=0,np.cos(B*np.sqrt(np.maximum(z,0.))),
                        np.cosh(B*np.sqrt(np.maximum(-z,0.))))*np.sinc(t)**4/cosh(B)
    def amp(t):
        s = ((t+P/2)%P)-P/2
        return sum(raw(s+P*j) for j in range(-32,33))
    return P,L,amp


def weight_test(P,L,amp):
    grid = np.arange(8*L)*P/(8*L)
    w = np.fft.fft(amp(grid))/len(grid)
    assert np.max(abs(w.imag))<3.e-10 and w.real.min()>-3.e-10
    assert np.max(abs(w[L+1:-L]))<3.e-10
    line = np.arange(-L,L+1)
    weights = np.maximum(w[line].real,0.)
    assert abs(weights.sum()-1.)<1.e-8
    weights /= weights.sum()
    return 2*pi*line/P,weights


def inspect(times,freq,w):
    psi0 = np.sqrt(w)
    z = psi0.copy()
    last = 0.
    losses = []
    for t in times:
        z = z*np.exp(-1j*freq*(t-last))
        c = np.vdot(psi0,z)
        z -= c*psi0
        last = t
        losses.append(c)
    u = np.exp(-1j*np.outer(times,freq))
    c = np.asarray(losses)
    G = (u*w)@u.conj().T
    F = np.linalg.norm(c)**2
    assert abs(F+np.vdot(z,z).real-1)<1.e-10
    assert np.max(abs(np.tril(G)@c-u@w)) < 1.e-10
    assert abs(F+np.vdot(c,G@c).real-2*np.vdot(c,u@w).real) < 1.e-10
    return F


def pulses():
    rng = np.random.default_rng(168)
    total = 0
    for R in (2,7,16,32):
        p,l,f,cap = finite_window(R)
        nu,w = weight_test(p,l,f)
        values = []
        for n in (1,7,50,301):
            for times in (np.linspace(1,R,n),np.sort(rng.uniform(1,R,n)),
                          1+(R-1)*np.linspace(0,1,n)**7):
                err = inspect(times,nu,w)
                assert err<=cap**2+1.e-11
                values.append(err)
                total += 1
        print("R=%2d levels<=%3d width %.6f guaranteed <=%.6f max tried %.3g"%
              (R,len(w),nu.max(),cap**2,max(values)))
    for B in (2.,4.,6.,9.):
        p,l,f = second_window(12,B)
        nu,w = weight_test(p,l,f)
        for n in (5,17,101,240):
            for times in (np.linspace(1,12,n),np.sort(rng.uniform(1,12,n))):
                inspect(times,nu,w)
                total += 1
    print("First-failure identities and repeated projections passed on %d schedules."%total)


def interpolation_test():
    rng = np.random.default_rng(672)
    n = 4096
    for B in (1.5,3.,6.,11.):
        j = np.arange(n+1)
        w = 2*B*sinh(B)/(B**2+(j*pi)**2)
        w[0] /= 2
        t = np.sqrt(1+(pi*j/B)**2)
        assert 0 < cosh(B)-sum(w) < 2*B*sinh(B)/(pi*pi*n)
        a = (-1)**j*w
        for x in np.r_[rng.uniform(-B,B,24),0.,B/2,B]:
            y = a*np.exp(-1j*x*t)
            assert abs(sum(y).real-1) <= 2*B*sinh(B)/(pi*pi*n)+1.e-8
            if abs(x)<=B/2:
                # Monotone phase increments yield the weighted tail bound.
                assert np.all(abs(np.cumsum(y[::-1])[::-1])<=4*w+1.e-10)
    print("108 finite interpolation tails passed.")


if __name__=="__main__":
    assert __debug__
    finite_exclusion()
    known_failure()
    rank_test()
    pulses()
    interpolation_test()
    print("Constructed models only. The asymptotic argument is a written proof.")
