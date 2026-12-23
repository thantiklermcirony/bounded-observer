"""Local curvature doublet. Piecewise-constant histories and rounded edges."""
from math import pi, sin, cos, sqrt, sinh
import numpy as np

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

I = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Z = np.diag([1.0, -1.0])
omega = 1.0
width = 9*pi/sqrt(2)
height = 1/width**2
drop = 1/width
coupling = width**2


def unitary(w, transverse, dt):
    eig, vec = np.linalg.eigh((w*Z+transverse*X)/2)
    return (vec*np.exp(-1j*eig*dt))@vec.conj().T


def run(rows, w, lam, initial):
    """Propagate R, and independently integrate H and log(a) exactly on rows."""
    u = I.copy()
    h, loga, time, integral, first = initial, 0., 0., 0., 0.
    for dt, d in rows:
        assert dt >= 0 and d >= 0
        u = unitary(w, lam*d, dt)@u
        loga += dt*(h-d*dt/2)
        integral += dt*d
        first += (time+dt/2)*dt*d
        h -= d*dt
        time += dt
        assert h > 0
    assert np.max(np.abs(u.conj().T@u-I)) < 1e-10
    return u, np.array([time, h, loga, integral, first])


def history(gap):
    pad = (4*pi-gap)/2
    return [(pad, 0.), (width, height), (gap, 0.), (width, height), (pad, 0.)]


def formula(w, lam, gap):
    freq = np.hypot(w, lam*height)
    c = cos(width*freq/2)
    b = lam*height*sin(width*freq/2)/freq
    z = w*sin(width*freq/2)/freq
    return 4*b*b*(c*cos(w*gap/2)-z*sin(w*gap/2))**2


def p(u):
    # Column 1 is initially occupied, row 0 is the higher energy.
    return float(abs(u[0, 1])**2)


def ideal():
    full = [run(history(gap), omega, coupling, 3*drop) for gap in (2*pi, pi)]
    first, second = [val[1] for val in full]
    assert np.max(abs(first-second)) < 1e-12
    assert abs(first[2]-2*drop*first[0]) < 1e-12
    assert abs(first[1]-drop) < 1e-14
    assert abs(p(full[0][0])) < 1e-24 and abs(p(full[1][0])-1) < 1e-13
    print("T %.10f, H initial %.10f, H final %.10f, log expansion %.10f" %
          (first[0], 3*drop, first[1], first[2]))
    print("Width %.10f, height %.10f, coupling %.10f" % (width, height, coupling))
    for strength in (1., .5, 0.):
        vals = [p(run(history(gap), omega, strength*coupling, 3*drop)[0])
                for gap in (2*pi, pi)]
        print("Gain %.1f, transition probabilities %.10f %.10f" % (strength, *vals))
    a = unitary(omega, coupling*height, width)
    after = a@np.diag([0., 1.])@a.conj().T
    assert abs((a@np.diag(np.diag(after))@a.conj().T)[0,0]-.5) < 1e-13
    tested = 0
    for gap in np.linspace(0, 4*pi, 39):
        for w in (.13, .9, 1., 1.87):
            for gain in (.1, .5, 1., 1.07, 2.):
                u, _ = run(history(gap), w, gain*coupling, 3*drop)
                assert abs(p(u)-formula(w, gain*coupling, gap)) < 5e-13
                tested += 1
    print("%d exact pulse formula checks, dephasing gives 1/2" % tested)


def rounded(gap, eps, cells):
    """Round each edge over [-eps,eps] by 3r^2-2r^3. Midpoint quadrature."""
    pad = (4*pi-gap)/2
    r = (np.arange(cells)+.5)/cells
    ramp = [(2*eps/cells, height*s*s*(3-2*s)) for s in r]
    pulse = ramp+[(width-2*eps, height)]+ramp[::-1]
    return [(pad-eps, 0.)]+pulse+[(gap-2*eps, 0.)]+pulse+[(pad-eps, 0.)]


def edges():
    for eps in (.1, .01):
        previous = None
        for cells in (128, 512):
            pair = [run(rounded(gap, eps, cells), omega, coupling, 3*drop)
                    for gap in (2*pi, pi)]
            assert np.max(abs(pair[0][1]-pair[1][1])) < 2e-10
            errs = np.array([p(pair[0][0]), abs(pair[1][0][1,1])**2])
            assert np.max(errs) < (3*omega*eps/4)**2
            if previous is not None:
                assert np.max(abs(errs-previous)) < 1e-8
            previous = errs
        print("Edge half-width %.3g, errors %.4g %.4g, analytic bound %.4g" %
              (eps, *errs, (3*omega*eps/4)**2))


