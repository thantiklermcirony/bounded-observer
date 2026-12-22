"""Classical switch in a homogeneous Einstein-scalar patch. Python 3 standard library."""
from fractions import Fraction as F
from math import exp, factorial, sqrt

if not __debug__:
    raise RuntimeError("Please run with assertions enabled.")

# Proper time, comoving spatial coordinates and dimensionless example units.
q, b, c, K, L = 1., .4, 1.e-6, 1., .5
H_in = sqrt(.5*c*(q**2+3*b**2))
B, deadline = 1.002, .7
assert 3*H_in*deadline < 1. - 1./B  # exp(x) <= 1/(1-x)
weight = F(4**6*factorial(6)**2, factorial(13))
assert weight == F(1024,3003)
I = float(weight)*K*L


def pulse(T):
    u = T/L
    if not 0. < u < 1.:
        return 0., 0.
    w = 4*u*(1-u)
    return K*w**6, 24*K/L*w**5*(1-2*u)


def safe(s, t=deadline):
    m, M = sqrt(q*q-B*B*K*s*s), sqrt(q*q+B*B*K*s*s)
    assert 0 < (1-K*t*t) and t*m/B > L
    lower, upper = (1-K*t*t)*I/M, B**2*I/m
    loss = 2*lower**2-(B**2-1)*K
    C = B**2*I/q
    alpha = 2*L*C/q
    assert loss > 0 and alpha < 1
    dq = B**2*K*s**2/(m*(q+m))
    dx = L*sqrt(.5*c*(q*q+3*b*b*B**(4/3)))/q*(
        dq + q/m*(B**2-1)*K*s*s/(2*q*q))
    err = C*(6*dx+(1+alpha*q/m)*dq)/(1-alpha)
    return m/B, lower, upper, loss, err


def stall(s=2., t=.5):
    zmin = 1-K*t*t
    T1, T2 = L/4, L/3
    m1 = sqrt(q*q-B*B*pulse(T1)[0]*s*s)
    assert pulse(T2)[0]*s*s*zmin**2 > q*q
    deriv = 24*K/L*(3/4)**5/3
    t1 = B*T1/m1
    stop = t1+2*q/(deriv*s*s*zmin**2)
    assert stop < t
    return T1, T2, t1, stop


# Advance H by Raychaudhuri, checking Friedmann and the integrated work
# independently. z and J are the difference and probe momentum divided by s.
# s=0 evolves the linear transfer equation on the unperturbed background.
def rhs(y, s2):
    X, H, T, Q, z, J, work = y
    v = exp(3*X)
    k, dk = pulse(T)
    return (H, -1.5*c*((Q*Q+2*s2*J*J)/(v*v)+b*b*exp(-2*X)),
            Q/v, -.5*v*dk*s2*z*z, -2*J/v, v*k*z,
            6*H*v*v*k*s2*z*z)


def shift(y, f, h):
    return tuple(a+h*d for a,d in zip(y,f))


def rk4(y, s2, h):
    f1 = rhs(y,s2)
    f2 = rhs(shift(y,f1,.5*h),s2)
    f3 = rhs(shift(y,f2,.5*h),s2)
    f4 = rhs(shift(y,f3,h),s2)
    return tuple(a+h/6*(k1+2*(k2+k3)+k4)
                 for a,k1,k2,k3,k4 in zip(y,f1,f2,f3,f4))


def clock_accel(y, s2):
    X,H,T,Q,z,_,_ = y
    return -.5*pulse(T)[1]*s2*z*z-3*H*Q*exp(-3*X)


def integrate(s, steps, t=deadline, turning=False):
    y = (0., H_in, 0., q, 1., 0., 0.)
    h = t/steps
    mindot = q
    for n in range(steps):
        old = y
        y = rk4(old,s*s,h)
        X,H,T,Q,z,J,W = y
        a6 = exp(6*X)
        k = pulse(T)[0]
        twice_kin = (Q**2+2*s*s*J**2)/a6
        twice_rho = twice_kin + k*s*s*z*z + 3*b*b*exp(-2*X)
        assert abs(2*H**2/c-twice_rho) < 1.e-10
        assert abs(a6*(twice_kin+k*s*s*z*z)-q*q-W) < 1.e-10
        assert 0 <= W <= (a6-1)*K*s**2 + 1.e-12
        assert z >= 1-K*t*t and z <= 1 and H > 0
        mindot = min(mindot,Q/sqrt(a6))
        if clock_accel(old,s*s) < 0 <= clock_accel(y,s*s):
            left, right = 0., h
            for _ in range(40):
                mid = .5*(left+right)
                local = rk4(old,s*s,mid)
                if clock_accel(local,s*s) < 0:
                    left = mid
                else:
                    right = mid
            mindot = min(mindot,local[3]*exp(-3*local[0]))
        if Q <= 0:
            assert turning
            left, right = 0., h
            for _ in range(40):
                mid = .5*(left+right)
                turn = rk4(old,s*s,mid)
                if turn[3] > 0:
                    left = mid
                else:
                    right = mid
            return (n*h+mid,turn[2],turn[3],rhs(turn,s*s)[3])
    assert T > L and not turning
    return J, Q, mindot, W


