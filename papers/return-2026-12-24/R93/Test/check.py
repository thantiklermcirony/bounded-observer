"""R93. SDSS DR16 joint distance and redshift-space growth test. Python + NumPy only."""
from pathlib import Path
import hashlib
import numpy as np
from numpy.polynomial.legendre import leggauss
from math import sqrt, exp, erfc, pi

HASH = {
    "LRG": ("a098ea4df320ac1c18a9404237a75ae26953e16403a20294beb1d9573be33c56",
            "409cabbf4ccf6993053427f5a34d52e6557f2429c17777267459471180e72f96"),
    "QSO": ("cddd6cbbca7dadc910a5e8742f1f2144c066cb347b8ba03ae0bd4876fa06d8ed",
            "88f844447fb546792769cdf09b4df7b7a7f77a948f02ef371f54a6f7dddb3d41"),
}
A, W, C = .00080692, 1.e-6, .00034151
PRESENT = A-W+C
OL, OK, OM = A/PRESENT, -W/PRESENT, C/PRESENT


def read(tag):
    stem = 'sdss_DR16_BAOplus_'+tag+'_FSBAO_DMDHfs8'
    paths = [Path(__file__).with_name(stem+suffix) for suffix in ('.dat', '_covtot.txt')]
    assert tuple(hashlib.sha256(p.read_bytes()).hexdigest() for p in paths) == HASH[tag]
    rows = [s.split() for s in paths[0].read_text().splitlines() if s.strip()]
    cov = np.loadtxt(paths[1])
    assert len(rows) % 3 == 0 and cov.shape == (len(rows), len(rows))
    assert [r[2] for r in rows] == ['DM_over_rs', 'DH_over_rs', 'f_sigma8']*(len(rows)//3)
    assert all(rows[i][0] == rows[i-i%3][0] for i in range(len(rows)))
    assert np.array_equal(cov, cov.T)
    np.linalg.cholesky(cov)
    return [float(row[0]) for row in rows[::3]], [float(row[1]) for row in rows], cov


zl, dl, vl = read('LRG')
zq, dq, vq = read('QSO')
z, data = np.array(zl+zq), np.array(dl+dq)
assert np.allclose(z, [.38, .51, .698, 1.48])
V = np.zeros((12, 12))
V[:9, :9], V[9:, 9:] = vl, vq
gidx = np.arange(2, 12, 3)
didx = np.delete(np.arange(12), gidx)


def predictions(n=64, matter=OM):
    def background(a):
        return np.sqrt(1-matter-OK+OK/a**2+matter/a**3)
    # Integral solution D proportional to E times the growth integral.
    u, w = leggauss(n)
    u, w = (1+u)/2, w/2
    a = np.append(1/(1+z), 1.)
    E = background(a)
    r = a[:, None]*u**2
    J = (2*a[:, None]**2.5*u**4/(matter+OK*r+(1-OK-matter)*r**3)**1.5)@w
    D = E*J
    deriv = -(3*matter/a**3+2*OK/a**2)*J/(2*E) + 1/(a*a*E*E)
    g = deriv[:-1]/D[-1]
    chi = (1/background(1/(1+z[:, None]*u))@w)*z/sqrt(PRESENT)
    dm = chi*np.sinc(sqrt(W)*chi/np.pi)
    dh = 1/(sqrt(PRESENT)*E[:-1])
    X = np.zeros((12,2))
    X[0::3,0], X[1::3,0], X[gidx,1] = dm, dh, g
    return X, D[:-1]/D[-1], deriv[:-1]/D[:-1]


def gls(y, cov, design):
    F = design.T@np.linalg.solve(cov, design)
    param = np.linalg.solve(F, design.T@np.linalg.solve(cov, y))
    res = y-design@param
    return param, np.linalg.inv(F), res@np.linalg.solve(cov,res)


def score(diff, cov):
    return diff@np.linalg.solve(cov, diff)


def smooth(eta,steps=1600):
    # Integrate growth ODE in log a. Scale derivative by eta for stability as eta approaches zero.
    # D ~ a^p, p/eta=6/(1+sqrt(1+24*eta)).
    def deriv(x,d,v):
        a=np.exp(x)
        m=OM/(OM+OK*a+OL*a**3)
        h=-(3*OM+2*OK*a)/(2*(OM+OK*a+OL*a**3))
        return eta*v,1.5*m*d-(2+h)*v
    end=np.append(-np.log1p(z),0.)
    t=-20.
    dx=(end-t)/steps
    d=np.ones(5)
    v=6/(1+sqrt(1+24*eta))*d
    for _ in range(steps):
        k1,h1=deriv(t,d,v)
        k2,h2=deriv(t+dx/2,d+dx*k1/2,v+dx*h1/2)
        k3,h3=deriv(t+dx/2,d+dx*k2/2,v+dx*h2/2)
        k4,h4=deriv(t+dx,d+dx*k3,v+dx*h3)
        t+=dx
        d+=dx*(k1+2*k2+2*k3+k4)/6
        v+=dx*(h1+2*h2+2*h3+h4)/6
    return v[:-1]/d[-1]


def chi_tail(q, n):
    """Gaussian diagnostic with integer residual degrees of freedom."""
    x = q/2
    if n % 2 == 0:
        t = s = exp(-x)
        for j in range(1, n//2):
            t *= x/j
            s += t
        return s
    s = erfc(sqrt(x))
    t = 2*sqrt(x/pi)*exp(-x)
    for j in range((n-1)//2):
        s += t
        t *= x/(1.5+j)
    return s


def fmt(arr):
    return ' '.join('%.7f'%a for a in np.atleast_1d(arr))


def growth_test(X):
    y, cov = data[gidx], V[np.ix_(gidx, gidx)]
    template = X[gidx, 1:]
    p, cp, q = gls(y, cov, template)
    print('growth marginal sigma8, sd, Q(3), tail', fmt([p[0], sqrt(cp[0,0]), q, chi_tail(q, 3)]))
    pc, cc, qc = gls(y, cov, np.ones_like(template))
    print('constant f*sigma8, sd, Q(3)', fmt([pc[0], sqrt(cc[0,0]), qc]))
    print('formal zero vector Q(4), outside calibration range', fmt(score(y, cov)))
    train, ct, qt = gls(y[:3], cov[:3,:3], template[:3])
    prediction = train[0]*template[-1,0]
    error = sqrt(cov[-1,-1]+template[-1,0]**2*ct[0,0])
    pull = (y[-1]-prediction)/error
    assert abs(q-qt-pull**2) < 1e-10
    print('growth-only galaxies sigma8, sd, Q(2)', fmt([train[0], sqrt(ct[0,0]), qt]))
    print('growth-only QSO prediction, observed, residual sd, pull',
          fmt([prediction, y[-1], error, pull]))


def joint(X, free=True, report=False):
    mat = X if free else X[:, 1:]
    y = data if free else data-X[:,0]
    p, c, full = gls(y,V,mat)
    assert min(p) > 0
    S = V[np.ix_(didx,didx)]
    dist = score(y[didx], S)
    if free:
        scale, cs, dist = gls(y[didx], S, X[didx,0:1])
    # Validate the nested fit by explicitly fitting a separate amplitude in each row.
    sat = np.eye(12)[:,gidx]
    if free:
        sat = np.column_stack((mat[:,0],sat))
    ps, _, q0 = gls(y,V,sat)
    assert min(ps) > 0 and abs(q0-dist) < 1e-9
    penalty = full-dist
    if report:
        print("joint", "free distance scale" if free else "frozen distance scale")
        if free:
            print("  geometry-only scale, sd", fmt([scale[0], sqrt(cs[0,0])]))
        print("  parameter(s)", fmt(p), "sd", fmt(np.sqrt(c.diagonal())))
        df = len(y)-mat.shape[1]
        print("  Q(%d), tail, geometry Q, growth penalty(3), penalty tail"%df,
              fmt([full,chi_tail(full,df),dist,penalty,chi_tail(penalty,3)]))
        # Hold out the complete QSO block. Include training parameter uncertainty.
        trained, cp, train_q = gls(y[:9],vl,mat[:9])
        resid = y[9:]-mat[9:]@trained
        R = vq+mat[9:]@cp@mat[9:].T
        test_q = score(resid,R)
        assert abs(train_q+test_q-full) < 1e-9
        print("  galaxies-only parameter(s)", fmt(trained), "sd", fmt(np.sqrt(cp.diagonal())))
        print("  QSO predicted DM/rd DH/rd f*sigma8", fmt(dq-resid))
        print("  QSO residual sd", fmt(np.sqrt(R.diagonal())))
        print("  galaxies Q, QSO Q(3), QSO tail", fmt([train_q,test_q,chi_tail(test_q,3)]))
        w = np.linalg.solve(R[:2,:2],R[:2,2])
        r = resid[2]-w@resid[:2]
        sd = sqrt(R[2,2]-w@R[:2,2])
        assert abs(test_q-score(resid[:2],R[:2,:2])-(r/sd)**2) < 1.e-10
        print("  QSO growth marginal pull, conditioned pull", fmt([resid[2]/sqrt(R[2,2]),r/sd]))
        print("  conditioned prediction, residual sd", fmt([dq[2]-r,sd]))
    return p, full, penalty


def main():
    print("SDSS DR16 Gaussian BAOplus LRG + QSO. Four SHA-256 digests verified.")
    X,D,f = predictions()
    refined = predictions(n=128)
    assert max(np.max(abs(a-b)) for a,b in zip((X,D,f),refined)) < 1.e-10
    assert max(abs(smooth(1)-X[gidx,1])) < 5.e-10
    print("Omega_m, Omega_K, Omega_L, c/(H0 rd)", fmt([OM,OK,OL,1/sqrt(PRESENT)]))
    print("z     DM/rd    DH/rd    D/D0       f      fD/D0     f8 data   marginal sd")
    for i,(a,b,g) in enumerate(zip(X[0::3,0],X[1::3,0],X[gidx,1])):
        k = gidx[i]
        print("%.3f %8.5f %8.5f %8.5f %8.5f %8.5f   %8.5f %8.5f"%
              (z[i],a,b,D[i],f[i],g,data[k],sqrt(V[k,k])))
    print("f8 correlations (0.38,0.51), (QSO DM,f8), (QSO DH,f8)",
          fmt([V[i,j]/sqrt(V[i,i]*V[j,j]) for i,j in [(2,5),(9,11),(10,11)]]))
    growth_test(X)
    joint(X, False, True)
    joint(X, True, True)
    Y = X.copy()
    Y[gidx,1] = 1
    p,q,_ = joint(Y)
    print("constant-growth-observable control, scale, f8, joint Q(10)", fmt([*p,q]))
    print("sensitivity to fixed Omega_m at fixed Omega_K: Omega_m, scale, sigma8, joint Q, penalty, tail")
    for m in (.28, OM, .32):
        p,q,pen = joint(predictions(matter=m)[0])
        print(fmt([m,*p,q,pen,chi_tail(pen,3)]))
    print("stress test only: fractional QSO template shift, sigma8, penalty, tail")
    for delta in (-.01,.01):
        Y = X.copy()
        Y[-1,1] *= 1+delta
        p,q,pen = joint(Y)
        print(fmt([delta,p[1],pen,chi_tail(pen,3)]))
    print("phenomenological clustering test eta, scale, sigma8, joint Q, penalty")
    for eta in (1., .7, .5, .25, .1, .01, 0.):
        Y = X.copy()
        # Basis function divided by eta has a smooth limit. Fitted coefficient = eta*sigma8.
        Y[gidx,1] = smooth(eta)
        assert max(abs(Y[gidx,1]-smooth(eta,3200))) < 5.e-10
        p,q,pen = joint(Y)
        if eta:
            print(fmt([eta,p[0],p[1]/eta,q,pen]))
        else:
            print("eta -> 0+, scale, limit of eta*sigma8, joint Q, penalty",fmt([*p,q,pen]))
    ratio = ((2/3)*2997.92458*.02)**2/(1.5*OM*(1+z))
    print("slow R92 wave / dust-source squared-frequency ratio, k=0.02 h/Mpc", fmt(ratio))
    assert min(ratio)>1440
    print("PASS quadrature, independent growth ODE, nested fits, predictive covariance identities")


if __name__=='__main__':
    main()
