"""R226 Amplitude.md. Four spacetime dimensions and two internal components.

Synthetic differential tests, using only Python and NumPy. Run with assertions
enabled. The reconstruction uses measured B and H, without dividing out M.
"""
from itertools import combinations
import numpy as np

ETA = np.diag([1., -1., -1., -1.])
AXIS = np.eye(4)
UNIT = np.eye(2)
ROT = np.array([[0., -1.], [1., 0.]])
BASE = np.array([0., .26, -.13, 0.])
POINTS = [BASE, np.array([.1, -.32, .49, -.2]), np.array([-.1, .43, .27, .8])]
INPUTS = [np.array([1.2, .7]), np.array([-.8, 1.3]), np.array([.45, -1.4])]


def close(a, b, tol=1.e-10):
    assert np.max(np.abs(np.asarray(a)-np.asarray(b))) < tol, (a, b)


def derivative(fun, point, direction):
    # Holomorphic extension around real data. Do not conjugate complex inputs.
    step = 1.e-24
    return np.imag(fun(point+1j*step*direction))/step


def sigma(q):
    _, x, y, _ = q
    return .2*np.sin(x) + x*y - .15*y*y


def beta(q):
    _, x, y, _ = q
    return np.array([0., .2*np.cos(x)+y, x-.3*y, 0.])


def gain(q):
    _, x, y, _ = q
    theta = .4*x-.25*y+x*y+.3*y*y
    r = np.cos(theta)*UNIT + np.sin(theta)*ROT
    log_scales = np.array([x, -.5*x+.7*y])
    scale = np.diag(np.exp(log_scales))
    m = scale @ r
    inv = r.T @ np.diag(np.exp(-log_scales))
    dt = np.array([0., .4+y, -.25+x+.6*y, 0.])
    dl = np.array([[0., 0.], [1., -.5], [0., .7], [0., 0.]])
    dm = np.array([np.diag(d) @ m + t*m @ ROT
                   for d, t in zip(dl, dt)])
    return m, inv, dm


def measured_connection(q):
    m, inv, dm = gain(q)
    # Before changing frame A_y=x ROT, all other A_a=0.
    a = AXIS[2, :, None, None] * q[1] * ROT
    return m @ a @ inv - dm @ inv + beta(q)[:, None, None]*UNIT


