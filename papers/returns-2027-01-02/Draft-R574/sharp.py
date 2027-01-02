"""Checks for Sharp.md. Standard library. Run with python sharp.py."""
from decimal import Decimal as D, getcontext
from fractions import Fraction as F
from itertools import product

getcontext().prec = 72


def quantum(z):
    u, v, w = F(1, 2), F(1, 4), -z / 2
    s = []
    for _ in range(5):
        s.append(u + v)
        u, v, w = v / 2, u / 2 + v / 4 - w / 2, z * (v - w) / 2
    return s


def det(s):
    a, b, c, d, e = s
    return a * (c*e - d*d) - b * (b*e - c*d) + c * (b*d - c*c)


def bins(s):
    return [a-b for a, b in zip([1]+s, s+[0])]


def coefficients(s):
    d = s[0]*s[2] - s[1]**2
    a = (s[0]*s[3] - s[1]*s[2]) / d
    b = (s[2]**2 - s[1]*s[3]) / d
    return a, b


def recurrence(z, calibrated):
    if calibrated:
        return ((1-28*z+16*z*z)/(4*(1-8*z)), (1+4*z-6*z*z)/(4*(1-8*z)))
    return ((1-19*z+10*z*z)/(4*(1-5*z)), (2+7*z-7*z*z)/(8*(1-5*z)))


def rational_check(z):
    s = quantum(z)
    A = [F(2)]
    for t in s[:4]:
        A.append(A[-1] - t)
    assert det(s) == -z*(1+z)**3/512
    assert det(A) == -z*(1+z)**2/256
    assert s[0]*s[2]-s[1]**2 == (1-5*z)*(1+z)/32
    assert A[0]*A[2]-A[1]**2 == (1-8*z)/16
    c4 = 8-3*s[0]-s[1]-8*s[2]-16*s[3]
    c2 = 2+3*s[0]-9*s[1]
    assert c4 == -z+3*z*z-z**3 and c2 == F(5, 16)-9*z/4
    assert min(c4/28, c2/9) <= -z/56
    stationary = [x/3 for x in A]
    assert det(stationary) == -z*(1+z)**2/(27*256)
    g3, g5 = (0, 4, -8, 1, 1, 1), (0, 1, 3, -4, -12, 4)
    scores = [sum(x*y for x,y in zip(bins(stationary),w)) for w in (g3,g5)]
    assert scores == [c2/3,c4/3] and min(scores[0]/12,scores[1]/16) <= -z/96
    f = bins(s)
    assert sum(f) == 1 and min(f) >= 0
    w3, w5 = (0, 4, -8, 1, 1, 1), (0, 1, 3, -4, -12, 4)
    assert min(sum(x*y for x, y in zip(f, w))/(max(w)-min(w))
               for w in (w3, w5)) <= -5*z/128
    if 1-19*z+10*z*z < 0:
        return
    a, b = coefficients(s)
    assert (a, b) == recurrence(z, False)
    assert 0 <= a <= F(1, 4) and b > 0 and a+2*b < 1
    assert ((1-a)*s[0]+s[1])/(1-a-b) == 2+z/(4-13*z)
    g = z*(1+z)**2/(16*(1-5*z))
    v = [0]
    for x in (b*b, 2*a*b, a*a-2*b, -2*a, 1):
        v.append(v[-1]+x)
    assert (min(v), max(v)) == (v[4], v[5])
    assert sum(x*y for x, y in zip(f, v)) == -g
    t = s[:4]+[a*s[3]+b*s[2]]
    assert bins(t) == f[:4]+[f[4]-g, f[5]+g]
    if 1-28*z+16*z*z >= 0:
        a, b = coefficients(A)
        assert (a, b) == recurrence(z, True)
        assert 0 <= a <= F(1, 4) and b > 0 and a+2*b < 1
        assert ((1-a)*s[0]+s[1])/(1-a-b) == 2
        assert a*s[1]+b*s[0] == s[2]
        assert s[3]-a*s[2]-b*s[1] == z*(1+z)**2/(16*(1-8*z))


