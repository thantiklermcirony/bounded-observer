"""R344. Rational enclosures for the 140-launch test and the three-site example."""
from fractions import Fraction as F
from math import isqrt,comb
if not __debug__: raise RuntimeError("Assertions required.")
N=60
terms=[(1,-6204620,1704797),(2,-5928668,2032663),
       (58,-2470368,-4242370),(60,145215322,30792316)]
d=F(188280799,10**9)
def coeff(a,b):
    s=isqrt((a*a+b*b)*10**30)
    return F(s,10**24), F(s+1,10**24)
box={j:coeff(a,b) for j,a,b in terms}

def odd(p):
    return 2*p*(1-p)
def quick(variant,II):
    # Enclose each term independently. Low/high counts are l,l+j.
    w=[sum((2 if variant and j<60 else 1)*r[k] for j,r in box.items())
       for k in (0,1)]
    ans=[]
    for k in (0,1):
        c=(d-w[1-k])*odd(F(5,N))+(1-d-3*w[1-k])*odd(F(6,N))
        assert w[1]<d and d+3*w[1]<1
        for j in box:
            l=int(j!=60)
            p=F(2*l+j,2*N)
            mixed=variant and j<60
            mismatch=odd(p)
            if II and not mixed:
                mismatch+=F(j*j,2*N*N)
                assert mismatch==F(2*l+j,N)-F(2*l*(l+j),N*N)
            c+=(8 if mixed else 4)*box[j][k]*mismatch
        ans.append(c)
    return ans
for variant in (False,True):
    first,second=[quick(variant,II) for II in (False,True)]
    assert first[0]<=first[1]<F('.37') and F('.666')<second[0]<=second[1]
    assert first[1]-first[0]<F(1,10**20) and second[1]-second[0]<F(1,10**20)
    print("Modified" if variant else "Original","disagreement I and II",
          "%.8f %.8f"%(first[0],second[0]))

def tail(p,trials):
    return sum(comb(140,i)*p**i*(1-p)**(140-i) for i in trials)
a=tail(F('.38'),range(73,141))
b=tail(F('.656'),range(73))
assert a<F('.000465') and b<F('.00038')
print("140 launches. Threshold 73. Worst tails below 0.000465 and 0.000380.")

# Sparse supports with amplitudes +/- 1/sqrt(size), exact combinatorial checks.
allbits=(1<<N)-1
bit=lambda k: 1<<(k%N)
def orbit(pattern):
    return {sum(bit(i+j) for i in pattern):1 for j in range(N)}
def one(negative,missing):
    return {(allbits if missing else 0)^bit(i):(-1 if negative and i%2 else 1)
            for i in range(N)}
code={1:(orbit(range(3)),orbit([0,15,30,45])),
      2:(orbit(range(6)),orbit(range(8))),
      58:(one(False,False),one(True,True)),
      60:({0:1},{allbits:1}),
      'm':(one(True,False),one(False,True))}
vectors=[v for pair in code.values() for v in pair]
for i,x in enumerate(vectors):
    assert all(abs(c)==1 for c in x.values())
    for y in vectors[i+1:]:
        assert not sum(c*y.get(s,0) for s,c in x.items())
def mean(v,i):
    return F(sum(1 for s in v if s&bit(i)),len(v))
def exchange(v,i):
    mask=bit(i)|bit(i+1)
    return F(sum(c*v.get(s^mask,0) for s,c in v.items() if s&mask not in (0,mask)),len(v))
for j,(l,u) in code.items():
    gap=58 if j=='m' else j
    for v in (l,u):
        assert len({s.bit_count() for s in v})==1
        assert all(mean(v,i)==F(next(iter(v)).bit_count(),N) for i in range(N))
    assert all(mean(u,i)-mean(l,i)==F(gap,N) for i in range(N))
    assert min((s^t).bit_count() for s in l for t in u)>=2
    xgap={58:-4,'m':4}.get(j,0)
    assert all(exchange(u,i)-exchange(l,i)==F(xgap,N) for i in range(N))
print("Ten orthogonal count vectors. All 60 sites and adjacent exchanges checked.")
h=F(58,60)
def moment(k):
    return sum(r[k]*F(j,N)**2 for j,r in box.items())
def weight(k):
    return 1-4*sum(r[1-k] for r in box.values())
assert 0<d-sum(r[1] for r in box.values())<d<weight(0)
assert 2*moment(1)<weight(0)*h**2
lam=[2*moment(k)/(weight(1-k)*h**2) for k in (0,1)]
assert 0<lam[0]<=lam[1]<1
print("Marker mass %.10f. Mixing contrast %.10f."%(weight(0),lam[0]))
for k in (0,1):
    q=2*moment(k)/(weight(k)*h*h)
    assert moment(k)-weight(k)*q*h*h/2==0
    gap=-F(4,N)*box[58][k]*h-weight(k)*q*F(4,N)*h/2
    assert gap==-F(4,N)*(box[58][k]*h+moment(k)/h)
    assert F('-.011')<gap<F('-.0108')
print("Cross-pair gap zero. Three-spin mean I minus II %.10f."%gap)
print("Model calculations only. Printed decimals rounded for readability.")
