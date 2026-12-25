"""Exact collision accounting for a closed translating cavity. No human data."""
from fractions import Fraction as F
from itertools import combinations

L, C, R = F(-4, 3), F(2, 3), F(4, 3)
M = F(9)
d = F(1)


def energy(P, a):
    return P**2/(2*M) + a*P**4


def speed(P, a):
    return P/M + 4*a*P**3


def pulse(P, q, j, a):
    v, u = speed(P, a), speed(P+q, a)
    assert L < v < u < C <= j
    sec = (energy(P+q, a)-energy(P, a))/q
    assert v < sec < u
    p = q*(sec-L)/(j-L)
    k = p-q
    assert k < 0 < p
    K, H = P+p, energy(P, a)+j*p
    assert K == P+q+k and H == energy(P+q, a)+L*k
    assert H > energy(K, a)
    dt, back = d/(j-v), d/(u-L)
    assert (j-v)*dt == d and (L-u)*back == -d
    X = v*dt+u*back
    assert j*dt+L*back == X
    assert (P+q)+k-p == P
    assert energy(P+q, a)+L*k-j*p == energy(P, a)
    return dt+back, X-v*(dt+back), p, k


def test(P, q, a):
    v, u = speed(P, a), speed(P+q, a)
    TC, XC, _, _ = pulse(P, q, C, a)
    TR, XR, _, _ = pulse(P, q, R, a)
    assert XC == XR == (u-v)*d/(u-L)
    rho = TC/TR
    assert rho == (R-v)*(C-v+u-L)/((C-v)*(R-v+u-L))
    r = (R-v)*(C-L)/((C-v)*(R-L))
    assert rho > r > 1
    if a == 0:
        assert rho/r == (1+q/(M*(C-L)))/(1+q/(M*(R-L)))
    return rho


def main():
    assert test(F(0), F(1), F(0)) == F(38,25)
    assert test(F(4), F(1), F(0)) == F(76,25)
    for P in [F(0), F(4)]:
        print('P', P, '| v', P/M, '| ratio', test(P,F(1),F(0)))
        for j in (C,R):
            T, shift, p, k = pulse(P,F(1),j,F(0))
            print('   j', j, '| incoming', p, '| reflected', k,
                  '| elapsed',T,'| displacement above drift',shift)
    count = 0
    for a in (F(0), F(1,2187), F(1,2048)):
        for q in (F(1,10),F(1,4),F(1,2),F(1)):
            seq = [test(F(i,10), q, a) for i in range(-30,31)]
            for x,y in combinations(seq,2):
                assert x < y
                count += 1
    print(count,'strict comparisons, 1464 closed orbits, three kinetic laws')
    bound = 0
    for p in [F(i,10) for i in range(-30,31)]:
        for a in (F(0), F(1,2187), F(1,2048)):
            for j in (C,R,L):
                for i in range(1,21):
                    k=F(i,10) if j>0 else F(-i,10)
                    assert energy(p-k,a)+j*k > energy(p,a)
                    bound += 1
    print(bound,'positive emission costs')
    for v,u in combinations([F(i,10) for i in range(-10,6)],2):
        p, r = M*v, M*u
        assert energy(p,0)+energy(r,0)-2*energy((p+r)/2,0) == M*(v-u)**2/4
    print('120 relative motion work bounds checked at equal masses')
    print('PASS | mechanical model only')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Checks require assertions enabled')
    main()
