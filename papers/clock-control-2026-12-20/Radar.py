"""Radar.md. Exact margins plus a propagation and geodesic check. Stdlib."""
from fractions import Fraction as F
from math import comb, cos, factorial, fsum, pi, sin, sqrt


def margins():
    # Background and scalar estimates in the paper use MixedSignal sections 1-3.
    k, T = F(1, 10**32), F(5, 4)
    r, slope = F(8, 10), F(89, 100)
    assert r > F(1, 10)
    # Exterior static derivative and potential estimates, all in units of k.
    c1 = F(1, 10)/r**2
    h1 = F(35, 1000)/r**2
    assert c1 < 1 and h1*(2/r+c1*k)+c1*k*h1 < 2
    assert c1/r+2*(1+c1*k)*h1**2*k < 1
    assert 1-T*(F(1, 10)+2*k) > r
    assert F(1, 10)+2*k < 1-slope
    # A form-dual sine force to a volume L2 field error, then a radial norm.
    vol = T*F(2, 10**7)
    assert vol**2 < 12*F(1, 10**7)**2
    B = 10**9
    assert 2*T**2*B*k < F(1, 10**21)
    assert T/slope < F(3, 2)**2
    assert (1+2*T*k)*T/slope < F(3, 2)**2
    # Integrated along characteristics. The static map shifts radius by <20k.
    assert F(3, 2)*F(1, 10**7)+F(1, 10**20)+20*k*B < F(2, 10**7)
    trace = F(2, 10**7)
    assert trace/r**2 + 10*k*2*B/r**3 < F(4, 10**7)
    assert 10**12 * k < F(1, 10**19)
    # Bootstrap margins for y, eta and the timing functional.
    assert 2*5*B + F(1, 10**15) < 2*10**10
    assert T*2*10**10+5*B+F(1, 10**15) < 4*10**10
    assert 4*10**13*k < F(1, 10**15)
    assert T*F(5, 10**7) + F(1, 10**15) < F(1, 10**6)

    # Rational enclosure using pi = 16 atan(1/5) - 4 atan(1/239).
    def atan(n):
        a = [F((-1)**j, (2*j+1)*n**(2*j+1)) for j in range(12)]
        return sum(a), sum(a[:-1])
    a, b = atan(5)
    c, d = atan(239)
    lo, hi = F(17724538, 10**7), F(17724539, 10**7)
    assert lo**2 < 16*a-4*d < 16*b-4*c < hi**2
    Cmin, Cmax = F(3, 8)/hi, F(3, 8)/lo
    assert F(2115710, 10**7) < Cmin < Cmax < F(2115712, 10**7)
    u = F(1, 10)
    assert F(994, 1000)**2 < 1-u*u
    assert F(994, 1000)*(1-u)/(1+u/20)**2 * (1-2*u*F(3, 10)/(1-u/4)) > F(83, 100)
    err = F(1, 10**6)
    assert F(17560, 10**5) < F(83, 100)*Cmin-err
    assert Cmax+err < F(211573, 10**6)
    # Section 5. Monotonicity of sinc, alternating Taylor bounds.
    def sinc(x, n):
        return sum((-1)**j*x**(2*j)/factorial(2*j+1) for j in range(n+1))
    slo = sinc(hi**2/60, 3)**6
    shi = sinc(lo**2/60, 4)**6
    first_min, first_max = (3-shi)/(8*hi), (3-slo)/(8*lo)
    assert F(66757, 10**5) < (first_min-err)/(Cmax+err)
    assert (first_max+err)/(Cmin-err) < F(66759, 10**5)
    shift = hi/2000
    assert F(55, 100) < (F(83, 100)*(first_min-shift)-err)/(Cmax+err)
    assert (first_max+err)/(F(83, 100)*(Cmin-shift)-err) < F(81, 100)
    print("Earlier/later slope ratio in (0.66757, 0.66759) at zero recoil.")
    print("With stated timing and recoil ranges the ratio is in (0.55, 0.81).")
    # Local four-momentum identities in each instantaneous rest frame.
    for i in range(1, 41):
        u = F(i, 400)
        E = u/(1+u)
        assert E <= F(1, 11)
        assert (1-E)**2-E**2 == (1-u)/(1+u)
        for N in (F(1, 2), F(1), F(5)):
            out = E*N/(N+2*E)
            assert (N+E-out)**2-(E+out)**2 == N*N
            assert (N+E)**2-E**2 == N*N+2*N*E
    print("Analytic margins passed. Error in normalized echo < 0.000001.")
    print("For recoil speeds 0 to 0.1, magnitude in (0.17560, 0.211573).")


