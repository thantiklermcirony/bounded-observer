"""R227 Probes. Synthetic Cauchy-slice calculations, NumPy, no files written.

Solve the coupled spatial Einstein and scalar equations for accelerations
without using the reduced trace identity. This is not a time evolution.
"""
import numpy as np


N = 12
axes = range(3)
H = 1/np.sqrt(3)
mass2 = np.array([1., 2.])
upper = np.triu_indices(3)
point = (1, 2, 3)


def diff(a, j):
    shape = [1]*a.ndim
    shape[j] = N
    ik = (1j*np.fft.fftfreq(N, d=1/N)).reshape(shape)
    return np.fft.ifft(ik*np.fft.fft(a, axis=j), axis=j).real


def grad(a):
    return np.stack([diff(a, j) for j in axes], axis=-1)


def seeds():
    x, y, z = np.indices((N, N, N))*2*np.pi/N
    zero = np.zeros_like(x)
    A = np.stack([np.cos(x), np.sin(x), np.cos(y), np.sin(y), zero], -1)/np.sqrt(2)
    B = A*np.array([1, 1, -1, -1, 1])
    Q = np.cos(z)[..., None]*B
    Q[..., 4] = np.sin(z)
    f, n = (4*A+3*Q)/5, (-3*A+4*Q)/5
    p = 1+.5*np.sin(x)*np.sin(y)
    v = p[..., None]*n
    J = np.concatenate([f[..., None], v[..., None], grad(f)], axis=-1)
    sv = np.linalg.svd(J, compute_uv=False)
    assert abs(sv.min()-1/(5*np.sqrt(2))) < 1.e-11
    assert abs(sv.max()-1.5) < 1.e-11
    print(f"Global design on {N}^3 grid: singular values {sv.min():.8f} to {sv.max():.8f}")
    return f, v, p, 1+9*np.cos(z)**2/25


def constraints(f, v, xi):
    # Species share the same initial profiles here. Last axis counts copies.
    df = grad(f)
    normf = np.sum(f*f, -1)
    F = 1+sum(xi)*normf
    Ft = 2*sum(xi)*np.sum(f*v, -1)
    Hess = grad(grad(F))
    lap = np.trace(Hess, axis1=-2, axis2=-1)
    kin = np.sum(v*v, -1)
    pot = np.sum(df*df, axis=(-2, -1))
    E = 3*H**2*F+1-lap+3*H*Ft-kin-pot-sum(mass2)*normf/2
    j = H*grad(F)-grad(Ft)-2*np.sum(v[..., None]*df, -2)
    rho = E-np.sum(j*j, -1)/E
    assert np.min(E-np.linalg.norm(j, axis=-1)) > 0
    return dict(f=f, v=v, df=df, F=F, Ft=Ft, Hess=Hess, E=E, j=j, rho=rho,
                lapf=np.trace(grad(df), axis1=-2, axis2=-1))


def accelerations(row, xi):
    # A=ddot h/2. Six metric and 2*copies scalar accelerations.
    f, v, df = row["f"], row["v"], row["df"]
    t = np.eye(3)
    pressure = v@v - np.sum(df*df) - sum(mass2)*(f@f)/2
    matter = 2*df.T@df + t*pressure + np.outer(row["j"], row["j"])/row["E"]
    Fij = row["Hess"]

    def residual(w):
        A = np.zeros((3, 3))
        A[upper] = w[:6]
        A[upper[::-1]] = w[:6]
        dd = w[6:].reshape(2, -1)
        Ftt = 2*(xi@(v@v+dd@f))
        correction = Fij + t*(Ftt+2*H*row["Ft"]-np.trace(Fij))
        G = A + (H**2-np.trace(A))*t
        einstein = row["F"]*G-t-matter-correction
        kg = dd + 3*H*v - row["lapf"] + np.outer(mass2-2*xi*np.trace(A), f)
        return np.r_[einstein[upper], kg.ravel()]

    dim = 6+2*len(f)
    b = residual(np.zeros(dim))
    w = np.linalg.solve(np.array([residual(e)-b for e in np.eye(dim)]).T, -b)
    assert np.max(abs(residual(w))) < 2.e-12
    return -2*sum(w[[0, 3, 5]]), w[6:].reshape(2, -1)


def at(fields, index):
    return {name: value[index] for name, value in fields.items()}


def recover(f, v, df, lapf, dd):
    # Unfitted log-gain gradient (qt,q) in one local chart.
    qt, q = .17, np.array([.21, -.14, .36])
    op = dd+3*H*v-lapf + 2*(qt*v-df@q)+(qt*qt-q@q+3*H*qt)*f
    J = np.column_stack([f, v+qt*f, df+np.outer(f,q)])
    return np.linalg.solve(J, -op.T).T


