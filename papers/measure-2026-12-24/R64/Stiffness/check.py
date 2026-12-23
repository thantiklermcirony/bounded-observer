"""Principal stiffness bounds for two R64 inverse designs, python-flint 0.9.0."""
from flint import arb as B, arb_series as S, ctx
from math import comb, factorial

if not __debug__:
    raise RuntimeError("Assertions required")
ctx.prec = 190
ctx.cap = 23
L, M, a = B(1)/16, B(15)/16, B(1)/4096
sq = B(0).union(B(1)/64)  # epsilon^2
unit = B(0, 1)


def moments(q):
    # Integrated Taylor enclosure in the volume variable, as in Cycle.
    def rhs(v, tau):
        V = S([v, 1], 20)
        s, d = V-1, 2-V
        rate = 1/(3*V**3*(M+L*d**3)).sqrt()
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
    return center, n


def certify(q, boxes):
    center, n = moments(q)
    norm = sum(r*r for r in n).sqrt()
    e = [r/norm for r in n]
    radius = B(0) if q == 4 else B(1)/10000
    envelope = [None]*5
    for step in range(boxes):
        # V varies in one box. Series coefficients are partials holding x fixed.
        v = (1+B(step)/boxes).union(1+B(step+1)/boxes)
        V = S([v,1],10)
        s, d = V-1, 2-V
        J = (V.log()*4/3).exp()*sq
        D = V*(M+L*d**3)+(3*J+sq)/2
        assert D[0] > 0
        rate = V*(3*D).sqrt()
        z = s**4*d**q*(s-center)
        star = [r*z for r in n]
        speed = norm*rate*z.derivative()
        acc = rate*speed.derivative()
        B0 = 1-speed**2/(2*D)
        assert B0[0] > 0
        m = rate*B0.derivative()/(2*B0)-speed*acc/(2*D)
        A0 = 3*V*L*d**3+2*J
        rank = (A0*speed**2/(2*D)-rate*m.derivative()+m*m)/B0+acc**2/(2*D)
        # C1 may differ by a multiple of (1,1,1), irrelevant in the plane.
        ex = [(-2*r).exp()-1 for r in star]
        C0 = -3*V*L*d**3*norm**2*z**2/2-J*sum(ex)/2-speed**2/2
        C1 = [-acc*b-3*V*L*d**3*r+J*t for b,r,t in zip(e,star,ex)]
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
        E = M+L*d**3*(1+3*sum(t*t for t in x)/2)+C/V+bias*xB
        for i in range(3):
            T = [B(int(i==k))-B(1)/3 for k in range(3)]
            CT = sum(b*(u+t*g) for b,u,t,g in zip(T,C1,y,diag))+rank*ey*e[i]
            CTT = sum(b*b*g for b,g in zip(T,diag))+rank*e[i]**2
            Ex = 3*L*d**3*x[i]+CT/V+bias*dB
            Exx = 2*L*d**3+CTT/V
            den = E-V*E.derivative()-Ex
            num = V**2*E.derivative().derivative()+2*V*Ex.derivative()+Exx-Ex
            assert num.prec >= 2
            if step == boxes-1:
                # Taylor from the endpoint at *fixed* x, removing the zero.
                scaled = -num[1]
                if q == 4:
                    end = 3*4*(2*M+sq*(1+3*(B(2).log()*4/3).exp())/2)
                    scaled -= 48*(1-center)*end*norm**2*(s**4*d**3*(s-center))[0]
            else:
                scaled = num[0]/(2-v)
            c2 = (2-v)*scaled/den[0]
            data = (E[0], den[0], scaled, scaled/den[0], c2)
            envelope = [b if w is None else w.union(b) for w,b in zip(envelope, data)]
            assert E[0] > B('.937') and den[0] > B('.937')
            assert scaled > B('.49') and scaled/den[0] > B('.41')
            assert c2 < B('.47'), (step, i, data)
    print("boxes", boxes, " max component error", radius.str(3))
    for name, val in zip(("E", "denominator", "numerator/delta", "speed^2/delta"), envelope):
        print(name, val.lower().str(9), "to", val.upper().str(9))
    print("speed^2 upper", envelope[4].upper().str(9), " lower follows from speed^2/delta")
    if q == 4:
        edge = 24*L-48*(1-center)*12*2*M/32
        assert edge < -16
        print("old a=1/32, epsilon=0, negative-axis endpoint slope", edge.str(10))
    else:
        print("Certified reference shape <2e-6, speed <.005, acceleration <.009, Hessian correction <.1")
        time = 2*(1-1/B(2).sqrt())/(3*B('.937')).sqrt()
        assert time < B('.35')
        assert B('.54')*time*(B('1.01')*time).exp() < B('.27')
        assert B('.27')/4096 < B('.0001')


for power in (4,6):
    certify(power, 128)
print("All three axes, all cyclic levels, |beta|<=1, 0<=epsilon<=1/8.")
print("Principal longitudinal tests only. No full elastic or finite-h guarantee.")
