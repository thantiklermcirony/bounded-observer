"""Finite reserve tests for Pair. Run python -B Reserve.py, standard library only."""
from fractions import Fraction as Q
from math import comb, factorial

Z, O = Q(0), Q(1)
x = Q(1, 2)
a = [Q(151,315), Z, -Q(1,3), Z, Q(1,9), Z, -Q(1,36), Q(1,144)]


def derivative(coeffs, n):
    for _ in range(n):
        coeffs = [j*c for j,c in enumerate(coeffs) if j]
    return coeffs


def angular(j):
    # E |z|^j with TT angular weight.
    return Q(15,8)*(Q(1,j+1)-Q(2,j+3)+Q(1,j+5))


def kernel():
    # b8(4+u) from the truncated-power expression on 0<=u<=1.
    assert a == [Q(comb(7,j)*sum((-1)**i*comb(8,i)*(4-i)**(7-j)
                                 for i in range(5)), factorial(7)) for j in range(8)]
    assert derivative(a,6) == [-20,35]
    assert [angular(j) for j in range(3)] == [1,Q(5,16),Q(1,7)]
    # Half-sum of -D'_r(r+u) and -D'_r(r-u) as a bivariate polynomial.
    left = {}
    for k,c in enumerate((-3,3,-1)):
        for j,b in enumerate(derivative(a,k+1)):
            for h in range(0,j+1,2):
                key = (k+j-h,h)
                left[key] = left.get(key,Z)+c*b*comb(j,h)
    left = {k:v for k,v in left.items() if v}
    # 4r^5/3 times the independent angular integral 1-(7/4)E|rz+u|.
    right = {(5,0):Q(4,3),(6,0):-Q(7,3)*angular(1)}
    for j,c in enumerate((1,-2,1)):
        h = 2*j+2
        right[6-h,h] = -Q(7,3)*Q(15,8)*c/(h*(h-1))
    assert left == right
    slope = sum(c*x**s for (s,h),c in left.items() if not h)
    assert slope == Q(31,1024)
    assert slope*24 == Q(93,128)
    print("Bivariate retarded derivative and angular energy agree exactly.")
    print("At R/T = 1/2 point cross factor", slope*24, "and -D' =", slope)


def instruments():
    pi_lo, pi_hi = Q(314,100),Q(22,7)
    l_lo, l_hi = Q(45,100),Q(53,100)
    assert pi_lo*Q(98,100)**5/(4*Q(157,100)) > l_lo
    assert pi_hi/(4*Q(149,100)) < l_hi
    for name,F,d,smin,lo,lam in [
        ("Radial", Z,Q(1,20),x,Q(923,1280),x),
        ("Actuator",Q(1,100),Q(1,200),Q(49,100),Q(13017,17920),l_lo)
    ]:
        # All shifts are divided by T. smin is the axial distance lower bound.
        var = F*F/3+2*d*d/3
        self_var = var+angular(2)*F*F/12
        assert self_var < Q(1,24)**2
        upper = x*angular(1)+Q(15,16)*var/smin
        assert upper < Q(16,100)
        assert 1-Q(7,4)*upper == lo
        h = Q(1,100)
        err = Q(7,4)*Q(15,16)*h*h/(3*smin)
        assert err < Q(112,10**6)
        print(name,"cross factor >=",lo,"finite difference loss <=",err)
        contrast = 4*lo*lam/24
        assert contrast > (Q(6,100) if name=="Radial" else Q(54,1000))
        print("  Energy contrast times T/hbar >= %s" % contrast)


def frequency_obstruction():
    # Rough bounds suffice. Bracket 72 log(4/3) by atanh(1/7).
    z = Q(1,7)
    I_lo = 144*(z+z**3/3)
    I_hi = I_lo+144*z**5/(5*(1-z*z))
    pi_lo, pi_hi = Q(314,100),Q(22,7)
    assert Q(207,10) < I_lo < I_hi < Q(208,10)
    # Same labels displace the field by alpha_A+alpha_B.
    mu_sum = Q(1,24)+Q(16,100)
    assert 4*I_lo-40*pi_hi*mu_sum > 57
    k_lo,k_hi = Q(45,100)/(480*pi_hi),Q(53,100)/(480*pi_lo)
    assert k_lo > Q(298,10**6)
    assert 4*k_hi*I_hi < Q(3,100)
    nlo = 57*k_lo
    assert nlo-nlo*nlo/2 > Q(129,1000)**2
    # At most L windows of half-width 1/(10L) in y=omega T.
    pmin = Q(97,100)*(57-Q(256,10))*k_lo
    assert pmin > Q(9,1000)
    assert pmin*(1-pmin) > Q(93,1000)**2
    # Fourier smoothing function b4(2+2t)/b4(2), second moment.
    def at_two(n):
        return Q(sum((-1)**j*comb(4,j)*(2-j)**(3-n)
                     for j in range(3)),factorial(3-n))
    assert -4*at_two(2)/at_two(0) == 12
    assert 12*10**2 < 35**2
    print("Same-label occupation > 57 kappa. Out-of-window one-quantum mass > 0.009.")
    print("Pure point vs continuum distance > 0.129 at exact conservation.")
    print("Approximate lower bound 0.093 - 35 L (delta T / hbar).")

def finite_band():
    # Two finite example modes with one-excitation energies 1 and 2.
    # The target amplitudes are chosen only to test the sector construction.
    from math import sqrt
    from itertools import product
    energies = [0,1,2,3]
    B = 12
    targets, outputs = {},{}
    for a,b in product((-1,1),repeat=2):
        p,q = (a+2*b)/12,(2*a-b)/16
        f = [1,p,q,p*q]
        norm = sqrt(sum(c*c for c in f))
        f = [c/norm for c in f]
        targets[a,b] = f
        v = {}
        for E in range(1,B+1):
            norm = sqrt(sum(c*c for c,e in zip(f,energies) if e<=E))
            for j,(c,e) in enumerate(zip(f,energies)):
                if e<=E:
                    v[j,E-e] = c/norm/sqrt(B)
            weight = sum(c*c for (j,r),c in v.items() if energies[j]+r==E)
            assert abs(weight-1/B) < 1e-12
        outputs[a,b] = v
    count = 0
    for label,f in targets.items():
        for other,g in targets.items():
            if sum(a!=b for a,b in zip(label,other)) != 1:
                continue
            ideal = sum(c*d for c,d in zip(f,g))
            actual = sum(c*outputs[other].get(key,0) for key,c in outputs[label].items())
            bound = sum(e*(c*c+d*d) for e,c,d in zip(energies,f,g))/B
            assert abs(ideal-actual) <= bound
            count += 1
    lower = min(Q(986,1000)*Q(998,1000),1-Q(148,10000))-Q(4,5000)
    assert 8*lower**2 > Q(278,100)**2
    print(count,"two-mode overlap comparisons. Energy sectors preserved.")
    print("Global band B = 5000 E_star retains S > 2.78 under the stated isometry.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    kernel()
    instruments()
    frequency_obstruction()
    finite_band()
