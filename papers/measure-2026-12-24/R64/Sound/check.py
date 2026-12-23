"""All-direction stiffness bounds for two R64 return laws, python-flint 0.9.0."""
from flint import arb as B, arb_series as S, ctx
from math import comb, factorial

if not __debug__:
    raise RuntimeError("Assertions required")
ctx.prec = 190
ctx.cap = 23
L, M, a = B(1)/16, B(15)/16, B(1)/4096
sq = B(0).union(B(1)/64)  # epsilon^2
unit = B(0, 1)


def moments(q, eta):
    # Integrated Taylor enclosure in the volume variable, as in Cycle.
    def rhs(v, tau):
        V = S([v, 1], 20)
        s, d = V-1, 2-V
        rate = 1/(3*V**3*(M+L*d**3+eta*s*s)).sqrt()
        h = s**4*d**q
        base = h*(3*V*d**3*s*s/2)*rate
        p = (V.log()*4/3).exp()*(tau+rate.integral())**2*rate
        terms = [rate, base, base*s]
        for i in range(1, 6):
            p = p*h
            t = p
            for j in range(i+1):
                terms.append(t)
                t = t*s
        assert min(v.prec for v in terms) >= 18
        return terms
    y, step = [B(0)]*23, B(1)/128
    span = B(0).union(step)
    for i in range(128):
        v = 1+i*step
        for j, (p, t) in enumerate(zip(rhs(v, y[0]), rhs(v+span, y[0]+span))):
            val = t[17]/18
            for k in reversed(range(17)):
                val = p[k]/(k+1)+step*val
            y[j] += step*val
    assert y[1] > 0 and y[0] < B('.35')
    center, gh = y[2]/y[1], y[3]
    mu = [B(0)]
    k = 3
    for i in range(1, 6):
        mu.append(sum(comb(i,j)*(-center)**(i-j)*y[k+j] for j in range(i+1)))
        k += i+1
    assert 0 < center < 1 and gh > 0 and k == len(y)
    r = B(1)/16
    err = 2*r*(2*r/256).exp()*gh/256
    assert mu[1] > err
    tail = (2*r)**6*(2*r/256).exp()*gh/(2*factorial(6)*256**5)

    def G(l):
        assert abs(l) < r
        return sum((-2*l)**i*mu[i]/(2*factorial(i)) for i in range(1,6))+B(0,tail)
    def mismatch(t):
        return G(-a)+G(a+t)-2*G(-t)
    lo, hi = B(0), a/2
    assert mismatch(lo) > 0 and mismatch(hi) < 0
    for _ in range(50):
        mid = (lo+hi)/2
        val = mismatch(mid)
        if val > 0:
            lo = mid
        elif val < 0:
            hi = mid
        else:
            break
    t = lo.union(hi)
    gamma = 3*(G(-a)-G(-t))/(2*B.pi())
    assert gamma > 0 and 0 < t < a/2 and t.rad() < B('1e-15')
    n = [a+t, -t, -a]
    for j, l in zip((-1,0,1), n):
        assert abs((G(l)-G(-t))/gamma-2*j*B.pi()/3) < B('1e-10')
    print("profile q =", q, " a = 1/4096")
    for name, val in zip(("center", "t", "gamma", "1/gamma"), (center,t,gamma,1/gamma)):
        print(name, val.str(12))
    return center, n, gamma, G(-a)-G(-t)


