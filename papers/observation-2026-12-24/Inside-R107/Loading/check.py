"""R107. Nonlinear source histories, radial Einstein data and local clock scales.
Python 3 + NumPy. All geometric variables below use A as length unit."""
from math import pi, sqrt, exp, sin, erfc
import numpy as np

TMAX = .102
floor, ceiling = .59, 1.42
load = .01
gauge = .005
dust = .005


def bounds():
    cmax = 2*sqrt(4+load)
    assert 1-cmax*TMAX > floor
    assert 1+cmax*TMAX+load*TMAX**2/floor < ceiling
    assert (ceiling/floor)**(1/3) < 1.5
    density = (4+load*ceiling)/floor**2
    assert 2*sqrt(density)/3 < 2.3 and 4*density/3 < 16
    assert TMAX/floor**(1/3)+.01 < .14
    lo = 8*.099/(1+cmax*.001)**(5/3)-2*load*TMAX**2/floor**(8/3)
    hi = 8*.001*.101+2*load*TMAX**2
    assert lo > .785 and hi < .00102
    t = .099
    f0, f1, f2 = sqrt(20/(7*t)), sqrt(240/(7*t**3)), sqrt(1440/t**5)
    var = sqrt(1.5)/(2*pi)*(f1+2.3*f0)*(f2+2.3*f1+16*f0)
    assert var < 501000
    print(f"Uniform bounds: E/d >= {lo:.6f} (rounded), |B|/d <= {hi:.8f}, A^4 Var <= {var:.3f}")
    assert min(.785-.393, .393-.00102) > .39
    A = 1e5
    d = sqrt(2*gauge/3)/A
    z = .39*d*A**2/sqrt(501000)
    err = erfc(z/sqrt(2))/2
    assert z > 2.58 and err < .005
    print(f"Conditional continuum example, A={A:.0f}, d={d:.9g}, z={z:.6f}, tail={err:.8g}")


def evolve(turn, varied, extra, shift, half, n):
    # Integrate H and continuity in both time directions. No square root at turn.
    D = 1-load if turn else 4-load+extra
    initial = np.array([1., 0. if turn else 2*sqrt(4+extra)/3, dust])
    def rhs(t, y):
        v, H, source = y
        w = .5+.5*sin(23*t) if varied else 0.
        s = D/v**2
        r = gauge/v**(4/3)
        rho = s+r+source
        return np.array([3*H*v, -2/3*(2*s+4*r/3+(1+w)*source)*(1-2*turn*rho),
                         -3*H*(1+w)*source])
    def step(t, y, dt):
        k1 = rhs(t,y)
        k2 = rhs(t+dt/2,y+dt*k1/2)
        k3 = rhs(t+dt/2,y+dt*k2/2)
        k4 = rhs(t+dt,y+dt*k3)
        return y+dt*(k1+2*k2+2*k3+k4)/6

    centre = step(0.,initial,shift/2)
    centre = step(shift/2,centre,shift/2)
    reading, defect = [], 0.
    for sign in (-1,1):
        y = centre.copy()
        dt = sign*half/n
        integ = 0.
        for j in range(n+1):
            u = j/n
            t = shift+sign*half*u
            v,H,source = y
            rho = D/v**2+gauge/v**(4/3)+source
            defect = max(defect, abs(H**2-4*rho*(1-turn*rho)/9))
            assert floor <= v <= ceiling and abs(H)<2.3
            if turn:
                assert -1e-11 <= 1+4*t**2-v*v <= 2*load*t**2+1e-11
            else:
                dv = v-1-2*sqrt(4+extra)*t
                assert -1e-11 <= dv <= load*t*t/floor+1e-11
            integ += (2+2*(j%2))*30*u*u*(1-u)**2*v**(-2/3)
            if j<n:
                y = step(t,y,dt)
        reading.append(integ/n)   # Simpson, endpoints vanish, three fields
    assert defect < 1e-10
    result = reading[0]-reading[1]
    assert abs(result)<.00102 if turn else result>.785
    return result


