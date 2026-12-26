"""R214. A one-phase specialization of the corrected weak readings.

Python standard library, no input files. The inverse uses only the calibrated
A, phase labels and noisy visible samples. The fine budget includes exact
Gaussian quadrature error. Decimal arithmetic is a numerical replay.
"""

from decimal import Decimal as D, getcontext
from functools import lru_cache
from math import comb, cos, pi

getcontext().prec = 45
ONE = D(1)
ZERO = D(0)
HALF = D("0.5")
T, H = D("0.25"), D("0.01")
S = T + H
N = 36
SAMPLE_ERROR = D("1e-12")
EPS = D("1e-10")
RHO = D("0.3")
assert (2*N-1)*SAMPLE_ERROR + 2*N*RHO**N/(1-RHO) < EPS


def matrix(rows):
    return [[D(x)/100 for x in row] for row in rows]


A = matrix([[100, 3, -4, 2], [3, -90, 8, -6], [-4, 8, -80, 4], [2, -6, 4, -90]])
B = matrix([[100, 8, -6, 4], [8, -80, 6, -10], [-6, 6, -70, 9], [4, -10, 9, -90]])
LAM = D("0.5")
WRONG = D("0.625")
PAIRS = [(0,1), (0,2), (0,3), (1,1), (2,2), (3,3), (1,2), (1,3), (2,3)]
TRUTH = [B[i][j] for i,j in PAIRS] + [LAM]
labels = [(0,0,0)]
labels += [tuple(40*sig*int(i==j) for j in range(3)) for i in range(3) for sig in (-1,1)]
labels += [tuple(40*int(i!=j) for j in range(3)) for i in range(3)]
labels += [(-20,24,12)]
P = [(ONE,)+tuple(D(t)/100 for t in k) for k in labels]
P.append(P[-1])  # repeat the withheld label with a changed coupling


def dot(x, y):
    return sum(a*b for a,b in zip(x,y))


def quadratic(matrix, p):
    return dot(p, [dot(row,p) for row in matrix])


def cheb_table(x):
    q = [ONE, x]
    for _ in range(2,N):
        q.append(2*x*q[-1]-q[-2])
    return q


def node(i):
    x = D(cos((i+0.5)*pi/N))
    for _ in range(4):
        q = cheb_table(x)
        last = 2*x*q[-1]-q[-2]
        x -= last*(1-x*x)/(N*(q[-1]-x*last))
    return x


NODES = [node(i) for i in range(N)]


def poly(coeff, x):
    val = coeff[-1]
    for c in reversed(coeff[:-1]):
        val = val*x+c
    return val


# f''=-f^3, f(0)=1, f'(0)=0. Coefficients in the variable argument squared.
SERIES = [ONE]
for j in range(22):
    cubic = sum(SERIES[i]*SERIES[l]*SERIES[j-i-l]
                for i in range(j+1) for l in range(j-i+1))
    SERIES.append(-cubic/((2*j+2)*(2*j+1)))


def observed(p, index, lam):
    # Forward simulation only. The field v is never sampled.
    a, b = quadratic(A,p), quadratic(B,p)
    freq2 = lam/b
    assert D("0.7") <= a <= 1 and HALF <= freq2 <= D("0.8")
    assert freq2*S*S <= RHO**2
    return [poly(SERIES, freq2*(S*x)**2) + SAMPLE_ERROR*((17*i+3*index)%13-6)/6
            for i,x in enumerate(NODES)]


def interpolant(samples):
    cols = zip(*(cheb_table(x) for x in NODES))
    coeff = [dot(col, samples)*(1 if i==0 else 2)/N for i,col in enumerate(cols)]

    def read(s):
        assert abs(s) <= S
        return dot(coeff, cheb_table(s/S))
    return read


@lru_cache(None)
def gauss(n):
    points = []
    for j in range(n):
        x = D(cos(pi*(j+0.75)/(n+0.5)))
        for _ in range(8):
            a, b = ONE, x
            for k in range(2,n+1):
                a,b = b, ((2*k-1)*x*b-(k-1)*a)/k
            dp = n*(a-x*b)/(1-x*x)
            x -= b/dp
        points.append((x, 2/((1-x*x)*dp*dp)))
    assert abs(sum(w for _,w in points)-2) < D("1e-38")
    return points


