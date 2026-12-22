"""Survey.md. Signed transfer columns and the two cap BOSS comparison."""
import os
if __name__=="__main__":
    for var in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
                "NUMBA_NUM_THREADS", "BLIS_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
        os.environ[var] = "1"
from pathlib import Path
import sys
import importlib.util
import numpy as np
from scipy.optimize import least_squares

sys.dont_write_bytecode = True
here = Path(__file__).resolve().parent
departure = here.parent/"Departure"
ks = .025+.01*np.arange(8)
Y = 10600.
SV = 100.75851888
RD = 147.76460497
base = 2*np.pi**2/ks**3*np.exp(3.044)*1.e-10*(ks*SV/RD/.05)**(.9649-1)


def local(module):
    spec = importlib.util.spec_from_file_location("departure_"+module, departure/(module+".py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


test = local("test")
regions = [test.Region(r) for r in test.raw]


def assess(powers):
    """Input (3,8) raw fiducial M,F,D, before division by 10000. Return six floats."""
    p = np.asarray(powers,dtype=float)
    assert p.shape == (3,8) and np.isfinite(p).all()
    m, f, d = p = p/test.UNIT
    cost = [r.fixed(p)[0] for r in regions]
    x = (ks/.10)**2
    basis = np.column_stack((1.-x,x))
    def err(t, reg=regions[0]):
        b = basis@t
        return reg.LX@np.r_[m*b*b,f*b,d]-reg.y
    def jac(t):
        b = basis@t
        return ((regions[0].LX[:,:8]*(2*m*b)+regions[0].LX[:,8:16]*f)@basis)
    fit = least_squares(err,[2.,2.],jac=jac,bounds=(0.,np.inf),ftol=1e-11,
                        xtol=1e-11,gtol=1e-11,max_nfev=300)
    scores = [np.linalg.norm(err(fit.x,r))**2 for r in regions]
    return tuple(float(v) for v in (*cost,*scores,*fit.x))


def columns():
    """Return the signed (8,7,3) table ordered by k, basis, then Delta,u_c,u_b."""
    table = np.loadtxt(here/"survey.txt").reshape(8,7,5)
    assert np.allclose(table[:,:,0],ks[:,None]) and np.all(table[:,:,1]==np.arange(7))
    return table[:,:,2:]


def powers(coeff, table=None):
    """Coherent mixture with the archived input power. Coefficients (7,) or (8,7)."""
    if table is None:
        table = columns()
    v = np.broadcast_to(coeff,(8,7))
    delta, u, _ = np.einsum("kj,kji->ik",v,table)
    return base*np.array([delta**2,delta*u,u**2])


def initial(e, b, n):
    """One row per normalized basis in evolve.py variables."""
    wp = 3*e.B*Y+4*e.G*Y**2
    wc = 3*e.C0*Y
    wn = 4*e.N*Y**2
    J = wp+wc+wn
    H = np.sqrt(e.A/Y**2+e.C*Y+e.R*Y**2)
    z = np.zeros((7,3))
    v = np.zeros((7,3))
    z[0] = v[3] = 1.
    z[4] = v[1] = [1.,0.,-wp/wn]
    z[5] = v[2] = [0.,1.,-wc/wn]
    P = np.zeros(7)
    P[0] = -3*J/(2*b*b+3*J)
    P[3] = -3*H*J/(b*(2*b*b+3*J))
    s = np.zeros((7,7+3*(n+1)))
    s[:,0] = P
    s[:,1] = 3*(P+z[:,1])
    s[:,2] = v[:,1]
    s[:,3] = 3*(P+z[:,0])
    s[:,4] = v[:,0]
    s[:,7] = P+z[:,0]
    s[:,8] = v[:,0]/np.sqrt(3.)
    s[:,8+n] = P+z[:,2]
    s[:,9+n] = v[:,2]/np.sqrt(3.)
    s[6,10+n] = 1.
    assert np.max(abs(s[0]-e.seed(Y,b,n))) < 1.e-14
    return s


def evolve(e,b,state,n,tol,absorb=True):
    """The same propagation equations as Departure, with independent initial data."""
    d,p = e.matrix(b,e.W,n)
    args = (b,e.W,d,p,e.opacity,absorb)
    err = 0.
    for start,end,method in [(Y,1500.,"LSODA"),(1500.,e.ZOBS,"DOP853")]:
        x = np.linspace(-e.log(start),-e.log(end),49)
        sol = e.solve_ivp(e.rhs,(x[0],x[-1]),state,args=args,method=method,
                          rtol=tol,atol=tol*.001,t_eval=x)
        assert sol.success
        err = max(err,*(abs(e.check(np.exp(-t),b,n,u)[4]) for t,u in zip(x,sol.y.T)))
        state = sol.y[:,-1]
    v = e.check(e.ZOBS,b,n,state)
    return v[1:4], err, abs(v[4])


def make(e):
    assert (e.SV,e.RD)==(SV,RD)
    print("# k_fid basis Delta u_c u_b  (signed transfers, Y=10600 y=1.61)")
    print("# basis: 0 seed, 1 Vp, 2 Vc, 3 common V, 4 zp, 5 zc, 6 nu2")
    tab = np.empty((8,7,3))
    errs = []
    n = 48
    for i,k in enumerate(ks):
        b = k*e.SV
        for j,u in enumerate(initial(e,b,n)):
            t,c,end = evolve(e,b,u,n,1.e-9)
            tab[i,j] = t
            errs.append((c,end))
            print("%.3f %d %.13e %.13e %.13e"%(k,j,*t),flush=True)
    print("# Max sampled normalized constraint %.6g   terminal %.6g"%
          tuple(np.max(errs,axis=0)))
    return tab


def long(e,b,v):
    """Undamped independent cutoff and integration for selected mixtures."""
    from scipy.integrate import quad
    accuracy = local("accuracy")
    phase = b*quad(lambda z: 1/np.sqrt(e.A+z**3*(e.C+e.R*z)),e.ZOBS,Y)[0]
    n, m = 80, int(np.ceil(phase))+120
    a, q1 = accuracy.stage(v@initial(e,b,n),Y,1500.,b,n,"LSODA",1e-10,e.W)
    pad = np.zeros(7+3*(m+1))
    pad[:7] = a[:7]
    pad[7:].reshape(3,m+1)[:,:n+1] = a[7:].reshape(3,n+1)
    z, q2 = accuracy.stage(pad,1500.,e.ZOBS,b,m,"DOP853",1e-10,e.W)
    return e.check(e.ZOBS,b,m,z)[1:4], np.maximum(q1,q2)



def interval(table,wp,wc,wn):
    # Fixed Vp=-1, Vc=-2, free Vn and fixed tracer bias 3.
    def model(a):
        c = (a*wn-wp-2*wc)/(wp+wc+wn)
        m,f,d = powers([0.,-1.-c,-2.-c,c,0.,0.,0.],table)/test.UNIT
        return np.r_[9*m,3*f,d]
    center = model(5.)
    lin = (model(6.)-model(4.))/2.
    quad = (model(6.)+model(4.))/2.-center
    limits = []
    for reg in regions:
        a,b,c = reg.LX@center-reg.y,reg.LX@lin,reg.LX@quad
        coeff = [a@a-36.,2*a@b,b@b+2*a@c,2*b@c,c@c]
        roots = np.polynomial.polynomial.polyroots(coeff)
        actual = sorted(r.real+5 for r in roots if abs(r.imag)<1e-8)
        assert len(actual)==2 and actual[0]<5<actual[1] and c@c>0
        assert all(abs(np.linalg.norm(reg.LX@model(v)-reg.y)**2-36)<1e-7 for v in actual)
        limits.append(actual)
    print("# b=3 intervals Vnu Q<=36 north %.8f %.8f south %.8f %.8f"%(tuple(np.ravel(limits))))

def checks(e,table):
    initial_sample = np.loadtxt(departure/"motion.txt")[:8]
    assert np.allclose(initial_sample[:,1],ks) and np.all(initial_sample[:,0]==Y)
    old = initial_sample[:,[3,5,4]].T
    seed = powers(np.eye(7)[0],table)
    gap = np.max(abs(seed/old-1.))
    print("# Maximum relative shift in seed-only powers vs motion.txt %.6g"%gap)
    assert gap < 1.e-6
    wp = 3*e.B*Y+4*e.G*Y**2
    wc = 3*e.C0*Y
    wn = 4*e.N*Y**2
    common = (5*wn-wp-2*wc)/(wp+wc+wn)
    balanced = np.array([0.,-1.,-2.,0.,0.,0.,0.])
    mixed = np.array([0.,-1.-common,-2.-common,common,0.,0.,0.])
    print("# Wp %.10f Wc %.10f Wn %.10f common %.10f"%(wp,wc,wn,common))
    print("# Trial Q_constant_N Q_constant_S Q_smooth_N Q_smooth_S b0 b_high")
    trials = [(str(j),v) for j,v in enumerate(np.eye(7))]
    trials.extend([("balanced",balanced),("mixed",mixed)])
    for name,v in trials:
        p = powers(v,table)
        print("# %s "%name+" ".join("%.7g"%x for x in assess(p)))
    def fixed(p,rr,b):
        m,f,d = p/test.UNIT
        return np.linalg.norm(rr.LX@np.r_[m*b*b,f*b,d]-rr.y)**2
    for vn in (4.,5.,6.):
        c = (vn*wn-wp-2*wc)/(wp+wc+wn)
        v = np.array([0.,-1.-c,-2.-c,c,0.,0.,0.])
        p = powers(v,table)
        bn = regions[0].fixed(p/test.UNIT)[1]
        print("# V=(-1,-2,%d) QN QS at b=3: %.6f %.6f, with north b=%.6f: %.6f %.6f" %
              (vn,*(fixed(p,r,3.) for r in regions),bn,*(fixed(p,r,bn) for r in regions)))
    print("# Direct undamped comparison k test maxfrac_Delta_uc_ub constraint identity tail")
    for idx in [0,7]:
        b = ks[idx]*e.SV
        for name,v in [("balanced",balanced),("mixed",mixed),
                       ("all",np.array([1.,-1.,.5,-.25,.4,-.6,.3]))]:
            expected = v@table[idx]
            actual, diag = long(e,b,v)
            err = max(abs(expected/actual-1.))
            print("# %.3f %s %.6g %.6g %.6g %.6g"%(ks[idx],name,err,*diag))
            assert err < 1e-5 and max(diag)<1e-6
    print("# Mixed input velocities and constrained P in rms per natural ln k")
    for i,k in enumerate(ks):
        fac = np.sqrt(base[i]*k**3/(2*np.pi**2))
        u = mixed@initial(e,k*e.SV,48)
        assert np.max(abs(u[[4,2,9+48]]*[1.,1.,np.sqrt(3.)]-[-1.,-2.,5.])) < 1.e-12
        print("# %.3f %.7g %.7g %.7g %.7g"%(k,fac,2*fac,5*fac,fac*abs(u[0])))
    interval(table,wp,wc,wn)

if __name__=="__main__":
    sys.path.insert(0,str(departure))
    e = local("evolve")
    table = make(e)
    checks(e,table)
