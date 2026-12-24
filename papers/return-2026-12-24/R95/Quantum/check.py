"""Finite-band quantum checks. Standard library, no network or stored input."""
from math import exp, expm1, fsum, log, log1p, pi, sqrt

if not __debug__:
    raise RuntimeError("Run without -O")

RULES = (((6,8),(7,8),(7,9)), ((7,7),(6,9),(8,8)))
R = 1/4
U = (1-R*R)/2
TOTAL = 0.14607908213801177  # cross-check against the angular sum
LMAX = 16384
NMAX = 480


def recoil(l, z, k, initial):
    # Positive series of the integral of P_l/(1-(k/z)t)^3.
    # initial = integral_{-1}^1 t^l P_l(t) dt by Rodrigues.
    if l > NMAX:
        return 0.
    v = k/z
    term = initial * v**l
    acc = 0.
    for n in range(l,NMAX+1,2):
        acc += (n+1)*(n+2)/2 * term
        term *= v*v*(n+1)*(n+2)/((n+2-l)*(n+l+3))
    return R**4*acc/(2*z**3)


def power(x, y):
    z = 1-x-y
    k = sqrt(z*z-R*R)
    t = 1-(x+y-U)/(x*y)
    assert abs(t)<1 and k/z<.824
    angles = (t,-(x+y*t)/k,-(y+x*t)/k)
    before, now = (0.,)*3,(1.,)*3
    J = 2.
    values = []
    for l in range(LMAX+1):
        w = recoil(l,z,k,J)
        if l==0:
            assert abs(w-z)<1e-13
        elif l==1:
            assert abs(w-k)<1e-13
        else:
            p = x*x+y*y+w*w+2*(x*y*now[0]+x*w*now[1]+y*w*now[2])
            assert p > -1.e-13
            values.append(p*2*(2*l+1)/((l-1)*l*(l+1)*(l+2)))
        before, now = now, tuple(((2*l+1)*a*f-l*g)/(l+1)
                                 for a,f,g in zip(angles,now,before))
        J *= (l+1)/(2*l+3)
    return values


def contrasts():
    # Leading trace-distance coefficients. No interval arithmetic is claimed.
    p, moments = [], []
    for law in RULES:
        events = [power(x/25,y/25) for x,y in law]
        p.append([fsum(x)/3 for x in zip(*events)])
        moments.append(fsum(fsum(ev)**2 for ev in events)/3)
        print("event angular sums", " ".join(f"{fsum(a):.10f}" for a in events))
    a,b = p
    for l in (2,3,4,5):
        print(f"l={l}    A={a[l-2]:.12f}  B={b[l-2]:.12f}  difference={a[l-2]-b[l-2]:+.12f}")
    assert abs(a[0]-.08815872331535395)<1e-13
    assert abs(b[0]-.0882703843022894)<1e-13
    # p_l <= 2(2l+1)/[(l-1)l(l+1)(l+2)]. The sum telescopes.
    tail = 1/(LMAX*(LMAX+1))+1/((LMAX+1)*(LMAX+2))
    assert all(0 < TOTAL-fsum(z) < tail for z in p)
    print(f"through l={LMAX}    A={fsum(a):.12f}  B={fsum(b):.12f}  angular tail <= {tail:.3e}")
    delta = [i-j for i,j in zip(a,b)]
    angular = fsum(map(abs,delta))/2
    gain = sqrt(.5*fsum(v*v/(2*l+1) for l,v in enumerate(delta,2)))
    assert abs(delta[0])<angular and gain<=sqrt(6/35)*(angular+tail)
    print(f"leading D / beta through l={LMAX}: count modes {angular:.10f}, coherent {angular+gain:.10f}")
    print(f"tail bounds on coefficients: {tail:.3e}, {tail*(1+sqrt(2/(2*LMAX+3))):.3e}")
    count = abs(moments[0]-moments[1])
    assert count>2*tail
    print(f"leading D_count / beta^2 = {count:.10f} (truncation <= {2*tail:.3e})")
    hell=.5*fsum((sqrt(x)-sqrt(y))**2 for x,y in zip(a,b))
    assert hell>tail
    print(f"affinity loss coefficient through l={LMAX}: {hell:.12e}, tail <= {tail:.3e}")
    return angular,angular+gain,count,hell,tail


def scales(dn,dc,count,hell,tail):
    G,c,h,eV = 6.67430e-11,299792458.,6.62607015e-34,1.602176634e-19
    mp=sqrt(h*c/(2*pi*G))
    span=log(365.25*86400*1.e6)
    print(f"unreduced Planck mass {mp:.7e} kg, log bandwidth {span:.6f}")
    for wn in (48,144):
        M=h*wn*100/c
        beta=2/pi*(M/mp)**2*span
        vmax=beta*(1-R*R)**2/2
        print(f"{wn} cm^-1: M={M:.6e} kg, Mc^2={M*c*c/eV:.8e} eV")
        print(f"  beta={beta:.6e}  mean number={beta*TOTAL:.6e}  single-event cap={vmax:.6e}")
        print(f"  1 kpc strain norm cap={4*G*M/(3.086e19*c*c)*(1-R*R)/sqrt(2):.6e}")
        print(f"  D: fixed template cap={sqrt(-expm1(-4*vmax)):.6e}, isotropic number+angle ~{dn*beta:.6e}, coherent ~{dc*beta:.6e}")
        print(f"  D count only ~{count*beta**2:.6e}, coherent expansion remainder <= {6*vmax**1.5:.6e}")
        print(f"  independent 1 kg in parent masses: mean band count={beta*TOTAL/M:.6e}")
        print(f"  independent 1 kg in photon mass equivalents: universal mean count cap={4/pi*span*.64*M/mp**2:.6e}")
        print(f"  independent 1 kg in photon mass equivalents: mean at mean photon yield={beta*TOTAL/(.6*M):.6e}")
        # The exact thresholds use log1p to avoid rounding the affinity to 1.
        lower=log(.75)/(2*log1p(-beta*(hell+tail)-1.5*vmax*vmax))
        upper=log(.5)/log1p(-beta*hell+vmax*vmax)
        assert 0<lower<upper
        print(f"  75% success: necessary n~{lower:.6e}, sufficient n~{upper:.6e}")
        print(f"  parent kg ~[{M*lower:.6e},{M*upper:.6e}]")


def tests():
    # Uniform signed-axis displacement in disjoint 5- or 7-dimensional
    # mode sets. Resolve odd/even states exactly at all orders.
    for t in (1.e-3, .01, .1, .5, 1.):
        # The even block on vacuum and two uniform non-vacuum even modes
        # has determinant zero. Its two other eigenvalues have opposite signs.
        s=1/5+1/7
        lead=t*(1+sqrt(.5*s))
        vacuum=exp(-t)
        odd=-expm1(-2*t)/2
        even=expm1(-t)**2/2
        exact=odd+even*(1-s/2)+.5*sqrt((even*s)**2+4*vacuum*even*s)
        assert abs(lead-exact)<=6*t**1.5
        assert exact>=1-vacuum and exact<=1
        assert 1-(1+t)*exp(-t)<=t*t/2+1e-15
        assert exp(-t)*sqrt(max(0.,exp(t)-1-t))<=t/sqrt(2)+1e-13
    print("PASS signed-axis coherent-state examples and Poisson bounds")


if __name__=="__main__":
    scales(*contrasts())
    tests()
