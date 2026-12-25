"""Forward clock gate. Python 3 standard library, no input files."""
from fractions import Fraction as F
from math import exp, log, sqrt

LAWS = {
    "quadratic": (lambda u: sqrt(2*u), lambda w: w),
    "cubic": (lambda u: (6*u-4)**(1/3), lambda w: w*w/2),
    "exponential": (lambda u: 2+log(u/2), lambda w: 2*exp(w-2)),
}
SETTINGS = (-.4, -.2, .2, .4)


def slope(z, lo, hi):
    u = (z-lo)/(hi-lo)
    return 30*u*u*(1-u)*(1-u)/(hi-lo) if 0 < u < 1 else 0.


def solve(name, f, h, delta, z0, corrected):
    """s=1, q=0, V=0. Integrate the physical variables (d,Y,R)."""
    inv, speed = LAWS[name]
    lo, hi = (.015, .06) if corrected else (.05*delta, .20*delta)
    start = 1-delta
    initial_d = (1+delta*(1-f))/start if corrected else 1.
    y0 = start*z0 if corrected else z0
    state = (initial_d, y0, 0.)
    assert z0 < lo

    def field(a, row):
        d,y,_ = row
        assert 3/32 < d < 3
        u = a*d + f + (1-f)*a
        w = inv(u)
        t = 1/speed(w)
        if corrected:
            kick = h*slope(y/a,lo,hi)
            return ((kick-d-1+f)/a, a*t+y/a, t)
        assert .15 < d < 2.4 and a*t > .28
        return (h*slope(y,lo,hi), a*t, t)

    def add(row, derivative, scale):
        return tuple(x+scale*v for x,v in zip(row, derivative))

    steps = 2048
    dt = delta/steps
    for j in range(steps):
        a = start+j*dt
        k1 = field(a,state)
        k2 = field(a+dt/2,add(state,k1,dt/2))
        k3 = field(a+dt/2,add(state,k2,dt/2))
        k4 = field(a+dt,add(state,k3,dt))
        state = tuple(x+dt*(u+2*v+2*w+r)/6
                      for x,u,v,w,r in zip(state,k1,k2,k3,k4))
    d,y,R = state
    assert y > hi and 3/32 < d < 3
    return inv(1+d), y, R


def classical():
    print("Frame correction, 72 trajectories. Max absolute errors:")
    print("Columns checked: shift, dust slope and radiation slope.")
    for name, (_,speed) in LAWS.items():
        errors = [0.]*3
        for f in (0., .5, 1.):
            for h in SETTINGS:
                a,b = [solve(name,f,h,.2,z,True) for z in (0.,.01)]
                ratio = speed(2)/speed(2+h)
                errors[0] = max(errors[0],abs(a[0]-2-h),abs(b[0]-2-h))
                errors[1] = max(errors[1],abs((b[1]-a[1])/.01-ratio))
                errors[2] = max(errors[2],abs((b[2]-a[2])/.01-(ratio-1)))
        assert max(errors)<1e-6, errors
        print(f"{name:14} all three below 0.000001")
    print("No correction, 216 trajectories. Max relative displacement error:")
    print("width    bound      quadratic   cubic       exponential")
    for delta in (.02,.01,.005):
        limit = exp(1.1*delta)-1
        errors = []
        for name in LAWS:
            errors.append(max(abs((solve(name,f,h,delta,z,False)[0]-2)/h-1)
                              for f in (0.,.5,1.) for h in SETTINGS
                              for z in (0.,.025*delta)))
        assert max(errors)<limit
        print(f"{delta:.3f}    {limit:.6f}   "+"    ".join(f"{e:.6f}" for e in errors))
    assert exp(.022)<1.023 and 2*exp(.41)-1 < 2.4 and 1.59**2/2-1>.15
    h = F(2,5)
    gap = h**4
    assert gap == F(16,625)
    lower = gap/(2+F(5,2))
    assert lower>F(56,10000)
    print(f"Late-law challenge at h=2/5: charge gap {gap}, minimax step error >= {lower}.")


def quantum():
    print("Hard charge interval. Exact rational certificates using 3 < pi < 22/7.")
    # Any differentiable W, X_s <= 4/5; hbar=1/100, B=2.
    short = F(1,100)*2*F(4,5)/(2*3*F(1,100))
    assert short == F(4,15)
    print(f"Short-time mean displacement ratio < {short} at A=0.01.")
    # Affine benchmark. s=nu=1, h=+-2/5, gate width 1/5.
    A, h, width, hb = F(1,4), F(2,5), F(1,5), F(1,10**4)
    bulk, B = 8,12
    h2, h3 = 15*h/(8*width),12*h/width**2
    freq = 4*F(22,7)/bulk
    C = h3*freq**3/6+h2**2*freq**4/8
    norm = C*(hb**2+h*A*hb)
    assert C<89 and norm<F(9,10000) and B*norm/h<F(27,1000)
    assert 10-bulk/2-h>4 and 10+bulk/2+h<16
    assert 4>24*F(1,16) and 16/F(3,4)<24
    print("Affine packet: C < 89, state norm error < 0.0009, relative mean error < 0.027.")
    print("All checks passed. No physical experiment.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable Python assertions.")
    classical()
    quantum()
