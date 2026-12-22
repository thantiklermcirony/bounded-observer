"""Test.md. BOSS DR12 velocities. Offline Python 3, NumPy and SciPy."""
from pathlib import Path
import sys
import numpy as np
from scipy.optimize import minimize, least_squares, brentq
from functools import lru_cache

sys.dont_write_bytecode = True
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent/"Origin"))
from power import survey, design, sample, UNIT

Q = 36.
raw = [survey.read(cap) for cap in survey.CAPS]


class Region:
    def __init__(self, data, mode="linear", hi=.10, noise=0.):
        x = survey.unpack(data, mode)
        self.k, self.obs, self.cov = sample(x, .02, hi)
        self.white = self.obs-sample(x, .02, hi, 1.)[1]
        self.nu = noise
        self.n = n = len(self.k)
        self.X = design(n)
        self.L = np.linalg.inv(np.linalg.cholesky(self.cov))
        self.LX = self.L@self.X
        self.y, self.z = self.L@self.obs, self.L@self.white
        self.fix = self.LX[:, :2*n]@np.linalg.inv(self.LX[:, :2*n].T@self.LX[:, :2*n])

    def fixed(self, powers, scale=1.):
        """Globally minimize Q for one positive bias and a bounded white residual."""
        n = self.n
        den, cross, vel = scale*powers[:, :n]
        d = self.LX[:, 2*n:]@vel-self.y
        g, h = self.LX[:, n:2*n]@cross, self.LX[:, :n]@den
        z = self.z
        def roots(a):
            return [x.real for x in np.polynomial.polynomial.polyroots(a)
                    if x.real > 0 and abs(x.imag) < 1e-6*(1+x.real)]
        def stationary(r, t, w):
            return roots([r@t, 2*r@w+t@t, 3*t@w, 2*w@w])
        choices = [0.]
        for noise in {-self.nu, self.nu}:
            choices += stationary(d+noise*z, g, h)
            if self.nu:
                choices += roots([(d+noise*z)@z, g@z, h@z])
        if self.nu:
            choices += stationary(*(v-z*(v@z)/(z@z) for v in [d,g,h]))
        def cost(b):
            r = d+b*(g+b*h)
            noise = np.clip(-(r@z)/(z@z), -self.nu, self.nu)
            r = r+noise*z
            return r@r, b, noise
        return min(map(cost, choices))

    def nodes(self, powers):
        n = self.n
        den, cross, vel = powers[:, :n]
        def residual(b):
            return self.LX@np.r_[den*b**2, cross*b, vel]-self.y
        init = np.sqrt(np.maximum(self.obs[:n], .1)/np.maximum(den,1e-15))
        opt = least_squares(residual, init, bounds=(0., np.inf))
        return 2*opt.cost

    def flexible(self, shape, h):
        """Feasible Q and affine dual bound intercept + slope * h for the entire ray."""
        n = self.n
        D = shape[:n]*h
        G = self.LX[:, :2*n].copy()
        G[:, n:2*n] *= np.sqrt(D)
        c = self.LX[:, 2*n:]@D-self.y
        init = np.r_[np.maximum(self.obs[:n], .01), np.zeros(n)]
        if self.nu:
            G = np.column_stack([G,self.z])
            init = np.r_[init,0.]
        def obj(x):
            r = G@x+c
            return .01*(r@r), .02*G.T@r
        def con(x):
            return x[:n]-x[n:2*n]**2
        def jac(x):
            return np.column_stack([np.eye(n),-2*np.diag(x[n:2*n]),np.zeros((n,len(x)-2*n))])
        bounds = [(None,None)]*(2*n)+[(-self.nu,self.nu)] if self.nu else None
        opt = minimize(obj, init, jac=True, method="SLSQP", bounds=bounds,
                       constraints={"type":"ineq","fun":con,"jac":jac},
                       options={"ftol":1e-13,"maxiter":500})
        x = opt.x.copy()
        # Polish the active set using the quadratic Lagrangian Hessian.
        active = np.flatnonzero(con(x) < 2e-6)
        free = np.ones(len(x), dtype=bool)
        free[active] = False
        if self.nu and self.nu-abs(x[-1]) < 1e-7:
            free[-1] = False
            x[-1] = np.copysign(self.nu, x[-1])
        if self.nu and not len(active):
            free[-1] = False
        x[active] = x[n+active]**2
        for _ in range(3):
            r = G@x+c
            J = G.copy()
            J[:, n+active] += G[:, active]*(2*x[n+active])
            H = J.T@J
            H[n+active,n+active] += 2*(G[:,active].T@r)
            if np.linalg.cond(H[np.ix_(free,free)]) > 1e13:
                break
            x[free] -= np.linalg.solve(H[np.ix_(free, free)], (J.T@r)[free])
            x[active] = x[n+active]**2
        x[:n] = np.maximum(x[:n],x[n:2*n]**2)+1e-12
        if self.nu:
            x[-1] = np.clip(x[-1],-self.nu,self.nu)
        assert min(con(x)) >= 0
        r = G@x+c
        upper = r@r
        # Correct the witness in whitened coordinates. Inactive nodes have
        # tiny positive density coefficient and zero cross coefficient.
        a, b = np.split(self.LX[:, :2*n].T@r, 2)
        aa, bb = a.copy(), b.copy()
        small = a < 1e-7
        aa[small], bb[small] = 1e-8, 0.
        u = r+self.fix@np.r_[aa-a,bb-b]
        a, b, e = np.split(self.LX.T@u, 3)
        assert min(a) > 0
        intercept = -2*u@self.y-u@u-2*self.nu*abs(u@self.z)
        slope = (2*e-b**2/(2*a))@shape[:n]
        gap = upper-(intercept+h*slope)
        assert -1e-7*max(1,upper) < gap < .00003*max(1,upper), (h,upper,gap,opt.message)
        return upper, intercept, slope

