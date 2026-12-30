"""R419. One signed bias, finite derivatives, exact rational checks.

Python 3.11, standard library only. Complex harmonic coefficients are pairs
of rational numbers. No fit tolerance or numerical spectral solver is used.
"""
from fractions import Fraction as F
from math import comb
from random import Random


def mul(u, v):
    x, y = u
    a, b = v
    return x*a-y*b, x*b+y*a


def scale(c, u):
    return c*u[0], c*u[1]


def div(u, v):
    x, y = v
    return scale(F(1)/(x*x+y*y), mul(u, (x, -y)))


T = tuple(map(F, (0, 1, -1, 2, -2))) + (F(1, 2), F(-1, 2))
CS = tuple(((1-t*t)/(1+t*t), 2*t/(1+t*t)) for t in T)


def interpolation_weights(h):
    # Interpolate the cleared numerator at i. This extracts the -h mode.
    nodes = T[:2*h+1]
    out = []
    for x in nodes:
        u = (((1+x*x)/4)**h, F(0))
        for y in nodes:
            if x != y:
                u = mul(u, (-y/(x-y), 1/(x-y)))
        out.append(u)
    return out


WEIGHTS = {h: interpolation_weights(h) for h in range(1, 4)}


def high(values, h):
    return tuple(sum(w[k]*v for w, v in zip(WEIGHTS[h], values))
                 for k in range(2))


def wave(u):
    return [2*(u[0]*c+u[1]*s) for c, s in CS]


def loss(b, r):
    # L_r = (-1)^(r/2) times the measured derivative at zero.
    return sum((-1)**j*comb(r, j)*b[j]*b[r-j] for j in range(r+1))


def synthetic(energies, weights, g, order):
    # Independent generation. Multiply by H+gP in the weighted spectral
    # basis where H is diagonal and the probe is the constant function.
    assert sum(weights) == 1 and min(weights) >= 0
    v = [F(1)]*len(weights)
    b = []
    for _ in range(order+1):
        m = sum(x*w for x, w in zip(v, weights))
        b.append(m)
        v = [e*x+g*m for e, x in zip(energies, v)]
    return {r: loss(b, r) for r in range(2, order+1, 2)}


def biased(a, g):
    # Decoder uses the series a / (1 - g z a).
    b = [a[0]]
    for r in range(1, len(a)):
        b.append(a[r]+g*sum(a[j]*b[r-1-j] for j in range(r)))
    return b


def coefficient(k):
    y = k-1
    return -F(y**6+24*y**5+235*y**4+1140*y**3+2644*y**2+2436*y,
              45*(y+4))


def decode(data, g):
    # Gauge on one circle: the constant part of the mean is zero.
    order = max(data[0])
    assert order >= 8 and order % 2 == 0 and g != 0
    var = [v[2]/2 for v in data]
    mu = div(high([v[4]/2 for v in data], 3), scale(4*g, high(var, 2)))
    means = wave(mu)
    guesses = [[F(1), m, p+m*m]+[F(0)]*(order-2)
               for m, p in zip(means, var)]

    def residual(r):
        return [(v[r]-loss(biased(a[:r+1], g), r))/2
                for a, v in zip(guesses, data)]

    for k in range(3, order-4, 2):
        A = k+1
        r1 = residual(k+1)
        first = div(high(r1, 2), scale(-A, mu))
        for a, f, b in zip(guesses, wave(first), r1):
            a[k] = f
            a[k+1] = b+(A*a[1]+(A-2)*g)*f
        assert not any(residual(k+1))
        trial = div(high(residual(k+3), 2), scale(-(A+2), mu))
        for a, f in zip(guesses, wave(trial)):
            a[k+2] = f
        assert high(residual(k+3), 2) == (0, 0)
        c, im = div(high(residual(k+5), 3),
                    scale(coefficient(k)*g*g, mul(mu, mul(mu, mu))))
        assert im == 0
        for a in guesses:
            a[k] += c
            a[k+1] += (A*a[1]+(A-2)*g)*c
            a[k+2] = F(0)
    return [a[:order-3] for a in guesses]


def raw(energies, weights, through):
    return [sum(w*e**j for e,w in zip(energies,weights))
            for j in range(through+1)]


def tomography():
    # Positive matrix masses W_i=(I+x_i X+y_i Y+z_i Z)/r.
    # Opposite components on two atoms guarantee normalization. Vary
    # the visible size, sign of the bias, azimuth and Fourier direction.
    examples = 0
    for r in range(2, 9):
        for g in (F(-3, 2), F(1), F(2, 3)):
            energies = [F(i*i+i+2) for i in range(r)]
            center = sum(energies)/r
            shifted = [e-center for e in energies]
            for z, direction in ((F(1, 3), F(1, 4)), (F(1, 3), F(-1, 5)),
                                 (F(0), F(1, 2)), (F(1), F(0))):
                data, goal = [], []
                for co, si in CS:
                    p = [F(1, r)]*r
                    p[0] += (co*z+si*direction)/r
                    p[-1] -= (co*z+si*direction)/r
                    data.append(synthetic(energies, p, g, 2*r+4))
                    goal.append(raw(shifted, p, 2*r))
                assert decode(data, g) == goal
                examples += 1
    print(examples, "circles | all seven rays | raw moments through order 2r recovered")


