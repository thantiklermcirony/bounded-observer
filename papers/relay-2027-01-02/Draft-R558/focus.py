"""R558. Exact rational checks for Focus.md. Python 3.10+, standard library."""
from fractions import Fraction as F
from math import comb, factorial, isqrt, lcm


def require(test, why):
    if not test:
        raise ArithmeticError(why)


def up(x, n=9):
    scale = 10**n
    i = -(-x.numerator * scale // x.denominator)
    return f"{i // scale}.{i % scale:0{n}d}"


def root(x):
    """Upper square root within 10^-16."""
    scale = 10**16
    return F(1+isqrt(x.numerator*scale**2//x.denominator), scale)


def atan(k, n):
    return sum(F((-1)**i, (2*i+1)*k**(2*i+1)) for i in range(n))


# Machin's formula and the alternating series test.
PI_LO = 16*atan(5, 16) - 4*atan(239, 5)
PI_HI = 16*atan(5, 17) - 4*atan(239, 4)
NORMAL = F(comb(12, 6), 2**12)
Y, ORDER = 40, 280


def current():
    """Derivatives of the signed crossing flux with 4/(pi^2 NORMAL) removed."""
    den = lcm(*range(1, 2*(ORDER+6)+2, 2))
    # Laurent coefficients of cos(theta)^6, times 64.
    coeffs = {2*j-6:comb(6,j) for j in range(7)}
    moments = []
    for n in range(ORDER):
        value = sum(c * (1 if j%4 in (0, 1) else -1) * (den//(2*j+1))
                    for j, c in coeffs.items())
        moments.append(F(value, den * 2**(6+n)))
        # Multiply by (e^-i theta - e^i theta) with factor 1/2 deferred.
        coeffs = {j: coeffs.get(j+1, 0)-coeffs.get(j-1, 0)
                  for j in range(-7-n,8+n)}
    return [sum(comb(n,j)*(-1)**j*moments[j]*moments[n-j]
                for j in range(n+1)) if n%2 == 0 else F(0)
            for n in range(ORDER)]


def primitive(uv, y, weight):
    """Integral of y^weight times the integrated Taylor current, unnormalized."""
    ans = F(0)
    for n in reversed(range(0, ORDER, 2)):
        ans = y*y*ans + uv[n] / (factorial(n+1)*(n+2+weight))
    return ans*y**(2+weight)


def free_bounds():
    require(PI_LO > F(314, 100) and PI_HI < F(22, 7), "pi enclosure")
    require(240**2 <= 51**2*10*PI_LO**2*NORMAL, "integration by parts")
    re = F(2**ORDER*Y**(ORDER+1), factorial(ORDER+1))
    require(re < F(1,10**25), "uniform Taylor error")
    uv = current()

    def area(x, y, w):
        h = primitive(uv, y, w) - primitive(uv, x, w)
        pi = PI_HI if h >= 0 else PI_LO
        mass = (y**(w+1)-x**(w+1))/(w+1)
        return mass*(F(1,2)+re) - 4*h/(pi**2*NORMAL)

    # Cauchy-Schwarz on intervals. Shorter cells near the focus.
    grid = [F(j,4) for j in range(41)] + [F(j) for j in range(11,Y+1)]
    integral = sum(root((y-x)*area(x,y,0)) for x,y in zip(grid,grid[1:]))
    integral += 34*root(F(1,Y**3))
    moment = (area(F(0), F(Y), 1)+F(51**2,3*Y**3))/2
    print("line integral <= ", up(integral), "  half weighted moment <= ", up(moment))
    return integral, moment


def finite_bounds():
    first = 64
    integral, moment = free_bounds()
    # Seed estimate for |x|>=J, J>=64. Terms below use J=64 monotonicity.
    require(1440**2 <= 800**2*2*PI_LO**2*NORMAL*(1-F(36,first**2))**6,
            "truncated focus")
    require(1600**2 <= 450**2*13, "norm of discarded tail")
    require(F(1,2)+F(1,48)/(1-F(1,80)) < F(525,1000), "sinh(1/2)")
    require(15*F(3,2)*first**7*8*F(3,8)**48 < 50, "boundary integral")
    require(500*4000 <= first**3*8, "total path error")
    i, m = F(184,100), F(43,100)
    rho, sigma = F(17,100), F(3,100)
    require(integral+F(25,4000*first**2) < i, "finite integral")
    require(moment+F(200,4000*first) < m, "finite moment")
    require(51*root(F(1,10**5))+F(1,4000*8) < rho, "late tail")
    require(51*root(F(1,20**5))+F(1,4000*8) < sigma, "start tail")
    print("J x finite integral <=", up(i), "  J^2 x finite moment <=", up(m))
    return i, m, rho, sigma


def readout_bounds():
    i, m, rho, sigma = finite_bounds()
    d, H, link = F(606,100), F(51,10), F(55,100)
    require(4+2*link == H and
            max(8+2*link**2+link, 4+link**2+2*link*F(17,4)) <= (d/2)**2,
            "contact coupling")
    for r, ce, cr in [(1,94,63), (600,11240000,11210000)]:
        b2, b4 = (root(F(sum(comb(r,j)*j**n for j in range(r+1)), 2**r))
                  for n in (2,4))
        # Every positive inverse power of J is maximal at 64.
        a = d*i*b2
        b = d*(2*H*m+5*rho**2/64**3)*b2 + d*d*i*i*b4/2
        e = rho**2/64**3+b+2*rho*a/(64*8)+a*a/2+sigma/8
        readiness = (a+(rho+root(F(2))*sigma)/(64*8))**2
        require(e < ce and readiness < cr, "readout risk")
        print(f"r={r}  J^2 x event error <=", up(e,5),
              "  J^2 x unreadiness <=", up(readiness,5))


def vote(p, upper):
    a, b = p.numerator, p.denominator
    require(0 <= a <= b, "probability domain")
    domain = range(150,601) if upper else range(150)
    return F(sum(comb(600,k)*a**k*(b-a)**(600-k) for k in domain), b**600)


def trials():
    lo, hi = F(19435,100000), F(30682,100000)
    ideal = vote(lo,True), vote(hi,False)
    print("ideal vote 35, 36 <=", *(up(x) for x in ideal))
    for j, strict, goal in [(64,False,31), (132,False,3), (1000,True,39)]:
        pad = F(94,j**2)
        extra = 600*F(63,j*j) if strict else 0
        risk = vote(lo+pad,True)+extra, vote(hi-pad,False)+extra
        if j==132:
            require(lo+pad < F(1,5) and hi-pad > F(3,10), "single pair")
        require(max(risk)<F(goal,1000), "independent vote risk")
        print(f"independent J={j}  sites={68*j}  strict={strict}  35, 36 <=",
              *(up(x) for x in risk))
    j = 16000
    risk = [x+F(11240000,j*j) for x in ideal]
    require(max(risk)<F(45,1000), "shared vote risk")
    print(f"shared J={j}  sites={68*j}  strict=True  35, 36 <=", *(up(x) for x in risk))
    pad = F(94,64**2)+F(3,1000)
    fresh = max(vote(lo+pad,True),vote(hi-pad,False))
    common = max(risk)+F(5,1000)
    require(max(fresh,common)<F(5,100), "preparation tolerance")
    print("including preparation tolerances, independent and shared <=",
          up(fresh),up(common))


if __name__ == "__main__":
    readout_bounds()
    trials()
