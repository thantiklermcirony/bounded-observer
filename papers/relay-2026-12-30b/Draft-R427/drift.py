"""R427. Finite-dimensional trace tests. Python 3.11 with NumPy."""
from itertools import product
from math import sqrt
import numpy as np


def local(d):
    """Hermitian matrices orthonormal for trace divided by d."""
    out = [np.eye(d, dtype=complex)]
    for i in range(d):
        for j in range(i + 1, d):
            e = np.zeros((d, d), complex)
            e[i, j] = sqrt(d/2)
            out.extend([e + e.T, -1j*(e - e.T)])
    for i in range(1, d):
        out.append(np.diag([1]*i + [-i] + [0]*(d-i-1))*sqrt(d/(i*(i+1))))
    a = np.array(out)
    assert np.allclose(a.reshape(d*d, -1).conj() @ a.reshape(d*d, -1).T,
                       d*np.eye(d*d))
    return a


def tensor(*terms):
    out = terms[0]
    for term in terms[1:]:
        out = np.kron(out, term)
    return out


class Model:
    def __init__(self, dims, r, edges):
        n = len(dims)
        bases = [local(d) for d in (*dims, r)]
        labels = list(product(*(range(len(a)) for a in bases)))
        supp = np.array([[v != 0 for v in lab[:-1]] for lab in labels])
        self.vis = np.array([not lab[-1] and
                             any(set(np.flatnonzero(s)) <= edge for edge in edges)
                             for lab, s in zip(labels, supp)])
        self.full = np.array([tensor(*(a[j] for a, j in zip(bases, lab)))
                              for lab in labels])
        self.D = self.full.shape[-1]
        self.A = self.full[self.vis]
        self.supp = supp
        self.groups = [np.flatnonzero(self.vis & supp[:, i] & (supp.sum(1) == 1))
                       for i in range(n)]
        self.B = self.full[np.concatenate(self.groups)]
        self.weights = np.array([[float(i == j)/(2*d*d)
                                  for j, row in enumerate(self.groups) for _ in row]
                                 for i, d in enumerate(dims)])

    def coeff(self, ops, full=False):
        a = self.full if full else self.A
        return np.einsum("aij,...ij->...a", a.conj(), ops)/self.D

    def fit(self, slopes, curvature):
        # Inputs are i times the lag derivatives and minus second derivatives.
        m = np.einsum("ba,aij->bij", slopes, self.A)
        c = np.einsum("ib,bjk->ijk", self.weights,
                      self.B @ m - m @ self.B)
        degree = self.supp[self.vis].sum(1)
        projected = self.coeff(c.sum(0))
        projected[1:] /= degree[1:]
        projected[0] = 0
        leak = self.weights @ (curvature - np.sum(abs(slopes)**2, axis=1))
        return projected, leak

    def exact(self, H):
        comm = self.B @ H - H @ self.B
        slopes = self.coeff(comm)
        curv = np.sum(abs(comm)**2, axis=(1, 2))/self.D
        found, eta = self.fit(slopes, curv)
        # Independently project the supplied H onto the entire tensor basis.
        direct = self.coeff(H, full=True)
        direct[0] = 0
        energy = abs(direct)**2
        hidden = ~self.vis & self.supp.any(1)
        assert np.max(abs(found-direct[self.vis])) < 2e-12
        assert np.max(abs(eta-self.supp[hidden].T @ energy[hidden])) < 2e-12
        return found, eta, energy[hidden].sum(), slopes, curv

    def lags(self, H, t):
        e, v = np.linalg.eigh(H)
        u = (v*np.exp(1j*t*e)) @ v.conj().T
        return self.coeff(u @ self.B @ u.conj().T)


