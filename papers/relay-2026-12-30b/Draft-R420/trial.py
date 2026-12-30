"""R420. Reproducible finite clock comparison, Python 3.11 standard library."""
from cmath import exp
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import factorial, sqrt

A = (0,1,4,10,12,17)
B = (0,1,8,11,13,17)
cases = {"A":A, "B":B, "17-A":tuple(17-e for e in A),
         "17-B":tuple(17-e for e in B)}
alpha = Q(1,64)
root = Q(1732050807568,10**12)
assert root**2 < 3 < (root+Q(1,10**12))**2
beta_lo, beta_hi = [Q(21,64)*x for x in (root, root+Q(1,10**12))]
radius = Q(57,100)
assert alpha**2 + beta_hi**2 < radius**2
order = 180
fact = factorial(order)
err = Q(34*149,100)**(order+1)/factorial(order+1)
assert err < Q(1,10**19)


def trig_table(freq):
    # Separate cos and sin Taylor numerators over the same denominator.
    poly = [0]*(order+1)
    counts = Counter(freq)
    assert max(map(abs,counts)) <= 34
    for j in range(order+1):
        moment = sum(count * x**j for x,count in counts.items())
        poly[j] = (-1)**(j//2)*moment*(fact//factorial(j))*1000**(order-j)
    den = len(freq)*fact*1000**order

    def evaluate(m):
        assert 0 <= m <= 1490
        x,y = 0,0
        for j in reversed(range(order+1)):
            x,y = m*x,m*y
            if j%2:
                y += poly[j]
            else:
                x += poly[j]
        return Q(x,den),Q(y,den)
    return evaluate


def probability(evaluate,m):
    x,y=evaluate(m)
    # B uses exp(-i f t), so the sine coefficient carries a minus sign.
    ends = [Q(1,2)+alpha*x-b*y for b in (beta_lo,beta_hi)]
    return min(ends)-err, max(ends)+err


def controls(E,key):
    # Fourth roots of unity. All calculations here are small Gaussian integers.
    def phi_sum(k):
        z = (1,-1j,-1,1j)
        return sum(z[(k*x)%4] for x in E)
    assert phi_sum(2)**2*phi_sum(4).conjugate()==24
    assert phi_sum(1)**2*phi_sum(2).conjugate()==(
        -16j if key in ("A","17-B") else 16j)


def cross_check(E,t):
    # Independent, numerical 216-component cyclic permutation check.
    def state(times):
        return {xyz: exp(-1j*sum(x*y for x,y in zip(times,xyz)))
                for xyz in product(E,repeat=3)}
    v=state((t,2*t,3*t))
    z=sum(v[b,c,a].conjugate()*v[a,b,c] for a,b,c in v)/216
    def phi(s):
        return sum(exp(-1j*x*s) for x in E)/6
    assert abs(phi(t)**2*phi(2*t).conjugate()-z)<1e-12
    return .5+float(alpha)*z.real+21*sqrt(3)/64*z.imag


def certify(E,key,labels,nominal):
    f = [a+b-2*c for a,b,c in product(E,repeat=3)]
    h = [a-b for a,b in product(E,repeat=2)]
    variance=Q(sum(a*a for a in h),72)
    assert variance == Q(341,9)
    assert Q(sum(a*a for a in f),216)==6*variance
    # For perturbed weights, centering at the original mean gives an upper bound.
    mu=Q(sum(E),6)
    assert variance + max((e-mu)**2 for e in E)/100 < 39
    bs = trig_table(f)
    squares = [(r,trig_table([r*x for x in h])) for r in (1,2)]
    intervals=[]
    for (l,u),sign,margin in zip([(720,740),(1130,1150)],labels,[37,52]):
        grid = range(l,u+1)
        correction=radius*6*variance/(8*1000**2)
        row=[probability(bs,m) for m in grid]
        low=min(q[0] for q in row)-correction
        high=max(q[1] for q in row)+correction
        if sign=="-":
            assert high < Q(500-margin,1000)
        else:
            assert low > Q(500+margin,1000)
        for r,evaluator in squares:
            bound=max(evaluator(m)[0] for m in grid)+err+2*r*r*variance/(8*1000**2)
            assert bound<Q(51,100)**2
        intervals.append((int(1000*low),int(1000*high)+1))
    low,high=probability(bs,1490)
    assert Q(nominal,1000)<low<high<Q(nominal+1,1000)
    ps=[cross_check(E,t) for t in (.73,1.14,1.49)]
    for p,m in zip(ps,[730,1140,1490]):
        assert abs(p-float(probability(bs,m)[0]))<1e-11
    print(key,labels, *intervals, "|",*[f"{p:.8f}" for p in ps])


def tail(n,k,p,upper):
    # Exact binomial tail. p is in thousandths. Upper includes k successes.
    a,b=p,1000-p
    term=b**n
    partial=term
    for i in range(1,k):
        term,r=divmod(term*(n-i+1)*a,i*b)
        assert r==0
        partial+=term
    q=Q(partial,1000**n)
    return 1-q if upper else q


def main():
    # E(1), E(omega), E(omega conjugate) via exact beta*sqrt(3)/2.
    w=Q(63,128)
    vals=[Q(1,2)+alpha,Q(1,2)-alpha/2+w,Q(1,2)-alpha/2-w]
    assert vals==[Q(33,64),Q(63,64),0]
    print("Cyclic acceptances",*vals)
    print("Case, majority signs, ideal ranges in thousandths | p(.73), p(1.14), p(1.49)")
    nominal = {"A":444,"B":519,"17-A":556,"17-B":483}
    for (key,E),labels in zip(cases.items(),("-+","--","+-","++")):
        controls(E,key)
        certify(E,key,labels,nominal[key])
    print("Control pi | all 289/576 | pi/2 has two unresolved pairs")
    shift=radius*(Q(52,100)**3-Q(51,100)**3+Q(52,100)*39/100**2)
    assert shift+Q(1,1000)<Q(6692,10**6)<Q(7,1000)
    print("Weight and unequal-gap cost plus 0.001",f"{float(shift+Q(1,1000)):.8f}")
    errors=tail(2001,1001,470,True),tail(901,451,455,True)
    assert errors[0]<Q(3608,10**6) and errors[1]<Q(3388,10**6)
    assert sum(errors)<Q(7,1000)
    print("Majority tails and union bound",*[f"{float(x):.9f}" for x in (*errors,sum(errors))])
    cuts=[2784,3006,3228]
    risks=[]
    for j,key in enumerate(("A","17-B","B","17-A")):
        v=nominal[key]
        risk=Q()
        if j:
            risk+=tail(6000,cuts[j-1],v-1,False)
        if j<3:
            risk+=tail(6000,cuts[j],v+2,True)
        risks.append(risk)
    assert max(risks)<Q(94,10000)
    print("One wait | A, 17-B, B, 17-A risk bounds",*[f"{float(x):.9f}" for x in risks])


if __name__=="__main__":
    main()