def solve_checked(s, turning=False):
    t = .5 if turning else deadline
    out = integrate(s,4096,t,turning)
    coarse = integrate(s,1024,t,turning)
    assert max(abs(x-y) for x,y in zip(out,coarse)) < 1.e-9
    return out


def root_check():
    # Rational x for which sqrt(1-x) is rational. Verify the Taylor
    # inequalities exactly, using each sample as its own upper endpoint.
    for n in range(1,101):
        r = F(n,100)
        x = 1-r*r
        rem = 1-r-x/2-x*x/8
        assert x**3/16 <= rem <= x**3/(16*r**5)


def certificate():
    """Outward rational bounds at both ends of the example in section 4."""
    B0 = F(501,500)
    tf = F(7,10)
    area = weight/2
    # A common upper bound on H_in and F(log B/3), since B^(4/3) <= B^2.
    fmax = F(861,10**6)
    assert fmax**2 > (1+3*F(2,5)**2*B0**2)/2_000_000
    assert 3*fmax*tf < 1-1/B0
    ml, Mu = F(865447,10**6), F(1118482,10**6)
    assert ml**2 < 1-B0**2/4 and Mu**2 > 1+B0**2/4
    assert ml/B0 > F('0.8637') and tf*ml/B0 > F(1,2)
    gain_min = (1-tf**2)*area/Mu
    C = B0**2*area  # alpha equals C for L=1/2 and q=1.
    assert gain_min > F('0.0777') and C/ml < F('0.1978')
    assert 2*gain_min**2-(B0**2-1) > F('0.00808')
    dq_per_s2 = B0**2/(ml*(1+ml))
    dx_per_s2 = fmax/2*(dq_per_s2+(B0**2-1)/(2*ml))
    assert C*(6*dx_per_s2+(1+C/ml)*dq_per_s2)/(1-C) < F('0.1542')
    # Larger input, s = 2. Here z stays above or equal to 3/4 through t=1/2.
    m1 = F('0.53407')
    assert m1**2 < 1-4*B0**2*F(3,4)**6
    first = B0/(8*m1)
    assert first < F('0.235') and 4*F(8,9)**6*F(3,4)**2 > 1
    assert first+2/(4*16*F(3,4)**7) < F('0.469')
    assert F('0.133')**2 < 2*(F(2,3)*F('0.142'))**2


def main():
    root_check()
    certificate()
    print("100 rational root checks passed")
    print("Rational bounds passed for the operating range, gain bias and clock turn")
    print("Initial H %.10f   pulse area %.10f" % (H_in,I))
    print("Uniform bounds for |s| <= 0.5 through t=0.7")
    print("Tdot >= %.8f   gain [%.8f, %.8f]   loss/s^2 >= %.8f" % safe(.5)[:4])
    print("Gain bias at most %.8f s^2" % (safe(.5)[4]/.25))
    J0, _, _, _ = solve_checked(0.)
    print("Linear gain %.10f" % J0)
    print("   s       gain    gain bias/s^2   min Tdot   final Q    work/s^2")
    for s in (.5,.25,.125,.0625,.03125):
        m,lo,hi,loss,err = safe(s)
        J,Q,mindot,W = solve_checked(s)
        assert m <= mindot and lo <= J <= hi
        assert q*q-Q*Q >= loss*s*s and abs(J-J0) <= err
        print("%7.5f %.9f  %.9f   %.8f  %.8f  %.9f" %
              (s,J,(J-J0)/s**2,mindot,Q,W/s**2))
    T1,T2,t1,stop = stall()
    tc,Tc,Qc,Qdot = solve_checked(2.,True)
    assert T1 < Tc < T2 and tc < stop and abs(Qc) < 1.e-11 and Qdot < 0
    print("s=2    t1 <= %.8f   stop by %.8f" % (t1,stop))
    print("Turn   t %.9f   T %.9f   Qdot %.9f" % (tc,Tc,Qdot))
    print("Friedmann and work residuals < 1e-10 on grid")
    print("Reported observables agree within 1e-9 at 1024 and 4096 steps")


if __name__ == "__main__":
    main()
