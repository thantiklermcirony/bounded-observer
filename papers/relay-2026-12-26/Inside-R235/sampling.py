"""Small exact checks for Sampling.md. No random generator is used."""
from itertools import product
from fractions import Fraction as F
from math import isqrt

if not __debug__:
    raise RuntimeError("Enable assertions")

def mean(xs):return sum(xs,F(0))/len(xs)

def estimator(m):
    # h(u) = u^2/2, h'(u)=u, K=1. Exact Q=11/12.
    L=1 << (isqrt(m-1)).bit_length()
    assert L*L>=m and (L//2)**2<m
    d=F(1,m)
    bias_sum,var_sum=F(0),F(0)
    for j in range(m):
        x,y=d*j,d*(j+1)
        slope=(y*y-x*x)/(2*d)
        exact=(y**3-x**3)/12
        terms=[]
        for k in range(L):
            phase=x+F(2*k+1,2*L)*d
            terms.append(d*(slope**2+(phase-slope)**2)/4)
        mu=mean(terms)
        bias_sum+=exact-mu
        var_sum+=mean([(t-mu)**2 for t in terms])
    assert bias_sum==F(1,48*m*m*L*L)
    assert abs(bias_sum)<=F(1,4*m*m*L) and var_sum<=F(1,64*m**5)
    assert bias_sum**2+var_sum<=F(5,64*m**5)
    return L,bias_sum,var_sum

def hidden(n,beta):
    # Normalized synthetic gap weights with W(s)=1+s^2 on [0,1].
    # Test the conditional variance identity for adaptive distinct bin visits.
    M=2*n
    d=F(1,M)
    gaps=[d**(2*beta-1)*(1+F((j+1)**3-j**3,3*M*M)) for j in range(M)]
    buckets={}
    for bits in product([0,1],repeat=M):
        addr=list(range(M))
        path=[]
        for j in range(n):
            k=addr.pop(0 if not path or path[-1][1]==0 else -1)
            path.append((k,bits[k]))
        buckets.setdefault(tuple(path),[]).append(sum(g*b for g,b in zip(gaps,bits)))
    assert len(buckets)==2**n
    for path,values in buckets.items():
        known={k for k,b in path}
        mu=mean(values)
        var=mean([(v-mu)**2 for v in values])
        assert var==sum(g*g for k,g in enumerate(gaps) if k not in known)/4
        assert var>=F(M-n,4)*d**(4*beta-2)
    return 2**M,len(buckets)

print("m cells, L finite choices per cell, exact bias and variance")
for m in [1,2,4,8,16,32,64,128,256]:
    print(m,*estimator(m))
stats=[hidden(n,b) for b in [1,2] for n in range(1,7)]
print("Hidden bit inputs",sum(v[0] for v in stats),"adaptive paths",sum(v[1] for v in stats))
print("All rational bounds passed.")
