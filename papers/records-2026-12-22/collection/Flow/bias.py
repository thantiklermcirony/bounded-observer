"""Bias.md. Local DR12 tests. The signed preparations are loaded unchanged."""
import os
import sys
if __name__ == "__main__":
    for var in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
                "NUMBA_NUM_THREADS", "BLIS_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
        os.environ[var] = "1"
sys.dont_write_bytecode = True
import numpy as np
from scipy.optimize import least_squares, brentq
from scipy.special import eval_legendre
import survey as s
from parameters import states, cases

x = (s.ks/.10)**2
basis = [np.ones((8,1)), np.column_stack([1-x,x]),
         np.column_stack([(1-x)**2,2*x*(1-x),x*x])]
mu,wt = np.polynomial.legendre.leggauss(40)
proj = np.array([(2*l+1)*wt*eval_legendre(l,mu)/2 for l in (0,2,4,6)])
target = ("split","fixed","mixed","early")
regions = s.regions


def preparations():
    z = states(s.ks*s.SV)
    tab = s.columns()
    names = ["rest"]+[c[0] for c in cases]
    data = {name:s.powers(z[:,i,:],tab)/s.test.UNIT for i,name in enumerate(names)}
    early = np.loadtxt(s.departure/"motion.txt")
    early = early[early[:,0]==1e6]
    assert np.allclose(early[:,1],s.ks)
    data["early"] = early[:,[3,5,4]].T/s.test.UNIT
    return data


def design(reg, sig=0.):
    if sig == 0.:
        return reg.LX
    w = np.exp(-(sig*s.ks*mu[:,None])**2)
    mx = [proj@(w*q) for q in (1.,2*mu[:,None]**2,mu[:,None]**4)]
    matrix = np.column_stack([np.vstack([np.diag(row) for row in a[:3]]) for a in mx])
    return reg.L@matrix


def parts(reg, data, loss=0., shot=0., sig=0.):
    m,f,d = data
    X = design(reg,sig)
    return X[:,:8]*m, X[:,8:16]*(f*(1-loss)), X[:,16:]@d-reg.y+shot*reg.z


def fit(data, degree, loss=0., shot=0., sig=0., regs=regions):
    U,V,z = parts(regs[0],data,loss,shot,sig)
    P = basis[degree]
    def residual(t):
        b = P@t
        return U@(b*b)+V@b+z
    def jac(t):
        return (2*U*(P@t)+V)@P
    opt = least_squares(residual,np.full(degree+1,2.),jac=jac,bounds=(.001,np.inf),
                        ftol=1.e-13,xtol=1.e-13,gtol=1.e-13)
    t = opt.x
    b = P@t
    r = residual(t)
    J = jac(t)
    # Lower quadratic in any alternative coefficients with nonnegative node biases.
    L = np.linalg.pinv(U)@V
    M = np.diag(b)+.5*(L+L.T)
    q = max(0.,np.linalg.eigvalsh(M)[0])*np.linalg.svd(U,compute_uv=False)[-1]
    R = (V-U@L)@P
    H = R.T@R+q*q*(P.T@P)+2*P.T@np.diag(r@U)@P
    lam = np.linalg.eigvalsh(H)[0]
    assert lam > 0
    shift = np.linalg.solve(H,J.T@r)
    lower = r@r-shift@H@shift
    assert r@r-lower < 1e-6
    south = parts(regs[1],data,loss,shot,sig)
    sr = south[0]@(b*b)+south[1]@b+south[2]
    return t,r@r,sr@sr,lower,lam,t-shift


def threshold(data, degree, mode, maximum):
    """Bound least positive decorrelation or positive shot allowance."""
    def at(h):
        return fit(data,degree,**{mode:h})
    def f(h):
        return at(h)[1]-36.
    assert f(0)>0 and f(maximum)<0
    inside = brentq(lambda h:f(h)+1e-6,0.,maximum,xtol=1e-12)
    assert max(at(inside)[1:3]) < 36.
    V = parts(regions[0],data)[1]@basis[degree]
    # Exclusion from 0 up to the last h, by overlapping support intervals.
    h = 0.
    count = 0
    while inside-h > 0.00002:
        _,_,_,lo,lam,center = at(h)
        assert lo>36.
        v,a = (np.linalg.norm(V@center),np.linalg.norm(V,2)) if mode=="loss" else (
            np.linalg.norm(regions[0].z),0.)
        # lo*(1-(a*eps)^2/lam) > (6+v*eps)^2 rules out a fit.
        A = lo*a*a/lam+v*v
        eps = .98*(lo-36)/(6*v+np.sqrt((6*v)**2+A*(lo-36)))
        assert eps>0 and lo*(1-(a*eps)**2/lam)>(6+v*eps)**2
        h += eps
        count += 1
        assert count < 2000 and h<inside
    return h,inside,count



