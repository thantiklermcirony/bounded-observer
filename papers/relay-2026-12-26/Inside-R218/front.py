"""Two independent retarded kernel calculations for Front.md. Standard library."""
from fractions import Fraction as F
from math import factorial, fsum, pi

# Formal power series ascending in reciprocal Laplace frequency.
# Keep one extra coefficient for the divided exponent.
N = 36


def poly(a=0, b=0):
    return [F(a), F(0), F(b)] + [F(0)] * (N-1)


def linear(x, y, s=1, t=1):
    return [s*u+t*v for u, v in zip(x, y)]


def multiply(x, y):
    return [sum(x[i]*y[n-i] for i in range(n+1)) for n in range(len(x))]


def quotient(x, y):
    out = []
    for n, v in enumerate(x):
        out.append((v-sum(out[i]*y[n-i] for i in range(n)))/y[0])
    return out


def root(x, constant):
    assert constant > 0 and constant**2 == x[0]
    out = [constant]
    for n in range(1, len(x)):
        out.append((x[n]-sum(out[i]*out[n-i] for i in range(1,n)))/(2*constant))
    assert multiply(out, out) == x
    return out


def exponential(x):
    assert x[0] == 0
    out = [F(1)]
    for n in range(1, len(x)):
        out.append(sum(i*x[i]*out[n-i] for i in range(1,n+1))/n)
    return out


def coefficients(a, b, ms, mf, g, r):
    # Projector and analytic exponent from the radial resolvent, eq. (3).
    a, b, ms, mf, g, r = map(F, (a, b, ms, mf, g, r))
    x = poly(1/a**2, ms/a**2)
    y = poly(1/b**2, mf/b**2)
    z = poly(0, -g/(a*b))
    d = linear(x,y,1,-1)
    gap = root(linear(multiply(d,d), multiply(z,z), 1, 4), d[0])
    s = linear(linear(x,y), gap, F(1,2), F(1,2))
    f = linear(s, gap, 1, -1)
    wf = quotient(linear(s,x,1,-1), gap)
    ws = linear(poly(1), wf, 1, -1)

    def generate(w, eigenvalue, speed):
        exponent = [-r*t for t in root(eigenvalue, 1/speed)[1:]]
        return multiply(w[:-1], exponential(exponent))

    hs, hf = generate(ws,s,a), generate(wf,f,b)
    assert all(isinstance(t,F) for t in hs+hf)
    assert hs[0] == 1 and hs[1] == -r*ms/(2*a)
    assert hf[:4] == [0]*4
    assert hf[4] == g**2*a**2*b**2/(b**2-a**2)**2
    assert hf[5] == -r*mf*hf[4]/(2*b)
    return hs, hf


def regular(coeffs, a, b, r, t):
    # The atom is checked separately above, never sampled pointwise.
    terms = []
    for h, c in zip(coeffs, (a,b)):
        tau = t-r/c
        if tau > 0:
            terms.extend(float(x)*tau**n/factorial(n) for n,x in enumerate(h[1:]))
    return fsum(terms)/(4*pi*a*a*r)


def massive(z, order):
    # Sum H_(order+1), z = -eta*D/4.
    s = term = 1.
    for j in range(1, 24):
        term *= z/(j*(order+j-1))
        s += term
        if abs(term) < 1e-20:
            break
    return s


def visits(a, b, ms, mf, g, r, t, panels=1024):
    # Integrate equation (2) in u with composite Simpson quadrature.
    assert panels % 2 == 0
    if t <= r/b:
        return 0.
    q = b*b-a*a
    v = r/t
    span = min(1., (b-v)*(b+v)/q)
    direct = 0.
    if t > r/a:
        direct = -ms*massive(-ms*(t*t-(r/a)**2)/4,2)/(8*pi*a**3)

    def integrand(i):
        w = span*i/panels
        u = 1-w
        c2 = b*b-q*w
        eta = w*ms+u*mf
        D = max(0., t*t-r*r/c2)
        P = g*g*w*D/(32*pi*c2**1.5)
        total = 0.
        for m in range(1,12):
            total += P*massive(-eta*D/4, 2*m)
            P *= g*g*u*w*D*D/(16*m*(m+1)*(2*m)*(2*m+1))
            if abs(P) < 1e-28:
                break
        return total

    s = fsum((4 if i%2 else 2)*integrand(i) for i in range(1,panels))
    return direct + span*(s+integrand(0)+integrand(panels))/(3*panels)

def check():
    cases = [(1,2,2,2,1,1), (.75,1.5,3,1.25,-1.5,.5),
             (1.5,2,1.25,2.5,.5,1.5)]
    checked = 0
    for a,b,ms,mf,g,r in cases:
        coeffs = coefficients(a,b,ms,mf,g,r)
        assert coeffs == coefficients(a,b,ms,mf,-g,r)
        assert not any(coefficients(a,b,ms,mf,0,r)[1])
        print("a=%g b=%g ms=%g mf=%g g=%g r=%g"%(a,b,ms,mf,g,r))
        print("h_s[1], h_f[4], h_f[5] =", coeffs[0][1], *coeffs[1][4:6])
        start, gap = r/b, r/a-r/b
        for fraction in (-.01, .001, .01, .125, .25, .5, .75, .99, .999, 1.01, 1.5):
            t = start + gap*fraction
            via_series = regular(coeffs,a,b,r,t)
            via_integral = visits(a,b,ms,mf,g,r,t)
            assert abs(via_integral-via_series) <= 2e-9*abs(via_series), (t,via_integral,via_series)
            if fraction < 0:
                assert via_series == 0
            if 0 < fraction < 1:
                L = g*g*b*b*(t-start)**3/(24*pi*(b*b-a*a)**2*r)
                lower = 1-max(ms,mf)*(t*t-start**2)/8
                assert 0 < lower <= via_series/L <= 1
                if fraction in (.001, .5, .999):
                    print("  t=%.6f  Gss=%.8e  lower=%.6f  Gss/L=%.6f" %
                          (t, via_series, lower, via_series/L))
            checked += 1
    print(checked, "regular trace comparisons passed at relative tolerance 2e-9.")
    print("Exact coefficient checks, sign symmetry and zero mixing checks passed.")


if __name__ == "__main__":
    check()
