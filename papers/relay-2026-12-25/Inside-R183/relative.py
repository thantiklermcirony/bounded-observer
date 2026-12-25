"""R183. Finite clock checks and exact decision rules, without external packages."""
from cmath import exp
from math import pi, sqrt, comb
from fractions import Fraction as F
from random import Random

rng = Random(183)
def inner(a, b):
    return sum(x.conjugate()*y for x, y in zip(a, b))

def unit(v):
    n = sqrt(inner(v, v).real)
    return [x/n for x in v]

def close(x, y):
    assert abs(x-y) < 1e-10, (x, y)

def probability(x, y):
    return sum(abs(a-b)**2 for a, b in zip(x, y))/4

def random_state(n):
    return unit([complex(rng.gauss(0, 1), rng.gauss(0, 1)) for _ in range(n)])

def experiment(d):
    n = d+1
    ids = [(a, r) for a in range(n) for r in range(n)]
    delta = 2*pi/n
    psi = [float(a+r==d)/sqrt(n) for a,r in ids]

    def step(x, j, which=0):
        return [v*exp(-1j*delta*j*((a, r, a+r)[which])) for v,(a,r) in zip(x, ids)]

    target = step(psi,d)

    def reflect(x):
        scale = 2*inner(target,x)
        return [v-scale*t for v,t in zip(x,target)]

    def P(x,j,which=0):
        return probability(step(reflect(x),j,which),reflect(step(x,j,which)))

    def marginal(x):
        return [[sum(x[a*n+r]*x[b*n+r].conjugate() for r in range(n))
                    for b in range(n)] for a in range(n)]

    close(sum(abs(v)**2*(a+r)*delta for v,(a,r) in zip(psi,ids)), d*delta)
    for j in range(n+1):
        v = step(psi,j)
        for k in range(n):
            close(inner(step(psi,k),v), float(j%n==k))
        for a,row in enumerate(marginal(v)):
            for b,val in enumerate(row):
                close(val,float(a==b)/n)
        close(P(psi,j),float(j==d))
        close(P(psi,-j,1),P(psi,j))
        close(P(psi,j,2),0)
    # A separable mixture has the same two marginal states and total energy.
    dephased = []
    for j in [1,d-1,d]:
        dephased.append(sum(P([float(a==k and r==d-k) for a,r in ids],j)
                            for k in range(n))/n)
    close(dephased[2], 2/n)
    assert sum(dephased[:2])+1-dephased[2] >= 395/1323
    # Independent inputs with phases, plus random energy-preserving reflections.
    for trial in range(40):
        u, v = random_state(n), random_state(n)
        x = [u[a]*v[r] for a,r in ids]
        h = rng.randrange(2*d+1)
        target = unit([z if a+r==h else 0j for z,(a,r) in zip(random_state(n*n),ids)])
        close(P(x,d,2),0)
        close(P(x,d),P(x,-d,1))
        p1, pm, miss = P(x,1),P(x,d-1),max(0,1-P(x,d))
        beta = sqrt(p1)+sqrt(pm)+sqrt(miss)
        phase = abs(inner(x,step(x,-.5,2)))
        close(phase,abs(inner(x,step(step(x,1),-.5,2))))
        eta = sum(abs(z)**2 for z,(a,r) in zip(x,ids) if abs((a+r-d)*delta)>.5)
        assert (1-eta)*31/32-eta <= phase+1e-10 <= beta+2e-10
        assert p1+pm+miss+eta >= 395/1323-1e-10
    if d in (2,3,8,16):
        print(f"d={d}  energy={d*delta:.6f} hbar/tau  final P=1  dephased P={dephased[2]:.6f}")

for d in range(2,17):
    experiment(d)
print("165 relative stages. Common shifts silent. 600 product trials checked.")
c, t = F(31,32), F(16,63)
assert 2*t*(1+c)==1
floor = (2*t*c-3*t*t)/4
assert floor == F(395,5292)
print("Separable lower bound on mean loss =",floor)

def tail(N, k, p):
    return sum(comb(N, j)*p**j*(1-p)**(N-j) for j in range(k+1))

for count,bias,k in [(40,0,0),(100,0,2),(200,0,8),(40,1,-1),(100,1,2),(200,1,6)]:
    prob = floor-F(bias,100)
    cutoff = tail(count,k,prob)
    above = tail(count,k+1,prob)
    assert cutoff <= F(1,20) < above
    print(f"N={count}  bias={bias}%  max losses={k}  tail={float(cutoff):.9f}  next={float(above):.9f}")
print("-1 means even zero losses cannot reject at this level.")
print("PASS")