def smear_bound(data,degree):
    def hi(sig):
        return fit(data,degree,sig=sig)[1]
    inside=brentq(lambda sig:hi(sig)-36+1e-6,0.,2.,xtol=1e-11)
    m,f,d=data
    # Absolute derivative in t = sigma^2 for all greater t.
    r=regions[0]
    assert max(fit(data,degree,sig=inside)[1:3]) < 36.
    def J(order):
        x=abs(proj[:3])@(mu[:,None]**(2*order)*(mu[:,None]*s.ks)**2)
        return abs(r.L)@np.vstack([np.diag(row) for row in x])
    A=np.linalg.norm(J(0)*m,2)+np.linalg.norm(2*J(1)*f,2)
    B=np.linalg.norm(J(2)@d)+np.sqrt(8)*np.linalg.norm(2*J(1)*f,2)/4
    s2=0.
    for count in range(5000):
        q=fit(data,degree,sig=np.sqrt(s2))[3]
        U,V,z=parts(r,data,sig=np.sqrt(s2))
        P=np.eye(24)-V@np.linalg.pinv(V)
        K=np.linalg.svd(P@U,compute_uv=False)[-1]
        gap=np.sqrt(q)-6
        eps=.98*gap/(B+A*(np.linalg.norm(P@z)+np.sqrt(q))/K)
        assert gap>0 and 0<eps<K/A
        s2+=eps
        if np.sqrt(s2)>inside-.0001:
            assert np.sqrt(s2)<inside
            return np.sqrt(s2),inside,count+1
    raise ArithmeticError('damping exclusion cover did not close')

def pair_bound(data, sig=0.):
    # Arbitrary shared node bias squared and common shot within +/-0.20,
    # with unrestricted cross powers for each preparation. North alone.
    r = regions[0]
    X = design(r,sig)
    G = X[:,8:16]
    P = np.eye(24)-G@np.linalg.pinv(G)
    U = np.vstack([(P@X[:,:8])*data[k][0] for k in ("mixed","early")])
    y = np.concatenate([P@(r.y-X[:,16:]@data[k][2]) for k in ("mixed","early")])
    W = np.eye(48)-U@np.linalg.pinv(U)
    w,z = W@y,W@np.tile(P@r.z,2)
    h = np.clip(w@z/(z@z),-.2,.2)
    return w@w, np.linalg.norm(w-h*z)**2


def main():
    data = preparations()
    print("North-only fits, unchanged in south. No shot, unit correlation, no smearing.")
    print("name degree Bernstein_coefficients Qnorth Qsouth north_lower min_eigenvalue")
    for name,d in data.items():
        for deg in (0,1,2):
            t,n,q,lo,l,_ = fit(d,deg)
            print("%8s %d %s  %.6f %.6f %.6f %.5f" %
                  (name,deg," ".join("%.6f"%a for a in t),n,q,lo,l))
    print("Numerical brackets on minimum allowance, lower upper and cover count")
    for name in ("split","early"):
        for deg in (1,2):
            for mode,lim in (("loss",.10),("shot",.20)):
                print("%s %d %s %.8f %.8f %d"%(name,deg,mode,*threshold(data[name],deg,mode,lim)))
            print("%s %d sig %.8f %.8f %d"%(name,deg,*smear_bound(data[name],deg)))
    print("Separate tests. Qnorth Qsouth after north-only fit. Loss=1-rho.")
    for deg in (1,2):
        for name,d in data.items():
            for mode,h in (("loss",.04),("loss",.06),("shot",.16),("sig",1.5),("sig",2.),("sig",3.5)):
                t,n,q,*_ = fit(d,deg,**{mode:h})
                print("%8s %d %s %.2f  %s  %.6f %.6f"%
                      (name,deg,mode,h," ".join("%.5f"%v for v in t),n,q))
    for sig in (0.,2.,3.5):
        print("Mixed+early shared bias, north Qsum lower, no shot / common bounded shot, "
              "sigma=%.1f %.6f %.6f"%(sig,*pair_bound(data,sig)))
    print("Linear bias in x. Response sensitivity. Max Q across four target states and both caps")
    for mode in ("linear","steps","AP"):
        regs = [s.test.Region(raw,mode) for raw in s.test.raw]
        for key,h in (("loss",.04),("loss",.06),("shot",.16),("sig",2.),("sig",3.5)):
            q = {name:max(fit(d,1,regs=regs,**{key:h})[1:3]) for name,d in data.items()}
            print("%s %s %.2f  %.5f   all eight %.5f"%(mode,key,h,max(q[k] for k in target),max(q.values())))
    for sig in (2.,3.5):
        ratios = []
        for d in data.values():
            m,f,v = d
            b = basis[1]@fit(d,1,sig=sig)[0]
            model = proj@((m*b*b+2*f*b*mu[:,None]**2+v*mu[:,None]**4)*np.exp(-(sig*s.ks*mu[:,None])**2))
            ratios.append(np.max(abs(model[3]/model[0])))
        print("sigma %.1f largest sampled |P6/P0| %.8f"%(sig,max(ratios)))


if __name__=="__main__":
    main()
