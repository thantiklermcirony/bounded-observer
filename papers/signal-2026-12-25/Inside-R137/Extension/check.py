"""Near returns with bounded packet energy and a hidden integer cost."""
from fractions import Fraction as F
from math import log
from itertools import product
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'Rank'))
from check import profiles

def rows(p):
    # Two decays and one common top. Build either approach with ordinary two-body steps.
    out=[('A','x','y'),('C','z','w'),('B','z','y')]
    for s,t in [('A','x'),('C','w')]:
        u=s
        for j in range(2,p+1):
            v='B' if j==p else s+str(j)
            out.append((v,u,t))
            u=v
    return out

for g in range(2,11):
    net=rows(g)
    labels=sorted(set(sum(net,())))
    v,dim=profiles(labels,net)
    assert dim==2
    assert v['z']==tuple(g*t for t in v['x'])
    assert v['y']==tuple(g*t for t in v['w'])
    assert len(net)==2*g+1 and len(labels)==2*g+3
print('Ratios 2 through 10 from binary rows alone. Two additive degrees of freedom.')

def ladder(n):
    x=F(1)
    yield x
    for _ in range(n):
        x=x*2 if x<=1 else x/3
        assert F(1,3)<x<=2
        yield x

def certify(g,chain):
    p,q=g.numerator,g.denominator
    n=p*q
    # N equal units on each side at rest. The entire walk and all
    # auxiliary states are integral on this same grid.
    for t in chain:
        assert (n*t).denominator==1 and (n/t).denominator==1
    assert p*p+q*q-2*n==(p-q)**2
    k=F((p-q)**2,2*n)
    return n,k

chain=list(ladder(1000))
assert len(set(chain))==len(chain)
print('Best absolute log gain so far. N is the required quanta per rest portion.')
print('moves  doubles  thirds   |log g|        K/M        bits(N)   N')
best=F(3)
a=b=0
for i,x in enumerate(chain[1:],1):
    if x>chain[i-1]:a+=1
    else:b+=1
    assert x==F(2**a,3**b)
    factor=max(x,1/x)
    if factor<best:
        best=factor
        n,k=certify(x,chain[:i+1])
        print('%5d %7d %7d %.8g %.8g %8d'%(i,a,b,abs(log(float(x))),float(k),n.bit_length()),
              n if n.bit_length()<70 else '2^%d * 3^%d'%(a,b))
    assert log(float(best))<=log(6)/i+1e-14
print('All 1000 finite prefix bounds passed.')
for n in [2,3,7,17,101]:
    candidates=[]
    for p,q in product(range(1,n+1),repeat=2):
        if p==q:continue
        x=F(p,q)
        if (n*x).denominator==1 and (n/x).denominator==1:
            candidates.append(n*x+n/x-2*n)
    assert min(candidates)>=1
for q in (1,2,7,100,1000):
    n,k=certify(F(q+1,q),[F(1),F(q+1),F(q+1,q)])
    assert 2*n*k==1
    print('Consecutive ratio',q+1,'/',q,'N',n,'K / quantum',2*n*k)