def word_quantum(s, bits):
    # A return to the rank-one port restarts the quantum protocol.
    p, misses = D(1), 0
    f = bins(s)
    for bit in bits:
        if bit:
            p *= f[misses]
            misses = 0
        else:
            misses += 1
    return p*s[misses-1] if misses else p


def word_classical(P, bits):
    x = [D(1), D(0), D(0)]
    for bit in bits:
        x = [sum(x[i]*P[i][j] for i in range(3)) if bit == (j == 0) else D(0)
             for j in range(3)]
    return sum(x)


def check_model(z, calibrated, endpoint=False):
    # Decimal arithmetic checks the explicit stochastic matrix and all words.
    eps = D('1e-60')
    s = [D(3)/4, (7+4*z)/16, (19+8*z-8*z*z)/64,
         (47-4*z-32*z*z+16*z**3)/256,
         (123-48*z-40*z*z+96*z**3-32*z**4)/1024]
    a, b = recurrence(z, calibrated)
    if endpoint:
        assert abs(a) < eps
        a = D(0)
    diff = (a*a+4*b).sqrt()
    l, r = (a-diff)/2, (a+diff)/2
    assert -1 < l < 0 < r < 1
    w = [(r*s[0]-s[1])/diff, (s[1]-l*s[0])/diff]
    assert min(w) > 0

    def rotate(x, y):
        return [(x+y)/D(2).sqrt(), (y-x)/D(2).sqrt()]

    h = rotate((w[0]/(1-l)).sqrt(), (w[1]/(1-r)).sqrt())
    e = rotate((w[0]*(1-l)).sqrt(), (w[1]*(1-r)).sqrt())
    assert min(e+h) > 0
    P = [[1-s[0], e[0]*h[0], e[1]*h[1]],
         [e[0]/h[0], a/2, diff*h[1]/(2*h[0])],
         [e[1]/h[1], diff*h[0]/(2*h[1]), a/2]]
    mass = [1, h[0]**2, h[1]**2]
    assert abs(sum(mass)-3-(0 if calibrated else z/(4-13*z))) < eps
    assert min(map(min, P)) >= 0
    assert all(abs(sum(row)-1) < eps for row in P)
    assert all(abs(mass[i]*P[i][j]-mass[j]*P[j][i]) < eps
               for i, j in product(range(3), repeat=2))
    if calibrated:
        def stationary_word(bits):
            if not bits:
                return D(1)
            if bits[0]:
                return word_quantum(s,bits[1:])/3
            return stationary_word(bits[1:])-word_quantum(s,bits[1:])/3
        for bits in product((0,1),repeat=4):
            x = [m/sum(mass) for m in mass]
            for bit in bits:
                x = [sum(x[i]*P[i][j] for i in range(3)) if bit == (j == 0) else D(0)
                     for j in range(3)]
            assert abs(sum(x)-stationary_word(bits)) < eps
    same = 3 if calibrated else 4
    for n in (same, same+1):
        tv = sum(abs(word_classical(P, bits) - word_quantum(s, bits))
                 for bits in product((0, 1), repeat=n))/2
        target = 0 if n == same else z*(1+z)**2/(16*(1-(8 if calibrated else 5)*z))
        assert abs(tv-target) < eps
    print('known mass' if calibrated else 'free mass ',
          'z=%.12f' % z, 'match through', same,
          'min entry=%.9f' % min(map(min, P)), 'next word TV=%.12f' % tv)


def main():
    for i in range(1025):
        rational_check(F(i, 1024))
    print('Stationary scores and 1025 exact rational grid points verified, including z=0, 1/32 and 1')
    z = F(1, 32)
    print('Free mass z=1/32 exact five-tick minimum TV', z*(1+z)**2/(16*(1-5*z)))
    print('72-digit arithmetic, stochastic and word checks within 1e-60')
    for calibrated, edge in ((False, (19-D(321).sqrt())/20),
                             (True, (7-3*D(5).sqrt())/8)):
        for z in (D(0), D(1)/32, edge):
            check_model(z, calibrated, z == edge)


if __name__ == '__main__':
    main()
