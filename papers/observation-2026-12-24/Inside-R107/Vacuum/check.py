"""R107 Maxwell reader. All inequalities use rational arithmetic. No data."""
from fractions import Fraction as Q
from math import comb, factorial

# Machin's formula and alternating Taylor bounds for pi.
def atan_sum(x, n):
    return sum((-1)**k*x**(2*k+1)/(2*k+1) for k in range(n+1))


pi0, pi1 = Q('3.1415926535'), Q('3.1415926536')
assert pi0 < 16*atan_sum(Q(1, 5), 11) - 4*atan_sum(Q(1, 239), 4)
assert pi1 > 16*atan_sum(Q(1, 5), 12) - 4*atan_sum(Q(1, 239), 5)


# Ascending monomial coefficients.
def mul(a, b):
    c = [Q(0)]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i+j] += x*y
    return c


def deriv(p):
    return [Q(i)*x for i, x in enumerate(p) if i]


def moment(p, offset=0):
    return sum(2*Q(x)/(i+offset+1) for i, x in enumerate(p) if (i+offset)%2 == 0)


def max_bound(p):
    # Bernstein coefficients on each of 32 subintervals of [-1,1].
    n = len(p)-1
    ans = 0
    for j in range(32):
        l = Q(j-16,16)
        u = [sum(p[i]*comb(i,k)*l**(i-k) for i in range(k,n+1))/16**k
             for k in range(n+1)]
        for i in range(n+1):
            ans = max(ans, abs(sum(u[k]*comb(i,k)/comb(n,k) for k in range(i+1))))
    return ans


F = [Q(0) if i%2 else Q((-1)**(i//2)*comb(4,i//2)) for i in range(9)]
G = [Q(0)] + F
R = Q(6,5)             # bounds R and its reciprocal
rho = Q(1,2000)         # proper radius / T
amp2 = 42000000*(1+Q(1,10**10))
tanhalf = Q(1,100000)
assert amp2*2*tanhalf/(1+tanhalf**2) == 840


def point_phase(E):
    # s_E = (2/45)/(1+.4y)^2, s_B = (-1/75+y^2/2250)/(1+.04y^2)^2.
    c, stride = (Q(2,5),1) if E else (Q(1,25),2)
    p = [Q(2,45)] if E else [-Q(1,75), Q(0), Q(1,2250)]
    poly = mul(p,mul(F,F))
    m = 32
    center = -Q(3,2)*moment(mul(deriv(F),deriv(F)))
    center += sum((-c)**n*(n+1)*moment(poly,n*stride) for n in range(m+1))
    tail = 2*sum(map(abs,p))*c**(m+1)*((m+2)-(m+1)*c)/(1-c)**2
    return center, tail


def finite_radius_bounds():
    # Positive Taylor majorants in the proper coordinate y, cut after degree 4.
    h = [Q(2,9)*Q(2,3)**j for j in range(5)]
    z = Q(1,1000)
    assert rho < z
    r, i, d = [R], [R**3], [1/(1-z*h[0])]
    for n in range(1,5):
        r.append(sum(h[j]*r[n-1-j] for j in range(n))/n)
        i.append(3*sum(h[j]*i[n-1-j] for j in range(n))/n)
        d.append(d[0]*z*sum(h[j+1]*d[n-1-j] for j in range(n)))
    M = [1,2,8,40,400]
    for p in [F,G]:
        for v in M:
            assert max_bound(p) <= v
            p = deriv(p)
    # L^2 norms of the third and fourth spatial-smearing response derivatives.
    a = mul(r,d)
    b = mul([Q(x,factorial(n)) for n,x in enumerate(M)],mul(i,d))[:5]
    for n in range(1,5):
        b = mul(a,deriv(b))[:5-n]
        if n == 3:
            assert 2*R*(1+z*h[0])*b[0]**2 < 340**2
        if n == 4:
            assert 2*R*(1+z*h[0])*b[0]**2 < 3800**2
    # The radial profile has one-axis second moment 1/11.
    e1, e2 = Q(4,10**6), Q(44,10**6)
    assert rho**2*340/22 < e1 and rho**2*3800/22 < e2
    # L^2 norm bounds for pulse and its two derivatives in proper units.
    for p, norms, B1, B2 in [
        (F, [775,1706,6268], Q('2.1'), Q('7.5')),
        (G, [178,717,3619], Q('.85'), Q('4.2'))
    ]:
        m0,m1,m2 = [Q(v,1000) for v in norms]
        for v in [m0,m1,m2]:
            assert moment(mul(p,p)) < v*v
            p = deriv(p)
        assert R*(m1+h[0]*m0)**2 < (B1-e1)**2
        assert R*(m2+h[0]*m1+h[1]*m0)**2 < (B2-e2)**2
    Jerr = e1*Q('4.2')+Q('2.1')*e2
    assert Jerr < Q('.00011')
    return Jerr


def readout():
    Jerr = finite_radius_bounds()
    ref = Q('386.57637')
    for E in [True,False]:
        j,t = point_phase(E)
        assert abs(j)-t-Jerr > Q('4.33')
        lo = -280*(j+t+Jerr)/pi1
        hi = -280*(j-t-Jerr)/pi0
        target0, target1 = (ref,ref) if E else (ref+pi0,ref+pi1)
        err = max(target1-lo,hi-target0)
        assert err < Q('.014')
        print("E" if E else "B", f"J point {float(j):.10f}, |phase error| < 0.014 rad")
    n = (Q('2.1')*Q('7.5')+Q('.85')*Q('4.2'))/(6*pi0)
    loss = 840*tanhalf*n
    assert loss < Q('.00862')
    error = Q('.05') # includes 0.036 rad of further phase error
    success = (1+(1-loss)*(1-error**2/2))/2
    assert success > Q('.995')
    print("Dephasing exponent < 0.00862, success > 0.995 with total phase error <= 0.05 rad")
    Eout = amp2*R*(Q('7.5')**2 + Q('4.2')**2)/(6*pi0)
    assert Eout < 2*10**8
    assert 2*R*(1+rho) < Q('2.41') and R*Q('2.41') < 3
    assert amp2*Q('4.33')/(3*R*Q('2.41')) > 2*10**7
    assert 36*pi1/49 < Q('2.4')
    print("Exit proper energy times T between 2e7 and 2e8")


def energy():
    # b(r)=(315/(64 pi))(1-r^2)^3 on the unit ball.
    b = [Q(315,64)*v for v in [1,0,-3,0,3,0,-1]] # pi times b
    lap = [Q(i*(i+1))*b[i] for i in range(2,len(b))]
    norm = lambda p: 2*moment(mul(p,p),2)/pi0
    assert 2*moment(b,2)==1 and Q(2,3)*moment(b,4)==Q(1,11)
    for p, j, bound, weighted in [(b,2,Q('.84'),Q('1.33')),(lap,4,Q(15),Q(73))]:
        assert norm(p) < bound**2
        assert norm([(j+n)*v for n,v in enumerate(p)]) < weighted**2
    assert R*(4*Q('.84')+4*Q(2,9)*Q('1.33'))**2 < 6**2
    assert R**5*(4*15+4*Q(2,9)*73)**2 < 200**2
    assert R**4*206**2/(16*pi0) < 1800
    ratio = 104*1800*amp2/(rho**6*10**40)
    assert ratio < Q(6,10**8)
    print("Peak additional free-field energy density / reference density < 6e-8 at T=1e20")


if __name__ == "__main__":
    readout()
    energy()
    print("PASS")
