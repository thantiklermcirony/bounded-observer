"""R223. Transverse comparisons, mass sign and finite holdout bounds."""
from itertools import combinations, product
from math import sqrt, comb
import numpy as np

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

rng = np.random.default_rng(223)
outer = np.outer
op = lambda M: np.linalg.norm(M, 2)
eig = lambda M: np.linalg.eigvalsh(M)[0]


def transform(A):
    return np.linalg.det(A)**(1/(len(A)+2)) * np.linalg.inv(A)


def inverse(B):
    return np.linalg.inv(B)/sqrt(np.linalg.det(B))


def parameters(M, d):
    O = M[(0,)*d]
    b, r = [], []
    for i, a in enumerate(np.eye(d, dtype=int)):
        s, t = M[tuple(a)][i, i], M[tuple(-a)][i, i]
        b.append((s-t)/4)
        r.append((s+t)/2-O[i, i])
    return O, np.array(b), (min(r)+max(r))/2


def poly(x, law):
    O, b, rho = law
    return O + outer(x, b) + outer(b, x) + rho*outer(x, x)


def sign(law):
    O, b, rho = law
    return rho - b @ np.linalg.solve(O, b)


def band(q, law, R):
    """Energy and two derivatives using (5), independently of poly(x)."""
    O, b, rho = law
    A = inverse(O)
    ell = np.linalg.solve(O, b)/R
    c = sqrt(np.linalg.det(O))*sign(law)/R**2
    Q = q@A@q
    a = 1+ell@q
    y = sqrt(a*a+c*Q)
    F = Q/(a+y)
    u = (A@q-ell*F)/y
    return F, u, (A-outer(ell, u)-outer(u, ell)-c*outer(u, u))/y


def survey(M):
    d = len(next(iter(M)))
    err = 0.
    for i, j in combinations(range(d), 2):
        for s, t in product((-1, 0, 1), repeat=2):
            a = np.zeros(d)
            a[i], a[j] = s, t
            base = M[tuple(a)]
            for x, A in M.items():
                u, v = t-x[j], x[i]-s
                r = u*u+v*v
                if r:
                    H = A-base
                    val = abs(u*u*H[i, i]+2*u*v*H[i, j]+v*v*H[j, j])/r
                    err = max(err, val)
    fit = parameters(M, d)
    residual = max(op(B-poly(x, fit)) for x, B in M.items())
    assert err/2 <= residual + 2e-13
    assert residual <= 16*(d+1)*err + 2e-13
    return fit, err, residual


def angular():
    # Test the conversion constant on arbitrary normalized cubic jets.
    from itertools import permutations
    for d in (2, 3, 4):
        I = np.eye(d)
        K2 = 3*d*(d-1)*(4/9)**2 + 6*comb(d, 3)*(8/9)**2
        planes = [(I[i], I[j], a) for i, j in combinations(range(d), 2)
                  for a in (0, np.pi/6)]
        planes.extend((I[i], (I[j]+I[k])/sqrt(2), 0)
                      for i, j, k in combinations(range(d), 3))
        for _ in range(20):
            C = rng.normal(size=(d, d, d))
            C = sum(C.transpose(p) for p in permutations(range(3)))/6
            t = np.einsum('ijj->i', C)/(d+2)
            part = np.einsum('i,jk->ijk', t, I)
            T = C-part-part.transpose(1, 0, 2)-part.transpose(2, 1, 0)
            assert np.linalg.norm(np.einsum('ijj->i', T)) < 1e-12
            sums = []
            for u, v, theta in planes:
                angles = theta+np.arange(3)*2*np.pi/3
                rays = outer(np.cos(angles), u)+outer(np.sin(angles), v)
                sums.append(np.einsum('ijk,ni,nj,nk', C, rays, rays, rays))
            assert np.linalg.norm(T) <= sqrt(K2)*max(map(abs, sums))+1e-12
    print("Angular residual bound checked on 60 normalized jets.")


