"""R239. Classical delay, clock comparison constants and outgoing kernel checks.

Run with python -B delay.py. The integrations are numerical checks. The proof,
including uniform-in-time control, is in Delay.md and uses no quadrature.
"""
from math import cosh, exp, log, pi, sqrt
import numpy as np

AMP2 = 2 + sqrt(3)


def parameters(copies, b):
    return 4*copies/b**2, (copies + .5)/b**2 - .75


def sigma_bound(t, n, copies, b):
    q2 = 2*copies*AMP2/n**2
    initial = 4*copies + b*b*q2/4
    return (t-1)*(q2/4 + initial/(4*n**2)) + initial/(2*n**2)


def ode(n, copies, b, mesh):
    # q=N sqrt(t) x, p=b (sqrt(t) x)', two Cartesian components.
    # All copies contribute equally to scalar energies, regardless of sign.
    k, power = parameters(copies, b)
    a = sqrt(AMP2)
    y = np.array([a, 0., b*a/(2*n), 1/a, 0., 0.])
    h0 = 2*copies*(2 + b*b*a*a/(4*n*n))

    def rhs(t, y):
        z, w, p, r, _, _ = y
        c = b/(2*n*t)
        v = n/b
        h = copies*((p-c*z)**2+(r-c*w)**2+z*z+w*w)
        return np.array([v*p, v*r, -v*(1+c*c)*z, -v*(1+c*c)*w,
                         (power+.5)/t+h/b**2, copies*b*b*(z*z+w*w)/(2*n*n*t**3)])

    dt = 1/(mesh*n)
    err = maxratio = 0.
    for i in range(2*mesh*n):
        t = 1+i*dt
        j1 = rhs(t, y)
        j2 = rhs(t+dt/2, y+dt*j1/2)
        j3 = rhs(t+dt/2, y+dt*j2/2)
        j4 = rhs(t+dt, y+dt*j3)
        y += dt*(j1+2*j2+2*j3+j4)/6
        t += dt
        z, w, p, r, sigma, loss = y
        completed = copies*(p*p+r*r+(1+(b/(2*n*t))**2)*(z*z+w*w))
        err = max(err, abs(completed+loss-h0), abs(z*r-w*p-1))
        diff = sigma - (power+.5)*log(t)-k*(t-1)
        maxratio = max(maxratio, abs(diff)/sigma_bound(t,n,copies,b))
    assert maxratio < 1 and err < 1.e-7
    return err, maxratio, diff


def log_integral(start, t, k, power, b):
    # exp(k(t-1))*t^power/(b*k) times a scaled integral.
    # Exponential tail beyond x=44 is at most exp(-44) in that integral.
    assert t > start and power >= 0.
    x = np.linspace(0., min(44.,k*(t-start)), 2049)
    f = np.exp(-x)*(1-x/(k*t))**power
    integral = (x[1]/3)*(f[0]+f[-1]+4*f[1::2].sum()+2*f[2:-1:2].sum())
    return k*(t-1)+power*log(t)-log(b*k)+log(integral)


def deadline(start, logd, k, power, b):
    a = start
    t = 1 + (logd-power*log(logd/k)+log(b*k))/k
    c = max(start+1.,t+1.)
    assert log_integral(a,c,k,power,b) > logd
    for _ in range(54):
        mid = (a+c)/2
        if log_integral(start,mid,k,power,b) > logd:
            c = mid
        else:
            a = mid
    return c


def thresholds():
    n = 10**6
    for copies, exit_u in [(1,2), (2,4), (2,6)]:
        k, power = parameters(copies,1.)
        end = exp(exit_u) + pi
        bound = sigma_bound(end+1,n,copies,1.)
        logd = .5*log(n/(4*pi))
        logdelta = logd+bound-k*(end-1)-power*log(end)
        assert logdelta < 0
        logtau = log_integral(1.,end,k,power+.5,1.)
        print(f"pairs={copies} u={exit_u} axial_end={end:.6f} "
              f"log10(extra upper)={logdelta/log(10):.4f} "
              f"log10(tau at axial end, leading)={logtau/log(10):.4f}")
    for copies,b in [(1,1.),(2,.95),(2,1.),(2,1.05)]:
        k, power = parameters(copies,b)
        s = exp((2 if copies == 1 else 6)*b)
        factor = 2*cosh(k*b*pi)
        print(f"pairs={copies} b={b:.2f} round increment={log(factor)/k:.10f} "
              f"proper multiplier={factor:.7g}")
        for ld in (6000., 30000., 150000.):
            early = deadline(s,ld,k,power,b)
            late = deadline(s+b*pi,ld,k,power,b)
            asym = 1+(ld-power*log(ld/k)+log(b*k))/k
            ratio = exp(log_integral(1.,late,k,power+.5,b)-ld-.5*log(late))
            assert 0 <= late-early < 1.e-8
            assert abs(late-asym) < .002 and abs(ratio-1) < .001
            print(f"  logD={ld:6.0f} T={late:12.6f} T-asym={late-asym:10.7f} "
                  f"tau/(D sqrt T)={ratio:.8f}")


def clock():
    a0 = (8*pi+21)/(2*pi)
    a1 = 1.5*a0+8.5/(2*pi)
    f2 = 4*pi*pi/sqrt(3)
    g0 = 2*pi/3
    pulse = .5*f2+2*g0*(2*pi/sqrt(3))+sqrt(3)*pi*pi/2+3*g0*g0
    assert pulse < 49 and 16*f2 < 365
    ext = pi*a1+pi*pi*a0/2
    assert ext < 76 and 6*49+ext < 370
    print(f"pulse={pulse:.6f} cutoff loss coefficient={16*f2:.6f} "
          f"B0={a0:.6f} B1={a1:.6f} exterior={ext:.6f}")
    p = np.linspace(.5,1.5,16385)
    m = .5-.5*np.cos(pi*np.clip(4*np.minimum(p-.5,1.5-p),0,1))
    worst = 0.
    count = 0
    for n in (4, 16, 64):
        for gap in (1.,2.,5.):
            for r in (0., .5, 2., 10.):
                oscillating = m*np.exp(-1j*n*(gap*p+r*p*p/2))
                for j, constant in enumerate((a0,a1)):
                    sum_kernel = (oscillating*p**j).sum()*(p[1]-p[0])
                    kernel = abs(sum_kernel)*n/(2*pi)
                    worst = max(worst, kernel*n*(gap+r/2)**2/constant)
                    count += 1
    assert 0 < worst < 1
    print(f"{count} outgoing Fourier tests, max sampled ratio to bound={worst:.6f}")
    for n in [1024,10**4,10**6]:
        print(f"N={n} uniform flag failure bound={min(1., (370/n+365/n**2)**2):.8g}")


if __name__ == "__main__":
    print("RK4: max energy/charge drift, max sigma error fraction, signed final sigma error")
    for copies,b in [(1,.95),(2,1.05)]:
        for n in (8,32,128):
            coarse = ode(n,copies,b,64)
            fine = ode(n,copies,b,128)
            assert abs(coarse[2]-fine[2]) < 1.e-7
            print(f"pairs={copies} b={b} N={n:3}  "
                  f"{coarse[0]:.3g} -> {fine[0]:.3g}  {fine[1]:.6f}  {fine[2]:+.7g}")
    print("Finite scale, hbar=1, b=1, N=10^6")
    print("The one-pair row uses the original Crossing packet at exit.")
    thresholds()
    clock()
