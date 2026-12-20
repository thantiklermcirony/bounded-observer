"""Exact checks for MoversAgree.md. Four carrier coordinates. Stdlib."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb
from random import Random

E = [tuple(F(i==j) for j in range(4)) for i in range(4)]


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def shift(u,v,t=1):
    return tuple(x+t*y for x,y in zip(u,v))


def total(*pairs):
    z = {}
    for factor,p in pairs:
        for key,value in p.items():
            z[key] = z.get(key,0)+factor*value
    return {k:v for k,v in z.items() if v}


def times(p,v):
    return total(*[(c*x,{shift(k,e):1}) for k,c in p.items()
                   for x,e in zip(v,E) if x])


def derivative(p,*directions):
    for v in directions:
        p = total(*[(c*x*j,{shift(k,e,-1):1}) for k,c in p.items()
                    for j,x,e in zip(k,v,E) if x*j])
    return p


def at(p,q):
    ans = 0
    for key,c in p.items():
        term = c
        for x,n in zip(q,key):
            term *= F(x)**int(n)
        ans += term
    return ans


def symbols(p,r,s,v):
    # Each positional Hessian is (r tensor s + s tensor r)/2.
    return total((dot(r,v)*dot(s,v),p),
                 (-dot(r,v)/2,times(derivative(p,v),s)),
                 (-dot(s,v)/2,times(derivative(p,v),r)),
                 (F(1,2),times(times(derivative(p,v,v),s),r)))


def exact():
    rnd = Random(1709)
    def vector():
        return (F(rnd.randint(1,3)),)+tuple(F(rnd.randint(-3,3)) for _ in range(3))
    count = 0
    for ex in product(range(4),repeat=3):
        if sum(ex)>5:
            continue
        p = {(2-sum(ex),)+ex:F(1)}
        r,s,u,v,q = [vector() for _ in range(5)]
        def h(a,b):
            return (dot(r,a)*dot(s,b)+dot(r,b)*dot(s,a))/2
        def dp(*args):
            return at(derivative(p,*args),q)
        def A(v):
            return symbols(p,r,s,v)
        def read(a,b):
            return at(A(b),a)
        assert read(u,u)==0 and read(u,v)==read(u,shift(v,u,3))
        if sum(ex)<=2:
            assert read(u,v)==read(v,u)
        B = h(v,v)*dp(u,u)-2*h(u,v)*dp(u,v)+h(u,u)*dp(v,v)
        X,Y,Z = h(q,u)*dp(u,v,v),h(q,v)*dp(v,u,u),h(q,q)*dp(u,u,v,v)
        uv = total((F(1,2),A(shift(u,v))),(-F(1,2),A(u)),(-F(1,2),A(v)))
        i = at(derivative(A(v),u,u),q)
        j = at(derivative(A(u),v,v),q)
        k = at(derivative(uv,u,v),q)
        assert i==B+2*X-Y+Z/2 and j==B+2*Y-X+Z/2
        assert k==-B/2+(X+Y)/2+Z/2
        assert i+j-2*k==3*B
        count+=1
    print(count,"independent Laurent monomial cases, three differentiated identities each.")


def errors():
    pairs = list(combinations(range(4),2))
    anchors = E+[tuple((x+y)/2 for x,y in zip(E[i],E[j])) for i,j in pairs]
    def card(v):
        return [x*(2*x-sum(v)) for x in v]+[4*v[i]*v[j] for i,j in pairs]
    for i,q in enumerate(anchors):
        assert card(q)==[int(i==j) for j in range(10)]
    x0,x1 = E[:2]
    p = {(-2,4,0,0):1}
    def first(u,v):
        return at(symbols(p,x0,x0,v),u)
    assert first(shift(x0,x1),x0)==6 and first(x0,shift(x0,x1))==0
    print("Exchange counterexample. Readings 6 and 0.")
    def response(v):
        return total((-F(1,2),symbols(p,x0,x0,v)),
                     (2,symbols({(-1,3,0,0):1},x0,x1,v)))
    assert all(not response(v) for v in anchors)
    def H(q,u,v):
        return -(q[1]**4/(2*q[0]**2))*u[0]*v[0]+q[1]**3/q[0]*(u[1]*v[0]+u[0]*v[1])
    for size in (F(1,8),F(1,4),F(1,2),F(1)):
        w = tuple(size*x for x in x1)
        r,t = shift(x0,w),shift(x0,w,-1)
        K = -H(x0,r,t)+(H(r,x0,t)+H(t,x0,r))/2
        assert K==-3*size**4/2
        print(f"Every narrow response zero, opening {size}, finite coefficient {K}")
    # Coefficients refer to the four FORWARD vectors e0 and e0+ei.
    def forward(w):
        return (sum(w),)+tuple(w[1:])
    for u in [forward(w) for w in anchors]:
        values = [first(u,forward(w)) for w in anchors]
        for v in [(1,2,3,4),(2,-1,0,2),(0,2,3,-3)]:
            assert dot(card(v),values)==first(u,forward(v))
    assert 4+F(2,24)*sum(comb(4,m)*m**4 for m in range(1,5))<61
    print("Quadratic evaluation at ten anchors and stability constants passed.")


if __name__=="__main__":
    exact()
    errors()
    print("No measured data.")
