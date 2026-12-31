"""Finite sampling checks for Draw.md. Only the Python standard library is needed."""
from cmath import exp
from fractions import Fraction as F
from itertools import combinations, product
from math import atan, pi, sqrt
from random import Random


def mean(xs):
    xs = list(xs)
    return sum(xs) / len(xs)


def corrected(n, g, b1, b2, c2, h2, h3, j1, j2):
    p = F(1, n)
    return (2 - 2*g + p*b1 + (1-p)*(b2-c2)
            + ((1-p)*(1-2*p)*h3 + 3*p*(1-p)*(j2+h2)/2 + p*p*j1)/3)


def records(n, g, b, c, h):
    ids = range(n)
    def one(x):
        return mean(x(i) for i in ids)
    def two(x):
        return mean(x(i,j) for i,j in combinations(ids,2))
    def three(x):
        return mean(x(i,j) for i,j,k in combinations(ids,3))
    return (one(g), one(b), two(lambda i,j:b(i)), two(c), two(h),
            three(h), one(lambda i:h(i,i)), two(lambda i,j:h(i,i)))


def direct(n, g, b, c, h):
    pairs = [sorted(t) for t in product(range(n),repeat=2)]
    triples = [sorted(t) for t in product(range(n),repeat=3)]
    return (2-2*mean(g(i) for i in range(n))
            + mean(b(i)-c(i,j) for i,j in pairs)
            + mean(h(i,j) for i,j,k in triples)/3)


def tables():
    rng = Random(503)
    count = 0
    for n in range(3,11):
        for _ in range(25):
            def draw():
                return F(rng.randint(-19,19),rng.randint(1,7))
            g,b,c,h = [draw() for _ in range(n)], [draw() for _ in range(n)], {}, {}
            for i,j in product(range(n),repeat=2):
                c[i,j] = draw() if i!=j else F(0)
                h[i,j] = draw()
            w = (g.__getitem__,b.__getitem__,lambda i,j:c[i,j],lambda i,j:h[i,j])
            assert corrected(n,*records(n,*w)) == direct(n,*w)
            count += 1
    print(count, "rational tables agreed with direct enumeration including collisions.")


def inner(x,y):
    return (x.conjugate()*y).real


def listscore(phases,k):
    # z_j represents the rotating A sign and i*k*z_j its proposed derivative.
    n = len(phases)
    z = [exp(1j*t) for t in phases]
    d = [1j*k*x for x in z]
    d0 = 1j*k
    w = (lambda i:z[i].real,lambda i:d[i].real,lambda i,j:inner(d[i],z[j]),
         lambda i,j:inner(d[i],d[j]))
    vals = records(n,*w)
    g,b1,b2,c2,h2,h3,j1,j2 = vals
    s = corrected(n,*vals)
    raw = 2-2*g+b2-c2+h3/3
    e = mean(inner(d0,x) for x in z)
    d1 = mean(inner(d0,x) for x in d)
    d2 = mean(inner(d0,d[i]) for i,j in combinations(range(n),2))
    trap = (s-j1/(12*n*n)-e/n+(d1/n+(1-1/n)*d2)/(2*n)+k*k/(4*n*n))
    actual = []
    for j in range(n):
        res = z[j]-1-(d0/2+sum(d[:j])+d[j]/2)/n
        actual.append(abs(res)**2)
    assert abs(trap-mean(actual))<2e-11
    return [float(x) for x in (raw,s,trap)]


def planar():
    rng = Random(503)
    for n in range(3,13):
        for _ in range(50):
            listscore(sorted(rng.uniform(0,7) for i in range(n)), rng.uniform(-4,4))
    print("500 folded trapezoid scores matched all-prefix sums of squares.")
    for k in (sqrt(6),3):
        a,b = [listscore([0,pi,t],k) for t in [5*pi/2,7*pi/2]]
        assert abs(a[0]-b[0])<1e-10 and min(a[1],b[1])>0 and abs(a[1]-b[1])>.1
        assert abs(a[0]-(2-k*k/3))<1e-10
        print("Raw %+.6f. Corrected scores %.6f and %.6f." %
              (0 if abs(a[0])<1e-10 else a[0],a[1],b[1]))