def certify(q, boxes, eta):
    center, n, _, _ = moments(q, eta)
    norm = sum(r*r for r in n).sqrt()
    e = [r/norm for r in n]
    radius = B(0) if q == 4 else B(1)/10000
    vals=[B(0)]*6
    for step in range(boxes):
        # V varies in one box. Series coefficients are partials holding x fixed.
        v = (1+B(step)/boxes).union(1+B(step+1)/boxes)
        V = S([v,1],10)
        s, d = V-1, 2-V
        J = (V.log()*4/3).exp()*sq
        D = V*(M+L*d**3+eta*s*s)+(3*J+sq)/2
        assert D[0] > 0
        rate = V*(3*D).sqrt()
        z = s**4*d**q*(s-center)
        star = [r*z for r in n]
        speed = norm*rate*z.derivative()
        acc = rate*speed.derivative()
        B0 = 1-speed**2/(2*D)
        assert B0[0] > 0
        m = rate*B0.derivative()/(2*B0)-speed*acc/(2*D)
        A0 = 3*V*(L*d**3+eta)+2*J
        rank = (A0*speed**2/(2*D)-rate*m.derivative()+m*m)/B0+acc**2/(2*D)
        # C1 may differ by a multiple of (1,1,1), irrelevant in the plane.
        ex = [(-2*r).exp()-1 for r in star]
        C0 = -3*V*(L*d**3+eta)*norm**2*z**2/2-J*sum(ex)/2-speed**2/2
        C1 = [-acc*b-3*V*(L*d**3+eta)*r+J*t for b,r,t in zip(e,star,ex)]
        diag = [-2*J*t for t in ex]
        if q == 6:
            assert abs(norm*z[0]) < B('.000002') and abs(speed[0]) < B('.005')
            assert abs(acc[0]) < B('.009')
            assert abs(rank[0])+sum(abs(t[0]) for t in diag) < B('.1')
        # The radial cutoff can remain one through norm .0002 and vanish at .0004.
        b = B(1)/2500
        assert abs(C0[0])+b*sum(abs(t[0]) for t in C1)+b*b*(
            abs(rank[0])+sum(abs(t[0]) for t in diag))/2 < B(1)/4
        x = [r[0]+unit*radius for r in star]
        y = [xi-r for xi,r in zip(x,star)]
        ey = sum(b*t for b,t in zip(e,y))
        C = C0+sum(t*(u+t*g/2) for t,u,g in zip(y,C1,diag))+rank*ey**2/2
        assert abs(C[0]) < B(1)/4
        # Any cyclic bias location and |beta|<=1. xB covers x_1, dB its tangent.
        xB = x[0].union(x[1]).union(x[2])
        dB = (-B(1)/3).union(B(2)/3)
        bias = 3*unit*sq**2*d**3*s*s/2


        W=3*L*d**3*sum(t*t for t in x)/2+C/V+bias*xB
        Xg=[3*L*d**3*t+(h+g*p+rank*ey*ei)/V+bias*dB
            for t,h,g,p,ei in zip(x,C1,diag,y,e)]
        def ratio(term,j):
            assert term.prec>j
            if step==boxes-1: return abs(term[j])
            return abs(term[0]*(1/(2-v))**j)
        bound=[abs(W[0]),abs((V*W.derivative())[0]),
               ratio(V**2*W.derivative().derivative(),1),
               sum(ratio(t,3) for t in Xg),
               sum(ratio(V*t.derivative(),2) for t in Xg),
               ratio(rank/V,3)+sum(ratio(t/V,3) for t in diag)]
        assert all(t.is_finite() for t in bound),(step,bound)
        vals=[u.max(t) for u,t in zip(vals,bound)]
    targets=['1e-8','1e-7','0.00002','0.008','0.03','1e-7']
    for idx,(t,z) in enumerate(zip(vals,targets)):
        assert t<B(z)
        print('Jet',idx,'upper bound',z)
    print('Scanned',boxes,'volume boxes on the whole bias, shape and strength intervals.')
if __name__ == '__main__':
    for eta in [B(0),B(1)/256]:
        print('Residual stiffness',eta)
        certify(6,1024,eta)
from fractions import Fraction as F
# Bounds for the logarithm around I and the comparison to the isotropic solid.
rho=F(5,10000)
dev=F(21,100000)
u=(1+dev)**2
assert (u-1)+rho*u/(1-rho)<F(2,1000)
assert u/(1-rho)+2*u*u/(1-rho)**2<F(302,100)
assert u/(1-rho)<F(101,100)
assert F(3,16)*F(2,1000)*F(201,100)+F(1,10**7)*F(101,100)**2<F(1,1000)
assert F(8,1000)*F(51,10)+F(1,1000)+F(31,1000)<F(75,1000)
assert F(15,16)-F(9,1000)>F(92,100)
assert F(3,32)-F(75,1000)>F(18,1000)
assert F(57,100)+F(32,1000)+F(75,1000)<F(68,100)
print('Before permanent term: K >= 0.018 delta^3, K < 0.68, M > 0.92.')
assert 3*F(70,100)**2-3*F(2,10000)*F(51,10)>F(14,10)
assert 8+3*F(101,100)**2+3*F(2,10000)*F(51,10)<12
assert F(68,100)+F(12,256)<F(73,100)
assert F(92,100)-F(5,256)>F(90,100)
print('All polarizations at mu=1/256: K > 1.4/256, K < 0.73 and M > 0.90.')
