"""R482. Partial exchanges, absent bypasses, and a hidden orientation."""
from itertools import product
from fractions import Fraction as F
import numpy as np

signs = (-1, 1)


def adj(a):
    return a.conj().T


def operators(D):
    d = D**3
    I = np.eye(d)
    def swap(i, j):
        return I.reshape((D,)*3+(d,)).swapaxes(i, j).reshape(d, d)
    S, P, Q = swap(0, 1), swap(1, 2), swap(0, 2)
    R = S @ P
    H, L = (R+R.T)/2, (R-R.T)/(2j)
    return I, S, P, Q, H, L


def channel(mats):
    a, b, c = mats
    x, y, z = adj(a)@b, adj(b)@c, adj(c)@a
    k, t = np.trace(x@z@y), np.trace(x)*np.trace(y)*np.trace(z)
    return np.kron(np.kron(a, b), c), k, t


def setting(ops, V, alpha, beta):
    # s,t are the two parity outcomes. u,v are the visible angle signs.
    I, S, P, Q, H, L = ops
    d = len(I)
    proj = {e:(I+e*P)/2 for e in signs}
    avg = 0.
    for u, v in product(signs, repeat=2):
        A = np.cos(alpha)*I + 1j*u*np.sin(alpha)*S
        B = np.cos(beta)*I - 1j*v*np.sin(beta)*S
        expected = (np.cos(alpha)**2*P + np.sin(alpha)**2*Q
                    - u*np.sin(2*alpha)*L)
        assert np.max(abs(A @ P @ adj(A)-expected)) < 2.e-14
        U = B @ V @ A
        table = {(s,t):np.linalg.norm(proj[t] @ U @ proj[s])**2/d
                 for s,t in product(signs, repeat=2)}
        assert abs(sum(table.values())-1) < 1.e-12
        avg += sum(u*v*s*t*p for (s,t),p in table.items())/4
    return avg


def random_checks():
    rng = np.random.default_rng(48223)
    n = 0
    for D in range(2, 6):
        d = D**3
        ops = operators(D)
        I, _, _, _, H, L = ops
        for repetition in range(8):
            A = [np.linalg.qr(rng.normal(size=(D,D))+1j*rng.normal(size=(D,D)))[0]
                 for _ in range(3)]
            V, k, t = channel(A)
            a, b = rng.uniform(-np.pi, np.pi, size=2)
            if repetition == 0:
                a = b = np.pi/4
            g = np.sin(2*a)*np.sin(2*b)
            l = np.vdot(L, V @ L @ adj(V)).real/d
            h = np.vdot(H, V @ H @ adj(V)).real/d
            assert abs(d*(h-l)-k.real) < 2.e-11
            assert abs(d*(h+l)-t.real) < 2.e-11
            assert abs(setting(ops, I, a, b)-g*(1-1/D**2)/2) < 2.e-12
            for e, f in product(signs, repeat=2):
                raw = setting(ops, V, e*a, f*b)
                assert abs(raw-e*f*g*l) < 2.e-12
                n += 1
    print('Direct sign-weighted projector experiments', n, 'D=2..5')
    print('Identity calibration settings', n//4)


def witness(D, s):
    # Unit quaternions with the Gram data given in Phase.md
    b, c = -3*np.sqrt(10)/16, -np.sqrt(10)/16
    h = s/2
    v = np.sqrt(1-b*b)
    w = (h-b*c)/v
    def qubit(a, z, x):
        return np.array([[a-1j*z, -1j*x], [-1j*x, a+1j*z]])
    A = np.eye(D, dtype=complex)
    B, C = A.copy(), A.copy()
    B[:2,:2] = qubit(b, v, 0.)
    C[:2,:2] = qubit(c, w, np.sqrt(1-c*c-w*w))
    u = (3+1j)/np.sqrt(10)
    for j in range(2, D):
        B[j,j] = u if j == D-1 and D % 2 else (-1.)**j
        C[j,j] = 1j*B[j,j]
    for a in (A, B, C):
        assert np.max(abs(a @ adj(a)-A)) < 2.e-14
    return channel((A, B, C))


def direct_tables():
    for D in range(2, 8):
        E = operators(D)
        def table(s):
            V, k, t = witness(D, s)
            r = np.array([[np.vdot(y, V @ x @ adj(V)).real for y in E] for x in E])
            return r, k, t
        p, k, t = table(1)
        q, j, u = table(-1)
        assert abs(k-j+15/16) < 2.e-12 and abs(t-u-15/16) < 2.e-12
        r = np.zeros((6,6))
        r[-1,-1] = 15/16
        assert np.max(abs(p-q-r)) < 2.e-12
    print('Fixed obstruction D=2..7, only the L,L table entry differs by 15/16')


def exact():
    # b = b0 sqrt(10), c = c0 sqrt(10), u = (3+i)/sqrt(10)
    b0, c0 = F(-3,16), F(-1,16)
    bc = 10*b0*c0
    assert 2*(3*c0-b0) == 0 and 2*(c0-3*b0)-1 == 0
    assert 1-10*(b0*b0+c0*c0)-F(1,4)-bc == F(31,128)
    assert 16*bc*F(1,2) == F(15,16)
    # Two equally frequent records, each predictive of a different parity.
    classes = [(F(1,2),F(1,2)),(F(1,2),F(-1,2))]
    eta = sum(w*r*r for w,r in classes)
    assert eta == F(1,4) and sum(w*r for w,r in classes) == 0
    first = second = 0
    for w,r in classes:
        for a,b in product(signs, repeat=2):
            p = w*(1+a*b*r)/4
            first += p*a*b*r/eta
            second += p*(r/eta)**2
    assert first == 1 and second == 1/eta
    print('Unconditional sign product mean 0, retained eta', eta,
          'unbiased factor', first, 'second moment factor', second)


if __name__ == '__main__':
    exact()
    direct_tables()
    random_checks()
