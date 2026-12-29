"""R402. Tracial unread-measurement tests on finite synthetic systems."""
from math import pi, sqrt
import numpy as np
from scipy.linalg import block_diag
from route import X, Y, Z, I, Evolution, tensor, dot, near, norm, T


def read(evo, x, b, s, t, explicit=False):
    earlier, later = evo.move(b, -s), evo.move(b, t)
    raw = dot(earlier, later)
    mid = dot((earlier+x@earlier@x)/2, later)
    if explicit:
        # Positive elapsed time only, starting from I/d. Keep all outcome histories.
        total = ans = 0.
        eye = np.eye(len(b))
        for i in (-1, 1):
            for j in (-1, 1):
                first = (eye+i*b)/(2*len(b))
                after = evo.move(first, -s)
                pj = (eye+j*x)/2
                out = evo.move(pj@after@pj, -t)
                for k in (-1, 1):
                    w = np.trace((eye+k*b)@out).real/2
                    assert w > -1e-10
                    total += w
                    ans += i*k*w
        near(total, 1.)
        near(ans, mid)
    return raw-mid


def exercise(evo, x, b, end, sign, explicit):
    d = evo.move(b, end)
    v = 1j*x@d
    error = norm(b-sign*evo.move(b, 2*end))
    mid = sign*read(evo, x, b, end, end)
    h = sqrt(min(1., max(0., 1-mid+error)))
    delta, err = [], []
    for t in np.arange(72)*2*end/72:
        a = t-end
        u = dot(b, evo.move(b, a))
        m = sign*read(evo, x, b, 2*end-t, t, explicit)
        bt = evo.move(b, t)
        odd = (bt-x@bt@x)/2
        q = dot(odd, odd)
        assert abs(q-m) <= error+1e-10
        # Exact and noisy bounds on the same joint Gram kernel.
        k = dot(v, evo.move(v, a))
        r = abs(dot(x, evo.move(x, a))-u*k)
        assert m+error-u*u+2*abs(u)*h >= -1.e-10
        assert r <= h+sqrt(max(0., m+error-u*u+2*abs(u)*h))+1.e-7
        if explicit:
            near(m, q)
            near(m-u*u, norm(odd-u*d)**2)
        delta.append(m-u*u)
        err.append(r)
    assert norm(np.diag(err)) <= h+sqrt(max(0., np.mean(delta)+error+2*h))+1.e-7
    return np.mean(delta), max(err)


def models():
    # A Clifford orbit of dimension four. Alice flips the direction B(T)
    # even though its first derivative already sees the control.
    p = [tensor(X, I), tensor(Y, I), tensor(Z, X), tensor(Z, Y)]
    b = (p[0]+p[2])/sqrt(2)
    evo = Evolution((tensor(Z, I)+3*tensor(I, Z))/2)
    d = evo.move(b, T)
    x = 1j*tensor(Z, Z)@d
    near(x@x, np.eye(4))
    near(x@b, b@x)
    assert len(evo.measure(b)) == 4
    assert abs(dot(b, 1j*(evo.h@d-d@evo.h))) > .9
    delta, err = exercise(evo, x, b, T, -1, True)
    near(delta, 0.)
    near(err, 0.)
    print("Perfect echo without frequency economy: d=1, N=4, residual zero.")
    # A sector label changes the clock, while retaining the full midpoint flip.
    b0, x0 = tensor(I, Z, I), tensor(X, I, I)
    h0 = tensor(Z, Y, I)/2
    bad = Evolution(block_diag(h0, 5*h0+tensor(I, I, Z)))
    b = block_diag(b0, b0)
    x = block_diag(x0, tensor(X, I, X))
    delta, err = exercise(bad, x, b, T, -1, True)
    near(delta, .25)
    s, t = 1.5*T, .5*T
    w = read(bad, x, b, s, t, True)
    fit = dot(b, bad.move(b, s+T))*dot(b, bad.move(b, t-T))
    near(w, -.5)
    near(fit, 0.)
    for end in [1.3, T, 2.7]:
        # Here the actual full midpoint is T, independent of the chosen test times.
        p = (tensor(X, I)+tensor(Z, X))/sqrt(2)
        signx = 1j*tensor(Z, Z)@evo.move(p, T)
        for dt in [.2, 1., 3.]:
            near(read(evo, signx, p, end, dt, True),
                 dot(p, evo.move(p, end+T))*dot(p, evo.move(p, dt-T)))
    one = np.exp(-512/96)
    assert 2*one < .01
    print(f"2048-preparation design: contrast {w-fit:.4f}, false rejection <= {2*one:.7f}, miss <= {one:.7f}.")
    assert err > .35
    print(f"Two-sector model: averaged excess {delta:.6f}, maximum grid clock error {err:.6f}.")
    rng = np.random.default_rng(4028)
    for scale in [1.e-4, .01, .3, 1.]:
        for _ in range(5):
            a = rng.standard_normal((16, 16))+1j*rng.standard_normal((16, 16))
            perturbed = Evolution(bad.h+scale*(a+a.conj().T)/8)
            exercise(perturbed, x, b, T, -1, False)
    print("154 full history settings and 1440 noisy inequalities passed.")


def seven():
    for step in [2*pi/7, pi/7]:
        z = np.arange(7)*step
        times = z[:, None]-z[None, :]
        b = (1+np.cos(times))/2
        x = sum(v*np.cos(k*times) for k, v in enumerate([.35, .4625, .125, .0375, .025]))
        assert np.linalg.eigvalsh(b)[0] > -1e-10
        assert np.linalg.eigvalsh(x)[0] > -1e-10
        assert (abs(x) <= b+1.e-10).all()
        val = np.linalg.eigvalsh(x/b)[0]
        if step == 2*pi/7:
            near(val, -.175)
        assert val < 0
        print(f"Phase step {step/pi:.6f} pi, ratio matrix least eigenvalue {val:.8f}.")


if __name__ == "__main__":
    models()
    seven()
