"""Exact rational certificate for Phase.md. NumPy checks the clock circuit separately."""
from fractions import Fraction as F
from itertools import combinations

candidates = (2, 3, 4)
times = (0, 5, 6, 8, 12, 13, 14)


def trig(n):
    # c = cos(k theta), s = sin(k theta)/sin(theta), x = cos(theta).
    x = 1-F(2, n*n) if n else F(1)  # n=0 denotes infinity
    c, s = [F(1), x], [F(0), F(1)]
    for k in range(2, 15):
        c.append(2*x*c[-1]-c[-2])
        s.append(2*x*s[-1]-s[-2])
    return c, s, 1-x*x


data = {n: trig(n) for n in candidates}


def col(k):
    row = []
    for i, j in combinations(candidates, 2):
        for slot in (0, 1):
            row.append(data[i][slot][k]*data[j][slot][k])
    return tuple(row)


def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))


def solve():
    a = [list(r)+[F(i == 0)] for i, r in
         enumerate(zip(*[(F(1),)+col(k) for k in times]))]
    for i in range(7):
        j = next(j for j in range(i, 7) if a[j][i])
        a[i], a[j] = a[j], a[i]
        a[i] = [x/a[i][i] for x in a[i]]
        for j in range(7):
            if j != i:
                a[j] = [x-a[j][i]*y for x, y in zip(a[j], a[i])]
    return tuple(r[-1] for r in a)


w = solve()


def back(n):
    c, s, z = data[n]
    a = dot(w, [c[t]**2 for t in times])
    b = dot(w, [z*s[t]**2 for t in times])
    q = b/(z*s[2]**2)
    assert 0 < q < 1 and 0 < a < 1 and a+b == 1
    return a, b, q


params = {n: back(n) for n in candidates}


def radii():
    assert sum(w) == 1 and min(w) > 0
    assert all(dot(w, r) == 0 for r in zip(*(col(k) for k in times)))
    print('times', times)
    print('weights', ' '.join('%.9f' % float(v) for v in w))
    for n in candidates:
        print('n=%d cosine_mass=%.9f sine_mass=%.9f back_mass=%.9f' %
              (n, *map(float, params[n])))
    r = (-46, -10, 32, 4, 30, 11)
    v = (-292, -93, 169, 181, 249, 113)
    c = data[4][0]
    a = min(dot(r, col(k)) for k in range(14))
    b = min(dot(v, col(k))-492*(c[k]**2-c[1]**2) for k in range(15))
    assert a > 8 and b > 9
    print('dual minima %.8f %.8f, PASS minimal radius sum 16' % (float(a),float(b)))


def probabilities(n):
    c, s, z = trig(n)
    out = []
    for j in candidates:
        d, u, y = data[j]
        a, b, q = params[j]
        cc = dot(w, [c[k]*d[k] for k in times])
        ss = dot(w, [s[k]*u[k] for k in times])
        amp = cc*(1-q+q*c[2]*d[2])/a + z*y*ss*q*s[2]*u[2]/b
        out.append(amp**2)
    return out


def outsiders():
    print('true_n P2 P3 P4 P_unresolved three_matching')
    worst = (F(0), 0)
    for n in [*range(1, 1600), 0]:
        p = probabilities(n)
        risk = sum(y**3 for y in p)
        if n in candidates:
            assert p == [int(j == n) for j in candidates]
        elif n:
            worst = max(worst, (risk, n))
        else:
            assert risk < F(134,1000)**2
        if n in (1,2,3,4,5,6,7,8,10,20,50,100,0):
            print(n or 'infty', ' '.join('%.8f' % float(x) for x in p+[1-sum(p),risk]))
    assert worst[0] < F(37,1000)
    # n >= 1600 implies theta <= 2/sqrt(n^2-1) <= 1/750.
    assert 4*750**2 <= 1600**2-1
    assert (F(134,1000)+F(48,750))**2 < F(4,100)
    print('max for outsiders through 1599 = %.9f at n=%d' % (float(worst[0]),worst[1]))
    print('PASS three matches below 4% for every other positive integer')


def circuit():
    # Floating-point check of 16 clock slots and two-dimensional source.
    import numpy as np
    f = [(0,float(w[0]))]+[(d*k,float(v)/2) for k,v in zip(times[1:],w[1:]) for d in (1,-1)]
    h = [float(params[n][2]) for n in candidates]
    g = [[(0,1-q),(2,q/2),(-2,q/2)] for q in h]

    def frame(r, n):
        ang = np.array([k for k,p in r])*2*np.arcsin(1/n)
        return np.sqrt([p for k,p in r])[:,None]*np.stack([np.cos(ang),np.sin(ang)],axis=1)

    source = np.hstack([frame(f,n) for n in candidates])
    target = np.zeros((9,6))
    for j, n in enumerate(candidates):
        target[3*j:3*j+3,2*j:2*j+2] = frame(g[j],n)
    norm = np.linalg.norm(source, axis=0)
    Q = np.linalg.qr(source, mode='complete')[0]
    decoder = np.vstack([(target/norm)@(source/norm).T,Q[:,6:].T])
    np.testing.assert_allclose(decoder.T@decoder, np.eye(13), atol=1e-12)
    np.testing.assert_allclose(decoder@source, np.vstack([target,np.zeros((7,6))]), atol=1e-12)
    for n in (1,2,3,4,5,6,7,20,103):
        a = 1/n
        b = np.sqrt(1-a*a)
        A = np.diag([1.,-1.])
        B = 2*np.outer([a,-b],[a,-b])-np.eye(2)

        def apply(r, vec, backwards=False, full=False):
            t = np.array([k for k,p in r])
            gates = []
            for k in range(1,max(abs(t))+1):
                if k > 1:
                    gates.append((abs(t)>=k,A))
                elif full:
                    gates.append((t>0,A))
                gates.append((abs(t)>=k,-B))
            gates.append((t<0,A))
            assert len(gates) == (4+int(full) if backwards else 28)
            for mask, op in (reversed(gates) if backwards else gates):
                vec[mask] = vec[mask]@op.T
            return vec

        first = np.array([[np.sqrt(p),0] for k,p in f])
        x = decoder@apply(f,first)
        for j,p in enumerate(probabilities(n)):
            y = apply(g[j],x[3*j:3*j+3].copy(),True,True)
            read = np.sqrt([v for k,v in g[j]])@y
            assert abs(read[1]) < 2e-12 and abs(read[0]**2-float(p)) < 2e-12
            if n in candidates:
                y = apply(g[j],x[3*j:3*j+3].copy(),True)
                read = np.sqrt([v for k,v in g[j]])@y
                assert abs(read[1]) < 2e-12 and abs(read[0]-int(n==j+2)) < 2e-12
    print('PASS independent controlled reflections and recovered source on accepted outputs')


if __name__ == '__main__':
    radii()
    outsiders()
    circuit()
