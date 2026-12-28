"""Recover a Hamiltonian by measuring a known part of the energy and output states.
One fixed time, only reference inputs. Synthetic finite-dimensional tests.
"""
from math import pi, sqrt
import numpy as np

assert __debug__
rng = np.random.default_rng(220323)


def op(a):
    return np.linalg.norm(a, 2)


def lo(a):
    return np.linalg.svd(a, compute_uv=False)[-1]


def random_hermitian(d):
    a = rng.normal(size=(d, d)) + 1j*rng.normal(size=(d, d))
    return (a + a.conj().T)/(2*sqrt(d))


def gate(h, time):
    e, w = np.linalg.eigh(h)
    return (w*np.exp(-1j*e*time)) @ w.conj().T


def model(f, h, g, time):
    d = len(f)
    c = g*np.eye(d)
    z = np.zeros((d,d))
    m = np.block([[f,c],[c,z]])
    k = np.block([[f,c],[c,h]])
    return m, gate(k, time)


def preparation_and_basis(d):
    rays, obs = [], []
    for j, a in enumerate(np.eye(d)):
        rays.append(a)
        obs.append(np.outer(a,a))
        for b in np.eye(d)[j+1:]:
            for x in (1,1j):
                rays.append((a+x*b)/sqrt(2))
                v = x*np.outer(b,a)
                obs.append((v+v.conj().T)/sqrt(2))
    obs = np.asarray(obs)
    assert len(obs) == d*d == len(rays)
    assert op(np.einsum('aij,bji->ab', obs, obs) - np.eye(d*d)) < 1e-13
    return rays, obs


def tomography(f, h, g, t, *, noise=True):
    # The simulator generates measurements. Fit uses only known f and measured data.
    d = len(f)
    m, u = model(f, h, g, t)
    b = u[d:, :d]
    rays, obs = preparation_and_basis(d)
    rows, target, span = [], [], []
    for a in rays:
        w = u[:, :d] @ a
        y = np.outer(w[d:], w[d:].conj())
        z = np.vdot(w, m @ w).real
        rows.append(np.einsum('aij,ji->a', obs, y).real)
        target.append(np.vdot(a, f @ a).real-z)
        span.append(np.einsum('aij,ji->a', obs, np.outer(a, a.conj())).real)
    L, r = np.array(rows), np.array(target)
    assert lo(L) + 2e-12 >= lo(span)*lo(b)**2
    assert lo(L) > 1e-8
    fit = np.linalg.solve(L, r)
    restored = np.einsum('a,aij->ij', fit, obs)
    assert np.linalg.norm(h-restored) < 1e-8
    if noise:
        # Bounded deterministic uncertainty model, not shot statistics.
        eta = 1e-8
        Ln = L + rng.uniform(-eta, eta, L.shape)
        rn = r + rng.uniform(-eta, eta, r.shape)
        eL, er = d*d*eta, d*eta
        assert lo(Ln) > eL
        hn = np.linalg.solve(Ln,rn)
        radius = (er + eL*np.linalg.norm(hn) + np.linalg.norm(Ln@hn-rn))/(lo(Ln)-eL)
        assert np.linalg.norm(np.einsum('a,aij->ij', hn, obs)-h) <= radius + 1e-11
    return restored, lo(b)**2, lo(L)


def recover():
    print('R322 active plane   m  model   min_transfer   min_design    energy_shift')
    for m in (2,3,4,8):
        n = 2*m*m - 1
        t = 2*pi*n/3
        g = pi/(2*t)
        f = np.diag([-1.,2.])
        v = 3*sqrt(n+1)/n
        for label, h, delta in [('A',f,2/n), ('B',f + [[0.,v],[v,0.]],-1/n)]:
            restored, p, s = tomography(f,h,g,t)
            shift = np.linalg.eigvalsh(restored)[0] + 1 + 2/n
            assert abs(shift-delta) < 2e-10
            print(f'{m:21d}    {label}     {p:12.8f}   {s:10.8f}   {shift:+.8f}')
    count = 0
    for d in (1,2,3,4,5,6):
        for rep in range(8):
            f, h = random_hermitian(d), random_hermitian(d)
            t = rng.uniform(0.25,1.75)
            g = rng.uniform(0.3,2.1)*(-1)**rep
            tomography(f,h,g,t)
            # Half-integer large drives. The proof uses the full propagator.
            g = (rep+30.5)*pi/t
            a, c = (f+h)/2, (f-h)/2
            _, u = model(f,h,g,t)
            ux = gate(g*np.array([[0,1],[1,0]]),t)
            u0 = np.kron(ux, gate(a,t))
            bound = (2*op(c)+t*(op(a@c-c@a)+op(c)**2))/(2*abs(g))
            assert op(u-u0) <= bound+1e-11
            assert lo(u[d:,:d]) >= 1-bound-1e-11
            count += 1
    print(f'{count} complex-Hermitian recoveries and {count+8} noise radii passed.')
    print(f'{count} strong-drive estimates passed.')


def hidden_signs():
    print('Opposite shifts   k    population     trace_distance')
    f = np.array([[0.4, 0.2j],[-0.2j,-0.7]])
    t = 1.3
    g = 2.1
    for k in (1,2,4,8,16):
        delta = k*pi/t
        w = np.hypot(g,delta)
        p = (g*np.sin(t*w)/w)**2
        assert 0 < p <= g**6*t**2/(4*delta**4)
        states = []
        for sign in (-1,1):
            h = f + 2*sign*delta*np.eye(2)
            _, u = model(f,h,g,t)
            a = np.array([1,1j])/sqrt(2)
            v = u[:,:2] @ a
            rho = np.outer(v,v.conj())
            assert abs(np.trace(rho[2:,2:]).real-p) < 1.e-12
            assert abs(2*np.trace(rho[:2,2:]).real + 2*sign*delta*p/g) < 1e-11
            states.append(rho)
        diff = states[0]-states[1]
        assert op(diff[:2,:2])+op(diff[2:,2:]) < 1e-11
        dist = np.abs(np.linalg.eigvalsh(diff)).sum()/2
        assert abs(dist-2*delta*p/abs(g)) < 1e-11
        print(f'{k:19d}  {p:13.9f}  {dist:16.9f}')
    # One prescribed g can be completely blind, even with arbitrary inputs.
    delta = sqrt((2*pi/t)**2-g*g)
    gates = [model(f,f+2*sign*delta*np.eye(2),g,t)[1] for sign in (-1,1)]
    assert max(op(u[2:,:2]) for u in gates) < 1e-12
    assert op(gates[0] - np.exp(2j*delta*t)*gates[1]) < 1e-11
    print('Exact revival example and all sign tests passed.')


if __name__ == '__main__':
    recover()
    hidden_signs()
