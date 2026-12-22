"""Exact independent checks of Curvature.md, sections 3-6. Python standard library."""
from fractions import Fraction as Q
from math import factorial

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

PI_UP = Q(22, 7)
ELL = Q(1, 16)
R = Q(5, 4)
RHO = Q(528, 1000)
E_MIX = Q(134, 1000)
FMAX = Q(5, 8)


def rounded(value, up=False, places=12):
    """Outward rounding, retaining the direction even for negative values."""
    units = 10**places
    n = -((-value * units) // 1) if up else (value * units) // 1
    assert (n >= value * units) if up else (n <= value * units)
    sign = "-" if n < 0 else ""
    return sign + str(abs(n) // units) + "." + str(abs(n) % units).zfill(places)


def bessel(m2, z, last):
    # 216*pi times the interior massive tail magnitude, through z^last.
    assert 0 <= z <= 4
    return 27*m2*sum((-z/4)**n/(factorial(n)*factorial(n+1))
                     for n in range(last+1))


def primitive(t):
    # On cell endpoints only. Reflection pairs each ramp with its complement.
    assert t in [j*ELL for j in range(9)]
    return max(0, min(1, (t-Q(1, 40))/Q(9, 20)))


def past(c):
    # Integral of c-s over the earlier part of the two windows.
    return sum(((c-left)**2 - (c-min(c, left+Q(1, 2)))**2)/2
               for left in (0, 1) if c > left)


def cells_for(m, cap):
    m2 = m*m
    beta = 1/m2
    for i in (0, 1):
        k = E_MIX+beta*Q(5475, 10000)/(6**i)
        for j in range(8):
            left, end = i+j*ELL, i+(j+1)*ELL
            weight = primitive(end-i)-primitive(left-i)
            assert weight == (Q(1, 12) if j in (0, 7) else Q(5, 36))
            vmin = bessel(m2, m2*(3-left)**2, 3)
            vmax = bessel(m2, m2*((3-end)**2-R**2), 2)
            den = vmin-cap*k
            assert 0 < den < vmin < vmax
            delay = past(end)
            probe = Q(123, 100)*delay
            signal = 1/(1-cap**2*delay*(beta+probe))
            assert 1 < signal < 2
            chi = probe*cap*signal
            p = 1+delay*cap*chi
            lo = weight*(2-signal)*(1-E_MIX*cap/den)/vmax
            hi = weight*p/den
            ratio = cap*k/den if i == 0 else Q(0)
            force = chi*(1+ratio)/(2-signal) + beta*min(cap, FMAX/den)
            assert 0 < lo <= hi and ratio >= 0 and force > 0
            yield dict(window=i, l=left, t=end, w=weight, r=ratio, B=force,
                       lo=lo, hi=hi, mid=(lo+hi)/2, rad=(hi-lo)/2,
                       chi=chi, p=p, spill=hi*cap*k/vmin if i == 0 else Q(0))


def frozen_endpoints(cells, m, cap):
    # Independent free-source upper and velocity-projection lower checks from Price.
    projection = []
    norms = []
    spill = RHO*sum(c["spill"] for c in cells)
    scatter = RHO*sum(c["hi"]*(c["chi"]+cap*c["p"]/m**2) for c in cells)
    phi2 = 4*PI_UP*R**3*8/105
    assert phi2 < Q(137, 100)**2
    for win in (0, 1):
        group = [c for c in cells if c["window"] == win]
        assert len(group)==8 and sum(c["w"] for c in group)==1
        norms.append(RHO*sum(c["hi"] for c in group)+win*spill)
        vmin = bessel(m*m, m*m*(3-win)**2, 3)
        v = (1-Q(56, 100)/R**2)*sum(c["lo"] for c in group)
        v -= Q(18, 1000)*(3/R**2+m*m/2)/vmin
        v -= win*Q(137, 100)*spill
        assert v > 0
        projection.append(v)
    lo = sum(v*v for v in projection)/(2*phi2)
    hi = (scatter**2+sum(v*v for v in norms))/2
    return lo, hi


def ordered_form(cells, beta, vector):
    # Sum only causal pairs. The same-cell triangle has weight one half.
    # The positive instantaneous term uses integral a^2 >= (integral a)^2 / ELL.
    positive = beta/(2*ELL)*sum(x*x for x in vector)
    negative = Q(0)
    for i, new in enumerate(cells):
        for j, old in enumerate(cells[:i+1]):
            assert old["l"] <= new["l"]
            delay = new["t"]-old["l"]
            # The upper limit t_* minus t' in the free energy integral,
            # less the final multiplier 3+t_*, gives -(3+t').
            time = Q(9, 2)-(Q(3, 2)-new["t"])
            common = old["r"] if old["window"] != new["window"] else 1
            coeff = (time+delay)*common+time*new["B"]*old["B"]
            assert coeff >= 0
            negative += vector[i]*vector[j]*coeff/(2 if i==j else 1)
    return positive, negative


def certify(m, cap, limits):
    cells = list(cells_for(m, cap))
    e0min,e0max = frozen_endpoints(cells,m,cap)
    print("Mass",m)
    print("Frozen E0 bracket", rounded(e0min), rounded(e0max,True))
    if m == Q(1, 2):
        assert e0min > Q(".004707")
    else:
        assert e0max < Q(".004514")
    beta = 1/m**2
    mid = [c["mid"] for c in cells]
    rad = [c["rad"] for c in cells]

    def form(x):
        plus,minus = ordered_form(cells,beta,x)
        return plus-minus

    centre = form(mid)
    remainder = ordered_form(cells,beta,rad)[1]
    linear = Q(0)
    separable = Q(0)
    for i,r in enumerate(rad):
        # Exact central difference of a quadratic gives (2 D p)_i.
        left,right = mid.copy(),mid.copy()
        left[i] -= r
        right[i] += r
        grad = (form(right)-form(left))/(2*r)
        linear += r*abs(grad)
        # Optionally keep the nonnegative 8 beta e_i^2 on each coordinate.
        best = min(r,abs(grad)/(16*beta))
        separable += best*abs(grad)-8*beta*best**2
    lower = centre-linear-remainder
    tighter = centre-separable-remainder
    assert centre > limits[0] and linear < limits[1] and remainder < limits[2]
    assert tighter >= lower > limits[3] and 3*lower/(4*PI_UP)>limits[4]
    print("Centre lower",rounded(centre))
    print("Linear and remainder upper",rounded(linear,True),rounded(remainder,True))
    print("J_star / ||rho||^2 lower", rounded(lower))
    print("J_star lower",rounded(3*lower/(4*PI_UP)))
    print("J_star lower keeping diagonal",rounded(3*tighter/(4*PI_UP)))


# First insertion and the inverse product of endpoint scale factors.
# With a midpoint weight 4 lambda / 2, subtract 1-2 lambda from the endpoints.
for c2 in (1,2):
    lam=Q(1+c2,4+c2)
    constant=1-2*lam
    linear=2*lam-constant
    assert (constant,linear)==((Q(1,5),Q(3,5)) if c2==1 else (0,1))
    print("Passive slope squared",c2,"kernel coefficients",constant,linear)

certify(Q(1,2),Q(".135"),list(map(Q,(".0566041",".0091481",".0008608",".04659",".0111"))))
certify(Q(2,3),Q(".095"),list(map(Q,(".0041773",".0015790",".0002577",".00234",".00055"))))
print("Both cubic signs and both frozen-energy tests passed.")
