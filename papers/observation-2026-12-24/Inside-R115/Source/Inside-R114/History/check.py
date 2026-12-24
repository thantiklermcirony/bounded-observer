"""R114 History. Exact rational inequalities. No external data or packages."""
from fractions import Fraction as Q
from math import comb, factorial, prod

if not __debug__:
    raise RuntimeError("Enable assertions.")

W, w1 = Q(23, 200), Q(1, 20)
load = Q(1, 4096)
cap = Q("2.23")
R = Q(1, 16*107)
marks = 24
bits = 288


def upper(x, places=3):
    e = 0
    while x < 1:
        e -= 1
        x *= 10
    while x >= 10:
        e += 1
        x /= 10
    v = -((-x.numerator * 10**places)//x.denominator)
    return f"{v//(10**places)}.{v%(10**places):0{places}d}e{e}"


def material():
    h1, h2 = 1/w1, 1/W
    J, A = h1*h1+h2*h2, 1-2*load
    assert A-2*load*(J+2*h2) > 0
    assert 3*A-2*load*(Q(34,3)*J+4*h2) > 0
    assert 4*load*(h1+h2+J)/A < Q(".493")
    # Finite example with unequal mesh cells. Check the compressed continuation.
    mesh = [Q(0), W/19, W/7, W/2, W]
    for j in range(-100, 200):
        s = W*j/97
        rates = []
        for i in range(1, len(mesh)):
            y = max(0, mesh[i]-s)
            x = max(0, mesh[i-1]-s) if i > 1 else 0
            assert y >= x >= 0
            rates.append((y*y-x*x, 2*(y-x), 2*(int(y>0)-int(x>0))))
        y = max(0, W-s)
        assert tuple(map(sum, zip(*rates))) == (y*y, 2*y, 2*int(y>0))
    # exp(W) via the geometric upper bound on the Taylor tail after order 8.
    expw = sum(W**j/factorial(j) for j in range(9))+2*W**9/factorial(9)
    assert expw/Q(".482") < Q("2.33")
    h = W/92
    assert h == Q(1,800)
    err = Q("2.33")*3*h/2 + 2*W*W*Q("1e-10")/h**3
    assert err < Q(".00573") and err*Q(".484") < Q(".00278")
    assert 93*Q("1.5e-11") < Q("1.4e-9")
    print("92 cells: inverse expansion absolute error <=", err)
    print("92 cells: expansion relative error <=", err*Q(".484"))


def jet():
    for k in range(5):
        b = Q((k+1)*(k+2), 2*(k+4))
        coeff = [3*comb(k+3, 3)*sum(Q((-1)**(k+1-j)*comb(k,j-1), j**3)
                 for j in range(i,k+2)) for i in range(1,k+2)]
        c = sum(abs(x) for x in coeff)
        # Set h=1. H for r(s)=s^j, then apply the estimator to H differences.
        for j in range(k+2):
            H = [Q(2*i**(j+3), (j+1)*(j+2)*(j+3)) for i in range(k+2)]
            value = sum(a*(d-e) for a,d,e in zip(coeff,H[1:],H))
            assert value == (0 if j < k else factorial(j)*(1 if j == k else b))
        print(f"k={k} bias coefficient {b} noise coefficient {c}")
    assert c == Q(9688,75)
    noise = c*W**2*Q("1e-10")/Q(".009")**7
    assert 35716 < noise < 35717 and noise/2**28 < Q(".000134")
    # Bump psi(t)=t^7 (1-t)^9, zero above one. The first three moments vanish.
    for i in range(3):
        assert sum(Q((-1)**j*comb(9,j)*(j+7)*(j+6)*(j+5), i+j+5)
                   for j in range(10)) == 0
    assert Q("1e-9")*2**9*16**4 < Q(".034")


def packet():
    # The scaled R113 packet at 288 bits. The phase and energy errors are separate.
    d, m = 2**bits, 2**(bits-5)
    factor = 2**(bits-36)
    n = d-m
    b = 1+Q(1, 2**65*factor**2)
    x, a = Q("3.14")*Q("7.5e-11")/factor, Q("2.30e-10")/factor
    assert b*(1-x*x/2+x**4/24) < 1
    assert 1+a*a/(2*(1-a*a/12)) < b
    assert n*n*(1-1/b**2) < 256
    ch = sum((n*a)**(2*j)/factorial(2*j) for j in range(25))
    tail = Q(16**66,factorial(66))/(1-Q(256,67*68))
    p = Q(2*d,m)/ch**2 + 24*tail
    assert p < Q("1.5e-11")
    assert (marks+2)*p < Q("3.9e-10")
    print("26 registers: failure <=", upper((marks+2)*p))
    return Q("1e-10")/factor


def analytic():
    # Bounds on the complex continuation of the launch branch.
    eta, q2, mu, kappa = 12, Q(1,96), Q(1,1000), Q(3,2)
    ha0, hb0, xi = Q(607,1920), Q(1,12), Q(1,20000)
    p2 = Q(1,36)-mu/3+4*(ha0+hb0)*xi/3
    assert p2 < Q(".167")**2 and 3*p2 < Q(".083")
    assert ha0+2*hb0-xi > Q(".482") and ha0+2*hb0+xi < Q(".484")
    assert ha0+Q(".01") < Q(".327") and hb0+xi+Q(".01") < Q(".094")
    th = Q(".45")
    assert Q(".482")-Q(".03") > th and 1/th < cap
    a,b,z,f,fmin = map(Q, (".27",".354",".187",".354",".313"))
    assert Q(1,3)+Q(".02") < b and Q(1,3)-Q(".02") > fmin
    assert Q(1,6)+Q(".02") < z
    m = Q(".187")
    v,t = Q("1.3"), Q(".3")
    K, G = Q(".083")*v*v, b*Q(".083")*t*t
    D = eta*a*G
    P = m/(1-D)
    assert D < Q(".009") and P < Q(".19")
    Y2 = q2*(z/fmin)**2
    # u+u' is bounded by |u|+|u'| on the early polynomial branch.
    material = mu*(1+load*(2+sum((1+R/w)**2+2*(1+R/w)/w for w in (w1,W))))
    sources = [(Q(1,5)+f*q2)*a, f*G, D*P*P]
    H = Q(".327")
    rates = [2*H*a/th,2*H*b/th,z,P*f/th,
             m+f*(Y2+K+G+q2*a)/(2*th)]
    gravity = H+kappa*(max(sources)+z*material/2)/th
    wave = max(107*v/th, (1+P/th)*v+(1+eta*a*P*P/fmin)*b*107*t/th)
    assert max(rates)*R < Q(".02") and gravity*R < Q(".01") and wave*R < t
    print("complex displacement: ordinary, expansion, wave <=",
          *(upper(R*x) for x in (max(rates),gravity,wave)))


def interpolation(delta):
    a, b = Q(1,100), Q(1,200)
    tail = cap/(1-b)*((a+b)/(1-a))**marks
    leaf = 3*W*W*delta*(marks/(a*R))**3
    noise = leaf*Q((3*marks)**(marks-1), factorial(marks-1))
    errors = []
    for k in range(5):
        e = (tail+noise)*comb(k+3,3)*factorial(k)/(b*R)**k
        errors.append(e)
        assert e < Q("6e-19")
        print(f"r derivative {k} error <=", upper(e))
    # Laurent polynomials in r, r', ... under the operation r^-1 d/ds.
    terms = {(-1,0,0,0,0):1}
    bounds = [Q(2)]+[cap*factorial(i)/R**i+1 for i in range(1,5)]
    for k in range(1,6):
        err, new = 0, {}
        for exps, coef in terms.items():
            size = abs(coef)*prod(b**j for b,j in zip(bounds,exps))
            err += size*sum(abs(j)*e/b for j,e,b in zip(exps,errors,bounds))
            if k == 5:
                continue
            for i,j in enumerate(exps):
                if not j:
                    continue
                key = list(exps)
                key[0] -= 1
                key[i] -= 1
                key[i+1] += 1
                key = tuple(key)
                new[key] = new.get(key,0)+coef*j
        terms = new
        print(f"s proper-time derivative {k} error <=", upper(err))
        assert err < Q("1e-18")


if __name__ == "__main__":
    material()
    jet()
    analytic()
    interpolation(packet())
    print("PASS")