def lerp(a, b, p):
    return [x*(1-p)+y*p for x, y in zip(a,b)]


def weights_for_delta(nodes, delta):
    # Integrate Lagrange cardinal polynomials against the moment changes.
    out = []
    for x in nodes:
        v = [F(1)]
        for y in nodes:
            if x == y:
                continue
            w = [F(0)]*(len(v)+1)
            for i, val in enumerate(v):
                w[i] -= y*val/(x-y)
                w[i+1] += val/(x-y)
            v = w
        out.append(sum(z*t for z,t in zip(v,delta)))
    return out


def sharp():
    # Diagonal two-dimensional matrix masses, without a visible-size cap.
    # The target moment first changes at k, the biased loss at k+5.
    for k in (3, 5, 7, 9, 11):
        A, d, g = k+1, k+4, F(3, 2)
        h = F(2*A,A+2)+F(5*A*(A+1),6)
        c = F(1, 2**24)
        nodes = [F(i-d//2) for i in range(d)]
        old, new = [], []
        for sign in (1,-1):
            p = [(1+sign*e/d)/d for e in nodes]
            a = raw(nodes,p,k+3)
            z = [F(0)]*k+[c, c*(A*a[1]+(A-2)*g),
                            c*(F(A*(A+1),2)*a[2]+(h-2*(A+1))*g*a[1]), F(0)]
            trial = [x+y for x,y in zip(a,z)]
            z[-1] = (loss(biased(a,g),k+3)-loss(biased(trial,g),k+3))/2
            dp = weights_for_delta(nodes,z)
            q = [x+y for x,y in zip(p,dp)]
            assert min(p+q)>0 and sum(q)==1
            assert raw(nodes,dp,k+3)==z
            old.append(p)
            new.append(q)
        diff = []
        for co, si in CS:
            p = lerp(*old,(1-co)/2)
            q = lerp(*new,(1-co)/2)
            x,y = (synthetic(nodes,v,g,k+5) for v in (p,q))
            assert all(x[j]==y[j] for j in range(2,k+4,2))
            diff.append((y[k+5]-x[k+5])/2)
        mu = high([raw(nodes,lerp(*old,(1-co)/2),1)[1] for co,si in CS],1)
        assert high(diff,3)==scale(c*g*g*coefficient(k),mul(mu,mul(mu,mu)))
        assert any(diff)
        print("k=%2d | positive masses on %2d energies | first biased difference order %2d"
              % (k,d,k+5))


def formal_checks():
    # Arbitrary affine raw moments evaluated at a scalar variable x.
    # Interpolation by finite differences verifies the leading term of
    # the complete derivative, including both low-order overlap cases.
    rng = Random(419)
    count = 0
    for k in range(3,22,2):
        A = k+1
        h = F(2*A,A+2)+F(5*A*(A+1),6)
        for _ in range(5):
            g, c = F(rng.randrange(1,9)), F(rng.randrange(1,8))
            raw_pairs = [(F(1),F(0))]+[(F(rng.randint(-8,8)),F(rng.choice((-4,-1,1,3))))
                                         for j in range(k+5)]
            change = [(F(0),F(0))]*k + [(c,F(0))]
            change.append((c*(A*raw_pairs[1][0]+(A-2)*g),c*A*raw_pairs[1][1]))
            change.append((F(9), c*(F(A*(A+1),2)*raw_pairs[2][1]+
                                     (h-2*(A+1))*g*raw_pairs[1][1])))
            change.extend([(F(3),F(-2)),(F(6),F(3)),(F(1),F(10))])
            terms = []
            for x in range(5):
                a = [u+v*x for u,v in raw_pairs]
                a2 = [val+u+v*x for val,(u,v) in zip(a,change)]
                b,b2 = biased(a,g),biased(a2,g)
                assert loss(b,k+1)==loss(b2,k+1)
                terms.append((loss(b2,k+5)-loss(b,k+5))/2)
            for _ in range(3):
                terms = [v-u for u,v in zip(terms,terms[1:])]
            expected = 6*c*g*g*coefficient(k)*raw_pairs[1][1]**3
            assert terms == [expected,expected]
            count += 1
    print(count, "affine coefficient tests | k=3,5,...,21 | cubic identity checked")


def scalar_obstruction():
    # H=[[0,1],[1,c]], g=2. Bound to one copy per probe coordinate.
    sequences = []
    for c in (1,3):
        x,y = 1,0
        b = []
        for j in range(21):
            b.append(x)
            x,y = 2*x+y,x+c*y
        sequences.append([loss(b,j) for j in range(2,21,2)])
    assert sequences[0]==sequences[1]
    print("scalar compression | different third moments 1 and 3 | equal biased losses through 20")


if __name__ == "__main__":
    tomography()
    sharp()
    formal_checks()
    scalar_obstruction()
    print("all comparisons exact")
