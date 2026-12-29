"""R402. Exact toggles and early or late visits. Synthetic finite matrices."""
from math import pi, sqrt
from fractions import Fraction
import numpy as np
from scipy.linalg import eigh


def near(x, y):
    np.testing.assert_allclose(x, y, atol=1.e-10, rtol=0)


def run(j):
    s = np.linspace(0, 2*pi, 32*(j+1), endpoint=False)
    b = sqrt((2*j+1)/8)
    z = sqrt(j*j-b*b)
    x = np.array([[0., 1, 0], [1., 0, 0], [0., 0, 0]])
    h = np.kron(2*np.kron(x, np.eye(3))+np.kron(np.eye(3), x), b*x[:2,:2])
    h += np.kron(np.eye(9), np.diag([z, -z]))
    e, v = eigh(h)
    eps = (2*j-1)/(8*j*(j+1))
    tests = [(0, 4, (-1)**(j+1), (1-eps)*np.sin(s/2)**2+eps*np.sin((2*j+1)*s/2)**2),
             (6, 6, (-1)**j, b*b/j**2*np.sin(j*s)**2)]
    ans = []
    for init, target, sign, pred in tests:
        u = np.einsum("il,tl,kl->tik", v, np.exp(-1j*s[:, None]*e),
                      v[2*init:2*init+2], optimize=True)
        near(u[len(s)//2], sign*np.eye(18)[:, 2*target:2*target+2])
        yes = u[:, [2, 3, 8, 9, 14, 15], :]
        q = yes.conj().transpose(0, 2, 1) @ yes
        near(q, pred[:, None, None]*np.eye(2))
        ans.append(q[:, 0, 0].real)
        if init == 0:
            joint = (abs(u[:, 8:10, :])**2).sum()/(2*len(s))
            near(joint, .25+z*z/8*(1/j**2+1/(j+1)**2))
    diff = ans[0]-ans[1]
    near(diff.mean(), .5-(2*j+1)/(16*j**2))
    win = diff[abs(s-pi) <= pi/3+1e-10]
    assert win.min() >= 21/64-1e-10
    print(f"j={j:2}  joint={joint:.7f}  contrast={diff.mean():.7f}  grid window min={win.min():.7f}")


def integers():
    eligible = 0
    for j in range(1, 101):
        values = []
        for k in range(1, j+1):
            a2 = Fraction(j*j+(j+1)**2, 2)-k*k
            b2 = Fraction((2*j+1)**2, 16)/a2
            delta2 = k*k-b2
            if delta2 < 0:
                continue
            eligible += 1
            assert (a2+delta2).denominator != 1
            assert a2.denominator == 2 and b2.denominator % 8 == 0
            assert a2*b2 == Fraction((2*j+1)**2, 16)
            if k == j:
                assert a2 == 4*b2 and b2 == Fraction(2*j+1, 8)
                assert all(x < delta2 for x in values)
            values.append(delta2)
    print(eligible, "frequency triples, optimum and two-spectator obstruction checked.")


if __name__ == "__main__":
    for j in (1, 2, 3, 4, 9, 19, 49):
        run(j)
    integers()
