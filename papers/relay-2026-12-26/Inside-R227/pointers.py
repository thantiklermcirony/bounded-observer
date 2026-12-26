"""R227. Synthetic origin data for fourteen gravitating scalar pointers.

Second-order jets are ordinary partial derivatives in (t,x,y,z).
NumPy and the standard library only. No time evolution or file writes.
"""
from math import sqrt
import numpy as np


eps, coupling, H = .1, .5, 1/sqrt(3)
eta = np.diag([1., -1., -1., -1.])
box_g = np.array([3*H, 0., 0., 0.])


def close(a, b):
    np.testing.assert_allclose(a, b, rtol=0, atol=2.e-11)


class Jet:
    """Value, gradient and full Hessian at one point."""
    def __init__(self, value, d=None, dd=None):
        self.v = float(value)
        self.d = np.zeros(4) if d is None else np.array(d, dtype=float)
        self.dd = np.zeros((4,4)) if dd is None else np.array(dd, dtype=float)

    def __add__(self, b):
        if not isinstance(b, Jet):
            b = Jet(b)
        return Jet(self.v+b.v, self.d+b.d, self.dd+b.dd)

    __radd__ = __add__

    def __mul__(self, b):
        if not isinstance(b, Jet):
            return Jet(self.v*b, self.d*b, self.dd*b)
        cross = np.outer(self.d, b.d)
        return Jet(self.v*b.v, self.d*b.v+self.v*b.d,
                   self.dd*b.v+self.v*b.dd+cross+cross.T)

    __rmul__ = __mul__

    def power(self, a):
        assert self.v > 0
        linear = a*self.v**(a-1)
        return Jet(self.v**a, linear*self.d,
                   linear*self.dd+a*(a-1)*self.v**(a-2)*np.outer(self.d,self.d))

    def exponential(self):
        return Jet(1., self.d, self.dd+np.outer(self.d,self.d))*np.exp(self.v)


def components(fields):
    return (np.array([f.v for f in fields]), np.array([f.d for f in fields]),
            np.array([f.dd for f in fields]))


def initial_fields():
    t,x,y,z = [Jet(0., col) for col in np.eye(4)]
    # At the origin these are the exact jets of sin and cos.
    sin = lambda u: u
    cos = lambda u: 1+(-.5)*u*u
    a = [u*(1/sqrt(2)) for u in (cos(x),sin(x),cos(y),sin(y),Jet(0))]
    q = [u*cos(z)*sign for u,sign in zip(a[:4], [1,1,-1,-1])] + [sin(z)]
    P = 1+.5*sin(x)*sin(y)
    fields = [.2*(4*u+3*v)+t*P*.2*((-3)*u+4*v) for u,v in zip(a,q)]
    fields += [1+(-1)*cos(w) for w in (x,y,z)]
    fields += [sin(x)*sin(y), sin(x)*sin(z), sin(y)*sin(z)]
    fields += [t*sin(w) for w in (x,y,z)]
    fields = [f*eps for f in fields]
    v, d, _ = components(fields)
    close(d[:,0] @ d[:,1:], np.zeros(3))
    energy = (v@v+np.sum(d*d))/2
    rho = 3*H**2+1-energy
    assert rho > 0
    # rho(n) is strictly increasing for n>0.
    lo, hi = 0., rho
    for _ in range(70):
        n = (lo+hi)/2
        if n+n**(4/3)+coupling*n*(v@v)/2 < rho:
            lo = n
        else:
            hi = n
    close(n+n**(4/3)+coupling*n*(v@v)/2, rho)
    mass2 = 1+coupling*n
    for f in fields:
        f.dd[0,0] = np.trace(f.dd[1:,1:])-box_g@f.d-mass2*f.v

    # One constant orthogonal matrix for values and all derivatives.
    w = v/np.linalg.norm(v)-np.ones(14)/sqrt(14)
    O = np.eye(14)-2*np.outer(w,w)/(w@w)
    close(O.T@O, np.eye(14))
    mixed = [sum(f*c for f,c in zip(fields,row)) for row in O]
    mv, md, mdd = components(mixed)
    close(mv, np.full(14, eps/sqrt(14)))
    close(md.T@md, d.T@d)
    close(np.einsum("ab,iab->i", eta, mdd)+md@box_g+mass2*mv, np.zeros(14))
    print(f"Origin: scalar energy {energy:.7f}, fluid rho {rho:.7f}, n {n:.9f},"
          f" mixed field {mv[0]:.9f}")
    return mixed, mass2