def force(q, u, kind):
    m, inv, _ = gain(q)
    v = inv @ u
    r = np.dot(v, v)
    if kind == "trig":
        coefficient = np.sin(r)
    elif kind == "changing5":
        coefficient = np.exp(.6*q[1]-.4*q[2])*r**2
    elif kind == "mixed":
        coefficient = np.exp(.6*q[1]-.4*q[2])*r**2 + r**3
    else:
        assert kind in (3, 5, 7)
        coefficient = r**((kind-1)//2)
    return np.exp(2*sigma(q)) * (m @ (coefficient*v))


def records(q, u, kind):
    # The only inputs to this stage are H, B and the measured column u.
    space = lambda r: force(r, u, kind)
    field = lambda v: force(q, v, kind)
    h = field(u)
    j = 3*h-derivative(field, u, u)  # w=1
    l = np.array([derivative(space, q, e) + b @ h - derivative(field, u, b @ u)
                  for e, b in zip(AXIS, measured_connection(q))])
    return j, l


def infer(j, l):
    assert np.dot(j, j) > 1.e-10
    result = l @ j / np.dot(j, j)
    close(l, np.outer(result, j), 1.e-10*(1+np.max(abs(l))))
    return result


def gauge_test(q):
    m, inv, dm = gain(q)
    close(m @ inv, UNIT)
    close(dm, np.array([derivative(lambda r: gain(r)[0], q, e) for e in AXIS]))
    close(beta(q), np.array([derivative(sigma, q, e) for e in AXIS]))
    b = measured_connection(q)
    db = np.array([derivative(measured_connection, q, e) for e in AXIS])
    for i, j in combinations(range(4), 2):
        curvature = db[i, j]-db[j, i]+b[i] @ b[j]-b[j] @ b[i]
        close(curvature, m @ ROT @ inv if (i, j) == (1, 2) else 0.)


def christoffel(one_form):
    # C^a_bc with flat representative h=ETA.
    first = np.einsum("ab,c->abc", AXIS, one_form)
    return first+first.swapaxes(1, 2)-np.einsum("bc,a->abc", ETA, ETA @ one_form)


def curvature(c, dc):
    # dc[i,a,b,c] differentiates the connection along coordinate i.
    part = dc.transpose(1, 3, 0, 2) + np.einsum("ace,edb->abcd", c, c)
    return part-part.swapaxes(2, 3)


def metric_test(q):
    # Complex steps inside the inversion. A fourth-order centred stencil
    # differentiates the resulting real one-form, with no nested complex steps.
    def recovered(r):
        return christoffel(infer(*records(r, INPUTS[0], 5)))
    step = 1.e-3
    dc = np.array([(recovered(q-2*step*e)-8*recovered(q-step*e)
                    +8*recovered(q+step*e)-recovered(q+2*step*e))/(12*step)
                   for e in AXIS])
    riemann = curvature(recovered(q), dc)
    direct = lambda r: christoffel(beta(r))
    exact_dc = np.array([derivative(direct, q, e) for e in AXIS])
    close(riemann, curvature(direct(q), exact_dc), 1.e-8)
    ricci = np.einsum("abad->bd", riemann)
    scalar = np.exp(-2*sigma(q))*np.sum(ETA*ricci)
    box_sigma = .2*np.sin(q[1])+.3
    target = -6*np.exp(-2*sigma(q))*(box_sigma+beta(q) @ ETA @ beta(q))
    close(scalar, target, 1.e-8)


def mixed_test(q, u):
    # Separate orders using only two amplitudes of the same mixed force.
    first = records(q, u, "mixed")
    second = records(q, 2*u, "mixed")
    fifth = tuple((128*v-w)/96 for v, w in zip(first, second))
    seventh = tuple((w-32*v)/96 for v, w in zip(first, second))
    for actual, expected in ((fifth, records(q, u, "changing5")),
                             (seventh, records(q, u, 7))):
        for a, b in zip(actual, expected):
            close(a, b, 1.e-9*(1+np.max(abs(b))))
    b5, b7 = infer(*fifth), infer(*seventh)
    close(b7, beta(q))
    close(b5-b7, [0., -.3, .2, 0.])
    # Disjoint interval test in the x component for declared absolute errors.
    def interval(order):
        j, l = order
        i = np.argmax(abs(j))
        ratio = l[1, i]/j[i]
        error = 1.e-7
        assert abs(j[i]) > error
        radius = error*(1+abs(ratio))/(abs(j[i])-error)
        return ratio-radius, ratio+radius
    assert interval(fifth)[1] < interval(seventh)[0]


if __name__ == "__main__":
    for q in POINTS:
        gauge_test(q)
        metric_test(q)
        for u in INPUTS:
            j, l = records(q, u, 3)
            close(j, 0.)
            close(l, 0.)
            for kind in (5, "trig"):
                close(infer(*records(q, u, kind)), beta(q))
            mixed_test(q, u)
    print("3 events, 3 base inputs per event, two internal components.")
    print("Gain derivatives and all internal curvature pairs passed at 1e-10.")
    print("Cubic: both sides vanish at 1e-10. Scale unconstrained.")
    print("Quintic and trigonometric force: recovered d sigma within 1e-10.")
    print("Mixed-index spacetime curvature and scalar passed at 1e-8.")
    print("Variable quintic minus fixed seventh: (0, -0.3, 0.2, 0).")
    print("The x intervals are disjoint at absolute input errors 1e-7.")
    print("All amplitude checks passed.")