KERNEL = [[D(comb(5,j//2)*(-1)**(j//2))*693/512 if j%2==0 else ZERO
           for j in range(11)]]
for _ in range(4):
    KERNEL.append([(i+1)*a for i,a in enumerate(KERNEL[-1][1:])])
L1 = (1,4,14,70,410)
for i in range(1,5):
    c = KERNEL[i]
    sq = sum(2*a*b/(j+k+1) for j,a in enumerate(c) for k,b in enumerate(c) if (j+k)%2==0)
    assert 2*sq < L1[i]**2

# Degree <= 35 + 10 on the inner integral. These weights act on field values.
INNER = [(H*x, [w*poly(c,x)/((-H)**i) for i,c in enumerate(KERNEL)])
         for x,w in gauss(24)]


def smooth(read, s, a):
    vals = [read(s+shift) for shift,_ in INNER]
    pilot = [dot(vals, col) for col in zip(*(w for _,w in INNER))]
    u,u1,u2 = pilot[:3]
    z,z1,z2 = [-a*b for b in pilot[2:]]
    assert D("0.9") < u < D("1.1") and D("0.25") < z < D("1.1")
    return u,u1,u2,z,z1,z2


def weak(p, samples, order, unit_factor=False):
    a = ONE if unit_factor else quadratic(A,p)
    read = interpolant(samples)
    out = [ZERO,ZERO]
    for x,w in gauss(order):
        s = T*x
        y = read(s)
        u,u1,u2,z,z1,z2 = smooth(read,s,a)
        for j,m in enumerate((0,2)):
            # T*theta and its first two s derivatives
            th,dth,ddth = [poly(KERNEL[l],x)/T**l for l in range(2-m,5-m)]
            power = D(m)-HALF
            value = (z/u).sqrt()*u**m
            hu,hz = power*value/u, value/(2*z)
            log1 = power*u1/u-HALF*z1/z
            log2 = power*(u2/u-(u1/u)**2)-HALF*(z2/z-(z1/z)**2)
            adjoint = hz*(ddth+2*dth*log1+th*(log1*log1+log2))
            out[j] += w*(th*(value+hu*(y-u)-hz*z)-a*y*adjoint)
    curvature, source = out
    factors = [(1 if i==j else 2)*p[i]*p[j] for i,j in PAIRS]
    return [curvature*t for t in factors]+[source], -curvature, sum(map(abs,factors))


def inverse(matrix):
    n = len(matrix)
    rows = [list(row)+[D(j==i) for j in range(n)] for i,row in enumerate(matrix)]
    for i in range(n):
        k = max(range(i,n), key=lambda j:abs(rows[j][i]))
        rows[k],rows[i] = rows[i],rows[k]
        assert abs(rows[i][i]) > D("1e-20")
        rows[i] = [a/rows[i][i] for a in rows[i]]
        for j in range(n):
            if i!=j:
                factor = rows[j][i]
                rows[j] = [a-factor*b for a,b in zip(rows[j],rows[i])]
    return [row[n:] for row in rows]


def budget(m):
    # Pilot value and derivative bounds, with a<=1, in the phase coordinate.
    eu = EPS+H**2/26
    ez = EPS*L1[2]/H**2+4*H**2/26
    u1 = D("0.25")+EPS*L1[1]/H
    z1 = D("0.75")+EPS*L1[3]/H**3
    u2 = 1+EPS*L1[2]/H**2
    z2 = 4+EPS*L1[4]/H**4
    assert eu < D("0.05") and ez < D("0.05")

    def d(i,j):
        def term(power, n, lo, hi):
            factor = ONE
            for _ in range(n):
                factor *= power
                power -= 1
            return abs(factor)*(lo if power<0 else hi)**power
        return (term(D(m)-HALF,i,D("0.9"),D("1.1"))
                * term(HALF,j,D("0.25"),D("1.1")))

    t0,t1,t2 = [D(L1[l])/T**l for l in range(2-m,5-m)]
    hz1 = d(1,1)*u1+d(0,2)*z1
    hz2 = d(2,1)*u1**2+2*d(1,2)*u1*z1+d(0,3)*z1**2+d(1,1)*u2+d(0,2)*z2
    bias = t0*(d(2,0)*eu**2+2*d(1,1)*eu*ez+d(0,2)*ez**2)/2
    return bias+EPS*(t0*d(1,0)+t2*d(0,1)+2*t1*hz1+t0*hz2)


def run(order, samples):
    rows = [weak(p,y,order) for p,y in zip(P,samples)]
    matrix,rhs,scale = zip(*rows[:10])
    inv = inverse(matrix)
    fitted = [dot(row,rhs) for row in inv]
    err = max(abs(t-u) for t,u in zip(fitted,TRUTH))
    k = max(sum(map(abs,row)) for row in inv)
    extra = D("7e-15") if order>=192 else ZERO
    d0,d2 = budget(0)+extra,budget(2)+extra
    dm = d0*max(scale)+d2
    assert k*dm<1
    radius = k*(d0+dm*max(map(abs,fitted)))/(1-k*dm)
    print("outer order",order,"maximum coefficient error",f"{err:.4E}")
    print("inverse row norm",f"{k:.5f}","analytic reference radius",f"{radius:.4E}")
    assert err < radius < D("0.025")
    for label,(row,y,factor) in zip(("same law","changed coupling"),rows[10:]):
        residual = abs(dot(row,fitted)-y)
        dr = factor*d0+d2
        tol = d0+dr*max(map(abs,fitted))+(sum(map(abs,row))+dr)*radius
        print(label,"residual",f"{residual:.4E}","budget",f"{tol:.4E}",
              "reject" if residual>tol else "pass")
        assert (residual>tol)==(label=="changed coupling")
    return fitted


if __name__ == "__main__":
    assert __debug__
    data = [observed(p,i,LAM) for i,p in enumerate(P[:-1])]
    data.append(observed(P[-1],len(P)-2,WRONG))
    print("sample count per phase",N,"sample noise <=",SAMPLE_ERROR,
          "reconstructed field error allowance",EPS)
    print("weak entry budgets (ideal integration)",*(f"{budget(m):.4E}" for m in (0,2)))
    assert 8*D("1e28")*D("1.3")**(-383)/D("0.3") < D("7e-15")
    coarse = run(64,data)
    fine = run(192,data)
    discrepancy = max(abs(a-b) for a,b in zip(coarse,fine))
    print("outer quadrature change below 1E-20",discrepancy<D("1e-20"))
    assert discrepancy<D("1e-20")
    matrix1,rhs1,_ = zip(*(weak(p,y,64,True) for p,y in zip(P[:10],data[:10])))
    unit_fit = [dot(row,rhs1) for row in inverse(matrix1)]
    unit_error = max(abs(a-b) for a,b in zip(coarse,unit_fit))
    print("single-phase unit factor changes fit by less than 1E-30",unit_error<D("1e-30"))
    assert unit_error<D("1e-30")
    print("B01 B02 B03 B11 B22 B33 B12 B13 B23 lambda")
    print(*(f"{x:.8f}" for x in fine))