def reconstruct(roots):
    # Fit Q^{ab} u_ab + L^a u_a + C u = 0 with Q^{tt}=1.
    v, d, dd = components(roots)
    i,j = np.triu_indices(4)
    i,j = i[1:],j[1:]
    design = np.column_stack([dd[:,i,j]*(1+(i!=j)), d, v])
    assert np.linalg.matrix_rank(design) == 14
    fit = np.linalg.solve(design, -dd[:,0,0])
    Q = np.eye(4)
    Q[i,j] = Q[j,i] = fit[:9]
    return Q, fit[9:13], fit[13]


def box_drift(Q, dh):
    # dh[c,a,b] is a separate input from the representative in a neighbourhood.
    # It cannot be reconstructed from the fourteen origin rows alone.
    cs = dh + dh.swapaxes(0,1) - dh.transpose(1,2,0)
    return -.5*np.einsum("ab,cd,abd->c", Q, Q, cs)


def show_jet(name, f):
    packed = np.r_[f.v, f.d, f.dd[np.triu_indices(4)]]
    print(name, *(f"{x:.7f}" for x in packed))


def experiment(fields, mass2, K, p, S, report=False):
    # W=ell U. The measured rate uses W. The representative h=e^(-2 sigma)g
    # has sigma=0 here, gradient p, Hessian S. The magnitude of W relative to
    # h is supplied as a local scalar record, including both derivative orders.
    ell = Jet(0., K).exponential()
    sigma = Jet(0., p, S)
    norm_h_W = (ell*ell*((-2)*sigma).exponential()).power(.5)
    rates = [coupling*ell*f*f for f in fields]
    raw = [r.power(.5) for r in rates]
    unit = [(r*norm_h_W.power(-1)).power(.5) for r in rates]
    if report:
        print("First channel: value, t x y z derivatives, then upper Hessian in row order.")
        show_jet("Raw sqrt rate:", raw[0])
        show_jet("h-unit sqrt rate:", unit[0])
    for measured, expected in zip(components(raw), components(
            [sqrt(coupling)*ell.power(.5)*f for f in fields])):
        close(measured, expected)
    for measured, expected in zip(components(unit), components(
            [sqrt(coupling)*(.5*sigma).exponential()*f for f in fields])):
        close(measured, expected)
    Qraw, Lraw, _ = reconstruct(raw)
    Q, L, C = reconstruct(unit)
    close(Qraw, eta)
    close(Q, eta)
    close(Lraw, box_g-eta@K)
    close(C, mass2+.25*p@eta@p-.5*(np.sum(eta*S)+box_g@p))
    # Independent synthetic metric derivative supplied after the wave fit.
    dg = np.zeros((4,4,4))
    dg[0,1:,1:] = -2*H*np.eye(3)
    dh = dg-2*p[:,None,None]*eta
    close(box_drift(Q,dg), box_g)
    box_h = box_drift(Q, dh)
    recovered = np.linalg.solve(Q, L-box_h)
    close(recovered,p)
    return L, C, recovered


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    fields, mass2 = initial_fields()
    zero = np.zeros(4)
    S = np.array([[.4,.1,0.,-.2],[.1,-.3,.1,0.],[0.,.1,.15,.05],[-.2,0.,.05,.7]])
    lapses = (zero, np.array([.9,-.2,.6,-.8]), np.array([-.34,.77,.5,.15]))
    for p, dd in ((zero, 0*S), (np.array([.2,-.1,.35,.7]), S),
                  (np.array([-.6,.4,.2,-.5]), -2*S)):
        results = [experiment(fields,mass2,K,p,dd,report=(dd is S and j == 1))
                   for j,K in enumerate(lapses)]
        for L,C,recovered in results[1:]:
            close(L,results[0][0])
            close(C,results[0][1])
        print("Recovered log-clock gradient:", *(f"{0. if abs(x)<1.e-10 else x:.4f}"
                                                for x in results[0][2]))
    print("14 independent rows, principal form (+---), 3 lapses x 3 representatives passed.")
