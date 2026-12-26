"""R215: free and interacting radial charge tests. Python 3 + NumPy.

Set X=r*u, Y=r*v on a uniform half-line grid. Dirichlet data at r=0
implement regular radial fields without dividing by zero. The outer wall
lies beyond 80+2*T and a guard diagnostic checks numerical tails. No
periodic continuation. A centered second difference is the gradient of
the nearest-neighbor Hamiltonian. Each step composes three drift-kick-drift
Verlet steps with fourth-order symmetric Yoshida weights. Without linear
mixing each discrete U(1) charge is conserved in exact arithmetic. Adding
|u-v|^2/2 to the potential gives opposite charge transfers through the
two force terms, preserving only the sum. Energy here is the continuous-time
grid Hamiltonian, not a modified invariant of the stepper.

Common 4*pi factors cancel. Q0 = 4*pi*integral (r f)^2 dr is the reference
charge at unit phase velocity for one field. Use trapezoidal quadrature,
including half the endpoint at radius 80. Report Im(conj(phi)*phi_t).
Local charge ratios are not probabilities. This finite-time test does not
establish asymptotic trapping or stability. Track the binding diagnostic
d = (Qu - Qv - E)/Q0 and tail = gamma*W(r>80)/Q0 as in Bind.lean.
With linear mixing the velocities start at 1.05i f and 0.95i f to show
exchange. Then d = (Qu + Qv - E)/Q0 and E includes the mixing term.
An independent free-field check uses exact oscillator evolution of a
finite sine series on the same interval, without time stepping.
"""
import numpy as np

T = 400
WALL = 1000
RADIUS = 80
TIMES = (0, 40, 80, 120, 160, 200, 240, 280, 320, 360, 400)


def sq(z):
    return z.real*z.real + z.imag*z.imag


def initial(r):
    s = np.clip((r-40)/40, 0., 1.)
    return r*(1-s)**3*(1+3*s+6*s*s)


def free_sine(h, t):
    # Sine coefficients from an odd extension. The time evolution here
    # uses the continuous dispersion relation on the sine basis.
    n, idx = round(WALL/h), round(RADIUS/h)
    f = initial(h*np.arange(n+1))
    z = np.concatenate([f, -f[-2:0:-1]])
    coeff = -np.fft.fft(z).imag[1:n]/n
    k = np.pi*np.arange(1, n)/WALL
    q0 = sq(f).sum()

    def reconstruct(a):
        odd = np.concatenate([[0], a, [0], -a[::-1]])
        return 0.5j*np.fft.fft(odd)[1:idx+1]

    result = []
    for speed, sign in ((1, 1), (2, -1)):
        w = np.sqrt(1+(speed*k)**2)
        c, s = np.cos(w*t), np.sin(w*t)
        x = reconstruct(coeff*(c+sign*1j*s/w))
        p = reconstruct(coeff*(-w*s+sign*1j*c))
        j = (x.conj()*p).imag
        result.append((j[:-1].sum()+0.5*j[-1])/q0)
    return np.array(result)


