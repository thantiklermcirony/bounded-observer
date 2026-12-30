"""R420. Exact exchange calculations. Python 3.11, standard library."""
from collections import Counter
from fractions import Fraction as F
from math import comb, prod
from random import Random


def loss(v, r):
    return sum((-1)**j * comb(r, j) * v[j] * v[r-j] for j in range(r+1))


def polynomial(a, b, g, order):
    # Formal action on a polynomial in the energies of the two copies.
    v = {(0, 0): 1}
    out = [v]
    for _ in range(order):
        w = Counter()
        for (i, j), c in v.items():
            w[i+1, j] += a*c
            w[i, j+1] += b*c
            w[j, i] += g*c
        v = {pair: c for pair, c in w.items() if c}
        out.append(v)
    return out


def predict(poly, mu):
    return [sum(c*mu[i]*mu[j] for (i,j), c in row.items()) for row in poly]


def observed(E, weights, a, b, g, order):
    # Independent matrix powers on the pair of energy indices.
    n = len(E)
    v = [[1]*n for _ in range(n)]
    out = []
    for _ in range(order+1):
        out.append(F(sum(weights[i]*weights[j]*v[i][j]
                         for i in range(n) for j in range(n)), sum(weights)**2))
        v = [[(a*E[i]+b*E[j])*v[i][j]+g*v[j][i]
              for j in range(n)] for i in range(n)]
    return {s: loss(out,s) for s in range(2,order+1,2)}


def coeff(a, b, r):
    return (r*(a**(r-1)+b**(r-1))
            - 2*sum(a**j*b**(r-1-j) for j in range(r)))


def recover(a, b, strengths, records, order):
    g, h = strengths
    mu = [F(1), F(0)] + [F(0)]*(order-1)
    tables = [polynomial(a,b,s,order) for s in strengths]
    for r in range(2,order+1,2):
        u, v = [(data[r]-loss(predict(table[:r+1],mu),r))/2
                for data,table in zip(records,tables)]
        d = coeff(a,b,r)
        if r > 2:
            mu[r-1] = (u-v)/((h-g)*d)
        mu[r] = (u+g*d*mu[r-1])/(a**r+b**r)
    return mu


def inversions():
    rng = Random(420)
    count = 0
    for m in range(2,9):
        for a,b in ((1,0),(2,1),(2,-1),(0,-1)):
            for strengths in ((0,3),(-2,2),(1,4)):
                E = sorted(rng.sample(range(-15,20),m))
                w = [rng.randint(1,6) for _ in E]
                mean = F(sum(x*y for x,y in zip(w,E)),sum(w))
                target = [sum(x*(y-mean)**r for x,y in zip(w,E))/sum(w)
                          for r in range(2*m+1)]
                data = [observed(E,w,a,b,g,2*m) for g in strengths]
                mu = recover(a,b,strengths,data,2*m)
                assert mu == target
                for rec,g in zip(data,strengths):
                    assert rec[4] == (2*((a**4+b**4)*mu[4]+6*a*a*b*b*mu[2]**2)
                                      +6*((a*a+b*b)*mu[2])**2
                                      -4*g*(a+b)*(a-b)**2*mu[3]
                                      +4*g*g*(a-b)**2*mu[2])
                count += 1
    print(count, "two-strength reconstructions and fourth derivatives checked")


def path(m, a, b, g, c):
    # Direct action on site pairs for a chain with edge weights 1,2,... .
    v = [[int(i==j==0) for j in range(m)] for i in range(m)]
    out = []
    for _ in range(2*m+1):
        out.append(v[0][0])
        w = [[0]*m for i in range(m)]
        for i in range(m):
            for j in range(m):
                x = i*v[i-1][j] + ((i+1)*v[i+1][j] if i<m-1 else c*v[i][j])
                y = j*v[i][j-1] + ((j+1)*v[i][j+1] if j<m-1 else c*v[i][j])
                w[i][j] = a*x + b*y + g*v[j][i]
        v = w
    return [loss(out,r) for r in range(2,2*m+1,2)]


def thresholds():
    count = 0
    for m in range(2,15):
        for a,b,g in ((1,0,3),(3,-1,-2),(1,2,1),(1,1,4),(2,-2,3)):
            plus, minus = (path(m,a,b,g,c) for c in (2,-2))
            assert plus[:-1] == minus[:-1]
            delta = 8*g*coeff(a,b,2*m)*prod(range(1,m))**2
            assert plus[-1]-minus[-1] == -delta
            assert bool(delta)==(abs(a)!=abs(b))
            count += 1
    print(count, "chain pairs | derivative order 2m and both excluded rate cases checked")