def cone_without_input(f, v, R, xi):
    # Only for the extended 14+5 design at the origin. The new components
    # have zero first jets there, hence the old constraint and R are intact.
    coords = np.indices((N, N, N))*2*np.pi/N
    sx = np.sin(coords)
    extra = np.stack([1-np.cos(coords[j]) if j==k else sx[j]*sx[k]
                      for j,k in zip(*upper)], -1)
    origin = (0, 0, 0)
    f1 = np.concatenate([f, extra, np.zeros_like(f[..., :3])], axis=-1)
    v1 = np.concatenate([v, np.zeros_like(extra), np.moveaxis(sx, 0, -1)], axis=-1)
    # Solve with tt coefficient normalized to one. Off-diagonal columns
    # correspond to the full mixed-derivative coefficients, including two.
    M = np.zeros((19, 19))
    b = np.zeros(19)
    for i, (val, vel, block) in enumerate(((f1, v1, slice(0,14)), (f, v, slice(14,19)))):
        hess = grad(grad(val))[origin]
        M[block, :6] = hess[:, upper[0], upper[1]]
        M[block, 6:9] = grad(vel)[origin]
        M[block, 9+5*i:14+5*i] = np.column_stack(
            [val[origin], vel[origin], grad(val)[origin]])
        b[block] = (3*H*vel[origin]+(mass2[i]+xi[i]*R)*val[origin]
                    -np.trace(hess, axis1=1, axis2=2))
    assert np.linalg.matrix_rank(M) == 19
    coeff = np.linalg.solve(M,b)
    assert np.max(abs(coeff[:6]+np.eye(3)[upper])) < 1.e-12
    assert np.max(abs(coeff[6:9])) < 1.e-12
    assert np.max(abs(coeff[9::5]-mass2-xi*R)) < 1.e-12
    print("Extended design: 19 independent rows, recovered normalized principal form (+---).")


def simultaneous(f, v, p, X, xi, eps):
    fields = constraints(eps*f, eps*v, xi)
    assert np.max(abs(fields["j"])) < 2.e-12
    cost = 2-fields["rho"]
    assert np.max(abs(cost-eps**2*(p*p+X+1.5-sum(xi)))) < 2.e-12
    # Mixed x,y derivative at the origin using the z=0 slice. The predicted
    # R is a finite trigonometric polynomial strictly below the cutoff.
    R = np.empty((N, N))
    for ix, iy in np.ndindex(R.shape):
        r = at(fields, (ix, iy, 0))
        R[ix, iy], dd = accelerations(r, xi)
        C = recover(r["f"], r["v"], r["df"], r["lapf"], dd)
        assert np.max(abs(C[:, 1:]-2*np.array([-.17, .21, -.14, .36]))) < 2.e-11
        U = C[:, 0]+3*H*.17-.17**2+.21**2+.14**2+.36**2+R[ix, iy]/6
        assert np.max(abs(U-mass2-(xi+1/6)*R[ix, iy])) < 2.e-11
    xy = diff(diff(R, 0), 1)[0, 0]
    predicted = eps**2*(3+6*sum(xi))/(1+eps**2*(xi@(1+6*xi)))
    assert abs(xy-predicted) < 2.e-11
    assert abs(R[0,0]-R[3,3]) > 1.e-4
    # Refit arbitrary nonminimal coefficients, gains and a tilted fluid.
    for B in (-1., .4, 1.):
        Fprime = 1+eps**2*(.75*2**2-.1*3**2)
        Gxy = -B*xy
        Fxy = -(Fprime-1)*B*xy
        for vy in (-.95, .1, .85):
            tx = .17
            errxy = Fprime*Gxy-Fxy-vy*tx
            assert abs(errxy+vy*tx+B*xy) < 1.e-12
            assert abs(B*xy) <= abs(errxy)+abs(tx)+1.e-12
    print(f"xi sum={sum(xi):.6g}, eps={eps:g}: mean probe energy {cost.mean():.8f},"
          f" R_xy={xy:.9f}, unit slope residual bound {abs(xy)/2:.9f}")
    if sum(xi) > 0:
        cone_without_input(f, v, R[0,0], xi)


def separate(f, v, xi, eps):
    # Each setting has its own corrected dust data and its own curvature.
    rows, acc = [], []
    for k in range(5):
        r = at(constraints(eps*f[..., k:k+1], eps*v[..., k:k+1], xi), point)
        _, dd = accelerations(r, xi)
        rows.append(r)
        acc.append(dd)
    args = [np.concatenate([r[key] for r in rows])/eps for key in ("f","v","df","lapf")]
    return recover(*args, np.hstack(acc)/eps)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    f, v, p, X = seeds()
    xi = np.array([-1/6, 5/6])
    simultaneous(f, v, p, X, xi, .1)
    simultaneous(f, v, p, X, np.zeros(2), .1)
    true = np.zeros((2, 5))
    true[:, 0] = mass2+2*xi+.17**2-.21**2-.14**2-.36**2-3*H*.17
    true[:, 1:] = 2*np.array([-.17, .21, -.14, .36])
    errors = [separate(f, v, xi, e)-true for e in (.1, .05, .025, .0125)]
    raw = np.array([np.max(abs(a)) for a in errors])
    corrected = np.array([np.max(abs(4*b-a))/3 for a,b in zip(errors, errors[1:])])
    assert 3.8 < min(raw[:-1]/raw[1:]) and max(raw[:-1]/raw[1:]) < 4.2
    assert 15 < min(corrected[:-1]/corrected[1:]) and max(corrected[:-1]/corrected[1:]) < 17
    print("Separate settings, max coefficient error:", *(f"{a:.6g}" for a in raw))
    print("Two-amplitude correction:", *(f"{a:.6g}" for a in corrected))
    print("Probe checks passed.")