def profile(s, n):
    # Axial projection of the density of six shells. Each projection is uniform.
    # Evaluate from the closer edge to avoid subtracting nearly equal values.
    z = 3-60*abs(s-1)
    if z <= 0:
        return 0.
    d = 60 if s < 1 else -60
    return 60*d**n*fsum((-1)**j*comb(6, j)*max(0., z-j)**(5-n)
                        for j in range(4))/factorial(5-n)


def wave(n):
    # Integrate the retarded source itself. q=r*g, s=t-r+1.
    # q' computed by differentiating the causal convolution, including the front.
    h, om = .30/n, 2*pi
    ic = is_ = 0.
    oldc = olds = 0.
    for j in range(n+1):
        s = .95+h*j
        c, sn = cos(om*s), sin(om*s)
        w = profile(s, 0)
        charge = (3*om**2*w+profile(s, 2))/(8*sqrt(pi))
        ic += h*(oldc+charge*c)/2
        is_ += h*(olds+charge*sn)/2
        oldc, olds = charge*c, charge*sn
        q = c*ic+sn*is_
        dq = charge+om*(-sn*ic+c*is_)
        # Primitive identity in the paper.
        primitive = (sn*ic-c*is_)/om
        yield s, q, dq, primitive, h/2 if j in (0, n) else h


def simulate(rows, u, end=1.25):
    # Direct coordinate acceleration and terminal interception, flat comparison.
    # Independently integrate the positive primitive with the recoil weight.
    alpha = sqrt(1-u*u)
    clock, displacement, positive, plane = [], [], [], []
    for s, q, dq, primitive, ds in rows:
        if s > end+1.e-12:
            break
        if end < 1.25 and abs(s-end) < 1.e-12:
            ds /= 2
        l = 1+u*(1-s)
        r = l/(1+u)
        dt = ds/(1+u)
        lag = (end-s)/(1+u)
        clock.append(dt*alpha*q/r)
        acceleration = alpha**2*((1+u)*dq/r+q/r**2)
        displacement.append(dt*lag*acceleration)
        positive.append(ds*primitive*alpha*(1-u)*(1-2*u*(end-s)/l)/l**2)
        plane.append(dt*alpha*(q-lag*(1+u)*dq))
    rate, motion = fsum(clock), -fsum(displacement)/alpha
    return rate, motion, rate+motion, fsum(positive), fsum(plane)


def compare():
    print("Flat exterior comparison with startup transient. Model values only.")
    print("steps    u       rate       motion     net         positive     plane       ratio")
    for n in (18000, 36000):
        rows = list(wave(n))
        for u in (0., .01, .05, .1):
            rate, motion, net, positive, plane = simulate(rows, u)
            assert abs(net+positive) < 1e-6
            earlier = simulate(rows, u, 7/6)[2]
            if u == 0:
                assert .66757 < earlier/net < .66759
            ratio_min = simulate(rows, u, 7/6-.001)[2]/net
            ratio_max = earlier/simulate(rows, u, 1.25-.001)[2]
            assert .55 < ratio_min < earlier/net < ratio_max < .81
            assert abs(plane) < 1e-6
            assert .17560 < -net < .211573
            if u == 0:
                assert abs(net+3/(8*sqrt(pi))) < 1e-6
                assert abs(rate-sqrt(pi)/2*(sin(pi/60)/(pi/60))**6) < 1e-6
            print(f"{n:5d}  {u:.2f}  {rate:10.6f}  {motion:10.6f}  {net:10.6f}  "
                  f"{positive:10.6f}  {abs(plane):.2e}  {earlier/net:.6f}")


if __name__ == "__main__":
    margins()
    compare()