def hidden_gaps():
    x = (0,1,4,10,12,17)
    y = (0,1,8,11,13,17)
    assert Counter(a-b for a in x for b in x)==Counter(a-b for a in y for b in y)
    for a,b in ((1,1),(1,-1),(1,0)):
        p,q = [observed(E,[1]*6,a,b,1,16) for E in (x,y)]
        if abs(a)==abs(b):
            assert p==q
        else:
            assert p[2]==q[2] and p[4]!=q[4]
            print("equal gap counts | g=1 and zero second drift | L4 difference",p[4]-q[4])
    print("equal and opposite rates | hidden gap arrangement checked through order 16")


def single_strength():
    # Verify the modified R419 top harmonic coefficient via the complete
    # exchange recurrence at real affine arguments. Degree is at most four.
    g = F(3,2)
    count = 0
    for k in range(3,24,2):
        A = k+1
        h = F(2*A,A+2)+F(5*A*(A+1),6)
        y = A-2
        K = -F((A+4)*(y**5+18*y**4+145*y**3+504*y**2+628*y),18*(A+2))
        assert K == (-(A+4)*(2*h+A*A-A-4)+4*A*comb(A+4,2)
                     -h*comb(A+4,3)+2*A*comb(A+4,4))
        poly = polynomial(1,0,g,k+5)
        for u,v,c in ((1,0,2),(-2,-1,1),(3,2,-4)):
            values = []
            for x in range(5):
                m,n = F(3+u*x),F(8+v*x)
                a = [F(1),m,n]+[F(j*x+1) for j in range(3,k+6)]
                ap = a.copy()
                ap[k] += c
                ap[k+1] += c*(A*m+(A-2)*g)
                ap[k+2] += 1+c*(F(A*(A+1),2)*n+(h-2*(A+1))*g*m)
                for j in (3,4,5):
                    ap[k+j] += j*x-2
                b, bp = predict(poly,a), predict(poly,ap)
                assert loss(bp,k+1)==loss(b,k+1)
                values.append([(loss(bp,r)-loss(b,r))/2 for r in (k+3,k+5)])
            for level in range(1,4):
                values = [[y-x for x,y in zip(left,right)]
                          for left,right in zip(values,values[1:])]
                if level==2:
                    assert all(pair[0]==0 for pair in values)
            assert all(pair==[0,6*c*g*g*u**3*K] for pair in values)
            count+=1
    print(count,"one-strength coefficient tests | k=3,5,...,23")


def one_circle():
    # Physical example with masses affine in cos(theta). The seven
    # prescribed slopes have four different cosines. No sine term here.
    X = (F(1), F(0), F(-3,5), F(3,5))

    def top(values, degree):
        y = list(values)
        for k in range(1,degree+1):
            y = [(y[i+1]-y[i])/(X[i+k]-X[i]) for i in range(len(y)-1)]
        assert len(set(y))==1
        return y[0]

    for m in range(2,7):
        g = F(-2)
        order = 2*m+4
        table = polynomial(1,0,g,order)
        E = [j*j+3 for j in range(m)]
        base = F(sum(E),m)
        goals, data = [], []
        for x in X:
            weights = [F(1)]*m
            weights[0] += x/2
            weights[-1] -= x/2
            data.append(observed(E,weights,1,0,g,order))
            goals.append([sum(w*(e-base)**r for w,e in zip(weights,E))/m
                          for r in range(2*m+1)])
        u = top([d[4] for d in data],3)/(4*g*top([d[2] for d in data],2))
        trials = [[F(1),u*x,d[2]/2+(u*x)**2]+[F(0)]*(order-2)
                  for x,d in zip(X,data)]

        def residual(r):
            return [(d[r]-loss(predict(table[:r+1],a),r))/2
                    for a,d in zip(trials,data)]

        for k in range(3,2*m,2):
            A, y = k+1, k-1
            first = residual(A)
            slope = -top(first,2)/(A*u)
            for x,f,a in zip(X,first,trials):
                a[k] = slope*x
                a[k+1] = f+(A*a[1]+(A-2)*g)*a[k]
            s = -top(residual(A+2),2)/((A+2)*u)
            for x,a in zip(X,trials):
                a[k+2] = s*x
            K = -F((A+4)*(y**5+18*y**4+145*y**3+504*y**2+628*y),18*(A+2))
            c = top(residual(A+4),3)/(g*g*u**3*K)
            for a in trials:
                a[k] += c
                a[k+1] += (A*a[1]+(A-2)*g)*c
                a[k+2] = F(0)
        assert goals==[a[:2*m+1] for a in trials]
    print("one exchange strength | five cosine circles | all moments through 2m recovered")


if __name__ == "__main__":
    inversions()
    thresholds()
    hidden_gaps()
    single_strength()
    one_circle()
    print("all comparisons exact")