def profile(regions, D, threshold=Q):
    """Intersect both cap constraints in one common input POWER multiplier."""
    @lru_cache(maxsize=None)
    def values(a):
        return [r.flexible(D, a) for r in regions]
    def cost(a):
        return max(v[0] for v in values(a))
    assert cost(1.) < threshold
    def edge(x, y, direction):
        # Active supporting line excludes the outer half-line. The inner
        # point fits both caps. Convexity covers all intermediate amplitudes.
        inside = brentq(lambda a: cost(a)-(threshold-2e-5), x, y, xtol=1e-10)
        upper, t, h = max(values(inside))
        outside = (threshold-t)/h
        assert upper <= threshold and direction*h > 0
        assert 0 < direction*(outside-inside) < .00015, (inside,outside)
        return outside, inside
    left, lo = edge(1e-3, 1., -1)
    right, hi = edge(1., 16., 1)
    return left, lo, hi, right


def free_bias(r, powers):
    """Independent best power multiplier in the one-bias model."""
    from numpy.polynomial import Polynomial as Poly
    den, cross, vel = powers[:, :r.n]
    J = [r.LX[:,2*r.n:]@vel, r.LX[:,r.n:2*r.n]@cross, r.LX[:,:r.n]@den]
    p = Poly([v@r.y for v in J])
    norm = Poly([sum(J[i]@J[j] for i in range(3) for j in range(3)
                     if i+j == k) for k in range(5)])
    stationary = (2*p.deriv()*norm-p*norm.deriv()).coef[:5]
    choices = [0.] + [t.real for t in np.polynomial.polynomial.polyroots(stationary)
                      if abs(t.imag)<1e-6 and t.real>0]
    vals = [(r.y@r.y-max(p(b),0.)**2/norm(b), max(p(b),0.)/norm(b), b) for b in choices]
    vals += [(r.y@r.y-max(r.y@J[-1],0.)**2/(J[-1]@J[-1]),0.,np.inf)]
    return min(vals)


def smooth(regions, powers, start):
    """Determine b(k)=p+(q-p)*(k/.10)^2 in the north only. Transfer to south."""
    n = regions[0].n
    x = (regions[0].k/.10)**2
    den, cross, vel = powers[:, :n]
    def err(t, r):
        b = t[0]+(t[1]-t[0])*x
        return r.LX@np.r_[den*b*b,cross*b,vel]-r.y
    def scores(t):
        return [np.linalg.norm(err(t,r))**2 for r in regions]
    opt = least_squares(err, [2.,2.], bounds=(0.,np.inf), args=(regions[0],))
    out = [*opt.x, *scores(opt.x)]
    if start:
        # Exploratory inverse of the initial potential transfer in evolve.py.
        C = .00033987793462
        G = 2.4729027417213614e-5*(147.76460497/2997.92458)**2
        R = G*(1+7/8*(4/11)**(4/3)*3.044)
        J = 3*C*start+4*R*start**2
        factor = 2*(.10*100.75851888)**2/(3*J)
        r = 1+factor*x
        model = np.array([den*r*r,cross*r,vel])
        b0 = regions[0].fixed(model)[1]
        out.extend([factor,b0,*scores([b0,b0*(1+factor)])])
    return out

def contrast(r, powers, upper, lower, threshold=Q):
    # Weighted high and low powers. Free cross powers and fixed D.
    n = r.n
    den, _, D = powers
    target = r.y-r.LX[:,2*n:]@D
    U = r.LX[:,:2*n]
    L = np.linalg.pinv(U)
    q, z = [v-U@(L@v) for v in (target,r.z)]
    noise = np.clip(q@z/(z@z),-r.nu,r.nu) if r.nu and z@z else 0.
    fixed = np.linalg.norm(q-noise*z)**2
    def f(s):
        w = (upper-s*s*lower)/den
        u = w@L[:n,:]
        return u@target-r.nu*abs(u@r.z)-np.sqrt(threshold-fixed)*np.linalg.norm(u)
    ratio = np.floor(brentq(f,.1,2.)*10000)/10000
    assert f(ratio)>0
    return ratio


