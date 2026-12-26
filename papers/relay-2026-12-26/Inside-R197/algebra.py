"""R197. Exact polynomial checks and tests on the physical three-particle shell."""
from math import factorial, hypot, sqrt
from random import Random


def quantities(P, y, z, a, b, M, m):
    s, d = y + z, y - z
    E2, R2 = M*M + (a*P)**2, M*M + (a*(P-s))**2
    S, T = 2*(E2+R2), 4*m*m + b*b*(s*s+d*d)
    H, L = a**4*(2*P-s)**2, b**4*d*d
    F = s*s*(H-L)**2 + (T-S)*(T*H-S*L)
    return F, S, T, H, L, E2, R2


def diff(f, degree):
    values = [f(k) for k in range(degree + 1)]
    for _ in range(degree):
        values = [v-u for u, v in zip(values, values[1:])]
    return values[0]


rng = Random(197016)
for i in range(300):
    b, m = rng.randint(1, 5), rng.randint(1, 7)
    a, M = b+rng.randint(1, 6), rng.randint(1, 9)
    par = a, b, M, m
    P, y, z = (rng.randint(-17, 17) for _ in range(3))
    if i % 5 == 0:
        z = -y
    s, d = y+z, y-z
    F, S, T, H, L, E2, R2 = quantities(P, y, z, *par)
    # Evaluate the eight sign factors in pairs, retaining only integer squares.
    l = E2 + R2
    h2 = 4*E2*R2
    sign_product = (l*l+h2-T*l+s*s*L)**2 - h2*(2*l-T)**2
    assert sign_product == s*s*F
    p4 = 16*a**4*((a*a-b*b)*(a*a*s*s-b*b*d*d)-4*a*a*m*m)
    f = lambda w: quantities(P+w, y, z, *par)[0]
    g = lambda w: quantities(P, y, z+w, *par)[0]
    assert diff(f, 4) == factorial(4)*p4 and diff(f, 5) == 0
    assert diff(g, 6) == factorial(6)*(a*a-b*b)**4 and diff(g, 7) == 0
print("300 integer checks. Sign product, removable factor and both leading coefficients agree.")


def emit(t, a, b, M, m, P):
    E = hypot(M, a*P)
    def gap(s):
        return E-hypot(M, a*(P-s))-hypot(2*m, b*s)
    # Find a point inside the allowed interval from the equal-share trial.
    left, right = 0., 2*P/3
    assert gap(right) > 0 and gap(2*P) < 0
    for _ in range(55):
        x = (left + right)/2
        if gap(x) > 0:
            right = x
        else:
            left = x
    lo = right
    left, right = 2*P/3, 2*P
    for _ in range(55):
        x = (left + right)/2
        if gap(x) > 0:
            left = x
        else:
            right = x
    s = lo+(left-lo)*t
    U = (E-hypot(M, a*(P-s)))**2
    d = sqrt(U*(1-4*m*m/(U-b*b*s*s)))/b
    return (s+d)/2, (s-d)/2


models = ((2, 1, 1, 1, 3), (3, 1, 4, 1, 6),
          (2, 1, 1, 3, 9), (5, 3, 2, 4, 10))
for a, b, M, m, P in models:
    E = hypot(M, a*P)
    for j in range(1, 65):
        y, z = emit(j/65, a, b, M, m, P)
        for u, v in ((y, z), (z, y)):
            R = hypot(M, a*(P-u-v))
            assert abs(E-R-hypot(m,b*u)-hypot(m,b*v)) < 2e-12*E
            F, S, T, H, L, *_ = quantities(P, u, v, a, b, M, m)
            scale = (u+v)**2*(H+L)**2 + (T+S)*(T*H+S*L)
            assert abs(F) < 1e-12*scale
    # The simple pole of the squared difference occurs on a continued branch.
    s0 = 2*(a*a*P+b*E)/(a*a-b*b)
    R0 = hypot(M, a*(P-s0))
    assert abs(E+b*s0-R0) < 1e-12*R0
    assert (E+R0)**2-b*b*s0*s0 > 0
    assert abs(2*(a*a*P+b*E)-2*(a*a-b*b)*s0) > 1
print("512 physical shell points. Both exchange orders and four mass/speed choices agree.")


def exceptional(P, n):
    # On the shell V=F+product(P-P_i) reduces to the second term.
    r = 1
    for i in range(n):
        r *= P-(3+i)
    return r


for n in range(6, 21):
    for P in range(3, 3+n):
        assert hypot(1,2*P) > hypot(1,2*P/3)+2*hypot(1,P/3)
        assert exceptional(P, n) == 0
    assert exceptional(3+n, n) == factorial(n)
print("15 sharpness examples. Degree n cancels n distinct open shells and misses the next.")


for a, b, M, m, _ in models:
    for d in (-2., -.375, .5, 1.):
        def W0(s):
            return hypot(m, b*(s+d)/2)+hypot(m, b*(s-d)/2)
        lo, hi = 0., 20.
        assert a*hi > W0(hi)
        for _ in range(60):
            s = (lo+hi)/2
            if a*s < W0(s):
                lo = s
            else:
                hi = s
        origin = (lo+hi)/2
        Ps = []
        for i in range(4, 14):
            s = origin+2.**(-2*i)
            u = W0(s)**2
            A = (a*s)**2-u
            P = s/2+sqrt(u*(1+4*M*M/A))/(2*a)
            E, R = hypot(M,a*P), hypot(M,a*(P-s))
            assert abs((a*s)*(a*(2*P-s))/(E+R)-W0(s)) < 1e-10
            Ps.append(P)
        assert all(x < y for x,y in zip(Ps,Ps[1:]))
        assert abs(Ps[-1]/Ps[-2]-2) < .005
print("160 near-limit roots. Quartering the distance to the limiting root tends to double P.")