def patch():
    d, R = 3, .8
    nu = 1+d/2
    O = np.array([[1.2, .1, .02], [.1, 1., -.05], [.02, -.05, 1.1]])
    law = O, np.array([.05, -.04, .02]), .12
    grid = list(product(np.linspace(-1, 1, 9), repeat=d))
    M = {}
    for x in grid:
        A = band(R*np.array(x), law, R)[2]
        B = transform(A)
        assert op(poly(x, law)-B) < 3e-14
        M[x] = B
    exact, e0, u0 = survey(M)
    assert e0 < 1e-13 and u0 < 1e-13
    print("Exact survey, %d sites. Chord %.3g, residual %.3g." % (len(grid), e0, u0))
    sigma = 2e-5
    noisy = {}
    for x in grid:
        z = rng.normal(size=d)
        noisy[x] = M[x] + sigma*rng.uniform(-1, 1)*outer(z, z)/(z@z)
    fit, e, u = survey(noisy)
    assert e <= 2*sigma + 1e-13
    P, b, rho = fit
    m0 = eig(P)
    eb = sqrt(d)*sigma/2
    vb = np.linalg.norm(b)
    budget = (2*sigma+eb*(2*vb+eb)/(m0-sigma)
              +vb**2*sigma/(m0*(m0-sigma)))
    assert abs(sign(fit)-sign(law)) <= budget < sign(fit)
    print("Noisy chord %.7g, residual %.7g, general bound %.7g." % (e, u, 64*e))
    print("Sign statistic %.7g, ambiguity radius %.7g." % (sign(fit), budget))
    # In this synthetic band the actual pure B second derivative is 2*rho_true.
    h = .25
    DB = sigma+u + d*h*h*(2*law[2]+2*abs(rho))/8
    mP = eig(P-outer(b, b)/rho)
    zeta = DB/mP
    assert zeta < 1
    low, high = (1+zeta)**(-nu), (1-zeta)**(-nu)
    K = mP**(-nu)
    max_relative = 0.
    for x in rng.uniform(-1, 1, size=(300, d)):
        q = R*x
        assert op(poly(x, law)-poly(x, fit)) <= DB
        f, v, A = band(q, law, R)
        g, w, C = band(q, fit, R)
        assert eig(A-low*C) >= 0 and eig(high*C-A) >= 0
        assert low*g <= f <= high*g
        assert np.linalg.norm(v-w) <= max(1-low, high-1)*K*np.linalg.norm(q)
        max_relative = max(max_relative, abs(f/g-1))
    print("Energy ratio certificate [%.6f, %.6f], sampled max deviation %.6g."
          % (low, high, max_relative))
    bad = dict(M)
    x = (.5, .0, .0)
    bad[x] = M[x]+np.diag([0., .01, 0.])
    _, reject, _ = survey(bad)
    assert reject > 2*sigma
    print("Altered transverse cost rejects at discrepancy %.6g." % reject)

    # A distinct convex energy with a fourth power term, no derivative prior.
    def value(q):
        return band(q, fit, R)[0]+.002*q[0]**4
    w = max(abs(value(q)-band(q, fit, R)[0]) for q in R*np.array(grid))
    H2 = d*(h*R)**2
    U = 3*w+9*K*H2/8
    for q in rng.uniform(-R, R, size=(100, d)):
        g, v, C = band(q, fit, R)
        assert -U <= value(q)-g <= w+K*H2/8
        l = min(R-max(abs(q)), 2*sqrt(U/K))
        assert .008*abs(q[0])**3 <= 2*U/l+K*l/2
    print("Convex holdout energy bound [%.6g, %.6g]." % (-U, w+K*H2/8))


def signs():
    d, R, gamma = 3, .8, .2
    common = np.eye(d)
    threshold = gamma*d*R**2
    for s in (-1, 0, 1):
        law = common, np.zeros(d), s*gamma*R**2
        M = {x: transform(band(R*np.array(x), law, R)[2])
             for x in product((-1., 0., 1.), repeat=d)}
        fit, err, residual = survey(M)
        assert err < 1e-13 and residual < 1e-13
        assert abs(sign(fit)-s*gamma*R**2) < 1e-13
        assert abs(max(op(B-common) for B in M.values())-abs(s)*threshold) < 1e-13
    print("Both signs and parabola pass. Binary noise threshold %.6g." % threshold)


if __name__ == "__main__":
    angular()
    patch()
    signs()
    print("All stability checks passed.")