def multilevel():
    E = [0.,1.,3.,3.]
    levels = len(E)
    width = max(E)-min(E)
    print(" N     triple lower         physical score         smooth upper")
    for n in (3,6,12,24,48,96):
        def phase(i,j):
            x = 1j*(E[i]-E[j])/(2*n)
            return (1+x)/(1-x)
        m = 1+(n-1)*max(abs(phase(i,j)-1) for i,j in product(range(levels),repeat=2))
        low = mean(abs(phase(0,1)**j*phase(1,2)**j-phase(0,2)**j)**2
                   for j in range(1,n+1))/(3*m*m)
        def cost(w):
            z = [exp(1j*w*j/n) for j in range(n+1)]
            return mean(abs(z[j]-1-1j*w*(.5+sum(z[1:j])+.5*z[j])/n)**2
                        for j in range(1,n+1))
        actual = sum(cost(x-y) for x,y in product(E,repeat=2))
        high = levels**2 * width**6 / (144*n**4)
        assert 0<low<=actual<=high
        print("%3d  %18.10g  %21.10g  %19.10g"%(n,low,actual,high))
        theta = 2*n*atan(3/(2*n))
        z = [exp(1j*theta*j/n) for j in range(n+1)]
        assert max(abs(z[j]-1-3j*(.5+sum(z[1:j])+.5*z[j])/n)
                   for j in range(1,n+1))<1e-12
    print("Two-level Cayley schedule attained zero at all six sizes.")


def damping():
    # Full, nonstationary d-level example. Excited levels decay independently
    # to level zero while a diagonal Hamiltonian turns the coherences.
    rng = Random(503)
    energies = [0.,1.,2.5,4.]
    d = len(energies)
    count = 0
    for n in (3,5,9):
        for _ in range(12):
            rates = [0.] + [rng.uniform(.1,2) for _ in range(d-1)]
            turns = [x+rng.uniform(-.3,.3) for x in energies]
            times = [0.] + sorted(rng.uniform(.05,1.1) for _ in range(n))
            def population(i,s):
                if i:
                    return exp(-rates[i]*s).real/d
                return 1-sum(population(j,s) for j in range(1,d))
            total = defect = 0.
            for a,b in product(range(d), repeat=2):
                k = energies[a]-energies[b]
                step = (1+1j*k/(2*n))/(1-1j*k/(2*n))
                def cross(s,t):
                    if s>t:
                        return cross(t,s).conjugate()
                    mu = (population(a,s)+population(b,s))/2
                    return mu*exp((t-s)*(1j*(turns[a]-turns[b])-.5*(rates[a]+rates[b])))
                def square(cs):
                    val = sum(x.conjugate()*y*cross(times[i],times[j])
                              for i,x in enumerate(cs) for j,y in enumerate(cs))
                    assert abs(val.imag)<1e-10 and val.real>-1e-10
                    return val.real
                for j in range(1,n+1):
                    coeff = [-1-.5j*k/n]+[-1j*k/n]*(j-1)+[1-.5j*k/n]
                    total += d*square(coeff)/n
                    defect += d*square([-step**j]+[0.]*(j-1)+[1.])/n
            def g(i,j):
                z = .5j*(energies[i]-energies[j])/n
                return (1+z)/(1-z)
            lower = mean(abs((g(0,1)*g(1,3))**j-g(0,3)**j)**2
                         for j in range(1,n+1))/3
            factor = 1+(n-1)*max(abs(g(i,j)-1) for i,j in product(range(d),repeat=2))
            assert lower>0 and lower<=defect+1e-10 and defect<=factor**2*total+1e-10
            count += 1
    print(count,"nonstationary decay models passed both product and propagation bounds.")


if __name__=="__main__":
    tables()
    planar()
    multilevel()
    damping()