def history_checks():
    print("Model  remainder   E extra   centre     half    signed mean / d")
    for turn in (0,1):
        for var in (0,1):
            for extra in ((0.,) if turn else (0.,.01)):
                for shift,half in ((0.,.100),(.001,.099),(-.001,.101)):
                    vals = [evolve(turn,var,extra,shift,half,n) for n in (256,512)]
                    assert abs(vals[0]-vals[1])<2e-9
                    print(f"{'B' if turn else 'E'}      {'variable' if var else 'dust    '}   {extra:.3f}    {shift:+.3f}     {half:.3f}    {vals[-1]:+.9f}")


def radial():
    # Unit-radius profile scaled by r0. Coordinate x = r/A. The data have
    # nonuniform density and the radial extrinsic curvature is not prescribed.
    r0 = .14
    def source(x):
        u = np.clip(x/r0-1.,0.,1.)
        chi = 1-10*u**3+15*u**4-6*u**5
        dc = -30*u**2*(1-u)**2/r0
        transverse = chi+x*dc/2
        return dust*chi+gauge*(chi**2+2*transverse**2)/3

    nodes,weights = np.polynomial.legendre.leggauss(24)
    def mass(x):
        out = 0.
        for a,b in ((0.,r0),(r0,2*r0)):
            c = min(b,x)
            if c>a:
                r = a+(c-a)*(nodes+1)/2
                out += (c-a)/2*(weights @ (source(r)*r**2))
        return 4*pi*out
    def B(x):
        return sqrt(4*4/9+mass(x)/(3*pi*x**3))
    peak = 0.
    for x in np.linspace(.01,.55,501):
        dx = 2e-5
        b = B(x)
        db = (B(x-2*dx)-8*B(x-dx)+8*B(x+dx)-B(x+2*dx))/(12*dx)
        a = b+x*db
        assert abs(4*a*b+2*b*b-8*(4+source(x))/3)<2e-9
        peak = max(peak,x*x*(b*b-16/9))
        assert peak < 4/3*load*(2*r0)**2 < .00105
    print(f"Compact energy / A = {mass(2*r0):.10f}, sampled peak excess compactness = {peak:.9f}")


def extensions():
    # Curvature phase error for monotone positive matter and the wider histories.
    assert .5*.102+.102**2/.59 < .07 and .102**2 < .011
    assert 2.42/.59**2+8*.07/.59**3 < 10 and 2.42+2*.011 < 2.5
    assert (40/3+20/9)*.01 < .16 and 560*.16/pi < 29
    e = 1e-5
    assert 1-sqrt(16+4*e)/16 > .74
    assert (6+9/.74)*2*e/3 < .00013
    assert .125+1/(256*.74)<.131
    assert .131*e/.74 < .00013
    assert (1/16)/.74**(1/3) < .070
    assert 4/3*e*7**2 < .00066
    assert sqrt(1+81*(1+10*e)) < 11
    assert ((1+10*e)/(1-e/2))**(1/3)-1 < .000036
    print("Point curvature term and extended interval amplitude inequalities passed")


def clock():
    delta = .005
    c = pi/2 - sqrt(1+(pi/2)**2)*2*sqrt(delta*(1-delta))
    assert c>1.30
    lam = .001
    for A in (1e5, 2e7):
        budget = 4*pi/3*(lam*A)**3*dust/A**2
        min_energy = c/(.001*A)
        levels_energy = pi*(1-1/256)/(.001*A)
        if A==1e5:
            assert budget<min_energy
        else:
            assert budget>levels_energy
        print(f"A={A:.0f}, dust ball energy {budget:.8g}, binary floor {min_energy:.8g}, 256-tick mean {levels_energy:.8g}")
    assert max(abs(np.exp(2j*pi*np.arange(256)*j/256).mean()) for j in range(1,256)) < 1e-12


if __name__ == "__main__":
    bounds()
    history_checks()
    radial()
    extensions()
    clock()
    print("PASS")