def detector():
    m = Model((2, 3, 2), 2, [{0, 1}, {1, 2}])
    I, X, Y, Z = local(2)
    J, L, T = local(3)[[0, 1, 7]]
    visible = (.7*tensor(I, J, I, I) + .2*tensor(X, J, I, I)
               + .3*tensor(X, T, I, I) + .4*tensor(I, L, Z, I))
    base = visible + .6*tensor(I, J, I, Y)
    H = (base + .5*tensor(Z, J, I, X) + .3*tensor(Z, J, Z, I)
         + .4*tensor(Z, T, Z, Y))
    original, empty, _, _, _ = m.exact(base)
    recovered, eta, e, slopes, curv = m.exact(H)
    assert np.allclose(original, recovered) and np.allclose(empty, 0)
    assert np.allclose(eta, [.50, .16, .25]) and abs(e-.5) < 1e-12
    assert np.max(abs(m.lags(visible, .8)-m.lags(base, .8))) < 1e-12
    print("Active dimensions 2,3,2 and multiplicity 2. Span", len(m.A))
    print("  visible traceless squared norm %.6f" % np.vdot(recovered, recovered).real)
    print("  hidden squared norm %.6f, site energies" % e, *np.round(eta, 8))
    print("  summed residual %.6f, inert-only control zero within 1e-12" % eta.sum())

    # Positive lags only, rounded both components to seven decimals.
    t, W, eps = .005, 6, 1e-7
    assert np.ptp(np.linalg.eigvalsh(H)) < W
    # These are expansion coefficients for each B in the A basis.
    init = m.coeff(m.B)
    f1, f2 = [np.round(m.lags(H, lag), 7) for lag in (t, 2*t)]
    approximate = 1j*(4*f1 - f2 - 3*init)/(2*t)
    bend = 2*(1 - np.sum(init.conj()*f1, axis=1).real)/t**2
    _, estimate = m.fit(approximate, bend)
    dm = W**3*t**2 + 5*sqrt(len(m.A))*eps/(2*t)
    dc = W**4*t**2/12 + 2*eps/t**2
    allowance = m.weights @ (dc + dm*(2*np.linalg.norm(approximate, axis=1) + dm))
    assert max(np.linalg.norm(approximate-slopes, axis=1)) < dm
    assert max(abs(curv-bend)) < dc
    assert np.all(abs(eta-estimate) <= allowance)
    assert min(estimate-allowance) > 0
    print("  positive lags .005,.010 and complex error cap 1e-7")
    for i in range(3):
        print("  site %d estimate %.6f allowance %.6f" %
              (i+1, estimate[i], allowance[i]))

    rng = np.random.default_rng(427)
    for _ in range(12):
        a = rng.normal(size=(m.D,m.D)) + 1j*rng.normal(size=(m.D,m.D))
        m.exact((a+a.conj().T)/2)
    print("  12 dense Hermitian checks agree within 2e-12")


def alternatives():
    I, X, _, Z = local(2)
    for r in (1, 2):
        m = Model((2, 2, 2), r, [{0}, {1}, {2}])
        unit = np.eye(r)
        pair = (tensor(Z,Z,I,unit)+tensor(Z,I,Z,unit)+tensor(I,Z,Z,unit))/sqrt(2)
        triple = tensor(Z,Z,Z,unit)
        _, eta, e, slopes, curv = m.exact(triple)
        _, eta2, e2, s2, c2 = m.exact(pair)
        assert np.allclose(slopes,s2) and np.allclose(curv,c2)
        assert np.allclose(eta, eta2) and np.allclose(eta, 1)
        assert np.allclose([e,e2], [1,1.5])
        # Full mixed second derivative matrix, including across probes.
        def gram(H):
            comm = m.B @ H - H @ m.B
            return np.einsum("bij,cij->bc", comm.conj(), comm)/m.D
        assert np.allclose(gram(pair),gram(triple))
        if r == 1:
            print("No spectator, identical first two derivatives, squared norms 1 and 1.5")
            continue
        side = tensor(Z,I,I,Z)+tensor(I,Z,I,Z)+tensor(I,I,Z,Z)
        _, eta3, e3, _, _ = m.exact(side)
        assert np.allclose(eta3, 1) and abs(e3-3) < 1e-12
        for t in np.linspace(0, 2*np.pi, 41):
            assert np.max(abs(m.lags(triple,t)-m.lags(side,t))) < 1e-12
        probe = tensor(X,X,I,I)
        def extra(H):
            u = np.exp(1j*np.pi*np.diag(H)/4)
            return np.vdot(probe,u[:,None]*probe*u.conj()[None,:]).real/m.D
        assert np.allclose([extra(triple),extra(side)], [1,0])
        print("With spectator, identical singleton tables at 41 lags, squared norms 1 and 3")
        print("  added XX return at pi/4 is 1 versus 0 within 1e-12")


if __name__ == "__main__":
    detector()
    alternatives()
