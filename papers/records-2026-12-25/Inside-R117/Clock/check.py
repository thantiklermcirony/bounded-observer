"""Exact inversion of finite port tables, including coincident energy sums."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from math import comb
from functools import reduce
import sympy as sy

def sumset(E,n):
    return sorted(set(map(sum,product(E,repeat=n))))
def insert(a,b,op):
    r=defaultdict(int)
    for x,v in a.items():
        for y,w in b.items():
            r[op(x,y)]+=v*w
    return {a:b for a,b in r.items() if b}
def mul(a,b):return insert(a,b,lambda x,y:x+y)
def powers(p,n):
    return reduce(mul,[p]*n,{0:Q(1)})
def shift(p,a):return {x+a:v for x,v in p.items()}
def tot(terms):
    d=defaultdict(int)
    for u,w in terms:
        for x,v in w.items():
            d[x]+=u*v
    return {a:b for a,b in d.items() if b}
def case(E,n):
    m=len(E)
    P={v:Q(2*(j+1),m*(m+1)) for j,v in enumerate(E)}
    A=sumset(E,n)
    # All probabilities strictly positive. Invert a family of weak binary tests.
    rows=[{e:P[e]*(Q(1,2)+Q(1,5)*(e==b)) for e in E} for b in E]
    inv=sy.Matrix([[row[e] for e in E] for row in rows]).inv()
    def factor(j,e):return Q(inv[E.index(e),j])
    def T(e):return tot((factor(j,e),row) for j,row in enumerate(rows))
    for e in E:assert T(e)=={e:1}
    # An extra supply with two occupied levels. Histories include its spectators.
    B={1:Q(1,3),4:Q(2,3)}
    U=powers(P,n)
    assert set(U)==set(A)
    R=mul(U,B)
    for h in product(range(m),repeat=n):
        signs=[]
        for side in product(range(2),repeat=n):
            filt=[rows[j] if z else tot([(1,P),(-1,rows[j])]) for j,z in zip(h,side)]
            post=reduce(mul,filt)
            F=mul(B,post)
            assert mul(U,F)==mul(R,post)
            assert set(F)<=set(R) and min(F.values())>0
            signs.append(F)
        assert tot((1,F) for F in signs)==R
    for a in A:
        e=next(h for h in product(E,repeat=n) if sum(h)==a)
        T_a=reduce(mul,[B]+[T(v) for v in e])
        assert min(T_a)==min(R)+a and set(T_a)<=set(R)
        assert mul(U,T_a)==shift(R,a)
    print('E',E,'repairs',n,'minimum',len(A),'levels',A)

for E in [[0,1],[0,1,2],[0,1,3,8]]:
    case(E,3)
for s in range(2,8):
    for n in range(1,7):
        # Base n+1 has no carries in n terms. This encodes independent gaps.
        assert len(sumset([0]+[(n+1)**i for i in range(s-1)],n))==comb(n+s-1,s-1)
print('36 independent-gap encodings passed.')

x=sy.Symbol('x')
P=(1+x)**2/4
for k in (8,6):
    raw=sum(p*sy.cos(sy.pi*(j+1)/k)**2*x**j for j,p in enumerate([1,2,1]))
    H=sy.expand(raw)/sy.expand(raw).subs(x,1)
    den=sy.denom(sy.cancel(H/P,extension=sy.sqrt(2)))
    degree=sy.degree(den,x)
    assert degree=={8:1,6:2}[k]
    print('delay pi/'+str(k),'width per use',degree)
    if k==8:
        B=(1+x)/2
        for port in (H,2*P-H):
            D=sy.cancel(B*port/P,extension=sy.sqrt(2))
            assert sy.degree(D,x)==1 and all(c>0 for c in sy.Poly(D,x).all_coeffs())
            assert sy.simplify(P*D-B*port)==0 and sy.simplify(D.subs(x,1))==1
print('Both flags of the half-width resonance have positive normalized waste.')