def aliases():
    # Unit-area time coordinates. Three equal pulses centered at 1,5,6.
    a = [(.75, 0.), (.5, .1), (3.5, 0.), (.5, .1), (.5, 0.),
         (.5, .1), (1.75, 0.)]
    # Reflected pulse centers 2,3,7. Both centroids are at 4.
    b = a[::-1]
    worst, phase = 0., 0.
    for w in np.linspace(.1, 3, 20):
        for lam in np.linspace(.3, 20, 14):
            ua, ca = run(a, w, lam, 1.)
            ub, cb = run(b, w, lam, 1.)
            assert np.max(abs(ca-cb)) < 1e-12
            assert np.max(abs(ua.T-ub)) < 1e-12
            worst = max(worst, abs(p(ua)-p(ub)))
            phase = max(phase, abs(ua[0,1]*ua[1,1].conj()-ub[0,1]*ub[1,1].conj()))
    assert worst < 1e-12 and phase > .1
    print("280 reflection comparisons, max population change below 1e-12")
    print("Largest output coherence difference sampled %.8f" % phase)
    # Scaling proper durations by c rescales D,w,lambda as 1/c^2,1/c,c.
    for c in (.125, 3., 17.):
        ua, ca = run(a, .91, 5., 1.)
        ub, cb = run([(dt*c, d/c**2) for dt,d in a], .91/c, 5.*c, 1./c)
        assert np.max(abs(ua-ub)) < 1e-12 and abs(ca[2]-cb[2])<1e-12
    print("Three absolute time calibration aliases passed")


def pair():
    # Reversed curvature profiles with matching expansion and duration.
    w, eps, area = 1., 1e-3, 1e-4
    gap = pi/(2*w)
    locs = (gap/3, 4*gap/3)
    lam = pi/(4*area)
    ground = np.array([0, 1.])
    excited = np.array([1., 0])
    blank = (np.kron(ground, excited)+np.kron(excited, ground))/sqrt(2)
    def same(u,v):
        vec = np.kron(u,v)@blank
        return float(np.linalg.norm(vec[[0,3]])**2)
    def kick(factor):
        return (unitary(0., factor*pi/2, 1.) @ unitary(w,0,gap)
                @ unitary(0.,factor*pi/4,1.))
    u,v = kick(3),kick(1)
    assert abs(same(u,v))<1e-24 and abs(same(u.T,v.T)-1)<1e-13
    # Separable phase average over four common phases.
    sep = np.zeros((4,4),complex)
    for phase in (1,1j,-1,-1j):
        z = (ground+phase*excited)/sqrt(2)
        zz = np.kron(z,z)
        sep += np.outer(zz,zz.conj())/4
    assert abs(sep[1,2]-.25)<1e-13
    per = np.kron(u,v)
    pa,pb = [(op@sep@op.conj().T).diagonal().real for op in (per,per.T)]
    score = .5+.25*np.sum(abs(pa-pb))
    assert abs(score-.75)<1e-13
    print("Separable common phase mixture, ideal score %.8f" % score)
    for f in (1,3):
        k = kick(f)
        assert abs(k[0,0]-np.exp(1j*(-(2*f+1)*pi/8))/sqrt(2))<1e-13
        assert abs(k[0,1]-(1 if f==1 else -1)*k[0,0])<1e-13
    print("Reflected impulse pair: exact model 0 vs 1")
    assert 2*area*15/(16*eps) < .5**2
    bound = (3*pi*w*eps/2)**2
    for cells in (64,256,1024):
        e = np.linspace(-1.,1.,cells+1)
        # Exact cell averages of a smooth-edged normalized bump.
        mass = np.diff(15/16*(e-2/3*e**3+e**5/5))
        dt = 2*eps/cells
        bump = [(dt, area*z/dt) for z in mass]
        rows = ([(locs[0]-eps,0.)]+bump+[(gap-2*eps,0.)]+
                [(dur,2*d) for dur,d in bump]+[(2*gap-locs[1]-eps,0.)])
        h0 = .5+3*area
        u, geom = run(rows,w,3*lam,h0)
        v, _ = run(rows,w,lam,h0)
        ur, geo_rev = run(rows[::-1],w,3*lam,h0)
        vr, _ = run(rows[::-1],w,lam,h0)
        assert np.max(abs(geom-geo_rev))<1e-10
        assert abs(geom[2]-2*gap*(.5+1.5*area))<1e-10
        assert max(abs(p(u)-p(ur)),abs(p(v)-p(vr)))<1e-10
        a,b = same(u,v), same(ur,vr)
        assert a < bound and 1-b < bound
        dephased = p(u)*p(v)+(1-p(u))*(1-p(v))
        assert abs(dephased-(p(ur)*p(vr)+(1-p(ur))*(1-p(vr))))<1e-10
        print("Bump cells %d, equal energies %.10f %.10f, dephased %.10f" %
              (cells,a,b,dephased))
    print("Worst-case error ceiling for the continuous profiles %.10g" % bound)


def weak():
    tested = 0
    for gap in np.linspace(0, 4*pi, 23):
        for lam in (.1, 1., 5., 10.):
            for w in (.05, .24, .99):
                rows = history(gap)
                u, moments = run(rows, w, lam, 3*drop)
                time, _, _, area, _ = moments
                t, amp = 0., 0j
                for dt, d in rows:
                    amp += d*np.exp(1j*w*(t+dt/2))*2*sin(w*dt/2)/w
                    t += dt
                first = -1j*lam*amp/2
                exact = np.exp(1j*w*time/2)*u[0,1]
                cost = lam*area/2
                assert abs(first-exact) <= sinh(cost)-cost+1e-13
                assert p(u) <= sin(min(pi/2, cost))**2+1e-13
                tested += 1
    print("%d weak-response remainder and transition cost checks" % tested)


if __name__ == "__main__":
    pair()
    ideal()
    edges()
    aliases()
    weak()