def simulate(h, gamma, mixing):
    # Halve the mixed step to resolve the additional oscillation frequency.
    dt = h/(8 if mixing else 4)
    r = h*np.arange(round(WALL/h)+1)
    r2 = r[1:-1]**2
    idx = round(RADIUS/h)
    assert WALL > RADIUS+2*T and r[idx] == RADIUS
    x = initial(r).astype(complex)
    y = x.copy()
    p, q = (1.05j*x, .95j*y) if mixing else (1j*x, -1j*y)
    sign = 1 if mixing else -1
    X, Y, P, Q = (z[1:-1] for z in (x, y, p, q))
    q0 = h*sq(X).sum()

    def diagnostics():
        a, b = sq(X), sq(Y)
        binding = gamma*a*b/(r2+a+b)
        tail = h*(binding[idx:].sum()+.5*binding[idx-1])/q0
        base = .5*(sq(P)+sq(Q)+a+b) - binding
        if mixing:
            base += .5*sq(X-Y)
        edges = .5*(sq(np.diff(x))+4*sq(np.diff(y)))/h**2
        energy = h*(base.sum()+edges.sum())
        jx = X.real*P.imag-X.imag*P.real
        jy = Y.real*Q.imag-Y.imag*Q.real
        local = [h*(j[:idx-1].sum()+.5*j[idx-1])/q0 for j in (jx,jy)]
        global_q = np.array([h*j.sum()/q0 for j in (jx,jy)])
        guard = max(np.abs(z[-round(20/h):]).max() for z in (x, y, p, q))
        return energy, global_q, local, guard, tail

    # Spatial energy uses |(r phi)'|^2, equivalent to r^2 |phi'|^2
    # after integration because the boundary term vanishes.
    def kick(t):
        fx = (x[:-2]+x[2:]-2*X)/h**2 - X
        fy = 4*(y[:-2]+y[2:]-2*Y)/h**2 - Y
        if gamma:
            a, b = sq(X), sq(Y)
            c = 2*gamma/(r2+a+b)**2
            fx += (c*b*(r2+b))*X
            fy += (c*a*(r2+a))*Y
        if mixing:
            diff = X-Y
            fx -= diff
            fy += diff
        P[:] += t*fx
        Q[:] += t*fy

    w1 = 1/(2-2**(1/3))
    w0 = 1-2*w1
    drifts = (dt*w1/2, dt*(w1+w0)/2)
    stages = ((drifts[0], dt*w1), (drifts[1], dt*w0), (drifts[1], dt*w1))
    e0 = diagnostics()[0]
    records = []
    worst = np.zeros(3 if mixing else 4)
    if mixing:
        qmin, qmax = np.full(2, np.inf), np.full(2, -np.inf)
    lowest = np.full(2, np.inf)
    d_min, tail_max = np.inf, 0.
    steps = round(1/dt)
    for i in range(T*steps+1):
        energy, charges, local, guard, tail = diagnostics()
        if mixing:
            worst = np.maximum(worst, [abs(energy/e0-1), abs(charges.sum()-2), guard])
            qmin, qmax = np.minimum(qmin, charges), np.maximum(qmax, charges)
        else:
            worst = np.maximum(worst, [abs(energy/e0-1),
                                       abs(charges[0]-1), abs(charges[1]+1), guard])
        lowest = np.minimum(lowest, [local[0], sign*local[1]])
        d_min = min(d_min, charges[0]+sign*charges[1]-energy/q0)
        tail_max = max(tail_max, tail)
        if i % steps == 0:
            records.append(local)
        if i == T*steps:
            break
        for d, k in stages:
            X[:] += d*P
            Y[:] += d*Q
            kick(k)
        X[:] += drifts[0]*P
        Y[:] += drifts[0]*Q
    assert np.all(worst < [1e-5] + [1e-10]*(len(worst)-2) + [1e-25])
    assert np.all(lowest > 0)
    if gamma:
        assert 0 < 2*tail_max < d_min
        assert np.all(lowest >= (d_min-tail_max)/(2*gamma))
    else:
        assert d_min < 0
    print(f"h={h:g} dt={dt:g} Q0/(4*pi)={q0:.8f} E0/Q0={e0/q0:.9f}")
    if mixing:
        print("  max |dE/E0|, |d(Qu+Qv)/Q0|, outer guard", *(f"{v:.2e}" for v in worst))
        print(f"  global Qu/Q0 [{qmin[0]:.8f}, {qmax[0]:.8f}]"
              f" Qv/Q0 [{qmin[1]:.8f}, {qmax[1]:.8f}]")
        print("  min Qu80/Q0, min Qv80/Q0", *(f"{v:.8f}" for v in lowest))
    else:
        print("  max |dE/E0|, |dQu/Q0|, |dQv/Q0|, outer guard", *(f"{v:.2e}" for v in worst))
        print("  min Qu80/Q0, min -Qv80/Q0", *(f"{v:.8f}" for v in lowest))
    print(f"  min d={d_min:.9f} max tail={tail_max:.9f}")
    return np.array(records)


def main():
    print(f"R215 r*field, wall {WALL}, diagnostics every time step from 0 to {T}")
    print("Outer guard: largest |r*field| or |r*field_t| in last 20 radius units")
    for gamma, mixing in ((0.25, False), (0., False), (0.25, True)):
        print(f"\ngamma={gamma:g}")
        if mixing:
            print("Linear mixing +|u-v|^2/2; u_t=1.05i f, v_t=0.95i f; d=(Qu+Qv-E)/Q0")
        coarse, fine = [simulate(h, gamma, mixing) for h in (.5, .25)]
        print("max |coarse-fine| on local ratios at integer times", *(f"{v:.3e}" for v in
                                                    np.max(abs(coarse-fine), axis=0)))
        if not gamma:
            check = free_sine(.125, T)
            print(f"free sine series h=0.125 at t={T}", *(f"{v:.8f}" for v in check))
            assert np.max(abs(check-fine[-1])) < 1e-4
        print("  t     Qu80 coarse   Qv80 coarse     Qu80 fine     Qv80 fine    [units of Q0]")
        for t in TIMES:
            print(f"{t:3}", *(f"{v:13.8f}" for v in (*coarse[t], *fine[t])))


if __name__ == "__main__":
    main()
