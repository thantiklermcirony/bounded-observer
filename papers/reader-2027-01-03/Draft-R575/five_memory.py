"""Exact tests for the five-tick classical memory threshold. Python 3.11+."""
from fractions import Fraction as F
from collections import defaultdict
from itertools import permutations, product


def boundary(z):
    return 198*z**4-763*z**3+480*z**2-3*z-4


def survival(z):
    u, v, w = F(1, 2), F(1, 4), -z/2
    s = [F(1)]
    for _ in range(5):
        s.append(u+v)
        u, v, w = v/2, u/2+v/4-w/2, z*(v-w)/2
    return s


def det3(m):
    return sum(m[0][i]*(m[1][(i+1)%3]*m[2][(i+2)%3]-m[1][(i+2)%3]*m[2][(i+1)%3])
               for i in range(3))


def minimum_and_copy(z, s):
    r = [b/a for a, b in zip(s, s[1:])]
    if z == 0:
        return 2, [[F(1, 4), F(1, 2)], [F(1, 2), F(0)]]
    # The shifted Hankel matrix gives the lower bound of three states.
    assert det3([s[i+1:i+4] for i in range(3)]) == -z*(1+z)**3/512
    H = [s[i:i+3] for i in range(3)]
    det = det3(H)
    assert det == 3*z*(1+z)*(1-3*z)/128
    if z == F(1, 3):
        assert det3([[-s[j+3]]+H[j][1:] for j in range(3)]) != 0
    else:
        a = 18*z**2-35*z+7
        t = a/(12*(1-3*z))
        b = (11*z**2-17*z-4)/(24*(1-3*z))
        c = (1+z)**2/(12*(1-3*z))
        assert all(s[j+3]-t*s[j+2]+b*s[j+1]+c*s[j] == 0 for j in range(3))
        assert (c+t*b)*288*(1-3*z)**2 == boundary(z)
        if z < F(1, 3) and boundary(z) <= 0:
            x = r[0]
            q = c/(x*t)
            y = r[1]-q
            v = (-b-x*q)/y
            assert 12*a*y == 33-249*z-30*z*z+72*z**3
            assert (1-t-v)*y*144*(1-3*z)*a == (
                141-1296*z+2385*z*z+294*z**3+1656*z**4-1296*z**5)
            return 3, [[0,x,0],[q,0,y],[0,v,t]]
        if z < F(1, 3):
            assert t < 0 or (0 <= t and t*t < -b and c+t*b > 0)
        else:
            h = 3*z-1
            assert 1296*h*h*(3*b-t*t) == -64+1000*h+89*h*h+78*h**3-36*h**4
            assert t > 3 or 3*b > t*t
    # Four-state counter with a final randomized transition back to a prior age.
    assert s[5]*s[3]-s[4]**2 == (4+14*z+27*z*z+4*z**3-13*z**4)/2048
    assert s[5]*s[1]-s[4]*s[2] == (1-z)*(20*z**3-18*z*z-33*z+5)/512
    assert s[5]-s[4]*s[1] == (-9-18*z+28*z*z+24*z**3-16*z**4)/512
    j = 0 if z <= F(1,2) else 1
    assert r[3] < r[4] <= r[j]
    p = (r[4]-r[3])/(r[j]-r[3])
    rows = [[0,r[0],0,0],[0,0,r[1],0],[0,0,0,r[2]],[0,0,0,(1-p)*r[3]]]
    rows[-1][j] = p*r[3]
    return 4, rows


def compare(z, words=False):
    s = survival(z)
    m, A = minimum_and_copy(z, s)
    assert all(min(row) >= 0 and sum(row) <= 1 for row in A)
    x = [F(1)]+[F(0)]*(m-1)
    for index in range(1, 6):
        x = [sum(x[i]*A[i][j] for i in range(m)) for j in range(m)]
        assert sum(x) == s[index]
    if words:
        # Evaluate transition-output matrices directly against renewal products.
        for bits in product((0,1), repeat=5):
            x = [F(1)]+[F(0)]*(m-1)
            age, p = 0, F(1)
            for bit in bits:
                if bit:
                    x = [sum(x[i]*(1-sum(A[i])) for i in range(m))]+[F(0)]*(m-1)
                    p *= s[age]-s[age+1]
                    age = 0
                else:
                    x = [sum(x[i]*A[i][j] for i in range(m)) for j in range(m)]
                    age += 1
            assert sum(x) == p*s[age]
    return m


def detpoly(s, replace=None):
    # dictionary keyed by indices of perturbed tails
    out=defaultdict(F)
    for i,j,k in permutations(range(3)):
        perm=(i,j,k)
        sign=((j-i)*(k-i)*(k-j))//2
        idx=[u+(3 if v==replace else v) for u,v in enumerate(perm)]
        if replace is not None: sign=-sign
        for bits in range(8):
            mon=[]
            p=sign
            for t,u in enumerate(idx):
                if bits&(1<<t):
                    if u==0: p=0
                    mon.append(u)
                else: p*=s[u]
            if p: out[tuple(sorted(mon))]+=p
    return out

def poly(s):
    D,T,B=(detpoly(s,r) for r in (None,2,1))
    out=defaultdict(F)
    for M,N,c in [(D,B,3),(T,T,-1)]:
        for i,u in M.items():
            for j,v in N.items():
                out[tuple(sorted(i+j))]+=c*u*v
    return out


def distance_check(z, radius):
    s = survival(z)
    p = poly(s)
    grad = [p[(i,)] for i in range(1, 6)]
    slope = [sum(grad[:i]) for i in range(6)]
    c = [p[()], -(max(slope)-min(slope))]
    c += [-sum(abs(v) for j, v in p.items() if len(j) == k) for k in range(2, 7)]
    # Check the determinant expansion directly at representative points.
    for z0 in [F(0), F(1,32), F(1,2), F(1)]:
        x = survival(z0)
        H = [x[i:i+3] for i in range(3)]
        D = det3(H)
        B, T = [det3([row[:j]+[-x[i+3]]+row[j+1:] for i,row in enumerate(H)]) for j in [1,2]]
        total = F(0)
        for indices, coefficient in p.items():
            for index in indices:
                coefficient *= x[index]-s[index]
            total += coefficient
        assert total == 3*D*B-T*T
    margin = sum(x*radius**j for j,x in enumerate(c))
    assert margin > 0
    print('z', z, 'numerators over 2^24', [int(x*2**24) for x in c])
    assert all((x*2**24).denominator == 1 for x in c)
    print('Strict TV bound', radius, 'polynomial lower bound', margin)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    low, high = F(1,10), F(11,100)
    for _ in range(80):
        mid = (low+high)/2
        if boundary(mid) < 0:
            low = mid
        else:
            high = mid
    assert compare(low, True) == 3 and compare(high, True) == 4
    print('Threshold %.15f' % float(low))
    print('Rational bracket', low, high)
    for z in (F(0), F(1,32), F(1,10), F(11,100), F(1,3), F(1,2), F(1)):
        print('z',z,'states',compare(z, True))
    for k in range(1025):
        compare(F(k,1024))
    print('All 32 five-tick words matched at seven example settings and both bracket endpoints')
    print('1025 rational grid points plus boundary and singular cases passed')
    distance_check(F(1), F(1,64))
    distance_check(F(1,2), F(1,150))