def spread(regions, powers):
    n = np.r_[np.zeros(6),.02,.98], np.r_[.615,.34,.045,np.zeros(5)]
    s = np.r_[np.zeros(6),.13,.87], np.r_[.12,.43,.45,np.zeros(5)]
    return [contrast(r,powers,*w) for r,w in zip(regions,(n,s))]

def tables():
    archived = here.parent/"Imprint"/"plasma.txt"
    control = np.loadtxt(archived,skiprows=12)
    assert control.shape == (8,7) and np.all(control[:,0]==1.)
    full = np.loadtxt(here/"motion.txt").reshape(-1,8,7)
    result = {}
    for label, t in [("CAMB1",control)]+[(str(int(a[0,0])),a) for a in full]:
        assert np.all(t[:,0]==t[0,0])
        assert max(abs(t[:,1]-survey.CENTRES[2:10])) < 1e-9
        assert max(abs(t[:,2]-control[:,2])) < 1e-8
        assert np.all(t[:,3:]>0)
        assert max(abs(t[:,5]**2/(t[:,3]*t[:,4])-1))<1e-5
        result[label] = t[:,[3,5,4]].T/UNIT, t[:,6]/UNIT
    return result


def main():
    runs = tables()
    regs = [Region(r) for r in raw]
    shot = [Region(r,noise=.2) for r in raw]
    print("Nominal input spectrum. Only the last two columns permit power retuning.")
    print("start cap bias Qconst Qnodes Qflex_lo Qflex_hi Qbaryon_flex  best_free_Q best_power")
    for name,(p,bary) in runs.items():
        for label,r in zip(survey.CAPS,regs):
            score, b, _ = r.fixed(p)
            node = r.nodes(p)
            hi, t, h = r.flexible(p[2],1.)
            lo = t+h
            assert hi <= node+.002 and node <= score+.002 and hi-lo < .001
            qfree, amp, _ = free_bias(r,p)
            qb = r.flexible(bary,1.)[0]
            print("%7s %s %.4f %8.3f %7.3f %10.6f %10.6f %11.5f %12.4f %10.5f" %
                  (name,label,b,score,node,lo,hi,qb,qfree,amp))
    print("One constant bias in each cap with a common trial 0.60 input power multiplier.")
    for name,(p,_) in runs.items():
        print("%7s Qnorth %.5f Qsouth %.5f"%(name,*(r.fixed(p,.6)[0] for r in regs)))
    print("Fixed amplitude. North bias fit evaluated in both caps.")
    print("start b0 b(.1) Qnorth Qsouth  inverse_potential_slope b0 Qnorth Qsouth")
    for name,(p,_) in runs.items():
        out = smooth(regs,p,0 if name=="CAMB1" else int(name))
        print("%7s "%name+" ".join("%.5f"%v for v in out))
    print("Fixed amplitude. Single bias plus bounded residual shot, independently per cap.")
    print("start   cap   bias  fraction  Qconst  Qflex_lo  Qflex_hi")
    for name,(p,_) in runs.items():
        for label,r in zip(survey.CAPS,shot):
            score, b, z = r.fixed(p)
            hi,t,h = r.flexible(p[2],1.)
            print("%7s %s %.4f %+.6f %8.3f %10.6f %10.6f"%(name,label,b,z,score,t+h,hi))
    print("10600 bias rms contrast lower bounds north / south")
    for group in (regs, shot):
        print("noise limit %.2f   %.4f   %.4f"%(group[0].nu,*spread(group,runs["10600"][0])))
    print("Velocity-only power multiplier, Q <= 36 in BOTH caps, separate PSD loadings.")
    print("start  noise  low_outer  low_inner  high_inner  high_outer  rms_inner_interval")
    for name,(p,_) in runs.items():
        for group in (regs, shot):
            l, a, b, h = profile(group,p[2])
            print("%7s  %.1f  %.8f %.8f %11.8f %11.8f  %.6f %.6f" %
                  (name,group[0].nu,l,a,b,h,np.sqrt(a),np.sqrt(b)))
    print("Fixed amplitude sensitivity. Entries are b, Qconstant and Qflexible upper bounds.")
    print("mode   start cap    b      Qconst  Qflex   Qsmooth_N_fit")
    for tag, mode, hi in (("steps","steps",.1),("low_k","linear",.08)):
        regions=[Region(r,mode,hi) for r in raw]
        for name,(p,_) in runs.items():
            q = smooth(regions,p,0)[2:4]
            for label,r,qs in zip(survey.CAPS,regions,q):
                score,b,_ = r.fixed(p)
                qf = r.flexible(p[2],1.)[0]
                print("%s %7s %s %.4f %8.3f %8.4f %8.4f"%(tag,name,label,b,score,qf,qs))
    assert abs(regs[0].fixed(runs["CAMB1"][0])[0]-45.762)<.001
    print("Max fractional velocity-power difference versus CAMB1")
    for name,(p,_) in runs.items():
        print("%7s %.8f"%(name,np.max(abs(p[2]/runs["CAMB1"][0][2]-1))))


if __name__=="__main__":
    main()
